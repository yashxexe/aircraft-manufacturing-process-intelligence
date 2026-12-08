from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
from materials_analytics import metrics,read
from ui_shell import shell,chart,panel
ROOT=Path(__file__).resolve().parents[1]
def build():
 k=metrics();po=read('material_purchase_orders');ht=read('heat_treatment_requests');cnc=read('machining_recommendations')
 po['month']=po.ordered_on.astype(str).str.slice(0,7)
 monthly=po.assign(spend=po.received_qty*po.unit_cost_eur).groupby('month').spend.sum()
 hs=ht.route_decision.value_counts();ax=cnc.recommended_axes.fillna('Review').astype(str).value_counts()
 spend=go.Figure(go.Bar(x=monthly.index.tolist(),y=monthly.values,marker_color='#3478f6',name='Spend (€)'))
 treatment=go.Figure(go.Bar(x=hs.index.tolist(),y=hs.values,marker_color=['#ef7777','#ffb547','#12b8a6'],name='Requests'))
 cncfig=go.Figure(go.Bar(x=ax.index.tolist(),y=ax.values,marker_color='#9b83f8',name='Plans'))
 details='<table class="table"><tr><th>Measure</th><th class="num">Value</th></tr>'+''.join(f'<tr><td>{a}</td><td class="num">{b}</td></tr>' for a,b in [('Material PO lines',k['material_po_lines']),('On time',f"{k['material_on_time_pct']:.2f}%"),('OTIF',f"{k['material_otif_pct']:.2f}%"),('Traceability holds',k['traceability_hold_lots']),('CNC manual review',k['cnc_manual_reviews'])])+'</table>'
 sections=[('overview','Overview','<div class="grid">'+panel('Material spend trend','Spending by purchase order month',chart(spend))+panel('Heat-treatment screening','Statuses are review categories, not treatment approvals',chart(treatment))+panel('CNC axis screening','Preliminary machine axis choices',chart(cncfig))+panel('Planning snapshot','Current validation and procurement metrics',details)+'</div>'),('procurement','Procurement','<div class="grid">'+panel('Material spending','Monthly spend',chart(spend))+panel('Supplier and lot review','Supplier scorecard and traceability-hold records','<p class="desc">Explore outputs/material_supplier_scorecard.csv and outputs/material_traceability_holds.csv for detailed investigation.</p>')+'</div>'),('heat','Heat Treatment','<div class="grid">'+panel('Treatment route screening','No processing conditions are prescribed',chart(treatment),True)+'</div>'),('cnc','CNC Planning','<div class="grid">'+panel('3/4/5-axis screening','A preliminary engineering classification only',chart(cncfig))+panel('Manual review queue','Detailed review report','<p class="desc">'+str(k['cnc_manual_reviews'])+' plans require manual engineering review. See outputs/cnc_manual_review.csv.</p>')+'</div>')]
 kpis=[('Material spend',f"€{k['material_spend_eur']/1e6:.2f}M",'Synthetic received-quantity spend'),('Material OTIF',f"{k['material_otif_pct']:.2f}%",'On-time and in-full'),('Traceability holds',k['traceability_hold_lots'],'Lots requiring review'),('CNC reviewed',k['cnc_manual_reviews'],'Plans flagged for manual review')]
 return shell('Materials & Process Planning','Procurement, aluminium treatment routing and machining axis decisions',kpis,sections,ROOT/'outputs/materials_planning_dashboard.html')
if __name__=='__main__':print(build())
