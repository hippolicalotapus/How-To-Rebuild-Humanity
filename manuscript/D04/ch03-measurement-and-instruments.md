# D04 Chapter 3: Measurement and instruments

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05. Not reviewed by an electrician or an electrical engineer. No instrument described here was built or calibrated in the writing run. Numbers marked `[UNVERIFIED]` were not checked against a source; see section 23. Every worked number in sections 7 to 16 was computed by `manuscript/D04/calc/ch03_instrument_calc.py`; its output is `ch03_instrument_calc.out.txt` beside it.

How other volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed manuscript plans; A04, A06, A08 and D05 by volume only. Chapters of this volume are "ch 1", "ch 2" and so on.

Region: nothing in this chapter depends on place, except that cold changes meter batteries, cell voltages and hydrometer readings (sections 6 and 11).

## Purpose and when to use this chapter

You cannot size a wire, test a battery, find a fault or prove a line dead without measuring. Every later chapter asks for a measurement. This chapter says how to **use a salvaged multimeter safely, check and protect it, measure without one, build and calibrate the basic instruments from salvaged parts, and keep standards that let the community's meters agree with each other.**

It does these jobs:

1. Use a multimeter correctly, and avoid the mistake that kills meters and people (sections 5 and 6).
2. Measure resistance with no meter, by the divider method and the bridge (section 7).
3. Build a galvanometer from a salvaged moving-coil movement, then ammeter shunts, voltmeter multipliers and an ohmmeter from it (sections 8 to 10).
4. Make a hydrometer (section 11) and an insulation tester (section 12).
5. Check frequency and time (section 13).
6. Keep standards and calibrate (section 14), and know the error of every reading (section 15).

## 1. Do this first: the instrument card

Copy and pin at the bench.

```
INSTRUMENT CARD                          place ________  date ______
 1  PROVE THE METER BEFORE AND AFTER ANY "IS IT DEAD?" TEST:
    check it on a known live source, test, check it again.
 2  RED LEAD IN THE AMPS SOCKET = A DEAD SHORT ON ANY BATTERY.
    Put the lead back in the VOLTS socket after every current reading.
 3  CURRENT: the meter goes IN SERIES. Never across a battery,
    panel or the mains.
 4  RESISTANCE AND CONTINUITY: circuit dead, capacitors discharged.
 5  START ON THE HIGHEST RANGE. Work down.
 6  One hand. Dry hands. Probes by the insulated grip only.
 7  Above 50 V a.c. or 120 V d.c.: trained person, second checker,
    proven isolation. Do not measure on live lines without them.
 8  Spare meter fuse in the case. Spare battery. Always.
 9  Insulation tester voltage: never above 48 V d.c. in this chapter.
10  Write every reading and its range in the log.
```

**If you do only three things:** prove the meter on a known live source before and after every "dead" test; never leave the red lead in the amps socket; and keep one spare fuse for the meter.

## 2. Safety warnings (read twice)

1. **A wrong test lead position can kill or maim.** An ammeter has almost no resistance. Connected across a battery, a panel string or the mains, it is a short circuit through your hand and the meter. The meter fuse may save the meter; it will not save you from a battery arc.
2. **A meter that reads wrong is worse than none.** A dead battery or blown fuse can make a live line read zero. Prove the meter on a known source (section 6) every time you test for dead.
3. **Do not measure on lines above 50 V a.c. or 120 V d.c.** (ch 1) unless you are the trained person, with a second checker and proven isolation.
4. **Do not touch the probe tips.** A probe is live when its other end touches a live point. Use probes with finger guards.
5. **Capacitors stay charged.** Discharge through a resistor (ch 1 section 7.6), then measure.
6. **Moving-coil movements and some hand-made instruments have exposed wire and magnets.** Strong magnets pinch fingers and wipe watches and cards. Keep fingers clear.
7. **Insulation testers use high voltage.** Commercial insulation testers use 500 V and more and give a painful or dangerous shock through a cable's stored charge. In this chapter the test voltage is limited to 48 V d.c. (section 12). A proper 500 V test is a trained job.
8. **Do not use homemade fuses in a meter.** An overload on a meter that has the wrong fuse can burst the case and burn your hand. Use a fuse of the maker's rating or a tested one (ch 2 section 12).
9. **Hydrometer, battery and acid work:** wear eye protection (ch 4 card).
10. **Never trust a reading you cannot repeat.** Two different readings of the same quantity mean one instrument or one contact is bad.

## 3. Prerequisites and cross-references

You need ch 1 (Ohm's law, series and parallel, Kirchhoff's rules, units), ch 2 (wire resistance, fuses) and A07 ch 4 (units) and A07 ch 1 (error and measurement; the balance, the ruler and the pendulum). The instruments here are built from salvage (A09 ch 8 lists what to salvage; ch 10 of this volume treats components). A04 gives tools for wire and metal work; D05 gives bearings and fine work.

Used by: every later chapter; ch 12 uses the test and fault-finding method.

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute or how to make it |
|---|---|---|
| Digital multimeter | bought or salvaged | salvaged analogue (needle) meter; ch 3 builds one |
| Analogue meter movement | from a dead multimeter, car gauge, panel meter | none; scarce. Keep every one found |
| Resistors | colour-coded | measure and label; hand-wound wire resistors (section 14) |
| Battery | 1.5 V cell, 6 V, 12 V | any known cell, measured with the best meter available |
| Wire for shunts | resistance wire, copper | copper wire of measured size (ch 2 section 5) |
| Switch | rotary or slide | knife switch of brass strip and screws |
| Case and scale | thin wood, card | cardboard dial inked by hand, varnished |
| Lamps | torch bulbs, 12 V lamps | any lamp of known rating |
| Stopwatch | digital | pendulum (section 13), water clock |
| Test leads | rubber-covered | salvaged flex with insulated crocodile clips |

## 5. Using a salvaged multimeter

### 5.1 Voltage (d.c.)

1. Black lead in COM, red lead in the V socket. Dial on d.c. volts (a straight line, sometimes dashed).
2. Start with the range above the expected voltage. 12 V battery: 20 V range or higher.
3. Touch the probes across the two points. A minus sign only means the leads are reversed.
4. Read, note the range, remove the probes.

### 5.2 Voltage (a.c.)

Use only when you must; mains is dangerous. Put the probes in the right sockets and set the right range before touching. Use one hand. Do not exceed the meter's rated voltage (often 600 V maximum; below the 50 V line anything above is for trained persons only).

### 5.3 Resistance and continuity

Only on a dead circuit, with power off and capacitors discharged. A part should have one leg out of the circuit. A beep means a complete path (this is how you find shorts). A wire reads near 0 ohm.

### 5.4 Current

1. Break the circuit.
2. Put the meter in series, red lead in the A socket (often marked 10 A).
3. Switch on, read, switch off, remove.
4. **Return the red lead to the V socket at once.**

Never measure current directly across a battery or across a panel string. Use a fuse-protected meter and a range that fits.

### 5.5 Diode and transistor test

Diode test: forward gives 0.2 to 0.7 V (silicon about 0.5 to 0.7 V; germanium and Schottky lower), reverse reads "OL" (open). See ch 10 and ch 11 for components. [Source figures; UNVERIFIED.]

### 5.6 Common mistakes

- Red lead left in the amps socket and then used to measure volts on a battery (dead short).
- Using the resistance range on a live circuit.
- Measuring a small resistance without accounting for lead and contact resistance (short the leads, read, and subtract).
- Starting on a low range for an unknown voltage.
- A meter battery that is weak: readings drift, especially resistance.

### 5.7 No meter at all

A continuity tester from a 4.5 to 6 V battery and a small lamp, or a battery and a buzzer, does a lot. For voltage, an LED with a resistor (about 1 kilohm per 12 V) indicates polarity and rough level [source, UNVERIFIED]. For current, a lamp of known rating glowing at its rated brightness passes about its rated current.

## 6. Checking and protecting the meter

### 6.1 The proving routine

Before any "is it dead?" test:

1. Test the meter on a known live source (a charged battery of the right voltage range) and see it read correctly.
2. Test the circuit.
3. Test the meter on the known live source again. If it does not read correctly now, the "dead" result means nothing.

### 6.2 Checking accuracy

Test the meter on: a fresh alkaline cell (about 1.5 V; compare with a second meter if there is one); a lead-acid battery near 12.6 V when full; a known 1 kilohm resistor; a short wire (0 ohm). Record the differences on a card taped inside the case. Replace the internal battery and the fuse when in doubt. An old analogue meter needs no battery for volts and still works after decades: keep one.

### 6.3 Protecting the meter

- Spare fuse of the exact type, in the case.
- Keep the leads and probes clean; replace cracked insulation.
- Dry and warm storage; cold flattens the battery, and condensation ruins the internals.
- Do not drop it; moving-coil movements are delicate.
- Never use the amps socket for voltage.

## 7. Measuring resistance without a meter

### 7.1 The divider method

With a cell, a reference resistor of known value R_k, and any voltmeter, however crude:

1. Connect the cell, R_k and the unknown R_x in series.
2. Measure the voltage V_x across R_x.
3. R_x = R_k x V_x / (V_s - V_x), where V_s is the cell voltage.

**Worked example 1.** 6.0 V cell, R_k = 10 ohm, V_x = 0.15 V: R_x = 10 x 0.15 / 5.85 = 0.256 ohm. A 1 mV error in reading the voltage shifts the answer between 0.255 and 0.258 ohm, a spread of about 0.7% (calc F). Error sources: the cell's own internal resistance adds to R_k; contact resistance at the clips is the largest error for sub-ohm wire (clean to bright metal, clamp, do not twist); a meter that draws current loads the circuit, so its resistance must be at least 100 times R_x (the loading error in section 10).

### 7.2 The slide-wire bridge

A Wheatstone bridge compares two ratios and needs only a null indicator, not a calibrated meter. Build the slide-wire form:

1. Stretch 1.0 m of uniform resistance wire (or copper wire of even diameter) along a ruler. Connect the ends to the supply (a 1.5 V cell, in series with a protective resistor or a switch for tapping).
2. Connect the reference resistor R_k and the unknown R_x in series across the same two ends of the wire.
3. Connect a galvanometer (section 8) between the junction of R_k and R_x and a sliding contact on the wire.
4. Slide the contact until the galvanometer reads zero.
5. At balance: R_x / R_k = l_2 / l_1 where l_1 is the wire length from the end near R_k to the slider and l_2 the length from the slider to the other end. (If the connection is reversed, invert the ratio; check by trying two known resistors.)

**Worked example 2.** R_k = 10 ohm, balance at 40 cm, other length 60 cm: R_x = 10 x 40 / 60 = 6.67 ohm (calc G). An error of 1 mm in the slider position changes the answer from 6.64 to 6.69 ohm. The most accurate reading is near the centre (50 cm), so choose a reference close to the value of R_x. A bridge ignores the supply voltage and the meter calibration; only the ratio of lengths and the reference matter, which is why it is a good tool for a calibration standard (section 14).

### 7.3 Comparing with a known length

Cut one metre of the same wire. Its resistance from ch 2 Table 5.1 and a measured diameter is the calculated value. Do not read resistance from a lamp's brightness; use brightness only to confirm that current flows.

### 7.4 Lead and contact resistance

Short the leads (or clips) together and read; subtract that from every reading. For resistances below 1 ohm, use four connections: two carry the current, two separate leads measure the voltage right at the part (a "four-wire" method). It removes lead and contact resistance from the answer.

## 8. A galvanometer from a salvaged movement

### 8.1 What you need

A moving-coil movement is a coil on pivots between magnet poles, with a hairspring, a pointer and a scale. Sources: dead multimeters, car fuel or temperature gauges (some are heat types and will not work), panel meters, cassette-deck level meters. Your first job is to find its two numbers: **full-scale current I_fs** and **coil resistance R_m**.

### 8.2 Finding I_fs and R_m

1. Connect the movement in series with a variable resistor, a 1.5 V cell and a known resistor of 1.5 kilohm. Start with the resistor at maximum (smallest current).
2. Reduce the resistance until the pointer is at full scale. The current is about V / R_total, and with a 1.5 kilohm resistor and a 1 mA movement it comes to about 1 mA.
3. Use the divider method to find R_m: put a known resistor across the movement ("shunt") until the pointer falls to half; at half deflection the shunt equals the movement's coil resistance (half-deflection method). With the series resistor still in circuit (it must be at least 100 times R_m, or the extra current from the shunt will spoil the result), add the shunt.
4. Record I_fs, R_m, and the full-scale voltage V_fs = I_fs x R_m. For example a 1 mA movement with a 100 ohm coil gives 100 mV full scale and a sensitivity of 1000 ohm per volt (calc A).

Do not pass more than I_fs through the coil for long; overloading bends the pointer and burns the coil.

## 9. Ammeter shunts

### 9.1 Formula

A shunt resistor in parallel with the movement carries most of the current. For a range I:

R_s = R_m x I_fs / (I - I_fs).

For a 1 mA, 100 ohm movement (calc B):

| Range | R_s | Shunt power at full scale | Meter drop at full scale |
|---|---|---|---|
| 10 mA | 11.111 ohm | 0.001 W | 100 mV |
| 100 mA | 1.0101 ohm | 0.010 W | 100 mV |
| 1 A | 0.1001 ohm | 0.100 W | 100 mV |
| 10 A | 0.0100 ohm | 1.000 W | 100 mV |

The meter always drops 100 mV, whatever the range; that is the "burden" it puts in the circuit. A 1 A range on a 12 V circuit costs 0.8% in volts, acceptable.

### 9.2 Making a shunt from wire

For the 1 A range you need 0.1001 ohm. With copper wire at 1.724e-8 ohm m (ch 2 section 6.1): AWG 22 (0.0530 ohm per m) needs 1.89 m; AWG 18 (0.0209 ohm per m) needs 4.78 m (calc B). Wind the length on a spool or a straight board, measure by the bridge (section 7.2) and file or trim to 1% of value. Copper warms and changes by 0.39% per degree C, so a copper shunt reads high when hot; resistance wire (a salvaged heater element) changes less but is not copper and its resistivity is not given here [UNVERIFIED].

### 9.3 Fusing the ammeter

Always fuse the meter in series (ch 2 section 12) at about 1.25 times the top range. A shunt that burns out leaves the movement carrying the full current, and the movement dies.

### 9.4 Checking an ammeter

Put it in series with a lamp of known resistance and the supply; compare with the calculated current V / R. The agreement should be within about 5%. Cross-check against a second meter in series.

## 10. Voltmeter multipliers, loading and the ohmmeter

### 10.1 Multiplier

A resistor in series with the movement makes a voltmeter. For full scale V:

R_series = V / I_fs - R_m.

For the 1 mA, 100 ohm movement (calc C): 1 V range 900 ohm; 10 V, 9,900 ohm; 50 V, 49,900 ohm; 100 V, 99,900 ohm. The total resistance is 1,000 ohm per volt. Use resistors of known value and of enough power rating; a 50 V range at full scale drops 50 V across the multiplier: 50 mW. Keep the 50 V and 100 V ranges clear of other uses until you have tested them; this volume sets the meter range limit at the 50 V line for the hand-made meter.

### 10.2 Loading error

A voltmeter draws current from the circuit it measures. A 10 V range (10 kilohm total) across the lower half of a 10 kilohm and 10 kilohm divider on 12 V reads 4.00 V instead of 6.00 V, an error of 33% (calc D). A 1 megohm meter reads 5.970 V, an error of 0.5%. Rule: the meter resistance must be at least 100 times the resistance of the circuit being measured. A higher sensitivity (1 kohm per V is a start; 20 kohm per V needs a more sensitive movement) or an amplifier stage (ch 11) reduces the problem.

### 10.3 Ohmmeter

A cell, a series resistor and the movement make an ohmmeter. With a 1.5 V cell and a 1 mA movement, set the total series resistance to 1,500 ohm. With the leads shorted the pointer is full scale (0 ohm). With R_x in the circuit the current is 1.5 / (1500 + R_x). Calc E:

| R_x (ohm) | current (mA) | percent of full scale |
|---|---|---|
| 0 | 1.000 | 100 |
| 150 | 0.909 | 91 |
| 750 | 0.667 | 67 |
| 1500 | 0.500 | 50 |
| 3000 | 0.333 | 33 |
| 15000 | 0.091 | 9 |
| open | 0 | 0 |

The scale reads backwards (zero ohm at full scale), is crowded at the high end, and is centred on the series total (1,500 ohm here). Mark it with known resistors. A cell that falls to 1.3 V needs the zero-set adjuster to bring the total down to 1,300 ohm. Do not use an ohmmeter on a live circuit.

### 10.4 Calibration

For each instrument, calibrate against a reference of known value: a measured resistor and a freshly checked battery, or another meter (section 14).

## 11. A hydrometer

A hydrometer measures the density of the electrolyte (ch 4 section 7.3).

### 11.1 The principle

A float sinks to the depth at which the weight of liquid displaced equals its own weight. Denser liquid, so higher float. A bulb gives the volume; a thin stem with a scale gives the reading.

### 11.2 A float design

Use a glass tube (a test tube or a sealed pharmacy vial) with a bulb of about 10 cm3, a stem of area 0.5 cm2 and a total mass of 14 g, ballasted with lead shot or sand at the bottom and sealed with wax. The stem submerged length is h = (m / SG - V_b) / A, in cm with m in grams. Calc I:

| Specific gravity | stem submerged (cm) |
|---|---|
| 1.100 | 5.45 |
| 1.120 | 5.00 |
| 1.155 | 4.24 |
| 1.190 | 3.53 |
| 1.225 | 2.86 |
| 1.265 | 2.13 |
| 1.300 | 1.54 |

The scale from 1.100 to 1.300 is 3.92 cm long, about 1.96 mm per 0.01. The scale is not even. **Calibrate against known liquids:** pure water at 1.000 [standard]; a measured salt solution of known strength; or a hydrometer you trust. Mark the float at each level and draw the scale by hand.

### 11.3 Use

Squeeze a rubber bulb on a tube that holds the float, draw acid into the tube until the float lifts, read at eye level on the surface of the liquid. Return the acid to the cell. Rinse the tube. Wear eye protection. Correct for temperature (ch 4 section 7.3).

### 11.4 Lead-acid uses

Read each cell. Compare with ch 4 Table section 7.3. A spread of more than about 0.05 across cells indicates a weak cell.

## 12. An insulation tester

### 12.1 What it does

It measures the leakage resistance between a conductor and earth, or between two conductors, by applying a voltage and measuring the tiny current that leaks.

### 12.2 A 48 V d.c. tester

1. Four 12 V batteries in series (48 V) or a smaller set of dry cells. This is below the 50 V a.c. and 120 V d.c. lines of ch 1, and **it is the highest test voltage in this chapter**.
2. A sensitive galvanometer (1 microamp full scale is a good one; a 1 mA movement cannot read these currents without amplification, ch 11).
3. A series current limiter (a 10 kilohm resistor) so a short circuit across the test leads cannot burn the movement.
4. A switch.

Circuit: battery, switch, galvanometer in series with the resistance under test and the limiter.

### 12.3 Procedure

1. Isolate the circuit (ch 1 section 7). Prove it dead.
2. Disconnect everything sensitive (electronics, capacitors).
3. Connect the tester between the conductor and earth, or between two conductors.
4. Apply for one minute. Read.
5. Leakage resistance R = V / I. At 48 V, 2.4 microamps is 20 megohm; 0.5 microamp is 96 megohm; 100 microamps is 480 kilohm (calc H).
6. Discharge the cable by shorting it to earth: it holds charge. 100 m of cable pair at about 100 pF per metre is 10 nF [typical figure, UNVERIFIED] and stores 0.48 microcoulomb at 48 V, harmless but present.

### 12.4 Reading the result

A good new circuit reads many megohm. A common guide is at least 1 megohm per 1,000 V of rating, with a minimum of 1 megohm [rule of thumb, UNVERIFIED]; so at 48 V and less the circuit should read well above this. A reading that falls as the test goes on, or that is low on a damp day, indicates moisture or damaged insulation. Record the result, the date and the temperature. Compare with the last reading: a fall to half is a warning.

### 12.5 What it cannot do

A 48 V test does not prove insulation for 240 V or for a line at several hundred volts; breakdown and tracking appear at their working voltage. For those, a trained person with a proper tester and the procedure of ch 8.

## 13. Frequency and time

### 13.1 A pendulum clock

T = 2 pi sqrt(L / g). A pendulum of length 0.994 m has a period of 2 s; one of 0.2485 m has a period of 1 s (g = 9.81, calc K). A length error of 1 mm is 0.05% in period. Count 100 swings with a clock whose error is 0.5 s over 200 s and the result is good to 0.25%. Hang the bob on a thin thread from a rigid fixed support, swing through a small angle (under about 10 degrees), count at the bottom of the swing. A07 ch 1 gives the arithmetic.

### 13.2 Mains or generator frequency: the strobe disc

A lamp on an a.c. supply flickers at twice the supply frequency (120 per second at 60 Hz; 100 at 50 Hz). Paint 24 marks round a disc and spin it by hand or with a small motor of known speed under the lamp. When the marks seem to stand still, the disc turns at 120 / 24 = 5 rev/s = 300 rpm at 60 Hz (250 rpm at 50 Hz) (calc J). A 1% error in disc speed makes the pattern creep by 1.2 flashes per second. Flicker of incandescent lamps is small; discharge and LED lamps flicker more [UNVERIFIED].

A vibrating reed (a row of steel strips of different lengths in a magnetic field, with the one that resonates showing the frequency) works as well if you have the parts.

### 13.3 Why frequency matters

Motors run slower, clocks run wrong and transformers heat when frequency drifts. A small isolated system wanders about 57 to 63 Hz (plus or minus 5% [source, UNVERIFIED]); see ch 6.

### 13.4 Capacitor by time constant

C = t / R, where t is the time to rise to 63% (5.7 V of 9 V) through the known resistor R (calc L). 100 microfarad through 10 kilohm gives 1 s. Use a stopwatch or pendulum.

## 14. Standards a community can keep, and calibration

### 14.1 What a standard is

A reference whose value you trust more than your instruments, kept apart from daily use and compared with them. A community should keep:

- **Length:** a steel rule kept in a case, compared with a second.
- **Mass:** a set of weights (or sealed water containers; A07 ch 1), a beam balance.
- **Time:** a pendulum (section 13.1).
- **Resistance:** a set of wirewound resistors of several values, each checked on the bridge (section 7.2) against a reference coil of wire whose length and diameter are measured, with a record of the resistance at a known temperature.
- **Voltage:** there is no safe home-made voltage standard; a freshly made copper-zinc Daniell cell gives about 1.1 V, within about 5% [UNVERIFIED], useful only as a rough check. Do not make a mercury or cadmium standard cell; both metals are toxic. Compare voltmeters with each other, and with a fully charged lead-acid battery known to be about 2.1 V per cell (ch 4).
- **Current:** a known resistor and a voltage; I = V / R.

### 14.2 Calibration steps

1. Warm everything to room temperature.
2. Compare each instrument with the reference at five points over the range.
3. Write the error at each point on a card on the instrument.
4. Recalibrate after any repair, drop or battery change, and at least yearly.
5. Date and sign the card.

### 14.3 Transfer by comparison

Two meters on the same circuit read the same quantity. If they disagree beyond their errors, one or both is wrong; compare with a third. Keep a "master" meter used only for calibration.

## 15. Error and how much to trust a reading

Every reading has an error from the instrument (calibration and scale), from reading it (parallax, pointer thickness), and from the circuit (loading, contact resistance, temperature).

**Worked example 3.** A needle meter on its 15 V range, accurate to 1% of full scale, read to plus or minus 0.2 V. At 12.00 V the worst error is 0.01 x 15 + 0.2 = 0.35 V, which is 2.9% of the reading. The same meter on a 50 V range has a worst error of 1.00 V at 12 V (calc M). **Use the range that puts the reading in the top third of the scale.**

A reading cannot be better than its worst source. State it as, for example, 12.0 plus or minus 0.4 V. Repeat three times and take the middle value.

## 16. Procedure: setting up a measuring bench

1. Choose a dry bench with good light and a non-conducting top.
2. Put out: a meter, a spare fuse, test leads, a reference resistor set, a cell, a lamp bank (described at the end of this section), a hydrometer, a notebook.
3. Check the meter (section 6).
4. Write the log header: date, place, instrument, range.
5. Record every reading with its range and conditions.
6. Keep the standards in a locked box.

**Lamp-bank current limiter.** A 60 to 100 W lamp in series with a mains test point limits current to about 0.8 A for a 100 W lamp on 120 V and about 0.4 A for two 100 W lamps in series (calc N). Mains work needs a trained person; this is for first power-up of salvaged units (ch 5 and ch 10). For a 12 V test use headlamp bulbs: a 55 W 12 V lamp has a hot resistance of about 2.6 ohm (calc O).

## 17. Inspection and tests

| Test | Pass |
|---|---|
| Meter on known source | within 2 to 5% of the known value |
| Meter fuse | continuity; correct rating |
| Leads | no cracks, probes insulated |
| Shunt check | agrees with the V / R figure within 5% |
| Voltmeter check | agrees with a second meter within 5% |
| Bridge check | two known resistors read within 2% |
| Hydrometer check | reads 1.000 in water |
| Insulation tester | reads open (no leakage) with leads apart, and about the expected value on a known resistor |
| Standards compared | recorded |

## 18. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Meter reads zero on a live circuit | blown fuse, wrong socket, dead battery | prove the meter on a known source; check fuse and battery |
| Meter reads wrongly | low internal battery, damaged movement | replace battery; compare with a second meter |
| Needle sticks | dirt in the pivots, bent pointer | clean; do not force |
| Pointer off zero | needs zero adjust | set mechanical zero with the screw |
| Resistance reads high | dirty probes, weak battery | clean; replace battery |
| Bridge will not balance | open wire, bad contact, galvanometer failed | check each connection |
| Hydrometer reads high in water | float out of calibration | recalibrate |
| Insulation reading drifts down | moisture | dry the circuit; repeat |
| Meter blown | wrong socket, wrong range | repair or replace; ask how it happened |

## 19. Maintenance

Check batteries and fuses monthly. Calibrate yearly. Keep meters dry and out of the cold. Store hydrometers upright and rinse after use. Keep a log of every repair and calibration.

## 20. Standard, resource-constrained and emergency variants

- **Standard:** a digital multimeter, a hydrometer, a clamp meter if found, kept calibrated.
- **Resource-constrained:** analogue meter with homemade shunt and multiplier; slide-wire bridge; hand-made hydrometer; pendulum.
- **Emergency:** a battery, a lamp, a buzzer or LED. Continuity and polarity only. Do not guess currents. Never trust a lamp's brightness for a safety decision.
- **Last resort:** the divider method with a cell and a known resistor; the feel of a joint after ten minutes.

## 21. Quick-reference tables

Shunt: R_s = R_m I_fs / (I - I_fs). Multiplier: R = V / I_fs - R_m. Ohmmeter: I = V / (R_total + R_x). Bridge: R_x = R_k l_2 / l_1. Divider: R_x = R_k V_x / (V_s - V_x). Insulation: R = V / I. Pendulum: T = 2 pi sqrt(L / g). Strobe: disc rev/s = 2 f / marks. RC: C = t / R.

## 22. Figure list

1. Moving-coil movement: coil, magnet, pivots, hairspring, pointer.
2. Ammeter with shunt: movement in parallel with a coil of wire.
3. Voltmeter with multiplier and ohmmeter: three circuit diagrams on one page.
4. Slide-wire bridge on a ruler, with slider and galvanometer.
5. Hydrometer float, to scale, with the scale marks.
6. 48 V insulation tester: batteries, switch, limiter, galvanometer, cable under test.
7. Strobe disc: 24 marks, spun under a lamp.
8. Proving the meter: three-step drawing.

## 23. Verification notes

**Sources folded in:** `development/D04/D04-ch1-...md` sections 8 (divider method), 10 and 12 (tools, inspection); library Vol 5 ch 3 sections 2.4 (multimeter use), 5.7 (capacity test, cited to ch 4), 6.8 (commissioning test, cited to ch 12); library Vol 9 ch 3 sections 3.2, 3.3, 3.8 (meter checks, part tests, bench tools: lamp limiter, capacitor tester, signal tracer).

**Safety-critical items for the verifier, first:**

1. Section 12: the 48 V test limit and the insulation resistance rule of thumb (1 megohm per 1,000 V, minimum 1 megohm) were not checked against a standard. Cable capacitance of 100 pF per metre is a typical figure, not read.
2. Section 5 and card: the meter range limit of 600 V and the mains instruction rely on the meter's own marking.
3. Section 8.2: the half-deflection method as described is the standard textbook method, not read in a source this run; the stated precaution (keep the series resistor in) is mine.
4. Section 11.2: the hydrometer float dimensions are a design example, never built or tested. Float calibration with known liquids is untested.
5. Section 14.1: Daniell cell accuracy (5%) is a guess; the toxicity statement about mercury and cadmium standard cells is general knowledge and not read.
6. Section 13.2: flicker of incandescent versus discharge lamps.
7. Section 9.2: resistance wire values not tabulated.
8. Section 5.5 and 5.7: diode forward voltages and the LED indicator figure are carried from the library source.
9. Section 15 error figures are for an example meter, not a measured one.
10. Pendulum arithmetic uses g = 9.81.

**Not done:** specialist review; a second person's re-run of the script; building or testing any instrument here; a reader walk-through.
