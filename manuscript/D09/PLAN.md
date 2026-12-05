# D09 Industrial Engineering and Large-Scale Manufacturing: volume plan

Task W16 (sub-run). Plan fixed 2026-12-05. A volume is finished when every chapter below is DONE.

## Scope reading taken (for the editor, X17)
`registers/COMPLETION-RUN-RULES.md` calls D09 "education and apprenticeship". `handoffs/decisions/DECISION-001` is in force and wins: D09 is "Industrial engineering and large-scale manufacturing". DECISION-001 places education and apprenticeship in A07 and A08 and community planning in A08. Because the run rules' topics are useful inside a works, D09 keeps them at the works level: chapter 7 (standard work, job instruction and apprenticeship in the shop) and chapter 11 (community planning and work organisation of production). They cite A07 ch 11 and A08 for schooling and for community governance and do not duplicate them.

## Title
How To Rebuild Humanity, Volume D09: Industrial Engineering and Large-Scale Manufacturing. Turning several workshops into a repeatable production system with pencil and paper: pace, balance, flow, layout, power, jigs, maintenance, safety, training, quality and scale-up.

## Reader
A works manager, foreman, planner or master craftsperson in a community with several workshops, mills or a small plant. Has D05 ch 1 (tolerances, gauges), A07 ch 1, ch 2, ch 4 and the shop skills of A04 and A09. No industrial engineering training is assumed.

## Prerequisites
- Chapter 1 before chapters 2, 5, 8, 9 and 10. Chapter 6 (safety) before any chapter that puts people near mechanised plant (3, 4, 9).
- Cited, not repeated: A04 (forging, layout), A05 ch 4 and ch 10 (shafts, belts, engines, boilers), A07 ch 1, 2, 4, 11, 12, A08 (B v08: labour, trade, governance), A09 (salvage, machine tools, mechanised farming), A10, D01 (iron), D02 (chemical process), D04 (electricity), D05 (precision, fits), D07 (transport, depots), D10 (measurement), C volumes for disruption responses.

## Regional note
Baseline sources are central Alberta. Shift length, heating, daylight and frozen-ground effects on water power and transport are labelled "central Alberta".

## Content limits for this volume
- No weapons, explosives or munitions manufacture. Large-scale chemical processes are planning-level only; synthesis detail is in D02 and subject to its limits.
- Pace and quota rules always follow safety: breaks and guards are set before takt (ch 1, ch 6).
- Worked data sets are invented and labelled as such.

## Sources
- B = `central-alberta-library/`: v09-c02 steel and machine tools and addenda, v09-c05 mechanised farming and fertiliser (scale parts), v08-c04 community logistics and v08-c03 economy (A08 owns), v07-c06 literacy and records.
- D = `development/D09/D09-ch1-20261204T090000Z-production-flow-and-process-control-arithmetic.md` (folded whole into ch 1; its proposed chapters absorbed here).
- Script: `manuscript/D09/calc/D09_flow_calc.py`.

## Chapters

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-production-flow-and-process-control-arithmetic.md | Production flow and process control: takt, balance, queues, learning curves, charts and sampling | Setting the pace, balancing a line, predicting stock and lead time, planning labour as people learn, charting a process and sampling lots. | D (all). Cite D05 ch 1, A07 ch 1, A08. | DONE |
| 2 | ch02-factory-layout-material-flow-and-handling.md | Factory layout, material flow and bulk handling | Siting, flow diagrams, distance-weighted layout, stores, bulk handling by hand, barrow, tram and crane. | D §20. Cite D07 ch 10, A06, A09 ch 2. | DONE |
| 3 | ch03-power-distribution-in-a-works.md | Power distribution in a works | Water, steam, engine and electric power to many machines: line shafts, belts, clutches, load and loss arithmetic. | B v09-c02. Cite A05 ch 4 and ch 10, D04, D05. | DONE |
| 4 | ch04-jigs-fixtures-patterns-and-repetition-tooling.md | Jigs, fixtures, patterns and repetition tooling | Making repeat parts: drill jigs, fixtures, pattern and mould making, gauges, standard part families. | B v09-c02. Cite D05, D01. | DONE |
| 5 | ch05-maintenance-planning-spares-and-reliability.md | Maintenance planning, spares and reliability | Failure rates, spares holdings, planned stops, condition checks, machine logs. | D §20. Cite D05, A09. | DONE |
| 6 | ch06-safety-management-for-mechanised-shops.md | Safety management for mechanised shops | Guards, lockout, fire and dust, noise, heat, fatigue, injury records, stop-work authority. | B v09-c02, A03 cross-ref. Cite A03, A01. | TODO |
| 7 | ch07-standard-work-job-instruction-and-apprenticeship.md | Standard work, job instruction and apprenticeship in the shop | Writing a job as steps, teaching it in four stages, apprentice progression, skill records. | D §20, B v07-c06 §7, v08-c03 §9. Cite A07 ch 11, A08. | DONE |
| 8 | ch08-production-planning-capacity-and-inventory.md | Production planning, capacity and inventory | Demand to schedule, capacity arithmetic, stock levels, reorder rules, exchange of goods. | B v08-c03, c04. Cite A08, D07 ch 11. | TODO |
| 9 | ch09-scale-up-batch-and-continuous-processes.md | Scale-up: batch and continuous processes, yield and mass balance | Moving from workshop to plant, mass and energy balance, yield, batch against continuous. | D §20. Cite D02, D01, D06. | TODO |
| 10 | ch10-quality-systems-traceability-and-interchangeable-parts.md | Quality systems, traceability and interchangeable parts | Batch records, lot numbers, inspection plans, standard sizes and thread series. | D §12, §15. Cite D05, D10. | TODO |
| 11 | ch11-community-planning-and-work-organisation.md | Community planning and work organisation of production | Labour budgets, shifts and rotation, fair credit for work, committees, balancing works against the community's needs. | B v08-c01, c03, c04. Cite A08, A07 ch 11. | TODO |
| 12 | ch12-printable-forms-tables-and-fault-finding.md | Printable forms, tables and fault-finding | Collected blank sheets, constants and symptom tables. | All chapters. Cite A10. | TODO |

## Writing notes for later runs
- Constants in ch 1 (control-chart A2, D3, D4) are first-principles values checked to 3 places against one web table only for d2.
- Every `[UNVERIFIED]` item is listed for X18.
