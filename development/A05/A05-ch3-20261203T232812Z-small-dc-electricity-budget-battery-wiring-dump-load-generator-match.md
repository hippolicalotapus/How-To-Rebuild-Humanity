# A05 Chapter 3A — Small DC electricity: budget, battery bank, wiring, dump load and generator matching

Status: DRAFT, calculation-checked by the author only (review/calc/A05_electrical_calc.py; output in review/calc/A05_electrical_calc.out.txt; 24 checks, 0 fail; figures F09 and F10, the second made by review/calc/A05_electrical_make_figures.py). Develops Vol05 Chapter 3 sections 2.3, 5, 6.2 to 6.3, 7.3, 8.1, 8.3 and 8.4 of the original (originals not edited). Not specialist reviewed; no electrician, battery, fire-code or dam-safety review; no physical test. Corrections proposed in Section 19 are additive and unapproved.

## 1. Purpose
The original Chapter 3 tells a reader how to get a few hundred watt-hours a day from salvaged parts without being shocked, burned or blown up. It is sound on safety. It leaves five practical questions answered only in a line or two each: how large the battery and panel must be at each time of year; how thick a cable must be for a given run; how a battery is charged and kept from freezing; how a water or wind machine's generator is matched to a battery without destroying itself; and what to do with the power that the machine makes when the battery is full.

This part answers those with numbers a reader can reproduce with a pencil. It does not repeat the safety text (original Chapter 3 section 1) and a reader must read that first. It does not cover solar panel salvage, inverters, engine generators, rewinding or axial-flux building (original sections 3, 4, 7, 8.5); those are later parts of A05 Chapter 3.

Findings stated up front, because they change what a builder does:
1. The original's small-hydro rule (P = 5 x head x flow) gives 100 W for an 8 m drop and 2.5 L/s, but it ignores pipe friction. A 100 m pipe of 40 mm bore loses more than the whole 8 m (Section 9.9). Pipe size is the first design decision, not a detail.
2. The original charge-time estimate (5 to 8 hours for a 100 Ah battery half empty on a 10 A charger) is correct only if the charge is ended when the current tapers to about 2 A. A true full charge takes about 11 hours in the model used here (Section 9.5; the model is assumed, not measured).
3. A dump load that is a water tank cannot absorb a wheel's surplus indefinitely: 300 W into 100 L of water heats it 2.6 K an hour and reaches scalding in about 33 hours with no hot water drawn (Section 9.10). It needs a thermostat and a second dump path.
4. Every sizing and freezing figure the original gives for batteries is on the cautious side in the cases checked (Sections 9.1, 9.7).

## 2. Principles
- **Energy is the unit of planning, power is the unit of cables.** Battery and panel are sized from watt-hours a day. Cables, fuses and the generator are sized from amps. A load that is small in energy (a 600 W pump for ten minutes) can still be large in amps (50 A at 12 V).
- **Current heats wire as the square of the current.** Doubling the current quadruples the heat in the same wire (script Section 4). That is why the fuse is chosen to protect the wire and not the load.
- **Voltage lost in a cable is wasted power.** For the same power, 24 V halves the amps and cuts cable loss to a quarter; 48 V cuts it to a sixteenth (script Section 3: 164 W, 41 W, 10 W for 600 W over 10 m of 10 AWG). Higher voltage buys thin wire, at the cost of a lower margin for shock (original Chapter 3 section 1.2).
- **A lead-acid battery is a chemical store with limits at both ends.** Too empty and it sulphates and freezes; too full and it boils off water and makes hydrogen. The state of charge is read from resting voltage.
- **A generator driven by a wheel or turbine is a machine that cannot be switched off.** If its load disappears it speeds up and its voltage rises. The system must always give its power somewhere (battery, then dump load).
- **Back-EMF sets the speed at which charging starts.** A permanent-magnet generator makes volts in proportion to rpm. It charges a 12 V battery only above the speed at which its open-circuit voltage exceeds the battery voltage plus the diode drop.

## 3. Prerequisites
- Original Vol05 Chapter 3 section 1 (safety) and section 6.8 (commissioning test), read and understood.
- A05 Chapter 1 (survey, overshot wheel, gear train), especially the power budget at the shaft and the gear ratio.
- A01 Chapter 4 (carbon monoxide) when any engine is involved; Vol 1 Chapter 4 (first aid, CPR).
- A multimeter used before on a known source (original Chapter 3 section 2.4).
- Arithmetic: multiplication, division, squares, a log table or a calculator.

## 4. Materials and conditions of use
| Condition | What it means here | Typical materials |
|---|---|---|
| **Standard** | New or good salvaged deep-cycle battery, marine or automotive fuses and a proper distribution block, copper cable of the right gauge, a wheel or turbine generator with a diode and a dump controller | Sections 6, 8 |
| **Resource-constrained** | Mixed salvaged batteries, vehicle wiring, a treadmill or scooter motor as generator, a bank of headlamps or a water-heater element as dump | Sections 5, 7, 12 |
| **Emergency** | Lights and a radio tonight from one car battery and a handful of cable; no controller | Section 15 |
| **Last resort** | No battery, no fuse, no diode: do not connect a generator to anything that matters. Use direct mechanical power (A05 Chapter 1) or a fire (A05 Chapter 2) | Section 15 |

## 5. Tools and how to make them
- **Multimeter.** Bought or salvaged. The test of a meter is a known source: a fresh 1.5 V cell must read 1.5 V; a battery rested 4 hours must read within 0.1 V of a second meter. If the meter is not available, the voltage test lamp below finds dead from live only; it does not measure.
- **Voltage test lamp (resource-constrained).** A 12 V automotive lamp of known wattage in a socket, with two leads. It lights across a live 12 V source. It also loads a battery, which makes it a crude load test (a 5 A load is a 60 W lamp).
- **Tachometer by counting.** Mark the shaft with paint. Count turns in 10 s with a watch; multiply by 6 for rpm. For fast shafts, count a flashing lamp against the mark or use the sound of a belt joint; do not hold the hand near a rotating shaft.
- **Hydrometer (battery).** A turkey baster with a floating glass or plastic bulb of known weight. If a salvaged one is not available, rest voltage is the fallback (Section 9.6).
- **Crimping tool.** A salvaged crimper, or a strong pair of pliers with a ring-lug crushed in two places, then tug-tested. Solder is better where no crimper exists (original Chapter 3 section 6.4).
- **Cable-run measure.** A tape or a string cut to length and laid along the intended path; one-way length is what the table in Section 9.3 uses.
- **Spare fuses and a fuse puller.** A bag of automotive blade fuses in 3, 5, 10, 15, 20, 30 and 40 A. A fuse is the safest component to stock; a wire gauge is the second.

## 6. Substitutions
| Missing | Substitute | Condition and limit |
|---|---|---|
| Marine battery cable | Welding cable, jumper cable, starter cable from a wrecked vehicle | Check for cracked insulation; cut back to bright copper. Measure the gauge with a caliper or by comparison with a table (script Section 2 lists diameters) |
| Fuse holder | Automotive blade fuse holder from a wreck, or a circuit breaker rated for DC | Keep the rating a DC rating at 12 to 24 V (original Chapter 3 section 6.3) |
| Distribution block | A strip of bolted copper bar with ring lugs | Insulate and cover; keep the positive bar out of reach of dropped tools |
| Blocking diode | A power rectifier from a salvaged welder or power supply; a Schottky diode if available | Rate at twice the maximum current; bolt to a metal heat-sink. Drop about 0.4 to 0.7 V (assumed 0.5 V in Section 9.11) |
| Dump load | Six 55 W automotive headlamps in parallel; a 12 V heater or defroster element; a car-heater core is not suitable | Section 9.10; measure resistance, never trust the label |
| Battery | Several smaller batteries in parallel | Equal type and age; fuse each string (original Chapter 3 section 5.6); no more than three or four strings |
| Controller | A relay and a voltage-sensing switch on a salvaged 14.4 V trip circuit | Advanced; flagged. A manual disconnect that is visited daily is safer than a homemade controller nobody tests |
| Hydrometer | Rested open-circuit voltage | Within about 0.1 V; sealed AGM reads 0.1 to 0.2 V higher (original) |

## 7. Steps (the order in which a new small system is built)
1. **Write the budget.** Use the worksheet in original Chapter 3 section 2.5. Measure each load. Total the watt-hours; add 20 percent for losses; mark the December loads.
2. **Choose the bank voltage** (12 V under about 300 W continuous, 24 V above that; original section 2.5).
3. **Size the bank** (Section 9.1). Round up. Never mix old and new.
4. **Size the generator or panel** (Sections 9.1, 9.11).
5. **Choose each cable** from the table in Section 9.3 by length and amps. Choose its fuse from the wire, not the load (Section 9.4).
6. **Build the battery box**: insulated, vented, off the floor, acid-resistant tray. Ventilation need is in Section 9.8.
7. **Mount the bus and fuses** as in Figure F09. Main fuse at the positive post, disconnect on the main cable, a fuse on every branch at the bus.
8. **Commission** by the test in original section 6.8, in order. Record the numbers on a label in the box.
9. **Add the generator last**, with diode, fuse and dump path in place before the first rotation (Section 9.11).
10. **Log** resting voltage weekly and the charge cycle monthly (Section 14).

## 8. Drawings
- **A05-F09-small-dc-system-single-line.svg** (development/illustrations/A05/): one-line diagram of battery, main fuse, disconnect, bus, branch fuses, loads, generator with diode and fuse, dump controller and dump load.
- **A05-F10-cable-run-length-for-3-percent-drop.svg**: longest one-way cable run for 3 percent drop, by gauge, at 12, 24 and 48 V and 10 and 30 A. Straight lines on a log scale: each step of two gauges roughly doubles the allowed length, and each doubling of voltage doubles it again.

Both are original monochrome diagrams. F09 is schematic and not to scale; F10 is computed.

## 9. Measurements, formulas and worked examples

### 9.1 Energy budget, battery and panel
**Budget** (original example): four LED lamps 6 W x 4 h = 96 Wh; radio 10 Wh; phone 20 Wh; fan 60 Wh; pump 100 Wh. Total 286 Wh; the original rounds to about 290 and plans on 300 Wh/day. (Script Section 1: 286; the original's "about 290" is within 1.4 percent.)

**Battery:** Wh needed = daily Wh x days of reserve / allowed depth of discharge. Amp-hours = Wh / bank volts. Add 25 percent for cold.
- 300 Wh x 2 days / 0.5 = 1 200 Wh; / 12 V = 100 Ah; x 1.25 = **125 Ah**. (Reproduces the original.)
- One day of reserve gives 62 Ah; three days 188 Ah (all at 12 V, 50 percent depth, 25 percent cold allowance).

**Panel:** watts = daily Wh / (peak sun hours x overall efficiency). The original uses 0.65.
| Peak sun hours | Panel for 300 Wh/day | Panel for the 100 Wh winter budget |
|---|---|---|
| 6.0 (the original's June figure) | 77 W | 26 W |
| 3.1 (see note) | 149 W | 50 W |
| 1.3 (the original's December figure) | 355 W | 118 W |

Note on the sun hours. The original uses 1.3 h for December and 6 h for June, and says see its section 3.2 (not developed here). A web search found a Canadian insolation chart (solar-store.com, "Sun Insolation Hours per Day in Canadian Cities") whose excerpt reads "Edmonton 7.6 3.1 5.5"; the column headings were not seen, so it is not known which value is summer, winter or annual, and the 3.1 above is only a plausible winter figure for a tilted array. Sun hours for a tilted panel in winter depend on tilt, snow cover on the panel and shading. Treat 1.3 as the cautious planning number for a flat or snow-dusted panel and measure the real December yield with the meter in the first winter. **Unverified.**

**Why 0.65.** One assumed chain of losses is controller 0.97, wiring 0.97, battery round trip 0.85, dirt, heat and mismatch 0.85: product 0.68 (script Section 1). The original's 0.65 is a little lower and so slightly cautious. The individual values are assumed.

### 9.2 Voltage, current and power
P = V x I; E = P x t; V = I x R. A 600 W load takes 50 A at 12 V, 25 A at 24 V and 12.5 A at 48 V (script Section 3).

### 9.3 Cable resistance and the longest run
Copper resistance per 100 m is computed from the AWG diameter formula d (mm) = 0.127 x 92^((36 - n)/39) and a copper resistivity of 1.72 x 10^-8 ohm m. The script reproduces every row of the original's table to within 0.01 ohm per 100 m (8 checks). Voltage drop = 2 x one-way length x I x R per metre. The original's two worked examples (1.04 V and 0.26 V) reproduce exactly.

**Longest one-way run for 3 percent drop** (metres):
| AWG | 12 V 10 A | 12 V 30 A | 24 V 10 A | 24 V 30 A | 48 V 10 A | 48 V 30 A |
|---|---|---|---|---|---|---|
| 14 | 2.2 | 0.7 | 4.4 | 1.5 | 8.7 | 2.9 |
| 12 | 3.5 | 1.2 | 6.9 | 2.3 | 13.9 | 4.6 |
| 10 | 5.5 | 1.8 | 11.0 | 3.7 | 22.0 | 7.3 |
| 8 | 8.8 | 2.9 | 17.5 | 5.8 | 35.0 | 11.7 |
| 6 | 13.9 | 4.6 | 27.8 | 9.3 | 55.7 | 18.6 |
| 4 | 22.1 | 7.4 | 44.3 | 14.8 | 88.5 | 29.5 |
| 2 | 35.2 | 11.7 | 70.4 | 23.5 | 140.8 | 46.9 |
| 1/0 | 56.0 | 18.7 | 111.9 | 37.3 | 223.8 | 74.6 |

**Worked example.** A 12 V pump of 120 W (10 A) is 15 m from the battery. 3 percent of 12 V is 0.36 V. The table shows 6 AWG allows 13.9 m, so 6 AWG is slightly short at 15 m and 4 AWG (22.1 m) is the choice; or move the pump closer; or run that branch at 24 V, where 6 AWG allows 27.8 m. Long runs are the strongest argument for 24 V.

### 9.4 Fuse, wire and heat
Choose the fuse **at or above 125 percent of the continuous load and at or below the wire's safe amps** (original Chapter 3 section 6.3). Example: an 8 A lamp circuit on 12 AWG (20 A): fuse 10 to 15 A. If the 125 percent figure exceeds the wire's rating, the wire is too thin; change the wire, not the fuse.

Why the wire, not the load: a 12 AWG conductor at 20 A gives 2.1 W per metre and, as bare wire in still air, a temperature rise of about 32 K; at 40 A it gives 8.3 W per metre and 129 K; at 100 A, 52 W per metre (script Section 4). Real insulated and bundled wire runs much hotter. The simple model shows the scaling only (heat x4 when current x2); it is not a rating.

**Short-circuit current.** A fully charged 100 Ah deep-cycle battery with an assumed internal resistance of 6 milliohm can drive over 2 000 A into a dead short; a small 7 Ah sealed battery about 500 A; the 6 AWG cable of a 4 m loop limits the 100 Ah battery to about 1 100 A (script Section 5; all internal resistances assumed). This is why a dropped wrench can weld, why the main fuse sits at the positive post, and why a cheap fuse rated for 32 V DC at a few hundred amps interrupting rating is a different component from an AC breaker.

### 9.5 Charging, state of charge and charge time
**Rest voltage and state of charge** (original table; flooded 12 V, rested 4 hours): 12.7 V = 100 percent; 12.4 V = 75; 12.2 V = 50; 12.0 V = 25; below 11.9 V nearly flat. The manufacturer table found (discoverbattery.com, accessed 2026-12-03) gives the same ladder: above 12.65, 12.45, 12.24, 12.06 and 11.89 V for 100, 75, 50, 25 percent and discharged. Agrees within 0.05 V.

**Charge voltage** (original): bring-up 14.4 to 14.8 V, float 13.5 to 13.8 V, equalise (flooded only) about 15.5 V, never sustained 15 V or more outside equalise.

**Temperature compensation.** A 12 V battery has six cells. Charger practice is about 3 mV per cell per degree C, with some makers using up to 5 mV (microtex.com excerpt, accessed 2026-12-03; manufacturer limits vary). Absorb voltage correction relative to 25 C:
| Battery at | 3 mV per cell | 4 mV | 5 mV |
|---|---|---|---|
| 0 C | +0.45 V | +0.60 V | +0.75 V |
| -20 C | +0.81 V | +1.08 V | +1.35 V |
| -30 C | +0.99 V | +1.32 V | +1.65 V |
Added to 14.4 V, the figure at -20 C is 15.2 to 15.8 V. The original's "roughly +1 V at -20 C" falls inside this range (script Section 9). The consequence is more important than the number: at that voltage everything on the bus sees 15 to 16 V. Check the voltage limit of every load (many 12 V electronics stop at 14.5 to 15 V) and disconnect sensitive loads during a cold charge. Without a sensor, set the cold-weather charge by hand and stop when the case is warm and the current has fallen to a trickle.

**Charge time.** For a 100 Ah battery 50 Ah down on a 10 A charger, assume the first 30 Ah returns at full current at 0.95 efficiency, and the last 20 Ah returns during an exponential taper at 0.80 efficiency. The bulk phase takes 3.2 h. The taper has a time constant of 2.6 h; stopping at 2 A (C/50) takes 4.2 h more, a total of **7.4 h**; running to 0.5 A (C/200) takes 7.9 h more, a total of **11.0 h** (script Section 6). The original's 5 to 8 hours therefore holds if the charge ends at a 2 A taper (about 95 percent charged). A 20 A charger cuts the bulk phase to 1.6 h but not the taper (total about 9.5 h to 0.5 A): the original's remark that bigger chargers do not shorten the final hours much is confirmed. **Assumed model, not a test.** Measure the taper of your own battery.

### 9.6 Capacity test
Original method: connect a steady load of 5 percent of the rated Ah in amps, time to 11.5 V under load, Ah = amps x hours. 5 A for 14 h = 70 Ah = 70 percent of 100 Ah. Do the test warm; a cold battery tests low. A battery below 50 to 60 percent of rating serves light duties only.

### 9.7 Freezing
Original table versus a manufacturer table (discoverbattery.com, accessed 2026-12-03):
| Charge | Original (C) | Manufacturer (C) | Difference |
|---|---|---|---|
| 100 % | -57 | -59.4 | 2.4 K |
| 75 % | -37 | -48.3 | 11.3 K |
| 50 % | -27 | -36.7 | 9.7 K |
| 25 % | -17 | -26.7 | 9.7 K |
| 0 % | -9 | -23.3 | 14.3 K |
The original is warmer (more cautious) in every row. A second source (mathscinotes.com, "Battery freezing math") puts a discharged battery at about -10 C, which matches the original and not the manufacturer, so the sources disagree. Keep the original's column. Rule: in central Alberta, hold batteries above 75 percent charge from November to March; at 50 percent a -27 C night is a possible failure.

Cold also cuts capacity: the original says about half at -20 C. Unverified here; plan on it.

### 9.8 Hydrogen and ventilation
Charging current above the "gassing voltage" splits water. One ampere-hour into water splitting gives 0.0187 mol of hydrogen, or 0.46 L at 25 C, **per cell** (script Section 7: 3 600 coulombs / 96 485 / 2 x 24.8 L per mol). A 12 V bank has six cells. If 10 A **all** went into gassing, 27.8 L an hour of hydrogen would form; to keep that below 1 percent in the air (one quarter of the 4 percent lower explosive limit the original cites) takes 2.8 cubic metres of fresh air an hour, and 0.7 to stay under 4 percent. In a closed 9.6 m3 shed the 4 percent limit would be reached in 13.8 hours.
- These are upper bounds. Real gassing takes a few percent to tens of percent of charge current (assumed), so ordinary charging needs far less. The bound sets the design: **provide at least 3 m3 an hour of through-ventilation for each 10 A of charge**, with an inlet low and an outlet high, as high as practical. Hydrogen is lighter than air and collects under a ceiling.
- 1 percent is the author's design margin, not a quoted code value; no battery-room code was consulted.
- An equalise charge produces much more gas than a float charge: do it outdoors or in the open air.

### 9.9 Small hydro: power and the pipe
The original: P (W) = 5 x head (m) x flow (L/s) for a system of about 50 percent efficiency. Checking: 1 000 kg/m3 x 9.81 m/s2 x 0.5 = 4.9 W per metre per L/s. At 8 m and 2.5 L/s: 98 W (the original rounds to 100 W) and 2 400 Wh a day.

**The pipe.** Head loss in a plastic pipe by the Hazen-Williams formula (C = 150, assumed for new plastic):
hf (m) = 10.67 x L x Q^1.852 / (C^1.852 x d^4.87) with L in m, Q in m3/s, d in m.
For 2.5 L/s and a pipe length of 100 m (the original gives no length; this is an example):
| Pipe bore (mm) | Head lost (m) | Net head (m) | Power (W) |
|---|---|---|---|
| 25 | 95.7 | none | none |
| 32 | 28.8 | none | none |
| 40 | 9.7 | none (-1.7) | none |
| 50 | 3.3 | 4.7 | 58 |
| 63 | 1.1 | 6.9 | 85 |
The original's 100 W needs a pipe so large that the loss is small (more than 63 mm for 100 m) or a short pipe. The loss scales with length: halve the length, halve the loss. **Rule: first find the pipe bore that loses less than 10 percent of the head; then compute power from the net head.** Velocity in a 50 mm pipe at 2.5 L/s is 1.3 m/s, comfortable.

### 9.10 Dump load
Power in a resistor = V squared / R.
- A household 1 500 W, 120 V element has R = 9.6 ohm. At 12 V it gives 15 W; at 48 V, 240 W (original; script Section 12 reproduces).
- Resistance needed to dump a generator of P_max at the 14.4 V charging limit: R = 14.4 squared / P_max. 150 W: 1.38 ohm (10.4 A); 300 W: 0.69 ohm (20.8 A); 600 W: 0.35 ohm (41.7 A). Measure the resistance of the real load with the meter and compute V squared / R before trusting it.
- Six 55 W automotive headlamps (hot resistance 3.17 ohm each at 13.2 V) in parallel give about 390 W at 14.4 V by constant-resistance arithmetic. Lamps heat as they dump; mount them where they cannot start a fire, and expect them to burn out in a year of daily dumping.
- **Water tank as the dump.** 300 W into 100 L heats the water 2.6 K an hour and takes about 33 hours to go from 10 C to 95 C with no hot water drawn and no heat loss. A wheel that makes 300 W for 24 hours gives 7.2 kWh, enough to heat 100 L by 62 K in a day. So a water tank takes the surplus as long as hot water is drawn; it needs (a) a thermostat that disconnects the element at about 60 C, (b) a second dump (an air-cooled resistor or a second tank) to take over, and (c) an element that cannot be left dry (dry-fired elements burn out and can ignite the tank).

### 9.11 Matching a permanent-magnet generator to a battery
The original gives a test: spin the machine at a known rpm and note volts. The example 3.5 V at 200 rpm gives 0.0175 V per rpm and 800 rpm for 14 V open-circuit.

**Charging operating points** (assumed values: armature resistance 0.30 ohm, battery 12.8 V, blocking diode 0.5 V; script Section 11): the torque constant is 0.167 N m per amp. Charging begins at 760 rpm.
| Charge current (A) | Shaft speed (rpm) | Battery power (W) | Shaft power (W) | Torque (N m) | Efficiency |
|---|---|---|---|---|---|
| 2 | 794 | 26 | 28 | 0.33 | 0.92 |
| 5 | 846 | 64 | 74 | 0.84 | 0.86 |
| 10 | 931 | 128 | 163 | 1.67 | 0.79 |
| 15 | 1 017 | 192 | 267 | 2.51 | 0.72 |
| 20 | 1 103 | 256 | 386 | 3.34 | 0.66 |
(Bearing and windage losses are not included, so real efficiency is lower.)

**Gear ratio.** From a 200 rpm shaft to 931 rpm: 4.66 to 1. From a 12 rpm wheel shaft (the order of the A05 Ch1 overshot wheel) to 931 rpm: about 78 to 1, which needs two or three stages (a single stage past about 6 to 1 is clumsy; see A05 Chapter 1 for the gear train). The efficiency of that train is not counted above and could be 70 to 85 percent in wood; divide the shaft power by it.

**Why the diode matters.** Without the diode, a machine standing below 760 rpm would motor the battery and the wheel would be driven backwards by the battery. With it the machine delivers only above cut-in.

**Cold panels (safety note for later chapters).** Panel open-circuit voltage rises as it gets cold: a panel of 37 V at 25 C reaches about 42 V at -20 C (coefficient -0.29 percent per K assumed). Two such panels in series give 84 V at -20 C, above the 50 V line in original section 1.2 (script Section 13).

## 10. Inspection and tests
Do these after the commissioning test in original section 6.8.
1. **Voltage-drop test under load.** Run the largest load and measure at the battery and at the load. Drop at most 3 percent (0.36 V at 12 V).
2. **Hand check of connections after 10 minutes of load**, with the system off: warm is acceptable; too hot to hold is a defect.
3. **Fuse pull test.** Pull each fuse and confirm the circuit is dead at the load end.
4. **Generator test**, with the load lamp, at three speeds. Record volts at each. Watch the cut-in speed against the calculation.
5. **Dump test**, with the battery disconnected through a fused link and the generator at low speed (never at full speed): confirm the dump load takes the power and measure its current.
6. **Battery rest voltage** weekly; **capacity test** each spring (Section 9.6).
7. **Ventilation check**: hold a strip of tissue at the outlet during charging and see it move.

## 11. Failure modes
| Failure | Cause | Consequence | Prevention |
|---|---|---|---|
| Wire insulation melts | Undersized wire, no fuse, loose lug | Fire | Section 9.4; fuse at the bus; tug-test |
| Battery frozen and cracked | Held below 75 percent in a cold shed | Acid leak, lost battery | Section 9.7; insulated box; charge in autumn |
| Overcharge boils battery | Cold compensation applied with a warm battery; no sensor | Water loss, hydrogen, acid mist | Check case temperature; stop when hot |
| Hydrogen pocket explodes | Closed box; spark at a terminal | Burns, blast | Section 9.8; vented box; make the last connection away from the battery |
| Generator races | Battery disconnected, dump load too weak | Overvoltage, burnt electronics, thrown parts | Sections 9.10, 9.11; manual stop; never run without a load |
| Dump tank scalds or element burns | No thermostat, element dry | Scald, fire | Section 9.10 |
| Pipe loses all the head | Pipe too small or too long | No power | Section 9.9 |
| Diode burns out | Under-rated, no heat-sink | Battery drains through generator | Rate at 2x current; bolt to heat-sink |
| Parallel strings fight | Mixed ages | Hot batteries, early failure | Fuse each string; same type and age |

## 12. Troubleshooting
| Symptom | Likely cause | Check |
|---|---|---|
| Battery rests below 12.0 V after a day of charging | Undercharged, sulphated, weak cell | Charge to taper; hydrometer; capacity test |
| Lights dim only when the pump runs | Voltage drop in the pump cable | Measure at pump and at battery under load; Section 9.3 |
| Generator turns freely, no charge | Below cut-in speed, diode backwards, fuse blown | Meter on generator terminals; count rpm |
| Charge current falls but battery hot | Overcharge, shorted cell | Stop; check each cell gravity |
| Dump controller always on | Battery voltage reading high from poor ground | Check controller ground and sense lead |
| Fuse keeps blowing on a branch | Short or too small a fuse | Disconnect loads; find the short; do not raise the fuse above the wire rating |

## 13. Four operating conditions
- **Standard.** Full bank, correct gauge, bus, fuses, dump load and temperature-compensated charge (Sections 7, 9).
- **Resource-constrained.** Salvaged parts. Use the longest-run table to reuse any cable only on short runs. A battery of unknown history is capacity-tested before it is trusted. A treadmill motor with a diode and a headlamp bank is a valid small system; add a manual disconnect and visit it daily.
- **Emergency.** One good car battery and a short fused lead: a 5 A fuse and 1 to 2 m of 14 AWG feeds a 12 V lamp or a radio. Keep the battery above 12.2 V; charge by any means (hand-driven generator, vehicle engine with an alternator, a salvaged panel). Never run the engine inside a building.
- **Last resort.** No fuse, no diode, no controller: do not connect a rotating generator to a battery. Use the machine's mechanical power directly, or use a fire for light and heat. A fuse-less circuit can be run only with a thin copper wire strand tested to fail well before the wire it protects (original section 6.3), and only for a trial.

## 14. Maintenance
Weekly: rest voltage, smell, heat, leaks. Monthly: water level (flooded), top clean, clamps tight, hand check of lugs. Each autumn: full charge, equalise flooded batteries outdoors, insulate box, check ventilation and rodent guards. After storms: fuses, bus, diode, controller. Each spring: capacity test; retire cells below about 50 to 60 percent. Log the dates, the voltage and the fuses. Replace dump lamps yearly; test the dump yearly.

## 15. Emergency and last-resort procedures
1. **Lights tonight.** Use one battery of at least 50 Ah. Fuse the positive lead at 5 A within 0.3 m of the post. Run 14 AWG or heavier to 12 V LED lamps. Total power under 60 W.
2. **Radio and charging.** Add a 3 A fuse branch. Check that the battery stays above 12.2 V at rest.
3. **Generator tripped or racing.** Do not touch the shaft. Stop the wheel by shutting the gate (A05 Chapter 1). Reconnect only after you know why it was open.
4. **Battery on fire.** Disconnect if reachable without risk; smother with sand; leave if the case is bulging; stay upwind (original section 1.6).
5. **No meter.** Use a lamp as a test; reading with the lamp tells live or dead but not how much.
6. **Last resort.** When the equipment or the knowledge is not there, do not run a system. Original Chapter 3 section 0 and A05 Chapter 2 give the safe alternatives (fire, mechanical power).

## 16. Resource use and environmental limits
Resource use. The bank is the largest resource: a 125 Ah, 12 V bank weighs 30 to 40 kg of lead and acid and takes many months of salvage. Cable copper, a fuse and a diode are the smallest but are the first things to fail; stock spares. Energy: at 10 A, 100 Ah, round-trip efficiency about 0.80 to 0.85 (assumed), 15 to 20 percent of every watt-hour into the battery is lost as heat. Environmental limits: battery capacity falls to about half at -20 C (original, unverified); batteries must stay above their freezing point (Section 9.7); hot sheds above 40 C shorten battery life; ice on the intake and in the pipe cuts hydro output (Ch1); lightning and snow on lines are hazards for panels and wind (later parts). Do not dispose of lead or acid on the ground (original section 5.5).

## 17. Risks
Electric shock (above 50 V, wet skin); burns and arc flash from a battery short; fire; hydrogen explosion; sulphuric acid in the eye; lead poisoning; falls and moving parts at the wheel; scald from a dump tank; carbon monoxide if any engine is involved. All are covered in original Chapter 3 section 1 and A05 Chapter 1. **Specialist review needed** before use beyond a trial: a qualified electrician for any mains-voltage work and any building wiring; a battery-room code check for hydrogen ventilation; a person competent in dams and pipes for penstock and intake.

## 18. Cross-references
- Vol05 Ch3 s1 (safety), s2.4 (meter), s2.5 (budget), s3 (panels; not yet developed here), s6.8 (commissioning), s8.5 (rewinding, not yet developed here).
- A05 Ch1: head and flow survey; overshot wheel; gear train. A05 Ch2: charcoal, heaters, biogas (the alternatives to electric heat).
- A01 Ch4 (carbon monoxide), Vol 1 Ch 4 (first aid).
- A06 Ch4 (spillway coefficient C-A06-12, the same figure as C-A05-1), A04 chapters for lead and iron (battery plates, bearings), A09 for radio loads. These cross-references are to chapter areas, not exact section numbers; confirm when those volumes are finished.
- Later A05 Chapter 3 parts: solar salvage, inverters, engine generators and rewinding.

## 19. Proposed corrections (additive; logged in registers/CORRECTION-REGISTER.md)
- **C-A05-8** (Tier 1 type, internal consistency; script reproduced). Original Chapter 3 section 8.1 small-hydro example: "8 m drop, 2.5 L/s, P about 100 W" omits penstock friction. By Hazen-Williams a 100 m pipe of 40 mm bore loses 9.7 m of the 8 m head; 63 mm loses 1.1 m. Additive note: state the net head, not the gross head, and add a pipe-size step.
- **C-A05-9** (Tier 1 type; assumed model). Original section 7.3 "5 to 8 hours" charge time holds only to about a 2 A taper; a full charge to 0.5 A takes about 11 hours in the model. Additive note.
- **C-A05-10** (Tier 2: needs a primary source). Original section 5.4 freezing table is 2 to 14 K warmer than one manufacturer table; the sources disagree on the discharged case. No change to the original recommended; flag.
- **C-A05-11** (Tier 1 type, additive). Original section 8.4: a water-tank dump has finite capacity (33 hours to 95 C at 300 W with no draw); needs thermostat and second dump.
- **C-A05-12** (Tier 1 type). Original section 5.5 hydrogen: add ventilation figure of 3 m3/h per 10 A as a design bound.

## 20. Sources, verification label and what remains
**Verification label: Draft. Calculation-checked by the author (24 script checks); not independently re-run; not specialist reviewed; no physical test.**

Sources, all accessed 2026-12-03 and seen as search excerpts only (full pages not read):
- discoverbattery.com, "What is the freezing point of battery acid (electrolyte)": freezing-point and rest-voltage table (manufacturer; secondary).
- mathscinotes.com, "Battery Freezing Math" (2013): discharged-battery freezing near -10 C (secondary, blog).
- microtex.com, "Lead-Acid Battery Operating Temperature Rules": 3 mV per cell per C compensation (secondary).
- solar-store.com, "Sun Insolation Hours per Day in Canadian Cities" (PDF): Edmonton values seen without column headings (secondary; unverified).
- Standard constants (Faraday 96 485 C/mol, molar volume 24.8 L/mol at 25 C, water 4.186 kJ/kg K, copper resistivity 1.72 x 10^-8 ohm m) and the Hazen-Williams equation (SI form, C 150 for plastic) are textbook values used from general knowledge; no source page was fetched for them.

**Assumed and unverified:** the loss chain behind 0.65; peak sun hours; internal resistances; charge-acceptance model; real gassing fraction; diode drop; armature resistance of the example machine; Hazen-Williams C; 1 percent hydrogen margin; panel temperature coefficient. **Not done:** no electrician, fire-code or battery-room review; no dam, intake or penstock review; no field measurement of any battery or generator; no printed proof.

**Remaining in A05 Chapter 3:** solar salvage and string voltage (section 3), inverters and grid-tie (section 4), engine generators (section 7), rewinding and axial-flux building (section 8.5), lightning and earthing; the dump controller circuit.
