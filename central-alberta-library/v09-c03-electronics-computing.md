# Volume 9, Chapter 3 — Electronics & Computing Restart

*Part of "How To Rebuild Humanity" — private working copy. Pass 1 + Revision pass 1.*

**What this chapter gives you:** a realistic path from "a few salvaged panels and batteries" (Vol 5 Ch 3) to village-scale power, long-distance signalling (telegraph and radio), reusable electronic parts, preserved knowledge, and finally calculation machines, from slide rules to relay computers.

**What it does not give you:** a way to make modern chips. Integrated circuits need clean rooms, ultra-pure silicon, photochemistry and very precise machines. Nobody will make them in the first generation, perhaps for much longer. **The central advice of this chapter: salvage first, build second, and make the salvage last.**

**Prerequisites:** Vol 5 Ch 3 (solar, batteries, wiring, grounding, lightning, generators), Vol 4 Ch 1–3 and Ch 6 (tools, metalwork, glass and ceramics, chemistry), Vol 7 Ch 1 (mathematics, logarithm tables, slide rule), Vol 7 Ch 2 (physics) and Vol 7 Ch 6 (literacy and records).

**Who does what between chapters (checked against Vol 5 Ch 6 in Revision pass 1):**

| Topic | Lives in | Notes |
|---|---|---|
| Wire telegraph, Morse letter table and timing, crystal set, detectors, tuned-circuit and dipole formulas, radio-hut network design | **This chapter, §4** | Vol 5 Ch 6 points here (§4.2, §4.5, §4.6, §4.7, §4.9). Section numbers in §4 are kept stable for that reason |
| Sound, mirror, flag, beacon and lamp signals; couriers; pigeons | Vol 5 Ch 6 §2–§4 | Not repeated here |
| Salvaged transceivers, transistor regenerative receiver, transistor CW transmitter, antennas and propagation, Morse teaching method, message forms, printing | Vol 5 Ch 6 §5–§9 | This chapter adds the **tube** versions (§5.5–§5.7) and the telegraph repeater (§4.11) |
| Panels, batteries, wiring tables, grounding, lightning, generators, dump loads | Vol 5 Ch 3 | This chapter builds the **village network** on top (§2) |
| Logarithm tables from scratch, slide-rule construction, abacus | Vol 7 Ch 1 §6 | §6 here adds the electrical/mechanical angle and does not replace it |
| Where to find parts, bone yards, reverse engineering | Vol 9 Ch 6 | §3 here adds electronic-specific testing and sorting |
| Radio troubleshooting tree | Vol 10 Ch 4 §9 | |

---

## 0. The 10-Minute Version

1. **Everything in Vol 5 Ch 3 Section 1 applies.** Over 50 V DC and all mains AC can kill. Capacitors, transformers and old TV tubes hold lethal charge after power is off.
2. **A village does not need "the grid."** It needs a small, isolated network (a *microgrid*) of one or two generators and a few kilometres of wire. Do not try to re-energize the old regional grid.
3. **Old lines are suspect.** Treat every old line as live. Do not cut, climb or touch it. Test, inspect and isolate before reconnecting. Never feed power into a line without confirming that nobody is working on it. Use the lock-and-tag routine in §2.12.
4. **Salvage components in bulk, test them, sort them and store them dry.** One drawer of tested diodes, relays and transformers is worth more than a month of improvisation.
5. **Radio and telegraph come before computers.** Moving news and warnings 50 km is worth more than a 3 Hz calculator.
6. **Crystal-radio receivers need no battery.** A telegraph needs only a battery, wire and a coil.
7. **Do not try to make vacuum tubes until you have exhausted salvage.** Tube-making needs good glassblowing, a high-vacuum pump and often mercury (poisonous).
8. **Data on old disks and flash drives is fragile.** Copy what matters onto the best media you can, and print the critical manuals on paper.
9. **A relay computer is possible; a useful one is a major project.** A mechanical calculator or slide rule may serve better.
10. **When unsure, stop and ask.** If you do not know what a part is, do not connect it to anything powerful.

---

## 1. Electrical Safety for This Chapter

Everything in **Vol 5 Ch 3 §1** stands. Additional hazards here:

| Hazard | Where | Rule |
|---|---|---|
| **Stored charge** | Capacitors in power supplies, microwave ovens, CRT televisions, camera flashes, inverter DC links | Discharge through a 10 kΩ, several-watt resistor on an insulated lead, then check with a meter. Do this every time, even on "dead" gear |
| **Mains voltage** | Wall wiring, supplies, generators | Treat as lethal. One hand in pocket. Dry floor. No jewellery |
| **Very high voltage** | CRT anode (about 20–30 kV), microwave transformers (about 2 kV and a lot of current), ignition coils | **Do not open** CRTs or microwave high-voltage sections unless trained. Take only the outer parts |
| **Tube-set voltages** | Plate supplies of radios and amplifiers (about 90–600 V DC) | Lethal. Battery sets at 45–90 V are far safer; still keep one hand away, dry hands, no jewellery |
| **Mercury** | Old switches, thermostats, barometers, mercury vacuum pumps, tilt relays | Toxic vapour and liquid. Work outdoors or with strong ventilation. Never heat. Never vacuum it up. Collect with card and sealed jars. **Avoid unless essential** |
| **Lead and solder fumes** | Soldering, battery work | Ventilate; do not breathe the smoke. Wash hands; no food at the bench |
| **Beryllium oxide** | Ceramic parts in some magnetrons and high-power RF devices | Do not crush, grind or burn. Leave magnetrons intact. *Flag: not all contain it, and you cannot tell by looking* |
| **Glass** | Tube-making, CRT salvage | Implosion. Eye protection and thick gloves. Never hit a CRT |
| **Old oil-filled and old capacitors** | Pole transformers, old bulky capacitors, ballasts | **May contain PCBs** (toxic, persistent). Do not open, burn or handle leaked oil. Leave them. Fluorescent-lamp ballasts made before about 1979 often have a PCB capacitor |
| **Swollen or damaged lithium cells** | Laptop packs, phones, power banks | Puffed pack = internal gas and risk of fire. Take it **outdoors**, set it on bare ground or in a metal pail of sand, do not puncture, charge or press it. Leave it to stand and discard it far from buildings |
| **Fire** | Soldering iron, overloaded wire, lithium cells | Keep a bucket of sand or water near. **Lithium cells: outdoors, in metal, never charge unattended** |
| **Falls** | Poles and towers | Stay on the ground unless trained |
| **Back-feed** | Any generator or inverter wired to a line that other people may be repairing | Isolate and lock the source (§2.12) before anybody climbs |

**Bench rules:**
1. Work on a dry wooden or plastic-topped bench. Keep a clear space.
2. Fit a **fuse** (or a light bulb in series as a "current limiter") on any mains-powered test supply (see the lamp limiter in §3.8).
3. Use **low voltage** (a 12 V battery) for all learning and testing wherever possible.
4. Label every unknown wire and part. Write down what you test.
5. **Two-person rule** for anything above 50 V: one works, one watches, knows the switch and knows first aid for electric shock (Vol 1 Ch 4).
6. **Eye protection** when cutting leads, soldering overhead and when applying power to anything old.

---

## 2. Reviving the Grid at Village Scale

### 2.1 Think "microgrid", not "grid"

The pre-collapse grid was a continental machine, kept at one exact frequency (60 Hz in North America) by thousands of synchronised generators and automatic controls. **You cannot restart that.** What you can do:

- Run **one village** from **one source** (a small hydro, a salvaged engine generator or a wind and solar plus battery system).
- Run the wires **only as far as needed** (a few kilometres at most, and ideally under one).
- Keep it **isolated** ("islanded") from every other source and from the old broken network.

### 2.2 Sizing: what a village actually needs

From Vol 5 Ch 3 §2, a disciplined household uses **200–500 Wh/day**. Example:

- 100 households × 300 Wh/day = 30 kWh/day, about **1.25 kW average**.
- Peaks are higher (evening lights, a workshop motor). Plan for **3–5 kW peak** and avoid running large motors simultaneously.
- Add a **community load** (a clinic, a radio hut, a small workshop, a school, a freezer room). A medical refrigerator or clinic lamp is worth more than any luxury.

*Flag: the figures are planning estimates. Measure real use for a month.*

A power source near this size: a small hydro site with **30 m of head and 0.1 m³/s (100 L/s)** of flow. The ideal power is P = 9.81 × head (m) × flow (m³/s) = 9.81 × 30 × 0.1 ≈ **29 kW**. Real turbine, pipe and generator losses typically leave **about half**, so a working rule is **P (kW) ≈ 5 × head (m) × flow (m³/s)** = 5 × 30 × 0.1 = **about 15 kW** (see Vol 5 Ch 3 §8 and Vol 5 Ch 1 for the machines). *Correction in Revision pass 1: pass 1 wrote the flow in litres per second, which would give a thousand times too much.* A few kW is enough for most villages if loads are disciplined. A 15 kW stream feeds several hundred households at 300 Wh/day only if the stream runs all year; **check winter flow**, because Alberta streams can fall to a trickle or freeze (Vol 5 Ch 1).

### 2.3 Voltage and distance: why you need higher voltage on long runs

Low voltage over distance wastes power and needs enormous wire. Compare delivering **1 kW** over a **1 km** run using 4 mm diameter (about 6 AWG, 12.6 mm²) copper wire, loop resistance about 2.7 Ω (out and back, 2 × 1.37 Ω):

| System | Current | Voltage drop on 1 km loop | Verdict |
|---|---|---|---|
| 12 V DC | 83 A | 225 V (impossible) | Unworkable |
| 48 V DC | 21 A | 56 V | Unworkable |
| 240 V AC | 4.2 A | 11 V (about 4.7 %) | Acceptable |

**Lesson:** use **12–48 V DC inside a house or building** (safe), and **mains-level AC (120/240 V) on the village line** through transformers. Use a **step-up transformer** at the source and **step-down transformers** at the houses where distances exceed a few hundred metres. *Higher distribution voltage means more danger; train the people who touch it.* Section 2.9 gives wire sizes and a longer-distance table.

### 2.4 What to salvage and reuse from the old network

| Item | Reuse | Warning |
|---|---|---|
| **Copper and aluminium line wire** (low voltage service lines) | Village line, coils | Confirm **dead** by testing at both ends; assume back-fed until proven otherwise |
| **Small distribution transformers** (the grey cans on poles, 10–50 kVA) | Step up/down | Oil may contain PCBs; high voltage; **leave unless you are trained** |
| **Dry-type transformers** (inside buildings, welders, microwave ovens, power supplies) | Step up/down, charging | Safe to use once tested; microwave-oven transformers are high voltage |
| **Insulators** (glass, porcelain) | Line support | Re-use; check for cracks |
| **Breakers, fuses, meters, switches** | Protection | Check ratings; DC needs DC-rated parts |
| **Standby and farm generators** | Source | See Vol 5 Ch 3 §7; fuel is the limit |
| **Hydro and wind equipment** | Source | Utility-scale machines are not restartable without trained crews and spares |
| **Rural solar sites and batteries** | Source | See Vol 5 Ch 3 §3 |
| **Ground-fault (GFCI) outlets and breakers** | Shock protection at houses | Test with their own test button; a salvaged GFCI is a life-saver on 120 V circuits (§2.10) |
| **Surge arresters and varistors** | Lightning protection | See Vol 5 Ch 3 §9 |
| **Kilowatt-hour meters** | Fair sharing, load logs | The old spinning-disc type needs no power to register; digital ones need power and may be dead |

### 2.5 Procedure: bring up a small village microgrid

1. **Choose the source** (hydro > solar and battery > engine generator, for sustainability). Use Vol 5 Ch 3.
2. **Map the load.** List each user's needs. Decide who gets power at what times (see the worked example in §2.11).
3. **Survey the route.** Walk the old line. Mark fallen wires, leaning poles, trees on wires, damaged insulators. **Do not touch fallen wires.** Treat as live until you have *isolated both ends* and tested. Keep 10 m (30 ft) away from any down wire.
4. **Isolate the village.** Open the main breaker at the old substation only if you can reach it safely from the ground; otherwise leave the old line untouched and build a new, separate line for the village. **Treat every old line as live: do not cut it, climb to it or touch it.** Lock and tag as in §2.12.
5. **Repair the line.** Replace broken wire, tighten loose connections, replace cracked insulators. Work from the ground with insulated tools where possible.
6. **Build the source house.** Generator, controller, fuses, a main disconnect, a ground rod system (Vol 5 Ch 3 §9), lightning arresters if available.
7. **Install protection at the source:** a main fuse or breaker, plus a **ground-fault** path. At each house: a small fuse box or breaker, a switch, and grounded outlets (§2.10).
8. **Test the dead line** with a meter for shorts between conductors and to ground (continuity, resistance). A short means do not energize. With a **1,000 V insulation tester** (a "megger") the line should read many megohms; without one, a lamp-and-battery or a meter on its highest ohms range will at least catch dead shorts.
9. **Energize from the source, with no loads connected.** Check voltage at the far end.
10. **Add houses one at a time.** Check voltage at each. Watch the generator for overload.
11. **Teach load rules.** Lights and radios have priority. Heaters and large motors only in agreed hours.
12. **Keep a log:** voltage, kWh, faults, repairs. Assign two trained people (primary and backup).

### 2.6 Frequency, voltage and generator control

- **Frequency:** motors and some clocks expect 60 Hz. A small isolated system will wander (about 57–63 Hz is a ±5 % band) as load changes. Most simple loads (lights, heaters, many motors) tolerate ±5 %. **Clocks and some motors will not.** *Flag: sensitive electronics may suffer.* Induction motors run proportionally slower at lower frequency and draw extra current if the *voltage* is not lowered with it: keep volts and hertz moving together (a hydro or engine that slows under load drops both, which is a mild blessing).
- **Governor:** a small hydro or engine needs a way to hold speed as load varies: a throttle governor, or a **ballast (dump) load** that absorbs extra power so the generator sees a constant total load. A dump load (heating element in a water tank) is the simplest and most useful (Vol 5 Ch 3 §8, dump-load sizing). **Size the dump load at least equal to the generator's full rated output**, so that if every user switches off, the generator still sees its full load.
- **Voltage:** a salvaged synchronous alternator with automatic voltage regulator (AVR) holds voltage steady; without it, voltage follows speed and load. Know which you have.
- **Two generators in parallel:** do **not** connect them casually. They must match voltage, frequency and phase before closing the switch. A wrong connection causes violent mechanical shock. *Flag: advanced.* Prefer one generator at a time.

### 2.7 Single-phase versus three-phase

Houses use **single-phase** (two wires + ground). Industry uses three-phase. A salvaged three-phase machine can be run as single-phase at reduced power. Keep the village system single-phase unless you have a three-phase motor that must run.

### 2.8 Common mistakes

- Energizing a long line without checking for shorts.
- Forgetting to isolate from old network → **back-feed** can kill a lineman or burn out your source.
- Using DC for long runs.
- Mixing grounds; no lightning plan (Vol 5 Ch 3 §9).
- Overloading the generator with a motor start (motors draw 3–6 × running current for a second or two).
- Leaving an unattended generator.
- Using "salvaged" wire of unknown rating for the main run (see §2.9).
- Letting one person alone know the layout: draw a one-page line map and keep two copies.

### 2.9 Sizing the line: wire table and a distance table

**Resistance of round wire** (20 °C, resistivities Cu 0.0172, Al 0.0282, Fe 0.10 Ω·mm²/m; checked in Revision pass 1):

| Diameter (mm) | Area (mm²) | Nearest AWG | Cu Ω/km | Al Ω/km | Iron/steel Ω/km |
|---|---|---|---|---|---|
| 1.0 | 0.79 | 18 | 21.9 | 35.9 | 127 |
| 1.6 | 2.0 | 14 | 8.6 | 14.0 | 50 |
| 2.0 | 3.1 | 12 | 5.5 | 9.0 | 32 |
| 2.5 | 4.9 | 10 | 3.5 | 5.7 | 20 |
| 3.0 | 7.1 | 9 | 2.4 | 4.0 | 14 |
| 4.0 | 12.6 | 6 | 1.37 | 2.2 | 8.0 |
| 5.0 | 19.6 | 4 | 0.88 | 1.4 | 5.1 |

Resistance rises about 0.4 % per °C: a hot summer line is about 15 % worse than at 20 °C, a cold one slightly better. Salvaged wire is often a steel-cored aluminium cable (ACSR); its current capacity is set by the aluminium and its strength by the steel. **Never assume**: measure a 100 m coil with a battery, an ammeter and a voltmeter and calculate R = V ÷ I.

**Voltage drop (single-phase, two-wire):** drop (V) = I × 2 × L × ρ ÷ A, where L is one-way length in metres and A is wire area in mm². Aim for **5 % or less** at the farthest house at peak.

**Worked example (copper, 3 kW peak = 12.5 A at 240 V):**

| One-way length | 4 mm² | 10 mm² | 16 mm² | 25 mm² |
|---|---|---|---|---|
| 500 m | 54 V (22 %) | 21.5 V (9 %) | 13.4 V (5.6 %) | 8.6 V (3.6 %) |
| 1,000 m | 107 V (45 %) | 43 V (18 %) | 27 V (11 %) | 17 V (7 %) |
| 2,000 m | 215 V (90 %) | 86 V (36 %) | 54 V (22 %) | 34 V (14 %) |

**Reading the table:** at 240 V, a 3 kW load 1 km away needs about **25 mm² copper** (5.6 mm diameter) to stay within 7 %: heavy and valuable. Three ways out:

1. **Move the load, not the power.** Cluster the heavy users (workshop, clinic, school) near the source and send only lights and radios (tens of watts) down long branches. Loads of 300 W at 240 V need only 1.25 A, and 4 mm² wire then drops only about 11 V (4.5 %) over 1 km.
2. **Use a higher line voltage with transformers at each end.** At 1,000 V the same 3 kW is 3 A: 4 mm² wire over 2 km drops about 52 V (5 %) and wastes about 155 W. This needs a step-up transformer at the source and step-downs at the houses, insulators rated for the voltage and *trained* people; **treat anything above 600 V as expert-only**. *Flag: a distribution transformer used backwards works as a step-up, but you must know its voltage ratings, and must remember that the primary and secondary windings switch roles.*
3. **Use aluminium** where copper is short. For equal resistance an aluminium wire needs about 1.64 × the copper area, but weighs half as much. Use clean, tightened, anti-oxidant-coated joints; **never join bare aluminium directly to copper outdoors** (corrosion and heating) without a bimetal clamp or a thorough greased bolted joint.

**Line sag and poles:** see Vol 6 Ch 1 (timber) for setting poles and Vol 5 Ch 3 §6 for fusing and wire-current limits. *Flag: check that those chapters give a pole-setting rule; if not, set poles at least 1.2 m deep plus 10 % of their length, and rock-pack or tamp the hole.* Do not exceed the safe current for the wire (Vol 5 Ch 3 §6.2): a thin wire that carries the current without a big voltage drop can still overheat.

### 2.10 Grounding and protection scheme for a village network

*Flag: this is a practical outline, not a code. Have anyone with electrical training (a surviving electrician, line worker or engineer) review it. North American practice is described; the principles hold anywhere.*

**One neutral-to-ground bond per source.** The source (generator or inverter) has a neutral conductor. Bond that neutral to ground at **exactly one point at the source**: the main panel. Do **not** make a second neutral-ground bond at each house sub-panel in a building fed from the same service; one bond per service entrance only. Extra bonds create parallel neutral paths and put current on grounds and pipes.

**Ground electrodes.**

1. **Source:** two or more ground rods (copper-clad or galvanized steel, about 2.4 m (8 ft) long) at least 2 m apart, joined by heavy copper (6 AWG or thicker) to the main panel. North American codes accept one rod if its resistance is 25 Ω or less and require a second rod if it is not; two rods at 6 ft+ spacing are the usual rule. *Flag [?]: confirm against the Canadian Electrical Code if a copy survives.*
2. **Each house:** one rod at the service entrance, bonded to the panel enclosure and neutral bar (the one allowed bond at that building). Metal water pipes and the metal frames of machines bond to the same ground.
3. **Every few poles or at a branch end** on a long line: a rod and an arrester from line to ground (Vol 5 Ch 3 §9). This gives a lightning surge a path other than your house.
4. **Measuring a rod:** a rough check is a **fall-of-potential test**: drive two small probes in a straight line 20 m and 40 m from the rod, pass a few amps of AC (or a battery of known current) between the rod and the far probe, and measure the volts between the rod and the near probe; R = V ÷ I. *Flag [?]: frozen ground can read ten times higher; test in summer and again in winter.* The proper equipment is a ground-resistance tester if you find one.
5. **Improving a poor rod:** drive it deeper; add rods; bury a coil of bare copper wire in damp soil; add a bentonite clay or a salt-and-water trench (corrodes the rod; renew).

**Protection hierarchy (a ladder of fuses, small downstream, larger upstream):**

| Level | Device | Rating rule |
|---|---|---|
| Appliance or lamp circuit | Fuse or breaker | **10–15 A** on 14 AWG; less for lights |
| House service | Main fuse or breaker | Below the capacity of the house wire and **below the branch fuse** |
| Branch line (a group of houses) | Branch fuse or breaker | Larger than the sum of its house fuses used at once but below the line wire's safe current |
| Source | Main breaker | Below generator rating |

The rule: **the device nearest the fault must open first.** A house fault should blow the house fuse and not black out the village. Choose each upstream fuse about twice the rating of the one below it, and test on a bench with a lamp bank before trusting it (§3.8).

**Shock protection at houses.** A ground-fault interrupter (GFCI) opens when the current going out differs from the current coming back by about 5 mA, which is how a person-shaped leak looks. Salvage them and use one on every kitchen, wash-room, workshop and outdoor outlet. Where none survive, **keep voltage low** (12/24 V DC for lights and radios), keep wiring dry, bond metal parts and teach the family never to touch a switch with wet hands.

**Lightning.** Treat the long line as an antenna for surges. Follow Vol 5 Ch 3 §9: arresters at the source and at the ends, short thick ground leads, no metal fences touching the line, a storm drill, and the **30/30 rule** for personnel. After a nearby strike, inspect before reconnecting.

### 2.11 Worked example: a 40-household village

**Step 1: loads (disciplined):**

| Load | Number | Energy per day (Wh) | Notes |
|---|---|---|---|
| Household (3 LED lamps 5 W × 4 h, radio, phone charge) | 40 | 40 × 300 = 12,000 | Vol 5 Ch 3 §2 |
| Clinic (vaccine-style refrigerator ~50 W average, 3 lamps, 30 W for tools, 2 h) | 1 | about 1,600 | The refrigerator is the priority |
| School (lamps 4 h, one laptop for lessons) | 1 | about 400 | |
| Radio hut (receiver, 10 W transmit-equivalent 20 min) | 1 | about 100 | A separate battery bank, always available |
| Workshop (one 1 kW motor for 1 h, a grinder, lights) | 1 | about 1,400 | Scheduled midday |
| Street/path lights (6 LEDs × 5 W × 10 h) | 6 | 300 | |
| **Total** | | **about 15.8 kWh/day** | **about 0.66 kW average** |

**Step 2: peak.** Evening lamps and radios (40 × 40 W = 1.6 kW), clinic (0.2 kW), a school (0.1 kW): **about 2 kW at 19:00**. A workshop motor start (3–6 × 1 kW for a couple of seconds) must never coincide with the evening peak. **Plan for a 3–5 kW generator** and a dump load of the same size.

**Step 3: source.** A 5 kW hydro (about 17 m head, 60 L/s from the rule in §2.2: 5 × 17 × 0.06 ≈ 5 kW) would carry the whole village day and night. If you have only solar plus a battery: 15.8 kWh ÷ 0.8 (battery and inverter losses) ≈ 20 kWh/day, which at 3 full-sun hours in December in central Alberta needs about 6.6 kW of panels (Vol 5 Ch 3 §2.3 for the sun-hour table). *Flag: that is a large field and a large battery; it is the dark months that set the design. Hydro or a wood-gas or biogas engine can fill the winter.*

**Step 4: load schedule (example):**

| Time | Allowed | Not allowed |
|---|---|---|
| 05:00–08:00 | Lights, radios, refrigerators, pumps | Welders, heaters, large motors |
| 08:00–11:00 | Normal use; school lamps | Heaters |
| 11:00–13:00 | **Workshop window** (large motors, grinder, charging) | |
| 13:00–17:00 | Battery charging, laundry pumps, sawmill motor (if hydro or generator has surplus) | |
| 17:00–22:00 | **Evening peak:** lights, radios, clinic, school only | Motors, heaters, chargers beyond 5 W |
| 22:00–05:00 | Refrigerators, radio hut, minimal lamps | Everything else |

**Step 5: load shedding.** Install a simple "load-shed" switch bank at the source so the operator can drop, in order: (1) workshop feeder, (2) street lights, (3) school, (4) half the village (alternate by feeder). The clinic and radio hut stay last. *A feeder is just a separate fused branch line.* Teach the rule **"the lights flicker and the generator note drops: shed first, ask later."**

**Step 6: logs.** Record each morning: battery volts or generator hours, kWh used, faults. Compare the month's use with the plan and adjust the schedule.

### 2.12 Lock-and-tag isolation routine (back-feed prevention)

Back-feed occurs when a generator, inverter or solar array pushes power onto a line that workers believe is dead. It kills linemen. **Every line job follows this order:**

1. **Announce** the job to the operator and a second person. Write it in the log.
2. **Open** the main disconnect at the source, and any inverter or generator switch.
3. **Lock** it open with a padlock; the worker who will climb keeps the key. **Tag** with name, date and "DO NOT CLOSE".
4. **Test** that the line is dead with a meter or a lamp, between each conductor and ground and between conductors. Test the meter on a known live source before and after (so you know it works).
5. **Ground** the line with a short, thick wire clamped from each conductor to earth on both sides of the work, if you have clamps and the training (for low-voltage lines a bonded jumper). *Flag: for lines above 600 V, only trained crews.*
6. **Work.** One person on the ground watching and holding the key.
7. **Clear:** remove grounds first, then tools, then people, count heads.
8. **Remove the lock** (key holder only) and close the switch only after the operator says "line clear".

### 2.13 Common mistakes (micro-grid additions)

- Connecting a "free" salvaged 120/240 V transformer backward without checking its voltage rating.
- Using a generator's neutral and ground bonded at the source **and** at every house.
- Forgetting a dump load, so the turbine over-speeds when everyone switches off.
- Running the clinic refrigerator on the same circuit as the workshop motor.
- Believing a wire "is dead" because it is old.

---

## 3. Salvaging and Testing Components

### 3.1 What to salvage first (priority list)

| Priority | Item | Why |
|---|---|---|
| 1 | **Multimeter(s)** | Everything depends on measuring |
| 2 | **Soldering irons, solder, flux, wire strippers, pliers** | Make and repair joints |
| 3 | **Magnet wire** (motors, transformers, solenoids, ballasts) | Coils, relays, telegraph |
| 4 | **Transformers** | Voltage conversion |
| 5 | **Relays and contactors** (cars, appliances, industrial panels, elevators) | Telegraph, logic, computing |
| 6 | **Diodes and rectifier bridges** | Charging, radio |
| 7 | **Capacitors** (see 3.4) | Tuning, filtering |
| 8 | **Resistors** | Everywhere |
| 9 | **Variable capacitors, tuning coils, headphones, speakers, microphones** | Radio and audio |
| 10 | **Vacuum tubes** (old radios, amplifiers, TVs) | Radio, amplification |
| 11 | **Laptops, tablets, single-board computers, microcontroller boards** | Computing, libraries |
| 12 | **Batteries, solar charge boards** | Power |

**Where:** appliance shops, power stations and substations (careful), telephone exchanges, radio and TV towers and stations, schools and labs, auto shops, industrial plants, railway signal boxes, hospitals, repair shops, recycling yards, farm equipment.

**What each source gives (for planning a salvage run):**

| Source | Best parts | Notes |
|---|---|---|
| Telephone exchange or old office phone system | Hundreds of **relays** (some sealed), uniselector rotary switches, wire, lead-acid batteries, rectifiers | Old exchanges are the single best relay source; relays are small, sealed in dust covers, and made for millions of operations |
| Elevator and industrial control cabinets | Contactors, timers, relays, push-buttons, fuses, large wire | Check contactor coil voltage (24 V, 120 V or 240 V) |
| Washing machines, dryers, fridges | Motors (induction and universal), timers, thermostats, relays, magnet wire | Fridge compressors can be re-used as vacuum or air pumps (§5.2) |
| Radios, record players, TV sets | Tubes, variable capacitors, transformers, speakers, headphone jacks, crystals | Older sets have the best parts; keep the **chassis** for the tube sockets |
| Cars and trucks | Alternators (generators), relays, fuses, 12 V switches, wire loom, batteries | Automotive relays are 12 V, 30–40 A: excellent for logic and power switching |
| Computers, TVs, power adapters | Switch-mode power supplies, inductors, ferrite cores, heat sinks, diodes, large capacitors | Treat charged capacitors as live; remove glued lithium cells |
| Microwave ovens | Transformer, magnet(s), fan motor, high-voltage diode and capacitor | **Do not use the high-voltage section**; the magnets and fan are safe once the capacitor is discharged |
| Solar garden lights, calculators | Small panels, LEDs, rechargeable cells | Low value but plentiful |
| Hospitals, labs | Microscopes, meters, vacuum pumps, centrifuges, oscilloscopes | The oscilloscope and signal generator are priceless (§3.8) |

### 3.2 Multimeter basics

1. **DC volts** across the part or source (set range above expected).
2. **AC volts** only when you must; mains is dangerous. **Probes in the right sockets** and the right range before touching.
3. **Resistance (Ω):** part must be **unpowered and isolated** (one leg out of circuit).
4. **Continuity:** beeper or low ohms; a wire reads near 0 Ω.
5. **Current (A):** meter goes **in series**. **Never** connect an ammeter across a battery or mains (instant short). Use the 10 A socket for big currents.
6. **Diode test:** forward gives 0.2–0.7 V (silicon diode 0.5–0.7 V; germanium and Schottky lower); reverse reads "OL".

**No meter?** A **continuity tester** from a 4.5–6 V battery and a small lamp, or a battery and a buzzer, does a lot. For voltage, an LED with a resistor (about 1 kΩ per 12 V) indicates polarity and rough level.

**Check the meter itself.** A meter that reads wrong is worse than none. Test it on: a fresh alkaline cell (about 1.5 V; check with a second meter if there is one), a lead-acid battery near 12.6 V when full, a known 1 kΩ resistor, a short wire (0 Ω). Replace the internal battery and fuse, and spare fuses are a priority salvage item. An old **analogue (needle) meter** needs no battery for volts and still works after decades; keep one.

### 3.3 Testing common parts (table)

| Part | Quick test | Pass | Notes |
|---|---|---|---|
| **Resistor** | Ohms, one leg unsoldered | Within ±10 % of colour code | Burnt or cracked bodies: discard. Colour code: black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9; the third band is the multiplier |
| **Diode** | Diode test both ways | Conducts one way only | Bad: both ways conduct (shorted) or neither (open) |
| **Bridge rectifier** | Test the four diodes | As above | |
| **Transformer** | Ohms across each winding | Primary tens to hundreds Ω; secondary a few Ω; no short to core or between windings (infinite) | Power a mains transformer **only through a fuse and a lamp in series** (§3.8); look for hum, heat, smell. Never touch the leads of the unknown side |
| **Relay** | Coil ohms; energise with rated voltage; check contacts click and continuity | Coil near rated (12 V relay about 50–400 Ω) | Burnt, pitted contacts: clean with a fine file |
| **Capacitor (non-electrolytic: ceramic, film)** | Ohms: should show brief low then infinity | Open or short = bad | Most last very long |
| **Electrolytic capacitor** | Bulges, leaks, ESR high | Look first | **Likely failed after a decade or two**, especially in heat. See 3.4 |
| **Inductor/coil** | Ohms | Continuity (low Ω) | |
| **Switch** | Continuity | Clean contacts | |
| **Transistor** | Diode-test between the three legs (base to collector, base to emitter) | Two diode-like junctions, none between collector and emitter | Good for sorting; not a full test |
| **LED** | Diode test with a 3 V battery and a resistor | Lights | |
| **Vacuum tube** | Check filament continuity with ohms (0–200 Ω) and look for a cloudy "silver" patch inside (air has got in) | Continuity; no white or silver deposit | A real test needs a tube tester or a working radio |
| **Speaker or headphone** | Ohms | 4–32 Ω typical; a click on touching a battery | |

### 3.4 Electrolytic capacitors: reform or replace

Aluminium electrolytic capacitors dry out and lose their insulating oxide layer when stored unused. Reforming can revive some:

1. Discharge fully.
2. Apply **a low voltage (well under the rating) through a 1 kΩ–10 kΩ resistor**; watch the leakage current fall.
3. Raise slowly toward the rated voltage over hours.
4. If it warms, bulges or leaks, **discard it. It can burst.**

**Rule:** never trust an old electrolytic in a power supply without testing. Prefer film and ceramic capacitors where you can.

**Reforming details (added in Revision pass 1).** Wear eye protection. Set the supply to about 25 % of the rated voltage, with a 10 kΩ series resistor; leave until the leakage (voltage across the resistor ÷ 10 kΩ) falls to under about 0.1 mA for a small capacitor, which can take minutes to hours. Step up in quarters. A capacitor that never settles, or that gets warm, is finished. Reforming does **not** repair a capacitor that has dried out internally (its capacitance has fallen), which a capacitance meter would show and a plain multimeter cannot.

### 3.5 Sorting and storage

- Sort into **labelled jars or cans** (diodes, relays, 1/4 W resistors by value group).
- Keep **dry**: a sealed box with silica gel or a little dry ash, away from damp; avoid freezing damp.
- Keep tubes in **padded boxes**; keep magnets away from electronics.
- **Inventory sheet** on paper. Know what you have.
- Do not store electronics with batteries installed (leaks).

### 3.6 Static electricity

Dry Alberta winters generate strong static. Touch a grounded metal object before handling circuit boards. Store chips in foil or foil-lined paper. *Flag: many modern chips are badly damaged by static even when they appear fine.*

### 3.7 Common mistakes

- Testing resistors while they are in a circuit.
- Using meter on current range across a battery.
- Trusting old electrolytics.
- Throwing away "useless" modern boards (a rich source of diodes, inductors, connectors and magnets).
- Hoarding without recording.

### 3.8 The salvage bench: tools you can build from parts

You can make a surprising amount of test gear from parts in §3.1.

**(a) Lamp limiter (series-lamp tester).** A 60–100 W incandescent bulb in series with the live lead of a mains test point. If the unit under test is shorted, the lamp glows brightly and the current stays near 0.5–1 A (instead of tripping the supply or burning the unit); if it is healthy it draws little and the lamp is dim. Use it for first power-up of every salvaged mains device (radios, transformers, power supplies, motors). On 120 V, a 100 W lamp passes about 0.8 A at full brightness.

```
 mains hot ---[ switch ]---[ lamp 60-100 W ]---+--- device under test --- mains neutral
                                               (all in an insulated box with a fuse)
```

**(b) Continuity buzzer.** A 4.5 V pack, a buzzer or a small lamp, two test leads. Series-connect them; touch the leads together to confirm.

**(c) Variable bench supply from a salvaged transformer.** A 120 V : 12–24 V transformer, a bridge (four diodes) and a smoothing capacitor (1,000–4,700 µF, rated at least 1.5 × the output) gives rough DC. A series rheostat or a power resistor ("pass resistor") sets the output. Add a fuse, and a lamp as the load. Keep it simple: every added part is one that can fail.

```
 mains --[fuse]--[transformer 120V -> ~15 V AC]--[bridge of 4 diodes]--+--+--[rheostat]--> + output
                                                                       |  |
                                                                    [C 2200 uF]   (cathode "+" side to bridge +)
                                                                       |  |
                                                                       +--+---------------------------> - output
```

**(d) Signal tracer and audio test.** An audio transformer or a headphone plus a series capacitor (0.1 µF) lets you hear a signal from an oscillator or radio stage: touch the probe along the chain to see where the sound stops.

**(e) A resistor-tolerance and sorting jig.** A battery, a known 1 kΩ resistor, and a meter: measure voltage across the unknown in a divider; or simply read ohms and write it on a card.

**(f) Capacitor tester (rough).** Charge through a known resistor from a 9 V battery and time the voltage rise to 63 % (about 5.7 V): **C = t ÷ R** (t in seconds, R in ohms; C in farads). For 100 µF with 10 kΩ, t = 1 s. A stopwatch (or a pendulum counting, Vol 7 Ch 1) is enough.

**(g) Oscilloscope and signal generator.** If you find a working oscilloscope (especially an old CRT type), **guard it as the most valuable single instrument**: it shows the shape of signals and lets you tune radio stages and check relay timing. Leave its case on; its supply contains lethal voltages.

### 3.9 Reading component values: codes and preferred values

**Resistor preferred values (E12 series, each decade):** 10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82 (then ×10, ×100 ...). If a part is not marked, measure it and write the value on the storage card.

**Colour-code examples:** brown-black-red = 1, 0, ×100 = **1.0 kΩ**; yellow-violet-orange = 4, 7, ×1,000 = **47 kΩ**; red-red-brown = 220 Ω. The fourth band: gold ±5 %, silver ±10 %, none ±20 %.

**Small capacitors with three digits:** the first two digits are the value in picofarads and the third is the number of zeros. **104 = 100,000 pF = 0.1 µF; 103 = 10 nF; 473 = 47 nF; 221 = 220 pF.** A "µ" or "n" marking is the value as written (4n7 = 4.7 nF).

**Diodes and transistors:** the case numbers (1N4001, 1N34, 2N3055 and similar) are your passport to substitutes. If a data book survives (an "NTE" or "ECG" cross-reference, a transistor manual, a tube manual), **it is worth more than a box of parts**. Copy it; keep two copies (Vol 7 Ch 6).

### 3.10 Desoldering and re-using parts

1. Heat with a 25–40 W iron, applying fresh solder to improve heat flow; lead-free solder needs a hotter iron.
2. Use a **spring-loaded solder sucker** or copper braid wick to remove the molten solder.
3. Work **ventilated**; solder fumes and flux irritate lungs; lead hazard: no food, wash hands.
4. Do not overheat a part: more than about 3–5 s per joint can destroy diodes, transistors and ceramic capacitors.
5. Cut rather than desolder large, cheap parts (clip the leads, keep them long).
6. Test every desoldered part (§3.3) before it goes into the box.
7. Boards with big capacitors: discharge first. Keep boards with obviously swollen or leaking capacitors apart from good ones.

**Static:** reuse chips only if absolutely necessary and keep them in foil (§3.6).

---

## 4. Telegraph, Radio and Signalling Networks

*This section is about electrical communications. For flags, signal fires, semaphores, couriers and mirror heliographs see Vol 5 Ch 6 §2–§4. For salvaged-transceiver testing, transistor receivers and transmitters, antennas and propagation, Morse teaching and message forms see Vol 5 Ch 6 §5–§8. Do not duplicate; combine them. Section numbers in this section (§4.2, §4.5, §4.6, §4.7, §4.9) are cited by Vol 5 Ch 6 and are kept stable.*

### 4.1 Why start with the telegraph

A telegraph is a battery, wire, a key and a **sounder** (an electromagnet that clicks). It works without vacuum tubes or radio licences, in storms and in the dark. Once a network exists, repeaters and radio can extend it. It is also private: nobody hears it without touching the wire. Its weaknesses are the **wire** (it must be built, guarded and repaired) and **weather** (ice, trees, lightning).

### 4.2 Morse code (International)

| A .- | B -... | C -.-. | D -.. | E . | F ..-. | G --. |
|---|---|---|---|---|---|---|
| H .... | I .. | J .--- | K -.- | L .-.. | M -- | N -. |
| O --- | P .--. | Q --.- | R .-. | S ... | T - | U ..- |
| V ...- | W .-- | X -..- | Y -.-- | Z --.. | | |
| 1 .---- | 2 ..--- | 3 ...-- | 4 ....- | 5 ..... | 6 -.... | 7 --... |
| 8 ---.. | 9 ----. | 0 ----- | | | | |

**Timing:** dot = 1 unit; dash = 3; gap in a letter = 1; between letters = 3; between words = 7. Tip: print this card and nail it above every key. (Teaching method, procedure signals and message forms are in Vol 5 Ch 6 §6.)

*Check in Revision pass 1:* every letter and digit above was re-derived from the standard code; the digits follow the pattern (1 = one dot then four dashes, counting up to five dots at 5, then dashes replace dots).

### 4.3 Building a telegraph line (one-wire, earth return)

**Materials:** a hand key (a spring strip and contact, or a salvaged key; see §4.13), a sounder (see 4.4), a battery (12 V or a few cells, per station), iron or copper wire (2–4 mm), glass or ceramic insulators (or dry wood with oiled cloth), ground rods at each end, a lightning arrester or knife switch.

**How it works (closed-circuit working, the historic American method).** A single battery at one end drives a **continuous current** through the whole line and every station's sounder. Each station has a key wired **in series** with the line and a **closing switch ("circuit closer")** across the key. While nobody is sending, every closer is closed, current flows and all sounders sit pulled in. To send, the operator opens his closer and works his key: breaking and making the circuit makes every sounder on the line click in step. Everyone hears everything.

**Circuit (text diagram, two stations):**

```
 Station A                                        Station B

  +---[battery]---+                                  
  |               |                                  
 ground         [key]=closer across it             [key]=closer across it
 rod A            |                                    |
                [sounder]                           [sounder]
                  |                                    |
                  +------------ line wire ------------+
                                                       |
                                                    ground
                                                    rod B

 Current path: battery -> key A -> sounder A -> line -> sounder B -> key B
               -> ground rod B -> earth -> ground rod A -> battery.
 Rest: all closers closed, current flows, sounders held in.
 Sending: opener opens his closer; each key press makes and breaks the current.
```

*Correction in Revision pass 1:* the pass-1 diagram and its note mixed up open- and closed-circuit working. The text above is the consistent version. **Open-circuit working** (the line is normally dead and each sender closes the circuit with a **local battery at his own station**) is the alternative; it uses less battery but needs a battery at every station. Both work; **choose one and document it**, because stations cannot be mixed.

**Steps:**
1. **Survey the route.** Keep wire out of the reach of livestock and vehicles, and off trees.
2. **Set poles** every 40–60 m (wood, treated with tar or burned at the base), or reuse old power poles. Height 4–5 m over roads, 3 m elsewhere.
3. **Mount insulators**, tie the wire with soft wire, and keep the wire tight enough to avoid sag but with slack for winter contraction. *Correction in Revision pass 1:* in cold weather a wire **shortens**; a 1 km iron span between a summer and a −40 °C winter (a swing of about 60 °C) shrinks by about **0.7 m** (iron: 12 × 10⁻⁶ per °C), a copper span by about 1 m. Tie and sag in **mild** weather so that the coldest day does not snap it or pull poles over; a sag of 1–2 % of span is typical. *Flag: allow extra slack.*
4. **Join wires with a twisted and soldered splice** (a "Western Union splice"), then tape. Joints are the main source of faults (resistance).
5. **Bury ground rods** (Vol 5 Ch 3 §9.3) at each station; wet soil gives a better earth. In winter ground frost raises resistance; extend the rod or add water and salt around it. *Flag: salt is corrosive.* Target below about 25–50 Ω; a telegraph tolerates a poor ground better than a power system does.
6. **Add a lightning protector:** a switch you open in storms, or two close-spaced metal points (a spark gap) between line and earth. Disconnect the line from the instrument during thunderstorms.
7. **Test each section** with a battery and a lamp or meter before joining it.

**Range.** Line resistance sets range. 4 mm iron wire is about 8 Ω per km; 4 mm copper is about 1.4 Ω per km (table in §2.9). A telegraph using high-resistance (tens to hundreds of ohms) sounder coils at 12–24 V can work some tens of kilometres on a good, dry line. **Beyond that, use relays (repeaters).** *Flag: depends on insulation quality; wet insulators leak.* A worked example and range table are in §4.11.

### 4.4 Building a sounder and a relay (same device)

**Materials:** a bobbin with fine magnet wire (see the coil table below), a soft-iron core (a nail or bolt), a springy iron strip (armature) on a hinge, an adjustable stop, a wooden base.

**Steps:**
1. Wind the coil neatly on a bobbin; mark the ends.
2. Mount the core; place the **armature close** (1–2 mm) to the core end.
3. Adjust the **return spring** so that the armature releases when current stops and pulls in when current flows.
4. Set the **stops** so that the click is audible (it needs to strike metal).
5. **To make a relay:** add a pair of contacts that the armature closes. The relay's coil sits in the weak long line; its contacts switch a **local battery** that drives the next line section or sounder.

**Coil data (computed in Revision pass 1; mean turn about 8 cm, so 2,000 turns use about 160 m of wire):**

| Magnet wire | 2,000 turns: resistance | At 12 V: current | Role |
|---|---|---|---|
| 0.30 mm (≈ 30 AWG, area 0.071 mm²) | about 39 Ω | about 300 mA (strong) | **Local sounder** driven from a nearby battery |
| 0.25 mm | about 56 Ω | about 210 mA | Local sounder |
| 0.15 mm | about 155 Ω | about 75 mA | Mid-range |
| 0.10 mm (≈ 38 AWG) | about 350 Ω | about 34 mA | **Line relay** (long, high-resistance line) |

*Correction in Revision pass 1:* pass 1 stated "20–100 mA" for 2,000 turns of 0.2–0.3 mm wire at 6–12 V; the table shows the true currents are several times higher for that wire, and the 20–100 mA range belongs to coils of about 100–600 Ω. **Rule: the coil's resistance and the line's resistance together set the current: I = V ÷ (R_coil + R_line).** What the armature needs is **ampere-turns** (turns × current): a small sounder pulls in at about **40–100 ampere-turns**, for example 2,000 turns × 25 mA = 50 At. *Flag [?]: that range is a working estimate; adjust the armature gap and spring by test.*

**Better still: salvage the coil.** Telephone-exchange relays and railway-signal relays are made for exactly this job, with coils of 100 to 1,000 Ω and contacts good for millions of operations. Test the pull-in current: slowly raise a variable battery voltage through a series resistor; note the current at which it clicks closed (**pull-in**) and at which it opens (**drop-out**, usually about 60–75 % of pull-in). A relay needs about **2–3 × its pull-in current** on the line for a reliable margin.

**Test:** 6–12 V should click it firmly. Always **put a diode across a relay or sounder coil on a DC circuit** (cathode to the positive side) if sparking is a problem at the key; the voltage spike when the coil is switched off can burn the contacts. On a *key* in a long line, use a small capacitor (about 0.1–1 µF) with a 10–50 Ω resistor in series, across the key contacts, to quench sparking (the line current is only tens of milliamperes, but a long line stores energy).

*Relays are also the building block of the computer in Section 7.*

### 4.5 Radio: what is realistic

| Stage | What | Needs | Range |
|---|---|---|---|
| 1 | **Crystal radio receiver** (AM voice, or tone-modulated Morse). *A plain crystal set cannot turn an unmodulated keyed carrier into a tone; you hear only clicks as the carrier starts and stops. To read ordinary CW you need an oscillating detector (the regenerative receiver of Vol 5 Ch 6 §7.2) or a transmitter that modulates its carrier with a tone* | Wire, coil, capacitor, detector, headphone | Hearing only; very local unless a transmitter exists |
| 2 | **Spark/arc transmitter** (historical) | Coil, battery, spark gap | **Do not use**; wide, noisy signals jam everything nearby. *Flag: avoid unless nothing else exists* |
| 3 | **Tube or transistor CW (Morse) transmitter and receiver** | Salvaged tubes or transistors | Tens to thousands of km on shortwave |
| 4 | **Voice (AM/SSB)** | Salvaged amateur or CB radio | Local to long distance |

**Strong recommendation:** **salvage amateur (ham) radios, CB radios, marine, aviation and public-safety radios, antennas and coax**. Test on a low-power supply with a dummy load (a lamp or resistor), following the first-test procedure in Vol 5 Ch 6 §5.1. A salvaged shortwave **transceiver** with battery power will out-perform anything homemade. Also salvage **walkie-talkies**, and keep chargers and battery packs.

### 4.6 Tuned circuits and antennas (the minimum theory)

- **Resonance:** a coil (L) and capacitor (C) tuned: **f = 1 / (2π√(LC))**. Example: L = 240 µH with a 20–365 pF variable capacitor tunes about **0.54 MHz to 2.3 MHz** (the old AM band and a little above). **Handy form:** f (MHz) = 159.15 ÷ √(L (µH) × C (pF)); for 240 µH and 365 pF that gives 159.15 ÷ √87,600 = 0.538 MHz. ✓
- **Wavelength:** λ (m) = 300 / f (MHz). **Half-wave dipole** length ≈ 143 / f (MHz) metres, for example **about 20 m at 7 MHz** (in two 10 m arms).
- **Antenna rule:** longer and higher is better. **Never put an antenna near power lines**; a falling wire can touch them. Keep clear by more than the antenna height plus a margin (Vol 5 Ch 6 §8.2 says 1.5 × mast height).
- **Lightning:** disconnect the antenna and ground the lead in storms (Vol 5 Ch 3 §9).
- **Coil formula for any single-layer air coil** (Wheeler, inches, µH): L ≈ r² n² ÷ (9r + 10l). It is used in Vol 5 Ch 6 §7.1 and in §4.12 below.

### 4.7 Project: crystal-set receiver (no battery)

**Materials:** 15–30 m of wire for antenna, a ground rod or buried metal, a cardboard or plastic tube (about 5 cm diameter × 10 cm), enamelled wire (0.4–0.6 mm), a variable capacitor (salvaged from an old radio; ~20–365 pF) or fixed capacitors, a **detector** (see 4.8), a **high-impedance earphone** (at least 2 kΩ: old crystal or "magnetic" headphones, telephone receiver), connecting wire.

**Circuit:**

```
antenna ---+----------+
           |          |
          coil      (variable
          (L)        capacitor C)
           |          |
           +----+-----+
                |
         detector (diode)
                |
          earphone --- ground
```

(Coil and capacitor in **parallel** form the tuned circuit between antenna and ground. The detector and earphone connect across the tuned circuit; a small fixed capacitor, about 1–10 nF across the earphone, helps.)

**Steps:**
1. **Wind about 80–100 turns** of wire, close-wound, on the tube. Leave leads. *Exact turns depend on your capacitor. Adjust by testing: fewer turns tune higher frequencies.* **Flag: approximate.** *Revision pass 1 checked this with the formula; see §4.12 for a table.*
2. Connect coil and capacitor in parallel.
3. Connect the antenna to the top and the ground to the bottom.
4. Add the detector and the earphone across the tuned circuit.
5. Slowly rotate the capacitor while listening.

**Why it needs a high-impedance earphone:** the power is tiny (microwatts). **8 Ω earbuds will be almost silent** unless you add a small audio transformer (step-up) between detector and earbuds.

**Common problems:** no signal: poor ground or short antenna; weak: wrong coil; hum: near mains lines; wide tuning: add a tap or a second coil.

### 4.8 Detectors you can make without a factory

| Detector | How to make | Notes |
|---|---|---|
| **Galena crystal and "cat's whisker"** | A lump of lead sulphide ore (galena) in a metal cup, with a springy fine wire touching one point | Search for sensitive spots by moving the whisker. Galena is lead-bearing: wash hands. Natural; used about 1900–1930. *Flag: ore sources vary* |
| **Pyrite, silicon, carborundum** | As above | Pyrite works (poorly); old silicon carbide may work too |
| **Copper-oxide rectifier** | Heat a copper sheet in a flame until a black oxide (CuO) forms on the outside, and a red oxide (Cu₂O) next to the metal. **Scrape or rub off the black layer**, leaving the red Cu₂O. Clamp a clean copper or lead pad on the red layer | Weak but real rectification (used in meters). The rectifying junction is the **red Cu₂O to copper**, not the black layer. *Flag: needs experiment* |
| **Rusty-razor-blade/"foxhole radio"** | A pencil lead or safety pin on a blued razor blade | Wartime improvisation; low sensitivity |
| **Salvaged diode** | Use a germanium diode (low turn-on voltage ~0.2 V) from old radios | **Best choice** |

### 4.9 Network design

- **Hub and spokes:** one radio hut per village; each manned at scheduled times (for example, 10:00 and 18:00).
- **Schedules** save power and fix the "who is listening" problem.
- **Message form:** TO, FROM, DATE/TIME, TEXT, SIGNED. Repeat key numbers twice. (Full form and discipline: Vol 5 Ch 6 §6.4–§6.5.)
- **Priorities:** (1) emergencies (fire, flood, illness, danger); (2) harvest, trade and travel notices; (3) personal.
- **Backup:** keep one hand-delivered messenger route and a visual (semaphore/fire) link (Vol 5 Ch 6).
- **Power budget:** a receiver draws about 1 W or less; a low-power transmitter 5–50 W on key-down. Keep a battery and panel dedicated to the radio hut.
- **Wire plus radio:** run the telegraph between neighbouring villages that are close enough (up to about 30 km) and keep radio for the far links and for emergencies; the telegraph is quiet, cheap to run and not heard by strangers.

### 4.10 Telegraph and radio mistakes

- Wet wooden poles used without insulators.
- Joints left twisted and untaped (high resistance, corrosion).
- No ground, or a bad ground.
- Antenna near power lines.
- Operating during lightning.
- No schedule, so nobody listens.
- Mixing open- and closed-circuit working on one line.

### 4.11 Telegraph worked example, range table and repeater

**Worked example (closed-circuit line, relay at the far end).** A 20 km line of 4 mm iron wire (8 Ω/km), earth return through two ground rods (about 10 Ω each), a station line relay of 300 Ω at each end (a low-resistance local sounder of about 50 Ω is driven from the relay's contacts and is not in the line), and 24 V (12 lead-acid cells of 2 V; Vol 5 Ch 3).

| Item | Resistance |
|---|---|
| Line wire, 20 km × 8 Ω/km | 160 Ω |
| Two ground rods | about 20 Ω |
| Relay coils: one per station × 2 | 600 Ω |
| Total | **780 Ω** |

Current = 24 V ÷ 780 Ω = **31 mA**, three times the 10 mA pull-in that a typical 300 Ω relay needs, which is a comfortable margin. (With only one 300 Ω relay in the line and the other end a 50 Ω sounder: total 530 Ω, current 45 mA.)

**Range table (computed in Revision pass 1).** Current in mA through a 4 mm iron line with 20 Ω earth resistance and the stated total coil resistance (one relay, 150 Ω or 300 Ω):

| Voltage | 10 km | 20 km | 40 km | 60 km |
|---|---|---|---|---|
| 12 V, 150 Ω | 48 | 36 | 24.5 | 18.5 |
| 12 V, 300 Ω | 30 | 25 | 19 | 15 |
| 24 V, 300 Ω | 60 | 50 | 37.5 | 30 |
| 48 V, 300 Ω | 120 | 100 | 75 | 60 |

**Maximum line for a 3 × margin.** If the relay pulls in at 10 mA you want 30 mA on the line: R_line max = V ÷ 0.030 − R_coils − R_earth. For 24 V and a 300 Ω relay that is 800 − 300 − 20 = 480 Ω, or about **60 km of 4 mm iron wire** (**about 350 km of 4 mm copper**). For 12 V and 300 Ω: only about 80 Ω, or **10 km of iron**. *Flag [?]: these assume perfect insulation; real lines lose current through wet or dirty insulators, wet poles and trees. Halve the range for a first estimate in wet weather, and clean insulators.* Raising the voltage extends range easily, but it also raises the shock hazard: keep line voltage under about 50 V DC wherever people touch it; above that, enclose and warn.

**Repeater station (a relay carries the signal onward).** At a mid-point station the long incoming line works a relay; the relay's contacts switch a *fresh local battery* into the next section, so the signal is renewed.

```
  Section 1 (from A)                         Section 2 (to C)

  line from A --[ coil of line relay R1 ]--+       local battery
                                           |       +----||----+
                                        ground     |          |
                                                   +--[R1 contacts]--[sounder]--line to C
                                                   |
                                                 ground
```

(R1's coil is in the weak, long line from A and is the only thing that load-limits it; R1's contacts close a separate circuit driven by the **local battery**, which feeds the line toward C at full strength. In practice the repeater station sits between two sections, each of which has its own battery at the sending end. To pass messages **both ways**, build a second repeater (R2) in the opposite direction and provide a **hand switch** so that only one direction works at a time: with both relays active the pair will latch on. Historic "button repeaters" had a hand switch for exactly this reason. *Flag [?]: automatic two-way repeaters existed, but they use more elaborate contact arrangements than are described here.*)

**Repeater construction notes.**
1. Use salvaged telephone relays, or build per §4.4 with fine wire (300 Ω class).
2. Locate it in a dry hut with a **wooden bench**, a ground rod, a lightning cutout and a log book.
3. The local battery needs charging (solar, hydro or hand trickle): about 0.5–1 W is typical.
4. Use a **sounder** at the repeater station so that the operator can hear what passes.

### 4.12 Crystal-set coil table (computed in Revision pass 1)

Coil data: Wheeler formula, 5.0 cm (1.97 in) diameter form, 0.5 mm enamelled wire close-wound (pitch about 0.55 mm), single layer. The tuning range assumes a **20–365 pF** variable capacitor; the right-hand columns add **100 pF** for the antenna and wiring (a long wire adds 50–150 pF, so expect the range to shift **downward**).

| Turns | Winding length | L (µH) | f at 365 pF | f at 20 pF | f at 465 pF (365 + 100) | f at 120 pF (20 + 100) |
|---|---|---|---|---|---|---|
| 40 | 22 mm | 89 | 0.89 MHz | 3.78 MHz | 0.79 MHz | 1.55 MHz |
| 50 | 28 mm | 123 | 0.75 MHz | 3.2 MHz | 0.67 MHz | 1.31 MHz |
| 60 | 33 mm | 160 | 0.66 MHz | 2.8 MHz | 0.58 MHz | 1.15 MHz |
| 70 | 39 mm | 198 | 0.59 MHz | 2.5 MHz | 0.53 MHz | 1.03 MHz |
| 80 | 44 mm | 237 | 0.54 MHz | 2.3 MHz | 0.48 MHz | 0.94 MHz |
| 90 | 50 mm | 277 | 0.50 MHz | 2.1 MHz | 0.44 MHz | 0.87 MHz |
| 100 | 55 mm | 318 | 0.47 MHz | 2.0 MHz | 0.41 MHz | 0.82 MHz |

**Reading the table.** To cover **0.5–1.7 MHz** (the old medium-wave band) with a 20–365 pF capacitor and a typical 100 pF antenna, you need a coil of **about 40–60 turns**; with 80–100 turns the top of the range is only about 1 MHz. The 80–100 turn coil given in §4.7 tunes **0.5–2.3 MHz without an antenna load** and about **0.45–0.9 MHz with one**: a good fit for long-wave beacons and low-frequency stations, but you will miss the high end of the old band. **Always tune a test coil with a receiver or a signal and adjust the turns.** *The table is computed from the formula and not yet measured on a real coil; flag [?].*

**Improving selectivity.** Make a **tapped coil**: attach the antenna to a tap about 10–20 % of the way up from the ground end so the antenna loads the circuit less. Separating the antenna winding (a few turns) from the tuned winding (a **loose-coupled** two-coil design) makes the set sharper and louder. For hearing **only one** station among many, use two tuned stages (a "two-circuit" set).

**Why a crystal set might hear nothing.** After the collapse many broadcast stations may be dead. A crystal set hears only a **strong** AM signal within tens of kilometres (more at night). If no broadcast stations survive, build it as the receiver half of **your own** network: a nearby transmitter (your own, with a key or a microphone) gives a short-range link with nothing but a wire, a coil and a diode.

### 4.13 Building a hand key, and station layout

**A simple key (brass strip type):**
1. Cut a **spring strip** about 10 × 1 cm from brass, bronze or spring steel (hacksaw from a flat sheet), 0.5–1 mm thick.
2. Fix one end to a wooden base with two screws; bend it so that the free end hovers about 2–3 mm above a fixed contact.
3. At the free end fix a **knob** (wood or bone) to press with fingers and thumb; at the contact point solder or rivet **a small silver or copper contact** (a clipped relay contact is best).
4. **Gap:** set the travel to about 0.5–1 mm with a screw stop; adjust the spring so a light touch closes the contacts.
5. Add a **closing switch** across the key (a simple knife-switch of two strips) for closed-circuit working.
6. Mount the key at elbow height so the forearm rests on the table.

**Station layout.** Key to the right of the paper, sounder to the left or in front. Keep a **sounder box** (a hollow wooden box) under the sounder to amplify the click. Log pad, pencil, clock, message forms, a spare fuse, a spare battery lead, a card of Morse and a card of procedure signals. A **lightning switch** by the door of the station that pulls the line off the instrument and onto ground.

### 4.14 Telegraph station checklist and maintenance

- [ ] Line walked after each storm and each spring thaw
- [ ] Insulators wiped (dust, soot, bird droppings leak current)
- [ ] Joints re-tightened and re-soldered if green
- [ ] Ground-rod resistance checked in summer and winter
- [ ] Batteries topped up and charged; electrolyte level checked (Vol 5 Ch 3 §5)
- [ ] Contacts on keys, sounders and relays cleaned with a fine file or paper (no oil)
- [ ] Spare relay, spare key, spare sounder and spare wire in stock
- [ ] Log book: date, time, who, messages, faults, repairs
- [ ] Lightning switch tested; **line disconnected in storms**

---

## 5. Making Vacuum Tubes and Semiconductors from Principles

**Honest warning:** this section describes what is *possible in principle* with an established glass shop, patience and years of practice. It is **not** a quick project. Use salvaged tubes first. *Flag: many figures below are approximate, drawn from historical practice, and need local experiment.*

### 5.1 How a tube works

A **heated cathode** boils off electrons in a vacuum. A positive **plate** (anode) collects them: this is a **diode** (current flows one way only). Adding a **grid** (a fine wire mesh between cathode and plate) lets a small voltage on the grid control a large plate current: a **triode**, which amplifies and oscillates. Tubes made radio, long-distance telephony and the first electronic computers possible.

**Why the vacuum matters.** Electrons must cross the gap without hitting gas molecules; at normal air pressure they would not, and the hot cathode would burn away in oxygen. Gas left in the tube is ionised by the electrons and causes a blue or purple glow, noise and eventual cathode damage. A "hard" tube has good vacuum; a "soft" tube is gassy.

### 5.2 What you would need

| Need | Details |
|---|---|
| **Glass** | Soda-lime or better borosilicate glass; the **leads must match the glass expansion**. Historically: **platinum** wire for soft (soda-lime/lead) glass; **tungsten** or a nickel-iron-cobalt alloy ("Kovar") for hard borosilicate; copper-clad nickel-iron "**Dumet**" wire for soft glass (it is copper outside, with an expansion tuned to the glass). Mismatch cracks the seal. See Vol 4 Ch 3. *Correction in Revision pass 1: pass 1 listed Dumet in a way that read as suitable for all glasses; it is a soft-glass lead-in only* |
| **Glass-working** | A hot flame (a blowpipe or lamp), blowing and sealing skills |
| **Vacuum pump** | A tube needs about **10⁻⁵ Torr (roughly one hundred-millionth of an atmosphere; 1 atm = 760 Torr) or better** for stable operation. Early tubes were "soft" (poor vacuum) and unreliable. A **mercury (Sprengel or Töpler) pump** reaches roughly 10⁻³ to 10⁻⁵ Torr over hours of work. **Mercury is toxic: see warnings.** Salvaged rotary-vane vacuum pumps (from labs, refrigeration service shops) reach about 10⁻³ Torr; a **domestic refrigerator compressor** used as a pump reaches only a rough vacuum (roughly 1 Torr or worse) and is useful for pre-pumping and leak-checking, **not** for tube evacuation. *Correction in Revision pass 1: pass 1 implied that a refrigerator compressor reached a better vacuum than a vane pump.* A high-vacuum tube needs a **two-stage** system: a roughing pump followed by a mercury-diffusion or mercury-displacement pump. *Flag: all approximate* |
| **Cathode material** | Pure tungsten wire (from salvaged bulbs, runs white-hot, inefficient), **thoriated tungsten** (thorium is slightly radioactive: do not grind or inhale), or an **oxide-coated** cathode (barium/strontium carbonates painted on nickel; converted to oxides by heating in vacuum), which gives much more current at lower temperature |
| **Getter** | A small amount of reactive metal (barium or magnesium) flashed inside the tube to absorb leftover gas |
| **Electrodes** | Nickel or molybdenum sheet and fine wire (grid) |
| **Power for heating** | The cathode heater runs on 1.5–6.3 V and about 0.1–1 A |

### 5.3 A realistic ladder (do them in order)

1. **Modify a failed incandescent bulb** to see the "Edison effect": a working bulb with a separate metal plate gives a one-way current when the filament is heated. This is a teaching diode and needs glass already sealed. (**Flag: not practical as a working component.**)
2. **Re-use tubes** from old equipment. Learn their numbers and keep a table of "equivalents" (many types substitute; see §5.5).
3. **Repair** a tube with a broken base or pins: carefully re-solder the pins into the base.
4. **Re-process leaky tubes**: not practical without a pump.
5. **Make a hard-vacuum glass shop** (pump, sealing, test) only if a trained glassblower, lab pump or lamp factory survivor is available.
6. **Build diodes, then triodes**, by sealing glass around electrode stacks, pumping while heating to drive out gas, flashing the getter and then **sealing off**.

**Common failure modes:** air leaks at the seal (the getter turns white); filaments burn out; grids short to the cathode; cathode emission falls (poisoned by air).

### 5.4 Semiconductor reality check

| Device | Feasibility |
|---|---|
| **Natural-crystal detectors** (galena, pyrite): see 4.8 | **Yes** |
| **Copper-oxide and selenium rectifiers** (used until the 1960s) | **Possible**, as a craft (oxide on copper; selenium on aluminium). Selenium compounds are toxic. *Flag: experimental* |
| **Germanium point-contact diodes and transistors** (1940s) | Needs **highly purified germanium** by zone refining, careful doping and delicate contact formation. Extremely demanding but done by small teams with modest equipment in the late 1940s. **Not a first-generation project** |
| **Silicon devices and integrated circuits** | Needs ultra-high purity silicon, controlled atmospheres and photolithography. **Not possible** for generations. **Salvage.** |

**Stage ladder:**
1. **Salvage** every diode, transistor and chip you can; keep them dry; test and sort.
2. **Use natural-crystal detectors** for radio.
3. **Mine and refine** raw materials (ores of copper, tin, lead, silicon (quartz sand), germanium (rare), selenium) only when metallurgy and chemistry (Vol 4 Ch 2, Ch 6) are well developed.
4. **Tube production** is usually *easier than* transistor production for a small society with glass skills.

**Conclusion:** assume **a finite stock of salvaged semiconductors** which must be conserved: use transistors and chips only where nothing else will do (radio, a few computers) and **protect them from static, heat and moisture**.

### 5.5 Tube types: equivalents and heater data

*Flag [?]: compiled from memory of standard receiving-tube data; verify against a tube manual (RCA, GE or Mullard receiving-tube manuals) if one survives. Match **heater voltage**, **heater current** and **pin-out (base)** before substituting; a wrong tube can overheat or fail.*

| Type | What it is | Base | Heater | Rough substitutes |
|---|---|---|---|---|
| **12AX7** | High-gain twin triode (µ ≈ 100) | 9-pin | 12.6 V 0.15 A or 6.3 V 0.3 A (centre-tapped) | ECC83, 7025 |
| **12AU7** | Medium-gain twin triode (µ ≈ 17), good oscillator | 9-pin | 12.6 V 0.15 A or 6.3 V 0.3 A | ECC82, 5814 |
| **12AT7** | Twin triode (µ ≈ 60), RF-friendly | 9-pin | 12.6 V 0.15 A or 6.3 V 0.3 A | ECC81, 6201 |
| **6C4** | Small single triode (RF oscillator) | 7-pin miniature | 6.3 V 0.15 A | EC90 |
| **6J5** | Single triode | Octal | 6.3 V 0.3 A | Half a 6SN7 (not identical) |
| **6SN7** | Twin triode (µ ≈ 20) | Octal | 6.3 V 0.6 A | ECC32 |
| **6SJ7** | Pentode (amplifier/detector) | Octal | 6.3 V 0.3 A | 6J7 family |
| **6AU6** | Miniature pentode | 7-pin miniature | 6.3 V 0.3 A | EF94 |
| **6V6** | Beam-power output (about 4–5 W audio; CW oscillator) | Octal | 6.3 V 0.45 A | 6V6GT |
| **6L6** | Beam-power (up to about 20 W audio; transmitter) | Octal | 6.3 V 0.9 A | 5881 |
| **6AQ5** | Miniature power pentode | 7-pin miniature | 6.3 V 0.45 A | EL90 |
| **EL84** | Power pentode (about 5 W audio) | 9-pin | 6.3 V 0.76 A | 6BQ5 (same tube) |
| **5Y3 / 5U4** | Full-wave rectifiers | Octal | 5 V 2 A / 5 V 3 A | Match the heater current of the transformer |
| **1T4 / 1U4 / 1R5 / 3S4** | Battery-set tubes (RF pentodes, converter, output) | Miniature | **1.4 V** 0.05–0.1 A | Look up pin-out in a manual |

**The heater is the power bill.** A 12AX7 half-heated at 6.3 V × 0.3 A burns **about 1.9 W** to make a stage that draws 0.3 W at the plate. A radio of four tubes burns 4–8 W for heaters alone. **Battery-set tubes (1.4 V filaments, about 0.05 A)** use only about **0.07 W each**, nearly **thirty times less**; if you find old battery portable radios and "farm radios", their tubes are the best choice for a solar-powered radio hut.

**Heater supply options:**
- **6.3 V AC from a small transformer** (the "filament transformer"; or the 6.3 V winding of an old radio power transformer). AC heaters can cause a 60 Hz hum in a sensitive receiver: use DC or "rail" the heater supply to a few volts positive of cathode.
- **6 V lead-acid battery or two 3 V cells, or a 12 V battery with a series resistor** (12.6 V tubes can be heated from 12 V directly).
- Series heaters (the "AC/DC" sets, 12.6 V and 25 V and 35 V types): the whole string of heaters sits across the mains; touching the chassis can **shock**; be careful with these.

**Tube care:**
1. Handle by the glass; keep fingerprints off hot glass.
2. **Warm up** heaters for a minute before applying plate voltage; apply plate voltage last.
3. Tubes last roughly **1,000–10,000 hours**; heaters running at 5–10 % below rated voltage prolong life (some loss of emission). *Flag [?]*.
4. A tube that glows, arcs or shows a white getter patch is dead or gassy.
5. Keep spares in padded boxes; label with the type and the date tested.
6. **Never heat the plate red** unless it is rated for it.

### 5.6 A one-tube regenerative receiver (tube version)

The transistor version is in Vol 5 Ch 6 §7.2; the tube version is more forgiving of salvaged parts and works well with high-impedance headphones. It hears Morse (as a tone when the circuit just oscillates), AM voice and shortwave broadcasts.

**Parts list:**
- 1 triode (6C4, 6J5, half of a 12AU7 or 12AT7) with its socket, wired for 6.3 V heating (§5.5); a **6.3 V heater supply** of 0.3–0.6 A.
- A **plate battery or supply** of **45–90 V DC** (batteries are safest; each 9 V or 22.5 V or 45 V block; ten 9 V cells in series = 90 V). Do not exceed 90 V for the first build.
- Tuned coil **L1** (Vol 5 Ch 6 §7.1 formula) with a **tickler winding L2** of 3–6 turns of the same wire, 3–5 mm from the ground end of L1.
- **C1** tuning capacitor 100–365 pF (or 50–150 pF for HF).
- **C3** regeneration control: variable capacitor, 100–150 pF (or a **potentiometer** of 10–50 kΩ in series with the plate supply for control).
- **C2** grid capacitor 100–200 pF; **R1** grid leak, 2–5 MΩ.
- **RFC** (radio-frequency choke): about 2.5 mH, or 100–200 turns of fine wire on a ferrite or small bobbin.
- **C4** 1–10 nF bypass capacitor across the headphones.
- **Headphones**: high impedance (2 kΩ or more), or an audio transformer (step-up) with low-impedance headphones.
- Antenna 10–20 m of wire, a ground, and a **coupling capacitor** (10–30 pF).

**Circuit (text):**

```
                   +--------- plate (anode) -------+---- tickler L2 ---- C3 (variable) ---+
                   |                               |                                      |
 antenna --[Ca]--+-+ top of L1                    RFC                                   ground
                 | |                                |
                 | C1 (tuning)                     phones +--C4--+
                 | |                                |           |
 grid cap C2 ----+ +--- grid                        +---- B+ ---+ (45-90 V)
                 |      |
                 L1     R1 (2-5 Mohm) to cathode
                 |      |
 ground (cathode, B-, heater return) ---------------------------------+

 Heater: 6.3 V supply across the heater pins.
```

(The tuned circuit L1/C1 connects grid to ground through the grid capacitor C2; R1 leaks the grid charge away. The plate current flows through the tickler, the choke and the headphones to B+; the tickler **feeds back** part of the amplified signal to L1. C3 sets how much RF feedback reaches the tickler: turn it until the circuit just starts to oscillate.)

**Steps:**
1. Wind L1 and L2 for your band (use Vol 5 Ch 6 §7.1 and the table there; for 7 MHz with a 200 pF capacitor about 12 turns on a 25 mm form).
2. Build the circuit on a wooden board; short leads, solid wiring, a metal sheet under the board connected to ground.
3. Check **heater continuity**, then connect the heater supply. The tube will glow (orange or red heater is normal; blue haze inside = gas: stop).
4. Connect B+ with headphones in the plate circuit. **Check polarity.**
5. Slowly increase feedback (C3). A gentle **"plop" or "rushing" noise** means oscillation begins. For **voice**, set feedback just below that point; for **Morse**, set it just above and tune across a signal until a whistle appears.
6. Connect the antenna through the small coupling capacitor; adjust C1 to tune.
7. **Warning on mains-heater sets:** if you use a mains filament transformer, keep the winding insulated and the case dry.

**Troubleshooting:**

| Symptom | Cause | Fix |
|---|---|---|
| No noise at all | No B+, open heater, open phones, no ground | Test each with a meter; the heater should read a few ohms cold |
| No oscillation at any setting | Tickler reversed; too few turns | Swap the tickler leads; add turns |
| Howling, squealing | Too much feedback; poor ground; hand capacitance | Reduce tickler coupling or voltage; shield |
| 60 Hz hum | AC heater | Use a battery for the heater, or a centre-tapped heater winding with a 100 Ω pot to ground |
| Weak signals | Antenna, ground, coil | Longer antenna; check coil Q; low-loss capacitors |
| Frequency drifts | Warm-up and hand capacitance | Wait 10 min; use a long knob; metal case |

### 5.7 Tube power supply and tube-transmitter notes

**Tube supplies are dangerous.** A "B+" of 250–400 V from a rectified mains transformer can kill. Rules:
1. **One hand** only inside the chassis; the other behind your back or in a pocket.
2. **Discharge** capacitors and **wait** after switch-off; fit a **bleeder resistor** (100 kΩ–1 MΩ, a few watts) across the main filter capacitor.
3. Use **insulated tools**, a rubber mat, and a **fuse** (and a lamp limiter at first power-up).
4. Keep a second person within earshot.
5. **Never** touch a tube plate cap or the top of a transmitter tube when powered (this is the high-voltage lead on many tubes).
6. Use **battery supplies of 45–90 V** whenever you can; they are far safer.

**A CW transmitter from tubes.** For the circuit approach (Colpitts or Hartley oscillator keyed in the supply line, crystal control and the dummy-load first test), follow Vol 5 Ch 6 §7.3; the tube version uses a power pentode such as a 6V6, 6AQ5 or 6L6 as the crystal oscillator. Typical results: **2–5 W RF output** at 250–300 V plate voltage, a 6.3 V heater, and **an RF choke in the plate lead**. *Flag [?]: typical values; test and adjust.* **Always:** dummy load first; antenna through a loosely coupled link; no transmitting without a load; lethal supply voltage means a locked, covered box.

### 5.8 Making passive parts from principles

Even without factory parts you can make the **passives** of a radio from common materials.

**(a) Capacitors.** **C = ε₀ εᵣ A ÷ d**, with ε₀ = 8.854 × 10⁻¹² F/m, A the plate overlap area (m²), d the gap (m). **Air** has εᵣ ≈ 1; **waxed paper** εᵣ ≈ 2–3; **glass** 5–8; **mica** 5–7.
- **Air-gap tuning capacitor:** for **100 pF** with a 1 mm gap you need **about 113 cm²** of overlapping plate: for example 6 interleaved plates (3 fixed and 3 moving, giving 5 air gaps) with about 23 cm² of overlap per gap. For **365 pF** with a 1 mm gap: about **410 cm²**. Use stiff aluminium or brass sheet, keep the gap even, and rotate the moving plates on a shaft.
- **Fixed capacitor, waxed paper and foil:** for **1 nF (0.001 µF)** with 0.05 mm waxed paper (εᵣ ≈ 2.5): **about 23 cm²** of foil overlap (two foil strips 5 × 4.6 cm), rolled flat or folded. Seal in wax. Foil from salvaged food or capacitor packaging works.
- **Leyden jar:** a glass jar lined with foil inside and out is a high-voltage capacitor (about 100–500 pF for a small jar). *Not useful in a radio.*

**(b) Resistors.** A **wire-wound resistor** of Nichrome heater wire (0.2 mm wire is about **35 Ω per metre**) wound on a ceramic or glass rod; a graphite-clay "pencil lead" with a measured resistance for rough use; a carbon-composition paste is beyond a first workshop. Measure every one with a meter and mark the value.

**(c) Inductors and RF chokes.** Wind enamelled wire on cardboard, plastic or ceramic forms; use the Wheeler formula (§4.6 and Vol 5 Ch 6 §7.1); to raise L for audio chokes use an iron core (laminations stacked from salvaged transformers). **Insulate** magnet-wire stock with **shellac** or an oil varnish if the enamel is damaged.

**(d) Transformers.** A salvaged mains transformer is better than anything you can wind, but you can **rewind** one: count the turns on the secondary as you unwind it, and wind a new winding with the number of turns you need (turns ∝ volts: for the same core, double the turns, double the volts). Insulate each layer with waxed paper and keep the primary/secondary insulation intact. Vol 5 Ch 3 covers rewinding mistakes.

**(e) Headphones and microphones.** Salvage if possible. A telephone receiver and a carbon microphone were the original telephone elements; a **carbon microphone** is a small box of carbon granules between two metal plates that varies in resistance as a diaphragm presses on it. A **magnetic headphone** is a coil on a permanent magnet next to a thin iron diaphragm: it can be wound from magnet wire (about 1,000–2,000 turns of 0.05–0.1 mm wire gives an impedance of 1–2 kΩ).

**(f) Permanent magnets.** Salvage from speakers, microwave ovens, hard drives and motors. Strong magnets (rare-earth) pinch; keep them away from storage media.

---

## 6. Calculators and Computing Without Electronics

Before electricity can compute, people calculated. These tools need **no power** and survive anything.

*Cross-reference: Vol 7 Ch 1 §6 already builds log tables from scratch, a slide rule and an abacus. This section keeps the slide-rule project and adds the extra material (position table, Napier's bones, difference tables, gear adders) that is not there.*

### 6.1 The practical ladder

| Tool | What it does | Build difficulty |
|---|---|---|
| **Paper and written arithmetic** | Anything, slowly | Very easy: teach to everyone (Vol 7 Ch 6) |
| **Tables** (squares, logarithms, trig, interest) | Fast multiplication and accuracy | Medium: calculation by hand; one person-year for a good table. **Print and preserve any surviving book of tables** |
| **Abacus** | Fast addition and subtraction | Very easy |
| **Napier's bones / multiplication rods** | Multiplication | Easy |
| **Slide rule** | Multiplication, division, roots, logs, trig to 3 digits | Medium (accurate scale printing) |
| **Pascaline-style gear adder** | Add/subtract with carry | Hard but doable (clockmaking) |
| **Stepped-drum or pinwheel calculator** | All four operations | Hard; machine-shop level |
| **Difference engine** | Tabulating polynomials | Very hard; machine tools |

### 6.2 Making a slide rule (project)

**Materials:** three strips of flat, stable wood or plastic (about 25–30 cm long), fine pencil/ink, a ruler, a **log table**, a straight edge, and a clear cursor (a hairline on glass, or a thread).

**Steps:**
1. Make a **fixed body** with two strips and a **sliding strip** between them.
2. Mark **scale C and D** (identical). Position of a number *x* from 1 to 10 is **L × log₁₀(x)** from the left end (where L is the scale length). For L = 25 cm: x = 2 at 7.5 cm, 3 at 11.9 cm, 4 at 15.1 cm, 5 at 17.5 cm, 6 at 19.5 cm, 7 at 21.1 cm, 8 at 22.6 cm, 9 at 23.9 cm and 10 at 25 cm.
3. **Multiply:** put the left 1 of C over the first number on D; read the answer on D under the second number on C. (Place the decimal point by estimate.)
4. **Divide** the reverse way.
5. Test with known products (2 × 3 = 6; 4 × 2.5 = 10).

**Position table for a 25 cm scale (computed in Revision pass 1):**

| x | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.6 | 1.7 | 1.8 | 1.9 |
|---|---|---|---|---|---|---|---|---|---|
| cm | 1.03 | 1.98 | 2.85 | 3.65 | 4.40 | 5.10 | 5.76 | 6.38 | 6.97 |

| x | 2.0 | 2.2 | 2.4 | 2.5 | 2.6 | 2.8 | 3.0 | 3.5 | 4.0 | 4.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| cm | 7.53 | 8.56 | 9.51 | 9.95 | 10.37 | 11.18 | 11.93 | 13.60 | 15.05 | 16.33 |

| x | 5.0 | 5.5 | 6.0 | 6.5 | 7.0 | 7.5 | 8.0 | 8.5 | 9.0 | 9.5 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cm | 17.47 | 18.51 | 19.45 | 20.32 | 21.13 | 21.88 | 22.58 | 23.24 | 23.86 | 24.44 | 25.00 |

**Accuracy:** about 3 significant figures, enough for carpentry, farming, milling and basic engineering. A mistake of 0.2 mm in marking a 25 cm scale is about a 0.2 % error near 1 and 0.04 % near 9.

**Common mistakes:** scales marked from different zero points; a warped slide that sticks; reading the wrong decade (check by rough estimate); marking scales by eye rather than by the table.

*Flag: generating log tables from scratch needs mathematics (series and interpolation). Vol 7 Ch 1 §6.1 gives the method (log 2 = 0.30103, log 3 = 0.47712, log 5 = 0.69897, log 7 = 0.84510 from near-miss powers; then 11 and 13 as 1.04139 and 1.11394). Keep any log table or textbook you find (Vol 7 Ch 2 and Ch 6).*

### 6.3 Mechanical calculators: what is known

- **Gear adders** use toothed wheels (0–9) with a carry mechanism. Principle: one wheel passing from 9 to 0 advances the next by one.
- **Stepped-drum (Leibniz) and pinwheel mechanisms** allowed multiplication by repeated, shifted addition.
- Accuracy depends on **gear cutting**: use Vol 4 Ch 1–2 skills and dividing heads. Salvaged **mechanical cash registers, adding machines and odometers** can be reused or studied: **salvage them for gears and mechanisms**.

### 6.4 Napier's bones (multiplication rods)

**Make:** ten flat wooden or bone rods, each 1 cm wide and 10–12 cm long, plus an "index" rod with the numbers 1–9 down its side. Each rod is labelled at the top with a digit 0–9, and each of the nine cells below shows that digit times 1, 2, 3 ... 9, written as two digits (tens above the diagonal, units below), with a diagonal line splitting every cell.

**Use (worked example: 3,947 × 6):**
1. Lay rods 3, 9, 4, 7 side by side beside the index rod.
2. Read the row for **6**: the cells show 3×6 = 18 → (1 | 8), 9×6 = 54 → (5 | 4), 4×6 = 24 → (2 | 4), 7×6 = 42 → (4 | 2).
3. **Add along the diagonals**, from the right, carrying when a sum exceeds 9: rightmost = 2; next = 4 + 4 = 8; next = 2 + 4 = 6; next = 5 + 8 = 13 → write 3, carry 1; leftmost = 1 + 1 = 2.
4. Read **2 3 6 8 2 = 23,682**. Check: 3,947 × 6 = 23,682 ✓.

For a multi-digit multiplier (such as 3,947 × 56), do each digit and add the shifted results (3,947 × 6 = 23,682; 3,947 × 50 = 197,350; sum = 221,032). **Use:** quick bookkeeping, tax lists and grain ledgers when no tables exist.

### 6.5 Tables by differences (how to build a table by addition only)

Printing a table of squares, cubes or interest by repeated multiplication is slow and error-prone. **The method of differences** builds the table by **adding only**, which is exactly how a difference engine works.

**Example (squares):**

| n | n² | First difference | Second difference |
|---|---|---|---|
| 1 | 1 | | |
| 2 | 4 | 3 | |
| 3 | 9 | 5 | 2 |
| 4 | 16 | 7 | 2 |
| 5 | 25 | 9 | 2 |
| 6 | 36 | 11 | 2 |

The second difference is constant (2). To extend the table: add 2 to the last first difference (11 → 13), add that to the last square (36 + 13 = 49), and repeat. Any **polynomial** of degree *d* has a constant *d*-th difference: squares (d = 2) have a constant second difference, cubes (d = 3) a constant third difference. **Check** every 10 lines by direct multiplication; an error propagates forward. This is why one error ruins a printed table, and why each hand-built table needs a second person to verify it.

### 6.6 Gear adders: the carry mechanism (outline)

A **ten-tooth wheel** (or a 10-position wheel) stands for one digit. A shaft turns it by the number of teeth to add. **Carry:** a single pin or tooth on the units wheel meshes with the tens wheel once per revolution, so when the units wheel passes from 9 to 0 it advances the tens wheel by one tooth. Problems: (1) **ripple carry**: adding 1 to 9,999 forces a carry across four wheels in turn, which needs a lot of force; early designs used a weight or spring "release" that stores energy and fires the carry; (2) **backlash**: loose gears cause a wheel to jump or miss; (3) **error build-up** over many operations. A first project is a **two-or-three-digit adder** from clock gears; test it by adding 1 a thousand times and checking that the count matches. *Flag: this is an outline; mechanisms are in surviving clock and adding-machine manuals and in salvaged machines themselves; study one before you build.*

---

## 7. From Relays to a Basic Computer

### 7.1 The honest answer

A usable general-purpose computer built from relays or tubes is a **multi-year, multi-person project**, and in the early years **a salvaged laptop or microcontroller board will vastly outperform it**. Build relay logic to *learn* and for **control** (timers, interlocks, sequencing, alarms), which are valuable on their own. Treat a relay computer as a long-term goal and a training tool.

### 7.2 Binary and logic (a short course)

- **Binary:** digits 0 and 1. Place values 1, 2, 4, 8, 16, 32, 64, 128. 13 = 8 + 4 + 1 = 1101.
- **Relay = switch controlled by another switch.** Coil energised = contact closed.

| Logic | Relay wiring | Result |
|---|---|---|
| **AND** | Two contacts in **series** | On only if both on |
| **OR** | Two contacts in **parallel** | On if either on |
| **NOT** | Use the *normally closed* contact | Inverts |
| **Latch (memory bit)** | A relay whose own contact **feeds its own coil** (with a reset switch) | Remembers "on" until reset |

```
 Latch (1 bit memory), the "hold-in" circuit:

 +V ---+--[ SET button, normally open ]--+--[ RESET button, normally closed ]--[ coil K ]--- 0 V
       |                                 |
       +--[ K contact, normally open ]---+

 Press SET: coil K energises, K's contact closes in parallel with SET and holds the coil on.
 Release SET: coil stays on through K's own contact. Press RESET: the hold breaks, K drops out.
```

*Revision pass 1 redrew this diagram so that the hold contact sits in parallel with the SET button, as it must.*

**Binary arithmetic cards (teach these):**

| A + B | Sum bit | Carry bit |
|---|---|---|
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 0 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 (carry in) | 1 | 1 |

### 7.3 Ladder of projects

1. **Sound-and-light alarm** using a latch and a switch (practice).
2. **Interlock/sequence** for a mill, kiln or pump (a real use).
3. **Half adder:** adds two bits (sum = A XOR B; carry = A AND B).
4. **Full adder:** adds two bits plus a carry-in. Chain **8 full adders** to add 8-bit numbers.
5. **Register (memory):** 8 latches hold an 8-bit number.
6. **Control unit:** a **punched paper tape or card** reader (contacts or light) steps through instructions; a **stepper (rotary) switch** or counter times each step.
7. **Arithmetic unit:** add and subtract; multiplication by repeated shift and add; division by repeated subtract.
8. **Program** loops and branches on conditions.

### 7.4 Historical benchmarks

| Machine | Year | Technology | Scale |
|---|---|---|---|
| Zuse Z3 | 1941 | Telephone relays | About **2,000 relays** (about 600 in the arithmetic unit and 1,400 in the memory); 22-bit words; an addition took about 0.8 s and a multiplication about 3 s; no conditional branch |
| Harvard Mark I | 1944 | Electromechanical | Very large; hundreds of thousands of parts (about 765,000); a program on punched paper tape |
| Colossus | 1943–44 | Vacuum tubes | Roughly 1,500 tubes (Mk 1) to 2,400 (Mk 2); special purpose |
| ENIAC | 1945–46 | Vacuum tubes | About **17,000 tubes**; high power (~150 kW); frequent failures |
| Point-contact transistor | 1947 | Germanium | Start of solid state |

*Flag: counts are approximate; check a reliable source if one survives.*

**Take-away:** relays switch in milliseconds (about 5–20 ms), so a relay computer runs at **a few to a few tens of operations per second**; a tube machine at **thousands**; a laptop at **billions**. Relays also **wear** (contacts burn; mechanical life of millions to hundreds of millions of operations, depending on type and load; **use low current and clean contacts**).

### 7.5 What is worth doing for computing

| Option | Verdict |
|---|---|
| **Keep a few modern laptops, tablets and microcontroller boards alive** | **Best.** Use for libraries, design, accounting and radio data. Budget ~15–60 W for a laptop and 0.1–2 W for a small board (Vol 5 Ch 3 §2) |
| **Run them off a 12 V battery and a DC supply** (not mains) | Yes: ~12–19 V DC via a regulator |
| **Protect them** (dry, static-free, not frozen, backed up) | Always |
| **Learn to program and repair on one machine; teach many** | Yes |
| **Build relay logic for control** | Yes |
| **Relay or tube general computer** | Long-term project; only with several skilled people |
| **Make chips** | Not in this era |

### 7.6 Common mistakes

- Building a big machine before understanding a half adder.
- Using relay contacts at the wrong current (they pit and stick).
- Forgetting that a coil makes a voltage spike when switched off: place a **diode across DC relay coils** (stripe/cathode toward the positive).
- No documentation of wiring: draw it.
- Using the only working laptop for everything.

### 7.7 Half adder and full adder with relay contacts

Use relays with **change-over (SPDT or DPDT) contacts**. Each input bit (A, B, carry-in C) energises its own relay coil. The *contacts* of those relays form the logic network. Every drawing below was checked against all eight input combinations in Revision pass 1 (a short program stepped through all cases); the logic is correct, but the wiring is a sketch, so test it with lamps before building.

**Half adder (two bits).**

```
 Sum   S = A XOR B   Carry  Cy = A AND B

 +V --[A change-over, common]--+-- NC --> n0 --[B contact 1: NO]------+--> S  (sum lamp)
                               |                                      |
                               +-- NO --> n1 --[B contact 2: NC]------+
 
 +V --[A contact 2: NO]--[B contact 3: NO]--> Cy  (carry lamp)
```

**Truth check:** A = 0, B = 1: path n0 → B contact 1 (NO closed) → S lit. A = 1, B = 0: path n1 → B contact 2 (NC closed) → S lit. A = B: both paths open, S dark. Cy lit only when both A and B are on.

**Full adder (two bits plus carry-in C).** Sum = A XOR B XOR C; Carry-out = AB + C(A + B).

```
 SUM network: wire list (each line is one wire; "pole" = one change-over set of a DPDT relay)

   +V ........... A.common
   A.NC ......... X0                 A.NO ......... X1
   X0 ........... B.pole1.common     X1 ........... B.pole2.common
   B.pole1.NC ... Y0                 B.pole2.NC ... Y1
   B.pole1.NO ... Y1                 B.pole2.NO ... Y0      (so Y0 and Y1 are each a junction of two wires)
   Y0 ........... C.pole1.common     Y1 ........... C.pole2.common
   C.pole1.NO ... SUM                C.pole2.NC ... SUM     (SUM lamp to 0 V)
```

*(A relay's "NC" contact is closed when its coil is off; "NO" is closed when the coil is on. Only one of X0 and X1 can be live, so the two feeds into Y0 (or Y1) never fight each other.)*

| Stage | Contacts | Meaning |
|---|---|---|
| 1 | A change-over: common to +V; NC to **X0**; NO to **X1** | X1 is live if A = 1, X0 if A = 0 |
| 2 | B DPDT: pole 1 common X0 (NC → **Y0**, NO → **Y1**); pole 2 common X1 (NC → **Y1**, NO → **Y0**) | **Y1 is live if A ⊕ B = 1 (odd), Y0 if even** |
| 3 | C DPDT: pole 1 common Y0 (NO → **SUM**); pole 2 common Y1 (NC → **SUM**) | **SUM live if the total number of ones is odd** |

```
 CARRY network:  Cy = A·B + C·(A + B)

 +V --+--[A: NO]--[B: NO]-------------------+--> Cy (carry-out)
      |                                     |
      +--[C: NO]--+--[A: NO]--+-------------+
                  |           |
                  +--[B: NO]--+
```

**Contact count per stage.** A: one change-over (sum) + two NO (carry) = about 3 poles. B: one DPDT (sum) + two NO (carry) = 4 poles. C: one DPDT (sum) + one NO (carry) = 3 poles. Salvaged telephone relays often have 2–6 poles; where a relay has too few poles, **drive two relays from the same input** (their coils in parallel).

**Chain eight full adders** to add 8-bit numbers: the carry-out of each stage energises the C relay of the next stage (**ripple carry**). **Timing:** each relay takes about 5–20 ms to operate, and a carry may need to ripple through all 8 stages (add about 15–30 ms for each sum relay after that), so an 8-bit addition takes about **0.1–0.3 s** to settle. **Wait for settling before reading the answer.**

**Subtraction.** In binary, subtract by adding the **two's complement**: invert every bit (use the NC contacts of the second operand's relays) and add 1 (a carry-in of 1 at the lowest stage). Example (8-bit): 9 − 5: 5 = 00000101; invert = 11111010; add 1 = 11111011 (that is −5); 9 = 00001001; sum = 100000100, drop the 9th bit → 00000100 = **4** ✓.

### 7.8 Reading programs: a punched-tape reader

The tape is a long strip of stiff paper or thin card with rows of holes. Each row is one **instruction** or number; a hole = 1, no hole = 0.

**Standard dimensions of the old data tapes (for reference):** an 8-track tape is about **25.4 mm (1 in)** wide, with rows spaced **2.54 mm (0.1 in)** along the tape and a small "feed hole" between the third and fourth tracks. Holes are about 1.8 mm. A 5-track (Baudot telegraph) tape is about 17.5 mm wide. *Flag [?]: dimensions from memory; your own reader and punch need only to agree with each other.* A **hand leather punch of 3–4 mm diameter** and a ruler are enough to make a tape with rows 6–8 mm apart, easy to punch and to read.

**Reader (mechanical-electrical):**

```
 Side view:                  fingers (springy wires) press on the tape
                              |   |   |   |   |   |   |   |
                            ====== paper tape ======   (moves left to right)
                            [      brass roller, connected to +V        ]

 Where there is a hole, a finger falls through and touches the roller: its circuit closes and
 that bit's relay coil is energised (bit = 1). Where the tape is solid, the finger rests on
 paper: no contact (bit = 0).

 Top view of the tape (o = hole, . = no hole; 8 tracks and a feed hole):
   o . o o . . o .     <- row 1
   . o . . o o . o     <- row 2
```

1. **Fingers:** eight wires (spring brass or bronze), each with a rounded tip, spaced to match the hole tracks; adjust each so that it touches the roller only when a hole is under it.
2. **Roller:** a smooth brass rod, connected to +V, which the tape slides over; keep it clean.
3. **Advance:** a **ratchet and pawl** moved by a relay (the "step magnet") pulls the tape forward one row per pulse; or use a hand crank at first.
4. **Timing:** the step magnet's pulse should come from a **slow clock** (a relay that interrupts itself, like a buzzer, or a salvaged telephone **uniselector**). A one-second step is more reliable than a fast one.
5. **Settling time:** read the row only after the fingers have settled (about 20–50 ms); use a "read" relay that opens briefly after the step to ignore bounce.
6. **Make a loop:** glue the end of the tape to the start to make a ring that repeats a program (the Harvard Mark I and the Zuse Z3 relied on tape loops for repetition). Keep the glued joint flat and the tape holes aligned.

**Wear and dirt.** Paper dust and graphite from pencils make fingers dirty; wipe the roller with a dry cloth. Keep tape in a dry box; paper tape swells and shrinks with humidity, so a long tape drifts out of position over time.

### 7.9 A toy tape-driven machine ("RTM-8"): design sketch

*Flag: this is a design exercise to show the road, not a tested plan. Treat the relay counts as rough estimates.*

**Purpose.** To do repeated arithmetic (tabulating squares, interest, simple accounts, multiplication by repeated addition) from a punched tape, with 8-bit numbers.

**Parts:**

| Block | Function | Rough relay count |
|---|---|---|
| Accumulator A (8 bits) | Holds the working number; 8 latches with input gating | 24–32 |
| Adder / subtractor | 8 full adders (§7.7) with invert-on-subtract | 24–40 |
| Registers R0–R7 (8 × 8 bits) | Memory, with select decoders | 64–80 latches + ~20 for select |
| Tape reader (8 relays) | Converts holes to bits | 8 |
| Instruction decoder (3-bit opcode → 8 lines) | Chooses the operation | 10–15 |
| Sequencer (ring counter / uniselector) | Times each step | 10–20 |
| **Total** | | **roughly 160–250 relays** plus several hundred diodes if salvaged semiconductors are available |

**Power.** Salvaged telephone relays draw about **0.3–3 W each** while energised. With about 60–100 energised at once, expect **30–200 W**, or 3–17 A at 12 V; a relay computer is a **load-managed machine**, not a laptop (see §2.11). *Flag [?]*.

**Instruction format (8 bits per tape row):** the top **3 bits are the opcode**, the bottom **5 bits are an operand** (a register number 0–7 or a constant 0–31).

| Opcode | Mnemonic | Action |
|---|---|---|
| 000 | HALT | Stop |
| 001 | LDI k | A ← k (constant 0–31) |
| 010 | LD r | A ← register r |
| 011 | STA r | register r ← A |
| 100 | ADD r | A ← A + register r |
| 101 | SUB r | A ← A − register r |
| 110 | SKZ | If A = 0, skip the next tape row |
| 111 | BACK n | Move the tape back n rows (a loop) |

**Example program: multiply 6 × 4 by repeated addition** (registers: R0 = 6, R1 = a counter that starts at 4, R2 = the product, R3 = 1). *The program was run on a simulator in Revision pass 1: it ends with the answer 24 after 41 instructions.*

| Row | Instruction | Comment |
|---|---|---|
| 1 | LDI 6 | A = 6 |
| 2 | STA R0 | R0 = 6 (the number to add) |
| 3 | LDI 4 | A = 4 |
| 4 | STA R1 | R1 = 4 (the count) |
| 5 | LDI 1 | A = 1 |
| 6 | STA R3 | R3 = 1 (the constant 1) |
| 7 | LDI 0 | A = 0 |
| 8 | STA R2 | R2 = 0 (the running product) |
| 9 | LD R2 | **Loop starts.** A = product |
| 10 | ADD R0 | A = product + 6 |
| 11 | STA R2 | product = A |
| 12 | LD R1 | A = count |
| 13 | SUB R3 | A = count − 1 |
| 14 | STA R1 | count = A |
| 15 | SKZ | If the count is now 0, skip the next row |
| 16 | BACK 7 | Go back to row 9 (16 − 7) |
| 17 | LD R2 | A = product (24) |
| 18 | HALT | Read the answer in the lamps of A |

At one step per second the whole multiplication takes about **41 seconds**: slow, but exact and repeatable. A good first test is a table of squares by the difference method of §6.5 (one ADD per row).

**Why branches matter.** The **Zuse Z3 had no conditional jump**, which is why loops had to be made by gluing the tape into a ring and why some calculations needed long tapes. The skip-and-back pair above is the smallest mechanism that allows a loop to end: SKZ tests, BACK repeats.

**What it takes to build it** (honest list): about **three to six people**, a **stock of 200–400 tested relays**, 2–4 years of part-time work, a bench with a continuity tester and a variable supply (§3.8), a clean power source, and complete **wiring diagrams on paper**. The reward is a machine that can do the tabulations of a surveyor's, miller's or treasurer's office for the whole region, **if** the region cannot keep a laptop alive.

### 7.10 Building and caring for relay logic

1. **Relay choice:** sealed telephone-type relays (no dust, silver or palladium contacts) are best; auto relays (12 V, 30 A) are rugged but heavy and slow.
2. **Contacts:** for logic, current is low (a few mA to 50 mA); **dry-circuit** contacts of gold or palladium last longest. Silver contacts in a dusty box may fail from tarnish at tiny currents; switch **a few tens of mA** to keep the contacts clean.
3. **Spike suppression:** a diode across every DC coil (cathode to the positive side). Or a resistor-capacitor "snubber" across contacts that switch coils.
4. **Wiring:** colour-code the wires (red +V, black 0 V, one colour per bit); label each relay; keep a wiring book (one page per relay).
5. **Testing:** test each block alone on a bench with lamps (a lamp per bit) before joining.
6. **Heat:** coils warm in a closed box; leave ventilation.
7. **Spares:** keep 10–20 % spare relays in the same box; label with the test date.
8. **Fault-finding:** a stuck bit shows as a lamp that will not change; swap the relay; if the fault persists check the wire. Keep a "known good" test tape.
9. **Run-in:** exercise the machine every week; a machine unused for a year will have sticking contacts.

### 7.11 Alternatives for logic: tubes and diodes (a note)

A tube triode can act as a switch (the grid voltage turns the plate current on and off), and a **flip-flop** of two triodes stores one bit: the Eccles-Jordan circuit of 1918. Tube logic is thousands of times faster than relays but each tube burns **1–3 W for its heater** (§5.5), which is why ENIAC drew 150 kW. For a small society, **relays are friendlier**: they run on a battery, do not need a vacuum, and tolerate abuse. Where you have **salvaged diodes**, use **diode AND/OR gates** to reduce relay count (two diodes can replace a pair of relay contacts in many networks), and use relays only for the memory and the power switching. *Flag [?]: this is the usual route taken by the telephone and railway engineers who built relay interlocking, and is worth learning from their manuals if any survive.*

---

## 8. Preserving and Reading Old Hard Drives and Printed Manuals

### 8.1 Priority: paper first

Knowledge you cannot read after the last laptop dies is lost. **Paper wins** because it needs no power, only light and literacy.

**Steps to preserve printed manuals:**
1. **Locate** libraries, bookstores, universities, repair shops, technical schools and workshops. **Priority:** textbooks (physics, electronics, chemistry), repair manuals, tables, maps, medical references, machining and trade handbooks, encyclopaedias, dictionaries.
2. **Move** by dry transport; avoid rain and damp (mould).
3. **Store** in a dry, cool, dark room with stable temperature; humidity under about 50 % if possible; **off the floor**; in sealed boxes with silica gel or dry ash; protect from rodents (metal cans, tight lids) and insects.
4. **Do not heat or burn** (fire safe): keep the library away from the kitchen and workshop; keep an eye on roof leaks.
5. **Copy** the best pages by hand or by press (Vol 7 Ch 6; printing in Vol 5 Ch 6 §9) and **keep two copies in separate buildings**.
6. **Index:** make a catalogue by subject (a card file) so that you can find a page.

**Ordinary paper from the late 20th century** is often acid-rich and yellows within decades; **well-kept book paper** can last a century or more. *Flag: approximate.*

**What to save first (a "twenty-book shelf" for electronics and computing):** (1) a tube manual and a transistor/diode cross-reference; (2) a radio amateur's handbook; (3) a basic electricity and electronics textbook; (4) a telephone or relay-logic text (railway signalling and telephone exchange manuals show how relay logic was built); (5) tables of logarithms and trigonometry; (6) a machinist's handbook; (7) a materials handbook (wire gauges, resistivities, melting points); (8) a computer-architecture textbook that shows the fundamentals of how a processor works; (9) a field-service manual for any machine you intend to keep running; (10) a first-aid and electrical-shock-treatment manual (Vol 1 Ch 4).

### 8.2 Priority: electronic data

You may find millions of pages on laptops, phones, hard drives, memory cards and discs. **Do not just power them on repeatedly.**

| Medium | Typical risk | Approach |
|---|---|---|
| **Hard disk drive (HDD)** | Stuck heads/spindle ("stiction"), failed bearings, head crash, damaged electronics after years | Try once, carefully, **read-only**, copy everything; see 8.3 |
| **SSD, USB sticks, SD cards (flash)** | **Charge leaks away**; retention unpowered may be only **months to some years**, especially if hot. Failure possible | Read soon; copy; a surviving device is **luckier than expected** |
| **CD/DVD** | Dye layers fade; pressed discs last longer | Copy |
| **Magnetic tape/floppy** | Mould, sticky binder | Specialist only |
| **E-readers, phones** | Locked, battery dead, encrypted | Try; do not expect to unlock |
| **Encryption** | Many laptops and phones are encrypted: **without the password the data is gone** | Check for written passwords near the owner's desk. *Flag: you cannot guess a strong one* |

**Flash retention, in more detail (Revision pass 1).** Flash memory stores bits as trapped charge. The common industry standard for consumer flash is **at least one year of unpowered retention at about 30 °C after the drive has used up its rated write life**, and many **new or lightly used** drives hold data **much longer (years to a decade or more)**; **heat shortens it sharply** (a hot attic or car is the worst place) and **cold lengthens it**. A device abandoned for years in a cool room has a fair chance. A device left in a hot vehicle through several summers has a poor one. *Flag [?]: manufacturers' figures vary; treat as a guide only.* **Copy at once; do not keep a "one good USB stick" as your only copy.**

### 8.3 Procedure: reading an old hard drive

**Materials:** a working computer (laptop or desktop, with Linux or similar if available), a **USB-to-SATA/IDE adapter** (or the matching internal port), a stable, **clean DC power** source, a second drive with more space, a notebook.

1. **Inspect:** no dents, rattling, or burnt smell. Drives that have been shaken or dropped may have damaged heads.
2. **Keep it level and gentle**; do not tap it.
3. **Connect** it to the reading machine, **read-only if possible** (a "write blocker", or mount read-only).
4. **Listen:** a steady spin-up and quiet is good. **Repeated clicking = failing heads: switch off at once** (more attempts destroy the surface). Only a specialist could help.
5. **Image the drive** rather than copying files individually: use a tool such as `ddrescue`, which keeps trying and logs bad areas, if you have it. Otherwise copy folders by importance.
6. **Verify** the copy by opening files.
7. **Store** the copy on at least **two** devices (different types) and update every few years.
8. **Print** the most important, a page at a time, if you have power and a printer and paper. Otherwise copy by hand.

**Power use:** a 3.5" HDD uses roughly 6–10 W, a 2.5" roughly 1–3 W when active. *Flag: approximate.*

**Magnetic storage** can keep data **for decades** if the mechanics survive. **Bearings and head parks** are the weak point. A **spare working drive** and a good enclosure are valuable.

**Typical commands (if a Linux system is available; replace `sdX` with the drive name; check the name first with `lsblk`):**

```
 lsblk                                    # list drives; identify the old one by size
 sudo ddrescue -d -r3 /dev/sdX image.img rescue.log   # image the drive; keeps a log; retries bad areas 3 times
 sha256sum image.img > image.sha256       # checksum, to verify later copies
 sudo mount -o ro,loop,offset=... image.img /mnt      # mount the copy read-only (offset from a partition table)
```

*Flag [?]: if `ddrescue` is not installed, `dd if=/dev/sdX of=image.img bs=1M conv=noerror,sync` is a cruder copy that skips unreadable blocks. Never write to the original drive.* **Do not open a hard drive's sealed case:** dust on the platters destroys it. Only a cleanroom specialist can do that.

**File systems you may meet:** FAT/exFAT (USB sticks, cameras), NTFS (Windows disks), ext4 (Linux), HFS+/APFS (Apple disks). A Linux machine reads most of them; a damaged file system may need a recovery tool.

### 8.4 What to put on the "last" disk or paper (offline library)

- A **text-only** encyclopaedia (the English Wikipedia text, compressed, is on the order of tens of GB; **flag: check size**), practical manuals, medicine, agriculture, repair guides, maps, mathematics tables, and a copy of this book.
- Keep **file formats simple**: plain text, PDF, basic images. Avoid proprietary formats.
- Record **how to read it** on paper beside the device: the name of the format, the software and power requirements.

### 8.5 Common mistakes

- Repeated power-ups of a clicking drive.
- Storing the only copy on one device.
- Humid, unheated storage.
- Not writing an index.
- Assuming electronic data will be readable in 50 years.

### 8.6 The 3-2-1 rule and a refresh calendar

**3-2-1:** keep **three** copies of anything important, on **two** different kinds of medium (for example, a hard drive and flash, or flash and printed paper), with **one** copy in a **different building**.

| Medium | Check or refresh | Notes |
|---|---|---|
| Printed paper, well stored | Inspect yearly; recopy every 20–50 years | Damp, mice and fire are the enemies |
| Hard disk (in use) | Power on and verify every 6–12 months; copy to a new drive every 3–5 years | Bearings dry out; keep drives cool and still |
| Hard disk (stored) | Spin up every 6–12 months for an hour | Store upright, sealed, dry |
| Flash (USB, SD, SSD) | Power on and copy to fresh media **every 1–3 years** | Heat and wear shorten life |
| CD/DVD (burned) | Test and copy every 5–10 years; store dark and cool | Dye layers fade |
| Computer clock battery | Replace every 3–5 years | Dead battery = "no clock" faults |

**Checksums.** For each archive, record a checksum list (for example, `sha256sum` of each file or `cksum` where only that exists) and **keep a printed copy**. If a later copy matches the list, it is intact; if it fails, replace it from another copy.

### 8.7 Keeping laptops, tablets and drives alive

1. **Power:** a laptop wants 15–20 V DC (labelled on its adapter, often 19 V; check polarity and plug). From a 12 V system, use a **12 V to laptop-voltage DC converter** ("car laptop adapter") rated for the laptop's wattage, **with a fuse**. Avoid cheap inverter-plus-brick chains that waste 30 % of the energy.
2. **Lithium batteries:** store at about **40–60 % charge** in a **cool** place; a cell stored empty for a year may be ruined permanently. **Never charge a lithium battery below 0 °C**; let a laptop come up to room temperature first. A swollen cell is a hazard (see §1). Replace or remove packs that are bad and run the laptop from the adapter alone.
3. **Heat and dust:** blow out dust (a hand bellows); keep in a dry box with silica gel; **never keep a laptop in an unheated building in winter**; condensation on a cold machine brought indoors can short it. Let it warm in a sealed bag for several hours before opening the bag.
4. **Static and shock:** use a padded case; ground yourself before opening the case.
5. **Screens and keyboards:** the display backlight and the hinges fail first; a laptop with a dead screen can still serve as a server connected to another monitor.
6. **Spare parts:** salvage two or three of the same model for parts (keyboard, battery connector, memory, drive).
7. **Software:** keep a **bootable system and a printed install guide**. A common operating system of the pre-collapse period may need a licence check or an internet connection; prefer a free, offline-capable system (Linux) with its documentation printed.

### 8.8 What to print first (a priority list for paper copies)

If paper, toner or ink is limited, print in this order (the order mirrors Vol 5 Ch 6 §9.7, applied to the data you can still read):

1. **Index and contents** of every library and disk (one page per device: what it holds, how to read it).
2. **Survival cards:** water, fire, first aid, sanitation, shelter (a page each).
3. **Medical and pharmaceutical references**; dosage tables; childbirth and trauma care (Vol 1 Ch 4, Vol 3).
4. **Agriculture and food preservation.**
5. **Repair manuals and drawings** for the machines you have (pumps, generators, vehicles, radios).
6. **Mathematics, tables, physics and chemistry references** (logs, trig, conversions).
7. **Electronics references** (tube and transistor manuals, circuit collections).
8. **This book.**

A page of plain text is about **3–5 KB**; this book's text, at the time of this pass, is a few megabytes at most, but it prints to several hundred pages. *Flag: printing needs working printers, toner or ink and paper; a laser printer's toner lasts years and its pages resist water better than most inkjet pages; hand copying (Vol 7 Ch 6) remains the fallback.*

---

## 9. Priorities and Timeline (Suggested)

| Period | Goal |
|---|---|
| **Year 0–1** | Power for lights, radio, pumps (Vol 5 Ch 3). Salvage components and manuals. Test and sort. Make the first telegraph or radio link between neighbours |
| **Year 1–3** | Village microgrid. Radio schedule. Crystal sets. Relay control. Library and index. Teach electricity basics to the young |
| **Year 3–10** | Better wire, transformers, motors made locally. Telegraph network. Local glass and tube experiments if a skilled person is available. A few computers kept alive |
| **Year 10+** | Reliable component production (wire, motors, tubes). Relay or tube computing machines for tabulation if there is need. Chip production remains a distant goal |

*Flag: timeline is a planning aid, not a prediction.*

**Dependencies (what must exist before the next step):**

| Goal | Needs first |
|---|---|
| Village microgrid (§2) | A source (Vol 5 Ch 3 or Ch 1); wire; fuses; a ground rod system; two trained people; a meter |
| Telegraph line (§4.3) | Wire, poles, insulators, batteries, relays or sounders, a key |
| Radio hut (§4.5, Vol 5 Ch 6) | Power, antenna, a working receiver, a trained operator, a schedule |
| Tube radio (§5.6) | Working tubes (salvaged), heater supply, plate supply, coils, capacitors |
| Relay logic (§7) | 50+ tested relays, a clean 12–24 V supply, a bench, wiring diagrams |
| Relay computer (§7.9) | Everything above plus 3–6 skilled people, 2–4 years |
| Data library (§8) | A working reading machine, two storage devices, an index, paper copies |

**People to train (two of each, at least):**

1. **Line worker / electrician:** safe isolation, wire repair, protection (§2).
2. **Bench technician:** testing, soldering, sorting (§3).
3. **Telegraph and radio operator:** Morse, schedules, log (§4; Vol 5 Ch 6 §6).
4. **Instrument maker:** coils, relays, keys, simple mechanisms (§4.4, §4.13).
5. **Librarian / archivist:** paper store, digital copies, index (§8).
6. **Calculator:** slide rule, tables, bookkeeping (§6; Vol 7 Ch 1).

**A decision guide for any strange device you find:**

1. Is it **damaged, wet, swollen, burnt-smelling**? Set it aside outdoors, do not power it.
2. Does it have a **battery**? Remove it; check the battery separately.
3. Is it **mains-powered**? Never connect it directly: use the lamp limiter (§3.8) and a fuse.
4. Does it have **large capacitors or a CRT**? Discharge and do not open it.
5. Is it **a radio or transmitter**? First test with a dummy load (Vol 5 Ch 6 §5.1).
6. Is it **a computer or drive**? Read it once, copy it, store the copy (§8).
7. Is it **a transformer, motor or relay**? Test with a meter (§3.3) and sort it.
8. Is it **unknown**? Photograph or sketch it, label it and put it in the "to study" box.

---

## 10. Cross-References and Scope

- Electricity basics, panels, batteries, wiring, grounding, lightning, generators: **Vol 5 Ch 3**.
- Signalling by sight and sound, runners, and communications planning: **Vol 5 Ch 6** (overlap checked in Revision pass 1: Vol 5 Ch 6 covers the salvaged-radio, transistor regenerative receiver, transistor CW transmitter, antennas, propagation, Morse teaching and printing; this chapter covers the wire telegraph, crystal set, detectors, tube versions and network design).
- Water and wind power machines: **Vol 5 Ch 1**; engines: **Vol 5 Ch 4**; fuels: **Vol 5 Ch 2**.
- Hand tools, soldering, metalworking: **Vol 4 Ch 1–2**.
- Glass, ceramics and insulators: **Vol 4 Ch 3**.
- Chemistry (acids, electrolytes, purification): **Vol 4 Ch 6**.
- Mathematics, logarithm tables, slide rule and abacus: **Vol 7 Ch 1**.
- Physics, magnetism, mechanics: **Vol 7 Ch 2**.
- Literacy, copying, records: **Vol 7 Ch 6**.
- Where to find parts, bone yards, reverse engineering: **Vol 9 Ch 6**.
- Radio troubleshooting tree: **Vol 10 Ch 4 §9**.
- Community alarm plans, roles and logistics: **Vol 8 Ch 1 and Ch 4**.
- First aid for electrical injury: **Vol 1 Ch 4**.

---

## 11. Key Warnings, Compact Card

> **Discharge capacitors. Test, do not trust.**
> **Treat every old power line as live. Do not cut, climb or touch it. Never feed power into an old line without isolating and testing it. Lock, tag, test, ground.**
> **Disconnect antennas and lines in thunderstorms.**
> **Keep antennas away from power lines.**
> **Mercury is poison. Avoid.**
> **Do not open CRTs or microwave high-voltage parts.**
> **Leave PCB-oil transformers alone.**
> **Tube supplies (over 90 V) kill: one hand, dry hands, a bleeder, a second person.**
> **Never charge lithium below 0 °C. Puffed packs go outdoors.**
> **Salvage first. Build second.**
> **Print the manuals. Keep two copies. Keep them dry.**
> **A stopped clicking drive stays stopped.**

---

## 12. Quick Formula and Value Card

| Need | Formula or value |
|---|---|
| Ohm's law | V = I × R |
| Power | P = V × I = I² × R = V² ÷ R |
| Resistors in series | R = R₁ + R₂ + … |
| Resistors in parallel | 1/R = 1/R₁ + 1/R₂ + …; two equal resistors: R/2 |
| Energy | Wh = W × hours (1 kWh = 1,000 Wh) |
| Capacitor charge time (RC) | τ = R × C; 63 % in τ, 95 % in 3τ |
| Parallel-plate capacitor | C = 8.854 × 10⁻¹² × εᵣ × A ÷ d (SI units) |
| Resonance | f = 1 ÷ (2π√(LC)); f (MHz) = 159.15 ÷ √(L(µH) × C(pF)) |
| Wavelength | λ (m) = 300 ÷ f (MHz) |
| Half-wave dipole | length ≈ 143 ÷ f (MHz) m |
| Wheeler coil (inches, µH) | L = r²n² ÷ (9r + 10l) |
| Transformer | V₁ ÷ V₂ = N₁ ÷ N₂ (turns); I₁ ÷ I₂ = N₂ ÷ N₁ |
| Wire resistance | R = ρ × length ÷ area; ρ (Ω·mm²/m): Cu 0.0172, Al 0.0282, Fe 0.10, Nichrome ≈ 1.1 |
| Voltage drop in a two-wire line | V = I × 2 × L × ρ ÷ A (L in m, A in mm²) |
| Hydro power (small, rough) | P (kW) ≈ 5 × head (m) × flow (m³/s) |
| Relay line current | I = V ÷ (R_line + R_coils + R_earth) |
| Binary place values | 1, 2, 4, 8, 16, 32, 64, 128, 256 |
| Log position on a slide rule | d = L × log₁₀(x) |

---

## 13. Chapter Summary: Common Mistakes (All Sections)

1. Energizing an old line without lock, tag, test (§2.12); cutting or climbing an old line that may still be live (§2.5).
2. Wire too thin for distance at low voltage (§2.9).
3. No dump load, no ground, no lightning plan (§2.6, §2.10).
4. Trusting old electrolytic capacitors or unknown transformers (§3.3, §3.4).
5. Testing in-circuit; ammeter across a battery (§3.2, §3.7).
6. Building a telegraph without choosing open- or closed-circuit working; no ground; wet insulators (§4.3, §4.10).
7. Expecting a plain crystal set to read keyed Morse (§4.5).
8. Antenna near power lines; operating in lightning (§4.6).
9. Starting tube-making before a lab-quality vacuum, glass-to-metal seals and a pump exist (§5.2).
10. Mixing up heater and plate voltages on a tube radio (§5.5, §5.7).
11. Designing a big relay machine before a half adder works (§7.6).
12. Letting a drive click, or storing the only copy on one device (§8.5, §8.6).
13. Charging lithium cells below freezing (§8.7).
14. One person holds each skill (§9).

---

## Revision pass 1 — log

**Date of pass:** this scheduled run (Rebuild Humanity 51/60). Pass 1 text was kept in full; nothing was cut. New and corrected material is marked "Revision pass 1" in the text where it matters.

**Errors found and fixed:**
- **§2.2 hydro rule used litres per second in a formula that needs cubic metres per second** (would have given a 1,000-fold overestimate). Corrected to P ≈ 5 × head × flow (m³/s) and the ideal-power formula shown.
- **§4.3 telegraph diagram and its text mixed open- and closed-circuit working.** Redrawn as a consistent closed-circuit line; the open-circuit alternative is described.
- **§4.3 winter wire behaviour:** pass 1 said wires "stretch" in cold; they **shorten**. Corrected with figures (about 0.7 m per km for iron over a 60 °C swing).
- **§4.4 sounder-coil currents** were too low for the stated wire; replaced by a computed table and the ampere-turns rule.
- **§4.5 crystal-set row** said the set could receive "Morse"; a plain crystal set hears a keyed unmodulated carrier only as clicks. Corrected.
- **§4.7 coil:** the 80–100 turn coil tunes 0.5–2.3 MHz only without an antenna load; with a typical antenna the range drops to about 0.45–0.9 MHz. Table added in §4.12.
- **§4.8 copper-oxide detector:** added the step of removing the black CuO layer; the active junction is the red Cu₂O to copper.
- **§5.2 glass-to-metal seals:** clarified platinum/Dumet for soft glass and tungsten/Kovar for hard glass; **refrigerator compressor** is a roughing aid, not a source of high vacuum.
- **§7.2 latch diagram** redrawn with the hold contact in parallel with the SET button.
- **§7.4** added Z3 timing and the fact that it had no conditional branch; Mark I component count.
- **§8.2 flash retention** expanded with the standard industry figures and temperature effects.
- **Cross-reference:** the pass-1 warning that Vol 5 Ch 6 was missing is removed; overlap was checked (see the table at the head of the chapter) and section numbers cited by Vol 5 Ch 6 are unchanged.

**Material added:** who-does-what table; village load list, load schedule, load-shedding, line-sizing and voltage-drop tables, grounding and protection scheme, lock-and-tag routine (§2.9–§2.13); salvage-source table, E12 values, capacitor codes, desoldering, bench test gear (§3.1, §3.8–§3.10); telegraph range table, worked line example, repeater, key construction, station checklist, crystal-set coil table (§4.11–§4.14); tube-equivalents and heater data, one-tube regenerative receiver with parts list and circuit, tube-supply safety, making passive parts (§5.5–§5.8); slide-rule position table, Napier's bones, difference tables, gear-carry outline (§6.2, §6.4–§6.6); half adder, full adder, punched-tape reader, a toy tape-driven machine with a verified program, relay care and diode logic (§7.7–§7.11); 3-2-1 and refresh calendar, laptop care, imaging commands, print priorities (§8.3, §8.6–§8.8); dependencies, training list, decision guide, formula card, mistake summary (§9, §12, §13).

**Checks run:** wire resistance and voltage-drop tables, hydro figures, coil inductances and tuning ranges, telegraph currents and range limits, capacitor areas, slide-rule positions and the example Napier multiplication were recomputed with a script; the relay full-adder logic was simulated over all eight inputs; the toy-machine program was simulated (result 24, 41 steps).

**Still open (for Revision pass 2 and later):**
- Verify against a surviving source: tube heater data and equivalents (§5.5), Zuse Z3 and Mark I figures (§7.4), paper-tape dimensions (§7.8), flash-retention figures (§8.2), ground-rod resistance rules (§2.10), thermal expansion constants (§4.3).
- Measure a real wound crystal-set coil and compare with §4.12; adjust the table.
- Test the one-tube regenerative receiver values (§5.6) on a real tube; tune the grid-leak and feedback capacitor ranges.
- Have an experienced electrician or line worker review §2.9–§2.12 (grounding, protection ladder, lock-and-tag, higher-voltage option).
- Add drawings: telegraph key, sounder, tube socket wiring, punched-tape reader, relay latch and adder as real diagrams (ASCII is a stand-in).
- Consider a short section on **selenium and copper-oxide rectifier construction** with tested recipes, and on **hand-cranked and mechanical (treadle) power for small loads**.
- Consider a battery-tube (1.4 V) radio design with a tested circuit for a solar-powered radio hut.
- Check §6 for overlap with Vol 7 Ch 1 §6 and shorten the duplicated slide-rule steps only if the book must be shortened (no length cap at present).
- Fill in the telephone-exchange and railway-relay-interlocking background (how real relay logic was wired), which is the best model for §7.

*Revision pass 1 complete. Next: Revision pass 2.*
