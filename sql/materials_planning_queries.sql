-- SQLite; source data is synthetic. All CNC selections are preliminary.
-- 1) Supplier delivery performance, by material supplier
SELECT supplier_id, COUNT(*) AS po_lines,
  ROUND(100.0*AVG(CASE WHEN received_on<=promised_on THEN 1.0 ELSE 0.0 END),2) AS on_time_pct,
  ROUND(SUM(CAST(received_qty AS REAL)*CAST(unit_cost_eur AS REAL)),2) AS spend_eur
FROM material_purchase_orders GROUP BY supplier_id ORDER BY on_time_pct ASC;

-- 2) Material lot traceability holds: link lots to POs and material certificate states
SELECT l.lot_id,l.part_no,l.alloy,l.certificate_status,l.quarantine_status,p.supplier_id
FROM material_lots l JOIN material_purchase_orders p ON l.po_id=p.po_id
WHERE l.quarantine_status='Hold';

-- 3) Heat treatment candidates awaiting engineering review
SELECT heat_request_id,part_no,alloy,received_temper,requested_temper,route_decision,review_reason
FROM heat_treatment_requests WHERE route_decision IN ('ENGINEERING_REVIEW','HOLD');

-- 4) CNC selection mix and manually reviewed cases
SELECT COALESCE(NULLIF(recommended_axes,''),'Review') AS axes, selection_status, COUNT(*) AS plans
FROM machining_recommendations GROUP BY axes,selection_status ORDER BY plans DESC;
