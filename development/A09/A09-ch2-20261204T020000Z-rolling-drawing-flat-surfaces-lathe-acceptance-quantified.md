# A09 Chapter 2C — Hammering, rolling and drawing; flat surfaces; lathe acceptance and leadscrew checks, with the numbers that decide what is possible

Status: DRAFT. NOT SPECIALIST-REVIEWED. NOT PHYSICALLY TESTED. Develops Vol09 Ch2 Part 4 (rolling, hammering and drawing), Part 5 (precision from nothing: flat, straight, round, screw) and the working sheets R7 (three-plate scraping), R8 (lathe alignment and acceptance tests) and R9 (leadscrew measurement). The original text is unchanged in the archive. Where this chapter's arithmetic disagrees with it, the disagreement is logged as a proposed correction (C-A09-25 to C-A09-31) and the original is not edited. Every number below comes from review/calc/a09_ch2c_forming_precision_calc.py (output saved beside it). No hammer, mill, draw plate, plate or lathe was built or measured for this chapter.

Verification label: Draft; arithmetic Calculation-checked by the author only (one script, several runs; bugs found and fixed, see Section 18); the physical constants (steel density, specific heat, expansion 11.7 × 10⁻⁶ per kelvin, Stefan–Boltzmann constant), the hot flow stress range, the work-hardening constants and the friction values are RECALLED or ASSUMED and none was read from a source this run, so no "Source-supported" claim is made. The three-plate section is a simplified computer model of the method, not a measurement. Safety banner: not specialist-reviewed; hot-forging, rolling, grinding and rotating-machine work needs an experienced person to supervise first runs.

Label map: the Ch2 supplements are A09 Ch2A (steel and cast iron routes, Original Part 2 and R2–R5), Ch2B (foundry, Original Part 3 and R6) and this Ch2C (Original Parts 4–5, R7–R9). Original Parts 6–11 and R10–R25 (machine tools, threads and gauges, bearings, gears and springs, quality control) are still undeveloped and are named below as the next increments.

Scope note: tools, machines and farm and workshop hardware only. No firearm or ordnance manufacture is covered.

## 1. Purpose
To let a community that already has iron and steel (A04, A09 Ch2A) and castings (A09 Ch2B) decide what it can shape and measure with water or muscle power: how hard a hammer must hit to move a bar, what a rolling mill needs in rolls, power and heat, how many draws turn rod into wire and how thick wire a hand crank can still pull, how long flat plates take to scrape and how to know when they are flat, and what a lathe must pass before any screw or gauge is trusted. The chapter gives each quantity as a formula with a worked example, the home-made instrument that checks it, and the fallback when the equipment cannot be built.

## 2. Principles
1. **A hot hammer blow is an energy budget.** The head's energy is mass × g × height (about 147 J for a 100 kg head dropped 0.15 m). The work to squash hot iron is its flow stress times the contact area times the thickness change. The blow moves metal only by the energy left after the anvil takes its share. The anvil should weigh about ten times the head (91 % efficient); three times gives 75 % (Section 9.1).
2. **A free-falling head sets a speed limit.** A head cannot return faster than it falls. With lift time equal to fall time, a 0.15 m lift gives at most 172 strokes a minute, a 0.20 m lift 149, a 0.11 m lift 200. "100–200 strokes a minute" in the Original is only true for short lifts (Section 9.1).
3. **Rolls grip only a limited bite.** Rolls pull a bar in only if the friction coefficient is at least the tangent of the contact angle. That caps the draft per pass at R(1 − cos(atan μ)): 4.2 mm for 200 mm rolls at μ = 0.3, 2.0 mm at μ = 0.2 (Section 9.2). A fixed percentage of thickness is only safe while the plate is thin enough.
4. **Rolling power is large and thin sheet cools in seconds.** A 60 mm wide plate squeezed 20 → 17 mm at 30 rpm needs about 6.8 kW at the rolls and 8.5 kW at the wheel shaft (about 113 people at 75 W). A 3 mm sheet falls from 1,150 °C to 900 °C in about 14 s, a 5 mm plate in 23 s, a 20 mm plate in 91 s (Section 9.2).
5. **Cold drawing hardens the wire; it must be annealed, and a hand crank is weak.** Drawing a wire hardens it. Draw force is about half the strength of the exit wire at 22 % area reduction (ratio 0.41–0.48), so force is not what forces the anneal; running out of ductility is. A person at a crank can pull about 600 N with a 4:1 arrangement. Rod from 6 mm down to the 1.35 mm exit of draw 12 is within that limit only from draw 12; the earlier draws need 1.2 kN or more and a water wheel, lever or capstan (Section 9.3).
6. **Flat comes from three plates, never two.** Two plates scraped only against each other become a matching convex and concave pair (in the model, mismatch falls to 0.9 µm while each plate stays 6 µm out of flat). Three plates with the scraping rotated converge together (Section 9.4).
7. **Temperature is the hidden error.** Steel grows 0.0117 mm per 100 mm per 10 °C. The Original says 0.012 and is right. The error is the time to equalise: a 25 mm cube needs 74 min to come within 0.5 °C from 5 °C off in still air, a 100 mm cube about 5 h, not "an hour" (Section 9.5).
8. **A test limit must agree with the test it supports.** R8 test 6 (radial runout of the headstock axis, 0.02 mm in 300 mm) allows a diametral taper of 0.027 mm in 200 mm, more than R8 test 7 allows (0.02 mm). One of the two limits has to move (Section 9.6).
9. **You cannot measure better than your instrument reads.** A rule and lens at ±0.1 mm per reading cannot see a 0.03 mm leadscrew error (the difference of two readings has an uncertainty of 0.14 mm). R9 needs a dial or lever indicator (Section 9.7).
10. **Rotating wheels and moving rolls kill.** Grindstone limits are in Original R14 (about 6 m/s rim speed); rolls and hammers have pinch points of 100 kN or more.

## 3. Prerequisites
Charcoal, forge and forge welding (A04). Cast iron castings (A09 Ch2B) for rolls, anvils, plates and the lathe bed. Wrought iron or steel stock (A09 Ch2A). A water wheel or treadle (Vol05 Ch1) and gearing (Vol05 Ch4, A05). A beam balance (A04, A05) and a way to time (A07 sand-glass or pendulum). Spirit level or water level: Original R8 and §P2.9–P2.10 describe the micrometer and the lever indicator. Heat-treatment colours (Original R20) for the draw plate.

## 4. Materials
- **Hammer:** a head of 50–150 kg of cast or forged iron on an oak or ash helve; an anvil block of cast iron or a forged stack of at least ten times the head weight; a buried log foundation (Original 4.1).
- **Rolling mill:** two rolls of cast iron (chilled iron if possible), 150–250 mm diameter; iron or hardwood frame; two screws; cast-iron or bronze bearings; gear train (Vol05 Ch4).
- **Draw plate:** a plate of high-carbon steel (spark-test several bright forked sparks), 6–10 mm thick, with a row of tapered holes; tallow or soap as lubricant.
- **Flat plates:** three cast-iron plates about 300 × 300 × 30 mm (A09 Ch2B), ribbed underneath if cast; red iron oxide or lampblack with oil as marking compound.
- **Scraper:** an old file, annealed, ground to a slightly curved cutting edge, then rehardened.
- **Reference instruments:** a straightedge scraped to the plates, a try-square, a vial or water level, a lever indicator (§P2.10), a micrometer (§P2.9, §P3.8) and a hand lens.

## 5. Tools and how to make them
- **Scraper from a file.** Anneal the file (heat to red and cool in ash), grind the teeth off the last 25–30 mm, grind the end to a shallow curve of about 50 mm radius, the face at a slight negative rake, harden (A04) and stone to a smooth edge. Expect to resharpen several times an hour of scraping.
- **Draw plate holes.** Forge and harden a taper punch of the hole's conical shape (included angle about 12°, from the 6° semi-angle in Section 9.3), drive it through hot, finish with a hardened reamer, then lap with oiled fine abrasive and polish the entry. Keep a hole sequence at 0.883 times the previous diameter (22 % area reduction per step). Number each hole.
- **Roll turning.** First rolls are cast (A09 Ch2B), then turned on the first lathe, or filed and scraped between centres if there is no lathe. The roll neck diameter must carry the roll force (Section 9.2); journals in babbitt (Original R15).
- **Lever indicator.** §P2.10. It reads 0.01 mm with a 10:1 lever; build and calibrate it against a known step of paper (about 0.07–0.10 mm, measured with a micrometer) before using it for R8 and R9.
- **Water level.** A clear tube about 8 mm bore bent into a U and filled with water to equal levels over a 1 m baseline reads ±0.25 mm. That resolves about 250 µrad, which is coarser than the R8 test 1 limit (167 µrad). It checks a bed for gross twist before scraping; for the final check a vial of radius 1.5 m is needed (Section 9.6).
- **Three-plate cycle sheet.** The log of R7.3, printed and kept.
- **Marking compound.** Mix finely ground red iron oxide (A04 pigments) with thin oil on a flat tile; a film of about 3 µm shows contact (Section 9.4 model value, ASSUMED).
- **Stop-watch substitute.** Count steady steps or use a pendulum (A07) for cooling and soak times; no instrument for these is needed to the minute.

## 6. Substitutions
| If missing | Substitute | Cost or risk |
|---|---|---|
| Water power | Treadle or a human-powered capstan for the hammer; for rolls, 100+ people are not realistic | Hand-power limits hammer head to about 50 kg and wire draws to 1.2 kN pull or less |
| Cast-iron rolls | Forged steel cylinders, or one iron bar with grooves for small stock | Rolls wear and spall; expect a short life |
| Draw plate steel | Hardened large nail or file stock with drilled holes | Wears quickly; polish holes often |
| Lever indicator | A scribe against a rule with a lens, accepting ±0.1 mm | Cannot see errors below 0.2 mm; do not claim R8 or R9 accuracy |
| Spirit vial | Water level plus level reversal on the plates | ±0.25 mm over 1 m only |
| Marking compound | Soot and tallow | Spots are bigger and less clear |
| Master straightedge | Three-straightedge method (same logic as the three plates) | Slower |
| Reheating furnace | Forge fire with fan or bellows | Sets the pass count for sheet (Section 9.2) |
| Tool steel scraper | Annealed file | Resharpen often |
| Grinding wheel for the draw plate | Hand file and stone | Slow |

## 7. Procedure
### Standard conditions (a water wheel, cast plates and a lathe, at least four trained hands, a working lever indicator)

**Route A: tilt hammer**
1. Foundation: bury hardwood logs and place the anvil on top; the anvil weighs at least ten times the head (Section 9.1).
2. Mount the helve on a pivot post; fit a cam shaft so the cam lifts the tail of the helve. Set head lift to 0.10–0.20 m for 150–200 strokes a minute.
3. Fit a stop so the head cannot overtravel; fit a lock to hold the helve up; put the water gate within the smith's reach.
4. Run light for ten minutes; check the pivot, cam and bolts; then forge. Count strokes per minute and write them in the log.
5. Work the bar so the same heat is used: 8–10 blows, turn, and return to the fire when the bar loses its bright orange.

**Route B: rolling mill**
1. Set the rolls parallel with the gap measured at both ends; true the rolls on the first lathe.
2. Check the bite limit for the plate thickness (Section 9.2) before the first pass.
3. Heat to bright orange (about 1,100–1,150 °C by colour); roll at 20–40 rpm; pass the stock back over the top; reheat when the surface goes dull red.
4. For thin stock, pack several sheets together, or accept two passes per heat (Section 9.2).
5. Wire rod: groove rolls (square, then oval, then round) or hammer rod, then draw.

**Route C: draw wire**
1. Anneal the rod, clean scale, point the end by filing.
2. Pass the point through the first hole with tongs; clamp it to the drum; pull at a steady speed with tallow on the wire.
3. Draw down by the die sequence (Section 9.3); anneal after 3–4 draws if the wire shows cracks or the pull feels harder than the log's trend.
4. Record diameter, pull and number of draws for every run.

**Route D: flat plates (three-plate cycle)** (the strict R7 cycle with numbers)
1. Machine or file the three plates roughly flat, to within about 0.1 mm.
2. Mark A on B, scrape the high spots of both lightly. Then mark C on A and scrape C only. Mark C on B and scrape B only. Mark A on B and scrape A only. This is one cycle (R7.2).
3. Scrape in crossing strokes (45°) with a thin film of compound; support the plate on three points; work in even temperature.
4. Log the spot count each pass (R7.3). Stop at 12–15 spots per 25 mm square for workshop plates and 20 or more for gauging plates.
5. Keep one set as a master, oiled and covered, never used for ordinary work.

**Route E: lathe acceptance and leadscrew sheet**
1. Run R8 tests 1 to 11 in order; use the tolerances in Section 9.6 (with the correction for test 6 proposed in C-A09-29).
2. Measure the leadscrew by R9 with the lever indicator (Section 9.7); fit a straight line and record slope and residual.
3. Correct a progressive error by the change-gear ratio (Section 9.7) or by a correction bar; keep the log.

### Resource-constrained conditions (hand power, one anvil, no rolls, rule and lens only)
- Hammer by hand: a 3–5 kg hand sledge at 2 m/s has about 6–10 J, so work is by many blows on small stock; a 50 kg head on a treadle helve at 100 strokes per minute and 0.15 m lift needs about 0.2 kW at the shaft (204 W, 2.7 people at 75 W), so a team of three working in turns is the practical minimum.
- Instead of rolls, forge flat bar with a flatter and a swage; instead of rolled strip for hoops, forge and scrape.
- Draw only thin wire (below about 1.5 mm exit; pull under 600 N); forge thicker rod to size.
- Scrape plates with the three-plate cycle by hand; expect many cycles. The model needed 21–32 cycles to bring plates from 8–13 µm to below 2 µm (Section 9.4).
- Measure only with the straightedge and the try-square; claim only what a rule and lens can see (±0.1 mm per reading).

### Emergency conditions (a repair is needed this week)
Forge-weld and file to fit; use a hand-hammered strap instead of rolled strip; patch wire by twisting salvaged wire (A09 Ch6 salvage) instead of drawing; use a salvaged flat surface (a machined engine block face, a cast iron table) as a plate and test with the blue test (Section 10) before relying on it; do not make a leadscrew; reuse a salvaged one and measure it.

### Last-resort conditions (no mill, no lathe, no iron to spare)
Cut stock from scrap with a chisel and hacksaw; hammer thin sheet from salvaged plate over a hardwood block; dress surfaces with a flat file and straightedge; make threads with a salvaged tap and die set; skip all precision claims and record what was done.

## 8. Drawings
- **A09-F16** Largest draft per pass against roll diameter for friction 0.2, 0.3 and 0.4, with the 8 mm and 2 mm marks (development/illustrations/A09/A09-F16-roll-bite-max-draft-vs-roll-diameter-20261204T020000Z.svg).
- **A09-F17** Model: roughness about the best plane against scraping cycles, three-plate cycle against two plates only (A09-F17-three-plate-scraping-model-20261204T020000Z.svg).
- **A09-F18** Time for a steel cube to come within 0.5 °C of room temperature against its size (A09-F18-thermal-soak-time-vs-cube-size-20261204T020000Z.svg).
- **A09-F19** Tilt hammer strokes per minute and blow energy against lift of a 100 kg head (A09-F19-tilt-hammer-strokes-and-blow-energy-20261204T020000Z.svg).
- Text drawings of the lathe and of the plate marking are in Original Part 25 (Chapter 1) style and §P3.15 (dimensioned sketches); not redrawn here.

## 9. Measurements and formulas (with worked examples)

### 9.1 Tilt hammer: energy, strokes per minute, draft per blow, anvil, power
Formulas (all SI): fall time t = √(2h/g); strokes per minute (lift time = fall time, ASSUMED) = 60/(2t); blow energy E = m g h; draft per blow Δh = η E/(σ_f A_c f); anvil efficiency η = M_a/(M_a + M_h); lift power at the shaft P = m g h n/(60 η_c).
- Fall time and strokes per minute for h = 0.05, 0.10, 0.15, 0.20, 0.30, 0.40 m: 0.101, 0.143, 0.175, 0.202, 0.247, 0.286 s and 297, 210, 172, 149, 121, 105 strokes per minute. Maximum lift for 100, 150, 200 strokes per minute: 0.441, 0.196, 0.110 m, with 433, 192 and 108 J for a 100 kg head (Figure F19). **The Original's "100–200 strokes per minute" for a 100 kg head holds only if lift falls from 0.44 m at 100 to 0.11 m at 200.**
- Worked example (100 kg head, lift 0.15 m): E = 100 × 9.81 × 0.15 = 147 J. Bar 25 mm square under a flat die 60 mm wide gives A_c = 25 × 60 mm² = 1,500 mm²; hot flow stress 60 MPa (low end) and f = 1.3 (ASSUMED): Δh = 0.909 × 147/(60 × 10⁶ × 1.5 × 10⁻³ × 1.3) = 1.14 mm per blow with a 10:1 anvil, 0.94 mm with 3:1. At 100 MPa the same blow gives 0.69 and 0.57 mm. Taking 5 mm off the thickness of the 25 mm bar at one spot needs about 4–5 blows at 1.14 mm each if the heat lasts, which matches the Original's use for "consolidating blooms and drawing bars" and supports the 50–150 kg range.
- Anvil: η = 0.50, 0.75, 0.833, 0.909, 0.952 for anvil to head ratio 1, 3, 5, 10, 20. The Original asks only for a "heavy iron block": choose at least ten times the head weight.
- Shaft power: 50 kg, 0.15 m, 150/min: 0.31 kW; 100 kg, 0.15 m, 150/min: 0.61 kW; 150 kg, 0.15 m, 150/min: 0.92 kW; 100 kg, 0.10 m, 200/min: 0.55 kW (cam efficiency 0.6, ASSUMED). A wheel with 60 % efficiency delivering 0.61 kW at 3 m head needs 35 L/s; at 2 m 52 L/s; at 5 m 21 L/s. Cam geometry: head lift = cam lift × R_head/r_cam, for example 0.08 × 1.2/0.4 = 0.24 m.
- Person-equivalents: 0.61 kW/0.075 kW = 8 people on a treadle, which is why the Original calls the hammer "workhorse" and why a head below 50 kg suits hand or treadle.

### 9.2 Rolling mill: bite, percent per pass, force and power, passes, heat
- **Bite limit.** Δh_max = R (1 − cos(atan μ)). For roll diameters 150, 200, 250 mm: μ 0.2 → 1.46, 1.94, 2.43 mm; μ 0.3 → 3.16, 4.22, 5.27 mm; μ 0.4 → 5.36, 7.15, 8.94 mm (Figure F16). Hot iron on dirty cast rolls is about 0.3 and often rises with a rough or grooved roll (ASSUMED; unverified).
- **Percent per pass.** For R = 100 mm and μ = 0.3 (Δh_max 4.22 mm): maximum % per pass for plate 5, 10, 20, 40 mm thick is 84, 42, 21, 10.5 %. The Original's "10–20 % per pass" is therefore safe for plates up to about 40 mm at 10 % and 21 mm at 20 %, and unsafe above that: a 40 mm plate at 20 % (8 mm) exceeds the bite for 200 mm rolls unless μ is 0.4 or the rolls are 250 mm or larger. Add the bite check to the Original.
- **Force and power (worked example).** Plate 60 mm wide, 20 → 17 mm (Δh 3 mm), R = 100 mm, plane-strain hot flow stress 100 MPa (range 50–150, ASSUMED), factor 1.2 (ASSUMED). Contact length L = √(R Δh) = 17.3 mm. Force F = 1.2 × 100 × 10⁶ × 0.060 × 0.0173 = 125 kN. Torque for both rolls = F L = 125 kN × 17.3 mm = 2,160 N·m. At 20, 30, 40 rpm: 4.5, 6.8, 9.1 kW; surface speeds 0.21, 0.31, 0.42 m/s. With 0.8 drive efficiency (ASSUMED) the 30 rpm case needs 8.5 kW at the wheel shaft: 721 L/s at 2 m, 480 L/s at 3 m or 288 L/s at 5 m head (wheel efficiency 0.6); about 113 people at 75 W. A pass of 2 mm (width 60 mm) needs 102 kN; a pass of 4 mm 144 kN (force is proportional to width and to the square root of the draft). Halving the width halves the force and power. The Original's statement "driven by water wheel gearing" is right and the mill belongs at Year 10 as the Original says; this shows what size of wheel is needed.
- **Passes.** n = ln(t_f/t_0)/ln(1 − r). Plate 20 → 5 mm: 14, 9, 7 passes at r = 10, 15, 20 %. Plate 20 → 10 mm: 7, 5, 4. Plate 10 → 3 mm: 12, 8, 6.
- **Heat.** Both-face air cooling (emissivity 0.8, convection 15 W/m²K, c = 650 J/kg·K, all ASSUMED): time for a plate to fall from 1,150 °C to 900 °C is 9.1, 13.7, 22.8, 45.6, 91.2, 182 s for 2, 3, 5, 10, 20, 40 mm. At 10 s per pass with return, that is 0, 1, 2, 4, 9, 18 passes per heat. The last stage of a 20 → 3 mm schedule uses 5–6 heats in total (Section 9.8); a 2–3 mm sheet cannot be rolled in single thickness without reheating after every pass, so sheet is rolled in packs (several sheets together, with clay wash) or hammered. The roll chills the surface further (not modelled).
- **Roll journals.** The 125 kN is shared by the two necks (62.5 kN each). With a 60 mm arm from the roll body to the bearing centre (ASSUMED) the bending moment is 3.75 kN·m and σ = 32 M/(π d³) (recalled formula) gives 306, 177, 75 and 38 MPa for necks of 50, 60, 80 and 100 mm; the bearing pressure on a square projected area (length equal to diameter) is 25.0, 17.4, 9.8 and 6.2 MPa. Cast iron in tension fails in the low hundreds of MPa and has flaws, so a 50 mm neck is out, a 60 mm neck marginal and an 80–100 mm neck is the planning size for a 200 mm roll at this load; the bearing pressure limit for babbitt was not checked against a source. Re-do with a real design.

### 9.3 Wire drawing: die sequence, draw stress, draws, hand-crank limit
- **Model (recalled/ASSUMED).** Work-hardening σ_f = K (ε + ε₀)ⁿ with K = 530 MPa, n = 0.26, ε₀ = 0.05 (annealed yield 243 MPa). Draw stress σ_d = σ_mean (1 + μ cot α) ln(A₀/A₁) with die semi-angle α = 6° and μ = 0.10 (tallow, ASSUMED): factor 1.95. Force F = σ_d A₁.
- **Die sequence, 22 % area reduction per draw (0.883 diameter ratio):** 6.00 → 5.30 → 4.68 → 4.13 → 3.65 → 3.22 → 2.85 → 2.51 → 2.22 → 1.96 → 1.73 → 1.53 → 1.35 → 1.19 → 1.05 → 0.93 mm. **Fifteen draws take 6 mm rod down to 1 mm**, as ln 36/ln(1/0.78) = 14.4 predicts.
- **Draw force:** 3,530, 3,524, 3,105, 2,630, 2,183, 1,791, 1,457, 1,178, 949, 761, 609, 486, 387, 308, 245 N (draws 1 to 15). Ratio of draw stress to exit strength 0.41–0.48 throughout, below the practical ceiling of about 0.7 (ASSUMED), so strength does not force the anneal; ductility does and is not modelled. The Original's "anneal after every 2–3 draws" is therefore a conservative ductility rule (cumulative area reduction between anneals 39 % to 53 %). Four anneals are needed for fifteen draws at one every three draws, three at one every four (63 % between anneals), two at one every five (71 %). The anneal energy per kilogram of wire to 700 °C is 0.41 MJ (cp 0.6 kJ/kg·K).
- **Hand-crank limit.** A person delivers about 150 N at a 0.40 m crank (75 W at 0.5 m/s). With a 0.10 m drum the pull is 150 × 0.40/0.10 = 600 N; with a further 2:1 gear 1,200 N. The first draw within 600 N is draw 12 (1.53 → 1.35 mm, 486 N); within 1,200 N it is draw 8 (2.51 → 2.22 mm, 1,178 N). The wire speed is 0.125 m/s; 100 m takes 13 min per draw. **So hand cranks suit wire below about 2.5 mm; rod above that needs a water wheel, a capstan or a lever draw bench.** The Original says "hand-cranked drum or water-powered draw bench", which agrees but does not give a threshold.
- **Break check.** The exit wire (proxy strength × area) breaks at 8,536 N at draw 1 against a draw force of 3,530 N, at 5,609 N against 2,630 N at draw 4, 2,471 against 1,178 at draw 8, 1,014 against 486 at draw 12 and 509 against 245 at draw 15; the margin is 2.1 to 2.4 throughout. A test by hanging weights on a sample wire gives a real strength for the batch (Section 10).

### 9.4 Flat surfaces: three-plate scraping model
- **Spot density.** Spot spacing pitch = 25/√N millimetres: N = 10, 12, 15, 20, 25 give 7.9, 7.2, 6.5, 5.6, 5.0 mm, and on a 300 × 300 mm plate about 1,440, 1,728, 2,160, 2,880 and 3,600 spots. The Original has 10–20 in Part 5.2 (general), 25+ (fine) and 12–15 (workshop), 20+ (gauging) in R7.2; those four statements overlap but disagree at 20. Use 12–15 for workshop plates and 20 or more for gauging plates as in R7.2 (C-A09-31).
- **Model (toy; simplified).** Each plate is a 24 × 24 height grid, with smooth random low-order warp of about 12 µm rms and 1 µm roughness; the marking compound shows points within 3 µm of the rest plane as spots; each marked spot loses 1.5 µm per bite; mirror flip effects are ignored. The cycle is A–B (scrape both), C on A (scrape C), C on B (scrape B), A on B (scrape A) as in R7.2.
- **Result (seed 3; Figure F17).** The three-plate cycle takes the plates from 12.7, 3.4, 4.5 µm rms to 2.1, 1.9, 1.7 µm at cycle 20 and 0.56 µm at cycle 40; the floor is about 0.57 µm (set by the 3 µm spot band and 1.5 µm bite in the model). Two plates only: the mismatch between them falls to 0.88 µm but each plate stays at 6.0 µm rms. Three seeds: the three-plate cycle reaches below 2 µm rms in 21, 32, 28 cycles and below 1 µm in 26, 38, 34 cycles, starting from 12.7, 8.2, 10.1 µm rms; two plates only leave 6.0, 3.9, 4.8 µm. A cycle has four scraping steps, so the first below-1 µm plate set takes 100–150 marking steps.
- **Reading the model.** It shows the logic of R7.1 (two plates match without being flat; three do not) and the order of magnitude of the work. It is not a prediction of real hours; the real number depends on the scraper, the compound film, plate stiffness and how many spots a stroke covers. Measure the first plate set and replace the model numbers.
- **Scraping workload planning.** Each marked spot gets one bite per step; at N = 15 per 25 mm square a 300 mm plate has 2,160 spots; with a bite removing 1.5 µm and a starting error of 12 µm a spot may need up to 8 bites. The first set takes days (the Original says so); time one plate and extrapolate.

### 9.5 Temperature: expansion and soaking
- **Expansion.** 11.7 × 10⁻⁶ per kelvin gives 0.00117 mm per 100 mm per °C: 0.0117 mm per 100 mm per 10 °C (Original: 0.012; right) and 0.0234 mm for the Original's 5 °C versus 25 °C example (Original: about 0.024). Cast iron (10.5 × 10⁻⁶) gives 0.0105 mm per 100 mm per 10 °C. A 300 mm straightedge with a 1 °C top-to-bottom gradient bows 0.0044 mm (30 mm deep section).
- **Soak time.** For a cube, τ = ρ c V/(h A) with h = 8 W/m²K (still air, ASSUMED) and c = 470 J/kg·K. Time for a 5 °C offset to fall to 0.5 °C is τ ln 10: 10, 25, 50, 100, 200 mm cube: 29.5, 73.7, 147.5, 295, 590 min; to 0.1 °C τ ln 50: 50, 125, 251, 501, 1,002 min. The Biot number is 0.0003–0.005, so the lumped model is valid. A 300 × 300 × 30 mm cast-iron plate has τ = 112 min and needs 259 min. **The Original's "equalise for an hour" suits parts up to about 25 mm and is too short for plates and gauges of 50 mm and above** (Figure F18; C-A09-28). Moving air, a bench of iron or a damp cloth change h; measure with a mercury or a salvaged thermometer if one exists.
- **Hand heat.** A 25 mm steel cube held with a 33 °C hand against 20 °C air (contact h = 100 W/m²K on one face, ASSUMED) rises by about 0.8, 3.6, 6.2 °C bulk after 1, 5, 10 minutes: 1.0, 4.2, 7.3 µm growth on a 100 mm dimension. The Original's warning is right in kind and the numbers say how long a hold matters; a 10-minute hold needs 81 min to recover to 0.5 °C.

### 9.6 Lathe acceptance: tolerance consistency and small errors
- **Tail offset and taper.** Offsetting the tailstock sideways by d between centres on a bar of length L_b makes a diametral taper 2 d l/L_b over length l. For limit 0.02 mm over 200 mm on a bar 300 mm between centres the allowed offset is 15 µm; for a 500 mm bar 25 µm; for a 700 mm bar and 300 mm cut 23 µm. These are the practical numbers for R8 test 7.
- **Consistency of tests 6 and 7.** R8 test 6 allows 0.02 mm radial change per 300 mm of a bar held in the chuck. Over 200 mm that is 0.0133 mm on the radius, 0.0267 mm on the diameter: more than the 0.02 mm of test 7. A lathe passing test 6 at the limit would fail test 7 when turning in the chuck. To give 0.02 mm diametral over 200 mm, test 6 must read 0.015 mm per 300 mm (C-A09-29). Test 6 applies to chuck work; test 7 applies between centres. The two are linked through the headstock alignment.
- **Tool height error.** For a tool tip off the axis by e on a bar of radius r the cut radius is bigger by e²/(2r): e = 0.2 mm, r = 12.5 mm gives 0.0016 mm; e = 0.5 mm, r = 12.5 mm 0.010 mm (0.020 mm on the diameter); e = 1.0 mm 0.040 mm; e = 0.5 mm at r = 5 mm 0.025 mm; at r = 2 mm 0.0625 mm (0.125 mm on diameter). Set the tool tip at the centre height with a scribe to the tailstock centre; the error matters most on small diameters.
- **Squareness and slope.** Cross-slide squareness 0.03 mm per 100 mm is 62 arc-seconds (0.3 mrad); on a 100 mm face it leaves a dish or cone of 0.015 mm per 50 mm radius (0.03 mm on 100 mm). Bed twist 0.05 mm per 300 mm is 34 arc-seconds (167 µrad); 0.02 mm per 300 mm is 14 arc-seconds (67 µrad).
- **Level resolution.** To show 167 µrad as a 0.25 mm bubble shift a vial of radius 1.5 m is needed; a water level read to ±0.25 mm on a 1 m baseline resolves 250 µrad. Reverse the level on the bed and take half the difference of the two readings to cancel the level's own error (formula only; unverified for the vials a community can make).
- **Facing test.** A face that is slightly concave (≤ 0.02 mm) and never convex is the right result (Original R8 test 8); convexity points to a slide or headstock error that wears the work away from the centre.

### 9.7 Leadscrew sheet and correction by change gears
- **Fit, not eyeballing.** Take the R9 example table (cumulative error 0, +0.03, +0.08, +0.07 mm at 0, 10, 20, 30 turns of 3 mm). A straight-line fit gives a slope of 0.0026 mm per turn (867 ppm of the pitch), intercept 0.006 mm, residuals −0.006, −0.002, +0.022, −0.014 mm. Extrapolated to 100 turns (300 mm) that is 0.26 mm, against the acceptance of 0.10 mm (general) or 0.03 mm (precision). The example row at 20 turns alone (0.08 mm in 60 mm) is 0.40 mm per 300 mm, four times the acceptance. The Original uses the example to show how to fill the table, not as a passing screw; add that remark (C-A09-30).
- **Resolution.** Reading the carriage against a rule with a lens at ±0.1 mm gives ±0.14 mm on a difference; it cannot see 0.03 mm. A lever indicator at 0.01 mm is needed. Acceptance in ppm: 0.10/300 = 333 ppm (general), 0.03/300 = 100 ppm (precision).
- **Effect on threads.** A screw pitch error of 333 ppm over a 25 mm engagement of a 1.5 mm thread is 0.0083 mm, below the fit allowance of coarse work, so such a screw gives usable threads.
- **Change-gear correction.** A progressive error of +333 ppm is cancelled by a ratio of 1.000333. One tooth on a 60-tooth gear changes the ratio 1.67 % (16,667 ppm), far too coarse. A search over compound pairs with 20–127 teeth gives 33/79 × 91/38 = 1.0003331 (0.19 ppm error), 39/38 × 77/79, 66/79 × 91/76 and 78/76 × 77/79 equally; no single pair gets nearer than 7,600 ppm. These tooth counts must be cut with the dividing methods (§P2.12) and checked against the real error. Gears of 79 and 91 teeth are odd and costly; the practical choice is usually to live within the acceptance or to fit a correction bar (Original R9, marked [CHECK]).

### 9.8 Worked check of a whole job: 3 mm sheet from 20 mm plate
20 → 3 mm at 15 % per pass is ln(0.15)/ln(0.85) = 11.7, so 12 passes (thickness 17.0, 14.5, 12.3, 10.4, 8.9, 7.5, 6.4, 5.5, 4.6, 3.9, 3.4, 2.8 mm). The script's rule is: reheat when a 10 s pass would run past the 1,150 → 900 °C window of the plate at the start of the pass. It gives 6 heats. The roll force at 60 mm width at a 3 mm draft is 125 kN, and 2 mm needs 102 kN. A single day's work for a team of four at a water wheel of 8.5 kW is realistic; with a wheel of 1 kW it is not (Section 9.2).

## 10. Inspection and tests
- **Hammer:** count strokes per minute against the lift height (Figure F19). Measure the draft per blow on a marked bar and compare with Section 9.1. Check the anvil by dropping a hard ball from 1 m: a bounce under 60 % of the drop suggests a loose anvil.
- **Rolls:** measure bar thickness before and after a pass with calipers; the draft must stay below Δh_max. Weigh the bar before and after to check no scale is trapped. Check the roll gap at both ends.
- **Wire:** measure with a micrometer or a calibrated wire gauge; hang weights on a sample to a break and compare with the model's proxy strength (Section 9.3). Bend a sample 90° and back; cracking means anneal now.
- **Plates (the blue test):** the spots per 25 mm square from R7, counted with a lens; the spots must be even, with no large bare patches; the straightedge with a feeler or a light slit shows no light at 0.02 mm.
- **Lathe:** R8 tests 1–11 in order, with C-A09-29. Keep the instrument calibration in the log.
- **Leadscrew:** R9 with a lever indicator; fit a line, record slope and residual, compare with 333 and 100 ppm.
- **Temperature:** record room temperature and the time parts have rested before any precision measurement; do not measure parts within 30 min of handling.

## 11. Failure modes
| Failure | Cause | Result | Control |
|---|---|---|---|
| Hammer head loose on helve | Wedge and key worked loose | Head thrown | Check wedges before each shift; oak; stand clear |
| Hammer misses anvil | Wear in pivot or cam | Cracked anvil, glancing blows | Check the pivot clearance; guide |
| Rolls refuse the bite | Draft above Δh_max or low μ | Bar slips and stalls | Reduce draft, roughen rolls, bevel the bar end |
| Mill stalls | Draft or width too large for the wheel | Wheel stops, gear damage | Narrower stock, lighter pass; check power (Section 9.2) |
| Roll cracks | Quenching by water, overload | Pieces thrown | Preheat, cooling slow, shield, no water on hot rolls |
| Plate cools during rolling | Thin section, slow pass | Stalls or cracks | Pack rolling, fewer passes per heat, reheat |
| Wire snaps | Reduction too large or not annealed | Lost wire, die damage | Smaller draw, anneal, check the strength |
| Die cracks or wears | Hole not hardened, abrasive scale | Wire oversize or scored | Clean rod, polish die, replace hole |
| Plates match without flat | Only two plates scraped | Convex/concave pair | Use the three-plate cycle |
| Plates distorted by temperature | Handled hot, bench warm | False spot pattern | Equalise (Section 9.5); stable room |
| Taper in long cut | Tailstock offset or headstock axis | Out-of-size work | R8 tests 6 and 7 with the new limits |
| Leadscrew gives wrong pitch | Progressive error | Threads wrong over length | R9 fit, change gear correction, or a new screw |

## 12. Troubleshooting
| Symptom | Likely cause | Response |
|---|---|---|
| Bar slips in the rolls | μ too low or Δh too large | Reduce draft; roughen roll surface; thinner pass |
| Strip comes out wavy | Roll bending or gap uneven | True the rolls; reduce width or draft |
| Wire shows cracks | No anneal | Anneal now; reduce draw to 15 % |
| Wire pull heavy and jerky | Dry or rough die | Re-lubricate; polish the hole |
| Spots even but plate not flat to a straightedge | Only two plates used | Run the full cycle (R7.2) |
| Spots at edges only | Edge-heavy scraping | Relieve edges; scrape the centre |
| Plate rocks on three points | Warped plate | Re-scrape against the master set |
| Taper in the turned bar | Tailstock offset | Shift by the allowed offset (Section 9.6) |
| Small-diameter bar oversize | Tool height error | Set the tip on the centre line |
| Threads accumulate pitch error | Leadscrew progressive error | R9 fit; compound gears or accept |

## 13. Maintenance
Oil rolls, plates and gauges after use; keep the master plate covered. Check roll bearings and babbitt (Original R15) after each campaign. Re-harden and re-polish draw plate holes; keep the hole numbers. Re-true rolls when the surface is damaged. Check the scraper edge hourly. Log every adjustment, calibration and test.

## 14. Resource use
Labour: a tilt hammer needs two people; a mill four to six plus a stoker; hand drawing of wire one to two persons per bench; scraping a set of plates is days to weeks of skilled time. Fuel: wire anneals are small (0.41 MJ per kg), reheating plate for rolling dominates (heats per plate, Section 9.2). Water: a 3 m head and 480 L/s for the 8.5 kW example; 35 L/s for the hammer. Material: draw plate steel and cast iron for rolls are each a few tens of kilograms; scrap iron is a possible source.

## 15. Environmental limits and context
Central Alberta winters: damp rolls and plates rust, frozen water wheels stop the mill, cold iron is brittle, and a shop at −10 °C cannot do precision work; warm the shop to a stable temperature and wait for parts to equalise (Section 9.5). Hot rolling and forging cools faster in wind; shelter the work. Spring thaw floods undermine a hammer foundation; build on a drained base. Do not expect the lathe tests of R8 to hold after a hard frost; repeat them in the spring.

## 16. Risks
Hammers: crushing, flying scale and head throw-off. Rolls: pinching, flying hot stock and a 100 kN force. Wire: whipping on a break. Hot work: burns, eye injury, CO from the forge (A09 Ch1A). Scrapers: cuts and eye injury. Lathe: entanglement, thrown chuck keys. Grindstones: burst, see Original R14. The checks above are calculations only; no procedure here is specialist-reviewed.

## 17. Cross-references
A04 (charcoal, forge welding, heat treatment, pigments, glass); A05 (mechanisms, gearing, water power); A07 (clocks, pendulum timing, dividing); A09 Ch1A (gas and CO), Ch2A (steel and cast iron routes), Ch2B (foundry: castings of plates, anvils and rolls), Ch6 (salvage; not yet written); Vol05 Ch1 and Ch4 (water wheel and gearing); Original Vol09 Ch2 Parts 4 and 5, R7, R8, R9, R14, R15, R20, §P2.9–P2.12, §P3.8–P3.10, §P3.15. The next Ch2 increments (Parts 6–11; R10–R25: machine tools, threads, gauges, bearings, gears, springs, quality control) are not yet written.

## 18. Sources and verification status
- Original Vol09 Ch2 Parts 4 and 5 and R7, R8, R9 (archive copy), read 2026-12-04.
- Recalled and unverified here: steel density 7,850 kg/m³ and specific heat 470 J/kg·K; hot-iron specific heat 650 J/kg·K; expansion 11.7 × 10⁻⁶ and 10.5 × 10⁻⁶ per kelvin; Stefan–Boltzmann constant 5.67 × 10⁻⁸; the work-hardening constants K = 530 MPa, n = 0.26, ε₀ = 0.05; the hot flow stress range 50–150 MPa; the bending formula for the roll neck. No outside page was fetched this run, so nothing is labelled Source-supported.
- Assumed: lift time equal to fall time, friction f = 1.3 and μ values, cam efficiency 0.6, wheel efficiency 0.6, drive efficiency 0.8, still-air h = 8 W/m²K, forced rolling-plate emissivity 0.8 and convection 15 W/m²K, 10 s per pass, human power 75 W (150 N at 0.5 m/s), die semi-angle 6°, tallow friction 0.10, 22 % draws, vial and marking-film numbers, and every parameter in the scraping model (30 µm warp amplitude, 3 µm band, 1.5 µm bite, 24 × 24 grid).
- Bugs found and fixed while writing: a format-string error twice stopped the script (literal "%"); the first scraping model removed only the top 30 % of points and never converged (flat plateau), so it was rewritten with a spot band and fixed bite; a mislabelled scraping step scraped plate A instead of C; a function was called before it was defined in the heats check. These are recorded so the model is not mistaken for a first-attempt result. Hand checks: 100 × 9.81 × 0.15 = 147.2 J; 0.909 × 147.2/(60 × 10⁶ × 1.5 × 10⁻³ × 1.3) = 1.14 mm; 100 × (1 − cos(atan 0.3)) = 4.22 mm; 1.2 × 100 × 10⁶ × 0.06 × 0.0173 = 125 kN; 125 kN × 0.0173 m = 2.16 kN·m; 2.16 kN·m × 3.14 rad/s = 6.8 kW; 160 MPa × 22.06 mm² = 3.53 kN; 0.0117 mm per 100 mm per 10 °C.
- Not checked: any hammer, mill, plate, die or lathe; real roll friction, flow stress or cooling; wire strength; the scraping model against real plates; a second-person re-run of the script; specialist review of the hot-work, roll and wire-drawing procedures.

Verification label: **Draft**. Calculation-checked by the author only. Not specialist-reviewed. Not physically tested.

Proposed corrections (additive, in registers/CORRECTION-REGISTER.md): C-A09-25 (Part 4.1 strokes per minute and the missing energy numbers), C-A09-26 (Part 4.2 add the bite check and the force and power), C-A09-27 (Part 4.3 anneal rule is conservative; hand crank threshold), C-A09-28 (Part 5.5 soak time), C-A09-29 (R8 tests 6 and 7 inconsistent), C-A09-30 (R9 example row and instrument resolution), C-A09-31 (Part 5.2 and R7.2 spot-count overlap).
