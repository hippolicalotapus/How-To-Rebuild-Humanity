# A07 Chapter 1C — Arithmetic, algebra and geometry for the workshop: methods, error checks, and how wrong a result can be

Status: DRAFT, calculation-checked by the author. Develops Vol07 Ch1 Parts 1, 2 and 3 (sections 1.1 to 1.6, 2.1 to 2.5, 3.1 to 3.5 and Exercises 1 to 3). The original text is preserved unchanged in the archive; nothing here replaces it. Every number marked "script" comes from review/calc/A07_arith_geom_calc.py (run 2026-12-03, 91 assertions pass, output saved in review/calc/A07_arith_geom_calc_output.txt). Pure mathematics: no external source was needed or consulted, except that two historical remarks (Archimedes, Babylonian averaging) are from memory and are marked. No field test of the rope methods has been done. No specialist review. NOT publication-approved.

## 1. Purpose
To give a community with no calculators the arithmetic, algebra and geometry it needs for building, trade and surveying, and to add what the original leaves out: (a) how reliable each hand check really is, (b) a way to multiply with one addition table, (c) how large a result's error will be given the errors in the measurements, (d) how big a rope square must be to be square, and (e) one method for each kind of unknown (rule of three, false position, quadratic, simultaneous equations) with its failure case stated.

## 2. Principles
1. **Place value with a zero** lets a few symbols write any number and makes columns line up (1.1). Everything else depends on it.
2. **Every answer gets two independent checks**: an estimate (right size) and an arithmetic check (right digits). A single check catches only some errors (Section 7A, Table 1).
3. **Units travel with numbers.** Write them on every line; a proportion is the right way up only when the units cancel.
4. **Errors add.** In a product or quotient, the percentage errors of the inputs add (worst case). A 0.33% error in a length and a 0.20% error in a width give a 0.53% error in the area (script T5: 30.0 m x 50.0 m, each +-0.1 m, area 1500 +-8 m2).
5. **Iteration beats formulas by hand.** Averaging for roots, false position for equations and the Euclid remainder chain for common factors each need only the four operations and each corrects itself.
6. **Big triangles square better than small ones.** A rope square's angle error falls in direct proportion to its size (Table 7).
7. **A formula is not valid outside its conditions.** Single false position needs a problem with no constant term; the quadratic formula loses digits when one root is tiny; casting out nines cannot see swapped digits. Each such limit is stated where the method appears.

## 3. Prerequisites
Ability to count and to recognise the ten digits. For Part 3 material, A07 Ch1A (a length standard and a plumb line) so that "metre" and "pace" have a fixed meaning. No other chapter is required. Cross-references to the trigonometry of A07 Ch1B are for Section 7F only.

## 4. Materials
- A writing surface that can be wiped and reused: slate, wax tablet, smoothed sand tray, or planed board with chalk or charcoal. Paper is kept for tables that must last (squares, quarter-squares, trig table of Ch1B) in a bound record book (Vol07 Ch6).
- A cord 12 to 40 m long, not stretchy (flax, hemp, bark cord, wire), with knots, sewn marks or ink marks at equal spaces.
- Pegs (hardwood stakes, 300 mm), a mallet or stone, a plumb line, a straight board 2 m long, two sticks for dividers.
- A measuring rod calibrated to the master rod of A07 Ch1A, and a cord marked in metres from the same.

## 5. Tools and how to make them (no manufactured part required)
**A. Knotted rope square.** Cut a cord and make a loop of exactly 12 equal spaces: mark a sound cord at 0, then at each space (a knot every space, or a coloured thread; the spaces are measured against the rod to 1 mm per metre). Splice or knot the ends so the loop is 12 spaces long. Hold it by the three corner marks, at spaces 0, 3 and 7 (3 + 4 = 7), and pull taut: the sides are 3, 4 and 5. For lines longer than 12 m use a bigger loop with the same ratio (Table 7). Two other loops are worth keeping: 5-12-13 (30 spaces, marks at 0, 5, 17) and 8-15-17 (40 spaces).
**B. Compass for large circles and arcs.** Two sticks pinned at one end, or a cord from a peg with a marker on the other end. To avoid cord stretch, wet and dry a new cord twice under tension before use; a wet cord changes length noticeably, so mark and use it dry.
**C. Straight edge and plumb.** Plane a board; test by drawing a line along it, flip the board end for end, draw again: the two lines coincide only if the edge is straight. A plumb line is any weight on a cord.
**D. Table sheets.** Rule a sheet in columns (Table 4 below, squares to 200 and quarter-squares to 400 are the minimum that a community should keep). Build them yourself with the addition recurrences of Section 7B and verify each hundredth line against a direct multiplication.
**E. Counting board.** A flat board with parallel grooves for tens, hundreds, thousands (Vol07 Ch1 Part 6.3 develops the abacus); pebbles are the counters. It is a fast place-value adder for a trader and costs nothing.

## 6. Substitutions
- No slate or paper: smooth sand or flour dust, a charcoal on a flat stone, or a pebble board. Copy anything that must last to the record book the same day.
- No cord with equal spaces: use a straight stick or rod of known length and lay it end to end; mark each laying with a peg. The error is then the sum of the end-to-end gaps, so keep a notch tally.
- No knotted rope: three straight rods of 3, 4 and 5 units (the corners are joined by a nail or lashing); see Condition 2 in Section 8. A carpenter's square can be checked against a 3-4-5 triangle and a diagonal test, so a good square, once made, can be kept as a master.
- No table of squares: use 1.6 (adding odd numbers), or the quarter-square table built by addition (7B).
- No book of tables of any kind: the formulae in this chapter are short enough to be learned by heart and re-derived (Section 12, failure mode 5).

## 7. Procedure (standard conditions)

### A. Arithmetic with checks (Vol07 1.1 to 1.5)
**Method.** Write numbers in columns by place value; add, subtract, multiply and divide as in the original (47 x 36 = 282 + 1,410 = 1,692, and 1,692 / 36 = 47 reproduce, script T1).

**Check 1: estimate.** Round to one digit: 47 x 36 is about 50 x 40 = 2,000, and 1,692 is plausible. An estimate catches wrong decimal places and gross slips but not small ones.

**Check 2: casting out nines (original 1.3).** Reduce each number to the remainder after dividing by 9 (add digits). The remainders must obey the same operation. What the check can and cannot see, measured exhaustively by script (T2):
- It misses an error that is a multiple of 9: one random error in nine passes (11.1%, measured 0.1111).
- It misses **every** swap of two adjacent unequal digits (348,300 swaps of 4- to 5-digit numbers tested; all 348,300 pass). The original says this and its example 1,962 for 1,692 is correct.
- It does not see a digit written 0 for 9.

**Check 3 (new): casting out elevens.** Add the digits of a number alternately starting from the right, plus, minus, plus, minus; the result mod 11 equals the number mod 11 (script: 20,000 numbers). Example: 47 gives 7 - 4 = 3; 36 gives 6 - 3 = 3; product of remainders 9; 1,692 gives 2 - 9 + 6 - 1 = -2, which is 9 mod 11; so 1,692 passes. The wrong answer 1,962 gives 2 - 6 + 9 - 1 = 4 and fails. Elevens catches **every** adjacent swap of unequal digits (0 of 348,300 pass), because a swap changes the number by a multiple of 9 x 10^k, which is never a multiple of 11. It misses one random error in eleven (measured 0.0916).
**Use both.** Together the two checks pass a random error in about 1 in 99 (measured 0.0099 in 200,000 trials; theory 1/99 = 0.0101). Use nines for quick work, add elevens for money, grain tallies and anything entered in the record book.

**Fractions (1.4).** Add only with a common denominator. To simplify, find the greatest common divisor by the Euclid remainder chain, which needs only division with remainder: gcd(48, 18): 48 = 2 x 18 + 12; 18 = 1 x 12 + 6; 12 = 2 x 6 + 0, so gcd 6 and 18/48 = 3/8. A bigger case: gcd(1071, 462): 1071 = 2 x 462 + 147; 462 = 3 x 147 + 21; 147 = 7 x 21 + 0, so 21 (script T4).
**Decimals to memorise.** 1/2 = 0.5; 1/3 = 0.3333; 1/4 = 0.25; 1/5 = 0.2; 1/6 = 0.1667; 1/7 = 0.142857 (repeats; 2/7 = 0.285714); 1/8 = 0.125; 1/9 = 0.1111; 1/11 = 0.0909; 1/12 = 0.0833.
**Percent trap.** 15% of 80 is 12, not 8: to convert 15% to a decimal write 0.15, not 0.1. A one-digit slip here is 33% of the answer (script T5).
**Rule of three.** If 5 loaves need 3 kg of flour, 8 loaves need 3 / 5 x 8 = 4.8 kg. Write: "5 loaves : 3 kg = 8 loaves : x". Units of the same kind sit on the same side of the colon.

### B. The table of squares and multiplication by quarter-squares (Vol07 1.6)
**Building the table.** Each square is the previous square plus the next odd number: 1, 4 (+3), 9 (+5), 16 (+7). Script confirms this reproduces n squared for n = 1 to 20 and all 60 entries of the original's table of squares, roots and reciprocals (script T1).

**Quarter-square multiplication, with a table that needs no division.** The original gives a x b = [(a + b)^2 - (a - b)^2] / 4. Define the **quarter-square** q(n) = floor(n^2 / 4), the integer part of n squared over 4. Then
**a x b = q(a + b) - q(a - b)** exactly, for all whole numbers, because (a + b) and (a - b) have the same parity so the fractions cancel (script: true for all 0 <= a, b <= 200).
The table builds by addition: q(n+1) = q(n) + floor((n+1) / 2). Add 0, 1, 1, 2, 2, 3, 3, 4, 4, ... : q = 0, 0, 1, 2, 4, 6, 9, 12, 16, 20, 25, 30, 36, 42, 49, 56, 64, 72, 81, 90, 100 ... (n = 0 to 20). q(100) = 2,500; q(200) = 10,000; q(400) = 40,000.
*Example.* 47 x 36: a + b = 83, a - b = 11; q(83) = 1,722, q(11) = 30; 1,722 - 30 = **1,692** (script T3). *Example.* 135 x 87: q(222) - q(48) = 12,321 - 576 = **11,745**.
The table to n = 400 multiplies any two numbers up to 200. Building it takes 400 additions; thereafter every product is two look-ups, one subtraction. Check a handful of entries against direct squaring (q(n) = n^2 / 4 rounded down).

### C. Algebra (Vol07 Part 2)
**Linear equation.** Do the same to both sides; substitute back. Beam: 2x + 3 = 11, so x = 4 ft; check 2 x 4 + 3 = 11.
**Two unknowns.** The original solves 2w + 3b = 13, 4w + b = 11 by substitution (w = 2, b = 3). A second method that needs no rearranging is the determinant: for a1 x + b1 y = c1, a2 x + b2 y = c2, let det = a1 b2 - a2 b1; then x = (c1 b2 - c2 b1) / det, y = (a1 c2 - a2 c1) / det. For the wheat example det = 2 x 1 - 4 x 3 = -10, x = (13 - 33) / -10 = 2, y = (22 - 52) / -10 = 3. **If det = 0 there is no single answer**: 2w + 3b = 13 and 4w + 6b = 26 are the same line (script T9). Be careful with two equations that are *nearly* the same: x + y = 10 and x + 1.01y = 10.05 give x = 5, y = 5; a 1% error in the second constant moves the answer to x = -5.05, y = 15.05 (script). Nearly parallel conditions amplify measuring error many times; check the answer for sense.
**Quadratic.** x = [-b +- sqrt(b^2 - 4ac)] / 2a. Garden example: x^2 + 4x - 60 = 0, discriminant 256, x = 6 (reject -10). Complete-the-square view: x^2 + 4x = 60, so (x + 2)^2 = 64, x = -2 + 8 = 6. With a negative discriminant no real shape exists (x^2 + 2x + 5: D = -16).
**A hand-arithmetic trap (new).** When b^2 is much larger than 4ac, one root is the difference of two nearly equal numbers and loses its digits. Script T9: for x^2 - 1000x + 1 = 0 with only five significant digits, the formula gives the small root as **0** (true 0.001001). Use the other root first (x1 = 1000 to five digits), then x2 = c / (a x1) = 1 / 1000 = 0.001. Use this whenever one root is much smaller than the other.
**False position.** *Single:* for "a quantity plus a quarter of itself is 20": guess 4, get 5 (4 times too small), so the answer is 4 x 4 = 16. It is valid **only when the result is proportional to the unknown** (no constant added). On x + 3 = 11 a guess of 4 gives 7 and scaling gives 6.29, but the true answer is 8 (script T9). *Double false position (new):* for any equation f(x) = 0 where f changes smoothly, take two guesses x0, x1 with f(x0) and f(x1) of opposite signs and set x = x0 - f(x0) x (x1 - x0) / (f(x1) - f(x0)); replace the guess on the same side as the new f. Example x^3 + 2x = 100: x0 = 4 (f = -28), x1 = 5 (f = 35); successive estimates 4.44444, 4.49257, 4.49746, 4.49795, 4.49800, 4.49801; true root 4.498007 (script). Six rounds give five digits.
**Powers and roots.** Formula writing: formula first, numbers second, units carried.

### D. Geometry (Vol07 Part 3)
**Constructions (3.1).** Perpendicular bisector, 60 degrees from an equilateral triangle, 30 and 45 degrees by bisection, an ellipse with two pegs and a loop of cord of length 2a + 2c (a = half the long axis, c = distance of each peg from the centre). (Figure A07-F03.)
**Areas and volumes.** Use the table in Vol07 3.2. Worked checks (script T8): cylinder r = 0.3 m, h = 0.9 m holds 0.2545 m^3 = 254.5 L (original Exercise 3.2 gives 254 L with pi = 3.14, correct); cone r = 0.5 m, h = 1.2 m has volume 0.3142 m^3; sphere r = 0.25 m has volume 0.0654 m^3 = 65.4 L; a conical grain heap of base radius 2.0 m and height 1.2 m holds 5.03 m^3.
**Triangle area from three sides: Heron's rule (new).** With s = (a + b + c) / 2, **area = sqrt[s(s - a)(s - b)(s - c)]**. A triangle of sides 13, 14, 15: s = 21, area = sqrt(21 x 8 x 7 x 6) = sqrt(7056) = **84**. A field with measured sides 130, 140 and 150 m has area **8,400 m^2 = 0.84 ha** (script). This needs only a tape, no angles; it is the standard rescue when a corner cannot be squared. Height on the side b follows from area = b h / 2: h = 2 x 8,400 / 140 = 120 m.
**Irregular field by offsets (new).** Run a straight base line, measure the perpendicular offsets from the line to the boundary at equal intervals (strip width w), and sum (h_i + h_{i+1}) / 2 x w. Offsets 0, 6, 9, 11, 8, 7, 4, 0 m at w = 10 m give 450 m^2 (script T8). For an even number of strips Simpson's rule, area = w/3 x [h_0 + 4(h_1 + h_3 + ...) + 2(h_2 + h_4 + ...) + h_n], is more accurate on curves. On a test shape (half-disc of radius 30 m, 12 strips; true 1,413.7 m^2) the trapezoid sum is 1,377.9 m^2 (-2.5%) and Simpson 1,399.6 m^2 (-1.0%); both read low because the offsets near the ends change very quickly (steep boundary). Use more strips where the edge is steep. Measure the offsets square to the base line (Section 7E).
**The constant pi.** pi = 3.14159265... Approximations: 3.14, 22/7 (3.14286, error +0.040%), 355/113 (3.1415929, error +0.0000085%). These are the first convergents of pi's continued fraction [3; 7, 15, 1, 292, ...]: 3, 22/7, 333/106, 355/113 (script T4). To discover pi with a cord: wrap a cord round a barrel of diameter 0.600 m and measure it. If each reading is wrong by up to +-3 mm, the quotient lies between 3.121 and 3.162 (spread 1.3%); +-1 mm gives 3.135 to 3.148; +-5 mm gives 3.107 to 3.176 (script). The original says "expect 3.1 to 3.2"; this is right, and a bigger circle gives a better value (error is the same in mm but the measured lengths are larger).
**Archimedes' method (new; the idea is from memory, the numbers are computed).** Inscribe and circumscribe regular polygons about a circle of radius 1. Doubling the number of sides each time, the half-perimeters trap pi: 6 sides, 3.00000 < pi < 3.46410; 12, 3.10583 < pi < 3.21539; 24, 3.13263 < pi < 3.15966; 48, 3.13935 < pi < 3.14609; 96, **3.14103 < pi < 3.14271** (script). The side length doubles by s' = sqrt(2 - sqrt(4 - s^2)) for a unit circle, using only the square root of Section 7C. Archimedes' own rational bounds, 3 10/71 < pi < 3 1/7 (3.14085 < pi < 3.14286), are consistent with this table (script).

### E. The rope square and the diagonal test (Vol07 3.3)
**Procedure.** (1) Drive peg A on the baseline at the place where the right angle is wanted, and put rope mark 3 on it. (2) Lay the 4-space leg along the baseline: put rope mark 7 on peg B, 4 spaces from A. (3) Take the rope's join (mark 0 = mark 12) and pull it taut away from the baseline; the three sides A-B (4), A-C (3) and B-C (5) are all tight when the join lies at C. The 3-space side AC meets AB at 90 degrees. Drive peg C. (4) Repeat at the other end of the baseline for the second side and join the free corners. (Figure A07-F03, Panel 1.)
**How accurate is a rope square?** If every one of the three sides is wrong by up to +-5 mm, the worst angle error (all combinations of the errors, from the law of cosines) is, from script T7:

| Scale k (m) | Sides (m) | Worst angle error | Sideways error at the end of a line of length 4k |
|---|---|---|---|
| 0.5 | 1.5-2-2.5 | 0.576 degrees | 20 mm |
| 1 | 3-4-5 | 0.287 degrees | 20 mm |
| 2 | 6-8-10 | 0.143 degrees | 20 mm |
| 5 | 15-20-25 | 0.057 degrees | 20 mm |
| 10 | 30-40-50 | 0.029 degrees | 20 mm |

The sideways error at the end of the line is the same for each (20 mm) because the line gets longer in step with the smaller angle. But the **angle** error, which is what is carried forward when the line is extended 50 m or 100 m, is 20 times smaller for the 10 m rope than the 0.5 m rope. So square from the biggest triangle that fits the site, then extend the line. The original's "exactly 90 degrees" is exact for the triangle's geometry but not for a hand-pegged rope; the table gives the real figure.
**Other ropes.** Whole-number right triangles (primitive triples), with rope length in spaces: 3-4-5 (12), 5-12-13 (30), 8-15-17 (40), 7-24-25 (56), 20-21-29 (70), 12-35-37 (84), 9-40-41 (90) (script T7; each satisfies a^2 + b^2 = c^2). Generate more with (m^2 - n^2, 2mn, m^2 + n^2) for m > n, whole, unlike parity, no common factor.
**Why a^2 + b^2 = c^2 (area proof, from the algebra).** A big square of side (a + b) contains four copies of the right triangle (area ab/2 each) and a tilted inner square of side c. So (a + b)^2 = c^2 + 4(ab/2), i.e. a^2 + 2ab + b^2 = c^2 + 2ab, and a^2 + b^2 = c^2. Script confirms the identity for 3-4-5, 5-12-13, 8-15-17.
**Diagonal test of a rectangle (original 3.3, step 4).** If a corner is wrong by e radians, the two diagonals differ by approximately **d1 - d2 = 2 a b e / d**, with d the diagonal length. The approximation is within 1% of the exact figure for e up to 1 degree (script). Values:

| Rectangle (m) | Corner error | Diagonals differ |
|---|---|---|
| 3 x 4 | 0.5 degrees | 41.9 mm |
| 6 x 8 | 0.25 degrees | 41.9 mm |
| 6 x 8 | 0.5 degrees | 83.8 mm |
| 12 x 16 | 0.25 degrees | 83.8 mm |
| 12 x 16 | 1 mm per metre (0.001 rad) | 19.2 mm |
| 10 x 20 | 0.5 degrees | 156.1 mm |

A diagonal difference of 19 mm on a 12 x 16 m floor therefore means the corners are off by about 1 part in 1,000, which is usually a good foundation. Reading the other way, a measured difference gives the corner error e = d (d1 - d2) / (2ab). Exercise X10 below.
Measure both diagonals with the same tape, pulled to the same tension, at the same height (laid on pegs of equal height so the tape is not draped over uneven ground). A sag or a slope in the tape produces a false difference; correct by levelling the tape or reading the horizontal distance with a plumb line.

### F. Similar triangles and shadows (Vol07 3.4)
Tower height = (tower's shadow) x (stake height) / (stake's shadow): 36 x 2.0 / 1.5 = 48 m. Sensitivity (script T10): an error of 1 cm in the 1.5 m shadow changes the answer by 0.32 m (0.66%); 10 cm in the tower's shadow, 0.13 m; 1 cm in the 2.0 m stake height, 0.24 m. The sun moves, so the two shadows must be read together; assuming the sun's altitude drifts at most 0.25 degrees per minute (an upper estimate, the real figure varies with latitude and time of day), a delay of 5 minutes between reading the stake and the tower introduces up to 4.3% at 45 degrees altitude and 6.4% at 20 degrees (script). Read stake and tower shadows within one minute of each other, or use the 45-degree method of Ch1B (when shadow equals height). A level baseline and a stake are all that is needed; the trigonometry in A07 Ch1B gives a second way to the same answer and a cross-check.

### G. Square roots by hand (Vol07 3.5)
**Babylonian averaging** (the name and approximate history are from memory): g' = (g + N/g) / 2. Convergence by script: sqrt(2) from 1.5: 1.41667, 1.41422, 1.41421; the error 2.45e-3 after one step, 2.12e-6 after two, 1.59e-12 after three: the number of correct digits roughly doubles at each step. The original's rounded intermediates (13.423, 13.410) give 13.4165 for sqrt(180); the unrounded value is 13.41641, so keep one more decimal place than you need or accept a last-digit difference.
**Where to start.** Take the starting guess from the table of squares (nearest whole root). For every N from 1 to 10,000 this gets five correct significant digits in at most 3 steps; only 12 values (N = 2, 3, 5, 6, 7, 11, 12, 13, 19, 20, 21, 30) need 3, and every N from 31 to 10,000 needs 2 or fewer (4,122 need 1; 5,766 need 2; 100 are exact squares and need none). A bad start is expensive: sqrt(10,000) from a guess of 1 needs 10 steps (script T6).
**Scaling.** Move the decimal point in pairs: sqrt(0.0018) = sqrt(18) / 100 = 0.042426.
**Cube roots (new).** Averaging g' = (2g + N / g^2) / 3. Cube root of 100 from 4: 4.6416 (true 4.641589) after three steps.

## 8. Four operating conditions
- **Standard:** slate or paper for working, a bound record book for tables; a cord loop for 3-4-5 and 5-12-13; the table of squares, quarter-squares to 400 and the 1-degree trig table of Ch1B kept in the book; nines and elevens checks on every figure that is recorded; a diagonal test on every layout; a second person recomputes any figure over a stated value (say, over 100 units of grain or any sum of money in a tally).
- **Resource-constrained:** no paper: sand tray and a counting board; learn the multiplication table to 10 x 10 and the quarter-square table to 100 (q(100) = 2,500, 100 additions) by heart; the rope loop is the only surveying tool; accept results to 1% and write down that they are 1%; use nines only, but estimate every time.
- **Emergency:** one literate person for a group of fewer than 30. Teach in this order, in the first week: counting and place value with zero; addition and subtraction; the 10 x 10 table; the rule of three; the 3-4-5 rope square; 1.6's odd-number square table. Defer fractions beyond halves, quarters and thirds, algebra and Heron's rule. Every figure that affects food or shelter is done twice by two people.
- **Last resort:** the minimum to save is: (1) place-value notation with a zero; (2) the rule of three; (3) the 3-4-5 rope with 12 equal spaces; (4) the diagonal test; (5) averaging for a square root; (6) the idea that every result needs an estimate. These six fit on one slate and can be taught orally in a few days. If you can save only one written sheet, save Table 8 (the minimum kit).

## 9. Drawings
Figure A07-F03 (development/illustrations/A07/A07-F03-rope-square-diagonals-offsets.svg): Panel 1 the 3-4-5 rope with numbered pegs and the accuracy-by-size note; Panel 2 the rectangle with both diagonals and the sensitivity formula; Panel 3 offsets from a base line and the area sums. Not to scale; dimensions are the worked values. Rendered once by the author to check for overlapping text (one overlap in Panel 2 found and fixed); print legibility, grayscale proof and trim-size check have not been done.
Panels not yet drawn (listed in Section 19): construction of the perpendicular bisector; the area-proof square; the two-peg ellipse.

## 10. Measurements, formulas and worked examples

**Formula list.** Rule of three x = (b / a) c; percent = rate x amount / 100; a x b = q(a + b) - q(a - b); q(n) = floor(n^2 / 4); q(n+1) = q(n) + floor((n+1) / 2); gcd by remainders; quadratic x = (-b +- sqrt(D)) / 2a, D = b^2 - 4ac; second root x2 = c / (a x1); determinant x = (c1 b2 - c2 b1) / (a1 b2 - a2 b1); regula falsi x = x0 - f0 (x1 - x0) / (f1 - f0); Heron A = sqrt[s(s-a)(s-b)(s-c)]; trapezoid area = w sum (h_i + h_{i+1}) / 2; Simpson A = (w/3)[h_0 + 4 odd + 2 even + h_n]; circle C = pi d, A = pi r^2; cylinder V = pi r^2 h; cone V = (1/3) pi r^2 h; sphere V = (4/3) pi r^3; Pythagoras c^2 = a^2 + b^2; diagonal difference 2ab e / d; Babylonian root g' = (g + N/g) / 2; cube root g' = (2g + N/g^2) / 3; similar triangles H = S_tower h_stake / S_stake.

**Table 1. What each check catches (script T2).**
| Error type | Estimate | Nines | Elevens | Nines + elevens |
|---|---|---|---|---|
| Answer 10 times too big or small (decimal place) | catches | misses every time | catches unless the true figure is a multiple of 11 (4,545 of 4,999 tested) | catches (elevens part), but only 10 of 11 times |
| Random digit error | catches gross | misses 1 in 9 | misses 1 in 11 | misses about 1 in 99 |
| Two adjacent digits swapped | misses | misses all | catches all | catches all |
| Digit 0 for 9 (or 9 for 0) | may miss | misses | catches | catches |
Do an estimate for the decimal point as well as an arithmetic check: nines is blind to a shifted decimal point, and elevens sees it only because 10 is -1 mod 11. Only the estimate is reliable for this.

**Table 2. Quarter-squares q(n) = floor(n^2 / 4), n = 0 to 24** (script T3): 0, 0, 1, 2, 4, 6, 9, 12, 16, 20, 25, 30, 36, 42, 49, 56, 64, 72, 81, 90, 100, 110, 121, 132, 144. A selection of larger values: q(48) = 576; q(83) = 1,722; q(100) = 2,500; q(222) = 12,321; q(400) = 40,000.

**Table 3. Euclid chain for two fractions** (script T4): 48 and 18 give 6; 1,071 and 462 give 21; 1,692 and 36 give 36.

**Table 4. Square-root convergence** (script T6): sqrt(2) from 1.5: 1.50000, 1.41667, 1.41422, 1.41421, 1.41421 (true 1.414214); sqrt(180) from 13: 13.00000, 13.42308, 13.41641 (true 13.416408); sqrt(50) from 7: 7.00000, 7.07143, 7.07107 (true 7.071068).

**Table 5. The original's table of squares, roots and reciprocals re-checked** (script T1): all 20 rows and 60 entries reproduce at the stated rounding. No error found.

**Table 6. Pi by polygons** (script T8): sides 6, 12, 24, 48, 96: lower bound 3.00000, 3.10583, 3.13263, 3.13935, 3.14103; upper bound 3.46410, 3.21539, 3.15966, 3.14609, 3.14271.

**Table 7. Rope-square accuracy and diagonal test:** given inline in Section 7E.

**Table 8. The minimum kit (one sheet).**
1. Digits 0 to 9, place value, zero. 2. Table of 10 x 10 and the 9 and 11 tricks. 3. Rule of three: write the units. 4. A rope of 12 spaces gives a right angle (3, 4, 5); a rope of 30 spaces (5, 12, 13) is bigger. 5. Rectangle: area = length x width; triangle: half base x height; circle: circumference = 3.14 x diameter, area = 3.14 x radius x radius. 6. Equal diagonals mean square corners. 7. Root: guess, divide, average, repeat. 8. Estimate first, check after.

**Worked examples not in the original (all from the script).**
1. *Barrel capacity.* r = 0.3 m, h = 0.9 m: V = pi x 0.09 x 0.9 = 0.2545 m^3 = 254.5 L. With pi = 3.14 you get 254.3 L; both round to 254 or 255 L. Fill to the brim only to calibrate; working volume is less.
2. *Field by Heron.* Sides 130, 140, 150 m: s = 210, area = sqrt(210 x 80 x 70 x 60) = sqrt(70,560,000) = 8,400 m^2 = 0.84 ha. At the original Exercise 1.5 yield of 1.8 kg per m^2 the harvest would be 8,400 x 1.8 = 15,120 kg, which is 302 sacks of 50 kg (302.4). This is illustrative arithmetic on the original's yield figure; no agricultural source is asserted (see A02 for crop data).
3. *Layout of a 9 x 12 m room with a 15 m diagonal.* The 9 x 12 x 15 triangle is 3-4-5 times 3: use a 36-space cord with marks at 0, 9, 21 and pull the corner. Measure both diagonals; with a 9 x 12 m room d = 15.000 m.
4. *Rafter.* A run of 10 ft and a rise of 7 ft: rafter sqrt(149) = 12.207 ft (script).

**Table 9. Roof rafter factors (script T11).** Rise in 12 and angle: 3 gives 14.04 degrees and factor 1.0308; 4 gives 18.43 degrees and 1.0541; 6 gives 26.57 degrees and 1.1180; 8 gives 33.69 degrees and 1.2019; 12 gives 45.00 degrees and 1.4142. Multiply the run by the factor to get the rafter length before overhang and cuts (Vol06 Ch3). The original's 12 ft run at 6 in 12: 13.416 ft = 13 ft 5.0 in (13 ft 5 in, as the original says).

**Exercises 1C (new, answers by script T12).**
X1. Check 1,962 and 1,692 by nines and by elevens; which check rejects which? (Answer: nines cannot tell them apart; elevens gives 1,692 -> 9 and 1,962 -> 4.)
X2. 135 x 87 by quarter-squares. (11,745.)
X3. A 5-12-13 rope with 0.5 m spaces: leg lengths and rope length? (2.5, 6.0 and 6.5 m; rope 15 m.)
X4. Area of a triangle with sides 9, 10, 17 m. (s = 18; sqrt(18 x 9 x 8 x 1) = 36 m^2.)
X5. Offsets 0, 3, 5, 6, 5, 2, 0 m at 4 m intervals: trapezoid area. (4 x [(0+3)/2 + (3+5)/2 + (5+6)/2 + (6+5)/2 + (5+2)/2 + (2+0)/2] = 4 x 21 = 84 m^2; check by hand.)
X6. sqrt(7) from a guess of 3, two steps. (2.66667, 2.64583; true 2.645751.)
X7. A rectangular plot has perimeter 34 m and area 60 m^2. (Sides sum to 17: x(17 - x) = 60, x^2 - 17x + 60 = 0, D = 49, x = 12 or 5.)
X8. A quantity, its half and its quarter total 28. (Single false position, guess 4 gives 7; 28 / 7 x 4 = 16; check 16 + 8 + 4 = 28.)
X9. Rafter for a run of 10 ft and a rise of 7 ft. (12.207 ft.)
X10. A 9 x 12 m foundation has diagonals 15.040 m and 14.960 m. How far off is the worse corner? (e = d (d1 - d2) / (2ab) = 15 x 0.080 / 216 = 0.0056 rad = 0.32 degrees; exact solve 0.318 degrees.) What do you do? (Move the end pegs until the diagonals match; recheck all four sides.)
Original Exercises 1 to 3 re-run: all answers reproduce (script T1, no error found).

## 11. Inspection and tests
1. **Rope loop:** lay the finished loop on a flat floor and measure each segment against the rod; spaces equal within 1 mm per metre. Test it on a known right angle; make a 6-8-10 and compare. 2. **Layout:** both diagonals equal to 1 part in 1,000 or better (Section 7E); sides equal in pairs. 3. **Table sheets:** randomly choose 5 entries per sheet, check by direct calculation (squares) and every 50th entry of the quarter-square table. 4. **Calculation log:** each figure recorded with the estimate, the nines and elevens remainders, the initials of the checker. 5. **Compass cord:** pull taut, measure, then wet and dry twice and measure again; reject the cord if it changes by more than 1 mm per metre.

## 12. Failure modes and troubleshooting
1. *The decimal point is wrong:* an estimate was skipped. Redo the estimate; the answer must be the size of the estimate.
2. *Nines passes but the answer is wrong:* digits swapped or an error of 9, 18, 27...; run elevens; recompute by a different route (quarter-squares instead of long multiplication).
3. *Both checks pass but the answer is wrong:* about 1 in 99; the estimate and a second person guard against this.
4. *Root does not converge:* a bad start (0 or negative guess) or the wrong N. Restart from a table of squares.
5. *Quadratic small root is 0:* the cancellation trap (Section 7C); use x2 = c / (a x1).
6. *Rope square drifts on a long line:* the angle error scales with the size of the rope; re-square with a 5 m or 10 m triangle, or take a sight along the baseline instead of trusting one corner.
7. *Diagonals differ but all pegs are correct:* the tape sagged or the ground sloped; measure horizontal distances (Ch1B, slope board).
8. *Heron's rule gives sqrt of a negative number:* the three sides cannot form a triangle (the longest side is at least the sum of the other two); recheck measurements.
9. *Offset area too low on a curved boundary:* strips too wide; halve the strip width where the boundary bends or changes slope quickly.
10. *Pi from a cord comes out 3.0 or 3.3:* a stretchy cord, a cord not hugging the barrel, or the diameter taken at a bulge; measure at three places and use the average.

## 13. Maintenance
Re-measure the rope loop each season and whenever it has been wet; replace it if two spaces differ by more than 2 mm per metre. Keep a spare loop in a dry place and use the spare only to check the working loop. Recopy table sheets every few years against a master; copy errors are the dominant risk (one wrong entry in a table of squares spoils every multiplication through it). Keep the tables in more than one copy and locate one copy away from the community's fire or flood risk.

## 14. Resource use
Time (planning estimate, not timed): the quarter-square table to 400 should take a few hours for one person with a slate (400 additions); the table of squares to 200 takes under an hour. Materials: a 12-space rope needs about 14 m of cord. Paper: two sheets for a full table of squares and quarter-squares. Teaching time: the minimum kit of Table 8 can be learned in a few days by a motivated learner (a planning estimate, not tested). No energy or purchased material is needed.

## 15. Environmental limits
A wet cord changes length; a cord on wet grass or frozen ground gives different tension; sun or frost can distort a wooden square. Work in dry, still conditions for any line over 20 m. In wind, a taut rope bows sideways; use pegs and short segments. On a steep slope, measure along the slope and reduce to horizontal (Ch1B). Slates and sand trays are damaged by rain: record important figures indoors.

## 16. Risks
No hazardous procedure appears in this chapter. The risks are arithmetical: a wrong figure for a structure, a weight, a dose or a quantity of food can cause harm. Where a number affects safety (beam sizes, loads, doses, grain rations), have a second person recompute it independently and apply the factor of safety required by the relevant chapter; this chapter does not set load limits. Do not use these methods for medical dosing without specialist review (Vol03).

## 17. Cross-references and proposed corrections
Cross-references: A07 Ch1A (length standard, master rod, pendulum); A07 Ch1B (trigonometry, slope board, inaccessible-base height); Vol07 Ch1 Parts 6 to 7 (log tables, slide rule, abacus, surveying; not yet developed); Vol07 Ch6 (teaching, record keeping); Vol06 Ch1 to 3 (layout and roofs); Vol08 Ch3 (weights and measures); A02 (grain storage arithmetic, for crop yield).

Proposed corrections (additive, unapproved; originals retained):
- **C-A07-6** (Vol07 1.3): add that elevens catches every adjacent swap and that nines plus elevens misses about 1 in 99; the original's limit statement for nines is correct. Source: script T2.
- **C-A07-7** (Vol07 1.6): add the integer quarter-square table q(n) = floor(n^2/4), built by adding 0, 1, 1, 2, 2, 3, 3...; a x b = q(a+b) - q(a-b). Source: script T3. The original's formula is correct.
- **C-A07-8** (Vol07 2.4): state that single false position is valid only when the result is proportional to the unknown (no constant), with the counter-example x + 3 = 11; add double false position. Source: script T9. The original's examples are correct.
- **C-A07-9** (Vol07 3.3): the "exactly 90 degrees" claim is true for the ideal triangle only; add the accuracy table (angle error 0.29 degrees at 3-4-5 with +-5 mm, 0.029 degrees at 30-40-50) and the diagonal-difference formula. Source: script T7.
- **C-A07-10** (Vol07 3.4): add the timing limit for the two shadows (up to 4.3% from a 5 minute delay at 45 degrees, assuming 0.25 degrees per minute, an upper estimate). Source: script T10.
- **C-A07-11** (Vol07 3.5): the sqrt(180) example gives 13.4165 because of intermediate rounding; the true value is 13.4164. Add a note to carry one extra decimal. Source: script T6.
- **C-A07-12** (Vol07 2.3): add the small-root cancellation caution and x2 = c / (a x1). Source: script T9.
No error was found in any of the original's numerical examples or exercise answers in Parts 1 to 3 (script T1, 91 checks).

## 18. Sources and verification status
**Sources:** none consulted for the mathematics. Historical remarks (Archimedes' polygon method and bounds; Babylonian averaging) are from memory and unverified as history; the numbers attached to them were computed and are correct as arithmetic. No physical or field test.
**Verification label: Draft; calculation-checked by author.** The script uses Python integer, float, fraction and decimal arithmetic as an independent route to every worked number; every assertion passes (output file saved). Not independently re-run by a second person. Table 7 and the diagonal table use the law of cosines (exact) and a first-order formula (checked to 1%). The shadow-drift figure uses an assumed rate of 0.25 degrees per minute, an upper bound.
**Not done:** no field test of the rope loop, the diagonal test or the cord-pi measurement; no print proof of the figure; no specialist review.

## 19. Open items
1. Draw panels for the perpendicular bisector, the area proof and the two-peg ellipse. 2. Field test the rope loop (measured angle error against Table 7) and the diagonal test with a real tape. 3. Independent re-run of the script by another run. 4. Build and print the full table of squares and quarter-squares to 400 as plates for the record book. 5. Parts 6 to 7 of Vol07 Ch1 (log tables, slide rule, abacus, surveying, levelling, mapping) remain undeveloped. 6. Paper-only walkthrough with a learner.

## 20. Standard-element check
1 Purpose (S1); 2 Principles (S2); 3 Prerequisites (S3); 4 Materials (S4); 5 Tools and how to make them (S5); 6 Substitutions (S6); 7 Steps (S7); 8 Four operating conditions (S8); 9 Drawings (S9); 10 Measurements, formulas, worked examples, tables (S10); 11 Inspection and tests (S11); 12 Failure modes and troubleshooting (S12); 13 Maintenance (S13); 14 Resource use (S14); 15 Environmental limits (S15); 16 Risks (S16); 17 Cross-references (S17); 18 Sources and verification label (S18); 19 Open items (S19). All present. Print-first: no QR codes or online content; calculations carry formula and worked example.
