# C06 Chapter 4: The blast wave: size, energy, delay and protection by distance

Volume C06 Chapter 4: the blast wave of an object that bursts in the air or strikes the ground, and how distance, time and the choice of room protect a person from it. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist.

Two web pages were read for the writing of this chapter: the NOAA Office of Response and Restoration page "Overpressure Levels of Concern" (a table of pressure against damage, taken there from a standard process-safety textbook) and the US Ready.gov power-outage page (not used here; it belongs to volume C03). Both are logged in `registers/SOURCE-CACHE.md`. The size-to-energy formula, the pressure fit and the delay come from the earlier draft `development/C06/C06-ch1-20261204T030000Z-impact-size-energy-blast-delay-and-distance.md`, which cites Collins, Melosh and Marcus (2005) and NASA/JPL pages that were not re-read in this run. All arithmetic was re-run in code (`manuscript/C06/calc/ch04_calc.py`, output `ch04_calc.out.txt`). No procedure here has been tried by the writer. The pressures in this chapter are hand arithmetic of a published fit, not measured damage; they are an order-of-magnitude guide, and the delays, which depend only on geometry and the speed of sound, are the more reliable numbers. Section 16 lists what is unverified, safety-critical items first.

## Purpose and when to use this chapter

Use this chapter to answer one question: **how far am I from the burst, and what does that distance mean for my body and my room?** It is written for a reader who has already read chapter 2 (the first minutes) and now wants the reasons and the numbers behind its rules: why the count matters, why a window is the worst place in the building, what the three distance bands are, and where the book stops promising protection.

It does five things: converts the size of an object into energy with a table (section 3); explains the delay between flash and blast and how to read it (sections 4 and 5); gives pressure by distance as a guide and names three bands and what each means for a person (sections 6 and 7); says which rooms and positions reduce glass and collapse injury (sections 8 to 10); and states plainly where no shelter in this book can help (section 7, band C).

It is used with chapter 2 (the rules for the first minutes), chapter 3 (how to write down a sighting and an official warning), chapter 5 (the flash, fire and smoke), chapter 6 (leaving, when there are hours), and chapter 9 (injuries). It is not a design guide for a bunker. The protection it offers is distance, time and the choice of a room you already have.

## Triggers and warning signs

Read this chapter when:

- an official warning gives a time and a corridor for an object, and you want to know what the blast will do at your distance;
- you have seen a flash, or a bright streak in the sky, and are counting (chapter 2, section 4), and want to read the count;
- you are choosing the room your household will go to, in advance, and want the reasons;
- you are planning a drill, or a school, a clinic or a village is deciding where people should stand.

The signs that the blast is near in time: a light much brighter than the sun that arrives with no sound; a moving trail that ends in a flash; a second light that grows; your shadow sharpening for a moment. The blast has not yet reached you. **It is on its way, and the delay is your time to move.**

## 1. Safety warnings first

> **Read these before anything else. They are the whole chapter in short.**
>
> 1. **Never look at the flash and never stand at a window to watch.** Turn your back to the light and get away from the glass at once. The documented injury pattern in the one modern airburst with many casualties (Chelyabinsk, 2013) is glass: people went to windows to look at the light and the later blast wave broke the panes. That pattern comes from a summary of public reports read for the earlier draft; the figure of about 1,500 injured is a source-level estimate `[UNVERIFIED: not re-read this run]`.
> 2. **The flash is not the blast.** The blast follows, minutes later at long range. A long silence after the flash is **not** proof of safety. Stay down away from glass until at least 20 minutes after the last flash or the last blast (chapter 2, section 4).
> 3. **Count from the flash and keep counting.** Do not stop at the first sound; more pulses can follow `[UNVERIFIED]`.
> 4. **Do not go outside to look after the first blast.** Glass and loose cladding fall for minutes. Wear shoes before you walk anywhere.
> 5. **Close to a large impact, nothing in this book protects you.** If the evidence says the burst is within a few kilometres and the object is large, or an official order says leave, the only protection is to have been far away already. Do not shelter inside the zone believing a basement will save you (section 7, band C).
> 6. **Fire and carbon monoxide.** A blast can break gas lines and stoves, and fire in the building is the next danger. Do not light a candle, a fuel lamp or a stove to see in a room whose windows are broken, until you have checked for a gas smell. Never burn charcoal, run a generator or run a stove indoors to warm a room whose windows are gone: carbon monoxide has no smell, and it kills people who are sleeping (A01 ch 6; A05 ch 5; C03 ch 6, section 9).
> 7. **Follow the authority over this book.** If an official warning or an emergency worker gives an instruction that differs from this chapter, follow it.
> 8. **Cold.** A broken window in a cold month is a heating emergency within hours. Plan the warm room before the glass goes (section 9).

## 2. Prerequisites and what you need

A clock or a steady count of seconds (A07 ch 4); the tables printed; a plan of your building with the windows marked; a pencil; useful: a pendulum (A04 ch 5), sturdy shoes by the bed, a blanket and hat in the safe room. Cited, not repeated: time, distance and shielding (C01 ch 1); the cold refuge and sealed room (A01 ch 4; A06 ch 3); first aid for cuts and crush (A01 ch 7 and ch 8; chapter 9).

## 3. From size to energy (Table 1)

A blast wave carries a share of the energy of the object, and the energy depends on the size, the density and the speed of the object. For a rocky sphere of diameter L and density ρ at speed v, the energy is E = (π/12) ρ L³ v². Three consequences are worth keeping:

- **Energy rises with the cube of the size.** Ten times the diameter is a thousand times the energy.
- **Speed counts twice.** Energy rises with the square of the speed. Typical entry speeds run from about 11 to about 70 km/s `[UNVERIFIED: source-level range from the earlier draft]`.
- **Not all of the energy becomes blast.** How much does depends on the height of the burst, the breakup and the angle. This chapter does not apportion it. Use Table 1 only to place an event in a class, never to predict a pressure at your door.

Table 1 gives energy for a typical case: speed 20 km/s, density 3,000 kg/m³ (the earlier draft's assumed values; they are assumptions, printed as such). The energy is given in kilotons (kt) and megatons (Mt) of TNT equivalent, a unit used by everyone who reports these events. 1 Mt = 1,000 kt.

| Diameter | Mass (tonnes) | Energy (J) | Energy (kt TNT) | Class |
|---|---|---|---|---|
| 10 m | 1,600 | 3.1 x 10^14 | 75 | small airburst |
| 20 m | 13,000 | 2.5 x 10^15 | 600 | small airburst |
| 50 m | 200,000 | 3.9 x 10^16 | 9,400 | regional |
| 100 m | 1,600,000 | 3.1 x 10^17 | 75,000 | regional to large |
| 300 m | 42,000,000 | 8.5 x 10^18 | 2,030,000 | large |
| 1,000 m | 1.6 x 10^9 | 3.1 x 10^20 | 75,000,000 | planet-scale |

Hand check for 50 m: 0.2618 x 3,000 x 125,000 x (20,000)² = 3.93 x 10^16 J; divided by 4.184 x 10^12 J per kt gives about 9,400 kt (9.4 Mt). Matches.

**Calibration.** The Chelyabinsk object (about 18 m, about 18.6 km/s) gives about 417 kt by this formula against about 440 kt published by NASA/JPL, agreement within about 5 percent. That says the formula is sensible for one event, not that Table 1 is exact `[UNVERIFIED: recomputed from the earlier draft; the NASA page was not re-read]`.

**What the classes mean for you.** Objects of about 10 to 20 m burst in the air tens of kilometres up, and most of the harm at a distance is glass (this chapter). Objects of 50 to 100 m burst low or reach the ground and flatten or burn a region; the three bands below spread to tens or a hundred kilometres. An object of a kilometre or more is a planet-scale event: the blast is the least of it, and the dust, fire and cooling of chapter 8 and volumes C07 and C10 are the main matter. Frequency is in chapter 1 and is not repeated here; it is a long-run average and says nothing about when.

## 4. The delay between flash and blast

The flash reaches you at once. The blast wave travels at about the speed of sound, which near the ground is about **0.34 km/s** (340 m/s), so every kilometre of distance costs about **2.94 seconds**. A count of 3 seconds per kilometre is close enough for any use in this chapter.

- Distance in kilometres is about the count in seconds divided by 3.
- The delay in seconds is about the distance in kilometres times 3.

The 0.34 km/s figure is an assumed round value for air near the ground at moderate temperature; it varies with air temperature and with height `[UNVERIFIED: the amount of variation along a slanting path from a high burst was not computed]`. 

**Table 2. Distance to burst and the delay (arithmetic in `ch04_calc.py`).**

| Distance to the burst (km) | Delay (seconds) | Delay (minutes) | What you can do in it |
|---|---|---|---|
| 2 | 6 | 0.1 | turn, drop, cover head; nothing more |
| 5 | 15 | 0.25 | drop, away from glass, cover |
| 10 | 29 | 0.5 | move 2 or 3 steps to the inside wall, lie down |
| 20 | 59 | 1 | go to the interior room if it is on the same floor |
| 30 | 88 | 1.5 | go to the interior room, close the door |
| 40 | 118 | 2 | reach the safe room, warn others, lie down |
| 60 | 176 | 2.9 | reach the safe room with the household |
| 80 | 235 | 3.9 | the whole household can be in the safe room |
| 100 | 294 | 4.9 | as above, with the door shut and shoes on |
| 160 | 471 | 7.8 | as above, with the stove off |
| 320 | 941 | 15.7 | as above, and still time to count heads |

Hand check: 40 km x 2.94 s/km = 117.6 s. 320 km x 2.94 = 940.8 s.

Two points about Table 2.

**The distance is to the burst, and for an airburst the burst is high.** If the object bursts 23 km above the ground, a person standing directly below is 23 km from it, not 0. The distance in the table is the slant distance, from you to the point of the burst: the square root of the sum of the height squared and the ground distance squared. The count measures the slant distance directly, which is why it is a good guide: it does not care how high the burst was.

**The first sound you hear may not be from the point you saw.** A bright object moving through the air bursts along a long trail, not at a single point; the first shock to reach you can come from the part of the trail that is closest to you, and that part may be nearer than the brightest point of the flash `[UNVERIFIED: reasoning from the geometry of a line source; not tested]`. So a blast that arrives **earlier** than the count suggests means the burst or the trail is nearer than you thought. Believe the blast, not the table (section 5).

## 5. Reading the delay

### 5.1 From a count to a distance and a size

Count from the first flash to the first loud sound or the first jolt of the windows. Divide by 3. That is the distance in kilometres. Worked cases:

- Count 59 seconds: about 20 km.
- Count 118: about 40 km.
- Count 5 minutes (300 seconds): about 100 km. Check: 300 x 0.34 = 102 km.
- Count 15 seconds: about 5 km. A count this short with a large light is a large event: go to section 7.

**Reading it with the light.** A short count with a brilliant flash and strong shaking is a large event close by. A long count of minutes after a brilliant light is a distant burst, and your blast will be smaller than the flash suggested. A long count and a faint light is a small event far off. A two-station count can fix the point on a map (chapter 3); one count is enough to choose a band.

### 5.2 From a count to what to expect

Look the distance up in section 6, Table 3, in the row for the size class you believe. If you do not know the size, assume the next size up: a safe error is to expect a bigger blast. After the first blast, the count tells you how long to stay down for the next one (a second burst or a pulse from a fragment) and how long to wait before you leave the room: **at least 20 minutes from the last flash or blast** (chapter 2, section 4).

### 5.3 From a warning to a time

If an official warning gives a time and a corridor, the blast will not arrive at the time of the flash but later by the delay in Table 2 for your distance to the burst. Do not plan to be in shelter "by the time". Plan to be in shelter **before the earliest plausible time of the flash**, and stay there until the delay has passed and 20 minutes beyond it. For a warning that is accurate to a few minutes, the delay at 100 km (about 5 minutes) is a large part of your margin and must not be spent on watching the sky. If the uncertainty on the predicted time is larger than the delay, the delay gives you nothing, and you must be in the room from the start of the uncertain window.

### 5.4 When the count is wrong

People count too fast or too slow under stress `[UNVERIFIED, untested]`. Use two counters, or a pendulum (chapter 3). A blast **much earlier** than the count says means the event is bigger and nearer than you assumed: treat it as band C and act on the blast, not the table. A blast **much later** means the burst was higher or farther, or sound travelled slower than assumed; your computed distance is a minimum.

## 6. Pressure by distance: a guide (Table 3)

The blast wave is a sudden rise in air pressure, called **overpressure**, followed by a fall. What it does depends on how high the pressure rises above normal. A person does not feel the pressure, but a window does, and a wall does.

**Units.** Overpressure is given in kilopascals (kPa) or in pounds per square inch (psi). 1 psi = 6.895 kPa. So 1 kPa is about 0.15 psi and 7 kPa is about 1 psi. Normal air pressure at sea level is about 101 kPa (14.7 psi). The numbers in this chapter are the **extra** pressure.

**What overpressure does to a building and a person.** The NOAA page, quoting a standard process-safety textbook (Lees, 1980) and read in the writing run, gives the following (pressures there in psi; kPa added here by arithmetic). These are effects that may occur, from tests and accidents with explosions, and are used here as a guide to what a blast of the same pressure would do; no study of an impact blast in particular was read.

| Overpressure | psi | kPa | Expected effect (from the NOAA table) |
|---|---|---|---|
| 0.04 | 0.04 | 0.28 | loud noise (143 dB); a sonic boom breaks some glass |
| 0.15 | 0.15 | 1.0 | typical pressure for glass failure |
| 0.4 | 0.40 | 2.8 | limited minor structural damage |
| 0.5 to 1 | 0.5 to 1 | 3.4 to 6.9 | windows usually shattered; some window frame damage |
| 1 to 8 | 1 to 8 | 6.9 to 55 | range for slight to serious injuries from flying glass and other missiles |
| 1 | 1 | 6.9 | partial demolition of houses; uninhabitable |
| 2 | 2 | 13.8 | partial collapse of house walls and roofs |
| 3 to 3.5 | 3 to 3.5 | 21 to 24 | steel-frame buildings distorted; NOAA's own level for "serious injury likely" is 3.5 psi |
| 5 to 7 | 5 to 7 | 34 to 48 | nearly complete destruction of houses |
| 10 | 10 | 69 | probable total building destruction |

The NOAA page says no well-defined standard exists for blast hazard; its defaults (8 psi, 3.5 psi, 1 psi) come from a review of several sources. Use the table as a ladder, not a line: a particular window breaks at a different pressure from its neighbour, and large, old or tall panes fail first.

**Peak pressure at a slant distance.** The earlier draft fits the peak overpressure against scaled distance (the distance divided by the cube root of the energy in kilotons) using a published formula from the impact-effects literature (Collins, Melosh and Marcus, 2005; not re-read here). The fit is for a surface burst. A real airburst reflects off the ground differently, and the draft's source for the airburst equations was garbled and was not used. So **treat the numbers in Table 3 as an order of magnitude, correct perhaps to a factor of two or more in either direction, `[UNVERIFIED]`.** They are meant to answer: for an event of about this energy, at about this slant distance, is the pressure at your window nearer 1 kPa, 10 kPa or 100 kPa?

**Table 3. Peak overpressure (kPa) by slant distance, from the fit (arithmetic in `ch04_calc.py`).**

| Slant distance | 75 kt (10 m) | 600 kt (20 m) | 9.4 Mt (50 m) | 75 Mt (100 m) |
|---|---|---|---|---|
| 5 km | about 7 | about 20 | about 110 | not meaningful |
| 10 km | about 2.7 | about 7 | about 30 | about 110 |
| 20 km | about 1.2 | about 2.7 | about 9 | about 30 |
| 40 km | about 0.6 | about 1.2 | about 3.6 | about 9 |
| 80 km | about 0.3 | about 0.6 | about 1.6 | about 3.6 |
| 160 km | about 0.14 | about 0.3 | about 0.75 | about 1.6 |
| 320 km | about 0.07 | about 0.14 | about 0.36 | about 0.75 |

(All values printed directly by `ch04_calc.py`, rounded. The 440 kt example from the earlier draft gave about 1.1 kPa at 40 km, consistent with the 600 kt column. Inside a few kilometres of a large burst the fit stops being a guide: that is band C.)

**Worked check against the one event with injuries.** For an object of about 440 kt that burst about 23 km up, the fit gives about 1 kPa at 40 km slant distance, in the range at which the NOAA table says typical glass fails. That agrees in kind with the glass damage reported at Chelyabinsk. It is a consistency check, not a validation: the damage distances at that event were not re-read here.

## 7. The three bands of distance

A three-band rule, based on where the pressure falls relative to the glass and wall figures above. The bands are **planning bands, not boundaries**, and depend on the size of the event. Distances are slant distances to the burst.

**Table 4. Where each band starts, by size class (from the fit; slant distance to the burst).**

| Size class (energy) | Band A outer edge (about 1 kPa, glass) | Band B outer edge (about 7 kPa, 1 psi) | Band C (inside about 24 kPa, 3.5 psi) |
|---|---|---|---|
| 10 m (75 kt) | about 24 km | about 5 km | inside about 2 km |
| 20 m (600 kt) | about 47 km | about 10 km | inside about 4.5 km |
| 50 m (9.4 Mt) | about 120 km | about 25 km | inside about 11 km |
| 100 m (75 Mt) | about 240 km | about 50 km | inside about 22 km |
| 300 m (2,000 Mt) | about 700 km | about 150 km | inside about 70 km |

The count to each edge is the distance times 2.94. For the 20 m class: glass at about 47 km is a delay of about 139 s, 1 psi at about 10 km about 29 s, and band C inside about 13 s. For the 100 m class the glass edge is at about 700 s (11.6 minutes).

### Band A: the glass band (pressure about 0.15 to 1 psi, 1 to 7 kPa)

Window glass breaks, often over a very wide area; walls and roofs stand; flying glass is the main harm. Chelyabinsk was of this kind for most of the injured. The rules of chapter 2 are enough: turn away, go to a room with no window or lie below the sill away from glass, head covered, stay down for the delay and 20 minutes. At the far edge a few panes break and most do not; do not trust that yours is a lucky one. What protects is distance, then position (sections 8 to 10).

### Band B: the structure band (pressure about 1 to 3.5 psi, 7 to 24 kPa)

Glass breaks everywhere, doors and light partitions blow in, roofs lose tiles, and light-frame and unreinforced masonry walls and roofs begin to fail. The NOAA table gives partial demolition of houses at about 1 psi, partial collapse of walls and roofs at about 2 psi and "serious injury likely" at 3.5 psi. Fragments are the main cause of injury. Fires start from broken stoves, fuel and wiring. Use the glass rules plus structure rules: an inside room on the **lowest floor**, walls on all sides, not under a heavy floor or roof load, or a basement not under a heavy unsupported structure `[UNVERIFIED: general principle; no source read]`. Lie down away from outside walls, tall furniture and heavy hanging objects, head and neck covered. The delay here is seconds to a minute or two, so the time you have is the time to reach the room: rehearse it (section 11).

### Band C: inside the zone of destruction (pressure above about 3.5 psi, 24 kPa)

Homes are destroyed and people die from direct blast, collapse and fragments; NOAA's table gives probable total building destruction at about 10 psi and a range of 14.5 to 29 psi for direct-blast fatalities in the exposed. **No room, cellar or wall in this book is claimed to protect a person in this band.** The only protection is to be somewhere else, which is why chapter 6 puts so much work into leaving when there is time. A warned person who can reach band A or the far side of band B should do so instead of staying. With seconds to act close to a large event, drop, cover the head and do nothing else. The radius of band C is a few kilometres for a 20 m object, tens of kilometres for 100 m and about 70 km for 300 m (Table 4).

### Why the bands blur

The bands come from a surface-burst fit and ignore burst height, terrain, flight angle and the layout of buildings. Large glass facing the burst sees more than the table suggests; a weak building at the edge of band A can fail where a strong one in band B stands. The cautious rule is to act as if you are one band closer than the table says.

## 8. Why a window is the worst place

Glass is the commonest injury because it is everywhere, it fails at a low pressure (about 1 kPa in the NOAA table's "typical" figure), and the pieces are fast, sharp and many. The flash draws people to the window and the delay is long enough for them to be there when the blast arrives. Three facts shape the advice:

- The danger is **in front of the glass**, along the line the pieces will fly, and also opposite a window across a room.
- **Panes can fail inward, and fragments fall from frames afterwards.** Windows on the far side can fail as the wave wraps round the building. Glass doors, mirrors, glazed cabinets and framed pictures add to the load.
- Larger panes make larger shards that carry farther.

So: **no window and no glass between you and the sky; keep low; cover face and neck; stay clear of mirrors and glass-fronted furniture.**

## 9. Choosing the room and the position

You will usually have seconds, not hours. So do the choosing before there is an event. This is a plain walk-through of the house, with a pencil, that takes half an hour (section 11, test 1).

### 9.1 The room

A good room, in order of preference:

1. **A basement or cellar room,** not under a very heavy unsupported load and with no windows, or only small, high ones with shutters. Below ground, glass is not the main danger and walls resist better. Check for gas and fuel lines and a water heater; a gas leak is a risk after the blast. `[UNVERIFIED: ranking from general principles; no source was read for basements]`
2. **An interior room on the lowest floor with no windows:** a bathroom, a hall, a closet, a stairwell. Several walls between you and the outside make glass less likely to reach you.
3. **An interior corridor or space under a stairwell,** away from windows at its ends.
4. **A room with windows but where you can lie below the sill, away from the glass line,** with a mattress or a heavy table between you and the window if nothing better exists.
5. **A vehicle in the open, or a building with large glass facing the burst,** is the worst; a car's windows break like any others.

Avoid: top floors, large glass, atriums, glass stairwells, glass-fronted shops, lift shafts, rooms under a heavy tank or a chimney stack, and any room next to a gas meter or fuel store.

**Ready.gov's rule for explosions** (read in the earlier writing run, logged in `registers/SOURCE-CACHE.md`): if things are falling, get under a sturdy table or desk; leave quickly if it is safe; check for fire and other hazards; stay low in smoke. For a blast that arrives after a delay, the same advice becomes: **be in the room before it comes, and get under a table inside it.**

### 9.2 The position in the room

- **Lie on the floor, face down or on your side, head toward an inside wall, feet toward the window if there is one.** This puts the strongest part of the body toward the glass and keeps the head and neck behind.
- **Cover the back of the head and neck with the arms and hands, and keep the eyes shut.** Open the mouth slightly if you can `[UNVERIFIED: a precaution often given for blasts; no source was read this run]`.
- **A table or bed frame between you and the window helps** against falling glass, if it is sturdy. A mattress held up on its edge against a window helps only if it is held, not if it is left to fall `[UNVERIFIED]`.
- **Do not stand in a doorway.** In a modern house a doorway is no stronger than a wall, and the door itself may blow in.
- **Children and the infirm:** place them first, on the floor, with a person lying over them, face to the floor, between them and the glass.
- **Pets:** bring them in. A frightened animal in a room with broken glass is a hazard.

### 9.3 Beforehand and after

There is no tested method in this book for stopping a window breaking in a blast. Film or shutters may reduce the spread of fragments `[UNVERIFIED: not tested; chapter 11 lists them as unproven]`. With hours of warning: move sleeping places away from windows; lay mirrors and glazed pictures flat; keep shoes, a torch and a first aid kit in the safe room (A01 ch 7 and ch 8); leave inside doors unjammed and outside doors openable from inside.

After the blast, stay until the delay and 20 minutes have passed. Then count heads, put on shoes, check for fire, sniff for gas before any flame, and use no lift. Chapter 2 sections 5 and 6 and chapter 9 take it from there. In cold weather, move to the warmest room and seal what you can (A01 ch 4; chapter 10).

## 10. Special places

- **Schools and public buildings.** Interior corridor or inside rooms, children seated or lying along the inside wall, a written and practised rule that nobody goes to a window, and a teacher who counts aloud.
- **Shops and offices with glass fronts.** Move to the back, a stock room or the interior corridor before the count reaches the table delay.
- **Vehicles and open ground.** Stop away from other vehicles, bridges, trees and wires. If a building is within seconds and you are sure of it, go; otherwise get below the window line or lie face down in a ditch or hollow, head covered. Never stay under a bridge or overpass.
- **Near the sea.** If the object may have struck the sea, read chapter 7 as well: a wave can follow.
- **Care homes and hospitals.** People who cannot be moved quickly go by bed to the inside room or corridor; those on powered equipment need a plan made earlier (C03 ch 8).

## 11. Tests and drills

1. **Walk-through.** With a pencil, walk every room. Mark windows; mark the place in each room farthest from glass and heavy things above; choose the safe room; write how many seconds it takes to reach it from each bed and chair at the speed of the slowest person. This is your **time to cover.** If it is longer than the delay in Table 2 at the distance you worry about, you must already be in the room.
2. **Count practice.** On any thunderstorm count seconds from lightning to thunder (3 seconds is about 1 km), aloud and silently, with a watch and without.
3. **Drill.** Once a year, with a signal word and a stopwatch: turn away, move to the room, get down, count to 60. Time the slowest. Note who runs to the window. Repeat until nobody does.
4. **Glass hazard check.** Look in each safe room for glass, mirrors, heavy hanging objects and tall unfixed furniture; remove or fix them.
5. **Shoes and torch.** Check that they are in the safe room and the batteries work.

Record results on the household plan (chapter 12). A drill nobody has run is a plan you have not tested.

## 12. Planning distances: where to be

From Table 4, the distance at which a person is safe from the structure band depends on the size class. For a household that has hours of warning and is deciding where to be:

| Warned class (energy) | Aim to be beyond about | Because |
|---|---|---|
| 10 m or 20 m (75 to 600 kt) | 10 to 15 km from the predicted point, in a good room | band B ends about 5 to 10 km out; glass may break to 25 to 50 km, so a room away from glass still matters |
| 50 m (9.4 Mt) | 30 km, preferably 50 km | band B ends about 25 km out |
| 100 m (75 Mt) | 60 km or more | band B ends about 50 km out |
| 300 m (2,000 Mt) | 150 km or more | band B ends about 150 km out; chapter 8 and C07 apply to what follows |
| 1 km or more | as far as you can, and the plan of chapters 6 and 8 | no room in this book protects near it |

These figures are the table's band-B edge with no margin; **add a margin** (chapter 6 uses a margin of one quarter of the time available, and a margin of 5 to 10 km on the destination). All are planning values, not guarantees, resting on a surface-burst fit and the earlier draft's assumed size-to-energy `[UNVERIFIED]`. Whether to go at all is chapter 6, section 2: for a small object, a good room in band A is usually safer than a march.

## 13. What NOT to do

1. **Do not go to the window to look,** whatever the light is doing. The blast has not arrived yet.
2. **Do not stop counting at the first sound.** More can follow.
3. **Do not leave the room after the first blast** until the delay and 20 minutes have passed.
4. **Do not treat the pressures in Table 3 as exact.** They are a factor-of-two guide.
5. **Do not shelter inside the zone of destruction of a large object and believe the room will save you.** Leave if you can.
6. **Do not rely on tape on the glass, a shutter, or a curtain** as protection. Not tested, unproven.
7. **Do not stand in a doorway, under a stairwell with glass at its end,** or beside a gas meter, a water tank or a chimney.
8. **Do not strike a match or light a candle or lamp** before you have checked for a gas smell and look for broken lines, and **do not run a generator, stove or charcoal indoors to warm a broken room:** carbon monoxide kills in sleep.
9. **Do not use a lift.**
10. **Do not walk barefoot** in a room with broken glass.
11. **Do not tell a household the room is "safe"** without saying which band it protects against. In band A it is a good room; in band C there is no safe room.
12. **Do not assume the size.** If you do not know the size class, assume the next one up.

## 14. Failure modes

| Failure | Why | What to do |
|---|---|---|
| Someone at the window | the flash draws people to look | rehearse; one person calls "away from glass" |
| Count wrong | stress | two counters; a pendulum; believe the blast |
| Safe room too far | untimed walk | time it; move sleeping places |
| Glass or heavy things in the room | not checked | glass hazard check (section 11, test 4) |
| Household stays in a zone it cannot survive | no size or distance rule | agree beforehand what size and distance mean "go" (chapter 6) |
| Leaves too early | silence after the first blast | 20 minutes; a second burst restarts the clock |
| Fire from a broken stove or a flame | gas leak and a light | sniff first; no flame (chapter 5) |
| Charcoal, stove or generator indoors to warm a broken room | cold and haste | carbon monoxide: never (A01 ch 6; C03 ch 6) |

## 15. Variants

**Standard:** a mapped house, a timed walk to an inside room, a drilled household, shoes and a torch in the room, Tables 2 and 4 printed. **Resource-constrained:** no tables, so use "3 seconds a kilometre" and "20 minutes after the last blast"; no watch, so use a pendulum or two counters; no basement, so take the room with the fewest and smallest windows and lie below the sill with a table or bed between you and the glass. **Emergency, with seconds:** turn your back to the light, drop away from glass, cover head and neck, close the eyes, count aloud. **Large event** (short count under about 30 seconds, prolonged light, shaking, or an official alert): assume band B or C, then plan for dust and dark (chapter 8) and, if very large, years of cold (C07).

## 16. Sources and verification notes

### 16.1 What was read

One page was fetched for this chapter (logged in `registers/SOURCE-CACHE.md`, task T3): NOAA Office of Response and Restoration, "Overpressure Levels of Concern", https://response.restoration.noaa.gov/oil-and-chemical-spills/chemical-spills/resources/overpressure-levels-concern.html, last updated 2019-04-17 on the page, read in full. It gives default levels of 8 psi (building destruction), 3.5 psi (serious injury likely) and 1 psi (shatters glass), a pressure-against-damage table citing Lees (1980), and says no well-defined standard exists for judging the overpressure hazard. Ready.gov "Explosions" was read in an earlier run (cached) and is used in section 9.1. A search listing pointed to a 1964 FAA window-breakage dataset and a facility-siting note; neither was opened and nothing from them is used.

The energy formula, Table 1, the pressure fit and the Chelyabinsk calibration come from `development/C06/C06-ch1-20261204T030000Z-impact-size-energy-blast-delay-and-distance.md`, which cites Collins, Melosh and Marcus (2005), NASA/JPL CNEOS and The Planetary Society, read as fetch summaries earlier and not re-read here. The 440 versus 500 kt and 23 versus 30 km differences for Chelyabinsk are logged as C-C06-2.

### 16.2 Arithmetic

Re-run in `manuscript/C06/calc/ch04_calc.py` (output `ch04_calc.out.txt`): Table 2, Table 3, Table 4 and the psi to kPa conversions, all printed directly. No independent re-run.

### 16.3 Safety-critical items for the verifier, first

1. The pressure that breaks a window (about 0.15 psi, 1 kPa, from one process-safety table) and the band boundaries built on it; they drive the distances in section 12. A blast-effects specialist should check them.
2. The pressure fit: a surface-burst fit used for an airburst; order of magnitude only; not validated against any event.
3. Band C, where no protection is claimed, and its radius by size class.
4. The 20-minute wait (from chapter 2): a judgment.
5. The sound speed 0.34 km/s, and the claim that the first sound can come from the near part of the trail: reasoning, not checked.
6. The room ranking and the body position: general practice, no source read this run. Open mouth, mattress and doorway advice: precautions, not sourced.
7. The planning distances in section 12: band-B edge with no margin.

### 16.4 Not done

No specialist review, field test or print proof; no figure drawn (Figure C06-F01 is in the development folder and not yet linked here). Nothing read on eardrum or lung injury beyond the NOAA ranges (chapter 9 and a trained person), on thermal reach (chapter 5) or on shock speed near the burst.

## 17. Quick-reference card (print on one page)

**BLAST WAVE: TIME AND DISTANCE**

**Flash seen: do not look, do not go to the window.** Turn away, get away from glass, get down, cover head and neck, close the eyes, count aloud.

**Count to distance:** seconds divided by 3 is kilometres. Distance times 3 is seconds.

| Distance | Delay |
|---|---|
| 5 km | 15 s |
| 10 km | 29 s |
| 20 km | 59 s |
| 40 km | 2 min |
| 80 km | 3.9 min |
| 160 km | 7.8 min |
| 320 km | 15.7 min |

**Stay down** until the delay has passed **and 20 minutes** after the last flash or blast. A second flash restarts the clock.

**Three bands** (slant distance, 20 m class; scale up for bigger objects, Table 4)
- **A, glass:** out to about 50 km. Glass breaks. Be away from glass, low, covered.
- **B, structure:** out to about 10 km. Doors, roofs, walls fail. Lowest floor, inside room, down.
- **C, inside about 4 km:** no room in this book protects you. Be elsewhere.

**Best room:** cellar; then an inside room on the lowest floor with no window; then an inside corridor. Not: top floor, large glass, doorway, lift, beside gas.

**Position:** on the floor, head to an inside wall, arms over head and neck, table or bed between you and glass. Children first, an adult over them.

**After:** count heads; shoes on; sniff for gas before any flame; no lift; check for fire; do not run a generator, stove or charcoal inside to warm a room (carbon monoxide).

**Never:** look at the flash; go to the window; leave early; trust a table for a number it cannot give; shelter in the zone of a large object; light a flame before checking for gas.

## 18. Cross-references

C06: chapter 1 (the three kinds and frequency), chapter 2 (first minutes; sections 3 and 4), chapter 3 (warning, recording, pendulum, two-station fix), chapter 5 (flash, fire, smoke), chapter 6 (evacuation: the time budget and the go or stay decision), chapter 7 (coastal wave), chapter 8 (dust and darkening), chapter 9 (injuries), chapter 10 (recovery and rebuilding glass and roofs), chapter 11 (materials; window film and shutters, marked unproven), chapter 12 (cards, drill sheet, household plan).

A01 ch 4 (shelter, winter), ch 6 (heating safely and carbon monoxide), ch 7 and ch 8 (first aid); A04 ch 5 (cordage, pendulum); A06 (Vol 6) ch 3 (roofs and the winter house); A07 ch 2 (arithmetic), ch 4 (time keeping). C01 ch 1 (time, distance, shielding). C03 ch 6 (heat and light without power), ch 8 (medical devices). C07 (prolonged cooling), C10 (food) and C13 (compound events) for a large event.

## 19. Figures (descriptions for the illustrator; no files yet)

1. **Figure C06-F01 (exists in the development folder, to be linked):** peak overpressure against slant range, log-log, for 10 kt, 440 kt and 5 Mt, with reference lines at 1 and 7 kPa.
2. **The three bands, plan view.** A burst point in the centre, three circles for bands C, B and A with distances for one size class, and a house in each with its safe room marked.
3. **A room plan.** A house with the windows marked, the glass line from one window drawn as a fan, the safe room and the position of a person on the floor, a table between the person and the glass.
4. **The count ruler.** Seconds on top and kilometres below, marked at 15, 29, 59, 118, 235, 471 and 941 seconds.
5. **Shelter position.** A person lying on the floor with arms over head and neck, with a child beneath, in a room with the window off to one side.
