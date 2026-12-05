# B06 Chapter 3: Hot saturated air: wet-bulb, heat-stress limits and work planning

Volume B06 Rainforest. Chapter status: complete draft, written 2026-12-05 by task T2. Not specialist-reviewed, not field-tested, not checked by anyone who has worked a rainforest year. Folded from the dated draft `development/B06/B06-ch1-20261203T240000Z-heat-humidity-wetbulb-work-limits.md` (D1). The wet-bulb tables and the sweat arithmetic were re-run on 2026-12-05 with `review/calc/B06_wetbulb_calc.py`; a few added figures (the class-boundary table in section 7.4, the sweat-efficiency example) were computed with the same formula in a scratch script. Anything marked `[UNVERIFIED]` was not checked against a source in this run or was marked unverified in the draft; section 17 lists every such item, safety-critical first. Heat illness can kill. This chapter is a planning aid and a first-response guide, not medical advice.

## Purpose and when to use this chapter

In lowland rainforest the air is seldom extremely hot but is almost always close to saturated. Sweat then cannot evaporate well, and evaporation is the only way the body can shed heat once the air is as warm as the skin. Heat illness here comes on slowly, on days that "do not feel that hot", and it comes to the hardest workers first.

Use this chapter:

1. before you plan any working day, clearing, carrying, building or journey in hot wet forest;
2. to measure, or to estimate without instruments, whether the air allows sustained work;
3. to recognise heat illness in yourself and others and to act on it at once;
4. to plan the water and salt a working party needs, and to lay out a camp and a night so that people recover;
5. to bring in new arrivals, children, older people and the sick without hurting them.

The one idea of the chapter: **in saturated air the thermometer is not the measure; the wet-bulb temperature is.** Hot-dry air at 38 degrees C can be easier to work in than still, saturated air at 31.

## 1. Safety warnings (read first)

1. **Heat stroke kills within hours.** Confusion, slurred speech, odd behaviour, fainting, a seizure, or hot flushed skin that has stopped sweating means heat stroke. Cool the whole body at once (section 11). Do not wait to see whether it passes. Do not send the person to walk to help in the heat. Cool first, then move.
2. **Do not judge the heat by how it feels.** In saturated air a 31 degree C day can be more dangerous than a dry 38 degree day. Measure (section 6) or use the body rules (section 9). If you have no way to measure, assume the worst between mid-morning and mid-afternoon.
3. **New arrivals, children, older people, pregnant women, people who are ill, thin, feverish or have had diarrhoea are at higher risk and cannot be assumed to share the limits in this chapter.** The study behind the planning limits used young healthy adults at modest effort `[UNVERIFIED for anyone else]`. Give such people lighter work, more shade and more rest, and watch them.
4. **Never work alone in the heat.** Work in pairs. Each watches the other for the signs in section 9. A confused person cannot tell you he is confused.
5. **Do not ration drinking water to make a supply last.** Cutting drink in the heat adds dehydration to heat load. Reduce the work and move to water instead. Drink small amounts often, not one large draught.
6. **Do not drink only plain water for days while sweating heavily.** Sweat carries salt. Eat salted food or use the sickness mixes in A03 ch 4 (this chapter does not repeat their amounts). Very large volumes of plain water with no salt can make the blood salt too low, which causes headache, nausea, confusion and fits, the same signs as heat stroke `[UNVERIFIED limits, specialist review needed]`.
7. **Do not sleep or rest in a closed hut or under a tarpaulin in the day's heat.** Nor leave a child or sick person there. Closed shelters in warm wet air can cook a person who cannot move.
8. **Do not wear waterproof or plastic clothing to work in the heat.** It traps sweat. Use it only in rain and take it off when the rain stops.
9. **Do not use up the drinking water to cool a person.** Use river or rain water for cooling. Cooling a stroke victim comes before purity of the cooling water, but keep fouled water (below latrines, carcasses) off open wounds and out of the mouth.
10. **Do not cool a person by sitting them in a river unwatched.** A weak or confused person can drown in shallow water. Hold them upright, never leave them, and keep their head clear of the water.
11. **Direct sun adds to every limit in this chapter.** The tables assume shade. A person working in a clearing in full sun feels a heavier load than the wet-bulb figure shows.
12. **Where local practice differs, prefer people who live here.** People who have worked this forest for generations know when to start, when to stop, what to drink and where the cool places are. Their timing beats this book. Note any difference in your log.

## 2. Prerequisites and cross-references

- This volume: ch 1 (reading the rainforest and its year), ch 2 (immediate response; this chapter extends its heat and water decision card), ch 4 (rain catchment and safe water; drinking water for the volumes below), ch 5 (disease; fever and heat illness can look alike), ch 6 (raised shelter and ventilation), ch 12 (printable cards).
- A volumes: A01 ch 8 (first aid II: cold, heat, illness), A01 ch 2 and ch 3 (water; safe water), A01 ch 4 (shelter and clothing), A03 ch 4 (sick-room and rehydration, the oral rehydration mixes; this chapter does not repeat them), A07 ch 1 (fair tests and error), A07 ch 4 (units; 1 kg of fresh water is about 1 L), A07 ch 10 (weather, sky and calendar).
- Other B volumes: B04 ch 4 (dew point and the humidity formula for the cool wet case; the same physics, per PLAN, chapter number `[UNVERIFIED]`), B09 ch 1 (cloud forest and altitude, where this chapter's tables do not apply), B07 (savanna: hot dry-season heat is a different problem).
- Skills: reading a thermometer, using a table, keeping a log on paper.

## 3. Principles, the physics in words

1. **Wet-bulb temperature (Tw)** is the temperature a wetted surface settles to in moving air. It is always at or below the air temperature (T), and equals T only when the air is fully saturated (100 percent relative humidity, RH). Sweat on skin cannot, by evaporation alone, cool the skin below Tw. The smaller the gap between T and Tw, the less the body can cool.
2. **Heat leaves the body three ways:** radiation, convection (moving air) and evaporation. A resting adult makes about 100 W of heat; hard work makes several hundred watts (planning range; `[UNVERIFIED]` for any individual). When air is near skin temperature, about 35 degrees C, the first two stop working and evaporation must do everything.
3. **Only evaporated sweat cools.** Sweat that drips or soaks cloth is lost water with no cooling. Loose, thin clothing, moving air and shade matter more than how much you sweat.
4. **Limits are set by Tw, not by T alone.** A theoretical human limit of Tw 35 degrees C has been used for decades. A controlled study of young healthy adults at modest activity found heat stress became uncompensable (body temperature began to rise without levelling off) at a mean Tw of 30.55 plus or minus 0.98 degrees C in humid conditions (36 to 40 degrees C air), and at 30 to 31 degrees C in warm humid conditions, well below 35 (Vecellio and others 2022, per the draft's source list; the abstract only was read in the draft, not re-opened here). The first cases of trouble are therefore in the 28 to 31 degree Tw band, the band a rainforest day often enters.
5. **Acclimatisation** is the body's gradual adjustment over days to a few weeks: it sweats earlier, more evenly and loses less salt (per the draft's NIOSH excerpt, `[UNVERIFIED]` details). A newcomer must not work at full pace on day one.
6. **Nights are warm and near saturation.** At 23 degrees C and 97 percent RH, Tw is 22.6. Clothes never dry and a sleeper cools only by moving air. Sleep is part of heat management; poor sleep adds to day risk.

## 4. Materials and tools, with local substitutes and how to make them

| Item | Standard | Local substitute | How to make or use it |
|---|---|---|---|
| Thermometer pair | Two matched thermometers, one with wet cotton wick | One thermometer only; or none | Section 6; with none use sections 7.5 and 9 |
| Wick | Clean cotton lamp-wick or cotton strip | Strip of clean, boiled, plain cotton cloth | Wrap round the bulb 1.5 turns; tail dips in a small water jar of ambient-temperature water |
| Sling or fan | Pivoted sling thermometer | A palm fan; a person waving a board | Aim for air moving past the wick at 2 to 3 m per second (a brisk walking arm swing); a still wick reads too high |
| Water measures | Marked jug or cup of known size | Gourd, bamboo section or bottle | 1 kg of water is about 1 L; weigh against a known mass, or fill from a measured cup and mark the level with a notch (A07 ch 4) |
| Shade shelter | Open raised platform, roof of palm or large-leaf thatch | Any tree-shade; tarpaulin held off the ground, with air passing underneath and out of the top | Floor 0.5 m or more above ground, open sides, steep roof, ridge vent open, long axis across the commonest breeze (see ch 6) |
| Cooling cloths | Cotton, wetted | Any porous cloth | Wet in non-drinking water, hang in moving air; benefit is modest at saturation, a few degrees at most |
| Log sheet | Printed form (section 12) | Notes on bark or board with charcoal | One page a week |

Substitution rule: no step in this chapter ends at "get a thermometer". With no thermometer use time of day (section 8), the damp-cloth rule (section 7.5) and the body rules (section 9). No step needs manufactured tablets or powders.

## 5. Region data: what the rainforest day looks like

Typical lowland rainforest days in the draft's worked examples:

| Case | T (C) | RH (%) | Tw (C) | Dew point (C) | Reading |
|---|---|---|---|---|---|
| Midday clearing, example A | 31 | 80 | 28.1 | 27.1 | little evaporative margin; skin or cloth cooler than 27.1 collects dew |
| Hot, drier spell, example B | 33 | 70 | 28.4 | n/a | hotter air, same Tw as A: Tw matters, not T |
| Night, example C | 23 | 97 | 22.6 | n/a | near saturation; sleeping bodies cool only through air movement |

Normal pattern `[UNVERIFIED as regional norm; draft values, not a measured series]`: in the shade T of 24 to 26 degrees C at dawn (RH 90 to 98 percent), 30 to 33 by early afternoon (RH 70 to 85), and back to 24 to 26 by night. Rain cools the air 3 to 6 degrees within minutes and raises RH to near 100; steam rises after the rain stops and the next hour can be the most oppressive. Start your own log in the first week (section 12); your site's numbers replace these.

## 6. How to measure Tw (numbered steps)

**Standard (two thermometers).**

1. Check that the two thermometers read the same, dry and side by side in shade, within 0.5 degrees C. If not, write down the difference and correct every reading.
2. Wrap a clean cotton wick round the bulb of one thermometer; let the tail dip into a jar of water as cool as the air (not warm, not iced).
3. Take both into the open shade, out of direct sun and not touching your body.
4. Sling or fan so that air passes the wick at about 2 to 3 m per second for one minute.
5. Read the wet-bulb thermometer at its lowest steady value. That reading is Tw, to the accuracy of your thermometers `[UNTESTED here]`. Read the dry one at once for T.
6. In rainforest the difference (T minus Tw) is small, 2 to 5 degrees C. A difference of 0 means the air is saturated or the wick is dry or the air still; re-wet and sling again.
7. Write T, Tw and the time in the log (section 12).

**Resource-constrained (one thermometer).** Read T in shade. Estimate RH from a hair or cord hygrometer if you have one, then read Tw from Table 1. Otherwise use the damp-cloth rule (7.5) to classify "very humid or not", and take T from the thermometer.

**Emergency (no instruments).** Work only in the first two hours after dawn and the last two before dusk. Rest in shade or in water in the middle of the day. Use the body rules in section 9 as the measure.

**Last resort (stranded, water short).** Stop moving from mid-morning until mid-afternoon. Lie in the shadiest and airiest place, feet raised off the ground, clothes wetted with non-drinking water. Move only for water. Do not ration drinking water; dehydration plus heat is the cascade to avoid.

## 7. Formulas, tables and worked examples

Units: T and Tw in degrees C, RH in percent, sea-level pressure. At altitude (cloud forest, B09) the tables are not valid `[UNVERIFIED, not computed]`.

### 7.1 The wet-bulb formula (skip to Table 1 if you wish)

Stull (2011), valid for RH 5 to 99 percent and air temperature minus 20 to 50 degrees C at sea-level pressure (abstract only read in the draft; the abstract gives an error typically within about 1 degree C):

Tw = T x atan[0.151977 x (RH + 8.313659)^0.5] + atan(T + RH) - atan(RH - 1.676331) + 0.00391838 x RH^1.5 x atan(0.023101 x RH) - 4.686035, with atan in radians.

Check: the paper's own example, T = 20, RH = 50, gives 13.7 degrees C. The script returns 13.7 (re-run 2026-12-05).

### 7.2 Table 1: wet-bulb temperature Tw (degrees C)

| T (C) | RH 50% | 60% | 70% | 80% | 90% | 95% |
|---|---|---|---|---|---|---|
| 24 | 17.1 | 18.6 | 20.0 | 21.4 | 22.7 | 23.4 |
| 26 | 18.9 | 20.4 | 21.9 | 23.3 | 24.7 | 25.4 |
| 28 | 20.6 | 22.2 | 23.7 | 25.2 | 26.6 | 27.4 |
| 30 | 22.3 | 24.0 | 25.6 | 27.1 | 28.6 | 29.4 |
| 32 | 24.0 | 25.8 | 27.5 | 29.0 | 30.6 | 31.3 |
| 34 | 25.7 | 27.6 | 29.3 | 31.0 | 32.6 | 33.3 |
| 36 | 27.5 | 29.4 | 31.2 | 32.9 | 34.5 | 35.3 |
| 38 | 29.2 | 31.2 | 33.0 | 34.8 | 36.5 | 37.3 |
| 40 | 30.9 | 33.0 | 34.9 | 36.7 | 38.5 | 39.3 |

Between table values, interpolate in a straight line.

### 7.3 Worked examples

**A. Midday clearing.** T = 31, RH = 80. From Table 1 at 30 degrees C Tw is 27.1 and at 32 it is 29.0. Interpolating: 27.1 + (29.0 - 27.1) x (31 - 30)/(32 - 30) = 27.1 + 0.95 = 28.05, about 28.1 (the script gives exactly 28.1). The dew point is 27.1 degrees C, so there is little evaporative margin; skin or cloth cooler than 27.1 collects dew.

**B. A hotter, drier spell.** T = 33, RH = 70. Between 32 degrees (27.5) and 34 degrees (29.3): 27.5 + 0.5 x 1.8 = 28.4 (script 28.4). The air is two degrees hotter than in A and the Tw is about the same. Tw, not T, is what matters.

**C. Night.** T = 23, RH = 97. Tw = 22.6. Cloth never dries; a sleeper depends on moving air, so open the sleeping place to the breeze (ch 6).

### 7.4 Planning classes and the humidity at which each starts

The study mean critical Tw of 30.55 is a point at which young healthy adults at modest effort began to lose control of body temperature. It is not a safe limit. This book therefore plans well below it. **Planning classes (this book's own rule, ASSUMED, not from the sources, specialist review needed):**

| Class | Tw (C) | What to do |
|---|---|---|
| Work | 27 or less | Sustained work with drinking and pairs |
| Light work with rest | above 27 up to 29 | Light work only; shade rest at least 10 minutes each hour |
| Rest | above 29 | Rest in shade; no sustained work; only essential tasks, slowly |

Examples A (28.1) and B (28.4) are both "light work with rest". The table below gives the RH at which the class boundaries are reached at each air temperature (script formula, bisection; "not reached" means that even at 99 percent RH the Tw stays below the boundary).

| T (C) | RH where Tw reaches 27 | RH where Tw reaches 29 | RH where Tw reaches 30.55 (study mean) |
|---|---|---|---|
| 26 | not reached | not reached | not reached |
| 28 | 92 | not reached | not reached |
| 30 | 79 | 93 | not reached |
| 32 | 67 | 80 | 90 |
| 34 | 57 | 68 | 77 |
| 36 | 48 | 58 | 66 |
| 38 | 40 | 49 | 57 |
| 40 | 34 | 42 | 48 |

(The last column for 32 to 40 degrees C is from the draft's Table 2 and was re-run. The 27 and 29 columns are new this run: the script was not changed, and the same formula was run in a scratch script.)

Reading: at 32 degrees C, any humidity above 80 percent puts you in the "rest" class, and a rainforest afternoon is often at 85 percent. The common rainforest afternoon of 30 to 33 degrees C and 75 to 90 percent RH therefore falls between "work" and "rest", usually "light work with rest". The body rules in section 9 override the class when they disagree.

### 7.5 Damp-cloth rule (no thermometer, qualitative)

If a dry hand towel left in shade for an hour is limp and cool-damp to the touch, or freshly washed clothing is still wet after a full day in shade, take it that RH is above about 85 percent and Tw is within about 3 degrees C of T. This is a rule of thumb, `[UNTESTED]`, and only separates "very humid" from "less humid". When in doubt, use the "light work with rest" class.

### 7.6 Sweat and the water budget

Evaporating 1 g of water removes about 2.43 kJ near 30 degrees C (latent heat, planning figure `[UNVERIFIED here]`). To shed heat H (watts) by evaporation alone:

grams evaporated per hour = H x 3600 / 2430.

| Heat to shed (W) | Sweat that must evaporate (g per hour) |
|---|---|
| 100 | 148 |
| 200 | 296 |
| 300 | 444 |
| 400 | 593 |

*Worked example D: why wet clothes do not cool.* A man at hard work must shed 300 W and so needs 444 g of sweat evaporated per hour. If he sweats 800 g per hour, only 444 / 800 = 56 percent needs to evaporate to cool him. If saturated air and clinging wet cloth let only 300 g evaporate (300 / 800 = 38 percent), he sheds 300 x 2430 / 3600 = 203 W by evaporation and gains about 97 W more heat than he sheds, while still losing 800 g of water. The body temperature climbs, and 500 g per hour is lost for nothing. The remedy is not to sweat less but to let more of it evaporate: loose clothing, moving air, shade, lighter work.

*Worked example E: water in a working day.* A party sweating 0.8 L per hour over 8 hours loses 6.4 L; the day's drinking plan must exceed that, and thirst alone does not make the whole loss good `[UNVERIFIED individual variation]`. If sweat carries about 1 g of sodium per litre (planning figure `[UNVERIFIED, wide range]`), 6.4 L carries about 6.4 g of sodium, equal to about 16 g of table salt. That is the salt a heavy worker may need to replace across the day from food or the mixes in A03 ch 4.

## 8. Water and salts: what to plan

- **Working hard in the hot part of the day:** plan up to 1 L of drinking water per person per hour as a conservative upper bound. **Light activity or rest:** 0.25 to 0.5 L per hour. These are this book's planning values (ASSUMED; individual need varies widely and no source was read for them).
- Plan **4 to 8 L of drinking water per person per hot working day** (a day of 8 hours of mixed work), and more for heavy work (ASSUMED). This is for drinking only. Cooking and washing are extra, so the store plan in ch 4 uses more per day.
- Drink a little at a time, regularly, from a cup you can measure. Waiting for strong thirst is late.
- Eat salted food in the day. If you cannot eat, or are vomiting or have diarrhoea, use A03 ch 4 mixes rather than inventing your own.
- **Safe water first.** Rainforest rivers and pools are often fouled; use rain from a clean roof or water treated by A01 ch 3 and ch 4 of this volume.
- A person who has passed no urine for 8 hours, or whose urine is dark and scant, is short of water (general health rule, `[UNVERIFIED here]`).

## 9. Body rules: signs and what to do

These rules are the measure when there is no thermometer. They are general first-aid knowledge from the draft and from A01 ch 8, not tested here, and need specialist review.

**Early signs (stop work now):** heavy sweating with weakness, headache, nausea, dizziness, muscle cramps, unusual tiredness, clumsiness, irritability, a fast pulse that will not settle after rest, goose-flesh or a chill while hot.

**What to do for early signs:** stop work; go to shade and air; take off excess clothing; wet skin and fan; sip small amounts of safe water regularly; add salt by food or A03 ch 4 mixes if cramped; rest at least 30 minutes and do not return to hard work that day if signs were strong. Do not leave the person alone.

**Danger signs (heat stroke, an emergency):** confusion, slurred speech, strange behaviour, fainting, hot flushed skin (it may be dry or may still be sweaty), a very fast pulse, vomiting, seizure. Treat as life-threatening. Go to section 11 and start cooling at once.

**Not heat illness, but looks like it:** fever from malaria or other infection (ch 5), low blood salt (warning 6), head injury or poisoning. Cool first anyway; heat stroke kills faster than the others, and cooling does not harm the others.

## 10. Planning a working day (standard conditions)

1. At dawn and again at midday measure T and Tw (section 6), or use the damp-cloth rule. Write both in the log.
2. Classify the hour using section 7.4 (work, light work with rest, rest).
3. Put heavy tasks (felling, carrying, digging, hauling) in the first two hours after dawn and the last two before dusk. Use the middle of the day for shaded light work, repairs, food, rest and sleep.
4. Work in pairs, or in a group where each person has a named watcher.
5. Every hour: drink a measured amount, and take at least 10 minutes in shade when the class is "light work with rest"; longer when higher (ASSUMED).
6. After work, cool the body: shade, air, wet skin and fan. Never put a hot person in a closed hut.
7. Record water drunk per person.
8. After rain stops, expect the steam hour: still hot and saturated; classify it as "rest" unless measured otherwise.

**Acclimatisation plan for newcomers (ASSUMED shape, `[UNVERIFIED]` detail):** day 1 to 2 light work at half the usual pace in the cool hours only; add about 20 percent of a normal day each day; full pace only after 7 to 14 days, and only if no danger signs appeared. People who stop working in heat for a week or more lose part of the adaptation and should be brought back gradually. A person recovering from fever or diarrhoea starts again as a newcomer.

**Camp layout for heat:** siting in a breezy shaded place, not in a clearing, with open raised shelters (ch 6) and the cooking fire downwind so that its heat does not reach the sleepers. In the hours of rest put the sick and the very young in the airiest, shadiest place, and check them every half hour.

## 11. Emergency cooling: complete first response (heat stroke)

This is the life-critical procedure. It is complete here; A01 ch 8 gives the same in its own words. Do these things at once, in this order, without waiting for a thermometer.

1. **Call for help and begin cooling in the same minute.** Do not walk the person to a shelter more than a few paces away; move them to the nearest shade or air.
2. **Remove excess clothing.** Leave a light cloth for modesty if you wish; it is to be kept wet.
3. **Pour water over the whole body.** River water, rain water, anything. Wet the head, neck, armpits, groin, chest and limbs. Keep the cloth wet and **fan hard** (a large leaf, a board, a cloth). Moving air over wet skin is the cooling.
4. **If a clean running stream or still pool is close and safe**, you may lay the person in shallow water, **held up by two people so that the head and face stay clear of the water and the person is never left.** Ensure the water is not deep. A confused or fitting person can drown in a hand's depth.
5. **Put cold, wet cloths or leaf wraps, or cold packs if you have any (rare in forest), at the neck, armpits and groin** and keep replacing them as they warm.
6. **Give water to drink only if the person is fully awake and able to swallow.** Never pour fluids into the mouth of someone who is confused, drowsy or fitting.
7. **Keep cooling until the person is fully alert and has stopped feeling hot to the touch**, and then for a further 10 to 15 minutes while watching (ASSUMED). Stopping when the person is merely quieter is the usual error; the body may heat again.
8. **If the person fits (seizure):** lay them on their side, clear the space of hard objects, do not put anything in the mouth, time it, keep cooling; see A01 ch 7 and ch 8 for the full first-aid steps.
9. **After recovery** they rest the rest of that day and the next; watch for a return of the signs; do not return to hard work until the next dawn at the earliest and only then if well (ASSUMED).
10. **Record** what happened, time, temperature and Tw, water and what worked.

What this procedure cannot tell you: how hot the person's core actually is, whether the cause is heat stroke, malaria, poisoning or a head injury, and whether they will relapse. Cool anyway and watch for 24 hours. A person who does not wake, or who fits again, needs the full A01 ch 7 and A03 first aid.

## 12. Measurements and log form (print and write on paper)

| Date | Time | T (C) | Tw (C) | Class (work / light + rest / rest) | Water per person (L) | Signs seen | Initials |
|---|---|---|---|---|---|---|---|

Use one page per week. Totals: litres of water used per person per day; hours worked in each class. A blank form is reprinted in ch 12.

## 13. Seasonal calendar

This chapter's quantity, heat load, varies little by month in true rainforest; the changes are in clouds, rain and wind. The calendar below is a pattern to be replaced by your own log; local phase names and timing are `[UNVERIFIED]` and vary by region (Amazon, Congo, South-East Asia and the Pacific differ).

| Phase | Typical pattern | Heat management |
|---|---|---|
| Wetter season (rain nearly daily) | Cloudy, T 26 to 30 by day, RH 85 to 100 percent, Tw 24 to 28 | Fewer Tw above 29 days, but nights are saturated and clothes never dry; sleeping with air movement; fungal and skin trouble rises |
| Less wet season (fewer rainy days, more sun) | Clear mornings, T 30 to 34 by early afternoon, RH 65 to 85 percent | The hardest heat days: more sun load, more hours in "light work with rest" or "rest" |
| Floods and cyclone season where they occur | Heavy rain, wind, long wet days | Cool but cramped and wet; plan indoor heat risk if many are crowded in a shelter; see ch 8 |
| Change of season | Sudden hot spells after a run of cloud | Newcomers and the weak are caught out: remeasure daily |

## 14. Hazards, troubleshooting and failure modes

| Symptom or problem | Likely cause | Action |
|---|---|---|
| Wet bulb reads the same as dry bulb | Wick dry or air still | Re-wet; sling at 2 to 3 m per second |
| Wet bulb reads far below dry in forest | Fan too strong on a dry wick; water too cold; thermometers disagree | Recheck against section 6 step 1 |
| Everyone tired by noon with Tw below 27 | Poor night sleep (ch 6), dehydration, illness (A03, ch 5) | Fix sleep and water first; check for fever |
| Clothes stay wet | Normal in saturated air | One dry set for sleeping, one wet set for work; rotate; dry by fire at a safe distance |
| People cramped despite drinking | Salt deficiency | Salted food; A03 ch 4 mixes |
| Someone confused after little work | Heat stroke, malaria, or low blood salt | Cool at once (section 11); check for fever; seek A03 first aid |
| Continued work because the air "does not feel that hot" | Habit | Measure or use body rules; work in pairs |

Failure modes to expect: relying on air temperature alone; working in sun in dark heavy clothes; waterproofs worn in dry heat; no shade rest because the job is nearly done; sharing one water container among a party without measuring; leaving a newcomer to work at full pace on day one.

**Feedback rule (UNTESTED):** compare the day's Tw log with the number of early signs seen. If signs appear when you classed the hour as "work", lower your own limit by 1 degree C and rerun.

## 15. Maintenance

Keep the wick clean (boil or replace weekly). Keep thermometers dry in a padded case. Recheck them against each other monthly. Keep the water jar clean of algae and slime. Review the log monthly.

## 16. Quick-reference page (print)

| Item | Rule |
|---|---|
| Wet-bulb Tw | Measure, or Table 1 |
| Work class | Tw 27 or less: work. Above 27 up to 29: light work with rest. Above 29: rest in shade (this book's ASSUMED rule) |
| Heavy work | First two hours after dawn, last two before dusk |
| Pairs | Never alone |
| Water | Work: up to 1 L per hour; light: 0.25 to 0.5 L per hour; 4 to 8 L per day drinking |
| Early signs | Sweat, weakness, headache, nausea, cramps, dizziness: stop, shade, wet and fan, sip |
| Danger signs | Confusion, slurred speech, faint, fits, hot flushed skin: cool at once |
| Cool | Strip, wet, fan hard, wet cloths at neck, armpits and groin; head clear of water |
| Drink | Only if fully awake |
| Never | Close a hot person in a hut; ration water; leave them alone |
| Sleep | Raised, open, breeze |
| Newcomer | Light work 1 to 2 weeks, build up |
| Salt | Salted food; A03 ch 4 |

## 17. Verification notes: every `[UNVERIFIED]` or ASSUMED item

Safety-critical first.

1. Tw 27 and 29 class boundaries and the 10-minute hourly rest rule are this book's own planning values, not sourced. Specialist review (occupational heat physiology) required before use as policy.
2. The study limit (mean Tw 30.55 plus or minus 0.98 degrees C) is for young healthy adults at modest effort; abstract only read (draft's source S2); the full paper was not read; applies to nobody else with confidence.
3. Cooling steps (strip, wet, fan, immerse with head clear, stop only when alert and keep cooling a further 10 to 15 minutes, drink only if awake): general first-aid knowledge and the draft's text; not checked against a first-aid source in this run; A01 ch 8 and A03 are the reference; `[UNVERIFIED]`.
4. Water rates (1 L per hour hard work; 0.25 to 0.5 L per hour light; 4 to 8 L per day) are ASSUMED; no source read.
5. Plain-water overdrinking and low blood salt limits: no figures; specialist review needed.
6. Sodium in sweat 1 g per litre and the 16 g salt equivalent: planning figure, wide range, `[UNVERIFIED]`.
7. Latent heat 2.43 kJ per g at about 30 degrees C and the 100 to 400 W heat-production range: planning figures, `[UNVERIFIED]`.
8. Acclimatisation durations and the NIOSH details: taken from an excerpt in the draft, specific numbers not used or not verified.
9. Higher risk of children, older people, pregnant women and the ill: assumed, sources not read.
10. Stull formula: abstract and the paper's worked example reproduced; the full paper was not read; tables are for sea-level pressure; altitude not computed.
11. Normal rainforest daily T and RH ranges and the seasonal calendar: not a measured series; region phases `[UNVERIFIED]`.
12. Damp-cloth rule, feedback rule, acclimatisation plan shape: untested.
13. Chapter numbers of B04 ch 4 and B09 ch 1: taken from the PLAN; not checked against those volumes.
14. Inconsistencies noted in the draft: D1 section 8 said 4 to 8 L per day for drinking while ch 4's store plan began at 5 L per person for drinking and cooking; ch 4 has been raised to 12 L per working adult (drinking 8, cooking and washing 4) for this reason. D1's section 17 list of proposed later chapters was replaced by the PLAN. D1 referred to B04 section 5.3 for the wet-and-dry method; here the method is written in full in section 6.

## 18. Figure list

- **Figure 3.1. Wet-bulb table.** A grid of Table 1, air temperature 24 to 40 degrees C down the side, RH 50 to 95 percent across the top. Shade the cells by class: Tw up to 27 plain, above 27 to 29 light grey, above 29 dark grey; draw a heavy line where Tw reaches 30.55. Label the rainforest afternoon zone (T 30 to 33, RH 70 to 90) with a bracket. Monochrome. (Draft figure B06-F01, development/illustrations/B06/B06-F01-wetbulb-work-bands.svg, to be redrawn from the script.)
- **Figure 3.2. Heat stop-rules card.** One page, two columns. Left: early signs with a picture of a person sitting in shade with a wet cloth. Right: danger signs with a picture of two people pouring water and fanning, head clear. Large type, no colour needed.
- **Figure 3.3. Sweat that cools and sweat that drips.** Two figures side by side: one in loose cloth in moving air with sweat evaporating (arrows up), one in tight wet cloth in still air with drips. Caption the example D numbers.
- **Figure 3.4. A cool camp.** Plan view of a clearing edge with a raised open shelter, ridge vent, long axis across the breeze, cooking fire downwind, shade tree, and a place to hang the wet thermometer in the open shade.

## 19. Cross-references by volume and chapter

A01 ch 2, 3, 4, 7, 8; A03 ch 4 (and ch 6 for doses); A07 ch 1, 4, 10; B04 ch 4; B09 ch 1; B07 (seasonal grassland); this volume ch 1, 2, 4, 5, 6, 8, 12; C02 (pandemic and crowded shelters); C08 (heat illness and warming).

## 20. Sources

Per the draft's source list (D1 section 18), not re-opened in this run:

- [S1] Stull R., "Wet-Bulb Temperature from Relative Humidity and Air Temperature", J. Appl. Meteor. Climatol. 50(11): 2267-2269 (2011), DOI 10.1175/JAMC-D-11-0143.1. Abstract and formula seen; paper's example reproduced.
- [S2] Vecellio D.J., Wolf S.T., Cottle R.M., Kenney W.L., J. Appl. Physiol. 132: 340-345 (2022). Abstract and excerpt seen; full paper not read.
- [S3] NIOSH, Criteria for a Recommended Standard: Occupational Exposure to Heat and Hot Environments (2016), publication 2016-106. Excerpts only; specific numbers not used here.
- [S4] B04 ch 1 (dew point, Magnus constants), this repository; unverified there.
- Calculation scripts: `review/calc/B06_wetbulb_calc.py` (re-run 2026-12-05; the Stull check, Table 1, dew point, the RH needed for Tw 30.55 and the sweat budget reproduced exactly).

No web lookups were made in this run.

## Chapter summary

In hot saturated forest, work by wet-bulb, not by the thermometer, and by the body's signs when you have neither. Do hard work at dawn and dusk, in pairs. Drink small amounts often and replace salt with food. Cool anyone who is confused, hot or fitting at once: strip, wet, fan hard, head clear of water. Bring newcomers on over one to two weeks. Sleep raised and in moving air.
