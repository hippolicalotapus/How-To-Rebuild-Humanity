# A01 Chapter 3 development increment — Firewood and fuel budget: energy, moisture, stacked volume, stove use and water-boiling cost

Status: DRAFT. Arithmetic checked by script (review/calc/a01_fuel_budget_checks.py, output a01_fuel_budget_checks.out.txt) and by hand. Source facts were read from web pages on 2026-12-03 and are listed with their limits in element 20. No field test, no specialist review, no print proof. Supplements, and does not replace, original Vol01 Ch3 (Fire, Heat & Light) §2.3, §2.7, §5, §7. Original manuscript untouched.

## 1. Purpose
To let a household or a group decide, with pencil and paper, how much wood it must cut, how dry it must be, how much stack space it needs, and how much of it will go into heating versus boiling water, before and during a cold season. The chapter turns the original's rough figures ("10 to 25 kg per day", "2 to 4 cords") into formulas that can be checked against your own house, stove and wood.

## 2. Principles
1. Wood heat is chemical energy. The heat you can use is the dry-wood energy minus the energy spent evaporating the water in the wood. Wet wood is not only harder to light; it delivers less heat per kilogram.
2. Per kilogram of dry wood, species differ little. Per stacked volume they differ a lot, because density differs. Stacked volume is what you cut, haul and store.
3. Only part of the fuel energy reaches the room or the pot. The efficiency of the stove or fire is the largest uncertain number in every estimate here; measure it by your own consumption records.
4. A budget is a plan, not a guarantee. Keep a reserve (section 12) and re-fit the numbers from the log you keep.

## 3. Prerequisites
Reading and arithmetic (add, multiply, divide). Ability to weigh small samples (a balance; D10 Ch1 for improvised balances) and to measure a stack with a ruler or measured cord. Knowledge of which woods are safe to burn (original Ch3 §2.4). A stove or fire with a safe chimney or outdoor location (original Ch3 §8, §9; carbon monoxide hazards are not covered in this chapter and are not made safe by any calculation here).

## 4. Materials, tools and how to make them
- Balance with 1 g resolution and 500 g range, or any balance with known counterweights. Substitution path: a beam balance from a straight stick, pivot nail and two equal pans, calibrated with water (1 mL of water = 1 g, close enough for this use). Construction details are in the D10 Ch1 draft; accuracy here only needs about ±2 % of the sample.
- A warm, dry place to dry a sample: on a shelf above (never touching) a stove, or in an oven set at about 100 °C. Do not exceed this; resinous wood can scorch and lose volatile matter, which makes the result read too dry (see failure modes).
- Cord stick: a straight pole marked at 0.1 m intervals, for measuring stack height, depth and length.
- Notebook and pencil (the fuel log, section 9).
- Cutting and splitting tools: bucksaw, maul, wedges, hatchet. Making them is covered in Vol 4 Ch 1 and original Ch3 §2.6. A frame saw can be made from two uprights, a crossbar and a tensioned blade; a missing blade is a stop condition (no substitute here that is as efficient), so blades and files are priority stock.

## 5. Substitutions
No balance: use the knock-and-weigh-by-feel tests from original Ch3 §2.7 (ring, weight, cracks) and treat moisture as unknown; use the "unknown wood" column of the planning table (section 8.7). No stove: open-fire efficiencies are lower (section 8.5); plan on the higher number of kg. No ruler: pace a stack with a pole of known length (1 m of string cut against a known object).

## 6. Four operating conditions
- Standard: dry, split wood (15 to 20 % moisture), airtight or well-tested stove, weighed samples, written log, one-season reserve.
- Resource-constrained: mixed species, partly seasoned wood, an improvised stove; sample moisture by weighing once per load; plan 25 % more fuel than the standard estimate.
- Emergency: only green or wet wood is available. Burn small amounts mixed with dry kindling; bring tomorrow's wood next to (never touching) the stove today. Expect much lower heat (section 8.1: 50 % moisture gives 8.0 MJ/kg vs 14.3 MJ/kg at 20 %), so heat only the smallest room (A01 cold-refuge chapter) and rely on insulation and bodies. Smoke and creosote rise sharply: check the chimney more often and stop if the pipe cannot be inspected.
- Last resort: no safe indoor fire is possible (no chimney, damaged chimney, no CO control). Do not burn indoors. Use insulation and shared sleeping, and move to a better-equipped building if one exists within a safe distance. Consequences of inaction (hypothermia) are real; so is carbon monoxide poisoning. This chapter provides no numbers that justify an unvented indoor fire.

## 7. Steps (the fuel budget procedure)
1. Fix the heated space and its heat demand Q (watts) from the cold-refuge chapter (the worked room there loses heat to the outdoors at a rate that depends on outdoor temperature) or, for a first estimate, take Q from the planning table in 8.4.
2. Choose season length S in days (days when heating is needed).
3. Measure wood moisture w by the weighing test (8.2) or take 0.20 for seasoned, 0.30 for part-seasoned, 0.50 for fresh-cut.
4. Compute Hu(w) (8.1).
5. Choose stove efficiency η (8.5). Compute kg of wood per day = Q × 86 400 / (η × Hu × 10^6) (8.4).
6. Multiply by S for the season, divide by kg per cord for the species (8.3) to get cords.
7. Add the water-boiling load (8.6) and a reserve of at least 25 % (section 12).
8. Compare against the wood you can actually cut, dry and store before the cold arrives (drying time and labour are in original Ch3 §2.7; time to cut is not computed here and remains open).
9. Record actual use weekly and re-fit η (8.5).

## 8. Measurements, formulas and worked examples

### 8.1 Net heat of wood vs moisture
Moisture content, wet basis: w = (wet mass − dry mass) / wet mass. Dry basis: u = (wet − dry) / dry. Convert: w = u/(1+u); u = w/(1−w). Foresters often quote dry basis; make sure which one a source means.
Net heat per kilogram of wet wood: Hu(w) = Hd × (1 − w) − 2.44 × w, in MJ/kg, with Hd = 18.5 MJ/kg (net heat of oven-dry wood; FAO reports about 18.5; spruce 18.8, poplar 18.5 in its Table 10). The 2.44 constant is the energy in MJ to evaporate 1 kg of water and is as given in the FAO text; the equation image in the source could not be read, so the form above is my reconstruction. Check: it gives zero at w = 0.8835, matching the FAO statement of about 88 %, and 14.3 MJ/kg at 20 %, inside FAO's 13 to 16 MJ/kg for air-dried wood.
Worked example (w = 0.20): Hu = 18.5 × 0.80 − 2.44 × 0.20 = 14.80 − 0.488 = 14.312 MJ/kg.
Table (all rows from the script):

| w (wet basis) | Hu, MJ per kg of wet wood | MJ per kg of dry wood substance |
|---|---|---|
| 0.00 | 18.50 | 18.50 |
| 0.10 | 16.41 | 18.23 |
| 0.15 | 15.36 | 18.07 |
| 0.20 | 14.31 | 17.89 |
| 0.25 | 13.27 | 17.69 |
| 0.30 | 12.22 | 17.45 |
| 0.40 | 10.12 | 16.87 |
| 0.50 | 8.03 | 16.06 |

Graph: Figure A01-F02 (development/illustrations/A01/A01-F02-net-heat-vs-moisture.svg), fixed axes 0 to 60 % and 0 to 20 MJ/kg. Limitation: a real stove also loses heat in unburned gases and in the water vapour carried up the chimney, which this equation counts only through η; it also ignores energy to heat the wood itself.

### 8.2 Moisture by weighing a sample
Cut a split piece from the middle of a log (not the surface; the surface dries first). Weigh it fresh from the stack: m_wet. Dry it in a warm place or oven at about 100 °C until two weighings 30 minutes apart agree: m_dry. w = (m_wet − m_dry)/m_wet.
Worked example: m_wet = 412 g, m_dry = 331 g. w = 81/412 = 0.1966 (19.7 %). u = 81/331 = 0.2447. Use w = 0.20 in the tables.
A small sample is only as good as its representativeness: weigh three pieces from different logs and use the highest. Check on a day when the balance is level and the pans are dry.

### 8.3 Stacked volume, cord and mass per cord
A standard cord is a stack 4 ft × 4 ft × 8 ft = 128 ft³ of "wood, bark and air space" (UW-Extension FEM 044). 1 ft = 0.3048 m exactly, so 128 ft³ = 3.6246 m³.
Correction note: the original Ch3 §2.7 gives a cord as 1.2 × 1.2 × 2.4 m "(about 3.6 m³)". 1.2 × 1.2 × 2.4 = 3.456 m³, which is 4.65 % less than a true cord. Use 3.62 m³ for a real cord, or 1.22 × 1.22 × 2.44 m (= 3.63 m³). Logged as C-A01-FW-1.
Solid wood in a cord: FEM 044 gives an average of 79 ft³ of solid wood per 128 ft³ stack (62 %); 79 ft³ = 2.237 m³. The fraction varies with piece straightness and stacking care.
Dry mass per cord = basic specific gravity × 1000 kg/m³ × 2.237 m³. Basic specific gravity (oven-dry mass over green volume), from a PSU Extension table that cites the Wood Handbook (not checked against the Wood Handbook itself): aspen (Populus tremuloides) 0.35, paper birch 0.48, black spruce 0.41. Tamarack and pine values were not found this run.
Worked example, aspen: 0.35 × 1000 × 2.237 = 782.95, about 783 kg oven-dry wood per cord. Birch: 0.48 × 2237 = 1073.8 kg. Black spruce: 917 kg.
Net energy per cord at w = 0.20: wet mass = dry/(1−w); energy = dry mass × (Hd − 2.44 × w/(1−w)) = dry mass × 17.89 MJ/kg.

| Wood (w = 0.20) | Oven-dry kg per cord | Air-dry kg per cord | Net MJ per cord | Net GJ | Net million Btu |
|---|---|---|---|---|---|
| Aspen | 783 | 979 | 14 007 | 14.0 | 13.3 |
| Paper birch | 1074 | 1342 | 19 210 | 19.2 | 18.2 |
| Black spruce | 917 | 1146 | 16 408 | 16.4 | 15.6 |

Aspen delivers 0.729 of birch's heat per cord (about 27 % less), a smaller gap than the "30 to 40 %" in the original (marked [UNCERTAIN] there). This calculation ignores that different woods stack with different air fractions and shrink differently on drying, so the original range is not refuted; the 27 % is the density-only value. A comparison with one published aspen figure (17.7 million Btu gross per air-dry cord, Isenberg 1981, a pulpwood-cord basis not reconciled here) differs from this table by roughly 30 %; the difference is not explained and is a verification item. Treat per-cord figures as ±25 %.

### 8.4 Wood per day and per season
Heat to be supplied by the stove, Q (W). Energy per day (MJ) = Q × 86 400 / 10^6. Wood (kg/day) = Energy per day / (η × Hu).
Worked example: Q = 2000 W, η = 0.6, w = 0.2: 172.8 MJ/day; wood = 172.8 / (0.6 × 14.312) = 20.12 kg/day (air-dry).

| Average heat to supply Q (W) | Wood kg/day (η = 0.6, w = 0.20) |
|---|---|
| 500 | 5.0 |
| 1000 | 10.1 |
| 1500 | 15.1 |
| 2000 | 20.1 |
| 3000 | 30.2 |

This agrees in order of magnitude with the original's 10 to 25 kg/day for one room at −30 °C, which corresponds to Q of about 1000 to 2500 W under these assumptions. Q is not known for your house; find it from the refuge chapter or from the first weeks of the log. For half the above, halve the wood.
Season example: Q average 1500 W, S = 180 days: 1500 × 180 × 86 400 / 10^6 = 23 328 MJ; wood = 23 328 / (0.6 × 14.312) = 2717 kg air-dry. Cords: birch 2717/1342 = 2.02; aspen 2717/979 = 2.78. This sits inside the original's "2 to 4 cords for a small well-insulated room". It is a worked example, not a measured Alberta result; average Q over a season is not sourced here.

### 8.5 Efficiency η (assumption, to be replaced by records)
0.6 is used throughout as a plausible figure for a tight closed stove in good condition; it is an assumption and was not verified in this run. An open fireplace may deliver far less; no sourced value is given here. Procedure to measure η: weigh the wood used over a week (m_kg, air-dry, w known), compute Hu, and estimate the heat the room needed (from Q and outdoor temperatures); η = Q×t / (m × Hu × 10^6). This is rough because Q is itself uncertain; the use is to see whether η is nearer 0.3 or 0.6 and to adjust the stock.

### 8.6 Fuel to boil water
Heating 1 L of water (1 kg) from 5 °C to 100 °C: 4.186 kJ/(kg·K) × 95 K = 397.7 kJ. At pot-and-fire efficiency 0.25 (assumed; open fire or tin-can stove, original Ch3 §5.1), wood per litre = 0.3977 MJ / (0.25 × 14.312 MJ/kg) = 0.111 kg, about 110 g per litre.
Snow at −20 °C to boiling: ice 2.1 × 20 = 42; melting 334; water 4.186 × 100 = 418.6; total 794.6 kJ/kg. Wood per litre = 0.7946 / (0.25 × 14.312) = 0.222 kg. For 20 L/day from snow: 20 × 0.222 = 4.44 kg/day. Original §5.2: about 10 L of loose snow gives 1 L of water, so 20 L of water means about 200 L of snow to be gathered.
The specific heat, ice heat and fusion values are standard textbook constants not re-checked from a source this run. Hold the boil to the minimum safe time (Vol1 Ch1w §1.6.4; the extra energy to hold a boil for a minute is small compared with the heating energy). Lidded pots reduce loss (original §5.2); where fuel is short, this is where to economise first.

### 8.7 Planning table when moisture and η are unknown
If you cannot weigh samples, assume w = 0.30 and η = 0.45 (both guesses): wood kg/day = Q × 86 400 / 10^6 / (0.45 × 12.22), which is 15.7 kg/day per 1000 W. Check: 1000 × 86 400/10^6 = 86.4 MJ; 86.4/(0.45 × 12.22) = 15.71 kg. Compared with 10.1 kg/day for the standard case at 1000 W, the cost of unknown wood and an old stove is a factor of about 1.56.

## 9. Fuel log (paper form)
Columns: date; outdoor temperature morning/evening; wood species; moisture class or w; kg burned (or number of armfuls × weighed armful); hours stove lit; litres of water boiled; room temperature at bedtime; chimney checked (Y/N); notes. Weigh one typical armful once per species. Each Sunday, total the kg and recompute η (8.5).

## 10. Inspection and tests
- Moisture (8.2) at the start of each load of wood; tests from original §2.7 as backup.
- Stack check: measure the stack height, depth and length in metres and compute volume; cords = volume/3.62 (if stacked loosely, subtract the gaps).
- Weigh test (rough): air-dry paper birch should weigh about 550 kg per m³ of solid wood (PSU table, specific gravity 0.55 at 12 % moisture, so slightly more at 20 %). Measure a split piece's volume and mass; a value well above about 650 kg/m³ suggests wet wood. The 650 threshold is my own rough rule, untested.
- Budget check: after one week compare logged kg to the plan. A gap larger than 25 % means η, Q or w is wrong; find which before the next week.

## 11. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Stove hot but room cool | Low η, short burn, heat leaking | Recheck insulation (A01 refuge chapter); weigh the wood |
| Consumption far above plan | Wet wood, Q underestimated, door draughts | Weigh a sample; seal draughts |
| Sample dries to a weight lower than a second drying | Resin lost at too high a drying temperature | Dry at a lower temperature; repeat |
| Stack shorter than expected after one season | Wood shrank, stack settled | Stack with a rule, re-measure |
| Dark tar in the pipe | Wet wood, smouldering fires | Burn drier wood hotter; inspect and clean the chimney; stop if blocked |
| Wood is gone before the season ends | Season longer than planned, efficiency lower | Use section 12 reserve; reduce heated space |

## 12. Maintenance, resource use and reserve
Rotate stock: burn oldest dry wood first, keep one week of dry wood indoors. Keep sample logs. Resource use: a household cutting 2 to 3 cords from standing dead wood needs saw hours that are not estimated here; a bucksaw production rate is an open item. Keep a reserve of at least 25 % of the seasonal figure, and re-assess at mid-season: reserve fraction = (stock remaining/seasonal need remaining) − 1.

## 13. Environmental limits
Standing dead wood is limited; cutting live trees close to the shelter makes later seasons worse. Smoke and ash: keep wood ash dry in a metal container (original §2.7). Wildfire season: keep wood stacks 10 m or more from buildings, as general practice (not sourced here). Cold, wind and snow depth limit wood gathering; sled hauling is covered in D07.

## 14. Risks and specialist review needed
Carbon monoxide, chimney fires and burns are not reduced by any calculation here. Specialist review of stove, chimney and clearances is required before this chapter's budget is used to justify any indoor fire. The assumptions η = 0.6, w classes, and 0.25 for open fires are placeholders. Do not treat tables as measured results.

## 15. Drawings
Figure A01-F02: net heat vs moisture (monochrome, fixed axes, scale note). Still needed: a stack-measuring diagram with a numbered pole, and a labelled cord-stick sketch. Not drawn in this increment.

## 16. Cross-references
Original Vol01 Ch3 §2.3, §2.4, §2.7, §5, §7, §8, §9; Vol01 Ch1w §1.6.4 (boiling); A01 cold-refuge heat budget (development/A01/A01-stage01-20261203T190403Z-cold-refuge-heat-budget.md); D10 Ch1 mass and weighing (development/D10); D07 moving loads (development/D07); Vol 4 Ch 1 tools. Cross-references to chapters not in this repository are unresolved.

## 17. Sources and verification status
Read 2026-12-03:
- FAO, "Wood as fuel" (https://www.fao.org/4/j4504e/j4504e08.htm): net heat of dry wood about 18.5 MJ/kg; table 10 spruce 18.8, poplar 18.5; air-dry 13 to 16 MJ/kg; zero net heat at about 88 % moisture; the constant 2.44 stated; the equation itself was an image and was reconstructed.
- UW-Extension FEM 044 (https://forestry.extension.wisc.edu/files/2023/05/fem_044.pdf): cord 128 ft³, solid wood 79 ft³ (62 %).
- PSU Extension, "Calculating the green weight of wood species" (https://extension.psu.edu/calculating-the-green-weight-of-wood-species): basic SG for aspen 0.35, paper birch 0.48, black spruce 0.41, SG at 12 % for aspen 0.38, birch 0.55; cites the 2010 Wood Handbook; not cross-checked in the Handbook.
- Isenberg, Pulpwoods of the United States and Canada vol. II (1981), via the Georgia Tech repository: 17.7 million Btu per air-dry cord for quaking aspen (gross; not reconciled).
Verification level: draft, calculation-verified (scripted and hand-checked); source-verified only for the items above; not specialist-reviewed; not practically tested; not publication-approved.
Unverified: stove efficiency; open-fire efficiency; seasonal average heat demand; specific gravity for tamarack and pine; textbook thermal constants; all procedures involving combustion safety.
