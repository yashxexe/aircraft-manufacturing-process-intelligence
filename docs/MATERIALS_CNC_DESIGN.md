# Materials, Heat Treatment and CNC Planning — Engineering Design Notes

## Scope and traceability
The simulated flow is **part number → material PO → material lot / traceability ID → heat-treatment request → CNC feature assessment → screened machine recommendation → quality and production KPIs**. The pre-existing EBOM/MBOM and shop-floor work-order layer remains in the repository; the added modules join via `part_no`, not by assuming each PO maps to one work order.

## Material procurement
Fields include stock form, alloy, supplier ID, lead time, promised vs. received dates, certificate verification, received quantity and price. Material lot release must be held when its certificate is missing/pending or its supplier is not approved in the toy supplier register. `OTIF` is *on time AND received quantity >= ordered quantity per PO line*. This is distinct from manufacturing work-order OTD.

## Heat treatment decision support
The software DOES NOT specify furnace temperatures, soak duration, quench medium, ageing duration, transfer windows, material-property acceptance criteria or claims that any temper transition is feasible. Such work requires the drawing, stock form, current temper, controlled specification, qualified processor, lot traceability, validated process plan and responsible engineering approval. Even with marked-approved documents, a change of temper returns ENGINEERING_REVIEW. Requests received at the target temper return NO_TREATMENT_PROPOSED only when required checks pass, and *not* an actual process release. The simulated register of possible tempers is illustrative, NOT a valid specification-based conversion table.

## CNC axis selection — transparent screening
The machine catalogue uses fictional travel-envelope (largest dimension approximation), feature-direction capacity, axis count, hourly cost and availability. 3-axis, indexed 4-axis and simultaneous 5-axis are compared on a simplified feature-access model. Reject 3-axis if the part requires indexed rotation or continuous orientation; reject 4-axis if continuous orientation is required. More directions than simplified capability are screened out. Approximate setup and machining hours yield *ranking estimates only*, not quotation or CAM validation. Final selection requires machine kinematics/travel, cutter reach, orientation, collisions, workholding, fixture accessibility, toolpaths, tolerances, material removal, inspection and shop capability sign-off.

## Limitations
- Inputs are fictional deterministic examples, not engineering drawings or industrial data.
- Supplier approval and certificate verification are simplified Boolean/string states.
- Heat-treat route catalogue is only a way to trigger review pathways.
- Machine candidates and axis recommendations do NOT constitute manufacturing instructions.
- No material heat-treatment temperatures or times are provided.
- Financial units are illustrative EUR estimates.
- KPI results cannot be presented as real company/OEM performance.
