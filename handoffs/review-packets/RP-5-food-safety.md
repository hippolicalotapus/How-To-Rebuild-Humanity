# RP-5 Review packet: food preservation and safe temperatures

Order 5 of 6 in DECISION-002 section D. Built by X3, 2026-12-03. Everything below is **Draft, Calculation-checked by the author, Source-supported only at stated levels (search excerpts). Not specialist-reviewed. Not physically tested.**

## 1. Scope for the reviewer
Salt cures and brines (water activity), drying, pemmican, cooking temperatures, danger zone and cold holding, grain and root storage (moisture, respiration heat, spoilage), food holdover when the freezer loses power, mould and humidity limits, dew point rule, botulism boundaries. Not in scope: nutrition, medical treatment of food poisoning.

Suitable reviewers: a public-health inspector (Alberta Health Services environmental public health) or a food scientist/meat-processing specialist.

## 2. Claims at stake
| # | Claim | Where | Status now |
|---|---|---|---|
| FS1 | The original 3.5 % salt belly cure (a_w about 0.972) is a cold-keeping cure only (weeks, at or below 4 C), not a pantry cure; 74 g/kg for a_w 0.94 by salt alone; 17 % for 0.85 | development/A02/A02-ch-salt-drying-and-pemmican-arithmetic-20261203T221104Z.md s.8.1-8.3 | Calculation-checked (review/calc/a02_preservation_checks.py, 32 checks); water-activity limits read in excerpts (FDA, Virginia Tech, K-State) |
| FS2 | 100 g/L brine is a_w about 0.942, just above the 0.94 botulinum line and below the 0.96 FDA upper range | same, s.8.6 | Source-supported (excerpts) |
| FS3 | Salt penetration time, drying time scales with thickness, pemmican composition and fuel (ASSUMED constants) | same, s.8.5, s.8.10-8.12 | Assumed constants; unreviewed |
| FS4 | Heat step and cooking temperatures: 71 C strips, 74 C poultry and game in doubt, whole fish 63 C | same s.8.9; Orig Vol02 Ch3 s.3.4.2, 3.5.5 | **Conflict with Health Canada**: whole poultry 82 C, game 74 C, fish 70 C (X4). Whole game birds at 82 C NOT FOUND (C-A10-5a); Tier 2 partly passed |
| FS5 | Safe internal temperatures table (Vol10 Ch2 s.4.1 vs Health Canada) | development/A10/A10-ch2-20261203T220000Z-quantities-nutrition-and-safe-temperature-recheck.md s.9, Table 9.1 | Health Canada page read; **the table's row "whole poultry, whole game birds/waterfowl 82 C" over-reads the source** (see OPEN-DECISIONS) |
| FS6 | Danger zone 4-60 C; refrigerate within 2 hours; fridge 4 C or lower; freezer -18 C or lower | A10 Ch2 B; X4 Part 2 | Source-supported (Health Canada) |
| FS7 | Grain moisture limits, water to remove, blending, oven test, respiration heat runaway, cellar ventilation, loss compounding | development/A02/A02-ch-grain-and-root-storage-arithmetic-20261203T211045Z.md s.8.1-8.9 | Calculation-checked; sources read as search excerpts only |
| FS8 | Food holdover when freezer fails (USDA FSIS) | development/C03/C03-ch1-20261204T020000Z-grid-loss-autonomy-and-critical-loads.md s.7 | Source-supported (summary) |
| FS9 | Dew point rule T-(100-RH)/5: valid only above 50 % RH; reads 1.0, 2.0, 3.1 C high at RH 40 % and 10, 20, 30 C | A10 Ch2 B s.8.4; C-A10-8, 8a | Tier 2, AGREE (Lawrence 2005) |
| FS10 | Mould and humid-air limits; drying | development/B04/B04-ch1-20261204T000000Z-humid-air-dewpoint-drying-mould.md | Sources are search excerpts only |
| FS11 | Salt brine strength and fuel (food-grade salt production) | development/A09/A09-ch1-20261203T213000Z-salt-brine-strength-and-evaporation-fuel.md | Draft; salt purity and contaminants not reviewed |

## 3. Scripts that reproduce the numbers
`python3 -I review/calc/<name>.py`; X3 ran each on 2026-12-03, all exit 0: a02_preservation_checks.py (FAILED: none), a02_storage_checks.py (FAILS: none), a02_livestock_winter_checks.py (FAILS: none), a10_ch2_quantities_nutrition_temps_recheck.py, C03_grid_loss_calc.py. Not run: B04_humidity_calc.py, a09 salt script.

## 4. Sources used
Health Canada, Safe cooking temperatures (2024-06-04), Food safety and you, poultry-safety page (X4 accessed 2026-12-04); FDA, Virginia Tech and Kansas State water-activity pages (excerpts); USDA FSIS; Lawrence 2005 (BAMS 86:225-233). Not read in full: any primary FDA Food Code, Alberta Food Regulation, Health Canada botulism guidance.

## 5. Open questions for the reviewer
1. Are the cold-keeping and pantry boundaries for salt cures safe as stated, and what should the book say about nitrite and botulism?
2. Should the cooking-temperature table carry only the Health Canada values (82 / 74 / 70 C), and what is the proper line for whole game birds?
3. Is 100 g/L brine acceptable at all given a_w 0.942?
4. Are the grain moisture limits and heat-runaway arithmetic adequate for Alberta storage practice?
5. What is missing for botulism, listeria and aflatoxin?

## 6. Record sheet (to be filled by the reviewer; copy to registers/VERIFICATION-REGISTER.md only when the owner records it there)
Nothing in this packet is "Specialist-reviewed" until the lines below are completed and the owner has entered them in the verification register. A partial review is recorded as partial, with the claim numbers covered.

| Field | Entry |
|---|---|
| Reviewer name | |
| Qualification / role (and whether paid, volunteer) | |
| Date of review | |
| Scope covered (claim numbers from section 2) | |
| Scope NOT covered | |
| Documents and scripts the reviewer saw | |
| Verdicts by claim (agree / agree with change / disagree / cannot judge) | |
| Changes required to the books | |
| Conditions or limits on use | |
| Signature | |

Per-claim verdicts:
| Claim | Verdict | Note |
|---|---|---|
| | | |
| | | |
| | | |

Owner: date entered in registers/VERIFICATION-REGISTER.md ______ ; label granted ______ (only as far as the reviewer's scope allows).
