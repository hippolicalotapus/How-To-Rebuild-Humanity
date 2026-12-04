# A02 — Seed saving: how many plants, how far apart, how long it keeps, and how big a reserve

Status: DRAFT, calc-checked by the author only (review/calc/a02_seed_saving_checks.py, output saved beside it, 57 assertions pass). Source-supported only for the viability-equation constants (secondary compilation of the primary compendium) and for the isolation figures quoted in §19. Not field-tested. Not reviewed by a plant breeder, seed analyst or agronomist. Written 2026-12-04. Follows A02 "Seed rate and sower calibration", "Grain and root storage arithmetic" and "Cold-climate crop calendar"; extends Vol02 Ch1 §7 (seed saving) and Vol02 Ch2 §3 (seed supply). It supplies the dependencies those chapters left open: how many plants (Vol02 Ch1 §7.4), whether the storage rule of thumb holds (Vol02 Ch1 §7.8), and how large a reserve the failure margin demands (Vol02 Ch2 §2.3, §3.3). Read §20 before relying on any number.

## 1. Purpose
To let a household or village keep a crop going from its own seed, year after year, without the quiet failures that destroy seed lines: saving from too few plants until the crop weakens, letting a neighbouring variety or a wild relative mix in, storing seed damp or warm until it has died while still looking fine, and having no spare seed on the one year in five that fails. The chapter turns each of these into a number you can plan with. It answers six questions: how many parent plants (§8.1–8.4), how far apart or how clean (§8.5), how long the seed will live in your store (§8.6), how to tell by test whether it still lives (§8.7), how much to hold back (§8.8), and how fast a very small lot can be multiplied (§8.9).

## 2. Principles
1. **Seed is a population, not an object.** A seed lot is a sample of a crop's genes. Each year you save, you draw a new sample from the last one. A small sample loses rare genes and, in crops that cross-pollinate, accumulates inbreeding (§8.1, §8.3). Both losses are silent for years and then sudden.
2. **Self-pollinating crops and cross-pollinating crops need different numbers.** Wheat, barley, oats, field peas and flax mostly pollinate themselves, so inbreeding costs them little and a plot is a mixture of fairly pure lines; the risk there is losing lines and mixing varieties (§8.5). Rye, beet, carrot, onion, the cabbage family and squash cross, so they need many parents (§8.1) and real isolation (§8.5). Vol02 Ch1 §7.2 and §7.11 draw the same split.
3. **Equal seed from every parent plant doubles the effective population.** Taking the same amount from each plant, rather than whatever the pile holds, gives an effective size of about 2N − 1 instead of about N (§8.2). It is the cheapest improvement in the chapter.
4. **Hard selection and a wide base pull in opposite directions.** Saving only the top 1 % of plants gains more per year, but at 10 parents inbreeding builds at 2.6 % a year, so F reaches 0.10 in 4 years; saving the top 10 % of 1,000 plants gains 0.53 sd per year on an assumed heritability of 0.3 and takes 42 years to reach F = 0.10 (§8.4).
5. **Seed life is set by moisture and temperature, not by the calendar.** A wheat lot at 12 % moisture and 5 °C stays above 85 % germination for roughly 3 to 6 years; at 14 % in a house at 20 °C it falls below 85 % in about 4 to 7 months (§8.6, script S6). The common rule that 1 % less moisture or 5 °C cooler doubles life is optimistic: the equation gives about 1.5 to 1.7 times for either (§8.6, C-A02-25).
6. **One germination test of 20 seeds cannot tell a good lot from a poor one.** 18 of 20 is consistent with anywhere from 70 % to 97 %. 100 seeds narrows it to about ±6 points (§8.7).
7. **A reserve is insurance, and its price is known.** One sowing held back costs 1/m of a harvest at m-fold yield: 12.5 % at 8-fold. With a one-in-five chance of a total failure each season (q = 0.21), a reserve of one sowing is overrun, in 20 years, by two failed seasons in a row about 52 % of the time; a reserve of two sowings is overrun by three in a row about 13 % of the time (§8.8).
8. **The slowest part of rebuilding is the seed.** A founder lot of half a kilogram, sown at normal rates and never eaten, needs about five harvests to cover 10 hectares at 8-fold, and six to seven if a fifth of each harvest is held back (§8.9). Every year the founder lot spends in a bad store delays everything after it.

## 3. Prerequisites
- A scale reading to 1 g or better and a way to count seeds (A02 seed-rate chapter §8.3, §8.5).
- A dry, cool, vermin-proof place for seed, and a second place in a different building (Vol02 Ch2 §3.3; A02 storage chapter for moisture, drying and bin design).
- A method of measuring grain moisture or of knowing when grain is dry enough to keep: the oven method in the A02 storage chapter (not yet field-verified) or the bite-and-snap tests in Vol02 Ch1 §7.7.
- A paper log (§13).
- The crop calendar (A02 crop-calendar chapter) for the date by which seed must be ripe, and the harvest and winnowing methods (A02 harvest chapter) for cleaning seed lots.
- For the identification of crop varieties and of wild relatives growing near the field, a local flora or an experienced neighbour: nothing in this chapter can substitute for knowing what grows next door.

## 4. Materials, tools and how to make them
**4.1 Seed labels.** Pencil on wood, a slip of bark, or a pencil-written paper label in a sealed container; ink fades. Label inside and outside. Vol02 Ch1 §7.7: a lost label is a lost variety.
**4.2 Isolation stakes and a pace-measured cord.** Stakes and a 50 m cord knotted at 5 m. A pace measurement is accurate to roughly ±5 % over 100 m on level ground; record the stride length (§8.5).
**4.3 Equal-sample cup or scale.** To take equal seed from each parent plant: a small scoop or measuring spoon, or any fixed-volume container (A02 seed-rate chapter §8.4); a spoonful of seed from each head-bundle is easiest, a weighed 10 g is best. If seeds are large (peas, beans), count 20 per plant.
**4.4 Sieves, winnower and flotation bucket.** See the A02 harvest chapter for the winnowing air window and for sieve making. For seed lots, run a coarse sieve then a fine sieve and winnow twice (Vol02 Ch2 §3, cleaning seed stock).
**4.5 Germination tray.** A damp cloth or paper folded in a dish or bag at 18–24 °C (Vol02 Ch1 §7.5); count 100 seeds, not 10 or 20; arrange in ten rows of ten so a count is quick and a bad corner stands out.
**4.6 Sealed seed containers.** Glazed crock or glass jar with a seal of wax, tallow or a greased lid; metal tin with lid. The aim is to keep moisture constant. Drying seed to a safe moisture and then sealing it extends life (§8.6); sealing damp seed shortens it (heating, mould). A tin of seed placed in a cold unheated store follows the outside air temperature; see §10.
**4.7 Drying aids.** Dry, warm air, a cloth, a loft or an attic in autumn, a low oven or stove-warmed shelf. Do not bake: kernels heated above about 40–45 °C for long can lose viability (the A02 storage chapter treats drying temperature; limit not field-verified).
**4.8 Marking sticks or bags for parent plants.** Cloth ties or coloured thread on the parent plants chosen in the field before harvest, so plants are chosen when they are standing, not from a pile (§7).

## 5. Substitutions and alternatives
| Need | Standard | Substitute | Cost or risk |
|---|---|---|---|
| Equal seed from each plant | weighed 10 g from each plant | fixed-volume spoon; or fixed number of heads per plant (e.g. 3); or counted 20 seeds | volume depends on how the spoon is filled; tolerable if the same person does it |
| Moisture measurement | oven drying of a weighed sample (A02 storage) | snap/hammer tests (Vol02 Ch1 §7.7); a 3 d drying test in a sealed jar with a dry cloth | tests tell dry from damp, not 11 % from 13 % |
| Cool store | root cellar or unheated cold room (A02 storage) | buried sealed crock below frost line; north wall of a building | temperature swings; seed in a cold store must be dry (a cold damp store may freeze and damage seed) |
| Isolation distance | distance (§8.5) | timing of flowering; blossom or head bags; planting different crops of the same group at the opposite ends of the property; a screen of tall crop | each reduces but does not eliminate crossing; none is verified here for any local crop |
| Large parent population | 50+ plants | bulk by staggering parents across years: save from all plants in alternate years | slows the cycle |
| Germination test | 100 seeds in ten rows | 50 seeds in 5 rows plus a repeat | wider uncertainty (±8.5 at 90 %); see §8.7 |
| Dry storage | clay crock sealed, in a cool place | seed in cloth bags hung in a dry loft | exposed to humidity swings; limited life (§8.6) |

## 6. Four operating conditions
**Standard.** Parent plants marked in the standing crop, equal seed from each (§8.2), at least 25 plants for outcrossers if seed is equalised and 50 if not (§8.2), at least 60 heads or plants for selfers (a line at 5 % of the field, §8.3); isolation by distance or timing (§8.5); seed dried to 12 % or less and stored cool, labelled, in two buildings (§8.6, §8.8); 100-seed germination test each autumn and again 4 weeks before sowing (§8.7); log kept (§13).

**Resource-constrained.** No moisture oven or scale: choose parent plants in the field (earliest, healthiest, hardy), take a spoonful of seed from each, mix and keep. Test dryness by the snap test and by weighing a handful of seed before and after a week in a dry warm place; if its mass falls by more than about 2 %, the seed was not dry (assumed rule, not verified). Use 50 seeds in a germination test and accept ±8.5 points. Save at least 25 parents; do not select harder than the top 20 %.

**Emergency.** Very small lot, few parents (a rare variety, found seed, one surviving plot). Sow every seed in the best bed in the first year (Vol02 Ch1 addendum rule), protect it, hold back one third until plants are well up (the same rule), and let every plant set seed: take selection pressure off. Do not rogue except for plainly diseased plants (§12); losing a plant is worse than mixing. Save everything, equal share per plant. The aim is bulk (§8.9), not improvement. Expect inbreeding in outcrossers with Ne below about 25 (§8.1); record it, do not panic, and add new parents as soon as any other seed is found.

**Last resort (seed is nearly gone, starvation approaching).** Seed is not food: the seed pile feeds next year's food. Vol02 Ch1 and Ch2 and Vol08 hold the rule that a community must fix in advance. If a lot of old seed has low germination (below 50 %), sow it thickly (rate = normal × germination reference ÷ measured germination, with a cap of about 3×, §8.9), on a small plot of good ground, and do not eat the harvest. If germination is below about 20 % even at three times the rate, the lot is a poor bet; see §12 before spending it. No calculation in this chapter makes unsound seed safe to eat; mouldy or ergot-bearing grain is a poison risk (§15).

## 7. Step-by-step: a seed-saving year
1. **Before sowing.** Test every seed lot (§8.7). Compute the sowing rate for each (A02 seed-rate chapter). Decide, per crop, the plot that will be the *seed plot* and its isolation (§8.5). Write it in the log (§13).
2. **During the season.** Rogue off-types, sick plants and weeds that are the same species before flowering and again at head emergence (§8.5.3). Note the date of flowering (A02 crop calendar) for each lot.
3. **Just before harvest.** Walk the seed plot with ties or marking sticks. Mark the parent plants: healthy, earliest ripening, standing, typical. Aim for at least the number from §8.1 for outcrossers and at least 60 heads or plants for selfers (a line at 5 % of the field, §8.3). Mark more than the minimum so that losses to weather or disease do not drop you below it.
4. **At harvest.** Cut and thresh the marked plants separately from the rest (A02 harvest chapter), on a clean sheet or floor swept before use (§8.5.4). Take equal seed from each plant (§8.2) into the seed lot. The remainder of each plant's seed goes to the grain stock.
5. **Clean.** Coarse sieve, fine sieve, winnow twice; pick out wild oats, ergot, smut balls and weed seed by hand (Vol02 Ch2 §3, cleaning seed stock). Light kernels go to animals or kitchen; ergot never.
6. **Dry.** Spread in thin layers in warm dry air, stir daily, until the snap test passes and the weighed handful stops losing mass. Target 12 % or less (§8.6). Do not store warm.
7. **Test.** 100 seeds in ten rows (§8.7). Record the count, the date, the temperature.
8. **Store.** Seed in sealed or ventilated containers (depending on conditions, §4.6), labelled, in two buildings (§8.8). Weigh and record.
9. **During winter.** Check monthly for heat, damp smell, mould, insects (Vol02 Ch2). Retest a 100-seed sample in late winter and again four weeks before sowing.
10. **Before the next season.** Replace the oldest reserve with the freshest sound lot (Vol02 Ch2 §3.3 rule 5) and update the reserve table (§8.8).

## 8. Measurements and formulas, each with a worked example

### 8.1 How many parent plants: the inbreeding formula
A population kept by saving seed from Ne effective parent plants becomes more inbred each year by ΔF = 1 ÷ (2 Ne). After t years, F = 1 − (1 − 1/(2 Ne))^t. F is the probability that the two copies of a gene in a plant are copies of one ancestral gene. For a cross-pollinating crop, higher F means more of the "weak" recessive genes show up and vigour falls; for a self-pollinating crop F is already high (nearly 1 within a line) and the formula describes instead how fast *lines* are lost (§8.3).

Table 1. Inbreeding coefficient F after t years (script S1). Ne = effective number of parent plants.

| Ne | ΔF per year | F, 1 yr | F, 5 yr | F, 10 yr | F, 20 yr |
|---|---|---|---|---|---|
| 5 | 0.100 | 0.100 | 0.410 | 0.651 | 0.878 |
| 10 | 0.050 | 0.050 | 0.226 | 0.401 | 0.642 |
| 25 | 0.020 | 0.020 | 0.096 | 0.183 | 0.332 |
| 50 | 0.010 | 0.010 | 0.049 | 0.096 | 0.182 |
| 100 | 0.005 | 0.005 | 0.025 | 0.049 | 0.095 |
| 200 | 0.0025 | 0.0025 | 0.012 | 0.025 | 0.049 |
| 500 | 0.001 | 0.001 | 0.005 | 0.010 | 0.020 |

Worked example. A village keeps rye from 25 plants, with seed taken without regard to the plant, so Ne is about 25 (§8.2). ΔF = 1/50 = 0.020. After 10 years, F = 1 − 0.98^10 = 0.183. Reaching F = 0.10 takes 5.2 years (script S1: gens, Ne = 25). With Ne = 100 the same threshold takes 21 years.

Independent check (script S1e): a simulation of 4,000 one-gene populations of 10 plants, 5 years, gives a mean heterozygosity of 0.387 against the formula's 0.5 × (1 − 1/20)^5 = 0.387.

**Planning limit used here: F ≤ 0.10 over 10 years of saving.** That is an assumption chosen as a working limit; it is not a measured threshold for any crop (the size of inbreeding depression varies by species, and no source on it was read for this chapter). It requires ΔF ≤ 1 − 0.9^(1/10) = 0.01048, hence Ne ≥ 47.7 (script S2b).

Vol02 Ch1 §7.4 gives 20–30 plants for carrot, beet, onion and the cabbage family and 100+ (at least 50) for corn. Against the planning limit: with equal seed from each plant, 20–30 plants give Ne = 39–59 (§8.2) and F after 10 years 0.12–0.08: borderline at 20, adequate at 30. With ordinary uneven seed (Vk = 5, §8.2), they give Ne = 11–17 and F after 10 years 0.37–0.26: not adequate for a long programme. The Vol02 numbers are adequate if (and only if) seed is taken in equal shares; see C-A02-27.

### 8.2 Effective size: how the seed is taken matters
Ne is not the number of plants. It is smaller if some plants contribute more seed than others, or if one sex or pollen parent dominates.

(a) Variance of contribution. If each of N parents contributes a number of offspring with variance Vk (Vk = 2 is the baseline of random sampling; Vk = 0 means all equal), then Ne = (4N − 2) ÷ (Vk + 2). With equal seed from each plant (Vk = 0), Ne = 2N − 1. With random contributions (Vk = 2), Ne ≈ N − 0.5. With a few plants dominating (Vk = 10), Ne ≈ N/3.

(b) Unequal sexes (for crops with separate male and female plants, such as spinach, and for hand-pollination where one pollen donor is used). Ne = 4 Nm Nf ÷ (Nm + Nf). One male and 20 females give Ne = 3.8 (script S2a). Ten and ten give 20.

Table 2. Parent plants N needed for Ne ≥ 47.7 (script S2b, planning limit of §8.1).

| Seed contribution | Vk | N needed |
|---|---|---|
| Equal seed per plant | 0 | 25 |
| Random (baseline) | 2 | 49 |
| Uneven | 5 | 84 |
| Strongly uneven | 10 | 144 |

Worked example. 30 carrot plants flower. You take one handful of seed from the pile: the pile is dominated by 6 heavy-seeding plants (assume Vk = 10): Ne = (120 − 2)/12 = 9.8, and the planning limit is missed by a factor of five. If you instead strip an equal 10 g from each of the 30 plants, Ne = 2×30 − 1 = 59, comfortably above 47.7. The same plants, the same field, a 6-times difference. This is the single most useful rule of the chapter.

How to make shares equal: for each parent plant, bag its seed-bearing heads or umbels separately (or thresh each into its own cloth), then weigh 10 g (or count 20 seeds for large seeds) from each. Mix. For cereals, take a fixed number of heads (for example 3) from each marked plant.

### 8.3 Keeping rare variants (and lines)
A variant at frequency q in the population (for example 5 % of plants carry an early-ripening gene) survives one year of saving N parents with probability 1 − (1 − q)^(2N) (diploid sampling, no selection for or against). The parent number needed for chance P is N = ln(1 − P) ÷ (2 ln(1 − q)), rounded up.

Table 3. Parent plants needed to keep a variant of frequency q (script S3).

| q | N for 95 % | N for 99 % |
|---|---|---|
| 0.20 | 7 | 11 |
| 0.10 | 15 | 22 |
| 0.05 | 30 | 45 |
| 0.02 | 75 | 114 |
| 0.01 | 150 | 230 |
| 0.005 | 299 | 460 |

Worked example. A mixed spring wheat landrace has one line, an early line, making up 5 % of the field. Saving from 30 plants keeps it with probability at least 95 %; from 15 plants, 1 − 0.95^30 = 78.5 %. The early line may be the one that survives a short year (A02 crop calendar chapter), so it is worth keeping. For a self-pollinated crop the same formula applies to lines rather than genes: N is the number of plants or heads sampled and q is the fraction of the field the line occupies (the factor 2 reflecting two gametes per plant is replaced by 1 for pure lines, because each plant carries one line, so the N in the table must be about doubled: 59 plants for a 5 % line at 95 %, 299 for a 1 % line, from N = ln(1 − P) ÷ ln(1 − q)). That adjustment is the author's reasoning, not from a source.

### 8.4 Selection against diversity
Saving only the best fraction p of the plants raises the average of the next crop by R = i × h² × σ, where σ is the standard deviation of the trait, h² is the heritability (the share of variation passed on) and i = φ(z) ÷ p is the selection intensity for truncation selection of a normally distributed trait (z is the point cutting off the upper fraction p, φ the normal density).

Table 4. Grow 1,000 plants, save the best n, equal seed from each (Ne = 2n − 1), h² = 0.3 assumed (script S4).

| n saved | Fraction p | i | Ne | ΔF per year | Gain (sd per year) | Years to F = 0.10 |
|---|---|---|---|---|---|---|
| 500 | 0.50 | 0.80 | 999 | 0.05 % | 0.24 | 211 |
| 250 | 0.25 | 1.27 | 499 | 0.10 % | 0.38 | 105 |
| 100 | 0.10 | 1.75 | 199 | 0.25 % | 0.53 | 42 |
| 50 | 0.05 | 2.06 | 99 | 0.51 % | 0.62 | 21 |
| 20 | 0.02 | 2.42 | 39 | 1.28 % | 0.73 | 8.2 |
| 10 | 0.01 | 2.67 | 19 | 2.63 % | 0.80 | 4.0 |

Reading: moving from 100 saved plants to 10 saved plants raises the gain per year by only 1.5 times (0.53 to 0.80) but multiplies inbreeding by ten (0.25 % to 2.63 %). **Rule: save the best 5–10 % of at least 500 plants (25–50 parents), taking equal seed from each.** That keeps Ne ≥ 49 at moderate gain. The heritability of 0.3 is assumed, as is a normal trait; the formula says nothing about how the trait is measured, and a trait such as earliness (date of head emergence, recorded against a marker row) is far more heritable and measurable than yield per plant. The table gives the shape of the tradeoff, not predictions for any crop. For selfers the gain is from picking lines, and the same table applies to the number of lines kept.

### 8.5 Isolation and mixing

**8.5.1 What the published guides say.** The isolation distances recommended in the sources read for this chapter span a wide range and agree only on direction: Seed Savers Exchange reports ranges "from 10 feet for primarily self-pollinating grains, such as oats, to several miles for cross-pollinating crops, such as spinach", and notes there is "no guarantee that cross-pollination will be avoided even at the high end of the range" (source 2). Seeds of Diversity Canada's search excerpt gives about 12 m for field peas in commercial seed production (source 3; the page itself was not opened). Vol02 Ch1 §7.11 gives 3 m for peas, beans and lettuce, 400 m for squash and cucumber, 200–400 m for corn, 500 m for spinach and carrot, 1 km for beet. Table 5 gathers them.

Table 5. Isolation distances in the sources, with this chapter's planning figure.

| Crop group | Vol02 Ch1 §7.11 | Other source read | Planning figure here | Basis |
|---|---|---|---|---|
| Cereals (wheat, barley, oats) and flax | not listed | "10 ft" for oats (source 2) | 10 m between different varieties, with 2 m of bare or different crop between plots | assumption; outcrossing rate of local lines not known |
| Field pea | 3 m (peas, beans) | ~12 m, commercial seed (source 3, excerpt) | 12 m | the larger of the two figures |
| Faba bean | not listed | none read | 100 m or one variety only | insects cross it; not verified |
| Rye | not listed | none read | grow one rye variety only, or 1 km or more | wind-pollinated cross-pollinator; no source read for distance; unverified |
| Beet, chard | 1 km or barrier | spinach "several miles"; wind-pollinated beet isolation "often quite long" (source 2) | 1 km, one variety per year | follows Vol02; may be too short |
| Carrot, onion, brassicas, radish | 400–500 m | none read | 500 m or one variety per year | follows Vol02 |
| Squash, cucumber | 400 m or hand-pollination | 1/2 mile for squash (source 2) | 800 m or hand-pollinate (Vol02 Ch1 §7.6) | follows source 2 (larger) |
| Potato, garlic | none (clone) | none | none for crossing; disease isolation instead (§15) | clone |

All are conservative guides, none is field-verified here, and wild or feral relatives (wild carrot, wild oat, brassica weeds) can cross regardless of distance. Pollen travel depends on wind, insects, and the size of the neighbouring stand.

**8.5.2 Flowering-time isolation.** Varieties of the same crop that flower at different times do not exchange pollen. If two wheat varieties differ in flowering by 10 days, the overlap of their flowering windows (about 5–10 days for a cereal plot, an assumed range) is small or nil; check with your own record of head emergence dates (A02 crop calendar chapter). Use as an addition to distance, not a replacement.

**8.5.3 How fast off-types accumulate.** Let r be the fraction of seed set in a year that is crossed with a foreign variety (or is an off-type from mixing); let e be the fraction of off-types you remove each year by roguing (pulling them up before they flower, or leaving their heads out of the seed harvest). After one year the off-type fraction is x₁ = (x₀ + r(1 − x₀))(1 − e). With no roguing (e = 0), x_t = 1 − (1 − r)^t. With roguing, x tends to the steady state x* = r(1 − e) ÷ (1 − (1 − r)(1 − e)).

Table 6. Off-type fraction (script S5). r is the yearly crossing or mixing fraction.

| r | e | Year 1 | Year 5 | Year 10 | Long-run |
|---|---|---|---|---|---|
| 0.5 % | 0 | 0.50 % | 2.48 % | 4.89 % | rises to 100 % |
| 0.5 % | 0.5 | 0.25 % | 0.48 % | 0.50 % | 0.50 % |
| 0.5 % | 0.9 | 0.05 % | 0.06 % | 0.06 % | 0.06 % |
| 2 % | 0 | 2.00 % | 9.61 % | 18.29 % | rises to 100 % |
| 2 % | 0.5 | 1.00 % | 1.91 % | 1.96 % | 1.96 % |
| 2 % | 0.9 | 0.20 % | 0.22 % | 0.22 % | 0.22 % |

Worked example. A barley variety crosses or is mixed at 2 % a year. With no roguing, after ten years 18.3 % of seed is off-type. With a roguing efficiency of 0.9 (you remove nine in ten off-types each year, by walking the plot at head emergence and pulling off-coloured or off-height plants), the long-run off-type fraction is 0.22 %. Roguing, not isolation, holds lines of selfing crops true; r is not known for local lines, and e is assumed.

**8.5.4 Mechanical mixing at threshing and storage.** Residue of m kg of an earlier lot left on the floor, flail, sieve or sack mixes into the next lot of M kg at m ÷ (M + m). One kilogram into 50 kg gives 1.96 %, into 200 kg gives 0.50 %; 0.2 kg into 50 kg gives 0.40 % (script S5). **Sweep the floor, brush the sieves, shake out and turn the sacks, and thresh the seed plot first, before any other lot of the same crop.** Never thresh two varieties of the same species on the same day on the same sheet without clearing it.

### 8.6 How long seed lives: the viability equation
Seed lots lose viability as a population: individual seeds die at different times, scattered about a mean in a bell-shaped pattern. Ellis and Roberts (1980) expressed this as v = Ki − p ÷ σ, where v is the viability in probit units (probit 0 is 50 %, 1.036 is 85 %, 2.326 is 99 %), Ki is the initial viability of the lot in probits, p is the days in store and σ is the standard deviation (in days) of the time to death of the individual seeds. The storage environment sets σ through log₁₀ σ = KE − CW × log₁₀ m − CH × t − CQ × t², where m is the seed moisture (percent of fresh weight) and t the temperature (°C), and KE, CW, CH, CQ are constants for the species (source 1).

Constants used here, wheat only (source 1, secondary compilation; the primary is Hong, Linington and Ellis 1996, not opened):
- Set A (Triticum aestivum, Ellis et al. 2007): KE 9.04, CW 5.18, CH 0.0351, CQ 0.000475.
- Set B (Triticum aestivum, Ellis et al. 1990, single-temperature experiment, universal temperature coefficients): KE 9.42, CW 5.86, CH 0.0329, CQ 0.000478.
Constants for barley, oats, field pea and flax exist in the literature but were not read; do not borrow wheat's for those crops except as a rough guide.

Time from an initial 99 % (Ki = 2.326) to a target viability v_end: days = (Ki − probit(v_end)) × σ.

Worked example. Wheat B, 12 % moisture, 20 °C: log₁₀ σ = 9.42 − 5.86 × log₁₀ 12 − 0.0329 × 20 − 0.000478 × 400 = 9.42 − 6.3240 − 0.658 − 0.1912 = 2.2468, so σ = 176.5 days. The time to fall from 99 % to 85 % is (2.326 − 1.036) × 176.5 = 228 days: 0.6 years. With set A, σ = 361 days and 466 days (1.3 years). The two sets differ by a factor of 1.7 to 2.8 across the grid; read them as a range (script S6g, ratio min 1.72, max 2.75).

Table 7. Years from 99 % to 85 % germination, wheat, both constant sets (script S6). Sets given as A / B.

| Moisture | −18 °C | 0 °C | 10 °C | 20 °C | 30 °C |
|---|---|---|---|---|---|
| 10 % | 76.9 / 35.1 | 25.6 / 12.8 | 10.2 / 5.4 | 3.3 / 1.8 | 0.8 / 0.5 |
| 12 % | 29.9 / 12.1 | 9.9 / 4.4 | 4.0 / 1.8 | 1.3 / 0.6 | 0.3 / 0.2 |
| 14 % | 13.5 / 4.9 | 4.5 / 1.8 | 1.8 / 0.7 | 0.6 / 0.3 | 0.1 / 0.1 |
| 16 % | 6.7 / 2.2 | 2.2 / 0.8 | 0.9 / 0.3 | 0.3 / 0.1 | 0.1 / 0.0 |

Table 8. Practical stores, wheat, years from 99 % to 85 % / 99 % to 50 % (script S6).

| Store | Set A | Set B |
|---|---|---|
| Heated house, 14 % grain, 20 °C | 0.6 / 1.0 | 0.3 / 0.5 |
| Heated house, 12 % grain, 20 °C | 1.3 / 2.3 | 0.6 / 1.1 |
| Cool dry cellar, 12 %, 5 °C | 6.5 / 11.7 | 2.9 / 5.3 |
| Cool dry cellar, 14 %, 5 °C | 2.9 / 5.2 | 1.2 / 2.1 |
| Sealed dry jar, 10 %, 5 °C | 16.6 / 30.0 | 8.5 / 15.4 |
| Unheated shed at 0 °C mean, 14 % | 4.5 / 8.1 | 1.8 / 3.2 |
| Freezer, 12 % sealed, −18 °C | 29.9 / 53.9 | 12.1 / 21.7 |

Reading. (i) The choice of store dominates the choice of year: the same 12 % wheat holds 85 % for 0.6–1.3 years in a warm house and for 3–6 years in a cool cellar. (ii) Vol02 Ch2 states cereal seed viability "~3–5 years (declining)" for a cool, dry, sealed store; the equation agrees only for a cool dry store (12 %, 5 °C: 2.9–6.5 years to 85 %) and not for a house. State the store with the figure (C-A02-26). (iii) The "1 % drier or 5 °C cooler doubles life" rule in Vol02 Ch1 §7.8 is optimistic: a one-point drop from 12 % to 11 % lengthens life by (12/11)^CW = 1.57 (set A) to 1.67 (set B), and 10 °C → 5 °C by 1.63 and 1.59; doubling at 12 % needs a 1.3–1.5 point fall (script S6; C-A02-25). The rule of thumb is a fair first guide but it overstates the gain by about 20–30 % (2.0 against 1.57–1.67). (iv) Validity: the log-moisture rule holds only down to about 9–10 % moisture; below that more drying gives no more life; at the high end 16 % and above carries heating and mould risks the equation does not model. (v) Seed with Ki below 99 % loses time: lower the starting probit and the lot reaches the target sooner; fresh seed with 95 % germination starts at Ki = 1.645, only 0.6 probit above the 85 % mark, so it has about half the margin in Table 7 (column read as (1.645 − 1.036)/(2.326 − 1.036) = 0.47 of the figures shown).

### 8.7 Germination test: how much to believe it
Let k of n seeds germinate. A 95 % interval for the true germination (Wilson, which behaves well near 0 % and 100 %) is p̃ ± z√(p(1 − p)/n + z²/4n²) ÷ (1 + z²/n), with p̃ = (p + z²/2n)/(1 + z²/n) and z = 1.96.

Table 9. 95 % interval for 90 % observed germination (script S7).

| Seeds tested | Count | Interval | Half-width |
|---|---|---|---|
| 20 | 18 | 69.9–97.2 | 13.7 |
| 50 | 45 | 78.6–95.7 | 8.5 |
| 100 | 90 | 82.6–94.5 | 6.0 |
| 200 | 180 | 85.1–93.4 | 4.2 |
| 400 | 360 | 86.7–92.6 | 3.0 |

Sample size for a half-width of ±5 points at about 90 %: n = 1.96² × 0.9 × 0.1 ÷ 0.05² = 139. At about 95 %: 73. For ±3 points at 90 %: 385. One 100-seed test (ten rows of ten) is the working standard; repeat it from a different part of the lot if the result is near a decision line.

Worked decision rule: sow normally above 90 %, test again if between 80 % and 90 %, and below 80 % use the measured germination in the rate formula (A02 seed-rate chapter §8.1). How good is "retest if the 100-seed count is 88 or less"? A test of 100 seeds from a lot with true germination 95 % reads 88 or less 0.4 % of the time (false alarm); 92 % true, 10 %; 90 % true, 30 %; 85 % true, 84 %; 80 % true, 99 %; 70 % true, 100 % (script S7). A lot that has dropped from 95 % to 85 % is caught five times out of six by one test; a lot at 90 % is a coin toss, which is why the rule is "if between 80 and 90, test again."

Not modelled: test conditions affect the reading (temperature, moisture, dormancy in fresh cereals; Vol02 Ch1 §7.5 gives the method). A germination test measures seeds that sprout under ideal conditions; field emergence is lower (A02 seed-rate chapter: use survival 0.80–0.90 times germination).

### 8.8 How large a reserve
**Share of the harvest.** One sowing is 1/m of one harvest at m-fold yield. A reserve of j sowings costs j/m of a harvest: at m = 8, 12.5 % per year held, 25 % for two, 37.5 % for three (script S8). At 6-fold, 16.7 %, 33 %, 50 %. This is on top of the seed for the next crop (Vol02 Ch2 §3.3: cereals about 20 % of harvest with a 5-fold crop; 1/8 = 12.5 % at 8-fold).

**How often a run of failed seasons happens.** If each season independently fails (no crop of seed worth keeping) with probability q, the chance in Y years of at least one run of j or more failed seasons in a row is computed by a small state machine (script S8; checked by a 200,000-run Monte Carlo agreeing to 1 percentage point).

Table 10. Chance, over 20 years, of at least one run of j failed seasons in a row.

| q (failure chance per season) | j = 1 | j = 2 | j = 3 |
|---|---|---|---|
| 0.03 | 45.6 % | 1.7 % | 0.0 % |
| 0.10 | 87.8 % | 16.1 % | 1.6 % |
| 0.21 | 99.1 % | 52.0 % | 12.8 % |

The values q = 0.03 and q = 0.21 come from the A02 crop-calendar chapter (chance that nothing matures: 3 % with barley mixed with wheat on two lots, 21 % for wheat alone in the anchored case). They are properties of the illustrative simulated climate there, not measured; treat Table 10 as a lookup for the arithmetic, not a forecast. Vol02 Ch2 §2.3 plans one poor year in five (q = 0.20 for "poor", which is not the same as total failure).

Reading. A reserve of j sowings saves the seed line through a run of up to j total failures, provided the seed is still alive when you need it. A reserve of j sowings is overrun only by a run of j + 1 failures: the failed season itself used normal stock, and each following season draws one reserve sowing. So read Table 10 one column to the right: with q = 0.10, one reserve sowing is overrun (two failures in a row) in 16 % of 20-year spans, two sowings (three in a row) in 1.6 %, three sowings (four in a row) in 0.15 %. With q = 0.21 the figures are 52 %, 13 % and 2.6 %. With q = 0.03, one reserve sowing is overrun in 1.7 % and two in 0.05 % (script S8b).

**Reserve must survive the wait.** To use a reserve of j sowings, its seed must still reach acceptable germination after up to j + 1 years. From Table 8: a warm house (0.3–1.3 years) cannot hold even a one-year reserve; a cool dry cellar at 12 % holds a two-year reserve by both sets (2.9 years minimum); a sealed 10 % jar at 5 °C holds five years by both sets (8.5 years minimum); a freezer holds five. **State the store with the number of years of reserve; a large reserve in a poor store is a smaller reserve than it looks.**

**Two sites.** Keep at least a full sowing of each important crop in a different building (Vol02 Ch2 §3.3 rule 2). One fire, flood or rodent infestation otherwise takes the entire reserve. Seed volumes: at 100 kg/ha, a 0.8 ha sowing is 80 kg (A02 seed-rate chapter example); two sites, two reserve years: 320 kg stored. Check that the store can hold it (A02 storage chapter, bin sizing).

**Seed is not food.** The reserve is protected by a rule fixed in advance by the community (Vol02 Ch2 §3.3 rule 3; Vol08). The arithmetic of §8.8 shows what the rule protects: a two-year reserve at 8-fold is 25 % of one harvest; eaten once it feeds a village for roughly a quarter of a year (if one harvest is one year's food) and leaves nothing to sow after the next failed season.

### 8.9 Multiplying a small founder lot
If a lot of M kg with germination g is sown at the standard rate R kg/ha (A02 seed-rate chapter) scaled by (reference germination g_ref ÷ g) for a weak lot (capped at 3×), the area sown is a = M ÷ (R × g_ref/g), and the harvest is a × (m × R), where m is the fold (harvest in kilograms per kilogram sown at the standard rate; here m = 8 and R = 100 kg/ha, giving an assumed yield of 800 kg/ha). A fraction f of each harvest may be held back as reserve (not sown).

Table 11. Years until the area sown reaches 10 ha (script S9; assumes no failed season and no limit on sowing capacity).

| Founder lot | Germination | 5-fold, keep 20 % | 8-fold, keep 20 % | 8-fold, keep 0 | 12-fold, keep 20 % |
|---|---|---|---|---|---|
| 0.5 kg | 95 % | 7 | 6 | 5 | 5 |
| 0.5 kg | 40 % | 8 | 6 | 6 | 5 |
| 2 kg | 95 % | 6 | 5 | 4 | 4 |
| 10 kg | 95 % | 5 | 4 | 4 | 4 |

Worked example. 0.5 kg of wheat at 95 % germination, 8-fold, no reserve held, sown whole each year: year 1, 0.005 ha (50 m²), harvest 4 kg; year 2, 0.04 ha, 32 kg; year 3, 0.32 ha, 256 kg; year 4, 2.56 ha, 2,048 kg; year 5, 20.5 ha, 16,384 kg. If instead the lot germinates at 40 %, it is sown at 95/40 = 2.375 times the rate, so year 1 covers 0.0021 ha and returns 1.68 kg (script S9b2), and 10 ha is reached in year 6 rather than year 5 (Table 11), because the 2.4-fold penalty in year 1 is less than one year's multiplication (log base 8 of 2.4 is 0.42).

Limits of the model: it is a simple exponential. Real limits are area (A02 draft power and ploughing: sowing capacity per day), the reserve held, failed seasons (Table 10), disease building up in a crop grown at high density from one seed lot, and the labour to thresh and clean small lots without mixing (§8.5.4). The fold of 8 is the A02 seed-rate chapter's illustration, not a measured local yield; thin sowing of a small lot may give a higher fold per kg because plants tiller and branch more, but no data were read for this. Do not eat the founder harvest in years 1–3.

## 9. Resource use
Time: marking parents, equal sampling, cleaning, testing and labelling take about one to two person-days per crop per year for a household-scale plot (assumed; no timed trial). The germination test uses 100 seeds and a small dish, no fuel. Equal sampling of 50 plants takes about 30 minutes with a spoon. Drying seed needs warm dry air for 2–7 days. Storage space: the reserve of §8.8. Cost of reserve: j/m of one harvest per year, plus the space for the second site.

## 10. Environmental limits
- **Frost in the store.** Dry seed (10–12 %) is expected to tolerate freezing; damp seed can be damaged by freezing (threshold not verified here). Seeds from a wet autumn must be dried before the first hard frost (A02 harvest and storage chapters). Prairie winter air can fall below −30 °C in an unheated shed, outside the −18 °C column; the equation was fitted at warmer temperatures and is extrapolated there, so the cold columns are indicative only, and apply to dry seed.
- **Thaws and condensation.** A cold container opened in a warm damp room collects moisture. Open it in the cold or let it warm sealed.
- **Wet harvests.** Seed from a wet harvest has higher moisture and lower initial viability (Ki below 99 %). For a lot that starts at 95 % rather than 99 %, multiply the Table 7 times by about 0.47 (§8.6 (v)).
- **Wild relatives.** Near wild oat, wild carrot, brassica weeds and wild or escaped rye, crossing and contamination are possible at any distance (Table 5 note).
- **Flowering weather.** Cold, wet or hot windless days at flowering reduce seed set and shift pollen movement; no figures for either were read.

## 11. Inspection and tests
1. **Parent count.** Count the marked parents before harvest and again before threshing: ≥ 25 for outcrossers with equal sampling, ≥ 50 otherwise (§8.2); ≥ 60 heads or plants for selfers (§8.3).
2. **Equal share check.** Weigh the contribution of five random parents; if the heaviest is more than twice the lightest, redo the sampling.
3. **Cleanliness.** Look for ergot, smut balls, weed seed, off-coloured grain; discard.
4. **Dryness.** Snap or hammer test (Vol02 Ch1 §7.7); weighed handful before and after a week in dry warm air; moisture oven method if available (A02 storage chapter; unverified).
5. **Germination.** 100-seed test (§8.7). Record k of 100.
6. **Off-type walk.** At head emergence and again just before harvest, walk every row; record the off-types removed per 100 m (an estimate of r × e logic of §8.5.3).
7. **Store inspection monthly.** Temperature, damp smell, mould, insects (Vol02 Ch2). Record a thermometer reading where seed is kept.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Check | Fix | Stop condition |
|---|---|---|---|---|
| Crop of an outcrosser less vigorous, smaller, patchy over 3–6 years | Too few parents or unequal seed (§8.1–8.2); Ne below 25 | Count parents; check who contributed seed | Next year use ≥ 25 equal-share parents; add seed from another stand if any exists | If vigour keeps falling after Ne ≥ 50 for 2 years, suspect disease or soil (A02 soil chapters, planned) |
| Barley or wheat plot shows off-types in rising numbers | Mixing at threshing (§8.5.4) or crossing (§8.5.3) | Compare with Table 6; check floor, sacks | Clean-down; rogue before heading; thresh seed plot first | If off-types exceed 5 % in a lot, re-select from the cleanest plot only |
| Germination was 95 % in autumn, 70 % in spring | Warm or damp store (Table 8); sample error (Table 9) | Temperature log; retest with 100 | Move to cooler, drier store; sow thicker (A02 seed-rate chapter) | If below 50 %, sow on a small plot as seed-increase only (§8.9) |
| Seed hot, smells sour, mould | Seed stored damp (A02 storage chapter: heat of respiration) | Hand in grain; smell | Spread and dry; discard mouldy kernels; do not feed or eat mouldy grain without checking Vol02 Ch2 and the A02 storage chapter | If hot and mouldy through the lot, discard it (§15) |
| Reserve lost to fire, flood or rodents | One store | Whether second site exists | Second site (§8.8) | Replace from the reserve at the other site |
| Variety lost | Label lost, lots mixed | Labels inside and out | Re-label with pencil; remove unlabelled lots from the reserve | Treat unlabelled lots as unknown: grow out on a small plot first |
| Purple-black grain bodies in rye or wheat heads (ergot) | Ergot fungus | Hand-pick; see §15 | Remove; do not use for food or feed; sow only clean seed | Never feed or eat ergot-bearing grain |
| Seedlings poor despite good test | Germinated in lab, died in the field | Seedbed, depth, frost, seed treatment (A02 seed-rate chapter) | Do not assume the lot is bad; test again, sow later | If a second sowing also fails, check for soil or seed-borne disease (§15) |
| Crop fails two years in a row | Run of poor seasons (Table 10) or disease building up | Compare with weather log and neighbours | Use reserve; spread lots across crops and dates (A02 crop calendar) | If no reserve, switch to the fastest crop (barley) and sow thick |

## 13. Record sheet (paper)
Seed lot ID; crop and variety; field of origin; year; number of parent plants marked and number actually used; method of equal sampling (g or count per plant); isolation (distance, timing, bagging) and what grows within that distance; off-types removed (number per 100 m, date); harvest date; cleaning done; moisture or dryness test (method, result); germination (k of 100, date, temperature, dish); store (building, container, temperature); weight in each store; reserve in years; date of retest and result; sown date and area; stand count; fate of the lot.
Multi-year table: year, lot, parents, equal sampling (y/n), germination autumn, germination spring, store, reserve years held, season outcome. After 5 years this table is your own replacement for Tables 8 and 10.

## 14. Maintenance
Retest every reserve lot each autumn and again four weeks before sowing; replace the oldest lot with the freshest sound seed each year (Vol02 Ch2 §3.3 rule 5); inspect containers monthly; dry out and clean containers each year (mould and insects in old residue); re-label lots; keep two copies of the log in different places; wash the seed-room floor and sieves before each lot. Rotate the second site's lots at the same time as the first.

## 15. Risks and hazards
- **Ergot.** Hard dark purple-black bodies in rye (also wheat, barley) heads are fungus sclerotia containing toxic alkaloids. Do not eat, feed or mill them. Pick out by hand; they are removed in cleaning but a few can survive; the usual extra step is gravity or brine separation, but the brine concentration was not verified here, so follow Vol02 Ch2 and ask a specialist before relying on it. Seed lots that contain ergot should not be saved.
- **Moulds and mycotoxins.** Damp or mouldy grain can carry toxins that do not die in cooking. Do not eat or feed mouldy lots; seed use does not make them safe (A02 storage chapter).
- **Seed-borne disease.** Several cereal diseases (smuts, bunts, ergot) and vegetable diseases (Vol02 Ch1 §7.1: bean anthracnose, tomato canker) travel in seed. Do not save seed from sick plants (Vol02 Ch1 §7.1). Hot-water or other seed treatments are specialist and hazard-prone: none is given here, and none is verified.
- **Chemically treated seed (found seed).** Seed found in old stores may be dyed or treated with fungicide or insecticide (Vol02 Ch2 addendum on old-bin seed caution). Treated seed is not food or feed; wash hands after handling; keep from children and animals.
- **Dust.** Threshing and winnowing raise grain dust, with fungal spores. A damp cloth over the nose and mouth reduces exposure. Do not use open flame near dust.
- **Rodents and children.** A seed store is food to rats and, if treated seed is present, a poison to a child. Latch it.
- **Cold-store hazards.** Sealed cold stores can be low in oxygen if they contain fermenting material; do not seal a person in.
- **Social hazard.** A seed reserve in a hungry winter is the most likely thing in a community to be taken; the rule protecting it (§8.8) should be fixed in advance, with a named steward and a second site.

## 16. Cross-references
- A02 seed-rate and sower calibration: rates, germination test (§8.5 there), two-reserve arithmetic (§8.x there), multiplication.
- A02 grain and root storage: moisture, drying, bins, respiration heat, root-seed storage for biennials, freeze buffer.
- A02 cold-climate crop calendar: flowering dates, frost odds, q values used in Table 10, variety strips.
- A02 harvest, threshing and winnowing: threshing sequence, sieves, winnowing air window, ergot and weed seed removal.
- A02 draft power and ploughing: sowing capacity for §8.9.
- Vol02 Ch1 §7 (seed saving, parent numbers, germination, storage, isolation table); Vol02 Ch2 §3 (seed supply, two reserves, cleaning, viability table) and §2.3 (failure margin).
- Vol08 (governance of the seed reserve rule). D06 Ch1 (seed moisture, longevity, germination error and regeneration population size) was cited by the A02 seed-rate chapter from its title only; its numbers have not been compared with this chapter.
- B03 (cold-climate dryland crops): variety choice and seed.
- A10 Ch1 (calendar deadlines, ration, reserve rule) uses the "do not eat the seed" rule.

## 17. Corrections and flags raised by this chapter (also in registers/CORRECTION-REGISTER.md)
- **C-A02-25.** Vol02 Ch1 §7.8: "every ~5 °C cooler or 1 % drier roughly doubles storage life [approximate]". The viability equation with wheat constants (two published sets) gives a factor of 1.57–1.67 for one point of moisture near 12 % and 1.59–1.63 for 10 °C → 5 °C; doubling needs a fall of 1.3–1.5 moisture points at 12 %. Keep the original; additive note: the rule is a fair first guide but overstates the gain by about 20–30 % (Tier 1, calculation-checked, constants from a secondary compilation).
- **C-A02-26.** Vol02 Ch2 (storage table): cereal seed viability "~3–5 years (declining)". The equation agrees only for a cool dry store (12 %, 5 °C: 2.9–6.5 years to 85 %); in a heated house at 12 % it is 0.6–1.3 years, at 14 % 0.3–0.6 years. Add the store conditions beside the figure (Tier 1).
- **C-A02-27.** Vol02 Ch1 §7.4 "20–30 plants" for biennial outcrossers. Adequate for F ≤ 0.10 over 10 years only if equal seed is taken from each plant (Ne = 39–59); with uneven seed (Vk = 5) Ne is 11–17 and F10 is 0.26–0.37. Add the equal-seed rule beside the table (Tier 1). The F ≤ 0.10 limit is an assumption of this chapter.
- **C-A02-28.** Vol02 Ch1 §7.11: isolation table lists no cereals, rye, field pea or faba. Add the rows of Table 5 here as unverified planning figures, with rye and faba marked "no source read" (Tier 1 additive note; Tier 2 values need a primary source via X4).
- **C-A02-29.** Vol02 Ch1 §7.5 (10 or 20 seeds in a germination test; 80 % or more sow normally): a 20-seed result of 16/20 is consistent with true germination of about 58–92 % (Wilson, 58.4–91.9); use 100 seeds. The A02 seed-rate chapter already says this; added here with the interval table (Tier 1, calculation-checked).

## 18. Illustrations
- A02-P15: Inbreeding coefficient F against years of saving for Ne = 5, 10, 25, 50, 100, 200, with the F = 0.10 planning line (development/illustrations/A02/A02-P15-inbreeding-vs-years-of-saving-and-effective-size-20261204T011109Z.svg).
- A02-P16: Years a wheat lot stays above 85 % germination against moisture for −18, 0, 10 and 20 °C, both constant sets (development/illustrations/A02/A02-P16-wheat-seed-life-vs-moisture-and-temperature-20261204T011109Z.svg).
Both are monochrome, generated by review/calc/a02_seed_saving_make_figures.py, rendered and viewed (P15 label placement and P16 footnote clipping fixed after first render). Drawings still needed: marked parent plants and equal-sample spoon; threshing-floor clean-down sequence; seed store with two sites; ten-by-ten germination tray with a bad-corner example.

## 19. Sources
1. R. H. Ellis and E. H. Roberts, "Improved equations for the prediction of seed longevity", Annals of Botany 45: 13–30 (1980) — the equation form. Form read from the ISTA 2023 presentation by F. R. Hay and K. J. Bradford (seedtest.org PDF; the equation itself was garbled in the text extract, so the form was taken from the standard statement (author's knowledge, matching the labelled terms m, t, KE, CW, CH, CQ, Ki in the slide)); constants from the "viabilityconstants" dataset, aravind-j.github.io/viabilitymetrics (compiled primarily from Hong, Linington and Ellis 1996), wheat entries Ellis et al. 2007 and Ellis et al. 1990. Read 2026-12-04. The primary papers and the compendium were not opened. Barley, oat, pea and flax constants were not read.
2. Seed Savers Exchange, "Isolation Methods", https://seedsavers.org/learn/isolation-methods/ (page read 2026-12-04): the ranges quoted in §8.5.1; the linked PDF table was not opened.
3. Seeds of Diversity Canada, "Keeping Varieties Isolated", https://seeds.ca/d/?t=0ff47f4500001534 — search-result excerpt only (peas about 12 m for commercial seed production); the page was not opened.
4. Population-genetic formulas (ΔF = 1/2Ne; Ne with unequal sex ratio; Ne = (4N − 2)/(Vk + 2); allele survival 1 − (1 − q)^2N; selection intensity i = φ(z)/p; R = i h² σ; Wilson interval): standard textbook results (Falconer and Mackay; Crow and Kimura), written from the author's knowledge, not re-read in this run. Checked by identity, by simulation (heterozygosity decline, script S1e), by Monte Carlo (run probabilities, script S8a) and by hand values.
5. Vol02 Ch1 §7, Vol02 Ch2 §2.3, §3 (manuscripts/C02/ in the starter archive; the unedited originals), and the Vol02 Ch1 pass-3 addendum (rare-variety rule).
6. A02 chapters listed in §16 and their scripts.
7. Own calculations: review/calc/a02_seed_saving_checks.py (57 assertions), output review/calc/a02_seed_saving_checks.out.txt, figure data review/calc/a02_seed_saving_fig_data.json, figures review/calc/a02_seed_saving_make_figures.py.

## 20. Verification status
**Draft.** **Calculation-checked by the author only** (57 assertions; each table value is from the script output; several checked by an independent method: Wright–Fisher simulation, Monte Carlo of failure runs, normal approximation to a binomial; the viability hand value for wheat B at 12 %, 20 °C computed by hand and matched; the script was run several times because five of my own expected values were wrong at first and were corrected after recomputation by hand — these were errors in the checks, not in the formulas; one logic error in the bulking model (a weak lot was credited with the harvest of a strong one) was found and fixed). **Source-supported** only for: the wheat viability constants (secondary compilation, not the primary paper), the isolation ranges quoted from Seed Savers Exchange (one page) and an excerpt from Seeds of Diversity Canada. **Not verified:** the equation form (taken from knowledge and the slide labels); barley, oat, pea, flax constants; outcrossing rates of cereals and peas; isolation distances for rye and faba bean; the F ≤ 0.10 limit and any inbreeding-depression figure; heritability 0.3; the fold of 8 and the seed rate; the roguing efficiency and crossing rates in Table 6 (inputs, not measurements); the 2 % mass-loss dryness test; drying-temperature limit; the factor-of-two adjustment for selfers in §8.3 (own reasoning); the failure probabilities (from an illustrative simulated climate in the crop-calendar chapter); labour times; every safety statement on ergot, mycotoxin and treated seed beyond what Vol02 already says. **No physical testing, no field trial, no germination trial, no second-person re-run of the script, no review by a plant breeder, seed analyst, mycologist or agronomist.** Original manuscripts untouched. Nothing published.
