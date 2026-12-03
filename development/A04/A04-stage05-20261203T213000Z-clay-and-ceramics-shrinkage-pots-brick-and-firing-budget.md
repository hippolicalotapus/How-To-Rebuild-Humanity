# A04 — Clay and ceramics: testing clay, shrinkage and sizing, pots and brick, pit firing and kiln fuel budgets

Additive draft, UTC 2026-12-03. Proposed placement: quantitative companion to original Vol04 Ch3 (Ceramics, Brick, Lime, Cement and Glass), parts 2 (finding and testing clay), 3 (pottery), 4 (kilns) and 5 (brick). Originals untouched. Verification level: **Draft; source-supported (firing stages, quartz inversion, shrinkage ranges, original Vol04 figures); calculation-checked arithmetic** (review/calc/a04_clay_ceramics_checks.py, output in a04_clay_ceramics_checks.out.txt, 31 checks, 0 fails). No pot, brick or kiln has been made or fired by the author, no ceramicist has reviewed it, no print proof exists. Scope: earthenware pots, bricks and simple refractory-grade clay work for a community workshop, fired to roughly 600–1,000 °C. Not a glaze or food-safety chapter (§15).

Cross-references: Vol04 Ch3 (this chapter extends parts 2.2, 3.2–3.4, 4.2–4.4, 5.2–5.3); Vol04 Ch2 Part 0 (safety) and Part 2 (forge hearth lining); development/A04/A04-stage04 (charcoal, wood and charcoal heating-value basis 15.5 MJ/kg air-dry wood); development/A04/A04-stage03 (bloomery furnace lining and tuyere clay); development/A04/A04-stage02 (heat-treatment fuel budget); A04 measurement plates T85 (cord) and T86 (tray, counting); development/A01 stove, chimney and carbon-monoxide chapter; Vol01 Ch1 (water, filtering: clay pre-filter, original §3.5); Vol02 Ch3 (storage crocks); Vol06 Ch2 (cob, masonry); Vol05 Ch2 (fuel economics); development/D10 Ch1 (weighing); Figures A04-F07 and A04-F08 (development/illustrations/A04/).

## 1. Purpose
Fired clay is the first of two chemical technologies the original Vol04 Ch3 says need only fire. A bloomery, a forge hearth, a crucible, a stove lining, a water pot and a chimney all depend on it. The original gives clay field tests, a pit-fire method and an updraft kiln, but states most of its numbers as uncertain and does not tell a crew how to turn a shrinkage measurement into a mould size, how much clay a pot takes, how long a thick pot must dry, how much wood a firing needs, or how to know the temperature without an instrument. This chapter supplies those calculations, a method for checking temperature by fixed points, and a paper log, so the first firing is planned and every later one is better than the last.

## 2. Principles
1. **Clay is a plastic mixture that stays rigid when dry and becomes stone when hot.** Fine clay platelets hold water between them. While the clay is wet the platelets slide; as the water leaves they pull together and the piece shrinks; once the particles touch, drying shrinkage stops (Lakeside Pottery, consulted 2026-12-03).
2. **Four stages of firing matter, and every failure in this chapter belongs to one of them.** (a) Free water leaves at and below 100 °C; heated too fast it turns to steam inside the wall and bursts it. (b) Chemically combined water leaves from about 350 °C to about 500 °C; after that the change is irreversible and the clay no longer slakes in water. (c) Quartz in the clay changes crystal form at 573 °C and expands about 1–2 % on heating (and contracts the same on cooling); fast heating or cooling through 573 °C is a major cause of cracks (Ceramic Arts Network, 2026-12-03; Lakeside Pottery). (d) Carbon and sulphur compounds burn out up to about 900 °C; if the wall closes before they leave, they leave a black core and weaken the piece.
3. **Shrinkage is the design number.** Clays shrink 4 % to 15 % depending on the body (Lakeside Pottery); total drying plus firing is often 8–12 %. The original wants under 6 % for brick, 6–10 % for pots and warns over 10 % risks cracking. Everything made from wet clay must be made larger by the shrinkage you measured (§7.2).
4. **Even is more important than fast.** Thick sections dry and heat slower than thin ones; differences between thick and thin make the cracks. Uniform wall thickness and slow, even drying and heating prevent most losses (§7.5).
5. **Temper changes everything.** Sand, ground fired clay (grog), shell or chaff cut shrinkage and let steam escape, but each has a price in strength or thermal shock. Quartz sand temper adds to the 573 °C problem; grog does not (original §3.2 note).
6. **Temperature is inferred, not read.** Without a thermometer a crew uses glow colour, time, test pieces and melting-point witnesses (§9). Each is rough; use all together.
7. **Fuel is the limit, not clay.** A pit fire or clamp turns well under a tenth of the fuel's heat into ware heat (§7.7). Plan woodlot rotations first (Vol02 Ch6).

## 3. Prerequisites
Read Vol04 Ch2 Part 0 (hazards) and Vol04 Ch3 parts 2.2–2.4. Be able to measure length to 1 mm with a steel rule or the A04 measurement plates and weigh to 10 g (D10 Ch1) for test pieces and to 1 kg for fuel. Know your site: level, well drained, 15 m or more from buildings, trees and long grass (original §4.3), with a roofed drying space and a fuel store under cover. Clay must never freeze while wet (original §1; ice in the pores bursts it), so the working season is late May to mid September in central Alberta; the cold months are for drying, sieving, mould making and fuel cutting.

## 4. Materials (standard condition)
- **Clay:** river-bank, glacial-lake or shale-derived clay found by the original §2.1 and passing the field tests of §11. Dig below the root and humus layer. Avoid clay with limestone nodules (lime blowing, original §2.3), black organic muck and clay near spills or dumps.
- **Temper:** grog (crushed fired pot or brick, sieved to about 1 mm for pots and 2–3 mm for thick work) as first choice; clean sharp sand; for bricks, chopped straw, chaff or fine ash.
- **Water:** clean enough to drink; the amount is set by the clay (§7.4).
- **Fuel:** air-dry hardwood in two sizes (finger-thick, wrist-thick), dry dung or sawdust for the bed, charcoal for hotter work (A04-stage04). Moisture cripples the fuel budget (A04-stage04 §7.5).
- **Pit furniture:** sherds, flat stones or old brick for rests; metal sheet, roof tile or large sherds for a cover; a stone ring.
- **Test materials:** lengths of wire or scrap of known metals for temperature witnesses (§9): zinc, aluminium, copper, optionally silver. Never lead, cadmium or galvanised unknowns (§15).

## 5. Tools and how to make them (no "obtain a part")
- **Mixing and wedging table:** a flat board or a plank on legs, 60 × 90 cm; a clay slab of 5 cm cast on a board does the same job and sheds water.
- **Wooden mould for bricks:** four boards at least 20 mm thick nailed or pegged to an open frame, inside size from §7.2 (A04-F07). A strip-handled frame lets the brick slide out.
- **Pottery tools:** a rib (smooth flat stone or shaped gourd or wood), a scraper (a knife of tin or flat iron), a wooden paddle and a stone anvil for thinning walls, a sharp stick for scratch marks, a damp cloth, a smoothing stone (burnisher).
- **Turntable (slow wheel):** a board on a pivot; two boards screwed together with a greased cap-and-peg bearing give a turntable that lets coil pots be built evenly without a potter's wheel. No wheel is needed in this chapter.
- **Sieves:** a hardwood hoop with fabric from a worn shirt for fine; hardware screening or woven willow for coarse; always sieve wet or outdoors (§15).
- **Measuring bar and calipers:** a steel rule if iron has been worked (Vol04 Ch2), otherwise a marked stick and the A04 measurement plates. Calipers from two bent wooden strips and a pivot pin give repeatable wall-thickness readings.
- **Weighing:** a balance or steelyard (D10 Ch1); a hanging bucket and a known-weight stone work for the Archimedes test (§7.9).
- **Pit tools:** a shovel, a long rake, a long-handled hook (forged from 10 mm bar, Vol04 Ch2 Part 2), a bucket of water, wet sacks, leather gloves, eye protection.
- **Updraft kiln:** built from the original §4.3 plan using fired bricks from your first clamp or pit-fired bricks; the quantitative guide is §7.8.

## 6. Substitution rules
1. No grog: crush a fired pot or a brick with a stone on a hard floor outdoors, sieve it, wear a damp cloth over the nose and mouth.
2. No suitable temper at all: reduce the wall thickness, dry for longer and accept more losses; add chaff or ash at 10–20 % by volume to bricks.
3. Clay too fat (cracks drying, over 10 % shrinkage): add 20–30 % temper (original §2.4); expect the shrinkage to drop by the mixing rule of §7.3.
4. Clay too lean (crumbles in the coil test): mix with a fatter clay at one part in three or four and re-test.
5. No wooden mould: shape bricks by hand on a sanded board using a cut-out cardboard or wood template; accept ±5 % size.
6. No kiln: pit-fire (§10); no pit-fire space: a stove-fired pot (§8.3) at lower temperature.
7. No temperature indicators: use time and the four-stage schedule (§9) and fire an extra test bar in every batch.
8. No metal witnesses: use sherd-colour and hardness tests (§11) and treat all pots as "not for liquids" until proved.

## 7. Calculations with worked examples
All numbers below are produced by review/calc/a04_clay_ceramics_checks.py and are planning values, not guarantees.

### 7.1 Shrinkage and how to measure it
Linear shrinkage: **s = (L0 − L1) / L0**, where L0 is the wet length between two scratch marks and L1 is the length after drying or firing. Make a bar 150 × 20 × 10 mm of the clay as it will actually be used (with temper), scratch two marks exactly 100 mm apart on the wet surface, dry it slowly, measure, fire it in the first batch and measure again (A04-F07). Worked example: after drying the marks are 96.0 mm apart: sd = (100 − 96)/100 = 4.0 %. After firing 93.5 mm: **total s = 6.5 %** (Draft, example numbers, not a measurement).

Drying and firing percentages compound, they do not add: **s_total = 1 − (1 − sd)(1 − sf)**. With sd = 5 % and sf = 4 %: 1 − 0.95 × 0.96 = 8.8 %, not 9 %. Always take the final number from the fired bar.

Volume shrinks faster than length because three dimensions shrink: **volume loss = 1 − (1 − s)³**. Lakeside Pottery gives about 30 % volume reduction for an 11 % clay; the script gives 29.5 %, matching.

| Linear s (%) | 4 | 6 | 8 | 10 | 12 | 15 |
|---|---|---|---|---|---|---|
| Volume loss (%) | 11.5 | 16.9 | 22.1 | 27.1 | 31.9 | 38.6 |

A pot you want to hold 20 L fired must be made with an interior volume of 20 ÷ (1 − 0.271) = 27.4 L if s = 10 %.

### 7.2 Mould and wet-size from the fired size
To make a finished length L_f from clay shrinking s: **L_wet = L_f / (1 − s)**. Many people use L_f × (1 + s), which is too small by about s² (0.2 mm per 100 mm at 4 %, 1 mm at 10 %). Worked example, the original's finished brick 22 × 11 × 7 cm at s = 10 %:

| s (%) | Length (mm) | Width (mm) | Height (mm) |
|---|---|---|---|
| 6 | 234.0 | 117.0 | 74.5 |
| 8 | 239.1 | 119.6 | 76.1 |
| 10 | 244.4 | 122.2 | 77.8 |
| 12 | 250.0 | 125.0 | 79.5 |

The original quotes an inside mould of 24 × 12 × 7.8 cm, which corresponds to 8.3 %, 8.3 % and 10.3 % on the three sides (computed in the script); the height is not the same shrinkage as the length and width, so the original's mould is consistent only if the bar measurement came out near 8–10 %. Treat it as a starting point and set your mould from the measured bar. This is logged as an additive note, not a correction of the original (C-A04-CL-1).

### 7.3 Effect of grog or sand on shrinkage (planning estimate)
Fired grog does not shrink. If a fraction g of the dry mass is grog and the clay alone has shrinkage s_c, a first estimate of the body is **s ≈ s_c × (1 − g)**. This is an assumed mixing rule (not sourced); measure the actual mixed bar.

| Grog (% dry mass) | 0 | 10 | 20 | 25 | 30 |
|---|---|---|---|---|---|
| Estimated shrinkage of a 12 % clay (%) | 12.0 | 10.8 | 9.6 | 9.0 | 8.4 |

So to bring a 12 % clay under the original's 10 % limit for pots, add about 20 % grog by dry mass.

### 7.4 Clay quantity for a pot
Solid volume of a vertical-sided pot with outer diameter D, height H and wall t (planning approximation): **V = π (Ro² − Ri²)(H − t) + π Ro² t**, with Ro = D/2 and Ri = Ro − t. Worked example, fired pot D = 300 mm, H = 400 mm, t = 12 mm: wall 4.21 L plus base 0.85 L = **5.06 L of fired clay**; inner capacity π × 138² × 388 = **23.2 L**. At an assumed fired density of 1.7 kg/L the fired mass is 8.6 kg. With 10 % combined water lost in firing (assumed) the dry green mass is 8.6 ÷ 0.90 = 9.6 kg, and with plastic clay at 22 % water (wet basis, assumed) the clay to weigh out is 9.6 ÷ 0.78 = **12.3 kg**, of which 2.7 kg is water to dry off. Lakeside Pottery gives about 20 % water and 9 % organic matter for average clay, so finished ware weighs roughly 30 % less than wet clay; the 8.6 ÷ 12.3 = 70 % here agrees.

Make-size: to fire to 300 mm at 8 % shrinkage, build to 300 ÷ 0.92 = **326 mm** diameter.

### 7.5 Drying time scales with thickness squared
Water leaves through the surface, so drying time grows roughly as the square of the wall thickness: **t₂ = t₁ × (T₂/T₁)²**. If a 10 mm wall takes 4 days in your shed, a 15 mm wall takes 9 days and a 20 mm wall 16 days. This is a scaling rule from diffusion physics, not a measured value; calibrate with a test piece by weighing daily until the mass stops falling. Dry slowly and evenly: cover loosely with damp cloth the first day, turn pots daily, keep out of sun and draught (original §3.2). Bricks 7 cm thick dry for weeks; the original's June–July moulding follows.

### 7.6 Quartz inversion as a size change (order of magnitude)
Quartz expands about 1–2 % at 573 °C (Ceramic Arts Network). A body with quartz fraction q has a volume change of about **q × 1–2 %** (assumed additive): 30 % quartz gives 0.3–0.6 % by volume, or about 0.1–0.2 % linear (script). Small, but it occurs in a few degrees; a thick wall with a cold centre and a hot skin tears itself. Pass 500–650 °C slowly on the way up and the way down. Cristobalite, if present in iron-rich bodies fired well above earthenware range, contracts ~3 % near 220 °C on cooling (Ceramic Arts Network): in the cooling schedule, never open or shock a kiln below 250 °C.

### 7.7 Fuel budget for a pit fire
Heat to bring ware from 15 °C to T: **Q_ware = m × cp × (T − 15)**, with cp = 0.9 kJ/kgK (assumed for dry clay, unverified); water to evaporate: **Q_water = m_w × (2.257 MJ/kg + 4.186 kJ/kgK × 85 K)**. Worked example: 20 pots as in §7.4, each 8.6 kg, fired to 800 °C, with 2 % residual moisture left after good drying: ware 172 kg → 121.6 MJ; water 3.4 kg → 9.0 MJ; total **130.6 MJ**. Air-dry wood is 15.5 MJ/kg (FAO T0269E, as used in A04-stage04), so at efficiencies of 5 %, 10 % and 20 %:

| Pit/clamp efficiency (assumed) | Fuel energy (MJ) | Dry wood (kg) |
|---|---|---|
| 5 % | 2,611 | 168 |
| 10 % | 1,306 | 84 |
| 20 % | 653 | 42 |

Plan at 5 % for a first pit fire: **170 kg of dry wood for 20 pots of this size**, and have another 30 % in reserve. Efficiency has never been measured here; weigh your fuel and ware (§14) and replace the table with your numbers.

Cross-check against the original's brick figure of 3–6 t dry wood per 1,000 bricks (stated uncertain): 1,000 bricks of 2.7 kg (assumed) to 900 °C with 2 % residual moisture need 2.29 GJ useful; 3 t of wood is 46.5 GJ, an overall efficiency of **4.9 %**; 6 t gives **2.5 %**. These sit at the low end of the pit/clamp range of the table above, so the original's range is plausible; it is not confirmed.

### 7.8 Updraft kiln: wall heat and burn rate
A brick kiln stores heat in its walls. Take 1,000 bricks × 2.7 kg = 2,700 kg (assumed brick mass; weigh yours), half of it brought to 900 °C on average (assumed): 2,700 × 0.9 × 885 × 0.5 = **1,075 MJ**, about eight times the heat the ware itself takes (137 MJ for the 20 pots at 900 °C). A first firing of a new kiln therefore burns most of its fuel on the walls; later firings in a still-warm kiln do better. Reusing a warm kiln for consecutive firings, and insulating the walls with clay-straw outside, saves fuel. Heating-rate power: bringing 172 kg of ware up at 100 °C/h needs 172 × 0.9 × 100 ÷ 3600 = **4.3 kW into the ware**; at an assumed 10 % efficiency that is 10 kg of dry wood per hour. Loading, at an assumed 30 % fill: a 1 m³ chamber holds about 10 pots of 300 × 400 mm (script). A schedule that rises 50 °C/h to 120 °C, holds, then 60 °C/h to 350 °C, 80 °C/h to 650 °C and 100 °C/h to 800 °C takes **11.2 hours of ramp** plus holds (script). Treat the rates as planning targets for a first firing, not as sourced values.

### 7.9 Absorption and porosity from weighings
Soak a fired test piece 24 hours in cold water, wipe the surface, weigh Ms; dry it in a warm place or oven until the weight is constant, Md; if a balance can weigh it suspended in water, Msusp. **Absorption = (Ms − Md)/Md × 100**; **apparent porosity = (Ms − Md)/(Ms − Msusp) × 100**; **bulk density = Md/(Ms − Msusp)**. Worked example with illustrative (not measured) numbers Md = 410 g, Ms = 466 g, Msusp = 262 g: absorption 13.7 %, porosity 27.5 %, bulk density 2.01 g/cm³. The original's 12 % rule (under about 12 % good brick) and the stricter figures of the editorial addendum (about 17 % for severe-weathering brick, unverified) apply to this test.

### 7.10 Temperature witnesses: fixed points
Metals with known melting points give fixed temperature markers: zinc 419.5 °C, aluminium 660.3 °C, silver 961.8 °C, copper 1084.6 °C (standard handbook values, not re-fetched). Put a 5–10 mm piece of each on a sherd at the hottest and coolest points of the load; the ones that have melted tell you the temperature was above that point. Spacing between the aluminium and copper points is 424 °C, which covers earthenware (aluminium melts, copper does not: between 660 and 1085 °C).

## 8. Methods by operating condition
### 8.1 Standard (workshop, bricks, kiln, time)
Prepare clay a season ahead (dig, weather, soak, sieve, wedge; original §2.4). Make a shrinkage bar of every batch. Build pots by coils on a turntable, burnish at leather-hard, dry 10–20 days by thickness, fire in an updraft kiln (original §4.3) to 800–900 °C using §9 and the schedule of §7.8, with witnesses. Log everything (§14).

### 8.2 Resource-constrained (no kiln, few tools, short season)
Pit-fire (§10) with a pre-dried load, 60–80 kg of wood per 10 small pots, stone and sherd rests, a sheet or tile cover. Accept 10–30 % losses on first firings. Use pots for dry storage and water carrying only after a leak test (§11).

### 8.3 Emergency (no time, no pit, no fuel stock)
Make **stove-fired ware**: small thin pots or cups, dry in the warm air near a stove for 2–3 days, then pre-warm on the stove top and fire by burying in the embers of a wood stove or large hearth fire for several hours; cool in the ashes overnight. Expect temperatures near the low end of the pit range (§9) and 30–50 % losses. Do not use these vessels to cook or hold water for drinking; boil water in metal (Vol01 Ch1). Use daubed clay-sand (original §4.2) for sealing stoves and ovens rather than firing.

### 8.4 Last resort (no firing possible)
Sun-dried clay vessels are not waterproof and slake in water (§2 stage b). They can still hold dry grain, seed and dry goods if kept indoors. Cob and clay-sand daub (Vol06 Ch2) are unfired uses. Never use unfired clay vessels for water, cooking or fire. Salvage first: glass jars, metal pots, stoneware crocks and brick from ruins (original §1) beat a poor first pot.

## 9. Reading temperature without an instrument
Use these together and log each. All are approximate and unverified for your clay.

| Evidence | Meaning (approximate) |
|---|---|
| Steam from the clay mouth, hiss on a drop of water | Still below about 120 °C; hold here |
| No visible glow in a dim shed | Below about 500 °C |
| First faint dull red in darkness | About 500–600 °C (the commonly quoted visible-red onset; unverified here) |
| Cherry to orange-red glow, fuel and ware the same colour | About 700–900 °C |
| Zinc piece melted on sherd | Above 419.5 °C |
| Aluminium melted | Above 660.3 °C |
| Silver melted | Above 961.8 °C |
| Copper not melted | Below 1084.6 °C |
| Sherd rings when struck, cannot be scratched with a steel nail | Fired to near the low end of hard earthenware |
| Sherd dissolves or slumps in soak or flame | Underfired or overfired (compare with §12) |

Time since lighting is the second tool: the schedule in §7.8 takes about 11 hours of ramp to 800 °C; a pit fire that reaches glowing heat in under 90 minutes was heated too fast. The third tool is the fired test bar: its shrinkage and absorption record what happened.

## 10. Steps (pit fire, A04-F08)
1. Make and weigh test bars from the same clay; make a leak-test sherd.
2. Dry all pots to constant weight (§7.5). A pot that feels cool on the cheek is still damp (original §3.4). Weigh two sample pots; stop when daily weight stops changing.
3. Dig a pit about 1.0 m wide at the top, about 0.25 m deep, flat floor; keep 15 m clear of buildings, trees and dry grass; set a stone ring on the windward side; have a water bucket, wet sacks and a long rake at hand (original §3.4 Safety). Do not fire in wildfire season or under a fire ban (original).
4. Lay a 10 cm bed of dry wood, dung or sawdust on the floor; set sherd rests on it.
5. Warm each pot beside a small fire for 30–60 minutes (original §3.4 step 2) until too warm to hold comfortably; do this just before loading.
6. Stand the pots on the rests with at least 5 cm between them and the pit wall. Place the witnesses and a test bar with the pots.
7. Stack finger-thick dry wood around and between pots, then a ring of wrist-thick wood above; cover with metal sheet or sherds as a heat shield but leave an air gap (A04-F08).
8. Light from several sides with a small fire and let it spread **slowly**; feed small wood for the first hour so the clay passes 120 °C slowly (§2 stage a).
9. Over the next 2–3 hours add fuel steadily; between about 350 °C and 650 °C (barely visible to dull red) do not add large wood suddenly.
10. Hold a glowing mass for 1–2 hours (original §3.4 step 6). Do not add anything that makes dense smoke at the end.
11. Let the fire burn down; cool 8–12 hours minimum (original). Do not lift pots from hot ash or set a hot pot on cold ground; cold or wet air through 573 °C and 220 °C cracks them.
12. Open, sort, tap each pot (ring test, §11), run the leak and soak tests, weigh, log.

## 11. Inspection and tests
- **Ribbon, coil, jar and bar tests (clay):** original §2.2; use the shrinkage bar of §7.1 first.
- **Ring test:** tap a fired pot with a knuckle or wooden peg; a clear ring means no through-crack, a dull thud means a crack or underfiring.
- **Scratch test:** a steel nail should not easily scratch the fired body; if powder falls, underfired.
- **Leak test:** fill with clean water, set on dry paper for a day; a dark patch on the paper shows seepage. Unglazed earthenware seeps by design; slip, burnish or a dry-use designation covers it.
- **Slake test:** place a sherd in water for a day; if it softens or crumbles, temperature was below about 500 °C and the clay's combined water never left (§2 stage b).
- **Absorption test:** §7.9 on a test bar or a spare sherd.
- **Freeze-thaw test for brick and tile:** soak, freeze overnight outdoors in winter, thaw; repeat five times; any flaking or cracking is a failure for outdoor use.
- **Lime blowing:** soak a fired sample a day; flaking shows limestone (original §2.3).
- **Record:** write down the batch, clay, temper, shrinkage and firing result before use.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Remedy |
|---|---|---|
| Cracks while drying | Dried too fast, uneven walls, clay too fat | Dry slower, cover; add 20 % grog (§7.3); equalise thickness |
| Pot bursts or explodes in fire | Damp clay; air pockets; heated too fast through 120 °C | Wedge, dry to constant weight (§7.5), pre-warm, light slowly |
| Cracks in the fire at mid-heat | Too fast through 350–650 °C or quartz inversion (573 °C) | Slow the rise; use grog instead of quartz sand; thinner, even walls |
| Pot cracks when cooling | Cold air or ground; cristobalite below about 220 °C | Cool in ashes; keep covered; never open early |
| Pot crumbles in water | Fired below about 500 °C | Re-fire hotter; use only for dry storage |
| Black grey core in broken piece | Fired fast with organics or damp; carbon trapped | Slow the 200–650 °C stage; soak at peak |
| Flaking pits after soaking | Limestone (lime blowing) | Sieve over 2 mm lumps; fire hotter |
| Pot slumps or melts | Overfired for this clay, or flux in clay | Add sand or grog; fire cooler; check test bar |
| Pot size wrong by more than 3 % | Shrinkage not measured or mixed body changed | Re-measure bar; recompute §7.2 |
| Pot leaks | Underfired, too porous | Burnish; re-fire; keep for dry use only |
| Fire will not reach heat | Wet fuel, no air | Dry fuel; add cover and draft; use A04-stage04 moisture penalty |
| 30 % losses on first firing | Normal learning loss | Log and adjust; reduce load per firing |

## 13. Maintenance, resource use, environmental limits
Kiln: after every firing remove ash, inspect the lining and bricks for cracks and patch with clay-sand (original §4.2) before the next firing; roof the kiln or cover it; never let a damp kiln freeze with wet clay in it. Pits: refill and reuse the earth for daub after weathering. Pots in use: dry storage pots last years if kept dry; cooking pots crack with cold shock, so heat and cool them slowly. Clay supply: dig from a pit away from slopes and watercourses; re-fill and re-grade. Fuel: one batch of 170 kg is 0.7 stacked m³ of aspen at 250 kg/m³ (A04-stage04 density figure); coordinate with coppice (Vol02 Ch6). In Alberta: work late May to mid September; never let wet clay or green brick freeze; fire only in low-wind, non-drought, non-ban conditions; dry clay indoors in winter.

## 14. Printable clay and firing log
| Date | Clay source | Temper type, % | Shrinkage bar dry % | Shrinkage bar fired % | Wall mm | Dry days | Dry weight kg | Fuel weighed kg | Moisture feel | Lit | Smoke or glow times | Witnesses melted | Peak est. °C | Cooling h | Pots made / good | Absorption % | Problems |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | |

## 15. Risks and what needs specialist review
- **Silica and clay dust:** dry sand and clay dust cause silicosis over years (original). Wet-sieve, work outdoors upwind, damp cloth over nose and mouth, never sweep dry.
- **Fire and burns:** the pit and kiln burn hot. Bare soil ring, water, long tools, leather gloves, natural fibres, eye protection (shards fly).
- **Carbon monoxide:** any enclosed firing, including a stove firing in a closed room, gives off carbon monoxide; work outdoors or in an area with a chimney draw (original Part 0; A01 chapter).
- **Asbestos and ceramic fibre:** salvaged kiln linings, boards and pipe lagging may be hazardous (original §Safety); do not cut or burn unknown white or grey fibrous insulation.
- **Heavy metals and glaze:** this chapter gives no glaze method. Do not use lead, copper, cadmium or unknown salvaged glazes or colourants for any vessel that touches food or drink; the glaze-fired food-vessel question needs specialist review. Burnished, slipped or unglazed earthenware only.
- **Metal witnesses:** use only the metals listed in §7.10, on a sherd, in small pieces; never lead, cadmium, galvanised or painted metal; molten aluminium and zinc must never meet water.
- **Clay pre-filter:** original §3.5; a clay pre-filter does not make water safe; boil or disinfect afterwards (Vol01 Ch1).
- **Not verified:** cp of clay, fired density and plastic water content for local clays, the visible-glow temperatures, the heating-rate schedule, the pit and kiln efficiencies, the grog mixing rule, the drying-time scaling and the freeze-thaw criteria. Specialist (ceramics and industrial-hygiene) review is required before use on any vessel for food, drinking water or any hot-work lining.

## 16. Illustrations
Figure A04-F07: shrinkage bar and brick mould sizing (monochrome, draft, rendered and viewed). Figure A04-F08: pit-fire side section with numbered parts (monochrome, draft, rendered, viewed, labels corrected). Planned but not drawn: updraft-kiln plan (original §4.3), clamp kiln, coil-pot sequence.

## 17. Sources and verification status
Consulted 2026-12-03: Lakeside Pottery, "Clay, Drying and Firing Process" (lakesidepottery.com/HTML Text/Tips/Clay drying and firing process.htm; shrinkage 4–15 %, 11 % → ~30 % volume, ~20 % water and 9 % organics, dehydration ~350–500 °C, quartz inversion 573 °C, carbon and sulphate burn-off to ~900 °C, total shrinkage 8–12 %, red clay hardens ~1000 °C and melts ~1250 °C); Ceramic Arts Network, "Quartz Inversion and Other Important Stages of Firing Pottery" (ceramicartsnetwork.org, excerpt of Zakin and Bartolovic, *Electric Kiln Ceramics*; quartz 1–2 % expansion at 573 °C, cristobalite ~3 % contraction at ~220 °C); original Vol04 (Ch3 and the editorial addendum v04-c03-ceramics-brick-lime-glass-pass3); A04-stage04 (wood heating value basis). Both web sources are potters' pages written for studio kilns, not engineering references for primitive firing; they are used for temperatures and trends, not exact values.
**Unverified:** heat capacity, densities, water contents, efficiencies, grog rule, drying scaling, glow-temperature ranges, standard melting points (not re-fetched), freeze-thaw criteria. **Not done:** no pots, bricks or kiln made; no specialist review; no print proof; no independent re-run. Level: Draft; source-supported; calculation-checked.
