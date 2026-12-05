# C08 Chapter 4: The long heat spell at home: shade, night flush and the aridity index

Volume C08. Status: DRAFT, folded into the manuscript from `development/C08/C08-ch1-20261204T040000Z-long-heat-spell-at-home-shade-night-flush-and-aridity-index.md` (original kept unedited) by task T4 on 2026-12-05. Nothing was removed from the draft's text. The notes below were added; the draft's own verification labels (SOURCE-READ, SCRIPT-CHECKED, UNVERIFIED, ASSUMED) are unchanged.

**Safety page, read first.** The draft's own risk statement, repeated here:

Heat stroke and dehydration (medical text required, clinician review), falls from roofs while building shade, fire from shade materials near fires, carbon monoxide and carbon dioxide in pits and sealed rooms, assault or theft through open windows, mosquitoes (disease), cutting hazards from tools. Do not present any improvised cooling as proven; the model and thresholds here are for planning and need local testing.

**Cross-references by volume and chapter.** A01 ch 4 (shelter and clothing), ch 6 (heating and carbon monoxide); A05 (energy and mechanics, fans); C08 ch 3 (heat illness); C08 ch 5 (water); B08 (desert and semi-arid) and B03 (prairie) for local climate; D04 (engineering).

**Time ordering.** First hour to first day: shade and airflow steps. First week: night-flush routine and logging. First year: the aridity index tells what land can still grow (C08 ch 6, ch 10).

**Calculation check.** `review/calc/C08_heat_house_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly.

## Original draft header

Additive draft, UTC 2026-12-04. Volume C08 (Extreme warming and desertification). Status: DRAFT. Arithmetic checked by script (review/calc/C08_heat_house_calc.py, output review/calc/C08_heat_house_calc.out.txt) and key lines by hand. Two sources were read as web pages on 2026-12-04 (section 20). No field test, no specialist review, no print proof. Every physical input marked ASSUMED is a planning value, not a measurement.

Cross-references: A01 shelter, water and cold-refuge chapters (development/core/A01-*, development/A01/) for the same heat-balance method run in reverse; B06 Ch1 (wet-bulb limits and work/water planning in humid heat), B08 Ch1 (water and heat budget of a working person in dry heat, solar-still limits), B03 Ch1 (Hargreaves reference evapotranspiration), B05 Ch1 (cisterns), A07 Ch1A (thermometer-independent timekeeping and mass), A06 Ch1 (beams, for shade frames).

Scope: this chapter covers (1) keeping a building bearable through many consecutive days of very high AIR TEMPERATURE with no mains power, and (2) a paper method to classify how dry your land is. It does not cover humid wet-bulb limits (B06), the water budget of a person at work (B08), heat illness treatment (needs clinician text), wildfire, crops, soil and grazing (later C08 chapters, section 19), or sea-level and flood effects (C09).

## 1. Purpose
In a long hot spell a house is a heat trap: the sun enters through glass, the roof soaks up heat, people and fires add more, and the walls release it all night. Deaths in heat waves concentrate among those who cannot leave an overheated home. This chapter lets a reader with a thermometer, a ruler and pencil (a) estimate how many watts of heat the sun, the walls and the occupants put in, (b) estimate how much heat an open window can take out and at what opening size, (c) choose among strategies (shut up, shade, ventilate at night only) on the basis of a worked comparison, (d) decide which room to use and when to move people, and (e) place their land on the aridity scale from a rain gauge and a PET estimate.

## 2. Principles
1. **Heat in must equal heat out, or the building warms.** Room temperature rises when gains (sun through glass, conduction through roof and walls, people, fires, lamps, hot air entering) exceed losses (cooler air leaving, conduction to a cooler outdoors, evaporation).
2. **Glass is the largest controllable gain.** Solar gain through a window is Q = A × SHGC × I, where A is glass area (m²), SHGC the fraction of sunlight admitted as heat (about 0.86 for bare clear single glazing, ASSUMED, not verified here) and I the solar power on the glass (W/m²). Shade placed OUTSIDE the glass stops heat before it enters; an inside curtain does much less (section 7).
3. **Only open a window when the outside air is cooler than the inside air.** Ventilation carries heat Q = ρ cp V̇ ΔT, with ρ ≈ 1.2 kg/m³, cp ≈ 1005 J/(kg·K), V̇ air flow (m³/s), ΔT = indoor minus outdoor (K). If ΔT is negative the window imports heat.
4. **Thick, heavy walls and floors store heat.** Stored heat is m c ΔT. A mass that is cooled at night starts the next day cooler; a mass that is never cooled becomes a radiator at night.
5. **Small openings placed high and low drive their own airflow.** Warm air leaves through the high opening and cooler air enters low (stack effect, section 7.3). The flow depends on the height between openings and the temperature difference, not on wind.
6. **Order of strategies matters more than any exact number.** The model in section 7.5 is crude; its ranking (shade plus night-only ventilation best, open-all-day worse than shut-and-shaded in the afternoon, unshaded worst) is the useful result.
7. **Temperature is not the only heat stressor.** High humidity changes limits sharply; use B06 for wet-bulb. The thresholds in section 9 are dry-bulb and come from guidance for older adults.
8. **Dryness is a ratio.** A place is dry because its potential evaporation far exceeds its rain, not because it is hot. The aridity index AI = P / PET (section 7.6) is the paper test.

## 3. Prerequisites
A01 water and shelter chapters; multiplication, division and square roots (a slide rule or the A07 tables are enough); a thermometer reading to 1 °C or better, or the A10 reference-card method for checking one; a rain gauge (any straight-sided cylinder with a ruler, section 6); a tape measure.

## 4. Materials, inputs and assumptions
| Item | Value | Basis |
|---|---|---|
| Air density ρ | 1.2 kg/m³ | standard value near 20 °C; about 3% lower at 35 °C, ignored |
| Air specific heat cp | 1005 J/(kg·K) | standard textbook value |
| g | 9.80665 m/s² | standard value |
| SHGC, bare clear single glass | 0.86 | ASSUMED, typical handbook value; unverified |
| Fraction of solar gain left after good OUTSIDE shade | 0.15 | ASSUMED planning value; unverified |
| Peak solar on a sunny east/west window | 400–700 W/m² | ASSUMED; depends on latitude, season and tilt |
| Discharge coefficient Cd for a window opening | 0.6 | ASSUMED, common textbook value; source page not opened |
| Person, seated or light activity | about 100 W (heat release) | ASSUMED textbook order of magnitude; unverified |
| Concrete, density and specific heat | 2300 kg/m³, 880 J/(kg·K) | ASSUMED; verify against A10 tables |
| Room used in the model | 20 m² floor, 2.6 m high, 52 m³ | worked example |
| Whole-room heat capacity (air, walls, floor, contents) | 8.0 MJ/K | ASSUMED lumped |
| Envelope conduction UA | 60 W/K | ASSUMED for a poorly insulated single room; unverified |
| Infiltration | 0.5 air changes per hour, 0.0072 m³/s | ASSUMED |
| UNEP aridity classes | AI < 0.05 hyper-arid; 0.05–0.20 arid; 0.20–0.50 semi-arid; 0.50–0.65 dry sub-humid | Wikipedia "Aridity index" quoting UNEP 1992, page read 2026-12-04; original UNEP report not seen |
| Indoor limits (older adults, 60+) | stay at or below 26 °C; 26–31 °C to be avoided especially overnight and over consecutive days; above 31 °C a critical threshold | Health Canada guidance page, read 2026-12-04; dry-bulb, humidity not considered by that guidance |

## 5. Condition tiers
- **Standard**: warning of days; you have shade cloth or boards, a sheet of reflective material, a good thermometer, water stored (A01, B05, B08).
- **Resource-constrained**: no purchased materials. Use branches, mats, wet sacking and earth. Shade windows and the roof from outside with whatever is at hand; ventilate at night only.
- **Emergency**: indoor temperature is already above 31 °C and rising. Move the most vulnerable (older adults, infants, anyone confused or with chronic illness) to the coolest place available (lowest floor, north or shaded room, basement, cave, cool public building); do not wait for a better plan.
- **Last resort**: no cooler place exists and indoor temperature stays above 31 °C. Stay still in the shade, wet the skin and clothing and fan (works only if air is dry enough; B06), drink as B08 section 6 sets out, and change the plan every two hours using the log of section 11. Specialist and clinician review is required before relying on any procedure here for ill people.

## 6. Tools and how to make them
- **Thermometer check (ice and boiling water)**: bring crushed ice and water to a slurry, stir; reading should be 0 °C within error. In boiling water the reading depends on altitude (A10 reference card). Write the offset on the thermometer label.
- **Maximum-minimum record without a special thermometer**: read at the same times each day (06:00, 15:00, 21:00 solar time) and log; this misses spikes but is enough for planning.
- **Shade frame**: poles or beams, a lashing or nail plan from A06, and a cover (reed mats, leafy branches, woven grass, light cloth, boards). The frame stands 20–30 cm off the glass or wall so air can pass between; shade touching glass conducts heat. Never cover a chimney, flue or vent used for a fire.
- **Rain gauge**: a straight-sided cylinder (can, pipe closed at one end) of any diameter; depth in mm = water depth measured with a ruler. A funnel is not needed. Place it clear of roofs, trees and walls by at least twice their height. Measure after each rain and empty it.
- **Wet bulb thermometer**: wrap the thermometer bulb in wet cloth, swing it in air (or fan it) until steady; B06 gives method and limits.
- **Window sill pad**: a table of window areas (section 11 form) measured with the tape.
- **Substitution rule**: no step in this chapter requires an electrical or manufactured part. Where a thermometer cannot be had, use the comfort ladder in section 9 and the clinician-sourced warning signs, and move sooner rather than later.

## 7. Calculations with worked examples (all numbers reproduced by review/calc/C08_heat_house_calc.py)

### 7.1 Sun through glass
Q = A × SHGC × I × f, f = 1 for bare glass, 0.15 for good outside shade (both ASSUMED).

Worked example: a west window of 4 m² on a bright afternoon with I = 700 W/m². Bare: Q = 4 × 0.86 × 700 = 2408 W (script W1). With outside shade (f = 0.15): 361 W. Hand check: 2408 × 0.15 = 361.2 W. A 2.4 kW sun gain is larger than the heat of twenty people at rest.

**Table 1. Solar gain through glass, W** (script W1)
| Glass area, m² | I = 400 W/m² bare | I = 400 shaded | I = 700 bare | I = 700 shaded |
|---|---|---|---|---|
| 1 | 344 | 52 | 602 | 90 |
| 2 | 688 | 103 | 1204 | 181 |
| 4 | 1376 | 206 | 2408 | 361 |

### 7.2 Heat carried by moving air
Q = ρ cp V̇ ΔT. Worked example: 0.3 m³/s (about 1080 m³/h, a strong cross-draught through two open windows) with the room 3 K warmer than the outside air removes 1.2 × 1005 × 0.3 × 3 = 1085 W (script W2; the script's check line prints 1085.4 W). For a 52 m³ room 0.3 m³/s is 20.8 air changes per hour.

**Table 2. Heat removed by ventilation, W** (script W2)
| V̇, m³/s \ ΔT, K | 1 | 3 | 5 | 10 |
|---|---|---|---|---|
| 0.05 | 60 | 181 | 302 | 603 |
| 0.1 | 121 | 362 | 603 | 1206 |
| 0.3 | 362 | 1085 | 1809 | 3618 |
| 0.5 | 603 | 1809 | 3015 | 6030 |

Reading it: at night with ΔT = 1 K even a strong draught removes only 362 W, but at ΔT = 5 K that same draught removes 1809 W. Night flushing works because the outdoors becomes several degrees cooler than the walls, not because the air moves.

### 7.3 Airflow through high and low openings (stack effect)
V̇ = Cd × A_eff × √(2 g H ΔT / T_i), with T_i the indoor temperature in kelvin (°C + 273.15), H the vertical distance between the centres of the lower inlet and upper outlet (m), ΔT the indoor-outdoor difference (K), and A_eff = 1/√(1/A_in² + 1/A_out²) for two openings of areas A_in and A_out (m²). For equal openings A_eff = A/√2. (This is the standard Bernoulli-based form; the formula was derived and checked by the author, and the source page was not opened. It is UNVERIFIED against a reference.)

Worked example: two openings of 0.5 m² each, H = 3 m, indoor 28 °C, outdoor 23 °C (ΔT = 5 K). A_eff = 0.5/√2 = 0.354 m². √(2 × 9.80665 × 3 × 5 / 301.15) = √0.9769 = 0.9884 m/s (hand check, script prints 0.9884). V̇ = 0.6 × 0.354 × 0.9884 = 0.21 m³/s (script W3). Heat removed at ΔT = 5 K is 1.2 × 1005 × 0.2097 × 5 = about 1264 W.

**Table 3. Stack-effect airflow, m³/s, Cd = 0.6, indoor 28 °C** (script W3)
| Area of each opening, m² | H = 2 m, ΔT = 2 K | H = 2, ΔT = 5 | H = 4, ΔT = 2 | H = 4, ΔT = 5 |
|---|---|---|---|---|
| 0.25 | 0.054 | 0.086 | 0.077 | 0.121 |
| 0.5 | 0.108 | 0.171 | 0.153 | 0.242 |
| 1.0 | 0.217 | 0.342 | 0.306 | 0.484 |

Limit: real flows are lower with insect screens, shutters, wind from the wrong side, or openings that are not far apart in height. Wind often dominates; open windows on opposite sides of the house when wind blows at night.

### 7.4 Stored heat in a heavy floor and how fast night air can remove it
Stored heat = m c ΔT. Worked example: a 20 m² concrete floor 0.10 m deep, ρ = 2300 kg/m³, m = 20 × 0.10 × 2300 = 4600 kg; c = 880 J/(kg·K); cooling by 2 K removes 4600 × 880 × 2 = 8.10 MJ = 2.25 kWh (script W4). At 1085 W of ventilation heat removal this takes at least 8.1×10⁶ / 1085 / 3600 = 2.07 h. This is a lower bound: only the surface layer couples quickly to the air, so real flushing takes longer and a thick floor is cooled mainly on the surface.

### 7.5 Comparing five strategies with a simple room model (illustrative)
Model: a 52 m³ room with lumped capacity 8.0 MJ/K, UA = 60 W/K, a 4 m² west window with SHGC 0.86, peak sun 700 W/m² between 06:00 and 20:00 (half-sine), internal gains 300 W from 18:00 to 08:00 and 150 W by day, infiltration 0.5 h⁻¹, outdoor air 30 ± 10 °C peaking at 16:00. Integrated for four days at one-minute steps; day 4 reported. The model treats the whole room and its mass as one temperature, so it OVERSTATES the benefit of night flushing and the absolute values (for example 48 °C closed and unshaded) should not be read as predictions of any real house.

**Table 4. Day 4 results** (script W6; model, not measurement)
| Strategy | Max indoor, °C | Min indoor, °C | Hours above 26 °C | Hours above 31 °C |
|---|---|---|---|---|
| A closed, no shade | 48.4 | 41.8 | 24.0 | 24.0 |
| B closed, shaded outside | 36.3 | 33.6 | 24.0 | 24.0 |
| C shaded outside, windows opened only when outside is more than 1 K cooler than inside | 30.2 | 24.0 | 14.7 | 0.0 |
| D windows open all day and night, no shade | 39.8 | 25.4 | 21.0 | 13.9 |
| E unshaded, open only when outside is cooler | 36.9 | 25.1 | 20.2 | 12.2 |

Figure C08-F01 plots the same day. Lessons that survive the crudeness: shade removes most of the afternoon gain (A to B: about 12 K lower peak); ventilating only when outdoors is cooler (B to C) is worth about 6 K more in peak and 10 K in the early-morning minimum; leaving windows open all day (D) beats nothing at night but imports heat in the afternoon (D's peak is 39.8 °C, almost the outdoor peak of 40 °C), and with the same night-only rule, adding shade lowers the peak from 36.9 to 30.2 °C (E to C), so shade and night flushing are both needed. In this model strategy C is the only one that keeps the room below the 31 °C critical line at all times; it still spends 14.7 h above 26 °C.

### 7.6 Aridity index, a paper test of how dry a place is
AI = P / PET, with P annual precipitation (mm) and PET annual potential evapotranspiration (mm). PET can be estimated with the Hargreaves method (B03 Ch1) from daily temperature range; a pan of water is a cruder local alternative (pan evaporation × about 0.7 is a common rule, UNVERIFIED here). Classes (section 4): below 0.05 hyper-arid; 0.05–0.20 arid; 0.20–0.50 semi-arid; 0.50–0.65 dry sub-humid.

Worked example: P = 350 mm and PET = 1400 mm gives AI = 0.25, semi-arid (script W5). Table 5 lists further examples. A drift of AI downward over decades, at fixed rain, is how rising temperature makes a place drier even without a change in rainfall: if P stays at 350 mm and PET rises from 1400 to 1540 mm (+10%) then AI = 0.227, still semi-arid but 9% closer to the arid line of 0.20.

**Table 5. Aridity index examples** (script W5)
| P, mm | PET, mm | AI | Class |
|---|---|---|---|
| 50 | 2000 | 0.025 | hyper-arid |
| 300 | 1600 | 0.188 | arid |
| 350 | 1400 | 0.250 | semi-arid |
| 450 | 1100 | 0.409 | semi-arid |
| 550 | 900 | 0.611 | dry sub-humid |
| 800 | 800 | 1.000 | humid (0.65 or more) |
Hand check of the +10% example: 350 / 1540 = 0.2273.

## 8. Steps (standard conditions): preparing one room, then running the day
1. **Choose the room.** Prefer the lowest floor, the side away from the afternoon sun, the thickest walls, the smallest glass area. Measure glass areas (section 11 form); compute Q for each window from Table 1.
2. **Shade from outside, today.** Build frames (section 6) for windows with the largest Q; a roof shade (a second roof of mats or branches with an air gap of 20–30 cm) helps most for single-storey buildings.
3. **Block the sun on the inside as a second line only**: light-coloured, reflective sheet or cloth stretched at the glass, shiny side out. It is weaker than outside shade.
4. **Cut internal gains.** Do not cook indoors in the afternoon; put the fire or stove outdoors in shade (fire safety from A01); switch off lamps; keep people away from sleeping together in the hottest room.
5. **Run the window rule.** Read the indoor and outdoor thermometers hourly from 17:00. Open the windows (and the high opening if you have one) when outdoor temperature is lower than indoor by 1 K or more; close them, with shutters or sheets, when outdoor air becomes the warmer one, usually between 08:00 and 10:00.
6. **Flush at night.** Open as widely as safety allows while the outdoors is cooler. Secure openings against intruders, insects and animals with a screen or grille (never leave a child unattended near an open upper window).
7. **Log and adapt** (section 11). If the morning minimum is above 26 °C on two successive days, change the plan: more shade, move people, extend the night open time.

## 9. Indoor action levels
Use the Health Canada guidance for older adults as the reference ladder (section 4):

| Indoor air temperature | Action |
|---|---|
| 26 °C or below | Acceptable for older adults per the guidance; continue the plan |
| above 26 °C and up to 31 °C | Avoid sustained exposure, especially overnight and over several days; shade, ventilate, drink, rest, move the most vulnerable to a cooler room; log every 2 h |
| above 31 °C | Critical threshold per the guidance: move vulnerable people to a cooler place now, reduce activity, wet skin and clothes and fan in dry air, increase water; seek clinical help for confusion, collapse, fainting, hot dry skin or vomiting |
These are guidance limits for older adults, not tested limits for every person and not adjusted for humidity (the guidance itself says other factors are not in its recommendation). Healthy adults tolerate more but the margin shrinks with work, humidity, pregnancy, infancy, medication and chronic illness. A threshold is an alarm, not a safe operating point.

## 10. Steps under resource-constrained, emergency and last-resort conditions
- **Resource-constrained**: shade from branches and mats; sleep outdoors in shade on a raised bed if nights are cool and insects are controlled; wet sacking over openings catches wind and cools it by evaporation (dry air only).
- **Emergency**: dig or use a basement, cellar, cave, or the shaded side of thick masonry; ground temperature a metre or two down changes slowly and is typically near the annual mean (A01, UNVERIFIED local value; measure it with your thermometer in a hole shaded and covered for a day).
- **Last resort**: a pit or trench shaded with a roof of earth and branches, with an air gap, ventilated at night. This relies on the earth being cooler than the air; check by measurement before sending anyone to sleep in it, and do not shelter in unvented pits (gas and oxygen hazard: carbon dioxide, and carbon monoxide if any fire is near).

## 11. Measurements and paper log
Print and rule this form; one line per reading.

| Date | Time | Indoor °C | Outdoor shade °C | Windows open? (Y/N) | Wet-bulb °C (optional) | People in room | Notes (shade changes, symptoms, water drunk) |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Window sheet:
| Window | Faces (compass) | Width m | Height m | Area m² | Shade built? | Q from Table 1 |
|---|---|---|---|---|---|---|

Rain log:
| Date | Gauge depth mm | Observer | Notes |
|---|---|---|---|

Annual sums are made by adding the rain log; PET by B03 Ch1.

## 12. Inspection and tests
- **Thermometer offset** (section 6) before the season.
- **Shade test**: put the thermometer on the inside of the glass in the afternoon sun with and without the shade; a good outside shade lowers the reading by several kelvin (record yours; no value is claimed here).
- **Room test**: compare the shaded room with an unshaded one at the same hour; the difference is your local verification of Table 4.
- **Night-flush test**: log the indoor temperature at 22:00 and 06:00 with and without windows open; the difference shows how much the mass has cooled.
- **Airflow check**: a thread or smoke from a safely lit straw taper at the high opening shows flow direction (inward means the opening is acting as an inlet).

## 13. Failure modes
| Failure | Cause | Remedy |
|---|---|---|
| Room warmer in the morning than the evening | windows closed too early, or night warmer than the mass | extend the open period; add a night shade for the roof; in a tropical night with minimum above 26 °C the method cannot cool the room and the people should move |
| Shade makes room darker but not cooler | shade touches glass; roof not shaded; internal gains | leave a 20–30 cm gap; shade the roof; remove internal sources |
| Open windows make the room hotter | outdoor air warmer than indoor | close; rule of section 8 step 5 |
| Condensation or mould | wet sacking or cooling of humid air | stop wetting; air out; (B06) |
| Fire from shade materials | dry brush near a flame or chimney | keep 1 m clear of fires and flues; use green or wet materials near heat |
| Collapse of a shade frame in wind | weak lashing or poor anchor | A06 span and anchor checks; tie down |

## 14. Troubleshooting
| Symptom | Likely cause | Check |
|---|---|---|
| Indoor always 5 K above outdoor | closed room with high internal gain or heavy sun | find the largest gain from Table 1 and the occupants; fix that first |
| Indoor lags outdoor by many hours | heavy mass, small UA | accept; do night flushing; do not open at 15:00 |
| AI class does not match the land | short rain record or PET assumed wrongly | extend the record; compare rain gauge to the nearest station; use a pan |

## 15. Maintenance
Re-lash shade frames weekly; replace dried leaves; wash screens; recalibrate the thermometer each season; empty the rain gauge after each reading; copy the log into a bound notebook weekly.

## 16. Resource use
Shade frames use poles, rope or lashing and a cover of a few kg of woven material per m²; night ventilation uses no energy. No fuel is needed for cooling; the cost is labour (a shade for 4 m² is hours of work, not claimed here) and increased water for occupants (B08).

## 17. Environmental limits
- The method needs a night cooler than the day by several kelvin; tropical nights with minima above about 26–28 °C (an ASSUMED boundary) limit what ventilation can do.
- High humidity reduces evaporation as a cooling route (B06).
- Dust storms and smoke make open windows unsafe; screens help but will not stop fine dust (C05 Ch1 for dust inside buildings).
- Altitude and latitude change solar power and PET; the numbers in Table 1 and Table 5 are examples, not local data.
- Very thick or underground refuges remain near the local annual mean temperature, which may itself be high in a very hot region.

## 18. Risks
Heat stroke and dehydration (medical text required, clinician review), falls from roofs while building shade, fire from shade materials near fires, carbon monoxide and carbon dioxide in pits and sealed rooms, assault or theft through open windows, mosquitoes (disease), cutting hazards from tools. Do not present any improvised cooling as proven; the model and thresholds here are for planning and need local testing.

## Earlier draft's notes, kept for reference (the plan in PLAN.md governs)
Proposed: (2) heat illness recognition and community cooling-room management (clinician text required); (3) water use in extreme heat for people, livestock and gardens; (4) shade, windbreak and shelterbelt design for land (wind reduction, spacing); (5) crop choice and sowing dates under rising temperature and falling AI; (6) soil moisture conservation: mulch, contour bunds, zai pits, small basins; (7) sand and dust control and dune stabilisation; (8) pasture and grazing under drought; (9) wildfire in hot dry landscapes (with B05); (10) migration, resettlement and community water allocation; (11) record keeping of local climate to detect long trends.

## 20. Sources and verification status
- [S1] Health Canada, "Guidance on upper indoor temperature limits: Protecting the health of older adults", canada.ca page, read 2026-12-04 (first 100,000 of about 105,771 characters). Used for: indoor limit of 26 °C, critical threshold above 31 °C, age 60 and over, humidity not considered. Full recommendation text, dates and revision not copied; no rights review done beyond short factual quotation.
- [S2] Wikipedia, "Aridity index", read 2026-12-04, quoting UNEP (1992) class boundaries and area shares. Used for the four class limits; the original UNEP document was not seen. (Wikipedia is a secondary source.)
- Not read: stack-effect/ventilation textbook or standards (the Wikipedia Stack effect page request was not answered, WBDG returned no text); the formula in section 7.3 is a standard textbook form derived from Bernoulli's equation, UNVERIFIED against a source; SHGC, Cd, human heat output, concrete properties, solar peak and shade factor are ASSUMED.
- Verification level: arithmetic checked by script and by hand (Tables 1–5 reproduced from review/calc/C08_heat_house_calc.py; hand checks listed in the sections). The room model (section 7.5) is a teaching model that has not been validated against any real building. No test, no independent re-run, no heat-health or building-physics specialist review, no print proof.
- Figure: development/illustrations/C08/C08-F01-indoor-temperature-five-strategies.svg (monochrome, fixed axes 0–24 h and 20–50 °C, both Health Canada lines marked, line styles distinguish strategies; XML valid, rendered once in Chromium).

## Section finder (quick reference)
| Section | Topic |
|---|---|
| 1 | Purpose |
| 2 | Principles |
| 3 | Prerequisites |
| 4 | Materials, inputs and assumptions |
| 5 | Condition tiers |
| 6 | Tools and how to make them |
| 7 | Calculations with worked examples (all numbers reproduced by review/calc/C08_heat_house_calc.py) |
| 8 | Steps (standard conditions): preparing one room, then running the day |
| 9 | Indoor action levels |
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
1. Indoor temperature under five strategies over 48 hours (exists: figures/C08-F01-indoor-temperature-five-strategies.svg)
2. Shading a west window: awning and external blind (to draw)
3. Night-flush airflow path through a house (to draw)
4. Aridity index table with crop zones (to draw)

## T4 verification note
Folded, not rewritten: the arithmetic and sources are those of the original draft. `review/calc/C08_heat_house_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly. No new web lookups were made for this chapter. No specialist has reviewed it. Items the draft marks UNVERIFIED or ASSUMED stay so.
