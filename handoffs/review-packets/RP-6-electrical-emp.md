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


## 7. Update 2026-12-04 (X3 run 2): claims from chapters drafted since the first build
Rows below are new; the rows in section 2 are unchanged. The record sheet in section 6 applies to these claim numbers too. Every item is **Draft, Calculation-checked by the author, Not specialist-reviewed, Not physically tested** unless a row says otherwise. Scripts were re-run by X3 on 2026-12-04 from a scratch folder (`python3 -I review/calc/<name>.py`); results are in section 7.2.

### 7.1 New claims
| # | Claim | Where | Status now |
|---|---|---|---|
| E10 | **Small DC system (the original Vol05 Ch3 safety core, now partly developed; closes part of E9)**: energy sizes battery and panel, current sizes cable and fuse; 600 W at 12 V is 50 A, at 24 V 25 A, at 48 V 12.5 A; cable loss for 600 W over 10 m of 10 AWG 164 W at 12 V, 41 W at 24 V, 10 W at 48 V; fuse at 125 % of continuous load and at or below the wire's safe amps; a charged 100 Ah battery can drive over 2,000 A (6 milliohm assumed) into a dead short; main fuse at the positive post, disconnect, fuse on every branch, diode and fuse and dump path in place before the first rotation of a generator | development/A05/A05-ch3-20261203T232812Z-small-dc-electricity-budget-battery-wiring-dump-load-generator-match.md s.9.2-9.4, s.7 | Calculation-checked (24 checks, 0 fail); internal resistance and fuse ratings assumed; **DC fuse and breaker ratings must be the DC ratings (original s6.3)**; no electrician review |
| E11 | **Hydrogen and ventilation, freezing and capacity**: charging lead-acid releases hydrogen; battery capacity about half at -20 C (original, unverified here); cold panels rise in open-circuit voltage (37 V at 25 C reaches about 42 V at -20 C, coefficient -0.29 %/K assumed) so two in series can exceed a controller's limit | same, s.9.7, s.9.8, line 201 | Assumed coefficient; the chapter flags the series-voltage hazard "for later chapters" |
| E12 | **Generator match and dump load**: 12 rpm wheel shaft to about 931 rpm needs about 78 to 1 in two or three stages; household 1,500 W 120 V element is 9.6 ohm, gives 15 W at 12 V and 240 W at 48 V | same, s.9.10, s.9.11, line 179 | Arithmetic re-derived by X3 |
| E13 | Still not developed (needs the owner, OPEN-DECISIONS 11): panels and their wiring (original s3), rewinding salvaged motors (s8.5), AC and household wiring, grounding and lightning, EMP protection of the A-side loads. D04 Ch1 and C03 still point to "A05 (original Vol05 Ch3)" for these | A05 Ch3 line 260; C03 Ch1-2; D04 Ch1 | **The reviewer cannot review what is not written.** Scope the electrician's review to DC systems only until the owner decides |

### 7.2 Scripts re-run on 2026-12-04 (all exit 0)
**A05_electrical_calc.py: 24 checks, 24 OK, 0 FAIL**; C03_ch2_shielding_calc.py, C03_grid_loss_calc.py, C04_ch2_calc.py, C04_solar_calc.py, D04_wire_dropcalc.py ran. X3_packet_spotchecks_20261204.py FAILS: 0 (50 A at 12 V, 9.6 ohm, 15 W).

### 7.3 Sources added
None fetched by X3. A05 Ch3 searched a Canadian insolation chart (solar-store.com) at excerpt level for the sun-hour figures (line 94).

### 7.4 Open questions added
5. Is a DC-only review acceptable as the first scope of RP-6 until A05 Ch3 grows panels and AC wiring? (E13)
6. Are DC fuse ratings, one fuse per branch and a main disconnect at the positive post sufficient wording for lay readers building 12-48 V systems? (E10)
