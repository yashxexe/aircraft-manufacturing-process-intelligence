"""One-command Excel -> validation -> SQL -> KPI -> HTML -> Excel KPI report."""
from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from excel_bridge import sync
from build_db import build
from analyze import run
from materials_analytics import metrics
from dashboard import build as dashboard
from materials_dashboard import build as material_dashboard

def main():
    print('1/6 Validating and importing the Excel master...')
    counts=sync();print(json.dumps(counts,indent=2))
    print('2/6 Rebuilding SQLite...');print(build())
    print('3/6 Manufacturing KPIs...');print(run())
    print('4/6 Procurement and process-planning KPIs...');print(metrics())
    print('5/6 Generating both offline HTML dashboards...');print(dashboard());print(material_dashboard())
    print('6/6 Creating Excel KPI report...')
    from excel_report import build_report
    print(build_report())
    print('SUCCESS: Excel inputs propagated to CSV, SQLite, KPI reports and HTML dashboards')
if __name__=='__main__':main()
