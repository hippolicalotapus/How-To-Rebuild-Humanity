# D10 Chapter 3. Temperature and heat measurement: thermometers, fixed points with altitude correction, and calorimetry

Volume D10, Advanced scientific instrumentation and research. Status: DONE (manuscript chapter, complete draft). Verification level: draft, calculation-checked, source-read only for the library notes named in section 20; no thermometer, calorimeter or fixed-point test has been done for this text. Scripts: `calc/ch03_calc.py` (output `calc/ch03_calc.out.txt`). Every procedure is untried and must be tested and corrected by the builder. Any number not computed by the script or traced to a named source is marked [UNVERIFIED].

## 1. Purpose and when to use this chapter

Use this chapter when a workshop, clinic, kitchen, dairy, forge or school needs a temperature it can trust, or a measured quantity of heat. It lets you:

1. build a thermometer from glass, a safe liquid and a scale, or a cruder bimetal or air thermometer when glass is not available;
2. mark and check it against the two fixed points that every community can reach, melting ice and boiling water, with the boiling point corrected for local air pressure and altitude;
3. find a mid-scale error by mixing, and keep a correction table;
4. measure heat by calorimetry: the specific heat of a metal, the heat of melting ice, the water-equivalent of a vessel, and the fuel needed to heat water;
5. record thermometer checks so that a drifting instrument is noticed.

Temperature work supports sterilising and boiling-time records (D03, A03 ch 2), pasteurising and food drying (A02), heat treatment of steel (D01, D05 ch 3 for thermal growth), glass and ceramic annealing (A04), seed storage (D06), and the weighing corrections in D10 ch 2 (water density depends on temperature). It does not set clinical thresholds: fever, hypothermia and burns go to A03 and A01.

Read D10 ch 1 (laboratory safety) and ch 2 (mass and weighing) first. Ch 2 supplies the balance used for calorimetry.

## 2. Warnings first

1. **Never put mercury in a thermometer, a gauge or any instrument you build.** Mercury vapour poisons, a spill cannot be cleaned from floor cracks, and broken glass spreads it. If a salvaged mercury thermometer breaks: ventilate the room and keep children and animals out; pick up beads with stiff paper or a card, never a broom or vacuum; seal the beads and the glass in a lidded jar of water, label it and store it outdoors away from the house; wash hands; never heat, burn or pour it down a drain. Get toxicology advice from D02 and A03 if a person swallowed a bulb's contents or breathed vapour in a closed room. Where a salvaged mercury thermometer is the only reference you have, keep it intact in a rigid tube and use it only as a reference, never in boiling water or ovens.
2. **Boiling water, steam and hot oil scald.** Steam at 100 C carries about 13 times the heat of the same mass of water cooling by 40 C (section 12, example D, 2257 J/g compared with 167 J/g [UNVERIFIED constants]). Keep the face and forearms away from the pot mouth; lift lids away from you; use a pot with a handle and a stable stand; never carry a pot of hot water through a doorway with children near. First aid for scalds is cited, not repeated: cool the burn with clean cool running water for a long period (A01 ch 4, A03).
3. **Glass thermometers shatter when heated or cooled quickly, and when forced.** Plunging a cold thermometer into boiling water can crack the bulb. Warm it in stages (section 7). Never twist a thermometer into a stopper without wrapping the glass in cloth, lubricating the hole and holding the glass close to the stopper (D10 ch 1 glass rules). A broken bulb is a cut hazard.
4. **Use only safe liquids in a home-made thermometer.** Coloured water mixed with salt, or a vegetable oil or a drinking-grade spirit that you can handle safely. Methanol, denatured spirit of unknown content, petrol, paraffin, and any solvent are flammable or poisonous; never use them. Ethanol is flammable: do not fill or seal a thermometer near a flame, and do not heat a thermometer containing ethanol directly in a fire (a burst bulb sprays burning liquid).
5. **Sealing glass with a flame is hot work.** Wear eye protection, tie back hair, keep a bucket of water and a damp cloth on the bench, and read D10 ch 1 and A04's glass chapter before drawing or sealing a tube. Cold glass cracks under heat; heat gently and anneal.
6. **Ice, salt and cold burns.** Salt and ice mixtures near minus 15 to minus 20 C can freeze skin that touches the metal vessel. Wear gloves; do not hold a cold metal vessel in bare hands for long.
7. **Heating a sealed vessel makes a bomb.** A closed flask, can or jar of water, or a thermometer-bulb cavity with air in it, can burst when heated. Never heat a sealed container; always vent. A gas (air) thermometer is a sealed system by design: use it only in a water bath below 100 C, behind a guard, and never in a naked flame.
8. **Dose and clinical decisions.** Do not use a home-made thermometer to decide a medicine dose or to judge a patient's fever until it has passed the tests in section 14 and the result is cross-checked with D03 and A03 guidance. A reading is a number with a stated error, nothing more.
9. **Cold winters.** Vessels that hold liquid water crack when it freezes (D10 ch 2). Drain calorimeters and thermometer baths before a frost.

## 3. Principles

1. **Temperature is not heat.** Temperature says how hot a body is; heat is the energy that moves between bodies of different temperature. A bucket of warm water holds far more heat than a hot coal. A thermometer measures temperature by letting a small body (the bulb) come to the temperature of the thing it touches, so it must be small compared with that thing and be left in long enough.
2. **A thermometer reads its own temperature.** The bulb gives the temperature of the bulb. If the bulb is not in good thermal contact, if the liquid is not stirred, or if the stem sticks out into cold air (section 8), the reading is wrong in a way the scale cannot show.
3. **Most substances expand when heated, by a fixed small fraction per degree.** This is the basis of liquid-in-glass thermometers (liquid expands more than glass), bimetal strips (two metals expand unequally and bend) and gas thermometers (a fixed volume of gas rises in pressure in proportion to its absolute temperature).
4. **A scale needs two fixed points.** Melting pure ice and boiling pure water are the two reproducible temperatures everyone can reach. The ice point is almost unaffected by weather; the boiling point falls with the air pressure, about 1 C per 300 m of altitude (section 6) and about 0.03 C per hectopascal of weather change near central Alberta pressure.
5. **Energy bookkeeping.** In an insulated mixture, heat lost by the hot parts equals heat gained by the cold parts. With water as the common reference (specific heat about 4.18 J per gram per degree [UNVERIFIED value]), any substance's specific heat, any latent heat, and any fuel cost can be found from masses and temperatures alone, using the balance from ch 2.
6. **Resolution is not accuracy.** A scale divided in tenths of a degree is no better than the two fixed points and the straightness of the bore behind it. State the uncertainty with every reading (D10 ch 5).

## 4. Prerequisites and materials

Prerequisites. D10 ch 1 and ch 2; A07 ch 1 (fair tests, repeat readings, error), A07 ch 4 (units: Celsius and Fahrenheit, the metre and the kilogram) and A07 ch 7 (heat, expansion and gases); a clock or a second-counting pendulum (ch 4); a barometer if you have one (D10 ch 10 for making one); and the glass-working skills in A04.

Materials, with quantities, for one thermometer and one calorimeter:

| Item | Quantity | Notes and substitutions |
|---|---|---|
| Thin-walled glass tube, bore 1.0 to 1.2 mm | 300 mm | Salvage from old thermometers, medicine droppers, or draw from soft glass (A04). A uniform bore matters more than the exact size. |
| Glass bulb, about 2 mL | 1 | Blown on the tube end; thin glass responds faster. Substitute a short tube closed with a drop of molten glass for a lower-quality bulb. |
| Safe working liquid | about 3 mL | Coloured water with a trace of salt (for 0 to 100 C use); vegetable oil; drinking-grade spirit (flammable); see warning 4. |
| Wooden or bone scale plate | 1, about 250 mm | A strip with a groove for the tube; or a paper scale glued and varnished. |
| Wax, resin or cement | small | Seals the open end; check it does not touch the liquid. |
| Ice from clean water | 500 g | Crushed fine so it packs around the bulb. |
| Pot, stand, heat source | 1 | For the boiling point; a lid with a hole and a cork or clay plug for the thermometer. |
| Calorimeter | 1 | A thin metal cup of 300 to 500 mL inside a larger cup with a gap of dry wool, felt, dry sawdust or straw; a lid of wood or cork with two holes (thermometer and stirrer). |
| Stirrer | 1 | A wire loop, never the thermometer. |
| Balance and weights | from ch 2 | Reading to 0.1 g for the small examples, 1 g for large quantities. |
| Metal sample | 100 to 300 g | A clean piece of iron, copper, brass or lead (lead only sealed in a cloth bag, D10 ch 1 and ch 2 warning 3). |
| Clock | 1 | Seconds resolution; ch 4. |

Units: degree Celsius (C), kelvin (K, with 0 C = 273.15 K), degree Fahrenheit (F), joule (J), kilojoule (kJ), gram (g), hectopascal (hPa), millimetre (mm), metre (m). Conversion: F = C x 9/5 + 32. Examples: minus 40 C = minus 40 F; 20 C = 68 F; 37 C = 98.6 F; 100 C = 212 F (script section 9). A temperature difference of 1 C equals a difference of 1 K.

## 5. Condition tiers

- **Standard**: a glass liquid-in-glass thermometer with a calibrated scale, a stirred ice bath, a boiling bath with the altitude correction applied, a mixture check and a calorimeter weighed on a balance reading to 0.1 g.
- **Resource-constrained**: a thermometer built from salvaged tube and a coloured liquid, marked at ice and at boiling (corrected), with a hand-checked mid point; calorimetry with a metal cup in a box of dry wool; balance readings to 1 g.
- **Emergency**: a bimetal strip pointer thermometer (section 10.2) or a coarse air-expansion thermometer (section 10.3), marked at ice and at boiling; no better than 2 to 3 C, and useful mainly for keeping a process steady (a hot water bath, a drying room), not for absolute values.
- **Last resort**: fixed points alone. Ice-water is 0 C. Rolling water at your altitude boils at the temperature in Table 1. Warm baths made by mixing ice water and boiling water in chosen ratios (section 9) give mid temperatures within a few degrees without any thermometer, using masses on a balance or equal-sized scoops.

## 6. Fixed points: ice, boiling water and altitude

**Ice point.** Pure water and pure ice together, in a vessel with a thin film of liquid and stirred, stay at 0 C. Use crushed ice made from clean water (distilled, rain or snow-melt are best), packed in a pot with just enough cold water to fill the gaps. The effect of air pressure on the ice point is very small, about minus 0.0075 C for a 1000 hPa rise [UNVERIFIED], and can be ignored at the bench. Salty or impure water gives a lower reading; water from a salty or hard source should not be used for a reference bath. Never use ice from a drink that contains sugar or salt.

**Boiling point and pressure.** Water boils when its vapour pressure equals the surrounding pressure. Lower air pressure at higher altitude gives a lower boiling point. The script computes:

- pressure with altitude from the standard-atmosphere form p = 101325 x (1 minus 2.25577 x 10^-5 h)^5.25588 pascals, h in metres;
- boiling point from the Antoine equation for water, log10(p in mmHg) = 8.07131 minus 1730.63 / (233.426 + T), solved for T. The constants and the standard-atmosphere formula are recalled by the author and were not checked against a source in this run [UNVERIFIED]; the script's check that the equation returns 100.00 C at 101325 Pa passed.

Table 1. Boiling point of water against altitude (calc/ch03_calc.out.txt, section 1):

| Altitude (m) | Pressure (hPa) | Boiling point (C) | Rule 100 minus h/300 (C) |
|---|---|---|---|
| 0 | 1013.2 | 100.00 | 100.00 |
| 600 | 943.2 | 98.01 | 98.00 |
| 668 (Edmonton) | 935.5 | 97.79 | 97.77 |
| 750 | 926.3 | 97.51 | 97.50 |
| 855 (Red Deer) | 914.7 | 97.17 | 97.15 |
| 900 | 909.7 | 97.02 | 97.00 |
| 1045 (Calgary) | 893.9 | 96.54 | 96.52 |
| 1500 | 845.6 | 95.02 | 95.00 |
| 2000 | 795.0 | 93.36 | 93.33 |

The central Alberta library's rule of thumb, boiling point equals 100 minus (altitude in metres)/300, agrees with the computation to 0.03 C over this range (it gives Edmonton 97.8 C, Red Deer 97.2 C and Calgary 96.5 C in `central-alberta-library/v07-c01-mathematics-measurement-pass4-addendum.md`, section E6, where it is labelled with a tolerance of 0.3 C). So at 750 m the fixed point is 97.5 C, not 100.

**Weather.** Air pressure varies with weather by tens of hectopascals. Near 920 hPa the computed slope is 0.0298 C per hPa; a 20 hPa weather swing (900 to 920, or 920 to 940 hPa) shifts the boiling point by 0.60 C (script, section 1: 96.72, 97.33 and 97.92 C at 900, 920 and 940 hPa). If you own a barometer, read it on the day and use the Antoine form or a table; if not, accept an uncertainty of about 0.6 C on the boiling point, on top of the thermometer's own error, and say so in the log.

**What the altitude rule is not.** The boiling point falls with altitude; it is never a rule for drinking-water safety. Safe-water boiling times in the library and in agency pages are time rules, not temperature rules: a rolling boil is the signal, and the library's water chapter and the cached EPA rule (1 minute, 3 minutes at altitude) govern, with the conflict about the altitude threshold in the source cache noted there. The same applies to canning times (A02), which are not computed here.

**Purity.** Dissolved salt or sugar raises the boiling point; a bath made from seawater, brine or a sweet liquid is not a fixed point. Use clean fresh water, bring it to a rolling boil and hold the bulb in the steam just above the surface, or in the water not touching the pot bottom, not both at once (section 7, step 6).

**Triple-point and other fixed points.** The triple point of pure water is 0.01 C [UNVERIFIED value from the author's memory]. A salt-ice mixture reaches about minus 21 C at a salt fraction of about 23 percent by mass at its best (the eutectic; script section 8, [UNVERIFIED]); in practice minus 15 to minus 20 C is reached. These are not used as calibration points here because the composition is hard to control, but they are a cheap way to get a cold test bath.

## 7. Method in one page

1. Build or select the thermometer (section 10). Choose bulb and bore for a scale of about 2 mm per degree (script section 3).
2. Warm the thermometer slowly: hold it in air, then in cool water, then in warm water, before the boiling bath (warning 3).
3. Make the ice bath: crushed clean ice in a pot, just enough water to fill gaps, stirred gently. Put in the bulb with 5 cm or more of the stem submerged for a full-immersion type. Wait 3 to 5 minutes. Stir. Read and mark the ice point when two readings 1 minute apart agree.
4. Record the barometer or the estimated pressure and compute the boiling point (Table 1).
5. Make the boiling bath: clean water, rolling boil. Support the thermometer so the bulb is 2 to 3 cm above the water surface in the steam and not touching the pot (steam is at the water's temperature, free of the superheat that bottom water can have), or immersed in the water without touching the pot bottom. Wait for the reading to hold constant for 1 minute. Mark that position as the computed boiling point, not as 100.
6. Divide the distance between the two marks into equal parts with a ruler or dividers (section 11) and number the scale. Extend below ice and above boiling by equal steps only if the bore is uniform (section 11).
7. Check mid-scale by mixing (section 9) and at body-warm water against another thermometer if available. Write the corrections in the log (section 15).
8. Use it with the rules in section 8: bulb immersed to the mark, stirred bath, wait for the time constant, read at eye level with no parallax.

## 8. Using a thermometer well

**Immersion.** Liquid-in-glass thermometers are calibrated either to full immersion (liquid thread entirely in the bath) or to a stated immersion depth. A thermometer marked at ice and boiling with the stem mostly in air reads low in a hot bath, because the exposed liquid is cooler than the bath. The emergent-stem correction is approximately

correction = alpha x n x (T bath minus T stem),

where n is the number of scale degrees of the liquid thread outside the bath, T stem its mean temperature and alpha the apparent expansion per degree of the liquid in glass. For an alcohol-like liquid alpha is about 0.001 per degree [UNVERIFIED]. Worked example: a 70 C bath, 40 degrees of thread exposed, stem at 20 C, gives 0.001 x 40 x 50 = 2.0 C to add (script section 3). That is as large as the whole error budget of a careful thermometer; either immerse to the scale mark or apply the correction.

**Response time.** A thin glass bulb in a stirred liquid approaches the bath temperature exponentially. If the time constant is tau (10 to 30 seconds is a plausible value for a small bulb in a stirred liquid [UNVERIFIED]), waiting five time constants leaves 0.67 percent of the original difference (script section 3: exp(minus 5) = 0.0067). So wait 50 to 150 seconds; stir; time it with the clock. Measure tau for your own thermometer: plunge it from room temperature into a stirred bath and note the time to cover 63 percent of the step.

**Parallax and reading.** Read with the eye level with the liquid top. With 2.0 mm per degree, a reading uncertainty of 0.5 mm is 0.25 C (script). Use a lens or a mirror behind the scale to reduce parallax.

**Contact and stirring.** Do not let the bulb touch the pot walls, the pot bottom or the flame side; do not read in a draught; stir the bath, not the thermometer. In a calorimeter put the bulb midway in the liquid.

**Temperature of the thermometer and conduction.** A cold thermometer put in a small hot sample takes heat from it; if the sample is small, use a small bulb and correct for the heat taken (section 12).

**Hysteresis and zero shift.** Fresh glass bulbs contract slowly for months after manufacture, so the ice point rises; check the ice point at least every 3 months, and always after a boiling-water test, which can displace the zero.

## 9. Mid-scale checks by mixing

Mixing equal masses of water at known temperatures gives a mean temperature that depends on no thermometer but the balance. Take 200 g of ice-water at 0 C and 200 g of boiling water at the local boiling point (97.5 C at 750 m, Table 1) into an insulated vessel: the ideal result is 48.76 C (script section 7). If the vessel has a water-equivalent of 10 g and starts at the ice temperature, the result drops to 47.57 C, which is why you measure or estimate the vessel's water-equivalent (section 12, example B) and correct for it. Use at least three mixtures: 1:1, 1:3 and 3:1 by mass. The mean temperature in each, computed as

T = (m1 T1 + m2 T2 + W Tv) / (m1 + m2 + W),

with W the water-equivalent of the vessel and Tv its starting temperature, gives test points at about 24 C, 49 C and 73 C. The differences between these predictions and your thermometer's readings are the mid-scale corrections. If the corrections vary by more than 1 C along the scale, the bore is not uniform; use the correction table instead of equal divisions.

A hot-and-cold mixing rule is also a thermometer-free way to run a bath: 1 part boiling to 2 parts cold clean water at 10 C gives about 40 C in a vessel with negligible heat loss (computation: (97.5 + 2 x 10)/3 = 39.2 C). Use it for rough work only and check with a thermometer.

## 10. Making thermometers

### 10.1 Liquid-in-glass thermometer

Design. The liquid thread moves a distance per degree of

s = V_bulb x beta_app / A_bore,

where V_bulb is the bulb volume, A_bore the bore cross-section and beta_app the apparent expansion per degree of the liquid in the glass (the liquid's expansion minus the glass's). With ethanol-like beta = 0.00109 per degree [UNVERIFIED] and glass volume expansion 0.00002 per degree [UNVERIFIED], beta_app is 0.00107 per degree. Script section 3 gives:

| Bulb (mL) | Bore (mm) | Column movement (mm per C) | Stem needed for 100 C (mm) |
|---|---|---|---|
| 2.0 | 0.5 | 10.9 | 1090 |
| 2.0 | 1.0 | 2.7 | 272 |
| 5.0 | 1.0 | 6.8 | 681 |
| 1.0 | 0.3 | 15.1 | 1514 |

For a 2 mL bulb and 200 mm of stem for 100 C, the bore area needed is 1.07 mm2, a diameter of 1.17 mm. Water as a filling has an unusable expansion near 4 C and is poor below 10 C; use it only in a range of 10 to 100 C. Oil or spirit works to a lower temperature but oil is slow, viscous when cold and the thread breaks. Mercury is excluded (warning 1).

Steps (to be tried and corrected):

1. Select a clean tube with a uniform bore. Test uniformity: draw in a short mercury-free thread of coloured water about 20 mm long and measure its length at several points along the tube; it should stay within 2 percent. If not, use the tube only for a coarse thermometer.
2. Blow a bulb on one end, wearing eye protection (A04 glass chapter). Anneal by letting it cool in a flame-smoked tray, away from draughts.
3. Fill the bulb with the working liquid by warming the bulb gently and cooling it with the tube open end in the liquid, so the liquid is drawn in. Remove bubbles by tapping and by a few warm and cool cycles. Warm the bulb to above your highest working temperature so that the thread fills the stem; then seal or plug the open end with wax, resin or a glass bead while the liquid is warm, leaving a little air above the thread to allow expansion.
4. Fix the tube to a scale plate. Do not use sealed liquid in a closed tube that can reach a high temperature without a trapped air cushion; the liquid expansion would burst the tube.
5. Mark the ice and boiling points (section 7) and divide.

### 10.2 Bimetal strip thermometer

Bond or rivet a steel strip and a brass strip along their length (A04, D01 for riveting). When warmed, brass (expansion about 19 x 10^-6 per degree [UNVERIFIED]) expands more than steel (about 12 x 10^-6 per degree [UNVERIFIED]) and the strip bends toward the steel side. A simplified formula for equal layers is curvature = 1.5 x (a1 minus a2) x dT / t, with total thickness t; the free-end deflection is curvature x L^2 / 2. Script section 4: a strip 100 mm long and 1.0 mm thick moves its tip 2.63 mm for 50 C, or 0.053 mm per degree; a strip 150 mm long and 0.8 mm thick moves 7.38 mm for 50 C, or 0.148 mm per degree. A longer, thinner strip moves more. A pointer 10 times longer than the tip distance to the pivot magnifies this tenfold; add a spiral or a coil for more. Mark by the two fixed points; it is coarse (2 to 3 C), but robust and safe.

### 10.3 Air-expansion (constant-volume) thermometer

A fixed amount of air in a rigid bulb has a pressure proportional to absolute temperature: p = p0 x (T + 273.15) / 273.15, with p0 the pressure at the ice point. A bulb sealed at 0 C and 920 hPa rises to 987.4 hPa at 20 C, 1088.4 hPa at 50 C and 1256.8 hPa at 100 C (script section 5); the sensitivity is 3.37 hPa per degree, which is 34.3 mm of water per degree, readable on a water manometer. Connect the bulb by a thin tube to a U-tube of coloured water (never mercury); keep the tube volume small (a 5 percent dead space at 20 C reads a 100 C bath as about 96 C in the simple model of script section 5, [illustrative]). Do not heat the bulb above the manometer's range; a pressure of 1257 hPa means a water difference of 3.4 m, which is not practical, so use the air thermometer only up to about 50 C (1.7 m of water) unless you use a different gauge fluid. In practice it is used as a cheap warm-bath thermometer.

## 11. Scales, graduations and corrections

1. **Equal divisions.** Divide the distance between ice and boiling marks by dividers or a strip of paper folded into equal parts. Use a ruler from ch 4.
2. **Uniform bore test.** At mid-scale check with a mixing point (section 9). If the mid error exceeds 1 C, the bore varies; prepare a correction table by checking at every 10 C against a second thermometer or against mixing points.
3. **Stem and scale.** If the scale is paper, varnish it; cold, wet and steam loosen paper. Slide the scale along its groove for the zero adjustment rather than scratching the tube.
4. **Correction table.** For each calibration temperature, enter the reading and the true value; interpolate between entries (A07 ch 2 on interpolation). Keep it with the thermometer.
5. **Boiling point on the scale.** After the boiling test on a given day, mark the computed boiling point (Table 1, adjusted for barometer if available). At 750 m and 926 hPa the mark is 97.5 C. Script section 2 shows the effect of ignoring this: with the ice mark at 12.0 mm and the observed boiling mark at 187.0 mm, the scale is 1.7946 mm per degree; if the boiling mark is called 100 C instead of 97.51 C, the scale reads 2.49 C wrong at the top and 1.24 C wrong at mid-scale (true 48.76 C, read 50.00 C).

## 12. Calorimetry: measuring heat

The heat Q needed to change the temperature of mass m of a substance of specific heat c by dT is Q = m x c x dT. Water is the reference: about 4.18 J per gram per degree [UNVERIFIED value]. The latent heat of melting ice is about 334 J/g and the latent heat of boiling water about 2257 J/g [UNVERIFIED values, recalled]. A **water-equivalent** W of a vessel is the mass of water that would absorb the same heat per degree as the vessel: W = m_vessel x c_vessel / c_water.

Apparatus. The calorimeter: a thin metal cup in a larger vessel, separated by a dry air gap, wool, felt or dry straw, with a lid of cork or wood. Heat losses are small if the experiment is short; the principal error is heat leaking to the room, which is corrected below.

**Example A: specific heat of a metal.** A 250.0 g metal sample is heated in boiling water (about 98 C at altitude) and moved quickly to 300.0 g of water at 18.0 C in a calorimeter with water-equivalent 60.0 g. The final temperature is 23.6 C. Then

c = (m_water + W) x c_water x (T_final minus T_water) / (m_metal x (T_metal minus T_final)),

= (300 + 60) x 4.18 x 5.6 / (250 x 74.4) = 0.453 J/g/K (script section 6). Iron is commonly given as about 0.45 J/g/K [UNVERIFIED], so the example is consistent but the numbers are invented, not measured. A final-temperature error of 0.2 C changes the answer by 0.016 J/g/K, which is 4.1 percent of the 5.6 C rise (computed in the script); so use a rise of 5 C or more, a precise thermometer and stirring.

**Example B: water-equivalent of the calorimeter.** Put 200.0 g water at 16.0 C in the vessel. Add 200.0 g water at 60.0 C. Final temperature 36.8 C. Then

W = (m_hot x (T_hot minus T_final) minus m_cold x (T_final minus T_cold)) / (T_final minus T_cold) = (200 x 23.2 minus 200 x 20.8) / 20.8 = 23.1 g

(script section 6, illustrative numbers). Repeat three times and average; the result is sensitive to thermometer error (about 20 g per degree of final-temperature error, so 0.2 C moves W by about 4 g).

**Example C: latent heat of ice.** Add 100.0 g clean ice at 0 C, dried of surface water, to 400.0 g water at 40.0 C in a vessel of water-equivalent 20.0 g; the final temperature is 17.0 C (illustrative). Then

L = ((m_water + W) x c x (T_water minus T_final) minus m_ice x c x (T_final minus 0)) / m_ice = 333 J/g,

in agreement with 334 J/g (script section 6). The reading is sensitive to ice that carries a film of water; weigh the ice after taking it from the bath, and wipe with a dry cloth.

**Example D: steam.** 10 g of steam at 100 C that condenses and cools to 60 C releases 10 x 2257 + 10 x 4.18 x 40 = 22 570 + 1 672 = 24 242 J, against 1 672 J from 10 g of boiling water cooled to 60 C alone. The steam's condensation heat alone is 13.5 times the cooling heat of the same mass of water over those 40 degrees. That is the mechanism of steam scalds.

**Example E: cooling correction.** A calorimeter at 40 C in a 20 C room, with a cooling constant k of 0.002 per second [illustrative], loses 2.26 C in 60 seconds (script). To correct: record the temperature every 30 seconds for 3 minutes before mixing (to find the drift), mix, then record every 30 seconds for 5 minutes after; draw the pre- and post-mix cooling lines on graph paper and extrapolate both back to the instant of mixing; the vertical gap is the corrected temperature step. Alternatively choose a starting temperature so the final temperature ends as far below room temperature as the initial water was above it (heat gained from the room cancels heat lost).

**Example F: fuel to heat water.** To bring 1.000 kg of water from 10 C to the local boiling point (97.5 C at 750 m) takes 1000 x 4.18 x 87.5 = 366 kJ; boiling off a further 100 g takes 100 x 2257 = 226 kJ (script). For wood at about 15 MJ/kg [UNVERIFIED] and 10 percent heat delivered to the pot [UNVERIFIED], reaching the boil takes about 244 g of wood. Use this to check stove efficiency: weigh the wood and the water, time the boil and compare with the computed minimum. Boiling for a set time in water sterilising (D03) is time-at-temperature; this chapter measures temperature and heat, not safe times.

**Heat from a flame or a coal.** For heat sources measure the rise of a known mass of water over a known time, in a vessel with a lid. Heat input rate in watts = m x c x dT/dt. The thermometer must reach equilibrium and the water must be stirred.

## 13. Steps for a measurement series

1. Prepare the log (section 15): date, location, altitude, pressure, thermometer name.
2. Weigh the vessel dry (ch 2). Weigh water or sample. Record all masses to the balance's resolution.
3. Let all parts reach the room temperature unless the method needs hot or cold parts. Record the room temperature.
4. Check the thermometer ice point before and after the series.
5. Do the mixing in the calorimeter with the lid closed, stirring gently; read at fixed time intervals.
6. Compute with the formulas in section 12, using the masses and the corrected temperatures. Keep one extra digit during the calculation and round at the end to the quantity's uncertainty.
7. Repeat three times. If the three results differ by more than the estimated uncertainty, find the cause (section 16) before averaging.
8. Pack away: drain water, dry vessels, store thermometer upright or flat in a rigid case.

## 14. Inspection and tests

1. **Ice point.** Reading in a well-stirred ice bath is 0.0 C within the scale resolution.
2. **Boiling point.** Reading agrees with the computed boiling point (Table 1 adjusted for barometer) within 0.5 C. Weather uncertainty alone is 0.6 C for a 20 hPa swing, so do not chase differences below that without a barometer.
3. **Mixing test.** Three mixtures within 1 C of prediction (section 9).
4. **Repeatability.** Three readings of a stirred bath, taken 1 minute apart, agree to 0.2 C.
5. **Response.** After plunging into a stirred bath at 40 C or more different from air, the reading is within 1 C of the final value after 2 minutes.
6. **Stem check.** Compare readings with the stem fully immersed and with the stem half out; a difference larger than 1 C means apply the emergent stem correction (section 8).
7. **Thread check.** Warm the bulb in the hand and let the thread rise; the thread must not break or leave droplets behind; if it breaks, warm gently to rejoin, then replace the liquid if it recurs.
8. **Cross-check.** Compare with another thermometer in the same bath. Differences above 1 C: check both against ice and mixture, and suspect the one that failed its zero.

## 15. Thermometer log and correction table (print and copy)

| Date | Thermometer | Altitude / pressure | Ice point reading (C) | Boiling reading / computed (C) | Mixture check (C) | Corrections | Initials |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Keep a sheet per thermometer. Note the date of manufacture, liquid, bulb size and who made it. Record the zero drift over months. A thermometer whose ice point has moved by more than 1 C in a year is replaced or re-marked.

## 16. Failure modes and troubleshooting

| Symptom | Likely cause | Remedy |
|---|---|---|
| Ice point reads high | Bulb contracted after boiling, or ice bath too warm, or impure ice | Wait; re-test after 24 hours; use cleaner water; pack with more ice. |
| Boiling reads 2 to 3 C low | The scale was marked as 100 C at altitude, or the bulb is in poorly mixed steam | Use Table 1 and check barometer; hold the bulb in the rolling water or immediately above it. |
| Reading rises slowly | Bulb thick or large, bath not stirred | Stir; use thin glass; wait five time constants. |
| Thread breaks | Gas in the tube, liquid cold, rapid cooling | Warm slowly; refill; add a small air cushion. |
| Liquid in the stem after cooling is wrong | Droplets left on tube wall | Use clean, dry glass; avoid oils that wet the glass unless the filling is oil. |
| Mid-scale error up to 2 C | Non-uniform bore | Correction table. |
| Reading wrong only in hot baths | Stem exposed | Immerse to the mark or correct (section 8). |
| Calorimetry result 5 to 10 percent off | Heat loss, vessel water-equivalent unknown, wet metal sample, temperature rise too small | Cooling correction, determine W, dry the sample, enlarge the rise. |
| Air thermometer reads low | Dead space in the tube, leak, partial water in the bulb | Reduce tube volume; test for leaks with soapy water; dry bulb. |
| Bimetal pointer sticks | Friction at the pivot | Lubricate with a trace of oil; lengthen the strip. |
| Ice bath will not stay at zero | Too little ice | Add ice; drain the extra water; keep stirring. |

## 17. Maintenance and environment

Keep thermometers in a rigid case, not loose in a drawer. Check the ice point every 3 months and after any boil test. Replace faded or damp paper scales. Do not leave a thermometer in sunlight in a closed room or vehicle, where it may exceed its range. Dry calorimeter wool fully to prevent rust and mould. Heating 1 kg of water to boil at 750 m takes 366 kJ (about 240 g of wood at the assumed, [UNVERIFIED], 10 percent efficiency). Boiling points in central Alberta fall between about 96.5 C (Calgary, 1045 m) and 98.0 C (600 m). Frost cracks sealed glass and water vessels. Do not discard broken glass or spirit where children and animals reach them (D10 ch 1 waste rules).

## 18. Quick reference

| Quantity | Value | Where |
|---|---|---|
| Ice point | 0 C | section 6 |
| Boiling point 600 m | 98.0 C | Table 1 |
| Boiling point 750 m | 97.5 C | Table 1 |
| Boiling point 900 m | 97.0 C | Table 1 |
| Boiling point 1045 m | 96.5 C | Table 1 |
| Rule of thumb | 100 minus h/300 C | section 6 |
| Weather effect near 920 hPa | 0.03 C per hPa (0.6 C per 20 hPa) | section 6 |
| Specific heat of water | about 4.18 J/g/K [UNVERIFIED] | section 12 |
| Latent heat of fusion of ice | about 334 J/g [UNVERIFIED] | section 12 |
| Latent heat of vaporisation | about 2257 J/g [UNVERIFIED] | section 12 |
| Emergent stem correction | alpha x n x (T bath minus T stem), alpha about 0.001 per C | section 8 |
| Waiting time | 5 time constants, about 1 to 3 minutes | section 8 |
| 1:1 ice-water and boiling water | about 48.8 C at 750 m (ideal) | section 9 |
| Air thermometer | 3.37 hPa per C, about 34 mm water per C | section 10.3 |
| Conversion | F = C x 9/5 + 32 | section 4 |

## 19. Figure list (for the illustrator)

- D10-F14: section through a liquid-in-glass thermometer: bulb, bore, thread, scale plate, ice mark and boiling mark; label the emergent stem.
- D10-F15: boiling point of water against altitude, with Edmonton, Red Deer and Calgary marked (data from Table 1).
- D10-F16: ice bath and boiling bath set-ups with the bulb position and the stirring wire.
- D10-F17: calorimeter in section: inner cup, air gap with wool, lid with two holes, stirrer, thermometer.
- D10-F18: cooling-correction graph, two lines extrapolated to the mixing time.
- D10-F19: bimetal strip, pointer and scale; air thermometer with a U-tube water gauge.

## 20. Cross-references, substitutions and sources

Cross-references: D10 ch 1 (safety, glass), ch 2 (balance, water density), ch 4 (clock, pendulum), ch 5 (uncertainty, notebook), ch 10 (barometer and weather); A07 ch 1 (error), ch 4 (units), ch 7 (heat); A01 ch 4 and A03 (burn first aid); A03 ch 1 and ch 2 (sterilising); A04 (glass, metals); D01 (heat treatment); D02 (chemical hazards); D03 (clinic records); D05 ch 3 (thermal growth and measuring shop temperature); A02 (canning times, not given here). Substitutions: thin-walled medicine droppers for tube; salvaged thermometers for a reference (keep intact); coloured spirit by a safer oil if ethanol is a hazard; a wooden box with dry wool for a calorimeter jacket.

Sources and verification status. Read on 2026-12-05 from the repository: `central-alberta-library/v07-c01-mathematics-measurement-pass4-addendum.md` (section E6: boiling point of water, central Alberta, 100 minus h/300 C, tolerance 0.3 C; Edmonton, Red Deer, Calgary values) and `central-alberta-library/v07-c01-mathematics-measurement.md` (fixed points, 1 C per 300 m); `registers/SOURCE-CACHE.md` (EPA emergency-disinfection page entry, with the altitude-unit conflict recorded by task T6). One web search, "water boiling point vs pressure table kPa", returned only course-note and steam-table excerpts and nothing used; no value in this chapter was verified by it. Computed by `calc/ch03_calc.py`: Table 1, the mixing results (48.76 and 47.57 C), the calorimetry examples (c 0.453, W 23.1, L 333, fuel 366 kJ), thermometer design (section 10.1), bimetal and air-thermometer values. Not verified: the Antoine constants and standard-atmosphere form (recalled; the 100.00 C check passed), every material constant (specific heats, latent heats, expansion coefficients, the ice-point pressure effect, the triple point, the salt eutectic), the time constant of a small bulb, the wood heat content and stove efficiency, every procedure in sections 7 to 13 (untried), the uniformity of any bore, and the cooling constant (illustrative). No physical test, specialist review or print proof. Verification level: draft, calculation-checked.

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
