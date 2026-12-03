# DECISION-002: Correction proposals, original reassembly, specialist review

Decided: 2026-12-03, on the owner's instruction ("Do what's best for the 8"). Owner: Colin. In force until changed by a new dated decision file.

## A. What "approved" means from now on
The correction register said a correction is approved only after specialist review. No specialist is available and no spend is authorized, so nothing could ever move. This decision separates two things:

- **Owner-approved:** the owner accepts the correction as the working text, to be written into the books as an additive correction note beside the unchanged original. It carries its verification label and, for safety-critical items, the banner "Not specialist-reviewed".
- **Specialist-reviewed:** a named reviewer, date and scope recorded in registers/VERIFICATION-REGISTER.md. Nothing is labelled this until that record exists.

Originals are never edited. A correction note never raises a label above what was actually done.

## B. Decisions on the correction proposals

### Tier 1: approved now (arithmetic or internal consistency, reproduced by a script, no outside fact needed)
Write each as an additive correction note, label Calculation-checked.

C-W03-1, C-W03-4, C-W03-5, C-A01-FW-1, C-A03-2, C-A05-1, C-A06-2, C-A06-3, C-A07-1, C-A07-2, C-A07-3, C-A07-4, C-A07-5, C-A08-2, C-A09-3, C-A09-4, C-A10-1, C-A10-2, C-A10-3, C-A10-9, C-A10-10, C-A02-2 (note only).

C-A05-1 is approved with its planning figure (12.6 m for 3 m3/s at 0.3 m depth) and the wording "ideal weir formula, not dam-safety reviewed".

### Tier 2: approved in principle, gated on a primary-source check
Integrate only after task X4 records that a primary or authoritative source agrees (Health Canada, Alberta government, CDC, WHO or equivalent). If the source disagrees or cannot be found, the item drops to Tier 3. Label Source-supported at most, with the banner "Not specialist-reviewed".

- **C-W04-1 (well shock).** Adopt at least 100 mg/L free chlorine, 12 h contact, worked example 2.0 L of 5% bleach per 1,000 L of well water (corrected by erratum E1 below; the original 4.8 L figure was wrong). The older figure of 50 mg/L is retired as the standard, not deleted from the original. X4 must confirm the dose and contact time against CDC and Alberta guidance first.
- **C-W04-2** (post-shock testing and boiling until a lab test is clear).
- **C-A10-5 and C-A10-7** (Health Canada cooking temperatures: whole poultry and game birds 82 C, game 74 C, fish 70 C).
- **C-A10-8** (add an RH limit to the dew-point rule).
- **C-A01-SH-1** (minimum ventilation of a sealed refuge; the CO2 limit needs a primary source).
- **C-B09-1** (altitude boiling time; CDC and EPA differ, use the stricter and say so).
- **C-A03-1** (home oral rehydration mix ranges; interim measure only).
- **C-A04-BL-3** (add the experimental bloomery figures as a note beside the original range).

### Tier 3: held (inputs unverified, sources conflict, or needs a test)
No integration until a primary source or a physical test settles it. Each keeps its row as Proposed.

C-W03-2 (aged-bleach multiplier), C-W03-3 (pool-shock stock), C-A04-HT-1 and C-A04-HT-2 (temper temperatures: two secondary sources disagree; keep the original, test on scrap steel), C-A02-1, C-A02-3, C-A06-1, C-A06-4, C-A06-5, C-A10-4, C-A10-6, C-A10-11, C-A10-12.

### Closed
- **C-W03-AUD.** The audit's ~45 mg/L figure could not be reproduced (recalculation gives 4.55–4.90 mg/L). Closed as not reproducible. The audit text stays as a record. Reopen only if the audit author supplies the basis.
- Entries marked "Fixed in draft", "Noted" or "Recorded" in the register need no decision. Source conflicts such as C-C01-1, C-C07-1 and C-C06-1 stay open for X4 and for the volumes that own them.

## C. Byte-for-byte reassembly of the originals: done, clean
Run 2026-12-03 on the starter ZIP, extracted to a separate temporary directory.
- All ten original volumes match SHA256SUMS.
- For every volume, every section and addendum file in editorial/inventory.json is found as an exact contiguous substring of the original. 0 files missing, 0 overlaps, 0 gaps between files.
- Covered bytes equal the original size minus 2 in every volume. The 2 bytes are two newline characters (0x0A 0x0A) at the start of each original, before the first section.
- The reassembly is therefore lossless. The 2-byte residue is explained. Open item closed. The ordering of sections inside each original is as listed in inventory.json.

## D. Specialist review and physical testing
No expenditure is authorized and none is made. The plan costs nothing:

1. **Banner rule.** Every safety-critical page carries its verification label and the line "Not specialist-reviewed". Nothing is called Specialist-reviewed or Physically tested without a named reviewer or test record, with date and scope, in the verification register.
2. **Review order** (by harm if wrong): (1) water, wells and chlorination, (2) first aid and medicine doses, (3) CO, stoves, chimneys and fire, (4) structural spans, roofs and ice loads, (5) food preservation and safe temperatures, (6) electrical and EMP protection.
3. **Reviewer packets.** Task X3 prepares one packet per domain: scope, the claims at stake, the scripts that reproduce the numbers, the sources used, and the open questions. The owner approaches reviewers when ready (for example a public-health inspector, a gas fitter or engineer, a nurse or pharmacist). Volunteer review is fine; record who and what they covered.
4. **Cheap tests the owner can do.** Dropper calibration (count drops into a measured 5 mL), thermometer check in ice water and boiling water, pendulum period, seed-drill tray test, stove draught and CO alarm check. Task X3 lists the test steps and a results form for each; results go in the verification register as Physically tested only when the owner records them.
5. **Print-first.** Before any print run, the review state of every safety-critical page must be visible on the page.


## Erratum E1 (2026-12-03)
C-W04-1 originally gave "about 4.8 L of 5% bleach per 1,000 L". That is wrong for 100 mg/L. Arithmetic: 5% bleach is 50 g/L available chlorine; 100 mg/L = 100 g per 1,000 L; 100 / 50 = 2.0 L per 1,000 L (1.9 L at 5.25%). 4.8 L gives 100 mg/L in 2,400 L, or 240 mg/L in 1,000 L. Found by X4 (C-W04-1a, review/calc/X4_primary_source_checks.py); re-derived here. Dose (at least 100 mg/L) and 12 h contact stand. Integrators must state the well volume in the worked example. Not specialist-reviewed.
