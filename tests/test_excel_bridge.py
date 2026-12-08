import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from excel_bridge import validate,csv_read,SHEETS

def test_original_csv_passes_preflight():
    rows={t:csv_read(t) for t in SHEETS.values()}
    assert validate(rows)==[]

def test_unknown_supplier_blocked():
    rows={t:csv_read(t) for t in SHEETS.values()}
    rows['material_purchase_orders'][0]['supplier_id']='NOT-A-SUPPLIER'
    assert any('unknown supplier_id' in e for e in validate(rows))

def test_invalid_quantity_blocked():
    rows={t:csv_read(t) for t in SHEETS.values()}
    rows['material_purchase_orders'][0]['received_qty']='-9'
    assert any('nonnegative' in e for e in validate(rows))
