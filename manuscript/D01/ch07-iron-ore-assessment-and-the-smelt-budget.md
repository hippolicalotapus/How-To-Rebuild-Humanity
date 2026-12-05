# D01 Chapter 7: Iron ore: assessing a sample and budgeting a smelt

Volume D01. Status: DRAFT, folded into the manuscript from `development/D01/D01-ch1-20261204T060000Z-iron-ore-assessment-and-bloomery-mass-balance.md` (original kept unedited) by task T4 on 2026-12-05. Nothing was removed from the draft's text. The notes below were added; the draft's own verification labels (SOURCE-READ, SCRIPT-CHECKED, UNVERIFIED, ASSUMED) are unchanged.

**Safety page, read first.** The draft's own risk statement, repeated here:

Carbon monoxide: no fires in closed rooms, never sleep near a smouldering charcoal pile. Burns: tongs, leather gloves, long sleeves. Eye injury from hammered rock: eye protection. Dust from crushing: work outdoors, wet the sample, cover nose and mouth with a damp cloth (silica dust; this is a precaution, not a protection standard). Mines and pits collapse and can hold bad air: A09 Ch1 Part 8; never enter alone. Specialist review is needed for mine entry and for any smelt design. Cuts from sharp fragments: sort residues with gloves.

**Cross-references by volume and chapter.** D01 ch 6 (fuel, refractories, air and heat); D01 ch 8 (the small bloomery); D01 ch 5 (salvaged metal); D02 ch 10 (ores and minerals); A04 (Vol 4) and `development/METALLURGY-001.md` to `METALLURGY-004-CHARCOAL.md`; A05 ch 1 and 2 (mechanics, hand blowers).

**Time ordering.** Order of work: assess the sample (sections on streak, magnet and density), estimate grade and silica loss, then budget ore, charcoal and air for the smelt in D01 ch 8.

**Calculation check.** `review/calc/D01_ore_bloomery_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly.

## Original draft header

Additive draft, UTC 2026-12-04. Volume D01 (Metallurgy, mining and mineral processing; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D01_ore_bloomery_calc.py, output D01_ore_bloomery_calc.out.txt) and key values hand-checked. Experimental run data were read from one web page on 2026-12-04 (section 20). No smelt, test, specialist review or print proof was done. This chapter is accounting and ore assessment; it gives no furnace dimensions or blowing schedule (planned chapters, section 19).
Cross-references: A04 Ch2 (blacksmithing, smelting; development/A04/ heat-treatment chapter) for working the bloom; A07 Ch1A (development/A07/) for the balance, double weighing and standards of mass; A09 Ch1 Part 8 (development/A09/) for mine ventilation and air testing; development/METALLURGY-003.md (TOOL-033 to 038) and METALLURGY-004-CHARCOAL.md for charcoal ratios, bloomery distinctions and residue sorting; development/CERAMICS-001.md for pots and clay.
Not covered: smelting weapons or any non-iron metallurgy; no explosive, toxin or weapon content is given.

## 1. Purpose
A smelt wastes weeks of fuel and labour if the ore cannot make iron. This chapter lets a reader with only a balance, a fire and a magnet (a) identify likely iron minerals, (b) estimate the iron in a sample from simple measurements, (c) estimate how much iron the silica in the ore will tie up in slag, (d) check that fuel carbon is sufficient, and (e) plan ore, charcoal and wood for a target bloom mass and compare outcomes honestly.

## 2. Principles
1. **Iron oxide gives iron only when oxygen is removed by carbon monoxide at high temperature; the iron stays solid (a bloom).** Direct reduction to a solid bloom differs from melting and casting (METALLURGY-003, TOOL-035).
2. **Mass accounting is the test.** Ore in = bloom + slag + unreduced ore + losses. Record every term (TOOL-037).
3. **Silica in the ore competes for iron.** Iron oxide combines with silica to form a slag (fayalite, Fe2SiO4). Every kilogram of SiO2 can tie up 1.859 kg of iron (Table 3). Rich but silty ore can be worse than poorer clean ore.
4. **Most fuel is for heat, not chemistry.** The carbon needed to reduce the iron is a small part of the carbon charged (section 8).
5. **Yield definitions differ.** Always state: bloom mass ÷ ore mass (as charged, which moisture basis), or iron recovered ÷ iron charged. The two are not interchangeable.
6. **Laboratory and published results do not transfer to unassayed local ore** (TOOL-036).

## 3. Prerequisites
Equal-arm balance and weights or double weighing (A07 Ch1A); fire and a fireproof pot or tray (CERAMICS-001); charcoal (METALLURGY-004); pencil and a paper log (Form D01-1, section 12).

## 4. Materials
Ore samples collected at known places (record place, depth, date, associated rock). Charcoal. Water. A magnet (a salvaged loudspeaker or motor magnet) or, if none, a steel needle magnetised by stroking (unverified). A hard white tile or unglazed ceramic piece for streak.

## 5. Tools and how to make them
- **Balance**: A07 Ch1A. A 1 % resolution is enough for everything here.
- **Streak plate**: broken unglazed ceramic; scratch the ore across it and read the powder colour.
- **Crusher**: a hard stone hammer on a stone anvil, sample wrapped in cloth or enclosed in a bag to contain chips. **Eye protection is required** (a clear flat of glass or horn in a frame; chips from hard rock are sharp and fast).
- **Water-displacement rig** for specific gravity: a thread, a balance arm, a jar of water (section 9).

## 6. Substitutions
Standard: laboratory assay (not available after infrastructure loss). Resource-constrained: balance, magnet, streak, density, roast loss (this chapter). Emergency: streak, magnet and "heft" against a reference lump of known iron (compare equal volumes by hand and by water displacement) plus a tiny trial smelt record. Last resort: no balance — compare ore and a known lump by counting equal-volume scoops on a hand-balance beam made from a straight stick on a pivot. Results are ranking only; do not compute yields from them.

## 7. Iron minerals and what a sample can be
Table 1 uses standard atomic masses (Fe 55.845, O 15.999, H 1.008, C 12.011). Fe fraction = (atoms of Fe × 55.845) ÷ molar mass.

| Mineral | Formula | Molar mass g/mol | Fe % by mass | Streak (textbook, unverified here) | Magnet |
|---|---|---|---|---|---|
| Magnetite | Fe3O4 | 231.53 | 72.36 | black | strongly attracted |
| Hematite | Fe2O3 | 159.69 | 69.94 | red-brown | weak or none |
| Goethite | FeOOH | 88.85 | 62.85 | yellow-brown | none |
| Limonite (n=1) | FeOOH·H2O | 106.87 | 52.26 | yellow-brown | none |
| Siderite | FeCO3 | 115.85 | 48.20 | white to pale brown | none |
| Wüstite (made in the furnace) | FeO | 71.84 | 77.73 | — | — |
| Fayalite (slag) | Fe2SiO4 | 203.77 | 54.81 | — | — |

Notes: Pyrite (FeS2, 46.5 % Fe per Kiel Materials Science page) is a poor ore because sulfur harms iron; avoid it. Bog iron is limonite mixed with sand and organic matter; its iron content varies widely (the Kiel page reports reports of 58–68 % in some, which is unverified for any local deposit). The Kiel page lists goethite at 62.58 %; the formula gives 62.85 % (see CORRECTION-REGISTER C-D01-1).

## 8. Steps (resource-constrained route)
**8.1 Collect and record.** Take several lumps from one place, break one open, look at fresh faces. Label each sample; keep one back unheated.

**8.2 Streak and magnet** (Table 1). A red-brown streak with no magnet response suggests hematite; yellow-brown suggests goethite or limonite; black and strongly magnetic suggests magnetite.

**8.3 Specific gravity (SG).** Weigh the dry lump in air (m_a), then suspended by thread in water without touching the jar (m_w).
SG = m_a ÷ (m_a − m_w). Worked example: m_a = 120 g, m_w = 92 g, SG = 120 ÷ 28 = 4.29. Textbook SG ranges (hematite about 5, magnetite about 5, goethite about 3.3–4.3, siderite about 3.9) are from general mineralogy memory and are unverified here; use SG only to compare your samples with each other and with a lump of known identity. A lump with much quartz (SG about 2.65) has a lower SG than the pure mineral.

**8.4 Roast loss test (ideal values).** Heat a crushed, dry, weighed sample in a clean pot in a charcoal fire at dull red heat in open air until its mass stops changing across two weighings 15 minutes apart. Do it outdoors, upwind, with the pot on a bed of coals: siderite releases carbon dioxide and fuel releases carbon monoxide; never roast in a closed room. Loss fraction = (m_before − m_after) ÷ m_before.
Ideal losses: goethite → hematite, 2FeOOH → Fe2O3 + H2O, loses 18.015 ÷ (2 × 88.851) = 10.14 %. Siderite → FeO + CO2 loses 44.009 ÷ 115.853 = 37.99 %. Limonite (n=1) loses 33.72 % in total water. Worked example: 50.0 g sample after roasting weighs 45.1 g, loss 9.8 %: close to goethite (10.1 %) if the sample is dry and clean; the remainder may be quartz and clay. Roasting also loses clay water and burns organic matter, so treat the result as a bracket, not an assay. Roasted ore breaks more easily (a practical observation, unverified here).

**8.5 Estimate iron content.** Fe grade g (mass fraction of dry ore) ≈ (fraction of the sample that is the iron mineral) × (Fe fraction of that mineral). If a roast loss matches goethite at 98 % purity, g ≈ 0.98 × 0.6285 = 0.616 (prior to checking silica, section 8.6). Record as an estimate with its basis.

**8.6 Estimate silica.** After roasting, crush, rinse and decant fine powder from heavy grains with a "panning" swirl in a pot. Dry the light residue (mostly quartz and clay) and weigh it; express as a fraction s of the dry sample mass. This is a rough ceiling for gangue silica, not an assay.

**8.7 Slag-locked iron.** From Table 3: Fe locked per kg SiO2 = 2 × 55.845 ÷ 60.084 = 1.859 kg/kg (SiO2 = 28.085 + 2 × 15.999 = 60.083).
Free iron per mass of ore = ore × (g − 1.859 × s).
Worked example: 24 kg ore, g = 0.50, s = 0.20. Total Fe = 12.00 kg. Locked = 1.859 × 4.8 = 8.92 kg. Free Fe = 3.08 kg, which is 25.6 % of the iron and 12.8 % of ore mass.
Table 3 and Figure D01-F01 give free Fe in kg per 100 kg dry ore:

| Ore Fe | SiO2 0 % | 5 % | 10 % | 15 % | 20 % | 25 % |
|---|---|---|---|---|---|---|
| 40 % | 40.0 | 30.7 | 21.4 | 12.1 | 2.8 | 0 |
| 50 % | 50.0 | 40.7 | 31.4 | 22.1 | 12.8 | 3.5 |
| 60 % | 60.0 | 50.7 | 41.4 | 32.1 | 22.8 | 13.5 |

Limit of the model: it assumes all SiO2 becomes fayalite and nothing else in the ore or lining joins the slag. Real slags also take up alumina, lime, manganese and furnace lining (TOOL-035), and contain more FeO than fayalite alone, so it is a screening estimate, not a prediction. Whether adding lime-bearing material (limestone) would reduce the iron lost is not verified here and is left to the planned furnace chapter.

**8.8 Fuel carbon check.** Fe2O3 + 3C → 2Fe + 3CO needs 3 × 12.011 ÷ (2 × 55.845) = 0.3226 kg C per kg Fe (to CO2 instead of CO the figure halves to 0.1613). Charcoal is mostly carbon but varies; 80 % fixed carbon is assumed here and is unverified. Worked check against published run 49 (section 10): ore 24 kg at about 65 % Fe contains 15.6 kg Fe; reducing all of it to CO needs 0.3226 × 15.6 = 5.0 kg C; charcoal charged 48 kg × 0.80 = 38.4 kg C; the chemistry needs 13 % of the carbon charged. The rest supplies heat and covers losses; this is why charcoal-to-ore ratios cannot be cut to the stoichiometric minimum.

**8.9 Batch planning formulas.** For a target bloom mass B (kg), yield y (bloom ÷ ore as charged), charcoal-to-ore ratio r (mass), and wood-to-charcoal ratio w:
ore = B ÷ y; charcoal = ore × r; wood = charcoal × w.
Example: B = 5 kg, y = 0.20, r = 2.0, w = 5.0: ore = 25.0 kg, charcoal = 50.0 kg, wood = 250 kg. Table 4:

| Yield y | Ore kg | Charcoal kg (r=2) | Air-dry wood kg (w=5) |
|---|---|---|---|
| 10 % | 50.0 | 100.0 | 500 |
| 20 % | 25.0 | 50.0 | 250 |
| 30 % | 16.7 | 33.3 | 167 |

Wood-to-charcoal ratios of 4:1 to 6:1 (air-dried wood to charcoal, earth-mound method) come from the FAO charcoal publication already recorded in METALLURGY-003 TOOL-033; ratios are not guaranteed.

## 9. Drawings
Figure D01-F01 (development/illustrations/D01/D01-F01-free-iron-vs-silica.svg): free iron per 100 kg ore against silica fraction, three ore grades, fixed axes 0–30 % and 0–70 kg, monochrome line styles. Planned, not drawn: F02 balance and double weighing for ore, F03 water-displacement rig, F04 roast-test setup, F05 mass-balance flow (ore, fuel, bloom, slag, losses).

## 10. Measurements and published run data
Experimental smelts listed by the Wareham Forge experiment overview (one web page; the underlying records are not independently checked):

| Run | Ore (stated) | Ore kg | Charcoal kg | Bloom kg | Stated yield | Bloom ÷ ore (computed) | Charcoal ÷ ore | Wood per kg bloom at 4:1–6:1 |
|---|---|---|---|---|---|---|---|---|
| 47 | limonite mainly, plus hematite | 29 | 38 | 2.2 | 8 % | 7.6 % | 1.31 | 69–104 kg |
| D24 | limonite (poor) | 24 | 48 | 2.7 | 11 % | 11.3 % | 2.00 | 71–107 kg |
| D25 | ore at 44 % Fe | 24 | 47 | 5 (estimate) | 19 % | 20.8 % | 1.96 | 38–56 kg |
| 49 | taconite, estimated 65 % Fe | 24 | 48 | 6.4 | 33 % | 26.7 % | 2.00 | 30–45 kg |
Run 48 produced no bloom; run 46 recorded no bloom mass.
Observation: stated and computed yields agree for runs 47 and D24, differ by about 2 points for D25 (the bloom is an estimate), and differ by 6 points for run 49 (33 % stated against 26.7 % computed). The page does not define "yield"; treat the stated column as unverified. Ranges of 17–26 % in other experiments (Stepanov et al. 2022, per METALLURGY-003 TOOL-037) are consistent with this spread. Run 49 recovers about 41 % of the iron charged if the bloom were pure iron (6.4 ÷ 15.6), an upper bound because blooms contain slag and carbon.

## 11. Formulas
All formulas appear with worked examples in section 8: Fe fraction (Table 1), SG (8.3), roast loss (8.4), grade (8.5), locked Fe (8.7), carbon need (8.8), batch plan (8.9). Define each symbol in the log (Form D01-1).

## 12. Inspection and tests (Form D01-1, paper)
Record per sample: place/date; streak; magnet; m_a, m_w and SG; mass before and after roast and loss %; light residue fraction s; estimated g; free Fe per 100 kg from Table 3 (interpolate linearly; between 10 % and 15 % SiO2 at Fe 50 %: 31.4 to 22.1). Sign and date each line. After any smelt record ore, fuel, bloom, slag, unreduced pieces and losses separately (TOOL-037/038) and compute y both ways (principle 5).

## 13. Failure modes
Rich-looking ore that is mostly silica; ore with sulfur (pyrite); samples not representative of the deposit; moisture left in ore (inflates ore mass); charging ore unroasted when carbonate or hydrate makes it break unevenly (unverified); counting bloom including slag as iron; comparing yields with different definitions.

## 14. Troubleshooting
| Symptom | Likely cause | Check |
|---|---|---|
| Roast loss above 11 % but streak yellow-brown | clay water, organic matter, or limonite (n>0) | compare 33.7 % limonite; recheck with panned residue |
| Roast loss near 38 % | siderite or limestone present | acid-free check not given here; confirm by streak and texture |
| Computed free Fe ≤ 0 | silica too high for this model | blend with cleaner ore only after small trial |
| SG much lower than expected | quartz-rich or porous lump | crush and pan, repeat |
| Stated yield disagrees with log | different definitions | recompute both ways |

## 15. Maintenance
Re-weigh the balance against a known reference mass (A07) before each session; keep samples dry and labelled; keep the log with the samples.

## 16. Resource use
Charcoal and wood dominate: for a 20 % yield, 5 kg of bloom needs about 250 kg of air-dry wood (Table 4, assumed 5:1). Ore collection and crushing are labour, not materials. Plan wood supply before opening a mine or pit (A09 Ch1). Tests use grams of ore.

## 17. Environmental limits
Roasting and smelting give off carbon monoxide and smoke; all work is outdoors, upwind of people, away from dry vegetation and roofs. Cold or wet ore can crack when heated rapidly; dry it first. Rain and flooding affect pits and ore stacks (C09 Ch1 for water).

## 18. Risks and precautions
Carbon monoxide: no fires in closed rooms, never sleep near a smouldering charcoal pile. Burns: tongs, leather gloves, long sleeves. Eye injury from hammered rock: eye protection. Dust from crushing: work outdoors, wet the sample, cover nose and mouth with a damp cloth (silica dust; this is a precaution, not a protection standard). Mines and pits collapse and can hold bad air: A09 Ch1 Part 8; never enter alone. Specialist review is needed for mine entry and for any smelt design. Cuts from sharp fragments: sort residues with gloves.

## Earlier draft's notes, kept for reference (the plan in PLAN.md governs)
Tool-making path for everything here is within the chapter (balance A07, hammer and anvil of stone A04 Ch1, pot CERAMICS-001); no step requires a purchased part. Planned D01 chapters (proposed, not approved): furnace geometry and blowing air budget; slag chemistry and fluxes; bloom consolidation and refining (cf. A04); charcoal burning scale-up; ore prospecting and sampling plan; mining and shoring; crushing, washing and concentration; copper, tin, lead and zinc; steel and cast iron; salvage of scrap metals and recycling; mineral fuels and building minerals (limestone, gypsum, clays).

## 20. Sources and verification status
- Kiel University Materials Science, Iron and Steel Society pages, https://www.tf.uni-kiel.de/matwis/amat/iss/kap_a/advanced/aa_2_1.html (read via fetch summary 2026-12-04): Fe contents of minerals; magnetite 72.36, hematite 69.94, siderite 48.2, pyrite 46.5 agree with computation; goethite 62.58 disagrees with 62.85; limonite 52 vs 52.26.
- Wareham Forge, Iron smelt experiment overview, https://warehamforge.ca/ironsmelting/smelt/smelt11.html (read via fetch summary 2026-12-04): table in section 10, not independently confirmed.
- FAO charcoal ratios and Stepanov et al. 2022 via METALLURGY-003 (not re-read this run).
- Atomic masses are standard values entered from memory (IUPAC abridged values); not re-checked against IUPAC this run.
- Unverified: charcoal fixed-carbon 80 %, textbook SG and streak values, roast procedure temperature, fayalite as model slag, lime-flux effect, magnetised needle, dust precautions.
Verification level: draft; calculation-checked once by author script plus hand checks (Fe fractions, 18.015/177.702 = 10.14 %, 44.009/115.853 = 37.99 %, 1.859 × 4.8 = 8.92, 3 × 12.011/111.69 = 0.3226). No second-person re-run, no specialist or practical test.

## Section finder (quick reference)
| Section | Topic |
|---|---|
| 1 | Purpose |
| 2 | Principles |
| 3 | Prerequisites |
| 4 | Materials |
| 5 | Tools and how to make them |
| 6 | Substitutions |
| 7 | Iron minerals and what a sample can be |
| 8 | Steps (resource-constrained route) |
| 9 | Drawings |
| 10 | Measurements and published run data |
| 11 | Formulas |
| 12 | Inspection and tests (Form D01-1, paper) |
| 13 | Failure modes |
| 14 | Troubleshooting |
| 15 | Maintenance |
| 16 | Resource use |
| 17 | Environmental limits |
| 18 | Risks and precautions |
| 20 | Sources and verification status |

## Figure list for this chapter
1. Free iron against silica (exists: figures/D01-F01-free-iron-vs-silica.svg)
2. Streak plate and magnet test (to draw)
3. Roast and pan test set-up (to draw)

## T4 verification note
Folded, not rewritten: the arithmetic and sources are those of the original draft. `review/calc/D01_ore_bloomery_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly. No new web lookups were made for this chapter. No specialist has reviewed it. Items the draft marks UNVERIFIED or ASSUMED stay so.
