# A06 Ch4 supplement — Getting water, lifting it, storing it and keeping it from freezing: yield tests, pump sizing, weep holes, cisterns, dugouts, spillways and ditches
Additive draft. Extends original Vol 6 Ch 4 §1–§11 and Parts A–G of its Revision Pass 2 Addendum. Nothing in the original is replaced. Status: DRAFT, calculation-checked by the author only (review/calc/a06_ch4_water_systems_calc.py and .out.txt; 13 sections, every assertion passes). NOT ENGINEER-REVIEWED. NOT HYDROGEOLOGIST-REVIEWED. NOT SPECIALIST-REVIEWED. No pump, well, tank or dam has been built or tested. Strength, soil, ice, discharge-coefficient and leather values are ASSUMED planning values. No outside source was fetched this run: every "unverified" label below is real. Water-treatment and chlorine doses are NOT given here and are NOT changed; they stay in Vol 1 Ch 1 (dose change C-W04-1 is held for primary-source check, DECISION-002).

## 1. Purpose
Give a builder with a bucket, a cord and a pencil a way to (a) size a household and farm water supply and its storage, (b) test a well so that its yield is measured, not guessed, (c) choose a pump bore and handle from the depth, and know what the person at the handle is really lifting, (d) place a weep hole correctly and know what it costs, (e) size and check cisterns and tanks, including the case that kills them (an empty tank floating or a closed tank without air), (f) plan a dugout so that it still holds liquid water under winter ice, (g) size a spillway and a gravity ditch, and (h) lift a heavy well ring without a crane. It records where the original text is confirmed, where it is tight, and where it should carry an additive note (§20).

## 2. Principles
1. **Water is heavy.** 1 L = 1 kg; 1 m³ = 1 tonne. Every lifting, tank and dam question is a weight question. A column of water exerts pressure p = ρ g h (9.81 kPa per metre of depth).
2. **A well is a bucket with a leaky bottom.** Its yield is how fast the ground refills it as the level is pulled down. If inflow is roughly proportional to drawdown (q = c s; c is the specific capacity, L/min per metre of drawdown), then a bail test gives c, and recovery after bailing follows an exponential curve with time constant A/c, where A is the well's water-surface area. This is a simple model (ASSUMED), good for short tests in permeable ground, bad for tight till and for extrapolation (§10.2).
3. **Air pushes water up; the push is finite.** A suction pump can lift only as high as atmospheric pressure minus the water's vapour pressure allows: about 9 m in theory at Alberta elevations, 5–6 m in practice. Below that the pump must lift (cylinder in the water).
4. **A lift pump carries the weight of the whole column on the rod.** Rod load = bore area × depth to piston × water density. Bore, not depth alone, sets the effort; the handle ratio trades force for stroke.
5. **Pressure inside a round tank is carried as hoop tension.** Per metre of height, T = p r. This is why a wooden stave tank needs close hoops near the base and a round buried cistern needs no tension at all while the soil is pushing in.
6. **An empty buried tank is a boat.** Uplift = weight of displaced water; resistance = weight of the tank and the soil on it. Check it wherever the water table can reach the tank.
7. **Ice grows with the square root of cold.** Stefan's law h = √(2 k FDD / ρ L) (FDD = freezing degree-days, °C·days). Snow cover on the ice cuts the growth. The liquid left under the ice, not the pond depth, is the winter supply.
8. **Flow over a sill goes as H^1.5.** Doubling the depth over a spillway sill nearly triples the flow; the theoretical coefficient is 1.705, and real channels carry less.
9. **Failure points on a water system are the joints and the first night of frost.** Threads, leather, weep hole, pipe collar, pump head. Plan to inspect them, not hope.

## 3. Prerequisites
Vol 1 Ch 1 (sources, siting, sealing, disinfecting, treatment; the dose for well shock lives there). Original Vol 6 Ch 4 (read first). A06 Ch1 (rods, poles, bending checks, planning strengths Fb, E). A06 Ch2 (plumb line, water level, bucket test of fill mass, footing logic for a tripod). A05 steelyard/balance for weighing. A10 square-root and area cards (planned). A04 (clay, brick, lime pozzolan, leather) for the resource-constrained path.

## 4. Materials
- **Wells:** steel or plastic pipe 32–50 mm (drive point), 100–200 mm casing; concrete rings, brick, fieldstone or timber crib (original §3.1); washed gravel; clean clay.
- **Pump:** brass or bronze cylinder 38–63 mm bore (or a smooth-bored hardwood log); 4–5 mm vegetable-tanned leather; brass, bronze, hardwood or smooth-stone valves (no lead; Part A3); 10–12 mm iron rod or seasoned straight-grained spruce/tamarack 25 × 50 mm; threaded drop pipe, flax and tallow; hardwood handle.
- **Cisterns:** brick or stone, hydraulic lime or cement plaster, 1 binder : 2–3 sand (original value, unverified); clay for lining; staves and iron hoops; ferrocement mesh.
- **Earthworks:** clay-rich soil, sod, stone for spillways and facing.
- **Lifting:** poles for a tripod, rope, wooden or iron sheaves, a drum or windlass.
- **Test kit:** a bucket of known volume, knotted cord, string pendulum, notebook.

## 5. Tools and how to make them
- **Calibrated bucket.** Weigh the empty bucket and then filled to a mark on a verified steelyard (A05); 1 kg of water = 1 L. Scratch a line at each litre. Check by pouring a second known container.
- **Timer (no clock).** A string pendulum 0.994 m long (centre of stone to the pivot) swings once each 2.000 s (T = 2π√(L/g), calc §13); count swings, 900 = 30 minutes. Keep swings small (under about 15°). If any clock exists, check against it; a 1 % short string runs about 0.5 % fast.
- **Depth cord (well sounder).** A cord with a stone and a knot every 10 cm, soaked and stretched once so it does not creep; a bit of chalk or soft clay on the stone shows wet length. Check the cord against a rule at 1 m intervals.
- **Plumb line and water level.** As A06 Ch2.
- **Wooden tripod** (rings, pumps, pipe). Three poles 4 m long, small-end diameter 120 mm or more, lashed at the top with a long rope (turns, frapping turns, no knot taking the whole load) with the feet dug into the ground and tied together by a ground rope or sunk into stakes: the legs push outward 1.46 kN each at 590 kg × 1.5 (calc §6). 90 mm poles still have an Euler factor of 3.7 but little room for a bent or knotty pole: do not use them for rings.
- **Winch.** A hardwood drum 0.2 m across on a pole axle in two forked posts; crank arm 0.5 m; the ratio crank arm : drum radius is 5:1. With a two-part tackle (a moving sheave at the load) the total ratio is 10:1. Pin a pawl (a wooden or iron dog) into a ratchet of notches cut in a drum flange so a slip stops the load. Grease the axle with tallow.
- **Cup-leather mould.** A hardwood block with a bore-sized round plug and a matching socket; the leather is soaked, pressed between them and left to dry. (Template rule: original Part D.)
- **Pipe joints without a die stock.** Threading is a manufactured-tool step. If no die and taps exist, use flanged joints (a flat flange cut from sheet iron, a leather or rubber gasket, bolts through the flange) or a **wooden log pump** (original Part E), which has no threads. Test every joint with water before lowering it.

## 6. Substitutions
| Missing | Use | Limit |
|---|---|---|
| Steel pipe | Bored log or stave pipe (hoops), clay pipe for gravity only | A pressure pipe of wood must be hooped; test with water first; log pumps lift to 6–8 m by hand |
| Brass cylinder | Smooth iron pipe, bored hardwood, glazed clay (A04) with a leather piston | Wood and clay must stay wet; clay breaks with the shock of a rod |
| Leather | Hardwood plunger with a rag or rope packing (swells wet) | Leaks; lower flow; fine for a shallow well |
| Foot valve | Ball valve (brass, hardwood, stone) on a conical seat | Never lead (Part A3) |
| Concrete rings | Brick, fieldstone or timber crib (original §3.1) | Crib tamarack or spruce lasts longer than aspen |
| Cement | Hydraulic lime plus pozzolan (crushed brick), clay lining kept at least half full | Cure wet 7 days; rinse several times before drinking (pH, original §7.2) |
| Iron hoops | Split-willow or green-spruce-root hoops on a small stave tank | Weaker and short-lived: depth ≤ 1.2 m, check yearly |
| Tripod poles | A forked tree, a gin pole with guys, or a leaning pole with a counter-guy | A single pole needs two guys at least |
| Stopwatch | String pendulum | See §5 |

## 7. Steps and conditions
The original already gives the build methods for driven, hand-dug, augered, pump and cistern work. This chapter does not repeat them. The steps below are the **planning and verification** that go in front of them, set out by operating condition.

### 7.1 Standard condition (tools, labour and time; permanent supply)
1. **Size the demand** (§10.1). Write it in litres per day; add the peak (garden) and the storage days.
2. **Pick the method** with the original §1.2 table. Where the water table is under 5–6 m and the ground is sand, drive a point; deeper, auger or dig; stony till means cistern or dugout.
3. **Drill/dig and sound.** Record static level (cord, nearest 5 cm), date, weather, depth of water over the floor.
4. **Test the well** (§10.2, worksheet §11.1). Measure c and the recovery time; compute the planning yield. Repeat in late summer.
5. **Choose the pump.** Pick the bore from the depth in Table 3 (§10.4). Plan the handle at 50 × 90 mm hardwood or 3:1 for depth over 20 m (§10.5). Confirm the cylinder is 1 m or more under the lowest level ever seen.
6. **Place the weep hole** above the highest water level and 0.3 m below frost, use 2–3 mm, and count the lost flow (§10.6).
7. **Seal, apron, disinfect** (Vol 1 Ch 1 §1.9.4–1.9.5; doses not repeated here).
8. **Store.** Size the tank for 5–7 days of demand and the winter reserve (§10.8); build it round; check flotation (§10.9) and hoop tension (§10.10).
9. **Log.** Fill the well log and the pump record; date the first leather.

### 7.2 Resource-constrained condition (hand labour, little metal, no cement)
1. Use the **wooden log pump** (original Part E) for lifts to about 6 m, or a **windlass and bucket** with a covered, lockable lid for 6–20 m. Bucket and windlass have no leather and no weep hole; the cover is the freeze protection (original Part B).
2. Use **brick, fieldstone or crib linings**; put a clay seal on the top 3 m; use **hydraulic lime plus brick dust** for plaster.
3. Store in a **clay-lined pit** (original §7.2), kept at least half full, or in **barrels** brought inside in winter.
4. Plan labour, not machines: hand digging 1.5–3 m³ per person-day (360–720 person-days for the example dugout; §10.11); augering 3–10 m per person-day.
5. Work in the dry months; dig dugouts in late summer.

### 7.3 Emergency condition (first days: water is needed now and no new system can be built)
1. Use the order of the original Vol 1 Ch 1 first-72-hours routine: **stored water, then roof, snow and melt, then the best surface source treated, then a pit-seep**. (Treatment: Vol 1 Ch 1; not repeated.)
2. **Snow-melt for a household.** Each litre costs about 0.14 kg of dry wood in a 20 % stove (0.19 at 15 %, 0.10 at 30 %): 80 L/day is about 11.5 kg of wood a day (calc §8). Melt in a thaw, not in deep cold, and keep the stove for heat first.
3. **Roof catch.** 30 cm of new snow on 100 m² gives 3,000 L at best but expect 30–60 % (900–1,800 L). Collect only from clean, non-treated roofs.
4. **Dig a seep pit** 5–10 m from a creek or pond, 0.3–0.5 m below its low level (original §8.3 step 5); the soil filters but you must still treat the water.
5. **No one enters a well, pit or tank** to fetch something. Rope, hook, magnet on a cord, or leave it.

### 7.4 Last-resort condition (everything else has failed)
1. Ration by body need first: 2 L a day per adult is a short-term floor only (Vol 1 Ch 1; the survival ranges are there).
2. Water of doubtful quality is treated and boiled; stock may be sacrificed before people.
3. Move people to water rather than the reverse if a supply is not yet found: cold-weather moves need shelter first (A06 Ch3; A01).
4. Do not enter a closed cistern or a gas-smelling well for any reason.
5. Record what was drunk from where, for later health review.

## 8. Drawings
Plate **A06-P04** (development/illustrations/A06/A06-P04-piston-pump-and-well-section-20261203T230000Z.svg): lift-pump section with handle, head, drop pipe, rod, weep hole, cylinder, piston, foot valve; frost line at 2.4 m; weep-hole level 2.7 m; highest and lowest water levels. Plate **A06-P05** (A06-P05-dugout-section-ice-and-level-20261203T230000Z.svg): dugout section 6 × 6 m bottom, 3.5 m deep, 3:1 slopes, 1 m ice, liquid under the ice for three drawdown cases. Both are monochrome, not to scale, with dimensions and numbered parts, and were rendered and viewed. Original ASCII sketch of the pump (original §5.1) stays.

## 9. Measurements
| Quantity | Tool | Precision to aim for | Where recorded |
|---|---|---|---|
| Static level | knotted cord with stone | ±5 cm | well log |
| Bail volume | calibrated bucket | ±5 % | bail worksheet |
| Time | pendulum | ±2 % | bail worksheet |
| Drawdown at 30 min | cord | ±2 cm | worksheet |
| Recovery to 90 % | cord and pendulum | ±5 min | worksheet |
| Pump strokes | tally per minute | ±1 | pump record |
| Pump output | bucket and pendulum, 20 strokes | ±10 % | pump record |
| Tank level | graduated pole | ±1 cm | tank log |
| Ice thickness | chopped hole and a rule | ±2 cm | pond log |
| Ditch slope | water level and rule | 1 cm in 10 m | ditch log |

## 10. Formulas with worked examples
All numbers below are reproduced by review/calc/a06_ch4_water_systems_calc.py. Planning values marked **A** are assumed, not verified.

### 10.1 Demand and storage
Demand D = Σ(number × litres per day). Original §1.1 farm: 8 people × 20 + 4 cows × 60 + 2 horses × 40 + 30 hens × 0.3 = **489 L/day** (original 490). With the table limits (cow 40–80, horse 30–50, hen 0.2–0.3) the same farm needs **386–589 L/day**. Garden 500 m² × 3 L/m² = 1.5 m³/day; the peak is about **2.0 m³/day**. Storage = D × days: 5 days **2.45 m³**, 7 days **3.43 m³** (original 2.5–3.5). Peak 3 m³/day is 2.1 L/min round the clock or 6.2 L/min over 8 h of pumping.

### 10.2 Dug-well storage, bail test and recovery
Water surface area A = πD²/4. For D = 1.2 m: A = 1.131 m² = **1,131 L per metre of depth**; 2 m of water = 2,262 L (original 2,260). For D = 1.0 m: 785 L per metre (Part F.2).

**Bail test.** Bail at a steady rate Qb until the level holds (or 30 min). Drawdown at steady level s_ss. Then

- specific capacity c = Qb / s_ss (L/min per m);
- recovery after stopping: s(t) = s₀ exp(−c t / A_L), A_L in L per m (1,131 for a 1.2 m well); time to recover 90 %: **t₉₀ = 2.303 A_L / c**;
- planning yield (A): Q_plan = 0.5 × c × s_allow, where s_allow = (static water depth over the floor − 0.5 m reserve), **capped at twice the rate you actually tested**.

*Worked example.* 1.2 m well, 2.0 m of water. Bail 10 L/min; level steadies 0.5 m below static. c = 10 / 0.5 = **20 L/min per m**. t₉₀ = 2.303 × 1,131 / 20 = **130 min**. s_allow = 2.0 − 0.5 = 1.5 m; 0.5 × 20 × 1.5 = 15 L/min; the cap is 2 × 10 = 20; so Q_plan = **15 L/min** (21.6 m³/day, which is large; ask first whether the dry-year static is as deep).

*Finding.* The original Part F.1 says a well recovering in under 2 hours is good for a household. That test depends on the well diameter: the same ground that takes **130 min** in a 1.2 m well takes **2 min** in a 150 mm bore (A_L 17.7). To be under 2 hours the 1.2 m well needs c ≥ **21.7 L/min per m**; the 150 mm bore needs only 0.34. Use **c (L/min per metre), not the time**, to compare wells, and note the well diameter on the worksheet (C-A06-10).

*Limits.* The linear model is ASSUMED. It holds for short tests in sand and gravel; it fails in tight till (recovery slows as the level approaches static) and it cannot see a dry year. Repeat in late summer; never promise more than twice the tested rate. A 40 L/min bailer pulls 1.5 m (1,696 L) from this well in 42 minutes with inflow ignored, so a bailing crew can drain a weak well faster than it refills (original §3.2).

### 10.3 Suction lift against elevation
Atmospheric pressure (standard atmosphere, ASSUMED to follow the standard formula) p(h) = 101.325 (1 − 2.25577 × 10⁻⁵ h)^5.25588 kPa. Theoretical lift = (p − p_v) / (ρ g), p_v = saturated vapour pressure of the water (0.813 kPa at 4 °C, 2.339 at 20 °C, 4.246 at 30 °C; values from memory, unverified).

| Elevation | p (kPa) | Lift at 4 °C | 20 °C | 30 °C |
|---|---|---|---|---|
| 0 m | 101.33 | 10.25 m | 10.09 m | 9.90 m |
| 650 m | 93.76 | 9.47 m | 9.32 m | 9.12 m |
| 1,000 m | 89.87 | 9.08 m | 8.92 m | 8.73 m |

So the original "theory about 9 m" is confirmed at 650–1,000 m. Warm water lifts less; every 100 m of elevation costs about 0.9 m of theoretical lift (the calc prints the exact figure). The practical limit, 5–6 m, is 54–64 % of theory at 650 m; the remainder goes to valve and pipe loss, air leaks and margin. **Plan any pump that must work from a standing surface at 5 m or less; put the cylinder in the water for anything deeper.** (The practical 5–6 m is the original's working rule, not verified here.)

### 10.4 Piston pump: rod load, flow, effort, labour
Rod load (kg) = bore area (cm²) × depth to piston (m) × 0.1. Flow (L/min) = bore area (cm²) × stroke (cm) × strokes/min × 0.8 / 1,000. Hydraulic power = ρ g Q H.

| Bore | Depth | Rod load, water only | +20 % friction | Hand pull at 2:1 | Flow (20 cm stroke, 30/min, 80 %) | Hydraulic power |
|---|---|---|---|---|---|---|
| 63 mm | 8 m | 24.9 kg | 29.9 kg | 15.0 kgf (147 N) | 15.0 L/min | 19.6 W |
| 50 mm | 15 m | 29.5 kg | 35.3 kg | 17.7 kgf (173 N) | 9.4 L/min | 23.1 W |
| 40 mm | 25 m | 31.4 kg | 37.7 kg | 18.8 kgf (185 N) | 6.0 L/min | 24.6 W |
| 38 mm | 30 m | 34.0 kg | 40.8 kg | 20.4 kgf (200 N) | 5.4 L/min | 26.7 W |

All four original loads and flows reproduce (25/30/31/34 kg; 15/9/6/5 L/min). One note: the "10–15 m" row's 30 kg is at 15 m (the bottom of that band); at 10 m the 50 mm pump carries 19.6 kg. The original's "about 30 kg at the rod, 15 kg at the handle" is the water only; with 10–20 % friction the hand pull is **15–20 kgf**, reaching 20 kgf for the deepest row (C-A06-15, a note, not a change of design).

*Labour.* 490 L/day from 15 m with the 50 mm pump = 490 / 9.4 = **52 minutes** of steady pumping, about **1,560 strokes**. The peak of 3 m³/day needs **5.3 hours** of pumping: more than one person; use two pumps, a windmill or a shallower, larger-bore pump. The work done is small (490 L × 15 m is 72 kJ, 20 Wh; double it for 50 % efficiency). The cost of hand pumping is time and repetitive strain, not energy.

### 10.5 Handle and rod strength
A 2:1 lever with the pivot 0.4 m from the rod end on a 1.2 m handle, for the deepest row (34 kg water, +20 %, and a **2× factor for jerks and the piston dropping** (A)): rod force **800 N**; moment at the pivot 320 N·m. For a **40 × 70 mm hardwood** handle with a 20 mm pivot-bolt hole: net S = 31,905 mm³, **net bending stress 10.0 MPa**. That is at the top of any working range for hardwood (A: 8–12 MPa), so **40 × 70 is marginal; use 50 × 90 mm (net 4.8 MPa)**. Bolt bearing at 40 mm thickness: 1.5 MPa, fine. A 12 mm iron rod in tension: 7.1 MPa (area 113 mm²); a 25 × 50 mm wooden rod along the grain: 0.64 MPa. Rod weight 12 mm steel: 0.89 kg/m (original 0.9). The rod is not the limit; the handle, the pivot and the **couplings between rod sections** are. Test each coupling to 2× the rod force (§11).

### 10.6 The weep hole costs water
Orifice flow Q = C_d a √(2 g h), C_d = 0.6 (A, sharp-edged), a = hole area, h = head over the hole. A 3 mm hole 2.7 m below ground, spout 0.8 m above ground: h = 3.5 m. Leak = **0.035 L/s = 2.1 L/min** while the pipe is full. Against pump output while pumping: 63 mm **14 %**, 50 mm **22 %**, 40 mm **35 %**, 38 mm **39 %**. A 2 mm hole leaks 0.94 L/min (44 % as much). A 50 mm column above the hole holds 6.9 L and drains in 3.3 min. The original says it "wastes a little water on each stroke". At small bores it is a third of the output. Use **2 mm for 40 mm and smaller bores**, 3 mm for 50–63 mm (the original's maximum), and note it in the pump record (C-A06-11). A weep hole **below the water level just leaks** and drains nothing; it must sit above the highest water level the well ever reaches (Part A1). If the water is shallower than 2.7 m, use Part B (insulated well house; priming and emptying the pipe each evening).

### 10.7 Lifting a well ring and the tripod
Ring weight = π/4 (D_o² − D_i²) × height × 2,400 kg/m³ (A). For 0.6 m tall rings: 1.0 m ID with 75 mm wall **365 kg**; 1.1 m ID 100 mm wall **543 kg**; 1.2 m ID 100 mm wall **588 kg**; 1.2 ID 75 mm **433 kg**. The original's 450–550 kg sits inside a real range of **365–590 kg** (C-A06-13).
Design load: 590 kg × 1.5 dynamic = **8.7 kN**. Tripod with 4 m legs and a 1.8 m footprint radius: axial per leg = W/(3 cos θ) = **3.24 kN**; horizontal push at each foot **1.46 kN**. A 120 mm small-end spruce pole, pinned, E = 6,000 MPa (A): Euler load **37.7 kN**, factor 11.6 (the calc also checks 90 mm: 3.7). The poles are not the limit; the lashings, the ground and the rope are.
Winch effort: three people at 250 N each (about 25 kgf) lift 590 kgf statically with a required ratio of 7.7:1; allow 25 % friction → 9.6:1. A 5:1 crank/drum and a 2-part tackle give 10:1: just enough. Use a **4-part tackle** if available. Stop at once if a leg shifts or a lash slips; the person standing beside the load is the one at risk, not the winch operator.

### 10.8 Roof catch and cistern sizing
Roof yield = area × rain × 0.8. 100 m² × 450 mm × 0.8 = **36.0 m³/yr** (99 L/day). Ice-free 60–70 % = **21.6–25.2 m³** (original 22–25). A household of 5 at 20 L/person/day needs 36.5 m³ a year; the ice-free roof supply meets **64 %**. The winter reserve 5 × 100 L × 150 d = **15 m³**, which fits the 17.7 m³ cistern (3.0 m dia × 2.5 m deep); autumn fill from roof at 65 % is 23.4 m³. Volumes: 2.5 m × 2.5 m round **12.3 m³** (original 12); 3.0 × 2.5 **17.7 m³** (original 18); 3 × 3 × 2 m box **18 m³**; ferrocement 2 m × 2 m **6.28 m³** (original 6).

### 10.9 Flotation of an empty buried tank
Uplift U = ρ g V_displaced (water table at ground surface, the worst case); resistance W = walls + floor + cover + soil over it (soil friction ignored). *Worked example* (walls 0.22 m brick at 1,800 kg/m³, floor 0.25 m, 150 mm roof slab, 1 m of soil, all A): outside diameter 2.94 m; displaced volume 18.7 m³; **U = 183 kN**; walls 83 + floor 30 + cover 24 + soil 120 = **257 kN**; factor **1.40**. Without the soil cover the factor is **0.75: it floats**. Keep a factor of at least 1.2 for any tank where the water table can reach it, and do not empty such a tank in a wet spring (C-A06-14: the original has no flotation warning).

### 10.10 Tank structure
Hoop tension per metre of height at depth z: T = ρ g z r. **Stave tank** 3.0 m dia × 2.0 m: base pressure 19.6 kPa; T = **29.4 kN/m**. Hoops of 25 × 5 mm iron strap (A: working 60–90 MPa; net section after an 8 mm bolt hole) at 0.15 m spacing at the base: 4.4 kN each, 52 MPa net; at 0.2 m: 5.9 kN, **69 MPa net**; at 0.3 m: 8.8 kN, 104 MPa net — too high. So **hoops no more than 0.2 m apart in the bottom 0.5 m, wider above.** **Ferrocement** 2 m × 2 m: base T = 19.6 kN/m of height; mesh steel at 100 MPa (A) = 196 mm² per metre of height at the base. **Buried round brick cistern**, empty, 2.5 m deep: soil pressure at the base 22.5 kPa (K₀ = 0.5, γ = 18 kN/m³; A); hoop compression 28.1 kN/m; stress in 220 mm brick **0.13 MPa** (lime-mortar brick compressive strength 1–2 MPa, A). Full: water 24.5 kPa against soil 22.5 kPa: net outward 2 kPa; do not count on the soil for tension in a dry year. A round shape is why a brick cistern works; keep it round.

### 10.11 Dugout, ice and what is left to drink
Exact volume of a square frustum: V = d/3 (A_top + A_bot + √(A_top A_bot)); equal to the original's prismoidal formula for this shape. 6 × 6 m bottom, 3.5 m deep, 3:1: top 27 m, A_top 729 m², **V = 1,081.5 m³** (original ~1,080). Evaporation 0.6/0.7/0.8 m/yr × 729 m² = **437/510/583 m³/yr** (original 500). Labour by hand 1.5–3 m³/person-day = **360–721 person-days** (original 400–700); with a team and fresno 30–60 m³/team-day = **18–36 team-days** (original 20–35).
**Ice.** Stefan (bare clear ice; k 2.2 W/mK, ρ 917, L 334 kJ/kg; unverified constants): FDD 1,200: 1.22 m; 1,500: 1.36 m; 1,800: 1.49 m; 2,200: 1.65 m. Snow cover reduces growth; ×0.5–0.75 (A) gives 0.6–1.2 m, which is consistent with the original's 0.6–1 m. **FDD for the site is not known; measure the winter's ice, do not assume.**
**Liquid under 1 m of ice** (calc §9): full pond (3.5 m) 2.5 m of liquid = **502 m³**; drawn down 0.7 m (evaporation) 1.8 m = **251 m³**; drawn down 1.5 m 1.0 m = **84 m³**. A 2 m dugout with 1.8 m of water has 0.8 m under 1 m of ice = **58 m³**; the original's "freeze nearly solid" is confirmed. **The September level, not the spring level, is what the ice sits on.** A catchment of 10–20 × the pond area is 7,290–14,580 m²; 50 mm of runoff at 30 % from 10 ha is 1,500 m³ (139 % of the pond); so a wet spring overfills it and a dry one gives much less.

### 10.12 Spillway and ditch
Broad-crested weir Q = C L H^1.5 with the ideal C = (2/3)^1.5 √g = **1.705** (the original's 1.7). Real channels, grass, bends and a rough sill lose some; planning with a discharge coefficient of 0.85 (A, range 0.85–0.95) gives C = 1.45 and **cuts the table values by 15 %**: 3 m × 0.3 m: 0.71 m³/s (ideal 0.84); 3 m × 0.5 m: 1.54 (1.80); 6 m × 0.3 m: 1.43 (1.68); 6 m × 0.5 m: 3.08 (3.61). Flood Q = 3 m³/s at H = 0.3 m: **L = 12.6 m** with C = 1.45 versus 10.7 m ideal (the same planning figure as correction C-A05-1, "ideal weir formula, not dam-safety reviewed"). Critical velocity over the sill v = √(g · 2H/3): **1.40 m/s at 0.3 m**, **1.81 m/s at 0.5 m**, so a 0.5 m depth is already near the top of the original's 1–2 m/s scour limit for good sod; line the exit. Flood estimate from a spring flow of 0.2 m³/s × 5–10 = 1.0–2.0 m³/s (original method).
**Ditch.** Manning, b = 0.3 m, side slope 1.5:1, n = 0.03: all nine capacity cells and all three velocities in the original table reproduce to within 3 % (17.1/24.2/29.7; 30.3/42.9/52.6; 70.7/100.0/122.5 L/s; V 0.31/0.36/0.44 m/s at 0.2 %). A weedy ditch with n = 0.04–0.05 (A) carries 60–75 %. 1 L/s = 86.4 m³/day = 8.64 mm/day on 1 ha; 20 L/s at 50 mm waters 3.46 ha/day (original 3.5), 2.4 ha/day if 30 % seeps away.

### 10.13 Cistern wash
Original Part G: a 3 × 3 × 2 m cistern has 33 m² of wall and floor; 10 L of 0.1 % solution (20 mL of 5 % bleach per litre = 1.0 g available chlorine per litre = 1,000 mg/L) is 303 mL/m² and needs **0.2 L of bleach** — confirmed. This is a *wash*, not a shock dose; no shock dose is given or changed here.

## 11. Inspection and tests
1. **Bail test worksheet.** Add to the original F.1: well diameter, c = Qb / s_ss, t₉₀, planning yield by §10.2, and the date and season.
2. **Pump leak-down test.** Fill the pipe with the weep hole plugged; stop; watch the water at the spout for 10 min. Level that falls is a leak at a valve or joint; a rise needs no action.
3. **Coupling proof test.** For each rod joint: hang a weight of 2 × the rod force from it for 5 min (a lever proof-tester from A06 Ch3 can do this); look for opening of the joint.
4. **Strike test of a wooden handle or rod.** Tap with a mallet: a dull note means decay.
5. **Tank fill test.** Fill to the overflow, mark the level at dusk and at dawn for 7 days; fall beyond evaporation (about 3–5 mm a day open) is a leak.
6. **Lift test.** Lift a bucket of stones of the ring's weight 0.1 m, hold 5 minutes: poles, lashings and ground.
7. **Smoke/taste.** After lime or cement work, fill, soak, empty and re-fill 2–3 times before drinking (original §7.2).
8. **Ice log.** Chop a hole weekly after freeze-up; record thickness and water depth under it.

All pass/fail points above are planning checks, not accredited tests; results are recorded as the author's, in the verification register, as Physically tested only when the owner records them (DECISION-002).

## 12. Failure modes
| Failure | Cause | Early sign | Consequence |
|---|---|---|---|
| Pump loses prime, no water | Cylinder above the dry-year level; cracked leather; air leak | Fewer strokes bring water each day | No supply in the dry months |
| Frozen pipe splits | No weep hole, hole below water, or hole blocked | Cold, no flow | Cracked drop pipe; pull the pump to repair |
| Weep hole starves the pump | Hole too large for the bore | Output falls as the pump is worked | 15–40 % of output wasted at small bores |
| Handle or pivot breaks | 40 × 70 handle under shock; weak pivot | Cracks at the bolt | Piston drops; rod and leather damaged |
| Ring or tripod fails | Leg kicked out; lash slips; pole knot | Creaking, a leg spread | Crushed digger; destroyed well |
| Well cave-in | No lining; wet sand | Dribbling soil; cracks round the pit | Entrapment (original §3.2) |
| Bad air | CO₂, methane, H₂S in the pit | Headache, yawning | Collapse of the digger; second victim |
| Tank floats | Empty in a wet spring | Cracks, tilted lid | Tank destroyed |
| Hoop slips or fails | Hoops too far apart at the base | Seeps and bulge at the lowest staves | Burst |
| Dugout freezes solid | Level fell before freeze-up | Ice reaches the bottom | No stock water; dig-out in March |
| Spillway too small | Ideal coefficient used; flood unknown | Water over the dam crest | Dam failure; flood downstream |
| Ditch silts or erodes | Slope outside 0.1–0.5 % | Weeds, bank scour | Wasted water |
| Lead contamination | Lead ball, solder or pipe | None | Chronic poisoning; infants first |

## 13. Troubleshooting
| Symptom | Check first | Then | If still unsolved |
|---|---|---|---|
| Pump gives air only | Prime with a cup; foot valve under water? | Leather and flap valve; thread seals; plug the weep hole to test | Pull the pump (tripod, 3+ people) |
| Water slow to appear | Weep hole too big | Cup leather worn; cylinder bore scored | Re-leather or re-bore |
| Pump heavy to work | Handle ratio; bore; sand in cylinder | Piston too tight; foot valve stuck | Change the ratio (3:1) or lift the pump to clean |
| Pump frozen | Weep hole blocked | Thaw with warm water, never flame | Do not hammer |
| Well drawn dry in a day | Test c again; dry-year level | Reduce draw to Q_plan; store | Add storage; deepen 0.5 m at a time |
| Tank smells | Sediment, dead animal | Clean (original Part G) | Shock only if foul (Vol 1 Ch 1) |
| Tank weeps | New lime or cement | Re-plaster, cure wet | Line with clay and keep half full |
| Dugout muddy | Stock access; no trap | Fence; sediment trap | Seepage well (original §8.3 5) |
| Spillway scours | Velocity above 1.5 m/s | Sod or stone lining | Widen |

## 14. Maintenance
Per use: look at the spout flow; keep the head greased with tallow in summer and light oil in winter. Monthly in service: strokes to prime, output per 20 strokes. Each autumn: drain hoses and ditches; check the weep hole (a pin); box and straw the head; clear gutters and downpipes; empty the tank for ice melt before April; fence and spillway walk. Each spring after melt: walk dams and ditches; look for wet spots; test the water. Every 1–3 years (original, unverified): new cup leathers. Every 5 years or when the log shows trouble: pull and inspect the pump. Spares: 3 cup leathers, 2 flap valves, 2 balls, 1 stuffing-box ring, flax, tallow, 2 m of rod, 2 spare couplings, a spare handle bolt.

## 15. Resource use
Labour: well digging and augering rates as original; a dugout of 1,081 m³ is 360–721 person-days by hand. Pumping 490 L/day from 15 m is 52 min a day. Wood for melting snow: about 0.14 kg/L. Bleach: 0.2 L for a 33 m² wash. Leather: about 1 cup leather per pump per 1–3 years. Iron: one hoop of 25 × 5 mm strap per 0.2 m of height in the bottom 0.5 m of a 3 m stave tank (§10.10); about 0.9 kg of 12 mm rod per metre of depth. Time: the real constraint on a hand pump is the 52 minutes a day (and the 5.3 hours at peak), more than the energy.

## 16. Environmental limits
Frost depth 1.5–2.5 m (use 2.4 m for what you cannot lose, original). Ice 0.6–1.0 m on dugouts with snow cover; the bare-ice limit is 1.2–1.65 m for 1,200–2,200 °C·days. Suction practical 5–6 m. Wells in till yield little; glacial sand and gravel in valleys hold the good water. Hard, sulphate- and nitrate-bearing groundwater (original §1.4). Spring melt in April sends the flood; summer gives drought. The water table can reach a buried tank in a wet spring.

## 17. Risks
Collapse, trapping, bad air and a second collapse (original §3.2: never work alone; no jumping in; no candle test). Closed tanks without oxygen. Crush injuries from rings and pumps; tripod failure. Handle or rod snap swinging fast: stand to the side. Drowning in ponds; thin ice; cold shock. Dam failure: do not build above houses or roads; no dam over 3 m (original). Wet lime and cement burn: gloves, goggles. Lead in old pipes, solders and balls: not for drinking. Bleach and acids: never together. The water-treatment risk itself (the right dose and contact time) is **not** changed here and is in Vol 1 Ch 1.

## 18. Cross-references
Vol 1 Ch 1 (sources, sealing, disinfection, treatment, first 72 hours). Vol 2 Ch 5 (stock water), Vol 2 Ch 6 (mulch, swales, shelterbelts). Vol 3 Ch 2 (latrines; spacing). Vol 4 Ch 3 (lime, pozzolan, cement, pottery), Ch 4 (leather), Ch 5 (rope). Vol 5 Ch 1 (weirs, ram, water wheel, windmill). A06 Ch1 (beam, rod and pole checks), A06 Ch2 (footing; fill-mass bucket test; water level), A06 Ch3 (lever proof-tester; winter room), A05 (steelyard), A10 (squares and roots). Registers: C-A06-10 to -15; C-W04-1 (Tier 2, held).

## 19. Sources and verification status
- **Original Vol 6 Ch 4** and its Revision Pass 2 Addendum: read in full for the sections cited; all page figures in this supplement are from it or are labelled.
- **Arithmetic:** reproduced by review/calc/a06_ch4_water_systems_calc.py (13 sections, saved .out.txt, exit 0). Four first-run expectations of mine failed and were fixed or recorded as findings, not hidden: the theoretical-lift bound (my range was wrong; the original's "about 9 m" holds), the handle stress (40 × 70 was marginal, not below 10 MPa), a ring-weight bound rounding, and two weep-hole wording figures (14–39 %, not 15–40 %).
- **Not verified, no outside source fetched this run:** standard-atmosphere formula and vapour-pressure table (from memory), Stefan constants, discharge coefficient 0.85–0.95, orifice C_d 0.6, concrete 2,400 kg/m³, brick 1,800 kg/m³, soil K₀ and γ, hardwood and iron working stresses, pump efficiency, all animal demand figures, leather life, bleach figures, the 1 binder : 2–3 sand rule, FDD for any Alberta site, the practical 5–6 m suction limit, Alberta frost depth and annual rain.
- **Verification label:** **Draft; Calculation-checked (author only).** Not Source-supported. No independent re-run, no physical test, no hydrogeologist or engineer review. Banner for every safety-critical page: **Not specialist-reviewed.** Review domain 1 (water) and 4 (structural) in DECISION-002.

## 20. Corrections proposed (additive; originals untouched)
| ID | Where | Original | Note |
|---|---|---|---|
| C-A06-10 | Vol06 Ch4 Part F.1 | "recovers in under 2 hours: good for a household" | The time depends on well diameter. 1.2 m well, c = 20 L/min/m: 130 min; 150 mm bore: 2 min. Use c = Qb/s_ss and record the diameter |
| C-A06-11 | Vol06 Ch4 §11.2 | weep hole 3 mm "wastes a little water" | 2.1 L/min = 14 % (63 mm) to 39 % (38 mm) of pump output; use 2 mm at 40 mm and smaller |
| C-A06-12 | Vol06 Ch4 §9.4 | Q = 1.7 L H^1.5 | 1.7 is the ideal coefficient; planning 1.45 cuts table values 15 %; 3 m³/s at 0.3 m needs 12.6 m (not 10.7 m). Same planning figure as C-A05-1 |
| C-A06-13 | Vol06 Ch4 §3.1 | ring about 450–550 kg | 365–590 kg across the stated sizes; 450–550 lies inside |
| C-A06-14 | Vol06 Ch4 §7.2 | no flotation warning | An empty buried tank with the water table at the surface floats unless weighed down: factor 0.75 without a soil cover, 1.40 with 1 m (example) |
| C-A06-15 | Vol06 Ch4 §5.2 | 10–15 m row load ~30 kg | 30 kg is the load at 15 m; at 10 m it is 19.6 kg; hand pull with friction 15–20 kgf; handle 40 × 70 mm marginal under shock, 50 × 90 mm advised |
