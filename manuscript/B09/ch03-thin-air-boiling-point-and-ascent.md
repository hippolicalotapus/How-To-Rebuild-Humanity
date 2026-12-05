# B09 Chapter 3: Thin air: pressure, oxygen, boiling point, cooking and the pace of ascent

Volume B09 Mountains. Chapter status: complete draft, written 2026-12-05 by task T2 from development draft B09-ch1-20261203T194500Z. Not specialist-reviewed, not field-tested, not walked through on paper by a second reader. Numbers marked `[UNVERIFIED]` were not checked against a source in this run; section 17 lists every one, life-critical items first. The pressure, oxygen, boiling-point, cooking and schedule numbers were recomputed on 2026-12-05 by re-running `review/calc/B09_altitude_calc.py`; the output matched the draft in every table cell. Safety class S1: an error can disable or kill within hours (altitude illness) or days (cold, dehydration).

## Purpose and when to use this chapter

Going up changes four things before anything else is considered. The air carries less oxygen pressure per breath. Water boils at a lower temperature, so food cooks slowly and a boiled pot is a weaker disinfector than at sea level. The air is colder and drier. And the body needs days, not hours, to adjust.

Use this chapter when you will sleep, work or travel above about 2,000 m, or when you cook and boil water anywhere above about 1,000 m. With paper, a thermometer and a pot you can:

1. find the air pressure and the oxygen available at any altitude (Table 3.1);
2. find altitude from the boiling point of water, and the reverse (Table 3.2);
3. adjust cooking time and fuel (section 7.4 below);
4. estimate how much colder a high camp will be (section 7.6);
5. plan an ascent and a sleeping-altitude schedule that respects the body's pace (section 7.7);
6. score yourself and your party each morning and apply the hold or descend rule (sections 11 and 12).

This chapter does not treat avalanche, glacier travel or rockfall (chapter 5), mountain weather (chapter 4), or hypothermia and frostbite beyond a pointer (A01 ch 8).

**The one idea of this chapter:** the thin air cannot be argued with, and no instrument is needed to apply the rule that saves lives. Do not go higher with symptoms. Go down if worse. Descent always works.

## 1. Safety warnings (read first)

1. **Altitude illness can kill, and it can start on an ordinary climb.** Acute mountain sickness (AMS) is common and usually passes with rest. Brain swelling (HACE) and fluid in the lungs (HAPE) can kill within hours to a day. Learn the warning signs in section 11 before anyone sleeps above 2,500 m.
2. **Descent is the treatment that always works.** The CDC Yellow Book altitude chapter (page read 2026-12-03 by the draft's author, not re-opened in this run) says descent and oxygen are much more effective than medication. Without oxygen or drugs, which this project does not assume, descent is the only treatment in this book.
3. **Do not go higher with a headache and any other symptom.** Hold at the current altitude. If worse after resting, go down.
4. **Confusion, stumbling, unusual drowsiness, breathlessness at rest, a wet cough or blood in the sputum mean go down now.** Do not wait for morning, do not send the person down alone, do not let them sleep it off. Keep an escort with them the whole way.
5. **Rate of gain in sleeping altitude is the controlling variable.** Climbing high in a day and returning to sleep lower is much less risky than sleeping high. Above 3,000 m do not raise your sleeping altitude by more than 500 m a night (section 7.7).
6. **Do not use drugs, breathing tricks or sealed vessels as a substitute for descent.** Acetazolamide and dexamethasone appear in medical sources; this chapter gives no dose. Doses are cited to A03 ch 6, and a drug is no reason to stay high. No such drug can be made under this project's rules.
7. **Do not build or use a weighted-lid or sealed pressure cooker** without a specialist's rating of the vessel and a relief path. A burst vessel scalds and kills. Section 5.4.
8. **Boiling water at altitude needs a longer boil, not a hotter fire.** For drinking water above 1,000 m boil a rolling boil for 3 minutes (section 15). The pot cannot be made hotter than the boil.
9. **Cold, wet and dry air compound altitude.** A person who is cold, wet and short of water gets sick sooner and recovers slower. Keep dry, eat, drink (A01 ch 4, ch 8; A03 ch 4).
10. **Carbon monoxide kills in closed shelters, and thin air makes stoves burn dirtier** (likely, not quantified, `[UNVERIFIED]`). Never run a fire or stove in a closed tent, snow shelter or hut without a vent and without someone awake (A01 ch 6; A05 ch 5).
11. **Pregnant women, small children, people with heart or lung disease** should not sleep high without help. The CDC page advises pregnant travellers to consider not sleeping above about 3,050 m. Child symptom scoring is not covered here; a child who is irritable, will not eat, vomits or is unusually sleepy after going up is treated as ill: go down. `[UNVERIFIED]` for children.
12. **Where local practice and this chapter differ, prefer local practice** from people who have lived at that altitude for generations (see the local knowledge note below), and write the difference in your log.

## 2. Prerequisites and cross-references

You need arithmetic with a table, the ability to read a thermometer and keep a notebook, and no instrument for the body-based rules of sections 11 and 12.

- This volume: ch 1 (altitude bands, tree line and snow line, which tell you roughly where you are without instruments); ch 2 (immediate response, the stop rules); ch 4 (weather: the cold, wind and storm that arrive with height, and the foehn); ch 5 (avalanche and rockfall: read before any climb); ch 9 (routes, passes and rescue).
- A01 ch 3 (safe water; its altitude boil rule is explained here, section 15); ch 4 (shelter and clothing); ch 5 (fire); ch 6 (heating a room and carbon monoxide); ch 8 (cold, heat, illness).
- A03 ch 4 (sick-room and rehydration); A03 ch 6 (medicines: all doses).
- A07 ch 4 (units: a litre of fresh water is close to one kilogram); A07 ch 10 (earth, weather, sky and calendar).
- Other B volumes: B01 (cold flat country; companion for snow-melt fuel and cold injury); B04 (humid air; the same dew-point method); B06 (hot saturated air; its wet-bulb tables are not valid at altitude).

## 3. Materials and tools

| Item | Standard | Substitute | Make it |
|---|---|---|---|
| Boiling-point thermometer (hypsometer) | Thermometer reading at least 0 to 110 C, kept to 0.5 C | A known altitude from a map contour; no instrument | Section 5.1 |
| Pressure altimeter | Calibrated aneroid or sealed diaphragm gauge | Boiling-point method; map contour | A water or mercury barometer is impractical (the water column would be about 10.3 m) and mercury is a poison: do not build one |
| Temperature log | Two thermometers, one in shade and one by night outside the shelter | Single thermometer | Section 5.3 |
| Cooking aids | Pot with a tight lid, presoaked beans and grains, small pieces | Stew rather than boil hard | Section 5.4 |
| Ascent schedule card and symptom form | Paper card | Chalk on a board, a copied page | Sections 5.5 and 11 |
| Clock | Watch or sand-glass | Counted pulse for short times; sun and shadow for the day | A07 ch 10 |

Region note (Rocky Mountain front and foothills, central Alberta baseline, about 53 degrees north): valley floors and foothill settlements sit near 1,000 to 1,500 m; the tree line is nearer 2,000 to 2,400 m and passes cross at 1,500 to 2,500 m (ch 1 gives the bands; those figures are `[UNVERIFIED]` here). The 1,400 m valley in the examples is an illustrative altitude, not a surveyed one. No town elevation is quoted because the draft's lookups for named town elevations failed.

## 4. Conditions and the four tiers of equipment

- **Standard:** thermometer, clean pot with lid, notebook, the tables in this chapter, a watch, a means of marking altitude on a map or stick.
- **Resource-constrained:** no instrument. Read altitude from a map. Judge cooking by taste and softness. Use the body-based rules of sections 11 and 12.
- **Emergency (no instrument, no table):** three rules. (i) Do not climb with a headache and any other symptom. (ii) Once above about 3,000 m, do not sleep more than about 500 m higher than the previous night. (iii) Go down if anyone is worse after resting. Cook longer, eat hot, drink often.
- **Last resort (stranded high, ill party, descent blocked):** rest where you are, keep warm and sheltered (A01 ch 4, ch 8), do not go higher, and keep descent as the goal. Do not improvise drugs or breathing manoeuvres: unverified improvisation is not presented as proven here.

## 5. Tools and how to make them

**5.1 Boiling-point thermometer (hypsometer).** Place a thermometer in a pot of freshly boiling clean water, bulb in the water or the steam, not touching the pot. It reads the boiling point at your altitude and so, through Table 3.2, the altitude to within a few hundred metres. First check the thermometer in boiling water at a place of known altitude and record the offset. Use fresh water; dissolved salt or sugar raises the boil slightly (size `[UNVERIFIED]`). Check the zero in melting snow or ice-water too (A04 method).

**5.2 Pressure-based altimeter.** Any calibrated pressure instrument reads altitude if you can keep one. Table 3.1 links pressure to altitude. None is assumed in this chapter.

**5.3 Temperature log.** A dry thermometer in the shade and, at night, one outside and one inside the shelter. Record at dusk and dawn. After one season you have a local lapse rate (the fall in temperature per 1,000 m) better than the 6.5 C per km average used here.

**5.4 Cooking aids.** Lid on the pot (less heat lost, shorter cooking); stew rather than boil hard; presoak dry beans and grains overnight; cut food small. A weighted-lid pressure vessel raises the boil (section 7.5) but can burst. `[UNVERIFIED]` and not recommended as an improvisation: do not build one for cooking without a competent specialist's review of the vessel's pressure rating and a relief path.

**5.5 Ascent schedule card.** A paper card listing, for each night, the planned sleeping altitude and the rest nights (section 7.7), with names and the morning symptom score (section 11).

**Substitution rule.** No step ends at "get an altimeter" or "use a pressure cooker". Altitude comes from a map or from boiling point; cooking from a time factor and tasting; acclimatisation from body-based rules. Rehydration is from A03 ch 4 and local sources; no step requires manufactured tablets or powders.

## 6. Local and long-practised knowledge

People who have lived at altitude for generations have timed their moves, their herding and their work by long experience of what the body does at height, often by the number of nights spent at each camp, by eating and drinking habits and by turning back early. Where their custom and this chapter disagree, follow theirs and record the difference. This chapter's numbers come from a modern medical source and a computed standard atmosphere. They are a planning aid for people who have no local teacher.

## 7. Formulas, tables and worked examples

Units: height h in metres, pressure P in kPa, temperature in C. All values are for the International Standard Atmosphere (ISA) and standard weather. Real pressure differs with the weather (section 7.3).

### 7.1 Pressure from altitude

P(h) = 101.325 x (1 - 0.0065 x h / 288.15) ^ 5.2559

The exponent is g/(R x L) with g = 9.80665 m/s2, R = 287.053 J/(kg K), L = 0.0065 K/m. Valid to 11,000 m. The form is the standard ISA troposphere result. The script's checks give 79.50 kPa at 2,000 m (table value 79.50) and 54.02 at 5,000 m (table value 54.05). The draft read the constants from a Cambridge engineering page but did not recover the equation from that page, so the equation is confirmed here only by those two checks.

### 7.2 Table 3.1: Pressure, boiling point, oxygen and cooling with altitude

Computed by script, ISA. The inspired oxygen pressure is PO2 = 0.2095 x (P - 6.27 kPa), where 6.27 kPa (47 mmHg) is water vapour in the airway at body temperature.

| h (m) | P (kPa) | P, % of sea level | Boiling point (C) | Inspired PO2 (kPa) | PO2, % of sea level | Air temperature change vs sea level (C) |
|---|---|---|---|---|---|---|
| 0 | 101.3 | 100 | 100.0 | 19.9 | 100 | 0.0 |
| 500 | 95.5 | 94 | 98.3 | 18.7 | 94 | -3.2 |
| 1000 | 89.9 | 89 | 96.6 | 17.5 | 88 | -6.5 |
| 1400 | 85.6 | 84 | 95.3 | 16.6 | 83 | -9.1 |
| 1500 | 84.6 | 83 | 95.0 | 16.4 | 82 | -9.8 |
| 2000 | 79.5 | 78 | 93.3 | 15.3 | 77 | -13.0 |
| 2500 | 74.7 | 74 | 91.6 | 14.3 | 72 | -16.2 |
| 3000 | 70.1 | 69 | 90.0 | 13.4 | 67 | -19.5 |
| 3500 | 65.8 | 65 | 88.3 | 12.5 | 63 | -22.8 |
| 4000 | 61.6 | 61 | 86.6 | 11.6 | 58 | -26.0 |
| 4500 | 57.7 | 57 | 84.9 | 10.8 | 54 | -29.2 |
| 5000 | 54.0 | 53 | 83.3 | 10.0 | 50 | -32.5 |

Notes. Oxygen is still 20.95% of dry air at every height; what falls is the pressure that drives it into the blood, and that falls faster than total pressure. The boiling points come from the saturation-pressure equation of IAPWS-IF97 with coefficients entered by the draft's author from recall (`[UNVERIFIED]` against the standard text). The script returns 99.97 C at 101.325 kPa (the accepted boiling point of water) and agrees within 0.3 C with a published altitude and boiling-point table (EngineeringToolbox, per the draft's source list, not re-opened): 93.4 against 93.1 C at 1,981 m, 89.8 against 89.6 at 3,048 m, 81.6 against 81.8 at 5,486 m. The 47 mmHg and 20.95% figures are standard physiology values not re-checked here. The cooling column is the ISA average of 6.5 C per 1,000 m; real mountain air departs from it (cold air pools in valleys at night, sun-warmed slopes, inversions), so it is a planning average, `[UNVERIFIED]` for any local range.

**Worked example A (pressure and oxygen).** A valley camp at 1,400 m and an upper camp at 3,000 m. From Table 3.1, P falls from 85.6 to 70.1 kPa, a fall of 15.5 kPa, which is 15.5 / 85.6 = 18% of the lower pressure. Inspired PO2 falls from 16.6 to 13.4 kPa, a fall of 3.2 / 16.6 = 19%. A person who walks up breathes air with about four-fifths of the oxygen pressure they are used to at 1,400 m and about two-thirds of the sea-level value.

**Worked example B (rule of thumb).** Near sea level pressure drops about 1.2 kPa per 100 m; near 1,400 m, 1.04 kPa per 100 m (script). A weather change of 1 kPa therefore shifts a pressure-altimeter reading by about 100 m.

### 7.3 Altitude from the boiling point

Measure the boiling point Tb at the camp and read Table 3.2, computed by inverting the vapour-pressure equation and then the ISA formula.

**Table 3.2: Altitude from boiling point**

| Tb (C) | 99 | 98 | 97 | 96 | 95 | 94 | 93 | 92 | 91 | 90 | 89 | 88 | 87 | 86 | 85 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| h (m) | 293 | 594 | 894 | 1195 | 1495 | 1795 | 2094 | 2394 | 2693 | 2992 | 3290 | 3589 | 3887 | 4184 | 4482 |

Rule: each 1 C drop in boiling point is about 300 m of height (script 293 to 300 m).

Errors. At 2,500 m a weather pressure change of 1 kPa changes the boiling point by about 0.36 C and the indicated height by about 106 m. A thermometer error of 1 C changes the indicated height by about 300 m. With an ordinary thermometer the method is good to a few hundred metres: enough to place a camp on the Table 3.1 line, not enough to survey.

**Worked example C.** The pot boils at 91.0 C. Table 3.2 gives about 2,700 m (script 2,693 m, pressure 72.9 kPa). The boil is 9.0 C below sea level's, so the assumed cooking factor is 2^(9.0/10) = 1.87 (section 7.4). If a week later after a storm the same pot at the same place boils at 90.6 C, the pressure has fallen by about 1 kPa and the altitude error is about 100 m. Do not conclude the camp has moved. A sudden low boiling point at a fixed camp is weather (a falling pressure is also a storm sign: chapter 4), not altitude.

### 7.4 Cooking time

Cooking is governed mostly by the temperature of the food. The rule used here is an assumption, not a measurement: cooking time doubles for every 10 C the boil falls, so

time factor = 2 ^ ((100 - Tb) / 10).

The value of 2 (a Q10, the factor per 10 C) is a general rule for chemical rates, not verified for any food in this run (`[UNVERIFIED]`).

**Table 3.3: Cooking time factor**

| h (m) | 1000 | 1500 | 2000 | 2500 | 3000 | 3500 | 4000 |
|---|---|---|---|---|---|---|---|
| Tb (C) | 96.6 | 95.0 | 93.3 | 91.6 | 90.0 | 88.3 | 86.6 |
| time factor | 1.26 | 1.42 | 1.59 | 1.78 | 2.00 | 2.25 | 2.53 |

**Worked example D.** Dry beans take 90 minutes at sea level. At 3,000 m the assumed factor is 2.0, so plan 180 minutes, then taste. At 1,400 m (Tb 95.3, factor 2^(4.7/10) = 1.38) plan 90 x 1.38 = 124 minutes; the draft rounded the factor to 1.4 and 126 minutes, which is the same within error. Fuel use scales with time on the fire (and with the heat lost from an open pot), so a long simmer at altitude uses roughly twice the fuel. Presoaking, small pieces and a lid are the substitutes (section 5.4). Test the rule by timing a known food at your camp and keep the result in the log: a measured factor replaces the assumed one.

### 7.5 Heat to boil, and what a pressure vessel would change

Heat to warm 1 kg of water from 5 C to the boil: Q = m x c x delta-T with c = 4.186 kJ/(kg K) (standard value).

- Sea level: 4.186 x 95.0 = 398 kJ.
- 3,000 m (boil 90.0 C): 4.186 x 85.0 = 356 kJ, which is 356 / 398 = 0.89 of the sea-level figure.

So water takes about 10% less heat to bring to the boil at 3,000 m but cooks food more slowly.

Pressure-vessel arithmetic is for understanding only, not construction. With a gauge pressure of 100 kPa above ambient the absolute pressure is 201 kPa at sea level and 170 kPa at 3,000 m, giving boiling points of 120.4 C and 115.2 C. A vessel that holds this must be rated for it and have a relief path (warning 7, section 5.4). Neither the arithmetic nor this book can tell you whether a salvaged or home-made vessel will hold: do not build one.

### 7.6 Colder with height

delta-T = -0.0065 x delta-h (ISA planning average, `[UNVERIFIED]` locally).

**Worked example E.** A 1,400 m valley afternoon at 18 C. At 3,000 m, delta-h = 1,600 m, delta-T = -0.0065 x 1,600 = -10.4 C, so about 7.6 C. A night that falls to 2 C in the valley may fall to -8 C at 3,000 m. Plan from your own log (section 5.3); on still nights an inversion can reverse the order, with the valley colder than the slope above it. Ch 4 gives a second, different number (9.8 C per km, for air pushed up a slope); do not mix the two.

### 7.7 Sleeping-altitude schedule

From the CDC Yellow Book altitude chapter (read by the draft's author 2026-12-03; not re-opened here):

- Avoid going directly from low altitude (1,200 m or below) to a sleeping altitude above 2,750 m in one day.
- Above 3,000 m, increase sleeping altitude by no more than 500 m per night (the Wilderness Medical Society figure quoted in the same source).
- Allow an extra night to acclimatise for every 1,000 m of sleeping-altitude gain.
- Only mild exercise in the first 48 hours at altitude.
- Pregnant travellers should consider not sleeping above 3,050 m.
- Pre-acclimatising with 2 to 3 nights at about 2,450 to 2,750 m is advised before going higher.

**Worked example F.** Move a work party from a valley base sleeping at 1,400 m to a high pasture sleeping at 3,600 m. Gain = 2,200 m.

- Night 1 at 2,700 m (below 2,750 m, so the first-day rule holds; gain 1,300 m).
- Night 2 at 3,200 m (+500, the most allowed above 3,000 m).
- Night 3 at 3,600 m (+400).
- Extra nights: floor(2,200 / 1,000) = 2 rest nights, for example a second night at 2,700 m and a second at 3,200 m.

That is a 5-night plan against 3 nights of movement (script: total nights 5, rest nights 2). Daytime climbing higher than the sleeping altitude, then returning to sleep lower, fits within these rules and is commonly advised ("climb high, sleep low"); that practice is not in the CDC page the draft read (`[UNVERIFIED]`). If anyone has symptoms the plan does not advance (section 12).

For the Rocky Mountain edge note that most settlement and work in this volume lies below 2,500 m, where altitude illness is uncommon but not unknown; the schedule becomes a matter of life and death only for high pasture work, high passes in a hurry, and anyone arriving fast from the plains. Even so, the person who drives or rides from the prairie to a 2,000 m pass in a day and then sleeps there deserves the symptom form.

## 8. Steps

### 8.1 Standard (map and instruments available)

1. Mark the planned camps on a map and read each altitude from contours to the nearest 50 m.
2. From Table 3.1 read P, boiling point and PO2 for each camp; write them on the schedule card.
3. Build the sleeping-altitude schedule by section 7.7 (500 m a night maximum above 3,000 m; a rest night for each 1,000 m gained; no direct jump above 2,750 m from low altitude).
4. Check the thermometer at base camp (section 5.1) and record its offset.
5. At each camp boil water, log the boiling point, compare with Table 3.2 as a check on altitude; log the minimum temperature and the cooking times that worked.
6. Apply the cooking factor (section 7.4) and plan fuel for the longer cooking time (section 10).
7. Every morning complete the symptom form (section 11). If the rule in section 12 is triggered, hold or descend.

### 8.2 Resource-constrained

No thermometer: read altitude from the map, use the tables, judge cooking by softness, and apply the body-based rules. Keep the morning symptom form on paper or a board; it needs no instrument.

### 8.3 Emergency

Use the three rules in section 4. Move down at the first sign of a worsening headache with drowsiness, stumbling, confusion or breathlessness at rest. Do not wait for morning.

### 8.4 Last resort

Descend in daylight with help if at all possible. If not, rest, keep warm, drink, wait, and do not climb. Descend as soon as the weather and the route allow, by a route already known (ch 5, ch 9).

## 9. Cold, dryness and sun

Keep dry. Wet clothes at altitude lose heat faster than the lapse rate alone suggests; A01 ch 4 and ch 8 cover the heat budget. Add a warm layer for each 5 to 6 C of expected cooling; that scaling is an assumption, not a measured rule (`[UNVERIFIED]`). High air holds less water vapour, so breathing it loses water faster. The draft found no sourced hydration figure and gives none: drink to pale urine and use A03 ch 4 (`[UNVERIFIED]` for any litre figure). Less ultraviolet is filtered at height, and snow reflects it: shade and cover skin and eyes (qualitative, no figure sourced, `[UNVERIFIED]`). Make snow goggles from a strip of bark, leather or wood with a narrow slit if you have no dark glass.

## 10. Resource use

Fuel for a given meal grows with cooking time: the section 7.4 assumption gives times from 1.3 to 2.5 times as long between 1,000 and 4,000 m. Fires and stoves burn with less air at altitude: less complete combustion is likely but not quantified (`[UNVERIFIED]`); keep carbon-monoxide discipline in any closed shelter (A01 ch 6; A05 ch 5). For snow melting, the B01 and A01 chapters give the fuel arithmetic; at altitude the lower boil saves about 10% of the heat to reach a boil from 5 C (section 7.5), which is small against the fuel for melting itself.

## 11. Inspection and tests: the daily symptom form

Written on the schedule card, once each morning, for everyone who has gained altitude, including children (adult scoring only; for children, see warning 11).

| Item | Score 0 to 3 |
|---|---|
| Headache | 0 none, 1 mild, 2 moderate, 3 severe |
| Stomach: poor appetite, nausea or vomiting | 0, 1, 2, 3 |
| Fatigue or weakness | 0 to 3 |
| Dizziness or light-headedness | 0 to 3 |

Header of each row: date, sleeping altitude last night (m), name. Add the four scores.

**Acute mountain sickness (Lake Louise definition, 2018 revision, PMC6191821, per the draft, read by extraction):** a headache score of at least 1 and a total of at least 3, scored at least 6 hours after reaching the new altitude. The 1991 version had a fifth item, sleep disturbance, which the 2018 revision removed.

**Warning signs, any one, mean descend now:**

- Confusion, unsteady walk (cannot walk a straight line, heel to toe), unusual drowsiness: possible HACE (swelling of the brain).
- Breathlessness at rest, a cough, bloody or pink sputum, a feeling of chest congestion, blue or grey lips (a sign added by this chapter, not in the draft, `[UNVERIFIED]`): possible HAPE (fluid in the lungs).

These are the symptoms the CDC page lists. Oxygen saturation cannot be measured without an instrument and none is assumed.

**Decision from the form.**

- Total below 3, or headache 0: accept the schedule, advance.
- Total 3 or more with headache: hold at the current altitude. Rest, warmth, drink, eat. Do not go higher.
- Worse after a rest day, or any warning sign: descend.

**Arithmetic cannot tell you** how fast an individual will adapt. Fit young people get HAPE and HACE as readily as others, and the score does not predict who. If in doubt, go down and ask the question afterward.

## 12. Failure modes and troubleshooting

| Observation | Likely cause | Action |
|---|---|---|
| Headache plus poor appetite, nausea, tiredness, 2 to 12 h after arrival or a climb | Acute mountain sickness (CDC: usually 2 to 12 h; resolves in 12 to 48 h if no further ascent) | Stop. Do not climb higher. Rest, warmth, drink. Descend if worse. |
| Not better after a rest day, or worse | AMS not resolving | Descend at least 300 m (CDC: AMS improves rapidly with descent of 300 m or more). |
| Confusion, stumbling, drowsiness | Possible HACE | Descend at once with an escort; never alone. Specialist care. |
| Breathless at rest, cough, bloody sputum | Possible HAPE | Descent is urgent and mandatory (CDC wording per the draft). |
| Food still hard after twice the time | Boil lower than assumed, hard water, old beans | Soak longer, cut smaller, lid on, extend. |
| Boiling point reads high | Thermometer offset, or pot sealed under pressure | Re-check section 5.1. |
| Boiling point reads low suddenly | Storm and low pressure | Not an altitude change; log it and read ch 4. |
| Headache and nausea after a fire or stove in a closed shelter | Carbon monoxide, not altitude | Out into fresh air now; A01 ch 6. |

Medication such as acetazolamide or dexamethasone is mentioned in medical sources. This chapter gives no doses or advice on drugs and none can be made under this project's rules; any dose is cited to A03 ch 6 and requires specialist review (`[UNVERIFIED]`).

## 13. Maintenance

Re-check the thermometer offset each season at a known altitude. Recalibrate any altimeter at a point of known altitude and record the date and the weather. Keep the log pages as a local weather and cooking record. Copy the page each year to a second book kept in a second building.

## 14. Environmental limits and risks

- The ISA values assume standard temperature and humidity. Actual pressure varies with weather by roughly 1 kPa (about 100 m of indicated altitude).
- Acclimatisation up to about 5,200 m is the CDC limit for moderate hypoxia; permanent living above that is not assumed here and is far above any settlement in this volume.
- Risks, in order of danger: altitude illness; cold and wet (hypothermia, A01 ch 8); carbon monoxide in closed shelters; dehydration in dry air; snow glare and sunburn; burns and burst vessels in pressure cooking.

## 15. Water disinfection at altitude (A01 ch 3)

The CDC backcountry water page (read by the draft's author 2026-12-03, not re-opened here) says: bring clear water to a rolling boil for 1 minute; above 6,500 ft (about 1,980 m) boil for 3 minutes. The EPA page (read 2026-12-04, SOURCE-CACHE) gives 5,000 ft and prints it as 1,000 m (5,000 ft is really 1,524 m). The library uses the lowest printed figure, 1,000 m, as the safer rule (V-T6-01). Use that. It is a disinfection time and is separate from the physical fall of the boiling point in Table 3.1: the boil is about 7 C cooler at 2,000 m and 10 C cooler at 3,000 m. This chapter supplies the numbers and the physics behind the A01 ch 3 altitude rule, which the draft recorded as a proposed correction (C-B09-1) not yet approved; the volume plan lists consistency with A01 as an open check (ch 1). No independent kill-time data were read: the 3 minutes rests on the CDC page alone. Cloudy water: strain through clean cloth first. Boiling does not remove salts, chemicals or silt.

## 16. Seasonal calendar for the Rocky Mountain edge (altitude and weather by month)

All entries are field planning guidance for the region, written for this chapter, not measured; treat every row as `[UNVERIFIED]` and replace it from your own log.

| Months | Altitude and air | What to do |
|---|---|---|
| December to February | Coldest air and longest nights; inversions fill valleys with cold air overnight; deep snow above about 1,500 m; no high travel | Keep camp altitude constant, log boiling point (a pressure proxy for storm warning), melt snow with the extra fuel it needs (B01), watch for CO in sealed rooms |
| March to April | Snow still deep but sun strong; thaw begins at low levels | Snow glare and sunburn; start the temperature log for the new year; hold off high work |
| May to June | Snow retreating up the slopes; valley meltwater high; high passes still snowbound | First moves above 2,000 m only by the section 7.7 schedule; check ch 5 before each slope |
| July to August | Warmest period; high pastures and passes open | Main period for high work and herding (ch 6); use the schedule and the symptom form for everyone going above 2,500 m |
| September | Fast cooling; first snow on the heights | Bring parties down by the schedule in reverse; no rush needed, as descent is easy on the body |
| October to November | Short days; storms; snow lines drop | Return to base altitude; log first frosts and first snow |

## 17. Verification notes

Life-critical items first.

**Safety-critical `[UNVERIFIED]` items.**

1. All medical thresholds (the 500 m a night above 3,000 m, the 2,750 m first-day limit, the extra night per 1,000 m, the 300 m descent for AMS, the pregnant-traveller limit of about 3,050 m, the 2 to 12 h and 12 to 48 h timing) are taken from the CDC Yellow Book altitude page as read by the draft's author on 2026-12-03 and not re-opened in this run.
2. The Lake Louise 2018 score definition (headache at least 1, total at least 3, 6 hours after arrival) is per the draft, not re-opened.
3. The 3-minute boil above 1,000 m is the safer of the EPA and CDC thresholds (V-T6-01); no independent kill-time data.
4. The warning-sign list (HACE and HAPE signs) is from the CDC page per the draft; no specialist review.
5. Child scoring: not covered; no verified method.
6. No dose of any drug is given. Doses are cited to A03 ch 6 only.
7. "Climb high, sleep low" is not in the CDC page read; it is commonly stated, not verified here.
8. Combustion and carbon monoxide at altitude: stated as likely, not quantified.
9. Pressure vessels: not specified; the arithmetic is for understanding only.

**Other `[UNVERIFIED]` items.**

10. IAPWS-IF97 saturation-pressure coefficients, entered by the draft's author from recall; checked only against the 99.97 C boiling point and a published table within 0.3 C.
11. The 47 mmHg airway water vapour figure and the 20.95% oxygen figure (standard physiology, not re-checked).
12. The Q10 = 2 cooking assumption and every cooking time derived from it.
13. The 6.5 C per km lapse rate for any local range.
14. The warm-layer rule (one layer per 5 to 6 C), the hydration advice, and the ultraviolet advice.
15. The tree line, valley and pass altitudes in the region note; the 1,400 m example altitude is illustrative.
16. The seasonal calendar in section 16.
17. The salt and sugar effect on boiling point.
18. No field test, no specialist review, no paper-only walkthrough (the draft's section 20 is still not done: a reader should work Example F from Tables 3.1 and 3.2 on paper and compare the answer printed here).

**Inconsistencies found in the draft.** (a) The draft's rounding of the 1,400 m cooking factor to 1.4 and 126 minutes versus the computed 1.38 and 124 minutes, harmless; this chapter gives both. (b) The draft's section 17 list of proposed later chapters is replaced by the volume plan. (c) The draft refers to the "A04" thermometer and "A07 standards" chapters by development filename; this chapter cites the fixed volume numbers instead. (d) The draft calls the CDC water rule threshold 6,500 ft, about 1,980 m; other chapters of the library may round to 2,000 m. Section 15 here uses 1,980 m.

## Quick-reference card (print one page)

| Question | Answer |
|---|---|
| Pressure at 2,000 m / 3,000 m | 79.5 / 70.1 kPa (78% / 69% of sea level) |
| Oxygen pressure at 3,000 m | 67% of sea level |
| Boiling point at 1,500 / 2,000 / 3,000 m | 95.0 / 93.3 / 90.0 C |
| Height from boiling point | about 300 m per 1 C below 100 C |
| Cooking time factor | 2 ^ ((100 - Tb) / 10): 1.4 at 1,500 m, 2.0 at 3,000 m |
| Drinking water | rolling boil 1 min; 3 min above 1,000 m |
| Cooling | about 6.5 C per 1,000 m (still air) |
| Sleeping altitude rise | at most 500 m a night above 3,000 m; rest night per 1,000 m |
| AMS | headache plus total of 3 or more on the form |
| Descend now | confusion, stumbling, drowsiness, breathless at rest, wet or bloody cough |
| Minimum descent for worsening AMS | 300 m or more |

## Cross-references by volume and chapter

B09 ch 1, 2, 4, 5, 6 (high pasture work), 9; A01 ch 3, 4, 5, 6, 8; A03 ch 4, 6; A05 ch 5; A07 ch 4, 10; B01 ch 1; B04 ch 1; B06 ch 1.

## Figure list

- **Figure 3.1.** Two curves against altitude (0 to 5,000 m on the horizontal axis): pressure as a percentage of sea level and inspired oxygen pressure as a percentage of sea level, with the 2,750 m and 3,000 m marks and a note "planning aid, not a safety standard". Plots Table 3.1 (the draft's figure B09-F01).
- **Figure 3.2.** Altitude read from the boiling point: a thermometer in a pot, with a vertical scale 100 C down to 85 C on the left and altitude 0 to 4,500 m on the right (Table 3.2).
- **Figure 3.3.** Ascent schedule for worked example F: a stepped line from 1,400 m to 3,600 m over five nights with rest nights marked and the 500 m limit labelled.
- **Figure 3.4.** Symptom card: the four-line score table, the AMS rule, and a red box listing the descend-now signs, sized to print on one half page.

## Sources

- CDC Yellow Book, "High-Altitude Travel and Altitude Illness" (cdc.gov), per the draft's source list, read by the draft's author 2026-12-03, not re-opened in this run.
- CDC, "A Guide to Drinking Water Treatment and Sanitation for Backcountry and Travel Use", per the draft.
- PMC6191821, Lake Louise AMS score 2018 revision, per the draft.
- EngineeringToolbox, boiling points of water at altitude, per the draft; independent comparison only.
- University of Cambridge Department of Engineering, "Properties of the Atmosphere" (constants), per the draft.
- IAPWS-IF97 saturation-pressure equation as recalled by the draft's author.
- `review/calc/B09_altitude_calc.py`, re-run 2026-12-05 by this task; all table values matched.
- No web lookups were made in this run.

Rights note: no source text is reproduced; short wording is attributed.
