# C13 Chapter 3: Reading a cascade: coincidence chains, shared reserves and restart order

Volume C13. Status: DRAFT, folded into the manuscript from `development/C13/C13-ch1-20261204T060000Z-reading-a-cascade-coincidence-chains-shared-reserves-restart-order.md` (original kept unedited) by task T4 on 2026-12-05. Nothing was removed from the draft's text. The notes below were added; the draft's own verification labels (SOURCE-READ, SCRIPT-CHECKED, UNVERIFIED, ASSUMED) are unchanged.

**Safety page, read first.** The draft's own risk statement, repeated here:

Carbon monoxide and fire from generators, stoves and improvised heating; fuel storage limits and local codes; medication continuity (needs clinician); electrical work (C03). A reliability engineer should review the beta-factor and coincidence formulas and a heating engineer the UA and wood figures. Historical statements are from secondary summaries and require primary-report reading.

**Cross-references by volume and chapter.** C03 ch 1 (grid autonomy); C07 ch 1 (heating, food reserve); C09 ch 3 (flood hazard); C11 ch 3 (contaminated water); C01 and C05 (shelter then exit); A01 ch 1-3; B11 (buildings and water); C13 ch 2 (immediate response), ch 4 (ruling table), ch 5 (shared reserves), ch 10 (restart order).

**Time ordering.** First hour: section 6 (quick chart). First day: sections 8 to 10 (chains, reserves, binding constraint). First week: section 11 (restart order).

**Calculation check.** `review/calc/C13_cascade_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly.

## Original draft header

Additive draft, UTC 2026-12-04. Volume C13 (Compound and cascading catastrophes). Status: DRAFT. Arithmetic checked by script (review/calc/C13_cascade_calc.py, output C13_cascade_calc.out.txt) and key values hand-checked. Historical figures were read from FERC and Wikipedia pages on 2026-12-04 (section 20). Every input marked ASSUMED is illustrative, not data: a reader must replace it with local numbers. No field test, specialist review or print proof.
Cross-references: C03 Ch1 (grid-loss autonomy, battery and generator budgets); C07 Ch1 (cooling, heating degree-days, food reserve); C09 Ch1 (flood hazard and barriers); C11 Ch1 (contaminated water); C01 Ch1 and C05 Ch1 (shelter-then-exit logic); A01 (water, sanitation, cold refuge); B11 Ch1 (buildings and water); A07 Ch1A (measurement by weighing).
Scope: the arithmetic of "two or more things at once". Not covered (section 19): specific hazard pairs in depth, community triage, long-run recovery. No hazard-creation, weapon or release methods are given.

## 1. Purpose
Single-hazard chapters (C01–C12) each assume the rest of the world still works. In a compound event it does not: a cold snap arrives during an outage, a flood cuts the road to the fuel store, a storm hits while the crew who could fix the grid cannot reach it. This chapter gives a household or small community five tools: (a) estimate how much more likely a coincidence is when events share a cause; (b) combine the reliability of chained and backed-up services, including the penalty for common cause; (c) compute how long a shared reserve lasts when two uses draw on it; (d) find the binding constraint among several reserves; (e) find which services must be restarted first when services depend on each other in a loop.

## 2. Principles
1. **A cascade is dependency plus delay.** One failure removes an input that something else needs; the second failure arrives after a lag during which action is still possible. Example: on 14 Aug 2003 the first 345 kV line tripped at 2:02 p.m.; the cascade began at 4:10:34 p.m., 2 h 8 min 34 s (7,714 s) later [S2]. The lag is the working window.
2. **Compound is not additive.** Cold raises heating demand at the very time supply is least able to meet it. Heat load is proportional to indoor minus outdoor temperature, so −30 °C needs 48/28 = 1.71 times the heat of −10 °C (section 9).
3. **Independence is the exception.** Winter storm 2021 in Texas is documented by FERC/NERC: freezing issues caused 44.2% and fuel issues 31.4% of unplanned generating-unit outages, derates and failures to start (75.6% combined); natural gas production declines were 43.3% freezing and 21.5% power loss at midstream, wellhead or gathering facilities [S1]. Power needed gas; gas production needed power; one cold event hit both. More than 4.5 million people lost power, some for up to four days [S1].
4. **A backup that shares a cause with the primary is half a backup.** Section 8.
5. **The shortest reserve rules.** A system lasts as long as its most limited input (section 10).
6. **Loops must be broken by hand.** If A needs B and B needs A, neither restarts without an outside "bootstrap" (hand power, stored fuel, manual labour) (section 11).
7. **Proportionality.** In emergency tiers accepting risk can be necessary; it is not validation (see tiers, section 5).

## 3. Prerequisites
Multiplication, division, exponent (e^x) from a table or calculator; C03 Ch1 for what a load list and battery bank are; C07 Ch1 for degree-days; a paper notebook for the inventory form (section 12). Weighing and volume measurement: A07 Ch1A.

## 4. Materials and reference values
- Heat loss of a building: UA in W per kelvin of indoor–outdoor difference. ASSUMED 250 W/K for a modest house; measure your own by section 9 method (fuel burned per degree-day).
- Wood delivered heat: ASSUMED 9 MJ per kg (about 15 MJ/kg dry wood at 60% stove efficiency; both UNVERIFIED here, check against C03/C07 values).
- 1 W for one day = 0.0864 MJ. 1 kW·h = 3.6 MJ.
- Event rates and durations: ASSUMED in examples; use local records (municipal outage logs, weather normals).
- Historical anchors: section 20.

## 5. Condition tiers
- **Standard**: services mostly working; do the inventory (section 12) and fix the binding constraint cheaply (extra stored water, fuel, second heat source, battery radio).
- **Resource-constrained**: no purchases; reallocate. Choose which use of a shared reserve to protect (section 9b) and drop the least critical (e.g. vehicle idling).
- **Emergency**: a loop is active (power–fuel–transport). Spend the bootstrap reserve on the earliest level of section 11, not on comfort. Consequence of inaction: every service downstream of the loop stays out.
- **Last resort**: reserves of the binding resource will run out before restoration (section 10 test fails). Stop condition and decision rule: compare days of cover with the credible restoration time; if cover is shorter, move people to where the resource exists (shelter, relatives, depot) while you still have the reserve to travel (section 9b vehicle reserve). Moving after the reserve is gone is the cascading-casualty path.

## 6. Quick chart (paste at the stove or fuse board)
1. Write today's days-of-cover for water, food, heat fuel, vehicle fuel, medication, radio power (form, section 12).
2. Smallest number is the binding constraint. Protect it first.
3. Is the outage tied to the weather (cold, flood, storm)? If yes, use the correlated odds, not the independent ones (section 7).
4. Keep a vehicle fuel reserve for the evacuation leg before spending the rest.
5. If the chain of help loops back on itself, begin with hand-power tasks (section 11).

## 7. Coincidence of two events
Let event types 1 and 2 have rates λ1, λ2 per year and typical durations d1, d2 in years. If independent and λd small, the expected rate of overlapping occurrences is
 rate ≈ λ1 · λ2 · (d1 + d2) per year
(an overlap happens when one starts while the other is in progress, or within either window). Probability of at least one overlap in n years ≈ 1 − e^(−n·rate).
**Worked example (ASSUMED inputs).** Outages: λ1 = 1/yr, d1 = 3 d. Severe cold spell: λ2 = 0.3/yr, d2 = 5 d. d1 + d2 = 8/365 = 0.02192 yr. rate = 1 × 0.3 × 0.02192 = 0.006575/yr = once in 152 yr. 10-year probability 1 − e^(−0.06575) = 0.064.
**If the events share a cause:** use the conditional probability. Suppose the chance of an outage during a cold spell is p = 0.2 (ASSUMED). Rate = λ2 · p = 0.3 × 0.2 = 0.06/yr = once in 16.7 yr, which is 9.1 times the independent figure; 10-year probability 0.451. Limitation: the numbers are illustrations; the lesson is the ratio, and p must come from local history (count outages that occurred during past cold spells ÷ number of cold spells).

## 8. Chains, backups and common cause
**Series chain** (all needed): A = a1 × a2 × …. Example (ASSUMED availabilities): grid 0.9995, pump 0.999, treatment 0.998, pipes 0.9995 → A = 0.99601, unavailable 0.399% = 1.46 days/yr.
**Parallel backup** (any one enough), independent units, unavailability Q each: Q_sys = Q². With Q = 0.05 (generator fails to start or is empty 5% of the time) two such units give 0.0025.
**Common cause (beta-factor model):** a fraction β of each unit's unavailability is shared (same fuel, same cold, same operator error). Approximation: Q_sys ≈ β·Q + ((1−β)·Q)². The definition that a common-cause event fails all units in the group is from the PTC/Windchill reliability guide [S3]; the formula as written here is the standard simple form and was not read as text from that page (UNVERIFIED in a primary standard).
| β | Q_sys (Q = 0.05) | Versus independent 0.0025 |
|---|---|---|
| 0.05 | 0.00476 | 1.9× worse |
| 0.10 | 0.00703 | 2.8× worse |
| 0.20 | 0.01160 | 4.6× worse |
Lesson: make the second source *different* in kind (wood stove plus electric heater is better than two electric heaters; hand pump plus electric pump) so β is small.

## 9. Shared reserve depletion
**a. Heat.** Load P = UA·(T_in − T_out). Daily energy MJ = P·86400/10⁶. Wood per day = MJ ÷ 9. Days = reserve kg ÷ kg per day.
Worked example (ASSUMED UA 250 W/K, T_in 18 °C, 1,500 kg): at −10 °C P = 250 × 28 = 7,000 W = 604.8 MJ/d = 67.2 kg/d → 22.3 days.
| Outdoor °C | kW | MJ/day | kg wood/day | Days from 1,500 kg |
|---|---|---|---|---|
| 0 | 4.50 | 388.8 | 43.2 | 34.7 |
| −10 | 7.00 | 604.8 | 67.2 | 22.3 |
| −20 | 9.50 | 820.8 | 91.2 | 16.4 |
| −30 | 12.00 | 1,036.8 | 115.2 | 13.0 |
| −40 | 14.50 | 1,252.8 | 139.2 | 10.8 |
Figure C13-F01 plots this table. Measure your own UA: burn a weighed amount over a day, divide delivered MJ by 0.0864 and by the mean temperature difference.
**b. Two uses, one tank.** Days = (R − R_reserved) ÷ Σ daily use. Example (ASSUMED): 100 L gasoline; generator 8 h/d × 1.0 L/h = 8 L/d; evacuation 60 km each way at 12 L/100 km = 120 km × 0.12 = 14.4 L reserved. Days = (100 − 14.4) ÷ 8 = 10.7. Without the reserve rule the generator would run 12.5 days and leave no fuel to leave; the reserve is the price of keeping the exit open. Safety: store fuel outside living space, away from heat sources, with ventilation; run generators outdoors (carbon monoxide) — see C03 Ch1.

## 10. Binding constraint
Days of cover for each input; the minimum is the binding constraint, to be compared with restoration time. Example (ASSUMED): water 7, food 20, fuel 10.7, medication 14, radio batteries 3 → binding = radio batteries 3 d. Cheap improvement: a hand-crank or spare-cell radio moves the binding constraint to water (7 d), which is the next thing to extend. Repeat until the minimum is longer than any credible restoration time or until the cost of the next day exceeds its value.

## 11. Dependency loops and restart order
Make a table: each service and what it needs. Find loops (a set of services that can all reach each other). Services outside the loop, which only need loop members, restart after the loop is broken. Algorithm (strongly connected components, script uses Tarjan's): list loops; assign level 0 to loops and to services with no needs; each other service is 1 + the highest level of what it needs.
**Illustrative graph** (ASSUMED, not a model of any real grid): Grid needs Gas, Fuel, Crews, Spares; Gas needs Grid; Fuel needs Grid, Road; Road needs Fuel; Crews need Road, Telecom; Spares need Road; Telecom needs Grid, Fuel; Water needs Grid; Food needs Grid, Road; Hospital needs Grid, Water, Fuel, Telecom.
Result: one large loop (Grid, Gas, Fuel, Road, Crews, Spares, Telecom) at level 0; Water and Food level 1; Hospital level 2. Reading: nothing downstream is fixed by working on it directly; the loop must be broken by a bootstrap — stored fuel to run one repair vehicle, hand tools and hand-pumped fuel, a battery radio to dispatch crews. For a household: a loop such as "fuel needs power to pump; car needs fuel to reach the depot" is broken by keeping a filled spare can and a hand siphon/pump-capable container (from your own, lawfully held stock).

## 12. Measurements, forms and inspection
Paper form (rule columns): Item | Quantity on hand | Daily use | Days of cover | Reserved for exit | Date checked. Rows: drinking and cooking water (litres), stored food (kcal; C07 Ch1), heat fuel (kg), vehicle/generator fuel (L), medication (doses), radio/lamp power (battery-days), cash/barter items. Inspect monthly in standard times, daily in emergency. Test: the paper-only walkthrough — a neighbour who has not seen the form must be able to compute the binding constraint in five minutes.

## 13. Failure modes
Counting a reserve twice (same fuel for heat and generator); using independence where there is a shared cause; forgetting the exit reserve; assuming restoration time equals the last outage; treating a backup of the same kind as independent; storing everything in one place (fire, flood, theft remove all).

## 14. Troubleshooting
Days of cover keep falling faster than the form predicts → recompute UA (door/window leakage), check for unlogged uses. Binding constraint changes daily → log daily; use the minimum. Loop unclear → write each service on a card, lay needs as arrows on the floor, find any card you can reach from itself.

## 15. Maintenance
Rotate stored fuel and food; re-measure UA each season; update rates and durations after each real event; keep the form in a binder at a fixed place.

## 16. Resource use
Paper, pencil, a balance or marked containers (A07 Ch1A), a calculator or the tables above. Wood figure includes only heat for living space; cooking and water boiling add use (C11 Ch1 section 10 Table 3 gives still energy of 2.59–2.68 MJ per litre of distillate from 20 to 0 °C start).

## 17. Environmental limits
Inputs depend on climate: the tables assume cold; hot compound events (heat plus outage plus smoke) need a different load model (see B06/B08). Rate figures must come from local history, not from this chapter.

## 18. Risks and specialist review needed
Carbon monoxide and fire from generators, stoves and improvised heating; fuel storage limits and local codes; medication continuity (needs clinician); electrical work (C03). A reliability engineer should review the beta-factor and coincidence formulas and a heating engineer the UA and wood figures. Historical statements are from secondary summaries and require primary-report reading.

## Earlier draft's notes, kept for reference (the plan in PLAN.md governs)
Specific pairs: outage plus cold; flood plus contamination (C09+C11); volcanic ash plus cold; fallout plus winter (C01+C07); epidemic plus infrastructure loss (C02); community-level triage and reserve allocation; supply-route mapping and single points of failure; communication and decision rules under overload; recovery sequencing and exit from emergency tiers; Alberta edition with local rates.

## 20. Sources and verification status
- [S1] FERC, "Final Report: February 2021 Freeze Underscores Winterization Recommendations", https://ferc.gov/news-events/news/final-report-february-2021-freeze-underscores-winterization-recommendations — figures in section 2 (44.2%, 31.4%, 43.3%, 21.5%, 4.5 million people, up to four days, 28 recommendations). Read via fetch 2026-12-04.
- [S2] Wikipedia, "Northeast blackout of 2003", https://en.wikipedia.org/wiki/Northeast_blackout_of_2003 — 14 Aug 2003, first line trip 2:02 p.m., cascade 4:10:34 p.m.; load 28,700 MW fell to 5,716 MW (−80.1%, 22,984 MW); estimate 55 million people; restoration 2 h to 4 days. Secondary source, read 2026-12-04 (first ~100,000 characters); primary US–Canada Task Force report not read.
- [S3] PTC Windchill reliability guide, Beta Factor Model, https://support.ptc.com/help/wrr/r12.0.2.0/en/wrr/PractitionersGuide/BetaFactorModel.html — definition read; formulas on that page are images and were not read.
Verification: arithmetic script-checked (assertions), five numbers hand-checked (rate 0.006575; 0.06; 0.007025; 67.2 kg/d; 7,714 s). Status levels: draft; calculation-checked once by author. NOT done: independent calculation re-run, primary-source reading, specialist review, field test, print proof. All ASSUMED inputs unverified.

## Section finder (quick reference)
| Section | Topic |
|---|---|
| 1 | Purpose |
| 2 | Principles |
| 3 | Prerequisites |
| 4 | Materials and reference values |
| 5 | Condition tiers |
| 6 | Quick chart (paste at the stove or fuse board) |
| 7 | Coincidence of two events |
| 8 | Chains, backups and common cause |
| 9 | Shared reserve depletion |
| 10 | Binding constraint |
| 11 | Dependency loops and restart order |
| 12 | Measurements, forms and inspection |
| 13 | Failure modes |
| 14 | Troubleshooting |
| 15 | Maintenance |
| 16 | Resource use |
| 17 | Environmental limits |
| 18 | Risks and specialist review needed |
| 20 | Sources and verification status |

## Figure list for this chapter
1. Wood reserve days against cold (exists: figures/C13-F01-wood-reserve-days-vs-cold.svg)
2. Chain diagram with common cause (to draw)
3. Dependency loop and restart ladder (to draw)

## T4 verification note
Folded, not rewritten: the arithmetic and sources are those of the original draft. `review/calc/C13_cascade_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly. No new web lookups were made for this chapter. No specialist has reviewed it. Items the draft marks UNVERIFIED or ASSUMED stay so.
