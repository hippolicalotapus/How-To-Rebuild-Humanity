# A07 Chapter 1A — Rebuilding the standards: length from the seconds pendulum, mass and volume from water, time from the day

Status: DRAFT. Develops Vol07 Ch1 Part 5 (sections 5.1, 5.3, 5.4, 5.5) and Pass-3 addenda F, G, H. Original text is preserved unchanged in the archive; nothing here replaces it. All numbers in the tables come from review/calc/A07_standards_calc.py (run 2026-12-03, all assertions pass). Equation-of-time values were compared with one published table only. No physical test has been done; no specialist (metrology) review. NOT publication-approved.

## 1. Purpose
To let a community with no surviving instruments recreate a length, a litre, a kilogram and a second that agree with each other to about 0.1 to 0.5 per cent, and to know how good each one is. Part of the aim is agreement between villages: a standard that two communities can rebuild separately and then find equal is worth more than a precise private one.

## 2. Principles
1. **Pendulum.** For small swings, period T (one full out-and-back, seconds) and length L (metres, pivot to centre of mass) satisfy **L = g T² / (4π²)**, g in m/s². For T = 2 s (one beat per second, each swing one way takes 1 s): L = g/π² = 0.994 m at g = 9.81.
2. **Gravity varies by place.** g rises from 9.780 m/s² at the equator to 9.832 at the poles, and falls 0.0031 m/s² per 1000 m of height. So the "seconds pendulum" is 0.9910 m at the equator and 0.9962 m at the pole; it is **not** exactly a metre anywhere. The original statement "within 0.6% of the metre, about ±0.3% with latitude" checks out.
3. **Length error is twice the timing error.** L is proportional to T², so a 0.1% error in T gives 0.2% in L.
4. **Water ties volume to mass.** 1000 cm³ (a 10 cm cube) of pure water at 4 °C has a mass of 1000 g (to about 0.003%). At 20 °C it is 998.2 g.
5. **A balance compares, it does not measure.** Equal arms give equal readings both ways; unequal arms are exposed by swapping pans and cancelled by double weighing (Section 7D).
6. **Time comes from the sun.** The apparent solar day (noon shadow to noon shadow) is not 24 h exactly: it runs about 22 s short (mid September) to 28 s long (late December) of the mean day (Table 8). Averaged over a year it is the 86,400 s day that clocks keep.

## 3. Prerequisites
Original Vol07 Ch1 Parts 1 to 3 (arithmetic, similar triangles) and Part 5. A04 measurement basics. A table of squares is not needed; the arithmetic is multiplication and division only. A stable day of weather with a still, sheltered room or barn for the pendulum.

## 4. Materials
- Dense compact bob: a lead, stone or iron ball, 3 to 5 cm across (a hard-wood ball is acceptable but long to settle). Mass at least 0.25 kg.
- Non-stretching cord: waxed flax, silk or fine braided wire about 1.1 m. Not elastic string.
- Rigid support: a beam or a stout peg driven in a masonry wall; pivot = a sharp edge (a knife-edge notch or two nails the cord passes between) so the swing point is definite.
- A water clock (Section 5), a timekeeper's tally sticks or a bead string for counting cycles.
- For volume and mass: a hardwood or sheet metal box; scribe, square, ruler; clean water; thermometer if available.
- For the balance: straight rigid beam (about 50 cm), two matched pans, knife edge pivot, plumb line, a set of stones to be weighed.

## 5. Tools and how to make them (no manufactured part required)
**A. Pendulum rig.** Fix the support so the pivot edge cannot move (any play shows as a changing period). Tie the bob with a short loop through a hole or in a net so the cord's end is at the bob's top; after trimming, measure to the bob's centre. Mark a vertical reference with a plumb line behind the bob so the swing angle can be judged: for the swing to stay under 5° the bob must move less than about 9 cm each side of the plumb line on a 1 m cord (L sin 5° = 0.087 m).
**B. Cycle counter.** One person says "out" at each time the bob passes the plumb line going the same direction and drops a pebble in a bowl every 10th; count the pebbles. Switch counter and timer at half time to cancel personal bias.
**C. Water clock for short intervals (to catch 100 to 300 cycles).** A large pot with a small hole near the base, an overflow pipe holding the level constant, and a catch jar. Make the hole by a hot, round nail through thin clay or soft metal; the jar fills at constant rate while the level is held. Calibrate by the pendulum itself (which is why the scheme is circular and must be closed by the day count in Section 7C).
**D. Equal-arm balance.** A beam with centre pivot and two end pivots on knife edges; test by swapping pans (Section 7D). Pans on three-cord hangers so they cannot tilt.
**E. Water cube.** A tight-jointed box with inside 10.0 cm each way. Check the inside dimensions at 9 points with a straight stick and a ruler; each side error of 1 mm in 100 mm is 3.0% in volume (Table 5), so aim for 0.2 mm (0.6%). Better: fill with water and weigh against a balanced reference, see 7B.

## 6. Substitutions
- No lead: a stone tied in a net of cord. Keep the knot at the top of the bob and measure to the visual centre of the stone; the error is a few mm, so repeat with a different stone and average.
- No water clock: use the day count (7C). No cord: use hair or thread from several strands; wet cord changes length so keep it dry.
- No thermometer: assume 20 °C indoors; the error in water density between 15 and 25 °C is 0.2% (Table 5), within the budget.
- No sun (overcast): the pendulum counts itself; keep a continuous tally and re-calibrate on the next clear noon.

## 7. Procedure (standard conditions)
**A. Build the seconds pendulum.**
1. Hang the bob about 1.00 m below the pivot.
2. Swing it through **5° or less**, in one plane, with no cone. Start by releasing it from a thread you burn or cut, not by pushing.
3. Count cycles over a measured interval (7C or a water clock). Record N, the interval, and who was timer.
4. Shorten or lengthen the cord until N cycles take N × 2 s. Measure pivot to bob centre: that is L (about 0.994 m at 53° N).
5. Add the **bob size correction** (Table 4) if the bob is large: effective length = measured centre distance + (2/5) r²/l for a sphere of radius r. A 5 cm radius bob is 1.0 mm too short on a metre cord: the pendulum swings as if 1 mm longer.
6. Mark the length on a hardwood rod with two knife cuts at the pivot and the centre of the bob. This rod is the **master length** of 0.994 m (at 53.5° N; use Table 2 for your latitude). A metre is the rod length ÷ 0.9941, i.e. add 0.6% (5.9 mm).

**B. Mass and volume from the water cube.** Fill the cube with water at a known temperature; weigh it against stones on the balance; the water is 1000 g × the density in Table 5. Make the "kilogram" stone equal to this water (less the empty box). Halve successively (500, 250, 125 …) or use 1-2-5 sets.

**C. Calibrate the second from the day.** (1) Find local solar noon: the moment the shadow of a plumb line or vertical stick is shortest, lying true north-south. (2) Keep the pendulum running with a continuous tally (bead string, one bead per 100 cycles) across N whole days, from one noon mark to another N days later. (3) The true interval is N × 86,400 s plus the change in the equation of time between the two dates (Table 8, in seconds, positive EoT = sun ahead of the clock; interval = N × 86,400 − (EoT_end − EoT_start)). (4) Frequency = cycles ÷ interval; the target is 0.5 cycles per second (43,200 cycles per 86,400 s). Adjust the cord and repeat. Example: over 10 days a ±60 s noon-marking error is 0.007% in T and 0.014% in L (Table 6 logic: 60 ÷ 864,000 = 0.0069%). The accuracy is then set by the EoT table (±0.5 min = ±30 s, i.e. 0.0035% over 10 days). The shadow edge is blurred by the sun's width (about 0.5°), so average the marks from before and after noon rather than trusting the shortest shadow alone (method of equal shadow lengths; not yet tested).

**D. Proving and using a balance.** Put the same stones on each pan in turn. Single weighing error with arms 20 and 21 cm and a true 1 kg: reads 1.050 kg or 0.952 kg. **Gauss double weighing:** weigh the goods once on the left, once on the right, true mass = √(m₁ × m₂). Example: m₁ = 1.050, m₂ = 0.952 → √(1.0000) = 1.000 kg. The plain average (1.050 + 0.952)/2 = 1.001 kg is already within 0.12%, 40 times better than the 5% single-weighing error.

## 8. Four operating conditions
- **Standard:** survey g by latitude from Table 2; build the pendulum; calibrate by day count over a month; water cube check with temperature; double-weigh. Record all in the record book (Vol07 Ch6).
- **Resource-constrained:** no thermometer; one pendulum timed against a water clock; accept ±0.5% on length; mass by the cube only; check the master rod by comparing with any surviving ruler (keep the ruler as master if it exists, as the original says).
- **Emergency:** only a short interval is needed, e.g., a market dispute. Take a 2-second pendulum from a known length of cord, count 100 cycles with two people, make a rod 99.4 cm long (±1%). Do not call it a standard; use it as a witness only.
- **Last resort:** body units with a single named reference person's measure (original 5.1B); cube of water as the only mass standard.

## 9. Tables and formulas (worked examples)
Formula for the seconds pendulum (T = 2 s): L = g/π². Example, Edmonton, latitude 53.5° N, 700 m: g = 9.8116; L = 9.8116 ÷ 9.8696 = **0.9941 m**.

**Table 2: Seconds-pendulum length (calculated; free-air altitude correction only; local anomalies of ±0.0005 m/s² ≈ ±0.05% not included).**
| Latitude | Height (m) | g (m/s²) | L (m) |
|---|---|---|---|
| 0° | 0 | 9.7803 | 0.9910 |
| 30° | 0 | 9.7932 | 0.9923 |
| 45° | 0 | 9.8062 | 0.9936 |
| 49° | 0 | 9.8098 | 0.9939 |
| 53.5° | 0 | 9.8138 | 0.9943 |
| 53.5° | 700 | 9.8116 | 0.9941 |
| 60° | 0 | 9.8192 | 0.9949 |
| 90° | 0 | 9.8322 | 0.9962 |

**Table 3: Large swings (amplitude correction).** T = T₀(1 + θ²/16); exact values from the exact series.
| Swing θ | Series, % | Exact, % | L too long if not corrected, % |
|---|---|---|---|
| 2° | 0.008 | 0.008 | 0.015 |
| 5° | 0.048 | 0.048 | 0.095 |
| 10° | 0.190 | 0.191 | 0.381 |
| 15° | 0.428 | 0.430 | 0.860 |
| 20° | 0.762 | 0.767 | 1.534 |
| 30° | 1.714 | 1.741 | 3.482 |
The original Pass-3 percentages (0.05, 0.19, 0.43, 0.76% for 5, 10, 15, 20°) are reproduced for the **period**; the **length** error is twice that (Principle 3). Sets 5° as the upper working limit.

**Table 4: Bob size (sphere on a thin cord, l = 0.994 m).** Effective length = l + (2/5) r²/l.
| Radius r | Extra mm | % of L |
|---|---|---|
| 1 cm | 0.04 | 0.004 |
| 2.5 cm | 0.25 | 0.025 |
| 4 cm | 0.64 | 0.065 |
| 5 cm | 1.01 | 0.101 |
| 7.5 cm | 2.26 | 0.228 |
The original advice (bob under 1/10 of the cord length, i.e. diameter under 10 cm) gives up to 0.1%; correct for it or use a smaller bob.

**Table 6: Timing error budget** (start and end each ±e seconds, random, N cycles of 2 s). dL/L = 2·√2·e/(2N).
| e (s) | N = 100 | N = 300 | N = 1000 |
|---|---|---|---|
| 0.1 | 0.14% | 0.05% | 0.014% |
| 0.2 | 0.28% | 0.09% | 0.028% |
| 0.3 | 0.42% | 0.14% | 0.042% |
For 0.1% in L with e = 0.2 s you need about **283 cycles** (about 570 s). The original: "100 cycles ≈ 200 s, 0.1% is good" is optimistic by a factor of two to three for unaided human timing.

**Table 5: Mass of 1000 cm³ of pure water** (formula of Tanaka et al. 2001, as reproduced from memory in the script; assertions agree with 999.97 g at 4 °C, 998.21 g at 20 °C, 999.70 at 10 °C).
| °C | g |
|---|---|
| 0 | 999.8 |
| 4 | 1000.0 |
| 10 | 999.7 |
| 15 | 999.1 |
| 20 | 998.2 |
| 25 | 997.0 |
| 30 | 995.6 |
| 40 | 992.2 |
Side error of the cube: 1 mm in 100 mm gives +3.03% volume; 0.2 mm gives +0.6%.

**Table 7: Horizontal sundial hour lines, latitude 53.5° N.** tan a = sin(lat) × tan(15° × h), a measured from the noon line, h hours from noon. The formula is from the original 5.4 and is confirmed by the script.
| Hours from noon | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Angle a | 12.2° | 24.9° | 38.8° | 54.3° | 71.6° | 90.0° |
Example: h = 3: tan a = 0.8039 × tan 45° = 0.8039; a = 38.8°.

**Table 8: Equation of time and the length of the apparent day.** Approximate formula EoT(min) = 9.87 sin 2B − 7.53 cos B − 1.5 sin B, B = 360°(n − 81)/364 (n = day of year); checked against four published values (sundials.co.uk): errors of 0.3, 0.15, 0.02, 0.2 min, so treat as ±0.5 min. Positive EoT: the sun is ahead of the clock.
| Date | EoT, min (approx) | Apparent day − 86,400 s (approx) |
|---|---|---|
| 13 Feb | −14.6 (published −14.3 on 15 Feb) | |
| 14 May | +3.8 | |
| 26 Jul | −6.2 | |
| 30 Oct–5 Nov | +16.5 (published +16.4 on 5 Nov) | |
| 1 Jan | | +26.8 s |
| 21 Mar | | −18.8 s |
| 21 Jun | | +12.6 s |
| 15 Sep | | −22.4 s |
| 22 Dec | | +28.2 s |
This confirms the note in 5.4 that "hour = 1/24 of a day" is a mean day; a single noon-to-noon interval is off by up to about half a minute.

**Table 9: Boiling point and altitude** (International Standard Atmosphere pressure; Antoine equation for water; calculated):
| Height | 0 m | 300 | 645 | 1000 | 1500 | 2000 | 3000 |
|---|---|---|---|---|---|---|---|
| °C | 100.0 | 99.0 | 97.9 | 96.7 | 95.0 | 93.4 | 90.0 |
The original "about 1 °C per 300 m" holds (3.3 °C per 1000 m at the low end). Do not use boiling water as the 100 °C mark in the prairies without correcting; use melting ice (0 °C, independent of height) as the primary mark.

## 10. Inspection and tests
- Repeat the pendulum count three times: acceptable if the results agree within 0.2%.
- Reverse the beam (Gauss) and verify that single readings multiply to the true mass squared.
- Check pendulum and cube against each other: a "kilogram" from the cube and a "metre" from the pendulum are independent; the check is that the cube's inside side is 10.00 cm ± 0.02 when measured by the pendulum rod divided by 99.4.
- Compare with any surviving ruler: agreement within 0.5% means all is plausible; larger means find the blunder.

## 11. Failure modes and troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| Period changes over minutes | Loose support, cord creeping through knot | Re-seat pivot edge; seize cord |
| Bob traces an ellipse | Released with sideways push | Re-release from rest; start with a cut thread |
| Count gets ahead by 1 each ~100 | Counting both passes through the plumb line | Count only same-direction passes |
| Length 1% short at 100 cycles in 200 s | Timer reaction error (Table 6) | Count 300 cycles; rotate timers |
| Water mass 3% high | Cube bulged or sides measured loosely | Re-measure; use weigh-and-correct (7B) |
| Balance reads different swapped | Unequal arms | Double weighing; or file/adjust the arm |
| Dial reads wrong by minutes | Equation of time | Add Table 8 correction |

## 12. Maintenance
Re-check the pendulum rod each year against the water cube. Store the master rod in a sealed chest in a room of steady damp (wood changes length with moisture by roughly 0.1 to 0.3% across the grain, less along the grain; unverified here). Keep a duplicate in a second village.

## 13. Resource use
A day of two people and a few hundred grams of lead or stone. No fuel. The water cube needs about 1 L of clean water.

## 14. Environmental limits
Pendulum: draft-free, no cold-induced cord shrinking (cord length changes with humidity; check after wet weather). Water cube: water at 0 °C freezes and expands about 9%; do not leave filled. The balance: wind rules out outdoor use.

## 15. Risks
Low. Dropping a 0.25 kg bob on a foot; falling beam. A lead bob should not be filed or heated in an unventilated room (lead dust and fume): use stone or iron if lead is not already cast, and wash hands. Any plan to melt lead needs its own safety review.

## 16. Cross-references
Original Vol07 Ch1 Part 5; Pass-3 addenda F, G, H; Vol07 Ch5 (calendar, noon and latitude by the sun); Vol07 Ch6 (record book, master references); Vol08 Ch3 (market weights and measures, as cited by the original); A05 Ch1A (the 0.994 m pendulum and bucket measurement); A01 (water measurement); A04 (measurement tools).

## 17. Corrections and clarifications proposed (originals unchanged; see CORRECTION-REGISTER)
- C-A07-1: Add that length error = twice the period error and that 0.1% in L needs ~283 cycles for ±0.2 s timing. Original text (Pass-3 G) says 100 cycles and "0.1% is good".
- C-A07-2: Part G percentage list is for the period; clarify.
- C-A07-3: State that the apparent solar day varies from about −22 s to +28 s of 86,400 s, so noon-to-noon counts need the Table 8 correction.
No numerical error was found in the original conversions of Part 5 and Addendum H, which were recomputed (fathom 1.8288 m, rod 5.0292 m, Gunter chain 20.1168 m, furlong 201.168 m, psi 6.8948 kPa, short ton 907.18 kg, 1 horsepower 745.7 W; 5 acres = 2.02 ha; 1 acre = 63.6 m square).

## 18. Sources and verification status
- Pendulum formula, series, AGM exact form: standard mechanics (not source-checked here beyond internal consistency; exact AGM and the series agree to 0.002% at 5°).
- WGS84 gravity formula (Somigliana form) and free-air gradient 3.086e-6 s⁻²: standard geodesy values entered from memory; **unverified against a primary source in this run**. Standard gravity 9.80665 m/s² is the conventional value.
- Water density: Tanaka et al. 2001 formula, coefficients entered from memory; checked only against remembered table values. Unverified against primary source.
- Equation-of-time extremes: https://www.sundials.co.uk/eot (fetched 2026-12-03) lists −14m16 (15 Feb), +16m22 (5 Nov), +3m44 (15 May), −6m24 (25 Jul). The USNO page https://aa.usno.navy.mil/faq/eqtime (2026-12-03) confirms the effect is up to about 16 minutes. The approximate formula is from memory; agreement is within 0.31 min.
- Antoine constants for water (8.07131, 1730.63, 233.426) entered from memory; the 100.0 °C at 101.325 kPa assertion passes.
- Level: Draft; calculation-checked by author; partially source-supported. No independent re-run, no physical test, no metrology review.

## 19. Open items
Physical test of the whole procedure with real cord and bob; check g locally (e.g. Alberta gravity survey); verify Tanaka and WGS84 coefficients; a worked noon-to-noon calibration schedule with real dates; a second figure (balance double weighing); a printable record form.

## 20. Standard-element check
Purpose 1; principles 2; prerequisites 3; materials 4; tools 5; substitutions 6; steps 7; drawings (Figure A07-F01); measurements, formulas and worked examples 9 and 7; inspection 10; failure modes and troubleshooting 11; maintenance 12; resource use 13; environmental limits 14; risks 15; cross-references 16; sources and verification 18; operating conditions 8.
