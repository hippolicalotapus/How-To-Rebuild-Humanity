# D04 Chapter 10: Components and circuit construction

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05 by task T6. Not reviewed by an electrician or electronics engineer. Not field tested; no part in this chapter was made, soldered or tested in the writing run. Numbers marked `[UNVERIFIED]` were not checked against a source; see section 21. Every worked number comes from `calc/ch10_calc.py` (output in `calc/ch10_calc.out.txt`); "calc A" to "calc M" are its parts.

How other volumes are cited: A04, A09 by the chapter numbers of their fixed manuscript plans where given, otherwise by volume. Chapters of this volume are "ch 1", "ch 2" and so on.

Region: central Alberta: dry winter air (strong static), cold-soak to -30 degrees C, 60 Hz mains. The ripple formulas use f and work at 50 Hz too.

## Purpose and when to use this chapter

Use this chapter when you must **find, test, read, store, make, join and assemble electrical and electronic parts** into a working circuit and a bench power supply. Ch 11 builds active circuits from these parts. The salvage routine (where to go, what to carry) belongs to A09 ch 8; this chapter gives the design and testing that follow it. It does these jobs:

1. Sort a salvage pile by priority (section 5) and test each part (section 6).
2. Read resistor and capacitor markings and choose preferred values (section 7).
3. Reform, test or reject electrolytic capacitors, and discharge stored charge safely (section 8).
4. Store parts so they survive cold, damp and static (section 9).
5. Make resistors, capacitors and inductors from raw materials (section 10).
6. Choose and drive relays, switches and connectors (section 11).
7. Solder, desolder and build on a board or point to point (sections 12 and 13).
8. Rectify, smooth and build a fused, lamp-protected bench supply (section 14).

## 1. Do this first: the bench card

Copy and pin above the bench.

```
BENCH CARD                                place ________  date ______
 1  UNPLUG, THEN DISCHARGE. A capacitor holds charge after
    switch-off. Bleed it through a resistor, then measure (s.8).
 2  CLASS B CHARGE: microwave oven, flash unit, CRT, neon or
    ignition transformer. Do not open. Take outside parts only.
 3  FIRST POWER of a mains device: fuse and lamp limiter, eye
    protection, one hand, stand to the side.
 4  SOLDER: moving air, no food, wash hands (lead). Iron in its
    stand; never lay it down.
 5  EYES ON: electrolytics and batteries can burst.
 6  STATIC: touch bare earthed metal before boards and chips.
 7  COLD PARTS BRING CONDENSATION: warm them sealed before
    powering (s.9).
 8  MAINS VOLTAGE (above 50 V a.c. / 120 V d.c.): trained person,
    second checker, proven isolation (ch 1 s.7).
 9  TEST BEFORE YOU TRUST. A part from a box is a part of unknown
    state; tag it green, amber or red.
10  WHEN UNSURE, DO NOT CONNECT IT TO ANYTHING POWERFUL.
```

**If you do only three things:** discharge before touching; power every unknown mains part through a fuse and lamp limiter; test and tag every part before it goes in the box.

## 2. Safety warnings (read twice)

1. **Stored charge.** A capacitor stores E = C V squared / 2: 100 uF at 400 V holds 8 J, 100 uF at 230 V holds 2.7 J, 1 uF at 2,000 V holds 2 J (calc F). Joules at high voltage burn eyes and hands. Discharge as in section 8.
2. **Mains and above 50 V a.c.** Trained person, second checker, proven isolation. A power supply's primary side is mains even when its output is 5 V.
3. **Class B parts.** Microwave-oven capacitor and transformer, CRT anode, flash-unit capacitors, ignition and neon-sign transformers: do not open; take the chassis, cord, motor, fan and switch only; mark the sealed part "HV - LEAVE". Never discharge a high-voltage capacitor by shorting it with a screwdriver (the arc burns, the part may rebound charge). A CRT can implode; never carry it by the neck (library P5.4.1).
4. **Bursting capacitors.** An old electrolytic reformed or powered wrongly can burst. Eye protection; if it warms, bulges or leaks, discard it.
5. **Lead and flux.** Solder may contain lead; flux fumes irritate. Moving air, no eating, wash hands. Never acid flux on electrical joints (ch 2 section 10.5).
6. **Hot tools.** An iron tip is 350 to 400 degrees C (library); keep it in its stand and switch it off.
7. **Selenium and oxide rectifiers.** Selenium stacks (grey or silver plates in finned stacks) and their fumes are toxic; handle intact units only, do not burn or crush them, and leave the area if a garlic smell appears (library P2.8.2). Do not make selenium rectifiers.
8. **Pickling acids** for copper oxide (section 14.4) burn: eye protection, gloves, D02.
9. **Lithium cells.** Swollen, hot or damaged packs go outdoors; no charging, no puncture (library P5.4.2; ch 4 section 16).
10. **Static** damages many modern chips without visible sign (library section 3.6).

## 3. Prerequisites and cross-references

Ch 1 (Ohm's law, power, series and parallel, capacitor time constant, stored charge), ch 2 (wire sizes, joints, soldering principles, insulation), ch 3 (meter, diode test, bench lamp limiter, capacitor by time constant, insulation tester), ch 5 (inductors, Wheeler formula, transformers, winding), ch 6 (rectifier basics).

Other volumes: A09 ch 8 (salvage routine), A04 (solder, flux, wire drawing), A05 ch 9 (household systems), D05 (workshop tools), D02 (acids), A03 (burns, eye injury).

Used by: ch 9 (power supply for plating, charger), ch 11 (active devices and circuits), ch 12 (fault tables).

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute or how to make it |
|---|---|---|
| Multimeter | digital or needle | continuity buzzer and lamp (ch 3 section 5.7) |
| Soldering iron | 25 to 40 W electric | copper tip heated in a clean fire (ch 2) |
| Solder, flux | resin-core | A04; never acid flux on electrical joints |
| Desoldering | spring sucker, braid | wick from stripped braided copper cable |
| Boards | stripboard, perfboard | salvaged boards; wooden board with nails or screws; terminal strip |
| Capacitor tester | meter with C range | resistor, battery and stopwatch (section 8.2) |
| Bleeder resistor | 10 kohm, 5 W, insulated leads | series of salvaged resistors in a clip lead |
| Storage | steel cans, gasketed lids | ammunition cans, drums; desiccant bag |

## 5. Salvage priorities

**What to take first (library v09-c03 section 3.1).** In this order: multimeters; soldering irons, solder, flux, strippers, pliers; magnet wire (motors, transformers, solenoids, ballasts); transformers; relays and contactors (cars, appliances, panels, elevators); diodes and bridge rectifiers; capacitors; resistors; variable capacitors, coils, headphones, speakers, microphones; tubes; computers and microcontroller boards; batteries and solar charge boards.

| Source | Best parts | Notes |
|---|---|---|
| Telephone exchange, old office system | hundreds of relays, uniselectors, wire, rectifiers | the best relay source; sealed, rated for millions of operations |
| Elevator, industrial cabinets | contactors, timers, relays, push-buttons, fuses | check coil voltage (24, 120, 240 V) |
| Cars, trucks | alternators, relays, fuses, switches | 12 V relays of 30 to 40 A are excellent |
| Computers, adapters | switch-mode supplies, inductors, ferrite, heat sinks, diodes, capacitors | treat capacitors as charged; remove glued lithium cells |
| Microwave ovens | transformer, magnets, fan motor | **do not use the high-voltage section** |

**Triage (library P5.4.3).** Connected to anything? Disconnect at the source, remove batteries. Swelling, hiss, hot or sweet smell, leaks, scorch? Hazardous: outdoors, do not power it. Class B (section 2)? Take outside parts, mark "LEAVE". Cold-soaked? Warm it sealed. Mains-powered? Test only through fuse and lamp limiter. Tag green (works), amber (parts only) or red (scrap or hazard), with date and initials.

**Take the manuals.** A data book or cross-reference is worth more than a box of parts; copy it twice (library section 3.9).

## 6. Testing parts

Meter routine and proving: ch 3 sections 5 and 6. Dead tests with one leg out of circuit.

| Part | Test | Pass | Notes |
|---|---|---|---|
| Resistor | ohms, one leg lifted | within 10 per cent of marking | burnt or cracked: discard |
| Diode, bridge | diode test both ways | one way only, 0.2 to 0.7 V forward | short or open: bad; test each of the four |
| Transformer | ohms each winding | primary tens to hundreds of ohm, secondary few ohm; no short to core or between windings | first power through lamp limiter; hum, heat, smell |
| Relay | coil ohms; energise at rated voltage | 12 V coil about 50 to 400 ohm; click, continuity | pitted contacts: fine file |
| Ceramic or film capacitor | ohms | brief low, then open | open or short: bad |
| Electrolytic | look, then section 8 | no bulge or leak | old ones fail |
| Transistor | diode test, base to each | two junctions, none collector to emitter | sorting only; ch 11 |
| Speaker, phone | ohms | 4 to 32 ohm; click on a battery | |

All pass figures are the library's (v09-c03 section 3.3). Log every part: type, value, source, test, tag colour.

## 7. Reading values

**Resistor colours (calc A).** Black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9; the third band is the multiplier. Brown-black-red is 1 kohm; yellow-violet-orange 47 kohm; red-red-brown 220 ohm; green-blue-yellow 560 kohm. Fourth band: gold 5 per cent, silver 10 per cent, none 20 per cent. If unmarked, measure and write the value on the storage card.

**Preferred values (E12).** 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82, then times 10, 100 and so on; each step is about 1.21 times the last (calc A). For 4 kohm use 3.9 k; for 5 kohm use two 10 k in parallel, or 4.7 k and 330 ohm in series (5.03 kohm).

**Resistor power (calc B).** P = V squared / R: 12 V across 150 ohm is 0.96 W; across 1 kohm 0.144 W; 120 V across 14.4 kohm is 1 W. Choose a rating at least twice the computed dissipation [UNVERIFIED planning rule], and keep the body away from other parts: a resistor at its rating is too hot to touch.

**Small capacitors (calc C).** Three digits: two digits then the number of zeros, in picofarads. 104 is 100,000 pF or 0.1 uF; 103 is 10 nF; 473 is 47 nF; 221 is 220 pF; 102 is 1 nF; 224 is 0.22 uF. A "4n7" marking is 4.7 nF.

## 8. Electrolytic capacitors and stored charge

### 8.1 Reform or replace

Aluminium electrolytics lose their oxide layer when stored unused and dry out with age and heat; prefer film or ceramic where you can. Reforming (library section 3.4 and pass 1 details):

1. Eye protection. Discharge fully.
2. Apply about **25 per cent of the rated voltage through 10 kohm** (calc G: 4 V for a 16 V part, 6.3 V for 25 V, 16 V for 63 V, 88 V for 350 V).
3. Watch the leakage: voltage across the resistor / 10 kohm. 1.0 V across the resistor is 0.1 mA; the library's settling target is under about 0.1 mA for a small part, taking minutes to hours.
4. Step up in quarters (calc G: 4, 8, 12, 16 V for a 16 V part).
5. If it never settles, warms, bulges or leaks, **discard it; it can burst**.

Reforming does not repair a part that has dried out and lost capacitance; only a capacitance test shows that. Never trust an old electrolytic in a supply untested.

### 8.2 Capacitance by time constant

Charge the capacitor from a known source through a known resistor and time it to 63 per cent of the source (5.7 V of a 9 V cell): C = t / R (calc F). With R = 10 kohm and t = 1 s, C = 100 uF; with 10 kohm and 1,000 uF, tau = 10 s, five tau = 50 s. This is the library's rough tester (section 3.8f); ch 3 section 13.4 is the full method.

### 8.3 Discharging (library P5.4.1)

**Class A: supply capacitors up to about 400 V.** Disconnect from power and batteries; confirm with the meter on its highest d.c. range. Use a **10 kohm, 5 W or larger** resistor on insulated leads or in insulated pliers; clip across the terminals and hold for at least five time constants (10 kohm and 1,000 uF: tau 10 s, wait 50 s); one hand only, the other in a pocket. Re-measure. Leave a shorting lead across it while you work. For large banks repeat after ten minutes: some charge returns (dielectric soakage).

**Class B: above about 400 V or unknown.** Do not open. If it must be moved, use a purpose-made probe (at least 100 kohm in a long insulating handle) and a second person who knows the switch and first aid.

**Fit a bleeder.** A resistor across a smoothing capacitor makes the supply safe after switch-off: 10 kohm across 4,700 uF is tau 47 s, five tau 235 s, dissipating 40 mW at 20 V (calc J). Measure the voltage anyway; a bleeder can fail open.

## 9. Sorting, storage and cold

- **Sort** into labelled jars or cans (diodes, relays, resistors by value group); keep a paper inventory.
- **Dry:** a sealed steel can with a rubber gasket and a desiccant bag, parts unplugged and disconnected (library P5.8). An unconnected board in a closed steel can is less exposed to lightning-induced surges and to mice; this is good practice, not a guaranteed shield. One desiccant bag per litre of can [UNVERIFIED planning rule].
- **Not in a roof space or unheated shed** for batteries and drives; boxes 10 cm off the floor; lithium cells away from lead-acid and fuel.
- **Cold-soak rule (library P5.3):** a unit brought from -30 degrees C into a 20 degrees C room at 50 per cent humidity is below the dew point of the room air (about 9 degrees C, [UNVERIFIED]) and will wet inside. Bring it in sealed in a bag or box and leave it unpowered until it reaches room temperature, several hours for a radio or laptop, overnight for a heavy case.
- **Cold behaviour:** insulation goes brittle below about -20 degrees C; warm a cable before bending it. A set that fails only in cold may have one tired electrolytic.
- **Static:** touch earthed metal first; keep chips in foil.
- **Batteries out** of stored equipment (leaks).

## 10. Making passive parts from raw materials

Make parts only when stock is gone. Test every one with the meter and write the value on it.

### 10.1 Capacitors (calc D)

C = e0 x er x A / d, e0 = 8.854 x 10 to the minus 12 F/m. Air er about 1; waxed paper 2 to 3; glass 5 to 8; mica 5 to 7 (library). Overlap area for a given C:

| Capacitor | Dielectric and gap | Overlap area |
|---|---|---|
| 100 pF tuning | air, 1 mm | 112.9 cm squared (six plates, five gaps: 22.6 cm squared each) |
| 365 pF tuning | air, 1 mm | 412 cm squared |
| 1 nF fixed | waxed paper, er 2.5, 0.05 mm | 22.6 cm squared (two foil strips 5 cm wide overlapping 4.5 cm) |
| 10 nF fixed | waxed paper | 226 cm squared |
| 1 nF | glass, er 6, 2 mm | 377 cm squared |

Use stiff aluminium or brass for air-gap plates, an even gap, and a shaft for the moving set. Roll or fold foil and waxed paper and seal in wax. A foil-lined glass jar (Leyden jar) stores charge at high voltage; treat it as in section 8.

### 10.2 Resistors (calc E)

Nichrome 0.2 mm wire is 35.0 ohm per metre (library; resistivity 1.1 ohm mm squared per metre): 100 ohm needs 2.86 m, 1 kohm 28.6 m; 0.3 mm wire is 15.6 ohm per metre. Wind on a ceramic or glass rod, with turns not touching, and mark the value. Copper 0.2 mm wire is only 0.55 ohm per metre, useless as a resistor. A graphite-clay "pencil lead" with a measured resistance serves for rough use; carbon-composition paste is beyond a first workshop (library).

### 10.3 Inductors and chokes

Wind enamelled wire on cardboard, plastic or ceramic. The Wheeler formula, with r the coil radius and l its length in inches, n turns, L in uH (library, calc H): L = r squared x n squared / (9 r + 10 l). One inch radius, 2 inch length, 50 turns gives 86 uH. With a 100 pF capacitor it resonates at f = 159.15 / sqrt(L x C) MHz (L in uH, C in pF): 1.71 MHz; with 365 pF, 0.90 MHz (calc H). Audio chokes need an iron core of stacked laminations from salvaged transformers. Re-insulate damaged enamel with shellac or oil varnish (ch 5 section 7). Ch 5 section 10 designs larger inductors.

### 10.4 Transformers, magnets, headphones

Rewind a transformer rather than winding a new one from nothing (ch 5 section 12). A magnetic headphone is a coil on a permanent magnet by a thin iron diaphragm: about 1,000 to 2,000 turns of 0.05 to 0.1 mm wire give 1 to 2 kohm (library). Magnets come from speakers, microwave ovens, hard drives and motors; rare-earth magnets pinch hard and must be kept from storage media.

## 11. Relays, switches and connectors

**Relay coil (calc I).** Current is V / R: a 12 V, 200 ohm coil takes 60 mA (0.72 W); 12 V, 50 ohm takes 240 mA (2.9 W); 24 V, 400 ohm takes 60 mA (1.4 W). Check coil voltage on salvaged panel relays (24, 120, 240 V). Telephone relays are sealed and rated for millions of operations; automotive relays of 30 to 40 A switch lamps and small motors.

**Coil kick-back.** Opening a coil's current makes a voltage spike (ch 5 section 2). A diode across a d.c. coil, reverse-biased in normal use, clamps it to about 0.7 V above the supply and carries the coil current at opening (60 mA in the 12 V, 200 ohm example). Put one on every coil to save the driver and contacts (ch 11).

**Contacts.** Rate contacts for d.c. inductive loads at about half their a.c. resistive rating [UNVERIFIED]. Pitted contacts: clean with a fine file or burnish; replace silver contacts that have burnt away.

**Switches and connectors.** Test switches for continuity; for mains work use switches rated for the voltage and current, with covered terminals. Connectors: crimp or solder (ch 2 section 10), polarity unmistakable (keyed, coloured, labelled). Never use a plug that can fit a different voltage.

## 12. Soldering and desoldering

Metals and flux are A04's; the joint principles and the rule against acid flux are ch 2 section 10.

**Soldering.** Use resin-core solder, a 25 to 40 W iron (the library), the tip clean and tinned. Clean the pieces bright; make a mechanical join first; heat the joint, not the solder, and add solder to the hot joint; let it cool without moving. A good joint is bright, smooth and concave; dull and balled means cold, reheat. Tin-lead melts at about 183 to 190 degrees C and lead-free at about 217 to 227 degrees C [UNVERIFIED], so lead-free needs a hotter iron. A large joint (a 6 mm terminal) can stall a small iron; use a bigger one [UNVERIFIED]. A cold, small joint of 0.01 ohm at 20 A makes 4.0 W (ch 2 calc L): heavy-current joints are crimped or bolted as well.

**Enamelled wire.** Most polyurethane enamel melts and tins under a 350 to 400 degrees C iron with flux (library P3.6.2): test a sample. Where it does not, scrape with a knife or fine abrasive, never a flame; burning enamel gives irritating fumes.

**Desoldering (library section 3.10).**
1. Reheat with fresh solder to improve flow.
2. Remove the molten solder with a spring sucker or copper braid.
3. Ventilated; lead hazard; no food.
4. No more than about 3 to 5 s per joint on diodes, transistors or ceramic capacitors.
5. Cut rather than desolder cheap large parts; keep leads long.
6. Test every part before it goes in the box. Discharge boards with big capacitors first; keep boards with swollen or leaking capacitors apart.

## 13. Construction: board and point to point

**Layout first.** Draw the circuit, then the layout; keep mains and high-current wiring apart from signal wiring; power wiring short and thick; fuse at the source end.

**Methods.**
- **Terminal strip or wooden board** with screws and washers: for power circuits and first tests; parts are visible and replaceable.
- **Point to point:** parts joined by their leads and short insulated wire, supported by tag strips or standoffs; good for radio work; support every heavy part mechanically.
- **Stripboard or salvaged board:** solder to the copper strips; cut strips with a knife to separate circuits; reuse salvaged boards by lifting parts with braid.

**Copper track (calc L).** A 35 um copper track 1 mm wide has 0.49 ohm per metre, about 4.9 milliohm per centimetre; 2.5 mm wide, 2.0 milliohm per centimetre; 0.5 mm wide, 9.9 milliohm per centimetre [35 um is an assumed foil thickness, UNVERIFIED]. At 1 A over 5 cm of 1 mm track the drop is about 25 mV. Hook-up wire of 0.5 mm squared over a 0.6 m go-and-return run at 1 A is about 21 mV. Negligible for signals, they add up on supply rails at 10 A. Mains clearances on a board are not designed here; keep mains wiring separate and boxed (ch 2).

**Assembly order.** Supply first, tested unloaded; then one stage at a time, testing each; insulation-test the box before power.

## 14. Rectifiers, smoothing and a bench power supply

### 14.1 The rectifier and the smoothing capacitor

A bridge of four diodes changes a.c. to pulsating d.c.; the d.c. peak is 1.414 x rms minus 1.4 V (two diodes in the path). Calc J:

| Secondary | Peak | Bridge d.c. peak | Capacitor rating at 1.5 x |
|---|---|---|---|
| 12 V rms | 17.0 V | 15.6 V | 23 V (use 25 V) |
| 15 V rms | 21.2 V | 19.8 V | 30 V (use 35 V) |
| 18 V rms | 25.5 V | 24.1 V | 36 V (use 50 V) |
| 24 V rms | 33.9 V | 32.5 V | 49 V (use 50 or 63 V) |

The 1.5 x rule is the library's (section 3.8c).

**Ripple.** Full-wave: dV = I / (2 f C) (peak to peak): 1 A with 4,700 uF at 60 Hz gives 1.77 V; with 10,000 uF 0.83 V; 2 A with 4,700 uF 3.55 V. For 1 V ripple at 1 A you need 8,333 uF at 60 Hz or 10,000 uF at 50 Hz. Half-wave doubles the ripple (3.55 V for 1 A, 4,700 uF).

**Loss and rating.** The bridge drops 1.4 V, 1.4 W at 1 A, 4.2 W at 3 A, 14 W at 10 A, so it needs a heat sink beyond about 3 A. Choose diodes at least twice the load current, and a reverse rating at least twice the peak [UNVERIFIED rules; ch 6 section 13 gives the same twice rule]. With capacitor input the secondary current is about 1.8 x the d.c. current [UNVERIFIED]; 1 A d.c. from a 15 V secondary wants 27 VA.

### 14.2 The supply

The library's variable bench supply (v09-c03 section 3.8c) is a 120 V to 12 to 24 V transformer, a bridge, a smoothing capacitor of 1,000 to 4,700 uF rated at least 1.5 x the output, and a series rheostat or pass resistor to set the output, with a fuse and a lamp as load. Keep it simple; every added part can fail.

```
 mains --[fuse]--[switch]--[transformer]--[bridge]--+--+--[rheostat]--> + out
                                                    |  |
                                              [C 2200-4700 uF]  [bleeder 10 kohm]
                                                    |  |
                                                    +--+---------------> - out
```

**Heat in the rheostat (calc J).** A series rheostat is not a regulator; its output sags with load and it burns the difference: 19.8 V in and 12 V out at 1 A is 7.8 W; 5 V out at 1 A, 14.8 W. Use a wire-wound rheostat rated for the power, in free air. Ch 11 gives the regulator.

**Protection.** A fuse in the mains primary (rating just above the primary current, slow-blow for the transformer's inrush) and a second fuse on the output; the case earthed (ch 8 section 12); the primary wiring insulated and out of reach; the box closed. Use as a current limiter a lamp in series with the output: a 12 V lamp of 5 to 25 W limits a short to the lamp's rated current. The supply for a plating cell (ch 9 section 10) or a charger (section 9) takes this form with the series resistance chosen from ch 9 calc F and G.

**Test before connection.** Insulation primary to case (ch 3 section 12); first power through the lamp limiter, nothing connected; measure the d.c. and the ripple (meter on a.c. volts); load with a lamp and measure again; run an hour at full load and feel the transformer and bridge.

### 14.3 Salvaged rectifiers

Keep diodes from supplies, chargers, microwave ovens, alternator rectifier packs, motorcycle regulators and solar-charger boards, with their heat sinks (library P2.8.3); test each (section 6).

### 14.4 Junction test and copper-oxide rectifiers

A junction passes current more easily one way (library P3.8). Series test with a battery, the junction, a 1 k resistor and a meter on mA, once each way: forward over reverse of 5:1 is poor, 20:1 usable for detection, 100:1 good. A charger junction needs tens of mA per cm squared at a few volts and must stand the supply's reverse voltage. Mark the easy direction; run the planned current ten minutes: a junction that heats or loses forward current is failing.

Copper-oxide rectifiers are historical practice, flagged [?] by the library and untested here: a copper disc with a red cuprous-oxide layer and a soft-metal pad passes current one way; each element handles only about 6 V a.c., so 18 V needs three in series (calc J), and at the library's flagged 100 mA per cm squared 1 A needs about 10 cm squared per element. Making one needs a furnace at about 1,000 degrees C [library], pickling in weak acid (section 2), and the test above. It is weak and temperature-sensitive; salvage silicon first. Selenium: not at all.

## 15. Procedure: from salvage to a tested circuit

1. Triage the pile (section 5); tag every part.
2. Test dead parts (section 6); log values; discard the red.
3. Reform or reject electrolytics (section 8); discharge as you go.
4. Sort and store dry (section 9).
5. Choose values from the E12 series (section 7); make any missing passive (section 10).
6. Draw the circuit and layout; build on a board (section 13), supply first.
7. Test insulation; power through fuse and lamp limiter; measure each node against calculation.
8. Add stages one at a time; log the final test readings.

## 16. Failure modes and troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Resistor reads high | burnt, cracked, or tested in circuit | lift one leg; discard if still high |
| Capacitor reads short | failed dielectric | discard |
| Electrolytic warm at reform | internal fault | discard; eye protection |
| Supply hums, fuse blows | shorted diode or capacitor; wrong transformer | lamp limiter; test each part |
| Supply output low, ripple large | capacitor dried out or too small | calc J; replace |
| Supply output fine, collapses on load | transformer undersized; rheostat in series | measure under load; ch 5 |
| Joint cracks, intermittent | cold joint; flexed lead | reheat; support mechanically |

## 17. Maintenance

Per use: iron in its stand, tip tinned. Monthly: re-test stored electrolytics; check desiccant, corrosion and mouse damage. Quarterly: check the store against the inventory (library P5.7). Yearly: re-test the bench supply insulation and bleeder; recalibrate the meter (ch 3). Spares: fuses, iron tip, braid, solder, flux, diodes, a bridge, a bleeder.

## 18. Standard, resource-constrained and emergency variants

- **Standard:** tested, tagged parts on stripboard; a fused, lamp-protected bench supply.
- **Emergency:** a lamp as a limiter, a lamp as a load; a transformer, a bridge of salvaged diodes and a capacitor of any suitable rating for rough d.c. **Do not** use a general electrolytic as a motor run capacitor or an untested one in a mains supply.

## 19. Quick-reference tables

Resistor colours 0 to 9 black to white. E12: 10 12 15 18 22 27 33 39 47 56 68 82. Capacitor code: two digits, zeros, pF. P = V squared / R. tau = R C. C = t / R for 63 per cent. E = C V squared / 2. C = 8.854e-12 er A / d. L (uH) = r squared n squared / (9 r + 10 l), inches. f (MHz) = 159.15 / sqrt(L C), L in uH, C in pF. Ripple dV = I / (2 f C). Bridge d.c. peak = 1.414 Vrms minus 1.4 V.

| Rule | Value | Status |
|---|---|---|
| Resistor rating | 2 x computed power | UNVERIFIED |
| Reform start voltage | 25 per cent of rated | library |
| Reform settling | under about 0.1 mA | library |
| Capacitor rating, supply | at least 1.5 x output | library |
| Diode current and reverse rating | at least 2 x | UNVERIFIED |
| Secondary current, capacitor input | about 1.8 x d.c. | UNVERIFIED |
| Iron | 25 to 40 W; tip 350 to 400 degrees C | library |
| Copper-oxide element | about 6 V a.c. | library, flagged |
| Class A / B discharge | 400 V limit; 10 kohm / 100 kohm | library |

## 20. Figure list

1. Resistor colour-code strip and capacitor codes (section 7).
2. Triage flow for salvaged equipment (section 5).
3. Reforming circuit: supply, 10 kohm resistor, meter (section 8.1).
4. Discharge tool: resistor on insulated leads, held in pliers (section 8.3).
5. Air tuning capacitor: plates, gap, shaft (section 10.1).
6. Coil on a former with the Wheeler dimensions (section 10.3).
7. Relay with coil diode (section 11).
8. Soldered joint: good and cold (section 12).
9. Stripboard with cut strips (section 13).
10. Bench supply schematic with fuses, bleeder and lamp (section 14.2).

## 21. Verification notes

**Sources folded in:** library Vol 9 ch 3 (`central-alberta-library/v09-c03-electronics-computing.md`) sections 3.1, 3.3 to 3.7, 3.9, 3.10 (salvage list and sources, tests, electrolytic reform, storage, static, codes, desoldering), 3.8c and 3.8f (bench supply, capacitor tester), 5.8 (passive parts), 12 (formula card); pass 1 reforming detail; pass 2 P2.8 (rectifiers); pass 3 P3.3, P3.6.2, P3.8 (afternoon card, enamel soldering, junction test); pass 5 P5.3, P5.4, P5.7, P5.8 (cold card, stored charge and lithium, planners, storage). The library's copper-oxide and selenium content is flagged by it and is kept flagged. A04 solder and flux was cited, not read.

**Safety-critical items for the verifier, first:**

1. Section 8.3: the 400 V class boundary, the 10 kohm 5 W bleeder and the five-time-constant rule, from the library and unchecked against another source.
2. Section 14.2: fuse sizing, earthing and current-limit lamp advice are my own and unchecked; the mains primary wiring must be done by a trained person.
3. Section 14.1: the 1.5 x capacitor rule is the library's; diode 2 x rule and the 1.8 x secondary current are my planning figures.
4. Section 8.1: reform start voltage and leakage target are the library's; capacitors can burst.
5. Section 12: solder melting points (my figures), iron tip temperature (library).
6. Section 10.1: dielectric constants are the library's; breakdown of air at about 3 kV per mm is from memory (calc D).
7. Section 13: foil thickness 35 um assumed.
8. Section 9: dew-point figure and desiccant rule are mine.
9. Section 14.5: the oxide-rectifier outline is the library's flagged text, not tested.

**Not done:** making or soldering any part; specialist review; a second person's re-run of the script; a reader walk-through; checking the cross-references to ch 3 section 13.4, ch 5 section 10 and 12, ch 6 section 13 and ch 9 against final text.

Chapter status: complete draft, written 2026-12-05 by task T6. Not specialist-reviewed.
