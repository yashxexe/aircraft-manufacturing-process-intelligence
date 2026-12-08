# Interview walkthrough — use only after studying and running

**Business problem:** A fictional aerospace manufacturer has procurement, traceability, manufacturing and quality data in disconnected files. Buyers want reliable supplier deliveries; engineers want traceable material release and approved heat routes; planners need defensible machine choice and transparent KPIs.

**My demonstration:** Data is generated deterministically, ingested to SQLite, analysed with pandas/SQL and visualised with Plotly. I can trace simulated PO lines into material lots and route requests and explain why an item is held. A machine candidate is ruled out because of envelope, indexed rotation or tool-orientation screening.

**Key questions to prepare:**
1. What is the difference between PO-line OTIF and work-order OTD?
2. Why should a missing certificate put a lot on hold?
3. Why is Al 7075-T6 not automatically convertible to another temper in software?
4. Why might a 3-axis be cheaper but invalid for a feature requiring rotational access?
5. What machine/CAM information is missing before real process release?
6. How do you validate measures in Power BI against Python results?
7. Why is an external heat-treatment supplier qualification not just a Boolean in real practice?

**Integrity:** Call this a self-directed *synthetic engineering portfolio case study*. Do not describe the synthetic counts as former employer achievements, and do not claim the AI designed heat-treatment recipes.
