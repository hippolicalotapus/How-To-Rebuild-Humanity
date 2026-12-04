# Volume 7, Chapter 2 — Physics & Mechanics for Builders
## Revision pass 3 — Addendum (read together with book/v07-c02-physics-mechanics.md)

*Private working text, "How To Rebuild Humanity". The main chapter is at its length cap (~7,000 words), so pass 3 is issued as a short addendum, like other chapters at pass 3+. Where this addendum corrects the main text, **this addendum wins**.*

---

## A. Verification result
All 28 worked examples and Experiments 1, 2, 7, 8, 10 in the main chapter were recomputed from scratch in pass 3. Every figure reproduces to the precision shown. Only the wording problems below were found.

## B. Corrections and clarifications
| Where | Problem | Corrected statement |
|---|---|---|
| Ex 23 (§6.2) | Wood per day for the 20 m² stone wall said "about 30 kg". | 172.8 MJ ÷ (15 MJ/kg × 0.35) = **≈ 33 kg/day**. Straw wall: ≈ 2.2 kg/day. Conclusion unchanged: insulate first. |
| Ex 27 (§3.8) | "about 14 % lost, not 7 %" refers to a figure that appears nowhere in the text. | Journal friction takes **78 ÷ 554 = 14 %** of the wheel's torque with greased bearings. Dry wood (μ ≈ 0.4) takes ≈ 57 %. |
| Ex 26 (§5.9) | "Up to 4× for spread load" was ambiguous. | Halving the span doubles the *point* load a beam can carry and doubles the *total* spread load, but quadruples the *load per metre*. Quote loads in the same form before and after. |
| Ex 17 (§3.7) | The 290 W waterwheel comes from §7.3, not from the gear example itself. | Treat 290 W as the shaft output of a 20 L/s, 3 m wheel at 50 % efficiency. |
| §7.3 siphon/suction | "6–7 m practical" could be read as a guarantee. | It is an upper limit for clean, airtight pipe at sea level. At altitude subtract about 1 m per 800 m of height (pressure falls ≈ 12 kPa per km). Warm water boils sooner under suction and loses prime. Plan on ≤ 5 m. |
| §12.2 shadow stick | Works only if the noon shadow is shortest *and* you have found true noon (the shortest shadow is a better test than the clock). | Mark the tip every 15 min around midday; the shortest mark gives true north–south line. |

## C. New worked examples

### Ex 29 — Is the waterwheel shaft twisted too hard? (torsion)
A solid round shaft of diameter d carrying torque T has surface shear stress
**τ = 16 T ÷ (π d³).**
The wheel in Ex 17 develops **T ≈ 554 N·m** at its slow shaft.
- Wooden shaft, d = 0.20 m: τ = 16 × 554 ÷ (π × 0.008) = **0.35 MPa**. Table 5.1 allows 0.5–0.8 MPa for shear along the grain, and a mill stalling against a stone doubles the torque at the moment of jamming. At 2 × 554 the stress is 0.71 MPa — at or beyond the limit. This shaft is too thin.
- Wooden shaft, d = 0.25 m: τ = **0.18 MPa**; allowable torque at 0.5 MPa is π × 0.25³ × 0.5 × 10⁶ ÷ 16 = **1,534 N·m**. A jam torque of 1,108 N·m is 72 % of that — acceptable. Shaft size grows as the cube root of torque, so a modest increase in diameter pays off hugely.
- Fast iron shaft in the millstone drive, T = 27.7 N·m, d = 20 mm: τ = 16 × 27.7 ÷ (π × 8 × 10⁻⁶) = **17.6 MPa** — fine for sound iron (shear working stress ≈ 0.6 × the 50 MPa tension figure = 30 MPa), but keyways, square holes and cracks multiply local stress 2–3 ×. Fillet inner corners; do not cut a notch where a shaft carries a pulley.
*Common mistake:* putting the thin shaft at the slow, high-torque end. Slow shafts must be fat; fast shafts can be slim.

### Ex 30 — Sideways thrust of an arch
For a shallow arch (or a hanging cable) of span L, rise f, and uniform load w per metre of span, the horizontal thrust at each support is
**H = w L² ÷ (8 f)**, and each support carries a vertical load V = w L ÷ 2.
Take L = 4 m, f = 1 m, w = 10,000 N/m (about 1 tonne per metre run, including fill above the arch) *(approx.)*.
- H = 10,000 × 16 ÷ 8 = **20,000 N (≈ 2,040 kgf)**; V = **20,000 N**; the resultant on the abutment is √(20,000² + 20,000²) = 28,300 N, sloping at 45°.
- **Halve the rise (f = 0.5 m):** H = **40,000 N** — flatter arches push out twice as hard.
- **Sliding check.** Friction under the abutment resists sliding by μ × (vertical load) ≈ 0.5 × 20,000 = 10,000 N — only half of H. To get a safety factor of 1.5 the abutment needs total vertical load N with 0.5 N = 1.5 × 20,000, so N = 60,000 N, meaning **≈ 40,000 N (≈ 4 tonnes) of extra abutment mass on each side**, or a buttress, or an iron tie rod across the feet (as in Ex 20; at 50 MPa a rod for 30,000 N needs 600 mm² — about a 28 mm bar).
- This is a first estimate. It ignores overturning, uneven loads and the true arch shape; see V6-C2 and follow local practice for geometry.

## D. Which law governs? (Decision table)
| You are about to… | Check first | Section | Typical first failure |
|---|---|---|---|
| Lift or drag a load | Friction μ, rope strength | 2.1, 3, 9 | Rope or knot, not the lever |
| Build a floor or bridge | Beam strength, then sag | 5.2, 5.9 | Sag/springiness before breaking |
| Build a post, rack, or scaffold | Buckling, bracing | 5.3, 5.5 | Sideways bending |
| Build a roof | Thrust and tie beam | 5.3 (Ex 20) | Walls pushed outward |
| Build an arch or vault | Abutment thrust | Ex 30 | Abutment slides or leans |
| Put a house on soft ground | Footing pressure | 5.6 | Settling on one side |
| Run a shaft, wheel or press | Bearings, torsion, speed ratio | 3.7, 3.8, Ex 29 | Hot or seized bearing; twisted shaft |
| Heat a room or pot | Insulation first, then fuel | 6.2, 6.1 | Wasted fuel |
| Pipe water downhill | Head and break tanks | 7.2 | Burst or leaking joints |
| Wire two points | Wire size and fuse | 8.1 | Heated wire, fire |

## E. Quick unit check (use before trusting any answer)
| Quantity | Unit | Sanity value |
|---|---|---|
| Force | N (1 kgf ≈ 10 N) | A person's weight ≈ 700 N |
| Stress | MPa = N/mm² | Wood design 5 MPa; iron 50 MPa |
| Moment | N·m | 1,300 N·m for a 50 × 150 joist on edge (Ex 19) |
| Power | W | A hard-working person ≈ 75–100 W |
| Pressure | kPa | 10 m of water ≈ 98 kPa |
**Rule:** if a beam or post answer is more than ~10× different from what an existing structure of similar size carries, recheck the units (mm vs m is the usual culprit: 1 mm⁴ is 10⁻¹² m⁴).

## F. Updated gaps (replaces §15's "still missing" line)
Still not covered: multi-member truss analysis (use the method of joints on triangles; see V6-C1 practice), arches of exact shape (funicular line), vibration and resonance of bridges and floors, optics beyond a single lens (telescope, spectacles — V3), AC electricity and transformers, and heat engines (see V5-C4). Material values remain typical, not guaranteed; test your own.

## G. Cross-reference additions
Torsion and shaft sizing → V5-C4 (engines & machines), V5-C1 (waterwheel); arch thrust → V6-C2 (masonry), V6-C5 (bridges); tie rods → V4-C2 (blacksmithing); unit checking → V7-C1 (mathematics); record keeping of tests → V7-C6.

---

## Revision pass 3 (log)
- **Verified:** all 28 examples and the arithmetic experiments by recomputation.
- **Fixed:** wood-per-day figure (Ex 23), orphaned "not 7 %" wording (Ex 27), ambiguous pier statement (Ex 26), overconfident suction/siphon limit, shadow-stick wording.
- **Added:** Ex 29 (shaft torsion), Ex 30 (arch thrust and abutment sliding), a "which law governs?" decision table, a unit-sanity table, updated gaps and cross-references.
- **Next pass could cover:** method-of-joints truss example, vibration, simple heat-engine physics, spectacle lenses.

*End of Revision pass 3.*
