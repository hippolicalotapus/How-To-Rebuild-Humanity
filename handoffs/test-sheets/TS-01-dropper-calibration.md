# TS-01 Dropper calibration (drops per mL)

**Purpose.** Measure how many drops of your dropper make 1 mL, so that "drops per litre" doses can be converted into a real volume. The chapters assume 1 drop = 0.05 mL (20 drops per mL): Vol01 line 668 ("1 drop is about 0.05 mL"), review/calc/water003_checks.py (DROP_ML = 0.05, "assumed, NOT measured"), A10 Ch4 supplement s.6.1 (Table, dose by drop size), A03 disinfectant chapter s.8.4. Sources disagree on the volume of "2 drops": CDC 0.1 mL, Health Canada 0.2 mL (B11 Ch1 s.7 table; X4 could not fetch the pages, so unverified). This test tells you which applies to *your* dropper.

**Time.** 15 minutes. **Cost.** Nothing.

## Materials
- The dropper you would really use (bleach bottle nozzle, medicine dropper, eyedropper, straw with a finger over the end).
- A measured 5 mL: a medicine syringe or measuring spoon marked 5 mL. If you only have a kitchen teaspoon, a level US teaspoon is 4.93 mL; use it and write that on the sheet.
- A small clear cup and water (plain tap water at room temperature; bleach drops differ slightly from water drops, so repeat once with the real bleach if you can do so safely outdoors with gloves).
- Pen, this sheet.

## Steps
1. Hold the dropper vertically at the same angle every time, about 2 cm above the cup. Squeeze at a steady pace, about one drop per second.
2. Count drops into a **dry** measuring spoon or syringe barrel until the water just reaches the 5 mL mark. Write the count. Do not count the first drop after a pause (it is often smaller).
3. Repeat 5 times. Compute the mean count and the drops per mL = mean count ÷ 5.
4. Repeat with a different squeeze speed (slow, then fast) once each. Note how much the count moves.
5. If you will use bleach: repeat step 2 three times with the actual bleach, outdoors or by an open window, gloves on, bottle away from face. Pour it out well diluted afterwards.
6. Compute the mL per drop = 5 ÷ mean count.

## Expected readings (what the chapters assume, and what other sources imply)
| Dropper | Count in 5 mL | mL per drop | Basis |
|---|---|---|---|
| Chapter assumption (20 drops/mL) | 100 | 0.050 | water003_checks.py; Vol01 line 668 |
| CDC "2 drops = 0.1 mL" | 100 | 0.050 | as cited in B11 Ch1 s.7; not re-read |
| Health Canada "2 drops = 0.2 mL" | 50 | 0.100 | as cited in B11 Ch1 s.7; not re-read |
| Typical medical dropper (reference range, not verified here) | 80-130 | 0.04-0.06 | none: measure yours |

A count much below 100 means each drop is bigger, so the chapters' "drops per litre" would **over**-dose at the same drop count; much above 100 would under-dose. The dose in mg/L = 2 drops × mL per drop × (mg per mL of the bleach) ÷ litres; for 5 % bleach (50 mg/mL) and 1 L that is 5.0 mg/L at 0.05 mL per drop (A10 Ch4 s.6.1).

## Results table (blank)
| Run | Dropper / liquid | Speed | Drops to 5 mL | Notes |
|---|---|---|---|---|
| 1 | | steady | | |
| 2 | | steady | | |
| 3 | | steady | | |
| 4 | | steady | | |
| 5 | | steady | | |
| 6 | | slow | | |
| 7 | | fast | | |
| 8-10 | bleach (outdoors) | steady | | |

Mean drops in 5 mL (steady runs): ______  Drops per mL: ______  mL per drop: ______
Does it match 20 drops per mL (within about 10 %)?  Yes / No. If no, the chapter's drop doses must be restated for this dropper: write the new drops per litre: ______

Tester name: ____________  Date: __________  Signature: ____________
Dropper description and where it will be kept: ______________________________


## Part B (added 2026-12-04 by X3): household spoon check
**Why.** The home oral rehydration recipe (6 level teaspoons of sugar and 1/2 level teaspoon of salt per litre; A03 Ch1 rehydration s.8.1, A01 Ch4 s.9.5; no governmental source, interim only) and the A03 Ch5 supplement (s.5.3, "a measuring teaspoon check") assume a 5 mL teaspoon. Household spoons vary; the books say the mark is the spoon. This part measures it. **Do not use the result to make or give a rehydration drink on the strength of this sheet;** it only tells you how far your spoon is from 5 mL.

**Materials.** The same graduated syringe or measured 5 mL container as Part A, a plain spoon, water, a pen or scratch tool.

**Steps.**
1. Fill the 5 mL measure with water to exactly 5.0 mL.
2. Pour it slowly into the spoon held level. Note whether it fills the bowl to the brim, to a level line, or overflows.
3. If it does not fit, pour the excess back and record how much stayed in the measure.
4. Repeat three times. Scratch or mark the level line on the spoon if one is clear.

**Expected reading.** A medical teaspoon holds 5.0 mL (A03 Ch5 s.5.3). Household cutlery spoons differ; the chapter gives no figure, so no expected value is stated beyond 5.0 mL for a measuring spoon. If your spoon holds V mL at the level mark, a recipe written for 5 mL scales by V / 5 (for example a 4 mL spoon holds 0.8 of the intended amount of sugar or salt by volume). Sugar and salt differ in bulk density, so this is a check of the spoon, not of the recipe.

| Run | Water that fits at the level mark (mL) | Over / under 5 mL (mL) |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |

Mean spoon volume V = ______ mL; V / 5 = ______.
Tester: ____________  Date: __________
