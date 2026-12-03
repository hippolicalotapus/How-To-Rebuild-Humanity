# C04 Chapter 2. Extreme solar storms: radio, navigation and timekeeping when the ionosphere is disturbed

Status: DRAFT, not specialist reviewed, not field tested. Verification tags: [S] taken from a source named in section 21; [C] arithmetic by script (review/calc/C04_ch2_calc.py) and checked by hand where stated; [A] assumed value or planning choice; [U] unverified or not looked up.
Builds on C04 Chapter 1 (warning window, effects, household and community plan). Does not duplicate C03 (electromagnetic and grid disruption) or A07 (science and education); see section 21.

## 1. Purpose
After a large solar flare, a radiation storm or a geomagnetic storm, three things people rely on quietly change: long-distance radio (HF, 3 to 30 MHz) fades or fails; satellite navigation (GPS and similar) becomes less accurate or unavailable for hours to days [S: NOAA scales page read for Chapter 1]; and the time signal that many clocks depend on may be lost if the grid or network is down. This chapter gives a reader with no electronics and no internet:
1. A way to judge, from the size of a flare and the time of day, which HF frequencies will be damaged and for how long (sections 9 and 10).
2. A way to find out how exposed their own location is, by computing geomagnetic latitude (section 11).
3. A way to find latitude, longitude and local time using only the Sun, a stick, a watch and printed tables (sections 12 to 14).
4. A way to keep a community message chain working with line-of-sight radio or runners when long-distance radio is unreliable (section 15).

## 2. Principles
1. HF radio works by bouncing off the ionosphere. On the way up and down the signal passes through the lowest layer, the D layer (about 50 to 90 km), where energy is absorbed [S: NOAA D-RAP documentation]. Anything that adds electrons to the D layer raises absorption.
2. A solar X-ray flare does this on the sunlit side of Earth at the speed of light, most strongly where the Sun is overhead, and not at all on the night side [S].
3. Energetic solar protons do it near the geomagnetic poles, on day and night sides, for hours to days [S].
4. Lower frequencies are absorbed much more than higher ones. NOAA gives absorption at frequency f as A(f) = (f0/f)^1.5 × A(f0) [S]. Moving up in frequency is the first remedy; if no frequency works, wait or use another medium (section 15).
5. Navigation by Sun, stars, landmarks and a magnetic compass does not use the ionosphere at all. A geomagnetic storm moves a compass needle by a small, local amount (Chapter 1 section 11). The Sun method is therefore the independent check.
6. No method here replaces an official alert. If a space-weather service is still reachable, its numbers beat any estimate made by hand.

## 3. Prerequisites
- Chapter 1 sections 7 to 9 (flare classes, Kp, NOAA scales).
- Ability to use a scientific calculator, or the lookup tables in this chapter (no calculator needed for Tables 1 to 7).
- A watch or clock, even a poor one, and a way to write dates.
- For section 15: a battery or hand-crank radio receiver, or a licensed or emergency-authorised transmitter, per local law [U: authorisation rules not researched].

## 4. Materials
- Straight, rigid stick or pipe at least 1 m long, plumb line (cord with a weight), board or flat ground at least 6 m long, tape or marked string, pencil, paper, small stones or pegs.
- Printed copy of Tables 1 to 7 and the log in section 18.
- A watch. Any error in the watch limits the longitude result (section 14).
- Optional: a second watch, to compare drift over days.

## 5. Tools and how to make them
Gnomon (sun stick) [no purchased part needed]:
1. Choose open, level ground that is sunny from two hours before to two hours after midday. Check level by laying a straight board and pouring a little water on it: if it runs to one end, shim that end until it stays put.
2. Drive or stand the stick upright. Check vertical with the plumb line from two directions at right angles; adjust until the stick is parallel to the line in both. Tamp earth or stack stones to hold it.
3. Measure the stick height H from the ground to the tip (not to the top of any cap). Record to the nearest millimetre if possible. Use H = 1.000 m in the tables; if your stick is another height, divide each measured shadow by H before using Table 5.
4. Mark the ground with a peg at each shadow tip (section 12). Measure shadow length s from the foot of the stick to the tip of the shadow.
Never look at the Sun. Read the shadow only.
Substitution: any fixed vertical object (post, wall corner, chimney) works if you measure its height and the ground is level. A slope in the ground changes the result; if the slope is more than a few centimetres over the shadow length, move.

## 6. Substitutions
- No tape: knot a cord at 0.1 m intervals using a stick of known length; any stick can be calibrated against a person's measured arm span only as a last resort [A].
- No watch: shadows still give local noon without any clock (shortest shadow), so latitude still works; longitude does not [C].
- No printed tables: use the formulas in sections 9 to 14 and a slide rule or log tables (A07).
- No stick: use the shadow of a standing person whose height you know; accuracy falls because the person moves.

## 7. Terms and numbers in plain words
- HF: high frequency, 3 to 30 MHz [S].
- D layer: lowest ionosphere layer, 50 to 90 km, where most HF absorption occurs [S].
- Sub-solar point: the place on Earth where the Sun is directly overhead.
- Zenith angle χ: angle from straight overhead to the Sun. Altitude a = 90° − χ.
- HAF, highest affected frequency: NOAA's frequency at which one vertical pass through the ionosphere loses 1 dB; lower frequencies lose more [S].
- dB: decibel. A loss of 3 dB is about half the power; 10 dB is one tenth; 20 dB is one hundredth. [standard; not source-specific]
- SEP, solar energetic particle (proton) event; PCA, polar cap absorption, the HF loss over the poles caused by it [S].
- Declination (δ): the Sun's latitude on the sky, angle north (+) or south (−) of the equator, changing through the year (Table 4). Not the same as magnetic declination of a compass.
- Equation of time (E): the difference between true solar noon and clock noon at the same location, in minutes, caused by Earth's orbit; positive means the Sun crosses the meridian earlier than the mean sun (Table 4).
- Geomagnetic latitude: latitude measured from the geomagnetic pole instead of the rotation pole (section 11).

## 8. Steps. Standard conditions (alerts, power and some information still available)
1. Before any alert: read Chapter 1 section 8 steps 1 and 2, then compute your geomagnetic latitude (section 11) and write it on the log.
2. Build and test the gnomon on a sunny day (sections 5 and 12). Do one trial determination of latitude from a known place; record the error. A trial before an emergency tells you your real accuracy.
3. On an alert for an X-class flare: look up the HAF for the flare size (Table 1), adjust for the Sun's zenith angle at your location (Table 2), and mark on the radio log which frequencies are above and below it.
4. Move planned HF contact to frequencies above the HAF if power and gear allow; send short messages; repeat at the estimated recovery time (Table 1 last column).
5. On a radiation (S) alert: expect HF loss on high-latitude paths for the duration in Table 3; do not plan HF paths that cross the polar cap area (section 10).
6. Keep a paper log of every transmission and reception (section 18).

## 9. Flare effect on HF: formulas, worked examples, tables
Formulas [S: NOAA D-RAP documentation, read 2026-12-04]:
- Highest affected frequency at the sub-solar point: HAF = 10 × log10(flux) + 65 MHz, with flux in W/m² (flare class value).
- Away from the sub-solar point: HAF(χ) = HAF × (cos χ)^0.75, falling to zero at the day-night boundary.
- Absorption at another frequency: A(f) = (HAF/f)^1.5 dB (HAF is where A = 1 dB).
- Oblique paths: divide the vertical absorption by sin α, α being the elevation angle of the path above the horizon [S].
- Statistical recovery time after the X-ray peak: for X-ray flux F (W/m²) between 10^-5.0 and 10^-3.3, t = 32.19 × (log10 F)² + 323.45 × log10 F + 837.2 minutes; above 10^-3.3, t = 100 × log10 F + 450 minutes [S].

Worked example 1 (X1 flare at the sub-solar point). F = 1×10^-4 W/m². log10 F = −4. HAF = 10 × (−4) + 65 = 25 MHz. At 10 MHz, A = (25/10)^1.5 = 2.5^1.5 = 3.95 dB. At 5 MHz, A = 5^1.5 = 11.18 dB. At 3.5 MHz, A = (25/3.5)^1.5 = 19.09 dB. Recovery t = 32.19 × 16 − 323.45 × 4 + 837.2 = 515.04 − 1293.80 + 837.20 = 58.44 min, about an hour [C, hand re-derived].

Worked example 2 (X5 flare at Edmonton local noon, 3 December). Zenith angle χ = latitude − declination = 53.55° − (−22.0°) = 75.55° (declination −22.0 for 3 December, script T8/T10; [C]). HAF(sub-solar) for X5 = NOAA stated value 30 MHz (the log formula gives 31.99, a 2 MHz difference; the table value is the one NOAA states and is used here). cos 75.55° = 0.2495; 0.2495^0.75 = 0.353. HAF here = 30 × 0.353 = 10.6 MHz. At 5 MHz, A = (10.6/5)^1.5 = 3.1 dB; at 3.5 MHz, 5.3 dB [C]. Lesson: a high winter Sun and a northern site reduce the X-ray effect strongly at midday compared with the sub-solar point.

Table 1. Sub-solar HAF and recovery time by flare size. [C from formulas; "NOAA stated" values are from the D-RAP documentation]

| Flare | Flux W/m² | HAF from formula, MHz | HAF NOAA stated, MHz | Recovery from peak, formula, min | NOAA stated, min |
|---|---|---|---|---|---|
| M1 | 1.0e-5 | 15.0 | 15 | 24.7 | 25 |
| M5 | 5.0e-5 | 22.0 | 20 | 41.5 | 40 |
| X1 | 1.0e-4 | 25.0 | 25 | 58.4 | 60 |
| X5 | 5.0e-4 | 32.0 | 30 | 120.2 | 120 |
| X10 | 1.0e-3 | 35.0 | not stated | 150.0 | not stated |
| X20 | 2.0e-3 | 38.0 | not stated | 180.1 | not stated |

For X10 and X20 the values are extrapolated by NOAA's formulas beyond the rows NOAA lists; treat as [A]. HAF values above 30 MHz mean even the top of the HF band is affected at the sub-solar point.

Table 2. HAF at a given zenith angle χ, MHz (HAF × cos χ^0.75). [C]

| χ (degrees) | M5 | X1 | X5 (30 MHz at sub-solar) |
|---|---|---|---|
| 0 | 20.0 | 25.0 | 30.0 |
| 30 | 18.0 | 22.4 | 26.9 |
| 45 | 15.4 | 19.3 | 23.1 |
| 60 | 11.9 | 14.9 | 17.8 |
| 75 | 7.3 | 9.1 | 10.9 |
| 85 | 3.2 | 4.0 | 4.8 |

Table 3. Absorption in dB at the sub-solar point (vertical), X1 flare (HAF 25 MHz), and illustrative polar-cap absorption. [C]

| Frequency MHz | X1 flare A(f), dB |
|---|---|
| 3.5 | 19.1 |
| 5 | 11.2 |
| 7 | 6.8 |
| 10 | 3.9 |
| 14 | 2.4 |
| 18 | 1.6 |
| 21 | 1.3 |
| 25 | 1.0 |
| 30 | 0.8 |

See drawing C04-F02 (development/illustrations/C04/C04-F02-hf-absorption-vs-frequency.svg) for curves for M1, X1 and X5.

## 10. Radiation-storm effect on HF at high latitude
Formulas [S: NOAA D-RAP documentation, citing Sauer and Wilkinson 2008, which was not read]:
- Daytime absorption at 30 MHz: Ad = 0.115 × sqrt(J) dB, J being the proton flux above 5.2 MeV (particles per cm²·s·sr). Night: An = 0.020 × sqrt(J'), J' flux above 2.2 MeV.
- Frequency scaling: A(f) = (30/f)^1.5 × A(30 MHz).
- Minimum duration of the event: Dur = 24.235 × log10(J10/15) hours, J10 being the flux above 10 MeV in pfu (particles per cm²·s·sr); the formula was fitted to the 30 largest events in 1997 to 2003 [S] and is a minimum, not a guarantee.

Worked example 3 (illustrative flux, J ASSUMED = 1000). Ad = 0.115 × sqrt(1000) = 0.115 × 31.62 = 3.64 dB at 30 MHz. At 10 MHz: 3.64 × 3^1.5 = 3.64 × 5.196 = 18.9 dB. At 5 MHz: 3.64 × 6^1.5 = 53.4 dB, which is a total loss of HF at that frequency. Flux of 10 000 would give 11.5 dB at 30 MHz and about 60 dB at 10 MHz [C]. [A: J values are examples. In a real event J must be measured; no observer without instruments can know it.]

Worked example 4 (duration). A flux J10 of 1000 pfu (NOAA S3 level lower bound) gives Dur = 24.235 × log10(1000/15) = 24.235 × 1.824 = 44.2 hours; 100 000 pfu (S5 lower bound) gives 92.7 hours [C]. These are minimum event durations from one empirical fit.

What is not known to this chapter: the latitude at which polar-cap absorption stops. NOAA says the polar region size depends on geomagnetic activity (Kp) [S] but gives no simple latitude, and the numerical model was not read [U]. For central Alberta (geomagnetic latitude about 60°, Table 6) assume HF paths that run north of your own station are at risk during an S-scale event, and plan on loss of HF for days [A].

## 11. Geomagnetic latitude: formula, worked example, table
Why it matters: auroral ovals and the reach of storm effects are organised around the geomagnetic poles, not the rotation poles. NOAA's scales list aurora latitude by storm level in geomagnetic latitude (Chapter 1 Table 1), and "bands of greatest [auroral] activity occur between 15° and 25° from the geomagnetic poles" [S: NCEI page], which is geomagnetic latitudes of about 65° to 75°.

Formula (spherical trigonometry for a centred dipole): sin φm = sin φ × sin φp + cos φ × cos φp × cos(λ − λp), where φ and λ are the site's latitude and longitude (east positive, west negative) and φp, λp the geomagnetic pole. For the 2025 pole NOAA/NCEI gives 80.79° N geocentric (80.85° N geodetic), 72.76° W [S: WMM2025 coefficients at 2025.0, NCEI page read 2026-12-04]. The pole moves slowly; the 2025 value is used here without projection [A].

Worked example 5 (Edmonton, 53.55° N, 113.49° W). φp = 80.79°, λp = −72.76°; λ − λp = −113.49 − (−72.76) = −40.73°. sin 53.55° = 0.8040; sin 80.79° = 0.9871; cos 53.55° = 0.5946; cos 80.79° = 0.1602; cos(−40.73°) = 0.7580. sin φm = 0.8040 × 0.9871 + 0.5946 × 0.1602 × 0.7580 = 0.7937 + 0.0722 = 0.8659. φm = asin(0.8659) = 60.0° [C, script; arithmetic here is rounded]. Geocentric versus geodetic latitude differ by up to about 0.19° (11.5 arcminutes at 45°) [standard value]; this is ignored.

Table 6. Geomagnetic latitude from the 2025 pole (centred dipole). [C; sites with approximate coordinates, not surveyed]

| Place | Latitude | Longitude | Geomagnetic latitude |
|---|---|---|---|
| Yellowknife | 62.45 N | 114.37 W | 68.5 |
| Fort McMurray | 56.73 N | 111.38 W | 63.4 |
| Edmonton | 53.55 N | 113.49 W | 60.0 |
| Red Deer | 52.27 N | 113.81 W | 58.7 |
| Calgary | 51.05 N | 114.07 W | 57.5 |
| Lethbridge | 49.69 N | 112.84 W | 56.3 |
| Winnipeg | 49.90 N | 97.14 W | 58.1 |
| Toronto | 43.65 N | 79.38 W | 52.8 |
| Miami | 25.76 N | 80.19 W | 34.9 |
| London, UK | 51.51 N | 0.13 W | 53.4 |
| Reykjavik | 64.15 N | 21.94 W | 68.8 |
| Moscow | 55.76 N | 37.62 E | 51.7 |

Reading it: Chapter 1 Table 1 lists aurora down to about 55° for G2 and 50° for G3. A site at 60° (Edmonton) is already poleward of those lines [S for the G table; C for the position], so a G2 or stronger storm puts the site under or near the auroral zone, with strong HF disturbance [A for the HF inference]. A site at 35° (Miami) is far from it. Real auroral boundaries are irregular and shifted by the day-night position of the oval [S NCEI: displaced to the night side]; a centred dipole is only an approximation [A].

## 12. Latitude from the noon Sun: method, worked example, table
Formula: latitude = 90° − a + δ, with a the Sun's altitude at local solar noon and δ the Sun's declination (north positive) for the date [standard geometry]. Works for a site north of the Sun's latitude (so the Sun is due south at noon), which includes Alberta all year.

Method:
1. Set up the gnomon (section 5) before 10:00 local time.
2. From about two hours before expected noon, mark the shadow tip every 5 to 10 minutes with a peg; write the clock time on each peg.
3. Find the shortest shadow. Better: pick two pegs before and after noon with equal shadow lengths (use a cord to compare), the line to the midpoint of their tips points true north-south and the time midway between them is local solar noon.
4. Measure the shortest shadow s and compute s/H.
5. From Table 5 read the Sun's altitude a (interpolate), or compute a = atan(H/s).
6. Read declination δ from Table 4 for the date (interpolate between months).
7. Latitude = 90° − a + δ.

Worked example 6 (3 December, stick H = 1.000 m). Date N = 337, δ = −22.0° (Table 4 gives −21.7 on 1 December and −23.1 on 1 January; the script gives −22.0 for 3 December because the declination does not change linearly; use the script value) [C]. At Edmonton the expected noon altitude is 90 − 53.55 − 22.0 = 14.45° and the expected shadow is 1/tan 14.45° = 3.88 m [C]. Suppose the measured shadow is 3.94 m. a = atan(1/3.94) = 14.24°. Latitude = 90 − 14.24 + (−22.0) = 53.76° N, which is 0.21° or 23 km north of the true 53.55° [C]. Drawing C04-F03 shows the geometry.

Sensitivity: 1° of altitude error equals 111 km of latitude [C: 2π × 6371 km / 360]. Measuring a shadow of 3.94 m to ±0.05 m gives an altitude error of about ±0.2°, so about ±20 km [C by differential: da = H/(H²+s²) × ds ≈ 0.0603 rad per m × 0.05 m = 0.17°; hand check]. Poor ground levelling and a fuzzy shadow edge are the larger errors in practice; the shadow edge (penumbra) can blur by about 1° of Sun width (the Sun's disc is about 0.5°) [standard; the real edge uncertainty is of this order and was not measured].

Table 4. Sun's declination δ and equation of time E, first day of each month (non-leap year). [C: δ by the Spencer 1971 series as remembered by the author and cross-checked below; E by the 9.87 sin 2B − 7.53 cos B − 1.5 sin B formula, also from author memory; neither was checked against an almanac]

| Date | δ (degrees) | E (minutes) |
|---|---|---|
| 1 Jan | −23.1 | −3.6 |
| 1 Feb | −17.3 | −13.7 |
| 1 Mar | −7.9 | −13.1 |
| 1 Apr | +4.2 | −4.3 |
| 1 May | +14.8 | +2.9 |
| 1 Jun | +21.9 | +2.3 |
| 1 Jul | +23.2 | −3.5 |
| 1 Aug | +18.2 | −6.0 |
| 1 Sep | +8.6 | +0.6 |
| 1 Oct | −2.9 | +11.3 |
| 1 Nov | −14.2 | +16.4 |
| 1 Dec | −21.7 | +9.9 |

Cross-check performed: the Spencer series was compared with the simpler formula δ = −23.44° × cos(360°/365 × (N + 10)) on 17 dates; the largest difference was 1.25° [C]. Spencer gives +23.45° at 21 June and −23.42° at 21 December, matching the accepted axial tilt of about 23.44° [standard value, not re-sourced]. E values: the largest are +16.4 min near 3 November and −14.6 min near 11 February by the formula; the author's recollection of almanac values is within about one minute [U]. Use this table as ±1.5° in δ and ±1.5 min in E until checked against a printed almanac [U]. In a leap year the dates shift by up to one day, an error of at most 0.4° [A].

Table 5. Shadow of a 1.000 m stick versus Sun altitude. [C]

| Altitude a | Shadow s (m) | Altitude a | Shadow s (m) |
|---|---|---|---|
| 5° | 11.43 | 45° | 1.00 |
| 10° | 5.67 | 50° | 0.84 |
| 15° | 3.73 | 55° | 0.70 |
| 20° | 2.75 | 60° | 0.58 |
| 25° | 2.14 | 65° | 0.47 |
| 30° | 1.73 | 70° | 0.36 |
| 35° | 1.43 | 75° | 0.27 |
| 40° | 1.19 | 80° | 0.18 |

If a is not in the table, interpolate in s, not in a, between the two nearest rows; the error is small for 5° steps above 20° altitude and larger below [A]. At winter altitudes in the north (10° to 15°) shadows are long and the shadow tip is fuzzy, so latitude from a winter noon is the least precise; use a longer stick if possible [A].

## 13. True north-south line
The midpoint line from section 12 step 3 gives true north without a compass. Use it to measure your compass deviation (Chapter 1 section 11) at your own site: line up the compass with the line and write the difference. This is the observation that tells you whether the needle is behaving during a storm [A: the method has not been tested in a storm]. In Alberta the magnetic declination is large [U: value not looked up here]; record it once on a quiet day and use it all the time.

## 14. Longitude and clock time from solar noon
Formula: longitude (east positive) = 15° × (12 − T − E/60), where T is the clock time of true solar noon on a watch that shows UTC (hours, decimal) and E is the equation of time from Table 4 (minutes). Equivalent: true solar noon at longitude λ occurs at UTC = 12 − λ/15 − E/60 hours [standard geometry; sign check in the worked example].

Worked example 7. For Edmonton (113.49° W = −113.49°) on 3 December, E = +9.1 min [C: formula; the table value for 1 December is +9.9]. Mean noon = 12 + 113.49/15 = 19.566 h = 19:33.96 UTC. True noon = 19:33.96 − 9.1 min = 19:24.9 UTC. If a UTC-set watch shows the midpoint of equal shadows at 19:25, then λ = 15 × (12 − 19.4167 − 0.1517) = −113.52°, that is 113.52° W [C]. If the observed noon is 6 minutes late (19:31), λ = −115.02°, an error of 1.5°, about 99 km at this latitude [C].

Error scale: each minute of timing error is 0.25° of longitude, which is 16.5 km at 53.55° N and 27.8 km at the equator [C]. The equation of time itself spans about ±16 min, a swing of about 4° if ignored [C]. Practical limits: finding the moment of noon from shadow midpoints is good to a few minutes at best [A], so a longitude good to about 1° (70 to 100 km at this latitude) is a realistic target [A]; the watch must have been set to UTC while a time signal was still available and its drift since then adds to the error [U: drift rates of watches were not measured]. Where no watch set to UTC exists, the same noon observation still gives local solar time, which suffices for scheduling community radio windows and for the flare-recovery clock.

## 15. Community messaging when HF is unreliable
Line-of-sight radio, signal fires, flags, runners and relayed messages do not depend on the D layer [S for the HF dependence; A for the relative merit].
Formula (radio horizon): d = 3.57 × sqrt(h) km for antenna height h in metres over smooth Earth; with average atmospheric bending d = 4.12 × sqrt(h) [C: 3.57 = sqrt(2 × 6371 km × 1 m); 4.12 = 3.57 × sqrt(4/3), the standard 4/3 effective-radius rule, the assumption is standard but not looked up]. Two stations: d = 4.12 × (sqrt(h1) + sqrt(h2)).

Table 7. Radio-horizon range, km (with 4/3 bending). [C]

| h1 (m) | h2 (m) | Range |
|---|---|---|
| 2 | 2 | 11.7 |
| 2 | 10 | 18.9 |
| 2 | 30 | 28.4 |
| 30 | 30 | 45.2 |
| 30 | 100 | 63.8 |
| 100 | 100 | 82.4 |

Worked example 8 (relay chain). Two community sites 60 km apart each with a 30 m mast: direct range 45.2 km, which is less than 60 km, so one relay midway is needed, two hops of 30 km each (inside the 45.2 km limit). For 120 km, three hops of 40 km each, two relays [C]. Add margin because trees, hills and weak sets reduce real range well below the smooth-Earth value [A].

Practical rules [A, not tested]: choose hilltops; agree a fixed schedule (for example on the hour, five minutes) so the relays listen together; write every message on a pad with time, sender, text and receiver; read it back before closing. If no radio works, an agreed runner or horse relay with the same message form carries the same information; at 6 km/h a walking relay covers 60 km in 10 hours [C: 60/6].

## 16. Failure modes
- HF dead on all bands: either the D layer is heavily ionised (flare, S event) or the storm has moved the useful frequencies; wait for the recovery time (Table 1) after a flare, and for days after a radiation storm (section 10).
- HF works at night only, during an X-ray flare: expected; the flare affects only the sunlit side [S].
- Position from satellite receiver jumps by tens of metres or the receiver loses fix: expected in a storm [S for the general statement; the size of the jumps is not sourced]. Use the Sun and landmarks.
- Gnomon result off by more than 1°: check vertical, check level, use the correct declination date, check the shadow-tip definition.
- Longitude off by many degrees: watch not set to UTC, or equation of time sign reversed.
- Compass off by more than the Chapter 1 indicator: record it and use the true north line.
- Relay silent: check batteries, antenna, schedule and a back-up runner.

## 17. Troubleshooting (table)

| Symptom | Likely cause | Action |
|---|---|---|
| Shadow does not get shorter near midday | Sun is south of your site, not overhead; stick leans | Re-plumb stick; longer observation window |
| Two peg times straddling noon give shadows of unequal length | Cord compared badly | Repeat with a different pair; bisect all pairs and average |
| Latitude 2° to 5° wrong | Declination read for wrong month or sign | Re-check Table 4 sign: southern winter values are negative |
| HAF calculation gives negative or zero | Sun at or below the horizon (χ ≥ 90°) | Night side: X-ray flare has no effect there [S] |
| Messages garbled over relay | Radio horizon exceeded, interference | Shorten hop (Table 7) or add relay |

## 18. Paper log (copy by hand)
Date | Clock time (and what the clock is set to) | Event heard or seen (flare class, Kp, aurora, radio quality 1-5) | Frequency tried (MHz) | Result | Noon shadow s (m) | Stick H (m) | Altitude a | Latitude result | Compass vs true north (deg) | Signature
Add a second page for relay messages: time, from, to, text, read back Y/N.

## 19. Maintenance
Re-check the gnomon after wind, frost or any movement; re-plumb each use. Keep the log; re-run a trial determination twice a year (summer and winter) to see the seasonal error. Re-compare the watch with solar noon every week and note the drift in minutes per week [A]. Replace or re-calibrate marked cords yearly.

## 20. Resource use, environmental limits, risks
Resource use: one stick, one cord, paper; no electricity. A full noon observation takes about 3 to 4 hours of attention (set-up, 2 hours of marking, calculation) [A].
Environmental limits: needs a clear Sun and level ground; cloud makes the method unavailable on that day; very high latitude and winter low Sun make shadows long and fuzzy; at the equator and in the tropics the Sun can be overhead, so the formula's north-south assumption fails (take the sign of the Sun's offset into account) [standard geometry; not developed here].
Risks and precautions: never look at the Sun, including through a tube, glasses or a watch glass; use shadows only. Do not climb masts or hilltops in a thunderstorm or while aurora-associated induced currents are suspected on metal rigging [U]. Do not transmit without the necessary authority except in a genuine emergency where local law allows it [U]. Do not make safety decisions (travel across terrain, medical triage) from a hand-made position when a landmark or a person who knows the area is available.

## 21. Cross-references, sources and verification status
Cross-references: C04 Chapter 1 (sections 7 to 11, 17 to 19); C03 (grid and electromagnetic disruption; not yet drafted here, no duplication); A07 (science and education: trigonometry and tables); A01 (survival: shelter, water); B01 to B11 for climate zones; D-series pocket manual (planned).
Sources read, with dates:
1. NOAA Space Weather Prediction Center, Global D-Region Absorption Prediction Documentation, https://www.spaceweather.gov/content/global-d-region-absorption-prediction-documentation, page dated updated 11 May 2010, read in full 2026-12-04. Source of all formulas in sections 9 and 10; its own references (Davies 1990; Sauer and Wilkinson 2008; USAF Space Environmental Forecaster Operations Manual 1997; Stonehocker 1970) were not read.
2. NOAA SWPC, HF Radio Communications, https://www.swpc.noaa.gov/impacts/hf-radio-communications, read 2026-12-04. Source for the sequence of flare, proton and aurora effects on HF and the dayside and polar locations.
3. NOAA NCEI, Wandering of the Geomagnetic Poles, https://www.ncei.noaa.gov/products/wandering-geomagnetic-poles, page modified 2025-04-14, read in full 2026-12-04. Source for geomagnetic pole coordinates (WMM2025 at 2025.0), 9.21° dipole tilt and auroral-oval statement.
4. Earlier chapter sources (NOAA scales page and others) as listed in C04 Chapter 1 section 21.
Verification status: arithmetic by script review/calc/C04_ch2_calc.py (output review/calc/C04_ch2_calc.out.txt); worked examples 1, 2, 3, 4, 5, 6, 7 and 8 re-derived by hand with rounding noted. NOAA's own table values and the formula-derived values differ at M5 and X5 (22.0 vs 20, 32.0 vs 30 MHz); both are shown. Not done: independent second-person re-run; primary reading of the cited papers; almanac check of Table 4; field test of the gnomon, bisecting method or relay chain; any measurement of watch drift or radio ranges; look-up of magnetic declination for Alberta; specialist review (radio, geodesy, space weather); print proof of drawings C04-F02 and C04-F03 (rendered once to screen and checked for clipping only).
Items assumed [A]: all planning rules, accuracy estimates, 4/3 bending factor, example flux values, relay schedule; items unverified [U]: Table 4 against an almanac, watch drift, authorisation rules, polar-cap boundary, E-field effects on masts.
