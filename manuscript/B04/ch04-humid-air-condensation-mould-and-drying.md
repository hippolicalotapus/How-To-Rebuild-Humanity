# B04 Chapter 4: Humid air: dew point, condensation, mould and drying

Volume B04 Maritime. Chapter status: complete draft, written 2026-12-05 by task T2. Not specialist reviewed or field tested. The humidity arithmetic is from the draft D1 and the script `review/calc/B04_humidity_calc.py`, re-run in the writing run; the wet-and-dry bulb table in section 5.3 was computed in the writing run from a psychrometer formula whose coefficient was not checked against a source. Numbers marked `[UNVERIFIED]` were not checked against a source. Where an old hand in a wet country (a thatcher, a peat cutter, a boat-shed keeper, a grandmother who dries the washing) tells you something that differs from this chapter, believe them: they have measured with their own noses for a lifetime. Use this chapter to understand why, and to test their rule.

## Purpose and when to use this chapter

Use this chapter when the problem is water you cannot see: clothes that never dry, walls that run, firewood that will not burn, bread, hay, grain, seed and paper that go furry, tools that rust overnight. It gives a household with a thermometer (or none), a ruler, a scale and a notebook a way to do four things:

1. Find the dew point and know which surfaces will be wet (sections 5.1 to 5.5).
2. Judge when wood, cloth, food, seed and paper are safe from mould and decay (section 5.6, section 7).
3. Work out how much water must leave a room or a stack, and how much air that takes (section 5.7).
4. Choose and run a drying method that works when the weather will not help: drying room, stove and rack, firewood store, and the last-resort methods (sections 5.8 to 5.11), and deal safely with mould (section 5.12).

It is read before B04 ch 5 (the house), ch 8 (preserving food) and ch 11 (materials), which depend on it. The first-day emergency drying of a few things is in B04 ch 2 and B04 ch 3; this chapter is the full method.

## 1. Safety warnings first

1. **Mould can harm lungs.** Large patches of black, green or grey growth release spores. They can set off asthma and chest illness, and can cause infection in people with weak lungs or weak immunity `[UNVERIFIED: no specialist review]`. Do not sweep or shake mouldy material dry. Work outdoors where you can, wet the surface first, wear a damp cloth over mouth and nose, and keep children, pregnant people, people with lung disease and the frail out of the space (section 5.12).
2. **Drying clothes and stores with fire is where houses burn.** Cloth within reach of a flame or a hot pipe ignites. Keep cloth, rags, bedding and hay at least 0.5 m from any flame, stove side or stovepipe `[UNVERIFIED planning clearance: the stove's own clearances in A01 ch 6 and A06 ch 3 govern and may be larger]`. Never leave a drying rack over a fire unwatched. Never dry hay, grain or oily cloth where a spark can reach it.
3. **A closed, warm drying room is a carbon monoxide trap.** Any flame (stove, brazier, charcoal, lamp) in a room you have sealed to hold the warmth can kill people asleep. Drying needs a vent open at the top and an inlet at the bottom (section 5.8). If anyone has a headache, nausea or drowsiness while a fire is lit, everyone goes into fresh air now. Full method: A01 ch 6.
4. **Never dry on a flue or on a stove top that is hot enough to scorch.** Scorched wool and cotton burns and smoulders; plastics melt onto skin.
5. **Damp hay, grain, peat, heaped cloth and green wood heat themselves.** A stack that is warm in the middle, smells of tobacco or burnt sugar, or steams in the cold has begun to heat; it can reach fire `[UNVERIFIED mechanism and temperatures: general farm practice]`. Pull it apart in the open, on a day with no wind, with water at hand, and do not put your arm into a hot stack. Do not bring a hot stack indoors.
6. **Mouldy food.** Do not eat food with visible mould except as the community already does with hard dry foods. Throw away soft, wet or mouldy bread, grain, meal, fruit, meat, fish and seed meant for eating `[UNVERIFIED: no food-safety source read]`. Ergot-black grain, and bad or mouldy fish, are in B04 ch 8. Do not taste to test.
7. **Do not climb a wet roof or ladder to look for a leak.** Work from the inside by the light test (B04 ch 5) or wait for dry.
8. **A person with a chest illness is not helped by a damp house.** If someone coughs for more than a few days, wheezes, or runs a fever in a damp house, move them to the driest, best-ventilated room and see A03 ch 3 and A03 ch 4. Doses are in A03 ch 6 and not here.

## 2. Prerequisites and cross-references

- B04 ch 1: climate, the daily log, the drying-day cloth test (section 6.4 of that chapter). Read it first; this chapter uses its log.
- B04 ch 2 and ch 3: first-hours drying of the few things that must be dry, and the dry-set habit.
- A07 ch 4 (units and standards: reading and calibrating a thermometer; the melting-ice and boiling points) and A07 ch 7 (heat and fluids: evaporation and moving air).
- A05 ch 5 (firewood, stoves, chimneys; the usual advice for splitting, stacking and burning).
- A06 ch 3 (roofs, insulation, vapour, ventilation and stove placement) and the A06 development draft on walls, windows, moisture and air (`development/A06/A06-ch3b-*`), which are written for frost. The principle holds here; the numbers change (section 4).
- A01 ch 6 (carbon monoxide, stove clearances); A01 ch 3 (water, if wet material reaches drinking water).
- A02 ch 3 (food preservation), A02 ch 2 (grain and field crops) for moisture limits of stored crops; B04 ch 8 for salt, smoke and damp stores.
- B04 ch 5 (the house), ch 11 (materials, peat and driftwood), ch 12 (cards).
- Figure B04-F01 (dew point at a wall section), `development/illustrations/B04/B04-F01-dewpoint-wall-section.svg`.

No arithmetic with exponents is needed: use the tables and interpolate with a pencil.

## 3. Materials and local substitutes

| Need | Best | Substitute |
|---|---|---|
| Thermometer | Any glass or dial thermometer, checked at 0 °C in stirred ice and water, and near 100 °C in boiling water (A07 ch 4) | One thermometer plus the dew-point glass below; or no thermometer: cold-surface test and touch |
| Humidity | Two thermometers (wet and dry bulb) with tables from section 5.3 | Dew-point glass (section 5.2); cold-surface test (section 5.4); a hair, cord or kelp "hygrometer" that tightens or slackens, used only to see change `[UNVERIFIED: not calibrated]` |
| Weighing | Kitchen or balance scale to 0.01 to 0.05 kg | A balance beam with known stones or water bottles (1 litre of water = 1 kg) |
| Racks | Poles or slats 30 to 40 mm apart | Rope, hazel rods, wooden pallets, bedframes, a ladder laid flat |
| Heat for drying | Stove or hearth with a chimney (A05 ch 5) | Peat, driftwood, coppice, wet-tolerant fuel (B04 ch 11); cooking fire used twice; body heat for tiny things |
| Cold, dry, airy store | Roofed, open-sided shed with slatted floor | A loft with gable vents; a stone hut with a stout door and a stone slab floor on posts |
| Absorbers | Unslaked lime in an open dish, wood ash, dry salt, dry oats | Do not rely on these; they hold little and spoil quickly (section 5.10) |
| Mould clean-up | Water, soap, damp cloths, vinegar (A04 ch 6 for soap) | Stiff brush, scraped plaster, limewash for stone and plaster `[UNVERIFIED effect on mould]` |

Material warnings in a maritime place `[UNVERIFIED availability]`: salt-laden wood and cloth hold water at lower humidity than clean ones (qualitative only, section 5.6). Wood and peat from the shore are wetter than they look. Anything that has been stored below the high-water mark of a storm carries salt.

## 4. Region-specific data

The A volumes assume dry, cold air (central Alberta): winter air at -20 °C and 70% RH holds almost no water, and warming it to room temperature leaves a room at 10% to 20% RH with a dry-skin problem. Here the baseline fails in the other direction. Table 4.1 gives what to expect; it is a guide to scale and not a record of your place. Measure your own (section 7).

| Quantity | Typical maritime range | Status |
|---|---|---|
| Outdoor air, wet spell | 3 to 12 °C, 85% to 100% RH | `[UNVERIFIED]`; B04 ch 1 |
| Outdoor RH on a drying day | 55% to 75% | `[UNVERIFIED]`; measure |
| Outdoor dew point in winter | 0 to 8 °C | Table 1 gives it for any pair |
| Dew point of a house at 15 °C and 70% RH | 9.6 °C | Computed (Table 5.1) |
| Wood equilibrium moisture content in outdoor air at 85% to 90% RH | 16% to 21% (dry basis) | D1 Table 4, from an extension summary; basis and temperature effect `[UNVERIFIED]` |
| Wood moisture where decay fungi grow | About 20% or more | Secondary source; basis unclear; treat as a ceiling `[UNVERIFIED]` |
| Surface RH where mould starts | About 78% at 20 to 25 °C; about 90% at 5 °C | Secondary excerpts `[UNVERIFIED]` |
| Rain days a year | 150 to 250 | `[UNVERIFIED]`; B04 ch 1 |
| Days when cloth dries outdoors, winter month | 3 or fewer | `[UNVERIFIED]`; B04 ch 1 |
| Moisture a household puts into a house | About 3 kg of water a day for four people with cooking, washing and breathing `[UNVERIFIED planning figure]` | Measure it with section 5.7 |

What this means in one line: outdoor air in a maritime winter is already at or near the humidity at which mould grows, and warming it only helps if you also let the moist air out. What still holds from the core volumes: warm air dries, cold surfaces collect water, ventilation matters. What fails: waiting for cold air to dry things, stacking wood under a roof and expecting it to dry in winter, and sealing a room tight.

## 5. Numbered steps

### 5.1 The four rules

Learn these. Everything else is arithmetic on them.

1. **Air holds a limited amount of water vapour, and the limit rises steeply with temperature**: roughly twice as much at 20 °C as at 10 °C (Table 5.3). Relative humidity (RH) is the percentage of the limit that is in the air now.
2. **Dew point (Td)** is the temperature at which the air you have would be at 100% RH. Any surface colder than Td gets liquid water on it. Td does not change when you warm or cool the air, provided no water is added or removed. RH does.
3. **Warming air lowers its RH; cooling it raises RH.** A cold wall in a warm room is wetter than the room air. The air next to a cold wall may be at 90% RH when the middle of the room is at 60%.
4. **Wood, cloth, grain, hay, paper and peat take up or give off water until they match the air** (equilibrium moisture content, EMC). They cannot dry below the EMC of the air around them, however long you wait. In outdoor maritime air at 85% to 90% RH, wood sits at about 16% to 21% (Table 5.4). No stack, however patient, goes below that outdoors in a wet month. To get below it, you must warm the air or dry it.

A fifth, practical rule: **moving air does not dry anything unless the moist air goes somewhere.** A fan or a wind that moves the same damp air back and forth only evens the damp. Drying needs warmer or drier air coming in and humid air going out (section 5.7 and section 5.8).

### 5.2 Find the dew point with a glass

You need a bright metal or glass cup or tin, a thermometer, and cold water with ice or snow, or very cold well or spring water and patience.

1. Dry the outside of the cup. Half-fill it with water at room temperature and put the thermometer in the water.
2. Stir with the thermometer and add a very little ice or cold water at a time. Watch the outside wall of the cup from the side (not breathing on it, and not from above).
3. The instant a thin fog dulls the shiny outside, read the water temperature. That is the dew point to within about 1 to 2 °C `[UNVERIFIED: untested here, observer dependent]`.
4. Repeat twice and take the middle reading. Write down time, place and reading in the log (section 8).

If no ice or very cold water exists, use the cold-surface test (section 5.4); it answers the practical question.

### 5.3 Find relative humidity with two thermometers

You need two thermometers that read the same when both are dry. Wrap the bulb of one in a clean cotton wick or thin cotton strip, and dip the other end in a jar of rainwater (not salty water). Hold both in air moving at about 2 to 3 m/s (swing them on a cord for half a minute, or hold them in a steady breeze, out of sun, away from your body). Read the wet one first and fastest, because it starts to warm as soon as you stop. The difference (dry minus wet) is the depression. It is zero in saturated air.

Table 5.1 was computed in the writing run from the standard psychrometer relation (vapour pressure of the wet bulb minus a constant times the depression, with an assumed pressure of 1013 hPa and an assumed coefficient for a well-ventilated bulb). It is accurate enough to separate "saturated" from "damp" from "dry" `[UNVERIFIED: coefficient not checked; use it for relative judgements and prefer a repeat check against the dew-point glass]`. Entries are relative humidity (%) and, in brackets, dew point (°C).

| Dry bulb (°C) | 0.5 °C | 1 °C | 2 °C | 3 °C | 4 °C | 5 °C |
|---|---|---|---|---|---|---|
| 5 | 93 (3.9) | 86 (2.8) | 72 (0.3) | 58 (-2.6) | 45 (-6.1) | 32 (-10.5) |
| 10 | 94 (9.1) | 88 (8.1) | 76 (6.0) | 65 (3.7) | 54 (1.2) | 44 (-1.8) |
| 15 | 95 (14.2) | 90 (13.3) | 80 (11.6) | 70 (9.6) | 61 (7.6) | 52 (5.3) |
| 20 | 95 (19.3) | 91 (18.5) | 82 (16.9) | 74 (15.2) | 66 (13.5) | 58 (11.6) |

**Table 5.1: relative humidity (%) and dew point (°C) by dry-bulb temperature and depression.** Rule of thumb from it: a depression under 1 °C means air saturated or nearly so; 2 to 3 °C is the ordinary damp day (RH 65% to 80%); 5 °C or more is a good drying day.

### 5.4 Find where water will form with no instrument at all

**The cold-surface test.** Dry a small shiny glass or metal object and a cloth. Press it flat against the surface you suspect (a wall, a corner, a window, a pipe, a stone floor) for one minute and look. If the object mists or the surface is visibly wet, that surface is below the dew point of the air near it. Test: window glass, the wall behind the bed, wall corners, the foot of an outer wall, the floor, the underside of the roof boards, the inside of a cupboard against an outer wall.

**The steel test.** Leave a bright steel blade or a clean knife in the room for three days. Rust spots show a surface kept at or near the dew point; it will also grow mould `[UNVERIFIED]`.

**The sniff and look test.** Musty smell, black or green spots in cold corners and behind furniture, white fur on bread, leather or cheese, and a cold, clammy feel to stone or plaster all say the surface RH is above about 78%.

### 5.5 Tables 5.2 to 5.4: dew point, vapour and wood

These tables are from D1 and the script `review/calc/B04_humidity_calc.py`; they were re-run and match. Use them by interpolation.

**Table 5.2: dew point (°C) for air temperature and RH.**

| T (°C) | RH 60% | 70% | 80% | 90% | 95% | 100% |
|---|---|---|---|---|---|---|
| 0 | -6.8 | -4.8 | -3.0 | -1.4 | -0.7 | 0.0 |
| 5 | -2.1 | 0.0 | 1.8 | 3.5 | 4.3 | 5.0 |
| 10 | 2.6 | 4.8 | 6.7 | 8.4 | 9.2 | 10.0 |
| 15 | 7.3 | 9.6 | 11.6 | 13.4 | 14.2 | 15.0 |
| 20 | 12.0 | 14.4 | 16.4 | 18.3 | 19.2 | 20.0 |
| 25 | 16.7 | 19.1 | 21.3 | 23.2 | 24.1 | 25.0 |

**Table 5.3: grams of water in 1 m^3 of air.**

| T (°C) | Saturated (100%) | 90% | 80% |
|---|---|---|---|
| 0 | 4.8 | 4.4 | 3.9 |
| 5 | 6.8 | 6.1 | 5.4 |
| 10 | 9.4 | 8.4 | 7.5 |
| 15 | 12.8 | 11.5 | 10.2 |
| 20 | 17.2 | 15.5 | 13.8 |

**Table 5.4: wood equilibrium moisture content (percent) against RH**, from an extension summary read as an excerpt in D1; temperature effect ignored; whether the percentages are dry basis or wet basis was not stated in the excerpt, treat them as dry basis `[UNVERIFIED]`.

| RH (%) | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|---|---|---|---|---|---|---|---|---|
| EMC (%) | 2 to 3 | 4 | 6 | 7 to 8 | 9 to 10 | 10 to 11 | 12 to 13 | 15 to 16 | 20 to 21 |

**Worked example 1: a wall that will run.** A room at 15 °C and 70% RH has a dew point of 9.6 °C (Table 5.2). A glass window at 8 °C will run with water. A single skin of stone wall 450 mm thick may have its inner face at about 12 to 13 °C when outdoors is 0 to 5 °C (computed with an assumed heat resistance, `[UNVERIFIED]`): above the dew point, so it stays dry in the open, but the surface RH there is 79% to 85%, which is above the 78% at which mould starts. That is why a stone house with no condensation can still grow mould in its corners.

**Worked example 2: warming wet air.** Outdoor air is 8 °C and 95% RH (Td 7.25 °C). Warm it to 15 °C with no water added: RH in the room is 60% (computed). Real rooms are wetter than that because of breathing, cooking, washing and drying clothes. The difference between what the room holds and what the outdoor air could carry is the water you must vent (section 5.7).

**Worked example 3: the surface RH ceiling.** To keep a wall surface at 78% RH or below, the room RH must be limited by the cold surface temperature. At a room temperature of 15 °C and a wall surface at 12 °C, the room RH must be at or below 64%; at 10 °C, at or below 56%; at 8 °C, at or below 49% (computed). A cold wall therefore sets the humidity limit for the whole room. Warm the wall, or accept mould on it, or keep the room drier than you can manage; this is why section 5.9 step 5 puts a lining and an air gap on cold walls.

### 5.6 Mould and decay limits

1. **Mould** on wood, plaster, cloth and food begins near 78% RH at the surface at 20 to 25 °C, and needs closer to 90% at 5 °C (secondary excerpts, D1) `[UNVERIFIED]`. Maritime houses spend most of the year between these.
2. **Fungal decay of wood** needs wood moisture of about 20% or more, and only below about 20% is wood considered safe from it `[UNVERIFIED basis and limit]`. Wood that is rained on, in ground contact, or in a wall with a leak, passes 20% in days. Wood in a ventilated roof or a warm dry room stays below it.
3. **Salt** makes things wetter. Cloth, wood and plaster that carry salt (from spray, shore wood, sea sand, salted food or sweat) take up water from air at a humidity where clean material is dry (qualitative `[UNVERIFIED]`). Rinse shore wood and cloth in rain water before using it (B04 ch 11).
4. **A rule for stores:** hay, grain, meal, seed, dried peas and beans, dried fish and meat, paper and books must be dry enough that the air in their store stays under about 70% RH if they are to last through winter `[UNVERIFIED: general practice; grain-specific limits are in A02 ch 2 and B04 ch 7]`. Where the air will not do that on its own, the store needs to be warmed a little or smoked, or the goods need to be sealed dry and kept in closed vessels (B04 ch 8).
5. **Test by weighing** (section 5.7, method M). Weight stable day to day means the material is at its equilibrium with the air around it; compare that with the wood limit above.

### 5.7 How much water must leave

Three quantities: the water in the material, the water your house makes, and the air needed to carry it away.

**Method M: moisture by weighing.** Weigh a sample (W1). Dry it at moderate heat until the weight stops changing (W2): on a stove plate or beside a stove, below scorching, or in a bread oven that has cooled to about 100 to 105 °C `[UNVERIFIED]`. Dry-basis moisture = (W1 - W2) / W2 x 100%. Wet-basis moisture = (W1 - W2) / W1 x 100%. Example: 1.25 kg that dries to 1.00 kg is 25% dry basis and 20% wet basis. A wet-basis percentage of 16.7% is the same as 20% dry basis. Many sources do not say which they use; this volume uses dry basis for wood and treats 20% as a ceiling.

**Water to remove.** Water to remove = dry mass x (starting moisture - target moisture), both as fractions on a dry basis. Example: 2.0 kg (dry mass) of wool at 100% moisture dried to 15% must lose 2.0 x (1.00 - 0.15) = 1.7 kg of water. Example for firewood: 20 kg of split wood at 30% dry basis has 15.4 kg of dry wood; taking it to 20% removes 1.5 kg of water (15.4 x 0.10).

**Air needed.** Drying power per cubic metre of vented air = water in the air leaving minus water in the air entering (Table 5.3). Air entering at 5 °C and 90% RH carries 6.1 g/m^3. Warmed to 20 °C and leaving at 60% RH it carries 10.35 g/m^3. Each cubic metre removes 4.24 g. So 1.7 kg needs 1,700 / 4.24 = about 400 m^3 of air. A drying room of 30 m^3 (3 x 4 x 2.5 m) therefore needs about 13 air changes to dry 1.7 kg. A sealed room dries the washing only to the equilibrium of the room air and then stalls, which is why a plan to dry in a sealed room is refused. The theoretical ceiling (leaving air at 100% RH) is 11.1 g/m^3.

**Water your house makes.** A planning figure for four people is 3 kg a day `[UNVERIFIED]`. To carry it off with indoor air at 15 °C and 70% RH replaced by outdoor air at 5 °C and 90% RH (swing about 2.8 g/m^3, computed from Table 5.3), the house needs about 3,000 / 2.8 = 1,070 m^3 a day, or about 18 air changes a day for a 60 m^3 house, about 0.75 per hour. If outdoor air is wetter (8 °C and 95%) and indoor air 16 °C and 70%, the swing is only 1.7 g/m^3 and the figure rises to about 1.2 per hour. That is a ventilation rate you will feel as a draught, and it is a good reason to make less water inside: lids on pans, washing and drying clothes in a separate vented room, a hood over the stove or cooking fire, no kettle left boiling.

**Heat to drive it.** Evaporating 1.7 kg takes about 3.9 MJ (latent heat 2,260 kJ/kg, `[UNVERIFIED citation]`); a good stove at 25% efficiency uses about 1 kg of dry wood per 1.7 kg of water removed (computed: 3.84 / 14 / 0.25 = 1.1 kg) `[UNVERIFIED efficiency]`. Airing in a stiff breeze costs no fuel but is limited by the EMC (rule 4). Add the fuel for drying to the household fuel plan (B04 ch 10).

### 5.8 Building and running a drying room

A drying room is the single most useful room in a maritime house. It is a small room or a roofed corner with a stove or hearth, racks, an air inlet low down and an outlet high up, and a door that closes. It is not a bedroom.

1. **Size.** 6 to 12 m^3 for one household (a room of 2 x 2 x 2.5 m is 10 m^3) `[UNVERIFIED planning figure]`.
2. **Heat.** A stove with a chimney, set within the room (A05 ch 5, A01 ch 6). A stove vented into the room itself cannot be used; the chimney takes combustion gas out, and the room air gets the heat. Place the racks so that the warm air rises through the cloth.
3. **Racks.** Poles or slats 30 to 40 mm apart, 1.0 to 1.5 m above the stove top and at least 0.5 m from any hot surface (section 1, item 2; `[UNVERIFIED]`), in two or three tiers. Hang cloth open, not bunched. Heavy things (blankets, coats) lowest, small things highest.
4. **Vents.** A low inlet (a slot or a grille about 100 mm high and 300 to 400 mm wide, with a mesh against rodents, near the floor on the side away from the stove) and a high outlet (a grille or a gap under the eaves near the ridge or the top of a wall, about 100 mm by 400 mm) `[UNVERIFIED sizes: adjust until the damp air leaves, see step 6]`. The air enters low, is heated by the stove, rises through the cloth, picks up water, and leaves high.
5. **Floor.** Stone, brick or tile, or boards on a firm joist; water drips.
6. **Test.** Light the stove; hang a single wet towel; hold a thin strip of paper or a feather at the outlet and at the inlet: the strip should lean steadily inward at the inlet and outward at the outlet. Hold the cold glass against the highest wall: if it mists inside five minutes, the outlet is too small, or the room too cool. Open the outlet until it does not mist and the towel loses weight.
7. **Load.** Do not fill the room so full that air cannot pass. Dry in this order: socks, hats and gloves, shirts, trousers, jumpers, coats, blankets, boots last (B04 ch 3 for boots: slowly, never close to the fire).
8. **Time.** Wool jumpers in a vented drying room dry in a few hours and in a still room at 15 °C in a day or more `[UNVERIFIED: weigh it]`. Weigh a few test items until the weights stop falling (section 5.7, method M).
9. **Close the loop.** Wipe condensation from the high wall and sills each day. If water drips from the ceiling, cold bridges and a closed outlet are the cause (section 5.9).

**Without a stove:** use a roofed, open-sided airing place or a loft with gable vents on the days when outdoor RH is under 75%. Wring hard, spin or beat cloth (a mangle or two rollers if you can make one), and hang in the wind. The mass of water you can wring out first is the cheapest drying there is.

**Emergency (B04 ch 2):** dry only what must be dry, in a wrapped bundle next to a warm body or a small fire at a safe distance, and put the rest by to dry later.

### 5.9 Survey and cure of a damp house

1. **Measure for a week.** Record each morning, in the log (section 8), the outdoor and indoor temperature, Td by glass or wet-and-dry bulb, which cold surfaces are wet, and the weight of a test cloth or wooden block.
2. **Walk the house with the dew point in your head.** Touch and test every cold surface: windows, corners, the foot of outer walls, behind beds and cupboards, the underside of the roof, lintels and chimney breasts.
3. **Decide the cause for each wet place:** (a) too much water made inside; (b) a cold surface; (c) a leak or ground water (B04 ch 5); (d) no air movement. A wet place can have two or three causes.
4. **Reduce the water made indoors first:** lids on pans, a hood or a chimney over the cooking fire, laundry in the drying room only, a tight lid on stored water, remove standing buckets. A dish of lime or salt does not help (section 5.10).
5. **Warm the cold surface or move the water off it:** line cold walls with boards, felt, woven rushes or cloth over a gap of 20 to 30 mm, with the gap open at the top and bottom (never tight to the wall, which traps water: A06 development draft ch 3b); close glass with shutters at night; fill cracks around frames; keep furniture 100 mm from outer walls.
6. **Ventilate at the high and low points.** Keep a low inlet and a high outlet in each living room, sized as section 5.8; adjust until the coldest surface in the room is at least 2 °C above Td and under 78% surface RH. In a bedroom, open the outlet a finger's width and never close it with a stove alight (section 1, item 3).
7. **Raise stores** (section 5.10), oil the steel (B04 ch 11), and move the bed from the outer wall.
8. **Repeat the survey** weekly for a month, then monthly; keep the notes.

### 5.10 Stores, tools and the things that hold water

- **Raised store.** A floor of slats on posts or stones, at least 0.3 m above ground, under a roof, with wall boards spaced to let wind through. Food in stoppered pots or lidded boxes on shelves; no sacks on floors; no stored goods against an outer wall.
- **Steel.** Dry, oil or wax it (A04 ch 2 and ch 6; B04 ch 11). Hang tools on the inner wall, not the outer.
- **Paper, books and records.** Keep in a chest on a high shelf in the driest room, wrapped in cloth with a little dry wood ash or wool; open the chest on dry days to air it (A07 ch 12 via B04 ch 10).
- **Absorbers.** Quicklime in a dish takes water but is caustic and dangerous to children; salt and ash take little and run out. They do not replace a vent or a stove. Do not use them as the plan.
- **Seed, grain and peas** in glazed jars or lidded stone crocks with a little dry sand or ash layer, the lid sealed with wax or tallow, kept in the coolest room, and checked monthly (B04 ch 7, ch 8).

### 5.11 Firewood, peat and other fuels in damp air

Wood and peat burn well below about 20% moisture (dry basis) `[UNVERIFIED: extension guidance, basis unclear]`. Cut and stacked green, wood is commonly said to need six months to a year in a dry climate `[UNVERIFIED: extension sources, not tested for maritime conditions]`; in a maritime winter it never reaches that outdoors (Table 5.4). The method is therefore in stages.

1. **Season outdoors in the dry months.** Cut and split early in the year, split small (fine split dries faster than round), and stack in a single row off the ground, on stones or poles, loose, with the ends open to the wind and a roof of board, turf or sheet laid over the top but not down the sides. Do this in the best drying months of your log (B04 ch 1).
2. **Finish under cover with air.** In the autumn, move the wood to an open-sided, roofed shed with a slatted floor (the firewood store), not a closed one. The wind removes the surface water; the roof keeps rain out.
3. **Finish indoors.** For the last stage, store a week's wood in a rack in or near the drying room (a stove room is at 9% to 10% EMC if the room is at 20 °C and 50% RH, Table 5.4, so a week beside a stove takes wood well below the 20% limit), and burn the driest first.
4. **Test.** Weigh a split piece; dry it as in method M; or split a piece and feel the inside: cold and damp is not ready; light and ringing when two pieces are struck together, with fresh cracks in the end grain, is. A moisture meter, if salvaged, reads dry basis and must be checked against two samples dried by method M.
5. **Burning.** Do not burn damp wood in a stove with a damped-down fire: it smokes, tars the chimney and fills the room with fumes (A01 ch 6 and A05 ch 5; a hot fire in a well-warmed flue is the rule).
6. **Peat, driftwood and other fuels** are in B04 ch 11. The same rule applies: they must be stacked open to the wind and finished near the heat, and their moisture and EMC are measured by weighing.

### 5.12 Dealing with mould

1. **Fix the water first.** Scrubbing mould without finding where the water comes from is wasted: it returns in weeks. Use section 5.9 to find the source.
2. **Protect yourself:** damp cloth over nose and mouth, gloves, old clothes you can wash, outdoors where possible; keep everyone vulnerable out (section 1, item 1).
3. **Do not dry-brush or sweep.** Wet the surface first with water and a little soap, wipe with a damp cloth, and wash the cloth outdoors.
4. **Hard surfaces** (stone, glass, tile, scrubbed timber): wash with soap and water, rinse, dry with a vent open. A vinegar rinse and a day in dry air or sun is the old remedy `[UNVERIFIED]`.
5. **Soft and porous things** (mattresses, straw bedding, upholstery, old thatch in the room, cloth with deep growth): burn or bury them outdoors if they are badly grown over; wash and dry light growth on cloth in hot water and sun if you can.
6. **Plaster, limewash and wood:** scrape back to sound material, dry the wall by warming and venting, and limewash it once it is dry `[UNVERIFIED]`.
7. **Food:** throw away mouldy soft food (section 1, item 6).
8. **Watch people.** Cough, wheeze, a stuffed nose and itching eyes that clear when a person leaves the house are signs; take them seriously (A03 ch 3 and ch 4).

## 6. Formulas and worked examples

For the reader who wants the formulas. Units: temperature T in °C, vapour pressure in hPa, absolute humidity in g/m^3.

- Saturation vapour pressure: es(T) = 6.1094 exp(17.625 T / (243.04 + T)) hPa (Magnus form; constants from a secondary excerpt, `[UNVERIFIED]`; es(0 °C) = 6.11 hPa and es(20 °C) = 23.3 hPa).
- Dew point: g = ln(RH/100) + 17.625 T / (243.04 + T); Td = 243.04 g / (17.625 - g).
- Absolute humidity: AH = 216.7 e / (T + 273.15), with e = RH/100 x es(T).
- Surface RH of a wall at temperature Ts in air of dew point Td: RH(surface) = 100 x es(Td) / es(Ts).
- Wet-bulb relation used for Table 5.1: e = es(Tw) - 0.00066 (1 + 0.00115 Tw) x 1013 x (T - Tw), RH = 100 e / es(T), assumed coefficient `[UNVERIFIED]`.
- Dry basis from wet basis: dry% = wet% / (1 - wet fraction).
- Fahrenheit: °F = °C x 9/5 + 32. 1 hPa = 100 Pa.

The calculations in sections 5.5 and 5.7 were re-run in the writing run with a short script and match the tables.

## 7. Tables

All tables are in section 5. For a single-page printout: Tables 5.1 (wet and dry bulb), 5.2 (dew point), 5.4 (wood EMC) and the quick-reference table below. Blank logs are in section 8 and are repeated in B04 ch 12.

## 8. Measurements, tolerances and logs

Temperature to 1 °C is enough for these tables. Weighing to 0.01 kg on samples over 0.5 kg gives about 2% on moisture content. The dew-point glass is good to 1 to 2 °C `[UNVERIFIED]`. Check any moisture meter against method M on two samples.

**Daily humidity log** (rule by hand): date | time | outdoor T | outdoor dry/wet | indoor T | indoor dry/wet | Td (glass or Table 5.1) | cold surfaces wet? (list) | test cloth or block weight | drying-day (D, M, W from B04 ch 1) | notes.

**Drying run log:** date | item and starting weight | load in room | stove fire (start, end) | vents open (low/high) | weight at 2 h | at 4 h | at 8 h | final weight | water removed.

**Mould and damp survey:** room | surface | wet? | mould? | suspected source | action | date done | rechecked.

## 9. Inspection and tests

- **Cold-surface test** each week on a window, a corner, the foot of an outer wall (section 5.4).
- **Weight test** on a cloth and a wooden block kept in the room: if they gain weight over a week, the house is getting wetter.
- **Steel test** monthly.
- **Flow test** of the drying room (section 5.8, step 6) each season.
- **Smell and look** of every store room at each visit.

## 10. Seasonal calendar

Months are given as spring, summer, autumn, winter; match them to your log, not to a calendar `[UNVERIFIED]`.

| Season | Work |
|---|---|
| Late winter | Survey: walk the house with the dew point and the cold-surface test. Clean and check vents, chimney and drying-room flow. Move stores that gained weight. |
| Spring | Cut and split firewood and peat early; stack in the open for the first stage; line and warm the worst cold walls while the weather is mild. |
| Summer (best drying) | Every drying day: dry hay, grain, peat and wood, wash and air bedding, mattresses and the damp cupboards; limewash dry walls; air books and papers; check roof and gutters. |
| Autumn | Move wood and peat under cover; finish the firewood store; stock the drying room; oil steel; check the stove and chimney (A01 ch 6); put food into raised stores. |
| Winter | Run the drying room; keep a daily log; vent every day, even in a gale; test stores monthly; keep a week of dry fuel indoors; watch chests of the household. |

## 11. Hazards, warning signs and what to do

| Sign | Hazard | What to do |
|---|---|---|
| Headache, nausea, drowsiness with a fire alight | Carbon monoxide | Everyone into fresh air at once; put the fire out; do not re-enter to rescue alone; A01 ch 6 |
| Cloth browning or smelling of scorch near a stove | Fire | Remove cloth; increase the distance; never leave unattended |
| Warm, steaming or sweet-smelling hay, grain or peat stack | Self-heating | Pull apart in the open on a calm day with water ready; do not bring indoors |
| Black or green growth over a hand's width | Spores | Section 5.12; keep vulnerable people out |
| Persistent cough, wheeze, fever in a damp house | Chest illness | Dry room; rest; A03 ch 3 and ch 4; trained help |
| Drip from ceiling or roof timbers | Leak or condensation | Light test for the leak; if no leak, cold bridge or closed outlet (B04 ch 5) |
| Soft, crumbling timber, fungus, a "wet-rot" smell | Decay | Prod with an awl; cut out; dry; replace; B04 ch 5, ch 11 |
| Floors or walls wet after rain with no roof leak | Ground water | B04 ch 5 (drains, damp-proofing) |
| Rust within days | Salt and damp | Oil; rinse salt; B04 ch 11 |

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Walls wet at cold corners only | Surface below dew point | Section 5.9, step 5: warm and line |
| Everything damp, all surfaces | Too much water made inside, or no air change | Section 5.7: make less water; vent; heat |
| Clothes stall at damp | Drying room sealed | Open both vents (section 5.8) |
| Firewood not below 20% after a year | EMC of outdoor air too high | Finish indoors beside a stove (section 5.11) |
| Mould returns after cleaning | Source of water not fixed | Section 5.9; do not scrub again until fixed |
| Drying room drips from the ceiling | Outlet too small; cold ceiling | Enlarge outlet; line ceiling; warm room |
| Stove smokes when drying room is vented | Vents compete with the flue draw | Add make-up air low (A01 ch 6); never close the chimney |
| Table values do not match what you see | Place, instrument, or method differs | Believe your log; recalibrate; local knowledge outranks the table |
| Wet-and-dry bulb readings vary widely | Not ventilated; sun; wick dry or dirty; thermometers differ | Swing again, shade, fresh wick, compare thermometers dry |

## 13. Four operating conditions

- **Standard:** heated drying room, thermometers or dew-point glass, scale, notebook, covered airy firewood store, raised stores.
- **Resource-constrained:** no thermometer scale; use the cold-surface test and the weighing method; dry by stove or hearth with a vent; racks near the ceiling of the room; airing place in the wind on dry days.
- **Emergency:** dry only socks, inner layers, tinder, seed and medicines, next to a warm body or a small fire at a safe distance, wrapped; discard or sun-dry the rest.
- **Last resort:** no heat, no dry day: keep wet clothing for outdoor work only and change to dry layers at rest; salt, smoke or dry food in the smoke of the cooking fire (B04 ch 8, A02 ch 3); accept some mould losses and use section 1 item 6 to decide what is unsafe.

## 14. Maintenance

Weekly: weigh samples, wipe condensation, clear vents. Monthly: check the roof and gutters from the ground, test stores, test the steel. Seasonal: check the chimney (A01 ch 6), the lining of cold walls, and the thatch or timber for soft spots with an awl. Yearly: review the log and move what is always wet.

## 15. Resource use

Time: a daily reading takes about 10 minutes; a weekly survey about an hour. Fuel: about 1 kg of dry wood for each 1.7 kg of water evaporated at stove efficiency 25% `[UNVERIFIED]`; drying a household's laundry in a month of wet weather may take a few tens of kilograms of wood or peat, so budget it in the fuel plan (B04 ch 10 and ch 11). Air drying costs nothing but is limited by the EMC.

## 16. Quick-reference table (print on one page)

| Item | Rule |
|---|---|
| Dew point | The temperature at which a surface gets wet from this air. Colder surface = wet |
| Dew-point glass | Cool shiny cup in water; read when its outside fogs; +/-1 to 2 °C |
| Wet and dry bulb | Swing; depression under 1 °C = saturated; 2 to 3 °C = damp; 5 °C or more = good drying |
| Mould | Starts near 78% surface RH at 20 to 25 °C, about 90% at 5 °C `[UNVERIFIED]` |
| Wood decay | At 20% or more moisture (dry basis); keep wood below it `[UNVERIFIED]` |
| Wood in the open here | Cannot dry below about 16% to 21% (RH 80% to 90%); finish by the stove |
| Moving air | Does not dry alone; it needs warmth and a way out for the damp air |
| Drying room | Low inlet, high outlet, stove with chimney, racks 1.0 to 1.5 m above, cloth 0.5 m from hot parts |
| Water a house makes | About 3 kg a day for four `[UNVERIFIED]`; make less, then vent |
| Air needed | About 400 m^3 of vented air per 1.7 kg of water at the section 5.7 swing |
| Fuel | About 1 kg dry wood per 1.7 kg water removed `[UNVERIFIED]` |
| Mould clean-up | Fix the water; wet first; cloth over face; no dry sweeping; vulnerable people out |
| CO | Fire plus a closed room kills: vent high and low; headache means out into the air |
| Hot hay or peat stack | Pull apart outdoors; do not bring indoors |

## 17. Cross-references and figure list

Cross-references by volume and chapter: B04 ch 1 (log and drying day), ch 2 and ch 3 (emergency drying), ch 5 (the house), ch 6 (a wet store of water), ch 7 (crop and hay moisture), ch 8 (food preserving), ch 10 (fuel plan and yearly schedule), ch 11 (peat, driftwood, oil and rust), ch 12 (cards); A01 ch 3 and ch 6; A02 ch 2 and ch 3; A03 ch 3, ch 4 and ch 6; A04 ch 2 and ch 6; A05 ch 5; A06 ch 3 and `development/A06/A06-ch3b-*`; A07 ch 4, ch 7 and ch 12; B01 (cold-side counterpart), B10 (shore salt), C09 (flooded stores).

Figures:

- B04-F01 (exists): dew point at a wall section, `development/illustrations/B04/B04-F01-dewpoint-wall-section.svg`.
- B04-F11 (planned): wet-and-dry bulb instrument and how to swing it.
- B04-F12 (planned): drying room section: stove, racks, low inlet, high outlet.
- B04-F13 (planned): firewood store: raised floor, open sides, roof, wind direction.

## 18. Sources and verification notes

### Sources

- D1 = `development/B04/B04-ch1-20261204T000000Z-humid-air-dewpoint-drying-mould.md`: sections 1 to 18, Tables 1 to 4, the weighing method, the survey, the drying arithmetic; D1's own source list records search excerpts only (a Magnus-formula constants excerpt, an extension wood moisture table, mould-limit excerpts, firewood extension excerpts, full pages not read). Calculation: `review/calc/B04_humidity_calc.py`, re-run.
- Section 5.3 wet-bulb table and sections 5.5 to 5.7 worked examples 3 and the house moisture arithmetic: computed in the writing run by hand script, not saved; coefficient assumed.
- A01 ch 6 as it stands (stove clearances, carbon monoxide, chimney draft); A06 central library chapter 3 and the A06 development draft on walls and moisture (read in the writing run, written for frost).
- No web lookup was made in this writing run.

### Verification notes ([UNVERIFIED] items, safety-critical first)

1. [UNVERIFIED] Carbon monoxide and stove-room safety: the vent rule and the 0.5 m cloth clearance are planning values; A01 ch 6 and the stove maker govern.
2. [UNVERIFIED] Mould health statements (section 5.12) and food-safety statements: no specialist or food-safety source read.
3. [UNVERIFIED] Self-heating of damp hay, grain and peat: general practice; temperatures and conditions not given.
4. [UNVERIFIED] Mould and decay limits (78% RH, 90% at 5 °C, 20% wood moisture) and the moisture basis of the 20% figure: from search excerpts in D1.
5. [UNVERIFIED] The Magnus constants and the equilibrium moisture table: excerpts; the wet-bulb coefficient in Table 5.1 was assumed.
6. [UNVERIFIED] Latent heat, stove efficiency, drying-room size and vent sizes, the 3 kg a day household water figure, and all climate figures in section 4.
7. [UNVERIFIED] The dew-point glass accuracy, the hair or cord hygrometer, the lime and salt absorbers, and the effect of limewash and vinegar on mould.
8. No specialist review (building scientist, public health) and no field test.
