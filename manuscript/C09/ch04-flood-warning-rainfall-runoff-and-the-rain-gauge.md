# C09 Chapter 4: Flood warning: rainfall, runoff and the rain gauge

Volume C09. Status: DRAFT, folded into the manuscript from `development/C09/C09-ch2-20261203T204151Z-flood-warning-from-rainfall-runoff-and-rain-gauge.md` (original kept unedited) by task T4 on 2026-12-05. Nothing was removed from the draft's text. The notes below were added; the draft's own verification labels (SOURCE-READ, SCRIPT-CHECKED, UNVERIFIED, ASSUMED) are unchanged.

**Safety page, read first.** The draft's own risk statement, repeated here:

Wrong triggers can cause false alarms (loss of trust) or missed floods (death). A hydrologist should review any trigger table that a community will rely on for life-safety decisions, in particular the CN choice, Tc and the lowering of triggers for wet ground. Do not remain in the stream valley while counting.

**Cross-references by volume and chapter.** A07 ch 1, ch 4, ch 10 (measurement, units, weather and calendar); A01 ch 1; C09 ch 3 (staff gauge, rise rate, trigger levels); C09 ch 2 (what to do when the trigger is reached); B03 and B09 (small catchments).

**Time ordering.** Before the season: build and read the gauge (sections 6 and 7). First hour of a storm: sections 12 and 13 (trigger table). Long term: keep the rain log (C09 ch 10).

**Calculation check.** `review/calc/C09_ch2_runoff_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly.

## Original draft header

Additive draft, UTC 2026-12-03. Volume C09 (Flooding and sea-level rise). Status: DRAFT (calculation-checked; sources partly read in full, partly secondary; no field test). Arithmetic: review/calc/C09_ch2_runoff_calc.py (output C09_ch2_runoff_calc.out.txt); key numbers re-derived by hand (section 21).
Cross-references: C09 Ch1 (staff gauge, rise rate, Manning, trigger levels: sections 6, 8, 10); A07 Ch1A (measurement, timekeeping); A01 (shelter, water); A06 Ch1 (timber checks for gauge posts).
Scope: SMALL CATCHMENTS (a farm, a village stream, a street drain; up to about 80 ha for the peak-flow method, see 8). Not covered: large river forecasting, snowmelt, ice jams, dam failure, coastal surge (later chapters).

## 1. Purpose
Ch1 told the reader how to judge water that is already here. This chapter extends the warning time upstream: from a rain gauge and a map-free walk of the catchment, estimate (a) how much of the rain becomes runoff, (b) the peak flow a small stream or drain must carry, (c) how many minutes after the rain the peak arrives, and (d) what rain total or intensity should trigger the "alert, act, leave" levels of Ch1 section 10. A paper table replaces any software.

## 2. Principles
1. **Rain depth is volume per area.** 1 mm over 1 m² is 1 litre; 1 mm over 1 ha is 10 m³ (10 000 m² × 0.001 m).
2. **Only part of the rain runs off.** Soil, vegetation and hollows absorb the first rain; wet or hard ground absorbs little. Two standard ways to express this are the runoff coefficient C (fraction of peak intensity that appears as peak flow) and the curve number CN (depth of runoff after a whole storm).
3. **The peak comes when the whole catchment contributes.** The time of concentration Tc is the time for water from the farthest point to reach the outlet. Rain shorter than Tc never has the whole catchment feeding the peak; rain longer than Tc gives the peak flow for the rain intensity over Tc.
4. **Flood waves travel faster than the water.** The crest of a rise moves at a speed c somewhat above the water speed v (section 11).
5. **Everything here is an estimate good to roughly a factor of two** (C, CN and Tc are judged, not measured). Use the tables to rank danger and set triggers, then correct the triggers from the local flood log.

## 3. Prerequisites
Ch1 sections 6, 8 and 10; ability to multiply, divide, take a square root and (for Tc) raise a number to a power: use the lookup Table 3 if no calculator exists; a 10 m cord and a means of timing (A07).

## 4. Materials and inputs
| Item | Value | Basis |
|---|---|---|
| Unit conversion | 1 mm over 1 ha = 10 m³ | arithmetic |
| Rational method (SI) | Q (m³/s) = C × i (mm/h) × A (ha) ÷ 360 | TxDOT Hydraulic Design Manual, Eq. 4-20, Z = 360 [S1] |
| Rational method limit | about 80 ha (200 acres), no significant flood storage | TxDOT [S1] |
| Runoff coefficient C | Table 1 | TxDOT Table 4-10 [S1] |
| Curve number runoff | Q = (P − 0.2S)² ÷ (P + 0.8S), valid for P > 0.2S, else Q = 0; S (mm) = 25 400 ÷ CN − 254 | USDA NRCS NEH Part 630 Ch. 10 [S2]; mm form derived by the author from the inch form S = 1000/CN − 10 |
| Time of concentration | Tc (min) = 0.0195 × L^0.77 × S^−0.385; L in m along the flow path, S slope (m/m) | Kirpich 1940 as quoted by a secondary web page [S3]; original not seen |
| Rain gauge | straight-sided can or funnel and tube; geometry only | derived |

## 5. Condition tiers
- **Standard**: a calibrated gauge read at fixed times, a catchment sketch with L and S, a table of triggers pinned beside the staff gauge, a log.
- **Resource-constrained**: a straight-sided tin read with a ruler or notched stick; C and CN guessed from Table 1 and Table 4 by walking the catchment; triggers set from the worst past flood recalled by neighbours.
- **Emergency**: no gauge. Use the rule "rain heavy enough that you cannot see 100 m, or that fills a cup left outside by 25 mm (about the depth of a finger joint) in one hour" as a prompt to go and read the Ch1 staff gauge hourly (author's rule of thumb, ASSUMED, not validated). Do not wait for rain readings if the river is already rising.
- **Last resort**: no tools, no time. A sudden rise in a stream (water turning muddy and carrying debris, sudden roar) means leave the channel and valley floor at right angles to the flow now; do not try to estimate.
Residual risks in every tier: rain over the upstream catchment you cannot see, intense short bursts, saturated or frozen ground raising runoff, and blockages that release suddenly.

## 6. Tools and how to make them
### 6.1 Straight-sided rain gauge (simplest)
A can or bucket with vertical straight sides and a flat bottom, at least 10 cm across and 15 cm deep, set in a post ring in an open space (distance from walls and trees at least twice their height, ASSUMED common siting rule, not sourced here) with the rim level and about 1 m above the ground to avoid splash. Depth of rain = depth of water in the can, measured with a ruler or notched stick. Fixed fact: the reading is the rain depth only if the sides are straight (a tapered bucket needs a table). Empty it after each reading.
Worked (script G1): a can of 10 cm diameter has area 78.54 cm², so 1 mm of rain is 7.85 mL and 25 mm is 196 mL. Pouring the contents into a straight-sided measuring cup of known volume gives the depth: depth (mm) = volume (mL) ÷ 7.854.
### 6.2 Funnel and tube gauge (reads small rain)
A collecting funnel of diameter D_c leading into a narrow straight tube of inside diameter D_t. Rain depth = tube depth ÷ (D_c/D_t)². Worked (script G2): D_c = 20 cm, D_t = 6 cm: ratio 11.11, so 1 mm of rain stands 11.1 mm high in the tube and a full 100 mm tube means 9.0 mm of rain. Calibrate with a measured volume: pour in 31.4 mL (equal to 1 mm over the 314 cm² collector; script G2) and mark the tube level; do not trust the diameters alone.
Drawing: C09-F02 (development/illustrations/C09/C09-F02-rain-gauge-sections.svg): both gauges in section, parts numbered; dimensions as given above; not to scale.
### 6.3 Intensity from the log
i (mm/h) = depth (mm) ÷ time (h). Worked (script G3): 22 mm in 30 min is 44 mm/h; 12 mm in 15 min is 48 mm/h. Read the gauge every 15 minutes during heavy rain; intensities from long intervals hide short bursts.
### 6.4 Catchment sketch (map-free)
Walk the stream upward to the farthest point that drains to your gauge. Pace or cord the path length L (m) and note the height drop from the top of the path to the outlet (a water-level tube or A07 levelling method) to give S = drop ÷ L (script K3: 40 m over 2000 m gives 0.020). Estimate the area A in hectares by pacing a rough polygon (1 ha = 100 m × 100 m) and list land cover by area for Table 1.

## 7. Substitutions
Gauge: any straight-sided jar or bucket; a plastic bottle with the top cut off if a straight section is used (read only on the straight part). Ruler: a notched stick calibrated with a measured volume. Time: pulse counts at an assumed 70 beats/min per Ch1 section 7, with the A07 caution. C and CN: pick the nearest rows of Tables 1 and 3 rather than inventing values.

## 8. Peak flow by the rational method
Formula (SI): Q = C i A ÷ 360 (m³/s) with i in mm/h and A in ha [S1]. Use i = the rain intensity averaged over Tc.
Table 1 (TxDOT Table 4-10, transcribed [S1]; ranges, choose within the range by judgment):
| Cover | C |
|---|---|
| Roofs, drives and walks | 0.75–0.95 |
| Streets: asphalt / concrete / brick | 0.85–0.95 / 0.90–0.95 / 0.70–0.85 |
| Parks, cemeteries | 0.10–0.25 |
| Lawns, sandy soil, flat (2%) / average (2–7%) / steep (7%) | 0.05–0.10 / 0.10–0.15 / 0.15–0.20 |
| Lawns, heavy soil, flat / average / steep | 0.13–0.17 / 0.18–0.22 / 0.25–0.35 |
| Unimproved, sand or sandy loam, 0–3% / 3–5% | 0.15–0.20 / 0.20–0.25 |
| Unimproved, black or loessial soil, 0–3% / 3–5% / over 5% | 0.18–0.25 / 0.25–0.30 / 0.70–0.80 |
| Deep sand | 0.05–0.15 |
| Steep grassed slopes | 0.70 |
| Residential single-family / multi-unit detached / attached | 0.30–0.50 / 0.40–0.60 / 0.60–0.75 |
| Business: downtown / neighbourhood | 0.70–0.95 / 0.30–0.70 |
Worked 1 (script R1): C = 0.35, i = 50 mm/h, A = 40 ha: Q = 0.35 × 50 × 40 ÷ 360 = 700 ÷ 360 = 1.944 m³/s.
Worked 2, mixed catchment (script R2): 30 ha of cover with C = 0.20, 8 ha with 0.35, 2 ha with 0.90: weighted C = (30×0.20 + 8×0.35 + 2×0.90) ÷ 40 = 10.6 ÷ 40 = 0.265; at 50 mm/h Q = 0.265 × 50 × 40 ÷ 360 = 1.472 m³/s. The 2 ha of hard surface (5% of the area) supplies 1.8 of the 10.6 weighted units, 17% of the flow.
Table 2 (script RM1): Q (m³/s) for A = 40 ha
| C \ i (mm/h) | 20 | 40 | 60 | 80 |
|---|---|---|---|---|
| 0.15 | 0.33 | 0.67 | 1.00 | 1.33 |
| 0.35 | 0.78 | 1.56 | 2.33 | 3.11 |
| 0.60 | 1.33 | 2.67 | 4.00 | 5.33 |
| 0.90 | 2.00 | 4.00 | 6.00 | 8.00 |
Scale linearly with area (80 ha doubles every entry). Limits: upper area limit about 80 ha [S1]; unreliable with flood storage (ponds, wide floodplains) or with rain over the ground already saturated, where C should be taken from the top of the range; the rational method gives a peak, not a volume or a time.
To judge the culvert or channel: compare Q with the capacity from Ch1 section 8.4 (Manning). Worked: peak 1.91 m³/s (section 10 chain) against the Ch1 channel of 27 m³/s at 2 m depth: that channel is not stressed; a 0.6 m pipe culvert full at about 1 m/s carries π(0.3)² × 1 = 0.28 m³/s (script not run for this line; hand arithmetic) and would be overtopped (design of culverts is for a later chapter).

## 9. Time of concentration
Kirpich: Tc (min) = 0.0195 L^0.77 S^−0.385 [S3]. Worked (script K1): L = 2000 m, S = 0.02: 2000^0.77 = 348.9; 0.02^−0.385 = 4.51; Tc = 0.0195 × 348.9 × 4.51 = 30.7 min (script 30.6 from unrounded values).
Table 3 (script K2): Tc in minutes
| L (m) \ S | 0.005 | 0.01 | 0.02 | 0.05 |
|---|---|---|---|---|
| 500 | 18.0 | 13.7 | 10.5 | 7.4 |
| 1000 | 30.6 | 23.4 | 18.0 | 12.6 |
| 2000 | 52.2 | 40.0 | 30.6 | 21.5 |
| 5000 | 105.7 | 81.0 | 62.0 | 43.6 |
Limits: the formula comes from small agricultural catchments in Tennessee and applies to defined channels on moderate to steep slopes; do not use it for overland sheet flow, flat paved areas or gentle slopes under about 0.5% [S3: secondary source]. Cross-check by walking: time a float (Ch1 section 8.2) down the main channel at flood and compare; if the two differ by more than a factor of 1.5, trust the float.

## 10. Runoff volume and trigger rainfall (curve number)
Formula: S = 25 400 ÷ CN − 254 (mm); Ia = 0.2 S; Q = (P − Ia)² ÷ (P + 0.8 S) for P > Ia, else Q = 0 [S2].
Table 4 (script CN1): runoff depth Q (mm) for storm rain P (rows) and CN (columns)
| P (mm) | CN 60 | CN 70 | CN 80 | CN 90 | CN 98 |
|---|---|---|---|---|---|
| 25 | none | 0.1 | 2.0 | 7.9 | 19.7 |
| 50 | 1.4 | 5.8 | 13.8 | 27.1 | 44.3 |
| 75 | 8.0 | 17.5 | 30.9 | 49.3 | 69.1 |
| 100 | 18.6 | 32.7 | 50.5 | 72.6 | 94.0 |
| 150 | 47.2 | 69.4 | 93.9 | 120.7 | 144.0 |
Initial abstraction Ia (mm): CN 60: 33.9; 70: 21.8; 80: 12.7; 90: 5.6; 98: 1.0. Below those rain depths no runoff is computed.
Choosing CN: **the curve-number class tables (cover, soil group, wetness) were not read in this run and are not reproduced here.** As a coarse guide only, the NRCS method is built so that a high CN (about 90 or more) describes paved, built-up or saturated catchments and a low CN (about 60) describes well-drained cover; anything else must come from the NEH tables [S2] (open item). For the first set of triggers, use the pair CN 70 (dry conditions) and CN 90 (saturated conditions) to bracket the answer.
Worked 1 (volume, script V1): a 100 ha catchment, CN 80, storm of 75 mm: Q = (75 − 12.7)² ÷ (75 + 50.8) = 3881 ÷ 125.8 = 30.85 mm; volume = 30.85 × 100 × 10 = 30 853 m³. Hand check: (62.3)² = 3881.3; 3881.3 ÷ 125.8 = 30.85.
Worked 2 (source examples reproduced by script N1): NEH Example 10-1: CN = 74, P = 4.3 in: S = 3.51 in, Q = 1.82 in; Examples 10-2 (0.65 in and 3.01 in for CN 55 and 88) and 10-4 (2.36 in for CN 73, P = 5.1 in) also reproduced. The SI form was cross-checked: P = 109.22 mm, CN 74 gives Q = 46.22 mm = 1.820 in.
### 10.1 Trigger rainfall: invert the formula
To find the storm depth that produces a chosen runoff depth Q: P = 0.2 S + 0.5 Q + 0.5 √(Q² + 4 S Q). (Derived by the author by solving the quadratic; script TR1 checks every table entry by substituting back into the forward formula.)
Table 5 (script TR1): storm rain P (mm) needed to give runoff Q
| Q (mm) \ CN | 60 | 70 | 80 | 90 | 98 |
|---|---|---|---|---|---|
| 5 | 65.6 | 47.7 | 33.2 | 20.3 | 9.2 |
| 10 | 80.3 | 60.1 | 43.4 | 28.2 | 14.8 |
| 20 | 102.9 | 79.5 | 59.7 | 41.4 | 25.3 |
| 40 | 138.6 | 110.7 | 86.9 | 64.7 | 45.7 |
Use: from the Ch1 staff gauge, find (once, from the log of a past flood) the gauge level that a runoff of Q mm over the catchment produces: volume = Q × A × 10 m³ (A in ha); divide by the stream flow duration to get a flow and compare with Ch1 section 8.4. Then the Q row of Table 5 gives the storm rain that should move the trigger from "alert" to "act". Worked: catchment CN 80, the log shows the stream reaches the "act" mark after about 20 mm of runoff: trigger "act" at P = 59.7 mm of storm rain; "alert" at 10 mm of runoff: 43.4 mm. Under saturated conditions (CN 90) the same triggers fall to 41.4 mm and 28.2 mm: **lower the rain triggers by about one third when the ground is saturated** (the ratio 41.4/59.7 = 0.69; this ratio is specific to this CN pair and is the author's reading of the table).

## 11. Travel of the crest down the channel
Crest speed c = dQ ÷ dA (kinematic-wave result for a single-valued rating, derived from continuity, not looked up here). For a very wide rectangular channel under Manning's equation c = (5/3) v; for the Ch1 trapezoid (b = 8 m, side slope 2:1, n = 0.035, S = 0.001) at y = 2 m the script (W1) gives c = 1.60 m/s against v = 1.14 m/s, a ratio of 1.40. Time for the crest to travel a reach: t = L ÷ c.
Table 6 (script W2): reach length against travel time at y = 2 m
| Reach (km) | at v = 1.14 m/s (h) | at c = 1.60 m/s (h) |
|---|---|---|
| 5 | 1.22 | 0.87 |
| 12 | 2.93 | 2.09 |
| 30 | 7.31 | 5.21 |
Use: if a gauge upstream 12 km away rises, expect the rise at your gauge in about 2 h (not 3 h), because the crest outruns the water. Limits: the wave attenuates and spreads over a flat floodplain, tributaries add flow, and the formula needs the channel of Ch1; do not extrapolate beyond the reach measured.

## 12. A complete worked chain (script CH1)
A 40 ha catchment with a main path L = 2000 m, drop 40 m (S = 0.02), C = 0.35, CN 80.
1. Tc = 30.6 min (section 9).
2. Gauge reads 25 mm in the last 30 min: i = 25 ÷ (30.6 ÷ 60) = 49.0 mm/h.
3. Peak Q = 0.35 × 49.0 × 40 ÷ 360 = 1.91 m³/s (section 8).
4. Storm total so far 25 mm at CN 80 gives Q = 2.0 mm runoff (Table 4): small volume. Prediction: modest rise; if the rain continues to 60 mm, runoff reaches about 20 mm (Table 5): the "act" trigger.
5. Compare with the channel (Ch1 8.4): the culvert or road crossing is overtopped long before the river channel.
Result: warning time from the start of intense rain to the first peak at the outlet is about Tc, 30 minutes, not hours: flash-flood timing. Decision lines belong on the paper trigger table beside the gauge.

## 13. Trigger table to pin up (print-first template)
| Level | Evidence (any one) | Action |
|---|---|---|
| Alert | storm total ≥ the Table 5 row at Q "alert" for your CN; or i > 25 mm/h for 30 min (author's prompt, ASSUMED) | read staff gauge hourly; move stock above the expected level |
| Act | storm total ≥ Table 5 "act"; or staff gauge at the Ch1 act mark | build barrier or move to higher ground; stop crossing the stream |
| Leave | gauge at the Ch1 leave mark; or rising faster than the Ch1 rise-rate warning; or upstream gauge rise (section 11) | go now, by the pre-planned route |

## 14. Failure modes and troubleshooting
| Problem | Cause | Response |
|---|---|---|
| Rain reading too low | splash, evaporation, wind eddy, obstruction nearby | resite; shield with a ring; read soon after rain |
| Rain reading too high | splash from ground, dirt, overflow | raise the gauge, empty after each reading |
| Peak larger than forecast | C taken too low, saturated ground, burst shorter than the log interval | use top of the C range; read every 15 min |
| Flood earlier than expected | Tc too long (channel straightened, paved) | cross-check with float time (section 9) |
| Flood later or smaller | storage in ponds or floodplain | calibrate to the flood log |
| Stream rises with no local rain | rain upstream or snowmelt, dam or debris release | use an upstream gauge; section 11 |
| Table 5 triggers disagree with experience | CN guess wrong | recalibrate to the flood log; the log wins |

## 15. Maintenance and inspection
Check gauge level and rim monthly; clear leaves and insects; recalibrate the funnel tube with a measured volume once a year; replace cracked or tapered cans; compare two gauges side by side when possible (readings within 10% is a reasonable agreement, author's criterion, ASSUMED). Re-walk the catchment after land-use change (fire, clearing, new paving): C and CN change.

## 16. Resource use
Straight can gauge: one can and one ruler; funnel gauge: a funnel, a straight tube, a stand; time: about 5 minutes a reading in storm, 15-minute interval; paper log. A 40 ha catchment walk takes about half a day for two people (ASSUMED).

## 17. Environmental limits
Not calibrated for snow, rain on snow, frozen ground (CN and C rise), steep burned slopes (debris flows), karst, or tropical monsoon intensities; the sources used are mainly North American and small-catchment. Rain gauge readings in strong wind under-catch (not quantified here). The rational method is for peaks only; the CN method assumes the rain is measured over the catchment: one gauge is representative only for a small area and a uniform storm.

## 18. Risks and specialist review
Wrong triggers can cause false alarms (loss of trust) or missed floods (death). A hydrologist should review any trigger table that a community will rely on for life-safety decisions, in particular the CN choice, Tc and the lowering of triggers for wet ground. Do not remain in the stream valley while counting.

## Earlier draft's notes, kept for reference (the plan in PLAN.md governs)
Ch1 staff gauge and trigger levels (section 10) are the receiving end of this chapter's triggers. Drawings: C09-F02 (rain gauge sections) drafted. Planned, not drawn: catchment sketch with L, S and A; trigger table card; crest-travel diagram. Later C09 chapters will use these tools for drainage, culverts and evacuation timing.

## 20. Open items
No local rain-intensity record is supplied; the reader must build one. CN class tables not read. C range selection unvalidated. Kirpich verified only from a secondary page. Triggers rule of 25 mm/h in 30 min is an assumed prompt. No field test of the gauge calibration. The crest-speed ratio 1.40 is for one channel only.

## 21. Sources and verification status
- [S1] Texas Department of Transportation, Hydraulic Design Manual, Chapter 4 Section 12 Rational Method (https://www.txdot.gov/manuals/des/hyd/chapter-4--hydrology/section-12--rational-method.html), fetched 2026-12-03 via a text extraction: Table 4-10 values and the limit of about 200 acres (80 ha) as extracted; the equation itself appears as an image in the page, so the form Q = CIA/Z with Z = 360 for SI units (m³/s, mm/h, ha) rests on the variable table in the extraction plus the author's check that 0.278 × C × i × A(km²) is equivalent (not run); original image not viewed.
- [S2] USDA NRCS National Engineering Handbook Part 630 Chapter 10, Estimation of Direct Runoff from Storm Rainfall (copy at irrigationtoolbox.com/NEH/Part630_Hydrology/H_210_630_10.pdf), first 100 000 of 192 047 characters read 2026-12-03: runoff equation, S–CN relation in inches, Ia = 0.2 S, and Examples 10-1, 10-2 and 10-4, all reproduced by assertion in the script. The SI conversion of S is the author's.
- [S3] Time-of-concentration web page (deltahydro.co.za/knowledge/time-of-concentration-methods/), secondary source, fetched 2026-12-03: gives Kirpich 1940 formula and applicability notes; the original paper was not seen.
Verification: every table computed by script; script assertions reproduce the NEH examples; hand re-derivations: 0.35 × 50 × 40 ÷ 360 = 1.944; 10.6 ÷ 40 = 0.265; 62.3² = 3881; 3881 ÷ 125.8 = 30.85 mm; P for Q = 10, CN 80: 12.7 + 5 + 0.5 × √(100 + 2540) = 17.7 + 25.7 = 43.4 mm; 1 mm over 1 ha = 10 m³; Kirpich 0.0195 × 348.9 × 4.51 = 30.7 min. Not verified: C ranges against the printed manual (transcribed from the page extraction); curve-number class tables; Kirpich original; crest-speed method beyond one channel; rain-gauge siting rule; all assumed triggers. Level: DRAFT, calculation-checked, partly source-verified.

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
| 8 | Peak flow by the rational method |
| 9 | Time of concentration |
| 10 | Runoff volume and trigger rainfall (curve number) |
| 11 | Travel of the crest down the channel |
| 12 | A complete worked chain (script CH1) |
| 13 | Trigger table to pin up (print-first template) |
| 14 | Failure modes and troubleshooting |
| 15 | Maintenance and inspection |
| 16 | Resource use |
| 17 | Environmental limits |
| 18 | Risks and specialist review |
| 20 | Open items |
| 21 | Sources and verification status |

## Figure list for this chapter
1. Rain gauge sections (exists: figures/C09-F02-rain-gauge-sections.svg)
2. Catchment sketch with area and time of concentration (to draw)
3. Trigger table template (to draw)

## T4 verification note
Folded, not rewritten: the arithmetic and sources are those of the original draft. `review/calc/C09_ch2_runoff_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly. No new web lookups were made for this chapter. No specialist has reviewed it. Items the draft marks UNVERIFIED or ASSUMED stay so.
