# D04 Chapter 9: Loads: lighting, heat, welding supply and electrochemical work

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05 by task T6. Not reviewed by an electrician, engineer, welder or chemist. Not field tested; nothing in this chapter was built or run in the writing run. Numbers marked `[UNVERIFIED]` were not checked against a source; see section 18. Every worked number comes from `calc/ch09_calc.py` (output in `calc/ch09_calc.out.txt`); "calc A" to "calc H" are its parts.

How other volumes are cited: A03, A05, A09 by the chapter numbers of their fixed manuscript plans; A04, D02 by volume only. Chapters of this volume are "ch 1", "ch 2" and so on.

Region: central Alberta: long dark winters (about 1.3 full-sun hours a day in December, calc A), 120 and 240 V at 60 Hz, cold that makes cables brittle and batteries weak. Formulas use V, I and R and work on any supply.

## Purpose and when to use this chapter

Use this chapter when you must **put the electricity you have to work as light, heat, charge, metal deposit or welding current** and need the cost in watts, wire, fuses and hazard. Ch 6 makes the power, ch 7 turns it into shaft work, ch 8 carries it; this chapter covers the other loads. It does these jobs:

1. Budget energy and decide which loads the supply can carry (section 5).
2. Light a room, bench or care space (section 6).
3. Make and control a resistance heater on a refractory former (sections 7 and 8).
4. Charge batteries from a generator, transformer or panel (section 9).
5. Run a bench-scale plating or electrolysis cell with its gases and chemicals under control (section 10).
6. Judge a salvaged arc welder and the supply it needs (section 11).

It gives no plating-bath recipes (D02), no welding technique (A09 ch 6), no mains-voltage welder construction, and nothing for explosives, weapons or the electrical harm of any person or animal.

## 1. Do this first: the loads card

Copy and pin at the switchboard and the workshop door.

```
LOADS CARD                                place ________  date ______
 1  HEAT IS THE BIGGEST LOAD. A 1 kW heater is more than the
    whole day's budget of a small solar home (calc A, E).
 2  EVERY LAMP, HEATER AND CHARGER ON ITS OWN FUSE, sized to the
    wire, not the load (ch 2).
 3  NO BARE ELEMENT WITHIN REACH. Guard it; keep cloth, paper and
    straw 0.5 m away.
 4  CHARGING AND ELECTROLYSIS MAKE HYDROGEN. No flame, no spark,
    no switch inside the box; vent to outdoors at the high point.
 5  NO SALT (CHLORIDE) IN ANY CELL. The anode can give chlorine,
    a poison gas. Not described here.
 6  PLATING BATHS ARE POISON AND ACID. Eyes, gloves, labelled
    closed containers, nowhere near food.
 7  ARC WELDING: eyes, skin, fumes, fire, open-circuit voltage.
    Trained person, second watcher, fire watch 30 minutes after.
 8  MAINS VOLTAGE (above 50 V a.c. / 120 V d.c.): trained person,
    second checker, proven isolation (ch 1 s.7).
 9  FIRST SWITCH-ON of any salvaged load: fuse and lamp limiter
    (ch 3); stand to the side.
10  Bucket of sand and the main switch within reach.
```

**If you do only three things:** fuse every load to protect its wire; guard every heater element and keep it clear of anything that burns; ventilate every battery, charger and cell to outdoors, because hydrogen needs only a spark.

## 2. Safety warnings (read twice)

1. **Fire from heat.** Heaters with broken guards, lamps under cloth and drying racks over stoves start fires. Mount elements on a refractory former, keep 0.5 m clear, fit an over-temperature cut-out (section 7.4), never leave a heater running in an empty room.
2. **Hydrogen.** Charging lead-acid and any water electrolysis make hydrogen, 0.45 litre per ampere-hour of current that goes to gas (calc F, G). It burns in air from about 4 per cent by volume [UNVERIFIED]. A 10 A cell in a closed 50 litre box reaches about 9 per cent in one hour (calc G). Vent to outdoors at the high point; keep switches, relays and fuses outside the gas space; never pull a clamp on a charging battery.
3. **Chlorine.** A bath or cell containing chloride (salt, brine, hydrochloric acid) can give chlorine at the positive electrode. This chapter describes no salt-water cell. A swimming-pool smell at a cell means switch off and leave.
4. **Plating chemistry.** Metal-salt baths are poisonous and corrosive. Never use or make a cyanide bath. Gloves, eye protection, closed labelled containers away from food and children (D02 for chemistry; A03 ch 1 for chemical burns). Rinse water is also poison: not on a garden, not in a well.
5. **Shock.** Cells and chargers run at low voltage, but the charger transformer and welder input are mains-voltage, and a welder's open-circuit voltage exceeds its arc voltage (arc about 22 to 26 V, calc H; open-circuit value UNVERIFIED). Above 50 V a.c. or 120 V d.c.: trained person, second checker, proven isolation.
6. **Arc welding.** UV and infrared light burn the eye in minutes ("arc eye") and the skin; spatter ignites clothing and wood; fume contains metal oxides and, from coated metal, worse. Dark glass of the maker's shade, covered skin, dry leather gloves, moving air, no welding on galvanised or painted metal until the coating is off, a fire watcher for 30 minutes after. Practice: A09 ch 6.
7. **The work lead is a current path, not an earth;** a return through a bearing, chain or pipe can weld bearings.
8. **Salvaged lamps and ballasts.** Old ballasts and oil-filled capacitors may hold PCB oil: leave them sealed and marked. A broken tube holds mercury: sweep wet, never vacuum. A mains LED bulb holds charge in a capacitor: treat it as live and discharge it (ch 1 section 7.6).
9. **Back-feed.** An inverter or generator wired to house wiring a utility also feeds can energise the line: open the main or use a transfer switch (ch 8 section 14). Grid-tie inverters do not run without a grid signal; strip them for parts (library).
10. **Hot water.** An element in a closed tank without relief can burst it. Use a vented tank and a thermostat set at 70 degrees C or less for washing water [UNVERIFIED].

## 3. Prerequisites and cross-references

Ch 1 (power, lock-and-tag, stored charge), ch 2 (wire, fuses; section 11.3 clay screening), ch 3 (meter, lamp limiter, insulation tester), ch 4 (charging stages, hydrogen), ch 5 (transformers), ch 6 (rectifiers, dump loads).

Other volumes: A05 ch 9 (household systems, controllers, inverters), A09 ch 6 (welding practice), A09 ch 8 (village loads), D02 (acids, salts, plating chemistry), A03 ch 1 (burns, chemical injury, lighting of a care space), A04 (ceramics and firing), A06 (fire separation in buildings), A08 (who may connect loads to a shared supply).

Used by: ch 8 (loads and diversity), ch 10 (power supplies), ch 12 (commissioning).

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute or how to make it |
|---|---|---|
| Meter, clamp ammeter | ch 3 | divider and shunt methods (ch 3 sections 7 and 9) |
| Lamps | LED bulbs, tubes | automotive 12 V lamps, torch lamps, salvaged LED strips |
| Heating wire | Nichrome | elements from toasters, irons, kettles, dryers |
| Element former | ceramic tube or block | porcelain, kiln furniture, screened fired clay, mica from irons |
| Thermostat | bimetal | from irons, kettles, ovens, water heaters; a fuse link as one-shot cut-out |
| Charger transformer | 18 V, 5 A | salvaged transformer, secondary re-measured (ch 5 section 12.1) |
| Welder | commercial stick welder | judge a salvaged one (section 11) |

## 5. The load survey and the energy budget

**Four numbers (library v05-c03 section 2.1).** Volts push, amps flow, watts work (W = V x I), watt-hours are energy (10 W for 5 hours is 50 Wh).

**Budget before collecting anything (calc A).** The library's example: four 6 W lights for 4 hours (96 Wh), radio 10, phone 20, fan 60, pump 100, in all 286 Wh, called 300.
- Battery, two days' reserve at 50 per cent depth: 300 x 2 / 0.5 = 1,200 Wh, 100 Ah at 12 V; add 25 per cent for cold: 125 Ah.
- Panel: 300 / (sun hours x 0.65): 77 W in June (6 h), 355 W in December (1.3 h). A light winter budget of 100 Wh needs 118 W in December (the library rounds to 120 W), so one 150 W panel covers it.

These are the library's typical values; measure your own. Ch 4 sizes batteries; A05 ch 9 gives the household routine.

**System voltage (library section 2.5).** Under about 300 W continuous: 12 V; 300 to 1,000 W: 24 V; over 1,000 W: 24 or 48 V (1,000 W at 12 V is 85 to 100 A). One voltage for the whole bank; cover 48 V terminals.

**Controllers and inverters.** Many controllers open the load terminals at 11.5 to 11.8 V (low-voltage disconnect) to protect the battery; connect battery first, then panel. An inverter idles at 10 to 50 W, is fused at the battery (1,000 W at 12 V is 85 to 100 A: 125 A fuse, heavy cable under 1.5 m), and motors need 3 to 7 times running watts to start (library sections 3.5, 4.2, 4.4). Prefer 12 V d.c. for lighting.

**Heat is not a battery load.** The library says electric heating is not realistic from salvaged solar. Calc E: 100 kg of water heated 40 K needs 4.65 kWh, 15 days of the 300 Wh budget. Heat from surplus on a running generator or hydro machine (dump load, ch 6 section 14) is realistic.

## 6. Lighting

### 6.1 How much light

Lumens measure a lamp; lux is lumens per square metre of surface. For a point source E = I / d squared: an 800 lm lamp (64 cd if it shone equally everywhere) gives 64 lux at 1 m and 16 lux at 2 m (calc B). For a room, lumens = lux x area / utilisation, about 0.4 [UNVERIFIED].

| Task | Planning lux [UNVERIFIED] | Area | Lumens |
|---|---|---|---|
| Passage | 50 | 12 m squared | 1,500 |
| Care space, general | 150 | 12 m squared | 4,500 |
| Reading | 300 | 4 m squared | 3,000 |
| Fine work | 750 | 2 m squared | 3,750 |

Light the task, not the room: a lamp over the page costs about 4 W of LED. A03 ch 1 covers care-space lighting.

### 6.2 Lamp types and cost

| Lamp | Light per watt [UNVERIFIED] | Notes |
|---|---|---|
| Filament | about 12 lm/W | hot, cheap, any d.c. or a.c. at its voltage, easily dimmed |
| Automotive halogen | about 15 to 20 lm/W | 12 V; a headlamp doubles as a dump load |
| LED, salvaged | about 80 lm/W | needs resistor or driver; long life; fine in cold |
| Fluorescent | about 60 lm/W | needs ballast; dim and slow in cold; mercury; old ballasts may hold PCB |

Calc B: 800 lm costs 67 W of filament or 10 W of LED. **Use LEDs wherever you can.**

### 6.3 Filament lamps

Hot resistance R = V squared / P: 240 ohm for 60 W at 120 V; 2.62 ohm for a 55 W, 12 V headlamp (calc D). Cold resistance is about a tenth [UNVERIFIED], so the switch-on peak is about 10 times running current: 5 A for the 60 W lamp, 45 A for the headlamp. Fuse lamp circuits slow enough to carry it, and use switches rated for it. Running below rated voltage lengthens life: at 90 per cent voltage a 60 W lamp takes about 49 W (calc D). A 12 V lamp on a bank charging at 14.4 V lasts much less; feed it through a diode or regulator [UNVERIFIED].

### 6.4 LEDs

A white LED conducts above about 3 V and then takes whatever current the supply gives; on 12 V with no limiter it is a short. Every LED needs a limiter. Series resistor: R = (supply - n x Vf) / I (calc C, Vf about 3.0 V [UNVERIFIED]):

| Supply | LEDs in series | Current | Resistor | Resistor power |
|---|---|---|---|---|
| 12 V | 3 | 20 mA | 150 ohm | 60 mW |
| 14.4 V | 3 | 20 mA | 270 ohm | 108 mW |
| 12 V | 1 | 20 mA | 450 ohm | 180 mW |
| 5 V | 1 | 10 mA | 200 ohm | 20 mW |

The trap (calc C): the 150 ohm resistor chosen for 12 V passes 36 mA at 14.4 V charging voltage, 40 mA if the LEDs have a 2.8 V forward voltage. **Size the resistor for the highest supply voltage and the lowest forward voltage**, and measure Vf with a meter and 1 k series resistor (ch 3 section 5.5).

**Salvaged mains LED bulbs.** The driver may not be isolated from the mains; test through the lamp limiter with eye protection and treat the base and glass as live. The LED board may be a series string at 60 to 180 V d.c. [UNVERIFIED], above the extra-low limit. Salvaged 12 V strips, vehicle and torch lamps are safer.

### 6.5 Fluorescent lamps and wiring

A ballast that leaks black tar may hold PCB: leave it, mark it. Where LEDs exist, keep the fitting and leave the tube and ballast. Wire lights with thin wire but protect the wire (ch 2): the library's scheme is lamp circuit 5 A, branch 10 A, main 20 A [rule from the source, UNVERIFIED]. At 12 V ten 6 W LEDs are 5 A; check voltage drop (ch 2 section 6). Put the switch in the live conductor, with a fuse at the battery end.

## 7. Resistance heating

### 7.1 The element

A resistance heater turns all its power to heat: P = V squared / R. The library gives Nichrome at about 1.1 ohm mm squared per metre and 0.2 mm wire at about 35 ohm per metre; calc E recomputes:

| Wire diameter | Ohm per metre | Mass per metre [density 8,400 kg/m cubed, UNVERIFIED] |
|---|---|---|
| 0.2 mm | 35.0 | 0.26 g |
| 0.3 mm | 15.6 | 0.59 g |
| 0.5 mm | 5.6 | 1.65 g |
| 0.8 mm | 2.19 | 4.22 g |

**Design (calc E).** For 1,000 W at 120 V: R = 14.4 ohm, I = 8.3 A. With 0.5 mm wire you need L = R x A / rho = 2.57 m, whose 40 cm squared of surface carries **24.8 W per square centimetre**, a glowing, short-lived element. Aim for about 5 to 10 W per cm squared in open air [UNVERIFIED rule of thumb] by using thicker or more wire. For 500 W at 120 V with 0.4 mm wire: 3.29 m, 12.1 W per cm squared. A 12 V, 300 W heater is 0.48 ohm and 25 A, bank work with ch 2 cable and a fuse. Wound on a 12 mm former the 1 kW element is 65 turns: close-wound it is 33 mm long and overheats; spread at about 2.5 wire diameters of pitch (82 mm) it radiates. **Touching turns make a hot spot that burns out.**

**Salvaged elements** (toasters, irons, kettles, dryers, ovens): measure cold resistance (ch 3) and compute watts at your voltage. Never exceed rated voltage. Join with crimped stainless or brass sleeves or bolted terminals, not solder (ch 2 section 10); bring current out of the hot zone on thick cold-end wire.

### 7.2 Formers: the library's refractory and clay notes

The wire needs an insulating, non-porous, heat-stable support. The library's ceramics notes (CERAMICS-002 items 046 to 049, adapted in ch 2 section 11.3), say:

1. **Prefer recovered known material** (item 047): tell dense hot-face refractory from insulating refractory and ordinary masonry; inventory recovered refractory by rating and service history; **reject cracked or contaminated stock**. Toaster porcelain and iron mica are first choice.
2. **Grog** (item 046) is crushed fired ceramic: clean, known, unglazed scrap only; prefer pre-graded grog (crushing can release respirable silica); wet handling and dust control. Make labelled test bars with measured grog fractions and an unmodified control; record water, workability, drying shrinkage and cracks; **do not infer a refractory rating from grog addition**.
3. **No universal formula** is established for new refractory (item 047); keep test specimens for a specialist. For a low-power clay former use ch 2 section 11.3: a 300 x 50 x 50 mm test bar, shrinkage under 20 mm [screening figure from the notes], brick-type clay fired at 875 to 900 degrees C [source-specific], and the 24 hour soak (reject above about 10 per cent mass gain [UNVERIFIED]).
4. **Qualify it electrically:** dry it, measure insulation (ch 3 section 12), first heat at a quarter power for an hour, then half, watching for cracks. Hand-fired low-temperature clay serves heaters of a few hundred watts and a few hundred degrees only; **not** a kiln or furnace. Item 048 (crucibles) is not used here; no furnace is described.

### 7.3 Heating water

Q = m x c x dT, c about 4,186 J per kg per K [UNVERIFIED] (calc E): 10 kg through 40 K takes 0.47 kWh (0.5 h at 1,000 W, no losses); 100 kg takes 4.65 kWh (4.7 h). The element must be covered by water; use a vented tank, a thermostat and insulation. A 120 V, 1,500 W water-heater element is 9.6 ohm and gives only 15 W at 12 V (dump loads: ch 6 section 14).

### 7.4 Controls and cut-outs

Salvage thermostats and cut-outs from irons, kettles, ovens and water heaters. A bimetal thermostat's contact rating falls on d.c.: rate it at half its a.c. value [UNVERIFIED]. A cut-out is a one-shot link that opens if the thermostat welds shut; replace it after it operates. A relay (ch 10) switches a heavy load from a small thermostat. **Always fit two independent devices, a thermostat to control and a cut-out for failure.** A heater with only a thermostat is one welded contact from a fire.

## 8. Measuring heat without electricity

CERAMICS-002 item 049 compares recovered mechanical pyrometers with **ceramic pyrometric cones**. A cone measures **heatwork**, the combined effect of time and temperature, not instantaneous temperature. Use the maker's cone chart and placement instructions; record the series, position and deformation; **colour alone, without a calibrated reference, does not establish a firing schedule.** Put a witness cone beside the former when you qualify it. I give no cone numbers or charts and checked none.

## 9. A battery-charging station

A station charges a village store of lead-acid batteries from a generator, transformer or panel (ch 4 section 8 gives the stages; A05 ch 9 the household routine).

**How long (calc F).** Returning 50 Ah to a 100 Ah battery at charging efficiency 0.85 [UNVERIFIED] takes about 59 Ah: 5.9 hours at 10 A (C/10), absorbing about 850 Wh at 14.4 V. A 60 Ah battery 80 per cent used takes 9.4 hours at 6 A. Plan in hours.

**A simple charger.** A transformer with an 18 V rms secondary gives 24.1 V d.c. peak after a bridge (calc F); without a filter capacitor the mean is about 14.8 V (0.9 x rms - 1.4 V). A series resistor sets the current: into a 12.6 V battery at 5 A it is 0.44 ohm and about 11 W; at 10 A, 0.22 ohm and 22 W [mean-voltage estimate]. The transformer needs about 1.2 x V x I in VA with no filter [UNVERIFIED]: 108 VA for 18 V at 5 A. This charger has no cut-off and will overcharge; use it for one known battery watched by a person. The library's voltages (14.4 to 14.8 V to charge, 13.5 to 13.8 V to hold, 14.4 V at most for sealed) belong to ch 4. For automatic control use a controller (ch 11; A05 ch 9).

**Rules.**
- Rectifier of four diodes (ch 6 section 13) rated for at least twice the current, on a metal plate.
- Fuse the charge lead at the battery and the transformer primary.
- Switch and connections **outside** the battery box; clip on with the charger off; switch off before unclipping.
- Never charge a frozen battery (ch 4 section 12) or a lithium pack below 0 degrees C (library P5.3).
- Gas: a 10 A charge with 5 per cent of the current going to gas for 4 hours gives about 0.9 litre of hydrogen (calc F): little in a room, dangerous in a closed box. Vent upward to outdoors.
- Log each charge: battery, voltages or gravity, current, time.

## 10. Electrolysis and electroplating at bench scale

### 10.1 What the current does (calc G)

Faraday: m = M x I x t / (z x F), F = 96,485 C/mol [from memory]. At 100 per cent efficiency, per ampere-hour: copper 1.19 g (0.132 cm cubed), zinc 1.22 g, nickel 1.10 g, silver 4.03 g.

**Example.** 10 micrometres of copper on 100 cm squared is 0.10 cm cubed, 0.90 g. At 10 mA per cm squared (1 A) and 90 per cent efficiency: 0.84 hour; at 20 mA per cm squared (2 A) 0.42 hour; at 60 per cent efficiency 0.63 hour. Current densities and efficiencies are planning values [UNVERIFIED]; the right ones for a bath are in D02 or a plating reference. Time is arithmetic; quality is chemistry and cleanliness.

### 10.2 The circuit

A cell is a vessel, two electrodes and a source. A 12 V battery across a bath that wants 3 V needs a series resistor: for 2 A, (12.6 - 3) / 2 = 4.8 ohm and 19 W (calc G; ceramic block, air around). Better is a supply with a current limit (ch 10 section 14). Put an ammeter in the circuit; the **current** is what you control. Fuse the supply. Never use mains directly. The work is the negative electrode (cathode) when plating, the plating metal the positive; reverse them and you strip the work.

### 10.3 The gases (calc G)

Current I gives about 0.45 x I litres of hydrogen and 0.22 x I of oxygen per hour (24 litres per mole [UNVERIFIED]): 1 A, 0.45 L; 10 A, 4.5 L; 20 A, 9 L of hydrogen per hour. In a closed space, 10 A gives 9 per cent hydrogen in 50 litres after one hour, 0.9 per cent in 500 litres, 0.09 per cent in 5,000. Holding 10 A under 1 per cent needs about 450 litres of air per hour (arithmetic dilution, ignoring mixing). **Never collect, store or burn the gas; no procedure for that is given.** Keep the cell open at the top, outdoors or under a hood ventilated to outdoors, with no ignition source in the room.

**Chlorine.** A chloride bath can give chlorine, a heavy poison gas. The library's own note on electrolysed brine (v03-c02 pass 3) says its strength is unreliable and it must not be used for drinking water or critical disinfection. It is not made here. Acid baths can give acid mist.

### 10.4 Practice

1. Take the bath from D02; do not mix one from memory.
2. Glass, polyethylene or glazed ceramic vessel, labelled "POISON", with bath and date.
3. Clean the work (soap or ash lye, rinse); grease stops deposit.
5. Outdoors or in a draught, eyes, gloves, apron; no food or drink; wash hands.
6. Rinse in a collected rinse tank; do not pour baths or rinse into drains, soil or wells; ask D02 about disposal.

## 11. The electrical side of arc welding from salvage

**Scope.** A09 ch 6 gives practice; this section gives the supply, cables and the judging of a salvaged machine. It does not describe building a mains welding transformer, nor welding with a microwave-oven transformer (ch 5 section 12.4 removes the high-voltage side for low-voltage use only).

**What the arc takes (calc H).** A stick arc runs at about 20 + 0.04 x I volts [formula UNVERIFIED]: 22.4 V at 60 A, 24 V at 100 A, 26 V at 150 A; arc power 1.3, 2.4, 3.9 kW. At 70 per cent efficiency [UNVERIFIED] the 150 A arc needs about 5.6 kW in, 39 A on 240 V at a power factor of 0.6 [UNVERIFIED], 77 A on 120 V. That is why a 150 A welder will not run from a 15 A outlet and troubles a small generator: allow about 7 kW with a 1.25 margin [UNVERIFIED]. A 12 V battery cannot hold a stick arc; never connect a welder to a battery bank.

**Duty cycle.** A welder is rated at a current for a share of a ten-minute period [definition UNVERIFIED]. Heating goes as current squared, so the equivalent continuous current is I x sqrt(duty): 150 A at 20 per cent is about 67 A continuous; at 60 per cent the same heating allows about 87 A (calc H). Beyond its duty cycle it trips or burns its windings.

**Cables and clamps.** 25 mm squared copper (about 4 AWG [UNVERIFIED]) on a 20 m loop is 13.8 milliohm: at 150 A the drop is 2.07 V and the loss 310 W (calc H). Keep leads short and heavy, the clamp on bright metal; a warm clamp is a bad joint (ch 2 section 10). Cable must be flexible, sound and kept from sparks.

**Judging a salvaged machine.**
1. Isolate and prove dead (ch 1 section 7) before opening; a welder may hold charge.
2. Look: cracked insulation, burnt smell, damaged cable; read the plate (input, current range, duty).
3. Insulation test input to frame and output to frame (ch 3 section 12); input and output windings must be isolated from each other.
4. Frame to supply earth (ch 8 section 12).
5. First power-up through lamp limiter and fuse, no load; measure open-circuit output on a.c. volts with a second person watching. If above 50 V a.c. or 120 V d.c., the output is live and the work trained-person work [typical value UNVERIFIED].
6. Short arc at the lowest current, supervised, then rate it low if there is no plate (ch 5 section 13.3).
7. Record the plate, open-circuit voltage and temperature rise.

On a village line a welder is a heavy intermittent load; ask the line's designer (ch 8) and the community rules (A08) before connecting.

## 12. Procedure: from a load to a commissioned load

1. Write the budget (section 5); choose voltage, wire and fuse (ch 2).
2. Build or select the load; test it dead: insulation, resistance within 10 per cent of calculation.
3. First power-up through fuse and lamp limiter; compare current with calculation.
4. Fit control and cut-out (heaters), ventilation (chargers, cells) or guard (elements, arc).
5. Run at a quarter, half and full load, measuring temperature, current and voltage at the load.
6. Log the load, readings and name; show the user the card and the isolator.

## 13. Failure modes and troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Lamp circuit blows fuse at switch-on | cold-filament peak about 10 x running | slower fuse; fewer lamps per circuit |
| LED glows faintly or dies on charge | resistor chosen for 12 V, supply 14.4 V | size for highest supply (section 6.4) |
| Element burns out in one spot | turns touching; loading too high | spread turns; thicker or longer wire |
| Heater trips breaker | element short to frame; wrong voltage | insulation test; check resistance |
| Thermostat welds shut | d.c. arc across contacts | cut-out; larger relay |
| Charger overheats | resistor too small; transformer undersized | calc F; add resistor or fan |
| Battery hot, bubbling | overcharge, failed cell | disconnect; ch 4 section 19 |
| Plating rough or burnt | current too high; dirty work; old bath | lower current; clean; renew (D02) |
| Smell of chlorine | chloride in the cell | switch off, leave, ventilate |
| Welder trips at first strike | undersized supply or generator | section 11 |
| Welder hot, smells | beyond duty cycle; blocked vents | stop and cool |

## 14. Maintenance

Weekly: look for scorching, smell, warm plugs and terminals. Monthly: clean fittings and guards; check fuse ratings; clear battery-station vents. Yearly: insulation test of every heater and the welder; compare run current with the first record; replace brittle flex. Spares: fuses, lamps, an element, a thermostat, a cut-out link, welding cable and clamps. Warm cables before bending in the cold (library P5.3).

## 15. Standard, resource-constrained and emergency variants

- **Standard:** LED lighting on 12 or 24 V, thermostat-controlled hot water from surplus power, a controlled charger.
- **Emergency:** a guarded, fused toaster element as a heater. **Do not** bypass a thermostat, fuse or cut-out with a nail, or run a charger in a closed box.
- **Last resort:** wood heat, candles, oil lamps.

## 16. Quick-reference tables

R = V squared / P. Heater length L = R x A / rho (Nichrome 1.1 ohm mm squared per m). E = I / d squared. LED R = (V - n x Vf) / I. Q = m c dT. Plated mass m = M I t / (z F). Hydrogen about 0.45 L per ampere per hour. Arc volts about 20 + 0.04 I. Welding equivalent current I x sqrt(duty).

| Rule | Value | Status |
|---|---|---|
| Filament / LED efficacy | 12 / 80 lm per W | UNVERIFIED |
| White LED forward voltage | 3.0 V | UNVERIFIED |
| Open-air element loading | 5 to 10 W per cm squared | UNVERIFIED |
| Wash-tank thermostat | 70 degrees C or less | UNVERIFIED |
| Lead-acid charge efficiency | 0.85 | UNVERIFIED |
| Hydrogen flammable limit / target | 4 / below 1 per cent | UNVERIFIED / planning |
| Welder efficiency, power factor | 0.7, 0.6 | UNVERIFIED |
| 12 V charge, hold | 14.4 to 14.8 V, 13.5 to 13.8 V | library |

## 17. Figure list

1. Load survey sheet with watts, hours and winter flag (section 5).
2. Lux at a bench against lamp height (section 6.1).
3. LED string with resistor at 12 V and 14.4 V (section 6.4).
4. Nichrome element on a former: pitch and cold ends (section 7.1).
5. Water tank with element, thermostat, cut-out and vent (section 7.3).
6. Charging station: transformer, bridge, fuse, rheostat, vented box (section 9).
7. Plating cell: vessel, electrodes, resistor, ammeter, vent hood (section 10.2).
8. Welder supply and return path (section 11).
9. Cone witness arrangement (section 8).

## 18. Verification notes

**Sources folded in:** library Vol 5 ch 3 (`central-alberta-library/v05-c03-electricity-batteries.md`) section 2 (budget, worked example, worksheet, system voltage), section 3.5 and section 4 (controllers, inverters); library Vol 9 ch 3 section 12 (Nichrome resistivity and 35 ohm per metre) and pass 5 P5.3, P5.4 (cold rules, ballast and PCB); `development/CERAMICS-002.md` items 046 to 049 (item 048 read but not used), via ch 2 section 11.3. **Not found in the library sources:** electroplating (the chemistry chapter says it is uncovered), lighting levels and arc-welding electrical practice. Those parts are my own outline from general knowledge and every number in them is `[UNVERIFIED]`. I did not read A03 ch 1, A09 ch 6 or D02; they are cited by their fixed plans and may not match the final text, and D02 may have no plating chapter.

**Safety-critical items for the verifier, first:**

1. Section 10.3: hydrogen volumes (Faraday arithmetic, calc G), the 4 per cent limit and 1 per cent target, unchecked; the dilution flow ignores mixing.
2. Chlorine statements (section 2, 10.3): general knowledge.
3. Section 11: arc-voltage formula, efficiency, power factor, generator margin, open-circuit voltage, duty-cycle definition, cable size.
4. Section 7: element loading rule (the 24.8 W per cm squared case is arithmetic, not a design); thermostat d.c. derating; 70 degrees C limit.
5. Section 6: lux, efficacy, utilisation.
6. Sections 9 and 10.1: charge efficiency 0.85, 1.2 VA factor, plating current densities.
7. Constants from memory: Nichrome density, gas molar volume, water specific heat, Faraday constant.

**Not done:** building or running any load; specialist review; a second person's re-run of the script; a reader walk-through; checking cross-references against final A09 ch 6, A03 ch 1, D02 and ch 10 section 14 of this volume.

Chapter status: complete draft, written 2026-12-05 by task T6. Not specialist-reviewed.
