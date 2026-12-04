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


## 7. Update 2026-12-04 (X3 run 2): claims from chapters drafted since the first build
Rows below are new; the rows in section 2 are unchanged. The record sheet in section 6 applies to these claim numbers too. Every item is **Draft, Calculation-checked by the author, Not specialist-reviewed, Not physically tested** unless a row says otherwise. Scripts were re-run by X3 on 2026-12-04 from a scratch folder (`python3 -I review/calc/<name>.py`); results are in section 7.2.

### 7.1 New claims
| # | Claim | Where | Status now |
|---|---|---|---|
| C15 | **Stack draft formula and winter value**: dP = g H (p/R)(1/T_out - 1/T_gas) with 3,463 Pa K per metre at sea level; 4.5 m chimney, -33 C outside, gas 120 C, site pressure 93.8 kPa: 23.4 Pa (13.4 Pa at +15 C); cooling up the flue is the central new result; flue gas below about 120 C gives weak buoyancy and creosote risk | development/A06/A06-ch2b-20261204T190000Z-chimneys-flues-draft-mortar-quantities-and-earth-walls.md s.9.1-9.3 | Draft example re-derived by X3 (23.38 Pa). Formula coefficient from a fetched excerpt (3,460); the 120 C figure is from a National Chimney Authority page at excerpt level |
| C16 | **Draught minimum**: A06 Ch2B target 12.5-25 Pa at the collar with a hot fire and "below 10 Pa expect smoke" (RDOS BC 0.05-0.10 in w.c.; another vendor 0.04-0.08 in w.c.); A01 Ch3 s.8.6 step 4 "about 12 Pa often quoted for wood stoves (UNVERIFIED)". A01 Ch3 Table 11 is a conversion table for 4-30 Pa "typical drafts", not a pass range, but the first version of TS-05 used 4-30 Pa as its pass range, which let 4-8 Pa readings pass (fixed in TS-05, 2026-12-04). **Reviewer to settle the minimum draught and what to do below it** | A06 Ch2B s.9.8; A01 Ch3 s.8.6; C3 above | Source-supported at excerpt level (A06); unverified (A01). Contradiction recorded 2026-12-04 in the master register and OPEN-DECISIONS 15 |
| C17 | **CO from a small flue leak**: C_room = f q_flue C_flue / q_vent; 72 m3 room, 10 kW, flue CO 10,000-30,000 ppm (assumed for smouldering): a 1 % leak gives 114 ppm at 0.25 ACH and 343 ppm for the 30,000 ppm case; 5 % leak 1,714 ppm; with no ventilation 1.4 ppm per minute (35 ppm in 25 min, 200 ppm in 140 min). Comparison thresholds 35 / 200 / 1,200 ppm are **recalled, not fetched, unverified**; the action stated is "get out, ventilate, find the leak" at the first headache | A06 Ch2B s.9.6 (finding C-A06-42) | Model arithmetic Calculation-checked (script 51 assertions); flue CO is assumed; the thresholds differ from C1 and C2 above (25 ppm / 1 h; 10 ppm / 24 h; Alberta OHS 25 ppm). Reviewer to say which set the book prints |
| C18 | **Chimney clearance and termination**: 5 cm to a lined masonry chimney = IRC 2021 R1003.18 2 in (51 mm); chimney 3 ft above the roof exit and 2 ft above anything within 10 ft (R1003.9); free-standing stack surface 51 C at 150 C gas, 65 C at 200 C, 92 C at 300 C, chimney fire 280 C (upper bound); the gap must be open top and bottom | A06 Ch2B s.9.7 | IRC excerpt only; **not Alberta Building Code or CSA B365**; surface temperatures from an assumed model |
| C19 | **Stove clearances (unlisted stove)**: 36 in = 91.4 cm to a combustible wall (the original's 90 cm is 1.4 cm short); 50 % reduction with a ventilated shield and 25 mm gap = 46 cm; single-wall pipe 46 cm; do not use 31 cm without a code; combustion air 100 mm duct (78.5 cm2); wall surface limit 60-70 C (planning, UNVERIFIED); "5 seconds touch" rule is a screening tool only (C-A06-27) | development/A06/A06-ch3b-20261203T234500Z-walls-windows-moisture-air-and-stove-placement.md s.9.12, Table 10 | Source-supported only at **hearth-forum excerpt level quoting NFPA 211**; no primary source. Highest-consequence item in this packet for house fire |
| C20 | **Wildfire and house separation**: radiant ignition flux 12.5 kW/m2 piloted, 33.5 kW/m2 spontaneous (Lund report); original 6 m house separation is marginal, 8 m has margin; FireSmart zones 0-1.5 m non-combustible, 1.5-10 m, 10-30 m, 30-100 m; go-or-prepare decision by distance; barrels as first response; fire water 4,500 L per house fire, 9,000-13,500 L per barn | development/A06/A06-ch6-20261204T120000Z-settlement-sanitation-fire-water-and-wildfire-quantified.md s.7.4-7.6, s.9.3, s.9.5-9.7 | FireSmart zones and flux at **excerpt level**; emissive power of burning walls and grass flames, human 4 kW/m2 limit assumed; boreal crown fire, spotting distance and embers **not checked** |
| C21 | Indoor flame and light: lamp and candle fire spacing, "check the chimney and draft first, do not light" | development/A01/A01-ch3-20261204T010705Z-ignition-and-light-numbers.md (lines 82 and 117) | Procedure; 72 script checks pass; fire safety wording needs a fire prevention officer |

### 7.2 Scripts re-run on 2026-12-04 (all exit 0)
a01_stove_chimney_co_checks.py FAILS: 0; **a06_ch2b_chimney_masonry_calc.py ALL CHECKS PASSED; a06_ch3b_envelope_calc.py ALL CHECKS PASSED; a06_ch6_settlement_fire_calc.py ALL CHECKS PASSED; a01_ch3_ignition_light_checks.py 72 checks, 0 failed**; A05_heaters_calc.py (FAILED CHECKS: none), A05_biogas_calc.py, A05_charcoal_calc.py, B11_ch2_heating_calc.py, C03_grid_loss_calc.py, C05_gas_calc.py, a01_cold_refuge_checks.py, a01_fuel_budget_checks.py, X1_a01_stage01_independent.py ran. X3_packet_spotchecks_20261204.py FAILS: 0 (draft example, 36 in = 91.4 cm, 2 in = 51 mm).

### 7.3 Sources added
IRC 2021 R1003.9 and R1003.18 (excerpts); National Chimney Authority page; RDOS BC chimney fact sheet; NFPA 211 as quoted on hearth forums (secondary); Lund University report on external fire spread; FireSmart Canada home-ignition zones. All as read by the A06 runs; X3 fetched none.

### 7.4 Open questions added
6. Minimum draught for a wood stove: 10, 12 or 12.5 Pa, and what should a reader do when the gauge reads 4-8 Pa? (C16)
7. Which CO thresholds (35/200/1,200 ppm recalled in A06 Ch2B; 25 ppm 1 h and 10 ppm 24 h in A01 Ch3) should the book print? (C17)
8. Are 91 / 46 cm and the 60-70 C wall-surface planning figure acceptable for an unlisted stove, or should the book say "follow the stove's listing and the Alberta Safety Codes requirements" and give these only as a floor? (C19)
9. Is a 6 m / 8 m house separation reasonable in a settlement plan? (C20)
