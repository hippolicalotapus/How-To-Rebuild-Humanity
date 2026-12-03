# B03 Ch2 — Prairie Soils: Testing the Ground and Breaking Sod
Volume B03 (Temperate continental regions and prairies). Draft chapter, run 2026-12-03 (late UTC; file stamp 20261204T000000Z).
Status: DRAFT. Calculation-checked (review/calc/B03_ch2_soil_calc.py, all assertions pass; output beside it). Physics (settling times) from first principles; agronomic thresholds mostly UNVERIFIED. Not field-tested, not specialist-reviewed, no print proof. See sections 18-20.
Builds on and cites: B03 Ch1 (seasonal and water budgets, ET0), A02 draft-power and ploughing chapter (soil constants k_s, team draft limit, area per day), A04 measurement chapters, A07 standards of length/mass/volume. Soil values in worked examples are ILLUSTRATIVE, not measurements of any site.

## 1. Purpose
To let a settlement judge a piece of prairie ground before committing a team and a season to it: what it is made of (texture), how tight it is (bulk density), how much water it can hold for a crop (available water), how fast water soaks in (infiltration), and whether a given team can break the sod and how much it will finish per day. All tests use a jar, a tin, a scale, a ruler, a clock and fire or sun for drying.

## 2. Principles
1. **Texture is the proportion of sand, silt and clay.** Sand grains are largest (conventionally 0.05-2 mm), silt 0.002-0.05 mm, clay below 0.002 mm (standard soil-science limits; USDA-type boundaries, stated from general knowledge, not re-checked here).
2. **Grains settle in still water at a speed set by size** (Stokes' law: v = g (ρs − ρw) d² / (18 μ)). Because speed goes with the square of diameter, sand drops in under a minute, silt in minutes to hours, clay in many hours. This turns a jar into a sorting instrument (section 8.1).
3. **Soil holds water between two limits.** Field capacity (FC) is what remains after free drainage; permanent wilting point (PWP) is where plants can no longer draw it. Plant-available water is FC − PWP (definitions as given by the Manitoba Agriculture soil management guide, opened 2026-12-03). Clay soils hold more total water but release it less easily; sand holds little. Per-texture numbers are NOT given here as verified: measure your own (8.3).
4. **Water is counted as depth.** 1 mm of water over 1 m² is 1 litre. A soil layer containing volumetric water fraction θ over depth D holds θ × D of water (mm when D is in mm).
5. **Sod is a root mat.** Native prairie sod resists the plough more than cultivated ground (A02 §2 principle 4: high end of the draft range). Plan on the upper allowance, shallow cut and a second pass.
6. **Breaking sod destroys the thing that held the soil.** Wind and water erosion risk is highest the first season (section 15).

## 3. Prerequisites
Measure length, mass and volume (A07); timing (A02 §4.2 pendulum or a count); area (A04); the draft and team limits in A02 §§2, 8; rainfall and ET0 figures from B03 Ch1.

## 4. Materials, tools and how to make them
**4.1 Clear jar** with straight sides and a lid (about 1 litre, glass or clear plastic). Substitute: any straight-sided vessel in which depth can be read through the side; if opaque, read by tipping out and measuring deposit (less accurate). Mark a millimetre scale on a paper strip glued or tied to the outside; scale from a ruler made in A07.
**4.2 Core tin.** A thin-walled can with both ends cut out, inside diameter D and height H measured with a ruler. A can of about 7.5 cm diameter and 10 cm height gives 442 cm³ (script T3). Sharpen the lower rim with a file so it cuts rather than crushes. Substitute: a short length of metal pipe. Drive it flush with a wooden block and mallet; never strike the tin itself (it crumples and compacts the sample).
**4.3 Balance.** Any balance calibrated against known masses (A07). Bulk density needs about ±1 g accuracy on 500-700 g.
**4.4 Drying.** Sun in a shallow tray on a clean dry day, or a pot near (not on) a fire, stirred; dry until mass stops changing between weighings 30 minutes apart. Do not char the sample (it burns off organic matter and ruins the mass). True oven drying (105 °C) is the laboratory standard; field drying will leave some water, so results are approximate.
**4.5 Infiltration ring.** A metal can or pipe 15-30 cm in diameter, about 15 cm tall, both ends open, driven 5-8 cm into the soil; a ruler or a pegged stick; a clock; water.
**4.6 Spade and soil auger substitute.** A long-handled spade; a post-hole style auger can be made from a pipe with a slot and a T handle if material allows (design not validated here).
**4.7 Sod-breaking plough.** See A02 for the plough and hitch; this chapter only decides depth and area.

## 5. Substitutions
No jar: use a bottle with the top cut off. No balance: use volume-matched comparison with a reference soil is NOT adequate for bulk density; leave that test undone and use the jar and ring tests. No clock: count seconds with a swung weight (A02 §4.2). No ring: dig a 20 cm square pit lined with wetted clay-free earth and watch the water fall, accepting poorer accuracy. Rain-gauge can for the ring if it is intact and open at both ends.

## 6. Steps (procedure for the settlement)
1. **Choose test sites.** One site per visibly different patch (colour, slope, vegetation). Record the position by pacing from a fixed marker (A04).
2. **Dig a pit** 60 cm deep and about 40 cm wide. Note the thickness and colour of the dark topsoil and the depth to any hard or gravelly layer, to wet soil or to a white salty crust (salinity is a real prairie problem; see 10 and 15).
3. **Jar test (8.1)** on topsoil and on the layer at about 40 cm.
4. **Core sample (8.2)** at 5-15 cm depth, three cores per site, averaged.
5. **Moisture and available water (8.3)** by drying a weighed sample taken at a known wet condition.
6. **Infiltration ring (8.4)**, two rings per site.
7. **Draft and area plan for sod-breaking (8.5)** for each site using A02.
8. **Write the site card** (8.6).

## 7. Drawings
Plate B03-F02 (development/illustrations/B03/): jar test settled layers with the timed readings, not to scale; parts: 1 sand layer (1 min), 2 silt layer (read at the clay boundary time), 3 clay layer and suspended fines, 4 water, 5 depth scale.

## 8. Measurements and formulas, with worked examples

### 8.1 Jar texture test
Method: fill the jar one-third with soil (large stones, roots removed, lumps crushed), add water to about three-quarters, add a small pinch of salt only if the water is soft and clay will not settle (optional, unverified). Shake hard for 2 minutes. Stand the jar on a level surface and start the clock. Read the depth of the settled layer at:
- **Reading A, 45 s to 1 min:** the settled layer is sand.
- **Reading B, clay boundary:** the layer now settled is sand + silt. Grains of 0.002 mm take 7.7 h (20 °C water) to fall 10 cm; at 10 °C, 10.1 h (script T1). The common field shortcut of 2 hours leaves in suspension grains of about 0.004 mm and below, so it slightly overstates clay and understates silt. Use 8 h at room temperature (about 20 °C) where practical; record the water temperature and the time used.
- **Reading C, next day:** total depth of everything settled.
Formulas, all in mm of deposit depth: sand % = A / C × 100; silt % = (B − A) / C × 100; clay % = (C − B) / C × 100.
**Worked example (ILLUSTRATIVE):** A = 24 mm, B = 51 mm, C = 60 mm. Sand = 24/60 = 40.0 %; silt = (51 − 24)/60 = 45.0 %; clay = (60 − 51)/60 = 15.0 %; sum 100 % (script T2).
**Table 1. Settling time through 10 cm of still water at 20 °C** (Stokes; ρs = 2650 kg/m³ assumed, ρw = 998.2, μ = 1.002 mPa·s; script T1)
| Grain diameter | Speed, mm/s | Time for 10 cm |
|---|---|---|
| 0.05 mm (sand/silt limit) | 2.25 | 45 s |
| 0.02 mm (coarse silt) | 0.36 | 4.6 min |
| 0.004 mm | about 0.014 | 2 h |
| 0.002 mm (silt/clay limit) | 0.0036 | 7.7 h |
Limits: Stokes' law assumes smooth spheres; real clay plates and organic matter settle differently, and organic matter floats. Result is a guide, not a laboratory texture. Do not classify soil into named classes from one jar; use "sandy / loamy / clayey" only. Named-class triangle not reproduced (not opened; USDA triangle copyrighted-status not checked).

### 8.2 Bulk density and porosity
Bulk density BD = dry mass / core volume (g/cm³). Core volume V = π (D/2)² H. Total porosity ≈ 1 − BD/2.65 (2.65 g/cm³ is the usual assumed particle density for mineral soil).
**Worked example:** D = 7.5 cm, H = 10 cm, V = 441.8 cm³. Dried mass 560 g gives BD = 560/441.8 = 1.27 g/cm³; porosity = 1 − 1.268/2.65 = 52.2 % (script T3).
Use: compare sites. A compacted trampled or ploughed-over layer shows a clearly higher BD than the same soil in a fence corner. Absolute thresholds that stop roots are texture-dependent and NOT given here (unverified).

### 8.3 Water content and water in the root zone
Gravimetric water content w = (wet mass − dry mass)/dry mass. Volumetric θ = w × BD.
**Worked example:** the same core weighed 715 g wet: w = (715 − 560)/560 = 27.7 %; θ = 0.277 × 1.268 = 0.351, i.e. 35.1 % by volume (script T3).
Water depth in a layer: mm = θ × D(mm). At θ = 0.351 over 300 mm: 105.3 mm (T4).
**Available water capacity (AWC)** of a root zone of depth Z: AWC = (θFC − θPWP) × Z. θFC: sample the soil two to three days after a thorough soaking and free drainage under a cover against evaporation. θPWP is hard to find without a pressure plate; a field proxy is sunflower or cereal seedlings grown in a pot until permanent wilting, then measured (method standard in soil science, not validated by this volume). If unmeasured, ask: "has this settlement a figure for FC and PWP from a reviewed source?" and mark the plan provisional.
**Worked example (ILLUSTRATIVE θFC = 0.32, θPWP = 0.14, Z = 600 mm):** AWC = 0.18 × 600 = 108 mm. A common practice is to irrigate or sow-decision at about 50 % depletion (allowable depletion fraction is crop-dependent; 50 % is UNVERIFIED here): allowable 54 mm. If today θ = 0.24, depletion = (0.32 − 0.24) × 600 = 48 mm; remaining 6 mm; at ET of 4.5 mm/day (Ch1 §8.3) that is 6/4.5 = 1.3 days before the allowance is spent (T4).
Link to Ch1: this is the soil side of the water budget; the weather side is ET0 × Kc.

### 8.4 Infiltration ring
Drive the ring 5-8 cm in; tamp earth against the outside. Fill with water to a fixed mark (say 15 cm above the soil), record level drops at 5, 10, 20, 30 and 60 min, topping up to the mark when it falls to a lower mark and noting added depth. Rate (mm/h) = 60 × Δdepth/Δtime(min). The last interval, once rate is steady, is the **steady infiltration rate**.
**Worked example (ILLUSTRATIVE cumulative drops 0, 22, 38, 63, 84, 134 mm at 0, 5, 10, 20, 30, 60 min):** rates 264, 192, 150, 126 then 100 mm/h; steady about 100 mm/h (T5). A rain or irrigation application above the steady rate runs off; applying 40 mm at 25 mm/h would take 1.6 h. Dry soil takes water faster at first than wet soil; test dry and again after a wetting. Single-ring tests overestimate rates because water spreads sideways below the ring; treat as an upper bound.
Conversion: 1 mm over 1 m² = 1 L, so 5 mm on 1000 m² is 5000 L net, before application efficiency (T5; PRINT-FIRST-STANDARD divides by efficiency to get gross).

### 8.5 Sod-breaking: draft, depth and area
Plough draft F = k_s · w · d (A02 §8.2): k_s for coarse, medium, fine soil = 3.1, 4.7, 7.1 N/cm² of cut area at about 3.2 km/h, ±40 %, with sod at the high end. w = 30.5 cm furrow width, d = depth in cm.
Team limit: sustained draft = 10-12 % of the team's total weight × 9.81 (A02 §2): 1200 kg team = 1177 N at 10 %, 1413 N at 12 %.
**Table 2. Draft for a 30.5 cm bottom, N (centre; "high" = +40 % sod allowance)** (script T6)
| Soil | 7.5 cm | 10 cm | 12 cm |
|---|---|---|---|
| Coarse | 709 (993) | 946 (1324) | 1135 (1588) |
| Medium | 1075 (1505) | 1434 (2007) | 1720 (2408) |
| Fine | 1624 (2274) | 2166 (3032) | 2599 (3638) |
**Worked example:** medium soil sod, 1200 kg team at 10 % (1177 N). Deepest cut within the limit using the high value: d = 1177 / (1.4 × 4.7 × 30.5) = 5.9 cm. So a medium-soil sod cannot be turned 10 cm deep by this team; cut shallow (about 5-6 cm), then cross-plough or harrow later. In fine-textured sod the shallow limit is smaller still.
Area per day = w (m) × v (km/h) × t (h) × FE / 10 hectares, FE field efficiency. With w = 0.305, v = 3.2, t = 6, FE = 0.6: 0.35 ha/day (T6). Consistent with the A02 check on Vol02's 0.25-0.5 ha/day. For 4 ha: about 11.4 working days, rounded up to 12 days; add rest days for the team.
Sod volume turned at 10 cm over 1 ha: 1000 m³ (T6).
**Resource-constrained (no plough, no team):** hand breaking with spade or hoe, depth 5-10 cm, in squares for a garden bed; output per person not measured here (UNVERIFIED, no source). Start with kitchen-garden size (tens of m²), not fields.

### 8.6 Site card (copy by hand)
Site / date / author; position; slope; topsoil thickness; jar A, B, C (mm), % sand-silt-clay; core D, H, V, wet g, dry g, BD, θ; ring readings and steady rate; salt crust (Y/N, where); estimated AWC (mm); sod draft estimate (N) and area/day; notes.

## 9. Inspection and tests
Repeat the jar test with a second sample; the sand % should agree within about 5 points (a rule of thumb, unvalidated). Weigh each core twice. Check the balance with a known mass before the cores. Ring tests: two rings should agree within a factor of 2 on steady rate; if not, dig a pit and look for a layer (worm holes, cracks).

## 10. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Jar water stays muddy for a day | very fine clay or organic matter | read B at 24 h and note it; do not force classification |
| Layers do not show | too little soil or poor shaking | repeat with more soil |
| Core is smeared or short | tin pushed in dry or struck | repeat; wet very dry soil a day earlier only if testing structure, not moisture |
| Dry mass keeps falling | not yet dry | keep drying and weighing |
| Dry mass of core drops with a burnt smell | charred sample | discard, resample |
| Ring leaks at the edge | rim not sealed | re-tamp or re-site |
| White crust or salty taste on surface | salinity or alkali risk | do not break more sod there until diagnosed; poor emergence is likely; specialist advice needed |
| Plough stalls | draft above team limit | reduce depth or width (A02) |
| Furrow slices not turned | too shallow or too fast | see A02 |

## 11. Conditions of use
**Standard:** all tests, three cores per site, dried to constant mass, notes on a site card.
**Resource-constrained:** jar test and one ring test only; use Ch1 for water; plan by team draft.
**Emergency (food needed this season):** break only the quickest ground (medium or coarse soil near water), shallow, and sow cereal or pulse into it (A02 §Sod notes; seed rates A02). Accept that the first crop will be poor; prepare for erosion control (leave grass strips). Do not break wet, salty or steep ground.
**Last resort:** no tools: hand-dig a small garden in the best-looking soil (dark, crumbly, free of white crust) and plant it; no test numbers can be given.

## 12. Maintenance
Re-test a field every few years; compaction and organic matter change. Keep all site cards for comparison. Keep the core tin sharp and rust free; recheck the balance each season.

## 13. Resource use
Time: jar 15 min plus waiting; core 20 min; ring 1.5 h; a drying day. People: two. Water: ring 5-10 L plus top-ups; jar under 1 L.

## 14. Environmental limits
Cold and frozen ground: no coring or ring tests; test between thaw and freeze-up. Very dry cracking clay: ring results unrepresentative. Water temperature affects settling (Table 1 at 20 °C). Stony ground: cores fail; use the pit and a bucket.

## 15. Risks
Wind and water erosion after breaking (leave sod strips across the wind; do not leave bare ground in autumn without cover; see Ch5 planned shelterbelts). Salinity. Fire on old dry sod. Draft animals overloaded at sod (A02 welfare limits). Trench or pit cave-in: keep pits under 1 m and not vertical-sided in loose soil; never work alone in a pit. Heat in drying fires: burns.

## 16. Cross-references
B03 Ch1 (water, wind, cold); A02 (plough, draft limit, seed, animals); A04 measurement; A07 units and standards; A01 water supply; A06 foundations if building (soil bearing capacity is a separate test, not covered here). Planned B03: Ch3 dryland crops and rotations, Ch4 water on the plains.

## 17. Planned B03 chapters
Unchanged from Ch1 section 17 (proposed, not owner-approved).

## 18. Sources and verification status
- Stokes settling: standard physics; constants (ρw, μ, ρs = 2650) stated from general knowledge, not re-fetched; script reproduces sand 45 s and clay 7.7 h.
- FC and PWP definitions: Manitoba Agriculture, Soil Management Guide, "Water use and moisture management", gov.mb.ca/agriculture/environment/soil-management/soil-management-guide/water-use-and-moisture-management.html, opened 2026-12-03 (via fetch summary). The page had no texture-by-texture AWC table in text (figure only), so none is given here.
- Draft constants and 10-12 % rule: A02 chapter (secondary reprint of ASAE D497.1 via Tillers International TechGuide 2G-210); not re-opened this run.
- Particle-size limits, particle density 2.65, 50 % depletion, 2-hour jar shortcut, ring methods: author's general knowledge, UNVERIFIED against an opened source.
- All site values: ILLUSTRATIVE.

## 19. Verification status summary
Arithmetic: all numbers computed by script and asserted. Source: partial (see 18). Physical test: none. Specialist review (soil scientist, agronomist): none. Print proof and paper walkthrough: not done.

## 20. Open items
Open a texture-triangle and AWC-by-texture source (Alberta Agriculture or USDA NRCS) and add a verified table; verify the sedimentation timing against a hydrometer or pipette reference; find Prairie sod-breaking depth guidance and erosion practice from an Alberta/Saskatchewan source; salinity testing methods; independent re-run of the script; build and photograph a test of the jar and ring on a real soil.
