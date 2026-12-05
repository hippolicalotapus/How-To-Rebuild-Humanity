# D08 Chapter 4. Wire telegraph and line building

Volume D08, Communications, computing and information technology. Status: complete draft (manuscript chapter). Verification level: line-resistance, current, range, contraction, pole-count and battery arithmetic checked by script (`calc/ch04_calc.py`, output `calc/ch04_calc.out.txt`, run 2026-12-05); no line, key, relay or sounder here has been built or field tested for this volume; every constant taken from the library or from memory, and every clearance, depth, rate and time, is marked [UNVERIFIED] until read from a primary source or measured on your own wire. Not reviewed by a line worker, an electrician or a signals engineer.

Scope limit. Defensive and civil communications only: a private line between neighbouring settlements, a farm, a clinic, a mill and a watch post. Nothing here is about tapping, jamming or cutting anyone else's line.

## 1. Purpose and when to use this chapter

A wire telegraph is a battery, a long wire, an earth at each end, a key that breaks the current, and an electromagnet that clicks. It needs no valves, no radio skill, no licence and no daylight. A message sent on it is not heard by anyone who does not touch the wire. It works in smoke, in fog, in the dark and in a snowstorm, when mirrors, lamps and drums do not (chapters 1 and 2). The price is the line itself: it must be built, walked and mended.

Use this chapter to:

- decide whether a wire line or a radio link (chapter 5) suits a given pair of places (section 5);
- calculate, before cutting any wire, the current a line will carry and the longest line a battery will drive (sections 6 and 7);
- build the instruments: a hand key, a sounder, a relay (section 8);
- build the line: poles, insulators, wire, joints, earths (sections 9 to 12);
- protect the instruments, the operators and the line from lightning and from mains contact (section 13);
- run, test and repair the line (sections 14 and 15).

It is written for a communications keeper and a small crew with salvaged materials. It assumes the wiring and safety material of D04 ch 1 and the wire and joint material of D04 ch 2, and does not repeat them.

## 2. Warnings first

1. **Lightning travels hundreds of metres along a wire and kills at the instrument.** A telegraph line is a long antenna for storm surges. Open the lightning switch and pull the line off the instruments when thunder is heard (section 13). Do not key, touch the line, touch a ground lead or stand in the station doorway in a storm. The 30/30 rule of D04 ch 8 section 16 applies: if thunder follows the flash in under 30 seconds the strike is within about 10 km (script M: 30 s at 340 m/s is 10.2 km); stay under cover until 30 minutes after the last thunder.
2. **Never string a signal line on a pole that carries a mains conductor, or across, under or near one.** A telegraph wire that touches a power line puts mains voltage on every instrument, every operator and every earth rod on the line. Keep clear by more than the pole height plus a margin; cross at right angles and well below, and only with a trained line worker present (D04 ch 8). A fallen wire is live until the line worker says otherwise: stay 10 m away.
3. **Work at height is the largest injury risk of this chapter.** Climbing a pole, a ladder or a tower can kill from the fall alone. Work only when a second person is present and in voice contact; never climb in wind, ice, lightning or when a power line is within reach; never climb a pole you have not first tested by pushing and by digging at its base for rot; use a belt and a fall-arrest line when salvaged ones are tested, and do not trust a salvaged belt that has not been inspected (D04 ch 1 for the rest of the safety method). Prefer to lower a line to the ground and work there.
4. **Poles fall on the people raising them.** A pole of 5 m weighs well over 100 kg [UNVERIFIED]. Raise poles with a gin pole, an A-frame or a team of four or more with ropes and a bracing plan; keep everyone out of the line of fall; never lift alone.
5. **A line is touchable only at low voltage.** The library's rule is that a DC line under 50 V stays within the touchable range and that above 50 V the line must be enclosed, marked and operators trained [UNVERIFIED]. A wet-handed contact at 48 V may pass tens of milliamperes (script N: 48 mA at an assumed 1000 ohm), which is a hazard, not a tingle. Prefer 24 V; use 48 V only where the line is guarded and the staff trained.
6. **A relay or sounder coil stores energy and sparks when the circuit is broken.** The key contact burns and long lines kick back. Section 8.5 gives the spark quench and the warning about diodes.
7. **A battery is a hazard in itself.** Lead-acid cells give off hydrogen, can burn through a short circuit and contain acid. Ventilate, fuse and follow D04 ch 4 sections 2 and 7 to 9 for cells, charging and cold weather.
8. **Frost and ice break wires and poles.** Cold shortens a wire (section 9.5). Ice loads a span far above its summer weight (D04 ch 8 section 8.3). A wire tied tight in summer parts in the first hard frost.
9. **A broken line is a mortal hazard to livestock, people on horseback or in a vehicle.** Mark every road crossing; keep the wire above 4 to 5 m over roads and mark the span with cloth flags. A cut wire hanging on a road is a trap.
10. **No legal protection is assumed.** Where a wire runs across land that is not the community's, agree access with the owner and record it (A08). A line is a shared asset and needs a keeper, a log and a repair crew (section 14).

## 3. Prerequisites and cross-references

- D04 ch 1 (electrical safety, units, Ohm's law, series and parallel circuits), ch 2 (wire gauge, resistance and joints, insulation, fuses), ch 3 (meters: continuity, voltage, current, insulation), ch 4 (cells and batteries), ch 8 (poles, spans, sag, insulators, earthing, lightning).
- D01 ch 5 (assessing salvaged iron and steel wire) and A09 ch 1 (salvage priorities: fence wire, telephone relays, hardware); D07 ch 6 (route survey); A01 for fire danger on a cut right of way.
- Chapter 1 sections 8 and 9 of this volume (Morse timing, check digits), chapter 3 (message form, checks, log) and chapter 2 (station roster and relay-line operation). A wire line carries exactly the same forms as the light and sound lines.
- Chapter 6 of this volume (power, batteries, grounding and lightning for equipment) deepens the battery and surge-arrester side.
- D10 ch 11 (electrical measurement and instrument making) for measuring line current and earth resistance with a better meter than a lamp.
- Library source: `central-alberta-library/v09-c03-electronics-computing.md` section 4 and its addenda P2.5, P3.7, P4.4 and pass 5. Their numbers are re-computed here; differences from D04 are stated.

## 4. Materials and tools, with quantities

This is a bill for a 20 km line between two villages with one intermediate repeater (planning estimate, not a requirement; script G). Scale linearly for other lengths.

| Item | Quantity for 20 km | Notes |
|---|---|---|
| Steel wire, 4.0 mm | about 2 000 kg (script G: 1 973 kg) | Salvaged fence, tie and telegraph wire. 11.9 ohm/km at 0.15 ohm mm2/m [UNVERIFIED] |
| or steel wire, 2.5 mm | about 770 kg (771 kg) | 30.6 ohm/km; only for short lines or 48 V lines (section 6) |
| or copper wire, 4 mm | about 2 250 kg (2 252 kg) | 1.37 ohm/km; seldom available in this amount; salvaged copper is better kept for coils and instruments |
| Poles, 5 to 6 m, treated or burned at the base | 400 at 50 m span, 441 with 10 percent for corners and hills (script G) | 334 at 60 m span, 501 at 40 m span |
| Insulators, glass or porcelain | one per pole, plus two at each corner: 450 to 600 | Salvaged; reject any with a crack, chip or burn ring (D04 ch 8 section 9.2) |
| Pins or brackets for insulators | one per insulator | Wood, treated or boiled in linseed oil; bolts and spikes from salvage |
| Earth rods, 2.4 m, 16 mm steel, copper-clad if found | 2 per station, one every 5 km for the arrester earths: about 12 [UNVERIFIED] | Driven or buried plate where rock is shallow |
| Spark gaps and lightning switches | 1 per station, 1 per 5 km on exposed lines | Section 13 |
| Batteries, lead-acid 12 V | 2 in series (24 V) per station, plus spares | D04 ch 4; charging by solar or hand crank (chapter 6) |
| Relays, 300 ohm class | 1 per station, 2 spares per 5 stations | Salvaged telephone or signal relays (section 8.3) |
| Sounders and sounder boxes | 1 per station | A box of thin wood amplifies the click |
| Keys with circuit closers | 1 per station, 1 spare per two | Section 8.1 |
| Fuses, 100 mA to 1 A | 3 per station | D04 ch 2 section 12; never a nail or foil |
| Tools | digging bar, post-hole spoon, gin pole or A-frame, 2 ladders, climbing belts, pliers, wire strainer, saw, hacksaw, hammers, files, splice kit, 4 m tape, 50 m cord | A01 and D01 for tool supply and sharpening |

Labour (planning guide, rates assumed, not measured): a crew of four with hand tools sets about 6 to 10 poles per crew-day on level, diggable ground and fewer on rock or frozen ground; stringing 1 to 2 km per crew-day [UNVERIFIED]. At 400 poles that is 40 to 67 crew-days for pole setting alone (script G), so a 20 km line is a summer-long project for a small crew, not a week's work. Wire and pole supply (salvage and cutting) and any rights-of-way work come on top.

## 5. Choosing wire or radio

Wire wins under about 30 km with salvaged wire [UNVERIFIED, library P2.5.3], when you must not be overheard by anyone off the wire, and when you can repair after storms. Radio wins over about 30 km, where no line can be built, and where a link must work through storms and winter line failures. A broken wire stops everything until walked; a failed set silences one station. The best answer for most districts is both, with a courier behind both (A05 ch 12, D07). Chapter 5 gives the radio side.

## 6. Line resistance, current and range

### 6.1 The rule

The current in a series line is I = V / (R_line + R_coils + R_earth). The line resistance is R_line = rho x L / A, where rho is the resistivity in ohm mm2 per metre, L the length in metres and A the cross-section in mm2 (D04 ch 2 section 6). Round numbers:

| Wire | Area (mm2) | Resistance (ohm/km) | Mass (kg/km) |
|---|---|---|---|
| Steel 2.5 mm | 4.91 | 30.6 | 38.5 |
| Steel 4.0 mm | 12.57 | 11.9 | 98.6 |
| Copper 2.5 mm | 4.91 | 3.50 | 44.0 |
| Copper 4.0 mm | 12.57 | 1.37 | 112.6 |

(Script A. Steel resistivity 0.15 ohm mm2/m from the library source P2.5.1, which gives 0.13 to 0.20 for different steels [UNVERIFIED]; copper 0.0172 from D04 ch 2; mass uses 7 850 and 8 960 kg/m3 [UNVERIFIED].) The spread in steel is large: for 4 mm wire it is 10.3, 11.9 or 15.9 ohm/km at 0.13, 0.15 or 0.20. **Measure a 100 m coil of the wire you will use**: pass a known current from a battery through it, read the current and voltage, and R = V / I (D04 ch 3; D10 ch 11 for better instruments). Multiply by ten for the per-kilometre figure.

**Do not use the soft-iron value for fence or telegraph wire.** The library's first pass used 0.10 ohm mm2/m, which is soft iron; salvaged fence, tie and galvanised wire is steel and about 50 percent worse. The library's own second pass corrected this (P2.0 item 2), and the figures above are the corrected ones.

### 6.2 The current table

Current in milliamperes for a closed-circuit line with one 300 ohm relay in the line and 20 ohm of earth (script B; the library's P2.5.2 gives the same table, with a difference of one milliampere in one cell, 21 against 22 mA for 4 mm at 12 V and 20 km, which is rounding):

| Wire and battery | 10 km | 20 km | 40 km | 60 km |
|---|---|---|---|---|
| 2.5 mm steel, 12 V | 19 | 13 | 8 | 6 |
| 2.5 mm steel, 24 V | 38 | 26 | 16 | 11 |
| 2.5 mm steel, 48 V | 77 | 52 | 31 | 22 |
| 4.0 mm steel, 12 V | 27 | 21 | 15 | 12 |
| 4.0 mm steel, 24 V | 55 | 43 | 30 | 23 |
| 4.0 mm steel, 48 V | 109 | 86 | 60 | 46 |

### 6.3 Longest line for a safe margin

A relay (or sounder) pulls in at some current I_pull and releases at about 60 to 75 percent of it (library source section 4.4). Run the line at three times pull-in for a margin: for a 10 mA relay that is 30 mA. Then R_line max = V / 0.030 - R_coils - R_earth, and L max = R_line max / (ohm per km). With 300 ohm of coil and 20 ohm of earth (script C):

| Wire | 12 V | 24 V | 48 V |
|---|---|---|---|
| 2.5 mm steel | 2.6 km | 15.7 km | 41.9 km |
| 4.0 mm steel | 6.7 km | 40.2 km | 107.2 km |

Two lessons follow. First, fence wire at 12 V reaches only a few kilometres: go to 24 V or 48 V, or put a relay (a repeater, section 11) every 10 to 15 km. Second, the library's first-pass claim of about 60 km of 4 mm iron at 24 V becomes about 40 km of 4 mm steel with the steel figure.

### 6.4 Worked example

A 20 km line of 4.0 mm steel, 24 V (two 12 V batteries in series), a 300 ohm relay at each end in the line, and two earth rods of 10 ohm each (script D):

| Item | Resistance (ohm) |
|---|---|
| Line, 20 km x 11.94 ohm/km | 238.7 |
| Relay coils, 2 x 300 | 600 |
| Two earth rods | 20 |
| Total | 858.7 |

I = 24 / 858.7 = 27.9 mA, 2.8 times a 10 mA pull-in: a comfortable margin on a dry line. (The library's own worked example, with iron at 8 ohm/km, gives 31 mA. The steel result is lower because steel resistance is higher. Both are for ideal insulation.)

### 6.5 What wet and dirty insulators do

Every pole leaks a little. Script E lumps 400 poles as a leak across the far relay (a pessimistic model). With every insulator at 1 gigaohm the relay current is 27.95 mA; at 10 megohm 27.7 mA; at 1 megohm 25.9 mA; at 0.2 megohm (rime, wet snow, soot) 20.1 mA, so the margin falls from 2.8 times to 2.0 times. The leak values are assumptions [UNVERIFIED]. As a first estimate, halve every length in the tables for rain, rime or wet snow, and wipe the insulators (library P2.5.2); then measure line current dry and wet on your own line.

## 7. Open circuit or closed circuit

Two methods work, and **a line must use only one**.

**Closed-circuit working.** A battery at one end (or one at each, in series aiding) passes a continuous current through the key and sounder or relay at every station. At rest every circuit closer across a key is closed, current flows and all the sounders hold in. To send, the operator opens the closer and works the key: breaking and making the circuit makes every sounder click in step, and everyone on the line hears everything. It needs one battery for the line and the instruments but draws current all day. At 24 V and 30 mA the draw is 0.72 W, 17.3 Wh per day or 0.72 Ah per day at 24 V (script H); a 100 Ah 24 V bank with 50 percent allowed depth lasts about 69 days with no charging. That is trivial on lead-acid with a little solar charge, and heavy for a primary cell that is consumed as it works (library source P4.4 [UNVERIFIED]; D04 ch 4 sections 6 and 7).

**Open-circuit working.** The line is normally dead; each sender closes the circuit with a battery at his own station. It uses far less battery but needs a battery and a more careful line at every station, and wet or dirty insulators leak current to earth even when idle.

Pick one, write it on the station sheet and on every instrument, and do not mix. The schematic of a two-station closed line:

```
 Station A                                         Station B

  +---[battery]---+                                 
  |               |                                 
 earth rod A    [key]=closer across it            [key]=closer across it
                  |                                  |
              [sounder]                          [sounder]
                  |                                  |
                  +------------ line wire -----------+
                                                     |
                                                  earth rod B

 Current path: battery, key A, sounder A, line, sounder B, key B,
               earth rod B, earth, earth rod A, back to the battery.
 At rest: all closers closed, current flows, sounders held in.
 Sending: sender opens his closer and works the key.
```

(After the library source section 4.3, where its first-pass diagram mixed open and closed working and was corrected.)

## 8. Building the instruments

### 8.1 A hand key

1. Cut a spring strip about 10 cm long and 1 cm wide from brass, bronze or spring steel, 0.5 to 1 mm thick.
2. Fix one end to a wooden base with two screws; bend it so the free end hovers 2 to 3 mm above a fixed contact.
3. Fix a wooden or bone knob at the free end; rivet a small silver or copper contact (a clipped relay contact is best) at the contact point.
4. Set the travel to 0.5 to 1 mm with a screw stop; adjust the spring so that a light touch closes the contacts.
5. Add a circuit closer across the key (a knife switch of two strips) for closed-circuit working. Label it "OPEN TO SEND".
6. Mount the key at elbow height so the forearm rests on the table.

### 8.2 Sending speed

The unit time of Morse is 1.2 / WPM seconds (script K): 240 ms at 5 WPM, 100 ms at 12 WPM, 60 ms at 20 WPM; a dash is three units. Set the line speed to the slowest instrument and operator and log it. Use the forms of chapters 1 and 3.

### 8.3 A sounder and a relay (same device)

A sounder and a relay are the same electromagnet. A sounder clicks on a sounder box; a relay carries a pair of contacts that switch a local circuit.

1. Wind a coil on a bobbin of fine magnet wire. Mark both ends. Compute the winding: with a mean turn of 8 cm, 2 000 turns use 160 m of wire (script I).
2. Mount a soft-iron core (a nail or bolt) and place the armature, a springy iron strip on a hinge, 1 to 2 mm from the core end.
3. Adjust the return spring so that the armature releases when the current stops and pulls in when it flows. Set the stops so that the click is audible.
4. To make a relay, add a pair of contacts that the armature closes. The relay coil sits in the weak, long line; its contacts switch a local battery that drives the next section or a loud sounder.

Coil data for 2 000 turns of copper (script I):

| Magnet wire | Resistance | Current at 12 V | Role |
|---|---|---|---|
| 0.30 mm | 39 ohm | 308 mA | Local sounder, nearby battery |
| 0.25 mm | 56 ohm | 214 mA | Local sounder |
| 0.15 mm | 156 ohm | 77 mA | Mid range |
| 0.10 mm | 350 ohm | 34 mA | Line relay, long high-resistance line |

The coil resistance and the line resistance together set the current. What pulls the armature is ampere-turns: 2 000 turns x 25 mA = 50 ampere-turns, inside the library's working estimate of 40 to 100 ampere-turns for a small sounder [UNVERIFIED]. **Better still, salvage:** telephone-exchange relays and railway-signal relays are made for this job, with coils of 100 to 1 000 ohm and contacts good for millions of operations (library source section 4.4; A09 ch 1).

**Testing a salvaged relay.** Wire a variable battery voltage through a series resistor and a milliammeter to the coil. Raise the voltage slowly until the armature closes (pull-in current I_pull); lower it until it opens (drop-out, usually 60 to 75 percent of pull-in [UNVERIFIED]). Log both. A relay needs 2 to 3 times its pull-in current on the line for a reliable margin.

### 8.4 The residual pin

If the armature sticks to the core after the current stops, fit a thin non-magnetic pin or paper shim so it never touches bare iron (library pass 3 section P3.7.2).

### 8.5 Quenching the spark

Breaking current in a coil makes a voltage spike that burns the key contacts. Two fixes:

- **On the key in the line:** a capacitor of 0.1 to 1 microfarad in series with 10 to 50 ohm, across the key contacts. The energy in 0.5 microfarad at 24 V is 144 microjoules (script J).
- **On a local coil only:** a diode across the coil, cathode to the positive side. **Do not put a bare diode across a line relay or sounder.** The library's second pass (P2.0 item 6) points out that a diode makes the coil current die away slowly, so the armature releases late and dots run together. The coil's time constant L/R is about 3.3 ms for an assumed 1 henry and 300 ohm; adding 50 ohm in series with the diode shortens the release delay (2.9 ms in script J, with the inductance assumed [UNVERIFIED]); use a resistor of 10 to 100 ohm in series with the diode, and keep it for local, slow circuits.

### 8.6 Station layout

Key to the right of the paper, sounder on a hollow wooden box to the left. On the table: log pad, pencil, clock, forms (chapter 3), Morse card (chapter 1), a spare fuse and battery lead. The lightning switch is by the door.

## 9. Building the line: route, poles, wire and sag

### 9.1 Survey

1. Choose the route with the road team (D07 ch 6): along an existing road if one is used and the land owner agrees; out of the reach of livestock, and clear of trees, which fall and short a line in a storm.
2. Walk the route and mark every corner, crossing and gap that needs a different span. Record the length from a measured cord or a pace count (A04, A07 ch 4).
3. Keep clear of power lines by the pole height plus a margin; if the route must cross one, cross at right angles and well below it, and only with a line worker (warning 2).

### 9.2 Poles

Set poles every 40 to 60 m, wood treated with tar or burned at the base, or reused power poles (D04 ch 8 section 8.1 for depth and spans). A 20 km line takes about 334 poles at 60 m, 401 at 50 m, 501 at 40 m, plus about 10 percent for corners and hills (script G). Height 4 to 5 m over roads, 3 m elsewhere [UNVERIFIED]. Old power poles may carry live or oil-filled equipment: do not touch transformers (D04 ch 8 section 11). Test every pole by digging at the base and pushing. Raise with a gin pole or A-frame and four or more people on ropes, none in the line of fall; plumb with a hanging string; backfill in layers (gravel in frozen ground); guy or brace corners and dead ends, with two insulators.

### 9.3 Insulators

Glass and porcelain from old lines can be reused after a visual and a leakage test (D04 ch 8 section 9.2; D04 ch 2 section 11.3 for fired clay). In a pinch, an inverted glass bottle on a wooden peg with the wire tied in the neck groove keeps the wire off dry wood (library source P2.5.3 [UNVERIFIED]); it is a stop-gap, not a design. **Wet wooden poles used without insulators leak and are the commonest first fault** (library source section 4.10).

### 9.4 Stringing and joints

Unroll wire along the line without kinks; raise it to the insulators from a ladder or pole fork; tie it in the groove with soft iron wire; strain it to the sag of 9.5. Join pieces with a twisted and soldered splice (the "Western Union splice"), then tape or varnish: joints are the main source of faults (D04 ch 2 section 10). Keep splices away from tie points.

### 9.5 Sag, cold and the first winter

Cold shortens wire. A 1 km span of steel contracts 0.72 m over a 60 degree C swing, and copper 1.02 m (script F; coefficients 12 and 17 x 10^-6 per degree C [UNVERIFIED]). For a 50 m span the figures are 36 mm and 51 mm. The wire length in a span is about L + 8 s^2 / (3 L), where s is the sag; a 50 m span with 0.5 m sag (1 percent) holds 13 mm of spare length, and with 1.0 m sag (2 percent) 53 mm. To absorb a 36 mm winter contraction the span needs a sag of about 0.82 m in mild weather (script F). So: **tie and tension in mild weather, to a sag of 1 to 2 percent of span, and add extra slack at corners.** The library's own caution is the same: a wire tied tight in summer parts in the first hard frost. Ice loading is in D04 ch 8 section 8.3.

### 9.6 Earths

At each station and each arrester point, drive an earth rod (a 2.4 m steel rod, 16 mm, in script L) or bury a plate. The resistance of a single rod depends on the soil: in script L, 30 ohm m soil gives 12.1 ohm, 100 ohm m 40.4 ohm, 300 ohm m 121 ohm and 1 000 ohm m 404 ohm, which agrees with D04 ch 8 section 12 for the three cases listed there. The library accepts 100 ohm at a telegraph station and 25 ohm or less for a power system (pass 2 section 2.10 [UNVERIFIED]); a telegraph tolerates a poor earth better than a power line does, but a poor earth costs line current and weakens the lightning path. Frost raises resistance in winter by as much as a factor of ten [UNVERIFIED]; measure in summer and again in winter by the fall-of-potential method of D04 ch 8 or D10 ch 11, and keep both figures on the log sheet. Add a second rod 2 m or more away, joined by heavy wire, rather than salting the ground (salt corrodes).

## 10. Using the line: two-station procedure

1. Test each section with a battery and lamp or meter before joining; log the current.
2. Commission each station: earth, battery, relay, sounder, key, fuse, closers closed. Line current should be within 20 percent of the computed value (6.4); lower means a high-resistance joint or a leak.
3. Agree the working (closed circuit, speed, call signs, schedule, who may break in) and write it on the station sheet.
4. Send a test message in the chapter 3 form; the receiver reads back.
5. Log time, numbers, current and faults; hand over each watch with the log signed.

## 11. Repeaters and long lines

A relay can carry a signal onward. At a mid-point station the incoming line's weak current works the coil of relay R1; R1's contacts switch a fresh local battery into the next section, so the next section starts at full strength:

```
  Section 1 (from A)                       Section 2 (to C)

  line from A --[ coil of R1 ]--+          local battery
                                |           +----||----+
                             earth          |           |
                                            +--[R1 contacts]--line to C
                                            |
                                          earth
```

To pass messages both ways, a second relay R2 reverses the path, and a hand switch lets only one direction work at a time. With both relays active the pair will latch on (the library source section 4.11 says historic button repeaters carried a hand switch for the reason). Rules:

1. Use salvaged telephone relays, 300 ohm class, or make them per section 8.3.
2. House the repeater in a dry hut with a wooden bench, an earth rod, a lightning cutout, a sounder (so the operator hears what passes) and a log book.
3. The local battery needs charging, about 0.5 to 1 W [UNVERIFIED]; use a small panel or a hand crank (chapter 6; A09).
4. Test each section on its own, then the pair. Log the pull-in and drop-out currents of each relay.
5. A repeater chain has the same reliability problem as the relay line of chapter 2: every extra station is another place for a fault. Add repeaters only where the current table shows the current falling to under three times pull-in.

## 12. Telephone and voice lines

A local-battery telephone (library P2.6: battery, carbon microphone, induction coil, earpiece, hand-cranked magneto and bell) needs no key skill and reaches several kilometres on good two-wire copper [UNVERIFIED]. Keep it off power poles and protect it as in section 13.

## 13. Lightning and mains protection

### 13.1 What can happen

A direct strike carries a peak of about 30 kA [UNVERIFIED]; D04 ch 8 section 16.1 notes that across a 25 ohm rod that is about 750 kV, and that a 10 m straight conductor with 1 microhenry per metre and a rise of 15 kA per microsecond rises about 150 kV [UNVERIFIED, both from memory in D04]. A strike 500 m from a 20 km wire still induces a surge that can destroy a relay and kill a person at the key. No arithmetic in this chapter bounds that surge; treat every storm as potentially lethal and pull the line (script M deliberately offers no number).

### 13.2 What protects, and what does not

1. **The lightning switch:** a single-pole, double-throw knife switch at the station; one position joins the line to the instruments, the other joins the line to a good earth with the instruments disconnected. Open it at first thunder; leave it open until 30 minutes after the last thunder.
2. **A spark gap** of a few millimetres between line and earth near the entry helps with small surges only, not a close strike [UNVERIFIED].
3. **A short, thick, straight earth lead** from the arrester to its own earth rod, kept away from the instrument wiring (D04 ch 8 sections 12 and 16).
4. **A lightning rod** above a station mast gives only partial protection, a cone of base radius about equal to its height; 6 AWG copper or better, straight down to its own earth, a metre from other wiring (D04 ch 8 section 16.3).

A diode, a fuse (too slow), a tall pole by the door or an unconnected earth do not protect.

### 13.3 Storm drill and mains contact

Practise each season: at first thunder the operator says "thunder", opens the switch and logs the time; the other end is told by the previous message or by courier, not by a last key. If the line comes near a power line, stop, stay 10 m away, open the lightning switch and tell a line worker. A fallen power wire across a telegraph line puts mains voltage on every instrument.

## 14. Maintenance, patrol and the station log

Walk the line after each storm and spring thaw. Wipe insulators (dust, soot and bird droppings leak) and replace cracked ones. Re-solder green joints. Measure each earth in summer and winter. Charge batteries and check electrolyte (D04 ch 4 section 9). Clean contacts with a fine file or paper, no oil. Test the lightning switch monthly in the storm season. Keep spares: a relay, key, sounder, 100 m of wire, 10 insulators per 10 km, fuses. Keep the log: date, time, operator, message numbers, line current, faults, repairs. For winter, the library's pass 5 cold-start table points an intermittent line on cold mornings to contraction, cold joints or loose clamps [UNVERIFIED].

## 15. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| No clicks, line current zero | Break in the line, open closer, dead battery, blown fuse | Check closers, fuse, battery; test the line in sections from each end with a lamp |
| Weak clicks, line current low | High-resistance joint, wet insulators, low battery, poor earth | Measure the current against the section 6 table; wipe insulators; re-solder joints; test the battery under load |
| Current right, no click | Relay or sounder out of adjustment; contacts dirty | Adjust gap and spring; clean contacts |
| Sounder will not release | Residual magnetism, spring too weak, contacts stuck | Residual pin (8.4); stiffer spring |
| Dots run together | Diode across the line relay (8.5) or key too slow | Remove the diode or add a series resistor; slow the sending |
| Worse in wet weather | Leaking insulators or wet poles | Wipe or replace insulators; section 6.5; halve range estimate |
| Worse on cold mornings | Contraction, cold joints, frozen earth | Check sag, joints and earth in winter (section 9) |
| Clicks on the line during a storm | Induced surge | Open the lightning switch; stop work |
| Burnt key contacts | No spark quench | Fit the capacitor and resistor (8.5) |
| Line works one way only | Repeater switch set one way; one relay out of adjustment | Test each direction separately |
| Another station is heard sending but yours is not | Both stations sending; closed-circuit working broken | Agree who breaks in; check closers |
| Message numbers jump | Lost message | Chapter 3 section 4.3: ask for the missing number |

## 16. Quick-reference table

| Item | Value | Basis |
|---|---|---|
| Steel 4.0 mm | 11.9 ohm/km; 98.6 kg/km | Script A; resistivity [UNVERIFIED] |
| Steel 2.5 mm | 30.6 ohm/km; 38.5 kg/km | Script A |
| Copper 4.0 mm | 1.37 ohm/km | Script A |
| Max line, 30 mA, 4 mm steel | 6.7 km at 12 V; 40 km at 24 V; 107 km at 48 V | Script C |
| Max line, 30 mA, 2.5 mm steel | 2.6 km at 12 V; 16 km at 24 V; 42 km at 48 V | Script C |
| 20 km, 4 mm, 24 V, two 300 ohm relays | 859 ohm; 27.9 mA | Script D |
| Wet; labour; pull-in margin | halve lengths when wet; 6 to 10 poles per crew-day [UNVERIFIED]; at least 3 times pull-in | Library |
| Never | mix open and closed working; string on a mains pole; key in a storm; climb alone | Sections 2 and 7 |

## 17. Figure list (for the illustrator)

- D08-F24: closed-circuit two-station diagram, with the current path traced.
- D08-F25: hand key, side view, with dimensions and the closer.
- D08-F26: sounder and relay, side view: coil, core, armature, residual pin, stops.
- D08-F27: repeater: relay R1 coil in the line, contacts switching a local battery, with the direction switch.
- D08-F28: pole, insulator and tie; Western Union splice steps.
- D08-F29: current against line length for the six cases of 6.2.
- D08-F30: lightning switch and spark gap at station entry, separate earth.
- D08-F31: sag and contraction of a 50 m span, summer and hard frost.

## 18. Sources, verification notes and unchecked items

Sources used (by file and section; no external lookups were made for this chapter):

- [B1] `central-alberta-library/v09-c03-electronics-computing.md` sections 4.1 to 4.4, 4.9 to 4.11, 4.13 and 4.14 (telegraph line, closed-circuit working, sounder and relay, network design, mistakes, worked example, key, station checklist); used as an unchecked design source.
- [B2] `central-alberta-library/v09-c03-electronics-computing-pass2-addendum.md` sections P2.0 (errors found), P2.5 (corrected steel constants, current tables, bill of materials, telegraph against radio) and P2.6 (telephone); pass 3 section P3.6 and P3.7 (telephone lightning, key and sounder drawings, the residual pin); pass 4 section P4.4 (batteries for closed-circuit working); pass 5 (cold-start faults, station log).
- [D1] D04 ch 1, 2, 3, 4 and 8 (safety, wire, joints, meters, cells, lines, earthing and lightning; every D04 figure carries D04's own [UNVERIFIED] status).
- [D2] D08 ch 1, 2 and 3 (Morse timing, station roster, message form, check digits, authentication).

Checked by script (`calc/ch04_calc.py`, run 2026-12-05): wire table, current and maximum-length tables (the library's P2.5.2 tables reproduced to within 1 mA in one cell), the worked example, the lumped-leak model, contraction and sag, pole and wire counts, battery draw, coil table, spark-quench energy, Morse unit times, earth-rod resistance (D04 ch 8 values reproduced for 30, 100 and 1 000 ohm m), thunder distance.

[UNVERIFIED] list (for X18): steel resistivity and its range; steel and copper density and expansion coefficients; insulator leakage values; the 40 to 100 ampere-turn range; the drop-out ratio; the assumed 1 henry relay inductance; all pole depths, heights, spans, clearances, weights and labour rates; the 100 ohm telegraph earth and tenfold frost rise; the 50 V touch limit and 1 000 ohm body resistance; the 30 km wire-or-radio boundary; the lightning peak current and spark-gap spacing.

Not checked: any physical line, key, relay or sounder; a measured wire resistance; real insulator leakage; ice loading; multi-repeater behaviour; pole load ratings; any right-of-way rule. A line worker, an electrician and a signals practitioner should review sections 2, 9 and 13 before a line is built.

Chapter status: complete draft, written 2026-12-05. Not specialist-reviewed.
