# RP-6 Review packet: electrical work and EMP protection

Order 6 of 6 in DECISION-002 section D. Built by X3, 2026-12-03. Everything below is **Draft, Calculation-checked by the author; benchmark values read from summaries. Not specialist-reviewed. Not physically tested.** C03 is protective only: no weapon detail.

## 1. Scope for the reviewer
Wire size, voltage drop, ampacity margin and fusing of low-voltage circuits; short-circuit current on a 12 V battery bank; generator and battery autonomy; protecting spare equipment from electromagnetic pulse (shielding, skin depth, slot leakage, cable lengths); AM-radio acceptance test; geomagnetic storm effects on grid and radio. Not in scope: mains (utility) wiring, which the books do not teach, and electrical code compliance.

Suitable reviewers: a licensed electrician or electrical engineer; an EMC or radio engineer for C03 Ch2 and C04.

## 2. Claims at stake
| # | Claim | Where | Status now |
|---|---|---|---|
| E1 | AWG formula and table, resistance per metre, voltage drop and I2R loss | development/D04/D04-ch1-20261204T070000Z-conductors-resistance-and-voltage-drop.md s.6-7 | Calculation-checked (review/calc/D04_wire_dropcalc.py) |
| E2 | Ampacity: choose wire so continuous current is at most about half the published ampacity (practice margin, UNVERIFIED); heat per metre table (AWG 18, 14, 12 at 5, 10, 20 A); HyperPhysics 16 A for AWG 18 would give 5.2 W/m | same, s.9 | Margin rule unverified; ampacity from a secondary web source |
| E3 | Fault current: 12 V / 0.02 ohm = 600 A, so fuse at the source; lead-acid failure risk | same, s.9 | Arithmetic only; no code check (CSA C22.1) |
| E4 | Generator and battery autonomy, fuel per kWh at low load, critical-load triage | development/C03/C03-ch1-20261204T020000Z-grid-loss-autonomy-and-critical-loads.md s.7 | Calculation-checked (C03_grid_loss_calc.py) with hand-derived assertions; CDC generator guidance read as summary |
| E5 | DOE 2021 HEMP benchmark: E1 50 kV/m peak at 4.84 ns, FWHM 23 ns; E2 100 V/m; E3a 80 V/km; E3b 50 V/km; "not hardening standards" | development/C03/C03-ch2-20261204T040000Z-pulse-effects-and-shielding-spare-equipment.md s.7.1, Table 1 | Reproduced by script; small differences from the memo's rounded tables (memo 38, 81, 49 vs 36.8, 79.5, 48.5) |
| E6 | Skin depth and absorption (formula source s2; constants assumed); slot-leakage rule of thumb (unverified); shielding effectiveness of a 300 mm can | same, s.7.4-7.5 | Rule of thumb unverified |
| E7 | Spare-equipment protection procedure and AM-radio acceptance test | same, s.8, s.11 | Procedure unreviewed; not physically tested |
| E8 | HF radio absorption (NOAA D-RAP formulas), geomagnetic latitude, radio-horizon relay chains | development/C04/C04-ch2-20261204T120000Z-radio-navigation-and-timekeeping-when-the-ionosphere-is-disturbed.md; C04 Ch1 | Calculation-checked; NOAA formulas read as summary |
| E9 | Original Vol05 Ch3 "Rebuilding Electricity: salvaged solar, generators, batteries, wiring and safety" | Orig Vol05 lines 1487-2296 | **Not developed in A05**: the electrical safety material the other volumes lean on is only in the original (see dependency list) |

## 3. Scripts that reproduce the numbers
`python3 -I review/calc/<name>.py`; X3 ran each on 2026-12-03, all exit 0: D04_wire_dropcalc.py, C03_grid_loss_calc.py, C03_ch2_shielding_calc.py, C04_ch2_calc.py. Also C04_solar_calc.py (not run).

## 4. Sources used
US DOE 2021 memo on HEMP benchmarks (IEC 61000-2-9 values); NOAA SWPC D-RAP documentation; HyperPhysics wire table (secondary); CDC generator guidance. Not read: CSA C22.1 (Canadian Electrical Code), IEC 61000 standards, any EMC test report.

## 5. Open questions for the reviewer
1. Is half-ampacity a safe default for continuous load on improvised wire, and what is wrong with relying on a web table?
2. Is fusing at the source adequate for a battery bank, and how should the books show fuse sizing?
3. Do the shielding and slot-leakage rules mislead (a metal can is not a Faraday cage if the lid leaks)?
4. Which parts of Vol05 Ch3 must be corrected before anything electrical is printed?
5. Is the AM-radio acceptance test a meaningful check?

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
