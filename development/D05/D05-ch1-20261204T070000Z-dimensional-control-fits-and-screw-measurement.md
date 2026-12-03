# D05 Ch1 — Dimensional control: tolerances, fits, thermal growth and screw-based measurement

Additive draft, UTC 2026-12-04. Volume D05 (working title "Mechanical engineering and precision manufacturing"; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D05_fits_calc.py, output D05_fits_calc.out.txt) and three values hand-checked. Nothing here has been tested in a workshop. Source values were read from web pages on 2026-12-04 (section 19).
Scope: how to decide what accuracy a part needs, how to state and check it, and how to build the measuring tools with the least dependence on bought instruments. No weapon, explosive or toxin content is given or intended.
Cross-references: A07 Ch1A (rebuilt length standard by seconds pendulum, mass and time); A04 Ch2 (forging, heat treatment, tempering colours) and A04 measurement and layout gauge increments (development/A04/); D01 Ch1 (iron production, source of the metal); development/MECHANICS-001.md and MECHANICS-002.md and development/TOOLMAKING notes (existing workshop notes, not re-read for this run); A06 Ch1 (timber beams, for the non-metal fit cases).

## 1. Purpose
Give a reader with a forge, files, a drill and some scrap steel a quantified way to (a) choose a tolerance that makes parts fit without over-working them, (b) express it in the standard ISO 286 vocabulary so drawings survive, (c) predict the effect of temperature, (d) make and read vernier and screw measuring tools, and (e) know how large the measurement error is.

## 2. Principles
1. Interchangeability is bought with tolerance, and tolerance costs labour. Specify the loosest tolerance that still works [S1].
2. The standard system sets tolerance width by size: bigger parts get wider bands. Width = grade multiplier × a unit i that grows with the cube root of size (section 7).
3. A fit is the pair (hole band, shaft band). Clearance fits turn, interference fits grip.
4. Every dimension changes with temperature: ΔL = αLΔT. A steel part 15 K warmer than the 20 °C reference is 100 × 11.7e-6 × 15 = 17.6 µm longer per 100 mm than its reference size (section 9).
5. A screw turns rotation into small, countable length. One turn of a pitch-p screw moves p; dividing the turn into n parts gives resolution p/n.
6. Resolution is not accuracy. A tool that reads 0.01 mm can still be off by 0.05 mm through wear, tilt (cosine error), offset (Abbe error) or heat.

## 3. Prerequisites
A length standard to compare against (A07 Ch1A: a pendulum-derived metre or inch, or any agreed reference rod kept in a case); filing, drilling, forging and heat treatment (A04); the arithmetic of this chapter.

## 4. Materials
Steel bar, rod and sheet (scrap leaf spring, axle, files), brass or bronze sheet for scales, hardwood for handles and cases, thread-cutting oil or tallow, fine abrasive (sand, crushed emery or crushed quartz), lapping carrier (lard or oil), a flat stone or glass as a starting reference, soot or red ochre in oil as marking dye.

## 5. Condition tiers
- **Standard** (supplies work): bought micrometers, vernier calipers, gauge blocks and a granite or cast surface plate; use the ISO 286 tables for the numbers in section 7. Calibrate against gauge blocks yearly.
- **Resource-constrained** (workshop, no bought gauges): make vernier scales and a screw micrometer from a threaded rod (section 12); flat reference by the three-plate method (section 12.3); check against a length standard from A07.
- **Emergency** (days, a few tools): go/no-go gauges only (section 12.4). A part either enters a hole-gauge pin or it does not. No numbers, still enforces interchangeability within about 0.05 mm.
- **Last resort**: fit each part to its mate by hand (select and mark pairs). Parts are not interchangeable; mark each matched pair with a punched number.

## 6. Method in one page
1. Decide the function (turn freely, slide, press together).
2. Choose the fit from Table 2 and the grade from Table 1 for the size.
3. Compute limits (section 7).
4. Choose a measuring tool whose resolution is at most one tenth of the tolerance (section 10).
5. Correct for temperature and check alignment errors (sections 9, 11).
6. Work parts to limits; test with go/no-go gauges or the screw micrometer.
7. Record the actual sizes on the batch sheet (section 14).

## 7. Tolerance, fits and limits (formulas, worked examples, tables)
**Formulas** (ISO 286 system as quoted in secondary sources, S1, S2, S3):
- Size D = geometric mean of the range limits, D = √(Dmin·Dmax), in mm.
- Tolerance unit i = 0.45·D^(1/3) + 0.001·D, in µm.
- Tolerance width T = k·i, with k = 10 (IT6), 16 (IT7), 25 (IT8).
- Hole basis: hole lower deviation 0 (letter H), upper deviation +T.
- Shaft upper deviation es: h = 0; g = −2.5·D^0.34; f = −5.5·D^0.41; e = −11·D^0.41; d = −16·D^0.44 (µm). Shaft lower deviation ei = es − T.
- Clearance min = hole min − shaft max; clearance max = hole max − shaft min.
(Only H, g, f, h shafts are used in this chapter.)

**Table 1 (computed by script; ISO tables round to a standard series, so the published value may differ by up to 1 µm)**

| Size range, mm | D, mm | i, µm | IT6, µm | IT7, µm | IT8, µm |
|---|---|---|---|---|---|
| 1–3 | 1.73 | 0.54 | 5.4 | 8.7 | 13.6 |
| 3–6 | 4.24 | 0.73 | 7.3 | 11.7 | 18.3 |
| 6–10 | 7.75 | 0.90 | 9.0 | 14.4 | 22.5 |
| 10–18 | 13.42 | 1.08 | 10.8 | 17.3 | 27.1 |
| 18–30 | 23.24 | 1.31 | 13.1 | 20.9 | 32.7 |
| 30–50 | 38.73 | 1.56 | 15.6 | 25.0 | 39.0 |
| 50–80 | 63.25 | 1.86 | 18.6 | 29.7 | 46.4 |
| 80–120 | 97.98 | 2.17 | 21.7 | 34.8 | 54.3 |
| 120–180 | 146.97 | 2.52 | 25.2 | 40.3 | 63.0 |
| 180–250 | 212.13 | 2.90 | 29.0 | 46.3 | 72.4 |
| 250–315 | 280.62 | 3.23 | 32.3 | 51.6 | 80.7 |
| 315–400 | 354.97 | 3.54 | 35.4 | 56.7 | 88.5 |
| 400–500 | 447.21 | 3.89 | 38.9 | 62.2 | 97.2 |

**Worked example 1 — 25 mm shaft in a 25 mm hole (range 18–30, D = 23.24).** Hole H7: T = 16 × 1.307 = 20.9 → 21 µm, so 25.000 to 25.021 mm. Shaft g6: es = −2.5 × 23.24^0.34 = −7.3 → −7 µm; T = 10 × 1.307 = 13 µm; ei = −20 µm, so 24.980 to 24.993 mm. Clearance min 25.000 − 24.993 = 0.007 mm, max 25.021 − 24.980 = 0.041 mm. Shaft f6: es = −5.5 × 23.24^0.41 = −20 µm, ei = −33 µm: 24.967 to 24.980 mm; clearance 0.020 to 0.054 mm. These match the commonly published 25 H7/g6 and H7/f6 deviations (+21/0, −7/−20, −20/−33) as remembered by the author; confirm against a printed ISO 286-2 table when one is available (unverified, section 19).

**Table 2 — fit choice (hole basis, 25 mm example, from script)**

| Fit | Behaviour | Clearance, µm | Use |
|---|---|---|---|
| H7/f6 | running, free | 20 to 54 | bearings, shafts with oil film, sliding on a shaft with lubrication |
| H7/g6 | sliding, close | 7 to 41 | slides, spigots, guides needing little play |
| H7/h6 | location | 0 to 34 | parts to be located, then clamped or pinned |

Hole basis is chosen because drills and reamers make a hole at fixed sizes; the shaft is turned or filed to suit. The reamer or the go-gauge pin is therefore the reference.

## 8. Choosing a grade by what you can actually make
Rough planning bands for hand-made work (ASSUMED from general workshop practice, not from a source): filing and forging to a scribed line holds about ±0.3 mm; careful filing to a marked line and caliper holds about ±0.1 mm; filing to a vernier holds about ±0.05 mm; lathe turning with a good screw-fed cross slide and a micrometer holds about ±0.02 mm; hand lapping can reach a few µm but only on small features. Compare with Table 1: for a 25 mm part, IT8 (33 µm) needs lathe-grade work; IT7 (21 µm) needs a lathe and a micrometer; tolerances below IT7 are not realistic without ground or lapped surfaces. Choose the largest grade your method can hold.

## 9. Thermal growth (formula, worked examples)
ΔL = α·L·ΔT with α (per K, ×10⁻⁶): steel 11.7, cast iron about 10.5, brass 18–19 (19 used), aluminium 23 [S4]. Cast iron value is approximate and unsourced.
- Example 1: a 100 mm steel part 5 K warmer than 20 °C is 100 × 11.7e-6 × 5 = 5.85 µm longer. A hand warms a part by 5–10 K in a minute, so for IT7 work let parts and gauges soak to the same temperature, and never measure with the part in the hand.
- Example 2: a 25 mm brass bush warmed 100 K grows 47.5 µm; the steel housing around it at the same temperature grows only 29.2 µm; the fit therefore tightens when brass is inside steel and heated. Aluminium in steel at 100 K: 57.5 vs 29.2 µm.
- Example 3 (shrink fit, steel on steel): bore 25 mm, interference 25 µm, assembly clearance 20 µm. Needed bore growth 45 µm; ΔT = 45e-3 / (11.7e-6 × 25) = 153.8 K, so heat the hub to about 174 °C from 20 °C. (Outer pre-heat only; if the shaft is chilled instead the ΔT is similarly large and ice-salt baths reach about −20 °C, which is far from enough on its own.) Do not exceed the tempering temperature of hardened parts (A04 Ch2 colours; a light straw is about 230 °C, UNVERIFIED here). Assembly must be done in seconds: the hub cools and grips as it touches the shaft.

## 10. Screw and vernier measuring tools (formulas, tables)
- Screw micrometer least count = pitch ÷ number of thimble divisions. Pitch 0.5 mm × 50 divisions = 10 µm. Pitch 1.0 mm × 100 divisions = 10 µm (spacing on a 13 mm thimble 0.41 mm, fine to engrave and read). Pitch 0.5 mm × 25 divisions = 20 µm, with 1.63 mm between marks (easier to mark by hand).
- Vernier: n divisions on the sliding scale span (n−1) divisions of the main scale; least count = main division ÷ n. Main division 1 mm: n = 10 → 0.1 mm; n = 20 → 0.05 mm; n = 50 → 0.02 mm.
- Pitch of a hand-made thread by counting: lay a rule along the thread and count N crests over length L; pitch = L/N, with error eL/N. 20 threads over 10.0 ± 0.05 mm: 0.5000 ± 0.0025 mm (0.5%). 40 threads over 20.0 ± 0.05 mm: ± 0.0013 mm. Count more threads to reduce error.
- Rule: choose a tool with least count at most one tenth of the tolerance. IT7 at 25 mm (21 µm) wants 2 µm, which no hand-made screw micrometer reaches; settle for one fifth to one third, and treat the result with the uncertainty of section 11.

## 11. Measurement errors (formulas, worked examples)
- **Cosine error**: a length L measured with the tool tilted by θ reads long by L/cosθ − L, which is about L(1 − cosθ) for small angles (exactly L(1/cosθ − 1); the script uses L(1 − cosθ), which is under 0.1% low at 2°).  L = 100 mm: 0.5° → 3.8 µm; 1° → 15.2 µm; 2° → 60.9 µm.
- **Abbe error**: error = a·tanφ, a = offset between the measured line and the scale line, φ = angular play. a = 50 mm, φ = 0.05° → 43.6 µm; a = 10 mm, φ = 0.05° → 8.7 µm. Calipers with a long jaw overhang have large a. Micrometers put the scale on the measuring line, which is why they are better.
- **Stack-up** of n independent tolerances: worst case = ΣT; statistical (root-sum-square) = √ΣT². Four parts each ±0.05 mm: worst ±0.200, RSS ±0.100 mm. Use worst case for safety-critical fits; RSS only when many parts are made and a small reject fraction is acceptable.
- **Straightedge sag**: a 30 × 40 × 1000 mm steel bar on end supports (40 mm vertical, E = 200 GPa, density 7850 kg/m³) sags 37.6 µm under its own weight (5wL⁴/384EI). A straightedge is therefore reliable only after the support points are placed correctly (tabulated positions are in standard references, not given here; UNVERIFIED) and is turned over to cancel sag.

## 12. Tools and how to make them
**12.1 Vernier scale.** Material: brass or hardened-and-tempered steel strip 1 mm thick. Steps: mark the main scale at 1 mm intervals from your length standard (A07). Cut the sliding scale with 20 divisions of exactly 19 mm total by dividers set with the main scale as a gauge (19 mm ÷ 20 = 0.95 mm each). Engrave with a scribe. Check: sliding scale 0 on main 0 must put the 20th line on main 19. Accuracy is limited by your dividing, about ±0.1 mm per mark by hand (ASSUMED); the vernier cannot be more accurate than the main scale it rides on, so check the main scale against the length standard along its whole length.
**12.2 Screw micrometer.** Cut or find a threaded rod and count the pitch (section 10). Make a matching nut by tapping a block (a tap is a threaded rod, hardened and notched to cut). Cut the thread on the rod and nut by whatever means exists (a die, a tap, or hand-filing against a thread template; screw cutting is a proposed D05 chapter). Fit a thimble with engraved divisions. Calibrate by closing the jaws on reference rods of known length (A07). Backlash is the enemy: always approach the part from the same direction, and keep light spring or nut pressure on the thread.
**12.3 Flat surface by three plates.** Three plates A, B, C are lapped against each other in rotation (A on B, B on C, C on A) with fine abrasive and oil or lard, swapping partners each round. Only a true plane can match both other plates in every combination; a concave or convex plate cannot, so the errors converge to flat. Check with soot or ochre dye: the number of contact points per 25 mm square shows flatness. This is a known practice [secondary summaries only; quantified flatness UNVERIFIED]. Plan two to three days per plate by hand; wear plates only a few µm per round once flat.
**12.4 Go/no-go gauges.** Turn a pin to the lower limit of the hole (go) and 21 µm larger (no-go) for 25 H7. Mark ends. The part is acceptable if the go pin enters and the no-go does not. For shafts, make a gap gauge (slot) in the same way. Test the gauges themselves with the micrometer, and re-test after each 50 uses.

## 13. Steps to make one matched shaft and bush (outline, to be tried and corrected)
1. Select H7/g6 for a 25 mm slide (Table 2). Hole 25.000/25.021; shaft 24.980/24.993.
2. Drill 24 mm, ream to 25.000–25.021 with a reamer made by hardening and stoning a taper (A04 Ch2). Check with go/no-go pins.
3. Turn the shaft 0.1 mm over, finish by file and fine abrasive strip to 24.980–24.993 using the micrometer.
4. Soak both at room temperature for 30 minutes; measure at three positions along and two angles; record.
5. Check fit by sliding; light drag acceptable, no rocking. If tight, lap the shaft in the bush with oil and fine abrasive, cleaning thoroughly after.

## 14. Writable batch sheet (print and copy)
Part ___ Date ___ Temperature ___ °C Standard used ___ Fit ___ Hole limits ___/___ Shaft limits ___/___ Tool ___ least count ___ Measured at 3 positions ___ ___ ___ Pass/fail ___ Initials ___ Gauge last checked ___.

## 15. Failure modes and troubleshooting
| Symptom | Likely cause | Check/fix |
|---|---|---|
| Parts fit when cold, bind when running | Thermal growth differs (section 9), too small a clearance | Move to f6 or raise the clearance; check materials pair |
| Different people measure different sizes | Hand heat, tool tilt, different pressure | Soak parts; use fixed pressure (ratchet or thin slip); average of 3 readings |
| Micrometer reading drifts | Thread wear, backlash, thimble loose | Approach from one direction; re-calibrate; replace nut |
| Shaft ovality | Chatter or uneven filing | Measure in two directions; rotate part during final strokes |
| Go-gauge passes, assembly still tight | Taper or bell mouth | Measure at both ends and middle |
| Flat plate rocks on dye test | Plates not lapped in rotation, or sag | Repeat three-plate rotation; support at 2 points set by test |

## 16. Maintenance
Oil steel tools lightly; keep gauges in a lined case; never use micrometer as a clamp; re-check gauges and screw tools against the length standard each season and after any drop; retire a no-go pin when worn to the go size.

## 17. Resource use and environment
Time: a hand-made micrometer is days of work; three plates is several days. Abrasive and oil are consumables. Environmental limits: a workshop that swings 10 K through a day changes a 100 mm steel part by 11.7 µm, so for IT7 work measure at the same time of day, away from the stove and sunlight, and soak parts. Humidity: oil films protect against rust on bare steel in damp months.

## 18. Risks
Hot-fit work: burns from heated hubs; stay clear of the bore when pressing. Filing and lapping: abrasive dust, wear dust masks or damp cloth; fine steel dust is flammable only as airborne cloud, unlikely at this scale. Grinding and turning: eye protection, hair and cuffs away from rotation. Hardened gauges chip; wear eye protection when striking. Specialist review needed: pressure vessels, wheel hubs, brakes and anything that carries a person; do not fit these by the tables here alone.

## 19. Sources and verification status
- S1 mechcodex.com, "Limits, Fits & Tolerances: ISO 286 Guide": tolerance unit formula, k = 10, 16, 25 for IT6, IT7, IT8, RSS stack-up. Fetched 2026-12-04, secondary source.
- S2 coplain.com hole-shaft fit calculator (search excerpt, 2026-12-04): shaft d, e, f, g, h deviation formulas. Also cobanengineering.com and edufacturing.com excerpts, same formulas for f and g. Secondary, search excerpts only.
- S3 ISO 286-1 / 286-2 themselves were NOT read. Table 1 is computed, not copied from the standard.
- S4 engineeringtoolbox.com "Linear Thermal Expansion Coefficients" excerpt (aluminium 23, brass 18–19) and a metals table excerpt (steel 11.7 for 1020/A36). Search excerpts only, 2026-12-04. Cast iron 10.5 is from memory, unverified.
- Checked: all arithmetic in sections 7 and 9–11 by script; the 25 mm H7/g6 and H7/f6 deviations match standard values from memory; hand-checks: straightedge sag 37.6 µm, shrink-fit ΔT 153.8 K, cosine error at 1° 15.2 µm.
- Unverified: ISO tables, wear and stability of hand-made screws, three-plate flatness, workshop capability bands (section 8), tempering colour temperature, straightedge support positions, all procedures (never tried), reamer making.
- No specialist or second-person review; no print proof; figure D05-F01 drawn once.

## 20. Proposed next chapters (not an approved plan)
Screw cutting and lead screws (change gears; the 20 TPI to 3 mm lead-screw ratio 127/300 = 127/100 × 20/60 is computed in the script), gears and tooth geometry, bearings and lubrication, shafts and keys, springs, belts and chains, lathe and drill construction from timber and scrap, sheet and wire drawing, hydraulic and pneumatic hand tools, gauge-block-free calibration, casting patterns and machining allowances, torque and strength of fasteners.
