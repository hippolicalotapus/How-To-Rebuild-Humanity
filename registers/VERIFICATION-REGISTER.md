# Verification register

Levels used: Draft · Source-supported · Calculation-checked · Specialist-reviewed · Physically tested · Publication-approved. A procedure holds only the levels actually performed. No procedure in this repository is specialist-reviewed, physically tested or publication-approved.

| Item | Level reached | Evidence | Gaps |
|---|---|---|---|
| Original archive integrity (Vol01–Vol10) | Checked | sha256sum -c on the ZIP's SHA256SUMS: 10 of 10 OK; per-volume section + addendum bytes equal original minus 2 (registers/ARCHIVE-INVENTORY.md) | Byte-for-byte reassembly not run |
| WATER-003 drinking-water chlorination doses | Source-supported; calculation-checked | EPA page (updated 2026-02-24); review/calc/water003_checks.py 26/26 pass | Alberta/Health Canada, drop calibration, aged-bleach rule, stock design, specialist review, field test |
| WATER-004 well shock | Source-supported; calculation-checked; discrepancy found | CDC well page; recomputed CDC cell 102 mg/L vs manuscript 50 mg/L | Dug versus drilled well specifics, Alberta guidance, specialist review |
| WATER-001, -002, -005, -006 | Open | Prior audit W01, W04 only | Not re-checked this session |
| Other MASTER-TECHNICAL-REGISTER items | Open | None | All |
| Illustrations T85-A/B, T86-A/B | Draft; arithmetic assertions passed (per their INDEX) | development/illustrations/A04-stage06-20261202T215725Z/INDEX.md | Render check, print proof, rights review, workshop tests |
