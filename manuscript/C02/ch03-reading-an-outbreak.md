# C02 Chapter 3: Reading an outbreak with pencil and paper: growth, R, final size and care load

Volume C02 Chapter 3: Reading an outbreak. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. Not field tested. Numbers marked `[UNVERIFIED]` have not been checked against a source.

No web source was read for this chapter. It folds in the C02 development draft D1 (`development/C02/C02-ch1-20261204T020000Z-reading-an-outbreak-growth-R-final-size-care-load.md`), sections 1 to 9, 11 to 15 and 17, with its Tables 1 to 4 and figure C02-F01, and extends it with a worked tally, a sensitivity table for the assumed periods, weekly re-estimation, and a fuller care-load and carer-rota section. The arithmetic is re-run by `manuscript/C02/calc/ch03_calc.py`. The model is generic and names no disease. Every disease-specific input (how long people are infected but not yet infectious, how long they are infectious, how many need bed care, for how long) is an assumption and is marked.

How the A volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed plans; A02, A04, A06, A08 and A10 by their central Alberta library chapter, written "A08 (Vol 8) ch 4" and so on.

## Purpose and when to use this chapter

Use this chapter when the question is: **"How fast is this growing, how many people will it reach, how many beds and carers do we need, and how much must we cut it to stop it?"** It gives you:

1. A **daily case log** and a tally board that need only pencil and paper (section 5).
2. **Growth rate and doubling time** from the log, with a lookup table (section 7.1).
3. **R**, the number of people each sick person infects, estimated from the growth rate, with a lookup table and a sensitivity table for the assumed periods (sections 7.2 and 7.3).
4. **How much contact must be removed** to turn growth into decline (section 7.4).
5. **Final size**: how many people an uncontrolled outbreak reaches (section 7.5).
6. **Peak size and timing** for a settlement of a few hundred to a thousand (section 7.6).
7. **Care load**: beds, nurse-hours, and how many carers you must train because carers fall ill too (section 7.7).
8. **Weekly re-estimation**, so that the plan follows what is really happening (section 8), and the **failure modes of counting** (section 13).

This chapter reads the numbers. It does not diagnose, and it does not say what to do about a particular disease. Recognising and counting cases is C02 ch 4; first actions are C02 ch 2; hands, water, food and surfaces are C02 ch 5; breath and masks are C02 ch 6; isolation, quarantine and carers are C02 ch 7; nursing is C02 ch 8.

**Why this matters.** An outbreak grows by multiplication. Counted weekly, a rise from 10 to 33 new cases looks like "a bad week"; counted as a doubling time of about four days (section 9, worked example) it tells you that in four more weeks the settlement could be carrying the load of a hospital. The count turns a feeling into a date: the date by which the beds, the carers, the water and the fuel must be ready.

## Triggers and warning signs

Start this chapter's method when **any** of these is true:

- You have a written case count (C02 ch 4) with at least **10 cases** and at least **two weeks** of daily counts, or a week of counts that is clearly rising.
- A second settlement or household cluster has cases and you want to know how long you have.
- Cases are rising and someone asks "will it just burn out?" or "how many will be ill at once?"
- You are deciding how many beds and carers to set aside, or whether a measure is working.
- Two weekly totals have been written down and the second is more than the first.

If you have fewer than 10 cases, do not compute R: the numbers jump about too much (section 13). Keep counting, act on the first-actions list of C02 ch 2, and use the rules of thumb in the last-resort variant (section 17).

## 1. Safety warnings first

1. **A model is not a patient.** If a person is severely ill, get the best help you can reach, now (C02 ch 4 section 7 and C02 ch 8). Never withhold care because the arithmetic says the average person will do fine.
2. **Do not delay protective action to wait for a better estimate.** Separate the sick from the well, wash hands, get fresh air through rooms, and set up the beds on the first day (C02 ch 2). Counting runs alongside these; it never replaces them.
3. **Every disease-specific number in this chapter is an assumption.** Latent period, infectious period, the share needing bed care and the days of care are examples. If a clinician, health worker or a reliable reference names the real figures for the disease you face, use those and redo the tables (section 7.3 shows how much the answer moves).
4. **The tables assume everyone mixes equally and nobody is immune.** Real settlements have households, workplaces and a few very sociable people. Real outbreaks start slower and are patchier. Use the tables for planning ranges, never as promises.
5. **Plan for the peak, not the average week.** The load in the worst week is several times the average (section 7.6).
6. **Protect carers first.** A rota that spends the carers on the first wave has none left for the second (section 7.7).
7. **Counting involves private information.** Use household codes, not names; keep the log with the named coordinator (C02 ch 4 section 13).
8. **No pathogen is handled, grown or tested by any step in this chapter.** Do not take samples from the sick or the dead to "find out the number". The method needs a pencil.

## 2. Prerequisites and cross-references

You need: counting, multiplication and division; a written daily log (section 5); the case definition from C02 ch 4 section 5; one named log-keeper and one deputy. No electricity, software or logarithm table is needed: Tables 1 and 2 give the answers directly.

Builds on A07 ch 1 and ch 2 (measuring, counting and keeping records), A07 ch 12 (teaching the method to others). Hygiene and water (A01 ch 2 and ch 3) come first for any gut illness; those are about contaminated water and food and are not well described by this model (section 13.7). Roles and rotas follow A08 (Vol 8) ch 1 to ch 4. Climate-specific shelter, fuel and water are in the B volumes. Compound events with other disasters are C13.

## 3. Principles

1. **An outbreak grows by multiplication.** It feels slow and then sudden. With a constant doubling time, each doubling adds as many cases as all the earlier ones together.
2. **The key number is R**, the average number of people each sick person goes on to infect. Above 1 the outbreak grows, below 1 it dies out. R is not fixed by the germ alone: it falls when people separate, ventilate, wash and wear masks, and when many are already immune.
3. **The growth rate r is observable; R is not.** You can read r from your log. You turn r into R only by assuming how long people are infected-but-not-infectious and how long infectious (section 7.2). So R is only as good as those assumptions.
4. **Growth stops when the susceptible run low.** The share of a settlement an uncontrolled outbreak finally reaches is large even at modest R (Table 3).
5. **The share of contacts to remove is 1 − 1/R.** Separating the sick, reducing crowding and protecting the carers count toward it the same way (section 7.4).
6. **In a small settlement one arrival does not always start an epidemic, but when it does it is quick and the peak is concentrated** (Tables 3 and 4). Prepare for the quick case.
7. **Every number is a planning tool, not a forecast.** Re-estimate weekly from your own log (section 8).
8. **Count the same thing the same way every day.** A changing case definition makes growth look faster or slower than it is (section 13.1).

## 4. Inputs, assumptions and conditions

Worked-example inputs. All are `[UNVERIFIED]` and are for the arithmetic, not for any disease.

| Quantity | Value | Basis |
|---|---|---|
| Settlement size N | 300 (also 1,000 in Table 4) | example |
| Mean latent period (infected, not yet infectious) | 3 days | assumed, generic |
| Mean infectious period | 4 days | assumed, generic |
| Mean generation interval, T_g | 7 days (3 + 4) | derived |
| Start | 1 case, everyone else susceptible | simplification |
| Share of the sick needing bed care | 20 per cent | assumed |
| Bed-care duration | 7 days | assumed |
| Nursing time | 3 hours per bed-care patient per day | assumed |

**The model.** A well-mixed settlement, equal susceptibility, no births, deaths or movement, and exponentially spread latent and infectious periods (the "SEIR" form). The first part of any real outbreak follows household clusters, so real curves start slower and are patchier than the tables.

**Condition tiers.**

- **Standard.** A written log, weekly estimates of r and R, Tables 1 to 4, a written plan for beds and carers ahead of the peak, separate rooms or buildings for the sick, written roles.
- **Resource-constrained.** A wall tally with one mark per new case per day; estimate the doubling time by eye from the tally (section 7.1); use Table 2 and accept an error of about half again either way.
- **Emergency.** A case is already in the settlement. Start the log today, separate the sick from the well, start water, soap and the carer roster, and estimate R after the first week.
- **Last resort.** No records and no one able to count carefully. Use rules of thumb (section 17): assume R above 1.5, expect most of an unprotected group to be reached (Table 3), expect the peak some 3 to 12 weeks after the first case for a few hundred to a thousand people (Table 4, days 23 to 87), and put all effort into separating and caring for the sick.

## 5. Tools and how to make them

**5.1 The daily log (paper).** Rule a page into columns: **Day number | New cases today | Cumulative cases | New recoveries | New deaths | In bed care | Carers sick | Notes**. One person keeps it. Two people copy it each week onto a second page kept in a different building. Write the **case definition** (C02 ch 4 section 5) at the top and mark the date of any change to it.

**5.2 The tally board.** A flat board or a wall with a grid: days across, cases per day up. One stone, bead or charcoal mark for each case in its square. Fix the axes with units (days; cases per day) and do not redraw them. A **log-scale board**, with the squares up the side labelled 1, 2, 4, 8, 16, 32, 64, 128, shows constant doubling as a straight line; a bend away from the line is the first visible sign that something has changed (either measures working or the susceptible running low).

**5.3 The doubling strip.** A strip of bark, card or wood marked 1, 2, 4, 8, 16, 32, 64, 128 along its length. Put the 1 on the cumulative count at one date, and read the day on which the count reaches the next mark. The number of days between marks is the doubling time.

**5.4 The weekly sheet.** One page, each week: week number; total new cases that week; total in the previous week; the ratio; doubling time (Table 1); R (Table 2); beds in use; carers sick; changes made. Section 8.

**5.5 The bed-space plan.** A floor plan on paper with numbered beds, a clean entrance and exit for carers, a hand-washing point, water, waste and a place to wash cloth. The 2 m spacing between beds used here as a planning target is `[UNVERIFIED]` as a protective distance. Layout and ventilation are C02 ch 6 and ch 7.

**5.6 No thermometer is made here.** Body temperature is not used in the model. Record "feels hot" or "chills" as notes only; never make them the case definition without the agreement of the person guiding the response (C02 ch 4).

**Substitutions.** If there is no paper, scratch the log on slate, bark or a wall. If there is no logarithm table, use Tables 1 and 2 (they were computed so that you never need one). If there is no clock, count days by the evening mark on a stick. If there is no one who can divide, use the doubling strip (5.3).

## 6. Counting correctly: the rules that make the numbers worth reading

These rules come before any arithmetic, because most bad estimates are bad counts.

1. **One definition, written down.** Use the C02 ch 4 case definition. Do not change it mid-outbreak without marking the date on the log and running both definitions for at least a week.
2. **Count by the day the person fell ill, not the day you heard.** If you can, enter the case against the day signs began. A late-reporting week looks like a quiet week followed by a surge. When dates of onset are unknown, count by day reported and say so.
3. **Count every case once.** One person, one line, one household code.
4. **Count the zero days.** A day with no new cases is a "0", not a blank.
5. **Use seven-day totals for the arithmetic.** Daily counts jump with weekends, feasts and who was at the door. Weekly totals smooth that (section 8).
6. **Count the carers who are sick separately.** That number decides how long you can keep going (section 7.7).
7. **Keep the log going when it hurts.** Name a deputy; if both are sick the log stops exactly when it is needed (section 13.3).

## 7. Calculations with worked examples

### 7.1 Growth rate and doubling time

*Doubling time*, T_d, is the number of days for the count of new cases (or of all cases so far, while the outbreak is young) to double. The *growth rate*, r, is the share by which it grows each day.

Formulas: r = ln(2) / T_d, and T_d = ln(2) / r, with ln(2) = 0.6931. From two counts C1 on day t1 and C2 on day t2, r = ln(C2 / C1) / (t2 − t1).

**Worked example.** Seven-day totals of new cases: 12 in the week ending day 10 and 24 in the week ending day 17. r = ln(24/12) / 7 = 0.6931 / 7 = 0.0990 per day, so T_d = 7 days.

**Table 1: doubling time, growth rate and what it does** (computed; the last column is what one case becomes in 28 days if nothing slowed it)

| Doubling time T_d (days) | r (per day) | Daily growth | Cases after 28 days from 1 |
|---|---|---|---|
| 2 | 0.3466 | 41.4 per cent | 16,384 |
| 3 | 0.2310 | 26.0 per cent | 645 |
| 4 | 0.1733 | 18.9 per cent | 128 |
| 5 | 0.1386 | 14.9 per cent | 49 |
| 7 | 0.0990 | 10.4 per cent | 16 |
| 10 | 0.0693 | 7.2 per cent | 7 |
| 14 | 0.0495 | 5.1 per cent | 4 |

The last column ignores people running out; in a settlement of a few hundred it is meaningful only up to the first couple of hundred cases. It shows why a short doubling time is an emergency while a long one is a slow fire you can get ahead of.

**By eye, with the tally board or doubling strip.** Mark the weekly total this week and last week. If this week's total is about double last week's, the doubling time is about a week. If it is about a third higher, the doubling time is about two and a half weeks. If it is about three times, about four days. The ratio of two successive weekly totals, compared with Table 1: a ratio of 2 means T_d = 7; 3.3 means T_d = 4; 1.4 means T_d = 14 `[UNVERIFIED rounding]`.

### 7.2 Estimating R from the growth rate

You cannot see R. You can estimate it from r if you assume how long people stay in each stage. Two estimates:

- **Upper bound** (all generations exactly the mean interval): R = e^(r × T_g).
- **Central estimate** (two-stage model, mean latent period T_lat and mean infectious period T_inf): R = (1 + r × T_lat) × (1 + r × T_inf).

Use the central estimate for planning and the upper bound as the worst case. How the shape of the interval between one case and the next changes this relation is described in Wallinga J, Lipsitch M, Proc R Soc B 2007;274:599-604, doi:10.1098/rspb.2006.3754 (abstract only read by the earlier draft, 2026-12-04; the formulas here were derived and tested by the script, not copied from the paper).

**Worked example.** r = 0.0990 (T_d = 7 days), T_lat = 3, T_inf = 4. Central R = (1 + 0.0990 × 3)(1 + 0.0990 × 4) = 1.297 × 1.396 = **1.81**. Upper bound: e^(0.0990 × 7) = e^0.693 = **2.00**.

**Table 2: R from doubling time** (T_lat = 3 days, T_inf = 4 days, assumed)

| T_d (days) | r (per day) | R, central | R, upper bound |
|---|---|---|---|
| 3 | 0.231 | 3.26 | 5.04 |
| 5 | 0.1386 | 2.20 | 2.64 |
| 7 | 0.0990 | 1.81 | 2.00 |
| 10 | 0.0693 | 1.54 | 1.62 |
| 14 | 0.0495 | 1.38 | 1.41 |
| 21 | 0.0330 | 1.24 | 1.26 |

### 7.3 How wrong can R be? The sensitivity of the assumed periods

The estimate moves with the periods you assume. The same doubling times, with shorter and longer stages (computed by the script):

**Table 2b: R, central estimate, for three assumed pairs of periods**

| T_d (days) | T_lat 2, T_inf 3 | T_lat 3, T_inf 4 | T_lat 5, T_inf 7 |
|---|---|---|---|
| 3 | 2.48 | 3.26 | 5.64 |
| 5 | 1.81 | 2.20 | 3.34 |
| 7 | 1.55 | 1.81 | 2.53 |
| 10 | 1.38 | 1.54 | 2.00 |
| 14 | 1.26 | 1.38 | 1.68 |
| 21 | 1.17 | 1.24 | 1.43 |

Read it this way: **the doubling time is the solid fact; R depends on how long people are sick and infectious.** A seven-day doubling time can mean R from about 1.5 to about 2.5. For planning, take the middle column and the right-hand column, and prepare for the right-hand one. If a trusted source tells you the real periods for the disease, use the closest column or recompute with the formula.

### 7.4 How much contact must be removed

The share of effective contacts that must be removed (by separating the sick, by immunity, by protection of the well, by fewer gatherings) is c > 1 − 1/R. Equivalently, R × (1 − c) must be less than 1.

**Worked example.** R = 2.5, so c > 1 − 0.4 = 0.60 (60 per cent). If you achieve only 40 per cent, the effective R is 2.5 × 0.6 = 1.5, and the outbreak still grows, only more slowly.

**Table 3: threshold, final size and chance of fizzling** (computed by repeated substitution)

| R | Share to remove, 1 − 1/R | Final size, uncontrolled | Chance one introduction fizzles |
|---|---|---|---|
| 1.2 | 16.7 per cent | 31.4 per cent | 68.6 per cent |
| 1.5 | 33.3 per cent | 58.3 per cent | 41.7 per cent |
| 2.0 | 50.0 per cent | 79.7 per cent | 20.3 per cent |
| 2.5 | 60.0 per cent | 89.3 per cent | 10.7 per cent |
| 3.0 | 66.7 per cent | 94.0 per cent | 6.0 per cent |
| 4.0 | 75.0 per cent | 98.0 per cent | 2.0 per cent |
| 6.0 | 83.3 per cent | 99.7 per cent | 0.3 per cent |

The threshold 1 − 1/R is the standard result of simple models (search excerpts of a 2023 PMC paper and a 2026 Berkeley preprint were seen by the earlier draft; full texts not read; `[UNVERIFIED]` for this chapter). Real people do not mix equally: if a few meet many, the real threshold can be lower or higher.

**Using the table.** If R is 2 or more, no single measure is likely to be enough. The measures **add**: R_effective = R × (1 − c₁) × (1 − c₂) × … where each c is the share removed by one measure (example: separating the sick removes 30 per cent, carer protection and ventilation a further 25 per cent, gatherings stopped a further 20 per cent; R = 2.5 × 0.7 × 0.75 × 0.8 = 1.05; the c values here are invented `[UNVERIFIED]` and must be treated as an illustration of how the factors multiply, not as measured effects). Reading it backwards: if after several weeks of measures the doubling time has not lengthened, the measures are not removing enough, whatever they feel like.

### 7.5 Final size

Without control, in a well-mixed, fully susceptible settlement, the share z ever infected satisfies z = 1 − e^(−R × z). Solve by repeated substitution: start with z = 1, work out the right-hand side, put the answer back in, and repeat until it stops changing.

**Worked example, R = 2.** z₁ = 1 − e^(−2) = 0.8647; z₂ = 1 − e^(−2 × 0.8647) = 0.8226; z₃ = 0.8070; z₄ = 0.8009; z₅ = 0.7985; z₆ = 0.7975; it converges to 0.797 (79.7 per cent). Table 3 gives it for other R.

**What final size is for.** It tells you how many people to plan for being sick at some time (N × z), how many carers will be ill (section 7.7), and how large the loss will be if nothing is done. In a settlement of 300 at R = 2.5 that is about 268 people; the work of the chapter is to cut that by getting R down, which Table 3 says needs more than 60 per cent of contacts removed.

**Chance of fizzling.** Table 3 last column is the chance that a single introduction dies out. It is an *optimistic* number: real infections are more uneven (a few people infect many), which makes sustained outbreaks more likely than the table says. Do not rely on luck. Treat every introduction as a likely epidemic.

### 7.6 Peak size and timing

Computed by numerical integration of the SEIR model (step 0.01 day), one case on day 0, T_lat 3 days, T_inf 4 days (script):

**Table 4: peak in a settlement of N people, uncontrolled**

| N | R | Ever infected | Peak infectious (people) | Peak as per cent of N | Peak exposed + infectious | Day of peak |
|---|---|---|---|---|---|---|
| 300 | 1.5 | 58.7 per cent | 11.2 | 3.7 | 19.6 | 67 |
| 300 | 2 | 79.8 per cent | 26.4 | 8.8 | 46.6 | 45 |
| 300 | 3 | 94.1 per cent | 50.6 | 16.9 | 90.7 | 29 |
| 300 | 4 | 98.0 per cent | 66.9 | 22.3 | 121.5 | 23 |
| 1,000 | 1.5 | 58.4 per cent | 36.4 | 3.6 | 63.8 | 87 |
| 1,000 | 2 | 79.7 per cent | 87.4 | 8.7 | 154.2 | 55 |
| 1,000 | 3 | 94.1 per cent | 168.3 | 16.8 | 301.4 | 35 |
| 1,000 | 4 | 98.0 per cent | 222.7 | 22.3 | 404.5 | 27 |

What to take from it:

- **The peak share hardly depends on settlement size** (3.6 to 3.7 per cent at R = 1.5; 8.7 to 8.8 per cent at R = 2; about 17 per cent at R = 3). Multiply by N.
- **The day of the peak grows slowly with N.** A settlement of 1,000 peaks about 10 to 40 days later than one of 300, not three times later.
- **At R = 3 about one in six people is infectious on the peak day**, and a few more are exposed and about to be. This is the load for which beds and carers must exist.
- **The final-size numbers match Table 3** to within 0.4 percentage points. The gap comes from starting with a single case in a finite population.
- **Figure C02-F01** plots infectious people against day for N = 300 at R = 1.5, 2 and 3.

**What the peak day means for action.** It is the date by which beds, carers, water, fuel and food for the sick must be in place. If your first case was on day 0 and your estimate of R is 2, Table 4 says to expect the peak at about day 45 for 300 people. Re-estimate each week: if you have been counting 21 days and R is 2.5 from your log, the peak is closer to day 30 to 35 `[UNVERIFIED interpolation]`.

### 7.7 Care load

Formulas: total ill = N × z; bed-care patients = total ill × f (f = the share needing bed care); bed-care days = patients × days of care; nurse-hours = bed-care days × hours per patient-day; peak beds ≈ peak infectious × f (assumes bed care coincides with the infectious period, a simplification that understates it if care lasts longer than infection).

**Worked example (all care inputs assumed).** N = 300, R = 2.5, z = 0.893: total ill = 268; f = 0.20: 53.6 (about 54) bed-care patients; × 7 days = 375 bed-days; × 3 hours = **1,125 nurse-hours**, about 141 eight-hour shifts.

**Peak beds and nursing hours per day at f = 0.20** (peak infectious × 0.20; nursing at 3 hours per patient-day; script):

| N | R | Peak beds | Nursing hours at the peak, per day |
|---|---|---|---|
| 300 | 1.5 | 2.2 | 6.7 |
| 300 | 2 | 5.3 | 15.8 |
| 300 | 3 | 10.1 | 30.4 |
| 300 | 4 | 13.4 | 40.1 |
| 1,000 | 1.5 | 7.3 | 21.8 |
| 1,000 | 2 | 17.5 | 52.4 |
| 1,000 | 3 | 33.7 | 101.0 |
| 1,000 | 4 | 44.5 | 133.6 |

**Turning hours into people.** One eight-hour shift is one carer. At 30 nursing hours a day (N = 300, R = 3) you need about 3.8 carers on shift every day. A carer cannot work every day, and carers fall ill, so the roster needs about **three times** the daily shifts `[UNVERIFIED planning factor]`:

| Beds in use | Nursing hours per day | Shifts per day | Carers on the roster (about three times) |
|---|---|---|---|
| 5 | 15 | 1.9 | 5.6 |
| 10 | 30 | 3.8 | 11.2 |
| 20 | 60 | 7.5 | 22.5 |
| 40 | 120 | 15.0 | 45.0 |

Round up. For a settlement of 300 with R above 2, plan to **train 10 to 15 people** as carers and a deputy for each shift lead `[UNVERIFIED]`.

**Carers fall ill too.** If carers share the settlement's attack rate (that is, with no protection at all), a group of 12 carers will have on average 7.0 ill at some time when R = 1.5, 9.6 at R = 2, and 11.3 at R = 3 (script; binomial, protection ignored). This is an upper bound, because C02 ch 6 and ch 7 protection of carers is meant to cut it sharply. Even so, **plan for a quarter to a half of the carers being out at once at the peak** `[UNVERIFIED]`, and **keep recovered carers on the roster** (whether recovery protects against a second illness is specific to the disease and is `[UNVERIFIED]` here; do not assume it).

**What the arithmetic does not say.** It does not say how many will die. That depends on the disease, on the water, food, warmth and nursing available (C02 ch 8; A03), and on the age and health of the people. Do not borrow a death rate from another disease; if a trained person gives one, use it, and write down its source.

## 8. Procedure: the weekly reading

1. **Day 0.** Start the log (5.1) and write the case definition at the top. Name the log-keeper and a deputy. Draw the tally board.
2. **Every day.** Count new cases against the definition; enter them; copy the cumulative count to the board; enter bed-care patients and sick carers.
3. **After 7 days with at least 10 cases, and then every 7 days.** Fill the weekly sheet (5.4): total new cases this week W₂ and last week W₁.
4. **Growth rate.** r = ln(W₂ / W₁) / 7. If you cannot take a logarithm, use Table 1 with the ratio W₂ / W₁ (section 7.1, by eye). If W₂ is less than W₁, the doubling time is "not doubling": write "falling" and go to step 9.
5. **Doubling time.** T_d = 0.693 / r, or read it from Table 1.
6. **R.** Read it from Table 2 for the periods you assume, and from Table 2b for the other two; write both the central estimate and the upper bound.
7. **Required reduction.** From Table 3: c > 1 − 1/R. If c is above 60 per cent, assume one measure will not do; add the measures of C02 ch 5 to ch 7.
8. **Care plan.** Read the peak beds from section 7.7 for your R and N (or the nearest row) and the roster from the shifts table. Set aside bed space and carers **one week before the projected peak day** (Table 4, updated by your own growth).
9. **Compare with last week.** If the new doubling time is **longer** than last week's, measures are working (or the susceptible are running low; Table 4 shows the curve bending before the peak). If it is **shorter**, they are not. Write "longer", "same" or "shorter" on the sheet and what you will change.
10. **Copy** the sheet to the second page in another building.

**Worked example: the invented tally, days 1 to 14.** New cases each day: 1, 0, 1, 2, 1, 2, 3 | 2, 4, 3, 5, 6, 5, 8. Week 1 total W₁ = 10; week 2 total W₂ = 33; ratio 3.3. r = ln(33/10)/7 = 1.194/7 = 0.1706 per day; T_d = 4.1 days. Table 2 (3 and 4 days): central R about 2.5, upper about 3.3. Section 7.4: c > 60 per cent (R = 2.5) to 70 per cent (R = 3.3). Section 7.7, N = 300: peak beds about 10 (R = 3) rising to about 13 (R = 4). Action: by the end of week 3 set aside at least 10 beds' space, train at least 12 carers, and check that handwashing, ventilation and separation (C02 ch 5 to ch 7) are in place at once. Do **not** use the cumulative total (43 by day 14) for the growth rate: it grows slower than new cases at first and gives a different, misleading r (the script prints 0.208 against 0.171 for the weekly totals).

## 9. Decision table

| What the log shows | What it probably means | What to do |
|---|---|---|
| Fewer than 10 cases | Too few to estimate | Count; act on C02 ch 2; do not compute R |
| Weekly total at least doubling (ratio 2 or more) | Doubling time a week or less; R probably above 1.8 | Set aside beds for the Table 4 peak now; train carers; double-check separation |
| Ratio 1.4 to 2 | Doubling time 1 to 2 weeks; R about 1.4 to 1.8 | Continue measures; add one more; keep counting |
| Ratio about 1 | Plateau, or measures just enough | Keep every measure; do not relax for at least two weeks |
| Ratio below 1 for two weeks | Falling | Go to the recovery rules (C02 ch 10); relax in steps, one measure at a time |
| Growth slows while the same number of people are in bed | Susceptible running low, or measures working | Check with the doubling time of the new cases, not the total |
| Carers sick above one quarter of the roster | The care system is breaking | Merge cohorts, shorten shifts, call for help to neighbours (C02 ch 7 section on cohorting) |
| A new cluster far from the old one | A new introduction | Restart a separate tally for it |
| Log and tally disagree | Copy error | The log is master; correct the board |

## 10. What not to do

- Do not compute R from fewer than 10 cases or from a single day.
- Do not change the case definition without marking the date and running both for a week.
- Do not read the cumulative total as the growth rate (use new cases per week).
- Do not use another disease's R, periods or death rate.
- Do not treat Tables 3 and 4 as forecasts of what will happen to *you*. They are what happens with no protection and equal mixing.
- Do not relax the measures because the weekly total fell for one week.
- Do not stop counting on the day when the carers get sick.
- Do not delay beds, water and carers until the estimate "is certain".
- Do not post the log where the whole settlement reads names. Use codes.
- Do not take samples, test blood, or culture anything to "improve the count".

## 11. Inspection and tests

- **Script re-run.** `manuscript/C02/calc/ch03_calc.py` regenerates Tables 1, 2, 2b, 3 and 4, the worked tally, the peak-beds table, the carer figures and the care-load example; output in `ch03_calc.out.txt` (run with `python3 -I`). All figures here match it.
- **Formula check.** The earlier draft compared the two-stage R and r relation against the simulated growth rate: R = 1.5, 2 and 3 gave r from the formula 0.06433, 0.11870, 0.21007 and from the simulation 0.06433, 0.11871, 0.21009 (agreement to 1e-4 or better; D1 section 11).
- **Hand check.** The final size at R = 2 is reproduced by hand in section 7.5 and by the script.
- **Paper test for a group.** Give a group the invented tally of section 8 and the tables; check they reach T_d about 4 days, R about 2.5 and a peak of about 10 beds without help. If they do not, simplify the weekly sheet. Not yet done.
- **Tally-board test.** Mark a log-scale board with the example counts; confirm that the points fall near a straight line. Not yet done.

## 12. Variants and condition notes

- **Standard.** Weekly estimates, written roles, assigned bed space, rota.
- **Resource-constrained.** No arithmetic beyond the weekly ratio: use section 7.1 by eye and Table 2; accept an error of half again.
- **Emergency (first case in the settlement).** Separate the first case and the household at once (C02 ch 7): it is the largest lever when the outbreak is small. List each new case's contacts (those who shared a room or close contact for long) and keep them together and apart from the rest for the monitoring period set by the person guiding the response (not set here).
- **Last resort.** No records. Use the rules of thumb of section 17. If another settlement is healthy and reachable, a small healthy group moving away can avoid exposure only if truly separated (own water, own food, no contact); this carries its own survival risks (A01; A06) and is not assessed here.
- **A very small group (under 30).** The tables are too smooth: with 10 people, one case in a household may be most of the outbreak. Count households, not people, and treat each household as one unit to keep apart.
- **A large town (over 5,000).** Count by neighbourhood; each neighbourhood is its own settlement for the tables; add them for the total beds.

## 13. Failure modes of counting and troubleshooting

### 13.1 The definition changes
Growth appears to jump or stall. Cure: one written definition; mark any change (rule 1, section 6).

### 13.2 Under-counting
The sick hide their illness (fear of isolation), or are not seen. T_d looks longer than it is and the peak arrives without warning. Cure: a daily check at the door (C02 ch 4 section 6); promises that the sick will be fed and cared for, not punished (A08 (Vol 8) ch 2).

### 13.3 The log stops when it matters
The log-keeper is sick, the carers are busy, the page is lost. Cure: deputy, second copy in another building, the minimal log (new cases, beds, sick carers) when time is short.

### 13.4 Late-reporting week
A week of low counts followed by a surge, because cases were not reported. Cure: count by the day signs began; re-enter earlier cases when you learn their dates.

### 13.5 Using the doubling time late
After depletion T_d lengthens even with no control. Table 4 shows the curve bending before the peak. Do not conclude that measures are working from a lengthened T_d alone if more than about a third of the settlement has already been ill.

### 13.6 Reading the tables as forecasts
They assume equal mixing and no protection. Treat them as the "no action" line against which your own counts are compared.

### 13.7 A gut illness from a shared source
A shared well or a shared meal produces a rapid rise and then a fall within days, not repeated generations. R and T_d are the wrong tools; trace the source (C02 ch 4 section 10) and fix the water (C02 ch 5; A01 ch 3).

### 13.8 Using R from somewhere else
Do not. R depends on the place, the season and the people.

| Symptom | Likely cause | Action |
|---|---|---|
| Doubling time jumps around from day to day | Too few cases | Use weekly totals; wait for 10 cases |
| Doubling time lengthening, cases still rising | Measures working or susceptible running low | Compare with Table 4's bend; keep measures |
| Peak earlier than Table 4 | R higher, or more than one introduction | Re-estimate with later data |
| Few cases, then a sudden surge | Household or gathering cluster | Look for a shared meal, well or gathering (C02 ch 4) |
| Log disagrees with the board | Copy error | Compare daily; the log is master |
| Estimated beds never needed | R or f too high; measures working | Keep the beds for one more week; relax only in steps |
| Beds all full, more waiting | f too low, care lasts longer, or R higher | Cohort the sick; use the bed-space plan's overflow; call neighbours |

## 14. Maintenance

Rotate the log-keeper weekly during the peak. Redraw the tally board when the grid is worn. Recheck the tables whenever you get a better figure for the latent and infectious periods. Keep the log after the outbreak ends: it is the record for recovery (C02 ch 10), for the next outbreak and for comparison with other settlements.

## 15. Resource use

Paper or board, charcoal or chalk, a day count and one trained log-keeper with a deputy. About 15 minutes a day for the log, one hour a week for the estimate. Nursing time is the dominant resource: the worked example needs 1,125 nurse-hours over the outbreak (section 7.7), about 141 eight-hour shifts, plus the time lost to carers' own illness.

## 16. Environmental limits

The method is not climate-specific, but survival of infectious agents, crowding in winter housing and water availability change R with the season, so a new season can change r without anything else changing. In severe cold or heat the bed space may become a hazard in itself (A01 ch 4 to ch 6; B volumes). Daylight limits log-keeping: provide light and a place for the keeper to work.

## 17. Rules of thumb for the last-resort case

When no one can keep a log:

1. **Assume R above 1.5** and that most of an unprotected group will be reached (about 6 in 10 at R = 1.5, 8 in 10 at R = 2, 9 in 10 at R = 2.5; Table 3).
2. **Assume the peak comes weeks, not days, after the first case:** about 3 to 12 weeks for a few hundred to a thousand people (Table 4), earlier when R is high.
3. **Plan beds for 1 in 20 to 1 in 5 of the people at the peak** (peak infectious 3.7 to 22 per cent × f of 20 per cent, giving 0.7 to 4.5 per cent in bed care at once; to be safe plan bed space for 5 per cent of N `[UNVERIFIED]`).
4. **Plan carers at about one in 20 of the people** (15 carers for 300) and train a deputy for each.
5. **Separate the sick from the well on day 1**; wash hands and water; air the rooms (C02 ch 5 to ch 7).
6. **If you can make only one mark a day**, mark *new people who fell ill today* in one column and *people in bed* in another; that is enough for sections 7.1 and 7.7 by eye.

## 18. Risks and cautions

- All estimates are planning aids and are not medical advice. If a clinician can be reached, they come first.
- Isolation of the sick can cut off food, water and company. Plan for supplying and visiting them (A08 (Vol 8) ch 2; C02 ch 7).
- Record-keeping must not become a reason to expose carers to more danger. Protect carers first.
- Counts and names are private. Keep the log with the named coordinator and do not share it beyond the settlement.
- A model that says "peak in six weeks" can lead to complacency in week four. Keep the measures in place until the log shows a fall for at least two weeks.
- Specialist review is required before this chapter is relied on: an epidemiologist (the R and r relation, final size and the assumptions), a clinician (the share needing bed care and its duration; the monitoring period), and community leaders (the rules on isolation and records).

## 19. Quick-reference card (copy by hand; one page)

**READING THE OUTBREAK**

1. **Count every day**, with one written case definition. Note the day signs began.
2. **Weekly total W₂ this week, W₁ last week.** Ratio = W₂ / W₁.
3. **Ratio 3 or more: doubling in about 4 days. Ratio 2: about 7 days. Ratio 1.4: about 14 days. Below 1: falling.**
4. **R from doubling time (periods 3 and 4 days):** 3 d → 3.3; 5 d → 2.2; 7 d → 1.8; 10 d → 1.5; 14 d → 1.4. (Longer sickness means higher R: see Table 2b.)
5. **Contacts to remove: 1 − 1/R.** R 1.5 → 33 per cent; 2 → 50; 2.5 → 60; 3 → 67; 4 → 75.
6. **Share eventually ill if nothing is done:** R 1.5 → 58 per cent; 2 → 80; 3 → 94.
7. **Peak at once ill (infectious):** R 2 → 9 per cent; R 3 → 17 per cent. Peak day: 300 people, R 2 → day 45; R 3 → day 29.
8. **Beds at peak, 300 people (20 per cent need a bed):** R 2 → 5; R 3 → 10; R 4 → 13. For 1,000: 17, 34, 45.
9. **Carers on the roster: three times the daily shifts.** 10 beds → 12 carers.
10. **Set up beds and carers one week before the peak.**
11. **Doubling time longer than last week = measures working. Shorter = they are not.**
12. **Do not relax for two weeks after the weekly total starts to fall.**

## 20. Cross-references and figure list

**Cross-references.** C02 ch 2 (first actions, roles); ch 4 (case definition, line list, daily check, tracing); ch 5 (hands, water, food, surfaces); ch 6 (breath and ventilation); ch 7 (isolation, cohorting, carers); ch 8 (nursing); ch 9 (supplies and the community); ch 10 (recovery and relaxing measures); ch 12 (cards and forms). A01 ch 2 to ch 6 (water, sanitation, shelter); A03 (care of the sick); A07 ch 1 and ch 2 (measurement), ch 12 (teaching); A08 (Vol 8) ch 1 to ch 4 (roles, rotas, fair shares); B volumes (climate); C12 and C13 (collapse of services; compound events).

**Figure list (plain descriptions for the illustrator).**

- **C02-F01 Epidemic curves, settlement of 300.** Monochrome line plot, fixed axes 0 to 140 days and 0 to 70 people, three line styles (solid, dashed, dotted) for R = 1.5, 2 and 3. Drawn from the script. A draft exists in `development/illustrations/C02/C02-F01-epidemic-curves-community-300.svg`; not yet grayscale-proofed at print size.
- **C02-F03-2 The log-scale tally board.** A grid with days across and 1, 2, 4, 8, 16, 32, 64, 128 up the side; dots for the worked tally; a straight line through them.
- **C02-F03-3 The doubling strip.** A strip marked 1, 2, 4, 8, 16, 32, 64, 128 with an arrow showing days between two marks.
- **C02-F03-4 The weekly sheet.** The blank form of section 5.4 with the worked example filled in.
- **C02-F03-5 The bed-space plan.** Plan view: eight numbered beds, a clean entrance, an exit, a hand-wash point, a water barrel, a waste bin, a cloth-washing place.
- **C02-F03-6 Beds against days.** The N = 300, R = 3 curve with the bed count (20 per cent of infectious) marked, and a vertical line one week before the peak labelled "beds and carers ready".

## 21. Verification notes

**Safety-critical items (all `[UNVERIFIED]`; none checked against a source this run):**

1. **Care inputs (section 4 and 7.7):** 20 per cent needing bed care, 7 days of care, 3 hours per patient per day, the factor of three for the roster, and the one quarter to one half of carers out at once, are assumptions, not figures for any disease. Wrong values change beds and carers in proportion. A clinician or health worker must replace them.
2. **Latent and infectious periods:** 3 and 4 days are examples; Table 2b shows that R changes by half again either way. Use the real periods when known.
3. **Protective effect of each measure:** the c values in section 7.4 are invented to show multiplication; no measure has a figure here.
4. **Rule-of-thumb bed share (section 17):** 5 per cent of N is a planning figure derived from the tables, not checked.
5. **Bed spacing of 2 m:** a planning target, not a tested protective distance.

**Other unverified items:** the by-eye mapping from the weekly ratio to doubling time (it is a table lookup, rounded); the 10-case minimum for estimating; the "about a third of the settlement" rule for late T_d; the interpolated peak day in section 7.6; the 10 to 15 carers for 300 people.

**Arithmetic re-run** by `manuscript/C02/calc/ch03_calc.py` (output `ch03_calc.out.txt`, `python3 -I`): Tables 1 to 4 and 2b, the worked tally (week totals 10 and 33, r = 0.1706 per day, T_d = 4.1 days, central R 2.54, upper 3.30), the care-load example (268 ill, 54 bed-care, 375 bed-days, 1,125 nurse-hours) and the peak-bed and roster tables match the text. The tally numbers are invented.

**Not done:** no web source read this run; no independent re-run by a second person; no comparison with any real outbreak data; no field test of the log or the tally board; no paper-only walkthrough with a group; no specialist review; no print proof of the figure; five figures not yet drawn.

## 22. Forms, cross-references and sources

**Weekly sheet (copy by hand).** Week ___ Dates ___ to ___ | New cases this week W₂ ___ | Last week W₁ ___ | Ratio ___ | Doubling time (Table 1) ___ | R central ___ upper ___ (periods assumed ___ / ___) | Contacts to remove 1 − 1/R ___ | People in bed ___ | Peak beds expected ___ on day ___ | Carers on roster ___ sick ___ | Trend vs last week: longer / same / shorter | Changes made ___ | Copied to second page: yes / no.

**Daily line.** Day ___ | New ___ | Total ___ | Recovered ___ | Died ___ | In bed ___ | Carers sick ___ | Note ___.

**Sources.**
- Development draft D1: `development/C02/C02-ch1-20261204T020000Z-reading-an-outbreak-growth-R-final-size-care-load.md` (all substantive sections folded in; tables re-run).
- Wallinga J, Lipsitch M. How generation intervals shape the relationship between growth rates and reproductive numbers. Proc R Soc B 2007;274:599-604, doi:10.1098/rspb.2006.3754. Abstract read via Europe PMC 2026-12-04 (earlier draft); full text not read; formulas here derived and tested by script.
- Final size and threshold: standard simple-model results (Kermack and McKendrick, 1927; not re-read); threshold seen in search excerpts of PMC9931097 (2023) and a 2026 Berkeley preprint (earlier draft; excerpts only). Final-size equation checked against numerical simulation in the script (within 0.4 percentage points).
- Script: `manuscript/C02/calc/ch03_calc.py` and the earlier `review/calc/C02_outbreak_calc.py`.
