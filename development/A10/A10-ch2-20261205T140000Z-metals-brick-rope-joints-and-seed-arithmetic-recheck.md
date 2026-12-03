# A10 Chapter 2 supplement C — Metals, brick and mortar, rope and joints, seed rates and planting arithmetic: re-checked

Status: DRAFT, calculation-checked in code; seed-rate method Source-supported (Alberta Agriculture Agdex 81, read 2026-12-05 via search summary); rope-efficiency and brick-shrinkage figures Source-supported only at secondary level (see §13). **Not specialist-reviewed. Not physically tested. No print proof.** Supplements Vol10 Ch2 §6.1, §6.2, §7 and §9 (including §9.1). Original text is untouched. Proposed corrections: C-A10-18 and C-A10-19 in registers/CORRECTION-REGISTER.md. Script: review/calc/a10_ch2_metals_rope_seed_recheck.py (output saved in the matching .out.txt). Plate: development/illustrations/A10/A10-P06-seed-rate-vol10-vs-alberta-20261205T140000Z.svg. Continues supplements A (conversions, firewood, plank rule) and B (quantities, nutrition, safe temperatures).

## 1. Purpose
Let a reader with paper and a pencil (a) turn a metal's density and shrinkage into the mass of metal to melt and the size of the pattern, (b) size bricks, mortar and lime for a wall, (c) choose a rope and a knot for a given load with the knot loss counted once and not twice, (d) lay out a mortise-and-tenon joint from the timber size, and (e) convert a seed rate to kilograms for a field, correct it for poor germination, and check that a year's seed, yield and area figures agree with each other.

## 2. Principles
1. Mass = volume × density. Every casting, post or beam weight follows from this and a measured volume.
2. A linear shrinkage allowance applies to every dimension. A pattern is larger than the part by that percentage.
3. A rope system is as strong as its weakest part, and the weakest part is usually the knot. Apply the knot efficiency once, then the safety factor.
4. Seed rate is set by the plants you want, not by a handful. Plants wanted per square metre × seed weight ÷ survival = seed weight to sow.
5. A planning table is checked by running its numbers into one another: seed in, yield out, area per person.

## 3. Prerequisites
Arithmetic and percentages (A07). Vol10 Ch2 §5–§7 and §9 open beside this text. A scale or steelyard (A04) is needed for the germination count in §10 only as a pencil-and-eye count of 100 seeds; no scale is required there.

## 4. Materials and tools (and how to make them)
- Pencil, paper, tape or rule marked in millimetres (a measuring stick from straight dry wood, divided against a known rule; A07).
- For §10: 100 seeds of each lot, a plate or tray, a damp cloth, a warm place (room temperature).
- For §7 rope work: the rope, a spring balance or a bathroom scale and a lever (for the tests in §8.4). Making a spring balance is covered in A04; a substitute is a known mass (sacks of grain weighed in 20 L pails) hung from the rope.
- No manufactured part is required. Substitution for the thermometer-free brick test: the test tile in §6.2.

## 5. Conditions
- **Standard:** scale, rule, uniform seed lots and rope of known strength. Use the tables as printed.
- **Resource-constrained:** no scale or rated rope. Use the test tile (§6.2), the germination count (§10) and the load test (§8.4) to get your own numbers, and keep the larger of any two margins.
- **Emergency:** a load must be moved now and nothing is known about the rope. Treat the rope as half strength, use eye splices or doubled rope, keep people out of the line of pull, and raise the load only a hand-width first.
- **Last resort:** seed is short. Sow at the lowest rate in §10 on the best-prepared ground, accept a thin stand, and sow the spacing in §11 so that the seed is spent on a smaller, better-tended area rather than spread over a large poor one.

## 6. Metals, brick and mortar (Vol10 Ch2 §6.1)

### 6.1 Patterns, mass and melt
Pattern size = finished size × (1 + s ÷ 100). Vol10 states 1.3 % (aluminium), 1.5 % (brass, bronze), ~1 % (grey iron), ~2 % (cast steel). Re-run: a 200 mm part needs a pattern of 202.60 mm (aluminium), 203.00 (brass), 202.00 (grey iron), 204.00 (cast steel). **Agrees** with the Vol10 statement "200 mm grey-iron part → 202 mm".

Mass of a casting M = V × ρ. Worked example: a cylinder 60 mm across and 100 mm long has V = π × 0.03² × 0.100 = 282.7 cm³. With Vol10 densities: aluminium 0.763 kg, grey iron 2.036 kg, steel 2.220 kg, brass 2.403 kg, bronze 2.488 kg, copper 2.533 kg, tin 2.064 kg, lead 3.206 kg. To melt, add the metal in the sprue, runner and riser. **The 30 % used in the script (aluminium 0.992 kg, brass 3.124 kg, grey iron 2.646 kg) is an assumption, not a sourced figure; weigh the scrap you actually return to the crucible and replace it.**

Thermal expansion ΔL = α × L × ΔT. Worked example, 10 m of iron rail warming by 50 K: 12 × 10⁻⁶ × 10 × 50 = 6.0 mm. Copper 8.5 mm, brass 9.5 mm, glass 4.25 mm. Leave a gap of at least this much on a long iron run.

Heat to warm 1 kg from 20 °C to 100 °C, Q = m × c × ΔT: water 335 kJ, wood 136 kJ, stone 68 kJ, iron 36 kJ, copper 31 kJ. Water holds about nine times the heat of iron per kilogram, which is why a water barrel next to a stove smooths the temperature.

Wall loss through 1 m² of 0.3 m wall, ΔT 20 K, W = k × A × ΔT ÷ d: straw bale 4 W, dry wood 9 W, brick 53 W, stone 167 W. Straw is 13 times better than brick at the same thickness, and the Vol10 conductivities are self-consistent.

### 6.2 Brick size and shrinkage — an inconsistency
Vol10 gives a mould inside size of about 24.5 × 12 × 8 cm and a finished size of about 22 × 11 × 7 cm. Formula: total linear shrinkage = (1 − finished ÷ mould) × 100. Result: length 10.2 %, width 8.3 %, height 12.5 %. These differ from each other by 4 points and exceed the Brick Industry Association figures of 2–4 % drying plus 2.5–4 % firing (the sum, 4.5–8 %, is this text's arithmetic; the source states no total). Hand-made brick from local clay may well shrink more than machine-made brick, but the figures are not one number. **Do not take the mould size on trust.** Make a test tile: press clay 100 mm long in a box, scribe a 100 mm line, dry it, fire it, measure the line. Shrinkage s = (100 − L ÷ 1 mm) %, and mould length = finished ÷ (1 − s ÷ 100). Example at s = 8 %: finished 220 mm needs a mould 239 mm long. Proposed note C-A10-19.

### 6.3 Bricks and mortar for a wall
Bricks per m³ of wall with 10 mm joints and a 22 × 11 × 7 cm brick: 1 ÷ (0.23 × 0.12 × 0.08) = **453 bricks**. Brick volume 453 × 0.22 × 0.11 × 0.07 = 0.767 m³, so mortar is 1 − 0.767 = **0.233 m³ per m³ of wall**.
Lime putty and sand (Vol10 gives putty : sand = 1 : 2–3 by volume). Working assumption stated plainly: the putty fills the air spaces in the sand, so the mortar volume equals the sand volume. This is the usual rule of thumb, **unverified here**; confirm by mixing a measured batch. Then per m³ of wall: at 1 : 2, sand 0.233 m³ and putty 0.116 m³; at 1 : 3, sand 0.233 m³ and putty 0.078 m³. Add 25 % for waste and droppings: sand 0.291 m³, putty 0.145 m³ (1 : 2) or 0.097 m³ (1 : 3).
Worked example: a chimney base 1 m × 1 m × 0.5 m = 0.5 m³ of wall: 227 bricks; mortar 0.117 m³; with waste, putty 0.073 m³ (73 L) at 1 : 2 and sand 0.146 m³ (146 L).
Hazard: slaking quicklime throws hot caustic spatter. Add lime to water slowly, outdoors, with eye protection; never pour water onto a heap of quicklime (as Vol10 says). Mortar work only above about 5 °C nights (Vol10).

### 6.4 Wood weights (Vol10 §6.2)
Weight of a post = density × volume. A 100 × 100 mm post 1 m long is 6.5 kg (ash), 6.0 (birch), 5.5 (tamarack), 4.0 (spruce), 4.3 (aspen) at the Vol10 densities. Vol10 already notes that supplement A found stove-wood weights 10–25 % lower, so weigh your own wood.

## 7. Rope and knots (Vol10 Ch2 §6.3 and §7.1)

### 7.1 What the sources say
Two published sources give knot strength as a fraction of the straight rope's strength. The University of Strathclyde study of eye terminations in sailing rope (Strathprints 5697) reports bowline 0.62–0.66 and eye splices of 0.73 (two tucks) to 1.07–1.10 (three or more tucks) on three-strand rope, and calls values above 1.0 anomalous. The International Guild of Knot Tyers Solent chart gives bowline 60 %, clove hitch 60 %, sheet bend 50 % and eye splice 95 %, and says itself that it is a rough guide without test data. Neither source tests the round turn and two half hitches. Both are about modern rope; **no data for hemp, bark or rawhide rope was found.** Vol10's statements (a knot loses 20–50 %, a splice 10–15 %) lie inside these values: the worst knot loss in the charts is 50 % and the splice loss 5 %, so Vol10 is the more cautious on splices and equal on sheet bends. **Agrees, with a gap for natural fibres.**

### 7.2 Choosing a rope: count the knot once
Required rope breaking strength B = load × SF ÷ e, where SF is the safety factor and e the knot efficiency (0.5–1.0).
Worked example, hanging a 100 kg mass (about 100 kgf) in a bowline (e = 0.60):
- tying, SF 5: B ≥ 100 × 5 ÷ 0.60 = **833 kgf**;
- lifting, SF 10: B ≥ 1,667 kgf.
Same load on a sheet bend (e = 0.50): 1,000 kgf and 2,000 kgf. On an eye splice (e = 0.95): 526 and 1,053 kgf.
Reading Vol10's two rules together: "working load about one fifth of breaking for tying, one tenth for lifting" and "a knot loses 20–50 %". If the one-fifth rule is read as already including the knot, the rope fibre itself is stressed to 1/5 ÷ 0.6 of its strength in the knot, i.e. a margin of 3.0 on the strand, and 2.5 on a sheet bend. If it is read as applying to the straight rope and the knot loss is applied on top, the margins are 5 on the strand and 3 at the knot. **State which one you mean on the page.** This text recommends the second reading for any load that can hurt someone: apply e first, then SF, as in the formula.

### 7.3 Round turn and two half hitches
A rope round a post holds a load T_load with a pull T_hold at the free end: T_hold = T_load ÷ e^(μθ) (the capstan equation), where μ is the rope-to-post friction coefficient and θ the angle of wrap in radians. One round turn is θ = 2π. Table 7.3 (the values of μ are not sourced for natural rope; the coefficient table of the capstan equation covers μ = 0.1–0.7 without naming materials).

| μ | Holding ratio, one round turn | Two full turns |
|---|---|---|
| 0.1 | 1.9 | 3.5 |
| 0.2 | 3.5 | 12.3 |
| 0.3 | 6.6 | 43.4 |
| 0.5 | 23.1 | 535 |

Meaning: with μ = 0.3 a person holding 20 kgf at the free end can hold 132 kgf on one round turn. Practical consequence: on a smooth wet post or iron bar μ may be 0.1 or less; the half hitches then carry the load, not the turn, so always put the two half hitches on.
The Samson technical bulletin on friction covers only modern synthetic rope on steel (about 0.04–0.16), which supports using the low rows for wet or smooth surfaces.

### 7.4 Trucker's hitch and test of a rope
Ideal mechanical advantage is 3 : 1 (Vol10). Friction in the turn reduces this; this text assumes about 2 : 1 in practice and **marks that as unverified**; a spring balance on the free end and a known mass on the load measures it in five minutes.
Rope test, no equipment: tie the rope with the knot you intend, hang a known mass (sacks of grain, 20 kg each), raise it a hand-width, wait a minute, lower it. The rope and knot should show no slip or cut fibres. This proves only the tested load, not the margin. **Never test by standing under the load.**

## 8. Joints (Vol10 Ch2 §7.2)
Tenon thickness ≈ ⅓ of timber thickness t, so each cheek is also ⅓ t. Re-run: 50 mm timber: tenon 16.7 mm, cheeks 16.7 mm; 75 mm: 25.0; 100 mm: 33.3; 150 mm: 50.0. Mortise depth: through = timber width w; blind = ⅔ w: w = 100 mm gives 100 mm and 66.7 mm. Draw-bore offset 2–3 mm; if the tenon splits, 2 mm. A tenon 1 mm too wide splits the mortise (Vol10 rule). **Agrees with Vol10 and with the one-third rule, which is a woodworking convention and has not been tested here.**

## 9. Seed rates (Vol10 Ch2 §9.1)

### 9.1 Method
The Alberta Agriculture seeding-rate formula (Agdex 81) is, in metric units:

  seed rate (kg/ha) = plants per m² × thousand-kernel weight (g) ÷ survival (decimal) ÷ 100.

Survival is the fraction of seeds that become established plants (cereals 80–90 %, Alberta). Example: barley, 210 plants/m², TKW 45 g, survival 0.85: 210 × 45 ÷ 0.85 ÷ 100 = 111 kg/ha = 11.1 g/m². Alberta target stands and thousand-kernel weights (read 2026-12-05): hard red wheat 250 plants/m², 31–38 g; barley 210, 40–50 g (two-row); oats 250, 30–45 g; fall rye 250, 30–35 g; field peas 75, 125–300 g; flax 300–400, 5–6.5 g. Survival for peas and flax was not stated in the source and 0.85 is assumed here.

### 9.2 Results against Vol10 (Plate A10-P06)

| Crop | Vol10, g/m² (hand-broadcast) | Alberta formula, g/m² (drilled) | Vol10 as kg/ha | Alberta kg/ha |
|---|---|---|---|---|
| Wheat | 15–20 | 9.1–11.2 | 150–200 | 91–112 |
| Barley | 15–25 | 9.9–12.4 | 150–250 | 99–124 |
| Oats | 12–20 | 8.8–13.2 | 120–200 | 88–132 |
| Fall rye | 12–18 | 8.8–10.3 | 120–180 | 88–103 |
| Field peas | 25–35 | 11.0–26.5 | 250–350 | 110–265 |
| Flax | 4–6 | 2.1–2.7 | 40–60 | 21–27 |

The two sets differ because hand-broadcast seed has losses (uneven cover, birds, seed left on the surface) and drilled seed does not. The Alberta fall-rye page quotes 55–60 lb/ac (62–67 kg/ha), below both. **Vol10's own village seed figure, ~110 kg/ha of grain, agrees with the drilled values (88–132 kg/ha) but not with the table of the same section (120–250 kg/ha).** A reader who broadcasts by hand should plan the higher table figure and say so in the seed budget. Manitoba's worked example (28 plants/ft² × 39 g, 15 % assumed mortality, about 99 % germination) gives 130 lb/ac = 146 kg/ha for wheat, between the two sets.

"Kg of seed this many m²" re-run (1,000 ÷ g/m²): wheat 50–67, barley 40–67, oats 50–83, rye 56–83, peas 29–40, flax 167–250 m². Vol10's printed ranges (50–65, 40–65, 50–80, 55–80, 30–40, 160–250) are rounded inward; **agree within rounding**, and rounding the upper end down errs on the safe side (more seed per m²).

## 10. Germination correction and test (Vol10 §9.1 "raise by one third below 80 %")
Correction factor = 1 ÷ germination (as a decimal). Results: 80 % → ×1.25; 75 % → ×1.33; 70 % → ×1.43; 60 % → ×1.67; 50 % → ×2.00. Vol10's "raise by one third" is exact at 75 % and too little below it: at 60 % germination one third gives a stand 80 % of target, at 50 % only 67 %. **Proposed note C-A10-18: use 1 ÷ germination.**
Test (no scale needed): place 100 seeds between damp cloth layers at room temperature, count sprouted seeds at 7 days (cereals) or 10 days (peas). Germination % = count. Test every lot older than one year, as Vol10 says.
Worked example: 100 seeds, 64 sprouted: germination 0.64, factor 1.56. Wheat at 15 g/m² becomes 23.4 g/m²; a 0.5 ha field needs 5,000 m² × 23.4 g = 117 kg, not 75 kg.

## 11. Spacing, plants per hectare and potato seed (Vol10 §9.1)
Plants per hectare = 10,000 ÷ (in-row spacing × row spacing in metres). Results: potatoes 30 × 75 cm 44,444; 40 × 90 cm 27,778; carrots 4 cm in 30 cm rows 833,333; onions 10 cm in 30 cm rows 333,333; cabbage 45 cm square 49,383; squash 1 m square 10,000.
Potato seed mass = plants/ha × seed piece mass. Utah State University gives 1.5 oz (43 g) and 2 oz (57 g) pieces and a table: at 36-inch rows and 10-inch in-row spacing, 1,630 lb/ac (1,827 kg/ha; re-run 1,831). Re-run for Vol10's garden spacing: 30 × 75 cm with 43 g pieces needs 1,911 kg/ha, 57 g pieces 2,533 kg/ha; field spacing 40 × 90 cm needs 1,194 kg/ha (43 g) or 1,583 kg/ha (57 g). **Vol10's village figure of 1,500 kg/ha of seed corresponds to about 34,900 plants/ha with 43 g pieces (0.287 m² per plant, e.g. 35 × 82 cm)**, within the garden and field spacings given. Agrees. Yield 15,000 kg/ha is 10 times the seed.

## 12. Do the village numbers agree? (Vol10 §9.1 yields)
- Cereal hand yield 0.10–0.20 kg/m² = 1,000–2,000 kg/ha; village grain 1,500 kg/ha lies inside it. Dry peas 0.08–0.15 kg/m² = 800–1,500 kg/ha; village 1,000 inside. Potatoes 1.5–3 kg/m² = 15,000–30,000 kg/ha; village 15,000 is the lowest value. All agree.
- Net grain after seed: 1,500 − 110 = 1,390 kg/ha. The wheat range 1,000–1,350 kg/ha minus 110 kg/ha is 890–1,240 kg/ha.
- Cropland per person (supplement B formula A = E × 365 × L ÷ (Y × d), E = 2,400, L = 1.375, d = 3,400) now **with seed taken out of the yield**: Y = 1,000 → 0.398 ha; Y = 1,350 → 0.286 ha; Y = 1,500 → 0.255 ha per person, all calories from wheat. Without taking seed out: 0.354, 0.262, 0.236 ha. Seed replacement therefore adds 8–12 % to the area. These sit well above Vol10 §2.4's 0.1–0.15 ha and match open item C-A10-12.
- Clover seed: a seed crop of 300–400 kg/ha sown at 10–12 kg/ha covers 25–40 ha; Vol10's "~30 ha" is inside it. Red clover at 8–10 kg/ha covers 30–50 ha. **Agrees.**
- Rain: 25 mm of water is 25 L/m², 250 m³ per ha, 2,500 L for a 100 m² garden. Vol10's "2.5 cm = 25 L/m²" **agrees**.

## 13. Sources and verification status
- Alberta Agriculture, Agri-Facts Agdex 81 (seeding rate formula, target plants, thousand-kernel weights, survival 80–90 %), https://www1.agriculture.alberta.ca/$department/deptdocs.nsf/all/agdex81/$file/100_22-1.pdf; Alberta fall rye page Agdex 4455; Manitoba Agriculture seeding pages. Read through a search summary 2026-12-05, not the full documents.
- Utah State University Extension potato planting-spacing guide (seed piece mass, pounds per acre).
- Strathclyde University eye-termination study (Strathprints 5697); IGKT Solent knot chart (rough guide, no test data stated); Samson technical bulletin on rope friction (synthetic rope only).
- Brick Industry Association, Manufacturing of Brick (drying 2–4 %, firing 2.5–4 %).
- Not opened: densities, melting points and specific heats of Vol10 §6.1 (taken as printed; script re-runs the arithmetic only), the lime mortar proportions, ASTM C326, any natural-fibre rope data, the capstan friction coefficients for hemp or manila, Saskatchewan seeding guidance.
- Label: Draft; arithmetic Calculation-checked by the author's script, not independently re-run. Banner for the whole supplement: **Not specialist-reviewed.** Anything above lifting people, working under suspended loads or building a load-bearing chimney needs a reviewer who has seen the actual rope or masonry.

## 14. Failure modes and troubleshooting
| Symptom | Likely cause | Remedy |
|---|---|---|
| Brick cracks in kiln | Heated too fast through ~573 °C; or too much shrinkage; or wet | Slow the fire; make the §6.2 tile; dry 2–3 weeks |
| Fired brick smaller than the wall plan | Mould sized from a different shrinkage | Re-compute mould length (§6.2) |
| Lime mortar dusts or crumbles | Frost or fast drying within a few days | Lay only when nights stay above 5 °C; keep damp for several days |
| Rope parts at the knot | Knot loss not counted; old or wet rope | Use the §7.2 formula; splice instead; retire old rope |
| Load creeps on a post | Smooth post, low μ | Add turns and half hitches; roughen the post |
| Thin patchy crop | Germination below 80 % and factor ⅓ used | §10 factor 1 ÷ germination |
| Seed runs short | Broadcast rate used with drilled budget (or the reverse) | Budget the higher rate unless you drill |
| Tenon splits mortise | Tenon 1 mm too wide; wrong cheek size | Cut to the ⅓ rule; reduce draw-bore offset to 2 mm |

## 15. Maintenance, resource use, risks
- Keep one test tile, one germination record and one rope-test record per season in a notebook. Rope: dry before storing; retire sun-rotted or wet-dried rope for lifting.
- Seed use: about 100–250 kg/ha depending on method; keep seed for the next year before any grain is eaten (see Ch1 supplement).
- Risks: suspended loads (stand clear of the line of pull); caustic lime; hot metal and wet moulds (aluminium); zinc fumes from brass (work outdoors, upwind); lead metal. Specialist review is required for any lifting of people, chimney or load-bearing masonry, and for pouring into a damp mould.

## 16. Environmental limits
Mortar: nights above about 5 °C. Seed germination: soil temperature as in Vol10 §9 (cereals ≥ 5 °C at seed depth). Rope strength falls when wet and in frost for some fibres; the figures in §7 are for dry rope and unspecified fibre.

## 17. Cross-references
Vol10 Ch2 §5.2–5.3, §6.3 (supplement A); Vol10 Ch2 §2–4 (supplement B); Vol10 Ch1 Part 32.1 and C-A10-12 (Ch1 supplement); A04 (metalwork, steelyard); A07 (arithmetic); A09 (coal, brick kilns); A02 and A06 (farm, building); Vol10 Ch4 §25 (storage moisture, supplement Ch4A).

## 18. Illustrations
Plate A10-P06, Seed rate, Vol10 table versus Alberta formula (monochrome, dimensions in g/m²). Existing plates P01–P05 in development/illustrations/A10/.

## 19. Open items
C-A10-18 (germination factor), C-A10-19 (brick shrinkage); natural-fibre rope strength and friction; lime putty yield; verification of the §6.1 property table against a primary source; hand-broadcast loss factor; independent re-run of the script.
