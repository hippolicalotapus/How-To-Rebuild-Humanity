# A07 Chapter 2B — Machines that trade force for distance: levers, windlass, ramp, wedge and screw, tackle, rope friction, gears, belts, bearings, and the arithmetic of energy and power

Status: DRAFT, calculation-checked by the author only. Develops Vol07 Chapter 2 (Physics and Mechanics for Builders) section 3 (levers, wheels, ramps, screws, pulleys, gears; subsections 3.1 to 3.8, Worked Examples 2 to 6, 16, 17 and 27, Experiment 10) and section 4 (energy, work, power; Worked Example 7). The original text is unchanged in the archive; nothing here replaces it. Every number marked "script" comes from review/calc/A07_ch2B_machines_energy_calc.py (run 2026-12-04, 57 checks pass, 0 fail, output saved in review/calc/A07_ch2B_machines_energy_calc_output.txt). Figures A07-F11 and A07-F12 come from review/calc/A07_ch2B_make_figures.py.

Not covered here (left to later A07 supplements): structures, beams, columns and foundations (original 5), heat (6), fluids (7), electricity and magnetism (8), ropes and chains (9), timekeeping and gravity experiments (10, partly done in Ch1A), light and sound (12), and the Pass-3 addendum to Chapter 2. Those are cross-referenced in section 21.

This text is NOT specialist-reviewed. It carries no physical test of any procedure, machine or instrument. Friction coefficients, allowable pressures and tooth dimensions marked ASSUMED are the author's inputs, not measurements.

## 1. Purpose

To turn the original chapter's rules of thumb about simple machines into numbers a builder can use before cutting timber: how big a lifting pole must be before it snaps, how many turns of rope hold a boat when the rope is wet, how much a block-and-tackle really costs in friction, how long a wooden nut must be before the screw strips it, and how hard the teeth of a mill gear are loaded.

The original gives each machine its ideal rule and one worked example. It is right in every number we re-ran (section 20). What a builder needs beyond the original, and what this supplement adds, is:

1. **The strength of the machine itself.** A lever multiplies force at the load and at the fulcrum; the pole must carry the bending moment. The original's crowbar example needs an oak pole about 114 mm thick at the original's own working stress (section 7.3).
2. **The fulcrum reaction and how far the load actually moves** per stroke (section 7.2), and cribbing, the way to lift higher than one stroke (section 7.5).
3. **Rolling against sliding on a ramp**, why a sliding barrel can hold itself on a 1 in 3 ramp but a rolling one cannot, and the real work efficiency of the ramp: 47 % in the original example (section 9).
4. **A screw press with its collar and nut included**: efficiency 12 % to 21 % instead of the original's loose 10 to 30 %, the length of a wooden nut, and the stress in the screw core (section 10).
5. **A model of tackle friction that reproduces the original's 60 to 65 kgf** and shows it corresponds to a sheave efficiency of 0.90 to 0.93, not "5 to 10 % per sheave" as stated, plus a weight test that finds the true ideal effort with friction cancelled (section 11, figure F11).
6. **Rope-friction sensitivity.** The grip of a post depends on e raised to a power of the friction, so the same two turns hold 500 kgf with a 3.3 kgf pull when the rope is dry (μ 0.4) and need 76 kgf when it is wet or greasy (μ 0.15), 23 times more. Heat released while lowering. A hand method for e^x (section 12, figure F12).
7. **Gear teeth and belts as parts that can break or slip**: tooth force and bending stress, pitch diameters, belt length and wrap (section 13).
8. **Bearing loss as a table** of friction coefficient against shaft radius (section 14).
9. **Energy and power made practical**: impact force from a falling ram, flywheel sizing from a speed-fluctuation rule, a day's human work in food energy, chain efficiency (section 15).
10. Four operating conditions with stop rules, failure modes, exercises with answers, and proposed correction notes C-A07-38 to C-A07-45.

## 2. Principles

**Work is conserved; force and distance are traded.** Work = force × distance moved along the force. A machine that lets one person lift 400 kgf with 44 kgf makes the hand move nine times as far as the load. Friction only ever takes some of the work. No arrangement of levers, wheels or ropes returns more work than was put in. Any claim otherwise is an error or a hoax (original section 4).

**Mechanical advantage** MA = load ÷ effort (ideal). **Efficiency** = work out ÷ work in = (load × load distance) ÷ (effort × effort distance). Real effort = ideal effort ÷ efficiency. A machine run backwards (lowering) needs effort = ideal effort × efficiency; this is the principle behind the weight test of section 11.4, because the friction cancels when the two results are multiplied.

**Friction opposes motion and is not constant.** A coefficient μ of 0.4 for dry wood on wood is a typical value (original section 2.1), but wet, greased, tarred, rusty or polished surfaces change it by factors of two to three, and exponential formulas (rope on a post, belts) turn that into factors of ten to twenty (section 12). Plan with the least favourable value that can occur on the day, not the average.

**Parts must carry what the machine develops.** A machine that multiplies force multiplies the loads on its own pole, rope, screw, tooth and bearing. Section 5.1 of the original gives the working stresses (softwood 6 to 8 MPa in bending, oak 8 to 12 MPa, hand-forged iron 50 MPa in tension). This supplement uses those figures, so every check here is the original's own rule applied to the original's own examples.

**Units.** 1 kgf = 9.81 N. 1 N·m = 1 J when a force acts along a distance, and is the unit of torque when it acts at a radius. Power in watts = work in joules per second = torque × angular speed in rad/s. 1 rpm = 0.10472 rad/s. Carry units through every line.

## 3. Prerequisites

The reader can use a ruler, a plumb line and a counted pendulum (Ch1A), do arithmetic with checks (Ch1C), find a sine and cosine from a table (Ch1B and Ch1D), square and cube roots (Ch1C), and run a fair test with several readings (Ch2A). The friction coefficient method of Ch2A section 11 is needed for sections 9 to 14. A balance and calibrated masses (Ch2A section 10, Ch1A section on water as a mass standard) are needed for any test below.

## 4. Materials

For the tests of section 17 and the tools of section 5:

- Hardwood (oak, ash, maple, birch) for poles, sheave cheeks, cogs, bearing blocks and screw nuts; straight softwood for the test beam. Dry, free of cracks and loose knots.
- Rope or cord in three sizes (about 6, 10 and 16 mm) and a length of thin cord, new and used samples, dry and wet.
- A smooth round post or bar, 60 to 100 mm across, of dry hardwood or peeled iron pipe, for the rope-friction test.
- Stones, sacks or water containers as known weights, calibrated on the stick balance (Ch2A section 10) against water, 1 L = 1 kg (Ch1A). A set of 1, 2, 5, 10 and 20 kg and a 100 kg master that two people can lift.
- Greases and oils: animal fat (tallow), vegetable oil or soap for lubricating wood bearings.
- Iron nails, rod, and a bolt or pin for fulcrum pins and shafts. A thread-cutting method for the screw is in V4-C1; here we use only the dimensions.

## 5. Tools and how to make them

### 5.1 Force by hanging weights
Everything in this chapter can be measured with known weights hung on cords, a stick balance, and a tape. A spring scale is not needed and cannot be assumed. To measure a pull F in kgf, hang masses from the free end of the rope until the load just moves (slowly, not jerking). This is the **hanging-weight rig** used in sections 11.4, 12.4 and 17.

### 5.2 A friction rig for rope on a post
A smooth post fixed at bench height, a rope with a loop at each end, and two weight pans (stone-filled baskets). Procedure in section 12.4. Total cost: a post and two pans.

### 5.3 A sheave (pulley wheel) from wood
Cut a disc of hardwood across the thickness of a plank (cross-grain), 150 mm diameter, or three layers of plank glued with grain at 60° to each other to avoid splitting. Bore a central hole for a bronze, iron or hardwood bush. Cut the groove with a round gouge to about 1.2 times the rope diameter. A sheave diameter at least eight to ten times the rope diameter reduces rope wear (see original section 9 for rope rules). The sheave efficiency e in section 11 depends on the bushing: greased hardwood on iron pin about 0.90 to 0.95 (ASSUMED, matched to the original's 5 to 10 % loss); a dry wooden pin on a wooden sheave 0.85 or less.

### 5.4 A lever test rig
A 2.5 to 3 m pole of straight oak or ash, a hardwood or iron pin, a pair of trestles at known distances (marked on the pole every 100 mm), a known weight at one end and a hanging pan at the other. See section 7.6.

### 5.5 A treadle-free counting method for speed
Count turns of a shaft per minute with a tally cord or a counted pendulum (Ch1A). Gear and belt speeds in section 13 are checked this way.

## 6. Substitutions

| Called for | If you do not have it | What it costs |
|---|---|---|
| Iron fulcrum pin | Hardwood pin, doubled in diameter | More friction and wear; grease it |
| Iron-bound sheave | Plain wooden sheave on a greased iron nail | Efficiency 0.85 to 0.90 instead of 0.92 to 0.95 |
| Rope | Raw-hide, bast or plaited vine rope | Lower strength by half or more; use more parts and lower loads |
| Known weights | Water in buckets, one litre = 1 kg | Weigh with the stick balance; temperature has a tiny effect |
| Hardwood screw nut | Softwood nut | Longer nut (section 10.5), lower load |
| Gear cog from oak | Cog from ash or locust, or a lantern pinion with round rungs | Per original 3.7: same ratio, the face width may need to grow |
| Bearing of bronze | Hardwood greased with tallow | Lower pressure limit (section 14) |

No procedure here ends at "obtain a manufactured part": each can be made from wood, rope, stone and hand-forged iron, with the strength checks of section 7.3 and 13.3.

## 7. Levers

### 7.1 The rule and the original example
Effort × effort arm = load × load arm, both arms measured from the fulcrum along the pole, perpendicular to the force. The original's Example 2: a 3.0 m pole with the fulcrum 0.3 m from the load; effort arm 2.7 m; load 400 kgf. Effort = 400 × 0.3 ÷ 2.7 = 44.4 kgf = 436 N, MA = 9. Moving the fulcrum to 0.15 m: effort 21.05 kgf, MA 19. All reproduce (script T1).

### 7.2 What the fulcrum carries, and how far the load moves
The fulcrum bears the load plus the effort: 400 + 44.4 = **444 kgf** at 0.3 m, and 400 + 21 = 421 kgf at 0.15 m (script T1). A rock or log used as a fulcrum must carry this without sinking, rolling or splitting; put a flat hardwood plank under it on soft ground.

The load moves 1/9 of the hand travel at MA 9. A hand stroke of 0.5 m lifts the stone only 55.6 mm at a fulcrum 0.3 m from the load, and 26.3 mm at 0.15 m. That is the cost of the better advantage: a smaller lift per stroke, so more strokes and more packing under the load (section 7.5).

### 7.3 The pole must not break
At the fulcrum the pole carries a bending moment equal to the load times the load arm: M = 400 × 9.81 × 0.3 = 1,177 N·m. For a round pole of diameter d the stress is σ = 32 M ÷ (π d³), so the diameter needed for a working stress σ is d = (32 M ÷ π σ)^(1/3).

**Table 1 — Pole diameter (mm) needed for a lifting lever (script T2).**
Working stresses from the original's Table 5.1: softwood 6, oak 8, hand-forged iron 50 MPa (tension, used here for iron in bending: ASSUMED applicable).

| Load (kgf) | Load arm (m) | M (N·m) | Softwood | Oak | Iron |
|---|---|---|---|---|---|
| 200 | 0.30 | 589 | 100 | 91 | 49 |
| 200 | 0.15 | 294 | 79 | 72 | 39 |
| 400 | 0.30 | 1,177 | 126 | 114 | 62 |
| 400 | 0.15 | 589 | 100 | 91 | 49 |
| 800 | 0.30 | 2,354 | 159 | 144 | 78 |
| 800 | 0.15 | 1,177 | 126 | 114 | 62 |

Reading the table. The original's crowbar (400 kgf, fulcrum 0.3 m from the load) is a wooden pole **114 mm thick** in oak at the original's working stress, or 126 mm in clear softwood. A 100 mm oak pole carries 267 kgf at that arm; a 60 mm pole carries only 58 kgf (script T2). Moving the fulcrum from 0.30 to 0.15 m halves the moment on the pole as well as the effort (the 400 kgf case goes from 114 to 91 mm of oak). A hand-forged iron bar of 62 mm would carry the same load in these terms; real wrought bars of 25 to 40 mm are used for smaller loads or accept bending by design. Do not use a lever near its table limit: working stresses already contain the safety factor of the original (section 5.1), and a green, knotty or cracked pole fails at half this (original 3.1 "common mistakes").

**Worked Example 2B — what pole for a 250 kgf stone, load arm 0.25 m, oak?** M = 250 × 9.81 × 0.25 = 613 N·m. d = (32 × 613 ÷ (π × 8×10⁶))^(1/3) = (7.806×10⁻⁴)^(1/3) = 0.0921 m ≈ **92 mm**. Use a pole of at least 100 mm at the fulcrum, tapered toward the hand.

### 7.4 Three classes
Class 1 (fulcrum in the middle): crowbar, seesaw, balance. Class 2 (load in the middle): wheelbarrow, nutcracker, oar on a fixed pin. Class 3 (effort in the middle): tongs, fishing rod, the forearm; gives speed and reach, not force. The balance rule is the same for all; only the order along the pole changes. Failure mode: using a class 3 arrangement by accident (hand pushing too close to the load) and wondering why the effort is more than the load.

### 7.5 Lifting higher than one stroke: cribbing
Lift 25 to 55 mm with the lever, slide a flat block or wedge under the load, lower the lever, re-set the fulcrum, repeat. Keep the load never resting on the lever alone. Build the crib (stacked square timbers) under the load, not beside it; each layer must be wider than the one above and the stack no taller than about three times its base width (ASSUMED rule of thumb, unverified; see original section 5.4 on stability for the reasoning). Never put hands or feet under the load.

### 7.6 Measure a lever (test 1)
Hang a known weight on one end and a pan on the other; mark arms with a tape; find the pan weight that lifts the load slowly. Compare the ratio of weights with the ratio of arms. Expect agreement within about 3 % with an iron pin and 8 % with a wooden pin (ASSUMED).

## 8. Wheel and axle, windlass

### 8.1 The rule
MA = (crank or wheel radius) ÷ (drum or axle radius). Original Example 3: crank 0.40 m, drum 0.10 m, MA 4; a 20 kg bucket needs 5 kgf at the handle ideal, 5.5 to 6.0 kgf with the original's allowance of 10 to 20 % for friction (script T3).

The handle moves 4 m for each metre of rope. Raising 10 m of rope takes 15.9 turns of the crank (10 ÷ (2π × 0.10)). A 20 m well takes 32 turns: count them to know when the bucket arrives.

### 8.2 Rope builds up on the drum
Each layer of rope on the drum raises the radius at which the rope pulls by one rope diameter, which lowers the MA. For a 15 mm rope on a 0.10 m drum, the third layer works at a radius of 0.13 m and MA falls from 4.0 to 3.08 (script T3). Cut a groove spiral on the drum so that the rope lies in one layer, or limit the rope to two layers and size the crank for the third.

### 8.3 The handle must not run away
When a loaded bucket drops, the handle spins at four times the rope speed in the opposite direction from the lift. A free-spinning crank can hit the operator. Fit a pawl and ratchet, a friction brake, or at least a rope turn on the post (section 12) so that the load can be lowered under control. Stand beside the crank, not in its swing. Never let go of a loaded handle.

## 9. Inclined plane, ramp and parbuckle

### 9.1 Rule and original example
Pulling along the ramp: F = W (sin θ + μ cos θ). Original Example 4: a 200 kg barrel up 1.0 m on a 3.0 m ramp: sin θ = 0.3333, cos θ = 0.9428, θ = 19.47°. Frictionless 66.7 kgf. Sliding at μ = 0.4: 142.1 kgf (original rounds to 142). Parbuckle: half of W sin θ = 33.3 kgf. All reproduce (script T4).

### 9.2 Table of pulls
**Table 2 — Pull (kgf) to raise 200 kg by 1.0 m on a ramp (script T4).**

| Ramp length (m) | μ = 0 | μ = 0.1 | μ = 0.4 (sliding) | Parbuckle (μ = 0) |
|---|---|---|---|---|
| 2 | 100.0 | 117.3 | 169.3 | 50.0 |
| 3 | 66.7 | 85.5 | 142.1 | 33.3 |
| 4 | 50.0 | 69.4 | 127.5 | 25.0 |
| 6 | 33.3 | 53.1 | 112.2 | 16.7 |

A longer ramp always reduces the pull, but never below W sin θ and never by more than the friction term allows (the 0.4 sliding column falls slowly because most of it is friction).

### 9.3 What the ramp costs in work
Lifting 200 kg through 1.0 m is 1,962 J of useful work. Dragging the barrel the 3.0 m up the ramp at 142.1 kgf is 4,182 J. Efficiency = 1,962 ÷ 4,182 = **47 %**. Rolling or parbuckling is far better, and the cart bed itself can be the ramp's end.

### 9.4 Sliding holds, rolling does not
A sliding body stays put on a slope while tan θ < μ. On the original's 1 in 3 ramp tan θ = 0.354, so at μ = 0.4 a barrel sliding (or a sledge) would stay on the ramp if you stopped pulling. A **rolling** barrel has no such hold: it runs back down under W sin θ = 66.7 kgf, a force no person can hold by hand. This is why the original warns to stay beside the ramp, not below it. With a parbuckle the other end of the rope is fixed at the top, and the fixed end carries the other half: 33.3 kgf on the anchor as well as 33.3 kgf on the hand. Anchor to a post or beam, not a hand.

### 9.5 Failure modes
Barrel yaws on the rope and falls off the side (use two ramp planks with a lip); rope cuts on a sharp ramp edge (round the edge); anchor pulls out (see 9.4); a person stands below. All of these have injured people. Use two persons: one on the rope, one to chock.

## 10. Wedge and screw

### 10.1 Wedge
Ideal MA = length of slope ÷ thickness. A wedge 300 mm long and 40 mm thick: MA 7.5; half-angle atan(20/300) = 3.81° (script T5). A wedge stays in when its half-angle is less than the friction angle atan μ. For wood on wood with μ 0.3 (ASSUMED) the friction angle is 16.7°, so any wedge slimmer than about 33° included angle stays in; the splitting wedge at 3.8° half-angle will not spring back out, which is why wedges are driven again and again by blows rather than pushed once. Keep fingers out of the split.

### 10.2 Screw, the original's example
Ideal MA = 2π × handle radius ÷ pitch. Example 5: handle 300 mm, pitch 5 mm: MA 377; a 20 kgf push gives 7,540 kgf ideal; the original takes 70 to 90 % loss and gives 750 to 2,250 kgf (script T5: 754 to 2,262).

### 10.3 Efficiency of a square-threaded screw with a collar
The original's loss band is correct to within what depends on μ. The usual formula for raising a load with a square thread of mean diameter d_m and lead l (single start = pitch): torque per unit axial force T/F = (d_m/2)(l + π μ d_m)/(π d_m − μ l) + μ_c r_c, where the last term is the friction of the collar or end-plate on which the screw bears (radius r_c). Efficiency = (l ÷ 2π) ÷ (T/F). The formula is recalled from standard machine-design texts, not re-derived or checked against a source here (section 20).

**Worked Example 5B (script T5).** Screw d_m = 40 mm, pitch 5 mm (lead angle 2.28°), handle 300 mm, push 20 kgf = 58.9 N·m.

| μ thread | μ collar (r_c 20 mm) | T/F (N·m per kN) | Efficiency | Axial force from 20 kgf |
|---|---|---|---|---|
| 0.10 | 0 | 2.81 | 28.4 % | 2,138 kgf |
| 0.15 | 0 | 3.82 | 20.8 % | 1,571 kgf |
| 0.25 | 0 | 5.85 | 13.6 % | 1,025 kgf |
| 0.10 | 0.10 | 4.81 | 16.6 % | 1,248 kgf |
| 0.15 | 0.15 | 6.82 | 11.7 % | 880 kgf |
| 0.25 | 0.25 | 10.85 | 7.3 % | 553 kgf |

So a greased hardwood press with a collar loses 80 to 90 % and gives 550 to 1,250 kgf, a little below the original's 750 to 2,250 kgf at the dry end. A bearing washer of iron or a greased thrust plate matters as much as the thread.

### 10.4 Self-locking
A screw holds its load when μ is greater than tan(lead angle) = 0.040 here. Every wood-on-wood screw with this thread locks; a locking screw cannot have efficiency above 50 %. This is why a press holds when you let go of the handle, and why the load must be released by turning the handle back, never by letting it spin. Presses that do not lock (coarse lead, polished surfaces) will kick the handle backwards.

### 10.5 The nut and the core
The wooden nut and the screw core are the weak parts. For the thread flank bearing area per turn π/4 (D² − d²) with outer D = 40 and root d = 30 mm, the area is 550 mm² per turn. At an ASSUMED allowable bearing stress of 2 MPa (hardwood on hardwood, no source; test your own timber) the nut needs 7.1 turns (36 mm) for 800 kgf and 13.4 turns (67 mm) for 1,500 kgf. The screw core at 1,500 kgf on a 30 mm root has a compressive stress of 20.8 MPa, over three times the softwood working stress of the original's Table 5.1 (4 to 6 MPa); it is a hardwood screw, tested, or it is rated lower. At 800 kgf the core stress is 11.1 MPa; still too high for softwood. State the press's rating on the press (section 17).

## 11. Pulleys and block-and-tackle

### 11.1 The count and the original example
Ideal MA is the number n of rope parts that pull on the moving block. Example 6: n = 4, W = 200 kg: ideal effort 50 kgf, rope pulled 4 m for 1 m of lift. The original says each sheave loses 5 to 10 %, so real effort is 60 to 65 kgf.

### 11.2 A model that reproduces it
Let each rope part that passes over a sheave lose a fraction 1 − e of its tension to friction, with e the sheave efficiency. If the hauling rope leaves the moving tackle over one extra fixed sheave, the rope parts carry tensions F e, F e², … F eⁿ, and their sum must equal W:

W = F (e + e² + … + eⁿ).

**Table 3 — Effort (kgf) to raise 200 kgf, and efficiency (script T6).**

| n parts | e = 0.95 | e = 0.90 | e = 0.85 | Efficiency e=0.95 | e=0.90 | e=0.85 |
|---|---|---|---|---|---|---|
| 1 | 210.5 | 222.2 | 235.3 | 95.0 % | 90.0 % | 85.0 % |
| 2 | 108.0 | 117.0 | 127.2 | 92.6 | 85.5 | 78.6 |
| 3 | 73.8 | 82.0 | 91.5 | 90.3 | 81.3 | 72.9 |
| 4 | 56.7 | 64.6 | 73.8 | 88.1 | 77.4 | 67.7 |
| 5 | 46.5 | 54.3 | 63.4 | 86.0 | 73.7 | 63.0 |
| 6 | 39.7 | 47.4 | 56.7 | 83.9 | 70.3 | 58.8 |
| 8 | 31.3 | 39.0 | 48.5 | 79.9 | 64.1 | 51.5 |

For the original's four-part tackle, a 5 % loss at each sheave (e = 0.95) gives 56.7 kgf, not 60 to 65; the original's 60 to 65 kgf corresponds to e of about 0.90 to 0.93 (64.6 at 0.90; 61.3 at 0.92). The original's final figure is realistic; its "5 to 10 % per sheave" wording is the part that does not match (at 5 to 10 % per sheave the model gives 57 to 65 kgf, so the original quotes the upper part of that range). If the hauling part comes straight off the moving block (so it also supports the load), effort is lower: 56.4 kgf at e = 0.92 (script T6). Work check: at e = 0.92 the hand does 61.3 × 9.81 × 4 = 2,406 J to deliver 1,962 J: 81.5 %.

Beyond six parts the return is small: at e = 0.90, going from 6 to 8 parts saves 8.4 kgf and costs 6.2 points of efficiency (figure F11).

### 11.3 What the overhead beam carries
The fixed block carries the load plus the hauling pull: W + F = 200 + 61.3 = **261 kgf**, before any jerk. Hang the tackle from a beam or tree limb rated for at least twice that (a jerked haul can double the force); never from a single pin or nail.

### 11.4 Test your tackle with weights (the friction cancels)
Hang the load W. Add weights on the hauling end until the load rises slowly: F_up = W ÷ S, where S is the sum in the table. Then remove weights until the load just starts to fall: F_down = W ÷ S′ with S′ = e⁻¹ + e⁻² + … + e⁻ⁿ. The ideal effort W ÷ n is the **geometric mean** of the two: F₀ ≈ √(F_up × F_down), and the efficiency is about √(F_down ÷ F_up). Script T6 shows the geometric mean lies within 0.2 % of the ideal at e = 0.95, 0.7 % at 0.90, and 1.6 % at 0.85; the estimated efficiency is 88.0, 76.8 and 66.6 % against the true 88.1, 77.4 and 67.7 %. This is the same trick as the double weighing of Ch2A section 10.1: reverse the process and friction changes sign. At e = 0.90 a load of 200 kgf starts down by itself when the pull falls below 38.2 kgf. A tackle never holds a load by friction alone; tie off the hauling part on a cleat or bollard (section 12).

### 11.5 Failure modes
Rope jumping the sheave (groove too wide, cheeks too far apart); sheave seizing on a dry pin (grease it); rope worn at the first sheave (diameter too small); the beam breaking (section 11.3); the hauling part running free when the person lets go (secure it).

## 12. Rope friction: capstan and bollard

### 12.1 The original formula and its numbers
T_load = T_hold × e^(μ θ), θ the wrap angle in radians (2π per turn). Example 16: a 500 kgf load, μ 0.4. One turn: e^(0.4 × 6.283) = 12.35, hold 40.5 kgf. Two turns: e^(5.027) = 152.4, hold 3.28 kgf (script T7). The original rounds e^2.51 to 12.3 and the two-turn hold to 3.3 kgf; both agree.

### 12.2 The sensitivity the original does not show
The hold force changes by a factor e^(Δμ × θ). Table 4 gives the hold force for a 500 kgf load.

**Table 4 — Hold force (kgf) for a 500 kgf load (script T7).**

| μ | 0.5 turn | 1 turn | 1.5 | 2 | 3 turns |
|---|---|---|---|---|---|
| 0.15 (wet, greasy, smooth) | 312.1 | 194.8 | 121.6 | 75.9 | 29.6 |
| 0.20 | 266.7 | 142.3 | 75.9 | 40.5 | 11.5 |
| 0.30 | 194.8 | 75.9 | 29.6 | 11.5 | 1.75 |
| 0.40 (dry rough wood) | 142.3 | 40.5 | 11.5 | 3.28 | 0.27 |
| 0.50 | 103.9 | 21.6 | 4.49 | 0.93 | 0.04 |

The two-turn hold goes from **3.3 kgf at μ 0.4 to 75.9 kgf at μ 0.15**: 23 times more (figure F12). A rope that holds a child's grip when dry may pull an adult off their feet when wet. **Rule: choose the number of turns from the lowest μ you may meet.** To hold 500 kgf with a pull of 10 kgf a person can steadily keep, the turns are 1.25 (μ 0.5), 1.56 (0.4), 2.08 (0.3), 3.11 (0.2) and 4.15 (0.15). Add a spare half turn, and a second person on the tail.

### 12.3 Heat
When a load is lowered by letting the rope slip over the post, the power turned into heat is (T_load − T_hold) × speed. For 500 kgf lowered with two turns at μ 0.4 (script T7):

| Lowering speed | Heat power | Time for 3 m | Total heat |
|---|---|---|---|
| 0.05 m/s | 244 W | 60 s | 14.6 kJ |
| 0.10 m/s | 487 W | 30 s | 14.6 kJ |
| 0.30 m/s | 1,462 W | 10 s | 14.6 kJ |

The total heat is the lost potential energy of the load (500 × 9.81 × 3 = 14.7 kJ) wherever it goes. Faster lowering concentrates it in less time in the same few centimetres of rope: slow, steady lowering and a wide post (so heat spreads over a long contact) are the only protection. Natural fibre rope chars, synthetic rope melts; wet the post if it is wood, stop if the rope smells or glazes.

### 12.4 Experiment 10 with its error (test 2)
Loop the rope half a turn (θ = π) over a smooth post, hang 10 kg on one end, find the smallest weight on the other that stops slipping. μ = ln(10 ÷ 3) ÷ π = 0.383 (the original rounds to 0.38). If the holding weight is uncertain by ±0.25 kg, μ lies between 0.358 and 0.411; by ±0.5 kg between 0.334 and 0.441. Repeat five times each way (pulling slowly up and letting down); the difference between "just holds" and "just slips" is the uncertainty. Test each rope dry, wet and greased.

### 12.5 Finding e^x by hand
Use e⁰·⁵ = 1.6487, e¹ = 2.7183 and the repeated product. e² = 7.389, e^2.5 = 12.1825. For e^2.513: e^2.5 × (1 + 0.013 + 0.013²/2) = 12.1825 × 1.01308 = 12.342 (exact 12.342; script T7). The log table of Ch1D gives the same by log₁₀ e = 0.4343: e^x = 10^(0.4343 x).

## 13. Gears, belts and speed

### 13.1 The ratio rules and the original example
Speed ratio = teeth of driver ÷ teeth of driven. Example 17: a waterwheel at 5 rpm to a millstone at 100 rpm; ratio 20 = (48 ÷ 12) × (60 ÷ 12) = 4 × 5. Power 290 W at 5 rpm (ω 0.5236 rad/s) gives torque 553.9 N·m; at 100 rpm (ω 10.47) the same power is 27.7 N·m ideal (script T8). All reproduce.

With the original's loss of about 10 % per stage, the two stages deliver 290 × 0.81 = 234.9 W and a torque of 22.4 N·m at the stone (554 × 0.81 ÷ 20, which agrees). The intermediate shaft turns at 20 rpm with 124.6 N·m.

### 13.2 Gear geometry
For gears that must mesh, the **pitch** (distance between tooth centres on the pitch circle) must be equal on both. Pitch diameter D = N p ÷ π. With ASSUMED p = 40 mm: the 48-tooth gear has D = 611.2 mm, the 12-tooth pinion 152.8 mm, centre distance 382.0 mm. A set of 12 rungs of a lantern pinion spaced 40 mm apart on a circle 152.8 mm across does the same job with round rungs (original 3.7).

### 13.3 Is the tooth strong enough?
The tangential force at the pitch circle of the waterwheel gear is torque ÷ radius = 553.9 ÷ 0.3056 = **1,813 N (185 kgf)**. Treat one tooth as a cantilever of root thickness t = p ÷ 2 = 20 mm, height h = 0.7 p = 28 mm (ASSUMED proportions), face width b = 60 mm. The root bending stress is σ = 6 F h ÷ (b t²). If one tooth carries all the force, σ = **12.7 MPa**, at or above the oak working stress of 8 to 12 MPa of the original's Table 5.1. If two teeth share it, σ = 6.3 MPa. In practice the load is shared only if the teeth are cut accurately and run well: a wooden gear should be designed for one tooth carrying the whole load. Then the face width must be about **95 mm** for 8 MPa (script T8), or the pitch coarser. The first stage, at low speed and highest torque, is the critical one; the second stage carries only a quarter of the torque. The calculation is the author's simplification of a tooth as a rectangular cantilever; a specialist should check it.

### 13.4 Belts
Belt speed = π D n: a 600 mm pulley at 30 rpm gives 0.942 m/s; it turns a 150 mm pulley at 30 × 600 ÷ 150 = 120 rpm (script T8). **Belt length** for an open belt: L = 2C + π (D + d) ÷ 2 + (D − d)² ÷ (4C), here C = 1.5 m: 3.000 + 1.178 + 0.034 = **4.212 m**. **Wrap** on the small pulley: π − 2 asin((D − d) ÷ 2C) = 2.84 rad = 162.7°. The tension ratio before slipping is e^(μ wrap): at μ = 0.3 (ASSUMED, leather on wood) it is 2.34, so the belt can transmit at most 0.573 of the tight-side tension T₁. At C = 0.6 m the wrap falls to 136° (too close for this ratio; keep C at least twice the large pulley diameter for a ratio of 4:1). A belt slips before the machine breaks, as the original states; keep the belt's tight side below its tensile strength and do not tighten to stop slip.

## 14. Bearings and axle friction

### 14.1 The original example
Two journals, 80 mm diameter by 100 mm long, each carry 1,000 kg (9,810 N). Pressure = 9,810 ÷ (0.08 × 0.10) = 1.226 MPa; at 150 mm long 0.818 MPa. Friction torque per journal μ F r = 0.1 × 9,810 × 0.04 = 39.2 N·m; two journals 78.5 N·m, 14.2 % of the wheel's 553.9 N·m. Dry hardwood at μ 0.4 would take 56.7 %, over half (script T9). All reproduce. The friction power at 5 rpm is 41 W, 20.5 W of heat per journal.

### 14.2 The loss as a table

**Table 5 — Bearing loss as a percentage of wheel torque, two journals each carrying 1,000 kg (script T9).**

| μ | r = 20 mm | r = 30 mm | r = 40 mm | r = 50 mm |
|---|---|---|---|---|
| 0.05 | 3.5 % | 5.3 % | 7.1 % | 8.9 % |
| 0.10 | 7.1 | 10.6 | 14.2 | 17.7 |
| 0.20 | 14.2 | 21.3 | 28.3 | 35.4 |
| 0.40 | 28.3 | 42.5 | 56.7 | 70.8 |

Every halving of μ or of the shaft radius halves the loss. A thin shaft of hard material (iron) running in greased hardwood or bronze is best. Thinner shaft means higher pressure for the same journal length; the journal length is the way to lower pressure: the shortest journal at an assumed limit of 1.0 MPa on an 80 mm shaft is 123 mm (script T9).

### 14.3 Lubrication and wear
Grease early and regularly. A hot journal, a squeal or a smell of burning means pressure or friction is too high: stop the wheel and check. The 1 to 3 MPa limit in the original is marked approximate and uncertain there, and remains so here.

## 15. Energy, work and power

### 15.1 The original numbers
Stone: 100 × 9.81 × 2 = 1,962 J. Cart: ½ × 50 × 2² = 100 J. Lifting 400 L through 10 m: 39,240 J, 523 s = 8.7 minutes at 75 W (the original rounds to 9 minutes); 20 L through 10 m is 26.2 s. Flywheel: I = 20 × 0.3² = 1.8 kg·m², ω = 6.283 rad/s, E = ½ I ω² = 35.5 J, rim speed 1.88 m/s (script T10). All reproduce.

### 15.2 A falling ram
A 100 kg weight dropped 2 m arrives at √(2 g h) = 6.26 m/s carrying 1,962 J. If it is stopped over a distance s, the average force is E ÷ s: stopping over 20 mm gives 98.1 kN (10,000 kgf); over 200 mm 9.8 kN (1,000 kgf). This is why a pile driver or forge hammer works, and why a falling load on a rope or beam is so much more dangerous than the same load hung still: ten times the stopping distance means a tenth of the force. Doubling the speed of the 50 kg cart from 2 to 4 m/s raises its energy from 100 J to 400 J; to stop it in 0.5 m needs 800 N (82 kgf).

### 15.3 Flywheel sizing
Moment of inertia needed to hold the speed fluctuation to a fraction Cs (the original gives only a rule for the limit): **I = ΔE ÷ (Cs ω²)**. Example (ASSUMED figures): a treadle lathe whose stroke varies the energy by ΔE = 12 J; Cs = 0.10; speed 120 rpm (ω 12.57 rad/s): I = 12 ÷ (0.10 × 158) = **0.76 kg·m²**. A ring of radius 0.30 m needs 8.4 kg; of radius 0.45 m, 3.8 kg (script T10).

**The rim-speed limit.** The original says to keep rim speed below about 15 m/s for wood or cast pieces. For a thin ring the hoop stress is σ = ρ v² (formula recalled; neglects spokes, joints, bolts and flaws): wood at 700 kg/m³ and 15 m/s gives 0.16 MPa, cast iron at 7,200 kg/m³ gives 1.62 MPa, both very low. The limit in the original is therefore very conservative for the material of the ring; it is set by the joints, spokes and flaws, which cannot be calculated here. Keep it. At 15 m/s a ring of radius 0.3 m turns at 477 rpm and a wheel of radius 1 m at 143 rpm.

### 15.4 Human and animal power
The original gives 75 to 100 W sustained for a day, 300 to 500 W for a few seconds, horse 500 to 750 W, 1 hp = 746 W. A day at 75 W for 8 hours is 2.16 MJ of mechanical work. At an ASSUMED muscle efficiency of 20 to 25 % (a recalled figure, unverified here) the food energy is about 2,065 to 2,581 kcal, which is the whole of an adult's ration: a worker doing a full day of sustained 75 W work has no energy spare for anything else, and a community that mills grain by hand must count the food burned by the miller. The mill stone of the original gearing receives 235 W: equivalent to 3.1 people at 75 W; a horse at 650 W equals 8.7 people.

### 15.5 Chain efficiency
Efficiencies multiply. Waterwheel 0.60 (ASSUMED) × two gear stages 0.81 × bearings 0.86 × belt 0.95 = 0.40: of the power in the water, 40 % reaches the work (script T10). Each added stage is a price; remove stages that are not needed.

### 15.6 Weight-driven clock
A 10 kg weight falling 1.5 m in 24 hours gives 147 J, a mean power of 1.7 mW (script T10). Clocks need no more; their difficulty is steady release, not power.

## 16. Measurements, formulas and units, in one place

| Quantity | Formula | Units | Original / here |
|---|---|---|---|
| Lever effort | E a = W b | kgf, m | 3.1 |
| Pole diameter | d = (32 M ÷ π σ)^(1/3), M = W b g | m, N·m, Pa | 7.3 |
| Windlass MA | R ÷ r | – | 3.2 |
| Ramp pull | W (sin θ + μ cos θ) | kgf | 3.3 |
| Wedge stays in | tan(half-angle) < μ | – | 10.1 |
| Screw ideal MA | 2π R ÷ pitch | – | 3.4 |
| Screw torque per force | (d_m/2)(l + π μ d_m)/(π d_m − μ l) + μ_c r_c | m | 10.3 |
| Tackle | W = F (e + … + eⁿ) | kgf | 11.2 |
| Capstan | T_load = T_hold e^(μ θ) | kgf, rad | 3.6, 12 |
| Gear speed | n₂ = n₁ N₁ ÷ N₂ | rpm | 3.7 |
| Torque from power | T = P ÷ ω, ω = 2π n ÷ 60 | N·m, W | 3.7 |
| Pitch diameter | D = N p ÷ π | m | 13.2 |
| Tooth stress | 6 F h ÷ (b t²) | Pa | 13.3 |
| Belt length | 2C + π (D+d)/2 + (D−d)²/4C | m | 13.4 |
| Journal pressure | F ÷ (d L) | Pa | 3.8 |
| Journal friction torque | μ F r | N·m | 3.8 |
| Kinetic energy | ½ m v² | J | 4 |
| Potential energy | m g h | J | 4 |
| Flywheel | I = ΔE ÷ (Cs ω²) | kg·m² | 15.3 |
| Impact force | E ÷ s | N | 15.2 |

## 17. Inspection and tests

1. **Lever test** (7.6): arms agree to 3 to 8 %.
2. **Rope friction test** (12.4): μ of every rope dry, wet and greased, recorded on the rope's tag.
3. **Tackle test** (11.4): F_up and F_down for each tackle, efficiency written on the block.
4. **Proof load of the lifting pole** before use: hang 1.25 times the working load on the pole at the working arm, one person at a safe distance, check for creaking, cracks, set. Do not proof-load a green or cracked pole; replace it.
5. **Screw rating**: load the press with a measured weight through a lever and record the highest load at which the nut shows no crushing; paint it on the press at no more than half this.
6. **Gear test**: run the first stage empty for an hour and look for tooth marks, shining, shed splinters. Check the tooth force of 13.3 against the actual width.
7. **Bearing temperature**: put a hand near the journal after 30 minutes. Too hot to hold means stop.

Record each test on the form of Ch2A section 14 with a check digit on the test number (Ch6A).

## 18. Four operating conditions

### 18.1 Standard condition
A workshop with a bench, iron pins, iron-bound sheaves, hardwood screws and cogs, calibrated weights, and two or more people. Make every lever, tackle, screw press and gear to the tables above, run the tests of section 17 and write the ratings on the machines. Done over a few days. Expected efficiencies: tackle 0.90 to 0.95 per sheave, screw 12 to 21 %, bearings μ 0.1.

### 18.2 Resource-constrained condition
No iron pins, no calibrated weights: wooden pins in greased hardwood bearings, water and stones weighed on the stick balance, rope from bast or hemp. Accept sheave efficiencies of 0.85 to 0.90 (section 11 table), μ 0.2 to 0.4 for bearings (Table 5: losses of 14 to 57 %), and mark every rope with a lower strength than a new one. Use fewer parts (4 rather than 8: Table 3 shows the returns fall off). Re-test ropes monthly.

### 18.3 Emergency condition
A load must be moved today (a fallen beam, a stranded boat, a collapsed wall to be pulled off a trapped person). Use only methods whose numbers are in this chapter: a lever with the pole thickened to Table 1, cribbing, a parbuckle with two ropes, two to three turns of rope on a post with a spare turn and a second person on the tail (Table 4, lowest μ), a four-part tackle from a beam rated for twice the sum W + F. Before lifting anything that is on a person, state the alternative (a longer way round with less force), the cost of delay, who consents to the risk, and who is positioned where a failure cannot reach them. Do not use this chapter's numbers to approve a machine that has never been tried at lower load. Test the machine at a quarter of the load first, with nobody under it.

### 18.4 Last-resort condition
No tools beyond hands, sticks and rope. A team-haul with a lever of any straight sound pole at its lowest fulcrum, cribbing with whatever blocks exist, rope round a tree, everybody clear of the line of the rope (a parted rope whips back along its line). Work in short steps. Never put a body part under a load that rests on a lever or a rope; if it must be there, shore it with timber first. Record what was done and what broke, so that the next group can set the load limit.

**Stop rules for every condition.** Stop and re-plan if: a pole, rope, sheave, nut or tooth shows a crack, a creak or a set; a rope smells, glazes or begins to smoke; a bearing is too hot to hold; the hold force on a post rises when the rope gets wet; anyone is under or in line with the load; or a person cannot say what holds the load if the next part fails.

## 19. Failure modes, troubleshooting, maintenance, resources, environment, risks

### 19.1 Failure modes

| Failure | Effect | Detection | Prevention |
|---|---|---|---|
| Lifting pole too thin | Snaps at the fulcrum, load drops | Table 1 before use; proof load | Section 7.3 |
| Fulcrum sinks or rolls | Load falls or lever kicks | Watch the base | Plank under fulcrum |
| Barrel rolls back on the ramp | Crush injury | Section 9.4 | Parbuckle, chocks, stand beside |
| Screw nut strips | Press falls apart | Rating test | Section 10.5 |
| Press handle spins back | Broken arm | Non-locking thread | Locking, pawl |
| Sheave seizes | Efficiency collapses, rope burns | Hand test of block | Grease, bush |
| Tackle beam fails | Load and beam fall | W + F with jerk | 2× rating |
| Rope slips on a wet post | Load runs | Table 4 at the lowest μ | Spare turns, tail person |
| Rope melts or chars lowering | Rope parts | Smell, glaze | Slow lowering |
| Gear tooth snaps | Wheel stops or runs away | Section 13.3 | Wider face, finer check |
| Bearing runs hot | Seizure, fire | Hand test | Grease, longer journal |
| Belt too tight or short | Bearing overload | Section 13.4 | Correct length |
| Flywheel bursts | Fragments | Rim speed | 15 m/s limit, guard |

### 19.2 Troubleshooting
- Effort needed is much greater than the table: friction higher than assumed; find the dry or rough bearing, the rope too big for the sheave, the sheave off line.
- Tackle jams or jumps: rope twisted; sheave grooves of different widths; the blocks twisted together; reeve again.
- Capstan holds in the test but slips in work: the rope is wet or dirty; μ has fallen; add a turn.
- Gear teeth shine and wear one side only: shafts out of line; shim the bearing.
- Screw press is stiff: collar dry; grease it; the collar often costs more than the thread (Table of 10.3).

### 19.3 Maintenance
Grease bearings and screws before each use. Inspect ropes, poles and nuts before each use and after each shock load. Retire ropes that have worn strands, stiff patches or brittle ends. Log every machine's rating, test date and service on a tag and in the register (Ch6A).

### 19.4 Resource use
A lever test and a rope-friction test take about 30 minutes each; a tackle test one hour; a screw press rating half a day including making the load. The materials are poles, rope, stones. Cost of failure to test: a damaged load and an injured person.

### 19.5 Environmental limits
Wet or frozen rope has a lower μ (Table 4); ice on a post can make the hold nearly nil. Hot sun dries and cracks poles; dry rot, rot at the fulcrum and in the soil contact are the main ageing mechanisms. Do not use the numbers for temperatures far outside 0 to 30 °C without testing.

### 19.6 Risks
These machines work with loads that can kill. The most serious risks: standing under a load held by a lever, rope or screw; a parting rope whipping; a rolling load; a flywheel or belt catching clothing; an unguarded gear. The calculations of this chapter are the author's and have not been reviewed by an engineer: they must not be the only basis for lifting anything over people or for using a machine for human lifting (original: safety factor at least 6 to 10 for lifting people).

## 20. Sources and verification status

- **Calculation-checked by the author only:** every number in sections 7 to 16, reproduced by review/calc/A07_ch2B_machines_energy_calc.py (run 2026-12-04, 57 checks pass, 0 fail). Two of my first-run check values were wrong in the script (142.2 for the sliding pull, 148.7 for exercise 3, true 142.1 and 148.2) and were corrected before this text was written. The original's numbers in sections 3 and 4 of Vol07 Chapter 2 all reproduce; the only differences are roundings.
- **Source-supported:** none beyond the author's own derivation and the original's own tables (working stresses of Table 5.1 are the original's). No outside source was consulted this run.
- **Recalled, not re-derived or checked against a source:** the square-thread screw torque formula (section 10.3), the thin-ring hoop stress ρv² (15.3), the belt length and wrap formulas (13.4), the cantilever tooth stress 6Fh/(bt²) (13.3), the tackle friction model and its weight test (11.2, 11.4; own derivation under a constant-efficiency assumption), the capstan equation (the original gives it). Muscle efficiency 20 to 25 % (15.4) is recalled and unverified.
- **ASSUMED (author's inputs, not measurements):** wood-on-wood μ of 0.3, thread μ of 0.10 to 0.25, collar radius 20 mm, allowable thread bearing stress 2 MPa, sheave efficiencies of 0.85 to 0.95 (the original's loss range), circular pitch 40 mm and tooth proportions, belt μ 0.3, waterwheel efficiency 0.60, treadle ΔE 12 J and Cs 0.10, rope diameter 15 mm.
- **Label:** Draft; Calculation-checked. Not specialist-reviewed. No physical test of any procedure, machine or instrument.

Unverified or not done:
- No lever, tackle, press, gear or bearing has been built or tested; all friction and strength inputs are assumptions. A mechanical engineer should check the tooth, nut, screw and pole calculations (7.3, 10.5, 13.3) before they are printed as working rules.
- The tackle model assumes a constant loss per sheave; real friction also depends on load and rope stiffness. The weight test of 11.4 recovers the ideal effort within 2 % in the model only.
- No independent re-run of the script by another person.
- Figures F11 and F12 rendered and viewed after layout fixes; not print-proofed. Planned figures not drawn: a lever and cribbing sequence, a ramp and parbuckle diagram, a screw press, a gear train with pitch diameters, and a belt layout.

## 21. Cross-references

Within A07: Ch1A (units, pendulum, water as a mass standard), Ch1B (sine and cosine tables), Ch1C (arithmetic checks, roots), Ch1D (log tables, e^x), Ch2A (fair tests, balance, friction by board, risk arithmetic, record form), Ch6A (records, check digits). Vol07 original: Ch2 sections 5 (structures; the pole and beam rules used here), 6 to 8 (heat, fluids, electricity), 9 (ropes and chains), 10 (timekeeping), 12 (light and sound), all to be developed. Other volumes named in the original: V4-C1 (thread cutting, hand tools), V5-C1 (waterwheel), V5-C4 and V6-C5 (gearing and lantern pinions), V5-C5 (boats, carts), V6-C1 (raising frames).

## 22. Exercises, with answers (script T12)

1. A pole 2.4 m long with the fulcrum 0.2 m from a 300 kgf stone. Effort? *Answer: 300 × 0.2 ÷ 2.2 = 27.3 kgf.*
2. A windlass crank of 0.35 m on a drum of 0.08 m raises a 25 kg bucket; friction 15 %. Handle force? *Answer: MA 4.375; 25 ÷ 4.375 × 1.15 = 6.57 kgf.*
3. A 300 kg load raised 0.8 m on a 4 m ramp, μ 0.3. Sliding pull and parbuckle pull? *Answer: 148.2 kgf; 30.0 kgf.*
4. A four-part tackle with e = 0.90 lifts 150 kgf 2.5 m. Effort and rope pulled? *Answer: 48.5 kgf; 10 m.*
5. A 300 kgf boat held by 1.5 turns on a post. Hold force at μ 0.3 and at μ 0.15? *Answer: 17.8 kgf; 73.0 kgf.*
6. A waterwheel of 150 W at 4 rpm drives a stone at 60 rpm. Ratio, torque at the wheel and at the stone? *Answer: 15 = 3 × 5; 358 N·m; 23.9 N·m ideal.*
7. A screw with a 0.25 m handle, pitch 8 mm, 15 kgf push: ideal force and force at 15 % efficiency? *Answer: 2,945 kgf; 442 kgf.*
8. A 30 kg bucket raised 12 m: work, and time at 75 W? *Answer: 3,532 J; 47.1 s.*
9. What oak pole diameter is needed at the fulcrum for 300 kgf with a load arm of 0.2 m, at 8 MPa? *Answer: M = 300 × 9.81 × 0.2 = 588.6 N·m; d = (32 × 588.6 ÷ (π × 8×10⁶))^(1/3) = 91 mm (same moment as the 400 kgf, 0.15 m row of Table 1).*
10. Describe in two sentences why a rope that held a boat when dry may not when wet. *Answer: the hold force depends on e^(μθ); a fall in μ from 0.4 to 0.15 makes the grip 23 times weaker at two turns.*

## 23. Proposed correction notes (additive; original retained)

| ID | Where in the original | Original says | Proposed note | Basis |
|---|---|---|---|---|
| C-A07-38 | Ch2 3.1 Example 2 | Crowbar of 3.0 m pole, 400 kgf, fulcrum 0.3 m | Right. Add: the fulcrum carries 444 kgf; the load moves 55.6 mm per 0.5 m hand stroke; the oak pole must be about 114 mm thick (126 softwood) at the original's own working stress (Table 5.1); 91 mm at fulcrum 0.15 m | script T1, T2 |
| C-A07-39 | Ch2 3.3 Example 4 | Sliding 142 kgf; parbuckle ≈ 33 kgf | Right (142.1; 33.3). Add: ramp efficiency 47 %; a sliding barrel holds on this slope (tan θ 0.354 < μ 0.4) but a rolling one does not; the parbuckle anchor takes 33 kgf too | script T4 |
| C-A07-40 | Ch2 3.4 Example 5 | Screw: 70 to 90 % waste, 750 to 2,250 kgf | Right at the range; add the efficiency formula: 20.8 % for thread μ 0.15 alone, 11.7 % with a collar of μ 0.15; the nut needs 36 to 67 mm for 800 to 1,500 kgf at an assumed 2 MPa; a 30 mm core at 1,500 kgf is 20.8 MPa | script T5 |
| C-A07-41 | Ch2 3.5 Example 6 | 5 to 10 % loss per sheave gives 60 to 65 kgf | The 60 to 65 kgf corresponds to e of 0.90 to 0.93 (64.6, 61.3); at 5 % per sheave the effort is 56.7 kgf. Add Table 3, the anchor load W + F = 261 kgf and the weight test | script T6 |
| C-A07-42 | Ch2 3.6 Example 16 and Experiment 10 | Two turns hold 500 kgf with 3.3 kgf at μ 0.4 | Arithmetic right (3.28). Add the μ sensitivity (75.9 kgf at μ 0.15: 23 times more), the heat of lowering, and the error of Experiment 10 (0.358 to 0.411 for ±0.25 kg) | script T7 |
| C-A07-43 | Ch2 3.7 Example 17 | 290 W: 554 N·m and 27.7 N·m ideal | Right. Add the 10 % per stage effect (22.4 N·m at the stone), the pitch geometry, and the cog bending stress 12.7 MPa when one tooth carries the load, at the top of the 8 to 12 MPa oak range; belt length 4.212 m and wrap 162.7° | script T8 |
| C-A07-44 | Ch2 3.8 Example 27 | Pressure 1.23 MPa; 14 % lost; dry wood over half | All right (1.226 MPa, 14.2 %, 56.7 %). Add Table 5 of loss by μ and radius | script T9 |
| C-A07-45 | Ch2 4 energy | Flywheel rim speed under 15 m/s | Add: for a thin ring hoop stress ρv² is only 0.16 MPa (wood) or 1.62 MPa (cast iron) at 15 m/s, so the limit is set by joints and flaws and is very conservative; add flywheel sizing I = ΔE/(Cs ω²), ram impact E/s and 2,065 to 2,581 kcal for a worker's day (muscle efficiency unverified) | script T10 |

C-A07-38, C-A07-39, C-A07-41, C-A07-42 and C-A07-44 are arithmetic or internal-consistency items (Tier 1 candidates). C-A07-40, C-A07-43 and C-A07-45 depend on the author's assumed friction coefficients, tooth proportions and efficiency, and on formulas recalled from standard texts. None is specialist-reviewed.

## 24. What remains in A07 after this supplement

Vol07 Ch2 sections 5 to 12 and the Pass-3 addendum (structures, heat, fluids, electricity and magnetism, ropes and chains, light and sound), Ch3 (chemistry principles), Ch4 (biology and germ theory), Ch5 (earth science, weather, calendar), and Ch6 sections 5, 7 (apprenticeships), 8, 9.4, 11 and the Braille and sign starters.
