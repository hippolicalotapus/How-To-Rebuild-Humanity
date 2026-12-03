# C01 Ch1 — Fallout: how fast it fades, how much shelter is enough, and when to come out

Additive draft, UTC 2026-12-04. Volume C01 (Nuclear catastrophe and radioactive contamination). Status: DRAFT, calculation-checked by script only (review/calc/C01_fallout_calc.py, output in C01_fallout_calc.out.txt). Sources were read as web pages on 2026-12-04 (listed in section 20); none is a primary report, and the two shielding sources DISAGREE (section 9.4). No instrument test, no health-physics or medical review, no print proof. Scope is protection, detection, planning and recovery only. Nothing here describes how any weapon works or is made.
Cross-references: A01 shelter, water, sanitation and cold-refuge chapters (development/core/A01-*, development/A01/); A03 Ch1 rehydration and A03 wound care (not yet developed); A06 Ch1 beam sizing (development/A06/) for any roof that carries earth; A07 Ch1A time and measurement (clock keeping for the t-clock); A05 not needed. Proposed later C01 chapters are listed in section 19.

## 1. Purpose
After a nuclear detonation far enough away to be survived, the hazard that kills the most people who survive the first minutes is **fallout**: dust and particles that settle from the sky and give off penetrating gamma radiation. Its strength falls quickly with time. This chapter lets a reader with a clock, paper, a pencil and, if available, a radiation meter: (a) predict how the outdoor dose rate will fall; (b) judge how thick a shield of earth, concrete, brick, water or wood is needed; (c) estimate the dose received inside a shelter for a chosen stay; (d) choose a time to leave, or to make short trips; and (e) keep a log. The chapter assumes the reader already knows a burst has happened and fallout is expected or arriving; warning and first-hour actions are in section 10.

## 2. Principles
1. **Time, distance, shielding.** Dose is dose rate × time. Short stays, more mass between you and the dust, and distance from the dust all lower it.
2. **Fallout loses strength fast.** A common rule (Way–Wigner decay, used in civil-defence planning) is R(t) = R1 × t^-1.2, with t in hours after the burst and R1 the extrapolated dose rate at one hour. Because 7^1.2 = 10.33, **each sevenfold increase in time cuts the rate to about one tenth** (the "7:10 rule"): at 7 h about 10%, at 49 h (about 2 days) about 1%, at 343 h (about 2 weeks) about 0.1%.
3. **The rule is an approximation.** It assumes one burst whose time is known and little fallout from other bursts (a source states this limit plainly, section 20 [S1]). It does not tell you where fallout fell or how heavily. It is not valid in the first minutes, and local weather, rain-out and soil movement change real values. A meter reading beats the rule.
4. **Shielding multiplies, it does not subtract.** Each "half-value layer" (HVL) of material halves the gamma dose rate. Protection factor PF = outside dose ÷ inside dose = 2^(thickness ÷ HVL). Ten HVLs give PF about 1000.
5. **Thick, dense, closed, and the roof matters.** Fallout lies on the roof and ground, so a shelter's weak points are the roof, openings and low walls near the ground, and a belowground position is best.
6. **Stay in for the first one to two days if at all possible.** That is the period when the rate is highest (Table 2).
7. Radiation is not visible, audible or felt at relevant levels. Judge by time and instruments, not by sensation.

## 3. Prerequisites
A01 shelter, water and sanitation chapters; basic arithmetic including powers; the ability to keep a clock or day count (A07 Ch1A). Logarithms are used only in the hand method with a lookup table (Table 1), so the reader needs no calculator.

## 4. Materials and inputs
Worked-example inputs (ASSUMED unless a source is named):
| Quantity | Value | Basis |
|---|---|---|
| Decay exponent | 1.2 | Way–Wigner planning exponent [S2]; real range varies |
| HVL steel, concrete, earth, water, wood | 1.8, 5.6, 8.4, 12.2, 22.4 cm | FM 8-10-7 Table B-1 [S3]; HPS gives brick 5, concrete 5.6, dirt 8.4, wood 22.4 cm [S4] |
| Alternative thickness for factor of 10 | steel 3.7, concrete 12, earth 18, water 26, wood 50 in | OTA [S5]; see section 9.4 conflict |
| Earth density | 1602 kg/m³ (100 lb/ft³) | OTA [S5] |
| Bag fill volume | 0.015 m³ | ASSUMED |
| Unit conversion | 1 roentgen is roughly 0.01 gray (Gy) of absorbed dose for gamma; use dose-rate meters' own units; treat as approximate | general convention, not verified here |

Materials for a shelter: earth, sand, gravel, bricks, concrete blocks, filled bags or boxes, water drums, books, firewood (low value), timber and boards for roof support, plastic sheet. Instrument (optional): a radiation survey meter reading dose rate; section 8 covers what to do without one. Clock or tally sticks for hours.

## 5. Condition tiers
- **Standard**: you have warning of hours or days, a basement or similar, tools and several people. Strengthen the shelter to PF 100 to 1000, stock water and sanitation for two weeks, keep a meter and log, follow the exit plan (section 12).
- **Resource-constrained**: no meter, limited tools. Choose the lowest, most central room or a basement corner; pile earth, water drums or heavy items on the roof side and against exposed walls; plan by the time rule alone, with generous margin (section 11).
- **Emergency**: fallout is arriving or has arrived and you are outdoors or in a poor building. Get inside the nearest solid building, go to its lowest or central point, away from the roof, and stay there; move later only if needed (section 10).
- **Last resort**: no building at all. A trench or ditch with a roof of boards or doors and as much earth as it will bear gives the largest improvement per effort; follow structural cautions in section 17. Where earth cannot be loaded safely onto a roof, shield with distance and the open-trench value only and accept higher dose.
Residual risk in all tiers: dose from fallout particles already on skin, clothing or in the shelter; food, water and sanitation limits; collapse of an earth-loaded roof; heat and carbon dioxide in a sealed space.

## 6. Tools
Spade, bucket, wheelbarrow or sled, sacks, cord, tape or ruler, clock, pencil and paper log (Table 6). To make a rule: a straight stick cut to 8.4 cm marks, or any known length; to mark bag counts, a tally sheet. No machinery is needed. If a meter is not available, no home-made substitute is described here; an improvised detector is proposed for a later C01 chapter and is not proposed as proven.

## 7. Substitutions
Earth ↔ concrete ↔ brick ↔ water ↔ wood: use section 9 and combine HVLs (Table 3). Bags may be sacks, boxes, drawers, buckets or boxes of stones. Water in drums gives 12.2 cm per HVL but needs about 1.5 times earth's thickness and is useful only where it can be contained. Books and stored goods count as dense materials but their HVL is unmeasured here; treat them as wood (22.4 cm), the conservative assumption.

## 8. Measuring and what to do without a meter
With a meter: take a reading in an exposed place outside (or on a defined spot), record the time since the burst, and extrapolate R1 = R(t_m) × t_m^1.2. Check with a second reading hours later: R should fall by the factor in Table 1. If it falls much more slowly, fresh fallout may still be arriving or other bursts occurred; stay sheltered.
Without a meter: you cannot know the local R1. Plan on time alone: remain sheltered for at least about 48 hours (1% of the first-hour rate) and preferably 7 to 14 days unless you have reliable local information; section 11 shows the cost of leaving early in terms of fraction of the first-hour rate, not in absolute dose.

## 9. Method: from decay to dose and shield thickness
### 9.1 Dose rate and cumulative dose (formulas)
Dose rate at time t: R(t) = R1 · t^-1.2.
Dose received outside from t1 to t2: D = 5 · R1 · (t1^-0.2 − t2^-0.2) (the integral of R1·t^-1.2). Dose inside: D_in = D ÷ PF.
Time for the outside rate to fall to a chosen limit R_lim: t = (R1 ÷ R_lim)^(1/1.2).
### 9.2 Tables
Table 1. Relative dose rate R(t)/R1 (hours after burst; script output):
| t (h) | 1 | 2 | 4 | 7 | 12 | 24 | 48 | 72 | 168 (7 d) | 336 (14 d) | 720 (30 d) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R/R1 | 1 | 0.435 | 0.189 | 0.0968 | 0.0507 | 0.0221 | 0.00961 | 0.00590 | 0.00214 | 0.00093 | 0.00037 |
Table 2. Outside dose per unit R1 (multiply by R1 in gray per hour to get gray; entry time to leave time, in hours after burst):
| Interval | 1–48 | 1–168 | 6–48 | 12–48 | 24–48 | 24–168 | 48–168 | 48–336 | 168–336 | 168–720 |
|---|---|---|---|---|---|---|---|---|---|---|
| R1-hours | 2.695 | 3.206 | 1.189 | 0.737 | 0.343 | 0.854 | 0.511 | 0.743 | 0.232 | 0.453 |
Reading: of the dose someone outdoors from hour 1 to hour 336 would take (3.44), 78% falls in the first 48 hours (2.695 ÷ 3.438).
### 9.3 Shield thickness for a chosen PF (HVL set from FM 8-10-7, slab model)
Thickness x = HVL × log2(PF). Table 3 (cm; script output):
| PF | HVLs | steel | concrete | earth | water | wood |
|---|---|---|---|---|---|---|
| 2 | 1.00 | 1.8 | 5.6 | 8.4 | 12.2 | 22.4 |
| 10 | 3.32 | 6.0 | 18.6 | 27.9 | 40.5 | 74.4 |
| 100 | 6.64 | 12.0 | 37.2 | 55.8 | 81.1 | 148.8 |
| 1000 | 9.97 | 17.9 | 55.8 | 83.7 | 121.6 | 223.2 |
Mixed layers: add HVL counts. Example: 28 cm concrete + 42 cm earth = 5.0 + 5.0 = 10 HVLs, PF 1024.
Table 4. The same factor-of-10 and PF thicknesses using the OTA values (cm; 1 in = 2.54 cm; PF 10 / 100 / 1000): steel 9.4 / 18.8 / 28.2; concrete 30.5 / 61.0 / 91.4; earth 45.7 / 91.4 / 137.2; water 66 / 132 / 198; wood 127 / 254 / 381.
### 9.4 Conflict between sources (unresolved)
OTA's thicknesses imply HVLs 1.6 times larger than FM 8-10-7 (earth 13.8 cm vs 8.4; concrete 9.2 vs 5.6). Both may be correct for different gamma energies, geometries or definitions (this reader has not seen the underlying derivations). For planning, use Table 4 (the larger) unless a specialist resolves it. FM 8-10-7 itself lists a closed shelter with 91 cm of earth cover at a residual transmission of 0.005 (PF about 200), whereas the slab formula gives PF 1825 (91 ÷ 8.4 = 10.8 HVL). The ideal slab formula is therefore an upper bound on protection: scatter around the shelter, openings, roof and ground geometry reduce it. **Never design to the exact slab number; keep one PF step of margin.** This conflict is logged as C-C01-1.
### 9.5 Worked example
A meter reads 0.5 Gy/h outdoors at t = 6 h. R1 = 0.5 × 6^1.2 = 4.29 Gy/h. Predicted outside rates: 0.0947 Gy/h at 24 h, 0.0412 at 48 h, 0.00917 at 168 h.
Outside dose entering at 6 h and staying to 48 h: 4.29 × 1.189 = 5.10 Gy; to 336 h: 4.29 × 1.933 = 8.29 Gy (script: 8.294).
Inside dose to 48 h: PF 10 → 0.51 Gy; PF 100 → 0.051 Gy; PF 1000 → 0.0051 Gy. Inside dose to 336 h: 0.83, 0.083, 0.0083 Gy.
Exit time to let the outside rate fall to 0.01 Gy/h: t = (4.29 ÷ 0.01)^(1/1.2) = 156 h, 6.5 days; to 0.1 Gy/h: 22.9 h; to 0.001 Gy/h: 1065 h, 44 days.
A 20-minute outdoor task (1/3 h) costs 0.0137 Gy at 48 h and 0.0031 Gy at 168 h for this R1.
Hand check of the 7:10 rule with R1 = 1000: 96.8 at 7 h, 9.4 at 49 h, 0.91 at 343 h.
Cross-check with OTA's example [S5]: a PF-10 basement, 4000 R outside in 7 days, gives 400 R inside (4000 ÷ 10); 18 in of earth on walls and windows was stated to bring it to 40 R.
### 9.6 Dose limits
**This chapter does not give verified dose-effect thresholds.** The CDC public fact sheet [S6] describes acute radiation syndrome in words only: it occurs when the dose is high, penetrating, to most of the body, and received in a short time; early symptoms are nausea, vomiting, headache and diarrhoea; a quiet period follows and then a serious illness; children and pregnant people need specialist advice. Numbers for planning dose budgets (gray levels for illness, for survival, for lifetime cancer risk) must come from a clinician or health-physics source and are marked OPEN in the verification register. Until then, the principle is to make inside dose as low as can be done with the materials and time available.

## 10. Procedure: first hours
Emergency: on warning or on seeing a burst, do not look at the flash; take shelter before the shock wave and fallout arrive. (Blast and thermal effects are outside this chapter.)
1. Write the burst time on paper and start the t-clock. If it is not known, use the time of the flash or the first clear signal; state the estimate in the log.
2. Go indoors. Choose a basement, or the centre of a ground floor away from outside walls and the roof; in a multistorey building choose a middle floor away from the roof and exterior walls.
3. Close windows, doors and vents; turn off ventilation intakes when dust is visibly arriving. Take the stay to be at least 24 hours; the first 12 hours have the highest rate (Table 1).
4. Fallout usually arrives from minutes to hours after a burst depending on distance and wind; the clock still starts at the burst, not at arrival.
5. If you were outdoors when fallout fell: before going in, brush off or remove outer clothing and leave it near the entrance; shower or wash exposed skin and hair with water if available; do not scrub skin raw. Contamination on skin and clothing gives dose and can be eaten or inhaled. (Decontamination detail is for a later chapter.)
6. Store water in closed containers before the stay if time allows; plan latrine buckets inside the shelter (A01).
7. Improve the shelter in the order roof side, windows and walls above ground, entrances (see 14).

## 11. Planning the stay: chosen shelter, chosen PF
For each shelter, work out PF (Table 3 and 4 with margin), the expected inside dose per R1, then the exit time. If R1 is unknown, express results as inside dose per R1-hour (Table 2 ÷ PF) so that when a meter reading arrives you can finish the sum in one multiplication. Example: PF 100, 6–48 h outside is 1.189 R1-hours, inside 0.0119 R1-hours.

## 12. Exit plan and short trips
Standard: leave when a meter shows the outdoor rate under a limit set by the group with advice; or, with R1 known, when t = (R1 ÷ R_lim)^(1/1.2). Make necessary trips (water, sanitation, rescue, fuel) short and at the latest times that survival allows; use Table 2 to cost them. Resource-constrained, no meter: the cost of an early trip is the fraction of R1, e.g. at 48 h the rate is 0.96% of the first-hour rate; unknown R1 means unknown absolute dose, so keep trips short (minutes), send the fewest people, rotate to share dose, and return to the shelter immediately. Emergency: leave early only for a compelling reason (fire, structural collapse, no water, medical need); weigh the consequence of staying against the dose from leaving, and record the decision. Last resort: the stop condition is that continued staying is more dangerous than going (no water, collapse, heat).

## 13. Inspection and tests
Walk the shelter before the event. Check that earth or bags are continuous around the shielded area with no gaps at joins or corners; that the entrance has a baffle (a turn or an offset wall) so that radiation does not stream in from the door; that no thin spot (a window, a vent, a pipe) leaves a direct line from the outside ground to the people inside; that the roof carries its load (section 17). With a meter, compare readings inside at the centre and just inside the weakest wall; the ratio against outdoors is the real PF of the room and replaces the formula. This test has not been run for this chapter.

## 14. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Reading outside falls slower than Table 1 | Fresh fallout still arriving; more than one burst; rain washing fallout into new places | Keep sheltering; re-estimate R1 on a later reading |
| Reading inside higher than expected | Roof or opening weak; fallout inside the shelter on shoes, clothing, surfaces | Move to the best-shielded spot; remove outer clothing; wipe or wash |
| Roof sagging | Earth load exceeds beam strength | Reduce load, add props; section 17 |
| Heat or stale air | Sealed shelter, many people | Open a controlled vent on the side away from heavy fallout; A01 ventilation |
| No meter | Not available | Plan by time only; section 8 |
| Group disputes about leaving early | Unknown dose, high cost of staying | Use the tabled cost per hour; record decision and who goes |

## 15. Maintenance
Re-check shelter materials seasonally; replace perished sacks; keep the log current; keep clock and tally sticks safe; rotate stored water; practise the t-clock and a Table 1 lookup annually.

## 16. Resource use and environment
Earth 0.3 m deep over a roof weighs 481 kg/m² (4.7 kN/m²); 0.91 m is 1458 kg/m² (14.3 kN/m²); 1.2 m is 1922 kg/m² (18.9 kN/m²) (script). A wall 1 m long × 1 m high × 0.4 m thick of bags is about 27 bags (at ASSUMED 0.015 m³ per bag) and about 640 kg of earth. Wet or frozen earth does not change the HVL much in these sources but changes weight and dig effort; frozen ground cannot be dug by hand quickly, so stockpile loose earth before winter if the region freezes (Alberta in particular). Do not dig where groundwater can flood a trench.

## 17. Risks and cautions
- **Structural collapse** is the shelter's greatest self-inflicted hazard: 0.9 m of earth is 14 kN/m², far more than ordinary floors and roofs carry. Do not load an ordinary roof or floor with earth without an engineer's check or the A06 beam method; use props under mid-spans; prefer shielding at the ground rather than overhead where the structure is weak.
- Heat, humidity and carbon dioxide in a sealed room (A01 ventilation).
- Contamination: do not eat, drink or cook with exposed food or water; keep food covered; wash before eating; inhaling dust is a hazard, so use cloth over nose and mouth when moving through dust.
- People with injuries, children, pregnant people and the elderly need special advice from a clinician; this chapter does not give it.
- Do not treat a Table value as a guarantee. The slab model overstates protection (9.4).

## 18. Cross-references
A01 shelter and ventilation; A01 water and sanitation; A03 Ch1 rehydration; A06 Ch1 beam sizing for roofs; A07 Ch1A time; C03/C13 compound events for combined hazards (not yet drafted).

## 19. Proposed later C01 chapters (not approved)
Ch2 detection and dose measurement (instrument types, calibration, any improvised detector marked unproven); Ch3 contamination: decontamination of people, clothing, water, food, buildings, soil; Ch4 shelter construction detail (trench, earth-covered, basement upgrade) with structure; Ch5 water and food safety after fallout; Ch6 medical care for radiation injury (specialist-reviewed text only); Ch7 reactor accidents and isotopes (iodine, caesium, strontium, long-term land use); Ch8 recovery: agriculture on contaminated land, return criteria, waste handling; Ch9 community organisation and dose allocation; Ch10 psychology and long-term follow-up.

## 20. Sources and verification status
Verification level: DRAFT; arithmetic CALCULATION-CHECKED by script only; sources SECONDARY, web pages read on 2026-12-04.
- [S1] DHS Center for Domestic Preparedness course page, "Limitations of 7:10 Rule of Thumb": states answers are approximations, assumes known detonation time and a single burst's fallout, and that a direct instrument reading cannot be replaced. https://cdp.dhs.gov/shared/se/courses/default/AWR-923-W%2005122021%201.2-20210512144644/groups/395.html
- [S2] Exponent 1.2 and "7 to the 1.2 is about 10": taken from web guide excerpts only (search snippets of phaenyx.com and nuclearready.com), not from a primary source. The primary (Way and Wigner, 1948; Glasstone and Dolan, The Effects of Nuclear Weapons) was NOT opened. UNVERIFIED at primary level.
- [S3] NATO Manual FM 8-10-7, Appendix B, Tables B-1 and B-2 (HVLs; transmission factors; dozer trench 20 to 30% of open-field dose). Read in full 2026-12-04. http://www3.med.unipmn.it/did/will/MCR/appendb.htm
- [S4] Health Physics Society "Ask the Experts" Q14423, answer posted 8 March 2022 by A. R. Davila: HVLs brick 5, concrete 5.6, dirt 8.4, wood 22.4 cm, citing US Army FM 3-05.70; 10 HVLs for PF 1000; Cs-137 662 keV becomes the main gamma source as short-lived isotopes decay. https://hps.org/publicinformation/ate/q14423/
- [S5] US Congress Office of Technology Assessment, The Effects of Nuclear War, Ch. III "Fallout Shelters" (factor-of-10 thicknesses; earth 100 lb/ft³; basement PF 10 example). https://www.atomicarchive.com/resources/documents/effects/ota/chapter-3-2-2.html
- [S6] CDC, Acute Radiation Syndrome fact sheet for the public (page last updated 2014; a mirror copy was read). http://medbox.iiab.me/modules/en-cdc/emergency.cdc.gov/radiation/ars.asp
Not checked: Way–Wigner exponent at primary level; relation of the HVL to specific gamma energies; actual roof and trench PF values; ARS dose thresholds; whether the FM and OTA HVL difference is definitional; effect of rain, terrain and wind on deposition; any field test; any print proof.

## 21. Illustration
C01-F01 (development/illustrations/C01/C01-F01-fallout-decay-curve.svg): log-log fall-off with marked points. Labels, fixed axes and units are present; a grayscale print check and a paper walkthrough have not been done.

## 22. Log form (paper, Table 6)
Columns: date | clock time | hours after burst | reading (units) | location | R1 estimate = reading × t^1.2 | PF of room (inside ÷ outside) | who went out, minutes, why | notes.
