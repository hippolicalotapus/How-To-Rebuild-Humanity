# B08 Ch1 — Desert and semi-arid water: the heat budget of a working person, shade, storage, and what a solar still can really give

Additive draft, UTC 2026-12-03. Volume B08 (Deserts and semi-arid regions). Status: DRAFT, calculation-checked by script (review/calc/B08_desert_water_calc.py, run once, outputs copied below); physical constants are standard-table values entered from knowledge and NOT re-opened in a primary source this run (web fetches were blocked or timed out); every physiological and field figure is UNVERIFIED planning input. No field test, no specialist (physician, physiologist) review, no print proof. This chapter is not medical advice; heat illness kills quickly and needs trained care.
Cross-references: A01 water and sanitation (development/core/A01-*), A01 cold-refuge heat budget (same heat-balance method, reversed sign); A04 measurement chapter (marked sticks, scales); A05 Ch1 water survey (surface-flow sizing, applies to wadis after rain); A06 Ch1 (shade structure timber); A02 (irrigation and crops, not yet developed here); B01/B04 (cold and humid counterparts: B04 dew-point method also gives dew harvest limits); C08 (warming and desertification, not started). Southern Alberta (Palliser semi-arid belt, Central Alberta baseline neighbour): same arithmetic, smaller numbers, see s13.

## 1. Purpose
In desert and semi-arid country the limiting resource is water, and the water a person needs is set by heat: the body can only get rid of heat by evaporating sweat once the air is as warm as the skin. This chapter lets a reader with a notebook, a scale and the tables below (a) estimate how much water a person or group needs per day for rest and work, (b) see how much shade, clothing and timing of work cut that need, (c) plan carried and stored water and the distance it allows, (d) judge honestly what a solar still can produce and when it is not worth building, and (e) recognise dehydration and heat illness early enough to act.

## 2. Principles
1. **Heat balance.** Heat produced by the body (metabolism, minus any useful external work) plus heat gained from sun and hot air must leave. If air and surroundings are cooler than skin, much leaves dry (radiation, convection). When they are hotter, only evaporation works, and each litre of sweat that evaporates from the skin removes about 2.42 MJ (latent heat of vaporisation near 34 °C, standard-table value, s1).
2. **Sweat needed (hot upper bound):** Sweat (L/h) = Q × 3600 / (2.42×10^6 × e), with Q = net heat to be lost by evaporation in W and e = fraction of sweat that actually evaporates (sweat that drips off cools nothing; e is about 1.0 in very dry moving air, lower in humid air or under heavy clothing; 0.6–1.0 planning range, UNVERIFIED). This is a cap-style estimate: it assumes no dry heat loss, so cool nights need less.
3. **Water in must match water out.** Lost body mass over a day in kilograms is nearly all water (1 L ≈ 1 kg). Loss of about 2% of body mass is widely quoted as the point where work capacity falls (UNVERIFIED here; s2). Thirst lags need, so measure by weight (s8.3).
4. **Dry air hides sweat.** In very dry air sweat evaporates at once; a person can lose litres without feeling wet. Do not judge need by feeling damp.
5. **Water is mass.** 1 L of water ≈ 0.998 kg at 20 °C, so 20 L is about 20 kg. Carriage, not supply alone, limits range.
6. **Solar distillation is energy-limited.** Water produced cannot exceed the solar energy received divided by the latent heat; real stills reach a fraction of that (s9).

## 3. Prerequisites
Reading a scale and thermometer (A04); arithmetic with the tables only (no exponents); A01 water and sanitation for purifying any collected water; basic first aid for heat illness (A03 rehydration chapter, development/A03/, covers oral rehydration, read together).

## 4. Materials and four operating conditions
- **Standard** (settlement or base camp): water containers of known volume (marked, covered, shaded), a bathroom-type scale accurate to 0.1–0.5 kg, thermometer, shade structure (s7), notebook and the log form (s16).
- **Resource-constrained**: no scale: use urine-colour and body-weight proxies only as warnings (s8.3), keep containers marked with stick gauges (A04), work at dawn and dusk, rest in shade 11:00–16:00 (solar-time planning rule, UNVERIFIED; adjust by local temperature log).
- **Emergency** (stranded, little water): minimise sweat first, not drinking: shade, rest in the cooler hours, no unnecessary walking; drink the water you have rather than leaving it in the container (common survival guidance, UNVERIFIED here); signal and stay near vehicles or known landmarks unless a certain nearer water is known.
- **Last resort**: a decision to walk to water is a proportionality decision (Mandate, emergency doctrine): compare the distance in days of water (Table 6) against the water carried; walk only in cooler hours; leave a written note with direction, time and number of people. Any untested improvisation (urine, blood, cactus water, etc.) is NOT validated and several are harmful; this chapter does not recommend them.

Figure: B08-F01 (development/illustrations/B08/B08-F01-heat-balance-and-still.svg), heat flows on a working person and a basin still.

## 5. Tools and how to make them
- **Stick gauge for tanks and jars**: a straight dry stick, marked at each known added litre (pour in measured volumes, notch the depth). Accuracy depends on straight vertical sides; check with a second reading. Substitution: knotted cord on a weight.
- **Water-mass balance**: a plank beam balance (A04) with known masses; weigh people in light clothing at the same hours (before work, after work, next morning).
- **Shade cloth/structure**: two layers of loosely woven cloth held 30 cm or more apart, upwind side open (s7); frame of poles (A06).
- **Cold-surface (dew) check**: A04/B04 dew-point glass: a measured dew point tells whether dew collection is plausible at all (usually it is not in deep desert, s9.4).
- **Reflective still sheet** (substitution path, no manufactured part required): clear sheet of film or glass is required for a still; if none, use a sloped glass pane from salvage (A09 salvage), or skip the still (s9.6).

## 6. Steps (planning a day's water)
1. Choose person classes: rest (Q≈100 W), light work (≈250 W), moderate (≈400 W), heavy (≈500 W). These net-heat figures are planning assumptions, UNVERIFIED; real metabolic rate depends on body size, load, terrain.
2. For each class read sweat L/h from Table 1.
3. Add hours: working hours × work L/h + remaining hours × rest L/h (Table 3 does this for 24 h).
4. Subtract shade savings (Table 2) from the working figure only if the shade is real for the working hours.
5. Add cooking, washing and animal needs separately; allow a safety margin of 20–25% (planning rule, not derived).
6. Multiply by people and days, add the mass (Table 6).

## 7. Shade, clothing and timing
Direct sun on a standing person: absorbed power ≈ A_eff × G × (1 − a), where A_eff is the person's effective sun-facing area (≈0.25 m² for a standing adult with the sun at moderate height; 0.35 m² as a high-exposure case; UNVERIFIED), G sun power at the ground (≈800–1000 W/m² clear noon, UNVERIFIED) and a the cloth's reflectance (≈0.6 for white, ≈0.3 for darker cloth, UNVERIFIED). Table 2 gives the water this costs. Rules that follow from principles 1 and 4: loose, long, light-coloured, breathable clothing and a head cover save more water than bare skin in sun (shade on the skin without trapping sweat); rest in the shade of a roof with an air gap; sleep off the ground in cooler air; do hard work between 05:00–10:00 and after 17:00 (adjust to measured temperature).

## 8. Measurements
**8.1 Heat and sweat** — Tables 1–3. **8.2 Container gauge** — s5. **8.3 Body-mass log** — weigh before and after work: percent loss = (mass before − mass after)/mass before × 100 (Table 5 gives kg at 2, 3, 5%). Replace the lost mass, plus drink during work; stop work at 2% loss until the mass returns (precaution rule proposed here, UNVERIFIED). Dark urine and little urine are warning signs, not measurements. A person who gains mass beyond start, with headache, confusion or vomiting after drinking only plain water in large amounts, may be diluting body salts; see A03 and seek trained help.

## 9. Solar still: what it can really do
**9.1 Energy limit.** Yield (kg/m²/day) = η × H × 3.6×10^6 / λ, with H daily solar energy on the collector in kWh/m²/day (≈4–7 kWh/m²/day for clear desert days, UNVERIFIED), η the fraction of that energy that ends up evaporating water, λ = 2.36×10^6 J/kg (near 60 °C basin, standard-table value).
**9.2 Table 4** gives yield for η of 0.2–0.6. Practical basin stills commonly sit in the lower part of the range; reported yields vary and were seen only as search excerpts (s3), not read. A simple pit still made from one plastic sheet should be treated as ≤1 L/m²/day until measured here.
**9.3 Worked example B**: H = 6 kWh/m²/day, η = 0.3: 0.3 × 6 × 3.6×10^6 / 2.36×10^6 = 2.75 kg/m²/day, an upper-end estimate; a measured value is needed before relying on it.
**9.4 Dew and fog** are small: a night dew of 0.1–0.3 L/m² is the order often quoted for good surfaces (UNVERIFIED); do not plan on it in deep desert; use the dew-point check (s5).
**9.5 Area needed** (Table 4b): for 3 L/person/day at 1 L/m²/day, 3 m² per person; for 20 people 60 m². That is a large construction. A still is a supplement or a salvage of brackish/ground moisture, not a rescue from no water, and it is hard to justify if it costs more water in digging sweat than it yields.
**9.6 If no clear sheet**: skip; build cisterns, hand-dug wells and rock catchments instead (cross-reference A06 wells and A05 survey).
Purifying and testing any output follows A01; a still does not remove all volatile contaminants (UNVERIFIED).

## 10. Tables (all from review/calc/B08_desert_water_calc.py)
**Table 1. Sweat needed, L/h** (heat Q, W | e=1.0 / 0.8 / 0.6)
100: 0.15 / 0.19 / 0.25; 200: 0.30 / 0.37 / 0.50; 300: 0.45 / 0.56 / 0.74; 400: 0.60 / 0.74 / 0.99; 500: 0.74 / 0.93 / 1.24; 600: 0.89 / 1.12 / 1.49.
**Table 2. Sun load and water cost** (A_eff m², G W/m², a): 0.25, 800, 0.6 → 80 W, 0.15 L/h (1.19 L per 8 h); 0.25, 800, 0.3 → 140 W, 0.26 L/h (2.08 L); 0.35, 1000, 0.3 → 245 W, 0.46 L/h (3.64 L) (at e=0.8).
**Table 3. 24-h water need, L (hot upper bound, e=0.8, rest 100 W otherwise)**: 250 W, 4 h work: 5.58; 250 W, 8 h: 6.69; 400 W, 4 h: 6.69; 400 W, 8 h: 8.93; 500 W, 4 h: 7.44; 500 W, 8 h: 10.41. Sun loads from Table 2 are NOT yet added.
**Table 4. Still yield, kg/m²/day** (H kWh/m²/day | η 0.2 / 0.3 / 0.4 / 0.6): 4: 1.22 / 1.83 / 2.44 / 3.66; 5: 1.53 / 2.29 / 3.05 / 4.58; 6: 1.83 / 2.75 / 3.66 / 5.49; 7: 2.14 / 3.20 / 4.27 / 6.41.
**Table 4b. Still area for 3 L/person/day**: yield 0.5 L/m²: 6.0 m² each (120 m² for 20); 1.0: 3.0 (60); 2.0: 1.5 (30); 3.0: 1.0 (20).
**Table 5. Body-mass loss, kg for 2 / 3 / 5%**: 50 kg: 1.0 / 1.5 / 2.5; 60: 1.2 / 1.8 / 3.0; 70: 1.4 / 2.1 / 3.5; 80: 1.6 / 2.4 / 4.0; 90: 1.8 / 2.7 / 4.5.
**Table 6. Stored water and days** (litres, need L/person/day): 20, 4: 5.0 days; 20, 6: 3.3; 40, 6: 6.7; 60, 8: 7.5.

## 11. Worked examples
**A. Sweat for moderate work**: Q=400 W, e=0.8: 400×3600/(2.42×10^6×0.8) = 0.744 L/h; 8 h: 5.95 L (Table 1, 3).
**B.** s9.3 above.
**C. Days of water**: 18 L carried, need 6 L/day: 18/6 = 3.0 days of water in total. Walking out and back to a place 1.5 days away needs all 3.0 days and leaves no margin, so it fails the 20-25% margin of s6 step 5; either carry more, shorten the trip, or go one way only to a water known to exist. Distance walked per day is a local decision, not tabulated here (UNVERIFIED).
**D. Shade saving**: Table 2 row 1 vs row 2: shade or a white garment cuts 140−80 = 60 W, i.e. 0.26−0.15 = 0.11 L/h, 0.89 L per 8 h (rounding of the table values: exact 2.08−1.19).
**E. Mass**: 40 L in a camp tank is about 39.9 kg (0.998 kg/L).

## 12. Inspection and tests
Measure Table 1 outputs for your own group: weigh before and after a fixed 1-hour task in the shade and in the sun, drinking measured water, and compare (mass lost + water drunk − urine). Repeat on three days; record T, wind, clothing. Test any still in your own setting for a week with a measuring jar and keep the daily output; test container gauge by pouring known volumes.

## 13. Semi-arid and southern Alberta note
The same method applies; air is cooler, so dry heat loss is large and Table 1 and 3 over-state need on cool days (use Q net of dry loss, the A01 heat balance). The larger semi-arid problem is irrigation and stock water, and evaporation from open tanks and dugouts; open-water evaporation is not calculated in this chapter (gap, s17).

## 14. Failure modes and troubleshooting
Water used in first hours of day for work, nothing left at midday: reschedule. Still gives nothing: seal leaks, basin too cold/clear sheet dirty; salt crust on brine: scrape. Containers warm and taste flat: boil/purify (A01), do not discard. Tank loses level without use: evaporation or leak; cover with lid, shade. Illness: s15.

## 15. Risks and precautions (specialist review required)
Heat exhaustion and heat stroke: warning signs include headache, nausea, dizziness, cramps; stroke includes confusion, hot dry or sweaty skin and collapse. Move to shade, cool the body with water and air, give small drinks only if the person is awake and can swallow; heat stroke is an emergency requiring rapid cooling and trained care (general first-aid doctrine, not verified in this run). Overdrinking plain water without salts can also harm. Do not use alcohol or unverified fluids. This section needs physician review before any release.

## 16. Maintenance and logs
Weekly: check tanks, lids, gauge marks, still seals, clothing. Log (writable on paper): Date | Time | Temp °C | Shade/sun | Person | Mass before | Mass after | Water drunk (L) | Notes.

## 17. Resource use, environmental limits, gaps
Water mass dominates carriage. Environmental limits: highly variable sun and temperature; heat-wave days exceed the tables; nights can be near freezing (A01 cold refuge). Gaps: open-water evaporation, brackish and saline water use, hand-dug wells and cisterns, rock catchment, qanat/foggara and irrigation, livestock water, desert shelter and ventilation, food storage in dry heat, dust and sand.

## 18. Sources and verification status
s1 Latent heat of vaporisation of water: standard thermodynamic tables (~2.42 MJ/kg at 34 °C, ~2.36 MJ/kg at 60 °C): from knowledge, not opened this run.
s2 Hydration/work-capacity (2% body mass) and hot-climate sweat rates: search results listing NASEM/NCBI Bookshelf hot-climate water texts (e.g. https://www.ncbi.nlm.nih.gov/books/NBK231133/, https://books.nap.edu/read/10925/chapter/14) were NOT read (fetch blocked or redirected); figures used are UNVERIFIED planning values.
s3 Solar still yields: search listing (https://www.nap.edu/read/11241/chapter/6, https://publications.aston.ac.uk/id/eprint/28467/1/Solar_stills.pdf, https://nmwrri.nmsu.edu/publications/technical-reports/tr-documents/tr387.pdf) not read; no yield figure here is taken from them.
Level: draft, calculation-checked (single run). Not source-verified, specialist-reviewed or tested.
