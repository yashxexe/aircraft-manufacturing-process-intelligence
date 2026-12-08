# Power BI manufacturing-materials expansion

**No .pbix is included.** The HTML dashboard is functional; use Power BI Desktop to create a native report and verify all measures.

## Import tables (Get Data → Text/CSV)
`material_purchase_orders`, `material_lots`, `material_suppliers`, `heat_treatment_requests`, `machining_features`, `machining_recommendations`, `machine_catalog`, and `parts` from `data/`. Set date and numeric types explicitly. Create relationships `material_purchase_orders[po_id]` 1→* `material_lots[po_id]`, `material_suppliers[supplier_id]` 1→* `material_purchase_orders[supplier_id]`, `parts[part_no]` 1→* `material_purchase_orders[part_no]`, `machining_features[planning_id]` 1→1 `machining_recommendations[planning_id]`. Beware that part numbers can appear in many POs and machining plans; avoid ambiguous propagation paths.

## DAX measures (after converting types)
```dax
Material Spend EUR = SUMX(material_purchase_orders, material_purchase_orders[received_qty] * material_purchase_orders[unit_cost_eur])
Material PO Lines = COUNTROWS(material_purchase_orders)
Material On Time % = DIVIDE(COUNTROWS(FILTER(material_purchase_orders, material_purchase_orders[received_on] <= material_purchase_orders[promised_on])), [Material PO Lines])
Material OTIF % = DIVIDE(COUNTROWS(FILTER(material_purchase_orders, material_purchase_orders[received_on] <= material_purchase_orders[promised_on] && material_purchase_orders[received_qty] >= material_purchase_orders[order_qty])), [Material PO Lines])
Traceability Hold Lots = COUNTROWS(FILTER(material_lots, material_lots[quarantine_status] = "Hold"))
Heat Route Review Count = COUNTROWS(FILTER(heat_treatment_requests, heat_treatment_requests[route_decision] = "ENGINEERING_REVIEW"))
CNC Manual Review Count = COUNTROWS(FILTER(machining_recommendations, machining_recommendations[selection_status] = "MANUAL_REVIEW"))
```

## Suggested pages
1. **Executive overview:** procurement OTIF, spend, certificate hold backlog, heat engineering reviews, CNC review queue.
2. **Procurement:** on-time and OTIF by supplier and month; high-spend late receipts.
3. **Material traceability & heat treatment:** lot hold table and request route status slicers.
4. **CNC selection:** axis usage, feasibility review queue, cost screening and machine catalogue.
5. **Existing shop-floor reporting:** link to EBOM/MBOM discrepancy findings and work-order OTD/FTR; use clear caveat that planning rows are simulations, not actual realized production steps.

## Validation
Cross-check unfiltered DAX totals against `outputs/material_planning_metrics.json`. Save the verified report as a Power BI Desktop `.pbix` file and add screenshots to the repository. Do not mark the Power BI report as completed unless created and checked.
