# B09 Chapter 4: Mountain weather: reading the sky, foehn, wind chill and lightning

Volume B09 Mountains. Chapter status: complete draft, written 2026-12-05 by task T2 from development draft B09-ch2-20261203T203000Z. Not specialist-reviewed (a meteorologist, a structural engineer and a first-aid trainer are needed), not field-tested, no paper-only walkthrough. Numbers marked `[UNVERIFIED]` were not checked against a source in this run; section 17 lists them, life-critical items first. Every table and worked example was recomputed on 2026-12-05 by re-running `review/calc/B09_weather_calc.py`; all values matched the draft. Safety class S1: lightning, wind and cold exposure can kill within minutes to hours.

## Purpose and when to use this chapter

Weather in the mountains changes faster and is more dangerous than weather on the plain. A ridge turns a wind into a gale, a slope turns a shower into a flood, and an afternoon cloud becomes a thunderstorm in an hour. Use this chapter before any climb or crossing, when you site a camp or building, and every day at a settlement that keeps a weather post. With paper, a thermometer and your eyes you can:

1. estimate how high cloud will form, and whether air crossing a ridge will warm a lee valley (a foehn, called a chinook on the Alberta side);
2. judge the wind force on a shelter and on a person;
3. judge how cold the wind makes exposed skin;
4. judge how far away a thunderstorm is, when it will reach you, and when to be under cover;
5. work out the time you must turn round to be down before a storm;
6. keep a weather log that turns one season of observation into a local forecast rule.

Chapter 3 gave you pressure, altitude and the cold of height. Chapter 5 takes up what the weather does to snow and slopes. This chapter is a planning aid for a community, not a forecast service.

## 1. Safety warnings (read first)

1. **Lightning is the largest, fastest weather killer in the mountains, and the only protection is distance and cover.** Nothing outdoors is safe. Highest risk: ridge, summit, isolated tree, open water, metal fences and cables, the open top of a slope. A fully enclosed building or a hard-topped vehicle is the sheltered place the authorities name; no posture, boulder field or crouch is safe (section 14). The statement about shelter is recalled, not checked in this run (`[UNVERIFIED]`).
2. **Go to cover when thunder is first heard. Do not wait for a count, and do not wait for rain.** Thunder is heard only about 10 miles (16 km) away; if you hear it you are within striking distance (NWS "Understanding Lightning: Thunder", read by the draft's author, not re-opened).
3. **Stay in cover for at least 30 minutes after the last thunder.** The 30-minute figure comes from outdoor bodies' policy documents seen in a search; it is not on the NWS page the draft read (`[UNVERIFIED]` against NWS).
4. **Early signs of a storm are the rule to act on:** tall puffy cloud building before noon, wind dropping then turning, a sudden cold gust, a smell of rain. Start down or move to cover within the hour.
5. **Turn round at the time, not at the summit.** Compute the turnaround time before you set out (section 7.6). Late is late.
6. **Wind chill is a rate of heat loss, not a temperature.** Bare skin can freeze in about half an hour at a wind chill of about -28 C (NWS example, per the draft). Cover all skin when the chill is below about -20 C. Wet clothing makes it much worse (no figure).
7. **A warm, dry, gusty wind coming down a lee slope onto snow means rapid melt, avalanche and flood risk** (chapter 5) and very dry fuel (fire risk). Do not cross slopes that are loading or melting on the day.
8. **Do not camp in gullies, dry stream beds or on low gravel bars.** A shower upstream can send a flood to a dry gully with no rain at your camp. Ch 8 gives flood marks.
9. **Wind kills structures.** The numbers in section 7.5 are mean loads. Gusts, roof suction and funnelling between peaks can be several times larger; a shelter loaded to its calculated limit will fail. Over-build, guy low, and do not shelter in a structure you have not seen stand through a gale.
10. **If someone is struck by lightning, they carry no charge and are safe to touch; they may need immediate rescue breathing and chest compressions** (A01 ch 7). This statement is recalled from first-aid training, not checked in this run (`[UNVERIFIED]`); check it against a current first-aid source before print. If many are hit, treat those who appear dead first, since they are the ones who can be saved.
11. **Where local weather lore and this chapter differ, prefer local lore** (see the local knowledge note).

## 2. Prerequisites and cross-references

Ch 3 (altitude, lapse rate, boiling point as a pressure proxy). Arithmetic with squares and square roots, or a table. A thermometer read to 0.5 C and a notebook. A watch or a counted pulse: a counted second is accurate to roughly 10 to 20% (`[UNVERIFIED]` personal accuracy; calibrate against a clock or a pendulum of known length when one exists).

- This volume: ch 1 (altitude bands, the year), ch 2 (stop rules, storm shelter), ch 3 (pressure, lapse, cold), ch 5 (snow load and avalanche after wind and warm spells), ch 7 (wind load and roof snow), ch 8 (floods and meltwater), ch 9 (turning back on passes and pass calendar).
- A01 ch 1 (threat and the first 72 hours), ch 4 (shelter and clothing), ch 5 (fire), ch 7 (first aid I: CPR, drowning), ch 8 (cold, heat, illness); A03 ch 4 (rehydration; warming the cold patient); A07 ch 1 (fair tests, how far to trust a season of readings), ch 4 (units), ch 10 (earth, weather, sky and calendar).
- Other B volumes: B01 and B02 (winter-side companions); B04 ch 1 (humid air, the same dew-point method); B05 (terraces and runoff).

## 3. Materials and tools

| Item | Standard | Substitute | Make it |
|---|---|---|---|
| Thermometers (dry bulb and wet bulb) | Two thermometers; one bulb wrapped in a clean wet wick | One thermometer; dew point by section 5.2 | Section 5.1 |
| Wind vane and flag | Vane on a pole in the open, with a cup or flag | Smoke, a strip of cloth on a stick, a feather on a thread | Tie the cloth to a pole 3 m high; four stones for N, E, S, W |
| Wind scale | Section 5.3 table | Same | Printed card |
| Rain pot | Straight-sided open can with a ruler | Any straight-sided jar | Section 5.4 |
| Weather log | Bound notebook, pencil | Chalk board, a copied page, tally sticks | Section 11 |
| Clock or counted second | Watch or sand-glass | Counted pulse; sun and shadow (A07 ch 10) | |
| Pressure proxy | Boiling point of water at the post (ch 3) | A sealed diaphragm instrument if one can be made | Ch 3 section 5.1 |

Substitution rule: no step ends at "get a barometer or anemometer". Pressure comes from the boiling-point method of ch 3 (about 2.85 kPa per K of boiling point between 2,000 and 3,000 m, from Table 3.1: 79.5 to 70.1 kPa is 9.4 kPa for 3.3 K; the draft's rounded "about 3 kPa per K" is `[UNVERIFIED]`; equivalently about 0.35 K per kPa). Wind comes from the observation table; dew point from section 5.2; lightning distance from counting seconds (section 7.4).

Conditions and tiers.

- **Standard:** two thermometers, wind vane, rain pot, notebook, tables, clock.
- **Resource-constrained:** one thermometer, eye estimates of wind and sky, a rain can and a stick.
- **Emergency:** no instruments. Observation rules of section 12 only: cloud building tall before noon, wind change, thunder, a drop in temperature, people shivering. Take cover early.
- **Last resort (pinned on an exposed ridge with lightning near):** leave the ridge and summit by the fastest safe route down; get away from isolated tall objects, open water and wet gullies; there is no truly safe place outdoors (section 14). Do not present any posture as safe.

## 4. Local and long-practised knowledge

Valley and range people read their weather by the cap of cloud on a particular peak, by the sound of a river, by which side of a ridge the snow lies, by the arch of cloud over the plain that announces a chinook, by animals and by the feel of the air. These signs were tested for generations at each place. Record them in your log beside your own readings and give them the weight the numbers have not yet earned. The numbers of this chapter come from general physics and a few agency pages; the local rule is the better forecast where one exists.

## 5. Tools and how to make them

**5.1 Thermometer pair and the wet-bulb method.** A wet-bulb thermometer has its bulb kept wet with clean water and ventilated; it reads lower than the dry bulb, and the greater the gap, the drier the air. Make the wick of clean cotton cloth; fan or swing the thermometer for about a minute (a whirling sling is traditional, `[UNVERIFIED]` in detail). Converting dry and wet readings to a dew point needs a psychrometric table this chapter does not supply. B06's wet-bulb table is not valid at altitude. If the community has no table, use section 5.2.

**5.2 Dew point without tables.** At dawn, on a still clear night, the lowest temperature reached is roughly the dew point of the air before the night (a field idea, `[UNVERIFIED]` for your range): if dew or frost forms on a cold metal or glass object, its temperature at that moment is a measure of the dew point. A cold-water test: add a little ice or snow to a polished metal cup of water; the temperature at which the outside just clouds with condensation is the dew point (reading accuracy about 1 to 2 K, `[UNVERIFIED]`).

**5.3 Wind observation scale (no anemometer).** A field estimate. The speeds are plausible planning values, `[UNVERIFIED]` against the Beaufort standard, which was not read. Treat as plus or minus one class. The draft left a gap between "calm below 1 m/s" and "light 2 to 5 m/s"; read 1 to 2 m/s as calm to light.

| Class | Effect you see | Approx. speed (`[UNVERIFIED]`) |
|---|---|---|
| Calm | Smoke rises straight | below 1 m/s |
| Light | Smoke leans, leaves rustle | 2 to 5 m/s |
| Moderate | Dust and small branches move | 5 to 8 m/s |
| Fresh | Small trees sway; walking into it is a task | 8 to 11 m/s |
| Strong | Large branches move, tent poles hum, loose cloth tears | 11 to 17 m/s |
| Gale | Walking is difficult, twigs break | 17 to 24 m/s |
| Storm | Not possible to stand upright in gusts | above 24 m/s |

**5.4 Rain pot.** A straight-sided open can with a ruler: depth in mm is rainfall in mm (1 mm is 1 litre per square metre). Keep it in the open, clear of shelter and trees; a wire cross keeps birds off.

**5.5 Weather log.** Section 11.

## 6. Formulas and principles

1. **Rising air cools, sinking air warms, by about 9.8 C per 1,000 m when no cloud is forming** (the dry adiabatic lapse rate, g/cp). Script: 9.80665/1004 = 9.77 K per km; published 9.8 K per km (Wikipedia "Lapse rate" and a PolyU lab page, read by the draft's author, not re-opened). This is not the 6.5 C per km of ch 3, which is the average temperature of still air at different heights. The 9.8 applies to a parcel of air pushed up or down a slope.
2. **Once the air is cool enough to form cloud, it cools more slowly when lifted**, because condensing water releases heat. This moist rate is not constant; it is roughly 4 to 9 K per km in mountain air (the 5 K per km used in the examples is an assumption, its effect shown by sensitivity in section 7.2).
3. **The dew point falls slowly in rising air, about 2 K per km** (Wikipedia, per the draft). Air at temperature T and dew point Td reaches saturation, and cloud forms, when it has been lifted until T meets Td: the gap closes at about 8 K per km, or 125 m per K of gap. Script: 1000/(9.8 - 1.8) = 125.0 m per K; with 2.0 K per km, 128 m per K. The pilot's rule "cloud base is about 125 m times (T minus Td)" is confirmed by two calculator sites per the draft (secondary).
4. **Air forced over a ridge that loses water as rain or snow on the way up comes down warmer and drier than it went up** (foehn; chinook). One side of a range is wet and cold, the other dry and sometimes warm and windy.
5. **Wind pressure on a surface goes as the square of the speed: q = half rho times V squared.** Doubling the wind quadruples the load. Thin air carries less force at the same speed (density at 3,000 m is 74% of sea level), but wind speed usually increases with height and across ridges and is accelerated through gaps.
6. **Wind chill is how fast bare skin loses heat, not a temperature.** An object cools only to the air temperature, never below it; frostbite needs the actual air temperature at or below freezing (NWS "Understanding Wind Chill", per the draft). The NWS index assumes no sun; bright sunshine may raise the effective value by about 10 to 18 F, roughly 6 to 10 K (NWS per the draft; the K conversion is arithmetic).
7. **A local log beats a borrowed rule** (section 11).

## 7. Calculations with worked examples

Units: temperature C (K for differences), height m, speed m/s unless stated.

### 7.1 Cloud base (lifting condensation level)

h_cloud = 125 x (T - Td), in metres above the place where T and Td are measured.

**Worked example 1.** A valley floor at 14 C with dew point 6 C. Gap = 8 K, so cloud forms about 125 x 8 = 1,000 m above the valley floor. If the valley is at 1,400 m the cloud base is near 2,400 m. A mountain whose crest is below 2,400 m will be clear; one above it will be capped (script EX1).

**Limits.** The rule works for air lifted by wind or by sun-heated slopes. It is an estimate, plus or minus about 100 m on a good day (`[UNVERIFIED]` for mountain air), and overestimates when the surface air is much drier than the air above. For a day when the gap is 15 K the cloud base is 125 x 15 = 1,875 m above you, nearly 1,900 m: tall late storms need that much heat. Early tall clouds mean a small gap, moist air and a short fuse.

### 7.2 Foehn (chinook) warming

Air at 1,000 m on the windward side: T = 20 C, Td = 10 C. Crest at 3,000 m. Assumed moist lapse 5 K per km.

1. Cloud base = 125 x 10 = 1,250 m above start, so at 2,250 m. Temperature there: 20 - 9.8 x 1.25 = 7.75 C.
2. Above cloud base, cool at 5 K per km for the remaining 3,000 - 2,250 = 750 m: 7.75 - 5 x 0.75 = 4.0 C at the crest.
3. Sink on the lee side as dry air (water left behind as precipitation): warm at 9.8 K per km over 3,000 - 1,000 = 2,000 m: 4.0 + 9.8 x 2 = 23.6 C at 1,000 m on the lee side.

Result: 23.6 C against the 20.0 C the air started with, a warming of 3.6 K. Sensitivity (script): with moist lapse 4, 6 and 9 K per km the lee temperature is 24.4, 22.9 and 20.6 C. In practice: a warm, dry, gusty wind coming down a lee slope after cloud and rain on the other side. It melts snow fast (avalanche and flood risk, ch 5 and ch 8) and dries fuel, raising fire risk (not verified here). Limits: the result assumes all condensed water falls out on the windward side. If it does not, the lee gain is smaller. In central Alberta the chinook is known to melt deep snow in hours; the worked figure is an illustration, not a forecast, `[UNVERIFIED]` against a real chinook day.

### 7.3 Wind chill

NWS formula (read by the draft's author): WC (F) = 35.74 + 0.6215 T - 35.75 V^0.16 + 0.4275 T V^0.16, with T in F, V in mph, defined only for T at or below 50 F and V above 3 mph. Check: T = 0 F, V = 15 mph gives -19.4 F by script; NWS states -19 F, and says exposed skin can freeze in 30 minutes at that wind chill. A metric form from memory, WC = 13.12 + 0.6215 T - 11.37 V^0.16 + 0.3965 T V^0.16 (T in C, V in km/h), agrees: at -10 C and 30 km/h both routes give -19.5 C (script). The metric form is recalled, `[UNVERIFIED]` against a standard text.

**Table 4.1: Wind chill (C), the NWS formula converted (script)**

| Air C \ wind km/h | 10 | 20 | 30 | 40 | 60 |
|---|---|---|---|---|---|
| 5 | 3 | 1 | 0 | -1 | -2 |
| 0 | -3 | -5 | -6 | -7 | -9 |
| -5 | -9 | -12 | -13 | -14 | -16 |
| -10 | -15 | -18 | -19 | -21 | -23 |
| -15 | -21 | -24 | -26 | -27 | -30 |
| -20 | -27 | -30 | -33 | -34 | -36 |
| -30 | -39 | -43 | -46 | -47 | -50 |

**Worked example.** Air -10 C, wind 30 km/h: Table 4.1 gives -19 C. A bare face loses heat as if it were -19 C in still air. A cloth over the face and no bare skin removes most of the exposure. Air at 10 C below freezing means frostbite is possible; with air at +2 C and a wind chill of -5 C frostbite is not possible, but hypothermia is (NWS per the draft). Hypothermia and frostbite response: A01 ch 8.

**Limits.** Adults only (the NWS tested adults; be more cautious with children and the elderly). The formula converts the standard wind height to face height; it assumes no sun; wet clothing is not covered and makes things far worse (no number, `[UNVERIFIED]`).

### 7.4 Thunder distance (flash to bang) and arrival time

Distance (km) = seconds x c / 1000, with c = 331.3 x sqrt(1 + T/273.15) m/s (T in C; ideal-gas form from recall, `[UNVERIFIED]` against a standard text; it agrees with the linear form 331.3 + 0.606 T: 343.2 against 343.4 m/s at 20 C). Script: c = 325.2, 331.3, 337.3, 343.2 m/s at -10, 0, 10, 20 C, which is 3.08, 3.02, 2.96, 2.91 seconds per km. The NWS rule (read): count seconds from flash to thunder and divide by 5 to get miles. Five seconds per mile equals 3.11 seconds per km, so "divide by 3" for kilometres is accurate to about 5% (script).

**Worked example.** A flash, then thunder 12 s later, air at 0 C: 12 x 331.3 / 1000 = 3.98 km. At 20 C: 4.12 km. Either way write down "about 4 km". NWS says thunder is heard only up to about 10 miles; a gap of 50 s or more, about 16 km, hears nothing at all.

**Time to arrival.** t (min) = distance / speed x 60. A storm 5 km off moving at 30 km/h reaches you in 5/30 x 60 = 10 min; at 10 km, 20 min; at 2 km, 4 min (script). Storm speeds are not known without a log (section 11); 30 km/h is an example only.

**Rule.** Go to cover when thunder is first heard. Stay in cover until at least 30 minutes after the last thunder (secondary source, `[UNVERIFIED]` against NWS). Counted seconds are good to 10 to 20% (`[UNVERIFIED]`), which does not change safe decisions at 4 km but does at 400 m: at under 3 s, treat the strike as overhead and the danger as now.

### 7.5 Wind load

q = half rho V squared (Pa); rho = P / (R T) with R = 287.053 J/(kg K) and the ISA of ch 3. Script densities: 1.225, 1.058, 0.909 and 0.777 kg per cubic metre at 0, 1,500, 3,000 and 4,500 m.

**Table 4.2: Wind pressure q (Pa) (script)**

| Altitude \ wind (m/s) | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|
| 0 m | 61 | 138 | 245 | 383 | 551 |
| 3,000 m | 45 | 102 | 182 | 284 | 409 |
| 4,500 m | 39 | 87 | 155 | 243 | 350 |

**Worked example.** A flat wall of a shelter, 2 m squared, faces a 25 m/s wind at 3,000 m. Force F = q Cd A = 284 x 1.2 x 2 = 682 N, about 70 kgf spread over the wall. Cd = 1.2 is an assumed shape factor for a flat plate (`[UNVERIFIED]`); real structures, roofs and corners see local suctions several times larger. The same wind speed pulls 26% less at 3,000 m than at sea level (density ratio 0.742); a 20 m/s wind at sea level has the same push as 23.2 m/s at 3,000 m.

**What the arithmetic cannot tell you.** It gives a mean load on a flat plate. Gusts are larger, a roof can lift as a wing does, funnelling between peaks can double local speed (`[UNVERIFIED]`), and a guy line or peg that holds in dry soil can pull out of wet or frozen ground. A guy must hold more than the calculated load by a margin the community decides after test loads; none is specified here, because there was no field test. If the margin is in doubt, camp lower and in the lee.

### 7.6 Turnaround time

t_leave = t_storm - t_descent - t_margin, where t_descent = vertical height to a safe low point divided by your measured descent rate. Measure your own rate with the log. The number below is an example only: 300 m per hour. Descent rates vary widely with load, slope, track and fitness.

**Worked example.** The summit is 800 m above the safe place. A storm is expected at 14:00. Margin 30 min. t_descent = 800/300 = 2.67 h = 160 min. Leave the summit by 14:00 - 160 min - 30 min = 10:50. Turn round at that time, not at the summit.

A companion check for travel on the level: 6 km of trail at 3 km/h takes 2.0 h (script); add the time for slope, load and snow depth, which this chapter cannot supply.

## 8. Steps

### 8.1 Standard (a weather post at the settlement)

1. Pick an open, level place away from walls and trees. Mount the dry thermometer in shade 1.2 to 1.5 m above ground, ventilated, shielded from sun and ground radiation (standard practice, not tested here).
2. Read at dawn, noon and dusk (and midnight if you can). Record to 0.5 C.
3. Estimate wind class (5.3) and direction; sky cover in eighths; cloud type and base; rain depth.
4. At noon compute cloud base (7.1) when you can estimate a dew point.
5. After each thunderstorm write the flash-to-bang counts and the time between first thunder and the storm reaching you.
6. After the season, tabulate patterns (section 11).

### 8.2 Resource-constrained

As steps 1 to 3 with one thermometer; skip the numbers of steps 4 and 5, keep sky and wind notes; use a stick and the sun for direction.

### 8.3 Emergency

Apply section 12. Decide early, shelter early. No instruments.

### 8.4 Last resort

While pinned: insulate from the ground (pack, rope, dry vegetation), keep feet and hands dry, keep the head and neck covered. Do not run uphill. Start down at the first sign of improvement and only on a route already known.

## 9. Sources of error

A thermometer in the sun reads high: always shade and ventilate. Wind by eye is plus or minus one class. The 125 m per K cloud base rule overestimates when surface air is much drier than the air above. Pressure from the boiling point: 1 kPa is about 100 m (ch 3). Wind chill: adult face only. Counted seconds: plus or minus 10 to 20% (`[UNVERIFIED]`).

## 10. Resource use

Paper, a notebook, a pencil, a thermometer and a clean wick. A weather post needs about 10 minutes three times a day and one person; a community of 200 can make a watch rota in a month at negligible cost. The expensive resource is trained attention, not material.

## 11. Inspection and tests: the weather log

One row per observation.

| Date and time | Dry C | Wet or dew-point C | Cloud base (m, from 7.1) | Sky (eighths) | Wind class and direction | Rain mm since last | Pressure proxy: boiling point at the post (C) | Remarks (thunder, first lightning time, shower start and finish) |
|---|---|---|---|---|---|---|---|---|

**Testing a local rule.** After 30 or more observations write down each rain event and the readings 6, 12 and 24 hours before it. Where three or more of the same changes (wind swing, rising cloud base, a fall in boiling-point temperature of 0.3 K or more, rise of humidity) preceded rain on more than three-quarters of events, you may adopt it as a local rule. The 0.3 K and the three-quarters standard are planning values, not verified (`[UNVERIFIED]`). A local rule carries the date written and the number of events behind it. Thirty events is a small sample (A07 ch 1: how far to trust a count); keep checking.

**Inspect the post monthly.** Both thermometers placed in melting snow or ice-water should read 0 C within 0.5 K (A04 method), and in boiling water at a known altitude they should read as in ch 3 Table 3.1.

## 12. Failure modes and troubleshooting: observations that mean shelter early

| Observation | Meaning | Action |
|---|---|---|
| Tall puffy cloud building before noon, wind dropping then reversing, smell of rain, sudden cold gust | Storm within an hour or two | Start descent or move to cover |
| Thunder heard at all | Within striking distance | Cover now (7.4) |
| Hair standing up, buzzing or crackling from metal, a blue glow | Lightning imminent (anecdote, `[UNVERIFIED]`) | Leave the exposed place at once; do not hold metal |
| Warm gusty lee-slope wind with snow on the ground | Melt, avalanche, flood risk | Ch 5; stay off slopes |
| Cloud on the crest forming and clearing alternately (a cap) | Wind increasing at height | Prepare to lower or lighten shelters |
| Boiling point at the post falls 0.3 K or more over a few hours | Falling pressure, often a storm | Log it, check sky; compare with your rule |
| Instruments disagree | Dry or dirty wick reads high; sun on a bulb | Check wick, shade, and both thermometers in melting ice |
| Log shows too few events | No rule yet | Keep logging; do not use the rule |
| A river that was clear turns brown and rises | Rain or melt upstream | Leave the bank, ch 8 |

## 13. Maintenance

Wicks washed or replaced monthly; thermometers checked in ice-water monthly; notebooks kept dry and copied to a second book each year, kept in a second building; the weather post fenced from livestock; the rain pot cleared of leaves and insects.

## 14. Environmental limits and risks

**Lightning.** Not survivable by technique; the protection is cover and distance. Highest risk is the ridge, the summit, the isolated tree, open water and metal fences and cables. Persons struck do not carry a charge and may need immediate resuscitation (A01 ch 7); the statement is recalled and `[UNVERIFIED]` and must be checked against a current first-aid source before print; CPR training is outside this chapter. The earlier draft's remark that a boulder field below a crest is safer than the crest is dropped as unsupported; do not use it as a plan.

**Cold and wind.** Section 7.3 and A01 ch 8. **Flood.** A shower upstream can bring a flood to a dry gully: do not camp in gullies and dry stream beds (ch 8). **Snow loading and avalanche.** Ch 5. **Wind on structures.** Ch 7.

**Specialist review needed.** Lightning protection of buildings (earthing and conductors), shelter design for wind, and any forecast service claims. None is specified here.

## 15. Seasonal calendar for the Rocky Mountain front and foothills

Written for this chapter as planning guidance, not measured; every row is `[UNVERIFIED]` and should be replaced by your own log after one year.

| Months | Typical weather for this region | What to watch |
|---|---|---|
| December to February | Cold, short days; arctic outbreaks with long cold spells; chinook winds can raise temperatures by tens of degrees in hours on the eastern slopes and strip snow | Wind chill (Table 4.1), chinook cap cloud and pressure fall, avalanche and ice after thaw, CO in sealed rooms |
| March to April | Swings between warm and hard frost; wet heavy snow; first melt | Foehn melt, wet snow slides (ch 5), ice weakening on rivers |
| May to June | Cool, wet; rain-on-snow; high water | Floods, ford crossing, sudden cold fronts at height |
| July to August | Warm days; afternoon heating, towering cloud and thunder on most afternoons | Lightning and the turnaround rule: start early, be down before the afternoon; 7.1 cloud base each noon |
| September | Cool, drier, first snow on the heights | Early snow squalls; clothing; short days |
| October to November | Falling temperature, wind, first deep snow | Wind chill and storm; return from high ground |

## 16. Resource use summary

Standard: a weather post, two thermometers, a log, three reads a day. Resource-constrained: one thermometer, eye observations, a log. Emergency: eye observations only, decide early. Last resort: protect, wait, descend when safe. In all four tiers the main resource is people's time, not equipment.

## 17. Verification notes

Life-critical items first.

**Safety-critical `[UNVERIFIED]` items.**

1. Lightning shelter advice (fully enclosed building or hard-topped vehicle; nothing outdoors is safe): recalled, not checked in this run.
2. Lightning first aid (struck persons carry no charge; need immediate resuscitation; treat the apparently dead first): recalled from first-aid training, not checked.
3. The 30-minute wait after the last thunder: secondary source (a sports body's policy), not on the NWS page the draft read.
4. Warning signs of imminent lightning (hair standing, buzzing, blue glow): anecdote.
5. Wind-chill values and frostbite statements: per NWS pages read by the draft, not re-opened in this run; the metric formula is from memory, cross-checked only against the NWS form.
6. Wind loads: Cd = 1.2 assumed; no allowance for gusts, suction or soil; no guy-line margin specified.
7. Turnaround rate of 300 m per hour: example only.
8. Cold-injury thresholds are as in the NWS source; A01 ch 8 governs treatment.

**Other `[UNVERIFIED]` items.**

9. The moist adiabatic lapse rate used (5 K per km) and the foehn result; the chinook illustration against a real chinook day.
10. The 125 m per K cloud base rule is from secondary calculator sites plus a derivation; its accuracy in mountain air.
11. Sound speed formula (recalled; agrees with a second formula to 0.2 m/s); counted-second accuracy.
12. The wind-observation speeds in the table (not checked against Beaufort).
13. The boiling-point-per-pressure use as a barometer (2.85 kPa per K from Table 3.1 versus the draft's rounded "about 3").
14. The log-rule test values (0.3 K, three-quarters of events, 30 events).
15. The seasonal calendar in section 15.
16. Dew-point field tests and wet-bulb practice.
17. No field test, no specialist review, no paper-only walkthrough (the draft's section 20 is not done: a reader should compute sections 7.1 to 7.6 from the printed tables).

**Inconsistencies found in the draft.** (a) Wind scale: the draft's classes leave 1 to 2 m/s unassigned; noted in 5.3. (b) The draft's boiling-point-per-kPa figure is "about 3 kPa per K" in one place and 2.85 in another; this chapter uses 2.85. (c) The draft suggests a boulder field below a crest as safer than the crest, while also saying no outdoor place is safe; this chapter drops the boulder-field remark. (d) The draft's section 17 list of proposed chapters (snow, glaciers, shelter, first aid) is replaced by the volume plan.

## Quick-reference card (print one page)

| Question | Answer |
|---|---|
| Lightning | Thunder heard: go to enclosed building or hard-topped vehicle now; wait 30 min after the last thunder (`[UNVERIFIED]`) |
| Distance of a storm | Seconds from flash to bang divided by 3 = km (divide by 5 for miles) |
| Time to arrival | km / speed (km/h) x 60 = minutes |
| Cloud base | 125 m x (air temperature - dew point), above the observer |
| Dry air lifted | cools 9.8 C per 1,000 m |
| Still air by height | cools 6.5 C per 1,000 m |
| Chinook | warm dry gusty wind down a lee slope: melt, slide, flood, dry fuel |
| Wind chill | Table 4.1; cover all skin below about -20 C |
| Wind load | q = 0.5 rho V squared; 25 m/s at 3,000 m is 284 Pa; mean load only |
| Turnaround | t_leave = t_storm - descent time - 30 min margin |
| Camp site | not in gullies, dry beds or on gravel bars |
| Storm signs | tall cloud before noon, wind reversal, cold gust, pressure proxy falling |

## Cross-references by volume and chapter

B09 ch 1, 2, 3, 5, 7, 8, 9; A01 ch 1, 4, 5, 7, 8; A03 ch 4; A07 ch 1, 4, 10; B01, B02, B04 ch 1, B05, B06.

## Figure list

- **Figure 4.1.** Foehn cross-section (the draft's B09-F02): a mountain with a windward side at 1,000 m and a lee side, the cloud base at 2,250 m, the crest at 3,000 m, with the temperatures 20.0, 7.75, 4.0 and 23.6 C marked at the four points and arrows showing rising moist air and sinking dry air.
- **Figure 4.2.** Cloud and wind signs: six small panels (tall cumulus before noon, wind-swept cap cloud, an arch of chinook cloud over the plain, smoke leaning, a leaning flag, a gust line on a lake), each labelled with its meaning.
- **Figure 4.3.** Weather log sheet, full-page ruled form with the columns of section 11.
- **Figure 4.4.** Lightning rules card: a half-page card in a red border with the three rules (thunder heard, go now; 30 minutes after; where not to be), a flash-to-bang table, and the line "no posture is safe".
- **Figure 4.5.** Turnaround time diagram: a mountain with the summit, the safe low point, the descent time, the margin and the leave time laid out on a clock face for the worked example.

## Sources

- National Weather Service, "Understanding Wind Chill" (weather.gov/safety/cold-wind-chill-chart): formula, test case, limits, adult testing, frostbite versus air temperature, sunshine effect. Per the draft, read 2026-12-03, not re-opened.
- National Weather Service, "Understanding Lightning: Thunder" (weather.gov/safety/lightning-science-thunder): 5 s per mile, audible to about 10 miles. Per the draft.
- Wikipedia "Lapse rate" and a PolyU AAE Virtual Lab page (dry 9.8 K per km; 125 m per K), search-result text only, per the draft.
- Wingman and Firgelli cloud-base calculators (125 m per K), secondary, per the draft.
- A sports body's lightning policy (30 minutes after last thunder), search-result text only, secondary.
- `review/calc/B09_weather_calc.py`, re-run 2026-12-05 by this task; every table and example matched the draft.
- No web lookups were made in this run.

Third-party pages are used only for the fact stated; none is reproduced.
