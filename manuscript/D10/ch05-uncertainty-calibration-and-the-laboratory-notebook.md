# D10 Chapter 5. Uncertainty, calibration and the laboratory notebook: error budgets, calibration chains, repeat tests, notebook rules and record custody

Volume D10, Advanced scientific instrumentation and research. Status: DONE (manuscript chapter, complete draft). Verification level: draft, calculation-checked; library and manuscript notes read in the repository; no procedure has been tried at a bench for this text. Scripts: `calc/ch05_calc.py` (output `calc/ch05_calc.out.txt`). Every procedure is untried and must be tested and corrected by the builder. Any number not computed by the script or traced to a named source is marked [UNVERIFIED].

## 1. Purpose and when to use this chapter

Use this chapter whenever a number from an instrument will be used to decide something: a dose, a price, a fit, a purity, a claim that one method beats another. A measurement without a statement of how far wrong it may be is a guess with a unit attached. The chapter lets a workshop, school or clinic: state how far wrong a reading may be, build an error budget so effort goes where the doubt is largest, calibrate against a better standard and keep the chain of comparisons, plan repeat tests and spot drift, keep a notebook another person can trust, and keep custody of masters and records.

A07 ch 1 (fair tests, measurement error, the arithmetic of risk) gives the principle and the mean, spread and 95 percent band for a handful of readings. This chapter takes that further for the instruments of D10: the balance (ch 2), thermometer (ch 3), rods, flasks and clocks (ch 4), and the lens, microscope, meter and chemistry chapters that follow. Ch 4 section 13 sets up a register of standards; this chapter explains how to fill it honestly and who may touch it.

Read D10 ch 1 (safety), ch 2 (mass) and A07 ch 1 first. Ch 5 comes before the analysis chapters (ch 8 onward), which assume the budget method here.

## 2. Warnings first

1. **A number with no stated doubt is dangerous.** A drug dose, a disinfectant strength or a load rating taken from an instrument of unknown error repeats that error in every use. Do not approve a dose, a load or a safety limit from an uncalibrated instrument. The safety factor, not the number of readings, protects people (A07 ch 1 safety rule 1; A07 ch 6 and 7 for loads; D03 for dosing).
2. **Averaging does not remove a steady error.** Ten readings of a balance that reads 0.5 percent high are ten readings 0.5 percent high. Only a second method or a better standard finds a steady error (A07 ch 1 section 7).
3. **A good-looking scale is not an accurate one.** A rule marked to 0.05 mm is still as wrong as its master (D10 ch 4 warning 8). Resolution, repeatability and accuracy are three different things (section 4).
4. **Never erase, never tear out, never rewrite from memory.** A notebook is evidence. Strike through errors with one line; write corrections beside them, dated and initialled. A page that has been neatened later is worth less than the untidy original.
5. **Do not adjust the data to fit the answer you want.** Discarding readings because they spoil the average is the commonest way honest people deceive themselves. Section 8 gives the one permitted way to question a reading, and requires that it be written down.
6. **Lone custody is a risk.** One person holding the only master standard and the only record can lose both by fire, flood, illness or a single error. Keep two keepers and two copies (section 12).
7. **Calibration invites handling of glass, hot water and weights.** Apply D10 ch 1 and wear eye protection when filling, heating or breaking glass (D02 ch 2 for dust and chemical hazard).
8. **Do not teach a number you have not checked a second time.** A wrong number copied three times is harder to recall than a blank (section 11.1).

## 3. Principles

1. **Every measurement estimates an unknown true value.** You see a reading and a reasoned band around it; the band is the uncertainty.
2. **Random error scatters; systematic error pushes.** Random error shrinks as the square root of the number of readings. Systematic error does not shrink with repeats and is found only by comparison (A07 ch 1 section 7).
3. **Independent doubts add in quadrature; steady ones add in full.** Doubts of 3 and 4 give 5, not 7. A shared one-direction error (a bent rod used for every reading) must be corrected, not combined.
4. **The biggest term wins.** A doubt one third of another adds about 5 percent to the combined result and may be ignored (script section 3). Improve the largest first (A07 ch 1 section 8.4).
5. **A standard must be better than what it checks:** at least 3 to 1 between the tolerance of the instrument tested and the uncertainty of the standard (section 7.3).
6. **Doubt accumulates along a chain.** Keep chains short and write each link down.
7. **A record is part of the instrument.** An unrecorded calibration, a year on, never happened.
8. **Two methods, compared, give the real uncertainty** (section 9; D10 ch 4 principle 7).

## 4. Prerequisites and materials

Prerequisites. D10 ch 1 (safety) and ch 2 (balance, weighing log); ch 3 and ch 4 for thermometer and length work; A07 ch 1 (readings, mean, spread, the 95 percent band, the no-overlap rule, the t-rule, rounding), A07 ch 2 (arithmetic; squares and square roots by hand), the A07 ch 1 record page (section 13). For records in a community see A08; in a clinic or pharmacy, D03.

Materials for one bench:

| Item | Quantity | Notes and substitutions |
|---|---|---|
| Bound notebook, numbered pages | 1 per worker | Sewn or stitched; pages numbered before use so that a missing page shows. Loose sheets: stitch into a book at once. |
| Permanent writing | 2 | Ink or carbon pencil resists water better than soft pencil; keep a pencil for the field in cold (ink freezes below about minus 10 C [UNVERIFIED]). |
| Reference standards | from ch 2 and ch 4 | Weights, rods, flasks, thermometer, clock. |
| Locked box, ruler, tags | 1 each | Masters and original register in the box (two keys); a ruler for ruling tables; a tag per instrument. |
| Register book | 1 | The master-standards register of ch 4 section 13; extended here (section 12). |
| Waterproof, fire-resistant storage for the second copy | 1 | A sealed tin or jar kept in a different building. |

Units used. Percent (%), parts per thousand, the quantity symbols used below: x for a reading, x-bar the mean, s the spread, n the number of readings, u a standard uncertainty (one standard deviation), U an expanded uncertainty (about 95 percent, from two u), t the multiplier from A07 ch 1 Table 1, H the 95 percent half-width. Gram (g), millilitre (mL), millimetre (mm), degree Celsius (C), second (s).

## 5. Condition tiers

- **Standard**: a numbered bound notebook per worker; a register with dated calibrations; tagged instruments; two copies of register and notebooks in two buildings; two named keepers; an annual audit.
- **Resource-constrained**: a shared hand-ruled notebook; a register in a second book; a weekly hand copy; one keeper and one witness.
- **Emergency**: loose sheets stitched into a book each day; value, units, date and initials; one fair copy in a dry tin.
- **Last resort**: write each result where it was made, with date and initials, and collect it later. An unrecorded measurement is a rumour.

## 6. Method in one page

1. Name the instrument, its division, range, use and the master it is checked against.
2. Take at least 5 readings in random order under steady conditions; record each as written, with units (A07 ch 1 section 5).
3. Compute the mean, spread s and half-width H = t s / sqrt(n) (A07 ch 1 section 6).
4. List the other doubts, size each in the unit of the result, combine in quadrature, double for U (section 7).
5. Check against a better standard; write the correction and its uncertainty; tag the instrument (section 8).
6. Repeat later and plot against time to find drift (section 9).
7. Write all of it by the notebook rules; copy, store and keep custody (sections 10 to 12).

## 7. Uncertainty and the error budget

### 7.1 Three words: resolution, repeatability, accuracy

- **Resolution** is the smallest change the instrument can show. A pointer balance with divisions of 0.1 g has a resolution of 0.1 g.
- **Repeatability** is how closely repeated readings of the same thing under the same conditions agree. It is the spread s of section 6 of A07 ch 1.
- **Accuracy** is closeness to the true value, set by the standard behind the instrument. It cannot be seen from repeats alone.

An instrument with fine resolution, tight repeatability and a wrong zero or a wrong master is precise and wrong. The budget below asks about all three.

### 7.2 Sources of doubt: the list to go through

For each instrument and each procedure, work down this list and write a size or a reason to ignore each item:

1. **Reading resolution.** Use half a division as the half-width of a rectangular band; the standard uncertainty is half a division divided by the square root of 3, which is 0.29 of a division for half-division reading (script section 2: a 0.1 g division gives u = 0.029 g; a 0.5 C thermometer, 0.14 C; a 0.2 s stopwatch, 0.058 s).
2. **Repeat scatter.** s over the square root of n; use A07 ch 1 Table 1 for the half-width.
3. **The standard.** The master's own uncertainty, from its calibration record (section 8).
4. **Zero.** Zero error before and after use (the weighing log of ch 2 section 12 records both).
5. **Environment.** Temperature (ch 3 and ch 4: rods and flasks change with temperature), air buoyancy (ch 2 section 8.3), humidity, draught, vibration, sunlight on a balance.
6. **Method.** Parallax, meniscus, timing reaction, tilt (cosine error), unequal arms (ch 2 section 8.2), thread weight in density weighing.
7. **Operator, sample, constants.** Different people read differently (test with two operators); the sample may change while measured (evaporation, warming by the hand); a constant from a table may itself be wrong [UNVERIFIED if not checked].

### 7.3 Combining: the rule and the three shortcuts

If a result R depends on inputs that are independent of one another and each has a standard uncertainty u_i (in the unit of R), the combined standard uncertainty is the square root of the sum of the squares:

u_c = sqrt(u_1^2 + u_2^2 + ...).

Three shortcuts cover most bench work (the numbers below are from script section 3):

1. **Sums and differences: add absolute doubts in quadrature.** A mass found by difference, full minus tare, has u = sqrt(u_full^2 + u_tare^2). With a 0.1 g division each reading has u = 0.029 g, plus a repeat scatter of 0.04 g, giving u_c = 0.057 g and U = 0.114 g (about 0.12 percent on 99.7 g of water). Subtracting two large numbers can lose precision: two weights of 1000 g each good to 0.5 g give a difference good to 0.7 g, which on a net of 10 g is 7 percent.
2. **Products and quotients: add relative doubts in quadrature.** A density of 99.70 g in 100.0 mL: mass relative doubt 0.070 percent, volume relative doubt 0.50 percent (0.5 mL in 100), combined 0.505 percent. The volume dominates; improving the balance would be wasted. A rectangle 20.0 m (1 percent) by 10.0 m (1 percent) has area 200 m^2 with 1.41 percent in quadrature, against 2 percent as a worst-case straight sum; A07 ch 1 section 7 rule 6 gives the safe, larger figure. Use the worst case for anything safety-related.
3. **Powers: multiply the relative doubt by the power.** A cube of 100 mm sides with 0.05 mm uncertainty per side has 0.15 percent in volume, 1.5 mL (script section 3; D10 ch 4 section 8.1). A pendulum value of g from g = 4 pi^2 L / T^2 doubles the relative doubt of T: with L = 0.994 m (0.5 mm doubt) and T = 2.000 s (0.002 s doubt) g = 9.8104 m/s^2, relative doubt 0.21 percent, of which 0.20 percent is the clock and 0.05 percent the rod, so the clock is what to improve.

The **ratio rule** (principle 5) in practice: a balance with a tolerance of 1 g must be checked with a standard good to 0.33 g or better; a thermometer with a tolerance of 0.5 C by a reference good to 0.17 C.

### 7.4 Expanded uncertainty, rounding and reporting

1. Combine into u_c. Multiply by 2 for U, which covers the true value about 19 times in 20 if nothing steady is hiding (consistent with A07 ch 1 section 6.1). For few readings, use the t multiplier of A07 ch 1 Table 1 instead of 2 for the scatter term.
2. Round U to one significant figure (two if the first digit is 1 or 2). Round the result to the same decimal place. Examples from script section 8: 99.7234 g with U 0.14 g is written 99.7 +/- 0.1 g; 0.99724 with U 0.0007 is 0.9972 +/- 0.0007; 998.207 with U 0.4 is 998.2 +/- 0.4 (A07 ch 1 section 7 rule 7).
3. Write the confidence (about 95 percent), n, and the date and instrument: "99.7 +/- 0.1 g (about 95 %, 5 readings, balance B2, 14 Dec)".
4. Do not report more digits than the doubt supports; do not report fewer than the instrument's resolution if the readings are being used again.

### 7.5 Worked budget: mass of water for a flask test

Test: calibrate a 100 mL flask by weighing water (D10 ch 4 section 8.2). Sources and sizes (script section 3 and the ch 2 and ch 4 tables):

| Source | Size | Relative effect |
|---|---|---|
| Balance resolution, two readings | 0.029 g each | 0.04 percent |
| Repeat scatter, 5 fills | 0.04 g | 0.04 percent |
| Weights against master (ch 2) | 0.05 g [UNVERIFIED, from the working-set comparison] | 0.05 percent |
| Water temperature, 1 C | density 0.02 percent per C near 20 C [UNVERIFIED rounding of ch 2 Table 1] | 0.02 percent |
| Meniscus setting, 0.5 mm in a 10 mm neck | 0.04 mL | 0.04 percent |

Combined by quadrature the budget is about 0.09 percent, so U is about 0.18 percent, 0.18 mL on 100 mL. The list shows balance, repeat and meniscus are the main terms and all are cheap to improve: use a narrower neck, weigh to 0.05 g, and take more fills.

## 8. Calibration

### 8.1 What calibration is

Calibration is comparing an instrument with a better standard at several points over its range, and writing the difference and its uncertainty. It is not adjusting the instrument. If the instrument can be adjusted (a balance pointer, a thermometer scale), adjust it, then compare again and record both the as-found and the as-left values.

### 8.2 The comparison procedure

1. Equalise: instrument and standard in the same room for at least 1 hour (longer for large masses and glass); record temperature (ch 3).
2. Choose points: at least 5 over the range, including near the ends and where the instrument will be used most (for a balance, 10, 25, 50, 75 and 100 percent of capacity).
3. At each point read the standard and the instrument in alternating order, A B B A (instrument, standard, standard, instrument), 3 times, to cancel drift in a linear trend; average (A07 ch 1 section 5).
4. Write the correction at each point: correction = standard value minus instrument reading.
5. Write the uncertainty of the correction: the combined doubt of the standard, the scatter of the readings and the resolution (section 7).
6. Plot the correction against reading. A flat line means a zero offset, a sloping line a scale error, a curve a nonlinearity or a fault. Draw a smooth line through the points only if they lie on one; otherwise report each point.
7. Tag the instrument: ID, date, corrections, uncertainty, next due date, and initials (section 12).

### 8.3 Calibration chains and how doubt grows

A chain runs from the best standard available to the object of interest. For mass: a surviving master mass or a mass made by water (ch 2), then a working weight set, then a test weight, then the object. Script section 5: four links of 0.05 percent each combine to 0.050, 0.071, 0.087 and 0.100 percent along the chain, against 0.20 percent for a straight sum. Where a link is only twice as bad as the one above it, carry it in the budget; where it is three or more times better than the object it checks, the link adds little. Keep chains to three links where possible.

| Quantity | Top of the chain | Working link | Check |
|---|---|---|---|
| Mass | Surviving master or water-made weights (ch 2) | Working weight set | Weighing the same object on two balances |
| Length | Master rod from the pendulum or a surviving metre (ch 4) | Working rod, tape | Rod against rod at one temperature |
| Volume | Water mass in flask (ch 4) | Working measures | Fill and weigh three times |
| Time | Noon shadow, pendulum (ch 4) | Water clock, working clock | Rate over 10 days |
| Temperature | Ice point and boiling point at local pressure (ch 3) | Working thermometer | Compare at three points |

### 8.4 Corrections

A known, repeatable error is applied as a correction (a plus or minus number) and not as an uncertainty. A balance reading 0.3 g high at 100 g is corrected by subtracting 0.3 g; the uncertainty of the correction remains in the budget. Do not correct and ignore the uncertainty. Do not correct for an effect that you have not measured. Air buoyancy of a weight against 8000 kg/m^3 weights, for example, adds about 0.094 percent to water mass in air (script section 10: 100.00 g read, 100.094 g true, at 1.07 kg/m^3 air [UNVERIFIED air density at about 920 hPa and 15 C]), which exceeds the budget total above and must be written in (ch 2 section 8.3).

## 9. Repeat tests, drift and agreement

### 9.1 Number of repeats

For a first estimate 5 readings are enough; for deciding between two things, see A07 ch 1 section 8. How many are needed to reach a target half-width follows from section 6 of A07 ch 1. With s = 0.0216 about a mean of 0.40 (A07 ch 1 worked example 1, reproduced by script section 1: mean 0.400, H = 0.0200 with 7 readings), script section 4 gives:

| Target H | Readings needed (with s as given) |
|---|---|
| 0.03 | 5 (H = 0.027) |
| 0.02 | 8 (H = 0.018) |
| 0.01 | 30 (H = 0.0081) |
| 0.005 | more than 50 |

Halving H costs about four times the readings; improving the instrument is cheaper. (A07 ch 1 Table 1 prints H/s as 0.92 for n = 7; 2.45 over the square root of 7 is 0.926; rounding only.)

### 9.2 Replication and reproducibility

- **Repeat**: same operator, instrument and day. **Replicate**: another day (tests drift). **Reproduce**: another operator or instrument (tests the method and the training).

When the reproduced value differs from the repeat by more than 2 sqrt(u_a^2 + u_b^2), something is wrong (script section 7). The flask measured by weighing (1000.4 mL, u 0.6) and by dimension (999.1 mL, u 1.0) differ by 1.3 mL against a limit of 2.3 mL: they agree. The master rod against the pendulum length, 994.0 and 994.9 mm with u 0.3 and 0.4 mm, differ by 0.9 mm against a limit of 1.0 mm: they only just agree and should be re-checked (D10 ch 4 test 2 allows 0.5 mm).

### 9.3 Drift and the control chart

An instrument that shifts slowly is detected by logging a stable check at regular intervals: the zero of a balance, the ice point of a thermometer, the rate of a clock. Plot the check against date. Script section 6 gives ten daily zero readings (in divisions): 0.0, 0.1, minus 0.1, 0.0, 0.2, 0.1, 0.3, 0.2, 0.4, 0.4. The mean is 0.16 and the spread 0.17 but the first-half mean is 0.04 and the second-half 0.28; the least-squares slope is 0.049 divisions per day with a standard error 0.010, a ratio of 4.7 (A ratio above about 2.3 for ten points is a real trend [UNVERIFIED t value for 8 degrees of freedom]). The spread alone would have hidden this: the scatter looked small and the instrument was moving.

Rules: from a quiet baseline of at least 10 checks compute the mean and spread; draw lines at mean plus or minus 2 s (warning) and plus or minus 3 s (action); recheck the instrument when a point passes the action line, or when 7 points in a row fall on one side of the mean [UNVERIFIED rule of thumb].

### 9.4 Questioning a reading

A07 ch 1 section 6.4 allows one rule only: a reading differing from the mean of the others by more than three times their spread is re-taken, never discarded. Record both; write what probably went wrong with the first. If it repeats, you have found something real. Never drop a point because it spoils the line.

## 10. The laboratory notebook

### 10.1 Rules

1. Use a bound, page-numbered notebook; one project per section; the first page is an index kept up to date.
2. Write the date, your name, the page number and the place on every page; the time and temperature when they matter.
3. Write at the time, not afterwards. A reading is written where it is made, in the notebook itself, not on a scrap to be copied.
4. Write the purpose, the method (or the reference to a procedure: "per D10 ch 2 section 10, step 3"), the instruments by ID, the raw readings, the calculation, the result with uncertainty and the conclusion.
5. Keep raw readings and calculations separate: readings in a table, calculations below.
6. Units on every number. Write "99.7 g", not "99.7".
7. Never erase and never overwrite. Draw a single line through an error so it remains readable, write the correct value beside it, and initial and date the correction with a short reason.
8. Do not leave blank spaces; draw a diagonal line through unused space so nothing can be added later.
9. Record failures and surprises the same way as successes. A negative result stops the next worker repeating the experiment.
10. A second person reads and signs the page each week ("read and understood, date, name"). The witness is not checking the science, only that the page is complete and untouched.

### 10.2 The page layout

A page (print and copy; see D10 ch 2 section 12 for the weighing-log columns, which this extends):

| Field | Entry |
|---|---|
| Page number / date / name | |
| Project and purpose | |
| Instruments (ID, calibration date, correction) | |
| Conditions (temperature, pressure, draught, lighting) | |
| Method (reference or steps) | |
| Raw readings (table, with units) | |
| Calculation | |
| Result and uncertainty | |
| Check (second method, second person) | |
| Notes, surprises, follow-up | |
| Signed / witnessed / date | |

### 10.3 Corrections, late entries and lost pages

A correction is dated and initialled; a late entry is labelled "Late entry, made on [date] for work done on [date]". For a lost or damaged page, note it in the index with what is thought to have been on it and who says so; do not reconstruct the numbers. A book that has been wet is dried flat, interleaved with clean paper, never heated; copy damaged pages before handling [UNVERIFIED conservation advice].

### 10.4 Graphs and tables

Plot the varied quantity on the horizontal axis; label axes with quantity and unit; mark each point with a cross sized to its uncertainty; draw one line for the model, not a join-the-dots path. Give each table a title, unit-bearing column heads and the instrument ID. For copying tables see A07 ch 3.

## 11. Copying, checking and record custody

### 11.1 Why copying is a danger point

A copied number is wrong more often than a measured one when nobody checks. If one copier makes a wrong entry once in a hundred and an independent person checks each entry against the original, a wrong entry survives about once in ten thousand (script section 9: 0.01 squared is 0.0001); three copies in a row, unchecked, give a chance of 3 percent that something is wrong somewhere (1 minus 0.99 cubed is 0.0297). The percentage rates are illustrations, not measured rates [UNVERIFIED].

### 11.2 Copy-check rules

1. Copy by reading aloud to a second person who follows the original; the copier writes, the reader reads, and then the copier reads back. Or copy twice independently and compare.
2. Check every number, unit and column total; totals in a copied table must still add up.
3. Mark the copy "Copy of [page] by [name], checked by [name], [date]". The copy never replaces the original.
4. Where the original is lost, the checked copy becomes the record, and the loss is noted in the index.

### 11.3 Custody of masters and records

1. Two named keepers per master standard and per register: a primary and a deputy. Each signs for the key.
2. A master standard is used only to calibrate working standards, never for routine work, and is lent to no one. Lend a working copy (D10 ch 4 section 14).
3. Each use of a master is written in the register: date, who, why, temperature, condition. A master that shows a change on comparison is a finding to be investigated; do not simply replace it.
4. Original books and registers are stored in a dry, locked box away from stoves and windows; the second copy is stored in a different building (fire, flood, theft).
5. Retain records for at least ten years, or for the life of the instrument and the product it measured, whichever is longer [UNVERIFIED period; no source read]. Do not destroy notebooks of a failed project; they contain the negative result.
6. When a keeper leaves or dies, hand over in the presence of a witness; inspect and compare the masters; record the handover in the register.

## 12. Extended register of standards and instrument tags

Extend the ch 4 section 13 register (print and copy):

| ID | Instrument | Range / division | Standard used | Last calibration | Corrections | U (about 95 %) | Next due | Keeper | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| B1 | Beam balance | 0 to 500 g / 0.1 g | Weight set W1 | | | | | | |
| W1 | Weight set | 1 g to 500 g | Water-made weights | | | | | | |
| R1 | Master rod | 1 m | Pendulum | | | | | | |

Tag each instrument with a card or scratched label: ID, date calibrated, next due, initials. Intervals: balances and thermometers 3 months and after any fall, transport or repair; rods 6 months [UNVERIFIED intervals; set by drift records]. If an instrument is found out of tolerance at its check, every measurement made with it since the last good check is suspect and must be listed (the "look back").

## 13. Steps (to be tried and corrected)

1. Write the instrument list and the register (section 12).
2. For each instrument find the best standard; if its uncertainty is not at least 3 times better than the instrument's tolerance, improve the standard first.
3. Calibrate at five points (section 8.2); write corrections and uncertainties.
4. Write the error budget for each routine measurement on a card at the instrument (model: section 7.5).
5. Start the drift log: a stable check every working day for 10 days (section 9.3).
6. Train each worker in the notebook rules; check the first three pages each week.
7. Run one reproducibility test with two operators (section 9.2).
8. Copy the register and notebook index to the second location and check the copy (section 11.2).
9. Annual audit: masters against each other, registers against each other, five notebook pages against the rules; record findings and remedies.

## 14. Inspection and tests

1. **Repeatability.** Five readings of one stable object give s consistent with the resolution.
2. **Calibration.** Corrections at five points lie on a smooth line; a point 3 times the expected uncertainty off the line is re-measured.
3. **Budget.** The root-sum-square of the listed doubts is within a factor of 2 of the observed spread; a larger gap means a missing or overlarge term.
4. **Agreement.** Two methods agree within 2 sqrt(u_a^2 + u_b^2).
5. **Drift.** A 10-day check shows a slope under 2.3 times its standard error, or a recorded trend with its rate.
6. **Notebook.** Three random pages are signed, dated, carry units, show no erasures, and their calculation can be redone by another person in 10 minutes.
7. **Copy.** A copy of a register agrees digit for digit; column totals match.
8. **Custody.** Both keepers can say where the masters and second copy are; the last use is in the register.

## 15. Failure modes and troubleshooting

| Symptom | Likely cause | Remedy |
|---|---|---|
| Readings scatter far more than the resolution | Draught, vibration, loose fit, operator | Find and remove; shield; fix the support; repeat in a quiet hour |
| Readings agree closely but disagree with the master | Systematic error: zero, scale, unequal arms, buoyancy | Calibrate; correct; try a second method (ch 2 section 8.2) |
| Two operators disagree | Parallax, technique | Agree and write a procedure; train; test again |
| Budget says 0.1 percent, comparison shows 1 percent | A missing source; the master is wrong | List the sources again; check the master against another |
| Drift in the control chart | Wear, temperature, dirt, spring creep | Clean, re-bed the edges, re-calibrate; shorten the interval |
| Entries differ between book and copy | Copying slip | Check against the original; mark the copy; find the source |
| Page missing | No page numbers, or tampering | Note in the index; investigate; do not reconstruct |
| Ink faded or smeared | Wrong ink or damp | Use carbon ink or pencil; copy and check; keep dry |
| Result not reproducible by a second group | Method not written fully; hidden condition | Rewrite the method with every condition; test in a joint session |
| Instrument tag out of date | Missed check | Quarantine until checked; do the look back (section 12) |
| Rounding in mid-calculation | Early rounding | Keep two extra digits until the last step |
| Units mixed (g and kg, mm and cm) | Blunder | Write units on every line; estimate the answer beforehand (A07 ch 1 section 7 rule 8) |

## 16. Maintenance

Keep notebooks dry and flat in a cool, locked box. Re-copy registers every 5 years or when the paper darkens, checking each copy. Repair bindings with thread, not tape. Re-ink fading entries only in a copy. Review the register yearly; retire instruments that fail twice.

## 17. Quick reference

| Item | Value or rule | Where |
|---|---|---|
| Combined doubt | square root of the sum of squares | section 7.3 |
| Expanded U | 2 u (about 95 percent) | section 7.4 |
| Standard to tested ratio | at least 3 to 1 | section 7.3, 8.3 |
| Four 0.05 percent links | 0.10 percent combined (0.20 straight sum) | section 8.3 |
| Repeats for H of 0.02 (s 0.0216) | 8 | section 9.1 |
| Agreement test | difference no more than 2 sqrt(u_a^2 + u_b^2) | section 9.2 |
| Drift alert | slope above 2.3 times its standard error (10 points) | section 9.3 |
| Control lines | mean plus or minus 2 s, 3 s | section 9.3 |
| Copy with checker | error rate squared | section 11.1 |
| Water in air against 8000 kg/m^3 weights | +0.094 percent | section 8.4 |

## 18. Figure list (for the illustrator)

- D10-F27: resolution, repeatability and accuracy as three target diagrams.
- D10-F28: error-budget bar chart for the flask test of section 7.5.
- D10-F29: calibration correction against reading: flat, sloped and curved.
- D10-F30: a calibration chain with doubt rising along it.
- D10-F31: control chart of the ten zero readings of section 9.3 with limits.
- D10-F32: notebook page layout with a struck-through, initialled correction.

## 19. Cross-references, substitutions and sources

Cross-references: D10 ch 1 (safety and eye protection), ch 2 (balance, weighing log, buoyancy, double weighing), ch 3 (temperature and thermometer calibration), ch 4 (standards, register, flasks, pendulum), ch 6 to 12 (every later chapter uses this budget); A07 ch 1 (fair tests, the mean and 95 percent band, rounding, the record page, the stick balance, the arithmetic of risk), A07 ch 2 (arithmetic), A07 ch 3 (copying tables), A07 ch 6 and ch 7 (loads and safety factors), A07 ch 11 (records and education); A08 (trade, standard weights); D03 (clinic and pharmacy records); D05 ch 3 (limits, fits and measuring tools; uncertainty of workshop gauges); D02 ch 2 (hazards of dust and chemicals at the bench); A04 ch 6 (basic chemistry and safe laboratory practice).

Substitutions: carbon-black and gum ink for bought ink; stitched leather or cloth for a bound cover; a slate for rough work; sheets of rag paper rather than wood-pulp paper where available [UNVERIFIED longevity]; a sealed jar for a fire-resistant box.

Sources and verification status. Read in the repository on 2026-12-05: `manuscript/A07/ch01-fair-tests-and-error.md` (Table 1, sections 5 to 8, 13: the mean, spread, 95 percent half-width, worked example 1 reproduced in script section 1; the steady-error rule; the record page); `manuscript/D10/ch02-mass-weighing-and-density.md` (weighing log columns; air buoyancy section 8.3); `manuscript/D10/ch04-length-volume-and-time-standards.md` (register, principles, tests); `central-alberta-library/v07-c01-mathematics-measurement-pass4-addendum.md` (field cautions); `central-alberta-library/v07-c06-literacy-education-records.md` was not read in detail for this chapter [UNVERIFIED relevance]. No web lookup was made. Computed by `calc/ch05_calc.py`: the t-table half-width ratios, resolution uncertainties, quadrature examples (mass difference, density, area, cube, pendulum g), repeats-to-target table, calibration-chain growth, drift slope, agreement tests, rounding examples and copy-error arithmetic. Not verified: the general guidance on uncertainty (the quadrature rule, k = 2 and the 3-to-1 ratio are standard metrology practice recalled by the author, not checked against a named standard), the t value for 8 degrees of freedom, the control-line rules, retention periods, calibration intervals, conservation advice, ink-freezing temperature, the percentage copy-error rates, and every procedure (untried). Example data (balance zeros, flask volumes) are invented for the exercise. Verification level: draft, calculation-checked.

Chapter status: complete draft, written 2026-12-05 by task T6. Not specialist-reviewed.
