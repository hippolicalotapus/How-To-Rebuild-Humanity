# D03 Advanced Medicine and Pharmaceutical Production: volume plan

Plan fixed 2026-12-05. A volume is finished when every chapter below is DONE.

## Scope reading taken
`registers/COMPLETION-RUN-RULES.md` lists D03 as "medical and veterinary". `handoffs/decisions/DECISION-001` is in force: D03 is "Advanced medicine and pharmaceutical production", and veterinary care is a section of D03 (chapters 10 and 11 here). This plan follows DECISION-001 and keeps the veterinary content.

"Pharmaceutical production" in this volume means only what a village can do safely and cleanly: preparing simple, benign preparations from plants and household materials (teas, infusions, tinctures, salves, rehydration solution, sugar paste, saline), measuring, labelling and storing them, and hygienic compounding of simple safe preparations from existing stock (dividing tablets, making a weighed liquid dose from a crushed tablet). It does not mean synthesising or fermenting drugs.

## Title
How To Rebuild Humanity, Volume D03: Advanced Medicine and Pharmaceutical Production. Sterile processing and infection control, fluids, dosing of salvaged medicines, simple plant preparations and hygienic compounding, wound surgery, pain without anaesthesia, obstetric emergencies, dental care, diagnostics, veterinary care and the records that keep a small clinic safe.

## Reader
The person a settlement has made its health worker: a nurse, medic, vet technician, pharmacist or an able volunteer who has finished A03 and now runs a clinic corner, a birth room or a livestock health round. They can read, weigh, measure and keep a ledger. They are not a physician, and this volume says so repeatedly. Where a step needs a trained clinician it says "consult a clinician where available" and gives the best interim action for when none is.

## Safety class
Class 1 (life-safety, high consequence if wrong). Every chapter opens with warnings. Dose, concentration, sterilising time and rehydration figures are conservative and are all marked `[UNVERIFIED]` until task X18 checks them against a current reference. Where a figure comes from the source files written earlier in this project, it is carried forward and marked, not treated as checked. Procedures that need a trained person say so. Veterinary doses are never given by analogy from human tables.

## Content limits for this volume
- Forbidden and absent: pathogen or toxin culture or production; production, synthesis or extraction of illicit drugs or narcotics; antibiotic fermentation or "natural penicillin" from cultured moulds (the source text in `central-alberta-library/v03-c03` section 5.4 that touches this is not carried forward); any weapon-like use of any material.
- No sterile injectable manufacture. Parenteral products are never made from raw materials in this volume.
- Plant preparations: benign plants only; toxic-plant recognition is for avoidance and first response.

## How D03 differs from A03
- A03 is the household and carer level: first line of infection control, wound care, dose tables and birth attendance with no clinic.
- D03 is the clinic level. It gives the processes (validated sterile processing, ledgers, dose arithmetic, compounding, diagnostic reasoning, wound surgery steps, obstetric emergency protocols, veterinary rounds) a trained health worker needs to run a clinic safely and repeat results. It cites A03 for the household procedure and does not repeat it.

## Prerequisites
- Read in order: ch 1 before every chapter that touches an instrument, dressing or injection site; ch 2 and ch 3 before ch 4, 5, 7 and 10; ch 12 last.
- From other volumes (cited, not repeated): A01 ch 1 water treatment and first aid; A03 ch 1 hygiene and bleach arithmetic; A03 ch 2 sterilising and wound care; A03 ch 3 recognising infection; A03 ch 4 sick-room, isolation and rehydration; A03 ch 5 sanitation; A03 ch 6 salvaged and herbal medicines and dose tables; A03 ch 7 and ch 8 pregnancy, birth and newborn; A03 ch 9 dentistry and pain; A03 ch 10 minor surgery; A03 ch 11 chronic conditions; A03 ch 12 mental health; A02 livestock (central-alberta-library `v02-c05`) for husbandry; A04 for glass, soap, lye, alcohol and charcoal; A05 for stoves and pressure vessels; D02 for chemistry of reagents; D01 for toolmaking.

## Regional note
Source text was written for central Alberta (about 53 N; elevation 650 to 950 m; long winters; prairie and boreal plants and livestock). Altitude corrections to sterilising (ch 1), plant lists and harvest windows (ch 4) and livestock species (ch 10, 11) are labelled "central Alberta" and followed by the method to re-derive them elsewhere.

## Sources
- B = `central-alberta-library/v03-c01` to `v03-c06` and addenda (hygiene, sanitation, herbal medicine, childbirth, dentistry and surgery, mental health), and `v02-c05` livestock and `v09-c04` medical technology (cited).
- D = `development/D03/D03-ch1-20261203T195243Z-sterilizing-instruments-and-dressings-steam-dry-heat-and-verification.md` (folded into ch 1) and `development/A03/*` supplements (rehydration, disinfectant arithmetic, wound care, sick-room, birth, dental).
- M = `manuscript/A03/` chapters 1 and 2 (cited).
- Calculation scripts already in the repository: `review/calc/D03_sterilization_calc.py` and `A03_rehydration_calc.py`. Chapters state which numbers came from them. The scripts were not re-run in this writing run.

## Chapters

Status values: TODO, PART n, DONE.

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-sterile-processing-and-infection-control.md | Sterile processing and infection control | What sterile means in numbers, cleaning, steam and dry-heat sterilising with altitude correction, wrapping, storage and shelf life, paper records and proof of a cycle, clinic zoning, hand scrub, gloves, sharps and waste. | D D03-ch1 (all); B v03-c01, pass4 addendum; D-DIS, D-WND2; cite M A03 ch 1, ch 2. | DONE |
| 2 | ch02-fluids-and-oral-rehydration.md | Fluids, oral rehydration and the clinic water supply | Classifying dehydration, mixing and checking oral rehydration solution from packets or salt and sugar, dosing by weight, cereal-based solution, feeding and zinc, failure modes, and what needs a clinician (intravenous fluid is not covered). | D-ORS (all); B v03-c03 section 2.1; B v03-c02 outbreak sections; cite A03 ch 4. | DONE |
| 3 | ch03-dosing-storage-and-safe-use-of-medicines.md | Dosing, storage and safe use of salvaged medicines | Reading labels and imprints, shelf life and what degrades, dose arithmetic by weight, adult and child tables for common pain, fever and antibiotic drugs, special groups, allergy and overdose response, rationing and stewardship. | B v03-c03 section 1 and pass2 addendum; cite A03 ch 6. | DONE |
| 4 | ch04-plant-preparations-and-hygienic-compounding.md | Pharmacy from plants and hygienic compounding of simple preparations | Teas, decoctions, tinctures, oil infusions and salves, sugar paste and honey dressing, saline irrigation, dividing tablets and making weighed doses, labelling, shelf life, the clean compounding corner, and what is never made. | B v03-c03 sections 2 to 4 and 7 to 10; D-WND1 (saline); cite A04. | DONE |
| 5 | ch05-wound-surgery-basics.md | Wound surgery basics | Assessment, irrigation, debridement limits, closure or leave open, suturing and tissue adhesive from salvage, abscess drainage, burns, tetanus risk, after-care and the stop-and-refer table. | B v03-c05 (surgery); D-WND1; cite A03 ch 10. | DONE |
| 6 | ch06-pain-control-without-anaesthesia.md | Pain control without anaesthesia | Pain scales, non-drug methods, local measures, salvaged analgesic ladders, positioning and splinting, procedural pain plans, and why general anaesthesia is out of scope. | B v03-c05 (pain); B v03-c03 section 3; cite A03 ch 6, ch 9. | DONE |
| 7 | ch07-obstetric-emergencies.md | Obstetric emergencies | Bleeding before and after birth, obstructed or long labour, shoulder dystocia, eclampsia, cord events, retained placenta, infection, newborn not breathing, and transfer timing. | B v03-c04; D-BIRTH1, D-BIRTH2; cite A03 ch 7, ch 8. | DONE |
| 8 | ch08-dental-and-oral-care.md | Dental and oral care | Prevention, triage of toothache, dangerous face and neck infections, draining an abscess, temporary fillings, extraction limits, trauma and instruments. | B v03-c05 (dentistry); D-DENT; cite A03 ch 9. | DONE |
| 9 | ch09-diagnostics-and-clinical-measurement.md | Diagnostics and clinical measurement | Vital signs, weight and growth, temperature, urine and stool checks, simple microscopy without culture, pregnancy and anaemia signs, reasoning from signs, and what tests cannot be done. | B v03-c01, c05; B v09-c04; cite A03 ch 3. | DONE |
| 10 | ch10-veterinary-herd-health-and-treatment.md | Veterinary care I: herd health, examination and treatment | Species-by-species examination, vital signs, handling, vaccination as stored products only, parasite control, wounds, lameness, bloat, dosing and withdrawal times, and humane limits. | B v02-c05 and pass4 addendum; cite A02 livestock, A03 ch 6. | DONE |
| 11 | ch11-veterinary-birthing-emergencies-and-zoonoses.md | Veterinary care II: birthing, emergencies, zoonoses and humane killing | Calving, lambing and foaling help, retained afterbirth, mastitis, milk fever, poisoning, zoonoses and carcass rules, notifiable signs, and humane slaughter and euthanasia. | B v02-c05; cite A02, A03 ch 1, ch 3. | TODO |
| 12 | ch12-clinic-records-stock-and-triage.md | Clinic records, stock control and triage | Patient and treatment ledgers, drug and supply ledgers, triage, handover, audit and incident review, training and printable tables of the volume. | All chapters; B v07-c06 records. | TODO |

## Cross-references to A03 (by chapter number)
D03 ch 1 -> A03 ch 1, ch 2. D03 ch 2 -> A03 ch 4. D03 ch 3 -> A03 ch 6. D03 ch 4 -> A03 ch 6 and ch 2. D03 ch 5 -> A03 ch 10, ch 2. D03 ch 6 -> A03 ch 6, ch 9. D03 ch 7 -> A03 ch 7, ch 8. D03 ch 8 -> A03 ch 9. D03 ch 9 -> A03 ch 3. D03 ch 10 and 11 -> A02 livestock, A03 ch 3, ch 5. D03 ch 12 -> A03 ch 11, ch 12.

## Figures (volume level)
F-D03-01 clinic zoning plan; F-D03-02 pressure-cooker cross-section with parts numbered; F-D03-03 lethal rate against steam temperature (existing: `development/illustrations/D03/D03-F01-lethal-rate-vs-steam-temperature.svg`); F-D03-04 oral rehydration mixing card; F-D03-05 dose-by-weight card; F-D03-06 compounding corner layout; further figures per chapter. Drawn by X19, not by the writer.

## Writing notes for later runs
- Chapters 5 to 12 are not written. The same standard applies: warnings first, numbers marked `[UNVERIFIED]`, no invented sources.
- Chapters 1 and 3 are the safety-critical ones for X18 (sterilising times, bleach strengths, dose limits).
- The "natural penicillin" section (B v03-c03 5.4) and any culture-based material are excluded from this volume.
