# A05 Chapter 1A — Water power: surveying a site, budgeting power, and sizing the spillway

Status: DRAFT. Develops Vol05 Ch1 sections 2, 3.2, 3.3 and 3.6 (original text preserved unchanged in the archive). Arithmetic verified by script (review/calc/A05_water_power_calc.py). No field test, no specialist hydrology or dam-safety review. Not publication-approved.

## 1. Purpose
To let a community decide, with a measuring stick, a bucket and a watch, whether a creek can drive a mill, pump or shop; how much power to expect; and how wide a spillway must be so a flood passes over the weir and not around it. This chapter replaces guessing with tables you can use on paper.

## 2. Principles
Water at height holds energy. Power available at the wheel shaft:
**P (W) = 9.81 × Q × H × e**, with Q in litres per second (L/s), H = net head in metres, e = efficiency as a fraction. (Q in L/s times 9.81 N/L of water weight gives N/s; times metres gives W.) The original manuscript uses 9.8; the difference is 0.1%.
Flow over a weir crest rises as the 1.5 power of the water depth above the crest: doubling depth passes 2.8 times the flow. A narrow spillway therefore makes the pond rise quickly in flood.
Design flow is the lowest reliable flow (late winter); survival flow is the spring flood. They can differ by 10 to 50 times.

## 3. Prerequisites
Original Vol05 Ch1 sections 3.1 (survey seasons), 3.4 (checklist) and 12 (safety). Measurement basics: A04 field measurement tools and volume measures (development/core/A04-stage05-*). Never survey alone in spring melt or on ice (Section 17).

## 4. Materials
Bucket of known volume (a 10 L bucket, checked by filling with a marked 1 L container ten times); watch or a counted-seconds method (count "one-thousand-one"; calibrate against a pendulum: a 0.994 m pendulum swings one way in 1 s); 30 m of cord with 1 m knots or a measured stick; floats (orange, corked half-full bottle); clear garden hose 5 to 10 m, filled with water; two straight sticks; paper, pencil, this chapter's tables.

## 5. Tools and how to make them
- **Hose level (head).** Fill hose with no bubbles (hold it up to light, tap out bubbles). Hold one end at the top water surface, the other downslope; water settles in each end at the same level. Height difference between the end you hold and the water level in the far end, added step by step downhill, is the fall. Error source: bubbles, a kinked hose, wind. Repeat the traverse uphill; the two totals should agree within about 5%.
- **A-frame level.** Two 1.8 m sticks hinged at the top, a crossbar about 1 m up, plumb string from the apex. Mark level on the crossbar by standing it on a flat board, then swapping its legs end for end: the midpoint of the two string marks is level. Each pace down a slope is the leg length minus the shim needed to level it.
- **Calibrated bucket.** Verify volume as above; record on the bucket.
No step depends on a manufactured instrument.

## 6. Substitutions
Hose unavailable: a long, straight, well-wetted board with a spirit level made from a clear bottle two-thirds full of water laid flat (bubble centres at level) works for steps under 2 m. Watch unavailable: pulse counting is poor (50 to 100 beats per minute, varies); use the pendulum above. Bucket unavailable: any pot of known volume, measured by water poured from a marked container.

## 7. Procedure (standard conditions)
**A. Flow, small stream under about 100 L/s (bucket).** Force all water through one notch or pipe. Fill the bucket, timing with the watch. Q = litres / seconds. Do three fills; average. Example: 10 L fills in 4.0, 4.4, 4.2 s: mean 4.2 s; Q = 10/4.2 = 2.4 L/s.
**B. Flow, larger stream (float).** Choose a straight reach 10 m long. Float 5 runs; mean time t (s); v_surface = 10/t. Measure width W at three places and depth every 0.5 m across; mean depth D. **Q (L/s) = 1000 × W × D × v_surface × 0.8.** The 0.8 factor is a rule of thumb for the surface-to-mean velocity ratio (reported values vary with channel roughness, commonly about 0.8 to 0.9; unverified here; use 0.8 as the cautious value). Example: W 4 m, D 0.3 m, t 20 s (v = 0.5 m/s): Q = 1000 × 4 × 0.3 × 0.5 × 0.8 = 480 L/s.
**C. Head.** Walk the hose level from the intended weir pool surface to the planned tailwater (where the wheel discharges). Add the steps. Subtract 5 to 10% for channel slope losses, as in the original: net head = 0.925 × measured gross, for planning.
**D. Power.** Use the tables in Section 9 or the formula.
**E. Spillway width.** Estimate the flood flow (Section 10), pick an allowable flood depth over the crest, read the crest width from Table 3.

## 8. Four operating conditions
- **Standard:** all steps above, three survey seasons, two independent head traverses.
- **Resource-constrained:** one season plus local testimony and flood marks; use the lowest flow seen; assume head 15% lower.
- **Emergency (short-term pumping or milling only, weeks):** one head traverse and bucket or float measurement; run the wheel off a temporary board weir only while someone watches the water level; remove it before melt. No permanent structure.
- **Last resort:** if no instruments at all, count how long a log floats down a measured stretch, estimate depth by wading with a stick (only when water is low, slow and warm enough to wade safely), and build nothing that holds more than a hand-height of water above people.

## 9. Formulas, worked examples and tables
Worked example (original Vol05): Q 40 L/s, H 3 m, overshot e 0.65. P = 9.81 × 40 × 3 × 0.65 = 765 W at the shaft (original rounds to 760). After about 15% gear and bearing loss: 765 × 0.85 = 650 W at the stone. If net head is 0.925 × 3 = 2.78 m: P = 708 W at the shaft.
**Table 1. Shaft power (W), overshot wheel, e = 0.65** (assumed; measure your own wheel)

| Q L/s \ H m | 1.5 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 10 | 96 | 128 | 191 | 255 | 319 |
| 20 | 191 | 255 | 383 | 510 | 638 |
| 40 | 383 | 510 | 765 | 1020 | 1275 |
| 80 | 765 | 1020 | 1530 | 2040 | 2551 |

For breastshot (assumed e 0.45) multiply the table by 0.45/0.65 = 0.69; for undershot (assumed e 0.30) by 0.46. Efficiencies are the manuscript's ranges; not independently verified.
**Torque:** T = P / ω, ω = rpm × 2π/60 (= rpm × 0.1047). Example: 765 W at 8.8 rpm: ω = 0.921 rad/s; T = 830 N·m (as original), equal to the weight of 85 kg at 1 m. Size shafts and arms for 2 to 3 times this.
**Weir flow:** Q = C × L × H^1.5 (Q in m³/s, L crest width in m, H water depth above crest in m, measured upstream of the crest, about 3 H back). For a broad-crested crest the ideal value is C = (2/3)^1.5 × √9.81 = 1.70 (derivation constant; confirmed from the formula as published at ponce.sdsu.edu, 2026-12-03). Real crests lose some flow to friction and contraction, so use **C = 1.45 for planning** (assumed from the general range of discharge coefficients, not verified from a specific source; it is the cautious choice because it gives a wider crest).
**Table 2. Flow per metre of crest (m³/s per m)**

| H (m) | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 |
|---|---|---|---|---|---|
| Ideal C 1.70 | 0.054 | 0.152 | 0.280 | 0.431 | 0.603 |
| Planning C 1.45 | 0.046 | 0.130 | 0.238 | 0.367 | 0.513 |

**Table 3. Crest width L (m) needed at H = 0.3 m**

| Flood flow m³/s | 1 | 2 | 3 | 5 |
|---|---|---|---|---|
| C 1.70 | 3.6 | 7.1 | 10.7 | 17.8 |
| C 1.45 (use this) | 4.2 | 8.4 | 12.6 | 21.0 |

## 10. Correction candidate C-A05-1 (spillway sizing in original Vol05 Ch1 §3.6)
Original: "a flood depth of 0.3 m over a crest passes about 0.5 m³/s per metre ... 3 m³/s needs at least 6 m." Calculation: the ideal broad-crested flow at 0.3 m is 0.28 m³/s per metre (a theoretical upper bound); even sharp-crested weirs with C about 1.84 pass about 0.30 (C value from memory, unverified). The original figure is about 1.8 times too high. A 6 m crest at 0.3 m passes at most 1.7 m³/s ideal (1.4 with C 1.45), not 3. For 3 m³/s you need 10.7 m (ideal) or 12.6 m (planning), or accept more depth: at H = 0.5 m, 3/(1.45 × 0.5^1.5) = 5.9 m. Raising allowable depth costs freeboard; see abutment rule (at least 0.5 m above crest) and keep floodwater below the mill floor line. Status: proposed, unapproved; original retained.
Estimating the flood: measure the high-water mark's width, depth and (from debris line slope or eyewitness) velocity, then apply Procedure B; or take the largest flow you can document. Unverified for ungauged Alberta creeks; add margin of 50% or more.

## 11. Inspection and tests
Check bucket volume; repeat flow tests three times with spread under 10%; hose traverse up and down within 5%; confirm weir crest is level over its length (hose level) to within 20 mm; after the first high water, walk the structure and record scour at the apron.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Measured power 30% below table | wheel efficiency lower, head loss, leakage | check bucket gaps, gate seals, head measured from wrong surfaces |
| Pond overtops abutment | spillway too narrow or crest not lowest section | widen and lower spillway; raise abutment |
| Scour behind weir | no apron | add large rock, length at least twice height |
| Flow falls in winter | frazil or anchor ice, freeze to bed | see original §10; mill in batches |
| Two head traverses disagree over 5% | bubble in hose, step error | redo with fresh fill |

## 13. Maintenance
Rake bar rack daily in leaf-fall and melt; grease or tallow bearings as original §5.3; inspect weir, apron and abutments after every flood and each spring; record pond level against a staff gauge (a marked post) to track silting.

## 14. Resource use and environmental limits
Water diversion removes flow from the creek reach: leave a bypass so the reach below is not dried, because the creek may also be drinking water and fish habitat. Many prairie creeks run dry in late summer. Winter frazil ice can stop flow entirely.

## 15. Risks and specialist review
Dam failure can drown people downstream; do not build above homes or roads; keep height to about 1.5 m or less as the original. Dam safety, flood estimation and ice loads need a person with hydraulic engineering experience if one exists. Wading in cold fast water is hazardous (hypothermia within minutes).

## 16. Drawings
See development/illustrations/A05/A05-F01-weir-and-head-survey.svg (monochrome, labelled, not to scale; dimensions are design values only).

## 17. Cautions on survey timing
Do not survey ice or breakup alone; use a rope and a second person; stay off cornices and undercut banks.

## 18. Cross-references
Original Vol05 Ch1 sections 2, 3, 4 (wheel types), 10 (seasonal), 12 (safety); A04 field measurement tools; A01 water continuity (mill upstream of latrines); A06 water continuity.

## 19. Next steps for this volume
Wheel layout, gear tooth geometry and shaft sizing calculations; wind rotor sizing; Ch2 (wood, charcoal, biogas), Ch3 (electricity), Ch4 (engines), Ch5 (transport), Ch6 (communications) remain undeveloped.

## 20. Sources and verification status
- Original Vol05 Ch1 text (archive, unchanged).
- Weir formula Q = C L H^1.5 and C = (2/3)^1.5 g^0.5: Ponce, SDSU, https://ponce.sdsu.edu/onlinechannel14.php (accessed 2026-12-03).
- Air density calculation (ideal gas, 101,325 Pa): -25 C gives 1.42 kg/m³ vs 1.18 at +25 C, ratio 1.20, so original "about 20% denser" holds.
- Verification level: calculation-run by author only (not independent re-run). Efficiencies, 0.8 velocity factor, C = 1.45, sharp-weir 1.84 are unverified assumptions. Specialist review, field test and print proof pending.
