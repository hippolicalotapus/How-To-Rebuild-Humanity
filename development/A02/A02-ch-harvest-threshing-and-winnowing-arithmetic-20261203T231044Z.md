# A02 — Harvest, threshing and winnowing: crew, labour, losses and wind arithmetic

Status: DRAFT, calc-checked by the author only (review/calc/a02_harvest_checks.py, output saved beside it, 34 assertions pass). Not field-tested. Not reviewed by an agronomist or an agricultural historian. Written 2026-12-03. Follows A02 "Draft power and ploughing", "Seed rate and sower calibration" and "Grain and root storage arithmetic"; extends Vol02 Ch2 §5 (labour), §9 (harvest) and §10 (threshing, winnowing, cleaning). Read §20 before relying on any number.

## 1. Purpose
To let a household or a village answer, before the crop is ripe: how many people must be in the field, for how many days, to cut a given area inside the short time the crop is ready; how many dry days must be set aside later to thresh it; how much grain is lost at each step; how to set up a winnowing station so that the wind or a fan does the separating; and how big a rick or barn floor is needed to hold the sheaves. The failure this prevents is the commonest one in hand-farming: a good crop standing ripe, shattering and sprouting, because the plan counted sowing labour and forgot that harvest and threshing together cost several times as many person-days as the sowing did.

## 2. Principles
1. **Harvest is a race against the crop, threshing is a race against the winter.** Cutting must fit inside the ripeness window (hard dough to heavy shatter, assumed 10–14 days, §8.4). Threshing can wait for dry winter days (Vol02 Ch2 §5) but each sheaf still has to be handled once more, and the stack is exposed to mice, damp and fire while it waits.
2. **Threshing labour dominates, and it is the least well known number.** At the Vol02 novice rate (20–40 kg grain per person-day) threshing one hectare of 1.5 t costs about 50 person-days, more than twice the 20 person-days of cutting and binding with a novice scythe crew. At 100 kg per day it costs 15. The planning range for this one number is wide, so §8.2 shows all three cases, and §11 gives the timed trial that replaces the guess with your own figure.
3. **Count in sheaves, not hectares, when working out time.** A bound sheaf of about 2.5 kg holds about 1.1 kg of grain at 150 g/m² yield (script H5). Daily threshing rates convert to minutes per sheaf (§8.5), which a worker can feel and time. 30 kg per day means 18 minutes per sheaf; 250 kg per day means 2.1 minutes per sheaf.
4. **Air separates by terminal velocity.** A particle falls through still air at its terminal velocity. Wheat kernels lift in an upward air stream of about 6 to 10 m/s, chaff at 0.8 to 2.3 m/s (Kahrs, §19 source 1). A stream between these values lifts the chaff and leaves the grain. The wind arithmetic of §8.7 and §8.8 turns this into a sensible air speed and a layout.
5. **Air cannot separate everything.** Wild oat, field bindweed, cleavers and mustard have terminal velocities that overlap those of wheat (§8.7, plate A02-P11). They are removed by sieve and by hand, not by wind.
6. **Every pass loses a little and every delay loses more.** FAO puts total traditional harvest and threshing losses at 5–15 % for rice (§19 source 3). That is a planning bracket here, not a measurement for prairie cereals. Each 1 % of a 1.5 t hectare is 15 kg, about 20 person-days of food energy (script H9), so a small loss rate is worth reducing but never worth a delay that risks a large one.
7. **Seed first, as before.** The seed share is set aside from the cleaned grain before any is eaten (Vol02 Ch2 §3.3). This chapter does not change the 20 % rule; it shows the arithmetic that sits behind it.

## 3. Prerequisites
- Field area measured (A04 measuring chapters; A02 draft power chapter for strips).
- A rough yield figure, either Vol02 Ch2 §3.3 (100–200 g/m² for cereals) or your own record sheet from a previous year (§13).
- Cutting tools made and sharp: scythe and cradle or sickle, whetstone (Vol04 Ch1 hand tools; Vol04 Ch2 blacksmithing for blades).
- Binding material: straw bands (Vol02 Ch2 §9.2) or twine.
- A clean, dry threshing place with a hard floor, and a place to winnow.
- First-aid supplies in the field (Vol01 Ch4 first aid).
- A community or household agreement on who works where, set before the first day (Vol08 Ch1 governance).

## 4. Materials, tools and how to make them
**4.1 Cutting tools.** Cradle scythe, sickle, whetstone: made or repaired by the methods of Vol04 Ch1 and Ch2. A whetstone may be any fine-grained sandstone or a hard fine file; wet it before use. A knife, a serrated blade or shears will cut a small plot (Vol02 Ch2 §15 "I have only" table).

**4.2 Binding.** Straw bands made on site (Vol02 Ch2 §9.2: a twist of heads wrapped round the sheaf and tucked). Practise before the harvest: Vol02 says it takes about an hour to learn. Each band needs roughly 100–150 g of straw (own estimate; weigh a band the first time).

**4.3 Flail.** Vol02 Ch2 §10.1: a straight, light, 1.5 m handle (willow, ash, birch) joined to a heavier swingle of about 0.7 m by a hinge of leather or rope so it swings freely. Make the hinge from two loops of rawhide or rope that pass through holes or around grooves, never a rigid peg. Test for balance: the swingle should fall to horizontal and not flip over the handle. Make two or three; they break.

**4.4 Threshing floor.** Hard, clean and level: planks, a packed-clay floor sealed with cattle dung and water (an old technique, practical but not tested for this chapter), a large tarp, or a hide. Size: one thin layer of sheaves spread heads inward on 4 m² takes about 4–8 sheaves; a floor of 3 m × 4 m is enough for two flailers working opposite sides (own estimate).

**4.5 Winnowing sheet.** A tarp, hide or cloth at least 3 m × 4 m, plus a second smaller cloth to catch the light fraction.

**4.6 Sieves.** Two sieves: a coarse one that lets grain pass and keeps straw bits, and a fine one that keeps grain and lets small weed seed and dust pass. Material: hardware cloth or woven wire if it can be found; otherwise a hide or thin bark sheet punched with round holes, a split-willow or split-cane weave, or a sheet-metal plate pierced with a hardened nail punch. Wheat kernels graded by sieve fraction measure widths from under 2.0 to over 2.8 mm (Kahrs). Use that as a guide for a first trial hole size: about 2.0 mm for the fine sieve if wheat is being cleaned, and test with a handful (the correct size depends on your variety; measure kernel width with the counting board or a ruler marked to 0.5 mm).

**4.7 Winnowing fan (indoor).** A basket tray or flat paddle fan about 0.5 m wide, moved at roughly constant speed, can generate an upward or sideways air stream indoors. The upward air speed it creates is not known; calibrate by the chaff test in §11.

**4.8 Wind estimation without an instrument.** Use the Beaufort scale: leaves rustle and wind is felt on the face at about 1.6–3.3 m/s (light breeze); leaves and small twigs in constant motion, a light flag extended at about 3.4–5.4 m/s (gentle breeze); dust and loose paper lifted, small branches move at about 5.5–7.9 m/s (moderate breeze). These bands are recalled from memory and are not checked against a primary source in this run.

**4.9 Rick and stack materials.** Poles, stones or a brush base to keep sheaves off the ground; straw or thatch for the cap; rope or weights (Vol02 Ch2 §9.2).

## 5. Substitutions and alternatives
- No scythe: sickle (slower, more labour per hectare, less shatter loss in short, weedy or lodged crop).
- No cradle: cut into swath and bind later with a rake and hand sorting.
- No twine: straw twist band.
- No flail: beat sheaves over a barrel or plank; tread peas and beans on a tarp; roll a log or stone over a floor (Vol02 Ch2 §10.1 table).
- No wind: a hand fan, a basket tray tossed and caught, or a pair of people shaking a sheet. Slower; plan more hours.
- No sieve: toss on a tilted board, pick by hand, and discard the last quarter of the pile for feed (the light fraction usually holds the immature and weed seed).
- No barn: build a rick (§8.5, Vol02 Ch2 §9.2).
- Shatters badly: cut at hard dough, not dead ripe, and let the sheaves ripen in the stook (Perkins, Tools and Tillage, §19 source 5, on early cutting: cutting before the straw became brittle gave a better sample and less shedding; this applies to hand-flailed 18th-century English wheat, not necessarily to prairie cereals).

## 6. Four operating conditions
**Standard.** A trained crew of cradle scythes with 2–3 binders each, stooks capped, a 2–3 week cure, threshed on dry days with a flail on a plank or tarp floor, winnowed in a light to gentle breeze (2–5 m/s), sieved twice, hand-picked, moisture checked to 14 % or below (A02 storage chapter), seed set aside. Records kept (§13).
**Resource-constrained.** Sickles or a few scythes, untrained crew, straw bands, a clay floor, one sieve. Plan from the low-skill column of §8.3: 74 person-days per hectare including threshing. Start cutting at hard dough and prefer many short days to few long ones.
**Emergency.** Weather turning, rain coming, frost or snow expected. Cut everything that is at hard dough or beyond, stook small and cap well, and move sheaves under cover if rain is forecast (Vol02 Ch2 §9.2 weather box). Accept a rough, untidy cut. Strip heads by hand into bags from the part of the crop too short or too lodged for a scythe (Vol02 Ch2 §15). Spend labour on the cut and cover first; threshing and cleaning follow.
**Last resort.** No cutting tool and no binding: pull or knife the heads into bags, dry them on tarps under cover, thresh by trampling in a bag or beating a bag with a stick (Vol02 Ch2 §10.1), pour from height in the wind, and accept 20–25 % dirt and a large loss. Seed grain from this lot must pass a germination test (A02 seed chapter §8.5) before it is sown.

## 7. Step-by-step
1. **Before the crop is ripe.** Measure each field. Estimate yield from last year's record or Vol02. Compute person-days for reap, thresh and winnow (§8.1–8.3). Compute the crew needed (§8.4). Write the crew list and a reserve list. Make binding material, repair the flail, sharpen tools.
2. **Ripeness checks.** Every second day from the soft-dough stage, test a kernel by fingernail: hard dough (dented by a nail, firm) means cutting may begin (Vol02 Ch2 §9.1). Keep a written date of hard dough, ripe and dead ripe for each field.
3. **Cut after the dew is off.** Cut low (10–15 cm stubble), lay in even swaths, bind with straw bands, stook 8–10 sheaves heads up with one or two cap sheaves (Vol02 Ch2 §9.2).
4. **Cure.** 2–3 weeks. Re-stand any fallen stook. Check mid-cure.
5. **Carry and stack.** Build ricks as in §8.5 or bring sheaves under a roof. Position ricks away from buildings (fire; Vol02 Ch2 §13).
6. **Thresh on dry days.** Lay a clean floor. One or two layers of sheaves, heads toward the centre. Flail in a steady rhythm until the straw is lightly shaken free; turn, beat again, lift the straw away. Time ten sheaves (§11).
7. **Re-thresh test.** Beat ten threshed sheaves again and weigh what falls out. If more than 1 % of the first-pass yield (§8.6), beat longer.
8. **Winnow.** Pour or toss grain from 1.5 m onto a sheet in a light-to-gentle breeze, or from a basket tray in a still room with a fan. Chaff drifts away; grain falls near your feet. Repeat 2–3 times.
9. **Sieve.** Coarse sieve for straw bits and heads, fine sieve for small seed and dust. Pour the final pile through the fine sieve.
10. **Hand-pick** for ergot, smut balls, stones, droppings and weed seed, especially in rye (Vol02 Ch2 §10.2).
11. **Test moisture** (bite and nail test, Vol02 Ch2 §10.3; A02 storage chapter for the numbers). Dry on tarps if above 14 %.
12. **Weigh and record.** Weigh the clean grain. Divide by the area for yield (§13). Set aside seed (20 % rule), then the reserve, then the food.

## 8. Measurements and formulas, each with a worked example
All numbers marked ASSUMED are author planning values not checked in a primary source. Everything else is traced in §19. Every figure below is reproduced in review/calc/a02_harvest_checks.py.

### 8.1 Labour to cut, bind and stook one hectare
Formula: person-days per ha = (1 ÷ ha cut per reaper-day) × (1 + binders per reaper).
Rates from Vol02 Ch2 §5: novice cradle 1,000–2,000 m² per day (0.10–0.20 ha; 0.15 used), practised 0.4–1.0 ha (0.6 used), sickle 300–1,000 m² (0.03–0.10 ha; 0.06 used). Binders per reaper: Vol02 says binding "same pace as reaping" and "a cradler needs about 2–3 binders". This chapter reads that as: 2 binders per novice cradler, 2.5 per practised one; for a sickle reaper 0.5 binders is ASSUMED.

| Case | ha per reaper-day | Reap pd/ha | Bind and stook pd/ha | Total pd/ha |
|---|---|---|---|---|
| Novice scythe | 0.15 | 6.7 | 13.3 | 20.0 |
| Practised scythe | 0.60 | 1.7 | 4.2 | 5.8 |
| Sickle | 0.06 | 16.7 | 8.3 | 25.0 |

*Worked example.* 1 ha, novice scythe: 1 ÷ 0.15 = 6.67 reaper-days; binders 2 × 6.67 = 13.3; total 20.0 person-days.

*Cross-check.* FAO reports 100–200 man-hours per hectare for sickle cutting and stooking of rice (§19 source 3). At an 8–10 hour day that is 10–25 person-days per hectare, bracketing the 25 above. A different crop and region, so only a loose check; the sickle row and FAO agree to within a factor of about 1.5.
*Whetting overhead.* Vol02 says whet every 10–15 minutes. If each whet takes 1 minute (ASSUMED), the net cutting fraction is 0.91–0.94, so the 0.15 and 0.60 ha figures are already inclusive only if they were gathered with whetting; if they were not, divide them by 0.92.

### 8.2 Labour to thresh one hectare
Formula: person-days = grain yield (kg/ha) ÷ kg of grain per person-day.
Yield from Vol02 Ch2 §3.3: 100–200 g/m² is 1.0–2.0 t/ha. Daily rates tried: 30 kg (the low end of Vol02's "novice 20–40 kg"), 100 kg (Vol02's "practised, much more, historic figures run to 100+ kg"), and 250 kg (ASSUMED upper case; see the sheaf-time check in §8.5).

| Yield t/ha | 30 kg/day | 100 kg/day | 250 kg/day |
|---|---|---|---|
| 1.0 | 33.3 | 10.0 | 4.0 |
| 1.5 | 50.0 | 15.0 | 6.0 |
| 2.0 | 66.7 | 20.0 | 8.0 |

*Worked example.* 1.5 t at 100 kg per person-day is 15 person-days; at 30 kg per day it is 50 person-days.
*Flag, C-A02-15.* FAO reports hand threshing of rice, sorghum, beans and groundnuts at 15–40 kg of product per **hour**, and treading rice at 30–50 kg per hour (§19 sources 2, 3). Vol02 gives novice flail threshing of wheat as 20–40 kg per **day**. The two differ by roughly a factor of 8 if a day is eight hours. They are not comparable: FAO's crops are easy-threshing, and the figures are not wheat or rye. But the spread shows that this single input is the largest uncertainty in the chapter, and the right response is to time your own threshing (§11), not to adopt either number.

### 8.3 Whole-harvest labour per hectare and return
Formula: total person-days = reap and bind (§8.1) + thresh (§8.2) + winnow, sieve and pick. Winnowing and sieving time is ASSUMED: 4, 3 and 2 person-days per hectare for the low, mid and high skill cases at 1.5 t (about 47, 63 and 94 kg of cleaned grain per person-hour over 8-hour days).

| Case | Reap + bind | Thresh | Winnow, sieve | Total pd/ha |
|---|---|---|---|---|
| Low skill (novice scythe, 30 kg/day) | 20.0 | 50.0 | 4.0 | 74.0 |
| Mid (blend, 100 kg/day) | 12.0 | 15.0 | 3.0 | 30.0 |
| High skill (practised scythe, 250 kg/day) | 5.8 | 6.0 | 2.0 | 13.8 |

Plate A02-P12 shows the table as bars. The mid reap-and-bind figure is 0.6 times the novice figure, which is an ASSUMED blend of the two measured cases and not a third measurement.

*Return.* 1.5 t at 3,300 kcal/kg (ASSUMED whole cereal) is 4.95 million kcal. At 2,500 kcal per adult per day (ASSUMED), that is 1,980 person-days of food. Harvest-only return is 27 person-days of food per person-day of harvest labour at low skill, 66 at mid and 143 at high skill. Sowing, tillage, weeding and milling are not in these ratios.

*Community example.* 8 ha at the mid case: reap and bind 96, thresh 120, winnow 24, total 240 person-days (script H10). A crew of 20 cuts for 4.8 days of work; threshing 12 t at 100 kg per day takes 120 person-days, so six threshers need 20 dry days. That is the winter schedule.

### 8.4 Crew needed inside the ripeness window
The crop gives a window W days (hard dough to heavy shatter; ASSUMED 14 days; record yours in §13). Only a fraction p of days are fit to cut (dry, dew off; ASSUMED 0.6). The number of workable days is binomial(W, p), mean W × p = 8.4. If the cutting needs d workable days, the chance of getting them is P(X ≥ d).

Formula: d = ceil(area ÷ (reapers × rate)). Choose the smallest reaper count so that P(X ≥ d) ≥ 0.90.

| Area | Novice scythe 0.15 | Practised scythe 0.60 | Sickle 0.06 |
|---|---|---|---|
| 1 ha | 2 reapers (4 d) | 1 (2 d) | 3 (6 d) |
| 4 ha | 5 (6 d) | 2 (4 d) | 12 (6 d) |
| 10 ha | 12 (6 d) | 3 (6 d) | 28 (6 d) |

Add binders: 2 per novice reaper, 2.5 per practised reaper, 0.5 per sickle reaper.
*Worked example.* 4 ha with a practised scythe. One reaper needs 7 workable days; P(X ≥ 7) = 0.850 (scipy cross-check 0.84986). Two reapers need 4 days and are 90 % safe. Eight workable days is only 69 % (P(X ≥ 8) = 0.692), which is why a single person on a larger plot is a gamble.

*Delay loss.* ASSUMED: 0.5 % of the grain is lost for each day past the ideal cutting day (shatter, bird and weather losses). One worker alone on 4 ha with a novice scythe takes 26.7 calendar days of cutting, 12.8 days mean delay and a loss of about 6.4 % of the grain; a practised scythe takes 6.7 days (1.4 %), a sickle 66.7 days (16 %). This is illustrative: the 0.5 %/day figure has no source, and those delays ignore that days are not all workable. The lesson is the direction: crew size is cheaper than delay on anything above about one hectare.

### 8.5 Sheaves, stooks and ricks
Inputs: grain 150 g/m² (Vol02 mid), straw and chaff to grain ratio 1.25 (ASSUMED, typical cereal range 1.0–1.5 not checked), sheaf 2.5 kg (ASSUMED).
- Area per sheaf = 2.5 ÷ (0.150 × 2.25) = 7.4 m². Grain per sheaf = 0.150 × 7.4 = 1.11 kg.
- Sheaves per hectare = 10,000 ÷ 7.41 = 1,350; stooks of 10 sheaves = 135.
- Total mass above stubble 3.375 t/ha; straw and chaff 1.87 t/ha (useful for bedding and feed; see A02 livestock winter chapter).
- Time per sheaf from a daily threshing rate (8 working hours): 30 kg per day = 27 sheaves per day = 17.8 minutes per sheaf; 100 kg = 90 sheaves = 5.3 minutes; 250 kg = 225 sheaves = 2.1 minutes. 17.8 minutes per sheaf is slow for a dry crop and probably means damp straw, inexperience or other tasks; 2.1 minutes is quick but possible for a practised worker on dry wheat (own judgement, not a measurement). Time ten sheaves in your first week.

*Rick volume.* Stacked sheaves at 80 kg/m³ (ASSUMED) need 42 m³ per hectare. A round rick with a 2.5 m wall and a 2.0 m conical roof has volume π r² (2.5 + 2.0/3). Diameter 5 m: 62 m³, 5.0 t, 1,990 sheaves, about 0.68 hectare of crop per rick. 4 ha needs 169 m³ (one rick 8.2 m in diameter, or six 5 m ricks). Prefer several small ricks to one large one: damp from one failed cap cannot spread, and fire in one leaves the rest.

### 8.6 Flail passes and unthreshed residue
If each pass recovers a fraction r of the grain still in the straw, then after n passes the fraction left is (1 − r)^n.

| Passes | r = 0.6 | r = 0.8 | r = 0.9 |
|---|---|---|---|
| 1 | 40 % | 20 % | 10 % |
| 2 | 16 % | 4.0 % | 1.0 % |
| 3 | 6.4 % | 0.80 % | 0.10 % |
| 4 | 2.6 % | 0.16 % | 0.01 % |
| 5 | 1.0 % | 0.03 % | 0.00 % |

Passes to reach 1 % left: 6, 3 and 2 for r = 0.6, 0.8, 0.9. r is ASSUMED; damp, tough or unripe crop gives a low r. FAO reports threshing losses of 1–2 % when done promptly and up to 4 % when done excessively late (§19 source 3).
*Worked example.* r = 0.8, three passes: 0.2³ = 0.8 % left. For 1.5 t that is 12 kg, about 16 person-days of food, still in the straw. The re-thresh test of §7 step 7 measures this directly.

### 8.7 What wind and fans can and cannot separate (plate A02-P11)
Kahrs measured the air speed that lifted 1 %, 50 % (the mean) and 99 % of samples held in a vertical tube (§19 source 1). Selected rows (m/s, 1 % / mean / 99 %):

| Material | 1 % | Mean | 99 % |
|---|---|---|---|
| Chaff | 0.8 | 1.6 | 2.3 |
| Apera spica-venti (silky bent) | 1.3 | 2.0 | 2.7 |
| Chenopodium album (lamb's quarters) | 2.0 | 4.0 | 4.8 |
| Wild oat | 3.0 | 5.0 | 6.2 |
| Sinapis arvensis (field mustard) | 4.4 | 6.0 | 6.9 |
| Wheat under 2 mm (kernel mass 11.6 mg) | 4.5 | 6.4 | 7.5 |
| Wheat 2.2–2.5 mm (28.2 mg) | 5.7 | 7.7 | 8.7 |
| Wheat over 2.8 mm (51.1 mg) | 6.1 | 8.8 | 9.8 |
| Galium aparine (cleavers) | 5.3 | 6.9* | 7.7 |
| Convolvulus arvensis (field bindweed) | 3.8 | 7.8 | 9.0 |

*The source table prints 66.9; its text gives 6.9. Taken as 6.9.

**Clean window.** An upward stream faster than the 99 % value for chaff (2.3 m/s) and slower than the 1 % value for the smallest wheat (4.5 m/s) takes essentially all the chaff and keeps essentially all the grain: window 2.3–4.5 m/s. A three-point interpolation (approximate) of the source numbers puts the fraction of a sample lifted at 3.5 m/s at 100 % of the chaff, 13 % of the wild oat and under 1 % of any wheat fraction. At 5.0 m/s the smallest wheat starts to go (about 14 %).
**What cannot be removed.** Wild oat (3.0–6.2), cleavers, bindweed and mustard overlap the wheat range. Raising the speed enough to take them takes small wheat with them. The source says the same of cleavers, mustard and bindweed, which "should be found together with grain". Use sieves and hand-picking.
**Moisture.** The source reports that wet seed lifts at a higher speed (cleavers: 6.9 m/s at 9.3 % moisture, 7.5 m/s at 38.6 %, a gain of 0.6 m/s). The effect on 14–18 % grain is not given; treat the window as drier-grain values.
**Drag law check.** The standard formula v = √(2 m g ÷ (ρ_air C_d A)) with an equivalent sphere of density 1,350 kg/m³ (ASSUMED) and C_d fitted once to the largest wheat fraction (C_d = 0.79) predicts 7.97 m/s for the 28.2 mg kernel (measured 7.7) and 6.87 m/s for the 11.6 mg kernel (measured 6.4), so terminal velocity scales roughly as mass to the one-sixth power for grains of the same shape. It fails for the wild oat (predicted 7.7, measured 5.0): an awned, hulled seed. Do not predict a weed seed's air behaviour from its weight.

### 8.8 Tossing in a horizontal breeze (drift distances)
When grain is poured from a height H into a horizontal wind u, each particle falls at about its own terminal velocity and is carried downwind by the air while it falls. Using quadratic drag, release at rest, H = 1.5 m, the script integrates the motion (fall time checked against the closed form t = (v_t ÷ g) acosh(exp(g H ÷ v_t²)), agreement within 0.003 s).

| Wind | Large wheat 8.8 | Small wheat 6.4 | Wild oat 5.0 | Chaff 2.3 | Chaff 1.6 | Chaff 0.8 |
|---|---|---|---|---|---|---|
| 2 m/s | 0.11 m | 0.20 | 0.31 | 1.13 | 1.80 | 3.77 |
| 3 m/s | 0.20 m | 0.37 | 0.57 | 1.83 | 2.81 | 5.71 |
| 5 m/s | 0.48 m | 0.84 | 1.24 | 3.37 | 4.91 | 9.61 |

Fall times are 0.57–0.65 s for grain and 0.85–1.96 s for chaff.
**Reading the table.** At 3 m/s from 1.5 m the average chaff lands 2.6 m farther downwind than large wheat. At 5 m/s the gap is 4.4 m but the small wheat has drifted 0.84 m and the wild oat 1.24 m, so the "grain pile" is smeared. Higher drop gives more separation: from 2.5 m the chaff–wheat gap at 3 m/s is 4.3 m, from 1.0 m only 1.8 m.
**Layout.** Put a sheet 4 m long downwind of the pour point. Separate a grain zone (0–0.5 m), a light-seed zone (0.5–1.5 m) and a chaff zone (beyond 1.5 m). Use a light-to-gentle breeze, 2–5 m/s (Beaufort 2–3, §4.8). Stand upwind and pour from shoulder height onto the sheet or let a helper tilt a basket.
**Seed grading.** The drift of large wheat at 3 m/s is 0.20 m and of small wheat 0.37 m: only 0.17 m apart. Wind will not grade seed finely; grade by sieve fraction instead (A02 seed chapter, §8.3). This bears on Vol02 Ch2 §3.3's advice that the plump kernels falling nearest the winnower become seed (C-A02-18).

### 8.9 Losses and net grain per hectare
Formula: net = gross × ∏ (1 − stage loss). Stage losses are ASSUMED here and chosen to bracket FAO's 5–15 % range for traditional harvest and threshing of rice (§19 source 3).

| Case | Field shatter | Carting spill | Threshing residue | Winnow loss | Total loss | Net of 1,500 kg | Seed 20 % | Food | Person-years of energy |
|---|---|---|---|---|---|---|---|---|---|
| Low | 2 % | 1 % | 1 % | 1 % | 4.9 % | 1,426 kg | 285 | 1,141 | 4.13 |
| Mid | 4 % | 3 % | 2 % | 1 % | 9.7 % | 1,355 kg | 271 | 1,084 | 3.92 |
| High | 7 % | 4 % | 3 % | 1 % | 14.3 % | 1,286 kg | 257 | 1,029 | 3.72 |

Person-years: food kg × 3,300 kcal/kg ÷ 2,500 kcal ÷ 365 (both constants ASSUMED).
*Worked example (mid).* 0.96 × 0.97 × 0.98 × 0.99 = 0.9034, so 1,500 × 0.9034 = 1,355 kg net. Seed 20 % (Vol02 Ch2 §3.3 rule 1) is 271 kg; food 1,084 kg. Each 1 % of the 1.5 t is 15 kg or 19.8 person-days of food.

### 8.10 Drying the cut crop and the threshed grain
Grain must reach 14 % moisture or below before it goes into containers (A02 storage chapter, Vol02 Ch2 §10.3). If grain is damp at threshing, the water to remove per 1,000 kg is mass × (1 − m0) ÷ (1 − 0.14) subtracted from the starting mass (script of the storage chapter, T1: 1,000 kg from 18 % to 14 % loses 46.5 kg of water). Threshing of damp, tough straw gives low r and poor yield (§8.6) and the grain can heat in a heap (Vol02 Ch2 §10.1 flag). Cure the stooks (2–3 weeks), thresh dry sheaves, spread grain thin.

### 8.11 Setting up the winnowing station (procedure with a test)
1. Pick a flat, sheltered place with a steady breeze from one direction.
2. Lay the sheet. Mark 0, 0.5, 1.5 and 4 m downwind from the pour point.
3. Estimate wind speed by Beaufort (§4.8). Aim for 2–5 m/s.
4. Pour or toss 1 kg of threshed grain from 1.5 m.
5. Collect the zones. Weigh each. Count whole kernels in the chaff zone (a pinch).
6. Move the 1.5 m mark closer or farther until the chaff zone holds under 1 % whole kernels by count and the grain zone has no visible chaff.
7. Repeat the process on the grain zone 2–3 times (Vol02 Ch2 §10.2).

## 9. Resource use
- **Labour.** 14–74 person-days per hectare for the harvest and cleaning chain (§8.3), with threshing the largest single block at low skill. Women, children and the elderly can bind, stook, carry water, winnow, sieve and hand-pick; this is the share of the work that should be spread, as the cutting is the heaviest.
- **Straw.** 1.9 t/ha of straw and chaff (§8.5): bedding, mulch, feed supplement (A02 livestock chapter), thatch, bands.
- **Energy.** Hand-harvest is food energy cheap compared with its return (§8.3), but short hard days cost; plan water, rest and food for the crew (Vol01 Ch4, Vol02 Ch4).
- **Fuel.** None for cutting or threshing; some for drying (storage chapter).
- **Light.** Threshing and winnowing in the dark winter need indoor daylight or lamps; keep open flames away from dust (§15).

## 10. Environmental limits
- **Rain and humidity.** Cutting needs the dew off; the stook must shed rain. Prolonged wet weather makes sprouting in the stook a real loss (Vol02 Ch2 §9.2 weather box). Under a roof, sheaves stacked loosely dry better.
- **Frost and early snow.** Cut at hard dough if frost threatens (Vol02 Ch2 §9.1). Frost-damaged heads give feed or porridge grain; test germination before using as seed (Vol02 Ch2 §14).
- **Wind.** Too strong a wind scatters grain, small wheat and wild oat on the sheet (§8.8); too light a wind gives no separation. Winnow in the calmest part of the day if the wind is gusty; or indoors with a fan.
- **Cold floors.** Threshing on frozen ground works as a hard floor but cold hands and tools are a hazard; whether cold dry straw threshes more readily than damp straw is plausible and untested here.
- **Dry winter days.** Threshing is saved for these (Vol02 Ch2 §5). Track the number of dry days available when scheduling (§8.3).

## 11. Inspection and tests
1. **Ripeness test.** Fingernail test at hard dough, every second day from soft dough (Vol02 Ch2 §9.1).
2. **Timed threshing trial.** Thresh ten sheaves under normal conditions, timing everything from picking the sheaf up to bagging the grain. Weigh the grain. Compute kg per day = (grain weight ÷ time) × working hours, and min per sheaf. Replace the planning rate of §8.2 with the trial rate.
3. **Re-thresh test.** Beat the straw of the ten threshed sheaves again; weigh the extra grain. r = first-pass yield ÷ (first-pass + extra). Aim for under 1 % extra.
4. **Winnow test.** §8.11.
5. **Moisture.** Bite test; nail test; storage chapter limits.
6. **Dirt test.** Weigh 1 kg of cleaned grain, pick everything not whole grain, weigh it. Aim for under 2 % dirt for food and under 0.5 % for seed (own targets, not sourced).
7. **Seed.** Germination test before sowing (A02 seed chapter §8.5).

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Remedy |
|---|---|---|
| Grain sprouting in stook | Rain, stook not capped, left too long | Re-stand, cap, bring under cover; use sprouted grain first for feed or porridge (Vol02 Ch2 §14) |
| Heavy shatter at the cut | Dead ripe; cutting late | Cut at hard dough; cut earlier in the day when dew is on and heads tough; add reapers |
| Cutting is too slow for the window | Crew small; blades blunt | Add reapers (§8.4); whet more often; shift to practised workers for scythe |
| Straw tough, grain stays in heads | Damp, unripe, or too few passes | Dry another week; extend passes (§8.6); re-thresh the straw |
| Grain heats in the heap | Damp grain | Spread thin; dry; storage chapter |
| Wheat in the chaff pile | Wind too strong or pour too high | Lower wind speed, move the sheet, test (§8.11) |
| Chaff in the grain pile | Wind too light | Higher drop; fan; second pass |
| Wild oat, cleavers in seed grain | Air cannot separate them (§8.7) | Sieve, hand pick; weed before seed set next year |
| Ergot in rye | Fungal infection | Pick by hand, brine test (Vol02 Ch2 §10.2); do not feed the picked sclerotia |
| Rick collapses or heats | Wet sheaves, poor cap, no base | Rebuild; smaller ricks (§8.5) |
| Flail breaks | Hinge or handle failing | Spare flails; softer wood for the swingle; rawhide hinge |
| Crew too tired by day 5 | Over-long days; heat; poor water | Rotate tasks; shorter shifts; water and food at the field |

## 13. Record sheet (paper)
Per field: crop and variety; date hard dough, ripe, dead ripe (the window W for next year); area; number of reapers, binders; days cut; weather days lost (to estimate p); ha per reaper-day (own value); sheaves counted; stooks counted; date stacked; threshing trial (10 sheaves: minutes, kg); re-thresh residue %; winnow dirt %; gross grain (kg); net grain (kg); yield (g/m²); seed set aside (kg); total person-days by task. After three seasons these records replace every planning value in this chapter.

## 14. Maintenance
Whet scythe and sickle every 10–15 minutes of cutting (Vol02 Ch2 §9.2) and peen or grind between seasons (Vol04 Ch1). Oil blades with fat before storage. Repair the flail hinge and handle before each threshing season. Store sieves flat; mend with new weave. Clean the winnowing sheet and check for holes. Sweep the threshing floor before each use and again at the end (mice and dust).

## 15. Risks and hazards
- **Scythe and sickle injuries.** Keep others at least 3 m behind a swinging scythe; carry blades covered and pointed down; never pick a sharp blade by the edge; first aid at the field (Vol02 Ch2 §9.2).
- **Flail strikes.** The swingle swings back; keep clear of your own head, and keep others at least 2 m away (own estimate).
- **Grain dust and moulds ("farmer's lung").** Chronic cough and breathlessness from mould dust. Wear a damp cloth over nose and mouth when threshing and handling old grain; thresh outdoors or in an open barn (Vol02 Ch2 §13). Seek care for fever and breathlessness after dusty work.
- **Dust fire.** Fine dust and flame can burn violently. Keep lamps and fires away from threshing and winnowing (Vol02 Ch2 §13).
- **Rick fire.** Stooks and stacks burn fast; damp stacks can self-heat. Keep ricks apart from buildings (Vol02 Ch2 §13), post a fire watch, and do not stack damp sheaves.
- **Heat, fatigue, dehydration.** Rest breaks; water; shade.
- **Ergot.** Poisonous if eaten; separate and do not feed (Vol02 Ch2 §3.3, §10.2).
- **Back and shoulder strain.** Rotate tasks; share the binding.
- **Children.** Keep young children away from blades, the flail and the stack.

## 16. Cross-references
A02: Draft power and ploughing (strip and area numbers); Seed rate and sower calibration (seed share, sieve grading, germination); Grain and root storage arithmetic (moisture, drying, bin sizing); Livestock winter feed (straw as bedding and feed); Salt, drying and pemmican (not directly). Vol02 Ch2 §3.3, §5, §9, §10, §13–15; Vol02 Ch1 §7. Vol04 Ch1–2 (scythe, sickle, flail hinge). Vol01 Ch4 (first aid); Vol08 Ch1 (shared labour and the seed rule). D06 and D10 for weighing and counting standards as named in the seed chapter. Cross-links beyond Vol02 are by title only and not re-checked in this run.

## 17. Corrections and flags raised by this chapter (also in registers/CORRECTION-REGISTER.md)
- **C-A02-15 (Tier 3 style; flag only).** Vol02 Ch2 §5 gives novice flail threshing as 20–40 kg of grain per day. FAO gives hand threshing of rice, sorghum, beans and groundnuts as 15–40 kg per hour. A factor of about eight separates them, partly crop and partly unit. The Vol02 figure implies 18–36 minutes per sheaf, which looks slow for dry wheat. No change to the original; a planning range and a timed-trial rule are in §8.2 and §11.
- **C-A02-16.** Vol02 Ch2 §5 says binding and stooking go "at the same pace as reaping; needs a second person (a cradler needs about 2–3 binders)". It is ambiguous whether 2–3 binders are needed per cradler-day or in total. This chapter reads it as 2–2.5 binders per reaper and shows the result (20.0 and 5.8 person-days per hectare). If the original meant one binder per reaper, the totals fall by about a third. Proposed: clarify in a note.
- **C-A02-17.** The Kahrs source Table 1 prints the cleavers mean as 66.9 m/s; its text and its 1 %/99 % range (5.3–7.7) give 6.9. Taken as 6.9. Not a Vol02 error.
- **C-A02-18 (Tier 1 style, arithmetic).** Vol02 Ch2 §3.3 advises that heavy kernels falling nearest you at the winnower become seed. At 3 m/s from 1.5 m, large and small wheat kernels land only 0.17 m apart (script H8), so wind grading is coarse. Grade seed by sieve fraction and by hand-picking, and use the wind to remove chaff only. Proposed as an additive note; original unchanged.
- **C-A02-19.** Vol02 Ch2 §10.2 says to winnow on "a moderate breeze". The Beaufort moderate breeze is about 5.5–7.9 m/s (recalled, unverified), above the 2–5 m/s of §8.8, where at 5 m/s small wheat has already drifted 0.84 m and wild oat 1.24 m. Proposed: say "light to gentle breeze, about 2 to 5 m/s" and give the sheet test of §8.11. Unverified; Tier 2 style.

## 18. Illustrations
A02-P11 air speed that lifts chaff, weed seeds and wheat (bars 1 %–99 %, means, clean window 2.3–4.5 m/s); A02-P12 harvest labour per hectare, three skill cases (stacked bars). Both in development/illustrations/A02/. Rendered and viewed; one XML error (an unescaped less-than sign in a label) and a clipped legend were fixed. A cross-section of the flail and a rick drawing are not yet made.

## 19. Sources
1. J. Kahrs, "Aerodynamic properties of weed seeds", Hohenheim University, Table 1 and text (terminal velocities of wheat fractions, chaff and weed seeds), https://agro.icm.edu.pl/agro/element/bwmeta1.element.agro-article-cc3ac06c-0b49-443c-ac47-5cf15293834c/c/Aerodynamic_properties_of.pdf. Read in full via a scraper on 2026-12-03. Method: sample of 40 g in a vertical tube, air increased 0.1 m/s every 15 s; the source notes that results differ by method and that large samples and long steps lower the measured velocity. Its wheat 28 mg figure agrees with an earlier single-kernel result (Gorial and O'Callaghan, 1990, as cited by Kahrs). Primary table read; not independently verified.
2. FAO, Agricultural engineering in development: Threshing and shelling, https://www.fao.org/4/t0522e/T0522E07.htm. Read 2026-12-03: hand threshing 15–40 kg of product per hour (rice, sorghum, beans, groundnuts); hard, clean threshing floor. Not wheat.
3. FAO, Grain storage techniques, "Technical alternatives" (grain harvesting, threshing and cleaning), https://www.fao.org/3/t1838e/T1838E0p.htm. Read 2026-12-03: sickle rice 100–200 man-hours per hectare for cutting and stooking; hand threshing and treading outputs; threshing losses 1–2 %, up to 4 % if late; total traditional harvest and threshing losses 5–15 % (South-East Asia rice). The text prints one output as "10g to 30kg of grain per man-hour" (probably 10 to 30 kg).
4. Vol02 original manuscript, Ch2 §3.3, §5, §9, §10, §13–15 (extracted from the project archive for this run).
5. J. A. Perkins, "Harvest technology and labour supply in Lincolnshire and the East Riding of Yorkshire 1750–1850", Tools and Tillage 3 (1976–79), p. 127 (OCR page read 2026-12-03): early cutting before the straw was brittle gave a better sample and less shedding; sickle versus scythe gleanings. Used for the early-cutting note only; no labour rate was taken from it.
Binomial, terminal velocity, drift, rick and loss arithmetic: own calculation, script a02_harvest_checks.py. Beaufort bands, grain energy, crop straw ratio and all other ASSUMED constants: recalled, unverified.

## 20. Verification status
- **Label: Draft; Calculation-checked by the author only** (review/calc/a02_harvest_checks.py, 34 assertions; the binomial tail values were also checked against scipy.stats.binom). First run failed one assertion because the author's hand-computed expectation (0.7869) was wrong; scipy gave 0.6925 and the script's own value was right; the expectation was corrected, not the code.
- **Source-supported only for:** the Kahrs terminal velocity numbers (primary table read, single study); FAO hand-threshing rates and loss ranges (read through a scraper; crop is rice and similar, not prairie cereals); the 100–200 man-hours per hectare sickle figure (rice).
- **Not verified / ASSUMED:** workable-day fraction (0.6), ripeness window (14 days), delay loss (0.5 %/day), straw ratio (1.25), sheaf mass (2.5 kg), rick density (80 kg/m³), recovery per flail pass r, winnowing hours, grain energy (3,300 kcal/kg), adult energy (2,500 kcal/day), kernel density (1,350 kg/m³), Beaufort speeds, sieve hole sizes (derived only from kernel fractions), the 250 kg per day upper threshing rate, the 0.5 binders per sickle reaper.
- **Not compared:** Vol02 Ch5 (livestock) not touched; Vol02 §5 labour rates are taken as printed; Vol10 and D-series texts not read for threshing.
- **Not done:** no field test, no timed threshing trial, no winnowing trial, no agronomist or historian review, no second-person re-run, no print proof of the plates.
- Verification is the author's check only. Nothing in this chapter is specialist-reviewed or physically tested.
