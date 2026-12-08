"""Excel bridge: authoritative editable inputs -> validated CSV -> regenerated derived engineering decisions.
Synthetic training case study. No certified engineering process decisions.
"""
from __future__ import annotations
import csv, json, os, sys, tempfile
from pathlib import Path
from datetime import datetime, date, timedelta
from collections import Counter
from xlsx_runtime import read_input_sheets
from materials_engine import heat_route_check, machining_candidates

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
BOOK=ROOT/'excel'/'Aerospace_Manufacturing_Master.xlsx'
SHEETS={
 'Material_POs':'material_purchase_orders',
 'Suppliers':'material_suppliers',
 'Heat_Requests':'heat_treatment_requests',
 'CNC_Features':'machining_features',
 'Work_Orders':'work_orders',
 'Inspections':'inspections',
 'Operations':'operations',
 'Engineering_BOM':'engineering_bom',
 'Manufacturing_BOM':'manufacturing_bom',
}
KEYS={'material_purchase_orders':'po_id','material_suppliers':'supplier_id','heat_treatment_requests':'heat_request_id',
      'machining_features':'planning_id','work_orders':'work_order','inspections':'inspection_id',
      'operations':'operation_id','engineering_bom':None,'manufacturing_bom':None}
# Explicit derived columns are ignored on import; refreshed from user inputs and reference data.
DERIVED={'heat_treatment_requests':{'route_decision','review_reason','engineering_approved','actual_furnace_parameters'}}

def csv_read(name):
    with (DATA/(name+'.csv')).open(newline='',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def write_csv_atomic(name, rows, columns):
    path=DATA/(name+'.csv')
    with tempfile.NamedTemporaryFile(mode='w',encoding='utf-8',newline='',dir=DATA,delete=False,suffix='.csv') as f:
        writer=csv.DictWriter(f,fieldnames=columns);writer.writeheader();writer.writerows(rows)
        tmp=f.name
    os.replace(tmp,path)

def clean(x):
    if x is None:return ''
    if isinstance(x, (datetime,date)):return x.strftime('%Y-%m-%d')
    if isinstance(x,bool):return 'True' if x else 'False'
    if isinstance(x,float) and x.is_integer():return str(int(x))
    return str(x).strip()

def validate(rows):
    errors=[]
    def issue(t,i,msg):
        if len(errors)<50: errors.append(f'{t} row {i+2}: {msg}')
    for t,rr in rows.items():
        key=KEYS[t]
        if key:
            vals=[r.get(key,'') for r in rr]
            for i,v in enumerate(vals):
                if not v:issue(t,i,f'missing {key}')
            duplicate={k for k,c in Counter(vals).items() if c>1}
            if duplicate:errors.append(f'{t}: duplicate {key}: {sorted(duplicate)[:5]}')
    suppliers={r['supplier_id'] for r in rows['material_suppliers']}
    orders={r['work_order'] for r in rows['work_orders']}
    po_ids={r['po_id'] for r in rows['material_purchase_orders']}
    known_assemblies={r['assembly_id'] for r in csv_read('assemblies')}
    lots={r['lot_id'] for r in csv_read('material_lots')}
    valid_parts={r['part_no'] for r in csv_read('parts')}
    numeric={'material_purchase_orders':['order_qty','received_qty','unit_cost_eur'],
        'work_orders':['quantity','labor_hours','rework_hours'],
        'operations':['planned_hours','actual_hours'],
        'machining_features':['feature_directions','envelope_mm','estimated_cut_hours'],
        'engineering_bom':['required_qty'],'manufacturing_bom':['issued_qty']}
    for t,rr in rows.items():
        for i,r in enumerate(rr):
            for col in numeric.get(t,[]):
                try:
                    v=float(r[col]);assert v>=0 and __import__('math').isfinite(v)
                except (ValueError,TypeError,AssertionError):issue(t,i,f'{col} must be a finite nonnegative number')
            if t=='material_purchase_orders':
                if r['supplier_id'] not in suppliers:issue(t,i,'unknown supplier_id')
                if r['part_no'] not in valid_parts:issue(t,i,'unknown part_no')
                for col in ('ordered_on','promised_on','received_on'):
                    try:date.fromisoformat(r[col])
                    except ValueError:issue(t,i,f'invalid date {col}; use YYYY-MM-DD')
            if t=='work_orders':
                for col in ('planned_finish','actual_finish'):
                    try:date.fromisoformat(r[col])
                    except ValueError:issue(t,i,f'invalid date {col}; use YYYY-MM-DD')
            if t=='work_orders' and r['assembly_id'] not in known_assemblies:issue(t,i,'assembly_id not found')
            if t=='inspections' and r['work_order'] not in orders:issue(t,i,'work_order not found')
            if t=='operations' and r['work_order'] not in orders:issue(t,i,'work_order not found')
            if t=='heat_treatment_requests' and r['lot_id'] not in lots:issue(t,i,'unknown material lot')
            if t=='machining_features' and r['part_no'] not in valid_parts:issue(t,i,'unknown part_no')
            if t in ('engineering_bom','manufacturing_bom') and r['assembly_id'] not in known_assemblies:issue(t,i,'unknown assembly_id')
            if t in ('engineering_bom','manufacturing_bom') and r['part_no'] not in valid_parts:issue(t,i,'unknown part_no')
            if t=='machining_features':
                try:
                    if not (1<=int(float(r['feature_directions']))<=8):issue(t,i,'feature_directions must be between 1 and 8')
                except ValueError: pass
    return errors

def sync(book=BOOK):
    if not Path(book).exists():raise FileNotFoundError(f'Excel workbook missing: {book}')
    sheets=read_input_sheets(book,SHEETS)
    replacements={}
    counts={}
    for sheet_name,table in SHEETS.items():
        current=csv_read(table)
        cols=list(current[0])
        # Read exactly original dimensions. Users can replace values within existing records.
        values=sheets[sheet_name]
        if len(values)!=len(current)+1:raise ValueError(f"{sheet_name}: expected {len(current)} data rows, found {len(values)-1}")
        found=[clean(x) for x in values[0]]
        if found!=cols:raise ValueError(f'{sheet_name}: header mismatch. Expected {cols}, got {found}')
        newrows=[]
        for line in values[1:]:
            r={c:clean(line[j] if j<len(line) else '') for j,c in enumerate(cols)}
            # Excel may store a user-entered date as an Excel serial number.
            date_cols={'material_purchase_orders':('ordered_on','promised_on','received_on'),'work_orders':('planned_finish','actual_finish')}
            for field in date_cols.get(table,()):
                raw=r[field]
                if raw and raw.replace('.','',1).isdigit():
                    r[field]=(date(1899,12,30)+timedelta(days=int(float(raw)))).isoformat()
            if not any(r.values()):raise ValueError(f'{sheet_name}: blank row inside fixed input block; edit records rather than deleting rows')
            for c in DERIVED.get(table,[]):r[c]=current[len(newrows)][c]
            newrows.append(r)
        replacements[table]=newrows;counts[table]=len(newrows)
    errors=validate(replacements)
    if errors:raise ValueError('Excel validation FAILED; no CSV inputs changed:\n'+'\n'.join(errors))
    # Regenerate linked material-lot status from editable PO and supplier qualification.
    suppliers={x['supplier_id']:x for x in replacements['material_suppliers']}
    po={x['po_id']:x for x in replacements['material_purchase_orders']}
    lotrows=csv_read('material_lots')
    if set(x['lot_id'] for x in replacements['material_purchase_orders'])!=set(x['lot_id'] for x in lotrows):
        raise ValueError('Material lot IDs changed; preserve stable lot_id references')
    for lot in lotrows:
        p=po[lot['po_id']]
        lot['certificate_status']=p['certificate_status']
        lot['quarantine_status']='Hold' if p['certificate_status']!='Verified' or suppliers[p['supplier_id']]['qualification_status']!='Approved' else 'Released for planning'
    lots={l['lot_id']:l for l in lotrows}
    for r in replacements['heat_treatment_requests']:
        l=lots[r['lot_id']];p=po[l['po_id']]
        processor_qualified=suppliers[p['supplier_id']]['qualification_status']=='Approved'
        r['processor_qualified']=str(processor_qualified)
        status,reason=heat_route_check(r['alloy'],r['received_temper'],r['requested_temper'],r['process_document_status'],processor_qualified)
        if p['certificate_status']!='Verified' or l['quarantine_status']=='Hold':status='HOLD';reason='Material lot on traceability or supplier qualification hold'
        r.update(route_decision=status,review_reason=reason,engineering_approved='No',actual_furnace_parameters='NOT STORED - APPROVED SPEC REQUIRED')
    selection=[]
    original=csv_read('machining_recommendations')
    orig_by_id={r['planning_id']:r for r in original}
    for f in replacements['machining_features']:
        options=machining_candidates(int(float(f['feature_directions'])),f['indexed_rotation'].lower()=='true',f['continuous_orientation'].lower()=='true',float(f['envelope_mm']),f['tolerance_class'],float(f['estimated_cut_hours']))
        feasible=[a for a in options if a['feasible']];best=feasible[0] if feasible else None
        selection.append({'planning_id':f['planning_id'],'part_no':f['part_no'],
         'recommended_machine':best['machine_id'] if best else 'ENGINEERING_REVIEW',
         'recommended_axes':best['axis_count'] if best else '',
         'estimated_setups':best['estimated_setups'] if best else '',
         'estimated_cost_eur':best['estimated_cost_eur'] if best else '',
         'candidate_count':len(feasible),'selection_status':'PRELIMINARY_ONLY' if best else 'MANUAL_REVIEW',
         'decision_reason':best['screening_reasons'] if best else 'No candidate passes simplified capacity/access screening'})
    if set(orig_by_id)!=set(x['planning_id'] for x in selection):raise ValueError('CNC planning IDs changed: cannot preserve dataset relationships')
    # Commit only after full preflight validation; backups retained for recovery.
    import shutil
    backup=ROOT/'outputs'/'excel_sync_backup';backup.mkdir(parents=True,exist_ok=True)
    for name in [*replacements,'material_lots','machining_recommendations']:
        shutil.copy2(DATA/(name+'.csv'),backup/(name+'.csv'))
    for name,rr in replacements.items():write_csv_atomic(name,rr,list(rr[0]))
    write_csv_atomic('material_lots',lotrows,list(lotrows[0]))
    write_csv_atomic('machining_recommendations',selection,list(selection[0]))
    return counts

if __name__=='__main__':
    try:print(json.dumps(sync(),indent=2))
    except Exception as exc:print(str(exc),file=sys.stderr);sys.exit(1)
