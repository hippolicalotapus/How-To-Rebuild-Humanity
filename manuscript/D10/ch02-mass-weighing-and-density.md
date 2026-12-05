# D10 Chapter 2. Mass, weighing and density: the equal-arm balance, weights from water, air buoyancy and density by weighing

Volume D10, Advanced scientific instrumentation and research. Status: DONE (manuscript chapter). Verification level: draft, calculation-checked, source-read (secondary only). Folds in `development/D10/D10-ch1-20261204T090000Z-mass-weighing-and-density.md` in full, with added warnings, an error budget, extra worked examples (the sinker method, the density bottle, beam period), operating steps and a quick-reference table. Scripts: `calc/D10_mass_calc.py` (output `calc/D10_mass_calc.out.txt`) and `calc/D10_ch02_extra.py` (output `calc/D10_ch02_extra.out.txt`). No balance has been built or tested for this text; every procedure is untried and must be tested and corrected by the builder (section 10).

## 1. Purpose and when to use this chapter

Use this chapter to measure mass and density well enough to support chemistry (D02), pharmacy and sterilisation records (D03), metallurgy and ore assay (D01), seed moisture work (D06) and trade. It lets a workshop or clinic:

1. build a balance whose sensitivity it can compute and test;
2. make a set of reference masses from nothing but water, a measured vessel and a thermometer;
3. know when air buoyancy matters and correct for it;
4. find the density and specific gravity of solids and liquids by weighing;
5. keep a weighing log that shows drift and mistakes.

Read D10 ch 1 (laboratory safety) first.

## 2. Warnings first

1. **Hardening and tempering knife-edges burn and blind.** Heat treatment of steel needs eye protection, tongs, a quench vessel placed safely and a clear floor. Quench oil and water can spit and flash. D01 carries the heat-treatment safety section; apply it.
2. **Hot work and files.** Hardened files shatter if struck. Never hammer a hardened edge. Wear eye protection while grinding or filing.
3. **Never make reference weights from lead, cadmium or solder of unknown composition without sealing them.** Lead is poisonous by dust and by hand-to-mouth transfer. Prefer brass, steel or stone for weights. If lead is the only material, coat it, never file or sand it dry indoors, wash hands after, and keep it from children. Never use mercury in any balance or instrument.
4. **Water tests: clean water only.** Do not use lye, acid, solvents or alcohol for density work without the D02 and D10 ch 1 hazard sections. Keep every vessel labelled.
5. **Dropped weights and beams injure feet and eyes.** Handle heavy weights over a padded bench; keep the floor clear.
6. **Cold.** Water near freezing or turning to ice cracks vessels. Do not leave a water-cube standard outside overnight in winter.
7. **A weighing is only a number.** Do not dose a drug, a disinfectant or a medicine from a balance that has not passed the section 11 tests. Dose errors can kill (D03).
8. **Resolution is not accuracy.** A pointer that moves 5 mm per 0.1 g does not mean the weights are right to 0.1 g (section 2, principle 6).

## 3. Principles

1. A balance compares two torques about a pivot. With equal arms, equal masses balance whatever gravity is, so the instrument needs no spring and does not drift with temperature the way a spring does.
2. Sensitivity is a design choice. The beam's centre of gravity sits a small distance d below the pivot. The smaller d and the longer the arms L, the larger the pointer deflection per unit mass difference, but the slower the beam swings (section 8.1).
3. Mass is what the weights share with the object; weight in air is not mass. A balance sets mass x (1 - air density / body density) equal on the two sides, so a light bulky object reads low (section 8.3).
4. Water is the portable mass standard. Its density is known as a function of temperature for pure water (the stated accuracy of the equation was not checked here), so a vessel of measured volume yields a known mass (section 8.4). The result is only as good as the volume, and volume goes as the cube of length, so a length error is tripled.
5. Check every weighing method with a second one (substitution, double weighing, water test).
6. Resolution is not accuracy.

## 4. Prerequisites and materials

Prerequisites. Smithing or file work for knife-edges (D01, D05); a measuring and marking kit (A04); the arithmetic below; a thermometer with 1 C resolution (D10 ch 3 for making one; until then, any usable thermometer) and a clock.

Materials. Hard steel or hard material for knife-edges (a hardened file, a sharpened and hardened chisel, a tempered saw-blade piece); flat hard bearing plates (hardened scrap, quartz or glass if available); straight, stiff beam stock (hardwood, brass or iron strip); wire or fine thread; pans; clean water; a stable, vibration-free table; a draught shield (box with a glass or clear-film window); dry hands or tweezers for weights; a cube-shaped or cylindrical vessel with accurately measured inside dimensions.

Units. Kilogram (kg), gram (g), milligram (mg), kilogram per cubic metre (kg/m3), millilitre (mL, equal to 1 cm3), degree Celsius (C), hectopascal (hPa), millimetre (mm). Specific gravity (SG) is density divided by the density of water at the stated temperature.

## 5. Condition tiers

- **Standard**: knife-edge beam balance with a pointer and scale, a weight set cross-checked to 1 part in 1000 or better, draught shield, weighing log, temperature record.
- **Resource-constrained**: beam with pin pivots on hardened plates, thread-hung pans, weights made from water and then trimmed (section 9.4).
- **Emergency**: a steelyard (one pan, sliding counterweight; section 8.6) or a plank and fulcrum with known sand bags; resolution of about 1 percent and no better.
- **Last resort**: compare with a volume of water (a container of measured inside volume filled with water holds a computable mass, section 8.4), with error set by how well its volume is known, and count items against it.

## 6. Method in one page

1. Build the beam and pivot (section 9). Choose L, beam mass and d from section 8.1 so the pointer moves about 5 mm per 0.1 g.
2. Check the arms are equal by double weighing (section 8.2). If they are not equal, use the square-root rule instead of correcting the beam.
3. Make or trim the weights against a water cube (section 8.4), then check them against each other in sums (section 9.4).
4. Record air temperature, pressure (if known) and humidity; apply the buoyancy correction when the object is light and bulky (section 8.3 and Table 2).
5. For density, weigh the object in air and then hung in water (section 8.5). Record the water temperature.
6. Log every weighing (section 12). Check zero before each series.

## 7. Water density (Table 1)

Pure air-free water, Tanaka equation (section 8.4), kg/m3:

| T (C) | Density | T (C) | Density |
|---|---|---|---|
| 0 | 999.843 | 25 | 997.047 |
| 4 | 999.975 | 30 | 995.649 |
| 10 | 999.703 | 35 | 994.033 |
| 15 | 999.103 | 40 | 992.215 |
| 20 | 998.207 | | |

Computed by `calc/D10_mass_calc.py` from the published constants; the 1 C value (999.9017) matched a secondary table. Dissolved air lowers density by roughly 2 to 3 parts in 10^6 [UNVERIFIED]; dissolved salts raise it (sea water about 1025 kg/m3). Tap or well water is not pure; the correction for ordinary drinking water is usually below 1 part in 1000 but is not zero, so use distilled water or boiled-and-cooled clean rain water (D02 for distilling).

## 8. Formulas, worked examples and tables

### 8.1 Balance sensitivity

For a beam with three knife-edges in a straight line (the pivot and two pan edges at the same height as the pivot), arm length L (pivot to pan edge), beam mass Mb and centre of gravity a distance d below the pivot, an unbalanced mass difference dm tilts the beam through an angle theta:

tan(theta) = dm L / (Mb d)

The load drops out in the ideal case. In a real balance the pan edges sag below the pivot under load, so sensitivity falls as load rises. Keep the pan edges level with or very slightly above the pivot and test (section 11).

Worked example 1. L = 150 mm, Mb = 200 g, d = 3 mm. For dm = 0.1 g: tan(theta) = 0.1 x 150 / (200 x 3) = 0.025, theta = 1.43 deg; a pointer 200 mm long moves 200 x 0.025 = 5.0 mm. For dm = 1 g, theta = 14.0 deg; the small-angle result of 50 mm for the pointer is now unreliable, so keep to dm below about 0.3 g.

Pointer travel for 0.1 g (L 150 mm, Mb 200 g, pointer 200 mm):

| d (mm) | Travel (mm) |
|---|---|
| 1 | 15.0 |
| 2 | 7.5 |
| 3 | 5.0 |
| 5 | 3.0 |
| 10 | 1.5 |

Smaller d gives more travel but a longer swing and a beam that can flip over if the load pushes the centre of gravity above the pivot. Adjust d with a sliding bob on a threaded rod above the pivot. As an indication (uniform bar of length 2L and mass Mb, small swings; own derivation, untested [UNVERIFIED]), the free swing period is T = 2 pi sqrt(I / (Mb g d)) with I = Mb (2L)^2 / 12: about 5.5 s at d = 1 mm, 3.2 s at 3 mm and 1.7 s at 10 mm. A balance that takes more than about 10 s to settle is too slow to use.

### 8.2 Equal-arm test and double weighing

Put object A in the left pan and weigh with weights giving m1. Swap pans and weigh to give m2. The object mass is m = sqrt(m1 m2), and the arm ratio is m1 / m2.

Worked example 2. m1 = 100.00 g, m2 = 100.20 g: arm ratio 0.99800, m = 100.1000 g. The arithmetic mean is also 100.1000 g (the difference is 0.00005 g). For ratios near 1 the arithmetic mean is adequate. Added example: m1 = 250.00 g, m2 = 250.50 g gives 250.250 g by both rules and a ratio of 0.99800, so the arms differ by 0.2 percent. Correct by double weighing instead of filing the beam.

### 8.3 Air buoyancy

With reference weights of density rho_r (conventionally about 8000 kg/m3 for steel or brass; actual brass is about 8400 to 8700) and an object of density rho_o in air of density rho_a:

m_true = m_reading x (1 - rho_a / rho_r) / (1 - rho_a / rho_o)

Air density (simplified CIPM form; p in hPa, t in C, h in percent relative humidity):

rho_a = (0.34848 p - 0.009 h exp(0.061 t)) / (273.15 + t) kg/m3

Table 2 (script output; the NPL form differs by under 0.001 kg/m3 near 20 C and by 0.014 at -20 C, so do not use either below about 0 C without a check):

| p (hPa) | t (C) | h (%) | rho_a (kg/m3) |
|---|---|---|---|
| 1013.25 | 20 | 50 | 1.1993 |
| 900 | 20 | 50 | 1.0647 |
| 1013.25 | 30 | 80 | 1.1500 |
| 930 | 15 | 60 | 1.1200 |
| 880 | 5 | 40 | 1.1008 |

Correction factors at 1.1993 kg/m3 with an 8000 kg/m3 set (error on a 1000 g reading):

| Object | Density (kg/m3) | Factor | Error per 1000 g |
|---|---|---|---|
| Water | 998.2 | 1.001053 | +1.05 g |
| Wood | 600 | 1.001853 | +1.85 g |
| Grain | 800 | 1.001351 | +1.35 g |
| Flour (bulk) | 500 | 1.002254 | +2.25 g |
| Iron | 7870 | 1.000002 | +0.00 g |
| Lead | 11340 | 0.999956 | -0.04 g |

Worked example 3. A vessel of water reading 1000.00 g on a balance with brass weights is 1000 x 1.001053 = 1001.05 g true. In the foothills at 880 hPa, 5 C, 40 percent, the water factor is 1.000966, so altitude changes the correction by about 0.09 g per kg; ignore it for work to 1 percent and apply it for work to 0.1 percent. Dense objects (metals) need no correction; the correction matters for water, wood, grain, powders and bulk goods. Added example: the water in a 100 mm cube at 20 C is 998.21 g in vacuum terms; a balance with 8000 kg/m3 weights reads 997.16 g for it, so a weight set trimmed against the water cube by direct reading is about 0.1 percent light unless the correction is applied (section 9.4). The difference between a set of density 8000 and one of density 8400 is 0.007 g on a 1000 g water load, negligible here.

### 8.4 Mass from water: weights without weights

A vessel of known inside volume V (m3) filled with water at temperature T holds m = V rho_w(T). Water density (Tanaka et al. 2001), valid 0 to 40 C:

rho_w = a5 x [1 - (T + a1)^2 (T + a2) / (a3 (T + a4))]

with a1 = -3.983035 C, a2 = 301.797 C, a3 = 522528.9 C^2, a4 = 69.34881 C, a5 = 999.974950 kg/m3.

Worked example 4. An inside cube 100.0 mm on each side has V = 1.000 x 10^-3 m3 = 1000 mL and holds 998.21 g at 20 C (999.10 g at 15 C, 997.05 g at 25 C). A 50.0 mm cube holds 124.78 g at 20 C. **A length error is tripled:** an inside side wrong by 0.1 mm gives a volume wrong by 3 x 0.1/100 = 0.30 percent on the 100 mm cube and 0.60 percent on the 50 mm cube. Measure the sides with the D05 micrometer, or at least a vernier to 0.05 mm, at several positions, and use the mean. Error budget for the volume (script): a length uncertainty of 0.05 mm gives 0.15 percent on a 100 mm cube and 0.30 percent on a 50 mm cube; 0.02 mm gives 0.06 percent on the 100 mm cube. Fill to a flat brim (a glass plate slid across the top), weigh with the balance zeroed, and use the water-cube method to trim a weight set to about 0.3 percent overall. A plastic or ceramic vessel that swells with water is unsuitable. Never use a vessel whose walls bow under the water load: check with a straightedge (A04) full and empty.

Temperature. 1000 mL of water weighs 999.97 g at 5 C and 994.03 g at 35 C, a 0.6 percent spread. Always record the water temperature.

### 8.5 Density by weighing in water (hydrostatic weighing)

Hang the object from a thin thread in a beaker of water so that it is fully submerged and not touching the sides, with no clinging bubbles (a drop of soap in the water helps; D02). With apparent masses m_a in air and m_w in water:

rho_o = m_a rho_w / (m_a - m_w); SG = rho_o / rho_w

Worked examples 5 (T = 20 C): m_a = 100.0 g, m_w = 87.3 g gives 7859.9 kg/m3 (SG 7.874); m_a = 250.0 g, m_w = 215.0 g gives 7130.0 kg/m3 (SG 7.143); m_a = 100.0 g, m_w = 12.6 g gives 1142.1 kg/m3 (SG 1.144). Sensitivity: an error of 0.1 g in m_w in the first example moves the result between 7798.5 and 7922.3 kg/m3 (about 0.8 percent), so large samples and a good balance beat careful arithmetic. The thread's own buoyancy and meniscus pull add small errors; use a thin thread and subtract its measured effect (weigh the thread alone, dipped to the same depth). Air buoyancy is usually small compared with these errors (section 8.3).

Sinker method for floating solids (added; invented numbers). A wood block weighs 40.0 g in air. A sinker is hung in water and reads 52.0 g apparent (its air mass is not needed). With the wood fixed to the sinker and both submerged, the apparent mass is 20.0 g. The mass of water the wood displaces is 40.0 + 52.0 - 20.0 = 72.0 g, a volume of 72.0 / 0.9982 = 72.13 cm3, so the wood density is 40.0 / 72.13 = 0.555 g/cm3 (555 kg/m3). Seal wood first (wax or tallow) so that it does not take up water, and measure fast.

Density bottle for liquids (added; invented numbers). Weigh an empty clean dry bottle e = 45.0 g, filled with water w = 145.0 g, filled with the liquid l = 125.0 g. SG = (l - e) / (w - e) = 80.0 / 100.0 = 0.800. If each weighing is uncertain by 0.05 g the SG lies between 0.7990 and 0.8010. Fill to a mark or stopper each time, wipe the outside, and use the same temperature (record it).

Mixtures. For an alloy or mix of two components A and B with volume additivity, the mass fraction of A is wA = rho_A (rho - rho_B) / (rho (rho_A - rho_B)). Example (illustrative values copper 8960 and tin 7290 kg/m3, mix density 8700): wA = 0.8695. Real alloys are not strictly volume-additive, and the example numbers are for the arithmetic only, not a recommended assay. Hollow or porous objects and voids give wrong answers.

### 8.6 Steelyard (emergency tier)

A load W hangs at a distance a from the fulcrum; a counterweight P slides on the long arm to a distance b with b = W a / P. With a = 50 mm and P = 1.0 kg, W = 1 kg needs b = 50 mm, 5 kg needs 250 mm, 10 kg needs 500 mm, 20 kg needs 1000 mm (graduations evenly spaced at a/P = 50 mm per kg). A 1 mm error in locating the counterweight is 20 g. The beam's own weight shifts the zero: mark the empty balance point as zero and graduate from it.

## 9. Tools and how to make them

### 9.1 Knife-edges and bearing plates

Shape a hard steel strip to a symmetric wedge of about 90 degrees included angle and a straight edge; harden and temper per D01 (check that D01 covers edge tools; otherwise treat the heat treatment as unverified). Keep the edge straight to better than the target resolution. The bearing plate must be harder than the edge, or at least flat and smooth. A worn edge or a dusty plate is the chief source of readings that do not repeat (section 13).

### 9.2 Beam

Straight stock, drilled or notched to carry three edges in a line: use a straightedge (A04) and a thread-and-eye sight to line them up. Mount the pointer at right angles to the beam. Test: with equal pan loads of any size in the working range the pointer should return to the same rest position.

### 9.3 Pans, stirrups and shield

Hang the pans from stirrups that sit on the edges with a single line of contact so that the pan load always acts at the same point on the arm. A box with a window around the beam keeps out draughts; air currents of 0.1 m/s may disturb the reading at the 0.1 g level [UNVERIFIED; test it].

### 9.4 Weight set

Make masses in a 1, 1, 2, 5 series (or 1, 2, 2, 5 with a rider) and compare them in sums: 1 + 1 against 2, 2 + 1 + 1 against 2 + 2, and so on. Set one master mass from the water cube (section 8.4) and derive the rest by halving and doubling comparisons on the balance. Trim by filing a small flat on non-bearing faces. Apply the air buoyancy correction to the master (section 8.3) or accept the stated 0.1 percent. Keep weights in a lined box and handle them only with tweezers, because skin oil changes mass by tenths of a milligram [UNVERIFIED].

## 10. Steps (to be tried and corrected)

1. Build and level the balance; dry-run the pointer test.
2. Check that the three edges are in line; adjust the sliding bob for the section 8.1 sensitivity.
3. Perform double weighing (section 8.2) with two objects of different mass. If the arm ratio differs from 1 by more than the working tolerance, rework the beam.
4. Measure the water vessel, fill it, weigh it and calculate the master weight.
5. Build the rest of the set by comparisons and record each trim.
6. Weigh test objects of known mass by two methods (for example a water-filled vessel and the weight set) and compare.
7. Start the weighing log (section 12).

## 11. Inspection and tests

- **Zero**: the unloaded pointer rest position; record before and after every series.
- **Repeatability**: ten weighings of the same object; the range of readings is the resolution limit actually achieved.
- **Sensitivity at load**: measure pointer travel for 0.1 g at no load, half load and full load; if it falls by more than 30 percent [UNVERIFIED limit] the pan edges sag too low.
- **Linearity of the weight set**: sums compared with single weights.
- **Water check**: weigh the water cube and compare with section 8.4 within the volume tolerance.
Acceptance targets are the maker's own and are written in the log; none here is externally verified. Do not use for doses or for medicine (warning 7) until the tests pass and a second person has repeated them.

## 12. Weighing log (print and copy)

Date | operator | balance ID | zero before | zero after | air T / p / RH (if known) | object | density used for buoyancy | reading | corrections | result | check method | notes. Keep a separate log of master-weight comparisons; a master weight that has changed is a finding.

## 13. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Pointer does not return to the same place | Dirty or chipped edge or plate | Clean, re-dress the edge; test with a smaller load |
| Sensitivity falls with load | Pan edges below pivot line | Raise the pan edges and re-test (section 8.1) |
| Very slow swings, hard to read | d too small | Lower the bob; accept less sensitivity |
| Balance flips over | Centre of gravity above the pivot | Lower the bob; reduce the load |
| Readings drift through the day | Draughts, temperature gradient or beam warping | Enclose, equalise, replace the beam |
| Water mass differs from section 8.4 | Wrong volume, T, dirty or flexing vessel | Re-measure sides, record T, check straightness |
| Object reads low for its size | Air buoyancy of a light bulky object | Apply section 8.3 |
| Density result too low | Trapped bubbles on the object | Wet with soap solution, tap, re-weigh |
| Density result too high | Thread or hook in the water not subtracted | Weigh and subtract the thread |
| Arms unequal | Beam bent or edges mis-set | Use double weighing (section 8.2); rework if more than 0.5 percent |

## 14. Maintenance

Wipe edges with a dry cloth. Keep the edges off the plates when the balance is not in use (a lifting arrest). Store in a dry sealed case. Protect from rust with a light tallow film on the edges only when stored, wiped off before use. Re-check zero and arm equality monthly; re-trim the weight set annually or after any drop.

## 15. Resource use and environment

Small quantities of steel, wood and water. Limits: draughts, vibration (heavy machinery, traffic) and large temperature swings. A steel beam length changes by about 12 x 10^-6 per C [UNVERIFIED general engineering value]; an equal-arm balance cancels equal changes in both arms but not gradients. Water below 4 C near freezing, and ice, can crack vessels. At altitude, apply the buoyancy correction using local pressure (Table 2).

## 16. Risks and specialist review

Section 2. Specialist review needed: a metrologist or assayer for the weight set, a pharmacist before any dose use, a heat-treatment practitioner for knife-edges. This chapter has not had any of these.

## 17. Quick-reference card

| Task | Rule |
|---|---|
| Water in a cube at 20 C | 100 mm cube = 998.21 g; 50 mm cube = 124.78 g |
| Length error | volume error is 3 x length error |
| Buoyancy (brass set) | water +1.05 g per kg; wood +1.85 g per kg; metals negligible |
| Arms unequal | m = sqrt(m1 m2) |
| Density by water | rho = m_a rho_w / (m_a - m_w) |
| Pointer travel | tan(theta) = dm L / (Mb d) |
| Steelyard | b = W a / P |
| Never | use for doses before section 11 passes; use lead dust, mercury or caustic liquids casually |

## 18. Cross-references and substitutions

A04 (straightedge, length standard, measurement gauges); A07 ch 4 (units, standards); D01 (heat treatment, ore SG tests); D02 (lye density, distilling, batch arithmetic); D03 (clinic records, doses); D05 ch 1 (tolerance, vernier, micrometer, flatness, thermal growth); D06 (seed moisture by oven-drying needs 0.01 g weighing, which this balance probably cannot reach: say so in the log); D10 ch 1 (safety), ch 3 (temperature), ch 5 (uncertainty and notebook). Substitutions: knife-edges from a tempered file corner; plates from a polished hard stone; weights from standard coins or water volumes (coin mass drifts with wear and is not a standard here).

## 19. Figure list (for the illustrator)

- D10-F01 (exists in development): air buoyancy correction against object density.
- D10-F08: balance cross-section: beam, three knife-edges in line, stirrups, pans, pointer, scale, sliding bob; labelled L, d and the sag direction.
- D10-F09: pointer travel for 0.1 g against d (the table of section 8.1).
- D10-F10: water cube: dimensions, brim plate, thermometer.
- D10-F11: hydrostatic weighing set-up: thread, hook, beaker, object submerged and not touching the sides.
- D10-F12: steelyard with graduations at 50 mm per kg.
- D10-F13: weight set series and comparison sums.

## 20. Verification notes and sources

Read on 2026-12-04 (search excerpts only; full texts not read):
- Tanaka et al. (2001) constants a1 to a5 confirmed on two secondary pages (a water tutorial and a density table); the 1 C value 999.9017 kg/m3 matched; other table values are computed. The original paper (Metrologia 38, 301) was not read. NIST Jones and Harris (J. Res. NIST 97, 335, 1992) appeared in results and was not read.
- The simplified CIPM air-density form was read on isobudgets.com (excerpt) and an NPL note (excerpt); NIST SOP 2 appeared and was not read. The 0.009 h coefficient and exponential form follow the usual CIPM-2007 simplified expression as the original author knew it; the NPL form agreed near 20 C (script table).
- The conventional reference-weight density 8000 kg/m3 is the usual OIML convention; not read from a source this run.
Hand checks (repeated this run): tan(theta) = 0.025 and 5.0 mm; (1 - 1.1993/8000)/(1 - 1.1993/998.2) - 1 is about 0.001051; 3 x 0.1/100 = 0.3 percent; 100 x 998.207/(100 - 87.3) = 7859.9. Script re-run this session reproduced Table 1 to 4 decimals, Table 2, all worked examples, and the extra examples (sinker 555 kg/m3, bottle SG 0.800, double weighing 250.250 g).
Not verified: every procedure (untried), real beam sensitivity and sag, steelyard graduation, weight-set trimming limits, steel expansion coefficient, effect of dissolved air and thread corrections, tap-water correction, beam period model, draught limit. No physical test, specialist review or print proof. Verification level: draft, calculation-checked, source-read (secondary).
