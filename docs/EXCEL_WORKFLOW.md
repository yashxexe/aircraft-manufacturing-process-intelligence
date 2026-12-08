# Excel-first manufacturing intelligence workflow

This is a fictional and synthetic aircraft structural manufacturing case study by **Yashwanth Kesavalalu Jagadeesh**. No OEM production data, specifications, approved heat-treatment recipes, or CAM release criteria are included.

## Single source of editable data

`excel/Aerospace_Manufacturing_Master.xlsx` is the editable *operating input*. It contains 9 interconnected tables: material purchase orders, suppliers, heat-treatment requests, CNC feature definitions, work orders, inspections, routing operations, EBOM and MBOM.

**Do not change the first-row headers, remove rows, insert new records or delete an ID.** This version is a controlled fixed-record demonstration. Dates use `YYYY-MM-DD` text and should not be converted into localized display strings. Safe input edits include prices, quantities, delivery dates, material certificate statuses, supplier qualification status, requested temper/status, CNC feature directions/access/envelope, routing hours, inspection results and BOM issued quantities.

Some fields are recalculated by the pipeline and should not be treated as manually approved decisions: `route_decision`, `review_reason`, `engineering_approved`, `actual_furnace_parameters` in Heat_Requests. Material lot quarantine is derived from PO certificate and supplier status. CNC recommendations are derived from feature screening. Status is **not** release authority.

## Full refresh

1. Save and close `excel/Aerospace_Manufacturing_Master.xlsx`.
2. In VS Code terminal from the project root, run `python src/refresh_from_excel.py`.
3. The bridge imports the Excel workbook, validates references, dates, numeric values and identifiers, stores CSV backups in `outputs/excel_sync_backup/`, and refreshes the source CSVs.
4. Python rebuilds `outputs/portfolio.db`, both sets of KPIs, the two standalone interactive HTML dashboards, and an Excel report at `outputs/Aerospace_KPI_Report.xlsx`.
5. Do **not** run `src/materials_engine.py` afterward: that script regenerates original scenario records and may undo the edited state.

## Validation and sources of truth

- Excel: user-controlled scenario inputs.
- CSV: validated mirrors of inputs and model-derived decisions.
- SQLite: rebuildable analytical snapshot; not a concurrent enterprise transactional system.
- Python: scoring, checks, KPI logic and scenario rules.
- HTML: visualization snapshots, not live write-back applications.
- Excel KPI report: regenerated presentation snapshot, not an editable input source.

## Engineering cautions

- Material traceability hold logic is illustrative; no release or material substitution approvals.
- Heat routes are **review statuses only**, not thermal recipes, temper conversion recommendations or conformity determinations.
- 3/4/5-axis selections are simplified feature accessibility/cost screening, not verified machine capability, fixture planning, cutting strategies or CAM approval.
- Assumptions, test cases and limitations should be discussed candidly in interviews.

## Known limitations and scope

The workbook is intentionally fixed-row, one-user local, and requires a manual refresh. New records, multiple editors, authentication, web deployment, and a native Power BI `.pbix` report are **not implemented**. This is a portfolio-scale integration of 10K+ operation/inspection/procurement records, not an industrial ERP/MES or certified digital twin.

## Windows quick start

After installation (`python -m pip install -r requirements.txt`), save and close the Excel master and double-click `RUN_ON_WINDOWS.bat`. You can also run the Python refresh directly in VS Code. This version uses only the Python standard library to read and update the supplied Excel templates; spreadsheet-editing libraries are not required on Windows.

## Integrated data-edit acceptance test performed for this release

In a duplicate of the original scenario, the first work-order completion date was changed from `2026-08-14` to `2027-12-31`, causing OTD to change from **54.17%** to **54.08%**. The first material unit price was raised by €100, causing material spend to change from **€3,513,661.13** to **€3,514,761.13**. Both values propagated through the Excel import, CSV, SQLite and KPI generation. The original workbook and scenario were then restored and re-run.
