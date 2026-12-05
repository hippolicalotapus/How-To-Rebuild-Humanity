# D10 Advanced Scientific Instrumentation and Research: volume plan

Task W16 (sub-run). Plan fixed 2026-12-05. A volume is finished when every chapter below is DONE.

## Scope reading taken (for the editor, X17)
`registers/COMPLETION-RUN-RULES.md` calls D10 "community planning". `handoffs/decisions/DECISION-001` is in force and wins: D10 is "Advanced scientific instrumentation and research". Community planning is placed in A08 and D09 ch 11. The existing draft (`development/D10`: mass, weighing and density) matches the DECISION-001 title.

## Title
How To Rebuild Humanity, Volume D10: Advanced Scientific Instrumentation and Research. Safe laboratory practice, measurement standards and their records, the instruments that make measurement trustworthy (balance, thermometer, lens, microscope, electrical meter), bench analysis and field science, and the method of research.

## Reader
A teacher, pharmacist, assayer, metallurgist, farmer-scientist or tinkerer who must measure things reliably and do bench work safely. Has A07 ch 1 (fair tests and error), ch 2, ch 4 (units) and A04 ch on basic chemistry safety (B v04-c06). No laboratory training is assumed.

## Prerequisites
- Chapter 1 (safety) before any other chapter that involves hot, corrosive, flammable, glass or electrical work. Chapter 2 (mass) before chapters 3, 5 and 8. Chapter 5 (uncertainty) before the analysis chapters.
- Cited, not repeated: A01 ch 4 and A03 for first aid, A03 ch 1 and ch 2 for hygiene and sterilising, A04 and B v04-c06 (basic chemistry and safe lab practice, folded in and deepened), A07 ch 1, ch 4, ch 7, ch 8, A08, A10, D01 (assay, heat treatment), D02 (chemical hazards), D03 (clinic and pharmacy records), D04 (electrical safety), D05 (dimension control, micrometer), D06 (seed moisture).

## Regional note
Baseline sources are central Alberta (53 N, altitude about 600 to 900 m, about 920 hPa typical [UNVERIFIED]). Altitude changes boiling points and air buoyancy; cold winters affect water vessels and glass.

## Content limits for this volume
- No weapons, explosives, toxins, pathogen culturing or enhancement, no synthesis or extraction of illicit drugs. Chemistry chapters cover handling, identification, measurement and protection only.
- Medical and diagnostic content is limited to measurement quality; clinical use goes to D03 and A03.

## Sources
- B = `central-alberta-library/`: v04-c06-basic-chemistry (lab safety rules, chemical first aid, indicators, storage and disposal; owned by A04), v07-c01 to c03 and addenda (A07), v09-c03 (electronics).
- D = `development/D10/D10-ch1-20261204T090000Z-mass-weighing-and-density.md` (folded whole into ch 2; its proposed chapter list absorbed here).
- Scripts: `manuscript/D10/calc/D10_mass_calc.py`.

## Chapters

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-laboratory-safety-and-chemistry-bench-practice.md | Laboratory safety and chemistry bench practice | Hazard control, protective gear, set-up, mixing and heating rules, storage, spill and waste handling, glass, fire, first aid and stop rules for any bench. | B v04-c06 §1. Cite A01, A03, D02, D04. | DONE |
| 2 | ch02-mass-weighing-and-density.md | Mass, weighing and density | Equal-arm balance, weights from water, air buoyancy, density by weighing, steelyard, weighing log. | D (all). Cite D05, D01, D02. | DONE |
| 3 | ch03-temperature-and-heat-measurement.md | Temperature and heat measurement | Thermometers, fixed points with altitude correction, calorimetry. | D §17, §18. Cite A07 ch 7. | DONE |
| 4 | ch04-length-volume-and-time-standards.md | Length, volume and time standards | Reference rods, gauge blocks, volumetric glass and vessels, pendulum and water clocks. | Cite A07 ch 4, D05. | DONE |
| 5 | ch05-uncertainty-calibration-and-the-laboratory-notebook.md | Uncertainty, calibration and the laboratory notebook | Error budgets, calibration chains, repeat tests, notebook rules and record custody. | A07 ch 1, D (weighing log). | DONE |
| 6 | ch06-glass-lenses-and-optics.md | Glass, lenses and optics | Lens and mirror arithmetic, lens grinding and polishing, magnifiers, telescopes. | Cite A04, D02. | DONE |
| 7 | ch07-microscopy.md | Microscopy | Simple and compound microscopes, lighting, slide preparation, measurement in the field of view, care. | Cite A03 ch 1, A07 ch 9 (germ theory). | TODO |
| 8 | ch08-bench-chemical-analysis.md | Bench chemical analysis | Indicators, pH, titration, flame tests, density tests, solubility, assay by weighing. | B v04-c06, v07-c03. Cite D02, D01. | TODO |
| 9 | ch09-spectroscopy-photography-and-recording.md | Spectroscopy, photography and recording | Prism spectra, flame spectra, photographic recording, records of results. | Cite D02, D08. | TODO |
| 10 | ch10-field-science-soil-water-and-weather-instruments.md | Field science: soil, water and weather instruments | Rain gauge, barometer, hygrometer, wind, soil and water tests. | Cite A07 ch 10, A02, A01 ch 2 and 3. | TODO |
| 11 | ch11-electrical-measurement-and-instrument-making.md | Electrical measurement and instrument making | Galvanometer, voltmeter, ammeter, shunts, multi-range and calibration. | Cite D04 ch 1. | TODO |
| 12 | ch12-research-method-review-teaching-and-tables.md | Research method, review, teaching and printable tables | Designing experiments, review, publication, teaching, collected tables. | A07 ch 1, ch 11. | TODO |

## Writing notes for later runs
- Safety (ch 1) is first by design; the mass draft is placed second.
- Constants in ch 2 (Tanaka water-density constants, CIPM air-density form) were read from secondary pages only; X18 should check them.
