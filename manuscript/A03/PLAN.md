# A03 Medicine: volume plan

Task W02. Plan fixed 2026-12-04. A volume is finished when every chapter below is DONE.

## Title
How To Rebuild Humanity, Volume A03: Medicine. Preventing infection, caring for wounds and the sick, sanitation, medicines, childbirth, children, teeth, minor surgery, long-term illness and the mind, when there is no clinic to send anyone to.

## Reader
An adult with no medical training who has become the person others bring the sick and injured to: a household carer, a birth attendant, the settlement's sanitation lead or welfare lead. They can read, measure and keep a notebook. They have a kitchen, fire, clean water (A01), salvaged supplies that are running down, and no pharmacy, laboratory or hospital. A trained nurse, midwife, dentist or doctor may be present. Where one is, each chapter says which steps to hand to them.

## Prerequisites
- A01 comes first for the first hour: bleeding, airway, shock, splints, burns, cold injury, and making water safe to drink. A03 starts where first aid ends.
- Inside this volume: chapter 1 before everything else. Chapter 2 before chapters 9 and 10. Chapter 3 before chapters 6, 7 and 10. Chapter 6 holds the dose tables that chapters 3, 7, 8, 9, 10 and 11 point to.
- From other volumes (cited, not repeated): A01 for water treatment and first aid; A02 for food preservation, nutrition and safe use of composted waste on land; A04 for making soap, lye, alcohol for disinfection, charcoal, cloth and glassware; A05 for stoves, pressure vessels and pumps; A06 for building privies, soak pits, sick-rooms and settlement drainage; A07 ch 9 for why germs cause disease (A03 says what to do); A08 for burial customs, quarantine rules, leadership and conflict; A09 for medical equipment and anything needing a laboratory.

## Regional note
The baseline text was written for central Alberta (about 53° N, 650 to 950 m elevation, long winters, frozen ground, prairie and boreal plants and animals). Its altitude corrections for pressure sterilising, frost-depth and winter latrine designs, plant lists, harvest calendar, zoonoses, seasonal sanitation calendar and morale calendar are kept and labelled "central Alberta". Each is followed by the method for working out the local equivalent.

## Content limits for this volume
- Medicines (ch 6) covers the use, storage, rationing and dosing of salvaged medicines, and simple preparations of benign plants (teas, salves, rehydration solution). No synthesis or extraction of narcotics or any illicit drug, no home culturing of moulds or other organisms, no toxin preparation. The existing "do not attempt" entries (mould "penicillin", poppy and wild-lettuce extraction, improvised general anaesthesia) are kept as warnings.
- Toxic plants are covered for recognition, avoidance and first response to poisoning only.
- Every procedure states its precautions, when to stop, and what needs a trained person. Procedures the source grades X (do not attempt) stay graded X.
- Suicide-risk material (ch 12) covers recognising risk, asking, staying with the person and making the surroundings safer. It gives no method detail.
- Drug doses, disinfectant strengths and sterilising times are safety-critical. Any figure not checked against a source in the run that writes it is marked `[UNVERIFIED]` for task X18.

## Sources
- B = `central-alberta-library/` (the six Vol 3 chapter files and three pass addenda). The six main files are the same text as `manuscripts/C03/` in `How-To-Rebuild-Humanity-starter.zip`, and two addenda are also in the zip under `editorial/addenda/`. The zip is a check copy only.
- D = `development/A03/` (eight quantified supplements written 2026-12-03 and 2026-12-04). Short names used below:
  - D-ORS = `A03-ch1-20261203T200000Z-rehydration-field-chapter.md`
  - D-DIS = `A03-ch1-20261203T200554Z-disinfectant-arithmetic.md`
  - D-WND1 = `A03-ch1-20261203T211622Z-wound-care-irrigation-closure-and-escalation.md`
  - D-WND2 = `A03-ch1-20261203T211623Z-wound-irrigation-and-steam-sterilising.md`
  - D-SICK = `A03-ch1-20261203T234500Z-sick-room-ventilation-isolation-and-outbreak-numbers.md`
  - D-BIRTH1 = `A03-ch4-20261203T233000Z-childbirth-bleeding-newborn-warmth-and-numbers.md`
  - D-BIRTH2 = `A03-ch4-20261204T150000Z-pre-eclampsia-eclampsia-labour-clock-and-transfer-timing.md`
  - D-DENT = `A03-ch5-20261204T120000Z-dental-infection-and-chronic-condition-continuity.md`
- Calculation scripts already in `review/calc/A03_*.py` (with saved outputs) back the D files. Chapters cite them in their verification notes. W02 does not edit them.
- Corrections C-A03-1 to C-A03-19 (and C-A03-5a) in `registers/CORRECTION-REGISTER.md` are applied in the chapter named in the last table below. Where two D files disagree (C-A03-7, irrigation pressure target), the chapter states both figures, uses the more cautious one and marks it `[UNVERIFIED]`.
- Every substantive section of every source file is assigned to a chapter below. Revision logs and "what was checked" notes are not reprinted. Their open items go into each chapter's verification notes.
- Related material owned by other volumes is cited, not copied: `development/A01/` water and sanitation-continuity files (A01), `central-alberta-library/v09-c04-*` medical technology (A09), `v01-c04` first aid (A01).

## Chapters

Status values: TODO, PART n, DONE.

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-hygiene-handwashing-disinfectants.md | Stopping infection before it starts: how disease spreads, hand-washing, soap and disinfectants | Why infection is the main killer, the routes of spread, hand-washing method and stations, washing with no soap, mixing bleach, hypochlorite powder and hand-rub alcohol to the right strength from any stock, what to use when the bleach runs out, and everyday personal, food, laundry and farm hygiene. | B v03-c01 §1, §2, §3, §4.1 to §4.3, §8.1, §8.2, §8.4 to §8.6, §9.5, §13 checklists A, E, G, §14. B v03-c01 pass4 part A (items on bleach and hand-washing), part J. D-DIS (all). B v03-c02 pass3 §2.12.1 (disinfection ladder). B v03-c03 §2.6, §9 (soap pointer); pass2 card A (hand-washing half). | DONE |
| 2 | ch02-sterilising-and-wound-care.md | Sterilising tools and caring for wounds | Setting up a clean corner, boiling and pressure-steam sterilising with the altitude correction, dressings, gloves and sharps, cleaning and irrigating a wound with a measured jet, the close-or-leave-open decision, dressing, special wounds, tetanus risk, honey, sugar and moss dressings, the daily wound check and the wound kit. | B v03-c01 §4.4, §5, §6, §7.1, §7.4, §13 checklists B, F. B v03-c01 pass4 parts A.2, A.3, E. D-WND1 (all). D-WND2 (all). B v03-c05 §2 (levels of clean, clean field), §3 (improvised instruments). B v03-c03 §2.2, §2.3, §2.4, §4.1 to §4.7; pass2 card A (wound half). | PART 2 |
| 3 | ch03-recognising-and-treating-infection.md | Recognising and treating infection | Taking vital signs with no instruments, the infection ladder from local redness to sepsis, fast-moving emergencies, which infection is it, using a small stock of salvaged antibiotics, the honest outlook without them, ticks, animal-borne infections and winter hazards (central Alberta baseline). | B v03-c01 §7.2, §7.3, §7.5, §7.6, §10, §12, §13 checklist C. B v03-c01 pass4 parts B, C, D, F, H, I. B v03-c05 §1.2, §1.3. B v03-c03 §5.1, §5.2, §5.6 (decision aid; doses stay in ch 6). B v03-c02 pass3 part D (animal waste diseases). | TODO |
| 4 | ch04-sickroom-isolation-outbreaks-rehydration.md | The sick-room, isolation, outbreaks and rehydration | Setting up and airing a sick-room, masks, isolation periods and the dated patient card, recognising an outbreak, case definition and line list, making and dosing oral rehydration solution, vomit and diarrhoea clean-up, special cases and the outbreak supply budget. | B v03-c01 §9.1 to §9.4, §13 checklist D. D-SICK (all). D-ORS (all). B v03-c02 §2.13 (all). B v03-c02 pass3 part C (§2.13.6 to §2.13.9), F.2. B v03-c03 §2.1, §3.3 (fever care); pass2 card B. Cite ch 8 for children. | TODO |
| 5 | ch05-sanitation-waste-pests.md | Sanitation: latrines, compost toilets, greywater, garbage and pests | Day-one hands, bucket and trench, choosing a system, pit and trench latrines with safe digging, systems for frozen ground and high water, compost toilets and safe use of waste, cleansing, nappies and menstruation, greywater and soak-pit sizing, garbage, medical waste and remains, pest control, cleaning and laundry, settlement layout and the seasonal calendar (central Alberta baseline). | B v03-c02 §2.1 to §2.12, §2.14 to §2.20, chapter summary. B v03-c02 pass3 parts A, B (§2.4.7, §2.6.5, §2.6.6, §2.9.1), E, F.1, F.3, G, H. B v03-c01 §8.3. Cite A01 for the first 72 hours and A06 for building. | TODO |
| 6 | ch06-medicines-salvaged-and-herbal.md | Medicines: salvaged drugs, doses, and what plants can and cannot do | Evidence grades, using salvaged medicines first, adult and child dose tables by weight, interactions and special groups, pain and fever, skin, gut, cough and sleep remedies, what does and does not work against infection, making teas, decoctions, oils and salves from benign plants, shelf life, toxic plants to learn first and first response to poisoning, the medicine garden (central Alberta baseline), household kit and record sheets. | B v03-c03 §0, §1, §2.5, §3.1, §3.2, §3.4, §4.8, §5.3 to §5.5, §6, §7, §8, §10, §11, §12, §13, §14. B v03-c03 pass2 parts 1 to 6 (cards C, D, water hemlock card, extra toxic plants, planners, worked examples, household kit, interactions). Apply C-A03-18. | TODO |
| 7 | ch07-pregnancy-labour-birth.md | Pregnancy, labour, birth and its emergencies | Emergency cards, what kills and what saves, pregnancy care and danger signs, supplies, normal labour and birth by stage, the six-hour watch, bleeding after birth with measured blood loss, prolonged labour and the labour clock, pre-eclampsia and eclampsia, other complications, the decision to move the mother, and loss of a pregnancy. | B v03-c04 §0, §1, §2, §3, §4, §5, §6, mother's items in §12, §13, §14. D-BIRTH1 (mother's sections: bleeding numbers, drug arithmetic, clock card, supply budget). D-BIRTH2 (all). B v03-c03 §6.6. Apply C-A03-8, -9, -17, -19. | TODO |
| 8 | ch08-newborn-feeding-child-care.md | The newborn, feeding and child care | The baby who is not breathing, warmth, the weak or early baby, care in the first days and weeks, newborn danger signs, breastfeeding and its problems, feeding when the mother cannot, solid food, growth, childhood diarrhoea, fever and breathing illness, child safety, and what can be done about vaccination. | B v03-c04 §7, §8, §9, §10, §11, child items in §12, §13, §14. D-BIRTH1 (newborn warmth sections). B v03-c01 §10. B v03-c03 §1.4 (pointer to ch 6 dose table). | TODO |
| 9 | ch09-dentistry-and-pain-control.md | Teeth, mouth and controlling pain for procedures | Daily prevention, toothache triage, dangerous dental infections, draining a gum abscess, temporary fillings, extraction, broken and knocked-out teeth, gum care, jaw dislocation, and pain control: salvaged local anaesthetic with dose ceilings, cold, comfort measures, and the limits when there is none. | B v03-c05 §4 (all), §5 (all), §12.3, dental rows of §11. D-DENT (dental sections: anaesthetic ceilings, course counts, pain-drug ceilings). Apply C-A03-13, -14, -16. | TODO |
| 10 | ch10-minor-surgery-fractures-limits.md | Minor surgery, difficult fractures and where to stop | The core rules and the act, wait or refer table, draining a skin abscess, exploring and cleaning wounds, suturing, other minor procedures, after-care, fractures needing more than a splint, amputation as a last resort, and the procedures not to attempt. | B v03-c05 §1.1, §6, §7, §8, §9, surgical rows of §11, §12.1, §12.2, §13, §14. Cite ch 2 for the clean field and A01 for splints. | TODO |
| 11 | ch11-chronic-conditions.md | Living with long-term illness without a pharmacy | Storing and stretching medicines, never stopping suddenly, sick-day rules, diabetes, high blood pressure, asthma and other long-term conditions, insulin and inhaler arithmetic, rationing and its ethics, and the chronic-care shelf. | B v03-c05 §10 (all), §12.4, chronic rows of §11. D-DENT (chronic sections: insulin and inhaler runway, continuity). B v03-c06 §8.1 (medicines for mental illness, pointer). Apply C-A03-15. | TODO |
| 12 | ch12-mental-health-grief-morale.md | Mind, grief and morale | What normal distress looks like, daily routines and sleep, grief and ritual, checking the body first, crisis states and how to handle them, suicide risk (asking, staying, making safe), existing mental illness, addiction and dementia, children and families, peer support and the welfare team, leading a discouraged group, caring for carers, the long dark (central Alberta baseline) and the cards. | B v03-c06 (all sections §1 to §17 and summary). Cite A08 for governance and conflict procedure. | TODO |

## Old to new numbering
Other volumes cite the central Alberta text as "Vol 3 ch N". Use this table when fixing cross-references.

| Old (Vol 3) | New (A03) |
|---|---|
| ch 1 Infection control, hygiene and wound care | ch 1 (hygiene, disinfectants), ch 2 (sterilising, wounds), ch 3 (infection), ch 4 (sick-room, isolation) |
| ch 2 Sanitation, waste and disease prevention | ch 5; outbreak response §2.13 to ch 4; disinfection ladder to ch 1 |
| ch 3 Herbal and natural medicine | ch 6; ORS to ch 4; wound dressings to ch 2; infection decision aid to ch 3 |
| ch 4 Childbirth, infant and child care | ch 7 (mother), ch 8 (newborn and child) |
| ch 5 Dentistry, surgery, anaesthesia, chronic conditions | ch 9 (teeth, pain control), ch 10 (surgery), ch 11 (chronic); sterilising §2 and §3 to ch 2; sepsis §1.2 to ch 3 |
| ch 6 Mental health, grief, morale | ch 12 |

## Where each logged correction is applied

| Correction | Subject | Chapter |
|---|---|---|
| C-A03-1 | Home ORS spoon ranges | 4 |
| C-A03-2 | 0.5% bleach mix arithmetic | 1 |
| C-A03-3, -6 | Pressure sterilising at altitude | 2 |
| C-A03-4, -7 | Irrigation pressure and the squeeze bottle | 2 |
| C-A03-5, -5a | Tetanus table | 2 |
| C-A03-8, -9 | Pregnancy dating, blood-loss counts | 7 |
| C-A03-10, -11, -12 | Airing, isolation dates, mask and ventilation comparison | 4 |
| C-A03-13, -14, -16 | Ibuprofen and acetaminophen daily ceilings, child lidocaine | 9 (and the ch 6 dose table) |
| C-A03-15 | Sugar for low blood sugar | 11 |
| C-A03-17, -19 | Pre-eclampsia stock, labour clock | 7 |
| C-A03-18 | Aspirin in pregnancy wording | 6 (and ch 7) |

These corrections were logged as proposals and none has had specialist review. The chapter uses the corrected, more cautious value and keeps `[UNVERIFIED]` on it unless the register records a source.

## Writing notes for later runs
- One authoritative home per table: bleach dilutions in ch 1; sterilising times and tetanus in ch 2; vital signs and the infection ladder in ch 3; ORS recipe and isolation periods in ch 4; every drug dose table in ch 6. Other chapters repeat only what a carer needs at the bedside (life-saving steps must be complete where they are used) and point to the home table for the rest.
- Chapters 2, 5, 6, 7 and 12 each have more than 80 kB of source and will probably need part files.
- The source carries many `[UNCERTAIN]` flags on doses and isolation periods. Carry each one over as `[UNVERIFIED]`. Do not drop a flag because the number looks familiar.
- The D files each contain a "20 elements" checklist and repeated front matter. Fold in their content, tables and worked examples, not their scaffolding.
- Figures already drawn for the D files (A03-fig numbers in their illustration sections) are listed in the chapter figure list by description. X19 owns the drawings.
- Order of work: chapters 1 to 12 in number order.

## Editor notes (X17)
Added 2026-12-04 by the editor task. Full rulings, with the source lines behind them: `registers/EDITOR-RULINGS.md` section 2. Nothing above is changed.
- A01 chapter numbers (A01 plan fixed 2026-12-04): water treatment, bleach drops and boiling for drinking water = A01 ch 3; water supply and storage = A01 ch 2; emergency sanitation in the first 72 hours = A01 ch 3; bleeding, airway, shock, CPR = A01 ch 7; splints, burns, cold and heat injury, first-aid pain control = A01 ch 8. Source text that says "Vol 1 Ch 1" for water becomes A01 ch 3 (treatment) or A01 ch 2 (supply).
- A01 ch 3 is the home for the drinking-water dose table. This volume prints no second one (the source already removed it from Vol 3 Ch 1 for that reason).
- Boiling times disagree between two sources of this volume (ruling X-002). The disinfection ladder going to ch 1 says 5 to 10 minutes for "cloths, dishes, instruments, small items". The instrument procedure going to ch 2 says 20 minutes from a full rolling boil. Ch 2 is the home for instruments and dressings (20 minutes). Ch 1 keeps the shorter time for dishes and household cloths only and points to ch 2. Both `[UNVERIFIED]`.
- Wound closure window (ruling X-003): the sources give under 6 hours, 6 to 8 hours, and 12 or 24 hours for the face. Ch 2 holds the one decision table. Ch 10 follows it. A01 ch 8 prints only "under 6 hours".
- Child acetaminophen (ruling X-004): ch 6 prints the safer rule of pass-2 addendum part G (15 mg per kg at most every 6 hours, 4 doses in 24 hours) as the instruction, with 5 doses as the ceiling. Ch 8 and ch 9 copy ch 6.
- Corrections C-A03-13 and C-A03-14 are also applied in A01 ch 8, which carries the same adult dose lines.
