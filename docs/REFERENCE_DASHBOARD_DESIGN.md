# Reference-inspired dashboard redesign

Visual direction supplied by the user: a bright fintech-style desktop dashboard. Adaptations include a compact horizontal navigation, large overview heading, rounded white chart cards, pastel KPI highlights and balanced chart-to-table layouts.

All displayed values are computed from the existing synthetic manufacturing dataset. This project does not reproduce the external product UI, branding or payment data.

## Files
- `src/ui_shell.py`: shared HTML styling and top-navigation logic
- `outputs/dashboard.html`: manufacturing analytics
- `outputs/materials_planning_dashboard.html`: material procurement and CNC analytics
- `templates/Aerospace_KPI_Report_Template.xlsx`: Excel `Studio_Overview` executive sheet
- `assets/`: browser-rendered preview screenshots

## Refresh
Close the Excel master and KPI report, then run `python src/refresh_from_excel.py`. The HTML snapshots and Excel KPI report regenerate from the workbook.

## Boundaries
All data are fictional. Heat-treatment and machine screening outputs require qualified engineering review.
