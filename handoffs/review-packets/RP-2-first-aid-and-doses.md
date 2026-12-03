# RP-2 Review packet: first aid and medicine doses

Order 2 of 6 in DECISION-002 section D. Built by X3, 2026-12-03. Everything below is **Draft, Calculation-checked by the author, Source-supported only where stated. Not specialist-reviewed. Not physically tested.** No dose or procedure here should be used on a person on the strength of these books until a named reviewer has recorded scope and date.

## 1. Scope for the reviewer
Bleeding control (tourniquet, packing, pressure), burns, CPR arithmetic, oral rehydration solution and the home recipe, wound irrigation, closing or leaving a wound open, tetanus, steam sterilising at altitude, hand-rub alcohol and bleach disinfectant strengths, childbirth bleeding numbers, **misoprostol and tranexamic-acid dose arithmetic**, newborn warmth, shock index. Not in scope: any synthesis of drugs, advanced surgery.

Suitable reviewers: a nurse or paramedic for A01 Ch4 and A03 Ch1/Ch4 (non-drug parts); a pharmacist for every dose and strength statement; a midwife or obstetrician for the postpartum haemorrhage (PPH) arithmetic.

## 2. Claims at stake
| # | Claim | Where | Status now |
|---|---|---|---|
| F1 | Tourniquet strap at least 3.8 cm wide (4-5 cm improvised); placement 5-8 cm above the wound; pressure arithmetic (100 N on a 3.8 cm strap, thigh r 8.75 cm = 225 mmHg); windlass turns | development/A01/A01-ch4-20261203T212400Z-first-aid-trauma-numbers-and-tools.md s.4.1-4.3, s.9.2 (Table 4) | Placement Source-supported (Red Cross: "two to three inches", 5.1-7.6 cm). Strap width and improvised technique NOT FOUND in X4. Mechanism of narrow-strap harm marked UNVERIFIED in the chapter |
| F2 | Blood volume and bleeding clock; direct pressure and packing | same, s.9.1, s.9.3, s.6 | Calculation-checked (review/calc/a01_firstaid_checks.py, 0 failures) |
| F3 | Burn sizing and fluids; CPR arithmetic; insulating a casualty from frozen ground | same, s.9.4, s.9.6, s.9.7 | Calculation-checked; unreviewed |
| F4 | Home oral rehydration solution: 6 level tsp sugar + 1/2 level tsp salt per litre; Plan B 75 mL/kg over 4 h; composition check (WHO low-osmolarity ORS 244 vs 245 mOsm/L; home recipe 156-190 mOsm/L) | development/A03/A03-ch1-20261203T200000Z-rehydration-field-chapter.md s.8.1, s.11; A01 Ch4 s.9.5 | Plan B and WHO composition Source-supported (WHO/FCH/CAH/06.1; MSD Manual). **Home recipe: C-A03-1 failed the X4 gate (no WHO, Health Canada or Alberta source; only the non-governmental Rehydration Project)**; dropped to Tier 3. See OPEN-DECISIONS |
| F5 | Wound irrigation volume and syringe pressure, jet range test, close-or-leave-open score | development/A03/A03-ch1-20261203T211622Z-wound-care-irrigation-closure-and-escalation.md s.8, s.9.1-9.3 | Calculation-checked; ranges Source-supported (per chapter); no clinician review |
| F6 | Tetanus table | same, s.11 | Source-supported per chapter; no clinician review |
| F7 | Steam sterilising and pressure-cooker gauge by elevation | same s.9.4; development/A03/A03-ch1-20261203T211623Z-wound-irrigation-and-steam-sterilising.md; D03 Ch1 (development/D03/) | Calculation-checked; CDC Table 7 read; F0 model needs specialist review |
| F8 | Bleach and hand-rub alcohol mixing tables | development/A03/A03-ch1-20261203T200554Z-disinfectant-arithmetic.md s.6, s.9.3 (aged stock UNVERIFIED), s.10 | Calculation-checked |
| F9 | **Misoprostol 600 mcg (3 x 200 mcg tablets) for prevention and 800 mcg (4 tablets) under the tongue for treatment; tranexamic acid 1 g = 10 mL at 100 mg/mL over 10 min within 3 h, second 1 g if bleeding continues** | development/A03/A03-ch4-20261203T233000Z-childbirth-bleeding-newborn-warmth-and-numbers.md s.8.4 | Source-supported (WHO text read during the run); arithmetic Calculation-checked; labelled "Not specialist-reviewed" in the chapter. Highest-risk item in this packet |
| F10 | Blood-loss estimate, percent of blood, shock index grid, newborn evaporation bound | same, s.8.1-8.6 | Calculation-checked (review/calc/A03_ch4_birth_calc.py, FAILS: 0) |

## 3. Scripts that reproduce the numbers
Run from the repository root with `python3 -I review/calc/<name>.py`; X3 ran each on 2026-12-03 and all exit 0.
- a01_firstaid_checks.py: FAILS: 0
- A03_rehydration_calc.py: ran
- A03_wound_care_calc.py: FAILED CHECKS: 0
- A03_wound_steriliser_calc.py: ran
- A03_disinfectant_calc.py: ran
- A03_ch4_birth_calc.py: FAILS: 0
- (D03 Ch1 sterilising: the D03 script was not in this run's list; ask the next X3 run to add it.)

## 4. Sources used
WHO/FCH/CAH/06.1 (ORS composition); MSD Manual (accessed 2026-12-03); Red Cross tourniquet article; WHO PPH recommendations text for misoprostol and tranexamic acid (as read by the A03 Ch4 run); CDC sterilisation tables; Rehydration Project (home recipe; non-governmental). Not read: Canadian Red Cross or Alberta Health Services first-aid manuals, product labels.

## 5. Open questions for the reviewer
1. Is the home ORS recipe an acceptable interim measure, and what spoon-level precision and "less salty than tears" check is safe enough?
2. Is a 3.8 cm minimum strap width and 4-5 cm improvised band acceptable; should the book teach any improvised tourniquet at all?
3. Are the PPH numbers safe to print for lay people with the label-first rule? Is the misoprostol/TXA text better replaced by "give what the label and a trained person direct"?
4. Which of the A03 wound-closure thresholds should be tightened for Alberta conditions?
5. Are Plan A/B/C volumes (75 mL/kg over 4 h) right for the age bands printed?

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
