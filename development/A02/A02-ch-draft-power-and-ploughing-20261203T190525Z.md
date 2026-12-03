# A02 — Draft Power and Ploughing: Matching a Team to a Plough
Volume A02 (Agriculture, livestock and food production). Draft chapter, run 2026-12-03 (UTC 19:05).
Status: DRAFT. Source-supported and calculation-checked (not specialist-reviewed, not field-tested). See section 20.
Extends, and does not replace: Vol02 Ch2 §4.2 (breaking new ground, Method C), Ch5 §5.8 (horses and oxen) and §5.18 (training draft animals). Closes the gap named in development/AGRICULTURAL-TOOLS-001.md ("plough geometry, draft animal welfare and harnessing").
All numbers in sections 8–9 were produced by review/calc/a02_draft_power_checks.py (run it with `python3 -I`; every assertion passes).

---

## 1. Purpose
To let a teamster decide, before ploughing a field, three things: (a) how hard a given plough pulls in a given soil, (b) how hard a given team can pull all day without harm, and (c) how many hectares that pairing will finish in a day. It also gives the geometry of the hitch (evener and line of draft), a way to measure draft on the farm with a home-made scale, and rules for reducing the load when the team cannot manage it.

## 2. Principles
1. **Draft is a force, not power.** Draft is the tension in the chain, measured in newtons (N) or kilogram-force (kgf; 1 kgf = 9.81 N). A team that strains at a load that does not move delivers no power but is still overloaded. Judge the team by draft, the field by area per day.
2. **Sustained draft limit.** Well-conditioned oxen can work all day at a draft equal to 10–12 % of their body weight, and more for short periods (Tillers International TechGuide 2G-210). Planning figure used here: 10 % for a team that is not yet fit, 12 % for a well-conditioned team. Do not plan above 12 %.
3. **Plough draft is roughly proportional to the cut area** (width × depth). The ASAE figures for 6 in and 8 in depth confirm it: draft rose 31–34 % for a 33 % deeper cut (script T2). So halving depth roughly halves draft; this is the main way to bring a plough within a team's limit.
4. **Soil sets the constant.** Coarse (sandy) soil about 3.1 N/cm², medium about 4.7 N/cm², fine (silt and clay) about 7.1 N/cm² of cut area, each ±40 %. Sod, dry and hard soil are at the high end (qualitative statement in the source; no factor given).
5. **Draft rises with speed**, about 10 % from 3.2 to 4.8 km/h (2 to 3 mph). Do not hurry a team to finish sooner; it increases draft and fatigue.
6. **Welfare and output are the same thing.** An overloaded or sore animal slows, refuses and is lost. The animal is the limiting resource of the whole system and cannot be replaced from a store.

## 3. Prerequisites
- A working team (horses, mules or oxen) trained to the level of Vol02 Ch5 §5.18, with harness or yoke that fits (§5.8.2: flat hand fits between collar and neck).
- A plough in sound condition, or the means to make or repair one (Vol04 hand tools and blacksmithing).
- Field boundaries and areas measured (A04 chapters: field measurement tools, volume/area measures, layout gauges in development/core/).
- A person experienced with draft animals. This chapter does not replace learning from one.

## 4. Materials, tools and how to make them
**4.1 Distance course.** 30 m of cord with two stakes (a 30.5 m course equals the 100 ft used in the source). Make it with the cord and measures in A04.

**4.2 Stopwatch substitute: the seconds pendulum.** A weight on a thread swings with period T = 2π√(L/g). For T = 2.00 s (one full back-and-forth), L = 0.994 m. A 1.000 m thread (centre of weight to pivot) gives T = 2.006 s, 0.30 % slow. Count 30 full cycles = about 60 s. Keep the swing under about 10° each side. Table (script T5):

| Length L (m) | 0.25 | 0.50 | 0.75 | 1.00 |
|---|---|---|---|---|
| Period T (s) | 1.003 | 1.419 | 1.737 | 2.006 |

**4.3 Draft meter (steelyard, "Roman balance").** A straight, sound hardwood beam with a pivot (fulcrum) pin near one end, a hook for the load at distance a on the short side and a sliding weight M on the long side at distance x. Balance with no load first and mark the beam position as zero. Then T = M·g·x / a (neglecting beam weight, which is why zeroing matters). With M = 5 kg and a = 0.05 m (script T10):

| Slide position x (m) | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 |
|---|---|---|---|---|---|
| Tension T (N) | 196 | 392 | 589 | 785 | 981 |
| Tension (kgf) | 20 | 40 | 60 | 80 | 100 |

Calibrate by hanging known masses (water in a bucket weighed against a known mass) and mark the beam in kgf. **The beam, pin and hook strength are not rated by this chapter.** Prove it with a static hanging mass of about 1.25 × the highest intended reading before first field use, with people clear of the line below the load.

**4.4 Evener (whippletree).** A rigid hardwood bar with a central link to the plough chain and a hook at each end for each animal's trace. For unequal animals the pivot moves toward the stronger one; see §8.5 and Plate A02-P01.

**4.5 Tape for width and depth**: a straight stick marked in cm (A04).

## 5. Substitutions and alternatives
- No draft meter: use the percentage rule on the animals and measure area per hour instead. Take a field-measured quantity (hectares per day) and compare with §9; large shortfall means too much draft or tired animals.
- No stopwatch and no pendulum: use a steady count ("one-thousand-one…") at about one count per second, practised against the pendulum; accuracy unverified, ±10 % is plausible but untested.
- No evener: single animal, or a pair side by side only if they are of equal size and pull equally; check for sores on the weaker animal's shoulder.
- No steel plough: a wooden plough with replaceable iron or hardwood share. Hardwood share wear is fast; this chapter gives no wear rates (unverified, requires trial).

## 6. Four operating conditions
| Condition | What it means here | Approach |
|---|---|---|
| Standard | Fit team, serviceable plough, moist friable soil, daylight, rest breaks | Use §8–9 as written; plough no deeper than the team can pull at 12 % of body weight |
| Resource-constrained | Light or partly trained team, worn plough, hard dry soil | Use 10 %; cut depth and width first; shorten the day; add a third animal if an evener allows |
| Emergency | Team smaller than needed, seed-time deadline | Plough only the area that can be seeded and tended; accept shallower work; see §14 for animal-loss risk. Do not push past the signs in §12 |
| Last resort | No draft animals | Hand-dig beds (Vol02 Ch2 §4.2 Method A and Ch1 gardening). Human draft capacity has no verified figure here, so no pulled-plough plan is offered |

## 7. Step-by-step: matching and field trial
1. **Weigh or estimate the animals.** If no scale, use a girth tape or heart-girth formula from Vol02 Ch5 (unverified accuracy). Sum the team's body mass, m (kg).
2. **Sustainable draft** F_s = k·m·g with k = 0.10 to 0.12 (§8.1).
3. **Classify the soil** as coarse, medium or fine (§2 principle 4). Note if it is sod or dry.
4. **Choose plough width w (cm) and depth d (cm).** Start shallow (10 cm).
5. **Estimate draft** F = k_s·w·d (§8.2), ×1.10 if the team walks near 4.8 km/h.
6. **Compare** F with F_s. If F is more than F_s, lower depth or width (§8.3) or add animals.
7. **Trial row.** Hitch, plough one 30 m course with the draft meter in series, record mean reading and the highest reading; time the course with the pendulum (§4.2).
8. **Check the animals** after 20–30 minutes (§12) and at each stop: shoulder heat, breathing, sweat.
9. **Compute area per day** (§8.4) and adjust the plan.
10. **Log** results on the record sheet in §13.

## 8. Measurements and formulas, each with a worked example
Units: m (kg), g = 9.81 m/s², N, kgf, cm, m, km/h, ha.

### 8.1 Sustainable draft
Formula: **F_s = k · m · g**, k = 0.10–0.12.
Worked example (source example converted to metric): a team totalling 1,633 kg (3,600 lb) at k = 0.10: 0.10 × 1,633 × 9.81 = 1,602 N; at k = 0.12: 1,922 N.
Table (script T1):

| Team mass (kg) | F_s at 10 % (N) | F_s at 12 % (N) | kgf at 10–12 % |
|---|---|---|---|
| 400 | 392 | 471 | 40–48 |
| 500 | 490 | 589 | 50–60 |
| 600 | 589 | 706 | 60–72 |
| 700 | 687 | 824 | 70–84 |
| 800 | 785 | 942 | 80–96 |
| 1,000 | 981 | 1,177 | 100–120 |
| 1,500 | 1,472 | 1,766 | 150–180 |
| 1,633 | 1,602 | 1,922 | 163–196 |

Cross-check against Vol02 Ch5 §5.18.3 ("about 10–15 % of body weight for long periods"): the 10–12 % figure is supported for oxen by the source above; for horses it is also consistent with the Japanese pony endurance test, where a mean draft of 20 kg on 190 kg ponies (10.5 %) was held for 24 km/day over a working day of about 7 h including 2 h rest, three days running (Ishizaki 1949 as summarised in PMC5383625; the same ponies ploughed a paddy field with a mean 42–45 kg draft, 22–24 % of body weight, but for 3.5 h only in wet paddy). The upper end of 15 % in the original text is therefore not supported for a full day; see correction proposal C-A02-1.

### 8.2 Plough draft
Formula: **F = k_s · w · d** (N; w, d in cm; k_s in N/cm²), or take the table value per cm of width.
Data: ASAE D497.1 as printed in Tillers TechGuide 2G-210, converted (1 lbf = 4.448 N; 1 ft = 0.3048 m). Valid at about 3.2 km/h; ±40 % (script T2):

| Depth | Soil | Source lbf/ft | N per cm width | k_s (N/cm²) |
|---|---|---|---|---|
| 15.2 cm (6 in) | coarse | 320 | 46.7 | 3.06 |
| 15.2 cm | medium | 490 | 71.5 | 4.69 |
| 15.2 cm | fine | 740 | 108.0 | 7.09 |
| 20.3 cm (8 in) | coarse | 420 | 61.3 | 3.02 |
| 20.3 cm | medium | 650 | 94.9 | 4.67 |
| 20.3 cm | fine | 990 | 144.5 | 7.11 |

Worked example: a 30.5 cm (12 in) bottom at 15.2 cm in medium soil: 71.5 × 30.5 = 2,180 N (222 kgf) — matches the source's 490 lbf. Against the 1,633 kg team above (1,602–1,922 N sustainable), 2,180 N is 13 % over the 12 % limit. The source calls this "near the normal working range"; this chapter treats it as slightly over. Reduce depth to 12.7 cm (5 in): 2,180 × 12.7/15.2 = 1,821 N, inside the range (first-order scaling, §8.3).

### 8.3 Reducing draft
Draft scales roughly with cut area, so to hit a target F_target: **d_new = d_old × F_target / F_old**. Table of relative draft at constant width (script T11):

| Depth | 15 cm | 12 cm | 10 cm | 8 cm |
|---|---|---|---|---|
| Draft (% of 15 cm) | 100 | 80 | 67 | 53 |

Caution: very shallow ploughing leaves sod unburied and weeds growing; budget a second pass or harrow work (A02 tools: harrow, development/AGRICULTURAL-TOOLS-001.md).

### 8.4 Field capacity
Imperial source formula: acres/h = S(mph) × W(ft) × FE / 8.25. Metric form: **ha/h = S(km/h) × W(m) × FE / 10**. The script confirms the two agree to 4 decimals (T3) and reproduces both worked examples in the source: an 8 ft harrow at 3.1 mph and FE 1.0 gives 3.0 ac/h, and two 12-in bottoms at 3 mph and FE 0.60 give 0.44 ac/h, 2.6 ac per 6 h, 3.8 days for 10 ac.
FE (field efficiency) for animal-drawn mouldboard plough 0.50–0.75 (the source's own estimate for well-conditioned teams, not a field measurement). Low FE in heat, unfit animals, small or awkward fields.
Worked example: one 30.5 cm bottom, 3.2 km/h, FE 0.60: 3.2 × 0.305 × 0.60 / 10 = 0.0586 ha/h; 6 h/day gives 0.35 ha (script T3). Table, ha per 6 h working day:

| Speed (km/h) | FE 0.50 | FE 0.60 | FE 0.75 |
|---|---|---|---|
| 2.4 | 0.22 | 0.26 | 0.33 |
| 3.2 | 0.29 | 0.35 | 0.44 |
| 4.0 | 0.37 | 0.44 | 0.55 |

**Check on the original manuscript:** Vol02 Ch2 §4.2 says a team can break about 0.25–0.5 ha/day. For one 30.5 cm bottom, 3.2–4.0 km/h, FE 0.50–0.75, 6 h, the calculation gives 0.29–0.55 ha: consistent. The figure holds only if the team can pull the draft in §8.2; on sod in fine soil it may not.

### 8.5 Evener geometry
Moment balance about the pivot: **F_A · a = F_B · b**, with a + b = L. So **a = L · F_B / (F_A + F_B)**, where a is the pivot distance from animal A's hook. Total draft D = F_A + F_B. The animal that is to take more pull gets the shorter arm.
Worked example: A is 1.5 times as strong as B, L = 1.20 m: a = 1.20 × 1/(1.5 + 1) = 0.48 m, b = 0.72 m. Check: 1.5 × 0.48 = 0.72 = 1.0 × 0.72. Table (script T6):

| F_A : F_B | 1.00 | 1.25 | 1.50 | 2.00 |
|---|---|---|---|---|
| a (m), L = 1.2 | 0.600 | 0.533 | 0.480 | 0.400 |
| b (m) | 0.600 | 0.667 | 0.720 | 0.800 |

Share by capacity, i.e. by body mass (k·m·g), not by eye. See Plate A02-P01. Strength of the bar and pin is not rated.

### 8.6 Line of draft
The pull from the animal's hook to the plough's hitch runs at angle θ above the ground: **sin θ = (h_A − h_P) / L_l**. Vertical component on the plough: F·sin θ; horizontal: F·cos θ.
Worked example with ASSUMED, not sourced, dimensions: h_A = 0.90 m, h_P = 0.25 m, L_l = 4.0 m, F = 600 N: θ = 9.35°, vertical = 98 N upward on the plough hitch, horizontal 592 N (script T7). This lifting tendency is why plough hitch height is adjustable; set it by trial until the plough holds the chosen depth without constant hand pressure. Real hook heights depend on the animal and harness and must be measured on your own team. See Plate A02-P02.

### 8.7 Soil mass moved (sanity check)
At 15.2 cm depth one acre is 616.7 m³ of soil. The source states "more than two million pounds" per acre; this holds only if bulk density is at least 1.47 t/m³ (at 1.3 t/m³ the figure is 1.77 million lb). Fine as an order of magnitude; do not use it as a calculation input (script T8).

### 8.8 Time over a 30 m course
Time to walk 30 m: **t = 30 / (v/3.6)** s (script T4):

| Speed (km/h) | 2.0 | 2.4 | 2.8 | 3.2 | 3.6 | 4.0 | 4.5 |
|---|---|---|---|---|---|---|---|
| Time (s) | 54.0 | 45.0 | 38.6 | 33.8 | 30.0 | 27.0 | 24.0 |

The source's experience: mature oxen settle at 3.2–4.0 km/h (2–2.5 mph) for ploughing; horses and mules near 4.8 km/h (3 mph).

## 9. Resource use
Feed, from the original draft (Vol02 Ch5 §5.8.2: hay about 10 kg/day and 0.5–1 kg oats per hard-working 500 kg horse; **these feed figures are not independently verified here**): per animal per ploughed hectare, hay about 20–40 kg and oats 1–4 kg at 0.25–0.5 ha/day (script T12). A pair doubles this. Labour: one teamster plus one helper recommended for the first season. Work to be done in the short Alberta spring window competes with seeding and with hay supply (Vol02 Ch2 calendar).

## 10. Environmental limits
- Do not plough saturated soil: ruts and compaction (general agronomic principle, no number given). Test: a handful that squeezes into a smooth ribbon and drips is too wet; wait.
- Frozen or crusted soil: not ploughable; wait.
- Heat: draft animals tolerate less; the source notes horses and mules fare better than oxen in hot weather. Work early and rest more.
- Bare prairie soil blows in dry wind (Vol02 Ch2 §4.2 warning); leave grass strips and do not plough in dry wind.
- First-year sod: wireworm risk to potatoes; seed cereals or peas first (Vol02 Ch2 §4.2).

## 11. Inspection and tests
Before each season and each day:
- **Plough**: share edge, landside, mouldboard surface, bolts, handles, beam free of cracks; hitch clevis holes not oval.
- **Evener, chain, hooks**: no cracks, no worn links; proof-test per §4.3.
- **Harness**: collar sound, no hard spots, stitching and rivets sound; fit per Vol02 Ch5 §5.8.2.
- **Test of the pairing**: one 30 m trial course (§7 step 7). Pass if the mean draft is at or under F_s and the animals finish without distress signs (§12).

## 12. Welfare signs and stop conditions
Stop and rest, then reduce load, if any of: the animal slows persistently or tries to stop; breathes hard long after halting; heat, swelling or hair loss at shoulder or neck; trembling; sweating heavily in cold; refusal to step into the collar. Resume only after the animal is cool, dry and breathing normally, at a lighter load. Water before and after; feed per Vol02 Ch5 §5.18.5. Specific rest intervals and heart-rate limits are not given here (no verified source; field experience required).
**Veterinary specialist review required** for the welfare thresholds before publication.

## 13. Record sheet (paper)
Date | field | soil class | plough width cm | depth cm | speed (30 m time s) | draft meter mean / peak (kgf) | animals | weather | hours worked | area done (ha) | shoulder check | notes.

## 14. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Plough rides out of the ground | Hitch too low / line of draft pulling up, share dull | Lower hitch point per §8.6 trial; sharpen share |
| Plough dives too deep | Hitch too high | Raise hitch point; reduce depth by lever or wheel if fitted |
| Team stalls repeatedly | F over F_s | Reduce depth/width; check soil is not too wet; check for a stone or root |
| One animal sweats more | Uneven draft share | Move the evener pivot toward the stronger animal (§8.5) |
| Collar or yoke sores | Poor fit, sweat dirt, overwork | Stop; fix fit; rest; clean (Vol02 Ch5 §5.8.4) |
| Furrow wanders | Inexperienced teamster, uneven draft | Use a marker stake line; sort out evener; slow down |
| Share edge worn, not cutting | Normal wear | Sharpen or replace (Vol04) |
| Beam or handle cracks | Overload, hidden defect | Do not use; replace |
Team loss risk: the loss of a working animal, especially one of a pair, can end the season's tillage. Keep feed and veterinary reserve first.

## 15. Maintenance
After each day: clean soil from the plough, oil or grease bare iron lightly (animal fat), store under cover, hang harness dry, wipe collar. Each season: check bolts, redress the share, inspect wooden parts, re-calibrate the draft meter (§4.3), re-measure the team's mass.

## 16. Risks and hazards
- **Animals**: kicking, bolting, crushing. Never wrap a line or rope around a hand or body part. Keep children and dogs away (Vol02 Ch5 §5.18.5).
- **Plough**: the handles can strike the operator if the share hits a stone; the share and coulter edges cut. Wear boots; keep other people out of the swing area.
- **Overturning or entanglement** in chains and lines when a team bolts: unhitching drill known before the first day.
- **Draft meter and evener failure**: a snapping beam or chain whips. Keep people clear of the line, proof-test (§4.3).
- Injury treatment: Vol03 first-aid chapters.

## 17. Cross-references
- Vol02 Ch2 §4.2, §4.3, §5, §8 (land preparation, rotation, labour).
- Vol02 Ch5 §5.8, §5.18 (horses, oxen, training), §5.12 (winter feed planning).
- Vol02 Ch6 (soil, green manure).
- development/core A04-stage05 chapters (field measurement tools, volume measures, layout gauges).
- development/AGRICULTURAL-TOOLS-001.md (hoe, harrow, seed dispenser).
- Vol04 hand tools and blacksmithing (shares, chains, hooks); Vol09 mechanised farming (v09-c05).
- Not yet written, planned for A02: crop-specific seed rates; sowing by broadcast and drill calibration; threshing; draft for sleds, wagons and mowers (Tillers TechGuides 2G-211 to 2G-215 listed as further reading in the source; not read here).

## 18. Sources, with access dates (all accessed 2026-12-03)
1. Harrigan, T. and Roosenberg, R. *Estimating Tillage Draft*, TechGuide 2G-210, Tillers International (Michigan State University). https://tillersinternational.org/wp-content/uploads/2025/01/EstimatingTillageDraftTechGuide.pdf — source of the 10–12 % rule, Tables 2 and 4, the acres-per-hour formula and the two worked examples. It cites ASAE Standards 2000, D497.1, *Agricultural machinery management data*, and Harrigan and Rotz 1995, *Draft Relationships for Tillage and Seeding Equipment*, Applied Engineering in Agriculture 11(6):773–783; **those two were not read directly in this run**.
2. Ishizaki et al. 1949 (Nasu Branch, Zootechnical Experiment Station), as summarised in "Studies on the exercise physiology of draft horses performed in Japan during the 1950s and 1960s", PMC5383625. https://pmc.ncbi.nlm.nih.gov/articles/PMC5383625/ — pony endurance and ploughing figures (secondary summary; original not read).
3. Vol02 original manuscript (starter archive): Ch2 §4.2, Ch5 §5.8, §5.18.
4. Physics used: pendulum period formula and lever (moment) balance; g = 9.81 m/s².

## 19. Verification status (levels follow PROJECT-MANDATE)
| Item | Level | Basis | Still needed |
|---|---|---|---|
| 10–12 % sustained draft | Source-supported | Source 1; consistent with 10.5 % in source 2 | Veterinary/animal-science review; test with local teams |
| Plough draft table and k_s | Source-supported; calculation-checked | Source 1 (secondary reprint of ASAE D497.1), conversions rerun in code | Read ASAE D497 directly; local soil trial; sod factor not available |
| Field capacity formula and FE | Source-supported; calculation-checked | Source 1; both source examples reproduced | FE is the source's own estimate, not measurement |
| Vol02 0.25–0.5 ha/day | Calculation-consistent (0.29–0.55 ha) | Script T3 | Field trial |
| Evener geometry, line of draft | Calculation-verified (physics) | Script T6, T7 | Strength and dimensions of real hitches untested; T7 dimensions are assumed |
| Pendulum timing | Calculation-verified | Script T5 | Physical test of the 1 m thread |
| Steelyard draft meter | Draft, not rated | Script T10 | Static proof test, calibration against known masses |
| Welfare thresholds (§12) | Unverified, qualitative | None | Specialist review |
| Feed per hectare (§9) | Unverified | Rests on Vol02 feed figures | Check against feed standards |
Illustrations A02-P01 and P02: draft, rendered and viewed; dimensions illustrative; no rights issue (original drawings); not print-proofed.

## 20. What this run did not do
No field test, no specialist review, no direct reading of ASAE D497. Crop-specific seed rates, harness-fit geometry tables (collar sizing), ard (scratch plough) geometry and human-powered tillage were not attempted because no source was verified this run. Standards are not met for those and they remain open items in registers/VOLUME-PROGRESS.md.
