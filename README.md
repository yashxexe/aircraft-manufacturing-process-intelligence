# Aerospace Manufacturing Process Intelligence

**Excel-driven aerospace manufacturing analytics and process-planning portfolio**  
**Yashwanth Kesavalalu Jagadeesh** · Python · Excel · SQLite · Plotly · HTML

A runnable **synthetic case study** inspired by aircraft structural manufacturing and process planning. The platform connects material procurement, traceability, aluminium heat-treatment review, CNC machine-axis screening, EBOM/MBOM reconciliation, production routing and quality KPIs. It uses Excel as the editable source of truth, Python for validation and calculations, SQLite for linked analysis, and light-themed HTML and Excel reports for management review.

> **Portfolio scope:** All data is simulated. The system is not deployed to an aircraft manufacturer, does not certify materials or approve manufacturing processes, and must not be used for safety-critical engineering decisions.

## Dashboard previews

### Manufacturing overview
![Manufacturing overview](assets/manufacturing-dashboard.png)

### Materials, procurement and CNC planning
![Materials and CNC](assets/procurement-dashboard.png)

### Excel executive dashboard
![Excel executive dashboard](assets/excel-dashboard.png)

**Note:** The screenshots show the earlier chart-loading issue. Replace the first two images with fresh captures after running the corrected chart renderer.

## How the system works

```text
Excel master workbook (nine editable data sheets)
       │
       ▼
Python: validate existing records and relationships
       │
       ├──► normalized CSV datasets
       ▼
SQLite: linked manufacturing records
       │
       ▼
Python: OTD, FTR proxy, OTIF, routing and BOM analysis
       │
       ├──► HTML manufacturing dashboard
       ├──► HTML material / CNC dashboard
       ├──► Excel executive KPI report
       └──► exception and supplier review reports
```

Full architecture and source information: [Architecture](docs/ARCHITECTURE.md) · [Data dictionary](docs/DATA_DICTIONARY.md) · [Theory and references](docs/THEORY_AND_REFERENCES.md) · [Architecture presentation](presentation/Aerospace_Manufacturing_Architecture_And_References.pptx).

## Quick start (Windows / Python 3.11+)

Install Python, then open a terminal **in the repository root**:

```powershell
python -m pip install -r requirements.txt
python src/refresh_from_excel.py
python -m pytest -q
```

Open the results:

```powershell
Start-Process '.\outputs\dashboard.html'
Start-Process '.\outputs\materials_planning_dashboard.html'
Start-Process '.\outputs\Aerospace_KPI_Report.xlsx'
```

The Excel master is at [`excel/Aerospace_Manufacturing_Master.xlsx`](excel/Aerospace_Manufacturing_Master.xlsx). To change a scenario, edit an **existing row**, save and close the workbook, and rerun `python src/refresh_from_excel.py`. Alternatively, double-click `RUN_ON_WINDOWS.bat`. **Do not rerun `src/materials_engine.py` after editing Excel**: it resets the generated material/CNC datasets. See [Excel workflow](docs/EXCEL_WORKFLOW.md) for controlled-editing limitations.

## Engineering coverage

| Module | Implemented demonstration |
| --- | --- |
| Material procurement | Purchase orders, supplier metrics, costs, on-time and OTIF indicators |
| Traceability | Material-lot and certification review flags |
| Heat treatment | Alloy/temper request screening and review/hold status, **not** heat-treatment recipes or approvals |
| CNC process planning | Preliminary 3-, 4- and 5-axis candidate screening with manual review requirements |
| Engineering vs manufacturing BOM | Missing/extra items, quantity and revision discrepancies |
| Production routing | Planned vs actual operation hours by work center |
| Quality | Inspection-derived FTR proxy, defect categories and rework |
| Reporting | Offline Plotly HTML dashboards, Excel KPI report, CSV investigations |

## KPI definitions

- **On-time delivery (OTD):** percentage of completed work orders with actual finish on or before planned finish, per order.
- **First-time-right (FTR proxy):** percentage of work orders without any failed inspection; **not** an industry-certified first-pass yield measure.
- **Material OTIF:** percentage of procurement lines received on time and in full.
- **Routing variance:** `(actual operation hours - planned operation hours) / planned operation hours × 100`.
- **BOM exceptions:** missing/extra lines plus revision or quantity mismatches.

Example synthetic scenario: **1,200 work orders**, **6,000 routing operations**, **360 material PO lines**, **54.17% OTD**, **79.92% FTR proxy**, **22.78% material OTIF**, and **27 BOM exception lines**. Results change when valid source records are updated.

## Validation and technical documentation

- Automated tests: `python -m pytest -q`.
- Detailed engineering constraints: [Materials and CNC design](docs/MATERIALS_CNC_DESIGN.md).
- Dashboard design: [Light dashboard design](docs/LIGHT_DASHBOARD_DESIGN.md).
- Theoretical context: [Theory and references](docs/THEORY_AND_REFERENCES.md).
- Power BI modeling and DAX are **guides only**: [Power BI materials plan](docs/POWER_BI_MATERIALS_PLAN.md). No native `.pbix` report is included.

## Known limitations and roadmap

This is a local, single-user, read-only-report prototype. The Excel workflow edits existing rows; it does not yet support inserting or deleting records, live ERP/MES connections, model-driven AI agents, multiuser synchronization, or engineering release approval. CNC and heat-treatment outputs always require qualified engineering review.

**Recommended next extensions:** verified dashboard chart previews, broader Excel create/delete workflows, native Power BI, governed source-data versioning and deployment automation.
