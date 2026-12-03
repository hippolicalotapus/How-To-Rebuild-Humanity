# RP-3 Review packet: carbon monoxide, stoves, chimneys and fire

Order 3 of 6 in DECISION-002 section D. Built by X3, 2026-12-03. Everything below is **Draft, Source-supported at stated levels, Calculation-checked by the author. Not specialist-reviewed. Not physically tested.**

## 1. Scope for the reviewer
Stove and chimney draught, flue sizing, chimney termination, combustion air, clearances to combustibles, CO build-up in a room, response to CO symptoms, CO alarms, charcoal-making CO, rocket mass and masonry heaters, biogas (methane, hydrogen sulphide, confined spaces), warm-room heating in a cold building, generators and vehicles, volcanic-gas CO2 pooling, grass-fire and wildfire margins. Not in scope: medical treatment of CO poisoning (RP-2).

Suitable reviewers: a gas fitter or WETT-certified chimney inspector; a fire-department prevention officer; a ventilation or combustion engineer.

## 2. Claims at stake
| # | Claim | Where | Status now |
|---|---|---|---|
| C1 | Residential CO guideline 25 ppm / 1 h, 10 ppm / 24 h; Alberta OHS 8-h CO 25 ppm | development/A01/A01-ch3-20261203T210900Z-stove-chimney-and-carbon-monoxide-safety.md s.8.5, s.20; registers/VERIFICATION-REGISTER.md X4 Part 2 | Source-supported (Health Canada; Alberta OHS Code Schedule 1) |
| C2 | CO alarm response times: 70 ppm 60-240 min, 150 ppm 10-50 min, 400 ppm 4-15 min | same chapter, alarm text; X4 Part 2 | Source-supported at manufacturer level (Kidde). UL 2034 text not read |
| C3 | Draught model, flue size, velocity, pressure losses; draught gauge, Table 11 (4-30 Pa typical) | same, s.8.1, s.8.4, s.8.6 | Calculation-checked (review/calc/a01_stove_chimney_co_checks.py, FAILS: 0). Gauge is a test aid, not a safety certificate |
| C4 | CO build-up in a room (illustrative scenario: 1 kg/h smoulder, 2 % CO, 5 % spill; Table 9 up to 1,393 ppm steady state at 0.1 ACH) | same, s.8.5 | Illustrative and assumed inputs; not measured |
| C5 | Chimney termination "3-2-10" rule; clearances to combustibles carried from the original "NOT validated here" | same, s.8.7, s.8.8; C-A01-ST-1 to 3 | Clearances unverified. Needs code check (Alberta Building Code / B365) |
| C6 | CO response steps; "alarm and smoke pencil do not prove the room is safe" | same, s.11 | Procedure from original; Not specialist-reviewed |
| C7 | Charcoal in a room: CO 20-160 L from 0.25-1 kg; 667-5,340 ppm in a sealed 30 m3 room (assumed fc, phi) | development/A05/A05-ch2-20261203T211605Z-charcoal-yield-energy-kilns-and-safety.md s.9.6; drum retort s.7.1; quench steam s.9.5 | Bounding, illustrative |
| C8 | Rocket mass heater: air 56 m3/h from the room; barrel and wall clearances; chimney dew point; C-A05-4 | development/A05/A05-ch2-20261203T213025Z-rocket-and-masonry-heaters-sizing-draft-and-safety.md s.7, s.9, s.13, s.14 | Calculation-checked; clearances unverified |
| C9 | Biogas: methane explosive limit and room leak; H2S 20 ppm symptom level and SO2 from burning unscrubbed gas; confined-space pits | development/A05/A05-ch2-20261203T223203Z-biogas-sizing-heat-budget-storage-and-safety.md s.14.1-14.4 | H2S ranges ASSUMED (200-5000 ppm); OSHA page read as summary |
| C10 | One warm room in a cold block: CO unit conversions, stove log, hazards | development/B11/B11-ch2-20261204T040000Z-one-warm-room-heating-and-co-safety.md s.7.6, s.7.8, s.16 | Draft; stove CO emission rates not given (unverified) |
| C11 | Generators and cooking fuel: never indoors | development/C03/C03-ch1-20261204T020000Z-grid-loss-autonomy-and-critical-loads.md s.16 | CDC generator guidance read as summary |
| C12 | Volcanic CO2 pooling, filling time and ventilation | development/C05/C05-ch2-20261204T140000Z-volcanic-gas-hazards-low-ground-and-shelter-air.md | Calculation-checked; rescue rules unreviewed |
| C13 | Wildfire safety zone and fireline intensity | development/A01/A01-ch1-20261203T223000Z-threat-assessment-and-72-hour-plan-numbers.md (wildfire margin); development/B07/B07-ch2-20261204T020000Z-grass-fire-and-firebreaks.md | Draft; unreviewed |
| C14 | Mine and sealed-space air limits (OSHA) | development/A09/A09-ch1-20261203T191826Z-mine-ventilation-and-air-testing.md | OSHA atmosphere limits fetched; one script |

## 3. Scripts that reproduce the numbers
`python3 -I review/calc/<name>.py` from the repo root; X3 ran each on 2026-12-03, all exit 0.
- a01_stove_chimney_co_checks.py (FAILS: 0); a01_fuel_budget_checks.py; a01_cold_refuge_checks.py; X1_a01_stage01_independent.py (independent re-run)
- A05_charcoal_calc.py (ALL CHECKS PASSED); A05_heaters_calc.py (FAILED CHECKS: none); A05_biogas_calc.py (Summary: ALL PASS)
- B11_ch2_heating_calc.py; C03_grid_loss_calc.py; C05_gas_calc.py

## 4. Sources used
Health Canada residential CO guideline and CO2 guideline; Alberta OHS Code Schedule 1; Kidde help-centre article (alarm response); CDC generator guidance; OSHA H2S page; manufacturer and standards text not read (UL 2034, CSA B365, Alberta Building Code).

## 5. Open questions for the reviewer
1. Are the 3-2-10 chimney rule and the clearances (s.8.8) correct for Alberta code, and for improvised steel stoves?
2. Is a chimney draught of 4-30 Pa a usable guide, and is the gauge worth printing?
3. Should the books recommend alarm placement and tell readers what to do when no alarm exists?
4. Is the rocket heater room-air figure (56 m3/h) safe for sealed modern houses?
5. Are the biogas confined-space and H2S rules adequate, or should biogas be flagged as needing a trained person?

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
