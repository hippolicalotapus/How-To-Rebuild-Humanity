# D04 Chapter 2: Conductors, joints, insulation and overcurrent protection

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05. Not reviewed by an electrician or an electrical engineer. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run; see section 22. Every worked number in sections 5 to 11 was computed by `manuscript/D04/calc/ch02_conductor_calc.py`; its output is `ch02_conductor_calc.out.txt` beside it.

How other volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed manuscript plans; A04, A06 and A08 by volume only. Chapters of this volume are "ch 1", "ch 3" and so on.

Region: the source text was written for central Alberta (about 53 N). Almost nothing here depends on place, except cold brittleness of insulation and ice and snow loads on exposed wire (sections 11 and 19).

## Purpose and when to use this chapter

Use this chapter when you must **identify a piece of wire, decide what it can safely carry, join it, insulate it and protect it** so that a fault opens a fuse and does not start a fire. Most electrical fires in a salvaged system have one of four causes: wire too thin for the current, a loose or dirty joint, damaged insulation, or a fuse that is missing, too large or bridged. This chapter is the cure for all four.

It does five jobs:

1. Identify wire of unknown size with a ruler and a balance (section 5), and turn a salvaged coil into a known length.
2. Calculate resistance, voltage drop, heat and loss, and decide when to raise the voltage (sections 6 to 9).
3. Choose safe current and wire size (section 7).
4. Make joints, terminals and soldered connections that stay cool (section 10) and choose and make insulation, including fired clay, glass, wood, paper and wax (section 11).
5. Choose, make, rate and test fuses, breakers and switches, and arrange them so the device nearest the fault opens first (section 12).

Chapter 1 gave the arithmetic (Ohm's law, power, series and parallel) and the isolation procedure. This chapter assumes both.

## 1. Do this first: the wiring card

Copy and pin at every switchboard and at the battery.

```
WIRING CARD                              place ________  date ______
 1  EVERY WIRE LEAVING A BATTERY HAS A FUSE AT THE BATTERY END.
    The fuse protects the WIRE. Fuse rating never above wire rating.
 2  NEVER bridge, wedge, uprate or "just try" a fuse. A fuse that
    keeps blowing is reporting a fault. Find the fault.
 3  A wire is warm along its length: too thin. Hot at one spot:
    a bad joint. Switch off at the source and remake it.
 4  Smell of hot varnish, rubber or plastic: SWITCH OFF AT THE
    BATTERY OR SOURCE FIRST, then look.
 5  No twisted-and-taped joints above a few amperes. Clamp, crimp
    or solder, then insulate.
 6  Bright metal at every joint. Insulation unbroken everywhere.
 7  Spare fuses of every size in the box, labelled by amperes.
 8  Above 50 V a.c. or 120 V d.c.: trained person, second checker,
    proven isolation (ch 1 section 7). Work on any line that could
    be fed from somewhere else is refused.
```

**If you do only three things:** fuse every circuit at its source end with a fuse below the wire's limit; never run a wire hotter than the back of your hand can bear after ten minutes at full load; and never join wires with a loose, dirty or merely twisted joint.

## 2. Safety warnings (read twice)

1. **A short circuit on a battery is not a spark, it is a fire.** A 12 V lead-acid bank with a total circuit resistance of 0.02 ohm drives 600 A into a fault (section 6.4). A bare wire at that current burns and throws molten copper; the battery case can fail. The fuse must sit at the battery terminal, not at the load.
2. **A fuse can only open a current it is built to interrupt.** A cheap fuse or an a.c.-only breaker placed in a battery circuit can fail to clear a d.c. arc, and burn instead. Check the breaking rating (section 12.4) against the fault current you calculated.
3. **Test fuse samples with eyes shielded and nothing flammable nearby.** A fuse wire that opens carries a spray of hot metal. Use a clear screen of glass or a steel box with a lid, and stand to the side.
4. **Never test a fuse or a wire on the mains, on a generator, or at any voltage above 50 V a.c. or 120 V d.c.** The tests in this chapter use a battery of 12 V or less and a current limiter.
5. **Warm is a symptom, not a rating.** A wire or joint too hot to hold for a few seconds is above about 60 C and is damaging its insulation and starting a failure that gets worse by itself (hotter joints oxidise and get more resistance, section 10.2).
6. **Do not use aluminium as if it were copper**, and do not join bare aluminium to copper out of doors without a proper clamp (section 10.6).
7. **Old insulation fails without warning.** Brittle, crazed, cracked or oil-soaked insulation is a shock and fire hazard even if the wire tests well. Replace it.
8. **Lead and varnish fumes.** Burning plastic and enamel give off irritating and toxic smoke. Strip plastics with a knife, not a flame. Soldering needs moving air (section 10.5).
9. **Do not salvage live equipment.** Isolate and prove dead (ch 1 section 7) before cutting any cable out of a building or off a pole.
10. **Do not rely on any tabulated safe current in this chapter without the margin in section 7.1.** The tables were not checked against a code (section 22).

## 3. Prerequisites and cross-references

You need ch 1 (Ohm's law, power, series and parallel, isolation) and the arithmetic of A07 ch 2. A balance and a ruler: A07 ch 1 gives the balance and the water-cube mass method. The metals side (how copper is drawn into wire, annealed, soldered and brazed) is in A04; copper and lead metallurgy is in D01. Household wiring practice is A05 ch 9; village line work is A09 ch 8. Safe distances and clearances on outdoor lines are in ch 8 of this volume.

Used by: ch 3 (the meter-free divider method is extended there), ch 4 (battery fusing), ch 5 (magnet wire), ch 6 to 8 (every machine and line).

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute or how to make it |
|---|---|---|
| Ruler (mm) | steel rule | wooden rule calibrated against a known length; a notched hardwood strip |
| Balance | beam or electronic | beam made and calibrated as A07 ch 1; water-cube method |
| Bench vice, side-cutters, pliers, knife | any | hardwood block and knife for stripping |
| Soldering iron, solder, flux | electric iron, resin-core solder | heavy copper tip heated in a clean fire, tin-lead or lead-free solder, resin flux (A04) |
| Crimp tool and terminals | ratchet crimper | split-bolt clamp from a bolt, nut and washers; brass or copper tube sleeve closed with a hammer and a punch |
| Heat-shrink sleeving | polyolefin | rubber or cloth tape plus varnish or wax; glass-fibre sleeving; paper tube dipped in shellac |
| Fuses | cartridge, blade, glass, link | open-wire fuse on a ceramic base (section 12.3) |
| Fuse holder | moulded | two screw terminals on fired clay, glass, slate or dry hardwood; not softening plastic |
| Test source | 12 V battery with 20 A fuse | any 12 V battery, with a lamp bank in series as a current limiter |
| Reference resistor | 10 ohm, 5 W | a wirewound resistor measured with a meter; a coil of measured wire |

## 5. Identifying wire

### 5.1 Wire gauge (AWG) and the formula

American wire gauge is defined by d(n) = 0.127 mm x 92^((36 - n)/39) [ASTM B258 as read in the D draft, see section 22]. Each gauge step multiplies the diameter by about 1.1229. Every 3 gauges halve the resistance; every 6 gauges double the diameter; every 10 gauges multiply the area by 10. Metric wire is sold by cross-section in mm2; AWG is common in North American salvage, so both are given.

Table 5.1 (computed, solid copper, 20 C; resistance at the two resistivity conventions of section 6.1):

| AWG | d (mm) | area (mm2) | ohm/km at 1.68e-8 | ohm/km at 1.724e-8 |
|---|---|---|---|---|
| 6 | 4.115 | 13.30 | 1.26 | 1.30 |
| 8 | 3.264 | 8.37 | 2.01 | 2.06 |
| 10 | 2.588 | 5.26 | 3.19 | 3.28 |
| 12 | 2.053 | 3.31 | 5.08 | 5.21 |
| 14 | 1.628 | 2.08 | 8.07 | 8.28 |
| 16 | 1.291 | 1.31 | 12.84 | 13.17 |
| 18 | 1.024 | 0.823 | 20.41 | 20.95 |
| 20 | 0.812 | 0.518 | 32.46 | 33.31 |
| 22 | 0.644 | 0.326 | 51.61 | 52.96 |
| 24 | 0.511 | 0.205 | 82.06 | 84.21 |
| 26 | 0.405 | 0.129 | 130.5 | 133.9 |
| 28 | 0.321 | 0.081 | 207.5 | 212.9 |
| 30 | 0.255 | 0.051 | 329.9 | 338.5 |

For safety margins use the right-hand column. For the exact size of anything bigger than AWG 6, measure the diameter of one strand and count strands (section 5.3).

### 5.2 Diameter with no gauge: the coil span

1. Strip the insulation from a straight piece. Enamelled wire: scrape the enamel off at the point you measure, or the wire reads too large.
2. Wind 20 turns of the bare wire side by side, tightly and without gaps, round a smooth pencil. Do not overlap.
3. Measure the span of the 20 turns with the rule, to the nearest half millimetre. Divide by 20.
4. **Worked example 1.** Span 14.2 mm: d = 0.710 mm, which is AWG 21.2, between 20 and 22. A hand reading is good to about plus or minus 0.3 mm on the span, which is plus or minus 0.015 mm on d. For any safety decision **round to the thinner gauge** (AWG 22 here).
5. Check on a wire of known size (a drill bit shank of known diameter) to learn your own bias.

Enamel thickness on magnet wire is a few hundredths of a millimetre [UNVERIFIED]; if you cannot scrape the wire, subtract about 0.05 mm from the measured diameter [UNVERIFIED].

### 5.3 Stranded wire and cables

Count the strands, measure one strand's diameter by the span method (use 40 turns for fine strands), compute the area of one strand and multiply by the count. A cable made of 7 strands of 0.80 mm is 7 x 0.503 = 3.52 mm2, close to AWG 12. Welding cable and battery cable are many fine strands; they carry well but bend easily and corrode inside when the insulation is cut, so look for green copper salts under the cover.

### 5.4 Copper, aluminium, iron, brass

- Copper is pink-orange, soft, and takes solder easily. Bright inside even when dull outside.
- Copper-clad aluminium and plated wire can look copper. Scrape: a white-silver interior means aluminium. Bend a short piece twice: aluminium work-hardens and breaks sooner.
- Aluminium is lighter. For equal resistance an aluminium wire needs about 1.64 times the copper area and weighs about 0.49 times as much (calc K), using resistivities of 2.82e-8 and 1.72e-8 ohm m [UNVERIFIED for aluminium].
- Steel and iron wire carry current poorly. Resistivity is about six times that of copper [UNVERIFIED: the source used 0.10 against 0.0172 ohm mm2/m]. Use steel only for strength (a messenger wire) and never to carry a load current.
- Ask the metal what it is: a magnet sticks to steel; copper and aluminium do not.

### 5.5 Length from mass: the salvaged coil

A coil from a motor or transformer is a known length of wire once you have its diameter and mass.

1. Weigh the coil (copper only, wound on nothing).
2. Measure the bare diameter d (section 5.2).
3. Length L = m / (density x pi d^2 / 4).
4. **Worked example 2.** 250 g of 0.40 mm wire, copper density 8960 kg/m3 [UNVERIFIED: from memory]: area 1.2566e-7 m2, L = 0.250 / (8960 x 1.2566e-7) = 222.0 m. Resistance 29.7 ohm at 1.68e-8, 30.5 ohm at 1.724e-8. Measure the real resistance (ch 3) and compare; they should agree within about 10%.

## 6. Resistance, drop and heat

### 6.1 The formulas

R = rho L / A, with rho the resistivity (ohm m), L the length (m) and A the area (m2). For copper at 20 C, rho is about 1.68e-8 ohm m from a weak source, and 1.724e-8 ohm m is the older annealed copper standard [both UNVERIFIED as to the primary source]. They differ by 2.6%. **Use 1.724e-8 whenever the answer is a safety margin**, and either when the answer is an estimate.

Current flows out and back, so **the length that counts is the loop: twice the one-way distance**. Volts lost in the wire = I x R_wire. Heat in the wire = I^2 x R_wire. Doubling the current quadruples the heat. Percentage drop = lost volts / source volts x 100.

### 6.2 Temperature

R_T = R_20 x (1 + alpha (T - 20)), alpha about 0.0039 per C [UNVERIFIED; published values 0.00386 to 0.00393].

**Worked example 3.** A 100 m loop of AWG 18 at 1.68e-8: 2.041 ohm at 20 C; 1.643 at -30 C; 1.882 at 0 C; 2.200 at 40 C; 2.360 at 60 C; 2.598 at 90 C. A winter test of a line overstates the summer performance by about 8% at the 40 C step. A hot wire resists more, so loses more, so gets hotter: a mild feedback that is one reason a loaded wire must stay cool.

### 6.3 Worked examples: voltage drop

**Worked example 4: low voltage over a short run.** A 12 V load drawing 10 A (120 W) sits 15 m from the battery; loop 30 m.

| Wire | R loop (ohm) | drop (V) | drop % | loss (W) |
|---|---|---|---|---|
| AWG 14 | 0.2422 | 2.42 | 20.2 | 24.2 |
| AWG 12 | 0.1523 | 1.52 | 12.7 | 15.2 |
| AWG 10 | 0.0958 | 0.96 | 8.0 | 9.6 |
| AWG 8 | 0.0602 | 0.60 | 5.0 | 6.0 |

To reach 3% (0.36 V) the area must be rho L I / dV = 1.68e-8 x 30 x 10 / 0.36 = 14.0 mm2, which is AWG 5.8. Conclusion: 10 A at 12 V over 15 m is a poor design at any sensible wire size. Move the battery nearer the load, or raise the voltage.

**Worked example 5: the same 120 W at higher voltage (30 m loop of AWG 12).**

| Source | Current | Drop | Wire loss |
|---|---|---|---|
| 12 V | 10.0 A | 1.52 V (12.7%) | 15.23 W |
| 24 V | 5.0 A | 0.76 V (3.2%) | 3.81 W |
| 48 V | 2.5 A | 0.38 V (0.8%) | 0.95 W |

Loss falls fourfold for each doubling of voltage. 48 V is below the 50 V a.c. and 120 V d.c. lines of ch 1, but is still not proof of safety.

**Design targets (planning figures only):** at most 3% drop on lighting and motor feeders and 5% overall [UNVERIFIED: general practice]. A motor starting draws several times its running current (ch 7); check the start drop as well.

### 6.4 Fault current and the fuse

A fuse protects the wire, so the **fault current** must be large enough to open it quickly and the fuse must be able to interrupt it. For a short circuit, I_fault = V_open / R_total, where R_total is the battery's internal resistance plus the wire and joints back to the fault. Example: a battery of 12.6 V open and 0.008 ohm internal resistance plus 0.004 ohm of cable is 12.6 / 0.012 = 1050 A. A circuit of 12 V and 0.02 ohm gives 600 A and 7200 W. These figures are why the fuse sits at the battery. Typical internal resistance of a large battery is of this order [UNVERIFIED; measure it, ch 4].

### 6.5 Meter-free resistance: the divider

With no ohmmeter, a cell, a reference resistor of known value and any voltmeter, however crude, you can measure a small resistance.

1. Connect the cell, the reference resistor R_k and the unknown R_x in series.
2. Measure the voltage V_x across R_x only.
3. R_x = R_k x V_x / (V_s - V_x).
4. **Worked example 6.** Cell 6.0 V, R_k 10 ohm, wire reads 0.15 V: R_x = 10 x 0.15 / 5.85 = 0.256 ohm.
5. Errors: the cell's own internal resistance adds to R_k (if it is 0.5 ohm the answer becomes 0.269 ohm); contact resistance at clips is the biggest error for sub-ohm wire, so clamp rather than twist, and clean to bright metal; a voltmeter that draws current changes the result, so it must have a resistance at least 100 times R_x. Ch 3 section 7 repeats the method with better instruments and error limits.

### 6.6 Heat per metre

Heat in W per metre = I^2 x r, r from Table 5.1 (right-hand column). Table 6.1 (calc G):

| Wire | 5 A | 10 A | 15 A | 20 A | 30 A |
|---|---|---|---|---|---|
| AWG 18 | 0.52 | 2.09 | 4.71 | 8.38 | 18.85 |
| AWG 16 | 0.33 | 1.32 | 2.96 | 5.27 | 11.86 |
| AWG 14 | 0.21 | 0.83 | 1.86 | 3.31 | 7.46 |
| AWG 12 | 0.13 | 0.52 | 1.17 | 2.08 | 4.69 |
| AWG 10 | 0.08 | 0.33 | 0.74 | 1.31 | 2.95 |

These are heat generated, not temperatures. Whether a given number of watts per metre is safe depends on the insulation, bundling and air movement. A bundle of ten wires in a conduit, each at 2 W/m, is 20 W/m in one tube.

## 7. Safe current and wire selection

### 7.1 The rule

Heating, not drop, is the safety limit. Use this order:

1. Find the planned maximum continuous current I_load.
2. Find the wire's ampacity (section 7.2).
3. Require I_load at most about half the ampacity for salvaged or bundled wire, and at most the ampacity only for new, labelled, open-air wire [margin UNVERIFIED].
4. Choose the fuse at or above 125% of the working current and **never above the wire's ampacity** (section 12.4).
5. Check drop (section 6.3); thicken the wire if more than 5%.

### 7.2 Working ampacity table

From the source, for ordinary insulated copper house wire bundled in a wall or conduit at a 60 C insulation rating [UNVERIFIED against the Canadian Electrical Code, CSA C22.1, not opened in this run]:

| AWG | area (mm2) | approx. safe continuous amps (60 C, bundled) |
|---|---|---|
| 14 | 2.08 | 15 |
| 12 | 3.31 | 20 |
| 10 | 5.26 | 30 |
| 8 | 8.37 | 40 |
| 6 | 13.3 | 55 |
| 4 | 21.2 | 70 |
| 2 | 33.6 | 95 |
| 1/0 | 53.5 | 125 at 60 C, 150 at 75 C |

A single short battery cable in open air carries more. Do not count on it. Unknown or damaged insulation: take the lower figure. A published source table gives AWG 18 as 16 A maximum for chassis wiring, which is 5.2 W/m by Table 6.1, hot for a bundle; treat 16 A on AWG 18 as a limit for short wires inside equipment only [UNVERIFIED].

### 7.3 Worked selection

A workshop circuit: 8 A continuous at 24 V, 12 m one way. Ampacity: AWG 12 is 20 A, half is 10 A: passes. Drop: loop 24 m of AWG 12 = 5.08 x 0.024 = 0.122 ohm, drop 0.98 V, 4.1%: acceptable but near the limit, so choose AWG 10 (drop 0.61 V, 2.5%). Fuse: 125% of 8 A is 10 A; choose 10 A or 12 A fuse, below the 30 A of AWG 10 (and below the 15 A halved limit anyway).

## 8. Moving power far: when to raise the voltage

Drop in the wire is fixed by current; current is power divided by voltage. For a given wire, loss scales as 1/V^2. Table 8.1 from the source (1 kW over a 1 km run, 4 mm diameter copper, loop 2.7 ohm):

| System | Current | Drop on the loop | Verdict |
|---|---|---|---|
| 12 V d.c. | 83 A | 225 V | impossible |
| 48 V d.c. | 21 A | 56 V | impossible |
| 240 V a.c. | 4.2 A | 11 V (4.7%) | acceptable |

The first two cannot work at all, since the drop exceeds the supply. So: low voltage inside a building, higher voltage on long lines through transformers (ch 5, ch 8). Higher voltage means more danger: the people who touch it must be trained and the isolation of ch 1 section 7 followed without exception. Three ways out of an expensive long run: move the load (cluster big users at the source and send only lights and radios down long branches); raise the line voltage with transformers; use aluminium where copper is scarce (section 10.6).

## 9. Making and testing a wire sample

1. Identify the wire (section 5).
2. Cut a one-metre sample. Compute its resistance from Table 5.1.
3. Measure it by the divider method (section 6.5) or with an ohmmeter (ch 3). Agreement within 10% is good; a 20% excess means thinner wire than you think or steel in the core.
4. Run it at the planned current for 10 minutes from a battery through the current limiter (a lamp bank). Feel it with the back of the hand, not the fingertips.
5. Record on the batch sheet (section 18).

## 10. Joints, terminals and soldering

### 10.1 Principles

A joint is part of the circuit. A good joint is mechanically strong, gas-tight, has contact area larger than the wire cross-section, and stays cool. A bad joint heats, oxidises and gets worse. A joint with 0.01 ohm at 20 A makes 4.0 W; at 40 A, 16.0 W (calc L). That is a soldering iron's worth of heat inside a wall.

### 10.2 Why joints fail

Dirt and oxide raise contact resistance; the joint warms and oxidises faster; the end state is glowing copper. Loosening by vibration and by heat cycling does the same. Copper and aluminium in contact corrode galvanically when damp.

### 10.3 Steps

1. Strip about 10 mm of insulation without nicking the copper. Cut round, not deep, with a knife against a hardwood block. A nick weakens the wire and raises local resistance.
2. Clean to bright metal with a file, steel wool or sandpaper. Do not clean with a flame.
3. Join by one of the methods below. Use **crimp or solder, not twisting**, for anything over a few amperes.
4. Tug-test: pull each joint firmly by hand. It must not move.
5. Insulate over and beyond the bare metal (section 11). Outdoors, seal against moisture with tape, wax, silicone or tar.
6. Support the cable on both sides so the joint carries no load.
7. Heat check: energise at working current for ten minutes, feel the joint. It must not be warmer than the wire beside it (a rise of more than 10 C [UNVERIFIED] indicates high resistance).

### 10.4 Methods

- **Crimp.** A ring or butt terminal squeezed with a crimping tool. Use the right size. Ring terminals on battery posts; grease the joint after tightening.
- **Clamp.** A split-bolt, bolted lug or two plates and a bolt. Scrape both surfaces bright, tighten, and re-tighten after a day.
- **Soldered splice.** Clean, make a mechanical join (a long twisted wrap of the two ends, the "Western Union" style wrap, or a sleeve), then flow solder into it. A soldered joint must be strong without the solder. Do not rely on solder to carry strain or heavy current alone.
- **Brazed or welded.** For large conductors; see A04.

### 10.5 Soldering

Use rosin-core or resin flux for electrical work. Acid flux (zinc chloride) corrodes copper and must never be used on electrical joints. Heat the joint, not the solder; the work must be hot enough to melt the solder on contact. A good joint is bright, concave and smooth; a dull, balled joint is "cold" and must be reheated. Solder fumes from flux irritate eyes and lungs: work in moving air. Solder may contain lead: wash hands, no eating, keep children clear. Metals are discussed in A04.

### 10.6 Aluminium and mixed metals

Aluminium forms an oxide skin at once. Scrape under a film of grease or anti-oxidant paste, bolt tight, retighten after a few weeks (aluminium creeps). **Never join bare aluminium to copper out of doors** without a bimetal clamp or a thoroughly greased bolted joint [practice from the source, UNVERIFIED]. Do not solder aluminium with plumbing solder.

## 11. Insulation

### 11.1 What insulation must do

Keep current in the wire and people out of it, under heat, cold, wet, abrasion and the working voltage. The properties that matter: resistance to leakage, resistance to heat, mechanical toughness, and behaviour when wet.

### 11.2 Materials

| Material | Good for | Limits |
|---|---|---|
| Fired clay (porcelain-type), glass | line and standoff insulators, fuse carriers, heater formers | brittle; porous clay must be glazed or dried and sealed; glass cracks in thermal shock |
| Dry hardwood, slate, marble | switch bases, fuse boards, standoffs | wood tracks with soot and damp; must be dry and varnished; slate can have metallic veins |
| Paper, pressboard | transformer layers, slot liners | absorbs moisture; must be varnished or waxed and dried |
| Waxes, shellac, varnish, bitumen | impregnation, sealing, potting | soften with heat; wax around 50-60 C [UNVERIFIED] |
| Cotton, silk tape | winding wrap | must be varnished |
| Rubber (natural), old plastic sheath | cable cover | hardens and cracks with age, sun and cold; oil swells rubber |
| Mica | heater element wrap | rare, salvage from irons and toasters |
| Glass-fibre sleeving | high-temperature sleeving | itchy fibres; varnish the cut ends |

Salvaged plastics soften, crack in cold (a central Alberta winter at -30 C makes many insulations brittle) or give off irritating fumes when hot. Test any salvaged cable: bend it at the temperature of use, then inspect for cracks. Never reuse insulation that cracks.

### 11.3 Fired-clay insulators and fuse carriers

Clay is a usable insulator when fully fired and kept dry. The following is a screening and process outline from the repository's ceramics notes (CERAMICS-001 items 041 to 045 and CERAMICS-002 items 046 to 049). Those notes adapt tropical brick guidance to a cold climate and say they are **not structural certification**.

1. **Screen the clay.** Sample clean accessible deposits and label provenance. A source screening range is 25 to 50% combined clay and silt with the rest coarser. Make a 300 x 50 x 50 mm test bar, dry and fire it, measure shrinkage and reject major cracks. Adopt shrinkage less than 20 mm over the 300 mm bar for the screening trial.
2. **Mould.** Remove debris, adjust sand experimentally, add water slowly, press into a sand-dusted wooden mould, strike off excess, lift the mould carefully. Record the batch.
3. **Dry.** Plan about three days before handling and at least another week in ventilated stacks; protect from rain and frost. Judge by stable mass, not the calendar alone.
4. **Fire.** The source describes a periodic brick kiln at 875 to 900 C held about six hours, with a wood firing cycle of four to five days. Those are source-specific observations, not a universal schedule. Use competent kiln design, measured temperature, exhaust and fire control. Colour alone is not a measurement; use cone witnesses (CERAMICS-002 item 049) and the cone chart for the product.
5. **Qualify for electrical use.** Brick-type clay fired at this range stays porous. A porous clay insulator absorbs water and leaks. Test it: weigh a fired piece dry, soak for 24 hours, reweigh, and reject any body that gains more than about 10% of its mass [threshold UNVERIFIED, my judgement]. Seal with a glaze only if you have a verified glaze; otherwise coat with wax or varnish and keep it dry. Measure leakage with the insulation tester of ch 3.
6. **Use only for low voltage.** Hand-fired clay is not suitable for line insulators above the extra-low-voltage lines of ch 1 without testing (ch 8 section 9).

Do not make fuse carriers from porous clay for battery circuits; use glazed or dense salvaged porcelain.

### 11.4 Impregnating and varnishing

Coils and paper layers last longer when dried warm, dipped in shellac or varnish, drained, and baked gently at 60 to 80 C [from the source], twice. This fills voids, stops moisture and holds the turns. Keep flames away from solvent varnish; ventilate.

### 11.5 Checking insulation

Look for cracks, hardening, burns, oil and rodent damage. Test with a meter set to high resistance: between any conductor and earth, and between conductors, reading should be very high (ch 3). Ch 1 section 17 gives the general acceptance rules. A reading in the low megohm range on a damp day is a fault in progress.

## 12. Overcurrent protection: fuses, breakers and switches

### 12.1 Why

A fuse or breaker's only job is to open a faulted circuit before the wire is damaged. It is not a switch and it does not protect the load unless chosen for it.

### 12.2 The simple fuse

A short length of thin wire in series melts when the current is too high. The time-current behaviour: a fuse carries its rated current indefinitely, takes minutes at 1.5 times, seconds at 2 to 3 times, and a fraction of a second near the fault current [UNVERIFIED, general behaviour].

**Estimating the fusing current.** For long straight copper wire in free air, a formula of the Preece form gives the fusing current I = 80 d^1.5, with d in mm [UNVERIFIED: constant from memory]. This gives (calc I): 0.20 mm, 7.2 A; 0.25 mm, 10.0 A; 0.30 mm, 13.1 A; 0.40 mm, 20.2 A; 0.50 mm, 28.3 A; 0.64 mm, 41.0 A; 0.80 mm, 57.2 A; 1.0 mm, 80.0 A. These are the currents at which the wire melts, not the rating of a fuse. Use about one third to one half of these for a rated current [margin UNVERIFIED], and **test every sample**.

### 12.3 Making and testing a fuse (low-voltage only)

1. Mount two screw terminals 40 to 60 mm apart on a fired-clay, glass, slate or dry hardwood base.
2. Cut a length of known-diameter copper wire (section 5.2) long enough to bridge with a slight sag. A short hot wire melts at a higher current than a long one.
3. Test sample: connect to a 12 V battery or less through a variable load (lamp bank), starting at half the expected current and raising it step by step. Eyes shielded, steel box lid or glass screen, nothing flammable.
4. Record the current at which the wire opens and how long it took. Make at least five samples; take the **lowest** opening current as the fuse's real limit.
5. Label the carrier with amperes and wire diameter.
6. Keep a bag of spares and a card with the wire size.

### 12.4 Choosing the rating and the breaking capacity

**Rule:** fuse rating at least 125% of the continuous working current, and never above the wire's safe current. **Example:** an 8 A lamp circuit on AWG 12 (safe 20 A): fuse 10 to 15 A, not 30 A.

**Breaking capacity.** A fuse must safely open the largest fault current it may meet. Compute I_fault (section 6.4) and compare with the fuse's rating. At 12 V with 0.015 ohm total, I_fault is 800 A; at 48 V and 0.03 ohm, 1600 A (calc N). Salvaged blade fuses are rated for 12 to 32 V d.c. and are for short low-voltage circuits; **do not use** a fuse at a higher d.c. voltage than its marking, nor an a.c.-only breaker on d.c. at higher voltage, because it may not break the d.c. arc [uncertain above 48 V, source flag]. For large battery banks use fuses or breakers marked for d.c. at the bank voltage and for the fault current. If none exist, keep the bank small, the cables short, and the fuse at the terminal.

### 12.5 Arrangement: the device nearest the fault opens first (discrimination)

Use a ladder of fuses, small downstream, larger upstream (from the source scheme, ch 8): a lamp circuit 5 A, the branch 10 A, the main 20 A, each about twice the one below it [rule from the source, UNVERIFIED]. A house fault must blow the house fuse and not black out the village. Test the ladder on a bench with a lamp bank before trusting it.

With three or more parallel battery strings, fuse each string, because one shorted battery is otherwise fed by all the others (ch 4).

### 12.6 Breakers and switches

- Automotive breakers and relays suit d.c. at 12 to 24 V. A d.c. arc does not extinguish at a zero crossing as a.c. does; switches must be rated for the d.c. current and voltage, and larger gaps and faster opening help.
- Use a **different plug shape** for 12 V than for 120 V (for example, cigarette-lighter sockets) so that a wrong plug cannot be pushed in.
- A switch is not an isolator unless it can be locked open and proven dead (ch 1 section 7).
- Fit a main disconnect that can be reached quickly and labelled.

### 12.7 Ground-fault protection

A ground-fault interrupter opens when the current out and the current back differ by about 5 mA [source figure; see ch 1]. Salvage them for kitchens, wash-rooms, workshops and outdoor outlets. Where none survive, keep the voltage low and wiring dry.

## 13. Procedure: from a pile of wire to a protected circuit

1. Write the load: watts, volts, amperes, how long, how far.
2. Choose the voltage (sections 6 and 8).
3. Identify the wire (section 5). Compute the ampacity (section 7).
4. Compute drop and loss (section 6.3). If drop exceeds 5%, shorten, thicken or raise the voltage.
5. Choose and test the fuse (section 12), at the source end.
6. Make joints (section 10). Insulate (section 11).
7. Support the cable so nothing chafes. Do not run cable across a sharp edge; use a bushing.
8. Do the continuity and polarity checks of ch 12 (commissioning).
9. Energise at low current first. After ten minutes, feel each joint and cable. Then raise to working current and repeat.
10. Label the circuit, the fuse and the date inside the box.

## 14. Inspection and tests

| Test | Pass |
|---|---|
| Visual | bright metal at joints, no nicked strands, no brittle or crazed insulation |
| Resistance end to end | within 10% of the calculation |
| Insulation | very high between conductors and to earth (ch 3) |
| Hot-joint | joint no more than about 10 C above neighbouring wire at working current |
| Fuse sample | opens at the recorded current, no flame or case damage |
| Polarity | positive red, negative black; marked at both ends |
| Mechanical | tug test; support every metre or so [UNVERIFIED] |

## 15. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Lamp dim or motor weak | voltage drop | measure at the load and at the battery; more than 10% lost means thin or long wire |
| Wire warm along whole length | undersized for the current | replace or lower the load |
| Single hot spot | bad joint, oxidised or loose | switch off, remake |
| Fuse blows repeatedly | short or overload | do not fit a larger one; disconnect loads and find the fault with the meter |
| Smell of hot varnish or rubber | overheating | disconnect the battery at once, find the cause |
| Green or black powder at joint | corrosion | clean, remake, grease |
| Insulation cracked | age, cold, sun | replace the wire |
| Brown mark on fuse base | fuse arcing | wrong rating or voltage; replace the carrier |
| Fuse opens and wire is also damaged | fuse too large | uprate wire or lower the fuse; recheck |

## 16. Maintenance

Recheck joints monthly in the first season, then at least yearly: look for green or black corrosion, brittle insulation, rodent damage and loose clamps. Retighten clamps. After any storm or nearby strike, inspect before reconnecting (ch 8). Replace any wire with exposed copper at once. Keep the spare-fuse box stocked and check the sizes against the card.

## 17. Standard, resource-constrained and emergency variants

- **Standard** (supplies work): rated cable, rated fuses, a digital meter. This chapter then cross-checks them.
- **Resource-constrained**: salvaged wire identified by section 5, fuses made and tested by section 12, joints crimped or soldered.
- **Emergency**: no scales or meter. Use fixed generous margins: choose the thicker wire, keep currents low, make the fuse small. Never run more than 5 A on wire thinner than your smallest salvage wire without a fuse.
- **Last resort**: only a battery and a bulb. Brightness shows that current flows; it is not a measurement. Make no safety claim from it.

## 18. Writable batch sheet (print and copy)

```
Wire source ________  Span of 20 turns ____ mm   d = ____ mm  AWG ~ ____
Loop length ____ m   r (ohm/km) ____   R = r x L/1000 = ____ ohm
Source V ____  current I ____ A   drop = I x R = ____ V (____ %)
Loss = I^2 R = ____ W
Fuse rating ____ A   sample opened at ____ A (date ____)
Joint temperature check: ____   Tester ____   Date ____
```

## 19. Resource use and environmental limits

Copper is a scarce reclaimed material. Thin wire wastes energy; thick wire wastes copper. Damp places and salt air corrode joints. In a dry dusty building or a straw barn, wire heat is a fire risk. Frost: ice on outdoor wire adds load and makes insulation brittle; rubber insulation cracks at low temperature. Rodents chew insulation: use conduit or bury below the rodent zone.

## 20. Quick-reference tables

Resistance by gauge: Table 5.1. Heat per metre: Table 6.1. Safe continuous current: Table in section 7.2. Fusing current of wire: section 12.2. Drop formula: dV = 2 L I rho / A, with L one-way. Divider: R_x = R_k V_x / (V_s - V_x). Fault current: V / R_total. Loop rule: always twice the one-way length.

## 21. Figure list

1. D04-F01 (existing file `development/illustrations/D04-F01-wire-loop-and-drop.svg`): the current loop out and back, with drop shown along each leg.
2. Coil-span measurement: 20 turns of wire on a pencil, rule laid along the span.
3. AWG scale: wire sizes drawn to actual diameter for AWG 6 to 30 beside a millimetre scale.
4. Joint types: crimp, clamp, wrapped and soldered splice, with the insulation layers cut away.
5. Home-made fuse: base, two screw terminals, wire with slight sag, label.
6. Fuse-test setup: battery, lamp bank, ammeter, fuse, steel box with screen, in plan view.
7. Fuse ladder: lamp, branch, main, with ratings and a fault marked.
8. Cutaway of a clay insulator on a standoff showing the creepage path.

## 22. Verification notes

**Sources folded in:** `development/D04/D04-ch1-20261204T070000Z-conductors-resistance-and-voltage-drop.md` (all sections: AWG formula and table, loop resistance, drop and loss, temperature effect, divider method, heating and fusing, batch sheet); library Vol 5 ch 3 sections 6.1 to 6.5 (ampacity table, fuse rule, joints, switches); library Vol 9 ch 3 sections 2.3, 2.9, 2.10 (voltage and distance, fuse ladder, aluminium); `development/CERAMICS-001.md` items 041 to 045 and `CERAMICS-002.md` items 046 to 049 (clay screening, drying, firing, cones). Script `review/calc/D04_wire_dropcalc.py` (existing) agrees with the tables here; this chapter's own script is `manuscript/D04/calc/ch02_conductor_calc.py`.

**Safety-critical items for the verifier, first:**

1. Section 7.2: the ampacity table is from the library source and was not checked against CSA C22.1. The half-ampacity margin is a practice rule, unverified.
2. Section 12.2 and 12.4: the Preece-form fusing constant (80, d in mm) is from memory; fuse behaviour multiples (1.5, 2 to 3 times) are general statements, not read from a source. Breaking capacity of salvaged blade fuses and a.c. breakers on d.c. above 48 V is uncertain.
3. Section 6.1 and 6.2: copper resistivity and the temperature coefficient come from weak sources (a question-and-answer page); 1.724e-8 is the older standard but was not read in a primary source.
4. Section 5.5: copper density 8960 kg/m3 from memory.
5. Section 5.2 and 5.4: enamel thickness, the iron-to-copper resistivity ratio, aluminium resistivity.
6. Section 11.3: the 10% water-absorption limit for clay is my own judgement; the firing, drying and shrinkage figures are from a tropical brick source adapted for a cold climate and not tested here. The clay screening is not an insulation qualification.
7. Section 10.3: the 10 C hot-joint rise; section 14: support spacing.
8. Section 11.2: wax softening temperature and cold-brittleness of insulations.
9. Section 6.3: the 3% and 5% drop targets.
10. Section 6.4: typical battery internal resistance.

**Not done:** specialist review; a second person's re-run of the script; a bench or load test of any wire, joint, fuse or insulator; a reader walk-through.
