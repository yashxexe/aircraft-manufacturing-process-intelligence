-- SQLite queries. Numeric values stored as text by portable CSV importer; CAST explicitly.
-- OTD and FTR: first-time-right = work orders with no failed inspection.
SELECT COUNT(*) AS work_orders, ROUND(100.0*AVG(CASE WHEN actual_finish<=planned_finish THEN 1.0 ELSE 0.0 END),2) AS on_time_pct FROM work_orders;
SELECT ROUND(100.0*AVG(CASE WHEN NOT EXISTS (SELECT 1 FROM inspections i WHERE i.work_order=w.work_order AND result='Fail') THEN 1.0 ELSE 0.0 END),2) AS first_time_right_pct FROM work_orders w;
-- EBOM / MBOM mismatch worklist
SELECT e.assembly_id,e.part_no,e.required_qty,m.issued_qty,e.revision AS ebom_rev,m.revision AS mbom_rev FROM engineering_bom e LEFT JOIN manufacturing_bom m ON e.assembly_id=m.assembly_id AND e.part_no=m.part_no WHERE m.part_no IS NULL OR CAST(e.required_qty AS INTEGER)<>CAST(m.issued_qty AS INTEGER) OR e.revision<>m.revision;
-- Work center utilization proxy: actual versus planned routing hours (NOT capacity utilization).
SELECT work_center,ROUND(SUM(CAST(actual_hours AS REAL)),1) actual_hours,ROUND(SUM(CAST(planned_hours AS REAL)),1) planned_hours FROM operations GROUP BY work_center;
-- Nonconformance Pareto
SELECT defect_code,COUNT(*) defects,ROUND(SUM(CAST(rework_hours AS REAL)),1) rework_hours FROM inspections WHERE result='Fail' GROUP BY defect_code ORDER BY defects DESC;
