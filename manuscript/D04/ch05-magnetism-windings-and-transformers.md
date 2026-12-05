# D04 Chapter 5: Magnetism, windings and transformers

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05 by task T5. Not reviewed by an electrician, an electrical engineer or a transformer maker. Not field tested; no coil, magnet or transformer in this chapter was wound or run in the writing run. Numbers marked `[UNVERIFIED]` were not checked against a source; see section 22. Every worked number in sections 5 to 14 was computed by `manuscript/D04/calc/ch05_calc.py`; its output is `ch05_calc.out.txt` beside it, and the letter after "calc" in the text (calc A to calc N) names the block of that output.

How other volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed manuscript plans; A04, A06, A08 and D05 by volume only. Chapters of this volume are "ch 1", "ch 2" and so on.

Region: the source text was written for central Alberta, where the mains is 60 Hz, 120 and 240 V single-phase, and where a cold, dry winter makes insulating varnish slow to dry and raises the static and brittleness problems of fine wire. The one place-dependent figure in this chapter is the frequency; the formulas are given in terms of f, so they work at 50 Hz as well.

## Purpose and when to use this chapter

Use this chapter when you must **make, repair, test or safely use a wound part**: an electromagnet, a relay or sounder coil, an inductor or choke, a transformer, or the coils of a generator or motor (the last two are finished in ch 6 and ch 7). A05 ch 9 tells a household how to use salvaged transformers and keep a low-voltage system alive; A09 ch 8 and ch 9 use transformers in a village network and a telegraph. This chapter is the design level: what the numbers mean, how to read an unknown part, how to wind a new one and how to refuse a bad one.

It does these jobs:

1. Give the working units of magnetism and the three formulas that decide almost every design (sections 5 and 11).
2. Show how to find and judge iron, and what to do with it (section 6).
3. Identify, measure and insulate magnet wire (section 7).
4. Describe winding technique and a winding jig (section 8).
5. Design and test electromagnets, solenoids, relays and sounders (section 9) and inductors (section 10).
6. Design, build, rewind, test, cool and connect a small transformer (sections 11 to 14).

## 1. Do this first: the winding card

Copy and pin at the winding bench.

```
WINDING CARD                              place ________  date ______
 1  A TRANSFORMER WORKS BOTH WAYS. Feed 24 V into a 120:24 V
    transformer's low side and 120 V appears on the other side.
    Treat every winding as live until proved dead (ch 1 s.7).
 2  NEVER OPEN THE SECONDARY OF A CURRENT TRANSFORMER while its
    primary carries current: thousands of volts can appear.
 3  FIRST POWER-UP of any salvaged or new mains transformer:
    through a fuse AND a lamp limiter, one hand behind the back.
 4  A MICROWAVE-OVEN TRANSFORMER'S HIGH-VOLTAGE SIDE (about 2 kV)
    AND ITS CAPACITOR ARE NOT TO BE USED OR OPENED. Remove or
    discharge only as in section 12.4.
 5  OIL-FILLED OR PAPER-AND-TAR TRANSFORMERS MAY HOLD PCBs. Do not
    open, burn or handle leaked oil. Leave them.
 6  A COIL STORES ENERGY. Breaking a loaded coil's circuit makes a
    spark and a high voltage spike. Switch with a diode or snubber.
 7  FIRE: a hot core or winding is overloaded or shorted. Fuse the
    primary; stop at the first smell; never leave a new unit on.
 8  Above 50 V a.c. or 120 V d.c., or any mains voltage: trained
    person, second checker, proven isolation (ch 1).
 9  VARNISH AND ENAMEL: no flame near solvents; burning enamel or
    shellac smoke is toxic; work with moving air.
10  CORE EDGES CUT. Gloves when stacking laminations.
```

**If you do only three things:** put a fuse and a lamp limiter in front of every transformer the first time it is energised; never touch any lead of a winding that could be live from the other side; and measure insulation resistance (ch 3 section 12) before the first power-up.

## 2. Safety warnings (read twice)

1. **Voltage rises through a step-up.** A transformer does not know which way it is meant to run. A 120 V to 24 V unit fed with 24 V gives about 120 V at the other winding, and a unit rewound for a high secondary may give hundreds or thousands of volts from a small supply. Mark the highest voltage a winding can reach on the case in paint.
2. **Back-feed.** A generator or battery inverter connected to the low side of a transformer energises the high side, and a line worker three kilometres away may be touching it. Isolate, lock and earth (ch 1 section 7) and keep a break between a source and any line another source could feed (ch 8 section 14).
3. **Stored energy in coils.** The energy in a coil is E = 0.5 L I squared. An iron-cored coil of 114 mH carrying 2 A holds 0.23 J (calc J), little compared with a capacitor but enough to make a hot spark when the circuit is broken, to burn relay contacts and to drive a high spike back into a transistor or a person's hand. Put a diode (cathode to the positive side) across a d.c. coil, or a resistor and capacitor across the contacts.
4. **Open current transformer.** A ring with a few turns on a wire in a switchgear panel is probably a current transformer. If its secondary is opened while the wire carries current it generates a dangerous voltage. Short its leads before disconnecting them. Do not treat one as a salvage source of "free iron" until it is isolated and proved.
5. **Microwave-oven transformers (MOTs).** The primary is mains voltage, the secondary is about 2 kV [UNVERIFIED, source], and a capacitor of about 1 uF at 2 kV stores about 2 J (calc M) and must be discharged. The high-voltage section is not used here; the core and the primary are the useful parts (section 12.4).
6. **Fire and heat.** A transformer loses power as heat in the copper and the iron (calc E: 11.9 W in a 100 VA unit). A hot or smelling unit is overloaded, shorted between turns or saturated. Switch off at once. Do not enclose a transformer in a tight box without a way for heat to leave.
7. **Fumes and solvents.** Shellac and varnish thinners are flammable. Burning enamel and plastic smoke is toxic (A09 ch 6 and ch 8 give the shop rules). Old cloth and paper insulation from before the 1980s may contain asbestos [UNVERIFIED]; do not sand, burn or shake it out; wet it, bag it and leave it (A03, A06).
8. **PCBs.** Pole-mounted and old oil-filled transformers and fluorescent-lamp ballasts may contain PCBs (library Vol 9 ch 3). Do not open or burn them (D02 for chemical hazard).
9. **Magnets.** Neodymium magnets pinch, break fingers and shatter; keep them away from instruments and pacemakers (ch 6 section 7.4).
10. **Core edges and laminations** cut like paper; wear gloves.

## 3. Prerequisites and cross-references

You need ch 1 (isolation, power, a.c., frequency, sections 7 to 13), ch 2 (wire size, resistance, insulation, fuses; the AWG formula is used here without re-derivation) and ch 3 (meter use, insulation tester, the frequency check, section 5 and 12). Ch 4 is not needed except for battery-driven coils.

Other volumes: A04 (iron, copper, annealing, wire drawing, clay and varnish chemistry, shellac), D05 (winding machines, lathe and jig work, bearings), A05 ch 9 (household use of transformers, low-voltage wiring), A09 ch 8 (village use), A09 ch 9 (telegraph, relays and induction coils), A07 ch 6 and 7 (energy and electricity principles), A03 (burns), D02 (varnish, shellac, epoxy and resin as chemicals).

Used by: ch 6 (alternator coils, regulation, turn scaling), ch 7 (motor rewinding), ch 8 (line transformers), ch 9 (lamp and heater loads), ch 10 (power-supply transformer, inductors), ch 11 (chokes and relay drivers), ch 12 (commissioning and tables).

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute or how to make it |
|---|---|---|
| Magnet wire | new enamelled copper, 0.1 to 2 mm | wire salvaged from motors, transformers, solenoids, ballasts (section 7); the older the insulation, the less you can trust it |
| Core iron | silicon-steel E and I laminations, 0.35 to 0.5 mm | laminations from dead mains transformers, ballasts, big relays; soft-iron wire bundle; stacked sheet from steel cans and tin plate for a rough choke (section 6) |
| Bobbin or former | moulded plastic | cardboard tube, glued fibre or wood cheeks, varnished hardwood, ceramic (ch 2 section 11) |
| Winding jig | lathe with a counter | hand-crank jig of a wood block, shaft and end plates (section 8.2), or a bicycle hub; D05 for a geared winder |
| Turns counter | mechanical counter | tally marks every 100 turns; counter from a bicycle odometer on a cam; a magnet and a reed switch |
| Layer paper | kraft or presspaper, 0.05 mm | waxed paper, thin parchment, varnished tissue; never ordinary writing paper with moisture |
| Varnish | transformer or insulating varnish | shellac in alcohol (flammable), oil varnish, thin epoxy; dried warm (60 to 80 degrees C source figure) |
| Slot or insulating tape | varnished cambric, tape | cotton tape soaked in varnish; polyester film from salvage |
| Sleeving | glass-cloth or fibre sleeves | thin tubing from salvaged wire, paper tube dipped in varnish |
| Fuse and lamp limiter | rated fuse, lamp in series | ch 2 fuse; lamp at least 100 W, voltage-rated for the supply |
| Meter, insulation tester, clamp meter | ch 3 | the 48 V d.c. tester of ch 3 section 12; meter-free methods of ch 3 section 7 |
| Wire gauge | micrometer | 20-turn span method (ch 2 section 5.2) |
| Eye protection, gloves | | |

## 5. Magnetism in working units

You need three quantities and two relations. Everything else is detail.

- **Flux density B** (tesla, T): how strong the magnetism is in the iron or the gap. Good transformer steel is run at about 1.2 to 1.5 T; it saturates (no longer takes more flux) at about 1.5 to 2 T [UNVERIFIED: remembered textbook values, not read in a source this run].
- **Ampere-turns (At):** turns times current in a winding. This is the "push" that drives flux round the magnetic circuit.
- **Magnetic circuit:** the iron path plus any air gap. Iron has a large permeability (relative permeability of a few hundred to a few thousand [UNVERIFIED]), so a tiny air gap needs far more ampere-turns than a long iron path. **The gap decides.**

The two relations are:

1. **Flux in a gap:** B = mu0 N I / g, where mu0 = 4 pi times ten to the minus seven, g is the total air gap in metres (both gaps of a U magnet) and the iron path is neglected. Valid while B is below saturation.
2. **Force at a gap:** F = B squared times A / (2 mu0), with A the pole area in square metres.

**Worked example (calc D).** A relay coil of 2,000 turns carrying 25 mA is 50 At. With a total gap of 3 mm, B is 0.021 T and the pull on a 1 cm squared pole is 0.02 N, which is too weak to move a stiff armature; with the gap closed to 1 mm, B is 0.063 T and the pull is 0.16 N (about 16 gf). Pull rises as the gap shrinks, which is why a relay armature "snaps" shut and why the **armature gap and the spring are the adjustment** (section 9). A lifting magnet of 600 turns at 2 A (1,200 At) with a 2 mm total gap and a 10 cm squared pole gives B about 0.75 T and about 226 N (23 kgf); at a 1 mm gap the formula says 1.5 T and the iron saturates, so the real pull stops near 900 N (about 91 kgf) however much current is added. Saturation is the ceiling of every iron-cored device.

**Alternating flux.** A winding of N turns on a core of net area A (m squared), with sinusoidal flux of peak density B_max at frequency f, develops

V rms = 4.44 f N A B_max  [the standard textbook transformer EMF equation, not re-read in a source this run]

This is the fundamental design equation of section 11. Because voltage is fixed by the supply, **the flux in a transformer core is set by the supply voltage and frequency, not by the load**: B_max = V / (4.44 f N A). If volts rise or frequency falls, B_max rises and the core saturates (section 13.4).

**Loss in iron.** Alternating flux in a core causes **hysteresis loss** (energy lost turning the magnetism round) and **eddy-current loss** (currents induced in the iron). Eddy loss falls as the square of the lamination thickness: halving 1.0 mm to 0.5 mm cuts it to a quarter (calc L). That is why cores are stacks of thin sheets insulated from one another, and why a solid iron core in an alternating field overheats.

## 6. Iron: finding, judging and cutting

**What to look for.** Silicon-steel laminations in E-shaped and I-shaped pairs from dead mains transformers, ballasts, motor stators and welder transformers. They are thin (about 0.35 to 0.65 mm), have a dull or varnished surface and ring when dropped, not clink.

**What to avoid.** Solid iron or steel bar for an a.c. core. Rusty, bent or pitted laminations. Cores with burnt varnish or evidence of overheating (blue or purple colours). Ferrite (the grey brittle pieces in modern chargers) is a different material with different limits and is not for this chapter's formulas. Cores of unknown steel may have a poor loss figure; test them (section 13).

**Judging a lamination stack.**
1. Count and measure: the centre-leg width w and the stack thickness give the gross area. Multiply by a stacking factor of about 0.9 for net iron area, because of insulation and air [UNVERIFIED].
2. Check each lamination for flat surface and no burrs. Burrs short laminations and increase loss.
3. Weigh the core. Loss at 1.2 T may be 2 to 4 W per kilogram for ordinary salvaged steel [UNVERIFIED]; a 3 kg core then loses 6 to 12 W continuously (calc E).
4. If there is no insulation between laminations, a very thin coat of shellac or oil varnish on each sheet, dried, restores it.

**Cutting and stacking.** Cut laminations with a hacksaw or shears and anneal to relieve the stress of cutting if you can (A04). Stack E and I pieces alternately (an E facing up, the next facing down) so the joints overlap, then clamp with bolts insulated from the iron by paper sleeves. A bolt that touches every lamination makes a short-circuited turn; insulate it. Fit the I-pieces tight to the E-pieces; every air gap in a transformer core increases the magnetising current.

**Soft-iron wire and cans.** For a rough choke or electromagnet, a bundle of soft iron wire, packed and wrapped, or rolled strips of mild steel with varnish between layers, is better than a solid bar. Its losses are higher than silicon steel [UNVERIFIED]; use it only at low frequency and for small power.

**Magnets.** Permanent magnets (loudspeaker, microwave oven and hard-drive magnets) are used as is. They are not part of a transformer.

## 7. Magnet wire and insulation

**Diameter and gauge.** Use the AWG formula and table of ch 2 section 5. The ch 2 span method works for magnet wire if you add the enamel: enamel thickness on magnet wire is a few hundredths of a millimetre [UNVERIFIED; open item carried from the D draft]. Measure a hand-wound span after scraping the enamel off at the point of measurement, or the gauge will read one size too large.

Calc A gives the table used in this chapter (bare copper, 2.5 A per mm squared as a planning current density):

| AWG | d bare, mm | area, mm2 | ohm per m (1.724e-8) | A at 2.5 A/mm2 |
|---|---|---|---|---|
| 14 | 1.628 | 2.081 | 0.0083 | 5.2 |
| 16 | 1.291 | 1.309 | 0.0132 | 3.3 |
| 18 | 1.024 | 0.823 | 0.0209 | 2.1 |
| 20 | 0.812 | 0.518 | 0.0333 | 1.3 |
| 22 | 0.644 | 0.326 | 0.0530 | 0.8 |
| 24 | 0.511 | 0.205 | 0.0842 | 0.5 |
| 28 | 0.321 | 0.081 | 0.2129 | 0.2 |
| 30 | 0.255 | 0.051 | 0.3385 | 0.13 |
| 34 | 0.160 | 0.020 | 0.8559 | 0.05 |
| 38 | 0.101 | 0.008 | 2.164 | 0.02 |

**Current density.** The planning figure of 2.5 A per mm squared for a small, naturally cooled, continuously loaded winding, and 3 to 4 for short duty or good ventilation, is a commonly quoted rule of thumb [UNVERIFIED: not read in a source this run; no ampacity table has been opened in D04]. It is not the same as the safe current in a wire in a cable (ch 2 section 7): a coil is buried in its own heat. When in doubt, use a lower number and test the temperature rise (section 13.3).

**Insulation classes.** Plain enamel and old oil varnish survive about 105 degrees C hot-spot [UNVERIFIED, from memory of common classes]. Modern polyester and polyurethane enamels are better, but you cannot tell which you have. Treat unknown wire as class 105 and keep the winding below about 70 to 80 degrees C measured by resistance (section 13.3), to leave margin for hot spots.

**Checking salvaged wire.**
1. Scrape a short length: bright copper means copper; silver or white may be aluminium (heavier loss, brittle joints; do not mix with copper and do not solder it like copper).
2. Look for darkened, cracked or flaky enamel; bend a short length round a pencil and look for cracks under a lens or against light.
3. Test a 1 m sample of the wire for continuity and for short to a nearby bare metal rod by 500 V insulation test [UNVERIFIED value] if you have the tester of ch 3 section 12; otherwise twist two lengths together and put 24 V across them for a few minutes and look for smoke.
4. If the wire is brittle or cracking, do not use it.

**Joins.** Strip enamel with a knife or fine abrasive, or with a drop of hot solder on a flux (A04). Solder, sleeve and tie every join; keep joins outside the coil body where they can be inspected. A bad join on a fine wire is the commonest open-circuit failure (section 16).

**Layer, interwinding and outer insulation.** Layers of wax paper or varnished tissue between layers of a mains winding prevent turn-to-turn flashover where adjacent layers sit at different voltages. Between the primary and the secondary of a mains transformer put at least two layers of good insulation plus a margin at the sides of the bobbin (a few millimetres) so that creepage paths cannot run round the edge [margin UNVERIFIED]. This is the insulation that decides whether a 120 V primary can put its voltage onto a person touching the secondary. See ch 2 section 11 and ch 8 section 11.

## 8. Winding technique and a winding jig

### 8.1 Plan before cutting

Fix the turns, wire size and layer arrangement on paper. Calc C: a 2,000 turn coil on a bobbin 40 mm wide with 0.34 mm overall wire (0.30 bare plus 0.04 enamel) gets 117 turns per layer and about 17 layers; a build-up of about 6 mm of wire plus about 1 mm of layer paper, so about 7 mm of the 12 mm available depth. The wire mass is about 101 g. If the pile does not fit, use thinner wire, fewer turns, or a taller bobbin. Do the sum before you wind.

### 8.2 A winding jig

Parts: a wooden or metal shaft that fits the bobbin snugly, a pair of end plates, two supports with bearings or smooth holes, a crank, a way to count turns, a tension brake for the wire reel and a bench clamp. Mount the bobbin on the shaft with wedges so it cannot slip. Run the wire from a reel on a spindle with a rag or felt pad pressing it (the tension brake, enough to keep the wire straight and not to stretch it). The counter turns with the shaft: a cam and lever on a reed switch, or tally marks every 100 turns on a notebook. Fine wire (0.1 mm and thinner) breaks at a tension you can barely feel; support it with two fingers wrapped in cloth and wind slowly.

For motor-grade or transformer coils of more than a few hundred turns, a lathe with a counter and a wire guide is much better (A09 ch 7, D05).

### 8.3 Winding

1. **Start lead.** Solder or tie a flexible lead (a short stranded wire) to the wire start, anchor it with tape, and bring it out through a hole or slot in the bobbin cheek. A fine wire carried straight out of a coil breaks at the first bend.
2. **First layer.** Lay turns side by side, touching, with no crossing. Count carefully, a mark every 100 turns.
3. **Layer paper** between layers for any winding above 24 V, and every layer for mains windings. Fold the paper at the ends so the wire cannot slip over the edge.
4. **Bring out taps** (intermediate leads) with a loop of stout flexible wire, insulated sleeve and tape before continuing.
5. **Finish.** Tie the last turns with tape or a thread loop, solder or tie the end to the lead and tape it down.
6. **Insulate** the finished winding with two layers of tape or paper, folded in at the sides, and mark the voltage and turns on the paper.
7. **Test before anything else:** measure the resistance and compare with the predicted value (section 13.1).

**Orderly versus scatter winding.** Orderly layers fill the window best and give the lowest resistance; scatter winding (turns thrown in at random) is acceptable for a relay or a low-voltage coil but wastes space and risks shorted turns because adjacent wires at different potentials touch.

**Two or more windings.** Wind the one that is closest to the iron first (usually the low-voltage winding on a small unit, or the primary on a mains transformer, depending on whether you want it to be the most easily replaced), then insulation, then the next. The winding with the higher voltage should be at a larger distance from the iron and from the other winding. Record the direction of winding so the polarity can be marked.

**Polarity.** If two coils are wound in the same direction with starts at the same end, the start leads are "like polarity". Mark them with a dot. A transformer with the wrong polarity when two windings are connected in series gives zero output instead of the sum, with a risk of heating the copper; find which with a low-voltage test (section 13).

## 9. Electromagnets, solenoids, relays and sounders

### 9.1 What the coil must do

The armature of a relay or sounder needs a certain number of ampere-turns to pull in across its working gap, and a few less to hold in. The source gives a working estimate of 40 to 100 At for a small sounder, for example 2,000 turns at 25 mA = 50 At [library Vol 9 ch 3 section 4.4, flagged there as a working estimate]. A larger armature or gap needs more (calc D).

**Coil table (calc B, mean turn 8 cm, 2,000 turns, 160 m of wire, 12 V supply).**

| Wire | Resistance | Current at 12 V | Ampere-turns | Power | Role |
|---|---|---|---|---|---|
| 0.30 mm | 39 ohm | 308 mA | 615 | 3.7 W | strong local sounder, too hot if left on |
| 0.25 mm | 56 ohm | 214 mA | 427 | 2.6 W | local sounder |
| 0.15 mm | 156 ohm | 77 mA | 154 | 0.9 W | medium |
| 0.10 mm | 351 ohm | 34 mA | 68 | 0.4 W | long-line relay |

These agree with the source table (39, 56, 155, 350 ohm; about 300, 210, 75, 34 mA). The ampere-turns row is new here. A coil at 615 At is far above pull-in; a continuous 3.7 W in a small coil heats it, so reduce voltage or use thinner wire for a holding coil.

**Rule: the coil resistance and the line resistance together set the current: I = V / (R coil + R line).** The coil must give enough ampere-turns at the lowest battery voltage, with a safety factor of two to three on the pull-in current (library source).

### 9.2 Building a relay or sounder

Materials: bobbin with the winding of section 8, soft-iron core (a bolt or nail), springy iron armature on a hinge, adjustable stop and spring, wooden base, contacts if a relay (copper or silver-plated, ideally from a salvaged relay).

1. Wind and test the coil (resistance against calc B).
2. Mount the core in the bobbin and fix the base.
3. Place the armature 1 to 2 mm from the core end. Adjust the return spring so that the armature releases when current stops and pulls in when current flows.
4. Set stops so that the click is audible and so that the armature cannot touch the core (a thin brass or paper shim, called a "residual gap", prevents sticking from residual magnetism).
5. For a relay add a pair of contacts closed by the armature, with an adjustable gap.
6. Test: slowly raise a battery voltage through a series resistor and note the current at which it clicks (pull-in) and at which it releases (drop-out, usually 60 to 75 per cent of pull-in, library source). Use 2 to 3 times the pull-in current in service.

### 9.3 Spark and contact care

A coil switched off at once drives its voltage up until something breaks down: contacts, a transistor or a finger. A diode across a d.c. coil (cathode to the positive end) removes the spike and also slows the release (library pass 2 note): on a local relay it does not matter; on a fast telegraph line, use a resistor and capacitor across the key and keep the diode off the line relay, or add 10 to 100 ohm in series with the diode. A diode on an a.c. coil short-circuits it; use an RC network instead.

### 9.4 Lifting and holding electromagnets

Size them by ampere-turns and gap (section 5). Calc D shows that the pull at a closed gap is limited by iron saturation, so a bigger pole area or more iron is the way to a larger lift, not more current. The coil must be sized for the heat of its duty: a lifting magnet on for minutes at a time can run hotter than a relay, but a continuously held one must be rated for continuous duty and should have a manual release. Never stand under a load carried by a magnet; a power cut drops it (A05 ch 4).

### 9.5 Solenoids

A solenoid is a coil with a moving plunger inside. The pull is greatest when the plunger is nearly home and weakest at the start of the stroke. A d.c. solenoid at rest draws a lot of current; if it fails to close fully it overheats. An a.c. solenoid that jams open draws many times its normal current and burns out in seconds. Fit the correct fuse and make sure the plunger moves freely.

## 10. Inductors and chokes

**Why.** An inductor stores energy in its field, smooths current, filters ripple and limits a rate of change. Ch 10 and ch 11 use it in supplies, filters and oscillators; ch 1 section 13 gives the reactance.

**Iron-cored with a gap (calc J):** L = mu0 N squared A / (g + l_iron / mu_r). For 500 turns on a 4 cm squared core with a 20 cm iron path and mu_r about 2,000 [UNVERIFIED]:

| Gap | L |
|---|---|
| 0 mm | 1,257 mH |
| 0.2 mm | 419 mH |
| 1.0 mm | 114 mH |
| 1.0 mm, mu_r 500 | 90 mH |

With a 1 mm gap the inductance depends little on the iron's quality, which is why chokes carrying d.c. are gapped: the gap holds the flux back below saturation. The flux density at 2 A is 1.14 T, close to the limit; above about 2.6 A (1.5 T) the core would saturate and the inductance would collapse (calc J). Check B = L I / (N A) against saturation before building. Stored energy at 2 A is 0.23 J.

**Air-core.** Wheeler's formula in inches, L (uH) = r squared N squared / (9 r + 10 l), is remembered and has not been checked in a source this run [UNVERIFIED]. Calc J gives r = 0.5 in, l = 1.0 in, N = 50: 43 uH. The long-solenoid formula gives 63 uH for the same coil, an overestimate for a short coil, so use the Wheeler value or measure. For radio use, winding practice and tuning belong to A05 ch 12 and A09 ch 9.

**Winding practice.** Wind neatly on a cardboard, ceramic or plastic former and brush with shellac to keep the turns from moving. Wind iron-cored chokes on a bobbin around the leg of an E-core with the gap set by a spacer of paper or card. For a headphone or telephone coil, 0.05 mm wire, 3,000 to 4,000 turns (library pass 2 correction), which is fragile; salvage first.

**Measuring inductance without a bridge.** Put the coil in series with a known resistor R across a known a.c. voltage at known f; measure the voltages across each; Z = V coil / I and X = sqrt(Z squared - R coil squared), L = X / (2 pi f). Ch 1 section 13 gives the arithmetic.

## 11. Transformer design

**What a transformer does.** Two windings on one core. Voltage ratio equals turns ratio: V1 / V2 = N1 / N2. Ampere-turns balance: N1 I1 is approximately N2 I2 for the load part of the current. Power in is approximately power out plus losses.

### 11.1 The design steps (calc E)

Example: 120 V : 24 V, 100 VA, 60 Hz, silicon steel at B_max = 1.2 T, stacking factor 0.9 [both UNVERIFIED].

1. **Core.** The gross core area is roughly 1.0 to 1.2 times the square root of VA in cm squared (10 to 12 cm squared here) [UNVERIFIED, rule of thumb]. A centre leg 3.2 cm wide with a 4.0 cm stack gives 12.8 cm squared gross and 11.5 cm squared net.
2. **Turns per volt.** 1 / (4.44 f A B_max) = 1 / (4.44 x 60 x 11.52e-4 x 1.2) = 2.72 turns per volt.
3. **Turns.** Primary 120 x 2.72 = 326 turns. Secondary: 24 V plus 5 per cent for the drop under load = 25.2 V, so 68 turns.
4. **Currents.** Primary about 100 / 120 / 0.9 = 0.93 A (the 0.9 is an efficiency and power-factor estimate); secondary 100 / 24 = 4.17 A.
5. **Wire.** At 2.5 A per mm squared: primary 0.37 mm squared, so AWG 21 (0.723 mm bare, 0.410 mm squared); secondary 1.67 mm squared, so AWG 14 (1.628 mm, 2.081 mm squared).
6. **Window check.** Copper area is 235 mm squared in total; with a fill factor of 0.35 (wire, insulation and clearances occupy about two thirds of the window) the window must be about 6.7 cm squared. An EI core of centre leg w has a window of w/2 by 1.5 w, so 7.68 cm squared here: it fits. The 3.0 x 3.0 cm core and the 3.0 x 4.0 cm core in the same calc do not fit; a bigger core fixes it, not more squeezing of wire.
7. **Resistance and loss.** Primary 1.78 ohm, secondary 0.085 ohm at 20 degrees C, copper loss 1.5 W + 1.5 W = 3.0 W. Core mass about 2.96 kg; core loss 5.9 to 11.8 W at 2 to 4 W per kg. Efficiency about 89 per cent at 3 W per kg. Total loss 11.9 W gives a temperature rise estimate of about 28 K above the room with a crude 10 W per square metre per kelvin surface figure [all three heat figures UNVERIFIED].
8. **Regulation.** Resistance seen from the secondary including the primary is 0.156 ohm; at 4.17 A the drop is 0.65 V, 2.7 per cent. The 5 per cent addition in step 3 covers it.

**What to adjust if the check fails.** Use a bigger core (not a thinner wire); lower B_max by adding turns (more iron per volt means fewer turns and a smaller window; fewer iron means more turns); lower the current density (this makes the window need larger). The three trade against each other; iterate on paper.

### 11.2 Taps and several secondaries

Wind taps at turns found from the turns per volt. If one secondary supplies two voltages, wind the larger and tap it. Two identical secondaries can be connected in series (add) or parallel (current doubles), only if their polarity and voltages are matched to within a fraction of a volt (a mismatch drives a circulating current through the copper).

### 11.3 Frequency and volts per hertz (calc G)

B_max is proportional to V / f. A 60 Hz transformer at 120 V and 1.2 T runs at 1.44 T at 50 Hz and 120 V, 1.33 T at 54 Hz and 120 V, 1.6 T at 45 Hz and 2.4 T at 30 Hz; it magnetises heavily, heats and in the worst case burns. **Keep volts and hertz moving together** (a hydro or engine set that slows under load lowers both, library Vol 9 ch 3 section 2.6; ch 6 section 14.2). A transformer built for 50 Hz is safe at 60 Hz (B drops to about 1.0 T). A 400 Hz aircraft transformer on 60 Hz has far too few turns. Check the nameplate.

### 11.4 Rating and short circuit

A transformer is rated in VA (kVA), set by temperature and not by current alone. Ch 8 section 11.2 gives the short-circuit arithmetic for a pole unit. For the small unit of calc H, 1 kVA, 240:24 V, 5 per cent impedance [UNVERIFIED typical]: rated secondary current 41.7 A, primary 4.17 A; fault current if the secondary is shorted, about 833 A on the secondary and 83 A on the primary, ignoring the supply's own impedance. Fuse the primary at 1.5 to 2 times rated current (6.2 to 8.3 A here) with a time-delay fuse so that it rides out the switch-on surge (section 14), and protect the secondary at the limit of its wire.

### 11.5 Isolation and the autotransformer

A separate-winding transformer keeps the secondary electrically apart from the mains: a person touching one secondary lead and earth gets nothing unless the secondary is itself earthed. An **autotransformer** (one tapped winding) does not: a 240 V to 120 V autotransformer is joined to the mains throughout. Use an isolating transformer for any bench supply. A transformer of high winding-to-winding insulation (section 7) and an earthed screen between windings reduce leakage further.

## 12. Transformer construction, rewinding and salvage

### 12.1 Reading an unknown transformer (turns per volt)

1. Put the unit on the bench, no connection to anything.
2. Measure the resistance of every winding and between each winding and the core, with a meter and the ch 3 insulation tester (section 13.1). The higher-voltage winding has higher resistance and thinner wire: primary tens to hundreds of ohm, secondary a few ohm (library Vol 9 ch 3).
3. **Test winding:** wind 10 turns of insulated wire through the window around the core (or use an existing loose winding). Energise the primary at its rated voltage through a fuse and lamp limiter (section 13.2). Measure the voltage on the test winding. Calc F: 10 turns read 3.31 V, so 3.02 turns per volt; a 120 V winding has 363 turns, a 12 V winding 36.
4. From the turns per volt and the net core area, calculate B_max = V / (4.44 f N A) (calc F: 1.08 T in that core, below 1.2). If the answer is above about 1.5 T the core is saturating, a signal that the unit is run too hard or built for a higher frequency [UNVERIFIED limit].
5. If B_max comes out above 1.5 T at the stated primary voltage, either the unit's nameplate is wrong or the core is not what you think. Do not use it at full voltage.

### 12.2 Rewinding

1. **Before disturbing anything**, record every winding: the turns (count as you unwind), the wire gauge, the layer arrangement, the insulation and the start and end positions. Photograph and sketch (A04 and library Vol 5 ch 3 section 8.5.1 for motor rewinds).
2. **Remove the core** by taking out the clamp bolts or by cutting varnish with a knife; support the laminations in order so they can be restacked. Varnished cores may need warming (about 80 degrees C in a warm oven) to free them.
3. **Unwind** and save the wire and the insulation as pattern.
4. **Clean the bobbin** and repair or replace insulating cheeks and the primary-to-secondary barrier.
5. **Rewind** the new winding on the old pattern with the number of turns for the new voltage: **turns are proportional to volts**, so for the same core double the turns, double the volts (library Vol 9 ch 3 section 5.8). Keep the same current density, so halve the wire area when doubling the turns.
6. **Insulate, varnish and bake** (section 12.5).
7. **Test** (section 13).

### 12.3 Constructing a new transformer

Make the former from fibre or hardwood with cheeks. Lay out the windings so the primary and secondary are separated by an insulating barrier. Wind the primary first (for a 120 V winding with many turns of thin wire, the one that is hardest to wind), insulate, wind the secondary, insulate. Assemble the laminations E and I alternately, insert paper-insulated bolts, tighten, and add a bracket or case. Earth the core and clamps to a protective earth lead (ch 8 section 11.5); a core that touches nothing live must still be earthed, because a faulted winding can put the whole core at mains voltage.

### 12.4 Microwave-oven transformer: removing the high-voltage side

A microwave-oven transformer is a cheap, heavy core and a mains primary of thick wire with a sturdy, shaped insulating barrier. It is a recognised salvage source of iron. The scope here is limited to **removing** the high-voltage winding to make a low-voltage, high-current transformer.

1. Isolate and prove the oven dead; unplug it. Discharge the high-voltage capacitor with an insulated, resistor-bridged tool, not a screwdriver, and hold the leads to the case for a minute; verify with a meter on a high range before touching it (about 2 J at 2 kV for a 1 uF capacitor, calc M). The capacitor and the diode are not reused.
2. Remove the transformer. Do not use the heater winding, and do not power it from the mains until the secondary has been dealt with.
3. Drill or cut out the secondary (thin wire, many turns) with great care, protecting the primary beneath. In some units the primary is wound first and the secondary on top; in others they sit side by side. Do not cut into the primary.
4. Use a test winding to get turns per volt (section 12.1). Calc M: 5 test turns read 4.2 V on 120 V gives 1.19 turns per volt: 12 V needs 14 turns, 24 V needs 29 turns. A 40 A winding at 2.5 A per mm squared needs about 16 mm squared, about AWG 5, which often will not fit the window; derate the current or use a bigger core.
5. Insulate heavily between the primary and the new secondary (section 7) and fuse the primary.
6. A unit rewound this way is for low-voltage, high-current use only: a charger, a bench supply or a spot-welding or heating supply, subject to the ch 9 warnings.

If the work is not clearly understood, do not open the high-voltage section. Take only the outer parts and leave the transformer for someone trained (library Vol 9 ch 3).

### 12.5 Varnishing and baking

Dip or brush the finished winding with shellac in alcohol or oil varnish; let it drain; dry warm (60 to 80 degrees C is the library figure) for several hours; repeat. Varnish fills the spaces between turns, stops vibration, keeps out moisture and conducts heat. In cold Alberta winters, dry the varnish indoors; a cold, damp coil does not cure, and wet varnish can later outgas. Do not bake near a flame; keep solvent vapours away from heaters. Epoxy potting gives the best seal, but a potted coil cannot be repaired.

## 13. Testing

Test in this order. Stop at the first failure.

### 13.1 Dead tests (no power)

1. **Continuity and resistance** of each winding. Compare with the calculated value (calc E: primary 1.78 ohm, secondary 0.085 ohm at 20 degrees C). A winding more than 10 per cent low suggests shorted turns [UNVERIFIED margin]; more than 10 per cent high suggests a poor joint, thin wire or miscounted turns. A very low secondary resistance (milliohms) needs a four-wire or divider method (ch 3 section 7).
2. **Insulation:** each winding to core, and winding to winding, with the ch 3 insulation tester. Rule of thumb: at least 1 megohm per kilovolt plus 1 megohm [UNVERIFIED]; 1 to 2 megohm for a 120 V unit. A reading that falls as you watch means moisture; dry the unit and retest.
3. **Polarity** of two windings by series test at reduced voltage: connect the primary and secondary starts together, apply a low voltage to the primary, and read the voltage across the free ends. The sum of the two means the start-to-end connection is series-aiding; the difference means series-opposing.

### 13.2 First power-up

1. Fuse (1.5 to 2 times rated primary current, time-delay) and lamp limiter in series with the primary. A 100 W, 120 V lamp has a hot resistance of 144 ohm and limits a shorted primary to 0.83 A (calc I); on a 240 V supply, use a lamp rated for 240 V.
2. Secondary open. Energise. **A healthy transformer makes the lamp glow dimly or not at all**, because it takes only the magnetising current. A lamp at full brightness means a short or saturated core: switch off.
3. If the lamp is dim, bypass it only with the fuse still in circuit, stand clear and measure the no-load secondary voltage against the turns ratio.
4. The no-load (magnetising) current should be a small fraction of the full-load current, perhaps 5 to 20 per cent for a small unit [UNVERIFIED]; a no-load current approaching full load means too few turns, a gap in the core or saturation.
5. Leave it on for 30 minutes at no load. The core should be only slightly warm and there should be no buzz louder than a quiet hum, no smell, no smoke.

### 13.3 Load test and temperature

Load with a resistor or lamps in steps up to rated current, measure primary and secondary voltage and current (clamp meter), and watch the temperature. **Measure the winding temperature by resistance**, not by touch: T2 = (R2 / R1)(234.5 + T1) - 234.5 for copper [234.5 is the textbook constant, UNVERIFIED]. Calc K: a winding of 10.0 ohm at 20 degrees C that reads 11.6 ohm hot is at 61 degrees C, a rise of 41 K. Keep the mean below about 70 to 80 degrees C for class 105 insulation [UNVERIFIED]. Run until the temperature stops rising (an hour or more for 100 VA).

### 13.4 Saturation test

Raise the primary voltage in steps (a variac or a series arrangement of tapped windings, by a trained person only) and watch the no-load current; it rises sharply when the core saturates. The knee shows how much margin remains. This test is for trained people only because it runs windings above rated voltage.

### 13.5 Record

Write on the case: date, rated V, VA, turns, wire, insulation resistance, no-load current and temperature rise, maker (you), and the highest voltage the unit can produce.

## 14. Cooling, enclosure, connection and protection

1. **Heat leaves by the surface.** A small, closed box traps heat; for continuous load a vented case or open frame gives about 10 W per square metre per kelvin [UNVERIFIED] by natural convection; a 100 VA unit's loss of about 12 W at 0.042 m squared of surface gives about 28 K above room (calc E).
2. **Do not stack** transformers or wrap them in cloth. Keep combustible material 100 mm away (clearance figure from the author, not a source) [UNVERIFIED].
3. **Earth the core and any case** (ch 8 section 12). Use an insulated bushing where leads pass through a metal case.
4. **Terminal cover.** Cover every terminal that can carry more than 50 V a.c. or 120 V d.c. so that a finger cannot reach it.
5. **Fuses:** primary time-delay fuse at 1.5 to 2 times rated; secondary at the limit of the wire (ch 2 section 12).
6. **Surge on switching.** When a transformer is switched on at an unlucky point of the cycle its core can take many times its rated current for a few cycles (called inrush). A time-delay fuse or a soft start through a resistor avoids nuisance trips. The size of the surge was not calculated in this chapter [UNVERIFIED]; measure it with a clamp meter whose peak function works.
7. **No back-feed:** use a transfer switch or a physical break between any source and a house wiring (ch 8 section 14).
8. **Transformer in reverse:** only with the nameplate, a trained person and a second checker (ch 8 section 11.4).
9. **Label** the case with the maximum voltage at any terminal.

## 15. Procedure: from need to a tested, connected transformer

1. State the need: input voltage and frequency, output voltage and current, duty (continuous or short).
2. Look first for a salvaged transformer with the right ratings (library Vol 9 ch 3). A salvaged unit that has been tested is better than anything you can wind.
3. If you must wind one: choose the core (section 6), compute the design (section 11), check the window.
4. Prepare wire, bobbin, insulation and jig (sections 7 and 8).
5. Wind and insulate; test each winding after winding (section 13.1).
6. Assemble the core, varnish, bake, test again.
7. First power-up as in section 13.2; load test as in section 13.3.
8. Fit fuse, earth, cover and label (section 14).
9. Record in the electrician's log (ch 12).
10. Connect to the system only after isolation and proof of dead (ch 1 section 7) and with the second checker present.

## 16. Failure modes and troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Lamp limiter bright at first power-up | shorted turns, short to core, wrong voltage, saturated core, short on secondary | switch off; dead tests (section 13.1); check the nameplate |
| Hum louder than a quiet buzz | loose laminations, saturation, too-high voltage or too-low frequency | tighten bolts and wedge; reduce volts per hertz |
| Hot core, cool windings | too much iron loss: bad steel, overvoltage, low frequency, shorted laminations | measure B (section 12.1); check bolt insulation |
| Hot windings, cool core | overload, too-thin wire, shorted turns | measure resistance rise (section 13.3); reduce load |
| Output voltage low | too few secondary turns, heavy drop, shorted turns, wrong tap | recount; measure no-load |
| Output voltage high | too many secondary turns, primary tapped wrongly | recount; check tap |
| Winding open (infinite ohm) | broken fine wire or bad join at a lead | repair if the break is outside the coil; otherwise rewind |
| Winding to core leak | damaged enamel, moisture, pinched wire | dry and retest; rewind if persistent |
| Relay chatters or buzzes | a.c. in a d.c. relay, residual gap too small, weak spring, low voltage | check supply; adjust |
| Relay sticks | residual magnetism, no residual gap, welded contacts | add shim; clean or replace contacts |
| Coil smells of varnish at first use | normal for the first hours | run lightly until it stops |
| Inductor loses inductance with load | core saturating | enlarge gap or core, or reduce turns |
| Transformer buzzes after rewinding | loose laminations or winding movement | tighten; varnish |

## 17. Maintenance

- **Monthly:** look and smell; feel the case (back of the hand); check terminals for discolouration and loose screws; log the load.
- **Yearly:** insulation resistance (section 13.1) and winding resistance; compare with the first record (a fall of more than half, or any new low reading, calls for a dryout and retest); clean dust from vents.
- **After a surge, flood or lightning strike:** treat as new: dead tests, then first power-up (section 13.2).
- **Spares:** keep a fuse set, a spool each of AWG 22 and AWG 28 magnet wire, varnish, layer paper, a stack of spare laminations and a labelled sample of failed windings with their records.
- **Records:** keep the winding sheet of every transformer you make or rewind; with it a replacement can be wound from a pattern.

## 18. Standard, resource-constrained and emergency variants

- **Standard:** new magnet wire, insulating varnish and tested laminations; a lathe or winder with a counter.
- **Resource-constrained:** salvaged laminations and wire, a hand jig, shellac varnish dried warm, a lamp limiter and a hand-count of turns written down every 100 turns.
- **Emergency:** use a salvaged transformer as is; for a telegraph relay take the coil out of a telephone relay and test it; for a battery charger use a bridge-rectified low-voltage winding from a dead mains transformer; for a sounder use a bolt in a bobbin with a hand-wound coil of AWG 28 to 34. **Do not** rewind a mains transformer in an emergency without a lamp limiter, a fuse and an insulation test; the failure is a fire or a shock.
- **Last resort:** a hand-cranked magneto for signalling from a permanent magnet and two coils.

## 19. Quick-reference tables

Transformer EMF: V rms = 4.44 f N A_net B_max; turns per volt = 1 / (4.44 f A_net B_max). Turns ratio equals voltage ratio. Ampere-turns balance. Volts per hertz constant to hold B constant. Gap flux: B = mu0 N I / g. Gap force: F = B squared A / (2 mu0). Inductor with a gap: L = mu0 N squared A / (g + l_iron / mu_r). Energy: 0.5 L I squared. Winding temperature: T2 = (R2 / R1)(234.5 + T1) - 234.5. Core area: about 1.0 to 1.2 times sqrt(VA) in cm squared [UNVERIFIED].

| Quantity | Planning value | Status |
|---|---|---|
| B_max of salvaged steel | 1.2 T | UNVERIFIED |
| Stacking factor | 0.9 | UNVERIFIED |
| Current density, small continuous | 2.5 A/mm2 | UNVERIFIED |
| Window fill factor | 0.35 | UNVERIFIED |
| Core loss, salvaged steel at 1.2 T | 2 to 4 W/kg | UNVERIFIED |
| Primary fuse | 1.5 to 2 x rated, time-delay | UNVERIFIED (ch 8) |
| Insulation test | 1 megohm per kV plus 1 megohm | UNVERIFIED |
| Winding temperature limit (class 105) | 70 to 80 degrees C mean by resistance | UNVERIFIED |
| Relay pull-in | 40 to 100 At small sounder | source working estimate |

## 20. Figure list

1. Magnetic circuit of a U electromagnet: coil, iron path, armature, total gap marked (section 5).
2. Pull against gap: force curve for 50 At, with the saturation ceiling (calc D).
3. An EI lamination stack, with the centre leg width w, window w/2 by 1.5 w, and the alternating E and I stacking order (section 6).
4. A hand-crank winding jig: shaft, end plates, tension pad, counter, supports (section 8.2).
5. A wound bobbin in section: turns, layer paper, barrier between primary and secondary, margins (sections 7 and 8).
6. Relay and sounder: bobbin, core, armature, spring, stop, residual gap, contacts (section 9.2).
7. Test winding on a core for turns per volt (section 12.1).
8. Lamp-limiter and fuse arrangement for first power-up (section 13.2).
9. Flux density against volts and frequency: the volts-per-hertz line (calc G).
10. Transformer case with earth, terminal cover and label (section 14).

## 21. Resource use and environmental limits

Copper is scarce: record each winding so it can be reused; save good wire from burnt units after testing the enamel. Laminated steel is reusable many times if undamaged. Shellac and alcohol are renewable but flammable; epoxy is not removable. Old oil, PCB, asbestos and lead-solder wastes go to a sealed container and a marked place (D02, A03). A transformer's no-load loss runs all year; a village that leaves ten 100 VA units energised without load wastes about 59 to 118 W continuously (core loss 5.9 to 11.8 W each, calc E). Switch off what is not in use.

## 22. Verification notes

**Sources folded in:** library Vol 5 ch 3 section 8.5 (coil winding and motor rewinding, with pass 4 turn scaling), library Vol 9 ch 3 section 4.4 (sounder and relay coil data, with the pass 1 and pass 2 corrections), section 5.8 (inductors, transformers, headphone coil), section 2.3 (why higher voltage), the salvage and transformer rows of the Vol 9 ch 3 tables, and the D draft section 6 and its enamel-thickness open item (as carried in ch 2). The formulas and rules of thumb marked below are standard textbook relationships written from memory.

**Safety-critical items for the verifier, first:**

1. The MOT procedure (section 12.4): secondary voltage (about 2 kV), discharge method and capacitor energy were not checked in a source this run. High-voltage work.
2. Primary fuse size and time delay (sections 11.4, 14): from the ch 8 draft, not a source.
3. Insulation test threshold (1 megohm per kV plus 1 megohm) and the barrier between primary and secondary (section 7): not read in a source.
4. B_max 1.2 T, saturation above 1.5 T, stacking factor 0.9, current density 2.5 A per mm squared, window fill 0.35, core loss 2 to 4 W per kg, class 105 limit: all remembered and unchecked.
5. 4.44 f N A B_max, turns-ratio and the volts-per-hertz line: standard relations not re-read in a source.
6. Wheeler formula (section 10) and copper temperature constant 234.5 (section 13.3).
7. Open current transformer hazard and the asbestos remark (section 2).
8. Enamel thickness (0.02 to 0.06 mm) and the 60 to 80 degrees C varnish bake: the second is from the library, the first remains an open item.

**Not done:** winding or testing any coil or transformer; specialist review; a second person's re-run of the script; a reader walk-through; checking cross-references to ch 6 and ch 7 against a second reading (ch 6 already cites this chapter for the winding jig and the winding method).

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
