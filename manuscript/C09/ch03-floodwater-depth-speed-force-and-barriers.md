# C09 Chapter 3: Floodwater: depth, speed, force and barriers

Volume C09. Status: DRAFT, folded into the manuscript from `development/C09/C09-ch1-20261203T194216Z-floodwater-depth-speed-force-and-barriers.md` (original kept unedited) by task T4 on 2026-12-05. Nothing was removed from the draft's text. The notes below were added; the draft's own verification labels (SOURCE-READ, SCRIPT-CHECKED, UNVERIFIED, ASSUMED) are unchanged.

**Safety page, read first.** The draft's own risk statement, repeated here:

Drowning and electrocution lead the list. Cold water shock and hypothermia need A01/B01 cold chapters. Contaminated floodwater (sewage, fuel, chemicals) is a major health risk not treated here and needs public-health and specialist review. A structural or civil engineer should review any use of the section 12 barrier numbers for a wall that a life depends on. Swiftwater rescue needs trained teams. Every number marked ASSUMED here is a planning guess to be replaced after field tests: float factor 0.85, μ = 0.3, bulk density 1600, bag fill volume, labour rates, 0.6 m barrier limit, drag coefficient.

**Cross-references by volume and chapter.** A01 ch 2-4 (water, shelter); A06 (Vol 6) and A07 ch 1 (timber checks, measurement); C09 ch 2 (immediate response); C09 ch 4 (rain gauge and trigger levels); C09 ch 5 (after the flood); C09 ch 7 (barriers in practice); C09 ch 9 (surge); B10 (coastal); C11 ch 3 (contaminated water); C13 (compound events).

**Time ordering.** First hour: sections 9 and 13 (people and crossing limits) and 12 (let-water-in decision). First day: section 8 (measure) and 10 (flood log). First week: section 11 and 12 (forces and barriers).

**Calculation check.** `review/calc/C09_flood_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly.

## Original draft header

Additive draft, UTC 2026-12-03. Volume C09 (Flooding and sea-level rise). Status: DRAFT. Arithmetic checked by script (review/calc/C09_flood_calc.py, output C09_flood_calc.out.txt) and key numbers re-derived by hand (section 21). Sources were read as web pages on 2026-12-03 (section 21); none is a primary engineering code except the UK FD2320 note, which was read in full. No field test, no structural, hydrology or health review. Do not treat any threshold here as a guarantee of safety.
Cross-references: A01 water, shelter, sanitation chapters (development/core/A01-*, development/A01/); A06 Ch1 (development/A06/) for timber/beam checks and the water continuity note (core/A06-stage09); A07 Ch1A for measuring time and mass without instruments; B05 Ch1 and B11 Ch1 for tanks, bleach dosing and roof catchment; B10 Ch1 for tide timing and the inverse barometer (sea level effects); C05 Ch1 (ash, a similar "load, then clear" logic); C13 (compound events, not yet developed). Where a figure here depends on another chapter's unverified constant, that chapter's caveat applies.
Scope: FLOODWATER ON LAND, at the scale of a household, street or small catchment: measuring it, judging when it is dangerous to people and vehicles, forces on doors, walls and tanks, short-term barriers, and sea-level geometry. It does NOT cover dam failure engineering, tsunami, flash-flood forecasting from rainfall, flood-water disease and contamination treatment, or long-term embankment design. Those are listed in section 20. If water is rising fast and you can leave on foot to higher ground, leaving comes before everything in this chapter.

## 1. Purpose
Floods kill mainly by drowning, usually when people walk or drive into water that looks shallower or slower than it is. This chapter gives a reader with a stick, a watch and a tape a way to (a) turn depth and speed into a hazard class, (b) measure both with homemade tools, (c) tell how fast a river is rising and when it will reach a known level, (d) estimate the force of standing water on a door, wall, tank or sandbag barrier, and (e) decide, from numbers, whether to hold the water out, let it in under control, or leave. It also shows the plain geometry behind "a metre of sea-level rise": how far inland the sea moves on a given slope.

## 2. Principles
1. **Pressure grows with depth: p = ρ g h.** Fresh water ρ = 1000 kg/m³, seawater about 1025 kg/m³ (ASSUMED typical), g = 9.80665 m/s². Pressure is 9.81 kPa per metre of depth, which matches FEMA's table value of 62.4 lb/ft² per foot [S4] (62.4 lb/ft² × 47.88 Pa per lb/ft² ÷ 0.3048 m per ft = 9.80 kPa per m; script).
2. **Force on a vertical surface grows with depth squared.** Force per metre of width F = ½ ρ g h², acting one third of the depth above the bottom. Doubling depth quadruples force.
3. **Depth and speed both matter.** The UK Flood Hazard Rating combines them: HR = d × (v + 0.5) + DF, where d is depth (m), v speed (m/s) and DF a debris factor [S1]. Two feet of still water and one foot of fast water can be equally dangerous.
4. **Water floats things.** Uplift = ρ g × displaced volume. An empty tank, a sealed basement slab or a car floats once displaced water weighs more than the object.
5. **Small head, big stakes: a sealed building can fail.** FEMA does not recommend dry floodproofing where base-flood depth exceeds 3 feet (about 0.9 m) [S3a] and warns that if design loads are exceeded walls may collapse, floors buckle and the structure may float, possibly doing more damage than the flood itself would have [S3b]. That is why section 12 includes a "let water in" option.
6. **Rivers speed up with depth.** In a channel, Manning's equation gives v = (1/n) R^(2/3) S^(1/2); deeper water is faster, so a river that doubles its depth more than doubles its flow (section 9).
7. **Warning is time.** A rising gauge is the earliest instrument anyone can build. A straight-line rate of rise over three hours gives a rough time to a known level; it fails when rain upstream changes.

## 3. Prerequisites
A01 shelter and water chapters; A07 Ch1A for timekeeping; arithmetic with squares and roots (no calculator needed for the tables); a straight stick, tape or marked rod, a watch or counted seconds; for section 12 some sacks, a shovel and sand or soil.

## 4. Materials and inputs
| Item | Value or use | Basis |
|---|---|---|
| g | 9.80665 m/s² | standard value |
| Water density | fresh 1000, seawater about 1025 kg/m³ | standard / ASSUMED typical |
| Hazard rating classes | HR < 0.75 low; 0.75–1.25 danger for some; 1.25–2.0 danger for most; > 2.0 danger for all | FD2320 note [S1] |
| Debris factor DF (planning default) | 0.5 if d ≤ 0.25 m; 1.0 if d > 0.25 m | FD2320 default [S1] |
| Manning n | clean straight stream 0.025–0.033 (normal 0.030); winding with pools 0.033–0.045 | Chow table via TxDOT/HEC [S2]; other cover types not entered here |
| "Rules of thumb" (US NWS) | 6 in (15 cm) of fast water can knock an adult over; 6 in reaches the underside of most cars; 12 in floats many cars; 18–24 in (45–60 cm) of flowing water can sweep away most vehicles incl. SUVs | NWS pages [S5] |
| Sandbags | woven bags about 24 × 14 in (0.61 × 0.36 m); fill one-half to two-thirds full; barrier base width about 3 × height | USACE excerpts [S6] |
| Soil friction, wet sand-filled bag on ground | μ = 0.3 | ASSUMED, unverified; use lower values on plastic sheet or wet clay |
| Bulk density of filled sandbag mass | 1600 kg/m³ | ASSUMED, unverified |
| Float-method mean factor | 0.85 × surface speed | ASSUMED common practice, unverified here |

## 5. Condition tiers
- **Standard**: days of warning. Mark a staff gauge, log levels, move food, fuel, medicines and seed above the expected level, disconnect or ballast tanks, plan a walking route to high ground.
- **Resource-constrained**: no tape or watch. Use the body (knee ≈ 0.5 m, thigh ≈ 0.8 m, waist ≈ 1.0 m, ASSUMED adult values) and a pulse count for time (A07), and read the hazard classes from the depth rows of Table 2 using a cautious velocity guess.
- **Emergency**: water already in the street. Do not walk or drive into water deeper than your own ankle if it is moving, or deeper than your knee in any case (author's precaution, derived from Table 2). Move upward and away; do not fight a sealed-room plan against rising water.
- **Last resort**: trapped by rising water. Go to the highest part of a strong building, keep above the waterline, signal, avoid attics without an exit (ASSUMED caution; a trapped occupant cannot be rescued from a sealed loft). Do not swim in moving water.
Residual risks in every tier: drowning, cold water shock and hypothermia, electrocution, contaminated water, collapse, debris, animals, carbon monoxide from fuel burning in cramped refuges, and being cut off from medical care.

## 6. Tools and how to make them
- **Staff gauge**: a straight, planed board 1.5–2 m long, nailed or lashed to a post set well into the bed or to a pier or bridge pile. Mark every 10 cm with a file or saw notch and every 50 cm with a double notch; paint or char the notches so they read wet. The zero must be fixed to a known mark (for example "bottom of the lowest step") so readings from different days compare. Make two, one near each end of the area of interest.
- **Depth rod**: a pole with notches every 5 cm; always probe ahead with the pole when wading (author's precaution; see section 13).
- **Float and stopwatch**: a piece of wood, an orange or a sealed bottle half full; a measured 10 m stretch marked by two stakes; time with a watch or by counting seconds (A07).
- **Flood log sheet** (paper): columns date, time, gauge m, rain Y/N, velocity m/s, notes. See section 10.
- **Tape/cord**: a 10 m cord with knots every metre for cross-section widths. Cross-section needs depths at 1 m spacing taken with the rod.
- **Marker bags**: marked sacks used to build a barrier (section 12).

## 7. Substitutions
Staff gauge: a notched stake or a painted wall. Float: any floating item that is mostly submerged. Watch: pulse counting at an assumed 70 beats/min (A07 caution applies). Sandbags: pillow-cases, flour sacks, strong plastic bags (weaker, split when wet), or boxes filled with soil. Barrier sheet: plastic sheeting, tarp, cut-open mattress covers, plus planks. Sand: any soil, though clay-rich soils shed less water through the bag and sand/gravel mixes drain.

## 8. Measuring depth, speed and flow
### 8.1 Depth
Probe with the rod (section 6). Take readings from a safe point, not by wading in moving water. Stand on the bank and reach, or use a bridge or a rope line.
### 8.2 Surface speed by float
Mark 10 m along the bank. Throw the float in upstream of the first stake. Time it between stakes; repeat three times and average. Surface speed v_s = L/t. A mean speed for the whole depth is smaller; the planning figure is v_mean ≈ 0.85 v_s (ASSUMED, from common practice, not checked here).
Worked example: 10 m in 8.3 s: v_s = 1.205 m/s; v_mean ≈ 1.02 m/s (script V1).
### 8.3 Cross-section area and flow
Measure depth every metre across the channel with the rod; area = sum(depth × spacing). Flow Q = v_mean × A (m³/s). Worked: a flood flow 8 m wide at the bottom with 2:1 side slopes and 2 m depth has A = (8 + 2×2) × 2 = 24 m². At v_mean 1.14 m/s, Q = 27.4 m³/s (script M1).
### 8.4 Estimating speed from the channel (Manning)
v = (1/n) R^(2/3) S^(1/2) with R = A/P, P wetted perimeter, S slope as a fraction (metre drop per metre length). Worked (script M1): trapezoid b = 8 m, side slope 2 horizontal : 1 vertical, n = 0.035, S = 0.001 (1 m per km).
| Depth y (m) | A (m²) | P (m) | R (m) | v (m/s) | Q (m³/s) |
|---|---|---|---|---|---|
| 1.0 | 10.00 | 12.47 | 0.802 | 0.78 | 7.8 |
| 2.0 | 24.00 | 16.94 | 1.416 | 1.14 | 27.4 |
| 3.0 | 42.00 | 21.42 | 1.961 | 1.42 | 59.5 |
Going from 1 m to 3 m depth multiplies the flow by 7.6. Sensitivity to roughness at y = 2 m: n = 0.025, 0.035, 0.050 give Q = 38.3, 27.3, 19.1 m³/s, so a roughness guess of ±30% moves flow by about ±40% (script). Manning is for steady flow in a fairly uniform reach; use it only to compare scenarios, never to certify a crossing. S must be measured over a long reach (a spirit-level-free method: A06 water continuity or a water-surface sighting along a line, not developed here).

## 9. Hazard to people: reading depth and speed together
### 9.1 Formula
HR = d × (v + 0.5) + DF, with d in metres and v in m/s [S1]. DF default: 0.5 if d ≤ 0.25 m, otherwise 1.0, as in FD2320 Table 13.1 / the extended Table 4 of the supplementary note [S1].
Classes [S1]: below 0.75 low (caution); 0.75–1.25 danger for some, including children, the elderly and infirm; 1.25–2.0 danger for most, including the general public; above 2.0 danger for all, including the emergency services. (FD2321 uses 2.5 as the top threshold; FD2320 uses 2.0 precautionarily [S1].)
### 9.2 Table 1 (script H2): HR for depth d (columns) and velocity v (rows), default DF
| v (m/s) \ d (m) | 0.10 | 0.25 | 0.30 | 0.50 | 0.75 | 1.00 | 1.50 | 2.00 |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.55 | 0.62 | 1.15 | 1.25 | 1.38 | 1.50 | 1.75 | 2.00 |
| 0.5 | 0.60 | 0.75 | 1.30 | 1.50 | 1.75 | 2.00 | 2.50 | 3.00 |
| 1.0 | 0.65 | 0.88 | 1.45 | 1.75 | 2.12 | 2.50 | 3.25 | 4.00 |
| 1.5 | 0.70 | 1.00 | 1.60 | 2.00 | 2.50 | 3.00 | 4.00 | 5.00 |
| 2.0 | 0.75 | 1.12 | 1.75 | 2.25 | 2.88 | 3.50 | 4.75 | 6.00 |
| 3.0 | 0.85 | 1.38 | 2.05 | 2.75 | 3.62 | 4.50 | 6.25 | 8.00 |
Note the jump between d = 0.25 and 0.30 m, caused by the default debris factor changing from 0.5 to 1.0. The 0.25 column is rounded: 0.625 shows as 0.62 here and 0.63 in the source (script printed values use Python round-half-even; source rounded up). Ten entries were reproduced against the source table by assertion in the script (section 21).
### 9.3 Table 2: depth at which each class begins (script H3, default DF)
| v (m/s) | HR = 0.75 at d (m) | HR = 1.25 at d (m) | HR = 2.0 at d (m) |
|---|---|---|---|
| 0 (still) | 0.25 | 0.50 | 2.00 |
| 0.5 | 0.25 | 0.25 | 1.00 |
| 1.0 | 0.17 | 0.25 | 0.67 |
| 2.0 | 0.10 | 0.25 | 0.40 |
Reading: at a walking-pace current of 1 m/s, water 0.67 m deep (about knee to mid-thigh) is already "danger for all" on this method; at 2 m/s it is 0.40 m. (Entries shown as 0.25 mean the class is reached at 0.25 m or, for still water at the 0.75 line and for the 1.25 line at all speeds, immediately above 0.25 m, because the default debris factor jumps from 0.5 to 1.0 there; the script finds 0.251 m. The 0.75 and 1.25 entries are therefore products of the DF step, not smooth thresholds.) The table agrees in order of magnitude with the NWS rules of thumb [S5] but is not the same method; neither was calibrated for your site.
### 9.4 Worked examples
1. d = 0.5 m, v = 1.0 m/s: HR = 0.5 × 1.5 + 1.0 = 1.75: danger for most. Do not cross.
2. d = 1.0 m, v = 1.0 m/s: HR = 1.0 × 1.5 + 1.0 = 2.5: danger for all.
3. d = 2.0 m still: HR = 2.0 × 0.5 + 1.0 = 2.0: at the top of "danger for most".
4. Channel of 8.4: at y = 2 m, v = 1.14: HR = 2 × 1.64 + 1 = 4.28; at y = 1 m, v = 0.78: HR = 1 × 1.28 + 1 = 2.28. Both beyond 2.0: nobody wades this.
### 9.5 Person pushed by water (illustration, not a safety limit)
Drag F = ½ ρ C_d A v² with C_d = 1.2 (ASSUMED), frontal width 0.5 m, depth 0.5 m (A = 0.25 m²), v = 2 m/s: F = 0.5 × 1000 × 1.2 × 0.25 × 4 = 600 N, about 61 kgf, comparable with an adult's body weight that is partly lifted by buoyancy in water (script D1). Grip and footing fail before strength does. HR at those values = 0.5 × 2.5 + 1 = 2.25, "danger for all". Do not use the drag figure to plan a crossing.

## 10. Rise rate, warning and the flood log
Formula: rate r = (h₂ − h₁) ÷ (t₂ − t₁); time to a target level h_t from the latest reading: (h_t − h₂) ÷ r.
Worked (script T1): gauge 1.20 m at 06:00, 1.56 m at 09:00: r = 0.12 m/h. A bank-top or floor level of 2.40 m would be reached in (2.40 − 1.56) ÷ 0.12 = 7.0 h after 09:00, i.e. about 16:00. Limits: rainfall upstream, tides, blockages and dam or ice releases can change the rate; read the gauge hourly when r is above 0.1 m/h (ASSUMED trigger) and plan to be gone at half of the computed time.
Flood log (copy on paper): date | time | gauge (m) | rise since last (m) | rain Y/N | float time (s over 10 m) | notes (debris, road closed, wall seepage).
Choose three trigger levels in advance and mark them on the gauge: (1) alert (move stock and vehicles), (2) act (build barrier or leave), (3) leave now. Pick them from the depth to the lowest doorway, the depth to the lowest electrical or fuel point, and the depth at which your exit route reaches HR 0.75 (Table 2).

## 11. Forces of still water on doors, walls, tanks and slabs
### 11.1 Wall or door
F = ½ ρ g h² w (N) for width w; the resultant acts h/3 above the bottom. 1 N ≈ 0.102 kgf.
Table 3 (script F1), fresh water, per metre width and for a 0.9 m door:
| h (m) | F per m width (N/m) | 0.9 m door (N) | door (kgf) | acts at (m above sill) |
|---|---|---|---|---|
| 0.3 | 441 | 397 | 40 | 0.10 |
| 0.6 | 1765 | 1589 | 162 | 0.20 |
| 0.9 | 3972 | 3575 | 365 | 0.30 |
| 1.2 | 7061 | 6355 | 648 | 0.40 |
| 1.5 | 11032 | 9929 | 1012 | 0.50 |
Seawater at h = 0.6 m on the same door: 1628 N (+2.5%). The numbers show why a door that a person can hold shut at 0.3 m (40 kgf) cannot be held at 0.9 m (365 kgf) and why interior doors and thin partitions fail.
### 11.2 Buoyancy of tanks and basements
Uplift U = ρ g V_displaced. Worked (script B1): an empty 1 m³ plastic tank of 1.0 × 1.0 × 1.0 m outer size and mass 60 kg standing in 0.7 m of water: displaced volume 0.7 m³, uplift 6865 N, weight 588 N, net up 6276 N, i.e. 640 kg of ballast. Rule: keep the tank full; if full of water the net up-force vanishes once inside level reaches (ρ V − m) ÷ (ρ A) = (700 − 60) ÷ 1000 = 0.64 m, which is why a half-full tank is also at risk. Tie large tanks down with straps to anchors set below the expected waterline. Fuel tanks must not be left empty or vented at flood level: spilled fuel poisons the floodwater and the household's wells (specialist guidance needed).
### 11.3 Vehicles
Sealed-box lower bound (script B2): a car of 1400 kg with plan area 4.4 × 1.8 m floats when water depth against the body reaches 1400 ÷ (1000 × 7.92) = 0.177 m. Real cars leak and displace less water than a box, so they float later; the NWS rule of 12 in (0.30 m) for floating many cars [S5] fits the order of magnitude. Moving water adds drag on top. Do not drive into flooded roads; two feet of moving water carries away most vehicles [S5].
### 11.4 Hydrostatic uplift under a slab or barrier
Water seeping beneath a barrier or a basement floor pushes up with pressure ρ g h; for a barrier of base b a pessimistic triangular distribution gives U = ½ ρ g h b per metre. This reduces the effective weight (section 12.2).

## 12. Barriers and the let-water-in decision
### 12.1 Choose
1. **Leave** whenever the hazard class of your exit route is climbing toward 0.75 (Table 2) and there is high ground.
2. **Hold the water out** only when depth against the wall is small (this chapter proposes at most 0.6 m for a sandbag barrier or door shield, ASSUMED from the sliding result below; FEMA does not recommend dry floodproofing beyond about 0.9 m [S3a]), the warning is long, the ground is firm and the water is not moving fast (a barrier in fast flow is eroded and undermined).
3. **Let water in under control** (open doors and vents on the lee side or low windows so inside and outside levels equalise): above those depths, or when seepage cannot be pumped, equal levels remove the net force on walls and floor, and stop the building being lifted off its foundations [S3b]. Move everything valuable upward first; turn off power and fuel; accept the cleaning job. This is the same reason FEMA warns about the risk of structural damage from dry floodproofing [S3b]. Never put people at risk to keep things dry.
### 12.2 Sandbag wall: sizing (script S1)
USACE guidance [S6]: bags about 24 × 14 in; fill one-half to two-thirds full and leave the top untied; lay lengthwise with staggered joints; keep wall width about three times its height; strip sod before the bottom layer if possible; height only enough to slow flow, since a dam of sandbags is not a watertight seal [S6]. (Each bag also needs tamping into place; use sheeting on the water side.)
Estimate per metre of wall, trapezoid with top width 0.35 m and base 3h, bulk density 1600 kg/m³, μ = 0.3 (both ASSUMED):
| Height h (m) | Base (m) | Wall weight W (N/m) | Water force F (N/m) | Sliding factor μW/F (no uplift) | With full triangular uplift |
|---|---|---|---|---|---|
| 0.30 | 0.90 | 2942 | 441 | 2.00 | 1.10 |
| 0.45 | 1.35 | 6002 | 993 | 1.81 | 0.91 |
| 0.60 | 1.80 | 10120 | 1765 | 1.72 | 0.82 |
| 0.90 | 2.70 | 21535 | 3972 | 1.63 | 0.73 |
Reading: with no seepage a factor above about 1.5 is comfortable, but with water seeping under the wall the factor falls below 1 at 0.45 m and above, i.e. the wall can slide. The result depends on the assumed μ and uplift; a plastic sheet on the bed lowers μ further. Practical rules that follow: keep barriers low (≤ 0.45–0.6 m), seal the base with clay or a keyed trench, put plastic sheeting under and over the bags to cut seepage, stake or plank the dry face, and plan to pump seepage out.
Bag count (script S1): at h = 0.6 m the wall volume is 0.645 m³ per metre; with an assumed fill volume of 0.0168 m³ per bag (0.60 × 0.35 × 0.12 m, two-thirds full) that is about 38 bags per metre, each about 27 kg at 1600 kg/m³ — heavy; use half-filled bags, two people per bag, and shovel and wheelbarrow for 100 m of wall. Labour: assume 10 bags per person per hour for fill and place (ASSUMED, unverified); 38 bags/m × 20 m = 760 bags = 76 person-hours.
### 12.3 Door shield
A plank and sheet panel across a doorway at depth h must carry F from Table 3 at the door's width: for h = 0.3 m, 0.9 m door, 397 N. Brace across the frame with a timber of its section checked by A06 Ch1; do not rely on tape or silicone on a tilted door. After 0.6 m, treat the door as an opening to be flooded.

## 13. Crossing and rescue limits
Do not wade or drive through water whose HR exceeds 0.75 (Table 2). If a crossing is unavoidable (last resort): cross in a group on a rope belay anchored upstream and downstream with another person ashore; two or three people link arms facing upstream; use a pole to probe; wear a buoyancy aid made from sealed bottles if available (ASSUMED improvisation: not tested); never tie a rope round a person in moving water (drowning risk); do not attempt to rescue by swimming. This chapter does not provide rescue training; specialist swiftwater instruction is required.

## 14. Sea-level geometry and storm surge
Sea level is the sum of tide, surge and any long-term rise (and wave setup, not covered). Added water level is the sum of the parts in the same datum. Worked (script R2): a surge of 1.5 m on top of a tide at the highest-astronomical level (HAT, datum 0) and a long-term rise of 0.5 m puts water 2.0 m above the old HAT mark.
Horizontal inundation distance = vertical rise ÷ slope (rise over run), valid only for a roughly uniform slope. Table 4 (script R1):
| Slope | 0.3 m rise | 1 m rise |
|---|---|---|
| 1:50 | 15 m | 50 m |
| 1:200 | 60 m | 200 m |
| 1:1000 | 300 m | 1000 m |
So the same one metre of sea-level rise moves the shoreline by 50 m on a steep beach and by a kilometre across a flat marsh, and the groundwater and wells (B10) are reached earlier than the surface. For tide timing at the coast see B10 Ch1. The size and rate of the long-term sea-level rise are not stated here: they are science-assessment values that must be taken from current sources, and none was read in this run (section 21).

## 15. Failure modes and troubleshooting
| Problem | Cause | Response |
|---|---|---|
| Gauge reading jumps or cannot be compared | Post moved, zero not fixed | Fix to a stable mark; rerate; record the datum |
| Float speed varies widely | Wind, eddies, floats snagging | Use three runs; use a heavier float; avoid backwater |
| Rise rate falls then rises again | New rain upstream, tide turn, debris dam release | Re-measure hourly; a falling river is not safe until debris is cleared |
| Barrier slides or leaks | Seepage and uplift, poor base | Add sheet and key; reduce height; move the line; let water in |
| Door will not close or opens inward | Water pressure | Do not force; open to equalise if height > 0.6 m |
| Tank lifts or floats | Empty or part-full tank | Fill or strap before the flood |
| Wall cracks, floor lifts | Net hydrostatic load | Flood the interior deliberately (12.1) |
| Wells and sumps contaminated | Floodwater entry | Treat as unsafe; A01/B11 boil or disinfect only after the flood has passed and the source is tested (not developed here) |

## 16. Maintenance and inspection
Re-read the staff gauge daily outside flood season; check posts after every high water; keep spare sacks in a dry box; keep the log. Re-run the rise-rate table whenever the channel is changed. Check barrier bags for rot and rodents; bags left for months lose strength. Check the flood-route markers (trigger levels) at the start of every wet season.

## 17. Resource use
Sandbag wall of 20 m at 0.6 m high: about 760 bags and 76 person-hours (assumed rate), plus sand: 0.0168 m³ × 760 ≈ 12.8 m³ of fill. Pumping: dewatering 40 m² of basement to 0.8 m = 32 m³; a hand pump at 2 L/s takes 4.4 h (script Q1; assumed pump rate). Time to build must be less than half the computed warning time (section 10).

## 18. Environmental limits
Not tested in freezing or ice-jam conditions, where ice and frazil change the rating of the channel and can raise stage quickly. Manning n values apply to clean channels; vegetation, debris and ice change them. Seawater density is assumed constant. Waves and wind setup are not computed. Do not use Table 2 when debris, boulders or fast sheet flow are present: the debris factor changes from 0.5 or 1.0 to values that depend on land use, and FD2321 recommends separate debris factors by land use [S1].

## 19. Risks and specialist review
Drowning and electrocution lead the list. Cold water shock and hypothermia need A01/B01 cold chapters. Contaminated floodwater (sewage, fuel, chemicals) is a major health risk not treated here and needs public-health and specialist review. A structural or civil engineer should review any use of the section 12 barrier numbers for a wall that a life depends on. Swiftwater rescue needs trained teams. Every number marked ASSUMED here is a planning guess to be replaced after field tests: float factor 0.85, μ = 0.3, bulk density 1600, bag fill volume, labour rates, 0.6 m barrier limit, drag coefficient.

## Earlier draft's notes, kept for reference (the plan in PLAN.md governs)
- Drawings: C09-F01 (development/illustrations/C09/C09-F01-hazard-rating-vs-depth.svg): HR vs depth for v = 0, 0.5, 1, 2 m/s with lines at 0.75, 1.25 and 2.0. Planned, not drawn: staff gauge, cross-section with float stakes, sandbag wall section with sheet and key, let-water-in building section, trigger-level marking.
- Conflict noted (C-C09-1): the FD2320 extended table as extracted shows a row labelled 0.3 m/s whose entries match v = 0.25 m/s (for example d = 0.25: 0.19 + 0.5 = 0.69, which is 0.25 × (0.25 + 0.5)); the printed row label is probably a typo or an extraction error. This chapter computes from the formula, not from that row.
- Different thresholds exist between FD2320 (2.0) and FD2321 (2.5) for "danger for all" [S1]; this chapter uses the precautionary 2.0.
- Proposed further C09 chapters (not approved): flood warning from rain and runoff; river and flash flood forecasting without instruments; evacuation routes and shelters on high ground; levees, bunds and diversion channels; drainage, culverts and bridges; flood-water disease and contamination; water supply and sanitation during and after floods; wells and groundwater; food stocks and crops in floods and silt; drying, mould and rebuilding (with B04); storm surge and tsunami (with B10); dam failure and ice jams; sea-level rise adaptation (retreat, raised foundations, coastal defences); community logistics; compound events (with C13).

## 21. Sources and verification status
Pages read 2026-12-03:
- [S1] Surendran S., Gibbs G., Wade S., Udale-Clarke H., Supplementary note on flood hazard ratings and thresholds for development planning and control purpose (Environment Agency / HR Wallingford, May 2008, clarifying FD2320/TR2 and FD2321/TR1): https://assets.publishing.service.gov.uk/media/602d04a98fa8f5037d371a08/FLOOD_HAZARD_RATINGS_AND_THRESHOLDS_explanatory_note.pdf — read in full (5 pages). Formula, debris factors, class thresholds and Table 4 quoted.
- [S2] Manning n values: TxDOT Hydraulic Design Manual table and HEC-RAS reference manual excerpt (Chow 1959 values: clean straight natural stream 0.025–0.033, normal 0.030), search excerpts only.
- [S3a] FEMA Technical Bulletin 3-01 (2021), Requirements for the Design and Certification of Dry Floodproofed Non-Residential and Mixed-Use Buildings — search excerpt: dry floodproofing not recommended where base-flood depth exceeds 3 feet.
- [S3b] FEMA 511, Reducing Damage from Localized Flooding — search excerpt: walls may collapse, floors buckle, structure may float.
- [S4] FEMA NFIP Technical Bulletin 3 (1993) excerpt: hydrostatic pressure 62.4 lb/ft² per foot of depth.
- [S5] US National Weather Service, Turn Around Don't Drown pages (weather.gov/tsa/hydro_tadd; weather.gov/ama/tadd) — search excerpts: 6 in of fast water can knock an adult over; 6 in reaches the bottom of most cars; 2 ft carries away most vehicles; 18–24 in sweeps away SUVs.
- [S6] US Army Corps of Engineers, sandbagging guides (Northwestern Division pamphlet; Walla Walla "How to Use Sandbags"; Sandbag Levees Brochure) — search excerpts: bags about 24 × 14 in; fill half to two-thirds; base width about three times height; sandbags are not watertight.
Verification: all table values recomputed by script; 10 entries of the FD2320 Table 4 reproduced by assertion; hand re-derivations: 0.5 × 1.5 + 1 = 1.75; 0.5 × 1000 × 9.80665 × 0.36 × 0.9 = 1589 N; 1000 × 9.80665 × 0.7 = 6865 N; (2.40 − 1.56) ÷ 0.12 = 7.0 h; Manning y = 2 m: A = 24, P = 16.94, R = 1.416, R^(2/3) = 1.26, (1.26 ÷ 0.035) × 0.0316 = 1.14 m/s. Not verified: the 0.85 float factor, μ, bag density and fill, USACE bag weights and counts, NWS thresholds beyond excerpts, Manning n beyond one reach type, Chow's original table, FEMA TB3 and 511 beyond excerpts, all sea-level rise rates (not sourced; none quoted), contamination guidance. No field test, no engineer or public-health review, no print proof.

## Section finder (quick reference)
| Section | Topic |
|---|---|
| 1 | Purpose |
| 2 | Principles |
| 3 | Prerequisites |
| 4 | Materials and inputs |
| 5 | Condition tiers |
| 6 | Tools and how to make them |
| 7 | Substitutions |
| 8 | Measuring depth, speed and flow |
| 9 | Hazard to people: reading depth and speed together |
| 10 | Rise rate, warning and the flood log |
| 11 | Forces of still water on doors, walls, tanks and slabs |
| 12 | Barriers and the let-water-in decision |
| 13 | Crossing and rescue limits |
| 14 | Sea-level geometry and storm surge |
| 15 | Failure modes and troubleshooting |
| 16 | Maintenance and inspection |
| 17 | Resource use |
| 18 | Environmental limits |
| 19 | Risks and specialist review |
| 21 | Sources and verification status |

## Figure list for this chapter
1. Hazard rating against depth and speed (exists: figures/C09-F01-hazard-rating-vs-depth.svg)
2. Staff gauge and rise-rate marks (to draw)
3. Force on a door against depth (to draw)
4. Sandbag wall section and the let-water-in decision chart (to draw)

## T4 verification note
Folded, not rewritten: the arithmetic and sources are those of the original draft. `review/calc/C09_flood_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly. No new web lookups were made for this chapter. No specialist has reviewed it. Items the draft marks UNVERIFIED or ASSUMED stay so.
