# A08 Chapter 4A — Counting the Food: Person-Days, Ration Fraction, Burn-Down Line and Crop-Loss Look-Up Tables

**Volume:** A08 Society, governance, psychology and economics. **Companion to:** original Vol 8 Ch 4 "Community Logistics" (§5, §6, §25–§28, which are retained unchanged). **Status: DRAFT, calculation re-run (see §20).** Not specialist-reviewed, not field-tested. Print-first: every figure is reproduced as a table or formula here; nothing depends on software.

This chapter adds one thing the original chapter implies but never gives on one page: **a fixed, paper-only method for turning "what we have" into "what ration we can afford", checking it every month, and looking up what a crop loss does.** It does not replace the original arithmetic; it re-runs it and extends it to look-up tables.

---

## 1. Purpose

A group with a store of food and a date for the next harvest must answer three questions on paper, without a computer, at the first meeting and again each month:
1. **How many person-days of food do we hold?**
2. **What fraction of the planning ration can we afford until the next harvest?**
3. **Are we on the line we promised ourselves?** (burn-down check)

A fourth question, asked in October after a bad summer, is answered by the look-up tables in §12: *how big a crop loss can we survive at each ration?*

## 2. Principles

1. **Count in person-days, not kilograms.** One *person-day* (pd) is the food one person eats in one day at the planning ration, **2,400 kcal** (original Vol 8 Ch 4 §5.1). All foods then add up in one unit.
2. **Count before you ration; ration from day one.** A ration chosen by feel is nearly always too generous at the start and too harsh at the end.
3. **The line is straight.** At a constant ration the stock falls in a straight line (§8). Any month where the stock sits above the line you may relax; below it, tighten.
4. **Seed is never counted as food** (original §6.5). It is subtracted before the count.
5. **The ration is a published number, equal for leaders and others.** (Governance cross-reference: Vol 8 Ch 1 §5, §6; fairness in Ch 4 §6.5.)
6. **The model is linear and rounded.** It shows the *shape* of the problem. Do not claim more precision than the inputs have (energy contents ±10%, losses uncertain).

## 3. Prerequisites

- A population count by age and sex (Vol 8 Ch 4 §5.1; Ch 5 for registers). If not available, use headcount × 2,400 and state that adults and growing teenagers need more and small children less.
- A weighed or counted inventory by the three-person rule (receiver, recorder, auditor; original Ch 4 §1, §8).
- A target date: the **next harvest date** or, if none is expected, the date by which a replacement source must exist. For central Alberta the original chapter uses about **1 September** for grain.
- Pencil, paper, a ruled page (the form in §14), and ability to multiply and divide. A slide rule or abacus is enough (cross-reference: A07 arithmetic aids if present).

## 4. Materials and tools, and how to make them

| Item | Standard | Resource-constrained | Emergency / last resort |
|---|---|---|---|
| Scale | Balance scale with calibrated weights (Vol 7/A07 metrology) | Balance beam with a **reference sack** of known mass (e.g. a counted number of identical stones or a sealed container of water: 1 L = 1 kg for fresh water near 4 °C; 0.998 kg at 20 °C) | Count bags/containers of equal size and weigh **one in ten**; scale up |
| Volume measure | Marked bushel/litre box | Box of known inside dimensions; volume = L × W × H | Count cans / sacks |
| Record sheet | The ledger form in §14 | Slate or scrap paper, copied to permanent paper weekly | Verbal tally witnessed by three people, written at first chance |
| Calculator | None needed | Pencil arithmetic with the tables of this chapter | Same |

**Making a reference sack.** Fill a clean container with a measured volume of water (each litre is about 1 kg), weigh the container empty first, then mark the water line. Pour out and fill to the mark with dry grain; the grain mass is *not* the water mass (dry wheat packs at about 770 kg/m³, i.e. 0.77 kg per litre, original Ch 4 §27.2), so use the **water-filled sack only to calibrate your balance**, not as a grain measure. Verification status: method standard; the 0.77 figure is from the original chapter, unverified against a primary table this run.

## 5. Energy values (look-up table)

Person-days per kilogram = (kcal per kg) ÷ 2,400.

| Food | kcal/kg (approx.) | pd per kg | pd per 100 kg | Source / status |
|---|---|---|---|---|
| Wheat, dry grain (planning) | 3,400 | 1.417 | 141.7 | Original Ch 4 planning value; **not re-checked against a primary table this run** |
| Dry staples (flour, rice, pasta, dry beans, oats) | 3,500 | 1.458 | 145.8 | Original §28.1 (range 3,400–3,600) |
| Cooking oil | 8,840 | 3.683 | 368.3 | Original §28.1. Cross-check: USDA FNS commodity label for vegetable oil lists 120 kcal per tablespoon of about 14 g, i.e. about 8.6 kcal/g = 8,600 kcal/kg, consistent within about 3% (label read 2026-12-04 via search excerpt; mass per tablespoon from the same label) |
| Sugar | 3,870 | 1.613 | 161.3 | Original §28.1; unverified this run |
| Canned mixed foods (average) | 700 (range 400–1,000) | 0.292 | 29.2 | Original §28.1; **read the label while labels exist** |
| Lean venison | 1,100 | 0.458 | 45.8 | Original §28.3; unverified this run |

**Worked example (pd conversion).** 250 kg of dry staples: 250 × 1.458 = **364.5 pd**. 30 kg of oil: 30 × 3.683 = **110.5 pd**.

## 6. Steps — the salvage count (standard condition)

1. List every item, quantity in kg, and condition (sound / doubtful / discard). Doubtful items are listed separately and **not counted**.
2. Subtract seed (seed potatoes, seed grain, seed packets) into a separate "seed" line.
3. Convert each line to kcal: kcal = kg × (kcal/kg). Add. **Total kcal.**
4. **Total pd = total kcal ÷ 2,400.**
5. **Days of food at the full ration = total pd ÷ population.**
6. Write the result at the head of the ledger, with the date, the three signatures, and the list of items.

**Worked example (original §28.1 data, re-run).** A group of 100 holds: 6,000 kg dry staples, 4,000 kg canned (700 kcal/kg), 400 kg oil, 500 kg sugar.

| Item | Calculation | Million kcal |
|---|---|---|
| Dry staples | 6,000 × 3,500 | 21.000 |
| Canned | 4,000 × 700 | 2.800 |
| Oil | 400 × 8,840 | 3.536 |
| Sugar | 500 × 3,870 | 1.935 |
| **Total** | | **29.271** |

Total pd = 29,271,000 ÷ 2,400 = **12,196 pd**. Days of food at the full ration for 100 people = 12,196 ÷ 100 = **121.96 days ≈ 122**. (The original rounds the total to 29.3 million kcal and obtains 122 days; the unrounded sum agrees.)

## 7. The ration fraction

**Formula.** *r* = (days of food at the full ration) ÷ (days until the next harvest or replacement source).

If *r* ≥ 1, the group can eat the full planning ration to harvest with a margin of (r − 1) × 100 percent; if *r* < 1, the group must either reduce the ration to *r* or raise its stock (trade, hunting, an earlier or additional crop).

**Days until harvest (look-up, non-leap year, to 1 September).**

| Counting on 1st of | Oct | Nov | Dec | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Days to 1 Sep | 335 | 304 | 274 | 243 | 212 | 184 | 153 | 123 | 92 | 62 | 31 |

**Worked example.** The 122 days of §6, counted on 1 October: *r* = 122 ÷ 335 = **0.364**, i.e. **36%** of the planning ration, about 870 kcal per person per day, **for the whole of the winter and summer**. That is far below any sustainable ration. The honest conclusion for that group is that **the stock alone does not reach harvest**, and its plan must rest on a spring crop, on trade, and on protecting seed, *not* on eating down the stock (original §28.4 reaches the same conclusion for a 200-day stock).

**Look-up table: ration fraction (%) = days of food ÷ days to harvest × 100.**

| Days of food in hand | to 1 Sep from 1 Oct (335 d) | 1 Nov (304 d)* | 1 Dec (274 d)* | 1 Jan (243 d)* | 1 Mar (184 d)* |
|---|---|---|---|---|---|
| 100 | 30 | 33 | 36 | 41 | 54 |
| 150 | 45 | 49 | 55 | 62 | 82 |
| 200 | 60 | 66 | 73 | 82 | 109 |
| 250 | 75 | 82 | 91 | 103 | 136 |
| 300 | 90 | 99 | 109 | 123 | 163 |
| 335 | 100 | 110 | 122 | 138 | 182 |

*Columns marked * are my extension of the original rule using the day counts above; each cell = round(100 × row ÷ column head). A full table including 300, 270, 240 and 210-day horizons is in the calculation output (review/calc/A08_ration_calc.out.txt). Values at or above 100 mean the full ration is affordable.

*Spot checks by hand:* 200/335 = 0.597 → 60%; 250/243 = 1.029 → 103%; 150/184 = 0.815 → 82%. ✓

**Rule of thumb from the original (re-checked):** under about **235 days** of food counted on 1 October (235/335 = 70%) the group should expect to lose weight all winter and should seek a better-supplied partner (original §28.4). 0.70 × 335 = 234.5. ✓

## 8. The burn-down line (monthly check)

**Formula.** Stock in person-days after *t* days at ration fraction *r* for a population *P*: **S(t) = S₀ − r × P × t.** The stock reaches zero at *t₀ = S₀ ÷ (r × P)*.

**Worked example (the §6 stock, 100 people).** S₀ = 12,196 pd.

| Day | r = 1.00 | r = 0.85 | r = 0.70 | r = 0.55 |
|---|---|---|---|---|
| 0 | 12,196 | 12,196 | 12,196 | 12,196 |
| 60 | 6,196 | 7,096 | 7,996 | 8,896 |
| 120 | 196 | 1,996 | 3,796 | 5,596 |
| 180 | below 0 (−5,804) | −3,104 | −404 | 2,296 |
| 240 | −11,804 | −8,204 | −4,604 | −1,004 |
| Zero crossing (day) | 122 | 143.5 | 174 | 222 |

Negative numbers mean the stock would already be gone; the point is to see **where each line ends** (Figure A08-F02). To reach day 335 on this stock alone, *r* = 0.364.

**How to use it.** At each month-start, weigh and count the whole store, convert to pd, and mark it on the figure. If the mark is **above** the line for the ration you announced, the group may keep or relax the ration; if **below**, state the shortfall in pd, divide by the days left, and subtract that many pd from the daily ration (new *r* = remaining stock ÷ (P × days left)).

**Worked example.** After 60 days at r = 0.85 the counted stock is 6,800 pd (the line says 7,096). Days left to day 335 = 275. New *r* = 6,800 ÷ (100 × 275) = **0.247**. That is lower than the whole-year *r* of 0.364 because the earlier months were spent above that level; the group must either find food or accept the consequences stated in §16.

## 9. Reserve-days check (the 80-day finding re-run)

Original §25.1 notes that the year-round village's real reserve is about 80 days, not the promised 91. Re-run:

| Part | Calculation | kcal |
|---|---|---|
| 25% of net grain, peas and fat | 0.25 × (13,362 × 3,400 + 3,200 × 3,400 + 830 × 8,840) | 15.912 M |
| Potato reserve moved into grain | 960 × 3,400 | 3.264 M |
| **Total reserve** | | **19.176 M** |

19.176 M ÷ 240,000 kcal/day = **79.9 days.** A quarter-year is 365 ÷ 4 = **91.25 days** = 21.9 M kcal for 240,000 kcal/day. **Agreement with the original: confirmed.** Do not announce a quarter-year reserve unless the count shows it.

## 10. Method — the crop-loss model (restated so it can be repeated by hand)

The original §26 model (100-person village, 36,500 pd/yr need) is restated here with every constant visible. All inputs are the original's; the formulas were reconstructed by matching the original table and then re-run.

- Stable food held on 1 October: **S(L) = 8,000 + [26,085 × 1.10 + 3,567) × (1 − L) − 3,567] ÷ 1.10** pd, where *L* is the fraction of the crop lost. (8,000 pd = 80-day reserve; 26,085 pd = stable-food need; 1.10 = storage/milling loss; 3,567 pd = seed.)
- Potatoes: **Pot(L) = [22,600 × (1 − L) − 2,250] × 0.8 × 0.3208** pd (22,600 kg crop, 2,250 kg seed, 20% storage loss, 0.3208 pd per kg).
- Other (milk, eggs, meat, garden): **Oth(L) = 4,974 × (1 − 0.6 L)** pd (assumption: hit 60% as hard as crops; flagged as a guess).
- Year-end balance at ration fraction *r*: **B = S(L) + Pot(L) + Oth(L) − r × 36,500.**
- Break-even ration for a given loss: **r\* = [S + Pot + Oth] ÷ 36,500.**

**Worked example, L = 0.25.** S = 8,000 + (32,260 × 0.75 − 3,567) ÷ 1.10 = 8,000 + 18,753 = **26,753**. Pot = (16,950 − 2,250) × 0.8 × 0.3208 = **3,773**. Oth = 4,974 × 0.85 = **4,228**. Total = 34,754. At r = 1: B = 34,754 − 36,500 = **−1,746 pd** (original −1,744; difference 2 pd, rounding). At r = 0.85: B = 34,754 − 31,025 = **+3,729** (original +3,731). ✓ In wheat-equivalent: −1,746 ÷ 1.4167 = **−1,233 kg** (original −1,231).

## 11. Measurements, tests and checks

- **Weigh, do not estimate,** whenever a store is above about 5% of the total. Check the scale with the reference sack at each count.
- **Auditor's check:** a person who did not weigh recounts one randomly chosen store in ten; a difference above 3% of that store triggers a full recount (the 3% is my suggested threshold, not from the original; unverified).
- **Arithmetic check:** every pd conversion is done by two people independently; totals must agree to within 1%.
- **Reality check:** if the mean body mass of a sample of adults falls steadily (weigh a few volunteers monthly) the ration is too low *in practice*, whatever the paper says. Treat this as a signal to seek medical or specialist advice.

## 12. Look-up tables: crop loss, balance and break-even ration

All figures are for the **100-person model village** (§10). For other populations, multiply every pd figure by P ÷ 100 (the model is linear in population; this is an assumption of the model, not a tested result). Check: 25% loss at r = 1 gives −524 pd for 30 people, −1,746 for 100, −5,239 for 300.

**Table 12.1 — Year-end balance (pd; negative = shortfall)**

| Crop loss L | Stable stock 1 Oct | Potatoes + other | r = 1.00 | r = 0.85 | r = 0.70 | r = 0.55 | Break-even r\* |
|---|---|---|---|---|---|---|---|
| 0% | 34,085 | 10,197 | +7,782 | +13,257 | +18,732 | +24,207 | 1.213 |
| 10% | 31,152 | 9,318 | +3,970 | +9,445 | +14,920 | +20,395 | 1.109 |
| 20% | 28,219 | 8,440 | +159 | +5,634 | +11,109 | +16,584 | 1.004 |
| 25% | 26,753 | 8,001 | −1,746 | +3,729 | +9,204 | +14,679 | 0.952 |
| 30% | 25,287 | 7,561 | −3,652 | +1,823 | +7,298 | +12,773 | 0.900 |
| 40% | 22,354 | 6,683 | −7,463 | −1,988 | +3,487 | +8,962 | 0.796 |
| 50% | 19,421 | 5,804 | −11,274 | −5,799 | −324 | +5,151 | 0.691 |
| 60% | 16,488 | 4,926 | −15,086 | −9,611 | −4,136 | +1,339 | 0.587 |
| 70% | 13,556 | 4,047 | −18,897 | −13,422 | −7,947 | −2,472 | 0.482 |
| 75% | 12,089 | 3,608 | −20,803 | −15,328 | −9,853 | −4,378 | 0.430 |

(The 25% and 50% rows differ from the original §26.2 by 2–4 pd, which is rounding of the constants; the 0% row matches exactly.)

**Table 12.2 — Largest crop loss survivable on own stores with zero margin (solved by bisection in code)**

| Ration fraction held for the year | 100% | 85% | 70% | 55% |
|---|---|---|---|---|
| Break-even crop loss | 20.4% | 34.8% | 49.1% | 63.5% |

**Reading it.** The reserve alone covers a loss of about **one fifth** at the full ration. Holding Level 2 (85%) extends that to about one third; Level 3 (70%) to about one half. Beyond about 64% loss, even a 55% ration fails and the village needs imported food or must disperse people (original §26.2, §26.4).

## 13. Four operating conditions

| Condition | Use when | Method | Residual risk | Stop condition |
|---|---|---|---|---|
| **Standard** | Weighed stores, balance scale, trained recorders | §6–§8 as written; monthly count | Input values ±10%; model rounding | Count disagrees with ledger by more than 3% |
| **Resource-constrained** | No scale, partial records | Count containers; weigh one in ten; use the lower end of each energy range; announce a ration 10% below the computed *r* | Understated or overstated stock | Any container found empty or spoiled: recount all |
| **Emergency** | Stock appears to end before harvest and no trade is possible | Hold the ration constant at *r*, protect seed absolutely, protect children, pregnant and nursing women and working adults first (original §6.5.1), seek trade at once | Weight loss and illness (§16); social strain | Ration falls below the level at which physical work for planting cannot be done: concentrate all effort on seed and planting |
| **Last resort** | Collapse of the stock plan | Disperse people to better-supplied kin or settlements by decision of the full assembly; never eat seed | Loss of settlement, deaths among the weakest | The decision is the community's to take openly (Vol 8 Ch 1 §6.8) |

Emergency necessity is **not** technical validation: a lower ration is an accepted harm, not a safe state.

## 14. Paper form (reproduce by hand; ruled page)

```
FOOD COUNT — date ____ place ____ population P = ____ ration planning 2,400 kcal
Receiver ______ Recorder ______ Auditor ______ (signatures)
Item | kg or count | kcal/kg | kcal (= kg x kcal/kg) | doubtful? | in seed? 
----------------------------------------------------------------------
Total kcal = ______   Total pd = kcal / 2400 = ______
Days of food (full ration) = pd / P = ______
Days to harvest D = ______      Ration fraction r = days of food / D = ______
Announced ration r = ____ (kcal per person per day = 2400 x r = ____)
Monthly mark: month ____ counted pd ____  line pd ____  above/below ____
```

## 15. Failure modes and troubleshooting

| Symptom | Likely cause | Check / fix |
|---|---|---|
| Total pd much smaller than expected | Moisture or pest loss, uncounted seed, can losses | Recount; separate seed; discard doubtful items in writing |
| Monthly marks fall below the line | Ration exceeded; theft or waste; spoilage | Audit the store; check spoilage; recompute *r* with §8 |
| Different people get different counts | Scale error; container sizes differ | Re-check scale with reference sack; weigh not count |
| Burn rate jumps in May (original §26.3) | Potatoes exhausted; stable stock now carries the whole ration | Plan the May rise in advance; do not read the winter burn as the summer burn |
| Arguments over fairness | Ration not public or leaders eating more | Post the ration; publish the ledger (original §8) |

## 16. Risks and limits

- **Semi-starvation is a medical condition, not only an accounting one.** In the Minnesota study (36 young male volunteers, 1944–45) a diet of about **1,560–1,570 kcal/day** for **24 weeks** produced about **25% loss of body weight** with large effects on strength, mood and cognition (sources: Duke Department of Psychiatry web article, and Wikipedia summary, both accessed 2026-12-04; both are **secondary**, primary paper Keys et al. 1950 not read this run). The subjects were healthy adult men, closely monitored; a mixed community of children, pregnant women and the elderly has less tolerance. This chapter does **not** say a given ration is safe; Level 3 (70% of 2,400 = 1,680 kcal) and below must be treated as a short-term emergency measure.
- **Refeeding after prolonged restriction carries medical risks** (electrolyte disturbances). Specialist (medical) review required before any recovery-feeding protocol is published; this chapter does not give one.
- **Children, pregnancy and heavy work** need more than the average. The planning ration is an average (original §5.1); protected-group arithmetic is in original §6.5.1 and its correction in §25.4.
- The numbers here are **model outputs, not forecasts.** The 60% hit on animal and garden food, the 10% storage loss and the 80-day reserve are all adjustable assumptions.

## 17. Maintenance and resource use

Re-count monthly; recompute *r* each time (§8); revise the energy table from labels while labels exist. Paper and a pencil per month: one ruled page per count. Labour: a three-person team about half a day for a 100-person store. Environmental limits: stores must stay dry and cool; moisture is the main cause of loss (original Ch 4 §5.4).

## 18. Cross-references

- Original Vol 8 Ch 4 §5 (needs), §6 (alert levels and ration protection), §8 (ledger), §25–§28 (corrections, crop loss, band, first winter).
- Vol 8 Ch 1 (governance: three-person rule, assembly decisions) and Ch 5 (population, registers).
- A07 arithmetic aids and standards: for scales and weights (if present in the collection; not verified by this run).
- Vol 2 (food preservation, seed) for storage methods; Vol 1 for the first 90 days.
Cross-references were checked by reading the original addendum text, **not** against assembled page numbers (pending).

## 19. Illustration

Figure **A08-F02** (development/illustrations/A08/A08-F02-salvage-burn-down.svg): burn-down lines for the §6 stock at r = 1.00, 0.85, 0.70, 0.55 and 0.364. Monochrome, fixed axes with units, dash patterns differ for grayscale. Generated by review/calc/A08_make_burndown_figure.py from the same formula as §8. Not scaled for print trim; print-proof pending.

## 20. Sources and verification status

| Item | Level | Basis |
|---|---|---|
| All arithmetic in §5–§12 | **Calculation re-run (single run, one author)** | review/calc/A08_ration_calc.py, output saved; hand spot-checks in §7 and §10. Independent second-person check pending |
| Energy densities (grain, sugar, canned, venison) | **Unverified** | Taken from original; not checked against a primary table (USDA FoodData Central was identified as the source to use; entries not retrieved this run) |
| Oil ≈ 8,600–8,840 kcal/kg | **Partly source-checked** | USDA FNS commodity label (120 kcal per tablespoon, about 14 g), via search excerpt 2026-12-04; mass per tablespoon not independently weighed |
| Minnesota semi-starvation figures | **Secondary-source checked** | Duke Psychiatry page, Wikipedia article, 2026-12-04; primary paper not read |
| Crop-loss model constants | **Original's assumptions, re-run** | Reconstruction of formulas reproduced the original table within 4 pd; assumptions (60% hit, 10%/20% losses, 80-day reserve) unvalidated |
| Reference-sack method | **Unverified practice** | Not tested |
| Whole chapter | **Draft; no paper-only walkthrough; no specialist (nutrition/medical) review** | |

**Not claimed:** that any ration level is safe; that the model predicts any real village; that any procedure here has been field-tested.
