# A06 Ch2 supplement — Does the ground carry the wall, and does the wall stand? Bearing width, eccentric load and free-standing wall thickness
Additive draft. Extends original Vol 6 Ch2 §3.7 (Does the ground carry the load?), §3.3–3.4 (trench and footing quantities), §4.1 (stone and mortar quantities), and Pass 3 addendum items A7 and E. Nothing in the original is replaced. Status: DRAFT, calculation-checked (review/calc/a06_foundation_wall_calc.py and .out.txt), not engineer-reviewed, no field test. Unit weights, snow and wind pressures below are PLANNING VALUES to be replaced by local measurement; soil values are presumptive, not measured.

## 1. Purpose
Give a builder with no software a way to (a) turn a wall and roof into a load per metre of foundation, (b) choose a footing width for the soil actually found, (c) check that wind or roof thrust does not tip the load off the footing, and (d) set the minimum thickness of a free-standing wall (garden wall, enclosure, gable, kiln or smokehouse wall). It also re-checks the original §3.7 and quantity figures.

## 2. Principles
1. Line load N (kN per metre of wall) = wall weight + roof and snow reaction. 1 tonne-force = 9.807 kN.
2. Bearing pressure q = N / B (kPa, with N in kN/m and B in m). Safe if q ≤ the allowable bearing value of the soil at the founding level.
3. Net pressure: soil removed from the trench weighs about as much as the gravel or masonry that replaces it, so only the extra load (wall and roof) is carried. For the original rubble trench, (19 − 18 kN/m³) × 1.8 m × 0.6 m = 1.1 kN/m, negligible. Do not add the full footing weight again.
4. Eccentricity: if the load acts e metres from the footing centre, edge pressures are q = (N/B)(1 ± 6e/B). The footing stays in compression everywhere only while e ≤ B/6 ("middle third"). Ground cannot pull on a footing, so beyond B/6 one edge lifts and the other edge pressure rises quickly.
5. A free-standing wall resists wind by its weight. About the toe: overturning moment per metre = p h²/2; restoring moment = g t h × t/2 = g t² h/2. Factor of safety FS = g t² / (p h²). To keep the wall base in full compression (no tension credited to earth or lime mortar), require M/N ≤ t/6, i.e. t ≥ √(3 p h / g). Use the larger of the thickness for FS = 1.5 and the no-tension thickness.
6. Sliding: wind force p·h per metre against friction μ·W; μ ≈ 0.25 sand, 0.35 gravel (IBC Table 1806.2 coefficients; see §20).

## 3. Prerequisites
Original §3.1 (frost depth), §3.3 trench shoring, Pass 3 addendum C (trench safety). Ability to weigh a measured volume of wall material (A05 steelyard or balance), and to use A10 square/root reference cards. A06 Ch1 supplement for member sizing.

## 4. Materials and 5. Tools (and how to make them)
- Pit-and-barrow soil check (original §3.7), a straight 2 m rod and a ruler, a plumb line (stone on cord), a water level (clear tube).
- Unit-weight bucket test (replaces any tabulated density): fill a straight-sided bucket or box of measured inside dimensions with the real wall material at wall density (rammed or trowelled as in the wall), weigh it on a verified balance. g (kN/m³) = 9.807 × mass(kg) / volume(m³) / 1000. Example: a 20 L (0.020 m³) bucket holding 34 kg gives 1,700 kg/m³ = 16.7 kN/m³. Make the 'bucket' from planks if no bucket exists; calibrate its volume by filling with water, 1 L = 1 kg.
- Loaded-barrow probe, three loads of known weight (sacks of earth or grain weighed on the balance).
- Nothing in this chapter requires a manufactured part.

## 6. Substitutions
No balance: estimate wall weights from Table 1 and treat the result as ±15 %; widen footings accordingly. No measured soil: use 75 kPa (Pass 3 addendum A7) only for undisturbed dry gravel, sand or stiff dry till; use 50 kPa for any clay or silt you have not seen dry; below 50 kPa (soft, wet, organic) do not build a loaded wall without a gravel pad at least 30 cm thick and a wider footing, or move the site.

## 7. Steps (standard condition)
1. Dig the pit (original §2.1) and identify the soil at founding level. Record colour, moisture, how it feels and the barrow-probe result.
2. Choose wall material, thickness t and height h. Find g from the bucket test or Table 1.
3. Wall load w_w = t × h × g. Add the roof reaction R = (D + Cb × Ss) × (S/2 + O) where D roof dead load (kPa), Ss ground snow load (kPa), Cb 0.8, S roof span between bearing walls (m), O overhang (m). Per metre of wall.
4. N = w_w + R. Choose allowable q from Table 3 (or 50/75 kPa fallback). Required B = N / q. Round up to the next 5 cm. Do not go below original §3.3 minimum widths (≥ 45 cm; 1.5 × t).
5. Check eccentricity if the roof pushes outward, wind loads a tall wall, or earth is piled on one side: e = M/N must be ≤ B/6; if not, widen the footing on the loaded side or add buttresses (Pass 3 addendum E) or tie the wall top into a bond beam (original V6C1).
6. For free-standing walls use Table 5 for t, then check the footing under it the same way (N = t h g, e = M/N).
7. Record all inputs in the building log (original §3.8 checklist).

## 8. Drawings
Plate A06-P02 (development/illustrations/A06/): not to scale; section of wall and footing with N, B, q, kern, and a free-standing wall under wind, parts 1–9 numbered.

## 9. Measurements and 10. Formulas with worked examples and tables
Table 1. Wall weight per metre, h = 2.4 m (assumed unit weights g: cob/adobe 17, rammed earth 19, brick 18.1 (ASCE medium-absorption brick 115 lb/ft³, from the ASCE lookup page; others ASSUMED), rubble stone masonry incl. mortar 23 kN/m³). w_w = t h g. (Script output.)
| t (m) | cob/adobe | rammed earth | brick | rubble stone |
|---|---:|---:|---:|---:|
| 0.30 | 12.2 kN/m (1.25 t) | 13.7 (1.39 t) | 13.0 (1.33 t) | 16.6 (1.69 t) |
| 0.45 | 18.4 (1.87 t) | 20.5 (2.09 t) | 19.5 (1.99 t) | 24.8 (2.53 t) |
| 0.60 | 24.5 (2.50 t) | 27.4 (2.79 t) | 26.1 (2.66 t) | 33.1 (3.38 t) |
Re-check of original §3.7: a 45 cm cob wall, 2.4 m high, is 17.3–20.5 kN/m (1.76–2.09 t/m) for g = 16–19 kN/m³, so the original "≈ 2 t per metre" holds.

Table 2. Roof reaction R on one wall, span 5 m, overhang 0.6 m, Cb = 0.8, Ss as a free parameter (Alberta Ss UNVERIFIED here; use the best local record). (Script output.)
| Roof | D (kPa) | Ss = 1.0 | Ss = 1.5 | Ss = 2.0 |
|---|---:|---:|---:|---:|
| Boards and shingles | 0.5 | 4.0 kN/m (0.41 t) | 5.3 (0.54 t) | 6.5 (0.66 t) |
| Thatch or bark | 1.0 | 5.6 (0.57 t) | 6.8 (0.70 t) | 8.1 (0.82 t) |
| Wet sod | 3.0 | 11.8 (1.20 t) | 13.0 (1.33 t) | 14.3 (1.45 t) |
Result against original §3.7: original gives "roof and snow 0.5–1 t/m" (4.9–9.8 kN/m). That holds for light and thatch roofs, but a wet sod roof is 1.2–1.45 t/m by this arithmetic, above the stated range. D values and the 0.8 factor are assumed here, not sourced (the 0.8 basic snow factor is quoted in an NBCC-2015 worked example from a secondary source only).

Table 3. Presumptive vertical bearing values, IBC 2021 Table 1806.2 (psf, as published; kPa = psf × 0.04788). These are US model-code values for conventional design, not Alberta-adopted values, and need local judgement.
| Soil class | psf | kPa |
|---|---:|---:|
| Crystalline bedrock | 12,000 | 575 |
| Sedimentary and foliated rock | 4,000 | 192 |
| Sandy gravel and gravel (GW, GP) | 3,000 | 144 |
| Sand, silty or clayey sand, silty or clayey gravel | 2,000 | 96 |
| Clay, sandy clay, silty clay, clayey silt, silt, sandy silt | 1,500 | 72 |
Compared with original: "firm gravel ≈ 150 kPa" is consistent with 144 kPa for clean sandy gravel (not for any gravel), and the Pass 3 value 75 kPa is consistent with the clay and silt class. The wetter the clay, the less these numbers mean; the code values assume the soil is not soft, organic, or frozen-then-thawed.

Table 4. Required footing width B = N / q (m), per metre of wall. (Script output.)
| N (kN/m) | q = 50 | q = 75 | q = 96 | q = 144 |
|---|---:|---:|---:|---:|
| 20 | 0.40 | 0.27 | 0.21 | 0.14 |
| 30 | 0.60 | 0.40 | 0.31 | 0.21 |
| 40 | 0.80 | 0.53 | 0.42 | 0.28 |
| 50 | 1.00 | 0.67 | 0.52 | 0.35 |
| 60 | 1.20 | 0.80 | 0.62 | 0.42 |
Worked example A (original §3.7, re-checked). 45 cm cob wall 2.4 m high (18.4 kN/m) with a light roof reaction 5.3 kN/m: N = 23.7 kN/m. On 0.60 m: q = 39.5 kPa < 50. The original total of 2.5–3.0 t/m (24.5–29.4 kN/m) gives 40.9–49.0 kPa on 0.60 m: under 50 kPa as the original says, but with only 2 % margin at the top of the range, so §3.7 should not be read as safe on wet clay without the 75 kPa vs 50 kPa distinction above.
Worked example B (sod roof). Same wall with a sod roof, Ss = 1.5: N = 18.4 + 13.0 = 31.4 kN/m. On 0.60 m: q = 52.3 kPa. That is above 50 kPa (soft or wet clay not acceptable) and below 75 kPa (acceptable on dry gravel or stiff dry till). Required width on 50 kPa soil: 31.4 / 50 = 0.63 m, so use 0.65 m, or 0.60 m only on soil proven firm.
Worked example C (eccentricity). N = 40 kN/m on B = 0.60 m centred: q = 66.7 kPa. With e = 0.05 m: q max = 100.0, q min = 33.3 kPa (kern limit B/6 = 0.100 m). With e = 0.10 m: q max = 133.3, q min = 0. With e = 0.15 m: q max would be 166.7 with "−33 kPa" which cannot exist; the edge lifts and the real maximum is higher than 166.7 kPa (not computed here). Wind on a 2.4 m wall at p = 0.6 kPa gives M = 0.6 × 2.4²/2 = 1.73 kN·m/m; with N = 30 kN/m, e = 0.058 m, inside the kern for B = 0.60.

Table 5. Minimum thickness t (m) of a free-standing wall, no roof restraint; governing of FS = 1.5 and the no-tension rule; per metre run. (Script output; rows g = 17 earth and g = 23 stone.)
| h (m) | p (kPa) | earth g = 17 | stone g = 23 |
|---|---:|---:|---:|
| 1.2 | 0.4 | 0.29 | 0.25 |
| 1.2 | 0.6 | 0.36 | 0.31 |
| 1.2 | 1.0 | 0.46 | 0.40 |
| 1.8 | 0.4 | 0.36 | 0.31 |
| 1.8 | 0.6 | 0.44 | 0.38 |
| 1.8 | 1.0 | 0.56 | 0.48 |
| 2.4 | 0.4 | 0.45 | 0.39 |
| 2.4 | 0.6 | 0.55 | 0.47 |
| 2.4 | 1.0 | 0.71 | 0.61 |
Worked example D. Garden wall of cob, h = 1.8 m, wind p = 0.6 kPa (assumed), g = 17: FS = 1.5 gives t = √(1.5 × 0.6 × 1.8² / 17) = √0.1715 = 0.41 m; no-tension gives t = √(3 × 0.6 × 1.8 / 17) = √0.1906 = 0.44 m. Use 0.45 m (h/t = 4.0). Sliding check, 45 cm × 2.0 m wall, H = 0.6 × 2.0 = 1.2 kN/m against W = 17 × 0.45 × 2.0 = 15.3 kN/m: FS_slide = 0.25 × 15.3 / 1.2 = 3.2 on sand, 4.5 with μ = 0.35. Not a governing check at these heights. Because the table treats the full wind pressure as applied at the full height, includes no gust or suction coefficients and credits no lime-mortar tension, it is a simplified planning method.
Worked example E (original quantities). Cabin 4 × 5 m, 45 cm wall: centreline perimeter 2(4 − 0.45) + 2(5 − 0.45) = 16.2 m; gross wall 16.2 × 0.45 × 2.4 = 17.5 m³; less one door 0.9 × 2.0 and two windows 0.9 × 0.9 (3.42 m² × 0.45 = 1.5 m³) = 16.0 m³ net. Loose stone 1.2–1.4× = 19.1–22.3 m³ (original "roughly 20 m³" ✓). Mortar 0.25–0.35× = 4.0–5.6 m³ (original 4–6 ✓). Rubble trench: 18 m × 0.6 × 1.8 = 19.4 m³ (original ~19 ✓); at 1.5–2 m³ per person-day = 9.7–13.0 person-days (original 10–13 ✓); gravel 15–17 m³ at 1.6–1.8 t/m³ = 24–31 t (original 25–30 ✓, bulk density assumed).

## 11. Inspection and tests
Before building: pit log; barrow probe; drain test (original §2.2). During: check footing level with the water level; check the trench base is undisturbed, not loosened or puddled. After first load stage (one wall course, then at wall top): measure settlement against a fixed datum (a stone pillar set outside the loaded area); more than about 5 mm differential settlement over 3 m in the first month, or any widening crack, means stop and widen or underpin. The 5 mm figure is a planning trigger, UNVERIFIED. Free-standing walls: plumb check weekly in the first storm season.

## 12. Failure modes and 13. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Diagonal crack from corner or opening, widening | differential settlement, soft spot | stop loading, find soft spot, widen footing, gravel pad, add bond beam |
| Wall leans outward at top | roof spread, no tie | install tie beam or collar ties; add buttress |
| Free-standing wall leans, gaps open at base on windward side | t below Table 5, or soil softened at toe | rebuild thicker or add buttresses at 3–4 m; drain toe |
| Footing sinks at one end | trench base disturbed or wet | remove loose soil, replace with rammed gravel in 15–20 cm lifts |
| Frost heave of one wall section | water + silt + frost (original §3.1) | deeper footing, gravel, drain |

## 14. Maintenance
Keep ground sloped away; clear daylight drain each spring; re-check plumb and level marks each spring and after the first heavy rain or thaw; repair mortar before frost.

## 15. Resource use
Wider footings use more stone or gravel and labour; thicker walls use proportionally more material (volume ∝ t). Table 4 shows how a 50 % better soil cuts the width by about a third.

## 16. Environmental limits
Values presume non-frozen, not-saturated soil. Frozen or thawing ground can carry more or less than the table; do not found a loaded wall on ground that has just thawed. Wind and snow values are parametric: central-Alberta design values were not verified in this run.

## 17. Risks
Collapse of a wall under construction; trench collapse (Pass 3 addendum C); overloaded soil on a heavy sod roof. Specialist or experienced-mason review before any wall over 3 m high, any load-bearing masonry carrying people or stored grain above, any building on fill, peat, soft clay or slopes, and any free-standing wall near children or a path.

## 18. Conditions
- Standard: measure g, identify soil, use Tables 3–5, check kern, build in the May–September season (original §1).
- Resource-constrained: no balance, no test pit labour — use Table 1 with +15 %, use 50 kPa on any clay, build thicker rather than taller, add buttresses.
- Emergency (short-term shelter): lighter roof, shorter wall; do not occupy beneath a sod roof on an unproved footing; watch cracks daily; keep people out of the lee of free-standing walls in wind.
- Last resort: if no soil check is possible, widen the footing to 1.5× the Table 4 value for q = 50, found on gravel pad, and keep walls under 2 m and roof light.

## 19. Cross-references
Original Vol 6 Ch2 §2 (site), §3.1 (frost), §3.3–3.8, §4.1, Pass 3 addendum A7, C, E; Vol 6 Ch1 (bond beams, tie beams, A06 Ch1 supplement); A05 (steelyard, balance); A04 (levels, squaring); A10 reference cards (squares and roots, planned).

## 20. Sources and verification status
- IBC 2021 Table 1806.2 (ICC, codes.iccsafe.org, via a search result page and up.codes; values in psf for the rock, gravel, sand and clay classes; lateral sliding coefficients 0.70 / 0.35 / 0.35 / 0.25 as listed there; accessed 2026-12-03). The 4,000 psf sedimentary-rock value and the 0.35 sliding coefficient were read from a secondary reproduction. Not an Alberta code value.
- ASCE minimum design densities, brick 100/115/130 lb/ft³ (15.7/18.1/20.4 kN/m³), from the ASCE lookup page excerpt (accessed 2026-12-03).
- Stone masonry unit weight 23 kN/m³ is an assumption supported only by secondary pages (granite masonry 26.4, sandstone 23.5 kN/m³; stone masonry 2,300 kg/m³ quoted on a social page); UNVERIFIED. Cob, adobe and rammed earth unit weights are ASSUMED; measure them.
- Snow and wind: no Alberta value verified. Cb = 0.8 from a secondary NBCC-2015 example only. D values assumed.
- Formulas (q = N/B, q = N/B (1 ± 6e/B), t² = 3ph/g, FS = g t²/(p h²), friction sliding) are standard statics, run in code; no soil mechanics beyond presumptive values; no bearing-capacity theory, settlement theory or earth-pressure analysis has been done.
- 5 mm settlement trigger, 1.5 safety factor and 15 % no-balance allowance are this supplement's assumptions, UNVERIFIED.
- Not done: no field test, no specialist review, no print proof; Ch3 (roofs) not reviewed against these roof loads.
