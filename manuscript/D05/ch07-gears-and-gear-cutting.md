# D05 Chapter 7: Gears and gear cutting

Volume D05 Mechanical Engineering and Precision Manufacturing. Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run and are listed in section 22. Every worked number was computed by `manuscript/D05/calc/ch07_calc.py` (output beside it as `ch07_calc.out.txt`; items are cited as G1, G2 and so on).

Cross-references: D05 ch 1 (shop safety, guarding, lock-out), D05 ch 3 (measuring, fits, dividing and screw tools), D05 ch 4 (shaft, key and bending-stress arithmetic), D05 ch 5 (bearings that must hold gear centres), D05 ch 6 (belts and chains, the alternative to gears), D05 ch 8 (the change-gear train for screw cutting), D05 ch 9 (lathe and drill that will carry the dividing head), D05 ch 12 (machine log, fault-finding), A05 ch 2 (wooden gearing for a water mill), A07 ch 2 (machines, ratios and tooth force), D01 ch 11 (edge tools and cutting tools made in the forge and shop). Region: wood swells and shrinks with damp, and grease stiffens in cold; section 14 gives the cold-weather points. The rest is place-independent.

## Purpose and when to use this chapter

A gear is a wheel with teeth. A pair holds an exact speed ratio with no slip, in a small space, and passes large torque between shafts: a water wheel at 8.8 rpm is tied to a millstone at 147 rpm, a lathe leadscrew to its spindle, a hand drill or winch to its crank. This chapter covers ratio, module and tooth proportions for spur, bevel and worm gears (sections 4 to 6); tooth strength (7); wooden cog gearing (8); laying out and cutting iron teeth by hand, dividing head and form cutter (9 to 12); and backlash, centres, lubrication and guarding (13 to 15). Use it to make or repair a train, to judge a salvaged gear, or to build the change-gear set of ch 8. A maker's rating beats this chapter. Nothing here is for lifting people, vehicles or weapons.

## 1. Warnings first

1. **Gears pull in and crush.** A mesh takes fingers, sleeves and hair in a fraction of a second and cannot be stopped by hand; a stalled train holds many times the input torque (G16). **Guard every mesh with a closed cover**, not an open frame (ch 1 section 9). No train runs unguarded, even to test it.
2. **Stop, lock out and wait for it to stop turning** before you touch, oil or adjust (ch 1 sections 7 and 11). Where water or wind drives the gear, tie the gate or brake and chain the wheel (A05 ch 2).
3. **A wheel or stone can stall with enormous torque behind it.** The first stage carries the most. Keep out of the plane of a loaded gear, and build a deliberate weak link, a wooden cog or shear pin, that is cheaper than the shaft (ch 4 section 8.3).
4. **Cutting teeth is dangerous.** A milling cutter or saw can catch a sleeve or throw a chip. Wear eye protection, tie hair, remove rings and gloves, and never clear chips from a turning cutter by hand (ch 1).
5. **Heavy gears injure the back.** A 600 mm cast gear may weigh over 50 kg [UNVERIFIED]; use a hoist or two people (ch 1 section 12).
6. **Cast and hardened gears shatter.** Ring-test cast gears (ch 1 section 6.2), never run a gear with a chipped tooth under load, and do not weld cast teeth or harden unknown steel in a rush (D01 ch 10).
7. **Flour and dust** around mill gears can explode; keep dust down and sparks off the mesh (A05 ch 2).
8. **No lifting people, vehicle drive trains, brakes or weapon content.**

## 2. Prerequisites and cross-references

- D05 ch 1 (guards, lock-out), ch 3 (measuring, fits, shrink fits), ch 4 (shaft, key and bending stress), ch 5 (the gear's separating force is part of the bearing load). A05 ch 2 for the mill train re-run in section 8; A07 ch 2 section 13 and ch 3 for first tooth-force and chord arithmetic; D01 ch 10 and 11 for cutters and heat treatment.
- Item 059 of `development/MECHANICS-001.md` sets the ratio model: two cardboard discs with evenly spaced marked teeth, or recovered gears on supported shafts, turned slowly by hand while counting turns. A 12-tooth driver and 36-tooth driven gear give one output turn per three input turns, in the opposite direction (G1). The cardboard markings are educational, not a working profile; keep fingers clear.
- Item 060 of `development/MECHANICS-002.md` sets the peg model: equal divisions on two discs, 12 and 24 for a 2:1 demonstration (G1), rounded pegs, adjustable spacing, turned slowly and unloaded while checking interference. Peg geometry is not a validated conjugate profile. Use both models as a first lesson before cutting metal.

## 3. Materials, tools and quantities

Running example for sections 9 to 11: **one spur pair, module 2, 20 and 40 teeth, 20 mm face, centres 60 mm, in mild steel or cast iron** (G2).

| Item | Quantity | Notes and substitutes |
|---|---|---|
| Gear blanks | 2: 44 and 84 mm outside diameter, 20 mm thick | Mild steel bar or cast iron; wood for section 8 |
| Mandrel | 1 | Close fit in the bore (ch 3) |
| Dividing head or index plate | 1 | 40:1 worm head, or a made plate (section 10) |
| Form cutter | 1 per tooth-number range | Bought, or a fly cutter filed to a template (11.2) |
| Milling machine, or lathe with milling attachment | 1 | Or hacksaw, files and template |
| Dividers, scriber, punch, vernier, micrometer, 2 mm pins | 1 each | Layout and checks (ch 3) |
| Cutting oil or tallow; gear grease | small | Never dry-cut steel at speed |
| Closed guard, sheet metal or planking | 1 | Section 15 |
| Dry straight-grain hardwood (oak, maple, hornbeam) | for cogs | Section 8 |

## 4. Principles

### 4.1 Ratio, speed, torque and direction

For a driver with N₁ teeth meshing a driven gear of N₂: n₂ = n₁ N₁/N₂ and torque₂ = torque₁ (N₂/N₁) η, with η the mesh efficiency. The ratio counts teeth, not diameters. A 12:36 pair is 3:1; at 60 rpm the output is 20 rpm (G1). With 20 N m at 300 rpm and η 0.94 over two stages, 3:1 gives 56.4 N m at 100 rpm, 6:1 gives 112.8 N m at 50 rpm and 10:1 gives 188 N m at 30 rpm (G16). External gears reverse direction; an idler restores it without changing the ratio. Compound trains multiply ratios: 65/16 × 33/8 = 16.76 (G9). Power is constant less losses: you trade speed for torque.

### 4.2 Pitch, module and diametral pitch

Meshing gears must have equal tooth size, given as circular pitch p, **module** m = p/π (metric, D = m N), or diametral pitch DP = 25.4/m (inch). G3: 8 DP is module 3.175, 10 DP is 2.54, 12 DP is 2.117, 16 DP is 1.587, 20 DP is 1.27. A module 2.5 gear does **not** mesh with a 10 DP gear (2.54) over more than a few teeth. Mill gears are traditionally given a pitch in mm (A05: 90 and 80 mm), module 28.6 and 25.5 (G9); D = N p/π.

### 4.3 Tooth proportions, 20° full depth

For the standard tooth with pressure angle α = 20° (G2):

| Quantity | Formula | m = 2, N = 20 (G2) |
|---|---|---|
| Pitch diameter D | m N | 40.0 mm |
| Outside diameter dₐ | m (N + 2) | 44.0 mm |
| Root diameter d_f | m (N − 2.5) | 35.0 mm |
| Addendum | m | 2.0 mm |
| Dedendum | 1.25 m | 2.5 mm |
| Whole depth h | 2.25 m | 4.50 mm |
| Tooth thickness at pitch circle | π m / 2 | 3.14 mm |
| Base circle diameter | D cos α | 37.59 mm |
| Centre distance, pair 20 and 40 | m (N₁ + N₂)/2 | 60.0 mm |

Pressure angle 20° is the modern standard; old gears may be 14.5°, which will not mesh with a 20° gear [UNVERIFIED]. **Measure a salvaged gear before trusting it**: count the teeth, measure the outside diameter, compute m = dₐ/(N + 2) and compare with standard modules (1, 1.25, 1.5, 2, 2.5, 3, 4, 5 mm); a result such as 2.07 means wear or an inch gear.

### 4.4 The involute and why it is used

The standard flank is an **involute**: the curve traced by the end of a taut string unwound from the **base circle**. Involute gears keep a constant speed ratio even if the centres are slightly wrong (G12); the teeth roll rather than rub. Peg gears, cycloidal wooden cogs and cardboard models are only roughly involute: the ratio ripples during each mesh and the gears are noisier, which is acceptable for slow machines.

For a template, m = 2, N = 20: base radius 18.794 mm, pitch radius 20.0, tip radius 22.0, root radius 17.5 (G10). Half thickness of the tooth at radius r: 1.754 mm at the base circle, 1.569 at 20.0 (pitch), 1.204 at 21.0, 0.695 at the tip 22.0 (G10). Below the base circle the flank is a radial line with a fillet. Cut the template from sheet and check it against the file or cutter profile with a light behind.

### 4.5 Minimum teeth and undercut

Cut with a basic rack, a pinion with too few teeth is **undercut** at the root (the tooth gets thin and weak): the minimum for a 20° tooth without correction is z = 2 / sin²α = 17.1, i.e. 17 teeth (G4). For 14.5° it is 32; for 25° it is 11. Use **at least 17 teeth for a 20° pinion**. Fewer are possible with a long-addendum pinion, but that needs specialist help.

### 4.6 Contact ratio and hunting tooth

The average number of tooth pairs in contact should exceed 1.2; for the 20/40 pair it is 1.64 (G11). When tooth counts share no common factor (gcd = 1), every tooth meets every other in turn and wear spreads evenly: the **hunting tooth** rule of the mill. 65 with 16 and 33 with 8 both have gcd 1 (G9). In a wooden train add or remove a cog to get this; for a cut steel pair it does not matter.

## 5. Kinds of gear

- **Spur:** straight teeth, parallel shafts, no end thrust; simplest to cut; noisy at speed.
- **Helical:** angled teeth, smoother and stronger but with side thrust (ch 5 thrust bearing); needs a universal dividing head; leave for a later shop.
- **Bevel:** for shafts that meet, usually at 90°. Pitch cone angles δ₁ = atan(N₁/N₂), δ₂ = 90° − δ₁: for 20:40, 26.57° and 63.43°; a 1:1 mitre pair is 45° each. With m = 3 the 20:40 pair has pitch diameters 60 and 120 mm and a cone distance of 67.1 mm (G13). Cut with a form cutter on a tilted head (11.3) or file to a template; provide a thrust collar behind the pinion.
- **Worm and wheel:** ratio = wheel teeth / starts, 30:1 for a one-start worm on 30 teeth (G14). With m = 4 and a 40 mm worm, lead 12.57 mm, lead angle 5.71°, wheel 120 mm, centres 80 mm (G14). Efficiency η = (cos α − μ tan λ)/(cos α + μ cot λ): 0.48 at μ = 0.10 and 0.65 at 0.05 for one start; 0.64 for two; 0.76 for four (G14). A worm holds a load only if μ exceeds tan λ; at 5.71° tan λ = 0.100, so the example does **not** reliably hold. **Never rely on a worm to hold a load**; fit a pawl or brake on anything that can fall (ch 2). Expect heat: use good oil.
- **Rack:** a gear of infinite diameter, tooth pitch π m; a 20-tooth m = 2 pinion moves it 125.7 mm per turn.

## 6. Sizing a gear

Pick the module from the tooth load (section 7); a first guess is 0.1 to 0.15 of the shaft diameter [UNVERIFIED]. Face width 8 to 12 m [UNVERIFIED]: 24 to 36 mm for m = 3 (G8); a wider face needs shafts parallel to the tolerance of 13.1. Pinions: at least 17 teeth in steel (4.5), at least 8 staves for a lantern nut. Keep a spur stage under about 6:1 [UNVERIFIED]; use two stages for 10:1.

## 7. How strong is a tooth?

### 7.1 Lewis check

A tooth is a cantilever. The classic **Lewis** relation for the bending stress at the root is

σ = F_t / (K_v b m Y),

where F_t is the tangential force at the pitch circle (F_t = 2T/D, with T the torque), b the face width, m the module, Y a form factor depending on tooth number and K_v a speed factor. Planning forms [from general knowledge, UNVERIFIED]: Y = 0.154 − 0.912/N for the 20° full-depth tooth, and K_v = 3.05/(3.05 + v) for v the pitch-line speed in m/s (Barth). Y rises with N: 0.078 at 12 teeth, 0.100 at 17, 0.108 at 20, 0.131 at 40, 0.145 at 100 (G8).

**Worked example (G8).** Gear m = 3, N = 20 (D = 60 mm), face b = 30 mm, torque 50 N m at 100 rpm. F_t = 2 × 50/0.060 = 1667 N; v = 0.314 m/s; K_v = 0.907. Then σ = 1667 / (0.907 × 0.030 × 0.003 × 0.1084) = 188 MPa. That is **far too high** for plain steel or cast iron [allowables are UNVERIFIED planning figures: oak 10, cast iron 35, mild steel 80 MPa, including a margin]. The load the same gear can carry:

| Material | Allowable (MPa) | Max tangential load | Max torque | Power at 100 rpm |
|---|---|---|---|---|
| Oak | 10 | 88 N | 2.7 N m | 28 W |
| Cast iron | 35 | 310 N | 9.3 N m | 97 W |
| Mild steel | 80 | 708 N | 21.2 N m | 222 W |

The 50 N m demand is more than twice the capability of the steel gear: make the gear module 5 or the face wider, or use a larger pinion (the force falls as D grows). **A bigger module is the strongest remedy**: at the same face and tooth count the torque capacity rises roughly as m².

### 7.2 Rules for a safe design

1. Size for the **stall torque** of the driver, or fit a slip clutch or shear pin (ch 4, ch 6).
2. Check the **pinion**: fewer teeth, lower Y, more loading cycles.
3. Lewis covers breaking only; an unlubricated gear can still wear out in weeks.
4. Use a safety factor of at least 3 on yield for steady load and 5 for shock [UNVERIFIED]; the planning allowables above already include margin.

## 8. Wooden cogs and mill gearing

### 8.1 The mill train (A05 ch 2)

Re-run of the A05 train (G9): pit wheel 65 teeth, pitch 90 mm, pitch diameter 1862 mm, 8.8 rpm; wallower 16 teeth, 458 mm, ratio 4.0625, 35.75 rpm; great spur wheel 33 teeth, pitch 80 mm, 840 mm; stone nut 8 staves, 204 mm, ratio 4.125, 147.5 rpm. Total 16.76:1. At P = 765 W the torque is 830 N m and the force at the pit wheel pitch circle is 892 N, pitch speed 0.858 m/s (G9). Centres: (1862 + 458)/2 = 1160 mm and (840 + 204)/2 = 522 mm, trimmed by chalk test (13.3).

### 8.2 Cog strength

A cog 40 mm thick (0.45 of 90 mm), 120 mm wide, projecting 63 mm, loaded at the tip with 892 N has a bending stress of 1.76 MPa; at three times the load (A05's shock factor) 5.27 MPa (G9). Against an oak modulus of rupture of about 105 MPa (A05, from a secondary summary of US Forest Products Laboratory data; [UNVERIFIED] here) the margins are 60 and 20. The weak point is the **mortise and peg**, and wear; decayed, wet or knotted wood is weaker. Proportions: thickness 0.45 p, projection 0.7 p, face 1.3 to 2 p [UNVERIFIED, from A05]: for p = 90 mm, 40, 63 and 117 to 180 mm (G18).

### 8.3 Making a cog wheel

1. Build the rim from felloes halved and pegged to the arms (A06 vol 6 ch 1 for timber).
2. Strike the pitch circle with a trammel and step the pitch with dividers, using the chord c = D sin(180°/N): 89.96 mm for the pit wheel (65 on 1862 mm), 89.43 mm for the wallower, 77.95 mm for the nut (G6). Adjust until the steps close with no gap.
3. Cut snug, slightly tapered mortises; shape the cogs to a template (rounded arc, or cycloid); make one more than needed; use one tree and one drying.
4. Fit, drive the pegs, trim every cog to one height.
5. Dry-run the train by hand crank before water is let in: chalk contact, and count 16.76 stone turns per wheel turn within 1 % (A05 ch 2).

A **lantern pinion** (staves between two discs) tolerates dust and is cheap for the stone nut. A **peg gear** (item 060) is a rough first tooth.

## 9. Cutting an iron gear by hand

### 9.1 Layout

1. **Turn the blank** to the outside diameter m (N + 2): 44.0 mm for the 20-tooth, 84.0 mm for the 40-tooth (G2). Bore to a fit on the mandrel (ch 3).
2. **Mark the pitch circle** and the root circle with the scriber on the face. For the 20-tooth: pitch dia 40.0, root dia 35.0 mm.
3. **Divide** the pitch circle with dividers: the chord for 20 teeth is 40 sin 9° = 6.26 mm, against an arc of 6.283 (G6). Mark each division with a light punch; step twice round to check.
4. **Template.** Cut a template from sheet to the profile of section 4.4. File each tooth to the template.

### 9.2 Cutting and filing

Saw a slot to root depth between marks (hacksaw in a jig); file the flanks to the template on the push stroke, checking each tooth against a light; round the tips; try the gear against a master with blue on one flank, and look for bearing spread across the tooth. Hand cutting suits slow, light work and gives noise and speed ripple. **Do not use hand-cut gears for screw cutting** (ch 8): a tooth error becomes a thread pitch error.

## 10. Dividing: how to space the teeth

A dividing head turns the blank by a 40:1 worm and wheel, so for N divisions the handle turns **40/N** (G6):

| N teeth | Handle turns | Plate setting |
|---|---|---|
| 20 | 2 | 2 turns |
| 24 | 1 2/3 | 1 turn and 2/3 of a circle |
| 30 | 1 1/3 | 1 turn and 1/3 of a circle |
| 36 | 1 1/9 | 1 turn and 2 holes on the 18-hole circle |
| 48 | 5/6 | 15 holes on the 18-hole circle |
| 17 | 2 6/17 | 2 turns and 6 holes on the 17-hole circle |
| 65 | 8/13 | 8/13 of a circle on a 13-hole or 39-hole circle |

For angles, handle turns = angle/9 (G6). The circle numbers are typical plates [UNVERIFIED]; use those on your plate. **Always turn the handle one way**; if you overshoot, back up a turn and approach again to remove worm backlash. Without a head, drill a steel index plate with N holes by the layout method of section 9.1 and pin it to the spindle with a spring detent: its accuracy is that of its drilling (a 0.1 mm error at a 100 mm radius is 0.057°). A tooth displaced 0.05 mm on a 40 mm pitch circle is 0.14°; check the pitch with pins across several teeth (ch 3) and by running against a master.

## 11. Form cutters and milling

### 11.1 Choosing a cutter

An involute **form cutter** is made for one module and a **range of tooth numbers**: the true profile changes with N, so one cutter serves a band. A common eight-cutter set (recalled) uses No. 1 for 135 teeth to a rack, No. 2 for 55 to 134, No. 3 for 35 to 54, No. 4 for 26 to 34, No. 5 for 21 to 25, No. 6 for 17 to 20, No. 7 for 14 to 16, and No. 8 for 12 to 13 teeth [UNVERIFIED]. For the 20-tooth and 40-tooth examples: a No. 6 and a No. 3 cutter at module 2. Cutters are made for a given module: do not cut module 2 teeth with a module 2.5 cutter.

### 11.2 Making a fly cutter

Draw the tooth-space profile full size from the template of 4.4 for the smallest tooth count the cutter serves. Forge and file a high-carbon tool blank to it with relief behind the edge (D01 ch 11), harden and temper (D01 ch 10), and mount it as a single tooth in a holder on the arbor. Run slowly with a slow feed: the surface is rougher than a multi-tooth cutter gives, but it can cut a usable gear where no cutters exist.

### 11.3 The milling sequence

1. Mount the blank on a mandrel between head and tailstock, true to 0.02 mm (ch 3).
2. Set the cutter on the centre line by a trial mark, split.
3. Cut the full depth 2.25 m = 4.50 mm in two or three passes (G5).
4. Cut one space, index, cut the next; go once round, then try the gear on a master. Errors add up at the last tooth.
5. Check the chordal thickness: m = 2: 3.138 mm at a chordal addendum 2.062 mm for N = 20; 3.141 and 2.031 for N = 40; m = 3, N = 17: 4.706 and 3.109 (G5). Trim if over by more than 0.05 mm.
6. Time: 40 teeth, three passes, 20 mm face, feed 30 mm/min [UNVERIFIED] is about 2 hours of cutting (G19).

For **bevel gears** tilt the head to the cone angle and choose the cutter for the virtual tooth number N/cos δ; file the ends to the cone [UNVERIFIED method].

### 11.4 Worms and wheels

The worm is cut on the lathe like a thread, lead L = π m × starts (12.57 mm for m = 4), with a tool shaped like a rack tooth (ch 8). The wheel is cut with a hob, or fed against the worm itself used as a cutter with abrasive and oil until it fits. [General knowledge, UNVERIFIED; not attempted.]

## 12. Casting a gear

A gear can be cast from a pattern with a machining allowance on the rim, bore and tooth faces (ch 10), then milled or filed. As-cast teeth are acceptable only for slow, light work. Vent the mould and keep it dry (ch 1).

## 13. Mounting, centres and backlash

### 13.1 Centre distance

The centre distance must be m (N₁ + N₂)/2 with an error of only a few hundredths of a millimetre for cut gears. Set it with **feeler gauges** or a pair of pins between the shafts and lock the bearing blocks (ch 5). **Check the shafts are parallel** to within about 0.05 mm per 100 mm of face width [UNVERIFIED], by measuring the centre distance at both ends of the gear.

### 13.2 Backlash

**Backlash** is the free movement of one gear with the other held. Some is necessary (oil film, thermal growth, small errors); too much hammers the teeth. A rule of thumb is 0.04 to 0.06 m [UNVERIFIED]: 0.08 to 0.12 mm for m = 2, 0.12 to 0.18 mm for m = 3 and 0.20 to 0.30 mm for m = 5 (G12). For a pair with a pressure angle of 20° a centre error Δa changes the backlash by 2 Δa tan α: 0.05 mm gives 0.036 mm, 0.1 mm gives 0.073 mm, 0.5 mm gives 0.364 mm (G12). Measure it with a dial indicator on a tooth or a feeler between the teeth, or by squashing a piece of **solder or lead wire** through the mesh and measuring its thickness.

### 13.3 Chalk and blue test

For wooden and heavy gears, **chalk** the teeth of one wheel and turn the train by hand: the marks on the other should be even over the face and centre on the flank. High at the tips means the centres are too close; at the roots, too far; heavy at one end of the face means the shafts are not parallel. Adjust the bearing and repeat (A05 ch 2).

### 13.4 Shaft and key

Key the gear (ch 4 section 8) with a set screw over a flat, or shrink-fit a heavy one (ch 3 section 9). A loose gear hammers its key.

## 14. Lubrication and cold weather

- Grease slow open gears (tallow with a little graphite); oil fast closed gears in a bath where teeth dip about two tooth depths. Apply a brush at rest, or at the leaving side of the mesh, never at the nip.
- Keep oil off wooden cogs, which it softens; use a little tallow or leave dry (A05 ch 2).
- In central Alberta grease stiffens below about −20 °C [UNVERIFIED]: use thin winter oil, warm the case, start light (ch 5 section 12). Cast gears are brittle cold. Wood shrinks in dry cold, loosening cogs, and swells in a thaw; check pegs in spring.
- Chips and dirt cut teeth: prefer a closed case with drain and breather.

## 15. Guarding and safe running

1. Cover every mesh with a closed guard of sheet or planking, fixed by screws that need a tool, with no finger reach to the nip (ch 1 section 9). Interlock with the starter, or hang the lock-out tag on the guard (ch 1 section 11).
2. Lock out before oiling, adjusting centres, replacing a cog or clearing chips; never reach in while coasting.
3. Test by hand, then empty, then loaded in stages, feeling bearings for heat (ch 5).
4. Know the stall point; the first stage carries full driver torque (G16). Put the weak link where you can reach and replace it.
5. Rim speed v = π D n/60: 3.14 m/s for 200 mm at 300 rpm or 600 mm at 100 rpm; 4.71 m/s for 60 mm at 1500 rpm (G17). Above about 15 m/s a gear needs a good case and balance [UNVERIFIED]; cast rims follow ch 1 section 6.

## 16. Testing a finished gear train

1. Hand turn with the driver locked out: no tight spot (a tight spot means a tooth error or eccentric bore).
2. Count the ratio: turn the input 10 times and count the output (a 20:40 pair gives 5).
3. Run empty one hour; check heat, one-flank shining (misalignment) and shed particles.
4. Load in quarters; compare input and output speed.
5. Efficiency: two spur stages at 0.97 each give 0.941, four give 0.885, a worm (0.48) then a spur gives 0.466 (G15) [efficiencies UNVERIFIED].
6. Record tooth counts, module, centres, backlash, date and oil in the machine log (ch 12).

## 17. Worked example: a two-stage 9:1 reduction for a hand winch

**Job:** a crank at 100 rpm must give about 11 rpm and about 150 N m at a floor-level hand winch (not for lifting people; ch 2). Two identical 3:1 stages.

1. **Geometry (G2).** Module 3, pinion 20, wheel 60. Pitch diameters 60 and 180 mm; outside 66 and 186; root 52.5 and 172.5; whole depth 6.75; centres 120 mm.
2. **Speed and torque (G16).** 20 N m at the first pinion gives 56.4 N m after one 3:1 stage (η 0.94). A second stage gives roughly 20 × 9 × 0.94 ≈ 169 N m at 11.1 rpm [four-mesh efficiency UNVERIFIED].
3. **Strength (7.1, G8).** An m = 3, N = 20, 30 mm face steel pinion carries 708 N at the pitch circle, 21.2 N m. It takes the 20 N m input and no more; widen the face to 36 mm, fit a shear pin, or step to module 4.
4. **Dividing (G6).** Pinion 20 teeth: 2 turns. Wheel 60 teeth: 40/60 = 2/3 turn, 12 holes on an 18-hole circle.
5. **Cutters [UNVERIFIED]:** No. 6 for 20 teeth, No. 2 for 60.
6. **Set** centres at 120.00 mm, backlash 0.12 to 0.18 mm (G12); chalk-test (13.3).
7. **Guard** in a closed box; pin the crank for lock-out; grease at rest.

## 18. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Whine | Pitch error, wrong centres, dry | Chalk test; reset centres; oil |
| Hammering | Too much backlash, loose key | 13.2; re-key |
| One flank shines | Shafts not parallel | Re-align, shim |
| Wear at tips or root | Centres too close or too far | Reset |
| Tooth breaks | Overload, small module, shock | Section 7; shear pin |
| Wooden cog loose | Shrinkage, peg wear | Re-wedge; new peg |
| Worm hot, or load creeps | Tight, poor oil; not self-locking | Slacken, oil; add pawl |
| Gear wobbles | Off-centre bore, bent shaft | Re-bore on mandrel |
| Will not mesh | Module or pressure angle differs | Measure (4.3) |
| Teeth too thin | Wrong cutter or too deep | Chordal check (11.3) |

## 19. Maintenance

Daily: guards, sound, stray tools, dirt in the mesh. Weekly: grease open gears; backlash by hand with the machine locked out. Monthly: keys, set screws, chalk test of wooden gears. Seasonal: wooden cogs and pegs in spring and autumn; ring-test cast gears; change oil. Yearly: measure chordal thickness of the pinions and replace at about 10 % loss [UNVERIFIED wear limit]. Record in the machine log (ch 12).

## 20. Quick-reference table

| Quantity | Formula | Example |
|---|---|---|
| Ratio | n₂ = n₁ N₁/N₂ | 12:36 at 60 rpm gives 20 rpm |
| Module | m = p/π = 25.4/DP | 8 DP is module 3.175 |
| Diameters | D = m N; dₐ = m (N + 2); d_f = m (N − 2.5) | 40, 44, 35 mm |
| Whole depth | 2.25 m | 4.50 mm |
| Centre distance | m (N₁ + N₂)/2 | 60 mm |
| Minimum teeth | 2/sin²α | 17 at 20° |
| Dividing head | 40/N turns | 20 teeth: 2 turns |
| Chordal thickness | m N sin(90°/N) | 3.138 mm |
| Backlash change | 2 Δa tan α | 0.073 mm per 0.1 mm |
| Lewis stress | F_t/(K_v b m Y) | 188 MPa in 7.1 |
| Bevel cone angle | atan(N₁/N₂) | 26.57° for 20:40 |
| Worm efficiency | (cos α − μ tan λ)/(cos α + μ cot λ) | 0.48 at μ 0.1 |

## 21. Figure list

1. **F-D05-48.** Spur pair: pitch circles, addendum, dedendum, pressure angle, centres.
2. **F-D05-49.** Involute from a string on the base circle, with the m = 2, N = 20 template.
3. **F-D05-50.** Mill train with tooth counts and rpm.
4. **F-D05-51.** Wooden cog, mortise, peg and template.
5. **F-D05-52.** Dividing head, 40:1 worm, index plate and sector arms.
6. **F-D05-53.** Milling a tooth space on the centre line, depth passes.
7. **F-D05-54.** Bevel pair with cone angles and thrust collar.
8. **F-D05-55.** Worm and wheel: lead, lead angle, throat.
9. **F-D05-56.** Backlash by lead wire; chalk-contact patterns.

## 22. Sources, verification notes and open items

**Read in this run:** `development/MECHANICS-001.md` item 059; `development/MECHANICS-002.md` item 060; the A05 overshot-wheel draft (mill train, forces, cog check; its oak strength is from a secondary web summary there); the A07 ch 2B draft (gear geometry, assumed proportions); the D05 ch 1 draft (proposal for this chapter); `manuscript/D05/PLAN.md` row 7.

**No web lookups were made. No standard (ISO 53, ISO 54, DIN 780, AGMA, BS 436) was read.** The Lewis form factor and Barth speed factor, the planning allowables, cutter ranges, efficiencies, backlash rule and shop rules are from general knowledge and are marked.

**Flag first:** Lewis and Barth forms and allowables (7.1); worm efficiency and non-holding example (5); cutter ranges (11.1); backlash rule (13.2); cog proportions and oak strength (8.2); index plate (10); bevel and worm cutting (11). Every procedure here is unattempted; cut and run a trial gear in the dry before a working machine depends on it.

## 23. Not covered and sent elsewhere

Belts, chains and clutches (ch 6); screw threads and lathe change gears (ch 8); lathe and drill construction (ch 9); milling, shaping and casting patterns (ch 10); water-wheel design (A05 ch 2); vehicle gearboxes (D07).

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
