# B06 Ch1 — Hot, saturated air: wet-bulb temperature, heat-stress limits, and work and water planning in the lowland rainforest

Additive draft, UTC 2026-12-03/04. Volume B06 (Tropical rainforests). Status: DRAFT. Calculations checked by script (review/calc/B06_wetbulb_calc.py; the formula reproduces the published worked example, 13.7 °C). Physiological limits are taken from search excerpts and one abstract only (s20); no full paper was read, no field test, no specialist review, no print proof. Heat illness can kill. This chapter is a planning aid, not medical advice; where it says "specialist review needed" that is a real gap.
Cross-references: A03 rehydration chapter (development/A03/, oral rehydration and sickness; use it for treatment mixes); A01 water and sanitation and shelter chapters (development/core/A01-*); A04 measurement chapter (marking a rule, reading a thermometer); B04 Ch1 (development/B04/, dew point and the Magnus formula; same humidity physics, cool-wet case); B01 Ch1 (cold-side counterpart). Proposed later B06 chapters are listed in s17.

## 1. Purpose
In a lowland rainforest the air is rarely extremely hot but is almost always nearly saturated. Sweat then cannot evaporate, and evaporation is the body's only way to shed heat once the air is as warm as the skin. This chapter lets a reader with a thermometer and a wet cloth (a) find the wet-bulb temperature that measures how well sweat can cool, (b) judge when work must stop or be moved, (c) plan the water a work party must carry or reach, and (d) lay out a day, a camp and a cooling shelter around those limits.

## 2. Principles
1. **Wet-bulb temperature (Tw)** is the temperature of a wetted surface in moving air. It is always at or below air temperature (T); it equals T only at 100% RH. It is the lowest temperature evaporation alone can cool a wet surface to. Skin that is sweating cannot, in steady state, be cooled below Tw by sweating.
2. Heat in the body must leave. Resting adults produce about 100 W; hard work several hundred watts (planning range, s20 UNVERIFIED for individual people). The body sheds heat by radiation, convection and evaporation; when air is near skin temperature (about 35 °C) the first two vanish and evaporation does all the work.
3. Only **evaporated** sweat cools. Sweat that drips off or soaks clothing is lost water with no cooling. Hence loose, wicking clothing, moving air and shade matter more than amount of sweat.
4. Humid-heat limits are set by Tw, not T alone. A theoretical limit of Tw = 35 °C has been used for decades; a controlled study on young healthy adults at modest activity found heat stress became uncompensable at a mean Tw of 30.55 ± 0.98 °C in humid conditions, i.e. well below 35 (s20, PSU HEAT study, abstract read). Older, ill, small-bodied, pregnant, very young people and the unacclimatised should be assumed to have lower limits (sources not read here; UNVERIFIED).
5. **Acclimatisation** (gradual exposure over days to a few weeks) improves sweating efficiency (NIOSH bulletin excerpt, s20). New arrivals must not work at full pace on day one.
6. Rainforest nights are warm and near saturation (Tw about 22–23 °C, Table 1/Ex C): bodies recover poorly unless shelter allows air movement. Cooling at night is a design requirement.

## 3. Prerequisites
A04 (reading a thermometer); arithmetic with a table; ability to make a wet-and-dry thermometer pair (B04 s5.3 gives the method). A03 for treating heat illness fluids.

## 4. Materials and conditions
- **Standard**: two matched thermometers (one wrapped in a wet cotton wick, lower end in a water jar), sling or fan, notebook, shade, drinking water in measured containers, the Tables 1 and 2 on a page.
- **Resource-constrained**: one thermometer only. Take T in shade; read RH from a hair/cord hygrometer if available, otherwise use the "damp-cloth rule" (s7.5). Without any thermometer use the body-based stop rules in s12.
- **Emergency**: no instruments. Work only in early morning and evening; rest in shade or water during the hot part of the day; drink to thirst and beyond (s8); use the stop signs in s12.
- **Last resort** (stranded, water short): stop moving between roughly mid-morning and mid-afternoon, lie in the shadiest, airiest place with feet raised off the ground, wet clothing with any non-drinkable water (not saline-contaminated, not near latrines), and move only for water. Do not ration drinking water to stretch it: dehydration plus heat is the cascade to avoid.

## 5. Tools and how to make them
**5.1 Wet-and-dry thermometer pair.** See B04 s5.3. Wrap the wet bulb in clean cotton wick; dip the tail into water that is as cool as the air; sling or fan at 2–3 m/s for one minute; read the wet bulb at its lowest steady value. The wet bulb then reads Tw directly (within the accuracy of the thermometers, UNTESTED here). In a rainforest the depression (dry minus wet) is small: 2–5 °C. Use two thermometers that agree when both dry, to within 0.5 °C; check by placing both side by side first.
**5.2 Thermometer substitutes.** None are accurate. A closed water jar left in shade for an hour approximates T; a wet cloth wrapped on it and swung measures the same quantity as 5.1 only if you have some thermometer. If you have none, skip to s12 body-based rules.
**5.3 Carrying and measuring water.** Each member needs a container of known volume. Measure by weight: 1 kg of fresh water ≈ 1 L (A07 standards chapter, water-cube method). Mark a stick or the container wall at 0.5 L steps using a measured cup. A rule of thumb for planning is the s8 table.
**5.4 Shade and airflow structures.** A raised platform shelter with open sides and a steep palm-thatch or large-leaf roof, ridge vent open, floor 0.5 m or more above the ground (avoids ground damp, wet earth, many crawling hazards; see later B06 shelter chapter, s17). No wall closer than needed; air movement is the cooling. Orient the long axis across the commonest breeze.
**5.5 Evaporative cooling cloth.** A porous cloth wetted and hung in moving air cools to near Tw, which in rainforest is only a few degrees below T; benefit is small compared with shade and breeze. Do not use water that must be drunk.

## 6. Substitution rule
No step may end at "get a thermometer". Substitutes: body-based stop rules (s12), time-of-day rules (s9), the damp-cloth rule (s7.5). For fluids use A03 and local sources; no step requires manufactured tablets or powders.

## 7. Calculations with worked examples
Units: T and Tw in °C, RH in %, pressure about sea level. Values are for sea-level pressure; at high-altitude rainforest (cloud forest) Tw formulas change and this table is not valid (UNVERIFIED, not computed).

**7.1 Formula (reader may skip to Table 1).** Stull (2011), valid for RH 5–99% and −20 to 50 °C at sea-level pressure (s20, abstract read; error typically within about 1 °C per the abstract excerpt):
Tw = T·atan[0.151977·(RH+8.313659)^½] + atan(T+RH) − atan(RH−1.676331) + 0.00391838·RH^(3/2)·atan(0.023101·RH) − 4.686035, with atan in radians.
Check against the paper's own example: T = 20, RH = 50 gives Tw = 13.7 °C. The script reproduces 13.70.

**7.2 Table 1 — Wet-bulb temperature Tw (°C)** (computed by script; sea-level pressure)

| T (°C) | RH 50% | 60% | 70% | 80% | 90% | 95% |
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

**Worked example A.** Midday in lowland forest clearing: T = 31 °C, RH = 80%. Interpolating Table 1 (30 °C: 27.1; 32 °C: 29.0) gives about 28.1 °C; the script gives exactly 28.1. Dew point 27.1 °C (B04 formula): sweat on skin can only cool toward 28, so there is little evaporative margin, and any skin or cloth at less than 27.1 °C collects dew.
**Worked example B.** A hot, drier spell: T = 33 °C, RH = 70%. Interpolating gives 28.4 °C (script: 28.4). Hotter air but similar Tw to A. Tw is what matters.
**Worked example C.** Night, T = 23 °C, RH = 97%: Tw = 22.6 °C. Air is almost saturated: clothes and cloth never dry; sleeping bodies cool only through air movement.

**7.3 Table 2 — Relative humidity (%) at which Tw reaches 30.55 °C** (the mean critical value of s20 PSU study, young healthy adults at modest activity; not a safe limit for everyone; computed by bisection in the script)

| T (°C) | 32 | 34 | 36 | 38 | 40 |
|---|---|---|---|---|---|
| RH (%) | 90 | 77 | 66 | 57 | 48 |

Reading: at 34 °C, humidity above about 77% takes a young healthy person to the study's average critical point. Because the study's spread is ±0.98 °C and groups at greater risk are not covered, plan to stay well below: use **Tw 27 °C or less for sustained work; Tw 27–29 °C only for light work with rest; Tw above 29 °C: rest in shade, no sustained work** as a planning rule of this book (ASSUMED, not from the sources; specialist review needed). Under it, Example A (Tw 28.1) is "light work with rest" and Example B (28.4) the same.

**7.4 Sweat water budget.** Evaporating 1 g of water removes about 2.43 kJ near 30 °C (latent heat; planning figure, UNVERIFIED here). To shed heat H (W) by evaporation alone:
grams of sweat evaporated per hour = H × 3600 / 2430.
H = 100 W: 148 g/h; 200 W: 296 g/h; 300 W: 444 g/h; 400 W: 593 g/h (script). Only evaporated sweat counts: if a worker sweats 800 g/h but only 300 g/h evaporates, the body still gains heat (and 500 g/h of water is lost for nothing).
Worked example D: a party sweating 0.8 L/h over an 8 h workday loses 6.4 L; the day's drinking plan must exceed that, with no assumption that thirst alone replaces it all (s8; UNVERIFIED individual variation).

**7.5 Damp-cloth rule (no thermometer, qualitative).** If a dry hand towel left in shade for an hour is limp and cool-damp to the touch, or if freshly washed clothing is still wet after a full day in shade, take it that RH is above about 85% and Tw is within about 3 °C of T. This is a rule of thumb, UNTESTED here, and only distinguishes "very humid" from "less humid".

## 8. Water and salts
Plan **1 L of fresh drinking water per person per working hour** in the hot part of a rainforest day as a conservative planning upper bound for sustained work, **0.25–0.5 L per hour** for light activity or rest (ASSUMED; individual need varies widely and no source was read for this). Drink a little at a time, regularly; do not wait for thirst to be severe. Sweat also loses salt: when sweating heavily over several days eat salted food or use the A03 oral rehydration mixes; this chapter does not repeat the mix amounts (see A03; its figures carry their own verification status). Do not drink only plain water in large amounts without any salt intake for days (risk of low blood sodium; UNVERIFIED limits, specialist review needed).
Water source safety: rainforest surface water is often contaminated; treat it by A01 methods (boiling, settling, filtering); rainwater collected off clean roofs is often the safest source (see later B06 water chapter, s17).

## 9. Procedure: planning a hot day (standard conditions)
1. At dawn, and again at midday, measure T and Tw (5.1) or use the damp-cloth rule. Write both in the log (s11).
2. Using Table 1 and s7.3, classify: Tw 27 or less = work; 27–29 = light work with rest; above 29 = rest in shade.
3. Move heavy tasks (felling, carrying, digging) to the first two hours after dawn and the last two before dusk; use the middle of the day for shaded, light work, repairs, food preparation, rest.
4. Work in pairs; each watches the other for the signs in s12.
5. Every hour: drink, shade for at least 10 minutes (planning rule, ASSUMED) when Tw is 27–29; longer when higher.
6. After work cool the body: shade, air, wet skin and fan; do not leave a hot person in a closed hut.
7. Record water consumed per person. A person who has passed no urine for 8 hours, or whose urine is dark and scanty, is short of water (general health rule, UNVERIFIED here).

## 10. Environmental limits and what the chapter does not cover
Valid only near sea level; cloud forest at altitude needs recalculation. Tables assume still shade temperatures, not sun-exposed surfaces. A person in direct sun feels a higher heat load than Tw describes; stay in shade. Intense rain, wind and cloud change T and RH within minutes; remeasure. Small children and the elderly: not covered by the study cited; assume lower tolerance.

## 11. Measurements and log form (print and write on paper)
Date | Time | T (°C) | Wet bulb or Tw (°C) | Class (work / light + rest / rest) | Water per person (L) | Signs seen | Initials
Use one page per week. Totals: litres of water used per person per day; hours worked in each class.

## 12. Inspection, tests, failure modes and stop rules
Heat illness warning signs (general knowledge; specialist review needed): heavy sweating with weakness, headache, nausea, dizziness, cramps → stop, shade, cool, drink small amounts regularly. **Danger signs: confusion, slurred speech, fainting, hot flushed skin without sweat, seizure → emergency; cool the body at once (move to shade, remove excess clothing, wet skin and fan, cool water over the body, ice or cold packs at neck, armpits and groin if available), give cool drink only if fully awake and able to swallow, and treat as life-threatening (A03 and A01 first aid).** Do not wait for confirmation. Failure modes: continuing to work because the air "does not feel that hot"; relying on air temperature alone; working in direct sun in dark, heavy clothing; wearing waterproofs in dry heat (they trap sweat; use only in rain).
Tests of the method: compare the day's Tw log with the number of heat-illness signs seen; if signs appear at Tw you classed as "work", move your limit down by 1 °C. This is a feedback rule, UNTESTED.

## 13. Troubleshooting
- Wet bulb reads the same as dry bulb: wick dry or air still; rewet and sling.
- Wet bulb reads far below dry in a rainforest: fan too strong over a dry wick, water too cold, or thermometers disagree; recheck against s5.1.
- Everyone tired by noon despite Tw below 27: poor sleep (s6), dehydration (s8), or illness (A03); treat those first.
- Clothes stay wet: expected in saturated air; keep a dry set for sleeping, and a wet set for work, rotate.

## 14. Maintenance
Keep the wick clean (boil or change weekly); keep thermometers dry in a padded case; recheck against each other monthly; keep the water jar clean (algae and slime).

## 15. Resource use
Water 4–8 L per person per day for a hot working day, more if the work is heavy (ASSUMED). Fuel for boiling: A01 fire and boiling chapter figures. Labour: a measurement takes about 5 minutes twice a day.

## 16. Risks
Heat illness; drinking untreated water; low sodium from plain-water overdrinking; insect and animal hazards when sleeping on the ground; heat-stress shortfalls among those not covered by the cited study. Everyone mixing and giving oral fluids to a sick person should follow A03.

## 17. Cross-references and proposed later B06 chapters (proposal only, not approved)
Proposed: water supply and rain catchment in perpetually wet forest; rainforest shelter and elevated structures; food: forest foods, safe sago and cassava preparation (cassava/bitter tuber detoxification is a hazard needing specialist review); clearing and cultivating forest soils, shifting cultivation and soil recovery; fungal and rot control for tools, timber, food stores; insects and disease (malaria, other vectors) protection and treatment; river and boat travel; timber, bamboo and rattan working; flood and landslide risk; fire in a wet forest.

## 18. Sources and verification status
[S1] Stull R., "Wet-Bulb Temperature from Relative Humidity and Air Temperature", J. Appl. Meteor. Climatol. 50(11):2267–2269 (2011), DOI 10.1175/JAMC-D-11-0143.1. Abstract and formula excerpt seen on search results 2026-12-03; validity range RH 5–99%, −20 to 50 °C. Formula reproduced by script and matches the published worked example (13.7 °C). Full paper not read.
[S2] Vecellio D.J., Wolf S.T., Cottle R.M., Kenney W.L., J. Appl. Physiol. 132:340–345 (2022), PubMed 34913738. Abstract and excerpt seen 2026-12-03: mean critical Tw 30.55 ± 0.98 °C in 36–40 °C humid environments; 30–31 °C warm-humid, 25–28 °C hot-dry. Study subjects: young healthy adults at modest metabolic rates. Full paper not read.
[S3] NIOSH, Criteria for a Recommended Standard: Occupational Exposure to Heat and Hot Environments (2016), publication 2016-106: excerpts seen 2026-12-03 only (recommended alert limits for unacclimatised workers, exposure limits for acclimatised workers; AIHA sample values appear in an excerpt; the specific numbers were NOT verified and are not used in this chapter). Full document not read.
[S4] B04 Ch1 (dew point, Magnus constants), this repository; unverified there, carried forward.
Verification level: DRAFT; formula calculation-checked; physiological values source-excerpt level only; planning thresholds Tw 27/29, water rates and rest periods are this book's ASSUMED planning values, not source-verified. Specialist review (occupational heat physiology, tropical medicine) required before any use as policy. No field test, no print proof.
Open items: read full S2 and S3; verify latent heat figure; verify sweat rates and fluid-need ranges; test the wet-and-dry method in the field; validate Tw 27/29 thresholds; high-altitude correction; children, pregnancy, elderly; salt requirements.

## 19. Illustration
B06-F01 (development/illustrations/B06/B06-F01-wetbulb-work-bands.svg): fixed-axis chart of T vs RH with work bands, monochrome, labelled; drawn from Table 1 / script.

## 20. Honest summary of what this chapter is
A calculation-checked planning framework for heat and humidity in the rainforest, with a verified formula, one verified study abstract and stated assumptions. It is not a validated safety standard.
