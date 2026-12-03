# B06 Ch2 — Water in the rainforest: rain catchment, storage, and making it safe to drink

Additive draft, UTC 2026-12-03/04. Volume B06 (Tropical rainforests). Status: DRAFT. Arithmetic checked by script (review/calc/B06_ch2_water_calc.py, output in B06_ch2_water_calc.out.txt). Source status is stated in s20. Not field tested; no specialist review.
Cross-references: B06 Ch1 (heat, drinking volumes); A01 integrated water and sanitation (development/core/A01-integrated-water-sanitation.md; latrine and well separation); A03 rehydration and disinfectant arithmetic (development/A03/); A07 standards (length, volume, mass; 1 kg water is about 1 L); WATER-ENGINEERING-001 (storage inventory, gravity distribution); B06 Ch3 (shelters, roofs) when written. Figure: development/illustrations/B06/B06-F02-rain-catchment-layout.svg.

## 1. Purpose
Rain is abundant, but rivers and pools in forest are often turbid, carry animal and human waste, and are the main route for diarrhoeal disease. This chapter lets a household or camp (a) collect rain from a roof, (b) size the catchment and the store for dry spells, (c) keep the store from becoming a mosquito nursery, and (d) make any water safe by boiling or a settle-and-disinfect sequence.

## 2. Principles
1. **Yield.** 1 mm of rain on 1 m² is 1 L. Collected litres = plan area (m²) × rain (mm) × runoff coefficient C. Plan area is the horizontal footprint under the roof, not the sloping surface.
2. C is below 1 because of splash, wetting, evaporation and overflow. C = 0.8 is a planning ASSUMPTION for tight smooth roofs; leaf thatch loses more and gives dirtier water (use 0.6 until measured; UNVERIFIED).
3. The first rain after a dry spell washes dust, leaves, droppings and insects off the roof. Divert it (first flush). A published design figure is about 10 L per 50 m² of roof, i.e. 0.2 L/m² (s20).
4. Storage is sized by the dry spell, not by the average. Rainforest rain is plentiful but not uniform; record your own local dry runs and size to them.
5. Clear is not safe. Rain from a roof is cleaner than river water but is still treated as unsafe to drink until boiled or disinfected, unless the catchment and store are demonstrably kept clean.
6. Standing water breeds mosquitoes within days (Ch on insects, to be written). Every opening is screened.

## 3. Prerequisites
A07 (measuring length, volume); B06 Ch1 (daily water needs under heat); A03 (rehydration and chlorination arithmetic); a pot or vessel that can be put on a fire.

## 4. Materials and conditions
- **Standard**: sound roof of smooth material; gutters; down-pipe; first-flush pot; covered store with tap; fine cloth or mesh; cooking pot and fuel.
- **Resource-constrained**: leaf thatch or bark roof; split-bamboo or split-log gutters; clay jars, barrels, lined pits (lined with clay; seepage and contamination risk) or bamboo lengths as stores.
- **Emergency**: no roof or vessel: hang a large cloth or sheet of bark or large leaves by its corners at a slope with a vessel below; or leaf-funnel into a container. Quantities are small; see s7.2.
- **Last resort** (no container, no fire, only turbid surface water): settle 1 hour in the largest vessel available, decant from the top through several layers of clean cloth, then use the best treatment you have and accept residual risk. Drink only when the alternative is not drinking. Never drink water from below a village, latrine, carcass or animal crossing.

## 5. Tools and how to make them
**5.1 Split-bamboo gutter.** Take a straight bamboo section about 10–15 cm across; split it lengthwise in half; knock out inner nodes with a metal or hardwood rod so the channel is clear and smooth. Lay it with a fall of 1–2 cm per metre (s7.4) toward the down-pipe. Fix at 1 m intervals with cord or pegs; overlap joints downstream-end inside. Inspect for leaks after the first storm.
**5.2 Level for the fall.** A string with a small weight and a straight board; or a water-filled clear tube (WATER-ENGINEERING-001, drainage survey). To set a fall of 1% (1 cm per m), raise the high end by 10 cm over a 10 m run.
**5.3 Down-pipe and first-flush pot.** A bamboo section with nodes removed except the lowest, set vertically; at the bottom a pot of volume at least 0.2 L × plan area (s7.2) with a small drip hole (about 2–3 mm) at the base so it empties slowly after the rain stops and is ready for the next. A simple version: a plugged tee: the main flow passes the pot only after it fills; a floating ball or a tilted down-pipe throw directs overflow to the store. Hand-tipping the down-pipe away from the store for the first 5–10 minutes of rain is the lowest-tech method.
**5.4 Screen.** Fine woven cloth (at most about 1 mm openings) tied over the inlet and the overflow. Clean it weekly and after storms.
**5.5 Store.** Any food-safe or inert lidded vessel: clay jar, wood barrel, hollow log lined with clean clay, large gourd, bamboo lengths. A cylinder of diameter D and height H holds π D²H/4 (s7.3). Raise it 30 cm off the ground; tap or dipper 10 cm above the floor so sediment stays behind. Cover completely; the cover is the mosquito barrier.
**5.6 Boiling and settling vessels.** A metal or clay pot; a clean, covered container for cooled water. See s7.5, s11.

## 6. Substitution rule
No step ends at "get a tank" or "get a filter". Store: clay jar, barrel, bamboo. Gutter: split bamboo, a log hollow, folded bark. Disinfection: boiling needs only a pot and fuel; A03 gives chlorine arithmetic if hypochlorite exists; settling and cloth straining reduce turbidity. A sand filter (s9) is a conditioning step, not a disinfector.

## 7. Calculations with worked examples

**7.1 Yield.** Litres = A × R × C (A in m² plan, R in mm). Table 1: C = 0.8 (computed by script).

| A (m²) | R = 5 mm | 10 mm | 20 mm | 50 mm | 100 mm |
|---|---|---|---|---|---|
| 10 | 40 | 80 | 160 | 400 | 800 |
| 20 | 80 | 160 | 320 | 800 | 1600 |
| 30 | 120 | 240 | 480 | 1200 | 2400 |
| 40 | 160 | 320 | 640 | 1600 | 3200 |

*Worked example A.* A 30 m² roof, one storm of 20 mm: 30 × 20 × 0.8 = 480 L. With thatch C = 0.6: 360 L. *Example B (annual, illustrative).* 30 m² at an annual rainfall of 2000 mm (a round figure for a wet lowland, not a measurement of any site), C = 0.8: 30 × 2000 × 0.8 = 48 000 L per year = about 131 L/day average, before first flush and overflow. The average is not the useful number; s7.3 is.

**7.2 First-flush volume.** V_ff = 0.2 L/m² × A. 20 m² → 4 L; 30 m² → 6 L; 50 m² → 10 L. Check: 10 L / 50 m² = 0.2 (s20). Subtract it from every storm's yield when the pot is emptied between storms; with frequent daily rain it is small compared with Table 1.

**7.3 Store sizing.** Store = daily demand × longest expected dry run in days (plus 25% margin). Demand for drinking and cooking for six people at 5 L/person/day = 30 L/day; 7 days → 210 L; 14 days → 420 L. At a comfortable 10 L/person/day (drinking, cooking, minimal washing) = 60 L/day; 14 days → 840 L. At 15 L → 90 L/day; 14 days → 1260 L. In the heat in Ch1 the drinking part alone can exceed the 5 L figure; use Ch1 s8. Volumes: a barrel of diameter 0.60 m and height 0.90 m holds π × 0.6² / 4 × 0.9 = 0.254 m³ = 254 L (script); 0.58 × 0.88 gives 233 L. So 840 L needs about four such barrels. (Source of the 5/10/15 L figures: planning ASSUMPTIONS; humanitarian references give figures of this order but were not read for this chapter.)

**7.4 Gutter capacity (Manning).** Full-flow capacity of a half-round channel of diameter d: area a = π (d/2)²/2; wetted perimeter p = π d/2; hydraulic radius Rh = a/p = d/4; velocity V = (1/n) Rh^(2/3) S^(1/2); Q = aV. Roughness n is a planning ASSUMPTION: 0.012 (smooth) to 0.020 (rough bamboo); not measured here. Storm inflow Q_in = A × i × C / 3600 in L/s, i in mm/h. *Worked example:* A = 30 m², i = 100 mm/h (illustrative heavy-rain intensity, not a local design value), C = 0.8: Q_in = 30 × 100 × 0.8 / 3600 = 0.667 L/s. Gutter d = 0.12 m, S = 0.01, n = 0.020: Q_full = 2.73 L/s (script); half-capacity design value 1.36 L/s ≥ 0.667, so it passes with margin; the same gutter serves up to about 61 m² of roof under these assumptions (script). With d = 0.10, S = 0.01, n = 0.020: Q_full = 1.68, half 0.84 L/s ≥ 0.667; marginal. Table 2 (script, half-capacity values, L/s):

| d (m) | S = 1%, n = 0.012 | 1%, n = 0.020 | 2%, n = 0.012 | 2%, n = 0.020 |
|---|---|---|---|---|
| 0.10 | 1.40 | 0.84 | 1.98 | 1.19 |
| 0.12 | 2.27 | 1.36 | 3.22 | 1.93 |
| 0.15 | 4.12 | 2.47 | 5.83 | 3.50 |

If gutters overtop in a storm, increase the fall or the diameter, split the roof to two gutters, or add a baffle to slow splash. Real flow is less than Manning because of leaves, joints and turbulence.

**7.5 Fuel to boil water.** Heat Q = m c ΔT, c = 4.186 kJ/(kg·K). 10 L from 28 °C to 100 °C: 10 × 4.186 × 72 = 3014 kJ. Dry wood about 15 MJ/kg (assumed) at 10% pot efficiency (open fire, assumed): 3014 / (15 000 × 0.10) = 2.0 kg of dry wood per 10 L, before holding at a boil. Wet forest wood needs more. Plan fuel in A01 firewood chapter terms.

## 8. Method: step by step
1. **Catchment.** Choose the roof with smoothest surface and no overhanging dead branches; sweep it before the rainy season; mark A (plan area, m²) from the floor plan.
2. **Gutter and down-pipe.** Fit gutters (s5.1) with the fall (s5.2); check that every joint drains downhill.
3. **First flush.** At the start of rain, divert the first 0.2 L/m² (s7.2), then connect to the store. After the rain stops, empty the pot.
4. **Store.** Raised, covered, screened at every opening. Dip with a clean, dedicated cup; never put hands in.
5. **Treat.** Boil (s11) or disinfect (A03), then store in a clean covered container, and use a pour spout not a dipping hand.
6. **Log.** Weekly: store level, rain dry-run length, screen cleaned, any wriggling larvae.

## 9. Conditioning a turbid river source (resource-constrained)
Allow to settle in a covered vessel 1 hour or more; decant from the top through folded clean cloth; if available, pass slowly through a layered filter column (gravel at the bottom, coarse then fine washed sand, a cloth at the top; the cloth and top sand layer are removed and washed or replaced when flow drops). This removes sediment and some organisms, not all pathogens, and must be followed by boiling or disinfection. Do not claim a filter makes water safe without testing it, which these materials cannot do here (UNVERIFIED).

## 10. Four operating conditions (summary)
- Standard: roof, gutter, first flush, covered store, boil, store covered.
- Resource-constrained: bamboo and jars; settle and boil.
- Emergency: sheet or leaf catch; drink the first clean catch, boil any rest; fuel allowing.
- Last resort: settle, strain, treat as far as possible; choose the cleanest source; accept the risk and watch for illness (A03).

## 11. Making water safe
**Boiling.** Bring to a rolling boil and keep boiling. WHO states that a rolling boil is sufficient to kill the main waterborne pathogens (bacteria, viruses, protozoa) (s20; the page read gives no time figure). A common published recommendation is to hold the rolling boil for 1 minute, and longer at altitude (UNVERIFIED here; take the figure from the WHO brief WHO/FWC/WSH/15.02 when a printed copy is available). Cool in the covered pot. Boiling does not remove chemical pollution, so do not use water from near mine, oil, dye or industrial remains. If boiling is impossible, use A03's chlorine arithmetic; use only as written there.
**Safe storage.** Treated water must be kept in a covered, narrow-mouthed or tapped container, drawn without hands touching the water. Re-contamination from hands and cups causes much avoidable illness.

## 12. Inspection and tests
Weekly: smell, colour, floating matter; larvae; screen intact; cover on; roof and gutters swept; dead animals or nests cleared. Test for gutter fall by pouring a measured 1 L along the dry gutter: it should run to the outlet without ponding.
Acceptance test for the store: a full day after filling, no leaks; no larvae after 7 days at ambient temperature (a failed test means openings need re-screening).

## 13. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Gutter overflows in storm | fall too small, leaf blockage, roof area too large | increase fall, clean, add second outlet (s7.4) |
| Water brown/smelly | thatch tannin, dirty roof, no first flush | divert longer, clean, boil; tea-coloured thatch water from leaves is not harmful by itself but may hide contamination (UNVERIFIED) |
| Larvae in store | open inlet/overflow, cracked cover | screen, cover; empty and scrub the store; do not add chemicals |
| Store empties | demand above plan, long dry run | ration by A08 ration/burn-down method; use the Emergency and Last-resort rules |
| Illness after drinking | untreated water, dirty cup, wrong storage | stop that source, boil, A03 rehydration, see medical help |

## 14. Maintenance
Sweep roof before the wet season and after storms; clean gutters weekly; scrub store each season; replace screen; re-check posts and stands for rot (Ch on rot and fungus, to be written).

## 15. Resource use
Roof of 30 m² and store of 840 L: bamboo for about 8 m of gutter, 4 barrels or equivalent jars, 3–6 kg of dry wood per day only if you boil 15–30 L/day (using s7.5: 2.0 kg per 10 L).

## 16. Environmental limits
Heavy storms exceed gutter capacity; flooding contaminates wells and low-lying stores; leaf litter falls year-round; fungal growth on bamboo and cloth is fast. Keep stores out of flood zones (see flood chapter, to be written). In cloud forest and at altitude, boiling times and temperatures change.

## 17. Risks
Diarrhoeal disease from unsafe water; mosquito-borne disease from open stores; scald and fire from boiling; drowning in open pits and rivers while collecting water; roof falls. Specialist review required: disinfection dose and contact time, filter media safety, local disease conditions.

## 18. Cross-references
B06 Ch1; A01 water/sanitation; A03; A07; A08 ration chapter; WATER-ENGINEERING-001; later B06 chapters (shelters, insects, rot, flood).

## 19. Drawings
B06-F02 (development/illustrations/B06/): side view of roof, gutter, down-pipe, first-flush pot, screen and covered store. Monochrome, not to scale; no dimensions validated; drawn for this draft only.

## 20. Sources and verification status
- Yield rule, first flush about 10 L per 50 m², mosquito screening, gutter fall: yourhome.gov.au/water/rainwater, fetched 2026-12-03 (a government housing guide; read directly). Runoff coefficient not given there; 0.8/0.6 are assumptions.
- WHO boil water brief (WHO/FWC/WSH/15.02, page summary only read 2026-12-03): states a rolling boil kills main pathogens; no time or altitude figures were obtained. Flagged UNVERIFIED.
- Manning roughness, rainfall intensity (100 mm/h), annual rainfall 2000 mm, water demand per person, wood energy and pot efficiency: planning assumptions, not sourced this run.
- Level: DRAFT; arithmetic script-checked; sources partly read; not specialist reviewed or field tested; no print proof.
