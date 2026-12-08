"""Cross-functional KPI audit: procurement, material traceability, heat routes, CNC screening."""
from pathlib import Path
import json
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'; OUT=ROOT/'outputs'
def read(t):return pd.read_csv(DATA/(t+'.csv'))
def metrics():
    po=read('material_purchase_orders');lots=read('material_lots');ht=read('heat_treatment_requests');cnc=read('machining_recommendations')
    po['on_time']=pd.to_datetime(po.received_on)<=pd.to_datetime(po.promised_on)
    po['complete']=po.received_qty>=po.order_qty
    po['extended_cost_eur']=po.received_qty*po.unit_cost_eur
    supplier=po.groupby('supplier_id').agg(po_lines=('po_id','count'),on_time_pct=('on_time','mean'),complete_pct=('complete','mean'),spend_eur=('extended_cost_eur','sum')).reset_index()
    supplier[['on_time_pct','complete_pct']]*=100
    supplier= supplier.round(2)
    OUT.mkdir(exist_ok=True,parents=True)
    supplier.to_csv(OUT/'material_supplier_scorecard.csv',index=False)
    holds=lots[lots.quarantine_status=='Hold']
    holds.to_csv(OUT/'material_traceability_holds.csv',index=False)
    cnc[cnc.selection_status=='MANUAL_REVIEW'].to_csv(OUT/'cnc_manual_review.csv',index=False)
    h=ht.groupby('route_decision').size().to_dict()
    result={'material_po_lines':int(len(po)),'material_spend_eur':round(float(po.extended_cost_eur.sum()),2),
            'material_on_time_pct':round(float(po.on_time.mean()*100),2),
            'material_otif_pct':round(float((po.on_time & po.complete).mean()*100),2),
            'traceability_hold_lots':int(len(holds)),'heat_treatment_status_counts':{k:int(v) for k,v in h.items()},
            'cnc_plans':int(len(cnc)),'cnc_manual_reviews':int((cnc.selection_status=='MANUAL_REVIEW').sum()),
            'cnc_preliminary_recommendations':int((cnc.selection_status=='PRELIMINARY_ONLY').sum())}
    (OUT/'material_planning_metrics.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    return result
if __name__=='__main__': print(json.dumps(metrics(),indent=2))
