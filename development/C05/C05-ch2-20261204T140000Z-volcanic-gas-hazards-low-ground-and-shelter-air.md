# C05 Ch2 — Volcanic gas: carbon dioxide pooling, sulfur gases, and how to keep a body and a room out of them

Additive draft, UTC 2026-12-04. Volume C05 (Major volcanic eruptions). Status: DRAFT. Arithmetic by script (review/calc/C05_gas_calc.py, output C05_gas_calc.out.txt). Sources read 2026-12-04 (section 20). No field test, no health or industrial-hygiene review. Not for use as the only protection where gas is known to be present.
Cross-references: C05 Ch1 (ashfall; indoor air and sealed-room logic, section 11); A01 shelter and cold-refuge chapters (carbon monoxide caution); A09 Ch1 mine ventilation and air testing (development/A09/) for ventilation arithmetic and gas-testing habits; A07 Ch1A for volume, time and mass; C11 (industrial contamination, not yet developed) for gas from other sources.
Scope: gas that comes out of the ground, a lake or a vent, and its interaction with a household. NOT covered: gas from a volcano's plume at distance in detail, eruption forecasting, pyroclastic flows, lahars (later C05 chapters). Where a flow, a lahar or a fresh vent threatens, leaving comes first.

## 1. Purpose
Gas kills quietly. Carbon dioxide (CO2) has no smell, colour or taste, and fills pits, cellars, tents, snow hollows and low rooms. Sulfur dioxide (SO2) and hydrogen sulfide (H2S) are irritant or toxic and are the usual "rotten egg / burnt match" signs. This chapter lets a reader with a tape, a clock and a few improvised aids (a) know which places to avoid, (b) estimate how fast a space fills and how much ventilation holds it safe, (c) recognise symptoms and act, and (d) set up a shelter room with fresh air.

## 2. Principles
1. **CO2 is denser than air.** Molar mass 44.01 g/mol against 28.96 for air gives a relative density of 1.52 (script G1; ideal gas, 15 °C). USGS: CO2 "is heavier than air" and "can collect at high concentrations in the lower parts of depressions and enclosures" [S1].
2. **A mixture is only slightly heavier.** Pure CO2 is 52 % denser than air, but air holding 10 % CO2 is only 5.2 % denser and 4 % only 2.1 % denser (G3). Pooling therefore needs still air; wind, a draught or a walking person mixes it. The danger is real in sheltered hollows, rooms with closed doors, and under snow, not on open windy ground.
3. **The harm depends on the concentration and the time.** NIOSH IDLH ("immediately dangerous to life or health") values: CO2 40 000 ppm = 4 %; SO2 100 ppm; H2S 100 ppm [S2, S3, S4]. NIOSH quotes for CO2: about 30 000 ppm only slightly affected submarine crews with normal oxygen; 50 000 ppm for 30 minutes produced intoxication; 70 000–100 000 ppm for a few minutes produced unconsciousness [S2]. USGS: more than 30 % CO2 "can very quickly cause unconsciousness and death" [S1]. These apply to healthy working adults; children, the old, the ill and the pregnant may suffer at lower values (ASSUMED, not sourced here).
4. **Height above ground matters.** USGS says it is safe to walk in a CO2 seepage area in summer "as long as their heads stay above ground level", but lying on the ground or digging pits can expose people to high CO2 [S5]. In winter toxic levels can develop in tree wells, around buildings and immediately below the snow surface [S5].
5. **Smell is not a measure.** H2S can numb the sense of smell (stated here from general industrial-hygiene knowledge; NOT checked this run, mark UNVERIFIED). Treat "no smell" as no information. CO2 has no smell at all.
6. **Soil gas can be extremely rich.** In Mammoth Mountain tree-kill areas, soil gas is 20–90 % CO2 against under 1 % elsewhere [S5]. A pit dug into such ground is a gas trap.
7. **Do not trust a flame.** A candle or lamp going out is a traditional sign of low oxygen or high CO2 (A09 Ch1 discusses air testing). It was not verified here for these gases; a flame can still burn at concentrations dangerous to people (the threshold is not established in this chapter). Use it only as a warning, never as clearance.

## 3. Prerequisites
Arithmetic with fractions and percentages; A07 Ch1A (volumes, time); A09 Ch1 for ventilation concepts; C05 Ch1 section 11 (sealed room and CO risk).

## 4. Materials and inputs
| Item | Value | Basis |
|---|---|---|
| Molar masses g/mol: air / CO2 / SO2 / H2S | 28.96 / 44.01 / 64.07 / 34.08 | standard values |
| Density at 15 °C, 101.325 kPa, kg/m³: air / CO2 / SO2 / H2S | 1.225 / 1.861 / 2.710 / 1.441 | ideal gas, script G1 |
| Relative to air | 1 / 1.52 / 2.21 / 1.18 | G1 |
| IDLH ppm: CO2 / SO2 / H2S | 40 000 / 100 / 100 | NIOSH pages [S2–S4] |
| 1 % | 10 000 ppm | definition |
| ppm to mg/m³ (25 °C) | ppm × M ÷ 24.45; SO2 100 ppm = 262 mg/m³, H2S 100 ppm = 139 mg/m³ | G7 |
Physical materials: tape measure, clock or watch, plastic sheet, rope, stakes, cloth, water, bucket, fans or bellows-type air movers (A09 Ch1 has hand and fire-draught options).

## 5. Condition tiers
- **Standard**: warning from authorities or observation. Learn the local gas-prone ground (valley floors, craters, lake basins, cellars, snow hollows); mark and avoid; sleep above ground level; keep doors of shelter rooms leaking slightly at the TOP and bottom (section 9); keep two exits.
- **Resource-constrained**: no gas meter. Use rules of place (section 8), animal and symptom watch (section 10), a second person watching at the entrance, and ventilation by arithmetic (section 9).
- **Emergency**: a person has collapsed in a low space. Do not enter without a rope and a plan; section 10.
- **Last resort**: a household must remain in a gassed hollow overnight. Move up and onto the windward side; if impossible, raise sleeping platforms above the floor and keep all doors and covered vents open top and bottom, accepting unquantified risk. Do not seal the room against gas coming from below unless you also supply air from above.
Residual risks: unseen concentration changes with weather, gas pulses, rescuers becoming victims, sulfur-gas irritation of lungs, acid rain on roofs and water (not covered here).

## 6. Tools and how to make them
- **Height marker**: a stick or rope marked at 0.3 m, 0.6 m, 1.2 m and 1.7 m. Use it to say "how high above ground am I sleeping".
- **Ventilation estimate sheet**: section 9 table copied on paper.
- **Rescue line**: rope at least 15 m, bowline (A01/A06 knot notes) around the chest of the entrant; a second person holds the rope outside and never enters.
- **Simple air mover**: a hinged flap or a hand bellows, or a fire chimney (stack effect, A09 Ch1) vented away from living space. Not performance-verified here.
- **Canary-type warning**: do not rely on animals; they are a sign only after harm begins (ASSUMED caution, no source).
No procedure here requires a manufactured gas meter; where one is available, use it, and calibrate it per its maker's instructions.

## 7. Substitutions
Plastic sheet may be tarpaulin, hides or thick cloth; fans may be bellows (A05/A09), a hand-turned flap or a stack; rope may be bark cord (A01 cordage). No substitute exists here for a certified respirator for acid or sulfur gases; a damp cloth is NOT verified to protect against SO2 or H2S (some irritant gas dissolves in water; the effect has not been checked here, treat as UNVERIFIED and not as protection against toxic gas).

## 8. Where gas pools: rules of place
1. Lowest ground in a sheltered hollow, crater floor, stream gully and lake basin near known vents.
2. Cellars, wells, pits, trenches, cisterns and closed rooms below the ground-level of a neighbouring hollow.
3. Tents and cabins on gassy ground; snow caves and tree wells in winter (USGS Mammoth guidance [S5]).
4. Lowest layer in calm, cold nights; gas disperses in wind and with daytime mixing (general principle, no source read).
5. Vegetation that is dead in a patch, dead small animals or birds, or a dead patch in grass beside a vent are signs; USGS describes tree kill as the visible sign at Mammoth [S1, S5].
6. A slight rotten-egg or burnt-match smell: leave upwind and up, and do not wait to see if it fades.
Action: stay above 1.7 m of ground height in a suspect hollow only if the layer is thin; otherwise leave the hollow, do not dig, do not sit or lie on the ground, and do not enter pits.

## 9. Method: filling time, ventilation and shelter arithmetic
### 9.1 Formulas
Time to fill a closed space of volume V (m³) to CO2 fraction C from steady inflow q (m³/h), assuming perfect mixing and no leakage: **t = C V / q** (hours).
Steady concentration with ventilation Qv (m³/h) fresh air: **C = q / (q + Qv)**, so **Qv = q (1/C − 1)**; air changes per hour = Qv / V.
Pooling depth: **depth = gas volume / floor area** (for a still layer).

### 9.2 Table (script G4–G6)
Time to reach 4 % and 10 % CO2 in a sealed space:
| V m³ | q m³/h | to 4 % | to 10 % |
|---|---|---|---|
| 10 | 0.5 | 0.8 h | 2.0 h |
| 30 | 0.5 | 2.4 h | 6.0 h |
| 30 | 2 | 0.6 h | 1.5 h |
| 60 | 5 | 0.48 h | 1.2 h |
Fresh air needed to hold a space at a chosen CO2 level:
| q m³/h | Qv for 4 % | Qv for 0.5 % (ASSUMED comfort target) | air changes/h in 30 m³ for 0.5 % |
|---|---|---|---|
| 0.5 | 12 | 99.5 | 3.3 |
| 2 | 48 | 398 | 13.3 |
| 5 | 120 | 995 | 33.2 |
The 0.5 % comfort target (5000 ppm) is an assumption in this chapter; it was not checked against a current occupational limit this run.

### 9.3 Worked examples
1. Cellar 30 m³ with CO2 seeping in at 0.5 m³/h and doors shut: t = 0.04 × 30 / 0.5 = 2.4 h to 4 % (the IDLH), a household sleeping in it can be endangered inside one night. Holding it at 4 % needs Qv = 0.5 × (1/0.04 − 1) = 12 m³/h, roughly 0.4 air changes per hour.
2. Pit 3 m × 3 m (9 m²), depth 1.2 m, still air, gas inflow 1 m³/h: 0.6 m of gas fills 5.4 m³ in 5.4 h; a child's head at 0.6 m from the bottom is at the top of the layer (G8). A standing adult in the pit with head 1.7 m up is safe only if the pit is shallower than that and the layer is not mixed; a person who kneels or falls is in it.
3. Concentration unit check: 40 000 ppm ÷ 10 000 = 4 %.

### 9.4 Shelter-room rules (ASSUMED, unverified)
1. Put sleeping places at least 1 m above floor level where CO2 seeps; keep an opening near the floor and one high on a different wall so air can move; do not seal the lowest opening where gas from the ground enters the building.
2. If the hazard is SO2 or H2S drifting in as a plume (not seeping from the ground), the Ch1 approach of closing openings and wetting seals reduces entry but not to zero; treat it as a time-limited measure and leave when the plume passes. The effectiveness of this has not been measured here.
3. Never burn fuel indoors in a closed room (CO), as A01 and Ch1.

## 10. Recognition and rescue
Symptoms (general, ASSUMED beyond the NIOSH effect numbers): headache, quickened breathing, dizziness, confusion, collapse, for CO2; burning eyes, cough and chest tightness for SO2; eye and throat irritation, then collapse at high concentration for H2S. A person collapsing in a low space is a gas event until proven otherwise.
Rescue rules, in order: (1) shout and call others; do not run in; (2) if you can drag them out with a rope or hook from outside without entering, do so; (3) if you must enter, only with a second person holding a rope and a plan to exit in under 30 seconds, holding your breath (this is a last-resort rescue risk and is not safe; no source here); (4) move the person upwind and uphill; (5) if breathing stops, rescue breaths per A03 first-aid chapter (if present); (6) keep them still and warm, watch 24 h.
Do not enter a pit, well or cellar because a person or animal is lying in it.
Specialist review needed: occupational hygienist, physician, mine-rescue practitioner.

## 11. Failure modes and troubleshooting
| Problem | Cause | Action |
|---|---|---|
| Headache and dozing in a cellar room | CO2 build-up or CO from a stove | open high and low openings, move out and up, stop fires |
| Dead birds near a hollow | gas pooling | do not approach; mark; avoid |
| Smell, then none | olfactory fatigue (UNVERIFIED for H2S) | do not assume it cleared |
| Candle goes out at floor level | low O2 / high CO2 | leave; a lit flame is not clearance |
| Wind calms at night | layer deepens | sleep high, upwind |
| Rescuer collapses | entered without rope | rescue line rule |

## 12. Maintenance
Re-check ventilation openings daily; walk the marked gas-prone areas in daylight; keep the rescue rope dry and tested; recheck after earthquakes, rain or snowfall (snow can cap vents and trap gas, USGS Mammoth [S5]).

## 13. Resource use
Ventilation by hand or stack needs labour or fuel; the 0.5 % table values imply 100–1000 m³/h for 0.5–5 m³/h seepage, which a human cannot supply by flapping (a 30 m³ room at 3.3 air changes per hour requires 99.5 m³/h). Plan to avoid the hollow rather than to ventilate it.

## 14. Environmental limits
Cold lifts the layer's stability (calm nights); wind removes it. Rain and snow can cap or dissolve gas. Elevation affects air density slightly; the script uses sea-level pressure only. Altitude changes were not computed.

## 15. Risks and specialist review
Fatal if misjudged. Required: occupational hygiene, medical, volcanology review; field testing of any gas indication method; calibration against a real meter; none done. Do not present Section 9.4 rules as validated.

## 16. Cross-reference notes and conflicts
- A09 Ch1 flame and animal tests should be read alongside section 7 of this chapter.
- C05 Ch1 section 11 recommends sealing a room against ash; section 9.4 above says that sealing is wrong against floor-level CO2 seepage. The two conflict by hazard; choose per hazard and say so in the household plan.
- IDLH values are emergency-escape criteria, not safe long-term limits; no long-term limit was read this run.

## 17. Drawings
Planned, not drawn: gas-pooling hollow section with height marker; room section with high and low openings; rescue-line plan. No illustration was added this run.

## 18. Plan for the rest of C05
Proposed chapters (unchanged from Ch1 section 19, with gas now drafted): warning and evacuation; hazard zones (flows, lahars, ballistic); ash and agriculture; engines and filters; remobilised ash and health; ash in sewage; climate effects (C07); food stocks; community clean-up; compound events.

## 19. Sources and verification status
- [S1] USGS, Invisible CO2 Gas Killing Trees at Mammoth Mountain, https://pubs.usgs.gov/dds/dds-81/Intro/facts-sheet/GasKillingTrees.html — read 2026-12-04.
- [S2] NIOSH IDLH, Carbon dioxide, https://www.cdc.gov/niosh/idlh/124389.html — read 2026-12-04 (via page fetch summary).
- [S3] NIOSH IDLH, Sulfur dioxide, https://www.cdc.gov/niosh/idlh/7446095.html — read 2026-12-04 (fetch summary).
- [S4] NIOSH IDLH, Hydrogen sulfide, https://www.cdc.gov/niosh/idlh/7783064.html — read 2026-12-04 (fetch summary).
- [S5] USGS, Hazards Summary for Mammoth Mountain, https://www.usgs.gov/volcanoes/mammoth-mountain/science/hazards-summary-mammoth-mountain — read 2026-12-04 (fetch summary).
Pages were read through a summarising fetch tool, not as raw text; quoted wording is as returned.
Verification: relative densities, mixture densities, fill times, ventilation requirements and unit conversions recomputed by script; hand checks: 44.01/28.96 = 1.520; 0.04 × 30 / 0.5 = 2.4; 0.5 × 24 = 12; 5.4 / 1 = 5.4.
Unverified: all shelter rules, rescue timing, olfactory fatigue, flame behaviour, 0.5 % target, symptoms beyond NIOSH numbers, dispersion behaviour, no field test or meter calibration, no specialist review, no independent calc re-run.
