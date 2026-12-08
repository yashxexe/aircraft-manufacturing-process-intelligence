# Bright Executive UI — design rationale

The dashboards are an original light-theme interface informed by accessibility and hierarchy principles from Apple Human Interface Guidelines and Samsung One UI, plus Excel dashboard practices from Microsoft. They are **not** official Apple or Samsung interfaces.

## Design tokens
- Background: `#F4F7FC`
- White cards: `#FFFFFF`
- Text: `#17243A`
- Muted text: `#748095`
- Primary blue: `#3478F6`
- Secondary teal: `#12B8A6`
- Warning amber: `#FFB547`
- Borders: `#E6EDF5`

## HTML pages
- `outputs/dashboard.html`: overview, production, quality and BOM review tabs
- `outputs/materials_planning_dashboard.html`: overview, procurement, heat-treatment and CNC planning tabs
- The two reports are self-contained offline snapshots. Use the sidebar tabs to navigate, and use the Print report control to print the visible view.

## Excel report
- `outputs/Aerospace_KPI_Report.xlsx`: open `Light_Dashboard` for the bright executive view.
- `Executive_Dashboard` and data sheets are retained for existing script compatibility.
- Update **only** `excel/Aerospace_Manufacturing_Master.xlsx`, then rerun `python src/refresh_from_excel.py` to regenerate the reports. Do not edit the generated dashboard directly.
- Chart values and headline KPIs are linked to values refreshed in `Executive_Dashboard`.

## Data warning
All data is synthetic; material, heat-treatment and CNC screening is illustrative and never constitutes engineering/process approval.
