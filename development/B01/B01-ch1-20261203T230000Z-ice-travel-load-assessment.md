# B01 Ch1 — Ice cover: how thick is thick enough, and when to stay off

Additive draft, UTC 2026-12-03. Volume B01 (Arctic and subarctic). Status: DRAFT, source-supported (secondary reporting, see s20), calculation-checked (review/calc/B01_ice_load_calc.py). No field test, no specialist review, no print proof. Never a substitute for local knowledge or an engineer for loads above routine.
Cross-references: A01 cold-refuge heat budget (development/core/A01-*), A01 water and sanitation chapter (ice as a water source), A04 field measurement and marked-stick chapters (development/core/A04-stage05-*), A04 heat-treatment chapter (making an ice chisel/spud edge), A05 Ch1 water power (river-ice effects on intakes; not yet developed), A08 community logistics (route marking and stockpiles; not yet developed).

## 1. Purpose
In the far north, frozen lakes, rivers and sea ice are the main roads, fishing grounds and water sources for half the year, and the commonest way to die by accident. This chapter gives a reader with a hand auger or axe, a ruler and a notebook a method to (a) measure ice, (b) convert thickness into an allowed load, (c) adjust for ice type, weather, cracks and speed, and (d) rescue themselves or others. It tells the reader when the right answer is to stay on shore.

## 2. Principles
1. Ice bears a load by bending as a floating plate. Allowed load rises with the SQUARE of good-ice thickness: doubling thickness quadruples load. Gold's formula: **P = A × h²**, P in kg, h in cm, A in kg/cm² (s20, S1, S2).
2. A is a risk setting, not a law of nature. Lower A is safer. Published values: 3.5 to 4 (low risk, lake/river), up to 5–6 for higher risk with monitoring (S1, S2).
3. Only "good" ice counts: clear, hard, blue-black, from freezing in still water. White (snow) ice counts at half its thickness; rotten, candled or water-soaked ice counts as zero (S2).
4. Ice is weakened by warmth, moving water, cracks, and loads that stay in place. Thickness varies within metres; measure often, not once.
5. A quick, correct "no" costs a detour. A wrong "yes" costs the traveller and usually the rescuers.

## 3. Prerequisites
Reader can measure and mark a stick in cm (A04 measurement chapter), do squares and square roots by the manual method in s7, and has read s16 (risks) and s11 (self-rescue) BEFORE going on ice. Travel in pairs minimum, with rope and ice picks on the person.

## 4. Materials and conditions
- **Standard**: hand auger or ice chisel (spud), measuring stick marked in cm with a hooked foot that catches under the ice, 15 m rope with a loop, two ice picks on cords worn on the chest, spare dry clothing sealed in a bag, fire-starting kit.
- **Resource-constrained**: axe-cut test hole; stick of green wood with a nail or bent wire hook; picks made from two wooden handles each with a nail or sharpened bolt driven through, point 1 cm exposed; rope of braided bark or hide.
- **Emergency**: no way to cut a hole — use a long pole as a probe, test by striking ahead of the foot, wear weight spread (snowshoes, skis, sled with load spread); accept only loads far under s7 minima; shore detour first.
- **Last resort** (no alternative to crossing, e.g. no other route to water or shelter for a group): cross only with lightest members first on spread-out weight, at the coldest part of the day, at ice thicker than s7 minima by one step, rope-linked at 10+ m spacing, with a plan for each person going in. State the decision to the group; record it. This is a gamble, not a validated procedure.

## 5. Tools and how to make them
- **Ice chisel (spud)**: bar of steel 1.2–1.5 m long, 30–40 mm wide, forged to a chisel edge 25–30 mm and hardened by the method in the A04 heat-treatment chapter (heat only the working end). Wooden bar with iron tip is acceptable. If no steel: hardwood pole, firehardened, as a probe only.
- **Thickness stick**: 1.2 m stick of straight dry wood; mark every 1 cm with a notch and every 5 cm with a deeper notch, numbered every 10 cm; screw/nail a hook at the foot bent at 90° to catch under the ice. Check marks against a rule.
- **Ice picks**: see s4 resource-constrained. Test by hanging from them over a log.
- **Throw line**: 15 m cord, a floating stick or sealed bottle at the end.
- Do not use a hand-held sounding by striking alone as the only test; sound varies with snow load.

## 6. Substitution rule
No step ends at "buy an ice-thickness gauge". Substitute: any straight stick with hook. No step depends on a GPS or phone; mark the route with poles and a written log (s14).

## 7. Calculations with worked examples
Units: P in kg, h in cm, A in kg/cm². All values below were computed by script and, for A=3.5, 4, 5, 6 at 35, 50, 100 cm, match the Alberta/IHSA Table 3 and the NWT Appendix A rows as reported (s20).

**7.1 Formula.** P = A·h². Example: h = 30 cm, A = 4: P = 4 × 30² = 4 × 900 = **3,600 kg**.
Manual squaring: 30² = 900. For 35: (30+5)² = 900 + 2·30·5 + 25 = 1,225; × 4 = 4,900.

**7.2 Table 1 — allowed load P (kg), good ice only**

| h (cm) | A=3.5 | A=4 | A=5 | A=6 |
|---|---|---|---|---|
| 20 | 1,400 | 1,600 | 2,000 | 2,400 |
| 25 | 2,188 | 2,500 | 3,125 | 3,750 |
| 30 | 3,150 | 3,600 | 4,500 | 5,400 |
| 35 | 4,288 | 4,900 | 6,125 | 7,350 |
| 40 | 5,600 | 6,400 | 8,000 | 9,600 |
| 50 | 8,750 | 10,000 | 12,500 | 15,000 |
| 60 | 12,600 | 14,400 | 18,000 | 21,600 |
| 100 | 35,000 | 40,000 | 50,000 | 60,000 |

Do not use the formula for loads below about 1,500 kg at A=6 or 7 (IHSA, S2); for light loads use Table 3.

**7.3 Inverse — minimum thickness h = √(P/A).** Example: a sled team and load of 2,000 kg, A=4: h = √(2000/4) = √500 = 22.4 cm; round up to 23 cm, then add the margins in s7.5.

**Table 2 — minimum good-ice thickness (cm, rounded up to 0.1)**

| Load (kg) | A=3.5 | A=4 | A=5 | A=6 |
|---|---|---|---|---|
| 500 | 12.0 | 11.2 | 10.0 | 9.2 |
| 1,000 | 17.0 | 15.9 | 14.2 | 13.0 |
| 2,000 | 24.0 | 22.4 | 20.0 | 18.3 |
| 3,000 | 29.3 | 27.4 | 24.5 | 22.4 |
| 5,000 | 37.8 | 35.4 | 31.7 | 28.9 |
| 10,000 | 53.5 | 50.0 | 44.8 | 40.9 |

**7.4 Light loads — use the published minima, not the formula.** The Alberta/Ontario guidance (S2) gives, for slow-moving loads: walking person (120 kg) 10 cm; snowmobile with rider (under 500 kg) 18 cm; 3/4-ton 4x4 (5,000 kg gross) 38 cm. For loads parked more than 2 h and under 7 days: standing person 15 cm; snowmobile 25 cm; vehicles 32 cm (500–1,000 kg), 41 cm (1,000–2,000), 46 cm (2,000–3,000), 55 cm (3,000–5,000 kg class). Comparison by script: implied A for a walking person is 120/10² = 1.20; snowmobile 500/18² = 1.54; the 5,000 kg truck 5000/38² = 3.46. So light loads carry a much bigger margin than the formula's A=4, and a parked truck at 55 cm has implied A = 1.65. Use whichever of formula or table gives the thicker ice.

**7.5 Adjustments (as published in S1, S2; apply in order).**
1. Effective thickness = blue ice + 0.5 × white ice (well bonded layers). Example: 15 cm blue + 10 cm white = 15 + 5 = 20 cm effective; at A=4 allowed 1,600 kg, NOT 4 × 25² = 2,500.
2. Air temperature mean above 0 °C for more than 48 h: halve the allowed load (S2). Example: 10,000 kg → 5,000 kg.
3. Large dry cracks through 50% or more of thickness that intersect: consider 75% of allowed load (S1). 10,000 → 7,500 kg. Wet cracks: no traffic, re-route (S1).
4. Freeboard (height of water level in a drilled hole below ice top) less than 10% of thickness: the ice is sagging; monitor, and remove loads before freeboard reaches zero (S2). For 50 cm ice, flag when freeboard is under 5 cm.
5. Speed: loaded vehicles at most 25 km/h, 10 km/h near shore, and oncoming vehicles slow to 10 km/h with 10 m lateral gap (S1, S2). Sled and foot travel are well under these limits. The 25 km/h figure is half of a worked critical speed of about 50 km/h for 1 m ice over 15 m water (S2).
6. Spacing, same direction: 200 m for light vehicles, 500 m for over 5,000 kg (S1). On foot or by sled keep 10+ m.

**7.6 How fast does ice thicken? (planning only)** Stefan idealisation: h = √(2·k·FDD/(ρ·L)), with freezing degree-days FDD (sum of daily mean °C below zero). Constants k = 2.2 W/m·K, ρ = 917 kg/m³, L = 334 kJ/kg are standard textbook values, not cited to a source in this run (UNVERIFIED). The coefficient is √(2·2.2·86,400/(917·334,000)) = 0.0352 m per √(°C·day) = 3.52 cm. Example: 20 cm needs FDD = (20/3.52)² = 32 °C·days, i.e. 2.1 days at a mean of −15 °C. This is an UPPER BOUND for bare, clear ice starting from a thin sheet. Snow cover, flowing water and thicker ice slow growth. With an ASSUMED 70% derate (no source) 20 cm needs 66 °C·days = 4.4 days at −15 °C. Never use this to decide a crossing; measure instead. Use it to decide when to go and look.

## 8. Drawings
Figure B01-F01 (development/illustrations/B01/B01-F01-ice-section-and-measurement.svg): cross-section of ice with blue layer, white layer, hole, hooked stick and freeboard marked, not to scale.

## 9. Measurements — procedure
1. Walk the intended line from the shore side, tested ahead with the spud every few steps; stop if it rings dull, gives, or water appears.
2. Cut a hole at the shore, then every 15–30 m (closer near inlets, river bends, springs, pressure ridges, over reeds or logs, below bridges and near any open water). Ice over current can be half as thick as ice beside it.
3. Hook the stick under the ice, read thickness at the top of the ice. Note separately the blue and white layers from the hole wall. Read freeboard.
4. Write each reading in the log (s14) with time, air temperature and snow depth.
5. Use the THINNEST reading on the line, not the mean.

## 10. Standard procedure (go / no-go)
1. Choose A: 4 for ordinary lakes; 3.5 for rivers (S2 rule); never above 5 without monitoring and a stated community decision.
2. Compute effective thickness (s7.5-1), take the thinnest reading, look up the allowed load for the load you intend to move (s7.2/s7.3/s7.4).
3. Apply s7.5 adjustments. If allowed load < actual load: do not cross.
4. Mark the line with poles every 50 m on one side; keep all traffic on the line.
5. Remeasure at intervals in s14.

## 11. Resource-constrained, emergency and last resort
Resource-constrained: wooden spud, green-wood stick; tighten the margin (add one row in Table 2). Emergency: s4. Last resort: s4.
**Self-rescue (general guidance, not tested here; specialist review needed):** keep the head above water, do not remove clothing, turn to the direction you came from (the ice there held), kick and pull with picks to slide the chest onto the ice, roll or crawl away on spread body, do not stand until well clear; dry out and rewarm at once (A01 cold-refuge chapter). **Rescue of another:** lie flat, throw a line or push a pole or ladder; do not walk to the hole; pull the casualty back on the route they came in, spread-eagled, and rewarm; treat them for hypothermia even if they say they are fine. Stop conditions: if a rescuer is also breaking through, stop and go for help.

## 12. Inspection and tests
Per season, test hole depth stick against a rule; test picks by hanging; test rope by loading 100 kg over a beam; check all edges for rust and cracks.

## 13. Failure modes and troubleshooting
| Sign | Likely cause | Action |
|---|---|---|
| Water on ice, freeboard 0 | overloaded or flooded | remove load, route to thicker ice |
| Dull thud, cracking underfoot | weak or wet ice | back off along own track |
| Grey, honeycomb, candled ice | rotting in spring | zero credit; do not cross |
| Brown/dark patch | current, springs | keep far clear |
| Pressure ridge, long crack | thermal or wind stress | cross at right angles, dry cracks only, wet cracks never |
| Sudden thaw (above 0 °C for 24 h) | rapid warming | measure again; halve load after 48 h |

## 14. Maintenance and log
Log columns: date, time, place (pole number), air °C, snow cm, blue cm, white cm, freeboard cm, effective cm, A, allowed kg, decision. Remeasure per S1: routine 10–14 days between measurements; after any warm spell, heavy snow or load increase, and on every trip for foot/sled crossings.

## 15. Resource use
Measurements cost time and a few minutes of work with a spud per hole. Poles: about 20 per km (50 m spacing) — a planning count only.

## 16. Risks
Drowning, cold shock and hypothermia (A01, A03 chapters), snow-blindness, frostbite, loss of a vehicle or sled team. Ice loads over routine (stationary 7 days or more, heavy equipment, ice roads for trucks) need professional engineering (S1, S2). Do not drive on rivers at all in spring without local advice.

## 17. Environmental limits
Valid for freshwater ice. Sea ice differs (brine, lower strength for equal thickness): NOT covered here; the formula's A values for sea ice are NOT VERIFIED. Salty or brackish ice must not use this chapter's tables. Current, tides, springs, pressure and thaw cycles can void any reading.

## 18. Cross-references
See header. Planned B01 chapters that depend on this one: sea ice and coastal travel (not yet written), permafrost-aware foundations, cold-climate food storage, cold-injury treatment, clothing, heating and fuel in the dark season.

## 19. Verification status
Draft. Source-supported at secondary level. Calculation-checked by script, 14 published table cells reproduced. Not specialist-reviewed, not field tested.

## 20. Sources (accessed 2026-12-03 by a research helper using firecrawl_scrape; this author did not read the pages directly)
- S1: Government of the Northwest Territories, Department of Transportation, with NOR-EX Ice Engineering, "Guidelines for Safe Ice Construction" (2015), https://www.inf.gov.nt.ca/sites/inf/files/resources/0016-001_norex_ice_road_constr._web.pdf. Used: Gold's formula, A values, speeds, spacing, crack reduction, measurement frequency.
- S2: IHSA (Ontario), "Best Practices for Building and Working Safely on Ice Covers in Ontario", Jan 2014, https://www.ihsa.ca/pdfs/products/id/ihsa029.pdf, based on Government of Alberta Best Practices (2013). Used: Tables 3–6, white-ice rule, warm weather, freeboard, speed.
- S3: Lake Ice (Vermont researcher, undated), http://lakeice.squarespace.com/bearing-strength/. Used for background on the constant A and cold-ice strength only.
Open: re-read S1 and S2 PDFs directly; get current Alberta Government text; Stefan constants source; sea-ice values; self-rescue guidance source; whether A=4 vs 3.5 rule for rivers is consistent across documents.
