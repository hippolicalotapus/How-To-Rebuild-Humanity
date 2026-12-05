# D08 Communications, Computing and Information Technology: volume plan

Task W16 (sub-run). Plan fixed 2026-12-05. A volume is finished when every chapter below is DONE.

## Scope reading taken (for the editor, X17)
`registers/COMPLETION-RUN-RULES.md` calls D08 a "pocket manual". `handoffs/decisions/DECISION-001` is in force and wins: D08 is "Communications, computing and information technology". DECISION-001 places the pocket manual in A10. To keep what the run rules wanted, chapter 12 of this volume is a pocket digest of the highest-value procedures of D08 itself, written last, and it points to A10 for the collection-wide pocket reference. The one existing draft (`development/D08`, line-of-sight signalling, Morse and check digits) matches the DECISION-001 title.

## Title
How To Rebuild Humanity, Volume D08: Communications, Computing and Information Technology. Carrying a correct message by light, sound, wire and radio; keeping records that survive; calculating by hand and by machine; and recovering, repurposing and protecting salvaged electronics and the information on them.

## Reader
A community's signals keeper, clerk, teacher, electrician or tinkerer who must move messages and records between places and keep numbers and archives right. Has worked through A07 ch 2 (arithmetic), ch 4 (units) and ch 12 (paper, ink, records), and has the basic electrical safety of D04 ch 1 for chapters 4 to 10. No computing background is assumed. Where a job needs a trained person (a mast near power lines, a transmitter licence question, a mains-powered salvage rack) the chapter says so.

## Prerequisites
- Chapter 1 before chapters 2 and 3. Chapter 3 (error checks, records) before chapters 8 to 11.
- Chapters 4 to 6 need D04 ch 1 (electrical safety, circuit calculation) first.
- Cited, not repeated: A01 (fire, signal fires, being found), A04 (measurement, cordage, glass, polished metal), A05 ch 12 (couriers and messages, operating level), A07 ch 2 to 4, ch 12, A08 (B v08: governance and who may send what, trade, logistics), A09 ch 1 and v09-c03 (salvage and electronics; B baseline), A10 (reference tables, pocket reference), D04 (power, wire, batteries), D05 (dimension control for mounts), D07 (couriers, roads, route cards), D10 (instruments, optics, measurement), C03 and C04 (grid and solar-storm loss: why electric links may be unavailable), C12 (government and economic collapse), C13 (restart order).

## Regional note
Baseline sources are central Alberta (about 53 N). Range figures are geometric and place-free; daylight, haze, snow, and winter cold affect light signalling and battery capacity. Those effects are labelled "central Alberta" when used.

## Content limits for this volume
- No weapon, explosive or military signalling content. Security content is defensive only: authentication of messages, protection of records, integrity of salvaged media, safe handling.
- Radio: transmitting rules and licensing differ by place and by time; chapter 5 states the interference and safety issues and does not assume any regulator survives. No jamming or interception techniques.
- Mains and high-voltage work: salvaged equipment is treated as live and dangerous until proved otherwise (ch 10). Lightning and mast work: warnings first (ch 4, 5, 6).

## Sources
- B = `central-alberta-library/` (all owned by A volumes; D08 reuses only the design and planning material): v09-c03-electronics-computing and its addenda (A09 owns; D08 deepens), v07-c06-literacy-education-records and addenda (A07 ch 12), v08-c04-community-logistics (A08), v05 communication and engine chapters for power cross-references.
- D = `development/D08/D08-ch1-20261204T090000Z-line-of-sight-signalling-morse-timing-and-check-digits.md` (folded whole into ch 1 and ch 3; its proposed chapter list absorbed here).
- Script: `manuscript/D08/calc/D08_signalling_calc.py` (copied from `review/calc/`).

## Chapters

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-line-of-sight-signalling-morse-and-check-digits.md | Line-of-sight signalling: range, mirrors, flags, Morse and check digits | How far two stations can see, mirror beams, Morse timing, relay-line delay, and a simple check on hand-copied numbers and grids. | D (all). Cite A01, A07 ch 4, D05, C03, C04. | DONE |
| 2 | ch02-sound-beacons-and-relay-line-operation.md | Sound, beacons and running a relay line | Drums, horns and bells, fire and smoke beacons, night lamps, agreed code tables, station duty rosters, and failure handling for a chain of stations. | D §10 to §14 (extended). B v05 comms items, v08-c04 (roster ideas). Cite A01 (fire), A08, D07. | DONE |
| 3 | ch03-codes-records-authentication-and-error-checking.md | Codes, records, authentication and error checking | Message formats, number groups, check digits and parity beyond ch 1, ledgers and indexes, authentication of senders, protecting records from tampering and loss (defensive only). | D §9, §14. B v07-c06 and addenda. Cite A07 ch 12, A08. | DONE |
| 4 | ch04-wire-telegraph-and-line-building.md | Wire telegraph and line building | Single-wire and earth-return telegraph, keys, sounders, relays, insulators and poles, line resistance arithmetic, lightning protection. | B v09-c03. Cite D04 ch 1 and wire chapters, D01 for iron wire, D07 for routes. | DONE |
| 5 | ch05-radio-basics-and-field-stations.md | Radio basics and field stations | Spark-free continuous-wave transmitters and receivers, antennas and ranges, mast safety, shared-frequency etiquette, power budget. | B v09-c03. Cite D04, D10 ch 11. | DONE |
| 6 | ch06-power-batteries-grounding-and-lightning-for-equipment.md | Power, batteries, grounding and lightning protection for equipment | Small solar and battery systems for communications loads, charge budgets, cold derating, grounding and surge protection. | B v09-c03. Cite D04, A05 ch 1, C03, C04. | TODO |
| 7 | ch07-printing-duplication-and-distribution.md | Printing, duplication and distribution of information | Block and movable-type printing, stencils, ink, paper handling, edition control, and a distribution route. | B v07-c06 and addenda. Cite A04, A07 ch 12, D07. | TODO |
| 8 | ch08-calculating-aids-slide-rules-tables-and-mechanical-calculators.md | Calculating aids: tables, slide rules and mechanical calculators | Logarithm and function tables, slide rule construction, abacus and counting boards, adding machines. | B v07-c01. Cite A07 ch 2, ch 3, D05. | TODO |
| 9 | ch09-computing-from-first-principles.md | Computing from first principles | Binary, logic, relay and transistor logic, memory, a small stored-program machine on paper, algorithms and flowcharts. | B v09-c03. Cite D04, A07 ch 2. | TODO |
| 10 | ch10-salvaged-computers-and-electronics-assessment-and-reuse.md | Salvaged computers and electronics: assessment, data recovery and reuse | Safe handling, power-on tests, battery and capacitor hazards, data-media triage, repurposing, and defensive protection of what is recovered. | B v09-c03 and addenda, v09-c06. Cite A09 ch 1, D04, C03. | TODO |
| 11 | ch11-data-storage-archives-and-courier-networks.md | Data storage, archives and courier networks | Paper, film and microform retention, archive rooms, copy rules, indexing, mail and courier networks as the community's data link. | B v07-c06 and addenda, v08-c04. Cite A07 ch 12, A08, D07. | TODO |
| 12 | ch12-pocket-digest-of-highest-value-procedures.md | Pocket digest of the highest-value procedures (written last) | One-page-each digests of the procedures in chapters 1 to 11 worth carrying, with the numbers needed. | All chapters 1 to 11. Cite A10 for the collection-wide pocket reference. | TODO |

## Writing notes for later runs
- Chapter 12 is written only after chapters 1 to 11 are DONE, so its digest copies verified numbers.
- Every chapter's `[UNVERIFIED]` items are listed for X18. Ch 1 constants (Earth radius, Sun angle, refraction coefficient, irradiance, reflectance) are unchecked against a primary source.
