# B07 Ch2 — Grass fire in the savanna: sizing fire behaviour from fuel and spread, building firebreaks, and burning early to protect the late season

Additive draft, UTC 2026-12-04. Volume B07 (Tropical savannas and grasslands). Status: DRAFT. Arithmetic run by script (review/calc/B07_ch2_grassfire_calc.py, output in B07_ch2_grassfire_calc.out.txt). Byram's intensity and flame-length formulas, the 18 600 kJ/kg heat yield and the slope doubling rule were read from sources dated 2026-12-04 (section 20). Fuel loads, consumption fraction, break-width factors, work rates and back-fire speed are ASSUMED planning values, not measured and not taken from a primary source. No field test, no specialist (fire-management) review.
Cross-references: B07 Ch1 (pond and tank water as fire reserve and as refuge); A01 (burns, smoke, heat illness first aid; shelter siting); A04 (marked stick, tape, level, stakes, timing by pulse or counted breaths); A06 (building and roof materials; thatch is a fuel); B02 Ch H (wood supply); B03 (prairie grass fire, same physics, cold-climate fuel); C08 (warming and desertification); D02 (alkali/soap, wet-down additives not needed here).

## 1. Purpose
In a savanna the grass is the fuel and the dry season dries it. Fire is a normal part of the system, so the question is not how to stop all fire but how to (a) know how hot and fast a grass fire will be, (b) keep it away from houses, stores, thatch, crops and people with a bare strip, a burnt strip, or both, and (c) use small, early, cool fires to burn off fuel so that the late-season fire cannot become large. This chapter gives a method that needs only a stick, a tape or rope, a watch or counted breaths, a hoe or rake, and arithmetic.

## 2. Principles
1. **Fire needs fuel, dryness and wind.** Cut the fuel (bare strip), wet it, or burn it under mild conditions beforehand.
2. **Intensity is the heat released per metre of fire front per second.** Byram's fireline intensity: I = H × c × w × r, with H the heat yield of the fuel (kJ/kg), c the fraction consumed, w the dry fuel load (kg/m²) and r the spread rate (m/s). Units: kJ/kg × kg/m² × m/s = kJ/(m·s) = kW/m.
3. **Flame length grows slowly with intensity**: L = 0.0775 × I^0.46 (m, I in kW/m). Doubling the intensity raises flame length by about 38 % (2^0.46 = 1.375), not 100 %. Doubling the spread rate or the fuel load doubles I.
4. **Speed matters more than load for personal safety.** A fire at 2 m/s outruns a person walking at about 1.5 m/s (Table 3).
5. **Slope speeds fire upslope.** The McArthur rule of thumb: rate of spread roughly doubles for every 10 degrees of upslope (Table 2). A rule of thumb, not a law; steep, windy slopes can be worse.
6. **Heat travels three ways**: radiation to people and thatch (the main danger beyond the flame), convection and wind-blown burning grass and ember, and direct flame contact. A break stops direct contact and reduces radiation only if wide enough; it does not stop embers.
7. **A fire burns out into already-burnt ground and stops.** A strip burnt early becomes a break that costs no digging, which is why controlled early burning and bare strips are used together.
8. **Estimates from tables are only starting points.** Every spread rate in this chapter must be replaced by the locally timed rate (section 5.2) before it is relied on.

## 3. Prerequisites
A04 (stakes, tape or rope, timing); arithmetic with exponents (a pocket-free method for I^0.46 is given in section 7.3); A01 first aid for burns and smoke; B07 Ch1 water storage planned so water is available at the settlement edge. No electricity or computing needed.

## 4. Inputs, assumptions and conditions
| Quantity | Symbol | Value used | Basis |
|---|---|---|---|
| Heat yield of grass | H | 18 600 kJ/kg | Value used by CSIRO's Amicus model for eucalypt/grass intensity (s21); applies to dry fuel; treat as the same order for savanna grass |
| Fraction consumed | c | 0.9 | ASSUMED for fully cured grass; lower if green or trampled |
| Dry fuel load | w | 0.2, 0.4, 0.8 kg/m² | ASSUMED light, medium, heavy savanna grass; MEASURE locally (section 5.1) |
| Spread rate | r | 0.1–2 m/s | ASSUMED range; MEASURE locally (section 5.2) |
| Walking speed | | 1.5 m/s | ASSUMED over rough, grassy ground; a person carrying a load or a child is slower |
| Break factor | k | 2, 3, 5 × flame length | ASSUMED planning factors, not from a source; see section 7.4 |
| Scraping rate | | 15 m² per person-hour | ASSUMED, to bare soil with a hoe; measure your own |
| Back-fire speed | | 0.02 m/s | ASSUMED: slow fire burning against the wind or downslope |
Operating conditions:
- **Standard**: time to build breaks and burn early before the grass is fully cured; people, hoes, rakes, green branches, water.
- **Resource-constrained**: few people, no water tank: narrow bare strip around the most valuable thing (store, seed, dwelling) and burn only with enough people.
- **Emergency**: a fire is approaching and breaks do not exist: section 8.5.
- **Last resort**: a fire is on you and escape is impossible: section 8.6; survival is not assured, and this is not validated.

## 5. Tools and how to make them
### 5.1 Fuel-load sample (measures w)
Mark a 1 m × 1 m square with four pegs and string (4 m of string). Cut all grass to ground level with a knife or sickle, collect it, let it dry in shade for several days until it snaps, and weigh it on a balance. Without a scale, use the A04 balance beam with known stones, or compare to a measured bag: a measured volume packed the same way. w (kg/m²) = dry mass of the square in kg. Take at least five squares in different spots; use the mean and also the heaviest. UNVERIFIED: how the field-dried mass relates to oven-dry mass; the error is typically small for fully cured grass but has not been measured here.
### 5.2 Spread-rate measurement (measures r)
On a small, safe, early-season test fire (section 8.2) or on a distant fire seen from a safe place, set two stakes a known distance apart in line with the fire's direction (20 m). Time the front from stake to stake by counted breaths (A04 calibrated count) or a watch. r = distance ÷ time. Example: 20 m in 40 s gives 0.5 m/s. Repeat three times and use the largest.
### 5.3 Hoe, rake and swatter
Wide-bladed hoe or any flat blade on a 1.2–1.5 m handle (forged blade A04; sharpened shell or bone blade as a substitution). Rake: forked branch with tines, or a bundle of green branches lashed to a pole. Fire swatter: a wet sack on a pole or green leafy branch about 1.2 m long, to beat out small flames at the edge of a burn.
### 5.4 Water carrier
Buckets from B07 Ch1, skins or clay pots; a pole with two buckets. Water supports break edges; it does not replace the break.
### 5.5 Protective clothing
Long sleeves and trousers of cotton or wool (not synthetic, which melts), cloth over mouth and nose, boots or thick leather, wide-brimmed hat. UNVERIFIED as to protection against radiation; it reduces burns from sparks and brief heat only.

## 6. Substitution rule
No procedure here may end at "obtain a manufactured part". If a hoe is not available, use a digging stick and a heavy flat stone as a scraper; if there is no sack, use a green leafy branch or a wetted hide; if there are no scales, use volume packing; if there is no watch, count breaths (A04). If the wind is too strong or the grass too dry to burn safely, do not burn: build breaks and wait (see 7.5).

## 7. Calculations with worked examples
### 7.1 Fireline intensity
Formula: I = H × c × w × r.
Worked example: H = 18 600 kJ/kg, c = 0.9, w = 0.4 kg/m², r = 0.5 m/s. I = 18 600 × 0.9 × 0.4 × 0.5 = 3 348 kW/m (script assertion).
### 7.2 Flame length
Formula: L = 0.0775 × I^0.46.
Worked example: 3 348^0.46 = 41.82; L = 0.0775 × 41.82 = 3.24 m. Note: this is a flame length of a grass fire as modelled for the formula, not a guarantee; wind and flame tilt change the real picture.
### 7.3 Doing the exponent without a calculator
Use the table; or use the doubling rule: each doubling of I multiplies L by 1.375. From 1 m flame (I ≈ 260 kW/m): 2 m ≈ 1 172 kW/m, 4 m ≈ 5 289 kW/m (script).
### Table 1 — Intensity and flame length (c = 0.9, H = 18 600)
| w (kg/m²) | r (m/s) | I (kW/m) | L (m) |
|---|---|---|---|
| 0.2 | 0.1 | 335 | 1.1 |
| 0.2 | 0.5 | 1 674 | 2.4 |
| 0.2 | 1.0 | 3 348 | 3.2 |
| 0.2 | 2.0 | 6 696 | 4.5 |
| 0.4 | 0.1 | 670 | 1.5 |
| 0.4 | 0.5 | 3 348 | 3.2 |
| 0.4 | 1.0 | 6 696 | 4.5 |
| 0.4 | 2.0 | 13 392 | 6.1 |
| 0.8 | 0.1 | 1 339 | 2.1 |
| 0.8 | 0.5 | 6 696 | 4.5 |
| 0.8 | 1.0 | 13 392 | 6.1 |
| 0.8 | 2.0 | 26 784 | 8.4 |
Limitation: these are modelled values for assumed inputs. Formula source (Byram, via Wilson 1980) was developed for wildland fuels in general; its accuracy in a given savanna is UNVERIFIED.
### Table 2 — Slope effect on spread rate (flat r = 0.5 m/s, McArthur doubling rule)
| Upslope angle (°) | r (m/s) |
|---|---|
| 0 | 0.50 |
| 5 | 0.71 |
| 10 | 1.00 |
| 15 | 1.41 |
| 20 | 2.00 |
Formula r_slope = r_flat × 2^(angle/10). Rule of thumb only; interpolation between 0 and 10° is approximate.
### Table 3 — Time to reach you and distance a walker can cover (D = 100 m)
| r (m/s) | Arrival time (s) | Walker at 1.5 m/s covers (m) |
|---|---|---|
| 0.1 | 1 000 | 1 500 |
| 0.5 | 200 | 300 |
| 1.0 | 100 | 150 |
| 2.0 | 50 | 75 |
| 4.0 | 25 | 38 |
Reading it: in the time a 100 m-distant fire arrives, the walker moves the listed distance. At 2 m/s and above, a person on foot cannot outwalk the front in open grass; at 1 m/s it takes a walk of 150 m, in a direction away from the fire, to stay ahead for 100 s only if the route is clear. Do not rely on outrunning a fire.
### 7.4 Firebreak width
Planning rule (ASSUMED, not from a source): bare-soil width W = k × L, with k = 3 as a first choice, 2 at the minimum for low, slow fires, 5 for valuable thatch and stores. Break width is not a guarantee against embers and spotting; breaks have failed on every continent.
### Table 4 — Break width from flame length (m)
| w | r | L (m) | k = 2 | k = 3 | k = 5 |
|---|---|---|---|---|---|
| 0.2 | 0.1 | 1.1 | 2.2 | 3.4 | 5.6 |
| 0.4 | 0.5 | 3.2 | 6.5 | 9.7 | 16.2 |
| 0.8 | 1.0 | 6.1 | 12.3 | 18.4 | 30.7 |
| 0.8 | 2.0 | 8.4 | 16.9 | 25.3 | 42.2 |
Worked example: medium fuel (w = 0.4), measured r = 0.5 m/s: L = 3.2 m, W (k = 3) = 9.7 m ≈ 10 m. A 4 m scraped strip would be too narrow by this rule; reduce risk by making the strip around a smaller area, adding a burnt buffer outside it (8.3), and keeping thatch and stores far from the edge.
### 7.5 Labour
Formula: person-hours = length × width ÷ rate. Example: 300 m × 300 m square settlement, perimeter 1 200 m; 4 m wide strip = 4 800 m²; at 15 m² per person-hour = 320 person-hours = 40 person-days of 8 hours; at 2 m wide = 20 person-days (script). A 10 m wide break would need 100 person-days by hand: scraping alone cannot make a wide break, so combine a narrow scraped line with an early burn (8.3), which costs far less labour.
### 7.6 Time for a back-burn strip
Formula: t = width ÷ back-fire speed. Example: a 10 m strip at 0.02 m/s burns in 500 s (about 8 minutes). The 0.02 m/s is ASSUMED, not measured; measure on the first strip.

## 8. Procedure
### 8.1 Plan before the dry season (standard)
1. Survey the settlement with a tape and A04 level. Mark what must not burn: dwellings, stores, seed, animals' night enclosure, thatch, woodpile (keep stacked wood at least 20 m from buildings: ASSUMED).
2. Measure w (5.1) in the main fuel and on the windward side.
3. Plan the break at the settlement edge: a scraped line on the downwind side first (the side the fire will come from in the usual dry-season wind: observe and record it).
4. Plan water points: place buckets, pots and swatters at 20 m intervals around the break.
### 8.2 Test fire on a small plot (cool, early dry season)
1. Choose a calm morning with grass still partly green or damp with dew, wind light and steady (a thin streamer of grass or smoke leans only slightly), and no wind change forecast by clouds or observation. UNVERIFIED as a safe weather window; consult local elders and the record.
2. Scrape a 3 m wide line around a 20 m × 20 m plot; station at least two people per side with swatters and water.
3. Light the downwind side first so that the fire backs into the wind and burns slowly (back-fire). Wait until a burnt strip at least 5 m wide has formed, then light the upwind side.
4. Time the front across two stakes (5.2) and record r. Record flame length by sighting against a marked stick.
### 8.3 Early burning to protect the late season
1. When tests show cool, slow fires, burn blocks 50–100 m wide around the settlement, working in blocks, never lighting more than two people can watch.
2. Burn against the wind or downslope (back-fire) so that flames are short; do not burn upslope with a following wind.
3. Burn only on a day when the fire stays in the scraped line. Extinguish all edges before leaving; check every two hours for 24 h for burning clumps and dung.
4. Record the date and the area burnt; unburnt patches left for wildlife and for grazing reserve.
CONSEQUENCES OF NOT BURNING: a late-season fire in uncut heavy fuel (Table 1 gives 4.5–8 m flames) cannot be stopped by hand. Early burning shifts the risk to the cool season. (Statement of principle; local effects on grazing, trees and soil are not evaluated here.)
### 8.4 Scraped break (resource-constrained)
Scrape grass and roots to bare soil in a strip as wide as labour allows (7.5), pile the scrape to the inside, and keep it clear of regrowth. Do not leave piles of dry grass on the strip. Thatch roofs: remove loose grass near the eaves and keep roof wet if there is water to spare.
### 8.5 Fire approaching (emergency)
1. Ring the alarm and send children, the sick and animals to the lowest-fuel place: a burnt area, a bare strip, a stream bed or pond edge (B07 Ch1). Water and burnt ground are the safest places in grass.
2. Estimate arrival time as distance ÷ rate (Table 3). If the front will arrive in under 2 minutes, do not fight it; take cover (8.6).
3. Light a back-burn from a bare strip only if a trained team is in position and there is a firm wide line behind them; a back-burn that escapes makes things worse. This is hazardous: UNVERIFIED improvisation; specialist (fire-management) review required.
### 8.6 Caught in grass fire (last resort)
Move to ground already burnt, or to the downwind side of a large bare patch or water. Lie face-down on bare ground, cover the face and skin with cloth, breathe through wet cloth, and let the front pass; the front passes in tens of seconds in grass, the heat is mostly radiation (widely stated in fire-safety guidance; not verified in this project, and the claimed benefit of lying on bare ground is UNVERIFIED). Do not run through the front into unburnt fuel. This is a survival act, not a validated procedure.

## 9. Drawings
Figure B07-F02 (development/illustrations/B07/B07-F02-grass-fire-break-section-and-intensity.svg): top view of a settlement edge with a scraped line, a burnt buffer and the wind direction; and a chart of flame length versus intensity with the worked example marked. Monochrome, labelled, not to scale; the chart is plotted from the script.

## 10. Measurements, tolerances and logs
Log (paper): date, time, wind (leaning of grass and smoke), grass state (green / part-cured / cured), w (mean and highest of five squares), r (3 timings, largest), flame length (against a marked stick), break width, number of people. Tolerance: r from 20 m and a stopwatch-free count has an error of at least ±10 s per 40 s (25 %), so use the largest of three timings and the table to the next higher row.

## 11. Inspection and tests
Before the season: walk the break; measure width at five points; check it is bare and unbroken. After each burn: re-inspect edges. Test hoe and swatter by hand. Paper-only walkthrough: a reader should be able to compute Table 1 row 0.4/0.5 from the formulas alone: I = 3 348 kW/m, L = 3.2 m.

## 12. Failure modes and troubleshooting
| Failure | Cause | Remedy |
|---|---|---|
| Fire jumps the break | Break too narrow for flame length; embers; wind | Recompute W with the larger r; widen; burn a buffer; move valuables |
| Back-burn runs away | Lit upwind, wind change, too little line | Stop lighting; defend the line; do not light further blocks |
| Break regrows | Roots left | Scrape deeper; repeat after first rains |
| Thatch ignites | Embers | Keep roof wet; thatch away from edge; metal or earth roof (A06) |
| Underestimated r | One timing, fire in a gust | Take three timings; use largest |

## 13. Maintenance
Re-scrape breaks every dry season; clear before the grass cures. Mend tools. Replace water. Keep a written fire record and compare year to year (flame length vs w).

## 14. Resource use
Labour dominates (7.5): 20–40 person-days for a 300 m square at 2–4 m. Water 10–20 L per person for tool wetting; fuel and tools are on hand. Early burning uses little labour but needs trained people.

## 15. Environmental limits
Not to be used in forest, peat or heavy slash fuels (different fire behaviour); winds above those for which the grass leans heavily; or when relative humidity and fuel moisture are unknown and the season is the hot, dry, windy peak. Burning removes ground cover and exposes soil to erosion (see proposed Ch on erosion); smoke is a health hazard to those with lung disease.

## 16. Risks and hazards
Burns, smoke inhalation, heat illness, escaped fires, loss of life. Never light a fire alone. Always have water and a retreat. Children and the sick away from the burn. A person with lung or heart disease should not work at the edge. The planning rules in 7.4 are ASSUMED and are not safety guarantees.

## 17. Notes on checks
Table 1–4 and the labour and back-burn figures were produced by one script run; the first value I = 3 348 was also checked by hand. Not independently re-run by a second person. Exponent 0.46 and coefficient 0.0775 verified against Wilson's erratum page; the 0.237 coefficient on the same page is a different (Albini) flame-length relation for forest fuels and is NOT used here.

## 18. Paper forms
Fire log (see section 10 list of columns): Date | Time | Wind | Grass state | w mean | w max | r (3 timings) | L | Break width | People | Notes. Break inspection form: Point 1–5 width (m) | Bare? | Fuel within 2 m? | Action.

## 19. Cross-references
B07 Ch1 (water), A01 (first aid, shelter), A04 (measuring, timing), A06 (thatch alternatives), B03 (prairie fire), C08 (warming, wildfire risk). Proposed B07 chapters: livestock and disease, cropping and grain storage, building against termites and heat, heat illness, mosquito-borne disease, erosion on grazed land, wells and sand dams.

## 20. Sources and verification status
Status: DRAFT; source-checked for formulas only; calculation-run once; no second-person re-run; no field test; no specialist review; no print proof.
s21. CSIRO Amicus, "Fire model library", research.csiro.au/amicus/resources/model-library/, read 2026-12-04: heat yield 18 600 kJ/kg assumed for intensity; McArthur slope rule of doubling flat-ground spread per 10° upslope; Cheney, Gould and Catchpole (1998) Int. J. Wildland Fire 8:1-13 model exists for grasslands (its coefficients were NOT read and are NOT used here).
s22. Wilson, R. 1980. Reformulation of forest fire spread equations in SI units. USDA Forest Service Research Note INT-292 (errata page), research.fs.usda.gov/download/treesearch/33592.pdf, read 2026-12-04: Byram's intensity in kW/m and L = 0.0775 I^0.46 m.
Unverified: fuel load figures, consumption fraction, break factor k, scraping and back-fire rates, weather windows for burning, survival guidance in 8.5–8.6, effect of early burning on savanna ecology, and applicability of the formulas to local grass.
