# A03 — Rehydration after diarrhoea and vomiting: making, dosing and judging oral rehydration solution

Status: additive development draft for Volume A03 (Medicine, healthcare and public health). Companion to original Vol 3 Ch 2 §2.13.2 and §2.13.7, which it extends with weight-based tables, a full worked method, tests and failure modes. Not a substitute for trained medical care. All procedures are source-supported public-health practice; the improvised-measure and substitution sections are unverified in field use and are marked so. Calculations: review/calc/A03_rehydration_calc.py.

## 1. Purpose
Diarrhoea and vomiting kill mainly by dehydration and salt loss. Most deaths are preventable by replacing fluid and salts by mouth. This chapter lets a household or small community (a) mix a safe rehydration drink from salt, sugar and clean water, (b) give the right amount for a person's weight, (c) recognise who is getting worse and must reach better care, and (d) keep the process safe when water, scales and measuring tools are scarce.

## 2. Principles
1. Replace what is lost: water, sodium, a little potassium and energy. Glucose (or sugar) helps the gut absorb sodium and water together; that coupling is why ORS works even during diarrhoea.
2. Small, frequent sips beat large drinks. Vomiting is not a reason to stop; pause 10 minutes, then resume slowly.
3. Keep feeding. Do not starve a sick child; continue breastfeeding.
4. Level measures matter. Too much salt is dangerous; too much sugar draws water into the gut and worsens diarrhoea.
5. Dose by weight when you can; by age bands when you cannot.
6. ORS treats dehydration; it does not cure the cause. Fix the source (water, food, sanitation) and isolate cases (Vol 3 Ch 2 §2.13.3).

## 3. Prerequisites
- Water boiled at a rolling boil for at least 1 minute (cool covered), or water known safe (Vol 1 Ch 1).
- A clean container of known volume (marked in §5.2).
- Clean spoons, cup, hands washed with soap (Vol 3 Ch 1 §3).
- Someone able to watch the patient continuously for 4 hours (Plan B) and to record.

## 4. Materials and standards
| Item | Standard | Resource-constrained | Emergency / last resort |
|---|---|---|---|
| Premixed ORS packet (WHO low-osmolarity) | Dissolve one packet in the exact litre stated on the packet | Use packets first for infants and the severely ill | Never stretch a packet into more water than printed |
| Salt | Plain table salt, level measure | Any clean edible salt, weighed or measured (§5.3) | Coarse salt: dissolve, weigh by taste test only as a stop-gap (§5.4) |
| Sugar | White sugar (sucrose) | Brown sugar, honey is a poorer last resort (infants under 1 year must not have honey) | Cooked cereal water (§7) |
| Water | Boiled and cooled | Filtered then boiled | Cleanest available, chemically treated per Vol 1 Ch 1 |
| Container | 1 L marked bottle or jug | Any vessel calibrated with a marked 1 L measure | Count cups of a known size |

## 5. Tools and how to make them
### 5.1 Level teaspoon and the 1 L marker
Take a clean dry straight-sided teaspoon. Fill and scrape level with a straight knife blade. The kitchen teaspoon is nominally 5 mL, but real spoons vary; weigh or calibrate when possible (below).
### 5.2 Making a 1 L marked bottle (no manufactured gauge)
1. Take a clean cup or jug whose volume you know (a purchased 250 mL measure, or a bottle printed with its volume).
2. Fill it with water, pour into your unmarked vessel, repeat to total 1 L (e.g. 4 × 250 mL).
3. Mark the water line with a scratch or a tied string. Re-check once; repeat error should be under 5% (±50 mL).
4. Tie a card inside the cap label: "1 L ORS: 6 sugar, ½ salt, level".
### 5.3 Calibrating the salt and sugar spoon without a scale
Spoons differ, so treat the masses below as approximate. a level teaspoon of table salt is about 5–6 g; of white sugar about 4–5 g (see calc script; unverified for your spoon). A salt-spoon error of ±1 g per teaspoon changes sodium by about ±9 mmol/L at half a teaspoon (±0.5 g ≈ 8.6 mmol), which stays within the safe range; the main risk is heaping the spoon.
### 5.4 Taste test (a check, not a measure)
A correct mix tastes less salty than tears and slightly sweet. If you can clearly taste salt like seawater, discard it and remake.

## 6. Substitutions and tool-making paths
- **No sugar:** use cooked cereal-based ORS (§7). Honey only for children over 12 months; use roughly the same sweetness, never heaping.
- **No measuring spoon:** mark a spoon from a stick: press a stick into the bowl of a spoon filled level with salt, mark the depth with a nick; this repeats a volume only for that spoon. A bottle cap is also unreliable; calibrate against water (a standard teaspoon holds about 5 mL, so a cap holds a known number of teaspoons of water; count and record).
- **No 1 L vessel:** four 250 mL cups of a known size, or a printed-volume bottle.
- **No clean water at all:** the drink is harmful if the water is contaminated; prefer boiled water or water treated per Vol 1 Ch 1 before giving any ORS to an infant.

## 7. Cereal-based ORS (resource-constrained alternative)
Widely recommended in WHO/UNICEF literature as an acceptable home fluid when packets are unavailable; evidence for the exact salt level in home preparation is lower than for the packet. Cook 50 g of rice (about 1/4 cup raw, a measured scoop) with 1 L of water until very soft; mash; add ½ level teaspoon salt per litre; cool and strain. Use fresh within 12 hours, because starch drinks spoil quickly. [Unverified: exact weights; this quantity is a proposed practical formulation, not a verified formulation.]

## 8. Steps (standard conditions)
### 8.1 Mixing 1 litre of home ORS
1. Wash hands 20 seconds with soap. Clean the container with boiled water.
2. Pour 1 L of boiled, cooled water into the marked bottle.
3. Add 6 level teaspoons sugar and ½ level teaspoon salt.
4. Cap and shake until fully dissolved.
5. Taste: less salty than tears.
6. Label with date and time. Cover. Use within 24 hours; discard after (Vol 3 Ch 2 §2.13.2 says make fresh daily).

### 8.2 Classify the patient (print-friendly card)
| Sign | No dehydration | Some dehydration (Plan B) | Severe (Plan C) |
|---|---|---|---|
| Condition | Well, alert | Restless or irritable | Lethargic, floppy, unconscious |
| Eyes | Normal | Sunken | Very sunken |
| Thirst | Drinks normally | Drinks eagerly, thirsty | Cannot drink or drinks poorly |
| Skin pinch (goes back) | Immediately | Slowly (under 2 s) | Very slowly (over 2 s) |
Two or more signs in a column set the plan. Source: WHO integrated-care dehydration assessment (verify against the current WHO text before final print: unverified in this run).

### 8.3 Plan A: prevent dehydration (no signs)
After each loose stool give ORS or clean fluid: under 2 years 50–100 mL; 2–10 years 100–200 mL; older children and adults as much as they want. Continue food. Recheck in 24 hours. Matches Vol 3 Ch 2 §2.13.2.

### 8.4 Plan B: some dehydration
Give 75 mL of ORS per kg of body weight over 4 hours.
Formula: total (mL) = 75 × weight (kg). Per hour = total ÷ 4.
Worked example: child 8 kg → 75 × 8 = 600 mL; 600 ÷ 4 = 150 mL per hour; 150 ÷ 4 = about 38 mL every 15 minutes, or about 2.5 teaspoons every 5 minutes.
Estimate weight if not weighed: children 1–10 years: 2 × (age in years + 4) kg (a standard rule of thumb; not measured, unverified for malnourished children: use the lower number).
Reassess every hour for 4 hours using §8.2. If improving, move to Plan A; if worse, treat as Plan C.

Table 1: Plan B quantity by weight (computed by script)
| Weight kg | Total mL in 4 h | mL per hour | mL per 15 min |
|---|---|---|---|
| 4 | 300 | 75 | 19 |
| 6 | 450 | 112 | 28 |
| 8 | 600 | 150 | 38 |
| 10 | 750 | 188 | 47 |
| 12 | 900 | 225 | 56 |
| 15 | 1125 | 281 | 70 |
| 20 | 1500 | 375 | 94 |
| 30 | 2250 | 562 | 141 |
| 40 | 3000 | 750 | 188 |
| 50 | 3750 | 938 | 234 |
| 60 | 4500 | 1125 | 281 |
| 70 | 5250 | 1312 | 328 |
(Large adult totals follow the formula; the person will not manage them if vomiting; give what is tolerated and keep going. Never force.)

### 8.5 Plan C: severe dehydration
This is an emergency that needs intravenous fluids and skilled care. Move the patient toward the best available care at once. While waiting or travelling: if the patient can swallow, give ORS by spoon or sip, 20–30 mL every few minutes; keep warm; do not give anything by mouth if unconscious or unable to swallow. Do not delay transport to prepare ORS. Intravenous or nasogastric fluid giving at home is not covered here and needs specialist training (not validated).

## 9. Feeding, zinc and breastfeeding
Continue breastfeeding; offer small frequent meals of soft, familiar foods (rice, potato, porridge, banana) as soon as the child will take them. Zinc 20 mg a day for 10–14 days (10 mg under 6 months) shortens illness in children if available; WHO guidance (stated in Vol 3 Ch 2 as 10–20 mg; align to final source review).

## 10. Drawings
Figure A03-1 (development/illustrations/A03/A03-fig1-ors-mixing-card.svg): numbered mixing card: bottle, 1 L mark, 6 sugar spoons, ½ salt spoon. Drawn in monochrome, not to scale; dimensions are labels, not manufacturing tolerances.

## 11. Measurements and formulas
| Quantity | Formula | Worked example |
|---|---|---|
| Plan B total | 75 mL × kg | 75 × 12 = 900 mL |
| Plan B hourly | total ÷ 4 | 900 ÷ 4 = 225 mL/h |
| Batch scale-up | spoons × litres | 10 L → 60 sugar tsp, 5 salt tsp |
| Weight estimate (age 1–10) | 2 × (age + 4) | age 5 → 18 kg |
| Daily maintenance (Holliday-Segar), mL/day | 100/kg first 10 kg; +50/kg next 10 kg; +20/kg thereafter | 15 kg → 1000 + 250 = 1250 |
Table 2: Batch quantities
| Litres | Level tsp sugar | Level tsp salt |
|---|---|---|
| 1 | 6 | ½ |
| 5 | 30 | 2½ |
| 10 | 60 | 5 |
| 20 | 120 | 10 |

### Composition check (computed)
WHO low-osmolarity ORS per litre: sodium chloride 2.6 g, potassium chloride 1.5 g, trisodium citrate dihydrate 2.9 g, anhydrous glucose 13.5 g. Computed: Na 74 mmol/L, Cl 65, K 20, citrate 10, glucose 75, osmolarity about 244 mOsm/L, matching published 245. The home recipe (½ tsp salt + 6 tsp sugar) calculates to about 156–190 mOsm/L and 43–51 mmol/L sodium depending on spoon size, lower in sodium than packet ORS. It is hypo-osmolar and acceptable as an interim measure; packets are preferred, especially for infants and cholera-like profuse watery diarrhoea.

## 12. Inspection and tests
- Volume check of marked bottle: pour 1 L from a known measure; within 50 mL.
- Spoon check: weigh level spoons if a scale exists; otherwise cross-check against the taste test.
- Patient check each hour: alertness, urine passed, thirst, skin pinch, eyes, vomit count.
- Pass criterion: urine passed within 6 hours and improved signs; fail: any sign moving toward Plan C.

## 13. Failure modes
| Failure | Cause | Effect | Prevention |
|---|---|---|---|
| Mix too salty | Heaped spoon | Salt overload, vomiting | Level measure, taste test |
| Mix too sweet | Extra sugar, juice | Worsens diarrhoea | Level measure; no sodas or undiluted juice |
| Contaminated water | Not boiled | New infection | Boil ≥1 minute |
| Old solution | Over 24 h | Bacterial growth | Label time, discard |
| Giving too fast | Large gulps | Vomiting | Spoon feed |
| Cereal drink spoiled | Warm storage | Infection | Use within 12 h |

## 14. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Vomits every dose | Too fast or large | Rest 10 min, 1 teaspoon every 1–2 min |
| Refuses drink | Too salty or too sweet | Discard and remake with level measures |
| Swollen eyelids | Too much fluid or kidney issue | Stop ORS, give plain water and breastmilk, seek care |
| No urine at 6–8 h | Dehydrated | Continue Plan B; escalate |
| Diarrhoea continues over 7 days (or 2 days infant) | Persistent infection | Escalate (Vol 3 Ch 2 §2.13.2) |

## 15. Maintenance
Wash bottle and spoons after each batch with boiled water; replace cracked containers; rotate packets (check printed expiry); keep a dry stock of at least 20 packets per 10 persons (proposed stock level, unverified).

## 16. Resource use
Per litre: 6 tsp sugar (about 25–30 g), ½ tsp salt (about 2.5–3 g), 1 L boiled water (fuel: Vol 1 Ch 1). A Plan B episode for an 8 kg child uses 0.6 L (about 15 g sugar).

## 17. Environmental limits
Heat speeds spoilage: in hot weather discard after 12 hours. Freezing is not a spoilage risk but a frozen bottle splits; keep a thawed supply indoors. In cold climates warm the drink to body temperature for better acceptance.

## 18. Risks and limits of this chapter
- Infants under 6 months, malnourished children, pregnant women, the elderly, and anyone with heart or kidney disease need earlier professional help.
- Cholera-like diarrhoea can need over 1 L per hour; packets and care are essential.
- No IV fluids, antibiotic prescription or zinc dosing beyond published guidance is given here.
- Specialist review required: clinician review of all dose bands and classification.

## 19. Cross-references
Vol 3 Ch 1 §3 hand-washing; Vol 3 Ch 1 §4.2 bleach; Vol 3 Ch 2 §2.13.1–2.13.8 outbreak, doses, line list; Vol 1 Ch 1 water treatment; A01 household sanitation continuity (development/core/A01-stage01-20261202T233221Z-sanitation-continuity.md); Vol 3 Ch 6 carer strain. All resolve to existing originals/development files.

## 20. Sources and verification status
- WHO/UNICEF reduced-osmolarity ORS adopted 2003; Na 75, glucose 75, osmolarity 245 mOsm/L (WHO publication WHO/FCH/CAH/06.1 page and MSD Manual, accessed 2026-12-03). Gram composition per litre is from my knowledge of the WHO monograph and is cross-checked by calculation (244 mOsm/L) but the monograph text itself was not fetched this run: partially verified.
- Plan A/B doses and 75 mL/kg over 4 h: match the existing manuscript's "standard WHO guidance" label; not re-fetched this run: partially verified. Classification table 8.2: unverified against the current text.
- Weight estimate rule, cereal ORS formulation, stock level, spoon masses: unverified or proposed.
- Print test, paper walkthrough, and clinician review: not done.
