# A10 Chapter 2 supplement B — Per-person quantities, food arithmetic, dew point and safe-temperature table: re-checked

Status: DRAFT, calculation-checked in code; temperatures compared with the Health Canada chart (published 2024-06-04, read 2026-12-03). Not specialist-reviewed, not field-tested, no print proof. Supplements Vol10 Ch2 §2, §3.3, §4.1, §4.3 and §4.4. Original text is untouched; proposed corrections are C-A10-5 to C-A10-8 in registers/CORRECTION-REGISTER.md. Script: review/calc/a10_ch2_quantities_nutrition_temps_recheck.py (output in the matching .out.txt). Continues A10 supplement A (conversions, firewood, plank rule).

## 1. Purpose
Let a reader with paper only (a) trust or adjust the per-person water, food and cropland figures, (b) turn a food table in kcal into grams and kilograms per year and check it against the stated totals, (c) use the dew-point frost rule inside the range where it works, and (d) cook meat to the correct internal temperature, including the two entries in Vol10 Ch2 §4.1 that are lower than the Health Canada chart.

## 2. Principles
1. Energy in kilocalories divided by energy density gives mass. Mass per year = grams per day × 365 ÷ 1000.
2. A planning figure must state what it includes. A cropland figure with no loss factor is a best case.
3. Safe-temperature tables are set by the strictest credible source. When your table and a public-health chart disagree, use the higher value.
4. A rule of thumb is only used inside the range where it was checked.

## 3. Prerequisites
Basic arithmetic. A thermometer reading to at least 1 °C (a cooking or dairy thermometer; see §14 for making and checking one). Vol10 Ch2 §2–4 open beside this text.

## 4. Materials and tools (and how to make them)
- Pencil, paper, this table set. No power or network needed.
- Thermometer. Standard: a stem dial or digital thermometer. Resource-constrained: a liquid-in-glass thermometer checked at two fixed points: melting-ice slush (0 °C) and a rolling boil (100 °C at sea level; about 97 °C at 900 m, see Table 8.2). Substitution when none exists: use the time-and-appearance rules in §9, and cook to the safer side (more done).
- Weighing: kitchen scale, balance or steelyard (see A04, A02). Substitute a pail of known water volume (1 L water = 1 kg).

## 5. Conditions
- Standard: scale and thermometer available; use all tables directly.
- Resource-constrained: no scale; use pails, cups and counted items; accept ±15 % on quantities and cook meat longer.
- Emergency: no thermometer; cook poultry and any game until juices run clear and no pink remains in the thickest part, then hold at a full simmer a few minutes more. This is a weaker test than a thermometer. Use only when nothing better exists.
- Last resort: when fuel is short, cook small pieces (they reach temperature faster) rather than serving large pieces undercooked.

## 6. Water quantities (Vol10 Ch2 §2.1)
Sphere Handbook 2018 sets a minimum of 15 L per person per day for drinking, cooking and personal hygiene at household level, which it calls a survival-level allocation (Sphere Standards site and Handbook text read 2026-12-03). Vol10 plans 20 L, which is consistent and adds a margin.

Formula: V = N × q × t. V litres, N people, q litres per person per day, t days.
Worked example: 4 people × 20 L × 14 days = 1,120 L = 56 pails of 20 L = 5.6 barrels of 200 L. Vol10 states "six barrels", which is this figure rounded up. All its pail counts (80 L = 4 pails/day; 560 L = 28 pails/week) re-run exactly. **Agrees.**

## 7. Food arithmetic (Vol10 Ch2 §2.2–2.4)

Table 7.1 — Energy table re-run (density = mid-range of Vol10 §3.1)
| Source | kcal/day | Density used (kcal/kg) | Grams/day | kg/year | Vol10 states |
|---|---|---|---|---|---|
| Grain | 1,200 | 3,400 | 353 | 129 | ~350 g, 129 kg |
| Potatoes | 400 | 770 | 519 | 190 | ~520 g, 190 kg |
| Dry peas/beans | 300 | 3,400 | 88 | 32 | ~90 g, 32 kg |
| Fat | 200 | 8,750 | 23 | 8.3 | ~23 g, 8.3 kg |
| Listed total | 2,100 | | | | plus 300 unweighed = 2,400 |

Result: the table agrees within rounding. Vol10's "×1.10 × 1.25 = ×1.375" is exact (1.375). Example: 129 kg grain × 1.375 = 177 kg to store per adult-year of that energy share.

Annual plan check (Vol10 §2.2 "V2C4 plan, about 965,000 kcal"). Using the §3.1 mid densities (grain and legumes 3,400, roots 770, fat 8,750, milk 635 per L, sugar/honey 3,500):
150×3,400 + 30×3,400 + 100×770 + 15×8,750 + 200×635 + 10×3,500 = 510,000 + 102,000 + 77,000 + 131,250 + 127,000 + 35,000 = **982,250 kcal/year** = 2,691 kcal/day. This is 1.8 % above "about 965,000", which is inside the spread of the density ranges, so **agrees**. Note it is 12 % above the 2,400 kcal/day planning figure: the V2C4 plan carries a reserve, it is not a bare-minimum ration.

Village figure: 100 people × 2,400 × 365 = 87.6 million kcal/year. **Agrees.** At 2,260 kcal/day the figure is 82.5 million.

Nutrient shares (re-run for a 2,400 kcal day): fat 20–30 % = 480–720 kcal = 53–80 g (9 kcal/g); protein cap one third = 800 kcal = 200 g (4 kcal/g); protein 0.8–1.2 g/kg for a 70 kg adult = 56–84 g = 9–14 % of calories. Vol10's rules are consistent with each other.

### 7.2 Cropland per person (Vol10 §2.4) — a gap
Vol10 gives staple cropland of 0.1–0.15 ha per person "good year, hand scale" and plan double in year one. Formula: A = (E × 365 × L) ÷ (Y × d), with E kcal/day, L the loss and reserve factor, Y yield kg/ha, d kcal/kg.

Worked example (all calories from wheat, E = 2,400, d = 3,400):
- Without losses, 1,345 kg/ha (20 bu/ac): A = 876,000 ÷ (1,345 × 3,400) = 0.192 ha. At 2,018 kg/ha (30 bu/ac): 0.128 ha.
- With the §2.2 factor L = 1.375: 20 bu/ac gives **0.263 ha**; 30 bu/ac gives **0.176 ha**; 15 bu/ac (1,009 kg/ha) gives **0.351 ha**.

So 0.1–0.15 ha is reachable only with yields at or above about 30 bu/ac with no storage reserve, or with a high-yield mixed diet (potatoes yield more energy per hectare, not tested here). For wheat-based planning at central-Alberta hand-scale yields use 0.25–0.35 ha, close to the village figure of 0.25–0.4 ha in the same table. See correction C-A10-6. The potato and mixed-crop yield figures were not checked in this run.

## 8. Temperature, pressure and altitude

Table 8.1 — Conversions used in Vol10 Ch2 §4 (°F = °C × 9/5 + 32; all re-run)
| °C | °F | °C | °F |
|---|---|---|---|
| −20 | −4 | 74 | 165.2 |
| 4 | 39.2 | 80 | 176 |
| 35 | 95 | 82 | 179.6 |
| 37 | 98.6 | 85 | 185 |
| 60 | 140 | 116 | 240.8 |
| 63 | 145.4 | 121 | 249.8 |
| 70 | 158 | 160 | 320 |
| 71 | 159.8 | 170 | 338 |

Pressure: 15 psi = 103.4 kPa; 11 psi = 75.8 kPa; 12 psi = 82.7 kPa. Vol10's 103, 76, 83 agree.

Table 8.2 — Boiling point of water against altitude (standard atmosphere pressure; Antoine equation; my calculation, not checked against a table)
| Altitude m | Pressure kPa | Boils at °C |
|---|---|---|
| 0 | 101.3 | 100.0 |
| 650 | 93.8 | 97.8 |
| 900 | 91.0 | 97.0 |
| 1,000 | 89.9 | 96.7 |
| 1,200 | 87.7 | 96.0 |
| 2,000 | 79.5 | 93.4 |
Weather moves these by about ±0.5 °C. Use only to check a thermometer's boiling-point mark (§4), not for canning times. The canning values in Vol10 §4.3 were **not** checked in this run against a canning authority; keep their [UNCERTAIN] mark and follow the canner manual.

### 8.4 Dew point and frost (Vol10 §4.4)
Vol10 rule: dew point ≈ T − (100 − RH)/5, T in °C, RH in %. This is the Lawrence (2005, Bulletin of the American Meteorological Society) approximation, reported accurate to better than 1 °C for 0–30 °C and RH 50–100 % (abstract read 2026-12-03). Comparison with the Magnus formula (a = 17.62, b = 243.12):

Table 8.4 — Rule against Magnus (°C)
| T | RH | Rule | Magnus | Rule − Magnus |
|---|---|---|---|---|
| 5 | 80 | 1.0 | 1.8 | −0.8 |
| 10 | 60 | 2.0 | 2.6 | −0.6 |
| 15 | 60 | 7.0 | 7.3 | −0.3 |
| 20 | 80 | 16.0 | 16.4 | −0.4 |
| 20 | 40 | 8.0 | 6.0 | +2.0 |
| 25 | 40 | 13.0 | 10.5 | +2.5 |
Result: within 1 °C for RH ≥ 60 % in every row tested (all 20 temperature–RH pairs are in the .out file); at RH 40 % the rule reads up to 2.5 °C too high, and it reads **high** (the unsafe direction for frost: a dew point that is too high says "no frost"). State the limit: use the rule at RH ≥ 50 %; below that, subtract 1–2 °C (correction C-A10-8).

## 9. Safe internal temperatures: comparison with Health Canada
Source: Health Canada, "Safe cooking temperatures", published 2024-06-04, read 2026-12-03 (canada.ca). Reading is the thickest part, not touching bone.

Table 9.1
| Food | Vol10 Ch2 §4.1 | Health Canada chart | Result |
|---|---|---|---|
| Poultry pieces, ground poultry, stuffing | 74 °C | 74 °C (165 °F) | agrees |
| **Whole poultry, whole game birds/waterfowl** | 74 °C ("poultry, waterfowl") | **82 °C (180 °F)** | **Vol10 low; use 82 °C for whole birds** |
| Ground meat, sausage | 71 °C; 74 °C if wild | 71 °C beef, pork; 74 °C ground game | agrees |
| **Whole cuts of game** (deer, moose, bear, bison, small game) | ≥ 71 °C | **74 °C (165 °F)** | **Vol10 low by 3 °C; use 74 °C** |
| Bear and other large game | 74 °C or more | 74 °C | agrees |
| Pork pieces and whole cuts | not given for tame pork | 71 °C | add 71 °C |
| **Fish** | opaque and flaking; 63 °C+ | **70 °C (158 °F)** | **Vol10 low; use 70 °C** |
| Leftovers | steaming hot | 74 °C | agrees; give the number |
| Egg dishes | not given | 74 °C | add |

Tests with no thermometer (emergency, §5): poultry juices clear and thigh joint loose; ground meat grey-brown throughout; fish opaque and flaking. These are appearance tests and are less reliable than a measured temperature; colour does not prove a safe temperature.

Items **not** checked in this run: freeze-for-parasites rule (−20 °C, 7 days), milk pasteurisation figures, the 4–60 °C danger zone, storage temperatures, curing and canning values. They remain unverified here. Never make jerky or cured product from bear (Vol10 rule stands; Trichinella).

## 10. Measurements and tests
- Check the thermometer in slush ice (should read 0 ± 1 °C) and in a rolling boil (should read within about 1.5 °C of Table 8.2 for your altitude).
- Record weights per day for one week to test the grams table against your own household use.
- Keep a harvest-weight log per plot to replace the yield assumption in §7.2.

## 11. Inspection and failure modes
- Thermometer in contact with bone or the pan reads high: re-insert into the centre of the thickest part.
- A thermometer that reads 3–5 °C low or high is common when never checked; re-check weekly in use.
- Table error: forgetting the ×1.375 factor understates storage need by 27 %.
- Using the dew-point rule at RH 40 % gives a false "no frost" signal.

## 12. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Computed storage far above harvest | Yield assumed too high, or L missing | Recompute with the logged yield and L = 1.375 |
| Thermometer boiling point 3 °C below Table 8.2 | Instrument error or high altitude assumed wrong | Replace; or read altitude from a map |
| Meat reaches temperature outside but pink inside | Piece too thick | Cut to 5 cm or less, or cook longer at lower heat |

## 13. Maintenance and resource use
Keep the thermometer dry and not left on the stove. Re-check it each season. Cooking small pieces reaches the target faster and saves fuel; use A01 Ch3 fuel budget for the amount.

## 14. Environmental limits and risks
Boiling point and pressure-canner settings change with altitude (Vol10 §4.3 is for 650–1,000 m). Food-safety risks: undercooked game and poultry (Salmonella, Campylobacter, Trichinella); underestimated storage need leading to hunger. Specialist review needed: public-health authority or a food-safety professional for the canning and curing tables.

## 15. Cross-references
Vol10 Ch2 §2–4. A10 supplement A (conversions, firewood). A01 Ch3 (fuel budget). A08 Ch4A (ration fraction, food counting). A02 (weighing, if present). Card R10-01 to R10-05 in development/reference/.

## 16. Sources and verification status
- Health Canada, Safe cooking temperatures, 2024-06-04, https://www.canada.ca/en/health-canada/services/general-food-safety-tips/safe-internal-cooking-temperatures.html — read 2026-12-03 via search excerpt (full chart table reproduced in result).
- Sphere Handbook 2018, water supply standard (15 L/person/day) — read 2026-12-03 from search excerpts of the Sphere Standards site and a secondary summary; the Handbook PDF was not opened.
- Lawrence, M.G., 2005, Bull. Amer. Meteor. Soc. 86, 225–233 — abstract excerpt read 2026-12-03; full paper not read.
- Arithmetic: author-checked in code (all runs in the .out file). No independent re-run yet.
- Unverified: canning times and pressures, curing and storage tables, milk pasteurisation, freezing rule, nutrient targets, food energy densities (taken from Vol10 §3.1 as given), the Antoine/standard-atmosphere boiling points (my calculation), yields.
