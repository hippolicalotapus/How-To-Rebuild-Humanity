# A10 Chapter 2 supplement — Conversions, firewood budgeting and the "plank on edge" rule: checked tables and worked methods

Status: DRAFT, calculation-checked in code; not specialist-reviewed, not field-tested, no print proof. Supplements Vol10 Ch2 (Quick-Reference Tables) §1, §5.2–5.3, §6.3. Original text is untouched; proposed corrections are in registers/CORRECTION-REGISTER.md (C-A10-1 to C-A10-4). Scripts: review/calc/a10_ch2_conversion_fuel_recheck.py and review/calc/a10_ch2_tables_and_worked_examples.py. Plate: development/illustrations/A10/A10-P01-plank-edge-vs-flat-20261203T192000Z.svg. Static print-first: no digital step is needed to use anything here.

## 1. Purpose
Give a reader with only paper (a) a conversion set whose every figure has been re-derived from exact definitions, (b) a method to turn a house's heat loss into cords of firewood and hence a woodlot area, and (c) a correct statement of how much stronger and stiffer a plank is on edge than flat. The original quick-reference states some of these in rounded or incorrect forms; this chapter shows where.

## 2. Principles
1. A conversion is only as good as its definition. Everything below derives from exact definitions: 1 in = 2.54 cm; 1 ft = 0.3048 m; 1 lb = 0.45359237 kg; 1 US gal = 3.785411784 L; 1 imperial gal = 4.54609 L; 1 psi = 6.894757 kPa; 1 kcal(thermochemical) = 4.184 kJ; 1 kWh = 3.6 MJ.
2. A fuel budget is energy in = energy out: heat the building loses over the season = (cords × heat per cord × stove efficiency).
3. A tabulated range is not a measurement. Weigh and measure your own wood, and keep the weighing log.
4. A rule of thumb must state the condition under which it is true.

## 3. Prerequisites
Basic arithmetic; a measuring rod or tape of known length (a carved master rod is acceptable, see A04 and Vol 7/8); a notebook. No electricity needed.

## 4. Materials and tools (and how to make them)
- Master rod 1.2192 m (4 ft) or 1.2 m: straight dry hardwood, ends sealed, two marks scribed against a trusted reference. If no reference survives, use the rod as a local unit and do not invent a metric equivalent (see Card R10-01).
- Stacking frame for cord measurement: two pairs of stakes driven vertically, spaced exactly rod-width apart, to hold a stack 2.4 m long × 1.2 m high × (log length) deep. Substitution: any two reference posts and a string line.
- Balance or steelyard for weighing a stack sample: see A04 stage 05 and A02 weighing methods. Substitution: swing-beam balance against a known stone weight; accuracy limit stated by the user.
- Failure of improvisation: a green or damp reference rod shrinks; re-check it each season against a second rod kept indoors.

## 5. Conditions
- Standard: tape or steel rule and weights available; use the tables directly.
- Resource-constrained: carved rod only; use ratios, not absolute conversions, to communicate with another community, and agree one master rod.
- Emergency: no weights; estimate stacked volume only, assume the low-density end of ranges and plan 30–40 % extra wood. Do not burn treated, painted, plywood or plastic material to fill a shortfall (Vol10 Ch2 §5.4 list stands).
- Last resort: shrink the heated space to one room before burning anything unsuitable.

## 6. Conversions re-derived (static lookup)

Table 6.1 — Checked values (computed, then rounded). "Orig." is the Vol10 Ch2 §1 figure.
| Item | Checked value | Orig. | Result |
|---|---|---|---|
| 1 yd | 0.9144 m exact | 0.914 | agrees |
| 1 mile | 1.609344 km exact | 1.609 | agrees |
| 1 km | 0.62137 mi | 0.621 | agrees |
| 1 ha | 2.4711 acres | 2.47 | agrees |
| 1 acre | 4,046.86 m² = 0.40469 ha | 4,047 / 0.405 | agrees |
| 1 section (1 mi²) | 258.999 ha = 640 acres | 259 | agrees |
| Quarter section | 64.75 ha | 64.7 | rounds to 64.7 (64.75 sits on the rounding line; either is fine) |
| Township, 36 sections | 9,324.0 ha | 9,324 | agrees |
| 1 US quart | 0.9464 L | 0.946 | agrees |
| 1 oz | 28.35 g | 28.35 | agrees |
| Wheat bushel 60 lb | 27.216 kg | 27.2 | agrees |
| Barley 48 lb | 21.772 kg | 21.8 | agrees |
| Oats 34 lb | 15.422 kg | 15.4 | agrees |
| 1 bu/ac wheat | 67.25 kg/ha | 67 | agrees (67.25) |
| 15 / 20 / 30 bu/ac wheat | 1,009 / 1,345 / 2,018 kg/ha | 1,000 / 1,345 / 2,020 | agrees within rounding |
| US / imperial bushel (volume) | 35.239 / 36.369 L | 35.24 / 36.37 | agrees |
| 15 psi | 103.42 kPa | 103 | agrees |
| 1 atm | 101.325 kPa = 14.696 psi | 101.3 / 14.7 | agrees |
| 1 MJ | 239.0 kcal | 239 | agrees |
| 1 cm per 30 cm slope | 3.33 % | 3.3 | agrees |
| 71 °C / 74 °C | 159.8 °F / 165.2 °F | 160 / 165 | agrees (rounded) |
| 8,840 kcal/kg fat | 36.99 MJ/kg | ~37 | agrees |

Cord. A cord is 128 ft³ of stacked wood = 3.6246 m³ (Measurement Canada states the cord as "equivalent to 128 ft³" and recommends the stacked cubic metre instead; it gives no definition of a "face cord", only that such terms mean less than 128 ft³ and cause confusion; accessed 2026-12-03). The original gives "4 × 4 × 8 ft = 1.2 × 1.2 × 2.4 m = 3.6 m³". The rounded metric dimensions multiply to 3.456 m³, which is 4.6 % below a true cord. Use 1.2192 × 1.2192 × 2.4384 m, or accept a 5 % shortfall (C-A10-2).

Table 6.2 — Stacked volume ↔ cords (1 cord = 3.6246 m³)
| Stacked m³ | Cords | | Cords | Stacked m³ |
|---:|---:|---|---:|---:|
| 1 | 0.28 | | 0.25 | 0.91 |
| 2 | 0.55 | | ⅓ | 1.21 |
| 3 | 0.83 | | 0.5 | 1.81 |
| 4 | 1.10 | | 1 | 3.62 |
| 5 | 1.38 | | 1.5 | 5.44 |
| 6 | 1.66 | | 2 | 7.25 |
| 8 | 2.21 | | 3 | 10.87 |
| 10 | 2.76 | | 6 | 21.75 |
Worked example: a stack 2.4 m long, 1.2 m high and 0.4 m deep (log length 40 cm) = 1.152 m³ = 0.318 cord. (A "face cord" of 16-inch logs is about ⅓ cord only if 4 ft × 8 ft; verify each seller's dimensions.)

Table 6.3 — Grain yield, bu/ac → kg/ha (international acre; weights 60 / 48 / 34 lb per bushel)
| bu/ac | Wheat | Barley | Oats |
|---:|---:|---:|---:|
| 10 | 673 | 538 | 381 |
| 15 | 1,009 | 807 | 572 |
| 20 | 1,345 | 1,076 | 762 |
| 25 | 1,681 | 1,345 | 953 |
| 30 | 2,018 | 1,614 | 1,143 |
| 40 | 2,690 | 2,152 | 1,524 |
| 50 | 3,363 | 2,690 | 1,905 |
Formula: yield (kg/ha) = bu/ac × lb per bu × 0.45359237 ÷ 0.40468564. Example: 25 bu/ac barley = 25 × 48 × 0.45359237 ÷ 0.40468564 = 1,345 kg/ha.

Table 6.4 — Pressure and temperature
| psi | kPa | | °C | °F |
|---:|---:|---|---:|---:|
| 5 | 34.5 | | −40 | −40 |
| 10 | 68.9 | | −30 | −22 |
| 15 | 103.4 | | −20 | −4 |
| 20 | 137.9 | | −10 | 14 |
| 30 | 206.8 | | 0 | 32 |
| 50 | 344.7 | | 20 | 68 |
| 100 | 689.5 | | 37 | 98.6 |
| | | | 60 | 140 |
| | | | 100 | 212 |
°F = °C × 9/5 + 32. Example: −30 °C = −30 × 1.8 + 32 = −22 °F.

## 7. Firewood budget: heat loss to cords to woodlot

Formulas (units in brackets):
- Power loss P (W) = A × ΔT ÷ RSI, with A envelope area (m²), ΔT mean inside–outside difference over the season (K), RSI thermal resistance (m²·K/W). RSI = R ÷ 5.678. (Conduction only; air leakage is extra, see limitations.)
- Season energy E (GJ) = P (W) × hours × 3.6 ÷ 10⁶ (since W·h ÷ 1,000 = kWh and 1 kWh = 3.6 MJ).
- Delivered per cord (GJ) = gross GJ/cord × stove efficiency.
- Cords = E ÷ delivered per cord. Woodlot area (ha) = cords per year ÷ sustainable cut (1–2 cords/ha/yr, Vol10 §5.3, unverified).

Worked example (all inputs ASSUMED for illustration): a small tight room with envelope A = 100 m², RSI 3.0, mean ΔT 25 K, heating season 210 days (5,040 h).
P = 100 × 25 ÷ 3.0 = 833 W. E = 833 W × 5,040 h = 4,200 kWh = 15.1 GJ.
Birch at 17 GJ/cord gross, airtight stove 65 %: 11.05 GJ/cord delivered, so 15.1 ÷ 11.05 = 1.37 cords. Aspen/spruce at 12.5 GJ/cord: 8.1 GJ delivered, 1.86 cords.
Table 7.1 — Cords for this example
| Stove efficiency | Birch (17 GJ/cord) | Aspen/spruce (12.5 GJ/cord) |
|---:|---:|---:|
| 60 % | 1.48 | 2.02 |
| 65 % | 1.37 | 1.86 |
| 75 % | 1.19 | 1.61 |
Result is consistent with Vol10's "a 30 m² insulated room ≈ 2 cords, ±40 %" (range 1.2–2.8). The Vol10 monthly burn shares (Oct 8, Nov 14, Dec 19, Jan 22, Feb 17, Mar 13, Apr 7 %) sum to 100 %; by 1 January 41 % of the season is already burned, so at least 59 % of the season total should still be in the stack. The original trigger ("under half the season total on 1 January: ration") is looser; either is a planning guide. 

Cord heat check. Original Table 5.2 gross heat figures equal cord mass × about 17 MJ/kg for birch, tamarack and aspen, and about 18.5 MJ/kg for pine and spruce (resin). Mass × the stated 15–18 MJ/kg alone would give wider ranges (birch 15–21.6 GJ). Keep the table as the planning figure; do not mix it with the 15–18 MJ/kg range in the same calculation.

Limitations: air leakage and ventilation, the heat needed for water heating and cooking, and the mean ΔT are not included. A real budget needs local degree-day data: the Alberta NECB supplement found 2026-12-03 uses base 15 °C and does not list Red Deer, so no degree-day figure is asserted here. Moisture content, stove type, and chimney draught change delivered heat greatly.

## 8. The "plank on edge" rule, corrected

For a rectangular section of width b and depth d (d in the load direction), section modulus S = b d²/6 (strength in bending) and second moment I = b d³/12 (stiffness). On edge versus flat for the same plank:
strength ratio = (b d²/6) ÷ (d b²/6) = d/b; stiffness ratio = (b d³/12) ÷ (d b³/12) = (d/b)².
The original says "3× stronger and 9× stiffer": true only when d/b = 3. See plate A10-P01.
Table 8.1 (computed)
| Section (mm) | d/b | Strength × | Stiffness × |
|---|---:|---:|---:|
| 38 × 89 | 2.34 | 2.3 | 5.5 |
| 38 × 140 | 3.68 | 3.7 | 13.6 |
| 38 × 184 | 4.84 | 4.8 | 23.4 |
| 38 × 235 | 6.18 | 6.2 | 38.2 |
| 38 × 286 | 7.53 | 7.5 | 56.7 |
| 25 × 150 board | 6.00 | 6.0 | 36.0 |
| 50 × 150 | 3.00 | 3.0 | 9.0 |
Worked example: a 38 × 235 joist on edge carries 6.2 times the bending moment and deflects 1/38 as much (same load, same span) as the same piece laid flat. Deep thin members buckle sideways: restrain the top edge (blocking or bridging at about 8–10 times the width, rule of thumb **unverified**). Wood assumed straight-grained and sound; knots and cracks reduce strength (Vol10 §6.3: assume halved).

## 9. Steps (how to use this chapter)
1. Measure the master rod; record its length against any trusted reference.
2. Build or mark the stacking frame; stack a sample; measure length × height × depth; convert with Table 6.2.
3. Weigh the sample (or the whole stack in parts) and record kg per stacked m³.
4. Estimate envelope area, RSI and ΔT from the building (Vol 6 Ch3 methods); compute P, E, cords (§7).
5. Add a 30–40 % margin if emergency or unmeasured; compare with the stack on 1 October and 1 January.
6. Size the woodlot (§7) and mark one block per year (Vol10 §5.3).

## 10. Measurements and inspection
Record: rod length vs reference; stack dimensions and date; mass; moisture (split a log, bring it indoors, check for beading on the end grain; a decent moisture meter is not assumed). Inspection: re-measure the rod each season; re-weigh a sample each year; compare predicted and actual cords burned, and replace assumed values with measured ones.

## 11. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Stack burns out faster than predicted | RSI too optimistic; air leakage; wood damp | Re-weigh; find leaks; shrink heated space |
| Cord count disagrees with seller | Face cord or rounded dimensions | Measure stacked m³, use Table 6.2 |
| Plank sags despite "on edge" | d/b small; knot; no lateral restraint | Use deeper member; add blocking; halve strength estimate |
| Conversion disagrees with another book | Different definition (US/imperial bushel, short vs long ton) | Check the definition first |

## 12. Maintenance, resource use, environmental limits
Re-check the master rod yearly; keep the weighing log with the stack. Resource: 1–2 cords/ha/yr is a Vol10 planning figure that has not been checked against a primary forestry source in this run; do not exceed local sustainable cut. Environmental: cold below −30 °C raises ΔT and load; wet years raise wood moisture.

## 13. Risks
Stove, chimney and combustion-gas precautions are in Vol10 §5.4 and Vol 6; this supplement adds no new combustion instructions. Do not burn unsuitable materials to meet a budget. Lifting and stacking: strain injuries; stack stability; never climb a stack.

## 14. Cross-references
Vol10 Ch2 §1, §5, §6.3; Vol 6 Ch3 (heat loss, RSI), Ch1 §7 and A06 Ch1 beam supplement (sizing), Vol 4 Ch2 (charcoal), A04 stage 05 (measurement), A10 Cards R10-01 to R10-05.

## 15. Other Vol10 §5–6 values checked in the same run
- Fat vs wood: 37 MJ/kg ÷ 15–18 MJ/kg = 2.06–2.47, agrees with "1 kg fat ≈ 2–2.5 kg wood".
- Boiling off 1 kg water: 4.186 × 90 + 2,257 = 2,634 kJ from 10 °C; the original 2,260 kJ is the latent part only (2,257 kJ/kg at 100 °C is the standard steam-table value; recalled, not re-fetched this run, UNVERIFIED here).
- "~4 kWh/kg" for dry wood: 15–18 MJ/kg = 4.17–5.0 kWh/kg; propose "4.2–5.0" (C-A10-3).
- Producer gas "1.5–3 kg dry wood per kWh": consistent with an engine efficiency of 10–20 % and an assumed 70 % cold-gas efficiency (1.6–3.1), but both efficiencies are my assumptions: UNVERIFIED.
- Pattern allowance 200 mm × 1.01 = 202 mm; 1.5 % = 203 mm. Agrees.
- Charcoal "1.5 cords → about 1 m³": 1,200 kg wood at 10–30 % = 120–360 kg; at an unverified bulk density 200–250 kg/m³ gives 0.5–1.8 m³: consistent only with a very wide band (C-A10-4).
- Thermal expansion, specific heat, conductivity, melting points, metal densities, Curie temperature: not re-checked against a primary source this run (UNVERIFIED).

## 16. Sources and verification status
Exact unit definitions as in NIST SP 811 (search result list only; the text was not opened this run, so definitions are recalled from standard values: UNVERIFIED against the page). Measurement Canada, "Selling firewood", https://ised-isde.canada.ca/site/measurement-canada/en/selling-measured-goods/selling-firewood, read 2026-12-03. Alberta NECB 2020 supplement (heating degree days, base 15 °C), https://www.alberta.ca/system/files/ma-necb-2020-heating-degree-days.pdf, read 2026-12-03, used only to establish that no base-18 °C Red Deer value is available there. Beam formulas are standard mechanics (see A06 Ch1). Level: draft; arithmetic calculation-checked by script; sources partly secondary; no specialist review, no field test, no print proof.
