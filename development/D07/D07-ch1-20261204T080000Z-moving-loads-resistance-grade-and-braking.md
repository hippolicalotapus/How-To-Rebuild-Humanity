# D07 Ch1 — Moving loads without engines: rolling and sliding resistance, grade, animal load limits and braking

Additive draft, UTC 2026-12-04. Volume D07 (working title "Transportation and logistics engineering"; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D07_transport_calc.py, output D07_transport_calc.out.txt). Nothing here has been tested on a road. Coefficients are literature values read from web pages on 2026-12-04 (section 19); the reader is told how to measure their own (section 8.9).
Scope: how much a person or animal can move, how far, and how to hold a load on a slope. No weapon, explosive or toxin content is given or intended.
Cross-references: A02 draft-power chapter section 8.1 (sustained draft 10–12 % of animal weight, the 24 km/day pony test) and its steelyard draft meter (script T10); A04 measurement and layout-gauge increments (straightedge, plumb line); A06 Ch1 (timber beams, bridge decks; bridge capacity is NOT treated here); D01 Ch1 (iron for tyres, axles, drag shoes); D02 Ch1 (soap and fat chemistry, grease); D05 Ch1 (fits, for hubs and axles); A07 Ch1A (length and time standards for measuring distance and speed).

## 1. Purpose
Give a community with draft animals, hand carts and sleds a quantified way to (a) predict the force needed to move a load on a given surface and grade, (b) choose the payload an animal can sustain, (c) decide when a descent needs a brake, (d) judge whether a rail or snow route is worth building, and (e) measure its own coefficients instead of trusting the tables here.

## 2. Principles
1. Moving a load on level ground costs a fraction of its weight: F = Crr · m · g. Wheels trade sliding friction for the much smaller rolling resistance (Crr).
2. A slope adds m·g·sin θ whatever the surface. On a 10 % grade the slope term alone is about 10 % of the weight, more than a good road's rolling term.
3. Sustained animal pull is about 10–12 % of body weight (A02 section 8.1). That fixes the largest total mass per animal (section 8.2).
4. Going down, the same slope term pushes the load. When tan θ exceeds Crr the load runs away unless something brakes it (section 8.5). Braking is a design problem, not an afterthought.
5. Surfaces change with season: frozen ground, packed snow and ice lower resistance and also lower braking friction (section 8.6).
6. Every figure here has a tolerance of tens of percent. Plan with margins and measure (section 8.9).

## 3. Prerequisites
Wheelwright, carpentry and smith skills (A04, A06); harness-fitted draft animals (A02); a length standard and a time source (A07); the arithmetic below.

## 4. Materials
Hardwood (hubs, spokes, felloes, axle beds), iron strap and bar (tyres, axles, shoes, tie-rods), rope, animal fat (tallow) for lubrication, birch or pine tar if available (unverified as hub lubricant), planks and iron strap for tramways, wet sand (sled runner icing and traction), a plumb bob, a 2 m straight rod.

## 5. Condition tiers
- **Standard**: maintained roads, spoked wheels with iron tyres and greased hubs, harness with breeching and a wagon brake.
- **Resource-constrained**: rough tracks; one-axle carts, wheelbarrows, sleds in winter, grade checked with the 2 m rod; brake by drag shoe or rough-lock.
- **Emergency**: people carry and drag. Use the sled and the wheelbarrow figures (sections 8.6, 8.7). No wheel-making is needed.
- **Last resort**: pack on people or animals on foot-paths; no vehicle. Payload per person is not quantified here (no verified source); do not exceed what a person can carry without pain or gait change, and rest often.

## 6. Method in one page
1. Measure the route grade at its worst 50 m (section 11) and note the surface.
2. Pick Crr from Table 1 (or measure it, section 8.9).
3. Total mass limit = F_s / (g·(Crr cos θ + sin θ)). Payload = limit − cart mass.
4. Check every downhill stretch: if tan θ > Crr, fit and test a brake (section 8.5).
5. Plan the day: about 24 km in 7 h of working time is the best-documented figure (section 8.8), not a guarantee.
6. Record the real pull force and compare with step 3.

## 7. Resistance coefficients (Table 1)
Coefficients are dimensionless force/weight. Those for tyres were measured on rubber tyres; they are only a guide for iron-tyred wooden wheels, for which the 19th-century stage-coach range (0.0385–0.073 on dirt road, S2) is the only directly relevant value found.

| Case | Crr or μ | Source |
|---|---|---|
| Steel wheel on steel rail (modern) | 0.001–0.0024 | S2 |
| Mine car, cast-iron wheels on steel rail | 0.0019–0.0065 | S2 |
| Dirty tram rail | 0.005 | S2 (marked "citation needed" there) |
| Rolled gravel, car tyre | 0.02 | S1, S3 |
| Unpaved road, car tyre | 0.05 | S3 |
| Medium-hard soil, car tyre | 0.04–0.08 | S1 |
| Stage coach on dirt road to soft snow | 0.0385–0.073 | S2 |
| Field (tyres) | 0.10–0.35 | S3 |
| Loose sand, car tyre | 0.2–0.4 | S1 |
| Sliding: steel on ice | 0.02 (kinetic) | S4 |
| Sliding: waxed wood on wet snow | 0.1 (kinetic) | S4 |
| Sliding: wood on wood | 0.3 (kinetic) | S4 |
| Locked wheel/shoe on dry earth road | 0.65 | S3 |
| Locked wheel/shoe on wet earth road | 0.40–0.50 | S3 |
| Locked wheel/shoe on hard-packed snow | 0.15 | S3 |
| Locked wheel/shoe on ice | 0.07 | S3 |

This chapter's worked values use Crr = 0.0065 (rail, upper end of S2 mine-car range), 0.02 (rolled gravel), 0.05 (unpaved road) and 0.08 (medium soil).

## 8. Formulas, worked examples and tables
Units: kg, m, s, N, g = 9.81 m/s². A grade of x % has θ = arctan(x/100).

### 8.1 Draw force on a grade
**F = m·g·(Crr·cos θ + sin θ)**, m = total mass (vehicle plus load). Worked example: 1,000 kg total, Crr 0.05, level: 0.05 × 1000 × 9.81 = 490.5 N. At 5 %: 9810 × (0.05 × 0.99875 + 0.04996) = 980 N.
Table 2 (script T1), N for 1,000 kg total:

| Surface (Crr) | 0 % | 2 % | 5 % | 10 % |
|---|---|---|---|---|
| Rail (0.0065) | 64 | 260 | 554 | 1,040 |
| Rolled gravel (0.02) | 196 | 392 | 686 | 1,171 |
| Unpaved road (0.05) | 490 | 687 | 980 | 1,464 |
| Medium soil (0.08) | 785 | 981 | 1,274 | 1,757 |
| Soft sand (0.30) | 2,943 | 3,139 | 3,429 | 3,905 |

### 8.2 Payload per animal
Sustained draft F_s = k·m_animal·g, k = 0.10 (A02 section 8.1). Total mass limit M = F_s / (g·(Crr cos θ + sin θ)); payload = M − tare.
Worked example: 500 kg animal, k = 0.10: F_s = 490.5 N. Unpaved road (0.05), level: M = 490.5 / (9.81 × 0.05) = 1,000 kg; with a 150 kg cart the payload is 850 kg. At 5 %: M = 490.5 / (9.81 × 0.0999) ≈ 500 kg, payload 351 kg (script, rounding as shown there). At k = 0.12 the level payload is 1,050 kg.
Table 3 (script T2), payload kg for one 500 kg animal, 150 kg cart:

| Surface (Crr) | 0 % | 1 % | 2 % | 5 % | 10 % |
|---|---|---|---|---|---|
| Rail (0.0065) | 7,542 | 2,880 | 1,737 | 736 | 322 |
| Rolled gravel (0.02) | 2,350 | 1,517 | 1,100 | 565 | 269 |
| Unpaved road (0.05) | 850 | 683 | 564 | 351 | 185 |
| Medium soil (0.08) | 475 | 406 | 350 | 235 | 129 |
| Soft sand (0.30) | 17 | 11 | 6 | 0 | 0 |

Figure D07-F01 (development/illustrations/D07/) plots these curves. Limits: the rail row ignores track and wagon strength, curves, starting force (higher than rolling force; not quantified here) and braking (section 8.5). A load is also limited by what the axle, wheels and road bed can bear. For a steep short pitch, sustained draft is not the limit; the animal can exceed it briefly (the A02 source records 22–24 % of body weight for 3.5 h in wet paddy) but not for a day.

### 8.3 Axle friction
A wheel of radius R on an axle of radius r with axle friction μ_a adds about μ_a·r/R to the rolling coefficient. Worked example: R = 0.5 m, r = 0.04 m: dry metal on wood (0.3, S4) gives 0.024; oiled steel on steel (0.03, S4, used as a stand-in for a well-greased iron bearing) gives 0.0024. The saving, 0.0216, is 43 % of a 0.05 road coefficient. Caveat: field Crr values from vehicles already contain bearing losses, so the two are not strictly additive; the point is that dry hubs cost a large share of the pull and that grease is worth more than most road repairs. The numbers are not measured for wooden hubs.

### 8.4 Self-running grade
A wheeled load descends by itself when tan θ > Crr, i.e. grade % > 100·Crr: 0.65 % on rail, 2 % on rolled gravel, 5 % on unpaved road, 8 % on medium soil.

### 8.5 Braking
Hold-back force for steady speed downhill: F_b = m·g·(sin θ − Crr cos θ). 1,000 kg, Crr 0.05: 2 % → none (still needs 294 N of pull); 5 % → 0; 10 % → 488 N; 15 % → 970 N (script T5). An animal in breeching can hold part of this; the rest is the brake. A drag shoe (a skid pan under one wheel, chained) adds sliding contact.
Locked-wheel stopping distance d = v² / (2a), a = g(μ cos θ − sin θ); if a ≤ 0 the load cannot be stopped by sliding on that surface. Table 4 (script T6), metres, 8 km/h (2.22 m/s):

| Surface (μ) | 0 % | 5 % | 10 % | 15 % |
|---|---|---|---|---|
| Dry earth (0.65) | 0.39 | 0.42 | 0.46 | 0.51 |
| Wet earth, low end (0.40) | 0.63 | 0.72 | 0.84 | 1.02 |
| Hard-packed snow (0.15) | 1.68 | 2.52 | 5.06 | cannot stop |
| Ice (0.07) | 3.60 | 12.60 | cannot stop | cannot stop |

At 4 km/h (1.11 m/s) the distances are one quarter of these (script T6). These are ideal sliding stops of the vehicle alone with the surface values of S3 (rubber on road); wooden or iron shoes, wet wood, a hitched team and reaction time make real stops longer. Treat the distances as lower bounds. Practical consequence: on any grade above the table's stopping limit for the season (for hard snow, 15 %; for ice, 7 %), do not drive a loaded wagon. Unload and carry, or use sand, a chain-lock or a rough-lock (unverified, untested).

### 8.6 Sleds and snow
Pull force F = μ·m·g. 1,000 kg on level: steel runners on ice (0.02): 196 N; waxed wood on wet snow (0.1): 981 N; wood on wood (0.3, a sled on bare ground): 2,943 N (script T7). A wheeled load at Crr 0.05 needs 490 N, and the stage-coach worst case on soft snow (0.073) 716 N. So an iced track with steel runners beats wheels about 2.5:1; a plain wooden sled on snow is worse than wheels on a good road. Ice brakes poorly (section 8.5): ice routes need sanded descents.

### 8.7 Wheelbarrow and hand cart
Lever balance: hand force = W·a/b where a is the load's distance from the wheel axle and b the hand's distance. 100 kg load, a = 0.4 m, b = 1.2 m: 100 × 9.81 × 0.4 / 1.2 = 327 N (33 kgf) in the hands; the wheel takes 654 N. Moving the load 0.1 m toward the wheel cuts the hand force by 25 %. For the rolling force use Table 2 with the total mass; the wheel diameter and tyre softness change Crr but no verified number is given here.

### 8.8 Day range and work done
A02 section 8.1 records Japanese ponies at 10.5 % of body weight holding 24 km/day over about 7 h including 2 h rest, three days running. At 24 km/day (script T10): unpaved level 850 kg × 24 km = 20.4 t·km/day; unpaved 5 %: 351 kg × 24 km = 8.4 t·km/day; rail level 7,542 kg × 24 km = 181 t·km/day (idealised, untested). Because they came from a different animal, load and road, these are planning ceilings. Days to move M tonnes a distance D with one animal = M·D / (t·km per day). Example: 8 tonnes over 24 km at 20.4 t·km/day ≈ 9.4 animal-days.

### 8.9 Measure your own Crr (field test)
Drag the loaded vehicle at a steady walking speed on a level straight 100 m stretch, with a spring or steelyard draft meter (A02 script T10) in the line of draft. Crr = F / (m·g). Worked example: 245 N on a 1,000 kg total = 0.025. Repeat three times in each direction and average to cancel wind and a small slope. Re-do after rain, thaw or greasing. Replace this chapter's table values with the measured ones.

## 9. Tools and how to make them
- **Grade gauge**: a straight 2.000 m rod, one end lifted on a block of height h until a spirit level or plumb line shows level; grade % = 100·h/2.000 (10 cm lift = 5 %; exact tan form 5.01 %, script T9). No level? Hang a plumb bob from a point on the rod 1 m from the pivot and compare offset with a mark.
- **Draft meter**: steelyard from A02. Calibrate with known masses.
- **Drag shoe**: an iron or hardwood skid pan on a chain; forged from bar (D01, A04). Bolt-free path: a flat forged shoe with a hook and a chain loop.
- **Hub lubrication**: tallow or lard; D02 gives soap/fat chemistry. A lime-soap tallow grease is a plausible improvement but is not verified here.
- **Wooden tramway (outline)**: planks on cross-ties with iron strap on top; Crr range for wooden or strap rail is not sourced. Proposed for a later chapter with load tests.

## 10. Steps for a route survey and load plan (to be tried and corrected)
1. Walk the route with the 2 m rod; mark each pitch steeper than 5 % and each soft spot.
2. Record surface and season.
3. Use Table 3 for payload per animal; the lowest pitch sets the load.
4. For each descent, check section 8.4; fit a brake for any grade above the self-running limit.
5. Fit sand or a second animal for pitches that exceed the payload.
6. Record actual pull and speed on the sheet (section 12).

## 11. Inspection and tests
- Hubs warm to the touch after 5 km mean dry or tight bearings; stop and grease.
- Check tyres for tightness and spoke play at each rest.
- Brake test unloaded before each descent: on a 5 % slope, brake must hold the empty vehicle with the team unhitched. Chock before testing.
- Pull-force test per section 8.9 once per season.

## 12. Writable route sheet (print and copy)
Date ____ Route ____ Surface ____ Weather ____ Distance km ____ Worst grade % ____ Vehicle mass kg ____ Load kg ____ Animal mass kg ____ Measured pull N ____ Crr measured ____ Hub grease Y/N ____ Brake used Y/N ____ Time moving h ____ Animal condition ____

## 13. Failure modes and troubleshooting
| Failure | Cause | Remedy |
|---|---|---|
| Animal lags, sweats | Load beyond Table 3 | Reduce load; recompute with measured Crr |
| Wagon overruns team | Grade > self-running limit, no brake | Brake, breeching, unload |
| Brake fails on ice | μ too low | Sand the track or do not descend |
| Hub overheats | Dry axle, dirt | Clean, grease, check fit (D05) |
| Wheel dishes or loosens | Dry-out of felloes, loose tyre | Retighten, soak, reset tyre (smith, A04) |
| Axle breaks | Overload, notch | Strengthen; do not exceed rated load |
| Cart sinks | Crr too high on soft ground | Wait for frost, widen tyres, or lay planks |

## 14. Maintenance
Grease hubs at every stop day and each 20 km (assumed interval, untested). Inspect tyres, spokes and axle nuts before each trip. Keep iron dry; oil bare iron with tallow.

## 15. Resource use and environment
Fat for grease, iron for tyres and shoes, timber for wheels (seasoned hardwood). Thaw mud sharply raises Crr; assume Table 1 soil values or worse during spring break-up and restrict heavy traffic. Frozen, snow-packed winter tracks are fastest but braking is poorest (section 8.5). Animal feed grows with distance and load; no feed figures are given here.

## 16. Risks
Runaway loads and crushed handlers; overloaded axles; bridges and ice crossings. Never cross ice or an untested bridge with a loaded vehicle (capacity not treated; A06 and a later chapter). Never stand downhill of a stopped load; chock wheels. Do not apply emergency overload to animals (A02 welfare thresholds are unverified). People hauling must watch for back and knee injury; use the lever and wheel arrangements here to cut hand force.

## 17. Cross-references
A02 section 8.1 and draft meter; A04 gauges and forging; A06 timber; A07 length/time; D01 iron; D02 fat and soap; D05 fits. Proposed future chapters: wheel and axle construction, harness and breeching, bridges and fords, boats and rafts, animal feed logistics, route maps (see section 19).

## 18. Substitutions
No grease: use animal fat; no iron tyres: wooden wheels with hardwood felloes on firm ground only; no brake: lighten and walk the descent, use a second animal as a hold-back, or snub the load with a rope around a post (unverified, untested).

## 19. Sources and verification status
Accessed 2026-12-04. S1 EngineeringToolbox "Rolling Resistance" (engineeringtoolbox.com/rolling-friction-resistance-d_1303.html), rails, bicycle, and soil/sand/gravel rows. S2 Wikipedia "Rolling resistance" (en.wikipedia.org/wiki/Rolling_resistance), table rows for rail, mine car, dirty tram rail, stage coach (0.0385–0.073). S3 hpwizard.com "Tire friction and rolling resistance coefficients" (hpwizard.com/tire-friction-coefficient.html), which attributes values to the Automotive Handbook and Theory of Ground Vehicles; the primary books were not read. S4 UMass open textbook, Table of friction coefficients (openbooks.library.umass.edu/hatchp131introphysics1/chapter/friction/); stated as approximate by the source. A02 draft chapter (this repository) for 10–12 % draft and the 24 km/day test, itself taken from a secondary summary (PMC5383625) of Ishizaki 1949.

| Item | Level | Basis | Still needed |
|---|---|---|---|
| Formulas F = mg(Crr cos θ + sin θ), lever, stopping distance | Calculation-verified (physics) | Script; hand-checked 490.5 N, 980 N, 327 N | None for the algebra |
| Crr and μ values | Source-read (secondary web pages), not primary | S1–S4 | Primary books; measure with wooden wheels |
| Payload tables | Calculation-checked, assumptions k = 0.10, tare 150 kg | Script T2 | Field tests with animals; welfare review |
| Axle friction numbers | Plausible, untested; additive assumption flagged | S4 proxy | Hub tests |
| Rail payload | Idealised, untested | S2 | Track and wagon strength; wood-rail Crr |
| Braking distances | Lower bounds for ideal sliding | S3 | Brake trials on road, snow, ice |
| All construction steps | Untried | None | Workshop trial, second-person review, print proof |
