# C03 Ch1 — Losing the grid: critical-load triage, battery and generator autonomy, and holding food cold without power

Additive draft, UTC 2026-12-04. Volume C03 (Electromagnetic disruption and electrical grid collapse). Status: DRAFT. Arithmetic run by script (review/calc/C03_grid_loss_calc.py, output review/calc/C03_grid_loss_calc.out.txt). Only the food-holdover times, the generator placement/carbon-monoxide rules and the ice latent heat are tied to a source (section 20); every household load, battery and generator efficiency value is ASSUMED. No field test, no electrician, public-health or medical review, no print proof.
Scope note: this chapter deals with the **consequence** common to every cause of grid loss (ice storm, cyber-attack, solar storm, high-altitude pulse, war, plain failure): the lights go out and stay out. The physics of what a pulse does to equipment, and how to shield spare equipment, is the proposed Ch2 and is NOT covered here; C04 (solar storms) covers geomagnetically induced currents in the same way. Do not assume from this chapter that any particular device survives any particular event.
Cross-references: A01 water, sanitation and cold-refuge heat chapters (development/core/A01-*, development/A01/); A05 water power and electricity (development/A05/; original Vol05 Ch3); A06 water continuity (development/core/A06-stage09); A08 pooled reserve (development/core/A08-stage01); A09 Ch3 electronics (original, not developed); A10 Ch2 conversion tables (development/A10/); B01 Ch1 for cold-climate counterpart. Proposed later C03 chapters are in section 17.

## 1. Purpose
When the grid fails, a household or community has a finite amount of stored energy (batteries, fuel, ice, a full tank of water on a hill) and no idea when it will be refilled. The mistake most people make is to run everything for a day and have nothing left on day two. This chapter lets a reader with pencil, paper and a list of appliances (a) work out what each load really costs in watt-hours per day, (b) rank loads into tiers so the most important are served last to fail, (c) size a battery bank and a fuel store against that ranking, (d) choose how to run a generator so fuel lasts, (e) hold food cold with the least stored energy, and (f) avoid the hazards that kill people in outages: carbon monoxide, fire, electric shock and cold.

## 2. Principles
1. **Energy, not power, runs out.** Power (watts, W) is the rate; energy (watt-hours, Wh) is rate × time. A 100 W bulb for 10 h is 1,000 Wh = 1 kWh. Batteries and fuel tanks hold energy.
2. **Heat is the expensive load.** Heating water, air or food from electricity takes hundreds to thousands of watts. Lighting and radio are tens of watts or less. Use fire, sun or a stove for heat and keep the electricity for what only electricity does (light, communication, pumps, medical devices, controls).
3. **Rank loads by consequence, not by habit** (tiers, section 7.2): life-support first, then communication and light, water, food cold, and last space heat by blower.
4. **A small generator is wasteful at low load.** It burns far more fuel per kWh when lightly loaded (Table 6). Run it hard for a few hours to charge a battery, then stop it, rather than idling it all day (section 7.5).
5. **Batteries wear.** A lead-acid battery discharged deeply and often lasts far fewer cycles; planning to 50% depth of discharge (DoD) is an ASSUMED compromise (section 7.3).
6. **Thermal mass is a free battery.** Ice, frozen jugs and a full freezer carry cold for days (section 7.6).
7. **Hazards are cumulative.** Generators, stoves, lamps, candles, charcoal and cold all kill during outages; the controls in section 16 matter more than any kWh figure here.

## 3. Prerequisites
Arithmetic with multiplication, division and decimals; reading a nameplate or label (volts V, amps A, watts W, kWh/day); A04 measuring and A10 conversion tables for units. No electrical wiring skill is assumed, and **none of the wiring in this chapter is a certified installation**: mains-voltage connection of a generator to a house is a task for a qualified electrician (section 16).

## 4. Inputs, assumptions and conditions
Worked-example inputs (ALL ASSUMED planning values; replace by nameplate or measured values, section 5):
| Quantity | Value | Basis |
|---|---|---|
| Household | one dwelling, example loads in Table 1 | illustrative |
| Battery | 12 V, 100 Ah each (nominal 1,200 Wh), lead-acid | ASSUMED type; deep-cycle |
| Depth of discharge (DoD) | 50% | ASSUMED planning rule, UNVERIFIED against manufacturer data |
| Inverter efficiency | 0.85 | ASSUMED |
| Generator | portable petrol/gasoline, 1.5 kW rated | ASSUMED |
| Generator electrical efficiency | 8% (<25% load), 15% (25–50%), 20% (≥50%) | ASSUMED, UNVERIFIED; real sets vary and are not measured here |
| Petrol energy | 33.7 kWh per US gallon = 8.90 kWh per litre (heat content) | second-hand convention (US DOE "gasoline gallon equivalent" as commonly quoted); EIA page not fetched this run, UNVERIFIED |
| Battery round-trip efficiency | 0.75 | ASSUMED |
| Ice latent heat of fusion | 334 kJ/kg (= 0.0928 kWh/kg) | standard physical value, from memory, UNVERIFIED this run |
| Heat gain into a closed refrigerator | 40 W | ASSUMED; measure (section 5.4) |

Condition tiers:
- **Standard**: grid loss expected to last days; a battery bank, a generator with stored fuel and a CO alarm are already in place; follow sections 7–8 in full.
- **Resource-constrained**: no bank or generator; use the Tier 0–2 list, hand-power for charging (7.7), ice for food (7.6), fire/stove for heat and cooking outdoors or in a vented space.
- **Emergency**: grid has failed unexpectedly and a medical-device user or infant is present. Serve Tier 0 first (section 8.2), call for help by the means available, move the person to a place with working power or staff if the stored energy will not last the planned time.
- **Last resort**: no stored energy at all. Do not improvise mains wiring, do not burn fuel indoors. Move people to the warmest and safest shared shelter, eat the perishable food first, and accept loss of refrigerated food (7.6, 8.4).

## 5. Tools and how to make them
**5.1 Load inventory sheet** — paper form (section 18). For each appliance record the nameplate watts (or volts × amps), hours used per day, and whether it has a start-up surge (motors: pumps, compressors, often several times the running watts; the factor is UNVERIFIED and must be read from the label or measured).
**5.2 Watt-hour meter substitute** — a plug-in energy meter reads Wh directly. If none: **timed battery test**. Run the load from a known fully charged battery and inverter for a measured time and note the drop in battery voltage; better, charge the same battery back with a known current and time (Ah). This is UNTESTED here and ±20% at best; treat it as a rough check and always keep a margin.
**5.3 Battery voltage/state table and hydrometer** — a voltmeter reading at rest (no load or charge for several hours) gives a rough state of charge; the exact voltage table is manufacturer-specific and is not reproduced here (UNVERIFIED). Flooded lead-acid cells can also be checked with a hydrometer (acid is corrosive; section 16).
**5.4 Refrigerator heat-gain test** — put a measured mass of ice (say 5 kg) in a cooler or the closed fridge on a mild day, weigh or measure the water after 24 h, and compute: heat gain W = kg melted × 334,000 J/kg ÷ 86,400 s (≈ 3.87 W per kg/day). Example: 10.3 kg/day → 40 W. UNTESTED; ignores sensible heating of the water.
**5.5 Appliance thermometer** — the USDA guidance (s1) says keep an appliance thermometer in refrigerator and freezer at all times; a simple glass-bulb or dial one costs little. If none exists, see the Substitution rule.
**5.6 Fuel store** — sealed approved containers, kept outdoors in a shed away from the house and ignition sources; label with date; rotate. Fuel ageing time is UNVERIFIED and not given here.

## 6. Substitution rule
No step ends at "buy a battery, inverter or generator". Substitutes: (a) **light** — oil or fat lamps and candles outdoors/ventilated (fire and CO risks, section 16), reflective surfaces, daylight scheduling of work; (b) **communication** — battery or hand-crank radio, or a hand-powered charger (7.7); (c) **water** — hand or windlass pump on a shallow well (A06; A05 for wheels), gravity feed from an elevated tank; (d) **cold** — ice, snow, a cold cellar, a shaded evaporative pot (UNTESTED here); (e) **cooking and heating** — a wood or biomass stove with a proper chimney (A01, A09 Ch1), not an electrical blower; (f) **thermometer** — if no appliance thermometer, treat food by the time rule only (7.6); (g) **battery charging** — a small water-wheel or wind generator when A05 is developed, hand cranking, or a vehicle alternator, each with its own limits.

## 7. Calculations with worked examples

**7.1 Basic formulas**
- Energy Wh = W × hours. Example: 15 W × 5 h = 75 Wh.
- Battery nominal energy Wh = V × Ah. Example: 12 V × 100 Ah = 1,200 Wh.
- Usable AC energy Wh = nominal × DoD × inverter efficiency. Example (one battery): 1,200 × 0.5 × 0.85 = 510 Wh.
- Autonomy days = usable Wh ÷ daily Wh.
- Fuel litres = energy delivered (kWh) ÷ (heat content kWh/L × electrical efficiency). Example: 5.167 kWh ÷ (8.90 × 0.20) = 2.90 L.
- Ice mass melted per day = heat gain W × 86,400 ÷ 334,000.
- Voltage drop in a copper wire = I × ρ × (2 × L) ÷ A, with ρ = 1.72×10⁻⁸ Ω·m (standard value for copper, from memory, UNVERIFIED) and A in m².

**7.2 Load inventory and tiers (Table 1, ASSUMED loads)**
| Tier | Load (assumed) | Watts | h/day | Wh/day |
|---|---|---|---|---|
| 0 | Medical oxygen concentrator (example only; use device label) | 300 | 24 | 7,200 |
| 1 | LED lamps, 3 x 5 W, 5 h | 15 | 5 | 75 |
| 1 | Radio, 3 W, 4 h | 3 | 4 | 12 |
| 1 | Phone/radio charging (30 Wh/day total) | 30 | 1 | 30 |
| 2 | Well pump 750 W run, 1 h/day (surge not counted) | 750 | 1 | 750 |
| 3 | Refrigerator, label ~1.0 kWh/day | 1000 | 1 | 1,000 |
| 3 | Chest freezer, label ~0.8 kWh/day | 800 | 1 | 800 |
| 4 | Furnace/stove blower 250 W, 10 h | 250 | 10 | 2,500 |

Cumulative daily energy if every load up to a tier is served (Table 2):
| Served through tier | Cumulative Wh/day | kWh/day |
|---|---|---|
| 0 | 7,200 | 7.20 |
| 1 | 7,317 | 7.32 |
| 2 | 8,067 | 8.07 |
| 3 | 9,867 | 9.87 |
| 4 | 12,367 | 12.37 |

Reading: the oxygen concentrator (an example; a real device's power must be read from its label, and the person's clinician consulted) alone uses 7.2 kWh/day, more than all other loads up to Tier 3 combined. A household with such a user must plan for that load first or move the person (section 8.2). The rest of this chapter's sizing tables therefore exclude Tier 0 and treat it separately.

**7.3 Battery bank sizing (Table 3)**
| Batteries (12 V 100 Ah) | Nominal Wh | Usable DC Wh @50% DoD | Deliverable AC Wh (x0.85) |
|---|---|---|---|
| 1 | 1,200 | 600 | 510 |
| 2 | 2,400 | 1,200 | 1,020 |
| 4 | 4,800 | 2,400 | 2,040 |
| 8 | 9,600 | 4,800 | 4,080 |
Worked example, four batteries: 4 × 1,200 = 4,800 Wh nominal; × 0.5 = 2,400 Wh; × 0.85 = 2,040 Wh deliverable at the AC outlet. A 300 W oxygen concentrator on that bank would run 2,040 ÷ 300 = 6.8 h (see script), so batteries alone cannot carry Tier 0 for a night, still less for days; a generator or a transfer plan is required (section 8.2). DC loads (lights, a DC radio) can skip the inverter and gain about 15%.

**7.4 Autonomy (Tables 4 and 5)**
| Tiers served | Wh/day (excl. tier 0) | Days on 4 batteries | Days on 8 batteries |
|---|---|---|---|
| 1..1 | 117 | 17.44 | 34.87 |
| 1..2 | 867 | 2.35 | 4.71 |
| 1..3 | 2,667 | 0.76 | 1.53 |
| 1..4 | 5,167 | 0.39 | 0.79 |
Autonomy on four batteries (Tiers 1–4 excluding Tier 0): Tier 1 alone lasts 17 days; adding the pump 2.4 days; adding fridge and freezer 0.76 day; adding the blower 0.39 day (Table 4). **The blower and refrigeration are what empty the bank**, which is why heat comes from fire and cold from ice. Figure C03-F01 shows the same numbers.
Effect of DoD (Table 5): 30% DoD gives 10.5 days of Tier 1 only; 50% gives 17.4; 80% gives 27.9, but deeper discharge shortens battery life (the cycle-life figures are not given because they were not sourced).
| DoD | Usable AC Wh | Days (tier 1 = 117 Wh/day) |
|---|---|---|
| 30% | 1,224 | 10.5 |
| 50% | 2,040 | 17.4 |
| 80% | 3,264 | 27.9 |

**7.5 Generator fuel: run it hard, not long (Tables 6 and 7)**
| Load fraction | Assumed electrical efficiency | L fuel per kWh delivered |
|---|---|---|
| <25% | 8% | 1.40 |
| 25-50% | 15% | 0.75 |
| >=50% | 20% | 0.56 |
Fuel per kWh falls as load rises: 1.40 L/kWh at <25% load against 0.56 L/kWh at ≥50% (assumed efficiencies). For the Tier 1–4 daily need of 5.167 kWh on a 1.5 kW set:
- **Strategy A, run continuously** at 215 W average (14% of rated): 5.167 ÷ (8.90 × 0.08) = 7.3 L/day.
- **Strategy B, batch via battery**: generator output 5.167 ÷ 0.75 = 6.89 kWh, run at 1.0 kW (67% load, 20%) for 6.9 h: 6.89 ÷ (8.90 × 0.20) = 3.9 L/day.
| Days | Continuous (A) L | Batch (B) L |
|---|---|---|
| 3 | 22 | 12 |
| 7 | 51 | 27 |
| 30 | 218 | 116 |
(B uses about 53% of A's fuel under these assumptions; the real ratio must be measured by filling the tank, running a metered load for a set time and measuring the fuel used, section 11.)
Do not apply either strategy to a set indoors, in a garage, under an overhang or within 20 ft of any window, door or vent (s2, section 16).

**7.6 Holding food cold (ice)**
USDA (s1): an unopened refrigerator keeps food safely cold about 4 hours; a full freezer about 48 hours, a half-full one about 24 hours, doors kept shut; discard perishable food above 40 °F (4.4 °C) for 2 hours; keep refrigerator ≤ 40 °F and freezer ≤ 0 °F. CDC (s2) gives the same times.
Ice required: heat gain 40 W = 3,456 kJ/day; ÷ 334 kJ/kg = 10.3 kg of ice melting per day (latent heat only). At 20 W 5.2 kg/day; at 80 W 20.7 kg/day. One kilogram of ice absorbs 0.0928 kWh of heat, so 10 kg replaces about 0.93 kWh of heat removal per day. Practical rules (ASSUMED, UNTESTED): keep the freezer full (fill gaps with water jugs filled to 90% so freezing will not burst them), move frozen jugs into the fridge compartment in the first hours, never open for browsing, cook the thawing perishables first, and discard by the 2-hour rule.
Compressor electrical use is not equal to ice-melt heat; a refrigerator's electrical energy runs a heat pump that moves heat out, so do not equate 1.0 kWh/day of electricity with 1.0 kWh/day of cold.

**7.7 Hand power and wiring**
Human sustained pedalling or cranking: 75–100 W is a commonly quoted figure for a fit adult (UNVERIFIED, not sourced here); with a 40–60% chain, alternator and charger efficiency 1 h at 75 W gives 30–45 Wh, i.e. 2–3 phone charges at 15 Wh each. It is practical for radios and phones, not for pumps or refrigeration.
Low-voltage wiring: the drop in 5 m (round trip 10 m) of 2.5 mm² copper at 10 A is 0.69 V = 5.7% of 12 V (Table 8); 10 m one-way is 1.38 V = 11.5%, too much for good battery charging. Use thicker wire and shorter runs.
| Wire mm2 | L (one way m) | I (A) | Drop V | % of 12 V |
|---|---|---|---|---|
| 2.5 | 5 | 10 | 0.69 | 5.7 |
| 2.5 | 10 | 10 | 1.38 | 11.5 |
| 4 | 10 | 10 | 0.86 | 7.2 |
| 6 | 10 | 20 | 1.15 | 9.6 |

## 8. Procedure
**8.1 Before the outage (Standard)** 1. Fill the load inventory (section 18). 2. Rank into tiers; mark which can be replaced by fire, ice or hand power. 3. Buy or build the bank by Tables 3–4; test one full discharge/charge cycle for capacity. 4. Store fuel outdoors; fit battery-powered CO alarms. 5. Keep paper copies of this chapter, A01 and A06.
**8.2 First hour of grid loss** 1. Check whether the loss is local (neighbours, street) and listen on a battery radio; do not assume the cause. 2. Switch off and unplug heavy loads (so that a surge on return of power does not damage them). Leave one lamp on to see the return. 3. Serve Tier 0: for a medical-device user, call the device supplier or clinic by any working means; if the device battery and bank will last less than the expected outage, plan transfer to a facility with power. This is a clinical decision for the person's clinician and is NOT validated here. 4. Place the appliance thermometer; note the time. 5. Do not run any engine, stove or charcoal indoors.
**8.3 Days 1–3** 1. Choose Strategy B (7.5): once or twice a day run the generator outdoors at moderate-to-high load for several hours to charge the bank, then stop it. 2. Pump water in one daily batch (Tier 2) to a tank; boil or treat per A01. 3. Keep the freezer shut; add ice jugs; cook perishables in order of spoilage. 4. Log battery voltage morning and evening (section 18).
**8.4 Beyond a week (Resource-constrained to Last resort)** 1. Reduce to Tiers 0–2 plus a lamp. 2. Pool energy with neighbours (A08 pooled reserve): one generator, one set of fuel, one daily charging time for the community. 3. Eat refrigerated and thawed food first; preserve what can be dried or salted (A01, later chapters). 4. If fuel and batteries are exhausted, move to hand power and fire-based heat and plan for return to cold-chain-free food.

## 9. Drawings
Figure C03-F01 (development/illustrations/C03/C03-F01-daily-energy-by-tier-vs-bank.svg): monochrome bar chart of daily energy need by tier against the 2,040 Wh bank line, axis 0–6,000 Wh, labelled, example values, not a design. Planned and NOT drawn: F02 generator outdoor siting with 20 ft clear zone and wind direction; F03 battery bank wiring (fuses, series/parallel) for review by an electrician; F04 ice-jug layout in a freezer; F05 paper log sheet.

## 10. Measurements, tolerances and logs
Record: date/time of loss; fridge and freezer temperature each 4 h; battery rest voltage morning and evening; generator run hours and litres added; water pumped in L. Tolerances: none are validated here; treat all computed autonomies as ±30% until measured on site.

## 11. Inspection and tests
1. **Bank capacity test**: charge fully, let rest, discharge through a known load (a lamp or resistor) to the chosen DoD voltage (manufacturer's, UNVERIFIED), time it, compare with Table 3. Do before an outage.
2. **Generator fuel test**: fill the tank, run at a measured steady load (read from a plug-in meter or list of loads) for 2 h outdoors, refill and measure litres; L/kWh = litres ÷ kWh delivered; compare with Table 6.
3. **Freezer holdover test**: with the thermometer, switch the freezer off on a cool day for a trial (food at risk; do it with a nearly empty test load), log temperature every 4 h.
4. **CO alarm test**: press the test button monthly and replace batteries yearly (manufacturer's instructions govern).

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Check/fix |
|---|---|---|
| Bank dead on day 2 | Tier 3–4 loads served from it | Table 4; drop heat and freezer from the bank |
| Inverter shuts down at pump start | Motor surge exceeds inverter rating | Start pump from generator direct; read label (UNVERIFIED surge factor) |
| Battery voltage collapses quickly | Over-discharged or sulphated cells | Charge fully; test capacity; replace |
| Generator hunts or stalls | Low load, bad fuel, air filter | Increase load to ≥50%; fresh fuel; clean filter |
| Wire gets warm, lights dim | Thin wire or loose joint | Table 8; thicker wire; tighten joint |
| Food warm in fridge at 4 h | Door opened, little ice | Discard by 2-hour rule (7.6) |
| Headache, nausea, dizziness near generator or stove | Carbon monoxide | Move into fresh air at once; call emergency services (s2) |

## 13. Maintenance
Charge batteries every 1–3 months when idle (interval UNVERIFIED); keep terminals clean and tight; flooded cells: top up with clean water to the plate-cover mark; run the generator under load monthly; rotate fuel; clean the air filter; check CO alarm batteries; keep the inventory sheet up to date after buying appliances.

## 14. Resource use
Per 1,000 Wh of battery bank: one 12 V 100 Ah lead-acid battery weighing tens of kilograms (mass not sourced). Fuel per day: Table 7. Ice: 10 kg per day per fridge in the example. Labour: hand cranking 1 h gives 30–45 Wh. These are comparative planning numbers, not measured.

## 15. Environmental limits
Cold reduces lead-acid battery capacity and fuel vaporisation; heat shortens battery life and speeds food spoilage; humidity corrodes terminals (B04). The magnitudes are not sourced here (UNVERIFIED). Generators need dry, shaded, ventilated outdoor siting.

## 16. Risks and hazards
- **Carbon monoxide**: odourless; never run a generator inside a basement, garage or other enclosed structure, even with doors and windows open; keep it outdoors and (CDC, s2) more than 20 ft from any window, door or vent; never use charcoal, a camp stove, lantern or gas range for heat indoors; have a battery-powered CO detector; symptoms are headache, dizziness, weakness, nausea, vomiting, chest pain, confusion; call 911 or Poison Control (1-800-222-1222, per s2) if they appear.
- **Backfeed and shock**: do NOT connect a generator to house wiring through a plug or by wiring into a socket. Backfeeding the grid can kill line workers and you. A transfer switch and its installation are for a licensed electrician; until then run extension cords.
- **Fire**: refuel only with the generator stopped and cooled; fuel stored outdoors; candles and oil lamps in holders on stable surfaces, never unattended; keep a bucket of water or extinguisher ready.
- **Battery hazards**: lead-acid batteries give off hydrogen (explosive) while charging — ventilate, no sparks; acid is corrosive — eye protection; short circuits across a battery can melt tools and burn — fuse the bank.
- **Cold**: loss of electric heating is a killer; follow A01 cold-refuge guidance; do not heat a space with a vented-less fuel burner.
- **Food**: discard by the 2-hour rule (s1); do not taste-test.
- **Medical devices**: loss of power can be life-threatening; plan with the person's clinician in advance. This chapter is not medical advice.
Specialist review needed: electrician (bank wiring, fusing, transfer switch), public health (food), clinician (medical-device plan).

## 17. Notes on checks; proposed later C03 chapters
Checked: arithmetic of every table by the script, with assertions re-deriving the 4-battery bank (2,040 Wh), the fuel figures and the ice mass by hand-computable routes; one assertion in my first script draft was wrong (voltage drop, 0.4128 vs the correct 0.688 V) and was fixed after hand re-derivation (C-C03-1). Not checked: every assumed load, DoD, efficiency, battery data, human power. Proposed later C03 chapters (not approved): Ch2 pulse effects on equipment and how to protect spares (shielding physics, skin depth, aperture rule, radio test); Ch3 grid structure, restart (black start) and what community microgrids need; Ch4 water, sanitation and heating continuity without pumps; Ch5 radio communications and operating without internet; Ch6 medical-device and vulnerable-person continuity; Ch7 salvage and reuse of electronics and cables; Ch8 hand and water-power generation and storage; Ch9 transport and fuel supply continuity.

## 18. Paper forms
**Load inventory**: | Appliance | Watts (label) | Surge? | Hours/day | Wh/day | Tier |.
**Outage log**: | Date/time | Fridge °C | Freezer °C | Battery V | Generator h | Fuel added L | Notes |.
**Bank test**: | Date | Battery count | Start V | Load W | Hours to cutoff | Wh delivered | Capacity % of table |.

## 19. Cross-references
A01 (water, heat, cold refuge); A05 (water power, wiring); A06 (pumps); A08 (pooled reserve); A09 Ch3 (electronics); A10 Ch2 (conversions); B01 (cold-climate); B04 (moisture); C04 (solar storms); future C03 Ch2.

## 20. Sources and verification status
- s1 USDA FSIS, "Keeping Food Safe During an Emergency", https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/keeping-food-safe-during — read via a fetch summary 2026-12-04: refrigerator ~4 h, full freezer ~48 h, half full ~24 h, 40 °F, 2-hour rule, thermometer guidance.
- s2 CDC, "What to Do to Protect Yourself During a Power Outage", https://www.cdc.gov/natural-disasters/response/what-to-do-protect-yourself-during-a-power-outage.html — read via a fetch summary 2026-12-04: generator placement and CO guidance, 4 h/2 days/1 day holdover. The fetch summary phrased the distance rule awkwardly ("less than 20 feet ... is a no-go"); the intended rule is to keep generators at least 20 feet from windows, doors and vents; confirm wording against the page text.
- Not obtained (access request unanswered): EIA heat content of gasoline and diesel. The 33.7 kWh/gal figure is from memory and a search listing, UNVERIFIED.
- Verification level: Draft; Calculation-checked once by author; Source-supported only for s1 and s2 as summaries. No independent calc re-run, no field test, no specialist review, no print proof.
