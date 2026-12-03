# A07 Chapter 1E — Land and level surveying: chaining, levelling, traverse, area, earthwork, latitude, true north, and the field book

Status: DRAFT, calculation-checked by the author. Develops Vol07 Ch1 Part 7 (sections 7.1 to 7.9, Exercises 7), Part 8 (common mistakes), Part 9 (teaching) and the Pass-3 addenda C.1 to C.5 (rope triples, chord method, arch radius, Simpson, earthwork), D.1 and D.2 (gradients, reciprocal levelling), E.1 to E.4 (latitude, Pole Star, longitude, true north), I.3 to I.8 and J (exercises and mistakes). The original text is preserved unchanged in the archive; nothing here replaces it. Every number marked "script" comes from review/calc/A07_survey_calc.py (run 2026-12-03, 143 assertions pass, 0 fail; output saved in review/calc/A07_survey_calc_output.txt). One outside source was read for the declination table (Section 20); everything else is mathematics or simulation of stated error assumptions. No instrument described here has been built, tested or used in the field by anyone; every accuracy figure is a calculation or a simulation of an assumed reading error, not a measurement. No specialist review. NOT publication-approved.

## 1. Purpose

To let a community with no electricity, no manufactured instruments and no satellite positioning answer three questions with known accuracy: **How far? How high? Where exactly?**

1. **Distance and area.** Measure lines on slopes, lay out right angles, find the area of a field, divide land fairly, and draw a map that closes on itself.
2. **Height and fall.** Level a ditch, drain, irrigation channel, mill race or pipe to a gradient of 1 in 1,000 or better, find the height of a tree or tower, and find the width of a river without crossing it.
3. **Position and direction.** Find latitude from the noon sun, find true north from a shadow, and know honestly what a compass and a home-made clock cannot do.
4. **Keep the record.** A survey nobody can read next year is wasted. A field book, a fair copy and a master map are part of the method (Sections 7J and 7K).

New in this chapter, beyond the original text, each marked where it appears:

- (a) a measured **sight-balance** table: why back and fore sights must be equal, in millimetres (Section 7B);
- (b) the **two-peg test** that finds a tilted line of sight, so a level can be checked before use (Section 7B and 13);
- (c) a simulation of **how well a closed level loop can be expected to close**, which shows that the original tolerance of 10 mm x sqrt(km) is tight for hand-read rods (Section 7B);
- (d) a simulation of **how well a compass traverse can close**, which shows that the original "about 1 in 300 to 500" needs a bearing error under 0.27 degrees, better than a hand compass usually gives (Section 7E);
- (e) the **sensitivity of the river-width method** to a walked line that is not square (Section 7D);
- (f) the **diagonal test** tied to corner error, with the single-peg half-size effect (Section 7H);
- (g) a **declination check against a published table**, which finds that the original table and formula are up to 1.3 degrees wrong in September to November, and a corrected table (Section 7I);
- (h) an **Alberta set of noon altitudes and shadow lengths**, and the true length of a degree of longitude at Alberta latitudes (Section 7I);
- (i) a **teaching plan** of 42 contact hours with an assessment that tests the two skills that matter most, and a **field-book standard** (Sections 7J and 7K);
- (j) four operating conditions with stop rules (Sections 7 to 10).

## 2. Principles

1. **Measure twice, by different routes.** A single measurement cannot be checked. The first rule of every method here is a closing check: a level run returns to its start, a traverse returns to its start, a line is chained both ways, a river is measured from both banks.
2. **A check that closes does not prove the work is right.** It catches random slips and some systematic errors. It does not catch a error that is the same on the way out and on the way back (a stretched cord, a level out of adjustment used with unequal sights on a one-way run, a wrong magnetic declination). Hence the tests in Section 13.
3. **Balance the sights.** Equal distances to the back and fore rods cancel a tilted line of sight, earth curvature and refraction together (script T2, T3). It is the cheapest accuracy in surveying.
4. **Accuracy is set by the worst link.** A chain good to 1 in 1,000 with a compass good to 1 degree closes at about 1 in 139 (median) and 1 in 64 (95th percentile) (script T8). Spend effort where the error is.
5. **Horizontal is what the map needs.** Distances along a slope are always too long. The error is small on gentle ground (0.1 % at 2.6 degrees) and large on steep ground (1.5 % at 10 degrees; script T9).
6. **Write it down as it is seen.** Every reading goes in the field book at once, in ink, with its unit. Never in the head, never on a scrap, never rubbed out (Section 7J). A struck-through figure is evidence; an erased figure is a lie.
7. **Estimate first.** A roof pitch, a field area or a fall can be estimated by eye to within 20 %. If the careful answer is wildly different, find the slip before going on (Ch1C, Principle on estimates).
8. **Say what the accuracy is.** Every result is written with its expected error: "area 1.10 ha, closing 1 in 580", "latitude 52.3 N plus or minus 0.3 degrees". A result without an error is only a guess (Ch1C, error control).
9. **Never record an untested instrument's reading as a standard.** Test each instrument against a known reference before relying on it (Section 13).

## 3. Prerequisites

- Standard length, mass and time, a rod graduated in millimetres or at least 5 mm, and a stated way of checking a cord against it: A07 Ch1A.
- Right triangles, Pythagoras, the 3-4-5 and 5-12-13 rope squares, similar triangles, shoelace, Heron, offsets: A07 Ch1C sections 7D and 7E.
- Sine, cosine and tangent to 1 degree, and the table to 90 degrees that can be rebuilt by recurrence: A07 Ch1B (the traverse needs cos and sin of the bearings; the table is in Ch1B).
- Multiplication and checks (nines and elevens): A07 Ch1C section 7A; logarithm tables or slide rule if bearings are many: A07 Ch1D.
- Iron-free hands for the compass, and a second person. A survey is a party of at least two; four is better (Section 7K).

## 4. Materials

| Item | Quantity for one party of four | Notes |
|---|---|---|
| Measuring cord, braided, 30 m, marked each metre with knots or dyed bands | 1 | Stretch it under load, wax it, and compare it with the master rod each season (Section 13) |
| Chain or tape of non-stretching material (wire, fine rope with wire core) 20 m | 1 | 100 links of 20 cm give 20 m; steel chain expands about 2.3 mm for 20 m at 10 K warmer than its standard temperature (script T9; assumed expansion 11.5 x 10^-6 per K, not sourced) |
| Plumb bob (stone, lead or iron) with 3 m of string | 2 | Verticals; step-chaining on slopes |
| Ranging poles, straight, 2 m, painted in bands | 6 | Lines of sight; mark pegs |
| Pegs, hardwood, 30 cm | 30 | Corners, turning points |
| Graduated rod ("staff") 3 m, divided in 10 mm bands, numbered each 100 mm | 2 | Levelling and heights; black and white bands, large numerals |
| Level, one of: hose level, A-frame level, chorobates (Section 5) | 1 | Test it (Section 13) |
| Clinometer: a semicircle or quadrant with a plumb line | 1 | Heights and slopes |
| Magnetic compass, with its error against a true line known | 1 | Keep iron away |
| Field book: bound paper, ruled in columns, with a stiff cover; ink; a second book for the fair copy | 2 | Section 7J |
| Slate or board for rough work; chalk | 1 | |
| Tables from Ch1B and Ch1C (sine and cosine to 1 degree, squares, reciprocals) bound into the book | 1 | |
| A shadow stake: a straight vertical pole, 1 m or 2 m above ground | 1 | Noon sun, true north |

Water for the hose level must be clean enough to see through; add a drop of dye or oil so that the meniscus can be read.

## 5. Tools and how to make them

Each tool below has a construction, a test and an expected accuracy. The accuracies are calculated from assumed reading errors (stated), not measured.

### 5.1 Measuring cord and chain
**Make.** Braid three strands of long-fibre cord (flax, hemp, nettle, or sinew-core); soak in wax or tallow; hang a weight of about the working tension and let it stretch for a day; re-wax. Mark each metre by laying the cord beside the master rod under the working tension and tying a dyed band. Make a 20 m chain of 100 links by bending 20 cm pieces of wire into a figure of eight with a link at each end: wire links stretch much less than cord. **Use.** Always pull to the same tension (a standard weight on a spring or a hand-held tension, say 50 N, not measured here: UNVERIFIED), lay it level, and have the second person hold the zero end.

**Test.** Lay it against the master rod before and after use and after it has been wet and dried twice; reject it if it changes by more than 1 mm per metre (Ch1C Section 13 gives the same test for the rope loop).

### 5.2 Plumb bob and ranging poles
**Plumb bob.** Any dense weight on a fine string; let it hang until it stops; if it swings, steady it in water or oil. Check the string with a second bob at the same point: both should hang the same. **Ranging poles.** Two straight 2 m poles painted black and white in 20 cm bands are visible to 200 m or more in daylight (UNVERIFIED, not tested). A pole is straight when it can be rolled on a flat table without wobbling.

### 5.3 A-frame level (original 7.1, 7.5)
**Make.** Two equal legs and a crossbar, forming an A; a plumb line from the apex hangs across the bar. Stand the feet on ground you believe to be level and mark where the line crosses the bar. Swap the feet end for end and mark again. The true level mark is **midway between the two marks**. The two marks coincide when the legs are equal and the ground is level; the half-gap tells you the ground slope (half-gap divided by the leg span).

**Accuracy (calculated, assumed).** If the plumb line can be read to 1 mm on a bar whose legs are 1.5 m apart, the smallest slope it can show is about 1 in 1,500 (script T18). Good for terraces and contour ploughing; not good enough for a drain of 1 in 1,000.

### 5.4 Water level (hose level)
**Make.** A transparent tube, 10 to 30 m long, with a clear glass or plastic stopper or standing section at each end held against a graduated stick. Fill it so that **there is no air bubble anywhere**: a bubble in the middle shifts the heights at the ends (the level is then wrong by the bubble's height). Pour from a high end, tap the hose, and check by laying it in a loop. **Use.** Set one end against a mark; raise the other end until the water stands at the mark at both ends. The two water surfaces are at the same height, however long the hose or crooked its path. **Reading error.** A meniscus can be read to about 1 to 2 mm (assumed). Over a 10 m run that is a slope error of 1 in 5,000 to 1 in 10,000, good enough for most work. **Winter.** Water freezes in a hose; keep it indoors until use, empty it after use, or accept a salt solution (concentration not tested here: UNVERIFIED) and note that salt water has a slightly different density, which does not matter if both ends contain the same fluid.

**Test (swap test).** Mark the same level on two posts 20 m apart. Swap the two ends of the hose and repeat. The two marks should agree within 2 mm. A difference twice that means there is a bubble, a kink, or fluid of different density in the two arms.

### 5.5 Chorobates (long trough level) (original 7.1)
A straight board 5 m long with a shallow water groove, two legs of equal length and two plumb lines. Level the board by the groove; then the board gives a horizontal line over 5 m. With the water level of 5.4 it was the classic tool for aqueduct gradients (the original says Roman gradients ranged from about 1 in 200 to about 1 in 3,000, "indicative"; this chapter has not checked that range).

### 5.6 Levelling staff (rod)
**Make.** A straight pole, 3 m, planed on one face, painted in 10 mm black and white bands with each 100 mm labelled by a large numeral, and a numeral per metre in a distinct colour or shape. Start the zero at the foot, not at the top of a worn end (original Part 8 mistake 5). **Check.** Lay it against the master rod: the bands should be within 1 mm per metre. Keep a plumb line beside the staff so that the staffman holds it vertical: a staff leaning 2 degrees reads 0.06 % too long at 3 m (1.8 mm), negligible; one leaning 10 degrees reads 1.5 % too long (45.6 mm at 3 m), not negligible. To read at a distance, mount a sliding target (a card with a black stripe) on the staff.

### 5.7 Clinometer and cross-staff
**Clinometer.** A semicircular board marked 0 to 90 degrees each side of the plumb mark, a sighting tube along the flat edge and a plumb line from the centre. Mark a 5 degree scale; use a protractor made by the chord method of Section 7C (chord of 5 degrees at r = 10 m is 0.872 m, from chord = 2 r sin(theta/2); script T11). A plumb line has a reading error of about 0.5 degree if the bob swings; steady it in water. **Cross-staff.** A board with two pairs of sights at 90 degrees, set by the 3-4-5 rope. Test it by sighting a line and its 3-4-5 perpendicular.

### 5.8 Compass
A magnetised iron needle floating on a cork in a bowl of water, or pivoted. **Make** the needle by stroking steel with a lodestone or by hammering a needle aligned north-south (Vol 1 Ch 6 in the original; not developed here). **Declination.** The compass points to magnetic north, not true north. The difference is the local declination (east or west). It is large in Alberta, of the order of ten degrees or more east of true north (UNVERIFIED here; look it up locally or measure it with the shadow method, Section 7I). A fixed declination rotates a whole map but changes no length and no area (original 7.6 step 5), so it does not affect closure, but it must be recorded.

### 5.9 Shadow stake (gnomon)
A straight pole set vertical (use the plumb bob on two faces) on firm, level ground; level the ground around it with the water level over a radius of 3 m. A 1 m stake gives a shadow readable to about 5 mm; the sun's disc is half a degree wide (0.53 degrees, assumed), so the shadow tip is fuzzy at about 10 mm for a 1 m stake. A pinhole disc on a card (a hole 3 mm across, held 1 m above the ground, forms a sharp spot of light) is easier to read than the tip of the shadow. Section 7I.

## 6. Substitutions

| Needed | Standard | Substitute | Cost of substituting |
|---|---|---|---|
| Chain | wire chain | knotted cord, waxed and stretched; or a set of rods 3 m long laid end to end | Cord shrinks and stretches: check it each day against a rod. Rods are accurate but slow |
| Graduated staff | painted 3 m staff | a plain stick with notches at each 100 mm, read by feel and by sight | Read to 5 mm instead of 1 mm; sight balance matters more |
| Hose level | clear tube | a bowl of water with a floating board and a ruled line on it (reads horizontally over short distances only); or a trough on a board | Range limited to the length of the board |
| Clinometer | quadrant | a plumb line against a ruled board; or the tangent method: a right-angled triangle with ruled legs | Slower, same accuracy |
| Compass | needle | true north from a shadow (Section 7I), then bearings from a protractor board | No magnetic error; needs a clear day |
| Plane table | drawing board on a tripod | a flat board on a stake; or a sheet laid on a flat rock | Orientation by the compass or by a long known line |
| Tables | printed or copied tables | the 3-4-5 rope for right angles; similar triangles for heights | No trig, no tables; 1 in 100 accuracy |
| Field book | bound paper | slate and chalk, copied to paper at the end of the day by the booker | The slate is erased: a day's work is lost if it is not copied |

Rules for substitutions: write down which was used; do not mix a substitute's accuracy with a standard figure; and never use the plumb line as a level without the swap test.

## 7. Procedure (standard conditions)

### 7A. Measuring distance (original 7.2, 7.3)

1. **Chain a line.** Fix pegs at both ends and put ranging poles on them. The leading chainman carries the far end; the follower holds the zero end at the starting peg. A third person ranges the leading chainman into line. Mark each chain length with an arrow (a pin) and carry the pin forward; the follower keeps the pins as a count.
2. **Slope.** On a slope, keep the cord horizontal and use a plumb bob at the downhill end, measuring in short steps ("stepping"). Do not lay the cord along the ground. Or measure the slope length and the slope angle (clinometer) and find the horizontal distance as L cos(theta). The error of using the slope length is small on gentle ground: **0.1 % (1 in 1,000) at 2.6 degrees (a gradient of 4.5 %); 0.4 % at 5 degrees; 1.5 % at 10 degrees; 6 % at 20 degrees** (script T9). The original's tolerance "1 part in 1,000" for a double measurement therefore also excludes slopes steeper than 2.6 degrees unless corrected.
3. **Measure each line twice, in opposite directions.** Differences larger than 1 part in 1,000 mean a mistake (original). With a cord at 1 in 1,000 this is only just reachable, so a result within 1 in 500 may be accepted for general fieldwork and a result worse than 1 in 500 is repeated.
4. **Pacing.** Calibrate by walking a known 100 m three times and averaging the pace counts. Example (Exercise X10): 134, 132 and 136 paces for 3 x 100 m gives 0.746 m per pace; a count of 410 paces is 306.0 m. A simulation of pace-to-pace variation of 2 to 4 % per pace plus a 1 % terrain and fatigue allowance gives a total error of about 1 % at 50, 100 or 300 m (script T9): pacing is a 1 in 100 method, useful to find a field's rough shape and to check a chain for a gross blunder, never for a boundary.
5. **Sound.** Speed of sound in air is about 331.3 + 0.606 T m/s (T in Celsius; script T9; the coefficients are standard physics, not sourced in this run): 343.4 m/s at 20 C, 331.3 at 0 C, 319.2 at -20 C. A flash-to-bang interval of 3 s is 1,030 m at 20 C but 958 m at -20 C. The original's "3 s is about 1 km" is 3 % high at 20 C and 4 % low at -20 C. A timing error of 0.5 s is 172 m.
6. **Small angles by distance (1-in-60 rule, original 7.3).** At a distance of 57.3 times the object's width the object spans 1 degree. The original example (3 m object spanning 2 degrees) gives 85.9 m exactly and 85.9 m by the rule. The rule is good to 1 % at 10 degrees and 4 % at 20 degrees (script T10); use it only below about 10 degrees.
7. **Ranging with three poles** (original 7.3). With poles at two ends that cannot see each other, the helper stands between and is told to step left or right until all three line up; each then looks along the line. Two ranging passes from opposite ends agree to about 1 pole width.
8. **Perpendicular offset, parallel, circle.** The 3-4-5 rope (Ch1C section 7E) gives a right angle; two equal perpendiculars give a parallel line; a peg and a cord give a circle. For a **long perpendicular** use 5-12-13 scaled by 3 (15-36-39 m) or 7-24-25 scaled by 2 (14-48-50 m): the triangle's long side is a wide base and a given peg error produces a smaller angle error (Ch1C Table 7: 0.29 degrees at 3-4-5, 0.029 degrees at 30-40-50 for a 5 mm error per side).

### 7B. Levelling (original 7.5; D.1, D.2)

**Purpose.** Find the vertical difference between points, for drains, channels, pipes, foundations and building floors.

**Procedure for differential levelling.**
1. Choose a benchmark (BM): a fixed, permanent mark such as a stone post or the top of a cut stone, with a written elevation. If none is known, give the starting BM an assumed value such as 100.00 m and say so in the book (Section 7J).
2. Set the instrument about midway between the BM and the first point. Pace the distances so that the back and fore sights are within 5 m of each other (or equal within a few percent). **Reason (script T3):** with a line of sight out of adjustment by 5 mm per 100 m, a 30 m back and 70 m fore sight gives a reading error of 2.0 mm per set-up in the same direction, so ten such set-ups drift 20 mm (plus 2.7 mm of curvature and refraction): the error accumulates in one direction, not at random. Equal sights give zero from both causes.
3. Hold the staff on the BM and read the **backsight (BS)**. **Height of instrument HI = BM elevation + BS.**
4. Move the staff to the next point; read the **foresight (FS)**. New elevation = HI - FS.
5. To go further, leave the staff on the same point (a peg or a stone with a mark, a **turning point, TP**), move the instrument past it, read the BS on the TP from the new set-up, and continue. The TP must not move between the FS and the next BS: use a marked peg or stone.
6. **Close the loop.** Finish on the starting BM, or on another BM of known height, and compare. The difference is the **misclosure**.
7. **Arithmetic check:** (sum of BS) - (sum of FS) must equal (final elevation) - (starting elevation). Do this check at the end of every page of the book (Section 7J).

**Worked example (original 7.5).** BM = 100.00 m. Set-up 1: BS 1.52; HI = 101.52; FS on TP 2.30; TP = 99.22. Set-up 2: BS 1.10 on the TP; HI = 100.32; FS on B 0.85; B = 99.47 m. Check: (1.52 + 1.10) - (2.30 + 0.85) = -0.53; 100.00 - 0.53 = 99.47. Figure A07-F05 Panel 1 draws this run.

**Curvature and refraction (original note, checked).** Over a sight of d km the ground falls below the horizontal line of sight by 0.0785 d^2 metres (script T2: 78.5 mm at 1 km, 0.785 mm at 100 m; the original's 8 cm and 0.8 mm are right). Refraction reduces this by about one seventh to 0.0673 d^2: 0.17 mm at 50 m, 0.67 mm at 100 m, 2.7 mm at 200 m, 6.1 mm at 300 m, 16.8 mm at 500 m. Keep sights under 100 m and balance them.

**How good a closure to expect (new; script T5).** The original tolerance is 10 mm times the square root of the distance in km. Simulating random reading errors of sigma millimetres on each BS and FS (independent, normal), sight lengths of 30 or 50 m, and loops of 0.25, 1 and 4 km:

| Reading error sigma (mm) | Sight (m) | Fraction of loops that fail the 10 mm x sqrt(km) rule |
|---|---|---|
| 1 | 50 | about 2.5 % |
| 1 | 30 | about 8 % |
| 2 | 50 | about 26 % |
| 2 | 30 | about 39 % |
| 3 | 50 | about 45 % |
| 5 | 50 | about 65 % |

A reading error of 1 mm needs a good staff, a clear sight and a target; 3 to 5 mm is more usual for a rod read by eye at 50 m with 10 mm bands. The reading error that puts 95 % of loops inside the original tolerance is **about 1.1 mm at 50 m sights and 0.9 mm at 30 m sights** (script T5). So the original tolerance is right for careful work but too tight for ordinary hand-read work. For ordinary work use **20 mm times the square root of the distance in km**, and say so (proposed correction C-A07-18). For drains of 1 in 1,000 and slower, 20 mm in 200 m is already 10 % of the total fall: use shorter sights, a target and a repeat run.

**Test the level before use: the two-peg test (new; script T4).** Drive two pegs A and B about 60 m apart on level ground. (1) Set up midway; read both; the difference is the true height difference, whatever the instrument's tilt. (2) Set up 3 m beyond A on the line AB; read A and B. If the instrument is perfect the difference is the same as (1). If not, the difference between the two differences is the tilt error over the distance 63 - 3 = 60 m. Example: a line of sight 5 mm high per 100 m reads A 1.5015 and B 1.5315 from the end position, so the apparent difference is -0.030 m while the true difference is 0: the tilt is 0.005 m per 100 m = 1 in 20,000. Correct the readings or adjust the sight. This is the field check that makes a long run safe.

**Reciprocal levelling across a river or gully (original D.2; script T6).** When you cannot place the instrument midway, observe from both banks.
1. Set up near bank A. Read A (near) and B (far): D1 = near A - far B.
2. Set up near bank B. Read B (near) and A (far): D2 = far A - near B.
3. **True B - A = (D1 + D2)/2.** The far-sight error (curvature, refraction and tilt together) is (D2 - D1)/2, and it appears with opposite sign in D1 and D2.
Example (original): D1 = 1.25 - 2.05 = -0.80; D2 = 0.60 - 1.30 = -0.70; B is 0.75 m lower; far-sight error 0.05 m. **New finding:** at 300 m, curvature plus refraction is only 6 mm (script T6), so a 50 mm far-sight error in the example is almost entirely a tilted line of sight (16.7 mm per 100 m) or a staff mis-set. This is a strong reason to test the level (two-peg test above). Simulation (script T6) with 3 mm random reading error: one pair gives a mean true to 3.0 mm; two pairs 2.1 mm; four pairs 1.5 mm. Take both sets within an hour in calm weather (heat shimmer ruins long sights over water).

**Gradients (original D.1, script T13).** Gradient is quoted as a ratio ("1 in 1,000"), a percentage (0.1 %) or an angle (0.057 degrees). The original table of eight conversions is correct to its printed digits; it gives the angle as arctan(1/n). The rule of thumb angle in degrees = 0.573 x percent is within 0.4 % at 10 % (5.73 degrees against 5.71). A ditch at 1 in 800 over 2 km falls 2.5 m. A profile drawn with 10 times vertical exaggeration shows a 1 in 100 slope as 1 in 10.

**What gradient is safe for a water channel?** The original gives 1 in 1,000 for a gently flowing irrigation channel and mentions Roman aqueduct gradients of 1 in 200 to 1 in 3,000 (indicative). This chapter does not check flow: see Vol 6 Ch 4 (original). The surveyor's duty is to deliver the gradient within the stated error: a fall of 0.50 m in 500 m (1 in 1,000) with a closure of 10 mm over the run is an error of 2 %.

### 7C. Setting out lines and angles (original 7.3; C.1, C.2, C.3)

1. **Whole-number right triangles.** Any pair m > n gives (m^2 - n^2, 2mn, m^2 + n^2): (3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29) (original table; all five check by Pythagoras). Use 5-12-13 scaled by 3 (15-36-39 m) for a large foundation.
2. **Setting an angle with a rope (chord method; script T11).** For a circle of radius r the chord that spans angle theta is c = 2 r sin(theta/2). Chords for r = 10 m: 10 degrees 1.743; 15 degrees 2.611; 20 degrees 3.473; 30 degrees 5.176; 36 degrees 6.180; 45 degrees 7.654; 60 degrees 10.000; 90 degrees 14.142 m. All eight values in the original table are right to the printed digits, and the regular pentagon chord (72 degrees at r = 10 m) 11.756 m is right. **Accuracy.** A 5 mm error in the chord gives an angle error of dc/(r cos(theta/2)): at r = 3 m, 0.099 degrees (30 degree angle); at r = 10 m, 0.030 degrees; at r = 30 m, 0.010 degrees. Use r of 10 m or more (original mistake J.15).
3. **Radius of an arch or curve from chord and rise (original C.3).** r = c^2/(8h) + h/2. Span 4 m, rise 1 m: r = 2.5 m (centre 1.5 m below the span line; distance centre to end = sqrt(2^2 + 1.5^2) = 2.5). Span 6 m, rise 1.5 m: r = 3.75 m. A semicircular arch has rise half the span, so r = half the span. **Sensitivity (script T12):** for the 4 x 1 m arch a 10 mm error in the rise changes the radius by 15 mm and a 10 mm error in the span by 10 mm.
4. **Hint for long curves.** For a wide curve of radius r, offsets from a straight chord of length c to the curve at distance x from the middle are y = (c^2/4 - x^2)/(2r) (small-angle form; not in the original; use only when c is under r/4). UNVERIFIED in the field.

### 7D. Heights and distances (original 7.4)

1. **Staff and similar triangles.** Hold a staff upright with its top a height h above your eye, at a distance d1 from your eye. Line the staff top up with the top of the tower at distance d2 from your eye. Then the tower's height above your eye is H = h x d2/d1; add your eye height. Example: h = 0.30 m, d1 = 1.0 m, d2 = 40 m: H = 12.0 m above eye level. Simulation (script T10) with h within 2 mm, d1 within 5 mm and d2 within 0.2 m gives H = 12.00 plus or minus 0.12 m (1.0 %): a good method up to about 30 degrees of elevation.
2. **The 45 degree method.** Walk toward the object until its top is at 45 degrees; the horizontal distance to the foot equals the height above your eye. The error of 1 degree at 45 degrees is 3.5 % of the height (tan 46 / tan 45 = 1.0355).
3. **Shadow method.** A stake and a wall in the same shadow: wall height = stake height x (wall shadow/stake shadow). Original exercise: 1.5 m stake, 2.0 m shadow, 12 m wall shadow: **9 m**. Measure both shadows at about the same moment (Ch1C Section 7D; drift error up to 4.3 % for a 5 minute gap at 45 degrees, from an assumed upper rate).
4. **River width without crossing (original 7.4C; script T10).** A tree T on the far bank; stake A directly opposite it (sight along AT is perpendicular to the bank); walk along the bank at 90 degrees to AT to B (30 m), place a stake, continue 30 m to C. Walk inland from C at 90 degrees to the walked line until T, B and the new point D are in line. Then CD = AT, because triangles ABT and CBD are congruent. Example: CD = 47 m: width 47 m. **New:** (i) if AB and BC are not equal, the width is **CD x AB/BC** (the two triangles are similar), so AB = 25, BC = 40, CD = 52 gives 32.5 m; (ii) the 90 degree turn at A must be good: a walked line off the perpendicular by 1 degree gives a measured CD 2.8 % too long, 2 degrees gives 5.7 % and 5 degrees gives 15.4 % (script T10); (iii) a simple random error of 1 m in each of AB, BC and CD gives an error in the width of about 1 m by the original rule (CD alone when AB = BC) and about 2.5 m by the general rule CD x AB/BC, so use equal AB and BC whenever the bank allows. Figure A07-F06 Panel 2.
5. **Triangulation.** From a baseline of known length and two measured angles the law of sines gives unreachable distances (A07 Ch1B, Section on non-right triangles). Keep the base at least a third of the distance to the object so that the angle at the object is not smaller than about 20 degrees.

### 7E. Mapping a field: traverse, adjustment and area (original 7.6)

**Compass-and-chain traverse.**
1. Walk around the boundary. At each corner, take a bearing (compass angle clockwise from north) to the next corner and measure the distance. Keep iron tools and belt buckles away from the compass. Take the bearing in both directions (the back bearing of a line should differ from its forward bearing by 180 degrees; a mismatch larger than 1 degree means local magnetic disturbance at one end).
2. Convert each leg into northing = L cos(bearing) and easting = L sin(bearing).
3. Add all northings and all eastings. For a closed loop both sums should be zero. The leftover is the closing error: closing error = sqrt(sum N^2 + sum E^2); closure ratio = perimeter / closing error.
4. **Adjust by the Bowditch rule:** the correction to a leg's northing is -(total northing error) x leg length / perimeter, and the same for easting.
5. Compute the corner coordinates by cumulative sum from A = (0, 0) and the area by the shoelace formula (below).
6. Magnetic north differs from true north by the local declination; it rotates the whole map but does not change lengths or areas.

**Worked example (original; script T7).** Legs AB 120.0 m at 080 degrees, BC 90.0 at 170, CD 130.0 at 262, DA 86.5 at 357. Northings +20.84, -88.63, -18.09, +86.38 (sum +0.49 m); eastings +118.18, +15.63, -128.73, -4.53 (sum +0.54 m). Perimeter 426.5 m; closing error sqrt(0.49^2 + 0.54^2) = 0.73 m; closure 1 in 581. Adjusted legs (northing, easting): AB (+20.70, +118.02); BC (-88.74, +15.51); CD (-18.24, -128.90); DA (+86.28, -4.64). Corners (east, north): A (0, 0); B (118.02, 20.70); C (133.54, -68.04); D (4.64, -86.28); back to A. Shoelace area 11,000.3 m2 = 1.100 ha. Without the adjustment, closing the polygon by ignoring the gap gives 10,974 m2, 0.24 % less: the adjustment matters little for the area but a lot for the map's outline. (Original's table sums shown as +0.49 and +0.54 are the script's +0.4940 and +0.5434; its adjusted figures and area are right to 0.02 m and 150 m2.)

**How good a compass traverse can be (new; script T8).** The original says to re-measure if the closing error is more than about 1 part in 300 to 500 for compass work. Simulating this same field with independent random bearing errors (each leg) of standard deviation s and a chain good to 1 part in 1,000:

| Bearing error s (degrees) | Median closure | 95th percentile closure | Share of traverses within 1 in 300 | within 1 in 500 |
|---|---|---|---|---|
| 0.10 | 1 in 1,181 | 1 in 563 | 100 % | 98 % |
| 0.25 | 1 in 540 | 1 in 251 | 88 % | 55 % |
| 0.50 | 1 in 276 | 1 in 128 | 44 % | 19 % |
| 1.00 | 1 in 139 | 1 in 64 | 14 % | 5 % |
| 2.00 | 1 in 69 | 1 in 32 | 4 % | 1 % |

Closure from bearing error alone is about s (in radians) times the square root of the sum of the squares of the leg lengths: 1.89 m for 0.5 degrees on this field (theory and simulation agree to 0.05 m; script T8). The bearing error at which the median closure is 1 in 300 is about 0.45 degrees; at 1 in 500 about 0.27 degrees; at 1 in 1,000 about 0.12 degrees. A hand-made needle compass read to a degree has s of about 1 degree (assumed): expect **1 in 100 to 1 in 200**, not 1 in 300 to 500. The Bowditch adjustment then spreads an error that is mostly not proportional to length, so it improves the picture but cannot repair it. **Rules (proposed correction C-A07-17):** (i) for compass work accept a closure of 1 in 150 and report it; (ii) for a boundary or foundation measure the **angles** between legs with the angle board or by the chord method (Section 7C), where a 10 m rope reaches 0.03 degrees, and use the compass only for the first bearing; (iii) average forward and back bearings. A triangle test (Exercise X2): three legs of 100 m at 0, 121 and 241 degrees (each 1 degree off an equilateral triangle) close with an error of 1.75 m (1 in 172), and the adjusted area is 4,330 m2, almost exactly the true 4,330 m2 of an equilateral triangle of side 100 m.

**Area by coordinates (shoelace).** For corners (x_i, y_i) in order: A = half of |sum of (x_i y_(i+1) - x_(i+1) y_i)|. Example (original): (0, 0), (40, 0), (50, 30), (10, 40): terms 0, 1,200, 1,700, 0; sum 2,900; A = 1,450 m2 (0.145 ha). **Area by triangles (Heron).** Sides 13, 14, 15: s = 21; A = sqrt(21 x 8 x 7 x 6) = 84 m2. The 30-40-50 field of Exercise 7.1: 600 m2 by half base x height and by Heron.

**Curved or irregular boundary (offsets).** Run a base line; at equal spacing w measure the perpendicular offset y to the boundary. **Trapezoid rule:** A = w x [(y0 + yn)/2 + y1 + ... + y(n-1)]. Example: w = 10 m, offsets 0, 6, 9, 10, 7, 0: 320 m2. **Simpson's rule** (even number of strips): A = (w/3)[y0 + yn + 4 (odd) + 2 (even)]. Example (original): w = 5 m, offsets 0, 4, 6, 5, 0: Simpson 80 m2, trapezoid 75 m2. **New test (script T12):** for a half circle of radius 10 m (true area 157.08 m2) with 10 strips the trapezoid rule gives 151.85 (3.3 % low) and Simpson 155.01 (1.3 % low); with 20 strips 155.23 (1.2 % low) and 156.35 (0.5 % low). Simpson is exact for a parabola (script T12) and the trapezoid rule is not. Both are low for this shape because the offsets near the ends change very fast (square-root behaviour): measure more offsets there. Rule: run both; if they differ by more than 3 %, halve the spacing.

### 7F. Earthwork volumes (original C.5)

1. **Trench:** length x width x depth: 50 m x 0.6 m x 0.8 m = 24 m3.
2. **Cutting or canal with changing section:** average end areas V = L (A1 + A2)/2: ends 4.2 and 5.0 m2 over 30 m gives 138 m3. With a measured middle section Am the prismoidal rule V = (L/6)(A1 + 4 Am + A2): Am = 4.55 gives 137 m3 (both original figures check). **New:** the average-end-area rule over-estimates when the section changes shape, for example a cut that dies out to a point: A1 = 0, A2 = 6 m2, L = 30 m gives 90 m3 by the rule but a true pyramid of 60 m3, an overestimate of 50 % (script T12). Take a middle section whenever the end areas differ by more than a factor of two.
3. **Swell.** Dug soil occupies more space than it did in the ground; plan for about +20 to +30 % for ordinary soils (original; "estimate, check on your own soil"). The 24 m3 trench gives 28.8 to 31.2 m3 of spoil. Not verified by this chapter.
4. **Granary (original).** Cylinder radius 1.5 m, wall height 2 m, with a cone 0.8 m high: 14.14 + 1.88 = 16.02 m3 (script T12); wheat at 0.75 t/m3 (original, Part 5.3) gives 12.0 t. Allow for the true angle of repose of the heap.

### 7G. Plane-table mapping, contours and profiles (original 7.7, 7.8)

1. **Plane table.** A drawing board on a stake or tripod, levelled by the water level. Pin paper to the board. Mark your standing point on the paper, lay a straightedge against a pin at that point, sight along it to each target, and draw the line. Move to a second station along a measured baseline and repeat. The crossing lines fix each target. The map is drawn at once, in the field, and any gross error is visible on the spot. The scale is set by the measured baseline. **Orient** the board at the second station by laying the straightedge along the baseline and turning the board until the first station is in line.
2. **Contour lines.** Level a grid of spot heights (peg every 10 or 20 m; level run with closures as in 7B). Draw lines of equal height by interpolating linearly between pegs. Contours closely spaced mean steep ground; widely spaced means gentle ground.
3. **Longitudinal profile.** Plot distance against elevation with vertical exaggeration (10 times is usual), to find cuts and fills along a drain, road or canal. State the exaggeration on the sheet.
4. **Applications (original):** gravity-fed water routes; drainage, terraces and contour ploughing; building sites above flood level. Cross-references in Section 18.

### 7H. Setting out a building (original 7.9)

1. Drive corner pegs; stretch cords between them. Set batter boards 1 m behind each corner so that the cords can be removed and replaced.
2. **Check square** by measuring both diagonals. **New: what the diagonal difference means (script T15).** For a rectangle a x b with diagonal d, a corner angle error of e radians (the whole figure sheared: corners 90 degrees plus and minus e) makes the diagonals differ by **2abe/d** (Ch1C). If only **one** peg is out, the difference is about **half** of that, abe/d (script T15: ratio 0.500). So a measured difference of D corresponds to an angle error between **e = dD/(2ab)** (sheared) and **dD/(ab)** (one bad peg). Tabulated for a corner error of 1 part in 1,000 (0.057 degrees):

| Rectangle (m) | Diagonal d (m) | Diagonal difference for e = 1/1,000 (sheared) |
|---|---|---|
| 10 x 10 | 14.14 | 14.1 mm |
| 20 x 20 | 28.28 | 28.3 mm |
| 30 x 40 | 50.00 | 48.0 mm |

The original rule "adjust if unequal by more than 1 cm in 10 m" can be read as 1 mm per metre of diagonal, which is about e = 1/1,000 for a square room. State the rule as a **diagonal difference of no more than 1 mm per metre of diagonal for foundations** (proposed C-A07-20). Original exercise 7.4: diagonals 28.3 and 28.1 m of a square field of about 20 m side: difference 0.2 m; e = 28.2 x 0.2/(2 x 20 x 20) = 0.0070 rad (0.40 degrees) for a sheared figure and up to 0.80 degrees for one bad peg, 7 to 14 times worse than 1 in 1,000. Adjust the pegs until the diagonals agree within about 30 mm, then check every side and diagonal again. The corner-error values of 0.05, 0.1 and 0.5 degrees for four typical rectangles are in script T15. Measure both diagonals with the same cord at the same tension, laid level (Ch1C).
3. Mark the **datum**: a reference height (the top of a stone post) and transfer it with the water level to all corners (Section 5.4). Foundation depth, floor level and drain falls are measured from it.
4. Check again after digging: pegs get disturbed (original).

### 7I. Where am I? Latitude, true north and longitude (original E.1 to E.4)

**Latitude from the noon sun (E.1).** Measure the sun's altitude alpha at local noon (shortest shadow). Altitude = arctan(stake height / shadow length). Zenith distance z = 90 degrees - alpha. With delta the declination (positive north): sun to the **south** of you (northern hemisphere): latitude = delta + z; sun to the north: latitude = delta - z. Examples (original): equinox, noon sun 52 degrees south: 38 N; 1 December delta = -22 degrees, altitude 30 degrees south: -22 + 60 = 38 N; altitude 78 degrees north on 1 December: -22 - 12 = -34 (34 S).

**Declination table: an error found (script T14, T14b).** The original table and its formula delta = 23.4 sin[360 (day - 81)/365] reproduce each other to 0.06 degrees. But when compared with a published table (Starpath, "Table of the Sun's Declination", mean values over a four-year leap cycle; 36 dates read from it, Section 20), the formula and the original's printed first-of-month values are wrong by up to **1.30 degrees (formula) and 1.25 degrees (printed table)**, mostly in September to November:

| Date (1st of month) | Original printed | Published | Difference |
|---|---|---|---|
| 1 Jan | -23.0 | -23.07 | +0.07 |
| 1 Feb | -17.5 | -17.33 | -0.17 |
| 1 Mar | -8.3 | -7.82 | -0.48 |
| 1 Apr | +4.0 | +4.30 | -0.30 |
| 1 May | +14.9 | +14.90 | 0.00 |
| 1 Jun | +22.0 | +21.97 | +0.03 |
| 1 Jul | +23.1 | +23.15 | -0.05 |
| 1 Aug | +17.9 | +18.17 | -0.27 |
| 1 Sep | +7.7 | +8.50 | -0.80 |
| 1 Oct | -4.2 | -2.95 | -1.25 |
| 1 Nov | -15.4 | -14.23 | -1.17 |
| 1 Dec | -22.1 | -21.72 | -0.38 |

The reason: the earth moves faster in January than in July, so the sun's declination does not follow a pure sine of the day count; the sine formula puts the autumn equinox about three days too early. A latitude fixed on 1 October with the original table is wrong by 1.25 degrees (139 km). **Corrected first-of-month table (published values to 0.1 degree):** Jan -23.1, Feb -17.3, Mar -7.8, Apr +4.3, May +14.9, Jun +22.0, Jul +23.1, Aug +18.2, Sep +8.5, Oct -3.0, Nov -14.2, Dec -21.7. For other dates interpolate between the first, eleventh and twenty-first of the month in the published values below (Table 9; degrees, north positive). A three-term Fourier series (Spencer) is within 0.09 degrees of the published table on all 36 dates (script T14b); it is a calculator formula and is not needed in the field (proposed correction C-A07-21). **Equinox dates:** declination is zero about 20 March and 23 September (published table: 21 March 0 degrees 00 minutes; 23 September +0 degrees 10 minutes).

**Table 9. Published sun declination, 1st, 11th and 21st of each month (degrees; from the Starpath table, converted from degrees and minutes; script T14b).**

| Month | 1st | 11th | 21st |
|---|---|---|---|
| Jan | -23.07 | -21.93 | -20.08 |
| Feb | -17.33 | -14.30 | -10.87 |
| Mar | -7.82 | -3.95 | 0.00 |
| Apr | +4.30 | +8.12 | +11.65 |
| May | +14.90 | +17.72 | +20.07 |
| Jun | +21.97 | +23.03 | +23.43 |
| Jul | +23.15 | +22.18 | +20.60 |
| Aug | +18.17 | +15.45 | +12.32 |
| Sep | +8.50 | +4.80 | +0.95 |
| Oct | -2.95 | -6.80 | -10.48 |
| Nov | -14.23 | -17.25 | -19.78 |
| Dec | -21.72 | -22.95 | -23.43 |

The sine formula is within 0.06 degrees of the original table and within 0.5 degrees of Table 9 from December to August, and 0.8 to 1.3 degrees off from September to November (worst, 1.30 degrees on 11 October). Between dates, interpolate linearly: linear interpolation between values 10 days apart adds an error of up to about 0.1 degrees (script T19, computed on the Spencer series as a stand-in for the published table, not on the table itself).

**What latitude accuracy is possible? (new; script T14).**
- Altitude from a shadow: for a 1 m stake a shadow error of 5 mm gives 0.143 degrees (16 km) at 45 degrees, 0.229 degrees (25 km) at 63 degrees, 0.057 degrees (6 km) at 27 degrees and 0.017 degrees (2 km) at 14 degrees. A longer shadow (low sun, a taller stake) gives the better latitude.
- The sun's disc is 0.53 degrees wide, so a tip of shadow cannot be fixed better than about plus or minus 0.27 degrees (30 km) unless you use a pinhole spot of light.
- Noon timing is forgiving: at Red Deer on the equinox, being 10 minutes off noon loses only 0.042 degrees of altitude; 20 minutes loses 0.169 degrees; 30 minutes 0.378 degrees. Use the shortest shadow, not the clock.
**Alberta noon altitudes (script T14).**

| Place (assumed latitude) | 21 Dec altitude (1 m stake shadow) | Equinox altitude (shadow) | 21 Jun altitude (shadow) |
|---|---|---|---|
| Lethbridge 49.69 N | 16.9 degrees (3.30 m) | 40.3 degrees (1.18 m) | 63.8 degrees (0.49 m) |
| Calgary 51.05 N | 15.5 degrees (3.60 m) | 39.0 degrees (1.24 m) | 62.4 degrees (0.52 m) |
| Red Deer 52.27 N | 14.3 degrees (3.93 m) | 37.7 degrees (1.29 m) | 61.2 degrees (0.55 m) |
| Edmonton 53.55 N | 13.0 degrees (4.33 m) | 36.5 degrees (1.35 m) | 59.9 degrees (0.58 m) |
| Grande Prairie 55.17 N | 11.4 degrees (4.96 m) | 34.8 degrees (1.44 m) | 58.3 degrees (0.62 m) |

(The city latitudes are rounded from memory and are UNVERIFIED; altitude = 90 - latitude + declination with declination of -23.44, 0, +23.44.) In winter the shadows are long and the sun is low, so a 1 m stake is enough for a good latitude, but the shadow is faint: use a pinhole spot.

**Latitude from the Pole Star (E.2).** The altitude of Polaris is the latitude to within the offset of Polaris from the pole. The original says "a little under 1 degree". One search excerpt (sterngucker.de, read 2026-12-03) gives **0.62 degrees from the north celestial pole in 2026, closest at about 0.46 degrees around 2100**; Britannica agrees that the closest approach is about 2100. So the offset is up to 0.62 degrees (69 km) of latitude, depending on the time of night; the original statement is right (proposed C-A07-22, note only). The altitude must be measured at the horizon-clear, with a plumb line and clinometer read to 0.5 degrees, so the Pole Star method gives about plus or minus 1 degree, similar to the noon sun with a poor shadow.

**Longitude (E.3).** The earth turns 15 degrees per hour, so the longitude difference = 15 degrees x (local solar time - home time). One minute of time is 0.25 degrees, which is 17.0 km at 52.27 N. This needs a clock that keeps home time for weeks. The equation of time (published value from the Spencer-type series, script T14: maximum +16.4 minutes about 1 November, minimum -14.3 minutes about 14 February) is up to about 4 degrees of longitude. **New:** the original says that 4 degrees is "about 300 to 400 km". That is right for latitudes of about 25 to 47 degrees N. At Alberta latitudes it is **254 km at 55.17 N, 272 km at 52.27 N and 288 km at 49.69 N**; at the equator it is 445 km (script T14; proposed C-A07-23). Example (Exercise X12): on 1 November a sundial reads noon when the clock (mean solar time) is 11:43.6. Until clocks that hold time are rebuilt (A07 Ch1A), east-west position comes from dead reckoning, landmarks and shared signals (original).

**True north from a shadow (E.4; script T14).** Mark the tip of a vertical stake's shadow in the morning. Draw a circle on the ground centred on the stake through that mark. In the afternoon the shadow tip touches the circle again. The line from the stake through the midpoint of the two marks points true north-south. **Check:** the geometry is exactly symmetric when the declination does not change (script: bisector at 180 degrees exactly for equinox, June and December cases). **Errors:** declination changes during the day: near an equinox it changes about 0.39 degrees per day, so about 0.1 degrees between a morning and afternoon mark 6 hours apart, giving a north error of 0.116 degrees; a change of 0.4 degrees between the marks (a full day) gives 0.463 degrees. A 5 mm error in locating a mark 1.2 m from the stake gives 0.24 degrees; with the sun's fuzzy edge (10 mm) 0.48 degrees. **Best practice:** use marks 3 hours before and after noon, at a pinhole spot, and average two days. Compare with the compass: the difference is the declination.

### 7J. The field book and the fair copy (record keeping, new; original Part 9 and addenda)

The original asks each settlement to "keep a master record". This is the method.

**Field book page.** Ruled with columns; each page headed with: date, place, party names (observer, staffman, booker, chainman), weather (wind, sun, temperature), instrument and staff identity, and the previous page number. Level book columns: station, BS, HI, FS, elevation, remarks, distance. Traverse book columns: station, bearing forward, bearing back, distance (first, second), horizontal correction, remarks, and a sketch space on the facing page.

**Rules for the book.**
1. Ink only; one reading per line; never rub out (strike through with one line and write the correct figure above, and initial).
2. The booker repeats every reading aloud before writing it; the observer confirms.
3. Every page ends with its arithmetic check: for levelling sum BS - sum FS = end - start; for a traverse the sums of northings and eastings. A page without its check is marked UNCHECKED.
4. A rough sketch on every page with north arrow and station labels.
5. At the end of the day the booker copies the work in a **fair copy** book, and a second person compares the two line by line. The field book is kept: it is the evidence.
6. Every BM is described so that a stranger can find it ("top of the north gatepost, chiselled cross, assumed 100.00 m"), and its elevation is entered in a **register of benchmarks**.

**Calculation.** Do each calculation twice (two people, or the same person by two routes). Check digits with nines and elevens (A07 Ch1C). Record the closure with its tolerance and say pass or fail. **Fair map.** Plot from the coordinates, not by re-measuring the drawing; state the scale, the north arrow (true and magnetic), the date, the party, and the closure ratio on the sheet.

**Capacity (script T16).** On a page of about 27 lines at 10 mm spacing, a closed level run of 17 set-ups (a 1 km loop at 60 m sights) uses about 40 lines, so about two pages; a good survey party fills a field book at about 100 stations. Keep at least two bound copies in two places (A07 Ch6 original, not yet developed).

### 7K. Teaching this chapter (original Part 9)

The original says: begin counting and multiplication at 5 to 7; algebra at 11 to 12; geometry through building models; trigonometry at 14 to 15 tied to surveying; teach by doing: first a rope square, then a field map, then a level run, then the formulae; keep a master record; keep at least two people in each settlement who can survey and two who can reconstruct logarithm tables.

**Plan (own addition, UNTESTED with any learner).** Ten lessons, 42 contact hours (script T16), in groups of four (instrument, staff, booker, chain/tape); a class of 12 forms three parties.

| Lesson | Content | Hours |
|---|---|---|
| 1 | Cord, rod, standard length; measure twice | 3 |
| 2 | Rope square 3-4-5 and 5-12-13; diagonals | 3 |
| 3 | Chain a line on slope; stepping; pacing calibration | 4 |
| 4 | Ranging, offsets, area by triangles and offsets | 4 |
| 5 | Water level and levelling run with closing check | 6 |
| 6 | Compass traverse, Bowditch, shoelace area | 6 |
| 7 | Heights: staff, shadow, clinometer; river width | 3 |
| 8 | Latitude from the noon sun; true north from shadow | 3 |
| 9 | Field book, fair copy, map and profile | 4 |
| 10 | Assessment: closed level loop and traverse | 6 |

At three hours per session and two sessions a week the course takes seven weeks.

**Assessment (competence, not memory).** Each party must (i) level a closed loop of about 300 m with eight set-ups and close within the stated tolerance (Section 7B), with the field book complete and the arithmetic checks correct; (ii) traverse a four-sided field with a compass and chain, close within 1 in 150, compute the area, and give the closure; and (iii) set out a 10 x 12 m rectangle with both diagonals within 1 mm per metre. Pass requires each party member to have held each role. An examiner who has not seen the work recomputes the areas independently (second-person check).

**Teaching sequence for level reading.** Teach how a reading error produces a misclosure by running the simulation by hand: the class tosses coins to add plus or minus 2 mm errors to the readings of one example, and sees the misclosure grow as the square root of the number of set-ups (script T5: 17 set-ups with 2 mm reading error give 11.7 mm rms; 10 set-ups 8.9 mm).

### Part 8 of the original: common mistakes, with measured sizes
1. **Mixing units** (feet with metres): a foot is 0.3048 m, so mixing gives a 3.3-fold error. Convert first.
2. **Decimal point errors:** estimate first. An estimate good to 20 % finds every decimal-point slip.
3. **Measuring along a slope:** 0.1 % at 2.6 degrees, 1.5 % at 10 degrees, 6 % at 20 degrees (script T9).
4. **Stretching or shrinking cords:** a cord wet and dried twice should be within 1 mm per metre; otherwise reject.
5. **Using the worn end of a tape or rule:** start from the 10 cm mark and subtract 100 mm.
6. **Unequal backsight and foresight distances:** with a line of sight 5 mm per 100 m high a 30/70 m split gives 2.0 mm per set-up plus 0.27 mm curvature (script T3), accumulating.
7. **Not closing the loop:** a level run that does not close has an unknown error; at 2 mm reading error, 26 % of ordinary loops fail the original 10 mm x sqrt(km).
8. **Calculating from a single measurement:** measure twice, by different routes.
9. **Trusting a hand-built table without a check:** spot-check with identities (sin^2 + cos^2 = 1; log a + log b = log ab); Ch1D gives the second-difference check.
10. **Using the tool beyond its accuracy:** a hand compass gives 1 in 100 to 1 in 200 closure; claiming 1 in 500 is a mistake.
11. **Forgetting units:** an answer without a unit is meaningless.
12. **Skipping the rough estimate.**
13. **(Addendum J) Applying the declination sign wrongly:** sketch the sun, horizon and yourself; decide on which side the sun is before adding or subtracting.
14. **(J) Reading a log table row/column the wrong way.**
15. **(J) Angle-by-chord on a short radius:** use r of 10 m or more (0.099 degrees at r = 3 m against 0.030 degrees at 10 m for a 5 mm chord error).
16. **(J) Leaving out the swell factor:** trenches look smaller than the spoil heap.
17. **(J) Reciprocal sights taken at different times of day.**
18. **(J) Wide-swinging pendulum** (Ch1A).
19. **New: using a level without testing it.** A 5 mm per 100 m tilt is invisible to the eye and ruins a long run with unbalanced sights.
20. **New: trusting the declination table of the original Sept to Nov** (Section 7I).
21. **New: taking one bearing at a corner with iron nearby** (back-bearing check).
22. **New: erasing a bad reading** (strike through instead; Section 7J).

## 8. Resource-constrained condition

When only a cord, pegs, a plumb bob and a straight stick are available:
- **Distance:** measure with the cord twice, step on slopes; check against pacing for blunders.
- **Right angles:** the 3-4-5 rope with a 12-space cord (Ch1C).
- **Heights:** the stick and shadow method or the staff and similar triangles; a shadow stake and a ruled board for the noon sun.
- **Level:** the A-frame level with the swap test (5.3): accuracy 1 in 750 per pair of marks, enough for contour ploughing and field drains of 1 in 200 or steeper but not for water pipes of 1 in 1,000. A water level made from a trough and a floating board reaches a few metres.
- **Area:** triangles and offsets; Heron and the trapezoid rule; shoelace if the corners can be given coordinates by two perpendicular measures.
- **Record:** slate or board, copied to paper at the end of each day.
- **Stop rule:** do not set out a building foundation, a water pipe or a canal with these tools alone; a gradient better than 1 in 200 needs the hose level (5.4) with the swap test.

## 9. Emergency condition

For a crisis where a decision must be made in a few hours (a flood, a fire break, the safe line of a drain after a flood, a site for emergency shelter):
- **Flood height:** transfer the height of a known mark to every point of interest with the water level, in one run, closing on the start. Do the work in two parties if possible and compare.
- **Drain line:** use the A-frame level with the swap test and stake the line at 20 m spacing; accept 1 in 100 as a minimum.
- **Fire break and shelter site:** a line paced and checked with a second pacing; a shadow stake for north.
- **Distance to a known point:** the 1-in-60 rule, the sound-and-flash method (a 3 second delay is 1,030 m at 20 C) and pacing; each is about 1 % to 4 %.
- **Record:** write on any surface; copy to the bound book later and mark it "emergency, unchecked".
- **Stop rule:** if a result can not be checked within the hour, report it as an estimate and do not build a permanent structure on it.

## 10. Last resort

If the community can save only a very small amount of surveying knowledge, save these ten items in this order on one sheet and teach them orally:
1. A rope of 12 equal spaces and the 3-4-5 triangle (right angle).
2. Measure twice; a difference larger than 1 in 100 for a rope means a mistake.
3. Level by the water-filled hose with no bubbles; swap the ends to test it.
4. Equal back and fore sights; close the loop; write every reading in a book.
5. Area of a field by triangles and by offsets.
6. Height by a stick and a shadow (similar triangles).
7. River width by two equal lengths and a line-up (congruent triangles).
8. The noon shadow is shortest and points to true north; its length gives latitude (the table in Section 7I, corrected).
9. Field book rules: ink, strike through, check every page.
10. Teach a second person each skill, and have the second person repeat it.

## 11. Measurements and records

Each survey produces: the field book (kept), the fair copy, the calculation sheets (done twice), the plotted map or profile with its scale and closure, and entries in the register of benchmarks. Every measurement is stored with its unit, its date, the party, the instrument identity and the check result. The register of benchmarks lists: name, position, elevation, how found, date set, date last checked. Re-check each BM against another once a year and after floods or frost heave.

## 12. Formulas, worked examples and exercises

**Formula list.** Horizontal distance = L cos(theta); gradient = rise/run, percent = 100/n for 1 in n, angle = arctan(1/n); curvature (m) = 0.0785 d^2 (d in km), with refraction 0.0673 d^2; HI = BM + BS; elevation = HI - FS; misclosure = (sum BS - sum FS) - (end - start); tolerance 10 mm x sqrt(km) (original) or 20 mm x sqrt(km) (ordinary work, proposed); reciprocal levelling B - A = (D1 + D2)/2; far-sight error = (D2 - D1)/2; northing = L cos(bearing), easting = L sin(bearing); closing error = sqrt((sum N)^2 + (sum E)^2); Bowditch correction = -(error) x leg/perimeter; shoelace A = half of |sum(x_i y_(i+1) - x_(i+1) y_i)|; Heron A = sqrt[s(s-a)(s-b)(s-c)]; trapezoid A = w[(y0 + yn)/2 + sum middle y]; Simpson A = (w/3)[y0 + yn + 4(odd) + 2(even)]; chord = 2 r sin(theta/2); arch radius r = c^2/(8h) + h/2; average end areas V = L(A1 + A2)/2; prismoidal V = (L/6)(A1 + 4 Am + A2); staff height H = h d2/d1; river width = CD x AB/BC; latitude = delta + z (sun south); diagonal difference = 2abe/d; longitude difference = 15 degrees x (time difference in hours); 1 degree of longitude = 111.32 cos(latitude) km.

**Worked examples (all script-checked).** (1) Level run: Section 7B. (2) Traverse: Section 7E. (3) Reciprocal levelling: Section 7B. (4) Arch radius: Section 7C. (5) Heron 13-14-15: 84 m2. (6) Granary: 16.02 m3, 12.0 t of wheat.

**Exercises with answers (script T17 for the new ones).**
Original Exercises 7: (1) 30-40-50 triangle: 600 m2 by two methods. (2) BS 1.80 on 52.30 m, FS 0.95: P = 53.15 m. (3) 750 m at 1 in 500: 1.5 m. (4) Diagonals 28.3 and 28.1: not square (Section 7H). (5) 1.5 m stake, 2.0 m shadow, 12 m shadow: 9 m. (6) w = 5, offsets 0, 4, 6, 5, 0: 75 m2. Pass-3 exercises relating to this chapter: I.3 equinox, noon sun 47 degrees south: 43 N. I.4 arch 6 m span, 1.5 m rise: 3.75 m. I.5 ditch 1 in 800 over 2 km: 2.5 m. I.6 Simpson 21.3 against trapezoid 20 m2. I.7 chord 6.18 m (36 degrees at r = 10 m). I.8 reciprocal levelling D1 = -0.85, D2 = -0.75: B is 0.80 m lower, far-sight error 0.05 m. All original answers check.

New exercises:
X1. A closed level loop: BS readings 1.482, 1.215, 2.044, 1.760 m; FS readings 0.968, 1.870, 1.433, 2.236 m; start BM 50.000 m; each sight about 40 m. Find the misclosure and say whether it passes 10 mm x sqrt(km). **Answer:** sum BS 6.501, sum FS 6.507; misclosure -6.0 mm over a 320 m run; tolerance 5.7 mm: fails the original tolerance narrowly; passes the proposed 20 mm x sqrt(km) (11.3 mm). Running elevations 50.000, 50.514, 49.859, 50.470, 49.994. Look for a misread digit first; if none, repeat the run.
X2. A triangular field of three legs of 100.0 m at bearings 000, 121 and 241 degrees. Find the closing error and the adjusted area. **Answer:** sum N +0.015, sum E -1.745; closing error 1.745 m (1 in 172); adjusted area 4,329.7 m2 (the equilateral triangle of side 100 m has 4,330 m2).
X3. Chord for 72 degrees at r = 15 m. **Answer:** 17.634 m.
X4. On 1 November the noon sun is 24.5 degrees high to the south. Latitude? **Answer:** z = 65.5; delta = -14.2 (corrected table); latitude 51.3 N. With the original table's -15.4 the answer would be 50.1 N, 1.2 degrees (130 km) wrong.
X5. Shadow of a 1.5 m stake at noon on 21 December at Edmonton (53.55 N assumed). **Answer:** altitude 13.01 degrees; shadow 6.49 m.
X6. A drain falls 1 in 250 over 1.8 km. Total fall, angle and percent? **Answer:** 7.2 m; 0.229 degrees; 0.4 %.
X7. A cutting has end areas 3.1 and 4.5 m2, middle section 3.9 m2, length 24 m. Volumes by both rules and the spoil heap at 25 % swell. **Answer:** average end areas 91.2 m3; prismoidal 92.8 m3; spoil 116.0 m3.
X8. A 12 x 16 m foundation has diagonals 20.034 and 19.987 m. Corner error and decision. **Answer:** difference 0.047 m; e = 20 x 0.047/(2 x 12 x 16) = 0.00245 rad = 0.140 degrees (sheared) up to 0.281 degrees (one bad peg), about 1 in 409 and worse than 1 in 1,000: adjust.
X9. River: AB = 25 m, BC = 40 m, CD = 52 m. Width? **Answer:** 52 x 25/40 = 32.5 m.
X10. Three walks of 100 m take 134, 132 and 136 paces. A count of 410 paces is how far? **Answer:** 0.746 m per pace; 306.0 m, about 1 % uncertain.
X11. Offsets w = 4 m: 0, 2.5, 4, 4.5, 4, 2.5, 0. **Answer:** Simpson 72.0 m2; trapezoid 70.0 m2 (a 2.8 % difference: acceptable).
X12. On 1 November a sundial shows solar noon. What does a clock keeping mean time read? **Answer:** equation of time +16.4 min; 11:43.6.

## 13. Inspection and tests

1. **Cord and chain:** against the master rod, before and after use; reject if change over 1 mm per metre (Section 5.1).
2. **Hose level swap test** (5.4): two marks agree within 2 mm.
3. **A-frame swap test** (5.3): the true mark midway between two marks.
4. **Two-peg test of the level** (7B): compute the tilt per 100 m; if above 5 mm per 100 m correct the readings or adjust the instrument. Do it before every long run and after any knock.
5. **Staff:** compare with the master rod; check plumb with the bob; staff foot clean.
6. **Compass:** read a known line (a long wall or a measured shadow line) and note the error; test for local iron by reading the same bearing at two points 5 m apart.
7. **Level run:** closed; misclosure within tolerance; the arithmetic check at each page end.
8. **Traverse:** closed within 1 in 150 (compass) or 1 in 500 (angles measured); the sum of interior angles checks (n - 2) x 180 degrees when angles are read directly.
9. **Plotted map:** closing; area computed twice by different routes (shoelace and triangles); a spot check by measuring one unused line on the ground against its length on the map.
10. **Setting out:** both diagonals within 1 mm per metre; all sides equal in pairs; datum heights checked from two directions.
11. **Latitude:** compare the noon-sun latitude on two different days; they should agree within 0.5 degrees; compare with Polaris if clear.

## 14. Failure modes

| Failure | Cause | Effect | Detect | Prevent |
|---|---|---|---|---|
| Level misclosure large | misread digit, lean of staff, moved TP, tilted line of sight with unbalanced sights | wrong gradient | page-end arithmetic check; misclosure; two-peg test | balance sights; plumb staff; marked TP; test level |
| Cord shrinks or stretches | water, wear, temperature | lengths wrong everywhere in one direction | check against rod daily | wax; stretch; use a chain |
| Traverse will not close better than 1 in 100 | compass error | map outline wrong | closure ratio | measure angles; back bearings |
| Bubble in the hose | air in the line | level wrong by the bubble height | swap test | fill from above and tap |
| River width wrong | walked line not square | +2.8 % per degree | check with a second baseline | use 3-4-5 or 5-12-13 at A |
| Latitude error 1 degree in autumn | the original declination table | 139 km | compare with the corrected table | use the corrected table |
| Pegs disturbed | digging, animals, frost | building out of square | re-check diagonals | batter boards; protect pegs |
| Record lost | water, fire, unreadable ink | survey wasted | none until too late | two copies, durable ink, fair copy |
| Wrong sign of declination | confusion | latitude off by twice z | sketch | sketch every time |
| Heat shimmer | long sights | readings jump | readings unstable | shorter sights, early morning |

## 15. Troubleshooting

- **Level run will not close:** (1) re-add the book: sum BS - sum FS; (2) check each HI; (3) check whether any TP could have moved; (4) look at sight lengths: were they unbalanced? (5) run the two-peg test; (6) repeat the worst section.
- **Traverse does not close:** (1) check that every bearing is within 0 and 360; (2) check that cosine and sine were taken with the right sign in each quadrant; (3) look at the biggest leg's contribution: a one-degree error in a 130 m leg is 2.3 m; (4) re-walk the long legs with a back bearing.
- **Diagonals unequal:** measure both again with the cord level at the same tension; if still unequal, shift the peg at the end of the long diagonal.
- **Shadow north differs from the compass by more than 20 degrees:** iron nearby or a wrong stake; or you are close to magnetic anomalies: write it down.
- **Latitude from the sun differs from Polaris by more than 1 degree:** check the declination table (use the corrected one), the sign, and the plumb of the stake.
- **A river width differs between two attempts by more than 5 %:** walked line not square; remeasure with the 5-12-13 rope.

## 16. Maintenance

Wax cords each season and check them against the rod; keep the chain oiled and the links free; keep the hose empty and dry between uses (mould and ice); check the level by the two-peg test before every season and after any fall; repaint the staff bands each year; re-set and re-check the BMs after floods and spring thaw; make a fresh copy of the field books every ten years on durable paper, and keep the old copy.

## 17. Resource use, environmental limits and risks

- **People:** 4 per party (2 minimum); a level run of 1 km at 60 m sights takes about 17 set-ups (script T16); about 1.7 hours at 6 minutes per set-up.
- **Materials:** a few metres of cord, 30 pegs, a hose, paper and ink. No fuel, no electricity.
- **Environment:** heat shimmer and wind limit long sights; frost heave moves pegs and BMs; ice freezes the hose; rain smudges ink; snow cover hides ground; magnetic anomalies (iron ore, buried metal, electric currents) upset a compass; cloud hides the noon sun and Polaris. Do levelling in calm, cool, overcast conditions and early morning; plan the noon-sun observations on clear days within an hour of noon.
- **Risks:** walking boundaries in rough terrain (falls, thin ice, water, animals); cutting a line through brush; working near roads, rivers or cliff edges for river-width and height work (never stand on a cutbank; use the base-line method from a safe position); sun and cold exposure for long field days; lightning (the original timing rule is a method, not a safety instruction: take cover when thunder is under 30 seconds after the flash); falling objects when measuring tower heights; heavy lifting of chains and rods. Never observe the sun directly (use the pinhole spot or the shadow).
- **Not safety-reviewed:** nothing here has been field-tested or reviewed by a surveyor or safety specialist.

## 18. Cross-references

Within A07: Ch1A (standards of length, time; pendulum; equation of time); Ch1B (trigonometry, sine tables, clinometer; section on non-right triangles); Ch1C (arithmetic checks, rope square, diagonal test, Heron, shoelace, offsets); Ch1D (logarithm tables and the slide rule for the traverse). Original Vol07 Ch5 (calendar, equation of time), Ch6 (records and libraries) not yet developed here. Original references, not yet developed in the A series: Vol 1 Ch 6 (navigation and compass); Vol 5 Ch 1 (mill races and water power); Vol 5 Ch 6 (signals); Vol 6 Ch 1, 2, 4, 5, 6 (buildings, masonry centering, channels, roads, floods); Vol 2 Ch 6 (terraces and contour ploughing); Vol 8 Ch 3 and 5 (units, population); Vol 9 Ch 2 and 3 (clock-making; counting circuits).

## 19. Illustrations

- Figure A07-F05 (development/illustrations/A07/A07-F05-levelling-run-and-reciprocal.svg): Panel 1 the worked levelling run with set-ups, rods, HI, BS, FS and the arithmetic check; Panel 2 reciprocal levelling across a river with D1, D2 and the true difference. Not to scale; values are the worked examples.
- Figure A07-F06 (development/illustrations/A07/A07-F06-traverse-closure-and-river-width.svg): Panel 1 the worked traverse with the as-measured (dashed) and adjusted (solid) polygon and the simulated closure table; Panel 2 river width by congruent triangles with the sensitivity note. The 0.73 m closing gap is about one pixel at the drawn scale and is not visible: this is the reason the closure is quoted in numbers.
Both drawn by review/calc/A07_survey_make_figures.py; XML valid; rendered and viewed twice (labels, tripod legs and panel overlap fixed after the first render); not print-proofed; not a surveying drawing. Not drawn: the A-frame level, hose level, chorobates and clinometer constructions; the plane table; a contour map; a field-book page; the two-peg test. These are listed as open.

## 20. Sources and verification status

**Verification label: Draft; calculation-checked by author.** The script (review/calc/A07_survey_calc.py, 143 assertions, output saved) reproduces every worked example in original Part 7 and addenda C, D, E and the answers to Exercises 7 and I.3 to I.8; it finds no arithmetic error in the original except the declination table (below) and the ambiguity in the diagonal rule. Python floating-point and numpy (seeded Monte Carlo) were used as a second route. Not independently re-run by a second person.

**Source-supported (excerpt level only; read 2026-12-03):**
- Sun declination, 36 dates (1st, 11th, 21st of each month): Starpath, "Table of the Sun's Declination", mean values for the four years of a leap-year cycle (https://www.starpath.com/blog_files/Table%20of%20the%20Declination%20of%20the%20Sun.pdf). The table does not say which almanac it comes from; treat as one source, not an authoritative government table. A second source should be read (for example the US Naval Observatory or NOAA solar position calculator pages) before the corrected table is relied on beyond 0.2 degrees. The three-term series used in the script is the commonly quoted Spencer series; its coefficients are from memory, but it agrees with the published table to 0.09 degrees on all 36 dates, which is the working check.
- Polaris offset 0.62 degrees in 2026 and closest approach about 2100 (sterngucker.de excerpt; Britannica excerpt). Not read in full.

**UNVERIFIED (from memory or assumed):** Earth radius 6,371 km and the one-seventh refraction allowance; speed of sound formula; steel expansion 11.5 x 10^-6 per K; sensitivity of a plumb line and meniscus to 1 to 2 mm; chain and cord tension 50 N; compass reading error (0.1 to 2 degrees are the simulated range, not measured); sun-disc diameter 0.53 degrees; Alberta city latitudes; Alberta magnetic declination (not stated, only "ten degrees or more", UNVERIFIED); swell factors; wheat density; heat shimmer limits; the equation of time (Spencer-type series; extremes +16.4 and -14.3 minutes, in agreement with the original "about 16 minutes"); the Roman gradients; the teaching plan, durations, party sizes and competence standards (own design); the claim that salt water works in the hose level. No instrument has been built or tested; no field survey, loop, traverse, shadow measurement, river-width measurement or teaching session has been done.

**Corrections proposed (additive; originals unchanged; logged in registers/CORRECTION-REGISTER.md):**
- **C-A07-17** (Vol07 Ch1 7.6 step 4): the closure tolerance for compass work "about 1 in 300 to 500" needs a bearing error under about 0.45 degrees (1 in 300) or 0.27 degrees (1 in 500); simulation gives 1 in 100 to 1 in 200 at 1 degree. State the achievable closure and the angle method (script T8).
- **C-A07-18** (7.5 step 6): the level-loop tolerance 10 mm x sqrt(km) is exceeded by 26 % of loops at 2 mm reading error and 50 m sights; it needs about 1.1 mm reading error; add 20 mm x sqrt(km) for ordinary work (script T5). Add the two-peg test; and note that in D.2 the 50 mm far-sight error is a tilt, not curvature (6 mm at 300 m) (script T4, T6).
- **C-A07-19** (7.4C): general width CD x AB/BC and sensitivity to a non-square walked line: +2.8 %, +5.7 %, +15.4 % at 1, 2, 5 degrees (script T10).
- **C-A07-20** (7.9 step 2 and exercise 7.4): relate diagonal difference to corner error: sheared figure 2abe/d, one bad peg half of that; diagonals 28.3 and 28.1 on a 20 m square mean 0.40 to 0.80 degrees (script T15).
- **C-A07-21** (E.1 table and formula): the table and the sine formula are off by up to 1.25 and 1.30 degrees in September to November against a published table; corrected first-of-month values in Section 7I; example 2 and 3 (1 December, delta -22) are off by 0.4 degrees (latitude 38.4 not 38.0) (script T14b).
- **C-A07-22** (E.2): Polaris offset is 0.62 degrees in 2026; the original "a little under 1 degree" is right; add the offset as a correction.
- **C-A07-23** (E.3): "4 degrees about 300 to 400 km" holds for latitudes 25 to 47 degrees; at Alberta latitudes it is 254 to 288 km (script T14).
- Original statements found correct and verified: curvature 0.0785 d^2 (8 cm at 1 km, 0.8 mm at 100 m); worked level run; reciprocal levelling arithmetic; traverse table and adjusted legs and area; shoelace, Heron, offsets, Simpson, trapezoid examples; chord table of eight values and the pentagon chord; arch radius examples; earthwork and granary examples; gradient table; Pass-3 exercises I.3 to I.8.

**Not done:** field tests of all instruments and methods; a second-person re-run of the script; a surveyor's review; print proof of the figures; panels for the constructions listed in Section 19; a table of sine and cosine values specific to this chapter (taken from Ch1B); a contour-map exercise; the longitude-by-signal method; checks of the Roman gradients and swell factors on real soils. No specialist review. NOT publication-approved.
