# A06 Ch2 supplement B — Chimneys and flues (draft, cooling, creosote, clearance, carbon monoxide), mortar and lime quantities, and the heat and drying of earth walls: quantified and re-checked
Additive draft. Extends original Vol 6 Ch 2 §6.1, §8 (chimneys, hearths and fireplaces) and Addendum B (mortar and plaster quantities). Nothing in the original is replaced; where a number differs the difference is proposed in the correction register (C-A06-39 to C-A06-45) and the original text stays as written.

**Verification label for this whole file:** Draft. Calculation-checked by the author (script `review/calc/a06_ch2b_chimney_masonry_calc.py`, 51 assertions, exit 0). Source-supported at search-excerpt level only for the height rule, the 51 mm clearance, the 12.5 to 25 Pa stove draft and the 120 °C creosote threshold. Not independently re-run. No physical test. Not engineer-reviewed. Not specialist-reviewed (chimneys and stoves are on the DECISION-002 review list, priority 3).

## 1. Purpose
Give a builder with a spade, a trowel, a plumb line, a few bricks or stones and a roll of clay-sand mortar a way to decide, before building, (a) how tall and how warm a chimney must be to draw at −33 °C and at +15 °C, (b) where the chimney must stand so that it stays warm enough not to coat itself in creosote, (c) whether a fireplace is worth building, (d) how a small leak at a stove joint turns into a carbon monoxide problem in a closed room, (e) how much mortar, lime and plaster to prepare for a brick, stone or adobe building so the work is not stopped half done, and (f) whether an earth wall keeps a room warm and whether it can dry before the first frost.

## 2. Principles
1. **A chimney is a pump powered by temperature difference.** The draft is dP = g × H × p/R × (1/T_out − 1/T_gas), where H is the height, p the air pressure, R = 287 J/kgK and temperatures are absolute. Only the gas temperature averaged over the height counts; the temperature at the stove collar does not.
2. **Flue gas cools as it climbs.** The cooling follows T(x) = T_amb + (T_exit − T_amb) × exp(−x/L), where L = (mass flow × specific heat) / (heat loss per metre per kelvin). A small fire has a small mass flow, so L is short and the top of the flue is cold. A cold top draws weakly and deposits creosote.
3. **Inside beats outside.** A flue in the heated house starts from 15 °C, not −33 °C, and warms the room with the heat it sheds. An outside flue loses that heat to the weather and takes hours to warm up.
4. **A fireplace is a room-air pump.** It pulls five times the house's design heat load out of the room.
5. **A leak is a ratio.** Carbon monoxide in a room is (leak fraction × flue flow × CO in flue) ÷ (ventilation flow). The numbers are small until the stove smoulders; then a 1 % leak is enough to make a room unsafe.
6. **A mortar budget is geometry plus waste plus joint thickness.** The joint thickness dominates: 15 mm joints need 39 % more mortar than 10 mm joints.
7. **An earth wall stores heat but does not stop it,** and drying time is evaporation-limited.
8. **Confirm before correcting.** Where an original number reproduces, this chapter says so.

## 3. Prerequisites
Original Vol 6 Ch 2 §3 (footing below frost), §5 (brick), §6 (earth) and §8 (chimney) and Vol 4 Ch 3 (bricks, lime, mortar, kilns). A06 Ch2 supplement (foundation bearing, masonry unit weights as assumed). A06 Ch3B (stove clearances, combustion air, 0.25 air-change limit, design load 1,997 W for the 5 × 6 × 2.4 m room, humidity). A01 (stoves, chimneys and carbon monoxide). A05 (thermometer, balance). A10 reference cards for squares, square roots and exponentials (the exponential used here is e^−x; values for x = 0.5, 1, 2, 3 are 0.61, 0.37, 0.14, 0.05).

## 4. Materials
- **Chimney:** clay flue tile or hard-fired brick for a liner; hard brick (rings when struck, original §5.1) for the stack; clay-sand mortar (original §4.4) with fireclay for the firebox; no lime mortar near the fire; stone or brick for the footing and hearth; iron or clay cleanout door; sheet metal for flashing and fire-stops; sand or ash for the 1 cm gap round the liner; mineral wool or dry sand for fire-stops; a stone slab for the cap.
- **Measurement:** a transparent hose or glass tube and water for a draft gauge (§5); a straight board and a plumb line; a wire hoop and brush or a bundle of green spruce branches and rope for sweeping; damp straw or green leaves for the smoke test; a thermometer (A05) with a range to at least 250 °C if available; a CO alarm if one can be salvaged.
- **Mortar estimation:** a marked bucket, a balance (A05), a tape or knotted cord, a notebook.
- **Earth testing:** test boxes 60 × 5 × 5 cm, a jar, a spade, a trowel, a sieve.

## 5. Tools and how to make them
- **Draft gauge (manometer).** A clear hose bent into a U, half filled with water, one leg open to the room and the other attached to a drilled hole in the stovepipe or the chimney base (cork or clay seal). The water level difference in millimetres × 9.81 is the pressure in pascals. 12.5 Pa is 1.28 mm of water, 25 Pa is 2.55 mm: too small to read on a vertical U. **Inclined version:** lay the open leg along a board at a slope of 1 in 10 (rise 10 cm over 1 m of board). The water then moves along the tube 10 times as far: 12.8 mm for 12.5 Pa, 25.5 mm for 25 Pa. Mark the board in 5 mm steps. Colour the water with soot or ink so the meniscus can be seen. Check zero with both ends open; check once by blowing gently and noting the reading. **Calibration limit:** home-made; trust it to about ±30 %; its job is to see whether the chimney draws a lot, a little or none.
- **Draft indicator without a gauge.** A strip of tissue or thin cloth, 2 cm × 15 cm, held at the open stove door: it should lean steadily into the stove. A candle held at the damper plate flame leans inward. Both are qualitative only.
- **Plumb line and level for the stack.** A cord, a stone and a water level (original Vol 6 Ch 1). The stack must be plumb to ±1 cm per metre.
- **Flue brush.** A bundle of green spruce or willow branches, 15 cm to 20 cm thick, tied round a weighted rope; or a wire hoop slightly larger than the flue with strips of old chain. Pulled up and down by two people with a rope.
- **Smoke bomb for the smoke test.** A handful of damp straw on a small fire. No other material.
- **Mortar box and measures.** A box 1 m × 0.5 m × 0.1 m holds 50 L, a bucket 10 L, a smaller 5 L; mark the buckets by pouring water from a known container and weighing on a balance (1 kg = 1 L of water).
- **Moisture check for earth.** A piece of the wall dried in a warm room and weighed before and after: the weight lost divided by the dry weight is the water content (§9.10).

## 6. Substitutions
| Missing | Substitute | Cost of the substitute |
|---|---|---|
| Clay flue tile | Hard-fired brick laid in a square 15 × 15 cm channel, joints filled with clay-sand and smoothed with a wet cloth wrapped on a stick | Rough joints collect soot; sweep more often; inspect every spring |
| Salvaged metal liner | Insulated metal pipe from salvaged stovepipe in a sleeve of straw-clay or mineral wool (25 mm) | Best top temperature (§9.3), but needs a non-combustible sleeve; the original's 5 cm clearance still applies |
| Fireclay mortar | Clay-sand mortar from the same clay used for bricks (original §4.4) | Cracks if overheated; repair each year |
| Cleanout iron door | Clay-brick plug sealed with clay-sand | Soot access only when plug removed; smoke leak risk |
| Draft gauge | Tissue strip, candle and the smoke test | No numbers; can tell dead from alive |
| Mortar measure | Count bricks and use the per-brick figure (§9.9) | ±20 % |
| Lime mortar for brick | Clay-sand mortar inside a dry house (original §4.4) | Washes out in rain; no use outdoors without a roof overhang |
| Scales | Fill the same bucket and count buckets | ±10 % |

## 7. Steps
### 7.1 Standard condition (time, materials, labour available)
1. **Choose the stack location (§9.3, §9.4).** Put the flue inside the house, rising near the ridge, never on an outside wall. Interior chimney: the top at 10 kW stays 70 °C or more; the same chimney outside at −33 °C is near 12 °C (§9.3).
2. **Footing.** Dig below frost (original §3.1; 1.5 m inside a heated house). Footing at least 60 cm wider than the stack each side, own foundation, never shared with the house.
3. **Hearth and firebox.** Hearth 40 to 45 cm in front of the opening and 20 cm at each side (original). Firebrick and fireclay in the firebox. No wood below the hearth.
4. **Liner and wall.** Liner continuous from the firebox or thimble to above the cap; smooth inside; plumb. One brick wythe (11 cm) round it inside a dry house, two (22 cm) for exposed stacks (§9.7). Leave a 1 cm gap of sand or ash between liner and brick.
5. **Clearance and fire-stops.** 5 cm of open air between masonry and any wood, open at the top and the bottom, closed at each floor by a metal or brick fire-stop (§9.7). Nothing combustible in the gap, no insulation, no stored goods.
6. **Height.** The top 0.91 m (3 ft) above where the chimney leaves the roof and 0.61 m (2 ft) above anything within 3.05 m (10 ft) horizontally. At a ridge exit this means 0.91 m above the ridge or more. The original's 0.9 m and 0.6 m agree.
7. **Cap.** Stone slab on short posts or brick cap with drip edge; the area under the cap at least 2× the flue area.
8. **Cleanout.** Iron or brick door at the base, sealed with clay-sand.
9. **Dry slowly.** 3 to 5 days of small fires. Steam and fine cracks are normal; wide cracks are not.
10. **Draft and smoke test (§11).**
11. **Install a CO detector or a watch routine (§9.8).**

### 7.2 Resource-constrained condition (little brick, no tile, no iron)
1. Use a metal stove pipe through a masonry or mud thimble inside the house, with the pipe insulated by a 25 mm wrap of mineral wool or dry straw-clay above the ceiling (outside the room only), and a 46 cm clear air gap from wood (A06 Ch3B). Keep the pipe inside for as much of its height as possible.
2. If the top must stand outside, keep the outside section short (under 1.5 m) and insulate it. The outdoor cases in §9.3 show what the alternatives cost.
3. Keep the firing rate up: burn smaller, hotter, drier fires rather than a large smouldering fire (§9.2, §9.3, §9.8).
4. Check the draft with the tissue strip every day for the first week.

### 7.3 Emergency condition (the existing chimney is damaged, a cold snap has begun)
1. Do not light a fire in a cracked, leaning or unlined chimney (original §8.4). If the room must be heated tonight, use a stove with a metal pipe taken out through a window or wall opening with a non-combustible panel, 46 cm clear air gap, 4 m or more of height and a cap. Test with smoke first.
2. Keep fires small and bright. Never let a stove smoulder overnight (§9.8).
3. Keep one door or a window open by 3 cm until the stove has been drawing for 10 minutes.
4. Post a watch: someone awake with the stove, or no fire.
5. Replace the emergency arrangement with a proper chimney as soon as the materials are available; do not live with it past the winter.

### 7.4 Last-resort condition (no chimney, a fire must be made indoors to survive)
Treat this as a dangerous exception. Open a hole in the roof or wall above the fire at least 40 cm across, keep the fire small, use dry hardwood, keep everyone low and near the floor air away from the smoke layer, and watch each other for headache, nausea or drowsiness (CO). Keep the door open while the fire is burning. Put it out when sleep begins. Stop conditions: any person with headache, confusion or vomiting; any flame reaching the roof. Rebuild a chimney before the next night. An open fire with a roof hole draws far better than any room-sealed fire, but loses heat quickly (§9.5).

## 8. Drawings
- **A06-P15** Flue gas temperature against height for four chimney types at 10 kW (development/illustrations/A06/A06-P15-flue-gas-temperature-up-the-chimney-20261204T190000Z.svg).
- **A06-P16** Stack draft against height for outdoor temperatures −33 °C and +15 °C and flue gas 120 °C and 200 °C, with the 12.5 to 25 Pa stove requirement band (A06-P16-stack-draft-versus-height-20261204T190000Z.svg).
- **A06-P17** Chimney section: footing, hearth, thimble, liner, 5 cm open air gap, fire-stop, cap, height rule (A06-P17-masonry-chimney-section-and-height-rule-20261204T190000Z.svg). Not to scale; rendered and viewed.
Prior plates A06-P08 and A06-P09 (Ch3B) show the wall sections and the stove clearances. No photographs; no identification images.

## 9. Measurements, formulas, worked examples
All values from `review/calc/a06_ch2b_chimney_masonry_calc.out.txt`.

### 9.1 Draft formula and the original dimensions
dP = g H (p/R)(1/T_out − 1/T_gas).
- Check of the published form: g × p0 / R = 3,463 Pa·K per metre at sea level (the fetched excerpt gives 3,460); reproduced within 0.1 %.
- Site pressure at 650 m elevation (central Alberta, an assumed site value) from the standard atmosphere: 93.8 kPa, 0.925 of sea level.
- **Worked example.** H = 4.5 m, outside −33 °C (240.15 K), mean gas 120 °C (393.15 K): dP = 9.81 × 4.5 × (93,800/287.05) × (1/240.15 − 1/393.15) = 44.1 × 326.8 × 0.001620 = 23.4 Pa. At +15 °C outside the same chimney gives 13.4 Pa.

Draft in pascals at 650 m (mean gas temperature over the height):

| H (m) | Outside | gas 80 °C | gas 120 °C | gas 200 °C |
|---|---|---|---|---|
| 3.0 | +15 | 6.1 | 8.9 | 13.0 |
| 4.5 | +15 | 9.2 | 13.4 | 19.6 |
| 6.0 | +15 | 12.3 | 17.8 | 26.1 |
| 3.0 | −10 | 9.3 | 12.1 | 16.2 |
| 4.5 | −10 | 14.0 | 18.1 | 24.3 |
| 6.0 | −10 | 18.6 | 24.2 | 32.4 |
| 3.0 | −33 | 12.8 | 15.6 | 19.7 |
| 4.5 | −33 | 19.2 | 23.4 | 29.6 |
| 6.0 | −33 | 25.6 | 31.2 | 39.4 |

**Finding (C-A06-39).** A06 Ch3B's 17 to 21 Pa at 3 m and 25 to 32 Pa at 4.5 m at −33 °C reproduce only at sea-level pressure (16.8 to 21.3 Pa; 25.2 to 32 Pa). At 650 m the figures are 7.5 % lower: 15.6 to 19.7 Pa and 23.4 to 29.6 Pa. The Ch3B conclusion (draft at design cold is stronger than the room's pressure difference) stands. The draft required at the collar is 0.05 to 0.10 in w.c., 12.5 to 25 Pa (fetched excerpt, RDOS BC chimney fact sheet, 2026-12-04; another excerpt gives 0.04 to 0.08 in w.c., 10 to 20 Pa). With a short chimney and a mild day the draft is below that: 3 m, +15 °C, gas 120 °C is 8.9 Pa. **A short chimney at mild temperatures is the usual smoky stove.** Wind is much larger than any of these: a 20 km/h wind has a dynamic pressure of 18.5 Pa and a 40 km/h wind 74 Pa (§9.9, script s11), so the cap position (above the ridge, at the quiet air above the roof) matters as much as the stack height.

### 9.2 Flue gas flow
Mass flow = fuel mass flow × (1 + air ratio), fuel = kW ÷ 15 MJ/kg (air-dry wood, ASSUMED), stoichiometric air 5.7 kg per kg (as Ch3B, not fetched), excess air given as a fraction.

| Fuel input | Excess air | Flue gas | m cp |
|---|---|---|---|
| 5 kW | 100 % | 4.1 g/s | 4.5 W/K |
| 10 kW | 100 % | 8.3 g/s | 9.1 W/K |
| 20 kW | 100 % | 16.5 g/s | 18.2 W/K |
| 10 kW | 200 % | 12.1 g/s | 13.3 W/K |
At the design load of the Ch3 room (1,997 W heat loss) the stove burns about 0.83 kg of dry wood per hour; a 10 kW fire is a hot fire that would need more than the room's load. The 5 kW case is a slow burn.

### 9.3 Cooling up the chimney (the central new result)
Model: T(x) = T_amb + (T_exit − T_amb) exp(−x/L), L = m cp / (U P). Stove exit gas 250 °C (ASSUMED), chimney 4.5 m. U·P is the heat loss per metre of chimney per kelvin: steel pipe 0.478 m perimeter × 8 W/m²K indoors (3.8 W/mK) or × 14 W/m²K outdoors with wind (6.7 W/mK); masonry from layer resistances (inside gas film 0.10, liner 0.015 m at k 1.0, brick 0.11 m at k 0.7, outside film 0.13 indoors or 0.04 in wind), square stack perimeter about 1.16 m for one wythe and 1.40 m for two wythes; 25 mm mineral wool at k 0.04 for the insulated case. All ASSUMED, not fetched.

Top gas temperature (°C) and draft (Pa) at −33 °C outside:

| Chimney | 5 kW top / draft | 10 kW top / draft | 20 kW top / draft |
|---|---|---|---|
| Bare steel pipe indoors | 20 / 17.6 | 50 / 22.7 | 106 / 27.0 |
| Bare steel outdoors | −33 / 7.0 | −23 / 13.4 | 21 / 20.9 |
| One brick wythe indoors | 29 / 19.7 | 71 / 24.6 | 130 / 28.3 |
| One brick wythe outdoors | −26 / 12.2 | 12 / 19.8 | 80 / 25.7 |
| Two brick wythes outdoors | −18 / 14.6 | 32 / 22.0 | 102 / 27.0 |
| Insulated metal outdoors | 97 / 26.7 | 159 / 29.6 | 200 / 31.0 |

(The "draft" column integrates the density difference against −33 °C air along the whole height, so it already includes the cooling.)

Reading:
1. **Draft is rarely the problem at design cold. Creosote is.** Every case except the insulated metal and the 20 kW interior brick stack ends below 120 °C (the temperature below which condensation and creosote deposit increase, from a fetched excerpt of the National Chimney Authority; the original mentions creosote qualitatively). At 10 kW an interior one-wythe brick stack has gas at 71 °C at the top. **The original's "taller, warmer, straighter" is right, but "warmer" needs a number: insulate or keep it inside, and burn hot.** My first-run expectation that an interior brick stack at 10 kW would stay above 100 °C was wrong; the computed value is 71 °C and the text uses it.
2. **A slow fire in an exterior flue has less draft than the stove needs.** 5 kW through bare steel outdoors at −33 °C gives 7.0 Pa, below 12.5 Pa (the script asserts this). A 5 kW fire in one wythe of exterior brick gives 12.2 Pa: marginal. This is the "smokes in the evening when I turn the damper down" case.
3. **Interior is better than exterior in every row.** At 10 kW the one-wythe interior chimney's top is 71 °C against 12 °C outdoors.
4. **Insulation of the exterior flue is the strongest single fix**: the top rises from −23 °C to 159 °C at 10 kW.
5. **Chimney warm-up (script s4).** A one-wythe exterior stack 0.40 m square with a 0.18 m liner is 230 kg per metre, 1.0 tonne over 4.5 m. Warming it from −33 °C by an average 80 K needs 69.5 MJ (19.3 kWh). If 60 % of the gas enthalpy above ambient reaches it, a 10 kW fire needs 12.5 hours; 20 kW, 6.2 hours; 5 kW, 25 hours. An interior stack starting at 15 °C needs 30 MJ and 6.6 hours at 10 kW. These are first-order upper bounds (only the inner layers must warm), but the order of magnitude explains why an exterior masonry stack never warms on a slow fire in a cold snap. **Build the stack inside; if you must build outside, keep fires hot and expect creosote.**

### 9.4 Flue area and the fireplace
- 15 cm round = 176.7 cm²; 6 in (15.24 cm) = 182.4 cm²; the original's "≈180 cm²" reproduces within 2 %.
- The original's "fireplace flue about 1/10 of the opening". A 0.9 × 0.7 m opening is 0.63 m²; one tenth is 630 cm², a 25 cm square or a 28 cm round flue (script s5).
- **What the fireplace does to the house.** Flue 0.0625 m², K = 3 for entry and cap losses and friction factor 0.03 (ASSUMED), outside −33 °C. Flue gas diluted with room air to 100 °C mean and a 4.5 m chimney: draft 21.4 Pa, flue velocity 3.75 m/s, room air removed 651 m³/h (face velocity 0.29 m/s), heat loss 9.9 kW (from 15 °C to −33 °C at 1,005 J/kgK). For a 6 m chimney the removal is 736 m³/h and 11.2 kW. A 72 m³ room would be changed 9.0 times an hour.
- **Finding (C-A06-41).** The fireplace's air heating loss is **five times the Ch3 room's whole design heat load** (1,997 W). A fireplace burns more than 1 kg/h of fuel merely to heat the air it pulls out of the room. The original says fireplaces are acceptable; this is a quantified reason to prefer a stove or masonry heater for living quarters and keep a fireplace for large halls or where fuel is free. A damper and a closed-door glass would reduce it; no number is given here.

### 9.5 Stove air supply and tight houses
- A stove at 10 kW takes about 26 m³/h of air. With the Ch3B leak area of 75 cm² (0.5 air changes at 3 Pa) the room under-pressure needed is 1.6 Pa (script s6).
- In a very tight house (15 cm², the 0.1 ACH class) the same stove needs 39 Pa of under-pressure, more than the chimney can give (12.5 to 30 Pa). The stove then starves, back-draws and smokes. **The 100 mm combustion-air duct of Ch3B is therefore essential in any house that has been well sealed.** This agrees with Ch3B.

### 9.6 Carbon monoxide from a small leak
Model: steady state, C_room = f × q_flue × C_flue ÷ q_vent, with f the fraction of flue gas escaping into the room, C_flue the CO in the flue gas, q_flue the flue gas flow expressed at 20 °C, and q_vent the room's fresh-air flow. The room is 72 m³. The fuel is 10 kW burning slowly (50 % excess air), flue CO 10,000 to 30,000 ppm (ASSUMED for smouldering; not fetched; hot clean fires have a small fraction of this).

| Leak fraction | CO in flue | 0.25 ACH | 0.5 ACH |
|---|---|---|---|
| 0.1 % | 10,000 ppm | 11 ppm | 6 ppm |
| 0.1 % | 30,000 ppm | 34 ppm | 17 ppm |
| 1 % | 10,000 ppm | 114 ppm | 57 ppm |
| 1 % | 30,000 ppm | 343 ppm | 171 ppm |
| 5 % | 30,000 ppm | 1,714 ppm | 857 ppm |
With no ventilation at all a 1 % leak of the 30,000 ppm case raises the room by 1.4 ppm per minute: 35 ppm in 25 minutes and 200 ppm in 140 minutes.
The thresholds used for comparison (35 ppm as a one-hour recommended limit, 200 ppm for headache within two to three hours, 1,200 ppm as immediately dangerous) are recalled values, not fetched, and are unverified; this chapter does not rely on any single number: the action is **get out, ventilate, find the leak** at the first headache, nausea or drowsiness. **Finding (C-A06-42).** A 1 % leak (a loose pipe joint or a cracked liner) is enough to push the room above 35 ppm at 0.25 ACH in the smouldering case. The remedy is the original's: clean joints, sealed with clay-sand or stove cement, a hot fire, no smouldering, and an alarm if one can be salvaged. A06 Ch3B's 0.25 ACH minimum is not a safe floor for a leaking stove.

### 9.7 Surface temperature and the clearance
- **The 5 cm clearance.** The original's "≥5 cm from a lined masonry chimney" equals 1.97 in; the fetched excerpt of IRC 2021 R1003.18 gives a minimum airspace clearance of 2 in (51 mm) for a masonry chimney inside a building, and R1003.9 gives the termination rule of 3 ft above the roof exit and 2 ft above anything within 10 ft (0.914 m and 0.610 m within 3.048 m). **The original rounds both correctly (51 mm to 5 cm is a 2 % loss; use 51 mm).** The excerpts are from search results, not the full code, and are not Canadian code; the Alberta Safety Codes requirement (based on the National Building Code of Canada) is not fetched and is on the X4 list.
- **Surface temperature of a free-standing stack (script s7).** Ts = 15 + (Tgas − 15) × R_out / (R_in + R_wall + R_out) with R_in = R_out = 0.10 m²K/W (ASSUMED). 11 cm brick plus a 1.5 cm liner: gas 150 °C gives 51 °C outside, 200 °C gives 65 °C, 300 °C gives 92 °C, 400 °C gives 119 °C, a chimney fire at 1,000 °C gives 280 °C (steady state, an upper bound since fires last 10 to 30 minutes and the wall's time constant is 44 minutes). 22 cm brick gives 40, 50, 69, 88 and 201 °C. The thicker wall runs cooler on the outside.
- **What a closed gap does.** A hot wall facing wood across a closed gap passes nearly its whole surface temperature to the wood face if the wood has an insulated wall behind it: wood face 184 °C against wall face 187 °C at 200 °C gas (script s7, model overstates since the stack also cools from its other faces). The conclusion drawn is qualitative: **the gap must be open at the top and bottom so room air carries the heat away, the wood must have a way to lose heat into the room, and nothing combustible, not even insulation, may be in the gap.** The clearance value itself comes from the tested code figure above, not from this model. I first tried to derive a "safe clearance" from this model; its results (wood face over 130 °C at 10 cm in every case) disagree with the tested practice, which means the model is not valid for that purpose, and it was withdrawn.

### 9.8 Dry-out, smoke test and the draft check
- **Dry-out.** Fresh mortar and brick hold water; heating them fast makes steam that cracks the stack. Small fires for 3 to 5 days (original). No calculation.
- **Smoke test.** Damp straw on a small fire: the smoke should rise straight and quick. If it spills into the room, check in this order: (1) room starved (open the combustion-air duct; script s6), (2) flue cold (warm it by burning dry kindling hot for 10 minutes), (3) blockage (soot, nest, snow on the cap), (4) cap lower than the roof (the 3-2-10 rule), (5) house exhausting air.
- **Draft check with the gauge (§5).** Target 12.5 to 25 Pa at the collar with a hot fire; below 10 Pa expect smoke. Over 40 Pa a stove may burn too hot and waste heat; reduce with a barometric damper or choke the air inlet.

### 9.9 Mortar and lime quantities (original Addendum B)
Geometry: mortar fraction of a wall n wythes thick with joints j:
f = 1 − n·l·w·h ÷ [(l + j)(h + j)(n·w + (n−1)j)].

| Brick | Wythes | Mortar fraction | Bricks per m³ | Mortar per 100 bricks |
|---|---|---|---|---|
| 22 × 11 × 6.5 cm | 1 | 0.171 | 527 | 32 L |
| 22 × 11 × 6.5 cm | 2 | 0.207 | 504 | 41 L |
| 20 × 10 × 6 cm | 1 | 0.184 | 680 | 27 L |
| 20 × 10 × 6 cm | 2 | 0.223 | 648 | 34 L |
| 25 × 12 × 7 cm | 1 | 0.159 | 401 | 40 L |
| 25 × 12 × 7 cm | 2 | 0.192 | 385 | 50 L |
(10 mm joints, no waste.)

- **The original's 0.25 to 0.30 m³ per m³** is consistent with 10 mm joints, two wythes and 25 % waste (0.259 m³/m³; the script asserts the range 0.25 to 0.30). **The original's "about 40 L per 100 bricks"** lies between the single-wythe (27 to 32 L) and two-wythe (34 to 41 L) geometry, so it needs a waste allowance but is of the right size. **Joint thickness matters more than anything else:** at 15 mm the two-wythe need is 0.288 m³/m³ (39 % more than 10 mm) and at 20 mm it is 0.357. **Finding (C-A06-43).** State the joint thickness and the waste.
- **Adobe mud mortar, 0.10 to 0.15 m³/m³** (36 × 18 × 10 cm brick, single wythe): 0.115 at 10 mm joints, 0.165 at 15 mm, 0.290 at 30 mm. The original's range holds only for joints of 10 mm or thinner; adobe is commonly laid with thicker joints, and then the original's range is low.
- **Stone cabin (4 × 5 m outside, 2.4 m high, two windows 1.0 × 1.2 m and a door 2.0 × 0.9 m).** Perimeter 18 m; wall volume 17.5 m³ at 0.45 m thick, 23.4 m³ at 0.60 m. At 0.25 to 0.35 m³ per m³: mortar 4.4 to 6.1 m³ and 5.8 to 8.2 m³. **The original's "about 5 m³" is the lower case; plan 4.4 to 8.2 m³ depending on wall thickness.**
- **Lime.** 1 kg quicklime gives 1.5 to 2 L of putty (original). 5 m³ of 1:3 mortar needs 1.5 m³ of putty (0.30 per m³) and so **750 to 1,000 kg of quicklime** (the original's 800 to 1,000 kg is the upper range; 750 is the lower). 7.5 m³ needs 1,125 to 1,500 kg. A 1 m³ of sand has about 35 % voids; the putty fills the voids and so the mortar volume is close to the sand volume: 0.30 to 0.40 m³ of putty per m³ of mortar, depending on sand.
- **Lime plaster.** 3 coats, 25 mm total = 0.025 m³ per m², 40 m² per m³ (reproduces). A 4 × 5 m room, 2.4 m walls, 39 m² of plastered wall inside: 0.97 m³ per coat set, the same outside.

### 9.10 Earth walls: heat and drying
- **Heat.** The original's "R-0.2 to R-0.25 per inch; a 45 cm wall is R-3.5 to R-4.5" reproduces (3.54 and 4.43). In SI this is k = 0.72 to 0.58 W/mK, RSI 0.62 to 0.78. Using k = 0.64 and surface films 0.17: U = 1.15 W/m²K, which is **4.2 times the U of an R-20 (RSI 3.52) insulated wall (0.27)**. The original says as much ("holds heat, does not stop cold"); this gives the factor.
- **Heat storage depth.** Diffusivity α = k/(ρ c) = 4.2 × 10⁻⁷ m²/s (ρ 1,700 kg/m³, c 900 J/kgK, ASSUMED). The daily penetration depth δ = √(α P/π) is 10.7 cm. The inner 12 cm of a thick earth wall with a 10 K daily swing stores 0.51 kWh per m²; 20 m² of interior wall stores 10.2 kWh. **Beyond about 30 cm (three depths) extra thickness stores nothing on the daily cycle and adds only slow seasonal damping.** The original asks for ≥45 cm for cob; thickness beyond 30 cm is for strength and cob building practice, not for daily storage.
- **Drying.** A monolithic 45 cm wall with dry density 1,500 kg/m³ and 15 to 20 % water by dry mass (ASSUMED) holds 101 to 135 kg of water per m² of wall. Dry to 3 % in 40 to 57 days at an evaporation rate of 1.0 kg/m² per day per face, 81 to 115 days at 0.5 kg and 20 to 29 days at 2.0 kg (script s10; rates ASSUMED, not fetched). **A wall finished on 15 August, drying 45 to 63 days, is dry on 29 September to 17 October; the original's "finish walls by mid-August" may leave wet walls in the first frosts.** The original's 6 to 12 weeks (cob) agrees with these figures; the frost risk is the finding (C-A06-44). Central Alberta's first autumn frost is usually early to mid September (recalled, unverified). The remedy is the original's Addendum F: roof first, cover the walls, frost-protect and let the wall dry in the second summer. Do not occupy a wet earth house without a fire.

## 10. Formulas in brief
- Draft: dP = g H (p/R)(1/T_out − 1/T_gas), with p = 101,325 (1 − 2.256 × 10⁻⁵ z)^5.256 and z the elevation in metres.
- Gas temperature: T(x) = T_amb + (T_exit − T_amb) e^(−x/L); L = m cp / (U P).
- Gas mass flow: m = (kW/15,000) × (1 + 5.7 (1 + excess)).
- Pressure in a water gauge: Δp = ρ g Δh; 1 mm of water = 9.81 Pa; 1 in = 249 Pa.
- CO: C_room = f q_flue C_flue / q_vent.
- Brick mortar: f = 1 − n l w h / [(l+j)(h+j)(n w + (n−1) j)].
- Putty from quicklime: 1.5 to 2 L per kg.
- Penetration depth: δ = √(α P / π); P = 86,400 s.

## 11. Inspection and tests
1. **Before lighting:** liner continuous with no gaps (shine a mirror or lamp from the top); plumb to ±1 cm per metre; footing separate; 5 cm gap open at both ends; fire-stops in place; cleanout sealed.
2. **Smoke test:** §9.8.
3. **Draft check:** gauge or tissue, after 10 minutes of hot fire. Record the reading and the weather.
4. **Creosote check:** after the first month remove the cleanout and look up the flue with a mirror. A black glaze or a dark crust is the warning.
5. **Sweeping:** once a year, twice with resinous wood (original). Do not sweep a hot flue.
6. **Pass/fail:** draft ≥ 12.5 Pa with a hot fire; smoke test passed; no leaks at joints; no headaches in the room with the fire running. Fail on any one: do not use the chimney until corrected.
7. **Mortar test:** a ball of mortar dropped from 1 m should not splash; a trowel of mortar stays on the upturned trowel (original). Mix a test batch before the big batch.

## 12. Failure modes
| Failure | Cause | Early sign | Consequence |
|---|---|---|---|
| Creosote build-up | cool flue (§9.3), wet wood, slow fire | black glaze, tar smell | chimney fire |
| Chimney fire | creosote ignited | roaring noise, glowing stack | wood ignition (wall face 280 °C steady upper bound), house fire |
| Back-draft and CO | tight house, cold flue, short chimney, wind | smoke at the door, headache | CO poisoning |
| Cracked liner | thermal shock, fire | smoke smell, soot at wall | CO and fire in the gap |
| Wet stack frost-damaged | water in joints | flaking | collapse in years |
| Fire in the gap | combustible in the gap | smell, warm wall | fire in the wall |
| Mortar shortage | no waste allowance | work stopped | joints dry out, cold joints |
| Wet earth wall frozen | frost before drying | surface flaking, bulging | rebuilding |

## 13. Troubleshooting
| Symptom | Probable cause | Remedy |
|---|---|---|
| Smoke into the room when lit | cold flue, room starved | burn kindling hot 10 minutes; open the air duct; warm the flue with paper at the base |
| Smoke when the wind blows | cap too low | raise cap above ridge or the 3-2-10 rule |
| Draft dies when the damper is closed | fire too small for an exterior flue | burn hotter and shorter, insulate flue, bring it inside |
| Tar drips from the joints | cool flue | hotter fires, dry wood, insulate |
| Chimney roars | chimney fire | shut the air supply, close dampers, leave; do not pour water on a hot flue (original); inspect for cracks before reuse |
| Headache indoors | CO | go outside, open doors, find the leak |
| Mortar crumbles | too dry, too little clay or lime | re-mix; wet the brick |
| Mortar slumps | too wet | add sand, stiffen |

## 14. Maintenance
Sweep annually (twice with resinous wood). Inspect the cap and the top 1 m of brick each spring and after hard frost. Re-point any joint with a gap. Re-bed loose bricks. Check the fire-stops and the air gap for stored goods, nests and insulation. Clean the combustion-air duct. After any chimney fire, do not light the stove again until the flue is inspected. Check a CO alarm if present (battery, age). Record dates in the build book.

## 15. Resource use
- **Brick wall**: bricks per m³ 385 to 680 (§9.9); a 4.5 m stack of 0.40 m outer width with a 0.18 m liner is 0.57 m³ of masonry (about 270 to 380 bricks) plus liner.
- **Mortar** for the stack about 0.12 m³.
- **Fuel** for warm-up: 19.3 kWh of heat for an exterior stack. At the Ch3B stove figure (4 kWh/kg of dry wood × 0.6 delivered) that is 19.3 ÷ 2.4 = 8.0 kg of dry wood per cold start, burned before the chimney works properly. This arithmetic is mine and is not in the script output.
- **Labour:** footing, hearth, stack of 4.5 m: about 4 to 6 person-days for a team of two experienced builders (ASSUMED, from the original's schedule, not verified).
- **Lime** 750 to 1,500 kg for a stone cabin, a year's planning (original).

## 16. Environmental limits
- **Cold:** do not lay mortar below +5 °C unless protected (original Addendum F); clay-sand mortar freezes; lime mortar will not carbonate below about +5 °C.
- **Altitude:** draft falls in proportion to pressure; at 650 m it is 7.5 % less than at sea level.
- **Wind:** a 40 km/h wind has 74 Pa of dynamic pressure and can reverse the draft of a low cap.
- **Rain and snow:** the cap must have a drip edge; snow can block a cap.
- **Frost:** an exterior stack above the roof is exposed to freeze-thaw; use hard brick.
- **Fire season:** a spark arrester cap near forests.

## 17. Risks
Carbon monoxide poisoning; chimney fire; house fire from the gap; burns from a hot stack (65 °C outside at 200 °C gas, 92 °C at 300 °C); falls from the roof while building or sweeping; collapse of a stack in an earthquake or a storm; trench and masonry hazards (original §3.3, Addendum C); lime burns (quicklime and fresh putty are caustic; eye protection, gloves); silica dust from cutting brick; heavy lifting. **Specialist review needed before:** any chimney through a roof or wall of an occupied building, any communal building, any exterior stack above 2 m, any masonry heater, any use of an insulated liner, any change of clearance from the code figures, and any reliance on the carbon monoxide numbers. Not specialist-reviewed.

## 18. Conditions
- **Standard:** §7.1 with brick or stone, tile liner, interior stack, hot fires, gauge and alarm.
- **Resource-constrained:** §7.2 with metal pipe, short exterior run insulated, tissue-strip draft check.
- **Emergency:** §7.3 with a temporary pipe through a panel; fire only when someone is awake.
- **Last resort:** §7.4 with a roof opening and no sleep near a fire.
Stop conditions in all four: a person with headache, nausea, drowsiness or confusion; a roaring chimney; a hot patch on a wall near the chimney; any smoke at the ceiling.

## 19. Cross-references
Original Vol 6 Ch 2 §3 (footing), §5 (brick), §6 (earth), §7 (plaster), §8 (chimneys), Addendum B (quantities), Addendum F (frost protection) and Addendum G (first-winter watch); Vol 6 Ch 1 (plumb, level, timber frames and fire-stops); Vol 6 Ch 3 and A06 Ch3, Ch3B (roofs, stove clearances, humidity, combustion air); Vol 6 Ch 6 and A06 Ch6 (fire safety, house spacing and fire water); Vol 4 Ch 3 (bricks, lime, mortar, kilns); Vol 5 Ch 2 (stoves, masonry heaters, creosote); Vol 1 Ch 3 and A01 (CO, stoves and first aid); A05 (thermometer, balance); A10 (reference cards).

## 20. Sources and verification status
- **Fetched excerpts (search results, 2026-12-04; no page read in full):** International Residential Code 2021 chapter 10 (R1003.9: chimney 2 ft above anything within 10 ft and 3 ft above the roof exit; R1003.18: 2 in clearance); National Chimney Authority page on draft (flue gas below about 120 °C gives insufficient buoyancy and creosote risk); RDOS British Columbia chimney fact sheet (stoves need a minimum draft of 0.05 to 0.10 in w.c.); another vendor page (0.04 to 0.08 in w.c.); an engineering page for the stack-draft form with the 3,460 coefficient; a University of Missouri extension excerpt on masonry flue sizing (reported as "a stove with a 6-inch pipe would need at least an 8-inch flue"), which differs from the original's "match the collar" and **is not resolved**: it is flagged for X4 (primary source, Canadian code).
- **Assumed, not sourced:** wood heating value 15 MJ/kg, stoichiometric air 5.7 kg/kg, cp of flue gas 1,100 J/kgK, stove exit 250 °C, all heat-loss coefficients, brick and earth densities and heat constants, fireplace K and f, CO fractions, the recalled CO exposure figures, earth water content and evaporation rates.
- **Reproduced from the originals (no correction):** 180 cm² collar area; R-3.5 to R-4.5 for a 45 cm earth wall; 40 m² of plaster per m³; 0.025 m³ per m² for 25 mm; 3-2-10 rule in feet and metres; 5 cm clearance equals the 2 in code figure; 0.25 to 0.30 m³/m³ for brick with waste; 0.10 to 0.15 m³/m³ for adobe at 10 mm joints.
- **Verification label:** Draft; Calculation-checked by the author (script); Source-supported at excerpt level only; not independently re-run; no physical test; Not specialist-reviewed.
- **Findings for the correction register (all proposed, originals unchanged):** C-A06-39 Ch3B draft figures at sea-level pressure; C-A06-40 flue-gas cooling, creosote and the exterior flue; C-A06-41 fireplace room-air loss; C-A06-42 CO from small leaks; C-A06-43 mortar quantities and joint thickness; C-A06-44 earth wall U, storage depth and drying against frost; C-A06-45 clearance, closed gap, flue-size conflict (Missouri excerpt).
- **Still to do for Ch2:** stone masonry and dry-stone wall detail, arches and lintels (original §5.4), soil test calibration, rammed earth and cob mixes, root cellar (original §9), plaster mixes (original §7), masonry heater, and the independent re-run.
