# A06 Ch1 supplement — Sizing a timber beam, joist or rafter by hand: method, re-check of Vol 6 §7 tables, and tests
Additive draft. Extends original Vol 6 Ch 1 §7 (Load and Span Tables) and the Pass 3 addendum; nothing in the original is replaced. Status: DRAFT, calculation-checked (review/calc/a06_beam_span_recheck.py), not engineer-reviewed, no load test performed. All strength values below are ASSUMED planning values, not graded design values.

## 1. Purpose
Let a builder without tables, software or an engineer (a) size any rectangular or round timber for a floor, ceiling, roof or plate; (b) see where Vol 6 §7 numbers come from so they can be adapted to local timber; (c) test a finished member before it carries people or stores.

## 2. Principles
A simply supported beam under even load w (kN/m) over span L (m) must pass three checks:
1. Bending: stress f = M / S, with M = wL²/8 and S = bd²/6 (rectangle) or πD³/32 (round). Need f ≤ Fb.
2. Deflection: δ = 5wL⁴ / (384 E I), I = bd³/12 (rectangle) or πD⁴/64 (round). Need δ ≤ L/240 (floors, plates) — original §7.1.
3. Shear at the ends: τ = 1.5 V / (b d), V = wL/2. Need τ ≤ Fv.
Planning values (from Vol 6 §7.1 except Fv): Fb = 5 MPa, E = 6,000 MPa, load 3.0 kPa total, Fv = 0.5 MPa (ASSUMED by this supplement, UNVERIFIED; chosen at about 6% of clear-wood shear, the same fraction as Fb is of clear-wood bending strength). Units: kPa × m = kN/m = N/mm. With N, mm and MPa inside the formulas, results are in mm.
Why depth matters: S grows with d², I with d³. Doubling d: 4× bending strength, 8× stiffness; doubling b only doubles both.

## 3. Prerequisites
Ability to measure a timber's true width and depth (see A04 measurement chapters), square root and squaring by hand (a printed table of squares/roots from A10 reference cards), a straight rule and a plumb or string level.

## 4. Materials and 5. Tools (and how to make them)
- Timber of known species, seasoning state, and grade by eye (knots, wane, checks, slope of grain).
- Tools: measuring rod, string, notebook. A plumb bob is a stone or iron weight on a cord. A deflection gauge: a taut string between two nails at the beam ends, with a pocket rule held vertically at midspan to read the gap; make the rule from a straight lath with ink or knife marks every 5 mm calibrated against a verified length (A04).
- Test load: water barrels or sacks of soil/grain of known weight (weigh on a verified steelyard/balance, see A05). Water 1 L ≈ 1 kg. No manufactured part is required.

## 6. Substitutions
Hewn rectangles: use measured b and d at the smallest section. Round logs: use the SMALL-end diameter and S = 0.098 D³ (π/32 = 0.0982). Mixed species: use the weakest. If the timber is aspen/poplar, wany, very knotty or green and wet, reduce spans by one-third (original §7.1). Doubled or built-up beams only count as one stronger beam if every layer is continuous, full length, pegged or bolted at spacing no wider than 3× depth; otherwise treat layers as separate and sharing load (unverified guidance; specialist review).

## 7. Steps (standard condition)
1. Find the tributary width W (m): half the distance to the next beam each side (joists: their spacing).
2. Line load w = q × W; for the planning load q = 3.0 kPa, w = 3.0 × W kN/m. Heavy roofs: use q from §7.4 of the original (about 6 kPa for wet sod plus snow).
3. Look up bending-limited span: L = K / √W · √(3.0/q) with K from Table 1; or compute L = √(8·Fb·S / w).
4. Apply the 80% rule: working span ≤ 0.8 × L.
5. Check shear (Table 3) when the member is short and deep or heavily loaded.
6. Check bearing ≥ 10 cm on each support and end notches ≤ ¼ depth (original §7.1).
7. Test (§11) before loading.

## 8. Drawings
Plate A06-P01 (development/illustrations/A06/): not to scale; shows b, d, span L, line load, the stress triangle and the 5/8 W midspan test load, with numbered parts.

## 9. Measurements and 10. Formulas with worked examples and tables
Table 1. Bending-limited span constant K (m·√m), L = K/√W at q = 3.0 kPa, Fb = 5 MPa. 80%-rule value in last column. (Script output.)
| Section b × d (mm) | S (cm³) | K | 0.8 K |
|---|---:|---:|---:|
| 38 × 184 | 214 | 1.69 | 1.35 |
| 38 × 235 | 350 | 2.16 | 1.73 |
| 38 × 286 | 518 | 2.63 | 2.10 |
| 89 × 235 | 819 | 3.30 | 2.64 |
| 140 × 184 | 790 | 3.25 | 2.60 |
| 140 × 235 | 1,289 | 4.15 | 3.32 |
| 184 × 235 | 1,694 | 4.75 | 3.80 |
| 184 × 286 | 2,508 | 5.78 | 4.63 |
| 235 × 286 | 3,204 | 6.54 | 5.23 |
| 235 × 337 | 4,448 | 7.70 | 6.16 |
| 75 × 150 | 281 | 1.94 | 1.55 |
| 75 × 200 | 500 | 2.58 | 2.07 |
| 100 × 200 | 667 | 2.98 | 2.39 |
| 150 × 200 | 1,000 | 3.65 | 2.92 |

Worked example A (joist). 140 × 235 mm joist at 0.6 m spacing: L = 4.15/√0.6 = 5.36 m (script 5.35). Working span 0.8 × 5.36 = 4.29 m. Original 7.8 uses a 4.0 m span: bending stress at 4.0 m = (3.0×0.6×4.0²/8 ×10⁶ N·mm)/(1.289×10⁶ mm³) = 2.79 MPa (56% of Fb); deflection 6.6 mm vs allowed 4,000/240 = 16.7 mm. Passes.
Worked example B (required depth). Need to span 4.0 m with b = 140 mm, W = 1.8 m. Use L/0.8 = 5.0 m as design span: M = 3.0×1.8×5.0²/8 = 16.9 kN·m = 16.9×10⁶ N·mm; d = √(6M/(Fb·b)) = √(6×16.9×10⁶/(5×140)) = 380 mm. Table 2 gives 380.
Table 2. Required depth d (mm), b = 140 mm, q = 3.0 kPa, 80% rule included (design span = L/0.8).
| Clear span L (m) | W = 1.0 m | W = 1.8 m | W = 2.4 m |
|---|---:|---:|---:|
| 2.0 | 142 | 190 | 220 |
| 3.0 | 213 | 285 | 329 |
| 4.0 | 283 | 380 | 439 |
| 5.0 | 354 | 475 | 549 |
(Round up to the next available timber depth. For other widths b, multiply d by √(140/b).)
Shear: L_shear = 4 Fv b d /(3 w). Table 3 (script): 38 × 184 at 1.0 m spacing: 1.55 m (bending 1.69 m), so with the assumed Fv shear governs, by a small margin, the shortest joists at wide spacing. 38 × 235 at 1.0 m: shear 1.98 m, bending 2.16 m. Hence short deep sawn joists at 1.0 m spacing should not exceed the shear value.
Round beams: S = 0.0982 D³. 25 cm: S = 1,534 cm³; trib 2 m: L = √(8×5×1.534×10⁶/6)/1000 = 3.20 m.

## 11. Inspection and tests
Test any member of consequence (original §7.7): a midspan load P = 5W/8 reproduces the sag of a uniform load W exactly (δ_point = PL³/48EI, δ_uniform = 5WL³/384EI → P = 0.625 W). Original text uses 0.6 W, which is 4% lower and slightly under-tests; use 0.625 W. Example, 3.0 m beam, W = 3.0×1.8×3.0 = 16.2 kN: P = 10.1 kN (about 1,030 kg). Place load gradually; read sag at each step; plot load vs sag on paper: the line should be straight. A curve that bends toward more sag per load means yielding or crushing: unload.
Do NOT load to twice the design load while anyone is below or beside the beam; the original "twice that weight" step approaches failure for a member designed near the limit. Safer: load to 1.0 × design (P = 0.625 W), hold 24 h; sag must not grow more than 10% over the hold and must return to within 20% of its initial sag within 24 h of unloading (acceptance values are proposed, UNVERIFIED). Stand clear and use stops (stacked blocks 100 mm below the beam) under it during any test.

## 12. Failure modes and 13. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Sag > L/240 at design load | too shallow, wet timber, low E | deepen, add midspan post, shorten span |
| Horizontal split at end, mid-depth | shear | shorten span, add end support, drilled/pegged end repair is unverified |
| Crushing under post or bearing | cross-grain bearing | spread with stone/iron plate or longer bearing; ≥ 10 cm |
| Crack at notch | notch deeper than ¼ depth | replace or sister; never notch the underside at the support |
| Sag grows after months | creep, wet loading | unload, prop, keep timber dry |

## 14. Maintenance
Re-measure midspan sag each spring against the string mark; record. Dry timber under roof. Replace any member with decay softer than a knife can penetrate 5 mm (see Ch1 §10).

## 15. Resource use
No fuel or power. Larger depth uses more wood; required depth is proportional to span (Table 2), so halving the span with a post halves the depth needed.

## 16. Environmental limits
Planning values assume a dry, cold-climate (Vol 6 target: ~53–54°N) timber in service, not continuously wet. Wet or hot-humid service and insect attack are not covered.

## 17. Risks
Structural collapse; testing-load collapse; falls while placing beams. Specialist review needed before any beam over people, hay or heavy stores, over 5 m span, or carrying a sod/thatch roof.

## 18. Conditions
- Standard: Tables 1–2 with measured section and 80% rule, test per §11.
- Resource-constrained: no sawn lumber — hewn or round log, S = 0.0982 D³, reduce spans by one-third if aspen, wany or knotty; use closer joist spacing rather than deeper sections if only small timbers exist.
- Emergency (temporary shelter, short duration, people clear of beneath): working span may use 100% of table, load limited to occupants and 1.0 kPa snow; add midspan prop; inspect hourly in loading weather. Proposed, unverified.
- Last-resort: if no calculation is possible, double the depth you think necessary, halve the clear span with a post, keep people out from beneath, and unload snow.

## 19. Cross-references
Original Vol 6 Ch1 §7.1–7.8, §10 (preservation), Pass 3 addendum B2; A04 field-measurement and layout chapters; A05 steelyard for test weights; A10 reference squares/roots (planned).

## 20. Sources and verification status
- Original Vol 6 §7 (assumptions Fb, E, q, deflection limit): the project's own assumptions, UNCERTAIN as original states.
- Beam formulas (M=wL²/8, δ=5wL⁴/384EI, τ=1.5V/bd, P=5W/8): standard mechanics identities; re-derived and run in review/calc/a06_beam_span_recheck.py.
- Clear-wood comparison: OSU Extension, "Strength Properties of Wood for Practical Applications", Table 1, quoting the USDA Wood Handbook (1999); accessed 2026-12-03. Sitka spruce at 12% MC: MOR 10,200 psi (70.3 MPa), MOE 1,570,000 psi (10.8 GPa), shear parallel 1,150 psi (7.9 MPa). Planning Fb is 7% and E is 55% of these clear-wood values; this is conservative but not a derived safety factor. Primary USDA FPL document could not be fetched (robots restriction); secondary source only. Local spruce/pine properties UNVERIFIED.
- Fv = 0.5 MPa: assumption, UNVERIFIED. Acceptance criteria in §11: proposed, UNVERIFIED.
- Not done: no physical load test, no engineer review, no print proof.

## Re-check result for original Vol 6 §7 (independent re-run, this run)
- All 15 tabulated joist entries, 12 beam entries and 12 round-timber entries are at or below the bending-only recomputed span (differences 0.0–0.19 m, i.e. rounded down). No table value exceeds the recomputation.
- One 100 cm joist entry sits above the shear-limited span under the ASSUMED Fv: 38×184 at 100 cm table 1.6 m vs 1.55 m shear. Original statement that bending governs "in every row" holds for bending vs deflection in all tabulated cells, but shear (assumed Fv) is marginal for 38×184 at 100 cm; proposed footnote C-A06-1.
- §7.3 √(1.8/W) scaling: 4.3 × √0.9 = 4.08 m vs direct 4.09 m ✓.
- §7.6 cross-grain: 1.5 MPa × area gives 29.4, 48.6, 79.3 kN; original rounds to 30, 50, 80 (up to 3% high at 18 cm); proposed 29, 48, 79. With 48 kN on an 18 cm post the margin is nil, so the original's "20 × 20 cm" advice is correct.
- §7.8 worked example arithmetic ✓ (80% of 5.3 = 4.24; 80% of 2.7 = 2.16; plate 3.3 m; footing 0.18 m² → 0.42 m side, 60 × 60 cm chosen).
- §7.4 sod roof: ÷√2 = 29.3% reduction ✓; 100 × 200 at 40 cm, q = 6 kPa: bending span 3.33 m, ×0.9 × 0.8 = 2.4 m ≥ 2.0 m ✓.
