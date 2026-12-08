"""Refresh styled Excel report from prebuilt template without third-party Excel packages."""
from pathlib import Path
import json,csv
from xlsx_runtime import patch_workbook
ROOT=Path(__file__).resolve().parents[1]

def build_report():
    out=ROOT/'outputs';k=json.loads((out/'metrics.json').read_text());m=json.loads((out/'material_planning_metrics.json').read_text())
    numbers=[k['work_orders'],k['on_time_delivery_pct'],k['first_time_right_pct'],k['routing_plan_hours'],k['routing_actual_hours'],
      k['routing_variance_pct'],k['rework_hours'],k['bom_exception_lines'],m['material_spend_eur'],m['material_on_time_pct'],
      m['material_otif_pct'],m['traceability_hold_lots'],m['cnc_plans'],m['cnc_manual_reviews'],m['heat_treatment_status_counts'].get('HOLD',0)]
    cells={'KPI_Summary':{f'B{i+2}':float(v) for i,v in enumerate(numbers)}}
    with (out/'material_supplier_scorecard.csv').open(newline='',encoding='utf-8') as f: r=list(csv.DictReader(f))
    if len(r)!=18:raise ValueError(f'Expected 18 supplier scorecard entries; got {len(r)}')
    supplier_changes={}
    cols=['supplier_id','po_lines','on_time_pct','complete_pct','spend_eur']
    for i,rec in enumerate(r,2):
        for col,j in zip(cols,'ABCDE'):
            supplier_changes[f'{j}{i}']=rec[col] if col=='supplier_id' else float(rec[col])
    cells['Supplier_Scorecard']=supplier_changes
    cells['Heat_Status']={f'B{i+2}':int(m['heat_treatment_status_counts'].get(x,0)) for i,x in enumerate(['ENGINEERING_REVIEW','HOLD','NO_TREATMENT_PROPOSED'])}
    cells['Executive_Dashboard']={
      'B5':float(k['on_time_delivery_pct']), 'B6':float(k['first_time_right_pct']),
      'B7':float(m['material_otif_pct']), 'E5':int(k['work_orders']),
      'E6':int(k['bom_exception_lines']), 'E7':int(m['traceability_hold_lots']),
      'E8':int(m['cnc_manual_reviews']), 'B11':float(m['material_spend_eur']),
      'B12':float(k['routing_variance_pct']), 'B13':float(k['rework_hours'])}
    dest=out/'Aerospace_KPI_Report.xlsx'
    patch_workbook(ROOT/'templates/Aerospace_KPI_Report_Template.xlsx',dest,cells)
    return dest

if __name__=='__main__':print(build_report())
