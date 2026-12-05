# D07 Chapter 6: Route engineering: survey, grades, crossings and load ratings

Volume D07 Transportation and Logistics Engineering. Chapter status: complete draft, written 2026-12-05 by task W16. Not engineer-reviewed, not bridge-inspector-reviewed and not field-tested. All timber strengths, soil values and wheel loads are ASSUMED planning values from A06 and are marked `[UNVERIFIED]` where they decide a safety limit. Arithmetic was run in `manuscript/D07/calc/ch06_calc.py` (output `ch06_calc.out.txt`); its first table re-runs the A06 stringer figures and agrees with them to two decimals. Figures marked "regional" are for central Alberta (about 53° N).

## Purpose and when to use this chapter

A haul route is a chain of stretches, and the load a team can take is set by the weakest link: the steepest pitch, the softest ford, the lightest bridge. This chapter is for the route keeper and the wagon-master. It tells you how to choose and survey a route, how to set a ruling grade, how to judge curves, widths and passing places, how to classify the surface by season, how to rate every bridge, culvert, ford and ferry on the route for a given wagon, how to post and enforce limits, how to draw a strip map and a route card, and what to inspect on a regular round.

It does not tell you how to build a road, culvert or bridge. Those are in A06 ch 5 (roads, culverts, bridges, ferries and ice-crossing construction and repair). D07 keeps the rating, posting and use of crossings. It does not teach levelling and mapping in general; that is A07 ch 5. Chapter 5 of this volume covers ice routes and chapter 8 covers ferries and landings; here they appear only as links in the chain.

## 1. Warnings first

1. **Never put a loaded vehicle on a bridge you have not rated.** An unrated bridge is a bridge nobody has checked. A log bridge fails by snapping a stringer at midspan, without warning, under the heaviest wheel. People under or beside it are crushed or drowned.
2. **Rot hides.** A log with a sound-looking surface may be rotten in the heart or at the end under the bearing. Probe every stringer end and every mudsill with an awl on every inspection: more than 6 mm penetration is rot, and a rotten log is rated for a small fraction of a sound one (section 8.5, Table 8.4). A bridge with doubtful ends carries people and light handcarts only.
3. **Spring halves everything.** Thawing roads, soaked abutments and rising water cut the load a route can safely take. Post the spring limit before break-up and enforce it (section 11). Keep heavy wagons off thawing roads altogether.
4. **No ford above the knee, no ford in flood.** Moving water above 15 cm can knock a person down (A06); above the knee, no person wades. A wagon fords only where the bottom is firm, the depth is below the axle and the current is slow (section 9.2). A stick that outruns a brisk walk means no crossing.
5. **Test before you trust, and test with people clear.** A bridge test load goes on with everyone out from under and beside the bridge, not on the deck (section 10).
6. **Ice and ferry limits are in chapters 5 and 8.** A route that depends on ice or a ferry is closed whenever those chapters say so.
7. **Signs are only as good as the person who posts them.** A posted limit must be legible, dated, and backed by the community's rules (A08). A carved board that nobody reads kills.
8. **Overdue parties and short days.** A route survey in winter is a trip: leave a trip note and return time (chapter 1, section 2.9). Do not survey ice or river margins alone.

## 2. Prerequisites and cross-references

- Chapter 1 (safety card, quantities, grade), chapter 2 (resistance, grade, payload and braking; read sections 6.1 to 6.6 before the ruling grade), chapter 3 (axle and wheel loads), chapter 4 (teams), chapter 5 (ice).
- A07 ch 5 for levelling, distance measurement and mapping; A07 ch 7 for beams (the bending formula used here); A07 ch 10 for weather and calendar.
- A06 ch 1 for timber section modulus and planning stress; A06 ch 5 for how crossings are built, repaired and replaced, the culvert and bridge tests, and ice and ferry construction. A06 pass-2 tables B.1 to B.3 and pass-3 cards E-1, E-6 and E-7 are the original sources for the figures reused here.
- A01 ch 11 for finding the way and trip notes; A08 for who may close or post a route and how labour is called out.
- Chapter 11 for route cards in logistics planning; chapter 12 for the inspection round forms.

## 3. Materials and tools

| Item | Use | Substitute / how to make |
|---|---|---|
| 2 m grade rod and block (chapter 2 section 9) | Grade at each station | A 3 m board with a plumb bob: 15 cm of rise per 3 m is 5 % |
| Measuring line, 20 m, marked | Stations and distances | Knotted rope calibrated against a known length; pacing, calibrated |
| Hand level or water level (A07 ch 5) | Levelling a bridge or ford | A transparent tube with water, or a trough |
| Ranging poles, stakes, chalk or paint | Marking the line | Peeled sticks with rag |
| Awl (sharp iron spike in a handle) | Rot probe | A heavy nail ground sharp, set in a handle |
| Callipers or a tape for diameters | Stringer mid-length diameter | A loop of string: diameter = length of the loop / 3.14 |
| Deflection string and rule | Sag under load | A taut cord from end to end; a rule held vertically at midspan |
| Test mass: sacks, water barrels, stone of known weight | Bridge test | Weigh on a steelyard; chapter 10 |
| Steelyard | Weights | A02 / A05 |
| Stopwatch or pendulum | Stream speed by float | A07 ch 4 |
| Paper, pencil, forms D07-6A, D07-6B, D07-6C (section 15) | Records | Any ruled sheet |

## 4. Choosing a route

Every route has three tests: distance, effort and reliability. A short route that closes in every thaw loses to a longer one that stays open. A steep short route that halves the load loses to a longer gentle one. The way to decide is to cost the options in the same unit (section 5.3).

Steps:

1. **List the places that must be connected** and the loads each way: tonnes per year, season, type (chapter 11).
2. **Walk the options** in more than one season if you can, and at least after rain and in spring melt. Prefer high, well-drained ground (ridges, gravel benches, old shorelines) and avoid hollows and the foot of slopes. Cross streams at right angles at narrow, straight, firm-banked places. The A06 route rule: target grade under 5 %, sustained maximum 8 to 10 % for loaded wagons, short pitches to 12 to 15 % only with extra animals.
3. **Mark every obstacle** with a station number: stream, soft ground, steep pitch, narrow place, bridge, ford, culvert, gate, settlement, spring, depot site (chapter 11).
4. **Record on the strip map** (section 12) and the **stretch sheet** (Form D07-6A): station, distance, surface, grade, width, obstacle.
5. **Rate each stretch and each crossing** (sections 5 to 9).
6. **Choose** the route with the lowest annual cost in animal-days, fodder or fuel, counting closed seasons as detours.

### 4.1 Standard, resource-constrained and emergency variants

**Standard**: the full survey above, with levelling, ratings and a strip map, in the dry season and again at spring melt. **Resource-constrained**: use the existing track and improve only the worst places (a log culvert, a gravel patch, a marked ford); survey with the plumb-bob board and pacing. **Emergency**: a crossing is out and must be passable in hours. A06 ch 5 gives the stopgaps (corduroy, footlog for people only, the emergency bridge); the route keeper's job is to keep loaded vehicles off until the proper repair and to post a "people only" sign.

## 5. Grades

### 5.1 Measuring a grade

Lay the 2 m rod on the ground along the line of travel. Lift the downhill end on a block until a level or a plumb line shows the rod level. Grade % = 100 × h / 2.000, with h in metres. Lifts for common grades are 10 cm for 5 %, 15.9 cm for 8 %, 19.9 cm for 10 %, 23.8 cm for 12 % (script N of `ch02_calc.py`). Walk the route with the rod and record each 20 m station. For a long climb, level from the foot to the top with the water level and divide the rise by the length.

### 5.2 Ruling grade

The ruling grade is the steepest grade that the standard load can take. Set it from chapter 2: use Table 6.2 of chapter 2 (payload per animal against grade) for the surface and season you will work, and choose the load. The grade at which that load needs more than the sustained pull is the ruling grade. For one 500 kg animal with k = 0.10 on an unpaved road (Crr 0.05) pulling 1,000 kg total, the ruling grade is 0 %. For 800 kg total it is about 1.3 %, for 600 kg 3.3 %. Short pitches beyond the ruling grade must be matched by a second team or by relay (chapter 2 section 7.3). On the descent, the ruling grade is the self-running grade (100 × Crr per cent) or the limit grade of the season, whichever is smaller (chapter 2 sections 6.3 and 6.6). The route keeper writes both on the route card.

### 5.3 The cost of a hill: equivalent level distance

Lifting a load through a rise h costs m g h of work. Rolling it d on the level costs m g Crr d. The work of the rise therefore equals that of **h / Crr** extra metres on the level (script I):

| Surface (Crr) | 10 m rise equals | 30 m rise equals |
|---|---|---|
| Rolled gravel (0.02) | about 500 m of level road | about 1,500 m |
| Unpaved road (0.05) | about 200 m | about 600 m |
| Medium soil (0.08) | about 125 m | about 375 m |

This counts work only for the climb. On the descent the load gives some of it back, but only if the brake or breeching does not waste it, and the load still needs the hold-back of chapter 2 section 6.5. Because animals are limited by sustained pull rather than total work, the pitch above the ruling grade is the real obstacle (section 5.2).

Worked example. Two routes join the mill and the village. Route A is 6 km of level unpaved road. Route B is 5 km, with a 15 m hill and a bridge that cannot take more than 1 t gross. The hill adds the work of 15 / 0.05 = 300 m, so B is equivalent to 5.3 km of level road on work alone, but the 1 t limit halves the load the wagon can carry. Over a year of 100 t, route B needs twice the trips. Choose A. Or rebuild the bridge (A06) and choose B.

### 5.4 Grade summary table

| Grade | Use |
|---|---|
| Under 2 % | Level for the purposes of drainage; rolled gravel self-running at 2 % |
| 2 to 5 % | Easy; hold-back on gravel; brake test still needed on loaded wagons |
| 5 to 8 % | Ruling grade for one animal; self-running on earth roads |
| 8 to 10 % | Sustained maximum for a loaded wagon (A06); every descent needs tested brakes |
| 10 to 12 % | Short pitch only; double-team; unload; no ice or snow |
| Over 12 to 15 % | Only short, with extra animals; descents on foot with the load; avoid |

## 6. Curves, widths and passing places

### 6.1 Widths

A06 widths: foot or pack track 1.5 to 2 m cleared, 0.6 to 1 m graded; single-lane wagon road 5 to 6 m cleared, 3.5 to 4 m graded, with turnouts every 150 to 300 m; two-way wagon road 8 to 9 m cleared, 6 to 7 m graded. Clearing wide lets the sun and wind dry the surface, which in boreal forest matters more than anything else for a lasting road. These are A06 starting values, not engineered ones.

### 6.2 Curves and off-tracking

A long vehicle's rear wheels cut inside the path of the front wheels. For a wheelbase L_w between front and rear axles on a curve of radius R, the rear track lies inside the front by about L_w² / (2 R). For a wagon with a 3 m wheelbase (script J): 0.56 m at R = 8 m, 0.45 m at 10 m, 0.30 m at 15 m, 0.23 m at 20 m, 0.15 m at 30 m. Widen the road on curves by about that much, and keep banks, stumps and posts out of the swept area. A long timber or a team of four swings wider still: check by dragging a model on the ground, or by a trial with an empty vehicle. A curve with a drop or a bank on the outside is a rollover place for a high load (chapter 10): keep loads low there.

### 6.3 Sight distance and passing places

The driver must see far enough to stop. Use twice the table distance of chapter 2 section 6.6 as the minimum sight line: about 6 m at 8 km/h on dry earth (twice 2.6 m) and about 30 m on a 5 % icy slope (twice 14.8 m). Where the sight line is shorter than that, post a "walk" sign and require a person on foot ahead (chapter 1 section 2.1). On a single-lane road, passing places every 150 to 300 m (A06) let two vehicles meet; mark them with a post and keep them clear. The rule of the road, to be fixed by the community (A08), is that the loaded vehicle going uphill has right of way and the empty one backs to the passing place.

### 6.4 Crown and drainage

The A06 crown rule: on a 4 m surface use 4 % to 5 % crown (a 2 m half-width at 4 % is 8 cm of centre rise; a 3 % crown gives only 6 cm). A flat or 2 % crown holds water. Ditches and cross-drains take the water away; a road that holds water fails in the first thaw. Drainage detail is in A06; the route keeper checks it on the round (section 13).

## 7. Surface classes and seasons

Give every stretch a class for each season, because the coefficient of chapter 2 changes with the season more than with anything else. The class and its starting Crr (chapter 2 Table 5.1; measured values replace them):

| Class | Description | Crr start value | Notes |
|---|---|---|---|
| A | Gravelled or hard dry road | 0.02 | Self-running at 2 % |
| B | Dry earth road | 0.05 | Self-running at 5 % |
| C | Soft earth, wet gravel, firm soil | 0.08 to 0.10 | |
| D | Mud, thaw, loose sand, deep snow | 0.15 to 0.30 or more | Heavy wagons stay off |
| S | Packed snow with runners | μ about 0.03 to 0.08 [UNVERIFIED] | Chapter 5; braking poor |
| I | Iced track with steel runners | μ about 0.02 | Chapter 5; sand every descent |

Seasonal pattern, central Alberta (regional): winter snow roads and frozen ground from about December to March, then **break-up in April and May when a thawed surface over frozen subsoil traps water and the road turns to soup** (A06). Keep heavy wagons off roads during break-up; one wagon in a soft period leaves ruts that may last years. Frost heave pushes the road up and drops it on thaw; good drainage and a gravel bed reduce it. Elsewhere: measure the dates by the local record of thaw and rain, and re-derive the classes by the field test (chapter 2 section 10).

## 8. Rating a log stringer bridge

### 8.1 What a rating is

A rating is the largest wagon, by gross mass, that the bridge can be trusted to carry. It is posted at each end. A06 builds the bridge; here we state its limit.

The method is that of A06 pass 2 and the A06 calculation re-check, with one correction, the weight of the bridge itself, which the earlier tables omitted. All values are ASSUMED and unverified by test. The first table of `ch06_calc.out.txt` re-runs the A06 stress figures (for example 4 m, 30 cm, 10 kN wheel: 3.77 MPa wheel only and 4.52 MPa with the dead load of a 10 cm deck) and reproduces them.

### 8.2 The design wheel and gross posting

The A06 design wheel is **10 kN including impact**, which corresponds to a wagon of about 2 t gross: the rear axle takes about two thirds of the gross weight, and an impact factor of 1.5 is added (2 t = 19.6 kN; two thirds is 13 kN; times 1.5 gives 19.6 kN on the axle; 9.8 kN on one wheel). To convert a design wheel load P_d (kN) to a **gross wagon posting in tonnes**:

**gross (t) = P_d / 1.5 × 2 / (2/3) / 9.81 = P_d × 0.2038** 

So a design wheel of 10 kN rates 2.04 t gross. A wagon whose rear axle takes a different share must be rated by its actual axle and wheel loads (chapter 3 section on axle loads), not by gross weight.

### 8.3 The rating calculation

For a round log of diameter D (measured at the small end at mid-length), span L (clear span, m), stringer spacing s (0.7 m is typical), deck thickness t_d and green spruce at 7 kN/m³ (ASSUMED):

1. **Section modulus** S = π D³ / 32.
2. **Capacity moment** M_cap = σ_allow S, with σ_allow = 4.5 MPa (A06 target; a design value, not a measured strength).
3. **Dead load per metre** w_d = 7 × (π D² / 4) + 7 × t_d × s, in kN/m, with D in m. This is the stringer's own weight plus the deck strip it carries.
4. **Dead-load moment** M_d = w_d L² / 8.
5. **Allowable design wheel at midspan** P_allow = 4 (M_cap − M_d) / L, in kN. The worst place for the wheel is midspan on **one** stringer ("strict case").
6. **Posting** gross t = 0.2038 × P_allow.

The strict case is the rule of this chapter. Many bridges share the wheel among several stringers through the deck, but how much is unmeasured. The A06 sharing factor 0.6 is a guess. **Use the strict case for posting until a load test measures sharing (section 10.4).**

### 8.4 Rating tables (script B, D and E)

**Table 8.1 Allowable design wheel (kN) per stringer, strict case, two-layer deck of 20 cm, stringers at 0.7 m**

| Span \ Diameter | 24 cm | 28 | 30 | 32 | 34 | 36 | 40 |
|---|---|---|---|---|---|---|---|
| 2 m | 10.9 | 18.0 | 22.4 | 27.4 | 33.1 | 39.5 | 54.7 |
| 3 m | 6.2 | 10.8 | 13.7 | 17.0 | 20.7 | 24.9 | 34.9 |
| 4 m | 3.5 | 6.9 | 9.0 | 11.4 | 14.1 | 17.2 | 24.6 |
| 5 m | 1.6 | 4.2 | 5.9 | 7.7 | 9.9 | 12.3 | 18.0 |
| 6 m | 0.2 | 2.2 | 3.5 | 5.0 | 6.7 | 8.7 | 13.3 |

**Table 8.2 Posted gross wagon limit (t), same assumptions (script D)**

| Span \ Diameter | 24 cm | 28 | 30 | 32 | 34 | 36 | 40 |
|---|---|---|---|---|---|---|---|
| 2 m | 2.2 | 3.7 | 4.6 | 5.6 | 6.8 | 8.1 | 11.2 |
| 3 m | 1.3 | 2.2 | 2.8 | 3.5 | 4.2 | 5.1 | 7.1 |
| 4 m | 0.7 | 1.4 | 1.8 | 2.3 | 2.9 | 3.5 | 5.0 |
| 5 m | 0.3 | 0.9 | 1.2 | 1.6 | 2.0 | 2.5 | 3.7 |
| 6 m | 0.04 | 0.5 | 0.7 | 1.0 | 1.4 | 1.8 | 2.7 |

For a 10 cm deck the capacities are slightly higher (script C: for example 4 m, 32 cm gives 12.4 kN instead of 11.4 kN). Table 8.2 is for a diameter measured at the small end at midspan, sound wood, no big knot in the middle third.

**Diameters needed for a posted gross load, strict case, 20 cm deck (scripts S, T, U):**

| Posted gross | 2 m | 3 m | 4 m | 5 m | 6 m |
|---|---|---|---|---|---|
| 1 t (light cart) | 20 cm | 23 | 26 | 29 | 32 |
| 2 t (farm wagon) | 24 | 28 | 31 | 34 | 38 |
| 3 t (loaded freight wagon) | 27 | 31 | 35 | 38 | 42 |

Compare the A06 pass-2 table for a 10 kN wheel (23, 26, 29, 31 and 33 cm for 2 to 6 m) and the A06 base table (30 to 35 cm for 3 to 4.5 m). The strict case with dead load needs more than the pass-2 table. Where the two A06 tables disagree, A06 resolves in favour of the larger. Over 6 m, do not use a single stringer; add a pier (A06).

**Worked example.** A 4 m bridge has six stringers measured at 32 cm at midspan, with a two-layer 20 cm deck. Table 8.2 gives 2.3 t gross (script F: 11.4 kN, 2.32 t). A loaded farm wagon of 400 kg plus 1,200 kg is 1.6 t: it passes with a margin of 1.45. A freight wagon of 3 t gross puts a design wheel of 14.7 kN on a stringer; the stress is 5.5 MPa (script F), above 4.5 MPa: **it fails the rating**. Post 2 t, or add a pier, or add a stringer and test for sharing.

**Scaling to other loads.** The required diameter scales with the cube root of the load for the same span and stress (A06 pass 3 E-6). A 15 kN wheel needs 1.14 times the diameter of a 10 kN wheel; a 20 kN wheel 1.26 times. Anything over a 3 t gross wagon: add a pier rather than enlarging a single stringer.

### 8.5 Rot and defect reductions

Rot, checks and knots cut strength much more than their size suggests, because the outer fibres carry the most bending. A log with a rotten rim of depth r has the strength of a log of diameter D − 2r (rough rule; `[UNVERIFIED]`). For the 4 m, 32 cm example (script R, strict, deck 20 cm):

**Table 8.4 Rating with rot depth r**

| Rot rim r | Effective diameter | Posted gross |
|---|---|---|
| 0 | 32 cm | 2.3 t |
| 1 cm | 30 | 1.8 t |
| 2 cm | 28 | 1.4 t |
| 3 cm | 26 | 1.0 t |
| 4 cm | 24 | 0.7 t |
| 6 cm | 20 | 0.2 t |

A bridge with a 3 cm rim of rot posted for 2.3 t is overloaded by a factor of 2. Therefore: probe at every inspection; where the awl goes in more than 6 mm, either rate by the reduced diameter or close to vehicles. A big knot or check in the middle third halves the strength (A06). A hollow or punky heart means the log is condemned.

### 8.6 Deck plank rating (script H)

A plank 25 cm wide carrying a wheel between stringers has an allowable design wheel P = 4 σ S / L, S = b t² / 6, σ = 4.5 MPa:

| Thickness | 0.6 m span | 0.7 | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|---|
| 8 cm | 8.0 kN | 6.9 | 6.0 | 5.3 | 4.8 |
| 10 cm | 12.5 | 10.7 | 9.4 | 8.3 | 7.5 |
| 12 cm | 18.0 | 15.4 | 13.5 | 12.0 | 10.8 |
| 14 cm | 24.5 | 21.0 | 18.4 | 16.3 | 14.7 |

A plank carrying the full 10 kN design wheel needs about 10 cm at 0.7 m and 12 cm at 0.9 m. The A06 rule is thickness at least spacing divided by 7: 10 cm at 70 cm, 12.9 cm at 90 cm (so the A06 table entry "12 cm at 90 cm" is 7 % under the rule; use 13 cm or hold spacing to 84 cm). Use the true as-sawn or split minimum, not the nominal. A second lengthwise wear layer spreads the load.

### 8.7 Culvert and arch

A stone box culvert: the A06 re-check gives a wheel stress in a 12 cm slab on a 0.60 m gap of 0.44 MPa under 23 kPa of cover and wheel load; the strength of the slab is not known; 10 cm slabs should not span more than about 0.8 m; reject any slab with cracks, shale layers or bed planes parallel to the face; and log culverts are rated like stringers with a cover of at least 45 cm of fill (A06). Rate by the A06 chapter and post the same limit as the bridge. A stone arch is rated by its builder from the A06 notes; the route keeper watches for a sinking crown or cracks at the quarter points. Both are `[UNVERIFIED]`.

## 9. Fords, ferries and ice as links in the route

### 9.1 When to use a ford

A ford is the cheapest crossing and the most dangerous. Use one only where the bottom is firm gravel or rock, the water is slow and shallow, and the banks are gentle on both sides.

### 9.2 Ford rules

1. **People on foot**: water below the knee (about 30 cm at most); **never** above the knee; never in spring flow, after heavy rain or at thaw. Moving water above 15 cm can knock a person down.
2. **Wagons**: depth below the axle and at most 60 cm; firm bottom; slow current.
3. **Speed of the stream**: float a chip over a measured 10 m and time it (script K): 10 seconds is 1.0 m/s, 6.7 seconds 1.5 m/s. At 1.5 m/s (about a brisk walk) or faster, no ford. A06: refuse above about 1.5 m/s.
4. **Mark the line** with poles on both banks; probe on foot with a pole from upstream with a safety rope held from the bank (chapter 1 section 2.5, rule 9).
5. **Re-measure the depth** before each day's crossing; record on the crossing log.
6. **Gravel the approach** so wheels do not dig in; fill the ruts after each spring.

### 9.3 Ferries and ice

Cable and reaction ferries are rated and operated by chapter 8. Their limits (stream speed, rope diameter and anchor strength) take the route keeper's decision out of the hands of the carter: a closed ferry is closed. Ice routes are rated by chapter 5; the minimum thicknesses of chapter 1 section 2.4 apply, and the route is closed by the route keeper at break-up. The "Can I cross it?" card (A06 pass 3 E-1) is reproduced in section 15.

## 10. Testing a bridge

1. **Walk it** and watch for flexing, creaking or new gaps.
2. **Cross with an empty cart.**
3. **Cross with a loaded cart at walking pace**, one person standing clear to the side watching the stringers, nobody under the bridge.
4. **Static test (stiffness, not strength).** Pre-set the deflection string. Stack on one stringer at midspan a test mass of 5/8 of the design load (a midspan point load of 5W/8 reproduces the midspan sag of a uniform load W, A06 ch 1). Read the sag to the nearest millimetre. **Warning level**: sag more than L/200 (2 cm at 4 m), creaking, a split, or any permanent set on unloading. Stop and report.
5. **Measure sharing.** Put the full test load on one stringer at midspan and read that stringer and its neighbours. The ratio of the neighbour's deflection to the loaded one shows how much the deck shares. Record the result; only after a written measurement may the shared-case posting (script E) replace the strict one.
6. **Record** date, load, sag, observer and result on Form D07-6B.

The test does not prove the log is sound; it proves only that the bridge did not move more than the limit under that load. Always probe for rot (section 8.5) separately.

## 11. Posting and enforcing limits

1. **Post the limit** at both ends on a board with the load in tonnes gross, the date, the span and the rating basis ("strict, A06"), and the spring reduction.
2. **Halve the limit during thaw** (A06 pass 2 B.3): a bridge posted 2.3 t is posted 1.15 t from the first thaw until the route keeper lifts it.
3. **Weigh or estimate every loaded vehicle that crosses** if it is near the limit (chapter 10 section on mass estimation).
4. **Rule for heavy loads**: unload and relay across, or use a different route, or cross one wheel at a time with a test. Do not "chance it".
5. **The route keeper may close** any crossing at any time. The community's rules (A08) must say who can open it again.
6. **Record every crossing near the limit** on the crossing log.

## 12. Strip maps, distance tables and route cards

### 12.1 The strip map

A strip map is a long narrow drawing of the route as a ribbon. It shows, to scale along the ribbon: the centreline; each station number with its distance from the start; every grade steeper than 5 % marked with an arrow pointing uphill and the per cent; surface classes by season; bridges, fords, culverts, ferries, ice sections with their ratings; water points, depots and passing places; hazards (a soft place, a sharp curve, a blind rise). Scale 1 cm to 100 m is easy to draw on a long paper strip; keep it on a roller or folded as a concertina in a case. Each carter and each relief carries a copy (chapter 11). The reference atlas and general mapping are in A10 and A07 ch 5.

### 12.2 Distance and time table

For each pair of depots or settlements record the distance in km, the travel time at a loaded walking pace of 4 km/h (24 km in 6.0 hours; at 5 km/h 4.8 hours, script M), the empty time, the day stages and the overnight places. Keep two tables: summer and winter, because the routes differ.

### 12.3 Route card (Form D07-6C)

One card for the whole route, carried on the vehicle:

```
ROUTE CARD  route ____ from ____ to ____ total km ____
Ruling grade up ___ %  Steepest descent ___ % at km ____
Self-running grade this season ___ %  Limit grade (snow/ice) ___ %
Posted bridge limit (lowest): ____ t gross at km ____
Fords: km ____ depth ____ cm  last checked ____
Ice/ferry sections: km ____ status ____
Water: km ____ ____ ____    Depots: km ____ ____
Closed by: ______ Opened by: ______ Spring limit ___ t from ____
Trip note left with ______ Return by ______ Turn back by ______
```

## 13. The inspection round

Walk or ride the whole route at least monthly in season, and after every storm, flood or thaw. On each round, check and record:

- **Surface and drainage**: crown, ruts, ditch inverts clear of leaves, snow and debris, cross-drains spilling clear, culvert openings unblocked and beaver dams removed from inlets; ruts filled with gravel; overhanging branches cut back (A06 monthly checklist).
- **Grades and curves**: slumps, washouts, new soft spots.
- **Bridges**: awl probe every stringer end, mudsill and pier log (more than 6 mm is rot); new splits from frost especially at ends; sag against last year's mark (string and rule); brush, drift and old ice cleared from piers and under the deck; abutment fill for slumps or washouts; lifted deck planks re-pegged; ice-relief channel upstream if jam history exists; the posted limit legible.
- **Fords**: depth, bottom, markers, approaches.
- **Ferries and ice**: per chapters 8 and 5.
- **Signs**: the posted limits and spring closures current.

In March, before break-up: the pre-spring bridge checklist (A06 pass 2 B.3), the highest ice-jam scar and flood mark recorded (date and height), clearance of at least 60 cm under the bridge timbers above the highest known flood and jam, the posted limits halved and the ferry cable slackened or taken down. After break-up: inspect piers, abutments, scour and approaches; refill ruts; re-crown.

## 14. Failure modes and troubleshooting

| Failure | Cause | Warning | Action |
|---|---|---|---|
| Stringer cracks at midspan | Overload; dead load omitted; knot or rot in middle third | Sag over L/200; widening checks | Unload; close; add stringers or a pier; resize by section 8.3 |
| Stringer end splits or crushes | Notch, small bearing, soil contact | Awl over 6 mm | Cut back to sound wood; adze a 100 mm seat; air gap |
| Plank breaks | Too thin for spacing | Deflection under a foot | Replace; thickness at least spacing / 7 |
| Abutment slumps | Scour, flood undercutting | Gap at approach | Refill gravel; toe stones |
| Culvert plugged | Small opening; no rack; beaver | Ponding at inlet | Enlarge; rack; spillway dip |
| Road washes out | Culvert too small or inlet blocked | Water over the surface | Stop traffic; A06 repair |
| Ruts and mud | Wet fines; thin gravel | Standing water | Gravel; crown; cross-drains; keep wagons off in break-up |
| Bridge deck bounces | Loose planks; too few stringers; rot | Visible bounce | Re-peg; add stringers; test and re-rate |
| Ford too deep | Rain, melt | Stick outpaces a walk | No crossing; wait |
| Posted limit ignored | No enforcement | Heavy wagon on a light bridge | Community rule; board and closure (A08) |
| Loaded wagon runs away on a pitch | Grade above self-running limit; no brake | | Post "walk and brake" at the top; chapter 2 |

## 15. Forms and cards

**Form D07-6A Stretch sheet**: Station ____ km ____ Surface class (A B C D S I) summer ____ winter ____ Grade % (rod lift cm) ____ Width m ____ Obstacle ____ Rating t ____ Notes ____ Date ____ Signed ____

**Form D07-6B Bridge and crossing log**: Bridge name/km ____ Span m ____ Stringers n ____ Diameter at midspan cm ____ (each) Species ____ Deck thickness cm ____ Rot probe mm (each end) ____ Sag mm ____ Posted t ____ Rating basis ____ Test: load ____ kg sag ____ mm permanent set ____ Neighbour deflection ratio ____ Inspector ____ Date ____ Next inspection ____

**Crossing card** (A06 pass 3 E-1, reproduced; print and nail at every ford and bridge):

```
CROSSING CARD
BRIDGE  Load limit on board: ____ t  Date ____
        Awl probe: over 6 mm in = ROT. Do not cross loaded.
        Sag over span/200 (2 cm on 4 m): STOP, report.
        Any new crack, lifted plank or leaning pier: STOP.
FORD    Knee-deep on a person: DO NOT WADE.
        Spring flood, thaw or after heavy rain: NO FORDING.
ICE     See chapter 1 table; measure today; no measurement, no crossing.
EVERY CROSSING: rope, pole, a second person on the bank.
FALLEN IN: shout, throw a rope or pole, lie flat.
```

## 16. Summary (one-page card)

```
Ruling grade: from ch 2 table 6.2; descents: 100 x Crr % or limit grade.
Hill cost: rise / Crr metres of level road.
Bridge: P_allow = 4(4500 x 0.0982 D^3 - wd L^2/8)/L  (kN, D and L in m,
  wd = 7 x 0.785 D^2 + 7 x deck x spacing, kN/m); post gross t = 0.204 x P_allow.
Strict case, 4.5 MPa, weight of bridge included. Posted t halves in thaw.
Awl > 6 mm = rot: rate by D - 2 x rot depth, or close.
Ford: knee, 60 cm, 1.5 m/s, never in flood. Walk the route monthly.
```

## 17. What does not transfer between regions

Frost depth, break-up dates, flood marks and ice-jam levels, timber species and their strengths, soil bearing, and the dates of the road season are regional. Re-derive them by local record and by the field tests of this chapter. Central Alberta (regional): freeze-up and snow roads from about December to March, break-up in April and May, glacial clay that turns to gumbo when wet, rivers that freeze and jam. In mountains, grades dominate (section 5), floods are short and violent, and washouts replace rot as the killer. In coastal and wet regions, rot and scour come faster, and inspection must be more frequent.

## 18. Figure list

- **Figure 6.1** A strip map of a 12 km route with station numbers, grades, surface classes, a ford, a bridge and a depot.
- **Figure 6.2** The 2 m grade rod and block, and the 3 m board with plumb bob, with lift table.
- **Figure 6.3** Equivalent level distance of a climb: a hill drawn as a rise h and a level length h / Crr.
- **Figure 6.4** Off-tracking of a four-wheel wagon on a curve, with the L² / 2R offset marked.
- **Figure 6.5** Section of a log stringer bridge with wheel, midspan moment, deck, air gap, mudsill and flood clearance (cf. A06 plate P06).
- **Figure 6.6** Chart of posted gross load (Table 8.2) against diameter for each span.
- **Figure 6.7** The awl probe at a stringer end and the rot rim reduction (diameter D − 2r).
- **Figure 6.8** Bridge test: string, rule at midspan, test mass on one stringer, people clear.
- **Figure 6.9** Route card and crossing card layouts.

## 19. Verification notes

| Item | Status | Basis | Still needed |
|---|---|---|---|
| Bending, section modulus and dead-load algebra | Calculation-verified | `ch06_calc.py` table A reproduces the A06 re-check values (3.77, 4.52, 4.89 MPa and others) | Independent review |
| Design wheel 10 kN and 1.5 impact, 2/3 axle share | `[UNVERIFIED]` | A06 pass 2 and its original text | Local wheel and axle weights |
| 4.5 MPa design stress; 7 kN/m³; E 8,000 MPa | `[UNVERIFIED]` | A06 ch 1 planning values | Test of local timber |
| Strict-case rating tables | Calculation-checked; assumptions `[UNVERIFIED]` | `ch06_calc.py` B to E | Load test; engineer review |
| Load-sharing factor 0.6 | `[UNVERIFIED]` guess | A06 | Measure (section 10.5) |
| Rot rim rule D − 2r | `[UNVERIFIED]` | Rough mechanics | Test |
| Deck plank table | Calculation-checked | `ch06_calc.py` H | Test |
| Spring halving of limits | `[UNVERIFIED]` | A06 pass 2 B.3 | Local experience |
| Ford limits (30 cm, 60 cm, 1.5 m/s, 15 cm knockdown) | `[UNVERIFIED]` | A06 | Verify against published flood-safety guidance |
| Off-tracking formula | Geometry | Standard small-angle approximation | Trial |
| Crown and widths | A06 values, `[UNVERIFIED]` | A06 | Local practice |

Sources: `central-alberta-library/v06-c05-roads-bridges-fences-mills.md` Parts 2 and 3 (sections 2.1, 2.2, 2.7 to 2.9, 3.1, 3.2, 3.3, 3.7, 3.9) with pass-2 addendum B.1 to B.3 and pass-3 addendum B (resolution table), E-1, E-6 and E-7; `development/A06/A06-ch5-20261203T223436Z-roads-culverts-bridges-ice-ferry-calc-recheck.md` sections 10.1 to 10.5 (grade and haul, culvert cover, stringer with dead load, plank); `central-alberta-library/v05-c05-transportation.md` section 2.5 and 3.3 (hills, ice) only (its section 6 road material was not re-read in this run); chapter 2 of this volume. No outside source was consulted in this run and no web lookup was made.
