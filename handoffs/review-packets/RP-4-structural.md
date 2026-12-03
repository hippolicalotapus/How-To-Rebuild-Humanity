# RP-4 Review packet: structural spans, roofs, bridges, ice and snow loads

Order 4 of 6 in DECISION-002 section D. Built by X3, 2026-12-03. Everything below is **Draft, Calculation-checked by the author; planning strengths assumed; not engineer-reviewed; no load test performed.**

## 1. Scope for the reviewer
Beam and joist spans and shear, foundations and wall stability, roof frames, thrust and tie, wind uplift, sod roofs, log and stone bridges, culverts, ice crossings and ferries, ice thickness for travel, ashfall roof load, floodwater forces on walls and sandbags, timber sets in shallow mines, rope and joint efficiencies. Not in scope: dam safety (the weir formula in A05 Ch1A is labelled "ideal weir formula, not dam-safety reviewed").

Suitable reviewers: a structural engineer (P.Eng., for example a volunteer through APEGA); for ice, someone who works with ice-road or ice-safety practice; for mines, a mine-safety officer.

## 2. Claims at stake
| # | Claim | Where | Status now |
|---|---|---|---|
| S1 | Planning values Fb 5 MPa, E 6,000 MPa, load 3.0 kPa; 80 % rule; bearing 10 cm; notches at most 1/4 depth; **Fv 0.5 MPa ASSUMED**, so shear governs short wide-spaced joists (38 x 184 at 1.0 m: 1.55 m shear vs 1.69 m bending) | development/A06/A06-ch1-20261203T210000Z-beam-sizing-recheck-and-method.md s.7, s.9-10 (Tables 1, 3) | Calculation-checked (review/calc/a06_beam_span_recheck.py); strengths unverified |
| S2 | Foundation bearing, kern, eccentricity, free-standing wall stability | development/A06/A06-ch2-20261203T201016Z-foundation-bearing-and-wall-stability.md s.9-10 | Calculation-checked; soil values assumed |
| S3 | Rafters (Table 1), thrust and tie (Table 3), joists (Table 4), raised heel (Table 5), wind uplift (Table 6), sod roof poles (Table 7), loft floor | development/A06/A06-ch3-20261203T211552Z-roof-frame-thrust-heel-and-winter-room-heat.md s.9.2-9.8 | Calculation-checked (a06_ch3_roof_frame_calc.py, ALL CHECKS PASSED); joint failure "under test (stand clear)" |
| S4 | Log stringer bridge (wheel, dead load, sharing, shear, bearing); finding F1: original stringer check omitted dead load | development/A06/A06-ch5-20261203T223436Z-roads-culverts-bridges-ice-ferry-calc-recheck.md s.10.4; C-A06-16..22 | Calculation-checked; no load test |
| S5 | Culvert capacity and flood-mark rule; slab and pole check; stone arch (order of magnitude only); deck plank | same, s.10.2, s.10.3, s.10.5, s.10.6 | Calculation-checked; arch is order of magnitude |
| S6 | Ice crossing thickness; ice cover load Gold P = A h^2 and Tables 1-2; Stefan constants and 70 % derate | same s.10.7; development/B01/B01-ch1-20261203T230000Z-ice-travel-load-assessment.md s.7, s.10; B02 Ch W (development/B02/) | Source-supported (secondary: IHSA, NWT Appendix A); 14 published table cells reproduced; Stefan constants and derate unverified |
| S7 | Ashfall roof load: P = rho g h; action levels 0.5 / 1.0 / 2.0 kPa; wet ash 1,500-1,800 kg/m3; damage onset above 2 kPa, collapse above 7.5 kPa (surveys) | development/C05/C05-ch1-20261204T030000Z-ashfall-roof-load-shelter-air-and-water.md s.9.1-9.4 | The 0.5 and 1.0 kPa action lines are the author's own and ASSUMED; not from a code |
| S8 | Floodwater force on wall and door, buoyancy, sandbag wall sliding with uplift | development/C09/C09-ch1-20261203T194216Z-floodwater-depth-speed-force-and-barriers.md s.11, s.12.2 | Calculation-checked; 10 published table entries reproduced |
| S9 | Pillar, timber set and lagging checks for shallow mines | development/A09/A09-ch1-20261204T160000Z-shallow-mine-pillars-timber-sets-and-haulage.md | Draft; second-person re-run not done |
| S10 | "Plank on edge" rule and conversion rules; rope efficiencies, brick, joints | development/A10/A10-ch2-20261203T192000Z-conversions-fuel-and-beam-rules-recheck.md; development/A10/A10-ch2-20261205T140000Z-metals-brick-rope-joints-and-seed-arithmetic-recheck.md | Corrected rule calculated; rope efficiencies secondary |

## 3. Scripts that reproduce the numbers
`python3 -I review/calc/<name>.py`; X3 ran each on 2026-12-03, all exit 0: a06_beam_span_recheck.py, a06_foundation_wall_calc.py, a06_ch3_roof_frame_calc.py (ALL CHECKS PASSED), a06_ch4_water_systems_calc.py (ALL CHECKS PASSED), a06_ch5_roads_bridges_calc.py (ALL CHECKS PASSED), B01_ice_load_calc.py, C05_ashfall_calc.py, C09_flood_calc.py. Not run by X3: a09 mine script and a10 conversion script.

## 4. Sources used
Wood design values in the books are planning figures from Vol06, not from a code or lumber grade stamp. Gold (ice bearing) via IHSA Table 3 and NWT Appendix A (secondary); USGS ashfall and roof-loading pages; FD2320 Table 4 (flood hazard rating). **Not done by X4: load and span tables and snow and roof loads against the Alberta Building Code. This is the main gap.**

## 5. Open questions for the reviewer
1. Are Fb 5 MPa, E 6,000 MPa, Fv 0.5 MPa conservative for graded and ungraded Alberta spruce/pine, and does an 80 % span reduction cover knots and moisture?
2. Does the 3.0 kPa total load cover Alberta ground snow loads for a roof, a loft floor and an ice-load case?
3. Is a log stringer bridge with the corrected dead-load check safe for a cart, and what proof load should be mandatory?
4. Should the ashfall action lines be replaced by "engineer's determination"?
5. Are ice-thickness tables safe without live-ice judgment training?

## 6. Record sheet (to be filled by the reviewer; copy to registers/VERIFICATION-REGISTER.md only when the owner records it there)
Nothing in this packet is "Specialist-reviewed" until the lines below are completed and the owner has entered them in the verification register. A partial review is recorded as partial, with the claim numbers covered.

| Field | Entry |
|---|---|
| Reviewer name | |
| Qualification / role (and whether paid, volunteer) | |
| Date of review | |
| Scope covered (claim numbers from section 2) | |
| Scope NOT covered | |
| Documents and scripts the reviewer saw | |
| Verdicts by claim (agree / agree with change / disagree / cannot judge) | |
| Changes required to the books | |
| Conditions or limits on use | |
| Signature | |

Per-claim verdicts:
| Claim | Verdict | Note |
|---|---|---|
| | | |
| | | |
| | | |

Owner: date entered in registers/VERIFICATION-REGISTER.md ______ ; label granted ______ (only as far as the reviewer's scope allows).
