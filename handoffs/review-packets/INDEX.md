# Reviewer packets (DECISION-002 section D, item 3)

Built and maintained by task X3. Last built 2026-12-03. One packet per review domain, in the order set by DECISION-002 section D (by harm if wrong). No reviewer has been approached; the owner approaches reviewers when ready. Volunteer review is fine. The books carry the banner "Not specialist-reviewed" until a record sheet is filled in and entered in registers/VERIFICATION-REGISTER.md.

| Order | Packet | Domain | Suggested reviewer | Biggest open item |
|---|---|---|---|---|
| 1 | RP-1-water-wells-chlorination.md | Water, wells, chlorination | Public-health inspector, drinking-water operator | Well-shock worked example in DECISION-002 is wrong; drop volume unmeasured |
| 2 | RP-2-first-aid-and-doses.md | First aid, medicine doses | Nurse or paramedic; pharmacist; midwife | PPH drug doses (A03 Ch4 s.8.4); home ORS has no governmental source |
| 3 | RP-3-co-stoves-chimneys-fire.md | CO, stoves, chimneys, fire | Gas fitter or chimney inspector; fire prevention officer | Clearances and chimney termination not code-checked |
| 4 | RP-4-structural.md | Spans, roofs, bridges, ice, ash load | Structural engineer (P.Eng.) | Load and span tables, snow loads: X4 not done |
| 5 | RP-5-food-safety.md | Food preservation, safe temperatures | Public-health inspector; food scientist | Whole game bird temperature; salt cure boundary |
| 6 | RP-6-electrical-emp.md | Electrical, EMP | Licensed electrician; EMC engineer | Vol05 Ch3 electrical safety not developed |

## How the packets are kept up to date
Each X3 run re-runs the listed scripts, adds claims from newly drafted chapters (new rows, never silent edits), and records script results with the date. Re-run command for any script: `python3 -I review/calc/<name>.py` from the repository root (scripts that write figures are run from a scratch folder).

## Matching owner test sheets
handoffs/test-sheets/INDEX.md: TS-01 dropper (RP-1, RP-2), TS-02 thermometer (RP-1, RP-5), TS-03 pendulum (RP-2), TS-04 seed tray (not a safety domain), TS-05 stove draught and CO alarm (RP-3).

## Packet coverage not yet done
- Chapters drafted after this run will not be in the claim tables until the next X3 run.
- Domains with claims in B, C, D volumes that are not yet in a packet: C01 and C06 radiation shelter and blast numbers; C02 respiratory protection; C08 heat illness and cooling-room limits (C08 Ch2 uses CDC/NIOSH first-aid steps); B06/B08 heat and wet-bulb work limits; D03 sterilisation and anaesthesia principles. The next X3 runs add these to RP-2, RP-3 or new packets after the owner says which.


## Update 2026-12-04 (X3 run 2)
Each packet has a new section 7 with the claims from chapters drafted since the first build (new rows, none of the section 2 rows changed), the scripts re-run on 2026-12-04 and the added questions. Real clock at the run: 2026-12-04T02:10Z.

| Packet | New claim rows | New biggest open item |
|---|---|---|
| RP-1 water | W13-W17 | Latrine-to-well distance by ground (A06 Ch6): gravel gives days, not months; **B08 Ch2 still uses 50 mg/L well shock** against DECISION-002's at least 100 mg/L (OPEN-DECISIONS 14) |
| RP-2 first aid and doses | F11-F20 | **Magnesium sulfate, nifedipine and calcium gluconate doses for eclampsia (A03 Ch4B)**; lidocaine and antibiotic arithmetic (A03 Ch5); the original's pain-drug ceilings are self-contradictory (1,600 and 4,000 mg/day at the short interval) |
| RP-3 CO, stoves, fire | C15-C21 | Minimum draught differs between chapters (10, 12, 12.5 Pa); unlisted-stove clearance 91/46 cm rests on forum excerpts quoting NFPA 211 |
| RP-4 structural | S11-S15 | Windmill tower and footing loads on assumed coefficients; X4 for RP-4 still not done |
| RP-5 food safety | FS12-FS16 | Whole game birds: three chapters, three figures (74 or 82 C) |
| RP-6 electrical and EMP | E10-E13 | A05 Ch3 now has the DC core; panels, AC wiring, grounding and EMP for A-side loads are still unwritten, so scope the first electrician review to DC only |

Scripts: the scripts listed in packets 1 to 6 (33) plus the new-chapter scripts and the B08, B06, C08, D03 and A01 Ch5 scripts (56 distinct scripts in all) were re-run from a scratch folder on 2026-12-04; every one exited 0 (list in section 7.2 of each packet). New file: review/calc/X3_packet_spotchecks_20261204.py (independent arithmetic spot checks, FAILS: 0).

Domains with claims in B, C, D volumes that are still not in a packet (unchanged; owner has not answered OPEN-DECISIONS 10): C01/C06 radiation shelter and blast numbers; C02 respiratory protection; B06/B08 wet-bulb work limits; D03 sterilisation and anaesthesia principles. C08 Ch2 heat illness is now in RP-2 (F20) and A01 Ch4B heat stroke (F19), because heat stroke first aid is a first-aid claim.
Chapters drafted after this run are not in the tables until the next X3 run.
