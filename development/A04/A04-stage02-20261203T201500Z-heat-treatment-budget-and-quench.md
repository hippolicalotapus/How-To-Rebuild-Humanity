# A04 — Heat treating a small tool: fuel budget, quench-bath sizing and tempering control

Additive draft, UTC 2026-12-03. Proposed placement: quantitative companion to original Vol04 Ch2 Part 4 (§4.2 to §4.4, §4.8, §4.7). Originals untouched. Draft: source-supported inputs, calculation-checked arithmetic (review/calc/a04_heat_treat_checks.py), no forging, quenching or tempering test has been performed. Scope: hand tools (chisel, scraper, plane iron, hoe edge). Not for pressure, lifting, rigging, vehicle or load-bearing parts.

Cross-references: Vol04 Ch1 §8 (sharpening), §7 (handles); Vol04 Ch2 Part 1.4 (charcoal budget), Part 2 (forge), Part 4; development/METALLURGY-002 (process records), development/METALLURGY-004-CHARCOAL; development/core A04 measurement chapters (marked ruler, volume measures).

## 1. Purpose
Part 4 tells the smith what to do (heat to non-magnetic, quench, temper to a colour) but not how much fuel, how big a quench container, how many tools one oil bath can take, or how far to trust a temper colour. This chapter gives those numbers with worked examples so a workshop can plan a hardening day and know what each assumption costs when wrong.

## 2. Principles
1. Heat needed Q (kJ) = mass (kg) × specific heat (kJ/kg·K) × temperature rise (K). Carbon steel cp = 0.49 kJ/kg·K (EngineeringToolbox, 2026-12-03). Real steel cp rises with temperature and the structure change absorbs heat, so treat Q as a lower bound.
2. Fuel needed = Q ÷ (fuel energy × forge efficiency). Hand forges lose most heat to the air and walls; efficiency is unmeasured here (assumed 5–10 %, UNVERIFIED).
3. A quench bath warms by (mass × cp × temperature drop of steel) ÷ (oil mass × cp of oil). A warm bath quenches differently and approaches its flash point; the bath must be sized, not guessed.
4. Colour of a tempering oxide film depends on temperature and on time held; it is a guide, never a thermometer. Calibrate on a sacrificial piece of the same steel (§8).
5. Harden only where hardness is needed (edge); leave the body soft and tough.

## 3. Prerequisites
Reader can weigh or estimate mass (volume × density), read a thermometer or follow the marked-stick methods of the A04 measurement chapters, and has read Vol04 Ch2 Part 0 (safety), Part 2.5 (fire) and Part 4.1 (spark test). Steel has been identified as hardenable by spark test and a sacrificial quench-and-break (Vol04 §4.1).

## 4. Materials (standard condition)
Hardenable steel blank (leaf spring or file); charcoal, dry; quench oil per Vol04 §4.4; deep narrow metal quench vessel with close-fitting metal lid; dry sand or earth within arm's reach; magnet; bright-polished test strip; sacrificial offcuts of the same steel (at least three); notebook or the log in §14; long tongs; leather gloves; eye protection; long sleeves, natural-fibre clothing.
- Resource-constrained: tallow or rendered fat; salvaged steel can as vessel with a hammered-on lid; magnet salvaged from a loudspeaker, motor or latch; a charcoal-bed hot plate of scrap steel for tempering.
- Emergency: no thermometer, no magnet — use the shade test and sacrificial-piece method (§8, §10); accept a higher failure rate.
- Last resort: if no safe oil and vessel exist, do not harden the tool; use it soft, sharpen often (Vol04 Ch1 §8) and keep the steel for later.

## 5. Tools and how to make them
- **Quench vessel.** Inner depth at least 3–4× the length of the portion to be dipped (Vol04 §4.4); width only wide enough to move the part. Make from a salvaged tin or steel pipe: fold or rivet a seam, no soldered joints (solder melts) and no water-filled history. Lid cut from sheet, overlap 10 mm, hinge optional. Dry the vessel by gentle fire before first oil.
- **Oil level marks.** Scratch a line at the 1:1 volume (§7) using a measured jug (A04 volume measures chapter).
- **Tempering plate.** A 6–10 mm steel offcut laid on coals; heat flows from the thick end to the edge.
- **Test strip.** A filed bright stripe 5 mm wide on the flat; also keep a polished sacrificial coupon.
- **Magnet check.** A magnet that is firmly known to stick to cold steel; tie it to a stick so the hand stays back.

## 6. Substitution rule
No step may end at "buy a quench oil, thermometer or hardness tester". Oil: rendered fat or vegetable oil (Vol04 §4.4). Thermometer: replaced by magnet, colour, and the sacrificial-piece protocol. Hardness tester: file test and break test (Vol04 §4.1, §4.3 step 5). Hot plate: scrap plate on a bed of coals.

## 7. Calculations with worked examples
Blank: 25 mm × 7 mm × 200 mm leaf-spring blank (Vol04 §4.8 shape). Density 7.85 g/cm³ (assumed, standard for steel).

**7.1 Mass.** Volume = 2.5 × 0.7 × 20 = 35.0 cm³. Mass = 35.0 × 7.85 ÷ 1000 = 0.275 kg.

**7.2 Heat to harden.** Whole blank, 20 → 800 °C: Q = 0.27475 × 0.49 × 780 = **105 kJ**. Only the front 4 cm (2.5 × 0.7 × 4 = 7.0 cm³, 0.055 kg): Q = **21 kJ**. Heating just the working end is five times cheaper in heat and warps less.

**7.3 Fuel.** Fuel mass = Q ÷ (charcoal energy × efficiency). Charcoal energy is not verified in this run (FAO page consulted gives air-dry wood at 15.5 MJ/kg gross, not charcoal); table uses 25, 29 and 32 MJ/kg as UNVERIFIED planning values.

| Charcoal MJ/kg | Eff. 5 %: whole blank (g) | Eff. 10 %: whole blank (g) |
|---|---|---|
| 25 | 84 | 42 |
| 29 | 72 | 36 |
| 32 | 66 | 33 |

Worked: 105.0 kJ = 0.105 MJ; 0.105 ÷ (0.05 × 29) = 0.0724 kg = 72 g. Only the heat to bring the blank up is counted; a forge fire must also be kept hot between heats, so the real consumption is a multiple of this. Record real charcoal weighed before and after (§14) and replace the assumption with your measured value.

**7.4 Quench volume.** Rule used in industry (Thermal Processing, "Revisiting the 1:1 Rule"): one gallon of oil per pound of parts, about 8.3 L per kg. It is a conservative tank guideline giving about a 38 °C bath rise, not a metallurgical requirement. For the 0.275 kg blank: 0.27475 × 8.345 = **2.3 L**. Note: that source's temperature rise is reproduced by its own specific heats (0.17 cal/g·°C steel, 0.45 oil, 8.3 lb/gal) with a 835 °C drop; my sensible-heat estimate using cp 0.49 kJ/kg·K, a 730 K drop and oil density 0.90 kg/L (assumed) gives 25 °C at 1:1. The source figure is the larger, so plan with it.

**7.5 How many tools before the bath is too warm.** Per quench, rise = m·cp·ΔT_steel ÷ (oil kg × 1.884 kJ/kg·K), ΔT_steel = 730 K (800 → 70 °C).

| Oil (L) | Bath rise per quench of 55 g edge (°C) | Quenches to a 20 °C rise |
|---|---|---|
| 1 | 11.6 | 1.7 |
| 2 | 5.8 | 3.4 |
| 3 | 3.9 | 5.2 |
| 5 | 2.3 | 8.6 |

Worked (2 L): 0.05495 × 490 × 730 = 19,656 J; oil 2 × 0.90 = 1.8 kg × 1883 J/kg·K = 3,389 J/K; rise = 5.8 K. Rule for the log: start at 50 °C, stop and let the bath cool when it has risen 20 K (70 °C, the top of Vol04 §4.4's range). Industrial guidance (same source) keeps the bath at least 28 °C below the oil's flash point; **the flash points of canola, sunflower and rendered fat were not verified in this run** — until measured by a specialist, treat the 70 °C ceiling as untested and keep the lid in hand.

**7.6 Heat to temper.** Bringing the 55 g edge region from 20 to 260 °C needs 0.05495 × 0.49 × 240 = 6.5 kJ; a hot-plate method heats slowly enough that the colour can be watched.

## 8. Tempering: what the colour can and cannot say
Temperatures (EngineeringToolbox tempering list for carbon steel, consulted 2026-12-03; colour column blank on the page consulted, so the colour-to-temperature map below is UNVERIFIED and taken from the original Vol04 §4.2): 216 °C knives, hammers; 221 °C edge tools; 227 °C lathe tools, scrapers; 232–238 °C twist drills, dies, punches; 249 °C twist drills, large taps; 260 °C axes, wood chisels; 271 °C taps up to 1/4 in; 282 °C cold chisels, centre punches; 293 °C screwdrivers, springs; 316 °C scrapers, spokeshaves.

**Discrepancies between sources, kept open** (logged C-A04-HT-1, -2): original Vol04 §4.1 table gives a cold chisel "straw edge" (about 230–240 °C in §4.2) whereas the list consulted gives 282 °C for cold chisels; original gives knives brown to purple (about 250–280 °C) whereas the list gives 216 °C for knives and hammers. Uses vary by steel, so no change is approved. A Cambridge Materials Science page (consulted 2026-12-03) states oxide colours arise from film thickness of about 200 nm and shows colours as sensitive to temperature in the 300–400 °C range tested for 3 h; it gives no tempering table and does not discuss time dependence, so the effect of a short versus long hold is unquantified here.

**Calibration protocol (resource-constrained, proposed, untested).**
1. Make three offcuts of the same steel, harden each identically.
2. Temper one to each of straw, brown, purple.
3. Test each by the same tests: file skate, chip test on end grain of the intended wood, a light bend in a vice.
4. Pick the lowest colour that does not chip in use; mark the colour in the log against the steel's origin. Repeat for each new scrap source.

## 9. Standard, resource-constrained, emergency, last-resort conditions
| Condition | Measurement | Quench | Temper control |
|---|---|---|---|
| Standard | Magnet, measured oil level, thermometer for bath | Warm oil, lid, 1:1 volume | Calibrated colour, record |
| Resource-constrained | Magnet, scratched level mark, hand-hot oil (§4.4) | Oil per §7.4 as far as vessel allows, fewer tools per session | Sacrificial-piece protocol |
| Emergency | Shade colour only | Largest oil volume available, one tool per bath cooling | Temper at brown, accept chipping, re-temper |
| Last resort | None | Do not quench in water or unknown oil; do not harden | Use soft; sharpen often |

## 10. Steps (hardening day, extends Vol04 §4.3)
1. Weigh or compute blank mass (§7.1); calculate the oil volume (§7.4) and fuel on hand (§7.3, double it).
2. Fill vessel to the 1:1 mark with dry oil; check there is no water; warm to hand-hot by a jar in warm water, never over a flame.
3. Lay out sand, lid, tongs, magnet on a stick, bright strip and sacrificial offcuts.
4. Heat the working end evenly; test with the magnet; do not exceed cherry red.
5. Quench vertically, edge first, gentle movement; hold until bubbling stops.
6. File test; temper the same day to the colour chosen from the calibration.
7. Log bath temperature and oil level; let the bath cool before the next tool.

## 11. Inspection and tests
Visual: no cracks (rub with the bright strip; dye of soot and oil). File skates at the edge; body still filed. Chip test on end grain only after temper. Reject any tool with a crack visible under a hand lens or by tap ring that is dull rather than clear.

## 12. Failure modes and troubleshooting
Use Vol04 §4.7. Additions: bath smoking at start = water or low-flash oil (stop, lid on); bath rises beyond limit (§7.5) = too small or too many parts; wide colour range along strip = uneven plate heat; chipping tempered at the calibrated colour = steel carbon higher than assumed or quench too hot.

## 13. Maintenance, resource use, environmental limits
Strain oil through cloth, store in sealed jar in a cold shed; oil darkens and thickens with age and heating; replace when smoking early. Charcoal: weigh and log. Alberta winter: bring oil to hand-hot before use; cold oil is thick and cold steel vessel chills the part; keep forge out of wind; never work in an unventilated space (carbon monoxide — Vol04 Ch2 Part 0).

## 14. Printable hardening log
| Date | Steel source / spark | Blank mass kg | Oil L | Bath start/end °C | Quench heat (magnet) | Temper colour | File test | Chip test | Charcoal g | Notes |
|---|---|---|---|---|---|---|---|---|---|---|

## 15. Risks
Burns, fire from oil, flying scale, carbon monoxide, cut hazard when filing sharp edges, cracked tool fragments. Oil fires: lid or dry sand, never water (Vol04 §4.4). Specialist review required before any use beyond hand tools.

## 16. Illustrations
Figure A04-F02 (quench vessel, oil-level mark, bath-rise table) and Figure A04-F03 (tempering plate, schematic heat gradient and colour bands) drawn 2026-12-03 (X2), monochrome SVG, draft: development/illustrations/A04/A04-F02-quench-vessel-and-bath-rise-20261203T224142Z.svg and A04-F03-tempering-plate-heat-gradient-20261203T224142Z.svg.

## 17. Sources and verification status
Consulted 2026-12-03: EngineeringToolbox specific heat of metals (carbon steel 0.49 kJ/kg·K) and tempering table; Thermal Processing, "Revisiting the 1:1 Rule for oil quenchants"; FAO T0269E energy values (air-dry wood only); Cambridge Univ. Materials Science, "Oxide on steel and tempering colours". Searches for charcoal heating value, oil flash points and the Curie/non-magnetic temperature could not be completed (page fetches were denied during this unattended run): those inputs are UNVERIFIED. Calculation-checked by script (all assertions pass; three initial expected values were corrected after hand recomputation). Not field-tested, not specialist-reviewed, not print-proofed.
