# A09 Chapter 1B — Salt from brine: measuring strength, deciding when to stop boiling, and budgeting fuel

Status: DRAFT. Develops Vol09 Ch1 Part 11 (11.3 egg float and 11.4 extraction; original text preserved unchanged in the archive). Arithmetic run by script (review/calc/a09_salt_brine_calc.py, output in .out.txt; figure by review/calc/a09_salt_make_figure.py). No pan was boiled, no egg or float was tested, no specialist review. Not publication-approved. ASSUMED and UNVERIFIED items must be measured locally.

## 1. Purpose
To let a salt-works crew (a) measure brine strength with an egg or a home-made float, (b) know when crystals will actually appear, so they stop the fire at the right moment, and (c) budget wood before they commit labour. It corrects one rule in the original text (Section 12).

## 2. Principles
1. **Strength by weight** c = salt ÷ (salt + water). A test brine of X % is X g salt in (100 − X) g water.
2. **Flotation.** A body floats when its density is less than the liquid's. Brine density rises with salt: about 1.000 g/cm³ at 0 %, 1.070 at 10 %, 1.147 at 20 %, 1.197 at 26 % (20 °C; Table 1).
3. **Salt dissolves almost as well hot as cold.** Saturation is 26.3 % at 0 °C and 28.05 % at 100 °C (Table 2 source). So crystals form only when the remaining water can no longer hold all the salt: **salt in solution ≤ 0.390 kg per kg of water** while boiling (28.05/71.95).
4. **Water to remove.** Theoretical water per kg salt = (100 − X)/X. Because the leftover liquor (mother liquor) keeps some salt, practical water per kg *recovered* salt is higher (Table 3).
5. **Fuel.** Heat = water evaporated × 2.257 MJ/kg (latent heat at 100 °C, standard steam-table value, not fetched this run) + heat to warm the brine to boiling; wood = heat ÷ (pan efficiency × net heat of wood). Net heat of air-dry (20 %) wood = 14.312 MJ/kg (A01 Ch3, from FAO).
6. **Freeze concentration.** Pure ice leaves the brine, so the residual liquid is stronger: ice fraction = 1 − c₀/c₁.

## 3. Prerequisites
Vol09 Ch1 Part 11; A01 Ch3 (firewood and net heat); A05 Ch1A / A04 measuring tools (scales, timing). A balance good to 1 g (or a bucket and weighed stones) for test brines.

## 4. Materials
Fresh eggs; clean salt of known purity (see Part 11.2); clean water; two clear jars; a straight-sided wooden dowel or reed with lead, nails or small stones sealed at the bottom (float); marker; cloth for filtering; iron or lead-free clay pan; wood.

## 5. Tools and how to make them
- **Test-brine set.** Five jars with salt and water weighed per Table 1 column 2–3. Check by weighing salt first, then add water to the total mass.
- **Egg float.** An egg in each test brine; record which brine first lifts it. Different eggs differ; fresh chicken egg density is not given reliably (cited range 1.055–1.104 g/cm³ for fresh eggs of 23 bird species; chicken-specific value UNVERIFIED). Using that range, an egg floats at 7.9 % to 14.5 % brine (script §1); at 1.08 g/cm³ it floats at 11.3 %, which agrees with the original "about 11–12 %". Older eggs are lighter and float at weaker brine, so use one egg age and calibrate.
- **Float hydrometer (finer than the egg).** A weighted straight-sided dowel floats upright; submerged depth h = m/(ρ × A) (m mass, ρ density, A cross-section). **Worked example:** m = 0.050 kg, 20 mm diameter, A = π × 0.02²/4 = 3.142×10⁻⁴ m². In 20 % brine ρ = 1147 kg/m³: h = 0.050/(1147 × 3.142×10⁻⁴) = 0.1387 m = 138.8 mm. Table 5 gives the marks. Calibrate by marking the waterline in each test brine; the computed table is a guide only.

## 6. Substitutions
No eggs: a potato slice or a small piece of seasoned wood is far less consistent; use the float. No scales: equal volumes are not equal masses, so measure salt in a cup tapped flat and calibrate that cup against a weighed amount first (UNVERIFIED packing). No pan: shallow wooden trays and sun for weak brine; clay pans only if proven not to crack on a trial boil.

## 7. Procedure (standard conditions)
**A. Settle and filter** (Part 11.4 step 1). **B. Measure strength** with float or egg against the test set, at similar temperature (density table is for 20 °C; temperature effect UNVERIFIED here). **C. Choose the route** from Table 4: above 15 % boil directly; 5–15 % pre-concentrate if sun, wind or frost is available; below 5 % do not boil, concentrate first. **D. Pre-concentrate by frost** (Section 9, Example 3). **E. Boil**, topping up with brine as the level falls, skimming scum, scraping gypsum scale. **F. Stop point (corrected).** Crystals appear only after the fraction of water given in Table 3 has gone, for example **71.5 % of the water for 10 % brine**. Do not use "two-thirds" for brine of 10 % or weaker. Stop the fire when the remaining liquid is a thick slurry of crystals and the taste or a check against Table 3 says the target recovery is reached; keep the bittern. **G. Drain, dry, taste, record** (Part 11.4 card steps 5–9).

## 8. Emergency, resource-constrained and last-resort conditions
- **Standard:** furnace pan, pre-concentration, measured brine.
- **Resource-constrained:** open pan, egg only. Use Table 4 open-pan column; expect to burn about 14 kg of air-dry wood per kg of salt from 10 % brine.
- **Emergency:** only wet wood, only weak brine. Do not boil below 5 %: wood cost (31 kg per kg salt at 15 % efficiency) is higher than the salt is worth. Salvage salt instead (Part 11.2) or concentrate by freezing and sun first.
- **Last resort:** taste-only. Boil a small cup first and watch the crystals; stop before bitter taste. Discard any liquor that tastes bitter or soapy.

## 9. Formulas, worked examples and tables
**Example 1 — make a 15 % test brine.** 15 g salt + 85 g water; mass fraction 15/100. Density interpolated 1.108 g/cm³ (between 14 % 1.100 and 16 % 1.116).
**Example 2 — when do crystals start from 10 % brine?** Take 100 kg brine: 10 kg salt, 90 kg water. At boiling the water can hold 0.3899 kg/kg. Crystals start when water = 10/0.3899 = 25.65 kg, so water evaporated = 90 − 25.65 = 64.35 kg = 71.5 % of the water. At two-thirds (60 kg) 30 kg water remains and could hold 11.70 kg > 10 kg: **no crystals**. 
**Example 3 — freeze-out.** 5 % brine to 10 %: ice fraction = 1 − 5/10 = 50 % of the mass removed as ice (ideal, no brine trapped in the ice; real ice traps brine, so expect to remove less).
**Example 4 — fuel for 1 kg salt from 10 % brine, 75 % recovery, open pan 15 %.** Per 100 kg brine: salt dissolved 10 kg; water left in liquor = 0.25 × 10/0.3899 = 6.41 kg; water evaporated = 90 − 6.41 = 83.59 kg; salt recovered 7.5 kg. Heat = 83.59 × 2.257 = 188.7 MJ plus warming 100 kg from 5 to 105 °C = 100 × 4.186 × 100/1000 = 41.9 MJ (brine specific heat taken as water's, ASSUMED, slightly high) = 230.5 MJ. Wood = 230.5/(0.15 × 14.312) = 107.4 kg. Per kg salt = 107.4/7.5 = **14.3 kg wood**, water evaporated 11.14 kg per kg salt (matches Table 3 and script).

**Table 1 — brine density at 20 °C** (source brineconsulting.com table, fetched 2026-12-03)
| NaCl % | 0 (water) | 5 | 10 | 15 (interp.) | 20 | 26 |
|---|---|---|---|---|---|---|
| Density g/cm³ | 0.998 | 1.034 | 1.070 | 1.108 | 1.147 | 1.197 |
| Salt g | 0 | 5 | 10 | 15 | 20 | 26 |
| Water g | 100 | 95 | 90 | 85 | 80 | 74 |
Saturation at 20 °C per that source: 26.41 % NaCl, 1.200 g/cm³.

**Table 2 — saturation wt% vs temperature** (Wikipedia NaCl data page, fetched 2026-12-03): 0 °C 26.28; 25 °C 26.45; 60 °C 27.03; 100 °C 28.05. Eutectic (Wikipedia NaCl): −21.12 °C at 23.31 %.

**Table 3 — per 100 kg brine, 75 % of salt recovered (ASSUMED target)**
| Brine % | Crystals start after (kg water gone / % of water) | Water evaporated for 75 % recovery | Salt recovered | Water per kg salt |
|---|---|---|---|---|
| 10 | 64.3 kg / 71.5 % | 83.6 kg | 7.50 kg | 11.14 |
| 15 | 46.5 kg / 54.7 % | 75.4 kg | 11.25 kg | 6.70 |
| 20 | 28.7 kg / 35.9 % | 67.2 kg | 15.00 kg | 4.48 |
| 26 | 7.3 kg / 9.9 % | 57.3 kg | 19.50 kg | 2.94 |
Theoretical (100 % recovery) water per kg salt: 3 % 32.3; 5 % 19.0; 10 % 9.0; 15 % 5.7; 20 % 4.0; 26 % 2.85.

**Table 4 — air-dry wood (20 % moisture) per kg salt recovered** (75 % recovery; efficiencies ASSUMED, not measured)
| Brine % | Open pan 10 % | 15 % | 20 % | Furnace pan 35 % |
|---|---|---|---|---|
| 5 | 46.4 | 30.9 | 23.2 | 13.3 |
| 10 | 21.5 | 14.3 | 10.7 | 6.1 |
| 15 | 13.2 | 8.8 | 6.6 | 3.8 |
| 20 | 9.0 | 6.0 | 4.5 | 2.6 |
| 26 | 6.1 | 4.1 | 3.1 | 1.75 |
Figure A09-F02 plots the 15 % and 35 % columns.

**Table 5 — float hydrometer depth** (m = 0.050 kg, 20 mm dowel): 0 % 159.5 mm; 5 % 153.9; 10 % 148.7; 15 % 143.6; 20 % 138.8; 26 % 133.0. About 1 mm per 1 % strength, so reading to 1 mm resolves about 1 % (a drawn waterline is harder than that; calibrate).

**Example 5 — the village year (replaces original Example B, which assumed all salt is recovered).** 200 people × 10 kg = 2000 kg (the 10 kg figure is the original's and is marked [CHECK] there). At 75 % recovery, 2667 kg salt must be in the brine: 26,667 kg of 10 % brine = 26,667/1.070 = 24,922 L (24.9 m³). Water to evaporate 22.3 t. Wood at 10 / 15 / 20 / 35 % efficiency: 43.0 / 28.6 / 21.5 / 12.3 t. Original (100 % recovery): 20 t brine (18.7 m³), 18 t water, wood 18–36 t. Both agree in order of magnitude; the corrected figure is higher because liquor is left behind (it can be reused as the next batch's feed, which recovers most of that loss: UNVERIFIED in practice).

## 10. Inspection and tests
Weigh a dried batch and compare with expected recovery (Table 3). Compare each batch's taste. Re-calibrate egg/float whenever eggs, dowel or temperature change.

## 11. Failure modes
Egg too old (floats early, strength overestimated); wrong stop point (no crystals, or bitter salt); pan scale (gypsum) cuts efficiency; leaking pan; fire wasted on weak brine.

## 12. Troubleshooting and correction of the original
- **Original 11.4 step 6 / "stop at two-thirds":** for 10 % brine two-thirds gone gives no crystals (Example 2). Correct stop point is Table 3. For 20 % brine two-thirds is past the point crystals start (35.9 %) and at 75 % recovery needs 84 %; for 26 % brine crystals start almost at once. Also bitter salts appear late, so stop on taste and on recovered fraction, not time. (Recorded as C-A09-3.)
- Salt too bitter: stop earlier next batch; wash crystals with a little saturated brine (UNVERIFIED).
- No crystals: not boiled down enough; compute Table 3 point.

## 13. Maintenance
Scrape scale each boil; patch or replace iron pans (salt corrodes); keep eggs fresh in cold storage only as test eggs; keep a notebook (Part 26).

## 14. Resource use
About 14 kg wood per kg salt in an open pan from 10 % brine; 12–43 t of wood for 2 t of salt (Example 5). Pre-concentration is the main saving: moving from 5 % to 10 % brine cuts open-pan wood per kg salt from 30.9 to 14.3 kg (Table 4).

## 15. Environmental limits
Frost trick stops near the eutectic (−21.12 °C; liquid then holds 23.3 % salt and begins to freeze solid). Wind and sun evaporation rates are not quantified here (UNVERIFIED). Density table is at 20 °C.

## 16. Risks
Scalding spatter and steam; fire; gypsum scale scraped while hot; lead or zinc vessels (never); bitter liquors are not food salt. Medical or food-safety purity testing is outside this chapter and needs specialist review before salt from unknown sources is used for children or preserving.

## 17. Cross-references
Vol09 Ch1 Parts 11, 14.3, 17 Example B, 26; A01 Ch3 (net heat of wood, A01 §8.1); A09 Ch1A (nothing shared except format); Vol02 Ch3 (preserving); Vol08 Ch4 (inventory).

## 18. Sources and verification status
| Item | Source | Status |
|---|---|---|
| Brine density table, saturation 26.41 % | brineconsulting.com/brine-concentration-table/, fetched 2026-12-03 (commercial page) | Read; secondary; not cross-checked |
| Saturation 26.28–28.05 % by temperature | en.wikipedia.org/wiki/Sodium_chloride_(data_page), 2026-12-03 | Read; secondary |
| Eutectic −21.12 °C, 23.31 % | en.wikipedia.org/wiki/Sodium_chloride, 2026-12-03 | Read; secondary |
| Fresh egg density range 1.055–1.104 | sciencing.com/density-egg-5127458/ citing a 1982 study (23 bird species) | Secondary; chicken value UNVERIFIED |
| Latent heat 2.257 MJ/kg | Standard steam table value | Not fetched this run |
| Wood net heat 14.312 MJ/kg | A01 Ch3 (FAO) | As A01 |
| Pan efficiencies, 75 % recovery, brine cp, 10 kg/person/year | Assumptions / original | ASSUMED |
Verified by script: Tables 3–5, Examples 1–5. Hand-checked: Example 2 and Example 4. Not independently re-run by a second person.

## 19. Illustrations
A09-F02 (development/illustrations/A09/): wood per kg salt vs brine strength, fixed axes 0–30 % and 0–60 kg/kg.

## 20. Open items
Measure own egg and float; measure pan efficiency and wood per kg salt; test mother-liquor reuse; boiling point of strong brine and brine specific heat; freezing-point table for frost concentration; second-person re-run; food-safety review of salt from salvage and springs.
