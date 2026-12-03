# A07 Chapter 1B — Trigonometry without machines: rebuilding the sine table, using it, and knowing its error

Status: DRAFT. Develops Vol07 Ch1 Part 4 (sections 4.1 to 4.6 and Exercises 4). Original text is preserved unchanged in the archive; nothing here replaces it. Every number below comes from review/calc/A07_trig_calc.py (run 2026-12-03, all assertions pass) and a full 1-degree table in review/calc/A07_trig_table_1deg.csv. Mathematics only: no primary-source citation was needed or consulted, and no field test with real instruments has been done. No specialist review. NOT publication-approved.

## 1. Purpose
To give a reader who has lost every calculator and printed table the means to (a) rebuild a table of sines, cosines and tangents to four decimal places from a handful of exact facts, (b) know how many digits each step needs so the table is right, (c) use the table to find heights, widths, slopes and rafter lengths, and (d) know how large the error of each answer will be.

## 2. Principles
1. In a right triangle the ratios of the sides depend only on the angle θ: sin θ = opposite/hypotenuse, cos θ = adjacent/hypotenuse, tan θ = opposite/adjacent = sin θ / cos θ. (Figure A07-F02, Panel 1.)
2. sin²θ + cos²θ = 1 (Pythagoras), and sin θ = cos(90° − θ). So only 0° to 45° must be computed; 45° to 90° is the same numbers reversed.
3. Exact anchors: sin 30° = 1/2, sin 45° = √2/2 = 0.7071068, sin 60° = √3/2 = 0.8660254, sin 90° = 1.
4. Half-angle: sin(θ/2) = √[(1 − cos θ)/2]. Starting from cos 30° = 0.8660254 it gives 15°, 7.5°, 3.75°, 1.875°, 0.9375° (computed values in Table 3).
5. Small angles in radians (1 rad = 57.2958°; 1° = 0.0174533 rad): sin x ≈ x − x³/6, cos x ≈ 1 − x²/2. At 1° the first form gives 0.0174524 and the second 0.9998477, both right to the seventh decimal (check: error 3.9 × 10⁻⁹).
6. Recurrence: sin((n+1)°) = 2 cos 1° · sin n° − sin((n−1)°). It is fast but **a small error in cos 1° grows steadily down the table** (Section 7B). This is the single most important caution in this chapter.
7. Field error: a height or width is (distance) × tan θ. A 1° error in θ changes the answer by 3.6% to 5.5% at the angles most used (Table 8), more than a 1% error in distance. The angle is the weak measurement; the table is not.

## 3. Prerequisites
Vol07 Ch1 Parts 1 to 3 (arithmetic, square roots by hand, similar triangles, Pythagoras). A07 Ch1A for a length standard and the plumb line. Ability to do multiplication and division to seven digits on paper (Part 1 casting-out-nines check).

## 4. Materials
- Paper for the table: at least 4 sheets, ruled in columns (Section 7B). Ink or pencil.
- For field use: a plank or board 50 cm square with a straight edge, a plumb line (cord and stone), a pin or nail, a measuring cord marked in metres (A07 Ch1A master rod to calibrate it).
- A sighting tube or two pinholes in a line for aiming (Section 5A).

## 5. Tools and how to make them (no manufactured part required)
**A. Plumb-line clinometer (angle of elevation).** Cut a quarter-circle from a flat board, radius R = 25 cm or more. Along the curved edge mark degrees. Method without a protractor: mark the straight edges as zero and 90°; at radius R the arc length for 1° is R × 0.0174533 (4.36 mm at R = 25 cm), so lay a flexible cord marked off in that length along the arc; or, better, mark the arc by **chord** so a measured length gives the angle: chord for angle θ = 2R sin(θ/2) (Table 2, column "chord for R = 100 mm"). Fix a pinhole sight along one straight edge and hang a plumb line from the apex. Read the angle of elevation where the line crosses the scale. Check against 45° by sighting a point that is as far horizontally as it is high (tan 45° = 1).
**B. Slope board without any scale.** Make a board with a level edge and a plumb line; the **ratio** of two measured lengths (rise over run) gives tan θ directly, and the angle comes from the table. This avoids drawing a degree scale at all and is the most accurate field method on a small board: a 1 mm error on a 400 mm run is 0.25%.
**C. Table-sheet.** Rule the sheet in 14 columns as in Table 4. A ruler marked in mm and a straight edge suffice.

## 6. Substitutions
- No 4 d.p. table: use Table 1 (5° steps, from the original) with interpolation; it is good to 0.001 for sin and cos and unreliable for tan above 70° (Table 5).
- No board: a cord of known length with knots every 1/10 and a stone gives a slope ratio by holding a taut length from a mark.
- No clinometer: use the 45° rule (step back until the top is at 45°, then height above eye = distance) or the stick-and-shadow similar-triangle method of Part 3.4; these need no trigonometry.

## 7. Procedure (standard conditions)
**A. Reading and using the table.**
1. Locate the angle in the 1° table (Table 4). 2. Between rows, interpolate linearly (original 4.2). 3. For tan above 70°, use tan θ = sin θ ÷ cos θ, or tan θ = 1 ÷ tan(90° − θ).
*Inverse use (angle from a ratio).* Find the two table entries that bracket the ratio and interpolate. Example: tan θ = 0.2 (rise 1.2 m over run 6 m, original Exercise 4.2). Table 4: tan 11° = 0.1944, tan 12° = 0.2126. θ = 11 + (0.2 − 0.1944)/(0.2126 − 0.1944) = 11.31°. Exact value 11.31°.

**B. Rebuilding the table (the part the original says to "keep five decimals").**
Step 1. Compute x = 1° in radians = 0.0174533 (π/180; π = 3.1415927).
Step 2. Compute sin 1° = x − x³/6 = 0.0174524 and cos 1° = 1 − x²/2 = 0.9998477.
Step 3. Run the recurrence sin((n+1)°) = 2c · sin n° − sin((n−1)°), c = cos 1°, from sin 0° = 0 and sin 1° = 0.0174524. Example: sin 2° = 2(0.9998477)(0.0174524) = 0.0348995 (true 0.0348995).
Step 4. **Carry seven decimal places in c, in every product and in every sine.** Computed worst-case error against the true value, measured by script, for a hand simulation that rounds every step to the stated number of places (Table 6):
- 5 decimals (cos 1° = 0.99985, the figure in the original): sin 30° comes out 0.49990 (true 0.50000), sin 60° 0.86778 (true 0.86603), sin 90° 1.00679, so the sine of 90° is 0.68% too large. 79 of the 91 four-place entries are wrong, the first at 4°.
- 6 decimals: 55 of 91 entries wrong, the first at 31°.
- 7 decimals: error 5.7 × 10⁻⁶ at 30°, 1.1 × 10⁻⁵ at 45°, 3.5 × 10⁻⁵ at 90°; 16 of 91 entries still differ in the fourth place, the first at 46°.
Step 5. **Compute 0° to 45° only.** For n = 0 … 45 use the recurrence; then fold: for each n ≤ 45, sin(90° − n) = cos n = √(1 − sin² n). With seven decimals the whole table is right in the fourth place except two entries (47° and 55°) that are one unit in the fourth place off (at the unrounded value errors are at most 1.1 × 10⁻⁵). With eight decimals no entry differs. Check the result with the exact values at 30° (0.5000000), 45° (0.7071068), 60° (0.8660254).
Step 6. Tangents: tan n = sin n ÷ cos n, to the digits in Table 4. Check entries at 45° (1.0000) and the identity tan n × tan(90° − n) = 1.
Step 7. Cross-check every row: sin² + cos² = 1 to 0.0001 (sum of squares, rounding to four places allows up to ±0.0001). All 91 rows of Table 4 were checked by script to better than 10⁻¹².
Step 8. The original suggests re-anchoring at 30°, 45° and 60°. These are single values, not pairs; the recurrence needs two consecutive entries. So instead of re-anchoring, **use the 7-decimal constants and stop at 45°**, then use the half-angle ladder (Table 3) to confirm the entries 15°, 7.5°, 3.75° independently. If your recurrence disagrees with the ladder at 15° by more than 0.00001, the constant c is wrong.

**C. Solving triangles.**
1. Right triangle: two facts, one a length, give the rest. Original examples are re-checked in Table 7 (tree 12.2 m; roof 26.6°; river 47.7 m).
2. Oblique triangle (original 4.5), use two right triangles. Worked example, not in the original: sides a = 120 m, b = 95 m, included angle C = 52°. Height from the vertex = b sin C = 95 × 0.7880 = 74.86 m; foot distance from the corner = b cos C = 95 × 0.6157 = 58.49 m; remaining base = 120 − 58.49 = 61.51 m; third side c = √(74.86² + 61.51²) = 96.89 m. The law of cosines gives the same c = 96.891 m; angle A = 77.41°, B = 50.59°, sum with 52° = 180.00°.
3. **Height of an object whose base cannot be reached.** Stand at two points a measured horizontal distance D apart, on a line towards the object. Measure elevation angles α₁ (far point) and α₂ (near point). Then **H = D ÷ (cot α₁ − cot α₂)**, cot = 1/tan, measured above eye level. Example: D = 30 m, α₁ = 30°, α₂ = 45°: cot 30° = 1.7321, cot 45° = 1.0000; H = 30 ÷ 0.7321 = 40.98 m above the eye, and the distance from the near point to the foot is H ÷ tan 45° = 40.98 m. Keep both eye heights equal.

## 8. Four operating conditions
- **Standard:** rebuild the table to seven decimals, 0° to 45° and fold; record it in the community's record book (Vol07 Ch6); use a plumb-line clinometer calibrated at 45°; take three readings and average; record eye height and distance.
- **Resource-constrained:** no time for a full 1° table: build the 5° table of the original by the half-angle ladder (30°, 15°, 7.5° and the complementary values) and interpolate; accept ±0.001 in sin and cos; use ratios on a slope board for tan.
- **Emergency:** only a rough height or slope is needed (a bridge, a flood mark). Use the 45° step-back rule or the slope board with rise over run, no table at all; accept ±5%.
- **Last resort:** the rope square 3-4-5 and the 1-in-57.3 rule (1° subtends 1 m at 57.3 m, 1.75 m at 100 m) for angles to the nearest degree.

## 9. Drawings
Figure A07-F02 (development/illustrations/A07/A07-F02-right-triangle-sightings.svg): Panel 1 right-triangle ratios with numbered parts; Panel 2 the tree-height sighting. Not to scale; dimensions are the worked values. Rendering and print legibility not yet checked.

## 10. Measurements, formulas and worked examples
**Formulas.** sin θ = a/c; cos θ = b/c; tan θ = a/b; a = c sin θ; b = c cos θ; a = b tan θ; θ = from the table; c² = a² + b² − 2ab cos C; a/sin A = b/sin B = c/sin C; rafter length = run × √(1 + (rise/12)²); chord = 2R sin(θ/2).

**Table 1. The original 5° table, re-checked.** All 54 sin, cos and tan entries (0° to 85°) reproduce when rounded as the original states (script, check T1). No error found. Original statements checked: "sin 37° ≈ 0.6013 (true 0.6018)": interpolation 0.60128, true 0.60182, correct. Exercise 4.5: 0.3742 interpolated, true 0.3746, correct. "sin 3° ≈ 0.05236 (true 0.05234)": correct. "cos 1° = 0.99985": correct to five places. "sin 7.5° from cos 15°": 0.1306 against true 0.1305, correct.

**Table 2. Chord for angle θ on a circle of radius R = 100 mm, chord = 2R sin(θ/2).** 5°: 8.72 mm; 10°: 17.43; 15°: 26.11; 30°: 51.76; 45°: 76.54; 60°: 100.00; 90°: 141.42 mm. (Computed by the script's sin values: 200 sin 2.5° = 8.724; 200 sin 5° = 17.431; 200 sin 7.5° = 26.105; 200 sin 15° = 51.764; 200 sin 22.5° = 76.537; 200 sin 30° = 100; 200 sin 45° = 141.421.)

**Table 3. Half-angle ladder from 30° (exact to the digits shown).**
| Angle | sin (computed) | sin (true) |
|---|---|---|
| 15° | 0.258819 | 0.258819 |
| 7.5° | 0.130526 | 0.130526 |
| 3.75° | 0.065403 | 0.065403 |
| 1.875° | 0.032719 | 0.032719 |
| 0.9375° | 0.016362 | 0.016362 |

(Original 4.3 step 3 with the four-place cos 30° = 0.8660 gives sin 15° = 0.25884, which agrees with 0.2588 to four places; it will not hold at the sixth place.)

**Table 4. Sine, cosine, tangent for every degree, four decimal places** (tangent to four places up to 75°, three places 76° to 84°, two places at 85° to 89°; computed by the math library, rounded). Use with Table 5 for interpolation.
| ° | sin | cos | tan | | ° | sin | cos | tan | | ° | sin | cos | tan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.0000 | 1.0000 | 0.0000 |  | 31 | 0.5150 | 0.8572 | 0.6009 |  | 61 | 0.8746 | 0.4848 | 1.8040 |
| 1 | 0.0175 | 0.9998 | 0.0175 |  | 32 | 0.5299 | 0.8480 | 0.6249 |  | 62 | 0.8829 | 0.4695 | 1.8807 |
| 2 | 0.0349 | 0.9994 | 0.0349 |  | 33 | 0.5446 | 0.8387 | 0.6494 |  | 63 | 0.8910 | 0.4540 | 1.9626 |
| 3 | 0.0523 | 0.9986 | 0.0524 |  | 34 | 0.5592 | 0.8290 | 0.6745 |  | 64 | 0.8988 | 0.4384 | 2.0503 |
| 4 | 0.0698 | 0.9976 | 0.0699 |  | 35 | 0.5736 | 0.8192 | 0.7002 |  | 65 | 0.9063 | 0.4226 | 2.1445 |
| 5 | 0.0872 | 0.9962 | 0.0875 |  | 36 | 0.5878 | 0.8090 | 0.7265 |  | 66 | 0.9135 | 0.4067 | 2.2460 |
| 6 | 0.1045 | 0.9945 | 0.1051 |  | 37 | 0.6018 | 0.7986 | 0.7536 |  | 67 | 0.9205 | 0.3907 | 2.3559 |
| 7 | 0.1219 | 0.9925 | 0.1228 |  | 38 | 0.6157 | 0.7880 | 0.7813 |  | 68 | 0.9272 | 0.3746 | 2.4751 |
| 8 | 0.1392 | 0.9903 | 0.1405 |  | 39 | 0.6293 | 0.7771 | 0.8098 |  | 69 | 0.9336 | 0.3584 | 2.6051 |
| 9 | 0.1564 | 0.9877 | 0.1584 |  | 40 | 0.6428 | 0.7660 | 0.8391 |  | 70 | 0.9397 | 0.3420 | 2.7475 |
| 10 | 0.1736 | 0.9848 | 0.1763 |  | 41 | 0.6561 | 0.7547 | 0.8693 |  | 71 | 0.9455 | 0.3256 | 2.9042 |
| 11 | 0.1908 | 0.9816 | 0.1944 |  | 42 | 0.6691 | 0.7431 | 0.9004 |  | 72 | 0.9511 | 0.3090 | 3.0777 |
| 12 | 0.2079 | 0.9781 | 0.2126 |  | 43 | 0.6820 | 0.7314 | 0.9325 |  | 73 | 0.9563 | 0.2924 | 3.2709 |
| 13 | 0.2250 | 0.9744 | 0.2309 |  | 44 | 0.6947 | 0.7193 | 0.9657 |  | 74 | 0.9613 | 0.2756 | 3.4874 |
| 14 | 0.2419 | 0.9703 | 0.2493 |  | 45 | 0.7071 | 0.7071 | 1.0000 |  | 75 | 0.9659 | 0.2588 | 3.7321 |
| 15 | 0.2588 | 0.9659 | 0.2679 |  | 46 | 0.7193 | 0.6947 | 1.0355 |  | 76 | 0.9703 | 0.2419 | 4.011 |
| 16 | 0.2756 | 0.9613 | 0.2867 |  | 47 | 0.7314 | 0.6820 | 1.0724 |  | 77 | 0.9744 | 0.2250 | 4.331 |
| 17 | 0.2924 | 0.9563 | 0.3057 |  | 48 | 0.7431 | 0.6691 | 1.1106 |  | 78 | 0.9781 | 0.2079 | 4.705 |
| 18 | 0.3090 | 0.9511 | 0.3249 |  | 49 | 0.7547 | 0.6561 | 1.1504 |  | 79 | 0.9816 | 0.1908 | 5.145 |
| 19 | 0.3256 | 0.9455 | 0.3443 |  | 50 | 0.7660 | 0.6428 | 1.1918 |  | 80 | 0.9848 | 0.1736 | 5.671 |
| 20 | 0.3420 | 0.9397 | 0.3640 |  | 51 | 0.7771 | 0.6293 | 1.2349 |  | 81 | 0.9877 | 0.1564 | 6.314 |
| 21 | 0.3584 | 0.9336 | 0.3839 |  | 52 | 0.7880 | 0.6157 | 1.2799 |  | 82 | 0.9903 | 0.1392 | 7.115 |
| 22 | 0.3746 | 0.9272 | 0.4040 |  | 53 | 0.7986 | 0.6018 | 1.3270 |  | 83 | 0.9925 | 0.1219 | 8.144 |
| 23 | 0.3907 | 0.9205 | 0.4245 |  | 54 | 0.8090 | 0.5878 | 1.3764 |  | 84 | 0.9945 | 0.1045 | 9.514 |
| 24 | 0.4067 | 0.9135 | 0.4452 |  | 55 | 0.8192 | 0.5736 | 1.4281 |  | 85 | 0.9962 | 0.0872 | 11.43 |
| 25 | 0.4226 | 0.9063 | 0.4663 |  | 56 | 0.8290 | 0.5592 | 1.4826 |  | 86 | 0.9976 | 0.0698 | 14.30 |
| 26 | 0.4384 | 0.8988 | 0.4877 |  | 57 | 0.8387 | 0.5446 | 1.5399 |  | 87 | 0.9986 | 0.0523 | 19.08 |
| 27 | 0.4540 | 0.8910 | 0.5095 |  | 58 | 0.8480 | 0.5299 | 1.6003 |  | 88 | 0.9994 | 0.0349 | 28.64 |
| 28 | 0.4695 | 0.8829 | 0.5317 |  | 59 | 0.8572 | 0.5150 | 1.6643 |  | 89 | 0.9998 | 0.0175 | 57.29 |
| 29 | 0.4848 | 0.8746 | 0.5543 |  | 60 | 0.8660 | 0.5000 | 1.7321 |  | 90 | 1.0000 | 0.0000 | - |
| 30 | 0.5000 | 0.8660 | 0.5774 |  |  |  |  |  |  |  |  |  |  |

**Table 5. Interpolation error of the original 5° table.** Worst absolute error of linear interpolation between the rounded 4-place entries: sin 0.00095 (at 87.5°), cos 0.00095 (at 2.5°), bounded by h²/8 = 0.00095 with h = 5° = 0.08727 rad. tan, 0° to 70°: 0.032 at 67.6°. Tan above 70°, relative error: 72.5°: 2.15%; 77.5°: 4.23%; 82.5°: 12.57%. So the original's "unreliable above about 70°" is borne out; at 82.5° the table error is larger than a 1° sighting error.

**Table 6. Recurrence precision.**
| Decimals carried | cos 1° used | sin 30° | sin 60° (true 0.8660254) | sin 90° | 4-place entries wrong (of 91) |
|---|---|---|---|---|---|
| 5 | 0.99985 | 0.49990 | 0.86778 | 1.00679 | 79 |
| 6 | 0.999848 | 0.500028 | 0.866361 | 1.001019 | 55 |
| 7 | 0.9998477 | 0.5000057 | 0.8660441 | 1.000035 | 16 |
| 7, fold at 45° | 0.9998477 | 0.5000057 | n/a (from cos 30°) | n/a | 2 (47°, 55°), each one unit in the fourth place |
| 8, fold at 45° | 0.99984770 | 0.5000005 | n/a | n/a | 0 |
These come from a simulation of rounding every product to the stated number of decimals; a human will make some arithmetic slips as well, which the identity check in Step 7 will catch.

**Table 7. Original worked examples re-run.** Tree: 15 × tan 35° = 10.503 m, plus 1.7 = 12.20 m. Pitch: tan θ = 0.5 gives 26.57°. River: 40 × tan 50° = 47.67 m. Roof table: angles 18.43°, 26.57°, 33.69°, 36.87°, 45.00° and factors 1.0541, 1.1180, 1.2019, 1.2500, 1.4142 round to the original's 18.4°, 26.6°, 33.7°, 36.9°, 45.0° and 1.054, 1.118, 1.202, 1.250, 1.414. 12 ft run at 8 in 12: 14.42 ft. Exercises: kite 38.57 m; ramp 11.31°, slope length 6.119 m; boat 137.4 m. All agree with the original answers.

**Table 8. Sensitivity of a height to the angle (d = 15 m level distance).**
| Angle | Height h = d tan θ | Change for +1° | % change | Change for +1% in d |
|---|---|---|---|---|
| 20° | 5.46 m | 0.30 m | 5.5% | 0.05 m |
| 35° | 10.50 m | 0.40 m | 3.8% | 0.11 m |
| 45° | 15.00 m | 0.53 m | 3.6% | 0.15 m |
| 60° | 25.98 m | 1.08 m | 4.2% | 0.26 m |
Rule: a half-degree clinometer error is 1.8% to 2.8% of the height at these angles. The smallest relative error from an angle error is near 45°; avoid very steep and very shallow sightings if you can choose.

**Table 9. Small-angle approximation (angle in radians x).**
| θ | x | sin θ | tan θ | (x − sin)/sin | (tan − x)/x |
|---|---|---|---|---|---|
| 1° | 0.01745 | 0.01745 | 0.01746 | 0.005% | 0.010% |
| 3° | 0.05236 | 0.05234 | 0.05241 | 0.046% | 0.091% |
| 5° | 0.08727 | 0.08716 | 0.08749 | 0.127% | 0.255% |
| 10° | 0.17453 | 0.17365 | 0.17633 | 0.510% | 1.028% |
| 15° | 0.26180 | 0.25882 | 0.26795 | 1.152% | 2.349% |
So "sin ≈ tan ≈ θ in radians" holds to 0.3% below 5°, and 1% up to about 10° for sin. One degree subtends 1.000 m at 57.3 m and 1.746 m at 100 m.

## 11. Inspection and tests
- Identity test on every row of a rebuilt table (Step 7).
- Anchor test: the entries at 30°, 45°, 60° must agree with 0.5000, 0.7071, 0.8660.
- Independent half-angle check at 15° and 7.5° (Table 3).
- Field: measure the same height from two distances and from two angles; a difference above Table 8 values means a blunder, not noise. Test the clinometer at 45° as in 5A.
- Closure: any triangle's three angles must sum to 180° ± the measuring uncertainty.

## 12. Failure modes and troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| Rebuilt sin 90° is not 1.000 | cos 1° rounded to five places | Use seven places (Table 6) and fold at 45° |
| Rows disagree with sin² + cos² = 1 by more than 0.0002 | arithmetic slip in a product | Recompute the two adjacent rows; recurrence slips propagate |
| tan at 80° or higher looks wrong | Interpolating a steep function | tan = sin/cos or 1/tan(90° − θ) |
| Two heights from different distances differ by > 5% | Not level distance (slope ignored), or eye height forgotten | Measure along level ground; add eye height |
| Clinometer reads 44° at a true 45° sighting | Zero error or loose plumb line | Re-mark zero; damp the cord in a bottle of water or oil |
| Inaccessible-base height absurdly large | α₁ and α₂ nearly equal (small denominator) | Increase D until the angles differ by 10° or more |

## 13. Maintenance
Keep the rebuilt table in at least two copies, in different places, ink on good paper, with the date, the number of decimals used and the name of the checker. Re-check one row in ten at each copying. Re-calibrate the clinometer's 45° mark yearly and after any knock.

## 14. Resource use
Rebuilding the table to 45° at seven decimals is about 45 multiplications of a 7-digit number by 2c plus 45 subtractions, then 45 square roots: roughly a day of work for one trained person, less with a checker. No materials beyond paper and ink.

## 15. Environmental limits
Field sightings: wind swings the plumb line (use a damper or a protected plank); strong sun glare or fog limits sighting range; sloping ground needs the level-distance correction in Part 7 of the original (levelling). Cold or damp paper tables degrade: store dry.

## 16. Risks
Low. Falls from high ground while sighting; do not sight the sun directly through a sighting tube (eye damage). Falling objects when measuring a tall structure's height: never stand beneath.

## 17. Cross-references and proposed corrections
Cross-references: Vol07 Ch1 Parts 3 (Pythagoras, similar triangles, hand square roots), 5, 6 (logarithm tables, slide rule use the same ratios) and 7 (levelling, chain, setting out); A07 Ch1A (length master rod, plumb line); A07 Ch5 (latitude by noon sun uses tan and sin of altitude); Vol06 Ch3 (snow and thatch pitch); A04 (measuring tools).
Proposed (no change to the original text):
- **C-A07-4** Vol07 Ch1 Part 4.3 step 4 to 5: the recurrence with five-decimal constants (cos 1° = 0.99985) does not give a usable table: sin 30° = 0.49990, sin 60° = 0.86778, sin 90° = 1.00679, and 79 of 91 entries are wrong in the fourth place. Replace "keep five decimals" with "carry seven decimals in cos 1° and in every product, compute only to 45° and fold using cos = √(1 − sin²)". The original's "re-anchor at 30°, 45°, 60°" cannot be applied as written because a recurrence needs two consecutive values. See Table 6.
- **C-A07-5** Vol07 Ch1 Part 4.2: add "tan above 70°" quantification: the original's own table interpolates with errors of 2.2% (72.5°), 4.2% (77.5°) and 12.6% (82.5°) (Table 5).
- No numerical error was found in the original's worked examples or its table (Table 1, Table 7).

## 18. Sources and verification status
- All trigonometric values are computed with the programming-language math library (IEEE double precision) and compared with the original table; the rounding and the hand-method simulation are done in the script. Trigonometric identities, the half-angle formula, the series for sin and cos and the recurrence are standard mathematics (derivable from the angle-addition formula sin(a+b) + sin(a−b) = 2 sin a cos b). The sources are the original manuscript and the script; no external reference was fetched this run.
- The inaccessible-base formula H = D/(cot α₁ − cot α₂) follows from H = x tan α₂ and H = (x + D) tan α₁ and was checked numerically only (H = 40.98 m).
- The Table 6 simulation represents one way of rounding (round to nearest at every step); a person's slips, or a different order of operations, will give different drift. Treat the counts as indicative.
- Level: Draft; calculation-checked by the author's script; **no independent re-run; no physical test of the clinometer or slope board; no specialist review.**

## 19. Open items
Independent re-run of review/calc/A07_trig_calc.py by a second person; a hand-computed (paper) rebuild of Table 4 to confirm the one-day estimate in section 14, which is itself unverified; a field test of the plumb-line clinometer including damping; Part 4.5 law of sines and cosines needs a printed 3-column worksheet; Panel 3 (inaccessible base) of the figure; print and grayscale check of the figure; a table of cot and a table of rafter lengths by 1/12 steps.

## 20. Standard-element check
Purpose 1; principles 2; prerequisites 3; materials 4; tools 5; substitutions 6; steps 7; four conditions 8; drawings 9; measurements, formulas and worked examples 10; inspection 11; failure modes and troubleshooting 12; maintenance 13; resource use 14; environmental limits 15; risks 16; cross-references and corrections 17; sources and verification status 18; open items 19. Part 4.5 (oblique triangles) is covered by the worked example in 7C only; chapter is not complete for Part 4.
