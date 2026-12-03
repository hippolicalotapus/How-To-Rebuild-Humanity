# A09 Chapter 1C — Shallow underground mining: pillar checks, timber sets, lagging and haulage

Status: DRAFT. NOT SPECIALIST-REVIEWED. Develops Vol09 Ch1 Part 4 (4.2 room-and-pillar, 4.3 timber sets, 4.4 hauling). Original text is preserved unchanged in the archive; where this chapter disagrees with it, the disagreement is logged as a proposed correction (C-A09-5 to C-A09-7) and the original is not edited. All numbers come from review/calc/a09_timber_sets_pillars_calc.py (output saved beside it). No mine, set, pillar or cart was built or tested. The wood strengths are small clear-specimen values; the roof-load model is a simple, deliberately labelled assumption. This chapter helps a crew decide *whether not to* go underground, and how to hold up a small opening if open-pit work has already been ruled out. It does not replace a qualified mining engineer, and it is not publication-approved.

## 1. Purpose
To give a crew (a) a pillar check that shows what the original rule really leaves in the ground, (b) a way to choose pole diameter, set spacing and lagging thickness from a stated, adjustable roof-load assumption instead of by habit, (c) the geometry to cut a leaning square set so it fits first time, and (d) a measured, not guessed, rule for tram grade and push force.

## 2. Principles
1. **Open pit first.** The original (Part 4, Part 20) puts strip digging ahead of any tunnel. Everything below applies only after that test fails.
2. **A support carries a loosened block, not "the mountain."** Rock or coal that has cracked drops onto the cap. Model it as a block of height h_r over the opening: pressure q = ρ × g × h_r. With ρ = 2,400 kg/m³ (ASSUMED), each metre of h_r is 23.5 kPa. h_r is the unknown that matters most. It is **ASSUMED** here (0.3, 0.6, 0.9, 1.2 m) and must be judged from the ground you actually see (Section 7 step 2).
3. **Round pole in bending.** A cap is a beam resting on two legs: end reaction R = w·L/2, bending moment M = w·L²/8, bending stress σ = M/Z with Z = π·d³/32 for a round pole of small-end diameter d, deflection δ = 5·w·L⁴/(384·E·I) with I = π·d⁴/64. Here w = q × set spacing s.
4. **Strength is cut by a safety factor.** Wood Handbook values are for small, clear, straight-grained, defect-free pieces tested briefly. Poles have knots, sloping grain, taper, rot and carry load for weeks. This chapter divides modulus of rupture (MOR) by **4** for bending and across-grain crushing strength by **2** for bearing. Both factors are **ASSUMED** (no mining code was read). They are a floor on caution, not a proven margin.
5. **Spans and spacing are not free.** Load per set rises in direct proportion to spacing s. Bending stress in the **lagging** rises with s². Widening from 1.0 m to 1.5 m multiplies the lagging thickness by 1.5 and the cap load by 1.5.
6. **Pillars are in compression, and the coal "arches."** Average pillar stress by the tributary-area method: σ_p = γ·H·((w + r)/w)² for square pillars of width w with rooms of width r, cover depth H, unit weight γ = 24.5 kN/m³ (ASSUMED, 2,500 kg/m³). Extraction ratio e = 1 − (w/(w + r))².
7. **Rolling resistance sets the tram.** A cart on a grade i rolls out unaided only if its rolling-resistance coefficient C_rr < i. Push force F = m·g·(C_rr ± i).

## 3. Prerequisites
Vol09 Ch1 Parts 0, 4 and 8 (rules; A09 Ch1A for air testing before and during every shift); the Part 20 stripping-ratio test; A05 Ch1 / A04 for measuring tools (tape, plumb bob, level, scales); A01 Ch4 for first aid. **No crew goes underground without an air test, a second person at the portal, and a written exit plan.**

## 4. Materials
Straight green poles (Table 4); sawn boards for lagging (38–60 mm); wedges of hardwood or split pole; rock or sandbags for packing; wooden rails; clay for chinking; chalk or charcoal for marking dates on timber.

## 5. Tools and how to make them
- **Drawknife, axe, bow saw or two-person crosscut:** to bark and cut poles square at the ends. If a crosscut saw cannot be bought or salvaged, A09 Ch2 (steel and machine tools, not yet drafted) will cover saw making; until then use an axe and a salvaged blade.
- **1-in-10 lean gauge (make this first).** Nail two straight boards into a "V" with a long arm exactly 1,000 mm and a short arm exactly 100 mm at 90° to it, closed by a third strip. Hold the long arm against the leg and the leg is leaning inward 1 in 10 when a plumb line hangs along the short arm's outer end. Cost: about 20 minutes and three boards. Check against the plumb bob, not the eye.
- **Plumb bob and level.** A weight on a cord; a trough of water as a level if no spirit level survives.
- **Tapping pole,** 2.5 m, for sounding the roof (Original 4.3).
- **Pull-test rig for rolling resistance (Section 9).** A rope over a smooth peg or pulley, a bucket, and a known mass of stones or sand weighed on a scale. A spring scale is not needed.
- **Wedges and mallet:** split hardwood or green pine wedges, 25 cm long, taper 1 in 8; a wooden mallet is kinder to the cap than an iron hammer.
- **Diameter gauge:** a loop of cord of length π × d (for 15 cm, 47.1 cm) wrapped round the small end gives a quick go/no-go; or a pair of calipers cut from two sticks and a nail.

## 6. Substitutions
- **No tamarack:** lodgepole or black spruce poles, taking a bigger diameter (Table 3). White spruce is weakest of the four species tabulated and needs about 10 % more diameter than lodgepole.
- **No poles of the diameter needed:** shorten the span (a narrower opening), narrow the spacing, or double the cap (two poles side by side in a notch). Do not accept a slender pole "because it looks strong."
- **No boards for lagging:** split poles or slabs laid close, with thickness from Table 6, or overlapping brush with rock packed over it. Brush alone holds small pieces only.
- **No scales for the Crr test:** use a bucket of water, weighing by volume (1 litre ≈ 1 kg); a 20 L bucket is 20 kg.
- **No hardwood for wedges:** green pine wedges swell in damp ground but shrink in dry air; recheck tightness daily.
- **Steel or iron props from salvage:** do not use unless a person who can read a section table checks them. They are beyond this chapter.

## 7. Procedure

### 7A. Standard conditions
1. **Run the Part 20 strip-pit test first and record the answer.** Go underground only if open work is impossible.
2. **Estimate h_r from observation, not hope.** In rock that rings solid under the tapping pole, with no hollow ("drummy") patches or cracks, use h_r = 0.3 m; in jointed rock with some drumminess use 0.6 m; in cracked rock, coal under wet or frost-damaged cover, or beside old workings use 0.9 m; in rock that falls as you work or any "running" ground use 1.2 m *and treat that as a stop sign for a new opening*. These bands are **ASSUMED** and unverified; if in doubt step to the next band up.
3. **Fix the opening.** Height about 1.8 m, width at floor 1.8 m. Compute the geometry (Table 1).
4. **Choose spacing s and cap diameter from Table 3,** then check the seat and the lagging (Tables 5 and 6).
5. **Cut and dress** two legs (opening height + 0.10 m) and one cap (top width + 0.40 m, **not** floor width + 0.40 m; Table 1). Bark the poles; mark the small end.
6. **Dig the hitch** 0.10 m into firm floor or coal at each leg, and test the floor: stamp, or drop a 5 kg stone from 1 m. A dull thud and a dent mean soft ground: stand the leg on a flat stone or a sill log, not directly on coal.
7. **Stand legs with the lean gauge,** leaning inward at the top. Lift the cap into the leg tops, **wedge** every joint and cut a flat seat on the cap underside where each leg bears (Table 5).
8. **Lag the roof,** boards laid across between sets, then pack loose rock behind the lagging to spread the load.
9. **Add collar braces** between sets and stand a **post (a prop) under any cap that shows a sag** greater than L/100 (14 mm over 1.44 m).
10. **Mark every set** with the date; **tap and inspect weekly** (Section 14).
11. **Never remove a set, leg or brace to move a cart.** Make the cart narrower or the set wider.

### 7B. Resource-constrained conditions
Open the opening narrower (1.5 m at floor gives a 1.14 m top span at 1.8 m height, which cuts bending moment by 37 % against 1.44 m, because M varies as L²: (1.14/1.44)² = 0.63). Use shorter sets at 0.75 m spacing (Table 3) so thinner poles (15 cm) carry h_r 0.6 m. Use the weaker "d = 15 cm" lodgepole only where Table 3 says OK; otherwise stop.

### 7C. Emergency conditions
Only for rescue access or to bring out a trapped person: install **temporary props** (any sound pole, wedged top and bottom under a plank head) at about 0.75 m spacing, working from the supported side only, one person under the roof at a time, with a watcher and a retreat path. This is a hold-up while rescue proceeds, **not** permission to work in the opening.

### 7D. Last-resort conditions
No sawn boards, no poles of the right diameter, no way out except through the heading: **do not extend the heading.** Back out. A short stub with no support is not "good enough for one more day"; the Hillcrest lesson in Original 5.3 is that the shift you skip the air test or support is the shift that kills.

## 8. Drawings
- **A09-F03** timber set front view with the 1-in-10 lean, top width 1.44 m, floor width 1.80 m and the hitch (development/illustrations/A09/).
- **A09-F04** maximum loosened height a cap can carry versus small-end diameter (lodgepole and tamarack, span 1.44 m, s = 1.0 m).
- Original Part 25.2 (set) and 25.3 (plan with 16 m pillars, 4 m rooms) are not repeated.

## 9. Measurements and formulas, with worked examples

### 9.1 Set geometry (leg lean 1 in 10)
**Formula:** top width = floor width − 2 × (opening height ÷ 10); cap length = top width + 0.40 m; leg length = opening height + 0.10 m.
**Worked example:** opening 1.8 m high, 1.8 m wide at floor: lean = 0.18 m each side, top width = 1.80 − 0.36 = **1.44 m**, cap = **1.84 m**, leg 1.90 m (sloped length 1.91 m).

**Table 1 — geometry (script §1)**
| Opening height m | Floor width m | Top width m | Cap length m | Leg length m |
|---|---|---|---|---|
| 1.5 | 1.6 / 1.8 / 2.0 | 1.30 / 1.50 / 1.70 | 1.70 / 1.90 / 2.10 | 1.60 |
| 1.8 | 1.6 / 1.8 / 2.0 | 1.24 / 1.44 / 1.64 | 1.64 / 1.84 / 2.04 | 1.90 |
| 2.0 | 1.6 / 1.8 / 2.0 | 1.20 / 1.40 / 1.60 | 1.60 / 1.80 / 2.00 | 2.10 |

### 9.2 Roof pressure and the cap
**Table 2 — assumed loosened height to pressure** (ρ = 2,400 kg/m³, ASSUMED): h_r 0.3 m = 7.1 kPa; 0.6 m = 14.1 kPa; 0.9 m = 21.2 kPa; 1.2 m = 28.3 kPa.

**Worked example (script §3):** cap small-end d = 0.15 m, span L = 1.44 m, spacing s = 1.0 m, h_r = 0.9 m. Line load w = 21.19 kPa × 1.0 m = 21.19 kN/m. M = wL²/8 = 21.19 × 1.44²/8 = **5.49 kN·m**. Z = π × 0.15³/32 = 3.31×10⁻⁴ m³. σ = 5.49×10³/3.31×10⁻⁴ = **16.6 MPa**. Allowable (green lodgepole MOR 38 MPa ÷ 4) = **9.5 MPa**. **16.6 > 9.5: a 15 cm cap fails this design.** End reaction R = 15.3 kN; deflection 6.5 mm (L/223).

**Table 3 — required cap small-end diameter, cm** (lodgepole, allowable 9.5 MPa, span 1.44 m; script §3)
| h_r (m) | s = 0.75 m | s = 1.0 m | s = 1.5 m | s = 2.0 m |
|---|---|---|---|---|
| 0.3 | 11.4 | 12.5 | 14.3 | 15.8 |
| 0.6 | 14.3 | 15.8 | 18.1 | 19.9 |
| 0.9 | 16.4 | 18.1 | 20.7 | 22.8 |
| 1.2 | 18.1 | 19.9 | 22.8 | 25.0 |
Read as: at h_r = 0.9 m and 1.0 m spacing, use a cap of **18.1 cm or more at the small end**. The Original's "15–20 cm poles" works at 1.0 m spacing only where h_r is about 0.5 m or less (Table 3b: 15 cm lodgepole carries h_r 0.52 m). A 15 cm pole at 1.5 m spacing is adequate only for h_r about 0.3 m.

**Table 3b — maximum h_r a cap can carry, by species and diameter** (span 1.44 m, s = 1.0 m, allowable = MOR/4; script §3)
| Species (green) | d = 12 cm | 15 cm | 18 cm | 20 cm |
|---|---|---|---|---|
| Lodgepole | 0.26 | 0.52 | 0.89 | 1.22 |
| Tamarack | 0.35 | 0.68 | 1.17 | 1.61 |
| Black spruce | 0.29 | 0.57 | 0.99 | 1.35 |
| White spruce | 0.24 | 0.46 | 0.80 | 1.09 |
**Species table used (Wood Handbook Table 5-3a, green clear wood):** lodgepole MOR 38 MPa, E 7,400 MPa, compression ∥ 18.0 MPa, ⊥ 1.7 MPa; tamarack 50 / 8,500 / 24.0 / 2.7; black spruce 42 / 9,500 / 19.6 / 1.7; white spruce 34 / 7,900 / 16.2 / 1.4.

### 9.3 Deflection
Table values at s = 1.0 m: 15 cm cap, h_r 0.9 m: 6.5 mm (L/223); 20 cm cap, h_r 0.9 m: 2.0 mm (L/705). A limit of L/100 (14 mm) is ASSUMED: past that the wedges lose grip and the set shifts. Bending strength, not stiffness, governs every case in the table.

### 9.4 Legs and the cap seat
**Leg buckling (Euler):** P_cr = π²·E·I/(K·L_leg)². For a 15 cm lodgepole leg, 1.9 m, K = 1 (no braces): I = 2.485×10⁻⁵ m⁴, **P_cr = 503 kN**. With collar braces, K = 0.7 (ASSUMED): 1,026 kN. Loads are 5–20 kN, so legs do not buckle; slenderness K·L/r = 51 (35 braced) is low.
**Leg crushing:** stress = R/A, A = π × 0.15²/4 = 177 cm². At h_r 0.9 m: 15.3 kN/177 cm² = 0.86 MPa against 18.0/4 = 4.5 MPa. Safe by 5×.
**Cap seat bearing (this is what governs):** the cap bears on the leg top across its own grain. Green lodgepole crushing across the grain: 1.7 MPa (proportional limit), divided by 2 = **0.85 MPa**.

**Table 5 — seat bearing (cap 18 cm, s = 1.0 m; script §5)**
| h_r (m) | Reaction R | Stress on a 177 cm² leg end | Seat area needed | Result |
|---|---|---|---|---|
| 0.3 | 5.1 kN | 0.29 MPa | — | OK |
| 0.6 | 10.2 kN | 0.58 MPa | 120 cm² | OK |
| 0.9 | 15.3 kN | 0.86 MPa | 179 cm² | **at the limit** |
| 1.2 | 20.3 kN | 1.15 MPa | 239 cm² | **fails: widen seat** |
**Remedy:** cut the cap with a flat seat and add a **bearing block or plank head** (a short flat pad cut from a split pole, across-grain bearing area ≥ 1.35 × the leg end at h_r 1.2 m). The wedge joint is not just a tightening trick; it also spreads the bearing load. This is the failure that crushes soft green wood slowly: the cap "sinks" into the leg top.

### 9.5 Lagging boards
**Formula** (simply supported board between sets, thickness t, spacing s; width cancels): t = √(3 q s² / (4 σ_allow)). **Worked example (script §6):** q = 21.2 kPa (h_r 0.9 m), s = 1.0 m, σ_allow = 9.5 MPa: t = √(3 × 21,190 × 1/(4 × 9.5×10⁶)) = **40.9 mm**.

**Table 6 — minimum lagging thickness, mm (script §6)**
| h_r (m) | s = 0.75 m | s = 1.0 m | s = 1.25 m | s = 1.5 m |
|---|---|---|---|---|
| 0.3 | 17.7 | 23.6 | 29.5 | 35.4 |
| 0.6 | 25.0 | 33.4 | 41.7 | 50.1 |
| 0.9 | 30.7 | 40.9 | 51.1 | 61.4 |
A nominal 2-inch board (about 38 mm actual) is below the table value at h_r 0.9 m and 1.0 m spacing. The Original's "every 2 m in firm ground" (script §6, s = 2.0 m) needs 47.2 mm lagging at h_r 0.3 m, 66.8 mm at 0.6 m and 81.8 mm at 0.9 m, because thickness scales with s. Wide spacing is only economical if the rock truly stands (h_r about 0.3 m) and the boards are thick.

### 9.6 Pillars (Original 4.2 rule: w = largest of 4 m, H/10, 8h; rooms ≤ 4.5 m and ≤ w)
**Formulas:** e = 1 − (w/(w + r))²; σ_p = γ·H·((w + r)/w)².
**Worked example (script §7):** 30 m cover, 3 m seam: w = max(4, 3, 24) = **24 m** (agrees with Original). r = 4.5 m: e = 1 − (24/28.5)² = 29.1 %; σ_p = 24.5 kN/m³ × 30 × (28.5/24)² = **1.04 MPa**. Required in-situ coal strength at SF 2 = 2.07 MPa. **No Alberta coal strength was read: UNVERIFIED.**

**Table 7 — pillar rule outputs (script §7)**
| Cover H (m) | Seam h (m) | Pillar w (m) | Room r (m) | Extraction e | Pillar stress (MPa) | Governing clause |
|---|---|---|---|---|---|---|
| 8 | 0.5 | 4.0 | 4.0 | **75 %** | 0.78 | 4 m minimum = 8h |
| 8 | 1.0 | 8.0 | 4.5 | 59 % | 0.48 | 8h |
| 20 | 1.5 | 12.0 | 4.5 | 47 % | 0.93 | 8h |
| 30 | 3.0 | 24.0 | 4.5 | 29 % | 1.04 | 8h |
| 30 | 1.5 | 12.0 | 4.5 | 47 % | 1.39 | 8h |
| 50 | 2.0 | 16.0 | 4.5 | 39 % | 2.01 | 8h |
| 100 | 1.0 | 10.0 | 4.5 | 52 % | 5.15 | H/10 |
**The Original's note that "roughly half or more of the coal stays in the ground" is true only when w ≥ 2.414 × r** (10.9 m for 4.5 m rooms). It is false for thin seams under shallow cover, where the 4 m minimum governs and 75 % is mined (row 1). Logged as **C-A09-5**. Shallow thin-seam pillars are exactly where roof, frost and root damage (the Original's own reason for a 6–8 m cover minimum) are worst, so cap extraction at 50 % by sizing w ≥ 2.414 r irrespective of the 4 m rule.

### 9.7 Cap length: the 40 cm rule
Original 4.3 says "cap about 40 cm longer than the width of the opening." With legs leaning inward 1 in 10, that is ambiguous: cap length measured from floor width gives 2.20 m, from top width 1.84 m. This chapter uses **top width + 0.40 m**. Logged as **C-A09-6** (clarification).

### 9.8 Haulage: grade and push force
**Formulas:** with grade i (1 in 100 = 0.010), cart mass m, rolling-resistance coefficient C_rr: loaded cart going out downhill: F = m·g·(C_rr − i) (positive = push, negative = brake); empty cart going in uphill: F = m·g·(C_rr + i).
**Worked example (script §8):** loaded cart 500 kg (100 kg cart + 400 kg coal, ASSUMED), empty 100 kg. At C_rr = 0.02: outward push 500 × 9.81 × 0.01 = **49 N**; empty inward push 100 × 9.81 × 0.03 = **29 N**.

**Table 8 — force against rolling resistance (grade 1:100)**
| C_rr | Loaded, out | Empty, in |
|---|---|---|
| 0.005 | rolls, brake 25 N | push 15 N |
| 0.010 | just coasts | push 20 N |
| 0.020 | push 49 N | push 29 N |
| 0.040 | push 147 N | push 49 N |
The Original says a 1:100 grade lets "a loaded cart roll out with control." That holds **only if C_rr < 0.010**. Iron-on-iron rails are usually far lower than wood-on-wood, but wood-on-wood values (C_rr 0.01–0.04 here) were **not sourced**; if the true value is above 0.010 the loaded cart must be pushed, and if it is below, the brake (sprag) must work. Logged as **C-A09-7**. **Measure it:** C_rr = F/(m·g) from a steady pull on level rail (500 kg, 98 N pull → 0.020; script §8).

### 9.9 Timber for 100 m of drift (script §10; legs 15 cm × 1.9 m, caps 18 cm × 1.84 m; roof lagging only)
| Spacing | Sets | Pole volume | Green mass (800 kg/m³ ASSUMED) | Roof lagging at 50 mm |
|---|---|---|---|---|
| 1.0 m | 101 | 11.5 m³ | 9.2 t | 184 m² = 9.2 m³ |
| 1.5 m | 67 | 7.6 m³ | 6.1 t | 9.2 m³ (50 mm too thin at h_r 0.9) |
| 2.0 m | 51 | 5.8 m³ | 4.7 t | 9.2 m³ (needs ~82 mm at h_r 0.9) |
Individual pieces: 15 cm × 1.9 m leg ≈ 27 kg; 18 cm × 1.84 m cap ≈ 37 kg; 20 cm cap ≈ 46 kg. Two or three people lift a cap into place; plan lifting before cutting.

## 10. Inspection and tests
- **Before every shift:** air test (A09 Ch1A); roof sounded with the tapping pole; each set looked at for a sag, a crack running along a cap, a cap seat that has sunk, or a loose wedge; ground water in the heading checked.
- **Pole grading:** reject poles with a knot larger than one-third of the diameter in the middle third of a cap's span; reject spiral grain steeper than 1 in 15; reject any with rot (soft, crumbly or dull on tapping).
- **Sag measurement:** stretch a string between the tops of two legs; measure the cap's drop at mid-span; greater than 14 mm (L/100): prop and re-assess.
- **Floor bearing:** stamp test as in 7A step 6.
- **Record:** each set's date, cap diameter, species, and observed sag at each inspection in a log kept at the portal.

## 11. Failure modes
| Failure | Cause | Early sign | Remedy |
|---|---|---|---|
| Cap snaps or sags | Diameter too small for h_r or spacing | Creak, sag over 14 mm | Add a prop; fit a larger cap; narrow spacing |
| Cap seat crushes | Across-grain bearing too small | Cap sinks into leg top, wedges drop out | Wider seat, bearing block |
| Leg kicks out | No lean, no hitch, soft floor | Foot slides, leg leans wrong way | Hitch into firm floor; sill log; collar braces |
| Lagging breaks | Thin boards at wide spacing | Boards bowed, fines running | Thicker boards or closer sets |
| Pillar spall or sag | Pillars too narrow for depth or thin seam | Slabs coming off the pillar sides, crackling | Stop mining beside it; add barrier; leave more coal |
| Whole set fails in a row | One removed leg or brace | — | Never remove a member; domino collapse |
| Cart runaway | Grade steeper than C_rr | — | Sprag, measure C_rr, nobody rides |

## 12. Troubleshooting
- **Cap tight when set, loose after a week:** green timber has shrunk. Retap wedges daily for the first week.
- **Dripping and quiet after noise:** treat as a failure warning (Original 4.3): get out.
- **Poles all too thin:** do not "make do." Narrow the opening or space closer; if still short, stop.
- **Water pools in the heading:** drain it; saturated coal pillars and wet floors lose bearing strength (not quantified here; UNVERIFIED).

## 13. Maintenance
Weekly tap-and-sag check; replace rot at once; reset wedges; clear fallen fines from behind lagging only from a supported spot; log everything. Re-assess h_r whenever the weather turns (frost in the cover, a thaw, heavy rain) as these change the ground.

## 14. Resource use
About 9 t of green poles and 9 m³ of lagging per 100 m of fully supported drift at 1.0 m spacing (Section 9.9). In a 6-person crew that does little else, that is substantial timber-felling work; open-pit or strip methods use none of it.

## 15. Environmental limits
Frost: ice in cover cracks and thaws into falls; frozen floors hold a leg until the thaw. Roots and glacial channels in shallow cover; none of this is in the model. Strengths are for green wood at room temperature; the effect of freezing on wet poles is UNVERIFIED here.

## 16. Risks
Roof fall (largest killer); crushing; gas and low oxygen (see A09 Ch1A); fire from open flame; flooding; handling injuries from lifting poles. Collapse: do not rush in (Original 4.6). **Needs specialist review before any crew uses these numbers:** the h_r bands, both safety factors, the pillar rule, the coal strength and the C_rr values. The author is not a mining engineer.

## 17. Cross-references
Vol09 Ch1 Parts 0, 4, 5.3, 8, 20, 25.2, 25.3; A09 Ch1A (ventilation and air testing); A09 Ch1B (salt) shares no content; A05 Ch1 (measuring); A01 Ch3 (wood fuel); A01 Ch4 (first aid, crush injury); Vol01 Ch4 (crush syndrome). A09 Ch2 (steel and machine tools) will supply saws, wedges and rails in iron; not yet drafted.

## 18. Sources and verification status
| Item | Source | Status |
|---|---|---|
| Green clear-wood MOR, MOE, compression ∥ and ⊥, shear for lodgepole, tamarack, black and white spruce | USDA Forest Products Laboratory Wood Handbook, Table 5-3a (metric), via a CED Engineering copy of the mechanical-properties chapter, fetched 2026-12-03; the FPL site returned a cached error | Read; secondary copy; not cross-checked against the 2021 edition |
| Euler formula, beam bending, deflection, bearing | Standard statics; textbook | Not fetched; checked by script |
| Roof-load model, h_r bands, SF 4 and 2, ρ = 2,400 kg/m³, γ = 24.5 kN/m³ | Author's assumption | ASSUMED; no mining code or Terzaghi/Protodyakonov values read this run |
| Pillar rule | Vol09 Original 4.2 | Tested for arithmetic only; strength basis unverified |
| C_rr range, cart mass, green density 800 kg/m³ | Author's assumption | ASSUMED; measure |
Verified by script: all tables and worked examples above; hand-checked: 9.1, 9.2, 9.6, 9.8. Not independently re-run by a second person. **Verification level: Draft; Calculation-checked by one script; not specialist-reviewed; no physical test.**

## 19. Illustrations
A09-F03 (set elevation) and A09-F04 (cap capacity); generated by review/calc/a09_timber_make_figures.py; both monochrome SVG, rendered and viewed once; not print-proofed.

## 20. Open items
Alberta coal and roof-rock strengths; a sourced rock-load method (Terzaghi, Protodyakonov or coal-mine roadway practice) to replace the h_r assumption; Alberta OHS mining-code requirements for support; a lap or butt joint design for the cap; wood-on-wood C_rr measurements; frost effect on green timber; windlass, rope and shaft lining (Original 4.5) not yet drafted; side lagging; second-person re-run; specialist review.
