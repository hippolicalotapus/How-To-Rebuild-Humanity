# A03 — Disinfectant arithmetic: chlorine bleach, hypochlorite powder and hand-rub alcohol, mixed correctly from whatever stock you have

Status: additive development draft for Volume A03 (Medicine, healthcare and public health). Extends original Vol 3 Ch 1 §4.2 (master bleach table), §4.3 (field hand-rub) and Checklist E. Not a substitute for trained medical or infection-control advice. Calculations: review/calc/A03_disinfectant_calc.py (output saved beside it). Verification: formula and one worked example confirmed against the CDC page cited in §19; WHO hand-rub figures confirmed against the WHO Guidelines page cited in §19; everything marked [UNVERIFIED] is not confirmed. No field test was done.

## 1. Purpose
The original chapter gives a table of bleach mixes that is correct only for 5% bleach. Real stock varies from 3.5% to 12%, ages, or may be powder. This chapter gives one rule that works for any stock, ready-reckoned tables, a correction to one table entry, a way to mix without spoons, a stock budget, and the same rule for hand-rub alcohol. It covers mixing and measuring only. Clean-first rules, contact times and which strength for which job stay with Vol 3 Ch 1 §4.

## 2. Principles
1. **Concentration, not volume, is what matters.** Every recipe is a target percentage D made from a stock of percentage S.
2. **One formula:** parts of water per 1 part of stock = S ÷ D − 1. Example: 5% bleach to 0.1%: 5 ÷ 0.1 − 1 = 49 parts water. "Parts" can be any container: cups, ladles, buckets.
3. **Dirt consumes chlorine.** Blood, pus, soil and organic matter react with it. Clean with soap and water first (Vol 3 Ch 1 §4) or the stated strength is not delivered.
4. **Mix fresh.** Dilute chlorine loses strength within a day or two (original §4.2). Make only what you will use that day.
5. **Weaker is not safer if it is too weak.** An under-strength mix gives false confidence. Over-strength harms skin, metal, cloth and lungs.
6. **Never mix bleach with ammonia, urine, acids, vinegar or toilet-bowl cleaners** (toxic gas). Never mix chlorine with alcohol hand-rub.

## 3. Prerequisites
- Know the stock strength: read the label (§5). If you cannot, use the unknown-stock rule in §9.3.
- A way to measure volume (marked bottle; §5.2 of the A03 rehydration chapter shows how to make a 1 L marker) or a count of identical cups.
- Gloves or at least a plastic bag over the hand, eye protection when pouring concentrate, ventilation, dark closed containers, labels.

## 4. Materials and standards
| Item | Standard | Resource-constrained | Emergency / last resort |
|---|---|---|---|
| Stock chlorine | Unscented household bleach, label shows % sodium hypochlorite or "available chlorine" | Pool liquid chlorine (usually 10–12%; use §6 table); unscented only | Calcium hypochlorite powder, unstabilised, by weight (§7) |
| Water | Clean tap or boiled and cooled water (needed for wounds) | Any clear water for surfaces, laundry | Turbid water: let settle, pour off; uses more chlorine than needed [UNVERIFIED: no figure given] |
| Measure | Marked jug or graduated cup | Count of identical cups or ladles ("parts") | Tablespoon set; see §8.3 for accuracy |
| Container | Clean plastic, not metal; dark if storing even a day | Plastic bucket with level mark scratched inside | Glass jar with level mark; no metal |
| Alcohol | Ethanol 96% or isopropyl 99.8% for formulating; 70% isopropyl or 60–80% ethanol ready to use | 95% ethanol | Do not use vodka or spirits below 60%: they cannot be made strong enough (§10) |

## 5. Reading the label and units
- **Percent hypochlorite (w/v)** = grams per 100 mL. Household bleach is typically 5–6% in Canada and the USA; "ultra" or "concentrated" products are 8% or more (original §4.2, correction pass 4); pool liquid "chlorine" is 10–12% [UNVERIFIED local labels; read yours].
- **ppm (mg/L) = % × 10,000.** 0.05% = 500 ppm; 0.1% = 1,000 ppm; 0.5% = 5,000 ppm.
- **Degrees chlorum** (French labels): 1 degree = 0.3% active chlorine (CDC page, §19).
- If a bottle gives only "sodium hypochlorite 5.25%", use 5.25. If it states nothing, use §9.3.

## 6. The master formula and tables
**Formula (CDC Appendix E, Example 3):** parts of water to add to 1 part stock = S ÷ D − 1.
Worked example 1: 6% stock, D = 0.5%: 6 ÷ 0.5 − 1 = 11 parts water per 1 part bleach (1:11, total 12 parts).
Worked example 2: 3.5% stock, D = 0.5%: 3.5 ÷ 0.5 − 1 = 6 parts water per 1 part bleach. This is the CDC example.
Worked example 3: 12% pool liquid, D = 0.05%: 12 ÷ 0.05 − 1 = 239 parts water. For a 10 L bucket, 10,000 ÷ 240 = 41.7 mL pool liquid.

**Table 1. Parts water per 1 part bleach (computed; script):**
| Target D | S = 3.5% | 5% | 5.25% | 6% | 8% | 10% | 12% |
|---|---|---|---|---|---|---|---|
| 0.025% (wound irrigation, original §4.2) | 139 | 199 | 209 | 239 | 319 | 399 | 479 |
| 0.05% (surfaces, boot dip) | 69 | 99 | 104 | 119 | 159 | 199 | 239 |
| 0.1% (laundry, sick-room) | 34 | 49 | 51.5 | 59 | 79 | 99 | 119 |
| 0.5% (body-fluid spills, commodes) | 6 | 9 | 9.5 | 11 | 15 | 19 | 23 |

**Table 2. mL of stock per 1,000 mL FINAL mix (computed = 1000 × D ÷ S):**
| Target D | 3.5% | 5% | 5.25% | 6% | 8% | 10% | 12% |
|---|---|---|---|---|---|---|---|
| 0.025% | 7.1 | 5.0 | 4.8 | 4.2 | 3.1 | 2.5 | 2.1 |
| 0.05% | 14.3 | 10.0 | 9.5 | 8.3 | 6.2 | 5.0 | 4.2 |
| 0.1% | 28.6 | 20.0 | 19.0 | 16.7 | 12.5 | 10.0 | 8.3 |
| 0.5% | 142.9 | 100.0 | 95.2 | 83.3 | 62.5 | 50.0 | 41.7 |

Rule for "mL to add": put the stock in first, then add water up to the final line. Do not pour stock onto a full container.

## 7. Calcium hypochlorite powder (only where bleach liquid is unavailable)
Formula (CDC Appendix E, Example 2): grams per litre of water = D ÷ S × 1,000, where S is the % available chlorine of the powder (read the label; 35%, 65–70% are common).
Worked example (from the CDC page): 0.5% from 35% powder: 0.5 ÷ 35 × 1,000 = 14.3 g per litre.
Computed: 65% powder gives 0.38 g (0.025%), 0.77 g (0.05%), 1.54 g (0.1%), 7.69 g (0.5%) per litre.
Cautions: powder gives a cloudy mix (CDC footnote); use unstabilised calcium hypochlorite only (pool trichlor or dichlor "stabilised" tablets differ; their available-chlorine and additives are not covered here [UNVERIFIED]); weigh with a calibrated scale; no spoon-volume conversion for powder is given because bulk density was not verified. Dust and concentrate are corrosive and oxidising: keep powder away from fuels, oils, ammonia and acids and from direct contact.

## 8. Tools and how to make them
### 8.1 The "cups" method (no spoons, no scale)
Take any cup, ladle or jar as one "part". For 5% bleach and 0.5%: 1 part bleach + 9 parts water. For 0.1%: 1 + 49. For 0.05%: 1 + 99. For 0.025%: 1 + 199. For 0.05% and 0.025% a small bleach part is needed; use a measured teaspoon or a marked syringe/bottle (§8.3) and a bucket. Repeated errors do not accumulate because the parts are the same cup.
### 8.2 Level mark in a bucket
Pour in 10 L (a measured bucket of known volume). Scratch a line at the level. A 10 L bucket with 5% bleach needs 1,000 mL (0.5%), 200 mL (0.1%), 100 mL (0.05%), 50 mL (0.025%).
### 8.3 Spoon accuracy
US teaspoon 4.93 mL, metric 5 mL; US tablespoon 14.79 mL, metric 15, Australian 20 mL. The error is about 1–2%, small beside bleach strength uncertainty, but never heap. Check: 10 mL = 2.03 US tsp = 0.68 US tbsp; 20 mL = 4.06 tsp; 100 mL = 6.76 US tbsp. The original table says "100 mL (about 7 tbsp)": agreed for US.
### 8.4 Marked syringe or bottle
A clean needleless syringe (5 or 10 mL) or a bottle with scratched marks calibrated against water measures small volumes better than spoons. Do not reuse a syringe that held anything other than bleach.

## 9. Steps (standard conditions)
1. Wear gloves and eye protection; open a window.
2. Read the label percent S. Pick the target D for the job (Vol 3 Ch 1 §4.2).
3. Look up parts in Table 1 or volume in Table 2, or compute S ÷ D − 1.
4. Put the stock in the container, add water to the final mark, stir with a plastic or wooden stick.
5. Label: strength, date, time, "BLEACH, DO NOT DRINK". Use within 24 hours.
6. Clean surfaces first; apply; respect the contact time of the original table; rinse food-contact surfaces and anything touching skin.
### 9.1 Resource-constrained conditions
No marked container: use the cups method. No label: §9.3.
### 9.2 Emergency conditions
Many patients, little bleach: prioritise 0.5% for spills and commodes, 0.1% for sick-room touch points. Do not stretch bleach by using weaker mixes on blood or faeces; instead reduce the number of surfaces treated and use soap, heat (boiling cloth) and sunlight.
### 9.3 Unknown or aged stock [UNVERIFIED rule of thumb]
No label: treat the stock as if weak. If the bottle is over a year old, the original chapter's rule is to use double. This rule is a practical safety factor not tied to a measured decay figure. If the stock fraction f of its label strength were known, multiply the bleach volume by 1 ÷ f (f = 0.8 → ×1.25; 0.67 → ×1.49; 0.5 → ×2; 0.33 → ×3). Because f is unknown in the field, use ×2 and accept up to 2× over-strength, which is acceptable for surfaces but should not be applied to wound irrigation: use fresh unopened stock or boiled-water saline instead (§11).
### 9.4 Last-resort conditions
No chlorine at all: boil cloth 10 minutes, scrub with soap, dry in sun, use alcohol on intact skin only (§10). Do not substitute vinegar, peroxide or kerosene (Vol 3 Ch 1 §11.3).

## 10. Hand-rub alcohol from stock
**General formula:** mL stock per 1,000 mL final = 1,000 × Ct ÷ Cs. Put stock in the flask, then top up with boiled cooled water to the final mark (so contraction is automatic).
**WHO formulation check (WHO Guidelines on Hand Hygiene, NBK144054):** Formulation I (ethanol 80% v/v, glycerol 1.45%, H2O2 0.125%): ethanol 96% 833.3 mL, H2O2 3% 41.7 mL, glycerol 98% 14.5 mL, top to 1,000 mL. Formulation II (isopropyl 75%): isopropanol 99.8% 751.5 mL plus the same peroxide and glycerol. WHO recommends lots of at most 50 L. My recompute reproduces 833.3, 751.5 and 41.7 exactly. Glycerol 98% to 1.45% computes to 14.8 mL; WHO prints 14.5 mL, giving 1.42%, a rounding the WHO table does not explain (logged, not changed).
**Table 3. mL stock per 1,000 mL final (computed):**
| Stock | 60% | 70% | 75% | 80% |
|---|---|---|---|---|
| 99.8% isopropyl | 601 | 701 | 751.5 | 802 |
| 96% ethanol | 625 | 729 | 781 | 833.3 |
| 95% ethanol | 632 | 737 | 790 | 842 |
| 70% stock | 857 (to 60%) | already 70 | cannot | cannot |
Vodka at 40% cannot reach 60% (it only dilutes). The original "2 parts alcohol : 1 part water" gives 63.3% (95% ethanol) or 66.0% (99% IPA) by nominal volume; true strength is slightly different because ethanol and water mix to less than the sum of volumes (volume contraction) [UNVERIFIED size]. The 60% minimum in the original is a floor; prefer Table 3 values of 70–80%.
Safety: alcohol is flammable (vapour burns invisibly), and home-distilled ethanol may contain methanol: skin only, label clearly, never drink, no open flames in the mixing room, mix in small lots, store capped and cool. Rub-in volume and time (WHO commonly states 3 mL for 20–30 s) [UNVERIFIED this run].

## 11. Substitutions and tool-making paths
- **No bleach:** boil, soap, sun, alcohol (§9.4). Make hypochlorite by electrolysing brine only under specialist guidance; strength unverifiable without test strips, so not offered as a procedure here.
- **No scale or spoons:** cups method (§8.1).
- **No test strips:** accept that stock strength is uncertain; treat bleach as 5% if the label says so and bottle is less than 6 months old and kept cool and dark; otherwise double (§9.3) [UNVERIFIED].
- **Wound irrigation:** Plain clean or boiled-cooled water or salt water (Vol 3 Ch 1 §6.2) is the default. The 0.025% solution is a last resort and requires fresh stock.

## 12. Measurements and inspection
- Record stock %, date opened, storage place on a card taped to the bottle.
- Check each batch: smell (should smell of bleach, but not choke), colour (pale), clarity; label time. These are not tests of strength [UNVERIFIED as a field check].
- Test strips for free chlorine (if available) cost little; use them to confirm 0.05% mixes.

## 13. Failure modes and troubleshooting
| Symptom | Cause | Action |
|---|---|---|
| Surfaces stay slimy or smell after "disinfecting" | Dirt not removed; mix too old or too weak | Wash first, remake fresh, check stock age |
| Fabric turns yellow/brittle | Over-strength, long soak, hot water | Use 0.1% max, rinse |
| Skin cracks | Repeated strong mix or alcohol without moisturiser | Gloves; tallow, lanolin or petroleum jelly |
| Metal corrodes | Chlorine on steel/aluminium | Rinse and dry; use alcohol for metal |
| Choking, coughing | Mixed with acid/ammonia or poor ventilation | Leave to fresh air at once; move the person to fresh air and seek medical care |
| Mixed in wrong ratio | Used "per litre of water" when the table meant final volume | See correction C-A03-2 |

## 14. Maintenance and storage
Bleach: closed, dark, cool and frost-free; write the date opened on the label. Powder: dry, sealed, away from fuel and acids. Alcohol: sealed, cool, away from flame. Keep all out of children's reach and in labelled containers never reused for drink.

## 15. Resource use
Daily budget example (script): a sick-room using 10 L of 0.1% (200 mL of 5% bleach), 2 L of 0.5% (200 mL) and 5 L of 0.05% (50 mL) needs 450 mL per day, 3.15 L per week of 5% bleach. For 4 weeks that is about 12.6 L. Compare with the original §11.1 stockpile line (12–24 L). If stock is 10–12% pool liquid, halve these volumes.

## 16. Environmental limits and risks
Frozen bleach may split bottles and gain or lose strength [UNVERIFIED]; heat and light speed decay (original). Chlorine is weak in cold, turbid or organic-rich water. Do not pour large amounts of concentrate on soil or into a well. Risks: chlorine gas, caustic burns, eye damage, fire from alcohol, poisoning if mis-stored. Specialist review needed for large outbreaks, healthcare use and any wound application.

## 17. Corrections to the original
**C-A03-2:** Original §4.2 lists 0.5% as "100 mL per litre of water". Adding 100 mL bleach to 1,000 mL water gives 5 × 100 ÷ 1,100 = 0.4545% (4,545 ppm), about 9% below target. For 0.5% use 100 mL bleach + 900 mL water (final 1,000 mL) as in Table 2, or 1 part in 9. The 0.025%, 0.05% and 0.1% entries differ from target by under 2.5% (0.0249%, 0.0495%, 0.098%) and can stay. Same for Checklist E. The original is not edited here; correction recorded.

## 18. Cross-references
Vol 3 Ch 1 §4.1, §4.2, §4.3, §4.4, §5, §6.2, §11, Checklist E. Vol 1 Ch 1 (drinking water, pool shock). A03 rehydration chapter §5.2 (marking a 1 L bottle). A01 (water, sanitation drafts).

## 19. Sources and verification status
- CDC, "Appendix E – Chlorine disinfectant solution preparation", Best Practices for Environmental Cleaning in Global Healthcare Facilities, read 2026-12-03 (page reviewed 2026-11-25): formula S/D − 1; 3.5% to 0.5% example (6 parts water); powder formula D/S × 1,000 with 14.3 g example; 5% to 0.1% = 49 parts; 1 degree chlorum = 0.3%. VERIFIED against the page.
- WHO Guidelines on Hand Hygiene in Health Care, "WHO-recommended handrub formulations" (NCBI Bookshelf NBK144054), read 2026-12-03: Formulations I and II, 50 L lot limit. VERIFIED against page text; contact time/volume per rub not re-read.
- Arithmetic: review/calc/A03_disinfectant_calc.py. Checked by script and by hand for 0.5% from 6% (11 parts), pool liquid 12% to 0.05% (239 parts), 100 mL in 1,100 mL = 0.4545%.
- NOT verified: bleach decay rate with age and temperature, the "double if over a year" rule, home test of strength, hand-rub contact figures, volume contraction size, frozen-bleach behaviour. Search results on bleach decay were seen but not read in this run.
- No clinician, microbiologist or infection-control specialist review. No field test or print proof.
