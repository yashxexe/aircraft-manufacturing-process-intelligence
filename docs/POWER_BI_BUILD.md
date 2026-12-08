# Build real interactive Power BI .pbix (manual desktop steps)

A `.pbix` cannot be generated or verified in this environment. The included browser HTML dashboard **is fully interactive**, but it is not Power BI.

1. Install Power BI Desktop on Windows.
2. Get Data → Text/CSV → load datasets from `data/` (use Transform Data).
3. Assign proper date, decimal, and whole-number types.
4. Set one-to-many relationships using documented IDs; avoid auto-relationship ambiguity.
5. Create measures from `powerbi_dax.txt`; test them against `outputs/metrics.json`.
6. Page 1: Executive KPI cards and trends. Page 2: Operational or vendor exceptions. Page 3: Drill-down table filtered by selected entity.
7. Validate KPI counts, totals, and date filters. Save as `.pbix`.
8. Capture dashboard screenshots and add to `docs/screenshots/` in your GitHub repository.

Always label metrics as synthetic; do not claim a finished Power BI artifact until these steps are complete.
