# Synthetic data dictionary

All data is generated for portfolio demonstrations; no OEM, supplier or confidential records.

| Table | Column | Rows | Blank values |
|---|---|---:|---:|
| `assemblies` | `assembly_id` | 18 | 0 |
| `assemblies` | `description` | 18 | 0 |
| `assemblies` | `programme` | 18 | 0 |
| `engineering_bom` | `assembly_id` | 270 | 0 |
| `engineering_bom` | `part_no` | 270 | 0 |
| `engineering_bom` | `required_qty` | 270 | 0 |
| `engineering_bom` | `revision` | 270 | 0 |
| `inspections` | `inspection_id` | 2067 | 0 |
| `inspections` | `work_order` | 2067 | 0 |
| `inspections` | `inspection_type` | 2067 | 0 |
| `inspections` | `result` | 2067 | 0 |
| `inspections` | `defect_code` | 2067 | 1807 |
| `inspections` | `disposition` | 2067 | 0 |
| `inspections` | `rework_hours` | 2067 | 0 |
| `manufacturing_bom` | `assembly_id` | 266 | 0 |
| `manufacturing_bom` | `part_no` | 266 | 0 |
| `manufacturing_bom` | `issued_qty` | 266 | 0 |
| `manufacturing_bom` | `revision` | 266 | 0 |
| `operations` | `operation_id` | 6000 | 0 |
| `operations` | `work_order` | 6000 | 0 |
| `operations` | `sequence` | 6000 | 0 |
| `operations` | `operation` | 6000 | 0 |
| `operations` | `planned_hours` | 6000 | 0 |
| `operations` | `actual_hours` | 6000 | 0 |
| `operations` | `work_center` | 6000 | 0 |
| `order_bom` | `work_order` | 17720 | 0 |
| `order_bom` | `part_no` | 17720 | 0 |
| `order_bom` | `required_qty` | 17720 | 0 |
| `parts` | `part_no` | 150 | 0 |
| `parts` | `family` | 150 | 0 |
| `parts` | `material` | 150 | 0 |
| `parts` | `standard_hours` | 150 | 0 |
| `parts` | `unit_cost` | 150 | 0 |
| `parts` | `revision` | 150 | 0 |
| `tool_usage` | `work_order` | 2400 | 0 |
| `tool_usage` | `operation_id` | 2400 | 0 |
| `tool_usage` | `tool_id` | 2400 | 0 |
| `tools` | `tool_id` | 37 | 0 |
| `tools` | `tool_type` | 37 | 0 |
| `tools` | `calibration_due` | 37 | 0 |
| `tools` | `status` | 37 | 0 |
| `work_orders` | `work_order` | 1200 | 0 |
| `work_orders` | `assembly_id` | 1200 | 0 |
| `work_orders` | `quantity` | 1200 | 0 |
| `work_orders` | `planned_finish` | 1200 | 0 |
| `work_orders` | `actual_finish` | 1200 | 0 |
| `work_orders` | `status` | 1200 | 0 |
| `work_orders` | `labor_hours` | 1200 | 0 |
| `work_orders` | `rework_hours` | 1200 | 0 |
