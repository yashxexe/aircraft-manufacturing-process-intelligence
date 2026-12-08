import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from analyze import operational_kpis,bom_exceptions,run
def test_order_count():assert operational_kpis()['work_orders']==1200
def test_rates():
 k=operational_kpis();assert 0<=k['on_time_delivery_pct']<=100 and 0<=k['first_time_right_pct']<=100
def test_bom_exceptions_exist():
 v=bom_exceptions();assert v['exception'].ne('Matched').any()
def test_result_file():assert run()['bom_exception_lines']>0
