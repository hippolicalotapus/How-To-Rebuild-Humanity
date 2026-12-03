# A06 Ch3 supplement — Keeping the roof up and the heat in: rafters, tie force, ceiling fill, the raised heel, uplift, and the winter-room heat budget
Additive draft. Extends original Vol 6 Ch 3 §2.2–2.3 (one room, calculated), §3.2–3.4 (snow, rafters, gable roof), §3.8 (uplift), §3.9 (raised heel), §3.10 (loft), and the sod-roof rule in §3.2. Nothing in the original is replaced. Status: DRAFT, calculation-checked (review/calc/a06_ch3_roof_frame_calc.py and .out.txt), NOT ENGINEER-REVIEWED, no load test performed. Strength values are ASSUMED planning values from A06 Ch1; snow, wind and R-values are PLANNING VALUES to be replaced by local measurement. Not specialist-reviewed.

## 1. Purpose
Give a builder with a straight rule and a pencil a way to (a) set rafter size, spacing and span for the snow actually expected, (b) compute and resist the outward thrust that a gable roof puts on its walls, (c) size ceiling joists that also act as ties, (d) place insulation so the eaves strip is not the weak spot, (e) tie the roof down against wind, (f) size poles for a heavy sod roof and the loft floor over the stove, and (g) re-check the original winter-room heat and wood figures. It also records where the original text is confirmed, where it is tight, and where it should carry an additive note.

## 2. Principles
1. Load on a roof is measured on the horizontal plan. A snow load Ss (kPa) acts on each square metre of ground plan under the roof; a roof covering weighing D (kPa, measured on the slope) adds D / cos θ per plan square metre. With the pitch 6:12, θ = 26.6° and 1/cos θ = 1.118.
2. A rafter carrying plan load w_h (kN per plan metre of span, = (Ss + D/cos θ) × spacing) over horizontal span L_h has the same bending moment M = w_h L_h² / 8 at every pitch. Bending stress f = M / S with S = bd²/6. Need f ≤ Fb (5 MPa assumed, A06 Ch1). Deflection perpendicular to the rafter grows by 1/cos²θ; test L/180 for rafters.
3. A pair of rafters with no ridge beam is a three-hinge arch. Each foot receives a vertical reaction V = w_h a (a = half-span, m) and a horizontal thrust H = w_h a² / (2 h) (h = ridge rise, m). Steeper roofs push less: at 6:12 h = a/2 so H = w_h a; at 3:12 H doubles; at 12:12 H is about half.
4. The ceiling joist that ties the two feet is in tension equal to H. The joist is rarely the limit; the end joint is.
5. Heat loss through a layer = area × ΔT / RSI (watts). RSI = R(imperial) / 5.68. Doubling insulation halves the loss; the weakest strip of a surface governs the draught of heat and the frost line.
6. Wind pushes a roof up. Dynamic pressure q = ½ ρ v² (ρ = 1.2 kg/m³, v in m/s); suction p = Cp q, with Cp assumed 1.0 to 1.5 on eaves and edges. Only the weight of the roof (counted at 0.6 of its value) resists.

## 3. Prerequisites
A06 Ch1 supplement (beam sizing, 80 % rule, shear, test method). A06 Ch2 supplement (wall load, footing, kern; a roof thrust adds to the eccentricity check). Original Vol 6 Ch3 §1 (design cold), §2.1 targets, §3.1 roof shapes. A10 reference cards (squares and roots, planned) or the square-root method; A05 balance for weighing fill.

## 4. Materials and 5. Tools (and how to make them)
- Sound dry spruce, pine or fir for rafters and joists; grade by eye (knots, wane, slope of grain).
- Pegs: split or turned hardwood (oak, birch, ash), straight-grained, dried, 20–25 mm diameter. Split a billet along the grain with wedges (never saw across the grain), shave round with a drawknife or spokeshave (A04), drive through a hole bored slightly smaller than the peg (an auger 1–2 mm smaller).
- Plumb line and water level (clear tube, A06 Ch2). A rafter pattern is made from one spare board: mark ridge cut, plate seat (birdsmouth) and tail on it, and copy it to every rafter.
- Insulation fill: dry shavings, dry loose straw, wool, shredded paper (original §4.1 values); weigh a measured box (bucket test, A06 Ch2) to get its real kg/m².
- Test load: sacks of soil or grain, weighed on a verified steelyard (A05); water 1 L = 1 kg.
- A lever proof-tester for a tie joint: a straight 3 m pole as lever, pivot 0.5 m from the joint pull point, 5:1 ratio (weight at the long end × 5 = pull on the joint, ignoring lever weight; weigh the lever and add it). No manufactured part required.

## 6. Substitutions
No sawn rafters: round poles, small-end diameter, S = πD³/32 (Table 2). No ridge board: pairs may be set against each other with a pegged lapped joint at the ridge, but every pair then pushes sideways and MUST have a tie. Aspen, poplar, knotty or wany timber: cut spans by one-third (original §3.3): 50 × 200 at 400 mm, 3.61 m bending span becomes 2.41 m. No peg stock: use forged or home-made iron spikes only if their bearing and withdrawal capacity can be tested (see §11); do not rely on nails alone for a tie. No loose fill: wool, hay and shredded paper at the R per inch of original §4.1.

## 7. Steps (standard condition)
1. Choose the roof shape (original §3.1). For a first winter house use a simple gable, 6:12 to 9:12.
2. Set the design snow Ss. Original §3.2 says 2.0 kPa minimum, with 1.5–2.5 in the region. This supplement uses 2.0 as the base and tests 2.5. Use the largest figure your own records and old roofs support (see §20 on sources).
3. Compute w_h = (Ss + D/cos θ) × spacing for each rafter. Pick b, d and spacing from Table 1, or compute the bending span L_h = √(8 Fb S / w_h) and apply the 80 % rule in A06 Ch1.
4. Compute V and H for one pair (§2.3, Table 3). Decide how the foot is tied: a ceiling joist or tie beam, pegged or bolted at each rafter foot, every pair. Never omit (original §3.3).
5. Check the wall carries V and does not carry H: A06 Ch2 N includes V; if H reaches the wall top the eccentricity is far outside the kern (Worked example C below).
6. Set the raised heel at the eaves (Table 5) so insulation keeps full depth to the wall; add baffles (original §3.9) for the vent gap.
7. Strap or peg every rafter to the plate, plate to wall, wall to foundation (original §3.8; loads in Table 6).
8. Sheathe from the eave up, underlay, covering (original §3.5). Never pass a stovepipe through thatch.
9. Before loading with fill or snow, test (§11).
10. Log every input and test (original §3.8 checklist in Vol 6 Ch2).

## 8. Drawings
Plate A06-P03 (development/illustrations/A06/A06-P03-roof-frame-thrust-and-raised-heel-20261203T211552Z.svg): not to scale; a gable roof cross-section with the tie, thrust H and reaction V, the raised heel, the insulation depth and the vent gap, parts numbered 1–12, with dimensions in millimetres.

## 9. Measurements and 10. Formulas with worked examples and tables
### 9.1 Geometry (original §3.1, §3.4, re-run)
6:12 pitch = 26.6°; slope factor 1.118; sloped rafter length for 2.5 m half-span plus 0.35 m overhang = 2.85 × 1.118 = 3.19 m (original 3.2 m ✓). 11 pairs at 600 mm over 6 m ✓. Roof surface 2 × 3.19 × 6.0 = 38.2 m² (42.1 m² with a 0.3 m gable overhang): the original "~40 m²" ✓. Ridge rise over 2.5 m run: 1.25 m.

### 9.2 Rafters — Table 1
Table 1. Bending-limited horizontal span of a rafter (m), planning load Ss = 2.0 kPa plus D = 0.5 kPa on the slope (50 kg/m²), Fb = 5 MPa. Last two columns compare with the original §3.3 table and with Ss = 2.5. (Script output.)
| Rafter b × d (mm) | Spacing (mm) | Bending span, Ss 2.0 | Deflection span L/180 | Original §3.3 | Bending span, Ss 2.5 | Original / bending (Ss 2.0) |
|---|---|---:|---:|---:|---:|---:|
| 50 × 150 | 400 | 2.71 | 3.04 | 2.7 | 2.48 | 1.00 |
| 50 × 150 | 600 | 2.21 | 2.66 | 2.2 | 2.02 | 1.00 |
| 50 × 200 | 400 | 3.61 | 4.06 | 3.5 | 3.30 | 0.97 |
| 50 × 200 | 600 | 2.95 | 3.54 | 2.9 | 2.70 | 0.98 |
| 50 × 250 | 400 | 4.51 | 5.07 | 4.4 | 4.13 | 0.98 |
| 50 × 250 | 600 | 3.68 | 4.43 | 3.6 | 3.37 | 0.98 |
Result. Every original table value is at or just below the bending-limited span at Ss 2.0 kPa and Fb = 5 MPa (ratio 0.97–1.00). Deflection never governs at these spans. The original calls these values "cautious: a bending and deflection check gives roughly half the allowable stress". With the planning strength used in this volume (Fb = 5 MPa, A06 Ch1) the tabulated spans use 94–99 % of Fb at Ss = 2.0 (stress scales with span squared) and exceed it by 6–9 % at Ss = 2.5. The "half the allowable stress" statement cannot be reproduced with Fb = 5 MPa; it would hold only if the allowable bending stress were about 10 MPa, which has not been established. Proposal C-A06-7: add a note beside §3.3 that the table equals the bending span at Ss 2.0 / Fb 5 and applies the Fb safety only through the low Fb itself, and that Ss 2.5 reduces each span by about 9 %.
Round poles at 600 mm, same load: needed top diameter for 2.5 m span 135 mm (original 140 mm ✓), for 3.5 m span 169 mm (original 180 mm ✓). With the 80 % rule: 156 and 196 mm.
Worked example A. 50 × 200 rafter at 400 mm, Ss 2.0, D 0.5, pitch 6:12. w_h = (2.0 + 0.5 × 1.118) × 0.4 = 1.02 kN/m = 1.02 N/mm. S = 50 × 200² / 6 = 333,333 mm³. M_cap = 5 × 333,333 = 1.667 × 10⁶ N·mm. L_h = √(8 × 1.667 × 10⁶ / 1.02) = 3,614 mm = 3.61 m. Working span 0.8 × 3.61 = 2.89 m. For aspen: 3.61 × 2/3 = 2.41 m.

### 9.3 Thrust and the tie — Table 3
Table 3. Thrust H = w_h a² / (2h) on a rafter pair, planning load as Table 1, 6:12 unless shown. (Script output.)
| Case | w_h (kN/m) | V (kN) | H = tie tension (kN) | (kgf) | H per metre of wall (kN/m) |
|---|---:|---:|---:|---:|---:|
| a = 2.5 m, 600 mm spacing | 1.54 | 3.84 | 3.84 | 391 | 6.40 |
| a = 2.5 m, 400 mm spacing | 1.02 | 2.56 | 2.56 | 261 | 6.40 |
| a = 3.0 m, 600 mm spacing | 1.54 | 4.61 | 4.61 | 470 | 7.68 |
| 3:12, a = 2.5, 600 | — | — | 7.55 | 770 | — |
| 9:12, a = 2.5, 600 | — | — | 2.62 | 267 | — |
| 12:12, a = 2.5, 600 | — | — | 2.03 | 207 | — |
Worked example B (tie force). a = 2.5 m, 600 mm spacing, 6:12. w_h = (2.0 + 0.559) × 0.6 = 1.54 kN/m. V = 1.54 × 2.5 = 3.84 kN. H = 1.54 × 2.5² / (2 × 1.25) = 3.84 kN = 391 kgf. A 38 × 184 joist with 60 % of its area left after the lap or notch, at an assumed 2.0 MPa tension, carries 8.4 kN (assumed values): twice H. The joist wood is not the limit; the joint is. With a 20 mm hardwood peg in double shear at an assumed 8 MPa, one peg carries 5.0 kN; at a factor of two on H the calculation gives 1.5 pegs, so use at least 3 per foot and prove the joint (§11).
Worked example C (no tie). The same pair on a 45 cm cob wall, 2.4 m high, with R = 5.3 kN/m roof reaction and wall weight 18.4: N = 23.7 kN/m. H per metre of wall = 6.40 kN/m at the top. M at the base = 6.40 × 2.4 = 15.4 kN·m/m. e = M/N = 0.65 m, against the kern B/6 = 0.10 m (B = 0.60) and the wall half-thickness 0.225 m. The resultant leaves the wall altogether: it overturns. This is the arithmetic reason for the original's "Never omit [ceiling joists], or the ridge sags and the walls spread". Collar ties in the upper third (original step 6) hold the ridge up; they are not a substitute for the joist at the plate.

### 9.4 Ceiling joists and fill — Table 4
Table 4. 50 × 200 ceiling joist span (m) with ceiling boards 0.2 kPa, fill as shown, and 0.25 kPa maintenance allowance (assumed), Fb 5 MPa, E 6000 MPa, shear 0.5 MPa assumed. Dry shavings or straw at 61 kg/m² (0.6 kPa) and damp (double, 122 kg/m²). (Script output.)
| Fill | Spacing | q (kPa) | Bending | L/240 | L/360 | Shear |
|---|---|---:|---:|---:|---:|---:|
| 61 kg/m² | 400 | 1.05 | 5.63 | 5.34 | 4.67 | 15.9 |
| 61 kg/m² | 600 | 1.05 | 4.60 | 4.67 | 4.08 | 10.6 |
| 122 kg/m² (damp) | 400 | 1.65 | 4.49 | 4.59 | 4.01 | 10.1 |
| 122 kg/m² (damp) | 600 | 1.65 | 3.67 | 4.01 | 3.51 | 6.7 |
Result. The original statement "a 50 × 200 joist at 400–600 mm carries a ceiling plus 60 kg/m² of fill to about 5 m" holds at 400 mm with dry fill (5.3–5.6 m) and not at 600 mm (4.6 m) or with damp fill (3.7–4.5 m). Proposal C-A06-8: add the spacing and moisture limits. Plastered ceilings should be held to L/360 (about 4.1 m at 600 mm). Because the joist is also the tie, never notch it deeper than a quarter of its depth and keep the pegged lap clear of the middle third of the span.
Required joist depth for 5 m at 400 mm, 1.05 kPa: bending 177 mm, L/240 187 mm, so the original 200 mm is correct at 400 mm with no margin to spare.

### 9.5 Raised heel — Table 5
Original claim: with a 10 cm heel the clear height under a 6:12 rafter reaches 45 cm (40 cm fill + 5 cm vent) at 70 cm in from the wall. Re-run: (450 − 100) / 0.5 = 700 mm ✓. The effect on heat loss (loose shavings at R-2 per inch, low end of §4.1, +1 for boards and films, both assumed) over the two eaves strips 0.7 m × 6 m, ΔT 48 K: (Script output.)
Table 5.
| Heel height | Mean U over strip (W/m²K) | × full-depth value (0.175) | Extra loss, 2 strips (W) |
|---|---:|---:|---:|
| 10 cm | 0.392 | 2.2 | 88 |
| 25 cm | 0.212 | 1.2 | 15 |
| 30 cm | 0.193 | 1.1 | 8 |
| 45 cm | 0.175 | 1.0 | 0 |
With these assumptions the plain 10 cm heel costs about 88 W at design cold, 4 % of the room's 2,000 W; more important, it makes the strip nearly twice as conductive and, by lifting the interior surface temperature there, places the frost line and ice-dam start exactly at the eave. The original recommendation (raised plate, 30–45 cm; minimum 25–30 cm heel with tapered fill) is supported by the arithmetic: a 25–30 cm heel removes 83–91 % of the penalty. Worked example D. With 10 cm heel and fill depth taken as height minus the 5 cm vent gap, the strip depth is 5 cm at the wall (R-4 + 1 = R-5) rising to 40 cm at 70 cm in; the mean over the strip is U 0.392 W/m²K.

### 9.6 Wind uplift — Table 6
Table 6. Planning uplift, q = ½ ρ v² (ρ = 1.2). Cp is ASSUMED, not taken from a code. Net uplift = Cp q − 0.6 D. Per rafter at 600 mm spacing, rafter length 3.19 m (trib area 1.91 m²). (Script output.)
| Gust | q (Pa) | Cp | Roof D | Net uplift (kPa) | Per rafter (kN, kgf) | Per metre of eave wall (kN/m) |
|---|---:|---:|---:|---:|---:|---:|
| 100 km/h | 463 | 1.0 | 0.5 | 0.16 | 0.31 (32) | 0.51 |
| 100 km/h | 463 | 1.5 | 0.5 | 0.39 | 0.75 (77) | 1.26 |
| 100 km/h | 463 | 1.5 | 0.3 | 0.51 | 0.98 (100) | 1.63 |
| 130 km/h | 782 | 1.5 | 0.5 | 0.87 | 1.67 (170) | 2.78 |
An overhang of 0.35 m adds about 0.15 kN per rafter at 100 km/h. Result: a plain board-and-shingle roof (0.5 kPa) is barely heavier than the lifting force in a 100 km/h gust at the eave, and a light metal roof (0.3 kPa) is lighter than it. Original §3.8 asks for a tie at every rafter, plate-to-wall ties every 1.2 m and metal sheets fastened every 30 cm; the arithmetic agrees that the tie is needed at every rafter, and that a 1.2 m spacing for the plate-to-wall tie (2.78 kN/m × 1.2 = 3.3 kN per tie at 130 km/h) needs a tie that can carry 3.3 kN in tension (about 340 kgf) with a factor of two. Test each tie type with the lever tester.

### 9.7 Sod roof poles — Table 7
Table 7. Minimum small-end diameter (mm) of round poles carrying a sod roof (sod weight as shown, on the slope, snow 2.0 kPa), span 2.5 m horizontal, Fb 5 MPa; second figure applies the 80 % rule. (Script output.)
| Sod (kg/m²) | Load on plan (kPa) | 300 mm spacing | 500 mm spacing |
|---|---:|---:|---:|
| 250 (dry, low) | 4.74 | 131 / 152 | 156 / 181 |
| 350 (wet) | 5.84 | 141 / 163 | 167 / 194 |
| 450 (wet and deep) | 6.93 | 149 / 173 | 177 / 205 |
The original §3.2 limits sod to "heavy log or sawn framing with spans under about 2.5 m": the arithmetic says that is 13–20 cm small-end poles at 30–50 cm spacing, which is not a "light" roof frame at all, and the plan load 4.7–6.9 kPa is 2.4–3.5 times the 2.0 kPa snow alone. The wall and footing under it must then be checked with Ch2 Table 2: the wet sod case gave 1.2–1.45 t/m of roof reaction. Do not cover a living space with sod on poles smaller than the table, and do not build one before a trial section is loaded (§11).

### 9.8 Loft floor — original §3.10
50 × 200 at 400 mm, live 2.0 kPa plus 0.5 dead: bending span 3.65 m, L/240 4.00 m, shear 6.67 m, 80 % rule 2.92 m. The original "up to about 3 m" is therefore at the bending limit (3.0 ÷ 3.65 = 82 %): acceptable for sleeping, with a test load (§11), but not for storage stacked beyond 2.0 kPa.

### 9.9 Winter-room heat budget (original §2.2–2.3 re-run)
Room 5 × 6 m, ceiling 2.4 m, indoor 15 °C, outdoor −33 °C (ΔT = 48 K). Formulas: Q = A ΔT / RSI; air Q = ACH × V × 0.335 × ΔT (0.335 = 1.2 × 1005 / 3600 Wh/m³K; original 0.34).
Table 8. (Script output.)
| Element | Original (W) | Re-run (W) |
|---|---:|---:|
| Walls net 49.2 m², R-20 (RSI 3.52) | 670 | 668 |
| Ceiling 30 m², R-50 (RSI 8.80) | 165 | 164 |
| Floor, ΔT 13 K, RSI 2.6 | 150 | 150 |
| Two windows, 2 m², RSI 0.35 | 275 | 274 |
| Door, 1.6 m², RSI 0.5 | 155 | 154 |
| Air, 0.5 ACH × 72 m³ | 590 | 588 |
| Total | ~2,000 | 1,997 |
All rows reproduce. Air leakage is 29 % of the total. The window-to-wall conductance ratio is 10.0. The §2.3 savings reproduce: halving leakage 294 W; R-4 shutters on both windows 183 W (original 185); walls R-20 to R-30 223 W (225); ceiling R-30 to R-50 109 W (original 105, difference 4 W, within rounding of R values).
Fuel. Original: 2,000 W / 48 K = 41.7 W/K, × 5,200 degree-days × 24 h = 5,190 kWh; ÷ (4 kWh/kg × 0.6) = 2,160 kg dry wood, about 2 cords. Note: the 150 W floor loss was computed with ΔT = 13 K, but dividing the total by 48 K treats it as if it saw the full ΔT. Treating the floor at its own ΔT gives UA = 50.0 W/K, 6,240 kWh and 2,600 kg: 20 % more than the original. Degree-days to base 18 °C on a house held at 15 °C overstate the seasonal ΔT, which offsets part of this. Proposal C-A06-9: state the fuel as "2.2–2.6 t of dry wood, ±40 % (original range)", not as a single value. The "about a third" comparison to Vol 10's six cords for a whole house was not re-derived here.

## 11. Inspection and tests
- Before covering: check every rafter's length, plumb and seat; check the ridge line with a string; check that every foot has its tie, and that the joint is the pegged joint you tested.
- Proof-test one tie joint on a spare pair before the roof is raised: lever 5:1; load to 2 × H of Table 3 (for the Table 3 base case 7.7 kN = 783 kgf, about 157 kgf at the long end of the lever plus the lever's own weight effect); hold 10 minutes; slip over 2 mm or any crushing means more pegs or a longer lap. Stand clear of the line of pull and never place a person under the hanging load.
- Rafter deflection (original): L/180 under a person at mid-span on a test rafter (15 mm in 2.7 m). Do not walk on a roof you have not tested on the ground.
- After raising: first snow, measure the ridge height against the string every week; any sag over L/200 (about 15 mm in 3 m) or tie slip means unload and reinforce.
- Roof weight test: weigh 1 m² of the actual covering and underlay on the balance (do not trust Table 6's D).
- Load test (optional but recommended before a sod roof): stack sacks of soil on a test bay at 1.5 × the design plan load for 24 hours, measure deflection with a taut string and rule (A06 Ch1 method), accept if under L/180 and fully recovered 12 hours after removal.
- Heat: smoke or candle test for draughts at the eaves, ridge and the plate; thermometer survey of ceiling and wall surface temperatures at −20 °C or colder; a surface within 3 K of the room air is well insulated.

## 12. Failure modes and 13. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Ridge sags, walls lean out at the top | no tie, slipped tie joint, rafter pairs without joists | install ties at once; shore the ridge on a temporary post; check tie joints against Table 3 |
| Rafter bows, bounces, creaks | span beyond Table 1, wet or weak timber, snow more than 2.0 kPa | add a mid-span support; clear snow; cut spans by one-third for aspen |
| Cracked rafter at the birdsmouth | notch deeper than 25–30 % depth | sister (bolt or peg) a full-length board alongside; reduce the notch on the next pair |
| Frost line and icicles on the eaves, frozen rafter ends | heel too low, thin fill at the wall | raise the heel; taper fill; seal air path from the room; vent gap open (original §5.4) |
| Wet or stained fill in spring | warm air reaching the cold roof (no air barrier, damp fill) | air seal the ceiling; dry or replace; confirm vent gap ≥ 5 cm (original §5.3) |
| Roof sheets lift or rattle in wind | too few fasteners, light roof | fasten every 30 cm along edges and closer at the eave and ridge; weigh the eaves |
| Sod roof leaks or sags | poles under Table 7, no eave stop, sod too wet | add mid-span support; improve the barrier; weigh the roof; cut the sod depth |
| Loft floor bounces | span over the 80 % rule or too slender | add a mid-span beam or a post; reduce stored load |

## 14. Maintenance
Check every tie joint, strap and peg each spring and autumn; re-wedge shrinking pegs. Clear snow at 60 cm settled depth (original §3.7): 60 cm at 200–300 kg/m³ is 120–180 kg/m² (1.2–1.8 kPa), consistent with the original ~150 kg/m². Keep vents open; re-level and top up fill every autumn (shavings settle 10–20 %); watch for mice. Re-seal air leaks before the cold. Inspect the roof covering after storms.

## 15. Resource use
Rafter cost rises with depth: Table 1 shows 50 × 250 at 400 mm spans 4.5 m for 25 % more wood than 50 × 200 (3.6 m), a 25 % gain in span. A taller heel costs wall height and some stone or logs but saves about 90 W at design cold, which is, on the original 4 kWh/kg × 0.6 basis, about 0.04 kg of wood per hour of the coldest conditions, or about 6 kg per cold week (168 h × 0.0375 kg/h). Air-sealing is the cheapest watt saved (original §2.3: 294 W for moss, clay and felt). The sod roof needs 2–3 times the frame and wall load; use it only where heavy poles and good soil exist.

## 16. Environmental limits
Snow, rain-on-snow (400+ kg/m³ gives 200+ kg/m² at 50 cm), chinook thaw and freeze, and gusts above 100 km/h all appear in central Alberta (original §1). Wet or frozen fill loses its R-value; do not insulate over a wet frame. Pegs shrink in dry winter air and swell in spring wet; use dry pegs and wedge them after a season. Fill on a sagging ceiling can bring the joists above their span. Wood below −30 °C is brittle: avoid shock when working. Roofs near treelines should allow for falling limbs.

## 17. Risks
Roof collapse; people on roofs or below sliding snow (original §3.6: never put a door or path under a metal slope); falls from the roof during building; fire (loft above the stove: keep the floor ≥ 1.2 m above an unprotected stove and 45 cm from single-wall pipe, original §3.10); carbon monoxide and smoke in lofts (A01 Ch3 stove and CO chapter); tie-joint failure under test (stand clear). Specialist or engineer review is needed before any roof over about 5 m span, any sod or heavy roof over occupied space, any public or communal building, any roof with a chimney through it, and any roof carrying stored grain or people above it. Not specialist-reviewed.

## 18. Conditions
- Standard (season, sawn timber, tools, time, test): May–September build; sawn or hewn rafters from Table 1 at 400 mm; pegged ties tested on a spare pair; raised heel 30–45 cm; fill 40 cm dry shavings or straw in joists plus cross layer; tie every rafter; tie plate to wall at 1.2 m; test before the first snow.
- Resource-constrained (poles, mixed timber, no tester): round poles by Table 2 and 80 % rule, aspen at two-thirds spans, doubled ties, spacing reduced to 400 mm, pegs ≥ 3 per foot, no sod; weigh fill with a bucket test; use shutters and air sealing first (original §2.3).
- Emergency (shelter in days): lean-to or shed at 3:12 to 6:12 with poles at half spacing and short span (under 2.5 m), tie by a continuous pole across the building; light covering (bark, boards); never occupy under a roof you have not tested; clear snow early; keep two exits; accept R-20 fill only.
- Last resort (no sawn timber, no tools): earth-sheltered or snow-banked lean-to with a ridge pole and closely spaced poles (spacing 30 cm or less) loaded no heavier than the pole table; keep span ≤ 2.0 m; shed snow before it settles; get out at the first creak.

## 19. Cross-references
Original Vol 6 Ch3 §1–§5, §3.8–3.10 (uplift, heel, loft); Vol 6 Ch1 §7 and A06 Ch1 supplement (member sizing, test); Vol 6 Ch2 and A06 Ch2 supplement (wall and footing loads, kern); Vol 5 Ch2 and A01 Ch3 stove, chimney and CO chapter; A01 stage01 cold refuge heat budget (independent heat method, same RSI factor); A04 (drawknife, spokeshave, auger, levelling); A05 (steelyard and balance); A10 reference cards (squares and roots); Vol 1 Ch2 (R-values basics).

## 20. Sources and verification status
- All calculations: review/calc/a06_ch3_roof_frame_calc.py with saved output review/calc/a06_ch3_roof_frame_calc.out.txt; every assertion passed on the final run. Method (beam theory, three-hinge arch thrust H = w a²/(2h), statics of dynamic pressure) is standard and re-derived, not looked up. The thrust formula was derived from statics (moment about the ridge hinge) in this run; no outside source checked it.
- Strength values (Fb 5 MPa, E 6000 MPa, Fv 0.5 MPa, tie tension 2.0 MPa, peg shear 8 MPa) are ASSUMED planning values, not graded design values. Peg dimensions and shear stress are not from a standard; the peg figures are for planning a test only.
- Snow: the NRC "Structural Commentaries (User's Guide – NBC 2015, Part 4)" excerpt defines Ss as the ground snow load with a 1-in-50 yearly exceedance probability (search excerpt, publications.gc.ca, accessed 2026-12-03). A worked example of NBCC 2015 gives Calgary Ss = 1.10 kPa, Sr = 0.1 kPa and another source Ottawa Ss = 2.4 kPa (secondary pages, skyciv.com and dlubal.com, accessed 2026-12-03). No Edmonton, Red Deer or foothills Ss value was verified; the original range 1.5–2.5 kPa and the 2.0 kPa design rule remain UNVERIFIED. NBCC also applies basic roof factor Cb = 0.8 and adds Sr; this supplement uses Cb = 1.0 (no reduction), which is conservative, as the original says "do not reduce for slope below 30°".
- Wind Cp 1.0–1.5 and ρ = 1.2 kg/m³ are assumed; no code pressure was consulted. Gusts of 100 km/h+ are from the original §1 [GEN].
- R values per inch, wood heating value 4 kWh/kg, stove efficiency 0.6 and degree-days 5,000–5,500 are the original's [GEN]/[UNCERTAIN] values and were not independently verified here.
- Verification label: Draft; Calculation-checked (author, script); not independently re-run by a second person; no physical test; not engineer-reviewed; Not specialist-reviewed.
- Still to do for Ch3: windows and glazing, doors, vapour control detail and the heating-stove placement (original §6–§9), straw-bale walls (§4.2) and straw-clay (§4.6).
