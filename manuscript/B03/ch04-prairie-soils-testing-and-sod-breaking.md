# B03 Chapter 4: Prairie soils: testing the ground and breaking sod

Volume B03 Continental and prairie. Chapter status: complete draft, written 2026-12-05 by task T2. Not specialist-reviewed, not field-tested, no print proof. It folds in the dated draft `development/B03/B03-ch2-20261204T000000Z-prairie-soils-testing-and-sod-breaking.md`. All arithmetic was re-run on 2026-12-05 with `review/calc/B03_ch2_soil_calc.py` (every assertion passed). Anything not checked against an opened source in this run, or marked unverified in the draft, is marked `[UNVERIFIED]`; section 18 lists every such item, safety-critical first. All soil values in worked examples are ILLUSTRATIVE, not measurements of any site. Where the plains soils differ from the local knowledge of the people who have farmed or grazed the ground for generations, prefer theirs.

## Purpose and when to use this chapter

Use this chapter before committing a team, seed and a season to a piece of ground. It lets a household judge the soil with a jar, a tin, a scale, a ruler, a clock and fire or sun for drying:

1. what it is made of (texture: sandy, loamy or clayey);
2. how tight it is (bulk density and porosity);
3. how much water it can hold for a crop (available water);
4. how fast water soaks in (infiltration);
5. whether it carries salt (recognition and avoidance only);
6. whether a given team can break the sod, how deep, and how much it will finish per day; and
7. how to put in a first crop on new ground without wrecking the soil.

The prairie's dark topsoil is among the richest on earth and also among the most easily lost. Breaking sod destroys the root mat that held it. The first season is the most dangerous for erosion, and the work is large. Do the tests first; they cost a day and can save a season.

## 1. Safety warnings (read first)

1. **Never work alone in a pit, and keep test pits under 1 m deep with sloping, not vertical, sides in loose soil.** Dry sandy soil and wet soil both cave without warning, and a face one metre high is heavy enough to trap and suffocate an adult. Do not stand below the edge of an undercut face. For anything deeper than 1 m (wells, cellars, foundations), do not follow this chapter; use A01 ch 2 (well and pit safety) and chapter 6 of this volume.
2. **Do not break sod with a team heavier than the load permits, and stop at the first sign of distress.** Sod is the hardest ploughing on the prairie. An overloaded horse or ox goes lame or collapses in the heat. Use the team limit of section 8.5, rest the team every hour or so, and give water. Welfare limits: A02 (library v02 c5).
3. **Do not break wet, salty or steep ground.** Wet sod smears and bakes into clods, salty ground gives a crop that does not emerge, and steep ground erodes into gullies in the first big rain. See sections 10 and 14.
4. **Fire runs in old dry sod.** Do not burn off thatch, or run a fire at the edge of a ploughed strip, in dry wind. Prairie grass fire is covered in chapter 9. Do not drying-fire a soil sample in or near standing grass.
5. **The drying fire burns.** Dry soil samples in the sun or in a pot near, not on, a fire; stir with a stick; use gloves or a cloth on the pot. Do not char the sample (it ruins the test and gives off fumes).
6. **Do not drink, and do not feed to stock, water from a pit or ring test, or water that has stood on a white crust.** Salty and alkaline water causes sickness in people and stock. Test-water that you have brought is only for the test.
7. **Soil tests tell you about the soil, not about whether a building will stand on it.** The soil bearing capacity for a foundation is a separate test not covered here; where a house, a cellar or a heavy wall is to be built on soil you have tested, use A06 (library v06 c2) and expect that this chapter's numbers do not apply. If an error would drop a structure, do not build.
8. **Wind and water erosion are the first season's killers of the farm.** Leave strips of sod across the wind, do not leave bare ground over a winter without cover, and read section 15 before you break more than a garden.

## 2. Prerequisites and cross-references

- This volume: ch 3 (seasonal budgets: rain, ET0, frost; the water side of the soil water budget), ch 5 (crops and rotations, which uses these results), ch 6 (water: ponds, dugouts, wells), ch 9 (fire and wind), ch 10 (settlement siting), ch 12 (site card, repeated in print-ready form).
- A volumes: A07 ch 4 (units: length, mass and volume), A07 ch 1 (how far to trust one test), A01 ch 2 (pit safety), A02 library chapters v02 c1 (gardening and seeds), v02 c2 (grains), v02 c6 (soil), and the draft-power and ploughing material in A02 (referred to by the draft as sections 2 and 8; not re-opened in this run); A04 library v04 c1 (hand tools); A06 library v06 c2 (masonry and earth).
- Skills: weigh with a balance; time with a count or a swung weight; measure area by pacing; keep a card for each site.

## 3. Principles

1. **Texture is the proportion of sand, silt and clay.** Sand grains are the largest (conventionally 0.05 to 2 mm), silt 0.002 to 0.05 mm, clay below 0.002 mm (standard soil-science limits, stated from general knowledge `[UNVERIFIED]`).
2. **Grains settle in still water at a speed set by size.** Stokes' law: v = g (rho_s - rho_w) d^2 / (18 mu). Because speed goes with the square of diameter, sand drops in under a minute, silt in minutes to hours, clay in many hours. That turns a jar into a sorting instrument (section 8.1).
3. **Soil holds water between two limits.** Field capacity (FC) is what remains after free drainage; permanent wilting point (PWP) is where plants can no longer draw it. Plant-available water is FC minus PWP (definitions as given in the Manitoba Agriculture soil management guide, per the draft, not re-opened). Clay soils hold more total water but release it less easily; sand holds little. Per-texture numbers are not given here as verified: measure your own (8.3).
4. **Water is counted as depth.** 1 mm over 1 m2 is 1 L. A soil layer with volumetric water fraction theta over depth D holds theta x D of water, in mm when D is in mm.
5. **Sod is a root mat.** Native prairie sod resists the plough more than cultivated ground (the A02 draft-power material puts sod at the high end of the draft range). Plan on the upper allowance, a shallow cut and a second pass.
6. **Breaking sod destroys the thing that held the soil.** Erosion risk is highest the first season (section 15).

## 4. Materials and tools, with local substitutes and how to make them

**4.1 Clear jar** with straight sides and a lid, about 1 litre, glass or clear plastic. Substitute: any straight-sided vessel in which depth can be read through the side; a bottle with the top cut off. If opaque, read by tipping out and measuring the deposit (less accurate). Mark a millimetre scale on a paper strip glued or tied to the outside, from a ruler made per A07.

**4.2 Core tin.** A thin-walled can with both ends cut out; measure inside diameter D and height H with a ruler. A can of about 7.5 cm diameter and 10 cm height gives 442 cm3 (script). Sharpen the lower rim with a file so it cuts rather than crushes. Substitute: a short length of metal pipe. Drive it flush with a wooden block and mallet; never strike the tin itself (it crumples and compacts the sample).

**4.3 Balance.** Any balance calibrated against known masses (A07). Bulk density needs about plus or minus 1 g accuracy on 500 to 700 g. No balance: leave bulk density undone; comparison against a reference soil by volume is not adequate. Use the jar and ring tests instead.

**4.4 Drying.** Sun in a shallow tray on a clean dry day, or a pot near (not on) a fire, stirred; dry until the mass stops changing between weighings 30 minutes apart. Do not char the sample. True oven drying at 105 C is the laboratory standard; field drying leaves some water, so results are approximate.

**4.5 Infiltration ring.** A metal can or pipe 15 to 30 cm in diameter, about 15 cm tall, open at both ends, driven 5 to 8 cm into the soil; a ruler or a pegged stick; a clock; water. Substitute: an intact open-ended rain-gauge can. No ring: dig a 20 cm square pit lined with wetted clay-free earth and watch the water fall, accepting poorer accuracy.

**4.6 Spade and soil auger substitute.** A long-handled spade; a post-hole-style auger can be made from a pipe with a slot and a T handle if material allows (design not validated).

**4.7 Sod-breaking plough.** See A02 for the plough and hitch; this chapter only decides depth and area. Hand tools: spade, hoe, sod knife (A04 library v04 c1).

**4.8 Hand-feel test, no tools at all.** Rub a moist pinch of soil between finger and thumb. Gritty and falls apart is sandy; smooth, floury and forms a weak ribbon is loamy or silty; sticky, shiny when smeared and rolls into a long thin thread that holds is clayey. This is a quick screen only `[UNVERIFIED]` against a classification chart; use it to choose where to put the jar test, not to replace it.

## 5. Region-specific data

Plains soils vary on short distances. Rules of thumb, `[UNVERIFIED]` and to be replaced by local knowledge:

| What you see | What it often means | Do |
|---|---|---|
| Dark topsoil, crumbly, thick (more than 20 cm) | rich, organic-rich ground | best choice for first crops |
| Pale topsoil, thin | less organic matter, drier or more eroded ground | expect lower yield; protect from wind |
| Grass strongly green in a dry year in a hollow | extra water; may be wet or saline in spring | test before breaking |
| White crust or bare patches in a wet low spot | salt | section 10; avoid |
| Gravel or cobbles near the surface | stony ground; cores fail | pit and bucket |
| Cracks that open wide in dry weather | clay that swells and shrinks | heavy ground, high draft, late to dry |
| Sand ridge, blowing | sand; erodes in wind | leave in grass; do not break |
| Water in the pit at 60 cm | high water table | not for roots; see chapter 6 |

Draft constants, for a 30.5 cm furrow, are in section 8.5. Sod breaking is done where your own team and plough fit; the draft constants are from the A02 reprint of an agricultural engineering standard, not re-opened `[UNVERIFIED]`.

## 6. Steps

**Standard variant (all tests, three cores per site).**

1. **Choose test sites.** One site per visibly different patch (colour, slope, vegetation). Record the position by pacing from a fixed marker (A07 ch 5, surveying; A04 measurement).
2. **Dig a pit** 60 cm deep and about 40 cm wide, with a sloping side, and not alone. Note the thickness and colour of the dark topsoil and the depth to any hard or gravelly layer, to wet soil or to a white salty crust.
3. **Jar test (8.1)** on topsoil and on the layer at about 40 cm.
4. **Core sample (8.2)** at 5 to 15 cm depth, three cores per site, averaged.
5. **Moisture and available water (8.3)** by drying a weighed sample taken at a known wet condition.
6. **Infiltration ring (8.4)**, two rings per site.
7. **Draft and area plan for sod-breaking (8.5)** for each site, using A02.
8. **Write the site card (8.6).**
9. **Choose, rank and fill in the breaking plan (section 9).** Break the best ground first.

**Resource-constrained variant.** Jar test and one ring test only; use chapter 3 for water; plan by team draft only. Hand-feel test to choose where.

**Emergency variant (food needed this season).** Break only the quickest ground: medium or coarse soil near water, shallow, and sow cereal or a pulse into it (A02; seed rates in A02). Accept that the first crop will be poor. Prepare for erosion control (leave grass strips). Do not break wet, salty or steep ground.

**Last resort (no tools).** Hand-dig a small garden in the best-looking soil (dark, crumbly, free of white crust) and plant it; no test numbers can be given.

## 7. Seasonal calendar for soil work

Table 1. Soil work through the plains year (central Alberta, 52 degrees N, `[UNVERIFIED]` dates; use your own record and local knowledge)

| Months | Condition | Work |
|---|---|---|
| Nov to Mar | Ground frozen under snow | No coring or ring tests. Plan; read site cards; mark the fields on the map |
| Apr | Thaw; wet and soft | Do not drive a team on soft ground; wait for it to be workable; look for flooded and salt-wet hollows (pit tests when thawed) |
| May | Soil workable | Tests (jar, core, ring); decide the fields; sow into already-broken ground |
| Late May to June | Grass growing strongly, ground moist | Traditional time to break sod `[UNVERIFIED]`: roots rot and the sod rots through the summer; break shallow |
| July | Hot | Breaking possible only early in the day; stock overheats; do not break dry cracked clay |
| Aug | Dry | Back-set (cross-plough) the broken sod at the end of summer `[UNVERIFIED]`; seed autumn crops if suitable |
| Sep to Oct | Cool | Harvest; test again; leave strips; do not leave a bare broken field into winter without cover |

## 8. Measurements and formulas, with worked examples

### 8.1 Jar texture test

Method. Fill the jar one third with soil (large stones and roots removed, lumps crushed), add water to about three quarters, and shake hard for 2 minutes. Stand the jar on a level surface and start the clock. (The draft suggested a small pinch of salt only if the water is soft and the clay will not settle; this is optional and `[UNVERIFIED]`, and do not use it where salinity is in question.) Read the depth of the settled layer at:

- **Reading A, 45 s to 1 min:** the settled layer is sand.
- **Reading B, the clay boundary:** the layer now settled is sand plus silt. Grains of 0.002 mm take 7.7 h in 20 C water to fall 10 cm, and 10.1 h at 10 C (script). The common field shortcut of 2 hours leaves in suspension grains of about 0.004 mm and below, so it slightly overstates clay and understates silt. Use 8 h at room temperature (about 20 C) where practical; record the water temperature and the time used.
- **Reading C, next day:** the total depth of everything settled.

Formulas, all in mm of deposit depth: sand % = A / C x 100; silt % = (B - A) / C x 100; clay % = (C - B) / C x 100.

**Worked example (ILLUSTRATIVE).** A = 24 mm, B = 51 mm, C = 60 mm. Sand = 24 / 60 = 40.0 %; silt = (51 - 24) / 60 = 45.0 %; clay = (60 - 51) / 60 = 15.0 %; sum 100 % (script).

Table 2. Settling time through 10 cm of still water at 20 C (Stokes; particle density 2650 kg/m3 assumed, water 998.2 kg/m3, viscosity 1.002 mPa s; script)

| Grain diameter | Speed, mm/s | Time for 10 cm |
|---|---|---|
| 0.05 mm (sand/silt limit) | 2.25 | 45 s |
| 0.02 mm (coarse silt) | 0.36 | 4.6 min |
| 0.004 mm | about 0.014 | 2 h |
| 0.002 mm (silt/clay limit) | 0.0036 | 7.7 h |

Limits. Stokes' law assumes smooth spheres; real clay plates and organic matter settle differently, and organic matter floats. The result is a guide, not a laboratory texture. Do not classify the soil into named classes from one jar; say only "sandy", "loamy" or "clayey". The named-class triangle is not reproduced here (not opened; copyright status not checked).

### 8.2 Bulk density and porosity

Bulk density BD = dry mass / core volume (g/cm3). Core volume V = pi (D/2)^2 H. Total porosity is about 1 - BD/2.65, where 2.65 g/cm3 is the usual assumed particle density for mineral soil `[UNVERIFIED]`.

**Worked example.** D = 7.5 cm, H = 10 cm: V = 3.1416 x 3.75^2 x 10 = 3.1416 x 14.0625 x 10 = 441.8 cm3. A dried mass of 560 g gives BD = 560 / 441.8 = 1.27 g/cm3; porosity = 1 - 1.268 / 2.65 = 52.2 % (script).

Use: compare sites. A compacted, trampled or over-ploughed layer shows a clearly higher BD than the same soil in a fence corner. Absolute thresholds that stop roots are texture-dependent and are not given `[UNVERIFIED]`.

### 8.3 Water content and water in the root zone

Gravimetric water content w = (wet mass - dry mass) / dry mass. Volumetric theta = w x BD.

**Worked example.** The same core weighed 715 g wet: w = (715 - 560) / 560 = 27.7 %; theta = 0.277 x 1.268 = 0.351, that is 35.1 % by volume (script). Water depth in a layer: mm = theta x D (mm). At theta = 0.351 over 300 mm: 105.3 mm. At theta = 0.12 over 300 mm: 36.0 mm.

**Available water capacity (AWC)** of a root zone of depth Z: AWC = (theta_FC - theta_PWP) x Z. To find theta_FC, sample the soil two to three days after a thorough soaking and free drainage under a cover against evaporation. theta_PWP is hard to find without a pressure plate; a field proxy is cereal or sunflower seedlings grown in a pot until permanent wilting, then a soil sample measured (a standard soil-science method, not validated by this volume). If unmeasured, mark the plan provisional.

**Worked example (ILLUSTRATIVE theta_FC = 0.32, theta_PWP = 0.14, Z = 600 mm).** AWC = 0.18 x 600 = 108 mm. A common practice is to irrigate, or decide on sowing, at about 50 % depletion; the allowable fraction is crop-dependent and 50 % is `[UNVERIFIED]`: allowable 54 mm. If today theta = 0.24, depletion = (0.32 - 0.24) x 600 = 48 mm; remaining 6 mm. At an ET of 4.5 mm/day (chapter 3, section 8.3; the July ET0 there is 4.89 mm/day) that is 6 / 4.5 = 1.3 days before the allowance is spent (script).

This is the soil side of the water budget; the weather side is ET0 x Kc in chapter 3.

### 8.4 Infiltration ring

Drive the ring 5 to 8 cm in and tamp earth against the outside. Fill with water to a fixed mark (say 15 cm above the soil). Record the level drops at 5, 10, 20, 30 and 60 minutes, topping up to the mark when it falls to a lower mark and noting the added depth. Rate (mm/h) = 60 x depth drop / time interval in minutes. The last interval, once the rate is steady, is the steady infiltration rate.

**Worked example (ILLUSTRATIVE cumulative drops 0, 22, 38, 63, 84, 134 mm at 0, 5, 10, 20, 30, 60 min).**

| Interval, min | Drop, mm | Rate, mm/h |
|---|---|---|
| 0 to 5 | 22 | 264 |
| 5 to 10 | 16 | 192 |
| 10 to 20 | 25 | 150 |
| 20 to 30 | 21 | 126 |
| 30 to 60 | 50 | 100 |

The steady rate is about 100 mm/h (script). A rain or irrigation application above the steady rate runs off. Applying 40 mm at 25 mm/h would take 1.6 h. Dry soil takes water faster at first than wet soil: test dry and again after a wetting. A single-ring test overestimates rates because water spreads sideways below the ring; treat it as an upper bound.

Conversion: 1 mm over 1 m2 is 1 L, so 5 mm on 1000 m2 is 5000 L net, before application efficiency (divide by efficiency to get gross).

### 8.5 Sod-breaking: draft, depth and area

Plough draft F = k_s x w x d (from the A02 draft-power material). k_s for coarse, medium and fine soil is 3.1, 4.7 and 7.1 N per cm2 of cut area at about 3.2 km/h, plus or minus 40 %, with sod at the high end. w = 30.5 cm furrow width and d = depth in cm. The numbers are the draft's reading of an agricultural engineering standard through the A02 chapter `[UNVERIFIED]`, not re-opened.

Team limit: sustained draft = 10 to 12 % of the team's total weight x 9.81. A 1200 kg team gives 1177 N at 10 % and 1413 N at 12 % (script; 1000 kg: 981 and 1177 N; 1400 kg: 1373 and 1648 N).

Table 3. Draft for a 30.5 cm bottom, N (centre; "high" in brackets is +40 % sod allowance; script)

| Soil | 7.5 cm | 10 cm | 12 cm |
|---|---|---|---|
| Coarse | 709 (993) | 946 (1324) | 1135 (1588) |
| Medium | 1075 (1505) | 1434 (2007) | 1720 (2408) |
| Fine | 1624 (2274) | 2166 (3032) | 2599 (3638) |

**Worked example.** Medium soil sod, 1200 kg team at 10 % (1177 N). Deepest cut within the limit, using the high value: d = 1177 / (1.4 x 4.7 x 30.5) = 1177 / 200.7 = 5.9 cm. So a medium-soil sod cannot be turned 10 cm deep by this team; cut shallow, about 5 to 6 cm, and cross-plough or harrow later. In fine-textured sod the limit is smaller still: 1177 / (1.4 x 7.1 x 30.5) = 3.9 cm.

**What the arithmetic cannot tell you.** The team limit is a planning figure, not the animal's condition on the day. Heat, flies, sore shoulders, wet ground, a poorly set plough or a hidden boulder all change the pull. Watch the animals, not the table. A team that stops, sweats heavily, breathes hard or lags is overloaded: stop.

Area per day = w (m) x v (km/h) x t (h) x FE / 10 hectares, with FE the field efficiency. With w = 0.305, v = 3.2, t = 6 and FE = 0.6: 0.305 x 3.2 x 6 x 0.6 / 10 = 0.35 ha/day (script). This is consistent with the A02 check of 0.25 to 0.5 ha/day. For 4 ha: 4 / 0.351 = 11.4 working days, rounded up to 12; add rest days for the team. Sod volume turned at 10 cm over 1 ha: 1000 m3.

**Resource-constrained (no plough, no team).** Hand-break with spade or hoe, depth 5 to 10 cm, in squares for a garden bed. Output per person is not measured here `[UNVERIFIED]`. Start with a kitchen garden of tens of square metres, not fields.

### 8.6 Site card (copy by hand)

Site / date / author; position (paces from marker); slope; topsoil thickness; jar A, B, C (mm) and per cent sand-silt-clay; core D, H, V, wet g, dry g, BD, theta; ring readings and steady rate; salt crust (yes or no, where); estimated AWC (mm); sod draft estimate (N) and area per day; notes. Repeated full-size in chapter 12.

## 9. Breaking sod without wrecking the soil: the plan

This section turns the tests into a decision. It is the draft's content on erosion and the emergency plan combined; numbers are the draft's.

1. **Rank the sites.** Best: medium or loamy ground, thick dark topsoil, steady infiltration, no crust, near water, on a gentle slope. Poor: sand (blows), heavy clay (high draft), salty low spots, steep slopes.
2. **Break the fields in strips across the prevailing wind** (strips of ploughed ground separated by strips of untouched sod, 10 to 20 m wide `[UNVERIFIED]`); the sod strip slows the wind and catches blown soil. Plough across the slope, not up and down.
3. **Cut shallow:** 5 to 6 cm in sod with a 1200 kg team. Turn it grass-side down and flat. Roll or press the furrow where possible to close air gaps.
4. **Time:** late spring and early summer while the ground is moist (Table 1). Do not break in dry summer or in autumn.
5. **Cross-plough or back-set** in late summer, 2 to 3 cm deeper, or work with a harrow, so the rotted sod is mixed.
6. **First crop on new ground:** the aim is a modest crop and a good seedbed. Options named in the draft's emergency variant are cereal or a pulse (seed rates and varieties: A02 and chapter 5 of this volume). Potatoes or a hoed row crop are traditionally put into fresh sod because they need no fine seedbed `[UNVERIFIED]`. The first crop will be poor.
7. **Leave grass strips and borders** until the second year; keep a fire guard (chapter 9) across the broken field's edge.
8. **Keep a record** of the date broken, depth, area, and yield. Use it in chapter 5 for rotations.

Breaking only what you can protect and seed in the same year is better than a large, bare field. Total area should match the water you can count on (chapter 3, section 8.7) and the labour you have (section 8.5).

## 10. Hazards and warnings

**Salinity.** A white crust or a salty taste on the surface, bare or stunted patches in a low wet place, and poor, patchy emergence all suggest salt. Salt in prairie soils is a real problem: low spots and the edges of sloughs concentrate it as water evaporates. What to do: do not break more sod there until the cause is known; mark the patch on the site card; keep stock off it. A simple recognition list is all this chapter gives; a salinity test method (for example, comparing crop emergence in a pot of the soil with pots of known-good soil, or an electrical test from a meter) needs a local source `[UNVERIFIED]` and, where possible, specialist advice. Do not apply a cure from this book without a local check.

**Compaction.** Heavy teams on wet ground make a hard layer that roots and water do not pass. Sign: BD clearly higher than the same soil at a fence corner; water sits on the surface after rain. What to do: do not drive on wet ground; in a first season do the breaking early and carefully.

**Erosion.** After breaking, bare soil blows in wind (dust storms) and washes in heavy rain (rills and gullies). What kills the farm is that the first season's dark topsoil moves in a week. Signs: dust on the horizon, small drifts at fences, rills a few centimetres deep. What to do: strips; cross-slope work; stubble or straw cover; do not leave bare fields over a winter; chapter 10 (shelterbelts).

**Grass fire on old dry sod.** Chapter 9.

**Pit and trench cave-in.** Section 1, item 1.

**Heat and team overload.** Section 8.5; A02.

## 11. Inspection and tests

- Repeat the jar test with a second sample; the sand % should agree within about 5 points `[UNVERIFIED]` rule of thumb.
- Weigh each core twice. Check the balance with a known mass before the cores.
- Two rings should agree within a factor of 2 on the steady rate; if not, dig a pit and look for a layer (worm holes, cracks).
- After breaking, walk the field after the first heavy rain and look for rills, ponding and washed-out strips; record and fix.
- Re-test a field every few years, and keep every site card for comparison.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Jar water stays muddy for a day | very fine clay or organic matter | read B at 24 h and note it; do not force classification |
| Layers do not show | too little soil or poor shaking | repeat with more soil |
| Core is smeared or short | tin pushed in dry or struck | repeat; wet very dry soil a day earlier only if testing structure, not moisture |
| Dry mass keeps falling | not yet dry | keep drying and weighing |
| Dry mass drops with a burnt smell | charred sample | discard, resample |
| Ring leaks at the edge | rim not sealed | re-tamp or re-site |
| White crust or salty taste on surface | salinity or alkali risk | do not break more sod there until diagnosed; poor emergence likely; specialist advice |
| Plough stalls | draft above team limit | reduce depth or width (A02) |
| Furrow slices not turned | too shallow or too fast | see A02 |
| Sod slices dry out and do not rot | too dry, or too thick | break earlier in moist weather; cut shallower; cross-plough |
| New field blows after planting | bare ground, no strips | straw cover, strips, shelter; reseed |
| Crop emerges thin in patches | salt, compaction or poor seedbed | map patches; test; fix the seedbed |

## 13. Maintenance

Re-test a field every few years; compaction and organic matter change. Keep all site cards. Keep the core tin sharp and rust free; recheck the balance each season; keep spades and plough points sharp (A04 library v04 c1).

## 14. Resource use and limits

Time: jar 15 min plus waiting; core 20 min; ring 1.5 h; a drying day. People: two. Water: ring 5 to 10 L plus top-ups; jar under 1 L.

Limits. Cold and frozen ground: no coring or ring tests; test between thaw and freeze-up. Very dry cracking clay: ring results are unrepresentative. Water temperature affects settling (Table 2 is at 20 C). Stony ground: cores fail; use the pit and a bucket. Steep ground: do not break it.

## 15. Risks (summary)

Wind and water erosion after breaking; salinity; fire on old dry sod; draft animals overloaded on sod; pit cave-in (never alone, under 1 m); burns from drying fires; a field larger than the water, seed or labour can carry.

## 16. Quick-reference table (one page, printable)

| Item | Rule or value |
|---|---|
| Sand, silt, clay limits | 0.05 to 2 mm, 0.002 to 0.05 mm, below 0.002 mm `[UNVERIFIED]` |
| Jar readings | A 45 s to 1 min; B about 8 h at 20 C; C next day |
| Formulas | sand A/C; silt (B-A)/C; clay (C-B)/C |
| Settle times, 10 cm at 20 C | 0.05 mm 45 s; 0.02 mm 4.6 min; 0.004 mm 2 h; 0.002 mm 7.7 h |
| Core volume | pi (D/2)^2 H; 7.5 x 10 cm tin = 442 cm3 |
| BD | dry mass / V; 560 g gives 1.27 g/cm3 |
| Porosity | 1 - BD/2.65 |
| Volumetric water | theta = w x BD |
| AWC | (theta_FC - theta_PWP) x Z |
| Infiltration | rate mm/h = 60 x drop / min |
| Draft | F = k_s x 30.5 x d; k_s 3.1, 4.7, 7.1 N/cm2 |
| Team limit | 10 to 12 % of team weight x 9.81 |
| 1200 kg team, medium sod | 1177 N; deepest cut 5.9 cm |
| Area/day | 0.305 x 3.2 x 6 x 0.6 / 10 = 0.35 ha |
| Pit | under 1 m, sloped sides, never alone |
| Do not break | wet, salty, steep or sandy ground |
| Strips | break in strips across the wind |

## 17. Cross-references by volume and chapter

- B03: ch 3 (ET0, rain, frost; section 8.3 and 8.7 there), ch 5 (crops, rotations and seed), ch 6 (water supply for the field), ch 9 (fire, wind), ch 10 (shelterbelts and siting), ch 12 (printable site card and blank forms).
- A01 ch 2 (pit and well safety); A07 ch 1, 4, 5 (error, units, surveying); A02 library v02 c1, c2, c6 and the A02 draft-power and ploughing material; A04 library v04 c1; A06 library v06 c2 (soil bearing is not covered here).
- Other B volumes: B02 (forest soils differ: do not apply the sod rules); B08 (dry country: irrigation and salt on a larger scale).

## 18. Figure list

- Figure 4.1. Jar test: a straight-sided jar in side view showing four settled layers from the bottom: sand (labelled "1 min"), silt (labelled "read at about 8 h"), clay and suspended fines, water above; a millimetre scale down the side with readings A, B and C marked by arrows; times written at each layer.
- Figure 4.2. Soil texture by feel: three hands in plan view, each holding a moist pinch of soil between finger and thumb: sandy (grains falling out), loamy (a short broken ribbon) and clayey (a long, smooth ribbon). Captions beneath.
- Figure 4.3. Core tin and infiltration ring: a tin driven into the ground with a wooden block above it; a ring in the ground with water to a mark and a ruler stuck in the ground beside it. Dimensions marked.
- Figure 4.4. Sod-breaking furrow: a plough section through the furrow showing the cut slice turned grass-side down, with the 5 to 6 cm depth labelled and the 30.5 cm width labelled.
- Figure 4.5. Strips across the wind: a plan view of a field with alternating bands of broken ground and untouched sod 10 to 20 m wide, an arrow showing the wind direction across the strips, and a slope line showing the plough across the slope.
- Figure 4.6. Salinity patches: a plan view of a low hollow with a pale ring around bare ground and stunted crop, labelled "white crust, do not break, mark on card".
- Figure 4.7. Site card: a full-page blank form as in section 8.6.

## 19. Sources and verification notes

Sources per the draft's list, none re-opened in this run:

- Stokes settling: standard physics; constants (water density, viscosity, particle density 2650) from general knowledge; the script reproduces the 45 s sand and 7.7 h clay times (re-run 2026-12-05, all assertions passed).
- FC and PWP definitions: Manitoba Agriculture, Soil Management Guide, "Water use and moisture management", gov.mb.ca/agriculture/environment/soil-management/soil-management-guide/water-use-and-moisture-management.html, opened 2026-12-03 by the draft. The page had no texture-by-texture AWC table in text, so none is given here.
- Draft constants and the 10 to 12 % team rule: the A02 draft-power chapter (a secondary reprint of ASAE D497.1 via a Tillers International TechGuide), not re-opened.
- Particle-size limits, particle density 2.65, 50 % depletion, the 2 hour shortcut, ring methods: general knowledge, not checked against an opened source.
- All site values: ILLUSTRATIVE.

Items marked `[UNVERIFIED]` (every one, safety-critical first):

1. (Safety-critical) Pit depth and slope limits (under 1 m, sloped sides, never alone) are a precaution rule from this run, not a tested standard; for deeper work follow A01 ch 2.
2. (Safety-critical) Team draft limit of 10 to 12 % of team weight and the +40 % sod allowance, via the A02 reprint; animals can be overloaded by the table's figures on a bad day.
3. (Safety-critical) Salt and alkali recognition signs and the instruction to keep stock and people off salty water; no salinity test method is given, and none is validated.
4. (Safety-critical) Sod-breaking on steep or sandy ground: the "do not break" list is a caution, not a measured slope or sand limit.
5. Draft constants k_s (3.1, 4.7, 7.1 N/cm2) and the plough width and speed assumptions.
6. Particle-size limits; particle density 2.65 g/cm3.
7. The hand-feel test ranking.
8. The 50 % depletion rule; the 2-hour jar shortcut; the 5-point repeat agreement.
9. The optional pinch of salt in the jar test.
10. Break-in-strips width (10 to 20 m); traditional timing of sod breaking (late May to June) and back-setting (late summer); potatoes or a row crop in fresh sod.
11. Hand-breaking output per person (none given).
12. Rules of thumb in the region data table of section 5.
13. All soil values are ILLUSTRATIVE.

Open items for the verifier task: a verified texture triangle and AWC by texture (Alberta Agriculture or USDA NRCS); a hydrometer or pipette check of the settling times; Alberta or Saskatchewan sod-breaking depth guidance and erosion practice; a salinity test method; independent re-run of the script; build and photograph a jar and ring test on a real soil; a soil scientist and an agronomist to review.

Inconsistencies found in the draft: the draft's section 8.5 says "area per day ... 0.35 ha/day" and "4 ha: about 11.4 working days, rounded up to 12 days", which agree; its section 3 cites "A02 section 4.2" for a pendulum and "A02 sections 2 and 8" for draft constants, which are not the final A02 numbering (A02 has no fixed plan yet, so those references are retained as descriptions only).

## Chapter summary

Test before you break: a jar, a tin, a ring and a site card cost a day. Break only the best, moist, gentle ground, in strips across the wind, shallow (5 to 6 cm for a 1200 kg team in medium sod), and leave grass strips. Never work alone in a pit. Keep off salt and sand. The team's strength, not the table, sets how much you do in a day.
