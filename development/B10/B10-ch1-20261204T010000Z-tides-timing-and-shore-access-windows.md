# B10 Ch1 — Tides without a tide table: timing high water from the Moon, estimating heights, and planning safe shore-access windows

Additive draft, UTC 2026-12-04. Volume B10 (Coastal regions and islands). Status: DRAFT, calculation-checked by one script (review/calc/B10_tide_calc.py, output review/calc/B10_tide_calc.out.txt); two numeric sources read in full on 2026-12-03/04 (NOAA lunar-day page; Wikipedia "Rule of twelfths"); everything else is textbook physics re-derived by script and marked as such. No field test, no specialist or mariner review, no print proof. Drowning and cut-off by the tide are the main hazards here (s16); this chapter does not replace local knowledge, a published tide table or a coastguard/lifeboat service where one exists.
Cross-references: A01 water and shelter chapters (development/core/A01-*; shore camp siting); A04 measurement and marked-stick chapters (staff gauge, s5.1); A05 Ch1 (tidal energy is NOT treated here; rivers/water power only); A06 Ch1 timber sizing and A06 water continuity (piers, landings: not yet developed for coast); A07 Ch1A time and calendar (day count, equation of time; development/A07/); A08 community logistics (watch rosters); B01 Ch1 (freshwater ice; sea-ice chapter proposed); B04 Ch1 (salt and humidity; development/B04/); B10 later chapters (proposed list, s17).

## 1. Purpose
People living on a coast or island meet the sea twice a day on a schedule they can learn but must not guess: when the shore can be walked, when shellfish beds and fish traps are exposed, when a boat can cross a bar, when a causeway or sandbar route is closed, when a stranded boat will refloat, when a camp is in danger from the highest water. After the loss of printed tide tables, tide gauges and software, the schedule can be rebuilt by (a) a notebook and a marked pole, (b) the Moon's position and phase, and (c) a few rules of arithmetic. This chapter gives those methods, states how wrong they can be, and sets the rules for turning an estimate into a safe shore-access window.

## 2. Principles
1. **Two highs a day, shifting later.** In most places the sea rises and falls twice per lunar day. NOAA states: "a lunar day is 24 hours and 50 minutes", "High tides occur 12 hours and 25 minutes apart" (oceanservice.noaa.gov, tides05_lunarday, read 2026-12-03). The script re-derives this: lunar day = 24 h × 29.5306/(29.5306 − 1) = 24.841 h = 24 h 50.5 min; one tide cycle = 12.421 h = 12 h 25.2 min (s7.1). So the same tide comes about 50 min later each day, and each daily pair of highs is about 25 min later than 12 hours apart.
2. **Spring and neap.** Tides are largest (spring) around new and full Moon and smallest (neap) around the quarters. Spring-to-spring interval is half a synodic month, 14.77 days (script). At most places the largest range comes one to two days after new or full Moon; the delay is local and must be learned (UNVERIFIED as a general figure; observe it).
3. **Local clocks differ.** The Moon fixes the rhythm, but the time of high water relative to the Moon's passage overhead (the "high-water interval", s7.3) is set by the shape of the coast and the seabed. It is fixed for a place and found by observation; it cannot be calculated from first principles by a reader with a notebook.
4. **Not every coast follows the pattern.** Some places have one high and one low a day, and some have mixed tides with unequal highs. Some have double highs or double lows (the Wikipedia article names Poole Harbour, the Solent and Weymouth Bay as examples). Where the first three days of observation do not show two roughly equal highs and lows per day, the rules in s7.2 to s7.4 do not apply as written (s15).
5. **Weather adds to or subtracts from the tide.** Low air pressure, onshore wind and storm swell raise water above prediction; high pressure and offshore wind lower it. Pressure alone shifts level by about 1 cm per hPa (s7.6).
6. **An estimate is a plan with margins, not a prediction.** Every window in s8 is shortened by a time margin at each end.

## 3. Prerequisites
Telling time and counting days (A07 Ch1A); marking a stick or pole in equal divisions (A04); adding and multiplying minutes and hours; ability to swim and to read the state of the sea is NOT enough for tidal-flat travel: see s16.

## 4. Materials and conditions
- **Standard**: a tide pole (s5.1) fixed at a sheltered place that is wet at all tides; a clock or watch; a notebook ruled as in s18; a record of moon phase (A07 Ch1A day count, or look at the Moon); if available, a published tide table for a nearby port (use it instead of s7 and keep these methods as a check).
- **Resource-constrained**: no clock. Use sun or shadow time (A07) or counts of a pulse or a measured sand-glass; record observations by the sun's position and moon phase. A knotted cord or a row of pegs on the beach edge replaces the pole.
- **Emergency**: no records at all. Use the 50-minute rule and the "same-time-of-day-by-moon-age" rule of s7.3 from any single observed high water; double the margins in s8.
- **Last resort**: an unknown coast, no observation possible before moving. Do not enter flats, bars or causeways. Move only along high ground, above the highest wrack or debris line, which marks recent highest water. Wait one full day (two highs) and mark the water edge with pegs at the start of the wait.

## 5. Tools and how to make them
**5.1 Tide pole (staff gauge).** Material: a straight pole or squared timber 3–4 m long (length > expected range plus 1 m), or a rock face. Marking: cut a notch every 0.1 m from a zero mark and a deeper notch every 0.5 m; number each metre with a cut numeral. Zero is set at the lowest water you have seen at a big ebb (a "datum" you define yourself; heights are relative to that). Fix: drive 1 m into hard ground or lash to a pier post, vertical (check with a plumb line: string and stone). Substitution: if no measuring rule exists, mark the pole against a human height (a 1.8 m person's chest, waist, knee as relative marks; record who measured). Check the zero after storms.
**5.2 Plumb line and level mark.** String, stone; used to check the pole and to transfer the high-water line to a stake at a camp or landing. Level transfer: a water-filled clear hose or a long board with a level mark is covered in A06; here use "water line to stake at the next high tide" (s8, step 6).
**5.3 Sand-glass or counted time** (resource-constrained): fine dry sand in a two-chamber sealed vessel, calibrated against a day count of sun movement (A07). Use for the 1-hour steps of the rule of twelfths.
**5.4 Notebook form** (s18).
**5.5 Beach pegs.** Wooden stakes 0.5 m long driven at the water edge at known times to see the speed of the tide on flat ground (s8, step 4).

## 6. Substitution rule
No step ends at "consult a tide table". If a table is lost: observe (s5.1), then predict (s7.3), then plan (s8). If a clock is lost: use A07 shadow time; if all else fails, plan by the strict rule "leave the flat when the water edge turns, no later" (s8, step 5). If the pole cannot be built: use pegs at the water's edge (s5.5).

## 7. Calculations with worked examples
Units: time in hours (h) and minutes (min); heights in metres (m) above your own datum (s5.1); pressure in hectopascals (hPa).

**7.1 Constants** (derived; compare NOAA statement above)
Lunar day L = 24 h × S/(S − 1), S = 29.5306 days (mean synodic month, standard value NOT opened from a primary source in this run, UNVERIFIED) → L = 24.8412 h, i.e. **+50.47 min per day**. Tide period P = L/2 = 12.4206 h = **12 h 25.2 min**. Half-cycle (low to high) = P/2 = 6.2103 h = 6 h 12.6 min. Script cross-check via sidereal day and sidereal month: 24.8438 h (agrees to 0.003 h). NOAA's rounded figures are 24 h 50 min and 12 h 25 min.

**7.2 Next high water from one observed high water**
Formula: later high waters = observed time + k × 12 h 25.2 min (k = 1, 2, 3 …). Same tide on later days: + 50.5 min per day.
Worked example. High water observed at 14:10 on day 0.
| k | Time of high water | Day |
|---|---|---|
| 0 | 14:10 | 0 |
| 1 | 02:35 | 1 |
| 2 | 15:00 | 1 |
| 3 | 03:26 | 2 |
| 4 | 15:51 | 2 |
| 5 | 04:16 | 3 |
| 6 | 16:41 | 3 |
(script). After 7 days the same tide is 7 × 50.47 = 353 min = 5 h 53 min later (script). Low water lies about half a period (6 h 12.6 min) between highs.
Limits: this assumes a regular semi-diurnal tide. The real interval varies by roughly ±15–30 min over a month in many places (UNVERIFIED planning figure; it comes from the common experience that spring and neap clock times differ, not from a measurement). After 7 days re-observe and correct.

**7.3 High water from the Moon (when no recent observation exists)**
Idea: at a given place, high water occurs a fixed time (the high-water interval I) after the Moon crosses the meridian (due south in the northern hemisphere), and again 12.42 h later. The Moon crosses the meridian at about 12:00 local mean solar time at new Moon (age 0), then **50.47 min later per day of Moon age** (script), so
transit time ≈ 12:00 + 50.47 min × (Moon age in days), wrapped to 24 h.
Moon age: days since the last new Moon. Rebuild with A07 Ch1A day count, or by sight: new = dark, first quarter ≈ age 7.4, full ≈ 14.8, last quarter ≈ 22.1 days. Reference for the present era: a new Moon on 9 December 2026 at 00:51 UTC (single secondary source, nightskytoday.com, retrieved 2026-12-04; not confirmed against an almanac), then add 29.53 days per lunation; the true new Moon can differ from this mean count by up to about half a day (consistency check in script against a recalled 2024 date: residual 0.49 d, but the 2024 date is from memory and UNVERIFIED).
| Moon age (d) | Upper transit (local mean solar time) |
|---|---|
| 0 (new) | 12:00 |
| 1 | 12:50 |
| 3.7 | 15:07 |
| 7.4 (first quarter) | 18:13 |
| 11.1 | 21:20 |
| 14.8 (full) | 00:27 |
| 18.5 | 03:34 |
| 22.1 (last quarter) | 06:35 |
| 25.8 | 09:42 |
(script). Local mean solar time differs from a clock by your longitude offset, daylight saving and up to ±16 min from the equation of time (A07 Ch1A): all unknown clock conventions are removed by calibrating I with your own observation.
Calibrating I: observe a high water at clock time H on a day when Moon age is a; I = H − transit(a) (mod 12.42 h). Worked example: high water seen at 16:30 at new Moon (transit 12:00): I = 4 h 30 min. Then at first quarter (age 7.4, transit 18:13) predicted high waters are 18:13 + 4:30 = 22:43 and 22:43 + 12:25 = 11:09 next morning (script: 22:43 and 11:09); at full Moon (transit 00:27) predicted 04:57 and 17:22 (script).
Limits: I is not constant; it also changes through the month at some places (UNVERIFIED). Accuracy a planner should assume until tested: ±1 h. Do not plan a crossing with less than the margins in s8.

**7.4 Height at any time: rule of twelfths**
Assumption (Wikipedia, read 2026-12-03): the rise or fall follows a smooth wave and the half-cycle is six equal intervals. In each interval the water changes by 1, 2, 3, 3, 2, 1 twelfths of the full range. Cumulative fraction at the end of hour k: 0, 1/12, 3/12, 6/12, 9/12, 11/12, 12/12. The same source calls it "a rough approximation only" that "should be applied with great caution when used for navigational purposes", and notes it ignores double highs and lows.
Because the real half-cycle is 6.21 h, each interval is 1.035 h, not exactly an hour (script uses this). Worked example: LW 0.5 m, HW 4.1 m, range R = 3.6 m (matches the numbers of s8).
| Step k | Hours after LW | Twelfths model (m above low) | Cosine model (m above low) | Difference (m) |
|---|---|---|---|---|
| 0 | 0.00 | 0.00 | 0.00 | 0.00 |
| 1 | 1.04 | 0.30 | 0.24 | +0.06 |
| 2 | 2.07 | 0.90 | 0.90 | 0.00 |
| 3 | 3.11 | 1.80 | 1.80 | 0.00 |
| 4 | 4.14 | 2.70 | 2.70 | 0.00 |
| 5 | 5.18 | 3.30 | 3.36 | −0.06 |
| 6 | 6.21 | 3.60 | 3.60 | 0.00 |
(script). The cosine curve h = R (1 − cos(π t/6.21))/2 is itself a model, not a measurement (Fig. B10-F01). Over this ideal wave the largest difference is 0.016 × R = 0.06 m for R = 3.6 m, which is smaller than real-world errors from weather and local effects. Use the rule for tide heights in a notebook estimate, never for water depth in a channel at a draught that leaves under 0.5 m of margin (ASSUMED margin).
Fastest rise is in hours 3 and 4 (6/12 of range in two steps); the water covers flat ground fastest near mid-tide (s8 step 4).

**7.5 Time a level is crossed**
Cosine model: for a level h at fraction f = (h − LW)/R of the range, the time from low water is t = (6.2103/π) × arccos(1 − 2f) hours on the rising tide, and the same time before low water on the falling tide. Worked example in s8.

**7.6 Weather correction (inverse barometer)**
Water level change per hPa of pressure change: Δh = Δp/(ρ g) = 100 Pa/(1025 kg/m³ × 9.81 m/s²) = 0.00995 m per hPa (script; seawater density 1025 kg/m³ is a standard value NOT checked in this run). A fall from 1013.25 to 980 hPa gives +0.33 m; to 960 hPa gives +0.53 m (script). Wind pile-up and swell add more and are NOT calculated here (storm-surge heights of several metres are reported in the literature; UNVERIFIED here). Rule: when the barometer falls below about 1000 hPa and wind is onshore, add at least 0.5 m to every predicted high-water height and take the camp or store line above it (ASSUMED planning rule).

## 8. Procedure: setting a safe shore-access window (causeway, sandbar, tidal flat, reef platform)
Worked case: a causeway sill (the highest point of the route) is 1.8 m above your pole datum. Low water was observed at 06:00 at 0.5 m; the next high is predicted 4.1 m at 12:12. Round trip on foot 1.5 km each way; walking speed on wet sand 2.5 km/h (ASSUMED; measure yours).
1. Decide the **safe water level**: sill height minus a margin for wave and error. Margin 0.3 m (ASSUMED; use 0.5 m or more in swell or onshore wind). Limit = 1.8 − 0.3 = 1.5 m.
2. Fraction of range: f = (1.5 − 0.5)/3.6 = 0.278.
3. Half-window = (6.2103/π) × arccos(1 − 2×0.278) = 1.9768 × arccos(0.444) = 1.9768 × 1.1105 = 2.195 h (script) → water is below the limit from 06:00 − 2 h 12 min = 03:48 to 06:00 + 2 h 12 min = 08:12. Window length 4.39 h.
4. Subtract a **time margin** at each end for walking and for error: at least the return-trip time plus 60 min. Return trip at 2.5 km/h for 1.5 km = 36 min (script; 4 km/h gives 22 min). Using 60 min fixed margin (ASSUMED), the usable window is 04:48 to 07:12 = 2.39 h (script). A party that needs 1.5 km out + 1.5 km back = 72 min of walking fits; stay time is the remainder.
5. **Turn-around rule**: at the planned turn-around time, or the moment the water edge begins to advance across the flat (whichever comes first), start back without discussion. If the tide is wrong by an hour in the unsafe direction (the 08:12 limit really being 07:12), the margin absorbs it.
6. Mark the highest water: at each high, drive a peg at the wet-line; compare with the previous peg; keep a note of the peg heights against the pole; this is how s2 principle 5 is seen in the field.
7. Write the window on the camp board (s18) before leaving and tell a second person the route and return time.
Hourly heights for the example (cosine model, script): 06:00 0.50; 07:00 0.73; 08:00 1.35; 09:00 2.20; 10:00 3.09; 11:00 3.77; 12:00 4.09; 13:00 3.96 m. The 1.5 m limit is passed between 08:00 and 09:00, as step 3 says (08:12).
Standard / resource-constrained / emergency / last resort: standard uses the numbers above; resource-constrained doubles the time margin (2 h) and uses pegs; emergency crosses only when two consecutive observations on the same moon-age confirm the window and never alone; last resort (no information) means do not cross.

## 9. Drawings
Figure B10-F01 (development/illustrations/B10/B10-F01-rule-of-twelfths-20261204T010000Z.svg): rising tide, cosine curve against the rule-of-twelfths points, axes fixed 0–6.21 h and 0–3.6 m with 0.9 m ticks, parts numbered 1–2 (curves). Monochrome, dash patterns distinguish curves. Generated by review/calc/B10_make_figure.py; XML checked and rendered once in Chromium. Still needed: tide-pole drawing with dimensions (s5.1), causeway section with sill and margin line (s8), moon-age and transit dial.

## 10. Measurements, tolerances and logs
Pole reading ±0.05 m in calm water (UNTESTED); wave height at the pole raises uncertainty to the wave height. Time ±5 min for pole observations. High water is flat: height changes very little for 20–30 min near the peak, so record the time by the middle of the stand (s18) or by the turning of the slack-water line, not the first reading at maximum. Record every day, same two observers.

## 11. Inspection and tests
- Test of the regular-tide assumption: three days of hourly pole readings through two highs and two lows each day; plot heights against time. Two roughly equal highs per day, at about 12 h 25 min apart, support s7.2–s7.4.
- Test of the 50-minute rule: observed lag per day; script example: 14:10 (day 0) and 16:38 (day 3) give 49.3 min/day against 50.5 expected; acceptable.
- Test of I (s7.3): compare predicted and observed high water over one full lunar month; record the worst error and use it as the time margin.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Observed highs are not 12 h 25 min apart | mixed or daily tide, or wind | observe 3 days; use the pattern you see; drop s7.4 |
| Predicted HW is 1–2 h wrong | I not constant, clock error, weather | observe, correct, widen margin |
| Water over limit before predicted | surge, swell, onshore wind, low pressure | s7.6, leave early, widen margin |
| Pole drifts or tilts | soft ground, storm | re-set, re-zero (s5.1) |
| Two highs of different height | mixed tide | record both; plan on the lower |
| Water level will not drop | river flood or surge | treat as emergency; stay above wrack line |

## 13. Maintenance
Daily: read the pole; log. Weekly: re-check pole vertical and zero; re-calculate the daily lag. Monthly: recompute I against the full cycle of moon ages. Seasonal: re-observe near equinoxes and solstices, when tides are generally larger (stated in standard texts; UNVERIFIED here).

## 14. Resource use
Time: two observers for about 15 minutes per observation; a training run of 3 days. Material: one pole, a few pegs, notebook pages. This saves fuel, boat risk and lost shellfish or fish-trap days; no quantity is claimed here.

## 15. Environmental limits
Valid only for semi-diurnal tides on a regular open coast. Not valid for: rivers and estuaries upstream of tidal mouths (river flow changes level), enclosed seas with tiny tides (for example, the Mediterranean, where range is small; UNVERIFIED), lakes, places with double high waters, fjords with strong sills and tidal currents. Tidal streams (horizontal current) are not treated; they can be strong in narrows and can sweep waders and boats away: ask local people.

## 16. Risks and hazards
Drowning, cold-water shock and hypothermia from being cut off or swept; sinking in soft mud or quicksand on flats; rip currents and sudden waves on exposed platforms; fog on flats removes landmarks; unstable rock and slippery weed. Rules: never go alone; carry a rope, a whistle and a dry layer; leave flats before the turn; do not rely on a window calculated from this chapter alone; learn local hazards from residents. Cold-water emergency and rescue procedures are specialist matters (to be reviewed, not given here).

## 17. Proposed B10 chapter list (not owner-approved)
Ch1 tides and shore-access windows (this chapter). Proposed: waves, surf and landing a boat; sea water and drinking water (solar still, rain catchment, wells on islands, salt-water intrusion); salt making; shellfish, seaweed and fish (food safety, red-tide risk, preservation); boats, rafts and rope; navigation along coasts and between islands; storm surge, tsunami and coastal evacuation; dune, mangrove and marsh management; island soils and gardening; ports and landings (piles, breakwaters); sea-level change and relocation; coastal community logistics.
Self-correction during drafting: the first script run used a wrong lunar-day formula (24.91 h); it was replaced by 24 h × S/(S−1) and cross-checked against NOAA and a sidereal-day derivation (C-B10-1). The output file is from the corrected run.

## 18. Paper forms
Tide log: date | clock time | moon age (days) | pole reading (m) | rising/falling | wind direction and force | pressure (hPa, if known) | notes. Two highs and two lows per line group. Window sheet: route | limit height | LW time | half-window | margin | go/no-go | turn-around time | second person informed (Y/N) | initials.

## 19. Cross-references
See header. Also C09 flooding (not yet developed), proposed B10 chapters s17, A07 Ch1A (day count, time), A01 shelter siting above wrack line.

## 20. Sources and verification status
- S1 NOAA National Ocean Service, "Frequency of Tides: The Lunar Day", oceanservice.noaa.gov/education/tutorial_tides/tides05_lunarday.html, read 2026-12-03 via a page-reading tool; quotations in s2 are from this page. Level: read; secondary education page.
- S2 Wikipedia, "Rule of twelfths", read 2026-12-03 via a page-reading tool; assumptions, accuracy and cautions in s7.4. Level: secondary; not an official source.
- S3 nightskytoday.com new moon page, retrieved 2026-12-04: new Moon 2026-12-09 00:51 UTC. Single secondary source; unconfirmed by an almanac.
- S4 Synodic and sidereal month, sidereal day, seawater density, g: standard textbook values, entered from memory, UNVERIFIED in this run.
Not checked: high-water interval behaviour over the month; spring-neap delay; Alberta/Canadian tide tables (not applicable to central Alberta; relevant to BC and Atlantic coasts); storm surge magnitudes; tidal streams; cold-water survival; walking speeds; mud and quicksand hazards; any local coast. No field test, no specialist or mariner review, no print proof, no independent re-run of calculations.
