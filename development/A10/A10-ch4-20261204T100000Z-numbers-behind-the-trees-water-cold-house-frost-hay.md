# A10 Chapter 4 supplement A — The numbers behind the troubleshooting trees: water treatment, cold house, frost, hay and grain moisture

Status: DRAFT, calculation-checked by the author in code (review/calc/a10_ch4_numbers_behind_trees.py, output in a10_ch4_numbers_behind_trees.out.txt). Source-supported only where a source is named below with the date it was read; every other figure is marked UNVERIFIED. Not specialist-reviewed, not field-tested, no print proof. Additive: Vol10 Chapter 4 is unchanged. Supplements Vol10 Ch4 §1.2–1.4, §17, §19, §25.1–25.2. Nothing here is medical or engineering certification.

## 1. Purpose
Vol10 Ch4 tells a tired person what to do in a fixed order. Each tree rests on a number: drops of bleach per litre, a teaspoon of alum, a depth of sand, a snow depth at which to rake the roof, a moisture level at which hay may ignite. This supplement (a) turns each number into a formula the reader can rerun on paper, (b) shows what happens to the result when the reader's tools differ from the author's (a larger drop, a stronger bleach), (c) compares each number with a public source where one could be read, and (d) states where the tree's number is only a starting point that the reader must test.

## 2. Principles
1. A dose is a mass of active ingredient per litre, never "a few drops". Drops are only a measuring device, and a drop is not a fixed volume.
2. When a tree number and a public-health number differ, the safer direction wins until the reason is understood.
3. Every conversion is derived from a definition or a named source. Where a physical constant is quoted from textbook memory it is labelled so.
4. A number that is right for one condition (clear water, bales, a 25 m² room) is wrong outside it. Each table states its range.
5. A test the reader can do with household things beats a figure they must trust (jar test, level-fall test, hand-probe, weighing a sample).

## 3. Prerequisites
Arithmetic with decimals. The ability to measure a small volume (a teaspoon of known size, or a measured 1 mL). Vol10 Ch4 §1, §17, §19, §25 open beside this text; Vol10 Ch2 §2 (water per person) and this volume's Ch2 supplements for firewood and conversions.

## 4. Materials and tools (and how to make them)
- Dropper or bottle with a small nozzle. **Make a 1 mL calibration:** a clean teaspoon holds 4.93 mL (US) — level, count how many teaspoons fill a container of known volume, or use a measured 10 mL syringe or medicine cup. Count drops falling into 1 mL (or into a 5 mL teaspoon and divide by 4.93). Record "n drops per mL" on the bottle with a label. Substitution: drip from a straw or a split-stem nozzle held at a fixed angle; calibrate it the same way.
- Two clean containers of known volume (a 1 L jar, a 20 L pail marked with a stick) and a stirring stick.
- Six clear glass jars (jar test), a pencil and paper.
- A kitchen scale or balance (see A04, A02) for weighing alum, or a measured teaspoon and the density test in §7.
- A thermometer reading to 1 °C for water and hay (Ch2 supplement B §4 shows how to check one).
- For hay: an iron rod 1.5–2 m long with a point (how to forge or substitute: A04), and gloves.
- Substitution rule: no part of this chapter ends at "buy a measuring device". Each device above can be made from a glass jar, a spoon, a stick and a counted number of drops.

## 5. Conditions
- **Standard:** bleach with a printed strength, a dropper or mL syringe, a scale, an unbroken supply of jars. Use the tables directly.
- **Resource-constrained:** bleach of unknown strength, no dropper. Calibrate a nozzle by counting drops per mL; use the smell test (§6.5) to confirm; use boiling whenever fuel allows.
- **Emergency:** no measuring device at all. Boil clear water for a full minute. If boiling is impossible, treat with bleach by the smell test with extra care, and say in writing what you did.
- **Last resort:** water of doubtful origin, no boiling, no bleach. Settle, filter, store it a day, then use it only if the alternative is going without, and treat the person who drinks it as at risk (A03).

## 6. Water: disinfection (Vol10 Ch4 §1.4)

### 6.1 What the tree says and what it assumes
Vol10: 5 % bleach, **2 drops per litre** clear and warm, wait 30 minutes; **4 drops per litre** and wait 60 minutes if cloudy or colder than about 5 °C; add a second dose if there is no faint chlorine smell after waiting. It does not state the size of a drop.

### 6.2 Formula
C = n × v × S ÷ V, where C is the dose (mg of available chlorine per litre), n the number of drops, v the drop volume (mL), S the strength in mg per mL (a label of p % is taken as 10 × p mg/mL; whether the label is by mass or by volume is not stated on most bottles and changes the answer by up to about 7 %, UNVERIFIED), V the water volume (L).

Worked example. Dropper that gives 20 drops per mL (v = 0.05 mL), 5 % bleach (50 mg/mL), 1 L: C = 2 × 0.05 × 50 ÷ 1 = **5.0 mg/L**. Same bleach, a dropper giving 10 drops per mL (v = 0.1 mL): C = **10 mg/L**. Same dropper as the first, 8.25 % bleach: 8.25 mg/L.

### 6.3 What the public sources say (read 2026-12-03)
- CDC, "How to Make Water Safe in an Emergency" (reviewed 19 Sep 2024): bleach 5–9 %; per litre 2 drops, equal to **0.1 mL**; double the amount if the water is cloudy, murky, coloured or very cold; stand at least 30 minutes; boil 1 minute, 3 minutes above 6,500 feet (1,981 m); solar disinfection 6 hours in sun or 2 days if cloudy, clear water only.
- Health Canada, "Food and drinking water safety in an emergency" (modified 2026-05-08): about 2 drops, stated as **0.2 mL**, of unscented 5.25 % bleach per litre; stir; 30 minutes.
- HealthLink BC: 2 drops (0.1 mL) of about 5.25 % bleach per litre, 30 minutes (excerpt only).
- Result: two public sources give the same two drops but different volumes (0.1 and 0.2 mL), a factor of two in dose (5 mg/L against 10.5 mg/L at 5.25 %). That is the same ambiguity as the drop size above. Vol10's own doubling for cloudy water (4 drops, 60 minutes) is more cautious than CDC, which doubles the dose but keeps 30 minutes; keep Vol10's longer wait.
- Not verified this run: WHO's guideline value for chlorine in drinking water (recalled as 5 mg/L), contact time versus temperature (Ct), the decay rate of stored bleach.

Table 6.1 — Dose in mg/L for 2 drops per litre (4 drops doubles every cell)
| Drop volume (mL) | 3 % | 5 % | 5.25 % | 6 % | 8.25 % |
|---|---|---|---|---|---|
| 0.03 (about 33 drops/mL) | 1.8 | 3.0 | 3.2 | 3.6 | 5.0 |
| 0.05 (20 drops/mL) | 3.0 | 5.0 | 5.3 | 6.0 | 8.3 |
| 0.10 (10 drops/mL) | 6.0 | 10.0 | 10.5 | 12.0 | 16.5 |

Reading the table: a small-nozzle bottle (0.03 mL) at 5 % gives 3 mg/L, 40 % below the CDC figure; a large-drop dropper gives double. Plate A10-P04 draws the same numbers.

Table 6.2 — Drops needed per litre for a 5 mg/L target (n = 5 ÷ (v × p × 10))
| Strength | v = 0.03 | v = 0.05 | v = 0.10 |
|---|---|---|---|
| 5 % | 3.3 | 2.0 | 1.0 |
| 5.25 % | 3.2 | 1.9 | 0.95 |
| 6 % | 2.8 | 1.7 | 0.83 |
| 8.25 % | 2.0 | 1.2 | 0.6 |

Table 6.3 — Volume of 5 % bleach for large volumes (5 mg/L; the 10 mg/L column is for cloudy or cold water after settling)
| Water | 5 mg/L | in teaspoons | 10 mg/L |
|---|---|---|---|
| 1 L | 0.10 mL | 0.02 | 0.20 mL |
| 4 L | 0.40 mL | 0.08 | 0.80 mL |
| 20 L pail | 2.0 mL | 0.41 | 4.0 mL |
| 200 L barrel | 20 mL | 4.1 | 40 mL |
| 1,000 L cistern | 100 mL | 20 | 200 mL |

Rule for a stronger or weaker bleach: dose volume = table volume × 5 ÷ p.

### 6.4 Dilutions used elsewhere in Vol10
- 0.5 % (spills and surfaces) = 1 part 5 % bleach + 9 parts water. 0.05 % (routine rinses) = 1 part + 99 parts. From 6 % bleach: 1 + 11 and 1 + 119. From 8.25 %: 1 + 15.5 and 1 + 164. 0.5 % is 5,000 mg/L; 0.05 % is 500 mg/L.
- Health Canada's surface mix (5 mL in 750 mL of 5.25 % bleach) is 348 mg/L (0.035 %): weaker than Vol10's 0.05 %, so the two are not the same recipe. Use the stronger one for visible contamination only after cleaning the surface, and rinse food-contact surfaces.
- Never mix bleach with ammonia, vinegar or other cleaners (Vol10 and Health Canada agree).

### 6.5 Check that it worked
After the wait, the water should smell faintly of chlorine. No smell means the dose was used up by dirt (settle and filter first) or the bleach is weak: add the same dose again, wait 15–30 minutes, smell again. A strong smell means too much: let it stand open or pour between containers. This test does not prove the water is safe; it shows only that some chlorine is left.

### 6.6 Boiling and altitude (Vol10 Ch4 §1.4)
CDC: 1 minute, 3 minutes above 6,500 ft = 1,981 m. Vol10's "above about 2,000 m" agrees. Water boils below 100 °C at altitude: Table 6.4 (standard-atmosphere pressure and the Antoine equation for water; constants are textbook values not fetched this run).
| Height (m) | Pressure (kPa) | Boiling point (°C) |
|---|---|---|
| 0 | 101.3 | 100.0 |
| 650 | 93.8 | 97.8 |
| 1,000 | 89.9 | 96.7 |
| 1,500 | 84.6 | 95.0 |
| 1,981 | 79.7 | 93.4 |
| 2,500 | 74.7 | 91.7 |
Use this to check a thermometer on a rolling boil (Ch2 supplement B), and to show why central Alberta (650–1,000 m) needs no extra boil time. Weather changes the boil by about 0.3 °C.

## 7. Water: coagulation with alum (Vol10 Ch4 §1.2) — a gap

Vol10: "usually 1/4 to 1/2 level teaspoon per 10 litres [?], test with a small jar first".

Formula: dose (mg/L) = teaspoons × 4.93 mL × bulk density (g/mL) × 1,000 ÷ litres. The bulk density of powdered alum is UNVERIFIED; 0.7–1.1 g/mL is a guess to show the spread.

Table 7.1 — Dose in mg/L by teaspoons per 10 L
| tsp per 10 L | ρ = 0.7 | ρ = 0.9 | ρ = 1.1 |
|---|---|---|---|
| 1/32 | 11 | 14 | 17 |
| 1/16 | 22 | 28 | 34 |
| 1/8 | 43 | 55 | 68 |
| 1/4 (Vol10 low) | 86 | 111 | 136 |
| 1/2 (Vol10 high) | 173 | 222 | 271 |

Comparison (excerpts read 2026-12-03): jar tests in a state training document and two studies gave best floc at about **18–24 mg/L** (one plant document: 20 mg/L); the jar-test papers use 5–30 mg/L series. Vol10's range is about 5.5–11 times that at ρ 0.9 (111–222 mg/L), and 4–14 times across the density guess — wasteful, bitter, and it adds more aluminium than needed. Very turbid flood water may need more than a clear river, which is why the tree says to test. The proposed correction (C-A10-13): start the jar test at about 1/32–1/8 teaspoon per 10 L and go up only if floc will not form.

Which alum? Pickling alum is potassium alum, KAl(SO₄)₂·12H₂O (M = 474.4 g/mol, 5.7 % aluminium by mass from the script); water-treatment alum is aluminium sulfate, Al₂(SO₄)₃·14H₂O (M = 594.3, 9.1 % Al). For the same aluminium you need 1.60 g of potassium alum per 1 g of aluminium sulfate. Atomic weights are standard textbook values. A different hydration level changes this; check the label.

**Jar test (no instruments).** Dissolve 1 g of alum in 1 L of clean water: 1 mL of this stock has 1 mg of alum. Put 1 L of the cloudy water in each of six jars. Add 0, 5, 10, 20, 40 and 80 mL of stock (0, 5, 10, 20, 40, 80 mg/L), stir fast for 1 minute, slowly for 10 minutes, then stand 1–2 hours. The jar with the clearest water above settled floc and the smallest dose is the dose. Scale to the barrel: dose mg/L × litres ÷ 1,000 = grams of alum; dissolve in a litre first, then stir in. If no scale exists, use the density test: weigh a teaspoon of alum by balancing against measured water (1 mL = 1 g) on a hand-made balance (A04).

Still to do after coagulation: settle, decant, filter, then disinfect (Section 6). Alum does not kill germs and lowers pH slightly (effect size unverified).

## 8. Water: slow sand filter (Vol10 Ch4 §1.3)

Vol10 stack: 5–10 cm standing water, 60–100 cm sand, 10–15 cm fine gravel, 10–15 cm coarse gravel. Sources read as excerpts 2026-12-03 (review in PMC, 2023; a state technical brief; a Canadian water-works fact sheet; a design guide): bed depth 0.6–1.0 m (minimum 0.7 m of sand in two sources), filtration rate **0.1–0.4 m/h** (the PMC table gives 0.1–0.3), effective sand size 0.1–0.3 mm, supernatant 0.5–1.0 m, support gravel 0.3–0.5 m. Result: Vol10's sand depth agrees with the range; its standing water (5–10 cm) and gravel (20–30 cm) are below the full-size range. A small household filter with 5 cm of water is a known smaller design, but this book does not state the source, so keep it UNVERIFIED and see Section 8.4.

### 8.1 Sizing formula
Area A (m²) = Q ÷ v, where Q is the flow in m³/h and v the filtration rate. Diameter d = √(4A ÷ π). Sand volume = A × depth.

Table 8.1 — Filter size for 20 L per person per day, continuous 24-hour operation
| People | Q (m³/h) | A at 0.1 m/h (m²) | d (m) | A at 0.2 (m²) | A at 0.4 (m²) | Sand at 0.8 m, v = 0.1 (m³) |
|---|---|---|---|---|---|---|
| 4 | 0.0033 | 0.033 | 0.21 | 0.017 | 0.008 | 0.03 |
| 10 | 0.0083 | 0.083 | 0.33 | 0.042 | 0.021 | 0.07 |
| 30 | 0.025 | 0.25 | 0.56 | 0.125 | 0.062 | 0.20 |
| 100 | 0.083 | 0.83 | 1.03 | 0.42 | 0.21 | 0.67 |
| 300 | 0.25 | 2.5 | 1.78 | 1.25 | 0.62 | 2.0 |

Example: a 200 L barrel about 0.57 m across has 0.255 m². At 0.1 m/h it passes 25.5 L/h, 612 L in 24 hours (30 people at 20 L). If it can be fed only 10 hours a day, 255 L (12 people). Use the lower rate (0.1 m/h) first; a filter that runs too fast does not clean (Vol10 §1.3 table agrees).

### 8.2 Test the rate with no instruments
Stop the feed. Mark the water level with a stick. Time one hour. Fall in cm per hour ÷ 100 = v in m/h. Target 10–40 cm/h. Slower than 10: scrape the top 1–2 cm of sand (Vol10 §1.3). Faster than 40 and the water not clear: finer sand, deeper bed, throttle the outlet. A 5–10 cm layer disappears in 0.1–1 hour of unfed flow, so keep the feed running or the sand dries.

### 8.3 What the filter does not do
Removal of bacteria was reported above 96–99 % in the lab study excerpted; viruses and chemicals are not reliably removed. Always disinfect afterward (Vol10 agrees).

### 8.4 Proposed note (C-A10-14, not a correction)
Add the rate (0.1–0.4 m/h), state that 5–10 cm of standing water is a small-filter compromise and that 0.5–1 m is the full-size figure, and add the sizing table. Plate A10-P05 draws the Vol10 stack beside the literature ranges (not to scale).

## 9. Cold house numbers (Vol10 Ch4 §17)

### 9.1 Snow load
Design 2.0 kPa = 2,000 ÷ 9.80665 = 203.9 kg/m² (the code value for any site is UNVERIFIED here). Vol10: rake when settled snow nears 60 cm "about 150 kg/m²", i.e. snow at 250 kg/m³: 0.6 × 250 = 150 kg/m² = 1.47 kPa = 74 % of the design load. Depth that reaches 2.0 kPa: 2.04 m at 100 kg/m³ (fresh), 1.02 m at 200, 0.82 m at 250, 0.68 m at 300 (wet). Drifts 2–3 times average at 60 cm average depth: 300–450 kg/m², more than the design. Result: the 60 cm trigger is reasonable for settled snow and too slow for wet or drifted snow. Weigh a cut block: a 0.3 × 0.3 × depth block times density, or cut a 10 × 10 cm column and weigh it (kg ÷ 0.01 m² = kg/m²).

### 9.2 Moisture and ventilation
Vol10: a family adds 5–10 L of vapour a day [?]; target 30–40 % indoor humidity in winter. Method: vapour density ρᵥ = 100 × RH × eₛ ÷ (461.5 × T) in g/m³ using the Magnus formula for saturation pressure eₛ (hPa) = 6.112 exp(17.62 t ÷ (243.12 + t)). At 20 °C and 40 % RH, 6.9 g/m³. Outdoors at −20 °C and 70 %, 0.75; at −33 °C and 70 %, 0.24 (Magnus over water, slightly high at those temperatures; 70 % is an assumption).
Fresh air needed to carry the vapour out = litres per day × 1,000 ÷ (indoor − outdoor g/m³) ÷ 24:

| Vapour (L/day) | Outdoor | Air needed (m³/h) | Heat to warm it (W) | Air changes/h, 60 m³ room |
|---|---|---|---|---|
| 5 | −20 °C | 34 | 455 | 0.57 |
| 10 | −20 °C | 68 | 909 | 1.13 |
| 5 | −33 °C | 31 | 556 | 0.52 |
| 10 | −33 °C | 63 | 1,112 | 1.04 |
(Heat = 1.2 kg/m³ × 1,005 J/kg·K × flow × temperature difference.)
Meaning: venting off a family's vapour at 40 % RH costs 0.45–1.1 kW, against about 2 kW for a tight room at design cold (Vol10 §17). That is why the tree puts "cut the sources" (cover pots, dry washing in a cool room, fewer open kettles) next to "vent 2 cm". Either target 40 % with rarely-open-boiling, or accept higher humidity with a vapour barrier on the warm side; the book's 30–40 % target at −33 °C may not be reachable by venting alone. UNVERIFIED: moisture sources.

Roof vent 1 part in 300 of ceiling area (Vol10 [?]): a 25 m² ceiling needs 833 cm², about 29 cm square, split between eaves and ridge.

### 9.3 Units of insulation
Vol10 uses "R-4 to R-8" for shutters and "R-40 to R-50" for ceilings. These are imperial R (ft²·°F·h/Btu). 1 R = 0.1761 RSI (m²·K/W): R-4 = 0.70, R-8 = 1.41, R-40 = 7.04, R-50 = 8.81 RSI. Anyone who reads R-40 as RSI 40 will buy the wrong thing; write the unit every time.
Window example (single glazing about R-1, an assumed value; ΔT 50 K): bare 284 W/m². With a shutter of R-4 (total R-5) 57 W/m² (80 % saved); R-8 (R-9) 31.5 W/m² (89 % saved). Plus a draught-tight fit, which matters as much (§17.2).

### 9.4 Clearances and egress
- Vol10 stove clearance 45 cm unprotected, about 15 cm with a shield and a 2.5 cm vented air gap [?]. 18 in = 45.7 cm and 6 in = 15.2 cm, a one-third rule (a 67 % reduction). These match the figures I recall from NFPA 211 and the Canadian solid-fuel standard, but I did not open either document: UNVERIFIED. The A01 stove chapter (development/A01) carries the draught and clearance work.
- Egress window 50 × 65 cm = 0.325 m². I recall the National Building Code of Canada asking for 0.35 m² with no side shorter than 380 mm for bedroom windows. NOT opened: UNVERIFIED, flagged (C-A10-15) for X4 to confirm; if right, the Vol10 size is slightly small, and 50 × 70 cm = 0.35 m² clears it.

## 10. Frost and ice (Vol10 Ch4 §19)
- Weep hole 0.3 m below frost depth: 2.4 + 0.3 = 2.7 m. Agrees. The 2.4 m frost depth is the Vol10 planning figure (UNVERIFIED; depends on snow cover and soil).
- Ice thickness check (Stefan's law): h = c √FDD, FDD in °C·days below freezing, c = √(2 k × 86,400 ÷ (ρ L)) = 0.0352 m/√(°C·day) with k = 2.2 W/m·K, ρ = 917 kg/m³, L = 334 kJ/kg (textbook values, not fetched). FDD 100 → 0.35 m; 300 → 0.61; 500 → 0.79; 800 → 1.00; 1,200 → 1.22; 1,800 → 1.49 m. Vol10's "ice 0.6–1 m on dugouts" corresponds to 290–806 FDD of bare-ice growth; snow on the ice reduces growth, so a thicker winter is plausible, and thick ice is not a safe-ice rating (B01 deals with load).

## 11. Hay and grain moisture (Vol10 Ch4 §25)

### 11.1 Hay
Vol10: damp hay "above about 20 % moisture [?]" heats and can ignite. Sources read as excerpts 2026-12-03: NDSU Extension says hay is a fire hazard at **20 % or higher in small stacked bales and more than 18 % in large square or round bales**; SDSU Extension says spontaneous combustion can occur at interior bale temperature of **170 °F (76.7 °C)**; a Welsh fire-service page says heating occurs above 15 % moisture and normally peaks at 125–130 °F (51.7–54.4 °C) within three to seven days. Result: 20 % is right for small bales and 2 points high for large stacks; 15 % is where heating starts. Proposed note C-A10-16.
Vol10's hand test (a core too hot to hold for a few seconds) corresponds to about 50 °C or more (UNVERIFIED), which is above the normal peak; treat it as an alarm, not as a measurement. Do the iron-rod probe on a schedule for the first six weeks after stacking, and pull the stack apart outdoors before the core is too hot to hold.

### 11.2 Drying and weighing
Mass after drying M₂ = M₁ (1 − w₁) ÷ (1 − w₂). Water to remove = M₁ − M₂.
- Hay 1,000 kg from 25 % to 15 %: 882 kg; 118 kg of water leaves.
- Grain 1,000 kg from 17 % to 13 % (Vol10 target): 954 kg; 46 kg water. To 14.5 %: 971 kg; 29 kg.
- Grain 1,000 kg from 20 % to 14 %: 930 kg; 70 kg.
- A 20 kg bale holds 4 kg of water at 20 %, 3 kg at 15 %, 2.4 kg at 12 %.
**Moisture without a meter.** Weigh 500 g of the sample (m₀), dry it on a rack at a low oven or the warm edge of a stove until two weighings an hour apart agree (m_d), then w = (m₀ − m_d) ÷ m₀. Example: 500 g to 435 g is 13.0 %. The test is crude for oily seeds and with scorching.
The grain target in Vol10 (13 %) was not compared this run; A02 (C-A02-5) records Alberta Agriculture maximums for straight-grade seed (wheat 14.5 %), and the lower planning value stands.

### 11.3 Entering a bin, cistern or tank (Vol10 Ch4 §25.5)
Air exchange time t = n × V ÷ Q. Example: a 10 m³ tank, a fan moving 0.1 m³/s, n = 5 changes: 500 s = 8.3 minutes; n = 3: 5 minutes. Vol10 asks for 15 minutes (an hour for a closed tank); that is more than the formula gives for a good fan, and less for a weak one or a tank with dead pockets. The number of changes needed is UNVERIFIED. Treat time as a minimum and keep the rope, second person and outside watcher (Vol10). Never rely on a candle or a smell.

## 12. Principles for four operating conditions (summary table)
| Task | Standard | Resource-constrained | Emergency | Last resort |
|---|---|---|---|---|
| Disinfect water | Label strength, calibrated dropper, 30 min, smell check | Calibrate nozzle by drops per mL | Boil 1 min | Settle, filter, stand a day, then drink only if no alternative |
| Coagulate | Jar test with weighed stock | Jar test with a measured teaspoon | Settle 12–24 h, cloth filter | Pour off the top without stirring |
| Sand filter | 0.1 m/h, 0.7+ m sand, fed continuously | Barrel filter 5–10 cm water, check rate | Layered cloth and sand, boil | Settle and boil |
| Snow load | Weigh a column | Depth × 250 kg/m³ | Rake at 60 cm | Prop and watch the roof |
| Hay heating | Probe on schedule, moisture by drying | Probe by hand | Break the stack outdoors | Move and wet in small piles |

## 13. Verification and inspection
- Dropper calibrated: count drops per mL three times; record the mean and the spread.
- Dose: smell test after 30 minutes; repeat with each new bleach bottle (strength falls with age and heat; the rate is UNVERIFIED).
- Filter: level-fall rate measured monthly; turbidity by the jar clarity test.
- Roof: snow column weighed after every storm over 30 cm.
- Hay: probe temperatures logged in the local log (Vol10 Ch4 §28).

## 14. Failure modes and troubleshooting
| Failure | Cause | Fix |
|---|---|---|
| No chlorine smell after 30 min | Weak or old bleach, dirty water, tiny drops | Settle, filter, calibrate, repeat the dose |
| Strong chlorine taste | Large drops or strong bleach | Recompute with Table 6.1; let stand open |
| Alum water bitter, milky | Too much alum; wrong alum | Jar test; lower dose; check the type |
| Filter output cloudy | Too fast, unwashed sand, unripened bed | Throttle; wash sand; run to waste |
| Filter rate falls | Clogged top | Scrape 1–2 cm; wash |
| Frost in walls, damp | Vapour too high, no barrier, air leaks | §9.2; Vol10 §17.3 |
| Hay warm after weeks | Moisture over 15–20 % | Probe, break stack outdoors |

## 15. Maintenance, resource use, environmental limits
- Bleach: store cool, dark, sealed, away from acids and ammonia; one bottle treats thousands of litres (a 1 L bottle of 5 % bleach holds 50 g of chlorine = 10,000 L at 5 mg/L).
- Alum: dry, sealed.
- Filter: a ripened bed is never washed whole; scrape only the top.
- Cold: bleach and filters freeze; keep indoors in winter; Vol10 §19.
- Resource: all figures are for central Alberta; ice, frost, snow and hay moisture differ elsewhere.

## 16. Risks
Bleach burns skin and eyes and gives off chlorine gas with acids or ammonia; use gloves, ventilate, label containers. Overdosed water is unpleasant but a smaller risk than underdosed water. Alum and iron-rod probes are low-risk; hay and grain bins are fire, collapse and suffocation hazards; the roof rake is a fall hazard. This chapter gives planning arithmetic; it does not replace local health, building or fire authorities, and nothing here has been reviewed by a specialist.

## 17. Cross-references
Vol10 Ch4 §1, §17, §19, §25, §28; Vol10 Ch2 §2 (water), §4.4 (dew point; supplement B); A10 Ch2 supplement A (firewood); A10 Ch1 supplement (timeline); A01 stove, chimney and CO chapter; A02 grain and root storage (moisture, C-A02-5); A03 disinfectant arithmetic (bleach, hypochlorite); A04 tools; A05 (wells, water); A06 (roof loads); B01 (ice); B04 (dew point and walls).

## 18. Corrections proposed (additive; originals retained)
C-A10-13 drop size and dose ambiguity (§6); C-A10-14 alum dose (§7); C-A10-15 sand filter parameters note and egress window flag (§8, §9.4); C-A10-16 hay moisture threshold by bale type (§11.1); C-A10-17 R-value units (§9.3). Logged in registers/CORRECTION-REGISTER.md as Proposed.

## 19. Sources and verification status
Read 2026-12-03: CDC, How to Make Water Safe in an Emergency (page reviewed 2024-09-19, read in full); Health Canada, Food and drinking water safety in an emergency (modified 2026-05-08, read in full); HealthLink BC, Disinfecting drinking water (excerpt); California State Water Board "Jar Testing Made Easy", Oregon Health Authority drinking water training slides, a 2016 alum study, a PMC review of slow sand filters (2023), Oregon NESC slow-sand brief, WCWC fact sheet (all excerpts only, not read in full); NDSU Extension, "Preventing Hay Fires Due to Excessive Moisture", SDSU Extension, "Minimizing Hay Storage Loss From Heating or Fires", South Wales Fire and Rescue "Recommended Hay Storage" (excerpts only).
Not opened: NFPA 211, CSA B365, National Building Code of Canada, WHO guidelines, Canadian snow-load tables, forestry or frost-depth data, bulk density of alum, bleach decay data.
Verification level: Calculation-checked (author's own script, not independently re-run). Source-supported only for the CDC and Health Canada water figures and the NDSU/SDSU/Welsh hay figures; all else Draft/UNVERIFIED. No specialist review, no physical test, no print proof.

## 20. Figures
A10-P04 chlorine dose vs drop size and strength; A10-P05 slow sand filter section (development/illustrations/A10/). Both are monochrome, hand-built SVG from the script, rendered and viewed 2026-12-03.
