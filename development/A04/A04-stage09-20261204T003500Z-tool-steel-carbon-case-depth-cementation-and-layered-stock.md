# A04 — Tool steel from scrap and iron: carbon identification, case depth, cementation, layered stock and edge strips

Additive draft, UTC 2026-12-04. Proposed placement: quantitative companion to original Vol04 Ch2 Part 4 (4.1 spark test, 4.2 heat treatments, 4.5 case hardening, 4.6 making steel from iron) and Part 3 (forge welding, steeling a plough point or axe bit). Originals untouched. Verification level: **Draft; source-supported at excerpt level (carbon diffusion constants in austenite, Andrews critical-temperature formulas); calculation-checked arithmetic** (review/calc/a04_tool_steel_checks.py, 47 checks, output in a04_tool_steel_checks.out.txt; figures by review/calc/a04_tool_steel_make_figures.py). **Not specialist-reviewed.** No steel has been carburized, welded, sectioned or quenched by the author; no case depth has been measured. No print proof exists. Scope: turning scrap and soft iron into usable edge tools and steeled working parts with a charcoal forge. Crucible steel, bulk cementation and cast iron are Vol09 Ch2 and are not covered here.

Cross-references: Vol04 Ch2 Part 0 (safety), Part 1 (fuel), Part 2 (forge and tools), Part 3 (forge welding, steeling), Part 4 (steel), Part 6 (bloomery; a bloom is an uneven mix of iron and steel); development/A04/A04-stage02 (heat-treatment fuel, quench bath, tempering colours; C-A04-HT-1/2 are open); A04-stage03 (bloomery mass balance); A04-stage04 (charcoal and wood fuel); A04-stage05 (clay, fired-clay boxes, fixed-point temperature witnesses); development/A01 stove, chimney and carbon-monoxide chapter (CO symptoms and ventilation); development/A03 (burns, eye injuries); D10 Ch1 (weighing and measuring); Figures A04-F15, A04-F16, A04-F17 (development/illustrations/A04/).

> **Verification label: Draft, calculation-checked. Not specialist-reviewed. Not physically tested.** Every temperature, time and depth in this chapter comes from a diffusion model with textbook constants and a few assumed inputs. The model gives the scale and the trend. Your fire, your charcoal and your steel will differ, and Section 11 shows how to measure your own case depth and correct the model with it.

## 1. Purpose
The original chapter tells a smith which scrap to pick up, how to harden and temper it, and how to carburize soft iron in a sealed box ("about 900 °C, 2 to 6 hours, a millimetre or less") or make steel from iron ("8 to 24 hours for pieces up to 6 mm, then fold and weld"). Those are the right recipes in outline. A crew standing at the forge needs to know five more things before it commits a day of charcoal:

1. How deep a hard skin will a given time and temperature really give, and is that enough for the tool in hand?
2. How long must a thin bar sit in the pack before its centre is steel, and what thickness is worth attempting?
3. When stock of different carbon is folded and welded, how many folds, at what layer thickness, before the carbon evens out?
4. How thin can a strip of tool steel be forge-welded onto an iron body before the welding heats bleed its carbon away?
5. How to sort scrap into carbon classes with tools anyone can make, and how to check a heat and a case against your own pieces.

This chapter gives formulas, worked examples, tables, tests and a log sheet for each. It adds numbers to the original; it does not change what the original tells you to do except where Section 14 lists additive correction notes.

## 2. Principles
1. **Steel is iron that holds enough carbon to harden: roughly 0.3 to about 1.2 percent.** Below about 0.25 percent it will not harden usefully. Above about 2 percent it is cast iron, which shatters under the hammer (textbook; the original says never to forge it). The tool smith's job is to put the right carbon in the right place.
2. **Carbon moves through hot iron by diffusion, and diffusion is slow.** In austenite (iron above about 730 to 850 °C, non-magnetic) carbon creeps a distance of roughly the square root of D times t. At 900 °C that is 0.15 mm in an hour and 0.7 mm in a day (table 7.1). This one fact limits every recipe in this chapter.
3. **Time buys depth only as the square root.** Four times as long gives only twice the depth (Figure A04-F15). Temperature buys depth faster: every 54 K at about 900 °C doubles the speed of the carbon, which does the work of doubling the time; 108 K does the work of four times the time (twice the depth).
4. **Supply is never the limit; diffusion is.** A 200 x 30 x 6 mm bar in a pack for 4 hours at 900 °C absorbs about 0.4 g of carbon (section 7.2). The box need not be crammed with energizer; it needs to be sealed, hot and held.
5. **Case, core and tempering are separate.** Carburizing makes a high-carbon skin on a soft core. Quenching hardens the skin. Tempering (stage02) relieves it. A case a third of a millimetre deep is hard to chip but wears through after repeated sharpening.
6. **Carbon also leaves.** The same diffusion that put carbon into a bar takes it out of a high-carbon strip welded to iron (section 7.5) and out of the outer skin of any bar held long in an oxidizing fire (section 7.6). A steel part is only as good as the carbon it still has when it is quenched.
7. **A magnet is a thermometer for one temperature only.** Iron loses its magnetism at about 770 °C (textbook value; not re-verified in this run). Steel with less than about 0.48 percent carbon is not fully hardenable until it is hotter than that (section 7.7).

## 3. Prerequisites
Read Vol04 Ch2 Part 0 (safety) and Section 15 below. Have a working charcoal forge, an anvil or anvil substitute, tongs, a hammer, a quench container with a lid (A04-stage02 sections 7.4-7.5), and a fire you have already learned to hold at a steady colour. Be able to forge-weld two pieces of iron (original Part 3; practise on mild stock before spending tool steel). Be able to weigh and to measure to 0.5 mm (D10 Ch1). Have clay-and-sand mortar and a fired clay, or a length of iron pipe, for a box (A04-stage05). Know the colour of the fire by eye in shade and have a fixed-point witness (A04-stage05) if possible; the case-depth model below is only as good as your knowledge of the real piece temperature (section 11.4 shows how to infer it).

## 4. Materials (standard condition)
**Stock to sort.** Salvaged steel from the original table in 4.1: springs, files, saw and scythe blades (medium to high carbon); axles and rail (medium carbon); rebar, bolts, plate (mostly mild); wrought or bloomery iron (low carbon). Cast iron is recognized (short dull-red sparks, original 4.1) and set aside. Galvanized or plated pieces are not heated near the forge (original Part 0; zinc fume, cadmium).

**Carbon source.** Fine hardwood charcoal, sieved to about 3 to 6 mm (dust below about 1 mm packs tight and passes less gas; unverified). The original names charred bone or charred leather as additions; they help because they make the pack richer in carbon-bearing gas. **Proportion unverified**: start with fine charcoal and about one part in five by volume of crushed charred bone (no source for this ratio; log your results). Charring leather and bone is smoky and foul; do it outdoors and downwind (Section 15).

**Box.** A length of iron pipe 5 to 8 cm across and 20 to 40 cm long with a cap or clay plug at each end, or a lidded iron box, or a ball or brick of clay-sand with the parts and pack sealed inside (A04-stage05 for clay body and drying). Walls thick enough not to burn through in a day (at least 4 mm of iron, or a clay wall of at least 4 cm).

**Clay lute.** Clay and sand about 1:1 by volume, wet to a stiff putty; seals the ends. Dry it slowly beside the fire before the box goes in (a wet lute spits).

**Fuel.** Charcoal for the forge. Section 7.8 gives how much a hold needs.

**Reference pieces for sorting.** At least one known-mild iron (a nail), one known high-carbon (a file with its teeth ground off), one medium (a leaf spring chip). Keep them in a labelled box.

**Quench.** Oil bath with lid (A04-stage02), water and brine for plain high-carbon where oil will not harden it (original 4.4, with its caution).

## 5. Tools and how to make them (no purchase, no "obtain a part")
| Tool | Made from | Notes |
|---|---|---|
| Spark-test stone | Hand-turned sandstone grindwheel (Vol04 Ch1) or a flat natural stone; a salvaged grinder if power exists | Compare unknown pieces to the reference pieces on the same stone, same pressure, same dim light (original 4.1). |
| Reference set | Three or more pieces of known stock, ground and numbered; log the source of each | The set replaces a chart. Add a piece every time you identify steel by a method more reliable than sparks (a broken, quenched sample; a known object). |
| Break-test vise or notch block | Heavy iron or hardwood block with a groove; a cold chisel and hammer | For the quench-and-break test (Section 11.2). Eye protection mandatory; shards fly. |
| Carburizing box | Pipe, lidded iron box or clay lute ball (Section 4) | Seal the joints, leave one small pin vent open so heated gas can leave without bursting the box (a fully sealed box can burst; unverified, precaution). |
| Witness and colour reference | Fixed-point witnesses from A04-stage05; a polished steel strip for colour | Used to check what 900 °C looks like to you. |
| Marking and timing | Sundial, candle or bucket-with-hole clock (Vol01) | Record the hold times; Section 11. |
| Case-test file | A file kept hard and sharp, used only for testing | For the file test (Section 11.1). Never use it for work. |
| Sampling pieces | Offcuts of the same iron as the work, 3 to 6 mm thick | One goes into every box as a sacrificial test piece (Section 11.4). |
| Eye and face protection, gloves, leather apron | Original Part 0 | Dark glass or dark salvaged lens for looking into a bright fire; welding goggle if any survive. |

## 6. Substitution rules
- **No box.** A hollow in a clay brick or a clay ball (two halves, luted) wrapped around the parts and pack serves as a box. A section of exhaust pipe, a steel can with a lid sealed with clay (galvanized, painted or plated cans are not used), or a tin box with tight lid also serve; thin metal burns through in hours and gives a shallow, patchy case.
- **No charcoal fines.** Crush larger charcoal on a stone; sieve with perforated sheet or hardware cloth. Wood ash is not a carbon source; it only keeps the pack from sintering and can be mixed in at no more than one part in five.
- **No bone.** Charred leather or burnt hoof and horn are the original's substitutes. Pure charcoal still carburizes, only more slowly (unverified how much; log it).
- **No spark stone.** The file test and the quench-and-break test (Section 11) identify steel without sparks.
- **No oil.** Water or brine on plain high-carbon steel, with the cracking risk and temper-at-once rule of original 4.3 and 4.4.
- **No bright cherry-orange eye.** Use the fixed-point witnesses of A04-stage05 or the measured-depth method of Section 11.4.
- **A carburizing step with no sealed box at all.** Do not attempt: the surface oxidizes and loses carbon (section 7.6). Use scrap steel instead (Section 8.4).

## 7. Calculations with worked examples
All numbers below come from the script. Symbols: D = diffusion coefficient of carbon in austenite (m²/s); t = time (s); T = temperature (°C, converted to K by adding 273 where the formula needs it); R = 8.31 J/mol/K; x = depth.

### 7.1 How fast carbon moves
Textbook values for carbon in face-centred (austenite) iron: D = D0 exp(−Q / (R T)), D0 = 2.3 x 10⁻⁵ m²/s, Q = 148,000 J/mol (Callister, Table 5.2, as read through a class-solution excerpt; a modelling paper for a low-alloy carburizing steel fits Q = 151 kJ/mol, which would lower D at 900 °C by 26 percent: ±2 percent in Q matters).

Worked, 900 °C (1,173 K): D = 2.3 x 10⁻⁵ x exp(−148000 / (8.31 x 1173)) = 5.86 x 10⁻¹² m²/s. This matches the textbook value 5.86 x 10⁻¹².

The characteristic distance carbon moves in time t is √(D t). Table 7.1 (mm):

| T (°C) | D (m²/s) | √(Dt) in 1 h | in 4 h | in 24 h |
|---|---|---|---|---|
| 800 | 1.4 x 10⁻¹² | 0.07 | 0.14 | 0.35 |
| 850 | 3.0 x 10⁻¹² | 0.10 | 0.21 | 0.51 |
| 900 | 5.9 x 10⁻¹² | 0.15 | 0.29 | 0.71 |
| 950 | 1.1 x 10⁻¹¹ | 0.20 | 0.40 | 0.97 |
| 1000 | 1.9 x 10⁻¹¹ | 0.26 | 0.53 | 1.29 |
| 1100 | 5.3 x 10⁻¹¹ | 0.44 | 0.88 | 2.15 |
| 1150 | 8.4 x 10⁻¹¹ | 0.55 | 1.10 | 2.70 |
| 1200 | 1.3 x 10⁻¹⁰ | 0.68 | 1.36 | 3.34 |

D doubles about every 45 K at 800 °C, 54 K at 900 °C, 63 K at 1000 °C and 73 K at 1100 °C (interval = R T² ln 2 / Q). A fire that is 50 K cooler than you think gives about half the speed.

### 7.2 Case depth from a carburizing pack
A pack holds the surface near its maximum carbon (assumed Cs = 1.1 percent; the real figure depends on the pack and is below the saturation limit near 1.2 at 900 °C, unverified). The core starts at C0 (assumed 0.10 percent). Carbon at depth x after time t:

C(x, t) = Cs − (Cs − C0) erf( x / (2 √(D t)) )

The depth at which the carbon has risen to a chosen value Cx is x = 2 z √(D t), where z = erf⁻¹((Cs − Cx) / (Cs − C0)). For Cx = 0.40 percent: (1.1 − 0.40) / (1.1 − 0.10) = 0.70, z = 0.7329.

**Worked example (900 °C, 4 h).** D t = 5.86 x 10⁻¹² x 14,400 = 8.44 x 10⁻⁸ m². √ = 2.905 x 10⁻⁴ m. x = 2 x 0.7329 x 2.905 x 10⁻⁴ = 4.26 x 10⁻⁴ m = **0.43 mm**.

Table 7.2 gives the depth to 0.40 percent carbon (mm):

| T (°C) | 1 h | 2 h | 4 h | 6 h | 12 h | 24 h |
|---|---|---|---|---|---|---|
| 850 | 0.15 | 0.21 | 0.30 | 0.37 | 0.53 | 0.74 |
| 900 | 0.21 | 0.30 | 0.43 | 0.52 | 0.74 | 1.04 |
| 950 | 0.29 | 0.41 | 0.58 | 0.71 | 1.01 | 1.42 |
| 1000 | 0.39 | 0.55 | 0.77 | 0.95 | 1.34 | 1.89 |

Depth to 0.70 percent (the part of the skin that will actually take a file-hard edge when quenched; the 0.5 to 0.7 threshold is assumed, unverified) is smaller: at 900 °C, 0.15 mm after 2 h, 0.26 after 6 h and 0.53 after 24 h.

**What the original says.** "Carbon soaks in only about a millimetre or less" after 2 to 6 hours at 900 °C. The model gives 0.30 to 0.52 mm to 0.40 percent. One millimetre needs about 22 h at 900 °C, 12 h at 950 °C or 7 h at 1000 °C. The original's "or less" is the right half of the sentence; plan on **0.3 to 0.5 mm for a working day** and treat a millimetre as a long-hold result (Correction C-A04-TS-1).

**Surface carbon uncertainty.** At 900 °C, 4 h, the depth to 0.40 percent is 0.36 mm if Cs = 0.9, 0.40 mm for 1.0, 0.43 for 1.1 and 0.45 for 1.2: a ±0.04 mm effect, smaller than the temperature uncertainty.

**Carbon actually taken up.** The integral of (C − C0) from the surface down is 2 (Cs − C0) √(D t / π), which at 900 °C, 4 h is 25.7 g of carbon per square metre of surface (0.26 g per 100 cm²). The 200 x 30 x 6 mm bar above, area 148 cm², takes up about 0.38 g. The pack is not consumed in any noticeable way; do not waste bone and charcoal on proportions.

Figure A04-F16 plots the carbon against depth at 2, 6 and 24 h.

**Using the table.** A cold chisel is struck at the head and cuts at the edge, so a case 0.3 mm deep at the edge does the work until sharpened away; a plough share is ground back every few days and a 0.3 mm case lasts one or two grindings (section 7.9 e). For a hinge or a hoe blade where the aim is wear resistance, a 0.3 mm case is useful. For anything that must be reground deeply, use stock that is steel all the way through (Section 8.1) or the layered method (Section 8.3).

### 7.3 Through-carburizing thin stock (cementation)
For a flat plate of thickness 2L carburized from both faces, the mean carbon rises toward the surface value as a series. The fraction of the equilibrium uptake in the whole plate is

M(Fo) = 1 − (8/π²) Σ over odd n of (1/n²) exp(−(n π / 2)² Fo), with Fo = D t / L².

The carbon at the centre is 1 − (4/π) Σ (−1)^k/(2k+1) exp(−((2k+1)π/2)² Fo). To raise the mean from 0.10 to 0.80 percent with Cs = 1.1, the required fraction is 0.70 and the series gives **Fo = 0.403**. Hours needed = 0.403 L² / D (table 7.3):

| Plate thickness 2L (mm) | 900 °C | 950 °C | 1000 °C | Centre after 12 h at 900 °C | Centre after 24 h at 950 °C |
|---|---|---|---|---|---|
| 1 | 4.8 h | 2.6 h | 1.4 h | 1.00 % | 1.10 % |
| 2 | 19 h | 10.3 h | 5.8 h | 0.42 % | 0.98 % |
| 3 | 43 h | 23 h | 13 h | 0.17 % | 0.65 % |
| 4 | 76 h | 41 h | 23 h | 0.11 % | 0.39 % |
| 6 | 172 h | 92 h | 52 h | 0.10 % | 0.16 % |
| 8 | 306 h | 164 h | 93 h | 0.10 % | 0.11 % |

**Worked example.** A 2 mm strip (L = 1 mm) at 950 °C: Fo = 0.403 means t = 0.403 x (10⁻³)² / 1.09 x 10⁻¹¹ = 3.70 x 10⁴ s = **10.3 h**. A 6 mm bar (L = 3 mm) at 950 °C for 24 h reaches a mean of only 0.46 percent and a **centre of 0.16 percent**; it is a case-hardened bar, not steel.

**What the original says.** "Carburise thin pieces (≤ 6 mm) ... for 8 to 24 hours" cannot reach through 6 mm. Through-carburizing is a **1 to 2 mm sheet** job at 8 to 24 h; thicker bars need the layered method (Section 8.3: carburize several thin plates, then forge-weld them into a bar) (Correction C-A04-TS-2). Fo scales with 1/L²: halving the thickness cuts the time by four.

**Over-carburizing.** Left long enough the whole strip reaches the surface value, 1.1 percent in this model. That is a hard steel that chips; above about 1.5 percent the skin turns brittle (cast-iron-like) and at the eutectic (about 1147 °C, textbook) it can start to melt. Carburize below about 1000 °C and stop when a test piece (Section 11.4) shows the carbon wanted.

**Worked example, a layered chisel stock.** Three 2 mm plates, 12 h at 950 °C: D t / L² = 1.09 x 10⁻¹¹ x 43,200 / 10⁻⁶ = 0.47. Mean carbon 0.85 percent, centre 0.70, surface 1.1. Stack and forge-weld them into a 6 mm bar; the carbon difference between layer centre and surface (0.70 to 1.1) is within a factor of 1.6 and evens out in the first welding heats (section 7.4).

### 7.4 Layered stock: how many folds before carbon evens out
When bars of different carbon are stacked and forge-welded, the carbon difference between neighbouring layers decays with time as exp(−π² D t / d²) for layers of equal thickness d (the slowest mode). The time for the difference to fall to one tenth is

t₁₀ = d² ln 10 / (π² D).

| Layer d (mm) | 1000 °C | 1100 °C | 1150 °C | 1200 °C |
|---|---|---|---|---|
| 0.25 | 0.21 h | 0.08 h | 0.05 h | 0.03 h |
| 0.5 | 0.84 | 0.30 | 0.19 | 0.13 |
| 1 | 3.4 | 1.2 | 0.77 | 0.50 |
| 2 | 13 | 4.9 | 3.1 | 2.0 |
| 3 | 30 | 11 | 6.9 | 4.5 |
| 6 | 121 | 44 | 28 | 18 |

**Worked example.** Layers 3 mm thick at 1150 °C (D = 8.4 x 10⁻¹¹): t₁₀ = (3 x 10⁻³)² x 2.303 / (9.87 x 8.4 x 10⁻¹¹) = 2.5 x 10⁴ s = **6.9 h**. Welding heats last minutes. A plain "stack once and weld" of 3 mm plates leaves the layers distinct. The remedy is not hours at heat; it is thinner layers (Figure A04-F17, left).

**Fold schedule.** Start with two plates (one high-carbon, one soft), each half the billet height H = 12 mm, so d = 6 mm. Each cycle of draw, cut, fold and weld doubles the number of layers, and forging back to H halves d. Assume one 15-minute welding heat at 1150 °C per fold (assumed, a plausible figure). Slowest-mode amplitude relative to start:

| After fold | Layers | d (mm) | Decay in this heat | Cumulative |
|---|---|---|---|---|
| 0 | 2 | 6.0 | 0.98 | 0.98 |
| 1 | 4 | 3.0 | 0.92 | 0.90 |
| 2 | 8 | 1.5 | 0.72 | 0.65 |
| 3 | 16 | 0.75 | 0.26 | 0.17 |
| 4 | 32 | 0.375 | 0.005 | 8 x 10⁻⁴ |
| 5 | 64 | 0.19 | ~0 | ~0 |

**Reading the table.** Three folds (16 layers, 0.75 mm) leave 17 percent of the original contrast; four folds (32 layers) leave under 0.1 percent. Plan **four to five fold-and-weld cycles** for a bar made of unlike steels (about 32 to 64 layers) or carburize thin plates first (section 7.3) and weld them with fewer folds. More than about 6 folds buys nothing and costs carbon to the fire (section 7.6). Finite-difference runs in the script agree with the single-mode formula to within 0.015 on the contrast (0.195 against 0.211 at d = 1 mm, 1150 °C, 0.6 h).

**Thickness-weighted carbon (what the finished bar will hold).** A stack is the thickness-weighted average of its layers: C_avg = Σ(t_i C_i) / Σ t_i.

- 3 mm of 1.0 percent plus 3 mm of 0.1 percent: C_avg = 0.55 percent.
- 2 mm of 1.0 plus 4 mm of 0.1: C_avg = 0.40 percent.
- To make 0.70 percent from 1.0 percent and 0.1 percent steel, the 1.0 percent fraction is (0.70 − 0.10)/(1.0 − 0.10) = 0.667, a thickness ratio of 2 : 1.

This ignores carbon lost to the fire (section 7.6); add 10 to 20 percent of margin to the carbon you want and sort again afterwards (Section 11).

### 7.5 Edge strips: how thin can a steeled edge be?
A high-carbon strip of thickness w forge-welded between soft sides (or against soft iron on one side) loses carbon into the soft metal. For a strip between two soft sides, the centre carbon after hot time t is

C_centre = C_side + (C_strip − C_side) erf( (w/2) / (2 √(D t)) ).

For a strip welded on **one** face only, with the free face holding its carbon (an assumption), symmetry makes it behave as a sandwich strip of double thickness 2w. Table 7.5 gives the centre carbon (percent) of a 1.0 percent strip between 0.1 percent sides:

| Strip w (mm) | 0.25 h at 1150 °C | 0.5 h | 1 h | 2 h | 1 h at 1000 °C | 4 h at 1000 °C |
|---|---|---|---|---|---|---|
| 1 | 0.82 | 0.67 | 0.53 | 0.41 | 0.84 | 0.55 |
| 2 | 0.99 | 0.94 | 0.82 | 0.67 | 0.99 | 0.84 |
| 3 | 1.00 | 0.99 | 0.95 | 0.84 | 1.00 | 0.96 |
| 4 | 1.00 | 1.00 | 0.99 | 0.94 | 1.00 | 0.99 |

**Minimum strip for a centre of at least 0.70 percent:** w_min = 4 z √(D t) with z = erf⁻¹(0.667) = 0.6745 (Figure A04-F17, right):

| Cumulative hot time | at 1150 °C | at 1000 °C |
|---|---|---|
| 0.25 h | 0.75 mm | 0.36 mm |
| 0.5 h | 1.07 mm | 0.51 mm |
| 1 h | 1.51 mm | 0.72 mm |
| 2 h | 2.13 mm | 1.02 mm |

**Worked example (axe bit).** The original welds a steel strip into a split iron body. Plan on 1 hour of cumulative welding and forging heat near 1150 °C: w_min = 4 x 0.6745 x √(8.44 x 10⁻¹¹ x 3600) = 1.51 mm. Cutting-edge material is then ground away: leave at least 1 mm for the grindstone. The strip must therefore be at least **2.5 mm** if sandwiched between two soft sides, or half that on one side when the other face is bare (an axe-bit strip is welded into a split, so it is sandwiched; a plough-share strip along one edge is one-sided). A 1 mm strip loses nearly half its carbon in 1 hour.

Lower welding temperature helps more than shorter time: at 1000 °C the same hour needs only 0.72 mm. Borax or sand fluxes (original Part 3) permit welds at lower heat; weld cooler where you can.

### 7.6 Carbon loss at the surface (decarburization): grind allowance
The same diffusion that moves carbon inward takes it out of the surface of a bar in an oxidizing fire. The diffusion length √(D t) is a scale for how far the loss reaches: at 1000 °C, 20 min it is 0.15 mm; at 1100 °C, 20 min 0.25 mm; at 1150 °C, 20 min 0.32 mm; at 1150 °C, 60 min 0.55 mm. The real loss depends on how fast the scale forms and on how oxidizing the fire is; the diffusion length is a scale, not a prediction. **Leave 0.5 to 1 mm of grindable allowance over the final edge** (the original leaves ~1 mm; this is consistent) and harden only after grinding below the skin. A cutting edge hardened on a decarburized skin stays soft (original 4.3, step 5: "a good file should skate off").

### 7.7 Hardening temperature against carbon: when the magnet misleads
Steel is fully austenitic (ready to harden) above Ac3. For plain carbon steel the empirical formula of Andrews gives Ac3 = 910 − 203 √C (C in weight percent; Ac1 = 723 °C). The magnet test of the original (non-magnetic at about 770 °C) is exact only where Ac3 ≈ 770.

| Carbon (%) | Ac3 or Ac1 (°C) | Ac3 − 770 (K) | Magnet drop enough? |
|---|---|---|---|
| 0.1 | 846 | +76 | no: 75 K more |
| 0.2 | 819 | +49 | no: 50 K more |
| 0.3 | 799 | +29 | no: 30 K more |
| 0.4 | 782 | +12 | marginally |
| 0.5 | 766 | −4 | yes |
| 0.6 | 753 | −17 | yes |
| 0.7 | 740 | −30 | yes |
| 0.77 and above | 723 | −47 | yes (eutectoid and tool steel) |

Ac3 equals 770 °C at **0.48 percent carbon** (√C = 140 / 203 = 0.690, C = 0.476). For hammer faces, axle steel and 0.3 to 0.45 percent springs, heat a **further 30 to 50 K beyond the point where the magnet lets go** (original 4.2 says "just past non-magnetic"; the addition is this chapter's, Correction C-A04-TS-3). For file, saw and chisel steel above 0.7 percent carbon the original rule is right and conservative; heating hotter than needed only coarsens the grain and invites cracks. For hypereutectoid steel (over 0.77 percent) the quench temperature is just above Ac1 (the original's 780 to 820 range is above Ac1 but well below the carbide solvus; no change).

The formula is empirical for plain carbon steels; manganese and other alloy in scrap shifts it (the same sources give coefficients; manganese and chromium raise or lower the values by tens of degrees). It is an aim, not a measurement.

### 7.8 Fuel for a carburizing hold
A box with parts (assumed 20 kg of iron, clay and pack together) at specific heat 0.49 kJ/kg·K (stage02) takes 20 x 0.49 x 880 = **8.6 MJ** to go from 20 to 900 °C. Holding then costs the heat the box loses through the walls, which depends on the fire and walls (assumed 0.5 to 2 kW delivered). Charcoal at 29 MJ/kg (planning value used in stage02, unverified) and forge efficiency 10 percent (stage02) or 25 percent (a well-insulated pit or brick box, assumed). Fuel in kg of charcoal:

| Hold power delivered (kW) | Hold time | at 10 % efficiency | at 25 % efficiency |
|---|---|---|---|
| 0.5 | 4 h | 5.5 | 2.2 |
| 0.5 | 12 h | 10.4 | 4.2 |
| 1.0 | 4 h | 7.9 | 3.2 |
| 1.0 | 12 h | 17.9 | 7.1 |
| 1.0 | 24 h | 32.8 | 13.1 |
| 2.0 | 12 h | 32.8 | 13.1 |
| 2.0 | 24 h | 62.6 | 25.0 |

**Worked example.** 1 kW for 12 h plus the heat-up, at 10 percent: (8.6 + 1.0 x 3.6 x 12) / (29 x 0.10) = 51.8 / 2.9 = **17.9 kg**. Charcoal for a day-long hold is of the order of 10 to 30 kg: which at the mound yields of A04-stage04 (10 to 25 percent of the dry wood) is roughly 50 to 300 kg of dry wood. Plan a hold only when the batch is worth it; fill the box with several parts and sacrificial test pieces. Weigh your real consumption (Section 12). These powers are guesses.

### 7.9 Worked planning examples
**(a) Harden the edge of a hinge-blank hoe.** Mild iron, 3 mm plate. A 0.3 mm case at 900 °C needs 2 h; at 950 °C, about 1.1 h (Table 7.2: 0.29 mm at 1 h, scaled by √t). Log the real piece temperature (Section 11.4).
**(b) Make 3 mm chisel stock from wrought iron.** Table 7.3: 3 mm through-carburizing at 950 °C takes 23 h; instead carburize 1.5 mm strips (L = 0.75 mm; Fo = 0.403 gives t = 0.403 x 0.5625 x 10⁻⁶ / 1.09 x 10⁻¹¹ / 3600 = 5.8 h), weld a pair, and fold once or twice.
**(c) How hot was my fire?** (Section 11.4) A sacrificial 3 mm piece, 4 h, case 0.30 mm (to 0.40 percent, measured as in Section 11): the model gives 0.43 mm at 900 °C; ratio (0.30/0.43)² = 0.497 means D was half as large: the piece was about 848 °C (model), roughly 50 K under the fire colour you called 900.
**(d) Strip for an axe bit** (7.5): 2.5 mm if sandwiched; weld at the lowest flux heat you can.
**(e) Grinding off the case.** Grinding 0.2 mm off a 0.43 mm case leaves 0.23 mm. A thin case is worn through in two or three regrinds: choose through-hardening stock (a spring or file) for a tool that is ground often.

## 8. Methods by operating condition

### 8.1 Standard condition (scrap steel available, forge, box, oil)
Sort the stock (Section 11.1-11.2). Use medium and high-carbon scrap (springs, files, saws) directly: forge, normalize, harden and temper by the original and A04-stage02. Carburize **only** soft iron (rebar, bolts, wrought iron, bloomery iron) and only for parts that need a skin (hinges, hoes, shares, wear plates). For tools that must be reground, use scrap steel or the layered method.

### 8.2 Resource-constrained condition (no scrap steel, a soft-iron supply, a fire and a day)
Carburize 1 to 2 mm strips of soft iron in a lidded box for 8 to 20 h at the highest temperature your fire can hold (about 950 °C is a target, section 7.1: speed doubles per 54 K), as in Table 7.3. Weld two or three carburized strips into a bar; fold once or twice (section 7.4). Edge strips for a plough point or axe need thickness per section 7.5. **The plan is a series of small batches**: ten 1.5 mm strips, 6 h at 950 °C, then a bar, then a tool.

### 8.3 Emergency condition (one broken tool, one day, little steel)
Carburize the working part only: wrap the edge zone in a clay-and-charcoal ball (or pack the iron box with it) and hold at orange heat for as long as the fire can be kept going (2 to 4 hours gives 0.3 to 0.4 mm, section 7.2). Quench, test on a sacrificial piece, temper to colour. Accept a thin case. Do not try for through-steel; the time scales as 1/L².

### 8.4 Last-resort condition (no carburizing possible)
Use the nearest steel in the scrap (a file, a saw, a piece of spring), forge it into the tool (stage02), or **cold-work** soft iron: hammering an edge cold hardens it (work hardening; useful only for light cutting). For a cutting edge with no steel at all, return to stone (Vol04 Ch1 Section 2) or glass and ceramic flakes. An edge on unhardened iron dulls after a few minutes of use; do not rely on it for safety-critical work.

### 8.5 Case-hardening box (standard procedure, adds to original 4.5)
1. Clean the part to bare metal; round inside corners; stamp or tie a wire tag on it. Do not carburize a part you have not finished shaping: a 0.3 mm skin is lost to grinding.
2. Put 2 to 3 cm of pack on the floor of the box; set the parts and the sacrificial test piece in with at least 1.5 cm of pack on every face, not touching each other or the walls; fill to the lid with pack; **tamp** gently.
3. Seal with the clay lute; leave a small pin vent; dry the lute slowly next to the fire.
4. Bury the box in charcoal in the forge or pit, bring to bright orange slowly (the original's ~900 °C); the heat-up takes of the order of 1 to 2 hours (section 7.8). Start the hold timer when the box *surface* is bright orange all round; the centre lags (a box of 6 cm needs of the order of an hour to catch up; unverified).
5. Hold for the planned time (Table 7.2). Feed fuel on a schedule and log it (Section 12).
6. Either (a) open the box and **quench directly** into water or oil (the original), or (b) let the box cool slowly, reheat each part to just above the non-magnetic point and quench (grain refinement; textbook practice, not tested here). Option (b) costs a second fire but gives a finer-grained, tougher case after a long hold at orange heat.
7. Temper the same day (stage02). Test a sacrificial piece first (Section 11.4).

## 9. Steps (a tool-steel day, from sorting to a finished edge)
1. Lay out the stock; sort with the spark stone against the reference set (Section 11.1).
2. For each unknown piece worth keeping, forge a 5 cm sample, heat past the magnet point (section 7.7), quench and break (Section 11.2). Record class A to D (Section 11.3).
3. Decide per piece: class C and D (medium and high carbon): forge to the tool and heat-treat (stage02). Class A and B (mild, low): carburize or use as the soft body.
4. Plan the carburizing batch (sections 7.2, 7.3): thickness, temperature, hold, fuel; put test pieces in.
5. Run the hold; log temperature judgement by colour and witnesses, fuel weighed.
6. Quench; test; adjust the model with the measured depth (Section 11.4).
7. Make the tool: layered stock where needed (7.4); steel strips (7.5); grind allowance (7.6).
8. Harden at the right temperature (7.7); temper (stage02).
9. Record results (Section 12).

## 10. Measurements and records
Record the weight of each stock piece, its source, the spark class, the quench-and-break result, the box dimensions and pack, the colour and witness at start and end, the hold in hours by clock, the fuel weighed in and out, the sacrificial piece depth, the tool made, the quench, the temper colour and the first-use result. Section 12 gives a log sheet.

## 11. Inspection and tests (all with household tools)
### 11.1 Spark test and file test
Compare each unknown piece to the reference pieces on the same stone, same pressure, same dim light, same wheel speed (original 4.1: few straw sparks, long streak = low carbon; many bright white bursts = high carbon). **The spark test sorts; it does not measure.** Cross-check with a file: a hardened good file skates across a hardened steel and bites an annealed one; a file bite on an unhardened piece says only that it is soft. (Numerical hardness-against-carbon values were not verified in this run; keep to ranking against your own reference set.)

### 11.2 Quench-and-break test (the carbon sorter)
Forge a 5 cm sample about 8 x 8 mm, notch it halfway with a chisel, heat to the temperature for its suspected carbon (section 7.7 for what "past the magnet" needs), quench in water, lay the sample over the groove and break it with a blow.
- **Fine, silvery, grain-like fracture** (original 4.1) and a file skates across: hardened high-carbon steel.
- **Grey, finer-than-annealed grain** with a file that bites only slightly: medium carbon.
- **Coarse, dull, fibrous, bending without breaking** and a file bites: low carbon or iron.
- **A bright, mirror-like, very fine fracture that shatters into several pieces**: very high carbon (or cast iron; check with sparks).
Keep half the broken sample, labelled, in the reference set: your reference set grows into your own chart.

### 11.3 Classes used in this chapter
A: wrought/mild iron or soft steel, does not harden (carburize for a skin).
B: low-carbon steel (about 0.2 to 0.4 percent, hardens partly): hammer faces, hinges, shares; heat 30 to 50 K past the magnet drop.
C: medium carbon (about 0.5 to 0.7 percent): springs, axles, rail: tool bodies, axe blades, knives.
D: high carbon (0.8 percent and above): files, saw blades: chisels, punches, razor-grade edges; harden from just past the magnet drop, temper to colour.
These class limits are practical convention, not an analysis; no laboratory carbon has been measured on any piece.

### 11.4 Case-depth test on the sacrificial piece (and a method to infer your real temperature)
1. Put a bar of the same iron into every box, 3 to 6 mm thick, with a notch or flat cut.
2. After the hold, quench it with the batch, then break it (original 4.1 hot-cut test) or grind a flat face on it.
3. Measure the **hard skin** on the broken face: it shows as a bright, fine, silvery rim around a dull, fibrous core. Measure the rim thickness with a rule and magnifier (a loupe or glass lens) at several points; the average, to 0.1 mm, is x_meas.
4. Compare with Table 7.2 at the same hold. The ratio (x_meas / x_model)² is the factor by which your effective D differed from the model. **Worked example:** x_meas = 0.30 mm after 4 h; x_model(900 °C) = 0.43 mm; ratio 0.497; the piece ran about 54 K x log₂(1/0.497) = 54 K cooler: ≈ 848 °C. Use that corrected temperature (not the colour) in all later plans.
5. Log it. After three or four batches you hold your own table, and the colour of your fire is calibrated against a measured depth.

### 11.5 Hardness and heat checks after quench
File skates over the edge (original 4.3). The temper colour you reached; the first use test (chipping = too hard, rolling = too soft; original 4.3 step 7).

### 11.6 Weld and billet checks
Cut and break a trial billet: a layer line visible in the broken face, a dark seam or flaky surface is a cold shut; grind, etch with vinegar overnight if you have it and look for layers: the original suggests spark test and quench-and-break; repeat until the carbon is as wanted.

## 12. Printable log (copy and fill in)
| Date | Stock piece | Source | Spark class | Break class | Box | Pack | Start colour / witness | Hold (h) | Fuel in / out (kg) | Test piece depth (mm) | Implied temperature (°C) | Quench / temper | First use |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | |

## 13. Failure modes and troubleshooting
| Symptom | Likely cause | Fix |
|---|---|---|
| Case thinner than Table 7.2 predicts | Part cooler than the colour suggested (section 11.4); clay-sealed box leaking; pack too fine and gas-tight | Use the measured ratio; raise the fire; coarser pack; lengthen the hold (depth goes as the square root of time) |
| Case flakes or spalls on quench | Case too thin and brittle (over-carburized, above about 1.5 %); rapid cooling of a coarse-grained skin | Shorten the hold; reheat and quench (8.5 step 6b); temper straw to brown |
| Soft spots | Scale, clay or oil on the surface; pack not touching; decarburized surface | Clean to bare metal; repack with 1.5 cm of pack all round |
| Part warped in box | Uneven heating, long hold | Support the piece flat; lay it level; normalize before hardening |
| Bar broke on quench | Heated far above the aim temperature; sharp inside corner; quenched before tempering delay | Round corners; control heat (7.7); temper the same day |
| Weld shows a seam | Cold weld; scale or clinker (original Part 3 mistakes) | Reheat, fresh flux, weld at the heat in original 3 |
| Edge steel soft after welding | Strip too thin or heated too long (7.5) | Thicker strip; lower welding heat; fewer heats |
| Folded bar hard in streaks | Too few folds (7.4: 3 mm layers need hours to blend) | Fold to 32 layers, then re-test |
| Blade will not harden | Mild stock; decarburized skin; under-heated | Re-sort; grind below the skin; heat 30 to 50 K further for class B |
| Grain looks coarse after a long hold | Hold at over about 1000 °C | Reheat just past magnet, quench, or normalize (original 4.2, 2 to 3 times) |
| Tool chips in service | Too hard, quench too severe, tempering too low | Temper at a higher colour (stage02; C-A04-HT-1/2 are unresolved) |
| Tool rolls in service | Too soft: low carbon, shallow case, over-tempered | Re-harden; check class; lower temper |

## 14. Corrections and additive notes (originals unchanged; see registers/CORRECTION-REGISTER.md)
- **C-A04-TS-1** (original 4.5): "carbon soaks in only about a millimetre or less" in 2 to 6 h at ~900 °C. Model: 0.30 to 0.52 mm to 0.40 percent carbon; a millimetre takes about 22 h at 900 °C, 12 h at 950 °C, 7 h at 1000 °C. Additive note: plan 0.3 to 0.5 mm for a day; measure.
- **C-A04-TS-2** (original 4.6): "thin pieces (≤ 6 mm) ... 8-24 hours ... carbon creeps inward". A 6 mm bar at 950 °C for 24 h has a centre of 0.16 percent and a mean of 0.46; through-carburizing is a 1 to 2 mm job; thicker stock is carburized thin and welded.
- **C-A04-TS-3** (original 4.2 and 4.3): "heat just past non-magnetic". Right for 0.5 percent carbon and above; for 0.2 to 0.45 percent carbon add 30 to 50 K (Ac3 − 770 = +12 to +49 K at 0.4 to 0.2 percent).
- **C-A04-TS-4** (original 4.6 "Fold and forge-weld... carbon evens out"): quantify: 3 mm layers need about 7 h at 1150 °C to blend; four folds (32 layers, 0.4 mm) blend in four 15-minute heats.
- **C-A04-TS-5** (original Part 3 steeling and axe bit): add the strip rule: cumulative 1 h near 1150 °C needs at least 1.5 mm of centre steel at 0.7 percent, 2.5 mm after a 1 mm grind allowance.
All five are additive notes with Calculation-checked arithmetic over assumed inputs; none is specialist-reviewed. They are Tier 1 class (arithmetic of the original's own statements) except TS-3, which depends on the Andrews formula and is held at Tier 2 pending a primary source.

## 15. Risks and what needs specialist review
**Hazards.** (1) Carbon monoxide and smoke: a charcoal pack, a charring bone or leather pack and a charcoal forge produce CO; work outdoors or under a hood with a chimney (A01 chapter); never run a carburizing fire inside a dwelling. (2) Burns: a box at 900 °C is invisible-hot long after its colour fades (original Part 0). (3) Bursting: a sealed box with moisture bursts; dry everything, leave a pin vent. (4) Quench fires and splashes: stage02, lid ready. (5) Zinc, cadmium and paint fumes: do not heat plated, galvanized or painted stock. (6) Flying shards: hardened steel, files and cases shatter when struck; eye protection for all breaks. (7) Heat and light: dark glass for eyes; leather apron. (8) Cuts and burns while handling shards and scale. (9) Cold: steel is brittle below about −20 °C (original); warm before hammering.
**Needs specialist review before print or reliance:** the diffusion constants and surface carbon assumed; the austenite carbon solubility near 900 °C; Andrews coefficients for scrap alloy; pack proportions; box wall thickness and bursting; fuel efficiencies and powers; the hardness-versus-carbon thresholds; the carbon class limits; the quench-and-break reading; the claim that a one-sided strip equals a double sandwich. A metallurgist or experienced smith should sign off or amend each. **Not specialist-reviewed.**

## 16. Illustrations
- **A04-F15** Case depth to 0.40 % carbon against hours at 850, 900, 950, 1000 °C, with the original's "about a millimetre" line and the 2 to 6 h band (development/illustrations/A04/A04-F15-case-depth-vs-time-20261204T003000Z.svg).
- **A04-F16** Carbon against depth at 900 °C after 2, 6 and 24 h (A04-F16-carbon-profile-at-900C-20261204T003000Z.svg).
- **A04-F17** Left: hours to cut a layer carbon difference to a tenth against layer thickness; right: minimum strip thickness against hours (A04-F17-layer-homogenisation-and-edge-strip-20261204T003000Z.svg).
All three are monochrome, labelled, drawn by script from the same formulas; they are calculated, not measured.

## 17. Sources and verification status
Consulted 2026-12-04: (1) carbon in γ-iron D0 = 2.3 x 10⁻⁵ m²/s, Q = 148 kJ/mol and the worked value D(900 °C) = 5.86 x 10⁻¹² m²/s (Callister, Materials Science and Engineering, Table 5.2; read as excerpts of a class solution and a course chapter, not the book); (2) a modelling-paper abstract fitting Q = 151 kJ/mol for SAE 8620H (excerpt); (3) Andrews Ac3 = 910 − 203 √C − 15.2 Ni + 44.7 Si + ... and Ac1 = 723 − ... (eng-tips and calculator excerpts; not the original paper). Inherited from earlier A04 runs: steel cp 0.49 kJ/kg·K; charcoal 29 MJ/kg and forge efficiency 10 percent as planning values (unverified); fixed-point witnesses (stage05).
**Not verified:** surface carbon in a pack (1.1 percent assumed); core carbon (0.10 assumed); D independent of carbon (it rises with carbon); piece temperature equals fire colour; the hardness-against-carbon thresholds; bone proportion; box-vent practice; hold powers; the Curie temperature (770 °C, textbook not re-checked); the one-sided-strip equivalence; the fold heat time (15 min) and temperature (1150 °C). **No carburizing, welding, quench or break test has been done by the author; no specialist has reviewed it; there is no print proof.**
Calculation-checked by script (47 checks, 0 fails; seven expected values written by the author were wrong at first and were corrected by hand arithmetic, not by changing the formulas: the sensitivity ratio to Q (0.735, not 0.77), the depth ratio of 24 h to 4 h (√6, not 2), the mean carbon of a 2 + 4 mm stack (0.40, not 0.233), the laminate finite-difference cell geometry, series tolerances, and the 2 mm strip not being through-carburized in 12 h at 900 °C). Reproduce: `python3 review/calc/a04_tool_steel_checks.py`. Figures: `python3 review/calc/a04_tool_steel_make_figures.py`.
