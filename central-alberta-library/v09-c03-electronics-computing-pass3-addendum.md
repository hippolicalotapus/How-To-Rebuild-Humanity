# Volume 9, Chapter 3 — Electronics & Computing Restart: Revision Pass 3 (Addendum)

*Part of "How To Rebuild Humanity" — private working copy. This addendum belongs to `book/v09-c03-electronics-computing.md` (pass 1 + Revision pass 1) and `book/v09-c03-electronics-computing-pass2-addendum.md` (Revision pass 2). Read all three together. Nothing in the earlier files has been cut. Where this addendum corrects an earlier text, **the correction wins**. Sections of the main chapter are cited as §2.x … §13; pass-2 sections as §P2.x; new sections here are numbered **§P3.x**. Sections §4.2, §4.5, §4.6, §4.7 and §4.9 of the main chapter (cited by Vol 5 Ch 6) are untouched.*

**Assembly note:** in print order place this addendum immediately after the pass-2 addendum's "Revision pass 2 — log" and before Volume 9 Chapter 4. At the next full re-typeset, merge every correction into its home section and keep the three logs.

**How this pass worked.** Every number in the main chapter and the pass-2 addendum that could be recomputed was recomputed with a script (wire tables, voltage drops, coil inductances, telegraph currents, capacitor areas, slide-rule positions, the full adder, the toy-machine program, the checksum). The text was then checked against the neighbouring chapters it cites (Vol 5 Ch 3, Vol 9 Ch 6) using a project search. That check found a real inconsistency (§P3.0 item 1). Items that rest on memory of a historical source rather than on a computation are marked **[?]** and listed in §P3.14.

---

## P3.0 Corrections to the earlier text (read these first)

| # | Home section | Fault | Correct statement |
|---|---|---|---|
| 1 | **§2.11 step 3** | The solar example assumes **3 full-sun hours in December** in central Alberta. Vol 5 Ch 3 §3.2 gives **about 1.0–1.5 hours** for December (and its §2.3 worked example uses 1.3). The main chapter also cites the table as "Vol 5 Ch 3 §2.3"; it is in **§3.2**. At 3 hours the village needed 6.6 kW of panels; at the right figure it needs **13–26 kW**. | See **§P3.2**. A solar-only village supply for all 40 households in December is **not realistic**. Winter power must come from hydro, a combustion or wood-gas engine, or a **reduced winter budget**. Cross-reference corrected to Vol 5 Ch 3 **§3.2** |
| 2 | **§7.4 (Zuse Z3)** | "About 2,000 relays (about 600 in the arithmetic unit and 1,400 in the memory)" leaves out the control section. | The Z3 is usually described as **about 2,600 relays**: roughly **600 in the calculating unit, 1,400 in the 64-word memory and 600 in control and other circuits [?]**. Words were 22 bits (1 sign, 7 exponent, 14 mantissa); the clock was about 5 Hz; programs came from punched **35 mm film**; it had **no conditional branch**. Later analysis (Rojas, 1990s) showed that it could in principle still compute anything computable, but only by awkward tricks that nobody would use in practice **[?]** |
| 3 | **§P2.8.1 (copper-oxide rectifier)** | (a) The sentence "current passes easily from the copper into the oxide's counter-electrode" states the easy direction with more confidence than the author has. (b) Step 4 suggests pickling off the black CuO in dilute acid, but dilute acids **also attack the red Cu₂O** that you want to keep. | (a) **Never trust a written direction. Find the easy direction of every disc with a battery, a lamp and a meter (§P3.8.3) and mark it.** (b) Remove the black CuO **mechanically first**: rub with fine wet abrasive or a hard cloth and fine sand, finishing with a very brief dip, if any. *Flag [?]: historic practice is poorly documented here; experiment on scrap discs* |
| 4 | **§P2.9.2 (filament string)** | The 8 Ω dropper assumes a source of exactly 6.0 V. A 6 V lead-acid battery sits at **6.3–7.0 V** (more while charging); a drifting source needs an adjustable dropper. The 3S4 (0.1 A at 1.4 V) cannot be put in a 0.05 A series string without a shunt. | Use an **adjustable rheostat or a fixed resistor plus a trimmer**, meter the string **before the tubes go in** (a dummy resistor of 28 Ω ≈ 1.4 V ÷ 0.05 A stands in for each filament), and set the voltage across **each** filament to ≤ 1.4 V. Put a 3S4 in its own branch (or run its two filament halves in series at 2.8 V and 0.05 A). **One open filament kills the whole string**: keep a tested spare of each type |
| 5 | **§P2.6.2 (telephone station)** | The drawing is too loose to build from and says nothing about the **ringing voltage**, which is a shock hazard. | Replaced by **§P3.4** (a proper local-battery circuit, the ring-voltage warning and loop limits) |
| 6 | **§5.6 (coil for 7 MHz)** | "For 7 MHz with a 200 pF capacitor about 12 turns on a 25 mm form." A 12-turn coil of that form is about 3.8 µH and reaches 7 MHz only at **about 115–135 pF** (stray included). It tunes with a 200 pF capacitor but not at its end stop. | Not wrong, but the full table is now in **§P3.5** (turns for each band, for the 20–200 pF capacitor most often salvaged) |
| 7 | **§P2.3.1 (pedal generator)** | "A 20–25 mm roller on a 650 mm wheel gives a step-up of about 25:1" sounds like the *total* ratio. | That is wheel-to-roller only. With a typical bicycle gear that turns the wheel about 2–3 times per pedal turn, the roller spins at about **650 ÷ 22 × 70 × 2.5 ≈ 5,000 rpm** at 70 pedal rpm. Choose a motor whose rated speed is of that order (treadmill and scooter motors are), or change the roller diameter |
| 8 | **§3.8(a) (lamp limiter)** | The text assumes 120 V. | On **240 V** use a 240 V lamp, or **two 120 V lamps in series** (each then runs at about half power and the limiter is weaker). A limiter protects a faulty device; it does **not** make the circuit safe to touch. Never use it on a motor and expect a normal start (the lamp drops most of the voltage and the motor stalls) |
| 9 | **§8.2 (flash retention)** | Quotes only the consumer standard. | The usual industry standard is about **1 year unpowered at 30 °C for a consumer drive at the end of its rated write life**, but the standard for **enterprise** (server) SSDs is only about **3 months at 40 °C** at end of life **[?]**. A worn-out server SSD salvaged from a data centre is therefore the **least** trustworthy flash you can find; a barely used consumer stick the most |
| 10 | **§7.9 (RTM-8 power)** | The 30–200 W estimate hides the main reason: relay registers hold their bits by **keeping the coil energised**. | Memory is the power hog (§P3.9). Latching memory removes most of the load |

**Checked and found correct in this pass (no change needed):** wire resistance and the voltage-drop tables in §2.9; the hydro rule (5 × head × flow in m³/s); the 24 V telegraph example (780 Ω, 31 mA); coil-resistance table in §4.4; telegraph winter contraction (0.72 m per km of steel over 60 °C); Wheeler inductances in §4.12; parallel-plate capacitor areas in §5.8; slide-rule scale positions in §6.2; the Napier-rod example; the full-adder logic (rechecked by hand through the wire list in §7.7: Y1 is live exactly when A ⊕ B = 1, and SUM when the number of ones is odd); the toy-machine program (41 instructions, answer 24); the 9-pin tube pin-out and heater wiring in §P2.10 (pins 4–5 heater, 9 centre-tap, 12AX7 plates on 1 and 6); 8-track paper-tape pitch 2.54 mm and 5-track width about 17.5 mm; the Intel-hex checksum `:0500000048454C4C4F87`.

---

## P3.1 What a salvaged power plant will and will not do (inverters, UPS units, generators)

Pass 1 and pass 2 treated "a source" as if any generator or inverter would simply make a village supply. The salvaged equipment you will actually find is very different, and one common kind **will not start at all** without a grid.

### P3.1.1 Which devices can make a grid, and which cannot

| Device | Can it create an AC supply by itself? | Notes |
|---|---|---|
| **Grid-tied solar inverter** (string inverter, micro-inverter; most rooftop systems) | **No.** | By law and design it shuts down when it does not see a live grid ("anti-islanding"). On a dead grid the panels are idle. A roof full of working panels does nothing for you until a **battery inverter** gives it a grid to follow |
| **Hybrid or off-grid inverter-charger** (battery-based; used in cabins, RVs, boats, remote sites) | **Yes.** | **The most valuable salvaged power electronics.** Take the manual with it. Many also accept a generator input and charge the battery from it |
| **UPS (uninterruptible power supply)** for computers and servers | **Yes, for its rating** (a few hundred VA to several kVA) | Has a lead-acid battery (12, 24 or 48 V DC internally) and an inverter. Many cheap units output a stepped ("modified") waveform and some will not run without mains present to "wake" them; test each. The battery is almost certainly dead after the years: replace or substitute a good one of the same voltage |
| **Car or RV 12 V → 120 V inverter** | Yes, small (100–2,000 W) | Cheap ones are modified sine and noisy; fine for chargers and lamps, poor for motors and fluorescent ballasts |
| **Engine generator with AVR** (portable and standby sets) | Yes | Fuel is the limit (Vol 5 Ch 2, Ch 4) |
| **Hydro or wind alternator with a salvaged controller** | Needs the controller's own logic | Vol 5 Ch 3 |
| **Electric-vehicle traction battery** (the heavy, flat pack; thick **orange** cables) | **Not for a first-year project** | Hundreds of volts DC (typically 300–400 V and above), **lethal**, with high-voltage contactors and monitoring electronics that will not behave without the vehicle's computer. **Do not open or cut orange cabling.** Recorded as a hazard, not a resource |

**Two ways to use panels that came with a grid-tie inverter:**

1. **Bypass the inverter**: wire the panels through a **charge controller** (or a plain fused connection to a battery bank with a regulator you trust) to a battery, and let a **battery inverter** supply the AC. This is the sure method; use Vol 5 Ch 3 §3–§4.
2. **AC-couple it**: the battery inverter makes the grid; the grid-tie inverter's output is connected to the same AC bus and it starts, treating the battery inverter's output as "grid". When the battery is full the battery inverter shifts its frequency up a little (for example by 1–2 Hz) as a signal, and the grid-tie inverter reads that and cuts back. This works with inverters that have a **frequency-shift curtailment setting**; *flag [?]: it works with some pairs and not with others; test with a dummy load and **never let the grid-tie inverter see more generation than the village is using with the battery full**, or the voltage will rise and something will trip*. Not first-year work.

### P3.1.2 Waveforms, motors and transformers

| Load | Pure sine | Modified (stepped) sine |
|---|---|---|
| LED lamps, phone and laptop chargers, switch-mode power supplies | Fine | Fine (a little buzz) |
| Induction motors (pumps, drills, lathes, fridge compressors) | Fine | Run **hot** and **noisy**; derate about 20 % |
| Small transformers (including salvaged ones) | Fine | Run hot; may hum |
| Fluorescent ballasts, clocks, some timers | Fine | Buzz or misbehave |
| Medical equipment | Use pure sine | Do **not** use |

### P3.1.3 Starting motors: size the source by the start, not the run

An induction motor draws **5–7 times** its running current for about a second at start (locked-rotor current). A 1 hp (746 W) single-phase motor at 240 V runs at about **4.6 A** (assuming power factor 0.8 and efficiency 0.85) and **starts at 25–30 A**, which is about **6–7 kVA** for a second. Rule of thumb: **the generator or inverter must supply about 3 times the motor's running kVA at start**, or the voltage collapses and the motor stalls.

| Motor | Running current at 240 V | Start current (6×) | Source size to start it (≈ 3 × run kVA, [?]) |
|---|---|---|---|
| ½ hp | 2.3 A | 14 A | about 2 kVA |
| 1 hp | 4.6 A | 27 A | about 3.5–4 kVA |
| 2 hp | 9.1 A | 55 A | about 7 kVA |
| 5 hp | 23 A | 137 A | about 17 kVA |

Ways to reduce the start: **soft start** (a series resistor or a reduced-voltage tap for the first seconds), a **star-delta** starter on three-phase motors, a **no-load start** (belt off or clutch disengaged until the motor is up to speed), and **staggering** (one motor at a time; Vol 5 Ch 3). *Flag [?]: the kVA column is a rule of thumb; capacitor-start motors with a heavy load on the shaft start worse than the table.*

### P3.1.4 Salvaged electronics are surprisingly tolerant of a rough supply

Modern **switch-mode power supplies** (laptop and phone chargers, most computer and television supplies) are designed for **100–240 V and 47–63 Hz** input. A village source wandering between 57 and 63 Hz and sagging a little will not harm them, and a **240 V** source will run the same charger that ran at 120 V. **Check the label** ("INPUT 100–240 V ~ 50/60 Hz"). **Do not apply this to old linear supplies, motors, clocks or transformers:** a **60 Hz transformer run at 50–55 Hz** needs 9–20 % more magnetising flux for the same voltage (flux ∝ V ÷ f); it **saturates**, draws large current and overheats unless the voltage is lowered with the frequency (keep volts per hertz constant, for example 110 V at 55 Hz instead of 120 V).

---

## P3.2 Winter power: recomputing the village, honestly

### P3.2.1 Recalculation of the §2.11 village (40 households)

Daily need from §2.11: **15.8 kWh**; divide by 0.8 for battery and inverter losses: **19.75 kWh of panel output per day**. Panel size in December is that figure ÷ (full-sun hours × real-world derate for dirt, snow, wiring and temperature; use **0.75**):

| December full-sun hours | Derate | Panels needed |
|---|---|---|
| 3.0 (the **wrong** value used in the main text) | 1.0 | 6.6 kW |
| 1.5 (top of Vol 5 Ch 3's range) | 1.0 | 13 kW |
| 1.5 | 0.75 | **18 kW** |
| 1.2 | 0.75 | **22 kW** |
| 1.0 (bottom of range) | 0.75 | **26 kW** |

**18–26 kW of panels** is about **50–80 salvaged 300–400 W panels** and a battery of enormous size. That is the answer to "can solar alone run the whole village in December?" **No**, unless the village accepts a drastically reduced winter budget.

### P3.2.2 The two-tier winter plan

1. **Tier 1: "essential winter mini-grid" (always on).** Clinic refrigerator and lamps, radio hut, school lamps and a few path lights: from §2.11 about **2.4 kWh/day** (clinic 1.6, school 0.4, radio 0.1, path lights 0.3). Add **100 Wh per household** (a lamp, a radio, charging; Vol 5 Ch 3 §2.3's "light winter budget") for 40 households: **4 kWh/day**. Total **6.4 kWh/day**; ÷ 0.8 ≈ **8 kWh** of panel output per day.
2. **Panels for tier 1:** 8 kWh ÷ (1.2 h × 0.75) ≈ **8.9 kW** (10.7 kW at 1.0 h). That is **25–30 panels**, a large but possible array.
3. **Battery for tier 1:** two days' autonomy at 50 % depth of discharge: 8 kWh × 2 ÷ 0.5 = **32 kWh**, about **670 Ah at 48 V** of usable-capacity lead-acid. A big bank, but within reach if you gather batteries from vehicles, UPS units and solar sites (Vol 9 Ch 6; keep the battery-room rules of §P2.4).
4. **Tier 2 (heavier loads, workshop, laundry pumps):** summer, hydro surplus, or **engine generator days** run on stored fuel (Vol 5 Ch 2; wood gas in Vol 5 Ch 4 if it exists). Run the generator **hard** a few hours at a time (efficient and charges the battery) rather than lightly all day.
5. **Heat is not an electrical load.** Never size panels for electric heating (Vol 5 Ch 3 §2.2). Burn wood (Vol 1 Ch 3, Vol 5 Ch 2).
6. **Log the real December.** Record panel output every day for the first winter (watt-hours into the battery). Replace the planning figures above with your own by the second December.

### P3.2.3 What hydro changes

A year-round stream is the best answer: **5 kW of hydro makes 120 kWh/day**, about **7.5 times** the village's 15.8 kWh. The §2.11 example (about 17 m of head, 60 L/s) therefore has **a large surplus even in winter if the water keeps running**. The risk is **freezing intakes and low winter flow** (Vol 5 Ch 1): a village that depends on 5 kW of hydro still needs the **tier-1 solar and battery** as a fall-back for the week the intake freezes.

---

## P3.3 The one-afternoon electronics card

Print this on one page and nail it by the door. **If you have one afternoon, one working meter and an untouched building full of parts, do this in order.**

1. **Test your meter** on a fresh cell (about 1.5 V) and a short wire (0 Ω). Replace its battery and fuse. *Spare meter fuses are the first things to salvage.*
2. **Make the lamp limiter** (§3.8a) and a continuity tester (§3.8b).
3. **Never enter an electrical room with a wet floor, or touch any line**, until you have found and opened the main disconnect (§2.12). Everything above 50 V can kill.
4. **Take the manuals first** (tube, transistor and radio manuals; the meter manual; anything on relays, telephones or signalling; §8.1's twenty-book shelf).
5. **Take wire and magnet wire** from motors, transformers and ballasts. Do not burn insulation off (toxic smoke); cut and strip by hand.
6. **Take relays, transformers, diodes and bridge rectifiers**; leave PCB-oil transformers, CRT tubes and microwave high-voltage parts (§1).
7. **Take every battery**, tape its terminals, and carry it upright. Puffed lithium packs stay outside (§1).
8. **Take radios, transceivers, headphones and antennas** (§4.5).
9. **Take small tools:** soldering iron, solder, flux, pliers, strippers, screwdrivers, magnifier.
10. **Take computers and drives last** (heaviest, lowest immediate value) but **do** take them (§8). Photograph the desks for passwords on sticky notes.
11. **Sort, test and label on the same day** (§3.3, §3.5). A box of untested parts is a box of unknowns.
12. **Log what you took and where from** (one line per item). The next team needs it.

---

## P3.4 A local-battery telephone, drawn properly (replaces §P2.6.2)

### P3.4.1 Circuit of one station

The local-battery set has two circuits that share one induction coil: a **local (talking) circuit** with its own battery, and a **line circuit**. Parts: transmitter (carbon microphone) **T**, receiver **R**, induction coil with primary **P** and secondary **S**, battery **B** (a few volts), hook switch **H** (contacts shown with the handset *lifted*), magneto **M** (hand-cranked alternator), bell **G**, ringer capacitor **Cr** (about 1–2 µF, non-polarised, rated well above the ring voltage).

```
 LOCAL (talking) circuit                    LINE circuit

   +-------[ B ]-------+                   line wire 1 ---+-----------------+
   |                   |                                  |                 |
   |                [ T ]  carbon                      [ S ]  secondary    [ R ] receiver
   |                   |                                  |                 |
   +--------[ P ]------+                                  +--[ H talk ]-----+
        primary (few ohms)                                                  |
                                                         line wire 2 -------+

 RINGING (handset on the hook: contact H-ring closed, H-talk open):

   line wire 1 ---+---[ Cr ]---[ G bell ]---+--- line wire 2
                  |                         |
                  +-------[ M magneto ]-----+   (crank only while ringing; bell and magneto
                                                  are across the line, ringer capacitor in series)
```

**How it works.** With the handset lifted, the battery drives current through the carbon transmitter and the primary **P**. Speaking changes the transmitter's resistance, so the primary current varies with the sound. The coil steps these small changes up in the secondary **S**, which is in series with the line and the **far** station's receiver (and, through the hook contact, your own receiver). The far station is the mirror image. To **call**, replace the handset on the hook (so the bell side of the hook is connected), and **turn the magneto crank for a second or two**; the AC from the magneto passes the ringer capacitor and rings the far station's bell. The capacitor **blocks DC**, so a bell can stay permanently across the line without drawing battery current.

*Flag [?]: this is the classic arrangement. Telephone engineers added an anti-sidetone network (so you do not hear yourself too loudly) and a more elaborate hook switch. A first version without them works; louder sidetone is the price.*

### P3.4.2 Numbers and limits (planning values, [?])

| Item | Value |
|---|---|
| Carbon transmitter | needs about **20–100 mA** of DC from the battery; 2–3 D cells or a 3–6 V supply |
| Induction-coil ratio | primary about 1–3 Ω to secondary about 20–60 Ω of resistance (roughly 1:10 to 1:30 in turns; use a salvaged coil) |
| Magneto output | **about 70–110 V AC at 16–25 Hz, open circuit** |
| Bell | an old 1,000–2,500 Ω bell with the capacitor in series rings on the magneto |
| Loop resistance for good speech (rough rule) | a few hundred ohms of loop is comfortable; above about 1,000 Ω speech is faint |

**Loop resistance for the wire you will actually use** (two wires out and back, 2.5 mm; the steel figure is from §P2.5.1):

| One-way length | 2.5 mm copper loop | 2.5 mm steel loop |
|---|---|---|
| 1 km | 7 Ω | 61 Ω |
| 5 km | 35 Ω | 306 Ω |
| 10 km | 70 Ω | 612 Ω |
| 20 km | 140 Ω | 1,224 Ω |

So **steel fence wire is good for a telephone to about 10 km** by this rule of thumb, and copper for much farther, **provided the line is dry and clean**. *Flag [?]: resistance is only part of the loss; wet insulators leak the weak signal, and long parallel wires lose treble through capacitance. Test in wet weather.*

### P3.4.3 Safety (new)

1. **The magneto can deliver a real shock.** 70–110 V AC at a few milliamperes is painful and, through a wet hand or chest, unsafe. **Never crank while touching the line terminals**, and **never let someone else touch the line while you crank.** Keep the crank away from anyone mending the line.
2. **A telephone line is not a power line, but it is hit by lightning just the same.** Fit a **spark gap or two points to ground** at each end, a **cut-out switch** at the instrument, and tell people to **stay off the telephone during thunderstorms**.
3. **Keep the line off power poles** and cross power lines at right angles, well below them (§P2.6.3).
4. **Fuse the battery lead** (1 A is plenty) and keep the battery **out of reach of children**.

---

## P3.5 Coil table for the one-tube regenerative receiver (extends §5.6, §4.12)

Computed with the Wheeler single-layer formula for a **25 mm (1 in) diameter form, single layer, 1.0 mm enamelled wire spaced to a 1.1 mm pitch**. The tuning range assumes a **20–200 pF** variable capacitor (a common salvaged size) plus **20 pF** of stray capacitance from tube, socket and wiring.

| Turns | Winding length | L (µH) | Lowest f (all 220 pF) | Highest f (40 pF) |
|---|---|---|---|---|
| 6 | 6.6 mm | 1.2 | 9.6 MHz | 22.6 MHz |
| 8 | 8.8 mm | 2.0 | 7.7 MHz | 18.0 MHz |
| 10 | 11 mm | 2.8 | 6.5 MHz | 15.1 MHz |
| 12 | 13 mm | 3.6 | 5.6 MHz | 13.2 MHz |
| 14 | 15 mm | 4.5 | 5.0 MHz | 11.8 MHz |
| 16 | 18 mm | 5.5 | 4.6 MHz | 10.8 MHz |
| 20 | 22 mm | 7.4 | 3.9 MHz | 9.3 MHz |
| 24 | 26 mm | 9.4 | 3.5 MHz | 8.2 MHz |
| 28 | 31 mm | 11.5 | 3.2 MHz | 7.4 MHz |
| 32 | 35 mm | 13.6 | 2.9 MHz | 6.8 MHz |
| 38 | 42 mm | 16.7 | 2.6 MHz | 6.2 MHz |

**Reading the table (for the coil with a tickler of 3–6 turns wound at the ground end):**

| Wanted | Turns on L1 | Why |
|---|---|---|
| **14 MHz** (20 m) and nearby | **6–8** | 14 MHz sits in the middle of the 6-turn range |
| **7 MHz** (40 m) | **12–16** | 7 MHz is in the middle of the 14–16-turn range |
| **5–10 MHz** shortwave | **14–18** | the widest useful sweep |
| **3.5–4 MHz** (80 m) | **28–36** | the 28-turn coil also reaches 7 MHz at the top of its range |
| **Long-wave and medium-wave** | see §4.12 | those coils are much larger |

**Notes.** (1) The table is a **calculation**, not a measurement; with real wire, spacing and layout expect **±10 % in L** (the formula is least accurate for coils shorter than their diameter). Tune by trial: **spread or squeeze the turns** to change L by a few percent. (2) The 12-turn coil of §5.6 tunes 7 MHz with the capacitor near **115–135 pF** (including strays), so it works with a 200 pF capacitor but not at either end stop. (3) For fine tuning on a crowded band, add a **small (10–20 pF) "band-spread" variable capacitor in parallel** with a larger fixed one. (4) **Keep the coil away from metal**: a metal panel or can lowers L by up to several percent and loads the circuit.

---

## P3.6 Magnet wire, insulation and the coil winder (what the chapter assumed and never described)

Relays, sounders, headphones, transformers, motors and generators all need **insulated wire**. The chapter has said "wind a coil" many times; here is how, and how to size one.

### P3.6.1 Where the wire comes from

| Source | What you get | Notes |
|---|---|---|
| **Motors, transformers, solenoids, ballasts** | Enamelled copper, 0.1–1.0 mm | The main source. Cut and pull; **do not burn out** (Vol 9 Ch 6 Part 3.1) |
| **Telephone-exchange relay coils** | Fine wire 0.05–0.15 mm on bobbins | Use as complete coils |
| **House cable** (Vol 9 Ch 6) | 1.0–2.5 mm solid copper with plastic insulation | Good for big coils, field windings and line work |
| **Making it** | Drawing copper through a hard die (a **draw-plate**) and **annealing** between passes, then **insulating** (below) | A skilled trade; see Vol 4 Ch 2 for drawing wire *[check whether Vol 4 Ch 2 includes it; if not, record the gap]*. Hand-drawn **0.1 mm** wire is difficult; plan on **salvage** for years |

### P3.6.2 Insulating wire and coils

| Material | How | Notes |
|---|---|---|
| **Cotton or silk thread** wound or braided on the bare wire | Spiral-wrap with a small machine or by hand on short lengths | Old-fashioned "cotton-covered" wire; soak in shellac or wax afterwards |
| **Shellac** (flakes dissolved in alcohol) | Brush or dip, dry in a warm room, repeat | **Alcohol vapour is flammable**; no flame within reach; ventilate. Gives a hard, slightly brittle coat (good) |
| **Oil varnish** (boiled linseed oil and resin) | Dip, drain, bake at a low heat (60–80 °C) | Slow but durable |
| **Paraffin or beeswax** | Dip the finished coil in hot (not smoking) wax to fill gaps and keep out damp | Fine for telegraph and radio coils. **Hot wax burns skin and catches fire**: warm in a water-bath |
| **Waxed paper or thin cloth** | Wrap between **layers**, and between primary and secondary windings | Lets you wind many layers without a layer shorting to its neighbour |

**Layer-to-layer voltage rule [?].** Bare enamel alone can break down between adjacent layers when the voltage between them is high. As a working rule, **keep the working voltage between adjacent layers under about 100 V** unless a layer of waxed paper (0.05 mm) separates them. For a coil that must carry hundreds of volts (a **transformer secondary** or an ignition coil), wind it in **sections** (flat "pancake" coils side by side) so that no two adjacent turns see a large voltage, and **put paper between layers**. *Test every high-voltage coil with a lamp limiter and a dry run before it goes in a box.*

**Soldering enamelled wire.** Most modern magnet-wire enamel (polyurethane) melts and tins under a **hot iron (about 350–400 °C)** with a little flux, so you can often solder it without scraping. **Test a sample first.** Where the enamel does not melt, **scrape** with a knife or fine abrasive paper (not a flame). Burning enamel gives off irritating fumes: work in a ventilated place.

### P3.6.3 A winding jig and a turn counter

1. **Mount a bobbin on a shaft** with end plates (a bolt, two wooden washers and nuts) in a **hand-crank frame** (a hand-drill turned by a handle, or a wooden crank on a wooden frame; Vol 4 Ch 1).
2. **Counting:** (a) a **bicycle speedometer** or a **mechanical counter** from a cash register or an odometer; (b) a **notched wheel** on the shaft that clicks against a springy strip, a pebble moved into a bowl every 100 clicks; (c) a **gear** reducing the shaft to a dial. **Count twice**, as the motor-rewind notes insist.
3. **Wire path:** pay the wire off a **spool on a spindle with a small friction brake** (a rubber band or a cloth around the spool) so the wire is under **light, even tension**. Too much tension snaps fine wire; too little makes a loose, bulging coil.
4. **Guide the wire** with your thumb and finger, a **grooved guide** or a "lead screw" if you have one. Every turn sits next to the last; at the end of a layer, step up and return.
5. **Mark the start and finish** with a bit of tape; **leave 10–15 cm of lead** at each end; **twist** a temporary knot to stop it unravelling.
6. **Test continuity** before you cover the coil. If the resistance is within 10 % of the computed value, the turns are right.

### P3.6.4 A bobbin you can compute with (the window rule)

Window **30 mm long × 8 mm deep**, mean turn **50 mm**. The table gives what fits at about **85 % winding efficiency** (wire plus enamel; the insulation allowances are typical).

| Wire diameter (mm) | Pitch (mm) | Turns per cm | Turns in window | Length (m) | Resistance (Ω) | Copper mass (g) |
|---|---|---|---|---|---|---|
| 0.10 | 0.115 | 87 | about 15,200 | 760 | 1,670 | 54 |
| 0.15 | 0.17 | 59 | about 7,000 | 350 | 342 | 56 |
| 0.20 | 0.22 | 45 | about 4,160 | 208 | 114 | 59 |
| 0.30 | 0.33 | 30 | about 1,840 | 92 | 22 | 58 |
| 0.50 | 0.54 | 18.5 | about 650 | 33 | 2.9 | 58 |

**The one thing worth remembering:** *a full bobbin always holds about the same weight of copper (about 55–60 g here), whatever the wire size.* What changes is the **mix of turns and current**. For a given **voltage**, thin wire gives many turns but little current; thick wire gives few turns and big current. **For a given amount of heat (power) in the coil the ampere-turns are the same whatever the wire:** with N turns of area *a* filling a window of copper area A_cu = N × *a* (here about **125 mm²**),

**NI = √( P × A_cu ÷ (ρ × MT) )**, with ρ = 1.72 × 10⁻⁸ Ω·m and MT the mean turn in metres.

For this bobbin (A_cu = 125 mm², MT = 0.05 m): NI ≈ **380 √P** ampere-turns, P in watts.

| Coil heat | Ampere-turns | Meaning |
|---|---|---|
| 0.01 W | about 38 | borderline for a small sounder |
| 0.07 W | about 100 | a good, light relay or sounder (40–100 At, §4.4) |
| 0.5 W | about 270 | a strong relay or a small electromagnet |
| 2 W | about 540 | a heavier magnet; warm in a closed box |

**Worked design:** a 12 V relay coil on this bobbin with 2 W continuous heating: R = V² ÷ P = 144 ÷ 2 = 72 Ω. From the table, **0.22 mm** wire (78 Ω, about 3,450 turns) is the nearest, and the current is 12 ÷ 78 = 0.154 A, so **NI ≈ 3,450 × 0.154 ≈ 530 At**, as predicted. A relay needing only 100 At would burn only **0.07 W** and would be a relay with a far thinner wire or a smaller bobbin: **do not wind more copper than the job needs; the rest is weight and cost.**

**Common mistakes:** winding on a spool with sharp edges (cuts the enamel); crossing turns (a hump; later shorts); too much tension on fine wire; joining wires with a twisted bare splice and no solder; **forgetting to leave long leads**; forgetting to **count**; covering a coil before testing continuity.

---

## P3.7 Better drawings of the key parts (text diagrams)

*These replace the sketches that §4.4, §4.13 and §7.8 describe in words. They are still text; real drawings remain an open item (§P3.14).*

### P3.7.1 Telegraph key (side view) and sounder (side view)

```
 KEY (side view)                                     SOUNDER (side view)

        knob                                                 spring (adjust)
         ___                                                    |
        |   |                                           stop     |    stop
   _____|___|_____ spring strip (brass 0.5-1 mm)        (up)  ___|___  (down)
   |       .             contact above                   |   armature    |
 pivot   [ x ]  <-- contact gap 0.5-1 mm                 |  (soft iron)  |
   |_______|_____ base (wood)                       -----+-----pivot----+-----
           |                                              |   gap 1-2 mm   |
        fixed contact on screw                       [===  coil  ===]  core
                                                        (wood base, sounder box under it)
```

### P3.7.2 A telephone-type relay (cross-section, in words and picture)

```
        yoke (soft iron, L-shaped)                   contact springs (stack)
     +---------------------------+                       |   |   |
     |   [=== coil on core ===]  |                      NC  C  NO     C = moving spring ("common")
     |            |              |                       |   |   |
     |      armature (hinged)----+--- card (insulating) pushes the springs
     |            |                                         ^
     |  residual pin (BRASS, non-magnetic) stops the armature touching the core
     +-- return spring pulls the armature away from the core when current stops
```

**Why the little brass "residual pin" matters.** Iron holds a little magnetism after the current stops. If the armature touched the core directly, it could **stay stuck** even with the coil off. A thin **non-magnetic gap (0.1–0.3 mm of brass, paper or copper)** between armature and core guarantees release. **When you build a relay, never let the armature close on bare iron.**

**Typical adjustments** (starting values, [?]): contact gap **0.3–0.5 mm**, armature air gap **1–2 mm** open, contact pressure light but firm (a few grams-force), **both** contact surfaces clean and flat. The relay should **pull in at about 60–70 % of the working voltage** and **drop out cleanly** at about 60–75 % of its pull-in current (§4.4).

### P3.7.3 Uniselector (rotary stepping switch)

```
 top view:  25 fixed contacts (arc or full circle) ...  wiper(s) on a shaft
 ratchet wheel on the shaft ---- pawl pulled by a STEP MAGNET (coil) ---- return spring

   One pulse to the step magnet:  magnet pulls pawl back one tooth  ->  spring drives wiper forward one step
   (the "step on release" action: the wiper advances when the pulse ENDS)
   A second contact set ("off-normal") closes when the wiper leaves home, so the circuit can "know"
   the switch is away from position 1. A RELEASE magnet frees the pawl and a spring returns the wiper to 1.
```

Used as a **counter** (the position is the count), a **timer** (feed it pulses from a slow clock), a **memory** (the position holds with **no power**), and the **sequencer** for a program. A 25-position stepping switch is worth many relays (§P3.9).

---

## P3.8 Making and testing rectifier junctions: a test method that does not rely on theory

*Replaces the unverifiable direction statement in §P2.8.1.*

### P3.8.1 What you are looking for

A **rectifying junction** lets current pass easily one way and poorly the other. For radio detection and battery charging that is all you need. **Test every junction you make, and mark the easy direction on it.**

### P3.8.2 Gear

A 1.5 V cell or 3 V battery, a **small lamp or LED with a 1 kΩ resistor**, a multimeter on the **low-resistance range**, and clip leads.

### P3.8.3 The test

1. **Series test with a meter:** put a battery, the disc and the resistor in series with the meter on **mA**. Note the current with the disc one way and then reversed.
2. **Ratio:** forward current ÷ reverse current. **5:1 is poor, 20:1 is usable for detection, 100:1 is good.** For a *battery charger*, the forward current must reach **tens of mA per cm²** at a few volts; the junction must also **stand the reverse voltage** of your supply, which for copper-oxide discs is only a few volts each (§P2.8.1).
3. **Mark the easy direction** with a scratch or a dab of paint on the disc, the way the ratio shows (it is the way the **current is larger**).
4. **Heat test:** run the forward current for ten minutes at the planned level; a good junction warms slightly; one that gets hot or whose forward current **falls** is failing.
5. **Record:** the date, the junction material, the ratio, and the forward voltage at 10 mA.

### P3.8.4 Cleaning and keeping detectors (galena, pyrite, silicon, cuprox)

- Handle crystals by their edges (finger grease ruins the surface).
- Keep the cat's-whisker contact **light** and the crystal **dry**.
- Re-test before every season and every time the set goes quiet. A detector that "stops working" has often just lost its sensitive spot; **find a new one** with a lamp-and-battery buzzer test.

---

## P3.9 Memory for a relay machine, and where the electricity goes

The toy machine **RTM-8** (§7.9) used one relay latch per bit. That is how the Zuse Z3 stored its words: **about 1,400 of its 2,600 relays** were memory **[?]**. Memory is the cost of a relay computer, in parts, in space **and in power**.

### P3.9.1 The power of holding a bit

A relay latch **holds a 1 only while its coil is energised**. Telephone-type relays draw about **0.3–3 W each** while closed. Bits stored as 1 on average **half** the time:

| Memory | Latch relays | Power if half are on, at 0.3 W each | at 1 W | at 3 W |
|---|---|---|---|---|
| RTM-8 registers (8 × 8 bits) | 64 | 10 W | 32 W | 96 W |
| RTM-8 registers + accumulator and working bits | about 176 | 26 W | 88 W | 264 W |
| Z3-sized memory | 1,400 | 210 W | 700 W | 2,100 W |

So the 30–200 W estimate in §7.9 is dominated by **the registers**, and a Z3-sized memory on ordinary relays would need a **power plant of its own**. The remedy is a memory that **does not need power to hold a bit**.

### P3.9.2 Memory choices

| Memory | Power to hold | Speed | Capacity per part | Notes |
|---|---|---|---|---|
| **Relay latch** (hold-in contact, §7.2) | continuous coil power | fast (ms) | 1 bit per relay | The simplest. Cheap if the coil is small and the number of bits few |
| **Magnetically latching (bistable) relay** | **none** between changes | ms | 1 bit per relay (a pair of coils or a polarised coil; set with one pulse, reset with the opposite pulse) | Rare in old equipment but exists in telephone and railway equipment, **if you can find them**. *Flag [?]: look for "latching", "bistable" or "polarised" on the nameplate* |
| **Uniselector position** (§P3.7.3) | **none** | 10–50 steps per second | **one switch = a number 0–24** (about 4.6 bits) | Excellent for counters and small registers: a **step pulse** adds one, a **release pulse** clears. Each step costs a pulse of power, not a standing load |
| **Mechanical digit wheel** (as in an odometer or an adding machine) | none | slow | one decimal digit per wheel | Salvaged from counters and adding machines; set by a solenoid and a ratchet |
| **Punched paper as memory** | none | very slow | 8 bits per row | Write one row, read it later: a tape that the machine **punches itself** is a store you can **lose, copy and archive** |
| **Paper and a person** | none | slowest | unlimited | **The honest store.** The operator writes numbers on a form; the machine reads them back by tape |

**A sensible design for the first machine:** keep **only the accumulator** (the working register, 8 bits) in **relays**, store the **constants and results** on **uniselector-counters or mechanical digit wheels**, and let the **program tape** do the rest of the remembering. That cuts the standing power from tens of watts to a few watts and the relay count by a third or more.

### P3.9.3 Bit-serial or bit-parallel? (a design note)

A **parallel** adder uses one full adder per bit (§7.7: about 3–4 poles per bit, eight adders for 8 bits). A **serial** adder uses **one** full adder and a **carry latch**, processing one bit per clock tick while both numbers **shift** past. The serial machine has fewer logic relays but needs **shift registers** (each bit still takes a relay), and it is **eight times slower**. Because **memory, not logic, dominates the part count and the power** (§P3.9.1), serial design alone does not save much. *Flag [?]: this is the usual conclusion from the historic machines; see a surviving computer-architecture text.*

---

## P3.10 A worked relay-interlocking example: the one-lane bridge or ferry slip

Railway signalmen solved this problem with levers and locks, then relays. A village has a **one-lane bridge**, a **ferry slip** or a **single-track siding** where vehicles must not meet. Two **green/red signal lamps** (one at each end) and one **"section clear" button** keep traffic apart. *This is a teaching example that you **must test and adapt** before you trust it; people can be hurt by a wrong signal. The logic below was simulated for all eight input combinations and three starting states.*

### P3.10.1 What the relays do

| Name | Type | Meaning |
|---|---|---|
| **REQ_A** | momentary push-button (normally open) at end A | "A wants to enter" |
| **REQ_B** | momentary push-button (normally open) at end B | "B wants to enter" |
| **CLR** | push-button (**normally closed**) in the control room or at the exit | "Section clear" (pressed **after the last vehicle has left**; opening it releases the signal) |
| **GA** | relay with 4 contact sets | "Green at A" (energised means A may enter) |
| **GB** | relay with 4 contact sets | "Green at B" |

### P3.10.2 The ladder (control circuit)

```
 + rail |                                                                      | − rail
        |
 rung A |--[ CLR NC ]--[ GB NC ]--+--[ REQ_A NO ]--+--( GA coil )-------------|
        |                         |                |
        |                         +--[ GA NO hold ]-+
        |
 rung B |--[ CLR NC ]--[ GA NC ]--+--[ REQ_B NO ]--[ REQ_A NC ]--+--( GB coil )--|
        |                         |                              |
        |                         +--[ GB NO hold ]--------------+
        |
 lamps  |--[ GA NO ]--( green lamp at A )        |--[ GA NC ]--( red lamp at A )
        |--[ GB NO ]--( green lamp at B )        |--[ GB NC ]--( red lamp at B )
```

**Reading it.**

1. **A requests (and nothing is going the other way):** pressing REQ_A energises **GA** (CLR is closed, GB is off so its NC contact is closed). GA's **hold** contact closes in parallel with the button, so GA stays on after the button is released. GA's **NC contact in rung B** opens, so **GB cannot energise**; A's lamp turns green, B's stays red.
2. **B requests while A is green:** REQ_B does nothing (rung B is open at GA NC).
3. **Both press at the same moment:** rung B includes **REQ_A NC** in its *start* branch, so while REQ_A is down, **REQ_B cannot start GB**; A gets priority. (B's *hold* branch does **not** include REQ_A, so a request from A does not drop a green that B already holds.)
4. **Releasing:** pressing **CLR** (normally closed, opens) drops whichever of GA or GB is on. The signals return to red; the next request can begin.
5. **Fail-safe:** a **broken wire or a dead battery** drops the green relays, so **both signals go red**. Green exists only while the circuit is complete.

### P3.10.3 Simulation results (all combinations)

| REQ_A | REQ_B | CLR | Starting state | Result |
|---|---|---|---|---|
| 0 | 0 | 0 | idle | idle |
| 1 | 0 | 0 | idle | **GA on** |
| 0 | 1 | 0 | idle | **GB on** |
| 1 | 1 | 0 | idle | **GA on only** (A priority) |
| any | any | 0 | GA on | GA stays on, GB off |
| any | any | 0 | GB on | GB stays on, GA off |
| any | any | 1 (pressed) | GA or GB on | **both off** |
| any | any | 1 | idle | idle |

**Both on together never occurs** in any of the 24 simulated cases (3 starting states × 8 input combinations).

### P3.10.4 What the simulation does not show (the real-world traps)

1. **The race.** The simulation treats relays as instant. In real life, if **REQ_B is pressed a few milliseconds before REQ_A**, GB may begin to close, and A's button (which opens REQ_A NC the moment it is pressed) does not stop a relay already moving. GA and GB could **both pull in briefly**, then **each opens the other's NC contact** and **both drop**. The signals flicker and the request is lost, but **no green is held** because the hold branches fall away. That is a **safe** failure, though irritating. To prevent it, use **one changeover relay** to decide direction (a single relay cannot be in both positions), or give A's relay a **slightly faster pull-in** than B's (a copper-sleeved slow relay for B, §P2.7.1).
2. **Stuck contacts.** A welded contact or a bridged contact at a lamp relay could show **green when the section is not clear**. For people's safety use **a human check in addition** (a **look**), and **test the interlock every day**: press both requests and **confirm only A goes green**; press CLR and **confirm both return to red**.
3. **"Section clear" by a button depends on a person** to press it only when the last vehicle has left. A treadle, a track contact or a beam-break can send CLR automatically, but any detector can miss a slow or short vehicle: **keep the human**.
4. **Never let CLR be a normally-open "clear"** button: a broken wire would then hold a green forever (§P2.7.2).
5. **Low-voltage control** (12 or 24 V DC) with proper fuses (§P2.4, §2.10). **Lamps** at the ends should be the brightest you have; add a **sign** that says what the lamps mean.

### P3.10.5 A mechanical alternative (the interlocked lever frame)

Two sliding bars, one lever each, and a **locking bar** between them: moving lever A to "green" pushes the locking bar across so that **lever B cannot move**, and vice versa. It needs **no electricity, no relays and no testing of coils**, and it **cannot fail by a stuck relay**: the metal blocks the way. Railways used this for nearly a century. For a **single-lane bridge with two signals**, a **wooden frame, two levers, a sliding bar with two notches and two wire-pulled boards or flags** is a weekend project and is **more reliable than the relay version**. The relay version is worth building to **learn** the principles and for **remote** operation.

---

## P3.11 A village "archive node": keeping a library readable with very little power

**Goal.** Let anyone in the village **read** the book and the library on a schedule, without wasting power. *Compare §8 and §P2.12, which describe preservation; this section is about **using** it.*

### P3.11.1 Power budget (planning values, [?])

| Device | Typical power | Notes |
|---|---|---|
| Single-board computer (small, fanless) | about **2–6 W** under load; **under 1 W** for the smallest | Good for a text library; needs a clean 5 V supply |
| Laptop | about **15–60 W** | Screen and charger dominate |
| Tablet | about **5–10 W** | Battery-backed; fragile in cold |
| **E-ink reader** | **almost none while showing a page**; days to weeks per charge | Excellent for text; **keep every one you find** and keep it charged to about half |
| External hard drive | about **2–10 W** | Spin up only when needed |

### P3.11.2 A schedule that fits a small battery

- **Library hours:** 2 hours in the late morning and 2 in the afternoon, when the panels are producing.
- A single-board computer at 5 W for **4 hours = 20 Wh/day**, about **7 %** of one household's 300 Wh/day, a cost the village can bear.
- **Shut the machine down properly** every day (unclean shutdowns corrupt file systems).
- **Keep two copies on two devices**, one **powered off** in a separate building (§8.6).
- **Print** the most-used pages (§8.8) so that people consult **paper first** and the machine second.

### P3.11.3 Formats that last

**Plain text, simple PDF (the archival kind), PNG and TIFF images, and plain hexadecimal** (§P2.12.3) are what you can expect to read in fifty years. Word-processor files, proprietary document formats and web pages that depend on remote scripts are **not**. Keep **an offline viewer** for each format you rely on and **write its name and version on the bootstrap sheet** (§P2.12.2).

### P3.11.4 Common mistakes

- Leaving the node running day and night "just in case" (wastes the battery for a library nobody is using).
- Keeping the only copy on a drive that has been powered on for years without a check (§8.6).
- Storing the **password** only in the head of the one person who knows it (§P2.12.2).
- Relying on a **single** e-reader.

---

## P3.12 Apprenticeship schedule: additions for this pass

Add these items to the schedule of §P2.13:

| Stage | New tasks |
|---|---|
| **2 (months 4–6)** | Wind three coils of different wire on the jig (§P3.6.3); compute each coil's resistance beforehand and **compare** with the meter |
| **3 (months 7–9)** | Build a telegraph relay with the **residual pin** (§P3.7.2); measure its pull-in and drop-out current and record them |
| **4 (months 10–12)** | Wind the regenerative-receiver coil from §P3.5 and **measure** where it tunes; correct the table with your result |
| **5 (months 13–18)** | Build and test the interlock of §P3.10 with lamps for signals; run the daily test list for a month; build the **mechanical** version as a comparison |
| **6 (months 19–24)** | Size a winter source for a small neighbourhood with the method of §P3.2; set up an archive node and a schedule (§P3.11) |

**Competence rule (unchanged):** no one works on a line above 50 V or inside a powered tube supply until two trained people have passed them in writing and in a practical test.

---

## P3.13 Cross-references added in pass 3

- Solar sun-hours: **Vol 5 Ch 3 §3.2** (the table), §2.3 (the worked budget), and §P3.2 here.
- Inverters, UPS units, generators and motor starting: §P3.1; Vol 5 Ch 3 §7–§8 (generators, dump loads), Vol 5 Ch 4 (engines).
- Telephone and ring-voltage hazard: §P3.4; Vol 5 Ch 6 §2–§4 (visual links and runners as back-up).
- Regenerative-receiver coil table: §P3.5; Vol 5 Ch 6 §7.1–§7.2 (the transistor version, formula).
- Magnet wire, insulation and winding: §P3.6; Vol 4 Ch 1–2 (tools, wire-drawing, metalwork), Vol 5 Ch 3 §8.5 (rewinding motors), Vol 9 Ch 6 Part 3.1 and §6.12 (salvaging wire; motor rewinds).
- Relay and uniselector drawings: §P3.7; §4.4 (relay), §P2.7 (relay logic).
- Rectifier test method: §P3.8; §P2.8 and §4.8.
- Memory and power in a relay machine: §P3.9; §7.9 (RTM-8).
- Interlocking: §P3.10; §P2.7 (start-stop, fail-safe wiring); Vol 8 Ch 1 and Ch 4 (community safety rules).
- Archive node: §P3.11; §8 and §P2.12 (preservation); Vol 7 Ch 6 (records).
- One-afternoon card: §P3.3; Vol 9 Ch 6 (salvage rules); Vol 1 Ch 4 (first aid for electric shock).

---

## P3.14 Verification status (what was checked, what still needs a source)

**Recomputed with a script in this pass (confident):** solar panel sizes and battery sizes in §P3.2; motor running and starting currents in §P3.1.3; Wheeler coil inductances and tuning ranges in §P3.5; winding-window turns, length, resistance and copper mass in §P3.6.4; the ampere-turn formula and the worked 12 V coil; the loop resistances in §P3.4.2; the relay-interlock logic over all input combinations and starting states; relay-memory power in §P3.9.1; the Intel-hex checksum; the pedal-generator roller speed; transformer flux against frequency (flux ∝ V ÷ f).

**Checked against another chapter in this pass:** December sun-hours (Vol 5 Ch 3 §3.2, 1.0–1.5 h) and its worked example (§2.3, 1.3 h): the main chapter's figure of 3 h was wrong. Wire-salvage rules (Vol 9 Ch 6 Part 3.1, §6.12): consistent with §P3.6.

**From memory of historical or industry sources: treat as likely but check against a surviving reference [?]:**

| Item | Where | What to check |
|---|---|---|
| Z3 relay counts (≈ 2,600; 600 + 1,400 + 600), 22-bit word, 5 Hz clock | §7.4, §P3.0 | a history of computing |
| Tube heater currents, equivalents and pin-outs | §5.5, §P2.9, §P2.10 | an RCA, GE or Mullard receiving-tube manual |
| Paper-tape dimensions | §7.8 | an engineering handbook for teletype and data tape |
| Magneto ring voltage and frequency, bell resistance, loop limits | §P3.4 | a telephone-engineering text |
| Enterprise vs consumer flash retention standards | §P3.0 item 9, §8.2 | a storage-industry standard |
| Cuprox rectifier process and easy direction | §P2.8, §P3.8 | a metal-rectifier text (selenium and copper-oxide) |
| Layer-to-layer voltage rule | §P3.6.2 | a transformer-winding text; **always test** |
| Motor start multipliers (5–7×) and "3 × run kVA" | §P3.1.3 | an electrician's handbook |
| Ground-rod and frost-depth figures (carried forward) | §P2.1.3 | local practice and a surviving code |
| Human-power figures (carried forward) | §P2.3 | a physiology text |
| Archive-node power figures | §P3.11 | measure your own device with a meter |

---

## P3.15 Common mistakes added in pass 3

1. **Counting on grid-tied solar panels** to power a village in a blackout: their inverters shut down without a live grid (§P3.1.1).
2. Using a **modified-sine inverter** on a motor-driven pump or a medical device (§P3.1.2).
3. **Sizing a generator by the running load** instead of the **start** of the biggest motor (§P3.1.3).
4. **Running a 60 Hz transformer at 50 Hz** at full voltage (§P3.1.4).
5. Designing a **winter** system from **summer or autumn** sun-hours (§P3.2).
6. Putting a **3S4 or any 0.1 A tube** in a 0.05 A filament string, or leaving the string **unmetered** (§P3.0 item 4).
7. **Cranking a telephone magneto** while touching the line; **leaving a line without a spark gap** (§P3.4.3).
8. Winding a relay or coil **without leaving long leads**, **without counting turns**, or **covering it before the continuity test** (§P3.6.4).
9. Letting a relay's **armature close on bare iron** so it sticks (§P3.7.2).
10. Trusting a **written** rectifier direction instead of testing every junction (§P3.8).
11. Building a relay memory with **no thought of the standing power** (§P3.9).
12. Wiring a **"clear" signal as normally open** in an interlocking, or leaving out the **human check** (§P3.10.4).
13. **Leaving the archive node running** all day (§P3.11).

---

## Revision pass 3 — log

**Date of pass:** this scheduled run (Rebuild Humanity 51/60, third visit). The main chapter and the pass-2 addendum were read in full; **nothing was cut or rewritten in them**. As in pass 2, the new and corrected material is held in this addendum so that the roughly 22,000-word main file is not re-typed (re-typing risks introducing new errors). At the next full re-typeset, merge all three files.

**Errors found and fixed (ten; §P3.0):** December sun-hours (3 h written; Vol 5 Ch 3 gives 1.0–1.5 h) and a wrong cross-reference to the sun-hour table; Zuse Z3 relay count; uncertain rectifier direction and an acid-pickling step that attacks the oxide to be kept; battery-tube filament string assumptions; telephone circuit drawing and missing ring-voltage hazard; the 7 MHz coil statement refined; pedal-generator ratio wording; lamp-limiter voltage assumption; enterprise-flash retention; relay-memory power not explained.

**Checks run:** see §P3.14. All pass-1 and pass-2 numeric tables were recomputed again; **no further numeric errors were found** besides those listed.

**Added:** the grid-forming and grid-tied inverter facts, UPS and EV-battery warnings, motor starting and source sizing, and the tolerance of switch-mode supplies (§P3.1); the honest winter power calculation and the two-tier plan (§P3.2); the one-afternoon card (§P3.3); a build-grade local-battery telephone circuit with the ring-voltage warning and loop limits (§P3.4); the HF coil table for the regenerative receiver (§P3.5); magnet wire, insulation, winding jig, window rule and ampere-turn design method (§P3.6); drawings of the key, sounder, relay and stepping switch (§P3.7); a test method for rectifier junctions (§P3.8); memory options and the power of holding a bit in a relay machine (§P3.9); a worked, simulated interlocking with its real-world traps and a mechanical alternative (§P3.10); the archive node (§P3.11); additions to the apprenticeship schedule (§P3.12).

**Still open (for Revision pass 4 and later):**
- **Build and measure** (nobody has yet): a wound coil against §P3.5 and §4.12; a regenerative receiver (§5.6); a Royer converter (§P2.9.3); a copper-oxide disc and its direction (§P3.8); the pedal generator (§P2.3.1); a hand-wound relay's pull-in and drop-out (§4.4, §P3.7.2); the interlocking of §P3.10 on a bench with lamps.
- **Source checks** listed in §P3.14, especially a tube manual (pin-outs and heater data), a telephone-engineering text (§P3.4) and the Z3 history.
- **Electrician or line-worker review** of §2.9–§2.12, §P2.1–§P2.2 and §P3.1.
- **Real drawings** (the text diagrams in §P3.7 are still only text).
- **Possible new sections:** reading and repairing small-engine magnetos and ignition coils (shared with Vol 5 Ch 4); a hand-wound **telephone induction coil and carbon transmitter from scratch**; **batteries made from scratch** (shared with Vol 5 Ch 3); a **drum or card reader** for programs; **numerical methods by hand** for the tabulation work a relay machine might do (shared with Vol 7 Ch 1); and a **relay-computer fault-finding guide** with a known-good test tape.
- **Merge** the three files and typeset once the 60 chapters stabilise (see `book/README-assembly.md`).

*Revision pass 3 complete. Next: Revision pass 4.*
