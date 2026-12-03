# A01 Chapter 3 development increment — Stove, chimney and carbon-monoxide safety: draft, flue sizing, termination, make-up air, CO accumulation and alarm limits

Status: DRAFT, calculation-checked by the author only. Arithmetic is in review/calc/a01_stove_chimney_co_checks.py (output a01_stove_chimney_co_checks.out.txt, all checks pass); figures from review/calc/a01_ch4_make_figures.py. Health Canada CO limits, UL 2034 alarm response times and the "3-2-10" chimney termination rule were read from web pages on 2026-12-04 (element 20). Everything else is textbook physics or an assumption that is labelled as such. No physical test, no specialist (certified chimney/WETT-type inspector, fire-safety, medical) review, no print proof. Supplements, and does not replace, original Vol 1 Ch 3 §8 and §9 (retained unchanged). It is not a building-code document: where a stove has a manufacturer's plate, the plate and the local code rule over this chapter.

Companion chapters: fuel budget (A01 Ch3 fuel-and-firewood increment, file A01-ch3-20261203T201012Z), cold-refuge heat budget (A01 stage 01 increment), first aid and CO poisoning treatment (original Vol 1 Ch 4 §6.6; A01 first-aid increment NOT YET DRAFTED).

## 1. Purpose
A stove is the single most useful and the single most dangerous object in a cold-season shelter. It supplies the heat computed in the cold-refuge and fuel chapters, and it is the usual source of house fires and carbon-monoxide (CO) deaths after a long power or gas outage. The original chapter says what to do (check the chimney, keep clearances, crack a window, keep a CO alarm). This increment adds the numbers behind those rules so a household can: (a) tell whether a chimney will draw in the cold, (b) size the fresh-air opening a burning stove needs, (c) understand why opening a window is NOT a defence against a stove that spills flue gas into the room, (d) set the height of the chimney top, (e) measure draft with a home-made gauge, and (f) know what to do, and what not to do, when CO is suspected. Every number comes with its formula, an example worked by hand, and its limits.

## 2. Principles
1. A chimney is a column of hot, light gas. The pressure difference that pushes smoke up is the weight difference between that column and an equal column of outdoor air. Taller and hotter means stronger draft; a cold flue or a warm outdoors weakens it (section 8.1).
2. The draft is small. At 4 m and −20 °C outdoors it is about 22 Pa, or about 2 mm of water column, about 1/4600 of atmospheric pressure. A closed door, an exhaust fan, a second fire or a tight house can overpower it. When a stove draws backwards it spills flue gas, which contains CO, into the room.
3. CO is made when carbon burns with too little air or at too low a temperature, and is carried by the same flue gas that the chimney is supposed to remove. Two separate things must therefore be right: the chimney must carry the gas out (draft and tight joints), and the room must have air to give the fire (make-up air). Fixing only one does not make the room safe.
4. You cannot see, smell or taste CO. Symptoms are non-specific (headache, nausea, tiredness) and sleepers may not wake. A working alarm is a safety device; its absence is a reason for extra caution, not a reason to trust your nose.
5. Creosote (tar and soot condensed from wood smoke) and the stove's own surface heat cause the fires. Both are controlled by burning dry wood hot, keeping pipe clearances and cleaning the flue.
6. Draft, CO build-up and clearances are not measurements of your building. The calculations below give orders of magnitude to guide design and teaching; the only real check is a commissioning test with a gauge, a smoke test and an alarm (section 7).

## 3. Prerequisites
Fuel-budget and cold-refuge chapters (how much heat is needed, how much wood burns per hour). Ability to measure lengths and read a tape or marked pole. Basic arithmetic with squares, square roots and exponents (the exponent in section 8.5 can be replaced by Table 9). Basic metalwork if a pipe must be made (section 4). A person who will be the fire-watcher and has read sections 10 and 11.

## 4. Materials, tools and how to make them
Standard (manufactured items): certified wood stove with data plate; factory insulated chimney or masonry flue with liner; steel stovepipe; roof thimble and flashing; cap; floor protector; CO alarm; chimney brush.

Tool-making and substitution paths (so no step ends at "obtain a manufactured part"):
- **Chimney brush substitute.** A weighted bundle (heavy chain, a sack of rags with a stone, or a bundle of green evergreen branches) on a rope, lowered from the top and pulled up and down (original Ch3 §8.2). It scrapes soot but poorly removes glossy creosote. If glaze is present, do not use the stove until it has been broken off by scraping with a stiff wire brush or a flue-sized cutter made from a hoop and wire, or the section is replaced. Stop condition: if the flue has thick, hard, shiny, honeycombed deposits, stop; rebuild or replace the flue section.
- **Stovepipe from sheet steel.** Sheet mild steel (never galvanised: zinc fumes; original Ch3 §2.4 warning) about 0.5 mm thick, cut to width = π × D + 20 mm lap (for a 150 mm pipe: 3.1416 × 150 = 471 mm + 20 = 491 mm), rolled round a post or drum, and the seam locked with a folded edge or screws every 50 mm. Crimp one end by hammering it down on a former (a short post about 10 per cent smaller). Assemble with the crimped (male) end pointing down toward the stove so liquid creosote runs back into the stove. Fasten each joint with at least 3 sheet-metal screws. Single-wall pipe of this type is a stopgap: it radiates heat strongly and needs the large clearances in Table 6; a purchased or salvaged insulated chimney is better.
- **Spark screen / cap mesh.** Steel mesh, openings about 6 to 12 mm (the usual figure; unverified here). A finer mesh clogs with soot and kills the draft; a missing mesh lets embers out onto a roof.
- **Draft gauge (water manometer).** A clear tube (hose or an aquarium line) bent into a U, half-filled with water, fixed to a board with a ruler. 1 mm of water difference = 9.81 Pa (section 8.6). For the small drafts of a stove the inclined version (tube laid at about 1 in 10) reads about ten times longer; see Table 11.
- **Smoke pencil.** A thin stick of smouldering punk wood, incense or a twisted strip of rope or cloth, to watch which way smoke is drawn at a door gap, a window crack or a joint. This is a qualitative check that costs nothing.
- **Non-combustible floor protector.** Stone, brick or tile on sand, or sheet steel on a 25 mm air gap, extending 40 cm in front of the stove door and 20 cm at each side (original Ch3 §8.2; unverified against code).
- **Ash bucket.** A metal pail with a metal lid, set outdoors on bare ground or snow, away from walls.
- **CO alarm.** There is NO equivalent improvised detector in this chapter. A battery-powered CO alarm from stock, a vehicle or a shop is the only validated detection path; if none exists, use the practices in section 6 (last resort).

## 5. Substitutions
- No stovepipe: use salvaged steel flue pipe, clay or steel flue liner, or a masonry chimney of brick or stone with a clay or steel liner. Never use aluminium, plastic, galvanised pipe, a gas-appliance vent (type B or similar) or a water-heater vent for wood smoke (original Ch3 §8.2).
- No thimble: pass the pipe through a hole in sheet steel on cement board or masonry, with the clearances of Table 6. Do not pass bare pipe through wood, plastic or a window frame.
- No clean-out door: a removable pipe section (a tee with a cap) at the base of the chimney, where it can be cleaned.
- No mesh: nothing equivalent for embers. Without any cap or screen, add vertical distance, and wet or snow-cover the roof during first fires; hot embers on a cedar or asphalt roof are a documented fire path (unverified here).
- No gauge: use the smoke-pencil test plus the light-it-and-watch test of section 7. A strip of tissue or cloth hung in front of an opened stove door shows draft direction; it does not measure it.
- No alarm: see section 6, last resort.

## 6. Four operating conditions
**Standard.** Certified stove installed to its plate and local code, factory insulated chimney, clearances per plate, a draft or flue-gas check at commissioning, an annual flue inspection and cleaning, a hard-wired or battery CO alarm on every sleeping level and near the stove, spare batteries, dry split wood (about 20 per cent moisture or less), an ash bucket, an ABC extinguisher or sand, a fire-watcher for the first night of any new stove.

**Resource-constrained.** An old or salvaged stove and a chimney of unknown condition. Do the full inspection of section 7.2 and a commissioning test (7.3) before the first fire; replace or repair anything cracked, rusted through or loose. Keep a larger distance than the minimum (add 50 per cent). Keep a CO alarm and test it. Burn only small fires until the chimney has been checked after the first hour (warm, no leaks, no odour). Clean the flue after the first 2 to 4 weeks of use because new fuel and low burns deposit quickly.

**Emergency.** The house heating is lost in a cold snap; there is a stove or fireplace but the chimney cannot be inspected properly (no light, ladder, daylight). First choice is to move to a room or building with a known-good appliance. If you must light it: inspect from the stove end with a bright light, open a door or window to give make-up air, warm the flue first (original Ch3 §8.2), burn small fires with dry wood, keep a watcher awake with a working alarm or, with no alarm, a person who is told to wake all sleepers if anyone has a headache (section 10), and put the fire out and open the building at the first sign of smoke in the room. Consequence of NOT heating: hypothermia risk (cold-refuge chapter); the consequence of an unchecked flue: fire or CO. Neither risk is zero; the risk is reduced by choosing the smallest heated space, using only the shortest possible burns, and having two ways out.

**Last resort.** No chimney, a damaged chimney, or no alarm and no watcher. Do not burn anything indoors. Remain dressed and grouped (cold-refuge chapter) or move. If a fire is the only thing that will prevent death by cold and there is no alternative, an outdoor fire with a windbreak and a reflector, with people taking turns to warm themselves and returning to the insulated shelter, does not carry the CO-in-a-room risk. This choice and its limits must be discussed with everyone involved before it is made (consent, proportionality); it does not make an unverified improvisation proven.

## 7. Steps

### 7.1 Principles of siting
1. One stove in the smallest practical space, near a chimney path that is as straight and as vertical as possible (original Ch3 §7).
2. Keep the pipe run short and mostly vertical: fewer elbows, no long horizontal run (original Ch3 §8.4: pitch about 2 cm per 30 cm of horizontal run; unverified).
3. Locate the stove away from doors that will draw cold air across it and away from the bed.
4. Give the fire a low fresh-air path (section 8.3, Table 7).

### 7.2 Inspection before the first fire of a season (or ever)
1. Look into the stove: cracks in the body, door seal gone, warped parts, firebrick missing. Do not burn with a cracked firebox.
2. Look up the pipe and flue with a bright light and a mirror at the stove end. Check for blockage (birds' nests, debris, snow, ice, a cap choked with soot).
3. Walk the pipe. Joints must be screwed and the crimps point down. No gaps at joints. No rust-through or pinholes.
4. Check every pass-through (wall, ceiling, roof): thimble present, clearances of Table 6, flashing tight, no charring of nearby wood (dark or cracked wood next to a pipe is a warning that it has been overheated before; replace or shield it).
5. Check creosote: dry soot can be brushed off; glossy, tar-like, hard "glaze" or honeycombed deposits is more dangerous. The original text recommends cleaning when deposits exceed about 3 mm; I could not confirm that number from a primary source this run, so treat it as an unverified rule of thumb. Clean when you see any glossy build-up, regardless.
6. Check the top: cap and mesh clear; termination height per Table 5.
7. Check the floor protector and clearance to walls and furniture (Table 6).
8. Test the CO alarm (press the test button) and record the date; replace batteries, and replace the alarm after the end-of-life date on its label (the original says 5 to 10 years).

### 7.3 Commissioning (first lighting after any repair, and each new season)
1. Close the doors. Place a smoke pencil, tissue or flame near the front of the stove door gap and the nearest door crack to see air movement.
2. Warm the flue: hold a lit roll of paper or a small, fast fire of kindling at the top of the stove for 1 to 3 minutes with the door ajar until the smoke goes up (original Ch3 §8.2).
3. When it draws, add small dry fuel. Keep the door closed when the fire has caught.
4. If a gauge is available, measure the draft at a drilled test hole in the pipe about 0.5 m above the stove, with the fire burning for 15 minutes. Compare with Table 1 (theoretical values are upper bounds). A minimum of about 12 Pa is often quoted for wood stoves (UNVERIFIED; use the manufacturer's figure when available). A reading well under the quoted minimum means: do not rely on the stove; fix the chimney first.
5. Check for smoke at every joint with the smoke pencil on the downwind side. Seal or tighten any leaking joint (screws; stove cement; do not pack combustible material).
6. At 15, 30 and 60 minutes after the first fire, touch-test (with the back of the hand, 5 cm away, not on) the pipe and nearby wall to check the heat is not rising toward combustible material; stop and shield if warm.
7. Watch the CO alarm for one hour. Any alarm, any smoke in the room, any headache: follow section 11.
8. Record date, wood, draft, and observations in the stove log (section 12).

### 7.4 Daily use
1. Open the damper and air inlet fully; use a top-down or small kindling fire; let the chimney draw before closing the door (original Ch3 §8.2).
2. Burn hot; reduce air gradually when the load is burning well. Do not damp a fire to a smoulder: it produces CO, creosote and smoke (section 8.5 and the CO table).
3. Never close the damper or seal the stove on live coals (original §9.1).
4. Load no more than two-thirds full; keep one day of wood, no closer than 1 m.
5. Ash only into the metal pail, outdoors, away from buildings (ash stays hot for days).
6. Never use flammable liquids to start or revive a fire.
7. Never leave a lit stove with sleepers unless a fire-watcher is awake, or the alarm and the commissioning checks show the installation is sound AND a cooling-off period is acceptable (tent stoves cool within about 1 hour; original Ch2 §7.4).
8. Keep clothing, bedding and fuel out of the clearance zone.
9. Check the pipe and cap for build-up weekly while burning daily; clean per section 9.

## 8. Measurements, formulas and worked examples

### 8.1 Draft in a chimney
Pressure difference at the stove outlet when the stack is a column of height H and mean flue-gas temperature T_f (K) in outdoor air at T_o (K):

ΔP = C × H × (1/T_o − 1/T_f), with C = p × M × g / R.

With p = 101 325 Pa, M = 0.02896 kg/mol (flue gas treated as air), g = 9.80665 m/s², R = 8.314 J/(mol·K), C = 3461 Pa·K/m (the script prints 3461.2). In Edmonton (about 668 m), p is about 93.6 kPa and draft is about 92 per cent of the sea-level value (isothermal approximation, scale height 8.4 km assumed).

Worked example: H = 4 m, outdoor −20 °C (253.15 K), mean flue gas 150 °C (423.15 K):
1/253.15 = 0.0039502, 1/423.15 = 0.0023632, difference 0.0015870;
ΔP = 3461 × 4 × 0.0015870 = 21.97 Pa. (At 668 m elevation: 20.3 Pa.)

Table 1 — Theoretical draft ΔP (Pa), mean flue temperature 150 °C (script output).

| H (m) | −30 °C | −20 °C | −10 °C | 0 °C | +15 °C |
|---|---|---|---|---|---|
| 3 | 18.2 | 16.5 | 14.9 | 13.5 | 11.5 |
| 4 | 24.2 | 22.0 | 19.9 | 18.0 | 15.3 |
| 5 | 30.3 | 27.5 | 24.9 | 22.5 | 19.2 |
| 6 | 36.3 | 33.0 | 29.8 | 27.0 | 23.0 |
| 8 | 48.4 | 43.9 | 39.8 | 35.9 | 30.7 |

Table 2 — Effect of mean flue-gas temperature, H = 4 m, outdoor −20 °C.

| T_f (°C) | 60 | 90 | 120 | 150 | 200 | 250 |
|---|---|---|---|---|---|---|
| ΔP (Pa) | 13.1 | 16.6 | 19.5 | 22.0 | 25.4 | 28.2 |

Lessons from the tables: (1) A chimney that is only 3 m tall in mild weather (+15 °C outdoors) and a flue at 150 °C gives about 11.5 Pa, which is around, or below, the usual minimum draft figure; the same stove in a −20 °C winter gives 16.5 Pa. Draft is poorest in warm, still shoulder-season weather and in early autumn, the time of year when stoves are first lit. (2) A cold start has almost no draft: a flue at 0 °C, outdoors −20 °C and H = 4 m gives only 4.0 Pa, and a flue the same temperature as the air gives 0 Pa; this is the reason to warm the flue first. (3) Draft rises about 5 Pa for each extra metre at −20 °C: lengthening a stack is a cheap way to improve a weak draft (but watch the clearances and the wind loads on a tall free-standing pipe). (4) A cool flue (long exposed pipe, uninsulated outdoor chimney) lowers the mean T_f and reduces draft AND promotes creosote condensation (below).

Limits: T_f is the mean over the stack, not the temperature at the stove; it falls with height and with exposed pipe. The wind can add or subtract much more than 20 Pa across a roof. The calculation also neglects the pressure drop in the stove and the damper (section 8.4). The figure is therefore an upper bound on what a measuring gauge will show.

### 8.2 House stack effect and why a stove can draw backwards
A heated house acts as a chimney too. At room 20 °C and outdoors −30 °C the pressure difference per metre of height is 3461 × (1/243.15 − 1/293.15) = 2.43 Pa per metre. A house with leaks high up (upper-floor windows, attic hatch, a fireplace flue) draws warm air out at the top and pulls cold air in near the ground; the neutral plane is somewhere in between. A stove sited below the neutral plane sees extra suction from the house on its chimney; a stove in an upper room sees reverse pressure. An exhaust fan, a second fireplace flue, a dryer vent or a kitchen hood adds to the competition for air. If the combined effect exceeds the chimney draft, smoke and CO spill into the room. Remedies: a dedicated low make-up air opening for the stove room (section 8.3), shutting competing flues and exhausts, a warmer and taller chimney.

### 8.3 Combustion air and make-up air
The air a stove burns comes from the room, the stove's own air inlet, or a duct. For dry wood with composition (by mass, assumed typical, not measured here) carbon 50 per cent, hydrogen 6 per cent, oxygen 43 per cent, ash 1 per cent:
O₂ needed = C/12.011 + (H/4)/1.008 − O/31.998 = 0.04167 + 0.01488 − 0.01344 = 0.04307 kmol per kg dry wood (script prints 0.04307).
Air (20.95 per cent O₂) = 0.04307 / 0.2095 = 0.2056 kmol = 5.95 kg per kg of dry wood (stoichiometric).
Real stoves use an excess-air factor λ (assumed 2.0 for a well-run stove, higher for open fires): actual air = λ × 5.95 × (1 − w) kg per kg of wet wood, w = moisture on a wet basis.

Worked example: 3 kg/h of wood at w = 0.20, λ = 2.0: 2.0 × 5.95 × 0.8 × 3 = 28.6 kg/h of air = 23.7 m³/h at 20 °C (ρ = 1.204 kg/m³). A 40 m³ room therefore loses 0.59 room volumes per hour to the stove alone. At λ = 1.5, 2, 3, 4, the air for 3 kg/h is 17.8, 23.7, 35.6, 47.5 m³/h. The stove removes this air from the room; fresh air must enter somewhere. If the only entry is the chimney, the stove draws backwards.

Opening area for make-up air: Q = C_d × A × √(2ΔP/ρ). With C_d = 0.6 (assumed sharp-edged opening), ΔP = 2 Pa across the opening, ρ = 1.204: v = √(2 × 2/1.204) = 1.82 m/s; A = Q / (C_d v) = (23.7/3600) / (0.6 × 1.82) = 0.00603 m² = 60 cm² (about an 8.8 cm round hole).

Table 7 — Minimum make-up opening, burn rate 3 kg/h of 20 per cent wood, λ = 2.

| Pressure across opening | 1 Pa | 2 Pa | 4 Pa |
|---|---|---|---|
| Opening area | 85 cm² | 60 cm² | 43 cm² |

Check against the original rule "crack a window about 2 cm": a window open 2 cm × 90 cm wide has 180 cm², about three times the 2-Pa figure, so the original rule is generous for a stove burning 3 kg/h at moderate pressure difference. It is a rule for combustion air. It is NOT a rule for CO safety (section 8.5): the room still fills with CO if flue gas spills in.
Limits: C_d, the pressure across the opening and λ are all assumed; a tight room and a strong chimney can need more. If the opening can be blocked by snow, or sits where cold air blows across sleepers, make it low in a wall near the stove, not in the sleeping area.

### 8.4 Flue size, velocity and pressure losses
Flue gas mass per kg wet wood = λ × 5.95 × (1 − w) + (1 − w)(1 − ash) + w. With w = 0.20, λ = 2.0 that is 9.52 + 0.792 + 0.20 = 10.5 kg/kg. At 3 kg/h and a mean flue temperature of 150 °C (density 0.835 kg/m³ for air-like gas at 423 K), the volume flow is 0.0105 m³/s.

Table 8 — Flue-gas velocity for 3 kg/h at 150 °C.

| Flue diameter (mm) | 100 | 125 | 150 | 200 |
|---|---|---|---|---|
| Area (cm²) | 78.5 | 122.7 | 176.7 | 314.2 |
| Velocity (m/s) | 1.34 | 0.86 | 0.59 | 0.33 |

Loss in the stack ≈ (K_total + f × L / D) × ρ v² / 2, with assumed K_total = 3 (entry, bends, cap) and Darcy friction factor f = 0.03. For H = 4 m, a 150 mm flue at 3 kg/h: loss = (3 + 0.03 × 4 / 0.15) × 0.835 × 0.59² / 2 = 3.8 × 0.145 = 0.56 Pa (script 0.56). The remaining margin of about 21 Pa is large because this model leaves out the stove's internal baffles, the damper, the fire bed resistance and the pipe bends. It is therefore NOT a prediction of the draft available at the stove. The point of the calculation is the ordering: velocities are small, so friction losses are small, so draft is mostly "used up" by the appliance and by competing flows (house stack effect and wind), not by the stack. Do not conclude from the model that any size will do:
- A flue much larger than the stove outlet is slow and cool, so condenses creosote (the original text and common practice: do not reduce the flue size below the stove outlet area, and do not use a much larger flue; unverified here).
- A flue smaller than the stove outlet (100 mm on a 150 mm stove outlet) chokes the fire when the stove is run hard: at 5 kg/h the 100 mm flue loses 8.7 Pa in the model, 40 per cent of the available draft.

### 8.5 CO in a room: build-up and why ventilation alone is not a defence
Single well-mixed zone: C(t) = G / (V·a) × (1 − e^(−a·t)), steady state C∞ = G/(V·a), where G = CO entering the room (m³/h), V = room volume (m³), a = air changes per hour (h⁻¹). Result × 10⁶ gives ppm. The model ignores CO leaving by adsorption or reaction, mixing delays and any CO absorbed by people.

ILLUSTRATIVE scenario (assumed, not measured): the stove is damped down to a smoulder, burning 1 kg/h of 20 per cent wood with λ = 1.2 gives 5.57 m³/h of flue gas (at 20 °C equivalent). Suppose the smouldering flue gas carries 2 per cent CO (20 000 ppm; an assumed illustrative value) and 5 per cent of it spills into the room: G = 5.57 × 0.02 × 0.05 = 0.00557 m³/h = 5.6 L/h CO. Room 40 m³.

Table 9 — CO in the room (ppm), illustrative scenario (script output).

| Air changes per hour | 0.5 h | 1 h | 2 h | 4 h | 8 h | Steady state |
|---|---|---|---|---|---|---|
| 0.1 (very tight) | 68 | 133 | 253 | 459 | 767 | 1393 |
| 0.2 | 66 | 126 | 230 | 384 | 556 | 696 |
| 0.5 | 62 | 110 | 176 | 241 | 274 | 279 |
| 1.0 | 55 | 88 | 120 | 137 | 139 | 139 |
| 2.0 | 44 | 60 | 68 | 70 | 70 | 70 |

Time to reach alarm and guideline levels (hours): ACH 0.1: 0.18 (25 ppm), 0.52 (70), 1.14 (150), 3.39 (400); ACH 0.2: 0.18, 0.53, 1.21, 4.27; ACH 0.5: 0.19, 0.58, 1.55, never; ACH 1.0: 0.20, 0.70, never, never.

What this shows (for teaching, not for prediction): (1) Even at 1 air change per hour, which is a very leaky house, a modest spill reaches 25 ppm (the Health Canada 1-hour guideline) in about 12 minutes and 70 ppm in about 40 minutes. (2) At 0.5 ACH the same spill sits near 280 ppm. Opening a window helps, but at the scale of ventilation that a 2 cm crack achieves it does not make the room safe while the source continues. The cure is to stop the spill: fix the draft, stop the damped burn, put the fire out. (3) Peak CO appears hours into a night burn, while people sleep.

Exposure limits and alarm response (sources in element 20):
- Health Canada residential guideline: 25 ppm (28.6 mg/m³) 1-hour average; 10 ppm (11.5 mg/m³) 24-hour average. Check: 25 ppm × 28.01/24.45 = 28.6 mg/m³ at 25 °C (script).
- UL 2034 alarm response: 70 ppm alarm within 60 to 240 minutes; 150 ppm within 10 to 50 minutes; 400 ppm within 4 to 15 minutes. These are the times by which an alarm must sound, not times at which harm begins.
- Alarm timing means a sleeping person can be at 70 ppm for up to 4 hours before a compliant alarm sounds. Do not set the alarm off as a measure of safety; treat any alarm as real until proved otherwise.

Haldane equilibrium (upper bound on blood carboxyhaemoglobin, COHb%, after many hours at a steady level): COHb/O₂Hb = M × pCO/pO₂ with M assumed 220 and pO₂ fraction 0.209. Worked example, 100 ppm: ratio = 220 × 100×10⁻⁶ / 0.209 = 0.1053; COHb = 0.1053/1.1053 = 9.5 %.
Table 10 — Equilibrium COHb (assumed M = 220): 10 ppm 1.0 %; 25 ppm 2.6 %; 35 ppm 3.6 %; 70 ppm 6.9 %; 150 ppm 13.6 %; 400 ppm 29.6 %; 800 ppm 45.7 %.
This table is NOT a time course. Reaching equilibrium takes many hours at low levels; breathing rate, activity, anaemia, altitude and smoking all change it. I have not included a uptake time model because I could not verify the Coburn-Forster-Kane constants this run. Do not use Table 10 to decide that a given exposure is "safe for N hours"; do not use it to diagnose anyone.

### 8.6 Draft gauge
Pressure from a water column: ΔP = ρ g h = 1000 × 9.80665 × h(m); 1 mm of water = 9.81 Pa. Table 11 gives the column heights for typical drafts.

Table 11 — Water-column height and inclined-tube reading (tube slope 1:10, sin θ = 0.0995).

| Draft (Pa) | 4 | 8 | 12 | 20 | 30 |
|---|---|---|---|---|---|
| Height h (mm) | 0.41 | 0.82 | 1.22 | 2.04 | 3.06 |
| Length along inclined tube (mm) | 4.1 | 8.2 | 12.3 | 20.5 | 30.7 |

Worked example: a draft of 12 Pa is 12/9.81 = 1.22 mm of water. In a vertical U-tube you read the difference between two levels about 1 mm apart, which is hard; with the tube laid at 1:10 the water moves 12.3 mm along the tube, which a millimetre scale shows clearly. Calibrate by raising one leg a known height (1 mm in a vertical tube → 9.81 Pa).
Method: connect one end by a tube (a hose plugged into a drilled 6 mm hole in the pipe about 0.5 m above the stove, hole later closed with a screw or stove cement) and leave the other end open in the room. Read when the fire has burned for at least 15 minutes. Uncertainty: wind gusts, a leak around the tube, temperature of the water and zero reading. Limits: the figure is for the installation at that time of year; it will vary by 2 to 3 times with weather. This is a test aid, not a safety certificate.

### 8.7 Chimney termination (the "3-2-10" rule)
The usual rule (NFPA 211 as repeated in several installer sources; Alberta code requirements are not quoted from a primary source here and must be checked, e.g. CSA B365 and the Alberta Building Code): the top of the chimney must be at least 3 ft (0.9 m) above the point where it passes through the roof, and at least 2 ft (0.6 m) higher than any part of the roof within 10 ft (3 m) horizontally. Geometry for a pitched roof: at pitch 6:12 (rise/run 0.5) and a pipe passing through the roof a horizontal distance d from the ridge (d ≤ 3 m), the required length above the penetration is the larger of 0.9 m and 0.5·d + 0.6 m.

Table 12 — Required length above roof penetration, 6:12 roof (script output).

| d from ridge (m) | 0.5 | 1.0 | 2.0 | 3.0 | 4.0 | 6.0 |
|---|---|---|---|---|---|---|
| Ridge above penetration (m) | 0.25 | 0.50 | 1.00 | 1.50 | 2.00 | 3.00 |
| Required length above roof (m) | 0.90 | 1.10 | 1.60 | 2.10 | 0.90 | 0.90 |

Worked example: d = 2 m: 0.5 × 2 + 0.6 = 1.6 m, larger than 0.9 m, so the pipe projects at least 1.6 m above the roof. The jump from 2.10 m at d = 3 m to 0.90 m at d = 4 m is a feature of the rule's 3 m cut-off, not a physical change; a taller chimney is always safer for draft and for downdraft. Tall free-standing single-wall pipe needs bracing against wind; guy wires of steel, at least 3, fixed to the roof structure, not to the pipe flashing. No test data for guy tension is given here.

### 8.8 Clearances (carried from the original, NOT validated here)
Table 6 — Planning clearances quoted in the original Ch3 §8.2 and §8.4. These are the original's figures, which the original itself labels uncertain. Where the stove has a data plate, use the plate.

| Item | Distance | Note |
|---|---|---|
| Stove unshielded to wall, furniture, curtains | 1 m or more | Original; unverified |
| Single-wall stovepipe to combustible | 45 cm or more | Original; unverified; commonly 18 in (46 cm) in practice |
| Heat shield spaced off the wall | 2.5 cm air gap, non-combustible spacers | Original; reduces required distance; amount not given and unverified |
| Floor protector | 40 cm in front of door, 20 cm sides | Original; unverified |
| Stored wood, fuel, bedding | At least 1 m | Original |

## 9. Inspection, tests and maintenance
- Daily while burning: look at the pipe for glow; smell for smoke or hot paint; listen for roaring; check the alarm light; empty ash into the metal pail; check that the make-up opening is clear of snow.
- Weekly: knock soot off the cap and screen; look into the flue from the stove end with a light; check joints for tar stains.
- Monthly (first two months of heavy use, then each season): clean the flue (brush substitute in section 4); inspect creosote; clean the clean-out; test the alarm and record the date; check pipe screws.
- Cleaning method safety: only from the roof when the roof is dry and unfrozen and with a second person present (original Ch3 §8.2); otherwise clean from below.
- End of season: clean, inspect the cap and flashing, leave the clean-out closed and the cap on.
- Replace: pipe with rust-through, flashing that leaks, alarms past their end date.

Test results to record: draft (Pa) at 15 minutes; flue temperature if measurable by the pipe-surface touch test; alarm test; smoke-pencil checks; date and weather.

## 10. Failure modes and troubleshooting

| Observation | Likely cause | Action |
|---|---|---|
| Smoke into room when door opened | Cold flue, closed make-up air, wind, competing exhaust | Warm the flue; open make-up opening; stop exhausts; wait until smoke is drawing; do not leave the door open |
| Smoke from stove door at all times | Blocked flue, closed damper, wet wood, flue too small, snow/ice cap | Close air, extinguish if smoke does not clear in a few minutes; open doors; find the block |
| Smoke at pipe joints | Loose joints, creosote leaks, pipe crimped the wrong way | Cool, then screw and seal; re-point crimps down |
| Brown liquid on pipe | Creosote from wet or smouldering wood | Burn drier and hotter; clean flue; check joint direction |
| Roaring, sparks from cap, pipe glowing | Chimney fire | Section 12 |
| Headache, nausea or drowsiness while stove burns, or several people at once, or relief outside | CO exposure | Section 11 at once |
| Alarm sounds | CO (or a faulty/ageing alarm) | Treat as real: section 11 |
| Alarm silent but people feel ill | No CO at the alarm, but it may be missing it (old alarm, wrong place, battery dead) | Treat symptoms as CO until you have aired the space and found another cause |
| Pipe clearly hot at wall | Clearance too small | Shield or increase distance before next fire |
| Stove back-puffs when wind gusts | Cap lower than roof structure, wind eddy | Raise the termination (section 8.7) |
| Water or ice in the pipe at morning | Condensation from cold flue | Burn hotter; insulate; clean the pipe; use a cap |
| Stove burns very fast with red glow | Too much air, leaking door, large draft | Restrict air gradually; fix door seals |
| Room very cold even with the fire | Stove too small, wood too wet, heat going up the chimney | Fuel chapter (its section 8.1 on moisture); heat only the small room |

## 11. Carbon monoxide response (read twice)
This section follows the original Ch3 §9.1 and is not a medical protocol. Treatment of poisoning is outside this chapter's evidence and needs specialist review.
1. If anyone has a headache, nausea, dizziness, drowsiness or confusion while a fuel appliance is burning, or the alarm sounds: open doors and windows, put the fire out if this can be done safely in seconds, and get everyone outdoors into fresh air. Wake all sleepers. Carry out, do not lead, anyone who is confused.
2. Do not re-enter until the building has been aired for a long time and the source found. A smoke-pencil and the alarm do not prove the room is safe; if still in doubt, stay out and sleep elsewhere.
3. Anyone unconscious: move to fresh air, check breathing, give rescue breaths if breathing has stopped (original Vol 1 Ch 4 §6.6; A01 first-aid increment is not drafted). Keep sufferers warm and watched even after they feel better. Oxygen treatment, if medical help is reachable, is the standard treatment; this is outside what this chapter can verify, so seek medical care whenever it is reachable. Pregnant people, children, older adults and anyone with heart disease are more vulnerable (stated generally; no source read this run).
4. Find the source before relighting. If the stove or chimney is the source, do not use it until inspected.
5. Never run a generator, vehicle, charcoal grill, camp stove or any engine inside a building, garage, tent or snow shelter (original Ch3 §9.1; original Vol 1 Ch 1 §3 for vehicles).

## 12. Chimney fire and building fire
Signs: roaring or rumbling, sparks or flame at the cap, red-hot pipe. Action (original Ch3 §8.5): close the stove air inlet and damper; get everyone out if the pipe glows or fire spreads; do not pour water on the stove or pipe; check attic and walls beside the pipe; do not reuse until inspected and cleaned. After a chimney fire, treat the flue as unsafe: damaged liners and cracked masonry can let flame reach framing without any visible sign. A chimney fire in a single-wall pipe next to wood is likely to ignite it within minutes; the rule "if you cannot put a fire out in about a minute, leave and close the door" (original §9.2) applies.

## 13. Resource use and environmental limits
- Wood and time: no extra fuel for safety, but a chimney that burns hot and clean burns less wood per unit of heat. Cleaning needs a rope, a weight and about 30 to 60 minutes per season for a 5 m flue (estimate).
- Metal: salvaged sheet steel for pipe and screens; screws are a stock item that may be a scarce spare (see the tool-making chapters).
- Cold: wet snow and ice block caps and make-up openings; check after every storm. Ice on a roof prevents safe cleaning.
- Wind: strong wind creates downdraft and backpuffing; tall chimneys need bracing.
- Altitude: draft is about 92 per cent of the sea-level value at 668 m; in a mountain valley it is lower. Dry cold air makes draft stronger; warm days make it weaker.

## 14. Risks and residual risks
Fire, burns, CO poisoning, falls from roofs, smoke inhalation, creosote and heavy-metal fumes from treated or galvanised materials. Residual risk persists with any indoor combustion; it is reduced by correct installation, inspection, alarm, watcher and the smallest necessary fire. Calculated values here are not assurances. This chapter does not address gas, propane or oil appliances, whose CO behaviour and regulations are different and which need specialist information.

## 15. Cross-references
Original Vol 1 Ch 3 §2.4 (burnable and non-burnable materials), §7 (heating a room), §8 (stoves, chimneys), §9 (CO and fire). Original Vol 1 Ch 2 §7.4 (stove tent), §12 (CO in shelters). Original Vol 1 Ch 1 §2.3 (gas and electrical hazards). A01 cold-refuge heat-budget increment. A01 fuel-and-firewood increment (burn rate, moisture). Vol 5 Ch 2 §6, §7 and §11 for masonry and rocket heaters and CO exposure (not read this run). D10 Ch 1 for improvised balances and measurements. A01 first-aid (not yet drafted) for CO poisoning and burns.

## 16. Stove log (print and fill in)
Date / time lit | Outdoor temp | Wood moisture or type | Draft (Pa) at 15 min | Smoke pencil joints OK? | Alarm tested | Alarm reading | Clean/inspection | Observer | Notes
(Ruled paper with 10 columns; one line per burn.)

## 17. Illustrations
- A01-F03 Chimney draft vs height at five outdoor temperatures (monochrome line styles, fixed axes, formula under the plot). File: development/illustrations/A01/A01-F03-chimney-draft-vs-height.svg.
- A01-F04 Stove and chimney installation section with numbered parts, not to scale. File: A01-F04-stove-chimney-installation.svg. Dimensions are the planning minima of Table 6 and section 8.7, not code-validated.
- A01-F05 Illustrative CO build-up in a 40 m³ room against air-change rate, alarm and guideline levels. File: A01-F05-co-buildup-in-room.svg. Scenario assumed.
A fourth figure (a stove-pipe fabrication sequence, panels 1 to 6) is planned and not drawn.

## 18. Print-first notes
Tables 1, 2, 7, 9, 11 and 12 are static lookups so no calculation tool is needed. Figures use line styles and markers, not colour. No online-only content is required. The "3-2-10" and clearance rules are quoted in full here; links are not needed.

## 19. Open items and corrections (see CORRECTION-REGISTER, C-A01-ST-1 to 3)
1. Original §9.1 "crack a window about 2 cm whenever you burn indoors" is sound for combustion air (about 3 times the 60 cm² figure) but must not be read as CO protection (section 8.5). Additive clarification proposed.
2. Original §8.2 "clean if deposits thicker than about 3 mm" is unverified; the usual guidance wording was not confirmed here.
3. Original §8.4 and Table 6 clearances are labelled uncertain by the original and stay unverified.
4. Unverified in this chapter: the 12 Pa minimum draft; stove internal pressure drop; the CO fraction in smouldering flue gas and the spill fraction (scenario values); λ; the Haldane constant; the wood elemental composition; C_d; the 6 to 12 mm mesh size; the pipe-to-wall clearance; Alberta code references; COHb time course; creosote deposition temperatures.

## 20. Sources and verification status
Verification label: **Draft; Calculation-checked (author only).** Sources read via web search excerpts on 2026-12-04 (not full texts): Health Canada, "Residential Indoor Air Quality Guideline: Carbon Monoxide" (1 h 28.6 mg/m³ = 25 ppm; 24 h 11.5 mg/m³ = 10 ppm), https://www.canada.ca/en/health-canada/services/publications/healthy-living/residential-indoor-air-quality-guideline-carbon-monoxide.html. UL 2034 alarm response times as quoted by BRK Electronics, Kidde and a fire-safety site (70 ppm 60–240 min; 150 ppm 10–50 min; 400 ppm 4–15 min), second-hand, not the standard itself. "3-2-10" chimney rule as repeated by installer pages citing NFPA 211 (flue-pipes.com, approvedindustries.com, shastavent.com), not NFPA 211 or the Alberta code. Physics constants are textbook values from memory (g, R, M). Not read: CSA B365, Alberta Building Code, a manufacturer's manual, Vol 5 Ch 2. Remaining requirements before this can be called Source-supported or better: read CSA B365 and the local code; read NFPA 211; check clearances and creosote guidance against a primary source; measure draft and CO in a real installation under supervision; inspector, fire-safety and medical review; print proof.
