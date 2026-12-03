# B07 Ch1 — Dry-season water storage in a savanna climate: sizing a pit pond against evaporation and seepage

Additive draft, UTC 2026-12-04. Volume B07 (Tropical savannas and grasslands). Status: DRAFT. Arithmetic run by script (review/calc/B07_dry_season_pond_calc.py). Most climate and soil inputs are ASSUMED planning values, not measured and not taken from a primary source; only the 15 L/person/day figure and the pan-coefficient range were read from sources (s20, search-page level). No field test, no specialist (hydrology, dam-safety, public-health) review, no print proof.
Cross-references: A01 water and sanitation chapters (development/core/A01-*; treatment of stored water); A04 measuring and marked-stick chapter (levelling, depth sticks); A05 spillway sizing (development/A05/); A06 water continuity and wells/pumps (development/core/A06-stage09, A06 Ch4 not yet developed); B04 Ch1 (moisture and mould, development/B04/); B01 Ch1 (ice load, as the cold-climate counterpart). Proposed later B07 chapters: grass-fire behaviour and firebreaks; livestock and tsetse/disease management; savanna cropping on seasonal rain (sorghum, millet) and dry-season food storage; termite- and heat-resistant building; heat illness and dry-season clothing; seasonal mosquito-borne disease and drainage; soil erosion on grazed land.

## 1. Purpose
A savanna has one or two rainy seasons and a long dry season (months with almost no rain, high sun, wind and heat). Streams stop; shallow wells fall. Whether a settlement survives often depends on one number: how many cubic metres are still in the store on the last day of the dry season. This chapter lets a reader with a spade, a stick, a tape or rope, and a notebook (a) work out the water a community needs, (b) estimate what evaporation and seepage will take from an open pond, (c) choose depth and size, (d) judge whether an open pond is the right answer or a cover/sealed store is, and (e) test the site before digging.

## 2. Principles
1. Needs are daily and continuous; supply arrives in a few weeks. Storage bridges the gap: Storage needed = (daily demand × dry days) + losses.
2. An open pond loses water by **evaporation** (proportional to surface area) and **seepage** (proportional to wetted area and soil). Both losses fall on area, but the useful water is volume. **Deep and compact beats wide and shallow**: for the same volume, a deeper pit exposes less surface (Table 3).
3. Evaporation in the dry season is large: of the order of 5 mm/day lost from the open water surface in the example (planning figure). Over 210 days that is about 1.1 m of depth, so a 2 m deep pond cannot hold through a dry season (the script finds no solution at 2 m depth for the example inputs).
4. Seepage is the most uncertain loss and the one the builder can influence: puddled clay, compacted clay lining, or a sealed tank cut it. It must be measured on site (section 5.3).
5. A pond is a drinking-water risk: animals, runoff and slow-moving warm water carry disease; open water is also a mosquito habitat. Storage water must be treated before drinking (A01) and animals kept off the supply pond (section 16).
6. No sizing is reliable until rainfall, evaporation and seepage have been observed for at least one year; use these tables to choose a safe first build and then enlarge it.

## 3. Prerequisites
A04 (marked stick, levelling with a water tube or A-frame); A01 (water treatment); basic arithmetic with squares and square roots. No logarithms or exponentials.

## 4. Inputs, assumptions and conditions
Worked-example inputs (all ASSUMED unless marked):
| Quantity | Value | Basis |
|---|---|---|
| People | 150 | example |
| Domestic water | 15 L/person/day | Sphere standard (household average at least 15 L, s20); survival minimum 2.5–3 L, basic needs 7.5–15 L |
| Livestock | 40 cattle × 30 L/day | ASSUMED, UNVERIFIED; replace with local figure |
| Dry season | 210 days | ASSUMED (7 months) |
| Pan evaporation Epan | 7.5 mm/day | ASSUMED dry-season mean; measure locally (section 5.2) |
| Pan coefficient Kp | 0.7 | ASSUMED; FAO 56 gives Class A pan coefficients ranging about 0.35–0.85 depending on siting (s20); the correct value for open ponds is UNVERIFIED |
| Evaporation from pond | Kp × Epan = 5.25 mm/day | computed |
| Seepage | 5 mm/day | ASSUMED, medium-heavy soil; measure on site (5.3) |
| Side slope z | 2.5 horizontal : 1 vertical | ASSUMED stable for clay-loam; see section 12 |
| Unusable bottom | 0.3 m (silt and mud) | ASSUMED |

Condition tiers:
- **Standard**: survey the catchment, seepage-test the pit, build with spillway, fence, silt trap and separate animal trough, treat water before use.
- **Resource-constrained**: hand tools only; use the Table 3 lookup, build in two stages (dig a deep core first, widen later), puddle the floor with clay and trampled cattle.
- **Emergency**: the dry season has begun and the stream is failing. Dig for water in the lowest dry stream bed (sand storage), protect existing water holes from animals, ration by section 8, and move livestock rather than water.
- **Last resort**: no source within reach; the plan is to move people and animals toward known water, not to dig a pond that cannot fill. Carry the ration (2.5–3 L/person/day survival minimum, s20) and travel in the cooler hours.

## 5. Tools and how to make them
**5.1 Depth stick and rain gauge** — a straight pole marked in 10 cm bands with charcoal or cuts, set upright in the pond with a stone base; read at the same time daily. A rain gauge is a straight-sided container (a cylinder of constant width) set in the open, away from trees and walls; rainfall depth in mm equals the water depth in the container in mm (the walls must be vertical; it is not a funnel gauge). Record both in the log (section 18).
**5.2 Evaporation pan (improvised)** — a flat-bottomed metal or clay basin about 1 m across and 20–25 cm deep, set on a wooden grid 10 cm above ground in an open spot, filled to a fixed mark (about 5 cm below the rim), topped up each day. Epan (mm/day) = (water level drop in mm) + (rain in mm). A guard against animals (wire or thorn fence) is needed. UNTESTED against a standard pan; the Kp = 0.7 assumption applies to a standard Class A pan, so for an improvised pan record both numbers and treat the result as ±30%.
**5.3 Seepage drop test** — dig a test pit about 1 m × 1 m × 1 m at the proposed floor level; saturate it by keeping it filled for 24 hours (puddling the soil); then fill to a mark, cover it (a sheet of bark or boards, to stop evaporation) and read the level drop over 24 hours with the stick. Drop (mm/day) = seepage; if you cannot cover it, subtract the pan evaporation Kp×Epan from the drop (rough). Do it at two spots. Over 20 mm/day = unsuitable without lining; 1–5 mm/day = suitable. These classes are ASSUMED planning bands, not standards.
**5.4 Contour levelling** — A04 water tube or A-frame; mark contour pegs every 5 m around the planned pit. Use a 20 m measuring rope (knotted, A04) for the 20 m × 20 m grid method (FAO grid volume method, s20: the volume of each square equals the mean of the four corner depths times 400 m²).
**5.5 Puddling beater and clay lining tools** — a heavy wooden beater (log ram with handles), a trowel from a split rib or board, a water barrel. Method in section 8.
**5.6 Silt trap and filter** — a shallow pit before the inlet with a gravel/stone sill; clean yearly; sand/gravel filter bed beside the intake (A01 filter design).

## 6. Substitution rule
No step ends at "buy a liner or pump". Substitutes: clay puddling (5.5), compacted clay and stone cover, wood-and-thorn fence, a bucket or shaduf (A05 lift if developed) for lifting, a seep-filtering sand bed beside the pond for drawing clean water without a pump, a thatched or woven-mat cover to reduce evaporation on small stores (UNTESTED, effect not quantified).

## 7. Calculations with worked examples

**7.1 Formulas**
- Daily demand D (m³/day) = (people × L per person per day + animals × L per animal per day) / 1000.
- Season demand = D × dry days.
- Pit with flat square bottom side b (m), depth d (m), side slope z (horizontal : 1 vertical):
  - top side = b + 2·z·d.
  - bottom area A1 = b², top area A2 = (b + 2·z·d)².
  - Volume V = (d/3) × (A1 + A2 + √(A1·A2)). (frustum of a pyramid)
- Water surface area at depth h of water: A(h) = (b + 2·z·h)².
- Daily evaporation loss E = A × Kp × Epan / 1000 (m³/day). Daily seepage loss S = A × s / 1000 (m³/day, s in mm/day). **Simplification: seepage is taken on the surface area, but actual seepage acts on the whole wetted surface (floor plus slopes), which is larger, so S is somewhat understated** (UNVERIFIED; the planned seep test must be done on the true pit geometry).
- Daily balance: V(next) = V − D − E − S, repeated each day with A from the current level (script does this for 210 days).

**7.2 Worked example 1 — demand.** D = (150×15 + 40×30)/1000 = (2,250 + 1,200)/1000 = 3.45 m³/day. People only: 2.25 m³/day. Season: 3.45 × 210 = 724.5 m³ (people only 472.5 m³).

**7.3 Worked example 2 — loss on day 1 for a 12 m bottom, 4 m deep pit, z = 2.5.** Top side = 12 + 2×2.5×4 = 32 m. Top area = 1,024 m². V = (4/3)×(144 + 1,024 + √(144×1,024)) = 1.3333 × (144 + 1,024 + 384) = 1.3333 × 1,552 = 2,069 m³. Day-1 evaporation = 1,024 × 5.25/1000 = 5.38 m³; seepage = 1,024 × 5/1000 = 5.12 m³; demand 3.45; total 13.95 m³/day on a store of 2,069 m³ (0.67%/day at the start; the area shrinks as the water falls, the script integrates this).

**7.4 Table 1 — result for the example (smallest b that survives 210 days with 0.3 m dead storage; script)**
| Depth d | Bottom side b | Full volume | Top side | Evaporation + seepage lost | Share of total use lost to evaporation and seepage |
|---|---|---|---|---|---|
| 2 m | no solution (b up to 80 m) | — | — | exceeds store | — |
| 3 m | 29 m | 4,053 m³ | 44 m | 1,564 + 1,490 = 3,054 m³ | 81% |
| 4 m | 12 m | 2,069 m³ | 32 m | 659 + 628 = 1,287 m³ | 64% |
| 5 m | 5 m | 1,792 m³ | 30 m | 533 + 508 = 1,041 m³ | 59% |
Reading: the community uses 724.5 m³, but the pond must hold 1,792–4,053 m³ because most of the water is lost. Digging 2,069 m³ by hand at an ASSUMED 2 m³ per person-day is about 1,035 person-days (UNVERIFIED output rate). This is a large project: build it in stages and use it for livestock and gardens first.

**7.5 Table 2 — sensitivity (smallest b in metres for 210 days; 4 m deep unless noted; script)**
| Seepage mm/day | d = 3 m | d = 4 m | d = 5 m |
|---|---|---|---|
| 1 | 15 m (1,575 m³) | 7 m (1,289 m³) | 2 m or less (search floor) (1,312 m³) |
| 5 | 29 m (4,053 m³) | 12 m (2,069 m³) | 5 m (1,792 m³) |
| 10 | no solution | 29 m (6,217 m³) | 11 m (3,022 m³) |
Evaporation sensitivity at 5 mm/day seepage, 4 m deep: Epan 5.0 → b 9.5 m; 7.5 → 12 m; 10.0 → 15.5 m. Lesson: cutting seepage from 5 to 1 mm/day reduces the pit from 2,069 m³ to 1,289 m³ (−38%) — lining is worth more than extra digging; hot windy sites are worse.

**7.6 Table 3 — pit volume V (m³) for z = 2.5**
| d \ b | 5 m | 10 m | 15 m | 20 m |
|---|---|---|---|---|
| 2 m | 217 | 467 | 817 | 1,267 |
| 3 m | 525 | 975 | 1,575 | 2,325 |
| 4 m | 1,033 | 1,733 | 2,633 | 3,733 |
| 5 m | 1,792 | 2,792 | 4,042 | 5,542 |
Use: pick the net volume needed from 7.4 and read the cheapest cell above it at the deepest d you can safely dig (section 12).

**7.7 Catchment to fill the pit from one season.** Water arriving V = rainfall (m) × catchment area (m²) × runoff fraction C. For V_full = 2,069 m³ and rain of 700 mm (ASSUMED): C = 0.05 → 5.9 ha; C = 0.10 → 3.0 ha; C = 0.20 → 1.5 ha (script). Runoff fractions of 0.05–0.20 for savanna soils are ASSUMED and UNVERIFIED; measure inflow after storms and enlarge catchment or reduce pit accordingly. Catchment must also supply the first-fill and silt trap.

**7.8 Alternative: sealed, covered cistern for people-only demand.** 2.25 m³/day × 210 × 1.10 reserve = 519.8 m³. A cylindrical tank 3 m deep needs a diameter of 14.85 m (script). That is a large masonry/earth structure; evaporation is nil with a cover and seepage can be near zero if lined. It protects drinking water but is a much larger materials job than a pit (A06 masonry); a hybrid is common: pond for livestock/gardens, small sealed tank or protected well for drinking.

**7.9 Conversions**: 1 L/s = 86.4 m³/day (FAO training page, s20); 1 m³ = 1,000 L; walking 500 m at 4 km/h = 7.5 min.

## 8. Procedure — site selection, dig, line, operate
1. **Survey** (A04): pick a natural low point on firm ground with a large upslope catchment, away from the village sewage (≥30 m, ASSUMED) and not in a gully that floods destructively; contour pegs (5.4).
2. **Test**: seep test (5.3) at two spots, then three pits at 3 m depth to see soil layers: clay is good; sand and gravel are bad; rock reduces digging.
3. **Size**: compute D (7.1); choose d and b from Table 1–3 using your measured seepage and pan numbers; add 20% margin on b for the first year.
4. **Layout**: peg the top outline (top side from 7.1) and mark the inlet channel, silt trap, spillway (A05 spillway sizing; the spillway must carry the catchment flood past the bund; undersized spillways are the main dam-failure cause, s20 and A05) and the animal trough point on the downhill side, outside the water.
5. **Dig** in stages: deep core first; throw spoil as a bund on the downhill side, compacted in 15 cm layers (stamping/beating), not on the slope that fails.
6. **Slopes**: cut z = 2.5 or flatter; steeper slopes slump in wet clay. Keep the cut face dressed; cattle tracks left unfenced collapse the edge.
7. **Line**: after digging, puddle the floor and sides — mix clay with water to dough, spread 15–20 cm, beat or trample; keep damp until covered, as drying causes cracks. Cover with a thin layer of sand/stones to protect it from hooves (UNTESTED).
8. **Fence**: a thorn/stake fence 10 m from the top edge; animal trough and a stone ramp outside the fence, filled by a trench or pipe (A06 pipes if developed) so animals never enter the water.
9. **Draw water**: by bucket from a platform or via a sand filter bed beside the pond (water seeps through 1 m of sand: see A01), not by dipping from the edge.
10. **Operate**: record depth daily, rain, and inflow; ration when the depth stick shows less than the plan line (section 10).

**Ration rule**: plot the planned depth for each week (from the script's output for your design). If the observed level is below the plan by more than one week, cut livestock use first (move cattle), then gardens, then domestic water only to 7.5 L/person/day (lower end of basic needs, s20), and never below the survival minimum 2.5–3 L/person/day (s20). Before dropping to survival level, plan relocation.

## 9. Drawings
Figure B07-F01 (development/illustrations/B07/B07-F01-pit-pond-section-and-loss.svg): section of a pit pond with numbered parts 1–8 (bund, spillway, silt trap, fence, trough, lined floor, dead storage, depth stick), and a plan strip showing the top side calculation. Not to scale; dimensions are the example values.

## 10. Measurements, tolerances and logs
Depth stick ±1 cm. Pan reading ±1 mm. Rain gauge ±1 mm. Area from rope measure ±1 m on a 30 m side (±7% on area), which gives ±7% evaporation. Always keep a weekly plan-vs-observed depth line (section 18).

## 11. Inspection and tests
- Seep test (5.3) before digging; repeat after lining.
- Fill test: after the first rain, mark the level and watch it for 14 days; drop minus pan evaporation = seepage; compare with 5 mm/day.
- Bund inspection after every large storm: cracks, wet patches, animal burrows, erosion at the spillway.
- Water quality: smell, colour, taste; treat all drinking water (A01). Chemical tests are not covered here.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Pond empty by mid-dry-season | seepage or evaporation above plan; area too large for depth | measure both; line; deepen; cover; reduce livestock use |
| Wet patch or spring below bund | seepage through bund / piping | stop-drain, widen and compact bund; lower level; get local review; people below at risk |
| Bund overtopped or cut at spillway | undersized spillway; flood | A05; widen and armour spillway with stone |
| Slope slumping | too steep, wet clay, cattle tracks | flatten to z = 3, fence, rebuild after dry season |
| Green slime, bad smell | warm, stagnant, nutrient-rich water | keep animals out, draw through sand, treat |
| Heavy silting | uncontrolled catchment, no trap | silt trap, grass cover, check dams in gullies (later chapter) |
| Many mosquitoes | still water and weed margin | keep banks steep and clean; see proposed later chapter on mosquito-borne disease |
| Cracked clay lining | dried before covering | re-wet and re-puddle; cover |

## 13. Maintenance
Weekly in dry season: read depth, rain, pan; check fence and trough. After each storm: spillway, bund, inlet, silt trap. Yearly (end of dry season): dig out silt trap, repair the lining while the pond is low, replace fence, check sand filter. Record the year's actual min depth against plan (section 18).

## 14. Resource use
Labour: about 1,035 person-days for the 2,069 m³ pit (ASSUMED 2 m³/person-day; UNVERIFIED). Clay: 15–20 cm of puddle over the whole lined surface: four trapezoid slopes of slant length √(4²+10²) = 10.77 m, 4 × (12+32)/2 × 10.77 = 948 m², plus floor 144 m², total about 1,092 m², giving about 164–218 m³ of clay (hand arithmetic, re-run in a one-off check, not in the script). Wood for fence: perimeter of about 4 × (32+20) = 208 m (fence 10 m outside the top edge; hand arithmetic).

## 15. Environmental limits
Values assume a single long dry season with near-zero rain; two-season climates reduce the dry stretch (use each dry span, with an enlarged factor if the shorter rains are unreliable). Windy, hot sites raise evaporation (Table 2 sensitivity). Heavy cracking clays swell when wet and shrink when dry, which opens seepage paths. Floodplain sites risk silt and flood. Tropical rain is intense and erosive: bund and spillway are the structural risk, not the pit itself. Termite and burrowing animals damage bunds (later chapter).

## 16. Risks and hazards
Drowning and pit collapse during dig: cut slopes at z ≥ 2.5, never undercut, one person watching, no children near. Water-borne disease: pond water is never safe untreated (A01). Livestock in the supply spreads pathogens: fence them out. Mosquito breeding (malaria and other diseases): not quantified here; seek local public-health advice. Dam failure: a bund of 2–4 m height, if overtopped, can flood houses below; keep dwellings off the flood line, get local review (UNVERIFIED rule); do not build larger than 5 m height without specialist review. Heat illness in digging crews: work at dawn and dusk, water and shade; no source read for thresholds.

## 17. Notes on checks
Script outputs reproduced above (demand 3.45 m³/day; Table 1–3; catchment 5.9/3.0/1.5 ha; cistern 519.8 m³, diameter 14.85 m). First script run did not terminate because shallow ponds have no solution; the loop was capped at b = 80 m and "no solution" is reported (not a hand error). Not independently re-run by a second person. Seepage on surface area only is a stated simplification.

## 18. Paper forms
Daily pond log: date | depth stick (cm) | rain (mm) | pan drop (mm) | inflow? (Y/N) | people served | animals watered | notes. Weekly plan line: week | planned depth (cm) | observed depth (cm) | difference | action.

## 19. Cross-references
See header; plus A05 spillway sizing (flood flow), A01 water treatment, A04 levelling, A06 masonry and wells, and proposed B07 chapters on grass fire, livestock, savanna cropping, and mosquito-borne disease.

## 20. Sources and verification status
Search/page-level reads, retrieved 2026-12-04, summarised by a fetch helper (not read in full):
- S1 Sphere standards, Water supply standard 1 (Oxford prototype page): survival 2.5–3 L/person/day; basic hygiene 2–6; cooking 3–6; total 7.5–15; household average at least 15; 500 m maximum distance; 15 min queue; 250 per tap, 500 per handpump. Secondary mirror of the Sphere text; not compared with the current Sphere Handbook.
- S2 FAO training page on pond water storage (fao.org/fishery .../x6705e/cap4.htm): reservoir volume 1.5 × requirement as a rule for ponds; 1 L/s = 86.4 m³/day; grid volume method for dams with spillway (partial-square formula as printed divides by 4 and was flagged by the fetch helper as questionable, not used here).
- S3 FAO Irrigation and Drainage Paper 56, Penman-Monteith chapter: ETo = Kp × Epan; Class A Kp about 0.35–0.85. This is for reference evapotranspiration, not pond evaporation; its use for ponds is an assumption.
Unverified: pit sizes’ real-world fit, seepage and runoff bands, livestock water use, digging rates, bund heights, side slopes, epidemiology, silt rates. No field test; no specialist review; no print proof.
