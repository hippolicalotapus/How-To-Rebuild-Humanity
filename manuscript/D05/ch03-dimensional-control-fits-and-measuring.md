# D05 Chapter 3: Dimensional control, tolerances, fits and measuring tools

Volume D05 Mechanical Engineering and Precision Manufacturing. Chapter status: complete draft, written 2026-12-05. This chapter folds in and replaces `development/D05/D05-ch1-20261204T070000Z-dimensional-control-fits-and-screw-measurement.md` (the original is untouched). Not reviewed by a metrologist or a machinist. No procedure has been tried in a workshop. Numbers marked `[UNVERIFIED]` were not checked against a source and are listed in section 22. Every worked number was computed by `manuscript/D05/calc/ch03_fits_calc.py` (output beside it; it extends `review/calc/D05_fits_calc.py`).

Cross-references: A07 ch 1 (length standard, seconds pendulum, units and error), A04 (library vol 4 ch 1 and ch 2: filing, forging, tempering colours), D01 ch 2 (measuring and marking tools to carpenter and smith accuracy), D01 ch 5 (salvaged tools), D05 ch 1 (shop safety), D05 ch 4 (strength), D05 ch 5 to ch 9 (bearings, gears, screws, lathe) which use the fits here, D04 ch 3 (electrical instruments). Region: nothing here depends on place except the temperature of the shop (central Alberta winter, section 10).

## Purpose and when to use this chapter

This chapter lets a person with a forge, files, a drill, a vice and some scrap steel do the following with numbers instead of guesses:

1. decide how accurate a part needs to be, and no more (section 6);
2. state that accuracy in the standard ISO 286 vocabulary so drawings last (sections 7 and 8);
3. predict the effect of temperature on a measurement or a fit (section 10);
4. build and read vernier, screw-micrometer, go/no-go and flat-surface tools with the least dependence on bought instruments (sections 12 to 15);
5. know how large the measurement error is (section 11).

Use it **before** making any part that must fit another: a shaft in a bearing, a pin in a lever, a thread in a nut, a gear on a shaft. The rest of D05 refers to its fits and tables.

## 1. Warnings first

1. **Heated parts burn.** In a shrink fit (section 9.3) the hub is at 170 °C or more. Handle with tongs; keep the face out of line with the bore; do not use it near fuel or oil that may flash.
2. **Hardened gauges chip.** Hardened pins, gauges and punches can fly off when struck. Wear eye protection (D05 ch 1).
3. **Do not use a micrometer or vernier as a clamp, hammer or scriber.** They are measuring tools; a bent anvil is a lie that goes unnoticed.
4. **Do not fit by these tables alone any part that carries a person or contains pressure**: wheel hubs, brakes, hoists, steering parts, boilers. Specialist review and proof testing (D05 ch 2) are required.
5. **Filing, lapping and grinding raise dust.** Lap with the abrasive wet in oil or lard; sweep and wipe, do not blow. Lapping compounds from salvaged materials may contain lead or silica.
6. **Tolerances do not make a part safe.** A part in tolerance can still be made from the wrong material or fail by fatigue (ch 4).

## 2. Principles

1. **Interchangeability costs labour.** Specify the loosest tolerance that still works.
2. **Tolerance width grows with size.** The standard system gives a tolerance unit i that grows with the cube root of size; the width of the band is a grade multiplier times i.
3. **A fit is a pair of bands**: one for the hole, one for the shaft. Clearance fits turn or slide; interference fits grip.
4. **Everything changes with temperature.** ΔL = α L ΔT.
5. **A screw turns rotation into small, countable length.** One turn of a pitch p moves p; dividing the turn into n parts reads p/n.
6. **Resolution is not accuracy.** A tool that reads 0.01 mm can be off by 0.05 mm through wear, tilt (cosine error), offset (Abbe error) or heat.
7. **A measurement needs a reference.** Everything compares to a standard of length (A07 ch 1: a pendulum-derived metre or inch, or a rod kept in a case). Check your standard against the pendulum, and have two, in case one is damaged.

## 3. Prerequisites

A length standard (see principle 7); filing, drilling, forging and heat treatment (A04 vol 4 ch 1 and 2; D01 ch 9 and 10); the arithmetic here; the shop safety of D05 ch 1.

## 4. Materials

Steel bar, rod and sheet (scrap leaf spring, axle, files); brass or bronze sheet for scales; hardwood for handles and cases; thread-cutting oil or tallow; fine abrasive (sand, crushed emery or crushed quartz); lapping carrier (lard or oil); a flat stone or glass as a starting reference; soot or red ochre in oil as marking dye (engineer's blue substitute).

## 5. Condition tiers

- **Standard** (supplies work): bought micrometers, vernier calipers, gauge blocks and a granite or cast-iron surface plate. Use the ISO 286 tables for numbers in section 7. Calibrate against gauge blocks yearly.
- **Resource-constrained** (workshop, no bought gauges): make vernier scales and a screw micrometer from threaded rod (sections 12 and 13), a flat reference by the three-plate method (section 14), check against a length standard from A07.
- **Emergency** (days, a few tools): go/no-go gauges only (section 15). A part enters a gauge or it does not. No numbers; interchangeability to roughly 0.05 mm.
- **Last resort**: fit each part to its mate by hand, mark matched pairs with a punched number. Parts are not interchangeable.

## 6. Method in one page

1. Decide the function: turn freely, slide, locate, press together.
2. Choose the fit from the tables and the grade from the size (section 7).
3. Compute the limits.
4. Choose a measuring tool whose resolution is at most one tenth of the tolerance where possible, and certainly one fifth (section 12).
5. Correct for temperature and avoid cosine and Abbe errors (sections 10 and 11).
6. Work parts to limits; test with go/no-go gauges or the screw micrometer.
7. Record the actual sizes on the batch sheet (section 17).

## 7. Tolerance, fits and limits

**Formulas** (ISO 286 system as quoted in secondary sources; the standard itself was not read, section 22):

- Size D = geometric mean of the size range limits, D = √(Dmin · Dmax), in mm.
- Tolerance unit i = 0.45 D^(1/3) + 0.001 D, in µm.
- Tolerance width T = k i, with k = 10 (IT6), 16 (IT7), 25 (IT8).
- Hole basis: hole lower deviation 0 (letter H), upper deviation +T.
- Shaft upper deviation es: h = 0; g = −2.5 D^0.34; f = −5.5 D^0.41; e = −11 D^0.41; d = −16 D^0.44 (µm). Shaft lower deviation ei = es − T.
- Clearance min = hole min − shaft max. Clearance max = hole max − shaft min.

Hole basis is chosen because drills and reamers make a hole at fixed sizes; the shaft is turned or filed to suit. The reamer or the go gauge pin is the reference.

**Table 1: tolerance unit and IT widths** (computed by script; the ISO tables round to a standard series, so the published value may differ by up to 1 µm).

| Size range, mm | D, mm | i, µm | IT6, µm | IT7, µm | IT8, µm |
|---|---|---|---|---|---|
| 1 to 3 | 1.73 | 0.54 | 5.4 | 8.7 | 13.6 |
| 3 to 6 | 4.24 | 0.73 | 7.3 | 11.7 | 18.3 |
| 6 to 10 | 7.75 | 0.90 | 9.0 | 14.4 | 22.5 |
| 10 to 18 | 13.42 | 1.08 | 10.8 | 17.3 | 27.1 |
| 18 to 30 | 23.24 | 1.31 | 13.1 | 20.9 | 32.7 |
| 30 to 50 | 38.73 | 1.56 | 15.6 | 25.0 | 39.0 |
| 50 to 80 | 63.25 | 1.86 | 18.6 | 29.7 | 46.4 |
| 80 to 120 | 97.98 | 2.17 | 21.7 | 34.8 | 54.3 |
| 120 to 180 | 146.97 | 2.52 | 25.2 | 40.3 | 63.0 |
| 180 to 250 | 212.13 | 2.90 | 29.0 | 46.3 | 72.4 |
| 250 to 315 | 280.62 | 3.23 | 32.3 | 51.6 | 80.7 |
| 315 to 400 | 354.97 | 3.54 | 35.4 | 56.7 | 88.5 |
| 400 to 500 | 447.21 | 3.89 | 38.9 | 62.2 | 97.2 |

### Worked example 1: a 25 mm shaft in a 25 mm hole (range 18 to 30, D = 23.24)

- Hole H7: T = 16 × 1.307 = 20.9, rounded to 21 µm. Limits 25.000 to 25.021 mm.
- Shaft g6: es = −2.5 × 23.24^0.34 = −7 µm; T = 10 × 1.307 = 13 µm; ei = −20 µm. Limits 24.980 to 24.993 mm.
- Clearance: min 25.000 − 24.993 = 0.007 mm; max 25.021 − 24.980 = 0.041 mm.
- Shaft f6 instead: es = −20 µm, ei = −33 µm; 24.967 to 24.980 mm; clearance 0.020 to 0.054 mm.

These match the 25 H7/g6 and H7/f6 deviations (+21/0, −7/−20, −20/−33) as remembered by the author and as computed. Confirm against a printed ISO 286-2 table when one is available [UNVERIFIED, section 22].

**Table 2: fit choice at 25 mm (hole basis, from script)**

| Fit | Behaviour | Clearance, µm | Use |
|---|---|---|---|
| H7/f6 | running, free | 20 to 54 | bearings with an oil film, shafts sliding with lubrication |
| H7/g6 | sliding, close | 7 to 41 | slides, spigots, guides needing little play |
| H7/h6 | location | 0 to 34 | parts located and then clamped or pinned |

**Table 3: the same fits at other sizes (script T12)**

| Size | Fit | Hole, mm | Shaft, mm | Clearance, µm |
|---|---|---|---|---|
| 10 mm | H7/g6 | 10.000 to 10.014 | 9.986 to 9.995 | 5 to 28 |
| 10 mm | H7/f6 | 10.000 to 10.014 | 9.978 to 9.987 | 13 to 36 |
| 10 mm | H8/f7 | 10.000 to 10.022 | 9.973 to 9.987 | 13 to 49 |
| 50 mm | H7/g6 | 50.000 to 50.025 | 49.975 to 49.991 | 9 to 50 |
| 50 mm | H7/f6 | 50.000 to 50.025 | 49.959 to 49.975 | 25 to 66 |
| 50 mm | H8/f7 | 50.000 to 50.039 | 49.950 to 49.975 | 25 to 89 |
| 100 mm | H7/g6 | 100.000 to 100.035 | 99.966 to 99.988 | 12 to 69 |
| 100 mm | H7/f6 | 100.000 to 100.035 | 99.942 to 99.964 | 36 to 93 |
| 100 mm | H8/f7 | 100.000 to 100.054 | 99.929 to 99.964 | 36 to 125 |

**Wear.** A 50 mm journal at H8/f7 starts with 25 to 89 µm clearance; if a bush wears 100 µm the maximum clearance becomes 189 µm (script T13), more than double. Start with a clearance that leaves room for wear, and plan to replace the bush rather than the shaft.

## 8. Choosing a grade by what you can make

Planning bands for hand-made work (assumed from general workshop practice, not from a source) [UNVERIFIED]:

| Method | Holds about |
|---|---|
| Filing and forging to a scribed line | ±0.3 mm |
| Careful filing to a line and calipers | ±0.1 mm |
| Filing to a vernier | ±0.05 mm |
| Lathe turning with a good screw-fed cross slide and a micrometer | ±0.02 mm |
| Hand lapping, small features only | a few µm |

Compare with Table 1: for a 25 mm part, IT8 (33 µm) needs lathe-grade work; IT7 (21 µm) needs a lathe and a micrometer; tolerances finer than IT7 are not realistic without ground or lapped surfaces. **Choose the coarsest grade the function allows and your method can hold.**

## 9. Thermal growth and shrink fits

### 9.1 Formula

ΔL = α L ΔT, with α (per K, ×10⁻⁶): steel 11.7, cast iron about 10.5, brass about 19, aluminium 23 [secondary excerpts; cast iron from memory, UNVERIFIED].

### 9.2 Worked examples (script T3, T16)

1. A 100 mm steel part 5 K warmer than 20 °C is 5.85 µm longer. A hand warms a part by 5 to 10 K in a minute. Let parts and gauges soak to the same temperature; never measure with the part in the hand.
2. A 25 mm brass bush warmed 100 K grows 47.5 µm; the steel housing at the same temperature grows 29.2 µm; the bush tightens in the housing. An aluminium bush in steel at 100 K grows 57.5 against 29.2 µm.
3. A 25 mm steel bar at 35 °C measured with a steel micrometer at 20 °C reads 4.4 µm long.

### 9.3 Shrink fit (steel hub on a steel shaft)

Bore 25 mm, interference 25 µm, assembly clearance 20 µm. Needed bore growth 45 µm; ΔT = 45 × 10⁻³ / (11.7 × 10⁻⁶ × 25) = 153.8 K, so heat the hub to about 174 °C from 20 °C. Chilling the shaft in an ice-and-salt bath (about −20 °C) is far from enough alone. **Do not exceed the tempering temperature of hardened parts** (A04 tempering colours; a light straw is about 230 °C, UNVERIFIED here). Assemble in seconds: the hub cools and grips as it touches the shaft. The hub must be square to the shaft during assembly and there must be a stop.

**Warning:** heating in a forge fire or oven with an unmeasured temperature makes shrink fits uncertain; use tempering colours (D01 ch 10) or a tin/lead melting stick (tin melts at about 232 °C; plain solder at about 183 °C [UNVERIFIED]) as markers.

## 10. Shop temperature

A workshop that swings 10 K through a day changes a 100 mm steel part by 11.7 µm (100 mm × 11.7e-6 × 10 K). For IT7 work: measure at the same time of day, away from stove and sunlight, soak parts and gauges together (30 minutes for small parts, longer for large), and keep a thermometer on the bench. **Central Alberta winter:** a part brought in from a −20 °C workshop is far from 20 °C; do not measure until it has warmed all through, and do not use a micrometer that has been in a cold case without letting it come to room temperature.

## 11. Measurement errors

- **Cosine error.** A length L measured with the tool tilted by θ reads long by L (1/cos θ − 1), approximately L (1 − cos θ) for small angles. L = 100 mm: 0.5° gives 3.8 µm; 1° gives 15.2 µm; 2° gives 60.9 µm (the script uses 1 − cos θ, which is under 0.1 % low at 2°).
- **Abbe error.** Error = a tan φ, with a the offset between the measured line and the scale line and φ the angular play. a = 50 mm and φ = 0.05° gives 43.6 µm; a = 10 mm gives 8.7 µm. Calipers with a long jaw overhang have large a. A micrometer puts the scale on the measuring line, which is why it is better.
- **Stack-up of n tolerances.** Worst case = ΣT; statistical (root-sum-square) = √(ΣT²). Four parts each ±0.05 mm: worst ±0.200, RSS ±0.100 mm. Use worst case for safety-critical fits; RSS only when many parts are made and a small reject fraction is acceptable.
- **Straightedge sag.** A 30 × 40 × 1000 mm steel bar on end supports, 40 mm vertical, sags 37.6 µm under its own weight (5 w L⁴ / (384 E I)). A straightedge is reliable only after its support points are placed correctly (standard positions are in references, not given here; UNVERIFIED) and it is turned over to cancel sag.
- **Taper and angle.** A 1:20 taper over 100 mm changes diameter by 5.0 mm; the half angle is 1.432° (script T14). A sine bar of 100 mm set to 5° needs a stack of 8.716 mm; an error of 0.01 mm in the stack is 20.6 arc-seconds (T15).
- **Repeatability.** Measure three times and take the average; if readings differ by more than a third of the tolerance, the method is wrong, not the part.

## 12. Screw and vernier tools

### 12.1 Resolutions

- **Screw micrometer least count** = pitch ÷ number of thimble divisions. Pitch 0.5 mm × 50 divisions = 10 µm. Pitch 1.0 mm × 100 divisions = 10 µm (spacing on a 13 mm thimble 0.41 mm, script T18, easy to engrave and read). Pitch 0.5 mm × 25 divisions = 20 µm, with 1.63 mm between marks (easier to mark by hand).
- **Vernier**: n divisions on the sliding scale span (n − 1) divisions of the main scale; least count = main division ÷ n. Main division 1 mm: n = 10 gives 0.1 mm; n = 20 gives 0.05 mm; n = 50 gives 0.02 mm.
- **Pitch of a thread by counting**: lay a rule along the thread and count N crests over length L; pitch = L/N, with error e/N. 20 threads over 10.0 ± 0.05 mm: 0.5000 ± 0.0025 mm (0.5 %). 40 threads over 20.0 ± 0.05 mm: ± 0.0013 mm. Count more threads for less error.

**Rule.** Choose a tool with a least count at most one tenth of the tolerance. IT7 at 25 mm (21 µm) wants 2 µm, which no hand-made screw micrometer reaches; settle for one fifth to one third and treat the result with the uncertainty of section 11.

### 12.2 The vernier scale, step by step

Material: brass or hardened-and-tempered steel strip 1 mm thick.

1. Mark the main scale at 1 mm intervals from the length standard (A07 ch 1).
2. Cut the sliding scale with 20 divisions spanning exactly 19 mm, using dividers set from the main scale (19 mm ÷ 20 = 0.95 mm each).
3. Engrave with a scribe.
4. Check: with sliding 0 on main 0, the 20th line must lie on main 19.
5. Accuracy is limited by the main scale and by your dividing, about ±0.1 mm per mark by hand (assumed); the vernier cannot be more accurate than the scale it rides on, so check the main scale against the standard along its whole length.

### 12.3 The screw micrometer, step by step

1. Cut or find a threaded rod and count its pitch (section 12.1).
2. Make a matching nut by tapping a block (a tap is a hardened, notched thread). If you must, cut the thread by a die, tap or hand-filing against a thread template; screw cutting itself is in ch 8.
3. Fit a thimble with divisions.
4. Calibrate by closing the jaws on reference rods of known length (A07).
5. **Backlash** is the enemy: always approach the part from one direction and keep light spring or nut pressure on the thread.

## 13. Flat surfaces by the three-plate method

Three plates A, B, C are lapped against each other in rotation (A on B, B on C, C on A), with fine abrasive and oil or lard, swapping partners each round. Only a true plane can match both other plates in every combination; a concave or convex plate cannot, so the errors converge to flat. Test with soot or ochre dye: the number of bearing points per 25 mm square shows flatness. This is a known practice [secondary summaries only; quantified flatness UNVERIFIED]. Plan two to three days per plate by hand; once flat, plates wear only a few µm per round. Store plates face to face with a thin film of oil, and a card between; never put anything on a plate.

## 14. Go/no-go gauges

1. Turn a pin to the lower limit of the hole (the go end) and to the upper limit (the no-go end). For 25 H7, go 25.000 mm and no-go 25.021 mm (script T11).
2. For a shaft, make a gap gauge (a slot) at the upper and lower limit: 25 g6 shaft go 24.993 mm and no-go 24.980 mm.
3. Mark the ends. The part is acceptable if the go end enters and the no-go does not.
4. Test the gauges with the micrometer when made and every 50 uses; retire a no-go pin when worn to the go size.

## 15. Making one matched shaft and bush (steps, to be tried and corrected)

1. Select H7/g6 for a 25 mm slide (Table 2): hole 25.000 to 25.021, shaft 24.980 to 24.993.
2. Drill 24 mm, ream to 25.000 to 25.021 with a reamer made by hardening and stoning a taper (A04). Check with go/no-go pins.
3. Turn the shaft 0.1 mm over, finish by file and fine abrasive strip to 24.980 to 24.993 with the micrometer.
4. Soak both at room temperature for 30 minutes; measure at three positions along the length and two angles; record.
5. Check the fit by sliding: light drag acceptable, no rocking. If tight, lap the shaft in the bush with oil and fine abrasive, cleaning thoroughly after.

## 16. Inspection and tests

- Gauges against the standard, yearly and after a drop.
- Micrometer zero with jaws closed, daily; error recorded.
- Vernier: sliding 0 on main 0; 20th on 19.
- Plates: dye test; rock test on a known flat.
- Batch: first part measured at three positions by two people; if they disagree, find out why.

## 17. Batch sheet (print and copy)

Part ___ Date ___ Temperature ___ °C Standard used ___ Fit ___ Hole limits ___/___ Shaft limits ___/___ Tool ___ least count ___ Measured at 3 positions ___ ___ ___ Pass/fail ___ Initials ___ Gauge last checked ___.

## 18. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Parts fit cold, bind when running | Thermal growth differs; clearance too small | Move to f6 or raise clearance; check the material pair |
| Different people measure different sizes | Hand heat, tilt, different pressure | Soak; fixed pressure (ratchet or thin slip); average of 3 readings |
| Micrometer reading drifts | Thread wear, backlash, loose thimble | Approach from one direction; recalibrate; replace the nut |
| Shaft oval | Chatter or uneven filing | Measure in two directions; rotate part during final strokes |
| Go gauge passes, assembly tight | Taper or bell mouth | Measure at both ends and the middle |
| Plate rocks on the dye test | Not lapped in rotation, or sag | Repeat the three-plate rotation; support at two points |
| Vernier reads differently at different places | Main scale error | Recheck the scale against the standard along its length |

## 19. Maintenance

Oil steel tools lightly; keep gauges in a lined case; never use a micrometer as a clamp; re-check gauges and screw tools against the length standard each season and after any drop; retire a no-go pin when worn to the go size.

## 20. Resource use and environment

A hand-made micrometer takes days; three plates take several days; abrasive and oil are consumables. Humidity: an oil film protects bare steel in damp months. Winter: see section 10.

## 21. Quick-reference table

| Quantity | Formula or value |
|---|---|
| Tolerance unit | i = 0.45 D^(1/3) + 0.001 D (µm, D in mm) |
| IT6, IT7, IT8 | 10 i, 16 i, 25 i |
| Fit at 25 mm | H7/f6 20 to 54 µm; H7/g6 7 to 41; H7/h6 0 to 34 |
| Thermal growth | α L ΔT; steel 11.7 µm per metre per K |
| Shrink fit ΔT | (interference + clearance) / (α d) |
| Cosine error | L (1/cos θ − 1) |
| Abbe error | a tan φ |
| Vernier least count | main division / n |
| Screw least count | pitch / thimble divisions |
| Stack-up | worst ΣT; RSS √ΣT² |

## 22. Figure list, sources and open items

**Figures.**
1. **F-D05-17.** Fit bands for H7 with f6, g6 and h6 at 25 mm, hole and shaft zones on a zero line (µm scale).
2. **F-D05-18.** Vernier: main scale with 1 mm divisions, sliding scale of 20 divisions, a reading of 12.35 mm marked.
3. **F-D05-19.** Screw micrometer: frame, anvil, spindle, nut, thimble with divisions, ratchet.
4. **F-D05-20.** Cosine and Abbe errors: sketches of a tilted caliper and an offset measuring line.
5. **F-D05-21.** Three-plate rotation: plates A, B and C with the order of lapping.
6. **F-D05-22.** Go/no-go plug and gap gauges for 25 H7 and 25 g6.
7. A figure D05-F01 was drawn once for the original draft; the illustrator task should check `development/illustrations/` and reuse it if present.

**Sources.**
- S1 mechcodex.com, "Limits, Fits & Tolerances: ISO 286 Guide": tolerance unit formula, k = 10, 16, 25 for IT6, IT7 and IT8, RSS stack-up; fetched 2026-12-04, secondary source (from the draft).
- S2 coplain.com hole-shaft fit calculator and cobanengineering.com and edufacturing.com excerpts: shaft d, e, f, g, h deviation formulas; secondary, search excerpts only, 2026-12-04 (from the draft).
- S3 ISO 286-1 and ISO 286-2 themselves were **not** read. Table 1 and Table 3 are computed, not copied.
- S4 engineeringtoolbox.com excerpts: aluminium 23, brass 18 to 19, steel 11.7; search excerpts only, 2026-12-04 (from the draft). Cast iron 10.5 is from memory.
- Mechanics notes: `development/MECHANICS-001.md` and `-002.md` give no dimensional data; they are cited for the screw-and-lever demonstrations in ch 4 to ch 8.
- This run made **no web lookups**. All numbers from the draft were re-run by script.

**Open [UNVERIFIED] items for the verifier**: ISO 286 tables themselves (H7, g6, f6, f7, H8 deviations at the sizes used); workshop capability bands (section 8); stability and wear of hand-made screws; three-plate flatness; tempering colour temperature; straightedge support positions; cast iron α; tin and solder melting temperatures as markers; all procedures (never tried); reamer making; sine bar and taper numbers are geometry only.
