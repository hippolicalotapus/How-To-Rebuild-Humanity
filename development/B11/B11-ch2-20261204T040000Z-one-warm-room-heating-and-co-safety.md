# B11 Ch2 — One warm room: heat, fire and carbon monoxide in a multi-storey building without utilities

Additive draft, UTC 2026-12-04. Volume B11 (Urban and industrial environments). Status: DRAFT. Arithmetic is run by script (review/calc/B11_ch2_heating_calc.py, output review/calc/B11_ch2_heating_calc.out.txt). Source-read this run: WHO 2021 carbon monoxide guideline values (as printed by the German Environment Agency), Health Canada residential CO limits, WHO Housing and Health Guidelines 2018 (cold), CDC carbon monoxide safety page. Every U-value, body heat, air-change rate, wood heating value and stove efficiency is ASSUMED. No fire-safety, chimney, gas-safety or medical review; no field test; no print proof. The chapter gives no stove-building dimensions that have been tested and gives no carbon monoxide emission figures (none were verified).

Cross-references: B11 Ch1 (water held in buildings; water is also fire-fighting stock, section 8 step 7); B02 Ch H (log-cabin heat loss method, same UA arithmetic, development/B02/B02-ch-cabin-heat-20261203T202002Z-log-cabin-heat-loss-and-winter-wood-supply.md); B04 Ch1 (damp and mould in closed rooms); A01 sanitation (waste while people crowd into one room); A03 (hypothermia and sick-person care); A04/A07 (units, measuring); C-series (fire, CO and contamination volumes, not yet drafted for this topic). Proposed later B11 chapters (not approved): sanitation and waste in dense housing; food stocks and cold chain; safe entry, structural and fire hazards; salvage of metal, wire, pipe and glass; industrial site hazards; fuel from wood, waste and scrap; block and district organisation.

## 1. Purpose
When gas, electricity and district heat fail in winter, a flat or office floor loses heat to a cold building, and people are tempted to burn whatever they have indoors. Carbon monoxide (CO) and fire kill more people in that situation than the cold itself. This chapter lets a household or block (a) shrink living space to one small, well-chosen room, (b) estimate the heat that room needs and the fuel that implies, (c) cut the need with insulation made from what a building contains, (d) decide whether a fire can be used at all, and if so how to vent it to the outside, and (e) set up checks that catch CO and fire early. The first answer is often "no fire indoors"; the chapter makes that a legitimate, workable outcome.

## 2. Principles
1. **Heat need is area times temperature difference.** Heat loss (W) = (UA + 0.335 × n × V) × ΔT, where UA is the sum of area × U for every surface, n is air changes per hour, V is room volume in m³ and 0.335 is the heat capacity of air in Wh per m³·K (1.2 kg/m³ × 1005 J/kg·K ÷ 3600; script T1). Smaller room, smaller area, smaller need.
2. **In a cold building the neighbours are not heat.** In a heated block a flat borrows heat through shared walls and floors; with all heating off, those surfaces become losses. In the worked example the walls, floor and ceiling shared with cold neighbours cost about twice what the outside wall and window cost (section 7.3). Choosing an inner room does not remove this; making the room small and lining its walls does.
3. **People are heaters.** A resting adult gives off roughly 80 W (ASSUMED; see 4.2). Four people in a small closed room cover a large share of its loss at mild temperatures and almost none at −15 °C outside.
4. **Carbon monoxide is made by any incomplete burning of any fuel,** including wood, charcoal, gas, kerosene and engines. It has no smell, colour or irritation. CDC lists headache, dizziness, weakness, upset stomach, vomiting, chest pain and confusion as common signs, notes the symptoms resemble flu, and states that sleeping or intoxicated people can die before showing symptoms. CDC advice read this run: never burn charcoal indoors; never use a generator inside a home or garage even with doors and windows open; never heat a home with a gas oven; do not use an unvented stove or fireplace for cooking or burning anything; keep portable gas camp stoves and flameless chemical heaters out of indoor use.
5. **A fire needs three things at once: a vented path out, a clearance from anything that burns, and a person awake who can act.** Remove any one and the fire is not safe.
6. **A fire only counts as heating if the smoke and gas go outside.** Burning in an open room, or in a stove whose flue ends inside the building, is a CO and fire-spread source and is excluded in every condition below except as a last resort with the limits in 4.1.

## 3. Prerequisites
- Ability to measure and compute areas and volumes (A04, A07).
- Knowledge of where the building's gas shut-off valve is, and that a smell of gas means: leave, open no flame, switch nothing, do not light anything (section 11).
- A water store and a bucket or sand store within reach of any fire (B11 Ch1; section 8).
- A designated fire watcher (adult, awake) for every period a fire burns.
- For fire use: a window or external wall opening that can be given a metal plate (section 5).

## 4. Inputs, assumptions and conditions

### 4.1 Four operating conditions
| Condition | What is available | Rule |
|---|---|---|
| Standard | Intact flat, tools, wood or fuel store, a stove or fireplace with a flue already built to the outside and sound | Use only the existing flue after a visual and smoke-draught check (section 11). Test for CO with a battery detector if one exists. |
| Resource-constrained | Intact building, hand tools, scrap sheet metal, no existing flue | Build a window-plate stove connection (section 8, step 5). Burn only in a metal stove outdoors-vented; check draught every time. |
| Emergency | Damaged building, little fuel, long cold | Do not burn indoors. Live in one small room lined with blankets and insulation; share bodies; heat water outdoors or at an open balcony or yard fire and bring hot bottles in. |
| Last resort | No sound flue, no way to vent, cold that threatens life | If the only alternative is people dying of cold, burn only a small fire in a metal container in the largest, most open space available with an open window or opening on the windward side and another on the leeward side; one adult awake and outside the smoke; leave at the first headache or dizziness. This is not proven safe; it is stated because the alternative may be worse. Specialist review needed; it is not a recommended practice. |

### 4.2 Assumed values (ASSUMED; measure your own where you can)
- U-values (W/m²·K): outside wall 1.5; single glass 5.7; window with plastic film fixed on the room side 3.0 and film plus a blanket or shutter closed over it 1.5; internal concrete or plaster partition, floor, ceiling to a cold neighbour 1.5.
- Sensible plus latent heat from a resting adult: 80 W.
- Air change rate with closed windows in an old block: 0.5 to 1.0 per hour. A fire that burns inside the room raises this; a fire with a window-plate vent changes it by the volume the fire draws.
- Air-dry wood: 15 MJ/kg usable heat of combustion; stove efficiency 0.5 for a closed metal stove with flue, 0.3 for an open fire.
- Indoor target 18 °C in the cold season: the WHO Housing and Health Guidelines (2018) say 18 °C "has been proposed as a safe and well-balanced indoor temperature" (strong recommendation, moderate certainty for cold effects on respiratory and circulatory health) and that higher may be needed for older people, children and people with chronic illness. This chapter uses 18 °C as a target for those groups and 12 °C as a survival minimum for healthy adults who are dressed, active and fed; 12 °C is an ASSUMED planning figure, not a source value.

### 4.3 Worked-example room (used throughout)
A 3.0 m × 4.0 m room, 2.5 m high (30 m³), on a middle floor, one 10 m² outside wall containing a 1.5 m² single-glazed window. Four people. Outside −5 °C. Adjoining rooms (floor, ceiling, two partitions: 24 m² + 25 m² = 49 m²) at 2 °C because the building is unheated. All other values as 4.2.

## 5. Tools and how to make them
- **Tape, notebook, a thermometer** (a glass one; read it daily at the same place). If none: judge by the Table in section 10 (breath visible, water in a bowl).
- **Window-plate for a stove pipe.** A sheet of steel (a door skin, an appliance panel, a roofing sheet, a flattened drum) cut to fill a window opening with a round hole for the pipe. Where the pipe passes the plate, leave a gap lined with a ring of non-burning material (fired clay, brick, sand-and-clay mortar) at least as thick as the pipe radius; the plate must not be able to heat wood. Bolt or wire the plate into the frame so it cannot be blown out.
- **Stovepipe from scrap.** Pipe from steel cans or sheet rolled into a cylinder with an overlapped, riveted or folded seam, the male end pointing downhill so tar and condensate run back into the stove, not out through the joints. The pipe rises at least 1 m above the window head, with a rain cap spaced so the draught is not choked. Sealed joints: wet clay or stove cement mortar over the seam. Wire the sections together every joint.
- **Stove body.** A steel drum with a door cut in the side, set on a bed of bricks or sand at least 10 cm deep, or an existing cast stove. Size is set by the fuel and room, not by this chapter; dimensions are not given because none have been tested. Drum steel thickness, coatings and previous contents matter (a drum that held anything other than food-grade or inert contents is excluded; paint and galvanising give off fumes on first heating and the stove must be burned out outdoors first; unverified).
- **CO detector** (battery, if one can be found) and **smoke alarm.** If none: a sleeping person is the weakest point, so a fire is never left burning while people sleep, and the fire watcher stays awake (section 8).
- **Fire watch kit:** two buckets of water, one of dry sand or earth, a wet blanket, a metal pail with a lid for ash.

## 6. Substitution rule
No step ends at "buy a stove". If no stove: a drum, a steel tank or a thick-walled steel box can be made into a stove body; if no pipe: roll sheet metal or join cans; if no sheet: use an outdoor fire and carry heat indoors in hot stones wrapped in cloth, hot-water bottles (any sealed bottle, filled from boiled water), or heated, wrapped bricks. Heat carried in this way is limited (section 7.7); it supplements, and does not replace, insulation.

## 7. Calculations with worked examples

### 7.1 Heat loss, general
Q (W) = (A_wall × U_wall + A_glass × U_glass + A_adjoining × U_adjoining) × ΔT + 0.335 × n × V × ΔT, where for each term ΔT is the difference between room temperature and the temperature on the other side of that surface.

### 7.2 Room alone with warm neighbours (best case, rarely true when heating is off)
For the example room with the neighbours at the same temperature as the room (A_adjoining term = 0), n = 0.5 per hour, room 18 °C, outside −5 °C (ΔT 23 K): UA = 8.5 m² × 1.5 + 1.5 m² × 5.7 = 12.75 + 8.55 = 21.3 W/K; ventilation = 0.335 × 0.5 × 30 = 5.0 W/K; Q = 26.3 × 23 = 605 W (script T3). With film plus blanket on the window (1.5 m² × 1.5 = 2.25 W/K): UA = 15.0, Q = 20.0 × 23 = 461 W. Four people give about 320 W, leaving 285 W (single glass) or 141 W (film and blanket).

### 7.3 Room with cold neighbours (the real case in an unheated block)
Add 49 m² × 1.5 W/m²·K = 73.5 W/K at the temperature difference to the neighbour. At room 18 °C and neighbours 2 °C: 73.5 × 16 = 1,176 W; with the outside part 605 W the total is 1,781 W; less 320 W from people leaves 1,461 W (script T8). Table 7.3 gives the full set.

| Room °C | Outside °C | Neighbours °C | Window | Loss W | Minus 4 people W |
|---|---|---|---|---|---|
| 18 | −5 | 2 | single glass | 1,781 | 1,461 |
| 18 | −5 | 2 | film + blanket | 1,637 | 1,317 |
| 12 | −5 | 2 | single glass | 1,183 | 863 |
| 12 | −5 | 2 | film + blanket | 1,075 | 755 |
| 18 | −15 | −5 | single glass | 2,559 | 2,239 |
| 12 | −15 | −5 | film + blanket | 1,790 | 1,470 |
| 12 | −5 | −5 | film + blanket | 1,590 | 1,270 |
Values are from the script with n = 0.5 per hour. They are planning numbers from assumed U-values; real rooms differ by a factor that could be 2 either way.

Lesson of the table: the window treatment changes the total by under 10% (1,781 W to 1,637 W is 8%); the dominating term is the 49 m² of adjoining surface. Reducing the target temperature from 18 °C to 12 °C cuts the net load by about 41% (1,461 W to 863 W; 34% of the gross loss, 1,781 W to 1,183 W); halving the effective adjoining area by lining the room (7.5) matters more than any window treatment.

### 7.4 Whole flat for comparison
60 m² flat, 30 m² net outside wall at U 1.5, 6 m² single glass, n = 1.0, 150 m³, ΔT = 23 K: UA = 45 + 34.2 = 79.2 W/K; ventilation 0.335 × 1.0 × 150 = 50.3 W/K; Q = 129.5 × 23 = 2,977 W (script T4), before any loss to cold neighbours. The single small room needs 605 W on the same outside conditions: about one fifth. That is the arithmetic reason to live in one room.

### 7.5 Wood for the day
Wood (kg/day) = Q (W) × 86,400 ÷ (15 × 10⁶ × efficiency). For the 863 W case (12 °C, cold neighbours, single glass) at efficiency 0.5: 863 × 86,400 ÷ 7.5 × 10⁶ = 9.9 kg/day (script T8). For the 1,461 W case: 16.8 kg/day. For the −15 °C, 18 °C case: 25.8 kg/day. A fire burned for 12 hours halves the delivered heat but not the loss; the room cools for the other 12 hours. Wood burned at efficiency 0.3 (open fire) is 1.67 times these figures. 1 kg of wood at efficiency 0.5 gives 2,083 Wh (script T7): about 2 hours at 1,000 W.

Conclusion for planning: a family needs 10 to 25 kg of dry wood per day in this room, about 0.3 to 0.75 tonne per month of very cold weather (assumed values). That much dry wood is not in a city flat, so the first priority is to cut the load (7.3, 7.5) and not to count on burning furniture.

### 7.6 Draught: why height and a hot flue matter
Chimney draught ΔP (Pa) = g × h × ρ₀ × T₀ × (1/T_out − 1/T_flue), with ρ₀ = 1.293 kg/m³ at T₀ = 273.15 K, temperatures in kelvin, h the height of the hot column. Example: h = 3 m, outside −5 °C, flue gas averaging 200 °C: 9.81 × 3 × 1.293 × 273.15 × (1/268.15 − 1/473.15) = 16.8 Pa (script T6). With a cooler flue (100 °C) it is 10.9 Pa; with a 2 m column at 100 °C and 10 °C outside it is 5.9 Pa. A strong wind, a closed door in a room that has no other air supply, a cold flue or a smoky first lighting can overcome these small pressures and push gas into the room. This is why: (a) the pipe must rise, (b) the stove must be given air from outside or from a room that has an opening, (c) the stove must be lit with a small hot fire first.

### 7.7 Hot bottles and warm stones
A litre of water cooling from 70 °C to 30 °C delivers 4.186 kJ/kg·K × 1 kg × 40 K = 167 kJ = 46 Wh. A person in a bed loses, say, 60 W; one litre bottle therefore replaces about 46/60 = 0.8 hour of loss. Three bottles in a bedding bundle give about 2.3 hours (not including the cooling of the bottles). Hot bottles are a comfort and a safeguard for the sick; they are not a room heater. Scald risk: wrap bottles; for small children and sick people use water below 60 °C (unverified limit).

### 7.8 Unit conversions for CO values
mg/m³ = ppm × 28.01 ÷ 24.45 = ppm × 1.1456 at 25 °C and 101.325 kPa (script T2). Health Canada's limits are 25 ppm (28.6 mg/m³) for one hour and 10 ppm (11.5 mg/m³) for 24 hours. WHO 2021 guideline values: 100 mg/m³ for 15 minutes (87 ppm), 35 mg/m³ for 1 hour (31 ppm), 10 mg/m³ for 8 hours (8.7 ppm), 4 mg/m³ for 24 hours (3.5 ppm). A cheap detector reads in ppm; it is the only way to see these numbers.

## 8. Procedure

### Step 1 — Choose the room (first day)
- Small, interior if possible, with one door, on a middle floor (top floors lose through the roof; ground floors through the floor; outside walls lose most).
- Choose a room whose outside wall and window are small. The example 3 × 4 m room with a 10 m² outside wall gets 605 W; a corner room with two outside walls would lose more through the extra outside wall (not calculated here).
- Exclude a room with a gas appliance or gas pipe in it unless the gas has been shut off at the meter.

### Step 2 — Shut off and check what can leak
- Shut the building gas at the meter or main valve. Do not relight any pilot. Close the valve at each appliance.
- Shut the electricity supply of the flat at the board if there is any chance of it returning unexpectedly.
- Locate and note the water drain valve (B11 Ch1) to stop frost bursting pipes.

### Step 3 — Cut the load
1. Line the outside wall and window: fix plastic sheet or film on the room side of the window (tape, glued strips, nailed laths), then a blanket, mattress or insulating board over it with a gap of air between. Keep a way to open the window for ventilation and for the pipe plate.
2. Hang blankets, carpet and curtains on the other walls to make an inner skin, or build a second skin with a clothes rack and sheets. Because the adjoining surfaces dominate (7.3), inner linings on those walls help more than window film.
3. Put mattresses or rugs on the floor.
4. Block gaps beneath doors with rolled cloth, except a gap kept to supply air if a fire is used.
5. Reduce volume where possible: a smaller room-in-a-room built from blankets around beds (a "tent" of blankets) heats fewer cubic metres. This arrangement has not been tested for CO or fire here, and no fire is used in it.

### Step 4 — Dress and arrange people
Layers and dry clothing; hats; no cotton against wet skin; sharing sleeping space; sleeping off the floor on insulation. Keep the sick, children and the old in the warmest part and check them first. Dry clothes on a line before the bed, not on the stove.

### Step 5 — Decide whether to burn (the fire decision)
Answer, in order. Stop at the first "no":
1. Is there an existing flue, built for the fuel, that goes to the open air, that can be inspected from below and above and is not shared with another flat? If no, go to 2.
2. Can a window-plate stove be built (section 5) with a pipe that rises outside above the window head? If no, no fire indoors.
3. Is there a clear distance between the stove and anything that burns (walls, curtains, floor, furniture)? The clearance values for stoves depend on the stove and the wall material. This chapter does not give distances because none were verified; use the manufacturer's data if a manufactured stove is used, or ask a competent person. If no way to know, put the stove on bricks or sand on a bare concrete floor, away from walls by more than any distance you would feel is safe to put your hand to after an hour of burning, and shield wall surfaces with metal and an air gap. Unverified.
4. Is a fire watcher, awake and sober, available for the whole burn? If no, no fire.
5. Is a CO detector fitted, or is every sleeper in a different room from the fire, with an opening to outside open? If no, the fire is burned only while all people are awake.

### Step 6 — Lighting and running the fire (if allowed)
1. Open the supply air opening (a window crack at the far side) before lighting.
2. Light a small, hot fire; confirm the smoke goes up the pipe within a minute; if smoke enters the room, put the fire out and open windows.
3. Burn only dry, clean wood. Never treated, painted or pressure-treated wood, plastics, foam or rubber: they give off toxic gases and tar.
4. Do not close the stove's air supply fully to make it last: a smouldering fire produces the most CO. Burn briskly and let it go out, rather than damp down.
5. Never leave it, never let people sleep in the room while it burns, and let the fire burn down and the stove cool before sleeping. A hot stove left unvented overnight is an exclusion; accept a cold room at night with insulation and bodies.
6. After burning, put the ash in a metal pail with a lid, away from anything that burns, and treat it as live for several days (the common guidance is about three days; unverified here).

### Step 7 — Water and sand in place
Keep the buckets full and beside the door. A fire in a multi-storey building spreads by floors and stairs and by burning curtains; the response is to leave early and warn others, not to fight a large fire.

### Step 8 — Daily checks and log
Temperature morning and evening; wood used; a person with a headache, dizziness or nausea that began in the room: carbon monoxide until proved otherwise.

## 9. Drawings
Plate B11-F02 (development/illustrations/B11/B11-F02-one-warm-room.svg): plan and section of the example room with the 49 m² of cold adjoining surface marked, the window-plate stove pipe, a supply-air opening, the fire watch kit and a "never" panel. Monochrome, with the example dimensions, not to scale in the pipe detail. Draft, XML checked, not print-proofed.

## 10. Measurements, tolerances and logs
- Room dimensions to ±1 cm; areas by multiplying; U-values are not measured here and carry an uncertainty of up to ±50%. A thermometer read twice daily is the only direct check of the result.
- Rough reading without a thermometer (ASSUMED, not a standard): breath visible and water in a bowl skinning with ice: about 0 °C or below; breath not visible, hands working without gloves for an hour: about 10 °C or above.
- Record: date, time, outside temperature, room temperature, kg of wood burned, hours of burn, people in the room, any symptoms.
- CO readings (if a detector is available): note ppm and time; compare with 7.8.

## 11. Inspection and tests
- **Gas smell:** rotten-egg odorant. Leave, shut the meter valve if you can do so without a spark, warn the building. Do not use matches, lighters, switches or phones near it. Do not return until a competent person has cleared it.
- **Smoke-draught test of an existing flue:** with the window plate open, hold a smoking rag or lit twist of paper at the stove opening before lighting; the smoke should be drawn into the flue steadily. If it spills into the room the flue is blocked, cold or being overpowered by wind; do not light.
- **Flue inspection:** look up from below with a light and look down from the roof or window for soot falls, nests, collapsed liner, cracks. Blockages are common after long disuse.
- **CO detector function:** if available, press its test button; replace batteries; a detector alarm is evidence to leave and ventilate, not to open the stove door.
- **Symptoms are a test result:** more than one person with a headache in the room, or symptoms that improve outdoors, point to CO. Move them to fresh air, open windows, put out the fire, and seek medical help if it is available (A03). Do not return to the room until it has been ventilated for a long time and the source has been removed.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Smoke into the room when lighting | Cold flue, blocked flue, wind, no supply air, tight room | Put out; open window opposite; warm the flue with burning paper at the base; re-test; if it repeats, no fire |
| Headache, drowsiness, nausea in several people | CO | Fresh air at once, fire out, ventilate, medical help, no re-entry |
| Fire in the wall plate or frame | Pipe too close to combustible material | Water, evacuate if it spreads; rebuild with larger clay/brick ring |
| Rust-brown or tar leakage from joints | Pipe sloped wrong way or joints not overlapped downhill | Re-assemble, male end down; more draught (a hotter fire) |
| Room too cold despite burning | Loss from neighbours dominates (7.3) | Line walls; reduce room size; accept a lower target |
| Condensation and mould | Closed room, people breathing, wet clothes | B04 Ch1; ventilate briefly; keep damp clothes out |
| Frozen pipes burst | Water left in pipes | B11 Ch1 order of operations; drain before the freeze |

## 13. Maintenance
Sweep the pipe: wood tar (creosote) collects; remove it weekly when burning daily (the interval is ASSUMED). Check wires and joints, rust through of thin sheet steel (a few weeks in heavy use; ASSUMED), cracked bricks and the plate fixing. Empty ash into the covered metal pail. Check the detector battery. Re-run the heat estimate when conditions change.

## 14. Resource use
Wood per day by 7.5. Scrap sheet steel, bricks or sand, wire, clay. Water in buckets (two buckets ≈ 20 L; part of the building's water store, B11 Ch1). Labour: two to four person-days to line a room and fit a window plate (ASSUMED).

## 15. Environmental limits
Strong wind can reverse the draught; a tall building can have wind pressure on the window plate. Very cold weather (−15 °C and below) raises the load to about 2 to 2.5 kW in the example, impractical to meet by wood alone. High humidity and no ventilation give condensation. The method needs outside air that is not itself smoky: in a district with many fires the air can carry smoke; stay low and check detectors.

## 16. Risks and hazards
- **Carbon monoxide poisoning:** fatal and silent. Mitigate by venting, detectors, staying awake with fire, no charcoal, no generators, no gas oven.
- **Fire:** in a multi-storey building, spread by stairs, curtains and wall voids. Do not leave a fire; keep exits clear; agree a leaving signal.
- **Burns and scalds:** from stoves, pipes, hot bottles.
- **Cold injury:** hypothermia and frostbite; see A03; the old, the sick and small children first.
- **Toxic fumes from burning treated materials.**
- **Structural collapse when cutting or loading a floor:** a heavy stove, bricks and water on a floor add load; keep to the ground slab or against a bearing wall; specialist check (a future B11 chapter).
- **Exclusions:** never use charcoal, gas ovens, camp stoves, generators or flameless chemical heaters indoors (CDC).

## 17. Notes on checks
- Calculations run by the script once by the author; no independent re-run yet. The figures in 7.3 and 7.5 were compared with the script printout line by line.
- Sources read this run: CDC CO page (symptoms and appliance advice) via WebFetch summary; Health Canada CO page (limits 25 ppm one hour, 10 ppm 24 hours; 28.6 and 11.5 mg/m³); German Environment Agency PDF listing WHO 2021 values (100/35/10/4 mg/m³ for 15 min/1 h/8 h/24 h); WHO Housing and Health Guidelines chapter on cold (via WebFetch summary; the summary noted the source is inconsistent on the certainty of the insulation recommendation). The WHO values were not read from the WHO document directly.
- Not checked: U-values, body heat, wood heating value, stove efficiency, ventilation rates; stove clearances; creosote cleaning interval; hot-water scald limit; ash-handling duration; any drum or stove design; CO emission rates (none given); whether a window-plate stove achieves the draught in 7.6 in practice; the 12 °C survival minimum.
- Needs specialist review: fire safety, chimney and stove, gas safety, public health and medicine (hypothermia and CO), structural.
- Not tested: nothing in this chapter has been field-tested.

## 18. Paper forms
**Form B11-H1 — Room heat estimate**
Room ____ m × ____ m × ____ m, V = ____ m³. Outside wall net area ____ m² × U ____ = ____ W/K. Glass area ____ m² × U ____ = ____ W/K. Adjoining surfaces ____ m² × U ____ = ____ W/K (use a different ΔT for each: room minus neighbour). Ventilation 0.335 × n ____ × V = ____ W/K. Loss = Σ(UA × ΔT) = ____ W. People ____ × 80 = ____ W. Net need ____ W. Wood per day = net × 86,400 ÷ (15 × 10⁶ × eff ____) = ____ kg.

**Form B11-H2 — Fire decision (answer yes or no; stop at the first no)**
Flue exists and passes smoke test ___ / window-plate stove built ___ / clearance achieved ___ / watcher awake ___ / detector or sleepers elsewhere ___ / buckets and sand in place ___ / gas shut off ___.

**Form B11-H3 — Daily log**
Date ___ Outside °C ___ Room °C ___ Wood kg ___ Burn hours ___ People ___ Symptoms (headache, dizzy, nausea) ___ Ash emptied ___ Detector reading ___ ppm.

## 19. Cross-references
B11 Ch1 (water); B02 Ch H (heat-loss method); B04 Ch1 (damp); A01 sanitation; A03 (hypothermia, carbon monoxide poisoning first aid, to be checked when A03 is complete); A04, A07 (units); C-series (fire and contamination); a later B11 chapter on safe entry and structure.

## 20. Sources and verification status
| Item | Source / status |
|---|---|
| CO symptoms, never burn charcoal or use generators indoors, no gas-oven heating, no unvented stove for cooking or burning, no camp stoves or flameless chemical heaters indoors | CDC, Carbon Monoxide Poisoning Basics, https://www.cdc.gov/carbon-monoxide/about/index.html, read 2026-12-04 via WebFetch summary |
| 25 ppm (28.6 mg/m³) one hour; 10 ppm (11.5 mg/m³) 24 hours; COHb above 2.0% above these | Health Canada, Residential Indoor Air Quality Guideline: Carbon Monoxide, https://www.canada.ca/en/health-canada/services/publications/healthy-living/residential-indoor-air-quality-guideline-carbon-monoxide.html, read 2026-12-04 via WebFetch summary |
| WHO 2021: 100 / 35 / 10 / 4 mg/m³ for 15 min / 1 h / 8 h / 24 h | German Environment Agency, https://www.umweltbundesamt.de/sites/default/files/medien/4031/dokumente/guide_values_for_carbon_monoxide_2021.pdf, read 2026-12-04 via WebFetch summary; not read in the WHO original |
| 18 °C proposed as a safe and well-balanced indoor temperature; higher for vulnerable groups; moderate certainty; insulation conditional recommendation | WHO Housing and Health Guidelines 2018, https://www.ncbi.nlm.nih.gov/books/NBK535294/, read 2026-12-04 via WebFetch summary |
| ppm to mg/m³ factor 28.01/24.45; air heat capacity; chimney draught formula; water specific heat 4.186 kJ/kg·K | Physical constants and standard formulas; arithmetic checked by script; not individually source-opened this run |
| U-values, body heat 80 W, 15 MJ/kg wood, efficiencies, air changes, cleaning and ash intervals, 12 °C minimum, 60 °C scald limit, clearances | ASSUMED, unverified |
| Everything in the chapter | DRAFT. Not specialist-reviewed; not tested; independent calculation re-run pending. |
