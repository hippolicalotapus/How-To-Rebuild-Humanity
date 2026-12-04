# A10 Chapter 2 supplement D — Water, pumps, hydraulic ram, ditches, irrigation, roof catchment and suction: numbers re-checked, with field card R10-07

Status: DRAFT, calculation-checked by the author only (script `review/calc/a10_ch2_water_pumps_irrigation_recheck.py`, output saved beside it). **Not specialist-reviewed. No physical test.** The Manning roughness values, the ram efficiency range and the local rainfall figure are assumptions or unverified (see §13). Additive to Vol10 Ch2 §11 and §14; the original is unchanged.

## 1. Purpose
Let a reader with a pencil (a) size a hand pump so the lever load is something one adult can carry all day, (b) predict what a hydraulic ram will deliver, (c) check whether a ditch of a given shape carries the flow and stays below erosion speed, (d) turn a stream or pump flow into irrigated area, (e) turn roof area and rainfall into stored water, and (f) know how deep a suction pump can really lift where they are. Vol10 gives each result as a table row. This text shows where each row comes from, finds where it only holds in part, and gives a card (R10-07) to carry.

## 2. Principles
1. Rod load = pressure × piston area. Water weighs 1 kg per litre, so a column 1 cm² in section and 1 m high weighs 0.1 kg. Load (kg) = bore area (cm²) × depth (m) × 0.1.
2. A pump can never deliver more than the swept volume (area × stroke × strokes). The rest is leakage and valve lag.
3. Energy cannot be created. A ram that delivers flow Qd at lift H from a drive flow Qs at fall h obeys Qd·H = η·Qs·h, with η below 1.
4. Open-channel flow follows Manning: V = R^(2/3) × S^(1/2) ÷ n. A wider or deeper section, a steeper bed or a smoother wall carries more.
5. Irrigation is a depth of water spread over an area: 1 L/m² = 1 mm.
6. Air pressure, not the pump, lifts water on the suction side. The ceiling is the weight of the atmosphere.

## 3. Prerequisites
Volume, area and percentage arithmetic (A07). Vol10 Ch2 §11 (formulas) and §14 open beside this text. Vol06 Ch4 §5.2 (pump sizing) and §10–11 (irrigation, freeze protection) are the sources Vol10 cites; they were not re-opened for this supplement.

## 4. Materials and tools (and how to make them)
- Pencil, paper, a measuring stick marked in millimetres (A07).
- A stopwatch substitute: a pendulum of 0.994 m counts 1 s per half-swing (Vol10 §11); or a 20 L pail and a count of slow breaths.
- A measuring pail of known volume, marked by filling with 1 L jugs, to time pump and stream flow.
- A level: a transparent hose half full of water, or an A-frame with a plumb line (A07), to read ditch slope as drop ÷ length.
- No manufactured part is required. For a rod-load test: a lever, a known weight (grain sacks weighed in pails) and a spring balance or bathroom scale (A04).

## 5. Conditions
- **Standard:** a pump, ram or ditch built to a known dimension; use the tables as printed and the formulas in §6–§10.
- **Resource-constrained:** no flow meter or level. Time the pail, count strokes, read slope with the hose level, and keep the more cautious of a measured and a table value.
- **Emergency:** water is needed now and nothing is built. Use the rain, roof and dug-water numbers in §9 for a floor figure, and the 15 L/person/day planning number of R10-05 for demand. Do not size a pump for a demand you cannot yet carry or treat.
- **Last resort:** no pump, no lift. Carry by pail (a 10 L pail is 10 kg) and move people to the water rather than the reverse; keep the hauled water separate from treated water.

## 6. Hand pump (Vol10 §14.4)

### 6.1 Rod load and flow
Table 6.1 re-runs the Vol10 rows. Swept volume per stroke = bore area × 20 cm stroke; ideal flow = that × 30 strokes/min.

| Depth band (m) | Bore (mm) | Area (cm²) | Rod load (kg), 0.1 kg/cm²/m | With +20 % | Ideal flow L/min | Vol10 flow | Implied volumetric efficiency |
|---|---|---|---|---|---|---|---|
| 8 | 63 | 31.17 | 24.9 | 29.9 | 18.7 | 15 | 80 % |
| 10–15 | 50 | 19.63 | 19.6–29.5 | 23.6–35.3 | 11.8 | 9 | 76 % |
| 20–25 | 40 | 12.57 | 25.1–31.4 | 30.2–37.7 | 7.5 | 6 | 80 % |
| 25–30 | 38 | 11.34 | 28.4–34.0 | 34.0–40.8 | 6.8 | 5 | 73 % |

All Vol10 rod loads and flows reproduce. The flows imply 73–80 % volumetric efficiency, which is plausible for a leather-cup piston in good condition and is a planning, not a measured, value.

**Finding (C-A10-35).** Vol10 says one adult pulls 25–35 kg all day and adds 10–20 % for rod weight and friction. Applying the 20 % allowance to the deep end of each band gives 35.3 kg (50 mm at 15 m), 37.7 kg (40 mm at 25 m) and 40.8 kg (38 mm at 30 m). The bottom two rows exceed the stated one-adult limit; the 38 mm row is already at 34.0 kg without it. Plate A10-P13 shows this. Rule: use the narrower bore only to the depth where bore area × depth × 0.12 ≤ 35, that is 9.4 m at 63 mm, 14.9 m at 50 mm, 23.2 m at 40 mm and 25.7 m at 38 mm. The Vol10 bands for the 40 mm (to 25 m) and 38 mm (to 30 m) rows therefore run past the one-adult limit by 1.8 m and 4.3 m when the 20 % allowance is applied. Beyond this, use a two-person lever, a smaller bore or a windmill, as Vol10 already says for 30–40 m.

Worked example. Well with the piston 18 m down, one adult. 40 mm bore, area 12.57 cm²: load 12.57 × 18 × 0.1 = 22.6 kg; with 20 % allowance 27.1 kg: inside the range. Flow about 6 L/min, 360 L/hour; a household of 4 at 15 L/person/day (R10-05) needs 60 L: 10 minutes.

Power check. The water itself needs only P = ρ g Q H: 6 L/min at 18 m is 17.7 W; 15 L/min at 8 m is 19.6 W. All four rows need 15–25 W of hydraulic power, well inside what an adult can sustain for an hour. The lever is therefore not power-limited; it is force-limited, which is why the bore must shrink as the well deepens.

### 6.2 Failure modes
Dry or worn cup leather (stroke gets easy and flow drops; replace the cup, Vol10 gives 1–3 years [unverified]); foot valve out of water (a drought lowers the level, keep 1 m of water over it); frozen drop pipe (weep hole, Vol10 §14.6 and A10 Ch4 supplement A); rod joint failure under a load near 40 kg. Inspect the cup and foot valve each autumn.

## 7. Hydraulic ram (Vol10 §14.5)
Vol10: delivered ≈ supply × (fall ÷ lift) × 0.6. This is the energy balance Qd·H = η·Qs·h with η = 0.6 and Qs the whole drive flow, waste included. Reproduced: 30 L/min, 2 m fall, 10 m lift gives 3.6 L/min (5,184 L/day).

| Fall 2 m, supply 30 L/min, lift (m) | Lift ÷ fall | Delivered L/min | L/day | Waste L/min |
|---|---|---|---|---|
| 4 | 2 | 9.00 | 12,960 | 21.0 |
| 6 | 3 | 6.00 | 8,640 | 24.0 |
| 10 | 5 | 3.60 | 5,184 | 26.4 |
| 15 | 7.5 | 2.40 | 3,456 | 27.6 |
| 20 | 10 | 1.80 | 2,592 | 28.2 |

Drive pipe 5–10 × the fall, at least 3 m: 5–10 m for a 1 m fall, 10–20 m for 2 m (rigid pipe). **Caution:** a constant η = 0.6 is likely generous at lift ratios of 7–10 (Vol10 itself allows lift up to 5–10 × the fall). Published ram efficiency charts fall as the lift ratio rises; no chart was opened here, so treat 0.6 as an upper bound at low ratios and halve the delivered figure when the lift ratio exceeds about 5 until you have measured it (C-A10-36, unverified).

Failure modes: air chamber waterlogged (hammer becomes sharp, delivery drops; open the snifter); waste valve fouled by leaves; drive pipe flexing (use rigid pipe); freezing (drain before hard frost). Test: time delivery into a pail for 5 minutes and compare with the table.

## 8. Ditch capacity (Vol10 §14.7)
Vol10: a 0.3 m bottom × 0.15 m deep ditch at slope 0.1–0.3 % and speed under 0.5–0.9 m/s (clay loam) carries about 25 L/s. Manning's equation, with an assumed roughness n of 0.020–0.030 for a clean earth ditch (a textbook range, **not sourced here**):

| Shape | n | S = 0.1 % | S = 0.2 % | S = 0.3 % |
|---|---|---|---|---|
| Rectangular (0.3 × 0.15 m), area 0.045 m² | 0.020 | 12.7 L/s (0.28 m/s) | 17.9 (0.40) | 21.9 (0.49) |
| | 0.025 | 10.1 (0.22) | 14.3 (0.32) | 17.5 (0.39) |
| | 0.030 | 8.4 (0.19) | 11.9 (0.27) | 14.6 (0.32) |
| Sloping sides 1:1 (area 0.0675 m²) | 0.020 | 21.9 (0.33) | 31.0 (0.46) | 38.0 (0.56) |
| | 0.025 | 17.6 (0.26) | 24.8 (0.37) | 30.4 (0.45) |
| | 0.030 | 14.6 (0.22) | 20.7 (0.31) | 25.3 (0.38) |

**Finding (C-A10-37).** The 25 L/s figure holds for an earth ditch with sloping sides at about 0.2 % slope and n = 0.025; for a square-cut ditch the same dimensions carry 8–22 L/s. All speeds are below the Vol10 sand limit of 0.3–0.5 m/s except two high-slope, smooth cases (0.46–0.56 m/s). A reader should state the side slope when quoting the capacity. Worked example: a ditch 0.4 m bottom, 0.2 m deep, 1:1 sides, S = 0.2 %, n = 0.025: A = 0.12 m², P = 0.966 m, R = 0.124 m, V = 0.124^(2/3) × 0.0447 ÷ 0.025 = 0.45 m/s, Q = 53.5 L/s. (Script section 3b.)

Measure slope with the hose level: drop ÷ length, 0.2 % = 20 mm per 10 m. Failure modes: scour above 0.5 m/s in sand; silting below about 0.2 m/s; seepage loss 20–50 % in unlined sand (Vol10), which means a source of 25 L/s may deliver 12–20 L/s at the far end.

## 9. Irrigation and roof water (Vol10 §11, §14.3, §14.7)

### 9.1 Irrigation arithmetic
1 L/s = 86.4 m³/day = 8.64 mm/day on 1 ha. Vol10 prints 8.6; it reproduces. Garden need 25 L/m² per week = 3.57 mm/day. Area one steady flow can serve = flow × seconds ÷ need:

| Flow | Hours/day | Area at 100 % | Area at 60 % efficiency |
|---|---|---|---|
| 1 L/s | 24 | 2.42 ha | 1.45 ha |
| 1 L/s | 12 | 12,096 m² | 7,258 m² |
| 0.5 L/s | 12 | 6,048 m² | 3,629 m² |
| 0.3 L/s | 8 | 2,419 m² | 1,452 m² |
| 0.1 L/s | 8 | 806 m² | 484 m² |

Worked example. A hand-pumped well delivering 6 L/min (0.1 L/s) for 2 hours a day gives 6 × 120 × 7 = 5,040 L a week: 202 m² at 100 %, 121 m² at 60 %. A kitchen garden of 100 m² is the realistic limit for a hand pump on a deep well; a field crop is not irrigable that way.
Border strip: 15 m × 150 m at 1–2 L/s per metre of width is 15–30 L/s; to give 50 mm (50 L/m² over 2,250 m²) takes 1.0–2.1 hours.

### 9.2 Roof water
L = roof area (m²) × rain (mm) × 0.8. 100 m² and 1 mm gives 80 L. Vol10 says a roof yields about 100 L/day per 100 m². Reverse: 100 L/day is 36,500 L/yr, needing 456 mm of liquid precipitation on the roof each year. Sensitivity:

| Annual liquid precipitation (mm) | L/yr per 100 m² roof | L/day average |
|---|---|---|
| 250 | 20,000 | 55 |
| 350 | 28,000 | 77 |
| 450 | 36,000 | 99 |
| 500 | 40,000 | 110 |

**Finding (C-A10-38).** The 100 L/day figure holds only if about 450 mm a year reaches the tank. Snow water melted from the roof counts, rain alone is usually less, and no climate normal was opened for this supplement; state the local annual figure before trusting the rule. Also: it is an average. A dry month gives nothing, so storage is sized for the longest dry spell, not the average: 4 people × 15 L × 90 days = 5,400 L.
Wind-pump tank: 490 L/day × 5–7 days = 2.45–3.43 m³; Vol10's 2.5–3.5 m³ holds.

## 10. Suction limit (Vol10 §14.3)
A suction pump lifts by letting air pressure push water up the pipe. Ceiling = pressure ÷ (ρ g). Standard-atmosphere pressure with elevation (formula in the script, Magnus-type vapour pressure for water):

| Elevation (m) | Pressure kPa | Ideal lift (m) | With 15 °C water vapour | Vol10 practical |
|---|---|---|---|---|
| 0 | 101.3 | 10.3 | 10.2 | — |
| 670 (central Alberta, illustrative) | 93.5 | 9.5 | 9.4 | 5–6 |
| 1,500 | 84.6 | 8.6 | 8.5 | — |
| 3,000 | 70.1 | 7.2 | 7.0 | — |

The practical 5–6 m is 55–63 % of the ideal 9.4 m at 670 m; the gap pays for pipe friction, leaks, valve lag and vapour bubbles at the pump. The rule holds as a safe design number and is conservative. Warm water (Vol10 mentions none) loses lift fast; at 60 °C the vapour pressure is about 19.9 kPa and the ideal lift at 670 m falls from 9.4 to 7.5 m (script section 6).
Boiling rule (Vol10 §11): 100 − elevation ÷ 300. Checked against the same pressure model: 97.8 °C at 670 m, 96.7 at 1,000, 93.3 at 2,000, 90.0 at 3,000; the rule agrees within 0.1 °C.

## 11. Formulas, collected
- Rod load (kg) = bore area (cm²) × depth (m) × 0.1.
- Flow (L/min) ≈ 0.75 × area (cm²) × stroke (cm) × strokes/min ÷ 1,000.
- Ram delivered = η × supply × fall ÷ lift; η ≤ 0.6.
- V = R^(2/3) S^(1/2) ÷ n; Q = A × V.
- Irrigated area (m²) = flow (L/s) × 3,600 × hours × 7 ÷ 25 × efficiency.
- Roof litres = area × mm × 0.8.
- Suction ceiling (m) ≈ 10.33 × (1 − 2.26 × 10⁻⁵ × elevation m)^5.26.

## 12. Field card R10-07 — Water-lifting and flow numbers (print and tape up)
1. Pump rod load kg = bore cm² × depth m × 0.12. Over 35 kg: smaller bore, two-person lever or windmill.
2. Pump flow ≈ 0.75 × bore area × stroke × strokes per minute ÷ 1,000.
3. Ram delivered = 0.6 × supply × fall ÷ lift; halve it when lift ÷ fall exceeds 5 until measured.
4. Earth ditch with sloping sides, 0.3 m bottom, 0.15 m deep: about 10–30 L/s at 0.1–0.3 % slope; square cut is lower. Speed below 0.5 m/s in sand.
5. 1 L/s = 86.4 m³/day = 8.64 mm/day on 1 ha. A garden needs 3.6 mm/day (25 L/m²/week).
6. Roof: 80 L per mm per 100 m². 100 L/day needs 456 mm/yr on a 100 m² roof.
7. Suction: plan 5–6 m (ideal 9.5 m at 670 m).
8. Boiling point ≈ 100 − elevation ÷ 300 °C.
Record: place, date, measured pail flow, stroke count, measured load. Compare each field measurement with this card and write the difference.

## 13. Sources, assumptions and verification
Verification label: **Draft; Calculation-checked** (author, one script, saved output; not independently re-run). Reproduces: Vol10 rod loads, flows, ram example, 8.64 mm/day, 25 L/m² per week conversions, wind-pump tank, boiling rule. Found in part: 35 kg limit with allowance, 25 L/s ditch figure, 100 L/day roof figure, ram η at high lift ratio.
Assumptions, unverified: Manning n 0.020–0.030; volumetric efficiency 73–80 % is implied by Vol10 flows, not measured; standard-atmosphere formula recalled; vapour-pressure formula recalled; ram efficiency curve not opened; Alberta precipitation not opened; leather cup life not checked. Original Vol06 Ch4 not re-opened. No test, no specialist review, no print proof.
Cross-references: Vol10 Ch2 §11, §14; A10 R10-03, R10-05, R10-06; A10 Ch4 supplement A §19 (weep hole); A06 water continuity; A07 Ch2B (levers, mechanical advantage); A02 (irrigation use).

## 14. Inspection, maintenance, resource use, environmental limits, risks, troubleshooting
- Inspect: pump cup and valve (autumn), ram air chamber (monthly in use), ditch for scour and silt (after each flood), roof catchment filters (spring and autumn).
- Resource use: all four devices need only wood, leather, pipe and stone; none needs an engine. A pump of 40 mm bore needs about 9 kg of lift load over the 3–4 m of lever; the ram uses 30 L/min of stream flow that is returned downstream.
- Environmental limits: freeze (drain, weep hole), spring freshet 10–50 × base flow (Vol10), drought lowering well level below the foot valve.
- Risks: wells, cisterns and pits without rope and air (Vol10); a loaded rod snapping; ditch breach onto lower buildings; do not irrigate raw crops with manure or latrine water (Vol10).
- Troubleshooting: pump gives air only → water below foot valve or cup worn; ram stops → check air chamber, waste valve and supply level; ditch overtops → silt or slope less than 0.1 %.

## 15. Open items
Source Manning n and a ram efficiency chart from a primary text; open local precipitation and elevation records; independently re-run the script; test one pump rod load with a spring balance.
