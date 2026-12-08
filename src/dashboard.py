from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
from analyze import load,run
from ui_shell import shell,chart,panel
ROOT=Path(__file__).resolve().parents[1]
def build():
 k=run();ops=load('operations');inspection=load('inspections');w=load('work_orders')
 bycenter=ops.groupby('work_center')[['actual_hours','planned_hours']].sum().reset_index()
 defects=inspection[inspection.result=='Fail'].groupby('defect_code').size().sort_values(ascending=False)
 w['month']=pd.to_datetime(w.planned_finish).dt.to_period('M').astype(str)
 w['on_time']=pd.to_datetime(w.actual_finish)<=pd.to_datetime(w.planned_finish)
 monthly=(w.groupby('month').on_time.mean()*100).round(2)
 fig1=go.Figure(go.Scatter(x=monthly.index.tolist(),y=monthly.values,mode='lines+markers',name='On-time %',line=dict(color='#3478f6',width=3),marker=dict(size=8)))
 fig2=go.Figure([go.Bar(x=bycenter.work_center,y=bycenter.planned_hours,name='Planned',marker_color='#a9c5fc'),go.Bar(x=bycenter.work_center,y=bycenter.actual_hours,name='Actual',marker_color='#12b8a6')]);fig2.update_layout(barmode='group')
 fig3=go.Figure(go.Bar(x=defects.index.tolist(),y=defects.values,marker_color='#9b83f8',name='Failures'))
 table='<table class="table"><tr><th>Measure</th><th class="num">Value</th></tr>'+''.join(f'<tr><td>{label}</td><td class="num">{v}</td></tr>' for label,v in [('Work orders',k['work_orders']),('On-time delivery',f"{k['on_time_delivery_pct']:.2f}%"),('First-time right',f"{k['first_time_right_pct']:.2f}%"),('BOM exception lines',k['bom_exception_lines']),('Rework hours',f"{k['rework_hours']:,.1f}")])+'</table>'
 sections=[('overview','Overview','<div class="grid">'+panel('Delivery performance','Monthly on-time delivery, by planned completion month',chart(fig1))+panel('Routing performance','Planned versus actual operation hours by work center',chart(fig2))+panel('Quality exception types','Inspection failure counts by defect category',chart(fig3))+panel('Executive indicators','Current values from the synthetic manufacturing database',table)+'</div>'),('production','Production','<div class="grid">'+panel('Routing performance','Hours by work center',chart(fig2))+panel('Delivery trend','Monthly performance',chart(fig1))+'</div>'),('quality','Quality','<div class="grid">'+panel('Defect breakdown','Failure counts, not failure rates',chart(fig3))+panel('Quality KPIs','First pass and rework summary',table)+'</div>'),('bom','BOM & Review','<div class="grid">'+panel('BOM reconciliation','Exceptions require source-record investigation','<p class="desc">Exception lines: <strong>'+str(k['bom_exception_lines'])+'</strong> of '+str(k['bom_line_count'])+' EBOM lines.</p><p class="desc">See outputs/bom_exceptions.csv for row-level review.</p>',True)+'</div>')]
 kpis=[('On-time delivery',f"{k['on_time_delivery_pct']:.2f}%",'Work order completion'),('First-time right',f"{k['first_time_right_pct']:.2f}%",'Quality, initial inspection'),('Routing variance',f"+{k['routing_variance_pct']:.2f}%",'Actual vs plan'),('BOM exceptions',k['bom_exception_lines'],'Review required')]
 return shell('Manufacturing Overview','Structural aircraft production · Delivery, quality, operations and BOM reconciliation',kpis,sections,ROOT/'outputs/dashboard.html')
if __name__=='__main__':print(build())
