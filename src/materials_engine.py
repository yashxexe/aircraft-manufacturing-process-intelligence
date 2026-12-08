"""Deterministic synthetic materials and manufacturing planning scenario.

This is an EDUCATIONAL decision-support simulation, NOT approved process guidance.
No physical heat-treatment recipes or machining certification claims are provided.
"""
from pathlib import Path
from datetime import date, timedelta
import csv, random

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'
RNG_SEED=20261207
ALLOY_ROUTE={
    'Al-2024':{'T3':'ACCEPT_AS_RECEIVED','T4':'APPROVED_ROUTE_REQUIRED','T6':'APPROVED_ROUTE_REQUIRED'},
    'Al-7075':{'T6':'ACCEPT_AS_RECEIVED','T73':'APPROVED_ROUTE_REQUIRED','O':'APPROVED_ROUTE_REQUIRED'},
    'Al-6061':{'T6':'ACCEPT_AS_RECEIVED','T4':'APPROVED_ROUTE_REQUIRED','O':'APPROVED_ROUTE_REQUIRED'},
}

# Demonstrative route catalogue: NOT an authorization of process parameters or temper conversion.
def heat_route_check(alloy, received_temper, requested_temper, document_status, qualified_supplier):
    if alloy not in ALLOY_ROUTE: return ('ENGINEERING_REVIEW','Unknown alloy; no automatic heat-treatment decision')
    if requested_temper not in ALLOY_ROUTE[alloy]: return ('ENGINEERING_REVIEW','Target temper requires review of approved specifications')
    if document_status!='Approved' or not qualified_supplier:
        return ('HOLD','Missing approved process document or qualified external processor')
    if received_temper==requested_temper: return ('NO_TREATMENT_PROPOSED','Material already identified with requested temper; confirm certificates')
    return ('ENGINEERING_REVIEW','Check material form, alloy, starting temper, drawing and authorized process route')

MACHINES=[
    {'machine_id':'MC-3A','axis_count':3,'accessible_directions':1,'max_envelope_mm':650,'hourly_cost_eur':65,'available_hours_week':105},
    {'machine_id':'MC-3B','axis_count':3,'accessible_directions':1,'max_envelope_mm':900,'hourly_cost_eur':75,'available_hours_week':100},
    {'machine_id':'MC-4A','axis_count':4,'accessible_directions':4,'max_envelope_mm':720,'hourly_cost_eur':95,'available_hours_week':85},
    {'machine_id':'MC-5A','axis_count':5,'accessible_directions':8,'max_envelope_mm':800,'hourly_cost_eur':135,'available_hours_week':70},
    {'machine_id':'MC-5B','axis_count':5,'accessible_directions':8,'max_envelope_mm':1200,'hourly_cost_eur':170,'available_hours_week':60},
]

def machining_candidates(feature_directions, indexed_rotation, continuous_tool_orientation, envelope_mm, tolerance_class, estimated_cut_hours):
    """Explainable screening only; not a verified CAM/fixture/machine selection."""
    options=[]
    for m in MACHINES:
        reasons=[]
        if envelope_mm>m['max_envelope_mm']: reasons.append('envelope limit exceeded')
        if continuous_tool_orientation and m['axis_count']<5: reasons.append('continuous tool orientation needs further 5-axis feasibility review')
        if indexed_rotation and m['axis_count']<4: reasons.append('indexed rotation not supported by this screening model')
        if feature_directions>m['accessible_directions']: reasons.append('feature directions exceed simplified access assumption')
        setups=1 if (m['axis_count']==5 or (m['axis_count']==4 and indexed_rotation)) else max(1,feature_directions)
        setup_hours=0.7 if m['axis_count']==3 else 1.0 if m['axis_count']==4 else 1.4
        complexity=1 if tolerance_class=='Standard' else 1.16
        hours=round(estimated_cut_hours*complexity*(1.08 if m['axis_count']==3 else 1.0 if m['axis_count']==4 else .94)+setups*setup_hours,2)
        cost=round(hours*m['hourly_cost_eur'],2)
        options.append({'machine_id':m['machine_id'],'axis_count':m['axis_count'],'feasible':not reasons,
                        'screening_reasons':'; '.join(reasons) or 'Screening checks passed; CAM, fixturing and engineering approval still required',
                        'estimated_setups':setups,'estimated_hours':hours,'estimated_cost_eur':cost})
    return sorted(options,key=lambda r:(not r['feasible'],r['estimated_cost_eur']))

def write_csv(name,records):
    if not records:return
    with (DATA/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)

def generate():
    rng=random.Random(RNG_SEED)
    with (DATA/'parts.csv').open(newline='',encoding='utf-8') as f:
        parts=[p for p in csv.DictReader(f) if p['material'] in ('Al-2024','Al-7075')]
    parts=parts[:180]
    suppliers=[{'supplier_id':f'MAT-S{i:02}','supplier_name':f'Fictional Metals Supplier {i:02}','lead_time_days':14+i*4,'qualification_status':'Approved' if i%7 else 'Pending Review'} for i in range(1,19)]
    write_csv('material_suppliers',suppliers)
    po=[]; lots=[]; heat=[]; features=[]; selection=[]
    for i in range(1,361):
        p=parts[(i-1)%len(parts)]
        sid=suppliers[(i*7)%len(suppliers)]
        qty=rng.randint(2,42)
        ordered=date(2026,1,1)+timedelta(days=(i*3)%300)
        promised=ordered+timedelta(days=int(sid['lead_time_days']))
        received=promised+timedelta(days=rng.randint(-6,13))
        price=round(rng.uniform(100,820),2)
        pid=f'MPO-{i:04}'
        po.append({'po_id':pid,'part_no':p['part_no'],'supplier_id':sid['supplier_id'],'alloy':p['material'],
                   'stock_form':rng.choice(['Plate','Billet','Extrusion']), 'order_qty':qty,'received_qty':max(0,qty-rng.choice([0,0,0,0,1,3])),
                   'unit_cost_eur':price,'ordered_on':str(ordered),'promised_on':str(promised),'received_on':str(received),
                   'certificate_status':rng.choice(['Verified']*8+['Missing','Pending']),
                   'lot_id':f'LOT-{i:04}'})
        temper='T3' if p['material']=='Al-2024' else 'T6'
        lots.append({'lot_id':f'LOT-{i:04}','po_id':pid,'part_no':p['part_no'],'alloy':p['material'],'received_temper':temper,
                     'traceability_id':f'TRC-{i:06}','certificate_status':po[-1]['certificate_status'],
                     'quarantine_status':'Hold' if po[-1]['certificate_status']!='Verified' or sid['qualification_status']!='Approved' else 'Released for planning'})
        if i<=240:
            desired=temper if i%4 else ('T4' if p['material']=='Al-2024' else 'T73')
            doc='Approved' if i%6 else 'Pending'
            status,reason=heat_route_check(p['material'],temper,desired,doc,sid['qualification_status']=='Approved')
            if po[-1]['certificate_status']!='Verified':status='HOLD';reason='Material certificate not verified'
            heat.append({'heat_request_id':f'HT-{i:04}','lot_id':f'LOT-{i:04}','part_no':p['part_no'],'alloy':p['material'],
                         'received_temper':temper,'requested_temper':desired,'process_document_status':doc,
                         'processor_qualified':sid['qualification_status']=='Approved','route_decision':status,
                         'review_reason':reason,'engineering_approved':'No','actual_furnace_parameters':'NOT STORED - APPROVED SPEC REQUIRED'})
            directions=rng.randint(1,6)
            indexed=bool(i%5==0)
            continuous=bool(i%9==0)
            if continuous: directions=max(directions,4)
            envelope=rng.randint(180,1450)
            tol=rng.choice(['Standard','Tight'])
            cut=round(rng.uniform(.8,8.0),2)
            features.append({'part_no':p['part_no'],'planning_id':f'CNC-{i:04}','feature_directions':directions,'indexed_rotation':indexed,
                             'continuous_orientation':continuous,'envelope_mm':envelope,'tolerance_class':tol,'estimated_cut_hours':cut,
                             'feature_access_review':'Required'})
            candidates=machining_candidates(directions,indexed,continuous,envelope,tol,cut)
            feasible=[c for c in candidates if c['feasible']]
            best=feasible[0] if feasible else None
            selection.append({'planning_id':f'CNC-{i:04}','part_no':p['part_no'],'recommended_machine':best['machine_id'] if best else 'ENGINEERING_REVIEW',
                              'recommended_axes':best['axis_count'] if best else '',
                              'estimated_setups':best['estimated_setups'] if best else '',
                              'estimated_cost_eur':best['estimated_cost_eur'] if best else '',
                              'candidate_count':len(feasible),'selection_status':'PRELIMINARY_ONLY' if best else 'MANUAL_REVIEW',
                              'decision_reason':best['screening_reasons'] if best else 'No candidate passes simplified capacity/access screening'})
    for name,rows in [('material_purchase_orders',po),('material_lots',lots),('heat_treatment_requests',heat),('machining_features',features),('machining_recommendations',selection),('machine_catalog',MACHINES)]:write_csv(name,rows)
    return {'material_purchase_orders':len(po),'material_lots':len(lots),'heat_treatment_requests':len(heat),'machining_plans':len(selection)}

if __name__=='__main__':print(generate())
