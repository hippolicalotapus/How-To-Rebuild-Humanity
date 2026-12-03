# C04 Chapter 1. Extreme solar storms: warning window, what fails, and household and community planning

Status: DRAFT 2026-12-04. Not reviewed by a space-weather, power-systems or health specialist. Not field tested. Print proof pending. Facts marked [S] were read in a source on the date given in section 21; [A] means assumed; [U] means unverified.
Volume C04 of the C-series (catastrophe volumes). Overlaps: C03 (electromagnetic and grid disruption) covers grid failure, recovery and EMP in depth; this chapter covers only what is specific to the Sun as the cause and cross-refers rather than repeats. A01 (water, sanitation, cold refuge) covers living through a long outage.

## 1. Purpose
To let a reader (a) tell a solar storm from other causes of a power or radio failure, (b) use the warning that exists, (c) know which things are really at risk and which are not, (d) run a paper log that works with no instruments beyond a magnetic compass, and (e) plan a household and a small community for an outage of days to months.

## 2. Principles
1. Three different things leave the Sun and they arrive at different times: light and X-rays (about 8 minutes), energetic particles, and a cloud of magnetised plasma called a coronal mass ejection (CME) (about 17.6 hours in the fastest recorded case, usually days). [S] for CME times; particle timing [U].
2. Damage to ordinary small household electronics is not the main hazard. The main hazard is long conductors (power lines, pipelines, rails) carrying induced currents, and the failure of the grid that follows. The arithmetic is in section 10.
3. A solar storm is global but uneven. High geomagnetic latitudes and ground with high electrical resistance (rock shield) are worse. [S, Hydro-Québec page]
4. Plan for the consequence (days to months without grid power, degraded long-distance radio, degraded satellite navigation), not for the cause. These consequences are the same as other outages and are handled in A01, A02 and C03.
5. Do not mistake the Sun for the only cause. If lights fail with no aurora, no compass wander and no radio change, suspect something else.

## 3. Prerequisites
Basic arithmetic; a magnetic compass; a paper notebook; ability to read the log form in section 18. A battery or hand-wound radio is helpful but not required. Cross-references: A07 Ch1A (timekeeping, equation of time) for the log clock; A01 Ch3 (cold refuge heat budget) for outage living.

## 4. Materials
- Magnetic compass, liquid-filled if possible, with a 1 or 2 degree scale. Do not use a phone compass.
- Paper notebook, pencil, a watch or the A07 Ch1A day count.
- Non-magnetic table or stand: wood or stone. Keep steel, speakers, motors and wires carrying current at least 1 m away (see section 11.2).
- Optional: a battery AM or shortwave receiver; a spare surge strip; paper maps.

## 5. Tools and how to make them
5.1 Compass stand. Fix the compass with wooden pegs or glue to a flat board 20 cm square, board levelled on a wood post set in the ground away from buildings. Mark the board with a straight line aligned to true north once, using A07 Ch1A or a shadow-stick noon line. Quality check: rotate the board 90 degrees and confirm the compass returns to within 1 degree of the same reading; if not, a magnetic object is nearby.
5.2 If no manufactured compass exists: a magnetised steel sewing needle (stroke 30 times in one direction with a lodestone or an existing magnet) floated on a cork piece in a dish of still water. Readability is poor, about 3 to 5 degrees [A]; use it only to notice a large wander (section 11).
5.3 Aurora and sky log needs no tool beyond the form in section 18.

## 6. Substitutions
No compass: the log still works using aurora, HF radio quality, and electric-field effects reported by others. No watch: record "before or after midday meal" and daylight state. No notebook: scratch marks on a board, dated.

## 7. Terms and numbers in plain words
- Flare: a burst of X-rays; classed A, B, C, M, X by peak flux in watts per square metre; X1 is 1e-4 W/m2, X10 is 1e-3, X20 is 2e-3. [S: NOAA scales page]
- CME: a cloud of plasma thrown out by the Sun. A CME aimed at Earth causes a geomagnetic storm when its magnetic field points the right way (not predictable by an unaided observer).
- Kp: a 0 to 9 index of geomagnetic disturbance. NOAA G scale: G1 is Kp 5, G2 Kp 6, G3 Kp 7, G4 Kp 8 (including 9-), G5 Kp 9. [S]
- Dst: a measure of the global storm in nanotesla (nT); 1 uT = 1000 nT. 1989 minimum Dst -589 nT; 1859 estimate -800 to -1750 nT. [S: Wikipedia pages, secondary]

Table 1. NOAA scales (frequency is NOAA's "average frequency", 1 cycle = 11 years). [S, NOAA SWPC page read 2026-12-04]

| Scale | Physical measure | Frequency per cycle | Stated ground-relevant effects (summary) |
|---|---|---|---|
| G5 | Kp 9 | 4 (NOAA says 4 days per cycle) | Possible grid collapse; transformer damage; pipeline currents hundreds of amps; HF radio may be impossible one to two days in many areas; satellite navigation degraded for days; aurora as low as about 40 deg geomagnetic latitude (Florida, southern Texas) |
| G4 | Kp 8 | 100 (60 days) | Widespread voltage problems; protective systems may trip assets; HF sporadic; satellite navigation degraded hours; aurora about 45 deg |
| G3 | Kp 7 | 200 (130 days) | Voltage corrections, false protection alarms; intermittent satellite navigation; aurora about 50 deg |
| G2 | Kp 6 | 600 (360 days) | High-latitude voltage alarms; long storms may damage transformers; aurora about 55 deg |
| G1 | Kp 5 | 1700 (900 days) | Weak grid fluctuations; aurora at high latitudes |
| R5 | X20 | fewer than 1 | Complete HF blackout on the sunlit side for hours; low-frequency navigation out for many hours |
| R4 | X10 | 8 | HF blackout on most of the sunlit side for 1 to 2 hours |
| R3 | X1 | 175 | Wide-area HF blackout about an hour |
| S5 | 100 000 particles per cm2 s sr (>=10 MeV) | fewer than 1 | NOAA lists biological hazard only for astronauts on EVA and high-latitude aircraft |

The NOAA page lists "4 per cycle (4 days per cycle)" for G5, so the number counts storm days, not separate events. Converted to a share of days: G5 0.10 percent, G4 1.49, G3 3.24, G2 8.96, G1 22.40 of the 4018 days in 11 years (review/calc/C04_solar_calc.py T8). These are long-run averages; a single cycle can differ greatly.

## 8. Steps. Standard conditions (information and grid still available)
1. Learn your geomagnetic latitude from a map in the local library or a national agency table [U: value not looked up]; it sets how often you will see aurora and how exposed local grid lines are.
2. Obtain the national space-weather forecast service text and write the Kp and flare-class meaning of the alert next to it (Table 1).
3. On a G4 or G5 watch: charge batteries, fill water containers (A01 Ch2 water), fuel vehicles, withdraw cash and food for the number of days in section 15, unplug nonessential sensitive electronics before a G4/G5 arrives, and keep one radio on battery.
4. Do not wait for the failure; the time between a flare and the CME is the useful window (section 9).
5. During the storm: do not work on long metal pipelines, rail or fence runs and do not open or bridge gaps in them; induced voltage can appear across a gap (section 10). [U: worker-safety guidance not sourced]
6. After: check the log, restart devices one at a time, and expect the grid to return in stages (see C03 for recovery sequence).

## 9. Warning window: formulas, worked example, table
Formula: transit time t = D / v where D is the Sun to Earth distance (1.496e8 km) and v the mean CME speed in km/s; t in hours is D/(v x 3600).
Worked example 1: Carrington. The Wikipedia page quotes 17.6 h for about 150e6 km: v = 150e6 / (17.6 x 3600) = 2367 km/s. With 1.496e8 km the result is 2361 km/s. Check the other way: 1.496e8 / 2400 = 62 333 s = 17.3 h. [S for 17.6 h estimate; the model assumes constant speed, which is not true].
Worked example 2: a CME seen leaving at 800 km/s: 1.496e8 / 800 = 187 000 s = 51.9 h, about 2.2 days.

Table 2. Transit time for constant speed (review/calc T2).

| v (km/s) | hours | days |
|---|---|---|
| 400 | 103.9 | 4.33 |
| 800 | 51.9 | 2.16 |
| 1200 | 34.6 | 1.44 |
| 1600 | 26.0 | 1.08 |
| 2000 | 20.8 | 0.87 |
| 2400 | 17.3 | 0.72 |

Light-speed effects: 1.496e8 / 299 792.458 = 499 s = 8.32 min. Flare X-rays and radio noise arrive with no warning relative to the sighting of the flare. The sighting itself (by solar observers) is separate.
Limitation: this page gives no way for a reader without a forecast service to know CME speed. Without one, the reader's earliest warning is an observed large sunspot group (safe viewing only: pinhole projection, never direct) plus word from outside, and then the storm itself (aurora, compass wander). Sunspot group viewing method [U: not written here].

Figure C04-F01 (development/illustrations/C04/C04-F01-flare-to-storm-timeline.svg): logarithmic time axis, 1 minute to about 6.9 days, with markers for light arrival (8.3 min), Carrington CME (17.6 h) and a CME at 866 km/s (2 d). Not to scale as a drawing; labels have numbered points (1) to (4).

## 10. What induced current is: formula, worked examples, table
A changing magnetic field induces an electric field in the ground. The voltage between two grounded points L km apart along a conductor is V = E x L, where E is the ground electric field in volts per km. Current through a loop of total resistance R (conductor plus earth connections) is I = V / R.
Worked example 3: a grounded line 200 km long, E = 5 V/km [A], total loop resistance 20 ohm [A]. V = 5 x 200 = 1000 V; I = 1000 / 20 = 50 A. The same line with R = 5 ohm: I = 200 A. The same line with E = 10 V/km, R = 20 ohm: 100 A.
Worked example 4: a 30 m extension cord (L = 0.03 km) at E = 20 V/km: V = 20 x 0.03 = 0.6 V. This is far below any hazard level and is a consequence of length, not of material.

Table 3. Induced voltage V = E x L (volts) (review/calc T3). E values are [A]: field values from real storms were not read in a primary source this run; treat as illustration only.

| L | E = 1 V/km | 5 V/km | 10 V/km | 20 V/km |
|---|---|---|---|---|
| 30 m | 0.03 | 0.15 | 0.30 | 0.60 |
| 100 m | 0.10 | 0.50 | 1.0 | 2.0 |
| 1 km | 1.0 | 5.0 | 10 | 20 |
| 10 km | 10 | 50 | 100 | 200 |
| 100 km | 100 | 500 | 1000 | 2000 |
| 500 km | 500 | 2500 | 5000 | 10 000 |

Meaning: a house wiring run of tens of metres sees well under 1 V of induced drive even in the high column. A transmission line of hundreds of km sees hundreds to thousands of volts of drive; that current flows through transformer windings and can saturate them, which is the grid failure mechanism. [S for the failure mechanism at summary level: Hydro-Québec page says current takes "a less resistant path along the power lines" in rock-shield ground. Transformer physics beyond this: U.] Do not infer from Table 3 that no household damage is possible: damage arrives through grid voltage and frequency disturbance, not through this small induced drive. [U]

## 11. Compass observation: formula, worked example, table
11.1 Formula. A horizontal disturbance of size dB perpendicular to the horizontal field BH turns a compass needle by d = arctan(dB / BH). BH at mid and high latitudes is not known here; the total field F and inclination I give BH = F cos I. Worked example 5 with assumed F = 59 uT and I = 77 deg [A, unverified, a plausible central-Alberta order of magnitude]: BH = 59 x cos 77 deg = 13.3 uT. For dB = 1 uT, d = arctan(1/13.3) = 4.3 deg. For BH = 15 uT in the script: d = 3.8 deg.

Table 4. Needle deflection in degrees (review/calc T4); dB in uT.

| BH (uT) | dB 0.1 | 0.3 | 0.5 | 1.0 | 1.75 |
|---|---|---|---|---|---|
| 10 | 0.6 | 1.7 | 2.9 | 5.7 | 9.9 |
| 15 | 0.4 | 1.1 | 1.9 | 3.8 | 6.7 |
| 20 | 0.3 | 0.9 | 1.4 | 2.9 | 5.0 |
| 30 | 0.2 | 0.6 | 1.0 | 1.9 | 3.3 |

11.2 Reading rule (proposed, untested): record the compass every hour from a fixed stand, always to the nearest 0.5 degree; a swing greater than 2 degrees from your quiet-day mean and back within hours, with no steel moved nearby, suggests disturbance. Quiet-day baseline: 7 days of readings at the same hours before any storm. The Carrington Dst range (0.8 to 1.75 uT) is a global ring-current index, not a local needle disturbance, so using it as dB here is only an order-of-magnitude illustration [A]; it would map onto about 3 to 7 degrees in Table 4 for BH 15 uT. Needle damping and friction may hide small swings. [U: this indicator has not been tested here; the sense of deflection depends on which component varies.]

## 12. Failure modes
- Mistaking a nearby iron source for a storm: check by moving the compass 5 m and repeating.
- Mistaking an ordinary outage for a storm: look for aurora, radio changes, and neighbouring regions.
- Unplugging and then re-energising many appliances at once on a restored grid: causes overload and surge. Restore one load at a time. [U: standard utility advice; not sourced this run]
- Overstating Faraday-cage protection for solar storms: a metal box does not help against the grid-scale mechanism in section 10. Cages are for EMP (C03).

## 13. Troubleshooting
- Compass reading changes when you walk up: body has keys, buckle, or watch; stand 1 m away and read through a long straw or a lens.
- Radio silent on HF but fine on AM broadcast: daytime HF blackout is a flare symptom (R scale); nighttime AM signals may propagate farther in a storm, so do not use AM range as a test [U: propagation claim unsourced].
- Aurora not visible: cloud, moon, local light. Absence of aurora does not prove absence of a storm.

## 14. Maintenance
Check compass stand every season for magnetised objects; replace the compass fluid if bubbles larger than 3 mm appear; keep the notebook dry; re-establish the quiet-day baseline each spring and autumn.

## 15. Resource use (planning table)
Outage duration is not set by the storm alone. Reference points: Hydro-Québec 1989: five lines tripped, 9450 MW generation lost, blackout more than nine hours. [S: Bureau of Meteorology page quoting Hydro-Québec March 15, 1989; Hydro-Québec page] Unserved energy upper bound 9450 MW x 9 h = 85 050 MWh = 85.05 GWh (review/calc T6; assumes constant load; actual figure not claimed).
Planning tiers (assumptions for planning only [A], not a forecast):
- Tier 1, hours: blackout like 1989; keep 3 days of water and food (A01 Ch2 water).
- Tier 2, days to weeks: widespread voltage collapse; 14 days of water, food, medicines, heat.
- Tier 3, months: damaged transformers need replacement. NOAA says transformers "may experience damage" at G5; replacement lead times were not looked up and are [U]. Plan for 90 days using A01 Ch7 and A02 stores.

## 16. Environmental limits
Cold season: a storm in winter adds heating demand; follow A01 Ch3 heat-budget method and C03 recovery. Auroral displays indicate an active storm but are not harmful to look at. Geography: lower geomagnetic latitude means fewer aurora and less intense induced fields in general; the NOAA table gives latitude zones (Table 1).

## 17. Four condition tiers
17.1 Standard: a forecast service, grid and internet available. Follow section 8; extra charging and storage.
17.2 Resource-constrained: grid on, no forecast access. Maintain 7 days of stores; watch for aurora and compass swings; set one battery radio on a broadcast band.
17.3 Emergency: storm in progress, grid failing. Stay home; do not use outdoor long metal runs; keep only low-power loads when the grid returns; log times of failure and restoration.
17.4 Last resort: grid down for weeks, no spare parts. Shift to A01 refuge heat and water methods, A02 food production, and community pooling (section 19). Do not attempt to repair transformers or high-voltage equipment; this needs qualified linesmen. If radio contact is needed, use daytime and night frequencies changing with the R scale (HF behaviour [U]).

## 18. Paper log (copy by hand)
Date ___  Local time ___  Compass reading (deg) ___  Change from baseline ___  Sky (cloud, aurora colour, direction, height) ___  Grid on/off, voltage lights flicker? ___  Radio HF: (clear, noisy, none) ___  Notes ___
Rules: same time each hour when possible; baseline = mean of 7 quiet days. Sign the entry with the observer's initials.

## 19. Community planning
- Appoint a recorder; pool the log across households once a day.
- Agree an assembly point and message sequence if phones fail (A08 Ch4 community logistics).
- List who has a battery radio, a generator (fuel store limits per C03) and a compass.
- Plan a roster to share heat, water and medicine; refer to A01.
- Keep a list of people who depend on electricity (dialysis, oxygen) with a plan for their care. [specialist review needed]
- Agree restart order after the grid returns: critical medical sites, water, cold food, then comfort.

## 20. Risks, precautions and limits
- No procedure here involves energising lines, climbing structures or handling high-voltage equipment. Those need qualified personnel.
- Do not look at the Sun directly. Use pinhole projection only. [U: method not written here]
- Do not use the compass indicator to make safety decisions on its own. It is a learning aid, not a validated detector.
- Generator, fuel and carbon-monoxide guidance: see A01 and C03 [A01 combustion guidance itself is unverified].

## 21. Cross-references, sources and verification status
Cross-references (planned and existing): A01 Ch2 water, Ch3 shelter and cold refuge, Ch7 90-day plan; A02; A07 Ch1A; A08 Ch4 (planned); C03 (not yet drafted here; this chapter does not duplicate it); B01-B11 for climate zones.
Sources read, with dates:
1. NOAA Space Weather Prediction Center, NOAA Space Weather Scales, https://www.swpc.noaa.gov/noaa-scales-explanation, read 2026-12-04. Source of Table 1, G/S/R scales, flare class values, frequencies.
2. Wikipedia, Carrington Event, https://en.wikipedia.org/wiki/Carrington_Event, read 2026-12-04 (secondary): 17.6 h travel (est.), Dst -0.80 to -1.75 uT estimate, 700 nT/min rate at Greenwich. Used 17.6 h and the Dst range only.
3. Hayakawa et al. 2019, Space Weather 17(11):1553-1569, doi 10.1029/2019SW002269, abstract only read 2026-12-04: Carrington "one of the most extreme space weather events ... but likely not unique". No numbers taken from it.
4. Wikipedia, March 1989 geomagnetic storm, search excerpt 2026-12-04 (secondary): Dst -589 nT, nine-hour outage. Hydro-Québec, "March 1989 Blackout", search excerpt 2026-12-04: blackout began 2:44 a.m. 13 March, more than nine hours, grid vulnerable on rock shield with long lines; trip levels raised. Bureau of Meteorology SWS page, search excerpt 2026-12-04: five lines tripped, 9450 MW generation loss.
Verification status: arithmetic by one script (review/calc/C04_solar_calc.py, output .out.txt); worked examples 1, 2, 3, 4, 5 and light time re-derived by hand. Not done: independent second-person re-run; no primary-source reading of E-field values, GIC field data or transformer thresholds; no test of compass method or needle improvisation; Carrington Dst and 17.6 h are estimates; geomagnetic latitude not looked up; no specialist review (space weather, power systems, medical); no print proof.
Items assumed [A]: E values in Table 3; loop resistances; BH for Alberta; planning tiers in section 15; 2 degree swing rule.
