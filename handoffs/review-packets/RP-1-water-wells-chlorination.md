# RP-1 Review packet: water, wells and chlorination

Order 1 of 6 in DECISION-002 section D (highest harm if wrong). Built by X3, 2026-12-03. Status of everything below: **Draft / Source-supported at secondary level / Calculation-checked. Not specialist-reviewed. Not physically tested.** No reviewer has seen this packet yet.

## 1. Scope for the reviewer
Household and community drinking-water disinfection by bleach, drops and pool shock; shock chlorination of wells; boiling times and the altitude rule; testing after shocking; rainwater catchment treatment; sanitising containers; the health ceiling for free chlorine; chemically contaminated water screening; wells, cisterns and recovery tests as they bear on water safety. Not in scope: structural design of wells and cisterns (see RP-4), medical treatment of waterborne illness (see RP-2).

Suitable reviewers (owner to approach): a public-health inspector or drinking-water operator; an Alberta well-water professional. Volunteer review is fine; record who and what was covered.

## 2. Claims at stake
Locations are paths from the repository root. "Orig" means an original manuscript in the starter ZIP, never edited.

| # | Claim | Where | Status now |
|---|---|---|---|
| W1 | Bleach doses by the drop: 4 drops/L (8 %+), "about 2/3" vs "five-eighths" scaling, 1 drop about 0.05 mL | Orig Vol01 lines 664-675; Vol03 lines 114-116; Vol10 line 2496; review/WATER-003-004-occurrence-map.md; A10 Ch4 supplement s.6 (development/A10/A10-ch4-20261204T100000Z-...); A03 disinfectant chapter s.6, s.9 (development/A03/A03-ch1-20261203T200554Z-disinfectant-arithmetic.md) | C-W03-1, -4, -5 Tier 1 (arithmetic; Calculation-checked); C-W03-2 aged-bleach rule and C-W03-3 pool-shock stock are Tier 3 (held) |
| W2 | 1 drop = 0.05 mL (20 per mL). CDC and Health Canada differ: "2 drops" = 0.1 mL vs 0.2 mL, a factor of two in dose | A10 Ch4 s.6.1 table; B11 Ch1 s.7 table (development/B11/B11-ch1-20261204T020000Z-...); B04 Ch2 s.5.8 and s.7.7 (development/B04/B04-ch2-20261203T202033Z-...) | Unverified. X4 could not fetch the two pages. Owner test TS-01 measures the dropper |
| W3 | Well shock: original 50 mg/L (1 L of 5 % bleach per 1,000 L), 12 h; proposed at least 100 mg/L | Orig Vol01 lines 851, 997, 1065; Vol10 line 2720; registers/CORRECTION-REGISTER.md C-W04-1, -1a, -1b | Tier 2, X4 AGREE on dose and 12 h (CDC). Alberta charts use 200 ppm, 8-48 h, with 50 ppm as a lower option. **DECISION-002's worked example "about 4.8 L per 1,000 L" is wrong** (gives 240 mg/L); correct is 2.0 L of 5 % per 1,000 L for 100 mg/L, 4.0 L for 200 mg/L. See OPEN-DECISIONS |
| W4 | After shocking, test and boil until a lab result is clear | Orig Vol01 lines 856-857; C-W04-2, -2a | Tier 2, AGREE (CDC). Alberta Health Services timing (7 days, 14-30 days, within 3 months) differs and does not advise boiling after a clean result |
| W5 | Boil 1 minute; 3 minutes above 1,000 m (EPA) vs above 1,981 m (CDC) | C-B09-1, -1a; B09 Ch1 (development/B09/B09-ch1-20261203T194500Z-...); C02 Ch2 line 26 (development/C02/C02-ch2-20261204T060000Z-...) | Tier 2, X4 AGREE with the two-source split. Boiling-point figures (93.3 C at 2,000 m; 90 C at 3,000 m) not checked against a source |
| W6 | Free chlorine ceiling 5 mg/L (WHO), a ceiling not a dose | A10 Ch4 s.6 | Source-supported (WHO chlorine fact sheet 2022) |
| W7 | Chlorine does not kill Cryptosporidium or Giardia cysts; boiling and chlorine do not remove dissolved chemicals | B04 Ch2 s.2 point 8 | Source-supported at secondary level |
| W8 | Rainwater household treatment (AHS: boil 1 min; 5.25 % bleach, clear water 2 drops per litre) | B04 Ch2 s.7.7; B06 Ch2; B05 Ch1; B11 Ch1 s.7 | Source-supported (search excerpts). Compare with W2 |
| W9 | Container sanitising solution (CDC) | development/core/A01-integrated-water-sanitation.md line 45 | Source-supported |
| W10 | Contaminated-water screening: boiling concentrates non-volatile chemicals; blending arithmetic; guideline values | C11 Ch1 (development/C11/C11-ch1-20261204T050000Z-...) | Draft; Health Canada values need primary-document check and toxicologist review |
| W11 | Well recovery test depends on the well diameter (1.2 m well: 130 min; 150 mm bore: 2 min); original "under 2 hours = good" | A06 Ch4 s.F.1 finding (development/A06/A06-ch4-20261203T213632Z-...); C-A06-10 | Calculation-checked |
| W12 | Alberta GCDWQ values; 0.1 vs 0.2 mL drop volumes | n/a | NOT VERIFIED (X4 fetch not permitted); scheduled for the next X4 run |

## 3. Scripts that reproduce the numbers
Run from the repository root, `python3 -I review/calc/<name>.py`. Run and exit code checked by X3 on 2026-12-03 (all exit 0). Scripts that write figures were not run from the repo.

| Script | Reproduces | Result on 2026-12-03 |
|---|---|---|
| review/calc/water003_checks.py | WATER-003 dose table, five-eighths rule, drop assumption | ALL PASS 26 / 26 |
| review/calc/X4_primary_source_checks.py (+ .out.txt) | well-shock arithmetic, 100 and 200 mg/L, dew point and altitude conversions | ran, exit 0 |
| review/calc/A03_disinfectant_calc.py (+ .out.txt) | bleach and hand-rub mixing tables | ran, exit 0 |
| review/calc/a06_ch4_water_systems_calc.py | well yield, recovery, pump sizing | ALL CHECKS PASSED |
| review/calc/B11_building_water_calc.py | water in buildings, dose by drop table | ran, exit 0 |
| review/calc/C11_contamination_calc.py | boil-down, blending, still fuel | ran, exit 0 |
| review/calc/a10_ch4_numbers_behind_trees.py | chlorine dose vs drop size table (writes an SVG into the current directory: run from a scratch folder) | ran, exit 0 |

## 4. Sources used (accessed as shown in registers/VERIFICATION-REGISTER.md; mostly fetched page summaries)
- CDC, How to Disinfect Wells After an Emergency (X4, 2026-12-04): more than 100 mg/L, 12 h minimum, sample 7-10 days after, 1 min rolling boil until tested.
- Alberta Agriculture, Shock Chlorination (WWG411, revised 2007); Alberta Environment and Parks fact sheet (2019-08): 200 ppm, 8-48 h; 50 ppm option.
- Alberta Health Services, MyHealth page on shock chlorination of private wells.
- EPA and CDC boil-water pages (altitude rule), WHO Chlorine fact sheet 2022 (5 mg/L), Health Canada emergency water page, HealthLinkBC (drops), Health Canada MAC tables (C11).
- Limits: summaries only; Alberta WWG411 is dated 2007; no primary standards (NSF/ANSI, GCDWQ) read in full.

## 5. Open questions for the reviewer
1. Is 100 mg/L for 12 h or the Alberta 200 ppm, 8-48 h the right standard line for an Alberta dug or drilled well, and how should the book state the volume of the well so nobody mis-doses?
2. Which drop volume should the books state: 0.05 mL, 0.1 mL, or require the owner to calibrate (TS-01)?
3. Aged bleach: is a flat "double the dose after a year" acceptable, or should the book say "boil, and use bleach only if fresh"? (C-W03-2, held.)
4. Pool-shock stock: should the weaker EPA-style stock replace the original 7 g in 1 L? (C-W03-3, held.)
5. Is post-shock "boil until lab-clear" appropriate where no lab is reachable?
6. Cryptosporidium and Giardia after the grid fails: is boiling plus settling and cloth filtration the right default?

## 6. Corrections waiting (tier from DECISION-002)
Tier 1 (approved): C-W03-1, -4, -5. Tier 2 (approved after X4): C-W04-1/1a/1b, C-W04-2/2a, C-B09-1/1a. Tier 3 (held): C-W03-2, C-W03-3. Closed: C-W03-AUD (not reproducible).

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
