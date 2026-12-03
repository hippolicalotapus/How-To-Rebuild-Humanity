# B04 Ch2 — Rain-fed water: roof catchment, first flush, cistern size and household treatment in a maritime climate

Additive draft, UTC 2026-12-03. Volume B04 (Maritime and oceanic climates), proposed chapter 2 of about 11 (chapter list not approved). Status: DRAFT, calculation-checked by one script (review/calc/B04_ch2_rainwater_calc.py); source figures read from fetched pages (s20) but not independently confirmed; no field test, no specialist review, no print proof. **Rainwater from a roof is untreated water, not safe water.** Nothing here makes water potable on its own; the treatment steps in s7.7 address microbes only and not chemical contamination (roof leaching, ash, spills, salt).
Cross-references: A01 integrated water and sanitation (development/core/A01-integrated-water-sanitation.md; A01 treats rain catchment as an "untreated candidate" and limits boiling to microbial hazards — this chapter follows that); B04 Ch1 (humid air, dew point, fuel arithmetic reused in s7.8); A06 Ch1 (timber and structural loads, for any tank stand); A04 (measuring and marking); C09 (flooding, a flooded cistern must be held, not used); B04 later chapters (proposed: salt exposure and corrosion, storm and wind, wet ground and drainage).

## 1. Purpose
Maritime climates have rain in every season but not always when needed: a typical year has a wetter half and a drier half, and the household that stores nothing runs dry in the drier months while the roof sheds thousands of litres in the wetter ones. This chapter lets a reader with a ruler, a bucket of known volume and a notebook (a) work out how much water a roof can yield, (b) decide whether the roof can meet the household's need at all before spending effort on a tank, (c) size a first-flush diverter and a cistern from rainfall records or from the longest dry spell, (d) build and keep a catchment so that it does not become a source of illness, and (e) apply the simplest treatment steps and know their limits.

## 2. Principles
1. **1 mm of rain on 1 m² of horizontal surface is exactly 1 litre** (1 m² × 0.001 m = 0.001 m³ = 1 L). Everything else in the chapter follows from this. The US form, 0.62 gallons per square foot per inch of rain (s20, Texas manual p. 29), is the same quantity (script: 144 in³ ÷ 231 in³/gal = 0.6234).
2. The roof area that counts is the **plan area** (the footprint seen from straight above), not the sloped surface, because vertical rain falls on the footprint. Wind-driven rain adds some on windward slopes in a maritime climate; this is ignored (a safe simplification) and not measured here.
3. Not all rain reaches the tank: splash, wind, evaporation, overflow and the first-flush discard take a share. Published planning efficiencies are 75–90% (s20, Texas manual p. 30), with 85% used in that manual's example. This chapter plans with **0.8** unless the reader has measured otherwise.
4. **Yield must exceed demand before storage can help.** If the annual yield is below the annual demand, no tank size removes the shortfall (Worked C). Check this first.
5. Storage evens out the dry months. It must carry the household from the end of the wet season to the start of the next (or through the longest expected dry spell, s20, Texas manual p. 29).
6. The first rain after a dry spell washes bird droppings, leaves, dust, insects, moss debris and roof-material residue off the roof. Discarding that first part ("first flush") removes much of it; published practice is 0.4–0.8 L per m² of roof as a minimum with studies reporting up to about 2 L/m² (s20, converted in s7.4).
7. Light, warmth, open water and organic matter grow algae and mosquito larvae. A dark, covered, screened, cool tank with a drawn-off tap or sealed pump line is much safer than an open barrel.
8. Boiling and chlorine kill most bacteria and viruses but **chlorine does not kill Cryptosporidium or Giardia** cysts, and neither boiling nor chlorine removes dissolved chemicals, lead, copper, salt or fuel (s20; A01).

## 3. Prerequisites
A04 measurement; multiplication and division only (all curves are replaced by tables); A01 for the water-safety frame (sources, treatment limits, container sanitation) — read A01 before treating or drinking any harvested water. Reader must know the local rainfall; if no record exists, start the rain log (s18) at once and plan only from the driest month seen.

## 4. Materials and conditions
**Standard** (supplies and trades present): clean roof of a material suitable for potable catchment (plain galvanized or coated metal is the Texas manual's recommendation for potable use, p. 23, s20); gutters and downpipes; leaf screen; first-flush diverter; sealed tank with screened inlet, overflow, drain and tap; sediment filter then disinfection by boiling or properly dosed chlorine; test of the water by a laboratory if one operates.
**Resource-constrained**: any rainproof roof that is not on the avoid list (s6.2); gutters of split bamboo, wood troughs, folded sheet or hollowed half-logs; a barrel or set of drums with lids that previously held food-grade material only; cloth or fine woven-reed screen over the inlet; boiling over a fire.
**Emergency**: no gutter or tank: spread a clean tarp or plastic sheet on poles with a low central point over a clean container; collect rain directly in clean pots and buckets during a shower, covering them at once; use for washing and cooking only after boiling; drink only after boiling and cooling in a covered container.
**Last resort** (sick people, no containers, no heat): collect direct from the rain (not the roof) in a clean cloth or bowl; drink only if no other water exists; accept the risk of illness; boil as soon as any heat exists. Do not drink seawater. Do not drink from a flooded cistern (A01).

## 5. Tools and how to make them
**5.1 Measuring bucket (known volume)** — a straight-sided bucket or bin; fill from a measured jug of 1 L steps; scratch or burn a mark at each litre (ten marks per 10 L bucket). Check the marks by weighing: 1 L of water is about 1 kg (at ordinary temperatures). A mark error under 3% is fine for planning.
**5.2 Rain gauge** — a straight-sided, flat-bottomed, open-topped cylinder (tin can, cut barrel), mouth diameter at least 100 mm, set upright in the open away from walls and trees, with a ruler or marked stick. Depth read in mm is the rain in mm over the whole area (1 mm = 1 L/m²). Empty and read once daily at a fixed hour. A narrow-necked bottle gives a misleading reading unless a funnel with a known-diameter mouth is used: depth in the bottle = rain depth × (mouth area ÷ bottle bore area) — avoid; use the straight cylinder.
**5.3 Roof plan area** — measure the footprint of the roof (the ground plan of the walls plus eave overhang that drains to the gutter) with a measured cord or rule: length × width, summed over sections. Do not measure the rafter length. For a 6 m × 4 m footprint with a 30° pitch the sloped area is 27.7 m² but the plan area to use is 24 m² (script; sloped = plan ÷ cos 30°).
**5.4 Gutter and downpipe** — slope the gutter 1 : 100 or steeper toward the downpipe (UNVERIFIED planning slope; check by pouring 10 L along it: the water must run out without standing). Material: metal, wood trough, bamboo or pipe split lengthways. Joint with a lapped, sealed joint; do not use lead solder or any lead-bearing flashing on a potable roof (Texas manual p. 6, s20). Place leaf screens (mesh or woven slats) on all gutter lengths.
**5.5 First-flush standpipe** — a vertical pipe closed at the bottom with a drain valve or removable cap, filling first from the downpipe by a T-branch, with a float (ball) or a small-bore bottom drip that gives the diversion; once full, the rest flows toward the tank. Tool-making path: a length of large pipe, wooden box trough, or a clay or metal tube with plug; the float can be a hollow floating ball or cork-and-cloth that seals a cone in the pipe top when raised (UNTESTED here). A simpler substitute without a float: the **manual diverter**, a movable hinged downspout swung away from the tank for the first 5–10 minutes of each shower (cheap, no parts to fail, needs a person on hand).
**5.6 Cistern** — a closed vessel at or near the roof drainage with: screened inlet at top, overflow pipe at least as large as the inlet screened against insects and rodents and led to a safe drain away from foundations, drain valve at the lowest point (a drain angled floor), tap about 0.1 m above the floor so settled sludge is not drawn, access lid for inspection, and light-tight walls. Material options: food-grade plastic drums, barrels or tanks as made; lined masonry or ferrocement or other cement-based tanks (UNVERIFIED here; structural design needs a specialist and is not given); wooden stave tanks (traditional, UNVERIFIED here). A sealed, buried or half-buried tank is cooler but needs groundwater and flood protection; in a high-water-table maritime ground the tank can float when empty (UNVERIFIED hazard; anchor or keep it above ground).
**5.7 Settling and cloth filter** — pour water through several folds of clean cotton cloth into a clean container, then let stand 12 hours and decant. Removes grit and some cloud; does not disinfect. Washable and boil the cloth weekly.
**5.8 Dose dropper** — drops of bleach per litre from a clean dropper; the size of a drop varies with the dropper. Calibrate: count drops to fill 1 mL (a graduated spoon or syringe) and keep the same dropper only for bleach. Alberta Health guidance quoted in s7.7 is in drops, not millilitres, so the dropper must be the kind assumed by that source (UNVERIFIED which drop size; check against any printed label first).

## 6. Substitution rule
**6.1** No step ends at "buy a tank, filter or UV lamp". Substitutes: clay or wooden vessels with covers, cloth and settling, boiling, a manual diverter, the slow-flow cloth screen.
**6.2** Roof materials. For potable catchment the Texas manual (s20) says composite and asphalt shingle are not appropriate; wood shingle, tar and gravel are usually suitable only for irrigation; lead must not be in solder; tile sealant or paint may leach. In an emergency a roof made of any of those is used for **washing, laundry, toilets, garden and fire water only**, and drinking water is taken from direct rain or another source, or boiled and treated with the caution that boiling does not remove leached chemicals. Thatch, sod and moss roofs shed discoloured, organic-rich water and need heavy settling and boiling; treat as non-potable (UNVERIFIED). Roof treated with preservatives or lead paint: non-potable.
**6.3** No gutter: use a **drip line** (a rope or cord hung from a roof eave, water runs down it into a bucket) or a trough fixed below the eave; roof area still counts, but efficiency may fall to 50% (ASSUMED).

## 7. Calculations with worked examples
Units: area m² (plan), rain mm, volume litres (L), efficiency fraction (dimensionless), time in days. All results from review/calc/B04_ch2_rainwater_calc.py. Rainfall series below are **illustrative assumptions, not station data**; use the reader's own log (s18).

**7.1 Yield formula** — V (L) = A × R × η, with A plan area (m²), R rain depth (mm), η efficiency (0.8 planning, 0.5 for a poor catchment).
Table 1 — annual yield in litres at η = 0.8:

| Plan area (m²) | 500 mm | 800 mm | 1000 mm | 1500 mm |
|---|---|---|---|---|
| 20 | 8,000 | 12,800 | 16,000 | 24,000 |
| 30 | 12,000 | 19,200 | 24,000 | 36,000 |
| 50 | 20,000 | 32,000 | 40,000 | 60,000 |

Worked A: roof plan 24 m², η 0.8, annual rain 1,000 mm. V = 24 × 1000 × 0.8 = 19,200 L/year = 52.6 L/day on average. Each millimetre of rain brings 24 × 0.8 = 19.2 L.

**7.2 Demand** — household demand (L/day) = people × litres per person per day. Planning litres per person: drinking and cooking only about 5–10 L; with minimal washing about 15–20 L (planning assumptions; a figure of 15 L/person/day is the Sphere emergency minimum quoted in A10 supp B s9 from an excerpt, not independently confirmed here).
Table 2 — daily demand (L):

| People | 5 L/p/d | 10 | 15 | 20 |
|---|---|---|---|---|
| 4 | 20 | 40 | 60 | 80 |
| 6 | 30 | 60 | 90 | 120 |
| 10 | 50 | 100 | 150 | 200 |

**7.3 Is the roof big enough?** (do this before any tank design) Compare annual yield with annual demand = daily demand × 365.
Worked C: four people at 20 L/p/d = 80 L/d = 29,200 L/year. The roof of Worked A yields 19,392 L/year with the Table 3 rainfall (1,010 mm × 24 × 0.8): yield ÷ demand = 0.66. **No tank size removes the shortfall of about 9,800 L/year** (script; shortfall 9,808 L at every tank size from 1,000 to 5,000 L). The household must cut demand, add roof area, or draw the rest from another safe source. At 10 L/p/d (40 L/d; 14,600 L/year) the same roof yields 1.33 times the demand and storage helps.

**7.4 First flush** — discard depth d (L per m²): published values (s20, Texas manual p. 8) converted: 10 gal/1000 ft² = 0.41 L/m²; 1–2 gal/100 ft² = 0.41–0.82 L/m²; 13–49 gal/1000 ft² = 0.53–2.0 L/m². Diverter volume = A × d. The manual says the need varies with dry days, debris and roof surface and offers no exact formula. For potable catchment use the larger values.
Table 4 — diverter volume for a 24 m² roof:

| d (L/m²) | 0.41 | 0.82 | 2.0 |
|---|---|---|---|
| Diverter volume (L) | 9.8 | 19.7 | 48.0 |

Standpipe length = volume ÷ (π d_i²/4). Volume per metre of pipe: inside diameter 75 mm 4.42 L/m; 100 mm 7.85 L/m; 150 mm 17.67 L/m. Worked B: 20 L in a 100 mm pipe needs 2.55 m of pipe; in a 150 mm pipe 1.13 m; in a 75 mm pipe 4.53 m.
Loss to the tank: with 0.41 L/m² discarded each rain event, and an assumed 15 events per month, the discard of 9.8 L × 15 × 12 = 1,764 L/year is **9.1%** of the 19,392 L yield (script; events per month ASSUMED, count your own). After a very long dry spell, discard more (use d = 2 L/m² at least for the first rain after 3–4 weeks dry; ASSUMED, unverified).

**7.5 Cistern size by the dry-spell method** — storage ≥ daily demand × longest dry period (days). Table 5, four people at 10 L/p/d = 40 L/d:

| Dry period (days) | 14 | 21 | 30 | 45 |
|---|---|---|---|---|
| Storage (L) | 560 | 840 | 1,200 | 1,800 |

The Texas manual calls for storage able to carry the household "through the longest expected interval without rain" (p. 29, s20). Look for the longest dry spell in the log, then add 50%. Maritime dry spells in the drier half of the year can be 3–6 weeks (planning only; use local records).

**7.6 Cistern size by the monthly water balance** — for each month: inflow = R_month × A × η; use = daily demand × days; net = inflow − use. Add net to the running total, find the largest fall from a peak to a following trough: storage ≥ that fall (the tank must be full at the peak). Table 3 uses an **assumed** series (1,010 mm per year) for A = 24 m², η = 0.8, 40 L/day:

| Month | Rain (mm) | Inflow (L) | Use (L) | Net (L) | Running (L) |
|---|---|---|---|---|---|
| 1 | 120 | 2304 | 1240 | +1064 | 1064 |
| 2 | 95 | 1824 | 1120 | +704 | 1768 |
| 3 | 85 | 1632 | 1240 | +392 | 2160 |
| 4 | 65 | 1248 | 1200 | +48 | 2208 |
| 5 | 55 | 1056 | 1240 | −184 | 2024 |
| 6 | 50 | 960 | 1200 | −240 | 1784 |
| 7 | 40 | 768 | 1240 | −472 | 1312 |
| 8 | 45 | 864 | 1240 | −376 | 936 |
| 9 | 70 | 1344 | 1200 | +144 | 1080 |
| 10 | 110 | 2112 | 1240 | +872 | 1952 |
| 11 | 135 | 2592 | 1200 | +1392 | 3344 |
| 12 | 140 | 2688 | 1240 | +1448 | 4792 |

Worked D: the running total peaks at 2,208 L (end month 4) and bottoms at 936 L (end month 8), a fall of 1,272 L. The tank must hold at least 1,272 L; with a 50% margin, **1,908 L**. A month-end simulation (script, three years, empty start) confirms: a 1,500 L tank is just enough without first-flush losses (0 L shortfall) but with the 9.8 L × 15-events-per-month discard it falls 462 L short in 2 months; 2,000 L has no shortfall in either case. A 1,000 L tank is short 272 L (no discard) and 962 L (with discard). Limits: monthly steps hide within-month sequences (a dry fortnight inside a wet month); month-end accounting is the more cautious of two orders tried; the series is assumed; wet years differ from dry years — plan from the driest year seen.

**7.7 Household treatment (microbial only)** — from the Alberta Health Services page (s20): boil for 1 minute as the best way; or unscented household bleach (5.25% sodium hypochlorite): **clear water 2 drops per litre, stand 30 minutes; cloudy water 4 drops per litre, stand 30 minutes, and if there is no slight chlorine smell add 4 more drops and wait another 30 minutes.** The page says chlorine does not kill Cryptosporidium; use a filter rated at 1 micron absolute or smaller with an NSF 53 or 58 cyst rating, or a UV pen on clear water, first (not available without manufacture; if none, boil). Table 6 — drops of 5.25% bleach (source dose):

| Water (L) | Clear (2/L) | Cloudy (4/L) | Cloudy + extra 4/L (total 8/L) |
|---|---|---|---|
| 1 | 2 | 4 | 8 |
| 10 | 20 | 40 | 80 |
| 20 | 40 | 80 | 160 |

Not verified: other bleach strengths (not given by the source; do not rescale without a published rule), bleach age (loses strength), dropper drop size, effect of storage tank organics. Use only bleach with no added scent or additives and not past its date. Boiling does not remove chemicals.

**7.8 Fuel to boil** — heat per litre to raise water from 10 °C to 100 °C = 4.186 kJ/(kg·K) × 1 kg × 90 K = 377 kJ. Table 7 (14 MJ/kg air-dry wood, 25% stove efficiency, both ASSUMED as in B04 Ch1):

| Water (L) | Heat (MJ) | Wood (kg) |
|---|---|---|
| 1 | 0.377 | 0.108 |
| 10 | 3.77 | 1.08 |
| 40 | 15.07 | 4.31 |

Worked E: boiling all 40 L/day of drinking and cooking water needs about 4.3 kg of dry wood per day, ignoring the minute of boiling and the container's heat (so slightly more); wet maritime wood (B04 Ch1) needs more. Boil only what is drunk, and treat washing water differently (A01).

**7.9 Tank geometry and loading** — water mass 1 kg/L. A 2,000 L cylindrical tank of diameter D has depth 2.55 m (D = 1.0 m), 1.77 m (D = 1.2 m) or 1.13 m (D = 1.5 m); base pressure ρgh = 25.0, 17.3 or 11.1 kPa. Weight when full: 2,000 kg + tank (19.6 kN). A full 2 t tank needs a firm, level, drained base; on soft or wet ground it settles or tips (A06 and a specialist for any raised stand; not designed here). Ten 200 L drums = 2,000 L but ten sets of lids and joins.

## 8. Procedure — build and commission a catchment (steps)
1. Survey: measure plan area (5.3); note roof material and anything on the roof (moss, bird roosts, overhanging trees, chimney soot, tar, paint). Decide potable or non-potable use (6.2).
2. Start the rain gauge and the log (5.2, s18). Do this first; every size below depends on it.
3. Compute yield (7.1), demand (7.2) and the ratio (7.3). If the ratio is below 1, reduce demand or add catchment before building anything.
4. Clean the roof (sweep, rinse), trim overhanging branches, remove bird roosts. Do not use solvents or soap.
5. Fit gutters at a measured slope (5.4); pour 10 L along to test; fix any standing water.
6. Fit the first-flush diverter (5.5, 7.4) at the downpipe, before the tank.
7. Place the cistern on a level, firm, drained base (7.9), with the overflow led away.
8. Fit screened inlet, overflow, drain, tap and lid (5.6). Sanitise the tank (A01 container sanitation, not repeated here).
9. Let the first two or three rains pass to waste (or to the garden). Then store.
10. Treat water for drinking (7.7). Test with a laboratory if one exists; otherwise note in the log the colour, smell and any illness.

## 9. Drawings
Figure B04-F02 (development/illustrations/B04/B04-F02-roof-catchment-schematic-20261203T202033Z.svg): monochrome side-view schematic with numbered parts: 1 roof (plan width), 2 gutter with leaf screen, 3 downpipe, 4 first-flush standpipe, 5 float, 6 drain cap, 7 screened inlet, 8 cistern, 9 overflow, 10 tap, 11 drain valve, 12 base. **Not to scale**; dimensions in the legend are planning values from s7, not tested designs.

## 10. Measurements, tolerances and logs
Daily rain depth (±1 mm); tank level by marked stick (±10 mm, about ±10 L on a 1.2 m diameter tank, from 1 mm = 1.13 L); bucket marks (±3%); time stood after dosing (±5 min); bleach batch date. Keep a monthly log (s18).

## 11. Inspection and tests
Weekly in wet season: gutters clear; screens clean; diverter drained; no standing water on roof or in gutter; lid closed; tank water clear and with no smell or surface film. Quarterly or after a flood or storm: inspect inside the tank for sludge and drain; check overflow for blockage; inspect roof, solder and flashing. Water testing: the Texas manual (p. 26, s20) recommends testing for pathogens at least quarterly for drinking water; no test is available in the field here, so treat all rainwater as untreated.
Check of yield: after any rain over 10 mm, compare the volume gained in the tank (level × area) with A × R × η; if it is much lower, suspect leaks, overflow, or a blocked gutter.

## 12. Failure modes and troubleshooting
- **Tank low in the dry season**: demand above yield (7.3) or tank too small (7.5, 7.6); cut non-essential use, take more from other sources.
- **Green water**: light entering; fix lid and walls; drain, scrub and refill; boil before use.
- **Smell, film or dead animals**: drain, scrub with brush and clean water, sanitise (A01); never enter a tank without a second person and ventilation (confined space, risk s16).
- **Mosquito larvae**: inlet or overflow screen broken; fix and drain; use a fine tight mesh (mesh size UNVERIFIED; any that excludes adult mosquitoes).
- **Gutter overflows in heavy rain**: peak flow from 24 m² is 1,200 L/h at 50 mm/h (0.33 L/s) and 2,400 L/h at 100 mm/h (0.67 L/s); gutter and downpipe must carry this; a 100 mm/h rate is an ASSUMED planning figure. Add a second downpipe.
- **Diverter stuck or never refills**: the float sticks or the drain opened too wide; clean after each dry spell.
- **Metallic taste, blue-green stains**: copper or corrosion; leave drinking use; test.
- **Salt in the water** (coastal storms, sea spray): rain can carry sea salt, particularly near surf; taste a sample; if salty, do not drink and do not plan to treat; boiling does not remove salt (A01).
- **Tank cracking, leaking or tilting**: empty slowly, repair or replace; wet ground is the usual cause.

## 13. Maintenance
Clean gutters and screens before the wet season and after any leaf-fall; clean the standpipe after every dry spell and at least monthly; scrub the tank when drained, at least yearly; check screens and lids at each visit; keep a bleach-age log; replace cloth filters weekly.

## 14. Resource use
Roofing, gutter pipe and tank are one-time costs; labour for scrubbing a few hours each year. Wood for boiling 40 L/day is about 4.3 kg/day (7.8; assumed efficiency). Bleach: 2 drops per litre clear water (7.7); 80 L/day at 2 drops/L is 160 drops/day; a bleach bottle's drop count is not computed here. Water for tank cleaning must itself come from a safe source.

## 15. Environmental limits
Frost: in cold spells a full tank can freeze and split a pipe or an exposed tank (maritime climates have fewer hard frosts, not none); drain exposed pipes and keep the tank in frost-free ground (UNVERIFIED depth). Wind: empty tanks and light barrels blow or float; anchor them. Wet ground: floating (5.6). Salt spray: corrodes metal roofs, gutters and screens near the coast (B04 salt chapter, proposed). Volcanic ash, smoke and soot: foul roof water and may contain harmful matter; discard that rain and treat the roof and gutters as contaminated until washed off by several rains (UNVERIFIED).

## 16. Risks and hazards
Waterborne illness (diarrhoeal disease, parasite infection) from untreated or recontaminated water, especially for infants, elderly, pregnant and immunocompromised people; keep the cleanest water for them and seek medical advice for symptoms (no specialist review here). Chemical contamination from roof materials, paint, lead, ash and spills is **not** removed by boiling, bleach, cloth or settling. Confined-space hazards entering a tank (lack of oxygen, falls, drowning): do not enter. Working on a roof: falls; use a ladder tied off and a second person. Bleach: do not mix with other cleaners; keep out of children's reach; irritant. Boiling: scalds. Stored water weight: a full 2 t tank crushes or collapses a weak base.

## 17. Notes on checks
Script summary (review/calc/B04_ch2_rainwater_calc.py): 1 mm × 1 m² = 1 L; 0.6234 gal/ft²/in; yields in Table 1; sloped area 27.7 vs plan 24; Worked A 19,200 L and 52.6 L/day; first-flush conversions 0.407, 0.815, 0.53, 1.997 L/m²; pipe volumes 4.42, 7.85, 17.67 L/m; yield and balance in Table 3 sum to 19,392 L; peak-to-trough fall 1,272 L; ×1.5 = 1,908 L; first-flush loss 1,764 L/year = 9.1%; heat 377 kJ/L, wood 0.108 kg/L; tank depth and pressure values. One matter noticed while drafting: an early version of the simulation added the month's inflow before taking out the month's use, which required a larger tank than the balance table; the script was rewritten to month-end accounting and the table, simulation and text agree (peak-to-trough 1,272 L). The Texas manual rule "0.62 gal/ft²/in" and 10 gal/1000 ft² were read from a fetched copy of the 3rd edition; the Alberta bleach and boil figures from the Alberta Health page; neither source was checked against a second source.

## 18. Paper forms
**Rain and tank log (ruled by hand)**: date | rain gauge reading (mm) | tank depth by stick (mm) | tank volume (L) | water drawn (L) | diverter drained (Y/N) | gutters cleared (Y/N) | water colour and smell | treated (boiled / bleach drops) | notes. Monthly total row: rain (mm), inflow estimate (A × R × η), use, net.
**Roof and tank record**: plan area, roof material, gutter slope, diverter volume, tank volume, base type, date cleaned, date sanitised, bleach date, tests done.

## 19. Cross-references
A01 water and sanitation (source classes, boiling and treatment limits, container sanitation); A04 measurement; A06 loads on tank bases; B04 Ch1 (fuel and drying arithmetic); C09 (flooded cistern, hold); proposed B04 salt and corrosion, wet-ground and drainage, storm and wind chapters.

## 20. Sources and verification status
Retrieved 2026-12-03 (fetched pages summarised by the fetch tool; not independently confirmed; page-number citations are as the tool reported them and unconfirmed):
- S1 Texas Water Development Board, The Texas Manual on Rainwater Harvesting, 3rd edition (twdb.texas.gov PDF; first 100,000 of about 169,000 characters read): 0.62 gal/ft²/in (p. 29); efficiency 75–90% (p. 30), 85% example (p. 38); first flush ≥10 gal per 1,000 ft², 1–2 gal per 100 ft², 13–49 gal per 1,000 ft² (p. 8); roof materials (pp. 6, 22–24); sediment filtration, UV, NSF-certified equipment, chlorine does not kill Giardia or Cryptosporidium, quarterly testing (pp. 18–19, 25–26); dry-spell and monthly balance methods (pp. 29, 32–33). Level: single secondary government-extension source, Texan climate.
- S2 Alberta Health Services (myhealth.alberta.ca), "Using disinfectants to make drinking water safe when you can't boil it": 1 minute boil; 2 or 4 drops per litre of 5.25% bleach; 30 minute contact; cyst limits. Level: single provincial health source; date of page not recorded.
- S3 Standard physical constants used: specific heat of water 4.186 kJ/(kg·K) and water density 1 kg/L (standard values, not fetched this run).
- S4 A01 integrated water and sanitation (this repository): source classes and treatment limits; Sphere 15 L/person/day appears only as quoted in A10 supp B.
Unverified: roof runoff by material, gutter slope, mesh size, tank materials and design, buried-tank flotation, frost depth, ash and soot effects, bleach strengths other than 5.25%, bleach drop size, slow sand or other filtration (not covered), wood and stove figures (assumed in B04 Ch1), rainfall series (illustrative), wet-year frequency. No field test, no specialist review (public-health, structural, plumbing), no print proof.
