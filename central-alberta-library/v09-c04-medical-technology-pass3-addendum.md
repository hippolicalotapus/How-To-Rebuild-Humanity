# Vol 9, Ch 4: Medical Technology Restart
## Revision pass 3 (addendum to `book/v09-c04-medical-technology.md` and its pass-2 addendum)

*How To Rebuild Humanity: private book. Following the project's `-passN-addendum` convention, the main chapter (Pass 1 + Revision pass 1, about 12,000 words) and the pass-2 addendum (about 15,900 words) are left untouched and **nothing has been cut**. Where this addendum corrects earlier text, **the correction wins**. New sections are numbered **P3.x**; corrections are **C11-C16** (pass 2 used C1-C10). At final assembly: fold C1-C16 into their home sections, place P2.x and P3.x after section 9 in numerical order, and merge the three revision logs.*

**What this pass does.** (1) Corrects a real error in the blood-group "checkerboard" reading rule, understated bead-microscope magnifications, an ether-distance inconsistency between the main chapter and pass 2, the depyrogenation gap in the sterile-fluid advice, and three smaller points; (2) adds the material that makes the chapter usable **in a world full of old books and foreign instruments** (apothecary units, Latin abbreviations, Fahrenheit and Réaumur, pressure units); (3) adds antiseptic arithmetic (alcohol, chlorine, Dakin-type solutions) and a plain statement of what fumigation and "miasma" practices were worth; (4) adds a section on **how to test a remedy fairly with small numbers**, built on the real experiments of Paré, Lind, Semmelweis, Snow, Panum and Nightingale; (5) adds a "pre-1900 advice that kills" list for people who will inherit old medical books; (6) deepens microscopy (resolution, field size, bead-lens maths, lighting), thermometry (boiling point by elevation), urinalysis (grading, collection, combined findings), blood banking (forward and reverse typing, donor choice, the walking blood bank), sterility testing, minor-surgery cold anesthesia, ether complications, vaccine heat and freeze sensitivity, and deficiency-disease diagnosis; (7) adds salvage-equipment function tests, four new printable cards, a twelve-month apprenticeship syllabus, further common mistakes and an updated uncertainty register.

**Scope reminder (unchanged).** This chapter recovers long-established, historically documented practice. This pass adds **no** pathogen-culture protocols (the only organism ever suggested is the harmless indicator coccus of C3), no vaccine, antitoxin or toxin production steps, no manufacture of ether, chloroform or nitrous oxide, no weapon-relevant content and **no drug doses**. Where a dose is needed use the product label or Vol 3 Ch 3 section 1.1-1.4 (see C1 in the pass-2 addendum).

**Labels.** **[VERIFY]** = check against a printed reference when one is found. **[UNCERTAIN]** = best available figure, true range wide. Evidence grades A-D and X are as defined in the main chapter.

---

## Corrections to earlier text (read these first)

### C11. The blood-group "checkerboard" rule for group O and AB was wrong

**Fault.** Main chapter section 7.3, "Bootstrapping with no typed reference people", step 4, says: *"People whose cells are clumped by nobody's serum are group O or AB."* That is true of **group O only**. Group AB red cells carry both A and B markers and **are** clumped by the serum of group O, group A and group B people. The same step then says that those "whose own serum clumps nobody's cells are group AB", which is correct.

**Why it matters.** A community that follows the faulty sentence could call a real AB person "O" and later give that person's blood, or give them blood, on the strength of a false label. Errors in the **master label** spread to every later test.

**Corrected reading rules for the checkerboard** (every person's cells against every other person's serum; "clump" = agglutination):

| Group | Their **cells** are clumped by the serum of... | Their **serum** clumps the cells of... |
|---|---|---|
| **O** | nobody | A, B and AB people |
| **A** | O and B people | B and AB people |
| **B** | O and A people | A and AB people |
| **AB** | O, A and B people | nobody |

**Steps**

1. **Find the people whose cells nobody clumps.** These are **O** (only). If nobody qualifies, your panel has no group O person; add volunteers.
2. **Find the people whose own serum clumps nobody.** These are **AB** (only). AB is the rarest group in most populations, so a panel of 8-10 may have none; that is normal.
3. **The remaining people are A or B.** Take any two who clump each other's cells; call one **A** and the other **B**. The labels are arbitrary in a world with no reference, but **once chosen they are permanent** and must be written in the master register, on every serum vial and on every chart. Everyone else is then placed by which of those two they agree with.
4. **Cross-check** with the O people's serum: it must clump both your chosen A cells and your chosen B cells.
5. **Re-run the whole grid on a second sample** drawn on another day, read by a second person who has not seen the first result.

**Note.** If an outside reference surfaces later (a survivor's old blood-group card, a labelled hospital reagent), compare it with your private labels; if your A and B are swapped relative to the outside world, **do not relabel everyone**: write the translation on the register's first page, because relabelling mid-stream is how mix-ups occur.

### C12. Bead (Leeuwenhoek) microscope magnifications were understated

**Fault.** Main chapter section 5.5, table row "Single-bead (Leeuwenhoek) microscope", gives a 0.5-1 mm bead as "100-250x".

**What the optics say.** A glass ball lens of diameter *D* and refractive index *n* has an effective focal length *f = nD / (4(n - 1))*, measured from its centre. For ordinary glass (*n* about 1.5) this is **f = 0.75 D**. The magnification for a person reading at the usual 250 mm distance is about **250 / f (f in mm)**.

| Bead diameter | f (n = 1.5) | Theoretical magnification | Practical note |
|---|---|---|---|
| 2 mm | 1.5 mm | about 170x | Easy to make and use; bright, forgiving |
| 1 mm | 0.75 mm | about 330x | Needs a very close, steady specimen; image dimmer |
| 0.5 mm | 0.38 mm | about 670x (theoretical) | Specimen almost touches the bead; severe colour and shape errors; **not practical** |

The surviving original Leeuwenhoek instruments have been measured at roughly **50-275x** with a best resolution of about 1.3-1.4 micrometres **[UNCERTAIN]**, so the real-world ceiling is around **250-300x**, set by lens defects and brightness, not by the formula. **Revised rule of thumb: a 1-2 mm bead gives about 170-330x in theory and roughly 100-250x of usable image.** The main chapter's range stands as a **practical** figure but not as a theoretical one; a maker who uses the formula should not expect a 0.5 mm bead to give 670x of useful picture.

**Also (hand lens).** A simple magnifier of focal length *f* mm gives about 250/*f* times: a lens of 25 mm focal length gives about 10x; 12.5 mm gives about 20x.

### C13. Ether: how far from flame? (reconcile the main chapter with pass 2)

**Fault.** Pass-2 section P2.7.2 says "the main chapter says 3 m inside the room; treat 3 m as the minimum." The main chapter in fact says, in sections 4.3 and 4.4, **no open flame, stove, lantern, cautery or spark within the room, the passage or within 10 m.** There is no "3 m" rule in the main text.

**Correction.** **One rule only: no flame, hot stove, lantern, cautery, spark source or smoker in the room, the passage, or within 10 m of the operating place; more if the floor slopes toward the source** (the vapour runs downhill). Every earlier mention of a smaller distance is withdrawn.

### C14. Ether vapour test for fire hazard: do not use "a lit match to see if it is safe"

**A one-line safety add-on** to P2.7.2: **never test whether vapour is present by lighting a flame, striking a match, flicking a switch or using a static-prone cloth.** If you can smell ether strongly (sweet, pungent), assume the room is **not** safe for any ignition source; ventilate with every window and door open for at least 15-30 minutes, work on the floor level and the lowest point first, and wait for the smell to be gone.

### C15. Sterile fluid for injection: pyrogens survive ordinary dry heat as well as boiling

**Fault.** Pass-2 section P2.2.3 point 3 says to use "pressure-sterilized containers" and tubing for injection fluid. It does not say that **sterile is not the same as pyrogen-free**. Pyrogens (bacterial endotoxins) are fragments of dead bacterial cell walls: they survive boiling, steam at 121 °C and ordinary dry-heat **sterilizing** cycles (160-180 °C). Glass that is merely sterile can still make a patient shake and burn with fever when injected into a vein.

**Correction and honest limits.**

1. Historical practice (after Seibert, 1923) was to **rinse all glassware and tubing in freshly distilled water, never in tap or well water**, and to use fluids **within hours of distillation**, so that bacteria had no time to grow and shed endotoxin.
2. Dry-heat **depyrogenation** of heat-proof glass (not rubber, not plastic) needs far more heat than sterilization: laboratory practice is on the order of **250 °C for 30 minutes or longer** **[VERIFY]**. A domestic stove oven may not reach that; a wood-fired oven overshoots unpredictably; and heat-proof laboratory glass is required to survive it. **Do not use this figure for steel instruments (it ruins temper).**
3. Rubber tubing cannot be depyrogenated this way. Used tubing, once carrying contaminated fluid, may stay pyrogenic after boiling. Prefer **new or lightly used** tubing, kept for one purpose only, and **discard at the first reaction.**
4. **Grade: D** (intravenous fluid). Even with all this, an early-stage community should treat intravenous infusion as **a project for after a distillation apparatus, a depyrogenation oven and two trained people exist**, and use oral, rectal and subcutaneous routes meanwhile (P2.2.1).

### C16. Smaller corrections

| Where | Fault | Correction |
|---|---|---|
| Main 5.5 and 5.6 | Red blood cell "about 7 micrometres" is fine, but a hair is given as "60-100 micrometres" and then used as a ruler | Human hair thickness ranges widely (about 17-180 micrometres across people and even along one hair). **Use a red cell or a measured object, not a hair, for calibration**; a hair is a "size of the order of 50-100 micrometres" teaching comparison only |
| Main 6.1 | "Bile foam test" is described as a clue to bile pigments | Fine, but **foam also forms in protein-rich urine**; check foam colour (persistent yellow-green) and **look at the whites of the eyes** for jaundice |
| Pass 2 P2.9.2 | A water manometer for blood pressure would stand "1.6 m" high for 120 mmHg | Correct figure is **about 1.63 m** (120 mmHg x 13.6 = 1,632 mm of water); keep the warning, since such a column would be impractical |
| Pass 2 P2.1.5 | Sulfur melt indicator at "115 °C" | Elemental sulfur melts at **about 115 °C** (monoclinic form), but it can look as if it has melted slowly and darken on prolonged heat; read it as "fused clear" vs "powdery", and keep a reference tube from a cycle you know went right |
| Pass 1 section 5.2 | "A drop of oil can stand in for a coverslip on dried smears" | Only for **dried, fixed smears viewed with an oil-immersion lens**; wet mounts need a coverslip or the drop spreads and the lens is fouled |

---

## P3.1 Reading old books and foreign instruments: units, abbreviations and conversions

**Why this section exists.** Surviving medical, pharmacy and farming books come from many centuries and countries. Their units look familiar and are not. A dose or temperature misread by a factor of 2 or 10 kills people. **This section gives no doses.** It only lets you read what a book says. **Never act on a dose from an old book without comparing it against the product in your hand and Vol 3 Ch 3**; historical drugs were different in strength and purity (the "laudanum" of 1850 is not the "tincture of opium" of today).

### P3.1.1 Apothecary weight (old pharmacy books)

| Unit | Symbol (old) | Equals | Metric (approx.) |
|---|---|---|---|
| Grain | gr | 1/20 scruple | **64.8 mg** |
| Scruple | ℈ | 20 grains | **1.296 g** |
| Dram (drachm) | ℨ | 3 scruples = 60 grains | **3.888 g** |
| Ounce (apothecary / troy) | ℥ | 8 drams = 480 grains | **31.1 g** |
| Pound (apothecary / troy) | lb | 12 ounces | **373 g** |

**Danger.** The **avoirdupois** (everyday, shop) ounce is **28.35 g** and the shop pound 453.6 g; the apothecary ounce is 31.1 g. A book that says "ounce" without saying which can be wrong by about 10 percent; always check the context (a recipe for food: avoirdupois; a recipe for a drug: apothecary). **"gr" means grain, not gram.** Mixing the two is a **60-fold** error (1 gram = 15.4 grains).

### P3.1.2 Apothecary volume

| Unit | United States | British (imperial) |
|---|---|---|
| Minim | 0.0616 mL | 0.0592 mL |
| Fluid dram (60 minims) | 3.70 mL | 3.55 mL |
| Fluid ounce (8 fluid drams) | 29.57 mL | 28.41 mL |
| Pint | 473 mL (16 fl oz) | 568 mL (20 fl oz) |
| Gallon | 3.785 L | 4.546 L |

**Household "spoons" in old books.** A "teaspoonful" in an old book is about **1 fluid dram (about 4 mL)**; a "dessertspoonful" about 2 fluid drams (about 7-8 mL); a "tablespoonful" about half a fluid ounce (about 15 mL). The modern metric teaspoon is 5 mL. **Real household spoons vary from about 3 to 7 mL**, so a spoon is **never** a measuring instrument for a drug; use a marked syringe or measure (a 5 mL medicine spoon, an oral syringe). **Drops** (Latin *gutta*, "gtt") are not standard either: the same liquid gives from 15 to more than 60 drops per mL depending on the dropper; a "drop dose" is a rough guide **only**.

### P3.1.3 Temperature scales

| °F | °C | Comment |
|---|---|---|
| 95.0 | 35.0 | Low-temperature emergency threshold |
| 96 | 35.6 | |
| 97 | 36.1 | Lower end of normal |
| 98 | 36.7 | |
| 98.6 | 37.0 | The traditional "normal" |
| 99 | 37.2 | Upper end of normal |
| 100 | 37.8 | |
| 100.4 | 38.0 | **Fever begins** |
| 101 | 38.3 | |
| 102 | 38.9 | |
| 103 | 39.4 | |
| 104 | 40.0 | **High fever: emergency threshold** |
| 105 | 40.6 | Dangerous |
| 106 | 41.1 | Life-threatening |

**Formulas:** °C = (°F − 32) x 5/9; °F = °C x 9/5 + 32. **Réaumur** (°R, used in some old German, French and Russian texts) has water freezing at 0 and boiling at 80; **°C = °R x 1.25.** A book that says "temperature 28" with no unit and a sick person has probably used Réaumur (35 °C); check against context. **Old books quote the "fever heat" of the fever room, the bath and the pasteurized milk all in these scales**; put the unit in your own notes, always.

### P3.1.4 Pressure

| Unit | Equals |
|---|---|
| 1 psi (pound per square inch) | 6.895 kPa = 51.7 mmHg |
| 15 psi | 103.4 kPa = about 775 mmHg |
| 1 mmHg (also called 1 torr, nearly) | 0.1333 kPa |
| 120 mmHg and 80 mmHg (blood pressure) | 16.0 kPa and 10.7 kPa |
| 1 inch of mercury (inHg) | 25.4 mmHg = 3.386 kPa |
| 1 atmosphere | 760 mmHg = 101.3 kPa = 14.7 psi |
| 1 bar | 100 kPa = 14.5 psi |
| 1 mm of water | 0.0735 mmHg (water column is 13.6 times lighter than mercury) |

**Sterilizer gauges** may be in psi, kPa, bar or kg/cm² (1 kg/cm² = 14.2 psi = 98 kPa). **Gauge** (above air pressure) and **absolute** pressure differ by about 1 atmosphere; the sterilizer rules in C4 use **gauge** pressure.

### P3.1.5 Other conversions that occur in medical books

| Quantity | Conversion |
|---|---|
| Glucose | **mg/dL = mmol/L x 18** (so 5.5 mmol/L is about 100 mg/dL) |
| Haemoglobin | g/dL x 10 = g/L (12.5 g/dL = 125 g/L) |
| Length (microscopy) | 1 mm = 1,000 micrometres (µm); 1 µm = 1,000 nanometres; old books write "micron" for µm and "µ" alone |
| Weight | 1 kg = 2.205 lb; 1 lb = 454 g; 1 stone = 14 lb = 6.35 kg |
| Height | 1 inch = 2.54 cm; 1 foot = 30.5 cm |
| Percent strength of a solution | 1 percent weight/volume = 10 g per litre (10 mg per mL) |
| Parts per million | 1 ppm = 1 mg per litre (for water solutions); 0.05 percent = 500 ppm; 0.5 percent = 5,000 ppm |

### P3.1.6 Latin abbreviations (so you can read old and salvaged prescriptions)

| Abbreviation | Meaning | Warning |
|---|---|---|
| Rx (℞) | "Take" (start of a recipe) | |
| o.d. / q.d. | once daily | **"o.d." can also mean the right eye**; confusion has caused harm |
| b.i.d. / b.d. | twice daily | |
| t.i.d. / t.d.s. | three times daily | |
| q.i.d. / q.d.s. | four times daily | |
| q.4h., q.6h., q.8h. | every 4, 6, 8 hours | |
| h.s. | at bedtime | Sometimes misread as "half-strength" |
| a.c. / p.c. | before / after meals | |
| p.r.n. | when required | **No limit is stated**: always add a maximum yourself |
| stat | at once | |
| p.o. / per os | by mouth | |
| p.r. | by rectum | |
| i.m. / i.v. / s.c. (s.q.) | into muscle / vein / under the skin | **Never inject a product not labelled for that route** |
| aq. / aq. dest. | water / distilled water | |
| q.s. | a sufficient quantity | |
| ad | up to (a stated volume) | |
| m.ft. | mix and make | |
| Sig. / S. | write on the label | |
| mg, µg (mcg) | milligram, microgram | **"µg" is easily misread as "mg"**: a 1,000-fold error. Write "microgram" in full on your own labels |
| U | units | **Can be mistaken for "0"**: write "units" in full |

**The rule for your own writing.** Write **units in full** (mg, mL, units, microgram, grams), **leading zero before a decimal** (0.5, not .5), **no trailing zero** (5 mg, not 5.0 mg), and never use a bare "o.d." (see section 9.7 in the main chapter).

---

## P3.2 Antiseptic arithmetic and what fumigation was worth

The main chapter says what to use. This section tells you **how much to make**, and what **not** to do with chemistry and smoke.

### P3.2.1 The dilution rule

For any dilution: **(strength of stock) x (volume of stock) = (strength wanted) x (final volume).** Rearranged: **stock volume = (strength wanted x final volume) / strength of stock.** Add stock to a **measured** container first, then add water **up to the mark** (do not simply add a calculated volume of water: liquids can shrink when mixed).

### P3.2.2 Alcohol (ethanol or isopropyl)

**What kills best.** Alcohol-water mixtures kill many bacteria and enveloped viruses best at about **60-80 percent by volume** (70 percent is the classic figure). Water is needed to penetrate; **very strong alcohol (above about 90 percent) and weak alcohol (below about 50 percent) both work worse**. Neither kills bacterial spores.

| To make | From stock | Stock volume per 100 mL final | Then |
|---|---|---|---|
| 70 percent | 95 percent | **73.7 mL** | add water to the 100 mL mark |
| 70 percent | 90 percent | 77.8 mL | add water to 100 mL |
| 70 percent | 80 percent | 87.5 mL | add water to 100 mL |
| 60 percent | 95 percent | 63.2 mL | add water to 100 mL |
| 70 percent | **40 percent (ordinary spirits: vodka, whisky)** | **impossible** | Spirits at 40 percent are **too weak to dilute upward**; use them as is only if nothing else exists (weak, **Grade C**), or concentrate by distillation (Vol 4 Ch 6) |

Worked example (checked): you want 1 litre of 70 percent from 90 percent stock. Stock needed = 0.70 x 1,000 / 0.90 = **778 mL**; put it in a litre bottle, top up with clean (boiled, cooled) water to 1 litre.

**Notes.**
- **"Proof"** varies: US proof = 2 x percent by volume (80 proof = 40 percent); old British proof was about 1.75 x percent. Always read the **percent by volume**, not "proof", when you can.
- **Denatured alcohol** (methylated spirit, with added bitter or poisonous substances) is fine for skin and instruments, **never** for drinking; label the bottle in large letters.
- **Home-distilled spirits** can contain methanol (poison; blindness, death) and fusel oils. Use them externally if clean-smelling; **never** give for internal use without expert knowledge (Vol 4 Ch 6).
- **Hand rub.** The World Health Organization's published formulations (from the early 2000s) use ethanol at about 80 percent or isopropanol at about 75 percent, plus a small amount of glycerol (about 1.45 percent) to reduce drying, plus a trace of hydrogen peroxide to kill contaminating spores in the bottle, in distilled or boiled-and-cooled water **[VERIFY quantities]**. A community can use **70 percent alcohol with a little glycerol or vegetable oil (about 1-2 percent)** as a skin rub **only on hands that are visibly clean**; alcohol does not work through dirt or blood.
- **Fire.** Alcohol burns invisibly; never fill a lamp or rub on hands near a flame; let it dry.

### P3.2.3 Chlorine solutions (bleach and calcium hypochlorite)

Vol 3 Ch 1 gives the dilutions used in daily work. The arithmetic below lets you adapt to **any** stock strength you find, which is essential because bleach varies widely (about 2-12 percent) and **weakens with age, heat and light**.

| Stock | To make 0.5 percent (5,000 ppm; blood spills, soiled surfaces) | To make 0.05 percent (500 ppm; hands, clean surfaces, rinsing) |
|---|---|---|
| Liquid bleach **5 percent** | 100 mL + 900 mL water (**1 : 9**) | 10 mL + 990 mL water (**1 : 99**) |
| Liquid bleach **8 percent** | 62.5 mL per litre final | 6.25 mL per litre final |
| Liquid bleach **12 percent** | 41.7 mL per litre final | 4.2 mL per litre final |
| **Calcium hypochlorite (HTH, pool or bleaching powder) at about 70 percent** available chlorine | **7.1 g** per litre final | **0.71 g** per litre final |
| Bleaching powder (chlorinated lime, **about 25-35 percent** available chlorine, older stock lower) | About 14-20 g per litre final | About 1.4-2 g per litre final **[UNCERTAIN]** |

(For hypochlorite powder: grams per litre = (percent wanted x 10) / (percent available chlorine / 100): for 0.5 percent from 70 percent, 5 g / 0.70 = **7.14 g**.)

**Rules.** Dissolve powder in a little water first and pour in the rest; **fresh solutions daily**; keep covered, dark and cool; use plastic or glass, not metal (it corrodes); **never mix bleach with acids, vinegar, ammonia or urine** (it gives off poisonous chlorine and related gases). **Spore-killing** with chlorine needs stronger solutions and long contact (several thousand ppm for 10-30 minutes) and is used on surfaces, not skin.

**Dakin-type wound irrigation (history and practice).** In the First World War, **Henry Dakin** (a chemist) and **Alexis Carrel** (a surgeon) developed a method of **repeatedly washing deep infected war wounds through fine tubes** with a weak, neutralized hypochlorite solution (about 0.45-0.5 percent in the original Dakin solution, made from chlorinated lime and sodium carbonate, filtered and clear, adjusted so that it was close to neutral), with surgical cleaning of dead tissue. It cut the death and amputation rates of infected wounds before antibiotics and is still the model for **bleach irrigation** today. The modern rule: use **half-strength to quarter-strength (about 0.125-0.25 percent)** solution, **freshly made and buffered with a little sodium bicarbonate** (the exact buffer amount is **[VERIFY]**; Vol 3 Ch 1 gives the working dilution for your stock), keep it away from the eyes, and **stop if the skin turns white and sore**. **Grade B.** Strong bleach left on tissue damages healthy cells and slows healing; the benefit is in **mechanical washing and weak chlorine, not in strength.**

### P3.2.4 Iodine and alcohol for skin before a procedure (technique)

1. Wash visibly dirty skin with soap and water first. **Paint antiseptic from the centre outward in widening circles** (never back and forth), cover an area much larger than the planned cut, and **let it dry fully (about 1-2 minutes for alcohol; longer for iodine)** before cutting or injecting. A wet antiseptic is less effective and can irritate; alcohol still wet near cautery or flame can catch fire.
2. **Do not put strong antiseptics inside wounds, eyes, ears or mouths** (use plain saline or weak solutions).
3. **Two coats** of the same antiseptic, drying between, were standard before surgery.

### P3.2.5 Sunlight, fresh air and cleaning: what really cleans a room

- **Sunlight.** Arthur Downes and Thomas Blunt (England, 1877) showed that **sunlight kills bacteria in broth**, and later work traced the effect to **ultraviolet** light. Window glass blocks most UV, so a sunny window does less than a bright open-air spread. **Bedding, mattresses, and cloth dried in direct sun** are genuinely helped (UV and drying), though **spores and viruses in thick layers are not reliably killed**. **Grade B.**
- **Ventilation.** Open windows reduce concentrations of airborne droplets and are among the oldest effective infection controls.
- **Scrubbing with soap and hot water.** Removes most germs mechanically and is **more important than any spray.**
- **Floors, tables and walls:** damp wipe (never dry sweep in sick rooms); change cloths between rooms.

### P3.2.6 Fumigation and "miasma": a history lesson, **not** a method

For centuries doctors burned sulfur, juniper, vinegar or tar to "purify the air" because they believed disease came from bad smells (**miasma**). In the 19th century, rooms and ships were fumigated with burning sulfur (which makes **sulfur dioxide**), chlorine gas, and later with formaldehyde. The results were poor: surfaces in corners and under dirt stayed contaminated, and the fumes poisoned people and corroded metals.

**This book recommends none of them** for the following reasons.

1. **Sulfur dioxide is toxic and can kill in a closed space.** It burns the lungs and eyes. **Never** burn sulfur in a closed room, and never in a room where anyone sleeps.
2. **Chlorine gas** and formaldehyde are also hazardous and need specialist knowledge.
3. **Washing, sunlight, ventilation and fresh bleach solution** do the job better and without the poison.
4. A **smoky fire** in a sick room is irritating to lungs and eyes and is not a disinfectant.

The one defensible use of sulfur in this chapter is the **ointment on skin for scabies and fungus** (main chapter section 2.2), which is a different thing.

### P3.2.7 Lister's carbolic spray: a warning about fashion

Joseph Lister's **carbolic acid** methods (from 1867) reduced surgical infections, and his **spray**, which filled operating rooms with a carbolic mist from about 1871, was copied worldwide. By the late 1880s Lister **himself abandoned the spray**: it irritated the surgeons and patients and was not needed once **clean, sterile instruments, clean hands and aseptic technique** were used. The lesson for a rebuilding clinic is that **a visible, dramatic ritual can persist long after the real cause of success has been identified.** Keep asking: *which step is actually protecting the patient?* The records and trials in P3.4 are the tool.

---

## P3.3 Honey and sugar dressings: a practical protocol

The main chapter lists honey and sugar as Grade B wound dressings. This protocol turns the entry into a repeatable method.

**Evidence summary.** Honey is **acidic, very concentrated and produces a little hydrogen peroxide when diluted by wound fluid**; sugar is simply concentrated and pulls water out of bacteria and wound tissue. Both were used for centuries, studied in the 20th century (sugar in surgery; honey in burns and ulcers) and remain in use. The evidence is **moderate**, not strong; their value in a no-antibiotic world is **practical and cheap**. **Grade B for clean-up of foul wet wounds; C for deep infections** (no substitute for drainage).

### P3.3.1 What to use

| Material | Notes |
|---|---|
| **Honey** | Raw or lightly filtered honey from known, healthy colonies is used on wounds; **medical-grade (sterilized by gamma irradiation)** honey is made because raw honey can contain **spores of Clostridium** (including those that cause wound botulism and gas-gangrene types). **In a field setting, raw honey on a clean, open, irrigated wound has been used safely for centuries, but it is not sterile**; avoid on deep, puncture, dirty or closed wounds, and in anyone with a severely weakened immune system. **Never give honey by mouth to infants under 12 months.** |
| **Sugar** | Ordinary white sugar; **fine granulated**, kept dry and clean; slightly less messy than honey |
| **Sugar-honey paste** | About 2-3 parts granulated sugar to 1 part honey, stirred thick |
| **Sugar and petroleum jelly paste** | Modern wound-care tradition (Knutson, 1970s): sugar stirred into povidone-iodine paste or petroleum jelly. Keep only where salvaged iodine exists |

### P3.3.2 Steps

1. **Wash your hands; irrigate the wound** well with plenty of boiled and cooled water or weak salt water (P2.3 rung 1). **Cut away dead tissue** as taught in Vol 3 Ch 5.
2. **Dry the surrounding skin** and protect it with a thin film of petroleum jelly or fat.
3. **Apply a layer of honey or sugar paste about 3-5 mm thick** onto the wound and into its folds; **do not seal a deep pocket**: leave a way out for fluid.
4. **Cover with several layers of absorbent gauze or cloth**; honey and sugar draw a lot of fluid and will soak through.
5. **Change once or twice a day** at first (fluid is heavy), then every 1-2 days as the wound dries. **Rinse out the old dressing** gently with warm boiled water.
6. **Review** the wound at every change (smell, pus, redness line; P2.3).
7. **Stop** if the wound becomes **more painful, redder, hot, or has pus** that wasn't there, or if the patient develops fever: re-open, drain and escalate (P2.3 rungs 3-6).

**Common mistakes.** Using honey on a closed puncture wound; sealing a deep wound with honey and no drainage; leaving the dressing for 3 days with fluid pooled under it; using honey from diabetic or sick colonies or old fermented honey; using sugar contaminated with dirt; forgetting that **a sticky dressing ripped off dry tears new tissue** (soak it off).

### P3.3.3 Wound irrigation devices (cheap and effective)

| Device | How | Notes |
|---|---|---|
| **Plastic bottle with a pinhole cap** | Pierce the cap with a hot needle; squeeze to make a fine jet | Good for large, shallow wounds |
| **Syringe (20-60 mL, no needle)** | Push firmly: a stream at about 8 psi (7-8 psi was found best in studies: strong enough to dislodge dirt, weak enough not to drive it in) **[UNCERTAIN]** | Glass or plastic; sterilize between uses |
| **Gravity bag or enema bag from a height of about 60 cm** | Slow, gentle flow | For wounds that should not be squirted |
| **A cup of water poured from a height** | Low pressure; poor for ground-in dirt | Last resort |

**Volume.** Use **at least a few hundred mL, and for dirty wounds several litres**: the volume (pouring away the dirt) matters more than the fluid type.

### P3.3.4 Ambroise Paré and the egg yolk (a short, true story)

In 1537, at the siege of Turin, the young French army surgeon **Ambroise Paré** ran out of the boiling elder oil that surgeons believed was necessary to "neutralize the poison" of gunshot wounds. He made a gentle dressing of **egg yolk, oil of roses and turpentine**. The next morning, those men treated with the **mild dressing** were comfortable and had little fever, while those who had received boiling oil were feverish, swollen and in pain. Paré resolved "never again to burn so cruelly poor men wounded with gunshot." He is also remembered for reviving the **tying of arteries** (ligatures) in amputations instead of burning the stump.

**Why it is here.** It is the first recorded *accidental comparison* of two treatments in the same conditions, and it taught a medical world that **the gentle method can be better than the dramatic one.** The way to do it deliberately is in P3.4.

---

## P3.4 How to test a remedy fairly, with small numbers

A rebuilding community will be offered hundreds of remedies: some from old books, some from herbalists, some from its own experience. Most will be harmless but useless; some will be harmful. **Without a way to test, the loudest voice wins.** Real clinical trials need hundreds of patients. A small group can still avoid the worst errors.

### P3.4.1 Five famous experiments that needed no laboratory

| Year | Who | What they did | What it taught |
|---|---|---|---|
| **1537** | Paré (Turin) | Accidentally compared a mild dressing with boiling oil on wounded soldiers (P3.3.4) | Gentler can be better; compare treatments at the **same time, same kind of patient** |
| **1747** | **James Lind** (HMS *Salisbury*) | Chose **12 sailors with scurvy** with "as similar cases as I could find"; divided them into **six pairs**; gave each pair a different remedy (cider; dilute sulphuric acid; vinegar; sea water; two oranges and a lemon daily; a spiced paste) for 6 days, same diet otherwise | **The pair given citrus recovered fastest** (one fit for duty after 6 days; the other well enough to nurse the sick). It was **40+ years before the Royal Navy issued lemon juice** (1795), and later switching to lime juice and boiling or storing it in copper destroyed much of the vitamin C and scurvy returned on 19th-century expeditions. Lesson: **a good result must be repeated, written down, and the product kept correct.** |
| **1846** | **Peter Panum** (Faroe Islands) | Studied a measles epidemic in an isolated population that had last had measles 65 years earlier (1781); he interviewed and recorded who got ill, when, and who had had it before | **Incubation is about 14 days from exposure to rash; those who had measles in 1781 were still immune; everyone younger was susceptible; the disease passed from person to person before the rash appeared.** Lesson for a rebuilding village: **an isolated, never-exposed population is as vulnerable as the Faroese were**, and **older survivors are valuable nurses** |
| **1847** | **Ignaz Semmelweis** (Vienna) | Compared two maternity wards (doctors' ward and midwives' ward) with different death rates, then introduced chlorinated-lime hand-washing and watched the doctors' ward fall from about 10-18 percent to 1-2 percent | **Compare like with like, find the difference, change one thing, and measure again.** (He was not believed for years because he could not explain *why*; keep the records anyway.) |
| **1854** | **John Snow** (London, cholera) | Mapped cholera deaths on a street plan and found them clustered around one pump (Broad Street); in a "grand natural experiment" he also compared households supplied by two water companies, one drawing upstream of the sewage and one downstream | **Maps and counts can find a source without any laboratory**; the council removed the pump handle (8 September 1854), by which time the outbreak was already easing; the comparison of water companies was the stronger evidence |
| **1855-56** | **Florence Nightingale** (Scutari, Crimean War) | Recorded deaths and causes by month; after a Sanitary Commission flushed sewers and improved ventilation, hospital death rates fell dramatically (from over 40 percent in early 1855 to a few percent by mid-1855, in her own figures **[UNCERTAIN]**); she drew **polar-area charts** to persuade officials | **Make the numbers visible**; people act on a picture they can see |

### P3.4.2 The enemies of a fair test

| Enemy | What it looks like | A cheap defence |
|---|---|---|
| **Natural recovery** | Most colds, scratches, diarrhoeas and sprains get better alone; any remedy "works" | Compare with people who did **not** get the remedy, **at the same time** |
| **Regression to the mean** | People seek treatment at their worst; they would have improved anyway | Again, a comparison group |
| **Choosing the patients** | You give the new remedy to the ones who seem likely to do well | **Do not choose**: allocate by a rule you cannot influence (coin toss by someone else, alternating numbers drawn from a bag) |
| **Hope and expectation (placebo effect)** | Pain, nausea, sleep and mood **really** improve when people believe they are treated | For subjective symptoms, treat **who** gets what as hidden if possible (identical-looking preparations marked A and B, key held by someone else) |
| **Observer bias** | The person who treated the patient also judges the outcome and sees what they hope | A second person judges the outcome **without knowing** which remedy was used |
| **Different patients** | One group is sicker or older | Record age, severity at the start; compare similar patients, or at least say so |
| **Counting only the successes** | Failures are forgotten or dropped | **Write every patient in the log at the start** (P3.4.4); count all |
| **Too few patients** | A good-looking result is pure luck | Use the arithmetic below |
| **Changing two things at once** | You change the dressing and the diet | Change **one** thing |

### P3.4.3 What small numbers can and cannot tell you (worked examples, checked)

Suppose you compare two ways of treating the same kind of infected wound and count how many **healed within 14 days**.

| Result | Treated healed | Comparison healed | Chance of a gap this large or larger **if the remedies were really equal** (Fisher exact test, two-sided) | Reading |
|---|---|---|---|---|
| 5 of 6 vs 2 of 6 | 83% | 33% | **about 24 in 100** (about 1 in 4) | **Nothing proved.** A gap this big arises by luck about one time in four |
| 8 of 10 vs 3 of 10 | 80% | 30% | about 7 in 100 | **Suggestive, not convincing** |
| 16 of 20 vs 8 of 20 | 80% | 40% | about 2 in 100 | **Reasonably convincing** (if the groups were comparable and the allocation fair) |
| 30 of 30 vs 10 of 30 | 100% | 33% | well under 1 in 1,000 | **Very strong** (but you need the 30+30 patients) |

**Rules of thumb from the table.**
1. **Fewer than about 10 per group** cannot show anything except a **very large** difference; do not draw conclusions from 6 patients.
2. **A "big win" in a small group is usually luck.** The plausible size of real benefit for most old remedies is small.
3. **Combine results over time** (same method, same record sheet) so that after a few years, 40-60 patients may be enough.
4. **Replication beats cleverness**: if a second group, using the same method, sees the same direction of result, belief rises quickly.
5. **Large effects are visible without statistics** (Semmelweis; ORS in cholera; sterilizing instruments). The question to ask of any proposed remedy is **"how big would the effect have to be for us to notice it?"** Small effects need big numbers and are rarely worth the trouble in a small community.

### P3.4.4 A fair small trial: the steps

1. **Question.** One question: *"For [this condition], does [A] heal faster than [B] (both already considered reasonable)?"*
2. **Ethics first (equipoise).** Test only when **nobody knows which is better.** **Never withhold a treatment known to work** (for example, never deny drainage, a known antibiotic from stock, or oral rehydration to run a trial). Compare **two plausible options**, or "usual care plus A" against "usual care alone" for minor conditions where delay does no harm. Explain in plain words and get agreement (Vol 8 Ch 2).
3. **Who is eligible.** Write down the entry rule (for example, "adults with a clean-edged foot ulcer at least 1 cm wide and no fever") and **do not change it** during the trial.
4. **Allocation.** Toss a coin (heads A, tails B) **by someone other than the clinician**, with the result written in a sealed paper slip opened only after the patient is entered. (Alternating A, B, A, B is better than choosing, but easily gamed: the nurse can wait for a patient who "should" get A.)
5. **Measure at the start.** Date, age, size of the problem (measure the wound's length and width), temperature, pain score 0-10, and anything else you will compare.
6. **Treat exactly as planned**; note every deviation.
7. **Measure the outcome** the same way at fixed times (day 3, 7, 14): wound size, healed yes/no, days to healing, pain, fever, complication.
8. **A second person** (who does not know the allocation if possible) judges "healed".
9. **Count everyone**, including those who dropped out or stopped, and say why.
10. **Report the raw numbers** (P3.4.3) and **what would change your mind**. Do not claim more than the numbers say.
11. **Stop rules.** Stop at once if anyone in either group is harmed more than expected; stop the trial if one arm clearly looks better after the planned number (do not "peek" and stop early on luck); finish and report the whole run.

**Card L** (in P3.9) is the log sheet for such a trial.

### P3.4.5 When not to run a trial

- **Emergencies.** No trial in life-threatening illness: give the best known treatment.
- **Where the effect is already obvious.** (Do not randomise tetanus antitoxin or clean water.)
- **When nobody will record.** A trial without records is just a hobby.
- **When it would divide the community** (Vol 8 Ch 1): propose, explain, ask for consent.

---

## P3.5 Pre-1900 medical advice that harms: a field guide for people who will inherit old books

Libraries and attics will hold medical books from every era. Many contain **valuable observation next to dangerous theory**. Use the table to recognise the dangerous.

| Old practice | Why it was believed | Why it is harmful | Grade today |
|---|---|---|---|
| **Bloodletting** (lancets, cupping, leeches) for fevers, inflammations and "plethora" | Humoral theory; patient's pulse and colour seemed to improve (fainting) | Weakens a person already short of fluid; deaths documented (George Washington, December 1799, reportedly lost a large share of his blood in a day for a throat infection **[UNCERTAIN: figures vary]**). Rare exceptions (a few blood diseases) are not relevant here | **X** |
| **Calomel (mercury chloride) and other mercury purges and salves** | Salivation was seen as the "disease leaving" | Mercury poisoning: ulcerated mouth, loose teeth, kidney and nerve damage | **X** |
| **Arsenic compounds** for tonics, syphilis, fevers | Real effect on some organisms and on appetite (a tonic effect in small doses) | Poisonous; long-term cancer and organ damage | **X** (see main text) |
| **Withholding fluids in fever and diarrhoea** | Belief that water "feeds" the fever; fasting regimens | Dehydration kills (cholera, child diarrhoea) | **X**; **ORS is the cure** (Vol 3 Ch 3) |
| **"Laudable pus"** (Galen): encourage pus as a sign of healing | Pus was seen after wounds healed | Leaves infected wounds undrained; sepsis and death | **X**; **drain pus** (P2.3) |
| **Boiling oil, red-hot cautery and hot-iron to "destroy poison" in a wound** | Gunshot "poison" theory | Kills tissue, causes pain, shock and deeper infection (Paré's observation, P3.3.4) | **X** except cautery for a major bleeding vessel in extremis |
| **Strong purges, emetics and enemas** for all illness | Humoral theory | Dehydration; weakens the sick and children | **X** (use ORS) |
| **Soothing syrups and cordials containing opium for infants** (for example "Godfrey's Cordial"; "Mrs Winslow's"), **and laudanum for teething or colic** | They quieted crying babies | Respiratory depression and death; fatal doses documented | **X** |
| **Dung, cobwebs, earth or ash on the umbilical cord or wounds** | Folk absorbent or "drying" practice | **Tetanus neonatorum** and sepsis | **X** (clean, dry cord care, Vol 3 Ch 4) |
| **Lead sugar (lead acetate), lead white cosmetics, lead pipes, lead-glazed jars for acid drinks** | Sweetness; whiteness; convenience | Lead poisoning (colic, anaemia, nerve and brain damage in children) | **X** |
| **Arsenical green pigments (Scheele's green, Paris green) in wallpaper, dyes, children's toys and sweets** | Fashion | Chronic arsenic poisoning | **X** |
| **Radium water, radioactive "tonics", thorium creams** | 1900s fad | Bone and jaw cancer, death (the "Radium Girls") | **X** |
| **Tobacco smoke enemas** (resuscitation of the drowned, 18th century) | Warmth and "stimulation" | No benefit; nicotine poisoning | **X** |
| **Tight swaddling, binding of babies; "hardening" by cold water baths** | Tradition | Rickets, hip injury, hypothermia | **X** |
| **Trepanation (drilling the skull)** for headaches or "madness" | Ancient tradition | Fatal infection and brain injury; **exception**: a depressed skull fracture with a growing clot is an emergency for a trained surgeon (Vol 3 Ch 5) | **X** except trauma |
| **"Strait-waistcoats", chains, dunking and starvation for mental illness** | Fear and ignorance | Cruelty; no benefit (Vol 3 Ch 6 for humane care) | **X** |
| **Leeches** | Bloodletting | Mostly harmful; **a narrow exception** is on re-attached fingers and ears in microsurgery | **X** here |
| **Mouldy bread poultice** | A faint folk echo of penicillin | Mostly not penicillin (main chapter section 2.4); spores and toxins | **C-X** |
| **Cinchona, willow bark, opium, foxglove (digitalis), ipecac, ergot, colchicum, belladonna** | Real drugs from real plants, **old books give their doses wrongly or dangerously** | Narrow safety margins (digitalis, belladonna, colchicum, ergot are especially dangerous) | **Check Vol 3 Ch 3; use a pharmacist's label; never use old-book doses** |

**How to read an old book safely.**
1. **Observations** (what the author saw: a fever curve, a rash, a sequence of events) are often accurate and valuable.
2. **Explanations** (humours, miasma, "bad blood") are mostly wrong; do not build practice on them.
3. **Treatments** need checking against this book and Vol 3 Ch 3. If it is **not** in this book, it is **not** recommended.
4. **Doses and weights** need the conversions in P3.1 and a modern label.
5. **Date and country** of the book: a 1900 text may include the best of its age (antisepsis) and the worst (radium).

---

## P3.6 Microscopy: optics numbers, light and focus

### P3.6.1 Why high magnification alone is not enough

Magnification makes the image bigger; **resolution** (the ability to tell two close points apart) decides whether you can see detail. The finest detail an optical microscope can separate is about

**d = 0.61 x wavelength / numerical aperture (NA)**

with green light (wavelength about 0.55 micrometres).

| Objective | Typical NA | Smallest separable detail (about) | What you can see |
|---|---|---|---|
| 4x | 0.10 | 3.4 µm | Whole worm eggs, tissue layout; **no cells' detail** |
| 10x | 0.25 | **1.3 µm** | Red and white cells as spots; large yeast; worm eggs well; **not bacterial shape** |
| 40x | 0.65 | **0.5 µm** | Cell outlines; large bacteria as dots/rods; sperm; cysts |
| 100x oil immersion | 1.25 | **0.27 µm** | Bacterial shape (rods, cocci, clusters) clear; **needed for the Gram stain** |

**Useful magnification** is about **500 to 1,000 times the NA**: beyond about 1,000 x NA the image only gets bigger and blurrier ("empty magnification"). A 10x/0.25 objective with a 10x eyepiece (100x) is right; a 40x/0.65 with a 15x eyepiece (600x) is about the top of its useful range; **to see bacterial shape you need an oil-immersion objective of about NA 1.2-1.3 and good light.** A "1000x" toy microscope with a dry NA 0.3 lens will only give blur.

### P3.6.2 Field of view (a built-in ruler)

The diameter of the circle of light you see is about **field number (FN) / objective magnification**. Typical field numbers are about **18 mm** on a laboratory eyepiece (check the engraving: "10x/18" means 10x with FN 18).

| Objective | Field diameter (FN 18) | Use |
|---|---|---|
| 4x | 4.5 mm | Scanning for large objects |
| 10x | **1.8 mm** | Scanning a stool or urine slide in rows |
| 40x | **0.45 mm** (450 µm) | Identifying eggs and cells |
| 100x | **0.18 mm** (180 µm) | Bacteria |

**Calibration trick.** Count how many of a known object (a red cell, about 7 µm; a roundworm egg, about 60 µm) fit across the field; the diameter divided by the count gives its size. At 400x, a field is 450 µm: about **6-7 roundworm eggs side by side** would just span it, and about **65 red cells** would. If the eggs you "see" are as big as the whole field, you are looking at debris or a bubble.

### P3.6.3 Lighting: setting up a bright, even image without electricity

1. **Natural light.** Face a window with a bright **sky** (not direct sun, not a white sun-lit wall). Aim a small mirror (the plane side, for a mirror with two faces) so that the light shines up through the specimen.
2. **Lamp and flask condenser (for work at night).** Fill a **round, clear glass flask or bottle** with clean water; place it between the lamp flame (or bright lantern) and the mirror so that it forms a bright, focused circle of light (this is the old "bull's-eye condenser", used by early microscopists). Put a **sheet of white paper or ground glass** as a diffuser. Keep the lamp **away from ether** and from anything flammable.
3. **Iris or aperture.** Use a card with a hole (or a set of drilled cards) between the light and the slide to control brightness. **Closing the aperture raises contrast but lowers resolution**; for stained bacterial smears open it wide with oil.
4. **Focus routine.** Start on **low power (4x or 10x)** and the lowest stage: **look from the side** (not through the eyepiece) as you lower the lens to just above the slide, then look through the eyepiece and move the stage **away** from the lens to focus. This protects the lens and slide.
5. **Find the plane.** On a poor slide, focus first on the **edge of the coverslip** or a mark made with a pencil, then move to the specimen.
6. **Move up in power** only when the field is centred and in focus on the lower power (lenses are "parfocal": roughly in focus after switching).
7. **Oil immersion.** Put **one small drop** of immersion oil on the dry smear (no coverslip), lower the 100x lens **into** the drop from the side, focus carefully upward; clean the lens and slide afterwards (section P2.8.5).
8. **Reduce eye strain.** Keep both eyes open; rest every 15-20 minutes; use the same lighting every time.

### P3.6.4 Kinds of slides you will make most often

| Slide | Prep | What for |
|---|---|---|
| Wet mount | Drop + coverslip | Stool, urine, water, yeast |
| Dried and fixed smear | Spread thin, dry, heat-fix | Gram stain, blood |
| Scraping with KOH | P2.8.2 | Fungus |
| Oil-cleared scrape | P2.8.2 | Scabies |
| Tape prep | Main chapter section 5.6 (pinworm tape test) | Pinworm |

Keep **a labelled teaching set** of at least ten permanent mounts (pollen, onion skin, blood smear, hair, insect parts, a few fungus slides). Mount in balsam, thick sugar syrup with a sealed edge, or a gum-and-glycerol medium sealed with wax **[UNCERTAIN]**; check after a year for drying.

### P3.6.5 Other optical aids

- **Hand magnifier with a stand and a ring light** is more useful in the clinic than any compound microscope for everyday work (scabies burrows, splinters, eyes, skin).
- **Spectacles.** Reading glasses are single positive lenses (about +1 to +3.5 dioptres); **a salvaged pair of strong reading glasses (+3.5 or stronger) is a ready-made 3-4x magnifier**. Glasses for long-sightedness and short-sightedness are a **real medical technology** for a rebuilding community, since many tasks (sewing, writing, reading) depend on them. A box of salvaged glasses sorted by dioptre can be a major gain. (Vol 7 Ch 4 section 4 for lens principles.)

---

## P3.7 Thermometers: elevation, conversion and fever care

### P3.7.1 The boiling-point check, corrected for where you live

The **boiling-water calibration point** (section 7.1) is only 100 °C at sea level. Water boils at a lower temperature at altitude and in low-pressure weather.

| Elevation | Boiling point of water (standard atmosphere) |
|---|---|
| 0 m | 100.0 °C |
| 300 m | 99.0 °C |
| 600 m | 98.0 °C |
| 900 m | 97.0 °C |
| 1,200 m | 95.9 °C |
| 1,500 m | 95.0 °C |
| 2,000 m | 93.4 °C |

(rule of thumb **about 1 °C lower per 300 m**; storms and fronts shift the boiling point by about **±0.3 °C**).

**Procedure.** (1) Check at the **ice point** (0 °C: crushed ice with just enough water to float it, stirred, thermometer bulb at the middle, not touching the sides). (2) Check at the **steam point** by holding the bulb in the **steam just above vigorously boiling water** (never touching the pot) and compare with the table. (3) If the two readings are wrong by the **same** amount, **subtract the error**; if the error changes between 0 and 100 °C (e.g. reads 0.2 low at ice, 1.0 low at steam), the scale was mis-marked, and you should **record both errors and interpolate** or discard the thermometer.

**Clinical thermometers** have a narrow range (35-42 °C); you cannot test them in boiling water (they would shatter). Instead **compare with a reference thermometer in a warm water bath at about 37-40 °C**, both bulbs together, stirring; they should agree within about 0.2 °C **[UNCERTAIN]**.

### P3.7.2 Fever: what it is, what to do, what not to do

- **Fever is a defence,** not an illness. It speeds some immune reactions and slows some germs. **Do not chase the number** in an adult who is otherwise comfortable.
- **Comfort measures.** Light clothing, a cool (not cold) room, **fluids** (oral rehydration is ideal), rest, and a tepid sponge or damp cloth on the forehead if the person is uncomfortable. **Avoid cold baths, ice, and alcohol rubs** (shivering raises the core temperature, and alcohol vapour and skin absorption poison children).
- **Drugs.** Pain and fever drugs, their limits and cautions are in Vol 3 Ch 3 section 1.2; **never give aspirin to a child under about 16 with a fever or viral illness** (Reye's syndrome, a rare but often fatal liver and brain illness).
- **High fever in the first 3 months of life:** an emergency (section 7.1).
- **Febrile convulsions.** A child aged about 6 months to 5 years may have a **brief, whole-body jerking seizure** at the start of a fever; most are **short (under 5 minutes) and harmless**. Lay the child on the side, **put nothing in the mouth**, loosen clothing, stay with them, time it, and **seek help if it lasts over 5 minutes, repeats, or the child does not wake.**
- **Temperature that falls** below normal in a very sick person (below about 36 °C) is **worse**, not better.
- **Fever with stiff neck, rash that does not fade under a pressed glass, severe headache, confusion, fast breathing or no urine** is an emergency (P2.9.5).

### P3.7.3 Reading the fever chart

| Pattern | Typical clue |
|---|---|
| Continuous (steady high) | Typhoid-type illness, pneumonia |
| Remittent (varies but does not reach normal) | Many bacterial infections |
| **Intermittent / "spiking"** (normal between spikes) | Abscess, **malaria**, blood infections |
| **Relapsing** (days of fever, days of normal, then fever) | Some tick- and louse-borne fevers, malaria types |
| **Second rise after improvement** ("double hump") | Complication (abscess, pneumonia after influenza, infected wound) |
| **Rise on day 2-5 after birth or surgery** | **Infection**: act (Vol 3 Ch 4, Ch 5) |

Mark the temperature with a dot and **join the dots** on squared paper (time across the bottom; temperature up the side; pulse in a different colour).

---

## P3.8 Urinalysis: collection, grading and putting the findings together

### P3.8.1 Collecting a usable sample

1. **Clean container**, washed, rinsed with boiled water and dried (a jam jar, never one that held food scraps).
2. **Midstream, clean-catch:** wash the genital area with soap and water; start passing urine, then catch the middle part.
3. **First morning urine** is the most concentrated and best for protein and sugar tests, but poor for cells (they break down). **A sample 2-3 hours after a meal** is best for **sugar**.
4. **Test within an hour;** old urine grows bacteria, turns alkaline, and loses sugar.
5. **Label** with ID, date, time, and **any drug taken** (vitamin C, antibiotics and several other drugs change tests).

### P3.8.2 Colour and what causes it

| Colour | Possible causes |
|---|---|
| Pale straw | Normal; good hydration |
| Dark amber | Dehydration; fever |
| **Red or "tea"** | Blood (infection, stones, injury, kidney disease); **also beetroot, rhubarb, blackberries and some drugs** (check the diet first) |
| **Brown-black** | Dehydration; bile; **blood breakdown (e.g. blackwater fever)**; liver disease |
| **Cloudy** | Pus, phosphate or urate crystals (normal if they clear on warming or adding acid), bacteria |
| **Frothy** | Protein (check), or simply a forceful stream |

### P3.8.3 Grading the protein heat test

After heating the **upper third** of the tube and adding 2-3 drops of vinegar (section 6.1 of the main chapter; ensure the cloudiness is protein, not phosphate), grade the cloud by what you see:

| Appearance after boiling and vinegar | Rough grade | Rough protein (g per litre) **[UNCERTAIN]** |
|---|---|---|
| Faint haze; print is visible through the tube | **Trace** | below 0.1-0.5 |
| Definite cloud, no grains | **1+** | about 0.5-1 |
| Dense cloud with grains | **2+** | about 1-3 |
| Thick cloud with clots | **3+** | about 3-5 |
| Solid, setting like egg white | **4+** | over 5 |

**Use.** Compare **repeated** samples and keep a record. In pregnancy, **protein 2+ or more together with high blood pressure, severe headache, visual disturbance or swelling of the face and hands** is an emergency (pre-eclampsia, Vol 3 Ch 4; **there is no cure but delivery**, so plan to get the woman and the baby to the best-equipped place and be ready for fits).

### P3.8.4 Combining findings (a decision table)

| Findings | Likely meaning | Action (no doses here) |
|---|---|---|
| **Sugar positive**, thirst, much urine, weight loss, tiredness | Diabetes mellitus (Vol 3 Ch 5). In a child or thin young person, may be rapid and dangerous | Diet, fluids, repeat; **fruity breath, vomiting, fast deep breathing, drowsiness = diabetic emergency**; seek insulin if any exists (Vol 9 Ch 6 section 2.3) |
| **Sugar positive in pregnancy** | Possible gestational diabetes; or normal "spill" in pregnancy | Repeat, diet; watch the baby's growth (Vol 3 Ch 4) |
| **Protein positive after exercise or fever; negative on a second morning sample** | Harmless | Repeat |
| **Protein persistently positive with swollen face or legs, dark urine, high blood pressure** | Kidney disease (e.g. after a sore throat or skin infection), or heart failure | Rest, **salt restriction**, careful fluids, watch blood pressure and urine volume (Vol 3 Ch 5) |
| **Cloudy, burning, frequent, fever, loin pain** | Urinary infection, perhaps kidney involvement | Fluids; review at 48-72 hours; see Vol 3 Ch 3 for stock antibiotic choice |
| **Blood visible, with colicky loin pain** | Stone | Fluids, pain relief; review (Vol 3 Ch 5) |
| **Blood plus fever and a recent sore throat or skin sores** | Kidney inflammation after infection | Rest, watch BP and swelling |
| **Dark yellow-brown urine, pale stools, yellow eyes** | Bile duct blockage or liver disease | Rest, light fatty-free food, review; avoid alcohol and unneeded drugs |
| **Dark urine and yellow eyes with fever and fatigue** | Hepatitis (A is common) | Isolate, boil water, hand-wash (P2.6.3) |
| **Pus cells seen in a "sterile" urine (many cells, no bacteria)** | Some infections need special tests; or recent treatment | Do not guess; review the whole picture |
| **Many yeast cells** | Thrush, diabetes | Test sugar |
| **Blood in the urine of someone in a schistosomiasis-endemic region** | Parasite (schistosomiasis); eggs with a **terminal spine** seen under the microscope | Only if the disease is local; Vol 3 Ch 3 |

### P3.8.5 Specific gravity

A small **hydrometer** (urinometer) floats in urine; read where the surface meets the scale. Normal random urine runs about **1.005-1.030**; fixed values near **1.010** in a dehydrated person suggest kidney damage; **above 1.030** suggests dehydration or sugar/protein (**add about 0.003 for each 1 percent sugar and 0.004 for each 1 g/dL protein if you want the dissolved-substance correction** **[UNCERTAIN]**). Read at the temperature marked on the hydrometer (usually 15 or 20 °C; hot urine reads low). Calibrate against distilled water (should read 1.000). A **salvaged hydrometer** is valuable; a home-made one can be made from a glass tube with lead shot and a paper scale, **calibrated against salt solutions of known strength** (Vol 7 Ch 2).

---

## P3.9 Blood typing, forward and reverse, and a walking blood bank

### P3.9.1 History in brief (why it works)

- **1900-01:** **Karl Landsteiner** found that mixing red cells of one person with the serum of another sometimes made them clump, and defined groups A, B and O (AB was added by his colleagues in 1902). He won the Nobel Prize in 1930.
- **1907-13:** **Reuben Ottenberg** (New York) first used **typing and cross-matching** for patients.
- **1914-15:** **Citrate** (Hustin, Agote and Lewisohn) allowed stored blood to be moved without clotting.
- **1916-17:** **Rous and Turner** found a **citrate-glucose** solution that kept blood usable for days in the cold; **Captain Oswald Robertson**, a US Army doctor, ran the first **blood depots** at the front in 1917.
- **1937:** **Bernard Fantus** (Cook County Hospital, Chicago) established the first hospital **"blood bank"**.
- **1939-40:** Landsteiner and Wiener discovered the **Rh factor**.
- In both World Wars, front-line units also used **"walking blood banks"**: pre-typed donors called out of the crowd when a patient needed blood; this is what a small community can do without a refrigerator.

### P3.9.2 Forward (cell) and reverse (serum) grouping: two tests that must agree

Section 7.3 of the main chapter is **forward grouping**: the patient's **cells** against **known sera**. A second test, **reverse grouping**, checks the patient's **serum** against **known A and B cells**. The two must agree. **Disagreement means stop.**

| Forward result (cells vs anti-A / anti-B serum) | Reverse result (patient's serum vs known **A cells** / known **B cells**) | Group |
|---|---|---|
| Clumps with anti-A only | Clumps **B cells** only | **A** |
| Clumps with anti-B only | Clumps **A cells** only | **B** |
| Clumps with both | **No clumping** with either | **AB** |
| No clumps with either | Clumps **both** A cells and B cells | **O** |

**If forward and reverse disagree** (for example, forward A but reverse also clumps A cells): **stop; repeat with fresh samples, a clean slide and fresh reagents; ask a second person**; look for causes such as weak serum, a very young baby (newborns' serum antibodies are not yet well developed; use the cell test only), recent massive transfusion, a very old patient with weak antibodies, or a mislabelled sample. **Do not transfuse on a disagreement unless the patient is dying and group O blood (small volume) is the only option.**

**Newborns.** A baby's own antibodies are weak and the mother's antibodies are in the blood; **forward grouping only** and interpret carefully; do not rely on reverse grouping before about 4-6 months.

### P3.9.3 Who can give to whom (red cells; whole blood adds the plasma problem)

| Patient's group | **Preferred donor** (in order) | Emergency, small volume, cross-matched |
|---|---|---|
| **O** | O | None (O patients have both antibodies: **only O**) |
| **A** | A, then O | O |
| **B** | B, then O | O |
| **AB** | AB, then A or B, then O | O |

- **"Universal donor"** is a statement about the **red cells** of group O: they carry neither A nor B. **Whole blood** from an O donor also carries **plasma with anti-A and anti-B**, which can attack the patient's own red cells in a **large** transfusion; keep the volume modest and cross-match.
- **"Universal recipient" (AB)** means only that an AB person's own plasma has no anti-A or anti-B antibodies, so AB red cells from A, B or O donors will not be attacked by the recipient; **it is not a licence for random blood** (plasma in donor blood and other antibodies can still react, so always cross-match).
- **Rh.** Without Rh typing, assume risk (section 7.3). Girls and women who may bear children should receive **Rh-matched** blood if it is known; where it cannot be known, use the least blood needed, write the transfusion on the woman's chart in large letters, and ensure every later pregnancy is watched (Vol 3 Ch 4).

### P3.9.4 The walking blood bank: a protocol for a small community

**Idea.** You have no refrigerator for blood, and stored blood without sterility, sugar-citrate solution and cold deteriorates and is dangerous. **A list of typed, healthy, willing donors who can be called in minutes** is safer and more practical.

1. **Register** every adult volunteer (and, if consent is given, every adult in the community) by group and, if known, Rh; test **haemoglobin** (section 5.8, C5); take a **health and exposure history** (P2.10.7). Keep **at least 3 donors of each group**. Because group O and A are most common in most populations, make special effort to register **O** donors.
2. **Hold two lists**: **Primary donors** (can give today) and **Reserve** (resting after a recent donation; interval at least 8 weeks, section 7.4).
3. **Define the trigger** ahead of time: *"A patient who has lost about a third or more of their blood and is still shocked after bleeding is controlled and fluids are given"* (P2.10.5).
4. **At the call:** the typist types the **patient** (two readers) while the runner fetches the **top three matching donors**; the cross-match is done (**both** donor cells + patient serum, **and** the typing records checked aloud).
5. **Collect the blood** into a **sterile container with citrate** (3.8 percent, 1 part to 9 parts of blood, section 7.3), mix gently, and **use within hours** (the fresher the better); or use a **direct** donor-to-patient method only if the team has trained and practised (Grade C).
6. **Observe both people.** Donors rest, drink and eat; patients are monitored (P2.10.6).
7. **Record** on the transfusion card (card D) and update the donor list with the date.
8. **Retire** donors who become ill, pregnant or have a positive history risk.
9. **Re-type and re-test the lists** twice a year.

**The honest limit.** A walking blood bank can make a difference in **haemorrhage after childbirth**, **trauma** and **major surgery**, but **the first lifesaving measures are always control of bleeding and fluids** (Vol 1 Ch 4, Vol 3 Ch 4). Do not expect blood to save patients whose bleeding is not controlled.

---

## P3.10 Sterility: extra checks, no-oven dry heat and a simple sterility test

### P3.10.1 How hard are spores to kill? (a sense of scale)

- The spores of **tetanus bacteria** are killed by **steam at 121 °C in minutes**, but **can survive 100 °C boiling for minutes to hours** depending on the strain and the medium **[UNCERTAIN]**. Boiling is therefore **not** a safe method for instruments used in deep, dirty or obstetric surgery where tetanus is a threat.
- The spores of **botulism** bacteria survive many **hours** of boiling in some conditions **[UNCERTAIN]**. This is why **home canning of low-acid foods** needs pressure (Vol 2 Ch 3), and also why pressure-cooker instruments are the right choice for **injectable and surgical** items.
- **Dry heat** kills spores at **160-180 °C**, which is why the three time-temperature pairs are used in section 8.2.
- **Tyndallization** (steam at 100 °C on **three consecutive days** with overnight rests) exploits germination: spores that sprout in the intervals are killed by the next boiling. Used since **John Tyndall (1877)**, and effective for most nutrient liquids; **not** a guaranteed method for dense material.

### P3.10.2 A hot-air sterilizer without a stove oven (emergency design)

For communities with no thermostatic oven, an improvised **hot-air sterilizer** can be made from a **heavy lidded cast-iron pot (Dutch oven)** with a **thermometer** passed through a small hole in the lid (or placed inside on a rack). It is **Grade C**, because the temperature is hard to hold, but it is better than boiling for instruments.

1. Put a **metal rack** or a ring of **bricks** in the pot so that instruments (clean, dry, in a closed metal tin or wrapped in clean cotton in a second tin) do not touch the base.
2. Place the **reference thermometer (to at least 200 °C)** or a **melting-point indicator tube set** (P2.1.5) in the centre next to the load.
3. Place the pot on a **bed of embers** (not flames); add a few embers on top of the lid, as in traditional baking. **Raise the temperature slowly.**
4. When the thermometer reaches the target (**160 °C, 170 °C or 180 °C**), **start the timer** and **hold** the temperature for the full period (2 h, 1 h or 30 min respectively), adjusting embers.
5. **Never leave** the pot. **Never open it** to look inside until it has cooled well below 100 °C, to avoid contaminating the load and to prevent burns.
6. Let cool with the lid on; **open on a clean cloth.**

**Cautions.** Fire risk; wooden parts, cloth and paper scorch; steel temper is lost above about 200 °C; indicator melt-tubes are the best check **[UNCERTAIN]**. **This method is never to be used with ether in the building.**

### P3.10.3 A sterility test of your own sterilizer (benign and cheap)

Louis Pasteur's **swan-neck flask** (1859-61) showed that a sterilized broth stays clear if no new germs get in; Tyndall extended this. You can use the same principle to test whether your sterilizer works for **liquids and glass**, **without handling any disease organism**.

**Materials.** Meat broth, vegetable broth or a hay-free sugar-and-salt nutrient broth (a dilute, clear, boiled meat or bean broth works) in **small clean glass jars or tubes** with **loose cotton plugs or loosened lids**; the pressure canner; a clean dark shelf.

**Steps.**

1. Fill **six small tubes or jars** about half full with the same broth. Plug loosely with cotton.
2. **Sterilize three** in the normal load, in your usual pressure cycle (C4 time at your elevation). Leave **three unsterilized** as controls.
3. Tighten (or flame-seal) the plugs only **after** cooling and release of pressure.
4. **Incubate all six at room temperature (20-30 °C) for 7-10 days** in a warm, dark place away from food.
5. **Read.** **Unsterilized controls should turn cloudy** (they prove the broth supports growth). **Sterilized tubes must stay clear.** A sterilized tube that **clouds, forms a skin or smells** = **sterilization failure**: the cycle is not good enough; **investigate** (pressure, time, venting, packing density; P2.1, C4) and **repeat**. Throw out all clouded tubes **unopened** into a bleach bath or re-sterilize them first (they now contain bacteria).
6. **Record** in the sterilization log (card A).

**Limits.** This test shows whether **ordinary, broth-living contaminants (and the spore-formers that survive in the broth)** survived. It is a **"no news is good news" test**: a clear tube at 7-10 days gives good, not perfect, confidence. A first-class hospital check uses **heat-resistant spores of a known harmless organism**, which is for a later laboratory. **Grade B as a quality check.**

### P3.10.4 Never put these in a pressure sterilizer

- **Sealed jars or sealed cans** (they burst).
- **Aerosol cans, lighters, flammable liquids** (alcohol, ether).
- **Plastics you have not tested** (many warp or release fumes).
- **Wet-cell or lithium batteries.**
- **Anything containing ether residue** (a residue of ether can **explode in the sterilizer**); airing and washing first.
- **Rubber tubing in the same load as strong chemical residues.**
- **Powdered or dry food** (it cakes and burns on).

---

## P3.11 More on anesthesia: cold anesthesia for minor procedures, complications and the watcher's script

### P3.11.1 Cold for minor surgery (history and Grade C practice)

Before ether, and alongside it, surgeons used **cold** to numb small areas.

| Method | History | How | Caution | Grade |
|---|---|---|---|---|
| **Ice and salt mixture** | **James Arnott** (1848) applied crushed ice and salt in a thin bag to skin | Pack a muslin bag with crushed ice and coarse salt (about 2 parts ice to 1 part salt gives a temperature around −15 to −20 °C **[UNCERTAIN]**); hold it on the **protected** skin (a thin cloth layer) for **a few minutes** until the area turns white and loses feeling; operate at once | **Frostbite** if left too long; do not use on children's face or over large areas | C |
| **Ether spray** | **Benjamin Ward Richardson** (1866) | A fine jet of ether on the skin; cooling by evaporation numbs and freezes | **Flammable, poor control**; **never near flame**; skin frostbite | C-X (use cold only) |
| **Ethyl chloride spray (salvaged only)** | Late 19th century; common in clinics | A fine jet held about 20-30 cm from the skin until it **frosts white (a few seconds)**, then act within about 20-30 seconds; numbness lasts only seconds to a minute | **Highly flammable**; frostbite if over-sprayed; do **not** inhale (it was once also used as a brief general anaesthetic, with deaths); **use only for a quick incision of an abscess or a splinter** | C |

None of these is a substitute for local anesthetic (Vol 3 Ch 5). **They give only seconds to minutes of numbness and are best used for a quick, superficial cut** such as opening a boil or removing a small foreign body. **No drug doses given.**

### P3.11.2 Complications under ether and what to do

| Problem | Signs | Immediate actions | Afterwards |
|---|---|---|---|
| **Airway obstruction (tongue, secretions)** | Snoring, noisy breathing, chest and belly moving **out of step** (see-saw), blue lips | **Tilt head back, lift jaw forward**, pull tongue forward with forceps or cloth, suck mouth clear | Keep on the side if possible; record |
| **Laryngospasm** (ether irritates the throat, especially at induction and in light anaesthesia) | Crowing sound or **no sound** with the chest straining; blue colour | **Stop ether; remove the mask; jaw thrust; keep the airway open; gentle assisted breaths** (rescue breathing technique, P2.7.6). It usually passes in one to two minutes as the ether lightens **[UNCERTAIN]**; do not force the jaw or the mouth | Allow a lighter plane, restart slowly, or abandon |
| **Vomiting and aspiration** | Retching, vomit in mouth, sudden cough or gurgle | **Turn head down and to the side; suck and sweep out the mouth; stop ether; clear before breathing again** | Watch **for days** for cough, fever, fast breathing (aspiration pneumonia; see Vol 3 Ch 3) |
| **Breathing too slow or shallow** | Below about 8 per minute | Stop ether; lift jaw; rescue breaths if necessary | Keep ether lower |
| **Rapid, weak pulse; pallor; sweating** | Blood loss or too deep | **Stop ether; lay flat; legs raised; check bleeding; fluids (rectal or oral if awake enough); tell the surgeon to hurry or stop** | Blood plan (P2.10.5) |
| **Coughing and struggling** (stage 2) | Strong movements | Do not increase ether quickly; gentle restraint (P2.7.1) | |
| **Hypothermia** | Cool skin, shivering on waking | Blankets, warm room, warm drinks when awake, warmed (not hot) bottles away from the skin | |
| **Burns from the mask or liquid** | Redness, blisters on lips and cheeks | Grease protection (section 4.4); wash and treat as burn | |
| **Delayed awakening** | Not awake an hour after ether stops | Keep on the side, check breathing and pulse; look for other causes (low blood sugar, head injury, other sedatives) | |

### P3.11.3 The watcher's script

The person who watches the patient says out loud **every minute**, and a recorder (or the watcher on a slate) writes down **every five**:

> "Breathing — [number] a minute, regular. Pulse — [number], strong. Colour — pink. Eyelashes — [present/gone]. Pupils — [size]. Ether — [number] drops a minute. Plane — [1-4]."

If **any** value moves toward danger, say **"Pause"** to the surgeon, remove the mask and act. **The surgeon obeys the word "Pause" at once and without argument** (agree the rule in advance). This is the oldest and cheapest safety tool.

### P3.11.4 After the case

- The **watcher stays** until the patient is **awake and talking sensibly** (section 4.4) and then hands over to a named nurse.
- **Re-count instruments and swabs** (P2.7.5).
- **Hold a five-minute debrief** the same day: what went well, what nearly went wrong, what to change. Write it down (section 9.6; **no blame**).

---

## P3.12 Vaccines and immunity: handling, history lessons and honesty

### P3.12.1 Which vaccines fear heat, which fear freezing

Different vaccines are damaged by different things. **This is knowledge for the guardians of surviving stock** (Vol 3 Ch 4 section 11 for the priority list). **[UNCERTAIN: product differences; always read the label if it survives.]**

| Damage type | Typical vaccines affected |
|---|---|
| **Frozen = ruined** (the aluminium adjuvant clumps): shake-test (section 3.6) | Tetanus, diphtheria, whooping cough (DTP and Tdap), hepatitis B, Hib, pneumococcal, inactivated polio, HPV, hepatitis A |
| **Heat-sensitive (lose potency fast when warm)** | Oral polio (very heat-sensitive), measles-containing, BCG, varicella, rotavirus, yellow fever (freeze-dried versions tolerate cold but not heat) |
| **Light-sensitive** | BCG, measles-type (keep vials in dark boxes) |
| **Mixed (reconstituted) vials: use within hours** | Freeze-dried measles, BCG, yellow fever (typically **within 6 hours** and kept cold) |

**Practical stewardship.** Store at **2-8 °C**, never frozen, **in the coolest, steadiest place**; keep a thermometer in the box (min-max if available) and a daily log (card A of the cold chain); **mark and separate** any vial that has been warm or frozen; **do not use a vial whose label is gone**.

### P3.12.2 Variolation and vaccination in numbers (for the historian)

- **Boston, 1721:** during a smallpox outbreak, **Zabdiel Boylston** inoculated about **240-250 people**, with about **6 deaths (about 2-2.5 percent)**, against a natural-disease death rate of roughly **14 percent** among about 5,700 naturally infected in the city **[UNCERTAIN: figures vary slightly by source]**. Cotton Mather and others had learned of the practice from **Onesimus**, an enslaved African in Mather's household, and from published accounts from Turkey and India.
- **Britain, 1720s onward:** variolation of the royal children (1722) and later mass schemes; the **Suttons** (Daniel Sutton, 1760s-70s) developed a lighter-incision method and inoculated tens of thousands.
- **1796-1798:** Jenner's **cowpox** trial in a boy (James Phipps) and the *Inquiry* (1798).
- **1800s:** vaccine spread worldwide; **arm-to-arm** chains sometimes spread syphilis and other infections (the Rivalta, Italy, episode in 1861 is an often-cited example), hence the move to **calf lymph** and later to sealed, tested products.
- **1967-1980:** the intensified eradication programme that ended smallpox used **vaccine plus surveillance-containment** (P2.6.4).

**Ethical lessons.** (a) Variolation worked and killed some, and **its spread of live smallpox** was a real cost; (b) arm-to-arm vaccination chains had risks that **record-keeping and screening** could have reduced; (c) the people who first supplied the knowledge (Onesimus, village dairymaids, Lady Mary Wortley Montagu's Turkish informants, Chinese physicians) were often **not credited**. When your community records a remedy or technique, **record who taught it**.

### P3.12.3 What to say when the vaccines run out

1. **Tell the truth.** Without vaccines, **children may die of diseases that were rare for decades**; this is why the community will observe **isolation, quarantine and hand-washing**, breastfeed, and keep **a register of who has had which disease** (survivors are protected).
2. **Protect the youngest.** Newborns and infants get the most protection from **breast milk** and from **mothers who are themselves immune**.
3. **Make a pledge to keep the knowledge.** Teach every child the **idea** of vaccination (the history in P3.12.2 and P2.6.1) so that the **next generation with laboratories** can rebuild a vaccine programme.
4. **Never offer or sell "home vaccines."** There is no safe homemade vaccine. A false promise of protection is worse than none.

---

## P3.13 Deficiency diseases: how they were proved, how to recognise them

Diet-related diseases were once taken for infections. Their solution is a **rebuilding priority** because they affect whole communities that depend on a narrow diet, **and** their diagnosis needs only eyes, hands and a tape. (Full food and nutrition detail: Vol 2 Ch 4; recipes and herbs: Vol 3 Ch 3.)

| Disease | Missing | What you see | How it was proved | Practical fix (no doses) |
|---|---|---|---|---|
| **Scurvy** | Vitamin C (fresh fruit and vegetables) | After roughly 1-3 months with none: bleeding, spongy gums, loose teeth, easy bruising, **corkscrew hairs**, old scars reopening, joint pain, tiredness | Lind's 1747 trial (P3.4.1); in 1536 Jacques Cartier's crew in Canada were cured by a **tea made from the needles and bark of a local evergreen**, taught by the Haudenosaunee/Stadaconan people (the tree is debated, a white cedar or hemlock; **never use yew**, which is deadly) | **Fresh plant foods**: rose hips, potatoes, cabbage, sprouts, fresh greens, berries, spruce or pine-needle tea (Vol 2); **vitamin C is lost by long boiling and by storing in copper** |
| **Beriberi** | Thiamine (vitamin B1) | Numb feet, weak legs, swelling, heart failure; infants of mothers on polished-rice diets get a fast, deadly form | **Christiaan Eijkman** (Java, 1890s): chickens fed polished rice developed a paralysis cured by the rice bran | **Whole grain**, legumes, yeast, pork, nuts; not polished white grain alone |
| **Pellagra** | Niacin (vitamin B3) in maize-based diets | The "**four Ds**": dermatitis (on sun-exposed skin, forming a "necklace"), diarrhoea, dementia, death | **Joseph Goldberger** (US South, 1914-15) showed it was a **diet** disease, not an infection | **Varied diet** (meat, eggs, milk, legumes, yeast); and **nixtamalization** (cooking maize in lime or wood ash water), as practised for centuries by Mesoamerican peoples, which frees the niacin (Vol 2) |
| **Goitre and cretinism** | Iodine, in mountainous or inland places | Swelling at the front of the neck; **in children of iodine-poor mothers: deafness, short stature and mental disability** | Observation of goitre belts; **iodine in salt** (Switzerland 1922) cut goitre sharply | **Sea fish and seaweed**, iodized salt if salvaged, **iodine-rich foods**; keep **iodine stocks** for this |
| **Rickets** | Vitamin D and calcium (little sunlight) | Soft skull, bow legs, knock knees, **beading of the ribs ("rosary")**, delayed walking | Industrial-city children (1600s-1900s); cured by **sunlight** and **cod-liver oil** (Mellanby, Hess and others, 1918-22) | **Sun exposure** (face and arms, most days), **oily fish**, fish-liver oil, egg yolk |
| **Night blindness, dry eyes (xerophthalmia)** | Vitamin A | Cannot see in dim light; dry, wrinkled whites of the eyes; Bitot's spots (foamy patches) | Ancient Egyptian and Greek healers fed **liver** to the night-blind | **Liver, egg yolk, dairy fat, orange and dark-green vegetables with some fat** |
| **Iron-deficiency anaemia** | Iron (also worms and blood loss) | Pale lower eyelids and nailbeds, tiredness, breathlessness, craving odd substances (pica) | Chlorosis (young women's "green sickness") was treated with iron by Sydenham (1600s) | **Iron-rich foods** (meat, liver, beans with vitamin C foods), treat **worms** and heavy bleeding (section 5.6) |
| **Protein-energy malnutrition (kwashiorkor, marasmus)** | Food in general | **Swelling of both feet and a puffy face (kwashiorkor); wasting, "old man" face (marasmus)** | Relief of famine and war cases | **MUAC screening (P2.9.3)** and **therapeutic feeding** (Vol 2 Ch 4, Vol 3 Ch 3) |
| **Lead poisoning** | Not deficiency, but diagnosed alike | Abdominal colic, pale skin, **blue-grey line on the gums**, wrist drop, learning problems in children | Roman and 18th-century epidemics ("Devonshire colic" cider in lead vessels) | **Remove the source** (lead pipes, glazes, pewter, paints); never cook acidic food in lead-glazed pots |

**The lesson of all of these** is the lesson of Section P3.4: the cause may be **absence** of something, not the presence of a germ. **A varied diet** is the cheapest medicine.

---

## P3.14 Salvaged equipment: function tests before you trust it

A salvaged instrument that **looks fine** may mislead. Run each of these checks, **write the result on a tag tied to the instrument**, and log it (Card M).

| Instrument | Test | Pass | If it fails |
|---|---|---|---|
| **Glass clinical thermometer** | Ice point and warm bath (P3.7.1) | Within 0.2-0.5 °C; the mercury or alcohol column continuous; no gaps | Mark the error on the tag; discard if gaps or cracks |
| **Digital thermometer** | Same, **plus battery check** | Within 0.2-0.5 °C; reads steadily | Replace battery; if still off, tag with the offset |
| **Blood pressure cuff and gauge (aneroid)** | Inflate to about 200 mmHg, close the valve, watch the needle for 30-60 seconds; **zero check** with no pressure; **compare with another gauge** by Y-connecting the two | Needle falls only slowly (a few mmHg over a minute **[VERIFY]**); starts at zero; two gauges agree within about 3-5 mmHg | Leaks (replace tubing, bulb valve, bladder), or gauge off (tag the error or discard) |
| **Stethoscope** | Tap the chest piece lightly while listening; roll the tube to check for leaks | Clear sounds; no hiss; ear-tips seal | Replace tubing, ear-tips, or diaphragm; a leak makes it useless |
| **Compound microscope** | Look at a **known slide** (onion skin; blood smear); check focus travel, light and **objectives' clarity** | Sharp image at 10x, 40x (and 100x with oil if present); no mould on glass | Clean lenses (P2.8.5); a fungus-etched lens cannot be repaired by cleaning |
| **Pulse oximeter** | Test on **several healthy people**; compare with a count of pulse | Healthy adults at moderate altitude usually read **about 94-99 percent** (lower at higher elevations) and the pulse agrees with your count | Poor battery or sensor; **does not work well with cold fingers, nail polish or poor circulation**; a reading is a **clue**, not proof |
| **Balance and scales** | Check zero; weigh known objects (a litre of water is 1 kg; a coin of known weight; a 1 kg salt bag) | Within about 1-2 percent | Re-balance; mark the error |
| **Urine dipsticks** | Test with **plain water** and with a **sugar solution** and, for protein, a **dilute egg white** in water; compare with the colour chart | Plain water gives negative; positive reacts with the right pad colour | **Discard** if the pads are discoloured, if the bottle has been left open (damp), or if expired for years; use Benedict's and the boil test instead |
| **Glucose meter and strips** | Run a **control solution** if available; check batteries | Result within the printed control range | Do not trust: use Benedict's urine test (section 6.1, C2) |
| **Centrifuge** | Balance opposite tubes with equal weight; run slowly first; check spin for wobble | No vibration; clean separation | Never run unbalanced; a shattered tube throws glass |
| **Pressure canner or autoclave** | Check the **gasket** (supple, no cracks), **vent**, **gauge** (compare), and **safety valve**; do a **water test** run and an indicator test | Holds pressure, safety valve works, gauge agrees | **Never use** with a cracked lid, bent rim, blocked vent or a gauge you cannot trust |
| **Hydrometer** | Float in water (should read 1.000 at its marked temperature) and in a salt solution of known strength (Vol 7 Ch 2) | Within 0.001 | Tag with the offset |
| **Syringes and needles (glass or plastic)** | Draw sterile water; look for leaks around the plunger; look at the needle tip for hooks or burrs | No leaks; sharp, clean point | Discard dull, bent or hooked needles |
| **Scalpels, scissors, forceps** | Cut a clean strip of fabric or paper; check alignment of jaws and edges | Cut cleanly; teeth meet | Sharpen (Vol 4 Ch 1) or retire |
| **Reading glasses and spectacles** | Hold at arm's length; look at print with each lens; mark the dioptre (a strong lens makes print sharp at about 13 cm for +7, 25 cm for +4, 33 cm for +3, 40 cm for +2.5, 100 cm for +1) | Clear print at the stated distance | Sort by power; discard scratched lenses |

**Rule.** No instrument is used on a patient unless it has a **dated function-test tag** from the last 3 months (or from the day it was salvaged).

---

## P3.15 Printable cards (copy by hand; keep a stack)

**J. Consent and capacity note (for any procedure beyond routine care; keep with the chart)**

```
CONSENT NOTE   Date: ______  Patient ID: ____  Name: ______________
Procedure planned: ______________________________________
Why it is needed (plain words): ___________________________
What could go wrong (plain words): ________________________
Alternatives, including doing nothing: ______________________
Patient understood?  [ ] yes   Questions asked: ______________
Patient agrees?      [ ] yes   [ ] no   [ ] cannot decide (emergency)
If the patient cannot decide: who spoke for them? ____________  Relationship: ________
Witness 1: ________   Witness 2: ________   Clinician: ________
If emergency without consent: reason written here: ________________________
```

**K. Death and near-miss review (a blameless review, within a week)**

```
REVIEW SHEET   Date of event: ______  Date of review: ______  Chair: ______
Patient ID: ____  Age: ___  Sex: __   Event: [ ] death  [ ] near miss  [ ] complication
What happened (timeline, in order, with times): ____________________
What went well: ______________________________________________
What nearly went wrong or did go wrong: ________________________
Was a known standard or card (A-M) followed?  [ ] yes  [ ] partly  [ ] no
Contributing factors:  [ ] stock  [ ] skills  [ ] equipment  [ ] time  [ ] communication
                        [ ] records  [ ] distance  [ ] other: ___________
ONE change we will make: _______________________  By whom: ______  By when: ______
Records updated?  [ ] yes   Read out at the monthly meeting?  [ ] yes
(No blame. Ask "what in the system let this happen?" not "who did this?")
```

**L. Remedy trial sheet (one per participant; see P3.4)**

```
REMEDY TRIAL   Trial no.: ____  Question: ___________________________
Entry rule: ______________________   Exclusions: ________________
Participant ID: ____  Age: ___  Sex: __  Agreed? [ ] yes (witness: ______)
Allocation (sealed slip opened after entry):  [ ] A  [ ] B   Allocated by: ______
START (day 0): size __ x __ mm   Temp ____   Pain (0-10) ____  Other: ________
Treatment: ____________________________  Changes from plan: ___________
Day 3:  size __ x __  Temp __  Pain __  Healed?  [ ] y [ ] n   Judge (blind?): ______
Day 7:  size __ x __  Temp __  Pain __  Healed?  [ ] y [ ] n   Judge: ______
Day 14: size __ x __  Temp __  Pain __  Healed?  [ ] y [ ] n   Judge: ______
Harm or side-effect: ________________  Stopped early?  [ ] no [ ] yes: why __________
FINAL: healed by day 14?  [ ] yes  [ ] no   Days to healing: ____
Entered in the tally sheet on: _______    Reviewer initials: ______
```

**M. Equipment function-test log (one line per test)**

```
EQUIPMENT LOG
Date | Item (tag no.) | Where from | Test done (P3.14) | Result / error | Pass? | Tester | Next test due
-----|----------------|------------|-------------------|----------------|-------|--------|---------------
```

---

## P3.16 A twelve-month apprenticeship for a clinic worker

This syllabus puts the chapter into a **teaching order** for **one person (or two) who will be the clinic's skilled workers**. It assumes someone already knows first aid (Vol 1 Ch 4) and basic hygiene (Vol 3 Ch 1-2). Each month ends with a **check**, signed by the teacher.

| Month | Learn | Practise on | Check (all done without help) |
|---|---|---|---|
| 1 | Hand-washing, dressings, wound irrigation; records habits (section 9.7); units and conversions (P3.1) | Mock wounds; chart a day of real clinic activity | Wash-up; dressing; chart a case |
| 2 | Thermometers and calibration (P3.7); pulse, breathing, blood pressure (P2.9); fever chart | Volunteers; a month of daily temperatures of staff | Readings within 0.5 °C; correct chart |
| 3 | Sterilization: instrument chain, packs, pressure and dry-heat methods, indicators, sterility test (P2.1, C4, P3.10) | Full cycles with indicators and logs | Three clean cycles in a row; a clear sterility test |
| 4 | Antiseptics, chlorine and alcohol arithmetic (P3.2); wound-infection ladder (P2.3); honey and sugar dressings (P3.3) | Dilution exercises; wounds under supervision | Correct dilutions; ladder explanation |
| 5 | Microscope handling, lighting, calibration, care (P3.6, section 5.5, P2.8.5) | Onion skin, pond water, cheek cells | Focus, light, scale unaided |
| 6 | Stool, urine and blood-smear examination (sections 5.6-5.7, P2.8, P3.8) | Prepared slides; volunteer samples | Identifies five known specimens |
| 7 | Urinalysis and bedside diagnostics: protein, sugar, bile, specific gravity (P3.8); stethoscope and percussion (P2.9) | Volunteers and standard solutions | Correct results on blind samples |
| 8 | Blood typing, reverse grouping, titration, community registry and the walking blood bank (section 7.3, C11, P2.10, P3.9) | Ten or more volunteers; two readers | Two operators agree on every volunteer |
| 9 | Ether anaesthesia **as watcher only**: Guedel stages, airway, rescue breathing, complications, the watcher's script (sections 4.4-4.5, P2.7, P3.11) | Classroom charts and mask handling with water; drills | Writes a full record; names all danger signs; passes the not-breathing drill |
| 10 | Vaccine stewardship, cold chain, incubation tables, ring method, vital statistics (section 3.6, P2.6, P2.11, P3.12) | Mock outbreaks; real fridge logs | Completes a line list and rings for a mock case |
| 11 | Testing remedies (P3.4); reading old books (P3.5); deficiency diseases (P3.13); salvage tests (P3.14) | Mock trial with coin tosses (not on patients) | Designs a fair trial; function-tests five items |
| 12 | Drills and review: ether fire, bad cross-match, sterilizer failure, outbreak, record loss (P2.13); the monthly QC (P2.14); teaching the next apprentice | Full-scale drill | **Teaches one topic to a new apprentice** and passes a final review by the community |

**Principle.** *Learning is complete only when you have taught someone else.* A skill known by one person is a skill that will be lost.

---

## P3.17 More common mistakes (add to sections 10 and P2.15)

27. Reading a book's "ounce" or "gr" without checking which one (P3.1.1).
28. Misreading a µg as mg, or a bare "U" as 0 (P3.1.6).
29. Using a household spoon or a "drop" as a drug measure (P3.1.2).
30. Making hand rub from 40 percent spirits and calling it 70 percent (P3.2.2).
31. Mixing bleach with vinegar, ammonia or acids (P3.2.3).
32. Burning sulfur in a closed room "to disinfect" (P3.2.6).
33. Applying honey to a deep, closed or dirty wound without drainage (P3.3.2).
34. Concluding that a remedy works from five or six lucky cases (P3.4.3).
35. Running a "trial" in which the clinician chooses who gets the new treatment (P3.4.2).
36. Withholding a known effective treatment to run a trial (P3.4.4).
37. Copying a dose, a purge or a bleeding from an old book (P3.5).
38. Expecting a "1000x" dry lens to show bacteria (P3.6.1).
39. Believing a 0.5 mm bead gives clear 670x (C12).
40. Reading a checkerboard to call every "clump-free" person O (C11).
41. Calling a patient's group when forward and reverse typing disagree (P3.9.2).
42. Using whole blood from an O donor in large volume without cross-matching (P3.9.3).
43. Trusting a sterilizer that has never been checked with a growth test (P3.10.3).
44. Putting a sealed jar or a flammable-residue container in a pressure cooker (P3.10.4).
45. Spraying ethyl chloride or ether near a stove or lamp (P3.11.1).
46. Ignoring laryngospasm and ramping up the ether (P3.11.2).
47. Giving aspirin to a feverish child (P3.7.2).
48. Using a salvaged instrument without a dated test tag (P3.14).
49. Calling a persistent trace of urine protein a disease, or ignoring protein plus high blood pressure in pregnancy (P3.8).
50. Treating a vaccine as safe because it "looks fine" after it has frozen (P3.12.1).

---

## P3.18 Updated cross-references (add to P2.16)

| Topic | Where |
|---|---|
| Alcohol, distillation, safe spirits | Vol 4 Ch 6 |
| Bleach dilutions for daily use | Vol 3 Ch 1 |
| Lens principles and spectacles | Vol 7 Ch 4 section 4 |
| Hydrometers, balances, measurement | Vol 7 Ch 1-2 |
| Consent, who decides for the unconscious, ethics of trials | Vol 8 Ch 2 and Vol 8 Ch 6 |
| Deficiency diseases and foods | Vol 2 Ch 4; Vol 3 Ch 3 |
| Pre-eclampsia, newborn, cord care | Vol 3 Ch 4 |
| Humane care for mental illness | Vol 3 Ch 6 |
| Salvaging supplies; insulin and vaccine losses | Vol 9 Ch 6 |
| Home canning and botulism (why pressure matters) | Vol 2 Ch 3 |
| Troubleshooting sterilizer failure | Vol 10 Ch 4 section 21 |
| Quick-reference cards | Vol 10 Ch 2 |
| Glossary of terms used here | Vol 10 Ch 3 |

---

## P3.19 Uncertainty register (updates to section 14 and P2.17)

| Item | Status after pass 3 |
|---|---|
| Blood-group checkerboard reading rule | **Corrected** (C11); the revised table is standard immunohaematology |
| Bead-microscope magnifications | **Corrected** (C12); the formula is standard optics; practical ceiling about 250-300x **[UNCERTAIN]** |
| Ether distance rule | **Reconciled** at 10 m (C13) |
| Depyrogenation temperature (about 250 °C, 30 minutes or longer) | **[VERIFY]**: laboratory practice; home ovens may not reach it |
| Dakin-type solution strength and buffer | History solid; modern working dilution and bicarbonate amount **[VERIFY]**; defer to Vol 3 Ch 1 |
| Chlorinated-lime available-chlorine range (25-35 percent) | **[UNCERTAIN]**; old stock is weaker |
| WHO hand-rub formulation quantities | **[VERIFY]** |
| Alcohol 60-80 percent effective range | Well supported; exact optimum depends on the organism |
| Fisher-test probabilities in P3.4.3 | Computed exactly: 5/6 vs 2/6 = 0.24; 8/10 vs 3/10 = 0.07; 16/20 vs 8/20 = 0.02; 30/30 vs 10/30 < 0.001 |
| Figures from Boston 1721, Nightingale 1855, Washington 1799 | Historical sources differ; shown as ranges **[UNCERTAIN]** |
| Protein grades in g/L | **[UNCERTAIN]** |
| Specific-gravity corrections for sugar and protein | **[UNCERTAIN]** |
| Spore survival at 100 °C (tetanus, botulism) | **[UNCERTAIN]**; strain and medium dependent |
| Ice-salt mixture temperature | **[UNCERTAIN]**; depends on proportions |
| Laryngospasm duration | **[UNCERTAIN]** |
| Vaccine heat and freeze categories | General pattern; **[UNCERTAIN]** for individual products |
| Oximeter normal range at altitude | **[UNCERTAIN]** |
| BP gauge leak tolerance | **[VERIFY]** |

---

## P3.20 Revision pass 3 log

**Date of revision:** 2026-12-02. **Method:** re-read the main chapter and the pass-2 addendum for logical and factual faults; checked the blood-group logic by hand against all four groups; recomputed optics formulas, conversion tables, dilution arithmetic and Fisher exact probabilities by script; wrote this companion. **Nothing from earlier passes was cut.**

**Errors fixed (C11-C16):** checkerboard reading rule for groups O and AB; bead-microscope magnifications; ether-distance rule reconciled; ether-vapour test warning; pyrogen/depyrogenation gap in the sterile-fluid advice; hair-as-ruler, bile foam, water-manometer height, sulfur indicator reading and oil-as-coverslip clarifications.

**Added (P3.1-P3.19):** units and abbreviations for old books and foreign instruments; antiseptic and chlorine arithmetic, Dakin history, hand rub, sunlight, and a plain refusal of fumigation; a step-by-step honey and sugar dressing protocol and Paré's story; **how to test a remedy fairly** with real historic experiments and exact small-number probabilities; a field guide to pre-1900 advice that harms; microscope resolution, field-of-view and lighting; thermometer boiling-point table, fever care and chart patterns; urinalysis collection, grading and combined-finding table; forward and reverse blood typing, donor choice and the walking blood bank; sterility tests, an emergency hot-air sterilizer and a never-sterilize list; cold anesthesia, ether complications and the watcher's script; vaccine heat and freeze categories and the numbers and ethics of variolation; deficiency-disease table with the historic proofs; salvage-equipment function tests; four new cards (J-M); a twelve-month apprenticeship; further common mistakes; updated cross-references and uncertainty register.

**Deliberately omitted (unchanged policy):** pathogen culture beyond the harmless indicator coccus, vaccine and antitoxin production, ether, chloroform and nitrous oxide manufacture, toxin extraction, drug doses.

**Still to do for a later pass**
- Illustrated plates: worm eggs, red and white cells, bacteria shapes, mites and fungus, blood-typing and checkerboard grids, a pack-wrapping diagram, cuff position, an ice-point and boiling-point set-up.
- Test C4, P2.1.5 and P3.10.2 against a real gauge, real indicator tubes and a real fire-heated pot at the community's own elevation.
- Fold C1-C16 into the main chapter at assembly; renumber P2 and P3 sections into one sequence.
- One-page ether-emergency flowchart for Vol 10 Ch 4 (P2.7.6, C10, P3.11.2 supply the content).
- Cross-check TB and acid-fast wording against Vol 3 Ch 1-2.
- Confirm Dakin/bleach working dilution and bicarbonate amount with Vol 3 Ch 1.
- Consider a short companion on eye and dental diagnostics if Vol 3 Ch 5 does not cover them.

*Revision pass 3 complete. Next: Revision pass 4, or fold the addenda into the main chapter at assembly.*
