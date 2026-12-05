# D04 Chapter 6: Generators and alternators

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05. Not reviewed by an electrician, an electrical engineer or a mechanical engineer. Not field tested; no machine in this chapter was built or run in the writing run. Numbers marked `[UNVERIFIED]` were not checked against a source; see section 24. Every worked number in sections 5 to 17 was computed by `manuscript/D04/calc/ch06_generator_calc.py`; its output is `ch06_generator_calc.out.txt` beside it.

How other volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed manuscript plans; A04, A06, A08 and D05 by volume only. Chapters of this volume are "ch 1", "ch 2" and so on. Chapter 5 (windings) was not yet written when this chapter was drafted; it is cited for winding method and iron.

Region: the source text was written for central Alberta. The place-dependent matters here are frozen intakes and pipes, ice thrown from blades and low winter flow (section 10 and 11), and 60 Hz as the local frequency. Where a different frequency applies, the formulas are given in terms of frequency.

## Purpose and when to use this chapter

Use this chapter when you must **turn a rotating shaft into electricity** from a water wheel, a turbine, a windmill or an engine, safely and in a way that suits the load. A05 ch 1 to 4 build the prime mover; A05 ch 9 and A09 ch 8 operate the finished system. This chapter is the electrical design between them.

It does these jobs:

1. Explain what sets a generator's voltage and frequency (sections 5 and 6).
2. Describe the machines a community actually finds: permanent-magnet motors and alternators, car alternators, induction motors, engine sets (sections 7 to 9), and how to test an unknown machine (section 12).
3. Match a machine to its prime mover by speed, torque and power (sections 10 to 11).
4. Rectify, regulate and protect: rectifiers, voltage and frequency control, dump loads (sections 13 to 16).
5. Commission it: first run, overspeed, loss of load (sections 17 and 18).

## 1. Do this first: the generator card

Copy and pin at every generator.

```
GENERATOR CARD                            place ________  date ______
 1  A GENERATOR MUST NEVER RUN WITHOUT A LOAD. If the battery is
    disconnected the machine races and its voltage climbs with speed.
    A dump load of at least full output is always connected.
 2  DO NOT FEED A LINE THAT MAY BE LIVE ELSEWHERE, AND NEVER
    BACK-FEED A BUILDING. Use a transfer switch or separate cords.
 3  GUARD EVERY BELT, SHAFT AND PULLEY. No loose clothing, no hair,
    no jewellery. Stop the machine to adjust anything.
 4  ENGINE SETS: OUTDOORS, 6 m FROM DOORS AND WINDOWS, EXHAUST AWAY.
    Carbon monoxide kills in minutes. A garage is not outdoors.
 5  MAGNETS: neodymium snaps together and breaks fingers; eye cover;
    keep away from pacemakers, cards, watches, instruments.
 6  Above 50 V a.c. or 120 V d.c. or at any mains voltage: trained
    person, second checker, proven isolation (ch 1).
 7  Never disconnect the battery of a running alternator.
 8  Stop and lock the prime mover before any work. A turbine or
    wheel can turn from wind or water by itself.
 9  Fuse the output at the machine.
10  MAIN SWITCH AND STOP: ________________________________
```

**If you do only three things:** keep a dump load (or battery) connected to every generator at all times; guard every moving part; and prove the machine and its line dead and locked before touching anything.

## 2. Safety warnings (read twice)

1. **A machine without a load races.** A permanent-magnet generator's voltage rises in proportion to speed. A unit that gives 14 V at 800 rpm gives 42 V at 2400 rpm and 56 V at 3200 rpm (calc G): past the 50 V line of ch 1 and past the rating of every part on the circuit. Wind and water turbines can reach three times their working speed within seconds when load is lost.
2. **A generator can feed power back down a line and kill a line worker.** Any generator connected to a line can energise it (back-feed). Isolate, lock and earth (ch 1 section 7) and keep a physical break (transfer switch) between a generator and house wiring.
3. **Rotating machinery catches clothing and hair and pulls a person in.** Guard belts, pulleys, couplings and shafts. Stop and lock the prime mover before working on them.
4. **Carbon monoxide.** An engine set outdoors, away from windows and doors, not in a garage or three-sided shed (ch 1; A01).
5. **Neodymium magnets** pinch, break fingers when snapping together, shatter if slammed, and fly across a bench. Wear eye protection; use wood spacers; handle one at a time; keep them away from pacemakers, cards and meters.
6. **Ice and thrown parts.** Ice thrown from blades and parts thrown from failed rotors injure. Keep people and animals clear of the blade circle and of the line of any flywheel.
7. **Falls kill.** A tilt-up (hinged) tower lets you work at ground level. Never climb a tower in wind or near a line.
8. **Heat.** A generator that is hot to the hand is overloaded or has a shorted coil. Switch off and find the cause.
9. **Two generators in parallel must match voltage, frequency and phase** before the switch closes; a wrong connection causes violent mechanical shock and can wreck both. Do not do it casually (section 15).
10. **Induction generators, mains-voltage machines and anything above the 50 V and 120 V lines** are trained-person work with a second checker.

## 3. Prerequisites and cross-references

You need ch 1 (Ohm's law, power, a.c., frequency, three-phase), ch 2 (wire sizes, fuses) and ch 3 (the meter, the volts-per-rpm test, a frequency check). Ch 4 gives the battery and its charging stages; ch 5 gives winding method, the iron and the winding jig; ch 7 gives induction motors, whose nameplate method is used here for the induction generator; ch 8 gives protection and earthing for the output line.

Other volumes: A05 ch 1 to 4 (water wheels, turbines, windmills, shafts and belts, engines), A05 ch 9 (household systems), A09 ch 8 (village microgrid, operating routine), D05 (bearings, shafts and alignment, winding machines), A04 (iron and copper), A07 ch 6 and ch 7 (energy, electricity). Water-engineering notes are in `development/WATER-ENGINEERING-001.md` (items 070 and 071); belts and shaft power in `development/MECHANICS-002.md` (items 061 and 066).

Used by: ch 8 (the source of a network), ch 9 (charging station), ch 12 (commissioning and symptom tables).

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute or how to make it |
|---|---|---|
| Tachometer | hand or optical | count turns: mark the shaft, count marks in 10 s; or stroboscope disc (ch 3 section 13) |
| Drill or motor for driving the test | variable-speed drill | hand crank with a gear; belt from a bicycle |
| Meter and clamp | digital, analogue | ch 3 instruments |
| Rectifier diodes | stud or bridge | salvaged bridge from a car alternator, welder or charger, on a heat sink |
| Heat sink | finned aluminium | an aluminium plate or a steel plate, 3 mm or thicker, with a thin film of grease |
| Dump load | heating elements, bulbs | headlight bulbs, a water heater element in a tank, resistor from salvaged heater wire |
| Switch and fuses | rated for d.c. | automotive breakers, ch 2 hand-made fuse, tested |
| Belts and pulleys | V-belts, flat belts | rope, leather, salvaged fan belts (A05 ch 4) |
| Shaft, bearings | machine-made | D05 |
| Guards | wire mesh, boards | wooden box or fence round the drive |
| Magnets | neodymium, ferrite | ferrite loudspeaker magnets (weaker, safer) |

## 5. What sets the voltage

A conductor moving across a magnetic field has a voltage induced in it. In a coil of N turns, the voltage is proportional to the number of turns, the strength of the field, and the speed:

E is proportional to N x flux x speed.

For a sine-wave machine, E (rms) = 4.44 x f x N x flux (peak, per pole) [standard formula; not re-derived here]. Example: a coil of 88 turns with 0.4 milliweber of flux per pole at 20 Hz gives 4.44 x 20 x 88 x 0.0004 = 3.13 V per coil (calc B).

Three practical consequences:

- **Doubling the speed doubles the voltage.** A machine is chosen so that the working speed gives the working voltage, plus a margin for drops.
- **Doubling the turns doubles the voltage** at the same speed, but with the same copper area the wire is thinner and the current rating halves (ch 5).
- **More or stronger magnets raise the flux and so the voltage.** A salvaged machine cannot be changed except by rewinding.

Under load the terminal voltage falls below E, by the voltage lost in the winding resistance and in the magnetic effect of the load current (armature reaction). A permanent-magnet machine therefore has a falling voltage with load; one with field coils lets you adjust the field current to compensate (section 14).

## 6. Frequency, poles and speed

An alternator makes one full cycle each time a pair of poles passes a coil. Frequency f = p x n / 60, with p the number of pole pairs and n the speed in rpm. Calc A:

| Poles | Speed | Frequency |
|---|---|---|
| 12 | 200 rpm | 20 Hz |
| 12 | 300 rpm | 30 Hz |
| 8 | 450 rpm | 30 Hz |
| 4 | 1800 rpm | 60 Hz |
| 4 | 1500 rpm | 50 Hz |
| 2 | 3600 rpm | 60 Hz |

For 60 Hz a 4-pole machine must turn at 1800 rpm and a 6-pole machine at 1200 rpm; a 4-pole machine for 50 Hz at 1500 rpm. A slow wheel or turbine either needs gearing or a machine with many poles.

A machine that charges a battery through a rectifier does not care about the frequency, only the voltage. A machine that feeds an a.c. load directly must hold its speed to hold its frequency (section 15).

## 7. Permanent-magnet machines

### 7.1 Salvaged permanent-magnet d.c. motors

Treadmill, scooter, wheelchair and electric-bicycle motors are permanent-magnet motors and generate when spun. Voltage rises with speed. Add a diode to stop the battery from driving the machine as a motor. Brushes wear; commutator needs care (ch 7). They generally need higher speeds (several hundred to a few thousand rpm) than a wheel or turbine gives, so need gearing up.

### 7.2 Brushed universal motors (drills, vacuums)

Poor generators; they need field excitation and rarely produce useful output. Use only as a last resort.

### 7.3 Axial-flux permanent-magnet alternators

Two steel discs hold magnets facing each other, with flat coils fixed between them. An even number of magnets with alternating poles; a common three-phase arrangement is 12 magnets and 9 coils, with the coils grouped 1-4-7, 2-5-8 and 3-6-9. With 12 poles the frequency at 200 rpm is 20 Hz (calc A). The rotor turns, the stator stays still. The winding method, jig and potting are in ch 5.

**Design steps** (source method, adapted):

1. Target: battery voltage plus a margin (14 to 15 V for a 12 V system) at a reachable rpm, say 150 to 300.
2. Voltage is proportional to turns x speed x magnet strength. Do not rely on calculation alone: wind one coil, mount it, spin the rotor at a known speed, measure, and scale the turns.
3. **Worked example 1 (turn scaling).** A trial of 50 turns per coil gives 8 V (rectified, no load) at 200 rpm. For 14 V at 200 rpm: 50 x 14 / 8 = 87.5, say 88 turns per coil. For 14 V at 150 rpm: 117 turns (calc D). Check that the wire still fits in the coil space; if not, use thinner wire or aim for a higher rpm. Under load the voltage sags, so leave a margin: aim for the cut-in rpm to be a little below the speed your turbine actually reaches in light wind.
4. Wind coils with equal turns, join in series to raise voltage. For three-phase, join star (one end of each phase to a common point) for the voltage figure used in section 13.
5. Cast the coils in epoxy or resin to hold them and shed heat.
6. Rectify and fuse (section 13).
7. Keep the air gap small but safe; the rotor must never touch the coils.
8. Thicker wire for low-voltage, high-current machines; thinner for higher voltage; fill the coil space well so the resistance stays low.

The author's rule applies: iterate by testing, and draw the design in the notebook before building.

### 7.4 Magnets

Check polarity with a compass: the needle's north end is attracted to a magnet's south face. Use ferrite magnets where you can; neodymium from hard-disc drives and speakers is stronger but dangerous (section 2). Keep magnets away from the electronics of the system.

## 8. Car alternators

A car alternator makes 12 V d.c. (after its built-in rectifier) at 14 V and typically 40 to 100 A [UNVERIFIED], with a rotating field coil. It needs two things: a field current (supplied through the regulator and the battery) and speed, around 1500 rpm and more [from the source], so gearing up. It is inefficient at low speed.

1. Fit a regulator and a fuse. A car regulator holds about 14 V; a faulty one cooks a battery.
2. Provide a dedicated field supply with a switch, so that the field is not left on from the battery when the machine is stopped (a stopped alternator with its field on drains the battery).
3. Guard the belt.
4. **Never disconnect the battery while the alternator is running.** The result is a damaging voltage spike that destroys the diodes and any electronics on the line.
5. Example: 14 V at 60 A is 840 W electrical. A turbine of 150 rpm requires a 10 to 1 step-up to reach 1500 rpm (calc N).

A car alternator on a small engine can charge a battery directly (ch 4): fit a regulator, a fuse, and guard the belt.

## 9. Induction machines and engine sets

### 9.1 The induction motor as a generator

A squirrel-cage induction motor can generate if it is spun above its synchronous speed and given the magnetising current it needs from a supply or from capacitors. **It is advanced work at mains voltage and the source flags it.** Method:

1. Find the synchronous speed: 120 x f / (poles). A 4-pole machine at 60 Hz is 1800 rpm (calc A).
2. Drive it a few per cent above that. At 3% above, 1854 rpm (calc M).
3. Self-excited: connect capacitors across the terminals. The capacitance per phase C is about I_0 / (2 pi f V), with I_0 the magnetising (no-load) current measured with the motor running on a supply. Example: 3 A, 230 V, 50 Hz needs 41.5 microfarad; 4 A, 120 V, 60 Hz needs 88.4 microfarad (calc M) [formula UNVERIFIED]. Use capacitors rated for continuous a.c. at at least 1.5 times the working voltage.
4. Voltage depends on speed, load and the capacitors; there is no regulation without a separate controller. A load that is switched off can cause high voltage. Fit a ballast load (section 14).
5. Do not connect to a line. It is only for an isolated supply, run by a trained person.

### 9.2 Synchronous alternators with regulators

A salvaged synchronous alternator with its automatic voltage regulator (AVR) holds voltage as load changes. Without the AVR, voltage follows speed and load. Know which you have. Examine the nameplate for volts, amps, kVA, rpm, frequency, power factor and phases.

### 9.3 Engine generator sets

Gasoline and diesel sets are short-lived (fuel degrades in 3 to 12 months untreated [source, UNVERIFIED], supplies run out, engines wear). Use for intense jobs: charging a bank, a power tool, pumping water. Engine mechanics and fuels are in A05 ch 2 and ch 4.

1. Outdoors only, at least 6 m from doors, windows and vents, exhaust pointing away. A canopy open on all sides is acceptable; a closed or three-sided shed is not.
2. Under cover from rain and snow, with free airflow; never in standing water.
3. Cool before refuelling. Fuel on a hot exhaust ignites. Store fuel away from the set in approved cans.
4. Earth the frame as the maker's manual says (ch 8).
5. No back-feeding; use a transfer switch or run cords directly.
6. Heavy extension cords; never daisy-chain (ch 2).
7. Check the oil every use.
8. Cold starts at -20 C: a block heater or warmed battery and winter oil help; no starting fluid on engines with glow plugs or heaters.
9. Run at a steady load of about 50 to 75% of rating; light loads waste fuel and foul the engine.

**Charging a bank from a set** (ch 4): a 10 A charger delivering 14.4 V needs about 180 W from the set, allowing 80% charger efficiency [UNVERIFIED] (calc P). A 100 Ah bank, half depleted, takes 5 to 8 hours including the slow top-off. A bigger charger does not shorten the final hours much.

## 10. Matching a machine to a water source

A05 ch 1 and 3 build the wheel or turbine. The electrical question is how much power the water gives and how fast the shaft turns.

### 10.1 Power from head and flow

P (W) = 9.81 x head (m) x flow (L/s) x efficiency. With efficiency about 0.5 this is about 5 x head x flow, the source rule. Calc H:

| Head | Flow | Rule (5 H Q) | 9.81 H Q x 0.5 | at 0.6 |
|---|---|---|---|---|
| 3 m | 20 L/s | 300 W | 294 W | 353 W |
| 10 m | 5 L/s | 250 W | 245 W | 294 W |
| 30 m | 2 L/s | 300 W | 294 W | 353 W |
| 8 m | 2.5 L/s | 100 W | 98 W | 118 W |
| 17 m | 60 L/s | 5100 W | 5003 W | 6004 W |

**Worked example 2.** Drop of 8 m; a 10 L bucket fills in 4 s: flow 2.5 L/s. P is about 5 x 8 x 2.5 = 100 W, about 2354 Wh in 24 h (calc H); the source rounds this to 2400 Wh/day. Measure again in mid-winter: prairie creeks can drop sharply or freeze.

### 10.2 Head, flow and pressure

**Head** is the vertical drop between intake and turbine: measure with a long clear hose filled with water, or with a level and measuring stick. **Flow:** time a bucket of known volume (10 L in 4 s is 2.5 L/s), or the channel cross-section and float speed. Static pressure for fresh water is about 9.81 kPa per metre of head: 8 m gives 78.5 kPa, 30 m gives 294 kPa (calc H) before flow losses (WATER-ENGINEERING-001 item 071). Pipe friction reduces the usable head: measure the pressure with a gauge with water flowing, and use that, not the static value. The energy balance for a hydraulic ram (WATER-ENGINEERING-001 item 070) is delivered flow no more than source flow x drive head / delivery head: 20 L/min, 2 m and 10 m give at most 4 L/min (calc H); that device pumps water and is not a generator.

### 10.3 Frost and ice

Intakes freeze, pipes burst and wheels stop. Bury pipe below frost depth (often 1.5 to 2.4 m in central Alberta, site dependent [source, UNVERIFIED]) or design it to drain down. Do not dam a stream completely; think of downstream users and fish.

## 11. Matching a machine to wind and to a shaft

### 11.1 Wind

Power in the wind P = 0.5 x air density x swept area x speed cubed x efficiency (Cp). With air density 1.225 kg/m3 (sea level; lower at altitude and in cold air differs [UNVERIFIED]) and Cp about 0.3 [UNVERIFIED]: a 2 m rotor gives 37 W at 4 m/s, 125 W at 6 m/s, 296 W at 8 m/s; a 3 m rotor gives 281 W at 6 m/s and 1299 W at 10 m/s (calc I). Power rises as the cube of wind speed, so a site's average wind matters far more than its peak. The source says central Alberta averages roughly 3 to 5 m/s at 10 m [verify locally], small turbines start at about 3 to 4 m/s and give useful power above 6 m/s. Measure before you build. Site on open ground with the tower at least 9 m above anything within 150 m [source]. **Furling** (turning out of the wind by a hinged tail or offset rotor) is essential in storms. Tower safety is in section 2.

### 11.2 Shaft power and belts

Shaft power P = torque x 2 x pi x rpm / 60 (MECHANICS-002 item 066). 5 N m at 60 rpm is 31.4 W. 100 W at 150 rpm is 6.37 N m; at 800 rpm only 1.19 N m (calc J). The generator needs a fraction of the torque at the higher speed; that is why gearing up works.

Belt drive: output rpm = input rpm x driver diameter / driven diameter (MECHANICS-002 item 061). 60 rpm x 50 / 150 is 20 rpm (calc K). To step a wheel at 40 rpm up to 800 rpm needs 20 to 1; two belt stages of about 4.5 to 1 each give 20. Each stage has about 5% loss [UNVERIFIED], so two stages pass 0.90 of the power: 100 W of electricity at a generator efficiency of 0.7 needs about 158 W at the wheel shaft (calc K). Belt speed = pi x diameter x rpm / 60: a 0.15 m pulley at 800 rpm is 6.3 m/s, a 0.05 m pulley 2.1 m/s. Guard all nip points. Alignment, bearings and shafts: D05.

**Matching rule.** Choose the generator speed and gearing so that the generator reaches its rated voltage at the wheel's normal speed, and cut-in (the speed at which output reaches the battery voltage) is well below that. If the wheel is very slow, use a machine with many poles (a low-speed permanent-magnet alternator) in preference to a high ratio of belts, which waste power and add bearings to fail.

## 12. Testing an unknown machine

1. Check it for physical damage, bearings turning freely, no rubbing, no smell of burnt varnish.
2. Check the windings and insulation with the meter and the 48 V tester of ch 3 (continuity of each winding, no short to frame).
3. Spin it by hand or with a drill at a known rpm (count turns for 10 s, or use the strobe disc). Meter on d.c. volts (rectify first if a.c.). Note volts and rpm.
4. **Volts per rpm.** Example: 3.5 V at 200 rpm is 0.0175 V/rpm; for 14 V needs 800 rpm; for 15.5 V, 886 rpm (calc C). If the turbine gives 200 rpm, gearing is needed (4 to 1) or a different machine.
5. Check the heating and noise. Stop for any grinding.
6. For an a.c. machine, measure each phase and compare; they should agree within about 5% [UNVERIFIED].
7. Load test (section 17).

## 13. Rectifiers and charging

### 13.1 The rectifier

Rectify a.c. with four diodes (single-phase) or six (three-phase), rated for at least twice the expected current, on a metal heat sink; fuse the output. Silicon diodes drop about 0.7 V each, so a bridge drops about 1.4 V (two diodes in the current path). At 20 A that is 28 W of heat in the rectifier (calc E): at 12 V this loss is serious and a salvaged car-alternator bridge or Schottky diodes (lower drop [UNVERIFIED]) are better. Add a diode in the d.c. line from the battery to the machine, or a relay, to stop it motoring.

### 13.2 Voltage needed from a three-phase star alternator

For a three-phase star machine, the d.c. output of a six-diode bridge is about 2.34 times the phase voltage (rms) minus the diode drop [standard formula; UNVERIFIED here]. To charge a battery you need the charging voltage plus 1.4 V diodes plus about 0.3 V cable drop. Calc E:

| Battery | Charge V | Vdc needed | phase V (rms) | line V (rms) |
|---|---|---|---|---|
| 12 V | 13.0 V | 14.7 V | 6.28 V | 10.9 V |
| 12 V | 14.4 V | 16.1 V | 6.88 V | 11.9 V |
| 24 V | 28.8 V | 30.5 V | 13.0 V | 22.6 V |
| 48 V | 57.6 V | 59.3 V | 25.3 V | 43.9 V |

For a single-phase bridge, d.c. is about 1.414 x rms minus 1.4 V. Where the 48 V values are chosen, remember that the open-circuit line voltage will be higher than at the charging voltage and that 48 V systems approach the 50 V line.

### 13.3 What current flows

The current into a battery is I = (E_dc - V_battery) / R_total, with R_total the winding, diode, cable and battery resistance together. **Worked example 3.** A machine with 0.0175 V/rpm (d.c. open circuit), 13 V battery and 0.25 ohm total: no current at 600 rpm (10.5 V); 800 rpm gives 4 A, 52 W; 1000 rpm gives 18 A, 234 W; 1200 rpm gives 32 A, 416 W; 1500 rpm gives 53 A, 689 W (calc F). Current climbs steeply with speed above cut-in; the machine's current rating and the cable set the limit. The same table shows the machine needs a mechanical input above the electrical figure.

### 13.4 Charging stages

A generator charging a battery needs a controller that follows the stages of ch 4 section 8 and diverts surplus to the dump load (section 14). A 12 V system held at 14.4 V with a 300 W dump is 20.8 A (calc L).

## 14. Voltage regulation, load control and dump loads

### 14.1 Voltage

A salvaged synchronous alternator with AVR holds its voltage. A permanent-magnet machine does not: use a battery as the regulator, or a controller. A machine with field coils: adjust the field with a rheostat.

### 14.2 Frequency and governing

Motors and some clocks expect 60 Hz. A small isolated system wanders (about 57 to 63 Hz, plus or minus 5%, calc O) as load changes. Most simple loads tolerate this; clocks and some motors do not. Induction motors run slower at lower frequency and draw extra current if the voltage is not lowered with it: keep volts and hertz moving together (calc O: 120 V at 60 Hz is 2 V per Hz). A hydro set or engine that slows under load drops both, which is a mild blessing.

**Governor.** A small hydro or engine needs a way to hold speed as load varies: a throttle governor, or a **ballast (dump) load** that absorbs extra power so the generator sees a constant total load.

### 14.3 The dump load

A wind or hydro generator must never run without a load. A diversion (dump) controller sends extra power to a dump load when the battery is full. **Size the dump load at or above the generator's maximum power**, so that if every user switches off, the generator still sees its full load. Mount it where heat is safe: an element in a tank of water is ideal.

**Match the element to the system voltage.** Power in a resistor is V squared over R. A household 120 V, 1500 W water-heater element has 9.6 ohm; on a 12 V system it dumps 15 W, on 24 V 60 W, on 48 V 240 W (calc L). 120 V elements are no use on 12 V. Options:

- 12 V loads: automotive headlight bulbs (55 W each; six give 330 W) or a 12 V heater element.
- Run the dump at 48 V with 120 V elements; two 9.6 ohm elements in parallel on 48 V give 480 W (calc L).
- For a 300 W machine on a 14.4 V battery the dump resistance is V squared over P = 0.69 ohm, drawing 20.8 A (calc L); use several elements in parallel, fused.
- **Check any dump load** by measuring its resistance and working out V squared over R before you rely on it. A dump load that is too weak is the same as none.

**Do not rely on a single part.** A dump controller can fail. For wind, add a manual way to stop the rotor (tail-furl rope or a brake) and keep a spare controller. A short-circuit brake (shorting the leads of a three-phase generator through a heavy switch) slows a turbine in an emergency; use it when practical and not at full power in a gale, and have someone experienced review the design [source flag]. Do not apply it to a machine whose short-circuit current exceeds the switch rating.

## 15. Running more than one machine

Do not connect two generators casually. They must match voltage, frequency and phase before the switch closes. A wrong connection causes violent mechanical shock. Prefer one machine at a time. Two battery-charging machines on one battery, each with its own diode and fuse, are fine; they do not need to match.

## 16. Procedure: from machine to a working supply

1. Write the load and the budget (ch 1; ch 4 section 14.1).
2. Measure the source: head and flow, or wind; compute power (section 10 or 11).
3. Choose the machine and test it (section 12).
4. Decide the gearing and make the drive (section 11.2), guard it.
5. Choose the voltage and the rectifier (section 13).
6. Fit fuses (ch 2), the dump load and controller (section 14).
7. Earth and bond the frame (ch 8).
8. Do the commissioning test (section 17).
9. Record the results and label the switches.

## 17. Commissioning and tests

1. Visual: guards fitted, wiring tight, no loose parts, direction of rotation correct.
2. Insulation: continuity and leakage to the frame by the ch 3 method.
3. With the output disconnected and the dump load fitted, spin slowly; check volts per rpm against the test of section 12.
4. Connect the battery through the fuse. Watch current and temperature.
5. Run for ten minutes at a light load; check bearings and winding by hand.
6. Run at working speed; record volts, amps, rpm, temperature each five minutes for an hour.
7. Loss-of-load test: with the dump load connected, open the battery switch and confirm the dump takes the power and the voltage stays safe. Do this at low speed first.
8. Overspeed check: confirm that the maximum speed of the prime mover gives a voltage below the rating of every part (section 2).
9. Write the date, voltages, speeds and fuse sizes on a label inside the box.

## 18. Failure modes and troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| No output | disconnected wire, bad diode, rpm too low | test; check cut-in speed |
| Output but battery not charging | voltage too low, reversed diode | measure at generator and battery |
| Overheating generator | overload, shorted coil | check currents; test coils |
| Strange noise | imbalance, bearing | stop and fix |
| Overspeeding | load disconnected | reconnect load; fit dump load |
| Winter freeze | ice in intake or pipe | insulate, drain down, heat trace |
| Voltage low under load | winding resistance, weak magnets, slow speed | measure sag; regear |
| Battery boils | regulator or controller failed | disconnect; check voltage |
| Alternator whine | worn bearing, loose belt | stop; replace |
| Belt slips | too loose or oily | tension, clean; do not over-tension |
| Rectifier hot | high current, poor heat sink | larger heat sink; check current |
| Frequency wanders | governor or dump too slow | adjust the ballast response |

Winding temperature can be estimated from resistance: a winding whose resistance has risen 18% over its cold value is about 46 C above its cold temperature (calc Q, with the copper coefficient of ch 2) [UNVERIFIED].

## 19. Maintenance

| Interval | Check |
|---|---|
| Daily or each run | noise, smell, temperature by hand, guards in place |
| Weekly | belts, bolts, brush wear (if any), battery voltage |
| Monthly | bearings, grease, insulation reading, dump load resistance |
| Each autumn | full inspection before ice; drain pipes; check the furl and brake |
| After a storm | wiring, fuses, controller, guy wires |
| Each spring | bearing replacement as needed; recalibrate meters |

## 20. Standard, resource-constrained and emergency variants

- **Standard:** a purpose-made alternator with AVR, a controller, a rated dump load, a rated rectifier, a tower.
- **Resource-constrained:** a salvaged PM motor or a home-wound axial-flux alternator, a bridge from a car alternator, headlight bulbs for the dump, wooden guards.
- **Emergency:** a car alternator and a belt, a battery and a fused wire. One person keeps the dump and the stop within reach.
- **Last resort:** a hand crank with a PM motor charges a small battery for signalling.

## 21. Quick-reference tables

Frequency f = p n / 60. Volts proportional to speed: V = k x rpm. Hydro P = 9.81 H Q eta (W, m, L/s). Wind P = 0.5 rho A v^3 Cp. Shaft power P = T x 2 pi n / 60. Belt ratio = driver diameter / driven diameter. Dump R = V^2 / P. Three-phase bridge Vdc = 2.34 V phase. Induction generator C = I_0 / (2 pi f V).

## 22. Figure list

1. Axial-flux alternator: side view and top view of 12 magnets and 9 coils, three phases.
2. Three-phase star winding and six-diode bridge with heat sink.
3. Test arrangement: drill, tachometer, meter, machine.
4. Head and flow measurement: hose level, bucket and timer.
5. Two-stage belt drive from a wheel, with guards.
6. Dump load in a water tank, with controller, battery and fuse.
7. Voltage against speed, with cut-in speed and the overspeed line.
8. Wiring of a car alternator with regulator, field switch and fuse.

## 23. Resource use and environmental limits

Copper and magnets are scarce; take care to fill coil space. Streams: leave enough flow for downstream users and fish. Engine fuel is finite. Noise and ice throw affect neighbours; site machines away from paths.

## 24. Verification notes

**Sources folded in:** library Vol 5 ch 3 sections 7 (engine generators), 8.1 to 8.4 and 8.6 (hydro estimate, wind points, salvaged machines, dump loads, troubleshooting) and the pass 4 corrections to the dump-load and turn-scaling text; library Vol 9 ch 3 sections 2.6 and 2.7 (frequency, governing, parallel running, single or three phase); `development/A05/...` generator-match and dump-load arithmetic as carried in the library source; `development/WATER-ENGINEERING-001.md` items 070 and 071; `development/MECHANICS-002.md` items 061 and 066. The winding method from library Vol 5 ch 3 section 8.5 is left to ch 5.

**Safety-critical items for the verifier, first:**

1. Section 14.3: dump-load sizing (at least full generator output) and the short-circuit brake are from the source and need a practical review; short-circuit current of a three-phase machine can exceed a switch rating.
2. Section 9.1: the induction-generator capacitor formula, the capacitor voltage margin and the speed margin are my statement of the textbook rule and not read in a source this run. Mains-voltage work.
3. Section 13: the three-phase bridge formula (2.34 x phase voltage) is the standard textbook figure, not checked in a source; diode drop 0.7 V and the Schottky remark.
4. Section 8: car alternator current and speed figures; field supply details.
5. Section 11.1: air density, Cp of 0.3, and the Alberta wind figures; the tower height rule; 9 m and 150 m values.
6. Section 10.1: the efficiency of 0.5 to 0.6 for small hydro; frost depth.
7. Section 11.2: 5% loss per belt stage; 50 to 75% load for engine sets.
8. Section 9.3: gasoline shelf life (3 to 12 months), CO distance of 6 m, cold-start advice, all from the source.
9. Section 12 and 18: 5% agreement between phases and the resistance-rise temperature estimate.
10. Section 5: 4.44 f N flux formula (standard, not read this run). Flux figure in the example is illustrative, not from a machine.

**Not done:** specialist review; a second person's re-run of the script; building and testing any alternator; a reader walk-through; checking the cross-references to ch 5 and ch 7 once those chapters exist.
