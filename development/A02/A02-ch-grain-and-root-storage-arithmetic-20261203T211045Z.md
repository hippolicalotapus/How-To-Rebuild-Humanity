# A02 — Storing the harvest: grain moisture, drying, bins, heat in a heap, and the root cellar

Status: DRAFT, calc-checked (review/calc/a02_storage_checks.py, output saved beside it as a02_storage_checks.out.txt, 24 checks pass). Not field-tested. Not reviewed by an agronomist, food-safety inspector or engineer. Written 2026-12-03. **Not specialist-reviewed.** Follows the A02 chapters on draft power and on seed rate, and supplements Vol02 Ch3 §3.4.5 (grain storage) and §3.9 (root cellars) without replacing them.

## 1. Purpose
To let a household or small community decide, with numbers, (a) whether a lot of grain is dry enough to store and how much water must be removed if it is not, (b) how large a bin must be and how many people a store feeds, (c) why a wet or warm spot in a bin heats itself and how slowly it cools, (d) how a dug root cellar breathes and how long its contents survive a failed vent in a hard frost, and (e) how much to put in store to have a given amount left in spring. Every figure is traceable to a formula and a script; every physical constant that is not source-checked is labelled ASSUMED.

## 2. Principles
1. **Water content decides storage life.** Moulds and insects need free water. Alberta Agriculture lists maximum moisture for straight-grade stored seed (wet weight basis) of wheat 14.5 %, barley 14.8 % (feed) or 13.5 % (malt), oats 14 %, canola 10 %, peas 16 %, flax 10 %. For canola kept more than five months it advises 8 % or lower; for cereals held long at 14 % it advises grain at 20 °C or cooler. Vol02 Ch3 §3.4.5 gives 14 % for wheat, rye and barley, 13.5 % for oats. These differ by up to 0.5 point (see §17, C-A02-5). **For household planning use the lower figure, and 1–2 points lower again for storage beyond one year.**
2. **Moisture is quoted on a wet basis**: water mass ÷ total mass. All formulas here use that basis.
3. **Temperature buys time, not safety.** Alberta Grains describes a "spoilage zone" of 0–28 °C and 10–18 % moisture for wheat, and 5–20 °C and 10–18 % for barley; outside it grain is not in the spoilage range. Cooling grain below the zone, or drying it below the zone, is the corrective action named. The chart of safe days by temperature and moisture was an image and was **not read**; this chapter does not reproduce it.
4. **A heap of grain is a good insulator.** A spot that begins to heat cannot shed its heat quickly (§8.6), and respiration makes more heat (§8.5). Heating is therefore a one-way slide unless someone moves the grain.
5. **Cold is the free tool in central Alberta.** Cooling to 0 °C or below by winter air is the cheapest way to stop insects and mould, **provided the grain is dry** (a damp lot freezes into lumps and re-wets on thaw).
6. **Entry into a bin is the lethal act, not the storage.** Flowing grain pulls a person to the knees in about 4 s and buries them in about 20 s (University of Minnesota Extension, grain-bin safety, read 2026-12-03 through a summariser). Rescue from outside is slower than the burial. Prevention is the only plan (§15).

## 3. Prerequisites
- A balance good to 1 g or better, and a counted-weight or volume way to check it (D10 Ch1 mass and density; Vol07).
- A thermometer reading to 1 °C, checked in melting ice (0 °C) and boiling water (about 100 °C at sea level and roughly 98 °C at central Alberta elevations, by the usual rule of about 1 °C per 300 m, unverified here: rely on the ice point if unsure).
- A shallow baking pan or pot and a source of steady low heat (oven, hot plate, sun on a black sheet) for the oven moisture test (§8.3).
- A bin or room that keeps rain, snow melt, rodents and birds out (§4).
- A person who will watch the grain: temperature probe or hand check every one to two weeks.

## 4. Materials, tools and how to make them
**4.1 Bins.** Preferred in order: sealed metal drum or bin with a tight lid; sealed food-grade bucket (small lots); plank bin lined inside with sheet metal or tin to the height rodents can climb; sack stack on a pallet in a dry room. Floors raised at least 15 cm off the ground, on stones or logs, so air passes under (reasoned). Mice climb rough walls and gnaw wood: line the lower 60 cm with tin or hardware cloth of about 6 mm mesh (the mesh size is reasoned, not source-checked).
**4.2 Moisture probe from nothing.** There is no good improvised electronic probe. Use the oven test (§8.3). The salt-jar and bite tests in folk practice are quick screens only; their cut-offs are **unverified** here and must not replace the oven test for a lot that will be stored a season.
**4.3 Thermometer stakes.** A 1.5 m wooden or metal rod with a hole at the end for a string: lower a thermometer or a capped glass tube with a small stone, hold five minutes, read quickly. In a metal bin a hand pushed into the grain feels a 5 °C warm spot, but only a thermometer gives a number to log.
**4.4 Drying frames.** A shallow wooden tray frame 1 m × 1 m with a cloth bottom, stackable with 3 cm spacing, or a clean tarp for sun drying in thin layers. Wind and rake: turn grain every hour in sun.
**4.5 Ventilation pipes for a cellar.** Two pipes about 100 mm bore: salvaged stove pipe, clay drain tile, hollow log with the pith cleared, or a plank box 90 mm × 90 mm. Each gets a flat damper (a slide of board) and a rodent screen of 6 mm mesh. The low pipe is at floor level, the high pipe at the ceiling and as tall as the roof allows (§8.7).
**4.6 Sampling cup.** A tin of known volume, calibrated by weighing the grain it holds, gives bulk density without a bin (§8.4).

## 5. Substitutions and alternatives
- No oven: dry the sample on a pan over a stove top at a low temperature, stirring, re-weighing every 15 min until two readings agree within one scale step. The result is less accurate (§8.3 sets the minimum sample).
- No bin: pits lined with straw and clay are traditional in other climates; **they are not recommended here** because spring melt and rodents are not tested.
- No cellar: a basement corner with an outside wall (Vol02 §3.9.2) or a deep, dry, north-side outbuilding with a thermometer; or a clamp for potatoes (Vol02 §3.9.2).
- No dryer: hand-turning in the sun when weather allows, or thin layers above a stove in a warm room; add a draught.

## 6. Four operating conditions
**Standard.** Grain below the lower of the two moisture limits in §2 (and 1–2 points lower for storage beyond a year), measured by the oven test on 400 g; stored in sealed metal bins in unheated outbuildings; temperature logged every two weeks; cellar kept at 0–4 °C with two-pipe ventilation and two thermometers.
**Resource-constrained.** Moisture from the oven-pan method on at least 250 g; bins of drums and sealed buckets; grain turned out and re-binned once in midwinter on a very cold night; cellar vents run by hand against a thermometer.
**Emergency (wet harvest, no heat).** Do not store the wet lot. Spread it thin (not above 5 cm) in the driest cold shed or loft, turn it daily, and **eat the wettest lot first**. Blend wet with dry grain to a calculated moisture (§8.2) only when the result is still at or below the limit and the blend will be watched weekly. Seed lots are dried first and stored apart; seed that has been heated above the seed limits (§8.1 note) loses germination.
**Last resort (no way to dry, grain is already heating).** Move it at once: shovel out the warm area, spread it thin outdoors in cold weather, turn it, and use it as animal feed or mash only if it smells clean (no sour, musty or sharp odour; no black, green or pink mould). If it smells sour or musty, or has visible mould, **do not feed it to people**; whether it can be fed to animals is a veterinary question this chapter cannot answer (mycotoxins are a risk for animals and people; see §15). Stop the attempt if the grain is smouldering, steaming and hot to the hand: stay out of the bin (§15).

## 7. Step-by-step
1. Sort and winnow the lot (Vol02 Ch2 §3.3). Remove mould, caked clumps and ergot.
2. Draw a sample: five handfuls from five places in the lot, mixed, then quartered down to the sample size (§8.3). Seal it in a jar immediately (it dries in the air within minutes).
3. Weigh the wet sample (Mw), dry it to constant mass (§8.3), weigh again (Md). Compute moisture by §8.3.
4. If moisture is above the target, compute the water to remove (§8.1) and choose: spread-and-turn in sun, warm-room drying, or blending (§8.2).
5. Re-test after drying. Never trust a clock; trust the second oven test.
6. Cool the dry grain before binning: on a clear cold night spread it thin, then bin it while cold. A bin of warm grain re-heats (§8.5).
7. Fill the bin to a measured depth (§8.4) and mark it with the lot, date, moisture and weight on a paper card inside the lid, on a paper log.
8. Probe temperature at three depths every one to two weeks in autumn and spring, monthly in deep winter. An unexplained rise of 3 °C or more in a week is a stop-and-investigate signal (reasoned threshold, not sourced).
9. In midwinter, in a hard frost, empty and re-fill small bins to chill the whole lot; skip this for lots over about 1 m depth unless you have help (§15).
10. For the cellar, set vents to hold 0–4 °C (§8.7), record min and max, and check produce weekly (Vol02 §3.9.3).
11. At the end of the season, empty and sweep every bin; burn or bury the sweepings far from the next lot.

## 8. Measurements and formulas, each with a worked example

### 8.1 Water to remove from wet grain (script T1)
Formula (wet basis): final mass Mf = M0 × (1 − m0) ÷ (1 − mf); water removed W = M0 − Mf, where m0 and mf are the starting and target moisture as decimals. The dry matter M0(1 − m0) does not change.
Worked example: 1,000 kg of wheat at 18 % dried to 14.0 %: Mf = 1,000 × 0.82 ÷ 0.86 = 953.5 kg, W = 46.5 kg. Table, 1,000 kg to 14.0 %:

| Start moisture | Water to remove (kg) | Final mass (kg) |
|---|---|---|
| 16 % | 23.3 | 976.7 |
| 18 % | 46.5 | 953.5 |
| 20 % | 69.8 | 930.2 |
| 22 % | 93.0 | 907.0 |

**Heat needed.** Evaporating water takes about 2.26 MJ/kg (ASSUMED textbook latent heat at 100 °C). A dryer converts fuel to evaporation at an efficiency you do not know (ASSUMED 20–50 %), and wood at about 15 MJ/kg (ASSUMED air-dry wood). For 46.5 kg of water, at 35 % efficiency: about 20 kg of wood per tonne of grain dried by 4 points (14–35 kg across the efficiency range). Sun and wind cost nothing but time; stove-top drying of a season's crop is a poor use of wood. Seed has lower air-temperature limits than feed: Alberta lists maximum dryer air temperature (not grain temperature) for seed of wheat 60 °C, oats 50 °C, barley, flax and canola 45 °C, peas 40 °C. Keep home-dried seed below these in the **air** and well below in the **grain**, and test germination after (A02 seed-rate chapter §8.5).

### 8.2 Blending wet and dry grain (script T2)
Water mass is additive, so the blend moisture is the mass-weighted mean: mb = (M1 m1 + M2 m2) ÷ (M1 + M2).
Worked example: 200 kg at 18 % plus 800 kg at 12 %: mb = (200 × 0.18 + 800 × 0.12) ÷ 1,000 = 13.2 %.
Dry grain needed per kg of wet: x = (m1 − t) ÷ (t − m2). Wet 18 %, dry 11 %, target 14.0 %: x = 0.04 ÷ 0.03 = 1.333 kg of dry grain per kg of wet.
**Limit.** The arithmetic is right; the practice is risky. Wet kernels pass water to dry neighbours slowly and unevenly, and warm, wet pockets can start before the blend equalises. This chapter treats blending as an emergency measure for lots of 14–16 % only, with weekly watching, and does not claim it is proven safe.

### 8.3 Moisture by oven test and how big the sample must be (script T3)
Formula: moisture = (Mw − Md) ÷ Mw, with Mw the starting mass and Md the mass after drying to constant mass.
Worked example: 250.0 g dried to 217.5 g: (250.0 − 217.5) ÷ 250.0 = 13.0 %.
**Scale error.** Each reading is uncertain by half a scale step; the loss Mw − Md by up to one step in the worst case. Error in percentage points is about step ÷ Mw × 100:

| Scale step | Sample 100 g | 250 g | 500 g |
|---|---|---|---|
| 1 g | ±1.00 | ±0.40 | ±0.20 |
| 0.1 g | ±0.10 | ±0.04 | ±0.02 |

For ±0.25 point you need 400 g on a 1 g scale, or 40 g on a 0.1 g scale. **A 100 g sample on a kitchen scale cannot distinguish 14 % from 15 %.**
Practical points (reasoned, not sourced): crack or coarsely grind whole kernels so that water leaves in hours rather than days; dry at low heat, below scorching, to constant mass; weigh while cooling in a closed jar so room moisture does not return; the lost mass includes some volatiles other than water, so the result is a slight overestimate of moisture. Standard laboratory oven conditions exist but were **not verified**; this home method is a screening estimate.

### 8.4 Bin volume, mass and people fed (script T4)
Cylindrical bin: V = π (d ÷ 2)² h. Mass = V × bulk density. Bulk density of wheat was ASSUMED at 780 kg/m³: **weigh your own lot** in a calibrated tin.
Worked example: d = 2.0 m, filled depth 2.0 m: V = 6.28 m³, about 4,900 kg.
Grain per person-year, if grain supplies 70 % of 2,500 kcal/day at 3,400 kcal/kg (all three ASSUMED): 2,500 × 0.70 × 365 ÷ 3,400 = 188 kg. The example bin would feed about 26 people for a year on that rule, which is a planning figure only. Food needs and grain energy values must be cross-checked against A01 and Vol02 Ch4.
Sizing: 5 people with a 25 % reserve for losses and seed need 5 × 188 × 1.25 = 1,175 kg; in a 2.0 m bin that is a fill depth of 0.48 m. A small household is better served by a few sealed drums than one bin (a single failure loses less).

### 8.5 Heat from respiration: why a wet spot runs away (script T5)
Burning one mole of glucose releases about 2,803 kJ (textbook standard value, ASSUMED not source-checked here); per kg of dry matter respired as glucose, 2,803 ÷ 0.18016 = 15.56 MJ/kg. If a fraction L of the dry matter is respired in a closed, non-losing lot, the temperature rise is ΔT = L × (1 − m) × 15.56 MJ/kg ÷ cp, with cp about 1.6 kJ/kg/K (ASSUMED 1.5–1.8).

| Moisture | Dry matter lost 0.5 % | 1 % | 2 % |
|---|---|---|---|
| 14 % | 42 K | 84 K | 167 K |
| 18 % | 40 K | 80 K | 159 K |

**Meaning.** These rises are theoretical upper bounds with no heat loss and no water evaporation; real lots lose heat and evaporate water, so they do not reach these values. The point is that respiration of even half a percent of the grain has more than enough energy to heat it by tens of degrees. Heating, once begun, is serious, and it begins at the wettest spot.

### 8.6 How slowly a bin cools (script T6)
Cooling by conduction alone from an infinite cylinder of radius R follows a time constant τ = R² ÷ (5.783 α), α = k ÷ (ρ cp). With ρ = 780 kg/m³, cp = 1.6 kJ/kg/K and k = 0.15 W/m/K (k ASSUMED within 0.12–0.20): α = 1.2 × 10⁻⁷ m²/s.

| k (W/m/K) | R = 1.0 m | R = 1.5 m | R = 2.5 m |
|---|---|---|---|
| 0.12 | 20.8 d | 46.8 d | 130.1 d |
| 0.15 | 16.7 d | 37.5 d | 104.1 d |
| 0.20 | 12.5 d | 28.1 d | 78.1 d |

To lose 99 % of an initial excess takes about 4.6 time constants, 173 days for R = 1.5 m at k = 0.15 (first mode only; this is the late-cooling form and under-states early cooling). **A big bin of warm grain stays warm for a season; the middle will not follow the winter.** So grain must go into the bin cold, or be moved. τ scales with R²: doubling the radius quadruples the time. See plate A02-P06.

### 8.7 How a cellar breathes (script T7)
Two openings, a low inlet and a high outlet, separated by a height H, drive air by stack effect. Flow Q = Cd × A_eff × √(2 g H |Ti − To| ÷ T), with absolute temperatures in K, T the larger of the two, and for two equal openings in series A_eff = A ÷ √2. Cd was ASSUMED at 0.5 for a damper-and-mesh pipe.
Worked example: two 100 mm pipes (A = 7.85 × 10⁻³ m² each), H = 2.0 m, cellar 4 °C, outside −10 °C: head = 9.81 × 2.0 × 14 ÷ 277.15 = 0.991 m²/s², Q = 0.5 × 0.005554 × √1.982 = 3.9 × 10⁻³ m³/s = 14.1 m³/h.

| Outside | −30 °C | −10 °C | 0 °C | +10 °C |
|---|---|---|---|---|
| Flow (m³/h) | 21.9 | 14.1 | 7.5 | 9.1 (direction reversed; not useful) |

When outside air is warmer than the cellar the draught reverses and the cellar is not ventilated usefully. In mild autumn spells, open vents at night only (Vol02 §3.9.3).
**How much is needed?** Produce makes heat: 800 kg × 0.015 W/kg (ASSUMED respiration of potatoes near 4 °C; not source-checked) = 12 W. To hold 2 K above the intake air: Q = 12 ÷ (1.25 × 1,005 × 2) = 4.8 × 10⁻³ m³/s = 17.2 m³/h. At −10 °C outside the same two pipes carry out 14.1 m³/h × 1.25 × 1,005 × 14 K ÷ 3,600 = about 69 W of heat: over five times the produce's own heat, so the cellar cools. **The vents are a thermostat only if a person works the dampers.** Plate A02-P05.

### 8.8 How long a cellar survives a frost if the vents fail (script T8)
Sensible heat held by 800 kg of produce between +4 °C and −1 °C: 800 × 3.4 kJ/kg/K (ASSUMED potato cp) × 5 K = 13.6 MJ.

| Net heat loss | 25 W | 50 W | 100 W | 200 W |
|---|---|---|---|---|
| Days to reach −1 °C | 6.3 | 3.1 | 1.6 | 0.8 |

The net loss of a real cellar was **not calculated**; the table shows only how the buffer scales. Latent heat of freezing (about 208 MJ for the same produce) delays freezing but frozen potatoes and roots are spoiled: do not count it as protection. In a cold snap close dampers, add straw, snow or both over the roof and door, and watch the min thermometer daily. Vol02 §3.9.2 notes −35 °C can freeze a shallow clamp.

### 8.9 Putting in enough: loss compounding and mice (script T9)
Remaining after n months at monthly loss x = (1 − x)ⁿ; to have F left, store F ÷ (1 − x)ⁿ.
Worked example: 2 % monthly loss over 6 months: store 100 ÷ 0.98⁶ = 112.9 kg per 100 kg wanted.

| Monthly loss | Kept after 6 months (of 100 kg) | Store per 100 kg wanted |
|---|---|---|
| 1 % | 94.1 | 106.2 |
| 2 % | 88.6 | 112.9 |
| 4 % | 78.3 | 127.8 |

The monthly loss rates are planning inputs, not measured values: record your own. Mice: 50 mice × 3 g/day × 180 days = 27 kg (the 3 g/day and 50 mice are ASSUMED); a rodent-proof bin is worth more than the loss.

## 9. Resource use
Labour: sampling and oven test take about an hour per lot including cooling (reasoned). Sun drying of a few hundred kilograms needs a clear day, a tarp or frames and turning every hour. Fuel for heated drying is high (§8.1: about 20 kg wood per tonne per four points removed at 35 % efficiency, ASSUMED) and should be avoided. Metal for bins is salvage, with seams sealed. Paper for logs.

## 10. Environmental limits
- **Spring thaw and wet autumn** raise grain moisture by absorption. Re-test before closing a bin after a wet spell.
- **Chinooks** thaw frozen grain and cellars: temperature swings, condensation on cold metal walls and re-wetting at the edges. Open the bin lid in dry cold air, close it in warm wet air.
- **Condensation on cold bin walls** wets the outer grain when warm moist air meets a cold wall: keep the bin full, shaded, with a tight lid and no warm air path.
- **Hard frost** (−30 °C and below) will freeze a cellar whose vents are open (§8.7–8.8).
- **Smoke and wet weather** at harvest limit sun drying; use covered, ventilated drying.

## 11. Inspection and tests
- Oven moisture on every lot before binning, again before any warm spell and at spring thaw (§8.3).
- Temperature at three depths every one to two weeks; log in the paper sheet.
- Smell at the lid: sour, musty or sharp odour is a failure sign.
- Hand check for lumps and warm spots; check for insects by sieving a small sample.
- Calibrate the thermometer in ice water (should read 0 °C).
- Re-run a seed germination test on seed lots in spring.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Warm spot in the bin | Wet pocket, respiration (§8.5) | Dig out the warm area, spread thin, dry; re-test the rest |
| Sour or musty smell | Mould or fermentation | Do not feed to people; see §15; empty and clean the bin |
| Crust or caked layer on top | Condensation, leaking lid | Remove crust, discard or feed only if clean-smelling (see §6) |
| Weevils or beetles | Warm, damp, old residue | Spread thin on a very cold night; sweep bin; cool the lot |
| Mice droppings, gnawed bin | Gaps, wood walls | Line with tin or mesh, store above floor, trap |
| Sprouting grain | Wet | Dry at once, eat first; do not use for seed without a germination test |
| Cellar warm in autumn | Vents shut | Open vents at night (§8.7) |
| Cellar freezing | Vents open in hard cold | Close dampers, add straw or snow; see §8.8 |
| Potatoes sprouting | Cellar too warm | Cool cellar; cut sprouts deep before eating, and discard green or bitter potatoes (not sourced here) |
| Test says 14 % but grain feels damp | Sample too small, or dried unevenly | Repeat on 400 g; re-test after crushing |

## 13. Record sheet (paper)
Rows: lot ID; crop; harvest date; wet mass Mw; dry mass Md; moisture %; target %; bin ID; filled depth; mass in; temperature at 3 depths each visit; smell (clean / off); action; mass out and date; loss %. Cellar sheet: date; min and max °C; vent setting; produce condition; rot count; mass removed.

## 14. Maintenance
Empty and sweep bins every year; check seams and lids before the harvest; renew rodent mesh; clean dampers and mesh on cellar pipes before the first frost; oil hinges; recalibrate the thermometer each autumn; replace straw and soil cover on a clamp before winter; keep the moisture-test pan clean and dry.

## 15. Risks and hazards
- **Engulfment in a grain bin.** Flowing grain pulls a person to the knees in 4 s and buries them in about 20 s; a person buried to the waist needs a force roughly their own weight plus 600 lb to free them, and the force to pull out a buried person can exceed 2,000 lb; about 80 % of reported engulfments occur with unloading equipment running (University of Minnesota Extension, read 2026-12-03 through a summariser). **Rules: do not enter a bin to walk on grain, ever; shut down and lock out unloading; one person never enters alone; a harness and rope anchored above, with a watcher outside, if entry cannot be avoided; a crust or bridged grain over a hollow collapses without warning.** Rescue methods are beyond this chapter and need specialist training.
- **Mould, mycotoxins and spores.** Mouldy grain can carry toxins that cook-out does not remove, and dust causes lung disease. Do not feed mouldy grain to people; wear a cloth cover at least when handling dusty grain (not a substitute for a respirator). Whether a given mouldy lot is safe for animals is a veterinary question.
- **Heating grain and confined spaces.** A closed bin with heating or fermenting grain can be low in oxygen or hold harmful gas. Do not put your head into a heating bin; ventilate, and keep out.
- **Fire.** A heating heap can smoulder. Do not open the bin of a smouldering lot in a rush: air feeds the fire; keep people out and think before acting.
- **Carbon dioxide in a root cellar.** Closed cellars with heavy respiration and fermenting crocks can build up CO2 and lower oxygen; enter with a lantern test (if the flame dims, leave) and ventilate first. This is a reasoned precaution, not a tested threshold.
- **Treated seed** is poisonous (A02 seed-rate chapter §3): never feed or mix with food grain.
- **Cold injury** when cellar-working in a frost; **falls** from cellar ladders.

## 16. Cross-references
- A02 draft-power chapter (hauling to the store); A02 seed-rate chapter §8.5 (germination test after drying).
- Vol02 Ch2 §3.3 (seed handling), Vol02 Ch3 §3.4.5, §3.9, §3.10 (food stores, year plan).
- A01 (stove, chimney, CO: drying beside a stove; ventilation); A03 (sanitation and food hygiene).
- D10 Ch1 (mass and density); A04 (tinwork for bins and pipes); A08 (community granaries and stock accounts; V8C4).
- A10 (field references and records).

## 17. Corrections and flags raised by this chapter (also in registers/CORRECTION-REGISTER.md)
- **C-A02-5**: Vol02 Ch3 §3.4.5 gives 14 % for wheat and barley and 13.5 % for oats, "rounded"; Alberta Agriculture gives wheat 14.5 %, barley 14.8 % (feed) or 13.5 % (malt), oats 14 % for straight-grade stored seed. The difference (up to 0.5 point) is within the "approximate" label and the lower figure is the safe choice. Proposed note: keep the original text, state the Alberta figures beside it. Source summarised only; confirm against the primary page and the Canadian Grain Commission.
- **C-A02-6**: Vol02 Ch3 §3.4.5 says weevils die "after days at about −15 °C or colder" and "go dormant below ~10 °C". Not checked here; the Canadian Grain Commission PDF could not be fetched (robots.txt). Flag for X4.
- **C-A02-7**: The Vol02 cellar sizing worksheet (§3.9.2) gives 650 kg/m³ for roots and "about 400 kg per 1 × 1 × 0.6 m bin". 650 × 0.6 = 390 kg: consistent. No change.
- **Noted:** Vol02 §3.9.2 step 4 cellar vent rule ("close below −20 °C") is consistent with §8.7: at −30 °C two 100 mm pipes still carry 22 m³/h.

## 18. Illustrations
- A02-P05 Root cellar section with two vents, bins, shelf, sump, cover: development/illustrations/A02/A02-P05-root-cellar-section-20261203T211045Z.svg. Planning sizes only, not to scale.
- A02-P06 Bin cooling time constant versus radius for three conductivities, from the script: development/illustrations/A02/A02-P06-bin-cooling-time-constant-20261203T211045Z.svg.
Both original monochrome SVGs, XML valid, rendered and viewed in Chromium once; not print-proofed.

## 19. Sources (read 2026-12-03; all through search excerpts or a page summariser, none as a primary PDF)
- Alberta Agriculture, Grain Storage FAQ (www1.agric.gov.ab.ca, faq7402): maximum moisture by crop; canola 8 % beyond five months; cereals at 14 % held at 20 °C or less; dryer air-temperature limits for seed. It refers to the publication "Cereal Grain Drying and Storage", not read.
- Alberta Grains, "In what conditions can grains be safely stored?": spoilage zones for wheat (0–28 °C, 10–18 %) and barley (5–20 °C, 10–18 %). The chart of safe storage days was an image and was not read.
- University of Minnesota Extension, "Grain bin safety": 4 s knee-deep, 20 s buried, 600 lb force, 2,000 lb, 80 % with equipment running.
- Not reached: Canadian Grain Commission, "Protection of farm-stored grains, oilseeds and pulses from insects, mites and moulds" (fetch blocked).
- Vol02 Ch3 §3.4.5, §3.9, and the other A02 chapters (this repository).
- Physical constants (latent heat 2.26 MJ/kg, glucose combustion 2,803 kJ/mol, specific heats, conductivity, wheat bulk density, respiration 0.015 W/kg, Cd 0.5, 3,400 kcal/kg) are ASSUMED textbook values and not source-checked.

## 20. Verification status
**Draft; calculation-checked by the author** (24 checks in review/calc/a02_storage_checks.py, output saved; four first-run failures were my wrong expected values and were each recomputed by hand and fixed). **Source-supported** only for the Alberta moisture limits, spoilage zones and bin-safety figures, and only from summaries. **Unverified:** all physical constants listed in §19, the oven-method details, the 3 °C weekly-rise trigger, the CO2 lantern test, mesh size, the dryer efficiencies and every storage-loss rate. **Not done:** no field test of any method; no second-person re-run of the calculations; no review by an agronomist, food-safety inspector, engineer or confined-space specialist; no print proof. **Not specialist-reviewed.** Do not treat §6 emergency and last-resort steps or the blending rule as proven.
