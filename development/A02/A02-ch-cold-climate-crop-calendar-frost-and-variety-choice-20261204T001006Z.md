# A02 — Cold-climate crop calendar: degree-days, frost odds, sowing date and variety choice

Status: DRAFT, calc-checked by the author only (review/calc/a02_crop_calendar_checks.py, output saved beside it, 38 assertions pass). Source-supported only for the published tables quoted in §19. Not field-tested. Not reviewed by an agronomist or a climatologist. Written 2026-12-04. Follows A02 "Draft power and ploughing", "Seed rate and sower calibration", "Grain and root storage arithmetic" and "Harvest, threshing and winnowing arithmetic"; extends Vol02 Ch2 §1 (growing season), §2.1 (crop shortlist) and §6.1 (calendar). It fills the dependency that B03 Ch1 §8.2 left open ("crop GDD requirements ... from A02"). Read §20 before relying on any number. The simulated climate in this chapter is **illustrative and is not a station record**: replace it with your own log (§13) as soon as you have one.

## 1. Purpose
To let a household or a village decide, before the snow has gone, which crops to sow, on which dates, in how many separate lots, and which seed to keep, so that the chance of bringing at least some of the crop to maturity before the first hard frost is as high as the season allows. The failure this prevents is the quiet one: a crop sown a week or two late, or of a variety a fortnight too long for the district, that looks fine in August and is killed in the dough stage in September. The chapter turns that into three questions with numbers: how much warmth does each crop need from seeding (§8.1–8.2), how likely is the district to deliver it before frost (§8.4–8.6), and how much does each day of sowing delay cost (§8.7).

## 2. Principles
1. **Crops count warmth, not days.** A cereal reaches each stage after a fixed amount of accumulated heat above a base temperature (growing degree-days, GDD). A cool May can add a week to emergence; a hot July can pull harvest forward by days (§19 source 2). Calendar days are the planning shorthand, degree-days are the measurement.
2. **The base matters, and published tables do not all use the same one.** The Saskatchewan table in §19 source 2 counts from 0 °C; Manitoba Agriculture counts above 5 °C (source 1). The same crop therefore appears as about 1,600 or about 1,000–1,200 "GDD" depending on the table. Never mix numbers from two tables without converting (§8.1, script C1, C7).
3. **Late sowing costs more than a day per day.** Early in May each day of delay moves maturity by about 0.4–0.6 days, because the crop catches up in warm weather. By June each day of delay costs 0.7 to 1.3 days, because later heat is thinner (§8.7, script C6). The curve bends: the first week of delay is cheap, the last is not.
4. **Early sowing has a real but smaller price.** An emerged cereal seedling is hardy (Vol02 §1.2 gives about −3 to −5 °C, unverified here), but in the illustrative climate a screen frost of −3 °C or colder still reaches emerged seedlings in about 19 % of years if sowing starts on April 25 and about 8 % if it starts on May 5 (script C15). That price is paid in re-sowing, not in lost crops, if seed is kept back (§7, step 9).
5. **Spread the risk across crops and dates, not just dates.** Putting all the wheat in on one day leaves the crop hostage to one frost. Three wheat sowings help a little; adding a faster crop helps far more (§8.8: the chance that nothing matures falls from 21 % to 3 % in the anchored case).
6. **The published numbers disagree, so plan between them.** Section 8.5 shows two sets of requirements. One is the Saskatchewan degree-day table; the other is tuned so that days-to-maturity match the Vol02 and Manitoba day counts. In the same simulated climate the first predicts only 43 % of May 15 wheat maturing before frost, the second 79 %. The truth is not known for your district. The decision rules (§8.9) are built to give the same advice at either end.
7. **Your own log beats every table, but it takes years to learn the frost tail.** Three years of last-frost dates give a mean uncertain by about ±14 days at 95 % (script C11). A second thermometer paired against a reference station learns the local offset in three years to about ±4 days (assumption in §8.10).

## 3. Prerequisites
- A thermometer that reads to 1 °C or better, checked at the freezing point (crushed ice and water) and at the local boiling point (DECISION-002 cheap test); a way to record the daily minimum and maximum (§4.1). Without any thermometer see §6 resource-constrained.
- A paper log (§13) and a pencil. Logging precedes everything else in this chapter.
- Field area and sowing capacity known (A02 draft power chapter; A02 seed-rate chapter for kilograms of seed).
- Awareness of the crop shortlist, hardiness and uses in Vol02 Ch2 §2.1 and of seed quality and germination (A02 seed-rate chapter §8.5).
- B03 Ch1 §8.2 for the daily GDD formula applied to a station log; this chapter supplies the crop requirements it lacked.

## 4. Materials, tools and how to make them
**4.1 Recording minimum and maximum temperature.** Best: a commercial or salvaged maximum–minimum thermometer, in a shaded, ventilated housing about 1.5 m above short grass, away from walls. If you have two ordinary thermometers: read one at dawn (close to the daily minimum) and one at about 15:00 (close to the daily maximum), every day, at the same places. A louvred wooden box painted white, open to the north, with the thermometer inside, is the standard improvised shelter. It works because a thermometer in direct sun reads far too high and one on bare ground reads far too low on clear nights. The accuracy of an improvised box is not known here; compare it against any official station reading you can obtain.
**4.2 Frost indicator without a thermometer.** A shallow dish of water, a dark board and a patch of short grass set out at dusk. At dawn record: skin of ice on the dish, white frost on the board, white frost on the grass. **This is a record of frost at ground level, which happens on nights when the screen reading is still above 0 °C.** The published frost dates in §8.3 are screen readings, so a ground-frost log will give later last-spring and earlier first-fall dates than the tables. The size of that offset is not measured here (§20). Use ground-frost dates only against your own earlier ground-frost dates.
**4.3 Soil thermometer.** Any thermometer pushed to seed depth (about 5 cm for cereals, 8–10 cm for potatoes) at 10:00. Cereals go in when the soil is about 5 °C and rising; potatoes at about 8 °C (Vol02 §1.1). A bottle thermometer in a cork with a hole through it, pushed into a pre-made hole, will do; keep it in place 5 minutes before reading.
**4.4 Record sheet and abacus.** Printed paper (§13). A column of daily GDD values added by hand needs only addition; a bead string or tally sticks (one notch per 10 GDD) works if paper is short.
**4.5 Sowing-date stakes.** A row of small stakes at the field edge, one per sowing lot, each marked with sowing date, crop and variety; they are removed only after harvest. They link the log to the field when the plot is large.

## 5. Substitutions and alternatives
| Need | Standard | Substitute | Cost |
|---|---|---|---|
| Daily min and max | max–min thermometer | two thermometers read at dawn and mid-afternoon | readings approximate the extremes; dawn is close to the minimum, 15:00 close to the maximum |
| Any thermometer | factory thermometer | frost indicator (§4.2), plus calendar observations of plant signs (Vol02 §1.1) | ground-frost record, dates earlier in fall and later in spring than screen records |
| GDD record | daily table | monthly estimate from the mean monthly temperature (B03 Ch1 §8.2) | understates warm-day heat in cool months; flagged there |
| Crop requirement table | §8.2 | your own log of seeding date to maturity date, converted to GDD | needs a full season of temperatures; one season is one data point |
| Forecasting a frost night | official forecast | clear, calm evening with a low dew point (A10 Ch2 supplement B dew-point rule (Vol10 Ch2 §4.4), not independently verified here) | not a prediction; it is an alert to cover or irrigate |

## 6. Four operating conditions
**Standard.** Two thermometers or a max–min thermometer in a shelter, soil thermometer, printed log, sowing in two to three lots of two crops, variety strips on part of the area (§8.11).

**Resource-constrained.** One thermometer read at dawn and mid-afternoon; GDD calculated from those two numbers each day (§8.1); soil temperature read at 10:00 only during the sowing weeks; one variety strip.

**Emergency (no thermometer, seed scarce).** Sow the fastest crop (barley) on the best ground as soon as the soil can be worked and the frost indicator (§4.2) shows no more than occasional dawn ice; sow wheat or oats on a second lot 10 days later only if seed is left. Hold back 15–20 % of seed for re-sowing (§7, step 9). Do not sow flax, long-season potatoes or late-ripening varieties unless your own log shows the first fall frost regularly after mid-September (a judgement, not a calculated threshold).

**Last resort (late season, nothing sown).** After about June 5 in this climate (§8.4), only the fastest crops are worth sowing: barley, then oats; or green feed (§8.7) rather than grain. If the plan is to bring in any food, plant potatoes only if there are at least 110 frost-free days left (§8.6). Peas are a protein option inside the Vol02 day counts but have no calculation here.

## 7. Step-by-step: a sowing-season procedure
1. Before the thaw, copy §13 sheets and decide how many lots you can sow (§8.8) and which crops and varieties go in each.
2. From the day the snow leaves the field, start the daily log: Tmax, Tmin, soil at seed depth at 10:00, frost indicator, rain.
3. Compute daily GDD from the log (§8.1) in two bases: 0 °C for crops compared with the Saskatchewan tables and 5 °C for crops compared with Manitoba figures. Keep both running totals from the date of sowing (the biofix).
4. Sow lot 1 when the soil at seed depth is at about 5 °C and rising and the seedbed is workable (Vol02 §1.1, §6.1), no earlier than your own frost log supports. Record the date on the stake.
5. Sow lot 2 about 10 days later, lot 3 10 days after that, until the sowing limit (§8.9, Table 4).
6. At each lot, record the date of emergence and degree-days from seeding to emergence; compare with Table 1 (wheat 125–160, barley 109–145 °C-days from base 0).
7. Track anthesis (flowering) and dough stage the same way. If the running total at dough is later than Table 1 predicts, you are behind the season: stop sowing new lots and protect what is in.
8. When the maturity total from Table 1 is reached, check by hand (§11): kernel hard enough that a thumbnail does not dent it, straw yellow below the head. Begin the harvest plan (A02 harvest chapter).
9. Keep 15–20 % of seed unsown until lot 1 has emerged and passed the first week of frost risk (§8.6). If lot 1 is lost to frost before about May 25, re-sow with that seed; otherwise sow it as an extra lot or keep it.
10. At the end of the season write the dates and totals into the multi-year table (§13). This is your local replacement for Table 1.

## 8. Measurements and formulas, each with a worked example

### 8.1 Degree-days
Daily GDD = max(0, (Tmax + Tmin)/2 − Tbase). Add the daily values from the seeding date (the biofix; the total is reset to zero there). One degree-day in °F equals 5/9 degree-day in °C (§19 source 2).
Worked example (§19 source 2): Tmin 33 °F, Tmax 67 °F, base 32 °F: (67 + 33)/2 − 32 = 18 °F-degree-days = 10 °C-degree-days (script C1).
Worked example in °C: Tmax 18, Tmin 4, base 0: 11 GDD0; base 5: 6 GDD5. Convert a total from base 0 to base 5: on any day whose mean is at least 5 °C, GDD0 − GDD5 = 5 exactly. A 100-day season with every day above 5 °C therefore has a GDD0 total 500 higher than GDD5. In the simulation a wheat crop sown May 15 and needing 1,602 GDD0 accumulated about 1,013 GDD5 over about 119 days (script C7), i.e. 589 less, because days at 0–5 °C count in base 0 and not in base 5.
**Limitation.** The average of daily Tmax and Tmin is a rough estimate of the daily mean and the rule truncates negative days. The Saskatchewan tables did not state how they handled days below the base; the chapter's simulation uses the truncated form.

### 8.2 What each crop needs from seeding (Table 1)
Source: §19 source 2 (Miller, Lanier, Brandt, MSU Extension MT200103AG). Base 0 °C, counted from seeding. The ranges include 95 % of observations at two Saskatchewan sites, 1993–98; wet years toward the high end, dry years toward the low end (source's own note). Modern hard red wheat and Saskatchewan varieties; the heritage varieties of Vol02 §2.1 may differ.

| Stage | Barley | Spring wheat | Oats | Flax |
|---|---|---|---|---|
| Emergence | 109–145 | 125–160 | — | 104–154 |
| Anthesis (flowering) | 738–936 | 807–901 | 760–947 | — |
| Seed fill begins | 927–1,145 | 1,068–1,174 | 1,019–1,229 | 969–1,121 |
| Dough | 1,193–1,438 | 1,434–1,556 | 1,380–1,625 | — |
| Maturity complete ("ready when dry") | 1,269–1,522 | 1,538–1,665 | 1,483–1,738 | 1,603–1,801 |

Barley reaches maturity at about 206 GDD0 fewer than spring wheat at the midpoints (1,396 against 1,602); oats are close to wheat (1,610); flax needs about 100 more than wheat (1,702). Vol02 ranks barley top and flax medium; the table says the same. Seed fill beginning at 1,068 and dough at 1,434 for wheat leave the crop only about 100 GDD0 between dough and maturity; a frost at dough costs yield and test weight (Vol02 §1.2: dough frost of −2 to −3 °C gives shrivelled light grain, still usable as feed or porridge; the size of the loss is not calculated here).

### 8.3 Frost dates as probabilities
Manitoba Agriculture (§19 source 1) gives 0 °C frost dates at 50 %, 25 % and 10 % risk. The last spring frost is on average after May 13–21 (50 %), about 8 days later at 25 % risk, and later than May 28 in most regions at 10 %. First fall frost: averages from September 17 to October 4, 25 % risk September 11–27, 10 % risk September 7–22. Treat the last frost date as roughly normal: a 25 % risk of +8 days over the median implies a standard deviation of 8 ÷ 0.6745 = 11.9 days, and the 10 % date falls 1.2816 × 11.9 = 15.2 days after the median, which agrees with "later than May 28" for a median of about May 15 (script C3). The Vol02 §1.1 statement "frost after the last-frost date still happens about one year in five" is therefore a little optimistic for the 50 % date and about right for the 25 % to 20 % date; keep it as a prompt, not a rule.

### 8.4 An illustrative climate for the calculations (not a station record)
The chapter's calculations use a simulated daily climate, 20,000 years, built by the author from a seasonal sine curve (annual mean 2.8 °C, amplitude 13 °C, warmest day July 19), day-to-day persistence (AR(1), coefficient 0.75, standard deviation 5.3 °C in January falling to 1.5 °C in July), a year-to-year warm/cool anomaly (standard deviation 1.0 °C) and a daily range of 13 °C. The parameters are the author's and were tuned by trial to the Vol02 §1.1 ranges. The result (script C2):

| Quantity | Model | Vol02 §1.1 or Manitoba |
|---|---|---|
| Last spring frost, median (0 °C) | May 23 | mid-May to late May |
| Last spring frost, 25 % risk | May 31 (median + 8.0 d) | Manitoba: median + about 8 d |
| Last spring frost, 10 % risk | June 8 (median + 16.0 d) | Manitoba: later than May 28 |
| First fall frost, median | Sep 13 | early–mid September |
| First fall frost, 1 in 4 earlier | Sep 6 | Manitoba: 25 % risk Sep 11–27 |
| First fall frost, 1 in 10 earlier | Aug 29 | Manitoba: 10 % risk Sep 7–22 |
| Frost-free period, mean | 111 d (10th percentile 88) | Vol02: ~90–115 |
| Season GDD above 5 °C, May 1–Sep 30 | 1,136 (10th percentile 935) | Manitoba cropland 1,347–1,860 |

The model is cooler than Manitoba's cropland by about 200–700 GDD5 and has a 10 % fall-frost date (Aug 29) 9 to 24 days earlier than Manitoba's (Sep 7–22). That is deliberate caution; it is also the main reason for the pessimism of case S below. Do not read the probabilities as forecasts for any place. Read them as comparisons: which sowing date, which crop.

### 8.5 Two requirement cases, and why
Source GDD (case S) uses the midpoint of the stage-8.9 range of Table 1. In the model climate, from a May 15 sowing, the median days to maturity then come out at: barley 100, wheat 117, oats 118, flax 127. Those are 10–25 days longer than the published days in Vol02 Ch2 §2.1 and in Manitoba Table 1 (§8.12). Either the model is too cool for these crops, or the Saskatchewan table, from a warmer region, does not carry over to a short-season district. To bracket this, case P tunes each crop's requirement so that the model's median days from May 15 equal the mean of the Vol02 and Manitoba midpoints: barley 81, wheat 100, oats 92, flax 94 days (script C4). The implied requirements, base 0 °C:

| Crop | Case S (source midpoint) | Case P (days-anchored) | Ratio P/S |
|---|---|---|---|
| Barley | 1,396 | 1,123 | 0.80 |
| Spring wheat | 1,602 | 1,384 | 0.86 |
| Oats | 1,610 | 1,272 | 0.79 |
| Flax | 1,702 | 1,300 | 0.76 |

In the model, case P wheat needs about 885 GDD above 5 °C, against Manitoba's "about 1,200" for cereals (§19 source 1, a minimum for region suitability, not a crop requirement). The three sources are of the same order and not the same quantity (C-A02-21). The truth for your district lies somewhere between S and P until your own log tells you (§13).

### 8.6 Chance of maturing before frost (plates A02-P13, A02-P14)
The criterion is that the crop reaches its stage-8.9 total and a further 7 days of dry-down pass before the first 0 °C screen frost (script C5). This is stricter than the frost damage threshold of −2 °C used at dough (the last column), and looser than any commercial standard. Percent of years safe, by sowing date:

| Crop | Case | Apr 25 | May 5 | May 15 | May 25 | Jun 5 |
|---|---|---|---|---|---|---|
| Barley | S | 89 | 85 | 78 | 64 | 40 |
| Barley | P | 99 | 98 | 97 | 94 | 86 |
| Spring wheat | S | 65 | 56 | 43 | 27 | 10 |
| Spring wheat | P | 89 | 86 | 79 | 66 | 43 |
| Oats | S | 63 | 55 | 41 | 25 | 9 |
| Oats | P | 95 | 94 | 90 | 83 | 65 |
| Flax | S | 48 | 39 | 26 | 13 | 4 |
| Flax | P | 94 | 92 | 88 | 79 | 59 |

Median maturity date from a May 15 sowing: barley Aug 23 (S) or Aug 4 (P); wheat Sep 9 or Aug 23; oats Sep 10 or Aug 14; flax Sep 19 or Aug 16. In case S the 90th percentile maturity for May 25 wheat is the end of October; in case S, 28 % of June 5 wheat does not reach the maturity total by Oct 31 at all.
**Reading the table.** Barley sown any time up to May 25 has a chance of 64–94 % in either case; wheat sown from May 25 on has at best 66 % and as little as 27 % (June 5: 10–43 %); flax after May 15 should be a side plot. The ranking (barley safest, then oats and wheat close together, then flax) is the same in both cases, which is why the rule is built on rank and on delay, not on the absolute percentages.
**Potatoes (§19 source 1 days 110–140; Vol02 §2.1 days 90–120).** The model gives the age of the potato haulm at the first −1 °C frost (script C10b): planted May 15, median 126 days (10th percentile 112); planted May 25, median 116 (10th percentile 102); planted June 5, median 105 (10th percentile 91). The chance that the haulm is younger than 110 days at the first frost is 7 % for May 15 planting and 26 % for May 25 planting. Tuber size at a given haulm age is not calculated; late planting of potatoes loses area under leaf, not only days. After first-year sod potatoes are not planted at all (Vol02 §5 wireworm warning). Spring frost on emerged potato tops (−1 °C) before July 1 is rare in the model (under 3 % for planting on May 5 and under 1 % at May 25 if emergence takes 100 or more GDD above 7 °C); that figure rests on the assumed 100–200 GDD7 to emergence and on a climate model whose late-spring tail is untested (script C10a).

### 8.7 The cost of a day's delay (plate A02-P14)
Median maturity date against sowing date (script C6). Days of maturity delay per day of sowing delay:

| Crop | Case S Apr 25→May 15 | Case S May 15→Jun 5 | Case P Apr 25→May 15 | Case P May 15→Jun 5 |
|---|---|---|---|---|
| Barley | 0.45 | 0.86 | 0.40 | 0.71 |
| Spring wheat | 0.55 | 1.24 | 0.45 | 0.81 |
| Oats | 0.55 | 1.29 | 0.42 | 0.74 |
| Flax | 0.60 | 3.43 | 0.42 | 0.79 |

Two lessons. First, in late April and early May delaying sowing a few days to wait for better weather costs about half a day at harvest per day waited; the risk of seedling frost falls from 19 % (sowing April 25) to 8 % (May 5) and 2 % (May 15) for a −3 °C frost (script C15). Second, after about May 25 each day of delay costs close to one day, and for a slow crop in a cool climate (flax, case S) as much as three. The practical result is §8.9, rule 3.
**Worked example.** Wheat sown May 15 in the model (case P) matures about Aug 23; sown on June 5 it matures about Sep 9, 17 days later for a 21-day delay (0.81 per day), and its chance of beating the first frost drops from 79 % to 43 %.

### 8.8 Spreading risk (script C8)
Fraction of the seed area that matures before the first frost with a 7-day margin; the right-hand pair is the fraction of years in which no area matures at all.

| Plan (all sown around May 15 unless stated) | Mean fraction, S | None matures, S | Mean fraction, P | None matures, P |
|---|---|---|---|---|
| All wheat on May 15 | 0.43 | 56.9 % | 0.79 | 20.7 % |
| Wheat in three lots May 5, 15, 25 | 0.42 | 43.7 % | 0.77 | 14.0 % |
| Half wheat, half barley | 0.60 | 22.2 % | 0.88 | 2.9 % |
| A third each wheat, barley, oats | 0.54 | 22.2 % | 0.89 | 2.9 % |

Staggering wheat lots lowers the chance of nothing maturing by 7–13 points but does not raise the mean. Mixing in a faster crop does both. This is the arithmetic behind Vol02 §2.3 "plan one year in five to be poor" and "plant in several separate plots": the plots must differ in crop, not only in place. **Limit.** The simulation treats each lot as having the same frost, which is correct for a field; it says nothing about hail, drought or frost pockets, which hit plots differently (Vol02 Ch2, site selection: sow in several separate plots). Separate plots and separate crops guard against those too.

### 8.9 Sowing capacity and the latest useful date
Time to sow = area ÷ capacity. At an assumed 0.35 ha/day for ploughed, harrowed and sown ground (the draft-power chapter's ploughing range is 0.29–0.55 ha/day for one 12-inch bottom; sowing and harrowing speed is a separate input and is ASSUMED here), 0.5 ha takes 1.4 working days, 2 ha 5.7 days, 5 ha 14.3 days, the last plot being 13 days behind the first. At 0.8 ha/day (a team and two implements) 5 ha takes 6.2 days. In case P the last plot of a 5-ha wheat sowing starting on May 5 is 11 points less likely to mature before frost than the first (86 % to 75 %); in case S the loss is 20 points (56 % to 37 %) (script C9).
**Decision rules** (valid at both ends of the bracket, §8.5, in this model):
1. Sow as soon as soil at seed depth is about 5 °C and rising and the seedbed can be worked. In the model the seedling-frost price of sowing on April 25 is real (19 % chance of −3 °C or colder after emergence) but is paid in seed, not in the crop, if re-sowing seed is held back.
2. Put the fastest crop (barley, then oats) on the largest or latest area, the slower crop (wheat) in the first lots.
3. Treat June 5 as the last sowing date for grain crops in the illustrative climate: barley still matures before frost in 40–86 % of years, wheat 10–43 %, flax 4–59 %. A sowing after June 5 is a green-feed or insurance sowing, not a grain plan.
4. If the area cannot be sown in time at the available capacity, reduce the area, not the care: a smaller sown area on the first dates beats a larger one finished in June (Vol02 §3.3 already says sow a smaller area well).
5. Flax and sunflowers are not main-season crops in this climate (Vol02 ranks them medium or low); in case S flax sown May 5 is safe in only 39 % of years.

### 8.10 How many seasons of your own log (script C11)
The standard error of the mean last-frost date after n years is sd ÷ √n, with the model's sd 12.6 days. n = 1: 12.6 days; n = 3: 7.3 days; n = 5: 5.6; n = 10: 4.0. Ninety-five per cent half-widths are 24.7, 14.3, 11.1 and 7.8 days. A three-year log is useful but still cannot fix the date of the 10 % risk. A better use of the log is a paired offset: if the same year's last frost in your field differs from a reference record (a local weather station, the farm of a neighbour with a longer record) by a standard deviation of about 3.5 days (ASSUMED, not measured), then after three years the offset is known to about ±4.0 days at 95 %. Keep the log in the same places and in the same way every year.

### 8.11 Variety strips: how many (script C12)
To detect a difference of Δ days in date of maturity between two varieties with a strip-to-strip standard deviation σ, at 5 % significance and 80 % power, with a normal approximation, strips per variety n = 2 × (1.96 + 0.84)² × σ² ÷ Δ². For Δ = 5 days, σ = 2 days: 2.5, so 3 strips per variety. For Δ = 3, σ = 2: 7 strips. For Δ = 5, σ = 3: 5.7, so 6 strips. Add one strip for small samples. The strip trial of Vol02 §2.1 (10 m² strips, same day, same ground) is sound; the extra point is that one strip per variety cannot separate a 5-day difference from strip-to-strip scatter unless the scatter is below about 1 day. Randomise the order of the strips across the plot; do not sow the early variety on the warmest edge.
**Keep rule for seed.** Choose the earliest-ripening variety that also gives acceptable yield and test weight, then re-select annually: in each year's field keep seed from the plants or strips that matured first, as long as they were not simply the thinnest or the most sheltered (check by comparing plant count and position).

### 8.12 Vol02 and Manitoba days to maturity compared (script C14)
| Crop | Vol02 §2.1 | Manitoba Table 1 | Overlap |
|---|---|---|---|
| Barley | 80–95 | 60–90 | 10 days |
| Oats | 90–105 | 85–88 | none |
| Spring wheat | 95–115 | 90–100 | 5 days |
| Field peas | 85–100 | 90–100 | 10 |
| Potatoes | 90–120 | 110–140 | 10 |
| Faba beans | 100–120 | 105–115 | 10 |
| Flax | 90–100 | 85–100 | 10 |

Vol02 flags its numbers as approximate, and the two sources describe different regions; the point is that the day counts, which are all that a village without a thermometer has, differ by about 10–20 days at the range midpoints between the two sources for the same crop (barley 87.5 against 75, oats 97.5 against 86.5, wheat 105 against 95, potatoes 105 against 125). The potato figures are the widest apart and run in the opposite direction from the cereals (C-A02-20). Use the longer figure for planning; the cost of assuming a longer crop is a few lower-yielding days, the cost of assuming a shorter one is a frosted crop.

### 8.13 Daylight
At 52.3° N the day is 16.5 hours on June 21 (geometric sunrise to sunset), 15.5 on May 15 and 12.4 on September 15 (script C13). Vol02 says "about 17 hours" in June; that agrees if twilight is counted. Long days speed the heading of cereals and make the late-sown crop less behind than the temperature record suggests; the simulation does not model photoperiod.

## 9. Resource use
Time: ten minutes a day for the log from April to September (about 25 hours a year); one hour to total and file at the end of the season. Materials: two thermometers, a shelter box (about 0.5 m² of boards), paper (§13 sheets: one a year). Fuel: none. The sowing lots add work: each lot is a separate pass with the drill or hand sowing, so three lots roughly triple the number of setups; allow time for tray tests (A02 seed-rate chapter). Seed held back for re-sowing (15–20 %) is a cost of about the same fraction of the first-year seed; it can be sown late as green feed or eaten as seed if not needed.

## 10. Environmental limits
- The numbers apply to short-season prairie and parkland climates like those in Vol02 §1.1 and the simulation of §8.4. For a boreal pocket, a frost hollow or a high south slope shift the dates by weeks; the log decides.
- Frost-pocket or hollow fields: cold air pools on clear still nights; the first fall frost can come 2–3 weeks before the town's. The model has no topography.
- Chinook and winter thaw cycles harm winter crops, not the sowing calendar of this chapter; winter rye is outside it.
- Soils warm later when wet or shaded; a wet spring delays sowing for reasons other than frost, and then the soil temperature rule (§7, step 4) and the sowing-lot rule (§8.9) decide.
- Hail, drought and early snow are not in the calculation.

## 11. Inspection and tests
1. **Thermometer check.** In crushed ice and water: 0 °C ±1; in boiling water at your altitude read the local boiling point. Replace or note a correction if more than 1 °C off. (DECISION-002 cheap test; the owner records results in the verification register.)
2. **Shelter check.** For three clear dawns, compare the shelter minimum with the open-ground minimum a thumb above the grass: the open reading will be lower, often by several degrees, and the shelter reading is the one to log.
3. **Maturity check (hand test).** At the predicted maturity total, rub a kernel out of the head and press with a thumbnail: if the nail does not dent it and the kernel is no longer milky, begin cutting inside the harvest window (A02 harvest chapter §8.4). The head hard dough stage is also when to stop watching GDD and watch the weather.
4. **Frost check.** After a frost night, inspect leaf tips and heads: black, water-soaked tips at the cereal flag leaf are the visible sign; check again in two days for heads that fail to fill.
5. **Seedling count.** Count emerged plants in a metre of row at 14 days after sowing; compare with the sown count (A02 seed-rate chapter §8.5) to decide if re-sowing is needed.
6. **Table check.** At the end of the season, compare the recorded date of anthesis and maturity with Table 1 stage totals from your log; the difference is your local correction.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Sown wheat is still at dough in the first week of October | Late sowing, cool season, or a variety longer than the district | Harvest anyway at hard dough if frost has hit; sheaf-dry (A02 harvest chapter §8.10); keep no seed from a late field unless it passes the germination test |
| Seedlings blackened after a late May night | Frost on emerged crop (Vol02 §1.2) | Wait 5–7 days; growing point is below ground in early cereals; re-sow only if stand counts fall under half of target |
| Log shows far fewer GDD than Table 1 predicts for the same date | Cool or wet season; a thermometer that reads low; the wrong base | Check thermometer (§11.1); check the base (0 °C vs 5 °C, §8.1); do not average these years with warm ones without noting |
| Two sources give different GDD for the same crop | Different base temperature; different region; different stage definition | Convert (§8.1), use the lower-risk number, flag in the log |
| All lots reach maturity within a few days of each other | Cold spring delayed early lots; warm summer closed the gap | Plan harvest labour on the pessimistic spacing (A02 harvest chapter §8.4) |
| Late sowing leaves some of the area unusable by September | Sowing capacity too low for the area (§8.9) | Next year reduce area or add labour or draft; consider a smaller second crop |
| Frost at flowering | Frost date later than expected; hollow; variety sown too early | Accept sterile heads; leave the crop for feed; sow a second lot of barley immediately if before June 5 |
| Variety trial shows no difference | Too few strips (§8.11); soil or sowing-depth variation | Repeat with more strips and random order |

## 13. Record sheet (paper)
**Daily (April to September):** Date | Tmax | Tmin | (Tmax+Tmin)/2 | GDD0 | GDD5 | Running GDD0 since sowing, lot A | Running GDD0, lot B | Soil at seed depth | Frost indicator | Rain mm | Notes. Print 150 lines per sheet.
**Per lot:** Lot | Crop | Variety | Sown date | Area m² | Seed kg | Emergence date (GDD0) | Anthesis (GDD0) | Dough (GDD0) | Maturity (GDD0) | Cut date | Yield kg | Frost events.
**Multi-year:** Year | Last spring frost 0 °C | First fall frost 0 °C | Season GDD0 May 1–Sep 30 | Season GDD5 | Lot A GDD0 at maturity | Lot B | Notes. After five years: average, range, the latest and earliest, and your own 25 % and 10 % dates (the 4th-latest and 2nd-latest of 10 years, etc.).

## 14. Maintenance
Re-check the thermometer at the start of each season; replace cracked or separated ones. Repaint the shelter every two years. Rewrite the log summary at the end of each year and file it where it will last (A07 records chapter, A10 library). Transcribe the multi-year table onto a second sheet kept in a separate building (A08 memory and copying chapter).

## 15. Risks and hazards
- A thermometer, if of the mercury kind, is a hazard if broken; collect beads with paper, not by hand, and ventilate; do not discard into the food area. (Hazard noted; no cleanup protocol is claimed here.)
- A frost night with livestock and water pipes is a separate risk (A02 livestock chapter; B03 Ch1).
- Over-confidence in a model: the probabilities are from an invented climate and they must not be read as promises. A year with 90 % odds still fails one year in ten.
- Seed pressure: a plan that sows the last seed in one lot has no recovery from a spring frost (§7, step 9).
- Labour clash: the sowing lots land in the same fortnight as other spring work (A02 draft power chapter, Vol02 §5.1); plan lots against labour, not against the calendar alone.
- Not specialist-reviewed: nothing here is agronomist advice.

## 16. Cross-references
Vol02 Ch2 §1 (season, frost tolerance), §2 (crop choice and shortlist), §3 (seed), §5 (labour), §6 (planting), §8 (rotation); A02 draft power and ploughing; A02 seed rate and sower calibration (§8.5 germination, §8.8 drill); A02 grain and root storage arithmetic (frost, moisture); A02 harvest, threshing and winnowing arithmetic (§8.4 ripeness window, §8.10 drying); B03 Ch1 §8.2 (daily GDD; this chapter supplies the crop requirements); A10 Ch2 supplement B (dew-point rule) and A10 Ch4 (frost, hay); A07 (measurement and records); A08 (copying records, shared labour).

## 17. Corrections and flags raised by this chapter (also in registers/CORRECTION-REGISTER.md)
- **C-A02-20.** Vol02 Ch2 §2.1 potatoes 90–120 days; Manitoba Agriculture Table 1 gives 110–140. Keep original; planning note: use the longer figure and note that the ranges overlap by 10 days only.
- **C-A02-21.** GDD base conflict between sources: the Saskatchewan table (base 0 °C, counted from seeding) and Manitoba's "about 1,200 above 5 °C" cannot be compared directly. The model converts case P wheat to about 885 GDD5, lower than 1,200. Flag for X4.
- **C-A02-22.** Vol02 Ch2 §1.1 "frost after the last-frost date happens about one year in five": the Manitoba percentiles imply about one year in two at the median date and one in four at median + 8 days. Rephrase as a note beside the original; state the date to which the sentence refers.
- **C-A02-23.** Saskatchewan GDD table applied to a cool illustrative climate gives days to maturity 10–25 longer than Vol02 and Manitoba day counts (barley 100, wheat 117, oats 118, flax 127 against 80–95, 95–115, 90–105, 90–100). Open: either the table is for warmer sites or the model is too cool; fix by a local season of records.
- **C-A02-24.** Vol02 Ch2 §1.1 "about 17 hours of daylight in June": geometric day length at 52.3° N is 16.5 hours on June 21 (script C13). Agrees if twilight is counted; no change.

## 18. Illustrations
- A02-P13: Chance a crop is mature, with a 7-day dry-down margin, before the first 0 °C fall frost, against sowing date, barley and spring wheat, cases S and P (development/illustrations/A02/A02-P13-chance-of-maturing-before-frost-vs-sowing-date-20261204T001006Z.svg).
- A02-P14: Median maturity date of spring wheat against sowing date with the median, 1-in-4 and 1-in-10 first-frost dates (development/illustrations/A02/A02-P14-wheat-maturity-date-vs-sowing-date-and-frost-20261204T001006Z.svg).
Both plates are monochrome, generated from review/calc/a02_crop_calendar_make_figures.py, rendered and viewed. Drawings still needed: shelter box, soil thermometer placement, record sheet layout.

## 19. Sources
1. Manitoba Agriculture, "Agricultural Climate of Manitoba" (Heat: spring and fall frost percentile dates, frost-free periods, Table 1 days to maturity, Table 2 base temperatures, GDD above 5 °C). https://www.gov.mb.ca/agriculture/weather/agricultural-climate-of-mb.html. Read 2026-12-04.
2. P. Miller, W. Lanier and S. Brandt, "Using Growing Degree Days to Predict Plant Stages", MSU Extension MT200103AG (2001), Table 1 phenology (Saskatchewan data, Swift Current and Scott, 1993–98, base 0 °C, from seeding; ranges include 95 % of observations). https://landresources.montana.edu/soilfertility/documents/PDF/pub/GDDPlantStagesMT200103AG.pdf. Read 2026-12-04.
3. Vol02 Ch2 §1, §2.1, §6.1 (manuscripts/C02/v02-c02-grains-field-crops.md in the starter archive; the original, unedited).
4. Alberta Grains, "What are growing degree days?" (base typically 5 °C in Alberta): search result excerpt only, page not read this run.
5. Own simulation and calculations: review/calc/a02_crop_calendar_checks.py, output in review/calc/a02_crop_calendar_checks.out.txt, figure data review/calc/a02_crop_calendar_fig_data.json.

## 20. Verification status
**Draft.** **Calculation-checked by the author only** (38 assertions in the script; hand checks of §8.1 and §8.3 arithmetic; the script was run twice after changes; a first run exposed that the first draft of the climate was too cold and too variable, which was fixed by tuning parameters to the Vol02 ranges, and a later run exposed that the Saskatchewan requirements and the published day counts disagree, which led to the two-case bracket). **Source-supported** only for: the formula and worked example (source 2), Table 1 stage totals (source 2, transcribed from the page), the percentile frost dates and days to maturity (source 1). **Not source-supported:** every probability in §8.6–8.9, 8.10 and 8.13 (they depend on the invented climate); the assumed emergence totals of potatoes (100–200 GDD7); the assumed emergence total for cereals in C15 (140 GDD0, taken from the wheat range); the sowing rate of 0.35 ha/day; the strip-to-strip standard deviation (2–3 days); the paired-site standard deviation (3.5 days); the seedling frost-tolerance figures of Vol02 §1.2; the model structure (sine climate, AR(1), normal noise, independent seasons); the treatment of days below base; the equality of screen-frost and ground-frost dates; the 7-day dry-down margin; the use of the Saskatchewan numbers for Alberta. **Not done:** no comparison with a real station record (Environment and Climate Change Canada normals for a named station would replace the model); no field trial of the procedure; no second-person re-run; no agronomist review; no check of the heritage varieties of Vol02 §2.1 against Table 1; peas, faba beans and potatoes have no GDD requirement here. Safety banner: Not specialist-reviewed.
