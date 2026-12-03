# A07 Chapter 1D — Calculating without power: logarithm tables, the slide rule, the abacus and the counting board

Status: DRAFT, calculation-checked by the author. Develops Vol07 Ch1 Part 6 (sections 6.1 to 6.4, Exercises 6) and the printed log table and arithmetic aids of Pass-3 Addenda A and B. The original text is preserved unchanged in the archive; nothing here replaces it. Every number marked "script" comes from review/calc/A07_calc_tools_calc.py (run 2026-12-03, 81 assertions pass, 0 fail; output saved in review/calc/A07_calc_tools_calc_output.txt). Pure mathematics: no external source was consulted. Historical remarks are not made. No slide rule, abacus or counting board has been built or tested by anyone; the accuracy figures for a hand-made rule are simulations of the stated reading error, not measurements. No specialist review. NOT publication-approved.

## 1. Purpose

To let a community with no electricity and no manufactured calculators do three kinds of work quickly and with known accuracy:

1. **Multiply, divide, raise to powers and take roots** to three or four figures (carpentry, gearing, milling, volume of tanks, interest and herd growth, surveying with the trigonometry of A07 Ch1B). The tools are a four-figure table of logarithms, a slide rule that is the same table drawn as a length, and the Russian doubling-and-halving method.
2. **Add and keep accounts** without error, with a counting frame (abacus) or a counting board, and check every total (Chapter 1C: nines and elevens).
3. **Build and check the tools themselves** so that they can be reproduced from nothing: how to compute the table from five numbers (2, 3, 5, 7 and the rule 1 + e), how to copy it without error, how to engrave a slide rule from it, and how to tell that a copy or a rule has gone wrong.

New in this chapter, beyond the original text: (a) the original printed log table (900 entries) re-read entry by entry and found correct; (b) a near-miss relation for every prime up to 97, so the whole table can be rebuilt from the four anchor logs; (c) a copyist's check (second differences) that catches transcription errors in a table copied by hand, with measured detection rates; (d) the measured accuracy of a hand-made 25 cm slide rule; (e) the limits of the rule of 72; (f) four operating conditions with stop rules.

## 2. Principles

1. **A logarithm turns multiplication into addition.** log(ab) = log a + log b. Everything in this chapter, from the table to the slide rule, is that one fact, written either as numbers (a table) or as lengths (a rule).
2. **A table is a stored calculation.** Computing once and storing for a community saves every later user the work, if the copy is correct. A table copied with errors is worse than none, because it is trusted. Hence the copyist's check (Section 7D).
3. **Five digits of work for four digits of answer.** Carry one more decimal than you will report; round once at the end.
4. **Accuracy is set by the instrument, not by the arithmetic.** A four-figure table gives about 1 part in 2,000 per lookup (script T6: after interpolation the log is within 1 x 10^-4, which is 0.0115 % in the number); a 25 cm slide rule read to ±0.25 mm gives 0.23 % per reading (script T5). Report only the figures the instrument supports (Chapter 1C, error control).
5. **Place the decimal point by estimation.** A table, a rule and an abacus give digits, not magnitude. Estimate first (Chapter 1C 7A); the estimate and the digits must agree.
6. **Two independent checks.** An estimate for size and a nines-and-elevens check (or a second method) for digits. A result that matters (a dose, a load, a price) is calculated twice by different routes.
7. **Slow and sure beats fast and wrong.** The counting board is slower than the rule and cannot go wrong in the same way. When an error costs more than the time saved, use the slower tool.

## 3. Prerequisites

- Arithmetic with place value and checks: A07 Ch1C section 7A (nines, elevens, estimation).
- Squares, square roots by averaging and the table of squares: A07 Ch1C section 7B and 7E.
- A fixed length standard and a divided rod, so that "25 cm" is the same length for everyone: A07 Ch1A.
- For Section 7B (building a slide rule): ability to rule fine lines with dividers and a scriber or knife. For Section 7D: patience and a second person to proof-read.
- Reading ability and a way to write numbers durably (ink or scribed marks); see Vol07 Ch6 for records and copies.

## 4. Materials

| Item | Use | Quantity | Alternatives |
|---|---|---|---|
| Seasoned hardwood or bamboo or bone, flat and straight, about 30 cm x 25 mm x 6 mm | Body (fixed scale D) and slide (moving scale C) of the rule | 3 strips (body upper, body lower, slide) | Hard cardboard or layered paper strips glued with starch paste (Condition 2) |
| Same material, thin, 2 strips | Guide rails so the slide runs without play | 2 | Folded card |
| Fine-point scriber (hardened nail, thorn, bone) | Cutting the divisions | 1 | Pen with permanent ink or soot-and-oil on a lightly scored line |
| Dividers (two pointed sticks pinned at one end) | Transferring distances from the table | 1 | Strip of paper with notches |
| Straight edge tested by the flip test (Ch1C Tools C) | Ruling lines | 1 | Taut thread |
| Square (rope or board, Ch1C) | Keeping divisions at right angles to the edge | 1 | Folded paper corner |
| Hardwood frame, 13 rods of cane or hardwood dowel, 130 drilled beads | Ten-bead abacus (Russian style) | 1 frame | Cord on a frame; seeds, nuts, fired clay beads (Vol04), pierced stones |
| Flat board or levelled sand tray, 12 pebbles or counters per line | Counting board | 1 | Lines scratched on the floor with a stick |
| Bound record book, durable ink | The table book (Section 6.4) | 2 copies | Scribed clay or slate tablets, kept dry |
| Cord marked in knots | Tally and finger-binary practice | 1 | — |

## 5. Tools and how to make them

No step may depend on a manufactured instrument. Each tool below is made from the tools of A07 Ch1A and 1C.

**A. The dividers.** Two straight sticks of the same hardwood, about 20 cm long, drilled at one end and pinned with a peg that grips by friction. Sharpen both tips to a point and harden them in fire. Test: close the tips onto a mark, then onto a second mark of the master rod; the span should reproduce to ±0.2 mm on five repeats. If it does not, the pin is loose; wedge it or re-drill.

**B. The scriber.** A nail or bone splinter ground to a point on a stone; hold it at a steep angle so it cuts a line about 0.1 mm wide. A line that is wider than 0.3 mm uses up the reading accuracy (Table 4).

**C. The straight edge and the flip test.** From Ch1C: draw a line, turn the edge over end for end, draw a second line from the same ends; the two lines coincide only if the edge is straight.

**D. The slide-rule body and slide (Section 7B).** Two matched strips are planed from one piece of wood, so that they move together with humidity and temperature. Cut a groove so that the slide fits with no play sideways and slides under the thumb without sticking. Wax the groove (beeswax or tallow, thin).

**E. The abacus frame.** Rectangular wood frame, internal width about 30 cm for 13 rods. Drill the sides at 25 mm spacing; push rods (cane, hardwood dowel, tough wire) through and secure with pegs. Thread 10 beads per rod; each bead should move freely but not so freely that it slides by itself when the frame is tilted. Tilt test: tilt the frame 20 degrees; no bead should move on its own.

**F. The counting board.** Draw parallel lines on a board, labelled ones, tens, hundreds, thousands, from the player's side outward; the space between two lines holds a counter worth five of the line below. Counters are pebbles or seeds, 12 per line (Section 10, Table 6).

## 6. Substitutions

- **No seasoned hardwood:** strips of hard card glued in three layers with starch paste, pressed flat for a day; the divisions are inked. Card swells with damp air; keep dry (Section 15).
- **No scriber or ink:** score the divisions with a knife tip and rub soot and oil into the scores.
- **No dividers:** use a strip of paper on which you mark the distances in turn.
- **No hardwood beads:** seeds, fired clay beads, knotted cord segments; any 10 identical items per rod.
- **No frame:** draw the rods in sand and use pebbles (this is the counting board).
- **No table book and no rule:** the formulae of this chapter, the doubling-and-halving method (Section 7F) and the rule of 72 are short enough to be learned by heart; the near-miss method of Section 7A rebuilds every logarithm from four numbers.

## 7. Procedure (standard conditions)

### 7A. Building logarithms from five numbers (Vol07 6.1)

**Principle.** If 10^x = N then x = log N. The three facts used: log 10 = 1; log(ab) = log a + log b; for small e, log(1 + e) = 0.43429 (e − e²/2 + e³/3 − …).

**The series, and how many terms to keep** (script T2). The two-term series 0.4343 (e − e²/2), used in the original, is good to 5 decimals (error below 5 x 10^-6) while |e| ≤ 0.032 for positive e. The three-term series is good to |e| ≤ 0.083. At e = 0.024 (the original's 2^10 = 1,024 example) the errors of the one-, two- and three-term series are 1.2 x 10^-4, 2.0 x 10^-6 and 3.5 x 10^-8. So: **keep two terms when |e| < 0.03; use three terms or a smaller e otherwise.** The one-term shortcut log(1 + e) ≈ 0.4343 e is good only to about 4 decimals even for e = 0.024.

**Anchors by near-miss** (as in the original, all reproduced by script):
- 2^10 = 1,024 = 10^3 x 1.024: log 2 = (3 + log 1.024)/10 = **0.30103**.
- 3^4 = 81 = 8 x 10 x 1.0125: log 3 = (3 log 2 + 1 + log 1.0125)/4 = **0.47712**. (The original writes the small term as 0.00540; the two-term series gives 0.005395, which rounds to 0.00540 correctly and to 0.00539 only if you truncate. Either gives 0.47712.)
- log 5 = 1 − log 2 = **0.69897**.
- 7^2 = 49 = 50 x 0.98: log 7 = (2 − 0.30103 + log 0.98)/2 = **0.84510**.

**Every prime to 97, from those four** (own addition; script T3). For any prime p, find a power p^k (k = 1, 2 or 3) within about 1 % of a product s of 2, 3, 5 and 7 only. Then log p = (log s + log(1 + e))/k with e = p^k/s − 1, and e is so small that the two-term series is enough (worst error 1.1 x 10^-8 in exact arithmetic over all 21 primes). Two simple cases first:
- **11:** 11 x 9 = 99 = 100 x 0.99, so log 11 = 2 + log 0.99 − 2 log 3 = 2 − 0.00436 − 0.95424 = **1.04139** (a five-decimal hand run gives 1.04140; see the rounding note below).
- **13:** 7 x 11 x 13 = 1,001 = 10^3 x 1.001, so log 13 = 3 + log 1.001 − log 7 − log 11 = 3 + 0.00043 − 0.84510 − 1.04139 = **1.11394**.

**Table 1. Logs of the primes 11 to 97 by near-miss.** Column "hand" is the value obtained by carrying 5 decimals at every step, in the order shown; column "true" is correct to 5 decimals (computer). The two differ by at most one unit in the fifth decimal (worst hand-run error 8.3 x 10^-6, script T3).

| p | relation | s (factors) | hand | true |
|---|---|---|---|---|
| 11 | 11^3 = 1,323 x (1 + 0.00605) | 3^3 x 7^2 | 1.04139 | 1.04139 |
| 13 | 13^3 = 2,205 x (1 − 0.00363) | 3^2 x 5 x 7^2 | 1.11394 | 1.11394 |
| 17 | 17^3 = 4,900 x (1 + 0.00265) | 2^2 x 5^2 x 7^2 | 1.23045 | 1.23045 |
| 19 | 19^3 = 6,860 x (1 − 0.00015) | 2^2 x 5 x 7^3 | 1.27876 | 1.27875 |
| 23 | 23^3 = 12,150 x (1 + 0.00140) | 2 x 3^5 x 5^2 | 1.36173 | 1.36173 |
| 29 | 29^2 = 840 x (1 + 0.00119) | 2^3 x 3 x 5 x 7 | 1.46240 | 1.46240 |
| 31 | 31^2 = 960 x (1 + 0.00104) | 2^6 x 3 x 5 | 1.49136 | 1.49136 |
| 37 | 37^3 = 50,625 x (1 + 0.00055) | 3^4 x 5^4 | 1.56820 | 1.56820 |
| 41 | 41^2 = 1,680 x (1 + 0.00060) | 2^4 x 3 x 5 x 7 | 1.61278 | 1.61278 |
| 43 | 43^3 = 79,380 x (1 + 0.00160) | 2^2 x 3^4 x 5 x 7^2 | 1.63347 | 1.63347 |
| 47 | 47^3 = 103,680 x (1 + 0.00138) | 2^8 x 3^4 x 5 | 1.67210 | 1.67210 |
| 53 | 53^2 = 2,800 x (1 + 0.00321) | 2^4 x 5^2 x 7 | 1.72427 | 1.72428 |
| 59 | 59^3 = 205,800 x (1 − 0.00205) | 2^3 x 3 x 5^2 x 7^3 | 1.77085 | 1.77085 |
| 61 | 61^3 = 226,800 x (1 + 0.00080) | 2^4 x 3^4 x 5^2 x 7 | 1.78533 | 1.78533 |
| 67 | 67^3 = 301,056 x (1 − 0.00097) | 2^11 x 3 x 7^2 | 1.82608 | 1.82607 |
| 71 | 71^2 = 5,040 x (1 + 0.00020) | 2^4 x 3^2 x 5 x 7 | 1.85126 | 1.85126 |
| 73 | 73^3 = 388,962 x (1 + 0.00014) | 2 x 3^4 x 7^4 | 1.86332 | 1.86332 |
| 79 | 79^2 = 6,250 x (1 − 0.00144) | 2 x 5^5 | 1.89762 | 1.89763 |
| 83 | 83^3 = 571,536 x (1 + 0.00044) | 2^4 x 3^6 x 7^2 | 1.91908 | 1.91908 |
| 89 | 89^3 = 705,600 x (1 − 0.00089) | 2^6 x 3^2 x 5^2 x 7^2 | 1.94939 | 1.94939 |
| 97 | 97^2 = 9,408 x (1 + 0.00011) | 2^6 x 3 x 7^2 | 1.98678 | 1.98677 |

(Each "hand" value is the log of the prime itself; the log of 10 is 1, so the printed four-figure table entry for p/10 is the mantissa of the value with the integer part dropped.)

**Rounding note.** Carry five decimals through every addition and subtraction and round only the final value; rounding each term separately can leave the last digit one unit out (log 11 = 1.04140 instead of 1.04139 when the −0.00436 is rounded first). One unit in the fifth decimal is below the four-figure table's resolution.

**Every other entry** is then a sum: log 143 = log 11 + log 13 = 2.15533 (script T11; 10^0.15533 = 1.430, so 143 ✓), log 4.2 = log 6 + log 7 − 1 (A.3 of the original), and any number that factors into primes ≤ 97 is a sum of at most a few table values. For a number that has a larger prime factor, use the interpolation of 7C instead.

**Method 2: repeated square roots of 10 (Briggs).** With the averaging method of Ch1C 7E, form √10 = 3.162278, then √3.162278 = 1.778279, then 1.333521, 1.154782, 1.074608, 1.036633, 1.018152, 1.009035 (script T4, eight roots; the first five match the original). The k-th root has logarithm 1/2^k. The linear shortcut log(1 + e) ≈ 0.4343 e agrees with 1/2^k to five decimals only from the ninth root onward (script T4), so the method is slow: nine square roots of seven-figure numbers to get one logarithm. It is useful for one thing: **checking a single table entry that you doubt**, because it uses no other table entry. Express the logarithm as a sum of binary fractions (log 2 = 0.30103 uses the 2nd, 5th, 6th, 8th, 12th and 18th roots) and multiply the corresponding roots together.

**Method 3: interpolation** is Section 7C.

### 7B. Building a 25 cm slide rule (Vol07 6.2)

**What it does.** Scale C slides along scale D. Both are the same logarithmic scale: the distance of the mark n from the left end is d(n) = L log10(n), where L is the length of the whole scale (25 cm here). Putting C's "1" over D's a places C's b over D's ab, because d(a) + d(b) = d(ab).

**Steps.**
1. Plane two matched strips with ruled edges; rule a fine centre line on each and a margin line.
2. Mark the end points: the left "1" at 0 and the right "10" at 25.00 cm, measured with the master rod (A07 Ch1A; error ±0.2 mm).
3. Mark the integers with dividers from Table 2 (taken from log10 n x 25 cm; reproduced by script T5 against the original, all match).
4. Mark the tenths and the other divisions from Table 3, also from log x 25 cm. Mark all 1.0 to 3.0 in steps of 0.1 (spacing 10 to 3.6 mm); 3 to 6 in steps of 0.2 (about 3 to 4 mm); 6 to 10 in steps of 0.5 or 0.2 (about 1.5 to 3 mm). The smallest division is limited by the width of the scribed line; do not mark more finely than 1 mm spacing.
5. Make the second strip identical, using the first strip's marks transferred with a straight edge. Any difference between the strips' divisions is a direct error in the answer.
6. Check: set C's 1 over D's 2; C's 3 must lie over D's 6 (7.53 + 11.93 = 19.46 cm; true 19.45; the original prints 19.46 as a sum of two rounded distances); C's 5 over 10 (right end); and C's 4 over 8.

**Table 2. Distances on a 25 cm scale (reproduced by script T5).**

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| d (cm) | 0 | 7.53 | 11.93 | 15.05 | 17.47 | 19.45 | 21.13 | 22.58 | 23.86 | 25.00 |

The same scale doubled to L = 50 cm: 0, 15.05, 23.86, 30.10, 34.95, 38.91, 42.25, 45.15, 47.71, 50.00 (script T5).

**Table 3. Intermediate marks, 25 cm scale (cm from the left end; to 0.1 mm, script).**

| n | d | n | d | n | d | n | d |
|---|---|---|---|---|---|---|---|
| 1.1 | 1.03 | 2.1 | 8.06 | 3.2 | 12.63 | 6.2 | 19.81 |
| 1.2 | 1.98 | 2.2 | 8.56 | 3.4 | 13.29 | 6.4 | 20.15 |
| 1.3 | 2.85 | 2.3 | 9.04 | 3.6 | 13.91 | 6.6 | 20.49 |
| 1.4 | 3.65 | 2.4 | 9.51 | 3.8 | 14.49 | 6.8 | 20.81 |
| 1.5 | 4.40 | 2.5 | 9.95 | 4.2 | 15.58 | 7.2 | 21.43 |
| 1.6 | 5.10 | 2.6 | 10.37 | 4.4 | 16.09 | 7.4 | 21.73 |
| 1.7 | 5.76 | 2.7 | 10.78 | 4.6 | 16.57 | 7.6 | 22.02 |
| 1.8 | 6.38 | 2.8 | 11.18 | 4.8 | 17.03 | 7.8 | 22.30 |
| 1.9 | 6.97 | 2.9 | 11.56 | 5.2 | 17.90 | 8.2 | 22.85 |
| | | | | 5.4 | 18.31 | 8.4 | 23.11 |
| | | | | 5.6 | 18.70 | 8.6 | 23.36 |
| | | | | 5.8 | 19.09 | 8.8 | 23.61 |
| | | | | | | 9.2 | 24.09 |
| | | | | | | 9.4 | 24.33 |
| | | | | | | 9.6 | 24.56 |
| | | | | | | 9.8 | 24.78 |

(2.0, 3.0, 4.0 ... 9.0 are in Table 2.)

**Using the rule.**
- **Multiply a x b:** slide C so that its left "1" is over a on D; read D under b on C. If b is beyond the end of D, use C's right-hand "10" over a instead and read D under b; the digits are the same, and estimation puts the decimal point. *Worked:* 2 x 3: C's 1 over 2, read 6 under C's 3. 4 x 5: C's right 10 over 4, read 2 opposite C's 5; the answer is 20 by estimation.
- **Divide a ÷ b:** put b on C over a on D; read D under C's "1" (or "10").
- **Chain of factors:** the distances add. 2.4 x 3.5 x 1.8 = 15.12: the three distances are 9.51 (2.4) + 13.60 (3.5) + 6.38 (1.8) = 29.49 cm; subtracting one scale length (25 cm) leaves 4.49 cm, the distance of 1.512, so the digits are 1512 (script T11 confirms the three distances add to the distance of 15.12). Move the slide once per factor.
- **Reading and decimal places:** the rule does not know where the decimal point is. 5 and 50 sit at the same place, 17.47 cm (script T5, Exercise 6.2).

**Accuracy of a hand-made rule** (script T5; simulation, not a measurement). A rule has three readings per product: the position of the first factor, the position of the second, the answer. If each reading is wrong by a uniform random error up to ±0.25 mm on a 25 cm scale, the error in the answer is, relative to the answer: 0.23 % worst for a single reading (log 10 x 0.025/25), **median 0.16 %, 95th percentile 0.45 %, worst 0.67 %** over 20,000 random products (the theoretical worst case is 0.69 %). So the original's statement that accuracy is "about 0.3 to 0.5 %" corresponds to the 95th percentile at ±0.25 mm per reading, and is optimistic for worst cases. With ±0.5 mm per reading, double all figures. A 50 cm rule halves the figures (Table 4).

**Table 4. Relative error per reading (script T5).**

| Scale length | Reading or graduation error | Error per reading | Worst-case product (3 readings) |
|---|---|---|---|
| 25 cm | ±0.25 mm | 0.23 % | 0.69 % |
| 25 cm | ±0.50 mm | 0.46 % | 1.38 % |
| 50 cm | ±0.25 mm | 0.12 % | 0.35 % |
| 50 cm | ±0.50 mm | 0.23 % | 0.69 % |

The relative error per reading is the same everywhere on the scale; it is the *absolute* resolution that varies: on the 25 cm rule the interval from 1.0 to 1.1 is 10.35 mm wide, from 9 to 10 it is 11.44 mm wide (script T5). Hence the rule reads the first digit and the second digit easily and the third by estimating a fraction of an interval.

### 7C. Using the printed four-figure table (Addendum A of the original)

The table of the original (rows 1.0 to 9.9, columns 0 to 9) is the mantissa of log10 for n = 1.00 to 9.99, in four digits. **Script T1 re-read all 900 entries and compared each with the correctly rounded value: no entry differs, and the table is non-decreasing from 0000 to 9996.** The original table is correct. It is not reprinted here (it is kept in the archive unchanged); the copying procedure of 7D applies to it.

**To find log n:** write n as (1 to 10) x 10^k; k is the characteristic, the table gives the mantissa. For numbers below 1, write the characteristic negative: log 0.384 = 0.5843 − 1.
**To interpolate a fourth digit:** log 3.472 = 0.5403 + 0.2 x (0.5416 − 0.5403) = 0.54056 (true 0.54058; script T6).
**To find n from its log (antilog):** find the mantissa in the table, read the number, place the decimal point from the characteristic; interpolate the same way.

**Accuracy of the table** (script T6). Over all n from 1.000 to 9.989 the interpolated log is within 1.0 x 10^-4 of the true log (worst case, so 0.0115 % in the number); do not report more than four significant figures. All six worked examples of Addendum A.2 reproduce (script T6): 3.47 x 2.86 = 9.925 (true 9.924); 6.25 x 0.384 = 2.40; 9.2 ÷ 3.1 = 2.97 (true 2.968); 4.8^3 = 110.6 (interpolation gives 110.56; true 110.59); √700 = 26.46 (true 26.458); gears 3.4 x 2.7 = 9.18.

**New worked examples (script T11).**
1. **Volume of a cylindrical tank**, radius 0.62 m, height 1.35 m, V = pi r² h. log pi = 0.4971 (interpolated at 3.1416); log 0.62 = 0.7924 − 1; so 2 log r = 1.5848 − 2; log 1.35 = 0.1303. Sum: 0.4971 + (1.5848 − 2) + 0.1303 = 0.2122 (taking the integer parts together), antilog 1.630 m³. True 1.6303 m³; the table result is 0.013 % low. That is 1,630 litres.
2. **Compound growth.** A herd growing 6 % a year in ten years: 1.06^10; log 1.06 = 0.0253; x 10 = 0.2530; antilog 1.791 (true 1.7908). Years for the herd to triple: log 3 ÷ log 1.06 = 0.4771 ÷ 0.0253 = 18.86 (true 18.85, script). Note that the divisor 0.0253 has only three significant figures; for slow growth use five-decimal logs (the Table 1 method) to keep the answer to three figures.
3. **A mixed division.** 9.2 ÷ 3.1 = 2.97: 0.9638 − 0.4914 = 0.4724 → 2.967 by interpolation; true 2.968.

### 7D. Copying and proof-reading a table (own addition)

**Why this matters.** A community will copy its table book many times. A single wrong digit in a copied entry produces a wrong answer that nobody can see. The following check requires nothing but subtraction and was tested exhaustively by script T7 on the 900-entry table.

**Procedure.** For each row of copied entries, write the first differences (each entry minus the one before it) and then the second differences (differences of the differences). In the correct table the second differences are **only −1, 0 or +1** (script T7: over all 899 positions, maximum |second difference| = 1; first differences fall steadily from 43 to 4). Any second difference of 2 or more, or a sudden jump in the first difference, marks a transcription error at that entry.
*Worked example.* The row 1.0 reads 0000, 0043, 0086, 0128, 0170, 0212, 0253, 0294, 0334, 0374. First differences: 43, 43, 42, 42, 42, 41, 41, 40, 40. Second differences: 0, −1, 0, 0, −1, 0, −1, 0. All within ±1: the row passes. Now copy 0128 as 0182 by mistake: first differences 43, 43, **96, −12**, 42, 41, 41, 40, 40; second differences 0, **53, −108, 54**, −1, 0, −1, 0: three huge values, so the error is found, and the position is the centre of the −108.

**Measured detection** (script T7; each single-digit substitution in every position tested):
- error in the thousands, hundreds or tens digit of an entry: **detected in 100 % of 8,100 cases**;
- error in the units digit: detected in **95 %** of 2,700 cases; the misses are the small errors of one or two units, which are also the errors that matter least (below the table's resolution).
- No false alarm on the correct table.

**Second check, the row sum.** After the difference check, add each row of ten entries and write the sum at the end of the row in the master copy; each later copy is checked against that sum. This detects **100 % of single-digit errors** in a row (4,644 cases; script T7). It misses an equal-and-opposite pair of errors in the same row; the difference check, which is independent of it, catches such a pair unless both are in the units digit and small. Use both: differences find *where* and sums confirm *that* a row is right.

**Procedure for a new copy.** (1) Copy a page. (2) A second person reads the entries aloud against the master; the copyist ticks each one. (3) Run the difference check on the copy. (4) Compare row sums. (5) Spot-check ten entries against the near-miss relations of 7A (for example log 1.6 = 4 log 2 − 1 = 0.2041, matches the entry 2041; script T6). Only a page that passes all of 2 to 5 is marked "checked" in the record book.

### 7E. The counting frame (abacus) and counting board (Vol07 6.3)

**Ten-bead (Russian-style) abacus.** Each rod is one decimal place; beads on the right of a rod count. Enter a number by sliding that many beads to the right on each rod. To add, start at the ones rod: slide the beads of the second number in; if the total reaches 10 or more, slide all ten back, and move one bead on the next rod. Subtract in reverse: borrow by sliding ten back on the rod to the left.
*Worked, 478 + 256* (script T8; Figure F04 Panel 2): ones 8 + 6 = 14 → clear, set 4, carry 1; tens 7 + 5 + 1 = 13 → clear, set 3, carry 1; hundreds 4 + 2 + 1 = 7: **734**. The nines check of Ch1C: 478 → 1, 256 → 4, total 5; 734 → 14 → 5 ✓. Exercise 6.3: 395 + 128 = **523** (carries after 13 and 12; script T8).
**Algorithm test** (script T8): the rod-and-carry rule produced the correct sum for 143 x 91 = 13,013 pairs of numbers from 0 to 999; the rule is exact.
**Soroban or suanpan style** (one bead of value 5 on top, four of value 1 below): each digit 0 to 9 is represented exactly (digit d = 5u + k with u in {0,1}, k in 0 to 4; script T8). A rod needs 5 beads, not 10: a 13-rod frame needs 65 beads instead of 130. The cost is that the user must learn the 5-bead rule.
**Capacity.** The product of two n-digit numbers has up to 2n digits: 12 rods are enough for a product of two six-digit numbers (script T8); a frame with 13 rods leaves one rod for a running sign or a decimal marker.
**Multiplication on the abacus.** Do it as shifted partial products (as on paper): multiply the multiplicand by each digit of the multiplier from the highest, adding the partial product at the correct shift. Division is repeated subtraction with the same shift. Both are slow; use the rule or logs when you have them, and use the abacus for accounts, which are sums.
**Counting board.** Lines marked 1, 10, 100, 1000 (from the player toward the far side); a counter on a line is worth that line, a counter in the space above a line is worth five lines. A line holds at most four counters plus the five-space (script T8), so at most five counters per digit. To add, put the counters of both numbers on the board, replace five counters on a line by one in the space above, and two counters in a space above by one on the next line up. It is as accurate as the abacus and costs nothing.

### 7F. Doubling and halving, binary, and the rule of 72 (Addendum B)

**Doubling and halving ("Russian peasant").** Write the two numbers; halve the left (drop remainders) and double the right; strike out rows where the left number is even; add the right numbers of the remaining rows. *47 x 36* with 36 on the left: rows (36, 47), (18, 94), (9, 188), (4, 376), (2, 752), (1, 1,504); keep the odd rows, 9 and 1: 188 + 1,504 = **1,692** ✓ (script T9). The method is exact (tested for 100 x 60 pairs). A number below 1,024 takes at most 10 rows (ten halvings), because 2^10 = 1,024. It works because the left column writes the left number in binary.
**Binary and fingers.** Ten fingers represent ten binary places and count 0 to **1,023**. 100 = 64 + 32 + 4 = 1100100 in binary (raise the 64, 32 and 4 fingers). Binary is the root of the signalling codes of Vol05 Ch6 and Vol09 Ch3.
**Mental shortcuts verified by script (T9).** Squaring a number ending in 5: a5² = (a x (a+1)) followed by 25, exact for every number 5 to 995 ending in 5 (35² = 1,225; 85² = 7,225); times 5 is halve then times 10 (86 x 5 = 43 x 10 = 430). Scientific notation (4.5 x 10^6)(3.2 x 10^−4) = 1,440.
**The rule of 72** (script T9). A quantity growing r % a year doubles in about 72/r years. Measured against the exact value ln 2 / ln(1 + r/100):

| r % | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 15 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| exact | 69.66 | 35.00 | 23.45 | 17.67 | 14.21 | 11.90 | 9.01 | 7.27 | 6.12 | 4.96 | 3.80 |
| 72/r | 72.00 | 36.00 | 24.00 | 18.00 | 14.40 | 12.00 | 9.00 | 7.20 | 6.00 | 4.80 | 3.60 |
| error | +3.4 % | +2.8 % | +2.3 % | +1.9 % | +1.4 % | +0.9 % | −0.1 % | −1.0 % | −1.9 % | −3.2 % | −5.3 % |

It is best near 8 % and within 2.5 % for whole-number rates from 3 % to 13 %. Below 3 % use 70/r (2 %: 35 exactly); above 15 % use 69.3/r + 0.35 (script T9 columns), which is within 0.02 years over the rates listed. This replaces nothing in the original, whose 3 % → 24 years (true 23.45) and 2 % → 36 years (true 35.0) are correct as stated. The original's doubling example 2^10 ≈ 10^3 (Exercise 6.4) gives about 10 generations for a 1,000-fold increase; exact log2(1000) = 9.97.

## 8. Resource-constrained condition

Conditions: no seasoned hardwood or no scribing tools; one skilled person; few materials. Use:
- A **card rule** (Section 6), 30 to 50 cm long. The longer, the more accurate (Table 4). If the card can warp, make the two strips from the same sheet, face to face, and store flat.
- A **table book of one page**: log of 2, 3, 5, 7, 11, 13 to five decimals and the rules of 7A to rebuild any other entry. Squares 1 to 100 (Ch1C). Everything else is rebuilt on demand.
- The abacus replaced by the counting board on a flat board.
- Doubling and halving for multiplication; nines and elevens for every sum.
Residual risk: the card rule drifts with humidity (Section 15); re-check Table 2 against the master rod each season. Consequence of inaction: arithmetic done by long hand with no checks, errors compound. Stop condition: if two independent ways of doing the same calculation disagree by more than the instrument's stated accuracy, stop and find the error before using the result.

## 9. Emergency condition

Conditions: very little time, no tools, no table book, no records yet, one or two people who can calculate. Use only what can be reproduced from memory:
- **Logs of 2, 3, 5, 7** (0.301, 0.477, 0.699, 0.845 to three decimals) and the rule log(ab) = log a + log b. These alone give any product of such primes; the rest by interpolation. Accuracy about 0.5 % with three decimals.
- **Doubling and halving**; the **counting board** drawn in sand; **nines checks** only (the elevens check is added if a second person can do it).
- **The rule of 72** and the rule of three for proportion.
Residual risk: three-decimal logs limit the answer to about 0.5 %; do not use this condition for anything with a smaller tolerance (a precision length, a gear tooth count). Consequence of inaction: the first calculation of a design, dose or ration that is wrong because it was done in the head. Stop condition: a calculation with a consequence for health (a dose, a ration for a child) is never done by this condition alone; do it twice by different routes and have a second person verify.

## 10. Last resort

Conditions: no writing material, no frame, no light; calculation must be done by memory and hands.
- **Finger binary** for counts to 1,023 (Section 7F); **pebble piles** by tens on the ground; **knots on a cord** for tallies.
- Mental squaring of numbers ending in 5; times 5; times 11 (Ch1C).
- Never use for anything where an error cannot be recovered; keep the result as a rough estimate and re-do it when writing material is again available.
Residual risk: no check is possible beyond a second person doing the sum separately. Stop condition: as soon as any writing material or board is available, redo the calculation with a check.

**Table 6. Counters needed on a counting board (script T8).** At most 5 counters per line digit (one in the five-space and four on the line); a number up to 9,999 needs at most 4 x 5 = 20 counters. Carry 12 per line as a safety margin.

## 11. Measurements and records

Record, in the record book, for each tool:
- **Slide rule:** the date, length of the scale measured against the master rod (25.00 ± 0.02 cm), the temperature and humidity (qualitatively: dry, damp), the check readings of Section 7B step 6 with the error found, and the name of the maker.
- **Table book:** each copy's number, date, who copied it, who read it aloud, the result of the difference check (pass or the entries corrected), the row sums, and the place the second copy is stored (Vol07 Ch6: two copies, two buildings).
- **Abacus or board:** the number of rods, the bead count per rod (any missing bead is a fault), the date of the last check by 495 + 506 = 1,001.
- **Calculation log:** for any result used in a build: the inputs with units, the tool used, the estimate, the nines and elevens result, and the initials of the checker.

## 12. Formulas, worked examples and exercises

**Formulas.**
- log(ab) = log a + log b; log(a/b) = log a − log b; log(a^k) = k log a; log(a^(1/k)) = (log a)/k.
- Series: log(1 + e) = 0.43429 (e − e²/2 + e³/3). Use two terms when |e| < 0.03.
- Slide rule distance: d(n) = L log10 n. Relative reading error per reading = ln 10 x (reading error)/L.
- Doubling time: T = ln 2 / ln(1 + r/100); rule: T ≈ 72/r.
- Second difference of a table: Δ²f(i) = f(i+1) − 2f(i) + f(i−1); in the printed table |Δ²| ≤ 1.

**Worked examples.** In the text above: log 2, 3, 5, 7 (7A); log 11 and log 13 (7A); log 143 (7A); the cylinder (7C); compound growth (7C); the copyist's row (7D); 478 + 256 (7E); 47 x 36 (7F).

**Exercises (Part 6) with answers** (script checks marked):
1. Use logs to compute 12 x 14. *Answer:* 1.07918 + 1.14613 = 2.22531 → 168 (script T6).
2. Where on a 25 cm scale does 5 sit; where does 50? *Answer:* 17.47 cm both (script T5).
3. On the abacus: 395 + 128. *Answer:* 523 with carries at 13 and 12 (script T8).
4. A population doubles each generation; how many generations to a 1,000-fold increase? *Answer:* about 10 (2^10 = 1,024; exact 9.97).
New exercises:
5. Find log 17 from 17² = 289 and 288 = 2^5 x 3². *Answer:* e = 289/288 − 1 = 0.003472; log 289 = log 288 + 0.4343 (0.003472 − 0.000006) = 2.45939 + 0.00150 = 2.46089; ÷ 2 = 1.23045 (true 1.23045; same as Table 1).
6. Copy the row 1.1 (0414, 0453, 0492, 0531, 0569, 0607, 0645, 0682, 0719, 0755) and run the difference check. *Answer:* first differences 39, 39, 39, 38, 38, 38, 37, 37, 36; second differences 0, 0, −1, 0, 0, −1, 0, −1; all within ±1.
7. On a slide rule, find 7.2 ÷ 4.5 and 2.4 x 3.5 x 1.8. *Answers:* 1.6 and 15.12 (script T11).
8. A herd grows 6 % a year; how many years to treble? *Answer:* 18.85 (script T11).
9. A ten-fold increase at 7 % a year takes how long? *Answer:* log 10 ÷ log 1.07 = 1 ÷ 0.0294 = 34.0 years (compute with five-decimal logs; check against the rule of 72: doubling 10.3 years; ten-fold is 3.32 doublings).

## 13. Inspection and tests

- **Slide rule test:** C's 1 over D's 2, C's 3 under D's 6; C's 5 over D's 10; C's 4 under D's 8; C's right 10 over D's 4, C's 5 under D's 2. Each must agree to within the width of the line (Table 4). Any larger disagreement: the division is misplaced or the strips differ.
- **Rule vs table:** read ten products on the rule and compare with the table or long arithmetic: the 95th percentile of error should be about 0.45 % for a ±0.25 mm rule; if a quarter of readings are worse than 1 %, remake the scale.
- **Table copy test:** difference and row-sum checks (Section 7D).
- **Abacus test:** the bead-count and tilt tests (Section 5E), plus 495 + 506 = 1,001 and 999 + 1 = 1,000 (a carry through three rods).
- **Slide test:** the slide moves under the thumb at any position without jumping or locking, with no sideways play.

## 14. Failure modes

1. **Transcription error in a copied table** — a wrong digit passes unnoticed and is used. Detected by differences (100 % for digits above the units, 95 % for units) and by row sums (100 % for single-digit errors); not detected: an equal and opposite pair in one row that also keeps the second differences small. Fix: proof-read aloud against the master.
2. **Wrong decimal point** — the digits are right but the answer is ten or a hundred times too large. Estimate first.
3. **Wrong characteristic for a number below 1** — the log of 0.384 is 0.5843 − 1, not 0.5843. Always write the integer part.
4. **Rule graduated by dividing a short scale** — copying errors add; use the table of distances (Table 2, 3), never "divide the length into ten".
5. **Strips of different materials or different grain** — they swell differently with humidity and the scales stop matching; make both from one piece.
6. **Interpolating the log of a number with a tiny mantissa** (such as log 1.06 = 0.0253) — only three significant figures survive; use 5-decimal logs.
7. **Skipped carry on the abacus** — the nines check catches it 8 times in 9; the elevens check adds a second chance.
8. **A bead that slips** under tilt — the number changes without the user touching it; the tilt test (Section 5E) is the fix.
9. **Rule of 72 outside its range** — at 1 % it is 3.4 % high; at 20 % it is 5.3 % low.
10. **Reading a mark more finely than it supports** — the answer has more digits than the rule's accuracy.

## 15. Troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| 2 x 3 on the rule reads 6.05 | Left index not exactly on D's 2, or scale lines wider than 0.3 mm | Re-set using the thin scribe line; re-cut with a finer point |
| Right-hand check (5 over 10) fails | Scale length differs on C and D (one strip warped) | Compare both with the master rod; remake the worse strip |
| Table answer is 10x off | Characteristic omitted | Re-estimate; recompute |
| Difference check flags a row | Transcription error | Compare the flagged entry with the master; correct and re-run |
| Abacus total fails the nines check | A carry or an entry slip | Redo from the start on the other abacus or the counting board |
| Rule of 72 result doubtful | Rate outside 3-13 % | Use ln-based doubling time |
| Slide sticks in damp weather | Swelling of wood or card | Wax the groove; store the rule dry with a pinch of dry ash |

## 16. Maintenance

- Store the slide rule in a dry box, slide drawn out half way, never in the sun. Re-check it against Section 13 once a season and after any flood or wet period.
- Wax the groove every month of use. Re-ink divisions that fade; never re-scribe over an old line (it doubles the width).
- Keep two copies of the table book in separate buildings (Vol07 Ch6). Every five years recopy one with the difference and sum checks; it is the master that has survived.
- Replace any abacus bead or rod that is split; keep the spare beads in a labelled bag. Re-tension rods if beads move on their own.
- Retire a table with more than one uncorrected error; do not patch it. Recopy.

## 17. Resource use, environmental limits and risks

**Resource use.** A card slide rule: about 200 g of card and starch, a few hours of careful work. A hardwood rule: one afternoon per strip pair for an experienced worker. A table book: 1,773 entries for the five tables of Section 6.4 (script T10: squares 100, logs 900, sines/cosines/tangents of Ch1B 273, multiplication to 20 x 20 400, reciprocals 100), each copied twice; about a hundred hours with checks for a first full copy, much less per later copy (this time is an estimate and has not been measured). An abacus: 130 beads, 13 rods.

**Environmental limits.** Wood and card change length with humidity; because both strips are of one material the scales change together, and the ratio of the two scales, which is what the rule uses, is more stable than either length (principle only; no humidity test has been run, and the size of the movement is unverified). Keep the rule away from heat and wet. Do not use ink that bleeds in damp conditions. In a cold dry room card becomes brittle; wood does not.

**Risks.** The risks are of *decision*, not of the tool. (1) Using a result to more figures than its instrument supports. (2) Using a calculating tool for a life-critical figure (a dose, a structural load) without a second independent route and a safety factor: the original says this and this chapter repeats it. (3) Trusting a copied table that has not passed the checks. (4) Physical: sharp scribing tools and fire-hardened points; keep covered; wood dust from planing; none of these is specific to calculation. There is no hazardous procedure in this chapter.

## 18. Cross-references

- Arithmetic checks, squares, algebra, geometry: A07 Ch1C (this chapter uses nines, elevens, estimation, averaging roots).
- Trigonometry tables rebuilt by recurrence, whose 91-entry table can be difference-checked as in 7D: A07 Ch1B.
- Length, mass and time standards used to calibrate the rule: A07 Ch1A.
- Vol07 Ch1 Part 7 (land and level surveying, uses these tools; not yet developed in A07) and Parts 8 to 9 (common mistakes, teaching).
- Vol07 Ch6 (libraries, copying, record keeping): two copies, two buildings.
- Vol04 (clay, fired beads); Vol05 Ch6 and Vol09 Ch3 (binary and signalling codes, A07 7F); Vol08 Ch5 (population, doubling time).

## 19. Illustrations

**Figure A07-F04** (development/illustrations/A07/A07-F04-slide-rule-and-abacus.svg): Panel 1, scales C and D set for 2 x 3 = 6, tick marks drawn from log10 by review/calc/A07_calc_tools_make_figure.py, distances labelled; Panel 2, a ten-bead abacus showing 478 + 256 = 734 with the carries and the nines check. Monochrome, not to scale; rendered once in Chromium and viewed; no print proof. Panels not drawn: the counting board layout and the second-difference check (the worked row in 7D is the text substitute).

## 20. Sources and verification status

**Status: Draft; Calculation-checked by author only.** Script review/calc/A07_calc_tools_calc.py (81 assertions, 0 fail) reproduces: every anchor logarithm and worked example of original Part 6.1 and Addendum A.2 and A.3; all 900 entries of the printed table (T1: none wrong); the series error limits; near-miss relations for the 21 primes 11 to 97; the Briggs roots; the slide-rule distances and the simulated reading error; table interpolation error; the copyist's difference and row-sum checks; abacus and counting-board algorithms (143 x 91 sums); doubling-and-halving; rule of 72. The log table was re-read from the original manuscript text extracted from the archive; the script takes the path of the extracted Vol07.md as an argument.
**Sources:** no external source was needed or consulted; all "true" values are computed by Python's math library and Fraction/decimal arithmetic. No historical claim is made.
**Not done:** no slide rule, abacus or counting board has been built; the 0.25 mm reading error is an assumed figure (a plausible value for a careful hand-scribed line, not a measurement) and the simulation uses uniform random errors; no independent re-run of the script by another person; wood and card dimensional behaviour not tested; the difference check is tested on the printed log table only (not on other tables); the time estimate for copying the table book is a guess; Figure F04 rendered once, no print proof; not specialist-reviewed.
**Proposed corrections (additive, unapproved; none changes the original):** C-A07-13 to C-A07-16 in registers/CORRECTION-REGISTER.md.
