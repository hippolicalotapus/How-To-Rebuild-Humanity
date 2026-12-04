# Volume 9, Chapter 3 — Electronics & Computing Restart: Revision Pass 2 (Addendum)

*Part of "How To Rebuild Humanity" — private working copy. This addendum belongs to `book/v09-c03-electronics-computing.md` (pass 1 + Revision pass 1) and is read **together with it**. Nothing in the main chapter has been cut. Where this addendum corrects the main text, the correction wins; the section numbers of the main chapter (§2.x … §13) are used for reference, and new sections here are numbered **§P2.x**. Sections §4.2, §4.5, §4.6, §4.7 and §4.9 of the main chapter (cited by Vol 5 Ch 6) are untouched.*

**Assembly note:** in the print order, place this addendum immediately after the main chapter's "Revision pass 1 — log" and before Volume 9 Chapter 4. When the book is next re-typeset, merge each correction into its home section and keep the log.

---

## P2.0 Corrections to the main chapter (read these first)

The pass-2 re-check of the main chapter found the following faults. Each is labelled with its home section. **If you only have time to read one part of this addendum, read this one.**

| # | Home section | Fault | Correct statement |
|---|---|---|---|
| 1 | **§2.10 and §2.13** | The grounding text contradicts itself: §2.10 first says "one neutral-to-ground bond per source … no second bond at each house", then tells each house to bond its own neutral bar, and §2.13 lists "bonded at the source and at every house" as a *mistake*. | See **§P2.1**. The rule is: **inside any one building there is exactly one neutral-to-earth bond, at that building's first disconnect.** Between the source and the houses you must choose **one** of two systems (multi-grounded neutral, or separate protective-earth wire) and must not mix them. |
| 2 | **§2.9 table, §4.3, §4.11** | The "iron/steel" resistivity of 0.10 Ω·mm²/m is the figure for **soft iron**. Salvaged **fence wire, rebar tie wire and galvanized telegraph wire are steel**, typically **0.13–0.20 Ω·mm²/m**. At 0.10 the telegraph range was overstated by about a third. | Use **0.15 Ω·mm²/m** as the planning value for steel wire and **measure a 100 m coil** (§2.9). Corrected range tables are in **§P2.5**. |
| 3 | **§5.8(e)** | "1,000–2,000 turns of 0.05–0.1 mm wire gives 1–2 kΩ." That holds only for the **0.05 mm** end. 2,000 turns on a bobbin with a 6 cm mean turn use about 120 m of wire: **0.1 mm wire gives only about 260 Ω; 0.063 mm about 660 Ω; 0.05 mm about 1,050 Ω.** | For a 2 kΩ earphone coil use **0.05 mm (about 44 AWG) wire and 3,000–4,000 turns**, or salvage a headphone/telephone receiver coil and rewind nothing. Fine wire is easy to break: wind slowly under light tension. |
| 4 | **§7.8** | Says the Zuse Z3 "relied on tape loops". The Z3 read its programs from **punched 35 mm film stock** (discarded cinema film), and the programs were **not** looped; Zuse's own machine had no conditional branch. The **Harvard Mark I** used punched **paper tape**, and long repeated programs were run from tape loops. | Wording corrected; the engineering point (a loop made by gluing tape into a ring, or by a "BACK n" instruction) is unchanged. |
| 5 | **§2.4** | "The old spinning-disc kilowatt-hour meter needs no power to register." It needs **no battery or electronics**, but it **needs line voltage** to turn. | A disc meter works on any live line of its rated voltage; it will not register on a dead or on a 12 V DC line. |
| 6 | **§4.4** | A diode across a telegraph sounder or relay coil is recommended to quench sparks. | It also **slows the release** of the armature (the coil's current dies away through the diode instead of collapsing at once). On a fast telegraph line it can make dots run together. Use the **resistor-and-capacitor across the key** (§4.4) on the line, and keep the diode only on **local** relay and sounder coils where speed does not matter, or add a small resistor in series with the diode (about 10–100 Ω) to shorten the release delay. |
| 7 | **§5.5** | The line "a 12AX7 half-heated at 6.3 V × 0.3 A burns 1.9 W" is confusing. | A 12AX7 has two triodes and **one heater**: **1.9 W** is the whole tube (6.3 V × 0.3 A), whether you use one triode or both. |
| 8 | **§2.6** | Governor advice mentions only a dump load. | Add **§P2.2**: how to hold a salvaged hydro or engine steady **without any electronics** (hand ballast, fixed ballast, flyball). |
| 9 | **§8.4** | Gives a vague size for "English Wikipedia text". | A plain-text dump of English Wikipedia without pictures is of the order of **20–50 GB** depending on the dump and compression; with pictures it is several times larger. *Flag [?]: check the size of the copy you hold; it changes every year.* |

**Still unverified by a surviving source (carried forward):** exact tube heater data (§5.5); Z3/Mark I counts (§7.4); tape dimensions (§7.8); ground-rod rules (§2.10, §P2.1); thermal-expansion constants (§4.3). Marked [?] again where used below.

---

## P2.1 Grounding, done consistently (replaces the confusing part of §2.10)

*Flag: practical outline only. Have a surviving electrician or line worker check it. Canadian practice (CEC) and US practice (NEC) differ in detail; the physics does not.*

### P2.1.1 What the neutral and the ground are for

- **Line (hot) and neutral** carry the working current. The **neutral** is the return path. It is held at about 0 V relative to the earth by **bonding** it to earth at one or more points.
- **Protective earth (PE, "ground wire")** is a separate conductor that connects metal frames (motor housings, stove, water pipes) to the neutral bond. It carries **no current in normal use**. If a live wire touches a frame, the fault current flows through PE, blows the fuse, and the frame never stays dangerous.
- **Earth rods** hold the whole system at the potential of the ground, drain lightning and static, and give the fault current a place to go if PE is broken. **A rod alone does not clear a fault**: the soil is a poor conductor, and the current through it is too small to blow a fuse. **Fuses clear faults only when a metallic return path (PE or neutral) exists.** This is the single most misunderstood point in rural wiring.

### P2.1.2 Two workable systems for a village line — pick one

| | **A. Multi-grounded neutral (utility style)** | **B. Separate PE wire (three-wire feeder)** |
|---|---|---|
| Conductors on the village line | Line + neutral (2 wires); optionally a second line for 240 V | Line + neutral + a separate **earth wire** |
| Neutral-to-earth bonds | At the **source** *and* at **every house service entrance** (and every few poles) | At the **source only** |
| Earth rod at each house | **Yes**, bonded to the house panel and neutral there (the one bond inside the house) | **Yes**, bonded to the PE wire only, **not** to the neutral |
| Fault clearing | Through neutral and PE together | Through the PE wire |
| Main danger | **A broken neutral** lifts the house neutral to line voltage; all frames can become live | A broken PE wire silently removes protection |
| Wire cost | Least | One extra long conductor |
| Best for | Villages with good-quality neutral conductor, many rods, careful joints | Small lines, workshops, and any building fed from another building |

**Rules that apply to both:**

1. **Inside one building, only one neutral-to-ground bond**, at that building's first disconnect (the "service panel"). A second panel in the same building (a "sub-panel") gets **neutral kept separate from ground**, with its own ground bar connected to the first panel by a ground wire. Two bonds in one building put normal working current onto pipes and frames.
2. **A building fed from another building** (a barn behind a house) uses system **B** inside the pair: a separate ground wire, one bond at the first building, and a rod at the second building bonded to the ground wire but **not** to the neutral.
3. **Never run a neutral without a good joint.** In system A the neutral is a safety conductor. Solder or clamp every neutral joint at least as well as the line joints, and never fuse or switch the neutral (switch only the line).
4. **Do not mix.** If part of the village is system A and part system B, mark the boundary on the line map and bond at the boundary only once.
5. **Use the same wire gauge or larger for the neutral as for the line** on the main run.

### P2.1.3 Ground rods, resistance and winter

- Target **25 Ω or less** at the source and at a house; accept **100 Ω** at a telegraph station. Measure by the fall-of-potential method in §2.10, in **summer and again in winter**.
- In Alberta, **frozen ground can read ten times higher**. A rod that tested 20 Ω in July may read 200 Ω in January. The cure is **depth** (drive the rod below the frost line, about **2–2.5 m** in central Alberta; the frost line varies with snow cover and soil, *flag [?]*) and **more rods** in parallel (spacing at least the rod length). Two equal rods far enough apart give about **55–60 %** of one rod's resistance, not half, because their fields overlap.
- Do not rely on a water pipe as the only earth: plastic pipe and dry joints interrupt it.
- Connect rods with **thick copper (6 AWG or heavier) or heavy steel strap**, clamped tight, not twisted. Record the date and the measured resistance on a tag at the rod.

### P2.1.4 What to teach every household (the 6 grounding rules)

1. Metal frames of motors, stoves and tools connect to the ground wire.
2. A fuse is the only safe thing that goes in a fuse holder. **Never put a nail, foil or wire in a fuse holder.**
3. Wet hands and bare feet mean no touching electrical equipment.
4. A tingle from a pipe, tap or frame means **switch off at the panel and tell the line worker**: that is a fault.
5. In a storm unplug the radio and disconnect the antenna.
6. A fallen wire is **live until the line worker says otherwise**: stay 10 m away and tell the operator.

---

## P2.2 Holding a village source steady without electronics (governors and ballast)

Many surviving automatic controls (electronic load controllers, solar and wind diversion controllers) are **salvage targets** and, where found, are the best answer: they hold a hydro or wind generator steady by diverting spare power to a heater automatically. Test one for a day before trusting it, on a small load, with a lamp-bank dump.

Where none exists, three **non-electronic** methods:

### P2.2.1 Operator-adjusted ballast ("the stepped dump board")

- Several heating elements (water-tank elements, oven elements, resistance wire on ceramic) wired through separate **knife switches** or breakers, sized in steps (say 0.5, 1, 2 and 4 kW).
- The operator watches a **voltmeter** or a **lamp bank** (a few lamps of different wattage give a visible brightness change) and a **frequency reed or a mains clock** if available.
- **Rule:** when the lamps brighten, switch a step *in*; when they dim, switch a step *out*. At shift change, write down the dump setting.
- **Tank:** the heating elements must sit in a **water tank (or a stove-top boiler) with a vent and a thermometer**; an element in air burns out within seconds. The heat is useful (washing water, space heating).
- **Limit:** needs a person on watch and is only as good as the person's attention.

### P2.2.2 Permanent fixed ballast, plus a throttle

- Run the source at a **fixed throttle** (hydro: a fixed nozzle; engine: fixed governor setting), so that it makes a steady output (say 4 kW).
- Wire a **fixed dump heater** (say 3 kW) so the generator is always near full load.
- Let the village draw as much as it needs (up to 3 kW) and **switch the dump heater down in steps** as the village draws more, so the sum stays constant: the same dump board as above, but adjusted only a few times per day.
- Simple, tolerant of poor attention, wasteful in dry months when water is scarce.

### P2.2.3 Mechanical flyball governor

A rotating pair of weights on a spring-loaded sleeve lifts as the speed rises; the sleeve moves a lever that closes the water gate or the engine throttle. Salvage from old steam engines, old farm engines and some windmills; clockmakers can build a small one. A **flyball only holds speed approximately** (it "droops" with load) but needs no power and no tuning. For a hydro turbine a **hand-adjustable gate plus a stepped dump board** is easier and was the usual early solution. See Vol 5 Ch 1 for gates and Vol 7 Ch 2 for the mechanics. *Flag [?]: governors "hunt" (swing back and forth) if poorly damped; add friction or a dashpot (an oil-filled piston) if the speed oscillates.*

### P2.2.4 Never do this

- **No dump load and no governor on a hydro unit.** If the village switches off, the turbine over-speeds. Windings, bearings and the runner can fly apart. Add a **mechanical overspeed guard** (a deflector, a spill gate or a simple pin that the water diverts at a set speed) as well as the dump load.
- **Do not put a dump heater in an untanked tank of oil or in air.** Always water, always vented.

---

## P2.3 Small-scale human power (treadle and hand crank) for the radio hut

**Honest scale.** A fit adult sustains **about 75–100 W of mechanical power** pedalling for an hour; **hand cranking is much weaker, about 20–50 W** and tiring. With a good generator (60–70 % efficiency) that is **40–60 W electrical** from a pedal set, **10–25 W** from a crank. One hour of pedalling therefore yields about **40 Wh** (roughly one household's evening lighting) but a *radio hut* needs far less: **5 minutes of pedalling can supply a whole transmission session** (10 W for 20 minutes is about 3 Wh). *Flag [?]: human-power figures vary with person and training; treat as planning values.*

**Use human power for:** keeping the radio hut alive when the panels fail, charging a few small cells, starting a generator battery. **Not** for village supply (a household's 300 Wh/day is 7 hours of someone's legs).

### P2.3.1 Build: pedal generator from a bicycle and a permanent-magnet motor

**Parts:** a bicycle (or a salvaged pedal frame on a stand), a **permanent-magnet DC motor** used as a generator (treadmill motors, 12–24 V wheelchair and scooter motors, and starter motors with permanent magnets are all good; **avoid motors with a separate field winding unless you add a field supply**), a friction roller or belt, a **fuse** (10–20 A, near the battery), a **diode** (rated for the current; stops the battery from spinning the generator as a motor), a 12 V lead-acid battery, heavy wire, a voltmeter.

**Steps:**

1. **Stand the bicycle** on a rigid frame so the rear wheel is clear of the ground. Bolt the stand to the floor or to a heavy plank.
2. **Mount the motor** on an adjustable plate so a **rubber-faced roller** on its shaft presses against the tyre (a friction drive) or a **belt** runs from a pulley on the wheel to a pulley on the motor. Choose the pulley ratio so that the motor reaches **its rated voltage at a comfortable pedal cadence (about 60–80 rpm)**. As a first guess a 20–25 mm roller on a 650 mm wheel gives a step-up of about 25:1.
3. **Test the open-circuit voltage:** spin by hand and read the volts; **the voltage is proportional to speed**. A 12 V rated motor at rated speed gives about 12 V; a 90 V treadmill motor gives about 12 V at one seventh of its rated speed, which is a usable ratio.
4. **Wire the output:** motor + → **fuse** → **diode** (stripe/cathode toward the battery) → battery +; motor − → battery −. **Connect the battery first**, then pedal. **Never pedal with the output open** at high speed: a high-voltage motor can produce **several times its rated voltage** if over-sped and can shock you.
5. **Start slowly;** the battery voltage must be exceeded before any current flows. Watch the ammeter: **3–5 A at 13–14 V** is about 40–70 W.
6. **Limit the time:** short bursts (10–20 minutes), a rest, a log of Wh produced.

**Hazards:** loose clothing and fingers in the belt and roller; a falling cyclist; hydrogen from the battery (§P2.4); a fuse that is too large. **A clip lead from the battery to anything else is a spark source.**

### P2.3.2 A hand-cranked emergency charger

A small PM motor (a drill motor, a toy motor with a gearbox) with a crank on the shaft and a **gear step-up** (the motor must spin fast). Output a few watts. Use only for **topping up one radio's battery** or powering a hand set for a quick message. Many surviving "wind-up" radios and torches work this way and are worth salvaging for their gear boxes and generators.

---

## P2.4 Battery rooms, short circuits and hydrogen (applies to every project in this chapter)

*This extends the safety table at the head of the main chapter and complements Vol 5 Ch 3 §5 (batteries). It is placed here because a relay bank, a radio hut and a village source all depend on a battery that can kill.*

| Hazard | Facts | Rule |
|---|---|---|
| **Short-circuit current** | A 100 Ah lead-acid battery can deliver **several thousand amperes** into a dead short; a wrench across the terminals welds and burns | **Fuse every positive lead within 30 cm of the battery.** Cover terminals. Take off rings, watches, necklaces. Use insulated tools |
| **Hydrogen** | Charging lead-acid batteries releases hydrogen and oxygen (an explosive mixture above about 4 % hydrogen in air). Open cells vent more | **Ventilate** the battery box high and low. **No switches, relays, fuses or sparking contacts inside the battery box.** Keep a relay bank **at least 1–2 m away** and not in the same enclosed room unless it is well ventilated |
| **Acid** | Sulphuric acid burns skin and eyes | Eye protection; rinse with large quantities of water; baking soda neutralises spills (Vol 5 Ch 3 §5) |
| **Lithium** | See main §1 and §8.7 | Never charge below 0 °C; puffed packs outdoors |
| **Charging unattended** | Overcharge boils electrolyte | Use a charge limiter or a voltmeter log; never leave an unsupervised charge on lead-acid beyond its proper voltage (about 14.4 V for a 12 V battery at room temperature, *flag [?]*: lower when warm, higher when cold) |
| **Cold** | A discharged lead-acid battery freezes at about −10 °C; a full one survives much colder | Keep batteries **charged** in winter; insulate the box |

---

## P2.5 Telegraph wire: corrected resistance, range and bill of materials

### P2.5.1 Corrected wire constants

Use these for **salvaged steel wire** (fence, tie wire, galvanized telegraph wire). Resistivity **0.15 Ω·mm²/m** (the value can be 0.13–0.20 for different steels; **measure a 100 m coil with a battery, an ammeter and a voltmeter**, R = V ÷ I).

| Diameter | Area (mm²) | Copper Ω/km | **Steel Ω/km (0.15)** | Weight of steel (kg/km) |
|---|---|---|---|---|
| 2.5 mm (12.5 gauge fence wire) | 4.9 | 3.5 | **30.6** | 39 |
| 4.0 mm | 12.6 | 1.37 | **11.9** | 99 |

*These replace the "iron" column of §2.9 for steel wire. The 2.5 mm fence wire is cheap and plentiful; the cost is its resistance.*

### P2.5.2 Corrected telegraph current (closed-circuit line, one 300 Ω relay in line, earth 20 Ω)

Current in **mA**:

| Wire | Voltage | 10 km | 20 km | 40 km | 60 km |
|---|---|---|---|---|---|
| 2.5 mm steel | 12 V | 19 | 13 | 8 | 6 |
| 2.5 mm steel | 24 V | 38 | 26 | 16 | 11 |
| 2.5 mm steel | 48 V | 77 | 52 | 31 | 22 |
| 4.0 mm steel | 12 V | 27 | 22 | 15 | 12 |
| 4.0 mm steel | 24 V | 55 | 43 | 30 | 23 |
| 4.0 mm steel | 48 V | 109 | 86 | 60 | 46 |

**Maximum line length for 30 mA (three times a 10 mA pull-in):**

| Wire | 12 V | 24 V | 48 V |
|---|---|---|---|
| 2.5 mm steel | about 2.6 km | about 16 km | about 42 km |
| 4.0 mm steel | about 6.7 km | about 40 km | about 107 km |

**Reading it:** the pass-1 claim "about 60 km of 4 mm iron at 24 V" becomes **about 40 km of 4 mm steel** with the corrected resistivity. For **2.5 mm fence wire at 12 V** the sound range is only a few kilometres; **go to 24 V or 48 V, or use a relay (repeater) every 10–15 km.** Line voltage under 50 V DC stays within "touchable" safety (§4.11); above that, enclose, mark and train.

**Wet-weather rule:** halve every length in the tables for a first estimate in rain, frost-rime or wet snow, and clean insulators (§4.14). *Flag [?]: field data needed.*

### P2.5.3 Bill of materials and labour for a 20 km line (planning estimate)

| Item | Quantity | Notes |
|---|---|---|
| Wire | 20 km: **about 0.8 t of 2.5 mm steel** or **about 2 t of 4 mm steel**, or 20 km × 3.5 Ω/km of copper at **about 0.1 t** (4 mm copper is about 112 kg/km) | Copper is rarely available in this quantity; **salvage the fencing** around fields and farms first (Vol 9 Ch 6). Fence wire is a useful source: each strand is often several hundred metres |
| Poles | **330–500** at 40–60 m spacing (more on corners and hills) | Reuse old utility poles where safe (Vol 9 Ch 6): **they may carry live or PCB-oil equipment; do not touch transformers** |
| Insulators | One per pole, plus corner doubles: **about 400–600** | Glass or porcelain (salvage); in a pinch, **inverted glass bottles** on a wooden peg, with the wire tied in the neck groove, keep dry wooden contact points away from the wire |
| Tie wire, splice sleeves | A coil of soft iron wire | |
| Ground rods and arresters | 2 per station + one every 5 km | |
| Batteries | 24 V per section | Vol 5 Ch 3 |
| Relays and sounders | 1 per station + 2 spares per 5 stations | §4.4; salvage telephone relays |

**Labour guide (crew of four, pole-setting by hand with a digging bar, a post-hole spoon and a gin pole or A-frame):** roughly **6–10 poles per crew-day** on level ground with suitable soil, fewer on rock or frozen ground. 400 poles is therefore about **40–65 crew-days**, plus stringing (1–2 km per crew-day) and testing. A 20 km line is a **summer-long project for one small crew**, not a week's job. *Flag [?]: estimate; local experience will refine it.*

**Telegraph versus radio: decision card.**

| Question | Telegraph wins if… | Radio wins if… |
|---|---|---|
| Distance | Under about 30 km with salvaged wire | Over about 30 km, or terrain makes a line impractical |
| Privacy | You must not be overheard | Anyone may listen (acceptable) |
| Power | You have a modest battery at each end | You have a solar/battery set-up already |
| Skills | Wire, poles, relays | Salvage transceivers and operators |
| Weather | You can repair after storms | You need to talk through storms and in winter when lines are down |
| Cost of failure | A break stops everything until walked | One failed set silences one station |

**Best answer for most districts:** **both**, with radio on the long and winter links and telegraph between near neighbours.

---

## P2.6 A local-battery telephone for the village (voice, short range)

Voice is more natural than Morse and the **telephone line is easier than a telegraph line**: the signal needs no key skill. A **local-battery** set is the oldest practical design: each station has its own battery, so the line carries only the voice signal and a ringing current.

*Flag [?]: this section describes proven principles; the exact component values depend on the salvaged parts (carbon microphone, receiver, induction coil, bell). Test pairs on the bench before laying a line.*

### P2.6.1 What each station needs

| Part | Source | Role |
|---|---|---|
| **Transmitter (carbon microphone)** | Old telephone handset, old microphone capsules | Turns sound into varying resistance |
| **Receiver (earphone)** | Telephone handset, old headphones | Turns current into sound |
| **Induction coil (small transformer)** | Telephone sets, or a small audio transformer, or wind one | Boosts the microphone's small current changes onto the line |
| **Battery** | 3–6 V (two to four D cells or a small lead-acid cell) | Powers the carbon microphone |
| **Hand-cranked magneto and bell** | Old telephones, or a small bell on a long wire | Calls the other station |
| **Hook switch** | Switch under the handset | Connects the talk circuit when the handset is lifted |
| **Lightning protector** | A spark gap or a switch | Keeps surges off the instrument |

### P2.6.2 Circuit (text diagram of one station)

```
                          line to other station (2 wires, or 1 wire + earth)
                                  |             |
                              [bell]       [receiver R]
                                  |             |
          battery --+--[carbon mic M]--+--[ primary of induction coil ]--+
                    |                  |                                |
                    +-------------------------------------------------+
                                       |
                    secondary of induction coil connects to the line and receiver:
                    line --[secondary]--[receiver R]--[hook switch]--(return)
```

*How it works (simplified):* a battery drives current through the carbon microphone and the **primary** of the induction coil. Speaking into the microphone changes its resistance, so the current varies. The varying current induces a **larger voltage** in the coil's **secondary**, which drives the line and the far station's receiver. Do **not** try to copy this diagram exactly: telephone engineers developed careful versions with an anti-sidetone circuit. A working **two-wire intercom** can be improvised from **two carbon mics, two receivers, a 4.5 V battery and a transformer at each end**, adjusted by test.

### P2.6.3 Simple rules

1. **Range with a metallic circuit** (two wires, no earth) and ordinary telephone-grade parts: **several kilometres** on good wire (a few ohms per km for 2.5 mm copper; steel works but loses volume). **Earth return** is noisy and picks up power-line hum; prefer **two wires**.
2. **Keep telephone wires away from power wires**: crossing at right angles only, at least 1 m below, **never on the same poles** unless the separation is by a proper cross-arm and the voltages are known. Power-line hum and the **risk of a power wire dropping on the phone line** (which would put hundreds of volts into a handset next to someone's ear) are the main hazards. Fit **fuses and a lightning/surge gap** at every instrument.
3. **A sound-powered telephone** (two magnetic receivers wired to each other, no battery) works over **short distances (a few hundred metres to perhaps a kilometre with good transducers, *flag [?]*)** and needs no power at all; it is excellent for a mill, a mine shaft or the two ends of a farm. Wind two identical earphone coils, mount each with a thin iron diaphragm near a magnet pole, and connect a pair of wires between them. Speak loudly.
4. **Test ring and talk** before every installation; keep a log of line resistance and insulation (use a meter).

---

## P2.7 Relay logic for real jobs: what telephone and railway engineers did

The best model for a relay machine is **not** a computer; it is the **telephone exchange and the railway interlocking**, which used relays reliably for decades. They used a handful of tricks. If a **railway signal manual, a telephone-exchange manual or a "relay circuit" textbook** survives, copy it first (§8.1 twenty-book shelf).

### P2.7.1 The five tricks

1. **Make-before-break and break-before-make:** contacts are built so that one makes just before another breaks, or the reverse. Choose the type so that a circuit never drops out in a handover (make-before-break) or never short-circuits two supplies together (break-before-make).
2. **Slow-release relay:** a **copper sleeve or a heavy copper ring** on the relay core delays the armature's release by tens of milliseconds to seconds; a shorted turn does the same. Use it for timing, for "debouncing" a noisy contact, and for sequencing. (A **slow-operate** relay is made by a similar ring and a lighter spring.)
3. **Hold-in (self-lock):** a relay's own contact in parallel with its start button keeps it energised (the latch of §7.2).
4. **Preference and interlock:** one relay's contact in series with another's coil prevents both from being on at once (see the mill interlock below).
5. **Uniselector (stepping switch):** a rotary switch that steps one position per pulse, a salvaged heart of exchanges and timers. A pulse-driven uniselector is a **counter, a clock, and a program sequencer** in one part.

### P2.7.2 Worked circuit 1: motor start-stop with overload and emergency stop (ladder diagram)

A **contactor** (heavy relay) switches the motor. The **control circuit** is low voltage (12 or 24 V DC, or 120 V AC with proper guarding). The ladder rungs run from the **+ rail** at left to the **− rail** at right; each rung is a series of contacts ending in a coil.

```
 + rail |                                                               | − rail
        |                                                               |
        |--[E-stop NC]--[STOP NC]--+--[START NO]--+--[ O/L NC ]--( K )--|
        |                          |              |                    |
        |                          +--[ K  NO ]---+                    |
        |                                                              |
        |   K = motor contactor coil; K NO is the hold-in contact;       |
        |   O/L = thermal overload contact; E-stop = mushroom switch.     |
```

**Reading it:** press START: the coil K energises (the series path is: +, E-stop, STOP, START, O/L, K, −). K's own normally-open contact closes in parallel with START, so releasing START keeps K in. **STOP** (normally closed) or **E-stop** or an **overload trip** opens the series path and K drops out, **and stays out** (it needs START to begin again). This **fail-safe** property matters: a wire break anywhere in the control circuit stops the motor.

**Rules:** wire every stop, e-stop and limit switch as **normally closed in series**; wire starts as normally open in parallel. **Never** wire a safety stop as a normally-open that must close to stop (a broken wire would disable it). Put the **overload** (a thermal element or a fuse) in the motor's power circuit.

### P2.7.3 Worked circuit 2: two-pump alternation (even wear and automatic backup)

A well with two pumps A and B and a float switch (water low = on). A rotating relay arrangement picks the pump that did **not** run last.

```
 Float low ---+--[ ALT contact NC ]--( Pump-A contactor )
              |
              +--[ ALT contact NO ]--( Pump-B contactor )

 ALT relay: toggles each time the float switch closes then opens (a "latching" or
 "ratchet" relay, or a two-relay flip-flop built from the latch of §7.2).
```

**Result:** pumps A and B take turns. If one fails, add a **second float** higher up (the high-water alarm float) that calls **both** pumps and rings a bell: a classic.

### P2.7.4 Worked circuit 3: a time delay and a flasher

- **Delay on release (slow-release relay).** A relay with a copper slug stays in for a second or more after its coil is cut; use it to keep a fan or a light running after a door closes, or to hold a motor's control a moment after a stop.
- **Delay on operate by capacitor:** a **large capacitor (1,000–4,700 µF) in series with the coil and a resistor** charges slowly; the relay closes after a delay set by R × C (§12). Check it by watch. Electrolytics age; see §3.4.
- **Flasher / pulse generator (the buzzer circuit):** a relay whose own **normally-closed contact breaks its own coil circuit**: it chatters like a buzzer. Add a **capacitor** across the coil to make a slow tick. Used to step a uniselector or to make a warning light.

```
 + --[ relay NC contact ]--( coil )-- −     (when the coil pulls in, the NC contact opens;
                                              when it falls out, it closes: a buzzer.)
```

### P2.7.5 What this teaches about computers

A computer is the same ideas at a **much larger scale and speed**: memory (hold-in latches), logic (series and parallel contacts), timing (a slow clock from a slow-release relay or uniselector) and sequencing (a ring counter of relays or a uniselector). **If you can build and maintain the three circuits above, you have the skills to build the half adder of §7.7.**

---

## P2.8 Selenium and copper-oxide rectifiers: what is realistic

*Flag [?]: historical practice; the recipe below is a starting point, not a tested procedure. Wear eye protection and gloves; ventilate; no food at the bench.*

**Why bother:** a rectifier lets you charge batteries from AC and run a telegraph or a lamp from a transformer. **Salvage first:** diodes from every power supply, charger, bridge rectifier and microwave oven are plentiful. Make your own only when the stock of silicon diodes is gone.

### P2.8.1 Copper-oxide ("cuprox") rectifier

**What it is.** A copper disc covered with **cuprous oxide (Cu₂O, red)** and a counter-electrode. Current passes easily from the **copper into the oxide's counter-electrode** and poorly the other way. Each junction handles only a **few volts** (typically about **6 V AC per element**), so a stack of discs in series is needed for higher voltage. Used from the 1920s to the 1950s in battery chargers and meters.

**Procedure (outline):**

1. **Cut clean discs** of copper sheet, 2–5 cm across; degrease with ash, soap or a mild alkali; rinse.
2. **Heat in air in a clean, ventilated furnace or in a forge flame** to a bright red (about **1,000 °C**, orange-yellow) for a few minutes. A **black layer (CuO)** forms on the outside, with a **red layer (Cu₂O)** beneath it. *Flag [?]: exact temperature and time vary; the historic process used about 1,000 °C and controlled cooling.*
3. **Cool slowly or quench** as advised in surviving process notes; slow cooling gives a better crystal, quenching gives scale that flakes more easily (*flag [?]: experiment*).
4. **Remove the black CuO** by pickling in a **weak acid** (dilute vinegar and salt or a dilute sulphuric acid, **eye protection**; Vol 4 Ch 6 for handling acids) and scrubbing; **leave the red Cu₂O**.
5. **Make the counter-electrode:** press a **clean lead or tin foil pad** (or a graphite-coated disc) against the red layer, under spring pressure. A soft metal makes the contact.
6. **Test each disc** with a meter and a battery: one polarity should give a **much lower resistance** than the reverse (a ratio of 5:1 is poor, 100:1 is good). Stack discs in series, separated by washers, clamped under a spring.
7. **Cool the stack:** the elements heat in use. Add fins or an air gap; derate the current (keep below about **100 mA per cm²** for a first estimate, *flag [?]*).

**Realism check:** even with care, copper-oxide rectifiers are **weak, low-voltage, temperature-sensitive devices**. They are a craft to be learned over months, not a quick fix.

### P2.8.2 Selenium rectifiers

Selenium rectifiers (a layer of selenium on a metal plate with a counter-electrode) were made from the 1930s to the 1960s. **Do not attempt to make them from first principles.** The process needs purified selenium, a controlled heat treatment and a barrier layer; **selenium and its compounds are toxic**, and the fumes from heating selenium and old selenium plates are harmful (a garlic-like smell on heating means leave the area). If you find old selenium rectifier stacks (grey/silver plates in black or grey stacks with fins, in old chargers and radios), **handle intact units only, do not burn or crush them**, and test them as diodes. They typically show high leakage with age.

### P2.8.3 Make a diode from a salvaged stack

An automotive alternator rectifier pack, a motorcycle regulator and a solar-charger board all contain high-current silicon diodes. **Keep them.** Heat sinks, bridge packs and large diodes are among the best long-term stores of "rectification" a village has.

---

## P2.9 Battery-tube radio hut: design notes

A tube radio is practical **if** salvaged tubes exist and the power can be found. Tubes cost power for their heaters (§5.5): the **battery-set tubes with 1.4 V filaments** are the key to a **solar-powered radio hut**.

*Flag [?]: the tube families named here are standard for the old "farm radio" and "portable" designs (1R5, 1S5, 1T4, 1U4, 1L4, 3S4 and related); **look up each tube's pin-out in a manual before wiring**. The circuits below are a design sketch, not a tested build.*

### P2.9.1 Power budget

| Item | Value |
|---|---|
| Battery-tube filament (1T4, 1R5, 1U4, 1S5) | **1.4 V, 0.05 A = 0.07 W each** |
| Four-tube receiver filaments (series string) | 4 × 1.4 V = **5.6 V at 0.05 A = 0.28 W** |
| Plate (B+) supply | **45–90 V at about 3–10 mA = 0.15–0.9 W** |
| Whole receiver | **about 0.5–1.2 W** |
| One-tube transmitter (CW, small power pentode, e.g., 3S4, 6AQ5 with its own supply) | **a few watts** in transmit only |

**Compare:** a conventional 6.3 V tube set of four tubes burns **7.5 W** in heaters alone (4 × 1.9 W). A battery-tube receiver therefore needs **about one tenth of the power**, which a small 12 V battery and a 20 W panel supply easily.

### P2.9.2 Filament supply: the "series string"

Wire the 0.05 A filaments **in series** and drop the excess voltage in one resistor:

```
 6 V battery (+) ---[ R dropper ]---[fil 1T4]---[fil 1R5]---[fil 1U4]---[fil 1S5]--- (−) battery
                       8 ohms          1.4 V       1.4 V       1.4 V       1.4 V
                                       (total 5.6 V; 6 V − 5.6 V = 0.4 V; R = 0.4 V ÷ 0.05 A = 8 Ω)
```

Check each tube's filament current (all about 0.05 A in this family; 3S4 is 0.1 A at 1.4 V (or 0.05 A at 2.8 V with its filament halves in series), *flag [?]*). A **12 V** source with a larger dropper wastes more: (12 − 5.6) ÷ 0.05 = 128 Ω, wasting 0.32 W. A **6 V** source is better; or use two 6 V cells... **Never exceed 1.5 V on one filament**; use a meter to verify before inserting the tubes.

### P2.9.3 High-tension (B+) from a 12 V battery: a saturating-core converter

**Problem.** A battery-tube radio wants 45–90 V DC at a few milliamperes. Dry B batteries (45 V, 67.5 V, 90 V) are finite and may be dead. You need to **raise 12 V to 90 V**.

**Solution (a "Royer" oscillator):** two salvaged power transistors (e.g., the familiar TO-3 types such as 2N3055, or any pair of matching NPN power transistors) switch a **transformer with a centre-tapped primary and a feedback winding**. The core saturates each half-cycle, flips, and the circuit oscillates by itself at a few hundred to a few thousand hertz. The secondary is **rectified and smoothed** to give high-tension DC.

```
              +12 V
                |
          +-----+------+
          |            |
   [ centre-tap primary, N turns each half ]       feedback winding Nf (a few turns)
          |            |                                   |
        Q1 collector   Q2 collector            bases of Q1 and Q2 fed through ~100-470 ohm
          |            |                       resistors from the feedback winding ends
        Q1 emitter    Q2 emitter                (centre tap of feedback winding to a bias
          |            |                         resistor from +12 V of about 470 ohm-1 kohm)
          +-----+------+
                |
              0 V

 Secondary Ns (many turns) --> 4 diodes (bridge) --> 10-100 uF capacitor rated above 100 V --> B+
 (add a fuse and a bleeder resistor, 100 kohm to 1 Mohm, across the capacitor)
```

**Design rule.** Each half of the primary sees about **(12 − 0.7) ≈ 11 V** square wave. For 90 V DC out through a bridge (about 1.4 V loss) you need a secondary peak of about **91.4 V**, so a turns ratio of **about 8:1** (secondary turns ÷ half-primary turns ≈ 8). For a salvaged transformer of unknown ratings, find the best winding combination by trial **with a lamp limiter in the 12 V lead** (a 12 V automotive lamp of 10–21 W), a meter on the output and **a load resistor**.

**Warnings:**

- **90 V DC can shock** (§1 and §5.7). Enclose the converter, fit a **bleeder**, test on a bench.
- The **feedback winding polarity** decides whether it oscillates: **if it does not start, swap the feedback winding ends**.
- **Transistors get hot:** mount them on a heat sink (insulated with mica or a plastic washer if the case is the collector).
- The oscillator **hums or whistles** in the audio range at low frequency: keep the converter in a **metal box away from the receiver**, filter the output with a choke and capacitors, and put the radio's own B+ line through an RC filter.
- **Efficiency** is perhaps 60–75 %: a receiver drawing 0.5 W at B+ draws roughly 0.7–0.8 W from the battery.

**Alternative:** a **salvaged inverter or a DC-DC step-up board** (CCFL inverter boards from old screens, boost boards, ignition-coil drivers) can give the high voltage if you test the output with a high-impedance meter and include the bleeder.

### P2.9.4 A four-tube receiver architecture (outline)

| Stage | Tube class | Function |
|---|---|---|
| 1 | Pentode RF/mixer (such as 1R5) | Converts the incoming signal to a fixed intermediate frequency |
| 2 | Pentode IF amplifier (1U4/1T4) | Amplifies the fixed-frequency signal |
| 3 | Diode-triode (1S5) | Detects the signal and amplifies the audio |
| 4 | Output pentode (3S4) | Drives headphones or a small speaker |

*This is the classic "farm radio" lineup. A salvaged farm or portable radio of this type is **better than anything you can build in the first years**: keep it intact, replace its capacitors, test its tubes, fit it with a new B+ and filament source and it will serve for years. Treat a **regenerative one-tube receiver** (§5.6) as the *home-made* path and a **salvaged superhet** as the *dependable* path.*

### P2.9.5 Care of a battery-tube hut

1. **Keep a dry log** of tube hours (a count of hours of use) and a stock of **two spare tubes of each type**.
2. **Keep filaments at or below 1.4 V:** an overvolted filament burns out in minutes.
3. **Put a fuse (50–100 mA) in the B+ lead** at the converter.
4. **Protect the converter from lightning** and keep it **out of the damp**.
5. **A battery hut that is silent for a month** has probably lost its antenna or a battery; check the ground and antenna before blaming the tubes.

---

## P2.10 Tube pin numbering and heater wiring (a clear drawing)

Always **verify against a manual**, but the numbering conventions are standard:

- **Numbering viewpoint:** look at the **bottom of the tube** (the pins pointing at you). Pin 1 is the first pin **clockwise from the gap or key** (the wider gap between two pins). Count clockwise.
- **Octal base (8 pins around a central key):** the key points between pin 8 and pin 1. A two-wire heater is nearly always on **pins 2 and 7**. In many types the **cathode** is on pin 8 and the **plate** on pin 3, but the pattern varies; check.
- **9-pin miniature (noval):** nine pins in a circle with a gap between pin 9 and pin 1. For the **12AX7, 12AU7 and 12AT7**: pin 1 plate (triode 2), 2 grid (triode 2), 3 cathode (triode 2), 4 and 5 heater, 6 plate (triode 1), 7 grid (triode 1), 8 cathode (triode 1), 9 heater centre-tap. *(Some manuals number the two triodes the other way round; verify.)*

```
 View from the underside of a 9-pin tube (12AX7 / 12AU7 / 12AT7):

            9 (heater centre-tap)
        8                  1
   (cathode 1)         (plate 2)
     7                       2
  (grid 1)                 (grid 2)
     6          [gap]         3
  (plate 1)               (cathode 2)
          5   4
      (heater)(heater)

 Heater options:
   6.3 V:  connect +6.3 V to pin 9, and 0 V to pins 4 and 5 tied together.
   12.6 V: connect 12.6 V across pins 4 and 5, leave pin 9 unused.
```

*Heater wiring check:* with a meter on a cold tube, the heater (pins 4–5) should read a low resistance, from a few ohms to a few tens of ohms (a heater's resistance rises several-fold when hot, so a cold reading is much lower than the 12.6 V ÷ 0.15 A ≈ 84 Ω working value), and 4–9 or 5–9 about half of that. If a heater reads open, the tube is dead.

For **battery-tube** miniature types, the pin numbers differ from the standard 6.3 V line; **use the manual**.

---

## P2.11 Testing transistors, finding relay voltages and transformer windings

### P2.11.1 Rough transistor gain test (no special tester)

1. **Identify** the base by the diode-test method in §3.3 (the pin that shows a "diode" to each of the other two). For an **NPN**, the base is the **anode side** of both diodes (meter + on base, − on others reads 0.5–0.7 V); for a **PNP** it is the reverse.
2. **NPN gain test:** a 9 V battery +, then an **LED with a 470 Ω resistor** to the **collector**, **emitter to −**. Touch the base through a **100 kΩ resistor** to +9 V: the LED should light, brightly if the gain is high. Use a **1 MΩ** resistor for the same test: a good small transistor still lights the LED dimly; a poor one does not.
3. **Power transistors:** need a bigger load (a car lamp) and a heat sink.
4. **Record** type number, polarity and a rating (A = good, B = weak) on the storage card.

### P2.11.2 Finding a relay's coil voltage and pull-in

Measure the **coil resistance**; **use 60–70 %** of the stated voltage as a first test; raise slowly until it closes (**pull-in**, V₁) and lower until it opens (**drop-out**, V₂). The normal operating voltage is **about 1.3 to 2 × V₁**. If the nameplate is missing, **the coil resistance and the wire size** hint at the voltage: a thin wire and several hundred ohms suggests 12–48 V; a few ohms suggests 6 V or a low-voltage power relay.

### P2.11.3 Sorting transformer windings

1. **Measure the resistance** between all pairs of terminals. Windings are the pairs with a low resistance; **no continuity between pairs** means separate windings.
2. The **winding with the highest resistance** (tens to hundreds of ohms) is usually the **primary** of a mains transformer; the lowest are low-voltage secondaries.
3. **Verify** by applying **low voltage AC** (say 6–12 V from a small transformer or an inverter) to the suspected primary and measuring the other windings: the ratio of voltages is the ratio of turns, and only then step up carefully. **Never** apply mains to a transformer of unknown ratings without the lamp limiter (§3.8) and a fuse, and never touch the secondary leads when testing.

---

## P2.12 Software, readers and the "last disk"

### P2.12.1 What a minimum useful machine needs on its disk

If **one laptop** is all you can keep alive, put on it, in this order:

1. **A boot system** (a small Linux image, with its documentation and rescue tools) and a **printed boot guide**.
2. **A text editor, a file manager and a text-only viewer** for plain text and PDF.
3. **A programming language with its compiler or interpreter and its manual** (a small, self-contained language such as C, a BASIC or Python, with the standard-library documentation). **Print the language reference.**
4. **A spreadsheet or a calculation tool** for accounts and tables.
5. **The data library** (§8.4): manuals, textbooks, medicine, agriculture, maps, mathematics tables, and a copy of this book.
6. **Tools for imaging and checking drives** (§8.3) and a **checksum utility**.
7. **A short "how to read this disk" file** in plain text at the root, and printed.

### P2.12.2 The paper "bootstrap sheet"

Print on **one or two pages** and keep with every computer:

- How to power it (voltage, plug, polarity, wattage).
- How to boot it (which keys, which menu).
- The **password**, if any (in a sealed envelope held by two people).
- The **index** of what is on the disk and where.
- **A list of the formats** and the programs that read them.

### P2.12.3 Binary on paper: a simple hex listing with checksums

Data that **must** survive the last computer can be printed as **hexadecimal text** with a **checksum on each line**, so that a person can retype it into a machine and catch typing errors. A simple line format (the old "Intel hex" record):

```
 :LLAAAATTDDDD...DDCC
   LL   = number of data bytes (2 hex digits)
   AAAA = address (4 hex digits)
   TT   = record type (00 = data, 01 = end)
   DD.. = the data bytes (2 hex digits each)
   CC   = checksum: the two's complement of the sum of all the preceding bytes
          (so that the sum of all bytes on the line, including CC, is 00 modulo 256)
```

**Worked example (checked in Revision pass 2 by a script):** the five characters "HELLO" are the ASCII bytes 48 45 4C 4C 4F. The line is `:0500000048454C4C4F87`:

- The sum of the bytes 05 + 00 + 00 + 00 + 48 + 45 + 4C + 4C + 4F = 377 (decimal) = 0x179; keep the low byte, 0x79 (121).
- The checksum is 0x100 − 0x79 = **0x87**. Adding 0x87 to 0x79 gives 0x100, whose low byte is 00: the line checks.

A page holds about 40–50 lines of 16 bytes, so **roughly 700 bytes per page**: it is **a rescue format** for a small program or a key table, not for a library. For a large text, print it **as text** (§8.8).

### P2.12.4 Machine-readable printing: when it is worth it

**QR-like codes** can store about 2–3 kB per code, **if** the printer and a camera-capable device both survive. They are a **convenience for as long as the cameras last**, not a long-term archive. **Plain text, plain hex and plain pictures** can be read by anyone with eyes and patience, and **that is the archive format.** Use machine-readable printing only **in addition to** human-readable copies.

### P2.12.5 Flash drives and SSDs: what the owner can and cannot do

- A drive that is **unreadable** (not recognised at all) usually has a **failed controller or failed flash**. Repair is a **specialist's job** that needs reballing equipment; **do not attempt to open or heat it**.
- A drive that is **readable but slow or full of errors**: image it at once (§8.3) and **do not run a file system repair on the original**.
- A drive that is **write-protected** after "going read-only" is protecting your data: **copy and stop**.
- **Encryption:** if the drive uses full-disk encryption (BitLocker, FileVault, LUKS) you need the key or the password. There is **no recovery** without it. Search desks and wall safes for a **written recovery key**.

### P2.12.6 Decision tree: an old hard drive

```
 Found a drive?
   |
   +-- Case dented, shaken, or smells burnt? ----YES----> Set aside; do not power. (specialist only)
   |
   NO
   |
   +-- Power it on a bench machine, read-only.
        |
        +-- Spins up smoothly, no clicking? ----YES----> Image it (§8.3). Verify. Copy to 2 media. Done.
        |
        NO (clicks, grinds, will not spin)
        |
        +-- Switch off at once. Try a different power supply and cable once (poor power is common).
             |
             +-- Still clicks/grinds? ----YES----> STOP. Mechanical failure. Only a clean-room can help.
             |
             +-- Spins but not recognised? ----> Try another adapter, another port; if still not recognised, STOP.
```

---

## P2.13 Teaching, drills and apprenticeship for this chapter

The electronics trades are learned by hand. A suggested sequence for an apprentice (about **two years part-time**, building on Vol 5 Ch 3 and Vol 7 Ch 1–2):

| Stage | Tasks | Pass test |
|---|---|---|
| **1 (months 1–3)** | Safety talk (§1, §P2.4); Ohm's law with a battery, lamp and meter; colour code and E12 values; build a continuity tester and the lamp limiter (§3.8) | Calculate and then measure the current in three circuits; explain the lock-and-tag order (§2.12) from memory |
| **2 (months 4–6)** | Soldering and desoldering; test and sort 100 salvaged parts into jars (§3.3, §3.5); make an inventory card file | Sort a mixed box and find 3 planted faulty parts |
| **3 (months 7–9)** | Wind a coil and a relay; build a sounder and key (§4.4, §4.13); build and test a two-station telegraph | Send and read a 20-word message at 5 words per minute |
| **4 (months 10–12)** | Crystal set (§4.7, §4.12); a regenerative receiver (§5.6 or Vol 5 Ch 6 §7.2); measure a ground rod | Hear a signal; explain why a rod reads higher in winter |
| **5 (months 13–18)** | Relay logic: latch, interlock, motor start-stop (§P2.7); a half and a full adder (§7.7) | Build a half adder on a board that gives the correct truth table on lamps |
| **6 (months 19–24)** | Village-grid tasks under supervision: line survey, isolation routine, load log (§2.5, §2.12); data preservation (§8) | Lead a mock isolation; image a drive and verify the checksum |

**Drills to hold every season:** (1) **lock-and-tag drill** (§2.12) with a mock line; (2) **lightning drill** (disconnect antennas and telegraph lines, storm rules); (3) **a "power out" drill** (the radio hut runs on its own battery for a day); (4) **a message relay drill** from village to village; (5) **a data-recovery drill** (imaging and checking a drive); (6) **first-aid drill for electric shock** (Vol 1 Ch 4): **never touch a person still in contact with a live conductor; switch off or push them away with dry wood, then check breathing and begin CPR if needed.**

**Competence rule.** No one works on a line above 50 V or inside a powered tube supply until **two trained people** have passed them in writing and a practical test. Keep a **register of who is signed off for what**.

---

## P2.14 Cross-references added in pass 2

- Grounding: **§P2.1** replaces the contradictory parts of §2.10/§2.13; Vol 5 Ch 3 §9 for lightning and rods.
- Governing a source without electronics: **§P2.2**; Vol 5 Ch 1 (hydro gates), Ch 3 §8 (dump loads).
- Human power: **§P2.3**; Vol 5 Ch 4 (engines) for alternatives.
- Battery rooms: **§P2.4**; Vol 5 Ch 3 §5.
- Telegraph wire: **§P2.5**; Vol 9 Ch 6 (salvaging fencing and poles).
- Telephone: **§P2.6**; Vol 5 Ch 6 §2–§4 for visual links and runners.
- Relay logic for real jobs: **§P2.7**; Vol 9 Ch 6 (reverse engineering exchange equipment); Vol 6 Ch 4 (pumps).
- Rectifiers: **§P2.8**; Vol 4 Ch 6 (acids and chemistry), Vol 4 Ch 2 (metals).
- Battery-tube radio: **§P2.9–§P2.10**; Vol 5 Ch 6 §5–§8 (transceivers, antennas, message forms).
- Software and storage: **§P2.12**; Vol 7 Ch 6 (records and literacy).
- Training: **§P2.13**; Vol 10 Ch 5 (curriculum), Vol 8 Ch 4 (community logistics).

---

## P2.15 Common mistakes added in pass 2

1. Treating **earth-rod resistance as the only fault path** (§P2.1.1): a rod alone does not blow a fuse.
2. **Two neutral-ground bonds in one building**, or mixing multi-grounded and separate-ground systems on one line (§P2.1.2).
3. Using **0.10 Ω·mm²/m for fence wire**; it is steel and about 50 % worse (§P2.5.1).
4. Pedalling a high-voltage PM motor **with its output open** (§P2.3.1).
5. Putting a **relay or switch inside the battery box** (hydrogen, §P2.4).
6. Assuming a **dump heater works in air** or in an unvented tank (§P2.2.4).
7. Wiring a **stop button as normally open** in series with a start (§P2.7.2).
8. Running a **telephone line on power poles** without separation or fuses (§P2.6.3).
9. Wiring a **battery-tube filament string** to a source without verifying each filament's current (§P2.9.2).
10. Printing a library **only as machine code** (§P2.12.4).
11. Letting a **single person** hold the passwords, keys and skills (§P2.12.2, §P2.13).

---

## Revision pass 2 — log

**Date of pass:** this scheduled run (Rebuild Humanity 51/60, second visit). The main chapter text was read in full; **nothing was cut or rewritten in it**; the new and corrected material is in this addendum. *Reason for an addendum:* the main chapter is about 22,000 words; the addendum keeps it safe from re-typing errors and follows the precedent of `book/v08-c06-culture-ethics-memory-pass3-addendum.md`. At the next full re-typeset, merge each correction into its home section.

**Errors found and fixed (nine; see §P2.0):** contradictory grounding/bonding advice; steel-wire resistivity understated (telegraph range overstated); headphone-coil winding data; Z3 programme medium; disc-meter wording; diode-across-sounder slows release; confusing 12AX7 power sentence; missing non-electronic governor; Wikipedia size.

**Checks run:** steel wire resistance, mass per km, and telegraph current/range tables recomputed with a script (rows above); Intel-hex checksum example computed and verified (`:0500000048454C4C4F87`); headphone-coil resistance from wire length and area recomputed; Royer turns ratio (90 V from 12 V: about 8:1); filament-string dropper (0.4 V ÷ 0.05 A = 8 Ω); pedal-power arithmetic (60 W × 0.7 ≈ 42 W). Pass-1 numeric tables were spot-checked again (wire voltage drops, hydro rule, coil inductances and tuning, capacitor areas, slide-rule positions, Napier example, full-adder truth table by hand, toy-machine program trace: 41 instructions, result 24) and found correct.

**Added:** consistent grounding system (§P2.1); non-electronic governors and stepped ballast (§P2.2); pedal and crank generators (§P2.3); battery-room safety (§P2.4); corrected telegraph wire tables, bill of materials, labour and telegraph-vs-radio card (§P2.5); local-battery and sound-powered telephone (§P2.6); relay logic for real jobs: start-stop, pump alternation, delay circuits (§P2.7); copper-oxide rectifier outline and selenium warning (§P2.8); 1.4 V battery-tube hut with filament string and a saturating-core B+ converter (§P2.9); tube pin conventions and a 9-pin drawing (§P2.10); transistor gain test, relay voltage and transformer sorting (§P2.11); minimum disk contents, bootstrap sheet, hex-with-checksum printing, flash and drive decision tree (§P2.12); apprenticeship schedule and drills (§P2.13).

**Still open (for Revision pass 3 and later):**
- Verify against a surviving source: tube heater data and pin-outs (§5.5, §P2.9–§P2.10), Z3/Mark I figures (§7.4), paper-tape/film dimensions (§7.8), ground-rod and frost-depth figures (§P2.1.3), selenium and cuprox process details (§P2.8), human-power figures (§P2.3).
- **Build and measure:** a real wound crystal-set coil (compare §4.12); the one-tube regenerative receiver (§5.6); a Royer converter (§P2.9.3); a copper-oxide disc (§P2.8.1); a pedal generator output curve (§P2.3.1); the telegraph relay pull-in on real salvaged relays (§4.4, §P2.5).
- Electrician or line-worker review of §2.9–§2.12 and §P2.1–§P2.2 (grounding, protection, isolation, governing).
- Real drawings (telegraph key, sounder, uniselector, telephone induction coil, tape reader) to replace ASCII sketches.
- Possible new sections: reading and repairing **small engines' magnetos and ignition** (shared with Vol 5 Ch 4); **soldering-iron and tool making** from first principles; **batteries made from scratch** (shared with Vol 5 Ch 3); **a worked relay-interlocking example** for a railway or ferry crossing; **a one-page "if you only have one afternoon" electronics card**.
- Consider merging this addendum into the main file and re-typesetting once the 60 chapters stabilise.

*Revision pass 2 complete. Next: Revision pass 3.*
