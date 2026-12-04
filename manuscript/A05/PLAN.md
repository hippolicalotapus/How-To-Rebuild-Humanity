# A05 Energy and Mechanics: volume plan

Task W03. Plan fixed 2026-12-04. A volume is finished when every chapter below is DONE.

## Title
How To Rebuild Humanity, Volume A05: Energy and Mechanics. Water and wind power, mechanisms, fuel and heat, electricity, engines and steam, transport and communications.

## Reader
An adult who can read, do the arithmetic of A07 ch 2, and use hand tools. The reader has salvage, timber, stone and clay, draft animals or their own muscle, and no outside help. No engineering training is assumed. Each chapter states the numbers needed to size a thing before building it, and the checks to make before trusting it with a load, a fire or a person.

## Prerequisites
- Chapter 1 is the entry point for water and wind power (ch 2, 3) and should be read before either.
- Chapter 4 (shafts, bearings, belts) is needed for ch 2, 3 and 10.
- Chapter 5 (stoves, chimneys, carbon monoxide) before ch 6, 7 and 8. Its carbon monoxide section is complete in itself and is repeated in short form wherever a fire is indoors.
- Chapter 9 (electricity) before the radio sections of ch 12.
- From other volumes (cited, not repeated): A01 for immediate shelter heat, water and first aid; A03 for burns, electric shock after-care, carbon monoxide poisoning treatment and cold injury; A04 for timber, iron, forge work, lime, clay and hand tools; A06 for the mill building, dams larger than the low weirs of ch 1, chimneys through roofs, wells and roads; A07 ch 5 for levelling and ch 6 and 7 for the principles of machines, heat, fluids and electricity; A02 for feed, hay and pasture budgets for draft animals; A09 for village-scale electricity, machine tools, telegraph and radio construction beyond salvage; A08 for mill tolls, fuel-wood rights and message service rules.

## Regional note
The baseline text was written for central Alberta (about 53° N, 113.5° W; long cold winters, low winter stream flow, ice from November to April, moderate wind, low winter sun). Stream flow, ice dates, frost depth, heating-fuel quantities, solar yield, cold-start and winter-travel figures taken from it are kept and labelled "central Alberta". Each such figure is followed by the method for measuring or re-deriving it somewhere else.

## Content limits for this volume
- Fuel chapters (ch 6, 8, 10) cover fuel and heat only. Fuel alcohol is treated as engine and lamp fuel with its fire and methanol hazards. No explosives, propellants or incendiary devices. No weapon use of any machine in this volume.
- Lye, acids, battery electrolyte, methanol, biogas (hydrogen sulphide), carbon monoxide and wood-gas are covered for safe handling, detection, ventilation and first response only. Treatment goes to A03.
- Boilers and pressure vessels (ch 10): the chapter states plainly what needs a trained boiler-maker and a hydrostatic test, and gives the inspection that refuses an unsafe vessel. Communications (ch 12) are civilian: signalling, message handling, radio and printing.

## Sources
- B = `central-alberta-library/` (the six Vol 5 chapter files and the three pass-2 addenda for c01, c02 and c06). The six main files are the same text as `manuscripts/C05/` in `How-To-Rebuild-Humanity-starter.zip` (checked by diff 2026-12-04: they differ only in a few header lines). The zip is used only as a check copy.
- D = `development/A05/` (eight quantified supplements written 2026-12-03 and 2026-12-04). Short names used below: D1A water-power survey and spillway; D1B overshot wheel, gear train and millstone; D1D windmills; D1E mechanisms; D2A charcoal; D2B rocket and masonry heaters; D2C biogas; D3A small DC electricity. (There is no D1C file.)
- L = loose files in `development/`: `MECHANICS-001.md` (TOOL-053 to 059), `MECHANICS-002.md` (TOOL-060 to 066), `WATER-ENGINEERING-001.md` (TOOL-067 to 074). These are tabletop demonstrations. They are folded in as the "model first" step of the matching chapter.
- Existing figures: `development/illustrations/A05/A05-F01` to `A05-F14` (SVG). Each is named in the figure list of the chapter that uses it, so the illustrator can reuse or redraw it.
- Every substantive section of every source file is assigned to a chapter below. Revision logs and "what was checked" records are not reprinted. Their open items go into each chapter's verification notes.
- Where a pass-2 addendum or a D supplement corrects the B text (for example spillway sizing, ice thickness, the steel-drum safety fix, stove clearances, charcoal yield, cord weights), the corrected version is the one written into the chapter, and the difference is recorded in the verification notes.
- Material owned by another volume is cited, not copied: B v05-c05 §6 (roads, ditches, bridges) is folded into A06 by this same task, with a one-page pointer and the trip-planning parts kept in A05 ch 11. Charcoal as a smith's and smelter's material is A04; A05 ch 6 covers making it and burning it as fuel.

## Chapters

Status values: TODO, PART n, DONE.

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-power-planning-and-water-site-survey.md | Choosing a power source and surveying a water-power site | How to decide between muscle, animal, water, wind, fire and electricity, the arithmetic of power, measuring flow and head without instruments, budgeting a stream through the year, and building a low weir with a correctly sized spillway. | B v05-c01 §1, §2, §3, §14 (power budget and build order), §15. B v05-c01 pass2 B2, B3, B12, B13, D4, D7, D11. D1A (all). L MECHANICS-002 item 063 (water power survey). Figure A05-F01. | DONE |
| 2 | ch02-water-wheels-gearing-and-the-grist-mill.md | Water wheels, gearing and the grist mill | Designing and building overshot, breastshot, undershot and horizontal wheels, wheel timber and fastenings, wooden gearing and cog layout, millstones, dressing and output, running the mill through ice, freshet and low water, and mill safety and hygiene. | B v05-c01 §4, §5.1, §5.2, §6, §7, §10.1 to §10.5, §12, §13 and the mill parts of §14. B v05-c01 pass2 B1, B5, B6, B7, B8, B9, C, D1, D2, D3, D5, D8, D9, D10, D12, D13. D1B (all). L MECHANICS-001 item 059, MECHANICS-002 items 060, 062, 065. Figure A05-F02. | TODO |
| 3 | ch03-windmills-and-water-lifting.md | Windmills and lifting water by machine | Reading the wind, restoring a salvaged farm windmill, building a small rotor, tower and footing, the post mill, winter operation, and pumps driven by wind, wheel or hand: piston and chain pumps, the hydraulic ram and the Archimedes screw. | B v05-c01 §9, §10.6, §11 and wind and pump rows of §13. B v05-c01 pass2 B4, B10, B11, D6. B v05-c04 §4.1. D1D (all). L MECHANICS-002 item 064. L WATER-ENGINEERING-001 items 067 to 071 (items 072 to 074, irrigation demand, drainage survey and storage inventory, go to A06). Figures A05-F11, F12. Cite A06 for wells and cisterns. | TODO |
| 4 | ch04-shafts-bearings-belts-and-driven-machines.md | Shafts, bearings, belts and driven machines | Sizing shafts, making and lubricating plain bearings, flat belts and pulleys, laying out a lineshaft, clutches and stopping, and the sash saw, trip hammer, bellows drive and other machines taken off the shaft, with guarding and lock-out. | B v05-c01 §5.3, §5.4, §5.5, §6.4, §6.5, §8. B v05-c04 §4.2. D1E (all). L MECHANICS-001 items 053 to 058, MECHANICS-002 items 061, 066. Figures A05-F13, F14. Cite A07 ch 6 for principles. | TODO |
| 5 | ch05-firewood-stoves-chimneys-and-carbon-monoxide.md | Firewood, stoves, chimneys and carbon monoxide | The household fuel budget, cutting, stacking and seasoning wood, the wood yard, stove and chimney rules and clearances, creosote, lighting and running a stove, heating strategy for a hard winter, other solid fuels, and complete carbon monoxide safety. | B v05-c02 §1, §2, §3, §4, §11, §12 (stove rows), §13, §14.1, §14.5. B v05-c02 pass2 A, B.1, B.5, B.6, B.7, B.11, B.12, C, D.1, D.2, D.3, D.4, D.5, D.6, D.7, D.9, D.10, D.11, D.13. | TODO |
| 6 | ch06-charcoal.md | Charcoal: making, storing and using it | What charcoal is for, yields and energy kept, choosing wood, the drum retort, earth mound and flame-cap pit, kiln sizing, fire and carbon monoxide safety at the burn, and storing and moving charcoal without self-heating. | B v05-c02 §5 and charcoal rows of §12. B v05-c02 pass2 B.4, B.6 (charcoal-site distances). B v05-c01 pass2 B4 (drum safety, shared rule). D2A (all). Figures A05-F03, F04. Cite A04 for smithing and smelting use. | TODO |
| 7 | ch07-rocket-mass-heaters-and-masonry-heaters.md | Rocket mass heaters and masonry heaters | Sizing a heater to the building, combustion air and temperature, the draft budget and bench length, barrel and wall clearances, thermal mass, construction, drying and first fires, the chimney in deep cold, the damper danger, running and troubleshooting. | B v05-c02 §6, §7, §14.2 and heater rows of §12. B v05-c02 pass2 D.12. D2B (all). Figures A05-F05, F06. Cite A06 for chimneys, foundations and floor loads. | TODO |
| 8 | ch08-biogas-fuel-alcohol-and-oil-fuels.md | Biogas, fuel alcohol and oil fuels | Whether a digester is worth building in a cold climate, sizing it, the winter heat budget, gas storage, pipes and burners, gas hazards, then fuel alcohol and vegetable-oil and biodiesel fuels as engine and lamp fuel with their fire, methanol and lye hazards. | B v05-c02 §8, §9, §10, §14.3, §14.4, §15 and matching rows of §12. B v05-c02 pass2 B.3, B.8, B.9, B.10, D.8. D2C (all). Figures A05-F07, F08. | TODO |
| 9 | ch09-small-electricity-solar-batteries-wiring.md | Small electricity: salvaged solar, batteries, wiring, generators and lightning | Electrical safety and shock response, the energy budget, the multimeter, salvaged panels and controllers, inverters, lead-acid battery care and banks, low-voltage wiring, fuses and commissioning, engine, hydro and wind generators with dump loads, coil winding, grounding and lightning protection, and a first project. | B v05-c03 (all sections, §0 to §12). D3A (all). Figures A05-F09, F10. Cite A09 ch 8 for the village grid and A07 ch 7 for principles. | TODO |
| 10 | ch10-engines-fuel-and-steam.md | Engines, stored fuel and steam | Which machines to save, keeping gasoline and diesel engines running, cold starting, salvaging, testing and storing fuel, alternative fuels and wood-gas derating, steam plant rules, safety valves, boiler inspection and hydrostatic test, firing and emergency drills, and the small shop that keeps machines alive. | B v05-c04 Parts 0, 1, 2, 3, 5, 6, 7, "Common mistakes". B v05-c02 pass2 B.2 (fuel shelf life). Cite A09 ch 7 for building machine tools and A04 for the forge. | TODO |
| 11 | ch11-transport-animals-carts-sleds-bicycles-boats.md | Transport: draft animals, carts, sleds, bicycles and boats | Choosing a mode, feeding, harnessing and working horses and oxen, hand carts, the salvaged-axle wagon, the Red River cart and wooden wheels, sleds, ice travel and winter safety, bicycles and trailers, skiffs, canoes, ferries and river safety, and planning a trip. | B v05-c05 §0, §1, §2, §3, §4, §5, §7, §8, §9, §10, §11 (open items). B v05-c01 pass2 B1 and D1 (ice thickness and cold-water card, shared with ch 2). Pointer only for §6 (roads, ditches, bridges: A06). Cite A02 for feed budgets. | TODO |
| 12 | ch12-communications-signals-radio-and-printing.md | Communications: signals, couriers, radio and printing | Choosing a method, sound and visual signals, the heliograph, beacons and lamps, courier and relay lines, pigeons, salvaged radios and their power, Morse and message handling, simple receivers and transmitters from salvage, antennas, masts and propagation, letterpress printing, and building a community system. | B v05-c06 (all sections, §1 to §12). B v05-c06 pass2 parts A to I (corrections in part D applied in place). Cite A09 ch 9 for telegraph and radio construction and A07 ch 12 for paper, ink and copying. | TODO |

## Old to new numbering
Other volumes cite the central Alberta text as "Vol 5 ch N". Use this table when fixing cross-references.

| Old (Vol 5) | New (A05) |
|---|---|
| ch 1 Water wheels, windmills and mechanical power | ch 1, 2, 3, 4 |
| ch 2 Wood, charcoal, biogas, biofuels and heating | ch 5, 6, 7, 8 |
| ch 3 Rebuilding electricity | ch 9 |
| ch 4 Engines, steam power and keeping machines running | ch 10 (pumps §4.1 in ch 3, belts §4.2 in ch 4) |
| ch 5 Transportation | ch 11 (roads and bridges §6 in A06) |
| ch 6 Communications | ch 12 |

## Writing notes for later runs
- Chapters 2, 5, 9, 10, 11 and 12 each have more than 60 kB of source and will probably need part files.
- Where a D supplement re-runs a number from the B text and gets a different result, the D value is used and the difference is stated in the chapter's verification notes.
- Figures the sources mark [VERIFY], [UNCERTAIN], [GEN] or [?] keep an [UNVERIFIED] mark unless a source file records the check and its date. Safety-critical numbers to flag first for the verifier: spillway capacity, ice thickness, stove and pipe clearances, carbon monoxide thresholds, boiler safety-valve and test pressures, wire sizes and fuse ratings, working loads.
- Open questions for the editor (X17): B v05-c04 Part 6 (pole lathe, treadle lathe, speeds and feeds) is kept in A05 ch 10 as shop practice and overlaps A09 ch 7; B v05-c06 §9 (letterpress) is kept in A05 ch 12 and overlaps A07 ch 12. One version should be made authoritative after both are written.
