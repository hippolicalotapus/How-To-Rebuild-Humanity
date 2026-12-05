# C08 Chapter 3: Heat illness: recognition, first aid and the community cooling room

Volume C08. Status: DRAFT, folded into the manuscript from `development/C08/C08-ch2-20261204T080000Z-heat-illness-recognition-and-community-cooling-room.md` (original kept unedited) by task T4 on 2026-12-05. Nothing was removed from the draft's text. The notes below were added; the draft's own verification labels (SOURCE-READ, SCRIPT-CHECKED, UNVERIFIED, ASSUMED) are unchanged.

**Safety page, read first.** The draft's own risk statement, repeated here:

Heat stroke is fatal if treatment is delayed (S1). Immersion of a seizing or unconscious person risks drowning: keep the head supported above water. Overcooling after the target; hypothermia in infants and the old; cold water or ice for people with heart disease needs clinician advice; misleading mouth or armpit readings. All need clinician review before use in training.

**Cross-references by volume and chapter.** A01 ch 7-8 (first aid, heat and cold); A03 ch 4 (rehydration); C08 ch 2 (first hour, day, week); C08 ch 4 (indoor heat and night flush, supplies the airflow formula used here); C08 ch 5 (water budget); C08 ch 12 (printable cards); C03 (loss of fans and cooling).

**Time ordering.** First hour: sections 8 and 9 (recognise, cool, call). First day: set up the cooling room (section 9) and log. First week: rota and occupancy (section 7.4). Long term: C08 ch 10.

**Calculation check.** `review/calc/C08_ch2_heat_illness_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly.

## Original draft header

Status: DRAFT, calc-checked, NOT clinician-reviewed. Builds on C08 Ch1 (indoor limits, airflow formula, heat carried by air) and A03 (hygiene and rehydration chapters). Medical content is limited to what the cited public-health source states; every treatment step needs specialist review before use as training.

## 1. Purpose
To let a household or a volunteer team (a) recognise heat illness early, (b) start cooling a person with only water, cloth, shade and air, (c) judge when air and humidity make evaporative cooling fail, and (d) size and run a shaded or ventilated "cooling room" so that it does not become hotter than the street. Heat stroke is a medical emergency that is fatal if cooling is delayed; this chapter is first-response guidance, not a substitute for a clinician.

## 2. Principles
1. The body must lose its own heat (about 105 W at rest, section 7.2) to the surroundings by radiation, convection (only if air is cooler than skin) and sweat evaporation. When air is as hot as skin (about 35 °C) only evaporation works; when humidity is high, evaporation fails.
2. Wet-bulb temperature is the single number that combines heat and humidity for evaporation: it is the lowest temperature reached by evaporating water into that air. A high wet-bulb temperature means sweat cannot do its job (Table 1).
3. For heat stroke, cooling must start at once and not wait for help (CDC/NIOSH, source S1).
4. A cooling room is limited by the heat the people in it produce (section 7.4), not just by the heat from outside.
5. Fans move air; they do not remove heat unless the air is cooler than skin or sweat can evaporate. CDC/NIOSH advises wet sheet plus vigorous fanning "if the humidity is low" (S2).

## 3. Prerequisites
Reading of C08 Ch1 sections 7.2 (heat carried by air) and 9 (indoor action levels). Ability to read a thermometer and a hygrometer or to make the paper wet-bulb reading in section 6. Basic first aid; a person who can stay with the patient continuously.

## 4. Materials, inputs and assumptions
Water (cool or cold), cloths or sheets, shade, a tub or large container, ice if available, a way to move air (hand fans, cardboard, windows), drinking vessels, a thermometer (air), paper logs. Assumed values (not measured): metabolic heat of a person, 1 met = 58.2 W/m², body surface 1.8 m² (about 105 W resting); latent heat of evaporation 2.43 MJ/kg at about 30 °C; specific heat of body tissue 3.47 kJ/kg·K; seated person in a room 105 W; 3.5 m² floor area per person (recalled from humanitarian shelter guidance, UNVERIFIED).

## 5. Condition tiers
- Standard: a clinic or ambulance can be reached; a thermometer, water and some ice exist. Start first aid, call, keep cooling.
- Resource-constrained: no ambulance in under 30 minutes or no ice; use water and air; one person assigned to the patient.
- Emergency: no medical help, power or ice; evaporative and shade methods only; wet-bulb above 30 °C means expect failure of passive methods (section 7.1).
- Last resort: no water spare; move the person to the coolest, shadiest, lowest-level place, remove clothing, wet with whatever is available, accept that cooling may fail, and record times for later help.

## 6. Tools and how to make them
- Wet-bulb reading with paper-only tools (resource-constrained): take two identical thermometers. Wrap the bulb of one in a clean wet cotton wick, its tail in a cup of water; whirl or fan it for about 3 minutes at 3 m/s or more until it stops falling (sling psychrometer principle). The reading is the wet-bulb temperature. Unverified for accuracy in this text; compare with Table 1 when RH is known.
- Cooling tub: any waterproof container long enough to sit in (about 150 L). Plastic sheeting over a pit or a stock trough works. Water drawn from the coolest source; add ice or very cold well water if available.
- Wet sheet and fan: cotton sheet, bucket, hand fan or a piece of rigid board waved.
- Hand-held panel fan: a 40 × 40 cm piece of thin board or woven mat; no purchase needed.
- Paper cooling-room log (section 11).

## 7. Calculations with worked examples (reproduced by review/calc/C08_ch2_heat_illness_calc.py)

### 7.1 Wet-bulb temperature from air temperature and relative humidity
Formula (Stull 2011 empirical fit, valid RH 5–99% and air −20 to 50 °C, stated error −1 to +0.65 °C, S3):
Tw = T·atan[0.151977·(RH+8.313659)^½] + atan(T+RH) − atan(RH−1.676331) + 0.00391838·RH^1.5·atan(0.023101·RH) − 4.686035, with T in °C and RH in percent, angles in radians.
Coefficients were written from recollection, not copied from the paper (UNVERIFIED against the paper); they were cross-checked against an independent psychrometric calculation (Magnus vapour pressure, psychrometer constant 0.000662·P per K, sea level): the worst disagreement across Table 1 was 0.98 K, and the fit reproduces the commonly quoted value 13.7 °C at 20 °C and 50% RH.
Worked example: air 40 °C, RH 40%. Script gives Tw = 28.6 °C (psychrometric check 27.9 °C). Table 1 row 40, column 40.

Table 1. Wet-bulb temperature in °C (Stull fit; every entry from the script). Rows air temperature, columns relative humidity.
| Air °C | 20% | 30% | 40% | 50% | 60% | 70% | 80% | 90% |
|---|---|---|---|---|---|---|---|---|
| 30 | 15.9 | 18.4 | 20.4 | 22.3 | 24.0 | 25.6 | 27.1 | 28.6 |
| 32 | 17.3 | 19.9 | 22.1 | 24.0 | 25.8 | 27.5 | 29.0 | 30.6 |
| 34 | 18.6 | 21.4 | 23.7 | 25.7 | 27.6 | 29.3 | 31.0 | 32.6 |
| 36 | 20.0 | 22.9 | 25.3 | 27.5 | 29.4 | 31.2 | 32.9 | 34.5 |
| 38 | 21.3 | 24.4 | 27.0 | 29.2 | 31.2 | 33.0 | 34.8 | 36.5 |
| 40 | 22.7 | 25.9 | 28.6 | 30.9 | 33.0 | 34.9 | 36.7 | 38.5 |
| 42 | 24.1 | 27.4 | 30.2 | 32.6 | 34.8 | 36.8 | 38.7 | 40.4 |
| 44 | 25.4 | 28.9 | 31.8 | 34.3 | 36.6 | 38.6 | 40.6 | 42.4 |
| 46 | 26.8 | 30.4 | 33.5 | 36.1 | 38.4 | 40.5 | 42.5 | 44.4 |
| 48 | 28.1 | 32.0 | 35.1 | 37.8 | 40.2 | 42.4 | 44.4 | 46.3 |
| 50 | 29.5 | 33.5 | 36.7 | 39.5 | 42.0 | 44.2 | 46.3 | 48.3 |

How to use Table 1: find the air temperature row, move to the nearest RH column, read the wet-bulb. Compare with Table 2.

Table 2. Wet-bulb thresholds from one study (S4; young healthy adults, laboratory ramp tests at rest or light activity; NOT applicable to the old, the sick, infants, or people working).
| Condition in the study | Mean critical wet-bulb °C |
|---|---|
| Humid, air 36–40 °C | 30.55 (±0.98) |
| Dry, vapour pressure 12 mmHg | 25.75 (±0.48) |
| Dry, vapour pressure 16 mmHg | 27.12 (±0.54) |
| Dry, vapour pressure 20 mmHg | 27.82 (±0.71) |
The study found no subject reached 35 °C, and that the limit varies with humidity (S4). For more vulnerable people the safe wet-bulb value is lower and is UNKNOWN to this text. Planning rule used here: treat wet-bulb above 28 °C as dangerous for the vulnerable and above 30 °C as dangerous for everyone; this is an ASSUMED rule, not a published limit.
Figure F02 (development/illustrations/C08/C08-F02-wet-bulb-vs-air-temperature.svg) plots wet-bulb against air temperature for RH 20, 40, 60 and 80% with the 30.6 °C and 35 °C lines.

### 7.2 Heat the body must lose and the sweat needed
Formula: Q = met × 58.2 W/m² × 1.8 m²; sweat to evaporate m = Q × 3600 / Lv (kg/h), Lv = 2.43×10⁶ J/kg.
Worked example (rest, 1 met): Q = 58.2 × 1.8 = 104.8 W; m = 104.8 × 3600 / 2.43×10⁶ = 0.155 kg/h ≈ 0.16 L/h. Light walking (2 met): 210 W, 0.31 L/h; moderate work (3 met): 314 W, 0.47 L/h. These are the evaporation needed if radiation and convection give nothing, which is the case when air is at or above skin temperature. Sweat that drips off is wasted: only evaporated sweat cools.

### 7.3 Cooling a heat-stroke patient: energy and bath capacity
Energy to lower body temperature: E = m c ΔT. 70 kg × 3470 J/kg·K × 1 K = 243 kJ per °C (486 kJ for 2 K, 729 kJ for 3 K).
Heat-removal power for a cooling rate: P = m c × rate / 60 (rate in K/min). 0.05 K/min = 202 W; 0.10 = 405 W; 0.15 = 607 W; 0.20 = 810 W. These are implied powers; the cooling rates achieved by each method are NOT given by the sources read and are UNVERIFIED here. Compare: resting heat production is 105 W, so a method removing less than that cannot lower body temperature.
Bath capacity: 150 L warmed from 10 to 15 °C absorbs 150 × 4186 × 5 = 3140 kJ. A body cooling from 41 to 38 °C releases 729 kJ, warming the bath by 729 000 / (150 × 4186) = 1.16 K. Ice to absorb the same heat (melting 334 kJ/kg plus warming the melt to 10 °C, 41.9 kJ/kg): 729 / 376 = 1.94 kg. A tub of cold water therefore has ample capacity; what limits cooling is keeping cold water moving against the skin.
Stop point from the source read: continue cooling until body temperature reaches 101–102 °F (38.3–38.9 °C), then remove from the water to avoid overcooling (S2). Body temperature in heat stroke should be taken by a core method (rectal); mouth and armpit readings are unreliable. This last statement is general knowledge, UNVERIFIED here; clinician to confirm.

### 7.4 How many people a cooling room can hold
Heat from people Q = N × 105 W (seated, assumed). Air needed to carry it off: V = Q / (ρ c ΔT), ρ = 1.2 kg/m³, c = 1005 J/kg·K, ΔT = indoor minus supply air temperature (K); ACH = V × 3600 / room volume.
Worked example: N = 20, ΔT = 3 K: Q = 2100 W; V = 2100 / (1.2 × 1005 × 3) = 0.580 m³/s = 2090 m³/h; room 6 × 5 × 2.8 = 84 m³ gives 24.9 ACH. That is far above what windows give, so crowds overheat a room.
Table 3. Airflow needed (m³/h, with air changes per hour in an 84 m³ room) if supply air is ΔT cooler than the room.
| People | Heat W | ΔT 2 K | ΔT 3 K |
|---|---|---|---|
| 5 | 525 | 784 (9.3 ACH) | 522 (6.2 ACH) |
| 10 | 1050 | 1567 (18.7) | 1045 (12.4) |
| 20 | 2100 | 3134 (37.3) | 2090 (24.9) |
| 30 | 3150 | 4701 (56.0) | 3134 (37.3) |
Consequences: (1) supply air must be cooler than the room: use night air, a cellar, or a shaded passage; (2) if supply air is NOT cooler, ventilation adds heat and a heavy, shaded, mostly closed room is better; (3) a sealed room with effective heat capacity assumed 5000 kJ/K warms 2100 × 3600 / 5×10⁶ = 1.51 K/h with 20 people (the 5000 kJ/K is ASSUMED); air alone would warm 1.2 K/min, so thermal mass is what saves the room and limits the stay time; (4) breath and wet cloth raise humidity, so log wet-bulb.
Occupancy rule: take the smaller of floor area / 3.5 m² (20 m² → 5, 30 m² → 8, 60 m² → 17 people) and the number your airflow supports in Table 3. Rotate people; vulnerable groups first.

## 8. Steps (standard conditions)
A. Recognise (S1). Heat stroke: confusion, slurred speech or other altered mental state, loss of consciousness, hot dry skin or heavy sweating, seizures, very high body temperature. Heat exhaustion: headache, nausea, dizziness, weakness, irritability, thirst, heavy sweating, raised body temperature, less urine. Heat cramps: muscle pain or spasm in abdomen, arms or legs. Heat rash: red clusters of pimples or small blisters on neck, upper chest, groin, under breasts, elbow creases.
B. Heat stroke: call emergency help; stay with the person; move to cool shade; remove outer clothing; cool at once: cold water or ice bath if possible, wet the skin, cold wet cloths, soak clothing with cool water, circulate air, cold wet cloths or ice at head, neck, armpits, groin (S1). Wrap in a cool wet sheet and fan vigorously only if humidity is low (S2). Continue until help arrives or the 7.3 stop point is reached.
C. Heat exhaustion: move out of the heat; offer cool liquids in frequent sips; remove unnecessary clothing including shoes and socks; cold compresses, or wash head, face and neck with cold water; take to a clinic for evaluation; if none, seek emergency help (S1).
D. Heat cramps: water, and every 15–20 minutes a snack or drink replacing carbohydrate and electrolytes; avoid salt tablets; get medical help for heart problems, a low-sodium diet, or cramps not easing within 1 hour (S1).
E. Heat rash: cooler, less humid place; keep dry; powder for comfort; no ointments or creams (S1).
F. Give nothing by mouth to an unconscious person or one who cannot swallow (general first-aid rule, UNVERIFIED here).

## 9. Cooling room: set-up and operation
1. Choose the coolest, shaded, lowest-level room with the least west glass (Ch1 section 8). Wet sheets over windward openings help only in dry air and raise humidity.
2. Number a paper place card per person; assign a door monitor and a water monitor.
3. Triage by the person card (section 11): red = possible heat stroke, go to the cooling tub corner and call for help; amber = heat exhaustion signs; green = well.
4. Read temperature and humidity at start and hourly; get wet-bulb from Table 1; apply the Table 2 rule.
5. Limit occupancy per 7.4; flush with night air when outside air is below room temperature (Ch1 7.4).
6. Drinking water: plan at least 3 L per person per day (ASSUMED planning figure; a later chapter will replace it with a sourced value).

## 10. Steps under resource-constrained, emergency and last-resort conditions
- Resource-constrained (no ice, clinic far): tub of the coolest water, stirred; wet clothing; panel fanning; one person stays continuously; send a runner for help; log times.
- Emergency (no tub): lay the person in shade on the lowest floor, strip outer clothes, repeatedly wet skin and fan; works only if wet-bulb is well below about 30 °C; above it pour cool water over the body continuously.
- Last resort (almost no water): use water on head, neck, armpits and groin, give drink only to the conscious, move the group to the coolest place, accept higher risk, record everything for later help.

## 11. Measurements and paper log
Hourly room log: date, hour, outdoor °C, indoor °C, RH %, wet-bulb (Table 1), people present, water used (L), notes. Person card: number, age band, known conditions or medicines, signs seen (tick list from step A), time first seen, cooling started, body temperature and method, time help called, outcome. Both are ruled boxes on paper.

## 12. Inspection and tests
Before the season: check the tub for leaks; fill 150 L and time it; test the wick wet-bulb method on a day when RH is known and compare with Table 1; place sheets and fans; walk volunteers through the card. No test of this chapter by anyone other than the author has been done.

## 13. Failure modes
Cooling started late; head submerged; person cooled below target; wet sheet but no airflow; wet sheet in high humidity; room crowded beyond Table 3; ventilation bringing in hotter air; sweat dripping not evaporating; salt tablets given; person left alone; drink given to the unconscious.

## 14. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Room warmer than outside at night | too many people, closed | open for flushing, cut occupancy |
| Patient not cooling | water not cold or still, little skin contact | add cold water or ice, stir, wet and fan, call again |
| Wet-bulb above 30 °C | high humidity | immersion or pouring, not fanning; reduce activity; move low, shaded, ventilated |
| Rash worsens | creams, damp clothes kept on | dry, cool, no ointment |
| Cramps persist 1 h | needs medical help | clinic |

## 15. Maintenance
Dry and store sheets and wicks; scrub the tub; replace a thermometer if two disagree by more than 1 °C in the shade; renew place cards each season.

## 16. Resource use
Per event: a 150 L tub; about 2 kg ice per heat-stroke case in the 7.3 example; drinking water 3 L per person per day (assumed); labour one person per patient and one at the door.

## 17. Environmental limits
Table 2 shows limits fall as humidity rises; wet-bulb above about 30 °C defeats passive evaporative methods in young healthy adults at rest, and lower values apply to the vulnerable; at air above skin temperature (about 35 °C) convection adds heat.

## 18. Risks
Heat stroke is fatal if treatment is delayed (S1). Immersion of a seizing or unconscious person risks drowning: keep the head supported above water. Overcooling after the target; hypothermia in infants and the old; cold water or ice for people with heart disease needs clinician advice; misleading mouth or armpit readings. All need clinician review before use in training.

## Earlier draft's notes, kept for reference (the plan in PLAN.md governs)
C08 Ch1 sections 7.2, 7.4, 8, 9, 11; A03 (water hygiene and rehydration); proposed C08 Ch3 (water in extreme heat for people, animals and gardens). Specialist review needed for: body temperature measurement, rehydration specifics, children, pregnancy, medicines impairing heat loss, and the occupancy figures.

## 20. Sources and verification status
- [S1] CDC / NIOSH, "Heat-related illnesses", cdc.gov/niosh/heat-stress/about/illnesses.html, read 2026-12-04 through a page-summary tool; symptom lists and first-aid steps paraphrased, not copied verbatim.
- [S2] CDC NCEH, "Heat illness", cdc.gov/nceh/hsb/extreme/Heat_Illness/page492.html, read 2026-12-04 through a page-summary tool. Used for the 101–102 °F stop point and the wet-sheet-and-fan advice "if the humidity is low". Current status of this older page unconfirmed.
- [S3] Stull, R., "Wet-bulb temperature from relative humidity and air temperature", J. Appl. Meteor. Climatol., 2011 (DOI 10.1175/JAMC-D-11-0143.1). The paper and its coefficients were NOT read; validity range and error quoted from the NCL documentation page (ncl.ucar.edu), read 2026-12-04. Coefficients recalled and cross-checked numerically (7.1).
- [S4] Vecellio, Wolf, Cottle, Kenney, "Evaluating the 35 °C wet-bulb temperature adaptability threshold for young, healthy subjects (PSU HEAT Project)", J. Appl. Physiol., 2022 (online Dec 2021), PMC8799385, read 2026-12-04 via a page-summary tool; Table 2 values from that summary.
- UNVERIFIED or ASSUMED: all inputs in section 4; psychrometer constant; 3.5 m² per person; 3 L per person per day; core-temperature and no-drink statements; wick wet-bulb method and timing; 28/30 °C planning rule.
- Verification level: arithmetic reproduced by review/calc/C08_ch2_heat_illness_calc.py (output file alongside) and hand-checked in part (58.2×1.8=104.8; 104.8×3600/2.43e6=0.155; 70×3470=242.9 kJ; 2100/(1.2×1005×3)=0.580 m³/s). No independent re-run, no clinician review, no field test, no print proof. Figure F02 rendered once in Chromium; two labels touch lines (fix before print).

## Section finder (quick reference)
| Section | Topic |
|---|---|
| 1 | Purpose |
| 2 | Principles |
| 3 | Prerequisites |
| 4 | Materials, inputs and assumptions |
| 5 | Condition tiers |
| 6 | Tools and how to make them |
| 7 | Calculations with worked examples (reproduced by review/calc/C08_ch2_heat_illness_calc.py) |
| 8 | Steps (standard conditions) |
| 9 | Cooling room: set-up and operation |
| 10 | Steps under resource-constrained, emergency and last-resort conditions |
| 11 | Measurements and paper log |
| 12 | Inspection and tests |
| 13 | Failure modes |
| 14 | Troubleshooting |
| 15 | Maintenance |
| 16 | Resource use |
| 17 | Environmental limits |
| 18 | Risks |
| 20 | Sources and verification status |

## Figure list for this chapter
1. Wet-bulb against air temperature for four humidities (exists: figures/C08-F02-wet-bulb-vs-air-temperature.svg; two labels touch lines, fix before print)
2. Heat-illness decision chart: cramps, exhaustion, stroke (to draw)
3. Cooling tub and wet-sheet-and-fan set-up (to draw)
4. Cooling room floor plan with door monitor, water point and red corner (to draw)
5. Person card and hourly room log (to draw)

## T4 verification note
Folded, not rewritten: the arithmetic and sources are those of the original draft. `review/calc/C08_ch2_heat_illness_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly. No new web lookups were made for this chapter. No specialist has reviewed it. Items the draft marks UNVERIFIED or ASSUMED stay so.
