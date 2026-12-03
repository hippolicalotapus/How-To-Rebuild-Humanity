# A09 Chapter 1A — Mine and underground-work ventilation: how much air, how to move it, how to test it

Status: DRAFT. Develops Vol09 Ch1 Part 8 (sections 8.1–8.5; original text preserved unchanged in the archive). Arithmetic run by script (review/calc/a09_mine_ventilation_calc.py). No field test, no mine-ventilation or mine-rescue specialist review. Not publication-approved. Anything marked ASSUMED or UNVERIFIED must not be relied on for life safety until checked.

## 1. Purpose
To let a small community decide, on paper and with home-made instruments, (a) how much air a shallow working needs, (b) whether natural draught can supply it, (c) how to push air to a dead end, and (d) when it is safe to enter. Ventilation is the control that keeps people alive underground. This chapter is for shallow adits, test drifts, cellars, wells and old workings (Vol09 Ch1 Part 4: 10 m shaft limit). It does not cover deep, gassy or large coal mining, which needs trained mine-rescue and gas-detection expertise.

## 2. Principles
1. **Two jobs for air.** Breathing needs little air. Dilution of heat, dust, smoke, lamp fumes and gas needs much more. Size for dilution.
2. **Square law.** Friction pressure rises with the square of airflow: **p = R × Q²** (p in Pa, Q in m³/s, R = resistance in N·s²/m⁸). Doubling airflow needs four times the pressure.
3. **Atkinson resistance.** **R = k × L × Per / A³**, with k the Atkinson friction factor (kg/m³, quoted at air density 1.2 kg/m³), L length (m), Per perimeter (m), A cross-section (m²). Halving the opening's area multiplies R by eight. Pressure form: p = k·L·(Per/A)·v².
4. **Natural ventilation pressure (NVP).** Cold air is denser. Two openings at different heights joined by a passage give **NVP = g × H × (ρ_cold column − ρ_warm column)**, H = height difference (m). Density from the ideal-gas law **ρ = p / (287.05 × T)** with T in kelvin (dry air; humidity ignored, a small error).
5. **Reversal.** When outside air equals rock temperature NVP is zero; summer and winter flows run in opposite directions, with a dead period between (Table 2).
6. **Dilution of a dead end.** If fresh air Q enters a volume V and mixes perfectly, concentration falls as **t = (V/Q) × ln(C₀/C)**. Real mixing is worse; multiply by 3 (ASSUMED margin).
7. **Gas facts that decide the method.** Methane is lighter than air and is explosive; any flame or spark in coal workings is forbidden. Carbon monoxide and hydrogen sulphide are not detected by flame tests or smell.

## 3. Prerequisites
Vol09 Ch1 Part 0 (rules that keep miners alive), Part 4 (shallow mining, collapse and rescue), Part 5.3 (coal "damps"). Measurement skills: A04 field measurement tools (development/core/A04-stage05-*); A05 Ch1A for timing methods used for water (adapted in Section 7E). Nobody works underground alone, ever.

## 4. Materials
Water-filled clear hose (about 6–10 mm bore) and a board for the U-tube manometer; measuring cord (10 m, knotted at 1 m); watch or a pendulum (0.994 m length swings one way in about 1 s); a light tracer (a pinch of chalk dust, a feather or a strip of tissue; never flour or coal dust, which can explode, and no dust puffs in coal or possible-methane workings); canvas, boards, clay for brattice; wooden or sewn-canvas duct; bellows; rope; marker stakes; lamp on a 3 m pole (for non-coal workings only, see Section 7G).

## 5. Tools and how to make them
- **Water U-tube manometer (pressure gauge).** Bend the clear hose into a U on a board, fill about half with water, mark a millimetre scale (a ruler or 1 mm marks scratched alongside). **Pressure p = 9.81 Pa × (difference in level, mm).** Ordinary natural-draught pressures (0.5 to 20 Pa) are only 0.05 to 2 mm of water, too small to read on a vertical U. Use a slanted tube: lay the tube at a slope of 1 in 10 so 1 mm of vertical difference becomes 10 mm along the tube (stated geometry; calibrate by tilting the measured length). Use it to test bellows, not to measure draught.
- **Air-velocity tracer.** Release a puff of chalk dust or a feather and time it over a marked 10 m. No manufactured anemometer is needed.
- **Brattice and duct.** Canvas or boards over a light frame, joints sealed with clay or tallow. Round duct is stiffer and leaks less than square.
- **Hand bellows.** Wooden boards, leather or canvas flap, one-way valves of leather. The needed volume rate in Table 4 is the design target; pressure capability is UNVERIFIED and must be measured with the manometer before relying on it.

## 6. Substitutions
No hose: a transparent bottle with a drinking-straw "U" gives rough pressure only. No watch: pendulum timing. No dust: a fine thread or candle is NOT permitted in coal or any possible-gas working. If bellows are unavailable and gas is possible, do not enter a dead end at all.

## 7. Procedure (standard conditions)
**A. Decide the airflow needed.** Airflow target = people × 4.5 m³/min (original manuscript range 3–6 m³/min per person, 0.05–0.1 m³/s; the number is a historical working minimum and is UNVERIFIED against modern regulation). Increase for methane, dust, heat or lamps. Breathing alone needs only about 0.1–0.35 m³/min (script §1, ASSUMED respiration values), so the rule is a dilution rule.
**B. Check the openings.** Mark two openings with a height difference H of at least 10 m where possible (adit plus upcast shaft). Measure A, Per and L of the passage; record shaft dimensions.
**C. Estimate resistance and natural draught.** Use Section 9 formulas and Tables 1–3. Treat result as an upper bound: air entering a drift warms toward rock temperature, which reduces NVP below the idealised figure (UNVERIFIED).
**D. If natural draught is weak or reverses, add force.** Duct and bellows (Table 4), or brattice with one entry and one return side (original Part 8.2, item 2). Do not use a furnace shaft where methane is possible.
**E. Measure the flow actually achieved.** Time the tracer over 10 m at five positions across the section, average the five velocities, multiply by area. (The 0.8 surface-to-mean factor used for streams in A05 is NOT assumed here; traverse instead.)
**F. Purge before entry.** Use Table 5 times, then test from outside (G).
**G. Test from the portal.** Tied on, watcher at the top, test at roof and floor level on a pole. In any coal working or possible-methane working use no flame at all; ventilate longer and treat low-oxygen readings as a stop signal. Where no gas detector exists, the correct answer to "is it safe?" is "ventilate longer and do not enter".

## 8. Four operating conditions
- **Standard:** two openings 10 m or more apart in height, measured resistance, measured flow, purge times, watcher and rope.
- **Resource-constrained:** one adit plus duct and bellows, tracer-timed flow, purge time tripled; shift length shortened.
- **Emergency (rescue or removal of trapped person only):** ventilate with all available means for as long as the situation allows; no entry unroped; accept that unmeasured air means treating the space as unsafe. Second-victim risk dominates.
- **Last resort:** if no ventilation can be provided, do not enter. Pull material out with hooks and ropes from outside and abandon the working.

## 9. Formulas, worked examples and tables (script §§1–5)
**Example site** (ASSUMED): elevation 1000 m, so p = 89.87 kPa (standard atmosphere formula p = 101325 × (1 − 2.25577×10⁻⁵ h)^5.25588); passage 1.5 m × 1.8 m (A = 2.70 m², Per = 6.6 m), L = 200 m; shaft 1 m × 1 m (A = 1.0, Per = 4.0), H = 15 m; rock temperature 8 °C.

**Table 1: Atkinson friction factors k (kg/m³ at 1.2 kg/m³), from the Wallace/mine-survey paper quoted at core.ac.uk/download/229034586.pdf (paper title not captured; retrieved 2026-12-03).**
| Airway | k |
|---|---|
| Metal mine level drift | 0.00879 |
| Coal/soft rock intake drift | 0.00753 |
| Coal/soft rock return drift | 0.00872 |
| Cribbed (timber-supported) drift | 0.06781 |
Design suggestion in the paper: about 0.010 for metal-mine level drifts. These are modern mechanised-mine averages; our hand-cut, irregular, timbered drift can be rougher. Use the cribbed value for any heavily timbered passage.

**Worked resistance.** Rock-type passage: R = 0.0088 × (ρ/1.2) × 200 × 6.6 / 2.70³. The density correction ρ/1.2 = 1.03/1.2 (script) gives R drift = 0.548; shaft R = 0.490; total 1.038 N·s²/m⁸. Cribbed: drift R = 4.220, total 4.710.

**Table 2: Natural draught for the example site (script §2; ASSUMED rock 8 °C; idealised upper bound).**
| Outside temp | NVP, Pa | Flow, rock passage | Flow, cribbed passage |
|---|---|---|---|
| −20 °C | 18.13 | 250.8 m³/min | 117.7 m³/min |
| −5 °C | 7.94 | 166.0 | 77.9 |
| +8 °C | 0.00 | 0 (stagnant) | 0 |
| +25 °C | −9.34 (reverses) | 180.0 (reversed) | 84.5 (reversed) |
At 4.5 m³/min per person, the cribbed passage supports about 26 people at −20 °C and about 17 at −5 °C; at +8 °C nobody, because there is no draught. Example: Q = √(7.94/4.710) = 1.30 m³/s = 77.9 m³/min. Lesson: in spring and autumn the natural draught fails exactly when people are most likely to work, so a mechanical or brattice backup is required.

**Table 3: oxygen/CO₂ dilution check (script §1; ASSUMED O₂ use 0.5 L/min rest, 2.0 L/min hard work, RQ 0.85, target extra CO₂ ≤ 0.5%).** Rest: 0.09 m³/min per person; hard work: 0.34 m³/min. Both are far below 4.5, confirming that the 3–6 m³/min figure is set by heat, dust and fumes, not by breathing.

**Table 4: duct (script §3; ASSUMED friction factor f = 0.02).** Q = 0.05 m³/s (3 m³/min) through a 0.30 m duct 30 m long: v = 0.71 m/s, pressure drop 0.553 Pa (0.056 mm water). Friction is small; leakage dominates. Bellows output needed: 0% leakage 3.0 m³/min; 30% leakage 4.3; 50% leakage 6.0 m³/min. Formula: Δp = f × (L/D) × ρ × v² / 2. Dead-end rule from the original: a heading more than about 10–15 m past the last cross-connection needs forced air or brattice.

**Table 5: purge time of an 81 m³ dead end (1.5 × 1.8 × 30 m) at 0.05 m³/s (script §4, well-mixed, optimistic).**
| Gas | Start → end | t (min) | With ×3 margin |
|---|---|---|---|
| Methane | 5% → 0.5% | 62 | 187 |
| Methane | 1% → 0.5% | 19 | 56 |
| Any contaminant | 10% → 1% | 62 | 187 |
Check: t = (81/0.05) × ln 10 = 1620 × 2.3026 = 3730 s = 62 min. The 0.5% target is 10% of methane's lower flammable limit of 5% (the 10% LFL threshold is OSHA's, verified below; the 5% value is from the original manuscript and was not re-fetched this run).

**Table 6: tracer timing for flow (script §5).** 10 m in 20 s: v = 0.50 m/s, Q = 1.35 m³/s (81 m³/min) in 2.70 m². 10 m in 60 s: 0.17 m/s, 27 m³/min.

## 10. Inspection and tests
Before each shift: tracer flow at the entry, direction check (feather at both portals), manometer at the bellows, brattice and duct inspection, rope and watcher. Weekly: re-measure A, Per and L (timbers and fall-ins change them). Each season: re-do Table 2 with the new outside temperature; write down the direction reversal date.

## 11. Failure modes
Draught reverses and pushes foul air into the intake; brattice tears; duct kinks or collapses; leaks multiply bellows load; roof fall blocks the airway (area drop raises R by (A₁/A₂)³); the watcher leaves; cold causes ice in portal and shaft; tracer dust used in a gassy place.

## 12. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Flame dims | Low oxygen | Retreat; ventilate; no entry deeper |
| Headache, drowsiness | CO or low O₂ | Withdraw to fresh air; rest; do not return that day |
| No movement of feather | Equal temperatures or blocked airway | Bellows and duct; look for a fall |
| Draught reverses | Season changed | Change duct end, relocate fires |

## 13. Maintenance
Reseal brattice and duct joints monthly; replace bellows valves; keep a log of measured Q and temperatures.

## 14. Resource use
Timber for brattice and duct; canvas; labour of one bellows operator per 4.3 m³/min (sustainable pace UNVERIFIED); clay.

## 15. Environmental limits
Alberta winters freeze portals and manometers (add salt or use an antifreeze that is not toxic: UNVERIFIED mixture, test in advance). Spring melt floods low openings. Altitude changes density: density at 1000 m is 89.87 kPa / 101.325 = 0.887 of sea-level pressure.

## 16. Risks
Suffocation, carbon-monoxide and hydrogen-sulphide poisoning, methane explosion, collapse, hypothermia, rescue casualties. Verified atmosphere definition (OSHA 29 CFR 1910.146, fetched 2026-12-03): oxygen below 19.5% or above 23.5%, and flammable gas above 10% of the LFL, define a hazardous atmosphere. The original manuscript's finer oxygen bands (16%, 12%, 6%) were not re-verified. Specialist review needed: gas detection, coal-mine rescue, hazard of radon in closed workings (original 8.5: levels UNMEASURED in central Alberta).

## 17. Cross-references
Vol09 Ch1 Parts 0, 4, 5.3, 8; Part 25.7 (brattice diagram); Vol07 Ch5 (field tests); A04 measurement tools; A05 Ch1A (stream timing); A06 (timber sizing for supports, Ch1A beam method). Original Part 22.3 (worked ventilation calculation) was not located in this run's extract and is UNRECONCILED with this chapter.

## 18. Sources and verification status
| Item | Source | Status |
|---|---|---|
| Hazardous atmosphere: O₂ <19.5% or >23.5%; flammable >10% LFL | OSHA 29 CFR 1910.146 (osha.gov/laws-regs/regulations/standardnumber/1910/1910.146), fetched 2026-12-03 | Verified (US regulation; used as a conservative benchmark, not as Canadian law) |
| Atkinson equation p = kL(Per/A)u², R = kL·Per/A³, k at 1.2 kg/m³ | core.ac.uk/download/229034586.pdf, fetched 2026-12-03 | Verified from one paper |
| k values in Table 1 | same | Verified from that paper; not cross-checked |
| NVP = gH(Δρ), ρ = p/RT | Physics derivation, computed by script | Derived; no field measurement |
| 3–6 m³/min per person; 10–15 m dead-end rule; methane 5–15% | Original Vol09 Part 8 | UNVERIFIED; Methane NIOSH page fetch failed this run (permission not granted) |
| Respiration, f = 0.02, ×3 purge margin, 4.5 m³/min | Assumptions | ASSUMED |
Verified by script: all numbers in Tables 2–6 and worked examples. Not independently re-run by a second person.

## 19. Illustrations
A09-F01 (development/illustrations/A09/): natural draught, adit plus upcast shaft, with U-tube manometer.

## 20. Open items
Second-person re-run of the script; source check of the original 22.3 worked example; NIOSH methane limits; Canadian provincial mine-safety regulation (Alberta OHS Code) air-quantity and gas limits; field measurement of NVP in a real adit; bellows pressure test; specialist review.
