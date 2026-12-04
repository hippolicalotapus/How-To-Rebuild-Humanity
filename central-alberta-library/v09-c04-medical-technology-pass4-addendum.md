# Vol 9, Ch 4: Medical Technology Restart — Pass 4 addendum

*Companion to `v09-c04-medical-technology.md` and its pass-2 and pass-3 addenda. **Add-only:** nothing in the main chapter or earlier addenda is cut or changed. Fold in at assembly. Date: 2026-12-04 (scheduled task T11, chapter 3 of 5).*

**Rule for this file.** Where this addendum, the main chapter, an earlier addendum and `QA-report.md` / `ERRATA-qa-major-items.md` disagree, **follow the safer value, and follow the Quick Reference (Vol 10 Ch 2) once it has been corrected as listed in Part B.** Tags: **[UNCERTAIN]** best-available figure; **[GEN]** general figure from memory; **[VERIFY]** needs a label, test or reference. Items marked **[CHECKED 2026-12-04]** were compared with an official or standard source during this pass (Part F).

**What this pass does.**
- **Part A.** Every wrong or weak cross-reference found in the chapter and its two addenda, with the correct target file.
- **Part B.** Open QA and ERRATA items that touch this chapter, closed with the safer value; plus three new conflicts found (sterilizer times in Vol 10, donor hemoglobin cut-offs, penicillin solvent step).
- **Part C.** Duplicate-material pointers to the one authoritative place.
- **Part D.** New material: Alberta sterilizer card with worked examples, cold-chain and ether-storage cards for Alberta heat and −30 °C, a clean-to-dirty processing room diagram, a "which bottle of bleach do I have" card, a 30-day clinic-bench set-up sequence, troubleshooting, and four fillable planners.
- **Part E.** Updated uncertainty register.
- **Part F.** Verification log with sources.

---

## PART A. Cross-reference corrections

Authority: the chapter map in `00-front-matter.md`. File names are given so an assembler can link them.

### A1. "Vol 9 Ch 5" used for drug choice and dosing — WRONG (all places)

Vol 9 Ch 5 is *Mechanized Farming and Fertilizer* (`v09-c05-mechanized-farming-fertilizer.md`). There is no pharmacy chapter. Pass-2 addendum C1 already corrects this, but the main chapter text has **not** been merged, so the wrong pointer is still live in these places. The correct target is given in each row.

| Where (main chapter) | Wrong text | Read instead |
|---|---|---|
| Opening note ("What this chapter does not do") | "Drug choice and dosing by infection will be in Vol 9 Ch 5" | "Drug choice and doses are in `v03-c03-herbal-medicine.md` §1.1 (adult table), §1.2 (pain and fever), §1.4 (children), §1.5 (pregnancy, kidney failure, elderly)." |
| §2.2 table, row for cinchona, ipecac, wormwood | "see Vol 3 Ch 3 and Vol 9 Ch 5" | `v03-c03-herbal-medicine.md` §1 and §5 only |
| §2.4 "Reality check" | "(Vol 3 Ch 3, Vol 9 Ch 5)" | `v03-c03-herbal-medicine.md` §1; the infection ladder is in this chapter's pass-2 addendum P2.3 |
| §4.2 table, row "Salvaged vet or hospital…" | "Vol 9 Ch 5" | `v03-c03-herbal-medicine.md` §1.1–1.5 (people) and **no** veterinary drugs for people without a label and a pharmacist-grade reference [VERIFY] |
| §5.6 "Why" (intestinal worms) | worm treatment "see Vol 9 Ch 5" | `v03-c03-herbal-medicine.md` (worm treatment row in §1.1 / §6); then re-test the stool as in §5.6 |
| §5.6 "Honest limits" | "Vol 9 Ch 5" | `v03-c03-herbal-medicine.md` §1 |
| §6.1 "What to do with results" (urinary infection) | "see Vol 9 Ch 5" | `v03-c03-herbal-medicine.md` §1.1 (bladder and kidney infection rows) and `v03-c01-infection-hygiene.md` §7 |
| §11 Key Points | "(Vol 3 Ch 3, Vol 9 Ch 5)" | `v03-c03-herbal-medicine.md` §1 |
| §12 Cross-References table row "Drug choice and dosing; antibiotics: Vol 9 Ch 5 (planned)" | planned chapter that does not exist | `v03-c03-herbal-medicine.md` §1.1–1.5; antibiotic history and stewardship: this chapter §2.5 and pass-2 P2.3 |
| §15 "Still to do" first bullet | "Cross-check against Vol 9 Ch 5 when written" | **Closed.** The cross-check is against `v03-c03-herbal-medicine.md` §1; this pass found the chapter gives no drug doses, so there is nothing to align. |

Pass-2 and pass-3 addenda: the nine mentions of "Vol 9 Ch 5" in the pass-2 addendum are all inside the correction (C1) itself, describing the error; they need no further change. Keep them, but do **not** copy them into the assembled chapter as instructions.

### A2. "Ice house (Vol 5 Ch 2)" and "Cold storage: Vol 5 Ch 2" — WRONG

Vol 5 Ch 2 is *Fuel, Charcoal and Heating*; it has no ice-house or cold-storage section (checked 2026-12-04). Affected: main §3.6 "Heat damage" row; main §12 row "Cold storage, ice houses"; pass-2 addendum cross-reference row "Cold storage: Vol 5 Ch 2" (about line 1003).

**Correct targets**
- Root cellars and cold storage of food: `v02-c03-food-preservation.md` (root-cellar part; its title lists Root Cellars).
- Insulation by sawdust or straw (the material, thickness and moisture cautions): `v06-c03-roofs-insulation-winter-house.md` (insulation materials table).
- A dedicated **ice-house construction** section does not exist anywhere in the library [checked]. It is added in outline in Part D3 below as a *cellar-and-jug* method for vaccines and drugs, not as a general ice house.
- Wells, spring-houses and well-houses: `v06-c04-wells-pumps-irrigation.md`.

### A3. "Hydrometers, thermometer physics: Vol 7 Ch 2" — right file, needs sections; and Vol 7 Ch 1 is not a hydrometer source

- `v07-c02-physics-mechanics.md` has **no** hydrometer or thermometer section by name. Use: **§7.1 Density and buoyancy** (why a float sinks to a depth set by liquid density; Archimedes; Experiment 4, density of an odd object), **§6.3 Expansion** (why a liquid in a tube rises with heat), **§6.1 Specific heat and latent heat**, **§1 Measuring Things First**.
- Making or using a hydrometer or alcoholmeter and the weigh-100-mL method: `v04-c06-basic-chemistry.md` §5.5 (**scale caveat:** see Part B item B8).
- Pass-2 and pass-3 addenda rows "Hydrometers, thermometers, measurement: Vol 7 Ch 1-2" and "Hydrometers, balances, measurement: Vol 7 Ch 1-2": read **`v07-c01-mathematics-measurement.md` (units, measurement) + `v07-c02-physics-mechanics.md` §7.1 and §6.3 + `v04-c06-basic-chemistry.md` §5.5**.
- Pass-3 "salt solutions of known strength (Vol 7 Ch 2)": the solutions are made by the weigh-and-dissolve method in `v04-c06-basic-chemistry.md` (salt/brine strength) and measured as in `v07-c02-physics-mechanics.md` §7.1.

### A4. "Hand-cranked machines (centrifuge): Vol 5 Ch 4" — misleading

`v05-c04-engines-machines.md` covers engines and shop machines. It has **no centrifuge**; it only warns that hand cranks kick back and that cast flywheel rims burst from centrifugal force. Affected: main §7.3 (blood handling, "a hand-cranked centrifuge made from a drill…"); main §12; pass-2 cross-reference row "Centrifuge, hand-cranked machines".

**Read instead:** the settling method already given in main §7.3 (stand 30–60 minutes and pipette from the bottom); gear and belt principles in `v07-c02-physics-mechanics.md` §3.7; and the **rotating-parts safety rule** in `v05-c04-engines-machines.md` (cranks, flywheels, belts).

**Safety addition.** Do **not** spin glass tubes in a home-built centrifuge unless the tubes sit in a **guard** (a closed metal or thick-wood box, lid latched) and the rotor has been run empty and balanced first. A tube that fails at speed throws glass and, if it held blood, **sprays it**. Settling by gravity is slower and safe, and is the default.

### A5. "Vol 1 Ch 4" (trauma and rescue breathing) — correct file, add section

`v01-c04-first-aid-trauma.md`: CPR and rescue breathing are **§6.6** (per the chapter map). Wherever this chapter or its addenda say "Vol 1 Ch 4" for rescue breathing or the newborn-and-adult breathing aids, add "§6.6". Acetaminophen limits in that file are §18 (max 3,000 mg/day; 2,000 mg for frail people, heavy drinkers, liver disease).

### A6. Other pointers checked and **confirmed correct** (no change)

| Pointer in this chapter | Target | Status |
|---|---|---|
| Vaccine stockpiles and priority use: "Vol 3 Ch 4 section 11" | `v03-c04-childbirth-child-care.md` §11 (§11.2 realistic, §11.3 priority order) | Correct |
| Outbreak steps: "Vol 3 Ch 2" | `v03-c02-sanitation.md` §2.13 Outbreak Response | Correct (add §2.13) |
| Wound care, bleach dilutions, honey: "Vol 3 Ch 1" | `v03-c01-infection-hygiene.md` §4.2 (bleach table), §4.4 (honey and sugar), §6 (wounds) | Correct (add sections) |
| Local anesthetic, dentistry, surgery limits: "Vol 3 Ch 5" | `v03-c05-dentistry-surgery-chronic.md` | Correct |
| Sterilizer altitude rule | `v03-c05` §1 sterilising text and `v03-c01` §5.2 | Agree with pass-2 C4 (see D1) |
| Ether emergency flowchart ("still to do") | `v10-c04-troubleshooting-decision-trees.md` §21.7 | **Exists. Close the to-do.** |
| "Did it sterilise?" tree | `v10-c04` §21.1 | Exists; one number conflicts (B5) |
| Salvaging medical stock; insulin and vaccine losses | `v09-c06-salvage-reverse-engineering.md` §2.3 (Hospitals, clinics, pharmacies and veterinary clinics) | Correct |
| Lenses and microscope building | `v04-c03-ceramics-brick-lime-glass.md` (glass); `v07-c04-biology-ecology-germ-theory.md` §4 (§4.1 magnification, §4.4 two-lens microscope, §4.6 measuring); `v07-c02-physics-mechanics.md` §12.1 (lenses and mirrors) | Correct (add §12.1) |
| Batteries for digital thermometers | `v05-c03-electricity-batteries.md` | Correct |
| Paper, ink, records | `v04-c05-cordage-basketry-adhesives.md`; `v07-c06-literacy-education-records.md` | Correct |
| Blood groups, inheritance | `v08-c05-population-family-genetics.md` | Correct |
| Consent, who decides for the unconscious | `v08-c02-law-justice-conflict.md`; group meetings `v08-c01-governance-decision-making.md`; ethics `v08-c06-culture-ethics-memory.md` | Correct |
| Mental health, humane care | `v03-c06-mental-health-morale.md` | Correct |
| Settlement fire safety | `v06-c06-settlement-planning-fire-safety.md` | Correct |
| Deficiency foods; MUAC feeding | `v02-c04-cooking-nutrition-fermentation.md`; `v03-c03-herbal-medicine.md` | Correct |
| Home canning and botulism (why pressure matters) | `v02-c03-food-preservation.md` | Correct |
| Glossary / quick-reference cards | `v10-c03-glossary-index.md`; `v10-c02-quick-reference.md` | Correct |
| Water for any sterile-fluid or washing use | `v01-c01-water.md` ("Vol 1 Ch 1" = this file) | Correct if read as water; the chapter map overrides the number |

**A7. Stale statement of what the library contains.** Pass-2 addendum C1 says "Vol 10 Ch 4, section 21, says the same" — correct (V10C4 §21 is "Medical technology failures"). Keep.

---

## PART B. QA-report and ERRATA items that touch this chapter — closed

| # | Item | Source | Resolution (safer value) |
|---|---|---|---|
| B1 | "Vol 9 Ch 5" dose pointers (~8–11 places) | QA-report V9C4 row, MINOR list; ERRATA "Minor consistency fixes" | Closed in A1 above. **Authoritative dose location: `v03-c03-herbal-medicine.md` §1.1–1.5.** This chapter gives no doses (re-checked: only unit conversions such as "grain = 64.8 mg" appear). |
| B2 | Ether/N₂O "do not make"; culture test plate; arm-to-arm transfusion Grade C | ERRATA 1; QA fixes list | **Confirmed in all three files.** No route, recipe or quantity for making ether, chloroform or nitrous oxide appears anywhere. Flame clearance **10 m**. Keep. |
| B3 | Ether flame clearance 3 m vs 10 m | pass-3 C11–C16 | **10 m** is the value. |
| B4 | TB wording ("check against Vol 3 Ch 1–2") | main §15, pass-2 and pass-3 to-do | **Checked and closed.** `v03-c01` §9 and §11: respiratory spread, N95 better than cloth masks for TB and measles, ventilation, "do not share small rooms," months of care. This chapter's §5.4 ("do not stain or smear tuberculosis-suspect sputum at home; dried material is an inhalation hazard") **agrees**; nothing to change. Add: **a cough lasting more than 3 weeks with weight loss or night sweats is treated as TB until shown otherwise: separate sleeping space, open windows, no slide-making from the sputum.** |
| B5 | **NEW.** Sterilizer times conflict between this chapter's pass-2 C4 and Vol 10 | `v10-c04` §21.1; `v10-c02` §6 table row "True sterilizing" | **Pass-2 C4 wins (safer).** (a) `v10-c04` §21.1 says a cooker stuck at 10 psi may be used for "at least 60 minutes … treat as uncertain." Pass-2 C4 shows 10 psi (about 115.6 °C) needs about **105 minutes** by the temperature-time rule, and recommends treating such a pot as a boiler with a lid. **Change §21.1 to: "Cannot reach 15 psi? Do not use it to sterilize instruments or anything entering the body; use DRY HEAT."** (b) `v10-c02` row "True sterilizing: 121 °C (15 psi / 103 kPa), 20–30 min" should read **"121 °C for at least 30 min at full pressure (CDC minimum for wrapped instruments); at 650–1,000 m run the dial gauge at 16–17 psi, or a weighted 15-psi canner for 40–45 min; dry heat 160 °C 2 h, 170 °C 1 h or 180 °C 30 min."** [CHECKED 2026-12-04, CDC; see F1] |
| B6 | **NEW.** Donor hemoglobin cut-off by copper sulfate: pass-2 C5 gives women 1.051 (about 12.0 g/dL) and men 1.053 (12.5) | This chapter's pass-2 C5; main §5.8 | **Conflicts with current standards.** AABB/FDA minimum for donors is **12.5 g/dL for everyone**, equivalent to solution **1.053**; the older, stricter male screen (also the WHO blood-safety module) is **1.055**. See F3. **Safer value: use 1.053 for all donors; use 1.055 for men if you can make it accurately; never use 1.051.** A woman who fails 1.053 is not bled that day. The 12.0 g/dL line in C5 is **withdrawn.** |
| B7 | **NEW.** Penicillin "Oxford process" step 5 uses ether or amyl acetate to extract the drug | main §2.4 | Conflicts with the chapter's own rule that no ether or flammable-solvent work is attempted outside a trained, salvaged-ether setting. **Safer rule (added): this chapter does not teach solvent extraction as a procedure. Step 5 is history only. The only home-scale use described is topical, crude, unpurified mould filtrate on a trial basis (Grade C); it is never injected, and mould work is done masked, outdoors or in a draft-free closed room, never in the kitchen.** Mycotoxin (for example patulin) risk is real, and a penicillin-type ring on a plate does not prove penicillin (pass-2 C3). |
| B8 | Alcohol 100-mL weights, scale unlabelled | ERRATA 9; `v04-c06` §5.5 | This chapter uses the weigh-100-mL method only by pointer. Wherever it says "weigh 100 mL," add: **"Weights depend on whether the percent is by volume or by weight. By volume: 40 % ≈ 94.8 g, 70 % ≈ 88.6 g per 100 mL. By weight: ≈ 93.5 g (40 %) and 86.8 g (70 %). Read the label on your table."** (From ERRATA 9 [GEN].) |
| B9 | Quarantine lengths differ across the library (7 / 10 / 14 days) | QA-report MINOR | Main §3.7 gives only the principle ("at least the longest incubation time"). Add: **use the disease-specific incubation table in `v03-c02-sanitation.md` §2.13; if the disease is unknown and respiratory, keep exposed people apart for 14 days; if diarrhoeal, two incubation periods (about 2 weeks) with no new cases, as in §2.13 step 13.** |
| B10 | Hantavirus incubation 1–8 vs 1–6 weeks | QA-report MINOR | Not in this chapter. The safer value for rodent-dropping cleanup advice elsewhere is **1–8 weeks** (longer window). No change here. |
| B11 | Stale "Fixed / not fixed" statuses | ERRATA 1 | For this chapter the status is: **V9C4 ether and N₂O not made, culture removed — fixed.** Dose pointers — **fixed in addendum, not yet in main text.** |
| B12 | Dakin solution strength and bicarbonate amount "[VERIFY], defer to Vol 3 Ch 1" | pass-3 P3.2.3, to-do | **Resolved by deferral and by check.** Use only `v03-c01` §4.2: **0.025 % (5 mL of 5 % bleach per litre of boiled, cooled water), fresh daily, wounds that are dirty or infected only, rinse out at once.** [CHECKED 2026-12-04: a review source gives dilute Dakin at 0.05 %–0.025 % for irrigation; see F2.] The original Carrel–Dakin strength (about 0.45–0.5 %) is **history only and is not used on tissue in this library.** Bicarbonate buffering: **optional and not needed at 0.025 %**; if a reference gives an amount, follow the reference [VERIFY]. |
| B13 | Hand-washing / bleach tables duplicated (Vol 3 Ch 1 vs Ch 2) | brief | Pointers in Part C. |
| B14 | Storage-limit warning ("project knowledge ≈ 1.72 MB of 2.0 MB") | QA-report | Not a chapter item; noted for assembly planning: this chapter plus addenda is now about 0.4 MB of text. |

---

## PART C. Duplicate material — single authoritative locations (pointers only; nothing cut)

| Topic | Appears in | **Authoritative location** | What to add where |
|---|---|---|---|
| Hand-washing technique and timing | `v03-c01` §3; `v03-c02` §2.2; this chapter's sterile technique (pass-2 P2.2) and cards | **`v03-c01-infection-hygiene.md` §3** | In pass-2 P2.2, add: "Technique and soap-and-water details: Vol 3 Ch 1 §3." |
| Bleach dilution tables | `v03-c01` §4.2; `v03-c02` §2.12; pass-3 P3.2.3 (this chapter) | **`v03-c01` §4.2** for daily-use strengths and contact times; **pass-3 P3.2.3** only for adapting to an unusual stock strength (use Card D5 below) | Add the pointer to P3.2.3 and to every card that quotes a bleach figure. |
| Pressure-steam sterilizing steps | `v03-c01` §5.2; `v03-c05` sterilising text; main §8.3; pass-2 C4; `v10-c04` §21.1 | **This chapter, main §8.3 + pass-2 C4 + Card D1 below** (most complete, includes altitude and the temperature-time rule) | `v03-c01` §5.2, `v03-c05` and `v10-c04` §21.1 should carry the pointer "full altitude table: Vol 9 Ch 4 pass-2 C4 and pass-4 D1." |
| Honey and sugar in wounds | `v03-c01` §4.4; pass-3 P3.3 | **`v03-c01` §4.4** for the quick rule; pass-3 P3.3 for the step-by-step protocol and history | Cross-point both ways. |
| Vaccine stockpiles and priority | `v03-c04` §11; main §3.5–3.6; pass-3 P3.12 | **`v03-c04` §11.3** for who gets scarce doses; **this chapter §3.6 and Card D2** for keeping stock cold | Add to §3.6: "priority order is in Vol 3 Ch 4 §11.3; do not restate it here." |
| Dose tables, allergy table | `v03-c03` §1; pass-2 P2.4 (allergy table, antibiotic timeline) | **`v03-c03` §1** for doses; pass-2 P2.4 for allergy recognition and stewardship | Already pointed; add section numbers. |
| Outbreak response | `v03-c02` §2.13; pass-2 P2.6 (vaccine/outbreak tables) | **`v03-c02` §2.13** | Pointer only. |
| Blood-group inheritance | `v08-c05`; main §7.3; pass-2 P2.12 | **`v08-c05`** for genetics; this chapter for typing practice | Pointer only. |
| Ether storage and fire rules | main §4.3; pass-2 P2.8 (safety tables); pass-3 (complications, watcher's script); `v10-c04` §21.7; Card D3 below | **Main §4.3 and pass-2 P2.8**, with `v10-c04` §21.7 as the one-page flow | Pointers both ways. |
| Boiling-point by elevation | pass-3 P3.8; `v01-c01-water.md`; `v10-c02` | Water use: **`v01-c01-water.md`**; instrument boiling: pass-3 P3.8 | Pointer only. |
| Fever care | main §7.2; pass-3 P3.8; `v03-c01` §7 | **`v03-c01` §7** for treatment; this chapter for measurement | Pointer only. |

---

## PART D. New material

### D1. CARD: Pressure sterilizing in central Alberta (print one; hang by the stove)

**What the standard says [CHECKED 2026-12-04, F1].** Wrapped instruments in a gravity-displacement (non-vacuum) steam sterilizer: **30 minutes at 121 °C**, or 15 minutes at 132 °C (not reachable with a cooker); textile packs 30 minutes at 121 °C; microbiological or other dense waste 45 minutes at 121 °C. Household-style cookers are gravity-type, so use the 30-minute rows as the **minimum** and add time for density and for altitude.

**Rule:** the load must reach **121 °C inside the pack** and hold. Pressure is only a proxy for temperature, and **ambient air pressure falls with altitude, so the same gauge reading gives cooler steam.**

| Place (approximate elevation) | Gauge to run (dial gauge, steam at 121 °C) | Fixed 15-psi weight: steam is about | Hold time with a 15-psi weight, instruments |
|---|---|---|---|
| Edmonton area (650–670 m) | about **16 psi** | about 119.9 °C | about 38 min |
| Red Deer, Stettler, Lacombe (800–900 m) | about **16.5 psi** | about 119.5 °C | about 42 min |
| Foothills, Rocky Mountain House, west of Red Deer (900–1,000 m) | about **16.5–17 psi** | about 119.3 °C | about 43–45 min |
| Calgary area (about 1,050 m) | about **17 psi** | about 119.2 °C | about 45–47 min |

*How these were made [GEN, from the pass-2 C4 table and the same rule]:* every 10 °C shortfall multiplies the needed hold time by about ten (z ≈ 10 °C, **[UNCERTAIN]**). A worked check for **Red Deer (850 m)**: ambient pressure ≈ 91 kPa; steam at 121 °C needs about 205 kPa absolute, so the gauge must read about 114 kPa ≈ **16.5 psi**. A weighted valve gives 103 kPa gauge, so about 194 kPa absolute, which is steam at about 119.5 °C, 1.5 °C short. Time factor 10^(1.5/10) ≈ 1.4, so 30 min becomes about **42 min**. ✔.

**Dense packs, wrapped bundles, liquids, dressings in tight rolls:** add **15 minutes or more** (CDC gives 45 min at 121 °C for dense microbiological waste, so 45 min is a floor at sea level; at altitude use 60). **Never** use a 10–12 psi household cooker for anything that goes into the body (Part B5); it is a boiler with a lid.

**Day-sheet (the order of work).**
1. Clean first: blood and tissue off. Open and unlock hinged tools.
2. Wrap loosely in cotton or unbleached paper; leave air space; one indicator tube or tape inside the **densest** pack.
3. 2–3 cm of water, rack above the water.
4. Heat; **vent steam for 10 minutes** with the vent open (trapped air gives low temperature).
5. Close the vent; raise to the gauge reading in the table; **start the clock only when full pressure is reached.**
6. Hold. If pressure falls below the reading, **restart the clock.**
7. Heat off. Let pressure fall by itself. **Never open until the gauge is at zero.** Crack the lid away from your face.
8. Dry the pack in a clean place; keep it wrapped; label with date, load, operator.
9. Fill in the sterilizer log (Planner D10-C).

**Winter at −30 °C (outbuilding or cabin).** (a) A cold canner needs longer to vent and pressurize; start the 10-minute vent from the first steady plume, not from the stove being lit. (b) **Never leave water in a cold cooker overnight**; ice can crack seams and block the vent. Pour out and dry. (c) Do not stand a hot canner on frozen ground, ice or a metal bench that is below freezing: thermal shock can warp it. Use a wooden board. (d) A wood-stove oven for dry heat cycles hot and cold: keep the oven thermometer **inside** and start timing when it reads at the lower figure of the pair. (e) Carry packs to the clinic inside a closed, clean metal box; frozen condensation on a pack makes it **wet**, so re-process wet packs.

**Fail-safe decisions.**
- Gauge doubtful? Compare with a second gauge or a melt-tube pair (main §8.4); assume **uncertain** and lengthen.
- Indicator did not change? Re-process; do not use.
- Pack wet, torn, dropped on the floor, or older than about a week? Re-process **[UNCERTAIN]**.

### D2. CARD: Cold chain for vaccines and drugs in Alberta (keep 2–8 °C; most of the year the danger is freezing, not heat)

**Target.** 2–8 °C for vaccines and many injectable drugs [GEN]. **Central Alberta's problem is reversed:** from about October to April a shed or outbuilding is far below 0 °C, and **aluminium-adjuvant vaccines (tetanus, diphtheria, whooping cough, hepatitis B and others) are ruined by freezing** (main §3.6, pass-3 P3.12). From June to August a cabin or shed can pass 30 °C, and a closed car or tin shed passes 40 °C.

**Where to keep it, in order of preference.**
1. A **deep cellar or well-house** with an air temperature of 2–6 °C all year; measure it for a week before storing anything.
2. An **insulated inner box** (below) kept in the coolest corner of the clinic.
3. **Never:** an outbuilding, a car, the porch, a window sill, or a spot next to a stove or an outer wall in winter.

**Dimensioned text diagram: insulated cellar box (all sizes in centimetres, [UNCERTAIN] until you have logged it)**

```
        OUTER CRATE (wood) 70 W x 70 D x 70 H
        +-------------------------------------------+
        |  INSULATION (dry straw, wool or sawdust,   |   15 cm all round
        |  packed tight; never wet; see Vol 6 Ch 3)  |   (top and bottom too)
        |     +-----------------------------+        |
        |     |  INNER BOX (wood or metal)  |        |
        |     |  30 W x 30 D x 30 H         |        |
        |     |  - vials in cloth, upright  |        |
        |     |  - thermometer 1 on shelf   |        |
        |     |  - 5 cm gap to every wall   |        |
        |     |  - water jugs OUTSIDE the   |        |
        |     |    inner box, touching the  |        |
        |     |    insulation, not the vials|        |
        |     +-----------------------------+        |
        +-------------------------------------------+
        Lid: same 15 cm of insulation, hinged, with a latch.
        Stand the crate on boards, 10 cm off the floor, away from the cellar wall.
```

**Thermal ballast (a "jug ring")** [UNCERTAIN]: place four 4-litre sealed jugs of salty water (about 3 % salt) **around** the inner box, inside the insulation layer. In a cellar that sits at 3–6 °C the jugs flatten daily swings; in an unheated room they delay freezing for days. **Do not let vials touch a jug**, and never use plain-water jugs that may freeze solid against a vial: ice crystals near the vial make the shake test fail.

**Readings.** Two thermometers: one inside the inner box at vial height, one in the room. **Twice a day at fixed times (for example 07:00 and 19:00)** and after any weather swing of more than 15 °C. Planner D10-B.

**Thresholds (write on the lid).**
- **Inside 2–8 °C:** fine. Log it.
- **Below 2 °C once:** move the box to a warmer spot; shake-test a vial against a never-frozen control (pass-3 P3.12) **before** use; mark the lot "exposed."
- **Any reading at or below 0 °C for more than an hour:** treat adjuvant vaccines as **frozen**: shake-test; if a vial settles clear with flakes within minutes, **discard** it.
- **Above 8 °C:** move to a cooler place; heat harms strength but is less likely to make the vial dangerous (main §3.6). Record the hours; live vaccines are the most fragile, so give those first or not at all [UNCERTAIN].

**Power cuts do not matter** here: nothing in this system uses power. The risk is human: a door left open, a jug that cracks, the box forgotten at −25 °C. Put one named person on the daily reading and a second person on the weekly check (Planner D10-B).

### D3. CARD: Salvaged ether — Alberta storage and fire rules (storage only; no quantities, no making)

This card adds season and place to main §4.3 and pass-2 P2.8. **Ether is not made here; only sealed, dated pharmaceutical ether from salvage is kept.** [Properties re-checked 2026-12-04: lower explosive limit about 1.9 %, upper about 36 % by volume, vapour about 2.6 times heavier than air, boiling about 35 °C; see F4.]

- **Summer (June–August):** a tin shed, loft, vehicle or south-facing outbuilding can exceed ether's **boiling point of about 35 °C**; a warm sealed bottle builds pressure and can crack or spray. **Keep ether in the coolest, shaded, ventilated place available, never above about 25 °C**, in a **small, full, dark, tightly sealed bottle**, standing in a metal tray (or a bucket of sand) so a leak is held, **10 m or more from any stove, forge, lamp, wood-fired oven or shop,** and out of any room people sleep in.
- **Winter (October–April):** cold is not a problem for the liquid (it freezes far below any Alberta temperature, about −116 °C), but a bottle brought from a −25 °C shed into a warm room **sweats and builds pressure as it warms**: let it warm slowly in an unheated porch for an hour, cap tight, and open it **only outdoors or in a draught**, never in a warm closed room [UNCERTAIN].
- **Static and sparks:** do not pour ether from one metal can to another without bonding; do not wear wool or synthetic fleece that crackles; no dragging of plastic bags across the bench; wire-wool and steel tools can spark if dropped on stone.
- **Fire plan on the wall:** sand in a metal pail, a thick wet blanket, a second person, **a clear path to a door that opens outward**, and a rule **not to throw water on an ether fire** (it floats and spreads); smother (pass-2 C10).
- **Disposal:** old, crystal-bearing or unlabelled ether is **not poured out, burned or buried by the clinic.** Mark it, wall it off at a distance (about 30 m from buildings, shaded, away from people) [UNCERTAIN], and ask the best chemist in the group (Vol 4 Ch 6, Vol 7 Ch 3). Do not open it.
- **Inventory:** log each bottle by label, volume left, date opened and date of the peroxide check (pass-2 C6) in Planner D10-A.

### D4. DIAGRAM: Clean-to-dirty instrument processing room (dimensions in metres)

For any clinic that does more than basic first aid. One-way flow prevents carrying dirt back to clean tools (pass-2 P2.1).

```
 DIRTY SIDE (door A, outside)                    CLEAN SIDE (door B, to clinic)
 +--------------------------------------------------------------------+
 |  1 RECEIVE   ->  2 WASH   ->  3 DRY + WRAP  ->  4 STERILIZE  ->  5 STORE |
 |   tray, soak     2 basins      clean table        stove +         closed |
 |   (0.5%          (cold rinse,  covered with       canner or        metal  |
 |   chlorine,      then warm     a boiled sheet     dry-heat         box,   |
 |   10 min)        soapy),       (1.2 x 0.7 m)      oven             dated  |
 |   0.8 x 0.6      brush, glove                     (0.8 x 0.8)      (0.5   |
 |                  0.6 x 0.6 each                                     x 0.4)|
 |                                                                          |
 |  Total room: about 4.0 m x 3.0 m. Window or vent for steam. Floor you    |
 |  can wash. A hand-washing station at the door between dirty and clean.   |
 |  Waste bucket with lid on the dirty side only.                           |
 +--------------------------------------------------------------------+
        Rule: nothing moves backward, from 5 to 1. Gloves change at the line.
        Stove clearance: follow Vol 6 Ch 6 and Vol 10 Ch 2 (45 cm single-wall,
        15 cm with a proper shield).
```

**Why:** instruments carried back and forth between "clean" and "dirty" carry blood onto sterile packs. A strip of tape on the floor and a bucket on each side is enough.

### D5. CARD: "Which bottle of bleach do I have?" (daily-use strengths adapted to your label)

**First read the label.** Household bleach is usually **5–6 %** sodium hypochlorite; "concentrated" or "ultra" can be 8 % or more; old bleach is **weaker** (loses strength in about 6–12 months, faster in heat and light, `v03-c01` §4.2). Pool shock is a different product (see below). **Do not mix with ammonia, vinegar or acids.**

Authoritative values for daily use are in **`v03-c01-infection-hygiene.md` §4.2** [CHECKED 2026-12-04: spills 0.5 %; surfaces 0.05 %; both match WHO, CDC and MSF; see F2]. This card only scales them.

| Use | Strength | Label 5 % | Label 6 % | Label 8 % | Label 12 % |
|---|---|---|---|---|---|
| **Blood, vomit, diarrhoea spills** (clean up first; 10+ min) | **0.5 %** | 100 mL per litre final | 83 mL | 62 mL | 42 mL |
| Sick-room surfaces, laundry soak, tools after illness (15–30 min, then rinse) | **0.1 %** | 20 mL | 17 mL | 12 mL | 8 mL |
| Routine surfaces, floors, toilets, toys, hand-and-boot dip (rinse food contact surfaces) | **0.05 %** | 10 mL | 8 mL | 6 mL | 4 mL |
| **Wound irrigation, dirty or infected wounds only** (boiled, cooled water; fresh daily; rinse out at once) | **0.025 %** | **5 mL** | 4 mL | 3 mL | 2 mL |

*(Volumes of bleach per **litre of final solution**. `v03-c01` states "per litre of water"; for 100 mL in 900 mL versus 100 mL in a litre the difference is under 10 %, which does not matter in practice. Round down only for the wound strength; round up never. **Wound irrigation is the one use where stronger is not better**: tissue is harmed at 0.1 % and above.)*

**Powder:** calcium hypochlorite (pool shock, "HTH") at about 65–70 % available chlorine: **about 7 g per litre for 0.5 %**; **0.7 g per litre for 0.05 %** — **do not use powder for wounds** unless a trained person can verify strength; pool products may contain stabilizers or additives [VERIFY label: unscented "plain" calcium hypochlorite only]. Dissolve in a little water first; plastic or glass containers, not metal.

**Worked example (Alberta village clinic).** You have a 4-litre jug of 6 % bleach, 8 months old. You need a bucket of 0.5 % solution to clean a vomit spill and another of 0.05 % for the floor. Old bleach is weaker, so **assume 5 %**: 0.5 % = 100 mL per litre; a 10-litre bucket = 1 litre of bleach; 0.05 % = 100 mL per 10-litre bucket. One 4-litre jug makes four buckets of the strong solution. Mix fresh each morning; the diluted solution is weak by the next day.

### D6. WORKED EXAMPLE: Setting up the clinic bench in the first 30 days (a group of about 100–150 people, central Alberta)

*Aim: reach the "Phase 1" capability in the chapter's phasing table (§1.2) using only salvage and what the group can make, in an order that fixes what kills fastest.* Doses and treatments are in Vol 3.

| Days | Task | Done when | Notes |
|---|---|---|---|
| 1–3 | **Hand-washing station and sick-room rule** | Soap and water at every latrine and kitchen; one room set aside | `v03-c01` §3, §9 |
| 1–3 | Count and **log every medicine, dressing and instrument** the group already has | Planner D10-A filled | Do not use a drug whose label you cannot read without a second person |
| 3–7 | **Pressure canner or cooker found; gauge tested** against a second gauge or melt tubes | Written note: "gauge reads 16.5 psi at Red Deer, matches the tube pair" | Card D1 |
| 3–7 | **Thermometers:** collect all clinical thermometers; check them in an ice-water bath and boiling water (pass-3 P3.8), tag each with its offset | Two or more tagged; one reference | Alcohol or digital types preferred; **no mercury over bare skin** (main §7.1) |
| 5–10 | **Cold chain:** measure the cellar; build the insulated box; start twice-daily log | 7 days of readings, all 2–8 °C | Card D2 |
| 5–14 | **Clean-to-dirty processing corner** laid out and used | One person per shift knows the order | Diagram D4 |
| 7–14 | **Microscope found or built**; stool, urine and blood smear practice on healthy volunteers | Two people can recognise a worm-egg drawing, a red cell and a yeast cell on a slide | Main §5, §5.5 calibration |
| 10–20 | **Record system:** bound notebooks, patient card, daily log, duplicate in a box | First 20 charts made | Main §9 |
| 14–21 | **Blood typing practice** on volunteers in calm times, with a written donor register of known groups | Register of group A/B/O/Rh by name | Main §7.3, pass-3 P3.13; **never a transfusion decision from color alone** |
| 14–21 | **Stock-keeping:** salvage trip for sealed ether, vaccines, antibiotics, glass, thermometers, microscope; with permission, with PPE | Items logged, dated and stored by Card D2/D3 | Vol 9 Ch 6 §2.3, Part 4 hazards |
| 21–30 | **Drills:** an outbreak drill, a sterilizer failure drill, and an ether-fire drill (with water-only practice, no ether) | Drill notes filed | Pass-2 training path and drills |
| 30 | **Review:** read the log, tick the QC calendar, update the planner | Next 30 days written | Planner D10-D |

### D7. TROUBLESHOOTING TABLE (this chapter's technologies, in Alberta conditions)

| Problem | Likely cause | Check | Fix | Do not |
|---|---|---|---|---|
| Canner will not reach pressure | Leaking gasket; vent not closed; stove too weak; cold air; thick wall | Soap-bubble test around the gasket; look for steam at the rim | Replace or boil-and-reseat the gasket; add insulation around the pot (not the vent); use a stronger fire | **Do not weight or block the safety valve** |
| Gauge reads 10–12 psi at full boil | Gauge error or low-pressure household cooker | Second gauge; melt tubes | Use **dry heat** for instruments; treat as a "boiler with a lid" | Do not extend time to 60 minutes and call it sterile |
| Melt tubes: sulfur melted, benzoic acid melted too | Over-temperature (≥122 °C) or tube error | Repeat with fresh tubes | Safe for sterility, but shorten heat to avoid scorching cloth | — |
| Packs wet after the cycle | Fast cooling; condensation; load too tight | Look at the paper or cloth | Dry in a warm clean place; re-wrap; re-sterilize if damp | Do not store wet |
| Thermometer disagrees with a second by more than 0.5 °C | Not calibrated; bubble in column | Ice-water (0 °C) and boiling at your altitude (about 97–98 °C at 650–1,000 m, 1 °C lower per ~300 m [GEN]) | Tag with its offset | Do not use a mercury thermometer whose column is split; retire it (main §7.1) |
| Vaccine box reads 9–12 °C in July | Cellar warm; box in sun | Move to cooler spot; add jug ring | Log hours; give first the vaccines at highest priority (Vol 3 Ch 4 §11.3) | Do not throw away a critical vaccine (tetanus) only for warmth: warmth weakens it, it rarely makes it dangerous; record the hours and use it for the highest-priority person |
| Vaccine box reads below 0 °C in January | Cellar too cold; jug touching vials | Shake test against a never-frozen vial | Discard if settled clear; fix the layout (D2 diagram) | Do not "thaw and use" frozen adjuvant vaccine without the shake test |
| Slide has no clear field | Light too bright or too dim; dirty lens; thick smear | Clean lens with soft cloth; reduce light; thin the smear | Re-do the slide | Do not point the mirror at the sun (blinds) |
| Urine test strip substitute shows odd result | Contaminated sample, soap residue, old Benedict's reagent | Test with a known positive (sugar water) and negative (boiled water) | Re-make reagent; use a fresh clean container | Do not diagnose from a single test |
| Copper sulfate drop floats in a healthy donor | Solution too concentrated, stale or too cold; too many old drops | Check SG with a hydrometer; use a fresh solution | Prepare fresh; re-test | **Do not bleed a donor on a failed test** (F3) |
| Ether bottle warm or bulging | Heat; high ambient temperature | — | Move gently to shade by an expert; no flame within 10 m; cool with a wet cloth around the bottle (not an ice-water bath that cracks glass) | Do not open, shake or heat |
| Stool slide shows nothing but you suspect worms | Wrong sample timing; low egg load | Three samples on three days; the adhesive-tape test for pinworm (main §5.6) | Treat by symptom and repeat | Do not report "negative" after one slide |

### D8. Heritage and local notes

- **Central Alberta tap-water and well-water chlorine.** If the group uses chlorine for drinking water, doses and contact times are **only** in `v01-c01-water.md`; do not reuse the surface-cleaning strengths in Card D5 for drinking water.
- **Cold-weather microscopy.** A microscope or glass lens taken from −25 °C into a warm room **fogs and may crack**; leave it in its box for an hour first. Lens cleaning cloths freeze brittle; store them inside the clinic.
- **Mosquito and tick season (May–September).** Slide-making outdoors needs a shade cloth, not a screen of smoke (smoke contaminates the slide).
- **Ether at the village scale.** The group should hold a **single locked stock** under two keys (a key-holder plus a witness, as in the library's store rule) and an up-to-date inventory.

### D9. Teaching: a one-page "what the clinic can safely promise" statement (for the community meeting, Vol 8 Ch 1)

> **We can** keep wounds clean, sterilize instruments (30 minutes at full pressure, or dry heat), keep records, keep vaccine stock cold and log it, see worm eggs and some infections under a microscope, test urine for sugar and protein, check blood groups before an emergency transfusion, and give ether to a fasting patient with two trained people, no flames and a plan.
> **We cannot** make antibiotics, make vaccines, perform complex surgery, or promise safety from a stored drug of unknown age. When we are unsure, we will say so.

---

### D10. FILLABLE PLANNERS (copy by hand; keep blanks; one page each)

**A. Salvaged medicine and supplies ledger** (re-count every 3 months; the **reserve rule**: never use the last 2 courses of any antibiotic for minor problems)

| Item (label name, strength) | Form | Quantity at count | Opened? | Expiry on label | Storage place | Peroxide / shake / appearance check (date, result) | Reserve? | Notes |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

**B. Cold-chain log** (twice a day; weekly check by a second person)

| Date | Time | Box temp (°C) | Room temp (°C) | Door/lid opened? | Jugs OK? | Shake test? | Reader | Checker (weekly) |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

Action key: **in range 2–8 °C**: nothing. **Below 2 °C or above 8 °C**: move, write the hours, shake-test, tell the clinic lead.

**C. Sterilizer log**

| Date | Load (instruments / dressings / jars) | Method (pressure / dry heat) | Gauge reading or oven temp | Time at full pressure/temp (start–end) | Indicator (tape / tube) | Result (pass / re-process) | Operator | Pack label |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |

**D. Quarterly readiness planner (March / June / September / December)**

| Item | Last done | Next due | Who | Result |
|---|---|---|---|---|
| Thermometer check (ice + boil) |  |  |  |  |
| Sterilizer gauge check against second gauge or melt tubes |  |  |  |  |
| Gasket and valve check; spare gasket in stock |  |  |  |  |
| Cold-box layout and jug check; shake test against control vial |  |  |  |  |
| Ether peroxide check (if any ether is held) and inventory |  |  |  |  |
| Microscope clean, mirror alignment, calibrated stage ruler (main §5.5) |  |  |  |  |
| Copper sulfate donor solution: fresh batch, hydrometer check, SG written |  |  |  |  |
| Blood-group donor register updated |  |  |  |  |
| Record duplicate copied to the box and the second building |  |  |  |  |
| Drill: sterilizer failure / ether fire / outbreak |  |  |  |  |
| Count of trained operators per skill (must be ≥ 2 each) |  |  |  |  |

---

## PART E. Uncertainty register (additions and changes for this pass)

| Item | Status |
|---|---|
| Women's donor cut-off 12.0 g/dL / SG 1.051 (pass-2 C5) | **Withdrawn.** Use 1.053 (12.5 g/dL) for all; optionally 1.055 for men. **[CHECKED F3]** |
| Sterilizer hold times at altitude (Card D1) | Derived from the temperature-time rule with z ≈ 10 °C **[UNCERTAIN]**; the CDC minimum is 30 min at 121 °C for wrapped instruments **[CHECKED F1]** |
| Dry-heat pairs 160 °C/2 h, 170 °C/1 h, 180 °C/30 min | Standard published combinations **[GEN]** (the CDC page checked here covers steam, not dry heat); oven accuracy is the real uncertainty |
| Wound-irrigation bleach 0.025 % | Matches a review source (0.05 %–0.025 %) **[CHECKED F2]**; keep the weakest strength |
| Bleach 0.5 % spills / 0.05 % surfaces | **[CHECKED F2]** (WHO, CDC, MSF) |
| Ether LEL/UEL 1.9–36 %, vapour density 2.6 | **[CHECKED F4]** (OSHA chemical data) |
| MUAC 11.5 cm (severe) and 11.5–12.5 cm (moderate) | **[CHECKED F5]** |
| Jug-ring and 15 cm insulation figures (Card D2) | **[UNCERTAIN]**: measure and log; adjust to your cellar |
| Ether summer ceiling of about 25 °C | **[UNCERTAIN]**; cooler is better; the point is to stay well below 35 °C |
| Peroxide discard times (6 months opened; 12 months unopened) | Laboratory rule of thumb **[UNCERTAIN]** (unchanged) |
| Czapek-Dox, citrate figures, indicator tubes, shake-test timing, pediatric ranges, Benedict's amounts | Unchanged from main §14 **[VERIFY / UNCERTAIN]** |
| Boiling point 1 °C lower per ~300 m | **[GEN]** |

**Still open after this pass.**
1. Fold addenda (C1–C16, P2, P3, this pass) into the main chapter at assembly.
2. Edit `v10-c04` §21.1 and `v10-c02` sterilizer row as in B5.
3. Illustrated plates (worm eggs, cells, bacteria shapes); not possible in plain text.
4. Real equipment tests: gauge against a second gauge; melt-tube pair; Dutch-oven hot-air pot (pass-3); insulated cold box logged for one winter.
5. Add the "frozen vaccine" photograph or hand drawing (shake test).
6. Confirm Canadian household bleach strengths on local labels when the first jug is found [VERIFY].

---

## PART F. Verification log (web access was available; 2026-12-04)

| # | Figure | What was found | Source | Effect on the chapter |
|---|---|---|---|---|
| F1 | Steam sterilizing time-temperature | CDC "Minimum cycle times for steam sterilization cycles": gravity-displacement, **wrapped instruments 30 min at 121 °C** (15 min at 132 °C); **textile packs 30 min at 121 °C**; microbiological waste requires at least **45 min at 121 °C**; drying 15–30 min | CDC, *Guideline for Disinfection and Sterilization in Healthcare Facilities (2008)*, steam-sterilization page, Table 7 (cdc.gov/infection-control) | Chapter's 30 min at 121 °C confirmed; Vol 10's "20–30 min" is the less safe figure (B5); dense packs 45 min floor |
| F2 | Bleach strengths | Household bleach 5.25–6.15 %; **1:10 to 1:100** for blood spills (CDC); **0.5 % for spills**, **0.05 %** for surfaces/laundry (WHO and MSF guidance); dilute Dakin **0.05 %–0.025 %** for wound irrigation (StatPearls review) | CDC chemical disinfectants page; WHO "How to dilute and use bleach" infographic (WPRO); MSF Medical Guidelines Appendix 15; StatPearls "Dakin Solution" (NCBI NBK507916) | Chapter and Vol 3 Ch 1 strengths confirmed; the original 0.45–0.5 % Carrel–Dakin strength stays history-only; home handouts commonly use quarter-strength 0.125 % **[UNCERTAIN: this library stays at the weaker 0.025 %]** |
| F3 | Donor hemoglobin by copper sulfate | **AABB/FDA minimum 12.5 g/dL, equal to solution SG 1.053**, no longer separated by sex; **SG 1.055** was the older male screen and is still named in a WHO blood-safety module; SG 1.053 corresponds to 125 g/L | Ricca Chemical technical note on copper sulfate; WHO "Safe Blood and Blood Products" module 3; PMC6709845, *Methods and analyzers for hemoglobin measurement* | **Pass-2 C5 women's 1.051/12.0 withdrawn** (B6) |
| F4 | Ether properties | Flash point about −45 °C; **LEL 1.9 %**, wide flammable range to about 36 %; **vapour density 2.6**; forms explosive peroxides on storage | OSHA chemical data (osha.gov/chemicaldata/437); Stanford EHS Laboratory Chemical Safety Summary: diethyl ether | Chapter's "roughly 2–36 %" and "about 2.5 times heavier" confirmed; use 1.9 and 2.6 if exact |
| F5 | MUAC | Children 6–59 months: **below 11.5 cm = severe acute malnutrition; 11.5 to below 12.5 cm = moderate** | Open-access paediatric nutrition literature (Current Research in Public Health review; PMC4574398) | Chapter's pass-2 MUAC table (red under 11.5 cm) confirmed |
| F6 | Items on the brief's verify list **not** in this chapter | Canning times at 650–1,000 m; cure ratios; magnetic declination; ice thickness; selenium and copper for Alberta forage; varroa control without miticides | — | Not applicable here; do **not** copy chapter numbers into those topics. For the pressure-canning line in this chapter, the **sterilizer table (D1) is not a food-canning table**; food canning times and gauge settings are in `v02-c03-food-preservation.md` and `v10-c02` |

*End of pass-4 addendum. No existing text was changed. No weapons, explosives or pathogen-culture material was added; ether is storage-only and the penicillin solvent step is marked history-only.*
