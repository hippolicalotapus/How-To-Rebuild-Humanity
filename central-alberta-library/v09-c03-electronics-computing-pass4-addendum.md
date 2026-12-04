# Volume 9, Chapter 3 — Electronics & Computing Restart: Revision Pass 4 (Addendum)

*Part of "How To Rebuild Humanity" — private working copy. This addendum belongs to `book/v09-c03-electronics-computing.md` (pass 1 + Revision pass 1), `book/v09-c03-electronics-computing-pass2-addendum.md` and `book/v09-c03-electronics-computing-pass3-addendum.md`. Read all four together. Nothing in the earlier files has been cut. Where this addendum corrects an earlier text, **the correction wins**. Sections of the main chapter are cited as §2.x … §13, pass-2 sections as §P2.x, pass-3 sections as §P3.x; new sections here are numbered **§P4.x**. Sections §4.2, §4.5, §4.6, §4.7 and §4.9 of the main chapter (cited by Vol 5 Ch 6) are untouched.*

**Assembly note:** in print order place this addendum immediately after the pass-3 addendum's "Revision pass 3 — log" and before Volume 9 Chapter 4. At the next full re-typeset, merge every correction into its home section and keep all four logs.

**How this pass worked.** The three earlier files were read in full. Every number that could be recomputed was recomputed with a script (AWG diameters, wire resistances, fault-loop lengths, coil inductances, the winding-window rows, the relay-machine test tapes). Two facts that earlier passes had marked "from memory" were checked against published sources (§P4.0 items 8 and 9). Two real drawing errors and one real safety error in the earlier text were found and are corrected below. Items still resting on memory are marked **[?]** and listed in §P4.12.

---

## P4.0 Corrections to the earlier text (read these first)

| # | Home section | Fault | Correct statement |
|---|---|---|---|
| 1 | **§4.4 coil table** | The wire sizes are paired with the wrong AWG numbers: "0.30 mm (≈ 30 AWG)" and "0.15 mm" with no gauge. 30 AWG is **0.255 mm**; 0.30 mm lies between 28 AWG (0.321 mm) and 29 AWG. | Use the table in **§P4.1**. The coil data (resistance, current, ampere-turns) were computed from the metric diameters and **are unaffected**; only the gauge labels were wrong. Rows read: 0.30 mm ≈ 28–29 AWG; 0.25 mm ≈ 30 AWG; 0.15 mm ≈ 34 AWG; 0.10 mm ≈ 38 AWG |
| 2 | **§P2.10 tube-base drawing** | The 9-pin drawing puts **pin 9 (heater centre-tap) at the top**, opposite the gap, and the heater pins 4–5 at the bottom, **next to the gap**. On a real noval base the **gap lies between pin 9 and pin 1**, so pin 9 sits **next to the gap** and the heater pair 4–5 sits **opposite the gap**. A builder who followed the old picture would wire the heater to the wrong pins and burn out a tube or never see it light | Replaced by the exact-angle drawings in **§P4.2**. The pin *assignments* in the text above the drawing (1 plate, 2 grid, 3 cathode, 4–5 heater, 6 plate, 7 grid, 8 cathode, 9 centre-tap) were right; only the picture was wrong |
| 3 | **§2.10 item 4 (rod resistance test)** | Probes at "20 m and 40 m" and "a battery of known current". The standard fall-of-potential method puts the voltage probe at about **62 %** of the distance to the far current probe (for a 40 m spacing, about **25 m**, not 20 m). A plain DC battery **polarises the soil and the rod** and reads wrong. Using a mains-fed supply without an isolating transformer can put mains voltage on the probes | See **§P4.3.2**: AC from an isolating transformer (or reversed DC averaged), low voltage, the 62 % rule, and a check by moving the voltage probe 3 m each way |
| 4 | **§P3.10.2 item 5** (bridge/ferry interlocking) | The text says that a broken wire or a dead battery makes "both signals go red". It does not. The **red lamps are fed through the same supply** (through the NC contacts of GA and GB). If the supply dies, **every lamp goes dark**. A dark signal is not a red signal | **A dark lamp means STOP.** Paint this on the signal board, teach it at the first drill, and use the hand check of §P3.10.4. A relay-operated red lamp cannot give a "red on power failure" signal; only a **mechanical** signal (a board that falls to "stop" by gravity or spring when the line wire is released) can. See §P4.10 |
| 5 | **§P3.6.4 worked design** | "From the table, 0.22 mm wire … is the nearest" but the table has no 0.22 mm row | Row added in **§P4.1.2**: 0.22 mm (pitch 0.24 mm): about 3,540 turns, 177 m, **80 Ω**, about 62 g of copper |
| 6 | **§P3.7.2 (relay adjustment)** | "Drop out cleanly at about 60–75 % of its pull-in current" is the *high* end of the range. A telephone-type relay with a wide residual gap drops out at **about 30–60 %** of its pull-in current; a **small** residual gap (the sticky condition the residual pin is there to prevent) pushes the ratio *down* and risks sticking, while a large gap raises the ratio and weakens the pull | Adjust to **drop-out between about 35 % and 65 % of pull-in** [?], and treat a relay that drops out **below about 20 %** as **sticky** (it may hold on residual magnetism or contact welding). Measure with a variable supply and a meter (§P2.11.2) |
| 7 | **§7.9 (RTM-8 instruction set)** | "BACK n" and "SKZ" are described informally; "move the tape back n rows" can be read from either the BACK row or the next row. The worked program (BACK 7 from row 16 to row 9) only works with one reading | **Definition (binding):** *the next instruction is taken from row (BACK's own row number − n)*. **SKZ:** *if A = 0, the following row is passed over without being obeyed* (the tape steps two rows). The test tapes in §P4.9 were run on a simulator with exactly these rules |
| 8 | **§8.2, §P3.0 item 9 (flash retention)** | Quoted from memory | **Checked against the JEDEC standard JESD218 (SSD requirements and endurance test method):** the **client** class is rated for **1 year unpowered at 30 °C**; the **enterprise** class for **3 months unpowered at 40 °C**; both are rated **at the end of the drive's rated write life**, with a functional-failure allowance of up to 3 %. A *fresh or little-used* drive holds data much longer; heat shortens it sharply. Figures confirmed |
| 9 | **§7.4, §P3.0 item 2 (Zuse Z3)** | Marked [?] | **Checked against published sources:** about **2,600 relays** in all; a **64-word memory of 22-bit words using 1,408 relays** (64 × 22); a clock of about **5.3 Hz**; programs on **punched film**. The split of the remaining 1,200 relays between calculation and control is not confirmed here and stays [?] |
| 10 | **§P3.2.2 item 3 (battery size)** | The 32 kWh battery was sized from the **panel-output** figure (8 kWh/day, which already includes the 0.8 loss factor). | From the **delivered** load of 6.4 kWh/day: 6.4 × 2 days ÷ 0.5 depth of discharge = 25.6 kWh; ÷ 0.9 (inverter) ≈ **28 kWh**. The old 32 kWh is a sound, slightly generous figure (about 14 % margin); keep it, but know where it comes from |

**Checked and found correct in this pass (no change needed):** the wire-resistance and voltage-drop tables of §2.9; the full-adder wiring and the half adder (re-traced by hand); the Wheeler coil tables of §4.12 and §P3.5 (recomputed: 6 turns 1.24 µH … 38 turns 16.7 µH, the tuning limits agree to 0.1 MHz); the winding-window rows 0.10–0.50 mm of §P3.6.4; the ampere-turn formula NI ≈ 380 √P; motor start currents in §P3.1.3; the 41-instruction multiplication program; tube heater currents in §5.5 (all match the standard published values as far as the author knows [?]); the octal heater pins 2 and 7.

---

## P4.1 Wire gauges: a metric–AWG table you can trust

### P4.1.1 Metric and AWG together

Copper, 20 °C, ρ = 0.0172 Ω·mm²/m. The AWG diameters follow the exact definition d = 0.127 mm × 92^((36 − AWG) ÷ 39).

| AWG | Diameter (mm) | Area (mm²) | Ω per km | Typical use |
|---|---|---|---|---|
| 18 | 1.024 | 0.823 | 20.9 | Small power wiring, lamp cords |
| 20 | 0.812 | 0.518 | 33.2 | Light chassis wiring |
| 22 | 0.644 | 0.326 | 52.8 | Hook-up wire |
| 24 | 0.511 | 0.205 | 84 | Telephone and signal wire |
| 26 | 0.405 | 0.129 | 134 | Coils for big relays |
| 28 | 0.321 | 0.081 | 212 | Relay and sounder coils, small transformers |
| 30 | 0.255 | 0.051 | 338 | Relay coils |
| 32 | 0.202 | 0.032 | 537 | Fine relay coils |
| 34 | 0.160 | 0.0201 | 854 | Fine coils |
| 36 | 0.127 | 0.0127 | 1,358 | Very fine coils |
| 38 | 0.101 | 0.0080 | 2,159 | Line relays, earphones |
| 40 | 0.080 | 0.0050 | 3,433 | Earphones |
| 42 | 0.063 | 0.0032 | 5,459 | Earphones |
| 44 | 0.050 | 0.0020 | 8,679 | Earphones, very fragile |

**Rule of thumb that is easy to remember:** every **3 AWG numbers** doubles the resistance; every **6 AWG numbers** halves the diameter; every **10 AWG numbers** multiplies the resistance by 10. **Check before you trust a label:** measure the diameter with a micrometer or by winding 20 turns side by side and measuring the length (diameter = length ÷ 20, less a little for the enamel).

### P4.1.2 Extra rows for the winding window (§P3.6.4)

Window 30 mm × 8 mm, mean turn 50 mm, 85 % winding efficiency, as in §P3.6.4:

| Wire (mm) | Pitch (mm) | Turns in window | Length (m) | Resistance (Ω) | Copper (g) |
|---|---|---|---|---|---|
| 0.22 | 0.24 | about 3,540 | 177 | **80** | 62 |
| 0.25 | 0.27 | about 2,800 | 140 | **49** | 62 |

For the 12 V, 2 W worked design of §P3.6.4, the 0.22 mm coil (80 Ω, 12 ÷ 80 = 0.15 A, 3,540 × 0.15 ≈ **530 ampere-turns**, heat 1.8 W) agrees with the target.

---

## P4.2 Tube-base drawings, exact (replaces the picture in §P2.10)

*Always compare with a tube manual when one survives. The pin numbering rule is standard: **look at the tube from below (pins toward your eye); number clockwise from the gap or key.***

### P4.2.1 Nine-pin ("noval") base: 12AX7, 12AU7, 12AT7, EL84 and kin

The base has **ten equal positions, 36° apart, with one position left empty**. The empty position is the **gap**. Pin 1 is the first pin **clockwise from the gap**; pin 9 is the last, so **the gap lies between pin 9 and pin 1**.

```
 View from BELOW, gap at the bottom (6 o'clock):

                      5
                4           6

            3                   7


            2                   8

                1  [ gap ]  9

 Angle of each pin, clockwise from the gap:
   pin 1 = 36°   pin 2 = 72°   pin 3 = 108°  pin 4 = 144°  pin 5 = 180° (opposite the gap)
   pin 6 = 216°  pin 7 = 252°  pin 8 = 288°  pin 9 = 324°
```

**12AX7 / 12AU7 / 12AT7 (twin triodes, same base wiring):**

| Pin | Function | Pin | Function |
|---|---|---|---|
| 1 | Plate, **section 2** | 6 | Plate, **section 1** |
| 2 | Grid, section 2 | 7 | Grid, section 1 |
| 3 | Cathode, section 2 | 8 | Cathode, section 1 |
| 4, 5 | **Heater** (the two ends) | 9 | **Heater centre-tap** |

**Heater wiring (unchanged from §P2.10):** 6.3 V — connect +6.3 V to pin **9** and 0 V to pins **4 and 5 tied together** (the two halves are then in parallel, 0.3 A). 12.6 V — connect 12.6 V across pins **4 and 5**; leave pin 9 free (the two halves in series, 0.15 A).

**Why the old drawing was dangerous.** With the gap at the bottom, the heater pair 4–5 sits at the **top-left** of the base, and pin 9, the centre-tap, sits **next to the gap**. The old picture had them swapped. Pins 9 and 1 are neighbours across the gap, and pins 4, 5 and 6 straddle the top: a wrong wiring would put 6.3 V across a plate or a grid.

### P4.2.2 Octal base: 6V6, 6L6, 6SN7, 6J5, 5Y3, 6SJ7 and kin

The base has a central spigot with a **key (rib)**. **Eight pins are 45° apart**, and the key lies **midway between pin 8 and pin 1** (so pin 1 is 22.5° clockwise from the key).

```
 View from BELOW, key at the bottom (6 o'clock):

                 4     5
            3               6

            2               7

                 1     8
                  [key]

 Angle of each pin, clockwise from the key:
   pin 1 = 22.5°  pin 2 = 67.5°  pin 3 = 112.5°  pin 4 = 157.5°
   pin 5 = 202.5° pin 6 = 247.5° pin 7 = 292.5°  pin 8 = 337.5°
```

**Typical power-pentode wiring (6V6, 6L6 and similar):** pin 2 and pin 7 heater; pin 3 plate; pin 4 screen grid; pin 5 control grid; pin 8 cathode (and, in beam-power types, the beam plates); pins 1 and 6 usually unused or the metal shell. **Twin triodes (6SN7):** 2 and 7 are the heater; 3, 5, 8 are one triode (plate, grid, cathode); 6, 4, 1 are the other. **Rectifiers (5Y3, 5U4):** 2 and 8 are the *filament* (the cathode and the 5 V heater are the same thing), and 4 and 6 are the two plates. *Flag [?]: several of these are from memory; test as in §P4.2.4 before applying voltage.*

### P4.2.3 Seven-pin miniature base: 6C4, 6AU6, 6AQ5, 1T4, 1R5 and kin

The base has **eight equal positions, 45° apart, with one left empty**. The **gap lies between pin 7 and pin 1**; pin 1 is the first pin clockwise from the gap. Pin *k* is *k* × 45° clockwise from the gap. Pin assignments differ widely between types; **use the manual**, or the identification method below.

### P4.2.4 Identifying an unknown tube without a manual (low-voltage method)

1. **Find the heater.** With the meter on ohms, measure between all pairs of pins. The heater is the pair with the **lowest resistance** (a few ohms to a few tens of ohms, cold). In a 12.6 V/6.3 V twin triode the pins on either side of the centre-tap read about **half** the full value.
2. **Heat it at its rated voltage**, if you can guess it from the resistance and the base type (§5.5): heater current in amps times the cold resistance is **far below** the working voltage (the heater's resistance rises several times when hot, see §P2.10). **Start from a low voltage and raise it slowly** while watching the current.
3. **Find the plate and the cathode.** After a minute, with the tube warm and the heater still on, measure between each remaining pair with the meter on a **low ohms range** (an ohmmeter's own battery is a weak plate supply). In a triode or pentode **one pair conducts in one direction only**: that is **cathode (−) and plate (+)**. The grid shows **no conduction** to either (infinite or very high).
4. **Verify** by a low-voltage plate test: heater on, 22.5 V on the plate through a 10 kΩ resistor, a milliammeter in series. Touching the grid with a **finger** (it picks up hum) should visibly make the plate current flicker. *Flag [?]: this is a test method, not a proof; a tube that passes it can still be low in emission.*
5. **Write the result** on the storage card and put the pin-out on the tube box.

---

## P4.3 Commissioning a village line: acceptance tests, the fault-loop check and the earth test

§2.5 gives the steps for bringing up a line; §2.10 gives the ladder of fuses. **Neither checks that a fuse will actually blow on the line you built.** This section does. It is the largest gap that the electrician review (§P4.12) is likely to find in the earlier text.

### P4.3.1 Why a fuse can fail to protect a long, thin line

A fuse opens when the current through it greatly exceeds its rating. A fault at the far end of a long line does **not** draw a huge current, because the **line itself limits it**. The current in a dead short at distance L is

**I_fault = V ÷ (Z_source + 2 L ρ ÷ A)**

where Z_source is the impedance of the generator or inverter and the transformer (use the measured value, §P4.3.3), L is the one-way length in metres, A the wire area in mm² and ρ = 0.0172 for copper (0.0282 aluminium; 0.15 steel). **Voltage drop** (§2.9) decides whether a line *works*; **fault current** decides whether it is *safe*. A line can pass the first test and fail the second.

**The 5× rule [?].** A plain wire or cartridge fuse is only dependable if the fault current is **at least about 5 times its rating**: at 2 × rating a fuse may carry the current for minutes, long enough to start a fire in the wire, and at about 5 × rating it opens in a fraction of a second. Breakers differ (a small breaker's magnetic trip acts at roughly 3–5 × rating, a thermal trip is slower). *Flag [?]: treat 5 × as a planning figure and replace it with the manufacturer's curve if one survives.*

So the **longest line a fuse can protect** is the length at which I_fault falls to 5 × the rating:

**L_max = (V ÷ (5 × I_fuse) − Z_source) × A ÷ (2 ρ)**

### P4.3.2 Table of longest protected line lengths (computed)

**Copper, 240 V single-phase, source impedance 0.3 Ω**, one-way length in metres; the fuse must see 5 × its rating:

| Wire | 5 A fuse | 10 A | 15 A | 20 A | 30 A |
|---|---|---|---|---|---|
| 1.5 mm² | 406 m | 196 | 126 | 92 | 57 |
| 2.5 mm² | 676 | 327 | 211 | 153 | 94 |
| 4 mm² | 1,081 | 523 | 337 | 244 | 151 |
| 6 mm² | 1,622 | 785 | 506 | 366 | 227 |
| 10 mm² | 2,703 | 1,308 | 843 | 610 | 378 |
| 16 mm² | 4,326 | 2,093 | 1,349 | 977 | 605 |
| 25 mm² | 6,759 | 3,270 | 2,108 | 1,526 | 945 |

**At 120 V the lengths are shorter** (the supply pushes less current for the same resistance): 2.5 mm² 327 m at 5 A, 153 m at 10 A, 94 m at 15 A, 65 m at 20 A; 10 mm² 1,308 / 610 / 378 / 262 m. *This is another strong reason to prefer 240 V for village distribution (§2.3).*

**How to read the table.** A 15 A branch fuse on **4 mm²** copper protects out to **337 m**; beyond that a bolted short at the far end draws less than 75 A and the fuse may not clear it. The same line is a legitimate 5 A line out to over a kilometre. **Remedy for a line that is too long for its fuse:** (a) a **smaller fuse** at the head of the line (the surest remedy; lights and radios need very little), (b) **thicker wire**, (c) a **fuse at the far end as well**, protecting the end section, (d) a **GFCI** at each house, which trips on a fault current of about 5 mA regardless of line length (§2.10), (e) a **transformer at the head** that raises the voltage (this increases fault current for a given line but brings the hazards of §2.9).

### P4.3.3 Generators and inverters: the source limits the fault current too

The table assumes a stiff source (0.3 Ω). A **salvaged small generator or inverter is not stiff**.

| Source | What a dead short does | Consequence |
|---|---|---|
| **Engine generator with a brushless, self-excited AVR** | The excitation can collapse; the sustained short-circuit current may be only about **1–3 ×** the rated current [?] | A 5 kW (21 A) set might give **20–60 A** into a short: a 20 A fuse may **never open**, a 10 A fuse will |
| **Alternator with compound or permanent-magnet excitation** | Holds about **3 ×** rated current for several seconds [?] | A 15 A fuse on a 5 kW set can open if the line is short |
| **Inverter or inverter-charger** | **Current limit** at about 1.5–2 × rated, then it **trips itself off** in a fraction of a second | The inverter's own trip, not your fuse, protects the line; **expect nuisance trips** on motor starts; **do not count on a fuse opening** |
| **Hydro synchronous alternator with an AVR** | Usually 2–3 × for a short time | Similar to the generator |
| **Battery bank direct to the line (DC)** | Thousands of amperes | Fuse at the battery (§P2.4); **different problem** |

**Rule.** **Choose each fuse small, about 1.5–2 × the real load it feeds, and make the fuse nearest the source the one sized to the source's own short-circuit current**, not to its nameplate rating. Do **not** fit an oversized fuse "to stop nuisance blowing". If a fuse blows, find out why.

### P4.3.4 Measuring the loop impedance with a known load (no special instrument)

You need a meter that reads **0.1 V** resolution on the 240 V range and a **known resistive load** (a 1.5 kW heater element or a bank of lamps whose current you can measure).

1. At the **far end of the line** (the farthest house), read the voltage with the **line unloaded**: V₀.
2. Switch on the **known load** at that point. Wait a few seconds, read the voltage again: V₁, and read the current I (clamp or in-line meter; or compute I = P ÷ V for a resistive load).
3. **Z_loop = (V₀ − V₁) ÷ I** (ohms). Repeat three times and average; the source voltage drifts, so read V₀ again after the load is off.
4. **Prospective fault current = V₀ ÷ Z_loop.** Compare with 5 × the fuse rating.

**Worked example.** A 4 mm² copper line 500 m long feeding a house. V₀ = 242.0 V; with a 1.5 kW heater (6.2 A) V₁ = 236.4 V. Z_loop = 5.6 ÷ 6.2 = **0.90 Ω**. Fault current = 242 ÷ 0.90 = **270 A**. The calculation from the table gives (2 × 500 × 0.0172 ÷ 4 = 4.3 Ω) **4.6 Ω with the source**, i.e. only **52 A**. **The measurement disagrees with the calculation by a factor of five**, so one of them is wrong. The most likely cause: the 4 mm² number was wrong (the line is 25 mm² salvaged cable), or the length was 100 m, not 500 m. **That disagreement is exactly why the test exists.** Resolve it before energising houses; never accept the better of the two figures.

**Accuracy.** The test is crude: a source that changes voltage under load, or a poor joint that is heating up, will confuse it. A **fall of V₀ − V₁ below 0.5 V** is too small to trust at 0.1 V resolution; use a bigger load.

### P4.3.5 The earth-rod test, done correctly (corrects §2.10 item 4)

1. Drive two small probes in a **straight line** from the rod being tested: a **current probe C at 40 m** and a **voltage probe P at 25 m** (about **62 %** of the distance to C).
2. Pass an **alternating current** through the loop rod → soil → C. **Use low voltage (6–24 V AC) from a small isolating transformer** (never a bare mains tap) and a series lamp or resistor to limit the current to a few hundred milliamperes. A **reversing DC** supply (a battery and a hand switch, readings averaged over both directions) is an acceptable alternative; steady DC from one battery is not.
3. Read the AC voltage between the rod and P, and the current: **R = V ÷ I**.
4. **Move P 3 m closer and 3 m further and repeat.** If the three readings agree within about 10 %, accept the middle one. If they differ, the probes are in each other's field or the line is crooked: move C further out.
5. Keep **people and animals away from the probes** during the test. **Never test during or near a thunderstorm.**
6. Record the date, the soil condition (dry, wet, frozen) and the reading on a tag at the rod (§P2.1.3).

### P4.3.6 The commissioning sheet (one page per line)

| # | Test | How | Pass (planning values [?]) |
|---|---|---|---|
| 1 | **Route and joints** | Walk the whole line; look and feel | No sagging joints, no green or burnt joints, no wire touching trees, poles upright |
| 2 | **Continuity of every conductor** | Short the far end; meter at the near end | R within **±15 %** of the computed value (§2.9, §P4.1); **the neutral as good as the line** (§P2.1.2) |
| 3 | **Insulation** | Far end open; meter on the highest ohms range, each conductor to earth and to the others (a 500 V insulation tester if one survives) | **At least about 1 MΩ** with a 500 V tester; with a plain multimeter "OL" in dry weather; **a reading falling in wet weather means dirty or cracked insulators** |
| 4 | **Polarity** | Line, neutral and earth identified at every outlet by test lamp | Line to the correct side everywhere |
| 5 | **Earth rods** | §P4.3.5 | **25 Ω or less** at the source and at houses (§P2.1.3); record the winter figure too |
| 6 | **Loop impedance and fault current** | §P4.3.4 | Prospective fault current **at least 5 × the fuse** at the source, and **at the farthest house** (§P4.3.2) |
| 7 | **No-load voltage** | Energise with no houses connected | Within **±5 %** of nominal at the far end |
| 8 | **Voltage drop under load** | Use the **dump heater** as a test load at the far end of the line | **5 % or less** at peak load (§2.9) |
| 9 | **GFCI trip** | Press the test button; use a 30 kΩ resistor from line to earth with a meter in series to produce a 5–8 mA leak at 240 V (**insulated, fused test lead; trained person only**) | Trips each time; **trip time well under a second** |
| 10 | **Overcurrent trip (trained person only)** | A **real** short-circuit test is **not** done on a village line; use the **calculation** (test 6) and, for a **small branch**, a **deliberate overload** with a measured heater bank and a stopwatch to see the fuse or breaker open at about 2 × rating | Opens within the **minutes** a fuse curve suggests, and the **far-end voltage never collapses** |
| 11 | **Isolation drill** | The lock-and-tag sequence of §2.12 | Every step done in order, with two people signing |
| 12 | **Hand-over** | Log: date, who, results, drawings | Two copies of the sheet, one at the source and one at the archive (§8.6) |

**Rule.** A line that has not passed **all twelve** is not "commissioned". It may be run on a **trial basis** with **lights and radios only** and an operator watching the source.

---

## P4.4 Batteries for the telegraph: the gravity (crowfoot) cell and the cost of closed-circuit working

### P4.4.1 Why this matters

The closed-circuit telegraph of §4.3 draws **current all day and all night**. At 24 V and 30 mA that is **0.72 W**, or **17 Wh/day**: **trivial** for a lead-acid battery with a little solar charge (§P2.4; Vol 5 Ch 3), but **a lot** for a primary cell that is consumed as it works. The historic answer for the first telegraph lines was the **gravity cell**.

### P4.4.2 What it is

A glass jar about 15 cm tall. In the **bottom**: a **copper** electrode (a flat spiral or a sheet with an insulated lead wire) buried in **copper sulphate crystals** (bluestone). At the **top**: a **zinc** electrode shaped like a crowfoot (a flat casting with spreading arms) hung from the rim in a **dilute zinc sulphate (or magnesium sulphate) solution**. The two solutions lie in **layers** because the heavy copper sulphate solution is denser (hence "gravity"): **no porous partition**.

* **Open-circuit voltage:** about **1.0–1.1 V** per cell. **Twenty-four cells make about 24–26 V.**
* **Internal resistance:** a few ohms per cell [?]; with a **300 Ω line relay** the resistance is negligible, but with a low-resistance sounder the cells' resistance adds up.
* **Chemistry (in words):** the zinc dissolves into the top solution; copper from the bottom solution is deposited on the copper electrode. The bluestone slowly dissolves to keep the bottom layer saturated.

### P4.4.3 How much zinc and bluestone a line eats

* **Zinc used:** 1.22 g per ampere-hour. At **30 mA** a cell uses 0.72 Ah/day = **0.88 g of zinc/day**; **24 cells use 21 g/day**, about **7.7 kg of zinc a year**. *(Computed: Zn 65.4 g/mol ÷ 2 electrons ÷ 26.8 Ah per mole of electrons = 1.22 g/Ah.)*
* **Copper sulphate used:** similarly about **3.7 g per ampere-hour** (CuSO₄·5H₂O 249.7 ÷ 2 ÷ 26.8), roughly **2.7 g/day per cell**, **0.9 kg per cell per year**.

**Verdict.** For a **long-term, closed-circuit** line, **a lead-acid battery with solar trickle charge is far cheaper in materials**. Use gravity cells for a **short line, an occasional line, or when no lead-acid is left**. Use **open-circuit working** (§4.3: a battery at every station, no current when idle) to cut the consumption by 90 % or more.

### P4.4.4 Care and hazards

1. **Copper sulphate is toxic to swallow and irritating to skin and eyes.** Eye protection and gloves when handling crystals; wash hands; keep out of the reach of children and animals; **never pour spent solution on the ground near a well or stream**. Spent bluestone solution is a hazard to water and soil: keep it in a closed jar and reuse it.
2. **Never move a cell.** Shaking mixes the layers; **a blue top layer** means copper sulphate has diffused upwards and will plate copper on the zinc (a fault called "blue-stoning"). **Cure:** short the cell through a resistor for a day, or siphon the top and replace with clean zinc-sulphate solution.
3. **Keep the zinc clean and amalgamated** only if you have mercury, **which this chapter says to avoid** (§1). Clean zinc works without it.
4. **Lay a thin film of oil** on the top of the liquid to slow evaporation; add water to keep the level.
5. **Never use a gravity cell for heavy current**; it is a **slow, small-current** source. For a **short-circuit** a copper electrode will be coated with zinc deposit and the cell spoiled for days.
6. **Zinc source:** old dry-cell cans, galvanised sheet (not good: lead and iron impurities), roof flashing, a casting of scrap zinc (Vol 4 Ch 2). **Copper source:** any clean copper sheet or wire. **Bluestone:** from copper and sulphuric acid in air, or a surviving agricultural supply [?]; see Vol 4 Ch 6 for the acid.

---

## P4.5 A telephone induction coil and a carbon transmitter from scratch

*§P3.4 gave a build-grade telephone circuit and the values of a salvaged coil. If you have no salvaged telephone, this is how to wind your own. **Flag [?]: the design values are computed, not measured; build a pair, listen, adjust the turns.***

### P4.5.1 The induction coil

A straight, open **rod core** (it saturates less, since the DC from the battery would saturate a closed core): a **bundle of soft-iron wires** (annealed binding wire or thin nails), **10 mm diameter, 90 mm long**, wrapped in paper. On it, wind (**all windings in the same direction**):

| Winding | Wire | Turns | Layers | Length | Resistance |
|---|---|---|---|---|---|
| **Primary** (in series with the battery and the transmitter) | **0.4 mm** (about 26 AWG) | **250** | 2 layers of about 160 turns, pitch 0.44 mm | about 11 m | about **1.5 Ω** |
| **Secondary** (to the line and receiver) | **0.15 mm** (about 34 AWG) | **3,000** | about 8 layers of about 410 turns, pitch 0.17 mm | about 165 m | about **160 Ω** |

*Turns ratio 12 : 1; the secondary is wound **over** the primary with a layer of waxed paper between and between each layer of the secondary (§P3.6.2). Leave 10–15 cm leads, count turns twice (§P3.6.3), test continuity before covering.*

**Check the numbers (computed):** mean turn 45 mm on the primary: 250 × 0.045 = 11.25 m of 0.4 mm wire (0.1257 mm²) gives 1.54 Ω. Secondary mean turn 55 mm: 3,000 × 0.055 = 165 m of 0.15 mm wire (0.01767 mm²) gives 160 Ω.

**Connection.** Primary + battery + transmitter in series (the local circuit). Secondary + line + the far receiver (§P3.4.1). **Wrong-way connection of one winding** reduces the volume: swap the ends of the secondary and listen again.

### P4.5.2 The carbon transmitter

The carbon microphone varies its **resistance** with the pressure of a diaphragm on **loose carbon granules**.

**Parts:**

| Part | Make | Size |
|---|---|---|
| **Granules** | Hard carbon (**anthracite**, retort carbon, the black rod from a dead **zinc-carbon cell**, or arc-lamp carbon), **crushed and sieved** between 0.2 and 0.5 mm (cloth sieves of two meshes) | A teaspoon |
| **Granule chamber** | A shallow cup of brass or **carbon**, **15 mm diameter × 3 mm deep**, lined with a **felt or mica ring** so that the granules touch only the two electrodes | |
| **Electrodes** | The cup (one electrode) and a brass or carbon disc on the diaphragm (the other) | |
| **Diaphragm** | **Thin aluminium, tinned iron or mica**, 0.15–0.25 mm, 50 mm across | |
| **Mouthpiece** | A funnel of wood or tin to concentrate the sound | |

**Pre-treatment of coal granules.** Anthracite and gas-retort carbon should be **calcined**: packed in a **closed iron box** with sand and heated to **a red heat for an hour** to drive off volatile tars, then cooled in the box. *Flag [?]: the best historical granules were specially heat-treated; try several carbon sources and listen.* **Wash** the crushed granules and dry them thoroughly; any damp makes the microphone noisy.

**Behaviour.** Resistance **20–200 Ω** at rest (adjust the granule volume), current **20–60 mA** from 3–6 V [?] (§P3.4.2). **Packing:** after a few days, granules cake and the microphone goes dull. **A sharp tap on the case restores it.** Place the transmitter **upright**; some instruments rotate the chamber slightly to loosen the granules.

### P4.5.3 Testing a pair on the bench

1. Connect a **three-cell battery** (4.5 V), the transmitter and the primary in series. Meter on mA: **the current should be 20–60 mA**, falling when you blow gently on the diaphragm.
2. Connect the **secondary** to a receiver (earphone) across a **loop of 100 Ω** (a resistor or a short length of wire). Speak into the transmitter: you should hear your voice **faintly** in the earphone.
3. **Add the line resistance** (§P3.4.2). Speech should stay intelligible at **a few hundred ohms**. If it is faint: adjust the granule volume; swap the primary leads; add a turn or two to the secondary.

---

## P4.6 Magnetos and ignition coils: what the electronics worker needs to know

*Engine ignition is covered in Vol 5 Ch 4 §2.3 (spark test, plug gap about 0.6–0.8 mm, magneto air gap about 0.3 mm). This section covers only the electrical aspects that matter for this chapter: testing a magneto or coil, and using one as a part.*

### P4.6.1 What is in a small-engine magneto

* **Flywheel magneto:** magnets set into the flywheel pass a **laminated iron coil assembly** and induce a pulse in the **primary** winding (a few turns of thick wire, about 0.2–1 Ω). A set of **breaker points** (or a solid-state switch) interrupts the primary current and a **condenser** (capacitor) across the points absorbs the spark; the sudden collapse induces **15–25 kV** in the **secondary** (thousands of turns of fine wire).
* **Typical resistances (flag [?]):** primary **0.3–1 Ω**; secondary **2–15 kΩ**. A secondary reading **open** means a broken fine wire; **very low** means shorted turns. Measure **before** replacing the coil.
* **Condenser:** typically about **0.2–0.3 µF**; a shorted one kills the spark, a dried one burns the points.

### P4.6.2 Tests

1. **Primary and secondary ohms** (above).
2. **Air gap** between magnets and coil: **about 0.3 mm** (a card between); a gap too wide weakens the spark, too small catches the flywheel.
3. **Spark test** outdoors, away from fuel: Vol 5 Ch 4 §2.3.
4. **Condenser test:** with the meter on ohms the reading should jump toward 0 Ω and climb slowly back to "OL"; a steady reading means it is leaky; a permanent short is dead.
5. **Magnets weak or lost:** a flywheel that has been dropped may have lost magnetism; **no field that attracts a screwdriver at 1 cm** means a weak magnet, and **replacement or re-magnetising** (stroking with a strong magnet, §Vol 7 Ch 2 §8.4) is needed.

### P4.6.3 Re-using magnetos and coils as parts

* **A hand-cranked magneto** (telephone ringing generator, old field telephones) gives **70–110 V AC** (§P3.4.2) and is the right source for a **ringing circuit** (§P3.4.3 hazard).
* **A small-engine ignition coil** is a **step-up transformer** with a ratio of the order of 1:100 or more. **It makes 15–25 kV: do not touch the output or its lead when the primary is switched.** It is **not** a source for a radio transmitter: **a spark gap transmitter makes a wide, noisy signal that jams everything nearby (§4.5 stage 2), so do not build one.**
* **Never run an ignition coil off a battery with a plain switch** without a **condenser** across the contact: the contact will burn.

---

## P4.7 Microcontrollers and single-board computers: the "bridge computer"

### P4.7.1 Why this belongs in the path from relays to computers

Sections 7.1–7.11 and §P3.9 are honest that a relay or tube computer will be **slow and expensive**. Between the relay machine and a laptop lies **a small, cheap, low-power computer on a single chip** (a **microcontroller**), found in most appliances, tools, car parts, toys and "maker" boards. A microcontroller runs on **a few milliwatts** to **about 0.1 W**, **has its own memory on the chip** (no separate memory, no hard drive), and with its toolchain can do **the jobs a relay computer would do**, **thousands of times faster**.

| Task for a village | Relay or mechanical way | Microcontroller way |
|---|---|---|
| Telegraph **keyer** (turn text into Morse; decode tone to text) | Operator's hand | A chip with a small program and a buzzer |
| **Battery monitor** (voltage, current, amp-hours) | A person with a meter and a log | Chip, a resistor divider, a shunt, a display |
| **Load-shedding and timers** (§2.11) | Relays and uniselectors | Chip with a handful of output relays |
| **Weather logger** (temperature, pressure) | Notebook | Chip and a sensor; data to paper |
| **Calculation** (tables, bookkeeping) | RTM-8 (§7.9) | A chip with a calculator program, a keypad and a display |
| **Data library reader** | — | A single-board computer (§P3.11) |

### P4.7.2 What to salvage first (priority list)

1. **The programming hardware:** **USB-to-serial adapters** (they let a laptop talk to almost any chip), **ISP programmers** (a 6- or 10-pin cable for AVR chips), **debug probes**, **breadboards** and **jumper wires**.
2. **Whole boards** that can be **re-programmed**: **Arduino-type boards** (AVR chips such as the ATmega328P), **Raspberry Pi Pico-type boards** (RP2040), **ESP32** boards, **STM32** boards, plus **single-board Linux computers** for the library node (§P3.11).
3. **Spare chips in sockets** (DIP packages are easiest to handle by hand): ATmega328P, ATtiny85, 555 timers, shift registers, logic chips.
4. **Datasheets and manuals on paper**: **print the datasheet of each chip type you keep** (a few dozen pages each; Vol 7 Ch 6; §8.8).
5. **The toolchain on disk:** see §P4.7.4.

### P4.7.3 The facts that matter (flag [?] where marked)

| Item | Fact |
|---|---|
| **Logic voltage** | **5 V** (older AVR, Arduino Uno) and **3.3 V** (RP2040, ESP32, STM32, most modern boards) **are not interchangeable**. **Applying 5 V to a 3.3 V pin can destroy it.** Check the label or the manual; use a **resistor divider** (for example 1 kΩ and 2 kΩ) to drop a 5 V output to 3.3 V |
| **Power** | An **AVR at 5 V and 16 MHz** draws about **10–15 mA (50–75 mW)** and **microwatts** in deep sleep [?]; an **RP2040** about **20–25 mA at 3.3 V** [?]; an **ESP32** **tens to hundreds of mA** when its radio is on |
| **Programming memory (flash)** | **Rewritable about 10,000 times** (AVR) [?]; **retention** stated in the ATmega328P datasheet as about **20 years at 85 °C and 100 years at 25 °C** [?]. A chip **already programmed and kept cool and dry** holds its program **for decades** |
| **Brick resistance** | **RP2040:** a permanent boot ROM lets you reload firmware by holding BOOTSEL as you plug in the USB; **very hard to brick**. **ESP32:** reloadable over serial with a flashing tool. **STM32:** built-in serial bootloader. **AVR:** programmed over ISP (SPI); the **fuses** can be set wrongly (for example to an external clock that is not present), which **needs a clock source to recover** |
| **Static** | Handle chips by the edges with a grounded wrist; store in foil (§3.6) |
| **Fakes and clones** | Clone boards use different USB-serial chips (CH340, CP2102, FTDI); **keep drivers or a system that includes them** |

### P4.7.4 The offline toolkit (what to store with the chip stock)

* **A C or assembly toolchain** for the chips you hold (**avr-gcc and avrdude** for AVR; **the Pico SDK** or **MicroPython** for RP2040; the **esptool** for ESP32). **Copy the compiler, libraries and documentation** to **two** devices.
* **A text editor** and **a terminal program**.
* **Finished, tested firmware images** for the jobs you need, **checksummed and printed as hex** with the checksum on each line (§P2.12.3).
* **A printed one-page "bring-up card"** for each board: its voltage, pin-out, how to enter the bootloader, how to load a program.

### P4.7.5 The mechanical fall-back rule

**Do not make a life-safety function depend on a chip alone.** A microcontroller can be a **controller** for the dump load, the interlock or the load shed, but the **fuse, the overspeed deflector, the mechanical interlocking and the hand switch must work without it** (§P2.2.4, §P3.10.5). A program can crash, a chip can latch up, a brown-out can leave an output stuck on.

---

## P4.8 Numerical work for a relay machine: what the RTM-8 can and cannot do

The RTM-8 (§7.9) has **8-bit registers, no carry flag, no shift and no multiply**. It **adds and subtracts** modulo 256 and **loops**. This section says honestly **what it is good for**, and gives **three test tapes** that double as **fault-finding tools** (§P4.9).

### P4.8.1 The limits

* **Range 0–255 (unsigned)**; negative numbers by two's complement (§7.7). **Overflow wraps silently** (255 + 1 = 0).
* **No carry or borrow flag.** A 16-bit result needs a **ninth relay** that remembers an overflow (the carry out of the 8th adder stage) and a second tape pass that adds it into a second register. **Add this before you build anything useful.**
* **Multiplication** is repeated addition; **division** repeated subtraction (§P4.8.2). At 1 step per second, a multiply of 100 × 100 takes **hundreds of steps** and a division of 255 by 3 takes about **250 steps**.

### P4.8.2 Tables by differences on the RTM-8

The method of §6.5 makes a table **with additions only**: for squares, the first difference starts at 3 and grows by 2 each step. With R0 = square, R1 = first difference, R2 = count, R3 = 1, R4 = 2:

```
 s_(n+1) = s_n + d_n         d_(n+1) = d_n + 2          start s = 1 (= 1²), d = 3
```

The **printed table** is made by **writing down the accumulator** every time the **PAUSE** lamp (a HALT that the operator releases) lights; the RTM-8 has **no output printer**.

### P4.8.3 What the machine is worth

For **table-making and tabulation** of the surveyor's, miller's and treasurer's kind (§7.9), **an RTM-8 with a carry relay is useful**; for **everything else, a person with a slide rule (§6.2), an abacus and a table is faster**, and **a microcontroller (§P4.7) is faster still**.

---

## P4.9 Relay-machine test tapes and fault-finding

*Applies to the RTM-8 of §7.9 with the definitions of §P4.0 item 7. All three tapes below were run on a simulator; the results are exact. Rows are numbered from 1. Registers R0–R7. "A" is the accumulator.*

### P4.9.1 Test tape T1 — the adder check (self-checking)

Purpose: tests **load, store, add, subtract, skip** and the register file in about **11 steps**. At the end, **R7 = 1 and the machine halts at row 12 if everything is right; it halts at row 9 if the adder or a register is wrong.**

| Row | Instruction | Comment |
|---|---|---|
| 1 | LDI 12 | A = 12 |
| 2 | STA R0 | R0 = 12 |
| 3 | LDI 31 | A = 31 |
| 4 | STA R1 | R1 = 31 (the expected sum) |
| 5 | LDI 19 | A = 19 |
| 6 | ADD R0 | A = 19 + 12 = 31 |
| 7 | SUB R1 | A = 31 − 31 = **0** if all is well |
| 8 | SKZ | If A = 0, pass over the next row |
| 9 | HALT | **FAIL stop** (A ≠ 0 shows the error in the lamps) |
| 10 | LDI 1 | A = 1 |
| 11 | STA R7 | R7 = 1 (pass flag) |
| 12 | HALT | **PASS stop** |

**Simulated result:** halts at row 12 after **11 instructions** with R7 = 1, R0 = 12, R1 = 31.

### P4.9.2 Test tape T2 — the wrap-around check

Purpose: tests **all eight bits** of the adder, including the top bit and the wrap at 256. Add 31 to itself nine times in all (R0 = 31; A = 31 + 8 × 31).

| Row | Instruction |
|---|---|
| 1 | LDI 31 |
| 2 | STA R0 |
| 3–10 | ADD R0 (eight times) |
| 11 | HALT |

**Correct result:** 31 + 8 × 31 = 279 = 256 + 23, so **A shows 23 = 00010111**. Any other value points to a **faulty bit** (compare the lamps with 00010111: a bit that differs is the faulty stage). Re-run with LDI 255 to exercise every bit.

### P4.9.3 Test tape T3 — the loop and counter check (squares)

Purpose: tests **BACK**, **SKZ**, **registers R0–R4** and **repeated operation**. It makes the square of 10 by nine additions.

| Row | Instruction | Comment |
|---|---|---|
| 1 | LDI 1 | |
| 2 | STA R0 | R0 = 1 (square) |
| 3 | LDI 3 | |
| 4 | STA R1 | R1 = 3 (first difference) |
| 5 | LDI 9 | |
| 6 | STA R2 | R2 = 9 (count) |
| 7 | LDI 1 | |
| 8 | STA R3 | R3 = 1 |
| 9 | LDI 2 | |
| 10 | STA R4 | R4 = 2 |
| 11 | LD R0 | **Loop starts** |
| 12 | ADD R1 | square + difference |
| 13 | STA R0 | |
| 14 | LD R1 | |
| 15 | ADD R4 | difference + 2 |
| 16 | STA R1 | |
| 17 | LD R2 | |
| 18 | SUB R3 | count − 1 |
| 19 | STA R2 | |
| 20 | SKZ | If the count is 0, pass over the next row |
| 21 | BACK 10 | **Row 21 − 10 = row 11** |
| 22 | LD R0 | |
| 23 | HALT | |

**Simulated result:** **A = 100** at the final HALT after **110 instructions** (R0 = 100, R1 = 21, R2 = 0). The final difference 21 is the next odd number after 19, as it should be. Intermediate squares (4, 9, 16, 25 …) can be seen by inserting a **PAUSE** after row 13.

### P4.9.4 Fault-finding table for a relay computer

| Symptom | Likely cause | Test | Cure |
|---|---|---|---|
| **T1 stops at row 9** | A register relay not holding; adder bit stuck | Run T2 to find the bad bit; load each register in turn and read the lamps | Swap the relay for a spare; clean contacts (§7.10) |
| **T2 gives the wrong number, a fixed bit wrong** | **Stuck or dirty contact** in that bit's full adder (§7.7) | Lamp on the SUM output of that stage; step the inputs by hand | Burnish the contact (no oil), replace the relay |
| **Result right at first, wrong after an hour** | **Heat** (coils warming) or **supply sag** as relays pull in | Measure the supply voltage during a busy step; open the box | Thicker supply wires, a bigger battery, ventilation (§7.10 item 6) |
| **Result varies from run to run** | **Intermittent contact** or **bounce** (the row is read before the fingers settle) | Run the same tape ten times; slow the clock | Longer settling time (§7.8 item 5); clean the roller |
| **Loop never ends** | **SKZ not testing**; count not decremented; tape reader skipping a row | Run T3 with a **PAUSE** after each loop; watch R2 | Check R2 and R3; check the reader fingers |
| **Machine stops dead** | **Blown fuse**, a stuck step-magnet pawl or a broken wire in the control circuit (**fail-safe: a break stops the machine, §P2.7.2**) | Look for the lamp that last changed | Replace fuse; free the pawl; trace the wire |
| **All lamps dim** | Supply collapsing | Meter on the supply | Check the battery and the charger (§P2.4) |
| **Relay buzzes** | Coil supply too low or AC ripple on DC | Meter | Smoothing capacitor; raise the voltage (§P2.11.2) |
| **Burnt smell** | **Overheated coil** (a relay stuck partly closed, or a short in the diode across a coil) | **Switch off first.** Find the hot relay with the back of the hand | Replace; look for the cause before the next power-up |

### P4.9.5 The weekly routine

1. Run **T1, T2 and T3** on the **first power-up of the week**; write the time and the results in the **machine log**.
2. If **any** differ from the values above, **do not** run real work until the fault is cured and all three pass again.
3. **Keep a "known good" copy of each tape** (two copies in separate boxes) and **re-punch every year** (paper tape swells and shrinks with humidity, §7.8).
4. Once a month, **swap two relays** of the same type from the spare box into positions that have run for months; a relay that sticks while idle is found early.

---

## P4.10 A mechanical signal that fails to STOP (answer to §P4.0 item 4)

For the bridge, ferry slip or single track of §P3.10, a signal that **cannot show GO unless power and relays are healthy** is best made **mechanical**:

* **A semaphore arm or a board** that is held at "GO" **only by the pull of a wire or a solenoid**; when the pull is released by **a lever, a relay, a broken wire, a dead battery or a person's hand**, **gravity or a spring drops it to "STOP"**. This is how railway semaphore signals work: **the arm is heavier at the "stop" end**, so a broken wire gives STOP.
* **A lever frame with a locking bar** (§P3.10.5) holds the two levers so that both cannot be pulled together.
* **The electric relay version** (§P3.10) is for **remote lamps and learning**; the mechanical version is for **safety**.

**Rule.** *A signal that is out is a stop signal.* Teach it (a dark lamp is STOP), paint it on the board, and **look at the lamps** before each vehicle enters.

---

## P4.11 Apprenticeship schedule: additions for this pass

Add these to the schedule of §P2.13 and §P3.12:

| Stage | New tasks | Pass test |
|---|---|---|
| **2 (months 4–6)** | Make the **AWG table** of §P4.1 yourself by measuring five wires; compare | Explain why every 3 AWG numbers doubles the resistance |
| **3 (months 7–9)** | Wind a **telephone induction coil** (§P4.5.1) and **carbon transmitter** (§P4.5.2); build a pair and test across 100 Ω | Intelligible speech across a 300 Ω line |
| **4 (months 10–12)** | **Identify an unknown tube** by the method of §P4.2.4 and **verify against a manual** if one is available | Correct pin-out, plate current flickers with a finger on the grid |
| **5 (months 13–18)** | **Measure the loop impedance** of a real line (§P4.3.4) and **compute** it (§P4.3.2); resolve any disagreement; **run T1–T3** on the relay machine | Explain which of two disagreeing figures to trust and why |
| **6 (months 19–24)** | **Commission a small line** with the **twelve-test sheet** (§P4.3.6), supervised; **load a program onto a microcontroller** and print its hex listing with checksums (§P2.12.3) | Pass the sheet; reproduce the checksum |

**Competence rule (unchanged):** no one works on a line above 50 V or inside a powered tube supply until two trained people have passed them in writing and in a practical test.

---

## P4.12 Verification status (what was checked, what still needs a source)

**Recomputed with a script in this pass (confident):** the AWG table (§P4.1.1); the extra winding rows (§P4.1.2); the fault-loop maximum lengths for 240 V and 120 V (§P4.3.2); the induction-coil resistances (§P4.5.1, by hand: 1.54 Ω and 160 Ω); zinc and bluestone consumption (§P4.4.3); the Wheeler coil table of §P3.5 (re-run); the three relay-machine test tapes (§P4.9, run on a simulator: T1 11 instructions, T2 result 23, T3 result 100 after 110 instructions); the octal and noval pin angles (§P4.2).

**Checked against a published source in this pass:** the JEDEC JESD218 retention classes (§P4.0 item 8); the Zuse Z3 memory relay count (1,408 for 64 × 22 bits), total (about 2,600) and clock (about 5.3 Hz) (§P4.0 item 9).

**From memory of historical or industry sources: treat as likely but check against a surviving reference [?]:**

| Item | Where | What to check |
|---|---|---|
| The **5 × rule** for a fuse to clear a fault, and breaker trip multiples | §P4.3.1 | A manufacturer's fuse or breaker curve |
| Short-circuit capability of small generators and inverters | §P4.3.3 | The machine's manual; a measurement with a small known fault through a limiting resistor |
| Insulation acceptance figure of 1 MΩ at 500 V | §P4.3.6 | The surviving electrical code |
| Gravity-cell internal resistance and open-circuit voltage | §P4.4.2 | A measurement |
| Induction-coil turns and wire; carbon granule size and resistance | §P4.5 | **Build a pair and listen** |
| Magneto primary/secondary resistances and condenser size | §P4.6 | The engine manual (Vol 5 Ch 4) |
| Microcontroller power, flash endurance and retention | §P4.7.3 | A chip datasheet |
| Pin-outs of octal types other than the 6V6/6L6 pattern | §P4.2.2 | A tube manual |
| Relay drop-out ratio range (35–65 %) | §P4.0 item 6 | A relay manual; measure your own |

---

## P4.13 Cross-references added in pass 4

* Wire gauges and winding: §P4.1; §4.4, §P3.6; Vol 4 Ch 1–2.
* Tube bases and identification: §P4.2; §5.5, §P2.10.
* Commissioning a line and protection: §P4.3; §2.5, §2.9, §2.10, §2.12, §P2.1, §P2.4; Vol 5 Ch 3 §6, §9.
* Telegraph batteries: §P4.4; §4.3, §4.11; Vol 5 Ch 3 §5; Vol 4 Ch 6 (acids and copper salts).
* Telephone coil and microphone: §P4.5; §P3.4, §P2.6; §5.8(e).
* Magnetos and coils: §P4.6; Vol 5 Ch 4 §2.3, §P3.4.3.
* Microcontrollers: §P4.7; §7.5, §P2.12, §P3.11; Vol 7 Ch 6.
* Relay machine tests and numerical work: §P4.8–§P4.9; §6.5, §7.7–§7.10, §P3.9.
* Fail-safe signalling: §P4.10; §P3.10, §P2.7.2.

---

## P4.14 Common mistakes added in pass 4

1. **Checking voltage drop but not fault current**: a line that "works" can fail to blow its fuse (§P4.3.1).
2. **Fitting a large fuse to a small generator or inverter** and trusting it to open on a short (§P4.3.3).
3. **Trusting a calculation over a measurement, or the other way**, when they disagree by a large factor (§P4.3.4).
4. **Testing a ground rod with a steady DC battery**, or with the voltage probe at 50 % of the distance (§P4.3.5).
5. **Using AWG numbers that do not match the metric diameter** (§P4.1).
6. **Wiring a 9-pin tube from a picture with the gap in the wrong place** (§P4.2).
7. **Treating a dark signal lamp as a red one** (§P4.10).
8. **Closed-circuit telegraph on primary cells for years** without counting the zinc (§P4.4.3).
9. **Shaking or moving a gravity cell** (§P4.4.4).
10. **Applying 5 V to a 3.3 V chip** (§P4.7.3).
11. **Running real work on the relay machine before T1–T3 pass** (§P4.9.5).
12. **Building a spark-gap transmitter** from an ignition coil (§P4.6.3).

---

## Revision pass 4 — log

**Date of pass:** this scheduled run (Rebuild Humanity 51/60, fourth visit; run date 2026-12-02). The main chapter and the pass-2 and pass-3 addenda were read in full; **nothing was cut or rewritten in them**. As before, the new and corrected material is held in this addendum so that the roughly 22,000-word main file is not re-typed (re-typing risks introducing new errors).

**Errors found and fixed (ten; §P4.0):** wrong AWG labels on the §4.4 coil table; the §P2.10 tube-base drawing (pin 9 and the heater pair in the wrong place relative to the gap); the earth-rod test geometry and supply; the "both signals go red on power failure" claim in the interlocking example (they go dark); the missing 0.22 mm row; the relay drop-out ratio; ambiguous BACK/SKZ definitions; flash-retention and Z3 figures confirmed against sources; the battery-size basis.

**Added:** a metric–AWG table (§P4.1); exact tube-base drawings and a low-voltage identification method (§P4.2); the fault-current check, the longest-protected-line tables, the measurement of loop impedance, the corrected earth-rod test and a twelve-test commissioning sheet for a village line (§P4.3); the gravity cell for the telegraph and the true cost of closed-circuit working (§P4.4); a telephone induction coil and carbon transmitter from scratch (§P4.5); magnetos and ignition coils for the electronics worker (§P4.6); microcontrollers and single-board computers as the "bridge computer", with an offline toolkit (§P4.7); the limits of the RTM-8 and what it is worth (§P4.8); three relay-machine test tapes and a fault-finding table (§P4.9); a fail-safe mechanical signal (§P4.10); apprenticeship additions (§P4.11).

**Checks run:** see §P4.12. All pass-1 to pass-3 numeric tables that could be recomputed were recomputed again; no further numeric errors were found beyond those listed.

**Still open (for Revision pass 5 and later):**
- **Build and measure** (nobody has yet): a wound coil against §P3.5/§4.12; a regenerative receiver (§5.6); a Royer converter (§P2.9.3); a copper-oxide disc (§P3.8); the pedal generator (§P2.3.1); a hand-wound relay's pull-in and drop-out (§4.4, §P3.7.2); the interlocking of §P3.10 on a bench; a **telephone coil and transmitter pair** (§P4.5); a **gravity cell** (§P4.4); the **loop-impedance test** on a real small generator (§P4.3.3–§P4.3.4).
- **Electrician or line-worker review** of §2.9–§2.12, §P2.1–§P2.2, §P3.1 and **§P4.3 (the new fault-current rules and the commissioning sheet)**.
- **Source checks:** a tube manual (pin-outs, heater data), a telephone-engineering text (§P3.4, §P4.5), a microcontroller datasheet, a fuse-curve reference.
- **Real drawings** (the diagrams are still text; the tube bases of §P4.2 are now exact in angle but still ASCII).
- **Possible new sections:** a **hand-built bell and ringer**; **reading a salvaged power-supply schematic**; **building a simple oscilloscope substitute** (a tuning-fork or mirror galvanometer); a **drum or card reader** for programs; **a ninth-relay carry design for the RTM-8** with a worked 16-bit program.
- **Merge** the four files and typeset once the 60 chapters stabilise (see `book/README-assembly.md`).

*Revision pass 4 complete. Next: Revision pass 5.*
