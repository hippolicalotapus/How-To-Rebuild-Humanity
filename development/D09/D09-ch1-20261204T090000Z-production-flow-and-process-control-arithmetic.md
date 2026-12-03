# D09 Ch1 — Production flow and process control: takt time, line balancing, queues, learning curves, control charts and sampling

Additive draft, UTC 2026-12-04. Volume D09 (working title "Industrial engineering and large-scale manufacturing"; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D09_flow_calc.py, output D09_flow_calc.out.txt) with hand checks listed in section 19. Nothing here has been tried in a real works. The worked data sets are invented for illustration and are labelled as such.
Scope: how a group of workshops becomes a repeatable production system on paper, with no computer. No weapon, explosive or toxin content is given or intended.
Cross-references: D05 Ch1 (tolerances, go/no-go gauges, batch sheet); D01 Ch1 (iron production batch plan, source of metal); A07 Ch1A (time and length standards, counting); A04 (forging and layout); A08 (social organisation, labour and apprenticeship); A10 (synthesis and reference). Chapters of A-series volumes not re-read this run.

## 1. Purpose
Give a community with several workshops a quantitative way to (a) decide how fast a product must come out (takt time), (b) split the work across stations (line balancing), (c) predict waiting and stock (Little's law, queue behaviour), (d) forecast labour as people learn (learning curve), (e) detect drift in a process before it makes bad parts (control charts), and (f) decide how many parts to inspect (sampling plans). Every method here is done with pencil, paper and counting.

## 2. Principles
1. Output is limited by the slowest step (the bottleneck). Speeding any other step adds stock, not output.
2. Takt time = available time ÷ demand. It is the pace demanded, not the pace achieved.
3. Little's law: average work-in-process (WIP) = throughput × average lead time. It holds for any stable system, whatever the order of service [S3].
4. A station run near 100% utilisation does not just run full; waiting time grows without bound. At 90% utilisation of a random single-server station the mean time in system is 10 times the bare service time (section 9).
5. People get faster with repetition. A common model: each doubling of cumulative output cuts the average time per unit by a fixed fraction [S2].
6. Natural variation is not a fault. A control chart separates ordinary variation from a change that needs action [S1].
7. Inspect to learn about the process, not to sort good from bad after the fact. Inspection cannot add quality to a part.

## 3. Prerequisites
Counting and recording on paper; a clock or timekeeper (A07 Ch1A: sand-glass, water clock or pendulum counted in swings); a defined product and drawing; tolerance and gauge knowledge (D05 Ch1); a defined workforce and shift length; the arithmetic of this chapter.

## 4. Materials
Paper and pencil (or chalk and slate); ruled forms (section 15); counters (pebbles, beans, notched sticks) for tally; wooden or clay tokens for card systems; shallow trays or marked floor squares for stock; a board for the line plan; gauges per D05.

## 5. Condition tiers
- **Standard** (supplies and clerks available): full takt, balance, control-chart and sampling routines of sections 7–12; one clerk per line keeps the forms.
- **Resource-constrained** (small workshops, shared labour): use takt and the bottleneck rule only; chart the one critical dimension per product with subgroups of 5 and the table in section 10.
- **Emergency** (days, repair of essential items): no charts. Mark a stock limit (a fixed number of trays) between steps so that the line stops itself when full (section 8); inspect the first and last part of each batch with a go/no-go gauge.
- **Last resort**: one craftsperson per whole part; fit and mark each assembly; record a tally of failures per batch. Interchangeability is not assumed.

## 6. Method in one page
1. Fix the product and the demand per shift (section 7).
2. List the tasks, their times (stopwatch substitute: count sand-glass turns or pendulum swings over 10 repeats and average) and their order constraints.
3. Compute takt and the minimum number of stations (section 7).
4. Assign tasks to stations (ranked positional weight, section 7.2); compute efficiency.
5. Set a stock limit between stations; use Little's law to predict lead time (section 8).
6. Plan labour with the learning curve (section 11).
7. Chart the critical dimension and respond by the rules in section 10; choose a sampling plan for incoming material (section 12).
8. Review weekly on the batch sheet (section 15).

## 7. Takt time, task times and line balancing
### 7.1 Takt and the number of stations
Formulas: available time = shift − breaks − setup/cleanup; takt T = available time ÷ demand; minimum stations = ⌈ total task time ÷ cycle time C ⌉, where C ≤ T.
**Worked example 1 (invented).** Shift 480 min; two 15-min breaks and 30 min setup/cleanup. Available 480 − 30 − 30 = 420 min. Demand 60 units: T = 420/60 = 7.0 min per unit. Cycle time chosen C = 7 min or less.

### 7.2 Ranked positional weight (RPW) balancing
Method: for each task, weight = its own time plus the times of all tasks that must follow it (direct and indirect). Assign tasks to stations in order of descending weight, always respecting precedence and never exceeding C in a station; open a new station when nothing fits.
**Worked example 2 (invented task set).** Ten tasks, minutes and predecessors: A4 (none); B3 (A); C6 (A); D2 (B); E5 (B,C); F3 (C); G4 (D,E); H5 (F); I3 (G,H); J2 (I). Total 37 min. Cycle time C = 10 min. Minimum stations = ⌈37/10⌉ = 4.

Weights by script: A 37, C 28, B 19, E 14, F 13, D 11, H 10, G 9, I 5, J 2.

| Station | Tasks (in order assigned) | Load, min |
|---|---|---|
| 1 | A, C | 10 |
| 2 | B, E, D | 10 |
| 3 | F, H | 8 |
| 4 | G, I, J | 9 |

Efficiency = total task time ÷ (stations × C) = 37/(4×10) = 92.5%; balance delay 7.5%. Output at C = 10 min over a 450-min working period is ⌊450/10⌋ = 45 units. RPW is a heuristic, not an optimum; here it reaches the minimum possible station count.
Limitation: real task times vary; plan at 85–90% of C to leave slack (assumption, not a measured figure).

## 8. Stock, lead time and queues
**Little's law** (units: WIP in units, throughput in units/h, lead time in h): WIP = TH × LT.
Worked example 3: 12 units/h × 3.5 h = 42 units in the system. Worked example 4: 40 units in the system at 8 units/h means LT = 40/8 = 5.0 h.
Use: count the units on the floor at a set time, count the finished units per hour, and the lead time follows without timing any single part.

**Utilisation and waiting (single station, random arrivals and service times, M/M/1 model).** Service rate μ, arrival rate λ, utilisation ρ = λ/μ. Mean time in system W = 1/(μ − λ). Mean number in system L = λW. Mean wait before service Wq = ρ/(μ − λ).
Worked example 5: μ = 10 jobs/h. At λ = 9: ρ = 0.90, W = 1/(10 − 9) = 1.0 h, L = 9, Wq = 0.9 h.

| ρ | λ, jobs/h | W, h | L, jobs |
|---|---|---|---|
| 0.50 | 5.0 | 0.20 | 1.0 |
| 0.70 | 7.0 | 0.33 | 2.3 |
| 0.80 | 8.0 | 0.50 | 4.0 |
| 0.90 | 9.0 | 1.00 | 9.0 |
| 0.95 | 9.5 | 2.00 | 19.0 |
| 0.99 | 9.9 | 10.00 | 99.0 |

Figure D09-F01 (development/illustrations/D09/) plots W against ρ. Limitation: the model assumes random timing; a well-regulated station with steady task times waits less, a station with batches and breakdowns waits more. Read it as the shape of the effect, not a prediction.
**Stock limit (card or tray rule).** Allow at most N trays between two stations; the upstream station stops when the trays are full. Choose N from Little's law: N ≈ (demand rate × expected replenishment delay) + a safety allowance. Start generously and reduce one tray at a time while watching stoppages (rule of practice, unverified here).

## 9. Bottleneck rule
Throughput of a line = 1 / (longest station time). Improve the longest station first; recompute after each change because the bottleneck moves. Never raise the stock before a non-bottleneck station: it only lengthens the lead time (Little's law).

## 10. Control charts (X-bar and R) and process capability
**Procedure.** Take subgroups of n = 5 consecutive parts from one process at regular intervals; measure the critical dimension; record each subgroup mean X̄ and range R. After 20–25 subgroups (this chapter's example uses 5 for brevity; too few for real limits), compute the grand mean X̿ and mean range R̄.
Limits: centre line X̿; UCL/LCL = X̿ ± A2·R̄; for R: UCL = D4·R̄, LCL = D3·R̄. Process spread estimate σ̂ = R̄/d2.
Constants (from the first-principles script, section 5 of the output; d2 agrees with a published table to 3 places, see section 19):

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

(Constants derive from the distribution of the range of normal samples: A2 = 3/(d2√n), D3 = max(0, 1 − 3·d3/d2), D4 = 1 + 3·d3/d2.)
**Worked example 6 (invented data, a shaft diameter nominally 10.00 mm).** Five subgroups of 5. Means: 10.010, 10.010, 9.998, 10.022, 9.996. Ranges: 0.04, 0.06, 0.05, 0.05, 0.03. X̿ = 10.0072; R̄ = 0.046. Limits: 10.0072 ± 0.577 × 0.046 = 10.0072 ± 0.0265, i.e. LCL 9.9807, UCL 10.0337; R UCL = 2.114 × 0.046 = 0.0972; σ̂ = 0.046/2.326 = 0.0198 mm.
Capability for limits 9.85–10.15 mm: Cp = (USL − LSL)/(6σ̂) = 0.30/0.1187 = 2.53; Cpk = min(USL − X̿, X̿ − LSL)/(3σ̂) = 0.1428/0.0593 = 2.41. Interpretation: process spread is much smaller than the tolerance. Assumes a stable, roughly normal process; five subgroups cannot justify that.
Reference: for a centred normal process, share outside both limits is about 44 000 ppm at Cpk 0.67, 2700 ppm at 1.00, 66 ppm at 1.33, 0.5 ppm at 1.67 (script).
**Reaction rules (common practice, secondary sources).** Act when: one point beyond a control limit; eight consecutive points on one side of the centre line; a run of six steadily rising or falling points. Stop and look for a cause (tool wear, new material, new operator, temperature) before adjusting; adjusting a stable process increases variation.

## 11. Learning curve for labour planning
Cumulative-average model (Wright): Y = a·X^b with Y the average time per unit over the first X units, a the first-unit time, b = ln(rate)/ln 2. Cumulative total time = a·X^(1+b) [S2].
Worked example 7: rate 80%, a = 100 h: b = −0.3219. Average time for 8 units = 100 × 8^−0.3219 = 51.2 h, total 409.6 h; for 18 units total 709.8 h; the next 10 units cost 709.8 − 409.6 = 300.2 h.

| Cumulative units | 80% curve, avg h | 85% curve, avg h | 90% curve, avg h |
|---|---|---|---|
| 1 | 100.0 | 100.0 | 100.0 |
| 2 | 80.0 | 85.0 | 90.0 |
| 4 | 64.0 | 72.2 | 81.0 |
| 8 | 51.2 | 61.4 | 72.9 |
| 16 | 41.0 | 52.2 | 65.6 |
| 32 | 32.8 | 44.4 | 59.0 |

Fit from data: from two lots, b = (ln Y2 − ln Y1)/(ln X2 − ln X1). Limits: the rate depends on the task (assembly 80–90% is a typical quoted range; not verified here), stops when the method stabilises, and is lost after long breaks. Treat as a planning guess; keep the real record.

## 12. Acceptance sampling (single plan)
Take n items from a lot; accept the lot if defectives ≤ c. Probability of acceptance at a true defect fraction p (binomial): Pa = Σ_{k=0..c} C(n,k) p^k (1−p)^(n−k).

| Plan (n, c) | p = 0.01 | 0.02 | 0.05 | 0.10 | 0.15 |
|---|---|---|---|---|---|
| 20, 0 | 0.818 | 0.668 | 0.358 | 0.122 | 0.039 |
| 50, 1 | 0.911 | 0.736 | 0.279 | 0.034 | 0.003 |
| 80, 2 | 0.953 | 0.784 | 0.231 | 0.011 | 0.000 |

Worked example 8: plan (50, 1) with a lot 5% defective is accepted with probability 0.279; 72% of such lots are rejected. Plan (20, 0) accepts a 5% lot 36% of the time; sampling small samples gives weak protection. Use for incoming bar, bricks, fasteners; for the key dimension use the control chart. Limits: binomial assumes lots large compared with n and random selection.

## 13. Tools and how to make them
- **Tally board**: slate or planed board, ruled with columns for time, count, defect; pebbles in cups for counts, one cup per station.
- **Timing**: use A07 Ch1A (sand-glass or counted pendulum swings); measure 10 repeats and divide, so a timing error of 1 swing is divided by 10.
- **Token/tray system**: a fixed number of wooden tokens per link; a station may work only when it holds a token (section 8).
- **Gauges**: D05 Ch1 section 12 (go/no-go).
- **Range finder for subgroups**: pencil the max and min of each subgroup; R = max − min.
No procedure here ends at "obtain a bought instrument".

## 14. Substitutions
Without paper: slate, bark or planed wood with charcoal; without a clock: counted pendulum swings or hand-clap counts at a steady pace (poor, error unquantified); without 5-part subgroups: use n = 4 (A2 0.729, D4 2.282).

## 15. Paper forms
Station sheet: date, station, product, target time, actual times, defects, stoppage cause. Control chart sheet: subgroup number, five readings, X̄, R, plotted points on a ruled grid with fixed axes. Batch sheet (D05 section 14): lot number, source, sample size n, defectives found, accept or reject.

## 16. Failure modes and troubleshooting
| Symptom | Likely cause | Check |
|---|---|---|
| Stock piles up before one station | That station is the bottleneck | Time 10 cycles; compare to others |
| Output below takt despite balanced line | Stoppages, shift losses, absentees | Log stoppage causes for a week |
| Chart points drift one way | Tool wear, temperature, material lot change | Check tool, compare lots |
| Range chart high, mean fine | Loose fixture, inconsistent operator method | Inspect fixtures, watch method |
| Lot rejected on sampling but chart is fine | Material not from the charted process | Trace lot source |
| Learning gains stall | Method frozen or key worker absent | Review method, train a second worker |
| Wait times explode | Station near full utilisation | Add capacity or smooth arrivals |

## 17. Maintenance, resource use and environmental limits
Maintenance: keep forms dry and duplicated; recalibrate gauges against D05 references; review chart limits whenever tooling or material changes (limits are only valid for the data they came from). Resource use: paper, labour for measurement (about one subgroup of 5 per half hour is an assumption). Environmental: cold or heat changes dimensions (D05 section 9) and operator speed; write the temperature on the sheet; poor light increases measurement error.

## 18. Risks and cross-references
Risks: pace pressure from takt can cause injuries and fatigue; set breaks first, then the takt. Mechanised lines need guards and lockout procedures (to be written in a later D09 chapter; not covered here). Misreading charts leads to over-adjustment. Specialist review (industrial engineer, safety officer) is required before use in a real works. Cross-references as in the header.

## 19. Sources and verification status
- [S1] Control chart constants: d2 and d3 values read from https://www.spcforexcel.com/help/control-chart/constants on 2026-12-04; they agree with the script to 3 places except d3 for n = 4 (script 0.8798, page 0.8794, a 0.0004 difference, cause unknown). A2, D3 and D4 were not on that page; they are from the script's first-principles derivation (formulas as in section 10), not read from a table. A2 = 0.577 and D4 = 2.114 for n = 5 also match values recalled by the author; unverified against a printed table (a York University table was found by search but not opened).
- [S2] Wright learning-curve formula, b = log(rate)/log 2 and the 18-unit example (about $14 194 at $20/h with a 100 h first unit and 80% rate; the script's 709.8 h × $20 = $14 196 differs by rounding of b): https://maaw.info/LearningCurveSummary.htm read 2026-12-04.
- [S3] Little's law: formula stated from the author's recollection and a search result title only; no primary text read. UNVERIFIED sourcing (the identity itself is standard).
- M/M/1 formulas: from recollection, checked only by internal consistency (L = λW, Wq = ρW... verified numerically in script rows). UNVERIFIED against a text.
- Reaction rules (8 on one side, 6 trending): from the author's recollection of common practice; UNVERIFIED.
- Learning-rate ranges, 85–90% planning factor and subgroup frequency: assumptions, UNVERIFIED.
- Hand checks: takt 420/60 = 7; station efficiency 37/40 = 92.5%; W at ρ = 0.9 equals 1/(10 − 9) = 1.0; 80% curve average at 8 units 51.2 (= 100 × 0.8^3); X̿ and R̄ means; Cpk 0.1428/0.0593 = 2.41.
- Not done: no real time study, no field test, no second-person calculation re-run, no specialist review, no print proof.

## 20. Proposed next chapters (not approved)
Factory layout and material flow; maintenance planning and spare parts (reliability, Weibull); power distribution in a works (shafting, belts: cross-reference D05, A05); pattern and mould making for repetitive casting; jigs and fixtures; standard work and job instruction; costing and exchange of goods (A08); bulk materials handling; safety management for mechanised shops; scale-up from workshop to plant.
