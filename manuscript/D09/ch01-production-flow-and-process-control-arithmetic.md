# D09 Chapter 1. Production flow and process control: takt, balance, queues, learning curves, charts and sampling

Volume D09, Industrial engineering and large-scale manufacturing. Status: DONE (manuscript chapter). Verification level: calculation-checked by script and hand; nothing here has been tried in a real works; the worked data sets are invented and are labelled as such. Folds in `development/D09/D09-ch1-20261204T090000Z-production-flow-and-process-control-arithmetic.md` in full, with added warnings, worked examples, an operating procedure, a quick-reference table and a figure list. Scripts: `calc/D09_flow_calc.py` (output `calc/D09_flow_calc.out.txt`) and `calc/D09_ch01_extra.py` (output `calc/D09_ch01_extra.out.txt`).

## 1. Purpose and when to use this chapter

A community with several workshops can make a product in a repeatable, countable way if it can answer six questions with pencil and paper:

1. How fast must the product come out? (takt time, section 7)
2. How should the work be split across stations? (line balancing, section 7)
3. How much stock will sit between stations, and how long will a job take to get through? (Little's law and queues, section 8)
4. How many hours will the work take as people learn? (learning curve, section 11)
5. Is the process drifting toward bad parts? (control charts, section 10)
6. How many parts must be inspected to trust a lot? (sampling, section 12)

Use this chapter when two or more people work on one product, when parts must fit, or when the same item will be made more than a few times. It does not need a computer. It does not replace D05 ch 1 (tolerances and gauges), which supplies the measurement the charts rely on.

## 2. Warnings first

1. **Set breaks, guards and rest before takt.** The takt time is computed from time left after breaks, meals, setup and cleaning. A takt that ignores them is a rate no one can sustain, and the shortfall is made up by hurrying, which injures hands and backs. Never raise the target to recover a lost hour by cutting a break.
2. **Pace pressure injures.** Fast repeated cycles at saws, presses, hammers and lathes cause lost fingers. If injuries or near misses rise after a change in pace, return to the old pace and look for the cause before trying again.
3. **Mechanised lines need guards and lockout.** Belts, shafting, gears and press tools must be guarded and locked out for clearing, cleaning and adjustment. The procedure is in D09 ch 6 (safety management for mechanised shops). Until it is written, apply A09 ch 1 and D05 safety sections and stop work on any machine that cannot be stopped and locked by the person working on it.
4. **Do not use a chart to punish a person.** Charts show the process. Blaming a worker for common-cause variation causes concealment, which destroys the records the system depends on.
5. **A stock limit is not a licence to stop for safety reasons.** Anyone may stop a station that is unsafe. A station that stops itself because its output trays are full is a different thing and is intended.
6. **Do not accept a lot on sampling alone where failure endangers life.** Pressure vessels, lifting gear, hooks, chain, brake parts and safety valves are proof-tested one by one (A05 ch 10, A09, D05), never accepted on a sample.
7. **Cold, heat and poor light** change both dimensions and operator speed; write the temperature on the sheet (D05).

## 3. Prerequisites

Counting and recording on paper; a clock or timekeeper (A07 ch 4: sand-glass, water clock or pendulum counted in swings); a defined product and drawing; tolerance and gauge knowledge (D05 ch 1); a defined workforce and shift length; the arithmetic of this chapter. Exponents and logarithms are used only in section 11, and the table there avoids needing them.

## 4. Materials and units

Paper and pencil (or chalk and slate); ruled forms (section 15); counters (pebbles, beans, notched sticks) for tally; wooden or clay tokens for card systems; shallow trays or marked floor squares for stock; a board for the line plan; gauges per D05.

Units: time in minutes (min) and hours (h); throughput (TH) in units per hour; work in process (WIP) in units; lead time (LT) in hours; utilisation as a fraction (rho); dimensions in millimetres (mm).

## 5. Condition tiers

- **Standard** (supplies and clerks available): the full takt, balance, control-chart and sampling routines of sections 7 to 12. One clerk per line keeps the forms.
- **Resource-constrained** (small workshops, shared labour): use takt and the bottleneck rule only; chart the one critical dimension per product with subgroups of 5 and the table in section 10.
- **Emergency** (days, repair of essential items): no charts. Mark a stock limit (a fixed number of trays) between steps so the line stops itself when full (section 8). Inspect the first and last part of each batch with a go/no-go gauge.
- **Last resort**: one craftsperson per whole part; fit and mark each assembly; record a tally of failures per batch. Interchangeability is not assumed.

## 6. Method in one page

1. Fix the product and the demand per shift (section 7).
2. List the tasks, their times (a stopwatch substitute: count sand-glass turns or pendulum swings over 10 repeats and average) and their order constraints.
3. Compute takt and the minimum number of stations.
4. Assign tasks to stations by ranked positional weight; compute efficiency.
5. Set a stock limit between stations; use Little's law to predict lead time.
6. Plan labour with the learning curve.
7. Chart the critical dimension and respond by the rules in section 10; choose a sampling plan for incoming material.
8. Review weekly on the batch sheet (section 15).

## 7. Takt time, task times and line balancing

### 7.1 Takt and the number of stations

Available time = shift length minus breaks minus setup and cleanup. Takt T = available time divided by demand. Minimum number of stations = the next whole number at or above (total task time divided by cycle time C), where C is not more than T.

Worked example 1 (invented). Shift 480 min; two 15 min breaks and 30 min setup and cleanup. Available time = 480 - 30 - 30 = 420 min. Demand 60 units: T = 420 / 60 = 7.0 min per unit. For a demand of 50 units, T = 420 / 50 = 8.4 min. Choose a cycle time C at or below T.

### 7.2 Ranked positional weight (RPW) balancing

Method. For each task, its weight is its own time plus the times of all tasks that must follow it, directly or indirectly. Assign tasks to stations in order of descending weight, always respecting the order of tasks and never exceeding C in a station. Open a new station when nothing fits.

Worked example 2 (invented task set). Ten tasks, with minutes and predecessors: A 4 (none); B 3 (A); C 6 (A); D 2 (B); E 5 (B, C); F 3 (C); G 4 (D, E); H 5 (F); I 3 (G, H); J 2 (I). Total work 37 min. Cycle time C = 10 min. Minimum stations = ceiling of 37 / 10 = 4.

Weights (script): A 37, C 28, B 19, E 14, F 13, D 11, H 10, G 9, I 5, J 2.

| Station | Tasks (in order assigned) | Load (min) |
|---|---|---|
| 1 | A, C | 10 |
| 2 | B, E, D | 10 |
| 3 | F, H | 8 |
| 4 | G, I, J | 9 |

Efficiency = total task time / (stations x C) = 37 / (4 x 10) = 92.5 percent; balance delay is 7.5 percent. Output at C = 10 min over a 450 min working period is 45 units (floor of 450 / 10). RPW is a heuristic, not an optimum; here it reaches the minimum possible station count.

Limitation. Real task times vary. Plan station loads at 85 to 90 percent of C to leave slack [UNVERIFIED rule of practice]. In the example, stations 1 and 2 are loaded to 100 percent of C and will wait on each other whenever one runs slow; the limit of 9 min (90 percent) would need a fifth station or a cycle time of 11 min. Decide on purpose and write the choice on the line plan.

### 7.3 Procedure for setting a line up

1. Time each task ten times; average. Write times on cards, one card per task, with the predecessor letters.
2. Compute takt. Compute the minimum number of stations. If it is more than the workers available, either lengthen the cycle (and accept less output) or split a task (section 7.4).
3. Lay the cards out in order of weight. Move them to stations by the RPW rule. Draw the result on the board.
4. Run the line for one shift, timing the longest station, stoppages and stock between stations.
5. Compare the actual output with the plan, find the longest station (section 9), and rebalance once. Do not rebalance more often than once a week: the first week is for learning (section 11).

### 7.4 Splitting or merging tasks

A task longer than C cannot be put in any single station. Split it into sub-tasks if the work allows (drilling then reaming), or give it two stations working in parallel on alternate units (each gets time 2C per unit). Parallel stations need identical tools and jigs (D09 ch 4).

## 8. Stock, lead time and queues

### 8.1 Little's law

For a stable system, average work in process equals throughput times average lead time (WIP = TH x LT) [S3]. The law holds whatever the order in which jobs are served.

Worked example 3. 12 units/h x 3.5 h = 42 units in the system. Worked example 4. 40 units in the system at 8 units/h gives LT = 40 / 8 = 5.0 h. Use: count the units on the floor at a set time, count finished units per hour, and the lead time follows without timing any single part.

### 8.2 Utilisation and waiting for one station

Model: random arrivals and random service times at a single station (the M/M/1 model). Let mu be the service rate, lambda the arrival rate, rho = lambda / mu. The mean time in the system is W = 1 / (mu - lambda). The mean number in the system is L = lambda W. The mean wait before service is Wq = rho / (mu - lambda).

Worked example 5. mu = 10 jobs/h. At lambda = 9: rho = 0.90, W = 1 / (10 - 9) = 1.0 h, L = 9, Wq = 0.9 h. Added example (script): if the same station is made twice as fast (mu = 20) with the same arrivals (lambda = 9), W falls from 1.0 h to 0.091 h, an eleven-fold drop for a doubling of capacity. This is why a station near full load is more expensive than it looks.

| rho | lambda (jobs/h) | W (h) | L (jobs) |
|---|---|---|---|
| 0.50 | 5.0 | 0.20 | 1.0 |
| 0.70 | 7.0 | 0.33 | 2.3 |
| 0.80 | 8.0 | 0.50 | 4.0 |
| 0.90 | 9.0 | 1.00 | 9.0 |
| 0.95 | 9.5 | 2.00 | 19.0 |
| 0.99 | 9.9 | 10.00 | 99.0 |

Figure D09-F01 plots W against rho. Limitation: the model assumes random timing. A well-regulated station with steady task times waits less; a station with batches and breakdowns waits more. Read the table as the shape of the effect, not a prediction. At 90 percent utilisation the mean time in system is ten times the bare service time (1/mu = 0.1 h gives W = 1.0 h).

### 8.3 Stock limit (card or tray rule)

Allow at most N trays between two stations. The upstream station stops when the trays are full, and starts again when one is taken. Choose N from Little's law: N is about (demand rate x expected replenishment delay) plus a safety allowance. Worked example 6 (invented): demand 6 trays per hour, replenishment delay 0.75 h gives 4.5, so allow 5 trays plus 1 safety, 6 in all. Start generously and reduce one tray at a time while watching stoppages [rule of practice, UNVERIFIED].

## 9. The bottleneck rule

Throughput of a line = 1 / (longest station time). Improve the longest station first, and recompute after each change because the bottleneck moves. Never raise the stock before a non-bottleneck station: it only lengthens the lead time (Little's law).

Worked example 7. In the balanced line of section 7.2 the station times are 10, 10, 8 and 9 min. The line makes 6 units per hour (60 / 10). Improve station 2 from 10 to 8 min: the line still makes 6 units per hour, because station 1 is also at 10 min. The bottleneck is now station 1 alone. Only after station 1 is improved does output rise. This is why one improvement often seems to do nothing: look for the next-longest station.

## 10. Control charts (X-bar and R) and process capability

### 10.1 Procedure

1. Choose the one dimension that matters most (a bore, a thread pitch, a weight, a moisture).
2. Take subgroups of n = 5 consecutive parts from one process at regular intervals, for example one subgroup per half hour [UNVERIFIED interval]. Measure the dimension with the gauge or instrument of D05 and D10.
3. Record each subgroup mean X-bar and range R (largest minus smallest).
4. After 20 to 25 subgroups compute the grand mean X-double-bar and the mean range R-bar. (The example below uses 5 for brevity; five subgroups are too few for real limits.)
5. Limits: centre line = X-double-bar; for the mean chart, UCL and LCL = X-double-bar plus or minus A2 R-bar; for the range chart, UCL = D4 R-bar and LCL = D3 R-bar. The process spread is estimated as sigma-hat = R-bar / d2.

Constants (script, first-principles derivation; d2 agrees with a published table to three places, see section 21):

| n | d2 | A2 | D3 | D4 |
|---|---|---|---|---|
| 2 | 1.128 | 1.880 | 0 | 3.267 |
| 3 | 1.693 | 1.023 | 0 | 2.575 |
| 4 | 2.059 | 0.729 | 0 | 2.282 |
| 5 | 2.326 | 0.577 | 0 | 2.114 |
| 6 | 2.534 | 0.483 | 0 | 2.004 |
| 7 | 2.704 | 0.419 | 0.076 | 1.924 |
| 8 | 2.847 | 0.373 | 0.136 | 1.864 |
| 9 | 2.970 | 0.337 | 0.184 | 1.816 |
| 10 | 3.078 | 0.308 | 0.223 | 1.777 |

The constants come from the distribution of the range of normal samples: A2 = 3 / (d2 sqrt(n)), D3 = max(0, 1 - 3 d3 / d2), D4 = 1 + 3 d3 / d2.

### 10.2 Worked example 8 (invented data; a shaft diameter nominally 10.00 mm)

Five subgroups of 5. Means: 10.010, 10.010, 9.998, 10.022, 9.996. Ranges: 0.04, 0.06, 0.05, 0.05, 0.03. X-double-bar = 10.0072; R-bar = 0.046. Limits: 10.0072 plus or minus 0.577 x 0.046 = 10.0072 plus or minus 0.0265, so LCL 9.9807 and UCL 10.0337. Range UCL = 2.114 x 0.046 = 0.0972. sigma-hat = 0.046 / 2.326 = 0.0198 mm.

Capability against limits 9.85 to 10.15 mm: Cp = (USL - LSL) / (6 sigma-hat) = 0.30 / 0.1187 = 2.53. Cpk = min(USL - X-double-bar, X-double-bar - LSL) / (3 sigma-hat) = 0.1428 / 0.0593 = 2.41. The process spread is much smaller than the tolerance. This assumes a stable, roughly normal process, which five subgroups cannot justify.

Reference (script): for a centred normal process, the share outside both limits is about 44 000 ppm at Cpk 0.67, 2 700 ppm at 1.00, 66 ppm at 1.33 and 0.5 ppm at 1.67.

### 10.3 Reaction rules

Common practice (secondary sources, [UNVERIFIED]): act when one point lies beyond a control limit; when eight consecutive points lie on one side of the centre line; or when six points in a row rise or fall steadily. On a signal, stop and look for a cause (tool wear, new material lot, new operator, temperature, loose fixture) before adjusting. **Adjusting a stable process increases variation.** Write the cause found on the chart sheet.

## 11. Learning curve for labour planning

Cumulative-average model (Wright): Y = a X^b, where Y is the average time per unit over the first X units, a is the first-unit time and b = ln(rate) / ln 2. The cumulative total time is a X^(1+b) [S2].

Worked example 9. Rate 80 percent, a = 100 h: b = -0.3219. The average time for 8 units is 100 x 8^(-0.3219) = 51.2 h, total 409.6 h. For 18 units the total is 709.8 h, so the next 10 units cost 709.8 - 409.6 = 300.2 h. Added example (script): at 85 percent with a first-unit time of 60 h, the first 12 units total 402.1 h.

| Cumulative units | 80 percent curve, avg h | 85 percent, avg h | 90 percent, avg h |
|---|---|---|---|
| 1 | 100.0 | 100.0 | 100.0 |
| 2 | 80.0 | 85.0 | 90.0 |
| 4 | 64.0 | 72.2 | 81.0 |
| 8 | 51.2 | 61.4 | 72.9 |
| 16 | 41.0 | 52.2 | 65.6 |
| 32 | 32.8 | 44.4 | 59.0 |

Fit from data: from two lots, b = (ln Y2 - ln Y1) / (ln X2 - ln X1). With 80 and 51.2 h averages at 2 and 8 units, b = -0.3219, a rate of 0.80.

Limits. The rate depends on the task (80 to 90 percent for assembly is a commonly quoted range [UNVERIFIED]); it stops when the method is frozen; it is lost after long breaks and when a trained worker leaves. Treat the curve as a planning guess and keep the real record.

## 12. Acceptance sampling (single plan)

Take n items from a lot; accept the lot if the number of defectives is c or fewer. The probability of acceptance at a true defect fraction p (binomial) is Pa = sum for k = 0 to c of C(n, k) p^k (1 - p)^(n - k).

| Plan (n, c) | p = 0.01 | 0.02 | 0.05 | 0.10 | 0.15 |
|---|---|---|---|---|---|
| 20, 0 | 0.818 | 0.668 | 0.358 | 0.122 | 0.039 |
| 50, 1 | 0.911 | 0.736 | 0.279 | 0.034 | 0.003 |
| 80, 2 | 0.953 | 0.784 | 0.231 | 0.011 | 0.000 |

Worked example 10. Plan (50, 1) with a lot 5 percent defective is accepted with probability 0.279, so 72 percent of such lots are rejected. Plan (20, 0) accepts a 5 percent lot 36 percent of the time; small samples give weak protection. Use sampling for incoming bar, bricks and fasteners; for the key dimension use the control chart. Limits: the binomial form assumes lots large compared with n and random selection (draw items from different places in the lot, not from the top of the pile).

## 13. Tools and how to make them

- **Tally board**: slate or planed board ruled with columns for time, count and defect; pebbles in cups for counts, one cup per station.
- **Timing**: use A07 ch 4 (sand-glass, water clock or counted pendulum swings). Time 10 repeats and divide, so a one-swing error becomes a tenth.
- **Token and tray system**: a fixed number of wooden tokens per link; a station may work only when it holds a token (section 8).
- **Gauges**: go/no-go gauges per D05 ch 1.
- **Range keeping**: pencil the largest and smallest reading of each subgroup; R = largest minus smallest.
No procedure here ends at "obtain a bought instrument".

## 14. Substitutions

Without paper: slate, bark or planed wood with charcoal. Without a clock: counted pendulum swings or hand-clap counts at a steady pace (poor; error unquantified). Without subgroups of 5: use n = 4 (A2 0.729, D4 2.282).

## 15. Paper forms (print and copy)

- Station sheet: date; station; product; target time; actual times; defects; stoppage cause.
- Control chart sheet: subgroup number; five readings; X-bar; R; plotted points on a ruled grid with fixed axes.
- Batch sheet (D05 ch 1): lot number; source; sample size n; defectives found; accept or reject.
- Line plan card: station number; tasks; load in minutes; cycle time; operator; date.

## 16. Failure modes and troubleshooting

| Symptom | Likely cause | Check |
|---|---|---|
| Stock piles up before one station | That station is the bottleneck | Time 10 cycles; compare with the others |
| Output below takt despite a balanced line | Stoppages, shift losses, absences | Log stoppage causes for a week |
| Chart points drift one way | Tool wear, temperature, material lot change | Check the tool; compare lots |
| Range chart high, mean fine | Loose fixture, inconsistent method | Inspect fixtures; watch the method |
| Lot rejected on sampling but chart is fine | Material not from the charted process | Trace the lot source |
| Learning gains stall | Method frozen or key worker absent | Review the method; train a second worker |
| Wait times explode | Station near full utilisation | Add capacity or smooth arrivals |
| Improvement changes nothing | Bottleneck has moved or tied | Re-time every station (section 9) |
| Quota met but injuries rise | Pace too high for the breaks and guards | Lengthen takt; review D09 ch 6 |

## 17. Maintenance, resource use and environmental limits

Keep forms dry and duplicated. Recalibrate gauges against D05 references. Review chart limits whenever tooling or material changes (limits are valid only for the data they came from). The measurement load is about one subgroup of 5 per half hour [assumption]. Cold and heat change dimensions (D05) and operator speed; write the temperature on the sheet. Poor light increases measurement error.

## 18. Quick-reference card

| Question | Formula |
|---|---|
| Takt | T = (shift - breaks - setup) / demand |
| Stations | ceiling of (total task time / C) |
| Efficiency | total task time / (stations x C) |
| Line output | 1 / longest station time |
| Stock | WIP = TH x LT |
| Wait at one station | W = 1 / (mu - lambda) |
| Chart limits (n = 5) | X-double-bar plus or minus 0.577 R-bar; R UCL = 2.114 R-bar |
| Spread | sigma-hat = R-bar / 2.326 |
| Learning | Y = a X^b, b = ln(rate) / ln 2 |
| Acceptance | Pa = sum C(n,k) p^k (1-p)^(n-k) |
| Always | breaks and guards before takt; proof-test life-safety parts one by one |

## 19. Risks and specialist review

Pace pressure, over-adjustment from misread charts, and the substitution of sampling for proof testing are the risks (section 2). A real works should have an industrial engineer and a safety officer review any line before use.

## 20. Cross-references and proposed chapters

D05 ch 1 (tolerances, gauges, batch sheet); D01 ch 1 (iron production batch plan, source of metal); A07 ch 1 (fair tests and error), ch 4 (time and length standards); A04 (forging and layout); A08 (labour, trade; B v08-c03 and c04); A09 ch 1 (shop hazards); A10 (reference tables); D10 ch 5 (uncertainty and calibration, the record side of measurement). Within this volume: ch 2 (layout and flow), ch 3 (power), ch 4 (jigs), ch 5 (maintenance), ch 6 (safety), ch 7 (training), ch 8 (planning), ch 9 (scale-up), ch 10 (quality), ch 11 (community work organisation), ch 12 (forms).

## 21. Figure list (for the illustrator)

- D09-F01 (exists in development): mean time in system W against utilisation rho for mu = 10 jobs/h, with the points of the table.
- D09-F02: line-balance board for worked example 2: ten task cards with arrows for precedence, four stations with loads.
- D09-F03: a station with an input tray and an output tray limit (token rule), with the token cup.
- D09-F04: X-bar and R chart on a ruled grid with the example's five points and the limit lines.
- D09-F05: learning-curve plot for 80, 85 and 90 percent rates on a log-log grid.
- D09-F06: operating-characteristic curves for the three sampling plans (Pa against p).

## 22. Verification notes and sources

- [S1] Control chart constants: d2 and d3 values read from https://www.spcforexcel.com/help/control-chart/constants on 2026-12-04. They agree with the script to 3 places except d3 for n = 4 (script 0.8798, page 0.8794; cause unknown). A2, D3 and D4 were not on that page; they come from the script's first-principles derivation, not from a table. A2 = 0.577 and D4 = 2.114 for n = 5 match values the original author recalled; [UNVERIFIED] against a printed table.
- [S2] Wright learning-curve formula and the 18-unit example: https://maaw.info/LearningCurveSummary.htm read 2026-12-04. The page's dollar figure differs from the script by rounding of b.
- [S3] Little's law: formula stated from the original author's recollection and a search-result title only; no primary text read. The identity itself is standard; sourcing [UNVERIFIED].
- M/M/1 formulas: from recollection, checked by internal consistency in the script rows. [UNVERIFIED] against a text.
- [UNVERIFIED]: reaction rules (8 on one side, 6 trending), learning-rate ranges, the 85 to 90 percent planning factor, subgroup interval, tray safety allowance.
- Hand checks: takt 420/60 = 7; efficiency 37/40 = 92.5 percent; W at rho 0.9 = 1.0; 80 percent curve average at 8 units 51.2 (100 x 0.8^3); X-double-bar and R-bar means; Cpk 0.1428/0.0593 = 2.41. Re-run this session: all script outputs regenerated and matched the tables; the extra script checks takt for 50 units (8.4 min), Little tray count (4.5), bottleneck tie, fit of b and the 85 percent total (402.1 h).
- Not done: real time study, field test, second-person calculation re-run, specialist review, print proof.
