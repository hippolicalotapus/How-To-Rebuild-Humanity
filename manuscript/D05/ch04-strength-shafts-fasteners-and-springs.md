# D05 Chapter 4: Strength of materials, shafts, keys, fasteners and springs

Volume D05 Mechanical Engineering and Precision Manufacturing. Chapter status: complete draft, written 2026-12-05. Not reviewed by an engineer. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run and are listed in section 22. Every worked number was computed by `manuscript/D05/calc/ch04_strength_fasteners_calc.py` (output beside it).

Cross-references: D05 ch 1 (shop safety), D05 ch 2 (loads, vessels), D05 ch 3 (fits and measuring), D05 ch 5 to ch 8 (bearings, transmission, gears, screws, which use this chapter's sizing), D01 ch 5 and ch 10 (judging and heat-treating salvaged steel), A04 vol 4 ch 2 (forging, tempering), A05 ch 4 (shafts, belts, driven machines), A06 (library vol 6) for timber. Region: nothing here depends on place except cold embrittlement (section 4.4).

## Purpose and when to use this chapter

When you make a shaft, pin, bolt, key, spring or bracket, you must answer: **will it carry the load without breaking, bending too far, or wearing out?** This chapter gives the plain stress arithmetic to answer that, and the working rules for fasteners, keys, rivets and springs that fit inside it. It covers:

1. stress, strain, stiffness and safety factor (sections 4 and 5);
2. what the steel you have is likely to be and how to test it (section 6);
3. shafts in torsion and bending, keys and keyways (sections 7 and 8);
4. bolts, preload, tightening torque, shear pins and rivets (sections 9 and 10);
5. coil springs and leaf springs (section 11);
6. fatigue, the usual cause of broken machine parts (section 12).

Where the numbers here and a rated, certified part disagree, the rated part wins.

## 1. Warnings first

1. **Parts that carry people, pressure, hoisted loads or flywheels are not to be sized from this chapter alone.** Use D05 ch 2 and specialist review.
2. **Never use a bolt, pin or spring of unknown steel as the only protection against a failure.** A single failure of a bolt that holds a wheel, a hoist hook or a guard can kill. Use two independent restraints (a nut and a split pin; a bolt and a safety chain).
3. **Never weld, braze, or heat a hardened, spring or high-carbon part without knowing what that does to it** (it becomes brittle or soft). Heat treatment is in D01 ch 10 and A04 vol 4 ch 2.
4. **Do not drill, notch or file a shaft or bolt near a fillet or at the edge unless the design requires it.** Notches start fatigue cracks (section 12).
5. **A spring stores energy.** A compressed spring released suddenly throws parts. Fit a retaining pin or a cage; wear eye protection; never strike a loaded spring.
6. **Tightening bolts past the proof load stretches and weakens them.** A bolt that has yielded is scrap.
7. **Cold steel is brittle.** At −30 °C a bolt that is tough in a warm shop can snap under a light blow or at a low load. Do not shock-load frozen parts (section 4.4).
8. **This chapter contains no weapon, explosive or projectile design.** Springs and levers are for tools and machines only.

## 2. Prerequisites and cross-references

- D05 ch 3 for the fits and tools used to measure a shaft diameter, a keyway and a bolt.
- D05 ch 2 section 3 and section 9 for force, weight, safety factors.
- A07 ch 2 and ch 3 (algebra and trigonometry), A07 ch 6 (principles of force and work).
- D01 ch 5 (salvaged metal assessment: spark test, file test, bend test) and D01 ch 10 (tool steel and heat treatment).

## 3. Materials and tools

Round bar of mild steel (the usual salvage: reinforcing bar, axle, shafting from old machines; dark, rusty, soft to file); medium-carbon steel (axles, shafts; harder to file); spring steel (leaf springs, coil springs; hard, flexible, snaps if bent past its limit); wrought iron (fibrous, forges well, lower strength); cast iron (brittle, grey, does not bend); brass and bronze; timber (A06). Tools: calipers, micrometer (ch 3), file, hammer, bench vice, a bending test bar (to test salvage), a spring balance or known masses for loads.

## 4. Principles

### 4.1 Stress, strain, stiffness

- **Stress** σ = F / A, in pascals (N/m²); 1 MPa = 1 N/mm².
- **Strain** ε = ΔL / L (unitless).
- **Hooke's law** σ = E ε in the elastic range, where E is the modulus of elasticity: steel about 200 GPa, cast iron about 100 GPa [UNVERIFIED], brass about 100 GPa [UNVERIFIED], timber 8 to 12 GPa along the grain [UNVERIFIED].
- **Yield** is the stress beyond which the part stays bent when released. **Ultimate** is the stress at which it breaks. Mild steel yields at about 250 MPa and breaks at about 400 MPa; both are [UNVERIFIED] for salvaged steel.
- **Shear stress** τ = F / A_shear; for a bolt or pin cut across, A_shear is the cross-section area for each shear plane. A pin in **double shear** (a plane on each side) has twice the area.
- **Bearing stress** σ_b = F / (d t) on a pin hole of diameter d in plate of thickness t.

### 4.2 Safety factor

Working stress = yield (or ultimate) ÷ safety factor. For salvaged steel of unknown grade, use a design basis lower than the textbook yield. A convenient method: **assume yield of 150 to 200 MPa** for salvaged mild steel until you have tested it [UNVERIFIED planning figure], and use a safety factor of at least 3 on yield for steady loads, 5 or more for shocks or fluctuating loads. (The script uses 250 MPa as a stand-in for ordinary mild steel in the worked examples; the text says so.)

### 4.3 Worked example 1

A 12 mm round rod (A = 113.1 mm²) carries F = 10 kN: σ = 88.4 MPa; extension on 1 m = 0.442 mm (script T1). With yield 250 MPa:

| Safety factor | Allowable stress | Max load on the 12 mm rod |
|---|---|---|
| 2 | 125 MPa | 14.1 kN (1,441 kgf) |
| 3 | 83 MPa | 9.4 kN (961 kgf) |
| 4 | 62 MPa | 7.1 kN (721 kgf) |

At the more cautious basis of 150 MPa yield, divide these by 1.67.

### 4.4 Cold

Many steels become brittle at low temperature, losing their ability to bend before breaking. Central Alberta winter at −30 °C is cold enough that old, coarse-grained, rusty or welded steel can fail by sudden fracture under a shock it would take in summer [UNVERIFIED threshold]. Rules: warm hardened and welded parts before striking; avoid sharp notches; do not shock-load frozen chains, hooks or shafts; use steel that is known to be tough (forged wrought iron and mild steel are better than cast iron or hardened steel for cold impact).

## 5. Quantities

| Quantity | Unit | Relation |
|---|---|---|
| Force | N | W = 9.81 m |
| Torque | N m | T = F r |
| Power | W | P = T ω = T 2π n / 60 (MECHANICS-002 item 066) |
| Stress | MPa | σ = F/A |
| Moment of area, round | mm⁴ | I = π d⁴ / 64; polar J = π d⁴ / 32 |
| Section modulus, round | mm³ | Z = π d³ / 32; polar Z_p = π d³ / 16 |

Example: 5 N m at 60 rpm is P = 5 × 2π × 60 / 60 = 31.4 W (MECHANICS-002 item 066).

## 6. Judging the steel you have

Before sizing a part, find out what steel it is. **A part cannot be better than its steel.**

### 6.1 Salvage tests (see D01 ch 5)

1. **Spark test** on a grinder (D05 ch 1 rules): long, pale, branching sparks mean carbon steel; short dull red sparks without branches mean low-carbon or wrought iron; fine bursting sparks mean high carbon. [Qualitative, from D01.]
2. **File test**: mild steel is easily cut by a file; hardened or high-carbon steel skates; cast iron files with dust and crumbs.
3. **Bend test on a cut-off sample**: clamp in a vice and bend. Mild steel bends cold and does not crack; spring steel springs back then snaps; cast iron snaps with no bend.
4. **Ring test**: a clear ring indicates a sound piece; a dull sound suggests cracks.
5. **Weight**: steel about 7,850 kg/m³; cast iron 7,200 kg/m³; brass about 8,500 kg/m³ [UNVERIFIED].
6. **Pull test of a sample**: hang known masses from a bar of known area and see when it stretches; for a tool shop this means a strong frame and cautious loads (stay out of line; use a proof load of one half of the planned working load first). This gives only a rough yield figure for the sample.

### 6.2 Treat the steel as the weakest plausible type until a test says otherwise.

## 7. Shafts

### 7.1 Torque and shear stress

A shaft transmitting power P at n rev/min carries torque T = P / ω = 9.55 P / n (N m, with P in W and n in rpm). The shear stress in a solid round shaft of diameter d is τ = 16 T / (π d³). Twist angle over length L is θ = T L / (G J), with G about 80 GPa for steel [UNVERIFIED] and J = π d⁴ / 32.

**Worked example 2** (script T8): 2 kW at 300 rpm, T = 63.7 N m.

| Diameter | Shear stress |
|---|---|
| 25 mm | 20.8 MPa |
| 30 mm | 12.0 MPa |
| 40 mm | 5.1 MPa |

The 30 mm shaft twists 0.573° per metre (script T8). A planning limit for lineshafts with shock is about 20 MPa [UNVERIFIED planning figure]; the minimum diameter for 20 MPa is 25.3 mm, which is why 30 mm is used.

**Stiffness limit.** Lineshafts must not twist more than about a quarter of a degree per metre [UNVERIFIED planning figure], or driven machines surge. Stiffness often decides the diameter before strength does.

### 7.2 Bending

A shaft between bearings carrying pulleys and gears is also bent by belt tension and gear force. Bending stress σ = 32 M / (π d³). The combined effect of bending and torque is judged by the equivalent moment M_e = √(M² + T²) (a conservative combined estimate [UNVERIFIED as stated]) and σ_e = 32 M_e / (π d³). For lineshafts, **support spacing** should be small enough that deflection of the shaft under its own weight and the pulley loads stays under about 1 mm per metre [UNVERIFIED planning figure]; typical practice in 19th-century mills was bearings every 2 to 3 m, which A05 ch 4 uses.

### 7.3 Shoulders and fillets

A sudden change of diameter (a shoulder) causes stress concentration, roughly doubling the local stress at a sharp corner [UNVERIFIED]. Use a generous radius (at least one tenth of the diameter). Do not cut a sharp-bottomed groove for a circlip in a highly stressed region.

## 8. Keys and keyways

### 8.1 Stresses

A parallel key of width b, height h and length L on a shaft of diameter d carrying torque T:

- Shear stress on the key: τ = 2 T / (d b L).
- Crushing (bearing) stress on the key side: σ = 4 T / (d h L) (taking half the key height in bearing).

**Worked example 3** (script T9): shaft 30 mm, key 8 × 7 × 40 mm, T = 64 N m: shear 13.3 MPa, crushing 30.3 MPa. At five times the torque (a start-up or shock) the key sees 66.3 MPa in shear and 151.6 MPa in crushing, near the allowable of mild steel under shock. Allow for the **start-up and shock factor** of 2 to 5 [UNVERIFIED].

### 8.2 Making a key and keyway

1. Mark the keyway on the shaft with a scribe and square; mill or file it to a depth of about half the key height; width to a **sliding fit** (H9 on the key slot is common; use ch 3 principles). Keep the corners filleted by a small radius.
2. The key is a **rectangular bar** of the shaft's steel, cut to length and dressed to fit the slot with about 0.05 mm clearance on the width, and **never a driven fit** that stresses the hub.
3. Provide a **set screw** over the key for axial retention and a flat on the shaft under it.
4. The keyway removes shaft strength; reduce allowable torque by roughly 10 to 25 % [UNVERIFIED]. Prefer a **taper pin** or a **splined** form for high loads.

### 8.3 The key as a fuse

A key sized lower than the shaft's strength will fail first, protecting the gear or pulley. A **shear pin** is the same idea: a soft steel pin of a known section designed to shear at an overload. Make it with **brass or mild steel, ground to a known diameter, and record the shear load**: a 6 mm mild steel pin at 60 MPa shear strength [UNVERIFIED] fails near 1.7 kN (script T10).

## 9. Bolts, nuts and screws

### 9.1 Stress area and proof load

A threaded bolt fails at the **thread root**, where the area is smaller than the full shank. The tensile **stress area** for a metric coarse thread of nominal diameter d and pitch p is A_s = (π/4) (d − 0.9382 p)². Script T3 gives:

| Thread | Stress area | Planning working load (60 % of 250 MPa × A_s) |
|---|---|---|
| M6 × 1.0 | 20.1 mm² | 3.0 kN |
| M8 × 1.25 | 36.6 mm² | 5.5 kN |
| M10 × 1.5 | 58.0 mm² | 8.7 kN |
| M12 × 1.75 | 84.3 mm² | 12.6 kN |
| M16 × 2.0 | 156.7 mm² | 23.5 kN |
| M20 × 2.5 | 244.8 mm² | 36.7 kN |

The 60 % figure is a conventional preload target for reused bolts [UNVERIFIED as a rule]; a bolt of unknown grade may be much weaker. **Treat unmarked bolts as the weakest class.**

### 9.2 Preload and tightening torque

A tightened bolt is stretched like a spring and clamps the joint; the clamp keeps the joint from slipping and from fatiguing the bolt. The torque to achieve a preload F is T ≈ K F d, with K about 0.2 for dry steel and 0.15 for oiled [UNVERIFIED typical values], d the nominal diameter.

Script T4 (target preload 60 % of 250 MPa × A_s):

| Bolt | Preload | Torque, K = 0.2 | Torque, K = 0.15 |
|---|---|---|---|
| M8 | 5.5 kN | 8.8 N m | 6.6 N m |
| M12 | 12.6 kN | 30.3 N m | 22.8 N m |
| M16 | 23.5 kN | 75.2 N m | 56.4 N m |

**Torque scatter is large**; friction in the threads and under the head varies by ±25 % or more [UNVERIFIED]. Torque wrenches are useful only if the thread is clean and lubricated the same way each time. For important joints measure **bolt stretch** with the micrometer (ch 3) before and after: extension = F L / (A E) (a 12 mm bolt of 100 mm grip stretched with 12.6 kN at A = 84.3 mm²: ΔL = 12,600 × 100 / (84.3 × 200,000) = 0.075 mm).

### 9.3 Friction grip and shear

A preloaded joint resists sliding by friction: slip load = μ × preload (per bolt, per friction plane), with μ about 0.15 for oiled steel [UNVERIFIED] (M12: 1.9 kN per bolt, script T5). A bolt used in **shear** (a fitted or reamed bolt in a close hole) carries load as a pin: allowable shear is taken as half the allowable tension. A 12 mm pin with a safety factor of 3 on yield has a shear allowable of 42 MPa: 4.7 kN in single shear, 9.4 kN in double shear (script T6). Bearing on a pin hole of 12 mm in 6 mm plate under 8 kN is 111 MPa (script T7), which is high for mild steel; use thicker plate or a larger pin.

### 9.4 Rules

1. Use **washers** under nuts and bolt heads on soft material (timber, soft metals).
2. Use a **lock** against loosening: lock nut, split pin, tab washer, wire, or a double nut. Vibration loosens bolts.
3. Do not **reuse** bolts that have been stretched, bent, or corroded.
4. Do not use **cast iron or brass** for bolts that carry significant tension.
5. A bolt should have **at least two full threads** protruding through the nut, and **at least 1.0 d** engagement length in steel (1.5 d in cast iron or soft metals) [UNVERIFIED rules of thumb].
6. **Never use a bolt in a hole more than 1 mm bigger** unless it is a loose-fit joint; a bolt in a slack hole is loaded in bending and shear impact.
7. Square-headed bolts with wood: use a **washer** big enough to avoid crushing the wood; timber crushes at about 5 to 10 MPa across the grain [UNVERIFIED].

## 10. Rivets and pins

### 10.1 Rivets

A solid rivet is a pin deformed on both ends. For a rivet of 6 mm diameter at a working shear stress of 60 MPa [UNVERIFIED]: capacity per rivet is 1,696 N (script T10); for a 5 kN load use at least three rivets, preferably four, in a row spaced at least 3 diameters from each other and 2 diameters from the plate edge [UNVERIFIED rule of thumb].

**Hot riveting**: the rivet is heated to a bright cherry red and hammered; on cooling it shrinks and clamps the plates. A small amount of clamp is a bonus but not designed on.

**Cold riveting**: for soft rivets of copper, aluminium or mild steel under 6 mm.

### 10.2 Pins

A clevis pin in double shear and a retaining split pin; a **taper pin** locking a hub on a shaft (the taper makes a tight, self-holding fit); a **dowel** for locating. A dowel is an alignment feature, not a load carrier.

## 11. Springs

### 11.1 Coil springs

For a round-wire helical compression or extension spring of wire diameter d, mean coil diameter D and n active turns, with shear modulus G about 80 GPa for steel [UNVERIFIED]:

- **Rate** k = G d⁴ / (8 D³ n).
- **Shear stress** at force F: τ = 8 F D / (π d³) (the Wahl correction for curvature, which raises the stress by 5 to 30 %, is not computed here).
- **Working stress** for a static spring made of tempered high-carbon steel: about 400 MPa [UNVERIFIED]; far lower for repeated loading (section 12).

Script T11 gives:

| Wire d | Coil D | Turns | Rate | Force at 10 mm | Shear stress at that force |
|---|---|---|---|---|---|
| 3 mm | 20 mm | 10 | 10.12 N/mm | 101 N | 191 MPa |
| 4 mm | 30 mm | 8 | 11.85 N/mm | 118 N | 141 MPa |
| 2 mm | 15 mm | 12 | 3.95 N/mm | 39.5 N | 189 MPa |

Maximum static deflection of the first spring at 400 MPa: y_max = τ π n D² / (G d) = 20.9 mm (script T12). Do not compress a spring so far that the coils touch; keep working deflection under about 60 % of the available [UNVERIFIED rule of thumb].

**Making a coil spring (outline)**: wind spring-steel wire (from salvaged springs, clock-springs and hard-drawn wire; or music wire) on a mandrel slightly smaller than the planned inside diameter (spring-back opens it up), in a lathe or by hand with a crank; cut to length; heat-treat as spring steel (D01 ch 10: harden then temper to a spring temper, typically a blue colour [UNVERIFIED]); grind or file the ends square for compression springs; test by loading and measuring rate.

### 11.2 Leaf springs and cantilevers

A cantilever strip of width b, thickness t and length L loaded at the tip with force F deflects δ = F L³ / (3 E I), with I = b t³ / 12, and has a maximum bending stress at the root of σ = 6 F L / (b t²). A strip of 25 × 3 mm and L = 0.3 m with F = 20 N deflects 16.0 mm and has a root stress of 160 MPa (script T13). A load of 100 N would give 800 MPa, **past yield**: a thin strip is soft in the load it will bear. Increase thickness (strength grows with t², stiffness with t³) or shorten the length.

Leaf springs from vehicles are a good source of tempered steel for tools (D01 ch 10) and, as springs, work at stresses far below the figures above for long life.

### 11.3 Springs in series and parallel

Two springs of rates k₁ and k₂: in parallel, k = k₁ + k₂; in series, 1/k = 1/k₁ + 1/k₂.

## 12. Fatigue

Most machine parts do not fail from one big load but from **many repeated** smaller ones, which grow a crack from a notch, a scratch, a weld toe, a sharp fillet or a corrosion pit. A typical rule for polished steel in reversed bending is that the **endurance limit is about 0.4 to 0.5 of the tensile strength**, reduced by a factor of 2 to 3 or more for notches and rough surfaces [UNVERIFIED]: for steel of 400 MPa tensile, polished 160 to 200 MPa; with a 2× notch factor, 80 to 100 MPa (script T14).

**Rules:**

1. **Radius every inside corner.** Sharp corners are the cause of most shaft breaks.
2. **Polish highly stressed surfaces** along the direction of stress. A scratch across a spring is a crack waiting.
3. **Avoid welds near high-stress regions** unless made and inspected by a skilled welder; welds are brittle and have flaws.
4. **Run at a stress well under the limit** (factor of 3 or more) if the part is to last millions of cycles.
5. **Inspect parts that carry reversing loads** (axles, shafts, connecting rods, springs, chain links): look for cracks with a hand lens after dye-penetrant (oil and chalk: wipe with oil, wipe dry, chalk; oil bleeds from a crack and stains the chalk; D01 ch 5).
6. **Cracks never repair themselves.** A cracked shaft is replaced.

## 13. Thermal stress in a constrained part

A steel part heated by ΔT and prevented from growing carries σ = E α ΔT. A 100 mm bar heated 100 K would grow 0.117 mm; constrained it develops 234 MPa (script T16), beyond yield. Rule: allow expansion; do not clamp both ends of a hot part rigidly.

## 14. Condition tiers

- **Standard**: rated, graded bolts and bought springs; use the markings and maker's data.
- **Resource-constrained**: salvaged bolts and bar, tested by section 6, sized with a low assumed yield and safety factor of at least 3 to 5; keys and shear pins in place as fuses.
- **Emergency**: use fewer, larger fasteners than calculation requires; use forged and riveted joints in place of welds; replace anything that cracks.

## 15. Worked design example

**A 30 mm lineshaft carrying 2 kW at 300 rpm with a pulley keyed on.**

1. Torque T = 2000 / (300 × 2π / 60) = 63.7 N m.
2. Shear stress 12.0 MPa for 30 mm (compare 20 MPa planning limit): pass.
3. Twist 0.573° per metre, over 4 m 2.3°: above the planning stiffness limit of 0.25° per metre; **the shaft is too flexible for a clean drive** over that length, so use a larger shaft, a shorter span between driver and driven machines, or accept some surge. A 40 mm shaft has a stiffness 3.2 times greater (diameter ratio to the fourth power: 40⁴ / 30⁴ = 3.16).
4. Key 8 × 7 × 40 mm: shear 13.3 MPa, crush 30.3 MPa; at start-up factor 5: 66 MPa shear, 152 MPa crush: marginal; lengthen the key to 60 mm: 44 MPa and 101 MPa.
5. Set screw over a flat; retaining collar; bearings (ch 5).
6. Record the design and the test on the machine log.

## 16. Inspection and tests

- **Proof test** a bolt or a pin of unknown grade on a spare of the same stock: load to the working load times 2 on a frame, check no permanent stretch (measure before and after with the micrometer).
- **Torque check** after the first running hours, and again after a week.
- **Spring test**: load with known masses; measure deflection; the rate should match the calculation within 10 to 20 %.
- **Visual and dye test** for cracks at every service.

## 17. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Bolt loosens | Vibration; low preload; no lock | Tighten to the proper preload; add lock |
| Bolt snaps in thread | Overtightening; fatigue; weak steel | Replace; use larger or better bolt |
| Shaft snaps at a shoulder | Fatigue from a sharp corner | Add radius; reduce stress |
| Key sheared | Overload or shock; key too small | Check torque; use a larger key; add a shear pin elsewhere |
| Key crushed or wallowed | Loose fit; too short | Lengthen; fit properly |
| Spring loses its set | Overstressed or poorly tempered | Lower deflection; retemper; larger wire |
| Spring snaps | Fatigue; notch; overhard | Smoother wire; temper; replace |
| Pin bent | Overload in shear/bending | Increase size; double shear |
| Rivet heads pop | Overload; poor rivet | More rivets; replace |
| Part breaks in the cold | Brittle fracture | Warm; avoid shock; tougher steel |

## 18. Maintenance

Check bolts for tightness weekly for the first month, then monthly; mark each bolt with a paint stripe across nut and joint to show any turning; record torques; grease threads; replace damaged bolts; inspect keys and keyways for wear at each service; inspect springs for cracks and set; do not leave springs compressed in storage (they take a set).

## 19. Quick-reference table

| Quantity | Formula | Value or note |
|---|---|---|
| Stress | σ = F/A | MPa |
| Shaft shear stress | τ = 16 T / (π d³) | planning limit about 20 MPa |
| Shaft torque | T = 9.55 P / n | N m, P in W, n in rpm |
| Twist | θ = T L / (G J) | about 0.25°/m limit |
| Key shear | τ = 2 T / (d b L) | |
| Key crush | σ = 4 T / (d h L) | |
| Bolt stress area | (π/4)(d − 0.9382 p)² | |
| Tightening torque | T = K F d | K = 0.15 to 0.2 |
| Spring rate | k = G d⁴ / (8 D³ n) | |
| Spring stress | τ = 8 F D / (π d³) | |
| Cantilever | δ = F L³ / (3 E I) | |
| Constrained thermal stress | σ = E α ΔT | |
| Safety factor | 3 to 5 on yield | salvaged steel |

## 20. Figure list

1. **F-D05-23.** Stress-strain curve of mild steel: elastic line, yield, ultimate, with the working zone shaded.
2. **F-D05-24.** Shaft with key, keyway section and a set screw, with the shear plane of the key marked.
3. **F-D05-25.** Bolt joint: preload, clamp, friction grip, and a bolt in shear.
4. **F-D05-26.** Shear pin and clevis, single and double shear.
5. **F-D05-27.** Coil spring: wire diameter, coil diameter, turns, and a graph of force against deflection.
6. **F-D05-28.** Leaf spring and cantilever: deflection and stress at the root.
7. **F-D05-29.** Fatigue crack from a sharp shoulder, compared with a filleted shoulder.

## 21. Sources, verification notes and open items

- Formulas (stress, torsion, key stresses, spring rate and stress, bolt stress area, cantilever deflection) are standard mechanics; all arithmetic was re-run in `manuscript/D05/calc/ch04_strength_fasteners_calc.py`.
- Power and torque relation and 5 N m at 60 rpm example: `development/MECHANICS-002.md` item 066 (an ideal equation, not a rating; "never infer load rating from power alone" is its own warning, repeated here).
- Wheel and axle, drum and crank relations: `development/MECHANICS-001.md` items 056 and 058 (ideal, unmeasured).
- Belt rim speed limit and flywheel limit: library vol 5 ch 4 §4.2, carried in D05 ch 1 and ch 6.
- **No web lookups were made in this run. No standard (ISO, ASME, DIN, SAE) was read.** Every property value below is from general knowledge and is marked.
- **Open [UNVERIFIED] items for the verifier**: yield and ultimate stress of mild steel and of salvaged steel; moduli E and G of steel, cast iron, brass and timber; densities of brass; K factor for bolt torque; 60 % preload rule; friction coefficient 0.15; safety-factor planning figures; lineshaft shear and twist limits; the equivalent moment formula as a conservative estimate; stress concentration at shoulders; keyway strength reduction; key fit; rivet shear stress and spacing rules; thread engagement lengths; timber crushing across the grain; spring working stress (400 MPa), the 60 % deflection rule and spring tempering colour; fatigue endurance limit ratio; brittle fracture temperature.
- **Not covered and sent elsewhere**: bearings (ch 5); belts, chains and couplings (ch 6); gears (ch 7); screw threads, lead screws and thread cutting (ch 8); welding (A04 and D06); structural timber (A06).
