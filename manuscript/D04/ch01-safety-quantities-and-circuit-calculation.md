# D04 Chapter 1: Electrical safety, quantities and circuit calculation

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-04 by task W15. Not reviewed by an electrician, an electrical engineer or a clinician. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run; see section 23. Every worked number in sections 4 and 9 to 16 was computed by `manuscript/D04/calc/ch01_circuit_calc.py` (output beside it).

How other volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed manuscript plans. A04, A06 and A08 are cited by volume only, because their manuscript plans did not exist when this was written. Later chapters of this volume are cited as "ch 2", "ch 3" and so on.

Region: the source text was written for central Alberta (about 53° N). Almost nothing in this chapter depends on place. The two things that do are marked: the supply voltages and frequency found in salvaged equipment (section 12), and wet, snow-melt and frozen-ground conditions (section 4).

## Purpose and when to use this chapter

Read this chapter before any other chapter of D04 and before you touch any circuit that is not a single dry cell and a lamp. It does three jobs.

1. It says **what electricity does to a body and to a building**, in numbers, so that the rules make sense (sections 4 and 5).
2. It gives the **procedures that keep people alive**: rescue from shock, resuscitation, electrical fire, downed lines, and isolation with lock, tag and proving dead (sections 6 and 7). These are complete here. You do not need another book open to use them.
3. It gives the **arithmetic used in every later chapter**: volts, amps, ohms, watts and watt-hours; series and parallel circuits; Kirchhoff's rules; direct and alternating current; frequency, phase and power factor (sections 8 to 16).

A05 ch 9 has the household version of the safety rules and A09 ch 8 the village version. This chapter is the full version for the person the community has chosen as its electrician. Where the three differ, use this one and tell the editor.

If someone is being shocked now, go to section 6.1. If something electrical is burning now, go to section 6.4.

## 1. Do this first: the electrician's card

Copy this card. Pin one copy at every switchboard, battery room and generator.

```
ELECTRICIAN'S CARD                      place ________  date ______
 1  SOMEONE IS BEING SHOCKED: do not touch them. Switch off.
    Cannot switch off: dry wood, dry rope or dry cloth, stand on
    something dry, move the wire or the person. High-voltage line:
    stay 10 m back. Then check breathing. Not breathing: press the
    chest, 30 pushes and 2 breaths, and do not stop.
 2  FIRE: power off first. Then sand, soil or a blanket.
    No water on anything that may still be live.
 3  BEFORE ANY WORK:  SWITCH OFF - LOCK - TAG - PROVE DEAD - EARTH
    Prove the tester on a live source, test, prove the tester again.
 4  One hand. Dry hands, dry boots, dry floor. No rings, no watch.
 5  A second person who knows where the switch is: always above
    50 V a.c. or 120 V d.c., and always at a battery bank.
 6  Every wire leaving a battery has a fuse. Never bridge a fuse.
 7  Capacitors hold charge. Discharge, then measure.
 8  Batteries: eye cover, air moving, no flame, no spark, water
    for washing within reach.
 9  WHERE IS THE MAIN SWITCH?  ___________________________________
10  WHO HOLDS THE KEYS?  ____________   SECOND PERSON  ____________
```

**If you do only three things:** find and label the switch that makes each circuit dead (line 9); never work on anything you have not proved dead with a tester you have just proved alive (line 3); and never work alone on a battery bank or above the voltage line (line 5).

## 2. Safety warnings (read twice)

1. **Current through the chest kills.** A tenth of an ampere, a current too small to light a torch bulb brightly, is enough to stop breathing, and with time the heart (section 4). Voltage is only the push; what matters is the current that gets through you, where it passes and for how long.
2. **Low voltage is not proof of safety.** 50 V a.c. and 120 V d.c. are the lines this volume uses above which a trained person, a second checker and proven isolation are required. Below them, wet skin, a cut, standing in water or lying on wet ground can still pass a dangerous current, and a battery of any voltage can burn, blind and start fires.
3. **A circuit is live until you have proved it dead yourself**, with a tester you checked on a known live source just before and just after. A switch that looks open, a lamp that is dark and a colleague's word are not proof.
4. **A line can be made live from the far end.** A generator, inverter, solar panel or battery connected anywhere on a line feeds the whole line (back-feed). Isolate every source, lock it and earth the line before anyone works on it (section 7).
5. **Batteries deliver hundreds or thousands of amperes into a short circuit** (section 10.4). A spanner across the terminals melts and throws molten metal. Rings and watch straps weld to terminals and burn to the bone. Charging batteries give off hydrogen, which explodes at a spark.
6. **Capacitors and long cables stay charged after switching off**, for seconds or for days. Discharge them through a resistor and then measure (sections 7.6 and 15).
7. **Never bridge, uprate or wedge a fuse or breaker.** A fuse that keeps blowing is reporting a fault. Find the fault.
8. **Solar panels are live whenever light falls on them.** Cover them or disconnect them at the panel before working on their wiring.
9. **Never approach a person or a vehicle touching a fallen high-voltage line.** You cannot help them until the line is dead, and the ground around it can kill you (section 6.5).
10. **Do not open** oil-filled utility transformers and old bulky capacitors (they may hold poisonous PCB oil), microwave-oven high-voltage sections or picture tubes. A09 ch 1 lists what not to salvage.
11. **Water and electricity:** no water on a live fire; no electrical work in rain, snow-melt or on wet ground; no mains-voltage tool used by someone standing on damp earth unless the circuit has been designed for it (ch 8).
12. **This chapter does not qualify anyone for work above 50 V a.c. or 120 V d.c.** It tells you how such work is made safe so that you can refuse unsafe work. The first jobs above the line are done beside a person who has done them before, wherever one can be found.
13. **Electricity is never to be used to harm a person or an animal.** Nothing in this volume supports that use.

## 3. Prerequisites and cross-references

You need: the arithmetic and simple algebra of A07 ch 2; square roots, and the sine, cosine and tangent of A07 ch 3 for sections 13 and 14 only; the units of A07 ch 4; and the first-aid basics of A01 ch 7. The principles behind this chapter (what charge, current and fields are) are in A07 ch 7. This chapter gives working rules, not the physics.

Used by: every later chapter of D04. Ch 2 sizes wires and fuses with sections 9 and 10. Ch 3 builds the instruments section 7 relies on. Ch 4 uses section 10.4. Ch 5 to 8 use sections 12 to 14.

Other volumes: A01 ch 7 and ch 8 (first aid, burns, longer care); A03 ch 2 (wound and burn dressing); A05 ch 9 (household electricity); A09 ch 8 (village microgrid and its operating routine); A08 (who may switch, isolate and connect: the community's rules); C03 and C04 (grid disruption and solar storms).

## 4. What electricity does to a body

### 4.1 Four kinds of injury

| Injury | What happens | Where it comes from |
|---|---|---|
| Shock | Current through the body locks muscles so the person cannot let go, stops breathing, and throws the heart into a useless quiver (fibrillation). | Any a.c. supply; d.c. above the line; charged capacitors; lower voltages when wet |
| Burn | Current heats the flesh it passes through. The skin wound can be small and the damage underneath deep. | Shock at any voltage; severe at high voltage |
| Arc burn and flash | A short circuit makes an arc hotter than a forge. It burns skin, sets clothes alight, throws molten metal and can blind. No current need pass through the body. | Batteries, heavy cables, switchboards |
| Thrown or fallen | The muscle jerk from a small shock throws a person off a ladder, pole or roof, or into a machine. | Any shock, however small, at height |

### 4.2 Current and its effect

The table is for current passing through the body from a supply below about 600 V. It was read on 2026-12-04 from a safety manual for the electrical trades dated January 2002 (section 23, source S1).

| Current through the body | Effect |
|---|---|
| 1 mA | A faint tingle |
| 5 mA | Slight shock; disturbing, not painful; most people can let go |
| 6 to 25 mA (women), 9 to 30 mA (men) | Painful; muscle control is lost; this is where "cannot let go" begins |
| 50 to 150 mA | Extremely painful; breathing stops; severe muscle contraction |
| 1,000 to 4,300 mA (1 to 4.3 A) | The heart goes into fibrillation |
| 10,000 mA (10 A) | The heart stops; severe burns |

(1 mA is one thousandth of an ampere.) Read the table with three cautions.

- **Time matters.** The same source says 100 mA for 3 seconds is as dangerous as 900 mA for 0.03 second. A person who cannot let go is being hurt more every second. This is why the rescue in section 6.1 starts with cutting the power.
- **The rows are not safe steps.** The heart can be stopped by currents in the "breathing stops" row if they last. Treat anything above the let-go row as able to kill.
- **The path matters.** Hand to hand and hand to foot both cross the chest. That is the reason for the one-hand rule and the dry floor.

For comparison: the smallest ordinary household fuse or breaker opens at about 15 A. **A fuse protects the wire and the building. It does not protect a person**, who is killed by a hundredth of that current.

### 4.3 How much current flows: skin, water and voltage

The current is the voltage divided by the resistance of the path (Ohm's law, section 9). Most of the body's resistance is in dry skin. The same source gives 100,000 Ω or more for dry skin and as little as 1,000 Ω for wet skin. Computed from those two figures:

| Voltage | Dry skin (100,000 Ω) | Wet skin (1,000 Ω) | Reading from the table above |
|---|---|---|---|
| 12 V | 0.12 mA | 12 mA | Dry: nothing felt. Wet: painful, may not let go |
| 24 V | 0.24 mA | 24 mA | Wet: cannot let go |
| 48 V | 0.48 mA | 48 mA | Wet: at the edge of stopped breathing |
| 120 V | 1.2 mA | 120 mA | Dry: a tingle. Wet: breathing stops |
| 240 V | 2.4 mA | 240 mA | Wet: breathing stops; the heart is at risk |

These are illustrations, not predictions. Real skin lies anywhere between the two columns: sweat, rain, snow-melt, a cut, a blister, a firm grip on a large tool or a large area of contact all move a person toward the wet column, and at higher voltages the skin breaks down and stops protecting at all `[UNVERIFIED]`. The table shows why a person can touch 120 V with a dry fingertip and survive, and why the same person is killed by the same wire in a wet cellar. It also shows why 12 V and 24 V systems are the right place to learn: with dry hands they are forgiving of shock. They are not forgiving of short circuits (section 5).

### 4.4 The voltage bands used in this volume

| Band | Examples | Rule in D04 |
|---|---|---|
| Up to 50 V a.c. or 120 V d.c. ("below the line") | 12, 24 and 48 V battery systems; telegraph and bell circuits; bench work | The reader may work after this chapter. Dry conditions. Short-circuit rules of section 5 apply in full. In wet places, on a person lying down or in a tank, treat even 12 V with care. |
| Above the line, up to about 600 V | 120 and 240 V wiring, generators, inverters, series strings of solar panels, valve (tube) supplies | A person trained on the job, a second checker, proven isolation (section 7). No live work. |
| Above about 600 V | Village and utility lines, transformers on poles, ignition and fence coils, microwave and picture-tube supplies | Not covered as work. Recognise, keep clear, isolate at the source, leave to a trained crew. High voltage jumps a gap and tracks along damp wood and string. |

The 50 V a.c. and 120 V d.c. figures are the international extra-low-voltage limits (register entry V-007). The standard that gives them says lower limits may be needed where live parts can be touched, and d.c. counts as 120 V only when it is smooth (ripple no more than a tenth). A battery charger or a rectified alternator without smoothing is treated as a.c.

## 5. What electricity does to a building, and three hazards that are not shock

**Heat in wires.** Every wire turns some of the power it carries into heat: the current squared times the resistance (section 9). Too thin a wire, a loose screw or a corroded joint gets hot, chars its insulation and lights whatever it touches. Example from the script: a joint that has corroded to 0.05 Ω carrying 30 A turns 45 W into heat in a space the size of a thumbnail, as much as a small soldering iron; at 60 A it is 180 W. Overloaded and badly joined wiring is the most likely way for a salvaged system to hurt its owners. Ch 2 sizes the wire and the fuse.

**Short circuits and arcs.** When the two sides of a supply touch through nothing but metal, the current is limited only by the supply's own internal resistance (section 10.4). From a battery this is hundreds to thousands of amperes: the script gives 420 A for a tired 12 V battery and 2,100 A for a large healthy one. The metal at the touching point boils. The fuse, fitted as close to the battery as possible, is what ends it.

**Hydrogen.** Lead-acid batteries on charge split water into hydrogen and oxygen. Hydrogen is lighter than air, gathers under a ceiling or a lid, and burns explosively in air from about 4 parts in 100 upward `[UNVERIFIED]`. Battery spaces are vented at the highest point, and nothing that sparks (switch, relay, fuse, loose clip) is placed above or inside the battery box. Connect and disconnect at the far end of the lead, never at the terminal of a battery that has just been charging. Ch 4 has the design.

**Acid and lead.** Battery acid burns skin and blinds. Eye cover is worn for every battery job, and a bucket of clean water stands within reach before the first cap is opened. Acid on skin or in an eye: flood with clean water at once and keep flooding, for an eye at least 15 minutes `[UNVERIFIED]`, holding the lids open; then A01 ch 8. Lead and its dust are poison, most of all to children: no food at the bench, wash hands, and keep battery work out of living rooms.

**Stored charge.** A capacitor is a store. Section 15 gives the arithmetic. A 470 µF capacitor from a small power supply, charged to 340 V, holds 27 J and needs about 9 seconds through a 10,000 Ω resistor to fall below 50 V. With no resistor it can stay charged for days.

**Carbon monoxide.** Engine generators run outdoors only, away from doors and windows. A01 ch 6 has the signs and the rules.

## 6. Emergency response

### 6.1 Rescue from shock (household and generator voltages)

1. **Do not touch the person.** While they are in contact, they are live, and you become part of the circuit.
2. **Cut the power.** Open the switch, pull the plug, pull the fuse, stop the engine. Shout for the second person to do it if they are nearer. This is the fastest and safest rescue, and it is the reason line 9 of the card is filled in beforehand.
3. **If the power cannot be cut within a few seconds:** stand on something dry that does not conduct (dry boards, a dry rubber mat, a folded dry coat, a dry stack of paper). Using a **dry wooden pole, a dry rope looped round a limb, or dry rolled cloth**, push or pull the wire off the person or the person off the wire. Use one hand if you can. Never use anything metal, anything damp or green wood.
4. **Do not do step 3 for a high-voltage line** (anything on tall poles, anything from a transformer on a pole, any line you cannot identify). Stay 10 m back and get the source switched off (section 6.5).
5. **The person may fall** when the current stops. Guard against it if you can do so without touching them early.
6. Once they are clear, go to section 6.2.

### 6.2 After the rescue: breathing and the heart

This is the adult routine, as read on 2026-12-04 from a Red Cross instruction page (section 23, source S2). It needs no equipment. Practise it on a sack before you need it.

1. Check that you are safe: the wire is clear and dead.
2. Shout at the person, tap the shoulder, shout again. Look at the chest for breathing for **no more than 10 seconds**. Gasping now and then is not breathing.
3. **Responds or breathes:** go to section 6.3.
4. **No response and no breathing, or only gasping:** send someone for help and start at once. Lay the person on their back on a firm, flat surface. Kneel beside the chest.
5. Put the heel of one hand on the centre of the chest, the other hand on top. Shoulders directly over your hands, elbows locked.
6. **Push hard and fast: at least 5 cm (2 inches) deep, at 100 to 120 pushes a minute.** Let the chest come all the way back up after each push. Count 30 pushes aloud. Thirty pushes take 15 to 18 seconds.
7. **Give 2 breaths:** tilt the head back and lift the chin, pinch the nose, seal your mouth over theirs, and blow for about 1 second so that the chest rises. If the chest does not rise, tilt the head again and reseal before the second breath.
8. **Repeat 30 pushes and 2 breaths without stopping.** Do not pause for more than 10 seconds for anything. If you cannot or will not give breaths, give pushes only, without pausing: that is far better than nothing `[UNVERIFIED]`.
9. Change the person pushing about every 2 minutes if there are two of you, because tired pushes are too shallow `[UNVERIFIED]`.
10. If a working automatic defibrillator has been salvaged and is charged, switch it on and follow its spoken or printed steps as soon as it arrives.
11. **Keep going** until the person breathes or moves, a more skilled person takes over, or you are too exhausted to continue. A heart stopped by shock in a healthy person sometimes restarts after long effort `[UNVERIFIED]`. The decision to stop when there is no outside help is in A01 ch 7.

Children and babies need a gentler, shallower version (A01 ch 7 and A03 ch 8). For a child struck down beside a wire, do not delay: use this routine with one hand and less force rather than doing nothing `[UNVERIFIED]`.

### 6.3 Care after any shock

1. **Breathing but not responding:** roll onto the side, head tilted so the mouth drains, and watch the breathing without leaving.
2. **Look for two burns:** where the current went in and where it left (often a hand and a foot). Cool burns with clean cool water, cover loosely with clean cloth, do not burst blisters and put nothing greasy on them (A01 ch 8, A03 ch 2). The length of cooling usually taught is about 20 minutes `[UNVERIFIED]`.
3. **Look for injuries from the fall or the muscle jerk:** broken bones, a head injury, a dislocated shoulder.
4. **Watch for 24 hours** `[UNVERIFIED period]`, with someone in the same room at night: the heartbeat can become irregular and deep burns can swell hours later, even when the skin looks nearly normal.
5. **These need the most skilled carer the community has, at once:** any loss of consciousness; any high-voltage contact; chest pain, a racing or uneven pulse or breathlessness; a burn larger than the person's palm or any burn that is white, black or without feeling; dark urine; a pregnant woman; a shock to a child.
6. **Write it down** in the electrician's log: what was touched, the voltage, how long, and what failed. Every shock is a failure of a rule in this chapter, and the next person needs to know which.

### 6.4 Electrical fire

1. **Cut the power first:** battery disconnect, main switch, generator stop.
2. Small fire, power off: smother with dry sand or soil or a heavy blanket, or use a dry-powder or carbon dioxide extinguisher at the base of the flames.
3. **No water on anything that may still be live.** Once the power is proved off and what is burning is wood, cloth or insulation, water is right.
4. **Battery fire:** do not put your face over it. Smother with sand. If a case is bulging or hissing, get everyone out. The smoke is poisonous: stay upwind.
5. **Lithium packs** (laptop, tool, vehicle) that are swollen, hot or smoking: outdoors, on bare ground or in a metal pail of sand, away from buildings. Do not puncture, press or charge them.
6. If the fire is not out in about a minute, leave, close the door behind you and fight it as a building fire (A01 ch 5 and ch 6; A06).

### 6.5 Fallen and damaged lines

The rules below were read on 2026-12-04 from the Edmonton electricity utility's public page (section 23, source S3).

1. **Stay at least 10 m back**, about the length of a bus, and keep others back. A line can be live when it is not sparking or moving, and when the lights are out.
2. **Do not try to help a person who is near or touching the line** until the source has been switched off and proved dead.
3. **If you find yourself closer than 10 m:** keep both feet together and on the ground and **shuffle away without lifting your feet** until you are 10 m back. Touch nothing and nobody on the way. The ground near the line is at a different voltage every pace; a normal stride puts your two feet at two voltages and drives current up one leg and down the other.
4. **In a vehicle near or under a line:** do not drive over the line. If the vehicle is not caught in it, drive slowly away. If it is caught and nothing is burning, stay inside until the line is dead. If you must leave because of fire: jump clear with both feet together so that you never touch the vehicle and the ground at once, then shuffle away `[UNVERIFIED: the page read gives the stay-inside rule and the shuffle; the jump is general utility teaching not read this run]`.
5. In a community that runs its own line, the response is to open, lock and tag the source (section 7), prove the line dead and earth it, and only then approach.

## 7. Isolation: switch off, lock, tag, prove dead, earth

This is the procedure that makes work safe. It applies to every circuit above the line, to every line that leaves a building, and to every battery bank. Below the line on a bench, the short form is: disconnect the supply at the source, put the lead where it cannot spring back, and measure.

### 7.1 Materials and tools, with substitutions

| Item | Standard | Substitute, and how to make it |
|---|---|---|
| A switch or link that opens every live conductor and can be seen to be open | A fused isolator with a visible blade or a removable link | Pull the fuses and take them with you. Unbolt the battery lead and tie it back in a wooden cleat. A plug pulled from its socket and kept in sight. |
| Lock | A padlock with one key, kept by the person doing the work | A hasp made from two strips of sheet steel with matching holes, closed with any padlock, or with a wire seal the worker signs. A lockable wooden box over the switch. As a last resort, the removed fuses or link in the worker's pocket. |
| Tag | A card on string: DO NOT CLOSE, name, date, job | Thin wood or sheet metal scratched or painted. It must name a person. A tag with no name is ignored sooner or later. |
| Tester | A multimeter or voltage tester rated for the voltage (ch 3) | Below the line: a lamp of the system voltage on two insulated, fused leads. For twice the voltage, two equal lamps in series. A lamp does not show low voltages, so follow it with a meter where one exists. Ch 3 builds better testers. |
| Proving source | A battery or a socket known to be live | A small battery kept with the tester for this purpose only. |
| Earthing lead (lines only) | A thick, short copper cable with screw clamps, joined to an earth rod | Any copper conductor at least as thick as the line itself, bolted. Ch 8 gives sizes. |
| Discharge stick | A 10,000 Ω resistor rated 5 W or more, on a dry wooden or plastic handle, with an insulated lead and a clip (section 15 for the choice of resistor) | A row of smaller resistors in series making about the same value. For low-voltage banks of large capacitors, a lamp of the system voltage. |
| Dry standing place | A rubber mat | A dry board on dry bricks; dry planks. |

### 7.2 The procedure

1. **Say what you are going to do** to the operator of the supply and to the second person. Write the job in the log with the time.
2. **Find every source** that can feed the part you will work on: the generator, the battery, the inverter, the solar panels, a second line coming in from another building, a neighbour's generator on the same line. Draw them if there are more than one. The usual cause of death in this work is the source nobody remembered.
3. **Switch off the load first, then open the isolator** of each source. Opening an isolator under heavy current draws an arc.
4. **Lock each isolator open.** The person who will do the work keeps the key on their body. If several people work, each puts on their own lock.
5. **Tag each isolator:** DO NOT CLOSE, name, date, job.
6. **Prove the tester** on the proving source: it must show live.
7. **Test the circuit at the place of work:** between every pair of conductors, and from each conductor to earth. Every test must show dead.
8. **Prove the tester again** on the proving source. If it now fails to show live, the tests in step 7 mean nothing: get another tester and start again from step 6.
9. **Discharge** any capacitors and long cables (section 7.6), and test again.
10. **On a line** (anything on poles or buried between buildings): clamp the earthing lead to the earth rod first, then to each conductor, on both sides of the place of work if the line can be fed from both ends. Now a mistake at the source blows a fuse instead of killing the worker. Lines above about 600 V are earthed only by a trained crew.
11. **Work.** The second person stays in sight, does not start another job, and knows section 6.
12. **Clear up in this order:** tools and scrap out; count the people; remove the earthing leads from the conductors first and from the earth rod last; replace covers.
13. **The key holder alone removes their lock and tag**, tells the operator "clear", and the operator closes the isolator, then the load switches.
14. **Write the finish time** and anything found in the log.

### 7.3 Rules that go with it

- No one removes another person's lock. If the key holder has gone home, they are fetched. The community's rule for the case where they cannot be found (two named people together, after checking the work place in person) is written down in advance (A08).
- "Switched off at the far end by arrangement" is not isolation. Time agreements are how linesmen have died.
- A circuit proved dead and left unattended and unlocked is live again.
- Live testing (measuring a voltage on a working circuit) is sometimes needed. It is done with one hand, dry, standing on the mat, with probes whose metal tips are short, and with the second person present. Live *work*, changing a connection that is live, is never done above the line.

### 7.4 Working rules at the bench and the battery

1. One hand near anything that might be live. The other in a pocket or behind the back.
2. Dry hands, dry boots, dry floor, dry bench of wood.
3. Rings, watches, bracelets and neck chains off before any battery work.
4. Spanners for battery terminals are wrapped in tape or cloth-and-shellac up to the jaws, so that only the jaw is bare.
5. First connection made and last connection broken is the one away from the battery, through an open switch or a removed fuse.
6. Low voltage (a 12 V battery through a fuse) for all learning and testing wherever the job allows.
7. Eye cover when cutting wire, soldering, working at batteries and when first applying power to anything old.
8. Label every wire before disconnecting it. Write down what you test.

### 7.5 Children, animals and strangers

Battery rooms, generator sheds and switchboards are locked. Bare terminals are covered. The community's children are shown the card in section 1 and told what line 1 means.

### 7.6 Discharging stored charge

1. Isolate and prove dead as above.
2. Clip the discharge stick's lead to the frame or the negative side.
3. Holding the dry handle, touch the resistor's free end to each capacitor terminal in turn and hold it there. Count to 30 for small power-supply capacitors with a 10,000 Ω stick (section 15 shows why), longer for large ones.
4. Measure the voltage across each capacitor. It must read near zero and stay there. Some capacitors recover a part of their charge by themselves after a minute, so measure again `[UNVERIFIED]`.
5. For anything that will be handled, leave a wire link across the terminals while you work.
6. Never discharge with a screwdriver across the terminals. The arc pits the terminals, can burst the capacitor and throws metal.

## 8. Quantities and units

| Quantity | Symbol | Unit | Plain meaning | Water picture (a help, not the truth) |
|---|---|---|---|---|
| Voltage (potential difference, e.m.f.) | V or E | volt, V | The push between two points | Pressure difference between two points of a pipe |
| Current | I | ampere (amp), A | The flow past a point | Litres per second |
| Resistance | R | ohm, Ω | How hard the path makes it to flow | A narrow or long pipe |
| Power | P | watt, W | The rate of doing work or making heat | Pressure times flow |
| Energy | E or W | watt-hour, Wh; joule, J | Power times time | Water delivered at pressure |
| Charge | Q | ampere-hour, Ah; coulomb, C | Current times time | Litres |
| Frequency | f | hertz, Hz | Complete to-and-fro cycles each second | Strokes of a pump per second |
| Capacitance | C | farad, F | Charge stored per volt | The size of a tank |
| Inductance | L | henry, H | Opposition to a change of current | The inertia of water moving in a long pipe |

Conversions: 1 Wh = 3,600 J. 1 kWh = 1,000 Wh = 3,600,000 J. 1 Ah = 3,600 C. 1 horsepower is about 746 W `[UNVERIFIED]`.

Prefixes: mega (M) = 1,000,000 times; kilo (k) = 1,000 times; milli (m) = one thousandth; micro (µ) = one millionth; nano (n) = one thousand-millionth; pico (p) = one million-millionth. So 4.7 kΩ = 4,700 Ω; 20 mA = 0.020 A; 470 µF = 0.000470 F.

**Always convert to plain volts, amperes, ohms, watts, seconds, farads and henries before using a formula**, and convert back at the end. Most wrong answers in electrical arithmetic are a prefix left in.

Two more words. A **circuit** is a complete loop: current flows out from the source and back to it, and the same current returns that went out. A **load** is whatever the circuit is for (a lamp, a motor, a heater); a **source** is whatever drives it (a cell, a generator, a panel).

## 9. Ohm's law and power

For a conductor at a steady temperature, the voltage across it is the current through it times its resistance.

> **V = I × R**  so  **I = V ÷ R**  and  **R = V ÷ I**

Power is voltage times current. Putting Ohm's law into that gives two more forms.

> **P = V × I = I² × R = V² ÷ R**

Energy is power times time, and charge is current times time.

> **Wh = W × hours**   **Ah = A × hours**   **Wh = Ah × V**

Memory aid: cover the quantity you want in the triangle (Figure 3) and read off the other two.

**Worked example 1: a lamp.** A 60 W lamp made for 12 V. Current: I = P ÷ V = 60 ÷ 12 = 5.0 A. Resistance when hot: R = V ÷ I = 12 ÷ 5 = 2.4 Ω. Check with the other forms: I² × R = 25 × 2.4 = 60 W; V² ÷ R = 144 ÷ 2.4 = 60 W. The same 60 W at 120 V needs only 0.50 A, and at 240 V 0.25 A: higher voltage moves the same power with less current, which is why long lines use it (ch 8), and why they are more dangerous to touch.

**Worked example 2: a line.** The two wires from a battery to a shed have a loop resistance of 0.4 Ω (out and back together). A load draws 5 A. Voltage lost in the wires: V = I × R = 5 × 0.4 = 2.0 V, which is 16.7 % of 12 V, far too much. Heat made in the wires: I² × R = 25 × 0.4 = 10 W. Ch 2 chooses the wire so that the loss is a few parts in a hundred.

**Worked example 3: energy.** A 6 W lamp for 4 hours uses 24 Wh. A 100 Ah battery at 12 V holds, on paper, 100 × 12 = 1,200 Wh (4.32 MJ); ch 4 explains why only part of that may be used. A household needing 300 Wh a day from a 12 V system draws 300 ÷ 12 = 25 Ah a day.

Limits of Ohm's law. It holds for metals at a steady temperature. A lamp filament's resistance when cold is a small fraction of its resistance when hot `[UNVERIFIED]`, so a lamp draws a surge at switch-on. Diodes, arcs, electrolytes and the human body do not follow it. For those, measure.

## 10. Series, parallel and internal resistance

### 10.1 Series: one path

Parts joined end to end carry **the same current**. Their voltages add up to the supply voltage. Their resistances add.

> **R total = R₁ + R₂ + R₃ + …**

**Worked example 4.** 100 Ω, 220 Ω and 680 Ω in series across 12.0 V. Total 1,000 Ω. Current: 12.0 ÷ 1,000 = 0.0120 A = 12.0 mA. Voltages: 0.012 × 100 = 1.20 V; 0.012 × 220 = 2.64 V; 0.012 × 680 = 8.16 V. Check: 1.20 + 2.64 + 8.16 = 12.00 V.

This is a **voltage divider**: each resistor takes the share of the voltage that its resistance is of the total. The share of R₂ is V × R₂ ÷ R total. Dividers are how a voltmeter's range is extended (ch 3) and how a reference voltage is made (ch 11). A divider gives its calculated voltage only while almost no current is drawn from the tapping point.

Series facts: cells in series add their voltages (six 2 V cells make 12 V) and the current is limited by the weakest; a break anywhere stops everything; a switch and a fuse are always in series with what they control.

### 10.2 Parallel: several paths

Parts joined side by side have **the same voltage** across each. Their currents add. The combined resistance is less than the smallest of them.

> **1 ÷ R total = 1 ÷ R₁ + 1 ÷ R₂ + 1 ÷ R₃ + …**   For two: **R total = R₁ × R₂ ÷ (R₁ + R₂)**

**Worked example 5.** 6 Ω, 12 Ω and 4 Ω in parallel across 12.0 V. Currents: 12 ÷ 6 = 2.0 A; 12 ÷ 12 = 1.0 A; 12 ÷ 4 = 3.0 A; total 6.0 A. Combined resistance: 12 ÷ 6.0 = 2.0 Ω. By the formula: 1/6 + 1/12 + 1/4 = 2/12 + 1/12 + 3/12 = 6/12, so R = 12/6 = 2.0 Ω. Power: 12 × 6.0 = 72 W.

Quick checks: two equal resistors in parallel make half of one (two 8 Ω make 4 Ω). A large resistor in parallel with a small one hardly changes it (10 Ω with 1,000 Ω is 9.90 Ω).

Parallel facts: household loads are in parallel, so each gets the full voltage and each added load adds current in the supply wire; cells in parallel add their capacity, not their voltage, and must be alike (section 11); a short circuit is a very low resistance in parallel with everything, and takes nearly all the current.

### 10.3 Mixed circuits

Work from the inside out. Replace each plain series group or plain parallel group by its single equivalent, redraw, and repeat until one resistance remains. Find the total current, then work back outward, giving each group its voltage and each branch its current. Redraw at every step. Ch 12 has practice problems.

### 10.4 Internal resistance and short-circuit current

Every real source behaves like a perfect source in series with a small resistance of its own, the internal resistance r. With no load, the terminals show the full e.m.f., E. Under load, some voltage is lost inside.

> **V at the terminals = E − I × r**   so   **r = (E − V) ÷ I**   and   **short-circuit current = E ÷ r**

**Worked example 6.** A 12 V battery reads 12.6 V with nothing connected and 12.0 V while delivering 20 A. r = (12.6 − 12.0) ÷ 20 = 0.030 Ω. Into a dead short it would give 12.6 ÷ 0.030 = 420 A, and about 5,300 W of heat for as long as it lasted. A large battery in good order, with r of about 0.006 Ω `[UNVERIFIED as a typical figure]`, would give 2,100 A. This is the measurement behind warning 5, and the number a fuse must be able to interrupt (ch 2). It is also a test of a battery's health (ch 4): r rises as a battery ages. Never measure short-circuit current by making a short circuit.

## 11. Kirchhoff's rules

Two rules solve any network that series and parallel reduction cannot.

> **Current rule:** at any junction, the currents flowing in add up to the currents flowing out.
> **Voltage rule:** round any closed loop, the rises in voltage (sources) add up to the falls (I × R drops).

Method:

1. Draw the circuit. Mark every source with + and −.
2. Give each branch a current with an arrow. Guess the direction; a wrong guess only gives a negative answer.
3. Write the current rule at each junction but one.
4. Write the voltage rule round as many separate loops as you still need equations. Going through a resistor with the arrow is a fall of I × R; against the arrow, a rise. Going through a source from − to + is a rise.
5. Solve the equations (A07 ch 2).
6. Check by putting the answers into a loop you did not use.

**Worked example 7: two unequal batteries in parallel.** Battery 1 is well charged: E₁ = 12.6 V, r₁ = 0.02 Ω. Battery 2 is partly discharged: E₂ = 12.0 V, r₂ = 0.05 Ω. They are joined + to + and − to −, feeding a 1.0 Ω load. Let V be the voltage at the joined terminals. Each battery sends (E − V) ÷ r into the junction, and the load takes V ÷ 1.0 out.

Current rule: (12.6 − V) ÷ 0.02 + (12.0 − V) ÷ 0.05 = V ÷ 1.0
That is 630 − 50 V + 240 − 20 V = V, so 870 = 71 V, and **V = 12.254 V**.

Then I₁ = (12.6 − 12.254) ÷ 0.02 = **17.32 A**; I₂ = (12.0 − 12.254) ÷ 0.05 = **−5.07 A**; load current = 12.254 ÷ 1.0 = **12.25 A**. Check: 17.32 − 5.07 = 12.25 A. Loop check: 12.6 − 17.32 × 0.02 − 12.25 × 1.0 = 0.

The minus sign is the lesson. Battery 2 is not helping. Battery 1 is running the load and charging battery 2 at 5 A as well, so it delivers 17 A where 12 A was wanted. With the load removed, 8.57 A circulates from one battery into the other with nobody using it. This is why batteries joined in parallel must be of the same kind, age and state of charge, and why each parallel string has its own fuse (ch 4).

## 12. Direct current and alternating current

**Direct current (d.c.)** flows one way. Batteries, solar panels and dynamos with a commutator give d.c. **Alternating current (a.c.)** swings smoothly to and fro, many times a second. Alternators give a.c. The great advantage of a.c. is that a transformer can change its voltage (ch 5); its costs are frequency, phase and power factor, which the rest of this chapter explains.

**Frequency and period.** Frequency f is the number of complete cycles a second, in hertz. The period T, the time of one cycle, is 1 ÷ f. At 60 Hz the period is 16.67 ms; at 50 Hz, 20.00 ms. Salvaged equipment in North America, including central Alberta, is made for 60 Hz and 120 or 240 V; most of the rest of the world uses 50 Hz and about 230 V `[UNVERIFIED]`. Read the nameplate. Motors, transformers and clocks care about frequency; heaters and filament lamps do not.

**Frequency from a machine.** An alternator with p magnetic poles turning at n revolutions a minute gives

> **f = p × n ÷ 120**

Two poles at 3,600 rev/min, or four poles at 1,800, give 60 Hz. Four poles at 1,500 or six at 1,000 give 50 Hz. A slow water wheel needs many poles: twelve poles at 500 rev/min give 50 Hz. A four-pole machine meant for 60 Hz that sags to 1,650 rev/min under load gives 55 Hz, which is why ch 6 puts so much weight on governing speed.

**How a.c. voltage is stated.** The voltage is changing all the time, so one number has to stand for it. The number used is the **r.m.s. value** (root mean square): the steady d.c. voltage that would make the same heat in a resistor. Meters and nameplates give r.m.s. unless they say otherwise. For the smooth wave an alternator makes (a sine wave):

> **peak = r.m.s. × 1.414**   **r.m.s. = peak × 0.707**

So "120 V" a.c. swings to +169.7 V and −169.7 V; "230 V" to ±325 V; "240 V" to ±339 V. Insulation and capacitors must stand the peak, and a capacitor charged from 240 V a.c. through a rectifier sits at about 340 V d.c. (the figure used in section 15).

With r.m.s. values, sections 9 to 11 work for a.c. without change **so long as the circuit contains only resistance** (heaters, filament lamps, wires). Coils and capacitors need the next section.

## 13. Reactance, impedance, phase and power factor

### 13.1 Coils and capacitors on a.c.

A coil (inductance) opposes change of current. On a.c. the current is always changing, so the coil opposes it all the time, more strongly the higher the frequency. A capacitor passes current only while its voltage is changing; on a.c. it charges and discharges every cycle, more current the higher the frequency. This opposition is **reactance**, X, measured in ohms.

> **Coil: X_L = 2 × π × f × L**     **Capacitor: X_C = 1 ÷ (2 × π × f × C)**   (π = 3.1416; L in henries, C in farads)

Example: a 0.1 H coil has 37.7 Ω of reactance at 60 Hz and 31.4 Ω at 50 Hz. A 100 µF capacitor has 26.5 Ω at 60 Hz and 31.8 Ω at 50 Hz. On d.c. (f = 0) a coil's reactance is nothing and a capacitor's is endless: a coil is just its wire resistance, and a capacitor blocks.

Reactance does not turn power into heat. A coil stores energy in its magnetic field for a quarter cycle and gives it back in the next; a capacitor does the same with its charge. Because of that, the current in a coil reaches its peak a quarter cycle **after** the voltage (it lags by 90°), and in a capacitor a quarter cycle **before** (it leads by 90°). This shift in time is **phase**.

### 13.2 Impedance

Resistance and reactance in series do not simply add, because their voltages peak at different times. They add like the two short sides of a right-angled triangle (Figure 6). The total opposition is the **impedance**, Z.

> **Z = √(R² + X²)**   **I = V ÷ Z**   **phase angle φ: tan φ = X ÷ R**   When a coil and a capacitor are both in series, X = X_L − X_C.

**Worked example 8.** A coil has 30 Ω of wire resistance and 0.1 H of inductance. On 120 V, 60 Hz: X_L = 37.7 Ω; Z = √(30² + 37.7²) = 48.2 Ω; I = 120 ÷ 48.2 = 2.49 A, lagging the voltage by 51.5°. On 120 V d.c. the same coil would draw 120 ÷ 30 = 4.0 A and make 480 W of heat. **A coil made for a.c. can burn out on d.c. of the same voltage**, and a relay or contactor coil made for d.c. is weak on a.c. Read the nameplate.

### 13.3 Power factor

In an a.c. circuit with reactance, part of the current only carries energy to and fro. Three powers are distinguished (Figure 7):

- **Real power, P, in watts:** what does work or makes heat. P = I² × R.
- **Apparent power, S, in volt-amperes (VA):** S = V × I, what the wires, the fuse and the generator have to carry.
- **Reactive power, Q, in var:** the to-and-fro part. S² = P² + Q².

> **Power factor (pf) = P ÷ S = cos φ = R ÷ Z**   so   **P = V × I × pf**

A heater has a power factor of 1. A lightly loaded induction motor may be 0.5 or less; a loaded one about 0.8 `[UNVERIFIED typical figures]`. A low power factor does not waste energy in the load, but it means more current for the same work: thicker wires, more line loss, and a generator that reaches its current limit while delivering little real power. **Generators and transformers are rated in VA, not watts, for this reason.**

**Worked example 9: measuring and correcting.** A single-phase motor on 240 V, 60 Hz draws 8.0 A. Its real power, measured with a wattmeter (ch 3) or taken from the nameplate, is 1,340 W.

- S = 240 × 8.0 = 1,920 VA. pf = 1,340 ÷ 1,920 = 0.698. φ = 45.7°, lagging.
- Q = √(1,920² − 1,340²) = 1,375 var.
- To raise the power factor to 0.95, Q may be only P × tan φ′ where cos φ′ = 0.95: 1,340 × 0.3287 = 440 var. A capacitor across the motor must supply the difference, 1,375 − 440 = 935 var.
- A capacitor's reactive power is Q = 2 × π × f × C × V², so C = 935 ÷ (2 × 3.1416 × 60 × 240²) = 0.000043 F = **43 µF**.
- The line current falls to 1,340 ÷ (240 × 0.95) = 5.88 A, and the heat lost in the line falls to (5.88 ÷ 8.0)² = 54 % of what it was. The motor itself runs exactly as before.

Cautions for correction capacitors. They must be made for continuous a.c. duty at the voltage: motor-run capacitors are; electrolytic capacitors are not and will burst. They hold charge after switch-off: fit a bleed resistor across them (section 15) and treat them by section 7.6. Do not correct beyond about 0.95; too much capacitance pushes the power factor the other way and can raise the voltage on a small generator `[UNVERIFIED]`. Ch 7 gives the practice.

## 14. Three-phase in brief

A three-phase alternator has three windings spaced round the machine, giving three a.c. voltages of the same size, each a third of a cycle (120°) after the last. Three wires (and usually a fourth, the neutral) carry them. It is how most salvaged industrial motors, large generators and all utility lines work. Its advantages: about the same power over less copper, steady rather than pulsing power, and motors that start by themselves with no extra parts.

Two voltages exist in a system with a neutral: from any line to neutral (**phase voltage**), and between any two lines (**line voltage**).

> **V line = 1.732 × V phase**   (1.732 = √3)     **P = 1.732 × V line × I line × pf**   (balanced load)

So 120 V to neutral goes with 208 V between lines; 230 V with 398 V (called 400); 277 V with 480 V; 347 V with 600 V. The last pair is common in Canadian industrial buildings `[UNVERIFIED]`. **A panel that measures 120 V to neutral can have 208 V between two of its terminals.**

**Worked example 10.** A motor on a 400 V three-phase supply draws 10 A in each line at a power factor of 0.8. P = 1.732 × 400 × 10 × 0.8 = 5,543 W. The same power from a single-phase 230 V supply at the same power factor would need 30.1 A.

Ch 6 and ch 7 take three-phase machines further; ch 8 covers three-phase lines, balance and the neutral.

## 15. Capacitors and stored energy

A capacitor of C farads charged to V volts holds

> **charge Q = C × V**   **energy = ½ × C × V²** (joules)

Discharged through a resistor R, its voltage falls by the same fraction in each equal interval. The interval in which it falls to about 37 % of where it started is the **time constant**, τ = R × C seconds. After 3 τ about 5 % remains; after 5 τ, under 1 %. The time to fall from V₀ to a chosen V is t = τ × ln(V₀ ÷ V), where ln is the natural logarithm (A07 ch 3).

**Worked example 11: the discharge stick.** A 470 µF capacitor charged to 340 V holds ½ × 0.00047 × 340² = 27.2 J. With a 10,000 Ω stick: τ = 10,000 × 0.00047 = 4.7 s. Below 50 V after 4.7 × ln(340 ÷ 50) = 9.0 s; below 5 V after 19.8 s; 5 τ = 23.5 s. That is the reason for "count to 30" in section 7.6. At the first instant the resistor carries 340 ÷ 10,000 = 34 mA and turns 340² ÷ 10,000 = 11.6 W into heat, falling quickly; a 5 W resistor stands this for the few seconds it lasts, and a larger rating is better.

**Choosing the resistor for other cases.** Pick R so that 5 τ is a time you will actually wait (under a minute), and check that the first-instant power V² ÷ R is not many times the resistor's rating. A bank of 0.1 F at 48 V holds 115 J; through 10,000 Ω it would take over an hour, so use about 100 Ω (τ = 10 s, 50 s to discharge, 23 W at the first instant: a wire-wound resistor or a lamp).

A **bleed resistor** fitted permanently across a capacitor does this job every time the power goes off. Ch 10 sizes them. Never trust that one is fitted, or that it has not failed open: measure.

## 16. Calculating without mistakes

1. **Draw the circuit** before calculating, however simple. Mark what is known.
2. **Convert every quantity** to volts, amperes, ohms, watts, seconds, farads, henries.
3. **Estimate first**, in round numbers, and write the estimate down.
4. **Calculate**, keeping one more figure than you need.
5. **Check by a second route**: the other power formula; the sum of the voltages round the loop; the sum of the currents at a junction.
6. **Compare with the estimate.** A factor of 10, 1,000 or 1.414 or 1.732 out points to a prefix, r.m.s. against peak, or line against phase.
7. **Ask whether the answer is possible.** A wire running hotter than the load, a battery lasting a month, a negative resistance: stop.
8. **For anything that protects life or will be built** (a fuse, a wire size, a discharge time, an earthing lead), a second person repeats the calculation from the drawing without seeing yours. Disagreement is settled by a third calculation, not by rank.
9. **Round toward safety** at the end: wire thicker, fuse no larger than the wire allows, discharge time longer.
10. **Record** on the sheet below and keep it with the drawing.

```
CALCULATION SHEET   job __________________  date ______  by ______
Drawing no. ____    What is wanted: ______________________________
Known (with units, converted): ___________________________________
Formula: _______________________   Estimate: _____________________
Working: _________________________________________________________
Answer: ____________  Check by second route: ___________  agrees Y/N
Second person: ____________  their answer: ____________  agrees Y/N
Rounded toward safety to: ____________   Measured after building: __
```

## 17. Inspection and tests

**Of the safety kit, before first use and every month:**

1. Tester: shows live on the proving source; leads unbroken when flexed along their length; probe tips short; fuse in the lead or the meter intact.
2. Proving source: present, charged, kept with the tester.
3. Locks and tags: one lock and one named tag for each person who works; each key on its owner.
4. Discharge stick: measure its resistance (within about a fifth of its marked value); handle dry and uncracked; clip grips.
5. Mat or boards: dry, whole.
6. Earthing leads: strands unbroken, clamps tighten fully.
7. Water bucket and eye cover at each battery place. Sand at each board and generator.
8. Card posted, with lines 9 and 10 filled in and still true.

**Of a place of work, every time:** walk section 7.2 with a finger on the list. A second person reads the steps aloud for any job above the line.

**Of the reader, before being allowed to work alone below the line.** The community's most experienced person, or failing that two members reading from this chapter, checks that the candidate can:

1. Say the card's line 1 and line 3 from memory.
2. Show the rescue with a dry pole on a sack, and 30 pushes and 2 breaths at the right speed for two minutes.
3. Carry out section 7.2 on a real 12 V circuit with a real lock and tag, including proving the tester before and after.
4. Discharge a capacitor and show it is discharged.
5. Solve, without help, one problem each of the kinds in worked examples 1, 2, 4, 5 and 6, and get the check to agree.

Above the line the same test is repeated on the higher-voltage system, beside a person who has done the work before, and worked examples 7 to 10 are added.

## 18. Failure modes and troubleshooting

| What went wrong | Usual cause | What to change |
|---|---|---|
| "It was switched off" but it was live | A second source not found; a borrowed neutral; a switch in the wrong conductor; solar panels in daylight | Step 2 of section 7.2 done on paper; test at the place of work, every pair of conductors |
| Tester showed dead on a live circuit | Flat tester battery; blown meter fuse; wrong range (d.c. on a.c.); broken lead; lamp tester on too low a voltage to glow | Prove before and after, every time; a second kind of tester |
| Someone closed the isolator during work | No lock; tag without a name; key left in the lock; a "helpful" person | One key, on the worker; A08 rule on locks |
| Shock from a "dead" appliance | Capacitor not discharged; frame live from an insulation fault | Section 7.6; measure frame to earth before touching (ch 3, ch 12) |
| Tingle from a metal case | Insulation leaking to the frame with no earth connection | Stop using it; isolate; ch 8 and ch 12. A tingle is a warning before a death |
| Burn at a battery | Tool or ring across terminals; working toward the battery instead of away | Section 7.4 rules 3 to 5; terminal covers |
| Bang at a battery | Spark in hydrogen: clip removed at the terminal, switch in the box | Section 5; ch 4 ventilation |
| Fuse blows again and again | A real fault or overload | Find it (ch 12). Never a bigger fuse |
| Answer out by 1,000 | Prefix left in (mA, kΩ, µF) | Section 16 step 2 |
| A.c. answer out by 1.4 or 1.7 | Peak against r.m.s.; line against phase voltage | Sections 12 and 14 |
| A.c. current much lower than V ÷ R | Reactance left out | Section 13 |
| Measured voltage lower than the divider sum says | The meter or the load is drawing current from the tapping | Section 10.1; ch 3 on meter loading |
| Parallel batteries hot or one always flat | Unequal batteries circulating current | Worked example 7; ch 4 |
| Generator overloaded though the watts add up | Low power factor: VA, not watts, is the limit | Section 13.3 |

## 19. Maintenance

- **Monthly:** the kit inspection of section 17. Replace the proving battery before it is weak, not after.
- **Every three months:** a drill. One person lies down by a (dead) wire; the others do sections 6.1 and 6.2 on a sack beside them, against a count. Then one isolation by section 7.2, read aloud. Record who took part.
- **Yearly:** re-walk every source and isolator against the drawings, and correct the drawings; replace faded tags and the cards; re-test every person who works alone (section 17).
- **After any shock, burn, fire or near miss:** write it in the log, find which rule failed, and tell everyone who works.
- **When anything is added** (a panel, a generator, a line to a neighbour): the drawing and the list of sources are corrected before it is first energised.

## 20. Standard, resource-constrained and emergency variants

| | Standard | Resource-constrained | Emergency |
|---|---|---|---|
| Proving dead | Rated meter or voltage tester, proved on a known source before and after | Lamp tester of the system voltage with fused leads, proved before and after; below the line only | No tester: do not work above the line at all. Below the line, disconnect the source at its own terminals where you can see both ends of the lead |
| Locking | Padlock, one key, named tag | Fuses or link in the worker's pocket and a named tag; a signed wire seal | A person posted at the switch whose only job is to keep it open, and a tag |
| Earthing a line | Clamped leads to a tested earth rod, both sides | Bolted copper as thick as the line, to a driven rod | No lead: no work on the line. Work only at the source end, with the line disconnected from it |
| Second person | Trained, knows the system | Any adult who has been shown the switch and section 6 | A child old enough to run for help and told not to touch |
| Resuscitation | Two rescuers in turns, breaths given, defibrillator if one exists | One rescuer, 30 and 2 | Pushes only, without pause |
| Calculation | Two independent calculations and a measurement after building | One calculation and a check by a second route | Estimate, then choose the next thicker wire and the next smaller fuse |
| Learning | Beside an experienced person | This chapter, a 12 V battery, a fuse and a partner | Do not learn on a live system above the line |

## 21. Printable formula card

```
D04 FORMULA CARD (chapter 1)        convert to V, A, ohm, W, s, F, H
Ohm's law        V = I R        I = V / R        R = V / I
Power            P = V I  =  I^2 R  =  V^2 / R
Energy, charge   Wh = W x h     Ah = A x h      Wh = Ah x V
                 1 Wh = 3,600 J            1 kWh = 1,000 Wh
Series           R = R1 + R2 + ...     same current, voltages add
Parallel         1/R = 1/R1 + 1/R2 + ...  same voltage, currents add
                 two: R = R1 R2 / (R1 + R2)
Divider          V2 = V x R2 / (R1 + R2)     (no load on the tap)
Source           V = E - I r     r = (E - V) / I     I short = E / r
Kirchhoff        currents in = currents out at a junction
                 rises = falls round a loop
A.c.             peak = 1.414 x rms       T = 1 / f
                 f = poles x rev/min / 120
Reactance        XL = 6.283 f L           XC = 1 / (6.283 f C)
Impedance        Z = sqrt(R^2 + X^2)      I = V / Z     tan(phi) = X / R
Power factor     pf = P / (V I) = cos(phi)       P = V I pf
                 S^2 = P^2 + Q^2          C for Q var: C = Q / (6.283 f V^2)
Three-phase      V line = 1.732 V phase   P = 1.732 V line I line pf
Capacitor        Q = C V     energy = C V^2 / 2     tau = R C
                 5 tau to discharge       t = tau x ln(V0 / V)
Body             about 10 mA: cannot let go.   50 to 150 mA: breathing stops.
Line             50 V a.c. / 120 V d.c.: above this, trained person,
                 second checker, proven isolation. Below it: not proof of safety.
```

## 22. Figure list

Plain descriptions for the illustrator. All monochrome line drawings.

1. **Paths of current through the body.** Three outline figures: hand to hand, hand to foot, and one hand only with the other behind the back and the feet on a dry board. The first two show the path crossing the chest; the third shows no path. Caption: one hand, dry floor.
2. **Rescue from shock.** A casualty lying with one hand on a cable; a rescuer standing on a dry board, pushing the cable away with a dry wooden pole held in one hand; a second person at a wall switch, arm raised to open it. Labels: "switch off first", "dry wood", "dry standing place", "do not touch".
3. **The V, I, R and P triangles.** Two triangles side by side: V over I × R; P over V × I. A hand covering one corner in a small inset.
4. **Isolation sequence.** Five panels in a row: an isolator with a visibly open blade; a padlock through its hasp with a key going into a pocket; a tag reading DO NOT CLOSE with name and date lines; a tester touched to a battery (lamp lit), then to the circuit (lamp dark), then to the battery again (lamp lit), numbered 1, 2, 3; an earthing lead clamped from an earth rod to two line conductors.
5. **Series and parallel.** Left: a battery, a switch, a fuse and three resistors in one loop, with one current arrow and three voltage brackets that add to the battery voltage. Right: a battery feeding three resistors side by side, with three branch-current arrows adding to one supply arrow. Values as in worked examples 4 and 5.
6. **Impedance triangle.** A right-angled triangle: horizontal side R = 30 Ω, vertical side X_L = 37.7 Ω, sloping side Z = 48.2 Ω, angle φ = 51.5° marked at the left corner. Beside it, one cycle of a voltage wave and a current wave reaching its peak later, with the lag marked.
7. **Power triangle and correction.** A right-angled triangle: P = 1,340 W horizontal, Q = 1,375 var vertical, S = 1,920 VA sloping, angle 45.7°. A second, flatter triangle drawn inside it on the same base: Q = 440 var, angle 18.2°, with the removed part of the vertical side labelled "capacitor 935 var, 43 µF".
8. **Two batteries in parallel on a load.** Circuit of worked example 7 with each battery drawn as a cell symbol in series with a small resistor (0.02 Ω and 0.05 Ω), the 1.0 Ω load, and arrows showing 17.32 A out of battery 1, 5.07 A into battery 2 and 12.25 A in the load.
9. **Three-phase voltages.** Three sine waves on one axis, spaced a third of a cycle apart, labelled A, B, C. Beside it a star (Y) diagram with a neutral at the centre, showing 120 V from centre to each point and 208 V between two points.
10. **Discharge stick and discharge curve.** A wooden handle carrying a resistor, with an insulated lead and clip, touched to a capacitor's terminal; the clip on the other terminal. Beside it a falling curve from 340 V, with points marked at 4.7 s (125 V), 9.0 s (50 V) and 23.5 s (about 2 V).
11. **Moving away from a fallen line.** Plan view: a fallen conductor, rings drawn on the ground round its end, a 10 m mark, and a figure shuffling outward with feet together. Inset: two footprints together (one ring) and a stride (two rings) crossed out.
12. **The electrician's card** of section 1, set as a full-page figure for copying.

## 23. Verification notes

**Sources read this run (2026-12-04), each entered in `registers/SOURCE-CACHE.md`:**

- S1. "Electrical Safety: Safety and Health for Electrical Trades (Student Manual)", January 2002, section 2, read at elcosh.org (document 1624). Used for the current-effect table in section 4.2 (all rows), the statement that muscles freeze above about 10 mA, the dry and wet skin figures (100,000 Ω or more; as low as 1,000 Ω), the duration example (100 mA for 3 s against 900 mA for 0.03 s) and the 15 A fuse comparison. The page as read did not name its publisher. It is a training manual, not a standard; the table is for voltages below about 600 V.
- S2. American Red Cross, "CPR steps" page (no date shown). Used for section 6.2: check for no more than 10 seconds; firm flat surface; two hands on the centre of the chest, shoulders over hands, elbows locked; at least 2 inches deep; 100 to 120 a minute; full recoil; 30 compressions and 2 breaths; breath of about 1 second that makes the chest rise; interruptions under 10 seconds. The page does not say when to stop. An American Heart Association page was tried and could not be fetched.
- S3. EPCOR (Edmonton), "Downed power lines" page (no date shown). Used for section 6.5: at least 10 m; a line may be live when quiet; do not help anyone near the line; shuffle with feet together and on the ground; the different voltage zones; stay in the vehicle unless in danger, do not drive over a line.
- Register entry V-007 (X18, same date): 50 V a.c. and 120 V ripple-free d.c. as extra-low-voltage limits, with the note that lower limits may be needed and that ripple-free means ripple of no more than 10 %.

**Arithmetic.** Every number in the body-current table of section 4.3, the joint and line examples of section 5, worked examples 1 to 11, the frequency and three-phase figures, and the capacitor figures was computed by `manuscript/D04/calc/ch01_circuit_calc.py`; its output is `ch01_circuit_calc.out.txt` beside it. The script was written by the same task that wrote the chapter. It is not an independent re-run.

**Safety-critical items for the verifier, first:**

1. Section 4.2: the table comes from one training manual. Compare with a standard on the effects of current on the body, and add the difference between a.c. and d.c. thresholds, which this chapter does not give.
2. Section 4.3: skin resistance figures (one source); the statement that skin breaks down at higher voltage (no source).
3. Section 6.2: pushes-only resuscitation, the 2-minute change of rescuer, restart after long effort in shock casualties, and the advice for children were not read from a source this run. Must agree with A01 ch 7 when that chapter is written; needs clinician review.
4. Section 6.3: burn cooling time, the 24-hour watch and the list of signs needing skilled care. No source read. Must agree with A01 ch 8 and A03 ch 2.
5. Section 5: hydrogen lower flammable limit of about 4 %; 15 minutes of eye flushing for acid. No source read.
6. Section 6.5 step 4: jumping clear of a vehicle. Not on the page read.
7. Section 7.2: the isolation procedure follows the source chapter (library Vol 9 ch 3 §2.12) and general practice. It was not compared with a published lockout standard or a utility's rules. The 600 V boundary for trained crews is carried from the source chapter, unchecked.
8. Sections 7.1 and 15: the 10,000 Ω, 5 W discharge resistor is carried from the source chapters; its peak power in worked example 11 (11.6 W for a few seconds) exceeds the rating briefly. A resistor maker's pulse rating was not read.
9. Section 7.6 step 4: recovery of charge after discharge. No source read.

**Other unverified statements:** typical internal resistance of a large battery (0.006 Ω, illustrative); cold against hot filament resistance; world supply voltages and frequencies; 347/600 V in Canadian buildings; typical motor power factors; the 0.95 limit and the voltage-rise caution for correction capacitors; 746 W to the horsepower.

**Source material folded in:** library Vol 5 ch 3 §1 (hazard table, voltage guide, standing rules, shock response, what not to open, electrical fire), §2.1 (four numbers) and §12 (warning card); library Vol 9 ch 3 §1 (additional hazards and bench rules), §2.12 (lock-and-tag routine), §11 and §12 (warning and formula cards: the entries on Ohm's law, power, series, parallel, energy and the capacitor time constant; the radio, coil, hydro and logic entries go to ch 5, ch 6, ch 10 and ch 11); development D04 draft §2 (principles 1 to 3 and 5; the copper figures in its principles 1 and 4 go to ch 2) and §17 (risks). The energy budget of Vol 5 ch 3 §2.2 to §2.5 and the multimeter routine of §2.4 are left to A05 ch 9 and to ch 3 of this volume. The carbon monoxide, mercury, beryllium and PCB rows are given here in one line each and belong in full to A01 ch 6 and A09 ch 1.

**Agreement checks owed:** the safety rules here with A05 ch 9 and A09 ch 8 when written; resuscitation and burn care with A01 ch 7 and ch 8; the voltage line with every later D04 chapter; the lock rule with A08.

**Not done:** specialist review by an electrician and by a clinician; a second person's re-run of the script; a walk-through of sections 6 and 7 by a reader who has not seen the chapter; any figure (the list in section 22 is for the illustrator).
