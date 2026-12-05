# Volume C04 Chapter 4: Induced currents: power lines, pipelines, rail, fences and telegraph wire

Volume C04 Chapter 4: Induced currents and long conductors. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. No procedure here has been field tested. Arithmetic was re-run in code (`manuscript/C04/calc/ch04_calc.py`, output `ch04_calc.out.txt`). **No source was read this run** (two page lookups were refused by the tool permission system); every outside fact is traced to earlier drafts or marked `[UNVERIFIED]`. Every ground-field value and every resistance below is an assumption chosen to show the method, not a measurement of a real storm.

## Purpose and when to use this chapter

This chapter explains **why a long piece of metal is the thing a solar storm reaches**, how that breaks the electric grid, and how to stay alive and uninjured near long metal runs while a storm is on.

- **Part 1 (sections 4 to 6): why length matters.** The rule, the arithmetic, a table and worked examples.
- **Part 2 (sections 7 to 9): the grid and your own wiring.** How the grid fails, why the outage can last hours or months, and what a house, a vehicle and a small solar system do and do not face.
- **Part 3 (sections 10 to 15): the long runs near you.** Keep-off and keep-clear rules for power lines, pipelines, rail, fences, stock and telegraph or telephone wire, including the lines a rebuilt community may own.
- **Part 4 (sections 16 to 18): signs, restart and the metal-box myth.** How to tell a line is carrying storm current, how to bring loads back, and why a metal box is not the answer here.

Use it **before a storm** (to change what you own and how you work), **during a storm** (sections 1, 10 to 13 only), and **after** (sections 16 and 17). If the lights are out or an alert has just come, do C04 ch 2 first. This chapter never asks you to work on high-voltage equipment.

## 1. Safety warnings first

> 1. **During a storm, keep off and keep clear of every long metal run:** high-voltage lines, pipelines, railway lines, long wire fences, and telegraph or telephone wire. Do not touch, lean on, lift, cut, join, bridge or step across them, and above all **do not open or bridge a gap in one.** The voltage across a gap in a long run can be hundreds of volts or more (section 5) `[UNVERIFIED by a utility source]`.
> 2. **A run is not safe because it looks dead.** A pipe, rail or fence has no lamp and no hum. A grid that has gone dark may still carry storm current, and when it returns it comes without notice (section 8).
> 3. **Assume any fallen or hanging power wire is live,** whether or not the lights are out. Stay at least 10 m (33 ft) back `[UNVERIFIED distance, same as C04 ch 2]`, keep others away, report it when you can. Never move it with a stick, rope, broom or pole.
> 4. **No high-voltage work, ever, by anyone who is not a trained line worker.** This means lines, poles with transformers on them, pad-mounted cabinets, substations, and large transformers. Nothing in this volume asks you to climb, open, energise, earth, test or repair any of them. They can hold a lethal charge when the grid is dead, and large transformers contain hot or hazardous oil (C04 ch 1 warning 11; A09 ch 1, ch 8).
> 5. **Masts, towers, roofs, hilltops and metal rigging:** stay down while the storm is on, and in any thunderstorm. A metal structure that stands tall and is tied to the ground is a long conductor of its own `[UNVERIFIED]`. Do not climb to fix an aerial, flag or lamp in a storm.
> 6. **Never "test" a wire with a hand, a screwdriver, a wet cloth or a tongue.** Not a telegraph wire, not a fence, not a cable. If the answer matters, take the safe measures in section 10 instead of looking for proof.
> 7. **Never connect household wiring, a generator or a battery to a long metal run** (a fence, a pipe, a rail, a line) to "borrow" earth or to run a signal. Section 14 gives the safe way to use a line of your own.
> 8. **A metal box will not protect the grid or your equipment from a solar storm** the way it can from a man-made pulse. Do not spend scarce time or money on one for this purpose (section 18).
> 9. **Children and animals.** Keep them off fence lines, rail lines and pipeline strips, and out of any field with an electric fence, for the whole storm and until the all-clear (section 16).
> 10. **When in doubt, do nothing and wait.** A storm is hours; a burn or a stopped heart is not undone. Nothing on a long metal run is so urgent that it cannot wait until the storm is over.

## 2. Triggers and warning signs

| Situation | Go to |
|---|---|
| An alert of G3 or more is posted (C04 ch 3), or a cloud is expected | Section 10 (the keep-off rules), then C04 ch 2 column A |
| A compass beyond its limit, aurora far from the poles, sparks or noise on a wire (C04 ch 3 sections 12, 13) | Sections 10 and 16; state RED |
| You must walk or work beside a pipeline, rail, fence or line today | Sections 10 to 13 |
| The lights have gone out and you do not know why | C04 ch 1 section on telling causes apart; C04 ch 2 column C |
| Power has come back | Section 17 |
| Someone says "put the gear in a metal box" | Section 18 |

## 3. Prerequisites and cross-references

- **C04 ch 1** (what a solar storm is; terms; the chain from storm to grid failure in plain words), **C04 ch 2** (the immediate action list; section 10 there is the short version of this chapter's keep-off rules; section 13 there is the short version of section 17 here), **C04 ch 3** (alerts, the compass and wire signs).
- **A07 ch 7** (current, voltage, resistance; induction). You need only: voltage pushes current through a resistance, and **current = voltage divided by resistance**.
- **A05 ch 9** (small electricity, wiring, lightning protection, electrical safety and shock response) and **A09 ch 8** (village electricity, line and pole work, grounding and protection) for the low-voltage systems a community can build itself. **A09 ch 9** (telegraph line, key, sounder, battery). **A06 (Vol 6) ch 5** (fences and enclosures, where the drafted plan places them) `[UNVERIFIED: chapter not re-read this run]`.
- **C03** for grid-loss autonomy and for the man-made pulse; this chapter does not repeat them.

## 4. The rule: length is what matters

**What happens.** A solar storm shakes the Earth's magnetic field. A changing magnetic field makes an electric push in the ground, the way a moving magnet near a coil of wire does (A07 ch 7). The push is very weak per metre. It is measured in **volts per kilometre (V/km)**.

**The rule of thumb.** The voltage that appears between two points of a long conductor is the push per kilometre times the length along the push:

> **V = E x L x cos(angle)**
> V in volts; E in volts per kilometre (the ground push); L in kilometres; the angle is between the conductor and the direction of the push (full effect when they line up, none when the conductor lies square across the push).

**Current** then follows from the usual rule, **I = V / R**, where R is the total resistance of the whole loop: the wire or pipe, the instruments or transformers in it, and the earth connections at the ends.

**Why this means "long", not "metal".** A short wire sees the same push per kilometre as a long one, but there is almost no length to multiply it by. A 30 m cord is 0.03 km long. A 200 km line is 6,700 times longer. The same storm that puts 0.6 V on the cord puts a thousand volts on the line (sections 5 and 6). **Material, thickness and colour do not matter much; length and having an earth connection at both ends do.**

**What "earth connection" means.** Many long conductors touch the ground at both ends or all along: a pipe buried in soil, a rail on sleepers, a fence on posts, a power line whose transformers are earthed at each end, an earth-return telegraph. The ground itself is the return path, so a loop exists without any second wire. A wire hung on insulators and joined to the ground at only one end has no loop and little current (section 12).

**Direction and place matter.** The push is not the same everywhere. It is larger where the ground rock is old, hard and a poor conductor, and larger near the auroral latitudes; it changes quickly and its direction changes (C04 ch 1 section on place; C04 ch 3 section 8). A line running east and west may be harder hit in one storm and a line running north and south in another. **Never assume your line is safe because it runs in the "wrong" direction.**

## 5. The arithmetic: table of voltages

All E values are **assumed** for illustration `[UNVERIFIED]`. Real storm values were not read in a source this run. The pattern, not the numbers, is what to take away.

**Table 1. Voltage along a line, V = E x L (angle zero, full effect)**

| Length | E = 1 V/km | E = 5 V/km | E = 10 V/km | E = 20 V/km |
|---|---|---|---|---|
| 30 m (a cord) | 0.03 V | 0.15 V | 0.3 V | 0.6 V |
| 100 m (house and yard wiring) | 0.1 V | 0.5 V | 1 V | 2 V |
| 1 km | 1 V | 5 V | 10 V | 20 V |
| 10 km | 10 V | 50 V | 100 V | 200 V |
| 100 km | 100 V | 500 V | 1,000 V | 2,000 V |
| 500 km | 500 V | 2,500 V | 5,000 V | 10,000 V |

**Reading the table.** About 50 V is the level above which a person is no longer in "extra-low voltage" territory (the standard defines extra-low as not above 50 V a.c. or 120 V ripple-free d.c., recorded in `registers/SOURCE-CACHE.md` from IEC electropedia on 2026-12-04, read by an earlier task) and the table says: **a run of about 10 km or more can reach that level on the assumed numbers; a run of 100 km or more can reach hundreds or thousands of volts.** Current through a person depends on the resistance of the body path, which varies hugely, so no safe voltage is given for a body in a storm. The rule in section 1 is **no contact with any long run.**

**Direction factor.** The table is for the line lying along the push. For other angles multiply by the cosine: 30 degrees gives 0.87, 60 degrees gives 0.5, 90 degrees gives 0. A line may be at 90 degrees to the push for a few minutes and along it the next hour.

## 6. Worked examples

### Example 1: a grounded power line 200 km long

1. Assume E = 5 V/km and the line, its transformers and the earth connections have a loop resistance R = 20 ohm `[UNVERIFIED, assumed]`.
2. V = 5 x 200 = **1,000 V**.
3. I = 1,000 / 20 = **50 A**, steady or slowly changing.
4. If R is 5 ohm: I = **200 A**. If E is 10 V/km and R is 20 ohm: I = **100 A**.

Why this breaks things: the current runs through the **windings of the line's transformers**, which are designed for current that reverses many times a second (50 or 60 cycles), not for a steady current. This is section 7.

### Example 2: a house, a yard and a vehicle

1. A 30 m extension cord at E = 20 V/km: V = 20 x 0.03 = **0.6 V**.
2. All the wiring in a house and yard, say 100 m end to end, at E = 20 V/km: **2 V**, and in practice less because the wiring is short loops, not a straight earthed run (section 9).
3. The 200 km line of example 1 sees 1,000 V at E = 5, a thousand times more. The same storm is a very different event for the two.

### Example 3: an earth-return telegraph line of your own

Suppose a community rebuilds a telegraph (A09 ch 9) between two villages 100 km apart on a single iron wire with the ground as the return, an instrument and a battery at each end.

1. Iron resistivity is about 1.0 x 10^-7 ohm m `[UNVERIFIED, textbook value not re-read]`. A 4 mm iron wire (cross-section about 12.6 mm^2) has about **8 ohm per km** (3 mm: 14 ohm/km; 5 mm: 5 ohm/km). Over 100 km: about **800 ohm**.
2. Add two instruments at 100 ohm each and two earth plates at 20 ohm each, all assumed: total R is about **1,040 ohm**.
3. At E = 1 V/km, V = 100 V and I is about **0.1 A (100 mA)**. At E = 5 V/km: 500 V and about **0.48 A**. At E = 10 V/km: 1,000 V and about **0.97 A**.
4. A sounder works on a current of the order of tens of milliamperes (assumed 20 to 60 mA, `[UNVERIFIED]`). At E = 5 V/km the storm current is about **12 times** the working current: the sounder is stuck down or chatters, the wire is hot to the touch at joints, an operator at the key can be shocked, and the instrument can be burnt out. Section 14 gives the protection.

### Example 4: a long wire fence

1. A boundary fence 5 km long, wire on posts, earthed or touching damp ground at its ends, in a push of E = 10 V/km along it: V = **50 V** end to end.
2. If the wire is cut or the gate is open, **that voltage appears across the gap.** Two hands on the two ends, or one hand on one end and a foot on the ground, is the path. At 50 V the result is a bad shock; on a 20 km fence, 200 V.
3. A short fence (500 m) at the same E: about **5 V**, not usually dangerous in itself. A *series of short, separately earthed* panels never builds up the full voltage (section 12).

**Limits of these examples.** The E values are not measurements. Real E varies with ground, place, and minute. The resistances are guessed. Pipelines and rails have their own, different electrical properties (coatings, joints, bonding) which this chapter does not model `[UNVERIFIED]`. Use the table for "how much worse is a long run than a short one", not to predict a voltage.

## 7. How the grid fails

A plain-words summary; the least checked part of the chapter `[UNVERIFIED beyond this outline; no power-systems source read this run]`.

1. A long high-voltage line is earthed at both ends through transformers. The storm's push drives a slow, steady current up from the earth at one end, along the line and down at the other (example 1).
2. A power transformer expects current that reverses 50 or 60 times a second. A steady current saturates the iron on part of each cycle: the transformer draws large, distorted current, overheats, hums, and distorts the voltage on the whole grid.
3. Protective switches disconnect lines and transformers. When enough drop at once the rest cannot carry the load and a region can collapse within minutes.
4. The grid is then restarted from the bottom, a few stations at a time, loads added in steps.
5. **Reference point.** On 13 March 1989 the Québec grid collapsed and stayed down more than nine hours, with five lines tripped and about 9,450 MW of generation lost (from the Hydro-Québec and Bureau of Meteorology pages quoted in draft D1; not re-read `[UNVERIFIED this run]`). The energy not supplied was at most 9,450 MW x 9 h = **85,050 MWh (85 GWh)** if load were steady, which it was not. A reference, not a forecast.
6. A **damaged**, not just switched-off, large transformer cannot be repaired by a village. It is heavy and built to order; replacement may take **months to years** `[UNVERIFIED: no figure looked up]`. That is the difference between hours and months.

**For the household:** the outage is regional, may come in waves over hours or days `[UNVERIFIED]`, and may last hours, days to weeks, or months. Plan 3, 14 and 90 days of water, food, medicines and heat (C04 ch 1 tiers; C04 ch 8; C03).

## 8. Why a "dead" line is not a safe line

A line can be reclosed or energised in steps without notice. A line switched off at both ends is still a long conductor and the storm can still put voltage on it. A hanging wire may be live or earthed and you cannot tell by looking; there is no safe test. Large transformers and cable can hold charge (A09 ch 1, ch 8). **Treat every utility wire, cable, pole box and cabinet as live until a qualified worker with the right instrument says otherwise.**

## 9. What your own wiring does and does not face

| Item | Faces the storm directly? | What actually threatens it | What to do |
|---|---|---|---|
| House wiring inside the walls, cords, lamps | **No.** Short runs: well under a few volts (example 2) | The **supply** from the grid during a collapse or restart: surges, low or high voltage, flicker | Unplug sensitive items before an alert of G4 or more (C04 ch 2); one load at a time on return (section 17) |
| Appliances, phones, laptops, small radios **not plugged in** | **No** | Nothing from the storm. A metal box makes no difference (section 18) | Keep one battery radio, spare batteries and a torch on hand (C04 ch 2) |
| A **service connection**: the line from the pole or the cabinet to your meter | **Yes, indirectly.** It is the end of a long run | Fault current and voltage surges when the grid collapses or restarts | Switch off the main switch and the large appliances at the storm's start if you can reach the board safely and dry; do not touch the meter or the wires outside |
| Long **outdoor** cable runs: yard lights, an outbuilding supply, a gate motor, a long extension to a pump 300 m away | **Partly.** Length and an earth at each end raise the push | A voltage between the two ends of the run | Disconnect the far end where practical; keep off during the storm; keep the cable short (section 15) |
| **Antenna wire and masts** | **Yes if long, tall or earthed** | Same as a long conductor, and lightning | Disconnect the lead and drop the antenna to earth outside during a storm; do not climb (warning 5; C04 ch 5) |
| **Small solar and battery systems** | **No**, if the cables are short | A grid tie, a long cable run, an earthed metal frame on a long roof | Section 15 |

**The danger to a household comes down the supply wire, not out of the sky.**

## 10. Keep-off and keep-clear rules for anyone near long metal runs during a storm

These are the writer's own rules, drawn from the principle that a long earthed conductor can carry a voltage; none was taken from a worker-safety standard `[UNVERIFIED]`. **A qualified worker's instruction, a utility's or pipeline company's rule, and the law of the place all come before this chapter.**

1. **Keep off.** No touching, climbing, leaning on, sitting on or tying to the run, and no touching a vehicle or tool that is also touching it.
2. **Keep clear.** Stay at least **3 m (10 ft)** from any pipeline, rail, fence or line you do not need to touch, and **10 m (33 ft)** from any fallen or hanging power wire `[UNVERIFIED distances: the 3 m is the writer's choice]`.
3. **Do not make or break a path.** Do not bridge a gap (hand, tool, wire, wet rope) and do not open one.

**What counts as a gap:** a cut fence wire, an open gate on a metal fence line, a missing rail joint, a broken telegraph wire, a flange being unbolted, a pipe being cut or lifted, an insulated joint. **Across any of these the full end-to-end voltage of the run can appear** (examples 3 and 4).

| When | You may | You do not |
|---|---|---|
| Before the alert | Walk your runs, mark gaps, fit labelled disconnect points on runs you own (section 15), mend breaks, teach the three rules | Leave a job half done at the start of an alert |
| Alert posted | Shut gates, close and mark gaps, switch off energisers, disconnect line instruments (section 14), tell neighbours | Start a repair that cannot be stopped in minutes |
| Storm on | Stay 3 m off; watch from a distance; log signs (section 16) | Touch, cross, cut, repair, test or walk along a run |
| After the all-clear (section 16) | Inspect from a distance, then repair from the safe side, one person working, one watching | Hurry, work alone, work in the dark or rain |

**Not in a storm either.** A long run beside a high-voltage line can pick up voltage by ordinary induction `[UNVERIFIED]`. Trained workers use clamps, earthing mats and gloves that this chapter does not teach. **If you are not trained, do not cut, open or repair such a run, storm or no storm.** Cross a pipeline strip, rail line or long fence only at a stile, gate or crossing already in use; step over a rail, never along it.

## 11. Power lines, fallen wires and vehicles

- Keep 10 m (33 ft) back from any fallen, hanging or tree-borne wire; stop others walking or driving into the place. Do not park under a line during an alert or drive over a fallen wire.
- **Wire on a vehicle you are in:** stay in, touch no metal inside, wave or call for help. If the vehicle is on fire, jump clear with both feet together and **shuffle away in small steps, never walk or run**, because the ground near a contact carries voltage in a ring `[UNVERIFIED: standard advice, not read this run; same as C04 ch 2 section 10]`.
- Keep away from pole transformers, cabinets and substations; never enter a substation yard (A09 ch 1, ch 8).

## 12. Fences and stock

**Electric fences.** An energiser pulses a wire with a short high voltage to give animals a sharp shock. At the first alert:

1. **Switch off the energiser.** A pulse on top of storm current is worse than either.
2. **Disconnect its lead** from the fence and earth stake only if you can do it dry, on dry ground; otherwise leave it and touch nothing.
3. **Open gates before the storm, not during it.** A gate handle on a long fence is a gap. A fence that makes an animal jump with the energiser off **is carrying storm current.**
4. **Do not repair a break** until the all-clear plus the wait in section 16.

**Why length is the hazard.** A 5 km fence at 10 V/km is about 50 V end to end (example 4). **Break a long fence into short, separately earthed sections** joined by removable links (ten 500 m sections never build more than about 5 V each at 10 V/km) and open the links at an alert. A fence of fibre, rope or poles with no continuous metal wire has no problem `[UNVERIFIED: design principle, not checked against a fencing standard]`.

**Stock.** Before the alert, move stock to a short-run enclosure (yard, barn, small paddock). Do not chase stock along a fence line or through a break in the storm unless they face fire or flood. Metal water pipes from a long main can be a gap path; check only after the all-clear. **If a person or animal is shocked and still in contact, do not touch them.** Switch off the energiser if safe, or push them clear with a dry wooden pole or dry rope, standing on dry ground, then give first aid (A01 ch 1; A03 ch 1).

## 13. Pipelines, rail and long runs you do not own

- **Pipelines.** Storm current enters and leaves where the coating is poor or at a break or valve; people may be shocked at valves, vents, flanges, test points and meter stations. Stay 3 m from every above-ground fitting in an alert and storm; do not shelter against a pipe; do not open or shut a valve. A spark at a break can ignite gas or oil `[UNVERIFIED]`: leave a damaged pipeline to the operator, keep everyone back and upwind. Any smell of gas: no flame, no switch, move away.
- **Railways.** Rails can carry voltage across a joint, switch, level crossing or gap, even where no trains run. Keep off the track, do not walk along it, keep off signal boxes.
- **Metal bridges, long gutters, water and gas mains** are long conductors too. You cannot avoid living near them; you can avoid **cutting, unscrewing or opening** one in a storm.
- **Bonding jumpers.** A trained, equipped worker can bond a gap before opening it. An untrained person must not try.

## 14. Telegraph and telephone lines a rebuilt community may own

A telegraph (A09 ch 9) is a very long single wire with an earth at each end: exactly what a storm reaches (example 3). In 1859 telegraph instruments sparked and operators were shocked by auroral current, and some lines worked with the batteries disconnected `[UNVERIFIED: general knowledge of the Carrington storm; no page read this run]`.

**In design.**
1. Fit a labelled **disconnect switch** at each end between line and instrument, and a switch to **earth the line** through short, thick, marked wire.
2. Fit a **spark gap** (two metal points a small distance apart, line on one, earth on the other) and a **fuse** in the instrument branch `[UNVERIFIED: see A09 ch 8, ch 9]`.
3. For a new line of 10 km or more, prefer a **two-wire circuit** run close together to a single earth-return wire: the same push acts on both wires and mostly cancels `[UNVERIFIED principle]`.
4. Split a long line into sections of about 10 km with a relay at each junction if you can afford it.

**At the alert and in the storm.** Send what you must early. Then **open the line at the instrument end and earth it, or leave it open at both ends**; decide once, write it on a card at each station, and follow the card. If you do not know, open the line and keep your hands off it. Do not touch wire, key, sounder or battery. If the sounder clicks with the battery off, the line carries storm current: log the hour and do not read it as a message (C04 ch 3 section 13). Use runners, riders or line-of-sight signals (C04 ch 5).

**After.** Wait (section 16), look from a distance for burnt joints and black insulators, then reconnect one end at a time with a person at the other end.

## 15. Small solar and battery systems, and short village grids

A small system on short cable is not reached by the storm itself (section 9). When you build or grow one:

1. **Keep cables short and paired.** Run positive and negative together, twisted or bundled, so they enclose no area.
2. **No long earthed runs.** A panel array more than about 100 m from the battery, or a roof frame joined to a long earthed fence or pipe, is a long conductor: break it with an isolating link.
3. **Fit an isolating switch in each long run** and a fuse in each positive lead, reachable from dry ground.
4. **Do not tie a small system to the grid** without correct isolating gear (A05 ch 9, A09 ch 8). **A system that backfeeds a dead grid can kill a line worker.** If you cannot be sure yours switches off, disconnect it from the house wiring.
5. **A village microgrid** with short runs between buildings and a master switch at the plant can split into islands and open every long line at an alert (A09 ch 8; C04 ch 10).
6. **Never use a fence, pipe or rail as a wire or earth,** even to save copper. Use a small separate earth plate per system with short thick leads (A05 ch 9).

## 16. Signs that a line is carrying storm current, and the all-clear

### 16.1 Signs (look and listen from a distance)

| Sign | What it may mean |
|---|---|
| A telegraph sounder that clicks or sticks with the battery off, or an operator who feels a tingle | The line is carrying storm current. Disconnect and stay clear |
| Sparks, crackling or a faint glow at a joint, insulator or a fence wire in the dark | Current across a gap `[UNVERIFIED]` |
| A fence that makes an animal jump with the energiser off | The fence is carrying storm current |
| A hum or a buzz from the grid transformer on your pole, or a smell of hot oil | The grid is overloaded; keep clear and expect the lights to go |
| Lights that **dim, brighten, flicker or hum** before they fail | The supply voltage is unsteady: switch off loads and unplug sensitive items |
| A compass beyond its limit, aurora far from the poles (C04 ch 3) | An active storm: all the rules apply |

None of these proves a storm; their absence proves nothing. **Do not test a line by touching it.**

### 16.2 The all-clear

A storm has no light that turns off. Use two readings together: (1) the official all-clear if you have one, or (2) your own watch in state GREEN again (C04 ch 3 section 14) **and** the compass back inside its limit for a full day. Then **wait a further 24 hours** before work on any long run `[UNVERIFIED: the 24-hour wait is the writer's choice; storms can come in waves, C04 ch 2]`. Then inspect from a distance first.

## 17. Bringing loads back one at a time

The short version is C04 ch 2 section 13. The grid does not come back all at once and may fail again.

1. **Wait 15 minutes** after the lamp you left on lights `[UNVERIFIED: writer's figure]`. Watch it for flicker.
2. **Check the main switch is off and any generator is disconnected** from the house wiring.
3. **Switch the main on** only when the lamp has been steady. Burning smell, buzzing board or wild flicker: switch off and call a qualified person.
4. **One load at a time, about 5 minutes apart,** most needed first: fridge and freezer; water pump; heating controls; a few lights; phone, router and radio chargers; cooker; washing machine and other motors; **last** electric heaters, water heater, kettle (eight loads, about 40 minutes).
5. If a load dims the lamp or the board hums, switch it off and wait.
6. Check cold food against C04 ch 2 section 9. Keep water, fuel and a stove ready for a day in case it fails again. Log the hour; if it fails, return to C04 ch 2 column C.

**Why.** A just-restarted grid is weak; motors draw several times running current at start and heaters are heavy. Everyone switching on at once can trip it again. A community agrees an order (C04 ch 10, C13).

**For a community-owned system:** plant first, then the short lines one at a time, **longest line last,** with a person at each end and a way to talk (A09 ch 8). Do not energise a line until its far end has been checked from a distance.

## 18. Why a metal box is not the answer here

Many people have heard that a metal box, a **Faraday cage** (a closed metal shell that blocks electric fields) protects electronics from "a big electromagnetic event". It does for a **man-made pulse**, which is a short, fast burst that reaches short wires and small circuits (C03). A solar storm is different:

- The storm's push is **slow** (it changes over minutes and hours) and **small per metre**. It does not damage small unplugged equipment: a phone, a radio, a watch on a shelf is not at risk from the storm itself.
- What the storm harms is **long conductors that are connected to the grid.** A box in your cupboard does not change what is happening on the line 200 km away, nor the supply coming down it.
- A box therefore **protects nothing that was not already safe** and gives a false sense of security. It may also hold things you need to reach in an emergency.

**What to do instead:** unplug sensitive equipment from the mains and from long antenna and cable runs (C04 ch 2); keep your battery radio and charged items as they are, on a shelf; **shield the system from the grid, not from the sky.** If you want to protect spares against a man-made pulse, that is C03.

## 19. What NOT to do, and the quick-reference card

**What NOT to do:** touch, test, lean on, climb, cut, join or bridge any long metal run in a storm; treat a dark line as dead; work alone on any run; climb a mast, pole or roof in a storm; put a battery, generator or house circuit on a fence, pipe or rail; repair a fence or chase stock along one in the storm; drive over or walk near a fallen wire; switch everything on when the lights return; rely on a metal box; attempt any high-voltage, transformer or substation work.

**Quick-reference card (print and keep with the radio)**

**LONG METAL RUNS IN A STORM**

1. **Keep OFF** pipes, rails, fences, lines, telegraph wire. **Keep CLEAR**: 3 m from runs, 10 m from a fallen wire.
2. **Never open or bridge a gap** in a long run.
3. **A dead line is not safe.** No test by touch.
4. **No high-voltage work.** No masts, roofs or poles in a storm.
5. **Alert: switch off the fence energiser; open the links; open gates BEFORE; disconnect telegraph and earth it per card.**
6. **House wiring is too short to be reached.** The danger is the supply, not the sky.
7. **Unplug sensitive items at an alert. A metal box does nothing.**
8. **After: wait. All-clear plus 24 hours before work on a run.**
9. **Power back: 15 minutes, then one load at a time, about 5 minutes apart, heaters last.**
10. **Fallen wire on a car: stay in. Fire: jump clear, feet together, shuffle.**

| Length | 1 V/km | 5 V/km | 10 V/km | 20 V/km |
|---|---|---|---|---|
| 100 m | 0.1 V | 0.5 V | 1 V | 2 V |
| 1 km | 1 V | 5 V | 10 V | 20 V |
| 10 km | 10 V | 50 V | 100 V | 200 V |
| 100 km | 100 V | 500 V | 1,000 V | 2,000 V |

(Values are assumptions for illustration; V = E x L.)

## 20. Cross-references

C04 ch 1 (basics, tiers, place); ch 2 (sections 9, 10, 13); ch 3 (alerts, signs, states); ch 5 (radio, masts, other messaging); ch 8 (long outage); ch 10 (restart order, village power and telegraph design); C03 (grid loss, man-made pulse, grid recovery); C13; A01 ch 1 and ch 6; A02 (Vol 2); A03 ch 1 and ch 11; A05 ch 9; A06 (Vol 6) ch 5; A07 ch 7; A09 ch 1, ch 8, ch 9.

## 21. Figure list

1. **C04-04-1. Length makes voltage.** Top: a house with a 30 m cord, "30 m: 0.6 V". Bottom: a 200 km line between two earthed transformers, current arrow up from the ground at one end and down at the other, "200 km: 1,000 V, 50 A". A "push, V/km" arrow along the ground in both.
2. **C04-04-2. The loop.** A single wire on poles, earth plates at each end, instruments and battery, the ground as return, a current arrow looping through it.
3. **C04-04-3. A gap is dangerous.** A long fence with a cut, a hand reaching across, "50 V" across the cut, a cross over the hand.
4. **C04-04-4. Sectional fence.** A 5 km fence in ten sections with removable links and an earth stake each: "open the links at an alert".
5. **C04-04-5. Keep-off card.** Pictograms of pipeline, rail, fence, line and telegraph wire each with a "3 m" ring; a fallen wire with a "10 m" ring.
6. **C04-04-6. Telegraph station card.** Instrument, key, battery, switch to line, switch to earth, spark gap, fuse; "open, earth, hands off".
7. **C04-04-7. Restart order.** Eight icons with a clock showing 5 minutes between each.

## 22. Sources

**Read this run:** none. Two attempts to fetch web pages (a general encyclopaedia page on geomagnetically induced current, and one on the 1859 storm) were refused by the tool permission system; no lookup was made and nothing was added to `registers/SOURCE-CACHE.md`.

**Taken from earlier drafts and registers, not re-read:** draft D1 (`development/C04/C04-ch1-20261204T030000Z-...md`) sections 8, 10, 12, 15 and 20, for the formula V = E x L and I = V / R, Table 1 (recalculated here in `ch04_calc.py`), examples 1 and 2, the 1989 Québec reference points (9,450 MW, more than nine hours; D1 attributes them to the Hydro-Québec and Australian Bureau of Meteorology pages) and the three planning tiers; draft D2 section 20 for the masts and rigging caution; `registers/SOURCE-CACHE.md` for the IEC electropedia definition of extra-low voltage (50 V a.c., 120 V ripple-free d.c.; read by task X18 on 2026-12-04) and the Environment Canada lightning advice (stay away from tall objects, poles, wires and fences; read by X18). **The keep-off rules, distances, the sectional fence, the telegraph protections, the restart order, the 24-hour wait and the 15-minute wait are the writer's own, untested, and have not been compared with a utility, pipeline, rail, fencing or telegraph standard.**

## 23. Verification notes

**Safety-critical items first (all `[UNVERIFIED]`: no source read this run).**

| Item | Status |
|---|---|
| No contact with, and no gap-making in, long metal runs in a storm | Follows from V = E x L and standard electrical safety; no worker-safety source read |
| 3 m keep-clear; 10 m from a fallen wire | 3 m is the writer's choice; 10 m is common advice; neither checked |
| Jump clear, feet together, shuffle | Standard advice, not read |
| Fence energiser off; open links; sectional fence | Writer's design principle; no fencing standard read |
| Telegraph protections (disconnect, earth, spark gap, fuse, two-wire circuit) | General principles; detail depends on the circuit; trained review needed |
| Grid-tied system must not backfeed | Standard principle (A05 ch 9), not re-checked |
| 15 minutes, 5 minutes apart, eight loads; 24-hour wait; longest line last | Writer's figures |
| Do not touch a shocked person; dry wooden pole | Standard first-aid advice, not read |

**Other `[UNVERIFIED]` items.** All E values and resistances (assumed); iron resistivity; sounder working current (20 to 60 mA); transformer saturation and replacement times; the 1989 figures; the 1859 telegraph effects; pipeline and rail behaviour (section 13); frozen ground raising the push; two-wire cancellation; storms in waves; A02 and A06 chapter references from the draft plan.

**Done.** Table 1, the examples (4 mm iron wire 7.96 ohm/km, telegraph currents 0.1, 0.48 and 0.97 A), the direction factor, the 1989 bound (85.05 GWh) and the restart timing were re-run in `manuscript/C04/calc/ch04_calc.py` (output `ch04_calc.out.txt`). **Not done:** reading any source; field tests; review by a line worker, pipeline or rail operator or telegraph engineer. Review by a qualified power or pipeline worker before print.

