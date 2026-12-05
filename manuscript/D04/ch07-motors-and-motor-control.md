# D04 Chapter 7: Motors and motor control

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05 by task T5. Not reviewed by an electrician, an electrical engineer or a motor-repair specialist. Not field tested; no motor in this chapter was started, rewound or run in the writing run. Numbers marked `[UNVERIFIED]` were not checked against a source; see section 23. Every worked number in sections 5 to 16 was computed by `manuscript/D04/calc/ch07_calc.py`; its output is `ch07_calc.out.txt` beside it, and "calc A" to "calc N" name its blocks.

How other volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed manuscript plans; A04, A06, A08 and D05 by volume only. Chapters of this volume are "ch 1", "ch 2" and so on.

Region: the source text was written for central Alberta. Place-dependent points are 60 Hz supply, 120 and 240 V single-phase (three-phase at 208, 240 or 600 V is common in old farm and industrial salvage [UNVERIFIED]), cold starts (stiff grease and oil, high start current) and frozen belts and shafts. Formulas are given in terms of f, so they work at 50 Hz too.

## Purpose and when to use this chapter

Use this chapter when you must **choose, start, control, protect, couple, repair or rewind an electric motor** for a pump, saw, mill, fan or workshop machine, from salvage or from stores. A05 ch 4 builds the lineshafts and belts the motor drives; ch 6 (this volume) covers the motor run backwards as a generator; ch 8 covers the line that feeds it. This chapter is the design and repair level in between.

It does these jobs:

1. Choose among the motor types you will find (section 5).
2. Read a nameplate, and re-derive what is missing (section 6).
3. Test an unknown motor and decide whether it is fit to run (sections 7 and 16).
4. Start it without wrecking the supply (section 8) and run a three-phase motor from single-phase (section 9).
5. Control speed and direction (sections 10 and 11).
6. Protect it against overload, stall and single-phasing (section 12).
7. Couple it to its load (section 13), rewind it (section 14) and care for bearings and brushes (section 15).

## 1. Do this first: the motor card

Copy and pin at every motor.

```
MOTOR CARD                                place ________  date ______
 1  A MOTOR STARTS BY ITSELF. Isolate, lock and tag before
    touching the motor, the drive or the load (ch 1 s.7).
    A stopped motor can restart when power returns.
 2  GUARD EVERY BELT, PULLEY, COUPLING AND SHAFT END. No loose
    clothing, hair or jewellery. Stop and lock to adjust.
 3  NEVER LET A MOTOR STALL ON POWER. A locked motor burns its
    winding in seconds. Fit overload trip; switch off at a jam.
 4  CAPACITORS HOLD CHARGE after switch-off (ch 1 s.15). Discharge
    through a resistor before touching.
 5  DO NOT RUN A THREE-PHASE MOTOR ON TWO PHASES: it overheats
    quickly. A blown fuse in one leg must stop the machine.
 6  MAINS VOLTAGE (120 V and above): trained person, second
    checker, proven isolation. Above 50 V a.c. / 120 V d.c. as in ch 1.
 7  BACK-FEED: a motor on a spinning load (fan, flywheel, wheel)
    can generate. An alternate source must not feed the line (ch 8).
 8  FIRST START of a repaired or salvaged motor: through a fuse
    and a lamp limiter or at reduced voltage; stand to the side.
 9  FIRE AND HEAT: a hot frame, a smell or smoke means stop.
10  EMERGENCY STOP within reach of the operator: ________________
```

**If you do only three things:** lock out before touching anything; guard every moving part; and fit an overload device that opens at a stall, because a stalled motor can destroy itself in seconds (calc G).

## 2. Safety warnings (read twice)

1. **A motor can start unexpectedly.** Control power returning after a cut, a thermal trip resetting itself, or a float switch closing can restart a machine while someone's hand is in it. Use a contactor with hold-in (section 12.3) so power return does not restart; lock out for any work.
2. **Rotating parts.** Belts and shafts take clothing and hair; pulleys can fracture; a flywheel stores energy. Guard them (A05 ch 4 for lineshaft guarding), and stop and lock before you reach in. Do not clear a jam while it is live.
3. **Stall burns the winding.** At the locked-rotor current of 5 to 7 times full-load [UNVERIFIED] a typical small winding gains 4 to 10 K every second (calc G). A 30 A locked current in 0.8 kg of copper reaches 100 K rise in about 10 to 30 s. A fuse alone does not protect: it must ride out the start, so it is too slow for a stall (section 12).
4. **Electric shock.** A motor frame and case must be earthed (ch 8 section 12); a motor in a damp barn, a pump pit or a stream house is a shock hazard if its insulation fails. Test insulation (section 7) and use a ground-fault breaker where available (A05 ch 9).
5. **Capacitors.** Start and run capacitors hold charge; a 100 uF capacitor on a 230 V supply stores about 5.3 J (calc M), enough to hurt and to weld a screwdriver. Discharge through a resistor of about 1 kilohm. Fit a bleeder resistor for any run capacitor you add (100 kilohm gives 10 s per time constant and 50 s for five, calc M).
6. **Voltage and phase.** A three-phase motor on a single-phase supply will not start by itself; running on two phases it overheats. A wrong supply voltage (240 V motor on 600 V) destroys it.
7. **Dust and gas.** A motor spark can ignite grain dust, flour, coal dust, solvents or biogas (A05 ch 8). Use totally enclosed motors in dusty or gassy rooms and keep sources of ignition out. Brushes spark; induction motors do not.
8. **Burns.** A motor frame at 80 degrees C or more burns the skin; allow cooling.
9. **Generators.** A small generator on a heavy starting load can stall and race; size generators for the start (section 8, calc E; ch 6 section 15).
10. **Mains voltage and above 50 V a.c.** Trained person, second checker, proven isolation.

## 3. Prerequisites and cross-references

You need ch 1 (power, three-phase, power factor, lock-and-tag), ch 2 (wire size and fuses; section 12.4 on fault current), ch 3 (meter, clamp ammeter, insulation tester, frequency strobe) and ch 5 (winding method, magnet wire, jig, varnishing, resistance temperature method). Ch 6 gives the induction machine as a generator and the shaft and belt arithmetic (section 11.2 there); this chapter reuses the belt formulas and adds the motor side.

Other volumes: A05 ch 4 (shafts, bearings, belts, guarding and lockout of driven machines), A05 ch 9 and A09 ch 8 (supply and microgrid; the village load rules), D05 (bearings, fits, shaft alignment and winding machines), A09 ch 7 (lathes and machine tools), A07 ch 6 (energy and power), A08 (who may switch, isolate and start), C03 and C04 (grid disruption).

Used by: ch 8 (motor loads and starting currents on the line), ch 9 (pumps and fans as loads), ch 12 (commissioning and fault tables).

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute or how to make it |
|---|---|---|
| Clamp ammeter, meter | ch 3 | divider method and series ammeter shunts (ch 3 sections 7 and 9) |
| Insulation tester | 500 V tester | ch 3 section 12 48 V tester (lower voltage; weaker evidence) |
| Lamp limiter | lamp in series | 100 W lamp rated for the supply voltage, with fuse |
| Tachometer | optical | count revolutions with a mark in 10 s; strobe disc (ch 3 section 13) |
| Contactor and overload | motor starter | salvaged relays and a thermal release (section 12.3) |
| Fuses | time-delay (slow-blow) | ch 2 hand-made fuses, tested; breakers |
| Starter capacitors | motor-run and motor-start rated | salvaged from a washing machine or fan; do not use a general electrolytic as a run capacitor |
| Belts, pulleys | V-belts, flat belts | rope, leather, salvaged fan belt (A05 ch 4); D05 pulleys |
| Bearings and grease | sealed ball bearings | plain bearings with oil, bushing from brass (D05, A05 ch 4) |
| Carbon brushes | matched grade | cut from a worn brush of the same type; pencil carbon in an emergency (poor) |
| Winding materials | ch 5 | magnet wire, slot paper, varnish (ch 5 sections 7, 8, 12) |
| Guards | mesh, board | wire fence, plywood box |
| Lock and tag | ch 1 | a padlock and a card |

## 5. Choosing a motor

**What you will find.**

| Type | Where | Strengths | Cautions |
|---|---|---|---|
| Single-phase induction, capacitor-start or capacitor-run | pumps, compressors, fans, washing machines, workshop machines | rugged, no brushes, steady speed | start current; weak starting torque in run-capacitor types; a failed capacitor or centrifugal switch stops it |
| Three-phase induction | farm and industrial salvage | best power per kilogram, simple, robust | needs three-phase or a capacitor circuit (section 9); high start current |
| Universal (series-wound) | drills, vacuum cleaners, mixers | high speed, a.c. or d.c., high starting torque | brushes wear; races if unloaded; noisy |
| Permanent-magnet d.c. | treadmills, scooters, wheelchairs, e-bikes, car wipers | simple speed control by voltage, runs from a battery | brushes; low stall protection; large stall current |
| Shunt, series and compound d.c. | industrial and old vehicles | wide control | series motors race without load; brushes and commutator |
| Synchronous, stepper, brushless | modern salvage | | not covered; need electronics (ch 11) |

**Which one.**
- A pump or fan on mains or a generator: a capacitor-run or capacitor-start single-phase induction motor.
- A workshop machine with a line of three-phase supply: three-phase induction.
- A workshop machine on single-phase only: use a single-phase induction motor; use a three-phase motor on single-phase only with the capacitor method of section 9 and a derate.
- A battery-driven pump, winch or fan: a permanent-magnet d.c. motor with PWM or voltage control (section 10).
- A drill or portable tool: universal.

**Motor power and the load.** Know the load's shaft power and speed. Torque T = 9.549 P / n (N m, W, rpm): a 2.2 kW motor at 1,725 rpm gives 12.2 N m, and a 0.75 kW motor 4.2 N m (calc B). Start torque, not run power, decides whether a loaded pump or saw gets up to speed.

## 6. Reading and re-deriving a nameplate

A nameplate gives, if you are lucky: rated power (kW or hp, 1 hp = 745.7 W), voltage, current, frequency, speed, number of phases, power factor or code letter, insulation class, frame size, duty and service factor.

**Speed and poles (calc A).** An induction motor's field turns at n_s = 120 f / P rpm (P poles): 3,600 for 2 poles, 1,800 for 4, 1,200 for 6, 900 for 8 at 60 Hz. The rotor lags by the slip: 1,725 rpm on a 4-pole is a slip of 4.2 per cent; 3,450 on a 2-pole is 4.2 per cent; 1,140 on a 6-pole is 5.0 per cent. **The nameplate speed is just under the next synchronous speed above it**, so it tells you the pole count. A motor of 1,140 to 1,200 rpm is 6-pole at 60 Hz.

**Full-load current when it is missing (calc B).** Three-phase: I = P / (sqrt(3) V eta pf). Single-phase: I = P / (V eta pf). With efficiency eta and power factor pf of about 0.8 [UNVERIFIED planning figures]:

| Motor | I full-load |
|---|---|
| 2.2 kW, 3-phase, 230 V | 7.9 A |
| 2.2 kW, 3-phase, 600 V | 3.0 A |
| 1.5 kW, 1-phase, 240 V | 10.0 A |
| 0.75 kW, 1-phase, 240 V | 5.3 A |
| 0.37 kW, 1-phase, 120 V | 6.8 A |
| 1 hp, 1-phase, 120 V | 11.8 A |

Check with a clamp meter at no load and then loaded. If the measured full-load current is much higher than the nameplate, the motor is overloaded, on low voltage, or the nameplate does not belong to it.

**No nameplate.** Measure the frame (length, bore, stack), count slots and poles from the winding (section 14), measure the resistance of each winding and find the speed (strobe, section 7). Rate it conservatively: by frame size a motor of 100 mm stack in a 100 mm frame may be about 0.5 to 1 kW [UNVERIFIED]; derate when in doubt and check temperature rise (section 16).

**Multi-voltage motors.** A three-phase motor with six leads can run on two voltages: the lower with windings in parallel or delta, the higher in series or star. A star-delta motor switched from delta to star in start runs at 57.7 per cent of rated phase voltage (section 8). A dual-voltage single-phase motor (115/230 V) has two main windings in parallel or series. **Connect only as the nameplate or the lead markings say.**

## 7. Testing an unknown motor before it runs

Dead tests first (all with power disconnected, locked out and proved dead):

1. **Look.** Rotate by hand: it should turn freely and smoothly, with no scrape and no knock. Look for rust, insect nests, broken fins, cracked end shields and burned smell. Lift the shaft against the bearings and feel play (more than a hair's breadth in a small motor is wear; bearings: section 15).
2. **Continuity and resistance** of each winding. A three-phase motor's three phase resistances should agree within 5 per cent (calc K: 3.20, 3.28 and 3.35 ohm differ by 4.6 per cent, acceptable) [UNVERIFIED margin]; one winding different means a short, a break or a bad join. A single-phase motor has a main winding of low resistance and a start winding of higher resistance (ohm or tens of ohm); a centrifugal switch must close at rest.
3. **Insulation to frame.** Use the tester of ch 3 section 12. Rule of thumb: 1 megohm per kilovolt plus 1 megohm, so about 1.2 megohm at 230 V and 1.6 at 600 V [UNVERIFIED]; older practice calls for more. Use a 500 V tester only on motors rated above 100 V and disconnect any electronics and capacitors first. A reading that rises while you hold the test is damp insulation; a reading that falls is wet or failing.
4. **Capacitors.** Discharge, then measure with a capacitance meter, or check for bulge, leaks and short or open with a meter (ch 10). A failed capacitor is the commonest reason for a single-phase motor that hums and will not start.
5. **Direction of the centrifugal switch and start winding** on single-phase machines: at rest the switch should be closed; spin the rotor and the contacts open.

Live tests, only after the dead tests pass (section 16 gives the full sequence): through fuse and lamp limiter, then full voltage with no load, measure no-load current (30 to 60 per cent of full-load for small motors, [UNVERIFIED], calc N: 2.2 to 4.4 A for a 7.4 A motor), listen and look.

**Speed measurement.** A strobe disc (ch 3 section 13) shows the speed; the speed at no load is just under synchronous. A noticeably low speed on a nameplate 4-pole motor (for example 1,500 rpm at no load) means wrong frequency, low voltage, a shorted winding or a miswired motor.

## 8. Starting

**Why it matters.** At the instant of starting, an induction motor draws a locked-rotor current of several times its full-load current: planning figure 5 to 7 times for direct on line [UNVERIFIED]; the library source gives 3 to 6 times for a second or two. For the 2.2 kW, 230 V motor (7.9 A full-load): 24 A at 3 times, 40 A at 5, 48 A at 6 and 55 A at 7 (calc C).

**Effect on the supply.**
- A line has resistance (ch 2). A 30 m loop of AWG 12 has 0.313 ohm; at 30 A start the drop is 9.4 V (4.1 per cent of 230 V), and at 44 A 13.8 V (6 per cent). A 100 m loop of AWG 12 has 1.04 ohm; the drop at 30 A is 31 V (14 per cent) and at 44 A 46 V (20 per cent) (calc D).
- Starting torque falls as the square of the voltage: a 15 per cent dip leaves 72 per cent of starting torque (calc D). A motor on a long, thin line may not start.
- The same dip dims lights and can drop out contactors and relays (an a.c. contactor may chatter at 85 per cent voltage), so the motor may start, trip and restart.

**Generator size (calc E).** A 1.5 kW single-phase motor on 240 V draws 10 A full-load and about 60 A (14.4 kVA) at start. A 3 kW generator is rated 12.5 A at 240 V, so the start is 4.8 times its rating. A rule of thumb (not from a source) is a generator of at least 3 times the motor kW for direct starting, so 4.5 kVA here [UNVERIFIED]. If you have only a small generator, use reduced-voltage starting, start the motor with no load (belt off, valve open) and stop every other load first.

**Reduced-voltage starting (calc C).** Reducing the voltage at the motor reduces start current, and reduces start torque by the square.

| Method | Motor voltage | Starting torque | Line current at start |
|---|---|---|---|
| Direct on line | 1.00 | 1.00 | 1.00 |
| Star-delta (delta-rated motor, six leads) | 0.58 | 0.33 | 0.33 |
| Autotransformer, 80 per cent tap | 0.80 | 0.64 | 0.64 |
| Autotransformer, 65 per cent tap | 0.65 | 0.42 | 0.42 |
| Autotransformer, 50 per cent tap | 0.50 | 0.25 | 0.25 |
| Series resistor or reactor | v | v squared | v |

A starter that cuts the current to a third also cuts the torque to a third, so the load must be light at start (a fan or pump with a closed valve, a saw with the belt slack). **Method.** Star-delta: wire the motor's six leads through a contactor set so that the windings are in star for a few seconds (until the speed is nearly full) and then in delta; the changeover must have a short break and an interlock so that star and delta contactors can never be closed together (a short-circuit). The motor must be wound for delta at the supply voltage. Autotransformer: a tapped autotransformer (ch 5 section 11.5) feeds the motor through the tap, then a second contactor bypasses it.

**Series resistance (calc C).** To cut a 48 A start to 25 A on a 230 V line a resistance of about 2.5 ohm per phase is added (arithmetic sum; the true value is a vector sum, so test). It dissipates heat only while starting; use a coil of nichrome or a water-cooled resistor; short it out as soon as the motor is up to speed.

**Single-phase motors.** A capacitor-start motor has a start winding and capacitor, switched out by a centrifugal switch near 75 per cent of speed [UNVERIFIED]. If the motor hums and does not turn, check the capacitor, the switch contacts (clean them, check they close at rest), the start-winding resistance and the bearings. A motor that starts only when spun by hand has an open start winding or a failed capacitor. A motor that runs but cannot start a load needs a bigger start capacitor or a higher-torque design.

**Soft start from stored energy.** Never start a belt-driven machine with the belt loaded: use a slack belt, a clutch or a tensioning idler (A05 ch 4).

## 9. Three-phase motor on a single-phase supply

A three-phase induction motor can be run from single-phase mains with a capacitor, derated, which is a recognised workshop practice. It is more complicated than a single-phase motor and should be used only if no single-phase motor is available.

1. **Wiring.** Connect the motor windings in the configuration for the supply voltage (delta on the lower voltage). Connect two of the three terminals to the single-phase supply; connect a run capacitor from the third terminal to one of the supply lines. That produces a rough three-phase field. (A wiring diagram is in the figure list.)
2. **Capacitor size.** A rule of thumb is 50 to 70 uF per kW at 230 V (110 to 154 uF for the 2.2 kW motor) [UNVERIFIED, from general practice, not read in a source this run]. Start low and increase while measuring the three winding currents with a clamp ammeter; the best value makes the three currents most nearly equal at the load you run. **Test; do not trust the rule.** Use motor-run (a.c.) rated capacitors, not general electrolytics, with a voltage rating of at least 1.2 times the peak (390 V peak for 230 V rms, so at least 400 V a.c. rated, calc M) [UNVERIFIED margin]. A bleeder resistor (100 kilohm, 10 s time constant) must be fitted.
3. **Starting.** The run capacitor alone gives very low starting torque; add a start capacitor (about 2 to 3 times the run value, switched out by a relay or switch after 1 to 3 s) [UNVERIFIED] when the load needs it. Start unloaded if you can.
4. **Output.** The available output is about 70 to 80 per cent of the three-phase rating (1.5 to 1.8 kW for the 2.2 kW motor) [UNVERIFIED]. Do not exceed the lowest of the three winding currents' nameplate.
5. **Protection.** A thermal overload that senses the current in the winding connected to the capacitor, and a contactor with hold-in. The reverse of the direction is done by swapping the capacitor to the other supply line.
6. **Phase converters** with rotating machines, or electronic drives that make three-phase from single-phase, exist in salvage; an electronic drive needs the circuits of ch 11 and ch 9 and is beyond this chapter's tests.

## 10. Speed control

**d.c. permanent-magnet motor (calc H).** n = (V - I R_a) / k_e. With a nameplate of 12 V, 5 A, R_a 0.4 ohm and 1,500 rpm: k_e is 6.67 mV per rpm. No-load speed at 12 V is about 1,770 rpm (at 0.5 A). Speed at 9 V is 1,050 rpm at 5 A and 1,290 rpm at 1 A; at 6 V 600 and 840; at 3 V 150 and 390. Speed falls as the load rises (the I R_a term), so voltage control gives poor speed regulation at low voltage; the motor "stalls" below a threshold voltage.

**PWM (pulse-width modulation).** Switch the supply on and off many times a second; the average voltage is the duty cycle times the supply. Half duty at 12 V with 5 A gives about 600 rpm for the same motor (calc H). A transistor or MOSFET switch with a flyback diode across the motor (ch 11) works; fit a fuse for the stall current: 12 V / 0.4 ohm = 30 A (calc H). Without a current limit the supply, the wiring and the switch must stand 30 A.

**Series resistor.** A power resistor in series reduces voltage and wastes the difference as heat; acceptable for short use at low power.

**Induction motors (calc H).** Speed is set by frequency: the constant volts-per-hertz rule (ch 5 section 11.3) keeps the flux right. For a 230 V, 60 Hz motor, 3.83 V per Hz: at 30 Hz use about 115 V; at 50 Hz 192 V; at 45 Hz 172 V. At 45 Hz a 4-pole motor runs at about 1,350 rpm synchronous and at 30 Hz at 900 rpm. Below about half speed the self-cooling fan moves less air [UNVERIFIED]; derate or force-cool. Variable-frequency drives are electronic (ch 11 gives the principles; a salvaged drive may be usable but must be tested; the output is a switched waveform that stresses old windings). An older practice is changing speed by pulley steps (section 13) or by a pole-changing winding.

**Universal motor.** Speed is roughly proportional to voltage on a light load; a phase-controlled dimmer or a series resistor lowers the speed but the speed then depends strongly on the load. Never run a universal motor with no load at full voltage: it can race to destruction.

**Single-phase capacitor motors.** A series dimmer can slow a fan motor; it does so by lowering the voltage and increasing slip, with heating at low settings; do not use it on a pump or a compressor.

**Stepping by pulley.** For most community loads, **a belt and a stepped pulley is the simplest, most robust speed control** (section 13).

## 11. Reversing

- **Three-phase induction:** swap any two supply leads. Check rotation with the motor uncoupled before connecting the load: some loads (fans, pumps, saws) work or fail depending on the direction.
- **Capacitor-start single-phase:** swap the two leads of the start winding (not the supply), or use the terminals marked on the plate.
- **Permanent-magnet d.c.:** swap the supply leads; use a reversing switch of a rating above the stall current (for the motor of calc H, above 30 A).
- **Universal:** swap the field leads relative to the armature.
- **Reversing in motion ("plugging")** stresses the motor and the line; stop before reversing.

An interlock must make it impossible for the forward and reverse contactors to close together (a short-circuit across the lines): a mechanical link between the contactors, or each coil's circuit through the other's normally-closed contact.

## 12. Protection and control circuits

### 12.1 Protect against three things

1. **Short circuit** (fault): a fuse or breaker that clears the fault quickly.
2. **Overload and stall:** a thermal or current-sensing device that opens in seconds at several times full-load current and in minutes at a modest overload.
3. **Single-phasing and under-voltage:** a three-phase motor on two phases overheats; a low supply voltage reduces torque and raises current.

### 12.2 Arithmetic (calc F, planning figures [UNVERIFIED])

For a 2.2 kW three-phase, 230 V motor (7.9 A full-load):

| Device | Setting |
|---|---|
| Overload device | 1.0 to 1.15 times full-load: 7.9 to 9.1 A |
| Conductor | at least 1.25 times full-load: 9.9 A |
| Time-delay fuse | about 1.75 times: 13.9 A |
| Plain fuse | not under about 3 times: 23.8 A |

The same rules for the 1.5 kW single-phase motor (10.0 A): trip 10.0 to 11.5 A, conductor 12.5 A, time-delay fuse 17.5 A, plain fuse 30 A; and for the 0.37 kW, 120 V motor (6.8 A): 6.8 to 7.8 A, 8.5 A, 11.9 A, 20.3 A. **Do not set the fuse above the wire's limit (ch 2 section 7).** The overload device carries the current the motor can bear for hours; the fuse need only ride out the start and clear a fault. Percentages quoted are planning figures, not code; they are not checked against any electrical code and need review before use.

### 12.3 The start-stop circuit

A contactor (heavy relay) switches the motor; a control circuit at 12 to 24 V d.c. (or 120 V a.c. with guarding) operates its coil. The ladder, from the library's relay-logic chapter:

```
  + rail ---[E-stop NC]---[STOP NC]---+--[START NO]--+---[O/L NC]---( K coil )--- - rail
                                      |              |
                                      +--[K NO hold-in]
```

Press START: the coil K pulls in; its own normally-open contact holds it in parallel with START. STOP, the emergency stop or an overload contact opens the series path and K drops out and stays out. A wire break anywhere stops the motor (fail-safe). After a power cut the motor does not restart (no-volt release). The overload device is a thermal release (a bimetal or a small heater element in the motor current) with a normally-closed contact in the coil circuit.

### 12.4 Thermal protection and stall

A thermal release (heater and bimetal) warms with the motor current and opens in time that falls with the current. Set it to the motor's full-load current (section 12.2) and test by clamping the current with a variac or load. A thermal switch inside a winding is best; a motor with a built-in thermal cut-out must have it wired to the stop circuit. A stall detection can be as simple as a current relay that opens when the current exceeds 2 to 3 times full-load for more than a few seconds [UNVERIFIED]. Calc G shows why: 100 K rise in 10 to 29 s at locked current.

### 12.5 Single-phasing and under-voltage

Use three overload elements, one per phase, or a phase-failure relay. If none is available, use a three-pole contactor and fuse each leg with a link that cuts the contactor coil on a blown fuse. Under-voltage release (the hold-in circuit does this) protects a motor when the voltage falls below about 80 per cent [UNVERIFIED].

## 13. Coupling the motor to its load

**Belt and pulley (calc I).** Driven speed n2 = n1 D1 / D2. With a 1,725 rpm motor and a 100 mm pulley driving a 300 mm pulley, the driven speed is 575 rpm; with a 150 mm pulley, 1,150 rpm. Belt speed v = pi D n: 9.0 m/s on the 100 mm pulley. The pull difference between the tight and slack sides is F = P / v: 244 N for a 2.2 kW motor at 9.0 m/s; at 345 rpm from an 80 mm to a 400 mm pulley the belt speed is 7.2 m/s and the pull 304 N. Torque rises by the ratio, less about 5 per cent per stage (ch 6 section 11.2): a 2.2 kW motor's 12.2 N m becomes about 34.7 N m at a 3:1 reduction. The wrap on the small pulley with a 100 mm pulley, a 300 mm pulley and 300 mm centres is 141 degrees; V-belts want over 120 degrees (A05 ch 4 for the rules).

- **Alignment.** Pulleys in the same plane and shafts parallel; a ruler or a string across both faces.
- **Tension.** Enough to prevent slip; too tight overloads bearings. A belt that squeals under load is slipping; do not apply belt dressing to a V-belt [UNVERIFIED].
- **Guards.** A mesh or board guard over every belt run and the pulley faces; the guard must be fixed so that removal needs a tool.
- **Flat belts and clutches.** A slack belt with a tightener acts as a clutch and lets a motor start unloaded (A05 ch 4).

**Direct coupling.** Align shafts with a straight edge and feeler gauges (D05); a flexible coupling takes small errors. Keep the load's own bearings out of the motor's thrust.

**Shaft key and set-screws.** Use a key; a set-screw alone loosens. Check for end play.

**Start under load.** If the machine's load cannot be removed at start (a compressor, a loaded conveyor), size the motor for the start torque (section 8) or use an unloader.

## 14. Rewinding a burnt motor

Use this when a motor's winding has failed (open, shorted or burnt) and the rest of the motor is sound. Rewinding is a long job; a salvaged replacement motor is usually quicker. The method is the library's, expanded.

### 14.1 Before stripping

1. **Record everything** before touching the winding: number of slots, number of poles, the coil span (slots spanned), turns per coil, wire gauge, coil groups, connections and the direction of each coil (photograph, sketch, count). This record is the pattern. A winding that was burnt black may have lost its legibility; record from the cleanest part, and count turns on the first coil you remove.
2. **Count and calculate (calc J).** A 24-slot, 4-pole, three-phase stator has 24 / (4 x 3) = 2 slots per pole per phase and a pole pitch of 6 slots; a double-layer winding has 24 coils (one per slot), a single-layer winding 12. A coil might span slots 1 to 6 (five slots) in a chorded winding. These are layouts, not rules; follow the old winding.
3. **Diagnose the failure.** If the winding is burnt over its whole length the motor was overloaded, stalled or single-phased; correct that before rewinding or the new winding will burn too.

### 14.2 Stripping and preparing

1. Free the varnish: warm the stator (not above about 200 degrees C [UNVERIFIED], never with open flame near varnish vapours), or soak in solvent outdoors (A09 ch 6, D02 for the chemicals).
2. Cut one side of each coil, drive out the wedges and pull the coils, keeping one coil intact as a pattern. Save the slot insulation as a pattern.
3. Clean the slots; repair the laminations (a burr or a bent tooth cuts the new insulation).
4. Fit new slot liners (varnished paper, film) extending beyond the slot ends, and wedges.

### 14.3 Winding and connecting

1. Wind coils on a former or a jig the size of the original (ch 5 section 8). Same turns and gauge; **count twice**. A coil with one wrong turn gives an unbalanced motor.
2. **Slot fill.** Round wire fills 40 to 50 per cent of the slot area after insulation [UNVERIFIED]: for a 60 mm squared slot, 24 to 30 mm squared of copper (calc J). 40 turns of 0.8 mm wire is 20.1 mm squared, 34 per cent; 40 turns of 0.9 mm is 25.4 mm squared, 42 per cent; 60 turns of 0.8 mm is 30.2 mm squared, 50 per cent: just feasible, but enamel and insulation make it tighter than it looks. If the coils do not fit, the wire is too thick or there are too many turns.
3. Insert each coil without scraping enamel; wedge the slot; insulate between phases at the end-windings (phase paper).
4. **Connect** as recorded: same polarity pattern (adjacent coil groups alternate polarity), then bring out the leads, sleeve and solder the joins and tie the end-windings (ch 5 section 7).
5. For a three-phase motor, check that the three phases are alike: equal resistance (within 5 per cent), correct polarity (a reversed coil group makes the motor hum and overheat), and no short between phases.

### 14.4 Changing voltage or phase

On the same core and the same power, turns scale with voltage and copper area with 1 over voltage (calc J):

| Change | Turns | Wire area | Round-wire diameter |
|---|---|---|---|
| 230 V to 115 V | x 0.50 | x 2.00 | x 1.41 |
| 115 V to 230 V | x 2.00 | x 0.50 | x 0.71 |
| 600 V to 230 V | x 0.38 | x 2.61 | x 1.62 |

Example: 120 turns of 0.8 mm wire (about AWG 20) for half the voltage is 60 turns of 1.01 mm squared (1.13 mm diameter) or two 0.8 mm strands in parallel; check the slot. Changing the speed (number of poles) is a redesign of the winding and is outside this chapter's confidence; copy the existing winding.

### 14.5 Varnish, bake and test

Dip in varnish, drain, bake at 60 to 80 degrees C (the library figure) for hours and dip again (ch 5 section 12.5). Test: resistance of each phase and balance, insulation to frame (1 megohm per kV plus 1 megohm [UNVERIFIED]), turn the rotor by hand, then the live test of section 16 at reduced voltage first.

### 14.6 Rotor faults

A squirrel-cage rotor with cracked bars or end rings runs slow, hunts, heats and draws a high current; it cannot be rewound in a village shop. Look for black burn marks between bars, or a growl that varies. Replace the rotor or the motor.

## 15. Bearings, brushes and commutators

**Bearings (D05, A05 ch 4).** Rolling bearings fail from lack of grease, dirt, water, misalignment and overloaded belts. Signs: noise (rumble, squeal), heat, play. Repack with the right grease (not too much; a full cavity overheats), replace seals, and protect from dust. In the cold a bearing's grease stiffens; a motor's starting torque and starting current rise in winter. A shielded or sealed bearing should be replaced, not repacked. **Plain bearings** (bronze bushings with oil or grease cups) tolerate coarse conditions: oil them on a schedule; scored shafts need dressing or a sleeve (D05).

**Brushes (universal and d.c. motors) (calc L).**
- Carbon brushes carry about 10 A per cm squared of contact [UNVERIFIED rule]. A 20 A motor needs about 2 cm squared; a 6 x 10 mm brush is 0.6 cm squared, so several brushes in parallel, or larger brushes.
- Spring pressure about 15 to 25 kPa [UNVERIFIED]; replace when about one third of the length remains (15 mm new, replace at about 5 mm [UNVERIFIED]).
- Fit the same grade: a harder or softer carbon changes wear and spark.
- Bed in a new brush by wrapping fine abrasive paper (not emery or carborundum cloth that sheds grit) round the commutator with the abrasive outward, and rotating by hand to match the brush face to the curve. Remove all dust.
- **Commutator.** A clean, dark brown (polished) track is normal. A burnt, black, grooved or high-bar commutator is dressed on a lathe at light cuts (D05) and the mica between bars is undercut to about 0.5 to 1.0 mm below the bars [UNVERIFIED]. Spark and ring-fire show faults: brushes off the neutral position, worn brushes, shorted armature coils, high mica.
- **Brush dust is conductive:** clean with a dry brush or air at low pressure, not a wet cloth, with the motor locked out.

## 16. Procedure: from a motor to a running machine

1. **Define the job:** the load's power and speed, the supply, the start conditions, the room (dust, damp, cold), and the controls required.
2. **Choose the motor** (section 5) and read or derive its nameplate (section 6).
3. **Dead tests** (section 7) and repair if needed (section 14, section 15).
4. **Mount** on a rigid base, align pulleys or coupling (section 13), fit the guard, earth the frame.
5. **Wire** to ch 2 standards: conductor at 1.25 times full-load or more and not above the fuse's limit; fuses and overload set (section 12.2); stop and emergency stop within reach.
6. **First live test, uncoupled:** lock out, connect through fuse and lamp limiter (a 100 W lamp passes at most 0.83 A at 120 V and 0.42 A at 240 V, calc N). The motor should hum and **turn, perhaps slowly, with the lamp glowing**; if the lamp is bright and the motor does not turn, switch off at once and look for a stall, a short or a failed start winding. If it turns, bypass the lamp (fuse still in circuit), stand to the side and run it for a minute.
7. **No-load measurements:** current in each phase, with a clamp meter (30 to 60 per cent of full load for a small motor [UNVERIFIED]; phases within 10 per cent), speed (just under synchronous), and direction.
8. **Check direction** and reverse if needed (section 11) with the load disconnected.
9. **Run half an hour at no load:** feel the frame, listen for bearings, smell. Measure the winding temperature by resistance (calc K: 3.20 ohm at 20 degrees C to 3.85 ohm hot is 72 degrees C; the hot-spot is 10 to 20 K higher [UNVERIFIED]; assume 105 degrees C as the limit for old paper and varnish windings [UNVERIFIED]).
10. **Couple the load** and bring it up with the load light, then to full; check current against the nameplate, temperature and vibration.
11. **Check the protection:** with the machine stopped and locked, test that the overload trip opens the control circuit; test the emergency stop; test that a power cut stops the motor and does not restart it.
12. **Record** in the electrician's log (ch 12): motor, nameplate, supply, settings, no-load and full-load current, temperature, date, tester.

## 17. Failure modes and troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Hums, does not start (single-phase) | failed start capacitor, open start winding, stuck centrifugal switch, seized bearing, load jammed | lock out; check capacitor, switch, winding, turn by hand |
| Hums, does not start (three-phase) | one phase missing, blown fuse, loose terminal, low voltage | measure each phase; fix; stop at once |
| Starts then trips | start current high, long thin line, fuse too small, overload set low, supply sags | check line drop (section 8), size, settings |
| Runs hot | overload, low voltage, blocked ventilation, bearing drag, shorted turns, two phases | clamp current; clear vents; resistance temperature |
| Slow, low torque | low voltage, wrong frequency, cracked rotor bars, shorted turns, belt slip | measure supply; check rotor |
| Noisy | bearings, loose fan, rotor rub, unbalanced load, single-phasing | stop; turn by hand; check |
| Smell of burning varnish at first run | normal for a freshly rewound motor for a few minutes | stop if it persists or smokes |
| Sparks at brushes | worn brushes, wrong grade, high mica, neutral position, overload | section 15 |
| Races without load (universal, series d.c.) | load removed | never run unloaded; fit a minimum load |
| Shock from the frame | winding to frame leak, missing earth | stop, lock out, insulation test; earth |
| Trips breaker on start only | breaker too fast; fault in winding | time-delay breaker; insulation test |
| One phase of three higher current | shorted turns, imbalance in supply | test winding; check supply balance |
| Vibration at speed | unbalanced pulley or rotor, bent shaft, loose mounting | balance; check D05 |
| Belt slips or squeals | tension low, oil or ice on belt, pulley worn | tension; clean; A05 ch 4 |

## 18. Maintenance

- **Daily (where the motor runs continuously):** look, listen, feel the frame with the back of the hand; check guards in place.
- **Monthly:** clean the vents; check belt tension and wear; grease plain bearings and lubrication points as the maker says; tighten terminals; clean brushes and commutator (lock out first).
- **Yearly:** insulation resistance (section 7) and winding resistance; compare with the first record; replace brushes; replace grease in rolling bearings; check the overload device by a primary-injection test (clamp current, variac).
- **After a flood, long idleness or a lightning strike:** dry the motor (section 7 test) and treat it as a new motor.
- **Spares:** a fuse set, start and run capacitors of each size in use, a set of brushes, a roll of belt, two bearings of each size, magnet wire and varnish (ch 5).
- **Records:** keep each motor's card (nameplate, settings, last test results) with the machine.

## 19. Standard, resource-constrained and emergency variants

- **Standard:** purpose-bought motors with starters, thermal overloads and phase-failure relays; insulation tested annually.
- **Resource-constrained:** salvaged single-phase motors with replaced capacitors, a lamp limiter at first start, hand-made contactors from relays, and a thermal release salvaged from a dead starter; a belt with a tightener as the clutch.
- **Emergency:** run a salvaged motor on a short, thick line from a generator sized for the start; cut every other load; run it unloaded first; stop it at once if it smells. **Do not** bypass the overload with a nail or an oversize fuse; that kills the motor and can start a fire.
- **Last resort:** a hand crank, a treadle or a foot-driven lathe (A09 ch 7) when electricity is not available.

## 20. Quick-reference tables

n_s = 120 f / P. Slip = (n_s - n) / n_s. T = 9.549 P / n. I = P / (sqrt(3) V eta pf) (three-phase). I = P / (V eta pf) (single-phase). Start current 5 to 7 times full-load [UNVERIFIED]. Star-delta start: current and torque one third. Autotransformer tap v: current and torque v squared. v/f constant for an induction motor. Driven speed n2 = n1 D1 / D2. Belt speed v = pi D n. Pull F = P / v. Turns scale with V, wire area with 1/V for a rewind. Temperature by resistance: T2 = (R2 / R1)(234.5 + T1) - 234.5.

| Rule | Value | Status |
|---|---|---|
| Overload device | 1.0 to 1.15 x full-load | UNVERIFIED |
| Conductor | at least 1.25 x full-load | UNVERIFIED |
| Time-delay fuse | about 1.75 x full-load | UNVERIFIED |
| Plain fuse | not under 3 x full-load | UNVERIFIED |
| Generator for a direct start | at least 3 x motor kW | UNVERIFIED |
| Run capacitor, 3-phase on 1-phase | 50 to 70 uF per kW at 230 V; test | UNVERIFIED |
| Output on single-phase | 70 to 80 per cent | UNVERIFIED |
| Insulation | 1 megohm per kV plus 1 megohm | UNVERIFIED |
| Phase resistance balance | within 5 per cent | UNVERIFIED |
| Brush current density | 10 A per cm squared | UNVERIFIED |
| Slot fill, round wire | 40 to 50 per cent | UNVERIFIED |
| Insulation limit, old windings | 105 degrees C | UNVERIFIED |

## 21. Figure list

1. Nameplate with the fields labelled: power, V, A, Hz, rpm, phases, class (section 6).
2. Speed against load for an induction motor, showing synchronous speed, slip and the stall point.
3. Start current against time for direct-on-line and star-delta starting (calc C).
4. Star-delta starter: six motor leads, three contactors, interlock.
5. Capacitor circuit for a three-phase motor on single-phase supply (section 9).
6. Start-stop-overload ladder with hold-in (section 12.3).
7. Belt and pulley drive with guard and the angle of wrap (section 13).
8. A 24-slot, 4-pole stator layout, coil span and groups (section 14.1).
9. Slot section: liner, wire, wedge and slot fill (section 14.3).
10. Brush, spring and commutator, with mica undercut (section 15).

## 22. Resource use and environmental limits

Motors are heavy copper and iron: repair before scrapping. A rewound motor keeps its iron and frame; save the old wire after testing it. Varnish solvents, burnt insulation and lead solder need care (D02). A motor that runs lightly loaded wastes power in its no-load losses (30 to 60 per cent of full-load current at a poor power factor): size motors to the job and switch off what is idle. Cold bearings need warm-up; a motor in an unheated shed in January deserves a little patience and a lighter oil.

## 23. Verification notes

**Sources folded in:** library Vol 5 ch 3 section 8.5.1 (rewinding or repairing a motor: record turns, strip, insulate slots, wind, connect, varnish and bake, test at reduced voltage; common mistakes), library Vol 9 ch 3 section 2.7 (single versus three phase) and the load notes (motors draw 3 to 6 times running current; keep volts and hertz moving together), the library's relay-logic motor-control ladder (pass 2 addendum), `development/MECHANICS-002.md` items 061 and 066 (belt drive and shaft power, as carried in ch 6). Formulas and rules of thumb marked below are standard textbook relationships and trade practice written from memory.

**Safety-critical items for the verifier, first:**

1. Section 12.2: overload, conductor and fuse multiples for motor circuits. These are my planning figures and not read in any code or source; motor-circuit protection rules are specific and must be checked against a current code and a motor-protection reference.
2. Section 8: start-current multiples (5 to 7) against the source's 3 to 6; generator sizing (3 times motor kW); star-delta and autotransformer factors (standard theory, not read this run).
3. Section 9: run-capacitor rule (50 to 70 uF per kW), capacitor voltage margin, start capacitor and the 70 to 80 per cent output: all from general practice and unchecked.
4. Section 7 and 14.5: insulation threshold; phase resistance balance (5 per cent); no-load current range.
5. Sections 14.2 and 14.5: stripping temperature (200 degrees C) and the 60 to 80 degrees C bake (the latter from the library).
6. Section 15: brush current density, spring pressure and mica undercut.
7. Calc G (stall heating) is illustrative: it assumes all current heats 0.8 kg of copper adiabatically. The true time depends on the motor.
8. Section 2 (grain dust, biogas) and the use of totally enclosed motors in hazardous rooms: not checked against a hazardous-area reference.
9. Section 10: the claim that self-cooling worsens below about half speed, and the effect of variable-frequency waveforms on old windings.

**Not done:** starting, rewinding or testing any motor; specialist review; a second person's re-run of the script; a reader walk-through; checking cross-references against ch 8 and ch 12 once those chapters are final (ch 8 section 5 and ch 12 carry the starting-current figures used for line design).

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
