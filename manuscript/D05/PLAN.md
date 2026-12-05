# D05 Mechanical Engineering and Precision Manufacturing: volume plan

Plan fixed 2026-12-05 by the D05 writer. A volume is finished when every chapter below is DONE. Status values: TODO, PART n, DONE.

## Scope reading taken
`registers/COMPLETION-RUN-RULES.md` lists D05 as "agriculture". `handoffs/decisions/DECISION-001-collection-d-scope-and-bc-chapter-lists.md` is in force and names D05 "Mechanical engineering and precision manufacturing" (and D06 "Advanced agriculture, genetics and seed preservation"). This plan follows DECISION-001, as `manuscript/D04/PLAN.md` does. The one existing draft in `development/D05/` (dimensional control and fits) matches that title. Agricultural tools (`development/AGRICULTURAL-TOOLS-001.md`) belong to D06 and are not planned here.

## Title
How To Rebuild Humanity, Volume D05: Mechanical Engineering and Precision Manufacturing. How to make machine parts that fit, carry load and last: shop safety, lifting and pressure, measurement and fits, strength and fasteners, bearings, transmission, gears, screws, the lathe and drill, other machining, pumps and hydraulics, and the inspection and maintenance that keep a workshop's machines running, built from salvage and forged or cast stock first and from machined parts where the shop can make them.

## Reader
The person a community has chosen as its mechanic, millwright or toolroom keeper. The reader has worked through A05 ch 4 (shafts, bearings, belts and driven machines) and ch 10 (engines and steam), can do the algebra and trigonometry of A07 ch 2 and ch 3, has a bench, files, a drill, a forge (D01 ch 9) and the measuring tools of D01 ch 2, and has time to test every part before it carries a load. No formal training is assumed. Where a job needs a specialist, a second checker or a test the reader cannot make, the chapter says so.

## Scope
In scope: workshop safety, guarding and lock-out; lifting, rigging, structural loads and pressure vessels in general; tolerances, fits, thermal growth and measuring tools; strength of materials for machine parts, shafts, keys, bolts, rivets and springs; plain and rolling bearings and lubrication; belts, chains, clutches and couplings; gears and gear cutting; screw threads, lead screws and screw cutting; building and using a lathe and drill; shaping, milling, grinding, sheet and wire work and casting patterns with machining allowances; pumps, hydraulic and pneumatic hand tools and valves; inspection, fault-finding, maintenance and printable tables.

Out of scope, and where it lives: electrical machines and wiring (D04); iron, steel making and heat-treatment recipes (D01 and A04); casting, rolling and wire drawing at foundry scale (D09 and A09 ch 5 and ch 6); engines, boilers and steam plant in full (A05 ch 10); large timber and masonry structures (A06); agricultural machinery (D06); vehicles (D07); weapons, explosives, firearms and ammunition are excluded from the whole collection.

## Safety class
**High.** Rotating machinery, lifted loads, stored pressure and heat are all in scope. Rules:
- D05 ch 1 and ch 2 come first and are cited at the head of every later chapter.
- Pressure-vessel and boiler work is limited to inspection, hydrostatic test with water, and low-pressure use; boilers are A05 ch 10.
- Nothing is sized for lifting people, braking vehicles or holding pressure above the limits of ch 2 without specialist review, stated in each chapter.
- Every worked number is re-run in a script under `manuscript/D05/calc/`; every number not checked against a source carries `[UNVERIFIED]`.
- No weapon, explosive or projectile content. No illicit-drug or toxin content.

## Prerequisites
- Chapter 1 before everything; chapter 2 before any lift or pressure test; chapter 3 before any chapter that states a fit or asks for a measurement; chapter 4 before chapters 5 to 8; chapter 8 before chapter 9 (screw cutting on the lathe); chapter 9 before chapter 10.
- From other volumes (cited, not repeated): A05 ch 2 (wheels, gearing, mill), A05 ch 4 (shaft design, belts), A05 ch 10 (boilers, engines); A07 ch 1 (length standard, units and error), A07 ch 2 and ch 3 (algebra, trigonometry), A07 ch 6 (principles of force and work); A04 vol 4 ch 1 (hand tools) and ch 2 (forging, tempering); A06 vol 6 ch 1 (timber), ch 4 (wells and pumps); D01 ch 2 (measuring and marking), ch 5 (salvaged tools and metal), ch 9 (forge), ch 10 (heat treatment), ch 11 (making edge tools); D04 ch 1 (electrical isolation), ch 7 (motors); A03 for crush, burn and eye injury; A08 for who may authorise lock-out and keeps the incident log.

## Regional note
The baseline sources were written for central Alberta (about 53° N: long cold winters, brittle steel at −30 °C, frozen ground under footings and cribbing, ice in water lines). Figures that depend on place are labelled "central Alberta" and followed by the method to re-derive them elsewhere. Almost all of D05 is place-independent.

## Cross-references to other volumes, by D05 chapter
| D05 chapter | A04 | A05 | A06 | D01 | D04 |
|---|---|---|---|---|---|
| 1 Shop safety | ch 1 (hand tools) | ch 4, ch 5, ch 10 (belt guarding, fire, CO) | ch 6 (fire safety) | ch 9 (forge) | ch 1 (isolation) |
| 2 Lifting and pressure | ch 2 (forged chain) | ch 2, ch 3, ch 10 (boilers, tackle at mills) | ch 1, ch 4, ch 5 | ch 5 | ch 1 |
| 3 Dimensional control | ch 1, ch 2 | ch 1 (length standard A07) | ch 1 | ch 2, ch 5, ch 10 | ch 3 (instruments) |
| 4 Strength and fasteners | ch 2 | ch 4 | ch 1 (timber) | ch 5, ch 10 | ch 5 (windings) |
| 5 Bearings | ch 2 | ch 4 | | ch 5 | ch 7 (motor bearings) |
| 6 Belts, chains, couplings | ch 5 (cordage, leather) | ch 4 | | | ch 7 |
| 7 Gears | ch 1 | ch 2 (wooden gearing) | ch 5 (mills) | ch 11 | |
| 8 Screws and threads | ch 2 | | | ch 2 | |
| 9 Lathe and drill | ch 2 | ch 4 | | ch 11 | |
| 10 Other machining and casting patterns | ch 2, ch 3 | | | ch 8, ch 11 | |
| 11 Pumps, hydraulics, pneumatics | | ch 3, ch 10 | ch 4 | | |
| 12 Maintenance and tables | | ch 10 | | | ch 12 |

## Sources
- B = `central-alberta-library/v05-c04-engines-machines.md` (A05 ch 10): Part 0 (safety), Part 4 (pumps, belts, line shafts), Part 5 (boilers, hydro test), used in ch 1, 2, 6, 11. Also `v05-c01-water-wind-power.md` (wheel and gearing, A05 ch 2) for gear and bearing cross-references, and `v04-c01-hand-tools.md`, `v04-c02-blacksmithing-metallurgy.md` for forged parts.
- D = `development/D05/D05-ch1-20261204T070000Z-dimensional-control-fits-and-screw-measurement.md`: folded whole into ch 3, with its proposed next chapters (section 20 of the draft) distributed over ch 5 to ch 11.
- L = loose files: `development/MECHANICS-001.md` (items 053 to 059: lever, ramp, pulley, wheel and axle, plain bearing, drum and crank, gear ratio), `development/MECHANICS-002.md` (items 060 to 066: peg gear, belt drive, waterwheel model, water power survey, wind rotor, grain milling, shaft power), `development/WATER-ENGINEERING-001.md` (items 067 to 071: piston pump, Archimedes screw, chain pump, hydraulic ram, gravity distribution; items 072 to 074 go to A06).
- Calculation scripts: `manuscript/D05/calc/`. `review/calc/D05_fits_calc.py` is the earlier script, extended into `ch03_fits_calc.py`.
- Open verification items from the D draft (ISO 286 values read only from secondary excerpts; workshop capability bands; hand-made screw wear; three-plate flatness; tempering colour; straightedge support points) go into ch 3; see its section 22.

## Chapters

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-shop-safety-and-guarding.md | Shop safety, guarding and lock-out | The hazards of a mechanical workshop and the rule for each, abrasive wheels and flywheels with rim-speed and stored-energy arithmetic, coasting and stopping, noise and fume, guards from salvage, emergency stops, lock-out, lifting by hand, and shop injury response. | B Part 0, §1.3, §4.2; D draft §18 (risks); L MECHANICS-002 item 061 (guard nip points), item 066 (isolate before adjusting). Cite D04 ch 1, D01 ch 9, A05 ch 4, ch 5, ch 10. | DONE |
| 2 | ch02-lifting-structural-loads-and-pressure-vessels.md | Lifting, rigging, structural loads and pressure vessels | Levers, tackle, sling angles, beams and poles, safety factors and proof testing of salvaged tackle, cribbing, jacks, gin poles and shear legs, shock loads, and pressure vessels: thin-wall stress, why air tests kill, inspection, hydrostatic test and safety devices, water pressure and gate loads. | B Part 0 (lifting), Part 5 (§5.1, §5.2, §5.4, §5.6, §5.8). L MECHANICS-001 items 053 to 055, MECHANICS-002 item 061, WATER-ENGINEERING-001 items 070, 071. | DONE |
| 3 | ch03-dimensional-control-fits-and-measuring.md | Dimensional control, tolerances, fits and measuring tools | Choosing a tolerance, ISO 286 limits and fits at hole basis, thermal growth and shrink fits, measurement errors, vernier and screw micrometer, three-plate flat surfaces, go/no-go gauges, with a batch sheet. | D draft (all, §1 to §19). Script D05_fits_calc extended. Cite A07 ch 1, D01 ch 2. | DONE |
| 4 | ch04-strength-shafts-fasteners-and-springs.md | Strength of materials, shafts, keys, fasteners and springs | Stress, safety factor and judging salvaged steel, shaft torsion and stiffness, keys and shear pins, bolts and preload torque, rivets, coil and leaf springs, fatigue and cold embrittlement. | L MECHANICS-001 items 056, 058; MECHANICS-002 item 066. B §4.2 (rim speed), §5.4 (shell stress). Cite D01 ch 5, ch 10. | DONE |
| 5 | ch05-bearings-and-lubrication.md | Bearings and lubrication | Plain bearings in wood, babbitt, bronze and iron, journal sizing by pressure and speed, clearance and oil films, oil, grease and tallow, rolling bearings from salvage, bearing blocks and alignment, thrust, cold-weather lubrication, wear and failure reading. | L MECHANICS-001 item 057; D draft §20; B Part 2 §2.5 (oil and lubrication). Cite A05 ch 4, A04 ch 2. | DONE |
| 6 | ch06-belts-chains-clutches-and-couplings.md | Belts, chains, clutches and couplings | Flat and V belts, pulley sizing, belt length and tension, rope drives, chain and sprocket, lineshaft layout, loose-pulley and friction clutches, shaft couplings and alignment, speed and power calculations. | B Part 4 §4.2; L MECHANICS-002 items 061, 066, MECHANICS-001 item 058. Cite A05 ch 4, D04 ch 7. | DONE |
| 7 | ch07-gears-and-gear-cutting.md | Gears and gear cutting | Ratios, module and pitch, tooth proportions for spur, bevel and worm gears, wooden cog and iron gear making, cutting teeth by hand and on a dividing head, backlash, strength of a tooth, lubrication and guarding. | L MECHANICS-001 item 059, MECHANICS-002 item 060; D draft §20; A05 ch 2 (wooden gearing). Cite D01 ch 11. | TODO |
| 8 | ch08-screw-threads-and-screw-cutting.md | Screw threads, lead screws and screw cutting | Thread forms and pitch, taps and dies and how to make them, cutting threads on a lathe with change gears, lead screws and nuts, the 127/300 gear ratio for 20 TPI to 3 mm, thread gauges and fits, presses and vices. | D draft §10, §12.2, §20 (change-gear ratios); script T8. Cite ch 3, ch 4, D01 ch 11. | TODO |
| 9 | ch09-the-lathe-and-drilling.md | The lathe and drilling | Building a bed, headstock and slide rest from timber, scrap and cast parts, speeds and feeds, turning, boring, facing, drilling and reaming, workholding and chucks, tool shapes and grinding, safety. | D draft §20 (lathe and drill construction); B Part 6 reference (machine tools); L MECHANICS-001 item 056. Cite A09 ch 7, D05 ch 1, ch 3, ch 8. | TODO |
| 10 | ch10-filing-shaping-grinding-sheet-wire-and-casting-patterns.md | Filing, shaping, grinding, sheet, wire and casting patterns | Filing and scraping to a flat, shaping and milling from simple frames, grinding and sharpening, sheet-metal and wire work, patterns with machining and shrinkage allowances for castings, and the plans a small foundry needs. | D draft §20 (sheet and wire drawing, patterns and allowances); cite D01 ch 8, D09 and A09 ch 5, ch 6 for foundry and drawing. | TODO |
| 11 | ch11-pumps-hydraulics-pneumatics-and-valves.md | Pumps, hydraulic and pneumatic hand tools, and valves | Piston, chain, screw and ram pumps with sizing, valves and seals, hydraulic jacks and presses from salvage, hand pneumatic tools, pressure limits and test, and water-hammer. | B Part 4 §4.1; L WATER-ENGINEERING-001 items 067 to 071; MECHANICS-002 item 062, 063; D draft §20. Cite A05 ch 3, A06 vol 6 ch 4. | TODO |
| 12 | ch12-inspection-fault-finding-maintenance-and-tables.md | Inspection, fault-finding, maintenance and printable tables | A machine log and inspection calendar, a fault-finding method by symptom (noise, heat, vibration, wear, slip, leaks), balancing and alignment, the apprentice's checklist and the printable tables and formula cards of the whole volume, plus the open verification list. | B §2.11 (machine log), §2.7 (maintenance schedule); D draft §14 to §17; all `[UNVERIFIED]` items of ch 1 to 11. | TODO |

## Notes for later runs
- Chapter files may need part files (`chNN-<slug>-partN.md`) for ch 5, 7, 9 and 10 if the plan runs long.
- Safety-critical numbers to flag first for X18: rim-speed limits (ch 1), the sling-angle and safety-factor planning figures and the hydrostatic-test rules (ch 2), the ISO 286 tables themselves (ch 3), steel allowable stress and bolt torque factors (ch 4).
- Open question for the editor (X17): the title conflict between COMPLETION-RUN-RULES (D05 agriculture) and DECISION-001 (mechanical engineering) is resolved in favour of DECISION-001 here; D04 PLAN reads it the same way.
- Existing figures: see ch 3 section 22 (F-D05-F01 from the draft). Figures F-D05-01 to F-D05-29 are described in the chapter figure lists and not yet drawn.
- Chapters 1 to 4 were written on 2026-12-05 with no web lookups and no review by a specialist.
