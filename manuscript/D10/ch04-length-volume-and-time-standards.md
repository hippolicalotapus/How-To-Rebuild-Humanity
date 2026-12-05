# D10 Chapter 4. Length, volume and time standards: reference rods, gauge blocks, volumetric glass and vessels, pendulum and water clocks

Volume D10, Advanced scientific instrumentation and research. Status: DONE (manuscript chapter, complete draft). Verification level: draft, calculation-checked; library notes read in the repository; no standard has been built or tested for this text. Scripts: `calc/ch04_calc.py` (output `calc/ch04_calc.out.txt`). Every procedure is untried and must be tested and corrected by the builder. Any number not computed by the script or traced to a named source is marked [UNVERIFIED].

## 1. Purpose and when to use this chapter

Use this chapter to make and keep the community's reference standards of length, volume and time, and to check working rulers, tapes, measures and clocks against them. It lets a workshop or school:

1. fix a length standard from the seconds pendulum, and keep it as a reference rod with a stated uncertainty;
2. check and use Vernier scales, tapes and gauge blocks, and say how much each is wrong (D05 ch 3 uses these for fits);
3. make a litre cube and calibrate flasks, cylinders and burettes by weighing water (the balance from ch 2);
4. build a pendulum clock and a water clock, and rate them against the sun;
5. keep a master-standards register with dates and checks.

The tools support trade (A08), surveying (A07 ch 5), dose measurement (D03), chemistry (ch 8), seed work (D06), and every other D10 chapter. A07 ch 4 (units and standards from scratch) gives the principle and arithmetic; this chapter gives the instrument making and checking.

Read D10 ch 1 (safety), ch 2 (mass) and ch 3 (temperature) first. Ch 5 (uncertainty and notebook) follows and is the home for error budgets and record custody.

## 2. Warnings first

1. **A swinging weight injures.** A 1 m pendulum with a heavy bob on a thread is a pendulum with real energy. Hang it from a firm beam, keep faces and windows out of its arc, and never stand under a bob hung from a doubtful support. Cut the thread at the support, not at the bob, if it must be lowered.
2. **Falling and overhead work.** Hanging a 1 m pendulum or a 2 m pole involves ladders; follow A06 and D05 ch 1 ladder and guarding rules. Never hang a bob over a stairwell.
3. **Hot and cold glass.** Water at 20 C in a flask poured into hot glass cracks it; calibrate at room temperature and never wash a volumetric flask in boiling water (it can change its volume; section 8). Frozen water splits flasks and cubes (D10 ch 2 warning 6).
4. **Glass and metal edges cut.** Gauge blocks, lapped faces and brass edges are sharp and rust under sweat; handle with clean cloth or cotton gloves.
5. **Toxic materials.** Do not use lead, cadmium solder or mercury in standards (D10 ch 2 warning 3). Never use mercury as a sealing or levelling liquid.
6. **Measuring liquids: clean water only for calibration.** Do not calibrate glassware with chemicals; label each vessel by its use. Do not drink from calibrated glassware that has held chemicals (D10 ch 1).
7. **A standard that is wrong is worse than none.** A rod 0.5 percent long, used to cut dressings, mix medicine or divide land, repeats its error in every measurement. Treat every standard as unverified until it has passed the section 11 tests, and record its uncertainty (ch 5). Do not dose drugs or disinfectants from a measure that has not passed the water test.
8. **Resolution is not accuracy.** A scale divided to 0.05 mm is still as wrong as its master.

## 3. Principles

1. **Everything is a ratio to a standard.** A length is how many times a reference rod fits. A standard is useful only if it can be rebuilt (nothing but nature) and if copies can be compared with it.
2. **The seconds pendulum links length and time.** A pendulum of small swing has a period T = 2 pi sqrt(L/g), so L = g T^2 / (4 pi^2), where g is the local acceleration of free fall. For T = 2 s (one second each way) L is about 0.994 m in central Alberta (section 7.1).
3. **Volume goes as the cube of length.** A 0.1 percent error in a side gives 0.3 percent in volume (ch 2 principle 4). The water test works in the opposite direction: volume from mass, which the balance gives with high precision.
4. **Mass is the best intermediary.** Water density is a known function of temperature (ch 2 Table 1). A flask holds a known mass of water, so calibrate volumes by weighing, not by measuring dimensions.
5. **Temperature moves every standard.** Steel rods grow about 12 um per metre per degree, brass about 19 um (both [UNVERIFIED]); glass flasks change volume with temperature; water viscosity changes flow in water clocks. Record the temperature with every check, and use a reference temperature (20 C here).
6. **Time is a count of regular events.** The day is the natural reference; the pendulum divides it. Water clocks drift and need a pendulum or sun check.
7. **Use two methods; compare.** A rod checked against a pendulum, a flask checked by weighing and by dimension, a clock checked against the noon shadow: the disagreement is the real uncertainty.

## 4. Prerequisites and materials

Prerequisites. D10 ch 1 to 3; A07 ch 1, ch 2 (arithmetic) and ch 4; D05 ch 3 (limits, fits and measuring tools); A04 (glass, metal and wood working). Metrology starts with a surviving ruler, tape, set of weights or measure if any exists. If one does, keep it as a first master and use the methods below as independent checks (library `v07-c01` main chapter, option A: "keep that as the master and use the pendulum only as a backup check").

Materials, for one set of standards:

| Item | Quantity | Notes and substitutions |
|---|---|---|
| Hardwood or steel rod, straight, 1.0 m | 2 | One master, one working; wood must be seasoned and varnished (moisture changes it); steel strip 20 mm x 5 mm. |
| Non-stretching cord or fine wire for pendulum | 1.2 m | Fine annealed wire or sinew; not elastic string; nylon line stretches. |
| Dense compact bob | 1 | Stone, iron or brass sphere or cylinder, 20 to 60 mm across, 0.2 to 1 kg. |
| Firm beam or bracket and a sharp-edged knife-edge or two clamp pieces for the pivot | 1 | The pivot must not slip; a sharp support gives a definite length. |
| Timer | 1 | Sundial, water clock, or another pendulum. |
| Square, straightedge and flat plate | 1 each | D05 ch 3 sections 12 to 14 for flatness. |
| Dividers and fine scriber | 1 each | |
| Vernier-type scale | optional | Section 7.6. |
| Gauge-block stack | optional | Section 7.7. |
| Calibration water | several litres | Clean, at room temperature, left standing to equalise. |
| Balance and weights | from ch 2 | Reading to 0.1 g for 1 L work. |
| Thermometer | from ch 3 | Resolution 0.5 C or better. |
| Flasks, cylinders, jars, cups | as needed | Straight-sided cylinders of uniform bore are easiest to graduate. |
| Funnel, dropper, small-bore tube | 1 each | For setting the volume to the mark. |
| Shadow pole and flat ground | 1 | Level the base (A07 ch 5). |
| Register book | 1 | Section 13. |

Units. Metre (m), centimetre (cm), millimetre (mm), micrometre (um, 0.001 mm), litre (L, 1000 cm3), millilitre (mL = 1 cm3), second (s), minute, hour, day, kilogram (kg), gram (g), degree Celsius (C), metre per second squared (m/s2). Inch conversion where needed: 1 in = 25.4 mm [UNVERIFIED].

## 5. Condition tiers

- **Standard**: a pendulum and a steel or seasoned-wood master rod compared with it; a set of calibrated glass flasks and cylinders; a water-calibrated litre cube; a pendulum clock rated against the noon shadow over 10 days; a register.
- **Resource-constrained**: a wooden rod and a pendulum made from cord and a stone; litre cube from boards (varnished) and a cup calibrated against the cube; a water clock checked against the pendulum.
- **Emergency**: a rod and a cord pendulum; litre as a cube of 10 cm sides; time by sun and counted pendulum swings; accuracy 0.5 to 1 percent.
- **Last resort**: body measures (hand, forearm, stride) and pulse as arbitrary units, recorded and compared; accept 5 to 10 percent error and never use them for doses or trade in medicines.

## 6. Method in one page

1. Find g for your site, or use the central Alberta value (Table 1, section 7.1). Compute the seconds-pendulum length.
2. Hang a pendulum (section 7.3), set its length, count swings against the sun or another clock, and adjust until 100 full cycles take 200 s.
3. Measure pivot to bob centre with a rod; call that length the pendulum unit, and divide into 1000 parts to make a master rod.
4. Compare the master with working rods and tapes, correcting for temperature, sag and alignment (section 7.5).
5. Make a litre cube from the rod; weigh its water to test it (section 8.1). Calibrate flasks and cylinders by weighing water (section 8.2 and 8.3).
6. Build and rate the clock (section 9) and record the rate.
7. Enter every standard, check and temperature in the register (section 13).

## 7. Length standards

### 7.1 Gravity and the seconds pendulum

Local gravity from the international gravity formula with a free-air correction, g = 9.780327 x (1 + 0.0053024 sin^2(latitude) minus 0.0000058 sin^2(2 latitude)) minus 3.086 x 10^-6 x (height in m), computed by `calc/ch04_calc.py`. The formula and its coefficients are recalled by the author and were not checked against a source in this run [UNVERIFIED]; the central Alberta library prints the same sort of values (Edmonton 9.8118 m/s2, Red Deer 9.8101, Calgary 9.8084, section E6 of the pass-4 addendum), which the script reproduces to 4 decimals.

Table 1. Local gravity and pendulum lengths (script section 1):

| Place | Latitude | Height (m) | g (m/s2) | L for T = 2 s (m) | L for T = 1 s (mm) |
|---|---|---|---|---|---|
| Edmonton | 53.55 N | 668 | 9.8118 | 0.9941 | 248.5 |
| Red Deer | 52.27 N | 855 | 9.8101 | 0.9940 | 248.5 |
| Calgary | 51.05 N | 1045 | 9.8084 | 0.9938 | 248.4 |
| Sea level, 45 N | 45.0 N | 0 | 9.8062 | 0.9936 | 248.4 |
| Equator | 0 | 0 | 9.7803 | 0.9910 | 247.7 |

So 0.994 m is correct for central Alberta to 0.02 percent in these places. A community elsewhere should compute from its own latitude and height.

The pendulum length is 0.59 percent shorter than the old metre (1 old metre = 1.0060 seconds-pendulum lengths at 53 N and 750 m; script section 2). A community that adopts the pendulum as its unit has a unit that is 0.59 percent short of the metre; any volume made from a tenth of that unit is 1.8 percent small (a litre cube from the pendulum unit would hold 982.3 mL). If a surviving metre is available, use it as the master, call the pendulum a check, and note the ratio.

### 7.2 Corrections for the pendulum

1. **Amplitude.** T = T0 (1 + theta^2/16), theta in radians, for small angles. The script shows +0.048 percent at 5 degrees, +0.19 percent at 10 degrees, +0.43 percent at 15 degrees and +0.76 percent at 20 degrees. Swing through 5 degrees or less, which is about 87 mm of travel for a 1 m string, and the amplitude error is below the other errors.
2. **Bob size.** Measure the length from the pivot to the centre of the bob. For a solid sphere of radius r on string length l to the centre, the effective length is l plus (2/5) r^2 / l. For r = 10, 25 and 50 mm and l = 994 mm the extra is 0.04, 0.25 and 1.0 mm (period +0.002, +0.013 and +0.051 percent). So use a compact bob of radius under 25 mm and pivot-to-centre length measured to 0.5 mm.
3. **Thread mass and stretch.** Use thread with mass under 1/1000 of the bob. A stretching thread changes length with swing: test by timing 100 cycles with the pendulum at rest first for an hour, and again for a day; stretching shows as a drift.
4. **Pivot.** A thread over a sharp edge sets the length exactly at the edge; a thread wound round a peg is uncertain.
5. **Temperature.** A steel rod 0.994 m long lengthens by 0.119 mm for 10 C and 0.358 mm for 30 C; this changes a clock by 5.2 and 15.6 seconds per day (script section 1; steel 12 x 10^-6 per degree [UNVERIFIED]). Brass at 30 C adds 24.6 s/day; seasoned pine rod 6.5 s/day (5 x 10^-6 along grain [UNVERIFIED]). A 1 minute per day clock needs the length held to 0.14 percent.

### 7.3 Setting the pendulum

Hang the pendulum, keep the swing to 5 degrees or less in one plane (no cone), and time 100 full cycles against a water clock, sundial or noon shadow (library pass-3 addendum section G gives the protocol: expected 200 s for 100 cycles at 0.994 m). Repeat three times. Hand-timing with start and stop error of 0.2, 0.4 or 0.6 s total gives 0.10, 0.20 or 0.30 percent in the period and twice that in the length (2.0, 4.0 or 6.0 mm in 994; script section 1), so use more cycles (300 or more) or time against a second pendulum and count coincidences. Adjust the thread until the count is exact. Measure the length from pivot to bob centre with a rod and record it with the date and temperature.

A gravity check: 0.9940 m and 100 cycles in 200.0 s gives g = 9.8104 m/s2; if the 100 cycles take 200.4 s, g = 9.7713, which is 0.41 percent low and would be a timing error, not a real gravity difference, in central Alberta.

### 7.4 Reference rods

1. Choose seasoned wood (varnish against moisture) or steel strip of at least 20 mm x 5 mm; straighten against a straightedge (D05 ch 3).
2. Mark the rod with a very fine scribed line at each end, or fit hardened end-caps; end standards (flat ends) wear, line standards (scribed marks) read with a lens and do not.
3. Divide into 10 equal parts by dividers (set by trial), then each into 10; check by adding the parts (sum of tenths equals the whole; section 11 test 3).
4. Store horizontally on two supports at the supports' positions in section 7.5, in a closed box, with dry wool, away from stoves and windows.
5. Make a master and a working copy; compare them monthly.

### 7.5 Support, sag and tape errors

A long rod sags under its own weight. A simply supported bar with weight w per unit length, length L, modulus E and second moment I sags at the middle by 5 w L^4 / (384 E I). Script section 4: a steel bar 1.0 m x 20 x 5 mm sags 2.4 mm; a 30 x 10 mm steel bar 0.60 mm; pine 3.1 mm for 20 x 5 mm; brass 5.2 mm for the same section ([UNVERIFIED] material constants). Sag does not itself change the length of the neutral axis, but it does matter for an end standard and for flat work. For a reference rod, support it at two points to minimise bending effects: the points 0.2113 L from each end (Airy points, for end standards) or 0.2203 L from each end (Bessel points, for line standards). For a 1000 mm rod that is 211 mm or 220 mm from each end [UNVERIFIED recall of both coefficients].

Tape errors: a steel tape (12 mm x 0.2 mm, 0.15 N/m [UNVERIFIED]) held at both ends in the air hangs in a curve; over 30 m with 50 N pull the correction for sag is w^2 L^3 / (24 P^2) = 10.1 mm (0.034 percent); with 100 N it is 2.5 mm; over 10 m with 50 N, 0.4 mm. The tape also stretches: 3.1 mm over 30 m at 50 N, 6.2 mm at 100 N (E 200 GPa [UNVERIFIED]). A cloth or hemp tape stretches much more, and shrinks when wet; a tape is a working tool, not a standard. Cosine error: a ruler tilted by 1 degree over 1000 mm reads 0.152 mm long; 2 degrees 0.61 mm; 3 degrees 1.37 mm; 5 degrees 3.82 mm (script). Check the alignment by eye along the length.

### 7.6 Vernier scale

A Vernier scale reads a fraction of the smallest division by dividing 9 main-scale divisions into 10 Vernier divisions: each Vernier division is 0.9 mm and the first line that coincides with a main line gives the tenths: reading 0.1 mm. Twenty Vernier divisions spanning 19 mm give 0.05 mm. Make by scribing a plate against a master; check with a rod of known length (D05 ch 3 section 12 for the full treatment).

### 7.7 Gauge blocks (end standards)

Gauge blocks are hard flat blocks of known thickness that stick together (wring) when clean, so that stacks of them make any length. A block is made by lapping two flat faces on a flat plate with fine abrasive until the thickness is within a few micrometres of its target and the faces are parallel; this is slow, difficult work and is practical only after D05 ch 3 flatness methods have been mastered. Stack selection uses a few blocks: the script's search over a set of 1.005 mm, 1.01 to 1.49 mm in 0.01 mm steps, 0.5 to 24.5 mm in 0.5 mm steps and 25, 50, 75, 100 mm [the set pattern is recalled, UNVERIFIED] gives 37.865 mm as 1.005 + 1.36 + 10.5 + 25.0, 29.215 mm as 1.005 + 1.21 + 2.0 + 25.0, 57.335 mm as 1.005 + 1.33 + 5.0 + 50.0, and 12.5 mm as one block. Rule: remove the last digit first by choosing a block that ends the desired thousandths, then the next, and so on. Clean with a dry cloth; wring with a slight twist; do not touch faces with bare fingers; coat with a thin oil film for storage; check wear and rust at each use. A cheaper substitute: ground steel pins or washers of known size, measured against a master by a comparator (D05).

## 8. Volume standards

### 8.1 The litre cube and its error

1 L is 1000 cm3, a cube of side 100 mm. If the side is uncertain by 0.02, 0.05 or 0.1 mm the volume is uncertain by 0.06, 0.15 or 0.30 percent (0.6, 1.5, 3.0 mL; script section 2). Make the cube from joined boards of seasoned wood, varnished inside, or from sheet metal soldered with lead-free solder; fill to a brim plate (a flat glass or tin sheet) so the top is level and bubble-free (ch 2 section 9). Weigh the water (ch 2) and compare. A cube cannot be filled and weighed repeatedly without wear; use it as a working master and the flask below as a check.

Rod from the pendulum to cube: a rod scaled from the pendulum with 0.10, 0.05 and 0.02 percent length uncertainty gives a cube volume uncertain by 0.30, 0.15 and 0.06 percent, which is 1003.0, 1001.5 and 1000.6 mL at the upper limit (script section 6).

### 8.2 Calibrating a flask by weighing water

1. Clean and dry the flask. Weigh empty (ch 2). Record air temperature and pressure.
2. Fill with clean water at room temperature to the mark; remove drops from the neck above the mark with a twisted tissue; weigh again.
3. Take the water temperature at the middle of the flask, not at the surface.
4. Compute the volume V = (apparent mass) x (1 minus air density/weight density) / (water density minus air density) (the buoyancy form in ch 2 section 8.3). With the script (water at 18.0 C, 998.598 kg/m3, air 1.1025 kg/m3 at 925 hPa [simplified CIPM form, as in ch 2]), an apparent mass of 996.20 g against 8000 kg/m3 weights gives 998.56 mL (invented example numbers). The mass of a millilitre of water in air against 8000 kg/m3 weights is: 0.99900 g at 5 C; 0.99874 at 10 C; 0.99814 at 15 C; 0.99763 at 18 C; 0.99724 at 20 C; 0.99608 at 25 C; 0.99468 at 30 C (script section 3).
5. Correct to 20 C reference: for glass with a cubic expansion of about 10 x 10^-6 per degree (borosilicate) the 18 C volume 998.563 mL becomes 998.583 mL; for soda-lime (about 27 x 10^-6 per degree) 998.617 mL. The correction is below 0.01 percent for 2 C, so ignore it for small differences, but never calibrate in a hot room and use at a different temperature without correction. Glass expansion coefficients are [UNVERIFIED].
6. Repeat three times; the mean of three is the volume; the spread is the repeat uncertainty.

### 8.3 Cylinders, burettes and meniscus errors

A measuring cylinder is graduated for volume at a mark; the neck diameter sets the reading error. A 1 mm misreading of the liquid height gives 0.028 mL in a 6 mm bore, 0.079 mL in 10 mm, 0.154 mL in 14 mm, 0.314 mL in 20 mm and 0.707 mL in 30 mm (script section 3). For small volumes use narrow tubes; for large volumes use a flask with a narrow neck. Read the bottom of the meniscus at eye level; always read the same way; use a card with a dark line below the meniscus. A 10 mm bore burette: 1 mm of column is 0.079 mL; reading to 0.5 mm is 0.039 mL.

To graduate a straight-sided cylinder, add measured masses of water (for example 10.0 g steps against the balance at known temperature) and mark each step; tapered cups (frustums, V = pi h (R^2 + R r + r^2)/3) are not evenly marked: for R = 60 mm, r = 40 mm, h = 100 mm the volume is 795.9 mL, and marks are made one portion at a time by water, not by dividing the height (script).

Repeated scoops: 10 scoops of 20.0 mL each with an uncertainty of 0.3 mL per scoop add to a random total uncertainty of about 0.95 mL and a worst-case systematic total of 3.0 mL if the scoop is consistently small (script). So calibrate the scoop and use it the same way every time.

### 8.4 Care

Do not wash graduated glass in hot water, use abrasive cleaners, or leave caustic alkali in it (it etches the glass, D02); heat can permanently change volume. Dry upside down. Mark each measure with an engraved or painted label of what it is for; never use a calibrated measure for chemicals if it is used for medicine.

## 9. Time standards

### 9.1 Pendulum clock

A pendulum clock couples a seconds pendulum to a counting mechanism (a toothed wheel and an escapement driven by a weight; D01 and A05 give the mechanism). The pendulum sets the rate; the escapement keeps it swinging. For 43 200 full cycles a day at T = 2 s (86 400 one-way swings), a length error of 0.100, 0.050, 0.035 and 0.010 percent makes the clock wrong by 43, 22, 15 and 4 seconds a day (script section 1). Thermal compensation: use wood or a long rod in a stable room; a temperature change of 10 C in a steel rod gives 5.2 s/day, so keep the clock in a room whose temperature does not swing by more than 5 C.

### 9.2 Water clock

A constant-head water clock has a vessel with an overflow that keeps the head fixed and a small orifice; the outflow is Q = Cd A sqrt(2 g h) with Cd about 0.6 for a sharp-edged orifice [UNVERIFIED]. Script section 5: a 1.0 mm orifice at 100 mm head gives 0.660 mL/s (2.38 L per hour); a 2.0 mm orifice gives 2.64 mL/s (9.51 L per hour); a 1.0 mm orifice at 50 mm head 0.467 mL/s. A falling-head vessel (no overflow) does not empty uniformly: for a 100 mm diameter cylinder with a 2 mm orifice and an initial head of 300 mm the time to empty is 1030 s (17.2 min), and 25, 50 and 75 percent of the volume leave at 138 s, 302 s and 515 s (13, 29 and 50 percent of the total time). The marks for time on a falling-head vessel are therefore unevenly spaced: calibrate each against the pendulum. Water viscosity changes by about 2 percent per degree near 20 C [UNVERIFIED], so a laminar-flow clock shifts by 20 percent for a 10 C swing; use a sharp-edged hole in thin sheet and keep the clock at a steady temperature. Winter: the water clock freezes; keep it indoors or use oil (A04).

### 9.3 Rating a clock by the sun

The noon shadow is the shortest shadow of a vertical pole. At 53 N, a 2.0 m pole casts a noon shadow of 8.29 m at the winter solstice (Sun 13.6 degrees up), 2.65 m at an equinox (37.0 degrees) and 1.13 m at the summer solstice (60.4 degrees) (script section 5). Mark the shadow tip every 5 minutes for 40 minutes around noon; the shadow length minimum or the symmetric pair method (equal shadows before and after noon) gives the instant of solar noon. Level the base and use a plumb line (A07 ch 5). Noon-to-noon intervals vary by up to about 30 seconds from the mean day during the year [UNVERIFIED], which is 0.035 percent; average over 10 days or more. Rate: if the clock shows 86 460 s between noons it gains 60 s per day, a fractional rate of 6.9 x 10^-4 (script). Record rate, date and room temperature; correct subsequent readings; apply a seasonal pattern if you see one.

### 9.4 Other time sources

Free fall: a drop of 1.0, 2.0 and 10 m takes 0.452, 0.639 and 1.428 s with no air drag (script), useful for checking a short timer. A pulse is not a standard: 60 to 100 beats per minute resting [UNVERIFIED], varying with effort by 10 to 20 percent.

## 10. Steps (to be tried and corrected)

1. Compute L for your site (Table 1). Prepare the pendulum (thread, bob, pivot, shield).
2. Hang; adjust; time 100 cycles three times at 5 degrees; set to 200 s per 100 cycles; measure L.
3. Make the master rod; divide it; compare with the old metre if one exists.
4. Make the litre cube; fill and weigh water; compute the volume; compare.
5. Calibrate at least a 1 L flask, a 100 mL cylinder and a 10 mL measure by water mass.
6. Build the clock and the water clock; rate both over 10 noons.
7. Fill the master-standards register; sign and date.
8. Put every standard in its box; schedule a re-check every 3 months.

## 11. Inspection and tests

1. **Pendulum.** 100 cycles take 200.0 s within 0.4 s, three times, with a swing of 5 degrees or less.
2. **Master against pendulum.** The master rod agrees with the pendulum-derived length within 0.5 mm in 994 mm.
3. **Subdivision.** The 10 tenths of the master add to the whole within 0.1 mm.
4. **Rod comparison.** A working rod laid against the master differs by under 0.5 mm per metre at the same temperature (record the temperature).
5. **Volume.** The litre cube holds 998.2 g of water at 20 C (water density 998.207 kg/m3, ch 2 Table 1), within 0.2 percent, after allowing for the buoyancy correction; the flask volume repeats within 0.05 percent.
6. **Cylinder.** Three fills of a 100 mL cylinder to a mark weigh the same within 0.2 g.
7. **Clock.** Rate over 10 days is stable within 20 s per day, and the noon check shows no cumulative drift beyond what the rate predicts.
8. **Temperature.** A rod at 10 C compared with itself at 25 C shows the expected length change (steel 12 um per metre per degree, a difference of 0.18 mm per metre; brass 0.29 mm; [UNVERIFIED] constants). If not, the rod is bending or the comparator is loose.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Remedy |
|---|---|---|
| Pendulum period drifts | Stretching cord, loose pivot, draught, swing too wide | Wire, fixed knife-edge, shield, 5 degrees or less. |
| Pendulum swings in an ellipse | Pivot not rigid or not symmetric | Stiffen; start with a clean straight release. |
| 100 cycles never repeat | Hand-timing error | Count more cycles; use coincidence timing against a second pendulum. |
| Rod length changes with the season | Moisture or temperature | Varnish; use steel; record temperature; correct. |
| Flask volume changes after hot wash | Glass permanently altered | Do not use for standards; recalibrate. |
| Water test reads 1 percent off | Weights wrong (ch 2), air bubbles, temperature error | Retest; check weights; remove bubbles. |
| Litre cube leaks | Seams | Reseal; test for leaks with dry paper. |
| Meniscus reading differs between users | Parallax | Eye-level reading; card behind meniscus. |
| Water clock rate changes in winter | Viscosity | Sharp-edged orifice; indoor placement. |
| Shadow noon unclear in cloud | No sun | Use the average of clear days; keep the rate. |
| Master and working rod disagree | Sag, temperature, wear | Re-support at Airy points; equalise the temperature; check ends. |

## 13. Master-standards register (print and copy)

| Standard | Made by | Date | Method | Value and uncertainty | Temp | Compared with | Next check |
|---|---|---|---|---|---|---|---|
| Pendulum length (T = 2 s) | | | | | | | |
| Master rod 1 m | | | | | | | |
| Working rod | | | | | | | |
| Litre cube | | | | | | | |
| Flask 1 L | | | | | | | |
| Clock rate | | | | | | | |

Copy the register to two places; lock the master standards; allow two named keepers (ch 5 on custody).

## 14. Maintenance

Wipe rods, blocks and flasks dry after use; oil steel lightly; store in closed boxes with dry wool; never leave a standard by a stove or window. Check against another standard every 3 months, after a fall, or after any transport. Do not lend a master; lend a working copy. Clean glass with soap and cool water; never scrub graduations. Keep a log of drops, repairs and comparisons.

## 15. Quick reference

| Quantity | Value | Where |
|---|---|---|
| Seconds pendulum (T = 2 s) at central Alberta | 0.9938 to 0.9941 m | Table 1 |
| g in central Alberta | 9.808 to 9.812 m/s2 | Table 1 |
| 100 cycles at 0.994 m | 200 s | section 7.3 |
| Amplitude error | +0.048 percent at 5 deg, +0.19 percent at 10 deg | section 7.2 |
| Bob correction | + (2/5) r^2 / l | section 7.2 |
| Length error to clock error | 0.1 percent length gives 43 s/day | section 9.1 |
| Pendulum unit against old metre | 0.59 percent short | section 7.1 |
| 1 L | 1000 cm3, cube of 100 mm | section 8.1 |
| Water in a 100 mm cube at 20 C | 998.2 g | section 11 |
| Mass of 1 mL water at 20 C against 8000 kg/m3 weights | 0.99724 g | section 8.2 |
| Cube side error to volume error | times 3 | section 8.1 |
| Meniscus error, 10 mm neck | 0.079 mL per mm | section 8.3 |
| Airy / Bessel support points | 0.2113 L / 0.2203 L from each end [UNVERIFIED] | section 7.5 |
| Tape sag, 30 m at 50 N | 10.1 mm | section 7.5 |
| Cosine error, 1 deg on 1000 mm | 0.152 mm | section 7.5 |
| Noon shadow of a 2 m pole at 53 N | 8.29 m (Dec), 2.65 m (equinox), 1.13 m (Jun) | section 9.3 |
| Water clock, 1 mm hole, 100 mm head | 0.66 mL/s | section 9.2 |

## 16. Figure list (for the illustrator)

- D10-F20: seconds pendulum: support, thread, bob, length measured to centre, 5 degree amplitude mark.
- D10-F21: pendulum length against latitude and height (data from Table 1).
- D10-F22: reference rod on Airy supports with sag exaggerated; gauge-block stack for 37.865 mm.
- D10-F23: Vernier scale reading 0.1 mm; cosine error with a tilted ruler.
- D10-F24: litre cube and flask calibration by weighing; meniscus and neck diameter.
- D10-F25: water clock, constant-head and falling-head; graph of volume out against time (13, 29, 50 percent at 25, 50, 75 percent volume).
- D10-F26: noon shadow lengths on a level plate through the year.

## 17. Cross-references, substitutions and sources

Cross-references: D10 ch 1 (safety), ch 2 (mass and water density), ch 3 (temperature for expansion corrections), ch 5 (uncertainty and records), ch 8 (volumetric analysis), ch 10 (weather and field instruments); A07 ch 1 (error), ch 2 (arithmetic), ch 4 (units and standards), ch 5 (surveying and levelling); A04 (glass and metals); A05 (mechanism); A06 (ladders and building); A08 (trade); D01 (clock parts); D03 (dose measures); D05 ch 1 and ch 3 (guards, flatness, measuring tools). Substitutions: wire for thread; stone for bob; dry sand for wool; tin sheet for glass brim plate; ground steel pins for gauge blocks.

Sources and verification status. Read in the repository on 2026-12-05: `central-alberta-library/v07-c01-mathematics-measurement.md` (seconds pendulum 0.994 m, option A rebuild of the metre, keep a surviving ruler as master); `central-alberta-library/v07-c01-mathematics-measurement-pass3-addendum.md` section G (field protocol, amplitude figures, bob under 1/10 of the cord, 200 s for 100 cycles); `central-alberta-library/v07-c01-mathematics-measurement-pass4-addendum.md` section E6 (g and L for Edmonton, Red Deer and Calgary, which this chapter's script reproduces to the printed digits), the master-standards register form P3 and the note that Vol 9 ch 2 is not clock-making. No web lookup was made for this chapter. Computed by `calc/ch04_calc.py`: Table 1, the amplitude and bob corrections, the length-to-clock-error table, flask volume, millilitre masses, meniscus errors, sag, tape, cosine and stack values, water-clock flow and the shadow lengths. Not verified: the international gravity formula and its coefficients (recalled), every expansion coefficient, E and density value, the Airy and Bessel coefficients, the standard gauge-block set pattern, Cd, viscosity change, the noon-to-noon variation, pulse range, and every procedure (untried). The flask example uses invented masses. No physical test, specialist review or print proof. Verification level: draft, calculation-checked.

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
