# TS-03 Pendulum period

**Purpose.** Check that a pendulum of the chapter's length beats at the claimed rate, so the same pendulum can serve as a stopwatch for pulse and breathing counts (A03 wound-care s.5.4, A01 Ch4 first-aid CPR rhythm arithmetic) and as a length standard (A07 Ch1A: seconds pendulum is 0.9910 m at the equator and 0.9962 m at the pole, about 0.994 m at Alberta's gravity).

**Time.** 20 minutes. **Cost.** Nothing.

## Materials
- Thin string or thread that does not stretch, a small dense bob (a nut, a stone, a lead fishing weight) of at most 5 cm diameter, a steady beam or door-frame hook, a ruler or tape (or the metre stick you made, A04/A07), a clock or watch with seconds (phone clock is fine for this test), pen.
- Still indoor air. No fans.

## Steps
1. Tie the bob to the string. Hang it so the distance from the pivot (the fixed knot) to the **centre of the bob** is exactly 0.994 m. Measure twice. Record the length.
2. Pull the bob aside by about 10 degrees (a hand's width at 1 m) and release without pushing.
3. Count 50 full swings (out and back is one swing period of the pendulum; one **beat** is each pass, which is half of that). Define your count: ______ (A07 Ch1A defines the seconds pendulum as one beat per second, i.e. 2 s per out-and-back).
4. Time 50 out-and-back swings with the clock. Divide to get the period T = time ÷ 50.
5. Repeat 3 times. Repeat with a 20-degree start to see the amplitude effect, and with a 1.000 m length.

## Expected readings (calculation: T = 2π√(L/g) with g = 9.81 m/s²)
| Length L (pivot to bob centre) | Period T (out and back) | 50 periods |
|---|---|---|
| 0.994 m | 2.000 s | 100.0 s |
| 1.000 m | 2.006 s | 100.3 s |

A 10 degree start differs from the small-angle value by about 0.2 %; a 20 degree start by about 0.8 %. If the string stretches or the bob is large (A07 Ch1A Table 4 correction: (2/5)r²/l for a sphere), the period changes: note them. g varies with latitude and height (9.78-9.83), so a period error under 0.3 % is as good as this test can say.

## Results table (blank)
| Run | Length L (m) | Start angle | Time for 50 periods (s) | T = time ÷ 50 (s) | Error vs expected (%) |
|---|---|---|---|---|---|
| 1 | | 10 deg | | | |
| 2 | | 10 deg | | | |
| 3 | | 10 deg | | | |
| 4 | | 20 deg | | | |
| 5 | 1.000 | 10 deg | | | |

Mean T at 0.994 m, 10 degrees: ______ s. Within 0.5 % of 2.000 s?  Yes / No.
Pulse use: count the pendulum beats in 30 s (expected 15 out-and-back swings): ______.

Tester: ____________  Date: __________


## Part B (added 2026-12-04 by X3): the CPR metronome lengths
**Why.** A01 Ch4B s.9.11 (development/A01/A01-ch4-20261204T020549Z-first-aid-panels-cold-injury-heat-illness-splints-and-cpr-metronome.md) says a pendulum can set the chest-compression rate: one beat on each extreme of the swing, so one beat is half the period, T = 2 pi sqrt(L/g). This part checks the three lengths it prints. It does not test CPR and is not a substitute for a first-aid course.

**Steps.** Use the string, bob and pivot of Part A. Hang the bob at each length in the table (pivot to bob centre). Start a swing of a few degrees. Count 100 beats (each pass through the extreme counts as one beat, so 100 beats are 50 full swings) with the clock and record the time. Repeat once.

**Expected readings (calculation, g = 9.81 m/s2; reproduced in review/calc/X3_packet_spotchecks_20261204.py).**
| Rate per minute | Beat interval (s) | Period (s) | Length L (cm) | Time for 100 beats (s) |
|---|---|---|---|---|
| 100 | 0.600 | 1.200 | 35.8 | 60.0 |
| 110 | 0.545 | 1.091 | 29.6 | 54.5 (the chapter says about 55 s) |
| 120 | 0.500 | 1.000 | 24.8 | 50.0 |
A 1 cm error in L changes the rate by about 1.8 per minute (chapter). A 24.8 cm length is the same as a pendulum whose period is 1.000 s, so it beats a full swing every second.

**Results table (blank).**
| Rate target | L used (cm) | Time for 100 beats, run 1 (s) | Run 2 (s) | Beats per minute = 6000 / time | Within 3 per minute of target? |
|---|---|---|---|---|---|
| 100 | | | | | |
| 110 | | | | | |
| 120 | | | | | |
Tester: ____________  Date: __________
