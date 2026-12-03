# B02 boreal forests — Chapter H: Log-cabin heat loss and the winter wood supply
Status: DRAFT. Verification level: calculation-run (review/calc/B02_cabin_heat_calc.py with assertions, output saved beside it; hand-checked on three values) plus wood-conductivity and fuel-energy inputs read from sources (section 17). Not field-tested, not specialist-reviewed, no print proof. The heating-season figures are ILLUSTRATIVE, not climate data.
Depends on / extends: A01 cold-refuge heat budget (development/A01/A01-stage01-...cold-refuge-heat-budget.md, same method, same 0.335 air constant); A01 Ch3 firewood and fuel budget (net heat of wood, moisture, stacked volume); B02 Ch W (snow-melt fuel). Does not replace original Vol01 Ch2 (shelter) or Ch3 (fire, stoves, chimneys).

## 1. Purpose
A boreal household usually shelters in a small timber building and burns wood for six to eight months. This chapter lets you (a) compute how many watts the cabin loses per kelvin of indoor-outdoor difference, (b) see which part of the cabin to fix first, (c) turn that into kilograms and stacked volume of wood per day and per season, and (d) plan the smaller heated space when wood is short. It is a planning method. It does not make a stove or chimney safe (section 12).

## 2. Principles
1. At steady state, heat supplied equals heat lost. Loss rate Q (W) = UA × ΔT, where UA (W/K) is the heat-loss coefficient and ΔT = indoor minus outdoor temperature (K).
2. UA = Σ (area ÷ total resistance) over every surface, plus an air-leakage term. Resistances in series add: R_total = R_inside film + Σ(thickness ÷ conductivity) + R_outside film (m²·K/W).
3. Wood is a modest insulator: structural softwood at 12 % moisture is 0.10–0.14 W/m/K, about 2–4 times the conductivity of common insulating materials, and heat flows 1.5–2.8 times faster along the grain than across it (FPL). A 0.20 m log wall gives only RSI ≈ 1.8 (about R-10 in imperial units), so most cabins are limited by the ceiling, the air leakage and the openings, not the logs.
4. Air leakage is a heat loss you can reduce with moss, clay or cloth at no cost in materials.
5. Wood fuel delivers (net heat of the wood as burned) × (stove efficiency). Efficiency is the least certain number here; replace it with your own weekly log.

## 3. Prerequisites
Measure lengths with a marked stick (A04); multiply and divide; read a thermometer (outdoor, shaded, away from the wall). Fire, stove and chimney practice from original Vol01 Ch3. For moisture and net heat of wood: A01 Ch3. Hypothermia and frostbite care: original Vol01 Ch4.

## 4. Materials and tools
Standard: tape or marked stick, two thermometers, paper log (form in section 8), balance for wood sample (A01 Ch3 / D10).
Resource-constrained: pace with a stick of known length; one thermometer read at the same time daily.
Insulating fill (ceiling): dry moss, dry wood shavings, dry sawdust, dry grass or dry peat fibre. **Its conductivity is not sourced in this chapter. The method gives a way to compare (section 9).**

## 5. Steps
1. Measure the inside length, width and wall height; compute volume V (m³), floor area, gross wall area.
2. Measure the window and door areas; subtract from the gross wall area for net wall area.
3. Measure log thickness at the thinnest part of a wall, not the nominal.
4. Choose wood species and moisture: take conductivity from Table 1.
5. Compute R and U for each part (section 6), then UA for each part and in total.
6. Choose the design outdoor temperature (your coldest typical week, from your own log), the indoor target, and the stove efficiency. Compute Q and kg per day.
7. Compute the season total from your own degree-day sum (section 6.5).
8. Fix the part with the largest UA first; recompute (Table 3).

## 6. Formulas and worked examples
### 6.1 Conductivity of wood across the grain
k = G × (B + C × x) + A, for moisture x below 25 %, G > 0.3, near 24 °C. In W/m/K: A = 0.01864, B = 0.1941, C = 0.004064. G is the specific gravity, based on oven-dry mass and volume at moisture x (USDA Forest Products Laboratory, FPL-GTR-282, Wood Handbook ch. 4, eq. 4-17). Actual conductivity may differ by up to 20 % from the table.
Worked example, white spruce, G = 0.37, x = 12: k = 0.37 × (0.1941 + 0.004064 × 12) + 0.01864 = 0.37 × 0.24298 + 0.01864 = 0.1085 W/m/K (FPL Table 4-7 prints 0.11).
**Table 1 (FPL Table 4-7, 12 % moisture, reproduced values; equation result in brackets)**
| Species | G | k, W/m/K |
|---|---|---|
| White spruce | 0.37 | 0.11 (0.109) |
| Black spruce | 0.43 | 0.12 (0.123) |
| Balsam fir | 0.37 | 0.11 (0.109) |
| Jack pine | 0.45 | 0.13 (0.128) |
| Quaking aspen | 0.40 | 0.12 (0.116) |
Tamarack and paper birch conductivities were not in the table pages read; use the equation with a measured or published G, flagged unverified.

### 6.2 Resistance and U of a layer stack
R_layer = t / k. U = 1 / (R_in + ΣR_layer + R_out). Surface-film resistances used here: R_in = 0.12 and R_out = 0.03 m²·K/W (standard building-physics values; **not re-verified this run**; wind lowers R_out).
Worked example, wall: 0.20 m white spruce log, k = 0.11: R = 0.20/0.11 = 1.818; total = 1.818 + 0.12 + 0.03 = 1.968; U = 0.508 W/m²/K. Wall area (4 m × 5 m cabin, 2.4 m high) gross 2 × 9 × 2.4 = 43.2 m², less 0.96 m² of windows and 2.0 m² of door = 40.24 m². UA(walls) = 40.24 × 0.508 = 20.45 W/K.
Assumptions: chinking treated as wood; no thermal bridge at corners; no snow-bank credit. Real walls are leakier (use the infiltration term).

### 6.3 Air leakage
UA(air) = 0.335 × ACH × V, where ACH is air changes per hour and 0.335 W·h/m³/K = 1.2 kg/m³ × 1005 J/kg/K ÷ 3600 (same constant as A01 cold-refuge). Worked example: ACH 0.5, V = 48 m³: 0.335 × 0.5 × 48 = 8.04 W/K. ACH values here (0.3 tight to 1.5 loose) are planning assumptions, not measurements.

### 6.4 Other parts (planning assumptions, flagged)
- Window: 4 mm glass (k = 1 W/m/K, FPL's quoted value for glass) with films: U ≈ 6.5. With a 50 mm board panel closed over it at night: R rises by 0.05/0.11 = 0.45; no credit for the air gap.
- Door: 40 mm plank: R = 0.04/0.11 = 0.36.
- Ceiling: 25 mm boards plus loose fill of thickness t and conductivity k_fill: R = 0.025/0.11 + t/k_fill. **k_fill = 0.05 W/m/K is an ASSUMED planning value, not sourced.** Table 4 shows the sensitivity.
- Floor: floor loss = floor area × 0.6 W/m²/K × 0.5 (half the air ΔT). **Both numbers assumed, not sourced.**

### 6.5 From UA to wood
Q (W) = UA × (T_in − T_out) − internal gains (people about 80–100 W each; A01 cold-refuge; subtract only if you trust the number).
Wood per day (kg air-dry) = Q × 86 400 / (η × Hu × 10⁶).
Hu = net heat of wood as burned (MJ/kg). Two independent forms agree: Eberhard (University of Cape Town, 1988): Hu = (1868 − 2.4 m)/(100 + m) MJ/kg with m the moisture on a dry basis in percent; and A01 Ch3 (FAO form): Hu = 18.5 (1 − w) − 2.44 w with w on a wet basis. At 20 % wet basis (m = 25): 14.46 vs 14.31 MJ/kg, 1.1 % apart. Use 14.3 below.
Season wood (kg) = UA × HDD × 86 400 / (η × Hu × 10⁶), where HDD (K·day) is the sum over the season of (target indoor temperature − daily mean outdoor temperature), counting only days when that is positive. Count it from your own temperature log. The values 3000–6000 K·day below are ILLUSTRATIVE only.
Worked example (cabin with 200 mm ceiling fill, windows without panels, ACH 0.5, UA = 49.2 W/K): at −30 °C outside, 15 °C inside, ΔT = 45 K, Q = 49.18 × 45 = 2213 W. With η = 0.45: kg/day = 2213 × 86 400 / (0.45 × 14.312 × 10⁶) = 191 203 200 / 6 440 400 ≈ 29.7 kg/day.

### 6.6 Volume of wood
Density of air-dry wood ≈ 1000 × G × (1 + u) kg/m³ (reproduces FPL Table 4-6 at 12 %: G 0.42 → 470 kg/m³ vs 29.4 lb/ft³ = 471). For aspen (G 0.40) at u = 25 %: 500 kg/m³. Stacked volume = solid volume ÷ solid fraction; A01 Ch3 cites about 0.62 (79 ft³ solid in a 128 ft³ cord, UW-Extension). Worked: 3299 kg ÷ 500 = 6.60 m³ solid; ÷ 0.62 = 10.6 m³ stacked; ÷ 3.62 m³ per cord ≈ 2.9 cords.

## 7. Tables (all from the script; assumptions as in 6.4)
**Table 2: UA by part, baseline cabin (no ceiling fill, ACH 0.5, 20 m² floor)** W/K: walls 20.45; windows 6.23; door 3.89; ceiling (25 mm boards only) 53.01; floor 6.00; air leakage 8.04. Total 97.6.
**Table 3: effect of fixes** (UA total, W/K)
| Case | UA |
|---|---|
| 1 boards only | 97.6 |
| 2 + 100 mm fill | 53.0 |
| 3 + 200 mm fill | 49.2 |
| 4 + 300 mm fill | 47.7 |
| 3 + night panels on windows | 44.5 |
The first 100 mm of ceiling fill removes 45 % of the heat loss; the next 100 mm removes 7 % of what is left. Seal and insulate the ceiling before anything else.
**Table 4: sensitivity to the assumed fill conductivity (200 mm fill)**: k_fill 0.04 → UA 48.3; 0.05 → 49.2; 0.07 → 50.8; 0.10 → 53.0 W/K.
**Table 5: sensitivity to air leakage (200 mm fill, no panels)**: ACH 0.3 → 46.0; 0.5 → 49.2; 1.0 → 57.2; 1.5 → 65.3 W/K. Loose log walls double the leakage term; reducing 1.5 to 0.5 saves 16.1 W/K, more than all window panels (4.7 W/K).
**Table 6: wood per day, UA 49.2 W/K, indoor 15 °C, air-dry wood 14.3 MJ/kg** (kg/day, η 0.30 / 0.45 / 0.60)
| Outdoor °C | Q, W | η 0.30 | η 0.45 | η 0.60 |
|---|---|---|---|---|
| −10 | 1230 | 24.7 | 16.5 | 12.4 |
| −20 | 1721 | 34.6 | 23.1 | 17.3 |
| −30 | 2213 | 44.5 | 29.7 | 22.3 |
| −40 | 2705 | 54.4 | 36.3 | 27.2 |
**Table 7: wood per season, same cabin, ILLUSTRATIVE degree-days** (kg air-dry, η 0.30 / 0.45 / 0.60)
| HDD, K·day | 0.30 | 0.45 | 0.60 |
|---|---|---|---|
| 3000 | 2969 | 1979 | 1485 |
| 4000 | 3959 | 2639 | 1979 |
| 5000 | 4948 | 3299 | 2474 |
| 6000 | 5938 | 3959 | 2969 |
Comparison: original Vol01 Ch3 plans 2–4 cords; 3299 kg ≈ 2.9 cords at the stated density, consistent in magnitude. An open fire at η 0.3 would need 50 % more than a tight stove at 0.45 and 100 % more than η 0.60.

## 8. Inspection and tests
- Daily log (paper, one line per day): date, outdoor temperature morning and evening, indoor temperature at bedtime, kg of wood burned (count armfuls × a weighed armful), wood species and moisture class, chimney checked Y/N. Weekly: total kg ÷ total HDD gives the measured kg per K·day; compare with Table 7 and re-fit η (A01 Ch3 §8.5 method).
- Draft test: on a calm cold day, hold a candle (or a feather) at log joints, door and window edges; flame movement marks leaks to fill.
- Measure UA directly (best test): keep a stove burning a known mass of dry wood for 24 h in steady cold, record mean indoor and outdoor temperature; UA ≈ (mass × Hu × η × 10⁶ / 86 400) ÷ ΔT, with η still uncertain, so use only for comparing before/after a repair.

## 9. Making and testing ceiling fill (tool-making path)
Compare two fills without any instrument: build two identical open-top boxes (200 mm deep, same floor area) of boards, fill one with the candidate and one with a reference (dry moss); put the same weight of warm water (about 1 L at 50 °C in a sealed jar) in the centre of each and cover; read the jar temperature after a fixed time in the same cold place. The fill that holds the temperature longer has the lower conductivity. This ranks materials; it does not give k. Keep fills dry: wet fill loses most of its value (conductivity rises with moisture, FPL for wood; for fills, unverified).

## 10. Failure modes and troubleshooting
- Wood use far above Table 6: leakage, wet wood (Hu drops to 12.2 MJ/kg at w = 0.30 and 8.0 at w = 0.50), low η from a leaky stove, or a ceiling that was never insulated.
- Frost on inner log faces or condensation dripping from the ceiling: warm moist air reaching cold surfaces; reduce indoor humidity sources, keep ventilation (A01 cold-refuge ventilation limits).
- Ceiling fill compacts or gets wet: roof leaks; renew.
- Cold floor: skirt with snow, sod or fill against the outside of the base; raise the bed or sleeping platform.

## 11. Maintenance
Re-chink log joints each autumn before frost; re-check window panels and door seals; renew compacted ceiling fill; keep the log and stacked-wood volume recorded; clean the chimney on the schedule of original Vol01 Ch3.

## 12. Risks
Carbon monoxide, chimney fire, stove clearance to combustible logs and ceiling fill, and burns are not made safe by any calculation here; specialist review of the stove, chimney and clearances is required. **Do not pack combustible fill (shavings, moss, dry grass) closer to a stove pipe than the clearances of original Vol01 Ch3.** Sealing a cabin tighter (lower ACH) raises moisture and combustion-gas risk: keep a CO alarm or, without one, no fuel burning in an occupied closed room (A01 cold-refuge §4, §11). Cold injury: Vol01 Ch4.

## 13. Four operating conditions
- Standard: ceiling filled (≥200 mm), draught-sealed logs, night panels on windows, tight stove η ≈ 0.45–0.60 (assumed), air-dry wood at w ≈ 0.20, wood log kept; use Table 6/7 as the plan and keep a one-season reserve.
- Resource-constrained: mixed species, partly seasoned wood (w ≈ 0.30: Hu 12.2 MJ/kg, about 17 % more wood than at w = 0.20), open fireplace η ≈ 0.30 (assumed): expect ~50 % more wood than Table 7's middle column; fix the ceiling and chinking first because these cost labour only.
- Emergency: wood is short. Heat only a small inner space (A01 cold-refuge: room within a room, hang blankets or bark mats, sleep together), hang the heating on the Table 6 column of your own measured η, burn the driest wood first.
- Last resort: no stove and little wood: use the A01 cold-refuge body-heat budget; keep one person awake, no combustion in a closed room without a CO alarm; plan to move to a better-supplied site (decision rule, not a calculation).

## 14. Resource use
About 20–30 kg of air-dry wood per day at −30 °C for a 20 m² cabin with a ceiling filled and a stove at η 0.45 (Table 6); 2–4 t per season (Table 7, illustrative degree-days); about 3 cords stacked. Cutting, splitting and hauling labour is the real cost: A01 Ch3 and original Vol01 Ch3 for tools.

## 15. Environmental limits
Conductivity is quoted near 24 °C; wood conducts slightly less when colder (FPL: conductivity rises with temperature), so the numbers are slightly conservative at −30 °C (magnitude not quantified here). Wind raises the outside film coefficient and leakage; snow banking helps (unquantified). Moisture above 25 % is outside eq. 4-17. Permafrost and heated floors on frozen ground are not covered here (planned chapter).

## 16. Illustrations and cross-references
B02-F02: bar chart of UA by part for four cases (development/illustrations/B02/B02-F02-cabin-heat-loss-bars.svg, rendered and viewed once in a browser this run; grayscale-legible patterns; numbered case labels, fixed 0–100 W/K axis). A cabin cross-section drawing with numbered parts is still to be drawn.
Cross-references: A01 cold-refuge (heat balance, ventilation), A01 Ch3 (fuel energy and wood volume), B02 Ch W (snow-melt fuel; the η range 0.1–0.4 there is lower than the 0.30–0.60 used here because a pot over a stove loses more than a room heater; A01 Ch3 uses 0.6 for a tight stove, so the three chapters share one η that you should measure), B03 cold budget, A04 measurement, D10 balance.

## 17. Sources and verification status
- USDA Forest Products Laboratory, Wood Handbook ch. 4 (FPL-GTR-282, 2021), https://research.fs.usda.gov/download/treesearch/62243.pdf, read 2026-12-03: eq. 4-17 and constants, Table 4-7 values (checked by script: equation within the table's rounding for all five species), structural softwood 0.10–0.14 W/m/K, glass 1, mineral wool 0.036, along-grain factor 1.5–2.8, Table 4-6b density at 12 %. Source-verified.
- A. A. Eberhard, "Calorific values and combustion characteristics of South African grown fuelwoods", University of Cape Town, 1988 (https://open.uct.ac.za/bitstreams/8a5cb62c-a0bd-4ade-a7c2-ecf97c3fb503/download), read 2026-12-03 (first 12 of 41 pages): net heat formula, oven-dry average 20 MJ/kg (South African species, softwood range 20.07–21.25 gross; not boreal samples). Agreement with A01's FAO-based form: 1.1 %. This partly closes the "wood heating value" item for B02 Ch W: at 20 % moisture, Hu ≈ 14.3–14.5 MJ/kg lies inside Ch W's assumed 12–16 range.
- UNVERIFIED: film resistances 0.12 and 0.03; fill conductivity 0.05; floor loss model; ACH values; stove efficiencies; illustrative degree-days; hand-chinked log walls.
- Arithmetic: script with assertions, plus hand check of wall UA (20.45), air term (8.04) and total (49.18). Independent re-run by a second reviewer pending.

## 18. Remaining before this chapter is complete
Primary source for surface-film resistances and for the conductivity of dry moss/sawdust/shavings; measured ACH for log walls; boreal degree-day data for named stations (Environment Canada normals); field test of 24 h fuel use; cabin cross-section drawing; specialist review of stove clearances; print proof; paper walkthrough of the log form.
