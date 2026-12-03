# D10 Ch1 — Mass, weighing and density: the equal-arm balance, weights from water, air buoyancy and density by weighing

Additive draft, UTC 2026-12-04. Volume D10 (working title "Advanced scientific instrumentation and research"; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D10_mass_calc.py, output D10_mass_calc.out.txt). No balance has been built or tested for this text. Water-density and air-density equations were read from secondary web pages on 2026-12-04 (section 19).
Scope: measuring mass and density well enough to support chemistry (D02), pharmacy and sterilization records (D03), metallurgy and ore assay (D01), seed work (D06) and trade. No weapon, explosive or toxin content is given or intended.
Cross-references: A04 measurement and layout gauges (length standard, straightedge); A07 standards (unit system); D05 Ch1 (tolerance, vernier, hand-made micrometer, three-plate flat, thermal growth: the cube and knife-edge work here depends on them); D01 Ch1 (SG test of ore, section on streak/magnet/SG); D02 Ch1 (lye density table, batch arithmetic); D03 Ch1 (paper log); D06 Ch1 (moisture by oven-drying needs 0.01 g class weighing).

## 1. Purpose
Give a workshop or clinic a way to (a) build a balance whose sensitivity it can compute and test, (b) make a set of reference masses from nothing but water, a measured vessel and a thermometer, (c) know when air buoyancy matters and correct for it, (d) find density and specific gravity of solids and liquids by weighing, (e) keep a weighing log that shows drift and mistakes.

## 2. Principles
1. A balance compares two torques about a pivot. With equal arms, equal masses balance whatever gravity is, so the instrument needs no spring and does not drift with temperature the way a spring does.
2. Sensitivity is a design choice: the beam's centre of gravity sits a small distance d below the pivot. The smaller d and the longer the arms L, the larger the pointer deflection per unit mass difference, but the slower the beam swings (section 8.1).
3. Mass is what the weights share with the object; weight in air is not mass. A balance sets the product (mass x (1 − air density/body density)) equal on the two sides, so a light bulky object reads low (section 8.3).
4. Water is the portable mass standard: its density is known as a function of temperature for pure water (the equation's stated accuracy was not checked here), so a vessel of measured volume yields a known mass (section 8.4). The result is only as good as the volume, and volume goes as the cube of length, so a length error is tripled (section 8.4).
5. Check every weighing method with a second one (substitution, double weighing, water test).
6. Resolution is not accuracy. A pointer that moves 5 mm per 0.1 g does not mean the weights are right to 0.1 g.

## 3. Prerequisites
Smithing or file work for knife-edges (D01, D05); a measuring and marking kit (A04); the arithmetic below; a thermometer with 1 °C resolution (a liquid thermometer is out of scope; see proposed Ch2) and a clock.

## 4. Materials
Hard steel or hard-wood-to-iron knife-edge material (a hardened file, a sharpened and hardened chisel or a tempered saw blade piece); flat hard bearing plates (hardened scrap, quartz or glass if available); straight, stiff beam stock (hardwood, brass or iron strip); wire or fine thread; pans; clean water; a stable, vibration-free table; a draught shield (box with a glass or clear-film window); tallow-free dry hands or tweezers for weights; a cube-shaped or cylindrical vessel with accurately measured inside dimensions.

## 5. Condition tiers
- **Standard**: knife-edge beam balance with a pointer and scale, a weight set cross-checked to 1 part in 1000 or better, draught shield, weighing log, temperature record.
- **Resource-constrained**: beam with pin pivots on hardened plates, thread-hung pans, weights made from water and then trimmed (section 9.4).
- **Emergency**: a steelyard (one pan, sliding counterweight; section 8.6) or a plank-and-fulcrum with known sand bags; resolution of about 1 % and no better.
- **Last resort**: compare to a volume of water (a container of measured inside volume filled with water holds a computable mass (section 8.4), with error set by how well its volume is known) and count items against it.

## 6. Method in one page
1. Build the beam and pivot (section 9). Choose L, beam mass, d from section 8.1 so the pointer moves about 5 mm per 0.1 g (example in section 8.1).
2. Check the arms are equal by double weighing (section 8.2). If not equal, use the square-root rule instead of correcting the beam.
3. Make or trim the weights against a water cube (section 8.4), then check them against each other in sums (1 + 2 + 2 + 5 ... as in section 9.4).
4. Record air temperature, pressure (if known) and humidity; apply the buoyancy correction when the object is light and bulky (section 8.3, Table 2, figure D10-F01).
5. For density, weigh the object in air and then hung in water (section 8.5). Record water temperature.
6. Log every weighing (section 12). Re-check zero before each series.

## 7. Water density (Table 1)
Pure air-free water, Tanaka equation (section 8.4), kg/m3:

| T, °C | density | T, °C | density |
|---|---|---|---|
| 0 | 999.843 | 25 | 997.047 |
| 4 | 999.975 | 30 | 995.649 |
| 10 | 999.703 | 35 | 994.033 |
| 15 | 999.103 | 40 | 992.215 |
| 20 | 998.207 | | |

Source: computed by review/calc/D10_mass_calc.py from the published constants; the 1 °C value (999.9017) was matched to a secondary table. Dissolved air lowers density by roughly 2 to 3 parts in 10^6 (unverified here); dissolved salts raise it (sea water about 1025 kg/m3, not a standard here). Tap or well water is not pure; the correction for ordinary drinking water is usually below 1 part in 1000 but not zero, so distilled or boiled-and-cooled clean rain water is preferred (D02 for distilling).

## 8. Formulas, worked examples and tables

### 8.1 Balance sensitivity
For a beam with three knife-edges in a straight line (pivot, two pan edges at the same height as the pivot), arm length L (pivot to pan edge), beam mass Mb and centre of gravity d below the pivot, an unbalanced mass difference dm tilts the beam through angle θ:
 tan θ = dm · L / (Mb · d)
Load drops out in the ideal case. In a real balance the pan edges sag below the pivot under load, so sensitivity falls as load rises: keep the pan edges level with or very slightly above the pivot and test (section 11).
Worked example: L = 150 mm, Mb = 200 g, d = 3 mm. For dm = 0.1 g: tan θ = 0.1 × 150 / (200 × 3) = 0.025, θ = 1.43°; a pointer 200 mm long moves 200 × 0.025 = 5.0 mm. For dm = 1 g, θ = 14.0° (the small-angle formula is no longer reliable; keep to dm below about 0.3 g).
Table of pointer travel for 0.1 g (L 150 mm, Mb 200 g, pointer 200 mm): d = 1 mm, 15.0 mm; d = 3 mm, 5.0 mm; d = 10 mm, 1.5 mm. Smaller d gives larger travel but also longer swing period and a beam that can flip over if the load pushes the centre of gravity above the pivot. Adjust d with a sliding bob on a threaded rod above the pivot.

### 8.2 Equal-arm test and double weighing
Put object A in the left pan and weigh with weights giving m1. Swap pans and weigh to give m2. The object mass is
 m = √(m1 · m2)
and the arm ratio is m1/m2. Example: m1 = 100.00 g, m2 = 100.20 g, arm ratio 0.99800, m = 100.1000 g; the arithmetic mean is also 100.1000 g (difference 0.00005 g). For ratios near 1 the arithmetic mean is adequate. Always correct by double weighing instead of filing the beam.

### 8.3 Air buoyancy
With reference weights of density ρr (about 8000 kg/m3 for steel or brass, which is the conventional value; actual brass is about 8400 to 8700) and an object of density ρo in air of density ρa:
 m_true = m_reading · (1 − ρa/ρr) / (1 − ρa/ρo)
Air density (simplified CIPM form; p in hPa, t in °C, h in % relative humidity):
 ρa = (0.34848 p − 0.009 h e^(0.061 t)) / (273.15 + t) kg/m3
Table 2 (script output; the NPL note form differs by under 0.001 kg/m3 near 20 °C, and by 0.014 at −20 °C, so do not use either below about 0 °C without a check):
| p, hPa | t, °C | h, % | ρa, kg/m3 |
|---|---|---|---|
| 1013.25 | 20 | 50 | 1.1993 |
| 900 | 20 | 50 | 1.0647 |
| 1013.25 | 30 | 80 | 1.1500 |
| 930 | 15 | 60 | 1.1200 |
| 880 | 5 | 40 | 1.1008 |
Correction factors at 1.1993 kg/m3 with an 8000 kg/m3 set (error on 1000 g reading):
| object | density | factor | error per 1000 g |
|---|---|---|---|
| water | 998.2 | 1.001053 | +1.05 g |
| wood | 600 | 1.001853 | +1.85 g |
| grain | 800 | 1.001351 | +1.35 g |
| iron | 7870 | 1.000002 | +0.00 g |
| lead | 11340 | 0.999956 | −0.04 g |
Worked example: a vessel of water reading 1000.00 g on a brass-weight balance is 1000 × 1.001053 = 1001.05 g true. In the foothills at 880 hPa, 5 °C, 40 %, the water factor is 1.000966, so altitude changes the correction by about 0.09 g per kg; ignore it for work to 1 % and apply it for work to 0.1 %. Figure D10-F01 plots the same curve. Dense objects (metals) need no correction; the correction only matters for water, wood, grain, powders and bulk goods.

### 8.4 Mass from water: weights without weights
A vessel of known inside volume V (m3) filled with water at temperature T holds m = V · ρw(T). Water density, Tanaka et al. (2001), valid 0 to 40 °C:
 ρw = a5 · [1 − (T + a1)² (T + a2) / (a3 (T + a4))]
 a1 = −3.983035 °C, a2 = 301.797 °C, a3 = 522528.9 °C², a4 = 69.34881 °C, a5 = 999.974950 kg/m3.
Worked example: an inside cube 100.0 mm on each side has V = 1.000 × 10^-3 m3 = 1000 mL and holds 998.21 g at 20 °C (999.10 g at 15 °C, 997.05 g at 25 °C). A 50.0 mm cube holds 124.78 g at 20 °C. Length error is tripled: an inside side length wrong by 0.1 mm gives a volume wrong by 3 × 0.1/100 = 0.30 % on the 100 mm cube and 0.60 % on the 50 mm cube. So measure sides with the D05 micrometer or at least a vernier to 0.05 mm, at several positions, and take the mean. Fill to a flat brim (a glass plate slid across the top), weigh with the balance zeroed, and use the water-cube method to trim a weight set to about 0.3 % overall; a plastic or ceramic vessel that swells with water is unsuitable. Never use a vessel whose walls bow under the water load; check with a straightedge (A04) full and empty.
Temperature: 1000 mL of water weighs 999.97 g at 5 °C and 994.03 g at 35 °C, a 0.6 % spread. Always record the water temperature.

### 8.5 Density by weighing in water (hydrostatic weighing)
Hang the object from a thin thread into a beaker of water so that it is fully submerged, not touching the sides, with no clinging bubbles (a drop of soap in the water helps; D02). With apparent masses ma (in air) and mw (in water):
 ρo = ma · ρw / (ma − mw); SG = ρo/ρw
Worked examples (T = 20 °C): ma = 100.0 g, mw = 87.3 g gives ρ = 7859.9 kg/m3 (SG 7.874); ma = 250.0 g, mw = 215.0 g gives 7130.0 kg/m3 (SG 7.143); ma = 100.0 g, mw = 12.6 g gives 1142.1 kg/m3 (SG 1.144). Sensitivity: an error of 0.1 g in mw in the first example moves the result across 7798.5 to 7922.3 kg/m3 (about ±0.8 %), so large samples and a good balance beat careful arithmetic. The thread's own buoyancy and meniscus pull add small errors (untreated here; use a thin thread and subtract its measured effect). Air buoyancy is usually small compared with these errors (section 8.3).
Mixtures: for an alloy or mix of two components A and B with volume additivity, mass fraction of A is wA = ρA (ρ − ρB) / (ρ (ρA − ρB)). Example (illustrative values copper 8960 and tin 7290 kg/m3, mix density 8700): wA = 0.8695. Real alloys are not strictly volume-additive and the example numbers are for the arithmetic only, not a recommended assay. Hollow or porous objects and voids give wrong answers.

### 8.6 Steelyard (emergency tier)
Load W hangs at a distance a from the fulcrum; a counterweight P slides on the long arm to distance b: b = W · a / P. With a = 50 mm and P = 1.0 kg, W = 1 kg needs b = 50 mm, 5 kg 250 mm, 10 kg 500 mm, 20 kg 1000 mm (graduations are evenly spaced at a/P = 50 mm per kg). A 1 mm error in locating the counterweight is 20 g. The beam's own weight shifts the zero: mark the empty balance point as zero and graduate from it.

## 9. Tools and how to make them
### 9.1 Knife-edges and bearing plates
Shape a hard steel strip to a symmetric wedge of about 90° included angle and a straight edge; harden and temper per D01 (check that D01 covers edge tools; otherwise treat the heat treatment as unverified). Keep the edge straight to better than the target resolution. The bearing plate must be harder than the edge or at least flat and smooth; a worn edge or a dusty plate is the chief source of non-repeating readings (section 13).
### 9.2 Beam
Straight stock, drilled or notched to carry three edges in a line: use a straightedge (A04) and a thread-and-eye-of-the-needle sight to line them up. Mount the pointer at right angles to the beam. Test: with equal pan loads of any size within the working range the pointer should return to the same rest position.
### 9.3 Pans, stirrups and shield
Hang pans from stirrups that sit on the edges with a single contact line so the pan load always acts at the same point on the arm. A box with a window around the beam keeps out draughts; air currents of 0.1 m/s can disturb the reading at the 0.1 g level (unverified here, test it).
### 9.4 Weight set
Make masses in a 1, 1, 2, 5 series (or 1, 2, 2, 5 with a rider) and compare them in sums: 1 + 1 against 2, 2 + 1 + 1 against 2 + 2, etc. Set one master mass from the water cube (section 8.4) and derive the rest by halving and doubling comparisons on the balance. Trim by filing a small flat on non-bearing faces. Keep weights in a lined box and handle only with tweezers, because skin oil changes mass by tenths of a milligram (unverified).

## 10. Steps (to be tried and corrected)
1. Build and level the balance; dry-run the pointer test.
2. Check the three edges are in line; adjust the sliding bob for the section 8.1 sensitivity.
3. Perform double weighing (section 8.2) with two objects of different mass; if the arm ratio differs from 1 by more than the working tolerance, rework the beam.
4. Measure the water vessel, fill, weigh, calculate the master weight.
5. Build the rest of the set by comparisons; record each trim.
6. Weigh test objects of known mass from two methods (e.g. a pure water-filled vessel and the weight set) and compare.
7. Start the weighing log (section 12).

## 11. Inspection and tests
- **Zero**: unloaded pointer rest position; record before and after every series.
- **Repeatability**: ten weighings of the same object; the spread (range) is the resolution limit actually achieved.
- **Sensitivity at load**: measure pointer travel for 0.1 g at no load, half load and full load; if it falls by more than 30 % the pan edges sag too low.
- **Linearity of the weight set**: sums compared with single weights (section 9.4).
- **Water check**: weigh the water cube and compare to section 8.4 within the volume tolerance.
Acceptance targets are the maker's own and should be written in the log; none here is externally verified.

## 12. Weighing log (print and copy)
Date | operator | balance ID | zero before | zero after | air T / p / RH (if known) | object | density used for buoyancy | reading | corrections | result | check method | notes
Keep a log of master-weight comparisons separately; a master weight that has changed is a finding.

## 13. Failure modes and troubleshooting
| Symptom | Likely cause | Check or fix |
|---|---|---|
| Pointer does not return to same place | dirty or chipped edge or plate | clean, re-dress the edge; test with a smaller load |
| Sensitivity falls with load | pan edges below pivot line | raise pan edges, re-test (section 8.1) |
| Very slow swings, hard to read | d too small | lower the bob; accept less sensitivity |
| Balance flips over | centre of gravity above pivot | lower the bob; reduce load |
| Readings drift through the day | draughts, temperature gradient or beam warping | enclose, equalize, replace beam |
| Water mass differs from section 8.4 | wrong volume, T, dirty or flexing vessel | re-measure sides, record T, check straightness |
| Object reading low for its size | air buoyancy of a light bulky object | apply section 8.3 |
| Density result too low | trapped bubbles on the object | wet with soap solution, tap, re-weigh |

## 14. Maintenance
Wipe edges with a dry cloth, keep them off the plates when the balance is not in use (a lifting arrest), store in a dry sealed case, protect from rust (light tallow film on edges only when stored, wiped off before use), re-check zero and arm equality monthly, re-trim a weight set annually or after any drop.

## 15. Resource use and environment
Small steel, wood and water quantities. Limits: draughts, vibration (heavy machinery, traffic) and large temperature swings (beam length changes by about 12 × 10^-6 per °C for steel, an equal-arm balance cancels equal changes in both arms but not gradients; the figure is a general engineering value, not read from a source this run). Cold: water below 4 °C near freezing and ice may crack vessels. At altitude, apply the buoyancy correction using local pressure (Table 2).

## 16. Risks
Hardening and tempering burn and eye risks (D01 safety). Water test: clean water only; no toxic or caustic liquids (lye from D02) for density work without the D02 hazard section. Dropped weights can injure feet. No other hazard specific to this chapter.

## 17. Cross-references
A04, A07, D01, D02, D03, D05, D06 as in the header. Proposed Ch2 would cover temperature measurement and thermometers (fixed points, ice and boiling water with altitude); this chapter does not cover them.

## 18. Substitutions and proposed later chapters
Substitutions: knife-edges from a tempered file corner; plates from a polished hard stone; weights from standard coins or water volumes (coin mass drifts with wear and is not a standard here). Proposed chapters (not approved): temperature and thermometers; time and clocks (A07 link); length and volume standards (D05 link); microscope and lens making; spectroscopy and flame tests (no hazardous synthesis); pH and titration (D02 link); photography and recording; measurement uncertainty and record keeping; field science methods (soil, water, weather). The volume scope is unreconciled.

## 19. Sources and verification status
Read on 2026-12-04 (search excerpts only; full texts not read):
- Tanaka et al. (2001) constants a1 to a5 confirmed on two secondary pages (warsa.de water tutorial; axotek.me density table); the 1 °C value 999.9017 kg/m3 matched; other table values are computed. The original paper (Metrologia 38, 301) was not read. NIST Jones and Harris (J. Res. NIST 97, 335, 1992) appeared in results but was not read.
- Simplified CIPM air-density form read on isobudgets.com (excerpt) and an NPL INSTMC note (excerpt); NIST SOP 2 appeared in results and was not read. The 0.009 h coefficient and exponential form follow the usual CIPM-2007 simplified expression as I know it, and the NPL form agreed near 20 °C (script table).
- Conventional reference-weight density 8000 kg/m3 is the usual OIML convention; not read from a source this run.
Hand checks: tan θ = 0.025 and 5.0 mm; (1 − 1.1993/8000)/(1 − 1.1993/998.2) − 1 ≈ 0.001051; 3 × 0.1/100 = 0.3 %; 100 × 998.207/(100 − 87.3) = 7859.9.
Not verified: every procedure (untried), real beam sensitivity and sag, steelyard graduation, weight-set trimming limits, steel thermal expansion coefficient, effect of dissolved air and thread corrections, tap-water correction. No physical test, specialist review or print proof. Verification level: draft, calculation-checked, source-read (secondary).
