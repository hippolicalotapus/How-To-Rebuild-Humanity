# A04 — Bloomery iron: ore, charcoal and blast budgets, and how to read a smelt

Additive draft, UTC 2026-12-03. Proposed placement: quantitative companion to original Vol04 Ch2 Part 6 (§6.1 to §6.7) and Part 1.4. Originals untouched. Status: draft; source-supported inputs from experimental-iron-smelting records; arithmetic checked by review/calc/a04_bloomery_checks.py (+ .out.txt). No smelt has been run by the author of this text. Figure: development/illustrations/A04/A04-F01-bloomery-furnace-section.svg.

Cross-references: Vol04 Ch2 Part 1 (charcoal), Part 2.2 (bellows), Part 4 (steel), Part 0 (safety); development/A04/A04-stage02 (heat-treatment budgets); development/D10 Ch1 (weighing, balances); Vol09 Ch2 (refining).

## 1. Purpose
Part 6 says what a smelt looks like and expects "10 to 25 % of ore weight" as bloom and "5 to 15 kg charcoal per kg iron". A crew planning a day needs to know: how much iron an ore can at best give, how much air the furnace needs, how big a bellows must be, how much ore and charcoal to prepare, and how to judge a result from the log. This chapter supplies the formulas, worked examples and tables, and compares the original figures with published experimental runs.

## 2. Principles
1. **Iron content of the ore sets the ceiling.** Mass fraction of Fe in a pure mineral = (Fe atoms × 55.845) / formula mass. Computed (atomic weights Fe 55.845, O 15.999, H 1.008, C 12.011):

| Mineral | Formula | Fe, % by mass |
|---|---|---|
| Hematite | Fe2O3 | 69.94 |
| Magnetite | Fe3O4 | 72.36 |
| Goethite / bog ore (idealised) | FeOOH | 62.85 |
| Siderite (ironstone) | FeCO3 | 48.20 |

Real ore is never pure: the Wareham runs below used ores assayed or stated at 48 % and 55 % Fe.

2. **Roasting changes mass.** Roasting goethite to Fe2O3 retains 159.69 / (2×88.85) = 89.9 % of the mass (water lost); roasting siderite to Fe2O3 retains 68.9 % (CO2 and CO lost). Weigh ore after roasting and say which weight a ratio refers to.

3. **Minimum carbon is small; real charcoal use is large.** Fe2O3 + 3C → 2Fe + 3CO needs 3×12.011/(2×55.845) = 0.323 kg carbon per kg iron. Real runs burn 4 to 7 kg of charcoal per kg of bloom (§7) because charcoal also heats the furnace and the charge, and the blast burns carbon at the tuyere.

4. **Silica takes iron into the slag.** Silica (SiO2) in the ore combines with iron oxide to form iron-silicate slag (fayalite, 2FeO·SiO2). If all silica is fluxed this way, 2×55.845/60.084 = 1.859 kg Fe is locked in slag per kg SiO2. This is an upper-bound idealisation: other gangue and charcoal ash also form slag, and some FeO is reduced. It still shows why clean ore matters.

5. **Blast per cross-section.** Experienced smelters report bloom quality depends on air rate per cm² of hearth cross-section (§4). Too little air gives high-carbon, unforgeable lumps; very high air burns iron back to oxide at the tuyere.

## 3. Prerequisites
Vol04 Ch2 Part 0 (outdoor work, carbon monoxide, hot slag), Part 1 (dry charcoal, egg-sized), Part 2.2 (a working bellows), Part 3 (forging a bloom needs a smith's forge and a crew of strikers). A balance able to weigh 20 kg to within about 100 g (D10 Ch1; a steelyard or equal-arm balance you made is acceptable).

## 4. Calculations

### 4.1 Maximum iron from an ore
Formula: Fe_max (kg) = ore mass × Fe fraction − 1.859 × (ore mass × SiO2 fraction), clamped at zero.
Worked example (idealised): 100 kg ore, 48 % Fe, 10 % SiO2. Fe_max = 48 − 1.859×10 = 29.4 kg. The same ore with 5 % SiO2: 48 − 9.3 = 38.7 kg. Halving the silica raises the ceiling by about 9 kg per 100 kg ore.
Limitations: assumes all silica fluxed as 2FeO·SiO2; ignores other gangue; the bloom also contains trapped slag, so bloom mass is not iron mass.

### 4.2 Air rate and furnace size
Published guidance relayed in the Kiel Materials Science hyperscript summary of Sauder and Williams' practice (read 2026-12-03, second-hand, primary not read): carbon in the bloom rises as blast approaches about 0.6 L/min per cm² of furnace cross-section; around 1.2 to 1.5 L/min per cm² the hearth runs hotter and the bloom forms lower and better protected by slag.
Formula: area = π/4 × D²; blast = rate × area.

| Inside diameter D (cm) | Area (cm²) | Blast at 0.6 (L/min) | at 1.2 | at 1.5 |
|---|---|---|---|---|
| 25 | 490.9 | 295 | 589 | 736 |
| 28.5 | 637.9 | 383 | 765 | 957 |
| 30 | 706.9 | 424 | 848 | 1060 |
| 35 | 962.1 | 577 | 1155 | 1443 |

Cross-check: the three Wareham Forge 2012 runs used 800 to 900 L/min on a 27 to 29 cm furnace, which is 1.25 to 1.4 L/min per cm² (28.5 cm: 765 to 957 L/min at 1.2 to 1.5). The two sources agree.

### 4.3 Air from charcoal burn
Air to burn carbon fully to CO2 at 20 °C = 24.06 L/mol ÷ 12.011 g/mol ÷ 0.2095 = 9.56 L air per gram carbon (half that if only to CO).
Worked example: Wareham run 52 added 1.8 kg charcoal per 12 min = 9.0 kg/h. At an assumed 85 % carbon (unverified): 7.65 kg C/h. To CO: ≈612 L/min; to CO2: ≈1224 L/min. The 800 L/min used lies between the two, as expected for a furnace burning mostly to CO low down and CO2 above.

### 4.4 Tuyere velocity
Formula: v = (Q/60000)/(π/4·d²) with Q in L/min, d in m.
Worked example: 800 L/min through one 2.5 cm bore: 4.909 cm² → 27.2 m/s. Split over two tuyeres: 13.6 m/s each. Clay tuyeres are blown at the same airflow; large bores lower velocity and penetration, small bores raise back-pressure on the bellows.

### 4.5 Hand-bellows sizing
A hinged wedge (box) bellows displaces about ½ × width × length × gap at the open edge.
Worked example: 40 cm × 60 cm board, 25 cm gap: ½×0.40×0.60×0.25 = 0.030 m³ = 30 L per stroke. Assuming 60 % of displaced air reaches the furnace (unverified; leaks, valve losses), delivering 800 L/min needs 1333 L/min nominal = 44 strokes/min of 30 L.

| Gap (cm) | L/stroke | Strokes/min for 800 delivered |
|---|---|---|
| 20 | 24 | 56 |
| 25 | 30 | 44 |
| 30 | 36 | 37 |

Reading: a 28 cm furnace at full blast needs more bellows than most hand crews can sustain for hours; this is why Part 6.4 asks for two alternating pumpers and why a smaller diameter (25 cm: 589 to 736 L/min) or a second bellows pair is sensible for a first smelt. Whether a real crew can hold these rates for 5 hours is untested here.

## 5. Materials and quantities for a planning run
Use the ratios from §7. For a target raw bloom of M kg: ore ≈ 3 to 3.6 × M (kg, ore at ~48 to 55 % Fe); charcoal ≈ 4 to 7 × M for a tuned furnace and 7 to 15 × M for a first attempt (original text); plus preheat charcoal.
Worked example, target 8 kg bloom: ore 24 to 29 kg; charcoal 32 to 56 kg (tuned), up to 120 kg (first attempt, the original's upper figure).

## 6. Tools and how to make them
- Weighing: equal-arm balance or steelyard with a bucket and stones calibrated against a known water volume (1 L ≈ 1 kg); the 20 kg range needs a stout beam (D10 Ch1).
- Tuyere: a fired clay tube. Roll a clay slab around a greased or paper-wrapped wooden dowel of the bore diameter (e.g. 2.5 cm), seal the seam, remove the dowel when leather-hard, dry slowly, fire in a charcoal fire. Wareham used forged copper tips and ceramic tubes; a clay tube is the substitution path from the original Part 6.3. Untested here.
- Charge measure: a scoop or bucket weighed once full of charcoal and once of ore, then counted (volume measure plates in A04 stage05).
- Furnace: clay and sand per Part 6.3; the Wareham runs used 4 cm walls in one run, which is below the original's 10 to 15 cm; do not copy without a drying and firing test.
- Hooks, tongs, rake: forged from scrap per Part 3.

## 7. Comparison with experimental runs
Source: Wareham Forge 2012 smelt overview (warehamforge.ca/ironsmelting/smelt/smelt12.html, read 2026-12-03). Electric blower, short-shaft clay furnaces, charcoal maple/oak.

| Run | Charcoal (kg) | Ore (kg) | Ore Fe | Bloom (kg) | Yield stated | Yield = bloom/ore | Charcoal/ore | Charcoal per kg bloom | Ore per kg bloom |
|---|---|---|---|---|---|---|---|---|---|
| 50 | 48 | 43.9 | not stated | 12.3 (8.8 compressed) | 28 % | 28.0 % | 1.09 | 3.90 (5.45 per compressed kg) | 3.57 |
| 51 | 49 | 31.8 | 48 % | 11.1 | 35 % | 34.9 % | 1.54 | 4.41 | 2.86 |
| 52 | 50 | 24.0 | 55 % | 7.1 | 22 % | 29.6 % | 2.08 | 7.04 | 3.38 |

Findings against the original text:
- Original "1 part ore to 1 to 2 parts charcoal by weight" is consistent with charcoal/ore of 1.09 to 2.08.
- Original "bloom 10 to 25 % of ore weight" is below the 28 to 35 % seen in these tuned runs; first attempts may still be lower. The original range is a conservative first-run expectation, not an error; keep it and add the experimental figures.
- Original "5 to 15 kg charcoal per kg of finished iron" brackets 3.9 to 7.0 kg per kg raw bloom and 5.45 per kg compressed bloom. The low end of the original is supported; the high end is a first-attempt allowance (unverified).
- Run 52 yield: the page states 22 %, but 7.1/24.0 = 29.6 %. The discrepancy is unexplained (possibly a different ore weight or yield definition); recorded as C-A04-BL-1, not resolved.
- Fe ceiling: run 51 ore held 31.8×0.48 = 15.3 kg Fe; bloom 11.1 kg is at most 73 % of that if pure iron; run 52 ore held 13.2 kg Fe; bloom 7.1 kg is at most 54 %. Blooms carry slag, so true iron recovery is lower than these ceilings.
These are experts' electric-blast runs on assayed ore. They do not show what a hand-blown first smelt will do.

## 8. Four operating conditions
- **Standard** (assayed ore, blower or two good bellows pairs): size D from §4.2, plan from §5, log everything (§11).
- **Resource-constrained** (hand bellows, ore of unknown Fe): assume 30 to 40 % Fe in field ore (unverified), use D = 25 cm to keep air demand near 600 to 740 L/min, expect the first bloom to be small.
- **Emergency** (scrap rust and forge scale only): oxide scale from forging is mostly iron oxide (Fe3O4 at 72.4 % Fe if pure; real scale is mixed and oily). Treat as a rich ore; wash and dry; low silica is an advantage. Quantity small; use for a trial.
- **Last resort**: if blast or crew cannot hold 600 L/min, scrap steel is worth far more per labour hour (original Part 6 reality check). Do not start a bloomery without a charcoal stock of at least the §5 figure.

## 9. Steps for a planning day
1. Choose ore; roast; crush to 1 to 2 cm; weigh after roasting.
2. Compute D, air, tuyere, bellows (§4); compare with what the crew can deliver.
3. Compute charcoal and ore quantities (§5); prepare 25 % more charcoal.
4. Dry the furnace slowly for days; fire it empty (Part 6.3).
5. Run the smelt per Part 6.4, logging masses per charge.
6. Weigh the raw bloom, then the forged bar. Compute §7 ratios and compare.

## 10. Inspection and tests
- Charcoal: dry, black all through, no brands; weigh a scoop.
- Ore: grind a sample; magnetism after roasting; heaviness.
- Bloom: forge a test bar; spark test (Part 4.1); bend test; cold-short brittleness suggests phosphorus (Part 6.5, unverified).
- Record yield, charcoal per kg and ore per kg for every run.

## 11. Printable log addition
Add to the Part 6.7 log: charcoal weight per charge; ore weight per charge; time of each; blast estimate (strokes per minute × L per stroke × efficiency); tuyere bore; bloom raw and forged weights; calculated yield % = bloom/ore×100; charcoal per kg bloom.

## 12. Failure modes and troubleshooting (additions)
| Symptom | Number to check |
|---|---|
| Bloom hard, high-carbon, unforgeable | blast per cm² below ~0.6 to 1.0 L/min (Kiel summary of Sauder and Williams); too much charcoal to ore |
| Sparks at the tuyere, burning bloom | blast far above 1.5 L/min per cm² (relayed, unverified) |
| Charcoal runs out before bloom forms | charcoal per kg bloom ≥ 7 on a first run; stock too small |
| Yield far under 10 % | ore Fe too low or silica too high (§4.1), or blast too weak |
| Tuyere blocked | velocity too low or tuyere too deep (Part 6.5) |

## 13. Maintenance
Re-weigh the balance before each smelt. Repair the lining between runs. Keep log sheets with the book.

## 14. Resource use
Planning example: 8 kg bloom needs 24 to 29 kg ore and 32 to 120 kg charcoal. Charcoal from wood at 10 to 20 % yield (Part 1.2) means 160 to 1200 kg of dry wood for 32 to 120 kg of charcoal (32/0.20 to 120/0.10). This is the dominant cost; see Part 1.4.

## 15. Environmental limits
Wet ore, wet charcoal, rain on the furnace and wind gusts at the tuyere all lower yield. Cold weather needs longer drying and preheat (Part 2.4). Outdoors only.

## 16. Risks
Carbon monoxide at the top flame and in any enclosed space; molten slag; burns from the bloom; flying slag when hammering; heavy lifting. Follow Part 6.4 safety text. Blooms are hammered by a trained crew with eye protection. Specialist review (metallurgist, safety officer) is required before this chapter is relied on.

## 17. Sources and verification status
- Wareham Forge, 2012 Iron Smelt Experiments overview, warehamforge.ca/ironsmelting/smelt/smelt12.html, read 2026-12-03 (runs 50 to 52; blast 800 to 900 L/min; charcoal and ore masses; stated yields).
- Kiel University Materials Science hyperscript, "Lee Sauder and Skip Williams Smelt Iron", tf.uni-kiel.de/matwis/amat/iss/kap_a/advanced/aa_2_5.html, read 2026-12-03; blast rates relayed second-hand; primary Sauder and Williams text not read.
- Atomic weights: standard rounded values from memory, consistent with common tables; not re-read from IUPAC in this run (unverified source citation, arithmetic checked).
- Level reached: Draft; source-supported (two web pages); calculation-checked. Not verified: charcoal carbon fraction (85 % assumed), bellows efficiency (60 % assumed), fayalite upper bound against real slags, forge-scale composition, clay tuyere method, 4 cm wall viability, whether a hand crew can sustain the blast rates, any Alberta ore Fe content. No physical test, specialist review or print proof.
