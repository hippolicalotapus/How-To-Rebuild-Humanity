# B07 Chapter 4: Water through the dry season: ponds, sand rivers, wells and covered stores

Volume B07 Savanna. Chapter status: complete draft, written 2026-12-05 by task T2. Not specialist-reviewed, not field tested, not checked by a hydrologist, a dam engineer, a public-health officer or anyone who has kept a pond through a savanna dry season. The pit-pond sizing is carried from draft D1 (`development/B07/B07-ch1-20261204T010000Z-dry-season-water-storage-savanna.md`); the sand-river, well and cistern sections are new and have no draft behind them. Arithmetic was run in `manuscript/B07/calc/ch04_ch05_calc.py` (output `ch04_ch05_calc.out.txt`). Almost every number that depends on place is an assumed planning value, tagged `[UNVERIFIED]`; the list, safety-critical items first, is in section 22. Local knowledge outranks this chapter: people who have kept water here through many dry seasons know which sand holds water, which soil leaks and how far the rains can be trusted.

## Purpose and when to use this chapter

Use this chapter when the rains have ended or are about to end and you must hold water, or find it, for months with almost no rain. It does six things:

1. It works out how much water people, stock and garden will use between the last rain and the next, and how much extra the dry season will take from the store.
2. It helps you choose among four kinds of store: an open pit pond, water held in the sand of a dry river bed (scoop wells and sand dams), a hand-dug well, and a covered cistern.
3. It shows how to measure rain, evaporation and seepage on your own site, because the numbers in any book are only a starting point.
4. It sizes and builds a pit pond with a bund, spillway, silt trap, fence and a trough outside the fence, and says plainly when not to build one.
5. It tells you how to draw water without fouling it, and how to make it safe to drink.
6. It gives a weekly plan line and a ration rule, so you find out in the fourth week that the store is falling too fast, and not in the twentieth.

Chapter 2 holds the first-day emergency tiers and a short form of the ration rule. Chapter 3 gives what a working body needs. Chapter 6 deals with mosquitoes in stored water. Dry-country wells in detail and travel between water points are in B08. Drug doses are not given anywhere in this chapter.

## 1. Safety warnings (read first)

1. **Never go down a well, pit or trench alone, and never enter one that has not been aired.** Sand and wet soil cave without warning, and a hole can hold gas that makes you faint before you feel unwell. Dizziness, headache, yawning or sudden weakness at the lip or in the hole: get out or be hauled out at once. A flame is not a safe test for bad air (A06 ch 4). Rope, harness, a watcher at the top, and no flame.
2. **A pit deeper than a person's chest with steep sides can bury a digger.** Cut sides no steeper than the slopes in section 9, keep spoil and tools at least 1 m back from the edge, do not undercut a bank, and stop work in or after heavy rain `[UNVERIFIED distances; A06 ch 4 governs]`.
3. **A bund holds back a weight of water that can kill people downstream.** If it fails, the water goes down the valley in minutes. Do not build a bund above houses, a road, a school, a field of people or another store. Do not build one higher than about 3 m without someone who has built dams `[UNVERIFIED; D1 set 5 m as an outer limit and A06 ch 4 sets about 3 m for the cold-country baseline]`. When in doubt, dig into the ground and do not build up from it.
4. **Open water is a drowning risk for children and for weak or confused adults.** Fence it, give it a shallow ramp for climbing out, and keep one rope and one pole at every pit and pond.
5. **Do not drink untreated water from a pond, a scoop hole or a shallow well.** It is warm, slow, shared with animals and often with people. Clear it, then boil it for 1 minute (3 minutes above 1 000 m, or when unsure of height and fuel allows), or use plain unscented household bleach, 5 to 9 %, 2 drops per litre of clear water or 4 drops per litre of cloudy, coloured or very cold water, stir, wait 30 minutes (60 if cloudy or cold), and smell for a faint chlorine smell, as in A01 ch 3, which governs `[UNVERIFIED here; carried from A01 ch 3]`. Boiling and bleach do not remove salt, chemicals or algal poisons. Never drink water with a green or blue scum, a sheen or a chemical smell.
6. **Never mix bleach with anything but water, and keep it where children cannot reach it.** A01 ch 3.
7. **Do not cut drinking water below the survival figure to save stock or garden.** The order of cutting is in section 14: stock first, garden next, then washing and cooking, and only last drinking, and plan to move people before you reach the last step.
8. **Heat illness kills diggers.** Dig and haul in the cool hours, with water and shade at the pit (chapter 3). A crew working a deep, windless pit at midday is working in an oven.
9. **Never build a pond that cannot fill.** If section 8.6 says the catchment cannot supply the volume in one wet season, do not dig it. Move people and stock toward water instead (chapter 2, chapter 10).
10. **A pond's water is for the people and animals who live above it and below it.** Water kept by one household can be the only water for a neighbour. Agree who may draw, and when, before the dry season (chapter 10), and do not seal off a dry river bed that others are using.

## 2. Prerequisites and cross-references

- This volume: ch 1 (the savanna year, how to keep the rain gauge, the water-level log and the dry-season length you will plan against; section 7 and section 8.3 there); ch 2 (first-day water, emergency tiers, ration rule in short form); ch 3 (what a working person drinks and how heat limits digging); ch 5 (the water reserve and refuge for fire); ch 6 (mosquitoes, wet-season diarrhoea, latrines and water); ch 8 (stock water and moving stock); ch 10 (who draws water, and when to leave); ch 11 (clay, thorn, gourds, containers); ch 12 (the cards and log forms in this chapter, repeated).
- A01 ch 2 (water supply and well safety) and ch 3 (making water safe: boiling times and bleach doses). A03 ch 1 (disinfectants), ch 4 (rehydration), ch 5 (sanitation and latrines; keeps a toilet away from water). A05 ch 3 (windmills and lifting water). A06 ch 4 (wells, pumps and cisterns: linings, curbs, gas and shoring, the cold-country spillway rule). A07 ch 5 (surveying and levelling) and ch 4 (units). Water-engineering notes under A05 for spillways and channels.
- Neighbours: B08 (hand-dug wells in detail, rock catchment, travel between water points); B06 (water in the rains); B05 (rain storage in dry-summer country); C08 (drought lasting years); C09 (flood as a catastrophe).

## 3. Materials and tools, with local substitutes

| Need | Best | Local substitute |
|---|---|---|
| Straight-sided container for a rain gauge | Tin or bucket with vertical sides | Any tube or cylinder with the same width top to bottom; a section of bamboo with a closed node |
| Depth stick | Marked pole | Straight pole marked in 10 cm bands with cuts and charcoal, set on a stone base |
| Pan for evaporation | Flat-bottomed metal basin about 1 m across, 20 to 25 cm deep | A clay or tin basin of any known width; a cut oil drum; a lined scrape in the ground (reads poorly) |
| Levelling | Water level, A-frame, line level | Clear tube or hose of water (A07 ch 5), A-frame with plumb line |
| Measuring rope | 20 m cord, knotted every 1 m | Any cord marked against a known length (A07 ch 4) |
| Digging | Spade, pick, hoe, buckets | Digging stick, broad blade, hide or basket for carrying, calabash |
| Clay for lining | Fine clay soil | Termite-mound clay (works well and carries little stone; test it, ch 11), pot clay, pond mud from a known good clay |
| Rammer | Wooden beater | Heavy log with handles, driven cattle, trampling feet |
| Fence | Thorn bush or stakes and wire | Stakes and thorn branches piled 1 to 1.5 m high, hedge of live thorny plants over years |
| Lining for wells | Fired brick, concrete rings | Stone laid dry or in lime or clay mortar; fired clay rings; woven withy lined with clay (a short-lived curb) |
| Rope, bucket, windlass | Bucket on a rope | Calabash, skin bag, clay pot with a rope round the neck; a windlass from a log with a handle |
| Filter | Slow sand filter | A bed of 1 m of clean coarse sand beside the pond (section 15), a clay pot filter (A04 ch 3) |
| Treatment | Pot for boiling, bleach | A01 ch 3 substitutes |
| Cistern cover | Roof or slab | Thatch on poles, woven mat, earth over stout poles, planks (reduces evaporation; does not stop mosquitoes unless sealed) |

Chapter 11 says how to puddle and use clay and how to make containers. A05 ch 3 and A06 ch 4 carry pumps and lifting.

## 4. Region data: what the dry season does to open water

Every figure in this section is typical, assumed and replaced by your own measurement.

| Quantity | Typical range in the savanna belt | Source and status |
|---|---|---|
| Dry season length | 3 to 8 months with almost no rain; the worked example uses 210 days | Chapter 1 gives the field method; `[UNVERIFIED]` |
| Pan evaporation in the dry season | 5 to 10 mm a day; 7.5 mm is used here | Assumed, `[UNVERIFIED]` |
| Pan coefficient (pan reading to open-water loss) | 0.35 to 0.85 for standard pans in irrigation use; 0.7 assumed here | FAO Irrigation and Drainage Paper 56 gives the range for evapotranspiration, not ponds; the value for a pond is `[UNVERIFIED]` |
| Evaporation from a pond | 0.7 × 7.5 = 5.25 mm a day, or about 1.1 m over 210 days | Computed from the assumptions |
| Seepage through the floor and sides | 1 to 10 mm a day; 5 mm assumed (clay under 1 to 5; sand over 20 and unusable) | Assumed bands, `[UNVERIFIED]`; measure it (section 7) |
| Runoff from a rain-fed catchment | 5 to 20 % of the rain that falls in a season; the example uses 5, 10 and 20 % at 700 mm | Assumed, `[UNVERIFIED]`; measure after storms |
| Household water | 15 L a person a day is the Sphere average; 7.5 L basic; 2.5 to 3 L survival | Sphere figures read from a mirror of the text on 2026-12-04; not compared with the current handbook `[UNVERIFIED]` |
| Livestock water | 30 L a day for a cow in the example | Assumed; chapter 8 gives the working figure `[UNVERIFIED]` |
| Working adult drinking in heat | 6 to 8 L a day | Chapter 3 `[UNVERIFIED]` |

Two lessons come out of these numbers and shape everything below.

First, **an open pond loses a large part of what it holds.** In the worked example in section 8, a pond big enough to see 150 people and 40 cattle through 210 days must hold about 2 070 m³ in order to deliver 725 m³, because about 1 290 m³ goes to evaporation and seepage. Almost two-thirds of the water you dig for is lost.

Second, **a store that is deep and compact beats one that is wide and shallow.** Evaporation and seepage follow the area; the useful water is the volume. A cistern or well that is covered or underground loses almost nothing to the sky.

## 5. Principles in six lines

1. **Storage must bridge the dry season.** Storage needed = daily demand × dry days + losses + a margin. Your first year of records is one sample, so plan for the longest dry season anyone remembers, and add at least 30 days (chapter 1, section 8.3).
2. **Deep and compact beats wide and shallow.** Table 3 shows it.
3. **The best store is the one that loses least:** water in sand, water in a covered tank, water in a lined well. An open pond is the cheapest to start and the most wasteful to keep.
4. **Seepage is the loss you can change.** Puddled clay can cut it by a factor of five; digging deeper cannot.
5. **All stored water is dirty until treated, and all open water breeds mosquitoes.** Keep animals out of the supply, draw through sand, treat what you drink, and read chapter 6.
6. **Measure, then trust.** One year of rain, pan and level readings turns a guess into a plan. Until then build small, in stages, and keep the ration rule ready.

## 6. Choosing a store: four options and the rule for choosing

### 6.1 Open pit pond

A pit dug below ground, with a bund built from the spoil on the downhill side, an inlet channel, a silt trap, a spillway, a fence and a trough outside the fence. Best for stock and garden water where clay soil holds it and where one wet season's runoff can fill it. Worst for drinking water. Section 8 onwards.

### 6.2 Water held in a sand river

In many savannas a river that is dry on top still holds water in the sand of its bed for weeks or months after the flow has stopped. Sand stores water in its pores, and a layer of sand over rock or clay is a natural tank that has a roof of sand against evaporation. Two ways of using it:

- **Scoop well** (section 10): a hole dug into the bed, to the damp or wet sand, from which water seeps in. Needs no building.
- **Sand dam** (section 11): a low wall of stone and clay, built across the bed onto the rock or clay below, which makes the sand behind it hold more water for longer. Needs a good deal of labour and some skill.

Best for people-only water and for small stock numbers where a suitable river bed exists. It loses very little to evaporation once the water table is below the surface. It carries risks of its own: floods that can bury a scoop hole and sweep away a wall, and pollution from every animal that uses the bed.

### 6.3 Hand-dug well

A shaft dug and lined down to ground water, covered at the top, with a bucket or pump. For construction and safety see A06 ch 4 and B08. In savanna a well is best sited at or beside a sand river, at the foot of a slope where water collects, or beside a pond to drink what the pond's seepage has filtered through the soil (section 12.4). Wells get deeper to hold water at the end of the dry season: dig in the dry season, when the water table is lowest and you can see how low it goes.

### 6.4 Covered cistern

A sealed tank or lined pit with a roof, filled by roof runoff, a channel from a bare catchment or by carrying. A small volume of water can be kept clean and cool through a dry season with almost no loss. A cistern is limited by what fills it: a 60 m² roof delivers about 34 m³ from 700 mm of rain (60 × 700 × 0.8 ÷ 1000, the A06 roof-catch rule `[UNVERIFIED]`). That is the dry-season drinking water of about 10 people at 15 L, and nothing for stock. So a cistern serves a household and a pond serves a community.

### 6.5 The rule for choosing

1. **Drinking water for people:** prefer a well or scoop well, then a covered cistern, then water drawn through sand from a pond. An open pond straight from the bund is the last choice.
2. **Water for stock and garden:** a pit pond, a scoop well with a trough, or the sand itself.
3. **Always combine.** A pond for stock and garden, a small covered tank or protected well for drinking, is the common arrangement D1 reached. A sand river and a pond can back each other up.
4. **If there is no clay and no suitable bed, and a pond would seep at over 20 mm a day** (section 7.3), do not dig a pond. Choose another store, move stock to where water is, or line the pit with clay brought from elsewhere only if the haul is short.
5. **If you cannot say how you would fill it in one wet season, do not dig it.**

## 7. Measuring on your own site

### 7.1 Rain gauge and depth stick

A straight-sided container set upright in the open, away from trees and walls, with its rim about 30 cm above ground. Rain depth in mm equals the water depth in mm. Read it every morning at the same time, pour out, record (chapter 1, section 7.1). A depth stick is a straight pole marked in 10 cm bands and set upright in the pond or scoop hole on a stone base; read to the nearest 1 cm daily. Both go in the log (section 16).

### 7.2 Evaporation pan

Set a flat-bottomed basin of known width, about 1 m across and 20 to 25 cm deep, on a wooden grid 10 cm above ground in an open place, filled to a mark about 5 cm below the rim. Each day read the level with a ruler, record the drop, add the rain from the gauge, and refill to the mark. **Epan (mm a day) = water level drop + rain.** Guard it against animals and birds with a thorn fence. An improvised pan is untested against a standard pan, so treat the result as plus or minus 30 % `[UNVERIFIED]`. Keep a record of both the pan reading and the open-water depth fall on the pond itself; after one season they give your own coefficient.

Worked example: Epan = 7.5 mm a day. With the assumed coefficient of 0.7, evaporation from the pond is 0.7 × 7.5 = 5.25 mm a day, or 1.1 m over 210 days.

### 7.3 Seepage drop test

1. Dig a test pit about 1 m × 1 m × 1 m at the level of the planned pond floor, at two different spots. If the soil changes with depth, dig one to the full depth.
2. Keep it full for 24 hours, so the soil around it is wet. Re-fill whenever it drops.
3. Fill to a mark. Cover it with a sheet of bark or boards so that sun and wind do not evaporate it. Read the level drop over the next 24 hours.
4. **Drop in mm a day = seepage.** If you cannot cover it, subtract the pan evaporation times coefficient (Kp × Epan) from the drop.
5. Judge: **1 to 5 mm a day is suitable; 5 to 20 means line it with puddled clay; over 20 means do not dig an open pond here** `[UNVERIFIED planning bands, not standards]`.

Worked example: an uncovered test pit drops 17.25 mm in a day with evaporation of 5.25 mm; seepage is 17.25 − 5.25 = 12 mm a day. Line it, or choose another site.

Also dig a pit of 3 m depth at the planned floor and look at the soil layers: clay is good, sand and gravel are bad, rock stops digging and cannot be lined.

### 7.4 Levelling and the catchment

Use a water level or A-frame (A07 ch 5) to peg contours every 5 m round the site and to find what land drains to it. Catchment area comes from a pegged outline and the 20 m rope. A 20 m by 20 m grid of depths gives volume by the mean-of-corners rule: each square's volume is the mean of the four corner depths times 400 m² `[UNVERIFIED rule; FAO training page, not read in full]`.

### 7.5 What a measurement cannot tell you

One wet season is one sample. A year of good rains makes a pond look safe; a year of poor rains empties it. Two readings will not catch a gust, a hole in a bund, or a clay seam that opens when the soil dries. The tests above come within plus or minus 30 % at best.

## 8. Sizing a pit pond

### 8.1 The method

- Daily demand D (m³ a day) = (people × L per person per day + animals × L per animal per day) ÷ 1 000.
- Season demand = D × dry days.
- A pit with a flat square floor of side b (m), depth d (m) and side slope z (horizontal per 1 vertical, here 2.5) has a top side of b + 2·z·d.
- Floor area A1 = b²; top area A2 = (b + 2·z·d)².
- Volume V = (d ÷ 3) × (A1 + A2 + √(A1 × A2)).
- Surface area at water depth h: A(h) = (b + 2·z·h)².
- Daily evaporation E = A × Kp × Epan ÷ 1 000 (m³); daily seepage S = A × s ÷ 1 000 (m³, s in mm a day).
- Each day the store falls by D + E + S, and A is recalculated from the new level.

**Seepage in this model is counted on the surface area only.** Real seepage acts on the whole wetted floor and slopes, which is larger, so the model understates it `[UNVERIFIED]`. The seepage test must be done on real geometry and its result used generously.

### 8.2 Worked example

150 people at 15 L, 40 cattle at 30 L, 210 dry days. D = (2 250 + 1 200) ÷ 1 000 = 3.45 m³ a day. Season demand = 3.45 × 210 = 724.5 m³ (people alone 472.5 m³).

For a 12 m floor and 4 m depth at z = 2.5: top side = 12 + 2 × 2.5 × 4 = 32 m; top area 1 024 m²; V = (4 ÷ 3) × (144 + 1 024 + √(144 × 1 024)) = 1.3333 × (144 + 1 024 + 384) = 2 069 m³. On day 1 evaporation is 1 024 × 5.25 ÷ 1 000 = 5.38 m³, seepage 1 024 × 5 ÷ 1 000 = 5.12 m³, demand 3.45 m³: 13.95 m³ gone on the first day, 0.67 % of the store.

### 8.3 Table 1: smallest pond that lasts 210 days (computed, 0.3 m left as unusable bottom)

| Depth d | Floor side b | Full volume | Top side | Evaporation + seepage lost | Share of all water drawn off lost to evaporation and seepage |
|---|---|---|---|---|---|
| 2 m | no solution up to b = 80 m | none | none | exceeds store | none |
| 3 m | 29 m | 4 053 m³ | 44 m | 1 564 + 1 490 = 3 054 m³ | 81 % |
| 4 m | 12 m | 2 069 m³ | 32 m | 659 + 628 = 1 287 m³ | 64 % |
| 5 m | 5 m | 1 792 m³ | 30 m | 533 + 508 = 1 041 m³ | 59 % |

Read it: the community uses 724.5 m³, but a pond has to hold 1 790 to 4 050 m³. A 2 m deep pond cannot last the season at these inputs, whatever its size. The 5 m pit is the smallest by volume but 5 m of loose wet soil with a digger at the bottom is the most dangerous hole in this chapter: the 4 m pit is the compromise (warning 2).

Digging 2 069 m³ at an assumed 2 m³ per person-day is about 1 035 person-days `[UNVERIFIED digging rate]`. Spoil swells when dug: about 2 586 m³ loose if it swells a quarter `[UNVERIFIED]`. Do not take this job on unless the labour exists. Build in stages: dig the deep core first, widen later, and use the pond for stock and garden before the drinking supply depends on it.

### 8.4 Table 2: how much seepage and heat change the size (smallest floor side b, metres, 210 days; volume in brackets)

| Seepage mm a day | d = 3 m | d = 4 m | d = 5 m |
|---|---|---|---|
| 1 | 15 m (1 575 m³) | 7 m (1 289 m³) | 2 m or less, search floor (1 312 m³) |
| 5 | 29 m (4 053 m³) | 12 m (2 069 m³) | 5 m (1 792 m³) |
| 10 | no solution | 29 m (6 217 m³) | 11 m (3 022 m³) |

At 5 mm of seepage and 4 m depth: pan evaporation of 5.0 mm a day needs b of 9.5 m; 7.5 mm needs 12 m; 10.0 mm needs 15.5 m. **Cutting seepage from 5 to 1 mm a day cuts the pit from 2 069 to 1 289 m³, or 38 %.** Lining is worth more than extra digging, and hot, windy sites are worse.

### 8.5 Table 3: pit volume V (m³) for z = 2.5

| d \ b | 5 m | 10 m | 15 m | 20 m |
|---|---|---|---|---|
| 2 m | 217 | 467 | 817 | 1 267 |
| 3 m | 525 | 975 | 1 575 | 2 325 |
| 4 m | 1 033 | 1 733 | 2 633 | 3 733 |
| 5 m | 1 792 | 2 792 | 4 042 | 5 542 |

Use: take the volume you need from Table 1 or the sum in section 8.1, with your measured pan and seepage figures, and read the cheapest cell above it at the greatest depth you can safely dig. Add 20 % to the floor side for the first year `[UNVERIFIED]`.

### 8.6 Can it fill? Catchment to fill the pit in one season

Water arriving = rain (m) × catchment area (m²) × runoff fraction C. For a pit of 2 069 m³ and 700 mm of rain in the season: C = 0.05 needs 5.9 ha of catchment; C = 0.10 needs 3.0 ha; C = 0.20 needs 1.5 ha (1 ha = 10 000 m²). These runoff fractions are assumed. Measure the inflow after storms (the rise in the depth stick, times the area at that level) and enlarge the catchment or shrink the pit. The catchment has also to fill the silt trap and wet the clay, and it must not be so large that the spillway cannot pass its flood (section 9.4). **Rule: if you cannot get about half the full volume in a normal wet season, the pond is too big for its catchment.** Do not dig it.

## 9. Building a pit pond

### 9.1 Choosing the site

1. A natural low point on firm, level ground with a large catchment above, not in a gully that floods violently, and not above houses, roads or neighbours.
2. At least 30 m from any latrine, the village midden or stock night enclosure, and not downslope of them `[UNVERIFIED, D1; A01 ch 3 and A03 ch 5 agree on 30 m]`.
3. Clay or clay-loam under the floor (test pits, section 7.3). No termite mound in the bund line and none on the floor.
4. Out of the main stock tracks, which will cave the banks.
5. Away from big trees, which have roots that open the clay and leaf litter that rots in the water.
6. As close to the settlement as these allow. A long haul wastes labour every day of the dry season.

### 9.2 Layout

Peg the top outline from the top side figure; mark the inlet channel, silt trap, spillway on undisturbed ground at one end, the bund line on the downhill side, the fence line 10 m outside the top edge, and the trough outside the fence. Check with the level that the spillway crest will be lower than the bund top by at least 0.5 to 1 m of freeboard `[UNVERIFIED]`.

### 9.3 Digging, spoil and slopes

1. Dig the deep core first. Cut slopes at 2.5 horizontal to 1 vertical or flatter; a slope steeper than this slumps in wet clay. If you have to dig steeper at the bottom, bench the slope with a ledge.
2. Throw the spoil on the downhill side as a bund, in layers of about 15 cm, beaten or trodden to compact each layer before the next goes on. Remove roots and sods from the bund base and key it to firm ground by digging a shallow trench along its footprint first. Do not pile loose soil against the slope that holds water.
3. Keep spoil at least 1 m from the edge and the digging crew's tools off the lip.
4. Work in the cool hours. Rotate crew, with water and shade at the pit (chapter 3).
5. One person watches the slopes and the crew at all times. Anyone who sees a crack parallel to the edge calls everyone out.

### 9.4 Spillway

A spillway is a wide channel on undisturbed ground at one end of the bund, never over the bund itself, lined with stone or tough grass, at the height of the full level, and wide enough to pass the biggest flood the catchment can send. **An undersized spillway is the commonest cause of bund failure** (D1 and A06 ch 4). A cold-country rule for sizing is Q (m³/s) = 1.7 × L × H^1.5 for a weir of length L (m) and depth of flow H (m) (A06 ch 4 `[UNVERIFIED for savanna storms]`). Savanna storms are short and violent, with flash floods: choose the width from the highest flood mark you can find in the gully, and make it wider than you think. Armour the exit with stones where the water drops back to the gully.

### 9.5 Silt trap and inlet

A shallow pit before the inlet, with a stone or gravel sill, catches the silt carried in by the first heavy storms. Clean it after the first storms and again at the end of the dry season. Silt that is not trapped fills a pond in a few seasons.

### 9.6 Lining with puddled clay

1. Finish digging, then trim the floor and slopes to a smooth face.
2. Mix clay with water to a dough, free of stones and roots. Spread 15 to 20 cm over the floor and the slopes up to the full-supply level.
3. Beat it with the rammer or drive cattle over it until it is dense and sealed. Keep it damp. A lining that dries before it is covered by water cracks and is worse than none.
4. Cover with a thin layer of sand or small stones to protect it from hooves and wind `[UNTESTED]`.

For the example pit: slopes of 4 sides at a slant of 10.77 m (4 × 44 ÷ 2 × 10.77 = 948 m²) plus a 144 m² floor give about 1 092 m², so 164 to 218 m³ of clay at 15 to 20 cm. That is a big haul: use the pit's own clay if it has it. Re-run the seepage test after lining.

### 9.7 Fence, trough and drawing point

A thorn or stake fence at 10 m from the top edge keeps animals from the banks. Stock drink at a trough outside the fence, filled by a trench or pipe from the pond, with a stone floor and a ramp so the trough does not turn to mud. People draw water from a stone platform, or better, through a sand bed beside the pond (section 15), and never dip from the bank.

### 9.8 First filling

Do not fill the pond to the spillway in the first year without watching it. Mark the level and walk the bund and the downstream face after every large storm.

## 10. Water in a sand river: scoop wells

### 10.1 Where the water is

In a sand river, water runs under the sand long after the surface is dry. It is deepest and lasts longest where the sand is thick, coarse and clean, where the bed narrows over rock, on the outside of a bend where the channel is cut deep, and downstream of a rock bar or where the river is stopped by a natural dyke. Signs of water: damp sand a hand's depth down, green plants at the edge, an old scoop hole used by the local people, and the places where elephants and cattle dig. **Ask the people who live there before you dig: they know which beds hold water and how long, and which beds taste bad or flood.**

### 10.2 Making a scoop well

1. Choose a place in the middle third of the bed, not against a bank, in the lowest line of the channel, upstream of any grazing place and of the settlement's latrines and washing place.
2. Dig a hole in the sand with a spade or hands, as wide as 1 m at the top, going down to damp sand. The water level is where the sand turns wet. Water seeps in; wait and watch.
3. Dig a few handbreadths below the water and let the sides slope. Sand slumps and fills it in; line it with stones or a ring of woven sticks or a bottomless drum when you can.
4. Draw it out in clear, cool hours, and let it refill. Use only what you need, and cover it with a mat of thorn or stones at night, so animals do not foul it.
5. Do not dig deeper than you can climb out of, alone. A deep scoop hole in loose sand can bury you (warning 1).

### 10.3 A clean scoop well

Dig a second hole 3 to 5 m away from the first, and use the first as a trough: this keeps animals from fouling your drinking hole. Fence your drinking hole with thorn branches. Draw by bucket on a pole, never by hand and never by the cup that touches the water.

Boil or bleach everything you drink (warning 5). Sand-filtered water from a scoop hole is clearer than pond water but is not safe untreated, because animals and people use the whole bed.

### 10.4 When a flood comes

A sand river can run in minutes from a storm far upstream (chapter 2, section 12). Stay out of the bed when storm clouds or lightning are upstream. After a flood, the old hole is buried and the sand has been reworked: dig again.

## 11. Sand dams

### 11.1 What a sand dam does

A low wall built across a seasonal river bed, from stone, clay or masonry, set into the rock or clay bed below the sand. Floods bring sand and silt down; the sand drops behind the wall, and the wall holds water in its pores. In time, the bed behind the wall fills with coarse sand and acts as a store with a natural cover. The water level can be raised for a long way upstream.

### 11.2 Arithmetic: how much water the sand holds

Volume of water = sand volume × drainable porosity. If drainable porosity is about 0.2 to 0.3 for coarse sand `[UNVERIFIED]`, then every cubic metre of sand holds 200 to 300 L of drainable water.

Example: a reach of 100 m of bed, 30 m wide, with 3 m of sand: 9 000 m³ of sand, holding 1 800 to 2 700 m³ when full. If only half is ever drawn `[UNVERIFIED]`, 900 to 1 350 m³ is usable. Compare the people-only demand of 472.5 m³ for 210 days in section 8.2: one such reach, filled and kept, would cover it with margin. This is why sand storage is attractive: it holds a similar volume to a pond and loses almost nothing to evaporation when the water table is below the surface `[UNVERIFIED]`.

### 11.3 When not to build one

- **When you do not have bedrock or hard clay in the bed** to key a wall into. A wall on sand leaks underneath and fails.
- **When the bed is mostly clay or silt**, which holds little drainable water.
- **When others downstream live on the same bed.** A dam that holds the water above takes it from the people below. Agree with them first.
- **When the flood is large and the wall is not.** A wall that is not keyed into both banks is cut round the end. A wall built higher than the sand it can hold fails in a flood.
- **When you cannot get the labour**: stone, clay and mortar make a wall of a few metres in a bed of 30 m a large job.

### 11.4 Method in outline

Local builders of sand dams build them in stages, raising the wall by a layer after each flood has brought sand up to the top. This reduces the load on any one wall and the labour in any one year. The steps are:

1. Choose a reach with a rock bar or clay layer, narrow banks that are rock or firm, and a clear gully upstream.
2. In the dry season, dig a trench across the bed down to the rock or hard clay, and a key into each bank.
3. Build the wall, from stone set in clay or lime mortar (A04 ch 3), with a vertical or stepped upstream face and a stepped or sloped downstream face to take the water falling over the top. Build it about 0.5 to 1 m high in the first year `[UNVERIFIED]`.
4. Put a pipe through the base, with a screen on the upstream end and a tap or a stone-lined chamber on the downstream end, so water is drawn from the dam without digging into it. Or dig a scoop well or a hand-dug well beside the dam on the bank.
5. Watch it through the first wet season. After each flood measure the sand and add a layer to the wall when the sand has risen to the top, or leave it.

Do not trust these numbers or this outline as a design. Find and work with a local person who has built one, and see B08 for the dry-edge versions.

## 12. Hand-dug wells and where they fit

### 12.1 What the well gives

A well tapped into ground water keeps a clean, cool supply for the people and animals that draw it. It is the safest drinking supply in this chapter, if it is lined, raised, covered and kept clear of latrines, and the one with the highest hazard to the digger.

### 12.2 Safety, in short

Dig in the dry season, with at least three people, one of them on the surface. Use a rope and harness, shore or line the shaft as you go (A06 ch 4), and air the shaft by fanning cloth or a bucket on a rope before each person enters. Spoil and tools at least 1 m back. Haul out anyone who is dizzy. No flame. No child near the shaft. Stop in rain. A06 ch 4 and B08 are the working instructions, and this chapter does not repeat them.

### 12.3 Sizing by hand

Water in a round shaft = π × r² × depth. A shaft 1 m across holds 785 L for every metre of water; one 1.2 m across with 2 m of standing water holds about 2 260 L. Measure how much is drawn off and how fast it refills: draw the well down by a known amount, then time the recovery. If a well that supports 15 people at 15 L (225 L a day) drops by more than half a day's draw each evening and has not refilled by dawn, it is at its limit `[UNVERIFIED rule of thumb]`. Do not add users until you have watched it through a dry season.

### 12.4 Wells beside ponds and rivers

A shaft beside a pond or sand river draws water that has filtered through soil. This water is cooler and clearer than the pond's, but it is not automatically safe: boil or bleach it (warning 5). Keep the shaft at least 30 m from latrines and at least 10 m from the stock fence `[UNVERIFIED]`.

### 12.5 Finish

Raise the lining 30 to 60 cm above ground, with a sloped apron of clay or stone round the top to take spilled water away from the shaft, a cover, a windlass or pump (A05 ch 3), and a fence. Disinfect a new well and any flooded well with bleach as A06 ch 4 and A01 ch 3 direct `[UNVERIFIED here]`.

## 13. Covered cistern

### 13.1 Why and when

Cover cuts evaporation to almost nothing, keeps out animals, and, if the roof and lid are tight, keeps out mosquitoes. A cistern is the right store for a household's drinking water.

### 13.2 Sizing

Volume = people × litres a day × days × 1.1 for reserve. For six people at 11 L (7 drinking, 4 other, chapter 3) over 219 days (the 189-day example plus a 30-day margin, chapter 1): 11 × 6 × 219 × 1.1 ÷ 1 000 = 15.9 m³. A round tank 2.5 m deep needs a diameter of about 2.85 m. For the 150-person example, 15 L over 210 days with 10 % reserve gives 519.8 m³ and a round tank 3 m deep and 14.85 m across: a very large structure, so a community usually keeps a pond for stock and garden and one or more small covered stores for drinking.

### 13.3 Filling

A roof of 60 m² and 700 mm of rain deliver about 34 m³ at an 80 % catch rate. Compare with the 15.9 m³ above: a single roof is enough for a household and not enough for a village. For a larger tank use a bare, packed catchment with a silt trap, and treat the water on drawing.

### 13.4 Making it

A pit lined with fired brick, stone and clay mortar or lime plaster, with a roof of thatch on poles with earth, a mat, planks or a stone slab (A06 ch 4 and A04 ch 3). Test it by filling it and watching the level for 14 days. Keep a clean-out door and a sloped floor so that sludge can be taken off. To clean a large cistern follow A06 ch 4 Part G (a scrub and 0.1 % bleach wash of the walls, rinse, and treat water at the draw-off) `[UNVERIFIED here]`.

### 13.5 Mosquitoes

Cover every opening with fine cloth or mesh. A cistern with a gap in its lid is a mosquito factory, even in a very dry season. Chapter 6.

## 14. Rationing against a weekly plan line

### 14.1 The plan line

From your sizing run, write down the depth the store should show at the end of each week of the dry season. The line for the example pond (12 m floor, 4 m deep, full demand of 3.45 m³ a day, 5 mm seepage, Epan 7.5 mm) is, in centimetres at weeks 0, 4, 8, 12, 16, 20, 24, 28 and 30:

400, 361, 321, 279, 234, 187, 134, 72, 35.

Weeks 1 to 30 are in the calculation output. Keep a table, week by week, in the log (section 16). In the example, depth falls slowly at first and fast at the end, because the area of the water shrinks while the demand does not, and so the plan line steepens.

### 14.2 The ration rule

1. Read the depth every day. Every week compare it with the plan line.
2. If the observed level is lower than the plan by more than one week's fall, act. In the example that is about 10 cm at the start of the season and 15 to 20 cm near the end `[UNVERIFIED rule of thumb]`.
3. Cut in this order, one step at a time, and wait a week to see the result:
   1. **Move stock** to other water or drive them to graze away and water elsewhere (chapter 8). In the example, with the cattle moved on day 0 the pond lasts until about day 246 instead of day 212.
   2. **Cut the garden** to seedlings and seed plants only.
   3. **Cut washing and cooking water** to the lowest safe figure.
   4. **Cut drinking water** to 7.5 L per person per day, the lower end of basic needs (Sphere, `[UNVERIFIED]`), and in heat no lower than the figures in chapter 3.
   5. **Only as a last resort**, no less than about 2.5 to 3 L per person per day in cool weather and about 4 L in heat (chapter 2) `[UNVERIFIED]`, and plan to move people at once.
4. **Before you reach step 5, decide when you will leave.** A group that goes at half its water arrives; a group that goes with an empty container does not. Chapter 10 sets the trigger and chapter 2 section 8 the decision.

Daily demand at each step for the example group (150 people, 40 cattle): full 3.45 m³; cattle moved 2.25 m³; domestic water at 7.5 L 1.12 m³; survival at 3 L 0.45 m³.

### 14.3 Who draws, and when

Draw water at fixed times, in the cool hours. Put one person in charge of the store, with a measure and a book. If there are several households, one rule applies to all (chapter 10).

## 15. Drawing and treating the water

1. **Never dip from the bank.** Draw from a platform or through a sand bed.
2. **Sand filter bed**: a trench or box beside the pond, with 1 m of clean, coarse sand over gravel and a collecting pipe or channel, so water seeps from the pond through the sand to a stone-lined well or a tap. It clears silt and removes some germs, not all; always treat what you drink (A01 ch 3). Keep the sand clean, rake off the top 1 to 2 cm when it clogs, and wash it.
3. **Treat**: clear (stand 12 to 24 hours, strain through cloth folded 4 to 8 times), then boil or bleach as in warning 5.
4. **Store treated water** in a clean, covered container with a ladle, away from the toilet. Label it.
5. **Animals' water is separate**: trough outside the fence, fed from the pond.

## 16. Logs and weekly plan form

Keep these on paper in the same book as the chapter 1 logs.

Daily store log: date | depth stick (cm) | rain (mm) | pan drop (mm) | inflow (Y/N) | people served | animals watered | notes.

Weekly plan line: week | planned depth (cm) | observed depth (cm) | difference | action taken.

Seepage log: date | pit | drop (mm in 24 h) | covered (Y/N) | calculated seepage.

Inspection after every large storm: bund top (cracks, wet patches, burrows), downstream face (wet or soft ground), spillway (eroded or blocked), inlet and silt trap (full or cut), fence and trough.

## 17. Seasonal calendar

The phases are those of chapter 1, section 5. Move the months to your own dates.

| Phase | Water work |
|---|---|
| 1 The build-up | Last chance to repair the bund, spillway and silt trap, clear the catchment of fire hazards, set the rain gauge, mend the fence and clean the cistern |
| 2 First rains | Do not fill from the first storm if the catchment is dirty: let the first flush run off. Watch the spillway. Start the daily log |
| 3 Full rains | Fill. Check the bund after every big storm. Treat all water against fever and diarrhoea (chapter 6). Cover every tank against mosquitoes |
| 4 Last rains and ripening | Read the level at its maximum, set the plan line from it, and write down the date of the last good rain (chapter 1, section 8.3) |
| 5 Harvest and early dry | Dig new work now, when the ground is workable and not yet baked. Line the pond while the level is low or the clay is damp. Fence |
| 6 Cool dry | Best season for building: digging, hauling, building a sand dam, deepening a well. Read the plan line weekly |
| 7 Hot dry | Water, not food, is limiting. Rations if behind. No digging in the afternoon. Sand rivers fall. Do not start new pits now |

## 18. Hazards and what to do

| Hazard | What to do |
|---|---|
| Person trapped in a collapsed pit or well | Get everyone out of the hole. Do not send a second person in without a rope and shoring. Dig to the head first and clear the face and mouth. Time matters: a buried person in sand has minutes |
| Faintness or collapse in a well | Haul out with the rope at once. Fresh air, rest, shade. Do not go down after them without airing |
| Drowning | Pull out with a pole or rope, not by swimming in. Face and chest clear, check breathing, start rescue breaths and chest compressions if not breathing (A01 ch 7) |
| Bund shows a wet patch or soft ground below it | Treat as a failure beginning: lower the pond by cutting a channel from the spillway end, clear people from below, call for help; see section 19 |
| Flood in the sand river | Get out of the bed to high ground at right angles to the channel, children first; leave the gear |
| Diarrhoea after drinking from the store | Rehydration mix (A03 ch 4), clean water for the sick, stop drinking from that source and boil or treat |
| Green scum on water | Stop drinking it, and do not give it to stock if there is any other water; boiling does not remove algal poisons (A01 ch 3) |
| Heat illness in the crew | Shade, cool, small sips, chapter 3 and chapter 2 section 7 |

## 19. Failure modes

| Symptom | Likely cause | Action |
|---|---|---|
| Pond empty by the middle of the dry season | Seepage or evaporation higher than planned; area too large for depth; no rain; too many animals | Measure seepage and pan; line; deepen; cover with mats if small; move stock (section 14) |
| Wet patch or spring below the bund | Water passing through or under the bund (piping) | Stop and clear everyone from below; lower the pond; widen and re-compact; do not refill until it is checked by someone who has built dams |
| Bund overtopped, or cut at the spillway | Undersized spillway, a bigger flood than expected | Widen and armour the spillway; lower the bund crest; no one lives below |
| Slope slumps | Too steep, wet clay, cattle track | Flatten to 3 to 1, fence off the edge; rebuild after the dry season |
| Green slime, bad smell | Warm, still, rich water | Keep animals out, draw through sand, treat |
| Heavy silt | No silt trap, bare catchment | Trap, grass cover, check dams in gullies (chapter 8) |
| Lining cracks | Dried before covering | Re-wet, re-puddle, cover |
| Termite or burrow holes in the bund | Termites and burrowing animals | Dig out and refill with clay, in layers; remove the nest; do not plant trees on the bund |
| Mosquitoes in the pond | Weedy margins, still water | Steep clean banks, no weed, fish if present, chapter 6 |
| Scoop hole refills slowly or turns salty | Water table falling, or salty sand | Dig elsewhere in the bed; do not drink salty water (A01 ch 3) |
| Well goes dry | Falling water table, too many users | Deepen in the dry season with all precautions, share between wells, move |
| Cistern leaks | Cracks in lining | Re-plaster; fill and watch |

## 20. Quick-reference table (one page)

| Item | Rule or figure | Status |
|---|---|---|
| Daily demand D | (people × L + animals × L) ÷ 1 000, in m³ | Method |
| Water for people | 15 L average, 7.5 L basic, 2.5 to 3 L survival (cool), about 4 L (heat) | `[UNVERIFIED]`, Sphere mirror |
| Water for a cow | about 30 L a day | `[UNVERIFIED]`, chapter 8 |
| Dry season to plan for | the longest remembered, plus 30 days | Chapter 1 |
| Pond evaporation | 0.7 × pan drop (mm a day) | `[UNVERIFIED]` |
| Seepage bands | under 5 suitable; 5 to 20 line it; over 20 do not dig | `[UNVERIFIED]` |
| Pond volume | V = d ÷ 3 × (b² + (b + 5d)² + b(b + 5d)) for slope 2.5 | Computed |
| Example pond | 12 m floor, 4 m deep, 32 m top, 2 069 m³ for 725 m³ used | Computed |
| Catchment to fill 2 069 m³ at 700 mm | 5.9 ha (C 0.05), 3.0 ha (0.10), 1.5 ha (0.20) | Computed on assumed C |
| Clay lining | 15 to 20 cm, kept wet | `[UNVERIFIED]` |
| Side slope | 2.5 to 1 or flatter | `[UNVERIFIED]` |
| Fence | 10 m from top edge; trough outside | D1 |
| Distance from latrines | 30 m or more | `[UNVERIFIED]` |
| Bund height limit without a dam builder | about 3 m | `[UNVERIFIED]` |
| Sand store | sand volume × 0.2 to 0.3 | `[UNVERIFIED]` |
| Well water | π r² per metre of depth: 785 L for 1 m shaft | Computed |
| Roof catch | area × rain (mm) × 0.8 ÷ 1 000 = m³ | A06 rule `[UNVERIFIED]` |
| Make water safe | boil 1 minute (3 above 1 000 m) or bleach 2 drops per L (4 if cloudy or cold), wait 30 (60) minutes | A01 ch 3 governs `[UNVERIFIED here]` |
| Ration order | stock, garden, washing and cooking, drinking, then leave | D1 `[UNVERIFIED]` |
| Plan line | weekly planned depth vs read depth; act at one week behind | Method |

## 21. Figure list

| Figure | Content | Status |
|---|---|---|
| B07-F01 | Pit pond section with bund, spillway, silt trap, fence, trough, lined floor, dead storage, depth stick; plan strip of top side | Exists: `development/illustrations/B07/B07-F01-pit-pond-section-and-loss.svg` |
| B07-F03 | Evaporation pan on its grid and rain gauge | To draw |
| B07-F04 | Seepage test pit, with cover and depth stick | To draw |
| B07-F05 | Scoop well in a sand river and a sand dam in section, with rock key | To draw |
| B07-F06 | Covered cistern section with sand filter and drawing point | To draw |
| B07-F07 | Weekly plan line chart for the worked example | To draw from `ch04_ch05_calc.out.txt` |

## 22. Sources and verification notes

**What was read.** Only the repository sources: draft D1 (sections 1 to 20), draft D2 for the refuge and reserve role of water, A01 ch 2 and ch 3 (water and treatment), A06 ch 4 (central Alberta library file `v06-c04-wells-pumps-irrigation.md` and its pass 2 addendum, for well safety, roof catch, cistern cleaning, spillway formula and cold-country dam limits), and chapters 1, 2 and 3 of this volume. No web search was made in this run. The sources D1 itself records were read at search-page level on 2026-12-04: Sphere standards (water supply standard 1, a mirror), an FAO training page on pond storage, and FAO Irrigation and Drainage Paper 56 on pan coefficients; none was compared with the primary text and none was read in full.

**Checked by calculation.** Tables 1, 2, 3 and the catchment, clay, cistern and plan-line figures were reproduced by running the draft D1 script, and the plan line, sand storage, well, roof, household cistern and ration figures by `manuscript/B07/calc/ch04_ch05_calc.py` (output `ch04_ch05_calc.out.txt`). They have not been re-run by a second person.

**Open items for the verifier, safety-critical first.**
1. Boiling time and bleach doses (warning 5 and section 15): carried from A01 ch 3 and must agree with it.
2. Safety of pits, wells and bunds: distances, slopes (2.5 to 1), the bund height limits, spillway width and the claim that undersized spillways are the usual cause of failure; all assumed.
3. Seepage bands (1 to 5, 5 to 20, over 20 mm a day), the pan coefficient of 0.7 for ponds, pan evaporation of 5 to 10 mm a day, and the pond model's use of surface area only.
4. Livestock water, digging rate (2 m³ per person-day), spoil swell (a quarter), runoff fractions, clay thickness.
5. Sand porosity (0.2 to 0.3), usable fraction (half), the claim that evaporation from sand is small, the outline of sand-dam building (which is new in this volume and not from a drafted source).
6. Drinking-water figures: Sphere 15, 7.5 and 2.5 to 3 L, and the heat figures from chapter 3.
7. The plan-line action threshold of one week behind.
8. The 30 m distances, the 10 m fence distance and the 50 m animal zone.
9. Gas, shoring and harness instructions for wells are cited to A06 ch 4 and B08 and are not repeated; their safety is as good as those chapters.

**Not done.** No field test, no second-person re-run, no hydrology, dam-safety or public-health review, no print proof. The sand-river and sand-dam sections are the weakest in the chapter: they rest on general knowledge and not on a source, and the people who have built and used them hold the real knowledge.

## Chapter summary

Work out the water the whole dry season will use, then add what the sky and the soil will take. Prefer water that is underground, in sand or covered, for drinking; use an open pond for stock and garden and fence it. Measure rain, pan evaporation and seepage before you dig. Do not dig what you cannot fill. Never enter a hole alone or unaired, and never build a bund above people. Treat all drinking water. Read the level every day against a weekly plan line, and cut stock first, garden second, drinking last, deciding to leave before the store is empty.
