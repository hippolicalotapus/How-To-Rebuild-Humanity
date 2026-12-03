# B09 Ch2 — Mountain weather: reading the sky, cloud base, foehn, wind, wind chill and lightning without instruments you cannot make

Additive draft, UTC 2026-12-03. Volume B09 (Mountains and high-altitude environments). Status: DRAFT. Numbers in tables and worked examples were produced by review/calc/B09_weather_calc.py; figure B09-F02 by review/calc/B09_make_figure2.py. Facts taken from sources are marked with where they were read (s19); everything else is marked UNVERIFIED. This is a planning aid for a community, not a forecast service and not a substitute for local knowledge.
Cross-references: B09 Ch1 (pressure, lapse rate, altitude, hypsometer); A04 (thermometer, notebook, measurement records); A07 (units); A01 (shelter and fire); A03 (rehydration, warming the cold patient); B01 Ch1 and B02 (winter-side companions); B04 Ch1 (high-country water); B05 (terraces, runoff). Later B09 chapters (snow and avalanche, shelter, first aid) are proposed in the register and not yet written.

## 1. Purpose
Weather in mountains changes faster, and is more dangerous, than weather in the plain: a ridge turns a wind into a gale, a slope turns a shower into a flood, an afternoon cloud becomes a thunderstorm in an hour. A community living or travelling in mountain country needs five things it can do with paper, a thermometer and eyes: (1) estimate how high cloud will form and whether air crossing a ridge will warm or cool a valley; (2) judge wind force on shelters and people; (3) judge how cold the wind makes exposed skin; (4) judge distance and time-to-arrival of a thunderstorm and decide when to be under cover; (5) keep a weather log that turns a season of observation into a local forecast rule. Each is given as a formula, a worked example and a table.

## 2. Principles
1. **Rising air cools, sinking air warms, by about 9.8 °C per 1000 m when no cloud is forming** (dry adiabatic lapse rate, Γd = g/cp). Script check: 9.80665/1004 = 9.77 K/km; published value 9.8 K/km (Wikipedia "Lapse rate" and the AAE Virtual Lab page at PolyU, both read 2026-12-03). The 6.5 K/km of Ch1 is a different thing: the average temperature of still air at different heights. The 9.8 K/km applies to a parcel of air being pushed up or down a slope.
2. **Once the air is cool enough to form cloud, it cools more slowly when lifted** because condensing water releases heat. The moist (saturated) lapse rate is not constant; it varies strongly with temperature (Wikipedia, read) and is roughly 4 to 9 K/km in the mountain air of this chapter. The 5 K/km used in the examples is an ASSUMPTION; its effect is shown by sensitivity (s7.2).
3. **The dew point falls slowly in rising air, about 2 K/km** (Wikipedia "Lapse rate", read). Air at temperature T and dew point Td therefore reaches saturation, and cloud forms, when it has been lifted until T meets Td: the gap closes at 9.8 − 2 ≈ 8 K/km, or 125 m per K of gap. The pilot's rule "cloud base ≈ 125 m × (T − Td)" is confirmed by two sites read (Wingman, Firgelli). Script: 1000/(9.8 − 1.8) = 125.0 m per K; with 2.0 K/km, 128 m per K.
4. **Air forced over a ridge that loses water as rain or snow on the way up comes down warmer and drier than it went up** (foehn / chinook effect). It is why one side of a range is wet and cold and the other dry and sometimes warm and windy (worked example, s7.2, figure B09-F02).
5. **Wind exerts a pressure proportional to the square of its speed**: q = ½ρV². Doubling the wind quadruples the load on a wall. Thin air carries less force at the same wind speed (ρ at 3000 m is 74% of sea level), but wind speed usually increases with height and across ridges, and is accelerated through gaps.
6. **Wind chill is how fast bare skin loses heat, not a temperature.** An object cools only to the air temperature, never below it; frostbite needs the actual air temperature at or below freezing (NWS "Understanding Wind Chill", read 2026-12-03). The NWS index assumes no sun; bright sunshine may raise the effective value by about 10–18 °F, i.e. roughly 6–10 K (NWS, read; the K conversion is arithmetic).
7. **Lightning is the largest, fastest weather killer in the mountains, and the only protection is distance and cover.** Thunder can be heard only about 10 miles (16 km) from the strike (NWS "Understanding Lightning: Thunder", read 2026-12-03); if you can hear thunder, you are within striking distance (NWS, same page).
8. **A local log beats a borrowed rule.** Section 11 gives a paper log designed so that after one season the community can write its own rules ("when the wind turns to X and pressure falls, rain within Y hours").

## 3. Prerequisites
Ch1 (altitude and lapse). A04 (reading a thermometer, recording to 0.5 °C). Arithmetic with squares and square roots, a table, or a slide rule if the community has one. A watch or a counted-pulse method (count "one thousand one …"; a counted second is accurate to roughly 10–20% — UNVERIFIED personal accuracy; calibrate against a clock or a pendulum of known length when one exists).

## 4. Materials and conditions
- **Standard**: two thermometers (dry bulb, and a "wet bulb": a thermometer whose bulb is wrapped in a clean wet wick and swung or fanned), a wind-vane and a cup or flag, a rain pot with a ruler, a notebook, this chapter's tables, a clock.
- **Resource-constrained**: one thermometer; dew-point estimated from the dew-point rule (s5.2); wind estimated from the observation scale (s5.3); rain by a straight-sided can and a stick; sky by eye.
- **Emergency**: no instruments. Observation rules of s12 only: cloud building tall before noon; wind change; sound of thunder; temperature drop; people's shivering. Take cover early.
- **Last resort**: trapped on an exposed ridge with lightning near: leave the ridge and the summit by the fastest safe way down; get away from isolated tall objects, open water and wet gullies; if on a slope a boulder field below the crest is safer than the crest; there is no genuinely safe place outdoors (see s14). Do not present any posture as safe: the guidance of the US authorities is that a fully enclosed building or a hard-topped vehicle is the safe place, and that outdoors nothing is (UNVERIFIED in this run; the NWS lightning-safety page on shelter was not fetched — this statement is from recall and must be checked against a current source before print).

## 5. Tools and how to make them
**5.1 Thermometer pair and the wet-bulb method.** A wet-bulb thermometer, whose bulb is kept wet with clean water and ventilated, reads lower than the dry bulb; the greater the gap the drier the air. Make the wick from clean cotton cloth; fan or swing the thermometer for about a minute (a whirling sling is traditional, UNVERIFIED in detail here). Converting dry and wet readings to a dew point needs a psychrometric table that this chapter does NOT supply and was not verified; if the community has none, use the dew-point rule (5.2).
**5.2 Dew point without tables (resource-constrained).** At dawn, on a still clear night, the lowest temperature reached is roughly the dew point of the air before the night (a standard field idea, UNVERIFIED for your range): if dew or frost forms on a cold metal or glass object, its temperature at that moment is a measure of the dew point. A cold-water test: add a little ice or snow to a polished metal cup of water; the temperature at which the outside just clouds with condensation is the dew point (UNVERIFIED reading accuracy ±1–2 K).
**5.3 Wind observation scale (no anemometer).** The table below is a field estimate using what you can see; the m/s values are plausible planning values and are UNVERIFIED against the Beaufort standard (which this run did not read); treat as ± one class.

| Class | Effect you see | Approx. speed (UNVERIFIED) |
|---|---|---|
| Calm | Smoke rises straight | < 1 m/s |
| Light | Smoke leans, leaves rustle | 2–5 m/s |
| Moderate | Dust and small branches move | 5–8 m/s |
| Fresh | Small trees sway, walking into it is a task | 8–11 m/s |
| Strong | Large branches move, tent poles hum, loose cloth tears | 11–17 m/s |
| Gale | Walking is difficult, twigs break | 17–24 m/s |
| Storm | Not possible to stand upright in gusts | > 24 m/s |

**5.4 Rain pot.** A straight-sided open can with a ruler: depth in mm is rainfall in mm (1 mm = 1 L per m²). Keep it clear of shelter and in the open; a wire cross prevents birds.
**5.5 Weather log (paper form)** — s11.

## 6. Substitution rule
No step ends at "get a barometer or anemometer". Substitutes: pressure from Ch1's boiling-point method (a drop of about 1 K in boiling point corresponds to about 3 kPa — UNVERIFIED; check against Table 1 of Ch1: between 2000 m and 3000 m, 79.5→70.1 kPa is 9.4 kPa for 3.3 K, so 2.85 kPa per K) or a sealed diaphragm instrument if one can be made; wind by the table in 5.3; dew point by 5.2; lightning distance by counting seconds (s7.4); everything else by the observation rules of s12 and the local log.

## 7. Calculations with worked examples
Units: temperature °C (K for differences), height m, speed m/s unless stated.

**7.1 Cloud base (lifting condensation level).** h_cloud = 125 × (T − Td), metres above the place where T and Td are measured.
*Worked example 1.* A valley floor at 14 °C with dew point 6 °C: gap 8 K, so cloud forms about 125 × 8 = 1000 m above the valley floor. If the valley is at 1400 m, a cloud base near 2400 m. A mountain whose crest is below 2400 m will be clear; one above it will be capped (script, EX1).
*Limits.* Works for air lifted by wind or by sun-heated slopes; it is an estimate (±100 m on a good day, UNVERIFIED for mountain air). For a day when the gap is 15 K the cloud base is nearly 1900 m above you: tall, late storms need that much heat; early tall clouds mean a small gap, moist air and a short fuse.

**7.2 Foehn warming (worked example).** Air at 1000 m on the windward side: T = 20 °C, Td = 10 °C. Crest at 3000 m. Assumed moist lapse 5 K/km. (Figure B09-F02.)
Step 1: cloud base = 125 × 10 = 1250 m above start, so at 2250 m. Temperature there: 20 − 9.8 × 1.25 = 7.75 °C.
Step 2: above cloud base, cool at 5 K/km for the remaining 3000 − 2250 = 750 m: 7.75 − 5 × 0.75 = 4.0 °C at the crest.
Step 3: sink on the lee side as dry air (water left as precipitation): warm at 9.8 K/km over the 3000 − 1000 = 2000 m: 4.0 + 9.8 × 2 = 23.6 °C at 1000 m on the lee side.
Result: 23.6 °C versus the 20.0 °C the air started with, a warming of 3.6 K. Sensitivity (script): with moist lapse 4, 6, 9 K/km the lee temperature is 24.4, 22.9, 20.6 °C. Planning use: a warm, dry, gusty wind coming down a lee slope after cloud and rain on the other side. It melts snow quickly (avalanche and flood risk — Ch3, proposed) and dries fuel, increasing fire risk (B09 fire-risk section, proposed; not verified here).
*Limits.* The result assumes all condensed water falls out on the windward side. If it does not, the lee gain is smaller.

**7.3 Wind chill.** NWS formula (read 2026-12-03): WC(°F) = 35.74 + 0.6215T − 35.75·V^0.16 + 0.4275·T·V^0.16, T in °F, V in mph; defined only for T ≤ 50 °F and V > 3 mph. Check: T = 0 °F and V = 15 mph gives −19.4 °F by script; NWS states −19 °F, and exposed skin can freeze in 30 minutes at that wind chill (NWS, read). A metric form from memory, WC = 13.12 + 0.6215T − 11.37·V^0.16 + 0.3965·T·V^0.16 (T in °C, V in km/h), was cross-checked: at −10 °C and 30 km/h both routes give −19.5 °C (script). Table 2 is the NWS formula converted to °C and km/h (script):

| Air °C \ wind km/h | 10 | 20 | 30 | 40 | 60 |
|---|---|---|---|---|---|
| 5 | 3 | 1 | 0 | −1 | −2 |
| 0 | −3 | −5 | −6 | −7 | −9 |
| −5 | −9 | −12 | −13 | −14 | −16 |
| −10 | −15 | −18 | −19 | −21 | −23 |
| −15 | −21 | −24 | −26 | −27 | −30 |
| −20 | −27 | −30 | −33 | −34 | −36 |
| −30 | −39 | −43 | −46 | −47 | −50 |

*Worked example.* Air −10 °C, wind 30 km/h: Table 2 gives −19 °C. A face exposed to this loses heat as if it were −19 °C in still air. A cloth over the face and no bare skin removes most of the exposure. The air temperature 10 °C below freezing means frostbite is possible; at +2 °C air and a −5 °C wind chill it is not, but hypothermia is (NWS, read).
*Limits.* Adults only (NWS tested adult subjects: be more cautious with children and the elderly); wind taken at 10 m height is converted by the formula to face height; no sun; wet clothing is not covered by the formula and makes things much worse (UNVERIFIED as a number).

**7.4 Thunder distance (flash-to-bang).** Distance (km) = seconds × c / 1000, where c = 331.3·√(1 + T/273.15) m/s (T in °C; ideal-gas formula from recall, UNVERIFIED against a standard text but it agrees with the linear 331.3 + 0.606 T: 343.2 vs 343.4 m/s at 20 °C). Script: c = 325.2, 331.3, 337.3, 343.2 m/s at −10, 0, 10, 20 °C, which is 3.08, 3.02, 2.96, 2.91 s per km. NWS rule (read): count seconds from flash to thunder and divide by 5 to get miles; 5 s per mile equals 3.11 s per km, so "divide by 3" for kilometres is accurate to about 5% (script).
*Worked example.* A flash, then thunder 12 s later, air at 0 °C: 12 × 331.3/1000 = 3.98 km. At 20 °C: 4.12 km. Either way "about 4 km" is what you write down. NWS says thunder is heard only up to about 10 miles; so a gap of 50 s or more (about 16 km) hears nothing at all.
*Time to arrival.* t (min) = distance / speed × 60. A storm 5 km off, moving at 30 km/h, reaches you in 5/30 × 60 = 10 min; at 10 km, 20 min; at 2 km, 4 min (script). Storm speeds are not known without a log (s11); 30 km/h is an example.
*Rule.* Go to cover when thunder is first heard; do not wait for a count. Stay in cover until at least 30 minutes after the last thunder (policy documents of sports and outdoor bodies, e.g. "Stay in safe shelter at least 30 minutes after you hear the last sound of thunder", found by search 2026-12-03; the NWS page read this run did not state the 30-minute rule, so it is a secondary-source figure, UNVERIFIED against NWS).

**7.5 Wind load.** q = ½ρV² (Pa); ρ = P/(R·T) with R = 287.053 J/(kg K) and the ISA of Ch1. Script densities: 1.225, 1.058, 0.909, 0.777 kg/m³ at 0, 1500, 3000, 4500 m. Table 3 (script):

| Altitude \ wind (m/s) | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|
| 0 m: q (Pa) | 61 | 138 | 245 | 383 | 551 |
| 3000 m: q (Pa) | 45 | 102 | 182 | 284 | 409 |
| 4500 m: q (Pa) | 39 | 87 | 155 | 243 | 350 |

*Worked example.* A flat wall of a shelter, 2 m², faces a 25 m/s wind at 3000 m. The force F = q·Cd·A = 284 × 1.2 × 2 = 682 N, about 70 kgf, spread over the wall. Cd = 1.2 is an ASSUMED shape factor for a flat plate (UNVERIFIED; real structures, roofs and corners see local suctions that are several times larger). A guy line must hold more than this with a margin the community decides after test loads (not specified here; no field test). Rule: same wind speed pulls 26% less at 3000 m than at sea level (ρ ratio 0.742); a 20 m/s sea-level wind has the same push as 23.2 m/s at 3000 m.
*Limits.* Only mean load; gusts are bigger; funnelling between peaks can double local speed (UNVERIFIED).

**7.6 Turnaround time.** t_leave = t_storm − t_descent − t_margin, t_descent = vertical height to a safe low point / measured descent rate. Measure your own descent rate with the log: the number below is an EXAMPLE only (300 m/h; descent rates vary widely with load, slope, track and fitness).
*Worked example.* Summit 800 m above the safe place; storm expected 14:00; margin 30 min. t_descent = 800/300 = 2.67 h = 160 min. Leave the summit by 14:00 − 160 − 30 min = 10:50. Late is late: the rule is turn round at the time, not at the summit.

## 8. Steps
**Standard conditions (a weather post at the settlement):** 1. Pick an open, level place away from walls and trees; mount the dry thermometer in shade 1.2–1.5 m above ground (ventilated; shield from sun and ground radiation — standard practice, not tested here). 2. Read at dawn, noon, dusk (and midnight if you can); record to 0.5 °C. 3. Estimate wind class (5.3) and direction; sky cover in eighths; cloud type and base; rain depth. 4. At noon compute cloud base (7.1) when you can estimate a dew point. 5. After each thunderstorm write the flash-to-bang counts and the time between first thunder and the storm reaching you. 6. After the season tabulate patterns (s11).
**Resource-constrained:** as 1–3 with one thermometer; skip 4–5 numbers, keep sky and wind notes; use a stick and the sun to give direction.
**Emergency:** apply s12: decide early, shelter early; no instruments.
**Last resort:** while pinned: insulate from the ground (pack, rope, dry vegetation), keep feet and hands dry, keep the head and neck covered; do not run uphill; start down at first sign of improvement and only on a route already known.

## 9. Measurements and sources of error
Thermometer in sun reads high: always shade and ventilate. Wind estimated by eye: ±1 class. Cloud base: the 125 m/K rule overestimates when the surface air is much drier than the air above. Pressure from boiling point: ±1 kPa = ±100 m (Ch1). Wind chill: adult face only. Seconds counted: ±10–20% (UNVERIFIED), which does not change safe decisions at 4 km but does at 400 m: at under 3 s treat as overhead.

## 10. Resource use
Paper, a notebook, a pencil, a thermometer and a clean wick. A weather post needs about 10 minutes three times a day and one person; a community of 200 can make a watch rota in a month at negligible cost. The expensive resource is trained attention, not material.

## 11. Inspection and tests; the weather log (paper form)
Columns, one row per observation: Date/time | Dry °C | Wet or dew-point °C | Cloud base (m, from 7.1) | Sky (eighths) | Wind class and direction | Rain mm since last | Pressure proxy (boiling point of water at the post, °C) | Remarks (thunder, first lightning time, shower start/finish).
Test of your rule: after 30 or more observations write down each rain event and the readings 6, 12 and 24 hours before it. Where three or more of the same changes (wind swing, rising cloud base, falling boil-point temperature of 0.3 K or more, rise of humidity) preceded rain on more than three-quarters of events you may adopt it as a local rule. The 0.3 K value and the three-quarters standard are PLANNING VALUES, not verified. Local rules must carry the date they were written and the number of events behind them.
Inspect the post monthly: thermometers read the same when both are placed in melting snow or ice-water (0 °C, within 0.5 K: A04 method) and in boiling water at known altitude (Ch1 Table 1).

## 12. Failure modes and troubleshooting (observations that mean shelter early)
- Tall puffy cloud building before noon, wind dropping then reversing, smell of rain, sudden cold gust: storm within an hour or two; start descent or move to cover.
- Thunder heard at all: cover now (7.4).
- Hair standing up, buzzing or crackling from metal, a blue glow: lightning imminent (UNVERIFIED from anecdote, not source-checked): leave the exposed place immediately, do not hold metal.
- Lee-slope warm gusty wind with snow on the ground: melt and avalanche risk (Ch3 proposed).
- Cloud on the crest forming and clearing alternately ("cap"): wind increasing at height.
- Instruments disagree: check wet bulb wick (dry, dirty wicks read high), shade, and both thermometers in melting ice.
- Log shows too few events to support a rule: keep the log; do not use the rule.

## 13. Maintenance
Wicks washed or replaced monthly; thermometers checked in ice-water monthly; notebooks kept dry and copied to a second book each year; weather post fenced from livestock.

## 14. Environmental limits and risks
**Lightning.** Not survivable by technique; the protection is cover and distance. Highest risk: ridge, summit, isolated tree, open water, metal fences and cables. Persons struck do not carry a charge and may need immediate resuscitation (UNVERIFIED in this run: recalled from first-aid texts; it must be checked against a current first-aid source before print; CPR training is outside this chapter). **Cold and wind:** see s7.3 and the cold-injury chapter (proposed). **Flood:** a shower upstream can bring a flood to a dry gully: do not camp in gullies and dry stream beds (Ch4 river crossing, proposed). **Snow loading and avalanche:** Ch3 (proposed). **Specialist review needed:** lightning protection of buildings (earthing and conductors), shelter design for wind, and any forecast service claims; none is specified here.

## 15. Resource use summary (standard / constrained / emergency / last resort)
Standard: weather post, two thermometers, log, three reads a day. Constrained: one thermometer, eye observations, log. Emergency: eye observations only, decide early. Last resort: protect, wait, descend when safe. In all four the main resource is people's time, not equipment.

## 16. Verification status
Verified in this run: the dry lapse rate (script 9.77; published 9.8), the dew-point fall (about 2 K/km, published), the 125 m/K rule (two sites and a derivation), the NWS wind-chill formula (page read) and its stated test case (script −19.4 vs NWS −19), NWS thunder-distance rule (5 s per mile, page read), NWS thunder audible range (about 10 miles, page read), frostbite/air-temperature statement (NWS page read). Checked arithmetically (script): every table and example. NOT verified: the saturated lapse rate used (assumed), sound-speed formula (recalled; agrees with a second formula to 0.2 m/s), the 30-minute rule (secondary source), the wind-observation speeds (class values), Cd = 1.2, the boil-point-per-pressure use, any local forecast rule, lightning first aid, lightning shelter advice (recalled), field tests, specialist review (meteorologist, structural engineer, first-aid trainer), paper-only walkthrough, print proof. No claim that any procedure is validated.

## 17. Proposed later B09 chapters (not approved)
Ch3 snow and avalanche terrain; Ch4 glaciers and river crossing; Ch5 high shelter and heat; Ch6 cold and altitude first aid; Ch7 slope farming and terraces; Ch8 water and meltwater; Ch9 slope building and landslide siting; Ch10 transport and signalling; Ch11 high grazing.

## 18. Cross-reference check
Ch1 s7 (ISA and lapse) is consistent with the 9.8 vs 6.5 K/km distinction made in s2. A04 and A07 are cited for measurement and units; their current development filenames were not re-checked this run. Ch3–Ch11 references are to proposed chapters only, not to files.

## 19. Sources (read 2026-12-03)
- National Weather Service, "Understanding Wind Chill", weather.gov/safety/cold-wind-chill-chart (formula, test case, ≤50 °F and >3 mph, adult testing, frostbite vs air temperature, sunshine effect).
- National Weather Service, "Understanding Lightning: Thunder", weather.gov/safety/lightning-science-thunder (5 s per mile; audible to about 10 miles; thunder within striking distance).
- Wikipedia, "Lapse rate" (dry 9.8 °C/km; moist rate varies strongly; dew point falls about 2 °C per 1000 m), read via search result text; PolyU AAE Virtual Lab "Rising Air & Clouds" (dry 9.76 K/km; 125 m per °C rule), search-result text only.
- Wingman and Firgelli cloud-base calculators (125 m per °C), search-result text only; a secondary rule, cross-checked by derivation in s2.
- A sports body lightning policy (30 minutes after last thunder), search-result text only; secondary.
Third-party pages are used only for the fact stated; none is reproduced.

## 20. Paper-only walkthrough (not yet performed)
To be done by a reader with this chapter printed: build the log sheet, compute 7.1–7.6 from the printed tables alone, and record what was unclear. Until then the chapter is a draft and no procedure is validated.
