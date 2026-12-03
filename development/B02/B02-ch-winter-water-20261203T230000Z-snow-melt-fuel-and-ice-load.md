# B02 Boreal forests — Chapter W: Winter water, snow-melt fuel and ice loading
Status: DRAFT. Verification level: calculation-run (script review/calc/B02_winter_water_calc.py, run once by author; not independently re-run). Not source-verified except where marked. Not field-tested. No specialist review.
Depends on: A01 water and sanitation chapters; A01 cold-refuge heat budget; A05 water survey; A04 charcoal/fuel notes (heating values).

## 1. Purpose
In boreal winter (long periods below -20 °C, surface water frozen, snow 50-100+ cm) a household must make drinking water from snow or ice and must sometimes cross frozen water. This chapter gives (a) the energy and fuel needed to melt snow, (b) how to get more water per armful, (c) a load estimate for clear lake ice, with strong limits. It is a planning aid, not a guarantee of safety.

## 2. Principles
1. Melting is the expensive step: 334 kJ/kg to melt ice (latent heat, standard physics value, approximate) versus ~42 kJ/kg to warm ice 20 K and ~21 kJ/kg to warm water 5 K.
2. Snow is mostly air. Litres of water per volume of snow depend on density; fresh powder is far less than wind-packed or old snow.
3. Heating water efficiency on open fire or small stove is low and the dominant uncertainty.
4. Ice strength depends on type (clear "black" ice vs white/snow ice), temperature, cracks, currents and load duration. A formula gives a ceiling, never a clearance.

## 3. Prerequisites
Fire-making and safe stove or fireplace operation (A01 fire chapter, not yet drafted); a metal or ceramic vessel; clean snow source; a way to measure length (see A04 measurement chapters).

## 4. Materials and tools (and how to make/substitute)
- Vessel: steel pot, or a clay pot (A04/ceramics notes; fire-hardened pots crack if heated empty, so keep some water in the pot at all times).
- Substitutes: a birch-bark vessel must not be put on flame; use hot stones (heat in fire, place in a bark/wood/hide container) only with non-porous, non-flaking stones (river stones can burst when wet). Treat stone method as unverified and hazardous (flying fragments).
- Ice chisel/spud: forged or ground iron bar ~1.5 m with a chisel edge, or a hardwood pole with a lashed metal tip.
- Measuring: a straight stick marked in cm with a cross-bar hook at the bottom; or a drilled hole with the marked stick.
- Strainer: tightly woven cloth.

## 5. Steps
### 5.1 Make drinking water from snow
1. Pick clean snow: avoid yellow or discoloured snow, near latrines, animals, road or roof runoff, ash or soot.
2. Put 2-3 cm of water in the pot first (prevents scorching and cracking; snow alone sits as an insulating air-pocket mass).
3. Add snow in small batches, pressing it down. Do not fill a cold pot with a loose heap that burns the base.
4. Heat to a rolling boil per local water rules in A01 water chapter. Melted snow tastes flat and is demineralised: it is not a sole long-term source of minerals; mixing with broth or food mineral sources is wise (unverified practical advice).
5. Strain, cool in a covered container, keep from refreezing in pipes or vessels that can crack.

### 5.2 Get water from ice instead of snow
Ice has 3-9 times the water per volume of snow, so it saves volume and a little fuel handling (not much energy: the latent heat per kg is the same). Cut clean lake or river ice, avoid ice at inflows, sewage or beaver-dam outflows.

## 6. Formulas
Energy per kg of water from snow at temperature T_s (°C, negative) heated to T_o:
E (kJ/kg) = c_ice (0 - T_s) + L + c_w T_o
with c_ice = 2.09 kJ/kg/K, L = 334 kJ/kg, c_w = 4.186 kJ/kg/K (standard physical constants, quoted from memory/textbook, flagged: confirm against a primary table).
Worked example: T_s = -20, T_o = 5: E = 2.09×20 + 334 + 4.186×5 = 41.8 + 334 + 20.9 = 396.7 kJ/kg.

Wood mass: m_wood = m_water × E / (1000 × HV × η), HV = net MJ per kg of wood as burned (assumed 12-16 for air-dry boreal wood; UNVERIFIED, depends on species and moisture), η = fraction of fuel energy that reaches the water.
Worked example: 10 kg water, -20 °C snow, HV 14, η 0.20: 10×396.7/(1000×14×0.20) = 3967/2800 = 1.417 kg wood.

Snow volume: V_snow (L) = 1000 / ρ (kg/m³) per litre of water.

### Table 1: kJ per kg of water, snow at T_s, output 5 °C (script)
| T_s °C | -5 | -20 | -30 | -40 |
|---|---|---|---|---|
| kJ/kg | 365.4 | 396.7 | 417.6 | 438.5 |

### Table 2: litres of snow per litre of water
| density kg/m³ | 80 | 150 | 250 | 400 |
|---|---|---|---|---|
| L snow | 12.5 | 6.7 | 4.0 | 2.5 |
(Densities are illustrative round values, not measured regional data; measure your own: weigh a known volume.)

### Table 3: kg wood per 10 L of water, snow -20 °C
| η \ HV (MJ/kg) | 12 | 14 | 16 |
|---|---|---|---|
| 0.10 open fire | 3.31 | 2.83 | 2.48 |
| 0.20 | 1.65 | 1.42 | 1.24 |
| 0.40 closed stove | 0.83 | 0.71 | 0.62 |
Planning example: 4 L per person per day at -30 °C, η 0.15, HV 14: 0.80 kg wood per person per day for water alone. A household of 5 therefore needs about 4 kg/day for water, before any space heating. Efficiencies are assumed, not measured.

## 7. Ice loading (Gold's formula)
P = A h²  where h = total clear-ice thickness. With A = 50 lb/in² (as quoted on the Minnesota DNR page https://www-dev.dnr.state.mn.us/safety/ice/ice-thickness-guidelines-weight.html, retrieved 2026-12-03; its 4 in → 800 lb … 12 in → 7,200 lb table was reproduced and matched by script), P in lb, h in inches. Metric: A = 3.515 kg/cm², P in kg, h in cm.
Worked example: h = 15 cm: P = 3.515 × 15² = 791 kg (page's 6 in → 1,800 lb = 816 kg; difference from rounding 15 vs 15.24 cm).
### Table 4 (script)
| h cm | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|
| P kg | 352 | 791 | 1406 | 2197 | 3164 |
Limits: applies only to sound, clear, cold ice of uniform thickness, with an unmoving load, not near shore cracks, currents, springs, pressure ridges or after thaw. White/snow ice, honeycombed spring ice and ice over moving water carry much less (commonly halved or worse; figure UNVERIFIED). A group should cross spaced out; sled and person weights must be known. Treat table values as the maximum, then apply a safety margin of at least 2 (author's recommendation, unverified).

## 8. Inspection and tests
Drill or chisel a test hole every 15-25 m while crossing and every time ice colour, sound or surface changes. Clear blue-black ice is strongest; grey or milky ice is weak. Record thickness, date, temperature on a paper log.

## 9. Failure modes and troubleshooting
- Water tastes of smoke: pot lid and clean snow; keep ash out.
- Pot scorches: too little starter water.
- Clay pot cracks: heated empty or thermally shocked; warm slowly.
- Burn injuries from overturned pots: fix the pot on stones.
- Ice cracks "booming" is normal settling; spreading wet cracks or water on surface are danger.
- Breakthrough: see 12.

## 10. Maintenance
Dry and clean vessels; re-mark and straighten the measuring stick; inspect chisel edge.

## 11. Four operating conditions
- Standard: stove with chimney, efficiency η ≈ 0.3-0.4 (assumed), pre-cut split dry wood, ice from tested lake, measured thicknesses.
- Resource-constrained: open fire or fireplace η ≈ 0.1-0.2; melt the largest ice pieces; reuse hot water heat for washing.
- Emergency: if fuel is short, drink melted water at body-warm temperature only after making it safe; do NOT eat snow as a main source in deep cold (cools the body; unverified magnitude). Stay inside the refuge budget (A01 cold-refuge).
- Last resort: take water from open ice-free stream seeps near springs, boil before use; if boiling is impossible, use clear melted ice from a clean source with filtering through cloth, accepting residual microbial risk (not equivalent to boiling; specialist review needed).

## 12. Risks
Hypothermia from crossing ice or ice-breakthrough; carbon monoxide from indoor fires (A01); burns; chemical contamination of snow near industry; hot-stone burst injury. Breakthrough response: spread arms on the ice edge, kick horizontally, crawl out, roll away, warm and dry immediately, treat as medical emergency (A03 chapters not yet drafted for hypothermia; unverified).

## 13. Resource use
~0.6-3.3 kg of air-dry wood per 10 L of water (Table 3 range). Volume conversion is omitted because wood density by species is unverified.

## 14. Environmental limits
Valid roughly -5 to -40 °C air; thaw, rain-on-snow and fall freeze-up ice are outside the table's safe zone. Climate shifts in the boreal zone change ice season length: use local records.

## 15. Cross-references
A01 water, sanitation, cold-refuge; A04 heat-treatment/charcoal fuel; A05 water survey; A03 rehydration (not yet drafted for hypothermia).

## 16. Illustrations
B02-F01: ice-thickness measuring stick, see development/illustrations/B02/ (drawn this run).

## 17. Sources and verification status
- Minnesota DNR ice thickness/weight table (retrieved 2026-12-03): numbers reproduced; Gold formula coefficient A = 50 psi as stated there. Source-checked at secondary level.
- Latent heat and specific heats: standard values quoted, not re-checked against a primary table this run (UNVERIFIED).
- Wood heating values 12-16 MJ/kg and stove efficiencies: assumed, UNVERIFIED. Attempted source (USDA FPL GTR-29) gave no species numbers; a fetch of Engineering ToolBox timed out.
- Alberta-specific ice guidance: searched, official pages not read this run; not cited. Pending.
- Arithmetic: script, one run by author. Independent re-run pending.

## 18. Remaining before this chapter is complete
Primary sources for constants and wood values; independent calc re-run; Alberta/Canadian ice guidance; field tests of melt rates; specialist review of hypothermia and ice-rescue text; print proof; section 13 completion.
