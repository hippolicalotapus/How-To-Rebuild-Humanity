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
