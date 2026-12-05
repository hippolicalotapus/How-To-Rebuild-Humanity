# D05 Chapter 2: Lifting, rigging, structural loads and pressure vessels

Volume D05 Mechanical Engineering and Precision Manufacturing. Chapter status: complete draft, written 2026-12-05. Not reviewed by an engineer, a rigger or a boilermaker. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run and are listed in section 23. Every worked number in sections 5 to 15 was computed by `manuscript/D05/calc/ch02_lifting_pressure_calc.py` (output beside it).

Cross-references: A05 (energy and mechanics), D01, D04, D05 by fixed chapter; A04 and A06 by central Alberta library chapter (A04 = vol 4, A06 = vol 6), as their plans were not fixed when this was written. Region: stresses, safety factors and formulas are universal; cold-weather notes (brittle fracture, frozen ground under cribbing, ice in vessels) are central Alberta.

## Purpose and when to use this chapter

Use this chapter whenever you lift, move, support or hold something that can kill if it falls or bursts: an engine, a casting, a beam, a gate, a boiler, a pressure tank, a pipe under water pressure, a hoist, a gin pole. It gives:

1. the **rules that stop deaths** (section 1);
2. the **arithmetic of loads, sling angles, beams, poles and safety factors** (sections 5 to 9);
3. **lifting tackle and rigging practice**: levers, jacks, cribbing, tackle, gin poles and A-frames (sections 10 to 12);
4. **pressure vessels**: why water tests are safe and air tests are not, hoop stress, wall thickness, corrosion, inspection and hydrostatic test (sections 13 to 17);
5. a **worked lifting plan and a worked vessel check** (section 18).

It does not design boilers, steam engines or large structures. Boilers and steam are in A05 ch 10 (central Alberta library vol 5 ch 4 Part 5), which this chapter extends and does not replace. Buildings, bridges and timber structures are A06.

## 1. Warnings first

1. **Never put any part of the body under a load held only by a jack, hoist, rope or lever.** Jacks slip, ropes cut, hoists drop. Put solid blocking or cribbing under the load first, and keep it within a hand's depth of the load as it rises.
2. **Never test a pressure vessel with air or gas.** Air stores thousands of times more energy than water at the same pressure (section 13). Test with water only. If it must be air, the vessel must not be tested by you.
3. **Never use a gas cylinder, propane tank, fire extinguisher, sealed pipe, drum or any vessel of unknown origin as a pressure vessel or a boiler.** The metal, the weld and the corrosion are unknown (A05 ch 10 rule 6).
4. **Never put a person in the line of a load: under, in line with a rope, or in the bight of a rope that can snap back.** A rope or chain that breaks under tension whips; stand to the side and never in the plane of the load.
5. **Never exceed the rated working load of anything.** Unmarked tackle is unrated; use the method of section 9 and a safety factor of at least 8 for rope and chain from unknown stock [UNVERIFIED planning figure, see section 9.3].
6. **Never use a lifting device that has a crack, a bent link, a kinked or crushed rope, a worn thread or a bad weld.** Retire it.
7. **Sudden loads count more than steady loads.** A load dropped through 100 mm onto a rope can produce several times its weight in tension (section 8.4). Take up slack slowly; no jerks.
8. **Stand clear of a lifted load that is moving.** Use a call-and-response signal. One person only gives signals.
9. **Cold steel is brittle.** At −30 °C, some steels shatter under shock that they would take at room temperature. Do not strike, hoist or pressure-test cold steel until it has warmed; test pressure vessels only above about 5 °C (A05 ch 10 §5.6) [UNVERIFIED threshold for brittle fracture].
10. **Do not use this chapter for weapons, explosives or any device intended to store or release energy as a hazard.**

## 2. Prerequisites and cross-references

- D05 ch 1 (shop safety and lock-out) before any of this. D05 ch 4 for stress, bolts and shear. D05 ch 3 for the measuring needed to check wall thickness and wear.
- A05 ch 4 (shafts, belts, driven machines), A05 ch 10 (engines, fuel and steam; boiler rules, valves, hydrostatic test), A05 ch 2 and ch 3 (wheels, windmills, pumps; tackle used at mills).
- A07 ch 6 (principles of force and work) for the theory of levers and moments.
- A06 (library vol 6): timber framing for beams and posts (ch 1), masonry (ch 2), wells and pumps (ch 4), bridges (ch 5), fire safety (ch 6). A04 (library vol 4 ch 2) for forging and welding of chain links and hooks.
- D01 ch 5 (assess salvaged metal) for judging a chain, hook or tank by sight and ring; D01 ch 10 for heat treatment limits.
- D04 ch 1 if any lifting or pressure equipment is electrically driven.
- A03 for crush, fracture and scald care.

## 3. Quantities and units

- **Force** is in newtons (N). A mass of m kg weighs W = m × 9.81 N. A load of 100 kg is about 981 N. In a workshop it is common to speak of "kgf"; this chapter gives both.
- **Moment** is force times perpendicular distance (N m).
- **Stress** σ = F/A (pascals, Pa; 1 MPa = 1 N/mm²).
- **Pressure** is force per area; 1 kPa = 1000 Pa; **gauge pressure** is above atmospheric (101.3 kPa at sea level).
- **Safety factor** SF = breaking load ÷ working load.
- **Working load limit** WLL = breaking load ÷ SF (section 9).
- **Energy** in joules, J. A mass m lifted h metres gains m g h joules.

## 4. Materials and tools

| Item | Use | Substitute or how to make |
|---|---|---|
| Rope of manila, sisal, hemp, or synthetic | Slings, tackle | Three-strand twisted rope from plant fibre (A04 vol 4 ch 5); keep dry; discard if rotted |
| Chain (welded link) | Slings, hoists | Salvaged; examine each link; forge-welded repair is a matter for a smith (A04 ch 2); not for lifting people |
| Wire rope | Slings, guys | Salvaged from elevators or cranes only if undamaged; never use a kinked or flattened section |
| Shackles, hooks, rings | Connections | Forged steel; no cast hooks; the opening of a hook not spread |
| Pulleys (blocks) | Tackle | Wood-shell blocks with iron sheaves (A05 ch 4); sheave diameter at least 8 to 10 rope diameters [UNVERIFIED] |
| Crowbar, lever bars, pry bars | Short moves | Steel bar of at least 25 mm; fulcrum of hardwood |
| Rollers (pipes, logs) | Moving heavy loads | Straight, solid, same diameter |
| Cribbing | Blocking | Hardwood timbers 100 × 100 mm or larger, square cut, stacked in alternating layers; no rotten wood; never use bricks or hollow blocks |
| Screw jack, bottle jack | Raising | Salvaged; test; see section 11 |
| Timber poles (gin pole, shear legs, A-frame) | Raising | Sound spruce or pine, straight and free of rot; section 12 |
| Chain hoist, ratchet lever hoist | Raising | Salvaged; test with a known load |
| Hydraulic jack | Raising | Salvaged; never exceed rating; stop on cribbing |
| Pressure gauge | Pressure test | Salvaged; calibrate against a water column (a 10 m column gives about 98 kPa) |
| Hand test pump | Hydrostatic test | Salvaged or made; see section 15 |
| Calipers, hammer, light | Wall inspection | Ch 3 |

## 5. Loads, moments and the lever

### 5.1 The lever

A lever in balance: F₁ d₁ = F₂ d₂ for forces perpendicular to the lever (MECHANICS-001 item 053). A 1 N load at 300 mm balances 3 N at 100 mm. A crowbar 1.2 m long with a fulcrum at 0.1 m from the load gives a mechanical advantage of 11 (1.1 m / 0.1 m), before friction. The lever's own weight and the fulcrum's strength both matter: the fulcrum carries the **sum** of the two forces.

### 5.2 The inclined plane and rolling loads

Mechanical advantage of a ramp = slope length ÷ vertical rise (MECHANICS-001 item 054): 600 mm ÷ 150 mm = 4 (ideal). Friction on a rough ramp can double the force needed. To roll a load on logs or pipes, lay the rollers at right angles to the direction of travel; the load moves forward at half the roller speed; carry the rear rollers forward. Keep fingers out from between roller and load.

### 5.3 Tackle (block and fall)

A tackle with n rope segments supporting the moving block gives an ideal mechanical advantage of n (count the supporting segments, not the wheels; MECHANICS-001 item 055). Friction in blocks reduces it. A rule: assume efficiency of about 0.9 per sheave for good blocks with bearings and 0.8 per sheave for plain ones [UNVERIFIED]; for a tackle of n parts the efficiency falls with the number of sheaves.

Worked example: a 4-part tackle (four supporting segments) lifting 400 kg: ideal pull = 400 × 9.81 / 4 = 981 N (100 kgf). With 4 sheaves at 0.9 each (0.9⁴ = 0.66), actual pull is 981 / 0.66 = 1,490 N (152 kgf). The rope must carry the pull, and the **upper block and its anchor carry the load plus the pull**: about 3,924 + 1,490 = 5,414 N (load 400 × 9.81 = 3,924 N), which is why the anchor is the weak link.

## 6. Sling angles

A two-leg sling lifting a load W with each leg at angle θ above the horizontal carries a tension per leg of

T = W / (2 sin θ).

The result from the script (T1), for a 500 kg load (W = 4,905 N):

| Leg angle above horizontal | Tension per leg | Tension per leg / load weight |
|---|---|---|
| 90° (vertical legs) | 2,452 N (250 kgf) | 0.50 |
| 60° | 2,832 N (289 kgf) | 0.58 |
| 45° | 3,468 N (354 kgf) | 0.71 |
| 30° | 4,905 N (500 kgf) | 1.00 |
| 20° | 7,171 N (731 kgf) | 1.46 |
| 10° | 14,123 N (1,440 kgf) | 2.88 |

**Rule: never use a sling at less than 45° above horizontal if you can avoid it; never below 30°.** At 10° each leg carries nearly three times the load. Use a longer sling, or a spreader bar (a stiff beam that takes the squeeze so that legs hang vertically). A sling around a sharp corner loses much of its strength; pad the corner with wood or cloth, and if there is no padding, reduce the working load by half or more [UNVERIFIED planning figure].

## 7. Beams and posts

### 7.1 Beam in bending

For a simply supported beam of span L with a central load W:

- Maximum moment M = W L / 4.
- Section modulus of a rectangle of width b and depth h: Z = b h² / 6.
- Maximum bending stress σ = M / Z.
- Mid-span deflection δ = W L³ / (48 E I), with I = b h³ / 12 and E the modulus.

**The beam is strong in its depth.** Stand a plank on edge (deep) rather than lay it flat: for a 50 × 100 plank, Z on edge is 83,300 mm³ and flat is 41,700 mm³, a factor of 2 in strength and a factor of 4 in stiffness.

Worked results (script T2; self-weight ignored):

| Beam | Span | Load | Stress | Deflection |
|---|---|---|---|---|
| Timber 100 × 200 mm (E = 10 GPa [UNVERIFIED]) | 3.0 m | 500 kg | 5.5 MPa | 4.1 mm (L/725) |
| Same timber | 3.0 m | 1000 kg | 11.0 MPa | 8.3 mm (L/362) |
| Steel bar 50 × 100 mm (E = 200 GPa) | 2.0 m | 500 kg | 29.4 MPa | 1.0 mm (L/2039) |

Compare stress with the allowable (section 9). Allowable bending stress in sound softwood is a small fraction of the ultimate. Timber allowable stresses for a given species and grade depend on moisture, knots and duration of load; they were not looked up for this chapter [UNVERIFIED]; see A06 vol 6 ch 1 for timber loads. For lifting, a conservative working stress for clear, dry spruce is about 5 MPa in bending [UNVERIFIED planning figure] and the 500 kg example above is slightly over that limit (5.5 MPa) with no allowance for the shock of lifting or for self-weight: the 1000 kg case is **over**.

**Check the self-weight and the shock.** Add the beam's weight (steel bar 50 × 100 × 2000 mm is 78.5 kg) and use a dynamic factor of at least 1.5 to 2 for a hoist lift [UNVERIFIED planning factor].

### 7.2 Posts and poles in compression (Euler)

A slender pole pinned at both ends buckles at a critical load P_cr = π² E I / L². For a round timber pole of diameter d, I = π d⁴ / 64. Script T3 (E = 10 GPa [UNVERIFIED]):

| Pole | Critical load | One-fifth of critical |
|---|---|---|
| d 150 mm, L 4.0 m | 153 kN (15,600 kgf) | 3,125 kgf |
| d 150 mm, L 6.0 m | 68 kN (6,945 kgf) | 1,390 kgf |
| d 100 mm, L 4.0 m | 30 kN (3,087 kgf) | 617 kgf |

Doubling length cuts the load to a quarter. A safety factor of 5 on buckling is the minimum for a gin pole or shear leg, which may also be bent by side loads and guy tension; this is a **planning figure**, not a code [UNVERIFIED]. Short stubby posts fail by crushing, not buckling; slender ones by buckling first.

### 7.3 Supporting a platform, a gate or a hoist beam

Always trace the load path from the hook **down** to firm ground: hook, sling, beam, supports, posts, footings, soil. The load is carried only as strongly as the weakest part. A hoist beam hung from a roof rafter may be fine for the rafter and ruinous for the wall below it. Frozen ground is strong when frozen and soft in the thaw; footings must not depend on frost (A06).

## 8. Dynamic loads and shock

### 8.1 The static load is a minimum

A load hung slowly gives its weight W. A load dropped through a height h onto a rope with stiffness k (N/m) gives a peak force F = W + √(W² + 2 W k h) (energy balance), which for a stiff rope is many times W. A steel-wire rope of 12 mm diameter and 10 m length has a stiffness of the order of 10⁶ N/m [rough, UNVERIFIED]; a 500 kg load (4,905 N) dropped 0.1 m gives a peak of 4,905 + √(4,905² + 2 × 4,905 × 10⁶ × 0.1) ≈ 4,905 + 31,300 ≈ 36 kN, **more than seven times the load**. A rope of manila is more elastic and softens the blow.

### 8.2 Rules to hold the shock down

1. Take up slack slowly; never "snatch" a load.
2. Do not lift with rope slack in a tackle.
3. Brake with friction, not by snubbing against a post (a snub of a moving rope can create a shock).
4. A hoist or winch has a **brake or pawl** that holds when the handle is released.

## 9. Safety factors and working loads

### 9.1 What the factor is for

The breaking load of a rope, chain or link is found only by breaking it. The safety factor covers: unknown flaws, wear, shock, uneven load sharing among legs, knots and bends that weaken (a knot can reduce rope strength to about half or less [UNVERIFIED]), errors in the weight estimate, and human error.

### 9.2 Planning values

| Item | Safety factor (planning figure) |
|---|---|
| New rope, plant fibre | 8 to 10 |
| New wire rope or new chain, known quality | 5 |
| Salvaged, unknown quality, wear unknown | 8 or more |
| Hooks, shackles, rings, forged and marked | 5 |
| Timber, clear and dry | 4 to 6 on ultimate [UNVERIFIED] |
| Lifting of people | Not covered here; do not lift people with improvised tackle |

All the values above are **planning figures** chosen for safety, not taken from a standard [UNVERIFIED]. A modern rigging standard for wire rope or chain may allow a lower factor on rated, inspected tackle with a maker's certificate, but that does not apply to salvaged, uncertified tackle.

### 9.3 Proof-testing salvaged tackle

If you cannot know the rating, you can find a lower bound by proof testing. Hang a test mass on the tackle at a safe place (the mass resting on cribbing within a hand's depth of the ground, nobody under it or in the line), lift it clear of the ground by 50 mm and hold for five minutes. The proof load should be at least 1.5 to 2 times the **working load you want** [UNVERIFIED planning figure]. Inspect after. Passing a proof test says the item did not fail then; it does not tell you the breaking load. Worn, rusted or flawed parts that pass should still be derated, and their working load is set at **half the proof load** at most, which gives a factor of 2 against the proof, not against breakage.

### 9.4 Worked examples

- A rope breaks at 20,000 N when new. With a safety factor of 5, WLL = 4,000 N (408 kgf); with 8, WLL = 2,500 N (255 kgf) (script T4).
- A salvaged chain breaks at 9,000 N when tested (a link broken in a tensile test on a spare). With a safety factor of 10 for old chain, WLL = 900 N (92 kgf).

## 10. Moving and raising small to medium loads

### 10.1 Levers and rollers (loads to several hundred kilograms)

1. Lift in small steps, 20 to 50 mm at a time, and cribb after each step.
2. Never put the fulcrum on loose ground; place a flat hardwood plank under the fulcrum.
3. The person on the lever stands so that a slip of the bar does not throw them against the load.
4. Move a heavy object on rollers with the load centred and rollers parallel; never put a hand between roller and load.

### 10.2 Cribbing

1. Hardwood blocks at least 100 × 100 mm; length at least three times the width.
2. Stack in alternating layers at right angles ("log cabin"), at most three times as high as the width of the base [UNVERIFIED planning figure].
3. Support on a flat, firm base; in the central Alberta thaw, firm ground softens and the stack can sink; use planks to spread the load.
4. Fit the crib while the load is still moving upward, so that no load is held by the jack alone.
5. Never use wet logs, rotten wood, bricks, concrete blocks or any material that can split suddenly.

### 10.3 Screw jacks and hydraulic jacks

A screw jack of lead p and handle radius r with efficiency η: effort F = W p / (2 π r η). For W = 2000 kg (19,620 N), lead 6 mm, handle 0.5 m and η = 0.25, F = 150 N (script T5). A **self-locking** screw (low efficiency, below 0.5) holds the load when the effort is released; a **rolling or high-efficiency** screw can run back. Do not rely on any jack alone.

Rules:
- Jack on a firm, flat base (a hardwood plank), vertical, never inclined.
- Raise in small steps and crib at each step; lower by hand back on to the crib.
- A hydraulic jack that leaks down is a hazard; crib at once.
- Never exceed the rated load; test any salvaged hydraulic jack by lifting a known load and watching for sink-back over five minutes.

## 11. Chain hoists, winches and tackle

1. **Inspect** the chain, hooks, latch, brake, and the housing for cracks before each use.
2. **Test brake**: lift a load 50 mm and hold for five minutes. It must not creep.
3. **Hook the load in the throat**, never on the tip; use a hook latch.
4. **Anchor** the hoist to a point rated for **at least the load times the safety factor**, preferably a beam or tree trunk or a tripod, not a rafter whose strength you do not know.
5. **Pull straight**; a chain loaded sideways over its pocket is weaker.
6. **Never exceed the hand effort** of one person; if a hoist needs more than one person on the chain, it is overloaded.
7. **Do not use the hoist as a tie-down or a tow**.
8. **Stop at the limit** of the chain; never force the last link.

## 12. Gin poles, shear legs and A-frames

### 12.1 When used

A gin pole or shear legs lift engines, boilers, building components and mill parts. They are risky: the loads are large and the stability margin small. Plan the lift on paper first.

### 12.2 A gin pole

A single pole stands near-vertical, leaning slightly toward the load, held by at least three guys at 120° (four is better), anchored to deadmen buried in firm ground. A tackle hangs from the top.

1. **Pole length** at least the lift height plus 1.5 m of working clearance at the top and 1 m in the ground or on a base block.
2. **Pole diameter**: from section 7.2, with safety factor 5. The pole carries the load plus the tackle pull plus a guy tension, so the true compressive load is **well above** the load being lifted. A rough rule: assume 2 to 3 times the load [UNVERIFIED planning figure].
3. **Guys**: wire rope or rope with a breaking strength several times the horizontal component. Anchors: a log buried 1.2 m deep, 1.5 m long, placed at right angles to the guy and backfilled with tamped earth [UNVERIFIED]; in frozen ground do not rely on frozen soil.
4. **Base**: a flat timber footing or a hole in firm ground; the foot must not slide; chock it with stakes.
5. **Raising the pole**: a guyed pole is raised from a prone position by a team with tackle on the foot-end guy and a lever from the top end; keep people out from under the arc.

### 12.3 Shear legs and A-frames

Two poles lashed or bolted at the top and spread at the base, with a back guy to hold them. The back guy takes much of the load; anchor it for **at least the load**. Lean the legs toward the load. The spread at the base is 1/3 to 1/2 of the leg length. [UNVERIFIED planning figure.]

### 12.4 Tripod

Three poles lashed at the top. Stable if the load hangs well inside the footprint and the feet are chocked. Check that a leg does not kick out.

### 12.5 Stability check of any lift

1. Weigh or estimate the load; add 30 % [UNVERIFIED planning margin].
2. Find the **centre of gravity**: hang the load slightly above ground and see which way it tilts; lower and re-rig until it hangs level.
3. Trace the load path to the ground.
4. Plan the signals, the clear area, the order of steps and the plan for a failure ("if the rope fails, the load falls here; nobody stands here").
5. Do a trial lift of 50 mm; hold; look.

## 13. Pressure vessels: why water and air are different

### 13.1 Stored energy

A vessel full of **water** at pressure holds very little energy because water is almost incompressible. A vessel of **air or gas** at the same pressure stores far more, because the gas expands when the vessel opens.

Worked comparison for a 100 L vessel at 800 kPa gauge (900 kPa absolute; script T7):

- Air: adiabatic expansion energy about 105 kJ; the isothermal upper limit about 197 kJ.
- Water (compressibility energy ½ ΔP² V / K, K = 2.2 GPa [UNVERIFIED]): about 15 J.

The ratio is about 7,200 to 1. 105 kJ is the energy of a 100 kg mass falling 107 m. For a failing vessel this is the energy available to throw fragments and the blast. A single litre of trapped air at 800 kPa gauge (script T9) holds about 1,050 J, which is why **trapped air pockets in a water-filled vessel are dangerous**: bleed all air from the highest point before pressurising.

**Conclusion.** Test with water. Never test, or pressurise, a vessel of unknown condition with air. Even a "small" air receiver can kill.

### 13.2 What is a pressure vessel here

Any closed container holding fluid above atmospheric pressure: a boiler, a compressed-air receiver, a hydraulic accumulator, a water pressure tank, a pipe with a blocked end, a still, a pressure cooker, a gas cylinder. Open-topped tanks and pipes at gravity head are not pressure vessels, but see section 17.

## 14. Wall thickness: the thin-wall formulas

For a cylinder of mean diameter D and wall thickness t under internal gauge pressure P, valid when D/t is above about 20:

- **Hoop (circumferential) stress** σ_h = P D / (2 t). This is the larger stress and it splits the vessel along its length.
- **Axial (longitudinal) stress** σ_a = P D / (4 t), half the hoop stress.
- **Required thickness** t = P D / (2 S E), where S is the allowable stress and E is the joint efficiency (1.0 for a seamless shell, 0.55 to 0.8 for riveted seams, A05 ch 10 §5.4), plus a **corrosion allowance**.

Example (script T6): P = 0.8 MPa, D = 0.5 m.

| Wall t | Hoop stress | Axial stress | D/t |
|---|---|---|---|
| 3 mm | 66.7 MPa | 33.3 MPa | 167 |
| 5 mm | 40.0 MPa | 20.0 MPa | 100 |
| 8 mm | 25.0 MPa | 12.5 MPa | 62 |

For S = 100 MPa and E = 0.7: required t = 2.86 mm; with a 3 mm corrosion allowance, 5.86 mm. A 6 mm shell passes only if sound. If pitting reduces the remaining wall to 2.5 mm, the hoop stress in the plate is 80 MPa, and at a seam of efficiency 0.7 it is 80 / 0.7 = 114 MPa, above the allowable of 100 MPa. The allowable S for **old, salvaged steel is not known**; the central Alberta text uses about 60 MPa for mild steel boiler plate with a safety factor built in (library vol 5 ch 4 §5.4, CHECK). Use S = 60 MPa until you have measured the steel (hardness or a tensile test on a coupon, D05 ch 3 and D01 ch 5) [UNVERIFIED].

**Flat ends, flat plates and large openings.** Flat plates in a pressure vessel are the weak point: a flat end of diameter D under pressure P behaves as a bending plate and needs far greater thickness than a dished (domed) end; stays or ribs are required. The thin-wall formula does not apply. Seek the advice of a boilermaker; do not make a flat-ended vessel above 70 kPa without one [carried from A05 ch 10 §5.1 rule 12].

**Corners and nozzles.** Every hole weakens the shell and concentrates stress. Reinforce openings; keep them away from seams and from each other by at least two hole diameters [UNVERIFIED planning figure].

## 15. Inspection and hydrostatic test

### 15.1 Inspect before test

1. Read and record any **data plate** (maximum allowable working pressure, year, maker). Never exceed a stamped pressure and derate for age.
2. Inside and out with a bright light and a mirror: pitting, rust, cracks around seams, bulges, patches, grooving.
3. **Hammer test**: tap along and across the shell; a clear ring is sound, a dull note is thin or cracked.
4. **Measure the wall thickness** at several places with calipers at an open edge, or by drilling a small hole and measuring (then plug it with a screwed plug and re-test), and compare with the required thickness (section 14).
5. A pit deeper than one third of the wall: derate sharply or scrap the vessel (A05 ch 10).
6. Look for **welds that were repaired**; an unknown weld is a hazard; do not pressurise a patched or welded vessel without a pressure-qualified welder's work and a test.

### 15.2 Hydrostatic test, step by step

1. **Water at least 15 °C**, shop above 5 °C; cold steel can shatter (A05 ch 10 §5.6).
2. **Fill completely**; vent every high point until the vessel is full of water and nothing but water runs out. Close vents.
3. Fit a **gauge** of range 1.5 to 2 times the test pressure and a **hand pump**; check the gauge against a known water column (a 10 m column is about 98 kPa).
4. **Everyone stands clear** behind a wall, mound or heavy barrier. Only one person at the pump, positioned so that a hose or fitting that blows off does not hit them.
5. Raise the pressure **slowly** to 1.5 times the working pressure (never above 1.5 times the stamped pressure of a salvaged vessel). The volume of water needed to raise the pressure is small: for a 200 L vessel with a pressure rise of 1.2 MPa, the water compresses by only about 109 mL (script T8), plus the swelling of the shell and any trapped air; **a pump that takes much more water than that indicates leakage or trapped air**.
6. **Hold at least 30 minutes**. Watch the gauge and every seam, fitting and weld. Pressure must not fall.
7. Release the pressure slowly. Mark leaks with chalk. Repair and repeat.
8. **Label** with working pressure and test date.
9. Retest yearly and after any repair.

### 15.3 Working pressure

Working pressure is set at no more than the pressure that makes the **hoop stress equal to the allowable stress S** in the worst section of the vessel, **after** subtracting the corrosion allowance, and never above the stamped pressure. A vessel fails the test if it leaks, bulges or shows permanent set. A vessel that has been proof tested at 1.5 times its working pressure has stress at test of 1.5 times the working stress.

### 15.4 Safety devices

1. **A safety (relief) valve** between the vessel and any stop valve; sized to pass the maximum rate of fluid the source can supply (A05 ch 10 §5.2). **Never put a stop valve between the vessel and its safety valve.**
2. **A pressure gauge**.
3. **A drain** at the lowest point and a vent at the highest.
4. **A label with working pressure**.

## 16. Water pressure in pipes and tanks

1. **Head and pressure.** Static pressure is 9.81 kPa per metre of water column (WATER-ENGINEERING-001 item 071). 20 m gives 196 kPa (script T10). A pipe at the bottom of a hill carries the whole head of the column above it.
2. **Water hammer.** Stopping flowing water suddenly creates a pressure surge many times the static pressure; close valves slowly; fit an air chamber or a relief on long pipes.
3. **Freezing.** Water expands when it freezes; a full tank or pipe can burst in a hard frost. Drain or insulate (central Alberta; A06 vol 6 ch 3 and ch 4).
4. **Tanks and gates.** The force on a vertical gate of width b, depth h is F = ρ g b h² / 2. A gate 1 m wide under 2 m of water carries 19.6 kN (about 2,000 kgf) (script T11). Open tanks, flume walls and dam boards fail by pushing, not by bursting; brace them.
5. **Hydraulic ram** and pumps: see WATER-ENGINEERING-001 items 067 to 071 and A05 ch 3. No improvised pressure vessels for the ram air chamber; use rated components or a vessel tested as in section 15 [carried from the water-engineering note].

## 17. Condition tiers

- **Standard**: rated tackle with maker's tags; certified vessels with inspection records; use the maker's loads.
- **Resource-constrained**: salvaged tackle, proof tested and derated (section 9.3); vessels inspected and hydro-tested (section 15); timber poles chosen by section 7; a written lift plan for any lift over 500 kg.
- **Emergency**: use levers, rollers and cribbing; avoid overhead lifts; do not use pressure vessels at all if a gravity or open system will do (an open tank on a hill, a hand pump).

## 18. Worked examples

### 18.1 Lifting an engine of 400 kg with a gin pole, in outline

1. Load: 400 kg + 30 % margin = 520 kg = 5,100 N.
2. Tackle: a 4-part tackle gives a rope pull of about 5,100 / 4 / 0.66 = 1,930 N (197 kgf) with friction; a salvaged hoist is better.
3. Pole: the compressive load is the load plus the pull, plus a guy component, taken as 2.5 × 5,100 = 12,750 N. A 150 mm pole of 4 m has P_cr 153 kN; one-fifth is 30.7 kN (3,125 kgf). OK. The same pole at 6 m has one-fifth of 68 kN = 13.6 kN: just passes; a 100 mm pole of 4 m fails at one-fifth of 30.3 kN = 6.1 kN.
4. Rope: breaking strength at least 8 × 1,930 N = 15,440 N.
5. Anchors: guys at 120° each to a deadman; at least four.
6. Trial: lift 50 mm, hold five minutes, inspect, then continue; crib at each step.

### 18.2 A salvaged air receiver

A 100 L tank is found, with a rusted outer wall and no plate. Diameter 0.4 m, wall 3 mm measured at an open flange; one internal pit 1.8 mm deep.

1. Remaining wall at the pit: 3 − 1.8 = 1.2 mm; the pit exceeds one third of the wall (1 mm). **Scrap it as a pressure vessel.**
2. Even sound, S = 60 MPa and E = 0.7 would permit P = 2 S E t / D = 2 × 60 × 0.7 × 3 / 400 = 0.63 MPa before corrosion allowance; with a 1 mm corrosion allowance, P = 2 × 60 × 0.7 × 2 / 400 = 0.42 MPa. At that pressure the stored energy is still tens of kilojoules.
3. Use it as an **open** or **vented** water or oil tank; keep the vent clear.

## 19. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Rope or sling frays or cuts | Sharp corner, overload, sheave too small | Pad corners; use larger sheaves; replace |
| Sling angle too low | Short legs, wide hook spacing | Longer legs or a spreader |
| Load swings | Centre of gravity off | Re-rig; tag lines |
| Pole kicks out | Foot not chocked; guys loose | Chock, re-tension; use a base plate |
| Jack tilts | Soft base, inclined | Plank under jack; level; crib |
| Hoist creeps | Brake worn | Retire; use another |
| Tank weeps at seam | Seam leaks or corrosion | Mark; do not weld; retire or derate |
| Gauge reads but drifts | Gauge fault or leak | Replace gauge; look for leak |
| Pump takes more water than expected | Trapped air or leak | Vent; find leak |
| Vessel bulges | Overstress | Stop; release; scrap |
| Cold steel cracks | Brittle fracture | Warm; do not strike cold steel |

## 20. Maintenance and records

Keep a **lifting register**: each rope, chain, hook, jack and hoist with an identifying mark, source, test date, proof load, and condition. Retest at least yearly and after any shock load or damage. Keep ropes dry and off the ground; do not store near heat or lime. Oil chain and wire rope lightly. Keep a **vessel register**: data plate, wall thickness readings, test date, working pressure, repairs.

## 21. Quick-reference table

| Quantity | Formula or value | Notes |
|---|---|---|
| Weight | W = 9.81 m | |
| Lever | F₁ d₁ = F₂ d₂ | |
| Tackle | ideal MA = number of supporting segments | friction reduces it |
| Two-leg sling | T = W / (2 sin θ) | keep θ ≥ 45° |
| Beam, central load | M = WL/4, σ = M/Z, δ = WL³/(48 E I) | |
| Euler pole | P_cr = π² E I / L² | use one-fifth or less |
| Safety factors | rope 8 to 10; chain/wire 5; salvaged 8+ | planning figures |
| Hoop stress | σ = P D / (2 t) | |
| Axial stress | σ = P D / (4 t) | |
| Water head | 9.81 kPa per m | |
| Test pressure | 1.5 × working, water only | |
| Test water temperature | ≥ 15 °C; shop ≥ 5 °C | |
| Air/water energy ratio | about 7,000 : 1 at 800 kPa | |
| Gate force | F = ρ g b h² / 2 | |

## 22. Figure list

1. **F-D05-08.** Sling angle diagram: legs at 90°, 60°, 45°, 30°, 10° with tension multipliers.
2. **F-D05-09.** Block and tackle: 2-, 3- and 4-part reeving with the count of supporting segments marked.
3. **F-D05-10.** Cribbing: log-cabin stack, correct and incorrect; jack on plank.
4. **F-D05-11.** Gin pole: pole, base, four guys, deadmen, tackle, load, with the clear zone shaded.
5. **F-D05-12.** Shear legs with back guy and load path.
6. **F-D05-13.** Beam on edge versus flat, with stress distribution.
7. **F-D05-14.** Pressure vessel: hoop and axial stress directions on a cylinder.
8. **F-D05-15.** Hydrostatic test rig: vessel, vent, hand pump, gauge, barrier and operator position.
9. **F-D05-16.** Safety-valve layout: no stop valve between vessel and relief.

## 23. Sources, verification notes and open items

- Source for the safety rules and boiler procedures: `central-alberta-library/v05-c04-engines-machines.md`, Part 0 (hazard table, lifting and crushing), §4.1 (pump energy), Part 5 (§5.1 rules, §5.2 relief valve, §5.4 shell thickness and inspection, §5.6 hydrostatic test, §5.8 emergency drill). Those figures are marked CHECK there and keep their uncertainty here.
- Source for levers, inclined plane, pulley and the hydraulic and head notes: `development/MECHANICS-001.md` (items 053 to 055), `development/MECHANICS-002.md` (items 061 to 063, 066), `development/WATER-ENGINEERING-001.md` (items 070, 071). Those items were tabletop demonstrations; the full-scale loads here are derived by this chapter and have not been tested.
- Formulas (sling, beam bending, Euler buckling, thin-wall stress, energy of compressed gas) are standard mechanics; arithmetic was run in `manuscript/D05/calc/ch02_lifting_pressure_calc.py`. The stiffness of rope in section 8.1 and the water compressibility are rough figures.
- **Open [UNVERIFIED] items for the verifier**: modulus of timber (10 GPa) and its allowable stress (5 MPa); steel allowable stress for old plate (60 MPa carried); safety factors in section 9.2; the 1.5× proof rule; cribbing height rule; deadman dimensions; gin pole load multiplier; shear-leg spread; sheave diameter rule; sheave efficiency; knot strength loss; sling around a corner; brittle fracture temperature; opening spacing; water compressibility; rope stiffness in the shock example.
- **No web lookups were made in this run.** No test, standard or regulation was read. Alberta pressure-vessel regulation is not quoted; the central Alberta text refers to a provincial boiler safety body [CHECK] and a community should find out what rules apply to it.
- Not covered and sent elsewhere: boilers and steam engines in full (A05 ch 10); large structures and bridges (A06); gas cylinders and fuels (A05 ch 5, ch 8, ch 10); hydraulic and pneumatic tools (D05 ch 11).
