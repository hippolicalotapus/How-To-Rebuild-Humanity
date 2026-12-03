# A01 — Cold-weather indoor refuge: heat budget, room size and ventilation

Additive draft, UTC 2026-12-03. Proposed placement: after household water and sanitation, as the quantitative companion to original Vol01 Ch2 (Shelter, Insulation & Clothing Against Cold), sections 1.2 and 4. Original text is not edited. Calculations are reproduced in `review/calc/a01_cold_refuge_checks.py` (all assertions pass). Verification level: **Source-supported inputs; calculation-checked; the house-surface values are planning assumptions; not field-tested, not specialist-reviewed.**

Cross-references: Vol01 Ch2 §1, §1.2, §4 (room within a room), §4.5 (moisture); Vol01 Ch3 (fire, stoves, chimneys); Vol01 Ch4 (hypothermia and frostbite treatment); A01 household water and sanitation chapters (frozen pipes, waste); A04 field-measurement tools (marking a length stick).

## 1. Purpose

After a long power or gas failure in winter, most buildings fail because they are too big to heat, not because they are cold inside at first. This chapter lets a household (a) decide how small a space to retreat to, (b) estimate how warm that space can get from body heat alone and how much extra heat it would need, and (c) keep enough fresh air to avoid carbon dioxide build-up and combustion-gas poisoning. It does not teach stove building (Vol01 Ch3) or treat cold injury (Vol01 Ch4).

## 2. Principles

1. Heat made inside equals heat lost outside at steady state. Indoor rise above outdoor = heat gain ÷ heat-loss coefficient.
2. Heat-loss coefficient (W per kelvin) = Σ(area ÷ thermal resistance) for every surface + air-leakage term.
3. Thermal resistance: **R** (imperial, ft²·°F·h/Btu) × 0.17611 = **RSI** (m²·K/W). Larger resistance means less loss.
4. Air leakage carries heat out: loss per kelvin = 0.335 × (air changes per hour) × room volume (m³). (0.335 W·h/m³·K = 1.2 kg/m³ × 1005 J/kg·K ÷ 3600.)
5. People are heaters and CO₂ sources at the same time. Sealing a small room raises temperature and CO₂ together; there is a minimum ventilation you cannot go below (§8).
6. A smaller room has less surface and less air to heat. Halving the loss coefficient doubles the rise.

## 3. Prerequisites

Reader can measure a room with a tape or marked stick, read a thermometer, multiply and divide. Occupants know the signs of hypothermia and CO poisoning (Vol01 Ch4; Health Canada guidance). At least one adult can be awake at all times when any combustion heat is used. Water and waste arrangements are already in place (A01 water and sanitation chapters).

## 4. Materials

Standard condition: battery or hand-crank carbon monoxide alarm; two thermometers; blankets and sleeping bags; clear plastic sheeting or film; cloth or low-tack tape; cardboard; towels or rolled blankets for door sills; paper, pencil, a printed copy of §13.

Substitutions (resource-constrained): a clear shower curtain, drop sheet or bags slit open replace film; cardboard, a quilt, or a folded blanket replaces a window panel; rolled towels or clothing replace draught strips; string or strips of cloth replace tape for hanging a blanket. **There is no safe substitute for a carbon monoxide alarm.** If no alarm exists, no fuel-burning heater may run in an occupied room (§11).

## 5. Tools and how to make them

- **Length stick (1 m).** Cut a straight stick or strip of wood longer than 1 m. Mark 1 m using a known length (a tape, a purchased ruler laid end to end, or the A04 measuring cord/story-stick method). Check the finished stick against a second known length; record the error. Room dimensions to the nearest 5 cm are adequate here.
- **Thermometer pair.** Put one at head height in the refuge and one outdoors in shade, away from walls. Read both at the same times each day. If none is available, use water in a glass: freezing within a few hours means the room is at or below 0 °C (qualitative only; no calibration is claimed).
- **Draught tester.** Light, thin strips of tissue or thread taped to a stick; movement near window frames, door edges, outlet plates and chimney dampers marks leaks. A lit candle or match is **not** used as a tester near stoves or gas appliances.
- **Door sill roll.** Roll a towel or blanket tightly, tie in 3 places, lay along the door bottom.

## 6. Measurements

Record: length, width, height of the candidate room (m); area and number of exterior walls; window size; number of occupants; heat-source watts if any; outdoor temperature; indoor temperature at head height and at floor.

Conversions used: 1 m² = 10.764 ft²; RSI = 0.17611 × R. Volume V = L × W × H.

## 7. Formulas and worked example

**7.1 Heat gain from people.** Source-supported figure: 1 met = 58.2 W/m² (ASHRAE Standard 55 convention), adult surface ≈ 1.8 m², so seated quiet ≈ 104.8 W total. Part of this leaves as water vapour (moisture, Vol01 Ch2 §4.5), so the **sensible** share available to warm air is less. The sensible fraction is **not verified in this chapter**; the worked tables use 100 W (upper planning value) and 70 W (conservative planning value) per person.

**7.2 Surface loss.** UA_i = f_i × A_i ÷ (R_i × 0.17611). Here f_i is a planning fraction: 1.0 for surfaces facing outdoors; about 0.5 for surfaces facing unheated interior spaces (assumed, because those spaces sit partly between room and outdoor temperature; **measure it**: the closer a neighbouring space is to outdoor temperature, the closer f is to 1).

**7.3 Leakage loss.** UA_v = 0.335 × ACH × V.

**7.4 Rise above outdoors.** ΔT = (n × watts per person + other heat) ÷ (ΣUA_i + UA_v).

**7.5 Heat needed for a target.** Required watts = (T_target − T_outdoor) × (ΣUA_i + UA_v) − people's gain.

**Worked example (base case).** Room 4 m × 3 m × 2.4 m, V = 28.8 m³. Exterior wall 4 × 2.4 = 9.6 m² less window 1.2 m² = 8.4 m² net. Three interior partitions (3 + 3 + 4) × 2.4 = 24 m² less door 1.52 m² = 22.48 m². Floor and ceiling 12 m² each. Four adults at 100 W.

| Surface | Area m² | R (imperial) | f | UA W/K |
|---|---|---|---|---|
| Exterior wall | 8.4 | 12 (assumed) | 1.0 | 3.98 |
| Window with film over single glass | 1.2 | 1.7 (assumed) | 1.0 | 4.01 |
| Ceiling under attic | 12 | 20 (assumed) | 0.5 | 1.70 |
| Floor over cold basement | 12 | 8 (assumed) | 0.5 | 4.26 |
| Partitions and door | 22.48 | 4 (assumed) | 0.5 | 15.96 |
| **Surfaces total** | | | | **29.90** |
| Leakage, 0.5 ACH × 28.8 m³ × 0.335 | | | | 4.82 |
| **Total** | | | | **34.73** |

ΔT = 400 W ÷ 34.73 W/K = **11.5 K** above outdoors. At −30 °C outdoors that is about **−18 °C** indoors: body heat alone does not make this room tolerable at deep cold. At −10 °C outdoors it gives about +1.5 °C.

**Sensitivity (same room, calculated).**

| Change | ΔT above outdoors |
|---|---|
| Base (4 people at 100 W, film window, 0.5 ACH) | 11.5 K |
| Bare single-pane glass (R 0.9) | 10.5 K |
| People at 70 W each | 8.1 K |
| One person only | 2.9 K |
| Window blanketed to R 2.7 and leakage cut to 0.3 ACH | 12.8 K |
| Whole 90 m² house, same 4 people, same assumptions | 2.4 K |

The whole-house row uses the shell assumptions in the script and shows the central lesson: shrinking the space multiplies the rise by about 4.8 times here. The assumed values for partitions dominate the result; treat all figures as planning ranges and replace with thermometer readings.

**Heat required to hold 10 °C indoors (base and tight room, minus 400 W of people).**

| Outdoor °C | Base room W | Tight room W (0.3 ACH, R 2.7 window) |
|---|---|---|
| −10 | 295 | 226 |
| −20 | 642 | 539 |
| −30 | 989 | 852 |
| −40 | 1336 | 1166 |

Energy: 400 W for 12 h = 4.8 kWh = 17.3 MJ. Fuel quantities are not given here because fuel, stove efficiency and chimney losses are covered in Vol01 Ch3 and are not verified.

## 8. Ventilation and carbon dioxide

Source-supported inputs: CO₂ generation 0.0052 L/s per adult (ASHRAE 62.1 and ASTM D6245 as cited in PMC5666301); Health Canada residential CO₂ guideline 1000 ppm (24 h); Alberta occupational limit 5000 ppm 8-hour, 30000 ppm short-term (a secondary web source, **confirm against Schedule 1, Table 2 of the Alberta OHS Code**). Outdoor CO₂ assumed 420 ppm (assumption).

Required fresh-air flow: Q = (n × 0.0052 L/s) ÷ (C_target − C_outdoor), C in ppm × 10⁻⁶.

Four adults, room 28.8 m³:

| Target total CO₂ | Flow L/s | Air changes per hour | Extra heat loss W/K |
|---|---|---|---|
| 1000 ppm (Health Canada guideline) | 35.9 | 4.5 | 43.2 |
| 2500 ppm | 10.0 | 1.25 | 12.1 |
| 5000 ppm (occupational 8-h limit) | 4.5 | 0.57 | 5.5 |

Consequences. (i) Holding 1000 ppm is not realistic in a heat-limited winter refuge; the guideline is a comfort and long-term target, not an emergency requirement. (ii) At 0.5 ACH, four people in 28.8 m³ reach about 5,600 ppm total (steady state; about 6 hours to reach 95 %), which is **above** the 5000 ppm occupational limit. Do not seal the room tighter than about 0.6 ACH for four sleepers in this volume; larger rooms or fewer people relax this. (iii) Ventilation costs heat: each 0.1 ACH adds about 0.96 W/K here. The numbers show the trade-off; they do not set a medical threshold, and symptom effects of CO₂ at these levels are **not addressed or verified** here. Practical rule: leave a deliberate, small, reliable opening (e.g. a window cracked a thumb-width on the leeward side, or a door to a larger unheated space), never rely on accidental leaks that may be sealed by frost or snow.

## 9. Carbon monoxide and combustion

Verified limits (Health Canada, page dated 2025-09-19): carbon monoxide 25 ppm for 1 hour; 10 ppm for 24 hours. Rules for this volume:

1. No charcoal, barbecue, camp-stove, gas-range, generator or vehicle exhaust inside an occupied space for heat. These are the common causes of fatal poisoning in outages (stated as general safety principle; incident statistics not verified here).
2. A working CO alarm in the refuge is required before any combustion heater is used at all. Test it on arrival and daily.
3. Only an appliance designed for indoor use with a sound flue to outdoors is acceptable; its construction and clearances are in Vol01 Ch3 and need specialist review.
4. Headache, dizziness, nausea or confusion in several people at once, or an alarm sounding: leave to fresh air immediately, then seek medical help. Do not re-enter until the source is out and the space ventilated.

## 10. Steps: choosing and preparing the refuge

**Standard condition (time, tape, thermometers, film available).**
1. Measure all candidate rooms; list exterior walls, windows, floor over what, ceiling under what.
2. Prefer a room with the fewest and smallest exterior walls, small window, floor over a heated or earth-contact space, and a door that closes. Avoid rooms over open crawlspaces and garages.
3. Compute the base table (§7) for each; choose the highest ΔT for the household size.
4. Seal obvious leaks; cover the window with film and a night blanket; roll a towel at the door; insulate the floor with rugs, then foam or cardboard, then mattresses.
5. Fix a ventilation opening per §8 and place the alarm.
6. Record temperatures at 08:00 and 20:00.

**Resource-constrained condition (no film, no tape, no alarm).** Use blankets pinned or tied over the window; cardboard under bedding; one adult awake with no combustion indoors. Accept a cooler room and shrink further (a bed tent in the room, with no flame or heater inside it, per Vol01 Ch2 §4.2).

**Emergency condition (building failing, cannot hold heat).** Move to the smallest interior room or a hallway closet-sized space, huddle with insulation underneath, wear all dry clothing, and arrange rescue or relocation (shelter, neighbour, vehicle only under Vol01 Ch2 §8 rules). Decide early: moving in daylight is safer than at night.

**Last-resort condition.** If no room can be kept above freezing and no heat source is safe, prioritise insulation from the ground, dry layers, shared body heat, food and warm drinks, rotating who sleeps, and getting out to a warmer place. These are survival measures, **not** proven to prevent cold injury; seek medical help as soon as possible.

## 11. Inspection and tests

- Draught test around the window, door and floor line (tissue strips); mark and fix movement.
- Compare thermometer readings with the §7 prediction after a night. (Proposed threshold, not validated.) If measured rise is more than 3 K lower than predicted, look for a missing assumption (open vent, wet bedding, neighbouring space colder than f = 0.5 implies).
- CO alarm test button daily. Replace batteries at first low-battery chirp.
- Morning inspection of window, wall and bedding surfaces for ice and damp (§12).

## 12. Failure modes and troubleshooting

| Observation | Likely cause | Action |
|---|---|---|
| Frost on inner walls, damp bedding | Moisture from breath and clothing | Add a small controlled opening; air bedding in daylight; reduce occupants |
| Room colder than predicted | Neighbouring spaces colder than assumed; wind; ice-blocked vent | Re-measure; add insulation to the coldest surface; check vent daily |
| Occupants headachy or drowsy | Stale air or combustion gas | Ventilate at once; check alarm; leave if alarm sounds |
| Window blanket frozen to glass | Condensation at the cold surface | Leave a small gap at the top; wipe daily |
| Heat felt only near people | Stratification | Hang a low blanket ceiling at about 1.8 m (Vol01 Ch2 §4.2 step 5) |

## 13. Printable worksheet and log

```
REFUGE HEAT-BUDGET WORKSHEET                         Date ______  Written by ______
Room: L ____ m  W ____ m  H ____ m   V = L x W x H = ______ m3
People ____ x watts ____ = gain ______ W
Surface            Area m2   R     f     UA = f x A / (R x 0.17611)
Exterior wall      ______  ____  1.0   ______
Window (as covered)______  ____  1.0   ______
Ceiling            ______  ____  ____  ______
Floor              ______  ____  ____  ______
Partitions/door    ______  ____  ____  ______
Leakage: 0.335 x ACH ____ x V ____ = ______
TOTAL UA = ______ W/K      Predicted rise = gain / TOTAL = ______ K
Outdoor ____ C  Predicted indoor ____ C  Measured indoor ____ C
CO2 check: people x 0.0052 L/s / (target - 420) x 1e6 = ______ L/s
```
Log columns: date, time, outdoor °C, indoor head °C, indoor floor °C, number of people, vent opening width (cm), CO alarm tested (Y/N), notes.

## 14. Maintenance

Daily: wipe condensation, air bedding, re-check vent opening and alarm, rewrite measurements. Weekly: re-test the draught tester; replace torn film; dry blankets in any sun.

## 15. Resource use

Material: film or substitute (about 2–3 m² per window), cloth or tape, blankets. People: one organiser and one awake watch when combustion is used. Water and food use are covered in other A01 chapters; cold raises food needs (Vol01 Ch2 §1, figures there are marked uncertain).

## 16. Environmental limits

Model valid for steady conditions and rooms of a few tens of cubic metres. Not valid in strong wind, with open doors, in rooms with unknown adjacent temperatures, or during rapid temperature swings (Chinook thaws). Moisture and condensation change effective R-values of wet insulation (R falls sharply when wet; not quantified here).

## 17. Risks

Hypothermia, frostbite, CO poisoning, CO₂ build-up in sealed rooms, fire (from candles, stoves, blankets near heaters), dampness and mould, carrying and moving in the dark. People with heart or lung disease, infants, older people and those unable to move need earlier outside help: **needs specialist medical review**; this chapter gives no medical dosing or treatment.

## 18. Cross-references

Vol01 Ch2 (shelter and clothing), Ch3 (fire and stoves), Ch4 (first aid); A01 household water and sanitation (frozen pipes, containment); A04 measurement tools; A06 service restoration. Illustration: `development/illustrations/A01/A01-F01-refuge-heat-budget.svg`.

## 19. Sources and verification status

Retrieved 2026-12-03:
- Health Canada, Indoor air quality resources / Residential Indoor Air Quality Guidelines (modified 2025-09-19): CO 10 ppm/24 h, 25 ppm/1 h; CO₂ 1000 ppm/24 h. https://www.canada.ca/en/health-canada/services/air-quality/residential-indoor-air-quality-guidelines.html
- ASHRAE Standard 55 usage of 1 met = 58.2 W/m² (via LBL Buildings library documentation and ASHRAE 55 addendum text); adult surface 1.8 m².
- ASHRAE 62.1 / ASTM D6245 CO₂ generation 0.0052 L/s per adult, as cited in PMC5666301 (Persily & de Jonge, Indoor Air 2017).
- AHFC (Alaska Housing Finance Corporation) "R-Value of Building Materials" table: fibreglass batt 3.14 R/in; single glass with storm 0.91; double insulating glass 0.5 in air space 2.04; solid-core door 3.03. Used to support window and door magnitudes only; the film-over-glass value 1.7 is an assumption informed by the 3/16 in air-space double-glass entry (1.61).
- Alberta OHS Code Schedule 1 Table 2 CO₂ 5000 ppm / 30000 ppm: seen only in a secondary summary; **unverified against the primary table**.
- RSI = 0.17611 × R: standard conversion.

Not verified: house-surface R values and f fractions; sensible/latent split; outdoor CO₂ value; CO₂ health effects; all combustion appliance guidance; hay-bale and snow-shelter values in the original. No physical test, no specialist review, no print proof.

## 20. Rights

Original text and an original schematic; no copied passages.
