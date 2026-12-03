# C06 Ch2 — Warning time, what a warning means, the evacuation time budget, and recording a fireball sighting

Additive draft, UTC 2026-12-03. Volume C06 (Asteroid or comet impact). Status: DRAFT. Arithmetic checked by script (review/calc/C06_ch2_warning_calc.py, output review/calc/C06_ch2_warning_calc.out.txt) and key rows by hand (section 19). Sources were read as web pages on 2026-12-03/04 (section 18). Not specialist-reviewed, not field-tested, not print-proofed. Nothing here is publication-approved.
Cross-references: C06 Ch1 (development/C06/C06-ch1-20261204T030000Z-...md) for energy, zones and the flash-to-blast delay; A07 Ch1A (time keeping) and A07 Ch1B (trigonometry without machines, development/A07/) for angles and bearings; A01 (shelter, water, warmth); C01 Ch1 (time, distance, shielding logic); C07 (prolonged cooling), C09 (flooding), C10 (food), C13 (compound events). A03 first aid not yet developed.

## 1. Purpose
Ch1 told a reader what to do in the seconds and minutes after a flash. This chapter covers the time **before**: how much warning has actually been given for real impacts, what an official warning does and does not say, how to turn it into a plan with arithmetic (how far can the community get, how long will it take), what a bystander can honestly contribute (a written sighting record that lets two or more observers locate the fireball track), and what ordinary eyes cannot do (see an approaching object in advance). It does not teach telescope building for survey work, deflection hardware, or anything that needs a launch or explosive.

## 2. Principles
1. **Warning is rare and short for small objects, and absent for most.** Of the 13 impacts predicted before they happened up to 2026-09 (Table 1), the longest warning was about 21 hours and the median about 7 hours; all 13 were under 24 hours. The Chelyabinsk object (about 18 m, 2013) was not detected at all [S2]. Most impacts are by small undiscovered objects [S1].
2. **Detection is by survey telescope, not by eye.** Objects are found when a wide-field camera compares images over a few nights and a computed orbit is checked for Earth intersection, by two independent systems (NASA Sentry and ESA NEODyS) [S1]. The objects in Table 1 were metres across and were found only because telescopes imaged them; a person looking up would not have seen them. A bystander's role begins when the fireball appears.
3. **An orbit computed from a few hours of observations has a large position uncertainty.** The shortest observation arc in Table 1 was 14 minutes (2024 UQ) and the longest 1,600 minutes. Predicted places and times are therefore estimates that tighten with follow-up observations [S1]. Plan with the uncertainty, not around it (section 9).
4. **The Torino Scale is about likelihood and consequence, not about time left.** It runs 0 to 10; 0 to 1 means no unusual danger, 3 to 4 a 1 percent or greater chance of local or regional damage, 5 to 7 a serious but uncertain threat, 8 to 10 a certain collision (8 localized destruction or possible tsunami, 9 unprecedented regional devastation or major tsunami, 10 global climatic catastrophe) [S2]. "Does not consider the time remaining until the potential impact" [S2].
5. **Distance is the main defence and time is its currency.** How far a group can travel before the event is speed × time (section 9). The flash-to-blast delay of Ch1 (about 2.94 s per km) is the same arithmetic applied after the event.
6. **A wrong evacuation has costs.** Roads jam, people are hurt in transit, and the safest place for a small airburst is often an interior room (Ch1 §11, Chelyabinsk injuries came from glass [S3 of Ch1]). Order of action follows the size class and time available (section 11).
7. **Record, do not guess.** Times, bearings and angles written down at the time are evidence; memories a day later are not.

## 3. Prerequisites
Ch1 sections 8 to 11 (size to energy, zones, delay). Multiplication, division, and the tangent from A07 Ch1B or the lookup in section 12 below. A clock or counting method (A07 Ch1A). A written record means paper and pencil.

## 4. Materials and inputs
| Quantity | Value | Basis |
|---|---|---|
| Sound speed c | 0.34 km/s (2.94 s per km) | ASSUMED, from Ch1 |
| Walking speed, group with children | 3 km/h | ASSUMED planning value |
| Walking speed, adult | 5 km/h | ASSUMED planning value |
| Bicycle or hand cart | 10 km/h | ASSUMED planning value, flat road |
| Vehicle in congestion | 5 km/h | ASSUMED, local experience varies |
| Mobilisation delay t0 (time from decision to the group moving) | 1 to 2 h; 1.5 h used in examples | ASSUMED; time yourself in a drill |
| Fireball entry speed | 18.6 km/s for the Chelyabinsk object | measured [S3 of Ch1]; range for others is 11 to 70 km/s (Ch1) |
| Arm length (eye to fist at full stretch) | about 60 cm, varies 55 to 75 | ASSUMED; calibrate each person (section 6) |

## 5. Condition tiers
- **Standard** (an official warning with days or more): the work is organisation. Use section 8 to read it, section 9 to size the evacuation, and section 11 for the action ladder.
- **Resource-constrained** (a rumour or partial warning, no clear authority): keep a written log of the source, time and wording; decide by section 11 on the worst credible size class; do not spread unchecked claims.
- **Emergency** (a fireball is visible now): Ch1 §11 steps 1 to 3 first. Only after you are sheltered and the first blast has passed (or the delay has clearly run out) is it safe to record the sighting (section 10). Safety before science.
- **Last resort** (nowhere sheltered, no time): Ch1 §5 last-resort posture. Recording is secondary and should be done afterwards from memory with the confidence marked.
Residual risk in all tiers: injury in transit, glass and collapse, panic, and loss of the time budget to indecision.

## 6. Tools (and how to make them)
1. **Time counter.** A seconds count ("one-thousand-one…") is roughly one second per count but is ASSUMED, not tested; calibrate against any watch and write the correction. A string pendulum is a better count: a pendulum of length L has period T = 2π√(L/g); for g = 9.81 m/s², T = 2 s needs L = 0.994 m (one swing each way per second) and T = 1 s needs L = 0.248 m (script T8). Hang a weight on a cord of that length from a fixed point; measure from the pivot to the centre of the weight; count swings. Accuracy not tested here.
2. **Angle board (for elevation).** A flat board with a right-angle corner, a plumb line (weight on cord) hung from a pin, and a sighting edge. The cord crosses a scale marked in degrees; the scale is made by drawing a quarter circle of radius 30 cm and marking points 30 sin θ and 30 cos θ from the corner (A07 Ch1B has the sine table). Reading error is about ±1 to 2 degrees by hand and is the main source of error (section 10).
3. **Hand scale for rough angles.** At arm's length a width w at distance a subtends 2·atan(w/2a). For a = 60 cm: 2 cm = 1.9°, 5 cm = 4.8°, 10 cm = 9.5°, 15 cm = 14.3°, 20 cm = 18.9°, 30 cm = 28.1° (script T10). For a = 70 cm the same widths give 1.6°, 4.1°, 8.2°, 12.2°, 16.3°, 24.2°. A width of 10.5 cm at 60 cm is 10°; 1.05 cm is 1°. Calibrate your own arm: measure arm length, then use the formula, and write your own table on the angle board.
4. **Bearing (azimuth).** Best: a bearing board with the true bearings of fixed landmarks (hills, tall buildings, chimneys) from the observing place, measured earlier. Alternative: a magnetic compass corrected for the local declination (the angle between magnetic and true north varies by place and by year; use a current local value; not supplied here). Azimuth in this chapter is measured clockwise from north.
5. **Notebook and pencil**, a pre-printed form (section 12).

## 7. Substitutions
- No pendulum: count aloud against a known rhythm (a steady pulse, a metronome-like tapping), recorded against a watch if one exists.
- No angle board: hold a straight stick vertical at arm's length against the horizon and a second stick against the object; compare with the hand-scale table. Error is larger, perhaps ±3 to 5° (UNVERIFIED).
- No compass or landmark bearing: use the sunrise or sunset point (varies with season), or the north star on a clear night; write the method and its uncertainty.
- No second observer: a single observer's bearing and elevation still give a line of sight; two lines cross at a point (section 10). Look for photographs and shared records afterwards.

## 8. Method 1: reading a warning
A usable warning should answer the questions in Table 2. If a question is not answered, write "unknown", do not fill it in.
Table 2. Warning checklist (fill on paper)
| Item | Meaning | If missing |
|---|---|---|
| Source and time received | who said it, when | Treat as rumour; log |
| Predicted impact date/time (UTC) and its uncertainty | convert to local time using A07 Ch1A | Assume the earliest plausible time |
| Predicted place or corridor, and its width or uncertainty U (km) | where, and how well known | Assume the worst credible location for your region |
| Size or energy estimate | compare to Ch1 Table 2 and section 9.4 | Plan on the larger of two estimates |
| Torino value (if the event is still uncertain) | probability and consequence | Do not infer a time from it [S2] |
| Expected effects named by the issuing agency | blast, tsunami, ground impact | Use Ch1 and the later chapters |
| Instructions from the authority | stay, shelter, evacuate | Follow them over this book |
Scale note: for events inside Torino 8 to 10, the Torino text gives frequency bands: 8, between once per 50 years and once per several thousand years; 9, once per 10,000 to 100,000 years; 10, once per 100,000 years or less [S2]. These bands agree in order of magnitude with Ch1 Table 3.

Table 1. Impacts predicted before they happened (Wikipedia list, tertiary; warning converted to hours by script T1)
| Object | Date | Warning (days) | Warning (h) | Size (m) | Place |
|---|---|---|---|---|---|
| 2008 TC3 | 2008-10-07 | 0.837 | 20.1 | 4.1 | Northern Sudan |
| 2014 AA | 2014-01-02 | 0.867 | 20.8 | 1.6–3.9 | Central Atlantic |
| 2018 LA | 2018-06-02 | 0.354 | 8.5 | 2.7 | Botswana–South Africa border |
| 2019 MO | 2019-06-22 | 0.564 | 13.5 | 5.3–7.2 | Caribbean, south of Puerto Rico |
| 2022 EB5 | 2022-03-11 | 0.082 | 2.0 | 4.2–5.7 | Arctic Ocean, south of Jan Mayen |
| 2022 WJ1 | 2022-11-19 | 0.149 | 3.6 | 0.5–1.2 | Brantford, Ontario |
| 2023 CX1 | 2023-02-13 | 0.279 | 6.7 | 0.7 | English Channel |
| 2024 BX1 | 2024-01-21 | 0.114 | 2.7 | 0.4 | near Berlin |
| 2024 RW1 | 2024-09-04 | 0.455 | 10.9 | 1.5–2.0 | Northern Luzon, Philippines |
| 2024 UQ | 2024-10-22 | 0.074 | 1.8 | 1.2–1.5 | Eastern Pacific |
| 2024 XA1 | 2024-12-03 | 0.431 | 10.3 | 0.6–1.6 | Eastern Siberia |
| 2026 JN4 | 2026-05-15 | 0.230 | 5.5 | 0.5–1.2 | N. Australia / Arafura Sea / New Guinea |
| 2026 RW1 | 2026-09-06 | 0.307 | 7.4 | 0.5–1.3 | Indian Ocean |
Summary (script T1): n = 13, minimum 1.8 h, maximum 20.8 h, median 7.4 h, mean 8.8 h; 10 of 13 under 12 h; all under 24 h. Primary-source check: NASA CNEOS gives 2008 TC3 impact "only 20.5 hours after the discovery" [S3], versus 20.1 h from the Wikipedia table (0.837 d); the difference (0.4 h) is logged as C-C06-4. For 2022 and later rows the list was not checked against primary sources (UNVERIFIED). Lesson: even for the best-detected small objects, warning is hours; all 13 were metres across, much smaller than the objects in Ch1 Table 2 that are damaging on the ground. A warning of weeks to years is conceivable for a much larger object, because larger objects can be found earlier (a few "near misses" by medium-size asteroids were predicted years ahead [S1]), but no case of a large impact warning exists and this chapter does not assume one.

## 9. Method 2: the evacuation time budget
### 9.1 Formulas
Distance covered: d = s × T (km = km/h × h). Time to reach a distance: T = d / s. Evacuation radius: R_evac = R_zone + U, where R_zone is the damaging radius for the energy (Ch1 section 9.4, Table 4 for delay and zone) and U is the stated uncertainty of the impact point. Total time needed: T_need = t0 + R_evac / s. The plan works if T_need ≤ T_available, with a margin (suggested at least 25 percent, a judgment value, UNVERIFIED).
### 9.2 Table 3: distance covered (script T2, all speeds ASSUMED)
| Mode (km/h) | 0.5 h | 1 h | 2 h | 4 h | 8 h | 24 h |
|---|---|---|---|---|---|---|
| Walk, group with children (3) | 1.5 | 3 | 6 | 12 | 24 | 72 |
| Walk, adult (5) | 2.5 | 5 | 10 | 20 | 40 | 120 |
| Bicycle/cart (10) | 5 | 10 | 20 | 40 | 80 | 240 |
| Vehicle in congestion (5) | 2.5 | 5 | 10 | 20 | 40 | 120 |
(24-hour walking figures assume continuous movement without rest and are not realistic for a group; they bound the arithmetic only.)
Table 4: hours to cover a distance (script T2)
| Distance (km) | Walk group (3) | Walk adult (5) | Bicycle (10) | Vehicle in jam (5) |
|---|---|---|---|---|
| 2 | 0.67 | 0.40 | 0.20 | 0.40 |
| 5 | 1.67 | 1.00 | 0.50 | 1.00 |
| 10 | 3.33 | 2.00 | 1.00 | 2.00 |
| 20 | 6.67 | 4.00 | 2.00 | 4.00 |
| 50 | 16.67 | 10.00 | 5.00 | 10.00 |
### 9.3 Worked example (script T3)
A warning gives a 20 km damage radius, an uncertainty U of 10 km, and 12 hours. Mobilisation t0 = 1.5 h. R_evac = 20 + 10 = 30 km.
- Walking at 3 km/h: T_need = 1.5 + 30/3 = 11.5 h. Against 12 h this is a 4 percent margin: not enough. Do not rely on it; start at once and use any faster transport for the slowest (children, sick) first.
- Bicycle or cart at 10 km/h: T_need = 1.5 + 30/10 = 4.5 h, a 62 percent margin ((12 − 4.5)/12). Workable.
Hand check: 30/3 = 10, +1.5 = 11.5; 30/10 = 3, +1.5 = 4.5.
### 9.4 What the budget ignores
Roads blocked by traffic, the sick and disabled, the need to carry water, loss of the first day to disagreement, and weather. Where T_need is close to T_available, prefer shelter (section 11) over a march that might end on open ground at the time of impact.

## 10. Method 3: recording a fireball sighting and locating the ground point
Purpose: two or more written sightings at known places allow the ground point under the fireball (and its height) to be estimated, which helps a later search for fragments and checks official estimates. It is **not** needed for your safety and must wait until you are sheltered (section 5).
### 10.1 What to write (form, section 12)
Place and bearing method; clock time (or count from a known time); the azimuth of the point where the fireball first appeared, of its brightest point and where it ended or faded; the elevation angle of each; the duration; colour and any trail; time of the first sound and its type; damage seen. Mark each number "measured" or "estimated".
### 10.2 Geometry (flat plane, valid when stations are within a few tens of kilometres; Earth's curvature ignored)
Coordinates: x east, y north, km. Observer A at (0, 0), observer B at (Bx, 0) (put the x axis along the baseline). Azimuth α from north gives a direction (sin α, cos α). The two lines of sight meet at the ground point P. Solve A + sA·(sin αA, cos αA) = B + sB·(sin αB, cos αB). Height of the fireball above P: h = d tan e, where d is the horizontal distance from the observer to P and e the elevation angle.
### 10.3 Worked example 1 (small scale, script T5): A (0,0), B (10,0); true P = (4,12).
α_A = atan(4/12) = 18.43°. α_B = atan((4−10)/12) = atan(−0.5) = −26.57°, i.e. 333.43°. Solving returns P = (4.00, 12.00) km; d_A = √(4² + 12²) = 12.65 km; an elevation of 30° gives h = 12.65 × tan 30° = 7.30 km (script T6).
### 10.4 Worked example 2 (realistic scale, script T9): A (0,0), B (40,0), ground point P = (30,60), burst height 25 km.
α_A = atan(30/60) = 26.57°; α_B = atan((30−40)/60) = −9.46°, i.e. 350.54°; crossing angle 36.03°; d_A = 67.08 km, d_B = 60.83 km; e_A = atan(25/67.08) = 20.44° (hand check: tan 20.44° = 0.373, 25/67.08 = 0.3727). Solving the two lines returns P = (30.0, 60.0) and h = 67.08 × tan 20.44° = 25.0 km. The recovery is exact because the inputs are exact; the next section shows what real error does.
### 10.5 Error behaviour (script T9, T7)
- An error of 2° in A's azimuth only: P moves to (29.31, 64.13) (4.2 km shift) or (30.62, 56.25) (3.8 km); 2° on both: (32.24, 59.22), a shift of 2.4 km.
- An error of 2° in elevation at A: height error about 2.7 km (25 km becomes 27.7 km).
- Position error is roughly azimuth error (in radians) × range ÷ sin γ, with γ the crossing angle (script T7: at 12 km range, 2° error gives 1.62, 0.84, 0.48, 0.42 km for γ = 15, 30, 60, 90°). Observers on well-separated lines of sight (γ near 90°) do much better than observers nearly in line with the fireball.
- Observers see different parts of the trail unless they agree on a named feature (first appearance, brightest flare, end). Reports of the same feature must be matched by time, not by memory.
- The result is an estimate of the position of one point in the track; it does not give speed, mass or energy.
### 10.6 What the fireball geometry tells a single observer
The apparent angular rate of an object moving at speed v at perpendicular distance d is ω = v/d (rad/s) (script T4). For v = 18.6 km/s: d = 30 km, 35.5°/s; 60 km, 17.8°/s; 100 km, 10.7°/s; 200 km, 5.3°/s. A fireball seen to move across tens of degrees in a few seconds is passing at tens of kilometres; one that barely moves while brightening is heading nearly toward you (ω → 0 when the path points at the observer). This is geometry, not a prediction of where it lands: the object has already been through most of the atmosphere, the blast arrives after a delay (Ch1 §9), and the correct action is Ch1 §11 regardless of apparent direction. Do not run toward a fireball or try to follow it.

## 11. Method 4: action ladder by time available
Table 5. Choose the row for the time left after the event is known (flash seen, or warning received). All times are decisions, not guarantees.
| Time available | Situation | Action |
|---|---|---|
| Seconds to minutes (flash seen, no prior warning) | Ch1 §11 situation | Turn away, move from windows, go to interior room, count (Ch1 §11 steps 1 to 4). |
| Tens of minutes | A warning arrives, event within the hour, size unknown | Shelter in the strongest interior space (A01); fill containers with water; move people away from glass; keep radio on; do not drive into a crowd. |
| Hours (typical of Table 1) | Official warning, small object | Check Table 2; if the predicted zone covers you, decide between shelter (Ch1 §11) and move (section 9). If U is large, move. |
| A day or more | Official warning, unknown size | Section 9 evacuation if the zone covers you; stock water, food and fuel (A01, C10). |
| Weeks to years | Large object, official programme | Not an individual decision. Follow authorities; this book's contribution is C07/C10 stocks and C13 compound-event thinking. |
Stop conditions: stop moving if the route is blocked, if the group is exhausted, or if the arrival time passes; take the best nearby shelter instead. Consequence of inaction: for a small object, mostly glass and fire injuries at a distance; for a damaging one, those inside the zone are at serious risk (Ch1 §9 zones).

## 12. Inspection and tests
- **Form test (paper).** Reproduce Worked example 2 on paper from the inputs only, to verify the form and the arithmetic.
- **Pendulum count test.** Time 60 counts against a watch if available; record the error. If the error exceeds 2 s over 60, recalibrate the length (UNVERIFIED tolerance).
- **Hand-scale test.** Measure the angle between two landmarks of known bearing with the hand scale and compare. Expect 1 to 3° error (UNVERIFIED).
- **Drill.** Time the group from decision to moving (t0) for a drill; replace the ASSUMED 1.5 h.
Pre-printed form (copy by hand): Date; place; method for time and bearing; first sight time / azimuth / elevation; brightest time / azimuth / elevation; end time / azimuth / elevation; duration; sound heard after ___ s; damage; confidence (high/medium/low) per number.
Tangent lookup (script-free, computed by tan θ): 10° 0.176; 20° 0.364; 30° 0.577; 45° 1.000; 60° 1.732 (standard values).

## 13. Failure modes
1. Rumour treated as warning (Table 2 "source" blank).
2. Plan fits only the central estimate; the real point is at the edge of U.
3. Mobilisation time left at the assumed value although a drill showed 3 h.
4. Moving in the wrong direction (toward the corridor).
5. Observers compare notes and agree on one story: use independent sheets first.
6. Compass declination ignored; bearings systematically off.
7. Elevation measured to the wrong feature, height wrong by several kilometres.
8. Recording the sighting instead of sheltering.

## 14. Troubleshooting
Two lines of sight do not cross (parallel or diverging): check azimuth sign and the compass declination; recheck whether both saw the same feature. Rays cross behind the observers: azimuth quoted to the opposite direction. Heights negative or very large: elevation read from the wrong end of the scale. Warning and book disagree: follow the issuing authority.

## 15. Maintenance
Re-calibrate the angle board and pendulum every season; re-measure landmark bearings after any building change; renew the printed form and the walking-speed assumptions yearly; run the drill at least yearly.

## 16. Resource use and environmental limits
Paper, pencil, cord, a weight, a flat board. No power. Night and cloud limit sighting; daylight fireballs are visible only if very bright. Compass readings are corrupted near iron and steel. Walking speeds fall with load, heat, cold, age and terrain.

## 17. Risks and specialist review
Hazard: injury in transit; leaving shelter during the delay window; looking at the flash (Ch1 §2). Needed specialist review: emergency-management planners (evacuation speeds, margins), astronomers or geodesists (bearing and declination procedures, error figures), medical review for the evacuation of the sick. This chapter gives no guidance on weapons or deflection; deflection concepts remain proposed (reference only) for a later chapter.

## 18. Sources and verification status
[S1] Wikipedia, "Asteroid impact prediction" (en.wikipedia.org/wiki/Asteroid_impact_prediction), read 2026-12-03 via scrape; process description, Sentry/NEODyS, blind spot near the Sun, and the table of 13 predicted impacts (warning days, size, location). Tertiary source; table not checked row by row against primary sources except 2008 TC3.
[S2] NASA/JPL CNEOS, "Torino Impact Hazard Scale" (cneos.jpl.nasa.gov/sentry/torino_scale.html), read in full 2026-12-03; definitions and frequency bands quoted in section 2 and 8.
[S3] NASA/JPL CNEOS, "Asteroid 2008 TC3 Strikes Earth: Predictions and Observations Agree" (cneos.jpl.nasa.gov/news/2008tc3.html), search excerpt read 2026-12-03: impact "only 20.5 hours after the discovery"; preliminary orbit indicated impact "within 21 hours"; observations from 26 observatories. Page not opened in full.
Ch1 sources S2 (CNEOS fireball page) and S3 (Planetary Society) are used for the Chelyabinsk numbers and glass injuries.
Verification level: calculation-checked by author script and hand; tables copied from script output; worked examples hand-checked for the first lines (azimuths, d_A, elevation, 11.5 h and 4.5 h). Not verified: all walking and vehicle speeds, mobilisation time, 25 percent margin, hand-scale tolerance, pendulum tolerance, compass declination guidance (no value given), flat-plane approximation accuracy beyond a few tens of km, error rule of thumb σ·R/sin γ (derived from geometry, not sourced), table rows other than 2008 TC3 against primary sources. No field trial, no specialist review, no independent re-run, no print proof.

## 19. Calculation record and hand checks
Script T1: median of sorted hours 1.8, 2.0, 2.7, 3.6, 5.5, 6.7, 7.4, ... is the seventh value, 7.4 h; sum 113.8 h, 113.8 / 13 = 8.75 ≈ 8.8. Script T3: see section 9.3. Script T5/T9: azimuth hand checks in sections 10.3, 10.4. Script T10: 2·atan(10/120) = 2 × 4.764° = 9.53°. The T4 angular rates: 18.6/30 = 0.62 rad/s × 57.296 = 35.5°/s.

## 20. Illustration
Figure C06-F02 (development/illustrations/C06/C06-F02-two-station-fireball-triangulation.svg): plan view of the realistic example (section 10.4), stations A and B, baseline 40 km, lines of sight, ground point P, azimuths and crossing angle, not to scale in the text note but drawn to a plotted scale of 1 mm = 1 km on a 80 × 80 km frame.

## 21. Standard coverage check (20 elements)
Purpose §1; principles §2; prerequisites §3; materials §4; tools and how to make them §6; substitutions §7; steps §8 to §11; drawings §20; measurements §10, §12; formulas and worked examples §9, §10; inspection and tests §12; failure modes §13; troubleshooting §14; maintenance §15; resource use and environmental limits §16; risks §17; cross-references header; sources and verification §18. Condition tiers §5.
