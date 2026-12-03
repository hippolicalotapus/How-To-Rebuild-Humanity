# B05 Ch1 — Dry-summer water: roof catchment and cistern sizing

Additive draft, UTC 2026-12-03. Volume B05 (Mediterranean climates). Status: DRAFT, calculation-checked (review/calc/B05_cistern_calc.py, one run by the author, no independent re-run), rainfall source read via a fetch tool (secondary). No field test, no specialist review, no print proof. Not a substitute for local rainfall records.
Cross-references: A01 water and sanitation chapter (treatment and storage hygiene; development/core/A01-*); A04 measurement and layout chapters (measuring roof areas, marking tank dimensions); A06 water continuity and Ch1 beam sizing (cistern roof/support); A02 (irrigation demand, not yet developed here); B05 later chapters (summer fire, terraces, olive/grain/vine storage) not yet written.

## 1. Purpose
In a Mediterranean climate most rain falls in the cool half of the year and the warm half is nearly dry, so demand is highest exactly when supply is lowest. This chapter lets a reader with a tape or knotted cord, a pencil and a table of local monthly rainfall decide (a) how much water a roof can collect, (b) how large a store must be to carry a household through the dry season, and (c) how much water per person that store can safely promise. It also says when the answer is "this roof is too small".

## 2. Principles
1. Definition used here (Köppen-Geiger, Peel et al. 2007): a dry-summer temperate climate "s" has driest summer-half month precipitation Psdry < 40 mm AND Psdry < Pwwet/3, where Pwwet is the wettest winter-half month. The table in this chapter does not decide whether a site is Mediterranean; local records do.
2. Catchment volume: 1 mm of rain on 1 m² of flat projected area = 1 litre. Collected volume V = P × A × C, P in mm, A in m² (plan area under the roof, not slope area), C runoff coefficient (fraction collected).
3. Storage is sized from the cumulative shortfall in the dry months, not from the annual total. A roof can collect more than a household uses per year and still run dry in August.
4. Average-year sizing fails in a dry year. Size on the mean, then test on a dry year (s7.5) and keep a reserve or a second source.
5. Water stored is mass: 1,000 L = about 1,000 kg. Structure, footing and excavation are part of the design.

## 3. Prerequisites
Reader can measure a roof plan area (A04), multiply and divide by hand (worked examples show the arithmetic), and has A01 water chapter for treatment. Local monthly rainfall record of at least some years, even a remembered or logged rain-gauge series (s5 gives a gauge).

## 4. Materials and conditions
- **Standard**: sound roof of tile, slate, glazed ceramic or clean metal; gutters and downpipe; sedimentation/first-flush chamber; covered tank (masonry cistern, ferro-cement, glazed or well-fired clay jars, metal or timber tank), screened inlet and overflow, draw-off tap above the floor; lockable lid.
- **Resource-constrained**: clay tile or thatch-free roof section; gutter from split bamboo/cane, hollowed or lapped timber, or folded sheet; jars or pits lined with lime plaster (lining recipe and curing: unverified here, see s20); a cloth or sand filter at the draw-off.
- **Emergency** (no usable gutters): spread clean tarps or sheet on a slope into a covered vessel; collect only after the first 10–15 minutes of rain have washed the surface; treat all water (A01) before drinking.
- **Last resort**: if no roof or sheet exists, dig a clean pit with a clay-lined floor on a slope to catch run-off, cover it, and boil or disinfect before use. High contamination risk; this is not a validated supply.

## 5. Tools and how to make them
- **Rain gauge**: straight-sided can or bottle, flat bottom, diameter constant. Mark the inside with a ruler from the base; depth in mm of water in the can equals mm of rain regardless of can diameter. Read at the same time daily; do not place under eaves or trees. Check marks against a ruler (A04).
- **Roof plan area**: measure the ground footprint under the eaves (length × width of each plan rectangle) with the A04 cord; for a pitched roof use plan, not slope, length. Triangular gable ends: ½ × base × height.
- **Level/fall for gutters**: string, a plumb bob (stone on cord) and a straight stick; gutters fall about 1 part in 100 toward the downpipe (assumed typical practice, unverified).
- **Dip stick for the tank**: a straight stick marked in cm from the floor, with the volume per cm worked out in s7.4.

## 6. Substitution rule
No step ends at "buy a tank". Substitute: pits, jars, or a masonry cistern built from local stone/brick and lime or clay. No step depends on an electronic rain gauge or flow meter; use the can gauge and dip stick. If no sheet metal or tile is available, use the oldest, cleanest section of roof you have and treat the water.

## 7. Calculations with worked examples
Units: P in mm; A in m²; V in litres (L). Rainfall used for the tables: mean monthly precipitation, National Observatory of Athens (IERSD) station (37°58′N 23°43′E, 107 m), 1961–1990, as read from the observatory's table (s20). It is a worked-example dataset, not a design basis for other sites.

**7.1 Catchment.** V = P × A × C. Example: June mean 9.7 mm, A = 100 m², C = 0.8: V = 9.7 × 100 × 0.8 = **776 L**.
C = 0.8 is an assumed round figure for a clean hard roof; effective values depend on roof material, evaporation and first-flush losses (unverified, to be measured by comparing gauge reading to tank rise).

**7.2 Monthly balance** (A = 100 m², C = 0.8, 4 people at 15 L per person per day). Demand = people × litres × days. Surplus = supply − demand.

| Month | P (mm) | Supply (L) | Demand (L) | Surplus (L) |
|---|---|---|---|---|
| Jan | 44.6 | 3,568 | 1,860 | +1,708 |
| Feb | 48.3 | 3,864 | 1,680 | +2,184 |
| Mar | 42.6 | 3,408 | 1,860 | +1,548 |
| Apr | 28.2 | 2,256 | 1,800 | +456 |
| May | 17.2 | 1,376 | 1,860 | −484 |
| Jun | 9.7 | 776 | 1,800 | −1,024 |
| Jul | 4.2 | 336 | 1,860 | −1,524 |
| Aug | 4.6 | 368 | 1,860 | −1,492 |
| Sep | 11.9 | 952 | 1,800 | −848 |
| Oct | 47.7 | 3,816 | 1,860 | +1,956 |
| Nov | 50.6 | 4,048 | 1,800 | +2,248 |
| Dec | 66.6 | 5,328 | 1,860 | +3,468 |

Annual supply 30,096 L; annual demand 21,900 L; supply/demand = 1.37 (script).

**7.3 Required storage (shortfall method).** Start the count at the end of the wet season (tank full, end of April in this table) and add the monthly negative surpluses until they turn positive: 484 + 1,024 + 1,524 + 1,492 + 848 = **5,372 L**. This is the minimum usable volume for an average year; the script confirms it with a cyclic "sequent-peak" pass over two years. Add dead volume below the draw-off and headroom above the overflow (s7.4).
A mid-wet-season start gives a wrong (smaller) answer; always begin at the full tank.

**Table 1 — minimum storage K (L) for average-year rainfall, C = 0.8 (script output)**

| Roof plan area | Persons × L/p/d | Annual supply (L) | Annual demand (L) | Supply/demand | K (L) |
|---|---|---|---|---|---|
| 100 m² | 3 × 15 | 30,096 | 16,425 | 1.83 | 3,077 |
| 100 m² | 4 × 15 | 30,096 | 21,900 | 1.37 | 5,372 |
| 100 m² | 4 × 20 | 30,096 | 29,200 | 1.03 | 8,576 |
| 150 m² | 4 × 20 | 45,144 | 29,200 | 1.55 | 6,528 |
| 60 m² | 4 × 15 | 18,058 | 21,900 | 0.82 | 11,184* |
*Supply is below demand, so the store is not refilled each year: the 11,184 L is only the in-cycle deficit and the system fails over several years. Add roof area or cut demand.

**7.4 Tank geometry.** Cylinder: V = π d² h / 4, so d = √(4V / (π h)), with V in m³ (1,000 L = 1 m³). Example: 5,000 L = 5 m³, working depth h = 1.5 m: d = √(4 × 5 / (3.1416 × 1.5)) = √4.244 = 2.06 m. Rectangular: base area = V/h (5 m³ ÷ 1.5 m = 3.33 m²). Per centimetre of depth the cylinder holds base area × 0.01 m = 3.333 m² × 0.01 m = 0.0333 m³ = 33.3 L. Keep ~0.2–0.3 m headroom and ~0.1–0.2 m dead depth as a working assumption (unverified); add both to the sized volume.

| Volume | h = 1.5 m: cylinder d (m) / rectangle base (m²) | h = 2.0 m: d (m) / base (m²) |
|---|---|---|
| 5,000 L | 2.06 / 3.33 | 1.78 / 2.50 |
| 10,000 L | 2.91 / 6.67 | 2.52 / 5.00 |
| 15,000 L | 3.57 / 10.00 | 3.09 / 7.50 |

**7.5 Dry-year test.** Multiply every monthly rainfall by 0.6 (a 40% shortfall; chosen for illustration, not a statistical return period). For 100 m² and 4 × 15 L: annual supply 18,058 L against 21,900 L demand (ratio 0.82), required storage rises to 11,184 L. The 5,372 L tank sized on the mean cannot carry that year. Responses: (1) ration to the s7.6 figure; (2) pre-arrange a second source (well, spring, neighbour, A01 treatment of surface water); (3) enlarge the roof.

**7.6 Safe daily allowance from a fixed store.** Two limits apply. (1) Roof ceiling: annual supply ÷ (people × 365) = 30,096 ÷ (4 × 365) = **20.6 L/p/d**; no tank can lift the allowance above this year after year. (2) Store limit: the largest constant allowance for which the shortfall method of s7.3 gives K no larger than the tank (found by script bisection). For 100 m², 4 people: 5,000 L tank → 14.4 L/p/d; 10,000 L and 15,000 L tanks → the bisection gives 21.1 and 23.3, which exceed the roof ceiling, so the sustainable value is the ceiling, 20.6 L/p/d. The bisection alone overstates because its two-year pass lets the tank start full once. Use the smaller of the two limits. Lesson: beyond roughly 10,000 L at this roof size, more tank gains nothing; more roof does.

## 8. Limits of the method
Monthly means hide storms and dry spells inside the month. A real record of daily rain will usually need a larger tank than the monthly method gives.

## 9. Steps (standard)
1. Measure the roof plan area A (s5).
2. Decide the daily allowance L and number of people N (s7.2). The A01 water chapter gives survival minimums; do not plan below them.
3. Obtain or keep a monthly rainfall record (s5 gauge). Even one year of own readings is better than none; keep adding years.
4. Compute supply, demand and K (s7.1–7.3). Run the dry-year test (s7.5).
5. If K is large, split into two tanks so one can be cleaned or repaired while the other serves.
6. Size the footing: weight in kg ≈ litres + structure. 5,000 L ≈ 5,000 kg ≈ 49 kN; pressure on ground = weight ÷ base area. Example: 5,000 L tank on a 3.33 m² base: 49.05 kN / 3.33 m² = 14.7 kPa from water alone, plus structure (soil bearing capacity must be checked locally; A06 foundations).
7. Build gutters with fall toward a single downpipe; fit a screen at the gutter outlet; fit a first-flush: discard the first rain, e.g. a chamber taking roughly 1–2 mm over the roof area (100 m² × 1 mm = 100 L). The figure is a working assumption (unverified).
8. Cover the tank; fit insect screen on vent and overflow; keep the draw-off above the floor to leave sediment behind.
9. Log monthly: gauge rainfall, tank dip, draw. Compare predicted and actual (this calibrates C).

## 10. Steps under resource-constrained, emergency and last-resort conditions
See s4 for materials. Under constraint, reduce L before enlarging the tank: each 1 L/p/d cut for 4 people over a 150-day dry season saves 600 L (4 × 150 × 1). Under emergency/last resort, treat all water and expect higher sickness risk; do not store untreated water uncovered through the warm season.

## 11. Drawings
B05-F01 (development/illustrations/B05/B05-F01-dry-summer-rainfall-pattern.svg): bar chart of the worked-example rainfall, axis fixed 0–80 mm, dry months hatched. Needed and not yet drawn: B05-F02 roof, gutter and first-flush layout; B05-F03 section of a masonry cistern; B05-F04 dip-stick and tank geometry.

## 12. Measurements
Roof plan area (m², ±2%); rain gauge reading (mm, ±1 mm); tank dip (cm); monthly draw (L). Log form: date | gauge mm | dip cm | litres drawn | notes. Keep paper copies.

## 13. Inspection and tests
- Each wet-season start: clean gutters, check screens, scrub inlet chamber.
- Leak test of a new cistern: fill, mark level, read after 7 days; evaporation allowance for a covered tank is small, any drop beyond a few mm indicates a leak (threshold unverified).
- Water quality: smell, taste, clarity; treat before drinking (A01); no routine field test is claimed as validated here.

## 14. Failure modes
(1) Annual supply < demand (roof too small). (2) Store too small for the dry season. (3) Contamination from bird/animal droppings, dead animals, leaf litter. (4) Roof contaminated by lead flashing, asbestos-cement, copper/zinc leaching, or treated timber (do not collect from these without treatment or avoid). (5) Tank crack or failed lining. (6) Mosquito breeding in open or leaky covers. (7) Structural collapse from poor footing or overfilling a masonry cistern. (8) Drawing below the draw-off line and pulling sediment. (9) Drought-year shortfall (s7.5).

## 15. Troubleshooting
| Symptom | Likely cause | First action |
|---|---|---|
| Tank filled less than predicted | C lower than 0.8, gutters overflowing, leak | Compare gauge to tank rise; check gutter fall and screen |
| Green or smelly water | light/organic input | cover, clean, scrub, treat (A01) |
| Level falls at night with no draw | leak | re-do the 7-day test, patch lining |
| Wet-season overflow, dry-season shortage | store too small | add a second tank, not a bigger roof |
| Mosquito larvae | open water | screen vents and overflow, fit lid |

## 16. Maintenance
Quarterly in wet season: gutters, screens, first-flush. Annually at end of dry season (tank at its lowest): empty residue, scrub walls with stiff brush and clean water, rinse, inspect lining, re-plaster as needed. Log date and findings.

## 17. Resource use
Water in; labour for cleaning; materials of local stone/brick/lime; no fuel except for water treatment (A01). Metal fittings optional.

## 18. Environmental limits
Valid for winter-wet, summer-dry patterns. Does not describe monsoon, year-round rain or snow-fed sites. Hot-dry sites with annual P below roughly the demand per roof area (s7.3 ratio < 1) need other sources. Heavy-rain events can overload gutters; provide an overflow that drains away from footings. Frost is a minor issue in most Mediterranean lowlands but not in hill and mountain sites (B09 not yet written).

## 19. Risks
Drowning of children in open cisterns: lock the lid. Confined-space hazard: do not enter a closed cistern without ventilation, a rope, and a second person outside; air in covered tanks may be oxygen-poor. Collapse of excavations: shore and keep spoil back from the edge. Heavy lid and masonry lifting injuries. Waterborne illness from untreated stores. Fire: stored water is also a fire reserve (see future B05 fire chapter) but never drain the drinking reserve for firefighting without a decision recorded by the community.

## 20. Sources and verification status
- S1: Peel, Finlayson & McMahon (2007), Updated world map of the Köppen-Geiger climate classification, Hydrol. Earth Syst. Sci. 11, 1633–1644, Table 1 (https://hess.copernicus.org/articles/11/1633/2007/hess-11-1633-2007.pdf), read through a fetch summary, 2026-12-03. Quoted criteria "Psdry<40 & Psdry<Pwwet/3". Level: secondary.
- S2: National Observatory of Athens, IERSD, climatological table (https://www.iersd.noa.gr/ENG/iersd_climat-table.htm), read through a fetch summary 2026-12-03. The fetch tool assigned rows to periods 1931–1960 and 1961–1990 by order; the colour key was not visible, so the assignment is **unverified**. The stated annual 396.8 mm for the first row differs from the sum of its twelve months (396.4 mm); the second row's stated 376.1 mm differs from its sum (376.2 mm) by rounding. Logged in the correction/verification registers. The reader should substitute local data.
- Assumed, unverified: C = 0.8; 15 and 20 L/p/d allowances (not taken from a primary source; use A01/WHO emergency figures after verification); first-flush 1–2 mm; gutter fall 1:100; headroom and dead depth; leak-test thresholds; two-year start-full limitation of the bisection (s7.6, handled by the roof ceiling).
- Calculation: review/calc/B05_cistern_calc.py, author run only; no independent re-run. Verification level: draft, calculation-checked once. Not source-verified for hazards, not specialist-reviewed, not field-tested.
- Not covered: lime plaster/cistern lining recipes, ferro-cement mixes, ceramic jar firing, water-quality testing, pump/lift options, groundwater, springs, qanat-type tunnels, greywater reuse, irrigation demand.
