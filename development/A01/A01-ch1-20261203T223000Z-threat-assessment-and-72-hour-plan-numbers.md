# A01 Chapter 1 development increment — Threat assessment and the first 72 hours: ranking hazards, fallout and cold numbers, daylight, stay-or-go, supply days, watch rota, grab-bag mass, wildfire escape margin

> **NOT SPECIALIST-REVIEWED. NOT PHYSICALLY TESTED. NOT DRILLED BY A GROUP.**
> Verification label: **Draft; Calculation-checked by the author only** (script `review/calc/a01_threat_72h_checks.py`, output `review/calc/a01_threat_72h_checks.out.txt`, 0 failures). Four inputs are **Source-supported at excerpt level only** (search excerpts read 2026-12-03, full documents not read): the fallout decay law and 7–10 rule (HHS REMM, DHS, OSHA excerpts), the wind-chill formula (US National Weather Service excerpt), Health Canada's "risk rises below wind chill −27" statement, and the four-times-flame-height safety-zone separation (Butler and Cohen 1998, through a 2014 review excerpt). Everything else (shielding thicknesses, frostbite time bands, walking energy, food and wood energy, idle fuel flow, the go/stay margin, the hazard bands) is the author's recollection or teaching rule and is listed as **UNVERIFIED** in section 20. Radiation content is **protective only** (shelter, time, distance, decontamination); there is no weapon content.

Supplements, and does not replace, original Vol 1 Chapter 1 "Threat Assessment and the First 72 Hours" (retained unchanged; "O§" below means a section of it). Where this chapter and a local emergency authority, a radio instruction or a trained instructor disagree, follow the authority or instructor.

Companion increments: cold-refuge heat budget (A01 stage 01), fuel and firewood (A01 Ch3), stove, chimney and carbon monoxide (A01 Ch3), first aid and trauma numbers (A01 Ch4), water and sanitation increments. Later A01 chapters (food procurement; navigation and the first 90 days) are not yet written and are cross-referenced only by title.

---

## 1. Purpose

The original chapter gives a sound order of actions: stop and think, scan eight hazard classes, rank them by "what kills fastest", then follow an hour-by-hour plan. It does not say *how* to rank when five things are wrong at once, *how fast* fallout radiation falls, *how cold the air feels* at a given wind, *how many hours of daylight* there are, *whether a walk of a given length fits in a December day*, *how many days a stock will last*, *how many people a night watch needs*, *whether the grab bag is too heavy*, or *how much margin* is enough when a fire is approaching. This increment supplies those numbers and the decision rules built on them, each with a formula, a worked example and a table that works on paper. It also adds a one-page 72-hour chart and three figures.

## 2. Principles

1. **Rank by time to harm first.** The first hour is spent on whatever can hurt someone within the hour (fire, gas, carbon monoxide, bleeding, drowning). Cold, thirst and hunger come next in that order because their clocks are hours, days and weeks. Section 9.1 shows why a product score is unsafe and a lexicographic order is not.
2. **Hazards are parallel, not serial.** Rank them, then assign them to people. One person fighting one hazard while three stand idle is a planning failure (section 6, F10).
3. **Stay is the default; leaving needs arithmetic.** Section 9.6 turns "stay or go" into two checks, daylight and supplies, that can be done by anyone on paper.
4. **Fallout is a time problem.** Protection is mass between you and the outside, plus time (section 9.2). Nothing in this chapter needs a detector, but a detector changes the decision, and the chapter says how.
5. **Wind multiplies cold.** The danger in an Alberta winter is air temperature and wind together (section 9.3).
6. **Numbers are planning aids.** Use ranges, re-check after every change, and write decisions and reasons in the logbook (section 17).
7. **No heroics.** Do not enter a burning building, cross unknown ice, or move at night "to get it over with". A second casualty helps nobody.

## 3. Prerequisites

Read O§1–3 first. Be able to: read a clock and a thermometer; do multiplication, division and percentages; use a calculator or work by hand with the tables below; find north with the sun and a compass; and have practised the five-minute checklist (O§10A) once. If radiation is a concern for your situation, read O§2.4 and sections 9.2 and 15 of this chapter before an emergency, not during one.

## 4. Materials, tools and how to make them

### 4.1 Standard conditions (manufactured goods available)
Wall clock or watch (wind-up or battery with spares); outdoor thermometer; handheld anemometer or a wind-speed card (4.2); weather radio (battery or crank); notebook and pencils (pencil works in the cold; most pens do not); this chapter's tables printed; whistle; headlamp; a radiation meter only if the household already owns one (it is not required and is not recommended as a purchase to replace shelter).

### 4.2 Resource-constrained (some items; substitute the rest)
| Need | Substitute | How to make it |
|---|---|---|
| Wind speed | Beaufort-style observations | Calm: smoke rises straight (under 2 km/h). Light: you feel wind on the face, leaves rustle (about 6–11 km/h). Moderate: dust and small branches move, flags extend (about 20–28 km/h). Strong: whole small trees sway, walking is hard (about 39–49 km/h). Treat the bands as ±30 % (UNVERIFIED) |
| Thermometer | None; use the "hair-and-eyelash rule" only as a warning | Nostril hairs freezing on breathing is a rough sign of about −15 °C or colder. This is anecdotal and UNVERIFIED; do not use it to decide a frostbite risk (section 9.3) |
| Notebook | Paper from books, cardboard, a whitewashed board | Pencil or charcoal. Keep it dry and in a sealed bag |
| Clock | Sun and shadow | A shadow-stick (gnomon) points north at local solar noon; mark the shortest shadow (A01 navigation chapter, not yet written) |
| Dividers/ruler for map work | A straight stick marked by a scale | Cut and notch to the map scale |
| Weather radio | Any radio; battery-free crystal set (A04 volume, not yet integrated) | See A04 for construction; **no construction detail here** |

### 4.3 Emergency and last-resort tools
- **Paper tables.** If this chapter is available only on paper, copy the three most important tables (9.2 fallout fractions, 9.3 wind chill, 9.8 watch rota) onto a card and keep it with the grab bag.
- **Counting by hand.** The arithmetic in section 9 is built to be done with a stub of pencil on cardboard: multiplication, division, powers by repeated multiplication (a table of 7, 49 and 343 gives the 7–10 rule with no calculator).
- **No instrument, no problem for decisions that matter in the first hour.** The first-hour decisions rest on sight, smell and sound, not instruments.

## 5. Substitutions that must not be made
1. **No waiting for certainty.** Do not wait for confirmation of the cause (an attack, an accident, a storm) before acting on a visible hazard. Act on the hazard in front of you.
2. **No fire, flame, spark or switch near a suspected gas leak**, including a lighter to "check" or a phone to call (O§2.3).
3. **No "salt, alcohol or soda" in place of water** to hydrate (O§3).
4. **No wet cotton as insulation** (O§2.5).
5. **No travel on unknown ice** as a shortcut in the first 72 hours (O§4.1; ice thickness numbers are in the B01 volume and are not repeated here).
6. **No product-score ranking of hazards** (section 9.1); it can rank a bleeding casualty below an uncomfortable night.
7. **No fallout "cures".** There is no supplement or food that substitutes for shelter and decontamination. Do not take potassium iodide unless a public-health authority instructs it (it protects the thyroid against radioactive iodine only; dose and eligibility are for authorities and clinicians).
8. **No improvised respirator promises.** A wet cloth over the nose and mouth is not a filter for fine smoke (O§2.6, marked uncertain in the original).

## 6. Steps: the first hour and the first day (ties to F10 and F13)

**Standard condition (power and communications partly available, gear present):**
1. S.T.O.P. (O§2.1): stop, five slow breaths (4 s in, 4 s hold, 6 s out = 70 s), observe, plan the next 30 minutes aloud. Time: about 2 minutes.
2. Scan with the eight questions (O§2.2). Write every YES on paper.
3. Rank by *time to harm* using the bands in Table 1 (section 9.1), then by severity, then by how many people are affected.
4. Assign hazards to people (band 5 first). Count heads and write names.
5. Put on weather-appropriate clothes before going out to check anything; check on the way out that the door can be re-entered.
6. Re-scan at hour 6, hour 24, hour 48 and after any change (F10 step 4, F13).
7. Follow the hour-by-hour plan in O§3 and the timeline in F13.

**Resource-constrained condition (partial gear, one or two adults, children or elders present):**
1. Do steps 1–3 above but write less: only band-5 and band-4 hazards.
2. Do the headcount first; give each child and elder a *job and a buddy* (O§6).
3. Heat the smallest room (A01 Ch2); the watch rota (section 9.8) is two people for two nights, then three if a third adult can be trained.
4. Skip the walk-around until you have light and a partner.

**Emergency condition (injuries, heavy smoke, flood or fire close, little time):**
1. Move people from danger first: out of the building if it smells of gas or smoke, up and out of low ground if water is rising, to the best cover if the sky flashes or a blast is heard (O§2.4).
2. Stop life-threatening bleeding before anything else (A01 Ch4, F06).
3. Take the grab bag, a light and a blanket. Do not return for belongings.
4. Meet at a pre-agreed place (section 17, form B) and count again.

**Last-resort condition (no gear, no shelter, the cold or fire is imminent):**
1. Get out of the wind. A hollow, the lee side of a building or a drift gives a large effect (wind chill, Table 4).
2. Insulate from the ground first (O§3 hour 1–3: at least 10 cm of material under you).
3. Keep moving only enough to stay warm without sweating; avoid sitting still on bare snow.
4. If a fire is approaching and you cannot outrun it: go to the nearest bare ground, gravel, a ploughed field, a burned area or water (O§2.6; section 9.10 gives the arithmetic).

## 7. Drawings
- **A01-F10** First-hour triage flow (stop, scan, rank, act, re-scan) — `development/illustrations/A01/A01-F10-first-hour-triage-flow.svg`. Drawn to be copied by hand onto one card.
- **A01-F11** Fallout dose-rate decay on a log-log grid with the 7–10 rule points and the 24–48 h shelter bands — `A01-F11-fallout-decay-curve.svg`.
- **A01-F12** Wind-chill chart: four wind speeds, the −27 and −40 lines — `A01-F12-wind-chill-chart.svg`.
- **A01-F13** The 72-hour plan on one page (bars by task and hour) — `A01-F13-72-hour-plan-timeline.svg`.
All four are generated by `review/calc/a01_threat_72h_make_figures.py` from the same formulas as the checks, XML-valid, rendered and viewed; two layout fixes were made after the first render (label overlaps in F11 and F12). Not print-proofed; not drawn to a physical scale (the charts have labelled axes).

## 8. Measurements
Record in the logbook (section 17): date and time (24 h clock); air temperature at 1.5 m, in the shade, away from walls; wind estimate (calm/light/moderate/strong or km/h); sky and pressure trend if a barometer exists; number of people, injuries and sick; litres of water by source; kcal of food; kilograms of fuel by type; hours of daylight remaining; for radiation, only if a meter exists: reading, time of reading, location and whether indoors (to scale with section 9.2); number of hours since the suspected event.
**Time since the event is the most important number in fallout work.** If you do not know when the burst occurred, write "unknown" and use the 24 h minimum (O§2.4).

## 9. Formulas, worked examples and tables

### 9.1 Ranking hazards: bands, severity, spread (script T1)
Time-to-harm bands (this chapter's teaching rule, UNVERIFIED as a standard): **band 5**: harm within 1 hour; **band 4**: within 6 hours; **band 3**: within 24 hours; **band 2**: within 3 days; **band 1**: longer.
Severity 1–5 (5 = death or permanent injury likely). Spread 1–3 (1 = one person, 2 = household, 3 = many).

**Rule (adopted):** sort by band (high first), then severity, then spread.
**Rule (rejected):** product score = severity × band × spread. The script shows why: a bleeding casualty (severity 5, band 5, spread 1) scores 25, one point above "strangers approaching" (3 × 4 × 2 = 24) and far below a cold night (60). A product score confuses "how bad" with "how soon".

**Table 1. Worked example (eight hazards found in the first scan)**
| Rank | Hazard | Band | Severity | Spread | Action owner (example) |
|---|---|---|---|---|---|
| 1 | House fire, spreading | 5 | 5 | 3 | all: leave, close door |
| 2 | Gas smell in house | 5 | 5 | 3 | all: leave, no switches |
| 3 | Carbon monoxide from improvised heater | 5 | 5 | 3 | all: fresh air, heater off |
| 4 | Bleeding casualty | 5 | 5 | 1 | trained person: pressure/tourniquet (A01 Ch4, F06) |
| 5 | −30 °C night, no heat | 4 | 5 | 3 | one person: refuge room (A01 Ch2) |
| 6 | Strangers approaching | 4 | 3 | 2 | coordinator: calm, hands visible, in daylight (O§6; Vol 8 Ch4) |
| 7 | Contaminated tap water | 2 | 3 | 3 | water lead (water chapter) |
| 8 | Food running out (5 days stock) | 1 | 4 | 3 | inventory lead (section 9.7) |
*Script T1: top four are all band 5; the bleeding casualty is in the top four.*

### 9.2 Fallout: decay, scaling readings, shelter time, shielding (script T2; protective only)
**Law (Source-supported at excerpt level; HHS REMM, DHS, OSHA):** gamma dose rate from fresh fission-product fallout, **R(t) = R₁ · t^−1.2**, with *t* in hours since the burst and R₁ the rate at 1 hour. **7–10 rule:** every sevenfold increase in time cuts the rate by about tenfold (7 h → 10 %, 49 h → 1 %, 343 h ≈ 14 days → 0.1 %).
Limits: the law is a good approximation from about an hour to a few months for *fresh* fallout; rain, wind, decontamination and local deposition change the real rate; it describes rate, not dose; it says nothing about ingestion or inhalation.

**Table 2. Fraction of the 1-hour rate (script T2)**
| Hours after burst | 0.5 | 1 | 2 | 3 | 4 | 6 | 7 | 12 | 24 | 48 | 49 | 72 | 168 | 343 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Percent of the 1 h rate | 230 | 100 | 43.5 | 26.8 | 18.9 | 11.6 | 9.7 | 5.1 | 2.2 | 0.96 | 0.94 | 0.59 | 0.21 | 0.09 |
(The 0.5 h value is outside the law's range; shown only for completeness.)

**Scaling a reading to the 1-hour value.** R₁ = R(t) · t^1.2. *Worked example:* a meter outdoors reads 20 units/h at t = 10 h → R₁ = 20 × 10^1.2 = 317 units/h; expected 3.0 units/h at 48 h and 1.3 at 96 h (script).
**Time to fall to a fraction f:** t = f^(−1/1.2). f = 0.5: 1.8 h; 0.1: 6.8 h; 0.01: 46 h (1.9 days); 0.001: 316 h (13 days).

**Dose accumulated between t₁ and t₂ (outdoor rate):** D = 5 · R₁ · (t₁^−0.2 − t₂^−0.2). Share of the dose from hour 1 to day 14 (script): hours 1–24: 68 %; 24–48: 10 %; 48–72: 5 %; 72–336: 16 %; hours 4–24: 33 %. **Meaning:** most of the dose is delivered early, so shelter in the first day gives the biggest saving; the first 24 hours of the original's advice is where the arithmetic says it matters. Dividing by a protection factor (below) gives the dose to someone sheltered.

**Shielding (UNVERIFIED rule of thumb, mass-thickness).** Take the half-value layer as about 14 g/cm² (140 kg/m²). HVL = 14 / ρ in cm (ρ in g/cm³). Protection factor PF = 2^(x/HVL). The script table:
| Material (ρ) | HVL cm | Thickness for PF 10 (cm) | PF at 30 cm |
|---|---|---|---|
| Concrete (2.3) | 6.1 | 20 | 30 |
| Brick (1.8) | 7.8 | 26 | 15 |
| Packed earth (1.6) | 8.8 | 29 | 11 |
| Water (1.0) | 14 | 46 | 4.4 |
| Dry wood (0.5) | 28 | 93 | 2.1 |
| Loose snow (0.1) | 140 | 465 | 1.2 |
**Cap: do not credit any PF above 100 in planning** (openings, corners, roof skyshine and imperfect geometry). The best practical shelters are a basement centre, then a room with no outside walls on a middle floor of a large building (O§2.4). **Decontamination:** remove outer clothing (outer layers go outdoors, sealed in a bag away from the living area), wash skin and hair with soap and water, no scrubbing and no conditioner (O§2.4). **Do not** use these figures to decide when an exposed person is "safe": that is for health authorities.
*Worked example (paper).* A household in a basement has 30 cm of earth above part of the ceiling: PF ≈ 11 by the rule, capped at 100: 11. Dose inside for hours 4–24 = 33 % of the 1 h–14 d dose / 11 = 3 % of that dose, plus whatever leaks in. A room with only 2 cm of wood overhead gets almost nothing from the rule (PF 1.05) and is not a shelter.

### 9.3 Wind chill and frostbite (script T3)
**Formula (metric; Environment Canada form, checked against the NWS imperial form):** WC = 13.12 + 0.6215 T − 11.37 V^0.16 + 0.3965 T V^0.16, T in °C, V in km/h (10 m wind; for a person at 1.5 m reduce V by about a third, UNVERIFIED). The script confirms it agrees with the imperial formula (NWS excerpt) to 0.05 °C over T −5 to −40 °C and V 10–70 km/h. Valid for V above about 5 km/h and for exposed skin; wind chill does not cool objects below the air temperature, and it does not change the temperature a vehicle, pipe or water body reaches.
*Hand-worked example.* T = −20, V = 30: V^0.16 = e^(0.16 × ln 30) = 1.723. WC = 13.12 − 12.43 − 19.59 − 13.66 = **−32.6 °C** (script: −32.57).

**Table 3. Wind chill (°C), script T3**
| T (°C) \ V (km/h) | 10 | 20 | 30 | 50 | 70 |
|---|---|---|---|---|---|
| −5 | −9 | −12 | −13 | −15 | −16 |
| −10 | −15 | −18 | −20 | −22 | −23 |
| −15 | −21 | −24 | −26 | −29 | −30 |
| −20 | −27 | −31 | −33 | −35 | −37 |
| −25 | −33 | −37 | −39 | −42 | −44 |
| −30 | −39 | −43 | −46 | −49 | −51 |
| −35 | −45 | −49 | −52 | −56 | −59 |
| −40 | −51 | −56 | −59 | −63 | −66 |

**Air temperature at which wind chill reaches the two thresholds (script):** wind chill −27 occurs at −19.8 °C air (10 km/h), −17.2 (20), −15.7 (30), −13.8 (50). Wind chill −40 occurs at −30.7 °C air (10 km/h), −27.5 (20), −25.7 (30), −23.4 (50).
**Thresholds.** Health Canada (excerpt): the risk of windburn and frostbite increases below wind chill −27. The time bands used in Canadian forecasts (about 10–30 min at −28 to −39, 5–10 min at −40 to −47, 2–5 min at −48 to −54, under 2 min colder) are recalled by the author and **UNVERIFIED** this run; they agree with the original's "under 10 minutes below about −40" (O§2.5). Use them as a warning, not as a guarantee, and use the *face-check* buddy system (O§4.1: check each other's faces every 20–30 minutes in the cold; white, waxy patches mean stop and shelter).

### 9.4 Flash-to-bang and storm distance (script T4)
Sound speed c = 331.3 + 0.606 T m/s (T in °C; standard physics, not re-read). Distance = c × seconds between flash and thunder. At 20 °C: 343 m/s (2.9 s per km); at −20 °C: 319 m/s (3.1 s per km). The rule "km = seconds ÷ 3" overestimates distance by about 4 % at −20 °C. *Worked example:* 12 s at 20 °C → 12 × 343 = 4.1 km. **Shelter rule (UNVERIFIED teaching rule, 30-30):** go indoors if flash-to-bang is under 30 s (about 10 km) and stay in for 30 minutes after the last thunder. The same flash-to-bang idea tells you how far away a large, sudden blast or fire was, but for any suspected nuclear event the action is to take cover and shelter at once (O§2.4), not to measure.

### 9.5 Daylight and planning hours (script T5)
Day length at latitude φ, day of year N: declination δ = 23.44° · cos(2π (N − 172)/365); cos H = (sin(−0.833°) − sin φ sin δ) / (cos φ cos δ); hours of daylight = 2H/15 (H in degrees; −0.833° includes refraction and the sun's radius).
**Table 5. Daylight at 53.5° N (central Alberta), script T5**
| Date | 1 Oct | 1 Nov | 1 Dec | 21 Dec | 15 Jan | 15 Feb | 21 Jun |
|---|---|---|---|---|---|---|---|
| Daylight h | 11.4 | 9.3 | 7.8 | 7.5 | 8.0 | 9.7 | 17.0 |
| Dark h | 12.6 | 14.7 | 16.2 | 16.5 | 16.0 | 14.3 | 7.0 |
*Hand check (21 Dec):* cos H = (−0.0145 + 0.3198)/(0.5948 × 0.9175) = 0.5594 → H = 55.99° → 7.47 h. The original's "about 7–8 hours" in December is consistent (7.8 h on 1 Dec, 7.5 h on 21 Dec, 8.0 h on 15 Jan). Twilight adds some usable light but is not counted. Almanac values for a named town were not read; the formula ignores elevation, terrain shading and weather.

### 9.6 Stay or go: daylight range and energy (script T6)
**Rule A (daylight).** Usable distance in one day = (daylight hours − 1.5 h kept for shelter and fire) × speed. Speeds (UNVERIFIED planning values): cleared road, packed snow 4.5 km/h; road with 15 cm loose snow 3.0; field with 30 cm snow, no snowshoes 1.8; bush with 40 cm snow 1.2; snowshoes in 30 cm powder 2.5.
**Table 6. Usable km on 21 Dec (7.47 h daylight)**
| Terrain | km/h | Usable km |
|---|---|---|
| Cleared road, packed snow | 4.5 | 26.9 |
| Road, loose 15 cm snow | 3.0 | 17.9 |
| Field, 30 cm snow, no snowshoes | 1.8 | 10.7 |
| Bush, 40 cm snow | 1.2 | 7.2 |
| Snowshoes, 30 cm powder | 2.5 | 14.9 |
**Rule B (energy).** E (kcal) = (body mass + load) × 0.7 kcal/(kg·km) × snow multiplier × distance (0.7 is about 3.5 METs at 5 km/h; UNVERIFIED). *Worked example:* 75 kg + 10 kg load, 15 km, multiplier 1.8 → 85 × 0.7 × 1.8 × 15 = **1,606 kcal** (script). 5 km at 1.0: 297 kcal; 10 km at 1.5: 892; 20 km at 2.5: 2,975.
**Rule C (decision).** Go only if (1) the whole trip fits in the daylight by Rule A *with the shelter margin*, or you carry shelter-building tools and a fire kit and have decided to sleep out (O§2.7), and (2) the destination has something you lack and (3) days of supply on the trip (section 9.7) exceed trip days + 1. *Worked example:* 20 km at 3 km/h = 6.7 h walking + 1.5 h = 8.2 h; daylight 7.5 h; **does not fit**, so either do not go or plan an overnight with shelter kit. Write the reasons and the time to revisit in the logbook (O§3, hour 48–72).

### 9.7 Days of supply, snow-melting energy, perishables (script T7)
**Days of supply** = stock ÷ (people × daily use). Worked: 220 L (180 L from a hot-water tank, 40 L stored) for 4 people at 3 L/day each = 18.3 days; at 2 L/day, 27.5 days. Food: 60,000 kcal for 4 at 2,500 kcal/day = 6.0 days; at 2,000, 7.5; at 3,500 (hard cold work, O§3 gives 3,000–4,000, uncertain), 4.3 days. The **limiting resource sets the plan**: write each essential's days on one line and plan around the smallest.
**Energy to melt snow.** Q = −T_snow × c_ice + L_f + c_w × T_final with c_ice = 2.09, L_f = 334, c_w = 4.186 (kJ/kg and kJ/kg·K; standard values, not re-read). From −20 °C to 20 °C: 459.5 kJ/kg; to 100 °C: 794.4 kJ/kg. With dry wood at 15 MJ/kg (UNVERIFIED; A01 fuel chapter) and system efficiency η: kg wood per litre boiled from −20 °C snow = 0.794/(15 η) → 0.53 kg (η 0.10, open fire), 0.35 kg (0.15), 0.18 kg (0.30, closed stove). 12 L/day (four people at 3 L) = 6.4, 4.2 or 2.1 kg wood per day. Snow at 10:1 means 120 L of loose snow, about 12 buckets, per day. **Use the water in the house first (O§3 hour 3–6) because melting costs fuel.**
**Freezer and refrigerator (original, repeated):** a full closed freezer holds temperature about 48 h, half-full about 24 h (UNVERIFIED this run; the commonly published figures, and consistent with O§3 hour 12–24). In an Alberta winter, outdoor storage beats a dead freezer but must be animal-proof.

### 9.8 Watch rota (script T8)
Dark hours at the winter solstice: 16.5. With 2-hour watches, 9 watches cover the night (rounded up). For n people sharing equally, each does 9/n watches and gets a longest unbroken sleep of (n − 1) × 2 h.
**Table 7. Rota for a December night**
| n people | Watches each | Longest unbroken sleep (h) | Meets 4 h block? |
|---|---|---|---|
| 2 | 4.5 | 2 | No |
| 3 | 3.0 | 4 | Yes |
| 4 | 2.2 | 6 | Yes |
| 5 | 1.8 | 8 | Yes |
| 6 | 1.5 | 10 | Yes |
| 8 | 1.1 | 14 | Yes |
*Reading:* two people cannot hold a 2-hour rota for 16.5 hours without wrecking sleep. Options: three or more on the rota (train a teenager under supervision, UNVERIFIED age guidance: use judgement), one-hour check intervals instead of continuous watch once the refuge is stable (stove burn time known, no CO symptoms, A01 Ch3), and a fire/CO alarm as a back-up. The "4 h block" is a rule of thumb for functional sleep (UNVERIFIED). For n = 4, each person spends 27 % of the dark hours on watch.

### 9.9 Grab bag mass (script T9)
Original: pack about 10–15 % of body weight (O§5). Itemised winter list used (masses assumed; weigh your own): spare warm layers, hat and mitts 1.8 kg; winter synthetic sleeping bag 2.0; tarp 3 × 4 m plus 15 m cord 1.2; water bottle 1.5 L, full, 1.7; pot and cup 0.45; water treatment 0.2; fire kit 0.25; knife and folding saw 0.6; first aid and medicines 0.7; headlamp and cells 0.25; signals, map, compass, pencil 0.3; hygiene and trowel 0.4; papers 0.1 = **9.95 kg**. Food for 3 days at 2,500 kcal/day (7,500 kcal) at a weighted 4.56 kcal/g (nuts 6.0, cheese 4.0, oats 3.8, dried fruit 3.2, chocolate 5.3, jerky 3.5; assumed) = **1.64 kg**. Total **11.6 kg**. This is within 15 % of body weight only for a person of **77 kg or more** (70 kg: 16.6 %; 55 kg: 21 %).
**Implication:** the original's "10–15 %" does not hold for the winter list for lighter adults. Fixes: share the load among adults (one sleeping bag per person but one tarp, pot and saw per group), drop the tarp if shelter is guaranteed, carry food for 2 days plus a cache, or accept a heavier pack for a shorter, planned move. Children carry little. Logged as correction proposal C-A01-72-1 (additive, assumed masses).

### 9.10 Wildfire: arrival time, margin and safety zone (script T10)
**Arrival time** of the fire front = distance ÷ fire speed. **Margin ratio** = (fire arrival time) ÷ (your time to reach safe ground). **Rule (UNVERIFIED teaching rule): go now if the ratio is 2 or more; below 2, go to the best bare ground or water within your reach first, not to the farther "better" place.** Fire speeds of 1–6 km/h in wind are an order of magnitude (O§2.6 says "several km per hour").
**Table 8. Worked cases**
| Fire distance | Fire speed | Safe ground | Your speed | Fire arrives | You need | Ratio | Action |
|---|---|---|---|---|---|---|---|
| 4 km | 3 km/h | 3 km | 4 km/h | 1.33 h | 0.75 h | 1.8 | Too tight: nearest bare ground |
| 4 km | 6 km/h | 3 km | 4 km/h | 0.67 h | 0.75 h | 0.9 | Too tight |
| 2 km | 3 km/h | 3 km | 2.5 km/h | 0.67 h | 1.20 h | 0.6 | Too tight: stay and use nearest refuge |
| 8 km | 5 km/h | 3 km | 4 km/h | 1.60 h | 0.75 h | 2.1 | Go now |
**Safety zone (Source-supported at excerpt level; Butler and Cohen 1998 via a 2014 review):** keep at least 4 times the flame height between you and flames. Flame height 1 m → 4 m; 3 m → 12 m; 10 m → 40 m; 30 m (crown fire) → 120 m. A bare circle for people and gear with separation s needs diameter about 2s + 4 m: 12 m, 28 m, 84 m, 244 m. Note this is a *firefighter* research rule for radiant heat; for the public it sets how far a refuge must be from fuel, not a promise of survival. Do not rely on any refuge you have not looked at in daylight.

### 9.11 Stranded vehicle (script T11)
Idle fuel flow 0.8–1.5 L/h (UNVERIFIED; depends on engine and accessories). Running the engine 10 minutes per hour uses flow ÷ 6 per hour: 0.13–0.25 L/h, i.e. 3.2–6 L per 24 h. A 40 L tank with a quarter kept in reserve lasts 120–225 h at this schedule. Run the engine only with the tailpipe and the area around it clear of snow and a window cracked (O§4.1), and never in an enclosed space. CO symptoms mean *get out and breathe fresh air now*; the CO arithmetic is in A01 Ch3 (stove, chimney and CO).

## 10. Inspection and tests
- **Printed tables:** every printed table must match the script output; re-run the script after any edit and compare the printed card to the output file.
- **Drill the five-minute checklist** (O§10A) with a timer and a mock hazard sheet: target under 5 minutes with eight questions answered.
- **Daylight check:** compare Table 5 with an almanac for your latitude when you can; difference over about 30 minutes means an error in your copy or a different latitude.
- **Wind speed card:** compare your estimate with an anemometer once, on a day with an instrument, and note your own bias.
- **Grab-bag weigh-in:** weigh the loaded pack on a bathroom or luggage scale twice a year and record the percentage of body weight.
- **Watch rota dry run:** practise one night with the real watches, noting where fatigue hits.
- **Fallout table re-derivation:** pencil-check three entries of Table 2 with only a table of 7, 49 and 343 hours and the 7–10 rule: 7 h 10 %, 49 h 1 %, 343 h 0.1 %. Disagreement beyond 10 % of the table value means the card was copied wrong.

## 11. Failure modes (table)
| # | Failure | Cause | Effect | Control |
|---|---|---|---|---|
| 1 | Hazards ranked by comfort or by loudest voice | No rule | Fire and CO ignored while someone argues about water | Table 1 rule, written list |
| 2 | Product score ranks bleeding below a cold night | Wrong ranking formula | Delayed first aid | Use lexicographic order (9.1) |
| 3 | Group waits for confirmation | Wish for certainty | Lost minutes in a fire or gas leak | Act on the visible hazard (5.1) |
| 4 | Early exit from fallout shelter | Boredom, thirst, no clock | Highest-rate period spent outdoors | Write "burst time unknown, stay 24 h" on the door; section 9.2 |
| 5 | Time since burst misjudged | No clock, wrong start | R₁ mis-scaled | Record time of flash or first report; use "unknown" and stay |
| 6 | Wind chill ignored | Only the thermometer read | Frostbite | Table 3, face-check buddy system |
| 7 | Long walk at a short day | No daylight arithmetic | Night in the open | Table 6, Rule C |
| 8 | Supply days counted only for water | One-line inventory | Fuel or food out first | One days-of-supply line per essential (9.7) |
| 9 | Two-person rota for three nights | Rota not computed | Exhaustion, mistakes | Table 7; one-hour checks when stable |
| 10 | Pack over 15 % of body weight | Not weighed | Dropped items, injury | 9.9 weigh-in |
| 11 | Flee to the far "better" place from a fire | Distance bias | Overrun | Margin ratio (9.10) |
| 12 | Printed card wrong | Hand copy errors | Wrong decisions | Check cards against the script output (10) |

## 12. Troubleshooting
- *We cannot agree what is most urgent:* write the eight hazards, give each a band, read the list aloud; the highest band acts first.
- *We have no idea when the event happened:* stay 24 h minimum; log the time you first learned of it.
- *The thermometer is gone:* estimate by what freezes (wet cloth, spit, water in an open pan); treat anything freezing quickly as under −10 °C and keep to the lowest-risk plan.
- *Someone wants to leave "to find help" at dusk:* run Rule A with tomorrow's daylight; show the numbers; propose a dawn departure with a partner and a plan (O§2.7).
- *Meter reads higher after rain:* rain can concentrate deposits at particular spots; stay inside, do not move to see for yourself.
- *The rota is breaking down:* lengthen the check interval only when the stove and CO alarm conditions in A01 Ch3 are met; otherwise add another adult.
- *Fire is closer than expected:* switch to the last-resort steps in section 6; do not return for belongings.

## 13. Maintenance
Replace the printed card when edited. Re-check the pack weight, food energy and expiry dates every six months. Update the logbook of the household's hazards each season (O§4): spring flood and wildfire, summer storm and smoke, autumn winter prep, winter cold. Check that the headlamp cells and radio batteries work. Practise the five-minute checklist yearly. Re-run the script (`review/calc/a01_threat_72h_checks.py`) if any constant changes.

## 14. Resource use
Paper and pencil: about 10 sheets a week for logbook and lists. Labour: the rota in 9.8 costs each person 27 % of the night at n = 4; planning the first hour takes 5 minutes; inventory takes about 2 hours for one person (O§3). Fuel: 2–6 kg of wood per day for water from snow (9.7) plus heating (A01 Ch2/Ch3). Vehicle idling: 3–6 L per day (9.11). Nothing here needs a manufactured part.

## 15. Environmental limits
**Cold:** below about −27 °C wind chill the face and fingers are at risk; below −40 °C the exposure time is short (9.3). **Daylight:** 7.5 h on 21 December; all trip planning in 9.6 shrinks accordingly. **Snow:** speeds in Table 6 are for settled snow; fresh deep powder is slower. **Fallout:** the decay law is for fresh fallout, rain and wind redistribute it, and it says nothing about contamination of water, food or skin. Do not use the table to approve leaving. **Fire:** safety zones need bare ground; forest, grass and brush are not refuges. **Ice:** thickness numbers belong to B01 (ice cover loads) and are not repeated here. **Altitude/boiling:** O§3 hour 3–6 gives 3 minutes above 2,000 m; see the A03/C-B09 items for the stricter figure.

## 16. Risks and consent
Risks: fire, gas explosion, carbon monoxide, frostbite and hypothermia, trauma, exposure to radiation, smoke inhalation, drowning on ice, exhaustion, panic, conflict with strangers. Consent and care: a person in a fallout shelter or a refuge may not be forced to stay if they have a medical emergency; a decision to leave is a risk the group accepts together after seeing the numbers. Children, older adults and people with chronic conditions have shorter clocks (cold, dehydration, medicines): note them on the people list (O§3 hour 6–12). Nothing in this chapter is medical advice; for dose or medication questions use A03 and a clinician when one is available.

## 17. Charts and forms (paper)
**Form A. Hazard list (first scan).** Columns: hazard; band 1–5; severity 1–5; spread 1–3; owner; action; done at (time).
**Form B. Meeting place and roles.** Meeting place A (outside, 50 m from house); place B (a neighbour's); coordinator; watch list; first-aid lead; water lead; fire lead.
**Form C. Days-of-supply line.** Essential | stock | people | use/day | days left | date checked. Lines: water, food, fuel, medicines, batteries, light.
**Form D. Watch log.** Time on/off, name, indoor temperature, CO check (A01 Ch3), stove status, unusual events.
**Form E. Fallout log (only if relevant).** Time of burst (or "unknown"), time shelter entered, readings with times, whether indoors or out, time shelter left, who went out, how they were decontaminated.
**Form F. Daylight and trip plan.** Date; daylight from Table 5; terrain; distance; speed; Rule A result; Rule B kcal; supply days; decision and reason; time to revisit.
**Card G. One-page 72-hour chart:** copy F13 by hand.

## 18. Cross-references
- Original Vol 1 Ch 1 (all sections; retained unchanged).
- A01 cold refuge heat budget (stage 01 increment) and F01–F02 for the heated room.
- A01 Ch3 fuel and firewood; stove, chimney and carbon monoxide (F03–F05).
- A01 Ch4 first aid and trauma (F06–F09): bleeding, burns, cold injury, CPR.
- A01 water and sanitation increments; A03 wound care and rehydration.
- A01 food procurement; A01 navigation and the first 90 days: **not yet written**, listed as open gaps.
- Vol 8 Ch4 (security), Vol 9 Ch6 (radiation cautions when handling salvage), B01 (ice loads), B09 items, C-series catastrophe volumes (not started; protective content only).

## 19. Sources and source status
Read 2026-12-03 as search excerpts only (full documents not read):
- Fallout decay law R(t) = R₁ t^−1.2 and the 7–10 rule: HHS Radiation Emergency Medical Management, "Nuclear Detonation-specific Emergency Response Recommendations" (remm.hhs.gov); DHS "Quick Reference Guide: Radiation Risk Information for Responders Following a Nuclear Detonation"; OSHA "Radiation Emergency Preparedness and Response — General Businesses"; FEMA "Planning Guidance for Response to a Nuclear Detonation" (May 2022) was seen as an excerpt on sheltering for up to 24 hours.
- Wind chill formula: US National Weather Service wind chill brochure, imperial form; Health Canada "It's Your Health: Cold extreme" (risk rises below −27). The Environment Canada text and its time bands were **not** read.
- Safety-zone separation of four times flame height: Butler and Cohen (1998) as quoted in Butler (2014), "Wildland firefighter safety zones: a review of past science and summary of future needs", and a USDA Forest Service RMRS 2010 note.
Not read: any Alberta Emergency Management Agency or Canadian federal civil-defence guidance; any shielding data table; almanac day lengths; any fuel-economy data; any sleep or watchkeeping literature; any text on walking energy or snow-walking speeds. **All of these constants are UNVERIFIED.**

## 20. Verification status and open items
**Label:** Draft; Calculation-checked by the author only; four inputs Source-supported at excerpt level; Not specialist-reviewed; not physically tested; not drilled.
**Calculation checks:** 0 failures, `review/calc/a01_threat_72h_checks.py` (output saved). During the run three of the author's own expected values were found wrong (a remembered wind-chill value, a remembered December day length and a mis-summed pack weight); each was recomputed by hand and the expectation corrected, and the result is recorded here so a later reader knows the checks are against hand calculation, not against remembered numbers. A second-person re-run has **not** been done.
**Open items:**
1. Primary-source check of the Environment Canada wind-chill time bands (X4 or a later run).
2. Shielding half-value thicknesses from a civil-defence source; the mass-thickness rule is a rough aid only.
3. Almanac check of daylight for Edmonton, Red Deer and Grande Prairie.
4. Walking speeds in snow, walking energy coefficient, idle fuel flow, wood energy and efficiency: all assumed.
5. Frozen-food holding times; 30-30 lightning rule; hazard band limits.
6. Specialist review: emergency management, radiological protection, wilderness medicine, wildfire safety.
7. Physical drill of the rota, the five-minute checklist and the grab-bag weigh-in with a real household.
8. Correction proposal C-A01-72-1 (grab bag 10–15 % does not hold for the winter list) and C-A01-72-2 (add the time-of-event note to the fallout paragraph of O§2.4): both open.
