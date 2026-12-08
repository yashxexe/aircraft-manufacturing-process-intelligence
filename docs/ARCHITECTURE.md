# Technical design and engineering assumptions

## Architecture
10 relational CSV tables -> SQLite import -> pandas reconciliation -> KPI JSON + exception queue -> Plotly offline HTML dashboard / optional Power BI.

## Grain and keys
- assembly: one row per structural assembly; engineering_bom and manufacturing_bom: assembly x part.
- work_orders: one row per completed production order; operations: order x routing step.
- inspections: inspection records, multiple per order.
- tool_usage: order x operation x tool; tools: tool master.

## Business rules
- OTD: actual completion on or before planned finish, per order, not weighted by quantity.
- FTR: no failed inspections on any inspection record for a work order. This is a conservative proxy, not a certified industry definition.
- BOM exceptions: missing MBOM lines, unexpected lines, quantity and revision mismatches.
- Routing variance compares actual vs planned hours; it is NOT OEE or equipment utilization.
- Calibration dates are fictional; no aviation airworthiness, safety or regulatory determination is made.

## User stories
1. As a manufacturing process planner, I want mismatch queues before order release.
2. As a production engineer, I want routing hour variances by work centre.
3. As a quality manager, I want inspection failure and rework trends.
4. As a tooling planner, I want to identify tool allocation and calibration review candidates.

## Acceptance criteria
- All ten tables import without errors.
- Every mismatch has assembly and part references.
- KPI exports match recomputed source records.
- No confidential employer records or proprietary aircraft drawings.
