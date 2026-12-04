# Volume 5, Chapter 1 — Water Wheels, Windmills & Mechanical Power

*How To Rebuild Humanity — private reference. Pass 1 + Revision passes 1–3 (pass 3 trimmed and consolidated).*

**What this chapter gives you:** how to judge a stream or a windy ridge, size a water wheel or windmill, gear it to a millstone, saw or pump, and keep it running through a central-Alberta winter. It assumes **no electricity, no internet, no engineering degree**. Numbers are working rules, not laboratory values. Where a figure is uncertain it is marked **[verify]**: test it on a small model before you commit a season's labour.

**Why mechanical power matters.** Grinding grain on a hand quern yields roughly 2–4 kg of coarse flour per hour of hard work at best, and often less (Vol 9 Ch 5 §9.1 has the labour arithmetic). A small water-driven mill makes about 6–25 kg per hour while you do other things. A wheel that also saws planks, pumps water and works the forge bellows replaces dozens of workers. After the first two years, when stored fuel and salvage run low, this is the difference between a camp and a community.

**Related chapters:** grain → Vol 2 Ch 2, Ch 4; **milling at scale, grain storage → Vol 9 Ch 5 §8–9** (this chapter gives the power side; that one the grinding side at village scale); hand tools and timber → Vol 4 Ch 1; forge → Vol 4 Ch 2; clay, lime → Vol 4 Ch 3; leather belts → Vol 4 Ch 4; rope, pitch → Vol 4 Ch 5; **wells, hand pumps, rope pump, windmill-to-well hookup, irrigation → Vol 6 Ch 4**; mill buildings, roads, bridges → Vol 6 Ch 5; fuel → Vol 5 Ch 2; **electricity from a wheel → Vol 5 Ch 3**; engines → Vol 5 Ch 4; levers and gears theory → Vol 7 Ch 2; weather and ice → Vol 7 Ch 5; **metal gears, bearings, line shafts → Vol 9 Ch 2** (this chapter gives the wooden millwright version); salvage → Vol 9 Ch 6; cold-water first aid → Vol 1 Ch 4; wells vs latrines → Vol 3 Ch 2; troubleshooting → Vol 10 Ch 4.

---

## 1. Choosing your power source

| Source | Needs | Best for | Weak point in central Alberta |
|---|---|---|---|
| **Overshot / breastshot wheel** | Year-round stream, 1.5–6 m of fall | Milling, sawing, hammers, pumps | Winter ice; low late-winter flow |
| **Undershot / stream wheel** | Fast, deep stream, almost no fall | Big rivers where no dam is possible | Low efficiency; ice and floods |
| **Horizontal (Norse) wheel** | Steep small stream, 2–4 m of fall | Direct-drive small stone, no gears | Low output; needs steep, fast water |
| **Hydraulic ram** | Spring or stream with ≥ 0.5 m fall | Lifting water with no labour | Freezes if shallow |
| **Farm windmill (salvaged multi-blade)** | Open ground, steady wind | Pumping water | Needs a well; storm and ice damage |
| **Sail / post windmill** | Large carpentry project, steady wind | Milling where there is no stream | Huge labour; gusty prairie winds |

**Rule of thumb:** if you have a stream with year-round flow, use water. Water works at night and under the ice; wind does not. Use wind mainly for pumping, where "stops when the wind stops" costs little because a tank holds the water.

**Site-scoring shortcut (score each candidate 0–3; pick the highest, and walk away from anything under 12):**

| Factor | 0 | 3 |
|---|---|---|
| Low-season flow (March) | Dry or frozen to bed | ≥ 30 L/s and open |
| Usable head | < 1 m | 2–5 m in a short reach |
| Flood safety | Valley floor, ice-jam history | Bank 2+ m above flood mark |
| Foundation | Peat, loose sand | Rock or hard clay |
| Timber and stone within 2 km | None | Tamarack/spruce and granite boulders |
| Distance to people and fields | > 5 km | < 1 km, downstream of latrines and yards |

---

## 2. The power arithmetic (keep it simple)

**Water power (watts) ≈ 9.8 × flow (L/s) × head (m) × efficiency**

- **Head** = vertical drop (m) from the water surface above the wheel to the surface below it.
- **Efficiency:** overshot 0.60–0.75; breastshot 0.50–0.65; undershot 0.25–0.35; horizontal (Norse) 0.20–0.40 **[verify on your own wheel]**. Subtract about 15% more for gear and bearing losses to reach the millstone.
- 1 horsepower ≈ 750 W.

**Worked example (used throughout).** A creek carries 40 L/s with 3 m of fall. An overshot wheel at 0.65 gives 9.8 × 40 × 3 × 0.65 ≈ **760 W** (about 1 hp) at the wheel shaft; about 650 W reaches the stone.

**Wind power in the wind (watts) ≈ 0.6 × swept area (m²) × wind speed (m/s)³.** A rotor captures only 15–30% of that. Doubling wind speed gives **eight times** the power, so a ridge with slightly better wind is worth far more than a sheltered yard with a bigger rotor. Cold winter air is about 20% denser than summer air.

**Torque.** Torque (N·m) = power (W) ÷ shaft speed (rad/s); rad/s = rpm × 0.105. The example wheel at 8.8 rpm (0.92 rad/s) carries 760 ÷ 0.92 ≈ **830 N·m**, the same as an 85 kg weight hanging on a 1-m lever. Slow shafts carry huge twisting forces. Size axles, arms and the first gear for 2–3 times that, for spring flood or a jammed stone.

---

## 3. Site assessment for water power

### 3.1 When to survey
Survey **three times** if you can:
- **Mid-winter (January–February):** which stretches stay open? Water that runs ice-free at –25 °C is **spring-fed** and is gold: it keeps flowing when other creeks freeze to the bed. Mark open reaches and steaming springs.
- **Late winter (March):** lowest flow. This is your **design flow**.
- **Spring melt (April–May):** highest flow and ice breakup. This is what you must **survive**.

If you arrive in summer: look for debris lines, bank erosion, old beaver work, and ask anyone who knew the creek. Flood marks in trees (mud, scraped bark, trapped grass) show the high-water line.

### 3.2 Measuring flow (no instruments)
**Small stream (under ~100 L/s): bucket method.** Dam the creek temporarily with a board notch or pipe so all water leaves through one spout. Time how long a bucket of known volume takes to fill: L/s = litres ÷ seconds. Repeat three times and average.

**Larger stream: float method.**
1. Pick a straight 10 m reach with even flow.
2. Drop an orange or a half-filled corked bottle upstream; time it over the 10 m. Repeat 5 times. Velocity = 10 ÷ average seconds.
3. Measure width. Measure depth every 0.5 m across; average.
4. **Flow (m³/s) = width × average depth × velocity × 0.8** (surface water runs faster than the average).
5. Multiply by 1,000 for L/s.

### 3.3 Measuring head (fall)
- **Clear-hose level:** a long clear hose filled with water (no bubbles). Hold one end at the top of the fall and the other at the bottom; the difference in water levels is the height. Work downhill in steps and add them.
- **A-frame level:** a weighted string on an A-frame marks level on the crossbar; step downhill with a measuring stick.

Record **net head** after channel losses (allow 5–10%).

### 3.4 Site checklist
- [ ] Flow measured at lowest and highest times; low figure is the design number.
- [ ] Head measured; at least 1.5 m between weir and wheel for an overshot wheel.
- [ ] Stable rock or compacted clay for wheel foundation and dam ends.
- [ ] Flood line identified; **mill floor at least 0.5 m above the highest flood mark.**
- [ ] Ice-jam history asked about (the North Saskatchewan, Red Deer, Battle and other rivers jam suddenly and push ice through buildings).
- [ ] Access for hauling grain and logs in all seasons, including deep snow.
- [ ] Downstream neighbours considered; a failing dam can drown people.
- [ ] Site **downstream** of any latrine, midden or livestock yard? No: put the mill **upstream** of them, since the mill handles food and the creek is also drinking water (Vol 3 Ch 2).
- [ ] Spare rot-resistant timber nearby (tamarack, §5.1).
- [ ] Mid-winter open-water reaches noted (§3.1).

### 3.5 What central Alberta offers (and its limits)
Prairie and parkland creeks are shallow, slow and meandering; many run dry in late summer and freeze to the bed. Real head lies in **river-valley walls, coulees and the foothills**. In the **boreal north**, streams are steadier but slow, with muskeg banks that won't hold a dam (build on mineral soil). **Beaver ponds** hold 1–2 m of head: build a **spillway beside** the beaver dam, not through it. **Sloughs** have no head: use them only as wind-pumped storage. A creek that stops in a dry August will not run a mill that month; plan for it.

### 3.6 Low-head dams and weirs
Keep them small: **no more than about 1.5 m high.** A weir raises the pond, feeds a channel (the **headrace**), and spills floods over its top.

```
  Weir cross-section (not to scale)           flow →
                       ┌── abutment ≥ 0.5 m above spillway crest
   pond level ~~~~~~~~~~~~~~~┐
                             │ crest (spillway) 1.0–1.5 m above bed
              log-crib box,  ▼
              rock filled   ╱‾‾‾╲___ downstream face ~3:1 slope
   ───────────────────────╱   rock apron: big rocks, ≥ 2× height long
   bed rock / hard clay; key the crib 0.3 m into the bed
```

**Log-crib weir (step by step):**
1. Choose a rock-bottom or hard-clay reach; strip loose gravel.
2. Lay two parallel log walls 2–3 m apart across the creek, notched at the corners like a cabin; peg with hardwood pins.
3. Fill the box with fist- to head-size rock; cap with rock and gravel.
4. Slope the downstream face about 3:1; armour the base with large rocks.
5. Make the **spillway** the lowest and widest section so the highest flood goes **over** it, not around the ends. Abutments at least 0.5 m higher than the crest.
6. Fit a **sluice gate** (a board sliding in grooves) at the headrace entrance.
7. Put a **sloping bar rack** ahead of the gate, bars about 25 mm apart, sloped so you can rake it from the bank.
8. Add a **bypass (waste) gate** beside the headrace gate: in flood it dumps surplus water back to the creek, so the wheel and flume never see more than they can take.
9. Clay-puddle the upstream face and headrace banks (clay and lime: Vol 4 Ch 3).

**Sizing the spillway (rough):** a flood depth of 0.3 m over a crest passes about 0.5 m³/s per metre of crest width **[verify]**. If the spring flood might reach 3 m³/s, you need at least 6 m of crest. When in doubt, make it wider and lower.

**Common dam mistakes:** spillway too narrow or too high (breaches or floods around the end); no apron (scour undermines the dam); no gate; a dam built above people. **Don't build it above houses.**

**Never stand on or below a dam at spring melt.** Failure is sudden. Never wade in fast cold water (§12).

---

## 4. Water wheels

| Type | Head | Rim speed | Efficiency | Notes |
|---|---|---|---|---|
| **Overshot** (water enters from above) | 2–6 m | 1.0–1.5 m/s | 60–75% | Best if head allows |
| **High breastshot** (water enters near axle height) | 1–2.5 m | 1.0–1.5 m/s | 50–65% | Needs a close curved "breast" under the wheel |
| **Undershot** (flat paddles in the stream) | 0–1 m | 0.4–0.5 × water speed | 25–35% | Floating or fixed; easiest |
| **Horizontal / Norse** | 2–4 m | stone speed directly | 20–40% | No gears; small output |

### 4.1 Overshot wheel: step-by-step design
Example creek: **Q = 40 L/s (0.04 m³/s), gross head 3 m.**

1. **Diameter.** D ≈ head − 0.4 m (about 0.2 m for water entry, 0.2 m clearance above tailwater) → **D = 2.6 m.**
2. **Bucket depth** d ≈ D ÷ 12 → **0.22 m.**
3. **Rim speed** v = 1.2 m/s. Above ~2 m/s buckets throw water out.
4. **Rotation** = 60 × v ÷ (π × D) = 72 ÷ 8.2 ≈ **8.8 rpm.**
5. **Width** w ≈ 6 × Q ÷ (v × d) = 6 × 0.04 ÷ (1.2 × 0.22) ≈ **0.9 m.** Check: bucket cross-section ≈ 0.033 m² × 0.9 m = 30 L per bucket; buckets pass at 1.2 ÷ 0.25 ≈ 4.8 per second; 40 L/s ÷ 4.8 = 8.3 L, so each bucket is **about 28% full**, the traditional ¼–⅓. Minimum practical width about 0.3 m.
6. **Number of buckets** ≈ π × D ÷ spacing (spacing 0.25 m) → **~32.**
7. **Water jet speed** slightly faster than the rim, 1.3–1.5 m/s: needs only about v² ÷ 19.6 ≈ **0.1 m** of water depth above the flume opening.
8. **Power** ≈ 9.8 × 40 × 3 × 0.65 ≈ **760 W.**

```
  Overshot wheel profile (example)                    ← launder (flume)
                         ┌──────────┐ ← entry 10–15° before top
                    ╭────┴────╮
          ╱‾‾‾‾‾‾‾‾╱  D = 2.6 m ╲‾‾‾‾‾╲
         │    32 buckets, depth 0.22 m │   water side moves DOWN
          ╲_______╲   hub / axle  ╱______╱
                    ╰─────────╯
   tailwater ≈ 0.2 m below the lowest bucket (flood tailwater is higher: §4.2)
```

**Quick rule:** a wheel as wide as the flow needs and as slow as you can bear wastes the least water; the cost is more gearing.

### 4.2 Construction
**Materials**
- **Axle:** best a straight seasoned log 300–400 mm thick with iron end-hoops. A steel shaft works only if sized (§5.4); salvaged half-shafts (30–45 mm) are **too thin** for a wheel this size.
- **Arms:** two sets of 6–8 straight arms (80 × 100 mm) through the axle, mortises staggered.
- **Shrouds (side rims):** two circles of curved felloes joined with half-laps and pegged.
- **Buckets:** planks 25–40 mm thick set into shroud grooves; an angled "sole" plank and a radial back form a V that holds water to near the bottom.
- **Bearings:** §5.5.

**Steps**
1. Build the **rim circles** on a flat floor: scribe with string and a nail; cut felloes to the curve; half-lap, peg, strap with iron if you have it.
2. Fit arms to the axle; confirm concentric by spinning on temporary supports.
3. Fit buckets into shroud grooves; peg from outside.
4. Seal bucket joints with moss, tallow rags or pitch (Vol 4 Ch 5). Perfect watertightness is not needed, but leaks lose power.
5. Hang the wheel and **balance** it: let it turn slowly, mark where it stops, remove or add weight at the heavy side until it stops at random angles.
6. Build the **launder (flume)**: a wooden trough from the headrace ending in a gate-controlled opening that delivers water **10–15° before the top** on the descending side.
7. Build the **wheel pit** lined with logs or rock, clearing the wheel by ≥ 50 mm each side, deep enough that the wheel bottom clears the tailrace by ≥ 0.2 m in **low** water.
8. **Flood plan:** spring tailwater drowns the lower buckets. Either (a) be able to lift the wheel with a pair of screw jacks or wedges under the bearing blocks (0.3–0.5 m of travel), or (b) accept that the wheel stops in flood and **close the gate**. A drowned wheel under load can break.

**Weight and loads.** A wooden 2.6 m × 0.9 m wheel weighs roughly **600–1,000 kg** dry, 100–150 kg more with water in the buckets **[verify; weigh your timber]**. Each bearing takes half. Design both for ≥ 1,500 kg total.

**Commissioning test (do this before any load is connected):**
1. Open the gate a hand's width. The wheel should start and turn smoothly with no knock or wobble.
2. Watch the rim: buckets should fill at the top, hold water through the descent and empty near the bottom. If water leaves at 3 o'clock, the wheel is too fast or too full.
3. Time 10 turns; compare with the design rpm (±20% is fine).
4. Run an hour. Touch the bearings (back of the hand): warm is normal, too hot to hold is not. Grease and recheck.
5. Close the gate fully and confirm the wheel stops within a few turns. If it free-spins for minutes, add the brake (§6.4) **before** connecting gears.

**Common mistakes**
- Wheel too fast (rim over 2 m/s): water spills early, efficiency crashes.
- Water arriving dead on top, or too far past the top.
- Under-sized axle or arms: breaks under spring overload.
- Pit too shallow: tailwater drowns the bottom buckets.
- Untreated aspen or poplar: rots in 5–8 years.

### 4.3 Breastshot and undershot wheels
A **breastshot** wheel takes water at about axle height (1–2.5 m head). It is built like an overshot wheel, but a **close curved breast** holds the water against the buckets for a quarter turn; a loose breast wastes half the water.

**Dimensions (rules of thumb, [verify] on a model):**
1. **Diameter** D ≈ 2 × (head − 0.15 m); lowest point ~0.2 m above low tailwater.
2. **Buckets** 36–48, depth ≈ D ÷ 12, set **radially** with a short sole.
3. **Breast:** a curved floor of planks (or dressed stone set in clay) following the wheel from the entry point down about 90°, **clearance 20–30 mm**. Make a **template**: a board cut to the wheel's outer radius plus clearance, swung on the real axle centre, to scribe every breast rib.
4. **Entry:** water comes from a sluice gate that is **lifted**, not slid sideways, giving a sheet along the whole width at 1.0–1.5 m/s.
5. **Worked example:** Q = 80 L/s, head 1.8 m → D ≈ **3.3 m**; at 1.2 m/s → **6.9 rpm**; bucket depth 0.28 m; width ≈ 6 × 0.08 ÷ (1.2 × 0.28) ≈ **1.4 m**; power 9.8 × 80 × 1.8 × 0.55 ≈ **780 W**. Gearing to a stone about 22:1.
6. Breastshot wheels tolerate **rising tailwater** a little better than overshot wheels but still drown in flood: use the §4.2 flood plan.

An **undershot** wheel (flat paddles in a stream faster than 1.5 m/s) is simple but inefficient. A **floating boat mill** rises and falls with the river and must be **hauled out and tied down before freeze-up**.

### 4.4 Horizontal (Norse) wheel: the no-gear option
A small paddle wheel on a **vertical** shaft, with a steep narrow wooden chute (**penstock**) aiming a jet at the paddles. The shaft goes straight up through the bedstone and carries the runner stone: one turn of the wheel is one turn of the stone, so **no gears**. Needs **2–4 m of fall and about 20–40 L/s**. A 3 m jet leaves the chute at roughly √(2 × 9.8 × 3) ≈ 7.7 m/s, which is why a runner under 1 m across can spin at 100+ rpm without gearing. At 30 L/s, 3 m and 0.3 efficiency you get about **260 W**, enough for one small 0.6 m stone at roughly **3–5 kg of flour per hour** **[verify]**. Suited to foothill creeks, **not** flat prairie streams. Virtue: simple, cheap, almost no moving parts. Drawback: the stone speed follows the water, so a flood or a low creek changes your flour.

---

## 5. Materials, shafts and bearings

### 5.1 Wheel timber
- **Best in or near water:** **tamarack (larch)**, common in boreal bogs and wet parkland; **white spruce** is fair (moderately rot-resistant, light, easy to work). Bur oak is rare in Alberta.
- **Poor:** aspen, poplar, balsam poplar: rot fast; use only for temporary buckets.
- Keep timber **either wet or dry**, not alternating. Splash zones (rims, bucket edges) rot first.
- Cut in winter, stack with air gaps, dry at least one year for gear stock and axles; seal end grain with tallow or pitch.
- Life of a tamarack wheel: 15–30 years with maintenance **[verify]**.

**Hardwoods for cogs, pegs and bearings in Alberta:** **green ash** from old shelterbelts (good: tough, straight); **paper birch** (fair); **chokecherry and saskatoon** for small hard pegs and wedges; **bur oak** if you can find it. **Manitoba maple/box elder** is soft and **not** suitable. Test: hard, dense, straight-grained and dry.

### 5.2 Fastenings
Dry hardwood pegs (trenails) swell tight in wet wood. Iron nails rust and stain; use salvaged steel straps and bolts at the axle and replace them regularly.

### 5.3 Lubrication
Tallow with graphite or fine charcoal; salvaged grease if you have it. At –30 °C tallow stiffens: warm the bearing and mix tallow with rendered oil (e.g., 2 parts tallow : 1 part liquid oil) **[verify, untested here]**. Keep a stock of fat from autumn butchering (Vol 2 Ch 5).

### 5.4 Shaft sizing (rough rules)
Wheel shafts fail from **bending** (the wheel's weight) and from **twist** (the load). Check both; use the larger answer. For a **mild-steel round shaft**:

**Bending: diameter (mm) ≈ 10 × ∛(W × L)**, W = total load (kg), L = bearing span (m).
- Example: 1,000 kg across 1.0 m → **100 mm.** The same wheel with bearings 0.5 m apart → **~80 mm.**

**Twist: diameter (mm) ≈ 5.5 × ∛(T)**, T = design torque in N·m (use **3 × working torque**).
- Example: 3 × 830 = 2,490 N·m → ∛2490 = 13.6 → **~75 mm.**
- A salvaged **45 mm** shaft passes the twist check only to about **180 N·m working torque**, a quarter of the example wheel's. It suits a small, fast shaft (windmill, pump crank, lineshaft at 90 rpm), **not** the slow wheel shaft.
- For a **wooden** axle use ≥ 300 mm. Wood is far weaker per mm² than steel, so thick is right. Stagger the arm mortises or the log splits.
- These are conservative engineering estimates, not tested. **Err thick**, and never trust a shaft with a visible crack, forge weld, or sharp internal corner. **A mechanical reviewer should check §5.4 before anyone builds to it.**

### 5.5 Bearings (wheel and gear shafts)
Bearing pressure = load ÷ (journal diameter × length). Keep it under about **1 MPa** (10 kg per cm²) for greased wood or bronze at wheel speeds. Example: 750 kg on a 100 mm journal 150 mm long → 7,350 N ÷ 15,000 mm² ≈ **0.5 MPa**. Fine.

| Bearing | Making | Notes |
|---|---|---|
| **End-grain hardwood block** | Bore a block of ash/birch with the grain running **along** the shaft, soak in warm tallow, fit in a stout frame | Cheap, quiet; replace every few years; swells in wet |
| **Salvaged bronze/brass bushing** | Cut from machinery; clamp in a block | Best; Vol 9 Ch 2 Part 8 |
| **Stone bearing** | Hollow carved into hard granite, kept greased, with a wooden cap | Old mills; slow shafts only |

- Keep a **drip pot** or wick of oil/tallow above each bearing; wipe grit.
- Make bearing blocks **removable** so a worn one can be replaced without lifting the wheel.
- **Lead-based babbitt is toxic**: don't melt it indoors or breathe fumes (Vol 9 Ch 2).

---

## 6. Gearing: from slow wheel to fast millstone

A water wheel turns at **7–15 rpm**; a millstone wants **100–160 rpm**. The step-up is **10:1 to 20:1**, usually two stages.

### 6.1 Stone speed
A good rim speed for the stone is **6–9 m/s**. Stone rpm ≈ **140 ÷ D (m)**: a 0.9 m stone ~155 rpm; 1.2 m ~120 rpm. **[verify by trial: slow it until flour is cool and sweet, not hot]**

### 6.2 Gear ratio
Ratio = stone rpm ÷ wheel rpm = 150 ÷ 8.8 ≈ **17:1**, in two stages **~4:1 × ~4.2:1**.

| Option | Ratio per stage | Notes |
|---|---|---|
| Wooden pit wheel + wallower (lantern) | 3:1 to 4:1 | Classic; cogs replaceable |
| Great spur wheel + stone nut (lantern pinion) | 4:1 to 6:1 | Pinion of hardwood staves in two wooden discs |
| Leather/rope belt on pulleys | 3:1 to 5:1 | Quiet, forgiving; slips when wet or icy |
| Salvaged chain and sprockets | 3:1 to 5:1 | Oil it; good for pump drives |
| Truck differential used as a step-up | ~3.5:1 to 4:1 | Salvage option; the hypoid gears are inefficient and need gear oil, and the housing must be kept sealed and oiled in cold. Dry-run before trusting it. |

### 6.3 Wooden gear worksheet (worked example)
Rules: **pitch** 60–100 mm; **cog thickness** ≈ 0.45 × pitch; projection ≈ 0.7 × pitch; face width ≥ 1.5 × pitch; **pinion ≥ 8 teeth/staves**; **pitch diameter = teeth × pitch ÷ π**. **Pit wheel and wallower must share the same pitch, and so must spur wheel and stone nut** (the two stages may differ).

```
  Layout (plan view, schematic)
   Wheel shaft (8.8 rpm, horizontal)
        │ pit wheel: 65 cogs @ 90 mm pitch → PD ≈ 1.86 m
        ▼  meshes with wallower: 16 staves → PD ≈ 0.46 m   ratio 4.06:1
   Vertical shaft (35.7 rpm)
        │ great spur wheel: 33 cogs @ 80 mm → PD ≈ 0.84 m
        ▼  meshes with stone nut: 8 staves → PD ≈ 0.20 m   ratio 4.125:1
   Stone spindle: 35.7 × 4.125 ≈ 147 rpm  → total 16.75:1
```

- **Hunting tooth.** Pick cog counts that share **no common factor** (65/16 and 33/8). Every cog then meets every stave in turn and wear spreads evenly.
- **Tangential force:** F = torque ÷ pitch radius = 830 N·m ÷ 0.93 m ≈ **890 N** (91 kgf) at the pit wheel. A 40 × 120 mm hardwood cog carries this easily; design for 3× (shock). Keep one-third of the cogs as spares.
- **Cogs** go in mortises through the rim and are pegged from behind so they can be knocked out and replaced.
- **Soft vs hard.** Use hardwood cogs against iron or hardwood staves, not iron against iron. In repair, replace cogs first and leave iron alone.
- **Meshing test:** rub chalk on the cogs, turn by hand, check contact is mid-tooth; adjust the centre distance until even. Keep shafts parallel.
- Metal gear cutting and iron gears: **Vol 9 Ch 2 Part 9.**

### 6.3a Laying out cogs: a template you can draw on a barn floor
1. **Pitch circle:** radius = PD ÷ 2 (pit wheel: 0.93 m). Scribe it with a string compass on the wheel's rim face.
2. **Step off the teeth.** For big wheels (30+ cogs) set dividers to the pitch and walk them round, adjusting by trial until you land exactly on the start mark after 65 steps. For small pinions use the **chord**: chord = PD × sin(180° ÷ N). Stone nut: 0.204 × sin 22.5° = **78 mm** (not the 80 mm arc).
3. **Cog template** (thin board): a rectangle **0.45 × pitch** wide (40 mm for 90 mm pitch) and **0.7 × pitch** long (63 mm) beyond the rim, plus a 100 mm mortise tail. Round the tip's leading edge; taper the face slightly.
4. **Stave pinion:** two discs with 8 holes on the pitch circle, staves 50–60 mm diameter, face width ≥ 1.5 × pitch; peg the staves and add an iron band.
5. **Clearance:** about 5 mm between a cog tip and the opposing root, so nothing bottoms out when cogs swell in damp weather.
6. **Test:** make one cog, fit it, turn the pair by hand with chalk and adjust before making all 65.

### 6.4 Stopping and disengaging
- A **sluice gate** that fully closes; a wheel without a stop is dangerous.
- A **brake**: a wood block pressed on a rim or drum by a lever.
- A **disengaging** gear: a wallower that lifts out of mesh, or a **dog clutch** (jaw coupling) so the wheel can run while the mill is idle.

### 6.5 Safety around gears
- **Never** put hands or loose clothing near meshing gears or belts. **Fence** every gear and belt with boards.
- **Lock out:** close the gate and tie it shut before any repair; hang a tag on it.
- Never grease moving gears by hand; use a long-handled applicator.

---

## 7. Millstones and the grinding stage

### 7.1 Choosing stone
- **Best:** granite, quartzite or hard coarse igneous rock. **Glacial erratics** from the Canadian Shield are abundant in central Alberta fields and creek beds. Test: strike with a hammer; a **clear ring** means no hidden cracks, a dull thud means a flaw, which can burst at speed.
- **Avoid:** local soft sandstone (sheds sand into the flour, wears fast) and limestone. Coarse sandstone is acceptable only for **animal feed**.
- Granite glazes: expect to redress every 1–2 weeks of regular use.
- Dress with a **mill bill** (hardened steel chisel; Vol 4 Ch 2).

### 7.2 Size and weight
Diameter 0.6–1.0 m; thickness 0.10–0.20 m; eye 0.10–0.15 m. Weight (kg) ≈ **2,700 × π × (D/2)² × t.** D = 0.9 m, t = 0.15 m → ≈ **260 kg**. Plan the hoist (A-frame with block and tackle) before cutting. The runner must be **balanced**: hang it on its spindle and level it by adding lead, plaster or resin to the light side. Larger 1.2 m stones are described in Vol 9 Ch 5 §9.2; they need 2.5 kW or more to run properly, so do not fit one to a 760 W wheel.

### 7.3 Dressing (furrows)
1. Flatten both faces; use a straightedge with chalk to find high spots.
2. Cut radiating **furrows**: 6–10 main furrows, gently curved, about **5 mm deep** at the eye tapering to **2 mm** at the rim; flat **lands** between them 30–40 mm wide **[verify on a small pair first]**.
3. **Crack** the lands: fine scratches 1–2 mm deep to grip grain.
4. Mount the **bedstone** level and fixed; hang the **runner** from an iron bar (**rynd**) on the spindle so it can float and level itself.
5. Set the gap (**tentering**): start wide; lower the runner by a screw or wedge until flour forms. At the finest setting the stones must **never touch**: touching sparks, ruins the stone and puts grit and metal in the flour.
6. Feed grain from a **hopper** via a vibrating **shoe** at a steady trickle; a small clapper knocking on the stone sounds an alarm when grain runs out.

### 7.4 Output (realistic)
Grinding wheat or rye needs about **50–100 kWh per tonne** (50–100 Wh per kg) **[verify]**. Divide your power at the stone by that:
- **0.9 m stone on 0.8–1.5 kW:** about **8–30 kg/h.**
- **Example wheel (650 W at the stone):** about **6–13 kg/h.**
- **0.6 m stone on 0.3–0.5 kW:** about **3–10 kg/h.**

A person needs 0.4–0.6 kg of flour per day, so **2 hours of milling at 10 kg/h feeds 40 people for a day.** Mills need not run all the time: grind in batches (§10.3).

### 7.5 Hazards of the mill
- **Grain dust explodes.** Airborne flour plus a spark or flame can detonate. **No lanterns, candles, forge or smoking in or near the mill; sweep floors; ventilate; use enclosed lamps outside the grinding room.**
- **Rock dust** scars lungs; damp cloth over nose and mouth.
- **Steel chips** fly when dressing: wear eye protection (leather or horn goggles, a slotted visor).
- Heavy stone: use hoist and block; never lift over a person.
- **Ergot, mould, mouse droppings:** clean grain first (Vol 2 Ch 2). Damp flour spoils fast when stored warm.

---

## 8. Taking power to other machines

One wheel can do many jobs, one at a time (§14).

### 8.1 Lineshaft and belts
A **lineshaft** is a long shaft along the shop ceiling driven from the wheel by one gear stage; each machine takes power by a flat belt.

1. Gear the lineshaft to **60–120 rpm** (one stage from a 9 rpm wheel gives about 36 rpm; use two stages or a belt step-up).
2. Pulley sizes set speed: **rpm₁ × D₁ = rpm₂ × D₂.** Example: lineshaft 90 rpm, grindstone wants 300 rpm → pulley ratio 3.3:1 (600 mm on the lineshaft, 180 mm on the stone).
3. **Flat leather belts** (Vol 4 Ch 4): width ≈ 50–100 mm for 0.5 kW at 5–10 m/s belt speed; slack side on **top**; wrap ≥ 120° around the small pulley; centre distance ≥ 3× the large pulley diameter.
4. **Crown** pulley faces (1–2% of width) so belts stay centred.
5. A **belt fork (shifter)** and a **loose pulley** beside each fixed pulley stop a machine without stopping the line.
6. Lace belts with rawhide; dress with tallow or neatsfoot oil so they don't slip in cold.
7. **Guard** every belt and pulley with boards.

### 8.2 Sash (up-and-down) saw
A straight blade in a frame that slides up and down in guides, driven by a crank through a connecting rod (pitman). The log rides on a carriage that creeps forward a few mm per stroke.

1. **Stroke** 0.4–0.6 m, **60–120 strokes/min**: a crank on a 9 rpm shaft is far too slow, so take it from a geared-up shaft (60–90 rpm).
2. Fix the frame between two hardwood **guides**, greased; counterbalance the frame with a weight or spring pole.
3. Feed the log with a **ratchet and pawl** that advances the carriage on the **upstroke** only. Start with 1–3 mm feed per stroke.
4. Use a **tensioned** blade cut from salvaged saw steel (Vol 4 Ch 1 for sharpening and setting).
5. Power about 0.7–1.5 kW at full feed **[verify]**. The 760 W example wheel can drive it only at **reduced feed (0.5–1 mm/stroke)**, which still beats hand pit-sawing; if the wheel slows below two-thirds speed, close the feed.

### 8.3 Trip hammer
A heavy wooden-handled hammer (**helve**) pivoted near the middle, lifted by wooden **cams (tappets)** on the wheel shaft and dropped by gravity.

- **Blows per minute = rpm × number of cams.** A 9 rpm shaft with 8 cams gives 72 blows/min.
- Hammer head **20–40 kg**; fall 0.3–0.4 m. Lifting energy is only ~70–140 J per blow, about **80–170 W**; with friction and lever losses plan **0.2–0.5 kW [verify]**.
- Hardwood or iron cams bolted around a hub; strong pivot frame; **a stop beam** so the helve cannot overtravel; an oak anvil block on **crushed rock in a pit**.
- **Hazard:** it can crush a hand in an instant. Fence it, and fit a lever that **lifts the helve clear** of the cams to stop it. Never reach near a running hammer.
- Use for drawing out bar steel and wrought iron (Vol 4 Ch 2).

### 8.4 Forge bellows and pumps
A cam or crank on the wheel shaft can work a pair of bellows (one lifts as the other falls) for a steady forge blast (Vol 4 Ch 2); a crank-rod-and-beam drives a force pump (§11.2).

---

## 9. Windmills

### 9.1 Wind assessment (no instruments)

| Observation (Beaufort) | Approx. speed | Use |
|---|---|---|
| Smoke drifts; leaves hardly move | 0.5–1.5 m/s | Useless |
| Wind felt on face; leaves rustle | 1.6–3.3 m/s | Barely starts a pump |
| Leaves and twigs in constant motion; light flag extended | 3.4–5.4 m/s | Good pumping |
| Dust and paper lift; small branches move | 5.5–7.9 m/s | **Target; best pumping** |
| Small trees sway | 8–10.7 m/s | Strong; a self-furling mill handles it |
| Large branches move; walking against it is hard | 10.8–13.8 m/s | **Furl the rotor** |
| Whole trees in motion | 13.9–17 m/s | **Furl and tie down** |
| Twigs break off | 17+ m/s | Shut down; stay clear |

Central Alberta has moderate average winds, often west or northwest, stronger in spring and fall, with calm days between. Rough long-term averages at 10 m height are **4–5 m/s [verify locally]**, stronger on ridges, valley rims and open prairie, and in the Chinook zone near the foothills (strong gusts). Keep the rotor **at least 10 m above anything within 100 m**: tree lines and buildings upwind cause turbulence. **Keep a wind log** (speed class and direction, morning and evening) for a year if you can.

### 9.2 Salvaged farm windmill (best first option)
Many prairie farmsteads had multi-blade steel windmills on lattice towers; some still stand. They are rugged, self-furling and built to pump from deep wells.

1. Inspect the tower: legs, braces, footings. Reject anything rusted through.
2. Climb with a rope **and a harness tied off at every move**, in calm, dry weather only. **Never climb in wind or ice.** Falls from towers kill.
3. Lower or remove the head (gearbox). Clean it; refill with light oil, or rendered fat thinned with lamp oil (**thin oil in winter [verify]**).
4. Check vane, tail, furling hinge and blades. Straighten bent blades; make new blades from sheet metal to a template of a good one.
5. Check the **pump rod** and **cylinder**: replace dried leather cups with oiled leather (well side: Vol 6 Ch 4 §5–6).
6. Fit a **furling cable or lever** you can reach from the ground.
7. Put a **tank** beside it that holds 5–7 days of use.

**Typical output (estimate):** a 2.4 m rotor has about 4.5 m² swept area; at 6 m/s that is 0.6 × 4.5 × 216 ≈ 580 W in the wind; 15–20% captured ≈ 100 W at the shaft; pump efficiency ~60%; lifting from 25 m needs 9.8 × 25 = 245 W per L/s, so about **0.25 L/s ≈ 0.9 m³ per windy hour.** With 4–8 windy-equivalent hours a day expect **about 2–6 m³/day [verify]**. A tank evens out calm days. Check the well's sustainable yield first: this output can pump a small well dry (Vol 6 Ch 4 §6).

### 9.3 Building a small windmill from scratch
A first windmill should be **small**: a 2–3 m rotor, 8–12 blades of sheet metal or planks, a hardwood hub and shaft in two bearings, a vane to face the wind, and a crank and rod to a pump.

1. **Hub:** a 150–200 mm hardwood block with a shaft hole and mortises for blades.
2. **Blades:** 8–12, 0.8–1 m long, set at **15–25°** pitch to the rotor plane, twisted slightly (steeper at the root, flatter at the tip).
3. **Head frame:** a horizontal beam carrying the shaft in two bearings, free to **yaw** on a vertical pivot at the tower top (a greased iron pin in a bronze or hardwood sleeve).
4. **Vane (tail):** at least 1.5 × the rotor radius behind the rotor; area ≥ 1/6 of swept area.
5. **Crank** at the rear of the shaft; connecting rod down inside the tower to the pump; add gear reduction if the rotor exceeds 60 rpm.
6. **Furling:** a hinged tail that folds under wind load, or a rope that swings the rotor out of the wind.
7. **Anchor:** buried **deadmen** or rock-filled footings; guy wires for tall towers. Backfill with **crushed rock below frost depth**; wet clay heaves in frost.

**Windmill mistakes:** blades too flat or too steep (stall or runaway; test in light wind first); no safe way to stop it; tower too short; blades too heavy to start in light wind; footing in frost-heaving clay.

### 9.4 Milling windmills and vertical rotors
A grinding windmill (rotor 8–15 m) is a major carpentry project, and gusty prairie wind makes stone speed hard to control: **mill with water where you can**. A **Savonius** rotor (two halves of a steel drum on a vertical shaft) works from any direction but is heavy and 15–20% efficient: fine for a slow pump, not for milling.

**Post-mill outline (worked estimate, [verify] everything on a model first).**
- **Design:** the mill body (the "buck") sits on one massive upright **post** (a 400 mm tamarack or spruce trunk, braced by four diagonal quarter-bars on stone piers) and is turned to face the wind by pushing a long **tail pole**. Four sails on a horizontal wind-shaft carry a **brake wheel**; the stones sit inside the buck.
- **Sails:** four lattice frames 5–6 m long covered with canvas, hide or thin boards. Radius 6 m → swept area ≈ 113 m². In a 6 m/s wind: 0.6 × 113 × 216 ≈ 14.6 kW in the wind; at 12–15% captured, **about 1.8–2.2 kW**, enough for a 0.9 m stone at roughly 18–40 kg/h; **at 3 m/s only ~0.25 kW**. Tip speed ~2–2.5 × wind speed: about **20–24 rpm** at 6 m/s.
- **Gearing:** brake wheel (64 cogs) driving a stone nut (10 staves) = 6.4:1 → ~130–150 rpm at 6 m/s. Stone speed follows the wind, so add a stone-gap adjustment you can reach while running.
- **Safety:** reef the sails or turn the buck out of the wind **before** a gale; **never** stand in the plane of the sails; a **brake** on the brake wheel is mandatory. Build only when no stream is available, and begin with a ¼-scale model.

---

## 10. Seasonal adaptations: ice, freshet and low water

### 10.1 Freeze-up (late October–November)
1. Before hard frost, inspect wheel, gate, flume, bearings and rack. Repair now.
2. Build a **wheelhouse**: a plank or log enclosure around the wheel with doors, to keep ice off the buckets. Leave a drain at the bottom and a vent at the top (otherwise frost builds inside).
3. **Trickle or drain:** on very cold nights a steady trickle over a **covered** wheel may keep it moving; otherwise **drain the flume and park the wheel with the buckets empty**.
4. Grease bearings with winter-grade grease (§5.3). Chip ice with **wooden tools** (steel can nick pegs).
5. Never force a frozen wheel. Ice binds buckets to pit walls. Stop; pour **warm (not boiling) water** on the stuck point, then dry it, since left-behind water refreezes. Or wait for a thaw.
6. **Ice on an uncovered wheel** builds from splash and makes it lopsided; it then races, stalls and strains the gears. Stop the wheel and knock the ice off with a **wooden mallet** (never a steel bar), or enclose it.

### 10.2 Types of winter ice problems

| Ice type | What it is | Action |
|---|---|---|
| **Frazil** | Slush in turbulent supercooled water; clogs racks | Keep the rack sloped and raked; shut the gate at frazil peaks (clear nights at –20 °C or colder) |
| **Anchor ice** | Ice growing on the creek bed; blocks intakes | Intake ≥ 1 m deep in the pond; avoid shallow rapid intakes |
| **Sheet ice** | Surface freeze, forms in the headrace | Cover the headrace with planks, brush and snow: insulates without blocking flow |
| **Overflow ice** | Water freezing at the spillway, then spreading across ice | Wide, low spillway so surplus flows steadily; do not walk on overflow ice |

### 10.3 Low winter flow: milling in batches (pondage)
Winter flow can fall to **10–25%** of summer. Instead of a poor trickle all day, **store** water and run in bursts.

**Pond volume** ≈ wheel flow × run time − inflow during the run. Example: the wheel uses 40 L/s for 2 hours = 288 m³; the creek brings 10 L/s × 2 h = 72 m³; you need ≈ **216 m³** stored, e.g., a 200 m² pond drawn down 1.1 m. At §7.4 output the run yields roughly **12–26 kg of flour**, so a rule: **100 m³ drawn from storage ≈ 5–12 kg of flour at this site.**

- Keep ≥ 0.6 m of ice-free water under the ice at the intake.
- **Ice hazard:** when a pond is drawn down, the ice sheet may be left **unsupported** and can collapse. Do not walk on a pond that has just been drawn down; keep a clear ice-free zone near the gate.
- Never draw the pond so low that it freezes solid or cuts off downstream water.

### 10.4 Spring freshet and ice breakup (April–May)
- Flows rise **10–50 times**. Close the gate early; open the **bypass gate**; let flood pass over the spillway.
- **Raise or protect** the wheel, shaft and flume. A floe at speed can break a wheel in minutes.
- Check headrace banks daily; seal leaks with clay and sod.
- Keep people **away from the river edge**: banks collapse and ice moves suddenly.
- **Chinook thaws in January–March** can start a **false breakup**: meltwater and moving ice, then a hard refreeze that leaves ice jammed in the channel and a frozen-solid wheel. After any warm spell, check the gate, rack and wheel pit, and re-park the wheel before the freeze returns.
- After the flood, inspect for **scour** (holes at the weir base, silt in the wheel pit) before restarting.

### 10.5 Summer low water
Close the gate when the wheel is idle, clear weed and silt, and use the season to repair and to dig a **bigger storage pond** (also fire protection and irrigation).

### 10.6 Winter wind adaptations
- Cold air is dense, so power rises; oil stiffens and steel gets brittle: use light oil in the head; avoid shock.
- **Rime ice** on blades unbalances the rotor: stop, furl, wait. **Never climb an iced tower.**
- Pump drop pipes, weep holes and tank freezing: follow **Vol 6 Ch 4 §5.3 and §11** (weep hole about **2.7 m**, 0.3 m below frost depth; Vol 1 Ch 1 says about 2.5 m, and the deeper figure is the safe one). Bury the tank below frost or keep it in a heated barn; slope the delivery pipe back toward the well.

---

## 11. Pumps and water lifting from mechanical power

Hand pumps, wells, rope pumps, shadufs and the windmill-to-well hookup are in **Vol 6 Ch 4**. Only the power-driven or no-fuel devices that belong to this chapter are here.

### 11.1 Choosing a device

| Device | Lift | Drive | Notes |
|---|---|---|---|
| **Wheel-driven piston pump** | any | Crank on wheel shaft | Village supply; §11.2 |
| **Hydraulic ram** | 5–10 × fall | None (flow only) | §11.3 |
| **Archimedes screw** | 1–3 m | Wheel, belt or hand | Big flow, mud-tolerant; §11.4 |
| **Windmill pump** | 10–40 m | Wind | Needs a tank; §9.2 |
| **Rope pump** | 5–20 m | Crank, belt | Vol 6 Ch 4 §5.4 |

**Suction limit.** A pump at ground level can only lift ~5–6 m at Alberta altitudes (theory 9–10 m; friction and leaks take the rest). For deeper water, **put the cylinder underwater** and push water up with a rod.

### 11.2 Driving a pump from a water wheel
Fit a **crank** (a pin on a disc, or an offset in the axle) to the wheel shaft; link a rod to a pivoting **beam**, then a pump rod to a force pump. A 9 rpm wheel gives 9 strokes/min, so use a **large-bore cylinder** or two pumps in parallel, or gear up the crank shaft. A 150 mm bore × 0.4 m stroke × 9/min ≈ 64 L/min before leakage losses **[verify]**. Check the delivery head: 64 L/min (1.06 L/s) lifted 20 m needs about 9.8 × 1.06 × 20 ≈ 210 W hydraulic, or ~350 W at 60% efficiency, half the example wheel.

### 11.3 Hydraulic ram

```
   source pond/creek ─► drive pipe (L ≈ 5–10 × fall) ─┐
   (fall H ≥ 0.5–1 m)   straight, rigid, sloped evenly  │
                                                        ▼
                        waste valve (opens ↓)  ◄── ram body ──► delivery check valve ─► air chamber ─► delivery pipe ↑ (lift)
                        outlet MUST drain freely         snifter hole just below the delivery valve
```

A ram uses the sudden stop of a flowing column of water to push a small part of it higher. No power, no labour.

**You need:** a fall of at least **0.5–1 m**, steady flow (> 10 L/min), a **waste valve**, a **delivery check valve**, an **air chamber**, a **drive pipe** and a **delivery pipe**.

**Output rule:** delivered flow ≈ supply flow × (fall ÷ lift) × 0.6. Example: 30 L/min, fall 2 m, lift 10 m → 30 × 0.2 × 0.6 = **3.6 L/min** (~5 m³/day) **[verify]**. Lift up to 5–10 × the fall.

**Build steps**
1. **Drive pipe:** rigid steel or iron, 32–50 mm; length about **5–10 × the fall** (but ≥ 3 m) **[tune by test]**; slope evenly, no air pockets; no flexible hose (it kills the hammer).
2. At the bottom, a tee: one branch to the **waste valve** (opens downward; weighted or spring-loaded flap), the other to the **delivery check valve**.
3. The delivery valve opens into an **air chamber**: a closed vertical pipe 300–600 mm tall. A tiny **snifter hole** just below the delivery valve admits a little air each beat; without it the chamber fills with water and the ram goes dead.
4. Fit a narrower **delivery pipe** (19–25 mm) uphill.
5. Start: open the supply; the waste valve slams shut; water is pushed past the delivery valve into the chamber. Expect **30–100 beats/min.**
6. **Tune** the waste-valve weight or travel: more travel gives a stronger, slower beat; less gives a faster, weaker one.

**Ram mistakes:** too little fall; air leaks; sand in valves; flexible drive pipe; **waste outlet flooded** (it must drain freely to the tailwater); narrow delivery pipe.

**Winter:** **bury or insulate** below frost, or **drain and disconnect** before hard freeze. A frozen ram bursts fittings.

### 11.4 Archimedes screw (low lift, large flow)
A spiral inside a tilted trough lifts water as it turns. It tolerates **mud, weed and sand**, which jam piston pumps; good for lifting from a stream into an irrigation ditch or storage pond (Vol 6 Ch 4).

**Design (rules of thumb, [verify]):**
1. **Tilt** 25–35° (30° typical). Lift = length × sin(angle): a **3 m** screw at 30° lifts about **1.5 m**.
2. **Outer diameter** D = 0.3–0.5 m; **core** ≈ D ÷ 2; **pitch** ≈ D; **3 flights**.
3. **Flow** ≈ fill fraction × (π/4)(D² − d²) × pitch × rpm. Example: D 0.3, d 0.15, pitch 0.3, fill 0.3, 30 rpm → **~2.4 L/s** (~8.6 m³/h).
4. **Power:** 9.8 × 2.4 × 1.5 ≈ 35 W hydraulic; at ~50% efficiency **~70 W**: one person on a crank, or a small wheel through a belt or gear (20–40 rpm).
5. **Build:** turn a straight log core (tamarack or spruce) between two pins; peg **three long flights** of thin planks (or bent sheet metal) along helical lines marked by a string wrapped at the pitch angle; enclose in a **half-round trough** with a **5–8 mm** gap to the flights (a bigger gap leaks most of the water); coat the trough with clay or tallow.
6. **Bearings:** greased wood at the top; **the bottom bearing sits in the water**: end-grain hardwood in a stone seat, oiled with tallow and checked often.
7. **Winter:** lift it out of the water in November and drain it, or ice splits it.

### 11.5 Pump safety
- **Cover wells**; children and animals fall in.
- Wells **30 m or more** upslope of latrines; more in sand and gravel (Vol 3 Ch 2) **[verify]**.
- **Boil or disinfect** water, even from a protected well, until tested over time.

---

## 12. Safety summary (read before touching any machine)

1. **Drowning and cold shock.** The **1-10-1** rule: ~1 minute to control breathing, ~10 minutes of useful movement, ~1 hour before unconsciousness. Never work alone in or beside moving water. Keep a rope and floating object on site (Vol 1 Ch 4).
2. **Ice.** Clear ice 10 cm thick carries one person walking; use 15 cm or more for safety. **Never** near moving water, inlets, springs or the tailrace. White or snow ice is weaker.
3. **Machines.** Pinch points, flywheels and gear trains don't stop for a sleeve. Fence everything. **Lock out** before repairs.
4. **Runaway.** A wheel or windmill with no load can overspeed and burst. Always have a stop.
5. **Heights.** Tie off with rope and harness; no climbing in wind, ice or darkness.
6. **Fire and dust.** No flame in a mill; sweep dust.
7. **Dam failure.** Don't build above houses. Inspect after every flood.
8. **Wet wood is slick:** cleated walkways and handrails at the pit. **Never work alone** with heavy stone, heights or cold water.

**Lock-out routine for any repair (do all, in order):** (1) close the gate and the bypass so no water reaches the wheel; (2) chock or brake the wheel and disengage the clutch; (3) tie the gate shut and hang a tag; (4) wait until everything has stopped turning; (5) one person stays outside as watcher; (6) reverse the order to restart, and only after everyone has called "clear."

---

## 13. Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Wheel turns but power is weak | Leaking buckets; low flow; tailwater drowning wheel | Seal buckets; clear rack; deepen pit or lift wheel |
| Wheel too fast, water splashes out | Too little load; jet too fast; wheel too narrow | Add load; close gate partly; widen wheel |
| Wheel won't start | Ice; gate stuck; dry bearing; unbalanced | Free it; grease; rebalance |
| Wheel jerks or surges | Ice on buckets; uneven cog spacing; missing bucket | Knock off ice with wood; check cog pitch; replace bucket |
| Flour hot, dark | Stones too close or too fast | Raise runner; slow wheel |
| Flour coarse | Gap too wide; furrows worn | Lower runner; redress |
| Flour uneven, whole grains | Stone not level; feed too fast | Re-level on the rynd; slow the shoe |
| Flour has grit | Soft stone, touching stones, dirty grain | Redress; clean grain; replace stone |
| Gears squeal or chatter | Dry, misaligned, worn cogs | Grease; re-seat shafts; replace cogs |
| Cogs break repeatedly | Wet or soft wood; shock loads; wrong pitch | Use dry ash or birch; start gently; check pitch match |
| Belt slips | Wet, cold or loose; small wrap | Dress with tallow; tighten; add idler |
| Wheel-driven pump gives no water | Dry valves; air leaks; worn cup | Prime; seal; replace leather |
| Archimedes screw leaks and lifts little | Trough gap too big; tilt too steep; too slow | Re-line trough; reduce tilt; speed up |
| Ram clicks but doesn't deliver | Waterlogged air chamber; stuck valve | Drain and refill air; clean valve; check snifter |
| Ram stops after minutes | Waste outlet flooded; air in drive pipe | Free the outlet; bleed pipe |
| Windmill runs, pump doesn't lift | Broken rod or leather; low water | Pull rod and inspect (Vol 6 Ch 4) |
| Windmill vibrates | Bent blade or unbalanced rotor | Stop, furl; re-pitch and balance |
| Headrace leaks | Porous bank | Line with clay and sod |
| Rack blocked | Frazil; leaves | Rake; close gate at frazil peaks |

For generic diagnosis steps see Vol 10 Ch 4.

---

## 14. Checklists, power budget and build order

**Design worksheet (fill in before cutting timber)**
1. Low-flow Q (L/s) = ____ ; net head H (m) = ____ ; power = 9.8 × Q × H × η = ____ W
2. Wheel type = ____ ; D = ____ m ; width = ____ m ; rim speed = ____ m/s ; rpm = ____
3. Torque T = P ÷ (rpm × 0.105) = ____ N·m ; design torque = 3 × T = ____
4. Shaft: bending d = 10∛(W·L) = ____ mm ; twist d = 5.5∛(3T) = ____ mm ; chosen = ____
5. Stone D = ____ m ; stone rpm = 140 ÷ D = ____ ; total ratio = ____ ; stage 1 = ____ ; stage 2 = ____
6. Cog counts (no common factor): ____/____ and ____/____ ; pitches: ____ mm, ____ mm
7. Output (kg/h) = (power at stone, W) ÷ (50 to 100) = ____ to ____
8. Flood plan = ____ ; winter plan = ____ ; stop/brake = ____

**Pre-build:** low and high flow measured · net head confirmed · flood line marked · mid-winter open water checked · timber chosen and drying · stone sourced, hoist planned · gate, bypass, rack and brake planned · winter plan (wheelhouse, pond, drain) agreed · ¼-scale model built and run.

**Daily start-up:** rack clear, gate works · bearings greased · gear and belt fences in place · no flame in the mill · grain cleaned · stone gap set, spin by hand before opening the gate.

**Weekly:** cogs checked for cracks and loose pegs · stones redressed if flour quality falls · pond level, weir and banks checked.

**Seasonal**

| Season | Tasks |
|---|---|
| Fall (Sept–Oct) | Repairs; cut winter timber; stock fat for grease; build wheelhouse |
| Freeze-up | Drain or trickle; haul out floating wheels; lift screw pumps; drain rams; check ice |
| Winter | Pondage milling; wooden tools on ice; check bearings; check windmill tank; inspect after Chinooks |
| Spring melt | Gate down; open bypass; protect wheel; watch banks |
| Summer | Repair dam and flume; dry timber; dress stones |

**Power budget: what can one wheel run?** (all **[verify]**)

| Task | Approx. power | Notes |
|---|---|---|
| Small stone mill (0.6 m) | 0.3–0.5 kW | 3–10 kg/h flour |
| 0.9 m millstone | 0.8–1.5 kW | 8–30 kg/h |
| Piston water pump | 0.1–0.3 kW | Village supply |
| Archimedes screw (3 m) | 0.07 kW | ~2.4 L/s at 1.5 m lift |
| Forge bellows | 0.1–0.3 kW | Vol 4 Ch 2 |
| Trip hammer (20–40 kg) | 0.2–0.5 kW | Vol 4 Ch 2 |
| Sash saw | 0.7–1.5 kW | Example wheel runs it at reduced feed |
| Grindstone, lathe, fulling stock | 0.2–0.5 kW | Via belts |

The 760 W example wheel runs these **one at a time**. Use a lineshaft with belt shifters or dog clutches and a schedule: mill in the morning, saw in the afternoon.

**Build order**
1. **Month 1:** survey flow, head, flood marks; pick wheel type; cut and stack timber; build a ¼-scale model.
2. **Months 2–3:** weir, headrace, gate, bypass, rack; test flow.
3. **Months 3–5:** wheel; commissioning test with no load (§4.2).
4. **Months 5–6:** gears, stones, brake; fence moving parts.
5. **Month 6+:** add pump or saw; wheelhouse and pond before freeze-up.
6. **Ongoing:** maintenance log; replace cogs; redress stones.

**Realism check:** a first wheel built by a small group of untrained people in one season is possible, if they have timber, hand tools and clear leadership. Expect to rebuild the first one. A ¼-scale working model costs a few days and can save a season.

---

## 15. Uncertainties and things to verify locally
- Efficiencies, rim speeds, Norse mill output, ram ratios and screw flows are rules of thumb; test on a model.
- Millstone output (§7.4) is energy-based and depends on stone, grain moisture and dressing; post-mill output depends on wind. Vol 9 Ch 5's figures for 1.2 m stones (50–100 kg/h) assume 2.5 kW or more at the stone.
- Frost depth, wind speed and low-flow figures are regional approximations.
- Shaft-sizing rules (§5.4) and the bearing pressure limit are conservative estimates: **have a mechanical reviewer check them.**
- Wheel timber life and winter lubricant mixes are untested.

---

## Revision pass 1
- **Corrected:** Beaufort wind table; wheel-width fill check; Norse wheel flow/output; mill power and output; gear "soft vs hard" advice; pitch cross-reference; steel-shaft advice.
- **Added:** mid-winter survey and spring-fed reaches; weir, wheel and ram diagrams; bypass gate; flood-lift of wheel; shaft and bearing sizing; Alberta hardwoods; gear worksheet with hunting-tooth counts; lineshaft/belt design; sash saw and trip hammer; pond-drawdown ice hazard; tank-freeze note.

## Revision pass 2
- **Errors fixed:** flour output consistent with the 50–100 kWh/t rule; trip-hammer power; sash saw feed on the example wheel; shaft sizing gained a twist check; same-pitch rule for gear pairs.
- **Added:** breastshot dimensions and example; cog layout template; Archimedes screw; rope pump; post-mill estimate; wheel ice accretion; Chinook false breakup; design worksheet.

## Revision pass 3
- **Trimmed ~30%** (about 10,000 → about 7,000 words): rope pump, shaduf and windmill-to-well detail now cross-reference Vol 6 Ch 4 instead of duplicating it; checklists, power budget and build order merged into §14; uncertainty list shortened.
- **Errors fixed:** site checklist wording on mill position (the mill goes **upstream** of latrines and yards, not downstream); Norse wheel speed explanation (jet speed ≈ 7.7 m/s at 3 m head); pond flour rule made consistent (5–12 kg per 100 m³); post-mill flour range recalculated (18–40 kg/h); frost-depth/weep-hole figure aligned with Vol 6 Ch 4 (2.7 m); truck-differential entry now warns about hypoid efficiency and oil; note that 1.2 m stones (Vol 9 Ch 5) need ≥ 2.5 kW.
- **Added:** site-scoring table (§1); spillway sizing rule (§3.6); wheel commissioning test (§4.2); lock-out routine (§12); pump-power check for wheel-driven piston pump (§11.2); cross-reference to Vol 9 Ch 5 milling at scale.
- **Still open:** local test data to replace **[verify]** ranges; drawn diagrams of cog template; independent engineering review of §5.4.

*Next: Vol 5 Ch 2, Fuel, Charcoal & Heating.*
