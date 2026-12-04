# A06 Ch6 supplement A — Settlement layout, well and latrine separation, latrine trenches, fire water, house separation and the wildfire go-or-stay decision: quantified and re-checked
Additive draft. Extends original Vol 6 Ch 6 §1–§6 and §8 (site, layout table, village plan, shared water, sanitation, wildfire ring, structure-fire response). Nothing in the original is replaced. NOT covered here: floods (§9), winter storms (§10), repurposing buildings (§11), workshop fire safety (§12), organisation and drills (§13), checklists. Status: DRAFT, calculation-checked by the author only (review/calc/a06_ch6_settlement_fire_calc.py and .out.txt, 6 sections, every assertion passes on the final run). NOT ENGINEER-REVIEWED. NOT FIRE-SERVICE-REVIEWED. NOT PUBLIC-HEALTH-REVIEWED. NOT SPECIALIST-REVIEWED. No latrine, well, cistern, fire-break or fire brigade has been built, drilled or timed. Ground, microbe, flame and labour values are ASSUMED planning values. Three outside sources were consulted on 2026-12-04 at search-excerpt level only; see §20.

## 1. Purpose
Give a settlement of 20 to 300 people a way to decide, with a measuring cord, a spade and a pencil, (a) how far a latrine really has to be from a well in the ground they actually have, (b) how long a trench lasts and how big a latrine field must be, (c) how much fire water to hold, in what container, and whether it will still be liquid in January, (d) how far apart houses must stand so that a burning house does not ignite its neighbour by radiation alone, and (e) how much warning a grass fire gives, so the "go or prepare" rule is a distance on the ground and not a feeling. It also records where the original is confirmed, where it is thin and where it needs an additive note (§19, §20).

## 2. Principles
1. **Water protection beats everything else in a layout.** A well that serves 50 people is the one thing in the village that cannot be moved after a mistake. Put it where waste cannot reach it first, and put everything else around that.
2. **A separation distance is a travel time.** Groundwater moves at v = K i / n (hydraulic conductivity K, gradient i, porosity n). A distance rule is only safe if the water takes long enough to cover it for the germs to die. In sand the 30 m rule can work; in gravel no distance works (§9.1).
3. **A pit is a volume.** Waste accumulates at a rate per person per year. Multiply by people, add cover, divide by the cross-section of the trench. The trench length per year follows; the rest is rotation.
4. **Fire water is a budget with three lines: attack, protect the neighbours, and the second fire.** A brigade of buckets delivers about 100 L/min. A barrel holds two minutes of that. The reserve is a pond or cistern, and it must be liquid when it is needed.
5. **Water in Alberta freezes from the top down at a rate you can calculate.** A shallow tank freezes solid. A buried, insulated cistern does not.
6. **Fire spreads three ways: radiation, flame contact and embers.** Separation distance defeats radiation only. Embers are beaten by bare ground, non-combustible roofs and closed gaps.
7. **A wildfire is a clock.** Warning time = distance ÷ speed. Everything the village must do (gather, load, move) takes minutes that are known in advance by drill. The decision to go is made when the clock says so, not when the smoke arrives.
8. **Confirm before correcting.** Where the original number reproduces (4,500 L per house fire, 150–200 L/min, 10,800 L tank) this chapter says so. Corrections are proposals only.

## 3. Prerequisites
Original Vol 6 Ch 6 (§1–§6, §8) and Vol 6 Ch 4 (wells, frost, dugouts). A06 Ch4 (Stefan ice growth, freezing-degree-days, cistern and dugout sizing; the 1.36 m bare-ice limit at 1,500 °C·days is reused here). A06 Ch2 (excavation and soil). A06 Ch3B (stove, chimney and combustion-air notes). A10 reference cards for squares, roots, logarithms and arctangents (used in the view factor). A03 (disease control and water treatment; this chapter does not teach treatment). A01 (compass bearings for locating a fire). Vol 8 Ch 1 and 4 for roles and signals.

## 4. Materials
- **Survey:** two straight poles 2 m long, a 30 m cord with knots every metre, a stake for every corner, a bucket and a spade, a notebook, a compass.
- **Latrine:** spade and pick, planks or poles for a seat frame and cover, ash or dry soil in a covered bin, a lid, a hand-wash station (hanging bucket with a peg-valve or a tilt-pot).
- **Fire water:** 200 L barrels or tubs with lids, buckets (10 L), a covered cistern or a lined dugout (A06 Ch4), straw, wood shavings, planks, a covered stockpile of sand or dry earth.
- **Fire-break:** ploughs or hoes, scythes and sacks, a team and plough where available.
- **Signals:** a bell, a rail or a pot to strike, a flag.

## 5. Tools and how to make them
- **The distance cord.** A 30 m cord with a knot at each metre, wetted and stretched once before use so it does not shrink. Mark 6, 8, 10, 15, 30 and 50 m with distinctive knots or rags. Check against a pace count (a 75 cm pace is 40 paces per 30 m).
- **Slope sight.** Two poles of equal height held at the ends of a water-filled tube or a clear water trough at the same height give a level line. A slope of 2–5 % over 30 m means a drop of 0.6–1.5 m. Needed for "well uphill of latrines" (A06 Ch5 grade board is the quick version).
- **Seep test for the soil.** Dig a hole 0.5 m wide and 0.5 m deep, fill with water, time the fall. Fast (the water gone in minutes, threshold ASSUMED) means sand or gravel, which is dangerous beside a well (§9.1). Slow (hours) means silt or clay. This is a rough sorting test, not a measurement of K.
- **Latrine trench gauge.** A pole marked at 0.5 m (cap), 1.0 m (fill) and 1.5 m (depth) with a cross-bar at 0.8 m for width. Stand it in the trench to check each fill.
- **Hand-wash tilt-pot.** A bucket or clay jug with a hole near the base plugged with a peg, hung from a frame. One litre per hand wash, 50 washes a day for 50 people is 50 L/day; the daily refill is part of the water budget (§9.2).
- **Bucket line markers.** Pegs at 1 m spacing set along the lane between the pond and the hall; the brigade lines up on them during drills so the line length is known (20–30 m).
- **Fire-break marking cord and plough.** The 30 m cord marks the inner edge; a walking plough marks the strip; a sack-dragging post is a hoe drawn behind a person (A04).
- **Spark and wind flag.** A rag on a pole shows wind direction. Every fire drill starts by reading it.

## 6. Substitutions
| Missing | Use | Limit |
|---|---|---|
| Barrel | Large clay jar, lined wooden tub, tarred tub | Wood swells; check weekly |
| Bucket | Leather bucket, birch-bark bucket, tin pail | Leather leaks until soaked; keep it greased |
| Plough | Hoes and mattocks in a line; a log drag with spikes | 20–40 m² per person-day |
| Scythe | Sickle, sheep or goats | Slower; goats need a fence |
| Cistern liner | Clay (A06 Ch4), tarred plank, flat stone slabs with lime mortar | Clay cracks if allowed to dry; keep it full |
| Straw | Dry leaves, spruce shavings, sawdust, peat moss | Must stay dry; damp straw loses most of its insulation |
| Bell | Iron rail, saw blade, pot lid | Must be heard 500 m away; test it |
| Seat riser | Hollowed log, clay ring | Must have a tight lid |

## 7. Steps
Each step has four conditions: **standard** (tools, labour and time available), **resource-constrained** (few hands, few tools), **emergency** (hours, not days) and **last resort** (nothing, now).

### 7.1 Placing the well and the latrine field
**Standard.** (1) Complete the 3-day survey of the original §1.3. (2) Do the seep test at six places across the candidate ground; mark each as fast, medium or slow. (3) If the well site is fast (sand or gravel) read §9.1 before anything else: you may need a different site or a sealed well. (4) Fix the well on the highest medium or slow ground in the core. (5) Mark the latrine field on ground that is down-gradient of the well and downhill of the whole core; stand at the well, face downhill and check that the field lies in the downhill half-plane. (6) Measure 40 m from the well to the nearest trench edge on slow ground, 50 m on medium, and see §9.1 if fast. (7) Peg the field in strips 10 m long, 0.8 m wide, with 1.5 m between trench centres.
**Resource-constrained.** One person with a cord and a spade can do steps (1)–(5) in two days; stake the trench strips only for the first year.
**Emergency.** If a settlement must dig tonight: put the trench at least 30 m from any well or surface water, downhill, downwind, and never within 100 m of a shallow gravel well. Move it later; mark the old trench and cap it.
**Last resort.** A hole in the ground, covered with soil after each use, at least 30 m downhill from drinking water. Never defecate near a stream above an intake.

### 7.2 Digging and running a trench
**Standard.** (1) Dig a trench 0.8 m wide, 1.5 m deep and the planned length (4.5 m a year for 50 people, §9.2). (2) Heap the soil beside it, covered with a sheet or branches so rain does not wash it back. (3) Put planks or logs across for seats at 0.5 m spacing, one seat per 15–20 people, each with a lid. (4) After every use throw a scoop of ash or dry soil. (5) When the fill is 0.5 m below ground (1.0 m of fill), close that section with a mounded 0.5 m cap and mark it with a stake and a date. (6) Open the next section. (7) Next year start the next trench parallel in the field. (8) A hand-wash station by every seat.
**Resource-constrained.** A single 1.5 m deep hole used by one household, capped when the fill is 0.5 m from the surface, and a new one dug next to it. Keep a record of the date.
**Emergency.** A shallow slit trench (0.3–0.5 m deep) with an ash bin, one use of the scoop per person, covered the same day. Replace each day. This is for days, not months.
**Last resort.** A cat-hole 20–30 cm deep, filled, 30 m from water; never in the well catchment.

### 7.3 Fire water: barrels, tank, cistern
**Standard.** (1) Place barrels at the numbers in §9.3 and fill them. (2) Dig the buried cistern (§9.4) and fill it from the roof or river in the autumn. (3) Cover with 0.6 m of earth plus 0.3 m of dry straw or shavings over a plank lid; keep a hatch of 0.6 m square with an insulated lid. (4) Keep a hand pump or a rope and bucket at the hatch. (5) Store a bin of sand and a covered earth pile at the hall for the winter (frozen soil cannot be dug).
**Resource-constrained.** Two or three 200 L barrels inside a heated or insulated shed, refilled weekly; a dugout in the open for the summer, with ice-cutting for winter (A06 Ch4).
**Emergency.** Use the nearest river or pond, break the ice, form a bucket line of 20–30 people, and rely on soil and snow on wood fires.
**Last resort.** Pull down the burning building's wall nearest the neighbour and wet or clear what is left; protect people first.

### 7.4 House separation
**Standard.** Measure wall-to-wall distances with the cord. Use 8 m wherever you can and 6 m only where roofs and walls are non-combustible (plastered log, earth, stone, metal roof). Keep a 10 m separation, or a screen wall, for thatch and shakes.
**Resource-constrained.** Where you cannot reach 8 m, keep 6 m and add a blank wall (no windows) on the near side, plaster or turf the wall, and keep woodpiles away.
**Emergency.** Shelters at 6 m minimum; no woodpile between them.
**Last resort.** Whatever space there is; post a fire watch and keep buckets by every door.

### 7.5 Laying the fire-break
**Standard.** (1) Mark the inner edge 30 m from the nearest wall (60 m for conifer edges). (2) Plough, disc or hoe a bare strip 8 m wide (original 5–10). (3) Mow or graze a further strip 25 m wide to under 10 cm. (4) Keep gates and cart crossings bare. (5) Repeat each spring and fall. Plan A needs 0.44 ha of bare strip and 1.6 ha of mown strip (§9.6).
**Resource-constrained.** Do the west and northwest first; use roads and creeks as part of the ring; keep a 1.5 m bare band around each building.
**Emergency.** A hoed strip 2–3 m wide at each house, a wet-sack team, a refuge chosen and walked.
**Last resort.** Pick a refuge, make sure everyone knows the route, and leave early (§9.5).

### 7.6 The go-or-prepare decision
**Standard.** (1) A lookout on a high point on dry, windy days. (2) When smoke is seen, take two bearings (A01) and plot the distance. (3) Read the distance against the table in §9.5. (4) If the front is closer than the "go now" distance, ring the signal and move. (5) If beyond that distance but inside the "prepare" distance, start moving the most vulnerable and the stock, and set a time limit from the table, not from a guess. (6) Headcount list goes with the first group.
**Resource-constrained.** One lookout with a rag on a pole, a bell, and a rehearsed route. Use the table as a card on the hall wall.
**Emergency.** The distance is unknown: go. Move crosswind or into burned ground.
**Last resort.** Burned ground, a river or lake, a ploughed field, a gravel pit; wet wool blankets; never a wooden building in the path (original §6.6).

## 8. Drawings
- **A06-P11** Plan A village schematic: core circle r 53 m, ring inner r 83 m, bare strip to r 91 m, mown strip to r 116 m, well, hall, barn, smithy, latrine field (development/illustrations/A06/A06-P11-plan-A-zones-separations-and-fire-break-ring-20261204T120000Z.svg).
- **A06-P12** Time to arrival of a grass fire at 6 and 12 km/h, with the 30-min "go now" and 50-min "prepare" thresholds (…/A06-P12-fire-front-time-to-arrival-and-go-distance-20261204T120000Z.svg).
- **A06-P13** Radiant flux on a facing wall against separation for 1,000, 1,100 and 1,200 K flame emitters, with the 12.5 kW/m² line (…/A06-P13-radiant-flux-versus-house-separation-20261204T120000Z.svg).
- **A06-P14** Latrine trench section and the well-to-latrine travel time table (…/A06-P14-latrine-trench-section-and-well-travel-time-20261204T120000Z.svg).
All four are original monochrome SVG, rendered and viewed; label crowding in P11 (house, smithy and barn labels) is minor and listed in the illustration register.

## 9. Measurements, formulas, worked examples
Every number below is reproduced by review/calc/a06_ch6_settlement_fire_calc.py (saved output beside it). Values marked ASSUMED are planning figures, not measurements.

### 9.1 How long does water take to go from the latrine to the well?
**Formula.** Seepage velocity v = K i / n, where K is hydraulic conductivity (m/s), i the hydraulic gradient (drop per metre) and n the porosity. Travel time t = L / v. A germ that loses a factor of ten each T90 days is reduced by t / T90 log units (log₁₀) in time t. Drinking water guidance in many countries asks for a reduction of 4 log units for viruses; this figure is **recalled, not fetched this run**.

**Inputs (all ASSUMED):** K = 10⁻² m/s for clean gravel, 10⁻⁴ for clean sand, 10⁻⁵ for silty sand, 10⁻⁷ for silt, 10⁻⁹ for intact clay till; n = 0.30–0.40; i = 0.02 for natural flow, 0.10 beside a pumped well (the water level is drawn down). T90 for viruses in cold groundwater taken as 10–30 days.

**Table: travel time, days.**
| Ground | i | 30 m | 50 m | 100 m |
|---|---|---|---|---|
| clean gravel | 0.02 | 0.5 | 0.9 | 1.7 |
| clean sand | 0.02 | 52 | 87 | 174 |
| clean sand | 0.10 | 10 | 17 | 35 |
| silty sand | 0.02 | 608 | 1,013 | 2,026 |
| silty sand | 0.10 | 122 | 203 | 405 |
| silt | 0.02 | 69,000 | 116,000 | 231,000 |
(Silt and clay figures show only that moving water through intact fine soil is slow; cracks, roots and old holes change this completely. Do not rely on them.)

**Worked example, sand.** Latrine 30 m from a well. Natural gradient i = 0.02: v = 10⁻⁴ × 0.02 / 0.30 = 6.7 × 10⁻⁶ m/s = 0.58 m/day. t = 30 / 0.58 = 52 days. With T90 = 10 days, log reduction = 5.2; with T90 = 30 days, 1.7. **Beside a pumped well** (i = 0.10) the same 30 m takes 10 days: 1.0 log at T90 = 10 days. The distance for 4 log of reduction at T90 = 10 d is 23 m at i = 0.02 and 115 m at i = 0.10; at T90 = 30 d it is 69 m and 346 m.

**Worked example, gravel.** v = 10⁻² × 0.02 / 0.30 = 6.7 × 10⁻⁴ m/s = 58 m/day. 50 m takes 0.9 day; 100 m takes 1.7 days. For 4 log at T90 = 10 d the distance is 2.3 km. **No practical distance protects a well in clean gravel.**

**What this means (proposals C-A06-31, C-A06-32).**
1. The original's 30 m (50 m in sand or gravel) is a reasonable rule for **sand at natural gradient** and for fine soils, **provided the well is sealed** against surface water. It is **not** safe in gravel and not safe beside a heavily pumped sand well. Distances in gravel give days, not months.
2. In gravel: put the well **upstream** of all waste (ground-water direction, not only surface slope), seal the top 3 m with clay grout, case it, cap it, keep waste ≥ 100 m **down**-gradient and still **treat the water** (A03). Prefer a deep well in a protected layer or a spring above the settlement.
3. The groundwater direction can differ from the surface slope. Where possible observe two or three wells or springs and level the water surface in each; the water flows from the highest to the lowest level.
4. Boil or treat every drinking-water source regardless of spacing until a laboratory has tested it (A03, A06 Ch4).

### 9.2 Latrine trench size and field
**Formulas.** Yearly waste volume V = N × s × f, where N people, s sludge accumulation (m³ per person per year), f = 1.2 for ash and soil cover (ASSUMED 20 %). Trench length per year L = V / (w × d), w width 0.8 m, d usable depth 1.0 m (1.5 m deep, 0.5 m left for the cap).

**Source for s (search excerpt, 2026-12-04):** a WEDC/ECHO annexe gives 0.04 m³ per person per year for a wet pit; another source gives a range of 0.02–0.09; a Nakuru, Kenya field study gives a mean of 0.042 with a range of 0.012–0.136. The cold of Alberta slows digestion, so this chapter plans on 0.06 and shows 0.04 and 0.09.

**Table: trench per year (w 0.8 m, d 1.0 m, f 1.2).**
| People | s = 0.04 | s = 0.06 | s = 0.09 |
|---|---|---|---|
| 12 | 0.7 m | 1.1 m | 1.6 m |
| 50 | 3.0 m | 4.5 m | 6.7 m |
| 150 | 9.0 m | 13.5 m | 20.2 m |
| 300 | 18.0 m | 27.0 m | 40.5 m |

**Worked example.** 50 people at s = 0.06: V = 50 × 0.06 × 1.2 = 3.6 m³ per year; L = 3.6 / (0.8 × 1.0) = 4.5 m. Over five years: 22.5 m, laid as three strips of 10 m with 1.5 m between trench centres, occupying 3 × (0.8 + 1.5) × 10 = 69 m² of ground. Digging a yearly 4.5 m trench is 0.8 × 1.5 × 4.5 = 5.4 m³ of soil, or 1.8–3.6 person-days at 1.5–3 m³ per person-day (ASSUMED).

**Water-table clearance.** The trench base is 1.5 m deep; ask for 1.5 m of unsaturated ground beneath it (ASSUMED). The seasonal high water table must therefore lie deeper than 3.0 m. If not, build a raised mound latrine (heap soil to make the depth) or use a dry-bucket system with composting (A03 and Vol 2 Ch 6). This is a design principle recalled, not source-checked this run.

**Seats.** Plan one seat per 15–20 people in the field (ASSUMED; the Sphere humanitarian standard is recalled as at most 20 per toilet, not fetched), plus one household seat per house near the home.

**Frost.** Dig the winter trench in autumn before the ground freezes; frozen ground cannot be dug with a spade. Waste freezes in a cone and thaws in spring; add ash and cap with straw and earth. Keep the seat out of the wind and snow-free.

### 9.3 Fire water: brigade, per-fire volumes, reserve and barrels
**Brigade flow.** A 10 L bucket passed every 3–4 s gives 150–200 L/min (confirmed). A real emergency delivers about 100 L/min (original and chapter planning figure). Line length 20–30 people at 1 m spacing is 20–30 m.

**House fire volume.** 100 L/min × 45 min = 4,500 L (confirmed).

**Exposure protection (new check).** To stop a wall from igniting by radiation, a wetted face must absorb the incident flux by evaporation. At 12.5 kW/m² and a latent heat of 2,257 kJ/kg, the ideal rate is 12.5 / 2,257 × 60 = 0.33 L/min per m² of wetted face. Buckets are inefficient: at 50 % of the water evaporating the rate is 0.66 L/min per m², at 30 % it is 1.1 L/min per m². A neighbouring house with an 8 m × 2.5 m wall (20 m²) and a 6 m × 4 m roof slope (24 m²) facing the fire has 44 m² of face. At 50 % efficiency each neighbour needs 29 L/min, which over 45 min is 1,316 L; two neighbours need 2,632 L. At 30 % the figure is 4,386 L for two. The original allowed "two exposed neighbours × ~500 L" (1,000 L). **That is the volume to wet them once, not to keep them wet for 45 minutes.** The 4,500 L total still holds as a budget, but a brigade of 100 L/min can **either** protect two neighbours (58 L/min at 50 %) **or** attack; it cannot do both at full effect (proposal C-A06-33).

**Barn or hay fire.** 2–3 × a house = 9,000–13,500 L (confirmed).

**Reserve.** House fire + barn fire + second house fire = 4,500 + (9,000 to 13,500) + 4,500 = **18,000–22,500 L**. For a settlement with a barn this is a floor, and it is **not** reached by the original per-capita rule at small sizes: 50 people × 200–300 L/person = 10,000–15,000 L. For 100 people the rule gives 20,000–30,000 L, which is in range; for 150 and 300 people it gives more. The proposed correction: **a reserve of at least 18,000 L for any settlement with a barn or a hay store, and the per-capita figure only above that** (C-A06-34).

**A 3 m × 3 m × 1.2 m tank** holds 10.8 m³ = 10,800 L (confirmed). Two tanks 21,600 L; three 32,400 L. The tanks are good for summer only (§9.4).

**Barrels.** A 200 L barrel at 100 L/min gives 2 minutes of water. Plan A has 2 groups, so 2 barrels per group plus hall, smithy and barn: 7 barrels, 1,400 L, 14 minutes of brigade flow. **Barrels are the first response and the pond or cistern is the fire.** (C-A06-35.)

### 9.4 Will the water be liquid? Barrels, tanks and buried cisterns in winter
**Barrel freezing (lumped model, ASSUMED).** Barrel 0.56 m diameter, 0.88 m high, surface 2.04 m². Energy to freeze 200 L from 4 °C: 200 × 4,186 × 4 + 200 × 334,000 = 70.1 MJ. Loss P = U A ΔT with U = 25 W/m²K for a bare steel barrel in wind, 8 W/m²K in calm air.
| Case | ΔT 20 K | ΔT 30 K |
|---|---|---|
| bare, wind (U 25) | 19 h | 12.7 h |
| bare, calm (U 8) | 60 h | 40 h |
| 10 cm straw wrap (R 1.7) | 34 d | 23 d |
| 20 cm straw wrap (R 3.4) | 67 d | 45 d |
A bare barrel at −30 °C in wind is a block of ice in about 13 hours; with 10 cm of dry straw it takes more than three weeks. The lid ice must be broken; the straw must be kept dry (a damp wrap loses much of its resistance).

**Surface tank.** Stefan ice growth h = √(2 k FDD × 86,400 / (ρ L)) with k = 2.2 W/mK, ρ = 917 kg/m³, L = 334 kJ/kg: 1.36 m of bare ice at 1,500 freezing-degree-days (consistent with A06 Ch4) and 1.58 m at 2,000 (FDD values ASSUMED). A snow cover reduces this by an assumed factor of 0.5–0.75: 0.68–1.02 m at 1,500. A 3 × 3 × 1.2 m tank **can freeze solid** and in a good snow year leaves only 0.2–0.5 m of water under the ice. It is **not** a winter fire reserve.

**Buried cistern.** Design: 3 m × 3 m × 2.5 m of water = 22.5 m³ = 22,500 L, top of the water 1.0 m below grade, so the pit is 3.5 m deep and about 45 m³ of excavation with the lining space. Lid: planks, 0.3 m of dry straw or shavings, 0.6 m of earth. The upper bound on ice forming under the lid, ignoring heat from the ground below, is E = FDD × 86,400 / R_lid divided by ρ L. With R_lid = 0.9 (0.9 m of frozen earth alone, ASSUMED k = 1.0 W/mK) the seasonal heat loss is 144 MJ/m², which would freeze 0.47 m; with 0.6 m earth + 0.3 m dry straw (R about 5.6) it is 23 MJ/m² and the skin is at most 0.08 m (0.10 m at 2,000 FDD). **An insulated, buried cistern stays liquid; an uninsulated one forms 0.5 m of ice.** The calculation ignores ground heat, so it is a safe upper bound, but it is not a field test.

Fill the cistern in autumn from a roof (clean, not tarred; A06 Ch4) or from the river; treat the water before drinking (A03). Keep the hatch closed and insulated, with a lifting hook and a bucket line.

### 9.5 The wildfire clock
**Formula.** Time to arrival t = d / R. The village needs a time budget:
T = t_gather + t_prepare + t_move + t_margin; distance needed D = R × T.
**Rates.** The original says a grass fire in strong wind can cover 1 km in 5–10 min: **12 and 6 km/h** (confirmed arithmetic). Gather: 10 min; prepare (fill barrels, wet roofs, move stock): 20 min; move to a refuge 500 m away at 3 km/h with children and a cart: 10 min (15 min at 2 km/h; the original does not give the walking distance); margin: 5 min. All ASSUMED, to be replaced by the village's own drill times.
| Fire distance (km) | Arrival at 6 km/h (min) | Arrival at 12 km/h (min) |
|---|---|---|
| 1 | 10 | 5 |
| 2 | 20 | 10 |
| 3 | 30 | 15 |
| 5 | 50 | 25 |
| 6 | 60 | 30 |
| 8 | 80 | 40 |
| 12 | 120 | 60 |
**Go now (10 + 15 + 5 = 30 min):** needs the front 3 km away at 6 km/h and 6 km away at 12 km/h. **Prepare, then go (10 + 20 + 15 + 5 = 50 min):** needs 5 km at 6 km/h and 10 km at 12 km/h.
**Comparison with the original flow chart.** The original says "within about 2 km upwind in strong wind: evacuate now; farther, wind uncertain: prepare, with a deadline of 30 minutes." At 12 km/h a front at 2 km arrives in 10 minutes, and a front at 3 km (the first "farther" case) in 15, so a 30-minute deadline cannot be met; the 2 km "go" radius leaves no margin to gather and move 50 people. **Proposed correction (C-A06-36): go now if the front is within 6 km upwind in strong wind; prepare-and-go only if it is more than 10 km away; plan on the table above; use the village's measured drill times.** The rates themselves are the original's and are not tested.

**Flame length (Byram, grass).** Fireline intensity I = H w R (H 18,000 kJ/kg, w fuel load kg/m², R speed in m/s); flame length L = 0.0775 I^0.46 (the form of this relation is recalled, not fetched; the numbers are screening values). With w = 0.3 kg/m² (cured prairie grass, ASSUMED) and R = 12 km/h (3.33 m/s): I = 18,000 kW/m and L = 7.0 m; at 6 km/h L = 5.1 m; at w = 0.5 and 12 km/h L = 8.9 m. The front passes a point in about 0.3–0.6 s per metre of flame depth.

**Radiant exposure from a wide front (emissive power E ASSUMED 30–60 kW/m², width 100 m, flame 7 m).** The radiant flux at ground level is 12.2 kW/m² at 5 m (E = 30) and 24 kW/m² at 5 m (E = 60); the distance at which a wall would reach 12.5 kW/m² is 4.7 m for E = 30 and 15 m for E = 60. For human exposure to 4 kW/m² (a figure recalled as a pain-threshold level, **source not fetched**), the distance is 24 m (E = 30) to 44 m (E = 60). **Meaning:** the 30 m building setback in the original covers radiation from a grass front; the 5–10 m bare strip alone does not (in the worst case it is at the edge of ignition for a wall), and **people need burned or bare ground to stand on, not "grass 20 m away"**.

### 9.6 House-to-house separation by radiation
**Method.** The radiant flux on a facing wall is q = E × F, where E = ε σ T⁴ (ε = 0.9) is the emissive power of the burning wall and F the view factor from the receiving point to the emitting rectangle. The view factor from a point on the axis to a rectangle a × b (corner under the point, distance c) is F = 1/(2π) [X/√(1+X²) · arctan(Y/√(1+X²)) + Y/√(1+Y²) · arctan(X/√(1+Y²))], X = a/c, Y = b/c; a rectangle centred on the axis is four such corner rectangles. The formula was checked against the known value 0.1998 for equal parallel unit squares at unit distance, and against a numerical integration of the point-to-rectangle case. Flux at the **centre** of the facing wall is the maximum.
**Inputs.** Emitting wall 8 m × 2.5 m fully involved; receiver at the centre of a parallel wall; emitter temperatures 1,000, 1,100, 1,200 K (E = 51, 75, 106 kW/m²; ASSUMED). Ignition flux 12.5 kW/m² for piloted ignition of wood, and 33.5 kW/m² for spontaneous ignition (search excerpt from a Lund University report, 1999; the 12.5 value is called "conservative" and "standard" in two excerpts, and a Springer review reports values near 28 kW/m² piloted for some woods, so the figure is a **screening value**, not a property).
**Results (kW/m², whole wall burning).**
| Separation | 1,000 K | 1,100 K | 1,200 K |
|---|---|---|---|
| 4 m | 12.4 | 18.1 | 25.7 |
| 6 m | 6.9 | 10.1 | 14.4 |
| 8 m | 4.3 | 6.3 | 9.0 |
| 10 m | 2.9 | 4.3 | 6.0 |
| 12 m | 2.1 | 3.1 | 4.3 |
| 15 m | 1.4 | 2.0 | 2.8 |
Distance at which 12.5 kW/m² is reached: 4.0 m, 5.2 m and 6.5 m at 1,000, 1,100 and 1,200 K. A 12 m wall adds distance; a high gable of 8 × 4 m adds further (script §4).
**Result for the original rule.** The 6 m separation **holds against radiation alone at 1,100 K (10.1 kW/m²) but fails at 1,200 K (14.4 kW/m²)**: it is **marginal**, not generous. 8 m is below 12.5 kW/m² even at 1,200 K (9.0). If only the window openings burn (taken as 15 % of the wall, ASSUMED), the 12.5 kW/m² distance is inside 1.5 m, so early ignition at 6 m is almost always by **embers and flame touching eaves**, not radiation. Radiation is only the dominant risk when the whole wall is burning, which is also when the house is lost. **Proposed correction (C-A06-37): keep the original 6 m only with non-combustible walls and roofs and no woodpile between; use 8 m otherwise; keep 10 m for thatch and shakes (ember throw).** The calculation does not cover wind tilt, embers, roofs, or sparks from chimneys.

### 9.7 Fire-break ring and village plan geometry
**Assumptions.** 800 m² of gross ground per house including garden and lane share (ASSUMED). Core radius r₀ = √(N_h × 800 / π). Ring inner edge at r₀ + 30 m; bare strip 8 m wide; mown strip 25 m outside it.
| Plan | Houses | People | Core r₀ | Ring inner | Bare strip | Perimeter | Mown strip |
|---|---|---|---|---|---|---|---|
| A | 11 | 50 | 52.9 m | 82.9 m | 0.44 ha | 546 m | 1.62 ha |
| B | 32 | 150 | 90.3 m | 120.3 m | 0.62 ha | 781 m | 2.21 ha |
| C | 65 | 300 | 128.7 m* | 158.7 m* | 0.82 ha* | 1,022 m* | 2.81 ha* |
(*Plan C is one ring around 65 houses (5 people per house is not used: 300 / 65 is about 4.6). The original Plan C is three wards with 15–20 m fire lanes, which a single ring does not represent; read the row as an upper bound for the ring length and see §21.) Plan C labour: 2.0 team-days of ploughing and 14.1 person-days of mowing.
**Labour (ASSUMED rates).** One team ploughs 0.4 ha/day; a person scythes 0.2 ha/day. Plan A: 1.1 team-days of ploughing and 8.1 person-days of mowing per season. Plan B: 1.6 and 11.1. The bare strip regrows in a season; do it each spring and fall.
**Barrels.** Plan A: 2 per group × 2 groups + hall + smithy + barn = 7 barrels. Fire lane: a 1.5 m cart leaves 2.5 m of a 4 m lane.

## 10. Formulas in brief
- Seepage velocity v = K i / n; time t = L / v; log reduction = t / T90.
- Latrine volume V = N s f; trench length L = V / (w d).
- Brigade flow Q = bucket volume × 60 / s; reserve = house + barn + second house.
- Exposure demand q / (2,257 η) × 60 L/min per m² wetted.
- Stefan: h = √(2 k FDD × 86,400 / (ρ L)); lid ice = FDD × 86,400 / (R ρ L).
- Radiant flux q = ε σ T⁴ × F; corner view factor in §9.6.
- Wildfire distance D = R (t_gather + t_prepare + t_move + t_margin) / 60 with R in km/h and t in min.
- Byram: I = H w R; L = 0.0775 I^0.46.

## 11. Inspection and tests
Everything here is a proposal for the owner's records; none has been run (DECISION-002 sets the rule: nothing is "Physically tested" without a written record).
- **Seep test.** Time the fall of water in a 0.5 m hole at each site. Record fast, medium, slow.
- **Trench check.** Measure fill height monthly with the gauge pole; close at 0.5 m from the top.
- **Well test.** After any heavy rain or thaw, smell, look at and taste the water; treat and test it (A03).
- **Barrel and cistern check.** Look at every barrel monthly; in December check the cistern hatch weekly with a dip rod for ice.
- **Brigade drill twice a year** (original §13.3): time how long it takes to form a 25-person line to the well and to deliver 200 L. Compare with the 2 min per barrel figure. Record the time.
- **Evacuation drill.** Time the gather, prepare and move steps from the §9.5 table to the chosen refuge and replace the assumed times with measured ones.
- **Radiation spot check.** Place a thin wood strip at 6 and 8 m from a burning wall on a calm day in a controlled test (a burning shed already condemned), mark scorching, never in dry grass or wind. This is a proposal only and carries risk; use a fire service if one exists.

## 12. Failure modes
| Failure | Cause | Early sign | Consequence |
|---|---|---|---|
| Well contaminated | Latrine up-gradient or in gravel | Cloudy water, diarrhoea cluster | Outbreak |
| Trench overflows | Undersized or used beyond 0.5 m of the top | Flies, smell, seepage | Disease, reuse of the hole |
| Latrine floods | High water table | Water in the trench | Contaminated ground |
| Barrel frozen | No insulation | Ice in the morning | No first response |
| Surface pond frozen solid | 1.2 m deep and bare | Ice to the bottom | No fire reserve |
| Cistern empty | Not refilled | Low dip rod | No reserve |
| House ignites from neighbour | Separation under 6 m or embers | Scorched siding | Spread |
| Brigade falters | No practice, no rotation | Gaps in the line | Less than 100 L/min |
| Evacuation too late | Rule at 2 km | Smoke at the edge | Deaths |
| Refuge in grass | Wrong choice | Smoke, flame | Death |

## 13. Troubleshooting
| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| Latrine smells | Too few ashes, open lid | Cover and ash bin | Add ash, close lids |
| Well water tastes bad after rain | Surface water enters | Apron, curb, nearby waste | Raise curb, clay apron, move waste |
| Fill reaches the top early | s higher than planned | Measure fill and people | Lengthen trench, move field |
| Barrel lid frozen | Water splash | Ice | Break, add straw |
| Hall reserve low | Evaporation, leak, use | Dip rod | Refill, patch |
| Drill too slow | Line too short, buckets too few | Count | Add buckets, practise |
| Fire-break regrows | Season | Look in June | Re-hoe |
| Smoke at 20 km | Distant fire | Bearing | Prepare; watch |

## 14. Maintenance
- **Spring:** re-open the fire-break, check the cistern and barrels, inspect the well curb and apron, open a new latrine strip, test the bell.
- **Summer:** mow the mown strip, refill barrels weekly, inspect the roofs for needles and leaves.
- **Autumn:** dig the winter trench before the ground freezes, fill the cistern, wrap the barrels, stock the sand, repair roofs, redo the fire-break.
- **Winter:** check the cistern hatch weekly, brush snow from the hall roof, keep lanes clear, replace straw if damp, log every freezing night.
- **Records:** who dug which trench and when; the well log; the drill times; the barrel and cistern levels (original §14).

## 15. Resource use
- Plan A latrine: 5.4 m³ digging a year, 2–4 person-days.
- Plan A fire-break: 1.1 team-days plough + 8 person-days mowing per season (assumed).
- Buried cistern: about 45 m³ digging; at 1.5–3 m³ per person-day that is 15–30 person-days, plus lining and the lid; plan one dry autumn.
- Barrel wrap: 0.3 m³ of dry straw per barrel for 10 cm (assumed).
- Hand-wash water for 50 people: 50 L/day at 1 L per wash.
- Water for fire: 18,000–22,500 L held; refill after each use.
- Fuel for any prescribed work: none; do not burn the break.

## 16. Environmental limits
- Cold: barrels freeze in about 13 h bare at −30 °C; trenches and the ground freeze to 1.5–2 m; cisterns need a lid.
- Spring thaw: high water tables rise; trenches may flood; check before opening.
- Wind: strong northwest wind turns sparks into embers; a grass front may run at 12 km/h.
- Smoke: refuge by water with a wet cloth; a vehicle only on bare ground (original §6.6).
- Soil: gravel and fractured rock defeat distance rules; clay cracks.
- Dry years: fire danger starts in March; dead grass carries the spring fire (original).
- Not covered: floods and storms (§9–§10 of the original); this chapter does not size a flood-proof site.

## 17. Risks
- **Disease (water, latrine).** Highest consequence. Mitigation: layout first, treat water, keep latrines downhill and down-gradient.
- **Burns, smoke and death in wildfire.** Mitigation: early go, rehearsed refuge, bare or burned ground.
- **Cave-in of trenches and cisterns.** Shore any hole deeper than 1.2 m; never work alone in a hole; keep spoil 0.6 m from the edge; plank lid on cisterns before anyone walks over them.
- **Drowning in the cistern.** Hatch with a lid and a hook; fence the dugout (A06 Ch4).
- **Fire-watch fatigue.** Rotate every 15 minutes in attack (original §8.5).
- **Fire drill injuries.** Practise with water, not fire.
- **Prescribed burning escape.** Do not burn the break (original §6.3).
- **Specialist review needed:** a public-health inspector for §9.1–§9.2, a fire service for §9.3–§9.6, an engineer for the cistern lid and cave-in precautions. None done.

## 18. Conditions
| Condition | Layout | Latrine | Fire water | Wildfire |
|---|---|---|---|---|
| **Standard** | Survey, 8 m house spacing, well at highest point | 0.8 × 1.5 m trench, five-year field, seat per 15–20, hand-wash | Insulated barrels + 22,500 L buried cistern | Ring: 8 m bare + 25 m mown; drills; go at 6 km |
| **Resource-constrained** | Cluster in groups, 6 m with non-combustible walls | One hole per household, new each season | Barrels in a shed, dugout summer, ice-cutting winter | West and northwest first; hoed strip at each house; table on the wall |
| **Emergency** | Whatever the ground gives, well uphill of waste | Slit trench, ash, replace daily | River, snow, soil, bucket line | Go now; crosswind; burned ground |
| **Last resort** | Move away from water | Cat-hole 30 m from water | Pull down and wet the neighbours | Water or burned ground, wet wool, face down |

## 19. Cross-references
- Original Vol 6 Ch 6 §1–§6, §8, §13–§14; A06 Ch2 (excavation), Ch3 and Ch3B (roof, stove and chimney), Ch4 (wells, cisterns, Stefan ice), Ch5 (roads, lanes, ice crossing).
- A01 (bearings, shelter), A03 (water treatment, disease control, burns), A04 (cordage, iron tools), A10 (arithmetic cards).
- Vol 8 Ch 1 and 4 (roles, signals), Vol 5 Ch 6 (signalling).
- Registers: CORRECTION-REGISTER C-A06-31 to C-A06-38; VERIFICATION-REGISTER; ILLUSTRATION-REGISTER A06-P11 to A06-P14.

## 20. Sources and verification status
- **Calculations:** review/calc/a06_ch6_settlement_fire_calc.py with saved output review/calc/a06_ch6_settlement_fire_calc.out.txt; all assertions pass on the final run (the first run failed on three expectations of mine: the radiant 6 m result was reversed (the original 6 m is marginal, not inadequate), the Plan A strip area was 0.44 not 0.6 ha, and a population count; they were corrected, and the text above reports the computed results). Figure script review/calc/a06_ch6_make_figures.py.
- **Searched 2026-12-04 (search excerpts only; no page opened in full):** FireSmart Canada home-ignition zones 0–1.5 m non-combustible, 1.5–10 m, 10–30 m, 30–100 m (firesmartcanada.ca Home Ignition Zone poster; BCWS FireSmart manual excerpt); radiant ignition flux for wood, 12.5 kW/m² piloted and 33.5 kW/m² spontaneous (Lund University report "External fire spread to adjoining buildings", 1999; the Gerzhova et al. 2022 *Fire* paper calls 12.5 the commonly accepted Canadian value for facades; a Springer review reports higher values for some woods); latrine sludge accumulation 0.04 m³ per person per year for wet pits (WEDC annexe via the EU ECHO site), 0.02–0.09 in other sources, mean 0.042 (Nakuru study). The FireSmart zone radii match the original's zone system (1.5 m bare, 10, 30, 100 m); the original's "Zone 1 0–10 m" combines FireSmart's 0–1.5 and 1.5–10 zones.
- **ASSUMED and not verified:** all K, i, n and T90 values; the 4-log reduction target; sludge rate 0.06 and cover factor 1.2; 1.5 m clearance above the water table; seat ratio; walking, gathering and preparation times; ploughing and mowing rates; evaporation efficiency; emissive power of burning walls and grass flames; the human 4 kW/m² limit; Stefan snow factor; frozen-earth conductivity; straw conductivity 0.06 W/mK dry; 800 m² per house.
- **Not checked:** Alberta well, setback and private sewage regulations; Alberta wildfire and FireSmart text beyond the excerpts; any physical test of any rate here; flame behaviour in boreal forest, crown fire, spotting distance, ember accumulation; any chimney or spark-arrestor performance; flood sites; wind-tilted flame; roof ignition.
- **Verification label:** Draft; Calculation-checked by the author (script); Source-supported only at excerpt level for the three items above; not independently re-run; no physical test; Not specialist-reviewed (DECISION-002 priorities 1 water and 3 fire).
- **Findings for the correction register (all proposed, originals unchanged):** C-A06-31 and C-A06-32 well and latrine distance by ground (§9.1); C-A06-33 exposure protection volume (§9.3); C-A06-34 reserve floor with a barn; C-A06-35 barrels as first response (two minutes); C-A06-36 wildfire go-or-prepare distances; C-A06-37 house separation 6 m marginal, 8 m margin; C-A06-38 surface tank freezes solid and buried-cistern lid.
- **Confirmed, no correction:** 150–200 L/min from a bucket line; 4,500 L per house fire; 9,000–13,500 L per barn fire; 10,800 L in a 3 × 3 × 1.2 m tank; 1 km in 5–10 min equals 12–6 km/h; FireSmart zone distances; 6 m rule's order of magnitude.
- **Still to do for Ch6:** floods (original §9), winter storms (§10), repurposing buildings (§11), workshop and shared-building fire safety (§12), organisation, drills and mutual aid (§13), the checklists and one-page card with the corrected distances, and the Plan C ward calculation.

## 21. Notes carried forward
- The Plan C row in §9.7 is an upper bound using a single ring; the original describes wards separated by 15–20 m fire lanes. A ward-by-ward calculation (three rings of about 20 houses) is a next-run item. The script's first draft used 95 houses; it was corrected to 65 and the output re-saved.
- The seep test in §5 is a rough sorting aid only and does not replace a pumping test.
- Humidity and combustion-air inputs from A06 Ch3B were not repeated here.
