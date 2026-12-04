# Volume 7, Chapter 2 — Physics & Mechanics for Builders
### Forces, Levers, Heat, Fluids, Electricity & Magnetism

*Private working text, "How To Rebuild Humanity". Pass 1 draft + Revision passes 1–2 (see log at end).*

**Purpose.** Every machine in this book — the waterwheel (V5-C1), the forge (V4-C2), the kiln (V4-C3), the cart (V5-C5) — obeys the same few laws. A person who understands them can *calculate* before building, instead of guessing and wasting scarce timber, iron and days. This chapter gives the laws in plain language, with worked examples you can check with a pencil and experiments you can do with salvage and hand tools. It does not repeat construction details found elsewhere; see cross-references (§17). Arithmetic and unit conversion are taught in V7-C1; chemistry of fuels, metals and lime in V7-C3.

**Conventions.** SI units are used, with kilogram-force (kgf) as a "feel" unit because people weigh things in kilograms. **1 kgf = 9.81 N ≈ 10 N.** Where numbers are rules of thumb they are marked *(approx.)*. Always test a structure with a load well below what you plan to use, and stand clear when testing. Carry units through every line; if the units do not come out right, the formula is wrong.

**Index of worked examples.**

| Ex | Subject | § | Ex | Subject | § |
|---|---|---|---|---|---|
| 1 | Dragging a sledge | 2.1 | 14 | Orifice / leaking barrel | 7.3 |
| 2 | Crowbar | 3.1 | 15 | Wire line loss | 8.1 |
| 3 | Well windlass | 3.2 | 16 | Rope on a post | 3.6 |
| 4 | Ramp & parbuckle | 3.3 | 17 | Gears & belts | 3.7 |
| 5 | Screw press | 3.4 | 18 | Iron tie rod | 5.1 |
| 6 | Block and tackle | 3.5 | 19 | Joist capacity | 5.2 |
| 7 | Lifting water | 4 | 20 | Roof truss thrust | 5.3 |
| 8 | Beam edge vs flat | 5.2 | 21 | Post buckling | 5.5 |
| 9 | Hot bath fuel | 6.1 | 22 | Footing pressure | 5.6 |
| 10 | Shrink-fit tire | 6.3 | 23 | Wall heat loss | 6.2 |
| 11 | Log raft | 7.1 | 24 | Burning glass | 12.1 |
| 12 | Gravity water head | 7.2 | 25 | Wheel over a step *(new)* | 5.8 |
| 13 | Hydraulic press | 7.2 | 26 | Log bridge *(new)* | 5.9 |
| | | | 27 | Bearing load *(new)* | 3.8 |
| | | | 28 | Battery & load *(new)* | 8.2 |

---

## 1. Measuring Things First

Physics starts with measurement. Without electricity you can still make:

| Quantity | Tool you can make | Notes |
|---|---|---|
| Length | Marked stick, knotted cord, dividers | Agree a standard (e.g., a "foot" stick) and copy it exactly; keep one master stick safe. |
| Mass / weight | Equal-arm balance (a beam with a pivot at center and two pans) | Compare against known masses: a litre of fresh water = 1 kg. |
| Volume | Marked containers | 1 litre = 1000 cm³ = a cube 10 cm on a side. |
| Time | Pendulum, sand glass, water clock, counting pulse | See Experiment 7. |
| Angle / slope | Plumb line + triangle, water level | Water in a clear tube or a trough finds level exactly. |
| Temperature | Feel, colors of hot iron, melting of known materials | Crude only; see §6. |

**Making a balance:** a straight stiff stick, pivot hole exactly at the middle, two equal pans hung equal distances from the pivot. If it hangs level when empty, it is true. Swap the two sides' contents to detect unequal arms: if the reading changes, the arms are unequal. (Trick: for unequal arms, the true mass is the square root of the product of the two readings.)

**Common mistake:** trusting a single measurement. Measure twice, from opposite ends, and average.

---

## 2. Force, Mass, Weight, Friction

**Force** is a push or pull, measured in newtons (N). **Weight** = force of gravity on a mass: **W = m × g**, with g ≈ 9.81 m/s². A 70 kg person weighs about 687 N.

**Newton's three laws, in builder language:**
1. Things at rest stay at rest, and things moving stay moving, unless a net force acts. (A loaded cart keeps rolling; it stops only because of friction and slope.)
2. **F = m × a.** Pushing a heavy thing makes it speed up slowly. Pushing 100 kg with 200 N gives a = 2 m/s².
3. Every push has an equal push back. A pole pushed against the river bottom moves the boat; a wall holds you up because it pushes back.

### 2.1 Friction

Friction force **F = μ × N**, where N is the force pressing the surfaces together and μ is the coefficient of friction.

| Surfaces | μ (approx.) |
|---|---|
| Wood on wood (sliding, dry) | 0.3 – 0.5 |
| Iron on iron, dry and clean | 0.5 – 0.8 (it can seize and gall) |
| Iron on iron, oiled/greased | 0.1 – 0.2 |
| Rope on rough wood | 0.4 – 0.6 |
| Leather on iron | 0.4 – 0.6 |
| Wood on wet ice | 0.03 – 0.05 |
| Rolling (cart wheel on firm road) | 0.02 – 0.05 |
| Rolling (cart wheel in soft sand/mud) | 0.15 – 0.3 |

Key points: friction depends little on contact area; it depends on load and the material pair. Rolling beats sliding by roughly ten times — which is why logs, rollers, wheels and greased axles transformed human work. Static friction (just before sliding) is a bit higher than sliding friction, which is why a load "breaks loose" and then moves more easily.

**Worked Example 1 — dragging a sledge.** A sledge and load weigh 300 kg on bare dry ground, μ ≈ 0.4. Pull needed to keep it moving ≈ 0.4 × 300 kgf = 120 kgf ≈ 1,177 N — about four or five strong people. On log rollers (effective μ ≈ 0.05): 0.05 × 300 = 15 kgf, one person.

### 2.2 Experiment 1 — Measure friction with a tilted board
1. Lay a board; put a block of the material on it.
2. Slowly raise one end until the block just starts to slide.
3. Measure the board's rise ÷ run (horizontal length). That ratio is **tan θ = μ**.

Example: rise 0.4 m over run 1.0 m → μ ≈ 0.4. No scale needed. Repeat five times and average.

---

## 3. Levers, Wheels, Ramps, Screws, Pulleys, Gears

All "simple machines" trade **force for distance**. You never get more *work* out than you put in; friction makes you get less.

> **Work = Force × Distance moved in the direction of the force.** (Unit: joule, J = N·m.)
> **Mechanical advantage (MA)** = load force ÷ effort force (ideal).

### 3.1 The lever
Balance rule: **Effort × effort arm = Load × load arm**, arms measured from the fulcrum.

**Worked Example 2 — crowbar on a boulder.** A stone end needs 400 kgf (3,924 N) of lift. A 3.0 m pole, fulcrum (a rock) 0.3 m from the load; effort arm = 2.7 m.
Effort = 400 × 0.3 ÷ 2.7 = **44.4 kgf ≈ 436 N**. MA = 9. Moving the fulcrum to 0.15 m: effort = 400 × 0.15 ÷ 2.85 = 21 kgf. The hand moves 2.85 ÷ 0.15 = 19 times farther than the stone — the trade.

Three classes: (1) fulcrum in middle — crowbar, seesaw; (2) load in middle — wheelbarrow, nutcracker; (3) effort in middle — tongs, fishing rod (gives speed, not force).

**Common mistakes:** measuring arms to the wrong point; using a pole that bends (wastes motion) or snaps — green or knotty wood at the fulcrum fails first.

### 3.2 Wheel and axle, windlass
MA = (radius of wheel or crank) ÷ (radius of axle or drum).
**Example 3 — well windlass:** crank radius 0.40 m, drum radius 0.10 m: MA = 4. A 20 kg full bucket takes ~5 kgf at the handle plus friction (add 10–20 %).

### 3.3 Inclined plane (ramp)
Ideal force along the ramp = load × (rise ÷ length). With friction: **F = W (sin θ + μ cos θ)**.

**Worked Example 4 — loading a barrel.** Barrel 200 kg onto a cart bed 1.0 m high using a ramp 3.0 m long. sin θ = 1/3 = 0.333; cos θ = 0.943.
- Frictionless: 200 × 0.333 = 66.7 kgf.
- Sliding, μ = 0.4: 200 × (0.333 + 0.4 × 0.943) = 200 × 0.710 = **142 kgf**.
- **Parbuckle:** a rope with one end tied at the top of the ramp, looped under the barrel, and pulled from the top. The barrel's center moves at half the rope's speed, so effort ≈ ½ × (W sin θ) ≈ 33 kgf plus a little rolling friction. The best way to move cylinders; stay beside the ramp, not below it.

### 3.4 Wedge and screw
A wedge is two ramps back to back: a long thin wedge splits wood with great force. A screw is a ramp wrapped round a rod. Ideal MA = (2π × handle radius) ÷ pitch.
**Example 5 — screw press:** handle radius 300 mm, thread pitch 5 mm: MA ≈ 2π × 300 ÷ 5 = **377**. A 20 kgf push ideally gives 7,540 kgf. Wooden-screw friction wastes 70–90 %; still ≈ 750–2,250 kgf — enough to press cider, oil seeds, cheese, paper or cloth. Thread cutting → V4-C1. A screw with enough friction will not run backwards under load ("self-locking") — a safety feature for jacks and presses.

### 3.5 Pulleys and block-and-tackle
Ideal MA = **number of rope segments pulling on the moving block.** A single fixed pulley only changes direction (MA = 1).

**Worked Example 6 — hoisting.** Four segments support the moving block, load 200 kg. Ideal effort = 200 ÷ 4 = 50 kgf. Each sheave loses ~5–10 %, so real effort ≈ 60–65 kgf. To lift the load 1 m, pull 4 m of rope. A single continuous rope has the same tension throughout (ignoring friction) — this is how you count segments. Rope strength: §9.

### 3.6 Rope friction — the capstan and the bollard
Rope wrapped round a post grips by friction. **T_load = T_hold × e^(μ θ)**, θ = total wrap angle in radians (one turn = 6.28). e = 2.718; e^x is found by repeated multiplication or a table (V7-C1).

**Worked Example 16 — holding a boat.** Load on the rope: 500 kgf. Rope on a rough wooden post, μ ≈ 0.4.
- One turn: e^(0.4 × 6.28) = e^2.51 ≈ 12.3. Hold force = 500 ÷ 12.3 = **41 kgf**.
- Two turns: e^5.03 ≈ 152. Hold force = 500 ÷ 152 = **3.3 kgf** — a child can hold it, and by easing the rope slips it out smoothly.

Each extra turn multiplies the grip by about 12. Use 2–3 turns for lowering loads (V5-C5 for boats, V6-C1 for raising frames). Slipping rope generates heat and can burn through; wet rope, tar and rust change μ — always keep a spare turn.

**Experiment 10 — measure μ of rope.** Loop a rope half a turn (θ = π = 3.14) over a smooth round post. Hang a known weight on one side and find, by adding weights to the other end, the smallest weight that stops it sliding. μ = ln(ratio) ÷ 3.14. Example: 10 kg holds with 3 kg: ratio 3.3, ln 3.3 = 1.2; μ ≈ 0.38.

### 3.7 Gears, belts, and speed
Meshing wheels: **speed ratio = (teeth on driver) ÷ (teeth on driven)** — the driven wheel turns slower if it has more teeth, and delivers proportionally more torque. Belts and ropes over pulleys: the same with diameters.

**Worked Example 17 — waterwheel to millstone.** Waterwheel turns 5 rpm; a millstone wants ~100 rpm: ratio 20 → two stages of 4:1 and 5:1, e.g. a 48-tooth gear driving a 12-tooth pinion (pinion turns 4× faster), then a 60-tooth gear driving a 12-tooth pinion (5× faster). Total ×20 → 100 rpm. Power is conserved (minus ~10 % per stage): a wheel giving 290 W at 5 rpm (ω = 0.524 rad/s) has torque 290 ÷ 0.524 = **554 N·m**; at 100 rpm (ω = 10.5 rad/s) torque is 290 ÷ 10.5 = **27.7 N·m** ideal. This is why a stone needs a fast, weak shaft and a wheel needs a slow, strong one. Gear design: wooden cogs with hardwood teeth, lantern pinions with round rungs (V5-C4, V6-C5).
**Belt example:** driver pulley 600 mm at 30 rpm, driven 150 mm: 30 × 600 ÷ 150 = **120 rpm**. Belt speed = π D n = π × 0.6 × 0.5 rev/s = 0.94 m/s. Belts slip under overload — a feature that protects the machine.

### 3.8 Bearings and axle friction *(new)*
A shaft turning in a bearing wastes torque **μ × F × r** (F = load on the bearing, r = shaft radius) and wears the bearing if the pressure on it (**load ÷ (diameter × length)**) is too high.

**Worked Example 27 — waterwheel journals.** A wheel and shaft weigh 2,000 kg; two journals carry 1,000 kg (9,810 N) each. Each is 80 mm diameter × 100 mm long, in greased hardwood or bronze, μ ≈ 0.1.
- Bearing pressure = 9,810 ÷ (0.08 × 0.10) = **1.23 MPa**. Slow-turning greased wood or bronze commonly tolerates about 1–3 MPa *(approx.; uncertain — watch for heat and squeal)*. Lengthening each journal to 150 mm drops it to 0.82 MPa.
- Friction torque per journal = 0.1 × 9,810 × 0.04 = **39 N·m**; two journals = 78 N·m, against the 554 N·m the wheel develops (Ex 17): about **14 %** lost, not 7 %. Dry, ungreased wood (μ ≈ 0.4) would swallow over half. Grease early and often; a small shaft radius saves torque.

---

## 4. Energy, Work, Power

- **Gravitational energy:** E = m g h. A 100 kg stone raised 2 m stores 100 × 9.81 × 2 = **1,962 J**.
- **Kinetic energy:** E = ½ m v². A 50 kg cart at 2 m/s: ½ × 50 × 4 = 100 J.
- **Power** = work ÷ time (watts, W). 1 horsepower ≈ 746 W.

**Typical human power:** about 75–100 W sustained over a working day; 300–500 W for a few seconds; ~150 W for an hour for fit people *(approx.)*. Draft animals: horse ≈ 500–750 W sustained, ox ≈ 400–500 W *(approx.)*.

**Worked Example 7 — lifting water.** Lift 20 L (20 kg) up 10 m: work = 20 × 9.81 × 10 = 1,962 J; at 75 W that is only 26 s of pure lifting. A village of 20 people using 20 L each = 400 L/day lifted 10 m: 400 × 9.81 × 10 = 39,240 J ≈ **0.04 MJ ≈ 9 minutes of one person's steady output**. So the energy to *lift* the water is small; the real labor of carrying is walking, balancing and sloshing — typically 5–10× the ideal. The case for a water-driven pump or gravity feed (V5-C1) is the hours saved by walkers, and fetching illness-free water from a clean source (V1-C1), not the physics of the lift.

**Conservation of energy:** it changes form (height → motion → heat) but is never created. Any plan that claims more output than input is a mistake or a hoax. A **flywheel** stores energy in rotation: E = ½ I ω² (I ≈ m r² for a thin ring). A 20 kg ring of radius 0.3 m at 60 rpm (6.28 rad/s): I = 1.8 kg·m², E = ½ × 1.8 × 39.5 = **35.5 J**. Heavy rim, thin spokes, balanced axle; smooths treadle lathes and pumps (V5-C4). A flywheel spun too fast can burst — keep the rim speed (ω r) under ~15 m/s for wood or cast pieces and stand clear.

**Momentum** (m × v) is why a moving cart is hard to stop; a heavy hammer head at moderate speed delivers energy ∝ m v².

---

## 5. Structures: Why Things Stand or Break

### 5.1 Stress and strength
- **Tension** pulls, **compression** pushes, **shear** slides one layer past another, **bending** combines them (one face stretched, the other squashed). **Stress = force ÷ area** (Pa = N/m²; 1 MPa = 1 N/mm²).
- Wood is strong along the grain, weak across it and weak in shear along the grain. Stone and brick are strong in compression, weak in tension. Iron/steel and rope are strong in tension.
- Use a **safety factor**: design so the expected load is 1/3 to 1/10 of what breaks it. Use ≥ 6–10 for lifting people, ropes of uncertain age, and anything that fails suddenly. Unknown timber, rust, knots and cracks reduce strength by half or more.

**Table 5.1 — Working stresses for design (conservative, approx.; test your own material).**

| Material | Working stress (MPa) | Notes |
|---|---|---|
| Softwood, bending | 6–8 | Clear dry pine/spruce; breaks at 40–80 MPa in tests. Use ≤ 5 for green, knotty or unknown timber. |
| Softwood, compression along grain | 4–6 | Short posts only |
| Softwood, shear along grain | 0.5–0.8 | Governs short deep beams and notches |
| Hardwood (oak), bending | 8–12 | |
| Wrought iron/mild steel, tension | 50–100 | Use 50 for hand-forged iron of unknown quality |
| Granite, compression | 10–25 | Strong in crush, nil in tension |
| Brick/sound masonry, compression | 1–3 | With lime mortar; mortar governs |
| Lime mortar, compression | 0.2–0.5 | |
| Wood modulus E (stiffness) | 8,000–11,000 | Used for sag and buckling |
| Iron modulus E | 200,000 | |

**Worked Example 18 — an iron tie rod.** 10 mm dia rod: area = π × 5² = 78.5 mm². At 50 MPa working stress (hand-forged): 78.5 × 50 = 3,927 N ≈ **400 kgf**. At 80 MPa (good bar): 6,283 N ≈ 640 kgf. Weld, upset ends and thread roots are the weak points; test one (as in Experiment 6).

### 5.2 Beams — the most useful rule
For a rectangular beam of width b, depth d (in the load direction), span L:
- **Bending strength ∝ b × d² ÷ L**
- **Stiffness (resistance to sagging) ∝ b × d³ ÷ L³**

**Worked Example 8 — plank on edge or flat.** 50 mm × 150 mm:
- On edge (d = 150): strength ∝ 50 × 150² = 1,125,000; stiffness ∝ 50 × 150³ = 168,750,000.
- Flat (d = 50): strength ∝ 150 × 50² = 375,000; stiffness ∝ 150 × 50³ = 18,750,000.

Edge is **3×** stronger and **9×** stiffer. (Common mistake: laying joists flat to "save headroom.") **Doubling the span** halves strength and makes it sag **8×** more. A midpoint support cuts sag by far more than 8× (two short spans).

**Worked Example 19 — how much can a joist carry?** 50 × 150 mm pine on edge, simply supported over L = 3.0 m, working bending stress 7 MPa.
- Section modulus S = b d² ÷ 6 = 0.05 × 0.15² ÷ 6 = 1.875 × 10⁻⁴ m³.
- Allowable bending moment M = σ S = 7 × 10⁶ × 1.875 × 10⁻⁴ = **1,312 N·m**.
- Load at midspan: M = P L ÷ 4 → P = 4M ÷ L = 1,750 N ≈ **178 kgf**. Evenly spread load: M = w L² ÷ 8 → total w L = 8M ÷ L = 3,500 N ≈ **357 kgf**.
- Sag under the 1,750 N central load: δ = P L³ ÷ (48 E I), with E = 9 × 10⁹ Pa and I = b d³ ÷ 12 = 1.41 × 10⁻⁵ m⁴: δ = 1,750 × 27 ÷ (48 × 9 × 10⁹ × 1.41 × 10⁻⁵) = **7.8 mm** (≈ L/385; floors feel springy beyond L/300). Under a *uniform* load at the allowable 3,500 N the sag is 5wL³-style: δ = 5 W L³ ÷ (384 E I) ≈ **9.7 mm** (≈ L/310) — just acceptable.
- Laid flat, S is 3× smaller: one third of the load.
- **A floor:** people-loading ≈ 150 kgf/m² for living use, 200 for crowds *(approx.)*; joists at 0.4 m spacing over a 3 m span carry 0.4 × 3 × 150 = **180 kgf** each (240 for crowds). Against an allowable 357 kgf that is 50–67 % — acceptable, but not generous once you add the floorboards' own weight (~25 kgf/m²) and unknown timber; use ≤ 5 MPa timber at the same spacing and you are near the limit. Go deeper (50 × 200) or add a mid support rather than squeeze it.

### 5.3 Triangles, arches, and trusses
A triangle of rigid members cannot change shape without a member changing length; a rectangle can collapse to a parallelogram. **Brace every frame diagonally.** Arches turn load into compression: use stone/brick with abutments strong enough to resist sideways thrust (a flatter arch pushes out harder, like the low roof below). Cables carry only tension; a bridge deck hung from cables must be stiff against wind flutter.

**Worked Example 20 — a simple roof truss.** Two rafters meet at the ridge, load 600 kgf (5,886 N) at the ridge, each rafter at 30° to horizontal. Each rafter takes half the load vertically: P ÷ 2 = 2,943 N = F sin θ → rafter force **F = 2,943 ÷ 0.5 = 5,886 N** (compression). Sideways thrust at each foot = F cos θ = 5,886 × 0.866 = **5,098 N ≈ 520 kgf**, which pushes the walls apart unless a horizontal **tie beam** (in tension) joins the feet. At 45°: F = 4,162 N, thrust = 2,943 N. Lower roofs need stronger ties; steeper roofs push less. (Roof building: V6-C3.)

### 5.4 Stability and center of gravity
A body tips when the vertical line from its center of gravity falls outside its base. Low heavy loads, wide wheelbase. A cart tips sideways on a slope when tan θ exceeds (half the track width) ÷ (height of the center of gravity). Track 1.4 m, CG 1.2 m up: tan θ = 0.7 ÷ 1.2 = 0.58 → ~30°. Piled hay with CG 2.5 m up: 0.7 ÷ 2.5 = 0.28 → ~16°. Heed it (V5-C5).

### 5.5 Columns buckle
A slender post fails by bending sideways before it crushes. Euler load (both ends free to pivot): **P_cr = π² E I ÷ L²**.

**Worked Example 21 — a post.** 100 × 100 mm softwood, 2.5 m long, E = 9 × 10⁹ Pa, I = 0.1⁴ ÷ 12 = 8.33 × 10⁻⁶ m⁴:
- Buckling: P_cr = 9.87 × 9 × 10⁹ × 8.33 × 10⁻⁶ ÷ 6.25 = **118,000 N ≈ 12,000 kgf** (the ultimate figure). With a safety factor of 6: ≈ 19,700 N ≈ **2,000 kgf**.
- Crushing at the working stress: 5 MPa × 0.01 m² = 50,000 N ≈ **5,100 kgf**.
- The lower figure governs: **≈ 2,000 kgf per post**. (Pass 2 correction: pass 1 wrongly compared the crush *working* load with the buckling *ultimate* load; the safe-load comparison is as above.)

Double the height and buckling capacity falls to ¼. Bracing a post at mid-height halves its effective length (4× gain). Rule of thumb: keep height ≤ 15–20 × thickness for load-bearing posts (this post is 25× — hence buckling, not crushing, sets its limit).

### 5.6 Foundations and ground pressure
Pressure on the ground = load ÷ footing area. **Worked Example 22:** a house wall system weighing 20,000 kg (196,200 N) resting on a footing strip 0.6 m × 10 m = 6 m²: 196,200 ÷ 6 = **32.7 kPa** (3.3 tonnes per m²). Typical safe bearing *(approx.)*: firm clay 100–200 kPa; soft clay or wet silt 50 kPa or less; compact gravel 200+ kPa; rock far above. Soft ground → widen the footing, not just deepen it. Dig below frost depth and below topsoil; keep water away from the footing. See V6-C2.

### 5.7 Experiment 2 — Test the beam rule
Take two identical thin strips (20 mm × 5 mm × 600 mm, dry board). Support each at both ends on stones 500 mm apart, hang a bucket at the middle, add water steadily. Compare sag on edge versus flat and with span 500 versus 250 mm. Equal load: edge-on sags about 16 times less than flat (stiffness ∝ b d³: 5 × 20³ = 40,000 versus 20 × 5³ = 2,500). Halving the span should cut sag about 8 times. If you see something close, the law holds for your timber.

### 5.8 Wheel size and obstacles *(new)*
A wheel climbing a step of height h (wheel radius R) needs a horizontal pull at the axle of **F = W × √(2Rh − h²) ÷ (R − h)**.

**Worked Example 25 — cart wheel over a 10 cm step.** Load on the wheel W:
- R = 0.50 m (1 m wheel): √(2 × 0.5 × 0.1 − 0.01) = √0.09 = 0.30; ÷ (0.5 − 0.1) = **0.75 W**.
- R = 0.25 m (0.5 m wheel): √(0.05 − 0.01) = 0.20; ÷ 0.15 = **1.33 W**.

The small wheel needs almost twice the pull — and cannot climb at all if h ≥ R. This is why farm carts have big wheels; and why the front wheels may be smaller only where the road is smooth. (Load on the axle also sets bearing size: §3.8; wheels: V5-C5.)

### 5.9 A log bridge *(new)*
A round log of diameter d has section modulus **S = π d³ ÷ 32**.

**Worked Example 26 — a foot-and-cart bridge.** One log, d = 0.30 m, span 4.0 m, working stress taken as 5 MPa (green or unknown pine).
- S = π × 0.027 ÷ 32 = 2.65 × 10⁻³ m³. M_allow = 5 × 10⁶ × 2.65 × 10⁻³ = **13,250 N·m**.
- The log's own weight: volume 0.0707 × 4 = 0.283 m³ × 500 = 141 kg ≈ 1,386 N; M_self = W L ÷ 8 = 693 N·m.
- Left for a load at midspan: 13,250 − 693 = 12,560 → P = 4M ÷ L = **12,560 N ≈ 1,280 kgf**.
- That is one loaded handcart or a few people, not a laden ox-wagon. Fix: use three logs side by side (about 3× the load, if planked so they share it), or choose a log of d = 0.40 m (S rises 2.4×), or add a mid-span pier (halves the span: about 2× the point-load capacity, up to 4× for spread load). Check the **bearing ends** (compression across grain ≈ 1 MPa), and keep the deck above flood level and the logs off wet soil (V6-C5).

---

## 6. Heat

Heat is energy of random molecular motion. **Temperature** says how hot; **heat** says how much energy.

### 6.1 Specific heat and latent heat
Heat needed: **Q = m × c × ΔT**.

| Material | c (J/kg·K) approx. |
|---|---|
| Water | 4,186 |
| Wood | ~1,700 |
| Stone / brick / clay | ~800–900 |
| Iron | ~450 |
| Copper | ~385 |
| Air | ~1,000 |

**Latent heat:** melting ice takes 334 kJ/kg; boiling water to steam takes **2,260 kJ/kg** — evaporating water costs far more than warming it. This is why drying food and boiling brine use so much fuel, and why a pot lid saves wood.

**Worked Example 9 — a hot bath.** Warm 10 kg of water from 15 °C to 60 °C (ΔT = 45 K): Q = 10 × 4,186 × 45 = 1.88 MJ. Air-dried wood ≈ 15 MJ/kg *(approx.)*. Open-fire efficiency for heating a pot ≈ 10–15 %; a good closed stove with a tight-fitting pot ≈ 30–40 %. At 20 %: wood = 1.88 ÷ (15 × 0.20) = **0.63 kg**. Wet wood wastes much heat evaporating its own water, so seasoning wood (V5-C2) is the cheapest fuel upgrade.

### 6.2 Heat transfer
- **Conduction:** through solids. Metals conduct best. Insulators: still air, straw, ash, feathers, dry wool, wood, light clay-straw.
- **Convection:** hot fluid rises; drives chimney draft and ventilation. Taller chimneys draw better.
- **Radiation:** infrared; a fire warms your face across a gap; bright metal reflects it; black surfaces absorb.

Conductivity k (W/m·K, *approx.*): still air 0.026, straw bale ~0.06, dry wood 0.12–0.15, brick 0.6–1.0, stone 1.5–3, iron 50–80. **Heat flow q = k × A × ΔT ÷ thickness.** (Real walls also lose heat through thin air films on each face; the formula slightly overstates losses for thin walls and is good enough for comparison.)

**Worked Example 23 — wall heat loss.** 1 m² of wall, inside 20 °C warmer than outside (ΔT = 20 K):
- Stone, 0.5 m thick, k = 2.5: q = 2.5 × 20 ÷ 0.5 = **100 W**.
- Wooden plank, 50 mm, k = 0.13: q = 0.13 × 20 ÷ 0.05 = **52 W**.
- Straw bale, 0.45 m, k = 0.06: q = 0.06 × 20 ÷ 0.45 = **6.7 W**.

A 20 m² stone wall wastes 2 kW: 48 kWh ≈ 173 MJ per day, i.e. about **30 kg of wood per day** at a 35 % stove efficiency (173 ÷ (15 × 0.35)); the straw wall of equal area wastes only ~130 W (≈ 2 kg/day). Insulate before you add fuel (V6-C3). Stone's value is heat *storage* (thermal mass), not insulation.

### 6.3 Expansion — a real workshop tool
**ΔL = α × L × ΔT**, α (per K) ≈ iron 12 × 10⁻⁶, copper 17 × 10⁻⁶, brass 19 × 10⁻⁶, glass 8–9 × 10⁻⁶; wood across grain much larger, along grain tiny.

**Worked Example 10 — shrink-fit iron tire.** A wagon-wheel tire of 3.00 m circumference heated by 300 K grows 12 × 10⁻⁶ × 3.00 × 300 = **10.8 mm** (diameter +3.4 mm). Drop it over the wooden wheel, quench with water: it shrinks tight (V4-C2). **Expansion gaps:** a 20 m iron run over a 40 K swing moves 12 × 10⁻⁶ × 20 × 40 = **9.6 mm**. Glass cracks when heated or cooled unevenly (thermal shock).

### 6.4 Gases
Gas at constant pressure doubles in volume when absolute temperature doubles (K = °C + 273): air at 300 K heated to 600 K. Compressing a gas heats it: a **fire piston** (a tight piston in a closed-end tube, struck sharply down) heats the trapped air enough to ignite a bit of tinder — a pure physics fire-starter. Expanding gas cools, and evaporation cools (wet cloth around a clay pot keeps its contents cool). **Never seal a container with liquid and heat it**: steam pressure rises fast and can explode the vessel. Use only open or vented vessels until you have proper boiler experience (V5-C4).

### 6.5 Experiment 3 — Heat a pot and measure fuel
Boil 2 L from stream temperature; weigh the dry wood used; compute Q = 2 × 4,186 × (100 − T₀); efficiency = Q ÷ (wood kg × 15 MJ). Repeat with a lid, a windbreak, and a pot-skirt. Typical gains: lid +10–20 %, windbreak +10–20 %, close-fitting shield more *(approx.; your wood may vary)*.

---

## 7. Fluids: Water, Air and Pressure

### 7.1 Density and buoyancy
Density ρ = mass ÷ volume.

| Material | Density (kg/m³, approx.) |
|---|---|
| Fresh water | 1,000 |
| Seawater | 1,025 |
| Dry pine / spruce | 400–550 |
| Dry oak | 650–800 |
| Ice | 920 |
| Clay / brick | 1,700–2,000 |
| Stone (granite, limestone) | 2,400–2,800 |
| Iron/steel | 7,850 |
| Copper | 8,960 |
| Lead | 11,340 |
| Air (sea level) | 1.2 |

**Archimedes:** a body in a fluid is pushed up by the weight of fluid it displaces. It floats if its average density is below the fluid's.

**Worked Example 11 — a log raft.** One log, 3 m long, 0.30 m diameter: volume = π × 0.15² × 3 = **0.212 m³**; mass at 500 kg/m³ ≈ **106 kg**. Fully submerged, buoyancy = 212 kg, so spare capacity ≈ 106 kg. Plan on ≈ 50 % of that (≈ 50 kg per log) for freeboard and waves. A raft for a 300 kg load needs ~6 such logs (plus the raft's own deck and lashings). Green or waterlogged wood is denser and carries less.

**Experiment 4 — density of an odd object.** Weigh it in air, then submerged by a thread; the weight lost (kg) = volume in litres. Density = mass ÷ volume. A "gold" lump at ~19 kg/L is not brass at ~8.5.

### 7.2 Pressure
**Pressure = force ÷ area** (pascal = N/m²). In still fluid: **P = ρ g h**; for water 9.81 kPa per metre depth. Atmospheric pressure ≈ 101 kPa ≈ 10.3 m of water.

**Worked Example 12 — gravity-fed water.** A tank 10 m above a tap gives 98 kPa (≈ 1 atm) with no flow. Wooden-stave, clay and bamboo pipes of unknown quality often leak or burst above ~0.1–0.3 MPa *(approx.)* — i.e. 10–30 m of head. **Keep head to ≤ 10–15 m unless you have tested the pipe; break tanks** (open cisterns that reset the pressure to zero) every 10–15 m on steep lines.

**Pascal's law:** pressure in a closed fluid is the same everywhere. **Worked Example 13 — hydraulic press.** Small piston 2 cm², large 200 cm² (ratio 100). A 200 N push gives 20,000 N (≈ 2,040 kgf); the small piston moves 100 times as far. Limits: leather cup seals, oil-tight bores (V4-C2/V4-C4).

### 7.3 Flow
- **Flow rate Q = A × v.** Narrowing a pipe speeds up flow.
- **Torricelli:** speed from a hole at depth h below the surface: **v = √(2 g h)**.

**Worked Example 14 — leaking barrel / orifice.** Hole 1 cm diameter (A = 7.85 × 10⁻⁵ m²), 1.25 m below the surface: v = √(2 × 9.81 × 1.25) = **4.95 m/s**. Real flow is reduced by a coefficient ≈ 0.6 for a sharp hole: Q ≈ 0.6 × 7.85 × 10⁻⁵ × 4.95 = 2.3 × 10⁻⁴ m³/s ≈ **0.23 L/s ≈ 14 L/min** (and falls as the level drops). Good for sizing a tap or drain.

**Waterwheel power:** P = ρ g Q H × efficiency. 20 L/s (0.02 m³/s) over 3 m: 1,000 × 9.81 × 0.02 × 3 = 589 W; at 50 % ≈ **290 W** — about four laborers' worth, round the clock (V5-C1). Measure Q by timing how long a stream fills a known barrel (e.g., 200 L in 10 s = 20 L/s).

**Siphon:** a water-filled tube whose outlet is below the surface level carries water over a rise. Practical rise ≈ 6–7 m max; air bubbles stop it.

**Pumps and suction:** the atmosphere pushes water up a suction pipe; the limit is 10.3 m, practical ≈ 6–7 m. A deeper well needs the piston **in** the well. Valves (leather flap, ball, cone) are the soul of a pump.

**Air draft:** ΔP ≈ g H (ρ_out − ρ_in). A 10 m chimney with gas 150 K above outside air (293 K → 443 K; ρ_out = 1.20, ρ_in = 0.79): ΔP = 9.81 × 10 × 0.41 ≈ **40 Pa** — works only if the flue is clean and warm. Double-acting bellows give continuous blast (V4-C2).

---

## 8. Electricity & Magnetism (Principles Only)

Construction of batteries, generators and wiring is in V5-C3; this section supplies the laws.

### 8.1 The basic quantities
- **Voltage V** (volts) — "push". **Current I** (amperes) — "flow". **Resistance R** (ohms).
- **Ohm's law: V = I × R.** **Power: P = V × I.** Energy = P × time.
- **Series:** voltages add, same current. **Parallel:** same voltage, currents add.
- Wire resistance **R = ρ L ÷ A** (ρ: copper ≈ 1.7 × 10⁻⁸ Ω·m, iron ≈ 1 × 10⁻⁷, nichrome ≈ 1.1 × 10⁻⁶).

**Worked Example 15 — line loss.** A 100 m run of 1 mm² copper wire, round trip 200 m: R = 1.7 × 10⁻⁸ × 200 ÷ 10⁻⁶ = **3.4 Ω**. At 5 A: drop = 17 V, heat I² R = 25 × 3.4 = **85 W** wasted. Doubling the cross-section halves the loss. Higher voltage with lower current wastes less but is deadlier.

**Safety:** currents of tens of milliamps through the chest can kill; wet skin lowers resistance. Never touch salvaged mains-level or grid equipment (it may hold charge — capacitors, batteries, ungrounded lines). A fuse (thin wire that melts) deliberately protects the rest.

### 8.2 Cells
Two different metals in an acid/salt solution give a cell: copper–zinc ≈ 1.0 V (a lemon cell ≈ 0.9 V), tiny current. Cells in series add voltage (V5-C3). Every cell also has **internal resistance** r, so its terminal voltage sags as it delivers current.

**Worked Example 28 — a six-cell battery driving a load.** Six copper–zinc cells in series, each 1.0 V with r = 0.5 Ω: total 6 V, internal 3 Ω. Connect a 3 Ω load (e.g., a coil of iron wire):
- I = 6 ÷ (3 + 3) = **1.0 A**; load voltage = 3 V; load power = I² R = **3.0 W**; another 3 W is lost as heat inside the cells (50 % efficient).
- A 1 Ω load: I = 6 ÷ 4 = 1.5 A, load power = 2.25 × 1 = 2.25 W (less power, worse efficiency, 25 %).
- Greatest power is delivered when load resistance equals internal resistance; efficiency then is only half. A heavy load drains a weak battery fast; a bigger electrode area lowers r. Three such strings in parallel give the same 6 V but 1 Ω internal, so more current.

### 8.3 Static electricity
Rubbing amber, glass or fur separates charge; like repels, unlike attracts. Experiment: rub a comb on dry wool and hold it near paper scraps — they jump. Static also ignites **flour/dust clouds and fuel vapors**: ground mills and avoid sparks near them.

### 8.4 Magnetism
- A free needle's north-seeking end points to magnetic north, offset from true north by "declination" that varies by place — check against the Sun at noon or the pole star.
- **Make a magnet:** stroke a steel needle one way repeatedly with a lodestone or magnetized iron; or lay it north–south and strike it; or coil insulated wire round it and send direct current through. Heat above ~770 °C (bright red) destroys iron's magnetism.
- **Compass:** magnetized needle on a pivot or floating on a cork in water; keep away from iron.
- **Electromagnet:** a coil carrying current makes a field; an iron core multiplies it. More turns × more current = stronger.
- **Induction:** moving a magnet through a coil induces voltage — the basis of generators. Voltage ∝ turns × speed × field. The same machine backward is a motor.

**Experiment 5 — Oersted's discovery.** Place a compass under a straight wire running north–south; touch the wire to a cell for a second only (it heats and drains the cell). The needle swings: current makes magnetism.

---

## 9. Ropes, Chains, Safe Loads (Rules of Thumb)

Reliable data does not exist for salvaged or handmade rope; test it.

- Breaking strength of natural-fiber rope varies enormously with fiber, twist, age and moisture. Test a sample (Experiment 6); use 1/10 of its breaking load for lifting and 1/5 for tying down.
- Knots reduce strength 20–50 % at the knot; splices ≈ 10–15 %.
- Chains fail at the weakest link; inspect for cracks and hand-forged welds before lifting.
- Never stand under a suspended load; never lift people with rope that has been repeatedly wetted and dried, chemically damaged, or sun-rotted.
- Sharp bends cut strength: a rope bent over a sheave smaller than ~8 rope diameters loses a lot. Keep sheaves large.

**Experiment 6 — break-test a sample.** Hang a sample (1–2 m, same knot you will use) from a high beam, hang a bucket, add water or stones gently. Weigh what it held at failure; divide by 10 for the working load. Test several; use the lowest. Wear eye protection; clear the zone beneath. (Rope-making: V4-C5.)

---

## 10. Timekeeping and Gravity Experiments

**Experiment 7 — Pendulum.** A small heavy weight on a light cord. **T = 2π √(L ÷ g)** depends on length, not weight, and hardly on swing size under ~15°.
- L = 1.00 m → T = 2π √(1 ÷ 9.81) = 2π × 0.3193 = **2.006 s** (one full back-and-forth).
- A "seconds pendulum" (1 s per swing, T = 2 s) has L = g ÷ π² ≈ **0.994 m**.
- Time 20 full swings with a counted pulse or sand-glass; T = total ÷ 20. Then **g = 4π² L ÷ T²**: for T = 2.01 s on 1 m, g = 39.48 ÷ 4.04 = 9.77 m/s² (within 0.4 %).
- A pendulum 4× longer swings 2× slower. Use it to calibrate against the Sun (noon to noon, V7-C5).

**Water clock:** a bucket with a small hole drains at a rate falling with the square root of the level (Torricelli), so mark the scale non-linearly or keep the level constant with an overflow float chamber. Calibrate each mark against the pendulum or a sand-glass.

**Experiment 8 — Falling objects.** Drop two stones of different mass from the same height — they land together. A feather or a flat sheet of paper falls slower because of air; crumple the paper into a ball and it keeps up. Fall time t = √(2 h ÷ g): from 2 m, t = √(4 ÷ 9.81) = 0.64 s; landing speed = g t ≈ 6.3 m/s.

**Experiment 9 — Center of gravity.** Hang an irregular board by one hole, then another, with a plumb line from each; the lines cross at the center of gravity. Balancing a load there improves stability.

---

## 11. Quick Reference Tables

### 11.1 Handy formulas
| Law | Formula | Units |
|---|---|---|
| Weight | W = m g | N; g = 9.81 m/s² |
| Friction | F = μ N | N |
| Lever | E × a = L × b | consistent |
| Rope on post | T_load = T_hold e^(μθ) | θ in radians |
| Gear / belt ratio | n₂ = n₁ × (teeth₁ ÷ teeth₂) | rpm |
| Bearing pressure | p = F ÷ (d × l) | Pa |
| Work | W = F d | J |
| Power | P = W ÷ t | W |
| Beam section (rect / round) | S = b d² ÷ 6 ; S = π d³ ÷ 32; M = σ S | m³; N·m |
| Midspan load / uniform load | P = 4M ÷ L ; W = 8M ÷ L | N |
| Euler column | P = π² E I ÷ L² | N |
| Heat | Q = m c ΔT | J |
| Conduction | q = k A ΔT ÷ t | W |
| Expansion | ΔL = α L ΔT | m |
| Water pressure | P = ρ g h | Pa |
| Orifice speed | v = √(2 g h) | m/s |
| Hydro power | P = ρ g Q H η | W |
| Ohm | V = I R | V, A, Ω |
| Electrical power | P = V I | W |
| Pendulum | T = 2π √(L/g) | s |

### 11.2 Conversions
1 kgf = 9.81 N · 1 horsepower ≈ 746 W · 1 kWh = 3.6 MJ · 1 litre of water = 1 kg · 1 atm ≈ 101 kPa ≈ 10.3 m water · 1 cal ≈ 4.19 J · 1 MPa = 1 N/mm² ≈ 10.2 kgf/cm².

### 11.3 Which machine for which job
| Job | Best tool | Typical gain |
|---|---|---|
| Lifting a stone edge | Lever + fulcrum | MA 5–20 |
| Raising a roof beam | Block and tackle + 2–3 people | MA 3–6 |
| Lowering/holding a heavy load | Rope turns on a post (§3.6) | grip ×12 per turn |
| Moving a heavy cylinder | Parbuckle | ~½ weight |
| Moving a heavy block | Log rollers | friction ÷ 8–10 |
| Pressing oil/cheese/cider | Screw press | MA 100s |
| Long lift, steady | Windlass / capstan | MA 3–10 |
| Fast shaft from slow wheel | Gear train / belts | speed ×, torque ÷ |
| Smoothing pulses | Flywheel | smoother drive |
| Keeping time | Pendulum / sand glass | ±minutes/day |

---

## 12. Light and Sound

### 12.1 Lenses and mirrors
A convex lens bends sunlight to a focus. Sun's angular size is 0.0093 rad (0.53°), so the sun's image has diameter ≈ **0.0093 × f** (f = focal length).

**Worked Example 24 — burning glass.** A glass lens 50 mm across with f = 100 mm: sun image 0.93 mm across. Area ratio (50 ÷ 0.93)² ≈ **2,900×**. Bright sun ≈ 1,000 W/m²: lens area 0.00196 m² gathers ≈ 2 W; into a 0.7 mm² spot this ignites dry tinder or char cloth in seconds. A water-filled round glass flask acts as a ball lens with f ≈ 2 R (R = 5 cm → f ≈ 10 cm) — workable but weaker. A bright metal bowl or polished mirror also concentrates sunlight (a concave mirror of focal length f = R ÷ 2).
**Safety:** never look at the sun through a lens or mirror; the same focus burns the eye. Keep water-filled glass away from curtains and dry tinder when not in use — they start accidental fires.
Uses: fire-lighting without matches (V1-C3), magnifying glass for fine work and for sorting seed or inspecting wounds (spectacles: V3 chapters), shadow-stick sundial (V7-C5).

### 12.2 Reflection and the shadow stick
A mirror signal (flash) can be seen 20+ km on a clear day; aim by sighting along the arm through the gap of two fingers (V5-C6). A vertical stick's shadow is shortest at local solar noon: the line of its shadow then points to true north (northern hemisphere, outside the tropics) — compare to your compass declination.

### 12.3 Sound
Speed of sound in air ≈ **343 m/s** at 20 °C (330 at 0 °C). Count seconds between a lightning flash and thunder: ÷ 3 = km (3 s ≈ 1 km). An echo returning after 2 s means a reflecting wall ≈ 343 m away (343 × 2 ÷ 2). A string's pitch rises as it is shortened (f ∝ 1/L) or tightened; a tube's pitch rises as it is shortened. Loud sustained noise (forge, mill) damages hearing — plug ears with wax, wool or cotton.

---

## 13. Reasoning About Risk

- **Chains multiply:** a process of five steps, each 95 % reliable, succeeds 0.95⁵ ≈ **77 %** of the time. Long supply chains and many-part machines fail often; keep designs simple.
- **Backups add:** two independent safeguards (each 90 % reliable) together fail only 0.1 × 0.1 = 1 % — **99 %** reliable. Use a second rope, a pawl on a windlass, a stopper on a ramp.
- **Test, then count:** if a design has survived 20 trials without failure, the true failure rate is probably below ~15 % per trial (rule of three: 3 ÷ n) — not zero. Safety factors exist for this reason.
- **Test to destruction on a sample, never on the one that carries people.**

---

## 14. Common Mistakes (Summary)
1. Assuming a machine gives free work: it only trades force for distance and loses some to friction.
2. Ignoring friction in pulleys, ramps, screws, bearings (add 10–50 %; wooden screws much more).
3. Laying beams flat; spanning too far; no diagonal bracing; ignoring roof thrust (no tie beam).
4. Slender posts with no bracing (buckling); narrow footings on soft ground.
5. Overloading rafts, boats and one-log bridges to the limit.
6. Heating sealed vessels; using steam without vents.
7. Thin wire for long power runs; touching live salvaged equipment.
8. Trusting old rope, chain, or timber without a test and safety factor.
9. Wasting fuel: wet wood, open pots without lids, no windbreak, uninsulated walls.
10. Pipes with too much head; no break tanks.
11. Comparing an ultimate (breaking) load with a working load — convert both to the same basis first (Ex 21).
12. Trusting memory for formulas in critical builds — recompute with §11 and run a small-scale test first.
13. Looking at the sun through a lens or mirror.

## 15. Uncertainty and Gaps
- Material values (friction, strength, thermal, wood heat content) are typical, not guaranteed; Table 5.1 is deliberately conservative. Test your own materials.
- Rope breaking strengths for handmade cordage are deliberately not given (Experiment 6).
- Pipe pressure ratings (§7.2), ground bearing (§5.6) and bearing pressure limits (§3.8) are rough.
- Euler buckling assumes straight, undamaged timber and pinned ends; real posts do worse.
- The 15 MJ/kg wood figure varies with species and moisture (12–18).
- Still missing for later passes: arch geometry and abutment rules (consult V6-C2 and local practice), multi-member truss analysis, torsion of shafts, optics beyond the burning glass (telescope, spectacles), AC electricity and transformers.

## 16. Tests You Can Run in a Day (Checklist)
Balance (§1) → friction slope (Exp 1) → beam edge vs flat (Exp 2) → fuel per litre boiled (Exp 3) → density (Exp 4) → compass and wire (Exp 5) → rope break test (Exp 6) → pendulum and g (Exp 7) → falling (Exp 8) → center of gravity (Exp 9) → rope friction (Exp 10) → burning glass (§12.1). Record every result in the workshop book (V7-C6).

## 17. Cross-References
V1-C1 Water · V1-C3 Fire, heat, light · V3 (medical chapters, spectacles) · V4-C1 Hand tools · V4-C2 Blacksmithing · V4-C3 Ceramics/brick/lime/glass · V4-C5 Cordage · V5-C1 Water & wind power · V5-C2 Fuel & heating · V5-C3 Electricity & batteries · V5-C4 Engines & machines · V5-C5 Transportation · V5-C6 Communications · V6-C1 Timber framing · V6-C2 Masonry & earth building · V6-C3 Roofs & insulation · V6-C5 Roads, bridges, mills · V7-C1 Mathematics & measurement · V7-C3 Chemistry principles · V7-C5 Earth science, weather, calendar · V7-C6 Literacy & records.

---

## Revision pass 1 (log)
- **Errors fixed:** Example 7 energy (3.9 MJ → ≈ 0.04 MJ); friction table (iron on iron); pipe head guidance made consistent; "bellows trick" replaced by fire piston and evaporative cooling; screw-press range; midpoint-support sag claim; Experiment 8 rewritten.
- **Added:** rope friction (§3.6), gears and belts (§3.7), working-stress table (5.1), Ex 16–24, risk reasoning (§13), one-day test checklist, cross-references.

## Revision pass 2 (log)
- **Errors fixed:** (1) Ex 21 compared the crushing *working* load (50,000 N) with the buckling *ultimate* load and wrongly said buckling "governs"; rewritten on a common basis (safe ≈ 2,000 kgf, buckling governs after the safety factor). (2) Ex 19 floor check called 180 kgf "right at the limit"; correct is 50–67 % of the 357 kgf allowable — rewritten, with the uniform-load sag added (≈ 9.7 mm, L/310). (3) Ex 23 wood per day (was 20–25 kg; at 35 % stove efficiency it is ≈ 30 kg), and an air-film caveat. (4) Pitfall list now includes ultimate-vs-working confusion.
- **Examples re-verified by recomputation:** 1–24 all reproduced (levers, ramp, screw, tackle, rope turns e^2.51 = 12.3 and e^5.03 = 152, gear and torque, energy, beams, truss, column, footing, heat, expansion, raft, orifice, hydro, line loss, pendulum, free fall, lens).
- **Added:** index of worked examples; bearing pressure and axle friction (§3.8, Ex 27); wheel over a step (§5.8, Ex 25); log bridge (§5.9, Ex 26); battery with internal resistance (Ex 28); round-section and uniform-load formulas; self-locking screws; flow-measurement tip; cross-references to V7-C1 and V7-C3.
- **Still weak / for later passes:** see §15.

*End of Revision pass 2.*
