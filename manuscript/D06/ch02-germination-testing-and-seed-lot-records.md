# D06 Chapter 2: Germination testing and seed lot records

Volume D06, Advanced agriculture, genetics and seed preservation. Chapter status: complete draft, written 2026-12-04 by the D06 writer run. Not reviewed by a seed analyst. Not field tested. No seed was germinated in writing it. Arithmetic re-run in code: `manuscript/D06/calc/ch02_calc.py`, output `ch02_calc.out.txt`. Numbers marked `[UNVERIFIED]` are listed in section 18.

This chapter rebuilds section 10 and 13 of `development/D06/D06-ch1-20261204T080000Z-seed-moisture-longevity-and-regeneration-size.md` (the germination test, its error bar and the sowing plan) with the Wilson interval of `development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md` section 8.7 (cited by that library volume, since A02 has no manuscript plan), and the germination quick-reference of the central Alberta library, Vol 2 Ch 1 section 3.6 and section 7.5 (`central-alberta-library/v02-c01-gardening-seeds.md`). The seed-rate calibration of a sower is in A02 (Vol 2 Ch 2) and is cited, not repeated.

Region: central Alberta baseline (about 53 degrees N). Soil, air and room temperatures used for tests are given as ranges, then as the method to find them for another place.

## Purpose and when to use this chapter

A seed lot that looks sound may be dead. A germination test tells you what fraction of seed will make a normal seedling, with an honest error bar. Do it before you plant an important lot, before you decide how much to sow, before you swap or share seed, and on a schedule while the seed is in store. A decision made on a bad germination figure wastes a season; a decision to eat the reserve because "it looks old" can lose a variety.

If you only have an hour, do section 7 (the 100-seed rag-doll or tray test) and section 9 (the sowing arithmetic).

## 1. Safety warnings first

1. **Test seed is not food.** Do not eat, feed or sow-for-food seed that has sat damp for days in a warm tray. Moulds grow in the test and so do bacteria; discard all test material in a bin you can burn or bury away from water.
2. **Treated or dyed seed.** If a lot is pink, blue, green or orange, assume it carries a fungicide or insecticide and handle with gloves; do not eat it (D02, C11). Do not rub the tray with the hand and then the face.
3. **Ergot, smut and bunt.** Black, dusty or purple bodies in cereal samples are signs of disease or toxin (ch 1, warning 2). Do not breathe the dust of smut balls. Wear a cloth over mouth and nose and test only a washed or cleaned sample.
4. **Damp-cloth moulds and allergies.** A mouldy tray can set off asthma or an allergic reaction. Work in a ventilated place, wash hands, and keep trays out of sleeping rooms.
5. **Heat sources.** If a tray is warmed on a stove-top, a fire, or near a lamp, do not leave an unattended flame, and keep cloth away from heat. Carbon monoxide from closed stoves is a risk in a closed room (A01).
6. **Chemical stimulants.** Do not use household bleach, fuel, fertiliser or salt on test seed to "help" it. Any chemical dip used to break dormancy must be named, measured and recorded, and only if it is in a published method you can cite [none given here].
7. **Never destroy the last of a lot to test it.** If the lot is smaller than the test needs (section 5), do not test it; grow it out instead, with a larger area sown (ch 3, section 12).

## 2. Prerequisites and cross-references

- Ch 1 of this volume: how seed is dried and sealed. A test of a wet or heat-damaged lot is not a test of the lot as it will keep.
- A balance that reads to 0.1 g for counting by weight (section 5.3), or fingers and patience to count seeds.
- Plain arithmetic: percentages, square roots in section 6.
- Ch 3 (saving seed): how a lot was grown, which tells you what kind of seed it is.
- A07 ch 1 and ch 4 for measurement and units; A07 ch 2 for statistics if you want the reasoning behind section 6.
- Soil temperature and spring timing: B03 (prairie) and B02 (boreal) volumes; Vol 2 Ch 1 section 1 (the central Alberta season).

## 3. What a germination test measures

A germination test measures how many seeds make a **normal seedling** under ideal conditions: warm enough, damp but not wet, with air. It does not measure field emergence, which is lower, because soil is colder, wetter or harder than a tray. It does not measure vigour: a seed can germinate in a tray and still fail in a cold spring. And it does not measure whether the seedling will grow into a healthy plant.

Three words are used the same way through the volume.
- **Germination (g):** normal seedlings divided by seeds put to test.
- **Field emergence (e):** seedlings that reach the surface in the field divided by seeds sown, as a fraction of germination: use 0.80 to 0.90 of germination for a fair seedbed and less for a poor one (A02, Vol 2 Ch 2 seed-rate) [region-specific; measure on your own field].
- **Viability:** seeds that are alive, which may exceed germination if some are dormant.

**Normal seedling.** A strong root, a strong shoot, and (for grasses and cereals) a sound first leaf; for beans and peas, two sound seed leaves attached, a sturdy stem and a root. **Abnormal:** no root, no shoot, a shoot stunted or twisted, rotted, or a root that comes out and stops. Count only normals toward germination. Record abnormals, dead and mouldy separately.

**Hard seed and dormancy.** Some seed is alive but will not sprout because of a hard coat (many clovers and legumes, some tree and flower seed) or because it needs cold, light or time after harvest. Fresh cereals may be dormant for some weeks after harvest. A dead-looking tray can still hide living seed. If a lot germinates poorly, check for hard seed (a seed still firm and plump at the end of the test) and see section 8 for how to deal with it.

## 4. Conditions for the test

**Warmth.** Many crops germinate well near 20 to 25 degrees C; cool-season crops (lettuce, spinach, peas, brassicas, cereals such as wheat, barley and oats) do well at 15 to 20 degrees C; warm-season crops (beans, corn, squash, cucumbers, tomatoes, peppers) need 20 to 28 degrees C [typical ranges, UNVERIFIED for each species]. Lettuce and spinach seed can fail above about 25 to 30 degrees C and sprout again when cooled (Vol 2 Ch 1 section 3.6).

**Water.** The cloth or paper must be damp, not dripping. Squeeze a handful of the damp cloth: no drops should run out. Seed in standing water drowns.

**Air and light.** The container must be covered but not airtight; open a corner each day. Most vegetable seed needs no light; a few, such as lettuce, germinate better with some light [UNVERIFIED].

**Time.** Most crop seed shows its first count in 3 to 7 days, and a final count in 7 to 14 days. Beans and cereals often 4 to 7 days; carrots, parsnips and onions are slow and may need up to 14 days or more; peppers longer [all UNVERIFIED]. Fix the final count day for the species, and record it.

Table 4.1 is the starting list used for planning, taken from Vol 2 Ch 1 section 3.6 and section 7.5 of the library with the unverified ranges marked. **Each cell marked [UNVERIFIED] is a planning guide; replace it with your own record.**

| Crop group | Test temperature | First count | Final count | Note |
|---|---|---|---|---|
| Wheat, barley, oats, rye | 15 to 20 C | 4 to 5 days | 7 to 10 days | fresh seed may be dormant for weeks; chill damp seed for a few days if so [UNVERIFIED] |
| Peas, beans | 18 to 24 C | 4 to 5 days | 7 to 8 days | discard swollen soft seed that rots |
| Lettuce, spinach | 15 to 20 C | 3 to 4 days | 7 to 10 days | fails when too warm |
| Brassicas (cabbage, kale, turnip, radish) | 18 to 24 C | 3 to 5 days | 7 to 10 days | |
| Carrot, parsnip, onion | 18 to 24 C | 7 days | 14 days | slow; may be erratic |
| Squash, cucumber, corn | 22 to 28 C | 4 to 5 days | 7 to 10 days | |
| Tomato, pepper | 22 to 28 C | 5 to 7 days | 10 to 14 days | pepper slower |
| Flax, canola | 18 to 22 C | 3 to 4 days | 7 to 10 days | |

## 5. Materials and tools

### 5.1 The tray and the cloth

- **Test dish.** A flat, lidded dish of plastic, glazed ceramic or glass, or a tin tray with a loose lid. Salvage a lunch box. Wash with boiling water and dry before each use to cut mould.
- **Damp bed.** A folded cotton cloth, a pad of paper towel or filter paper, or a layer of clean sand or fine soil. Cloth and paper must be clean and untreated; do not use scented paper or paper with printed ink on the seed side. Boil the cloth if it carries mould.
- **Water.** Clean water, from a treated or boiled source (A01 ch 2). Do not use salty or stagnant water.
- **Grid.** A card with ten rows of ten dots, or a fold line, so seed is laid out in rows of ten for an easy count and so that a bad corner stands out. Ten rows of ten is the working standard.
- **Pencil, labels, and a stick** to move seed.
- **Rag-doll roll.** For large seed (beans, corn, squash), roll the seed between two layers of damp cloth, standing the roll on its end in a jar with a little water, so the root grows down. This gives a better view than a flat tray.

### 5.2 Number of seeds

A single 100-seed test is the working standard. For important lots use four replicates of 100 (400 seeds in all), as the genebank practice, in four dishes, each from a fresh sample of the lot. The reason is arithmetic: see section 6.

### 5.3 Counting by weight

For small seed (lettuce, carrot, canola) counting 400 seeds by hand is slow. Use the thousand-seed weight (TSW): weigh 100 seeds, multiply by 10 to give TSW in grams. A sample mass can then be used as a count: sample mass = TSW x n / 1000. For a TSW of 40 g, 400 seeds weigh 16.0 g (script). Check by counting 100 from the weighed sample before relying on it.

Table 5.1: how many seeds a quantity holds (script).
| TSW | Seeds per kg | Mass for 400 seeds | Mass for 50,000 seeds |
|---|---|---|---|
| 250 g (large bean) | 4,000 | 100 g | 12.5 kg |
| 40 g (wheat-size) | 25,000 | 16 g | 2,000 g |
| 3 g (brassica-size) | 333,333 | 1.2 g | 150 g |
| 1.2 g (lettuce-size) | 833,333 | 0.48 g | 60 g |

(50,000 seeds at TSW 40 g is 2,000 g; at TSW 3 g, 20,000 seeds is 60 g, as in the earlier draft; the table is for planning, not field use.)

## 6. How much to believe the number

**The problem.** A test of 100 seeds from a lot whose true germination is 90 per cent will not read 90 every time. It reads between 84 and 95 in 95 tests out of 100 (script: for n = 100, p = 0.90, the 2.5 and 97.5 per cent points of the count are 84 and 95). A reading of 88 does not show the lot is worse than a reading of 92.

**The interval.** Let k seeds germinate out of n, p = k / n, and z = 1.96 for 95 per cent. The Wilson interval is more reliable than the plain formula near 0 and 100 per cent:

centre = (p + z^2 / (2n)) / (1 + z^2 / n)
half-width = z x sqrt(p(1-p)/n + z^2 / (4 n^2)) / (1 + z^2 / n)
interval = centre plus or minus half-width.

The simple formula p plus or minus 1.96 sqrt(p(1-p)/n) is fine when n is at least 100 and p is between 0.2 and 0.8, and gives a close figure otherwise; the earlier draft used it. Use Wilson.

**Table 6.1: the 95 per cent interval for 90 per cent observed germination (script).**

| Seeds tested | Normal seedlings | Wilson interval | Simple +/- |
|---|---|---|---|
| 20 | 18 | 69.9 to 97.2 | 13.1 |
| 50 | 45 | 78.6 to 95.7 | 8.3 |
| 100 | 90 | 82.6 to 94.5 | 5.9 |
| 200 | 180 | 85.1 to 93.4 | 4.2 |
| 400 | 360 | 86.7 to 92.6 | 2.9 |

**Worked example 1.** 88 normal seedlings out of 100. Wilson interval: 80.2 to 93.0 per cent (script). A hand-check with the simple formula: SE = sqrt(0.88 x 0.12 / 100) = 0.0325, 1.96 SE = 6.4 points, so 81.6 to 94.4. The two agree to about 1.5 points.

**Worked example 2.** Four dishes of 100: 91, 88, 93, 90 normal. Pooled: 362 of 400 = 90.5 per cent; Wilson interval 87.2 to 93.0 (script). The four counts are within the spread expected for one lot (84 to 95 for a single 100-seed replicate at 90 per cent true).

**How many seeds to test.** To get a half-width of 5 points at about 90 per cent you need n = 1.96^2 x 0.9 x 0.1 / 0.05^2 = 139. For 95 per cent germination, n = 73; for 80 per cent, 246; for the worst case near 50 per cent, 385. For 3 points at 90 per cent: 385 (script). That is why the standard is 100 for a rough check, 200 to 400 for a lot that matters.

**Table 6.2: how many seeds for a given precision (script).**
| True germination | n for plus or minus 5 points | n for plus or minus 3 points |
|---|---|---|
| 95% | 73 | 203 |
| 90% | 139 | 385 |
| 80% | 246 | 683 |
| 50% | 385 | 1,068 |

**Comparing two tests.** A lot reads 92 per cent in one test and 85 per cent in another, 100 seeds each. The difference is 7 points, the standard error of the difference is 4.5 points, and z = 1.56, p = 0.12 (script). That is **not** evidence of ageing. With 400 seeds each, the same 92 and 85 gives z = 3.1, which is strong evidence. Do not conclude a lot is declining from one pair of 100-seed tests; repeat with 400 seeds, or repeat the 100-seed test twice more.

## 7. Method: the rag-doll or tray test, step by step

1. **Sample.** Take a sample from at least three places and depths of the lot, mix, and count out the seed. Use a clean spoon. Do not pick the "best-looking" seed; that bias makes the result too good. Spread the sample, close your eyes if needed, and take 100 seeds from a mix (or weigh by TSW, section 5.3).
2. **Label** the dish with lot, species, variety, harvest year, date started, number of seeds, and your initials. Pencil or carbon ink on a stick in the dish.
3. **Prepare the bed.** Wet the cloth or paper with clean water, squeeze it until no drops run out, and lay it flat in the dish. For sand: damp, not wet.
4. **Place the seed.** Lay seeds in ten rows of ten on the bed, evenly spaced about 1 to 2 cm apart for small seed, and wider for large seed. Large seed (beans, squash) should be set with the pointed end down. Do not let them touch.
5. **Cover** with a lid or a loose plastic cover. Keep out of direct sun and away from heat sources.
6. **Hold at the test temperature** (section 4) and keep the cloth damp by adding a few drops of water. Open the lid for a moment each day.
7. **First count.** On the first count day (Table 4.1), remove and count seedlings that are normal. Remove them. Count and note abnormal, mouldy and dead seeds, removing mouldy ones so that they do not infect neighbours.
8. **Final count.** On the final day, count the remaining normals. Record normals, abnormals, dead, hard (firm swollen seed), and mouldy. They must sum to the number tested.
9. **Compute.** g = normals / n. Compute the interval (section 6). Round to the nearest whole per cent.
10. **Record** on the batch sheet (ch 1, section 15) and keep the sheet with the lot.
11. **Discard** the test material safely (warning 1).

### The paper-towel roll (rag-doll) variant for large seed

Roll 50 seeds in two sheets of damp cloth or towel, tie the roll loosely, and stand it on end in a jar with 2 cm of water so the cloth wicks upward. Count normals after 5 to 7 days by unrolling. Do not let the jar sit above 28 degrees C.

### The soil-flat variant (when no cloth is available)

Fill a flat with 5 cm of sifted garden soil or sand, sow 100 seed in ten rows of ten at the usual depth (two to three times the seed width; Vol 2 Ch 1 section 3.1), and water gently. Keep warm. Count emerged normal seedlings daily. This tests field-like conditions and gives emergence closer to what you will get in the field, but is slower and less comparable between runs. Record the soil temperature.

### The split-sample test for old or valuable seed

Take 50 seeds into the tray, 50 into a flat of soil. If tray germination is much higher than soil germination, the seed is weak (low vigour) or the soil poor; sow more thickly and sow late rather than early.

## 8. Dormancy, hard seed and odd results

- **Fresh cereals** that do not germinate in the tray, though sound, may be dormant. Leave the test, and repeat after 2 to 4 weeks, or chill the damp seed in a cold place for 3 to 5 days before the test [UNVERIFIED; method varies by species and variety].
- **Hard seed** (clovers, alfalfa, some beans and tree seed): a seed still firm and plump on the final count may be alive. Count it separately. To release it, scratch the coat lightly with sandpaper or crack it with a gentle tap or soak it briefly in warm water; then re-test. Record the method and date. The chemical methods used in laboratories are not described here.
- **Seed that has been frozen.** If seed is stored at a deep cold, let it return to room temperature in a closed jar before the test (ch 1, section 11).
- **A tray of rotten seed.** Too wet, too warm, or the seed carried disease: re-run with less water and a cooler place. If rot recurs on a lot with sound-looking seed, suspect seed-borne disease (ch 9) and do not use the lot for sowing for food crops until the community decides what to do.
- **Strong roots, no shoots.** Seed damaged by heat or by drying too fast (ch 1).
- **Many abnormal seedlings.** A sign of damage from threshing, heat, or old age. Report abnormal as a separate number, not as normal.

## 9. Using the result: sowing arithmetic

**Formula.** Seeds to sow = plants wanted / (germination x field emergence), where emergence is the fraction of germinating seed that reaches the surface (section 3).

**Worked example 3.** You want 60 plants of a variety. Germination is 85 per cent and field emergence is 0.80. Seeds to sow = 60 / (0.85 x 0.80) = 88.2, so sow 89. At germination 60 per cent: 125. At germination 30 per cent with emergence 0.70: 286 (script).

**Worked example 4.** You want 100 plants, germination 95 per cent, emergence 0.85: 100 / 0.8075 = 123.8, so sow 124. You want 200 plants at 75 per cent and 0.75: 356.

**Rate by weight.** Target 250 seeds per square metre; germination 0.90; emergence 0.85; TSW 40 g. Seeds sown = 250 / (0.90 x 0.85) = 326.8 per square metre. Mass = 326.8 x 40 g / 1000 = 13.07 g per square metre = 130.7 kg per hectare (script; 1 g per square metre = 10 kg per hectare). The A02 seed-rate chapter (Vol 2 Ch 2) gives crop seed rates, depths and sower calibration.

**Do not over-correct for a poor lot.** A lot at 30 per cent germination sown at 3.3 times the normal rate carries its dead seed into the soil: it takes more seed (a reserve problem, see ch 7), may bring rotting seed that spreads disease, and gives uneven stands. Cap the correction at 3 times the normal rate (A02 seed-rate) and replace the lot from a grow-out as soon as you can.

**Decision rule used in this volume.**
- Germination 90 per cent or more: sow at the normal rate; re-test on schedule.
- 80 to 90 per cent: re-test with 400 seeds; sow at the normal rate corrected by measured germination.
- 50 to 80 per cent: sow at the corrected rate and grow out for seed in the same season (ch 3).
- Below 50 per cent: this is a seed lot at risk. Grow it out in the next season with 60 plants at least, and save all the seed (ch 7); do not eat the reserve.
(Thresholds are decision aids, not standards [UNVERIFIED].)

## 10. The retest rule and the false alarm

A rule that says "re-test if the 100-seed count is 88 or less" is a useful alarm. Its behaviour (script, exact binomial): for a lot whose true germination is 95 per cent, the count is 88 or less 0.4 per cent of the time (a false alarm); at 92 per cent, 10.3 per cent; at 90 per cent, 29.7 per cent; at 85 per cent, 83.7 per cent; at 80 per cent, 98.7 per cent; at 70 per cent, 100 per cent. A lot that has dropped from 95 to 85 per cent is caught by one test five times in six; a lot at 90 per cent is caught about a third of the time. That is why the rule is: **when the count falls between 80 and 90, test again with a different sample.**

**A quick pass or fail test.** To decide quickly whether a lot is at least about 80 per cent, test 50 seeds: if 42 or more germinate, the lower end of the 95 per cent interval is above 70 per cent (script: 42 of 50, lower bound 71.5 per cent). Fewer than 42: retest with 100.

## 11. Test schedule and what to keep

| Lot | Test when | Number of seeds |
|---|---|---|
| New harvest | after drying and before sealing | 100 |
| Lot in cool dry storage | every year for the first 3 years, then every 2 to 3 years [UNVERIFIED interval] | 200 to 400 |
| Lot you cannot replace | every year | 400 |
| Lot in a warm house | every 6 months | 100 to 200 |
| Before sharing or swapping | before and after delivery | 100 |
| After a store problem (damp, mould, rodents) | at once | 200 |

Keep a test history for every lot: the log lets you plot germination against years, spot ageing early, and compare with the prediction of ch 1 (section 10).

**What to retain.** Keep at least 400 seeds for testing plus a reserve for the next sowing (ch 7). A packet of fewer than 900 seeds (400 for testing and 500 reserve; the earlier draft's rule) is a lot that must be grown out sooner. If the lot is small (50 seeds), do not test it, but sow it with extra care.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Wide scatter between replicates | n too small, uneven mix, seed from one corner | use 400 seeds; remix; sample three places |
| Mould on every seed | dish and cloth not clean, too wet, too warm | boil dish and cloth; drain; cooler |
| Seeds swell but do not sprout | dormancy, hard seed, cold | check dormancy; repeat later; warm slightly |
| Roots but no shoots | heat or mechanical damage | note abnormals; check threshing and drying (ch 1) |
| Test reads higher than field | tray conditions better than field | use emergence 0.7 to 0.9; do not cap at test value |
| Lot falls 10 points in a year | MC high, warm store | re-measure MC; improve storage; grow out |
| Lot at 0 per cent, looks fine | dead from heat, drying injury, age | repeat once; if still 0, sow a small field plot as a check |
| Seedlings damp off | wet bed, warm, poor air | open lid daily; less water |
| Different people get different counts | normal and abnormal not defined | agree pictures of normal and abnormal; use the figures in section 14 |

## 13. Maintenance and training

- Keep one person who counts. Train an apprentice by having them count the same dish and comparing.
- Keep the "normal" and "abnormal" pictures in a notebook beside the dish.
- Keep a labelled box of test dishes and cloths used only for seeds.
- Re-boil cloth and dish after each test.
- Record room temperature each day of a test (a maximum and minimum thermometer, or a note "cool" or "warm").

## 14. Standard, constrained and emergency variants

- **Standard.** Controlled-temperature cabinet, filter paper, 400 seeds in four replicates, defined normal and abnormal seedling pictures, tetrazolium staining for dormant seed (the stain and the method are not described here; they need a trained analyst).
- **Resource-constrained (this chapter).** Tray or rag-doll test at room or stove-side warmth, 100 to 400 seeds, Wilson interval.
- **Emergency.** Sow 50 seeds in a flat of soil kept indoors, count the emerged seedlings after 10 to 14 days, and decide. If you have no test dish at all, put 20 seeds in a damp rag in a jar, count at 7 days, and **treat the figure as a rough sign (plus or minus 20 points)**. Also use the snap, float and cut checks of ch 1, section 9, and keep a portion for early sowing.

## 15. Worked end-to-end example

A household keeps a barley lot of 2.4 kg, TSW 38 g, harvested last year and stored in a sealed jar at about 5 degrees C. It wants to know whether to sow it or grow it out.

1. Test 400 seeds by weight: 400 x 38 / 1000 = 15.2 g. Four dishes of 100. Counts: 86, 91, 84, 89 normal; total 350 of 400 = 87.5 per cent. The Wilson interval is 83.9 to 90.4 per cent (script). The four counts are all within the range expected for one lot with a mean near 87.
2. The decision rule: 80 to 90 per cent, so sow at the normal rate corrected by germination.
3. Seed rate. Target 250 seeds per square metre, g = 0.875, e = 0.85: 250 / (0.875 x 0.85) = 336 per square metre, 336 x 38 g / 1000 = 12.8 g per square metre = 128 kg per hectare.
4. Area. Seed on hand is 2.4 kg minus the 15.2 g used in the test: 2.385 kg. Area = 2,385 g / 12.8 g per square metre = about 186 square metres (script). If the aim is a 60-plant seed lot, not a crop, the lot has far more seed than needed.
5. Reserve. The lot is still at 87.5 per cent after a year. From ch 1, Table 10.1, wheat-type seed at 12 per cent and 5 degrees C holds 85 per cent for 2.9 to 6.5 years; by the model the lot will fall below 80 per cent within a few years [barley constants not checked]. Plan to re-test next year with 400 seeds and to grow out in the next two seasons (ch 3).

## 16. Figure list

1. D06-F06. A test dish with a grid of ten rows of ten seeds on damp cloth, with the lid, the label stick, and a corner of the cloth folded back.
2. D06-F07. Drawings of a normal and an abnormal seedling for a cereal and for a bean: normal (strong root and shoot), abnormal (no root; stunted shoot; twisted shoot; rotted).
3. D06-F08. A rag-doll roll standing in a jar of water.
4. D06-F09. A chart: the 95 per cent interval against n for p = 0.90 (Table 6.1 as a graph).
5. D06-F10. A chart of the probability that a 100-seed test reads 88 or less against true germination (section 10).
6. D06-F11. A test calendar for a seed shelf (a year wheel with test months).

## 17. Cross-references

D06 ch 1 (drying, storage, batch sheet), ch 3 (grow-out and sampling), ch 4 (selection; germination as a trait), ch 7 (reserves and seed bank design), ch 9 (seed-borne disease). A02 (Vol 2 Ch 1 and Vol 2 Ch 2 seed rate; A02 drafts on seed-saving and sower calibration), A01 (water for tests), A03 and D03 (poisoning), A07 ch 1, ch 2 and ch 4 (measurement and statistics), B02 and B03 (spring timing), D02 and C11 (treated seed).

## 18. Sources and verification

- `development/D06/D06-ch1-20261204T080000Z-seed-moisture-longevity-and-regeneration-size.md` sections 10, 13, 14, 15: test steps, interval formula, sowing formula and worked example 7, packet rule. Folded and corrected: the older draft used the simple interval; this chapter uses Wilson and keeps the simple one as a cross-check.
- `development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md` section 8.7: Wilson interval, Table 9, sample size, retest rule. Reproduced by script here (the same values, e.g. 90 of 100 gives 82.6 to 94.5).
- `central-alberta-library/v02-c01-gardening-seeds.md` sections 3.6 and 7.5: germination quick reference and test method. Test temperatures, count days and other species values in Table 4.1 are carried forward as planning values and not independently verified.
- Arithmetic: `manuscript/D06/calc/ch02_calc.py`, `ch02_calc.out.txt`; hand-checked: Example 1 (simple interval), Example 3 (88.2), the 42-of-50 rule not by hand. Not re-run by a second person.
- No seed was germinated; no web lookup.

**[UNVERIFIED] items for the verifier task (X18):**
1. Test temperatures, first and final counts for each crop group in Table 4.1 (ISTA or AOSA rules not consulted).
2. Chilling and dormancy-release methods for fresh cereals; hard-seed scarification method.
3. Light requirement of lettuce and other species.
4. Decision thresholds in section 9 (90, 80, 50 per cent) and test intervals in section 11.
5. Field emergence 0.80 to 0.90 of germination (Vol 2 Ch 2; not measured here).
6. Barley, oat and pea viability constants (not read).
7. Counting dishes: whether a count of "normal" matches ISTA definitions for each crop.
