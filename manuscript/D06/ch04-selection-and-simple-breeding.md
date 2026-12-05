# D06 Chapter 4: Selection and simple breeding of open-pollinated crops

Volume D06, Advanced agriculture, genetics and seed preservation. Chapter status: complete draft, written 2026-12-04 by the D06 writer run. Not reviewed by a plant breeder. Not field tested; no breeding programme was run in writing it. Arithmetic re-run in code: `manuscript/D06/calc/ch04_calc.py`, output `ch04_calc.out.txt`. Numbers marked `[UNVERIFIED]` are listed in section 17.

Sources folded in: the selection and landrace passages of the central Alberta library Vol 2 Ch 1 section 7 and section 6 (`central-alberta-library/v02-c01-gardening-seeds.md`, with its pass 3 addendum), and Vol 2 Ch 2 on grain variety choice (`central-alberta-library/v02-c02-grains-field-crops.md`; cited by library volume because A02 has no manuscript plan); `development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md` sections 8.1 to 8.4 (inbreeding, effective size, selection against diversity) and `development/A02/A02-ch-cold-climate-crop-calendar-frost-and-variety-choice-20261204T001006Z.md` (variety traits for a cold climate); and `development/D06/D06-ch1-...md` section 18 (the topic list that named this chapter). The breeder's-equation arithmetic and the Mendel tables here are new. They are textbook results, written from the author's knowledge and not source-checked in this run.

Region: central Alberta baseline. A short season (frost-free period of roughly 100 to 120 days [UNVERIFIED], depending on location) makes earliness the first trait for most crops and winter hardiness the first trait for fall-sown and perennial crops. Other regions replace those with their own limiting factors; the method is the same.

## Purpose and when to use this chapter

You grow a crop each year and keep seed. What you keep decides what you grow next. This chapter tells you how to choose well: how to improve a variety for your land without wrecking it, how to keep a landrace healthy, and how to make a simple cross when you need a trait you do not have. It does not need a laboratory or a university. It needs plots, a notebook, patience and numbers.

If you have one hour: read sections 3 and 4. If you have a season: do section 8 (mass selection) on your best seed crop.

## 1. Safety warnings first

1. **Never select by taste alone for a plant that could be toxic.** Bitterness in squash and cucumber, and alkaloids in lupins and potatoes, can mean toxic compounds. Do not eat a bitter fruit to "check" it. Spit and discard. Do not sow seed from a bitter fruit (A03 for poisoning).
2. **Potato and tomato foliage and green tubers are poisonous.** Green or sprouted potatoes contain toxic compounds; do not eat them or save and "taste-select" seedlings from true seed by eating the berries [UNVERIFIED; see A03].
3. **Do not breed or select for toxic traits.** The only selection aims in this volume are food, feed, fibre and soil crops with known safe parents. Do not cross food crops with their wild toxic relatives except under the trained supervision of a plant specialist.
4. **Food safety of experimental crops.** A crop from a cross or a strongly selected line must be tasted in small amounts for several meals before it is a staple, and fed to animals only after they have tried it in small amounts. Report any illness (A03, D03).
5. **Do not lose the parents.** Never discard the original variety until the new line has been grown for at least three seasons and has been better in each (section 12).
6. **Never leave the only seed in one lot or one place** (ch 7).
7. **Knife, heat and dust** hazards as in ch 1 and ch 3.

## 2. Prerequisites and cross-references

- Ch 1 to 3 of this volume: moisture and storage, germination testing, saving seed, isolation and numbers of parents. Selection reduces the number of parents; read ch 3, section 8, first.
- A plot large enough to grow at least 200 plants of the crop, and a fixed row or square system so that plants can be found and recorded.
- A notebook and a method of numbering plants (stakes, tags, a plan).
- Simple arithmetic (A07 ch 2); square roots and percentages.
- B02 and B03 for season length and frost dates, which set which traits matter.

## 3. What selection can and cannot do

**What it does.** A variety is a population of plants that differ a little from each other. If the difference is partly inherited, then choosing the best plants as parents gives offspring that are, on average, a little better. Repeating over seasons gives steady change: earlier ripening, stronger straw, better disease tolerance, better seed size, better flavour, local adaptation. That is how landraces, and every named variety, were made.

**What it cannot do.** It cannot make a trait that none of your plants has. It cannot work if the difference is caused by soil, shade or watering rather than by the plant itself. It gives slow gains: a few per cent a year, not a doubling. And it narrows the variety if you keep too few plants (ch 3, section 8).

**Heritability.** The part of the difference between plants that is inherited is called heritability, written h2, between 0 and 1. A trait with h2 = 0.6 (such as seed size in many crops [UNVERIFIED]) responds well. A trait with h2 = 0.1 (such as yield per plant in a poor field) responds poorly. Selection is only as good as your ability to tell a plant that is good because of its genes from one that is good because of its spot.

**The breeder's equation.** The gain in one generation: R = i x h2 x sigma, where R is the change in the mean, i the selection intensity (how hard you select, a number that depends on the fraction of plants kept), h2 the heritability, and sigma the standard deviation of the trait among plants (a measure of how much plants differ).

**Selection intensity i** for truncation selection (you keep the best fraction p and discard the rest), assuming the trait is roughly bell-shaped (script):

| Fraction kept p | i |
|---|---|
| 50% | 0.80 |
| 20% | 1.40 |
| 10% | 1.76 |
| 5% | 2.06 |
| 2% | 2.42 |
| 1% | 2.67 |

**Worked example 1.** Days from sowing to flowering in a pea line: mean 62 days, standard deviation 3.0 days, h2 = 0.4. You grow 500 plants and keep the earliest 10 per cent (50 plants): R = 1.755 x 0.4 x 3.0 = 2.1 days. The next generation flowers about 2.1 days earlier on average, at 59.9 days (script). Keeping 20 per cent gives 1.7 days; with h2 = 0.2 and 10 per cent kept, 1.05 days. Five generations at 10 per cent and h2 0.4, if the spread stays at 3.0, would shift flowering by 10.5 days (script). **That is an upper estimate:** the spread shrinks with selection, h2 changes, and a trait shifted far enough reaches a limit [UNVERIFIED].

**Worked example 2.** Seed size: thousand-seed weight 40 g, standard deviation 3 g, h2 = 0.6, keep the top 20 per cent: R = 1.40 x 0.6 x 3 = 2.5 g gain in one generation (script).

## 4. The cost of selecting hard: fewer parents

Selecting the best 1 per cent gives a high i but few parents. If you grow 500 plants and keep 10 per cent, you keep 50 parents; if you keep 1 per cent, only 5. Few parents mean inbreeding and loss of rare variants (ch 3, section 8).

| Plants grown | Fraction kept | Parents | Inbreeding per generation (outcrossers, 1 / 2N) | i |
|---|---|---|---|---|
| 500 | 10% | 50 | 1.00% | 1.75 |
| 500 | 20% | 100 | 0.50% | 1.40 |
| 200 | 10% | 20 | 2.50% | 1.75 |
| 1,000 | 5% | 50 | 1.00% | 2.06 |
| 300 | 50% | 150 | 0.33% | 0.80 |

(Script. The inbreeding column assumes equal contribution; ch 3, section 8.3, for the effect of unequal contribution.)

**Rule.** Keep at least 50 parents for outcrossing crops and at least 30 to 60 for selfing crops. To keep 50 parents while selecting the best 20 per cent, grow 250 plants; at 10 per cent, 500; at 5 per cent, 1,000 (script). **Grow more plants rather than selecting harder.** When land is small, select more gently.

## 5. Choosing the trait

Pick one or two traits at a time. Every extra trait multiplies the plants needed (section 7, three recessives). Order of importance in a northern recovery:

1. **Earliness and frost tolerance** (ripens before the first hard frost; seedlings tolerate a late frost). Vol 2 Ch 1 section 6.
2. **Disease and pest tolerance** (a plant that stays healthy among sick ones).
3. **Winter hardiness** (fall cereals, garlic, perennials).
4. **Seed set and seed size** (more good seed per plant).
5. **Standing ability** (strong straw: does not lodge).
6. **Storage ability** of roots and heads (select on stored roots).
7. **Flavour and cooking quality**, checked by tasting a safe crop (warning 1).
8. **Uniformity**, only where you need it (for a pure line, section 9).

**Do not select against the weather.** In a very hot year the plants that did best may not do best in a cold one. Keep seed from a sound year in each of at least three years before treating a trait as improved.

## 6. Record-keeping and measurement

A selection plot has to be measured, or the result is a story. Use plain numbers.

- **Plant number.** Peg every plant or row; write the number on a tag. A plan of the plot in the notebook.
- **Trait record.** For each plant: date of first flower, plant height, number of stems or heads, a score for disease (0 clean to 3 severe), seed weight per plant (g), thousand-seed weight, a note. Add the date sown.
- **Control.** Grow a block of the original, unselected seed beside the selected seed each year. The control tells you whether a gain is real or a better year.
- **Replicate.** If you can, grow each line in four separate plots. The standard deviation of a plot mean falls with the square root of the number of replicates: with a plant-to-plant sd of 3.0, one plot has an error of 3.0, four plots 1.5, nine plots 1.0 (script). Replication cuts the noise caused by soil and shade.
- **Mean and standard deviation.** Mean = sum / n. Standard deviation: take each value minus the mean, square, add, divide by n - 1, take the square root. Record both for each trait and generation.

**Estimating heritability.** Plot the trait of each parent plant against the trait of its offspring (grown in a mixed block); the slope of a line through the points is an estimate of h2 for selfers using single parents. Example (script; **invented illustrative numbers, not data**): eight parents with flowering days 60, 62, 64, 58, 61, 66, 59, 63 and offspring means 61, 62, 63, 60, 61, 64, 60, 62 give a slope of 0.52. Eight pairs is far too few: use at least 30. If the slope is near zero, the trait is not inherited, and selection on it is wasted. A simpler check: grow the best 10 per cent and the worst 10 per cent side by side. If the best parents give better offspring, h2 is not zero.

## 7. What crossing adds, and how many plants it needs

A simple cross combines two parents. Techniques are in ch 5. Here: what to expect and how many plants to grow to find a wanted plant.

**Mendel in one paragraph.** For a trait controlled by one gene with a dominant and a recessive form, crossing two pure parents gives a first generation (F1) that all show the dominant form. Self-pollinating the F1 gives a second generation (F2) with dominant to recessive in the ratio 3 to 1, one quarter recessive. For a selfing crop that is how a recessive trait (for example some flower colours and seed colours) comes out.

**How many F2 plants to see a wanted type.** The chance of at least one plant of frequency f among n is 1 - (1 - f)^n. To reach 95 per cent: n >= ln(0.05) / ln(1 - f).

| Wanted type | Frequency in F2 | Plants for 95% chance of at least one |
|---|---|---|
| single recessive | 1/4 | 11 |
| two independent recessives together | 1/16 | 47 |
| three independent recessives together | 1/64 | 191 |

(Script.) Worked example 3: a 100-plant F2 has an expected 25 recessive plants plus or minus 8.5 (95 per cent range; script). The numbers show why a wanted combination of three traits needs hundreds of plants, and why you should choose few traits.

**Pure lines in a selfing crop.** A heterozygous plant that is self-pollinated halves its heterozygosity each generation: after one generation of selfing 50 per cent of the plants are still heterozygous; after two, 25; after three, 12.5; after four, 6.25; after five, 3.1; after six, 1.6; after seven, 0.8 (script). By the F6 or F7 a selected line is nearly pure and breeds true. This is the **pedigree** or **single-seed** route: cross, self for five or six generations, select the best lines, test them side by side. It needs a plot of a few hundred plants each year and several years.

**Backcross (to add one trait to a variety you like).** Cross the donor (with the wanted trait) to your variety; cross the offspring back to your variety; repeat. The share of the genes from your variety (the recurrent parent) after n backcrosses is 1 - 0.5^(n+1): 75 per cent after 1, 87.5 after 2, 93.8 after 3, 96.9 after 4, 98.4 after 5 (script). Select the offspring with the wanted trait at each step. It takes five to six seasons, and it needs the wanted trait to be easy to see.

## 8. Method: mass selection (the simplest and safest)

Mass selection takes the best plants of a population, bulks their seed, and sows the bulk. It works for crossers and selfers. It suits a community with a landrace and a notebook.

1. **Grow at least 500 plants of the population in one uniform field.** (If land is short, 250 is a minimum; fewer than 200 makes selection and diversity compete too hard; section 4.) Sow at the usual spacing, in one block, so that soil and shade are as even as possible.
2. **Set the aim in one line** before you start: for example "earlier by 2 days" or "less lodging".
3. **Rogue** plants with obvious faults (sickness, wrong type) before flowering. This is the simple, negative selection, and in crossing crops it must be done **before** the plant sheds pollen.
4. **Mark the best plants at the right stage.** Mark for earliness at first flower, for disease late in the season when disease shows, for yield and seed size at harvest. Mark more plants than you need.
5. **Choose the parents.** Keep the best 10 to 20 per cent but at least 50 plants (ch 3, section 8 for numbers). Cut the **selection** at a fixed score, not by eye on harvest day.
6. **Take equal portions** of seed from each chosen plant (ch 3, section 8.3). Bulk them.
7. **Keep a sample of the original seed** to use as a control next year.
8. **Sow the bulk next year** side by side with the control, and compare means (section 10).
9. **Repeat** for at least three seasons before changing the aim.

**Worked example 4.** A community grows 500 plants of its local barley and aims to bring heading earlier. Heading date: mean day 62 after sowing, standard deviation 3.0 days; h2 is guessed 0.4. It marks the 50 earliest-heading plants (10 per cent), cleans, and takes 20 g from each into one bulk. Expected change after one generation: 2.1 days earlier (section 3). It sows the bulk and the control side by side. A real gain shows as a mean of about 60 against 62 for the control. If the bulk is only 0.5 day earlier, h2 is lower than guessed or the year was unusual.

**Variants.**
- **Mass selection with grid.** Divide the field into small squares and take the best plant or the best two from each. This reduces the effect of soil differences, because each square competes only with itself.
- **Selecting on both parents.** In crossers, mass selection after flowering selects only the seed (female) parent: pollen came from everywhere. To select both, rogue before flowering and mark before the pollen is shed.
- **Reverse selection.** For disease: take seed from plants that remain healthy while the others in the field are sick. This is the oldest method, and the one most likely to give a quick gain.

## 9. Method: pure-line selection (selfing crops)

For wheat, barley, oats, peas, beans, lettuce and tomatoes, you can select **single plants** and grow each plant's seed as a separate line. Pure lines are uniform. They are also narrow: a pure line is a single genotype.

1. **Grow a large population** (at least 500 plants) from a mixed lot.
2. **Pick 50 to 100 good single plants**; thresh each separately and label the packet.
3. **Next year, sow each plant's seed in a short row** (a plant-to-row test), with the control every tenth row.
4. **Pick the best rows**, keep and bulk 10 to 20 of them (never one).
5. **Test the bulk** against the original for at least two years at two sites.
6. **Maintain** the variety from at least 30 to 60 plants a year (ch 3).

**Keep several lines.** A community that grows a single pure line has a single point of failure. Grow three to five different lines of each major crop, in different fields, and compare them each year. If one fails in a bad year, the others cover.

## 10. Testing a gain honestly

A better crop in one year is not proof. To judge whether the selected seed beats the control:
1. Grow both in the same field in replicate plots (at least 4 each, randomly placed by drawing numbers).
2. Record the plot means for the trait.
3. Compute the difference between the means and the standard deviation of the plot means.
4. A rough rule: if the difference is larger than twice the standard error of the difference (the standard deviation of plot means divided by the square root of the number of plots, times about 1.4 for a difference), it is probably real.
5. Repeat in a second year; a gain that holds in both is believable.

**Worked example 5.** Four plots each. Heading day means: selected 59.9, 60.4, 59.2, 60.5 (mean 60.0); control 62.1, 61.6, 62.5, 61.8 (mean 62.0). Difference 2.0 days. The pooled standard deviation of the plot means is 0.50 days; the standard error of the difference is 0.50 x sqrt(2/4) = 0.36; 2.0 is 5.6 times larger, so the gain is real in that year [hand arithmetic; values invented for illustration, not data].

## 11. Keeping a landrace healthy

A landrace is a local variety that has been grown for generations and holds many types. It is valuable because it contains diversity, and because it is adapted to your land.

1. **Do not purify it.** Remove obvious off-types that are not part of the landrace (for example, foreign varieties), not the variation inside it.
2. **Select gently**: keep at least 20 per cent of the plants, and at least 100 plants as parents for a crossing crop.
3. **Bulk the seed**: equal portions from each plant.
4. **Keep a reserve** of the original seed in a second place (ch 7).
5. **Exchange** with neighbours to bring in new genes every few years, in small amounts (about 10 per cent of seed from outside) if the population shows inbreeding signs: smaller plants, reduced vigour.
6. **Grow it in more than one field** to test it across soils.
7. **Mix on purpose.** Some communities grow a bulk of three or four varieties of a crop together for a mixed-risk crop, then save the bulk and let the mix evolve. Check the proportions yearly; a mix can drift to one type.

## 12. When to replace the old variety

- Grow the new line and the old line side by side for at least three seasons, in at least two sites.
- Replace only if the new line is better in most seasons and not worse in the worst season.
- Keep a sealed reserve of the old line for at least five years after the switch, in a store that holds it (ch 1, section 10).
- Record the switch in the notebook, with the numbers.

## 13. Standard, constrained and emergency variants

- **Standard.** Replicated trials at two sites, molecular tests for purity, a seed lab.
- **Resource-constrained (this chapter).** Mass selection and plant-to-row tests; a control in each year; notebook records.
- **Emergency.** When you have only a few plants, do not select at all in the first year; multiply first (ch 3, section 11) and rogue only plants that are clearly sick or off-type. Select when you have at least 200 plants.

## 14. Worked example: a community plan for peas

A community grows a pea line and wants earlier maturity, which matters in a short season. It has a 600-plant plot.
1. Year 1: grow 600 plants, mark the earliest-flowering 60 (10 per cent), thresh separately, keep a 20-seed portion from each: 1,200 seeds in the bulk. Keep an original control lot of 400 seeds.
2. Year 2: sow bulk and control in four replicate plots each. Compare. Expected change 2 days for h2 0.4 and sd 3.0 (section 3). If h2 is lower, the gain will be smaller. Repeat selection from the bulk.
3. Years 3 to 5: repeat. Stop when the gain is no longer larger than the plot-to-plot difference. At 5 per cent kept you would need 1,000 plants to keep 50 parents.
4. Check seed quality each year: germination (ch 2) and weight of 100 seeds.
5. Keep three lines (the original, the selected bulk, and one other) and record the results.

## 15. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| No gain after three generations | low h2; selection on soil effects; too few plants | use a uniform field; grow more plants; replicate |
| Population less vigorous each year | too few parents, inbreeding | more parents (ch 3, section 8); bring in outside seed |
| Gain in one year, lost in the next | year effect | use a control; test in 3 years |
| Variety loses a trait you did not select | genetic drift or linked trait | keep original reserve; widen parents |
| Plants vary in height, ripening | the population is mixed | decide whether that is a fault or an asset (landrace) |
| All plants of the selected line are lost to one disease | single pure line | grow several lines (section 9) |
| F2 shows no wanted types | too few plants, trait not heritable | grow more plants (section 7); check parent |
| Hybrid cross gives all off-types | wrong or accidental pollination | ch 5; bag flowers; check |
| Bitter or sick crop from a cross | wild toxic relative involved | discard; warning 3 |

## 16. Figure list

1. D06-F18. A bell-shaped curve of heading date with the earliest 10 per cent shaded and an arrow showing the shift in the next generation.
2. D06-F19. Chart: selection intensity i against fraction kept (Table in section 3).
3. D06-F20. A field plan: 500 plants in a grid, with 50 marked plants, a control block and replicate plots.
4. D06-F21. A flow chart of mass selection: grow, rogue, mark, harvest, bulk, sow with control.
5. D06-F22. Chart: fraction heterozygous against generation of selfing (50, 25, 12.5, 6.25, 3.1 per cent).
6. D06-F23. A pedigree diagram of a cross, F1, F2 and selection to a pure line.

## 17. Cross-references and sources

Cross-references: D06 ch 1 (storage of lines), ch 2 (testing seed), ch 3 (parents, isolation, effective size), ch 5 (crossing technique), ch 7 (reserves), ch 9 (disease tolerance), ch 10 (animal selection, the same arithmetic). A02 (library Vol 2 Ch 1 sections 6 and 7; Vol 2 Ch 2 grains; A02 drafts on crop calendar and variety choice, and on seed saving), A03 and D03 (poisoning), A07 ch 2 (statistics), A08 (record keeping, seed-keepers' group), B02 and B03 (season).

Sources:
- Central Alberta library Vol 2 Ch 1 (sections 6 and 7 and pass 3 addendum) and Vol 2 Ch 2: traits to look for in a cold climate, landrace selection, rare-variety rule.
- `development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md`: sections 8.1 to 8.4: inbreeding and effective size, selection against diversity. The population-genetic formulas are textbook (Falconer and Mackay; Crow and Kimura as cited there), not source-checked in this run.
- `development/D06/D06-ch1-20261204T080000Z-seed-moisture-longevity-and-regeneration-size.md`: section 12 inbreeding formulas.
- Arithmetic: `manuscript/D06/calc/ch04_calc.py`, `ch04_calc.out.txt`. Hand-checked: i for 10 per cent (1.755), R for Example 1 (2.1 days), 11 plants for a single recessive, backcross shares. Not re-run by a second person.
- No breeding was done; no web lookup.

**[UNVERIFIED] items for the verifier task (X18):**
1. All heritability values (0.4, 0.6, 0.2) are illustrations, not measured; no species-specific h2 was read.
2. The breeder's equation, selection intensity, Mendel ratios and backcross shares are textbook results written from memory.
3. Frost-free period of 100 to 120 days for central Alberta.
4. Toxicity statements for potato, tomato, bitter cucurbits and lupin.
5. The minimum of 200 plants for selection and 50 parents.
6. The values in Worked example 5 and the heritability slope example are invented illustrations.
7. Gain limits: the five-generation estimate of 10.5 days is an upper bound from a constant spread, not a forecast.
