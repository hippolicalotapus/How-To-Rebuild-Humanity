# C01 Chapter 3: How fallout fades: the dose arithmetic, staying in and coming out

Volume C01 Chapter 3: How fallout fades: the dose arithmetic, staying in and coming out. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. Nothing in this chapter has been drilled, measured with a meter or tried in a real shelter. The arithmetic was re-run in code (`manuscript/C01/calc/ch03_calc.py`, output in `ch03_calc.out.txt`). Every number that was not checked against a page read in this run is marked `[UNVERIFIED]`. This volume covers protection, detection, decontamination, treatment and recovery only. It does not describe how any weapon works.

## Purpose and when to use this chapter

Fallout is dust that carries radioactive material and gives off penetrating radiation. Its strength **falls fast** in the first hours and days and then slowly. This chapter turns that into decisions: how strong it is out there now and tomorrow (with a meter and without one); how much radiation a person collects by staying in or by making a trip; when it is reasonable to come out; how to write each person's dose down and share the unavoidable trips fairly; and what the arithmetic cannot tell you.

Use it **after** chapter 2 has got you inside and shut in. Chapter 2 is the stand-alone first-hour guide; this chapter is the reasoning behind its day-by-day rules and replaces them with real numbers if you have a working meter. If fallout is falling now, do chapter 2 first.

No physics is assumed. The sums are multiplication, division and table look-up. Every table you need is printed here and repeated in chapter 12.

**Where official instructions, a trained radiation worker or a clinician can be reached, follow them in preference to this book when the two differ.**

## Triggers and warning signs

Turn to this chapter when: you believe a detonation has happened within reach and you are sheltering; a meter shows a reading outside and you want to know what it means for tomorrow; someone must go outside (water, toilet, rescue, fire, failing roof) and the group must decide who and when; people ask "how long do we stay in?" and the answers differ; or readings are **not falling** as Table 1 says they should (section 11), which is a warning in itself.

## Safety warnings first

1. **The rule here is a planning rule, not a measurement.** Real fallout can be patchy, can keep arriving, can be washed into new places by rain, and can come from more than one burst. **A working, checked meter reading outside beats every table here** `[UNVERIFIED at primary level]`.
2. **If you do not know the time of the flash, assume it was more recent.** A wrong clock can make you think the rate is much lower than it is (section 11.2).
3. **A zero or low reading from a meter proves nothing** until the meter is checked (C01 ch 5). A Geiger-type counter can read low in a field strong enough to kill.
4. **No number in this chapter is a safe limit.** The chapter gives arithmetic and no household dose limit of its own, because no clinical or health-physics source was available to set one (section 7.1).
5. **The first trips are the expensive ones.** About two-thirds of the dose from standing in the open from hour 1 to hour 336 falls in the first day, and nearly four-fifths in the first two days (Table 2).
6. **Do not send children, pregnant people, the ill or injured, or anyone already high in the ledger** on a trip someone else can make (C01 ch 8) `[UNVERIFIED precaution]`.
7. **Reactor and stored-fuel releases do not follow this rule.** Use C01 ch 2 section 12 and C01 ch 9.
8. **Wash on every return** (C01 ch 2 section 5.1, ch 6). The ledger counts only radiation from outside; dust on skin or clothing adds dose it does not see.

## 1. Five ideas in plain words

1. **Dose rate** is how fast you collect radiation where you stand, like the speed of a car. Meters show it per hour: roentgen per hour (R/h) on older meters, gray per hour (Gy/h) or sievert per hour (Sv/h) on newer ones. For fallout gamma radiation, **1 R is about 0.01 Gy (1 rad)** and 1 Sv about 1 Gy `[UNVERIFIED constants; C01 ch 1 section 9]`. Always write the unit and prefix: 50 mR/h is a thousand times less than 50 R/h.
2. **Dose** is the total collected, like distance travelled. **Dose = rate × time.** Ten minutes at 2 R/h is one-sixth of an hour times 2: 0.33 R.
3. **Decay.** Fallout is many radioactive substances, each fading at its own pace. The strong early ones die away fast, so the total rate drops quickly at first and then more slowly. The clock is time since the flash.
4. **Protection factor (PF)** is how many times smaller the dose is **inside** than in the open. PF 10 means a tenth; PF 100 a hundredth. Dose inside = dose outside ÷ PF. Chapter 4 says how to improve it and chapter 5 how to measure it.
5. **The ledger** is a page for each person with a running total. It stops trips adding up unseen.

## 2. The decay rule and the seven-ten shortcut

### 2.1 The rule

Planners use this rule for fallout from a **single** detonation, once the dust has settled:

> **rate at time t = rate at hour 1 × t^(-1.2)**, where t is the number of **hours since the flash**.

The rate at hour 1 is called **R1** in this book. It is the rate you would have measured one hour after the flash, if the dust had all been down by then. You will almost never measure it. You will calculate it from a later reading (section 4).

The exponent 1.2 is the planning value used in civil-defence guidance. The shortcut that follows was **read on two official pages this run**. The US Department of Homeland Security responder guide (December 2016) says: "for every sevenfold increase in time after detonation, there is a tenfold decrease in the radiation rate... after seven hours the radiation rate is only 10 % of the original and after 49 hours it is 1 %." The US health agency's REMM page gives the same factor. A search excerpt of a longer planning guide showed the formula with exponent 1.2, but that guide was **not** opened. So the **shape** is supported by two pages read; the **exact exponent** is `[UNVERIFIED]`.

### 2.2 The seven-ten ladder

Because 7 to the power 1.2 is 10.33, **each time the clock multiplies by 7, the rate falls to about a tenth**: 7 hours, 1/10 (exact 1/10.3); 49 hours (2 days), 1/100 (exact 1/107); 343 hours (2 weeks), 1/1,000 (exact 1/1,100). Beyond that, the sources read do not say `[UNVERIFIED]`. The ladder is slightly **cautious** against the exact formula (3 % high at 7 hours, 7 % at 49, 10 % at 343; `ch03_calc.py`). Between rungs, use Table 1.

**Hours since the flash, not since the dust arrived.** The clock starts at the flash. It applies once the rate has stopped rising (section 11.1).

### 2.3 Table 1. How fast the outside rate falls

Planning table, single burst, dust all down. Rate as a fraction of the rate at hour 1. To find a real rate, multiply by your R1 (section 4).

| Hours since flash | Fraction of the hour-1 rate | About 1 in | Multiplier M (= 1 ÷ fraction) |
|---|---|---|---|
| 1 | 1 | 1 | 1.0 |
| 2 | 0.435 | 2.3 | 2.3 |
| 3 | 0.268 | 3.7 | 3.7 |
| 4 | 0.189 | 5.3 | 5.3 |
| 6 | 0.116 | 8.6 | 8.6 |
| 7 | 0.097 | 10.3 | 10.3 |
| 10 | 0.063 | 15.8 | 15.8 |
| 12 | 0.051 | 19.7 | 19.7 |
| 18 | 0.031 | 32.1 | 32.1 |
| 24 (day 1) | 0.022 | 45.3 | 45.3 |
| 36 | 0.0136 | 73.7 | 73.7 |
| 48 (day 2) | 0.0096 | 104 | 104 |
| 72 (day 3) | 0.0059 | 169 | 169 |
| 96 (day 4) | 0.0042 | 239 | 239 |
| 168 (day 7) | 0.0021 | 468 | 468 |
| 336 (day 14) | 0.00093 | 1,075 | 1,075 |
| 720 (day 30) | 0.00037 | 2,684 | 2,684 |

`[UNVERIFIED exponent; arithmetic checked in ch03_calc.py]`. **If your hour falls between two rows, use the earlier row.** The earlier row gives the higher rate, and so the safer answer.

### 2.4 What the rule needs to be true

One detonation; a known time of the flash; no more dust arriving; no rain-out or moved dust; open flat ground. Outside these, the rule can be wrong by a factor of several (section 11). The table is for **planning when to look**, not for deciding on its own that it is safe.

## 3. What you need

A clock or watch set to the flash and a **written start time** (substitutes: sunrise and noon-mark count, A07 ch 4; tally sticks). Paper and pencil. Tables 1 to 4 **copied by hand** onto one sheet on the shelter wall. A working, checked meter (C01 ch 5): without one, use section 7.3. A timer for trips (a second person counting aloud will do). A calculator or slide rule (A07 ch 3) is optional.

## 4. Finding R1 from one reading

**If you have a working meter, checked today** (C01 ch 5):

1. Take a reading at the **place and height chosen in ch 5** (open ground, about 1 m up), as quickly as you can (section 8.3 gives the cost of a look).
2. Write the **time, the hours since the flash, and the reading with its unit**.
3. **Multiply the reading by M from Table 1** for that hour. That is R1, the hour-1 rate. Write it at the top of the ledger page.
4. The **expected** rate at any later hour is **R1 ÷ M(later hour)**.

**Check it.** A second reading hours later should be close to that. If it is **higher**, or falls much more slowly, do not come out: more dust may be arriving, or something else is happening (section 11). Do **not** fit the exponent from two readings close in time. With each reading uncertain by 15 %, readings at 5 and 11 hours leave it uncertain by about 0.27, and readings at 24 and 48 hours by about 0.31 (script). Only readings spread over a factor of ten in time bring that down (about 0.09).

**Worked.** A meter reads 3.0 R/h at 5 hours. From Table 1, the multiplier for 5 hours is about 6.9 (between 4 and 6). R1 = 3.0 × 6.9 = **20.7 R/h** (script: 20.70). Expected rate at 24 hours: 20.7 ÷ 45.3 = **0.46 R/h**; at 48 hours: 0.20 R/h; at 7 days: 0.044 R/h; at 14 days: 0.019 R/h (script).

**A doubtful meter** is a **comparison** only: its numbers may be wrong in size, but if its readings fall in step with Table 1 the pattern is as expected. Do not use its absolute numbers to decide to go out. **No meter:** you cannot find R1; use section 7.3.

## 5. How much dose over a stay, and over a trip

### 5.1 The formulas, in words

**Dose outside** between two hours = R1 × a number from Table 2 (in "R1-hours", hours at the hour-1 rate). **Dose inside** = dose outside ÷ PF. **Dose on a trip** of m minutes at hour t = rate at hour t × m ÷ 60, with no PF in the open. The formula behind Table 2 is R1 × 5 × (t1^-0.2 − t2^-0.2), hours `[UNVERIFIED exponent]`; you do not need it if you use the table.

### 5.2 Table 2. Dose outside per unit R1 (R1-hours)

| From hour (enter) to hour (leave) | R1-hours | Notes |
|---|---|---|
| 1 to 48 | 2.69 | The most dangerous 47 hours |
| 6 to 48 | 1.19 | |
| 12 to 48 | 0.74 | |
| 24 to 48 | 0.34 | |
| 24 to 72 | 0.52 | |
| 24 to 168 | 0.85 | |
| 48 to 72 | 0.18 | |
| 48 to 168 | 0.51 | |
| 72 to 168 | 0.33 | |
| 48 to 336 | 0.74 | |
| 168 to 336 | 0.23 | |
| 336 to 720 | 0.22 | |
| 1 to 336 (two weeks) | 3.44 | |
| 1 to 720 (one month) | 3.66 | The sum cannot pass 5.0 however long you wait |

From `ch03_calc.py`. Read across: **78 % of the outside dose from hour 1 to hour 336 falls before hour 48, and 93 % before hour 168** (script: 0.784 and 0.932). Everything depends on R1, so the **same table works in a bad place and a good place**: it tells you **how the dose is spread over time**, not how big it is.

### 5.3 What the stay costs inside

Take the worked example (R1 = 20.7 R/h). The outside dose from hour 5 to hour 336 is 20.7 × 2.06 (the factor for 5 to 336 h, found from the formula in 5.1, which Table 2 does not list), which the script gives as **about 43 R, or about 0.43 Gy**, if a person stood in the open for the whole two weeks. A shelter divides that by its PF:

| Shelter PF (assumed, not measured) | Dose, hour 5 to hour 336 | Dose, hour 5 to hour 48 |
|---|---|---|
| 10 | 4.3 R (0.043 Gy) | 2.7 R (0.027 Gy) |
| 40 | 1.1 R (0.011 Gy) | 0.7 R (0.007 Gy) |
| 100 | 0.43 R (0.0043 Gy) | 0.27 R (0.0027 Gy) |
| 200 | 0.21 R (0.0021 Gy) | 0.14 R (0.0014 Gy) |

The PF values are **invented round values to show the effect**. Chapter 4 says how to find your own. If your PF is a guess, use a lower one: a guessed PF that is too high is the dangerous mistake. The slab sums of C01 ch 4 overstate real shelters.

### 5.4 Table 3. The cost of a trip outside

A trip outside has **no PF**. Its cost is the outside rate at the hour you go, times the minutes. In minutes at the hour-1 rate (R1) a 10-minute trip costs:

| Trip at hour | Minutes at R1 | Compared with the same trip at 24 h |
|---|---|---|
| 6 | 1.17 | 5.3 times |
| 12 | 0.51 | 2.3 |
| 24 | 0.22 | 1 |
| 36 | 0.14 | 0.61 |
| 48 | 0.096 | 0.44 |
| 72 | 0.059 | 0.27 |
| 96 | 0.042 | 0.19 |
| 168 (1 week) | 0.021 | 0.10 |
| 336 (2 weeks) | 0.009 | 0.04 |

Same as C01 ch 2 section 10.1, with extra rows. Two rules of thumb (script):

- **To halve the cost of a trip, wait until the clock is 1.8 times as large** (24 h becomes 43 h; 48 h becomes 86 h).
- **To make a trip ten times cheaper, wait until the clock is 6.8 times as large** (24 h becomes 6.8 days).

**Worked.** A 15-minute trip for water with R1 = 20.7 R/h costs, outside, at hour 30: 0.35 R/h × 0.25 h = **0.087 R**; at hour 48: **0.050 R**; at hour 72: **0.031 R**; at hour 96: **0.022 R**; at hour 168: **0.011 R**. The trip at hour 30 costs four times the trip at hour 96 (script: 4.04).

## 6. The dose ledger: one page for each person

**Why.** Trips add up. Without a ledger, six small trips by the same strong adult are a large dose that no one has added. With one, the group sees who has collected how much and shares the rest.

**Setup (once, at the start).** A page headed with the person's name, age, whether pregnant (Y/N) and any health condition that matters (C01 ch 8). Add the **flash time**, **R1** if known, and the **limit** the group has chosen (section 7.1) or "none chosen" written in plain words.

**For each trip, one line:**

| Date and clock time | Hours since flash | Minutes outside | Rate used (with unit) and where it came from | Dose for this trip (= rate × minutes ÷ 60) | Running total | Why the trip | Washed on return (Y/N) | Initials |
|---|---|---|---|---|---|---|---|---|

- **Rate used.** A **meter reading taken at the door** is first choice. Second choice: R1 ÷ M (section 4). Third (no meter): write "unknown, time-only" and use the **relative** cost of Table 3 in "minutes at the hour-1 rate", added up the same way. That ledger is a count of **trip-minutes weighted by how early**, not a dose. It still shows who has done more.
- **Add the time inside.** With a PF and R1, add one line a day for the shelter: outside dose for that day (Table 2) ÷ PF. With no measured PF, use the **lowest** PF you think possible.
- **Add the running total every time**, written by someone other than the person who went. Keep the page on paper in two places: it will matter to this person for life (C01 ch 8, ch 10).

### 6.1 Worked ledger

Invented values: R1 = 20.7 R/h (section 4). Five people. Two adults, **A** and **B**, are fit, not pregnant, and take the water trips in turn. Trips are 15 minutes (0.25 h) for the first two and 10 minutes (0.17 h) later.

| Hour | Who | Minutes | Rate used (R1 ÷ M) | Trip dose | A total | B total |
|---|---|---|---|---|---|---|
| 30 | A | 15 | 0.349 R/h | 0.087 R | 0.087 | 0 |
| 54 | B | 15 | 0.172 R/h | 0.043 R | 0.087 | 0.043 |
| 78 | A | 10 | 0.111 R/h | 0.019 R | 0.106 | 0.043 |
| 102 | B | 10 | 0.081 R/h | 0.014 R | 0.106 | 0.057 |
| 126 | A | 10 | 0.063 R/h | 0.011 R | 0.117 | 0.057 |
| 150 | B | 10 | 0.050 R/h | 0.009 R | 0.117 | 0.066 |

(Script sum for all six trips: 0.182 R, 0.0018 Gy.) A paid about 0.12 R and B about 0.07 R, small beside the shelter dose for PF 10 (4.3 R, section 5.3): **the shelter's PF matters more than the trips**, and a better shelter (chapter 4) is worth hours of digging. The first trip, at hour 30, was 48 % of the total, so **the hour of the first trip is the choice that matters.**

## 7. Deciding when to come out

### 7.1 What a dose limit is, and what this book does and does not give

A **limit** is a number the group agrees not to exceed for any person. It is a **choice about risk**, not a line between safe and unsafe. This chapter does **not** supply a household limit, because none could be set from the sources read in this run. Here is what **was** read, and what it was written for:

| Figure | What it says | What it was written for |
|---|---|---|
| 10 R/h (0.1 Gy/h) | "Dangerous fallout zone"; above it, actions must be justified; the "turn-back" point for workers surveying a scene | Trained, equipped responders, first 24 to 72 hours after a 10-kiloton ground burst |
| 0.01 to 10 R/h | "Elevated radiation area": potentially hazardous; track cumulative exposure | same |
| 5 rem (0.05 Sv) a year | Normal occupational limit; "would likely be exceeded" in an emergency | Radiation workers |
| 25 rem (0.25 Sv) | Normal guideline for life-saving; more "may be warranted" in a catastrophe; each responder chooses, informed | Volunteer responders |
| Whole-body dose in a few hours: under 1 Gy, no nausea or vomiting (a few people from 0.5 Gy); 1 to 2 Gy, 5 to 50 % of people; 2 to 6 Gy, 50 to 100 % | Early sickness; vomiting or diarrhoea "indicates exposure of 100 rad (1 Gy) or more" | Clinicians, responders |
| About 3.2 to 4.5 Gy | Kills half of those exposed within 60 days with **no medical treatment** | same |

All from the DHS page read this run. These are **from one US responder guide** and are **not** household limits: they were written for trained volunteers, for one kind of event, with hospitals to follow, and no clinician reviewed them for this book. Take them as a sense of **scale**: the dose from a few short, late trips (section 6.1) is hundreds of times smaller than the doses at which illness is seen, while standing outside in the first day or two is about a hundred times larger (the worked example's outside dose from hour 5 to hour 48 is 27 R, 0.27 Gy, and ten times that in a field ten times as strong). The CDC figures of about 0.7 Gy and 0.3 Gy in C01 ch 1 and ch 2 were **not** re-checked this run (the page had moved) and stay `[UNVERIFIED]`.

**What the group should do.** Before the first trip, **write a limit per person on the ledger**, chosen by the adults **with advice if any can be reached** (doctor, nurse, radiation worker, civil-defence office, radio bulletin). With no advice the plain rule is: **keep every person's total as low as the jobs allow, add up the ledger every time, and stop non-essential trips as it rises.** A person who vomits without another cause, or whose ledger nears the levels above, is treated as in C01 ch 8.

### 7.2 With a meter checked today

1. **Plan with the rule, decide with the meter.** The table tells you when to look. The reading tells you what is true.
2. **Reading at the door or window** (probe on a pole, door open the minimum time, C01 ch 5). Costs in section 5.4 apply.
3. **Reading above 10 R/h (0.1 Gy/h)** outside: **no trip** except to save a life, by the DHS turn-back figure, which was written for responders `[adapted here for households]`.
4. **Exit time.** If you will go out to work for hours, pick the **outside rate you are willing to work in**, call it R_work. Then **ratio = R1 ÷ R_work**. Look up the hours in Table 4, and **round up**.

**Table 4. Hours until the outside rate falls to R_work (R1 ÷ R_work = ratio)**

| Ratio | Hours | Days |
|---|---|---|
| 3 | 2.5 | 0.1 |
| 10 | 6.8 | 0.3 |
| 30 | 17 | 0.7 |
| 100 | 46 | 1.9 |
| 300 | 116 | 4.8 |
| 1,000 | 316 | 13 |
| 3,000 | 790 | 33 |
| 10,000 | 2,154 | 90 `[UNVERIFIED: beyond sourced range]` |

From `ch03_calc.py`: t = ratio^(1/1.2). Because it is a power, **a 10 times larger R1 means a wait about 6.8 times longer**, not 10 times.

**Worked.** R1 = 20.7 R/h. If the group wants to be able to work outside at **1 R/h**, ratio 20.7 → about 12.5 hours (script: 12.5 h). At **0.1 R/h**, ratio 207 → **85 hours, 3.5 days**. At **0.01 R/h**, ratio 2,070 → **580 hours, 24 days**. The DHS turn-back point of 10 R/h is reached at 1.8 hours. The group sees, in a minute, **how long each choice costs in days**, and a work shift at those rates would add 0.08 R per 8 hours at 0.01 R/h, 0.8 R at 0.1 R/h and 8 R at 1 R/h (script, no PF).

5. **Check by measuring**, on the day. If the real rate is higher than the table says, the real rate wins.

### 7.3 With a doubtful meter, or none

The three columns of C01 ch 2 section 10.2 stand. Their arithmetic (Table 3):

- **Hours 0 to 24: stay in** except to save a life. A 10-minute trip costs 1.17 minutes at the hour-1 rate at hour 6, and 0.22 at hour 24.
- **Hours 24 to 48: essential trips only**, each doing several jobs, so trips are few and short. Hour 48 costs 44 % of hour 24.
- **Hours 48 to 168: short trips by the rota** (section 8). At 168 hours a trip costs a tenth of hour 24.
- **After day 7, and certainly after day 14:** longer work in the open becomes reasonable **in an area with ordinary fallout**, in minutes at first, washing on every return, extended day by day. A **cautious plan, not a limit** `[UNVERIFIED]`.

If you can borrow a meter, even a doubtful one, **take readings anyway and keep the ratios** (section 4): a fall in step with Table 1 is useful news even if the number is not. The time-only plan is **cautious, not safe**: you do not know R1, and it could be small (far downwind) or large (close in). If you see wrecked ground or a visible grey layer of grit that does not blow away, or the shelter is poor, extend each stay and shorten each trip.

## 8. Costing trips and sharing them fairly

### 8.1 The trip sheet (one line before every trip)

1. **Why?** Water, latrine, fire, rescue, fuel, repair, a look at the weather. 2. **Can it wait?** A day's wait roughly halves the cost at hour 24 (Table 3). 3. **Can two jobs share one trip?** Almost always. 4. **Who?** The lowest ledger total, fit, not pregnant, not a child, no wound (C01 ch 8). 5. **Minutes, route, carry, and the clean line on return** (C01 ch 2 section 10.4). 6. **Expected cost**, written before they go. 7. **After:** real minutes, wash (ch 6), ledger line.

### 8.2 Rules for a fair rota

1. **The lowest total goes first.** Level totals: the older fit adult before a younger one `[UNVERIFIED precaution; C01 ch 10 gives the long-term rule]`.
2. **No one goes twice in a row** if another is able.
3. **A person at the ledger limit stops trips** unless a life depends on it; then the group decides and writes it down.
4. **Volunteers are asked, not ordered**, and told the cost and risk (A08 ch 6).
5. **Count the work too.** Digging, carrying and repairs outside are trips.
6. **Tell the truth.** Someone who hides time outside harms the next person sent.

### 8.3 The dose from a look outside

A reading through a door held open, or with a probe on a pole, takes about 2 minutes. At R1 = 17.17 R/h (the C01 ch 5 worked example) it costs 0.067 R at hour 6, 0.013 R at hour 24, 0.0055 R at hour 48 and 0.0012 R at hour 168 (checked in `ch03_calc.py`). A reading is worth its price if it replaces a guess about a longer trip.

## 9. Doing it with no calculator

Reading to R1: look up M for the hour in Table 1 (earlier row if between), multiply, write R1. Expected later rate: R1 divided by M for that later hour. Dose of a stay: R1 × Table 2 value ÷ PF. Example: R1 = 20.7, hour 6 to hour 48 (1.19), PF 40: 20.7 × 1.19 ÷ 40 = 0.62 R (0.0062 Gy). Memory aid: **"7, 49, 343: 10, 100, 1,000."** Every time the clock grows by 1.8 times, the rate halves (24 h to 43 h; 48 h to 86 h). With no meter, keep the ledger in "minutes at the hour-1 rate": minutes × the Table 1 fraction (10 minutes at hour 48 is 10 × 0.0096 = 0.096). It compares trips; it is not a dose.

## 10. One full worked example

**All values are invented round numbers to show the method.**

**The household.** Five people in a basement: two fit adults (A and B), one older adult, a twelve-year-old and a nine-year-old. Stored water 280 L (5 × 4 L × 14 days, A01 ch 2). A neighbour lends a meter.

**Hour 0 (13:40).** A flash is seen. The group follows chapter 2 and writes the flash time on the wall.

**Hour 5.** The meter, checked on its test source (C01 ch 5), held out of the door on a pole for 90 seconds, reads **3.0 R/h**. R1 = 3.0 × 6.9 = **20.7 R/h**. Expected: 2.4 R/h at hour 6, 1.05 at 12, 0.46 at 24, 0.20 at 48, 0.044 at day 7. They write: **"No trips before hour 24 except fire, collapse or a life."**

**Hour 11.** Expected: 20.7 ÷ 17.7 = **1.17 R/h** (script). *Case 1:* the meter reads 1.2 R/h. The pattern holds (implied exponent 1.16). *Case 2:* it reads 1.6 R/h, a third high (implied exponent 0.80). They write "falling too slowly: fresh dust, rain or a second event; **stay**; read again at hour 17." **Only Case 1 continues.**

**The shelter.** No PF is measured yet. They plan with the lowest guess, PF 10: 4.3 R (0.043 Gy) for two weeks, 2.7 R to hour 48 (section 5.3). Hours 6 to 24 go on improving the shelter (chapter 4), the best use of that time.

**Hour 30.** The latrine bucket is full. One trip: A, 15 minutes. Meter at the door **0.35 R/h**; cost 0.35 × 0.25 = **0.087 R**. A washes on return. Ledger line written.

**Days 2 to 7.** The rota of section 6.1: B at hour 54, A at 78, B at 102, A at 126, B at 150. Totals: A 0.117 R, B 0.066 R.

**Exit.** At hour 72 the reading is 0.12 R/h (expected 0.122). For repair work outside they want **0.1 R/h**. Ratio 207 gives **85 hours, 3.5 days** (Table 4). They measure again that day and wait if the reading is higher. A 2-hour shift at 0.1 R/h costs 0.2 R a person. At day 7 the meter reads 0.044 R/h and they begin to work the nearest ground under C01 ch 10.

**What it shows.** The shelter dose (a few R at PF 10) dwarfed the trip doses (about 0.1 R each). The **hour of the first trip** and the **PF** mattered most. The meter set R1, showed the pattern held, and let the group choose an exit hour. A household **with no meter** follows the same time plan without the numbers: **stay at least 48 hours, essential trips only, a wash per return, outside work from day 14.**

## 11. What the rule cannot tell you

**11.1 Dust still arriving.** Far downwind dust can arrive hours after the flash, and the rate **rises** while it does. The rule begins only after the rate stops rising. A reading higher than the last is a reason to stay. Without a meter, count the 48 hours from the flash and add the hours the dust kept falling `[UNVERIFIED practical rule]`.

**11.2 A wrong clock.** The true rate is higher than you think by: **2.3 times** if you believe hour 48 and it is hour 24; **1.6 times** if you believe 72 and it is 48; **1.41 times** if you are 6 hours late at hour 24; **1.11 times** at hour 72. Errors matter most early, and **thinking it is later than it is** is the dangerous direction. If unsure, take the **more recent** flash time and write that you did.

**11.3 More than one burst.** The rate is then a sum of several fading curves with different clocks, and does **not** follow Table 1. Signs: a rate that **rises again**, or falls much more slowly. Stay, start a **new** clock at the later event, read the meter at a fixed hour each day and plan from the **readings** `[UNVERIFIED: stated in words, no figures]`.

**11.4 Rain and wind.** Rain can bring dust down at any hour, and wash it off roofs into gutters, drains and puddles. Places can read **higher** after rain and the rule gives no warning. After rain, stay and re-read; do not use an old R1 for a new decision.

**11.5 The exponent itself.** 1.2 is a planning value. Illustration only, **not** a sourced range (script):

| Exponent | Rate at 48 h | at 336 h | Dose, hour 24 to 336 (R1-hours) |
|---|---|---|---|
| 1.0 | 1/48 | 1/336 | 2.64 |
| **1.2** | **1/104** | **1/1,075** | **1.09** |
| 1.4 | 1/226 | 1/3,443 | 0.46 |

A shift of 0.2 changes the later dose by about 2.4 times either way. A **measured** fall beats an assumed one, and the time-only plan carries a wide margin.

**11.6 Reactor and stored-fuel releases.** A plant or fuel store releases substances that fade at different speeds, some over years. Readings fall much more slowly than Table 1. Go to C01 ch 2 section 12 and C01 ch 9. **Waiting two weeks does not solve it.**

**11.7 Patchiness.** A reading is for one place. Dust lies in drifts and heaps in gutters, under eaves, in hollows, field edges and under trees, and rates there can be several times open ground (C01 ch 10) `[UNVERIFIED: no figure read]`. Read at the same place and height each time, and again where you will work.

**11.8 Shelter factor.** The slab arithmetic of C01 ch 4 is an upper bound; one source's own closed-shelter figure was about **a ninth** of the slab result (C-C01-1). Use the lower PF.

## 12. Failure modes and troubleshooting

| What you see | Likely cause | What to do |
|---|---|---|
| Readings fall more slowly than Table 1, or **rise** | Fresh dust; second burst; rain-out; reactor material | Stay and shut up. Plan from readings at fixed hours |
| Inside rate higher than expected | Weak roof or wall; dust carried in | Move to the best spot; strip outer clothing; wash (ch 6); fix gaps (ch 4) |
| Meter reads zero outside | Dead battery, broken probe, **saturated or low-range counter** | Do **not** go out. Check on its test source; swap meters (C01 ch 5) |
| Two meters differ by over about 30 % | Calibration or energy response | Log both; plan with the higher |
| The flash hour is disputed | Missed time; stopped clock | Take the **more recent** time and write that it is an estimate |
| Ledger does not add up | Forgotten trips or work | Everyone who went out says so; count again |
| People refuse to go, or go unasked | Fear; boredom | Show the trip table; rota in public; talk (A03 ch 12, A08 ch 1) |
| Someone vomits within hours of a long exposure | Possible early radiation sickness, or fear, illness or food | Record the time; keep them in; C01 ch 8 `[UNVERIFIED]` |

## 13. Variants

**Standard** (checked meter, written clock, log, measured PF): sections 4 to 8 with real numbers. **Resource-constrained** (doubtful or no meter): Tables 1 and 3 for ratios and timing, the relative-cost ledger, the plan of section 7.3. **Emergency** (poor shelter, no log): stay a day if you can, write the hour you think it is, go **late rather than early** and short. **Last resort** (outside, no building): C01 ch 2 section 5.3; use the arithmetic to decide **when to move**, never to justify waiting in the open.

## 14. What NOT to do

- Do not use Table 1 as a limit. It says how fast, never how much.
- Do not trust a zero from a meter you have not checked.
- Do not fit your own exponent from two readings hours apart.
- Do not go out because "the table says a hundredth". A hundredth of a large number is large. Measure.
- Do not send the child, the pregnant person or the sick because they are quick, small or bored.
- Do not let one person do every trip because they offered.
- Do not forget to wash; do not hide a dose to avoid worry.
- Do not leave on a rumour. Leave on a route and a reason you can check.
- Do not invent a number you did not read, or round the safe way into the unsafe one.

## 15. Quick-reference card

**CLOCK.** Hour zero = the flash. Write the time on the wall. If unsure: choose the **later** guess for the flash (smaller hour count).

**DECAY.** Seven-ten rule: **7 h = 1/10, 49 h = 1/100, 343 h (2 weeks) = 1/1,000** of the hour-1 rate. Tables above for the days between.

**R1.** Reading × M (Table 1, hour of reading). Expected later rate = R1 ÷ M. Reading falls slower than expected: **stay**.

**TRIP COST.** Rate × minutes ÷ 60. Waiting until the clock is **1.8 times** as large **halves** the cost; **6.8 times** makes it ten times less.

**EXIT.** Pick the rate you will work in. Ratio = R1 ÷ that rate. Hours from Table 4 (10 → 7 h, 100 → 46 h, 1,000 → 13 days). **Measure on the day.**

**NO METER.** Stay at least 48 hours. Essential trips only by the rota. Outside work from day 14, in minutes at first, washing every time. This is a cautious plan, not a limit.

**LEDGER.** One page per person. Every trip, every time. Add the total. Wash. The lowest total goes next. Children and pregnant people do not go.

**ABOVE 10 R/h (0.1 Gy/h) outside:** no trip except to save a life (DHS responder turn-back point).

**NEVER.** Trust a zero. Trust a table over a meter. Go out because the clock says "it must be safe".

## 16. Cross-references

C01 ch 1 (units, section 9); ch 2 (first hour; trip rules, section 10; no-meter rules, section 11; plant releases, section 12); ch 4 (shelter factor); ch 5 (meters, measured PF); ch 6 (washing); ch 8 (radiation illness; children and pregnancy); ch 9 (plant releases); ch 10 (hot spots, lifetime record, sparing the young); ch 12 (tables and forms). A07 ch 1 to 4 and ch 10; A01 ch 2, 3, 4 and 6; A03 ch 12; A08 ch 1 and ch 6. C03 (grid loss), C07 (the cold year), C13 (compound events).

## 17. Figure list

1. **C01-F01 (exists):** `development/illustrations/C01/C01-F01-fallout-decay-curve.svg`, a log-log graph of relative rate against hours with points at 7, 49 and 343 hours. No grayscale or paper check yet.
2. **The seven-ten ladder.** Three steps down labelled 7 h, 49 h, 343 h, with a bar beside each at one tenth, one hundredth and one thousandth of the first.
3. **Cost of the same trip at different hours.** Bars for hours 6, 12, 24, 48, 72, 168 (Table 3), hour 24 marked.
4. **Where the dose falls.** One bar for two weeks outside split 68 % (to 24 h), 10 % (24 to 48 h), 15 % (48 h to day 7), 7 % (day 7 to 14) (script shares 0.684, 0.784, 0.932).
5. **Exit-time chart.** Ratio against hours with the rows of Table 4 marked.
6. **The ledger page.** The columns of section 6 with three example lines.
7. **Clock error.** Two bars, true and believed rate, when the clock is a day out at hour 48 (2.3 times).

## 18. Sources

**Read in full this run:** US Department of Homeland Security, "Quick Reference Guide: Radiation Risk Information for Responders Following a Nuclear Detonation", December 2016 (the 7-10 rule; the 10 R/h and 0.01 to 10 R/h figures; the acute-illness table; the 3.2 to 4.5 Gy figure; the 5 rem and 25 rem responder guides; written for trained responders after a 10-kiloton ground burst, and says it does not apply to other, less extreme, events). US HHS REMM page "Fallout: Relative Rate Decline of Radioactivity after Nuclear Explosion": factor of 10 for every 7-fold increase in time (from a 1999 AFRRI course); no exponent or limits on the page.

**Carried from earlier runs** (`registers/SOURCE-CACHE.md`): NATO FM 8-10-7 App. B, US OTA *The Effects of Nuclear War* ch. III, Health Physics Society Q14423, Kearny *Nuclear War Survival Skills*; a DHS course page on the limits of the 7:10 rule (single burst, known time, not a substitute for an instrument), cited in D1 and not re-read.

**Search excerpt only, not used as verified:** the formula R_t = R_1 t^-1.2 in the US planning guidance for a nuclear detonation (remm.hhs.gov). **Not read:** Way and Wigner (1948), Glasstone and Dolan, any health-physics text for the exponent's range, any rain-out figures. The CDC clinician page returned "not found".

## 19. Verification notes

**Safety-critical numbers, first.**

1. **Exponent 1.2 and the ladder.** The ladder (7 h to 10 %, 49 h to 1 %) was read on two official pages. The exponent is `[UNVERIFIED]` at primary level; values at 343 h and beyond go past what either page states `[UNVERIFIED]`.
2. **Dose-effect figures** (section 7.1) are copied from the DHS guide with its scope, not clinically reviewed. The CDC 0.7 Gy and 0.3 Gy figures in ch 1 and ch 2 were **not** re-checked and stay `[UNVERIFIED]`.
3. **The 10 R/h figure** is a responder turn-back point; its use as a household "no trip" level is the writer's adaptation `[UNVERIFIED as household guidance]`.
4. **No household dose limit or budget is given.** The ledger limit is left to the group.
5. **The no-meter plan** (48 hours, essential trips, outside work from day 14) rests on the table and on caution `[UNVERIFIED]`.
6. **Who may go** (no children or pregnant people; lowest total first; older fit adult first): precautions `[UNVERIFIED]`, to settle in C01 ch 8 and ch 10.
7. **R to Gy (1 R about 0.01 Gy) and Sv to Gy** `[UNVERIFIED constants]`.
8. **Clock error, several bursts, rain, hot spots:** only the clock-error arithmetic was checked.
9. **Shelter PF values** (10, 40, 100, 200) are invented to show the effect; no shelter was tested. **4 L of water a person a day** is a planning figure `[UNVERIFIED]`.

**Checked this run (arithmetic only, `manuscript/C01/calc/ch03_calc.py`, output `ch03_calc.out.txt`):** Tables 1 to 4; the ladder against the exact formula (3 %, 7 %, 10 % high at 7, 49, 343 h); the 1.8 and 6.8 factors; R1 = 20.7 R/h; shelter and trip doses; ledger sums (A 0.117 R, B 0.066 R, total 0.182 R); exit times (12.5 h, 85 h, 580 h); exponent uncertainties (0.27, 0.31, 0.09); clock-error ratios; the exponent table. The script checks sums, not the model or any health claim. One error was caught while writing (outside dose from hour 5 to 336 is 42.7 R, not 64 R). No independent re-run.

**Untested:** the ledger, trip sheet and rota. No specialist review. No print proof of tables.

**For the verifier:** read the primary source for the exponent and its range; read a clinical page for the dose bands; get household guidance from a health-physics source; keep Table 1 identical across ch 2, ch 3 and ch 12.

## 20. Sources folded into this chapter

D1 (`development/C01/C01-ch1-20261204T020000Z-...`): section 2 (principles 1 to 3), 8, 9.1, 9.2, 9.5 (replaced by a new example), 9.6 (gap filled only from the DHS page read), 11, 12, 14 (decay and timing rows), 22 (log form). Shielding, tools, inspection, earth loads (D1 sections 4, 6, 7, 9.3, 9.4, 13, 15 to 17) go to chapter 4. D2 (`development/C01/C01-ch2-...`): sections 8.4, 8.5 and 11 here; the rest to chapter 5. Chapter 2 trip tables are extended, not repeated. Figure C01-F01 exists. Script `review/calc/C01_fallout_calc.py` reproduced and extended.

