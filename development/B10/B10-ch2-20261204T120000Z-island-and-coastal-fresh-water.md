# B10 Ch2 — Fresh water on islands and coasts: the freshwater lens, shallow wells, rain, brackish limits and sea-water distillation

Additive draft, UTC 2026-12-04. Volume B10 (Coastal regions and islands). Status: DRAFT. Arithmetic by script (review/calc/B10_ch2_islandwater_calc.py, output review/calc/B10_ch2_islandwater_calc.out.txt). Three figures read from sources on 2026-12-04 (USGS Fact Sheet 057-00: Ghyben-Herzberg 1:40, densities 1.000 and 1.025 g/cm3; Australian Drinking Water Guidelines TDS page: palatability bands; WHO Guidelines 4th ed. acceptability aspects: chloride, sodium, TDS taste figures). Everything else is physics re-derived by script or an assumption, and is labelled. No field test, no hydrogeologist review, no print proof. This chapter does not make untreated or unverified water safe to drink: microbial treatment is in B04 Ch2 and A03 (water, disinfection).
Cross-references: B10 Ch1 s5.1 (tide pole, reused to watch well level); B04 Ch2 (roof catchment, first flush, cistern sizing, boil/bleach); B06 Ch2 (rain catchment); A01 water and shelter; A03 water treatment and rehydration; A04 measurement; A07 time and calendar; A06 timber and masonry (well lining). Tide mechanics: B10 Ch1.

## 1. Purpose
Give a coastal or island community a sequence for finding, protecting, rationing and, as last resort, making drinking water, when there is no piped supply: (1) rain first, (2) the shallow freshwater lens by a carefully drawn well, (3) brackish water within tolerable limits, (4) distillation of sea water by sun or fuel.

## 2. Principles
- Fresh water is lighter than sea water (1.000 against 1.025 g/cm3, USGS). Rain soaking into permeable sand or limestone floats on the salt water below as a lens.
- **Ghyben-Herzberg (G-H) relation**: for every 1 unit the water table stands above sea level, fresh water extends about 40 units below sea level. Formula z = [ρf/(ρs − ρf)] × h = 40 h with ρf = 1.000, ρs = 1.025 (USGS example: 3 ft table, 120 ft depth, reproduced by script). It is a static, idealised relation; real lenses are thinner because of mixing, tides, rock layers and pumping. Treat 40 h as an upper limit, never a guaranteed depth.
- The lens is small, thin and slow to recover. Pumping lowers the table by s and raises the salt interface by up to 40 s beneath the pump: take little water, slowly, from wide shallow sources.
- Salt taste is a more sensitive detector than any simple float test (s7.4), so use the tongue plus a record, not a stick.
- Sea water contains about 35 g salt per kg (standard value, s20 unverified here). Water is rainfall-limited: 1 mm over 1 m2 = 1 L.
- Source priority is by risk: stored rain (treat) > skimmed shallow lens > brackish blend within s7.3 limits > distilled sea water (costs fuel or area, s7.5).

## 3. Prerequisites
Ability to measure length, volume and time (A04); a tide pole or marked stake (B10 Ch1 s5.1); roof or sheet catchment skills (B04 Ch2); boiling and chlorine disinfection (B04 Ch2, A03); fire and fuel management (A01). A clean container for tasting and a record book (s18).

## 4. Materials and conditions
Four conditions apply to every method below.
- **Standard**: clean containers, lined well, sheet or tile roof, measuring jug, pot with lid.
- **Resource-constrained**: clay pots, hollowed logs, shallow pits lined with stones or woven wood, leaf or fabric catch, a cooking pot and a bowl.
- **Emergency**: no tools. Use any non-porous container; dig a hole just above the high-water line; collect dew, rain and still-condensate on plastic or a smooth leaf-lined hollow; ration (s8).
- **Last resort**: no fresh source and no still. Do not drink sea water (urine and body fluids cannot be diluted by it; it worsens dehydration, s16). Reduce exertion, shelter from sun, move toward rain, high ground or known seeps at low tide. Seek rescue and signal.

## 5. Tools and how to make them
**5.1 Scoop well (skim well).** A shallow pit 1–2 m across and only just deeper than the water table, in the middle of the island or at the highest, widest ground, as far from the beach as possible (aim for ≥50 m from the high-water line where the island allows; rule is a planning figure, UNVERIFIED). Line with stones, woven withies or a barrel with the bottom removed; cover with boards and a bank of earth to keep out rain-splash, animals and waste; add a bucket and rope.
**5.2 Test cup.** Two clean cups: one with fresh rainwater as comparison, one for the sample; sip, spit, record (salty, flat, bitter, iron or sweet).
**5.3 Water-level stick.** A straight stick with 10 mm notches (B10 Ch1 s5.1 method) hung on a peg at the well rim; read distance to water daily at set times; record tide state.
**5.4 Salt-water standard.** 35 g common salt in 965 g fresh water gives a 3.5 % mix ≈ sea water; use for calibrating taste by comparison dilutions (s7.3 table).
**5.5 Pot still (fuel).** A pot with a bowl or lid that slopes down to a collecting cup, sealed with damp cloth strip or dough; cool the upper surface with a wet cloth or a second water layer. Make the seal from clay or flour paste if no gasket.
**5.6 Solar still.** A shallow lined pit or tray (black base: charcoal, dark cloth, tar pitch or wet-dark cloth), covered with clear glass or plastic sloping 15–30° to a collection channel and cup. Seal edges with earth or clay. Seal quality decides yield.

## 6. Substitution rule
No step may end at "buy a filter" or "use a desalinator". If clear plastic or glass is unavailable, use a sloping pot lid, shells or polished stone as condensers; if no clean cloth, use boiled, sun-dried grass mats for cooling. If measuring jugs are absent, calibrate containers with the 1 mm = 1 L per m2 rain rule or by counting identical cups.

## 7. Calculations with worked examples
Units: h, z, s in metres (m); densities in g/cm3; concentrations in mg/L; area in m2; volume in L. Script outputs are quoted.

**7.1 Lens depth (G-H).** z = 40 h. Table (script): table height above sea level h = 0.1, 0.2, 0.3, 0.5, 1.0, 2.0 m → depth of fresh water below sea level 4, 8, 12, 20, 40, 80 m (total fresh thickness 4.1, 8.2, 12.3, 20.5, 41, 82 m). Sensitivity to sea density: ρs = 1.020 gives 50 h; ρs = 1.030 gives 33.3 h; so ±0.005 in density changes the factor by +25 % / −17 %.
Worked example. A well on a sandy islet shows the water table 0.4 m above mean sea level (by tide-pole reading at mean tide). z = 40 × 0.4 = 16 m upper limit, not a promise. Real lens on flat coral atolls is often much thinner (UNVERIFIED general statement; measure it, s11).

**7.2 Pumping and upconing.** Drawdown s lowers the table; the interface may rise up to 40 s (static estimate; real rise is smaller and slower, but the direction is correct). Script: s = 0.02, 0.05, 0.10, 0.20 m → rise up to 0.8, 2.0, 4.0, 8.0 m.
Worked example. Table h = 0.4 m, z = 16 m, bottom of the well 1.0 m below the table. Pumping 0.05 m drawdown → interface rise up to 2.0 m → 14 m left below sea level, enough here; but if the well were drilled deep (e.g. 13 m) the same drawdown would put salt water at the intake. Rule: do not drill deeper than ~1/4 to 1/3 of z (planning figure, UNVERIFIED); draw water slowly from a wide, shallow skim well or several shallow wells in rotation.

**7.3 Blending limits and taste.** Seawater fraction f needed to raise TDS from fresh C_f to target T is f = (T − C_f)/(C_sea − C_f), C_sea = 35 000 mg/L (planning). Script, f in %:
| Target TDS (mg/L) | fresh water 0 mg/L | 100 mg/L | 300 mg/L |
|---|---|---|---|
| 600 (good, WHO/NHMRC) | 1.71 | 1.43 | 0.86 |
| 1000 (WHO: increasingly unpalatable above about this) | 2.86 | 2.58 | 2.02 |
| 1200 (NHMRC: unacceptable above) | 3.43 | 3.15 | 2.59 |
Chloride check: sea-water chloride about 19 350 mg/L (standard at 35 g/kg; UNVERIFIED here); WHO taste threshold about 250 mg/L chloride (read) = 250/19 350 = 1.29 % sea water. So water with more than about 1–1.5 % sea water tastes salty to most people. This does NOT make it safe: this is palatability, not health (NHMRC states no health guideline for TDS; sodium-restricted people, infants and the ill need lower values, specialist advice).
Worked example. A skim well tastes faintly salty. If fresh lens water is 100 mg/L and the tongue limit is 1000 mg/L, the well can tolerate 2.6 % sea water; one 20 L bucket then holds at most 0.52 L sea water. Use as a decision limit, not a target.

**7.4 Float test limits.** A dowel floating 200 mm deep rises 5.0 mm in sea water compared with fresh, but only 0.065 mm in 1.3 % sea-water mix and 0.14 mm between 100 and 1000 mg/L (script). Conclusion: a float test detects gross intrusion only; do not use it to certify drinkability.

**7.5 Distillation yield and fuel.** Sun: maximum distilled mass = daily insolation / latent heat. With 5 kWh/m2/day = 18 MJ and latent heat taken as 2.4 MJ/kg (approx., UNVERIFIED): 7.5 kg/m2/day upper limit. At an assumed 30–40 % practical efficiency (ASSUMED; field values must be measured): 2.25–3.0 L/m2/day; use 2 L/m2/day for planning. Table (script):
| Insolation kWh/m2/day | Upper limit L/m2/day | At 30 % | At 40 % |
|---|---|---|---|
| 3 | 4.5 | 1.35 | 1.8 |
| 5 | 7.5 | 2.25 | 3.0 |
| 7 | 10.5 | 3.15 | 4.2 |
Area for 4 persons at 3 L each = 12 L/day: 8 m2 at 1.5, 6 m2 at 2.0, 4 m2 at 3.0 L/m2/day. For 5 L each (20 L/day): 13.3, 10, 6.7 m2.
Fuel still: heating from 25 °C to 100 °C needs 4.18 × 75 = 313.5 kJ/kg, boiling 2257 kJ/kg (standard value, UNVERIFIED here), total 2571 kJ = 2.57 MJ/L. Wood at 14.3 MJ/kg (B02/A01 value) and still efficiency 0.5 (ASSUMED) → 0.36 kg wood per litre; at 0.3 → 0.60 kg/L. For 12 L/day: 4.3–7.2 kg wood/day (script). Fuel may cost more than rain storage; use only when rain fails.

**7.6 Rain on an island and dry-spell storage.** Volume (L) = rainfall (mm) × area (m2) × runoff coefficient (0.8 assumed). 1000 mm/yr, 50 m2 roof: 40 000 L/yr = 110 L/day, enough for 22 people at 5 L/day. 600 mm, 50 m2: 24 000 L/yr = 66 L/day, 13 people. 1500 mm, 30 m2: 36 000 L/yr = 99 L/day, 20 people. Storage for a 90-day dry spell, 4 persons × 5 L: 1800 L; as a cylinder 1.5 m across, depth 1.02 m (script). Detail: B04 Ch2.

## 8. Procedure: choosing and managing a source
1. **Rain first.** If rain has fallen, catch and store it (B04 Ch2); treat before drinking.
2. **Find the highest, widest, wet ground** away from beaches, toilets and animal pens. Dig a scoop well only deep enough to meet water (usually 0.5–2 m on sandy islets, UNVERIFIED).
3. **Taste and record.** Fill the test cup after the pit refills; compare with rainwater; log taste, level, tide state, rain and date (s18). Test at high and low tide: salinity that rises at low-lens or spring tides shows a thin lens.
4. **Decide.** Fresh or faintly brackish (within s7.3): use after disinfection (B04 Ch2). Clearly salty: do not drink; use for washing, cooking only if the dish tolerates salt, or as still feedstock.
5. **Draw gently.** Small buckets, hourly gaps rather than constant bailing; let the well recover. Stop if the taste worsens and wait 1–2 days (assumed).
6. **Ration** in emergency: minimum survival planning figure 3 L/person/day in a hot climate (UNVERIFIED planning figure; see A03 for the water-balance source), divide in 3–4 sips-and-rests.
7. **Make water only when 1–6 fail**: build solar still(s) of total area from s7.5, daily collect, rinse, and keep the first litre for taste check; fuel still at dusk when the fire is already in use for cooking.

## 9. Drawings
Figure B10-F02: lens cross-section with numbered parts (island surface, water table h, fresh lens, transition, sea water, tide, scoop well, depth z). Not to scale. See development/illustrations/B10/. Still diagram (pot still and tray still) is NOT yet drawn.

## 10. Measurements, tolerances and logs
Measure: well-water level vs stake (±10 mm), time (±15 min), daily volume drawn (±1 L), taste class (fresh/faint/salty), rain gauge (any straight-sided can: 1 mm = 1 L/m2; ±1 mm), still yield (±0.1 L). Keep paired readings at high and low tide.

## 11. Inspection and tests
Visual: lining intact, cover on, no waste within 30 m (planning figure, UNVERIFIED; local advice supersedes). Taste panel: 3 people compare coded cups, sea-water mix 0 %, 1 %, 3 % (use s5.4 standard). Lens test: record table height h at mean tide; compute upper limit 40 h; then compare to actual lowest reachable fresh depth (dig/pump cautiously) to estimate how much the lens falls short. Still test: measure yield per m2 over 3 clear days.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Well turns salty after pumping | upconing, drawdown too deep | stop, rest 1–2 days, pump slower, lift from shallower inlet |
| Salty only at spring high tide | well too near shore or lens thin | move inland, deepen only slightly, or use wider pit |
| Still produces little | leak, seal failing, cover dirty, low sun, vapour escapes | seal with clay, clean cover, tilt, shade condenser lower side |
| Distillate tastes smoky or salty | splash or siphon of brine | lower fill level, add baffle, remove carry-over |
| Well smells or tastes foul | contamination | stop drinking, clean, disinfect (B04), move |
| Rain tank low | longer dry spell | ration, distil, shift to skim well within limits |

## 13. Maintenance
Skim leaves and surface scum daily; clean lining after storms; cover the well; keep a seal (clay, mud) on stills; scrape salt crust from stills; check pot still seals before use; re-calibrate level stick after storms and tides; log rain and levels each week.

## 14. Resource use
Water 3–5 L/person/day minimum for drinking and basic hygiene (assumed planning range, UNVERIFIED); fuel 0.36–0.60 kg wood/L for pot still (s7.5); labour: pit digging 1–2 person-days (assumed); still area 4–13 m2 per household (s7.5).

## 15. Environmental limits
Storm surge and king tides can flood wells with sea water; the lens may need weeks to months to recover after overwash (UNVERIFIED qualitative; time depends on rainfall and soil). Droughts, sea-level rise and cyclones shrink supply. Low-latitude wet seasons give recharge; dry seasons deplete. Frost affects tanks.

## 16. Risks and hazards
- Dehydration and salt poisoning: do not drink sea water or water that is clearly salty; do not use salty water for infant feeding. Illness, pregnancy, heart or kidney disease and sodium restriction need medical advice.
- Microbial contamination: lens water near latrines, graves, animals or beaches is unsafe untreated; disinfect (B04 Ch2).
- Drowning/cut-off while collecting water on tidal flats: follow B10 Ch1 s8.
- Burns and fire: still pots under pressure can burst if the vent is blocked; never seal a heated pot fully. Hot glass or hot condensate burns.
- Chemical contamination: tar, plastic and lead-containing materials must not touch collected water (UNVERIFIED which local materials are safe; specialist test).
- Specialist review needed: hydrogeologist (lens thickness, drilling depth, abstraction limits), public-health authority (safe TDS, sodium, microbial standards).

## 17. Proposed B10 chapter list (not owner-approved)
Ch1 tides (done); Ch2 island fresh water (this); waves and boat landing; salt making; shellfish/seaweed/fish food safety; boats and rope; coastal navigation; storm surge/tsunami evacuation; dune/marsh management; island soils; ports and landings; sea-level change; coastal community logistics.

## 18. Paper forms
Well log (one line per visit): Date | Time (local) | Tide state (rising/falling/high/low) | Level stick reading (mm) | Taste class (F/FS/S) | Litres drawn | Rain since last (mm) | Initials.
Still log: Date | Sky (clear/part/overcast) | Area (m2) | Litres collected | L/m2 | Notes.
Ration sheet: Date | Persons | Litres available | Litres per person | Days remaining = litres / (persons × L per person-day).

## 19. Cross-references
B10 Ch1 (tide pole, safe access); B04 Ch2 (rain catchment, first flush, cistern, boil and bleach); B06 Ch2 (catchment); A03 (water treatment, rehydration); A04 (measures); A01 (fire, shelter). References marked "development/" are in-repo drafts; if a chapter name changes, the cross-reference must be updated.

## 20. Sources and verification status
Read 2026-12-04: USGS Fact Sheet 057-00 (Ghyben-Herzberg 1:40; densities 1.000/1.025 g/cm3; 3 ft example → 120 ft); Australian Drinking Water Guidelines, Total dissolved solids page (palatability bands: <600 good, 600–900 fair, 900–1200 poor, >1200 unacceptable; no health guideline); WHO Guidelines for drinking-water quality 4th ed. (+addenda), acceptability aspects (chloride taste ~200–300 mg/L, >250 increasingly detected; sodium ~200 mg/L; TDS <~600 good, >~1000 increasingly unpalatable). Fetched through a summarising tool, not the original page text: treat figures as read once, not independently confirmed.
Unverified: seawater salinity 35 g/kg and chloride 19 350 mg/L, latent heat figures, still efficiency, survival water minimum, setbacks (50 m, 30 m), well-depth rule (1/4–1/3 z), recovery times, runoff coefficient 0.8, wood heating value (taken from B02/A01 drafts, not rechecked).
Not done: second-person re-run of calculations, hydrogeologist or public-health review, any field test, still drawing, print proof.
