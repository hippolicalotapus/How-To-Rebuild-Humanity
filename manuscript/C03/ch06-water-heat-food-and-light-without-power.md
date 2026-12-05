# C03 Chapter 6: Water, heat, food and light without power

Volume C03 Chapter 6: water, heat and cooking, cold food, light and sanitation when the grid is down and the pumps have stopped. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. No procedure in this chapter has been tried by the writer.

One page was read for this chapter: the US Ready.gov "Power Outages" page (updated 2026-06-04), logged in `registers/SOURCE-CACHE.md`. Everything else rests on pages already in that cache (EPA and CDC water treatment, CDC food holdover, Sphere water standards, sanitation distances, wood-stove clearances, firewood heat value, Ready.gov heat, CDC carbon monoxide) and on the earlier draft `development/C03/C03-ch1-20261204T020000Z-grid-loss-autonomy-and-critical-loads.md`. All arithmetic was re-run in code (`manuscript/C03/calc/ch06_calc.py`, output `ch06_calc.out.txt`). Every household load, stove efficiency, heat demand and pipe figure below is an **assumed planning value**, printed as such, and marked `[UNVERIFIED]` where it matters. Section 17 lists the unverified items, safety-critical ones first. The A volumes carry the full methods; this chapter does the **standing arithmetic** for a household with no mains power and cites them.

## Purpose and when to use this chapter

Use this chapter when the power has been out long enough that the first-day rules of chapter 2 are not enough and you are planning for days, weeks or a season. It answers six questions:

- How much water do we need, where does it come from without a pump, and how do we make it safe (section 4)?
- How do we heat a room and cook, in each season, without electricity and without poisoning ourselves (section 5)?
- How do we hold food cold with ice and thermal mass, and in what order do we eat and preserve it (sections 6 and 7)?
- How do we light a house at the least risk of fire and carbon monoxide (section 8)?
- What happens to sanitation when the pumps and sewers stop, and what do we do (section 9)?
- What does each of these cost in fuel, water and labour (section 10, a worked example)?

It is used with chapter 2 (the first hour, day and week: this chapter does not repeat its steps), chapter 5 (stored energy, generators, carbon monoxide at the generator), chapter 8 (medical devices and cold medicines), chapter 9 (pooling resources across a community) and chapter 11 (materials). Electrical wiring is not taught here (chapter 5, section 1; A05 ch 9).

## Triggers and signs

Read this chapter when: the outage has passed one day with no sign of return; the water has stopped, run brown, or run thin; you rely on well pumps, a pressure tank or an electric stove or furnace; the weather is below freezing or above 30 C; the fridge has not been opened for hours and there is a store of frozen food; or you are planning ahead for a household that must hold for a month or more.

Signs of trouble: a headache, nausea or drowsiness in more than one person while anything is burning (carbon monoxide, section 1); a smell of gas or fuel; a lamp, candle or stove too near cloth or curtains; water that tastes or smells odd; children or elderly people who are not drinking; and food that is warm to the hand.

## 1. Safety warnings first

> **Heat, light and cooking without power are where outage deaths happen. Read this before any other section.**
>
> 1. **Carbon monoxide (CO).** Burning anything in a closed space makes carbon monoxide, a gas with no smell, colour or taste. Wood, charcoal, gas, oil, kerosene, candles in quantity, vehicles and generators all make it. Charcoal grills, camp stoves, generators and gas stoves must be used **outdoors** and, for generators, at least 20 feet (6 m) from windows, doors and attached garages (Ready.gov and CDC, cached). **Never use a gas stove or oven to heat a home.** Fit a **battery-powered CO alarm** in every sleeping area and on every level, and test it (A05 ch 5; chapter 5, section 11). Symptoms: headache, dizziness, weakness, nausea, vomiting, chest pain, confusion, drowsiness; sleeping people die without waking. **If anyone has these while anything is burning: everyone out into fresh air, put the fire out, count heads, do not go back in, call for help** `[the symptom list is from the earlier draft's CDC reading; confirm against the page]`.
> 2. **Fire.** In an outage people use flame in the dark, in the cold, in a hurry. Keep flame away from curtains, bedding, paper and fuel. Never leave a candle, lamp or stove unattended or while you sleep. Never refuel a lamp, stove or generator while it is hot or lit. Keep a bucket of water or sand and, if you have it, a fire extinguisher by every fire and in each sleeping area. Stoves need clearance from walls (section 5, Table 3). Fire is also the main route by which a cold-weather outage kills.
> 3. **Do not use a wood stove or chimney that has not been checked.** A blocked or cracked flue fills the house with smoke and carbon monoxide. A stovepipe through a wall or roof is a fire. Follow A05 ch 5 for installing and sweeping.
> 4. **No home oxygen near flame.** Candles, matches, wood stoves and gas burners can ignite oxygen-rich air. Keep cylinders at least 5 ft (1.5 m) from any heat or flame (NFPA tip sheet, cached; chapter 8).
> 5. **Water.** Water that has stood, or come from a flooded, broken or backed-up system, can carry disease. Treat before drinking (section 4). Do not drink from a source near a latrine, a flood, an animal pen or a fuel spill.
> 6. **Food.** Discard perishable food that has been above 40 F (4 C) for 2 hours or more, or that smells or looks wrong; when in doubt, throw it out (Ready.gov, read this run). Do not taste to test.
> 7. **Cold and heat.** Cold kills faster than hunger. Heat above 90 F for days kills the old, the young and the ill; a fan is not enough (Ready.gov Heat, cached). Go to a warm or cool shared place if the house cannot be made safe.
> 8. **Battery lights and electricity.** Never wire anything into house circuits from this chapter. Plug appliances into a generator with an outdoor-rated cord; never into a wall socket (chapter 5).
> 9. **People who depend on medical equipment or cold medicines** are in chapter 8 and chapter 2 section 6; treat them first.

## 2. Prerequisites and what you need

Needed: containers for water (food-grade, with lids); a large pot; household bleach that is plain, 5 to 9 percent, unscented (check the label); a dropper or a spoon; a stove or fire-place you have checked; wood or fuel; a thermometer for the fridge and freezer; a torch, a lantern and spare batteries; buckets with lids; soap; a pencil and paper. Cited, not repeated:

- water sources, volumes and treatment: A01 ch 2 and ch 3; wells, cisterns and hand pumps: A06 (Vol 6) ch 4;
- shelter, clothing and keeping warm: A01 ch 4; fire and light: A01 ch 5; heating safely and carbon monoxide: A01 ch 6; A05 ch 5 (stoves and chimneys);
- the food ledger and the eat-first order: A01 ch 9; preserving food: A02 (Vol 2) ch 3; nutrition: A02 ch 4;
- hygiene and sanitation: A03 ch 1 and ch 5; sick-room and rehydration: A03 ch 4;
- energy and power budgets: chapter 5; the first day and week: chapter 2.

Seasons and climate: this book was written for central Alberta (cold continental). In other places, read the climate volume (B01 to B11) for the season, then use the arithmetic here with your own numbers.

## 3. Principles

1. **Use fire, sun and ice for heat and cold, and keep electricity for what only electricity does** (chapter 5). Heat is the expensive load.
2. **Water first.** A person lives days without food and hours to days without water, according to heat. Store before you need it; treat what you take.
3. **Every flame has a price: oxygen, carbon monoxide, fire.** Count it before you light it.
4. **Thermal mass is a free battery.** Ice, a full freezer and a cold cellar carry cold for days; a masonry stove carries heat for hours.
5. **Eat the thawing food first, preserve what you can, and waste nothing.** The order matters more than the amount.
6. **Sanitation is food and water safety by another route.** When the toilet will not flush, an organised latrine saves more lives than any pill.
7. **Rank by consequence.** Medical needs, then water, then heat in cold weather (or cooling in heat), then cold food, then light, then comfort.

## 4. Water

### 4.1 How much (Table 1)

The cached Sphere Handbook figures give a **minimum of 15 litres per person per day** for drinking, cooking and hygiene, and up to 20 litres in extreme climate or where medical or cooking need is high (Sphere summary, cached). The older edition (cached) breaks the 15 litres into a survival intake of 2.5 to 3 litres, hygiene 2 to 6, cooking 3 to 6, a total range of 7.5 to 15 litres. These are humanitarian standards for people in emergencies; a household can live on less for days but not for weeks without harm. Plan by days, in tiers:

| Tier | Litres per person per day | Use | Lasts for |
|---|---|---|---|
| Survival | 3 | drinking and the barest cooking | a few days only; sick people and hot weather need more |
| Short emergency | 7.5 | drinking, cooking, hand washing | up to about a week |
| Standard | 15 | drinking, cooking, hygiene, washing dishes | weeks, with care |
| High need | 20 | hot weather, illness, breastfeeding, heavy work, wounds | as needed |

**Table 2. Water to store (litres), by persons, litres a day and days (arithmetic in `ch06_calc.py`).**

| Persons | 3 L/day, 7 d | 7.5 L/day, 14 d | 15 L/day, 14 d | 15 L/day, 30 d |
|---|---|---|---|---|
| 2 | 42 | 210 | 420 | 900 |
| 4 | 84 | 420 | 840 | 1,800 |
| 6 | 126 | 630 | 1,260 | 2,700 |

Hand check: 4 persons x 15 L x 14 days = 840 L. Add water for animals, food gardens and fire fighting if you keep them. One litre weighs 1 kg, so 840 litres is 840 kg: a tank, a cistern or many containers, not a cupboard. Replace stored water at intervals (CDC advice is every six months; page cached for an earlier run but not re-read this run `[UNVERIFIED]`).

### 4.2 Where water comes from without a pump

In order of preference, with the usual cautions (A01 ch 2; A06 ch 4):

1. **Stored water** already in containers, a water heater (drain from the bottom valve; turn off power or gas and let it cool first), toilet cisterns (the tank, not the bowl; the CDC radiation-safety page, cached, lists tank water as free of fallout; that the tank is otherwise clean unless chemicals were added is general knowledge `[UNVERIFIED]`) and the pipes (open the highest tap to let the pipes drain). Close the main valve first so stale or contaminated water does not flow back.
2. **Rain and melt.** Clean roofs and clean snow. Boil or treat. Roofs have bird droppings, dust and lead paint (Health Canada, cached: buildings from before 1960 probably have lead paint; avoiding roof water from roofs with old paint or lead flashing is a precaution of this book `[UNVERIFIED]`).
3. **A well with a hand pump or a bucket.** An electric well pump stops with the power; a hand pump (A06 ch 4; A05 for wheels) restores supply. A shallow well can be drawn by bucket and rope, with the cover on between draws. Keep stock and latrines away from it (section 9). Treat the water.
4. **Gravity feed.** A tank higher than the taps gives pressure without a pump: every metre of height gives about 9.8 kilopascals (kPa), so 3 m of head gives about 29 kPa (a trickle from a tap) and 10 m about 98 kPa (about the pressure of a mains supply). A tank on a hill or a high roof can feed a house through a pipe; it needs a lid, a screen and a filling plan (A06 ch 4).
5. **Streams, ponds and rivers.** Carry in clean, closed containers; settle, filter through cloth, then boil or treat. These are the worst sources after a flood, a spill, or a dead animal upstream.

**Suction limits.** A pump that pulls water up from below ("suction lift") cannot lift more than about 10 metres in theory and about 6 to 7 metres in practice `[UNVERIFIED: practical figure from general knowledge; confirm in A06 ch 4]`. Deeper wells need a pump that sits in the well or a rope and bucket.

**Carrying.** 15 litres a person a day for four people is 60 kg a day. At 250 m each way, twice a day, that is an hour of someone's day. A cart, a yoke or a wheelbarrow helps (A05 ch 11). The Sphere standard (cached) for the distance to a water point is 500 m or less and a queue no longer than 15 to 30 minutes; one hand pump per 500 people (older edition) or per 250 (current summary).

### 4.3 Making it safe

Use the EPA and CDC methods already cached. **Boiling is the best.** Bring water to a **rolling boil for 1 minute**, and for **3 minutes at altitude** (the CDC page says above 6,500 ft, about 1,980 m; the EPA page says above 5,000 ft and prints 1,000 m, which is a mismatch recorded in the cache: 5,000 ft is 1,524 m). The cautious rule is to boil for 3 minutes above about 1,500 m. Let it cool, covered. Cloudy water: filter it through a clean cloth first.

If you cannot boil, **household bleach** (plain, unscented, 5 to 9 percent sodium hypochlorite, CDC; the EPA page names 6 and 8.25 percent): **2 drops per litre** (8 drops per gallon of 6 percent, 6 drops of 8.25 percent), stirred, then **stand for 30 minutes**; the water should have a slight chlorine smell; if not, repeat the dose and wait 15 more minutes. **Double the dose for cloudy, coloured or very cold water.** For 1 percent bleach, 10 drops per litre. Do not use scented, colour-safe or cleaner-mixed bleach. Chlorine tablets and iodine do not kill Cryptosporidium (CDC); chlorine dioxide does if used as directed. Iodine tincture (2 percent) is 5 drops per litre, 10 if cloudy, 30 minutes, **not for pregnant women, people with thyroid disease, or for more than a few weeks** (CDC, EPA).

Store treated water in clean, covered containers. Never put your hand or a cup into the store; pour from a tap or use a dipper kept for the purpose. Dilute bleach in a closed dark bottle keeps strength for months to a year or more (a 1982 study, cached, found about 5 percent loss a year for a 1 percent solution in closed amber glass); a bottle of full-strength bleach loses strength faster, so date it.

### 4.4 Water use that saves water

Wash dishes in one basin and rinse in a second; use the rinse water to flush a bucket toilet; wash hands with a small stream (tippy-tap, section 9); put cooking water to a second use; keep a drinking bucket with a lid and a dipper; and stop leaks.

## 5. Heat and cooking by season

### 5.1 The aims and the numbers

In cold weather the aim is **one warm room**, not a warm house. Close doors, hang blankets over doorways and windows, move bedding into the room, put on all your clothes, and keep out of the wind (A01 ch 4). In hot weather the aim is a **cool room, shade and water** (Ready.gov Heat, cached: a fan is not a primary cooling device; heat stroke signs are above 103 F, hot red dry skin and confusion).

**How much wood?** The heat in wood: air-dried wood (12 to 20 percent moisture) gives about 13 to 16 megajoules (MJ) per kg; oven-dry about 18.5 MJ/kg (FAO terminology page, cached). A stove delivers only part of that to the room (the efficiency of a stove is **assumed** here; none was read this run). Table 3 shows the wood needed for a heat demand of 1, 2 and 3 kilowatts averaged over a day (a small, well-closed room, a small house, a poorly kept house in a hard frost; assumed values; measure yours). 1 kW for a day is 24 kWh, or 86 MJ.

**Table 3. Wood per day (kg), by average heat demand, stove efficiency and wood (arithmetic in `ch06_calc.py`).**

| Average heat demand | Stove 50 percent, wood 13 MJ/kg | Stove 60 percent, wood 16 MJ/kg |
|---|---|---|
| 1 kW (one small room) | 13 kg | 9 kg |
| 2 kW (a small house) | 27 kg | 18 kg |
| 3 kW (a house in hard frost) | 40 kg | 27 kg |

For 30 days at 3 kW with the poorer figures, about 1,200 kg of wood, which is about the load of a small trailer. **Dry the wood**: green wood has less heat, makes creosote and smoke, and burns badly. **Plan a store before the season** (A01 ch 5; A05 ch 5). Clearance and installation: an **unprotected radiant stove needs 36 in (about 90 cm) from combustible walls, a circulating stove 12 in, stovepipe 18 in** (Purdue extension table, cached from an NFPA table of 1976; the NFPA 211 version in the Maine page was partly garbled in transfer). A 28-gauge sheet-metal shield spaced 1 in out from the wall cuts the clearances to about 12 in for a radiant stove, 4 in for a circulating stove and 9 in for the pipe. These are old figures `[UNVERIFIED against the current code]`; where they matter, use a listed stove, follow its label, and ask a fire officer.

### 5.2 Cooking

Boiling water for a household takes little fuel compared with heating a house: 1 litre from 10 C to 100 C takes about 377 kJ (0.105 kWh). Twenty litres a day is about 7.5 MJ: about 6 kg of wood on an open fire (efficiency assumed 10 percent) or about 2 kg on a good enclosed stove (30 percent, assumed). Cook **outdoors** on a camp stove or a fire pit, with a windbreak and a stable pot stand, or on a **checked wood stove with a vented flue**. Never cook with charcoal or a camp stove inside a house, garage, tent or porch, even with the door open. A lid on the pot halves the fuel. Soak beans and grains. Cook once for the day and keep the food hot in an insulated box (a wicker or cardboard box lined with straw or blankets; the hay-box method, A01 ch 5). Cook meat and eggs through: the cached Health Canada safe-temperature table gives 71 C for ground meats and pork, 74 C for poultry pieces, egg dishes and leftovers, 82 C for a whole bird, 70 C for fish and 74 C for shellfish; a thermometer is worth having.

### 5.3 By season

**Deep winter (below -10 C).** One warm room. Wood stove with a proper flue, checked, swept and with a CO alarm in the room. Keep water from freezing: drain taps and pipes that cannot be heated, or let one tap drip (not tested here). The first danger is a house that cools below freezing in a day or two if heat stops. If the house cannot be warmed, **leave for a place that can** (a community centre, a neighbour with a stove): cold kills faster than hunger. Wind chill matters outdoors: exposed skin can freeze in 10 to 30 minutes at -28 to -39 and in under 2 minutes at -55 or colder (Environment Canada, cached).

**Spring and autumn.** The risk is the cold night and the wet day. Stove in the evening, windows opened in the afternoon. Food keeps better outdoors in the shade at 0 to 4 C but not in direct sun or above freezing for long. Collect rain; cut wood now.

**Summer and hot weather.** The danger is heat and spoiled food (Ready.gov Heat; Ready.gov Power Outages). Stay low and in the shade, wet cloths on head, neck, armpits and groin, small sips of water, loose light clothing. Open windows at night and close them with shutters or sheets in the day. Go to a cool shared place if the temperature is above 90 F (32 C) for days, or if someone shows confusion, hot red dry skin or a temperature above 103 F (39.4 C) (Ready.gov Heat). Cook in the cool of the morning or evening, outdoors. Food spoils quickly: the danger zone is 40 to 140 F (4 to 60 C), never more than 2 hours, or 1 hour above 90 F (USDA, cached).

### 5.4 Fire watch

In every cold-weather household, one person is **fire watch** at night in turn: checks the stove, the pipe, the wall behind it and the CO alarm, and wakes the household if anything is wrong. A stove must never be closed down so low that it smokes into the room. Empty ash into a metal bucket with a lid and leave it outdoors on bare ground; ash can stay hot for days.

## 6. Holding food cold

### 6.1 The holdover times

With the doors shut, an unopened refrigerator keeps food safely cold for about **4 hours**; a **full freezer for about 48 hours**; a **half-full freezer for about 24 hours** (CDC page dated 2025-11-24, cached, and Ready.gov, read this run, for the 4 hours and 48 hours). Discard perishable food from the refrigerator after 4 hours without power or a cold source; discard food that has thawed or is above 40 F. Thawed food that still has ice crystals or is at 40 F or below may be refrozen or cooked (CDC). Keep an **appliance thermometer** in the fridge and the freezer, and note the time of the outage on the door.

### 6.2 Ice arithmetic

Ice absorbs **334 kJ per kilogram** as it melts (physical value, from memory, not re-read this run `[UNVERIFIED]`). A closed refrigerator in a warm room gains heat at some power (assumed 40 W; measure it with the test below). Then:

- the ice melting per day is: watts x 86,400 s / 334,000 J/kg;
- 20 W needs about **5.2 kg** of ice a day; 40 W about **10.3 kg**; 80 W about **20.7 kg**.

**Thermal mass of a freezer.** A 2 kg block of ice frozen at -18 C absorbs about 744 kJ in warming to 0 C and melting, enough to hold 40 W for about 5 hours; ten such blocks hold 40 W for about 2.2 days (assumed specific heat of ice 2.1 kJ/kg C). Fill the empty space in the freezer with water in containers filled to about nine-tenths (so they do not burst when frozen), freeze them while the power is on and keep them there. In a long outage, move frozen blocks to the fridge and a cooler.

**Test your fridge.** Put 5 kg of ice in a cooler or the closed fridge on a mild day, measure the water after 24 hours, and compute: heat gain in watts is about 3.87 W for each kg of ice melted per day. Ten kilograms melted a day is about 40 W. Ignores warming of the water, so a rough figure.

**Where cold comes from without power:** snow and ice from outdoors (in a cold climate, a snow-filled box in the shade is a freezer), a cold cellar or a shaded north wall, and a cooler packed with ice. In hot weather, ice is rare; hold food in the shade, wet cloth over a clay pot, or a pit; **none of these is a replacement for a freezer and none is tested here** `[UNVERIFIED]`.

### 6.3 Opening the door

Every opening lets warm air in. Open the fridge only to take food out, make a list on the door of what is in it, and take everything for the meal at once. Do not open the freezer.

## 7. The eat-first and preserve order

When the power fails, the food in the house has a clock on it. Eat and preserve in this order (A01 ch 9 for the food ledger; A02 ch 3 for preserving):

1. **Fresh food that spoils in hours:** cooked leftovers, cut fruit and vegetables, fish, raw meat, minced meat, dairy, eggs. Eat within the 4 hours or cook and eat today. Give the extra to neighbours or a community meal (chapter 9).
2. **Thawing freezer food, in order of how fast it spoils:** fish and shellfish, poultry, ground meat, other meat, cooked dishes, then bread and vegetables, then fruit. Cook and eat; do not refreeze food that has been above 40 F for 2 hours or more. If you have a cold outdoor space below freezing, you can keep it frozen for days.
3. **Refrigerated food that keeps longer:** hard cheese, butter, eggs in the shell, uncut vegetables and fruit, cured meats, opened jars of pickles. These last days to weeks cold, and many days longer cool (keep them cool and dark).
4. **Canned, dried and stored staples:** last, and for weeks to months. Keep the tin of food safe: discard bulging, open, damaged or leaking cans and cans that spurt or foam when opened (CDC, cached). Nothing on dented cans was found in the cached page.
5. **Preserve what you cannot eat in time:** dry sliced meat and fruit in sun and wind, smoke and salt (A02 ch 3), make a stew and boil it daily, or can it if you have jars and know the method. Home canning needs the right pressure and time for the food and altitude (boiling-water canner: add 5 minutes at 1,001 to 3,000 ft, 10 minutes at 3,001 to 6,000 ft; pressure canner: weighted gauge 15 lb above 1,000 ft; Penn State, cached). Do not can low-acid food in a boiling-water canner.

Plan a daily meal and a ration for the group; share what you cannot keep (A08 ch 4).

**Do not use dry ice or other cold sources in a closed room** (carbon dioxide builds up) `[UNVERIFIED: general safety point; no source read]`.

## 8. Light

### 8.1 Choosing a light

| Light | Good for | Costs |
|---|---|---|
| Battery LED torch or lantern | reading, tasks, walking; the safest | batteries (a small LED lantern at 3 W for 4 hours a day for 14 days is 168 Wh, about 14 Ah at 12 V, assumed) |
| Head torch | hands-free work, nights, searches | batteries |
| Solar lantern | days of charging; no fuel | cloud and winter |
| Candle | emergency only, short use | fire; a candle left alone burns a house |
| Oil or fuel lamp (kerosene, vegetable oil) | long stretches in a well-ventilated room | fire; smoke; some carbon monoxide; refuelling when cold only |
| Fire or stove | light and heat together | smoke, CO, fire |
| Daylight | everything possible | free; work by it |

**Order:** daylight first, then battery or solar LED, then a lamp, and a candle last.

### 8.2 The fire and carbon monoxide costs

- **A flame must be on a stable, non-combustible base, in a holder, with 30 cm clear on all sides and above** (the clearance is a cautious value from general practice `[UNVERIFIED]`).
- **Never leave a flame unattended or while sleeping.** Use a battery light by the bed.
- **Ventilate.** A candle or lamp burning in a small closed room adds carbon monoxide and uses oxygen; a room with a candle or lamp needs fresh air. A CO alarm is a back-up, not a licence.
- **Never use a gas stove or oven, a charcoal or camp stove or a generator inside to give light or heat** (Ready.gov).
- **No flame near oxygen equipment** (section 1).
- **Do not light a flame after a blast, fire, flood or earthquake until you have checked for a gas smell** (volume C06 ch 4; A01 ch 5).
- **Lamp fuel in approved containers, outdoors.** Fill lamps outdoors, cold, away from flame.
- **Keep a torch in every room and a head torch by every bed.** Every household member needs a flashlight (Ready.gov).

### 8.3 Saving battery light

Use LED lights only. Use one lantern in the shared room and head torches for tasks. Keep batteries warm, spare and dated; rechargeable batteries are charged from a bank or a solar panel (chapter 5, section 10). A hand-crank or solar light is a back-up. Time of dark is long in winter: sleep early, rise with the light, do chores by day, and plan work for the hours of daylight.

## 9. Sanitation when the pumps stop

### 9.1 What changes

Flush toilets need water and a working sewer. When the water stops, or the sewer backs up, the toilet is a hazard. A lift pump or a power-fed sewage works may fail, and a street that is out for a long time can send sewage back into a house. **Do not keep flushing a toilet that does not clear**, and do not use one that is backing up (A03 ch 5; A01 ch 3).

### 9.2 The bucket toilet

For a few days to weeks: a 20 litre bucket with a lid and a seat (or a toilet seat on a frame), lined with a strong bag, with a scoop of ash, sawdust or dry soil or lime after each use to cover. When the bag is three-quarters full, tie it and take it to the latrine or a pit; keep a second bucket for urine if you wish, and pour urine into a soak pit away from water. The earlier draft's figures: for four people, about 6 litres a day of waste volume (assumed 1.5 litres a person a day; measure), so 84 litres in 14 days. Wash your hands after every use (section 9.4). See A03 ch 5 for the details and for the compost option.

### 9.3 The pit latrine for longer

Dig a pit, at least **30 m from any water source** and **the bottom at least 1.5 m above the water table** (Global WASH Cluster, July 2021, cached; wider in fissured rock or limestone), downslope of wells and out of flood paths, **no more than 50 m from the dwellings** (Sphere 2011 via OpenLearn, cached) so people use it at night. Cover the pit, a seat or a squat slab, a screen for privacy, a lid or a hand-washing station beside it. After each use, cover with soil or ash. Fill the pit to 0.5 m from the top, then fill it with soil and dig a new one `[UNVERIFIED: the 0.5 m figure is a common practice, not read]`. A shared latrine for many households needs a rota for cleaning and a person in charge (chapter 9).

### 9.4 Hand washing, and disinfecting

Hand washing is the most important sanitation act. Wash with soap and water after the toilet, before eating and before preparing food, **40 to 60 seconds** for a wash, or **20 to 30 seconds** to rub with an alcohol hand-rub (WHO brochure, cached). A **tippy-tap** (a jug with a small hole or a tilting bottle hung from a frame, with a bar of soap on a string) saves water: a litre is enough for several washes.

Disinfect buckets, seats, door handles and surfaces with household bleach: **5 tablespoons (1/3 cup) per gallon or 4 teaspoons per quart** of room-temperature water, wet the surface for at least 1 minute, mix fresh each day (CDC, cached; the bleach must be 5 to 9 percent; never mix with other cleaners; ventilate). That is about 2 percent by volume of the bottle strength.

### 9.5 Washing, laundry and waste

Wash clothes and bedding in hot water at least 130 F (54 C) when someone has lice, scabies or a diarrhoea illness (CDC, cached for lice), and dry on high heat or in strong sun. Burn or bury rubbish away from water; keep rubbish in lidded containers so flies and rats cannot get to it. In a long outage, expect diarrhoea; give plenty of fluids (A03 ch 4).

## 10. A worked example: a household of four, a winter week without power

Assumptions: four people, a small house in hard frost (3 kW average heat demand), a wood stove, a well with an electric pump, a fridge and a freezer full of food, a car, a CO alarm in each bedroom.

**Day 1 (chapter 2).** Check for gas smell and neighbours. Close the main water valve. Fill every container: 15 L x 4 persons x 7 days is 420 litres, so fill bath, buckets, the water heater and pots now, and treat them (section 4.3). Light the stove, one warm room. Move bedding in. Put the thermometer in the fridge and freezer, note the time. Fire watch in turn.

**Water.** The well pump is dead. Draw by bucket, treat with bleach 2 drops per litre, 30 minutes. 420 litres is 420 kg, so keep it in the cellar, not upstairs. Use 7.5 L per person per day if short; 15 if it can be kept.

**Heat.** 3 kW, stove at 50 percent, wood at 13 MJ/kg: about 40 kg a day, 280 kg for the week (Table 3). If only the shared room is heated, 1 kW gives about 13 kg a day. Choose the one room.

**Cold food.** Eat the fridge by hour 4: cook the meat, fish and eggs the first evening for the whole household and the neighbours. The freezer: leave shut; a full freezer holds about 48 hours. By day 2, move to the outside cold box if it is below freezing; if above, eat in the order of section 7. 10 kg of ice a day is not available; do not rely on ice.

**Light.** One lantern at 3 W for 4 hours a day is 12 Wh a day, so 84 Wh for the week; head torches by every bed; no candles in the bedrooms.

**Sanitation.** Bucket toilet with ash; 6 litres a day of waste; hand-washing station by the door with 1 litre of water a wash.

**CO.** CO alarms tested on day 1; stove flue checked; no cooking on the stove with the door closed unless it is a vented wood stove; no generator inside; the stove not left to smoulder overnight.

**What it costs for the week:** about 420 litres of water, 280 kg of wood, a few tens of watt-hours of light, 20 minutes a day of fire watch and 90 minutes a day of water and wood labour for the group. All are assumed values; replace them with yours.

## 11. Tests and inspection (do these before an outage)

1. **Water test.** Write the day's use of water for each person for three days, with a measuring jug, and divide. Compare with Table 1.
2. **Storage check.** Count your containers and litres. Date them. Make sure the lids fit.
3. **Bleach check.** Read the label (5 to 9 percent, unscented). Practise the dose in a jug with a dropper and count the drops.
4. **Stove and flue check.** Sweep the flue; check clearances from walls; test the CO alarm; burn a small test fire outdoors or with the window open and check for smoke.
5. **Wood store.** Count and date the wood; measure the daily burn of the stove on a cold day (weigh the wood).
6. **Fridge test.** Section 6.2: ice melt in 24 hours.
7. **Light check.** Torch in every room; batteries tested; spare set; lamp fuel stored outdoors.
8. **Latrine and bucket drill.** Make the bucket toilet and the hand-washing station once, at home, in a day.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Headache, nausea, drowsiness indoors | carbon monoxide | everyone out, fire out, count heads, call for help (section 1) |
| Smoke in the room | blocked flue, wet wood, cold chimney | open a window, damp the fire, check the flue |
| Stove glows or the wall behind it is hot | clearances too small | put the fire out; move the stove or fit a shield |
| Water cloudy or smells | surface source, or a dirty store | filter through cloth, double the dose, or boil |
| Water has no chlorine smell after 30 minutes | bleach weak or water dirty | repeat the dose, wait 15 minutes (EPA) |
| Fridge above 40 F after 4 hours | door opened, no ice | discard; section 7 |
| Wood runs out early | green wood, leaks, big house | heat one room; burn dry wood; use the cold box |
| Pipes freeze | no heat | drain; keep one tap running; thaw gently, never with a flame |
| Diarrhoea in the household | unsafe water, poor hand washing | fluids; boil all water; wash hands; sanitation (A03 ch 4) |
| Latrine smells or flies | uncovered, too near water | cover with soil or ash after use; move; section 9.3 |
| Batteries flat | LED use too high | one lantern; solar; chapter 5 |

## 13. Standard, resource-constrained and emergency variants

**Standard.** Stored water for 14 days (Table 2), a checked wood stove and a store of dry wood, CO alarms, an appliance thermometer, a bleach dropper, bucket toilets, battery lanterns and spares, and a written plan.

**Resource-constrained.** No stored water: collect from the water heater and pipes at once, treat all, and find a source. No stove: one room, blankets, insulated shelter, a camp stove outdoors for hot food. No CO alarm: keep a window open an inch and a fire watch awake. No bleach: boil for 1 minute (3 minutes at altitude).

**Emergency.** Power out in hard frost, no stove, a child present: go to a warmer shelter, a neighbour or a community centre. Bring water, blankets and medicines. If you must stay, one room, bedding together, all clothes on, sleep in a group, **no charcoal, no gas stove, no generator indoors**.

**Last resort.** Water: any water, boiled. Heat: bodies, bedding and an insulated room. Food: eat what is thawing. Light: the sun. Sanitation: a bucket, ash and hand washing.

## 14. What NOT to do

1. Do not use a charcoal grill, camp stove, gas oven, generator or vehicle indoors, in a garage or in a tent; open doors do not make it safe.
2. Do not heat a room with a gas oven or stovetop.
3. Do not leave a flame, a candle or a lamp unattended or while sleeping.
4. Do not refuel a lamp, stove or generator while hot or lit.
5. Do not use an unchecked chimney or stovepipe, or a wood stove with less than the wall clearance.
6. Do not drink untreated water from a stream, a flooded well or a cistern with a body in it.
7. Do not use scented, thickened or mixed bleach for water.
8. Do not open the fridge or freezer for browsing.
9. Do not refreeze food that has been above 40 F for 2 hours or more, and do not taste to test.
10. Do not can low-acid food in a boiling-water canner.
11. Do not put a latrine within 30 m of a water source or in a flood path, and do not let children play near it.
12. Do not light a flame in a damaged building until you have checked for gas.
13. Do not run a generator in a garage, under an overhang, or near a window; do not plug it into a wall socket (chapter 5).
14. Do not burn treated wood, plastic, or rubbish in a stove.
15. Do not leave a sick, elderly or very young person alone in the cold or the heat.

## 15. Quick-reference card (print on one page)

> **WATER, HEAT, FOOD, LIGHT: ONE PAGE**
>
> **CO:** nothing that burns inside a closed space. Gas stove, charcoal, camp stove, generator: **outdoors**. Alarm in every bedroom. Headache or nausea with a fire: **everyone out**.
>
> **Water:** 15 L a person a day (3 L survival, 7.5 L short). 4 people, 14 days: 840 L. Boil 1 min (3 min above about 1,500 m) or bleach 2 drops per L, wait 30 min, double if cloudy or cold. Stored water: heater, cisterns (tank), pipes.
>
> **Heat:** one warm room. Wood per day: 1 kW about 13 kg, 3 kW about 40 kg (assumed). Dry wood. Stove: 36 in from a wall (radiant), pipe 18 in. Fire watch at night. Metal bucket for ash.
>
> **Food:** fridge 4 h, full freezer 48 h, half 24 h, door shut. Discard above 40 F for 2 h. Eat first: fridge fresh, then thawing freezer, then the rest. Ice for a fridge: about 10 kg a day (40 W, assumed).
>
> **Light:** daylight, then LED, then lamp, candle last. No flame while asleep. 30 cm clear. No flame near oxygen. Sniff for gas first after a blast.
>
> **Sanitation:** bucket, bag, ash; cover; hands 40 to 60 s with soap. Pit latrine 30 m from water, 1.5 m above the water table. Bleach on surfaces: 5 tbsp per gallon, 1 minute.
>
> **Medicines and devices:** chapter 8.

## 16. Cross-references

C03: chapter 2 (first hour, day, week), chapter 5 (loads, batteries, generators, CO at the generator), chapter 7 (communications), chapter 8 (medical devices, oxygen, cold medicines), chapter 9 (community pooling), chapter 10 (recovery), chapter 11 (materials), chapter 12 (cards). A01 ch 2, 3, 4, 5, 6, 9; A02 ch 3, 4; A03 ch 1, 4, 5; A05 ch 5, 9, 11; A06 ch 3, 4; A08 ch 4. B01 to B11 for season. C06 ch 4 (flame after a blast); C09 for flood water; C05 for ash on a roof and in water.

## 17. Sources and verification notes

### 17.1 What was read

One page was read this run: US Ready.gov, "Power Outages", last updated 2026-06-04 (logged in `registers/SOURCE-CACHE.md`, task T3): fridge about 4 hours and full freezer about 48 hours with doors shut; discard food at 40 F or higher for 2 hours or more; never heat a home with a gas stove or oven; generators, camp stoves and charcoal grills outdoors at least 20 feet from windows; CO detectors with battery backup on every level; a flashlight for every household member; unplug appliances. The page gives no advice on candles or lamps.

All of the following were already in the cache and were **not** re-read: EPA and CDC water treatment and boil times; Sphere water standards; CDC food holdover (dated 2025-11-24); Health Canada safe cooking temperatures; USDA danger zone; Penn State canning; Purdue and Maine stove clearances; FAO firewood heat values; Global WASH Cluster latrine distances; CDC bleach disinfection; WHO hand hygiene brochure; Environment Canada wind chill; Ready.gov Heat; NFPA oxygen sheet; CDC carbon monoxide page; CDC lice. Their cache entries state what each page says; where a figure here goes beyond an entry, it is marked.

### 17.2 Arithmetic

Re-run in `manuscript/C03/calc/ch06_calc.py` (output `ch06_calc.out.txt`): Table 2, Table 3, ice per day, thermal mass of a freezer, boiling energy, bucket toilet volume, bleach percentage, lantern energy, gravity head. No independent re-run.

### 17.3 Safety-critical items for the verifier, first

1. **Carbon monoxide rules and the 20 ft distance** (Ready.gov, read; CDC page cached). The symptom list is from the earlier draft's reading and should be confirmed against a CDC page. A health-agency reviewer should check it.
2. **Stove clearances** (36, 12, 18 in): from a 1986 extension sheet quoting a 1976 NFPA table; old; the NFPA 211 table was garbled in the cache. A fire-safety reviewer must replace these with the current code.
3. **The 30 cm clearance for flames** and **the idea that candle and lamp use adds CO**: general practice, not sourced.
4. **Bleach doses and times**: from the EPA and CDC pages, cached; the altitude mismatch in the EPA page (5,000 ft printed as 1,000 m) is recorded in the cache; the cautious boil rule here is 3 minutes above about 1,500 m.
5. **Heat demand (1, 2, 3 kW), stove efficiency (50 and 60 percent), open-fire and stove cooking efficiencies (10 and 30 percent):** assumed, not sourced.
6. **Practical suction lift (about 6 to 7 m), the latent heat of ice (334 kJ/kg), specific heat of ice (2.1 kJ/kg C), the 40 W fridge heat gain, bucket toilet volume (1.5 L a person a day):** physical values from memory or assumed.
7. **Dry ice and food-cold pit or pot advice:** not sourced.
8. **Water storage interval** (six months): from a cached search entry, not re-read.

### 17.4 Not done

No specialist review, no field test, no print proof. No figure drawn. No source on candle or lamp carbon monoxide emissions was read. Nothing on evaporative coolers, clay pots or root cellars was tested. Pumps and sanitation continuity for a whole town (the proposed C03 ch 4 material) is only treated at household scale; the town scale is chapter 9.

## 18. Figure list (descriptions for the illustrator; no files yet)

1. **Water ladder.** A staircase from "3 L survival" through "7.5 L short" and "15 L standard" to "20 L high need", with a household of four and the litres for 14 days beside each step.
2. **Gravity feed.** A tank on a hill, a pipe, a tap, with the head in metres and kPa marked.
3. **One warm room.** A plan with a stove, a blanket across a doorway, bedding in a heap, a CO alarm at head height, a fire watch seat, a metal ash bucket outside.
4. **The freezer as battery.** A freezer with jugs of ice, a fridge with a cooler, and a bar showing hours held at 40 W for 1, 5 and 10 jugs.
5. **Stove clearances.** A stove, a wall and a shield with the distances (36 in, 12 in, 18 in; shield spaced 1 in).
6. **Latrine and hand-washing.** A pit with a slab and cover, a tippy-tap and a bucket toilet; 30 m from the well marked.
