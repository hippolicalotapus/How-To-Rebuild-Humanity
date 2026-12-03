# A06 Ch5 supplement — Roads, culverts, log bridges, stone arches, ice crossings and the reaction ferry: sizing, re-check and tests
Additive draft. Extends original Vol 6 Ch 5 Parts 2 and 3 (roads, culverts, bridges, ferry) and Addendum A–C. Nothing in the original is replaced. Fences, barns, sawmills and workshops (Parts 4–7) are NOT covered here. Status: DRAFT, calculation-checked by the author only (review/calc/a06_ch5_roads_bridges_calc.py and .out.txt, 8 sections, every assertion passes). NOT ENGINEER-REVIEWED. NOT BRIDGE-INSPECTOR-REVIEWED. NOT SPECIALIST-REVIEWED. No bridge, culvert, arch or ferry has been built or load-tested. Strengths, soil values, ferry hull and rope coefficients are ASSUMED planning values. Two outside sources were consulted on 2026-12-03 (ice formula, Manning n); see §19.

## 1. Purpose
Give a builder with a measuring rod, a string and a pencil a way to (a) set road grade, crown and ditch by number, (b) size a culvert from what the creek actually did, not from a guess, (c) size a log stringer bridge **including the weight of the bridge itself**, which the original omits, (d) check a plank deck, a stone cap slab and a small stone arch, (e) decide whether ice will carry a person, a sleigh or a loaded team, and (f) size the cable, rope and anchors of a reaction ferry before a wagon is put on it. It also records where the original is confirmed, where it is thin, and where it should carry an additive note (§20).

## 2. Principles
1. **Water decides the life of a road.** Gravel, crown, ditch and culvert are all ways to get water off or under the road quickly. A road that holds water is a road that fails in the first thaw.
2. **A culvert carries the flood you saw, not the flow of a normal day.** Size it from the flood mark (width × depth in the natural channel), then add margin. Capacity of a full pipe follows Manning: Q = (1/n) A R^(2/3) S^(1/2), R = A/P. A rougher wall (stone, n about 0.022) carries about 60 % of a smooth wooden one (n about 0.013).
3. **A bridge carries its own weight first.** Stress in a log stringer = (wheel moment + dead-load moment) / S. For a short span the wheel dominates; as the span grows the log's own weight and the deck it carries take a larger share. Strength in bending is the limit, not sag (confirmed by the original).
4. **The worst wheel is the design wheel.** With a deck of planks the load spreads to neighbouring stringers, but how much is unmeasured. This chapter shows the strict case (one stringer takes the whole wheel) and one assumed shared case, and says which is which.
5. **Wood lasts in two ways: always wet or always dry.** The wet-dry boundary rots. Every detail in a bridge or culvert either keeps wood dry (air gaps, caps, drainage) or keeps it wet (below permanent water). Soil contact with timber is the usual failure.
6. **Arches push sideways.** A stone arch is safe only if its abutments resist the horizontal thrust H: H ≈ w L² / (8 f) for a parabolic line of thrust under uniform load w, span L, rise f.
7. **Ice carries by the square of its thickness.** Gold's rule: allowable gross load P (kg) = A h², with h in cm of sound clear ice. White (snow) ice is weaker; use half the thickness.
8. **A ferry's pull is the stream's own push.** Hull force F = ½ ρ v² A C_N rises with the square of current speed; cable tension rises as F L / (4 d). Doubling the current quadruples the rope.
9. **The failure points are the cut end of a log, the ground it sits on, the inlet of a culvert and the first spring.** Inspect them on a dated schedule.

## 3. Prerequisites
Original Vol 6 Ch 5 Parts 2–3 and Addendum A–C (read first). A06 Ch1 (round-log section modulus S = 0.0982 D³, planning Fb = 5 MPa, E = 6,000 MPa, Fv = 0.5 MPa, the 5W/8 test load, bearing 1.5 MPa cross-grain). A06 Ch2 (footing below frost, free-standing wall stability, bearing). A06 Ch4 (Manning ditch table; weir coefficient; Ch4 §10 ditch checks). A04 (lime mortar, rope and cordage; the original sends cordage to Vol 4 Ch 5). A10 reference cards for squares and roots. A05 steelyard for weighing test loads.

## 4. Materials
- **Road:** gravel (clay-bound if possible), clay-bearing fill, logs and stone for cross-drains.
- **Culvert:** straight logs (spruce, tamarack, preferably peeled), flat stone slabs ≥ 12 cm thick, dry-laid wall stone, riprap 20–30 cm.
- **Bridge:** straight peeled stringers (spruce, pine, tamarack; not poplar or green spruce for main stringers, original §3.9), sawn or split deck plank 10–12 cm thick, spikes or hardwood trunnels, curb logs 20 × 20 cm, log cribs or stone for abutments, clean gravel to below frost.
- **Arch:** dressed or well-fitted stone, lime mortar (A04), planks and poles for centring, wedges.
- **Ferry:** flat scow (plank on log frame, oakum or moss and pitch), long rope or wire, deadman logs, tall bank posts, pulley or iron ring, bridle lines.
- **Test kit:** measuring rod, 3 m board with plumb bob, string, awl, bucket and steelyard, heavy stones or water barrels of known weight, ice chisel or axe.

## 5. Tools and how to make them
- **Grade board.** A straight 3 m board, a plumb bob (stone on string) hung from one end; make a mark at 15 cm below the opposite end when level. If the plumb string crosses that mark the slope is 5 % (15 cm / 3 m). Rise per 3 m: 8 % = 24 cm, 10 % = 30 cm, 12 % = 36 cm, 15 % = 45 cm (script §1). Calibrate the board on ground you have levelled with water in a clear trough.
- **Crown template.** A board cut to the road's half-width with a notch giving the rise (6, 8, 10 cm per 2 m half-width at 3, 4, 5 %; 9, 12, 15 cm per 3 m half-width). Drag it across the road to check the crown.
- **Flood-mark rule.** A stake and a cord level across the channel at the highest debris line or scar; measure depth at five points and the width at the line.
- **Awl probe.** A sharp iron spike in a wooden handle; 6 mm penetration into a stringer end means rot (original §3.9).
- **Deflection string.** A taut string across the bridge from end to end, and a rule held vertically to read the gap at midspan (as A06 Ch1 §5).
- **Ice chisel and test pole.** An axe or iron bar on a pole to chop a test hole and measure thickness; a straight pole to carry horizontally across the body.
- **Tripod and winch** for placing stringers: as A06 Ch4 §5. Never stand under a log being lifted (original safety note).
- **Rope.** Hand-twisted fibre rope: A04 cordage chapter. No procedure here ends at "buy a wire rope"; a fibre-rope path is given in §10.8 with the diameters that path demands.

## 6. Substitutions
| Missing | Use | Limit |
|---|---|---|
| Gravel | Crushed rock, or compacted clay-sand mix with ditches kept clear; or corduroy over soft ground | Clay alone turns to gumbo wet; replace by gravel as soon as it exists |
| Sawn deck plank | Logs split flat side up, adzed | Check thickness at the thinnest point against §10.5 |
| Stone slabs for culvert cap | Two or three peeled logs ≥ 20 cm diameter laid close | Replace ends first; see §10.3 |
| Lime mortar | Dry-laid arch with clay-and-lime slurry joints; or avoid the arch (use log stringers) | Mortar-less arches are for very small spans only, unverified |
| Bridge stringer of 31–38 cm diameter | Two smaller logs side by side, pegged with hardwood dowels at ≤ 3 × depth, only if continuous full length; or add a pier | Doubling gives about twice S, not four times; see A06 Ch1 §6 |
| Wire rope for ferry | Two or three parallel hand-twisted ropes; shorter span; lower sag ratio; run only in slow water | See §10.8: fibre rope for a 100 m span at 1.5 m/s is 40–60 mm; refuse the crossing above 1.5 m/s |
| Stopwatch for ice or current speed | Float a chip over a measured 10 m; seconds by pendulum (A06 Ch4 §5) | ±20 % at best |

## 7. Steps and conditions

### 7.1 Standard condition (tools, labour and time; permanent crossing)
1. **Walk the route** in spring and after rain (original Part 2.1). Set the centreline with stakes every 20 m.
2. **Set the grade** with the grade board (§5). Target under 5 %; sustained maximum 8–10 %. At 10 % on gravel (rolling resistance 0.04) a loaded wagon needs 1.37 kN per tonne (§10.1); at 15 % on soft earth 2.45 kN per tonne, nearly three times the 5 % gravel figure.
3. **Build and crown** as the original 2.3; check with the crown template. Use 4–5 % crown on a 4 m surface (3 % gives only 6 cm of centre rise; the original's "8–10 cm" needs 4–5 %).
4. **Cross-drains** at the original spacing; outlet onto stable ground.
5. **Culverts:** read the flood mark, compute the needed area (§10.2), choose stone box or log; set inlet and outlet aprons; trash rack in beaver country.
6. **Bridge:** survey span, flood and ice-jam marks; size stringers by §10.4 including dead load; set abutments below frost on gravel; keep every timber end clear of soil; place stringers and cross-ties; lay deck; curbs; approaches; ditches drained away from the abutments.
7. **Test** (§11) before traffic. Post the load limit.
8. **Inspect** after the first heavy rain, in March before breakup and after every spring.

### 7.2 Resource-constrained condition (no sawn timber, little stone, few people)
1. Use the existing track; improve only the bad places: gravel over the soft patch, a log culvert, a water bar at the washout.
2. Build one-lane roads at 3.5 m with turnouts every 150–300 m (original 2.2).
3. Footbridge only (1.2 m wide, 3 stringers 20–25 cm, 4 m span): crowd load 4 kPa on 1.2 m deck gives a line load of 4.8 kN/m; bending stress for a 25 cm log carrying a 0.4 m strip is well inside 4.5 MPa (§10.4 note). Never drive a wagon across it.
4. Culvert from two or three peeled logs ≥ 20 cm laid tight, covered with ≥ 45 cm of fill (original ≥ 30–45 cm; 45 after repair). Replace the ends first when they rot (§12).
5. Use the ford, with poles marking the path, until a bridge can be built; the ford rule is in the original 3.1 (≤ 30 cm for people on foot, ≤ 60 cm for wagons, never in fast or spring flow).

### 7.3 Emergency condition (a crossing is out and must be passable in hours)
1. Mark the gap; keep people and animals back from the undermined edge (original Addendum C step 1).
2. Cross by a corduroy of logs 15–20 cm diameter laid tight on two sleepers (original 2.6), or a single footlog with a handrail, for **people only**.
3. If a vehicle must cross a 2–3 m gap: lay the heaviest straight logs available at 0.5–0.6 m spacing, at least 31 cm at the mid-length for a 4 m span (§10.4, strict case) or 24 cm for 2 m, with a plank deck; unload and lead animals across **one wheel at a time** in the first tests, then at walking pace; no load above what you tested.
4. Re-do the proper repair (original Addendum C) when the flood has dropped. Do not leave an emergency crossing in place over a spring.

### 7.4 Last-resort condition (no tools but axe, rope and stone)
1. Cross shallow streams by **stepping stones** or a footlog with a rope handrail.
2. For a vehicle: ford only when water is below the axle and the bed is firm; scout on foot with a pole; refuse if the flow is faster than a brisk walk (about 1.5 m/s) or the depth is over 60 cm.
3. For ice: use §10.7. In doubt, do not cross; walk round, or wait until the ice is thicker.
4. Cross a larger river only by ferry or not at all (§10.8). A hand-hauled raft on a rope across a **slow** stretch is a last resort for people and light loads, with a lifeline.

## 8. Drawings
Plate A06-P06 (development/illustrations/A06/A06-P06-stringer-bridge-section-20261203T223436Z.svg): 4 m stringer bridge side section and cross-section, with wheel load, flood clearance, abutment, mudsill, air gap, deck layers and approach drain. Plate A06-P07 (A06-P07-culvert-and-crown-20261203T223436Z.svg): road crown with ditches and gravel layers, and a stone box culvert section with slab, fill, aprons, outlet fall, trash rack and spillway dip. Both monochrome, labelled, dimensioned where drawn, not to scale. Both were rendered and viewed.

## 9. Measurements to take (record on the crossing's log sheet)
Grade at every 20 m stake; crown rise at three stations; flood-mark width and depth (five points); ice-jam scar height; bank soil type and frost depth if known; stringer mid-length and small-end diameter, species, grade by eye; span (clear) and bearing length; deck plank thickness; deflection under test load (nearest 1 mm); culvert opening width × height and fall; ice thickness at 5 points; current speed by float over 10 m.

## 10. Formulas, worked examples and tables
All strengths and soil values are ASSUMED unless marked. Script section numbers in brackets.

### 10.1 Grade and haul [script §1]
Grade % = 100 × rise ÷ run. A 3 m board gives 15 cm at 5 %. Pull per tonne of gross load P = g (c + grade) with c the rolling coefficient (0.04 on gravel, 0.10 on soft earth, both assumed, unverified):

| Grade | Gravel c = 0.04 | Soft earth c = 0.10 |
|---|---:|---:|
| 5 % | 0.88 kN/t | 1.47 kN/t |
| 8 % | 1.18 | 1.77 |
| 10 % | 1.37 | 1.96 |
| 15 % | 1.86 | 2.45 |

Worked example: a 2 t wagon at 10 % on gravel needs 2.7 kN; on a 5 % grade 1.8 kN. A horse's sustained pull of roughly a tenth of its weight is the common rule of thumb (unverified), about 1.2–1.4 kN for a 1,200–1,400 kg animal, so a single horse reaches its practical limit near 10 % with a 2 t load: the original's "short pitches to 12–15 % with extra animals" is consistent.

### 10.2 Culvert capacity and the flood-mark rule [script §2]
Manning: Q = (1/n) A R^(2/3) S^(1/2). Coefficients from the Engineering Toolbox table (accessed 2026-12-03): wood unplaned 0.013; rubble masonry 0.017–0.022 (the larger value is used here); earth channel with cobbles 0.035.

| Opening 45 × 45 cm, full flow | S = 2 % | S = 4 % |
|---|---:|---:|
| Wood, n 0.013 | 513 L/s (2.5 m/s) | 726 L/s (3.6 m/s) |
| Stone, n 0.022 | 303 L/s (1.5 m/s) | 429 L/s (2.1 m/s) |

Worked example, original 2.5 "flood mark plus a third". Creek flood mark 1.2 m wide × 0.40 m deep, slope 1 %, n 0.035: A = 0.48 m², Q = 0.53 m³/s, V = 1.1 m/s. Culvert area by "+ a third" = 0.64 m²; by Addendum C "1.3 ×" = 0.62 m². A square stone box of side 0.80 m (0.64 m²) at 3 % fall, n 0.022, carries 1.72 m³/s full flow (3.2 times the flood). **Capacity is not the limit; the inlet is.** A culvert chokes at the inlet (debris, ice, beaver) and the opening acts as an orifice: Q = C_d A √(2 g H) with C_d 0.6 (assumed):

| Head above centre of 45 × 45 opening | 0.3 m | 0.6 m | 0.9 m |
|---|---:|---:|---:|
| Orifice flow | 295 L/s | 417 L/s | 511 L/s |

So the original's minimum 45 × 45 cm opening passes about 0.3 m³/s with the road acting as a dam 30 cm over the centre. How much ground can it drain? Rational method Q = C i A / 360 (Q m³/s, i mm/h, A ha; C and i **assumed**, unverified): at C 0.3 and i 50 mm/h a stone 45 × 45 box at 2 % (303 L/s) serves up to 7.3 ha; at C 0.5, i 50 mm/h, 4.4 ha; at C 0.5, i 100 mm/h, 2.2 ha. That is a roadside ditch or a seasonal gully, not a creek: **for anything with a visible bed, use the flood mark.** Local rainfall intensity and the snow-melt peak must be taken from local records; none is fetched here.

### 10.3 Culvert cover: stone slab and pole check [script §3]
A wheel of 10 kN (the original's design wheel including impact) spread at 1:1 through 0.30 m of fill (assumed) over a 0.20 × 0.25 m tire patch gives 14.7 kPa on the slab. Add fill 5.4 kPa (18 kN/m³) and slab weight 3.1 kPa (12 cm at 26 kN/m³): 23.2 kPa. A 12 cm slab on a 0.60 m gap: M = wL²/8 = 1.04 kN·m per metre width, S = t²/6 = 2,400 cm³ per metre, stress 0.44 MPa. Sound slab flexural strength is not known here; if 3 MPa is assumed for a flawed natural slab the factor is 6.9. Thinner or wider: 10 cm on 0.60 m 0.61 MPa; 10 cm on 0.80 m 1.09 MPa; 15 cm on 1.0 m 0.80 MPa. The original's "slabs at least 10–15 cm" holds on a 0.45–0.60 m gap; do not stretch it beyond about 0.8 m for 10 cm slabs. Always reject slabs with cracks, shale layers or a bed plane parallel to the face. Pole cover: a 20 cm peeled pole across a 0.60 m gap carrying the whole wheel plus its own fill: 1.98 MPa against Fb = 5 MPa. Passes.

### 10.4 Log stringer bridge: wheel, dead load, sharing, shear, bearing [script §4]
**Re-run of the original.** Wheel P = 10 kN at mid-span, one stringer. M = PL/4. S = π D³/32.
- 4 m, D = 30 cm: M = 10.0 kN·m, S = 2.65 × 10⁶ mm³, **3.77 MPa** (original 3.8); deflection P L³/(48 E I) = **4.2 mm** (original about 4) with E 8,000 MPa.
- 25 cm: **6.52 MPa** (original 6.5). Original Addendum A.1 (design target ≤ 4.5 MPa) stands: 25 cm at 4 m is unacceptable.
- Addendum B.1 round-log table: all five rows re-run to 4.18–4.35 MPa (≤ 4.5, pass). Hewn-square rows 4.10–4.37 MPa, sag 1.9, 3.6, 6.0, 8.5, 11.0 mm against 2, 4, 6, 9, 12 mm in the original (agrees within 1 mm).
- Shear (original A.1): 4V/(3A) with V = P/2 gives 0.19 MPa (reproduced). The worst shear is a wheel directly over the support: V = P + half the dead load = 12.9 kN → **0.24 MPa**, margin 2.0 against the assumed Fv 0.5 MPa. Do not split or notch the ends (original: ≤ 1/4 depth).
- Bearing: 12.9 kN on a flat seat 100 × 500 mm is 0.26 MPa (assumed cross-grain limit 1.5 MPa). A round log placed on a round mudsill has a small contact: **adze a flat seat at least 100 mm wide**.

**What the original leaves out: dead load.** Take green spruce 7 kN/m³ (assumed), stringers at 0.70 m, one plank layer (10 cm) or two layers (20 cm). Dead line load = stringer self weight + deck strip, and its moment wd L²/8 adds to the wheel moment:

| Span, original Ø | Wheel only | + dead, deck 10 cm | + dead, deck 20 cm |
|---|---:|---:|---:|
| 2 m, 23 cm | 4.19 | 4.51 | 4.72 |
| 3 m, 26 cm | 4.35 | 4.91 | 5.23 |
| 4 m, 29 cm | 4.18 | 4.97 | 5.38 |
| 4 m, 30 cm | 3.77 | 4.52 | 4.89 |
| 5 m, 31 cm | 4.27 | 5.36 | 5.89 |
| 6 m, 33 cm | 4.25 | 5.64 | 6.27 |
(stress in MPa, strict case: one stringer takes the whole wheel; target ≤ 4.5.)

**Finding F1.** The original table sizes (B.1) are met by the wheel alone. With the bridge's own weight, and the strict one-stringer worst case, they exceed 4.5 MPa by 0.0–1.8 MPa (the larger the span the worse). Diameters needed for ≤ 4.5 MPa including dead load, strict case: 2 m 24 cm; 3 m 27–28 cm; 4 m 31 cm; 5 m 34–35 cm; 6 m 36–38 cm (deck 10 cm – deck 20 cm). At the planning Fb of A06 Ch1 (5.0 MPa) and a 20 cm deck: 23, 27, 30, 33, 36 cm. With load sharing the picture relaxes: if the worst stringer takes 60 % of the wheel (an ASSUMED sharing factor), a 30 cm log at 4 m with a 20 cm deck is 3.4 MPa. The sharing factor has not been measured. **Until a load test shows it, use the strict diameters** for any bridge wagons will cross, and treat the original's table as the minimum for the sharing case. The original's own range "over 4.5–6 m: 35–45 cm" in §3.3 is consistent with the strict values.

Worked example, 4 m bridge: strict case, two-layer deck, Fb = 4.5 → 31 cm at mid-length. Take 32 cm (round up, add 2–3 cm for knots as the original says): wheel moment 10 kN × 4 m / 4 = 10 kN·m; S = 0.0982 × 32³ cm³ = 3,218 cm³ → 3.1 MPa; dead load about 1.5 kN/m → +1.0 MPa; total 4.1 MPa. Mid-length diameter must be the **small end's** reading at mid-span, not the butt.

**Footbridge note.** Crowd 4 kPa on a 1.2 m deck with 3 stringers: each carries a strip 0.4 m wide, 1.6 kN/m; 4 m span: M = 3.2 kN·m (+ dead load about 0.8 kN·m), S for 25 cm = 1,534 cm³ → 2.6 MPa. Passes with margin; a handrail at 1 m carries 0.75 kN/m horizontal if people lean (assumed, unverified; build it rigid).

### 10.5 Deck plank [script §5]
One wheel (10 kN) on a single 25 cm-wide plank: M = PL/4, S = b t²/6. 10 cm on 70 cm: 4.20 MPa (orig 4.2). 10 cm on 90 cm: 5.40 (orig 5.4, marginal). 12 cm on 90 cm: 3.75 (orig 3.8). Plank shear 0.25–0.30 MPa, fine. The rule "thickness ≥ spacing/7" requires 12.9 cm at 90 cm spacing, so the 12 cm / 90 cm entry (OK in the original table) is 7 % under the rule; use 13 cm or hold spacing to 84 cm. Plank thickness is the true as-sawn or split minimum, not the nominal.

### 10.6 Stone arch, order of magnitude [script §6]
Not an arch analysis. Span 3 m semicircular (rise 1.5 m), ring 0.30 m (original: 1/10 span, min 30 cm), 0.6 m fill and 0.3 m surfacing: average load 23.7 kPa, total 71 kN per metre of length, thrust at the crown H = wL²/(8f) = **17.8 kN/m** (uniform-load, parabola approximation). Abutment 1.2 m wide × 1.5 m high, stone 22 kN/m³, friction 0.5: sliding factor 2.1, overturning factor 2.3 (1.0 × 1.5: 1.9 and 1.75; 1.5 × 1.5: 2.4 and 3.2). A wheel adds only about 2.4 kPa over a 2 m patch against 23.7 kPa of dead load, but a **point-load line-of-thrust check was not done**: the crown thickness rule of 1/10 span is the original's, not verified here. Abutments with factors under 2 should be thickened; segmental arches push harder (original). The most important test is the one in the original: watch for the crown sinking or quarter-point cracks after centring is struck, and keep the centring at least 4 weeks. Unverified: lime mortar strength after 4 weeks, rise-to-span rules, bearing of the abutment soil.

### 10.7 Ice [script §7]
Gold's formula P = A h², P in kg, h in cm of sound clear ice. The NWT Norex guideline (fetched 2026-12-03) uses A = 4 (routine), 5 (enhanced construction) and 6 (enhanced operations) and gives the A = 4 chart values 20 cm 1,600 kg; 30 cm 3,600 kg; 40 cm 6,400 kg (reproduced). It applies to moving loads, not parked ones. Use A = 4.

| Clear ice h | A = 4 | A = 5 | White ice (half h), A = 4 |
|---|---:|---:|---:|
| 10 cm | 400 kg | 500 kg | 100 kg |
| 15 cm | 900 kg | 1,125 kg | 225 kg |
| 20 cm | 1,600 kg | 2,000 kg | 400 kg |
| 25 cm | 2,500 kg | 3,125 kg | 625 kg |
| 30 cm | 3,600 kg | 4,500 kg | 900 kg |
| 40 cm | 6,400 kg | 8,000 kg | 1,600 kg |

Loads from the original's own classes: a person with a pack (100 kg) needs 5 cm by the formula (the original's 15 cm is a larger, prudent figure); horse + light sleigh + driver 930 kg needs 15 cm (original 25–30 cm, margin 2.7 to 3.9 on the load); loaded team and sled 3,180 kg needs 28 cm (original 40 cm, margin 2.0). **The original thresholds all exceed the A = 4 requirement. Keep them.** Condition caveats are unchanged and more important than the formula: no ice over currents, springs, inlets, outlets, under drifts, at night, in a thaw or in spring; park nothing on the ice.

### 10.8 Reaction ferry [script §8]
Hull (scow 10 m × 0.4 m draught = 4 m² side area) force F = ½ ρ v² A C_N. C_N for a flat hull at 30° to the stream is ASSUMED 0.3–1.0; 0.6 is used. At v = 1.0, 1.5, 2.0 m/s: F = 1.2, 2.7, 4.8 kN. The cable is deflected downstream; for a force F at midspan and lateral deflection d on span L, T = F L / (4 d) (small-angle). For L = 100 m, d = L/20 (the original's sag range 1/20–1/15 is a vertical clearance figure; using it as the lateral deflection is an ASSUMPTION):

| Current | F | T, d = L/15 | T, d = L/20 | Rope needed at break load 5 T (new fibre, k 0.04 kN/mm²) | Hand-made/aged fibre (k 0.02) |
|---|---:|---:|---:|---:|---:|
| 1.0 m/s | 1.2 kN | 4.5 kN | 6.0 kN | 27 mm | 39 mm |
| 1.5 m/s | 2.7 kN | 10.1 kN | 13.5 kN | 41 mm | 58 mm |
| 2.0 m/s | 4.8 kN | 18.0 kN | 24.0 kN | 55 mm | 77 mm |

(Rope break load = k D²: k is ASSUMED, not a published value; test one length to destruction by hanging weights to find the real value before any trust; see §11.) **Rule from this table: do not operate a hand-made fibre-rope reaction ferry on a 100 m span above 1.5 m/s, and prefer 1.0 m/s.** Anchors: a deadman log 2 m long buried with its top at 1.7 m and bottom at 2.0 m depth gives passive soil resistance ½ γ K_p (z₂² − z₁²) b = 60 kN dry (γ 18 kN/m³, φ 30°, K_p 3.0, all assumed); half for saturated soil, 30 kN, a factor of 2.2 on 13.5 kN. Deeper and longer deadmen, or two in series, are needed for higher tension. Ice and spring flood would exceed every figure here: take the cable down before freeze-up (original).

## 11. Inspection and tests
1. **Roads.** After first heavy rain and during melt: crown template, ditch inverts, cross-drain outlets, ruts. Record the grade at each stake.
2. **Culvert.** Pour a bucket at the inlet: the water should enter and leave without pooling. After spring melt, measure flood marks against the opening. Replace ends of log culverts first.
3. **Bridge load test, steps.** Pre-set the deflection string. Walk over; cross with empty cart; cross with the loaded cart at walking pace, one person clear to the side. Static test: stack a test load of 5/8 of the design wheel at mid-span of one stringer (A06 Ch1; a mid-span point load of 5W/8 reproduces the mid-span sag of a uniform load W, so this is a stiffness check, not a strength check) and measure sag. **Warning level:** sag more than L/200 (2 cm at 4 m) or a creaking, split or any permanent set on unloading. Keep people **out from under** the bridge during the test.
4. **Measuring load sharing** (to check the assumed factor 0.6): put the full test load on one stringer (over its top, mid-span) and read the deflection of that stringer and of its neighbours; the ratio of the neighbour's deflection to the loaded one shows how much the deck shares. Record in the verification register as a physical test only when done and written down.
5. **Arch.** Level reading at the crown and quarter points before and after striking the centring, at 1, 2 and 4 weeks; any cracking or a sag over 5 mm: stop use and shore.
6. **Ice.** Chop a hole every 15–20 m across the crossing; measure clear (not snow) ice thickness; refuse white ice below double the thickness needed.
7. **Ferry.** Trial in slow water first; measure bridle angle and crossing time; check cable tension by plucking and sag by sight line; test the rope sample to destruction (hang weights, double each time) to get k.

## 12. Failure modes and troubleshooting
| Failure | Cause | Warning | Action |
|---|---|---|---|
| Stringer cracks at mid-span | Overload, missing dead load in the sizing, knot or rot in the middle third | Sag over L/200; checks widening | Unload; add stringers or a pier; pick a larger diameter by §10.4 |
| Stringer end splits or crushes | Notch, small bearing, soil contact | Awl > 6 mm | Cut back to sound wood; adze a 100 mm seat; air gap |
| Plank breaks | Too thin for the stringer spacing | Deflection under a foot | Replace with thickness ≥ spacing/7 |
| Abutment slumps | Undercut by flood, scour | Gap at approach | Refill with gravel; extend toe stones |
| Culvert plugged | Small opening, no rack, beaver | Water ponding on the inlet side | Enlarge; trash rack; spillway dip |
| Road washes out | Culvert too small or inlet blocked | Water flowing over the surface | Stop traffic; Addendum C |
| Ruts, mud | Wet fine soil; gravel too thin | Standing water in the track | Gravel; crown; cross-drains; keep wagons off in breakup |
| Arch cracks | Weak abutments, early removal of centring | Crack at quarter point or crown settling | Stop use; shore; thicken the abutment |
| Ferry cable slackens or rope parts | Underestimated stream force; chaffed rope | Visible chafe, stretch | Take out of service; replace; see §10.8 |
| Ice breaks | Overweight, current, thaw | Cracking, water at the surface | Lie flat, spread weight, roll to the edge; pole and rope |

## 13. Maintenance
Probe all timber ends yearly (March, before breakup; original B.3). Replace log culvert ends when rot reaches 6 mm. Re-gravel ruts each summer. Clear debris from piers and culvert inlets monthly in the ice-free months. Re-check deflection against last year's mark. Post and update the load limit; halve it during thaw (original B.3).

## 14. Resource use
A 4 m stringer bridge uses five to six 31–38 cm logs (the strict case needs 31 cm at 4 m, original 30 cm), about 0.3–0.5 m³ per log, 7 kN/m³ green. Dead load per stringer including the deck strip is about 1.5 kN/m (150 kg per metre), so a 4 m bridge deck and stringers weigh about 6 kN per stringer line (600 kg), 3.6 t for six lines. Labour figures from the original Part 8 labour guides remain flagged **[VERIFY locally]**; this chapter adds none.

## 15. Environmental limits
Freezing and thaw (breakup, frost heave) set the maintenance calendar; ice-jam scars set the bridge height; flood marks set the culvert; frost depth 1.8–2.4 m for Alberta clay (original, unverified here) sets abutment depth. Hot dry spells dry timber and open checks: re-probe. Beaver activity affects culverts all year.

## 16. Risks
Falling logs while lifting; drowning at fords, ferries and ice; collapse of an unstable bank; people under a bridge during a test; overloaded bridge in thaw. Everything in this chapter is a **planning** estimate. A crossing that carries people over deep water or ice, or that carries loads above those tested, should be treated as **not engineered**: test, post a limit, and do not allow children or crowds on it until a qualified person has reviewed it.

## 17. Cross-references
Vol 6 Ch 1 §7 and A06 Ch1 (beam sizing, test load, planning strengths). Vol 6 Ch 2 and A06 Ch2 (footings, frost, wall stability). Vol 6 Ch 4 and A06 Ch4 (Manning, spillway, pumps; water for the ferry crew). Vol 6 Ch 6 §9.3 (flood and water safety). Vol 4 Ch 3 and Ch 5 and A04 (lime, mortar, cordage). Vol 5 Ch 5 §3.3 and Vol 10 Ch 2 (ice safety). A10 (squares, roots, area cards). A05 (steelyard for test loads, wheel and gear work).

## 18. Verification status and what was done
Label: **Draft; Calculation-checked by the author only** for the arithmetic in §10; **Source-supported** only for the Manning n values and Gold's formula coefficient (two secondary or agency sources, §19). Nothing is labelled specialist-reviewed or physically tested. The script reproduces every number in §10 and the original's worked example and tables. The one real finding (F1, dead load) comes from the author's own assumptions (7 kN/m³, 0.70 m spacing, deck 10 or 20 cm), not from a source.

## 19. Sources and open items
- Engineering Toolbox, "Manning's Roughness Coefficients for Open Channel Flow", accessed 2026-12-03: wood unplaned 0.013, rubble masonry 0.017–0.022, earth channel with cobbles 0.035. Secondary source.
- NWT Department of Infrastructure, "Guidelines for Safe Ice Construction" (Norex ice road construction guideline), fetched 2026-12-03: Gold's formula P = A h² (kg, cm), A = 4, 5, 6 by level, A = 4 chart values 1,600 kg at 20 cm, 3,600 kg at 30 cm, 6,400 kg at 40 cm; "not appropriate for stationary loads". Government guidance for managed ice roads, not a rule for small-scale crossing.
- Not sourced and unverified: all strengths (Fb, Fv, E, cross-grain bearing), green wood density 7 kN/m³, the 60 % sharing factor, hull coefficient C_N, rope constant k, soil friction angle and density, rolling coefficients, the 1:1 load spread, stone slab flexural strength, the rational-method C and i, frost depth, Alberta flood and ice-jam levels, the arch thickness rule. Task X4 should find: a source for bridge timber strengths and dead-load practice, a local rainfall intensity and melt-peak method, a rope breaking-load table for manila and hemp, and primary ice-travel guidance. Specialist review needed: a civil or bridge engineer for the bridge, arch and ferry; physical load test; rope-destruction test.

## 20. Proposed additive correction notes (Calculation-checked; Tier 1 candidates under DECISION-002 B only where marked)
- **C-A06-16 (Tier 1 candidate: arithmetic, internal consistency)** Vol 6 Ch 5 §3.3 / Addendum B.1: stringer sizes are checked for the wheel only. Add: with the bridge's own weight (stringers plus deck at 0.70 m spacing, green spruce 7 kN/m³ assumed) and one stringer taking the whole wheel, stress is 4.5–6.3 MPa; strict diameters for ≤ 4.5 MPa are 24, 27–28, 31, 34–35, 36–38 cm for 2–6 m. Original values hold if the deck shares load (60 % assumed, not measured). Banner: Not specialist-reviewed.
- **C-A06-17** Addendum B.2: the table row "12 cm at 90 cm: OK" falls under the stated rule (thickness ≥ spacing/7 = 12.9 cm); add the note and the 84 cm spacing or 13 cm plank.
- **C-A06-18** Part 2.3 crown: "3–5 % ... centre about 8–10 cm higher on a 4 m road" is true only at 4–5 %; 3 % gives 6 cm.
- **C-A06-19** Part 2.5: add the inlet-control orifice figures (§10.2) and the note that capacity is the inlet's, not the pipe's; the 45 × 45 cm opening drains only about 2–7 ha under the stated assumptions.
- **C-A06-20** Part 2.5 stone cap slab: add the span limit (10 cm slab ≤ 0.8 m gap) and the rejection rule for cracked or bedded slabs.
- **C-A06-21** Part 3.8: the ferry sag ratio 1/20–1/15 is a vertical clearance; add the cable-tension and rope-diameter table (§10.8), the 1.5 m/s limit for fibre rope on 100 m, and the rope break-test requirement.
- **C-A06-22 (note only)** Part 2.7 ice: A = 4 Gold check shows all stated thresholds exceed the formula; add the source (NWT Norex guideline), the white-ice halving and the caveat that formula is for moving loads.

## 21. What remains for A06 Ch5
Fences, barns, sawmills and workshops (Parts 4–7), pit saw and water sawmill arithmetic, pier and ice-force design, the full labour guide check, and a revision to the original table once a load test fixes the sharing factor. Not done in this increment.
