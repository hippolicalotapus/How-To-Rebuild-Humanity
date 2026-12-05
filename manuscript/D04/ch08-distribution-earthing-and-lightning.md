# D04 Chapter 8: Distribution: lines, earthing, protection and lightning

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05. Not reviewed by an electrician, a line worker or an electrical engineer. Not field tested. Clearances, pole depths, earth resistance targets and every figure about lightning are carried from a library source or from memory and are marked `[UNVERIFIED]`; see section 25. Every worked number in sections 5 to 16 was computed by `manuscript/D04/calc/ch08_network_calc.py`; its output is `ch08_network_calc.out.txt` beside it.

How other volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed manuscript plans; A04, A06, A08 and D05 by volume only. Chapters of this volume are "ch 1", "ch 2" and so on. Chapters 5 (transformers) and 7 (motors) were not yet written when this was drafted; they are cited for what they will hold.

Region: the source text was written for central Alberta (about 53 N): frozen ground deeper than 1.5 m, ice on wires, summer lightning from June to August, and a 60 Hz, 120/240 V single-phase system. All of these change earth resistance, pole depth, sag and protection, and each is labelled where it matters.

## Purpose and when to use this chapter

Use this chapter when you must **design, build or inspect a small electrical network**: a line from a source to a few buildings or a village; its voltage, wire, poles, insulators, transformers, earthing, protection and lightning defences. A09 ch 8 owns the operating routine and the 40-household worked example. A05 ch 9 owns the household. This chapter keeps the design method and the engineering that makes the line safe to switch on.

It does these jobs:

1. Survey the load, choose the voltage and the type of system (sections 5 to 7).
2. Size the line, set the poles and sag, choose insulators (sections 8 to 10).
3. Place transformers on the line (section 11).
4. Earth the system, design protection and prevent back-feed (sections 12 to 15).
5. Defend against lightning (section 16).
6. Commission the network and keep its records (sections 17 to 19).

**Scope limit.** Work above 50 V a.c. or 120 V d.c., on any line that could be energised from somewhere else, on any transformer connection, and on any line above 600 V is for a trained person with a second checker and proven isolation (ch 1). This chapter says how to design and inspect; it does not make a reader of it into a line worker.

## 1. Do this first: the network card

Copy and pin at the source switchboard and in the log book.

```
NETWORK CARD                              place ________  date ______
 1  EVERY LINE IS LIVE UNTIL YOU HAVE PROVED IT DEAD YOURSELF.
    Switch off - lock - tag - prove dead - earth BOTH sides of the work.
 2  A SOURCE ANYWHERE FEEDS THE WHOLE LINE (back-feed). Each source
    has its own lock. Generators connect only through a
    transfer switch that breaks before it makes.
 3  KEEP 10 m BACK FROM ANY DOWN WIRE. Do not touch the person, the
    vehicle or the wire. Call the source operator to switch off.
 4  ONE neutral-to-earth bond per source, at the source.
 5  The device nearest the fault opens first. Never uprate a fuse.
 6  Do not climb or work on a pole in wind, ice, rain or storm.
 7  Storm rule: lightning then thunder in under 30 s: stop work,
    shelter, wait 30 min after the last thunder.
 8  Above 600 V: trained crew only.
 9  SOURCE SWITCH:  ____________   KEYS HELD BY:  ____________
10  SECOND PERSON:  ____________   LINE MAP KEPT AT:  __________
```

**If you do only three things:** prove every line dead and earthed before work, keep one lock and one key-holder per source, and fuse the line so a fault at a house cannot black out the village.

## 2. Safety warnings (read twice)

1. **Line work kills.** Electrocution on a line occurs at levels far below what a lamp or a battery involves. A person who touches a live line, or a conductor made live by back-feed, is held by the current. The isolation procedure of ch 1 section 7 is not optional.
2. **Back-feed.** A generator, inverter or solar array connected anywhere on a line can make the whole line live. A line worker, or a person salvaging wire, who believes the line is dead is killed.
3. **A fallen line is live and the ground around it can kill.** The voltage falls with distance from the point of contact, so a step can carry current through your legs. Stay at least 10 m back (ch 1 section 6.5). Do not drive over it. Keep others away.
4. **Poles, towers and ladders:** falls kill. Work from the ground where possible, with insulated tools. Never climb in wind, ice or electrical storm, or within reach of any conductor not proven dead and earthed.
5. **An earth rod is not a shock protector.** A fault current limited by two rods of 25 ohm each is only 4.8 A, which will not open a 15 A fuse, and puts 120 V on the frame (section 12.3). Safety comes from low-resistance bonding and protective devices.
6. **Transformers:** an old utility transformer may contain oil with PCBs; do not open it, spill it or burn it (ch 1; A09 ch 1). Used backwards a transformer steps voltage up: a 240 V line into the low-voltage winding gives about 2400 V on the other (section 11.4). Do not do this without the maker's ratings and trained persons.
7. **Capacitors and long cables stay charged** for hours; discharge before work (ch 1 section 7.6).
8. **Lightning:** the energy is huge and not controllable. Protection reduces the chance of damage and fire, not to zero. A person struck by lightning is safe to touch; start CPR if the heart has stopped (ch 1; A01 ch 7).
9. **Do not salvage wire from a line you have not proved dead**, and never cut a line to see whether it is live.
10. **Aluminium joints and old insulators fail suddenly**; inspect before energising.

## 3. Prerequisites and cross-references

You need ch 1 (isolation, voltage bands, three-phase), ch 2 (wire resistance, drop, joints, fuses), ch 3 (meter, insulation test, earth test), ch 4 and ch 6 (the source), and ch 5 for transformer design (this chapter treats a salvaged transformer as a rated component). Other volumes: A06 (setting poles, timber, structures, earth and lightning work on structures), A05 ch 9 (household systems), A09 ch 8 (village operating routine and the 40-household example), A08 (who may switch, isolate and connect: the community's rules), C03 and C04 (grid disruption and solar storms), D01 (copper), and `development/CERAMICS-001.md` items 041 to 045 for fired clay.

Used by: ch 9 (loads on a network), ch 12 (commissioning tests, symptom tables).

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute |
|---|---|---|
| Line wire | salvaged copper, aluminium, ACSR | measure by ch 2: do not assume steel-cored aluminium is all aluminium |
| Poles | treated timber | untreated sound timber, charred at the butt and tarred [A06] |
| Insulators | glass, porcelain | salvaged, cracks checked; hand-fired clay for low voltage only (section 10) |
| Pole hardware | steel bolts, brackets | forged or cut from salvaged steel; no sharp edges |
| Fuses, breakers | rated | ch 2 hand-made fuses at low voltage only; d.c.-rated for d.c. |
| Ground rod | copper-clad, 2.4 to 3 m | galvanised steel rod; pipe; buried bare copper wire |
| Earth clamp, bond wire | bronze clamp, 6 AWG copper | bolted lug, copper strap (ch 2) |
| Surge arrester | gas tube, varistor | salvaged from old telecom and line equipment |
| Earth tester | commercial | fall-of-potential with a battery or isolating transformer (section 13) |
| Lock and tag | padlock | any lock with one key; tag from card and string |
| Meter | digital, analogue | ch 3 |
| Climbing gear | harness, spurs | work from a ladder footed and held, or a tower wagon; trained crews only |
| Line map and log | printed | notebook (section 19) |

## 5. Load survey and diversity

### 5.1 What to count

List every user and every load, with watts, hours and the time of day. Distinguish the **average** (watt-hours per day divided by 24) from the **peak** (the highest sum of loads in use at once). The wire and the source are sized to the peak; the energy store to the daily total.

### 5.2 Worked example 1: a 40-household village (design side)

Source: A09 ch 8 owns the full example. Households (3 LED lamps, radio, phone charge) each draw about 40 W at the evening peak [source figure, UNVERIFIED as a general figure].

- 40 households at 40 W: 1600 W
- Clinic: 200 W
- School: 100 W
- Total evening peak: 1900 W, which is 7.9 A at 240 V (calc A).

A workshop motor start of 3 to 6 times 1 kW for a few seconds must never coincide with the evening peak (A09 ch 8 schedule). Plan for a source of 3 to 5 kW and a dump load of the same size (ch 6).

### 5.3 Diversity

Not every user reaches his own maximum at the same moment. The ratio of the sum of individual maxima to the group maximum is the diversity factor. It can be measured only from logs; assume nothing until you have a month of them (A09 ch 8). In the meantime use the evening-peak figure of section 5.2, which already assumes lights and radio in all houses at once.

### 5.4 Move the load, not the power

Cluster the heavy users (workshop, clinic, school) near the source and send only lights and radios (tens of watts) down long branches. A 300 W load at 240 V needs only 1.25 A, and 4 mm2 copper over 1 km drops only 10.8 V (4.5%) (calc C).

## 6. Choosing the system

### 6.1 Voltage and distance

Low voltage over distance wastes power and needs enormous wire. For 1 kW over a 1 km run of 4 mm diameter copper (12.57 mm2, loop resistance 2.74 ohm) (calc B):

| System | Current | Drop on the 1 km loop | Loss | Verdict |
|---|---|---|---|---|
| 12 V d.c. | 83 A | 228 V | 19 kW | impossible |
| 48 V d.c. | 21 A | 57 V | 1.2 kW | impossible |
| 240 V a.c. | 4.2 A | 11.4 V (4.8%) | 48 W | acceptable |

Use 12 to 48 V d.c. inside a building and mains-level a.c. (120/240 V) on the village line through transformers. Higher distribution voltage means more danger; train the people who touch it.

### 6.2 d.c. against a.c.

a.c. can be stepped up and down with a transformer (ch 5); d.c. cannot, so a d.c. line must carry its low voltage the whole way. For a short run inside the 50 V line, d.c. is safest and simplest. For a longer run, a.c. through transformers. d.c. switches and fuses must be d.c.-rated (ch 2 section 12.4).

### 6.3 Single-phase or three-phase

Houses use single-phase (two wires plus earth). Industry uses three-phase. A salvaged three-phase machine can run on single-phase at reduced power. For 10 kW at 240 V line to line, single-phase needs 41.7 A in two wires; three-phase needs 24.1 A in three wires and has half the loss in the same size wire (calc E). Keep the village single-phase unless a three-phase motor must run (ch 7).

### 6.4 Frequency and voltage tolerance

A small isolated system wanders about 57 to 63 Hz (plus or minus 5%); most loads tolerate this (ch 6 section 14.2). Allow plus or minus 5 to 10% on voltage [UNVERIFIED planning figure].

## 7. Line sizing

### 7.1 Voltage drop

Drop (single-phase, two wire) = I x 2 x L x rho / A, with L one-way length in metres, A the area in mm2 and rho the resistivity in ohm mm2 per m (copper 0.0172, aluminium 0.0282; the library source's values). Aim for 5% or less at the farthest house at peak.

**Worked example 2: a 3 kW load (12.5 A) at 240 V** (calc C):

| One-way length | 4 mm2 | 10 mm2 | 16 mm2 | 25 mm2 |
|---|---|---|---|---|
| 500 m | 53.8 V (22.4%) | 21.5 V (9.0%) | 13.4 V (5.6%) | 8.6 V (3.6%) |
| 1000 m | 107.5 V (44.8%) | 43.0 V (17.9%) | 26.9 V (11.2%) | 17.2 V (7.2%) |
| 2000 m | 215.0 V (89.6%) | 86.0 V (35.8%) | 53.8 V (22.4%) | 34.4 V (14.3%) |

A 3 kW load 1 km away needs about 25 mm2 of copper (5.6 mm diameter) to stay within about 7%: heavy and valuable. Three ways out:

1. Move the load (section 5.4).
2. Raise the line voltage with a step-up transformer at the source and step-downs at the houses. At 1000 V the same 3 kW is 3 A; 4 mm2 over 2 km one way drops 51.6 V and wastes 155 W (calc C). This needs insulators rated for the voltage and trained people; **treat anything above 600 V as expert-only** [source rule].
3. Use aluminium where copper is short. For equal resistance an aluminium wire needs about 1.64 times the copper area but weighs about half. Clean, tightened, anti-oxidant-coated joints; never join bare aluminium to copper out of doors without a bimetal clamp or a thorough greased bolted joint (ch 2 section 10.6). Salvaged line is often steel-cored aluminium (ACSR): the current capacity is set by the aluminium and the strength by the steel. Never assume: measure a 100 m coil with a battery, ammeter and voltmeter and compute R = V / I.

### 7.2 Worked example 3: the 40-household line

Peak 2.2 kW (the 1.9 kW of section 5.2 plus a 15% margin), 9.2 A at 240 V, farthest house 800 m. Calc D:

| Area | Drop if all load at the far end | Drop if load spread evenly (estimate) |
|---|---|---|
| 10 mm2 | 25.2 V (10.5%) | 12.6 V (5.3%) |
| 16 mm2 | 15.8 V (6.6%) | 7.9 V (3.3%) |
| 25 mm2 | 10.1 V (4.2%) | 5.0 V (2.1%) |

For evenly spread loads the drop at the far end is about half the end-loaded figure [standard approximation, UNVERIFIED]. A line with the clinic at the far end is not evenly loaded: size for the clinic at the end plus the others spread. 16 mm2 copper meets 5% for the spread case; 25 mm2 meets it with the clinic at the far end. Copper of this size is heavy: check the pole spacing and strength (section 8).

### 7.3 Current limit

Do not exceed the safe current of the wire (ch 2 section 7) just because the drop is acceptable: a thin wire that carries the current without a big voltage drop can still overheat. Choose the wire for both drop and ampacity.

## 8. Poles, spans, sag and clearances

### 8.1 Poles

The poles carry the weight of the wire, the wind and the ice, and any pull at corners and ends. A06 gives setting and timber.

**Depth rule from the library source:** set poles at least 1.2 m deep plus 10% of their length, and rock-pack or tamp the hole [flagged in the source; UNVERIFIED]. Calc H: a 7 m pole needs 1.9 m (5.1 m above ground); 8 m, 2.0 m (6.0 m above); 9 m, 2.1 m (6.9 m above); 10 m, 2.2 m (7.8 m above). In frozen ground, setting is hard; set in summer. Frost heave can lift shallow poles; set the butt below frost depth where you can (often 1.5 to 2.4 m in central Alberta [UNVERIFIED]).

**Corners, ends and steep spans** need guys or stronger poles; a straight line is held by the wire's balance. Guy wires near a line must be insulated or kept clear; a guy that touches a conductor makes the guy live.

### 8.2 Sag

A wire between two supports hangs in a curve, approximated by a parabola. Sag s = w L^2 / (8 T), with w the weight per metre (newton per metre), L the span (m) and T the horizontal tension (newton). A 4 mm copper wire weighs 0.1126 kg/m (1.105 N/m) (calc F):

| Span | Tension | Sag |
|---|---|---|
| 30 m | 400 N | 0.31 m |
| 40 m | 500 N | 0.44 m |
| 40 m | 1000 N | 0.22 m |
| 60 m | 1000 N | 0.50 m |

A tighter wire has less sag but more tension on the poles and the wire. With a 1.0 m sag over a 40 m span, the tension is 221 N (calc F).

### 8.3 Cold and ice

A wire strung in summer contracts in winter and tightens. With copper at about 17e-6 per C [UNVERIFIED], a 40 m span installed at +15 C and cooled to -30 C (calc G):

| Sag at installation | Sag at -30 C | Tension increase |
|---|---|---|
| 0.6 m | taut before -30 C | wire may break or pull a pole over |
| 0.8 m | 0.43 m | 1.88 times |
| 1.0 m | 0.74 m | 1.36 times |
| 1.2 m | 0.99 m | 1.21 times |

This ignores the stretch of the wire and gives only the order of magnitude. A hot wire sags more: from 1.0 m at +15 C to 1.12 m at +40 C (calc G). Install on a cold day with the wire at a good sag, or allow for the cold figure by setting the sag larger in warm weather.

**Ice.** A radial glaze of 12 mm on a 4 mm wire [thickness UNVERIFIED] adds 0.543 kg/m, 4.8 times the weight of the wire itself, so the loaded wire weighs 5.8 times as much (calc O). At the same 1.0 m sag over 40 m, tension goes from 221 N to 1286 N. For a hard-drawn copper strength of about 300 MPa [UNVERIFIED], 12.57 mm2 would break near 3800 N; the iced tension is then about 34% of that, which is little margin once wind is added. In central Alberta, ice and wet snow are real loads: use shorter spans (30 m rather than 60 m), heavier poles and a good sag, and inspect after every ice storm.

### 8.4 Clearances

Clearances are set by the voltage and by what is below the wire (road, field, building). No clearance table was opened this run. Planning figures, all [UNVERIFIED] and to be checked against the Canadian Electrical Code or a local rule where one survives:

- Keep a low-voltage line well above the reach of a person standing on a vehicle or a ladder, and above the sag of the iced wire at its lowest. A planning figure of 5 m over roads and 4 m over paths and fields [UNVERIFIED].
- Keep conductors apart so that swinging wires cannot touch: at least 0.3 m at 240 V and a larger spacing for longer spans [UNVERIFIED].
- Keep trees clear of wires; a branch can hold a wire to ground or break it.
- Never run a line over a building or across another line.
- Keep communication lines (telegraph, telephone) away from power lines to avoid induction and shock (A09 ch 9).

### 8.5 Hardware

Use bolts, brackets and cross-arms of sound wood or steel. Tie wires to insulators with the same metal or with a purpose-made clamp; a steel tie on aluminium causes corrosion. Allow a drip loop where the wire enters a building so that rain does not run in along the wire.

## 9. Insulators

### 9.1 What an insulator does

It holds the wire away from the pole and from earth and keeps current out of the pole. Its enemies are rain, dirt, ice, cracks and lightning flashover.

### 9.2 Salvaged insulators

Glass and porcelain insulators from old lines can be re-used. Inspect each: cracks, chips, or a ring of burn marks mean reject it. Test leakage with the ch 3 tester (section 12 there): a good, dry insulator reads many megohm. Re-use only on the voltage class they came from.

### 9.3 Hand-made fired clay

Clay, screened and fired by the method of ch 2 section 11.3 (CERAMICS-001 items 041 to 045: screening, moulding, drying, firing at the source range of 875 to 900 C and cone witnesses) is porous and brittle. It may serve as a low-voltage stand-off on a d.c. or 240 V line **only after** the absorption and leakage tests of ch 2, sealed with a verified glaze or kept dry under cover. It has not been qualified here, and it must not be used above 1000 V or in a wet exposed position without testing [UNVERIFIED]. A wooden pin or cross-arm that is dry carries little current at 240 V; a wet one does not.

### 9.4 Creepage

Dirty, wet insulators leak along the surface. A longer surface path (corrugations, sheds, a skirt that keeps the inside dry) gives a better rating. As an order of magnitude only, a clean dry path of about 12 mm per kV is sometimes quoted [UNVERIFIED]; real insulators are rated far above this because of rain and dirt.

## 10. Joints and connections on the line

Use a clamp, a split bolt or a compression sleeve; do not twist and tape (ch 2 section 10). Leave a loop of slack so the joint carries no tension. For aluminium, scrape and grease and bolt; retighten after a few weeks. After a warm-up the joints must not be warmer than the wire beside them. Inspect joints at every maintenance visit (section 18).

## 11. Transformers on the line

### 11.1 Salvage and reuse

Small distribution transformers (the grey cans on poles, 10 to 50 kVA) step down; oil may contain PCBs; high voltage: leave them unless trained. Dry-type transformers (inside welders, microwave ovens, power supplies) are safe to use once tested, but a microwave-oven transformer is high voltage and not for this use. Never open or drain a transformer to learn what is in it.

### 11.2 Ratings

A transformer's rating is in kVA. For a 10 kVA, 2400:240 V unit (calc I): secondary 41.7 A, primary 4.17 A. If its impedance is 3% [UNVERIFIED], a short circuit on the secondary drives 1389 A and the primary 139 A, so the fuses on the primary and secondary must be able to interrupt these currents (ch 2 section 12.4). Fuse the primary at about 1.5 to 2 times rated current (6.2 to 8.3 A here) [UNVERIFIED], and the secondary at the line wire's limit.

### 11.3 Voltage ratio

Turns ratio decides the voltage ratio. A 10:1 transformer turns 240 V on its high side into 24 V on its low side (calc I). A transformer designed for 60 Hz can overheat at lower frequency because the flux rises as the frequency falls; keep volts and hertz together (ch 6, ch 5).

### 11.4 A transformer used backwards

A distribution transformer used backwards works as a step-up, but you must know its voltage ratings and must remember that the primary and secondary windings switch roles. The insulation of the low-voltage winding is not designed for the higher voltage in the same way, so it must not be pushed far beyond its rating. A 240 V supply into the low-voltage side of a 2400:240 unit gives 2400 V on the high side and carries ten times less current than at 240 V (3 kW is 12.5 A at 240 V and 1.25 A at 2400 V). **Anything above 600 V is expert-only.** Do not do this without the maker's nameplate, a trained person, a second checker and a lock.

### 11.5 Earthing a transformer

Bond the neutral of the secondary to earth at one point only (section 12.1). Earth the metal case. Earth the primary side's arrester (section 16).

## 12. Earthing

### 12.1 What earthing is for

Earthing gives fault and surge current a safe path into the earth and keeps metal parts from becoming live. It does **not** by itself clear a fault.

**One neutral-to-earth bond per source.** The source (generator or inverter) has a neutral conductor. Bond that neutral to earth at **exactly one point at the source**, the main panel. Do **not** make a second neutral-earth bond at each house sub-panel in a building fed from the same service; one bond per service entrance only. Extra bonds create parallel neutral paths and put current on earth conductors and pipes. Bond the metal frames of machines, panel enclosures, pipes and towers to the same earth. Separate unconnected earths can create dangerous voltage differences.

### 12.2 Electrodes

**Materials:** copper-clad or galvanised steel rod (2.4 to 3 m; the Canadian Electrical Code is understood to call for 3 m rods on a service earth [source; verify]), copper wire (6 AWG or thicker), corrosion-resistant clamps, a hammer or post driver.

**Source (the generator or transformer):** two or more rods at least 2 m apart, joined by heavy copper (6 AWG or thicker) to the main panel. North American codes accept one rod if its resistance is 25 ohm or less and require a second if it is not [source; verify against the CEC].

**Each house:** one rod at the service entrance, bonded to the panel and neutral bar (the one allowed bond at that building). Metal water pipes and the frames of machines bond to the same earth.

**Every few poles or at a branch end** on a long line: a rod and an arrester from line to earth, which gives a surge a path other than the house.

**Steps:**

1. Choose a spot near the system, moist if possible.
2. Drive the rod fully in. Frozen ground is very difficult: install in summer. In dry or rocky soil use two or three rods 2 to 3 m apart linked with heavy wire, or bury a long bare copper wire in a trench.
3. Clamp the wire securely.
4. Keep wires short and straight; avoid sharp bends.
5. Winter: frozen ground has much higher resistance. Frost in central Alberta often exceeds 1.5 m, so shallow rods give poor protection in winter.

### 12.3 Resistance of a rod, and why rods do not clear faults

A single vertical rod of length L and diameter d in soil of resistivity rho has a resistance of roughly R = rho / (2 pi L) x (ln (8 L / d) - 1) [textbook formula from memory; UNVERIFIED]. For a 2.4 m rod of 16 mm diameter (calc J):

| Soil resistivity | Rod length | Resistance |
|---|---|---|
| 30 ohm m (damp loam) | 2.4 m | 12.1 ohm |
| 100 ohm m | 2.4 m | 40.4 ohm |
| 100 ohm m | 3.0 m | 33.5 ohm |
| 1000 ohm m (dry or frozen) | 2.4 m | 403.9 ohm |

Soil resistivity values are typical orders, not measured for any place [UNVERIFIED]. Frozen ground can read ten times higher. Two rods 2 m apart in 100 ohm m soil give about 24.2 ohm; at 3 m, 22.8 ohm; at 5 m, 21.8 ohm (calc J). Two rods do not give half the resistance because their fields overlap. The best improvement is a longer or deeper rod, a bare copper wire laid in a trench in damp soil, or a rod in a moist place. Bentonite clay or a salt-and-water trench lowers the resistance but corrodes the rod and must be renewed [source].

**A rod cannot clear a fault.** Take 240 V, a source rod of 25 ohm and a house rod of 25 ohm: the fault current is 240 / 50 = 4.8 A, the frame voltage on the house rod is 4.8 x 25 = 120 V, and a 15 A fuse does not open (calc L). A fault through a bonded copper conductor back to the source with a loop resistance of 0.3 ohm drives 800 A and opens the fuse in a fraction of a second. So:

- Run the **neutral and a protective conductor** (a bonded earth wire) back to the source with the line, so that a fault has a low-resistance path.
- Use the earth rods for lightning and surge, and for a reference potential; not for clearing faults.
- Add **ground-fault interrupters** at houses (section 13.4).

### 12.4 Measuring a rod: the fall-of-potential test

A rough check, from the library source:

1. Drive two small probes in a straight line from the rod, one at 20 m and one at 40 m. Disconnect the rod from the system first.
2. Pass a few amperes of a.c. (or a battery of known current, reversing the direction and averaging) between the rod and the far probe, through a fuse and switch. Use a safe source: an isolating transformer with a secondary of 12 V or a battery within the 50 V line.
3. Measure the voltage between the rod and the near probe with a high-resistance voltmeter. R = V / I.
4. Example: 0.5 A and 20 V give 40 ohm (calc K).
5. A common refinement puts the near probe at about 62% of the distance to the far probe (24.8 m for 40 m) [UNVERIFIED]; repeat with the near probe moved 3 m either way; the readings should agree. If not, move the probes farther out.
6. Frozen ground can read ten times higher: test in summer and again in winter. A proper earth tester does the same job.

**Safety during the test:** the current in the earth makes voltage near the rod and probes. Keep people and animals clear while it runs. Never test during a thunderstorm.

### 12.5 Bonding

Bond panel frames, racks, metal towers, inverter and generator frames and any metal you want protected to one earth. In vehicle-style d.c. systems the battery negative is bonded to the chassis; in a.c. systems follow the inverter manual.

## 13. Protection and discrimination

### 13.1 Ladder of fuses

Small downstream, larger upstream. **The device nearest the fault opens first.** A house fault must blow the house fuse and not black out the village. Each upstream fuse is about twice the rating of the one below, and below the safe current of its wire. Test the ladder on a bench with a lamp bank before trusting it (ch 3 section 16).

| Level | Device | Rule |
|---|---|---|
| Appliance or lamp circuit | fuse or breaker | 10 to 15 A on 14 AWG; less for lights |
| House service | main fuse or breaker | below the capacity of the house wire and below the branch fuse |
| Branch line (a group of houses) | branch fuse | larger than the sum of its house fuses used at once, below the line wire's safe current |
| Source | main breaker | below the generator rating |

**Worked example 4.** In the 40-household village: house fuse 5 A; branch (10 houses, 400 W, 1.67 A at peak) 15 A, which is 3 times the house fuse; main (2.2 kW, 9.2 A) 30 A, which is 2 times the branch fuse (calc N). All below the 16 mm2 line's capacity [ch 2 section 7]. A start of the clinic refrigerator motor will draw several times its running current: check it against the house fuse (ch 7).

### 13.2 Breaking capacity

Each fuse must be able to interrupt the largest fault current at its position, which is highest at the source and near transformers (section 11.2). A fuse not able to break the current explodes or arcs. Use d.c.-rated devices on d.c. (ch 2 section 12.4).

### 13.3 Sectionalising

Fit a switch at each branch so a section can be isolated, locked and earthed without killing the whole village. Label each.

### 13.4 Earth-fault and shock protection at houses

A ground-fault interrupter (GFCI) opens when the current going out differs from the current coming back by about 5 mA [source], which is how a person-shaped leak looks. Salvage them and use one on every kitchen, wash-room, workshop and outdoor outlet; test with their own button. A wet person at 240 V through 1 kilohm carries 240 mA (calc L), far above what is survivable (ch 1). Where none survive, keep the voltage low (12 or 24 V d.c. for lights and radios), keep wiring dry, bond metal parts and teach the family never to touch a switch with wet hands.

## 14. Preventing back-feed

1. **Each source has one main disconnect that can be locked open.**
2. **A transfer switch** (a double-throw switch that breaks before it makes) is the only way a generator is connected to a building's wiring.
3. **No casual cords or plugs** between a generator and a house circuit (a "suicide cord" feeds the line backwards through its transformer).
4. Solar and inverter sources have their own isolation and are covered by the lock rule.
5. **Lock-and-tag routine** (ch 1 section 7; source, library Vol 9 ch 3 section 2.12): announce and log the job; open the main disconnect and any inverter or generator switch; lock it open (the worker who will climb keeps the key) and tag it with name, date and "DO NOT CLOSE"; test that the line is dead (meter or lamp, each conductor to earth and between conductors, proving the meter on a known live source before and after); earth the line with short heavy bonds from each conductor to earth on both sides of the work (trained crews only above 600 V); work with one person on the ground holding the key; clear (remove earths first, then tools, then people, count heads); remove the lock only by the key-holder and close the switch only after the operator says "line clear".
6. A line that is old, down or silent is still to be treated as live.

## 15. Common mistakes

- Connecting a free salvaged transformer backwards without checking its ratings.
- Bonding neutral to earth at the source and again at every house.
- Forgetting a dump load, so the turbine overspeeds when everyone switches off (ch 6).
- Running the clinic refrigerator on the same circuit as the workshop motor.
- Believing a wire is dead because it is old.
- Trusting rods to clear faults.
- Stringing a wire tight in summer and leaving it for winter.
- Using a salvaged insulator with a hairline crack.
- Uprating a fuse to stop it blowing.

## 16. Lightning protection

### 16.1 The risk

Central Alberta has some of the highest lightning activity in Canada, mostly June through August, with hail and strong winds [source; verify local frequency]. Roof arrays, wind towers and long wire runs attract and conduct strikes. A typical strike peaks around 30 kA [UNVERIFIED]. Across a 25 ohm rod that is about 750 kV, and a 10 m straight conductor with an inductance of about 1 microhenry per metre and a rise of 15 kA per microsecond rises about 150 kV (calc M, both typical orders from memory; UNVERIFIED). Whatever the earth resistance, the voltage on a structure in a strike is high. The aim is therefore to **bond everything to one point** so all parts rise together, to keep conductors short and straight, and to give the strike a path that does not run through anything you value.

### 16.2 Personal rules

- 30/30 rule: if thunder follows lightning within 30 seconds (the strike is within about 10 km: 30 s x 340 m/s, calc M), go indoors; wait 30 minutes after the last thunder.
- Do not work on panels, towers or wiring in a storm. Do not shelter under a lone tree. Stay away from metal fences, wire and water.
- Disconnect equipment before a storm.
- In the open with no building or closed vehicle: get off ridges, away from lone trees, poles and water; spread a group out several metres apart; the "lightning crouch" gives little real protection; safety comes from a building or a closed vehicle.
- A person struck is safe to touch; start CPR if the heart has stopped.

### 16.3 Lightning rods and air terminals

A lightning rod on a tall pole or the ridge, joined by thick copper wire straight down to its own earth, gives lightning a better path than your roof. Use at least 6 AWG copper, ideally 2 AWG [source; verify against a standard]. A rod roughly protects a cone below it with a base radius about equal to its height: a 10 m mast gives about 10 m radius at the ground (calc M). This is a rough rule and gives only **partial** protection [source]. Keep rod conductors a metre or more from other wiring. Bond the lightning earth to the electrical earth.

### 16.4 Protecting equipment

1. Disconnect before a storm: open the panel disconnect, pull panel leads at the controller, unplug antennas and long cables. A surge arrester helps with small spikes, not a direct strike.
2. Keep wire runs short. Twist positive and negative together to reduce induced voltage.
3. Bury wires where possible; use earthed metal conduit.
4. Install surge arresters (varistors, gas tubes) close to the equipment with short, thick wire to earth. On a long village line: at the source and at the ends of branches.
5. Wind tower: earth rod at the base and at each guy anchor; bond the tower.
6. After a nearby strike, inspect everything: burn marks, melted insulation, smell of smoke. Check the roof space for smouldering for several hours.

### 16.5 Storm-drill checklist

- In May: walk the system (earth clamps, rod, panel mounts, tower guys).
- Storm approaching: unplug radios and antennas, open the panel disconnect, switch off the inverter.
- Everyone indoors or in a vehicle; none at the power shed.
- After the storm: look and sniff first, then reconnect step by step (battery, controller, panel).

## 17. Procedure: from survey to a live network

1. Survey the load (section 5) and choose the system (section 6).
2. Survey the route. Walk the old line. Mark fallen wires, leaning poles, trees on wires, damaged insulators. Treat as live until you have isolated both ends and tested. Keep 10 m from any down wire.
3. Isolate the village: open the main breaker at the old substation only if you can reach it safely from the ground; otherwise leave the old line untouched and build a new, separate line for the village. Do not cut, climb to or touch an old line.
4. Size the line (section 7), set poles (section 8), fit insulators (section 9), make the joints (section 10).
5. Build the source house: generator, controller, fuses, a main disconnect, an earth system (section 12), arresters.
6. Install protection at the source and at each house (section 13).
7. Test the dead line for shorts between conductors and to earth. With a 1000 V insulation tester a line should read many megohm [source; trained person only]; without one, a lamp and battery or a meter on its highest ohm range will catch dead shorts (ch 3 section 12 gives the 48 V test).
8. Energise from the source with no loads connected; check voltage at the far end.
9. Add houses one at a time; check voltage at each; watch the generator.
10. Teach the load rules (A09 ch 8; A08).
11. Keep a log (section 19).

## 18. Inspection, testing and maintenance

| Test | Pass |
|---|---|
| Walk the line | poles upright, no leaning, no trees on wires, no broken insulators |
| Sag and ice | sag within the design; no sagged wire reaching a clearance limit |
| Joints | no heat, no corrosion, tight |
| Insulation (dead line) | high reading to earth and between conductors (ch 3) |
| Earth resistance | measured (section 12.4), in summer and in winter |
| Fuses | correct ratings, no uprated or bridged fuses |
| Arresters | undamaged, connected, short earth leads |
| Transformer | no leaks, no smell, no hot case |
| Locks and tags | present, one key each |

| Interval | Do |
|---|---|
| Weekly | log voltage at the far end; look at the source house |
| Monthly | walk the line from the ground; check joints by eye |
| Each spring | test earths, tighten joints, check poles at the butt |
| Each autumn | trim trees, check sag, check insulators |
| After any storm or ice | inspect before reconnecting |

## 19. The log and the drawings

Keep a line map showing poles, spans, wire sizes, insulators, joints, fuses, earths, transformers and the position of every disconnect and lock. Keep a log: date, voltage at source and far end, kWh, faults and repairs, who worked on what and who held the key. A09 ch 8 gives the village log format.

## 20. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Lights dim at the far end | drop, weak source, loose joint | measure at source and far end; thicker wire; check joints |
| Lights flicker, source note drops | overload | shed load first, ask later |
| House fuse blows | fault or overload at the house | disconnect loads; find the fault; never uprate |
| Whole village black | source or main protection | check source, then branches one at a time |
| Hot joint | loose or corroded | isolate, remake |
| Shock from a frame | fault with poor earth bonding | isolate; check the protective conductor |
| Sagging wire | ice, heat, loose pole | isolate, correct |
| Arrester burnt | surge | replace; inspect all equipment |
| Rod reads high in winter | frozen ground | deeper rod; bare wire in damp soil |
| Transformer hums, hot | overload or wrong frequency | check load; check volts per hertz |

## 21. Standard, resource-constrained and emergency variants

- **Standard:** rated cable, insulators, arresters, fuses and earth tester; a trained crew.
- **Resource-constrained:** salvaged line and insulators, hand-fired clay for low voltage only, home-made fuses (low voltage), rods driven in summer, a lamp bank for tests.
- **Emergency:** one source, one short line, a lock, a tag, a second person. Keep the line within the 50 V and 120 V lines (ch 1) wherever you can, d.c. for lights and radio.
- **Last resort:** no network. Each building keeps its own battery; no line to fall on anyone (A05 ch 9).

## 22. Quick-reference tables

Drop: dV = I x 2 L rho / A. Sag: s = w L^2 / (8 T). Pole depth: 1.2 m plus 10% of length (source). Rod: R = rho / (2 pi L) x (ln (8L / d) - 1). Fault: I = V / R_loop. Transformer current: I = kVA x 1000 / V. Thunder: 340 m/s, 30 s is about 10 km.

## 23. Figure list

1. Village line map: source house, poles, branches, houses, fuses and switches.
2. Fuse ladder: lamp, house, branch, main, with ratings.
3. Pole setting: depth, rock packing, guy at a corner.
4. Sag curve: span, sag, tension and the effect of ice and cold.
5. Earthing layout: source with two rods, house with one rod, one neutral bond, bond to frame.
6. Why rods do not clear faults: a circuit drawing with two rods in series.
7. Fall-of-potential test layout: rod, probes at 20 m and 40 m, source and meter.
8. Lightning rod cone and bonding: mast, down conductor, earth, bonded to the electrical earth.
9. Lock-and-tag sequence: eight boxes with arrows.

## 24. Resource use and environmental limits

Copper and aluminium are scarce; size by drop and ampacity, not by what is at hand. Poles from timber take trees; set them well. Salt and clay trenches harm soil and corrode rods. Spilled transformer oil harms soil and water; do not handle it. Lines affect birds and neighbours.

## 25. Verification notes

**Sources folded in:** library Vol 9 ch 3 sections 2.1 to 2.5, 2.8 to 2.11, 2.13 (microgrid, voltage and distance, wire and distance tables, earthing and protection scheme, 40-household example, lock-and-tag routine, common mistakes), library Vol 5 ch 3 sections 9.1 to 9.7 (lightning, earthing, storm drill), `development/CERAMICS-001.md` items 041 to 045 (insulator bodies, as carried in ch 2).

**Safety-critical items for the verifier, first:**

1. Section 8.4: no clearance table was opened. All clearance figures (5 m, 4 m, 0.3 m) are my planning figures. Must be replaced by the Canadian Electrical Code or an equivalent.
2. Section 8.1: pole depth rule (1.2 m plus 10%) is the library source's, flagged there; frost depth 1.5 to 2.4 m.
3. Section 8.3: copper expansion coefficient (17e-6 per C), tensile strength (300 MPa), ice thickness (12 mm) and the inextensible-wire approximation. The sag and tension results are orders of magnitude, not a line design.
4. Section 12.3: the rod resistance formula, the soil resistivity values and the effect of two rods; the 25 ohm target is from the source with a verify flag. The fault example is arithmetic from assumed resistances.
5. Section 12.4: fall-of-potential geometry (20 m and 40 m from the source; the 62% rule is from memory).
6. Section 11: transformer impedance 3%, primary fuse rule (1.5 to 2 times), back-feed (step-up) use; PCB warning from the source.
7. Section 16.1: strike peak current 30 kA, inductance 1 microhenry per metre, rise rate 15 kA per microsecond. Typical orders from memory. The cone rule for a rod is the source's and is rough.
8. Section 5.2: 40 W per household at the evening peak is the library figure.
9. Section 13.4: the 5 mA GFCI figure is the library source's.
10. Section 7.2: the half-length approximation for evenly spread loads.
11. Section 9.3 and 9.4: fired-clay insulators and the 12 mm per kV creepage order; the clay chain is not qualified for line use.
12. Section 6.4: voltage tolerance plus or minus 5 to 10%.

**Open items from earlier chapters carried here:** ampacity (ch 2 section 7.2) and fuse breaking capacity (ch 2 section 12.4).

**Not done:** specialist review by a line worker, an electrician and an electrical engineer; a second person's re-run of the script; any field measurement of soil, sag or earth resistance; a reader walk-through; checking cross-references to ch 5, 7, 9 and 12 once those chapters exist.
