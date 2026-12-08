import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from materials_engine import machining_candidates,heat_route_check,generate,ROOT
from materials_analytics import metrics

def test_3_axis_candidate_for_simple_part():
    r=machining_candidates(1,False,False,400,'Standard',2)
    assert r[0]['feasible'] and r[0]['axis_count']==3

def test_indexing_precludes_three_axis():
    r=machining_candidates(3,True,False,400,'Standard',2)
    assert all(not x['feasible'] for x in r if x['axis_count']==3)
    assert any(x['feasible'] and x['axis_count']>=4 for x in r)

def test_simultaneous_requires_five_axis_screen():
    r=machining_candidates(5,False,True,650,'Tight',2)
    assert all(not x['feasible'] for x in r if x['axis_count']<5)
    assert any(x['feasible'] and x['axis_count']==5 for x in r)

def test_oversize_part_requires_review():
    r=machining_candidates(1,False,False,1900,'Standard',2)
    assert not any(x['feasible'] for x in r)

def test_heat_treatment_requires_document_approval():
    assert heat_route_check('Al-2024','T3','T4','Pending',True)[0]=='HOLD'
    assert heat_route_check('Al-2024','T3','T4','Approved',True)[0]=='ENGINEERING_REVIEW'

def test_unrecognized_alloy_never_approved():
    assert heat_route_check('Ti-6Al-4V','NA','NA','Approved',True)[0]=='ENGINEERING_REVIEW'

def test_materials_generation_and_derived_counts():
    generated=generate(); m=metrics()
    assert generated['material_purchase_orders']==m['material_po_lines']==360
    assert generated['heat_treatment_requests']==240
    assert m['cnc_preliminary_recommendations']+m['cnc_manual_reviews']==240
