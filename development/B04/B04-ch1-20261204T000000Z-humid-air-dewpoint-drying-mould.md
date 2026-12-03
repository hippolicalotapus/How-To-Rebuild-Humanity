# B04 Ch1 — Humid air: dew point, condensation, mould limits, and drying in a maritime climate

Additive draft, UTC 2026-12-04. Volume B04 (Maritime and oceanic climates). Status: DRAFT, calculation-checked (review/calc/B04_humidity_calc.py), sources read as search excerpts only (s20). No field test, no specialist review, no print proof. Mould exposure can harm health (s16); this chapter does not replace medical or building-science advice.
Cross-references: A01 cold-refuge heat budget and A01 water/sanitation (development/core/A01-*); A04 measurement and marked-stick chapter (development/core/A04-stage05-*); A04 heat-treatment chapter (fuel moisture, s13); A06 Ch1 beam sizing (timber kept below decay moisture, s7.6); A02 (crop and seed drying, not yet developed here); B01 Ch1 (cold-side counterpart, development/B01/); B04 later chapters (proposed: salt exposure and corrosion, storm and wind, fog and navigation, shellfish and seaweed food, wet-weather clothing, boats and coastal travel).

## 1. Purpose
Maritime climates (mild, wet, windy, often cloudy, with little frost-free drying weather) fail people slowly: clothes never dry, stores rot, walls run with water, firewood will not burn, tools rust, and mould grows on everything. This chapter gives a reader with a thermometer (or none), a ruler, scales and a notebook a way to (a) find the dew point and know where condensation will occur, (b) judge when wood, food and cloth are safe from mould and decay, (c) estimate how much water must leave a room or a pile of material, and (d) choose the cheapest drying method that works when the weather will not help.

## 2. Principles
1. Air holds a maximum amount of water vapour that rises steeply with temperature (roughly doubling per 10 °C in the ordinary range, Table 3). Relative humidity (RH) is the percentage of that maximum currently present.
2. **Dew point (Td)**: the temperature at which the air you have would be 100% RH. Any surface colder than Td collects liquid water. Td does not change when air is warmed or cooled (without adding or removing moisture); RH does.
3. Warming air lowers its RH; this is why heated rooms dry things. Cooling raises RH; a cold wall in a warm room is wetter than the room air.
4. Wood, cloth, grain and paper take up or release moisture until they match the air (equilibrium moisture content, EMC). They cannot dry below the EMC of the air around them, however long you wait. In maritime air at 85–95% RH, wood stays around 17–21% moisture content (Table 4) — no stacking, however patient, makes it dry enough.
5. Mould and decay need moisture, not just wet weather. Published limits (s20): mould on wood and similar materials begins near 78% RH at 20–25 °C and needs about 90% RH at 5 °C; fungal decay needs wood moisture of about 20% or more (dry basis assumed, s13).
6. Moving air alone does not dry without a place for the vapour to go. Drying needs warmer or drier air, and removal of that air.

## 3. Prerequisites
A04 measurement (marking a rule, reading a thermometer); arithmetic with exponents is NOT required: use Tables 1–4. Reader should read s16 (risks) before working in a mouldy space.

## 4. Materials and conditions
- **Standard**: thermometer (any scale; convert °F to °C by (°F−32)×5/9), hygrometer or two thermometers (wet-and-dry bulb, s5), kitchen or balance scale (0.01 kg), notebook, ventilated heated drying room or stove, drying racks, covered airy firewood store.
- **Resource-constrained**: no hygrometer. Use the cold-surface test (s7.2) and the hair or cord test (s5.3). A single thermometer plus a glass of cold water gives the dew point (s5.2). Dry via stove or hearth heat and a vent, racks near the ceiling.
- **Emergency**: no heat source beyond body and small fire: dry only what must be dried (socks, inner layers, tinder, seed, medicines) in a wrapped bundle next to a warm body or a fire at a safe distance; discard or sun-dry the rest.
- **Last resort** (no heat, no dry day): store food by salting, smoking or drying in the smoke of the cooking fire (see A02 food storage, not yet developed here), keep wet clothing only for outdoor work, change to dry layers at rest; accept some mould losses and use the s16 rules for deciding what is unsafe.

## 5. Tools and how to make them
**5.1 Marked thermometer scale** — if the thermometer has no scale, calibrate against melting ice (0 °C, stirred crushed ice and a little water) and boiling water at the local pressure (about 100 °C at sea level, lower at altitude; 1 °C lower per ~300 m, planning figure, UNVERIFIED). Mark between with a ruler.
**5.2 Dew-point glass** (resource-constrained) — a bright metal or glass container, a thermometer, and cold water plus pieces of ice. Stir; add ice slowly; the instant the outside of the container clouds, read the water temperature. That is Td within about ±1–2 °C (observer-dependent, UNTESTED here). Do it away from your breath.
**5.3 Wet-and-dry thermometer pair** — two thermometers, one with the bulb wrapped in a clean wet cotton wick, whose lower end dips into a water jar. Fan air over both at about 2–3 m/s (swing or sling). The depression (dry minus wet) is large in dry air and zero at 100% RH. Chart conversion needs a psychrometric table that is not computed in this chapter; use it only to say "depression under 1 °C = air saturated or nearly so". Hair or cord hygrometer: not calibrated here.
**5.4 Moisture by weighing** (works with only a scale and an oven or stove): weigh a sample (W1), dry it at moderate heat until the weight stops changing (W2, oven at about 100–105 °C is the usual lab practice; on a stove plate, keep below scorching), then moisture content on a dry basis = (W1−W2)/W2×100%. Wet basis = (W1−W2)/W1×100%. Example: 1.25 kg → 1.00 kg: dry basis 25%, wet basis 20%. Which basis a "20%" firewood or mould limit means differs between sources, and the sources found here do not always say (s20, UNVERIFIED). Commercial wood moisture meters read dry basis. Treat 20% as a dry-basis ceiling and prefer the lower figure.
**5.5 Drying rack** — poles or slats 30–40 mm apart, 1.0–1.5 m above the stove, arranged so that the warm air rises through the cloth, with a vent opening in the roof or high wall to let the humid air out and a low opening to let dry air in. No flammable cloth within 0.5 m of any flame or hot stovepipe (ASSUMED safe clearance; check against A01 combustion guidance, which is unverified).
**5.6 Raised stores** — floor of slats on posts or stones 0.3 m or more above the ground, open on all sides under a roof, wall boards spaced to let wind through; keeps stores out of ground damp and rain.

## 6. Substitution rule
No step ends at "buy a hygrometer or dehumidifier". Substitute: dew-point glass (5.2), cold-surface test (7.2), weighing method (5.4), stove heat plus a vent (7.5). For rain gear, see s14 (proposed later chapter).

## 7. Calculations with worked examples
Units: temperatures in °C, vapour pressure in hPa, absolute humidity (AH) in g of water per m³ of air. All values in the tables were computed by script from the Magnus formula using the Alduchov and Eskridge constants and match published values at the checked points (es(0 °C)=6.11 hPa; es(20 °C)=23.3 hPa, published 23.4 — within rounding of constants).

**7.1 Formulas (reader may skip to tables)**
es(T) = 6.1094 × exp(17.625·T/(243.04+T)) hPa. Dew point: g = ln(RH/100) + 17.625·T/(243.04+T); Td = 243.04·g/(17.625−g). AH = 216.7·e/(T+273.15), e = (RH/100)·es(T). The Magnus form is accurate to a few tenths of a degree in −40 to +50 °C ranges (as reported, s20). Use Tables 1–3 by interpolation in the field.

**7.2 Table 1 — dew point Td (°C) for air temperature T and RH**

| T (°C) | RH 60% | 70% | 80% | 90% | 95% | 100% |
|---|---|---|---|---|---|---|
| 0 | −6.8 | −4.8 | −3.0 | −1.4 | −0.7 | 0.0 |
| 5 | −2.1 | 0.0 | 1.8 | 3.5 | 4.3 | 5.0 |
| 10 | 2.6 | 4.8 | 6.7 | 8.4 | 9.2 | 10.0 |
| 15 | 7.3 | 9.6 | 11.6 | 13.4 | 14.2 | 15.0 |
| 20 | 12.0 | 14.4 | 16.4 | 18.3 | 19.2 | 20.0 |
| 25 | 16.7 | 19.1 | 21.3 | 23.2 | 24.1 | 25.0 |

Worked example A: room at 20 °C and 70% RH. Table 1: Td = 14.4 °C. Any wall, window or pipe surface below 14.4 °C will be wet. A glass window at 10 °C will run with water; an insulated wall at 17 °C will not.
Worked example B: in a room at 20 °C and 60% RH (Td = 12.0 °C) a wall surface at 10 °C sits at 114% (condenses), at 12 °C at 100%, at 14 °C at 88%, at 16 °C at 77% (computed). The mould threshold of about 78% is therefore crossed on any wall surface colder than about 16 °C in that room, before condensation even starts.

**7.3 Table 2 — RH when outdoor air is warmed indoors (no moisture added)**

| Outdoor air | Td | Indoors 15 °C | 18 °C | 20 °C | 22 °C |
|---|---|---|---|---|---|
| 5 °C, 90% | 3.5 | 46% | 38% | 34% | 30% |
| 10 °C, 90% | 8.4 | 65% | 54% | 47% | 42% |
| 10 °C, 100% | 10.0 | 72% | 60% | 53% | 46% |

Worked example C: a wet maritime day, 8 °C and 95% RH (Td 7.25 °C). Warmed to 18 °C with no added moisture, RH falls to 49%. Real rooms are wetter from breathing, cooking, wet clothes and washing; the extra moisture is what must be vented (s7.4).

**7.4 Table 3 — water the air can hold (g/m³) at 100%, 90%, 80% RH**

| T (°C) | 100% | 90% | 80% |
|---|---|---|---|
| 0 | 4.8 | 4.4 | 3.9 |
| 5 | 6.8 | 6.1 | 5.4 |
| 10 | 9.4 | 8.4 | 7.5 |
| 15 | 12.8 | 11.5 | 10.2 |
| 20 | 17.2 | 15.5 | 13.8 |

Worked example D (drying load): 2.0 kg (dry mass) of wool at 100% moisture content (dry basis) dried to 15% must lose 2.0×(1.00−0.15) = 1.7 kg of water. A closed room of 3×4×2.5 = 30 m³ at 20 °C can only absorb the change from 80% to 60% RH: 30 m³×(AH at 80% − AH at 60% at 20 °C) = 30×(13.8−10.35)≈103 g, computed by script as about 103 g. So 1.7 kg of water demands about 1,700/103 ≈ 16.5 complete changes of that room's air between 80% and 60% RH (a 30 m³ room, 16.5 changes = about 495 m³). In practice, the vent opening and stove supply that exchange; a sealed room only dries the clothes to the air's EMC and then stalls. Sealed-room drying without a vent is therefore refused as a plan.
Rule from the table: drying power per cubic metre of vented air = AH(leaving) − AH(entering). Example: air entering at 5 °C and 90% RH carries 6.11 g/m³; heated to 20 °C and leaving at 60% RH it carries 10.35 g/m³, so each m³ removes 4.24 g (the ceiling, air leaving at 100% RH, is 17.2 − 6.1 = 11.1 g/m³ per m³). Drying 1.7 kg at the 60% exit condition needs 1,700/4.24 ≈ 401 m³ of vented air. Planning figure only, not tested.

**7.5 Table 4 — wood equilibrium moisture content versus RH (percent, from a university extension summary, temperature effect ignored; s20)**

| RH | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|---|---|---|---|---|---|---|---|---|
| EMC (%) | 2–3 | 4 | 6 | 7–8 | 9–10 | 10–11 | 12–13 | 15–16 | 20–21 |

Worked example E: a store at 15 °C and 85% outside-air humidity will bring wood to between 15–16% (80% RH) and 20–21% (90% RH), about 18%, so stacked firewood in an open shed cannot dry below that and needs partial heat or a roof and wind rather than waiting. Heated indoor air at 20 °C and 50% RH gives EMC 9–10%, which is why wood dried beside a stove for several days can drop well below the 20% burn guide.
**7.6 Timber and mould limits (rule)**: keep wood below 20% (dry basis), and keep indoor surfaces below 78% RH at room temperature (80% is used by some; the lower figure is chosen). Surface RH = 100·es(Td)/es(Ts) (use Table 1 backwards: if wall temperature is below Td, RH ≥ 100%).
**7.7 Firewood**: guidance of "under 20%" and "six months for green wood" was found in extension sources (Cornell, UNH, UMD, s20); times depend on species, splitting size and climate, and were not tested here for maritime conditions. In a 90% RH climate the target is not reachable outdoors (7.5); move the wood to an airy roof for the last stage, or dry beside a stove.
**7.8 Conversions**: °F = °C×9/5 + 32. 1 hPa = 100 Pa. hPa×0.0145 = psi (planning). Dry-basis % = wet-basis %/(1 − wet-basis fraction): 16.7% wet = 20% dry (script).

## 8. Procedure — room and store drying survey (steps)
1. Measure T indoors and outdoors; estimate Td by 5.2. Record every morning for a week in a notebook (form in s18).
2. Walk the building with the Td number: touch every cold surface (window, wall corner, pipe); any below Td is wet or will be.
3. Decide cause: moisture source (cooking, washing, breath, wet clothes, damp ground) or cold surface (little insulation, thermal bridge). List both.
4. Cut moisture first: lid pans, dry clothes outdoors under cover or in a vented drying room, cover bare soil in the floor space with stone or gravel, drain roof water away from walls by 2 m or more (ASSUMED, no source).
5. Raise surface temperatures: fill air gaps in walls with dry insulating fill, hang hides, felt or boards over cold corners with a 20–30 mm air gap, close glass with shutters at night.
6. Vent at the high and low points; keep fresh dry air entering low and humid air leaving high; adjust until the colder surfaces are above Td +2 °C and above the 78% surface RH condition.
7. Dry clothing at the stove/rack with venting (5.5), checking weight (5.4) every few hours until stable.
8. Store food and tools raised (5.6); coat steel tools with oil, tallow or wax (not tested here).
9. Re-measure; repeat weekly for a month, then monthly.

## 9. Drawings
Figure B04-F01 (development/illustrations/B04/B04-F01-dewpoint-wall-section.svg): section of a room wall showing air temperature, wall surface temperature and dew point, parts numbered 1–6, not to scale, dimensions given as the example values only.

## 10. Measurements, tolerances and logs
Temperature ±1 °C is enough for use with these tables. Weighing ±0.01 kg on samples over 0.5 kg gives ±2% on moisture content. Dew-point glass ±1–2 °C (UNTESTED). A moisture meter, if available, should be checked against the weighing method on at least two samples.

## 11. Inspection and tests
- Cold-surface test: dry a glass with a cloth, hold it against a wall 1 min; if misted, the wall is below Td.
- Weighing test (5.4) for any stored material, weekly.
- Sniff and look: musty smell, black or green spots on cold corners, white fur on bread or leather.
- Tool test: a shiny steel blade left in the room for 3 days; any rust spots show the surface Td problem is serious.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Walls wet at cold corners only | surface below Td | s8 step 5, insulate and warm |
| Everything damp, all surfaces | too much moisture inside | s8 step 4, ventilate, cover |
| Clothes stall at damp | sealed room | open both vents (7.4) |
| Firewood not below 20% after a year | EMC too high outdoors | dry in heated space (7.5) |
| Mould returns after cleaning | moisture source unfixed | find source, not scrub |
| Rust within days | salt, humidity, no oil | s16 (salt chapter, proposed) |

## 13. Maintenance
Weekly: weigh samples, wipe condensation from sills, clear vents. Monthly: check roof, gutters, stone floor; check thatch or wood framing for soft spots (screwdriver, awl test). Seasonal: re-check insulation in cold corners. Fuel moisture: A04 heat-treatment chapter assumes air-dry charcoal; damp charcoal gives lower heat and more smoke (UNVERIFIED).

## 14. Resource use
Drying 1.7 kg of water needs about 1.7 kg×2,260 kJ/kg ≈ 3.8 MJ of heat to evaporate it (latent heat 2,260 kJ/kg at 100 °C, textbook figure, UNVERIFIED citation; slightly higher near 20 °C), i.e. about the heat of 0.3 kg of dry wood at 13–15 MJ/kg if burned at 100% efficiency; in a real stove with most heat lost, 3–5 times that, so budget about 1–1.5 kg of dry wood per 1.7 kg of water removed (ASSUMED stove efficiency 20–30%). Arithmetic: 3.84 MJ / 14 MJ/kg = 0.27 kg; ×4 = 1.1 kg (script). Air-drying costs no fuel but is limited by EMC (7.5).

## 15. Environmental limits
Table values apply near sea level. Salt-laden air (within about 1 km of the coast) keeps salt on materials that holds water at lower RH; salt-contaminated cloth and wood stay damp even in drier air (qualitative, UNVERIFIED, to be treated in the proposed salt chapter). EMC values change with temperature by a few percent; the extension table ignores it.

## 16. Risks and hazards
Mould spores, especially from large masses of black or green growth, may cause respiratory problems, asthma attacks and infections in vulnerable people; wear a damp cloth over mouth and nose, work outdoors where possible, do not sweep dry, and keep children, pregnant people, those with lung disease or weak immunity out. Take medical advice for symptoms (UNVERIFIED, no specialist review). Fire risk: cloth near a stove; never dry clothes over an unattended open fire. Carbon monoxide: closed room plus fire; vent as in 7.4 (see A01). Do not eat food with visible mould except hard dry cheese-type exceptions known to the community; discard soft or wet moulded foods (UNVERIFIED, no food-safety source read).

## 17. Notes on checks
Script check summary: es(0)=6.11, es(20)=23.33 hPa; Td at 100% RH returns T; AH(20,100)=17.2 g/m³; Worked D room figure 103 g (script); vent swing 4.24 g/m³ and 401 m³ (script); fuel 3.84 MJ, 0.27 kg wood at 100%, 1.1 kg at 25% efficiency. An earlier line in this draft carried a wrong swing figure and was corrected before commit (C-B04-1).

## 18. Paper forms
Daily humidity log: columns date | time | outdoor T | indoor T | Td (glass) | cold surface wet? (Y/N) | sample weight | notes. Ruled by hand.

## 19. Cross-references
See header; plus A01 combustion and ventilation guidance (unverified), A06 timber decay limits, A04 hand-tool storage, proposed B04 salt/corrosion chapter, C09 flooding (water-soaked stores).

## 20. Sources and verification status
Search excerpts only, retrieved 2026-12-04 (full pages not read; not independently confirmed):
- S1 Magnus constants 6.1094, 17.625, 243.04 (Alduchov and Eskridge 1996 form): OSTI record 548871 excerpt; kiloelectronics.com, coolconversion.com (secondary). Level: secondary, formula-checked by calculation.
- S2 Wood EMC versus RH table: Oregon State University Extension, EM 8600 "Wood and Moisture Relationships" (excerpt). Level: secondary; temperature dependence not covered; FPL data (Glass 2014, USDA Treesearch 45677) exist but were not opened.
- S3 Mould limits on wood 78% RH at 20–25 °C rising to 90% at 5 °C: abstract of a building-materials mould study (ResearchGate listing, authors not recorded in this run). Also "mould cannot be supported below 20% wood moisture" from a WWPA "Mold, Housing & Wood" PDF excerpt, and decay needing 20% or more from a conservation guide excerpt (cool.culturalheritage.org). Level: secondary excerpts; basis of % not stated.
- S4 Firewood below 20%, six months: Cornell Cooperative Extension (Warren Co.), UNH Extension, UMD FS-1074 (excerpts).
Unverified: latent heat of vaporisation, stove efficiency, boiling point vs altitude, safe clearance, wick psychrometer behaviour, food-safety statements, salt effects. No field test; no specialist review; no print proof.
