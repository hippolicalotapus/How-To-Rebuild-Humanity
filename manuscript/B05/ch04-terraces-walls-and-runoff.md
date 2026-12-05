# B05 Chapter 4: Terraces, dry-stone walls and runoff control on dry slopes

Volume B05 Mediterranean. Chapter status: complete draft, written 2026-12-05 by task T2, folded from development draft D2 (`development/B05/B05-ch2-20261203T250000Z-terraces-walls-runoff.md`). Not specialist-reviewed, not field-tested, not checked by an engineer or by anyone who has repaired a terrace wall. Numbers marked `[UNVERIFIED]` were not checked against a source in this run; see section 18. Arithmetic was re-run on 2026-12-05 with `review/calc/B05_terrace_calc.py` (output matched the draft and `review/calc/B05_terrace_calc.out.txt`) plus a few one-line checks shown in the text. Wall statics are textbook mechanics with assumed soil and stone properties and are not tested on real dry-stone walls.

## Purpose and when to use this chapter

Dry-summer climates deliver most of their rain in a few strong autumn and winter storms onto slopes that have been dried and loosened by summer. Use this chapter when you have a hillside you want to farm, hold or stabilise, a cord, a home-made level and a supply of stone, and you need to:

1. measure the slope;
2. lay out level benches across it;
3. decide how wide and how high each bench can be;
4. size the stone riser so that it is unlikely to slide or overturn when dry, and know what happens when it is wet;
5. build the wall, its drain and its capping;
6. size a diversion ditch and spillway so that a storm does not undercut the work;
7. repair a terrace that has partly or wholly collapsed.

Flash floods, debris flows and slopes after fire are chapter 9. Planting the benches is chapter 5. Roof and cistern water is chapter 3.

## 1. Safety warnings (read first)

1. **Never build a wall above a house, a road, a well, a path or a place where people gather without an engineering review.** A wall failure is sudden: tonnes of stone and wet soil move in seconds. The statics in this chapter cannot tell you whether your ground will hold, whether there is an old slide, a spring or a crack above you, or what an earthquake would do. If the wall could fall on a person or a building, do not build it. If you must hold a slope above people, use a wide earth bank with a low wall and move the people.
2. **Never work below an overhanging cut or at the toe of a wall under construction.** Dig the foot first, build from the lowest terrace upward, keep spoil at least one trench depth back from every edge, shore any trench deeper than a knee, and never work alone in a trench.
3. **Stay off a terrace that is bulging, cracking or weeping.** A face that bulges, water seeping from the slope face, fresh cracks across the bench above the wall, or a trickle that turns muddy are warnings that the wall is near failure. Clear people and animals from below and above it, unload the fill behind it, and do not repair until it has been dry for days.
4. **After heavy rain, do not walk or work at the toe of a wall.** The most dangerous time is the day after a storm, when the fill is saturated. Check from a distance first.
5. **The wet case is the real case.** A wall designed for dry soil faces more than twice the push when the fill behind it is saturated (section 6.5). In a dry-summer climate the first big autumn storm after months of drought is exactly the test. Do not skimp on the drain behind a wall; it is part of the wall.
6. **Stone moving injures.** Rockfall, crushed fingers and feet, and strained backs. Use rollers, planks, levers and a team; wear sturdy boots; lift with the legs; do not carry a stone you cannot see over. Never stand downhill of a stone being moved.
7. **Slopes are falls.** A fall on a bench edge or steep ground with stone in the hands can be fatal. Work with a second person, and mark and keep to a path.
8. **Heat.** Building in the hot months risks heat illness (chapter 8; A01 ch 8). Schedule the heavy work for the cool months. Water first, work second.
9. **Do not build on active slides, springs, soft clay or filled ground by hand.** An untrained crew on steep ground, or a crew building beside a building under emergency pressure, is the usual way these walls kill. If the ground or the plan is beyond your experience, ask the people who have built and kept terraces there for generations, and do what they say.
10. **Emergency limit.** In emergency conditions, no wall higher than about 0.5 m, contour furrows and earth banks instead, and stop work if the slope cracks or seeps (section 5.3).

## 2. Prerequisites and cross-references

- This volume: ch 1 (field signs of the dry-summer year, which storms and which seasons); ch 3 (cistern overflow and roof drainage must never be sent onto a terrace wall: section 9 here); ch 5 (planting the benches); ch 6 (fire and terraces as firebreaks); ch 7 (stone and lime building, for mortared walls and earthquake rules); ch 9 (flash floods, erosion and slope failure after fire); ch 12 (log forms).
- A06 library `v06` c2 (masonry and earth: foundations, retaining walls) and c5 (roads, bridges, fences: drainage and culverts); A07 ch 5 (surveying and levelling), ch 4 (units), ch 7 (structures, heat and fluids), ch 1 (fair tests). A04 library `v04` c1 (hand tools) for stone hammer and crowbar.
- A01 ch 1 (first 72 hours and group safety) for work-party rules; A01 ch 8 (heat illness).
- You need to measure and mark a line with cord, draw to scale on squared paper, and multiply and divide by hand. All formulas below have a hand example.
- Local knowledge: terraced hillsides have been built and kept in this region for centuries. Where there are existing terraces, their widths, heights, batters, drains and stone types are a record of what worked on that slope. Study them before building new ones.

## 3. Materials and conditions

| Situation | Stone and fill | Drain and water | Work method |
|---|---|---|---|
| Standard | Local fieldstone or quarried stone; mixed gravel and stone drain fill; clean subsoil for fill; topsoil stockpiled separately | Coarse stone drain layer behind the wall, weep gaps or stone pipe at the foot; stone-lined spillway | Hand tools or draft-animal plough; teams for stone |
| Resource-constrained | Stone gathered from the field itself (clearing it also yields wall material); sods, brush fascines or woven stakes where stone is scarce on gentle slopes; earthen risers planted with deep-rooted grass or shrubs | Brush or woven stake barriers across gullies; narrow benches | One terrace at a time, from the top; fewer, narrower benches |
| Emergency | Earth only: contour furrows and banks, slopes to about 10 percent | A level ditch along each contour | Quick, cheap, partly effective; it does not stop gullies |
| Last resort | None | None | Dense strips of vegetation on the contour; leave the slope uncultivated; accept soil loss |

**Substitution rule.** No step ends at "buy". If no stone: earth riser planted with grass (U = 0.75, section 6). If no cord: twisted bark or grass fibre, with lengths checked against a rod. If no plumb level: a water level. No hillside wall should be built by an untrained crew on steep ground or beside a building under emergency pressure (warning 9).

## 4. Tools and how to make them

- **A-frame level.** Two legs and a crossbar of straight wood. Legs about 2.0 m long, feet 2.0 m apart (any span works; 2.0 m makes the arithmetic round). Hang a plumb line (stone on a cord) from the apex. Calibrate: stand on firm, nearly level ground, mark where the cord crosses the crossbar; swap the legs end for end on the same two foot marks and mark again; the midpoint of the two marks is the true level mark. Substitution: a water-filled clear tube, or a bowl of still water with a sighting stick, gives level when no plumb line is accurate.
- **Reading slope with the A-frame.** Put one foot on the ground and raise the other on a stack of flat stones until the cord sits on the level mark; the stack height h over the foot span L gives slope = 100 x h / L percent. For L = 2.0 m: h = 5 cm gives 2.5 percent; 10 cm gives 5; 20 cm gives 10; 30 cm gives 15; 40 cm gives 20 percent (script). Slope in degrees converts as 100 x tan(angle): 7 degrees is 12.3 percent, 15 degrees is 26.8 percent, 25 degrees is 46.6 percent (checked).
- **Contour staking.** Walk the A-frame across the slope with feet one pace apart and level, driving a stake at each foot; the line of stakes is a contour. Check by running the A-frame the other way.
- **Stone hammer, crowbar, cord, pegs, mallet, shovel, wheelbarrow or basket.** Make or recover per A04 library `v04` c1; no step here requires a bought tool.
- **Cord and rod for bulge checks.** A long cord stretched along the wall face and a ruler for the gap.

## 5. Numbered steps

### 5.1 Standard

1. Walk the slope after a storm. Note where water runs, springs, seeps, gullies and old walls. Mark them on a squared-paper sketch (A07 ch 5).
2. Measure slope in several places (section 4) and pick a representative S. Reject sites steeper than about 46 percent (25 degrees) for hand-built benches (the cited hand-built range is 7 to 25 degrees, 12.3 to 46.6 percent) and any site with active slides, springs, tension cracks above, or old landslide scars.
3. Choose bench width Wb (narrow on steep ground) and riser ratio U, and compute VI from Table 1. The number of terraces is about slope height divided by VI.
4. Mark the top contour first, then the others at horizontal spacing D = Wb + U x VI, staking each with the A-frame. Keep each bench nearly level; allow a gentle fall of about 0.5 to 1 percent along each bench toward the spillway if the bench must carry water (fall assumed `[UNVERIFIED]`).
5. Dig the diversion ditch above the top terrace along the contour (section 6.7), on firm ground, with a stone-lined outlet to a natural watercourse or a prepared stable drop.
6. Strip and stockpile topsoil; cut the upslope half of each bench and place the cut as fill downslope behind the planned wall line.
7. Build the wall from the lowest terrace upward:
   a. dig a foundation trench about one quarter of the wall height, and at least 200 mm, into firm ground `[UNVERIFIED]`;
   b. lay the largest stones as the base course;
   c. lay stones in courses with level beds, flat faces outward, joints overlapped so there is no continuous vertical joint (one over two, two over one);
   d. batter the wall inward as it rises (batter 1:6 to 1:10 horizontal to vertical `[UNVERIFIED]`, assumed practice);
   e. lay a long tie-through stone across the wall about every metre in length and every second course `[UNVERIFIED]`;
   f. wedge gaps from behind with small stones, not with soil.
8. Place a drainage layer of coarse stone at least 200 to 300 mm thick behind the wall `[UNVERIFIED]`, with weep gaps or a stone pipe at the foot. Keep the drain clean of soil: a layer of graded finer stone, gravel or sods between drain and fill stops fines washing in.
9. Fill in thin layers and tamp; re-spread the topsoil on the bench.
10. Cap the wall with flat stones; plant the bench edge with deep-rooted perennials.
11. Provide a stone-lined spillway at the end of each bench, about 0.5 m wide `[UNVERIFIED]`, and never let a bench drain onto the wall.
12. After the first storm walk the work, note and repair bulges, washouts and blocked drains.

### 5.2 Resource-constrained

Build one terrace at a time starting at the top. Use earth risers (U = 0.75) planted with deep-rooted grass or shrubs. Use fewer and narrower benches. Use brush fascines or woven stake barriers across gullies. Take stone from the field you are clearing. Use sods behind any stone you have as a filter.

### 5.3 Emergency and last resort

- **Emergency.** Contour furrows and earth banks only: dig a level ditch along each contour line and throw the soil on the downhill side as a bank, on slopes up to about 10 percent. No wall higher than about 0.5 m. The dry-section thickness at H = 0.5 m is 0.21 m, but the wet case needs 0.50 m (Table 2), so even a half-metre wall needs a drain. Stop work if the slope cracks or water seeps from the slope face.
- **Last resort.** Plant dense strips of vegetation along the contour and leave the slope uncultivated. Accept soil loss. Keep people and animals away from the toe of any wall or unstable bank.

### 5.4 Repairing a collapsed or bulging terrace

D2 did not cover repair; the method below is assembled from the draft's own failure modes and troubleshooting table and is `[UNVERIFIED]` as practice. Where there are skilled wall-menders in the district, follow them.

1. Do not touch it until it has been dry for several days and nothing is moving. Keep people clear of the toe and of the bench above.
2. Find the cause before you rebuild: a blocked drain, a spring, a burst water pipe, a ditch that overflowed above, roots, or a bench that was never level. If you rebuild without removing the cause, it falls again.
3. Take down the bulged or fallen section from the top, working downhill from a safe stance, setting the stones aside and sorting them by size. Take down to sound work on either side; do not leave a sound section standing above a hole.
4. Unload the fill behind it. Clear the drain and the weep gaps. Dig the foundation back to firm ground.
5. Rebuild as steps 7 to 11 of section 5.1, using the old stones plus new, with the biggest at the base, a drain behind, and ties through.
6. If the failed wall was taller than about 1.5 m, rebuild it as two lower terraces; the stone and labour for a narrower pair are usually less than the wall that would have been needed (section 6.1).
7. Before the next autumn, re-cut the spillway and re-line it with stone.

## 6. Formulas and worked examples

Units: S in percent (rise over run times 100); Wb bench width in m; U the horizontal-to-vertical ratio of the riser (stone 0.5, hand-built earth 0.75, machine-built earth 1.0, per the cited source); VI vertical interval in m (also the riser height for level benches).

### 6.1 Vertical interval

VI = S x Wb / (100 - S x U).

Worked example from the source: 4 m bench, U = 1, slope 15 degrees = 26.8 percent: VI = 26.8 x 4 / (100 - 26.8 x 1) = 107.2 / 73.2 = 1.46 m (script reproduces 1.46 m).

Worked example, stone: S = 25 percent, Wb = 3 m, U = 0.5: VI = 25 x 3 / (100 - 25 x 0.5) = 75 / 87.5 = 0.857 m.

Check by derivation, independent of the source: for a level bench the riser height RH equals the drop between benches, and the horizontal distance between bench centres is D = Wb + U x RH. On a slope s = S/100 the drop over D is s x D, so RH = s x (Wb + U x RH), which gives RH = s x Wb / (1 - s x U), the same formula. The script confirms the residual is zero for three test cases. The usable fraction of the slope is Wb / D.

**Table 1: VI (m) and usable fraction, by slope S (script output)**

| U | Wb (m) | S = 10% | 15% | 20% | 25% | 30% | 40% |
|---|---|---|---|---|---|---|---|
| 0.5 | 2 | 0.21 / 95% | 0.32 / 92% | 0.44 / 90% | 0.57 / 88% | 0.71 / 85% | 1.00 / 80% |
| 0.5 | 3 | 0.32 / 95% | 0.49 / 92% | 0.67 / 90% | 0.86 / 88% | 1.06 / 85% | 1.50 / 80% |
| 0.5 | 4 | 0.42 / 95% | 0.65 / 92% | 0.89 / 90% | 1.14 / 88% | 1.41 / 85% | 2.00 / 80% |
| 0.75 | 2 | 0.22 / 92% | 0.34 / 89% | 0.47 / 85% | 0.62 / 81% | 0.77 / 78% | 1.14 / 70% |
| 0.75 | 3 | 0.32 / 92% | 0.51 / 89% | 0.71 / 85% | 0.92 / 81% | 1.16 / 78% | 1.71 / 70% |
| 0.75 | 4 | 0.43 / 92% | 0.68 / 89% | 0.94 / 85% | 1.23 / 81% | 1.55 / 78% | 2.29 / 70% |

Reading: a 3 m stone bench on 25 percent ground needs a wall about 0.86 m high. Above roughly 1.5 m riser height, narrow the bench instead: a 2 m bench on 40 percent ground with U = 0.5 needs only 1.00 m. The cited hand-built range is slopes of 7 to 25 degrees (12.3 to 46.6 percent).

**Counting terraces.** Slope height 12 m on 25 percent ground with Wb = 3 m and U = 0.5: VI = 0.857 m, spacing D = 3 + 0.5 x 0.857 = 3.43 m. The horizontal run of the slope is 12 / 0.25 = 48 m. Number of terraces = 48 / 3.43 = 14.0, or equally 12 / 0.857 = 14.0 (checked). Fourteen walls of 0.86 m is about 12 m of stone height in total, spread across fourteen separate low walls; the same slope held by two walls of 6 m is not buildable by hand and not safe. Prefer many low walls.

### 6.2 Cut and fill

For the source's simple balanced bench the cut cross-section is C = Wb x VI / 8 (m² per metre of bench). For a vertical riser (U = 0) the exact value is s x Wb² / 8; for S = 25 percent, Wb = 3 this is 0.25 x 9 / 8 = 0.28125 m², equal to Wb x VI / 8 (script). For U above 0 the source formula is used as given; its exactness for sloped risers was not independently derived `[UNVERIFIED]`, so treat results as plus or minus 20 percent and allow extra stone and fill. Volume = C x length.

Worked example: S = 25 percent, Wb = 3, U = 0.5: VI = 0.857, C = 3 x 0.857 / 8 = 0.321 m² per metre, 3.21 m³ per 10 m of bench.

| S | Wb (m) | U | VI (m) | C (m² per m) | m³ per 10 m of bench |
|---|---|---|---|---|---|
| 15% | 2 | 0.5 | 0.324 | 0.081 | 0.81 |
| 15% | 3 | 0.5 | 0.486 | 0.182 | 1.82 |
| 25% | 2 | 0.5 | 0.571 | 0.143 | 1.43 |
| 25% | 3 | 0.5 | 0.857 | 0.321 | 3.21 |
| 35% | 2 | 0.5 | 0.848 | 0.212 | 2.12 |
| 35% | 3 | 0.5 | 1.273 | 0.477 | 4.77 |

Cut soil swells when loosened and compacts again behind the wall; no swell factor is given because none was verified.

### 6.3 Slope reading

slope percent = 100 x h / L (section 4).

### 6.4 Wall statics (rectangular section, per metre of length, dry)

Assumed, not measured: backfill friction angle 30 degrees; soil unit weight 17 kN/m³; dry-stone wall unit weight 20 kN/m³ (allowing for voids); base friction coefficient mu = 0.5; level dry backfill; no surcharge; no water. Rankine active coefficient Ka = tan²(45 degrees - 30/2) = 0.3333. Push P = 0.5 x Ka x gamma_soil x H² acting at H/3 above the base.

- Sliding: FS = mu x gamma_wall x t x H / P.
- Overturning about the toe: FS = gamma_wall x t x H x (t/2) / (P x H/3) = 3 x gamma_wall x t² / (Ka x gamma_soil x H²).

Worked example, H = 1.0 m, t = 0.43 m: P = 0.5 x 0.3333 x 17 x 1 = 2.83 kN/m. Sliding FS = 0.5 x 20 x 0.43 x 1 / 2.83 = 1.52. Overturning FS = 3 x 20 x 0.1849 / (0.3333 x 17) = 1.96 (script).

Result: for FS = 1.5, sliding governs at t/H = 0.425; overturning alone would need t/H = 0.376.

**Table 2: minimum mean thickness t for FS = 1.5, dry and wet (script)**

| H (m) | Push dry (kN/m) | t dry (m) | Push wet, saturated to top (kN/m) | t wet (m), sliding |
|---|---|---|---|---|
| 0.5 | 0.71 | 0.21 | 1.65 | 0.50 |
| 1.0 | 2.83 | 0.42 | 6.60 | 0.99 |
| 1.5 | 6.38 | 0.64 | 14.86 | 1.49 |
| 2.0 | 11.33 | 0.85 | 26.41 | 1.98 |

These are mean thicknesses for a plain rectangular section. A battered wall with a wider base and through-stones can use the same weight more efficiently. The method is textbook statics; the values were not tested on real dry-stone, which is a flexible, void-rich structure. It ignores bearing failure of the ground under the wall, global slope failure, and earthquakes. **What the arithmetic cannot tell you:** whether your stone is the weight assumed, whether your soil is as strong as assumed, whether the foundation is on firm ground, whether there is a spring behind the wall, and whether the wall has been laid with ties and overlapped joints. A wall that looks heavy enough on paper can be a heap of loose stone in practice.

### 6.5 Water behind the wall

If the fill saturates to the top, replace Ka x gamma_soil with Ka x gamma_sub + gamma_water, using submerged unit weight 20 - 9.81 = 10.19 kN/m³ (saturated unit weight 20 kN/m³ assumed) and water 9.81 kN/m³: P = 0.5 x H² x (0.3333 x 10.19 + 9.81) = 6.60 x H². For H = 1 m: 6.60 kN/m against 2.83 dry, a factor of 2.33 (script). The thickness needed for FS = 1.5 against sliding rises from 0.42 m to 0.99 m; at H = 1.5 m from 0.64 m to 1.49 m. A wall sized for dry conditions fails in a wet autumn if its drain blocks. Hence the back-drain and the weep gaps are not optional. In a dry-summer climate the first big storm after months of baked, cracked soil (cracks let water in fast) is the usual time for a wall to fail.

### 6.6 Runoff reaching the ditch (rational method)

Q = C x i x A / 360, with Q in m³/s, i in mm/h, A in hectares. Check of the constant: 1 mm/h over 1 ha is 10 m³ per hour = 0.002778 m³/s = 1/360 (script).

Worked example with assumed values: C = 0.5 (assumed for cultivated slope `[UNVERIFIED]`), i = 50 mm/h (assumed illustrative storm intensity, NOT a local design value), A = 0.5 ha: Q = 0.5 x 50 x 0.5 / 360 = 0.0347 m³/s = 34.7 L/s. Get i from your own gauge (chapter 3, section 3.2) over short storms, using the highest rate observed in the worst storms on record, and be generous. After a fire, bare ground sheds much more of the rain: raise C substantially and read chapter 9.

### 6.7 Diversion ditch size (Manning)

Q = (1/n) x A x R^(2/3) x S^(1/2), A flow area (m²), R = A / P hydraulic radius (m), S ditch fall (m/m), n roughness (0.03 assumed for plain earth `[UNVERIFIED]`). Trapezoid: bottom b = 0.3 m, side slope 1:1, A = (b + y) x y, wetted perimeter P = b + 2 y x square root of 2.

Worked example: y = 0.20 m, S = 1 percent: A = (0.3 + 0.2) x 0.2 = 0.100 m²; P = 0.3 + 0.4 x 1.4142 = 0.8657 m; R = 0.1155 m; Q = (1 / 0.03) x 0.1 x 0.1155^(2/3) x 0.1 = 79.1 L/s (script).

Depth needed to carry the 34.7 L/s of section 6.6: 0.128 m at S = 1 percent, 0.155 m at 0.5 percent, 0.105 m at 2 percent (script). Add freeboard of about the same again, so a bigger storm does not top the bank (assumed practice `[UNVERIFIED]`); at S = 1 percent this makes about 0.26 m total depth. Flow speed rises with fall and steep ditches scour: keep the fall low and step down with stone-lined drops.

| y (m) | Q at S = 1% (L/s) |
|---|---|
| 0.10 | 22.4 |
| 0.15 | 46.3 |
| 0.20 | 79.1 |
| 0.25 | 121.5 |
| 0.30 | 174.4 |

## 7. Seasonal calendar

| Period (northern dry-summer; shift six months in the southern hemisphere) | Condition | Terrace work |
|---|---|---|
| Late summer | Soil baked, vegetation dry, fire danger high | No heavy stone work in the heat; walk the walls and note damage; clear ditches and spillways of dry growth (fire, chapter 6) |
| Early autumn, before the first rain | Last chance before the storms | Clear ditches, spillways and weep gaps; re-lay fallen cap stones; check batter and bulge; repair any known weak wall |
| First autumn storms | Soil dry and cracked, runoff high | Do not work on slopes in the storm. After it, walk the whole system and note washouts, bulges, overflows |
| Winter | Soil wet and heavy, walls loaded | Most dangerous for walls. Keep drains clear; do not build in saturated soil; walk after each big storm |
| Late winter and spring | Soil workable, still moist | Best time to build and repair, as fill compacts when moist; plant bench edges so roots take hold before summer |
| Early summer | Soil drying | Finish planting; mulch; no new fill placed in hot dry weather |

The best building window is a judgement for your site `[UNVERIFIED]`; local practice governs.

## 8. Hazards and warnings: what kills, early signs, what to do

| Hazard | What it does | Early signs | What to do |
|---|---|---|---|
| Wall collapse (saturated fill, blocked drain) | Buries or crushes people below; destroys houses and roads | Bulging face, water from the face, new cracks on the bench above, muddy seep | Clear people from above and below; unload the fill; clear the drain; rebuild only after days of dry weather |
| Trench or cut collapse | Buries a worker | Cracks parallel to the edge, spoil at the edge, water entering | Shore, keep spoil back, never work alone; get out and stay out when cracks appear |
| Slope slide taking the whole terrace | Large debris flow | Tension cracks above, springs where none were, leaning trees, old scars | Do not build; abandon the site and warn those below; chapter 9 |
| Undermining at the toe | Wall falls outward | Stones missing from the base course, water running along the foot | Pack and rebuild the toe, redirect water; see section 5.4 |
| Overtopped ditch | Water goes where you did not intend, cutting a gully | Wet or scoured ground below the ditch; silt in the ditch | Clean and deepen; re-measure Q (section 6.6); step the outlet |
| Stone moving | Crushed hands and feet, back injury | Stones too big for the team; loose stacks | Levers, rollers, planks; team lifts; sturdy boots |
| Falls on slopes | Fractures, head injury | Loose stone at bench edges; wet clay | Marked path; second person; keep the edge capped |
| Heat illness | Collapse, death | Headache, cramps, no sweat, confusion | Stop, shade, water, cool (A01 ch 8); schedule work for the cool months |

## 9. Roof and cistern overflow

Chapter 3 gives the overflow of a cistern and the roof drainage. **Never discharge roof water, tank overflow or a ditch outlet onto the face or the fill of a terrace wall.** A cistern overflowing a hundred litres a minute onto the wall's backfill is the quickest way to saturate it (section 6.5). Send overflows by a stone-lined channel past the wall ends and down a spillway to a stable watercourse. Keep the overflow clear of the footing of both cistern and wall.

## 10. Inspection and tests

- Level check of each bench with the A-frame before filling.
- Plumb and batter check of each wall course with a cord and plumb stone as the wall rises.
- Water test: pour a measured bucket along the bench and see whether it spreads evenly or pools.
- Drain test: pour water behind the wall and see it exit at the weep gaps within minutes (qualitative).
- Bulge check after storms: tie a cord along the wall face and measure the gap at several points; compare against the last reading in the log.
- No pass/fail numbers here are validated by test `[UNVERIFIED]`. The bench level target of within 20 mm over 3 m is assumed practice.

## 11. Measurements and log

Slope (percent, within about 1 percent with an A-frame depending on cord and calibration `[UNVERIFIED]`); wall height (cm); batter (mm per 100 mm of height); bench level (mm per 3 m, target within 20 mm `[UNVERIFIED]`); storm gauge (mm and duration); ditch depth (cm). Log form:

| Date | Storm (mm) | Duration (h) | Wall bulge (mm) | Ditch depth (cm) | Drain working (Y/N) | Notes |
|---|---|---|---|---|---|---|

Keep the form in a tin; chapter 12 prints it full size.

## 12. Failure modes and troubleshooting

Failure modes: sliding or overturning of the wall (saturation); undermining at the toe; blocked drains; overtopped diversion ditch; a gully started at a bench end; piping (water carrying soil through the wall); roots opening joints; stone settling as the fill dries and shrinks; a slope slide that takes the whole terrace; animals breaking down the cap.

| Symptom | Likely cause | First action |
|---|---|---|
| Wall face bulging | Saturated fill, blocked drain | Unload fill behind it, clear the drain, rebuild the bulged section (section 5.4) |
| Water ponding on a bench | Bench not level or no outlet | Restake from the contour; cut a shallow fall to the spillway |
| Gully at a bench end | Uncontrolled outflow | Line the spillway with stones; step the drop |
| Soil washing out through the wall | No filter behind the drain | Place a graded layer (fine to coarse) or sods behind the stones |
| Ditch overflows | Undersized for the storm, lost fall, silt | Re-measure Q (section 6.6), clean, deepen |
| Cap stones missing | Animals, frost-free settling, roots | Re-lay; plant a deep-rooted edge shrub |
| Wall leaning outward at the top | Insufficient batter, saturated fill, weak foundation | Treat as a bulge: unload and rebuild |
| Settled bench with a dip along the wall | Fill dried and shrank | Top up and tamp in layers; do not pile on the wall |

## 13. Maintenance

- Before the autumn rains: clear ditches, spillways and weep gaps; re-lay fallen cap stones; check batter and bulge.
- After each major storm: walk the system; log each visit.
- Yearly: patch the wall, re-plant the edge, re-level benches.
- Each year before summer: clear dry growth from drains and spillways so a fire does not use them as fuel paths (chapter 6).
- Replace weeds that open joints with a shrub or grass whose roots bind and do not lever.

## 14. Resource use

Labour is dominant: stone gathering, wall building and moving fill. Stone is supplied by clearing the field itself. No fuel. Water use is nil apart from tamping. A single hand-built wall 10 m long and 0.86 m high contains of the order of 10 x 0.86 x 0.37 = 3.2 m³ of stone (thickness 0.425 x 0.86 = 0.37 m from section 6.4); the mass is about 6.4 t at an assumed 2 t per m³ (not weighed) `[UNVERIFIED]`. The wall at fourteen terraces in the example of section 6.1 would need about 14 x 3.2 = 44 m³ per 10 m of frontage, a labour of weeks for a party. Plan the work by the stone you can gather.

## 15. Quick-reference table (print this page)

| Item | Rule or number | Section |
|---|---|---|
| Slope from A-frame | 100 x h / L; 2.0 m span: 10 cm = 5% | 4 |
| Riser height | VI = S x Wb / (100 - S x U) | 6.1 |
| Stone U | 0.5 (earth, hand 0.75; machine 1.0) | 6 |
| Example | S 25%, Wb 3 m, U 0.5: VI 0.857 m | 6.1 |
| Bench spacing | D = Wb + U x VI | 6.1 |
| Slope limit for hand terraces | About 46% (25 degrees); not on slides or springs | 5.1 |
| Wall thickness dry (FS 1.5) | t = 0.425 x H | 6.4 |
| Wall thickness wet | t about 0.99 x H (saturated) | 6.5 |
| Push increase when wet | x 2.33 | 6.5 |
| Foundation | At least 200 mm, about one quarter of H, into firm ground `[UNVERIFIED]` | 5.1 |
| Drain layer | 200 to 300 mm coarse stone behind wall; weep gaps `[UNVERIFIED]` | 5.1 |
| Spillway | Stone-lined, about 0.5 m wide `[UNVERIFIED]` | 5.1 |
| Ditch | Q = C x i x A / 360; Manning; add freeboard | 6.6, 6.7 |
| Never | Build above a house, road, well or gathering place without engineering review | 1 |
| Never | Discharge a roof, tank or ditch onto the wall | 9 |
| After storm | Walk the system; log | 13 |

## 16. Cross-references by volume and chapter

- B05: ch 1, ch 3 (overflow), ch 5 (planting), ch 6 (fire), ch 7 (stone building, earthquake), ch 9 (floods and slope failure), ch 10 (settlement), ch 11 (materials), ch 12 (forms).
- A01 ch 1, ch 8; A06 library `v06` c2 and c5; A07 ch 1, ch 4, ch 5, ch 7; A04 library `v04` c1.
- B01 and B03 (cold regions with deep frost: frost heave and thaw break these walls); B09 ch 5 (mountain slopes); B10 (coastal and island variants); C09 (flooding).

## 17. Figure list

- **Figure 4.1** (existing: `development/illustrations/B05/B05-F02-terrace-section.svg`): schematic section of a level bench with a dry-stone riser, labelled parts 1 to 5, with the VI formula and worked values. Not to scale; hatching and dots chosen for monochrome printing; print proof pending.
- **Figure 4.2** (to be drawn): A-frame level with calibration marks, plumb cord, and a stone stack under one foot to read the slope.
- **Figure 4.3** (to be drawn): contour layout plan: stakes along contours, bench spacing D, ditch above the top terrace, and the spillway at the bench end.
- **Figure 4.4** (to be drawn): ditch and spillway details: the trapezoid section with b = 0.3 m, 1:1 sides and the depth y; the stone-lined drop step.
- **Figure 4.5** (to be drawn): wall stone-laying diagram: base course of the largest stones, courses with level beds, overlapped joints, batter, tie-through stones, drain layer behind, weep gaps, cap stones.
- **Figure 4.6** (to be drawn): dry and wet pressure triangles on a wall of height H, with the factor 2.33 labelled, and the drain that prevents the wet case.
- **Figure 4.7** (to be drawn): repair sequence of a bulged terrace: unload fill, clear drain, take down, rebuild.

## 18. Sources and verification notes

### 18.1 Sources

- Purdue/ISCO12 conference paper "Bench Terrace Design Made Simple" (https://topsoil.nserl.purdue.edu/isco/isco12/VolumeIV/BenchTerraceDesignMadeSimple.pdf): VI formula, U values (1, 0.75, 0.5), the 4 m, 15 degree example, the slope ranges, the cut C = Wb x VI / 8, cited there to FAO (1977, 1988, 1989), Low and Paulet (1967), Sheng (1981, 1986, 2000) and the Chinese SWCS (1987). Per the draft's source list, read as a search excerpt on 2026-12-03, not re-opened here. Secondary; the author's own derivation (section 6.1) agrees.
- FAO terrace pages (https://www.fao.org/4/ad083e/ad083e07.htm): listed in the draft's search, not read in full, not relied on for any figure.
- Dry-stone batter 1:6 to 1:10: from a social-media answer page in the draft, treated as assumed practice, not relied on for any calculation.
- Statics: textbook Rankine active earth pressure with wedge sliding and overturning; the draft cited no page. Soil friction angle, unit weights, base friction, FS = 1.5 and all construction rules of thumb are assumed.
- Calculation: `review/calc/B05_terrace_calc.py`, re-run on 2026-12-05; the output matches the draft and `review/calc/B05_terrace_calc.out.txt`.
- No web lookups were made in this run.
- Local, Indigenous and long-practised knowledge: existing terrace walls, their widths, batters, drains, spillways and repair rules in the district are a tested record. Prefer them to this chapter; note differences in the log.

### 18.2 Verification notes: every `[UNVERIFIED]` item

Safety-critical first.

1. All wall statics (section 6.4, 6.5, Table 2): assumed soil friction angle 30 degrees, unit weights 17 and 20 kN/m³, base friction 0.5, FS = 1.5; not tested on real dry-stone; wall height-to-thickness ratios need a structural specialist check.
2. Earthquake behaviour of terrace walls: not covered; a structural specialist is needed (chapter 7).
3. Slope limit of about 46 percent (25 degrees) for hand-built benches, from the source, secondary.
4. The rule that no wall be built above houses, roads, wells or gathering places (warning 1): a judgement, not a calculation.
5. Emergency wall limit of 0.5 m with a drain (sections 5.3, 1): taken from the draft; the dry 0.21 m and wet 0.50 m thicknesses are from statics.
6. Repair procedure for a collapsed terrace (section 5.4): not in the draft; assembled from its failure modes; needs checking against local practice.
7. Foundation depth (one quarter of H, minimum 200 mm), drain layer thickness (200 to 300 mm), spillway width (0.5 m), tie-through spacing and batter 1:6 to 1:10: assumed practice.
8. Rational-method C = 0.5 and i = 50 mm/h are illustrative, not local design values; Manning n = 0.03 assumed; freeboard "about the same again" assumed.
9. Cut and fill formula for U above 0 (section 6.2): not independently derived; treat as plus or minus 20 percent.
10. Bench fall of 0.5 to 1 percent along the bench, level tolerance 20 mm over 3 m, A-frame accuracy of 1 percent, stone density 2 t per m³.
11. Seasonal calendar of building windows (section 7): judgement.
12. Not covered here: slope stability beyond the wall level, mortared and gabion walls, spring management, gully repair beyond section 5.4, soil-loss prediction, crop selection (chapter 5), irrigation, grazing, seismic design.
