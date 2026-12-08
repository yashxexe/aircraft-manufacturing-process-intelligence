# Theory and references

This project is a **synthetic portfolio case study**. The materials below are conceptual/theoretical references identified while preparing the presentation, **not** evidence that the author used any specific aircraft OEM standard, drawing, controlled heat-treatment recipe or industrial system.

1. **NIST — Digital Thread for Manufacturing**. Background for connecting product/manufacturing information and traceability. https://www.nist.gov/programs-projects/digital-thread-manufacturing
2. **NIST — Reference architecture to integrate heterogeneous manufacturing systems for the digital thread**. Conceptual support for integrated manufacturing datasets. https://www.nist.gov/publications/reference-architecture-integrate-heterogeneous-manufacturing-systems-digital-thread
3. **NASA — Configuration Management (Systems Engineering Handbook)**. General concepts of baselines, change controls and traceability; not a claim of NASA compliance. https://www.nasa.gov/reference/6-5-configuration-management/
4. **Microsoft Learn — Understand star schema and the importance for Power BI**. Reference for the **future Power BI extension**; the current release contains no `.pbix`. https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
5. **DoD — Manufacturing and Quality Engineering Body of Knowledge, Chapter 3 (2025)**. Context for first-pass yield concepts; the implemented project deliberately uses its own explicitly documented **order-level no-failed-inspection FTR proxy**. https://www.cto.mil/wp-content/uploads/2025/07/MQBOK-Ch-3-TMRR-2025-07-21-Cleared.pdf

## Implementation-specific KPI definitions
- OTD: percentage of completed work orders with actual finish <= planned finish (unweighted by units)
- FTR: percentage of work orders without **any** failed inspection; a proxy, not a standard first-pass yield measure
- Material OTIF: PO lines received by due date **and** in full
- Routing variance: (actual hours - planned hours) / planned hours
- BOM exceptions: missing/extra lines plus revision or quantity mismatches

See `docs/ARCHITECTURE.md`, `docs/MATERIALS_CNC_DESIGN.md` and `docs/EXCEL_WORKFLOW.md` for implemented mechanics and safety limitations.
