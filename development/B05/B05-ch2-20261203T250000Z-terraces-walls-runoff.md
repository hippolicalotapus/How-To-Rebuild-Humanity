# B05 Ch2 — Terraces, dry-stone walls and runoff control on dry slopes

Additive draft, UTC 2026-12-03. Volume B05 (Mediterranean climates). Status: DRAFT, calculation-checked once by the author (review/calc/B05_terrace_calc.py, output in review/calc/B05_terrace_calc.out.txt); terrace formula read from a secondary source; wall statics are textbook mechanics with ASSUMED soil and stone properties. No field test, no engineer review, no print proof. Not a substitute for local engineering judgement on any wall that could fall on a person, a building or a road.
Cross-references: B05 Ch1 (cistern overflow and roof drainage must not be sent onto a terrace wall; s9 here); A04 (measurement and layout, squared-paper drawing); A06 (foundations, retaining and water continuity); A01 (stored water hygiene, not needed here); B05 Ch3+ (crops, orchards, irrigation: not yet written).

## 1. Purpose
Winter-wet, summer-dry climates deliver most of their rain in a few strong autumn and winter storms onto slopes that have been dried and loosened by summer. This chapter lets a reader with a cord, a home-made level and stones (a) measure a slope, (b) lay out level benches across it, (c) decide how wide and how high each bench can be, (d) size the stone riser so it is unlikely to slide or overturn, and (e) size a diversion ditch so a storm does not undercut the work.

## 2. Principles
1. A terrace turns one long slope into short level steps. Water that soaks into a level bench is held for the crop; water that runs off is caught by a ditch and moved safely.
2. For level benches the steepness of the land fixes the geometry: wider benches mean taller risers, and taller risers cost far more stone and labour. Prefer narrow benches on steep ground.
3. A retaining wall holds back soil by weight and friction. The dangerous load is not the dry soil; it is water. Soil saturated behind the wall roughly doubles the push (s7.5). Drainage is part of the wall, not an extra.
4. Water needs a planned exit. A terrace with no spillway fails at the lowest point of its edge in the first big storm.
5. Slope is measured as rise ÷ run. In % it is 100 × rise/run; 100% = 45 degrees.

## 3. Prerequisites
Measuring and cord work (A04), squared-paper drawing, arithmetic (all formulas below have hand examples). Understanding of foundations and soil bearing (A06). Local knowledge of where storm water already runs.

## 4. Materials and conditions
- **Standard**: local fieldstone or quarried stone, a mixed gravel/stone drain fill, clean subsoil for fill, topsoil stockpiled separately, hand tools or draft-animal plough.
- **Resource-constrained**: stone gathered from the field itself (clearing it also yields wall material); sods, brush fascines or woven stakes where stone is scarce on gentle slopes; earthen risers planted with deep-rooted grass or shrubs.
- **Emergency**: contour furrows and earth ridges only (a level ditch and bank along each contour line, s9 steps 1–4), no stone walls, on slopes to about 10 percent. Quick, cheap, partly effective; it does not stop gullies.
- **Last resort**: plant strips of dense vegetation along the contour and leave the slope uncultivated; accept soil loss. No hillside wall should be built by an untrained crew on steep ground or beside a building under emergency pressure.

## 5. Tools and how to make them
- **A-frame level.** Two legs and a crossbar of straight wood, legs about 2.0 m long and feet 2.0 m apart (use any span; 2.0 m makes the arithmetic round). Hang a plumb line (stone on a cord) from the apex. Calibrate: stand on firm ground, mark where the cord crosses the crossbar; swap the legs end for end on the same two foot marks, mark again; the midpoint of the two marks is the true level mark. Substitution: a water-filled clear tube or a bowl of still water with a sighting stick gives level when no plumb line is accurate.
- **Reading slope with the A-frame.** Place one foot on the ground and raise the other on a stack of flat stones until the cord sits on the level mark; the stack height h over the foot span L gives slope = 100 × h/L %. For L = 2.0 m: h = 5 cm → 2.5%; 10 cm → 5%; 20 cm → 10%; 30 cm → 15%; 40 cm → 20% (script).
- **Contour staking.** Walk the A-frame across the slope, feet one pace apart and level, driving a stake at each foot; the line of stakes is a contour. Check by running the A-frame the other way.
- **Hand level / water level, cord, pegs, mallet, crowbar, shovel, wheelbarrow or basket, stone hammer.** Stone hammer and crowbar may be fashioned following the toolmaking path in the A-series; no step here requires a bought tool.

## 6. Substitution rule
No step ends at "buy" anything. If no stone: earth riser planted with grass (U = 0.75 in the table); if no cord: twisted bark or grass fibre, keeping lengths checked against a rod; if no plumb level: water level.

## 7. Calculations with worked examples
Units: S in % (rise/run × 100); Wb bench width in m; U riser horizontal:vertical ratio (stone 0.5, hand-built earth 0.75, machine 1.0, per the cited source); VI vertical interval in m.

**7.1 Vertical interval (and riser height for level benches).**
VI = S × Wb / (100 − S × U).
Worked example (source's own): 4 m bench, U = 1, slope 15 degrees = 26.8%: VI = 26.8 × 4 / (100 − 26.8 × 1) = 107.2 / 73.2 = 1.46 m. The script reproduces 1.46 m.
Worked example (stone): S = 25%, Wb = 3 m, U = 0.5: VI = 75 / (100 − 12.5) = 75 / 87.5 = **0.857 m**.
Check by derivation (independent of the source): for a level bench the riser height RH equals the drop between benches, and the horizontal distance between bench centres is D = Wb + U × RH. On a slope s = S/100 the drop over D is s × D, so RH = s × (Wb + U × RH), which gives RH = s × Wb / (1 − s × U) = the formula above. The script confirms the residual is zero for three test cases. Usable fraction of the slope = Wb / D.

**Table 1 — VI (m) and usable fraction, by slope S (script output)**
| U | Wb (m) | S = 10% | 15% | 20% | 25% | 30% | 40% |
|---|---|---|---|---|---|---|---|
| 0.5 | 2 | 0.21 / 95% | 0.32 / 92% | 0.44 / 90% | 0.57 / 88% | 0.71 / 85% | 1.00 / 80% |
| 0.5 | 3 | 0.32 / 95% | 0.49 / 92% | 0.67 / 90% | 0.86 / 88% | 1.06 / 85% | 1.50 / 80% |
| 0.5 | 4 | 0.42 / 95% | 0.65 / 92% | 0.89 / 90% | 1.14 / 88% | 1.41 / 85% | 2.00 / 80% |
| 0.75 | 2 | 0.22 / 92% | 0.34 / 89% | 0.47 / 85% | 0.62 / 81% | 0.77 / 78% | 1.14 / 70% |
| 0.75 | 3 | 0.32 / 92% | 0.51 / 89% | 0.71 / 85% | 0.92 / 81% | 1.16 / 78% | 1.71 / 70% |
| 0.75 | 4 | 0.43 / 92% | 0.68 / 89% | 0.94 / 85% | 1.23 / 81% | 1.55 / 78% | 2.29 / 70% |
Reading: a 3 m stone bench on 25% ground needs a wall about 0.86 m high. Above roughly 1.5 m riser height, narrow the bench instead (hand-built range in the cited source: slopes 7 to 25 degrees, that is 12.3% to 46.6%).

**7.2 Cut and fill.** For the source's simple balanced bench the cut cross-section is C = Wb × VI / 8 (m² per metre of bench). For a vertical riser (U = 0) the exact value is s × Wb² / 8; for S = 25%, Wb = 3 this is 0.28125 m², equal to Wb × VI / 8 (script). For U > 0 the source formula is used as given; its exactness for sloped risers was not independently derived here (unverified), so treat results as ±20% and allow extra stone and fill. Volume = C × length. Example: S = 25%, Wb = 3, U = 0.5: VI = 0.857, C = 3 × 0.857 / 8 = 0.321 m² per m, 3.21 m³ per 10 m of bench. Table (U = 0.5): S 15%, Wb 2: 0.081 m²/m (0.81 m³ per 10 m); S 15%, Wb 3: 0.182 (1.82); S 25%, Wb 2: 0.143 (1.43); S 35%, Wb 3: 0.477 (4.77). Cut soil swells when loosened; compaction behind the wall reduces the volume again; no swell factor is given because none was verified.

**7.3 Slope reading.** slope % = 100 × h / L (s5).

**7.4 Wall statics (rectangular section, per metre length).** Assumed (not measured): backfill friction angle 30°, soil unit weight γs = 17 kN/m³, dry-stone wall unit weight γw = 20 kN/m³ (allowing for voids), base friction μ = 0.5, level dry backfill, no surcharge, no water. Rankine active coefficient Ka = tan²(45° − φ/2) = 0.3333. Push P = ½ Ka γs H² acting H/3 above the base.
- Sliding: FS = μ γw t H / P. Overturning about the toe: FS = γw t H (t/2) / (P H/3) = 3 γw t² / (Ka γs H²).
- Worked example, H = 1.0 m, t = 0.43 m: P = 0.5 × 0.3333 × 17 × 1 = 2.83 kN/m. Sliding FS = 0.5 × 20 × 0.43 × 1 / 2.83 = 1.52. Overturning FS = 3 × 20 × 0.1849 / (0.3333 × 17) = 1.96 (script).
- Result: for FS = 1.5, sliding governs at t/H = 0.425, overturning needs t/H = 0.376. **Table 2** (script, dry, FS 1.5): H 0.5 m → t 0.21 m; 1.0 m → 0.42; 1.5 m → 0.64; 2.0 m → 0.85.
- These are mean thicknesses for a plain section; a battered wall with a wider base and through-stones can use the same weight more efficiently. The method is textbook statics; the values are not tested on real dry-stone, which is a flexible, void-rich structure. It ignores bearing failure of the ground under the wall, global slope failure, and earthquakes.

**7.5 Water behind the wall.** If the fill saturates to the top, replace Ka γs with Ka γ′ + γwater, using submerged unit weight γ′ = 20 − 9.81 = 10.19 kN/m³ (saturated unit weight 20 kN/m³ assumed) and water 9.81 kN/m³: P = ½ H² (0.3333 × 10.19 + 9.81) = 6.60 H². For H = 1 m: 6.60 kN/m against 2.83 dry, a factor 2.33 (script). Required t for FS 1.5 against sliding rises from 0.42 to 0.99 m; at H = 1.5 m from 0.64 to 1.49 m. A wall sized for dry conditions fails in a wet autumn if its drain blocks. Hence the back-drain (F02, part 5) and the weep gaps are not optional.

**7.6 Runoff reaching the ditch (rational method).** Q = C × i × A / 360, with Q in m³/s, i in mm/h, A in hectares. Check of the constant: 1 mm/h over 1 ha = 10 m³ per hour = 0.002778 m³/s = 1/360 (script).
Worked example (assumed values): C = 0.5 (assumed for cultivated slope; unverified), i = 50 mm/h (assumed illustrative storm intensity, NOT a local design value), A = 0.5 ha: Q = 0.5 × 50 × 0.5 / 360 = 0.0347 m³/s = 34.7 L/s. Get i from your own gauge (Ch1, s5) over short storms, using the highest rate observed in the worst storms on record, and be generous.

**7.7 Diversion ditch size (Manning).** Q = (1/n) × A × R^(2/3) × S^(1/2), A flow area (m²), R = A/P hydraulic radius (m), S ditch fall (m/m), n roughness (0.03 assumed for plain earth; unverified). Trapezoid: bottom b = 0.3 m, side slope 1:1: A = (b + y) y, wetted perimeter P = b + 2 y √2.
Worked example: y = 0.20 m, S = 1%: A = 0.5 × 0.2 = 0.100 m²; P = 0.3 + 0.4 × 1.4142 = 0.8657 m; R = 0.1155 m; Q = (1/0.03) × 0.1 × 0.1155^(2/3) × 0.1 = 79.1 L/s (script). Depth needed for the 34.7 L/s of s7.6: 0.128 m at S = 1%, 0.155 m at 0.5%, 0.105 m at 2% (script). Add freeboard (about the same again) so a bigger storm does not top the bank (assumed practice). Flow speed rises with fall; steep ditches scour, so keep fall low and step down with stone-lined drops.

## 8. Limits of the method
The VI formula assumes a uniform slope, level benches and a single representative slope; real hillsides vary, so stake each terrace from the contour, not from the formula alone. Wall statics assume homogeneous soil; shallow bedrock, clay, springs, old landslides and roots change everything. Rational-method runoff is a rough peak flow for small catchments; it assumes the storm lasts long enough for the whole catchment to contribute. Rainfall intensities in this chapter are illustrative; local data must replace them.

## 9. Steps (standard)
1. Walk the slope after a storm; note where water runs, springs, seeps, gullies and old walls. Mark them on a squared-paper sketch (A04).
2. Measure the slope in several places (s5) and pick a representative S; reject sites steeper than about 46% (25 degrees) for hand-built benches (cited limit) and anywhere with active slides, springs or cracks above.
3. Choose Wb (narrow on steep ground), U, and compute VI (Table 1). Compute the number of terraces: number ≈ slope height ÷ VI.
4. Mark the top contour first, then the others at horizontal spacing D = Wb + U × VI, staking each with the A-frame. Keep the terraces nearly level; allow a gentle fall of about 0.5 to 1% along each bench toward the spillway if the bench must carry water (fall assumed; unverified).
5. Dig the diversion ditch above the top terrace along the contour (s7.7), leaving it on firm ground with a stone-lined outlet to a natural watercourse or a prepared stable drop.
6. Strip and stockpile topsoil; cut the upslope half of each bench, place the cut as fill downslope behind the planned wall line.
7. Build the wall from the lowest terrace upward: dig a foundation trench about one quarter of the wall height or at least 200 mm into firm ground (assumed practice; unverified), lay the largest stones as a base course, lay stones in courses with level beds, overlap joints (no continuous vertical joint), batter inward, and use long tie-through stones across the wall every metre or so (assumed practice).
8. Place a drainage layer of coarse stone at least 200–300 mm thick behind the wall (assumed) with weep gaps or a pipe of stone at the foot.
9. Fill in thin layers and tamp; re-spread topsoil on the bench.
10. Cap the wall with flat stones; plant the bench edge with deep-rooted perennials.
11. Provide a stone-lined spillway at the end of each bench (width about 0.5 m, assumed) and never let a bench drain onto the wall.
12. After the first storm, walk the work, note and repair bulges, washouts and blocked drains.

## 10. Steps under resource-constrained, emergency and last-resort conditions
- **Resource-constrained**: build one terrace at a time starting at the top; use earth risers (U = 0.75) and plant them; use fewer, narrower benches; use brush or woven stake barriers across gullies.
- **Emergency**: contour furrows and banks only (s4), no wall higher than about 0.5 m (Table 2: dry thickness 0.21 m at H = 0.5, but wet case needs 0.50 m). Stop work if the slope cracks or water seeps from the slope face.
- **Last resort**: vegetative strips; accept loss of soil; keep people and animals away from the toe of any wall or unstable bank.

## 11. Drawings
B05-F02 (development/illustrations/B05/B05-F02-terrace-section.svg): schematic section of a level bench with a dry-stone riser, labelled (1)–(5), with the VI formula and worked values. Not to scale; drawn once and viewed once at screen size; hatching and dots chosen for monochrome printing; print proof pending. Needed and not yet drawn: B05-F03 A-frame level with calibration marks; B05-F04 contour layout plan; B05-F05 ditch and spillway details; B05-F06 wall stone-laying diagram.

## 12. Measurements
Slope (%, A-frame ±1% depends on cord and calibration, assumed); wall height (cm); batter (mm per 100 mm height); bench level (mm per 3 m, target within ±20 mm along the bench, assumed); storm gauge (mm/h) from Ch1 s5; ditch depth (cm). Log form: date | storm mm | duration h | wall bulge mm | ditch depth cm | drainage working (Y/N).

## 13. Inspection and tests
Level check of each bench with the A-frame before filling. Plumb or batter check of each wall course with a cord and plumb stone. Water test: pour a measured bucket along the bench and see whether it spreads evenly or pools; drain test: pour water behind the wall and see it exit at the weep gaps within minutes (qualitative). Bulge check after storms: tie a cord along the wall face and measure the gap at several points. No pass/fail numbers here are validated by test.

## 14. Failure modes
Sliding or overturning of the wall (saturation); undermining at the toe; blocked drains; overtopped diversion ditch; gully started at a bench end; piping (water carrying soil through the wall); roots opening joints; stone settling as the fill dries and shrinks; slope slide that takes the whole terrace; animals breaking down the cap.

## 15. Troubleshooting
| Symptom | Likely cause | First action |
|---|---|---|
| Wall face bulging | saturated fill, blocked drain | unload fill behind it, clear drain, rebuild the bulged section |
| Water ponding on a bench | bench not level or no outlet | restake from the contour; cut a shallow fall to the spillway |
| Gully at bench end | uncontrolled outflow | line the spillway with stones, step the drop |
| Soil washing out through the wall | no filter behind the drain | place a graded layer (fine to coarse), or sods, behind the stones |
| Ditch overflows | undersized for storm, lost fall, silt | re-measure Q (s7.6), clean, deepen |

## 16. Maintenance
Before autumn rains: clear ditches, spillways and weep gaps, re-lay fallen cap stones, check batter and bulge. After each major storm: walk the system. Yearly: patch the wall, re-plant the edge, re-level benches. Log each visit.

## 17. Resource use
Labour is dominant: stone gathering, wall building and moving fill. Stone supplied by clearing the field itself. No fuel. A single hand-built wall of 10 m length and 0.86 m high contains of the order of 10 × 0.86 × 0.37 ≈ 3.2 m³ of stone (thickness 0.425 × 0.86 = 0.37 m from s7.4; mass about 6.4 t at an assumed 2 t/m³; not weighed). Water use is zero apart from tamping.

## 18. Environmental limits
Valid for winter-wet, summer-dry slopes with firm, drained soil. Not for permafrost or deep frost (see B01, B03), karst sinkhole terrain, active landslide, seismic zones without engineer advice, or soils that liquefy. Heavy storm flows can exceed any numbers here; coastal and island variants (B10) not yet developed here. Autumn flash flood risk will be addressed in a later B05 chapter.

## 19. Risks
Collapse of a wall or bank on workers: never work below an overhanging cut or at the toe of a wall under construction; shore trenches; keep spoil back from edges. Rockfall and crushed hands/feet when moving stone: use rollers, planks and levers; lift with a team; wear sturdy footwear. Falls on slopes. Heat illness in summer work; schedule the work for cooler months (a later B05 chapter). Do not build a wall above a house, a road, a well or a gathering place without an engineering review: failure is sudden. This chapter does not validate any wall for safety of people.

## 20. Sources and verification status
- S3: Purdue/ISCO12 conference paper "Bench Terrace Design Made Simple" (https://topsoil.nserl.purdue.edu/isco/isco12/VolumeIV/BenchTerraceDesignMadeSimple.pdf), search excerpt read 2026-12-03: VI formula, U values (1, 0.75, 0.5), the 4 m, 15 degree example, the slope ranges, the cut C = Wb × VI / 8, cited to FAO (1977, 1988, 1989), Low & Paulet (1967), Sheng (1981, 1986, 2000), Chinese SWCS (1987). Level: secondary, via a search excerpt not a full read; author's own derivation agrees (s7.1).
- S4: FAO terrace pages (https://www.fao.org/4/ad083e/ad083e07.htm) listed in the same search; not read in full. Not relied upon for any figure.
- Dry-stone batter 1:6 to 1:10 appeared only in a social-media answer page; treated as assumed practice, unverified, not relied on for any calculation.
- Statics: textbook Rankine active earth pressure and wedge sliding/overturning; formulas are standard but the author did not cite a page. Soil friction angle, unit weights, μ, FS = 1.5 and all construction rules of thumb are ASSUMED and flagged in text.
- Calculation: review/calc/B05_terrace_calc.py, author run only; no independent re-run. Verification level: draft, calculation-checked once. Not field-tested, not specialist-reviewed.
- Not covered: slope stability beyond wall level, earthquake design, mortared and gabion walls, spring management, gully repair, soil-loss prediction, crop selection (later B05), irrigation, grazing.
