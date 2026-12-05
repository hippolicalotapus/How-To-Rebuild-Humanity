# D09 Chapter 5. Maintenance planning, spares and reliability

Volume D09, Industrial engineering and large-scale manufacturing. Status: complete draft (manuscript chapter). Verification level: arithmetic checked by script (`calc/ch05_calc.py`, output `calc/ch05_calc.out.txt`); no maintenance scheme here has been tried in a works. The failure log, failure rates, lead times, costs and Weibull parameters are invented worked data and every one is marked [UNVERIFIED]; the list is in section 21. Sources folded in: `central-alberta-library/v09-c02-steel-machine-tools.md` (Part 10.2 process discipline and maintenance, bearings and lubrication in Part 8, Part 6.5 grindstone care) and `central-alberta-library/v09-c02-steel-machine-tools-pass3-addendum.md` (section P3.6 cutter register, P3.14.7 first products, which parts to make first) and the pass-4 addendum section P4.5 (first month with a salvaged machine, machine file, log book). Reliability formulas are from the author's recollection of standard methods and are marked where used. The development document `development/D09/D09-ch1-20261204T090000Z-production-flow-and-process-control-arithmetic.md` proposed this chapter (its section 20).

Region: "central Alberta" marks places where cold, ice and dry winter air change the numbers (section 15).

## 1. Purpose and when to use this chapter

Every machine in the works will stop. The choice is whether it stops when the foreman chose, with the part on the shelf, or mid-batch with the shop idle and the spare yet to be made. With a dozen machines on one line shaft (D09 ch 3) an unplanned stop costs far more than a planned one. Use this chapter to:

1. keep a machine log and turn it into a failure rate (sections 6 and 7);
2. decide how many spares to hold and when to make more (sections 8 and 9);
3. decide between fixed-age replacement and running to failure (section 10);
4. plan weekly, yearly and condition-based stops (sections 11 to 13);
5. price a stop to the line (section 14) and organise the people (section 16).

It does not teach how to repair, lubricate or align a particular machine (D05 ch 5, ch 6, ch 12; D09 ch 3) or how to clean and test a salvaged machine for the first time (baseline P4.5). It decides which repairs, and when.

## 2. Warnings first

1. **Stop, isolate and lock before any work on a machine.** The person working holds the key; nothing is touched until it has stopped moving. A line shaft coasts for tens of seconds after the drive is cut (D09 ch 3 section 2; D09 ch 6; D05 ch 1).
2. **Stored energy.** Springs, raised weights, flywheels, tensioned belts and pressure vessels release energy when a part comes off. Block, release and vent first; never stand in the plane of a flywheel (D05 ch 1, ch 2).
3. **Maintenance is when people are most often hurt.** The machine is open, guards are off and people hurry. Plan, brief, count people and tools, and put every guard back before the lock comes off.
4. **Never run a known fault to meet a quota.** A hot bearing, cracked flywheel, frayed belt or loose key is a stop condition (section 13.3). Pace never overrides safety (D09 ch 1 section 2).
5. **Fire.** Oily rags go in a lidded metal can; solvents are used outdoors away from flame (baseline P4.5). Keep a water barrel and sand to hand.
6. **Heavy lifts and hot work.** Use tackle (D05 ch 2); hot work near oil or dust needs a fire watch.
7. **Cold.** A cold start on thick oil can seize a bearing and snap a belt (section 15).
8. **Arithmetic is not eyesight.** The spares figure is an average; it does not say the glowing bearing is sound.

## 3. Prerequisites and cross-references

- D09 ch 1 (takt, buffers, queues, bottleneck rule), ch 2 (stores and maintenance shop), ch 3 (the power train kept running here), ch 4 (maintenance of tooling), ch 6 (safety), ch 7 (training), ch 8 (stock rules), ch 10 (batch records). Chapters 6 to 8 and 10 may not yet exist; those references are planned.
- D05 ch 5 (bearings, lubrication), ch 6 (belts, clutches), ch 12 (shop-level inspection, fault-finding and forms; this chapter adds planning and arithmetic), ch 1 (safety).
- D01 ch 1 (tool station), ch 5 (salvaged metal for spares), ch 12 (upkeep and cards).
- A09 ch 1 (shop hazards), ch 5 and 6 (making spare parts), ch 7 (scraping, gauges); A07 ch 1, 4, 11; A08 (labour and exchange).

Those chapters are cited by plan and heading; their text was not read for numbers.

## 4. Materials and units

Units: hour (h) of running time; week of 54 h (six 9 h days, assumed [UNVERIFIED]); failures per hour; hours to repair; pieces. Needed: a bound **machine log** per machine, an hours tally, a **spares register**, an inspection card per machine, a wall board for oil and inspection schedules (baseline 10.2), oil can, rags in a metal can, feeler strips, calipers, paper and pencil.

## 5. Condition tiers

- **Standard**: log per machine, spares register with reorder levels, weekly stop, yearly overhaul, maintenance shop with a lathe and a store of bearings, belts, bushes and cutters.
- **Resource-constrained**: one log book, a spares list on a wall board, a Saturday-morning stop, a person named for each machine.
- **Emergency**: no store; a list of parts that can be made from salvage in a day.
- **Last resort**: oil, look, listen and feel before every shift; keep one machine for the most important job and strip the others for parts.

## 6. The machine log

Without a log every figure below is a guess. The baseline tells the shop to write down every result, keep a scrap book and put the oil schedule on a wall board (10.2); a person starting with a salvaged machine opens a machine file and log book, names the machine and lists the jobs it must not do (P4.5). This chapter extends that.

**One line per event:** date; machine; running hours since the last event; what happened (stopped, adjusted, repaired, replaced, oiled); which part; hours down; people-hours; cause if known; who. Mark failures F and planned events P.

**Front page per machine:** name, number, drive, jobs it must not do, critical parts, oil points and intervals, guards, spares used (register numbers).

**Count running hours,** not calendar days: a machine used one day in five fails less often per week than one used daily. A **failure** is any unplanned stop needing repair before work goes on; a part changed on a planned stop is a planned replacement, though it tells you the life it was given. Record near misses as P-events with a note; the foreman reads and signs the log each Saturday.

## 7. Failure rate and mean time between failures

### 7.1 The measure

If a part fails at random, at an average rate λ (failures per hour per unit), then the mean time between failures is MTBF = 1 / λ. The estimate from a log is

λ = number of failures / total unit-hours of running time.

Unit-hours are the number of identical units in service times the running hours each. This is a recollection of the usual method [UNVERIFIED as a citation; the arithmetic is simple and checked by the script].

**Worked data set (invented).** Over 52 weeks, 18 plain bearings on the works' line shafts and machines, each running 6 days of 9 h, suffered 14 failures. Unit-hours = 18 × 52 × 54 = 50 544 h. λ = 14 / 50 544 = 2.77 × 10⁻⁴ per hour. MTBF = 3610 h per bearing, about 67 weeks of 54 h. Across the 18 bearings that is one failure about every 3.7 weeks (52 / 14). [All invented.]

### 7.2 How sure is the estimate?

A count of 14 failures is a small sample. If failures are random, the count in a year varies from year to year. A 90 percent interval on the true expected count, computed from the Poisson distribution (the script does this by search), runs from 8.5 to 21.9; the MTBF then runs from 2300 h to 6000 h. That is a range of more than two to one. Use a range, not a single figure, when deciding; and update the estimate each year, because wear changes with the machine's age and the works' demands.

**Zero failures.** If no failures are seen in T unit-hours, the failure rate is not zero. An upper 90 percent bound is about 2.3 / T (the same Poisson calculation with a count of 0). With 1000 unit-hours and no failures, the rate may still be as high as 2.3 × 10⁻³ per hour (MTBF 434 h or more); with 20 000 unit-hours, 1.15 × 10⁻⁴ (MTBF at least 8684 h). Absence of failures in a short log proves little.

### 7.3 Failures are not always random

The formula above assumes a constant rate, which fits random events (a belt knocked by a dropped tool; a trip, a jam). It does not fit wear. A leather belt, a plain bearing, a cutter, a grindstone and a flat tooth wear out: the chance of failure rises with age. For wear the right model is a distribution of lives with a mean and spread, such as the Weibull distribution (section 10). The rule for the shop: when most failures come at roughly the same age, the part wears out and can be replaced at a fixed age; when failures come at random ages, a fixed replacement does nothing and the answer is inspection and spares.

## 8. Spares holdings by arithmetic

### 8.1 The question

Suppose a part has a lead time L (the time to make, fetch or order another one) and fails at rate λ in each of n units in service. During the lead time, the number of failures expected is μ = n λ h L, where h is the running hours per week. If failures are random, the number actually seen in the lead time follows a Poisson distribution with mean μ. The probability of seeing k or fewer failures is

P(≤ k) = Σ from i = 0 to k of e^(−μ) μ^i / i!

To be 95 percent sure of not running short, hold the smallest k at which P(≤ k) is at least 0.95. This is the usual stocking method [recollection; UNVERIFIED as a citation; the arithmetic is checked by the script]. "Hold" means the spares on the shelf when the order is placed, and the order goes in as soon as the stock falls to k (the **reorder point**).

### 8.2 Worked example: the bearings

Invented data: 18 plain bearings in service, a failure rate of 1/2600 h each, 54 h a week. The script gives the spares needed for several lead times:

| Lead time to make a new one | Mean demand μ | Spares for 90 percent | 95 percent | 99 percent |
|---|---|---|---|---|
| 1 week | 0.37 | 1 | 2 | 2 |
| 2 weeks | 0.75 | 2 | 2 | 3 |
| 4 weeks | 1.50 | 3 | 4 | 5 |
| 8 weeks | 2.99 | 5 | 6 | 8 |
| 12 weeks | 4.49 | 7 | 8 | 10 |

The lesson is that the spares held depend on the lead time, not just on the rate: the long lead time, as for a part that needs the foundry or a trade journey, needs more than twice the stock. Shortening the lead time (making the pattern in advance, keeping bearing metal in stock, agreeing a supplier) cuts the spares in the store.

### 8.3 Other parts

Invented rates for a works with several kinds of parts; μ = number in service × λ × 54 h × lead time in weeks:

| Part | In service | Lead time (weeks) | Mean demand | Spares at 95 percent | At 99 percent |
|---|---|---|---|---|---|
| Flat leather belt | 12 | 3 | 1.08 | 3 | 4 |
| Cutter edge or set | 6 | 1 | 2.16 | 5 | 6 |
| Loose-pulley bush | 8 | 8 | 0.58 | 2 | 3 |
| Belt lacing or fastener | 40 | 1 | 3.09 | 6 | 8 |
| Grindstone | 2 | 12 | 0.32 | 1 | 2 |
| Fuse or link | 30 | 2 | 1.08 | 3 | 4 |

[All rates, counts and lead times invented, UNVERIFIED.]

### 8.4 How much safety to buy

A spare held costs space, money or labour, and some parts spoil (leather dries, oil goes rancid, iron rusts, wood warps). A spare missing costs the stop. A simple rule from the newsvendor argument [recollection; UNVERIFIED as a citation]: hold enough that the probability of covering demand equals S / (S + c), where S is the cost of the stop in hours of lost work and c the cost of holding one spare in hours of labour. If a stop costs 10 times a spare, aim for 91 percent; if 30 times a spare costing 2, 94 percent. Where S is small (a bench grinder out for a day) 75 percent is reasonable; where S is large (the shaft that drives the whole works) hold the 99 percent level and make the part before it fails.

### 8.5 The critical spares list

Not everything needs the arithmetic. Hold at least one spare of every part that: is not made in the works (a salvaged motor winding, a lathe leadscrew), has a long lead time (a casting, a hardened gear), would stop the whole works if it failed (the main shaft bearing, the source's drive), or is dangerous to run without. The baseline's list of first products for a new lathe (P3.14.7) is such a list: spindle and bearings (or the replacement for whichever bearing wears first), the change-gear set and spare half-nuts, standard bolts, nuts and washers, taps and dies, micrometer screws, drill-press spindles, mill arbors and dividing-head parts. Add the belts, the keys and the clutch parts of the power train (D09 ch 3).

## 9. Organising the stores

- **Register:** one line per part type: number, description, place, quantity, reorder point, lead time, machines served. Update at every take and return.
- **Reorder** when the shelf falls to the reorder point, not when the last is used.
- **Standardise:** three bearing bores instead of nine means a third of the stock (D09 ch 4 section 15; D09 ch 10).
- **Make spares in batches** (D09 ch 4 section 6).
- **Keep stock sound:** oil iron parts, oil leather and keep it out of damp, keep wood flat and dry, rack cutters with edges protected (baseline P3.6 cutter register: number, type, diameter, steel, hardness, date, resharpenings, remarks). Count the store yearly against the register.
- **Cannibalise on purpose:** a machine that cannot be mended becomes a labelled store of parts (A09 ch 1; baseline P4.5).

## 10. Age replacement or run to failure

### 10.1 When replacement at a fixed age helps

Replacing a part before it fails pays only if the part wears out (failure rate rises with age) and a failure costs much more than a planned replacement. For parts that fail at random, replacing on schedule throws away good parts and does nothing for reliability.

### 10.2 The Weibull model

A common model of wear life is the Weibull distribution with two numbers: a scale η (about the age by which 63 percent have failed) and a shape β (β > 1 means wear-out, β = 1 means random, β < 1 means early failures). The probability that a part is still working at age t is R(t) = exp(−(t / η)^β). [Recalled standard form; UNVERIFIED as a citation.] Invented data for a leather belt: β = 3, η = 1500 h. Then:

| Age t (h) | Probability still working | Hazard (per hour) |
|---|---|---|
| 300 | 0.992 | 8.0 × 10⁻⁵ |
| 600 | 0.938 | 3.2 × 10⁻⁴ |
| 900 | 0.806 | 7.2 × 10⁻⁴ |
| 1200 | 0.599 | 1.28 × 10⁻³ |
| 1500 | 0.368 | 2.0 × 10⁻³ |

The mean life is η Γ(1 + 1/β) = 1339 h. Replacing at an age with a 99 percent chance of survival means 324 h (6 weeks of 54 h); 95 percent means 557 h (10.3 weeks); 90 percent means 708 h (13.1 weeks). The hazard rises twenty-five times between 300 and 1500 h: that is what wear-out looks like. Use a log of belt lives to estimate β and η: plot or list the lives, and if most lives fall within a band about the mean, β is large.

### 10.3 The cost balance

Let Cp be the cost of a planned replacement and Cf the cost of a failure (parts, repair, the lost work, the damage the failure causes). Replacing at age T costs on average

(Cp (1 − F(T)) + Cf F(T)) / E[time per cycle],

where F(T) = 1 − R(T) is the probability of failing before T, and the average cycle length is the integral of R from 0 to T. The script computes it numerically. For the belt, with Cp = 1 and Cf = 8 (invented, in units of one planned change) the best T is about 600 h, at a cost rate of 0.0024 per hour; running to failure costs Cf / mean life = 0.0060 per hour. Replacing at 600 h cuts the cost by more than half [invented]. If Cf = Cp, the best policy is to run to failure, because every early replacement wastes life. Judge Cf honestly: a belt that breaks and throws a lace into a worker costs more than the belt.

## 11. Planned stops

### 11.1 The weekly stop

The simplest planned stop is a fixed period each week, for example the first 1 to 2 hours of Saturday, for oiling, belt checking, clearing dust and a walk-round with the log. Time lost is small: 0.5 h of a 54 h week is 0.9 percent; 1 h is 1.9 percent; 2 h is 3.7 percent.

### 11.2 Does a planned stop pay?

It pays only if the work done avoids more downtime than it takes. Invented data: MTBF 700 h, mean time to repair (MTTR) 6 h, 54 h a week. Failures per week = 54 / 700 = 0.077; unplanned downtime per week = 0.077 × 6 = 0.46 h. If planned work cuts the failure rate by 30 percent, MTBF becomes 1000 h and unplanned downtime falls to 0.32 h; with 0.5 h of planned stop, the total is 0.82 h, worse than before. So for a machine that fails rarely and is quickly repaired, a long planned stop does not pay on downtime alone; it pays when a failure does damage (a seized spindle, a broken casting), puts people at risk, or stops other machines, so that the cost of a failure is several times the repair hours. Do the sum with honest figures: it will often say that a short, cheap routine (oil, look, listen) pays and a long dismantling does not.

### 11.3 Availability

Availability is the fraction of the time that a machine is ready to work: A = MTBF / (MTBF + MTTR) = 700 / 706 = 0.9915 for the example above. A line of k machines in series, each of availability A, has A^k if there is no buffer between them: eight machines of 0.99 each give 0.923; twelve give 0.886. This is why a buffer of stock between stages is worth its cost (D09 ch 1 sections 7 to 9 on queues and bottlenecks, D09 ch 2): a stop at one machine then does not stop the machines on either side.

### 11.4 Scheduling the stop

Stop the machine at the time when the lost output is smallest: after a batch, not in the middle; at the end of the week, not before a delivery; for the works as a whole, when the source is lowest (in central Alberta the stream is low in winter and a water-powered works loses power anyway; D09 ch 3 section 16). Warn the people who depend on it; tell the stores what parts to put out; assign the people. Write the plan on the wall board before the stop. When it ends, run the machine for a few minutes, check, and sign the log.

## 12. Yearly overhaul and the machine's life

Once a year, per machine: strip and examine bearings, check alignment and key fit (D09 ch 3), look at bed and slides for wear (baseline 10.2 asks for a monthly look and scraping of worn ways), test guards and stops (D09 ch 3 section 11), replace parts the log shows near end of life, and repeat the machine's acceptance tests (baseline P3.14 for a lathe). Record the measurements: a machine good to 0.02 mm last year and 0.05 mm now has told you something. Invented budget: 18 bearings 42 h, 12 belts 36 h, shaft realignment 16 h, total 94 h, plus time to make next year's spares.

Each year decide whether a machine is kept, rebuilt or used for spares; the baseline's advice is a work list and a repair list, rough work only for a worn machine, and a list of jobs it must not do (P4.5).

## 13. Condition checks and inspection intervals

### 13.1 Senses and simple tools

Look for leaks, belt wear, cracks, loose keys and rust. Listen for knocks and grinding. Feel bearings with the back of the hand: if you cannot hold it there, stop. Smell hot oil or leather. Rock a shaft by hand and with a feeler strip; the baseline gives about 0.02 to 0.05 mm radial play at a lathe spindle nose (P4.5, marked generic there). Compare with the same machine last week.

### 13.2 The inspection interval

A fault becomes detectable at P and becomes a failure at F; the time between is the P-F interval. Inspect at about half the P-F interval or less [recalled maintenance principle; UNVERIFIED as a citation]. Example (invented): a bearing shows heat and noise 8 weeks before it seizes, so inspect every 4 weeks. If each inspection finds the fault with probability 0.8, two inspections catch it with probability 0.96, three 0.992, four 0.998. A belt that frays in days needs a daily look; a worn way allows a monthly one.

### 13.3 What each finding means

Mark each card point sound, watch or stop. **Stop** means the machine is locked until the part is changed. Define stops in advance: cracked flywheel or pulley, open belt joint, bearing too hot to touch, loose key, missing guard, brake that does not hold.

### 13.4 Lubrication

Oil schedules go on the wall board (baseline 10.2); cup, wick or ring oilers; clean the oil twice a year (baseline Part 8); winter grades in the cold (section 15). A hot bearing: check oil, then alignment, then belt tension (D05 ch 5).

## 14. What a stop costs the line

A stop at one machine costs more than the machine's own hours when others depend on it. Use the bottleneck rule of D09 ch 1: a stop at the bottleneck loses output for the whole works hour for hour; a stop elsewhere loses nothing if buffer stock covers it. With a buffer of B pieces and a downstream rate of r pieces per hour, a stop of up to B / r hours does not stop the downstream stage. For a stop of S hours, the lost output at the bottleneck is S times the bottleneck's rate. Use this to set Cf in section 10.3 and S in section 8.4. Train the maintenance people to ask first: is this the bottleneck, and is there stock on either side?

When two machines can do the same job, the failure of one is not a stop of the works; keep that in mind when deciding how many spares to hold for a standby machine.

## 15. Winter and central Alberta practice

- **Cold start.** Thick oil and stiff leather raise the load on a cold line shaft and may seize a cold bearing or crack a belt; warm the room and the oil before starting, run the shaft empty for an hour, and do not force a stiff belt over a pulley (D09 ch 3 section 16; baseline P4.5 item 12).
- **Freeze-up.** Water pipes, wheel buckets, pumps and sumps freeze; drain them; keep spare buckets and wedges for the wheel before the cold. A wheel that freezes can break its shaft when forced.
- **More failures in winter.** Cold-brittle steel, dry leather and thick oil raise the failure rate. Hold winter spares at the higher level, using the winter λ from the log, and keep a separate summer and winter estimate.
- **Planned stops in the low-flow months.** In winter a water-powered works runs short of power (D09 ch 3). Schedule the yearly overhaul for the weeks when the source is low, and keep the machines for the essential jobs.
- **Light and dust.** Dry winter air and short days hide faults; light the bearings.

## 16. Organising maintenance

**People.** Name a person for each machine and a maintenance foreman who owns the plan; train two people for each task (A07; D09 ch 7). Give the operator the daily round (oil, look, listen, feel, guards) and the maintenance people the repairs.

**Time budget (invented, 30 machines).** Oiling 180 min, belt and guard walk-round 90, bearing heat checks 18, cutter checks 60, log entries 30: 378 min or 6.3 h a week, 11.7 percent of a 54 h week. Planned replacements add about 1.8 h a week (94 h a year): 8.1 h in all, about one sixth of a person, with repairs on top. Put it in the labour budget (D09 ch 11; A08) or it will be taken from the machines' time. Count spares in labour hours so that a stock of them is seen as an asset.

## 17. Procedure: from a new log to a maintenance plan

1. Number every machine and critical part; open a machine file (section 6).
2. Start the log; count running hours; mark F and P.
3. Write stop conditions on each card (section 13.3).
4. Run the operator's daily round and the maintenance weekly stop; sign the log.
5. After a year compute λ and MTBF with a range (section 7); separate wear parts from random ones (section 7.3).
6. List critical parts (section 8.5) and set reorder points by the Poisson sum (section 8).
7. Make or buy the first spares, longest lead time first.
8. Fix replacement ages for wear parts by the cost balance (section 10.3), stating Cf honestly.
9. Set the weekly, yearly and condition stops (sections 11 to 13).
10. Post the schedule and enter the budget in the labour plan (section 16).
11. Review yearly: failures, lead times, stock-outs, near misses, maintenance injuries, cost of stops; update rates and levels.
12. Pass the log on; it is the works' memory (A07 ch 11; baseline 10.2).

## 18. Failure modes and troubleshooting (of the maintenance system)

| Symptom | Likely cause | Action |
|---|---|---|
| The same part fails again and again | Cause not found; a wrong replacement; misalignment or overload | Find the cause before the next fit; check alignment (D09 ch 3) and load; record it |
| Stock out of a critical spare | Reorder point too low or not used; lead time longer than assumed; part taken unrecorded | Recompute (section 8); enforce the register; raise the level |
| Log empty or untrustworthy | No time; no one reads it; blame for failures | Foreman reads it weekly; separate the log from discipline; record near misses |
| Planned stops always cut short | Quota pressure | Put the stop on the calendar first (D09 ch 1 and ch 8); the plan sets the quota |
| Planned work causes failures after it | Wrong re-assembly; guards left off; tools left in | Check list for re-assembly; run-in; count tools |
| People hurt on maintenance | No lockout; hurry; stored energy | Lock and tag every time; brief; D09 ch 6 |

## 19. Quick-reference table

| Question | Formula or number | Section |
|---|---|---|
| Failure rate | λ = failures / unit-hours | 7.1 |
| MTBF | 1 / λ | 7.1 |
| Zero failures in T | λ at most 2.3 / T (90 percent) | 7.2 |
| Demand over lead time | μ = n λ h L | 8.1 |
| Spares | smallest k with P(≤ k) ≥ target, Poisson | 8.1 |
| Stock level fractile | S / (S + c) | 8.4 |
| Weibull survival | R = exp(−(t/η)^β) | 10.2 |
| Mean Weibull life | η Γ(1 + 1/β) | 10.2 |
| Planned replacement cost rate | (Cp (1−F) + Cf F) / ∫R | 10.3 |
| Availability | MTBF / (MTBF + MTTR) | 11.3 |
| Series availability | A to the power k | 11.3 |
| Inspection interval | at most half the P-F interval | 13.2 |
| Buffer cover | B / r hours | 14 |
| Always | lock, tag and wait for the stop; guards back before the lock comes off | 2 |

## 20. Figure list (for the illustrator)

- D09-F34: a machine log page and a front page for one machine, ruled and filled with the invented example.
- D09-F35: spares needed against lead time for the 18-bearing example, at 90, 95 and 99 percent.
- D09-F36: Poisson probability bars for mean demand 1.5 and 3.0 with the 95 percent cut-off marked.
- D09-F37: the Weibull survival and hazard curves for the belt example, with the replacement ages marked.
- D09-F38: cost rate against replacement age for Cp 1, Cf 8, with the minimum at about 600 h.
- D09-F39: the P-F curve: condition against time, with P, F and the inspection interval marked.
- D09-F40: a series line with a buffer between stages, and the availability product.
- D09-F41: a wall board for oil points and inspection intervals.

## 21. Verification notes and sources

- Re-run this session: all arithmetic in sections 7 to 14 by `calc/ch05_calc.py` (output `calc/ch05_calc.out.txt`). Hand checks: 14 / 50 544 = 2.77 × 10⁻⁴; for μ = 1.5 the Poisson sum to k = 4 is 0.981 (above 0.95, k = 3 gives 0.934, below), matching the table; 700 / 706 = 0.9915; 0.99⁸ = 0.923; weekly downtime 54 / 700 × 6 = 0.46 h.
- Baseline text folded: `central-alberta-library/v09-c02-steel-machine-tools.md` Part 10.2 (process discipline, maintenance, scrap book, masters) and Part 8 (lubrication, clean oil twice a year); `v09-c02-steel-machine-tools-pass3-addendum.md` P3.6 (cutter register) and P3.14.7 (first products and critical parts); pass-4 addendum P4.5 (salvaged machine first month: machine file, log book, jobs not to do, 0.02 to 0.05 mm spindle play, cold-shop oil).
- Assumptions, all [UNVERIFIED]: every failure count, failure rate, lead time, cost ratio, MTBF, MTTR, Weibull β and η and labour time in the worked examples; the 54 h week; the Poisson stocking rule, the Weibull model, the age-replacement cost formula, the newsvendor fractile, the P-F interval rule and the failure-rate bound 2.3 / T (all recalled from general knowledge of reliability engineering and not read from any source in this run; the arithmetic is checked, the methods are not cited); the 90 percent confidence method; the claim that a hot bearing is one that cannot be touched by hand; the winter assumption that failure rates rise.
- Cross-references to D05 ch 1, 2, 4, 5, 6 and 12, D01 ch 1, 5 and 12, A09 ch 1, 5, 6 and 7, A07, A08, D09 ch 6, 7, 8, 10 and 11 and D10 are to chapters named in plans; their text was not read for numbers here.
- No web lookup was made. Not done: any real log, any field trial, any second-person recalculation, specialist review (maintenance engineer, safety officer, millwright), print proof.

Chapter status: complete draft, written 2026-12-05. Not specialist-reviewed.
