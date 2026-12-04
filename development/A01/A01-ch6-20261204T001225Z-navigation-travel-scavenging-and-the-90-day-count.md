# A01 Chapter 6 development increment — Finding the way, going out and coming back, hauling, being seen, and counting the first 90 days: declination and grid north, shadow and watch errors, two-bearing fixes, radius of action, overdue-search arithmetic, sled and water-haul limits, visibility of light, 90-day supply shares

> **NOT SPECIALIST-REVIEWED. NOT SEARCH-AND-RESCUE REVIEWED. NOT PHYSICALLY TESTED.**
> Verification label: **Draft; Calculation-checked by the author only; Source-supported at page level for the two items marked SRC in section 19 (Edmonton magnetic declination; the statement that map margins give grid declination).** Arithmetic is in `review/calc/a01_ch6_nav_90day_checks.py` (output `review/calc/a01_ch6_nav_90day_checks.out.txt`, 104 checks, 0 failures; figures by `review/calc/a01_ch6_make_figures.py`). The solar position routine, the grid-convergence formula, Allard's law, the horizon formula and the Polaris offset are recalled standard results, not re-read this run (marked REC). Friction coefficients, pull limits, walking and search speeds, the light threshold, supply-income fractions and every figure marked ASSUMED are the author's planning values and have not been measured. Nothing here has been walked, dragged, timed or searched in the field.

This supplements, and does not replace, original Vol 1 Chapter 6 (Navigation, Scavenging, Defensive Safety and the First 90 Days), which is retained unchanged. Section numbers written "O§" refer to that chapter. Where this increment and a person trained in navigation, search and rescue, public health or surveying disagree, follow them.

Companion chapters: threat assessment and the 72-hour plan (A01 Ch1 increment, file `A01-ch1-20261203T223000Z`: daylight table, days of supply, watch rota, stay-or-go), shelter and refuge heat (A01 Ch2 and the cold-refuge supplement), firewood and fuel (A01 Ch3), first aid and trauma (A01 Ch4), food procurement (A01 Ch5), water and sanitation (A01 water increments), ice travel (B01 Ch1), surveying and the sun's declination table (A07 Ch1E), radio and timekeeping (C04 Ch2).

---

## 1. Purpose

The original chapter tells a group how to move without GPS, how to search an empty building, how to behave toward strangers and animals, and how to organise 90 days. It is sound on judgement and short on numbers. This increment supplies the numbers that decide whether a trip ends at home: (a) what a declination error does and what the compass card should say for Edmonton (9.1); (b) the fact that a map margin gives *grid* declination, which differs from true declination by about 2° in central Alberta (9.2); (c) how heading and pace errors grow with distance and how to *aim off* (9.3); (d) how accurate the shadow stick, the watch and the sunrise rules really are, and when (9.4); (e) Polaris (9.5); (f) a fix from two bearings and what it is worth (9.6); (g) range from angular size (9.7); (h) the radius a party can reach in the daylight there is, and the latest turn-back time (9.8); (i) the overdue plan in numbers: why the planned route comes first and when the turn-back time must be set so that a search can still happen in daylight (9.9); (j) sled, pack and water-haul limits (9.10); (k) how far a light or a smoke column can be seen (9.11); (l) bleach arithmetic for droppings and an ice cross-check (9.12); (m) the 90-day count, the share of food that must come from outside, and a ranking reading of the 30-day trigger (9.13); (n) the survey grid (9.14); and (o) a recheck of the daylight table in the earlier Ch1 increment, which is 14 to 16 minutes short in autumn (9.15). It also provides four operating conditions, paper forms, drills and a list of what needs specialist review.

## 2. Principles

1. **Two methods, always.** One bearing, one landmark, one count can each be wrong; two that agree are usually right (O§2.10). The errors in section 9 say how wrong each can be.
2. **Daylight is the budget, not the map.** In December a 7.5-hour day, minus a one-hour margin and a working time at the site, decides how far anyone can go (9.8). Most winter trips fail on time, not navigation (O§2.11).
3. **The error is proportional to the distance.** A heading error of 3° is 52 m at 1 km and 523 m at 10 km (9.3). Short legs between landmarks keep errors small.
4. **Aim off, then follow a handrail.** If the target is on a long line (road, fence, creek, power line), aim deliberately to one side so you know which way to turn when you hit the line (9.3).
5. **A loop that closes proves little.** Declination and pace-scale errors rotate or stretch the whole loop and still close it (9.3, 10.3). Test them against something known.
6. **The overdue plan has to fit the daylight.** A search that begins at dusk is a second emergency. Set the turn-back time early enough that the search can start in light (9.9).
7. **Count in days, rank by the smallest.** The 30-day rule in the original is already tripped by almost every household on day 0; use it as a ranking (9.13).
8. **Do not be seen further than you must.** A bare lamp can be seen farther than the horizon; a blanket over the window cuts the range ten-fold (9.11). Weigh warmth against being found.
9. **Avoid, de-escalate, withdraw.** The numbers here support planning and escape, never confrontation (O§4). No weapon information appears in this chapter.
10. **Numbers are planning aids.** Replace each assumed value with your own measurement after two weeks.

## 3. Prerequisites

Read O§1 and O§2 (navigation), O§3.1 to 3.4 (scavenging hazards), O§5 (overdue plan) and O§6 (90 days). Be able to read a paper map with scale and contour lines; use a baseplate compass to take and follow a bearing (O§2.3); add, subtract, multiply, divide and use a calculator or paper tables; keep a written log. Know the A01 Ch1 daylight table (but use the corrected values in 9.15), the A01 Ch1 watch rota, and the A01 water and fuel chapters, because the haul and supply arithmetic here depends on them. A scientific calculator, or the sine table in A07 (`A07_trig_table_1deg.csv` in the review folder; printed in A07 Ch1), is needed for 9.1, 9.3 and 9.6.

## 4. Materials, tools and how to make them

### 4.1 Standard conditions
Paper topographic maps at 1:50,000 (and a county or provincial road map), baseplate compass with declination adjustment, notebook and pencils, ruler, whistle, analogue watch, bead counter, spring (luggage) scale, sled or toboggan with harness, headlamp, gloves and boots, a first-aid pouch (A01 Ch4), trip-note cards, spare batteries or a hand-crank light, marker or chalk for building marks.

### 4.2 Resource-constrained
| Need | Substitute | How to make it and how to check it |
|---|---|---|
| Topographic map | Road map; a map you draw (O§2.8); the municipal map on a hall or school wall; a grid you draw from counted intersections | Draw north on the page first, then a scale bar 1 cm = 500 m; check three known distances before relying on it |
| Baseplate compass | Any compass; a magnetised needle on a floating cork or leaf in water (A07 Ch1E and Vol 1 original) | Stroke a steel needle one way against a magnet or lodestone 50 times; float it on a cork in still water indoors, away from iron; compare with a real compass or with the shadow method before trusting it; it will not be better than ±5° |
| Declination card | Pencil the card on a strip of paper and tape it to the compass | Section 9.1; recompute from your current D |
| Bead counter ("ranger beads") | A cord with 9 beads (or knots) below a marker and 4 above | Each lower bead = 100 m (about 65 double-paces, section 9.3); when nine have moved, move one upper bead (1 km). Calibrate on a measured 100 m (see 10.1) |
| Ruler and protractor | Compass baseplate edge; a stick marked by a ruler; a cardboard protractor drawn from a 360° table | Check 10 cm against a known length |
| Watch | A sun dial from a stick (9.4); count heartbeat or rhythm in an emergency | Check against the sun at noon (9.4) |
| Spring scale | A kitchen or luggage scale; a bathroom scale and a loop of cord | Hang a known mass (a full 10 L water jug = 10 kg) and read it; replace if off by more than 5 % |
| Sled | Plastic toboggan, a door, a plastic pool lid, a tarp folded and bound with rope; a garden cart for dry gravel | Pull-test (section 10.4) |
| Map case | A zip-lock or plastic bag, taped | Keep two copies of the hand-drawn map (O§2.8) |
| Headlamp | A candle lantern (a tin can with a hole, and a candle), a flashlight in a mitten | Keep light off in the open (9.11) |

### 4.3 Emergency tools (made on the spot)
- **Gnomon (shadow stick):** a straight stick 1 m long set vertical (check with a plumb line: a string and a weight) in level ground. Mark the tip of the shadow with a pebble. Use the *equal-length circle* (A07 Ch1E E.4) if you can wait; see 9.4.
- **Plumb line and level:** a string and a stone; a tray of water for a level.
- **Handrail marker:** a strip of bright cloth or a bent branch at each junction.
- **Rope team line:** 20 m of rope, knotted or looped every 3 m, for travelling in a whiteout in pairs or threes.
- **Signal mirror or bright metal:** a polished can lid.
- **Fire kit and shelter sheet:** carried, not improvised, on every trip (O§2.5 step 8).

### 4.4 Last-resort conditions
No map, no compass, no watch: travel only along a handrail (a road, rail line, fence, creek or power line) in daylight, at no more than a few kilometres from shelter, with someone knowing your direction; use sun, Polaris and sunrise direction (9.4, 9.5) to keep a heading; mark the route behind you at every junction. Do not set out on a night trip. If you must leave a place (O§6.10), move in short stages, scouts first, with the cache rule (O§3.10).

## 5. Substitutions that must not be made

- **A compass setting taken straight from the map with declination ignored or applied the wrong way** (O§2.3; 9.1). The second is the worse mistake (twice the error).
- **A shadow-stick east-west line used for a bearing without checking the time of day** (9.4): errors of up to 41° occur in December away from noon.
- **The watch method as the only direction check** (9.4): errors of up to 30°.
- **A route that depends on an unbuilt road allowance** (O§2.2): treat allowances as probable, not certain.
- **Ice treated as the same strength whatever its colour** (O§2.7; B01 Ch1).
- **A solo trip, because the destination is close** (O§1 rule 1).
- **A turn-back time chosen when tired** (O§1 rule 3): set and write it before leaving.
- **Bleach of unknown strength used at "1 part to 9 parts water"** for droppings: the strength decides the dose (9.12).
- **Entering a building with a gas smell, a sagging roof, a grain bin or a flooded cellar** (O§3.4).

## 6. Steps

### 6.1 Setting the compass for the day (standard)
1. Find the local declination D (east) for the year from a source dated to the year (9.1). For Edmonton: +13°31′ (13.52°). Write "D = __ E" on tape on the compass.
2. Decide which direction you are working in: map-to-compass (planning) subtracts east D; compass-to-map (plotting) adds it. Say it aloud: *subtract going out, add coming in.*
3. If the map's bearings come from UTM grid lines rather than a meridian, use the *grid* declination from the margin diagram instead (9.2).
4. Test the compass away from steel, a vehicle or electronics (hold it 1 to 2 m from them). Turn your body: the needle must settle in under 5 seconds and agree with the second compass or the sun.

### 6.2 Planning a leg and a trip (standard)
1. List the legs, each 30 to 60 minutes long, ending at a landmark you can recognise (a road crossing, a building, a creek).
2. For each leg write the true bearing from the map, the compass setting (subtract D), the distance in km and in beads (100 m = 1 bead), and the expected time at your speed.
3. Add time for work at the site and a one-hour margin before dark (9.8).
4. Write the **turn-back time** using the formula in 9.8: sunset − 1 h − outbound distance ÷ speed. Compare it with the latest turn-back time that leaves the overdue plan in daylight (9.9). Use the earlier of the two.
5. Choose a handrail and an aim-off for any leg that ends on a point (9.3).
6. Fill the trip note (O§5.7; form 17.1 below) and leave it. Brief the person at base.

### 6.3 Following a leg (standard)
1. Take the bearing, sight a fixed object on the line, walk to it, repeat. Count beads. Write the time at each landmark.
2. If the landmark has not appeared at the expected bead count plus 10 %, stop. Re-read the map. Check the compass against a second method (9.4). Do not press on.
3. At the landmark, take a back bearing on the last landmark and write it; this makes a return route.
4. At the turn-back time, turn back whatever the distance left.

### 6.4 When the target is a point on a line (aim-off, standard)
If the destination is on a long line (a road, fence, creek or power line) and you may be off by σ metres sideways (σ = distance × tan of your 1-sigma heading error; 3° gives 5.2 % of the distance), aim off by about 2σ so the target lies on a known side, then turn and follow the line (9.3).

### 6.5 Fixing your position from two landmarks (standard)
1. Choose two landmarks that are on the map, roughly 90° apart as seen from you (60° to 120°); never closer than 30° (9.6).
2. Take a compass bearing to each (magnetic). Convert each to true: add east D (compass to map).
3. Draw each as a line from its landmark, extended back toward you (use the reverse bearing, +180°). Your position is where the lines cross.
4. If you have a third landmark, take a bearing to it. The triangle formed is your honest error; accept the centre.

### 6.6 Finding south or east-west without a compass (resource-constrained; always cross-check)
1. **Noon shadow:** set a vertical stick. Mark the tip of its shadow every 10 minutes starting 20 minutes before the solar-noon time in section 9.4; the shortest shadow points true north (the sun is due south). Draw the line.
2. **Shadow pair:** two marks 15 to 20 minutes apart *centred on solar noon* give a west-east line within a few degrees (9.4). Away from noon use the **equal-length circle** (A07 Ch1E E.4) instead.
3. **Watch:** use only to find roughly south (±30°, 9.4). Subtract one hour on summer time first.
4. **Sunrise and sunset:** sun rises about 132° (south-east) on 21 December, 90° at the equinoxes, 48° (north-east) on 21 June (9.4).
5. **Polaris:** north within 0.7° (9.5).

### 6.7 Overdue person (emergency)
1. Start the clock at the **turn-back time on the note**, not when worry begins (O§5.6e).
2. +0:30 and +1:00: the actions in O§5.6. Use the planned route and handrails first; do not search an area (9.9).
3. Never send a lone searcher. Spacing 20 to 30 m in forest, 50 m in the open (O§5.6).
4. Daylight left is the limit: if the search cannot start with 1.5 hours of light plus a 1-hour margin, wait at a signal fire and resume at first light (9.9).

### 6.8 Hauling (water, wood, salvage; standard and resource-constrained)
1. Weigh the load; keep to the pack and sled limits in 9.10 (20 to 25 % of body weight in a pack; a sled limited by the resistance of the snow and the slope).
2. Fill the sled for the *flat* part and a lighter load for the climbs; do not fill the sled to the hill limit if the road is flat.
3. Water: use 30 L per trip; count trips = ⌈(people × litres per person per day) ÷ 30⌉ (9.10).
4. Log the actual pull and times for two weeks and replace the assumed values (form 17.4).

### 6.9 Searching a building (scavenging; standard)
Follow O§3.3's eight steps (observe 10 to 15 minutes, announce, walk round, check entry, smell, enter in pairs with the exit propped, search in order, leave it better). Add two numbers: (a) air out 15 minutes before any flame (O§3.4); (b) for droppings, wet with bleach at the strength that gives 5,000 mg/L free chlorine (9.12), wait 5 minutes, wipe with a disposable cloth, bag, wash hands.

### 6.10 The weekly count (every Monday)
1. Fill form 17.3: for water, food, fuel and medicine write stock, daily use, days left.
2. Rank the four. The smallest number of days is the week's priority (9.13).
3. Compute the share of the 90 days' food that must still come from outside (9.13) and the hauling and wood hours that implies (9.10).
4. Record decisions in the log. Check the phase gate (O§6.11) at days 14, 30, 60, 90.

### 6.11 Resource-constrained, emergency and last-resort conditions in summary
| Task | Standard | Resource-constrained | Emergency | Last resort |
|---|---|---|---|---|
| Direction | Compass with D corrected; map | Needle on cork; shadow pair at noon; sunrise rule | Handrail only; whistle; stay put in whiteout | Sun and Polaris; no travel at night |
| Distance | Beads at your calibrated pace | Count paces on a calibrated 100 m; landmarks | Landmarks only | Do not estimate across open ground; return |
| Fix | Two bearings, third check | Bearings with a cork needle (±5°); hand-drawn map | Handrail and intersection count | Retrace |
| Trip | Note, turn-back time, pair or three | Same with a verbal note to a named person | Short out-and-back along a handrail | Do not go |
| Overdue | Plan in O§5.6; route first | Plan by signal and shout if no radio | Wait at fire, search at first light | Only the immediate area |
| Hauling | Sled with harness, pulled in pairs | Door, tarp or pack | Carry in relays; cache with record | Abandon bulk; keep water and fire |
| Light | Shuttered windows; lamp low | Candle in a tin; curtain | No light | Dark and cold: shelter stays dark; use stove glow shielded |

## 7. Drawings

| Figure | Content | File |
|---|---|---|
| A01-F18 | Sideways error vs distance for declination ignored, declination applied the wrong way, and reading error; conversion card for Edmonton | `development/illustrations/A01/A01-F18-declination-sideways-error-and-conversion-card.svg` |
| A01-F19 | Largest out-and-back radius vs speed for 21 Dec, 15 Feb, 1 Oct | `A01-F19-radius-of-action-vs-speed-and-daylight.svg` |
| A01-F20 | Shadow-stick west-east error and watch-method error vs time of day and date | `A01-F20-shadow-stick-and-watch-method-errors.svg` |
| A01-F21 | Position error of a two-bearing fix vs crossing angle | `A01-F21-two-bearing-fix-error-vs-crossing-angle.svg` |
| A01-F22 | Area that could hold a missing walker vs area one team can sweep | `A01-F22-search-area-vs-sweep-rate.svg` |
| A01-F23 | Days of food in hand vs day for income fractions 0, 0.5, 0.8, 1.0 | `A01-F23-days-of-food-left-vs-income-fraction.svg` |
| A01-F24 | Sled load vs resistance coefficient for one puller | `A01-F24-sled-load-vs-resistance.svg` |
| A01-F25 | Distance at which candles, lamps and lanterns can be seen; horizon and smoke visibility | `A01-F25-visibility-of-light-and-smoke.svg` |
| A01-F26 | The first 90 days on one page: phases, gates, share of food from outside | `A01-F26-first-90-days-phases-gates-and-supply-share.svg` |

All are monochrome, generated from the calculation script, with units on the axes. They have been rendered and viewed; none has been print-proofed. Still needed (not drawn this run): an illustrated key to building marks, a hand-drawn map symbol sheet, a compass anatomy drawing with the orienting arrow and index line, a sled harness drawing.

## 8. Measurements

| Quantity | How to measure | Typical value or limit |
|---|---|---|
| Declination D | Official source dated this year; or sight a known true north-south line (10.2) | Edmonton +13°31′ E (WMM2025, read 2026-12-04) |
| Pace length | Walk a measured 100 m three times, count double-paces (right foot), average | 60 to 70 per 100 m (O§2.4); 65 gives 1.54 m per double-pace and 650 per km |
| Walking speed | Time 1 km of the real surface and load | 4 to 5 (road), 2.5 to 3 (packed snow), 1 to 2 km/h (knee-deep snow) (O§2.4) |
| Heading error | Walk a closed loop (10.3); or compare two compasses | σ about 3° for a hand-held compass is an assumed value |
| Pull force | Spring scale in the rope, steady speed | N = kg × 9.81 |
| Friction coefficient μ | μ = pull force ÷ (sled and load weight) on level ground | 0.05 to 0.15 packed snow (ASSUMED) |
| Distance to an object | Angle subtended and known size (9.7) | Calibrate thumb and fist against a ruler |
| Days of supply | Stock ÷ daily use, weekly | Smallest of four = priority |
| Search sweep | Searchers × spacing × speed | 0.075 to 0.6 km²/h (9.9, ASSUMED speeds) |

## 9. Formulas, worked examples and tables

All values below are produced by `review/calc/a01_ch6_nav_90day_checks.py` (test number T in brackets). Inputs are marked SRC, ORIG, REC or ASSUMED as in section 19.

### 9.1 Declination, the card and what it costs (T1; Figure F18)
Magnetic bearing = true bearing − D (D east). True bearing = magnetic bearing + D. The sideways error after distance d with a heading error ε is d × sin ε.

**Sideways error (km).**

| Distance | D ignored (14°) | Applied the wrong way (28°) | D ignored (13.52°) | Wrong way (27.04°) |
|---|---|---|---|---|
| 1 km | 0.24 | 0.47 | 0.23 | 0.45 |
| 2 km | 0.48 | 0.94 | 0.47 | 0.91 |
| 5 km | 1.21 | 2.35 | 1.17 | 2.27 |
| 10 km | 2.42 | 4.69 | 2.34 | 4.55 |
| 20 km | 4.84 | 9.39 | 4.67 | 9.09 |

The original's statement (O§2.3) that ignoring 14° puts you "about 1.2 km sideways per 5 km (14° ≈ 25 % of distance)" is confirmed: sin 14° = 0.2419, 5 km gives 1.21 km; tan 14° = 0.2493, which is the 25 %.

**Conversion card, map to compass, for D = 13°31′ (13.52°), with the original's D = 14° beside it.**

| Direction | True (map) | Set on compass, D = 13.52° | Set, D = 14° (original) | Set, D = 13° | Set, D = 15° |
|---|---|---|---|---|---|
| North | 0° | 346.5° | 346° | 347° | 345° |
| East | 90° | 76.5° | 76° | 77° | 75° |
| South | 180° | 166.5° | 166° | 167° | 165° |
| West | 270° | 256.5° | 256° | 257° | 255° |
| Northwest | 315° | 301.5° | 301° | 302° | 300° |

*Worked example (the original's sign check).* You set 270° on the compass and walk. With D = 13.52° you are heading 270 + 13.52 = 283.5° true: 13.5° north of west. After 5 km you are 1.17 km north of the line you intended; with the wrong sign applied you would be 2.27 km off in the other direction.

**What changes in the original's text.** Nothing is wrong in the original's arithmetic (it was already corrected in its pass 3). The card at D = 14° is within 0.5° of the Edmonton value; a different place or year needs a different card. Declination changes slowly (a few arc-minutes a year) and varies across Alberta; use a value dated to the current year (section 19 S2) rather than a margin diagram from an old map.

### 9.2 Grid declination on a map margin (T2)
The Natural Resources Canada declination page (S2) states that the diagram on a Canadian topographic map gives the angle between magnetic north and **grid north** (grid declination, G), not true north, and that true declination D = G ± the convergence angle between grid north and true north. The first-order convergence on a Transverse Mercator grid is γ = (λ − λ₀) · sin φ, with λ₀ the central meridian of the grid zone (positive east of it; REC). In UTM zone 12 (λ₀ = 111° W) Edmonton at 113.5° W has γ = −2.5° × sin 53.53° = **−2.01°**: grid north lies 2.0° west of true north there. Then G = D − γ = 13.52 + 2.01 = **15.53°**.

**Table 2. Convergence γ and grid declination G if D = 13.52° (D is Edmonton's value; for other sites D differs; coordinates rounded and REC).**

| Site | Lat N | Lon W | Zone λ₀ | γ (°) | G = D − γ (°) |
|---|---|---|---|---|---|
| Grande Prairie | 55.17 | 118.80 | 117 | −1.48 | 15.0 |
| Edmonton | 53.53 | 113.50 | 111 | −2.01 | 15.5 |
| Lloydminster | 53.28 | 110.00 | 111 | +0.80 | 12.7 |
| Red Deer | 52.27 | 113.81 | 111 | −2.22 | 15.7 |
| Calgary | 51.05 | 114.07 | 117 | +2.28 | 11.2 |
| Medicine Hat | 50.04 | 110.68 | 111 | +0.25 | 13.3 |

**Rule.** If you take bearings from the printed UTM grid lines of the map, use the grid declination G from the margin; if you use a meridian (a map edge of constant longitude, a true north–south road or the Polaris direction), use the true declination D. Magnetic bearing = grid bearing + γ − D. Mixing the two puts a constant error of γ (up to ±2.3° in Alberta) into every leg: 2° is 175 m over 5 km.

Status: the statement about margin diagrams is read from S2; γ is the first-order formula (REC), not checked against a survey source. Zone numbers for the six sites are recalled (zone 12 spans 114° W to 108° W).

### 9.3 Heading error, pace error and aim-off (T3)
Sideways error = distance × sin(heading error). **Table 3.**

| Heading error | at 1 km | 2 km | 5 km | 10 km |
|---|---|---|---|---|
| 1° | 17 m | 35 m | 87 m | 175 m |
| 2° | 35 m | 70 m | 174 m | 349 m |
| 3° | 52 m | 105 m | 262 m | 523 m |
| 5° | 87 m | 174 m | 436 m | 872 m |

Orienteering-type compasses read to about 2° (S2). A sighted walk with no landmark checks can drift by several degrees; 3° is the planning value (ASSUMED).

**Pace count.** At 65 double-paces per 100 m the double-pace is 1.54 m and a kilometre is 650 double-paces; 60 to 70 per 100 m gives 1.43 to 1.67 m (the original's range). A calibration error e puts you e × distance out along the track: 10 % over 3 km is 300 m; 20 % over 5 km is 1,000 m. Calibrate on a measured 100 m *on the surface you will use*; snow and a load shorten the pace (more paces per 100 m; the multiplier is ASSUMED, measure it).

**Aim-off.** If your 1-sigma sideways error at the target is σ = d × tan ε, aim off by about 2σ. For a point on a long line 3 km away with ε = 3°, σ = 157 m and the aim-off is 314 m. When you meet the line you know which way to turn. Aim-off of 100 m at 1 km, 314 m at 3 km, 524 m at 5 km.

**Table 3b. Expected closing error of the compass-day drill (simulation, assumed random errors per leg).**

| Loop | σ heading 3°, σ pace 3 % | σ heading 1.5°, σ pace 2 % |
|---|---|---|
| Square 4 × 500 m (2 km) | 60 m RMS | 33 m |
| Triangle 3 × 667 m (2 km) | 70 m | 38 m |

A loop closes exactly with a pure pace-scale error (every leg 10 % long) or with a pure declination error (every bearing 14° off): both simply scale or rotate the loop. **A closed loop therefore does not check declination or pace calibration.** The drill in section 10.3 tests both separately.

### 9.4 Sun, shadow, watch and the sunrise rules (T4, T5, T6; Figure F20)
The solar position routine used here is the standard NOAA/Spencer series (REC); it reproduces the declination at the solstices to 0.02° and the equation of time on 3 November (+16.4 min) and 11 February (−14.2 min) to 0.1 min (T0).

**Solar noon (Table 4)** at 113.5° W, in Mountain Standard Time (standard meridian 105° W, so noon is 34 minutes after 12:00 before the equation of time is applied), and as the clock reads on summer time (Mountain Daylight Time, 8 March to 1 November 2026, REC):

| Date | Solar noon, MST | Clock (MDT where in force) |
|---|---|---|
| 1 Jan | 12:37 | 12:37 |
| 1 Feb | 12:47 | 12:47 |
| 1 Mar | 12:47 | 12:47 |
| 1 Apr | 12:38 | 13:38 |
| 1 May | 12:31 | 13:31 |
| 1 Jun | 12:31 | 13:31 |
| 21 Jun | 12:35 | 13:35 |
| 1 Jul | 12:37 | 13:37 |
| 1 Aug | 12:41 | 13:41 |
| 1 Sep | 12:34 | 13:34 |
| 1 Oct | 12:24 | 13:24 |
| 1 Nov | 12:18 | 12:18 (MST) |
| 1 Dec | 12:23 | 12:23 |
| 21 Dec | 12:32 | 12:32 |

Noon shifts 4 minutes per degree of longitude: on 21 December, 12:18 at Lloydminster (110° W), 12:32 at Edmonton, 12:53 at Grande Prairie (118.8° W). The original's windows (12:20 to 12:50 winter MST, 13:20 to 13:50 summer MDT) hold at Edmonton within 3 minutes (12:17 in early November), and for other longitudes the window must be shifted by 4 minutes per degree.

**Sunrise direction (no refraction).** cos(azimuth) = sin δ / cos φ at φ = 53.5° N: 21 December 131.9° (south-east), 20 March 90.8°, 21 June 48.0° (north-east), 23 September 89.6°. Noon sun altitude: 13.1° on 21 December, 59.9° on 21 June. The original's statements are confirmed. Sunrise and sunset times on 21 December from this routine: 08:48 and 16:16 MST; an almanac was not read (recalled almanac values: about 08:48 and 16:20).

**Shadow-stick error (Table 5).** The original says the line from the first to the second shadow-tip mark runs "roughly west to east" and the method is "good on any sunny day". The sun's shadow tip does not move on a straight line; at 53.5° N the line through two marks 20 minutes apart is west-east only near noon or at an equinox. Error of the line in degrees, + clockwise (T5):

| Start of the 20-minute pair | −3 h | −2 h | −1 h | −10 min (centred on noon) | 0 | +1 h | +2 h |
|---|---|---|---|---|---|---|---|
| 20 March (equinox) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 21 June | −19.0 | −12.5 | −5.7 | 0 | +1.1 | +8.0 | +14.7 |
| 21 December | +41.0 | +35.1 | +20.3 | +0.1 | −4.4 | −26.5 | −37.8 |
| about −15° declination (early Nov, mid Feb) | +22.6 | +17.1 | +8.6 | 0 | −1.8 | −11.7 | −19.2 |

*Hand check (21 December, start −2 h, solar time 10:00 and 10:20).* Sun altitude 8.79° and 10.07°; shadow lengths 6.47 and 5.63 stick heights; sun azimuths 152.3° and 156.8°, so shadow bearings 332.3° and 336.8°; tips at (−3.00, +5.73) and (−2.22, +5.18) (east, north, in stick heights). The line from the first to the second tip runs (+0.78, −0.55): bearing 180° − arctan(0.78 / 0.55) = 125.1°, which is **35.1° away from the 90° west-east line**, as the table says. The shadow tip is travelling toward the stick as noon approaches, so a morning pair slopes badly.

**Rule.** Use the shadow pair only if its centre is within ten minutes of the solar-noon time in Table 4; then the line is within about 4° (21 Dec) to 1° (21 Jun). Otherwise use the equal-length circle method (A07 Ch1E E.4), which is exact at any time of day.

**Watch method (Table 6).** The original's "point the hour hand at the sun; halfway between it and 12 is south" is a rough check. Error of the south estimate in degrees, standard time, hour hand pointed at the sun (T6):

| Clock (MST) | 10:00 | 12:00 | 14:00 | 16:00 |
|---|---|---|---|---|
| 21 December | −4.6 | −7.5 | −9.5 | −13.6 |
| 20 March | −16.5 | −13.0 | −6.4 | −4.7 |
| 21 June | −29.6 | −16.0 | +6.3 | +12.5 |
| 23 September | −12.9 | −8.2 | −1.6 | −0.7 |

Over a year at 10:00, 12:00 and 14:00 the error ranges from −29° to +7°, because the clock is 34 to 48 minutes off solar time (8.5° to 12° of sun motion) and the sun's azimuth rate is not uniform at this latitude. The original's rating ("rough check only") is right; this table says how rough: **trust it to ±30° and never alone.** On summer time subtract an hour from the clock first.

### 9.5 Polaris (T7)
Polaris' altitude equals the latitude to within its offset from the celestial pole, about 0.7° (REC, not re-read; decreasing slowly). At Edmonton (53.5° N) Polaris is at about 53.5° altitude, 52.8° to 54.2° allowing for the offset. The original says "about 52 to 53°"; that fits Red Deer (52.3° N) and not Edmonton or Grande Prairie (55.2° N) so state "equal to your latitude". Bearing: within ±0.7° of true north, 61 m sideways per 5 km. Latitude from the altitude is good to about ±78 km (0.7° × 111.19 km/°).

### 9.6 Fix from two bearings (T8; Figure F21)
For bearings taken with 1-sigma error σ to two landmarks at distances d₁ and d₂ and crossing angle γ at your position: error ≈ σ × √(d₁² + d₂²) / sin γ (σ in radians; REC). With σ = 3° and both landmarks 2 km away:

| Crossing angle | 30° | 45° | 60° | 90° | 120° | 150° |
|---|---|---|---|---|---|---|
| Error (formula) | 296 m | 209 m | 171 m | 148 m | 171 m | 296 m |
| Error (200,000-trial simulation) | 324 m | 217 m | 174 m | 149 m | 172 m | 305 m |

The formula and the simulation agree within 6 % for 60° to 120°; below 30° the geometry is nonlinear (at 20° the simulation gives 564 m against 433 m). Rules: choose landmarks 60° to 120° apart; never below 30°; the error scales with distance, so near landmarks are better; take a third bearing and read the triangle as your honest error.

*Worked example.* Church spire 2 km on true bearing 40°, grain bin 2 km on true bearing 130°: crossing angle 90°, error 148 m (1σ). With the compass reading you would first subtract D = 13.5° from each true bearing for the setting (6.1), and add it to each reading when plotting.

### 9.7 Distance from angular size (T9)
Angle subtended by an object of width w at arm length L (hand held out): θ = 2 arctan(w / 2L). Distance D = size / (2 tan(θ/2)). With an assumed arm length of 0.65 m (measure yours):

| Hand | Width | Angle |
|---|---|---|
| Thumb | 2 cm | 1.8° |
| Three fingers | 6 cm | 5.3° |
| Fist | 9 cm | 7.9° |
| Spread hand | 18 cm | 15.8° |

A 1.7 m person subtends 1° at 97 m. A 8 m grain bin that fills 3° (about two thumbs) is 153 m away. A 1.7 m person at 15 m subtends 6.5°, about one fist; at 20 m, 4.9°. This gives a way to judge the "10 to 20 m" first-contact distance of O§4.3. A 10 % error in the angle is a 10 % error in the distance.

### 9.8 Radius of action and the turn-back time (T10; Figure F19)
**Radius of action** R = v × (daylight − margin − work time) / 2, with margin 1 h (O§2.4: "be sheltered one hour before dark") and work time W at the destination (1.5 h assumed). Daylight at 53.5° N from the series declination: 21 Dec 7.47 h, 15 Feb 9.79 h, 1 Oct 11.67 h, 21 Jun 17.04 h.

| Date (daylight) | 1.5 km/h | 2.5 | 3.0 | 4.5 | 3.33 (Naismith 5 km/h at 1.5×) |
|---|---|---|---|---|---|
| 21 Dec (7.5 h) | 3.7 km | 6.2 | 7.5 | 11.2 | 8.3 |
| 15 Feb (9.8 h) | 5.5 | 9.1 | 10.9 | 16.4 | 12.1 |
| 1 Oct (11.7 h) | 6.9 | 11.5 | 13.8 | 20.6 | 15.3 |
| 21 Jun (17.0 h) | 10.9 | 18.2 | 21.8 | 32.7 | 24.2 |

The original's "out-and-back about 6 to 8 km total; a 3 km radius is plenty in a short day" corresponds to v = 1.2 to 1.6 km/h (R = 3.0 to 4.0 km on 21 December). That is the "knee-deep snow, breaking trail, 1 to 2 km/h" row of its table, so the original is consistent but the rule is not general; at 3 km/h on 21 December the radius is 7.5 km.

*Check of the original's worked example (O§2.11).* 9.6 km at 3 km/h is 3.2 h; +50 % is 4.8 h one way (confirmed); out and back is 9.6 h, which exceeds 21 December daylight (7.5 h) by 2.1 h and fits 21 June (17.0 h) with 6.4 h to spare after a 1-hour margin. The conclusion "do not do this as a day trip in winter" is confirmed.

**Latest turn-back clock time** = sunset − margin − d_out / v. With sunset 16:16 on 21 December (calculated): 3 km out at 3 km/h, turn back by 14:16; 6 km out at 3 km/h, 13:16; 6 km out at 1.5 km/h, 11:16; 4 km at 2.5 km/h, 13:40. The original's "turn back at the agreed time, however close" is the right rule; this gives the agreed time.

### 9.9 The overdue plan in numbers (T11; Figure F22)
**Area vs sweep.** A walker leaving the planned route could be anywhere in a disc of radius v × t: at 2 km/h 1 hour overdue, 13 km²; 2 hours, 50 km²; at 3 km/h 3 hours, 254 km². A search team of n people at spacing s and search speed v_s sweeps n × s × v_s per hour (strip width taken as n × s; ASSUMED speeds 1 km/h in forest and 2 km/h in open ground; spacing 25 and 50 m per the original, O§5.6):

| Team | Sweep rate | Time to cover 28 km² |
|---|---|---|
| 3 people, 25 m, forest | 0.075 km²/h | 373 h |
| 3 people, 50 m, open | 0.30 | 93 h |
| 6 people, 25 m, forest | 0.15 | 187 h |
| 6 people, 50 m, open | 0.60 | 47 h |

A 10 km planned route plus both sides (a corridor about 100 m wide, 1 km²) takes one team about 5 hours at 2 km/h. This is why the original orders the search: **planned route first, then handrails** (fence, road, power line, creek), then side routes and the backup destination; an area search is a last resort that needs many people.

**Daylight fit.** The original's schedule starts the daylight search at +2 hours. For that search to have 1.5 hours of light and end one hour before dark, the turn-back time on the note must be no later than sunset − 4.5 h: 11:46 on 21 December (sunset 16:16), 13:12 on 15 February, 13:44 on 1 October (all in standard time, MST). A party that plans a 14:00 turn-back in December has already planned an overdue search that must start in the dark; it should either leave earlier, shorten the trip, or add a *fixed* check-in at base (a person who will come looking at a stated time with the full route in hand). Record the rule on the trip-note (form 17.1: "latest permitted turn-back = ____").

### 9.10 Hauling: packs, sleds and water (T12, T13; Figures F24, F26)
**Pack.** 20 to 25 % of body weight (O§3.10) is 15 to 18.75 kg for a 75 kg person. At the original's energy rule (A01 Ch1 Rule B: kcal = (body + load) × 0.7 × snow multiplier × km; REC and assumed there), 75 kg + 18.75 kg over 5 km costs 328 kcal on a clear road and 591 kcal in snow at a multiplier of 1.8 (709 kcal at 37.5 kg).

**Sled.** The horizontal force to pull a sled of mass m at steady speed on a slope of rise-over-run g_r is F = m g (μ + g_r), with μ the friction coefficient and g = 9.81 m/s². If the puller can sustain a pull of 15 % of body weight (ASSUMED), 110 N for 75 kg, the largest load is m = 110 / (9.81 (μ + g_r)):

| μ + grade | 0.05 | 0.10 | 0.15 | 0.20 | 0.30 | 0.45 | 0.60 |
|---|---|---|---|---|---|---|---|
| Largest load (kg) | 225 | 112 | 75 | 56 | 38 | 25 | 19 |

The original's "a third to a half of body weight" (25 to 37.5 kg for 75 kg) matches μ + grade = 0.30 to 0.45 under the assumed pull limit: deep or wet snow, or a steep haul. On flat packed snow (μ about 0.05 to 0.15, ASSUMED) the same person can pull far more; on a 10 % hill (grade 0.10, 5.7°) the load is about halved. Weigh your own pull with a spring scale (10.4) and replace the 0.15 and the μ values.

**Water haul (Table 7).** Demand 15 L per person per day (O§6.2, A01 water increments) is 15 kg. A sled carries 30 L; loaded speed 2.5 km/h, empty 4 km/h, 0.25 h to fill and load (all ASSUMED). Trips per day = ⌈N × L ÷ 30⌉; time per trip = d / 2.5 + d / 4 + 0.25 h (d one-way km); person-hours = trips × time per trip.

| N | L/person/day | d = 0.2 km | 0.5 | 1 | 2 | 5 |
|---|---|---|---|---|---|---|
| 6 | 15 | 1.1 h | 1.7 | 2.7 | 4.7 | 10.5 |
| 6 | 4 | 0.4 | 0.6 | 0.9 | 1.6 | 3.5 |
| 20 | 15 | 3.8 | 5.8 | 9.0 | 15.5 | 35.0 |
| 20 | 4 | 1.1 | 1.7 | 2.7 | 4.7 | 10.5 |

*Worked example.* Six people at 15 L: 90 kg a day, 3 trips of 30 L. One kilometre away: 3 × (0.4 + 0.25 + 0.25) = 2.7 person-hours a day. At 5 km it is 10.5 person-hours, more than one adult's whole day. **A water source more than about 2 km from the refuge costs more than 4 hours a day for six people**; this is a quantitative form of the original's stay-or-go criterion (O§6.10: "water cannot be secured within walking distance") and the reason the survival minimum of 3 to 4 L per person per day should be used when water is far. Without a sled the same 90 kg is 4.8 backpack loads.

### 9.11 Being seen: horizon, smoke and light (T14; Figure F25)
Geometric horizon distance for an eye at height h metres: 3.57 √h km (3.86 √h with standard refraction; REC). Eye 1.7 m: 4.7 km; 3 m: 6.2 km; 6 m: 8.7 km; 10 m: 11.3 km. A column of smoke whose top is 5 m above flat ground can be seen by a standing observer to 3.57 (√1.7 + √5) = 12.6 km (a 15 m column, 18.5 km) in clear air by day: **chimney smoke on the open prairie is visible far beyond the horizon of the people at ground level**, which the original already warns about (O§4.5).

At night a light is limited by its intensity and the air, not the horizon. Allard's law: illuminance E = I × T^d / d² (I in candela, T the fraction of the light transmitted per kilometre, d in km); the light is just visible when E equals a threshold E_t (REC value 2 × 10⁻⁷ lux for a dark-adapted eye; ASSUMED here). Distance at which each source is just visible:

| Source (intensity ASSUMED) | no air loss | T = 0.9/km | T = 0.7/km | T = 0.5/km |
|---|---|---|---|---|
| candle, 1 cd | 2.24 km | 2.01 | 1.66 | 1.38 |
| oil lamp, 10 cd | 7.07 | 5.34 | 3.67 | 2.74 |
| pressure lantern, 100 cd | 22.4 | 11.9 | 6.7 | 4.6 |
| candle behind a blanketed window (1 %) | 0.22 | 0.22 | 0.22 | 0.21 |
| lantern 10 cd behind a curtain (5 % passes) | 5.0 | 4.0 | 2.95 | 2.3 |

Reading: a bare lamp can be seen farther than the horizon of an observer on the ground; covering a window with a blanket (1 % passes) cuts the range ten-fold, whatever the lamp, because range is proportional to the square root of intensity in clear air. A shuttered window does not leak the stove light only if it is *shuttered*: check from outside at night at 50 m (10.5). The numbers are model values; real visibility depends on the observer's adaptation, background light, snow cover and fog.

### 9.12 Hazards in buildings: bleach for droppings; ice cross-check (T15, T18)
**Bleach dilution for rodent droppings (O§3.4: "1 part bleach : 9 parts water").** 1:9 dilutes the bleach 10-fold: from 5 % bleach (50,000 mg/L free chlorine) the mixture is 5,000 mg/L (0.5 %); 100 mL of 5 % bleach per litre of mix. Bleach strengths on the shelf are 5 %, 6 % or 8.25 %; the original does not say which. To reach 5,000 mg/L: 5 %: 1 part bleach to 9 parts water (100 mL per litre of mix); 6 %: 1 to 11 (83 mL); 8.25 %: 1 to 15.5 (61 mL). Using 1:9 with 8.25 % bleach gives 8,250 mg/L, more than needed and more irritating. Read the strength on the label, or assume 5 % if unknown. This ties to the correction C-W03-1 (bleach strengths) in the water chapter. Public-health guidance was not read this run (recalled CDC guidance of about 1½ cups of household bleach per gallon of water is 9.4 % by volume, i.e. close to 1:9).

**Ice (O§2.7; B01 Ch1 owns the method).** Gold's formula P = A h² (kg, cm; A = 3.5 to 4 from B01 Ch1's source S1, not re-read here): 10 cm of clear ice carries 350 to 400 kg, 15 cm 788 to 900 kg, 20 cm 1,400 to 1,600 kg, 25 cm 2,188 to 2,500 kg. A 120 kg walker on 10 cm has a factor of 2.9; the original's "15 cm working number" gives 6.6. "White, grey or slushy ice is roughly half": if that means half the *strength*, 15 cm of white ice is equivalent to 10.6 cm of clear ice; if half the *thickness*, 7.5 cm. The two readings differ; use the stricter (7.5 cm) until B01 Ch1's source is read.

### 9.13 The 90-day count (T16; Figures F23, F26)
**The original's worked example, checked.** Six people × 2,500 kcal = 15,000 kcal/day (confirmed). A 25 kg sack of rice at 3,600 kcal/kg is 90,000 kcal (confirmed; the 3,600 is REC for dry raw white rice, label to be read), so one sack lasts 6.0 days and 90 days needs 15 sacks (confirmed). That is 375 kg: 20 backpack loads of 18.75 kg or 10 sled loads of 37.5 kg. Dry rice for one person for 90 days at 2,500 kcal/day: 62.5 kg (0.694 kg per day).

**Share that must come from outside.** If D₀ days of food are in hand at the start and nothing is gathered in the first days, the share of the 90 days' food that must still be obtained is 1 − D₀/90:

| Days in hand at start | Share from outside | Energy (6 people) | Rice-equivalent |
|---|---|---|---|
| 3 | 96.7 % | 1,305,000 kcal | 362 kg |
| 7 | 92.2 % | 1,245,000 | 346 kg |
| 14 | 84.4 % | 1,140,000 | 317 kg |
| 30 | 66.7 % | 900,000 | 250 kg |
| 60 | 33.3 % | 450,000 | 125 kg |

**A model of the stock.** If income each day is a fraction f of the day's consumption (constant), the stock of D₀ days lasts D₀ / (1 − f) days: 14 days at f = 0 is empty on day 14; at f = 0.5, day 28; at f = 0.8, day 70; at f = 1.0 the 14 days hold through day 90 (T16). A decaying income (nearby salvage getting used up) makes it worse: f = 0.6 decaying with a 30-day time constant empties the same stock on day 24. These are models with assumed parameters, not measurements; their use is to show how little shortfall a 90-day plan tolerates.

**The 30-day trigger.** The original says "if any essential falls below 30 days, it becomes that week's priority." A group that starts with 14 days of food is below 30 on day 0, and almost every household is. Applied literally the rule fires on every essential at once. **Use it as a ranking:** count days for water, food, fuel and medicine each Monday; the smallest number is the week's priority; the gates (O§6.11) are the targets.

### 9.14 The survey grid (T17)
The original (O§2.2) says range roads fall about every 1.6 km and township roads about every 3.2 km (2 miles), with correction lines every four townships (24 miles) where roads jog. In exact terms 1 mile is 1.609344 km, so 1.6 km is 0.6 % short (4 intervals: 6.4 km as used in O§2.11, true 6.44). The Dominion Land Survey spacing was not confirmed by a primary source this run (searches returned property-mapping pages and a forum, not a survey manual): **the original's spacing and numbering stay UNVERIFIED**.

The reason for correction lines can be shown by geometry. Meridians converge toward the pole; two range lines 6 miles apart (9.66 km) at the south edge of a block are closer by 9.66 km × (38.6 km / 6371 km) × tan 53.5° = **79 m** after 24 miles of travel north (T17). A range road 30 miles from the guide meridian is displaced by 396 m, and one 60 miles away by 791 m, when the grid is reset. So a jog of a few hundred metres at a correction line is geometry, not a mapping error. Treat this as a model (REC); it has not been checked against survey records.

### 9.15 Daylight table recheck (T19)
A01 Ch1 Table 5 used the simple cosine declination δ = 23.44 cos(2π(N − 172)/365). The series used here (NOAA/Spencer) is closer to published declinations (A07 Ch1E found the cosine formula about three days early in autumn, using a published table). Day length at 53.5° N, both ways:

| Date | Ch1 Table 5 | Series (this chapter) | Difference |
|---|---|---|---|
| 1 Oct | 11.4 h | 11.67 h | +16 min |
| 1 Nov | 9.3 | 9.54 | +14 min |
| 1 Dec | 7.8 | 7.90 | +6 min |
| 21 Dec | 7.5 | 7.47 | −2 min |
| 15 Jan | 8.0 | 8.00 | 0 |
| 15 Feb | 9.7 | 9.79 | +5 min |
| 21 Jun | 17.0 | 17.04 | +2 min |

The earlier table understates autumn daylight by about a quarter of an hour. The conclusions of Ch1 do not change (the day is still short and the stay-or-go margin is still the binding limit), but use these values for planning in autumn. Equinox daylight with refraction: 12.19 h. Correction C-A01-NV-10 records this.

## 10. Inspection and tests

### 10.1 Calibrating pace and speed
Measure 100 m with a rope or on a road between two marked intersections (a range-road mile is about 1,609 m). Walk it three times at your usual pace, count double-paces (right foot), average. Repeat in snow with your pack. Record paces per 100 m and km/h for each surface. A variation over 10 % between runs means the count is not reliable beyond 1 km.

### 10.2 Testing declination on a known line
Range roads follow section lines and are close to true north-south; township roads are close to true east-west (REC; check on a map that the road follows an allowance and is straight for at least 1.5 km). Standing on a straight north-south range road, sight along it north with the compass: the reading should be 360° − D (346.5° for D = 13.52°). Reading and expected value within 2° is a pass. The method is proposed, not tested, and is limited by how true the road is (surveys have small errors, and roads often do not follow the allowance exactly).

### 10.3 Compass day (closed-loop drill)
Walk a square of four 500 m legs (or a triangle of three 667 m legs) using compass and beads; mark start. Measure the closing error. Expected RMS closing error with ordinary errors: 60 m (square) or 70 m (triangle) with 3° and 3 % random per leg; 33 or 38 m with 1.5° and 2 %. If your error is three times larger, find the cause (steel near the compass, a stuck needle, mis-count). **The loop closing does not test declination or pace calibration** (9.3); do 10.1 and 10.2 for those.

### 10.4 Pull test
Load the sled (a water jug or sandbags, weighed). Pull on level packed snow at a steady walking pace with a spring scale in the rope; read the force and divide by the weight (mass × 9.81) to get μ. Repeat on a 10 % grade; record the sustained force you can hold for 30 minutes.

### 10.5 Light check
At night, after dark adaptation, have a second person stand 50 m away and look at the refuge from the outside: no visible light, no stove glow, no spark from the chimney. Repeat at 200 m if a light is needed.

### 10.6 Trip-note drill
Fill the note (form 17.1) for a real outing, hand it to someone who was not told the route, and ask them where they would search first. If they cannot say, the note is not good enough.

### 10.7 Weekly count test
Two people count the same stores separately; totals must agree within 5 %.

## 11. Failure modes

| Failure | Likely cause | Effect | Control |
|---|---|---|---|
| Set the compass the wrong way | Added D going map to compass | Heading off by 2D: 2.3 km per 5 km | Conversion card on the compass; "subtract going out, add coming in" |
| Walked a bearing straight off a map margin | Margin shows grid declination | Constant 2° error (175 m over 5 km) | 9.2 |
| Shadow pair read as east-west at 10:00 in December | Method used away from noon | Line up to 41° off | Use only near noon; or the equal-length circle |
| Watch used as the only direction check | Rough method | Up to 30° | Cross-check |
| Loop closed so compass trusted | Declination and scale errors do not open a loop | Wrong calibration retained | 10.1 and 10.2 |
| Point target missed | No aim-off | Walked the wrong way along the line | 9.3 |
| Poor fix | Landmarks nearly in line (under 30°) | Error doubles | 9.6 |
| Trip planned for daylight that does not exist | Radius rule ignored | Return in the dark | 9.8 |
| Overdue search begins at dusk | Turn-back time too late | Second emergency | 9.9 |
| Water source too far | Haul costs hours | Dehydration or exhaustion | 9.10; drop to 4 L |
| Sled overloaded | Pull limit ignored | Strain, slow trip | 9.10, 10.4 |
| Light seen at night | Uncovered window or open door | Visitors, loss of stores | 9.11, 10.5 |
| Bleach used at wrong strength | Strength unknown | Fumes or ineffective cleaning | 9.12 |
| All essentials below 30 days, none ranked | Rule applied literally | Drift | 9.13 |
| Hauling water by the day with no relief | Everyone's time consumed | Exhaustion, fuel or food neglected | Weekly count, rota |

## 12. Troubleshooting

| Symptom | Check | Fix |
|---|---|---|
| Walking west on the compass but drifting north | D applied the wrong way (original row) | Reset by the card; check against a shadow or the sun |
| Compass disagrees with a road known to run north | D, steel near, or grid vs true | 9.2, 10.2; move 2 m away from metal |
| Shadow line looks wrong | Time of day | 9.4; use the circle method |
| Pace count says 3 km, map says 2.6 | Calibration, snow, load | Recalibrate in the same conditions; trust landmarks |
| Two compasses differ by 5° | Magnetised steel, or a reversed needle | Move away; test against the sun |
| Party arrives after dark | Radius ignored; delays | Next time use 9.8 and a hard turn-back |
| Search party cannot find the route | Note incomplete | 10.6; add handrails and the backup destination |
| Water hauling takes the whole day | Source too far | Move supply, drop to 4 L, build a storage tank, or relocate (stay-or-go) |
| Group feels the plan is slipping | No gate check | Extend the phase a week (O§6.11); fix the lowest days-of-supply item |
| Light visible from outside | Gaps | Add a second layer; check at 50 m |

## 13. Maintenance

Keep the compass dry, away from magnets and steel; check the needle on a flat surface for bubbles and for a stuck pivot; swap its card when D changes. Check beads or knots on the cord. Re-measure pace in each season. Update the hand map (O§2.8) after each trip and keep a second copy. Re-weigh the spring scale monthly against a known mass. Dry sled runners and harness; replace worn rope. Re-draw the declination card every year.

## 14. Resource use

Time: for six people at 1 km from water, 2.7 person-hours a day on water alone (9.10); a weekly count takes about an hour; a closed-loop drill takes one morning. Fuel: boiling water for a larger group is a fuel cost (A01 Ch3). Calories: hauling 18.75 kg 5 km in snow costs about 590 kcal per person (9.10). Materials: paper, pencil, a few metres of cord and a handful of beads. Attention: the turn-back and check-in disciplines cost nothing and prevent the largest losses.

## 15. Environmental limits

- **Cold and wind:** below −20 °C a compass needle can become sluggish and liquid-filled compasses can form bubbles; keep the compass inside a coat when not in use. Wind chill (A01 Ch1) limits stops.
- **Whiteout and snowfall:** landmarks vanish (O§2.6). Do not travel; shelter and wait.
- **Short winter days:** the radius is under 8 km at 3 km/h on 21 December (9.8).
- **Spring thaw and ice:** ice is dangerous at freeze-up and break-up (B01 Ch1); ranges of 10 to 15 cm are minimum numbers for walkers.
- **Summer:** long days permit trips four times as long (21.8 km at 3 km/h on 21 June); heat, flooding, ticks and storms (O§6.9).
- **Magnetic storms:** large disturbances can change the declination by several degrees at high latitudes (S2 gives that in southern Canada fluctuations over 2° are seldom experienced; C04 covers solar storms).
- **Steel and electricity:** keep compasses 1 to 2 m from vehicles, stoves and wires.

## 16. Risks and consent

- **Cold injury and exhaustion** from long trips, hauling and wet clothing (A01 Ch4). Never push on when numb or confused.
- **Getting lost and overdue:** this chapter reduces risk; it does not remove it. Do not allow a single person to go alone (O§1).
- **Buildings, chemicals, bodies, gas:** O§3.4 is the safety text; the bleach dose here (9.12) is arithmetic only, and bleach must not be mixed with ammonia or acids.
- **Hantavirus and other disease from droppings:** wet cleaning only; never sweep or vacuum dry droppings.
- **Violence and strangers:** the chapter teaches avoid, de-escalate, withdraw. It contains no weapon information; the quantitative sections on light and visibility are for avoiding attention and for escape planning. If a threat is credible, move the children and the injured first (O§4.4).
- **Consent and group decisions:** nobody should be ordered into a hazardous scavenging job. Who goes, who stays and who hauls is for the group to decide openly (O§5).
- **Needs specialist review before print:** declination and grid convergence by a land surveyor or the Geological Survey of Canada; the Alberta survey grid text by a surveyor; shadow and watch accuracy by a navigation instructor; the overdue plan and search arithmetic by a search-and-rescue coordinator; sled limits by a physiologist or experienced winter traveller; the bleach dose by a public-health inspector; the ice values by an ice engineer; light and visibility values by a measurement.

## 17. Charts and forms (paper)

### 17.1 Trip note and leg sheet
```
TRIP NOTE
Date / time out: ________     Party (names): __________________________
Destination: ____________     Backup: _________________________________
Route (roads, handrails, landmarks): _____________________________________
Legs: from ____ to ____  true bearing ____  setting (true - D) ____  km ____  beads ____  expected time ____
Gear (warm, shelter, fire, water, food, light, first aid, signal): ________
Expected return ____    Sunset ____    Speed ____ km/h    Outbound km ____
TURN-BACK TIME = sunset - 1 h - outbound km / speed = ____
Latest permitted turn-back for a daylight search = sunset - 4.5 h = ____
Use the earlier of the two: ____
Signal if in trouble: ____     Contact at base: ______
Check-in person comes looking at: ____
```

### 17.2 Two-bearing fix worksheet
| Landmark | Magnetic bearing read | + D (to true) | True bearing | Reverse (+180) |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 (check) | | | | |
Angle between 1 and 2: ____ (must be 60° to 120°; never under 30°). Error estimate = 0.0524 × √(d₁² + d₂²) / sin(angle) for 3° (m): ____

### 17.3 Weekly count
| Essential | Stock | Daily use | Days left | Rank |
|---|---|---|---|---|
| Water (L) | | | | |
| Food (kcal) | | | | |
| Fuel (cords or kg) | | | | |
| Medicine (doses) | | | | |
Smallest days = this week's priority: ____. Share of 90 days' food still to come = 1 − (days in hand ÷ 90) = ____ %.

### 17.4 Haul and pull record
| Date | Load kg | Surface | Pull N | μ = N ÷ (kg × 9.81) | km | Time h | Person-hours/day for water |
|---|---|---|---|---|---|---|---|

### 17.5 Overdue clock card
Turn-back time on note: ____. +0:30 (re-check, signal) ____. +1:00 (mark last point, prepare team) ____. +2:00 (start planned-route search if light permits) ____. Dark at ____: stop searching beyond the immediate area; keep a signal light visible; resume at first light ____.

### 17.6 Building log
| Date | Place | Gas / structure / chemical hazard | Items taken | Marked | People |
|---|---|---|---|---|---|

## 18. Cross-references

- Original Vol 1 Ch 6 (all sections cited as O§): navigation (O§2), scavenging (O§3), defensive safety (O§4), group safety and overdue plan (O§5), the first 90 days (O§6), troubleshooting, drills, checklists.
- A01 Ch1 increment (daylight table, wind chill, days of supply, watch rota, stay-or-go, grab bag, forms), A01 Ch2 and the cold-refuge supplement, A01 Ch3 (fuel), A01 Ch4 (cold injury, first aid), A01 Ch5 (food ledger, energy), A01 water and sanitation.
- B01 Ch1 (ice travel load assessment); A07 Ch1E (surveying, the equal-length circle, the declination table of the sun, latitude from the noon sun); C04 Ch2 (solar noon and longitude, radio and navigation when the ionosphere is disturbed); A03 (hypothermia, infection, rabies); A08 (governance, rules and rota, logistics); A10 (timelines).
- Not written yet and named so this increment does not stand in for them: an illustrated key to building marks; a compass-anatomy drawing; a sled-harness drawing; a land-survey note on the Alberta township system by a surveyor.

## 19. Sources and source status

Read this run:
- **S1 (SRC)** magnetic-declination.com, Magnetic declination in Edmonton, https://www.magnetic-declination.com/Canada/Edmonton/334750.html (read 2026-12-04): +13°31′, positive (east), inclination 74°39′; the site states its values are computed from WMM2025. The page also printed "14°30′", inconsistent with 13°31′ (13.52°); the value used here is 13°31′. Third-party site; the NRCan and NOAA calculators were not read.
- **S2 (SRC)** Natural Resources Canada, Magnetic declination, https://www.geomag.nrcan.gc.ca/mag_fld/magdec-en.php (read 2026-12-04; page dated 2025-12-15): topographic map margins show the angle between magnetic north and **grid** north (grid declination); true declination requires adding or subtracting the convergence angle; the annual change is stated on the map and the change does not remain constant; orienteering-type compasses have a precision of about 2°; in southern Canada fluctuations larger than 2° are seldom experienced.
- Searches on Alberta township and range road spacing (2026-12-04) returned property-mapping and forum pages that did not state the spacing; nothing from them is used.

Recalled, not re-read this run (REC): the NOAA/Spencer solar position and equation-of-time series; first-order grid convergence γ = Δλ sin φ and UTM zone numbering; Allard's law and the 2 × 10⁻⁷ lux threshold; horizon distance 3.57√h and 3.86√h; the Polaris offset of about 0.7°; the sine and tangent relations; the two-bearing fix formula; recalled rice energy 3,600 kcal/kg; recalled CDC hantavirus bleach mixing ratio; Alberta daylight-saving dates for 2026 (8 March to 1 November).

Inherited from other files (not re-read): Gold's formula and A values (B01 Ch1 S1); daylight at 53.5° N and Rule B walking energy (A01 Ch1); the equal-length circle method (A07 Ch1E).

ASSUMED, not measured: sled friction coefficients and the 15 % pull limit; loaded and empty haul speeds; 0.25 h filling time; search speeds (1 and 2 km/h); light intensities of lamps; the visibility threshold and per-kilometre transmittance; random heading and pace errors; arm length; working time at a site (1.5 h); the income fractions and decay time in the supply model.

Original Vol 1 Ch 6 is the source of every statement labelled ORIG; where a check agrees or disagrees it is said so in section 9.

## 20. Verification status and open items

**Draft. Calculation-checked by the author only (104 checks, 0 failures on the final run); source-supported at page level for the Edmonton declination and for the statement that map margins show grid declination. Not specialist-reviewed. Not search-and-rescue reviewed. Not physically tested. No independent re-run yet (X1 has not audited this file).**

Corrections proposed (additive, logged in registers/CORRECTION-REGISTER.md; originals unchanged):

| ID | Subject | Status |
|---|---|---|
| C-A01-NV-1 | Shadow-stick west-east line "good on any sunny day" is within 4° only within 10 minutes of solar noon; up to 41° off in December (9.4) | Proposed; Calculation-checked |
| C-A01-NV-2 | Watch method: quantify "rough check only" as up to ±30° (9.4) | Proposed; Calculation-checked |
| C-A01-NV-3 | Map-margin declination is grid declination; at Edmonton it exceeds true D by 2.0° (9.2) | Proposed; Source-supported at page level; formula REC |
| C-A01-NV-4 | Declination card: Edmonton D = 13°31′; card entries 256.5° etc. (9.1) | Proposed; Source-supported at page level (third-party WMM2025 value) |
| C-A01-NV-5 | Radius rule "6 to 8 km out-and-back, 3 km radius" holds only at 1.2 to 1.6 km/h; give the formula (9.8) | Proposed; Calculation-checked |
| C-A01-NV-6 | Solar-noon windows at Edmonton hold within 3 minutes; shift 4 min per degree of longitude (9.4) | Proposed; Calculation-checked; recalled routine |
| C-A01-NV-7 | Overdue plan: latest turn-back time that leaves a daylight search is sunset − 4.5 h (11:46 on 21 Dec) (9.9) | Proposed; Calculation-checked; assumed 1.5 h search and 1 h margin |
| C-A01-NV-8 | 30-day trigger already fired by almost every household; use as a ranking (9.13) | Proposed; Calculation-checked |
| C-A01-NV-9 | Sled "a third to a half of body weight" matches resistance 0.30 to 0.45 only under an assumed pull limit (9.10) | Proposed; assumed inputs |
| C-A01-NV-10 | A01 Ch1 Table 5 understates autumn daylight (1 Oct 11.4 vs 11.7 h; 1 Nov 9.3 vs 9.5 h) (9.15) | Proposed; Calculation-checked; recalled series; **correction to the earlier increment** |
| C-A01-NV-11 | Bleach 1:9 for droppings assumes 5 % bleach; give mixes for 6 % and 8.25 % (9.12) | Proposed; Calculation-checked |
| C-A01-NV-12 | Polaris altitude equals latitude: 53.5° at Edmonton, not "52 to 53°" (9.5) | Proposed; recalled constants |
| C-A01-NV-13 | A loop that closes proves nothing about declination or pace scale; add 10.1 and 10.2 to the compass drill (9.3, 10.3) | Proposed; Calculation-checked |

Open items:
- X4: read the NOAA or NRCan declination calculator for Edmonton, Red Deer, Calgary, Grande Prairie and Lloydminster for 2026 and the annual change; read a surveyor's note on the township system (spacing, numbering, correction lines); read a CDC or Public Health Agency of Canada page on hantavirus cleaning.
- X1: independent re-run of `a01_ch6_nav_90day_checks.py` and a second solar-position implementation (for example a published almanac for Edmonton on 21 December and 21 June).
- Field tests: shadow stick, watch, closed-loop drill, declination on a range road, pull test and light check by a person who will record the results.
- Specialist review as listed in section 16.
- Still to be developed from the original Ch 6: building marks key and drawing, wildlife table numbers, the stranger-meeting hazards beyond the arithmetic here, group rules text, roles, fatigue and mental health figures, and phase-by-phase checklists with person-hours.
