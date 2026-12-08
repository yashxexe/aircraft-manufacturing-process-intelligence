"""Engineering digital-thread reconciliation and operational KPI export."""
from pathlib import Path
import json, csv
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data';OUT=ROOT/'outputs'
def load(name): return pd.read_csv(DATA/(name+'.csv'))
def bom_exceptions():
    e=load('engineering_bom');m=load('manufacturing_bom')
    v=e.merge(m,on=['assembly_id','part_no'],how='outer',indicator=True,suffixes=('_engineering','_manufacturing'))
    v['exception']=v.apply(lambda r: 'Missing in MBOM' if r['_merge']=='left_only' else 'Unexpected MBOM item' if r['_merge']=='right_only' else 'Quantity mismatch' if r['required_qty']!=r['issued_qty'] else 'Revision mismatch' if r['revision_engineering']!=r['revision_manufacturing'] else 'Matched',axis=1)
    return v
def operational_kpis():
    o=load('work_orders');i=load('inspections');op=load('operations')
    o['on_time']=pd.to_datetime(o.actual_finish)<=pd.to_datetime(o.planned_finish)
    failed=set(i.loc[i.result=='Fail','work_order']);o['first_time_right']=~o.work_order.isin(failed)
    return {'work_orders':len(o),'on_time_delivery_pct':round(o.on_time.mean()*100,2),'first_time_right_pct':round(o.first_time_right.mean()*100,2),'rework_hours':round(o.rework_hours.sum(),2),'routing_actual_hours':round(op.actual_hours.sum(),2),'routing_plan_hours':round(op.planned_hours.sum(),2),'routing_variance_pct':round((op.actual_hours.sum()/op.planned_hours.sum()-1)*100,2)}
def run():
    OUT.mkdir(exist_ok=True);v=bom_exceptions();ex=v[v.exception!='Matched'].copy();ex.to_csv(OUT/'bom_exceptions.csv',index=False)
    metrics=operational_kpis();metrics['bom_exception_lines']=len(ex);metrics['bom_line_count']=len(v)
    (OUT/'metrics.json').write_text(json.dumps(metrics,indent=2));return metrics
if __name__=='__main__': print(json.dumps(run(),indent=2))
