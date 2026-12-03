# A02 — Carrying livestock through a cold winter: feed budget, cold stress, water and windbreaks

Status: DRAFT, calc-checked (review/calc/a02_livestock_winter_checks.py, output saved as a02_livestock_winter_checks.out.txt, 28 assertions pass). Source-supported only where §19 says so; most physical constants are ASSUMED and labelled. Not field-tested. **Not specialist-reviewed** (no animal-science, veterinary or nutrition review). Written 2026-12-03. Supplements Vol02 Ch5 (livestock) without replacing it; the original text is untouched. Follows the A02 chapters on draft power, seed rate and grain/root storage.

## 1. Purpose
To let a household or small community answer, with arithmetic they can check, the question that decides whether livestock survive the winter: **how much feed must be in the store on the day the snow settles, and how many animals can that store carry?** The chapter gives (a) the extra energy a cold or wet animal needs, (b) the daily and seasonal hay budget including the losses that eat into it, (c) the stack size needed, (d) the number of animals a given store can carry and what to do about the rest, (e) water, snow and the heat cost of melting it, and (f) how a windbreak changes the cold the animals actually feel. Beef cattle are the worked case because the sources read describe them; sheep and horses are treated only as scaled estimates and are flagged.

## 2. Principles
1. **Feed is the winter's limiting resource, not pasture, not shelter.** An animal that cannot eat enough to match heat loss burns body fat for heat, then muscle, and becomes less able to withstand the next cold spell (BeefResearch Canada; NDSU release). The decision on herd size is made in autumn, on paper.
2. **The animal feels the effective temperature**, which combines air temperature, wind and wetness, not the thermometer reading alone (BeefResearch Canada).
3. **Below the lower critical temperature (LCT) the energy need rises roughly linearly.** BeefResearch Canada: "energy requirements increase by 2 % for every degree the temperature drops below the LCT" (degrees Celsius). The NDSU rule reprinted by Alberta Farmer Express is "1 % per degree" of TDN density, but its own worked example only reconciles if the degrees are Fahrenheit (§8.2, §17 C-A02-8). This chapter uses 2 % per °C (1.8 % per °C as the lower variant) and shows both.
4. **Wetness is as costly as deep cold.** For a cow in good condition BeefResearch Canada tabulates LCT: summer coat 15 °C, wet coat 15 °C, dry fall coat 7 °C, dry winter coat 0 °C, dry heavy winter coat −8 °C. A wet, matted coat at −5 °C costs the same extra energy (+40 %) as a dry heavy coat at −28 °C (§8.2). Shelter from rain, sleet and snow-melt matters more than shelter from dry cold.
5. **Appetite has a ceiling.** Cattle in cold stress raise intake by 2 to 25 % (BeefResearch Canada, citing NRC 1981); in extreme cold they cannot eat enough low-quality hay to meet need, and bulk of poor hay can itself kill by impaction (§12). The shortfall must be filled with denser feed (grain) or by cutting heat loss (windbreak, bedding, dry coat).
6. **Losses compound.** Waste at the feeder and loss in the stack multiply (§8.4). A herd sized to "tonnes of hay in the stack" without these two factors is over-stocked by about a quarter.
7. **Water is a feed.** An animal that does not drink or eat snow eats less, and an animal that eats less freezes (§8.6).
8. **Culling early is the cheapest feed.** Every animal removed in autumn leaves its whole share of the store for the rest (§8.5). The humane and efficient order is stated in §7 step 6.

## 3. Prerequisites
- An inventory of animals (class, age, approximate body weight, breeding status, body condition). Weighing is ideal; a girth-tape or a lever/platform scale improvised from Vol07 (mass and levers) gives a usable weight. Without a scale, estimate and mark the figure as an estimate.
- Hay and fodder measured, not guessed: bale count × sampled bale weight, or stack length × width × height × a density measured on your own bales (§8.4).
- A thermometer and a wind estimate (a streamer on a post; Beaufort-style description in B03 Ch1) so effective temperature can be logged daily.
- A body-condition routine (hand over the ribs, hips and tailhead each week), taught by someone who has done it; see §11 and §19.
- Knowledge that hay quality varies widely. A feed analysis (laboratory) is best; without one, treat the hay as low-quality and use the planning values below.

## 4. Materials, tools and how to make them
**4.1 Feeders.** Waste depends strongly on the feeder (Oklahoma State, read 2026-12-03): open round-bale feeders about 19 to 21 % of bale weight; sheeted-bottom about 12 to 14 %; basket or cone with a sheeted bottom about 5 %; no feeder at all up to 45 % in the older trial the fact sheet cites; processed or unrolled hay for several days at once 40 % or more (Missouri Extension). To build a cone or basket feeder without a factory: a ring of welded rod or green poles about 1.5 to 1.8 m across with a solid plank or sheet-metal skirt on the lower 40 cm (the dimensions are reasoned, not from a source), a plank floor so hay that falls out stays inside, and a cone or sloped inner sheet so the bale cannot be pulled out sideways. Sheeted-bottom and cone feeders were measured for gestating cows; sheep and horses may need different bar spacing (unverified).
**4.2 Windbreak fence.** Vertical slats or poles with gaps so that **25 to 33 % of the face is open** (BeefResearch Canada); shelter extends **8 to 10 times the fence height** downwind (P08). To make: posts every 2.5 m set at least 1/3 of their length in the ground, slats nailed or lashed 1 slat-width apart (slat width w, gap w/2 gives 33 % open; gap w/3 gives 25 %). Round-bale walls (stacked bales) and branch hurdles also work; hurdles must be thick enough that the gap fraction holds when snow packs them.
**4.3 Water.** Insulated tank, hole in ice kept open by chopping, a spring-fed or flowing trough, or snow access (§8.6). Heated tanks assume power; the non-powered route is a deep, lidded, insulated tank (straw bales, sawdust double wall) refilled by hand with frost-protected pails.
**4.4 Bedding.** Straw, dry leaves or wood shavings, kept dry; it insulates between the animal and frozen or snowy ground (NDSU release). Supply quantity is not source-checked; plan about 1 kg per cow per day in the coldest weeks as a working figure (ASSUMED) and check against the straw you have.
**4.5 A feed ledger** on paper (§13) with the stack count, daily withdrawal and the effective temperature.

## 5. Substitutions and alternatives
- **No windbreak material:** use the lee of a bluff, a dense stand of trees or a stack of round bales; BeefResearch Canada notes low spots and trees may not exist and recommends portable solutions such as large round bales or panels with a tarp.
- **No grain:** the extra energy can be supplied by better hay (leafy legume, cut early), by higher-energy by-products you hold (potato culls, root crops cooked or chopped to avoid choking, spent grain), or by reducing need (shelter, bedding, culling). Each is a trade-off with its own hazards (bloat, choke, acidosis); none is source-checked here.
- **No scale:** use girth-tape estimates from a local stockperson or rely on body-condition and ration records; the per-head arithmetic still works with a ±10 % weight error, which gives a ±10 % feed error.
- **No tank heater:** snow is a water source for cattle and sheep that are not lactating (Government of Saskatchewan); horses and lactating animals need liquid water.

## 6. Four operating conditions
**Standard.** Hay measured and tested; dry heavy-coated cattle on a feeder with a sheeted bottom, a 2.4 m windbreak on the prevailing side, bedding in the coldest weeks, liquid water or soft clean snow available, daily log of effective temperature, a weekly body-condition check, and a written season budget (§8.4) with at least 10 % reserve.
**Resource-constrained.** Hay not tested (assume TDN 55 % and treat as low quality), weight estimated, an open ring feeder (assume 20 % waste), the lee of trees or stacked bales as windbreak, snow for dry cattle. Budget with 15 % reserve and cull earlier (§8.5).
**Emergency (store short, cold snap, animals losing condition).** Cut each class to the minimum that keeps breeding females alive: feed the most productive and youngest first; shorten the herd by eating or selling non-breeding animals (§7 step 6); give grain or concentrate in small steps (never a sudden large dose); put every animal out of wind and wet; feed late in the afternoon so fermentation heat peaks overnight (NDSU release); check water twice daily. Do not feed mouldy hay to pregnant animals (§15).
**Last resort (store exhausted, no feed to buy, deep cold).** Reduce the herd to what the remaining feed can carry (§8.5) and preserve the meat from animals slaughtered, rather than let all lose condition together and die in spring. Slaughter and meat preservation procedures belong to a later A02 chapter and to Vol02 Ch5; do not slaughter without a plan to keep the meat cold, salted or dried. If animals are down and cold-stressed, the first measures are dry bedding and a windbreak; **warming a hypothermic animal or a newborn calf is a veterinary question this chapter cannot settle** (§17, §20). Stop when the people feeding are at risk themselves (frostbite, fatigue, white-out): protect the carers, who are needed all winter.

## 7. Step-by-step: the autumn decision, then the winter routine
1. **Count and class** every animal (breeding cows/ewes/mares, young stock, bulls/rams, working animals). Write approximate weights.
2. **Measure the store.** Weigh sample bales (at least five, from different parts of the stack) and compute total tonnes = bales × mean weight. Measure stack volume and compute density = mass ÷ volume to confirm (§8.4). If you cannot weigh, use the ASSUMED densities and add 20 % safety to the need.
3. **Estimate the feeding season** (first lasting snow to reliable green grass). Use your own records. §8.4 uses 180 days as an illustration only; central Alberta winters vary and no climate normal was read for this chapter.
4. **Compute per-head need** (§8.3) with the multiplier from your expected cold mix (§8.4), the feeder waste, the storage loss and the reserve.
5. **Compare store with need** (§8.5). If need exceeds store, decide now how many animals to remove.
6. **Order of removal** (reasoned, for ruminant stock): (a) animals that eat much and contribute least — old, unsound, poor-doing, non-breeding males beyond what service needs; (b) young stock that cannot be raised on the available feed; (c) last, breeding females in good condition. Keep the animals most likely to survive and reproduce. Preserve the meat of every animal removed (later chapter; Vol02 Ch5).
7. **Set up feeding place and windbreak** (§4.1, §4.2). A windbreak must be in before the first hard cold.
8. **Daily routine:** read the thermometer and wind, compute effective temperature (§8.1), feed late in the afternoon, check water, observe each animal for shivering, hunched stance, and frost on ears and tails. Record in the ledger.
9. **Weekly:** body-condition check and stack check; update the withdrawal rate. A herd that is losing condition on schedule needs the plan changed this week, not in March.
10. **When temperature falls**, raise energy in steps: more hay first, then grain starting small and increasing over several days (BeefResearch Canada: do not rapidly change the diet; rumen upsets). 
11. **Mild spells:** return to base ration; do not keep feeding the cold-weather amount.
12. **Spring:** tally actual hay used per head against the estimate; write the correction factor for next year.

## 8. Measurements and formulas, each with a worked example

### 8.1 Effective temperature (script L1)
Rough proxy: the Environment Canada wind-chill formula (for people, used here only as an approximation for animals): WC = 13.12 + 0.6215 T − 11.37 v^0.16 + 0.3965 T v^0.16 with T in °C, v in km/h. Worked example, matching the NDSU/Alberta Farmer Express example: T = −15 °C, v = 30 km/h: v^0.16 = 1.7226, WC = 13.12 − 9.32 − 19.59 − 10.25 = **−26.0 °C** (script: −26.04). **Caveats:** the formula is for bare human skin facing the wind; a heavy winter hair coat is different, and the cattle wind-chill chart cited by BeefResearch and NDSU was an image that was not read; the formula was not source-checked this run. Other pairs from the script: air −20 °C at 10 km/h gives −27.2 °C; −25 °C at 20 km/h gives −36.8 °C; −30 °C at 30 km/h gives −45.6 °C.

### 8.2 Energy multiplier below the lower critical temperature (script L2)
f = 1 + m × k × (LCT − T_eff) when T_eff < LCT, otherwise f = 1. Here k = 0.02 per °C (BeefResearch Canada) or 0.018 per °C (1 % per °F, the NDSU form); m is the share of the total energy need that scales with cold (maintenance), 1.0 as a conservative upper bound, perhaps 0.8 in practice (the 0.8 is **ASSUMED**, not sourced).
Worked example: dry heavy-coated cow, LCT −8 °C, T_eff −26.04 °C: f = 1 + 0.02 × 18.04 = **1.361** (+36 %). With k = 0.018: 1.325. With m = 0.8: 1.289. Table (heavy dry coat k = 0.02, with 0.018 and m = 0.8 variants; wet coat LCT +15 °C):

| T_eff °C | heavy dry, k .02 | k .018 | m = 0.8 | wet coat |
|---|---|---|---|---|
| −10 | 1.040 | 1.036 | 1.032 | 1.500 |
| −15 | 1.140 | 1.126 | 1.112 | 1.600 |
| −20 | 1.240 | 1.216 | 1.192 | 1.700 |
| −26 | 1.360 | 1.324 | 1.288 | 1.820 |
| −30 | 1.440 | 1.396 | 1.352 | 1.900 |
| −35 | 1.540 | 1.486 | 1.432 | 2.000 |

The wet coat column is the finding to remember: a wet-coated cow at −10 °C (f = 1.50) needs about as much extra energy as a dry heavy-coated cow at −35 °C (f = 1.54). Appetite ceiling: if intake can rise at most 25 % (top of the cited 2 to 25 % range), hay alone fails when f > 1.25, i.e. at T_eff = −8 − 0.25/0.02 = **−20.5 °C** (−21.9 °C with k = 0.018) for a dry heavy coat, and at +2.5 °C for a wet coat. Plot P07.
**Unit note (C-A02-8).** NDSU states "increase the energy density (TDN) of the diet by one per cent for each degree below the LCT" and works an example "five degrees below the LCT" giving "nine per cent TDN". Five °C is nine °F, so 9 points follows only if "degree" means °F (5 × 1.8 = 9). The same example also adds percentage **points** to a 50 % TDN diet (50 → 59), which is an 18 % relative rise, while BeefResearch states a relative 2 % per °C on energy requirement. These readings differ; both are secondary. This chapter treats the multiplier as relative on energy need and flags the ambiguity.

### 8.3 One animal, one cold day (script L3)
Base dry-matter intake DMI0 = BW × (intake fraction). Oklahoma State measured 2.18 to 2.50 % of cow body weight for gestating cows fed hay; use 2.2 % (ASSUMED as the working value inside that range). Energy supply per kg of dry matter: hay TDN 55 % and barley TDN 80 % are **ASSUMED** typical values (a feed test replaces them); dry-matter fractions as fed: hay 88 %, grain 88 % (ASSUMED).
Worked example: 500 kg cow, T_eff −26.04 °C. DMI0 = 11.00 kg DM. Need = 11.00 × 1.3608 = 14.97 kg DM of the same hay. Ceiling = 11.00 × 1.25 = 13.75 kg. Shortfall 1.219 kg hay DM = 0.670 kg TDN. Replace with barley: 0.670 ÷ 0.80 = 0.838 kg DM = **0.95 kg as fed**. BeefResearch's grain rule of thumb is 0.45 kg extra grain or pellets per 5 °C below −20 °C at midday; at −30 °C that is 0.9 kg, at −35 °C 1.35 kg (script L3). The two methods agree to roughly the same order of size but use different temperatures (effective vs midday air), so treat each as a starting point, then judge from body condition. Introduce grain gradually over several days.

### 8.4 Season hay budget, losses and stack volume (script L4)
Per head per day, as fed: A = DMI0 × f̄ ÷ d, where f̄ is the average multiplier over the season and d the dry-matter fraction of hay. Fed per day: F = A ÷ (1 − w), w = feeder waste. Season per head: S1 = F × days. Store required: Z = N × S1 × (1 + r) ÷ (1 − s), with N animals, reserve fraction r, storage loss s (ASSUMED 5 %).
**Illustrative climate mix** (NOT Alberta normals; replace from your own thermometer records): 60 % of days at or above LCT (f = 1), 25 % at T_eff −14 °C, 10 % at −25 °C, 5 % at −34 °C: f̄ = 0.60 + 0.25 × 1.12 + 0.10 × 1.34 + 0.05 × 1.52 = **1.090**.
Worked example: 20 cows of 500 kg, 180 days, w = 15 %, r = 10 %, s = 5 %: DM 11.99 kg/day; as fed 13.62; fed 16.03 kg/day; season **2,885 kg per head**, 57.7 t for the herd; store required **66.8 t**.
Effect of the feeder (same herd, script): waste 5 % → 51.6 t fed; 15 % → 57.7 t; 20 % → 61.3 t; 40 % → 81.8 t. Going from a basket feeder to unrolled hay (40 %) raises the need by 58 % (1/0.60 ÷ 1/0.95). Combined waste and storage loss: 1/(0.85 × 0.95) = **1.238 kg stored per kg actually eaten**.
Stack volume: V = mass ÷ density. For 66.8 t: at 150 kg/m³ 445 m³; at 110 kg/m³ 607 m³; at 80 kg/m³ 835 m³. **All three densities are ASSUMED**; measure by weighing a sample bale and measuring its dimensions, and by measuring the stack (§7 step 2).

### 8.5 Carrying capacity and what to remove (script L4)
N_max = Z_store ÷ [S1 × (1 + r) ÷ (1 − s)]. Per head with reserve and storage loss: 3,341 kg. Worked example: 30 t of stored hay carries 8.98 cows, i.e. **8 whole animals** with the reserve; 12 of 20 must be sold, eaten or found other feed.

| stored hay | cows carried | removed from a herd of 20 |
|---|---|---|
| 20 t | 6.0 | 15 |
| 30 t | 9.0 | 12 |
| 45 t | 13.5 | 7 |
| 60 t | 18.0 | 3 |
| 67 t | 20.1 | 0 |

(The table rounds "carried" to one decimal, so 8.98 prints as 9.0 while the floor is 8.) The relationship is linear: each tonne is about 0.30 cow of carrying capacity at these assumptions. If the store is short, closer shelter, a better feeder and a dry coat all reduce the need by percentages, but **only removing animals changes it by whole animals.**

### 8.6 Water, snow and the heat cost of melting (script L5)
Water need, cattle: WVU Extension gives "one gallon of water per 100 pounds of body weight per day in winter" for non-lactating animals = 8.35 L per 100 kg (script). A 500 kg cow: **41.7 L/day**, which sits within the 22 to 75 L/day range stated for beef cattle by the Government of Saskatchewan (sheep 9 to 13 L, horses 35 to 50 L). Twenty cows: 835 L/day; a three-day tank with 15 % margin = 2.88 m³.
Snow: fresh snow at 100 kg/m³ (ASSUMED) needs 0.417 m³ per cow-day, so 20 cows need 8.3 m³ of soft snow per day: at 0.2 m depth that is 42 m² of undisturbed snow per day. Government of Saskatchewan: studies in Alberta found beef cows eating snow showed no loss of production compared with cows drinking liquid water, similar for dry ewes; water is still required where snow is thin or crusted; lactating cows and ewes need liquid water; horses need liquid water, and "it can take six to ten times as much snow" so 40 L for a horse is 2.4 to 4.0 m³ of snow at the assumed density. Heat cost, upper bound, textbook constants (334 kJ/kg to melt, 4.186 kJ/kg/K, body temperature 38 °C; ASSUMED here): warming 41.7 L from 0 °C to body temperature costs 6.6 MJ whether drunk or melted; melting snow first adds **13.9 MJ**. The cited Alberta studies found no performance loss, so 13.9 MJ is a ceiling on the heat cost, partly offset by fermentation heat, not a predicted loss. It is worth knowing for the animals that are already short of energy: in the worst weeks, give liquid water to those animals.

### 8.7 Windbreak size (script L6)
Sheltered length L = (8 to 10) × h. Worked example: h = 2.4 m: 19.2 to 24.0 m downwind. Porosity 25 to 33 % open (BeefResearch Canada). To shelter a herd standing in a strip, length the fence along the strip and set the animals within the L zone, not beyond it. Solid walls were not compared in the source read; they are not recommended here because of eddies (reasoned).

### 8.8 Other classes by size (script L7; ASSUMED scaling)
Relative maintenance by body weight to the power 0.75 against a 500 kg cow: ewe 70 kg 0.229; calf 200 kg 0.503; horse 500 kg 1.000. Planning dry-matter intake as a percentage of body weight (ASSUMED, from general practice, not read this run): cow 2.2 %, ewe 2.5 %, horse 2.0 %, calf 2.5 %. As fed per day with hay at 88 % dry matter: cow 12.5 kg, ewe 1.99 kg, horse 11.4 kg, 200 kg calf 5.7 kg (script). No cold multiplier is applied to sheep or horses because no source on their critical temperatures was read; sheep in full fleece and well-fed horses are often described as cold-hardy but that is not source-checked here. Track their body condition and increase feed from experience.

## 9. Resource use
- **Hay:** 2.9 t per 500 kg cow per 180-day season under the illustration (§8.4); the herd's whole 66.8 t.
- **Grain or concentrate:** about 1 kg per cow per day in the worst days (§8.3); for 20 cows about 20 kg/day on such days.
- **Water:** 42 L per cow per day; snow 0.42 m³ per cow per day.
- **Labour:** feeding and water checks daily, windbreak building before the cold; a two-person team can run about 20 cows (reasoned, not sourced).
- **Material:** windbreak posts, slats, feeder steel or poles, bedding. Feeder choice moves hay use by up to 58 % (§8.4); the feeder pays for itself in the first season (arithmetic from §8.4, costs not valued).

## 10. Environmental limits
- **Wet and wind:** the sheltering benefit of a windbreak is greatest when it keeps the coat dry; sleet and freezing rain, which wet the coat, are the condition to prepare for (§2 item 4).
- **Cold range:** all sources read apply to cattle in good body condition with a dry coat; animals in poor condition, calves, and newborns are less able to cope (BeefResearch Canada notes cows and heifers that calve in poor body condition in winter are at increased risk, and hypothermia in calves is its own topic that was not read).
- **Altitude and latitude:** not addressed.
- **Heat of fermentation:** feeding late in the afternoon puts the fermentation heat in the coldest part of the night (NDSU release); no figure for the amount was read.
- **Snow quality:** soft, clean, untrampled, uncrusted snow only (Government of Saskatchewan).

## 11. Inspection and tests
- **Weekly body condition:** hand on ribs, hips, tailhead; record fat cover on the 1 to 5 or 1 to 9 scale your teacher uses. BeefResearch Canada refers to a 1 to 9 scale and cows at BCS ≥ 5 for the cold-weather guidance in one secondary source; the scoring chart itself was not read, so train with a person who knows it.
- **Cold-stress signs:** shivering, tucked-in or hunched posture, huddling, frost on ears, tail and teats (BeefResearch Canada pictured these; text details not all read). Remedy: wind and wet first, feed second.
- **Feed test:** laboratory analysis of hay for crude protein and energy (TDN) beats the assumed 55 %. BeefResearch Canada publishes a feed-test interpretation tool (not read).
- **Stack temperature:** push a rod into the stack and read it after five minutes. A stack that is hot or smells of burnt sugar or tobacco is heating (§15).
- **Water check:** twice daily, break ice, check that every animal can reach it, and that the snow is soft enough to eat.
- **Weight trend (optional):** if you can weigh, a loss of more than a few per cent in a month is the trigger to change the plan (threshold reasoned).

## 12. Failure modes and troubleshooting
| Symptom or event | Likely cause | Action |
|---|---|---|
| Cows lose condition in a cold snap despite eating all hay | Need above appetite ceiling (§8.2); hay low in energy | Add grain in small steps; windbreak; bedding; check coat is dry |
| Distended belly, weakness, no manure, off feed after a cold week on poor straw or old hay | Impaction from large amounts of low-quality forage (Alberta Farmer Express / NDSU) | Veterinary matter: stop adding low-quality bulk; give higher-quality forage or a little grain; ask for veterinary help; keep water available |
| Stack runs out early | Waste and storage loss larger than assumed; cold winter; more animals | Measure the stack weekly; reduce the herd now (§8.5); change feeder |
| Hay mouldy or dusty | Baled wet; stored damp | Do not feed to pregnant or young animals; do not use for people; see §15 |
| Coat wet or matted with manure | Rain, thaw, no bedding | Move to dry bedded area; the LCT rises to +15 °C (BeefResearch Canada) |
| Animals refuse snow, drink little | Snow crusted or hard; ice on tank | Open water twice daily; give liquid water to lactating and horses |
| Frostbite on ears, teats, testes | Extreme cold, wet, no bedding | Windbreak, dry bedding; check herd bulls too (NDSU release) |
| Feeder wastes more than planned | Wrong design; hay unrolled for days | Rebuild with sheeted bottom or cone (§4.1); feed one day at a time |
| Sudden rumen upset after grain | Concentrate increased too fast (BeefResearch Canada) | Return to the base ration and rebuild slowly; veterinary advice |
| Calves born into cold, unable to stand | Calving in winter without shelter | Dry shelter, dry bedding; hypothermia in calves is a veterinary matter; see §20 |

## 13. Record sheet (paper)
Columns: date; air temperature (°C); wind (km/h) and description; effective temperature (§8.1); coat condition (dry/wet); animals fed; hay withdrawn (kg or bales); grain (kg); water or snow; condition comments; stack remaining (kg or bales). Weekly totals; at season end compute hay used per head and divide by the estimated per-head season (§8.4) to give a correction factor for next year.

## 14. Maintenance
Repair feeders and windbreaks in autumn before the first hard cold. Replace slats broken by animals. Rebuild the water point and check the heater or insulation. Sweep out old hay and manure from the feeding area (disease and mould). Re-measure feeder waste each year: weigh the leftovers at a feed change. Keep records for the next year's budget.

## 15. Risks and hazards
- **Hay fires and heating in the stack:** hay stored too wet heats and can ignite. The usual moisture limit is commonly quoted around 15 to 20 % but was **not source-checked** here; the grain chapter's heat reasoning (A02 storage §8.5) applies. Do not store hay against a roof or in a building you cannot afford to lose; check temperature weekly; if a stack smells of burning, **stay out of the stack and keep air away from it** and get help; moving a smouldering stack can ignite it.
- **Mould and mycotoxins:** do not feed visibly mouldy hay or grain to people; the feed may be dangerous to animals (BeefResearch Canada has a mycotoxin section that was not read). Veterinary question.
- **Impaction and bloat and acidosis:** see §12; changes in diet must be gradual.
- **Animals:** bulls, cows with calves and cornered animals injure people. Work from a gate or a feeding barrier; do not enter a pen alone; do not work in snow without a way to call for help.
- **People:** frostbite and hypothermia in the carers; falls on ice; exhaustion. Two-person rule for the coldest days; carers eat and warm up before the animals are tended again.
- **Culling:** slaughter requires a clean method, a sharp knife and a plan to keep the meat cold, salted or dried. Not covered here.
- **Zoonotic disease:** handling aborted material, stillborn calves, and sick animals can transmit disease to people; wash hands and wear gloves; get medical advice. Not covered here.

## 16. Cross-references
- Vol02 Ch5 (livestock) and its fuller management sections: this chapter supplements.
- A02 draft power chapter (working animals' energy use, feed for work).
- A02 grain and root storage chapter (bins, respiration heat, root crops as feed, loss compounding).
- A02 seed-rate chapter (grain for the seed reserve is not feed).
- A01 (fuel and heat; wood), A03 (zoonoses, disease), A08 (rations and food planning for people).
- B03 Ch1 (cold, wind-chill, GDD) and B03 Ch6 (livestock overwintering, proposed) for regional detail; B03 Ch2 soil and water in the root zone.
- D06 (advanced agriculture, genetics and seed preservation): breed choice and selection for cold hardiness belongs there.
- Planned A02 chapters: harvest and threshing; meat, fish and dairy preservation; soil fertility and manure; seed saving beyond rate; collar and yoke fit.

## 17. Corrections and flags raised by this chapter (also in registers/CORRECTION-REGISTER.md)
- **C-A02-8** (source units): the NDSU "1 % TDN per degree" rule reprinted by Alberta Farmer Express reconciles with its own example only if degrees are °F; BeefResearch Canada gives 2 % per °C on energy requirement. Flagged; not used as a correction to any original.
- **C-A02-9** (source ambiguity): the NDSU example adds percentage points to a TDN density (50 → 59) while BeefResearch gives a relative rise in requirement. Flagged.
- **C-A02-10** (Vol02 Ch5): not yet compared line by line with the original text; see §20.

## 18. Illustrations
- A02-P07 Energy need vs effective temperature (dry heavy coat and wet coat) with appetite ceiling and −20.5 °C deficit line, plotted by review/calc/a02_livestock_make_figures.py: development/illustrations/A02/A02-P07-cow-energy-vs-effective-temperature-20261203T230500Z.svg.
- A02-P08 Windbreak fence height, porosity and sheltered length: development/illustrations/A02/A02-P08-windbreak-porosity-and-sheltered-length-20261203T230500Z.svg. Both original monochrome SVGs, rendered and viewed in Chromium, one overlap fixed in each; XML valid; not print-proofed.
Still needed (not yet drawn): feeder cone/basket section with dimensions; a hay-stack cross-section for volume measurement; a body-condition palpation chart (needs a source and an illustrator with animal-science review).

## 19. Sources (read 2026-12-03 via page scraper unless noted; none as a primary PDF)
- BeefResearch Canada, "Winter Management of Beef Cattle", https://www.beefresearch.ca/topics/winter-management-of-beef-cattle/ — LCT table (Table 1), intake +2 to 25 % (Table 2 citing NRC 1981), 2 % per °C, grain rule of thumb, windbreak porosity 25 to 33 % and 8 to 10 × height. Sections on water access, forage quality, mycotoxins, body condition were listed but not read in full.
- NDSU Extension release reprinted at Alberta Farmer Express, "Consider feed requirements for beef cattle during cold weather" (published 2022-12-31), https://www.albertafarmexpress.ca/livestock/consider-feed-requirements-for-beef-cattle-during-cold-weather/ — LCT 18 °F (−8 °C), −6 °F (−21 °C) for well-adapted mid-gestation cows, 1 % rule, example, impaction, feeding late afternoon, bedding, frostbite. Original NDSU publication not read.
- Government of Saskatchewan, "Snow as a Water Source", https://www.saskatchewan.ca/business/agriculture-natural-resources-and-industry/agribusiness-farmers-and-ranchers/livestock/livestock-and-water-quality/snow-as-a-water-source — water per day by species, snow for cattle and sheep, horses 6 to 10 × volume.
- Oklahoma State University Extension, "Hay Feeder Design Effect on Hay Waste", https://extension.okstate.edu/fact-sheets/hay-feeder-design-effect-on-hay-waste — waste by feeder, DMI 2.18 to 2.50 % of cow weight (read as excerpt in search results, not the full page).
- University of Missouri Extension G4570, "Reducing Losses When Feeding Hay to Beef Cattle" — 40 % or more for unrolled multi-day supply (search excerpt only).
- WVU Extension, "Winter Watering for Livestock" — 1 gallon per 100 pounds per day (search excerpt only).
- Environment Canada wind-chill formula: recalled from memory and cross-checked against the NDSU example (−26 °C); the Government of Canada page was not read.

## 20. Verification status
Draft. Calculation-checked by the author's script (28 assertions pass; the script and its output are in review/calc/). The sources above support the figures marked, via secondary reading. **Unverified:** TDN and dry-matter fractions, hay and snow densities, storage-loss and reserve fractions, m = 0.8, the wind-chill proxy for cattle, the intake percentages for sheep, horses and calves, the Kleiber scaling use, hay moisture limit for fire, bedding quantity, labour figures, the cone-feeder dimensions, the 180-day season and the illustrative cold mix. The Vol02 Ch5 original was not compared. No second-person re-run, no field test, no specialist (animal-science, nutrition, veterinary) review. **Not specialist-reviewed.** Nothing here is practically tested or publication-approved. Veterinary topics (impaction, bloat, hypothermia in calves, mycotoxins, zoonoses, slaughter) are deliberately limited to precautions and are marked for specialist review.
