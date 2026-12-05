# D09 Chapter 3. Power distribution in a works

Volume D09, Industrial engineering and large-scale manufacturing. Status: complete draft (manuscript chapter). Verification level: arithmetic checked by script (`calc/ch03_calc.py`, output `calc/ch03_calc.out.txt`); no installation described here has been built or tested. Every machine power, friction coefficient, belt stress, efficiency and fuel figure is an assumption or recollection and is marked [UNVERIFIED]; the list is in section 22. Worked data sets are invented and labelled as such. Sources folded in: `central-alberta-library/v09-c02-steel-machine-tools.md` section 6.6 (power distribution), R15 (plain-bearing load), R21 (steam line shafts), and the pass-2 addendum sections on cone pulleys and on clutches, belt shifters and band brakes (the capstan ratio), and the pass-3 addendum cold-weather notes. Shaft sizing, belt construction, bearing making and boiler rules are cited to A05 ch 4 and ch 10 and D05 ch 4 to 6, not repeated.

Region: "central Alberta" flags the places where cold, ice, short days and low winter stream flow change the numbers.

## 1. Purpose and when to use this chapter

When a works has more than a few machines, each cannot have its own water wheel, engine or motor. One source drives a line shaft, or an electric feeder, and belts or wires carry the power to each machine. This chapter shows how to decide whether the source can carry the works, lay out the distribution, check each part by arithmetic, stop it safely and keep the losses within reason. Use it to:

1. make a power budget: what the source gives in summer and winter, and what the machines draw (sections 6 and 7);
2. lay out a line shaft, size the belts and choose the pulley speeds (sections 8 to 10);
3. fit clutches, loose pulleys and brakes so that every machine can be stopped, and the whole shaft can be stopped, quickly (section 11);
4. smooth a punching or hammering load with a flywheel (section 12);
5. count the losses and the idle draw, and judge when the works is asking too much of its source (section 13);
6. decide when to bring electricity into the works, and how far an electric feeder can run (section 14);
7. judge the plan for an engine or steam source (section 15).

It does not teach how to build a water wheel (A05 ch 2), the construction of shafts and bearings (A05 ch 4, D05 ch 4 and 5), the design of a boiler (A05 ch 10), or the design of a generator or a village network (D04 ch 6 and ch 8). Those chapters give the parts; this chapter fits them into one works.

## 2. Warnings first

1. **Moving machinery kills and maims.** Belts, pulleys, shafts, couplings, gears, set screws, keys and flywheels catch hair, sleeves, gloves and fingers faster than a person can react. A belt tight enough to drive a machine can pull a person into the pulley before a shout is heard. Guard every belt, pulley, shaft and coupling to a height of at least 2 m from the floor or the platform, or beyond reach (section 11.5). No loose clothing, no long hair untied, no gloves near rotating parts. Never step over a moving belt or shaft.
2. **Stop first, then work.** Cleaning, oiling a moving bearing, shifting a belt by hand, clearing a jam and any adjustment are done with the machine stopped, its belt off or its clutch out, and a lock or tag on the starting control by the person who is working (lockout; D09 ch 6; until ch 6 is written apply A09 ch 1 and D05 ch 1). A line shaft coasts for tens of seconds after the drive is cut (section 11.6). Waiting for it to stop is part of the procedure.
3. **Stored energy.** A flywheel, a heavy pulley and a long shaft keep turning after the source stops. A flywheel can burst: cast iron fails in tension at the rim at a speed set by the rim speed, and the pieces travel across the room. Keep rim speeds within the limit in section 12, never run a cracked, patched or unbalanced flywheel, and keep people out of its plane.
4. **Structural loads.** A line shaft hangs from beams, posts or walls. Its weight, the belt pulls and the vibration go into the building. Check the beam and the fixings (A06 ch 1; D05 ch 2). Never hang a shaft from a roof truss that was not built for it. A belt-driven shop shakes; loose bolts and wedges fall out.
5. **Electrical.** Wiring, motors and switchgear in a works are above any level that a lamp or a battery shows. Work on any conductor above 50 V a.c. or 120 V d.c., on any feeder that can be fed from elsewhere, and on any motor connection is for a trained person with proven isolation (D04 ch 1 section 7 and ch 8 sections 2 and 14). Use the protection ladder of D04 ch 2 and ch 8. Keep water, belt dust and metal swarf away from switches. Earth every frame (D04 ch 8 section 12).
6. **Fire.** A slipping belt makes heat and can ignite dust; a dry bearing makes heat and can ignite its housing; oily rags and fine dust accumulate beside moving parts. Keep shafts, bearings and belts clean, oiled and free of lint and dust, with a fire bucket and a water barrel at hand, and never run a shaft in a room full of dust (D09 ch 2 section 11.4; A06 ch 6). A steam or fuel engine needs a fire break from other buildings.
7. **Boilers kill.** A boiler explosion kills everyone nearby. This chapter gives planning figures for a steam source only. Do not build, repair or fire a boiler without the rules of A05 ch 10 and a trained attendant (section 15).
8. **Ice and cold.** A water-power source in central Alberta fails in the cold half of the year: frazil, anchor ice and low flow cut power, and a wheel that freezes can break its buckets or its shaft when it is forced to start. Leather belts go stiff, oil thickens, and a stiff belt that is forced over a pulley cracks (section 16).
9. **Do not overload to meet a quota.** A source that cannot carry the load slows, belts slip, and people hurry to recover. Pace never overrides safety (D09 ch 1 section 2). When power is short, the right response is to run fewer machines (section 7.4).
10. **Noise.** A works with belts, saws and hammers is loud enough to damage hearing over years. Plan hearing protection and rest from noise (D09 ch 6).

## 3. Prerequisites and cross-references

- D09 ch 1 (pace, balance, learning curves), D09 ch 2 (layout: machines stand where the shaft and the flow allow), D09 ch 6 (safety management; guards, lockout, fire) and D09 ch 5 (maintenance and spares, which this chapter feeds).
- A05 ch 1 (power planning and water site survey: the source arithmetic and the planning figures for people, animals and wheels), A05 ch 4 (shafts, bearings, belts and driven machines; the construction details), A05 ch 9 (small electricity), A05 ch 10 (engines, fuel and steam: boilers, safety valves, tests).
- D05 ch 4 (strength, shafts, keys, fasteners), D05 ch 5 (bearings and lubrication), D05 ch 6 (belts, chains, clutches and couplings), D05 ch 1 (shop safety, guarding and lock-out), D05 ch 2 (lifting and structural loads).
- D04 ch 1 (safety, isolation), ch 2 (conductors and protection), ch 6 (generators and alternators), ch 8 (distribution, earthing and protection). D04 ch 7 (motors) was not yet written when this chapter was drafted; where a motor is needed, this chapter treats it as a rated machine with a stated power and starting current.
- A07 ch 6 (force, work, energy, friction), A09 ch 1 (shop hazards), A09 ch 7 (machine tools) and A09 ch 8 (village electricity). A06 for buildings and fire.

## 4. Materials and units

Paper and pencil; a tape; a tachometer substitute (count turns of a marked pulley against a sand-glass or stopwatch for 60 s, A07 ch 4); a spring balance or a weighted lever to measure belt pull; a thermometer or the hand for bearing heat; and an oil can. Units: watt (W) and kilowatt (kW) for power (1 hp is 745.7 W, [UNVERIFIED as quoted here]); newton metre (N m) for torque; revolutions per minute (rpm); radians per second (omega = 2 pi n / 60); metres per second (m/s) for belt speed; pascal (Pa) and megapascal (MPa) for stress; kilogram metre squared (kg m²) for moment of inertia; joule (J) for energy. Power = torque times angular speed; power = force times speed.

## 5. Condition tiers

- **Standard**: a water wheel, steam engine or electric motor that drives a line shaft with loose and fast pulleys, belt shifters, a band brake and guards; a power budget kept in a notebook; weekly inspection.
- **Resource-constrained**: one source and one shaft with three or four machines; machines started in turn; an emergency stop by a rope that throws the belt off the fast pulley at each machine; a daily walk-round.
- **Emergency**: machines driven by hand or treadle and one source on one shaft for the single most useful machine (saw, mill, grindstone or pump); stop by lifting the belt with a stick-on-a-lever.
- **Last resort**: hand or foot power only (about 75 W, A05 ch 1). Treadle lathe, hand drill and grindstone. Light work only.

## 6. The power budget

### 6.1 Source power

Power from a water wheel is P = rho g Q H eta, with rho the water density (1000 kg/m³), g 9.81 m/s², Q the flow in m³/s, H the head in metres and eta the wheel efficiency (A05 ch 1 and ch 2 give the survey and the wheel; this chapter uses the result). Worked example 1 (invented stream, central Alberta pattern; eta 0.60 assumed [UNVERIFIED]):

| Season | Q (m³/s) | H (m) | Wheel shaft power |
|---|---|---|---|
| Summer | 0.060 | 4.0 | 1413 W (1.89 hp) |
| Winter, 40 percent of summer flow (assumed) | 0.024 | 4.0 | 565 W (0.76 hp) |
| Freeze-up trough, 15 percent (assumed) | 0.009 | 4.0 | 212 W (0.28 hp) |

The winter and freeze-up fractions are invented, and a real stream must be gauged through the year (A05 ch 1). The point is that the source is a year-round minimum, not a summer peak, and the works is sized against the minimum or against the plan for the cold months. Where wind, engine or electricity supplies the source, use its rated output at the lowest condition the works will meet.

### 6.2 Machine demand

Each machine has a running power: the power the machine draws while it cuts. The figures in the table are invented planning values [UNVERIFIED]; measure the real ones by running a measured cut with a brake on the shaft (the baseline's test list in the pass-3 addendum includes a measured cut with a known belt load or a prony brake on the line shaft, to find watts per cm³/min) or by comparing the shaft speed with and without the load.

| Machine | Running power (kW) |
|---|---|
| Lathe, medium | 0.40 |
| Lathe, small | 0.25 |
| Drill press | 0.30 |
| Grindstone | 0.40 |
| Saw bench | 0.75 |
| Planer or jointer | 0.75 |
| Bellows or blower | 0.30 |
| Tilt hammer | 0.90 |
| Bench shaper | 0.30 |
| Pump | 0.20 |
| **Sum of 10 machines** | **4.55** |

The baseline (pass-2 addendum) states that a small water wheel of 1 to 2 kW can carry a whole line-shaft shop and that a heavy roughing cut on a 100 mm bar uses most of one horsepower; the figures above are consistent with that statement but have not been checked against a real works.

### 6.3 Diversity: the machines do not all run at once

If each of n machines is cutting a fraction u of the time, and independently, the chance that k of them are cutting together follows the binomial rule: the number of ways to choose k out of n, times u to the k, times (1 minus u) to the (n minus k). Sum from 0 to k to get the chance that at most k machines are cutting. For ten machines (script):

- with u = 0.3, the mean demand is 1.36 kW; 95 percent of the time at most 5 machines cut together (about 2.27 kW at the average machine size) and 99 percent of the time at most 7 (3.18 kW);
- with u = 0.5, the mean demand is 2.27 kW; 95 percent of the time at most 8 cut together (3.64 kW) and 99 percent of the time at most 9 (4.09 kW).

The independence assumption is false in a real works: people take breaks together, the same job runs through several machines in sequence, and a rush brings everyone to work at once. Use the table as a lower bound for the peak and add a margin (section 7.4). If every machine started together, the demand is the sum, 4.55 kW, and 5.45 kW if the largest machine needs twice its running power to start [UNVERIFIED factor of 2].

### 6.4 The result

In the invented example, even the summer wheel (1.41 kW) cannot carry the ten machines at u = 0.4 (mean 1.82 kW). In winter (0.57 kW) it carries about one machine of average size (0.455 kW) cutting at a time, and at freeze-up (0.21 kW) not even that. This is a typical finding: a works is limited by its source before it is limited by its machines. The decisions that follow are to run fewer machines at once, schedule the heavy cutting in the hours when the source is strongest, store energy (a raised pond, a flywheel), increase the source, or reduce the machine's load by sharper tools, lighter cuts and slower feeds (A09 ch 7; the baseline's rule: if the belt slips or the wheel slows, reduce depth first, then feed, then speed).

## 7. Planning the load on a shaft

### 7.1 Torque and shaft size

Torque T = P / omega. For a line shaft at 120 rpm, omega is 12.57 rad/s. Script results:

| Power at shaft | Speed | Torque | Torsion-only diameter | With 15 percent margin |
|---|---|---|---|---|
| 1000 W | 120 rpm | 79.6 N m | 27.3 mm | 31.4 mm |
| 2000 W | 120 rpm | 159.2 N m | 34.3 mm | 39.5 mm |
| 3000 W | 150 rpm | 191.0 N m | 36.5 mm | 42.0 mm |

The diameter comes from d = (16 T / (pi tau))^(1/3), with an allowable shear stress tau of 20 MPa [UNVERIFIED, deliberately low for a line shaft with keyways, shocks and an unknown steel]. This is a check on torsion alone. Bending between hangers, from the weight of the shaft and pulleys and from the belt pulls, usually governs for a long shaft; D05 ch 4 is the authority for sizing (the baseline's example bearing, 40 mm diameter, 100 mm long, carrying 2000 N, has a bearing pressure of 0.5 MPa, which the baseline puts within the 0.5 to 1.0 MPa allowable for a slow oiled line shaft [UNVERIFIED]). Put the biggest pulleys close to a hanger bearing. Support a shaft at a spacing set by its stiffness, and use a shaft no smaller than the 40 mm of the baseline example for any shaft that carries several belts.

### 7.2 Layout of a shaft

1. Run the shaft along the roof beams or the wall brackets in the direction of the flow (D09 ch 2). Put the source drive at one end or in the middle, not at the far end from the biggest load.
2. Put each machine so that its belt falls vertically or at a slight angle from the shaft, never horizontally long, and so that the belts do not cross the walkway.
3. Place every hanger on a solid beam, with a lined plain bearing or a salvaged rolling bearing (D05 ch 5), oiled from outside and out of reach of the belts (the baseline's weekly inspection: belts, line-shaft bearings, oil cups).
4. Allow a space on the shaft for a loose and a fast pulley for each machine that will be stopped separately, and for a brake near the source.
5. Draw the shaft and the machines on the plan to scale and write each pulley diameter and speed beside it.
6. Align the shaft by a string or a level (A07 ch 5) so that the bearings are in one line. A bent or misaligned shaft heats bearings and wears belts.

### 7.3 Run the shaft slowly and light

A line shaft at 100 to 150 rpm wastes little power and is easy to guard, but it needs large pulleys on machines that run fast. A shaft at several hundred rpm needs smaller pulleys but loses more power in bearings and belt slip and is harder to guard. The usual compromise is a slow main shaft with countershafts (section 9.2).

### 7.4 Margins

Run the works so that the mean demand is no more than about two thirds of the source's lowest dependable output [UNVERIFIED rule of thumb], and so that the peak (section 6.3 at 99 percent) is within the source's output plus any stored energy. Write the order of switching (heavy machines on a rota) on the wall so that people do not start the saw, planer and hammer together.

## 8. Flat belts

### 8.1 Why belts, and their limits

A flat belt transmits power by friction. It slips on overload, which protects the machine and loses power; it needs tension, which loads the bearings; it can be crossed, half-crossed or run on idlers (A05 ch 4 and D05 ch 6 for the construction, splices and maintenance). Leather belts are the baseline's choice: oiled with neat's-foot oil, with the baseline estimate of 4 to 6 m for a line-shaft drive and 1.4 m by 40 mm for a cone drive [UNVERIFIED].

### 8.2 Capstan ratio

On a pulley, the tight-side tension T1 and slack-side tension T2 are related by T1 / T2 = e^(mu theta), where mu is the friction coefficient between belt and pulley, theta the angle of wrap in radians, and e the base of natural logarithms (the same capstan law as the baseline's band brake). With mu = 0.30 for leather on iron [UNVERIFIED], the script gives:

| Wrap | T1 / T2 | Share of T1 that is effective pull |
|---|---|---|
| 120 degrees | 1.87 | 0.47 |
| 150 degrees | 2.19 | 0.54 |
| 180 degrees | 2.57 | 0.61 |

The effective pull Te is T1 minus T2, and the power is P = Te times belt speed v. A small pulley with a short wrap grips less, which is why the pulley with the smaller wrap sets the belt's power. Centrifugal tension, which reduces grip at high belt speed, is ignored here because belt speeds are low (section 8.3) [UNVERIFIED as to how low it can be ignored].

### 8.3 Belt speed

Belt speed v = pi D n / 60, with D the pulley diameter in metres and n in rpm. A pulley of 0.5 m on a 120 rpm shaft runs the belt at 3.14 m/s. Machine pulleys on countershafts run faster. The baseline implies cone-pulley belt speeds of a few metres per second; this chapter takes about 20 m/s as the upper limit for flat leather belts, beyond which each pulley and the belt need special checking [UNVERIFIED].

### 8.4 Width from the tension

Given power P and belt speed v, the effective pull Te = P / v. Then T1 = Te times r / (r minus 1), with r = e^(mu theta); T2 = T1 / r. The width w = T1 / (sigma t), with t the belt thickness and sigma the working stress. Worked example 2 (invented; sigma 2.0 MPa, thickness 5 mm, wrap 180 degrees, [UNVERIFIED stress, chosen low for a joined, old or wet belt]) from the script:

| Drive | Belt speed | Effective pull | T1 | T2 | Width needed | With 2 times working allowance |
|---|---|---|---|---|---|---|
| 1500 W, 300 mm pulley, 300 rpm | 4.71 m/s | 318 N | 522 N | 203 N | 52 mm | 104 mm |
| 750 W, 200 mm, 240 rpm | 2.51 m/s | 298 N | 489 N | 191 N | 49 mm | 98 mm |
| 300 W, 150 mm, 240 rpm | 1.88 m/s | 159 N | 261 N | 102 N | 26 mm | 52 mm |

The "2 times" allowance covers a poor joint, belt aging, wet conditions and starting surges [UNVERIFIED]. If the wrap on the small pulley is only 140 degrees, the 1500 W drive needs T1 of 613 N, a wider belt, or a larger pulley. The bearing load from a belt is T1 plus T2, here 725 N for the 1500 W drive: add it to the weight of the shaft when checking the bearing.

### 8.5 Belts in practice

- Keep tension just enough to avoid slip: an over-tight belt wears bearings and itself, a slack one slips and glazes. Use an idler or a tightener, never a boot or a hand on a running belt (the baseline: tension by idler, belt shifters for start and stop).
- Glaze, grease and wet reduce grip. Dress leather with neat's-foot oil and rosin, as the baseline directs, and keep belts away from the water of the wheel pit.
- Joints (lacing, glue, wire) are the weakest point and a ridge of metal can cut the pulley. Mark and check them.
- A belt runs toward the high side of a crowned pulley; make the pulleys with a crown of about 1.5 mm higher at the middle on a 60 mm face, as the baseline's example pulley does [UNVERIFIED].
- A belt that runs off is stopped by the machine's stop and re-set, never by hand.

## 9. Speeds and countershafts

### 9.1 Pulley ratio

The speed of the driven pulley = speed of the driver times (D driver / D driven). In a belt drive with slip, deduct about 2 percent for each belt [UNVERIFIED].

### 9.2 Countershafts

Worked example 3: the line shaft runs at 120 rpm and a machine wants about 600 rpm, a ratio of 5. With a 150 mm pulley on the machine, a single stage would need a 750 mm driver on the line shaft, which is large, heavy and a hazard. Divide the ratio over two stages of about 2.24 each. First pair: 500 mm on the line shaft to 224 mm on the countershaft gives 2.23 and 267.9 rpm. Second pair: 400 mm on the countershaft to 180 mm on the machine gives 2.22 and 595.2 rpm. With 2 percent slip on each belt the machine runs at about 571.7 rpm. If the machine needs 600 rpm to cut well, enlarge the second pair by about 4 percent, or accept the slower speed and measure the effect on the tool (A09 ch 7). Count the revolutions of the machine to check.

### 9.3 Belt length

For an open belt on two pulleys of diameters D and d at centre distance C, L = 2C + pi (D + d) / 2 + (D minus d)² / (4 C) (the baseline formula). For C = 3.0 m, D = 0.5 m and d = 0.224 m the belt is 7.144 m; for D = 0.4 m, d = 0.18 m it is 6.915 m. Cut the belt shorter than the calculated length by the stretch allowance, and lace it tight (about 1 to 2 percent, [UNVERIFIED]).

### 9.4 Cone pulleys

A cone pulley with several steps gives a range of speeds. For an open flat belt the length L must stay the same at every step, so the sum D plus d is a little larger on the extreme steps by (D minus d)² / (2 pi C), as the baseline gives. Make each step crowned and polished and fit a belt fork. The baseline also notes that a four-step cone alone cannot cut slowly or take heavy cuts, and that a back gear is needed for them (A09 ch 7).

## 10. Gearing the power: a note

Gears and chains are used where the speed ratio is large, where slip is not acceptable (timing of a feed, a clock, a screw-cutting lathe) or where a shaft is too close to the next for a belt. A gear pair of wood and iron may lose about 10 percent in friction [UNVERIFIED]; a worm drive loses 30 to 50 percent at low lead angles (the baseline's range) and should be avoided for a power train. Gear making is D05 ch 7; wooden gearing for water wheels is A05 ch 2. Guard every gear. Never run a gear without a cover while anyone can reach it.

## 11. Stopping and starting

### 11.1 Why stopping is the first design question

Each machine must be stoppable, by the person at it, without stopping the shaft, and without that person having to reach near a moving belt. The whole shaft must be stoppable from several places. If the person cannot stop the machine in the time it takes to be caught, the layout is wrong.

### 11.2 Loose and fast pulleys

Two pulleys of the same size sit side by side on the machine's drive shaft: the fast pulley is keyed and the loose pulley turns freely. A belt on the loose pulley does no work; a belt on the fast pulley drives. A belt fork, a hardwood guide on a lever, moves the belt from one to the other while it runs. The baseline calls this the single most useful line-shaft control. The belt is moved by the fork, never by a hand or a stick held close to the moving pulley. The loose pulley is oiled, as it turns whenever the shaft turns (and so wears and takes power: 20 W is the figure assumed for each idle belt in section 13.3).

### 11.3 Clutches

A cone clutch or a band clutch can start a machine gradually, and brake. Use cone clutches on machines with heavy flywheels (the baseline's example cone clutch of a small lathe has a calculated torque of 20.8 N m, [UNVERIFIED]). Friction clutch faces glaze, wear and slip; keep them dry and adjust them. A clutch that is not fully out turns the machine; do not rely on a clutch alone as the isolation for work on a machine (section 2, point 2).

### 11.4 Band brake and the capstan ratio

A band brake wraps a band around a drum. With mu = 0.3 and a wrap of 270 degrees (4.71 rad) the tension ratio is e^(1.41) = 4.11 (script, and the baseline's figure). A hand pull of 100 N on the slack end gives 411 N at the tight end; on a drum of 0.25 m radius that is a braking torque of (411 minus 100) times 0.25 = 77.8 N m. For a heavy line shaft, make the brake lever long, the band wide, the drum clean and dry, and test it each week with the shaft running light.

### 11.5 Emergency stops and guards

An emergency stop is a rope or lever within reach of the machine's operator that moves the belt fork to the loose pulley, and a second rope at the shaft that applies the brake or kicks off the main drive. Test every emergency stop weekly. Guards:

- a cage or a solid cover around each belt run and each pulley, with an opening to shift the belt only by a fork;
- a tunnel or a rail beneath every shaft that passes above a walkway;
- a cover on every set screw, key and coupling (a projecting set screw catches clothing);
- a guard on the flywheel and a rail around it;
- a lock or a pin on each belt fork that can hold the belt on the loose pulley while work is done.

### 11.6 How long a line shaft takes to stop

Worked example 4 (invented; I = 6 kg m² for the shaft with its pulleys, 120 rpm, omega 12.57 rad/s). The stored energy is 0.5 I omega² = 474 J. If the drive is disengaged and nothing brakes the shaft, the friction of the bearings (about 31 W idle, section 13.3, equal to a torque of 2.44 N m) stops it in I omega / T = 30.9 seconds at constant torque, and a real stop is longer because friction falls as the shaft slows. A brake of 20 N m stops it in 3.8 s; 50 N m in 1.5 s; 100 N m in 0.8 s. A person held in a belt is injured in the first second. The lesson is that an emergency stop must take the belt off the machine at once (the fork) and the line shaft needs a brake if people work near it. A rigid hard stop of 0.8 s may itself shock the belts and the gears; a brake of 50 N m is a reasonable compromise [UNVERIFIED].

## 12. Flywheels

A hammer, a punch or a shear takes a large amount of energy in a short stroke from a source that supplies only a small average power. A flywheel stores energy while the tool is idle and gives it up during the stroke. The fluctuation coefficient Cs is the fraction of mean speed by which the speed changes in a cycle. For energy per stroke E, the moment of inertia needed is I = E / (Cs omega²). Worked example 5 (invented): E = 400 J per stroke, Cs = 0.05, 30 strokes per minute (average power 400 times 30 / 60 = 200 W). Script results for a ring of mean radius 0.5 m:

| Flywheel shaft speed | Needed I (kg m²) | Ring mass | Rim speed |
|---|---|---|---|
| 120 rpm | 50.66 | 203 kg | 6.28 m/s |
| 240 rpm | 12.67 | 51 kg | 12.57 m/s |
| 360 rpm | 5.63 | 23 kg | 18.85 m/s |

So putting the flywheel on a faster countershaft cuts its mass sharply, which is why flywheels go on the fast shaft (the inertia needed falls with the square of the speed). But the rim speed then rises, and a cast-iron wheel has a limit. Taking 25 m/s as the rim limit [UNVERIFIED], the 0.5 m ring may not exceed 477 rpm, and half of that, 239 rpm, is the figure to design to; the 240 rpm row, at 12.6 m/s, is acceptable on that basis. Do not run a flywheel above the speed it was made for, never run a salvaged wheel without knowing its material and speed, and cast it with its spokes, hub and rim checked by a competent founder (D01, A09 ch 6). The flywheel with its source gives the stroke what it needs only if the source's average power equals the work done per second: a source below 200 W in this example cannot hold the speed, and the machine stalls.

## 13. Losses and idle draw

### 13.1 The chain of efficiencies

Each element between the wheel and the tool loses a share. Worked example 6 (invented efficiencies [UNVERIFIED]): wheel 0.60 (already in section 6.1), six plain bearings at 0.97 each, two belts at 0.96 each, and one wooden gear pair at 0.90. The delivered fraction of the water's power is 0.60 times 0.97^6 times 0.96² times 0.90 = 0.415. After the wheel, the share of the wheel's shaft power that reaches the tool is 0.691. So at the summer shaft power of 1.41 kW the tool gets about 976 W. The baseline's rule of adding 50 percent for losses between tool and source implies 0.667 delivered; the invented chain gives 0.691, which is close enough to support using the baseline's rule for rough planning. Each added belt or gear step lowers the figure; each extra bearing does too. Count the elements in your own chain.

### 13.2 What a line shaft costs just to turn

Worked example 7 (invented): a 10 m line shaft of 40 mm steel, with 150 kg of pulleys, at 120 rpm. The shaft's mass is 99 kg, so the dead load is (99 plus 150) times 9.81 = 2439 N. The journal speed is pi times 0.04 times 120 / 60 = 0.251 m/s. With a bearing friction coefficient of 0.05 [UNVERIFIED for oiled plain bearings] the idle friction power is 0.05 times 2439 times 0.251 = 31 W. If three belts pull with tensions summing to 500 N each, the bearing load rises to 3939 N and the friction power to 50 W.

### 13.3 The idle belt and the total

Each belt on a loose pulley, or each slack belt on a stopped machine, still drags a little; take 20 W each [UNVERIFIED], so 60 W for three. The total draw to turn the shaft with nothing cutting is about 91 W, which is 6 percent of the 1413 W summer wheel and 16 percent of the 565 W winter wheel. If a single machine of 0.4 kW is cutting, the shaft needs 510 W from the wheel, and 79 percent of the wheel's output is useful. If the machine is idle most of the day, the shaft's draw wastes the source: shut down shafts and belts that are not in use, take belts off the shaft ends that serve nothing, and group machines so that a shaft or branch can be stopped when unused.

### 13.4 Reducing the loss

Keep bearings aligned and oiled (but not over-oiled; oil drips on belts), keep belts at the right tension and dressed, keep pulleys clean, drive a small number of machines per shaft, and put the heaviest users near the source so that power does not pass through more bearings than necessary. Reduce speed by measured rather than guessed amounts. Measure the draw by running the source with no cuts and again with each machine in turn, and write each result in the notebook (D09 ch 5 machine log).

## 14. Electric distribution inside a works

### 14.1 When to use it

Electric drive allows a motor on each machine, so the long shaft and its belts are replaced by wire: less idle draw, easier layout, no shaft across the room, and machines that can be moved. The cost is a generator or a supply (D04 ch 6, A05 ch 9, A09 ch 8), motors, wiring, protection and the training to keep people safe. Salvaged motors, wire and switchgear are used where they exist (A09 ch 1 for hazards, A09 ch 8 for components). In a community that has a village network (D04 ch 8) the works connects to it; in one that has not, the works may have its own small generator driven by the wheel, which turns the line-shaft problem into a generator, a feeder and motors. This chapter does not design the electrical side; it gives the checks that decide whether the feeder is large enough.

### 14.2 Feeder drop and starting current

Worked example 8 (invented): a motor of 1500 W shaft power, efficiency 0.75 and power factor 0.8 on 240 V single phase draws I = 1500 / (0.75 times 240 times 0.8) = 10.4 A [UNVERIFIED efficiency and power factor]. Copper resistivity of 1.72 times 10^-8 ohm metre [UNVERIFIED as quoted]. Drop = I times 2 rho L / A (the 2 for the go-and-return wires). From the script:

| Wire (mm²) and run | Running drop | Running % of 240 V | Drop at 6 times current | Start % |
|---|---|---|---|---|
| 4 mm², 60 m | 5.37 V | 2.2 | 32.2 V | 13.4 |
| 6 mm², 60 m | 3.58 V | 1.5 | 21.5 V | 9.0 |
| 4 mm², 120 m | 10.75 V | 4.5 | 64.5 V | 26.9 |

A start current of six times the running current (62 A here) is a common assumption for a motor started directly [UNVERIFIED]; the voltage sags at starting and may stall the motor or dim every light in the works. The cure is a thicker wire, a shorter run, a starter that limits the current, or a motor started with its machine unloaded (loose pulley, clutch out). The breaker or fuse must let the starting surge pass and still open on a fault; its choice and the ladder of protection are in D04 ch 2 section 12 and ch 8 section 13, and the choice of wire in D04 ch 2 section 7. Earth every motor frame and bond the machines (D04 ch 8 section 12). Keep motors and switches out of dust and wet, or in housings made for them.

### 14.3 Mixed works

A works may run a line shaft for the big machines near the source (saws, hammers, a lathe) and electricity for the distant or movable ones (lighting, a drill, a pump). A generator driven by the shaft takes power from it: add the load to the budget (section 6) and the generator's losses.

## 15. Engine and steam sources (planning only)

Where water power is absent or fails in winter, an engine or a steam plant may drive the shaft. The baseline (R21) states the key rules: a steam engine can drive a line shaft, but boilers are the most dangerous machines in the shop, and no one builds one without a daily-tested safety valve, a water-level gauge with a second check cock, a hydrostatic proof test with water, never air, at 1.5 to 2 times working pressure, and a trained attendant; the first boilers are kept below about 100 kPa gauge, with a governor to hold the shaft speed [as stated in the baseline; all of it [UNVERIFIED] here]. Full rules are in A05 ch 10, which this chapter does not repeat. Fuel arithmetic for planning (script, invented): with wood at 15 MJ/kg and an overall thermal-to-shaft efficiency of 4 percent (both [UNVERIFIED]) each shaft kilowatt-hour costs 6.0 kg of wood; a 2 kW shaft for 10 hours burns about 120 kg of air-dry wood a day, and a 5 kW shaft about 300 kg. A fuel supply of that size in a hard winter is itself a labour budget (A05 ch 5, A02). The steam can also heat the works in winter, which improves the balance (the baseline's remark). Engines on petrol or diesel are covered in A05 ch 10; their fuel is limited (D07 ch 9), and exhaust gas needs ventilation: never run an engine in a closed room (A05 ch 5 for carbon monoxide).

## 16. Winter and central Alberta practice

- Plan the budget for the cold months (section 6.1). Water-power output is lowest when the works needs most heat and light.
- Keep a wheel-pit and a tailrace clear of ice by the rules in A05 ch 2; never force a frozen wheel to start.
- Warm leather belts before the first run of the day; dress them with neat's-foot oil; run the line shaft at low load for 10 to 15 minutes to warm the bearings and the oil (the baseline's pass-3 note) [UNVERIFIED as to the times].
- Use thinner lubricant in the cold (a mix of neat's-foot oil and a little rendered tallow, as the baseline suggests) and warm the can.
- Stiff, frozen belts crack when forced; do not throw them on a fast pulley cold.
- Short winter days: light the shaft and belts so that guards and clearances can be seen, and do not leave a belt in shadow.

## 17. Procedure: planning and commissioning a works power system

1. **Measure the source** through the year (A05 ch 1) and write the minimum dependable power (section 6.1).
2. **List the machines** and their running powers; measure each if possible (section 6.2).
3. **Estimate the demand** with diversity and a margin (sections 6.3, 7.4). If demand exceeds supply, reduce machines, add storage or add source before building further.
4. **Plan the shaft** on the plan with machines, flow and walkways (section 7.2, D09 ch 2).
5. **Size the shaft, bearings and hangers** by D05 ch 4 and 5 and check the supports (A06, D05 ch 2).
6. **Choose pulleys and countershafts** for each machine speed (section 9) and check belt widths (section 8.4).
7. **Design the controls**: loose and fast pulleys, forks, band brake, emergency stop ropes and guards (section 11).
8. **Build, align and guard** before any belt is fitted. Run the empty shaft by hand, then slowly with no belts.
9. **Commission in order**: run the empty shaft for one hour; check bearings by hand for heat; add one belt and one machine at a time; test every stop and brake; measure the draw with nothing cutting and with each machine in turn.
10. **Write the rules**: switching order, who may start the source, lockout points, daily and weekly inspection (section 18), emergency stop test, and a map of the guards.
11. **Train the workers** at each machine (D09 ch 7) before they work alone.
12. **Review** each year: the demand against the source, the losses against section 13, and the injuries and near misses (D09 ch 6).

## 18. Inspection and maintenance

Daily: walk the shaft; look and listen for hot or noisy bearings; check guards in place; check belts for fraying, slip marks and joints; oil as the schedule says; test the emergency stop at the start of the shift; read the previous day's log. Weekly: inspect belts and line-shaft bearings, check hanger bolts and the beams they bear on; test the brake with the shaft running light; refill oil cups; check keys and set screws; check pulley alignment by a string. Monthly: measure the idle draw and compare with the log; inspect the flywheel for cracks; check the pulley crowns. Yearly: rebuild or replace leather belts; examine journals and bearings, and re-line as needed (D05 ch 5); check the shaft for straightness and cracks; inspect the building supports; review the power budget. Keep a log of each belt, bearing and brake (D09 ch 5).

## 19. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Belt slips | Slack, glazed, wet or greasy belt; small wrap; overload | Tighten by idler, dress belt, enlarge small pulley, reduce depth of cut |
| Belt runs off | Misaligned pulleys, no crown, uneven tension | Stop; re-align shaft and pulleys; add crown |
| Belt cracks | Cold or dry leather, small pulley | Oil, warm; use larger pulley |
| Belt joint fails | Poor lacing, overload | Re-make joint; reduce load |
| Bearing runs hot | No oil, misalignment, dirt, over-tight belt | Stop and cool; clean and oil; re-align; ease tension |
| Shaft vibrates or knocks | Loose key or hanger; bent shaft; unbalanced pulley or flywheel | Stop; tighten; check straightness; balance |
| Wheel slows with load | Source short | Run fewer machines; schedule heavy work; reduce cuts |
| Shaft will not stop | No brake, brake glazed, weak band | Fit and test brake; clean; use a longer lever |
| Belt fork binds | Dry guide, bent arm | Oil; re-set; replace |
| Motor will not start under load | Voltage drop in feeder | Shorter or thicker wire; unload the start |
| Motor or wire hot | Overload, poor joint, undersized wire | Stop; reduce load; D04 ch 2 and ch 8 |
| Flywheel wobbles | Loose on shaft, cracked, unbalanced | Stop at once and inspect; replace if cracked |
| Winter output drops | Low flow, ice, cold lubricant | Plan for it; section 16 |

## 20. Quick-reference table

| Question | Formula or number | Section |
|---|---|---|
| Wheel power | P = 1000 g Q H eta (g 9.81) | 6.1 |
| Torque | T = P / omega; omega = 2 pi n / 60 | 7.1 |
| Torsion-only shaft diameter | d = (16 T / (pi tau))^(1/3), tau 20 MPa | 7.1 |
| Belt speed | v = pi D n / 60 | 8.3 |
| Capstan ratio | T1 / T2 = e^(mu theta), mu 0.3 | 8.2 |
| Effective pull | Te = P / v = T1 minus T2 | 8.4 |
| Belt width | w = T1 / (sigma t), sigma 2 MPa, t 5 mm; double for safety | 8.4 |
| Driven speed | n2 = n1 D1 / D2, minus 2 % per belt | 9.1 |
| Open belt length | L = 2C + pi (D + d) / 2 + (D minus d)² / (4C) | 9.3 |
| Stop time | t = I omega / T_brake | 11.6 |
| Flywheel inertia | I = E / (Cs omega²) | 12 |
| Chain efficiency | product of element efficiencies | 13.1 |
| Idle friction | P = mu W v_journal | 13.2 |
| Feeder drop | I times 2 rho L / A | 14.2 |
| Steam wood per shaft kWh | about 6 kg (4 %, 15 MJ/kg) | 15 |
| Always | guards on every belt and shaft; stop and lock before work | 2 |

## 21. Figure list (for the illustrator)

- D09-F18: a plan and elevation of a line shaft in a workshop: hangers, pulleys, belts, the fork and loose pulley, the brake, and the guarded walkway.
- D09-F19: the capstan ratio: a belt over a pulley with T1, T2 and the wrap angle.
- D09-F20: a two-step countershaft drive with the diameters and speeds of worked example 3.
- D09-F21: loose and fast pulleys with a belt fork; the belt on each side.
- D09-F22: a bar chart of source power in summer, winter and freeze-up against the demand at u = 0.4.
- D09-F23: a band brake with the lever, the band and the tension ratio.
- D09-F24: a flywheel on a countershaft with a punch, and a table of mass against speed.
- D09-F25: the efficiency chain from wheel to tool as a column of boxes with fractions.

## 22. Verification notes and sources

- Re-run this session: all numbers in sections 6 to 15 by `calc/ch03_calc.py` (output `calc/ch03_calc.out.txt`). Baseline values re-used: band-brake ratio 4.11 (matches the baseline's 4.1), belt-length formula, bearing example 0.5 MPa (hand check: 2000 / (40 times 100) = 0.5).
- Baseline text folded: `central-alberta-library/v09-c02-steel-machine-tools.md` sections 6.6 and R15 and R21; `v09-c02-steel-machine-tools-pass2-addendum.md` (cone pulleys, 50 percent losses, clutches and belt shifters, band brake, worm drive efficiency); `v09-c02-steel-machine-tools-pass3-addendum.md` (cold-weather lubricants and belts, belt guards and emergency stops).
- Assumptions, all [UNVERIFIED]: stream flows and head; wheel efficiency 0.60; machine powers; independence of machine use; the 2 times starting factor; allowable shear stress 20 MPa; leather friction coefficient 0.30; belt working stress 2.0 MPa and 5 mm thickness; the 2 times belt allowance; belt speed limit 20 m/s; slip of 2 percent; the bearing, belt and gear efficiencies; journal friction 0.05; idle belt drag 20 W; flywheel Cs 0.05 and rim limit 25 m/s; moment of inertia 6 kg m²; the 6 times starting current, the motor efficiency 0.75 and power factor 0.8, resistivity 1.72e-8; wood 15 MJ/kg and 4 percent thermal efficiency; the two-thirds margin rule; all warm-up times.
- Cross-references to A05 ch 4 and ch 10, D05 ch 1, 2, 4, 5, 6 and 7, D04 ch 7, A06 and D09 chapters 5 and 6 are to chapters that were planned and may not yet be written; they were not read for numbers. D04 ch 1, 2 and 8 exist and were read for their section structure only.
- No web lookup was made for this chapter. Not done: any trial, any measurement of a real line shaft, belt or flywheel, a second-person calculation re-run, specialist review (mechanical engineer, safety officer, electrician), print proof.

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
