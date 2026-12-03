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
| A01 cold refuge heat budget and ventilation (development/A01/A01-stage01-20261203T190403Z-cold-refuge-heat-budget.md) | Source-supported inputs; calculation-checked | review/calc/a01_cold_refuge_checks.py all assertions pass; Health Canada CO/CO2, ASHRAE met and CO2 generation, AHFC R-values consulted 2026-12-03 | House surface R and f values are assumptions; sensible heat fraction, CO2 health effects, Alberta CO2 OEL (secondary source only), combustion guidance, field test, specialist review open |
| A03 Ch1 rehydration chapter | Partially source-supported; calculation-checked | WHO/FCH/CAH/06.1 page and MSD Manual (accessed 2026-12-03) for Na 75, glucose 75, 245 mOsm/L; review/calc/A03_rehydration_calc.py (computed 244 mOsm/L; home recipe 156–190 mOsm/L, Na 43–51 mmol/L) | WHO monograph gram composition not fetched; Plan A/B/C classification table and doses not re-fetched; cereal ORS formulation, spoon masses, weight rule, stock level unverified; clinician review, print test pending |


## A02 (added 2026-12-03)
| Item | Level | Basis | Open |
|---|---|---|---|
| A02 draft power and ploughing chapter (development/A02/A02-ch-draft-power-and-ploughing-20261203T190525Z.md) | Draft; source-supported (Tillers TechGuide 2G-210, secondary of ASAE D497.1); calculation-checked | review/calc/a02_draft_power_checks.py, all assertions pass | Direct ASAE D497 reading, specialist (animal science/veterinary) review, welfare thresholds, feed figures, field test of draft meter, evener and hitch strength |
| A05 Ch1A water power survey and sizing (development/A05/A05-ch1-20261203T210000Z-water-power-survey-and-sizing.md) | Calculation-checked by author; weir formula source-supported | review/calc/A05_water_power_calc.py; weir formula and C=(2/3)^1.5 sqrt(g) from ponce.sdsu.edu (2026-12-03) | Wheel efficiencies, 0.8 surface velocity factor, planning C 1.45, sharp-weir 1.84 unverified; no independent re-run, field test, dam-safety or hydrology review, print proof |

## A06 (added 2026-12-03)
| Item | Level | Basis | Open |
|---|---|---|---|
| A06 Ch1 beam sizing method and Vol 6 §7 re-check (development/A06/A06-ch1-20261203T210000Z-beam-sizing-recheck-and-method.md) | Draft; formulas calculation-checked; planning strengths assumed | review/calc/a06_beam_span_recheck.py; clear-wood comparison from OSU Extension quoting Wood Handbook 1999 (secondary, accessed 2026-12-03) | Primary USDA FPL values; local spruce/pine grading; Fv 0.5 MPa assumed; test-acceptance limits proposed; physical load test; engineer review; print proof |
| A08 Ch5A kinship path counting (development/A08/A08-ch5A-20261203T220000Z-kinship-path-counting.md) | Draft; calculation-checked by two methods (path count, recursive kinship); Wright formula source-supported at secondary level only | review/calc/A08_kinship_calc.py; formula pages (creatures.com, ovinapp.com, sporthorse-data.com) read as search excerpts 2026-12-03 | Primary-source check of formula; genetic-counsellor review of Table 2; paper walkthrough; parent-child case hand-checked only |
| A04 heat-treatment budget, quench bath and temper control (development/A04/A04-stage02-20261203T201500Z-heat-treatment-budget-and-quench.md) | Source-supported (cp steel, 1:1 oil rule, tempering list); calculation-checked | review/calc/a04_heat_treat_checks.py all assertions pass; sources consulted 2026-12-03 | Charcoal LHV, oil flash points, non-magnetic temperature, colour-temperature map unverified (fetches denied); forge efficiency and densities assumed; no test, specialist review |
| A10 Ch2 supplement: conversions, firewood budget, on-edge rule (development/A10/A10-ch2-20261203T192000Z-conversions-fuel-and-beam-rules-recheck.md) | Draft; arithmetic calculation-checked from exact unit definitions; no correction needed for Vol10 §1 values beyond C-A10-2; budget example uses assumed inputs | review/calc/a10_ch2_conversion_fuel_recheck.py, review/calc/a10_ch2_tables_and_worked_examples.py; Measurement Canada firewood page read 2026-12-03; Alberta NECB 2020 HDD PDF (base 15 C, no Red Deer) | NIST SP 811 text not opened; steam-table latent heat, thermal, density, melting values unverified; wood heat and woodlot yield need forestry source; lateral restraint spacing; paper walkthrough; specialist review; print proof |
| B01 Ch1 ice load method (Gold P=Ah^2, Tables 1-2, adjustments) | Source-supported (secondary) + Calculation-checked | review/calc/B01_ice_load_calc.py reproduces 14 published table cells (IHSA Table 3, NWT Appx A) | Primary PDFs not read directly by author; Stefan constants and derate unverified; sea ice absent; no specialist review or field test |
| A07 Ch1A standards chapter (development/A07/A07-ch1A-20261203T191710Z-standards-length-mass-volume-time.md) | Draft; calculation-checked by author; EoT partly source-supported | review/calc/A07_standards_calc.py, assertions pass; EoT vs sundials.co.uk (2026-12-03) within 0.31 min | WGS84 g, Tanaka water density, Antoine constants and EoT formula from memory; no independent re-run, physical test or metrology review |



## A09 (added 2026-12-03)
| Item | Level | Basis | Open |
|---|---|---|---|
| A09 Ch1A mine ventilation (development/A09/A09-ch1-20261203T191826Z-mine-ventilation-and-air-testing.md) | Draft; formulas calculation-checked by one script; OSHA atmosphere limits and one paper's Atkinson k values fetched | review/calc/a09_mine_ventilation_calc.py | Methane limits, original 22.3, Alberta OHS Code, field NVP, bellows test, specialist review |
| B04 Ch1 humid air (development/B04/B04-ch1-20261204T000000Z-humid-air-dewpoint-drying-mould.md) | Draft; formulas calculation-checked by one script; sources are search excerpts only | review/calc/B04_humidity_calc.py | Open original Magnus paper and FPL EMC data; basis of 20% wood limits; mould health; latent heat; stove efficiency; dew-point glass and wet-dry test; specialist review |
| B02 Ch W winter water, snow-melt fuel, Gold ice load (development/B02/B02-ch-winter-water-20261203T230000Z-snow-melt-fuel-and-ice-load.md) | Draft; calculation-run once by author; Gold table matched to MN DNR page | review/calc/B02_winter_water_calc.py; MN DNR ice page retrieved 2026-12-03 | Latent/specific heat primary check; wood HV 12-16 MJ/kg and efficiencies assumed; USDA FPL values and Alberta ice guidance not read; independent calc re-run; ice-rescue and hypothermia specialist review; no field test; figure not rendered |
