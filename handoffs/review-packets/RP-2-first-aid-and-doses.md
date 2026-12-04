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


## 7. Update 2026-12-04 (X3 run 2): claims from chapters drafted since the first build
Rows below are new; the rows in section 2 are unchanged. The record sheet in section 6 applies to these claim numbers too. Every item is **Draft, Calculation-checked by the author, Not specialist-reviewed, Not physically tested** unless a row says otherwise. Scripts were re-run by X3 on 2026-12-04 from a scratch folder (`python3 -I review/calc/<name>.py`); results are in section 7.2.

### 7.1 New claims
| # | Claim | Where | Status now |
|---|---|---|---|
| F11 | **Magnesium sulfate for eclampsia**: 50 % = 500 mg/mL; 4 g IV load = 8 mL of 50 % + 12 mL sterile water = 20 mL at 200 mg/mL, over 5-10 min; with 10 g IM (5 g each buttock); 5 g IM every 4 h only if three checks pass (reflexes, breathing rate, urine); stop 24 h after birth or last fit; further fit 2 g IV (10 mL of 20 %) after at least 15 min; toxicity bands (recalled); calcium gluconate 1 g (10 mL of 10 %) antidote | development/A03/A03-ch4-20261204T150000Z-pre-eclampsia-eclampsia-labour-clock-and-transfer-timing.md s.8.2-8.5, s.20 | Dilution arithmetic re-derived by X3. **Regimen Source-supported at excerpt level only** (ACOG bundle summary, Kansas algorithm, Davis's Drug Guide, WHO SPC, IPPF/WHO appendix); the 5-10 min IV rate, the 2 g rescue, the 120 mL per 4 h urine floor and toxicity bands are unverified. **Highest-risk new item: a drug that can stop breathing.** Chapter says every dose needs specialist review |
| F12 | Severe-range blood pressure (160/110 or above): immediate-release nifedipine 10 mg by mouth, recheck in 20-30 min, repeat 10 mg; **the three-dose (30 mg) stop is the author's own cap, not a published limit**; target 140-150 / 90-100; labetalol only by the label | same, s.8.1, s.8.3 | Recalled, not sourced; needs a clinician |
| F13 | Aspirin 75-81 mg daily from 12 to 36 weeks for high-risk women (168 tablets; guidance varies 75-162 mg); calcium 1.5 g elemental per day (7.5 tablets of 500 mg carbonate; milk alone cannot reach it) | same, s.7, s.8.8 | Source-supported at excerpt level (NYAS, USPSTF, WHO ELENA); tablets-per-woman is arithmetic |
| F14 | Labour clock and transfer rule (partograph action line 4 h, 1 cm/h, fetal heart 110-160), carrying speed, relief rota, "when must she leave" | same, s.8.9-8.10 | Recalled from the older WHO partograph; WHO 2020 labour care guide caveat recalled, not read. Needs a midwife |
| F15 | **Lidocaine ceilings for dental work**: 2 % = 20 mg/mL; cartridge 1.8 mL = 36 mg; adult 4.5 mg/kg plain, 7 mg/kg with epinephrine; children at or below 4 mg/kg (15 kg child: 1.67 cartridges; the original's "near one and a half" is 3.6 mg/kg); a running-total slip | development/A03/A03-ch5-20261204T120000Z-dental-infection-and-chronic-condition-continuity.md s.8.1 | The figures are the original's own; arithmetic re-derived (70 kg: 8.75 cartridges). **No outside source fetched this run** |
| F16 | **Antibiotic course counts and child weight table**: amoxicillin 500 mg x 3/day x 7 days = 21 tablets; child 40 mg/kg/day in three doses, cap 500 mg per dose, cap reached at 37.5 kg; round down not up; syrup mL per dose | same, s.8.2 | The original's mg/kg figures; arithmetic re-derived (37.5 kg); no outside source; no pharmacist review |
| F17 | **Pain-drug ceilings are inconsistent in the original**: ibuprofen "400 mg every 6-8 h, max 1,200 mg/day" gives 1,600 mg at 6 h; acetaminophen "500-1,000 mg every 6-8 h, max 3,000 mg/day" gives 4,000 mg at 1,000 mg q6h (C-A03-13, C-A03-14). The chapter's day plan: ibuprofen 400 mg at 06:00, 14:00, 22:00; acetaminophen 1,000 mg at 08:00, 16:00, 24:00 | same, s.8.3 | Arithmetic re-derived by X3. Whether the ceilings themselves (1,200 and 3,000 mg/day) are right needs a pharmacist; children's mg/kg figures likewise |
| F18 | Insulin runway (U-100: 100 units/mL; vial in use 28 days; 35.7 units/day uses a vial in 28 days); cool-store box (10 L water, 2.9 h to fall 5 K with an assumed 20 W leak); salbutamol canister runways; a "do not freeze, discard if clumped" inspection rule; sugar rescue for low glucose | same, s.8.5-8.7, s.5.2 | Arithmetic only; the 28-day figure is the makers' discard time as cited by the original; the box test is "unverified; no physical test" in the chapter |
| F19 | **Cold injury and heat stroke first aid**: frostbite rapid-rewarming bath 37-39 C for 30 min with passive-thaw advice; 1-10-1 immersion rule; hypothermia rewarming and warm-bottle arithmetic; heat-stroke cooling rates with a stop at 38.5 C; splint length by height and board stiffness; recovery position; CPR rate by pendulum (100, 110, 120 per min = 35.8, 29.6, 24.8 cm) | development/A01/A01-ch4-20261204T020549Z-first-aid-panels-cold-injury-heat-illness-splints-and-cpr-metronome.md s.9.2-9.11, s.20 | Bath, cooling rates and specific heat Source-supported at **excerpt level**; foot mass, fraction frozen, bath loss, clo values, segment fractions and splint lengths are **UNVERIFIED (assumed or recalled)**. Pendulum lengths re-derived by X3; see TS-03 Part B |
| F20 | Heat illness recognition, cooling (cold tub, wet sheet and fan, stop point 101-102 F), community cooling-room sizing (3.5 m2 per person, assumed from memory of Sphere guidance) | development/C08/C08-ch2-20261204T080000Z-heat-illness-recognition-and-community-cooling-room.md s.9 (cooling room), first-aid steps near lines 97-141, sources list near line 147 | First-aid steps Source-supported at excerpt level (CDC/NIOSH S1, CDC NCEH S2); the cooling-room numbers are assumed; the wet-bulb formula source (Stull 2011) was not read |

### 7.2 Scripts re-run on 2026-12-04 (all exit 0)
a01_firstaid_checks.py FAILS: 0; a01_ch4b_cold_splint_panels_checks.py 68 checks, 0 fail; A03_rehydration_calc.py, A03_wound_care_calc.py (FAILED CHECKS: 0), A03_wound_steriliser_calc.py, A03_disinfectant_calc.py ran; A03_ch4_birth_calc.py FAILS: 0; **A03_ch4b_eclampsia_labour_calc.py TOTAL FAILS: 0; A03_ch5_dental_chronic_calc.py FAILS: 0**; C08_ch2_heat_illness_calc.py ran; D03_sterilization_calc.py ran (the D03 script missing from the first build is now listed). X3_packet_spotchecks_20261204.py FAILS: 0 (Mg dilution, lidocaine, amoxicillin cap, pain-drug totals, pendulum lengths).

### 7.3 Sources added
ACOG bundle summary, Kansas perinatal algorithm, Davis's Drug Guide, WHO SPC for magnesium sulfate, IPPF/WHO appendix, WHO ELENA, NYAS, USPSTF (all as read by the A03 Ch4B run, excerpts only); CDC/NIOSH heat-related illnesses and CDC NCEH heat illness (C08 Ch2); frostbite and cooling excerpts named in A01 Ch4B s.19. X3 did not fetch any of them.

### 7.4 Open questions added
6. Should the book print magnesium sulfate, nifedipine and calcium gluconate doses at all for lay readers? If yes, with what wording (a label-first rule: "give what the label and a trained person direct")? (F11, F12) Obstetrician or midwife.
7. Are the ceilings for acetaminophen (3,000 mg/day adult) and ibuprofen (1,200 mg/day) and the child mg/kg figures right, and is "every 8 h" the correct fix for the self-contradictory interval ranges? (F17) Pharmacist.
8. Is a 4.5 / 7 mg/kg lidocaine ceiling and a 1.8 mL cartridge the right Canadian figure? (F15) Dentist or pharmacist.
9. Is the frostbite bath temperature range and duration (37-39 C, 30 min) and the rest of the A01 Ch4B cold-injury advice complete and safe for lay readers? (F19) Wilderness-medicine instructor.
