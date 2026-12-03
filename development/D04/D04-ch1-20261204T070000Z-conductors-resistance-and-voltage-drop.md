# D04 Ch1 — Conductors: resistance, voltage drop and heating in low-voltage copper wiring

Additive draft, UTC 2026-12-04. Volume D04 (working title "Electrical engineering and electronics"; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D04_wire_dropcalc.py, output D04_wire_dropcalc.out.txt) and key values hand-checked. No bench, load or heating test of anything here; nothing is validated. Sources and verification levels in section 19.
Scope: the first electrical skill a recovering community needs is not building a generator but moving existing low-voltage power (a salvaged solar panel, a battery, a bicycle or wind dynamo) to where it is used without wasting it or starting a fire. Mains-voltage (above about 50 V) work, and any work on utility lines, is outside this chapter and listed as specialist-only (section 17). No weapon, explosive or harmful-device content.
Cross-references: A04 Ch2 and development/METALLURGY-003 (copper, drawing, annealing); A07 Ch1A (mass by balance, length and diameter measurement, water cube); A04 field-measurement increments (measuring small diameters by coil winding); A01 (lighting, fire risk, heat budget); development/CERAMICS-001 (insulators, fired ceramic); C13 Ch1 (restart order and shared reserves: power is one of them); A03 Ch1 (lighting for care spaces).

## 1. Purpose
Let a reader with a battery or small generator, some copper wire of unknown size, a ruler and a balance (a) identify the wire size, (b) compute its resistance, (c) predict voltage lost and heat produced at a given current and length, (d) choose a wire and a fuse so the wire cannot overheat, and (e) decide whether to move the same power at higher voltage.

## 2. Principles
1. Ohm's law: V = I × R (volts = amperes × ohms). A conductor of length L and cross-section A has R = ρ·L/A. For copper at 20 °C ρ ≈ 1.68×10⁻⁸ Ω·m [S2]; the older "annealed copper standard" figure is 1.724×10⁻⁸ Ω·m [S3 values correspond to it]. Use 1.72×10⁻⁸ when you want a safe (slightly high) answer.
2. Current flows out and back. The length that matters is the loop: twice the one-way distance.
3. Voltage lost in the wire is I·R_wire. Power lost as heat in the wire is I²·R_wire. Doubling current quadruples heat.
4. Resistance rises with temperature: R_T = R_20 × (1 + α(T − 20)), α ≈ 0.0039 per °C for copper (published values differ, 0.00386 to 0.00393; UNVERIFIED to better than about 2%).
5. For the same delivered power P, current is I = P/V. Raising the voltage fourfold cuts wire loss sixteenfold. This is why long runs use higher voltage and why a salvaged low-voltage system should be kept compact.
6. Wire heating, not voltage drop, is the safety limit. A wire is safe only if the fuse in series opens before the wire gets hot enough to melt insulation or ignite what it touches (section 9).

## 3. Prerequisites
Multiplication, division, squares and square roots; a balance or the water-cube method (A07 Ch1A); a ruler. Basic fire safety (A01).

## 4. Materials
- Copper wire: salvaged from motors, transformers, cables, appliance cords. Insulation may be varnish (enamel), cloth, rubber or plastic.
- Battery or panel (source), a lamp or motor (load), a fuse or fusible link (section 9).
- Scrap for tests: a small cell (1.5 V) and a lamp or reference resistor of known value (section 8).
Do not use aluminium wire as if it were copper: its resistivity is higher (not tabulated here, UNVERIFIED) and its joints fail by oxidation. Copper only in this chapter.

## 5. Condition tiers
- **Standard** (supplies work): a digital multimeter, rated cable, rated fuses. This chapter is then a cross-check on what the meter says.
- **Resource-constrained**: salvaged wire, a balance and ruler, a reference lamp; use sections 6 to 9 and the tables.
- **Emergency**: no scales or meter. Use the rule of thumb in section 10 (fixed generous margins) and keep currents low.
- **Last resort**: only a battery and a bulb. The "lamp brightness" comparison in section 8 gives a crude go/no-go; make no safety claim from it.

## 6. Wire size: formulas and table
AWG (American wire gauge) is defined by d(n) = 0.127 mm × 92^((36−n)/39) [S1]. Each step of one gauge multiplies the diameter by 92^(1/39) = 1.1229; 3 gauges ≈ ×1.416 in diameter (area ×2.0 per 3 gauges, so resistance halves per 3 gauges); every 6 gauges the diameter doubles (×2.005); every 10 gauges the diameter ×3.19. Area A = π d²/4. Resistance per km at 20 °C = ρ·1000/A.

Table 6.1 (calculated at ρ = 1.68×10⁻⁸ Ω·m, 20 °C, solid copper):

| AWG | d (mm) | A (mm²) | Ω/km | Ω per 1000 ft |
|---|---|---|---|---|
| 8 | 3.264 | 8.366 | 2.01 | 0.612 |
| 10 | 2.588 | 5.261 | 3.19 | 0.973 |
| 12 | 2.053 | 3.309 | 5.08 | 1.548 |
| 14 | 1.628 | 2.081 | 8.07 | 2.461 |
| 16 | 1.291 | 1.309 | 12.84 | 3.913 |
| 18 | 1.024 | 0.823 | 20.41 | 6.222 |
| 20 | 0.812 | 0.518 | 32.46 | 9.893 |
| 22 | 0.644 | 0.326 | 51.61 | 15.73 |
| 24 | 0.511 | 0.205 | 82.06 | 25.01 |
| 26 | 0.405 | 0.129 | 130.5 | 39.77 |
| 28 | 0.321 | 0.081 | 207.5 | 63.24 |
| 30 | 0.255 | 0.051 | 329.9 | 100.6 |

Cross-check: HyperPhysics lists AWG 18 at 6.385 Ω/1000 ft and AWG 8 at 0.6282 [S4]. My values are 2.6% lower for both; the ratio 6.385/6.222 = 1.0262 equals 1.724/1.68, so the difference is only the resistivity convention (1.724×10⁻⁸ versus 1.68×10⁻⁸). Neither is wrong; for safety margins use the higher figure (multiply Table 6.1 by 1.026).

Measuring diameter with no gauge: wind 20 turns of the bare wire side by side around a pencil, measure the span, divide by 20. Example: span 14.2 mm gives d = 0.71 mm, which is AWG 21.2 (between 20 and 22). Real hand measurement error is about ±0.3 mm on the span, so ±0.015 mm on d; always round to the thinner gauge when deciding safety. If the wire is enamelled, scrape off enamel at the measuring point or subtract about two enamel thicknesses (thickness not tabulated here; UNVERIFIED), or the wire will be read too large.

Measuring length with no tape: from mass and diameter. Copper density 8,960 kg/m³ (value from memory, UNVERIFIED; see section 19). Length L = m / (ρ_Cu · π d²/4). Worked example: 250 g of 0.40 mm wire: L = 0.250 / (8960 × 1.2566×10⁻⁷) = 222.0 m, resistance 29.7 Ω. This is how a coil salvaged from a motor or transformer is turned into a known length of wire.

## 7. Voltage drop and loss: formulas and worked examples
Wire resistance R_w = r × L_loop (r from Table 6.1 in Ω/km, L_loop in km). Drop ΔV = I·R_w. Loss = I²·R_w. Percentage drop = ΔV / V_source × 100. Design target: no more than 3% drop on lighting and motor feeders, 5% overall, as a planning figure only (practice rule from general electrical design; UNVERIFIED for this volume).

**Example 7.1.** A 12 V load drawing 10 A (120 W) sits 15 m from the battery; loop length 30 m. At AWG 12: R_w = 5.08 × 0.030 = 0.152 Ω; ΔV = 1.52 V (12.7%); loss = 15.2 W. At AWG 10: 0.0958 Ω, 0.96 V (8.0%), 9.6 W. At AWG 8: 0.0602 Ω, 0.60 V (5.0%), 6.0 W. At AWG 14: 0.242 Ω, 2.42 V (20.2%), 24.2 W. To reach 3% (0.36 V) the area must be A = ρ L I / ΔV = 1.68×10⁻⁸ × 30 × 10 / 0.36 = 14.0 mm², equivalent to AWG 5.8. Conclusion: 10 A at 12 V over 15 m is a poor design at any sensible wire size; move the battery closer or raise the voltage.

**Example 7.2 (same 120 W through 30 m of AWG 12 at higher voltage).**

| Source V | Current | Drop | Wire loss |
|---|---|---|---|
| 12 V | 10.0 A | 1.52 V (12.7%) | 15.2 W |
| 24 V | 5.0 A | 0.76 V (3.2%) | 3.81 W |
| 48 V | 2.5 A | 0.38 V (0.8%) | 0.95 W |

Loss falls by four each time voltage doubles (15.2, 3.81, 0.95). Voltages above about 50 V DC are shock-relevant: see section 17.

**Example 7.3 (temperature).** 100 m loop of AWG 18: R = 2.041 Ω at 20 °C, 1.882 Ω at 0 °C, 2.200 Ω at 40 °C. A winter test overstates how well a summer wire will perform by about 8%.

## 8. Measuring resistance and current without a meter (resource-constrained)
**Voltage-divider method.** Connect a cell of voltage V_s in series with a known reference resistor R_k and the unknown wire R_x. Measure the voltage across the wire V_x with any voltmeter, or a galvanometer made as in the later D04 chapters (not yet written). Then R_x = R_k × V_x / (V_s − V_x). Example: 6.0 V cell, 10 Ω reference, wire reads 0.15 V: R_x = 10 × 0.15 / 5.85 = 0.256 Ω. Needs a voltmeter that draws very little current compared with 1/R; a meter that loads the circuit gives a wrong answer. Error sources: unknown cell internal resistance (add it to R_k if known), contact resistance at clips (the largest error for sub-ohm wire; clean to bright metal and clamp rather than twist).
**Compare to a known length.** Cut a one-metre sample of the same wire; its resistance from Table 6.1 and a measured diameter is the calculated value. Do not trust a resistance read from a lamp's brightness; use brightness only to confirm that current flows.
**Current estimate.** I = V_load / R_load for a resistive load of known resistance; for a motor or lamp use the rating plate if readable, otherwise treat the load as unknown and fuse low (section 9).

## 9. Heating, ampacity and fusing
Heat per metre in a wire = I² × r. Table 9.1 (from Table 6.1 values, single wire in free air heat generation, not temperature):

| Wire | 5 A | 10 A | 20 A |
|---|---|---|---|
| AWG 18 | 0.51 W/m | 2.04 W/m | 8.17 W/m |
| AWG 14 | 0.20 W/m | 0.81 W/m | 3.23 W/m |
| AWG 12 | 0.13 W/m | 0.51 W/m | 2.03 W/m |

Whether a given W/m is safe depends on insulation, bundling and air movement. These are heat-generation figures only. Published ampacity tables (for example HyperPhysics lists 16 A as the maximum for AWG 18 [S4], which would give 5.2 W/m by this method) are conservative practice values for insulated wire; **a bundled or enclosed wire of the same gauge must carry much less**. This chapter does not tabulate safe currents because the source tables were not opened in full (UNVERIFIED).
Rule for this volume: choose wire so that the planned continuous current is no more than about half of the published ampacity for that gauge (practice margin, UNVERIFIED), and put a fuse or fusible link at the source end of every circuit rated at or below the wire's ampacity, never above it. The fuse protects the wire, not the load.
Fault current: with a 12 V bank and a total circuit resistance of 0.02 Ω (wire plus battery internal) a short circuit forces 12/0.02 = 600 A. A bare wire at that current does not glow slowly; it burns and a lead-acid battery can fail dangerously. So fuse at the battery terminal, not downstream. Fusible link made from thin copper wire: UNVERIFIED melting currents; test every fuse sample at the maximum safe test current with eyes shielded and nothing flammable nearby, and record the opening current (batch sheet, section 14).

## 10. Tools and how to make them
- **Wire gauge from a drill-sized notch plate**: file graduated slots into a steel or hardwood plate; calibrate with wire of known diameter (A04 measurement work).
- **Coil span measurer**: pencil, bare wire, ruler (section 6).
- **Balance**: A07 Ch1A.
- **Clips**: a split-bolt clamp made from a bolt, nut and washer; never twisted-and-taped joints for any current over a few amperes.
- **Wire strippers**: a knife and a hardwood block, cut round not deep so strands are not nicked (a nick raises local resistance and cuts mechanical strength).
- **Fuse holder**: two screw terminals on a ceramic or hardwood base (not plastic that softens).
No step ends at "obtain a manufactured part": every item above is made from scrap and hand tools.

## 11. Steps (procedure)
1. Identify the wire: strip a sample, measure diameter (section 6), compute area and r.
2. Measure or estimate the loop length; compute R_w.
3. State the planned maximum current (nameplate or worst case source can give).
4. Compute ΔV and loss (section 7). If drop exceeds 5%, shorten the run, thicken the wire or raise the system voltage.
5. Choose the fuse at or below the wire's published ampacity and above the working current.
6. Make joints clean and mechanically tight, insulated, and supported (strain relief).
7. Energise at low current first, feel the wire and joints after 10 min (back of hand, not fingertips), repeat at working current; any warm joint is a fault.

## 12. Inspection and tests
Visual: bright metal at every joint, no nicked strands, no insulation brittle or crazed. Resistance: end-to-end value within 10% of the calculation (the error budget in section 8 is about that large). Hot-joint test: a joint more than 10 °C above the neighbouring wire at working current has high resistance. Record in section 14.

## 13. Failure modes and troubleshooting
- Lamp dim or motor weak: first compute ΔV (section 7); more than 10% means undersized or too-long wire.
- Wire warm along its whole length: undersized for the current; replace or lower the current.
- Single hot spot: bad joint, oxidised or loose; remake it.
- Fuse blows repeatedly: do not install a bigger one; find the fault or reduce the load.
- Smell of hot varnish or rubber: switch off at the battery, find the cause.

## 14. Writable batch sheet (print and copy)
Wire source ____ Measured span of 20 turns ____ mm; d = ____ mm; AWG ≈ ____
Loop length ____ m; r (Ω/km) ____; R_w = r × L/1000 = ____ Ω
Source V ____; current I ____ A; drop = I × R_w = ____ V (____ %); loss = I²R_w = ____ W
Fuse rating ____ A; fuse sample opened at ____ A (test date ____)
Joint temperature check: ____ Tester ____ Date ____

## 15. Maintenance
Recheck joints monthly for the first season, then yearly; look for green or black corrosion, brittle insulation, rodent damage and loose clamps. Replace any wire with exposed copper at once.

## 16. Resource use and environmental limits
Copper is a scarce reclaimed material; wasting it by over-thin wire costs energy, over-thick wire costs copper. Damp locations accelerate corrosion at joints; salt air is worse. Heat from wires is a fire risk in dry, dusty or straw-filled buildings.

## 17. Risks and specialist review
- Electric shock: do not rely on this chapter above about 50 V (threshold figure from general practice, UNVERIFIED here). Work on mains, utility lines or any system with a transformer connected to an unknown grid needs a qualified electrician.
- Lead-acid and other batteries: short-circuit current is very large (section 9); wear eye protection; hydrogen from charging is explosive in an enclosed space (ventilate; no detailed battery chemistry here).
- Fires from overloaded wires are the largest realistic hazard in a salvaged system.
- Needs review: an electrician or electrical engineer must confirm ampacity limits, fuse selection and the voltage safety threshold before any print release.

## 18. Cross-reference and next chapters (proposed, not an approved plan)
Proposed: batteries (types, state of charge from voltage, capacity arithmetic); small DC generators and dynamos (EMF, winding); salvaged solar panels and charge control; electric motors from first principles; lighting; magnets and transformers (specialist); insulation and enclosures; basic electronics (resistors, diodes, simple oscillators and receivers); testing instruments (galvanometer, simple meter); lightning and earthing; salvage guide to appliances and cable. About 11 chapters, not approved.

## 19. Sources and verification status
Retrieved 2026-12-04 via web search excerpts (full pages not read):
- S1: Wikipedia, "American wire gauge" (ASTM B258 definition, d = 0.127 mm × 92^((36−n)/39), ratio 39th root of 92 ≈ 1.1229). Formula verified against two further sites (PowerStream; protoflow calculator).
- S2: copper resistivity 16.8 nΩ·m at 20 °C with a temperature coefficient 0.00386/°C: a Chegg question page, which is a weak source; the coefficient range 0.00386–0.00393 is not independently pinned down.
- S3: annealed copper standard 1.724×10⁻⁸ Ω·m: inferred from the 1.0262 ratio with S4; not read in a primary source.
- S4: HyperPhysics, "Electrical Wire Gauges" (AWG 18: 6.385 Ω/1000 ft, 16 A; AWG 8: 0.6282 Ω/1000 ft, 73 A).
Checked: all tables and examples by script and re-derived by hand: AWG12 R = 5.08 × 0.03 = 0.1524; 250 g wire length; divider formula.
Unverified: copper density 8,960 kg/m³ (memory); shock threshold; ampacity margin and 3%/5% drop targets; enamel thickness; fusible link behaviour; every procedure untested. No electrician review, no second-person calc re-run, no print proof.
