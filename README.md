# Aircraft Manufacturing Process Intelligence | Procurement → Material Traceability → Heat Routing → CNC Selection → Shop Floor → Quality

**Portfolio case study by Yashwanth Kesavalalu Jagadeesh**  
**Status:** runnable synthetic prototype; engineering assumptions documented. Not an OEM production system.

## Business problem
Manufacturing process planning is fragmented when engineering BOMs, manufacturing BOMs, production routings, tool allocation and inspection findings live in separate systems. This case study models the full traceable chain and highlights release risks, shop-floor performance, rework and quality.

## Domain relevance
Aircraft structural details/assemblies, process planning, vendor coordination, shop-floor routing, tool/jig planning and quality management in an AS9100D-style environment. **Synthetic records only; no employer/customer data.**

## Expanded materials, heat-treatment & CNC planning modules
- Synthetic procurement and traceability including material purchase orders, certificates, supplier status, lot holds and OTIF
- Aluminium heat-treatment routing **review flags only**; no temperatures/times/recipes or unapproved temper changes
- Explainable 3/4/5-axis candidate screening with envelope, feature accessibility, indexed rotation and cost estimates
- New offline multi-chart dashboard, SQL investigations, Power BI DAX build guide and automated tests
- Technical safety and decision limitations in `docs/MATERIALS_CNC_DESIGN.md`

## Deliverables
- 10 linked datasets, 1,200 work orders, 6,000 routing operations, EBOM/MBOM structures and inspection records
- Executable pandas KPI/reconciliation engine and SQLite queries
- Offline interactive HTML dashboard and exception review CSV
- Power BI DAX measures and build instructions
- Automated tests, documented business assumptions and CI

## Quick start (Python 3.11+)
```bash
python -m pip install -r requirements.txt
python src/materials_engine.py
python src/build_db.py
python src/analyze.py
python src/dashboard.py
python src/materials_analytics.py
python src/materials_dashboard.py
python -m pytest -q
```
Open `outputs/dashboard.html` and `outputs/materials_planning_dashboard.html` in a browser.

**Power BI:** `docs/POWER_BI_MATERIALS_PLAN.md` includes a model and DAX measures; a native `.pbix` report is **not included**. Machine selection is preliminary engineering screening only, and the heat-treatment module does not approve any process route.

## Repo navigation
`data/` synthetic sources · `src/` ETL/analytics/dashboard · `sql/` business queries · `docs/` architecture and walkthrough · `outputs/` generated deliverables · `powerbi_dax.txt` optional measures.

## Evidence / limitations
Results are derived from fixed-seed synthetic data, not real aerospace production KPIs. FTR is defined as no failed inspection at order level. The project is not certified, validated for safety-critical release, or deployed to a manufacturer.

## Excel + Python + SQL + HTML integrated edition

Edit the **master Excel data source**, validate and import it into Python-generated analytics and SQLite, then refresh **both HTML dashboards and the Excel KPI report**.

```powershell
python -m pip install -r requirements.txt
python src/refresh_from_excel.py
python -m pytest -q
```

Open `excel/Aerospace_Manufacturing_Master.xlsx` to edit the scenario, and `outputs/Aerospace_KPI_Report.xlsx` to view the generated Excel summary. See [`docs/EXCEL_WORKFLOW.md`](docs/EXCEL_WORKFLOW.md) for controlled-editing rules, scope, reproducibility and important safety limitations.

**Do not run `src/materials_engine.py` after editing Excel**: it resets synthetic materials/CNC scenario CSVs.

### Windows users

First install the requirements: `python -m pip install -r requirements.txt`. To refresh from the Excel master, save/close the workbook and double-click [`RUN_ON_WINDOWS.bat`](RUN_ON_WINDOWS.bat). No extra Excel Python package is required for the supplied master and report templates. This edition supports editing **existing rows** only, not adding/removing records.

> **Portfolio accuracy:** Python analytics, SQLite, editable Excel inputs, HTML dashboards, and an Excel KPI report are implemented. A `.pbix` report, enterprise ERP/MES integration, multiuser synchronization, industrial process approval, and live AI copilot are not included in this repository.

## Bright executive dashboard (light theme)

The report now includes an original bright, card-based design inspired by clear mobile/desktop design conventions. The HTML reports have sidebar navigation and responsive KPI cards; the Excel KPI output includes a `Light_Dashboard` sheet with linked cards and charts.

Open `outputs/dashboard.html`, `outputs/materials_planning_dashboard.html`, and the `Light_Dashboard` worksheet in `outputs/Aerospace_KPI_Report.xlsx`. Detailed design notes: `docs/LIGHT_DASHBOARD_DESIGN.md`.
