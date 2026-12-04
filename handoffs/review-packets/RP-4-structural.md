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


## 7. Update 2026-12-04 (X3 run 2): claims from chapters drafted since the first build
Rows below are new; the rows in section 2 are unchanged. The record sheet in section 6 applies to these claim numbers too. Every item is **Draft, Calculation-checked by the author, Not specialist-reviewed, Not physically tested** unless a row says otherwise. Scripts were re-run by X3 on 2026-12-04 from a scratch folder (`python3 -I review/calc/<name>.py`); results are in section 7.2.

### 7.1 New claims
| # | Claim | Where | Status now |
|---|---|---|---|
| S11 | **Windmill and tower loads**: tower and footing sized for the worst wind with the rotor not furled; a lattice tower 10 m, 1.2 m wide, 20 % solidity and Cd 2 takes about 2.9 kN at 30 m/s; rotor furled (10 % of swept area) 285 N at 25 m/s and 730 N at 40 m/s, 6 times less than unfurled at 25 m/s; total worst case 39 kN m; uplift 9.4 kN (equal to 958 kg) per anchor with a 600 kg tower mass assumed, on a buried rock-filled pit; glaze ice 16.5 kg on a 10-blade rotor and imbalance; "do not climb a damaged tower" | development/A05/A05-ch1-20261204T002947Z-windmills-wind-resource-pumping-rotor-tower-and-post-mill.md lines 105-149 (furling, wind force, tower moment, uplift, ice) | Calculation-checked (19 checks); drag coefficient, solidity, furled area and soil weights are ASSUMED; no wind-code check (National Building Code of Canada wind loads not consulted) |
| S12 | **Shafts, bearings, belts, lineshaft, trip hammer**: allowable bending stress 10 MPa in dry hardwood (about 1/10 of breaking, assumed); 300 mm axle on a 1,000 kg, 1.0 m load gives 0.93 MPa and a 136 mm axle reaches 10 MPa; lock-out routine; runaway and overspeed stop | development/A05/A05-ch1-20261204T013020Z-mechanisms-shafts-bearings-belts-lineshaft-sash-saw-trip-hammer.md lines 93 (axle bending) and 302-303 (lock-out, runaway) | Calculation-checked (31 checks); assumed allowables |
| S13 | **Levers, tackle, rope and flywheel**: oak crowbar pole 114 mm for 400 kgf (126 mm softwood); proof load 1.25 x working load, one person at a distance; rim speed limit 15 m/s (hoop stress rho v^2 gives only 0.16 MPa wood, 1.62 MPa cast iron at 15 m/s, so the limit is set by joints and flaws; C-A07-45); a free-spinning crank hits the operator | development/A07/A07-ch2B-20261204T014300Z-machines-levers-screws-tackle-rope-friction-gears-and-energy.md lines 109 (crowbar pole), 133 (crank), 311 (rim speed), 352 (proof load), 412 (risks) | Calculation-checked (57 checks); friction coefficients and allowable pressures ASSUMED; no physical test |
| S14 | **Earth (monolithic) wall**: 45 cm wall at 1,500 kg/m3 holds 101-135 kg water per m2, dries to 3 % in 40-57 days at 1.0 kg/m2 per day per face; chimney stack collapse in earthquake or storm listed as a risk; mortar and lime quantities | development/A06/A06-ch2b-... s.9.9-9.10, s.17 | Assumed water content and evaporation rates; no structural claim of wall strength |
| S15 | Foundry hazards: damp sand, steam and vents (s.9.8), downforce needed at 15 cm iron head (35.2 against a cope weight of 15.7 kgf, line 184), lead not melted near food equipment (line 323) | development/A09/A09-ch2-20261204T180000Z-foundry-patterns-moulds-and-casting-quantified.md s.9.8 and lines 184, 323 | Calculation-checked; molten metal handling needs a foundry-trained reviewer; not structural in the building sense but listed here for lifting and weight claims |

### 7.2 Scripts re-run on 2026-12-04 (all exit 0)
A05_wind_calc.py (19 checks, 0 fail), A05_mechanisms_calc.py (31 checks, 0 fail), A07_ch2B_machines_energy_calc.py (57 passed, 0 failed), a09_ch2b_foundry_calc.py (ALL CHECKS PASSED), a06_ch2b_chimney_masonry_calc.py; plus the earlier list: B01_ice_load_calc.py, C05_ashfall_calc.py, C09_flood_calc.py, a06_beam_span_recheck.py, a06_ch3_roof_frame_calc.py, a06_ch5_roads_bridges_calc.py, a06_foundation_wall_calc.py ran. **X4 is still not done for RP-4**: no snow-load, span-table or load-factor source has been recorded against these numbers.

### 7.3 Sources added
None fetched by X3. S11 to S13 rest on the authors' own assumptions and recalled textbook formulas.

### 7.4 Open questions added
6. Is a windmill tower sized "for the storm, not the breeze" with these assumed coefficients acceptable for an unmonitored village installation, or should the book require a local wind-code check? (S11)
7. Is the 15 m/s rim limit with guard adequate, and should the book give a diameter and rpm table instead? (S13)
