# A05 Chapter 1B — The overshot wheel, the gear train and the millstone: design arithmetic and checks

Status: DRAFT. Develops Vol05 Ch1 sections 4.1, 6.1 to 6.3a, 7.1 to 7.4 (original text preserved unchanged in the archive). Every number below was run in review/calc/A05_wheel_gear_calc.py. No wheel, gear or stone was built or tested; no specialist review. Not publication-approved. Follows Chapter 1A (A05 water power survey and sizing) for Q, head and power.

## 1. Purpose
To turn a measured flow Q and head H into a buildable overshot wheel, a gear train that raises its slow turning to millstone speed, and a stone that will neither burst nor starve. The chapter re-derives the original worked example so that you can repeat it for any creek, and it adds the checks the original left out: bucket fill, jet slot, gear forces, wood strength and the speed margin of a millstone.

## 2. Principles
- **Wheel size follows head.** An overshot wheel takes water at the top and carries it down in buckets, so the water gives up its weight, not its speed. The wheel diameter is the head minus about 0.4 m: 0.2 m for the water entering below the top and 0.2 m clearance above the tailwater. D = H − 0.4 (m).
- **Rotation follows rim speed.** Buckets throw water out above about 2 m/s (original); design at v = 1.2 m/s. Wheel rpm n = 60 v / (π D).
- **Width follows flow.** Each bucket should be only about a quarter to a third full so that it keeps its water until near the bottom. Bucket area a ≈ k × d × s, with d = bucket depth, s = bucket spacing along the rim, and k ≈ 0.6 for a typical bucket section (an assumption: draw your section at full size and measure it). Fill fraction f = Q / (k × w × d × v). Hence **w = Q / (k f v d)**. With k = 0.6 and f = 0.278, w = 6 Q/(v d), which is exactly the original manuscript's rule, so the rule hides a fill fraction of 28 %.
- **Power is the same whatever the wheel**: P = 9.81 × Q (L/s) × H × e (Chapter 1A). A slower, wider wheel wastes less water; it costs more gearing.
- **Gears trade speed for torque.** Power is constant (less losses): torque × rpm stays fixed. A 17:1 step-up divides the torque by 17.
- **Stone rim speed is the constant.** The original rule rpm ≈ 140 / D (m) gives a rim speed of π × 140 / 60 = **7.33 m/s for every stone diameter**, inside the original's 6 to 9 m/s band.

## 3. Prerequisites
Chapter 1A (survey, flow, head, weir). A04 measuring tools (pendulum clock, calibrated vessels). Wood, saws and a drawknife (Vol 4); iron work for bands and a rynd (Vol 9 Ch 2). Never work on a wheel or gear while water can reach it (Section 17).

## 4. Materials
Hardwood for cogs and staves (white oak is the best-documented case; see Section 9, strength); softer, rot-resistant timber (cedar, tamarack, spruce) for buckets and launder; hardwood or iron for the shaft; stone for the runner and bedstone (Section 11); hardwood plank, string, chalk, dividers made from two sticks and a nail; pegs, iron straps.

## 5. Tools and how to make them
- **String compass** for the pitch circle: a stake at the centre, a cord with a marker loop at radius R = PD / 2.
- **Wooden dividers** for stepping off cogs: two hardwood sticks pivoted on a bolt, with a thumb-screw or wedge to lock the span. Check the span against a straight stick marked with a knife.
- **Plumb and level** as in Chapter 1A (hose level, A-frame).
- **Template board** for the cog (thin plank, cut once, used for all cogs).
- **Pendulum timer** (0.994 m string pendulum gives 1 s per swing) to count wheel and stone revolutions; no manufactured tachometer needed.

## 6. Substitutions
- No hardwood: use dry maple, birch or ash cogs and make them thicker and more numerous (use 1.5 × face width); inspect weekly. This is a judgement, not a tested rule.
- No iron: wooden shaft with the original rule for sizing (Vol05 §5.4) and hardwood pillow blocks lined with tallow.
- No stone from outside: a glacial erratic granite or quartzite, ring-tested (Section 11); otherwise a feed-grade sandstone pair at lower speed for animal feed only.
- Belt or chain step-up where a second wooden stage is not possible (original §6.2 table).

## 7. Procedure (standard conditions): design an overshot wheel
1. **Head and flow.** From Chapter 1A take gross head H and the lowest reliable flow Q.
2. **Diameter.** D = H − 0.4.
3. **Bucket depth** d = D / 12 (original rule; it gives a buckets' depth about one-twelfth of the diameter).
4. **Rim speed** v = 1.2 m/s; **rpm** n = 60 v / (π D).
5. **Width** w = Q / (0.6 f v d) using f = 0.30; never less than 0.3 m (construction minimum); if w exceeds about 1.5 m, either split into two wheels or accept more width and a stiffer shaft.
6. **Bucket spacing** s ≈ 0.25 m; number of buckets N = π D / s.
7. **Jet.** Water leaves the launder at 1.3 to 1.5 m/s, slightly above the rim speed. Slot height h = Q / (v_jet × w). The head needed behind the slot is v_jet² / (2 × 9.81) = 0.10 m at 1.4 m/s; add 20 to 30 % for entry losses (assumed, unverified) and fit a sliding sluice board so the slot can be adjusted to the actual flow.
8. **Power** P = 9.81 × Q × H × 0.65. Verify later by measurement (Section 10).
9. **Gears** by Section 8 and 9.

**Worked example (original, re-run).** Q = 40 L/s, H = 3 m: D = 2.6 m, d = 0.217 m (0.22), n = 60 × 1.2 / (π × 2.6) = 8.81 rpm, w = 0.04 / (0.6 × 0.3 × 1.2 × 0.217) = 0.85 m (the original gives 0.9 m, which corresponds to f = 0.28, k = 0.6 and rounded d). Bucket area a = 0.6 × 0.217 × 0.25 = 0.0325 m² (the original used 0.033). With w = 0.9: bucket volume = 0.0325 × 0.9 = 29 L; buckets passing per second = 1.2 / 0.25 = 4.8; water per bucket = 40 / 4.8 = 8.3 L; fill = 8.3 / 29 = 28.5 %. Number of buckets = π × 2.6 / 0.25 = 32.7, so build 32 or 33. Jet slot: 0.04 / (1.4 × 0.9) = 0.032 m, i.e. **a slot only 32 mm high across 0.9 m**: a lesson in itself, because a plank gate with a 32 mm opening is easily jammed by a twig. Put a rake or bar rack upstream (Chapter 1A, Section 13). P = 9.81 × 40 × 3 × 0.65 = 765 W.

**Table 1. Overshot wheel designs by head and flow** (D = H − 0.4, v = 1.2 m/s, f = 0.3, k = 0.6, s = 0.25 m, e = 0.65; script section 2)

| H (m) | D (m) | d (m) | rpm | Buckets | Width at 20 L/s | at 40 L/s | at 80 L/s | Ratio to stone at 150 rpm |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.6 | 0.133 | 14.3 | 20 | 0.69 m | 1.39 m | 2.78 m | 10.5 : 1 |
| 3 | 2.6 | 0.217 | 8.8 | 33 | 0.43 m | 0.85 m | 1.71 m | 17.0 : 1 |
| 4 | 3.6 | 0.300 | 6.4 | 45 | 0.31 m | 0.62 m | 1.23 m | 23.6 : 1 |
| 5 | 4.6 | 0.383 | 5.0 | 58 | 0.30 m (min) | 0.48 m | 0.97 m | 30.1 : 1 |

Shaft power for these is Table 1 of Chapter 1A. Widths of 1.7 m or more should be split into two wheels on one shaft or two sites; bucket spacing fixed at 0.25 m while d changes is a simplification, so redraw the bucket section at full size for H = 2 and H = 5 before trusting k = 0.6.

## 8. Four operating conditions
- **Standard:** survey three seasons, full design above, trial-fit the whole gear train in the dry with a hand crank before water is let in.
- **Resource-constrained:** one season of flow; size for the lowest flow seen; use belts or a single 6:1 stage plus a pulley drive for a small stone (0.6 m); accept 40 to 50 % of the Table 1 power.
- **Emergency (weeks):** a lightweight plank wheel with fewer, shallower buckets, 1 to 2 m diameter, run directly on a pump or a small stone through a belt; fenced; never left unattended; remove before melt.
- **Last resort:** a horizontal paddle wheel (original §4.4) driving a stone directly (no gears), with 20 to 40 % efficiency; a hand quern if no stone-grade rock exists.

## 9. Formulas, worked examples and tables

### 9.1 Gear train
Gear ratio per stage = N_driven / N_driver (cogs or staves). Pitch diameter PD = N × p / π (p = pitch, mm). Chord for laying out a pinion = PD × sin(180° / N). Tangential force at the pitch circle F = T / R_pitch = P / v_pitch.

**Re-run of the original wooden train** (script section 3):

| Part | Teeth | Pitch (mm) | PD (mm) | Ratio | Shaft rpm |
|---|---|---|---|---|---|
| Pit wheel | 65 | 90 | 1862 | | 8.8 |
| Wallower | 16 | 90 | 458 | 4.0625 | 35.75 |
| Great spur wheel | 33 | 80 | 840 | | 35.75 |
| Stone nut | 8 | 80 | 204 | 4.125 | 147.5 |

Total ratio 16.76 : 1; stone 147.5 rpm = 147.5 × 0.9 π / 60 = **6.95 m/s rim speed**, inside the 6 to 9 m/s band (and 5 % below the rule's 7.33). Hunting tooth: gcd(65, 16) = 1, gcd(33, 8) = 1, so every cog meets every stave in turn. Chord for the stone nut staves: 203.7 × sin 22.5° = 78.0 mm (the original gave 78 mm). Wallower chord: 458.4 × sin 11.25° = 89.4 mm. Centre distance: stage 1: (1862 + 458) / 2 = 1160 mm; stage 2: (840 + 204) / 2 = 522 mm, to be adjusted by chalk test (original §6.3a).

**Forces.** P = 765 W at ω = 8.8 × 2π/60 = 0.921 rad/s gives T = 830 N·m. Pit wheel pitch radius 0.931 m: F = 830 / 0.931 = **892 N**. Check by F = P / v_pitch = 765 / 0.858 = 892 N. Stage 2 (ignoring losses): torque 830 / 4.0625 = 204 N·m at pitch radius 0.420 m, F = 486 N. Stone torque at 650 W (after drive losses) and 147.5 rpm (15.4 rad/s): **42 N·m**, or 93 N at the 0.45 m stone rim (this is the whole grinding drag). The gear train multiplies torque about 17-fold (16.76 : 1) between stone and wheel; a stalled stone is therefore a very strong stop, and the first thing to fail is a cog.

**Cog strength (cantilever check).** Treat one cog as a cantilever of thickness t = 0.040 m (0.45 × 90 mm pitch), face width b = 0.12 m, projecting h = 0.063 m, load F at the tip (conservative; real teeth share load). Section modulus Z = b t² / 6 = 3.2 × 10⁻⁵ m³. Bending stress σ = F h / Z:
- F = 892 N: 56.1 N·m; σ = **1.75 MPa**
- F = 3 × 892 = 2676 N (original's shock factor): 168 N·m; σ = **5.3 MPa**
Published modulus of rupture of white oak at 12 % moisture is about 15,200 psi = 105 MPa (Builderology summary of US Forest Products Laboratory data, accessed 2026-12-03), so the 3× case uses about 5 % of the short-term breaking strength, a margin of 20. Wet, decayed or knotted wood is weaker (not quantified here), and wear, not breaking, usually ends cogs. The cog check therefore passes with margin; the **weak point is the cog mortise and peg, not the cog**, and that is untested.

### 9.2 Millstone
- **Speed.** rpm = 140 / D(m): 0.6 m, 233 rpm; 0.9 m, 156 rpm; 1.0 m, 140 rpm; 1.2 m, 117 rpm; rim speed 7.33 m/s in each case.
- **Weight.** m = ρ π (D/2)² t. Granite density is commonly given as about 2600 to 2750 kg/m³ (two stone-supplier pages, accessed 2026-12-03; use 2700). 0.9 m × 0.15 m: 258 kg solid; **253 kg** with a 0.12 m eye. Original says about 260 kg. Plan the hoist for 300 kg including the rynd and lead.
- **Burst margin (a textbook elastic check; formula not confirmed against a source in this run).** For a thin uniform annular disc rotating at angular speed ω (outer radius b, bore radius a), the hoop stress at the bore is σ = ρ ω² (3 + ν)/8 × [2 b² + a² (2 − 2ν)/(3 + ν)]. With ν = 0.25, a = 0.06 m, b = 0.45 m, ρ = 2700 kg/m³: at 7.33 m/s rim speed, σ = **0.12 MPa**. Granite tensile strength is about 4.8 MPa (700 psi, Engineering ToolBox, accessed 2026-12-03; sound rock; field stones vary). Stress scales with speed squared, so a sound stone would reach 4.8 MPa at 7.33 × √(4.8/0.118) = **47 m/s** (about 990 rpm), 6.4 times the design rim speed. **But a stone with a hidden crack may carry perhaps a tenth of that**: taking 0.5 MPa as an illustrative flawed value (assumed, not measured), the burst rim speed falls to 15 m/s, **only 2.1 times the design speed**. A wheel running free (no grain, gate wide open) can exceed its loaded speed by a large factor; the stone speed rises in the same proportion. Therefore: ring-test the stone (Section 11), fit the brake and gate (original §6.4), keep a feed alarm, and keep people out of the line of the stone's edge when it is running.
- **Output** = P_stone / specific energy. The original uses 50 to 100 Wh/kg. A modern whole roller-mill plant reports 65 to 74 kWh per tonne, i.e. 65 to 74 Wh/kg, at 60 to 500 t/day (flourmillingpro.com pages, commercial source, accessed 2026-12-03). That is the same order as the original band but it is not a stone-mill measurement, so keep the original's band as unverified: P_stone / (50 to 100 Wh/kg).

**Table 2. Flour output by power at the stone** (script section 5; specific energy 50 to 100 Wh/kg, unverified for stones)

| Power at the stone (W) | kg/h at 100 Wh/kg | kg/h at 50 Wh/kg |
|---|---|---|
| 300 | 3.0 | 6.0 |
| 500 | 5.0 | 10.0 |
| 650 | 6.5 | 13.0 |
| 800 | 8.0 | 16.0 |
| 1500 | 15.0 | 30.0 |

Feeding 40 people at 0.5 kg per person-day needs 20 kg; at 10 kg/h that is 2.0 hours of milling. Grind in batches (original §10.3).

## 10. Inspection and tests (before and after build)
1. **Dry-run:** assemble all gears on trestles, turn by hand, chalk-check contact, count the stone revolutions per wheel revolution; it must equal 16.76 within 1 %.
2. **Ring test of the stone:** suspend it from a rope, tap with a wooden mallet at several points; a clear ring means sound, a dull note means a crack. Keep a record. Reject any stone that thuds.
3. **Speed:** count wheel turns in 60 pendulum swings; compute rpm; compare with 8.8 rpm and with the stone speed target 7.33 m/s rim.
4. **Output:** weigh flour per hour at steady feed; compute Wh/kg = measured shaft W / kg/h; **this is the measurement that replaces the unverified 50 to 100 Wh/kg band.** Log it in the verification register as a field measurement.
5. **Power check:** with a prony brake or a measured weight on a lever arm, torque × rpm; compare with 765 W (design). Do not run the brake test without a second person at the gate.

## 11. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Wheel turns faster than 1.2 m/s rim, buckets spill early | Gate too open, load too small | Close gate; add load; fit a brake |
| Wheel stalls, water runs over the sides | Overloaded stone, gap too tight, ice in buckets | Open the gap (tentering); clear ice; consider fewer cog teeth in contact |
| Flour hot and burnt smell | Stone too fast or gap too tight | Slow the stone, widen the gap, dress furrows |
| A cog cracks or loosens | Shock, swollen wood, mortise too tight | Replace the cog; keep 5 mm clearance; reseat pegs |
| Gears squeal or grind | Centre distance wrong, not parallel | Re-chalk and adjust |
| Buckets half empty by the three-o'clock position | Too fast, too shallow, jet too far from wheel | Slow rim speed; deepen buckets; move the launder to within 0.05 m of the wheel |
| Water leaves the slot in a thin sheet, then jams | Slot only 32 mm high; twigs | Bar rack; clean it daily; adjustable board |
| Stone rings dull or wobbles | Crack or unbalanced runner | Stop and replace; do not run |

## 12. Maintenance
Replace cogs one at a time as worn (keep one-third spare, original §6.3). Check pegs and mortises monthly. Re-true the stone faces every one to two weeks of use (original §7.1). Re-measure rpm each season. Grease with a long-handled applicator only, never by hand (original §6.5). Sweep flour dust daily (dust fire and explosion hazard in a closed mill; keep open flame and sparks away and ventilate the mill).

## 13. Resource use
Timber: a 2.6 m wheel of 0.9 m width consumes on the order of a cubic metre of dry timber in all parts (rough estimate, unverified; compute your own from drawings). Gear cogs, 65 + 33 teeth plus spares: about 130 cogs. Water: the wheel uses the full 40 L/s, so the creek's flow below the weir falls to zero if Q is the whole flow; keep a bypass (Chapter 1A, Section 14).

## 14. Environmental limits
Wheel and launder freeze at hard frost; heat or drain the launder when the plan is to run in winter, or mill in batches (original §10.3). Wood swells in wet weather and shrinks in dry: keep 5 mm clearance and re-chalk each season. Do not run at flood tailwater: tailwater above the lowest bucket makes a wheel sluggish (original §4.2).

## 15. Risks and required specialist review
Entanglement in gears and belts; crush from a stone being lifted (300 kg); stone burst (Section 9.2); drowning at the launder and tailrace; flour dust fire. State precautions: fence every gear, tie the gate shut for repair, lift the stone only with a rated tackle and a second person, stay out of the line of the stone's edge. **Needs specialist review before building:** shaft and bearing sizing for any wheel above 1 kW, stone burst assessment for a stone of unknown origin, and the dam and flood design of Chapter 1A.

## 16. Drawings
development/illustrations/A05/A05-F02-overshot-wheel-and-gear-train.svg: monochrome side view of the wheel, jet slot and the two gear stages, labelled with the dimensions above (not to scale).

## 17. Cautions
Never stand under or inside a wheel that is not locked. Do not work on gears with the gate open. Do not run a stone that has not been ring-tested. Do not oil by hand while moving.

## 18. Cross-references
Chapter 1A (A05 survey, spillway). Original Vol05 Ch1 §4.2 to 4.4 (construction, breast and undershot, horizontal wheel), §5 (shafts, bearings), §7.3 to 7.5 (dressing, output, hazards), §10 (seasonal), §12 (safety). Vol 4 Ch 2 (mill bill). Vol 9 Ch 2 Part 9 (metal gears) and Vol 9 Ch 5 §9.2 (larger stones). A04 (measurement). A06 (water continuity).

## 19. Remaining for this volume
Bucket section drawing and k measured from it; shaft sizing and bearing loads worked out; breast and undershot wheel sizing; the horizontal wheel; the rest of Ch1 (windmills, pumps, ram, Archimedes screw); Ch2 to Ch6.

## 20. Sources and verification status
- Original Vol05 Ch1 (archive, unchanged): all worked examples re-derived in review/calc/A05_wheel_gear_calc.py; they reproduce within rounding. Found: the 6 Q / (v d) width rule is equal to a bucket fill of 28 % with k = 0.6; the 140/D stone rule is a constant rim speed of 7.33 m/s.
- White oak modulus of rupture 15,200 psi at 12 % moisture: https://builderology.com/wood-species/white-oak/ (secondary, accessed 2026-12-03). Wood Database lists white oak at 755 kg/m³ at 12 % moisture, https://www.wood-database.com/white-oak/ (accessed 2026-12-03).
- Granite density 2600 to 2750 kg/m³: marmorisgranite.com and adhikarigranites.com (supplier pages, accessed 2026-12-03). Granite tension strength 700 psi (4.8 MPa): https://www.engineeringtoolbox.com/compression-tension-strength-d_1352.html (accessed 2026-12-03). Neither is a primary standard.
- Roller mill 65 to 74 kWh/t: https://flourmillingpro.com/knowledge/flour-mill-power-consumption/ (commercial site, accessed 2026-12-03).
- Rotating annular disc hoop stress formula: textbook form, unconfirmed against a source this run (checked only for the limit a → 0, where it gives (3+ν)/4 ρ ω² b², the usual small-hole result). Search for a source found general disc-stress references but I did not read them.
- UNVERIFIED: bucket shape factor k = 0.6 and spacing, 20 to 30 % jet entry allowance, wheel efficiency 0.65, 50 to 100 Wh/kg for stones, 0.5 MPa flawed-stone strength (illustrative), timber quantity, any real wheel's behaviour.
- Verification level: calculation run by author only; no independent re-run, no physical test, no specialist review, no print proof.
