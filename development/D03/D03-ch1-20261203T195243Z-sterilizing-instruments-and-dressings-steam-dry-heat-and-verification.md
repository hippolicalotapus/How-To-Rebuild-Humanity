# D03 Ch1 — Sterilizing instruments, dressings and glassware: steam and dry heat, with the arithmetic of time, temperature and altitude, and how to prove it worked

Additive draft, UTC 2026-12-03. Volume D03 (working title "Advanced medicine and pharmaceutical production"; Collection D scope is unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic checked by script (review/calc/D03_sterilization_calc.py, output D03_sterilization_calc.out.txt) with the steam-pressure equation validated against IAPWS-IF97 verification values. Sources were read as web pages on 2026-12-03 (section 20). No physical test, no clinician or sterile-processing specialist review. Do not treat any figure here as a guarantee of sterility.
Cross-references: A01 water and sanitation chapters (development/core/A01-*, development/A01/) for clean water and hand hygiene; A03 Ch1 (development/A03/) for the basic-care context this chapter supports; A07 Ch1A (development/A07/) for timekeeping and mass standards; A04 Ch2 heat-treatment chapter (development/A04/) for fuel and fire control and for thermometry thinking; B05 Ch1 and B11 Ch1 for tanks and boiled-water practice; C02 Ch1 (outbreak arithmetic) for why clean care matters in an epidemic; C11 Ch1 for contaminated-water screening. D03 is the specialist volume: this chapter is the first dependency for every later D03 chapter that handles sterile items (surgery, injections, wound closure, laboratory media).
Scope: moist-heat (steam) and dry-heat sterilization of heat-tolerant reusable items: metal instruments, glass, cloth dressings, water-filled containers. It does NOT cover: preparing any medicine, sterile injectable products, chemical or gas sterilants, radiation, prion-contaminated tissue, or treating a patient. Those are for later chapters or specialists.

## 1. Purpose
Infection from unclean instruments and dressings is a major avoidable cause of death when hospitals are gone. This chapter lets a reader with a pressure cooker or a steam vessel, a clock and a ruler (a) understand what "sterile" means in numbers, (b) choose time and temperature for the equipment actually available, including at altitude, (c) correct for heat-up lag, (d) record each cycle on paper so that a failed cycle is recognised, and (e) know when the honest answer is "this item is cleaned and disinfected, not sterile."

## 2. Principles
1. **Cleaning comes first.** Sterilization works on organisms the heat can reach. Blood, tissue and grease shield them. CDC states that steam has the least effect from organic and inorganic soils among options for heat-resistant items [S1], but that is not permission to skip cleaning. Scrub in clean warm water with a brush, rinse, then sterilize.
2. **Steam kills by temperature at the coldest point, held for a time.** What counts is the temperature at the inside of the densest item, not the gauge reading, and not the minutes since the pot was put on the fire.
3. **Pressure is only a way to make hotter steam.** Steam above 100 C needs the vessel sealed so it builds up pressure. Temperature of saturated steam is fixed by absolute pressure (table 1). Air left in the vessel lowers the temperature below what the pressure suggests (section 9, step 4).
4. **Kill follows a logarithm.** For a spore population at a fixed temperature, the number of survivors falls by a factor of 10 every D minutes (the D-value). For moist heat, D shrinks by a factor of 10 for every z = 10 C rise (the z-value; convention for steam [S3]). Hence one minute at T is worth L minutes at 121.1 C, with L = 10^((T - 121.1)/10).
5. **F0 is the running total.** F0 = sum of (L x minutes) over the cycle, at the coldest point; "F0 = 15" means a cycle as lethal as 15 minutes at 121.1 C [S3, S4]. With D121 = 1.5 min the same F0 = 15 gives 15/1.5 = 10 log reductions; for the worst D121 = 3.0 min given in one source it gives 5 [S3] (table 6).
6. **Boiling is not sterilization.** Water boils at 100 C at sea level, giving L = 0.00776; F0 = 15 would need 15/0.00776 = 1932 min, 32 h (worked example W1). Boiling kills many germs in minutes but cannot be relied on to kill hardy spores, which is exactly what sterilization means to beat.
7. **Dry heat is slower and gives no single z.** CDC lists 170 C for 60 min, 160 C for 120 min, 150 C for 150 min [S2]. Between the first two pairs the time doubles for 10 C (implied z about 33 C); between the last two it rises only 1.25-fold (implied z about 103 C) (table 7). Do not interpolate between them or extend the line; use the listed pairs.
8. **A cycle that cannot be checked is a guess.** Paper record, an indicator and, where possible, a spore test are what separate "sterile" from "hot for a while" (section 11).

## 3. Prerequisites
- Clean, safe water (A01 Ch water; boil or treat first).
- Ability to hold a temperature or pressure steady for 30-60 min with fuel (A04 Ch2 fuel discussion; B11 Ch1 stove heat budgets).
- A clock accurate to about 1 min over an hour (A07 Ch1A: day-count, water clock or pendulum counting; any watch will do).
- An understanding that a pressurised vessel is a hazard (section 16).

## 4. Materials and inputs
| Item | Standard | Resource-constrained | Notes |
|---|---|---|---|
| Steam vessel | Laboratory or hospital autoclave with gauge, safety valve, thermometer | Stove-top or electric pressure cooker with weighted or spring regulator and a working safety (blow-off) valve | A cooker is not made for sterilization; it must be proved on your own equipment (section 11, S5) |
| Water | Distilled or clean boiled | Clean boiled or rain water | Hard water scales the vessel |
| Wrapping | Double layer of woven cotton or autoclave paper | Clean dense cotton cloth, double-wrapped | Linen should be dry and laundered; plastic sealed bags block steam |
| Containers | Perforated metal trays | Open metal pot lids, steel bowls | Closed jars and tightly capped bottles of liquid are hazards (section 16) |
| Indicator | Chemical strips and biological spore ampoules | None made here: use temperature logging and the paper record | Home-made chemical indicators are unverified and not recommended |
| Thermometer | Calibrated dial or digital probe | Glass thermometer rated to 150 C or higher | Check at boiling point corrected for altitude (table 1) |
| Fuel | Mains or fuel | Wood, charcoal, or other; see W3 | |
| Record sheet | Printed | Hand-ruled paper (section 14) | |

## 5. Condition tiers
| Tier | Equipment | Method | Honest outcome |
|---|---|---|---|
| Standard | Healthcare autoclave, validated cycle | CDC minimum cycle times (table 4) | Sterile, if monitored |
| Resource-constrained | Pressure cooker or steam vessel, thermometer or gauge | Time at corrected pressure, double-wrap, paper log (sections 8-10) | Probably sterile for clean instruments; prove it by spore test if you can |
| Emergency | No pressure vessel; an oven or a fire-heated oven | Dry heat 170 C for 60 min or longer (table 7), measured | Sterile if the whole item reaches temperature; uneven in field ovens |
| Last resort | Only boiling water or open flame | Boiling 30 min plus holding in boiled water; or flame on metal tips and cool in air | Disinfected, not sterile. Say so on the record. Use only if the alternative is no care at all |

Boiling appears here only as an arithmetical illustration (W1). A minimum boiling time for disinfection was not verified from a primary source in this run, so the chapter gives no figure; a disinfection-time table is pending (section 16).

## 6. Tools and how to make them
1. **Dead-weight regulator check.** A weighted (jiggler) valve holds the gauge pressure at P = m g / A, where A is the orifice area. Worked example: P = 15 psi = 103.4 kPa, orifice diameter 3 mm, A = pi (1.5e-3 m)^2 = 7.069e-6 m^2, force = 103,421 Pa x 7.069e-6 m^2 = 0.731 N, mass m = 0.731 / 9.80665 = 74.5 g. Table 5 gives the other orifices. Use: to check that a replacement weight for an existing, rated cooker is the right mass, never to build a vessel. A home-made pressure vessel or regulator is outside this chapter: it needs specialist design and test (section 16).
2. **Balance and masses.** A07 Ch1A describes rebuilt mass standards; a double-pan balance with a water-cube reference suffices to 1 g.
3. **Thermometer fixed point.** Immerse in vigorously boiling clean water and compare with the boiling temperature at your altitude (table 1). Record the offset; use it to correct all readings. A single fixed point cannot show a gradient error at 120 C; note this limit.
4. **Timer.** Count with a pendulum or burning-interval method (A07 Ch1A).

## 7. Substitutions
- No cooker gauge: use the cooker's regulator at its marked pressure, the thermometer if you have one, and prove the cycle by spore indicator (section 11).
- No thermometer: use the table 2 times, which assume steam at the regulator pressure, and accept a larger safety margin by lengthening the hold (section 8, rule 4).
- No cotton: any clean closely woven textile; boil and dry in clean air first.
- No pressure vessel at all: dry-heat oven (section 10); or the last-resort tier only.
- No spores for testing: record that the cycle is unverified. Do not invent an indicator.

## 8. Method: choosing time and temperature

### 8.1 Formulas
- Lethal rate L = 10^((T - 121.1)/10), T in C at the coldest point.
- F0 = sum over intervals of L x minutes (trapezoid rule if T is logged).
- Needed hold at a steady temperature: t = F0 target / L.
- Log reduction N = F0 / D121 (D121 from the biological indicator you use; the sources give 1.5-3.0 min for G. stearothermophilus [S3, S4]).
- Atmosphere: P_atm (kPa) = 101.325 (1 - 2.25577e-5 h)^5.25588, h in m (International Standard Atmosphere).
- Saturated steam temperature from absolute pressure: IAPWS-IF97 region 4 (coded in the script). Steam absolute pressure for 121.1 C is 205.7 kPa.
- Gauge pressure needed = 205.7 kPa - P_atm.

### 8.2 Table 1. Altitude, ambient pressure, open-pot boiling point, gauge pressure needed for 121.1 C
(elevations are examples; use a local survey or map value)
| Elevation, m | P_atm, kPa | Boiling point, C | Gauge needed for 121.1 C, kPa | psi |
|---|---|---|---|---|
| 0 | 101.3 | 100.0 | 104.4 | 15.1 |
| 300 | 97.8 | 99.0 | 107.9 | 15.7 |
| 650 | 93.8 | 97.8 | 111.9 | 16.2 |
| 1000 | 89.9 | 96.6 | 115.8 | 16.8 |
| 1500 | 84.6 | 95.0 | 121.1 | 17.6 |
| 2000 | 79.5 | 93.3 | 126.2 | 18.3 |
| 3000 | 70.1 | 90.0 | 135.6 | 19.7 |

### 8.3 Table 2. A fixed 15 psi (103.4 kPa) regulator at altitude: actual steam temperature and hold time
A weight or spring valve sets gauge pressure, so the temperature falls as you go up.
| Elevation, m | Absolute, kPa | Steam T, C | L | Hold for F0 = 15, min | Hold for F0 = 30, min |
|---|---|---|---|---|---|
| 0 | 204.7 | 121.0 | 0.967 | 15.5 | 31.0 |
| 650 | 197.2 | 119.8 | 0.735 | 20.4 | 40.8 |
| 1050 | 192.8 | 119.0 | 0.624 | 24.1 | 48.1 |
| 1500 | 188.0 | 118.3 | 0.520 | 28.8 | 57.7 |
| 2000 | 182.9 | 117.4 | 0.428 | 35.1 | 70.1 |
| 3000 | 173.5 | 115.8 | 0.294 | 51.1 | 102.1 |

### 8.4 Table 3. Lethal rate and time for F0 = 15 at a steady temperature
| T, C | L | Minutes for F0 = 15 |
|---|---|---|
| 100 | 0.00776 | 1932 |
| 105 | 0.0246 | 611 |
| 110 | 0.0776 | 193 |
| 115 | 0.245 | 61.1 |
| 118 | 0.490 | 30.6 |
| 120 | 0.776 | 19.3 |
| 121.1 | 1 | 15.0 |
| 123 | 1.55 | 9.68 |
| 125 | 2.45 | 6.11 |
| 130 | 7.76 | 1.93 |
| 132 | 12.3 | 1.22 |
| 134 | 19.5 | 0.77 |
(Figure D03-F01 plots L against T.) A hand-held pressure cooker can only be trusted near 121 C; do not assume the high-temperature rows apply.

### 8.5 Table 4. Published minimum healthcare cycle times (CDC, from AAMI) [S1]
| Sterilizer | Item | 121 C | 132 C | Drying |
|---|---|---|---|---|
| Gravity displacement | Wrapped instruments | 30 min | 15 min | 15-30 min |
| Gravity displacement | Textile packs | 30 min | 25 min | 15 min |
| Gravity displacement | Wrapped utensils | 30 min | 15 min | 15-30 min |
| Pre-vacuum | Wrapped items | not applicable | 4 min | 5-30 min |
A pressure cooker works as a gravity-displacement sterilizer: air is pushed out by the rising steam, not pumped out. Start from the gravity-displacement rows. CDC states that for gravity-displacement sterilizers penetration into porous items is prolonged because air is incompletely removed [S1]. Their minimum (30 min at 121 C for wrapped instruments) is the standard figure to adopt for a cooker once the load is at temperature.

### 8.6 Rules
1. Time starts when the coldest point of the load is at temperature, not when the burner is lit. Without a probe, start timing when steam vents steadily for the venting period (section 9) and the regulator has just begun to rock or the gauge has reached the target.
2. At altitude use the corrected gauge (table 1) if the cooker allows it, or lengthen the hold as in table 2.
3. Dense loads (textile packs, many instruments in a bowl) need longer: CDC gives a longer 132 C time for textile packs than for wrapped instruments [S1].
4. If the temperature or pressure dipped during the hold, restart the clock, not resume it.
5. Never shorten a cycle because the item "looks done".

## 9. Procedure (stovetop pressure cooker, resource-constrained tier)
1. Clean and rinse all items. Open hinged instruments. Dry the outside of the instruments.
2. Place a rack above the water line. Add the water volume specified by the cooker maker (not less).
3. Wrap items in two layers of cloth or put them in a perforated tray; do not seal them in airtight containers.
4. Close the lid. Heat. **Vent first**: with the regulator off or the vent open, let steam escape steadily for 10 minutes (an unverified field rule; the aim is to purge air, which otherwise gives a lower temperature than the pressure indicates). Then close the vent or fit the weight. This is a precaution and is not a published figure; mark as unverified.
5. When the regulator is at working pressure, adjust the heat so the weight rocks gently or the gauge holds at the target. Start the hold.
6. Hold per section 8 (30 min at sea level for wrapped instruments; longer at altitude by table 2).
7. Remove from heat. Let pressure fall to zero by itself. Do not open the vent by force or cool the vessel under cold water if the maker forbids it.
8. Open the lid away from the face. Leave items wrapped. Let wrapped textile dry in the vessel or in clean warm air; damp wrappers are not sterile packaging.
9. Label: date, load, cycle number, hold time, altitude correction. Store wrapped items in a clean, dry, closed container off the floor.

## 10. Procedure (dry heat, emergency tier)
1. Only for items damaged by moisture or impenetrable to it (powders, oils, sharp instruments) [S2].
2. Use clean, dry, unwrapped metal or glass instruments, in a closed metal box or foil.
3. Bring oven to 170 C measured at the load, then hold 60 min; alternatives 160 C for 120 min, 150 C for 150 min [S2]. Static-air ovens heat slowly and unevenly, so measure temperature in several places and time from when the coldest point is at temperature [S2].
4. Cool in closed oven; open only to handle.
5. Dry heat does not cover cloth or rubber (scorches or perishes); do not use it for them.

## 11. Inspection and tests
1. **Paper log (every cycle).** See section 14. Compare T and time with the targets.
2. **Chemical indicator.** Not made here; only a manufactured strip is valid. If none: record "no indicator".
3. **Biological indicator.** CDC states that G. stearothermophilus spores are the standard monitor for steam; B. atrophaeus spores for dry heat [S1, S2]. If spore ampoules are available, run one with each load at the least-heated position.
4. **Equipment check by a published example.** A 2018 PLoS ONE study of four electric pressure cookers found all four inactivated common microbes on media in 15 min and on metal instruments in 30 min of run time, but only one brand (Instant Pot) inactivated a million G. stearothermophilus spores, and even that needed 150 min of run time for consistent results (half of ampoules inactivated at 120 min) [S5]. Lesson: a cooker's "run time" is not time at 121 C. Prove your own cooker.
5. **Gross failure signs.** Water boiled dry, vent leaking all cycle, regulator never rocking, wet or scorched wrappings, indicator unchanged, lid seal hardened.

## 12. Failure modes and troubleshooting
| Failure | Cause | Remedy |
|---|---|---|
| Pressure never reaches target | Leaking gasket, low heat, too little water | Replace gasket, raise heat, refill |
| Pressure reached but temperature below target | Trapped air; altitude; scale | Vent longer; use table 2 holds; descale |
| Items damp | No drying time; steam still on | Dry per table 4 |
| Items rusted or stained | Dirty water; steam condensate; carbon steel | Clean water; dry fast; do not oil after sterilizing (it breaks the sterile barrier) |
| Wrappers scorched | Dry heat too hot | Use steam for cloth |
| Spore test positive | Cycle failed | Withdraw load; repeat; investigate; do not use items |
| Water boils dry | Heat too high/long | Refill only when cool; discard that cycle |
| Cooker lid will not open | Residual pressure | Wait; never force |

## 13. Maintenance
Replace gasket when hard, cracked or leaking. Check vent and safety valve free of residue each use. Clean limescale. Keep spare weights or springs only if made to the cooker's specification. Keep a written cycle record for the life of the vessel; this is also the evidence that the cooker is still working.

## 14. Paper record (copy and hand-rule)
Date | Cycle no. | Load list | Wrapped? | Elevation corrected pressure (kPa or psi) | Time steam venting started | Time hold started | Time hold ended | Min held | Indicator result | Initials | Remarks.
Worked F0 log example (script T6): readings every 2 min of 85, 100, 108, 113, 117, 119.5, 120.5, 121.0, 121.2, 121.1, 121.1, 121.0, 121.1, 121.2, 121.1, 120.8, 119, 115, 110 C give F0 = 24.0 min by trapezoid rule.

## 15. Resource use
Water: about 1-2 L per cycle (per cooker rating, unverified for your vessel). Fuel: to bring 5 L of water and a 1.5 kg steel pot from 20 to 121 C needs about 2520 kJ of heat. At an assumed 15 MJ per kg of dry wood, and 10-30 % delivery to the vessel, this is 1.7 kg to 0.56 kg of wood for heat-up alone, plus the hold (W3). Time: heat-up of 20-40 minutes plus 30-60 min hold plus cooling.

## 16. Environmental limits, risks and specialist review
- **Pressure.** A faulty vessel can burst or release scalding steam. Use only a vessel made for pressure, with a working relief device. Never plug, weight or modify a safety valve. Do not build vessels from pipe or drums without specialist design (a later chapter, if at all).
- **Sealed liquids.** Do not sterilize tightly stoppered bottles of liquid; they can burst. Loosen caps.
- **Burns.** Steam at 100 C or more scalds instantly.
- **Not covered here:** prions (needs separate specialist method, unverified), toxins that survive heat, single-use items, anything pyrogenic.
- **Boiling-time disinfection table:** pending a primary source.
- **Specialist review needed:** sterile-processing professional; clinician; pressure-vessel engineer; microbiologist for biological indicator use.
- **Unverified items are marked.** The venting period in step 9.4, the heat-up time constant in W2 (assumed 8 min) and the energy assumptions in W3 are assumptions.

## 17. Worked examples
**W1.** Open-pot boiling at 100 C: L = 10^((100 - 121.1)/10) = 10^(-2.11) = 0.00776. Time for F0 = 15: 15/0.00776 = 1932 min = 32.2 h; F0 = 30: 64.4 h.
**W2.** Heat-up lag. Suppose the coldest point of a load follows T = 121.1 - (121.1 - 20) exp(-t/8) (time constant 8 min is assumed for illustration; you must measure yours). The load is within 0.5 C of steam temperature after 8 ln(101.1/0.5) = 42.5 min. Between 0 and 30 min it accumulates only F0 = 4.05, so to reach F0 = 15 a further 15 - 4.05 = about 11 min is needed at 121.1 C. This shows why timing from "pot on" is wrong and why a dense load needs a long cycle.
**W3.** Fuel. Energy for 5 L of water 20 to 100 C: 5 x 4.186 x 80 = 1674 kJ; 100 to 121 C: 5 x 4.186 x 21 = 440 kJ; pot 1.5 kg steel at 0.50 kJ/kg K x 101 K = 76 kJ; 0.15 kg of steam at 2200 kJ/kg = 330 kJ; total about 2520 kJ (water and steel specific heats rounded; values assumed).
**W4.** Altitude. At 1050 m a 15 psi weight gives 192.8 kPa absolute, steam 119.0 C, L = 0.624. To equal 30 min at 121.1 C needs 30/0.624 = 48.1 min.
**W5.** Weight. 15 psi, 3 mm orifice: 74.5 g (table 5).

### Table 5. Mass of a dead-weight regulator for 15 psi (103.4 kPa)
| Orifice diameter, mm | Area, mm2 | Force, N | Mass, g |
|---|---|---|---|
| 2 | 3.14 | 0.325 | 33.1 |
| 3 | 7.07 | 0.731 | 74.5 |
| 4 | 12.57 | 1.300 | 132.5 |
| 5 | 19.63 | 2.031 | 207.1 |
For 10 psi with a 3 mm orifice: 49.7 g. These values assume a flat-seated valve with no spring or friction.

### Table 6. Log reduction by F0 and D121
| D121, min | F0 = 15 | F0 = 30 | Minutes at 121.1 C for 12 logs |
|---|---|---|---|
| 1.5 | 10.0 | 20.0 | 18.0 |
| 2.5 | 6.0 | 12.0 | 30.0 |
| 3.0 | 5.0 | 10.0 | 36.0 |
(D121 range 1.5-3.0 min from [S3]; other sources use 1.5-2.5 [S4]; different strains vary.)

### Table 7. Dry-heat pairs (CDC) and implied z between neighbours [S2]
| Pair | Time ratio to previous | Implied z, C |
|---|---|---|
| 170 C / 60 min | - | - |
| 160 C / 120 min | 2.00 | 33.2 |
| 150 C / 150 min | 1.25 | 103.2 |
The change in slope means no single formula fits; use the listed pairs only.

## 18. Drawings
Figure D03-F01 (development/illustrations/D03/D03-F01-lethal-rate-vs-steam-temperature.svg): L against T, 100 to 134 C, log axis. Monochrome, fixed axes, labelled points. Planned, not drawn: cooker cross-section with parts numbered (lid, gasket, regulator, safety valve, rack, water line), wrapping panels (sequential folds), load-placement diagram, paper log form.

## 19. Plan for the rest of D03 (proposal, not approved)
Ch2 asepsis in practice (hand scrubbing, gown/glove improvisation, instrument tray handling); Ch3 sterile water and saline preparation for wound irrigation (processing and limits); Ch4 sterile storage and shelf-life; Ch5 anaesthesia safety (principles only, specialist content flagged); Ch6 laboratory media and culture basics; Ch7 pharmaceutical quality principles (no synthesis); Ch8 vaccines/biologics as storage and cold chain only; Ch9 dental/surgical instruments sharpening; Ch10 records and review. Not yet decided: which of these remain in D03 versus A03 or D01.

## 20. Sources and verification status
Read 2026-12-03:
- [S1] CDC, Guideline for Disinfection and Sterilization in Healthcare Facilities (2008), Table 7, page last updated 20 Dec 2023: https://www.cdc.gov/infection-control/hcp/disinfection-and-sterilization/steam-sterilization-cycle-times.html (table read in full); steam sterilization overview page https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/steam-sterilization.html (search excerpt only: 30 min at 121 C gravity, 4 min at 132 C prevacuum; penetration prolonged in gravity displacement; steam has least effect from soils).
- [S2] CDC, Other Sterilization Methods, dry heat section: https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/other-sterilization-methods.html (dry-heat paragraph read in full via fetch).
- [S3] bioprocesstools.com, Autoclave and SIP sterilization F0 guide (search excerpt only; a commercial site): F0 definition at 121.1 C with z = 10 C; G. stearothermophilus ATCC 7953 D121 1.5-3.0 min. Weak source: replace with a primary standard (ISO/AAMI) when available.
- [S4] sterilcontrol.eu F0 page (search excerpt only; commercial): L formula, D121 1.5-2.5 min, F0 = 15 and D = 1.5 giving 10 logs. Weak source.
- [S5] Assessment and verification of commercially available pressure cookers for laboratory sterilization, PLoS ONE, 11 Dec 2018, https://pmc.ncbi.nlm.nih.gov/articles/PMC6289433/ (abstract, results opening and discussion read; tables and methods not read in detail).
- IAPWS-IF97 saturation equation coefficients and verification values (typed from memory by the author; verification values for 300, 500, 600 K matched to 1e-6 relative; three steam-table points matched to 0.05 C; to be re-checked against a printed IAPWS release). ISA pressure formula from memory; not independently checked against a table in this run.
Verification level: draft; calculation-checked by script; source-checked at excerpt level for [S3] and [S4]; no specialist review; no practical test.
Not verified: the 10-minute venting rule; the claim that ordinary pressure cookers reach 121 C at their marked pressure in practice; thermometer accuracy; whether boiling disinfection times can be stated; prion handling; the density of wrapped loads.
