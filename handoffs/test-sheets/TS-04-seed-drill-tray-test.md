# TS-04 Seed-drill tray test (swath uniformity)

**Purpose.** Measure how evenly a hand broadcast or a ground-wheel seeder places seed across a swath, as in A02 seed-rate chapter s.8.6 (tray test, plate A02-P04) and s.8.8 (drill calibration). The chapter's example data are **invented** (example CV 17 %, mean 2.15 g against a 2.00 g target); no real measurement exists yet.

**Time.** 45 minutes. **Cost.** Nothing; use cheap grain, bird seed or dry beans you can sweep up again.

## Materials
- Ten shallow trays or cloth squares of 0.1 m² (for example 0.25 m × 0.40 m), with a cloth or straw lining to stop bounce.
- A kitchen scale to 1 g (0.1 g is better) or the balance of D10 Ch1, a bucket, tape measure, a 10 m line, pegs.
- 300-500 g of seed, enough for the pass and the spills.
- Weather: still air.

## Steps
1. Mark a 10 m run and a 3.0 m wide swath. Lay the ten trays in a line across the swath at mid-length (9 m of trays are not needed; leave about 0.3 m between them).
2. Decide the target: for 20 g/m² on a 0.1 m² tray the mean should be 2.00 g (A02 s.8.6). If you test a different rate, mean per tray = rate (g/m²) × 0.1.
3. Walk one pass at working pace along the line, broadcasting by your normal motion (or pull the drill with its feed set as planned).
4. Weigh the seed in each tray; record. Add the weighed seed back to the bucket. Do a second pass to compare.
5. Compute mean, standard deviation (SD) and CV = 100 × SD ÷ mean.

## Expected readings
- Target mean 2.00 g per tray at 20 g/m².
- Chapter's invented example: mean 2.15 g, SD 0.37 g, CV 17 %. A usable hand broadcast is a judgment: the chapter does not state a pass limit; record yours and compare after practice. Reproduce the example arithmetic: `python3 review/calc/a02_seed_rate_checks.py`.

## Results table (blank)
| Pass | Tray 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Mean (g) | SD (g) | CV (%) | Mean vs target (%) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | | | | | |
| 2 | | | | | | | | | | | | | | |
| Drill, wheel setting ___ | | | | | | | | | | | | | | |

Pattern noticed (low trays, edges, centre): ______________________________
Correction made to the handful or feed gate: ______________________________

Tester: ____________  Date: __________  Seed and lot: __________
