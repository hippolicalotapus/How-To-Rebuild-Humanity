# D07 Chapter 2: Moving loads: resistance, grade, payload and braking

Volume D07 Transportation and Logistics Engineering. Chapter status: complete draft, written 2026-12-05 by task W16. Not specialist-reviewed and not field-tested on a road. Numbers marked `[UNVERIFIED]` were not checked against a primary source. Arithmetic was run by `manuscript/D07/calc/ch02_calc.py` (output `ch02_calc.out.txt`) and by the older `review/calc/D07_transport_calc.py`; both agree. This chapter folds in the whole of `development/D07/D07-ch1-20261204T080000Z-moving-loads-resistance-grade-and-braking.md`.

## Purpose and when to use this chapter

Use this chapter whenever you must answer one of five questions: how hard must a team pull to move this load on this surface and slope; how much can one animal or person sustain; at what slope does the load run away on its own; how much brake does the descent need and how far does a locked wheel take to stop; and what are this community's own resistance numbers, measured rather than quoted. Chapters 3 to 9 rate vehicles, animals, sleds, routes, rails, boats and engines with the formulas here. Read chapter 1 first; the safety card there governs everything below.

The method is arithmetic that one person can do on paper with a pencil: a total mass, a coefficient from a table (or measured), a slope, and the sustained pull of the animal. The inputs are uncertain by tens of per cent. The chapter therefore tells you where to add margin, which numbers to measure, and which results are only lower bounds.

## 1. Warnings first

These come from chapter 1, section 2.1, and are repeated because this chapter is the one that tells you how steep is too steep.

1. **A load on a slope is pushed downhill by its own weight whether or not anyone is pulling.** Above the self-running grade (section 6.3) it accelerates by itself. People cannot hold it, and an animal in front of it is run down.
2. **Snow and ice take the brake away.** A locked wheel or shoe on hard-packed snow cannot stop a load on a grade above about 15 %; on ice, above about 7 % (section 8.3). The real limits are lower. Do not take a loaded wheeled vehicle or sled down such a slope without sanding, rough-locking and a light-load trial.
3. **Stopping distances in this chapter are lower bounds.** They assume ideal sliding of the vehicle alone. A team, wet wood, a worn shoe and a driver's reaction all make real stops longer. Plan for at least twice the table figure and then test.
4. **Never test a brake halfway down a hill.** Test at the top, loaded, with the animals unhitched or a second brake in hand (section 11).
5. **Chock before you let go.** Two chocks under the downhill side of both wheels of one axle, every time, even on gentle ground (chapter 1, section 4.1).
6. **Do not overload an animal as a method.** Table figures are sustained working loads. Short bursts above them are for a pitch, not for a day, and the stop signs in chapter 1 section 2.3 end the work.
7. **A resistance table is not a bridge or ice rating.** What a bridge, a culvert or ice will carry is in chapters 5 and 6. A load that the animal can pull may still break the bridge.
8. **Starting a load takes more force than keeping it moving.** The extra is not quantified here (`[UNVERIFIED]`); budget margin and let the team take up slack gently.

## 2. Prerequisites and cross-references

- Chapter 1 of this volume (safety, units, grade, the tonne-kilometre).
- A07 ch 2 and ch 3 for the arithmetic and the triangle; A07 ch 4 for length, mass and time; A07 ch 6 for force and the inclined plane.
- A02 (draft-power chapter) for sustained draft, the steelyard draft meter and welfare signs; this chapter uses the figure and cites A02 rather than repeating the animal-care detail. Chapter 4 of this volume gives harness and team design.
- Chapter 3 for wheel diameter, axles and brakes as built things; chapter 5 for sleds and snow roads; chapter 7 for rail; chapter 6 for route grades and ratings.
- A04 for forged shoes and tyres; D05 for bearing fits.

## 3. Materials and tools, with substitutions

| Item | Use | Substitute |
|---|---|---|
| Spring balance or steelyard draft meter, range at least 1,000 N | Measure pull in the line of draft | A steelyard made from a bar and known masses (A02 gives the draft meter). Calibrate with known masses. |
| Weighing facility for vehicle and load | Total mass | Weigh in parts; wagon from a platform or a steelyard on a tripod; loads by sack count. Estimate by volume times density (chapter 10) if you cannot weigh. |
| Straight rod, 2.000 m, and block | Grade gauge | A straight board with a plumb bob (section 9) |
| 100 m measuring line, marked every 10 m | Test course | Pace count, calibrated on a known 100 m |
| Watch or pendulum | Speed | A07 ch 4 pendulum; count a steady pace |
| Chocks, two pairs | Safety | Hardwood wedges with a ring and cord (chapter 1 section 4.1) |
| Tallow, lard | Hub lubrication | Chapter 3 gives greases |
| Paper and pencil, Form D07-2A (section 16) | Record | Any ruled sheet |

## 4. The quantities and the idea in one page

Mass m in kilograms (kg), including the vehicle. Weight W = m g, with g = 9.81 m/s². A force in newtons (N); 1 kilogram-force is 9.81 N, and a force of 100 N is about 10.2 kgf. Grade is rise over run times 100; at small slopes the angle in radians is nearly the grade divided by 100.

Moving a load costs a fraction of its weight. On a level surface the pull is **F = Crr × m × g** for a wheeled load (Crr, the coefficient of rolling resistance) and **F = μ × m × g** for a sliding load (μ, the coefficient of sliding friction). On a slope the weight adds **m g sin θ** whatever the surface. The whole formula is

**F = m g (Crr cos θ + sin θ)**, with θ = arctan(grade / 100).

Everything else follows from it. Divide the animal's sustained pull by m g (Crr cos θ + sin θ) and you have the largest total mass it can sustain. Set the expression to zero and you have the grade at which the load pulls itself. Reverse the sign and you have the force the brake must supply.

Three rules of thumb to remember: (1) on a gentle road each 1 % of grade adds about the same pull as 1 % of Crr, so a 5 % grade on a road of Crr 0.05 doubles the pull; (2) the wheel turns the large sliding friction of a load on the ground into small friction at the axle and a small rolling term, which is why a hand cart beats a drag; (3) the load limit of a route is set by its worst pitch, not by its average.

## 5. Resistance coefficients

All values are dimensionless force divided by weight. They are literature values read from secondary web pages on 2026-12-04 (see section 18, sources S1 to S4); the primary books were not read. Almost all were measured on rubber tyres or on steel wheels on steel rail. The only values directly about iron-tyred wooden wheels on earth roads are the nineteenth-century stage-coach range, 0.0385 to 0.073. All carry `[UNVERIFIED]` for use with wooden wheels until you measure your own (section 10).

**Table 5.1 Rolling and sliding coefficients**

| Case | Crr or μ | Source |
|---|---|---|
| Steel wheel on steel rail, modern | 0.001 to 0.0024 | S2 |
| Mine car, cast-iron wheels on steel rail | 0.0019 to 0.0065 | S2 |
| Dirty tram rail | 0.005 | S2 (marked "citation needed" there) |
| Rolled gravel, car tyre | 0.02 | S1, S3 |
| Unpaved road, car tyre | 0.05 | S3 |
| Medium-hard soil, car tyre | 0.04 to 0.08 | S1 |
| Stage coach, dirt road to soft snow | 0.0385 to 0.073 | S2 |
| Field, tyres | 0.10 to 0.35 | S3 |
| Loose sand, car tyre | 0.2 to 0.4 | S1 |
| Sliding: steel on ice | 0.02 (kinetic) | S4 |
| Sliding: waxed wood on wet snow | 0.1 (kinetic) | S4 |
| Sliding: wood on wood | 0.3 (kinetic) | S4 |
| Locked wheel or shoe, dry earth road | 0.65 | S3 |
| Locked wheel or shoe, wet earth road | 0.40 to 0.50 | S3 |
| Locked wheel or shoe, hard-packed snow | 0.15 | S3 |
| Locked wheel or shoe, ice | 0.07 | S3 |

The older Vol 5 ch 5 table (central Alberta library) gives wagon resistance as a share of total weight: smooth hard road 2 to 3 %, gravel or packed earth 3 to 5 %, soft dirt or wet gravel 8 to 15 %, deep mud, loose sand or deep snow 15 to 30 % or more, packed snow with runners 3 to 8 %, hard ice 1 to 3 %. These are in the same range as Table 5.1 and are all `[VERIFY]`. The A06 chapter uses 0.04 for gravel and 0.10 for soft earth. This chapter's worked values use **Crr 0.0065 for rail, 0.02 for rolled gravel, 0.05 for an unpaved road and 0.08 for medium soil**, and where a road is mud, spring thaw or soft ground the worst-case values 0.10 to 0.30.

Two points about the numbers. First, a tyre or wheel that sinks into soft ground has a much larger Crr; wide tyres and large wheels lower it (chapter 3). Second, the coefficient changes with season: thaw mud raises it sharply, a frozen road lowers it, and the same road after rain can double it. A coefficient is a measurement of this road, this wheel and this day.

## 6. Formulas, tables and worked examples

Units are kg, m, s, N; g = 9.81 m/s².

### 6.1 Draw force on a grade

**F = m g (Crr cos θ + sin θ)**, m the total of vehicle and load.

Worked example. A 1,000 kg total on an unpaved road, Crr 0.05, level: F = 0.05 × 1,000 × 9.81 = 490.5 N. At 5 %, θ = 2.862°, cos θ = 0.99875, sin θ = 0.04996: F = 9,810 × (0.05 × 0.99875 + 0.04996) = 980 N. The grade doubled the pull.

**Table 6.1 Force, newtons, for 1,000 kg total (script A)**

| Surface (Crr) | 0 % | 2 % | 5 % | 10 % | 15 % |
|---|---|---|---|---|---|
| Rail (0.0065) | 64 | 260 | 554 | 1,040 | 1,518 |
| Rolled gravel (0.02) | 196 | 392 | 686 | 1,171 | 1,649 |
| Unpaved road (0.05) | 490 | 687 | 980 | 1,464 | 1,940 |
| Medium soil (0.08) | 785 | 981 | 1,274 | 1,757 | 2,231 |
| Soft sand (0.30) | 2,943 | 3,139 | 3,429 | 3,905 | 4,366 |

For a different mass multiply by m / 1,000. A 2,000 kg wagon on gravel at 10 % needs 2 × 1,171 = 2,343 N. Compare the A06 figure of 1.37 kN per tonne at 10 % on gravel with their coefficient 0.04: the difference is the coefficient (0.02 here), not the method.

### 6.2 Payload per animal

The sustained pull of a working animal is taken as **F_s = k × m_animal × g** with k = 0.10 (10 % of body weight; A02 gives the range 10 to 12 % and the source). Then the **total mass limit** is

M = F_s / (g (Crr cos θ + sin θ)), and **payload = M minus the vehicle's own mass (tare)**.

Worked example. A 500 kg animal, k = 0.10: F_s = 0.10 × 500 × 9.81 = 490.5 N. Unpaved level road: M = 490.5 / (9.81 × 0.05) = 1,000 kg. With a 150 kg cart the payload is 850 kg. At 5 %: M = 490.5 / (9.81 × 0.0999) = 500 kg, payload 351 kg (script C). At k = 0.12 the level payload is 1,050 kg.

**Table 6.2 Payload in kg, one 500 kg animal, k = 0.10, 150 kg cart (script B)**

| Surface (Crr) | 0 % | 1 % | 2 % | 5 % | 10 % |
|---|---|---|---|---|---|
| Rail (0.0065) | 7,542 | 2,880 | 1,737 | 736 | 322 |
| Rolled gravel (0.02) | 2,350 | 1,517 | 1,100 | 565 | 269 |
| Unpaved road (0.05) | 850 | 683 | 564 | 351 | 185 |
| Medium soil (0.08) | 475 | 406 | 350 | 235 | 129 |
| Soft sand (0.30) | 17 | 11 | 6 | 0 | 0 |

At k = 0.12 the unpaved road row is 1,050, 850, 707, 451 and 252 kg (script B). The rail row ignores track and wagon strength, curves, starting force and brakes, and is an idealised ceiling; it is used in chapter 7 with those limits applied.

Read the table the way a route keeper does. The **column for the worst pitch** is the one that matters. On a road that is mostly level but has one 8 % pitch, the load is set by that pitch unless a second animal is hitched there or the load is split at the foot (section 7.3). In the example of script K, a 500 kg animal on an unpaved road with an 8 % pitch can take a payload of only 236 kg, though it could take 850 kg on the level.

A load is also limited by what the axle, wheel and road bed can bear, by bridges (chapter 6), and by the animal's heart and feet. For a short steep pitch, sustained draft is not the limit: the animal can exceed it briefly. The A02 source records 22 to 24 % of body weight for 3.5 hours in wet paddy, but not for a day. This chapter gives no planned overload.

### 6.3 Self-running grade

A wheeled load descends by itself at steady speed when tan θ = Crr cos θ, that is, when the grade in per cent exceeds 100 × Crr: **0.65 % on rail, 2 % on rolled gravel, 5 % on an unpaved road, 8 % on medium soil**. Above that grade the load accelerates unless a hold-back works.

This is the fact most often forgotten. A 5 % grade is a gentle slope to walk, and it is exactly the grade at which a wagon on an ordinary earth road starts to run. On gravel it needs a hold-back at 2 %. Mud or thaw raises Crr and lowers the self-running grade only in the sense that the load needs more pull, so the same slope may hold a wagon in spring and run it in summer.

### 6.4 Maximum grade for a given load and animal

Solve F_s = m g (Crr cos θ + sin θ) for θ. For a 500 kg animal on an unpaved road (script D): a 600 kg total mass can be sustained up to a grade of about 3.3 %; 800 kg up to about 1.3 %; 1,000 kg only on the level; 1,200 kg cannot be sustained even on the level. A loaded wagon of 2,000 kg needs two animals of that size on the level, and more on any grade (chapter 4 for teams and eveners).

### 6.5 Hold-back force and braking

The force the animal's breeching and the brake together must supply to hold steady speed downhill is

**F_b = m g (sin θ - Crr cos θ)**.

For 1,000 kg and Crr 0.05 (older script T5): 2 % none (the wagon still needs 294 N of pull to keep moving), 5 % none, 10 % 488 N, 15 % 970 N. For a loaded 2,000 kg wagon with Crr 0.05 (script E): 3 % none (it still needs a pull of 392 N), 5 % about 0, 8 % 587 N, 10 % 976 N, 12 % 1,364 N, 15 % 1,940 N.

Worked example. The 2,000 kg wagon at 10 % must have 976 N of holding force. A horse in breeching can safely hold back a share of that, no more than its sustained pull (about 490 N for a 500 kg animal, which is already used up as pull on the level), so a brake of at least 500 N is needed, and the margin in section 8.4 says to make it several times larger. A block brake on a 0.5 m wheel with a 6 to 1 lever and 300 N on the handle presses the block with 1,800 N; with a block-on-tyre friction of 0.3 (assumed `[UNVERIFIED]`) the retarding force at the rim is 540 N (script H). That is barely enough for this descent. Therefore: brake on both rear wheels, drag shoe or rough-lock as well, or unload, or take a longer route.

### 6.6 Locked-wheel stopping distance

For a locked wheel or shoe sliding on a surface with friction μ on grade θ, the deceleration is a = g (μ cos θ - sin θ). The distance is **d = v² / (2 a)**. If a is zero or negative the load cannot be stopped by sliding on that surface. The grade at which a just stops the load is tan θ = μ, that is a grade of 100 μ % (script G): dry earth about 65 %, wet earth 40 %, hard-packed snow 15 %, ice 7 %.

**Table 6.6 Stopping distance in metres, locked wheel, no reaction time (older script T6); "-" cannot stop**

| Speed 8 km/h (2.22 m/s) | 0 % | 5 % | 10 % | 15 % |
|---|---|---|---|---|
| Dry earth (0.65) | 0.39 | 0.42 | 0.46 | 0.51 |
| Wet earth, low end (0.40) | 0.63 | 0.72 | 0.84 | 1.02 |
| Hard-packed snow (0.15) | 1.68 | 2.52 | 5.06 | - |
| Ice (0.07) | 3.60 | 12.60 | - | - |

At 4 km/h the distances are one quarter of these. Adding a one-second reaction time (the vehicle travels v × 1 s before the brake bites), the total distances in script F become, at 8 km/h: dry earth 2.6 m, wet earth 2.9 m on the level and 3.2 m at 15 %; hard snow 3.9 m, 4.7 m at 5 %, 7.3 m at 10 %; ice 5.8 m on the level and 14.8 m at 5 %. At 4 km/h: dry earth 1.2 m; ice 2.0 m level and 4.3 m at 5 %. Reaction distance dominates on good ground, which is why a walking pace (chapter 1 section 2.1 rule 6) is safer than a trot, and the sliding distance dominates on ice.

The consequence is a go/no-go rule. For a given season, find the limit grade (section 8.3). Do not drive a loaded wagon on a pitch steeper than the limit grade for that surface, and keep a margin of 3 percentage points below it (so about 12 % on hard snow and 4 % on ice). Unload and carry, use sand or ash, chain-lock the wheels, or choose another route.

### 6.7 Sleds and snow

For a sliding load, F = μ m g on the level, plus m g sin θ on a grade. For 1,000 kg on the level: steel runners on ice (μ 0.02) 196 N; waxed wood on wet snow (0.1) 981 N; wood on wood or a sled on bare ground (0.3) 2,943 N. A wheeled load with Crr 0.05 needs 490 N, and the stage-coach worst case on soft snow (0.073) 716 N. An iced track with steel runners therefore beats wheels by about 2.5 to 1; a plain wooden sled on snow is worse than wheels on a good road. Sled design, runner shoeing and snow roads are in chapter 5. Ice also brakes poorly, so ice routes need sanded descents.

### 6.8 Axle friction

The wheel's resistance has two parts: the road and the axle. A wheel of radius R on an axle of radius r with axle friction μ_a adds about μ_a r / R to the coefficient. For R = 0.5 m and r = 0.04 m, dry metal on wood (μ_a 0.3) adds 0.024; a well-greased iron bearing (taken as 0.03, a stand-in) adds 0.0024. The saving, 0.0216, is 43 % of a road coefficient of 0.05. The two are not strictly additive, because field coefficients already contain bearing losses. The practical lesson stands: dry hubs cost a large share of the pull, and grease is worth more than most road repairs. The figures are not measured for wooden hubs (`[UNVERIFIED]`). Bearing and grease design is in chapter 3.

### 6.9 Wheelbarrow and hand cart

By the lever law, the hand force is W a / b, where a is the distance of the load from the axle and b the hand's distance. For a 100 kg load, a = 0.4 m, b = 1.2 m: 100 × 9.81 × 0.4 / 1.2 = 327 N (33 kgf) in the hands, and the wheel takes 654 N. Moving the load 0.1 m toward the wheel cuts the hand force to 245 N, a 25 % reduction (script I). For the rolling force use Table 6.1 with the total mass. Wheel size and tyre softness change Crr, but no verified numbers are given here (chapter 3).

### 6.10 Ramps and inclined planes

Dragging a load up a ramp of grade G uses the same formula with sliding μ. A 600 kg barrel pulled up a 1 in 4 ramp (25 %) with μ 0.3 sliding needs 3,141 N; on rollers with an effective μ of 0.05 (assumed), 1,713 N (script M). The ideal mechanical advantage is the slope length divided by the rise (A07 ch 6; MECHANICS-001 item 054), but friction can double the force. Chapter 10 treats loading ramps, skids and rollers in full.

### 6.11 Day range, work and power

The best documented day for a sustained working animal is about 24 km in 7 working hours including 2 hours of rest, held for three consecutive days (a secondary summary of a study of Japanese ponies at 10.5 % of body weight, via A02; `[UNVERIFIED]` as to species and load). At 24 km a day (script J):

- unpaved level, payload 850 kg: 20.4 tonne-kilometres per day;
- unpaved at 5 %, payload 351 kg: 8.4 t-km per day;
- rolled gravel level, payload 2,350 kg: 56.4 t-km per day;
- rail level, payload 7,542 kg: 181 t-km per day (idealised).

Days of one animal to move M tonnes over D km = M D / (t-km per day). Moving 8 tonnes over 24 km at 20.4 t-km per day takes 9.4 animal-days. These are ceilings from a different animal, load and road; plan with a margin of at least 25 %, and treat a loaded return trip and rest days as additional.

Power, for a feel: 490 N at 4 km/h (1.11 m/s) is about 545 W. Chapter 4 gives animal ratings; do not use this figure to rate an engine.

## 7. Method: from a route to a load plan (numbered steps)

1. Walk the route with the 2 m grade rod (section 9). Mark every pitch steeper than 5 %, every soft spot, every ford or bridge. Record on Form D07-2A.
2. Record surface and season for each stretch. Pick Crr from Table 5.1 or, better, from your measurement (section 10).
3. Weigh or estimate the empty vehicle and the animal. Compute F_s (section 6.2).
4. For each stretch, compute M and the payload (section 6.2). The **lowest payload on the route sets the load** unless you plan to double-team or split the load at that stretch.
5. For each descent steeper than 100 × Crr per cent, compute the hold-back (section 6.5) and check the brake and breeching against it. If the descent is above the limit grade for the season (section 6.6), do not drive it loaded.
6. Check bridges, culverts, fords and ice against chapters 5 and 6. A load that the animal can pull may not be a load the bridge will carry.
7. For any pitch above the load limit: add a second animal (chapter 4), unload and relay (section 7.3), or find another route.
8. Record the real pull, speed and time on the sheet and compare with step 4. Correct the table values to match.

### 7.1 Standard variant

Spoked wheels with iron tyres and greased hubs, harness with breeching, wagon brake and a drag shoe. Use the measured Crr for each road, and weigh loads.

### 7.2 Resource-constrained variant

One-axle carts, wheelbarrows and sleds; grade checked with the 2 m rod; brake by drag shoe or rough-lock; loads estimated by volume. Use Table 6.2 with k = 0.10 and take 20 % off the payload for uncertainty.

### 7.3 Emergency variant

People carry and drag. Use sled and wheelbarrow figures (sections 6.7, 6.9). No wheel-making is needed. Person pack loads have no verified source in this chapter: do not exceed what a person can carry without pain or change in gait, and rest often. Where one pitch exceeds the animal's limit, relay: take half the load to the top, return, take the rest. The extra trips cost time but not safety.

## 8. Worked examples

### 8.1 A farm wagon on a hill

A wagon of 400 kg carries 1,200 kg of grain, drawn by two animals of 500 kg each. The track is an unpaved road, Crr 0.05, with a 2 km stretch at 6 %. Total mass is 1,600 kg. Pull needed on the level: 0.05 × 1,600 × 9.81 = 785 N. At 6 % (θ = 3.43°, cos θ = 0.9982, sin θ = 0.0598): 1,600 × 9.81 × (0.05 × 0.9982 + 0.0598) = 15,696 × 0.1097 = 1,723 N. Two animals provide F_s = 2 × 490.5 = 981 N sustained. The ratio 1,723 / 981 = 1.76, so the team is 76 % over its sustained limit on the 6 % stretch. Solutions: a third and fourth animal (four animals give 1,962 N, adequate), or a payload of about 510 kg (M = 981 / (9.81 × 0.1097) = 911 kg, less 400 kg wagon = 511 kg), or relay in two trips. The descent has hold-back F_b = 15,696 × (0.0598 - 0.0499) = 157 N at 6 %: small, so the breeching can hold it, but the brake must still be tested.

### 8.2 The gravel road that runs a wagon

A wagon of 3,000 kg total on rolled gravel (Crr 0.02) descends a 4 % grade. F_b = 3,000 × 9.81 × (0.03997 - 0.02 × 0.9992) = 29,430 × 0.02 = 588 N. The animals cannot hold that as breeching, so the brake must supply most of it. Block brakes on both rear wheels at 540 N each give 1,080 N, enough, with a margin of 1.8. This is the kind of descent where a brake that has never been tested kills.

### 8.3 Ice and the limit grade

The limit grade for a locked wheel on ice is 7 %. A loaded sled on a 6 % ice-road hill is 1 point from the limit, and the sliding stop at 8 km/h and 5 % takes at least 12.6 m, 14.8 m with one second of reaction (scripts F and T6). The rule: no loaded sled or wagon on an iced hill steeper than 4 %; sand or ash the hill; rough-lock; drive at a walk; try with a light load first.

### 8.4 Margin on the brake

Because the real coefficients are tens of per cent uncertain and stopping needs the margin, require a brake that supplies **at least twice** the computed F_b at the design grade, and test it (section 11). Where that cannot be met, reduce the load or the grade.

## 9. Tools and how to make them

**Grade gauge.** A straight 2.000 m rod of dry timber, one end set on the ground and the other lifted on a block of height h until a spirit level, or a plumb line hung from a point on a cross-piece, shows the rod level. Grade % ≈ 100 h / 2.000. A 10 cm block gives 5 % (exact 5.01 %). Lifts for common grades: 5 % 10 cm, 8 % 15.9 cm, 10 % 19.9 cm, 12 % 23.8 cm (script N). To calibrate, set the rod on ground levelled with water in a trough. Alternative: the A06 3 m board with a plumb bob (15 cm of rise per 3 m is 5 %).

**Draft meter.** A steelyard (A02) or a spring balance in the line of draft. Calibrate with known masses (add a 25 kg sack at a time and record the reading).

**Drag shoe.** An iron or hardwood skid pan under one rear wheel, held by a chain to the frame. Forge from bar (D01, A04): a flat shoe with a hook and a chain loop. Never put the shoe under a wheel while the vehicle is moving fast; place it in advance at the top of the descent, with the wagon at a stand.

**Chocks.** Chapter 1 section 4.1.

## 10. Measure your own Crr (field test)

1. Choose a level straight course of 100 m. Walk it; it must have no bump.
2. Load the vehicle with a known mass (weigh in sacks), and write the total mass in kg.
3. Put the draft meter in the line of draft between the animal and the vehicle (or have two people pull with the meter between them).
4. Move at a steady walking pace (about 4 km/h). Read the meter at a steady speed, not at the start.
5. Crr = F / (m g). Worked example: 245 N on a 1,000 kg total is 245 / 9,810 = 0.025 (script L).
6. Repeat three times in each direction and average, to cancel wind and a small slope. Re-do after rain, thaw or greasing, and once each season.
7. Replace the table values in this chapter with your measured numbers on Form D07-2A, and use those.

For a sled, the same method gives μ. For a grade test, pull up a measured grade and subtract the slope term m g sin θ.

## 11. Inspection and tests

- **Hub temperature.** Hubs warm to the touch after 5 km mean dry or tight bearings; stop and grease (chapter 3).
- **Tyres and spokes.** Check tyre tightness and spoke play at each rest.
- **Brake test, loaded, at the top of every descent.** On the actual slope, with the load on, apply the brake with the team unhitched, chocked in front, and hold for one minute. Brake must hold. If it creeps, do not descend.
- **Chock test.** Two chocks on a 5 % slope with the empty wagon; it must not move (chapter 1 section 9.2).
- **Pull-force test once per season** (section 10).
- **Weigh the animal** at the start of each season (A02) so that F_s is current.

## 12. Failure modes and troubleshooting

| Symptom | Cause | Remedy |
|---|---|---|
| Animal lags, sweats | Load beyond Table 6.2, or coefficient higher than assumed | Reduce load; re-measure Crr; check harness fit |
| Wagon overruns team | Grade above self-running limit; no brake; brake untested | Brake, breeching, unload; test at the top |
| Brake fails on ice | μ too low | Sand the track; rough-lock; do not descend loaded |
| Hub overheats | Dry axle, dirt | Clean and grease; check fit (D05) |
| Wheel dishes or loosens | Felloes dried out; tyre loose | Retighten; soak; reset tyre (A04, chapter 3) |
| Axle breaks | Overload; notch; fatigue | Strengthen; do not exceed rated load (chapter 3) |
| Cart sinks | Crr too high on soft ground | Wait for frost; widen tyres; lay planks; reduce load |
| Load fine on level, stalls on a short pitch | Pitch above the animal's sustained limit | Double-team the pitch; relay; check starting force |
| Brake squeals and does not hold | Greasy block or tyre | Clean; replace block; do not use |
| Measured Crr much higher than table | Soft road; dry hubs; tyre drag; side slope | Fix cause; use measured value for planning |

## 13. Maintenance

Grease hubs at each stop day and about every 20 km (assumed interval, `[UNVERIFIED]`). Inspect tyres, spokes and axle nuts before each trip. Keep iron dry and oil bare iron with tallow. Replace brake blocks when worn to half. Record the measured Crr and the load limit of each route stretch in the route book (chapter 6).

## 14. Resource use and environment

Fat for grease, iron for tyres and shoes, hardwood for wheels. Thaw mud raises Crr sharply, restrict heavy traffic then (chapter 6). Frozen snow-packed winter tracks are fastest but braking is poorest (section 6.6). Animal feed grows with distance and load; fodder per tonne-kilometre is in chapters 1 and 11.

## 15. What does not transfer between regions

All the coefficients depend on soil, moisture and surface; the animal's k depends on breed, condition and heat. Central Alberta has frozen ground and snow roads from about December to March, break-up mud in April and May, glacial clay "gumbo" that is slick when wet, and few steep grades. In hill country the grade term dominates (steps 5 and 6 of section 7 matter most). In dry sand or desert the coefficient of soft sand applies, and wide tyres or camels replace wheels. In all regions, measure.

## 16. Forms

**Form D07-2A Route and load sheet** (print and copy)

```
Date ____ Route ____ Stretch ____ Surface ____ Weather ____
Distance km ____ Worst grade % ____ (rod lift ____ cm)
Vehicle mass kg ____ Load kg ____ Total m ____ Animal mass kg ____
Fs = 0.10 x animal kg x 9.81 = ____ N
Measured pull N ____ Crr = F/(m x 9.81) = ____ Crr from table ____
Payload limit kg (table 6.2 or computed) ____
Self-running grade % (=100 x Crr) ____ Descent grade % ____
Brake needed N ____ Brake available N ____ Tested at top Y/N ____
Hub grease Y/N ____ Time moving h ____ Animal condition ____
Signed ____
```

## 17. Summary (one-page card)

```
F  = m g (Crr cos th + sin th)        pull, newtons
M  = Fs / (g (Crr cos th + sin th))   total mass an animal can sustain
Fs = 0.10 x animal mass x 9.81        sustained pull (A02 range 10-12 %)
Self-running grade % = 100 x Crr      (rail 0.65, gravel 2, earth 5, soil 8)
Hold-back Fb = m g (sin th - Crr cos th)    brake at least 2 x Fb
Stop d = v^2/(2a), a = g(mu cos th - sin th)   ice 7 %, snow 15 % limit
Test the brake loaded at the top. Chock. Walk. Measure your own Crr.
```

## 18. Figure list

- **Figure 2.1** Force triangle: weight on a slope split into a part along the slope and a part into the surface, with the grade angle marked.
- **Figure 2.2** Payload versus grade for an animal, one curve per surface (existing figure `development/illustrations/D07/D07-F01-payload-vs-grade.svg`).
- **Figure 2.3** Self-running grade chart: horizontal bars of grade per surface (0.65 %, 2 %, 5 %, 8 %).
- **Figure 2.4** Brake force against grade for 1,000 kg and 2,000 kg wagons at Crr 0.05.
- **Figure 2.5** Stopping distance against grade for dry earth, wet earth, snow and ice, at 4 and 8 km/h, with the "cannot stop" limits marked.
- **Figure 2.6** The 2 m grade gauge: rod, block, plumb line, with the lift table.
- **Figure 2.7** The field test layout: 100 m course, meter in the line of draft.
- **Figure 2.8** The wheelbarrow lever with the arms a and b marked.

## 19. Verification notes

| Item | Status | Basis | Still needed |
|---|---|---|---|
| Formulas F, M, F_b, d | Calculation-verified | Scripts `ch02_calc.py` and `review/calc/D07_transport_calc.py` agree; hand checks 490.5 N, 980 N, 327 N | None for the algebra |
| Crr and μ values | `[UNVERIFIED]` for wooden wheels; secondary web sources S1 to S4 | S1 to S4 | Primary books; measure on iron-tyred wooden wheels |
| k = 0.10 to 0.12 | `[UNVERIFIED]` | A02 draft chapter; secondary summary of Ishizaki 1949 (via PMC5383625) | A02 verification |
| 24 km day | `[UNVERIFIED]` | One secondary summary | Field data |
| Axle friction increments | `[UNVERIFIED]` | Steel-on-steel proxy | Hub tests |
| Rail payload | `[UNVERIFIED]` idealised | S2 | Track and wagon strength (chapter 7) |
| Block-brake μ 0.3 | `[UNVERIFIED]` | Assumed | Brake trials |
| Stopping distances | Lower bounds | S3 | Brake trials on road, snow and ice |
| Starting force | Not quantified | None | Measure |
| Ramp and roller μ | `[UNVERIFIED]` | Assumed | Measure |

Sources: S1 EngineeringToolbox "Rolling Resistance"; S2 Wikipedia "Rolling resistance" (rail, mine car, dirty tram rail, stage coach rows); S3 hpwizard.com "Tire friction and rolling resistance coefficients", which attributes the values to the Automotive Handbook and Theory of Ground Vehicles (primary books not read); S4 UMass open textbook table of friction coefficients (approximate by its own statement). All read 2026-12-04 by the D07 first-draft task. Internal sources: `development/A02` draft-power chapter (sustained draft, steelyard draft meter); `development/A06/A06-ch5-...calc-recheck.md` section 10.1 for the grade-and-haul table; `central-alberta-library/v05-c05-transportation.md` section 0.2 and 2.5; `development/MECHANICS-001.md` items 053, 054, 056.
