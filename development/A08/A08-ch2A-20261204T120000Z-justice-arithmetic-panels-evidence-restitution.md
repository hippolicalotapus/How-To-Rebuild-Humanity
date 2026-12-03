# A08 Chapter 2A — The arithmetic of small-group justice: panels drawn by lot, weighing evidence, restitution schedules, the case clock and the cost of confinement

**Volume:** A08 Society, governance, psychology and economics. **Companion to:** original Vol 8 Ch 2 "Law, Justice, Conflict Resolution & Property" (§3.3–3.9, §4.2–4.6, §7.4, §7.11; original text retained unchanged). **Status: DRAFT.** Verification label: **Calculation-checked** for the arithmetic only (review/calc/A08_justice_calc.py, output review/calc/A08_justice_calc.out.txt, exact integer and fraction arithmetic, two brute-force cross-checks). The procedural and ethical advice is **Draft**: it rests on the original manuscript and on reasoning, no new outside source was consulted, and no person with experience of mediation, arbitration or community courts has reviewed it. **Not specialist-reviewed. Not legally reviewed. Not field-tested.** Print-first: every table below is printed in full and every formula can be worked with pencil and paper.

---

## 1. Purpose

A group that has lost its courts still has quarrels, thefts, injuries and broken promises. The original Vol 8 Ch 2 says *what kinds* of rule, panel, remedy and mediation a community can use. This chapter supplies the numbers that stop those tools failing in practice:

1. How likely is a panel drawn by lot to be dominated by one faction, and how large should it be?
2. How reliable is a panel verdict, and what does a "need 5 of 7 to convict" rule trade away?
3. How should a panel weigh a footprint, a witness or a confession so that it does not convict an innocent person on "it matched"?
4. How is restitution priced and paid back in work-days, and when is a repayment plan too heavy?
5. How much of the community's time does a justice system consume, and what happens to waiting times when it is overloaded?
6. How are the deadlines of the procedure counted so that nobody is surprised?
7. Does a finder's share really make people report salvage honestly?
8. What does confining one person cost the rest?

The aim is a community that can decide disputes on paper, quickly, at a known cost and with known error, so that private revenge never looks faster or fairer.

## 2. Principles

1. **Settle the counting rules before any case exists.** Panel size, how it is drawn, the vote needed, the deadlines and the payment scale are written into the Book of Decisions (Vol08 Ch2 §3.8) while nobody is accused.
2. **A fair draw protects the minority only a little.** A panel drawn by lot from a community with a 30 % faction is dominated by that faction about one time in seven (Table 1). A lot is a safeguard against campaigning, not a guarantee of balance. Add recusal and appeal (Vol08 Ch2 §3.7).
3. **More judges are not automatically more reliable.** If members hear the same rumours and defer to the loudest speaker they act as one voter (Table 3). Hear evidence in the open, take written first impressions before talking, and then deliberate.
4. **A match is not a proof.** A clue that fits one innocent person in twenty is nearly useless in a pool of 60 (Table 5). Ask: how many innocent people also fit?
5. **Errors have two directions.** Every threshold trades wrongful convictions for wrongful acquittals (Table 4). Irreversible penalties demand the highest bar; reversible repairs may use a lower one.
6. **Count the cost of the remedy.** Guarding one person around the clock takes about 3.5 workers (Section 12). A remedy that the community cannot afford will be quietly dropped or replaced by violence.
7. **Always round up the time a person is owed and round down the time they are held.** Deadlines favour the accused and the injured; ties are resolved by the lighter remedy.

## 3. Prerequisites

Vol08 Ch1 and Ch1A (panels, lots, quorums; draw procedure in Ch1A §10); Vol08 Ch2 §3 (trial procedure), §4 (remedies), §5–6 (mediation), §7 (property); Vol08 Ch4A for work-day and person-day conventions; Vol03 Ch6 for trauma and mental-health care when a party is distressed; Vol01 Ch4 for injuries. Skills: multiplication, division, rounding up, reading a table. No calculator is needed; where a table is long, the formula is given as well.

## 4. Materials

Paper, pencil or ink; the Book of Decisions and the Register (Vol08 Ch2 §3.8, §7.10); lot tokens and a cloth bag (Ch1A §5); a clock (candle, water pot or watch; Ch1A §5); a calendar strip marked with the rest day; a ruled form for each case (Section 15). If the community has no paper, use notched sticks held by two witnesses and compared, with the verdict spoken into the record before a witness group (Ch1A §6).

## 5. Tools and how to make them

- **Case card (one per case).** A sheet or bark card with: case number, date opened (day number), parties, screening date, hearing date, verdict, remedy in work-days, appeal deadline, review date. The deadlines are filled in by the Clerk from the case clock (Section 11).
- **Day-number strip.** A strip of paper or a cord with 60 knots; each knot is one day; mark rest days. A cord with a bead at each rest day lets the Clerk count a deadline by sliding a marker. Make one for each open case so that nobody has to trust memory.
- **Odds card.** A card copied from Tables 1, 3 and 6 for your own community size.
- **Work-day ledger.** A page listing who owes whom how many work-days, with a column for each week's contribution (Section 15, Form 2).
- **Sealed first-impression slips.** Scraps of equal size on which each panel member writes "guilty / not proven" before any discussion; collected in a bag and counted aloud. No manufactured part is needed.

## 6. Substitutions

No paper: notched sticks (one stick per case, notch per fact) kept by two witnesses; verdict spoken before the assembled community. No clock: count slowly to 120 for each two minutes (Ch1A §6). Small community (under 15): a standing panel of 7 is impossible; use three drawn by lot and add one outside adviser from a neighbouring community if one exists (Vol08 Ch2 §3.3; Ch1 federation). If no neighbour exists, state in the record that the panel is small and that every serious penalty is automatically reviewed by the whole assembly.

## 7. Panels drawn by lot: capture odds

If the community has N eligible adults, F of them in one faction (a family group, a work gang, a newcomer party), and a panel of k is drawn without replacement, the chance that at least m of the panel belong to the faction is

P = Σ over j = m..k of C(F, j) · C(N − F, k − j) / C(N, k)

where C(a, b) is "a choose b" = a! / (b! (a − b)!). A majority is m = ⌊k/2⌋ + 1.

**Worked example (hand method).** N = 12, F = 5, k = 3, majority m = 2. C(12,3) = 220. Ways with exactly 2 faction: C(5,2) · C(7,1) = 10 · 7 = 70. Exactly 3: C(5,3) = 10. Total 80. P = 80 / 220 = 4/11 = 0.364. The script confirms this by listing all 220 panels.

**Table 1 — Chance a faction holds a majority of a lot-drawn panel (exact).**

| Community | Faction | k = 3 | k = 5 | k = 7 | k = 9 |
|---|---|---|---|---|---|
| 30 adults | 10 % (3) | 0.020 | 0.003 | 0.000 | 0.000 |
| 30 adults | 20 % (6) | 0.094 | 0.041 | 0.016 | 0.005 |
| 30 adults | 30 % (9) | 0.207 | 0.143 | 0.096 | 0.061 |
| 30 adults | 40 % (12) | 0.347 | 0.304 | 0.267 | 0.231 |
| 60 adults | 10 % (6) | 0.024 | 0.005 | 0.001 | 0.000 |
| 60 adults | 20 % (12) | 0.099 | 0.050 | 0.025 | 0.012 |
| 60 adults | 30 % (18) | 0.212 | 0.154 | 0.112 | 0.081 |
| 60 adults | 40 % (24) | 0.350 | 0.311 | 0.279 | 0.251 |
| 150 adults | 20 % (30) | 0.102 | 0.055 | 0.030 | 0.016 |
| 150 adults | 30 % (45) | 0.214 | 0.160 | 0.121 | 0.092 |
| 150 adults | 40 % (60) | 0.351 | 0.315 | 0.286 | 0.261 |

At exactly 50 % every odd panel has probability 0.500. (Figure A08-F04 plots the 60-adult case.)

**Reading the table.** A faction of 20 % has a one-in-ten chance of controlling a panel of three, one in twenty for five, one in forty for seven. A faction of 40 % controls a panel of nine more than one time in four. The table therefore recommends: panel of 5 as the standard minimum for any penalty heavier than a warning, and panel of 7 or 9 where a faction of 30 % or more exists. A larger panel reduces capture only for a faction below half.

**Zero representation.** For N = 60 the chance that a panel of 5 includes *nobody* from a 20 % faction is 0.31, and from a 10 % faction 0.58. A small group can therefore be absent from the bench for long periods. Remedy: fill one seat from each recognised group by agreement, and draw the rest by lot (the combined rule must be written in advance).

**Two-stage panels.** If a standing panel of 7 is elected and three are drawn for each case, the whole outcome depends on who was elected. If four of the seven belong to one faction, the chance that a drawn three has a majority from it is 0.629; with five of seven it is 0.857 (computed in the script). Election of a standing panel therefore moves the capture risk from the draw to the election. Set a rule that no faction may hold more than three of seven standing seats.

## 8. How reliable is a panel verdict?

If each member independently reaches the correct view with probability p, the chance that a majority (m = ⌊k/2⌋ + 1 of k) is right is

P(majority right) = Σ over j = m..k of C(k, j) · p^j · (1 − p)^(k − j).

**Worked example.** p = 0.7, k = 3: P = 3 · 0.7² · 0.3 + 0.7³ = 0.441 + 0.343 = 0.784. For k = 5 the script gives 0.8369 and confirms it by listing all 32 vote patterns.

**Table 2 — Chance a majority is right, independent members.**

| Member accuracy p | k = 1 | k = 3 | k = 5 | k = 7 | k = 9 | k = 11 |
|---|---|---|---|---|---|---|
| 0.60 | 0.600 | 0.648 | 0.683 | 0.710 | 0.733 | 0.754 |
| 0.70 | 0.700 | 0.784 | 0.837 | 0.874 | 0.901 | 0.922 |
| 0.80 | 0.800 | 0.896 | 0.942 | 0.967 | 0.980 | 0.988 |
| 0.90 | 0.900 | 0.972 | 0.991 | 0.997 | 0.999 | 1.000 |

**The independence warning.** Table 2 holds only if members form their views separately. Suppose that with probability c the whole panel simply follows one shared impression (a rumour, a forceful elder), and with probability 1 − c the members judge separately. Then P = c · p + (1 − c) · P(majority right).

**Table 3 — Seven members, shared influence c.**

| c (chance members merely follow one view) | p = 0.7 | p = 0.8 |
|---|---|---|
| 0 (independent) | 0.874 | 0.967 |
| 0.25 | 0.831 | 0.925 |
| 0.50 | 0.787 | 0.883 |
| 0.75 | 0.744 | 0.842 |
| 1 (one big voter) | 0.700 | 0.800 |

If members are influenced half the time, a panel of seven with p = 0.7 performs like a panel of three working independently (0.787 vs 0.784). *The value of a panel lies in independent judgement, not in head-count.* The procedural rules that protect it: written first impressions before discussion, the youngest speaker first in deliberation, no one reports an opinion on the matter outside the hearing.

The model is a teaching device. Real accuracy p is unknown and varies by case; the table gives the direction of the effect, not a prediction.

### 8.1 The convicting threshold

Let a panel of seven decide guilt and suppose each member is right with probability p (a guilty person is judged guilty with probability p, an innocent one is judged guilty with probability 1 − p). Requiring m guilty votes gives:

**Table 4 — Seven members: the price of the threshold (independent members).**

| Guilty votes needed (of 7) | p = 0.7: wrongful conviction | p = 0.7: wrongful acquittal | p = 0.8: wrongful conviction | p = 0.8: wrongful acquittal |
|---|---|---|---|---|
| 4 (simple majority) | 0.126 | 0.126 | 0.033 | 0.033 |
| 5 | 0.029 | 0.353 | 0.005 | 0.148 |
| 6 | 0.004 | 0.671 | 0.0004 | 0.423 |
| 7 (unanimous) | 0.0002 | 0.918 | 0.000 | 0.790 |

*Reading.* Raising the bar from 4 to 5 cuts wrongful convictions by a factor of four to seven but makes it about three to four and a half times more likely that a guilty person walks free. Unanimity is almost an acquittal machine unless evidence is very strong. Suggested rule: simple majority for restitution of property (reversible), five of seven for compensation above 30 work-days, six of seven for any confinement or exile. These are planning suggestions, not tested figures.

## 9. Weighing evidence: how many innocent people also match?

Suppose the community has N adults who could have done it, all equally likely before any clue, and a clue is L times more likely if the accused did it than if an innocent person had. Then

posterior odds = prior odds × L, with prior odds = 1 / (N − 1), and probability = odds / (1 + odds).

**Worked example.** A boot print fits the accused. Any innocent person has a 1-in-20 chance of leaving a print that fits (the print is common). L = 20. N = 60. Prior odds 1/59. Posterior odds = 20/59 = 0.339, probability = 20/79 = **0.253**. The print raised the chance from 1.7 % to 25 %, which is far from conviction. The pool of 59 innocent adults contains about 59/20 = 2.95 expected people who also fit.

**Table 5 — Probability the accused is the one, after one clue (exact).**

| Pool N | Clue fits 1 in 10 innocents | 1 in 100 | 1 in 1,000 |
|---|---|---|---|
| 30 | 0.256 | 0.775 | 0.972 |
| 60 | 0.145 | 0.629 | 0.944 |
| 150 | 0.063 | 0.402 | 0.870 |
| 300 | 0.032 | 0.251 | 0.770 |

**Table 6 — Likelihood ratio L needed to reach a target.** L = target odds × (N − 1).

| Pool N | "More likely than not" (0.5) | 0.90 | 0.95 | 0.99 |
|---|---|---|---|---|
| 30 | 29 | 261 | 551 | 2,871 |
| 60 | 59 | 531 | 1,121 | 5,841 |
| 150 | 149 | 1,341 | 2,831 | 14,751 |
| 300 | 299 | 2,691 | 5,681 | 29,601 |

**Rules that follow.**
1. **Always narrow the pool first.** Opportunity (who was present, who had the key, who could have been at the place) shrinks N. Halving the pool halves the L you need. A hearing that begins "who could have done it?" is more reliable than one that begins "who looks guilty?"
2. **Multiply only independent clues.** Two clues each with L = 20 in a pool of 60 give L = 400 and probability 0.872 (Table 5 method). But two clues that come from one source (the same witness repeating a story, the same print seen twice) are one clue: probability 0.253. Ask of each pair: if one is mistaken, is the other likely to be mistaken too? If yes, count one.
3. **A confession is a clue, not a verdict.** People confess falsely under pressure, to protect someone, or from confusion. If a false confession is only five times less likely than a true one (L = 5), a confession alone in a pool of 60 yields 0.078. Corroborate with something the confessor could not know unless involved.
4. **The standard of proof as numbers (planning only).** The original manuscript (Vol08 Ch2 §3.9) says "more likely than not" for minor harms and "firmly convinced" for serious penalties. As an aid to discussion, read the first as above 0.5 and the second as above about 0.95, then use Table 6 to see how strong the clues must be. These percentages are **planning conventions with no outside source**; they do not replace the panel's judgement.
5. **Beware rare-looking coincidence.** In a pool of 150, a clue that fits one innocent in 100 still leaves 1.5 innocent matches expected. Do not announce "the chance this is an accident is one in a hundred".
6. **Witnesses.** Treat a witness who knew the accused well and saw the act in daylight differently from one who glimpsed a stranger at dusk. No table can give L for a witness; the panel should write down its own estimate (for example "about 10 times more likely if true") and the reason, in the Book. A reason that cannot be written is not a reason.

## 10. Restitution and compensation in work-days

All remedies that repair loss can be expressed in **work-days (wd)**, one adult's ordinary day of work, to match the person-day convention of Ch4A. Using one unit prevents argument about whose goods are worth more.

**Formula.** Base = R + L + C + I, where R = work-days to replace or repair the item, L = work-days of income the victim lost, C = work-days of care given to the victim by others, I = delay interest. Interest = R × r × w, with r a weekly rate agreed in advance and w weeks of delay. Total = Base × M, where M is a recognition multiplier from the Book of Decisions (1 for a plain repair; larger for injury or breach of trust).

**Worked example.** A shelter was damaged. R = 10 wd; the victim was unable to work for 6 wd; a neighbour spent 4 wd caring; 3 weeks passed before repair; r = 1 % per week; M = 1.5. Interest = 10 × 0.01 × 3 = 0.30 wd. Base = 10 + 6 + 4 + 0.3 = 20.30 wd. Total = 20.30 × 1.5 = **30.45 wd**, rounded up to 31 wd. All values here are invented examples; the community sets its own r and M and states them before any case.

**Repayment time.** Weeks = ⌈D / c⌉, with D the debt and c the weekly contribution in work-days, *beyond what the offender needs for his or her own household*.

**Table 7 — Weeks to repay debt D at contribution c wd per week.**

| Debt D (wd) | c = 0.5 | c = 1 | c = 1.5 | c = 2 |
|---|---|---|---|---|
| 5 | 10 | 5 | 4 | 3 |
| 10 | 20 | 10 | 7 | 5 |
| 20 | 40 | 20 | 14 | 10 |
| 30 | 60 | 30 | 20 | 15 |
| 60 | 120 | 60 | 40 | 30 |
| 100 | 200 | 100 | 67 | 50 |

**Cap.** One work-day per week is one sixth of a six-day week (0.167); two is a third (0.333). Planning rule: *no contribution above one work-day per week unless the offender volunteers it, and no debt that would take longer than two years at that rate (104 wd) without a panel review.* Above that, the panel should reduce the amount, share it with the household or spread it over the community's common labour. A debt that cannot be repaid is a standing grievance, not a remedy.

**What is not priced.** Injury that cannot be undone, a death, and abuse are not settled by this arithmetic. Victims' safety is handled first (Vol08 Ch2 §4.5), and any case with these features goes to the panel, never to mediation alone (Vol08 Ch2 §6.1 "SAFE?" check). The scale in work-days is a convenience for property and lost work. It does not set the worth of a life or an injury.

## 11. The case clock

Deadlines in the original (screening within 1–3 days, hearing, appeal within about 7 days, review of confinement every 30 days; Vol08 Ch2 §3.4, §3.7, §4.6) are easy to miscount. Rule: **count from the day after the event; the last day is the nth day; a deadline that lands on a rest day moves to the next day.** The Clerk writes all deadlines on the case card on opening day.

**Worked example (day 0 is a Monday; day 6, 13, 20, ... are rest days).** Event on day 2 (Wed). Screening within 3 days: day 5 (Sat). Hearing within 14 days: day 16 (Wed). Verdict at the hearing; appeal within 7 days: day 23 (Wed). Remedy review 30 days after the hearing: day 46 (Fri).

**Table 8 — Case clock (day 0 = Monday, rest day = Sunday).**

| Event day | Screen by | Hearing by | Appeal by | Remedy review |
|---|---|---|---|---|
| 0 (Mon) | 3 (Thu) | 14 (Mon) | 21 (Mon) | 44 (Wed) |
| 2 (Wed) | 5 (Sat) | 16 (Wed) | 23 (Wed) | 46 (Fri) |
| 4 (Fri) | 7 (Mon) | 18 (Fri) | 25 (Fri) | 49 (Mon) |
| 5 (Sat) | 8 (Tue) | 19 (Sat) | 26 (Sat) | 49 (Mon) |

(Rest days are days 6, 13, 20, 27, ...; if your community's rest day differs, recompute with the rule above.) Note that deadlines computed with "14 days" in the original are *upper limits*; where possible hold the hearing sooner, especially when someone is restrained (Vol08 Ch2 §3.5), in which case the limit is the next day or two.

## 12. The cost of confining a person

One person watched continuously needs 168 hours of watch a week. A worker covers about 48 hours (6 days × 8 hours), so one post needs 168 / 48 = **3.5 workers**. In a community of 60 with about 42 adults, that is 8.3 % of the adult workforce; of 30, with 21 adults, it is 16.7 %.

**Table 9 — Workforce cost of confinement.**

| Arrangement | Watch hours per week | Full-time workers |
|---|---|---|
| Continuous watch | 168 | 3.50 |
| Night lock + day supervision (half the hours) | 84 | 1.75 |
| Curfew checks twice a day (assume 2 hours per day) | 14 | 0.29 |

| Community (adults = 0.7 N) | Adults | Share of workforce for one continuous post |
|---|---|---|
| 30 | 21 | 16.7 % |
| 60 | 42 | 8.3 % |
| 150 | 105 | 3.3 % |
| 300 | 210 | 1.7 % |

At 300 work-days per worker-year, one continuous post consumes about 1,050 work-days a year; restitution at one work-day a week returns 52. The post costs about twenty times what the offender could repay. **Consequence:** confinement is the last rung of the ladder (Vol08 Ch2 §4.2); lighter remedies (curfew, supervised work, restitution, separation of households) are not softness but the only ones a small community can sustain. Where confinement is unavoidable, record the watch roster and review at least every 30 days (original Vol08 Ch2 §4.6); rotate guards so no one guards a neighbour alone; and provide food, water, warmth, contact with family and medical care (Vol01 Ch4).

## 13. Case-load and waiting time

Assume a rate of r cases per 100 people per year, panel k = 3, and 14 hours of work per member per case (screening 1, hearing 5, deliberation 3, write-up 2, follow-up 3; planning figure). Annual panel hours = N × r/100 × 3 × 14; adult working hours are 2,400 each per year (6 days × 8 hours × 50 weeks) with adults 0.7 N.

**Table 10 — Panel time as a share of adult working hours.**

| Community | r = 5 | r = 15 | r = 40 |
|---|---|---|---|
| 30 | 1.5 cases/yr, 63 h, 0.13 % | 4.5, 189 h, 0.37 % | 12, 504 h, 1.0 % |
| 60 | 3 cases, 126 h, 0.13 % | 9, 378 h, 0.37 % | 24, 1,008 h, 1.0 % |
| 150 | 7.5 cases, 315 h, 0.13 % | 22.5, 945 h, 0.37 % | 60, 2,520 h, 1.0 % |

The share is independent of size because hours scale with population. Even at 40 cases per 100 per year the panel time is about 1 % of adult working hours: justice is **cheap compared with confinement or feuding**. The incidence rates are invented to show scale; no outside data were used. The community should count its own cases for a year.

**Waiting time.** If one hearing day a week can deal with c cases and cases arrive at λ per week, utilisation ρ = λ / c and the mean wait for a hearing slot in a simple queue is Wq = ρ / (c (1 − ρ)) weeks.

| Arrivals λ per week | Capacity c per week | ρ | Mean wait (weeks) |
|---|---|---|---|
| 0.3 | 1 | 0.30 | 0.43 |
| 0.6 | 1 | 0.60 | 1.50 |
| 0.8 | 1 | 0.80 | 4.00 |
| 0.9 | 1 | 0.90 | 9.00 |
| 0.9 | 2 | 0.45 | 0.41 |

*Rule:* when ρ reaches 0.8 add a second hearing day or a second panel; the wait grows steeply above that. Delay is itself an injustice and invites private revenge. The queue model assumes random arrivals and exponential service times; real cases cluster after a bad winter or a theft in the stores, so treat the figure as a lower bound.

## 14. Does a finder's share make people honest?

The original Vol08 Ch2 §7.4 proposes a finder's share of 10–25 % of strategic goods (fuel, food stocks, medicine, tools, seed) so that finders report honestly. Compare two choices for a finder of an item worth V to the community. *Report:* receive sV. *Conceal:* with probability 1 − d keep V; with probability d be detected and pay a fine F. Concealing pays more than reporting unless

sV ≥ (1 − d)V − dF, so s ≥ (1 − d) − d·F/V.

**Table 11 — Share s needed for honesty (0 means no share needed).**

| Chance of detection d | F = 0 | F = 0.5 V | F = V |
|---|---|---|---|
| 0.1 | 0.90 | 0.85 | 0.80 |
| 0.3 | 0.70 | 0.55 | 0.40 |
| 0.5 | 0.50 | 0.25 | 0.00 |
| 0.7 | 0.30 | 0.00 | 0.00 |
| 0.9 | 0.10 | 0.00 | 0.00 |

**Finding.** A 25 % share is enough only if the chance of being caught is at least 0.75 with no fine, 0.50 with a fine of half the value, 0.375 with a fine equal to the value. A 10 % share needs 0.90, 0.60 or 0.45. In a small community where a find is visible (a new tool, a sudden stock of fuel), detection is plausible but should not be assumed. **Recommendation (additive note, Section 19):** keep the 10–25 % share, but pair it with (a) a stated fine for concealment, (b) an open register of who holds what (Vol08 Ch2 §7.10), and (c) a rule that sharing in the register is public. The model assumes the finder values the item at the full community value V; if the finder values it more (needing it for a sick child), reporting should be matched by a request procedure for personal need. Figure A08-F05 plots the table.

## 15. Four operating conditions

**Standard condition** (paper, a clerk, 30 or more adults, a panel pool): Use the tables as printed; panel of 5 or 7 by lot plus any agreed seats; first-impression slips; case card and case clock; work-day ledger; open register; one hearing day a week.

**Resource-constrained condition** (little paper, 15–30 adults, few literate members): Panel of 3 drawn by lot plus one outside adviser; verdicts spoken and notched on a stick with two witnesses; restitution schedules written as a count of beans in a jar (one bean per work-day owed, one removed each week); Odds card replaced by three memorised rules (narrow the pool; count independent clues once; never convict on a single match).

**Emergency condition** (a serious act, danger now, tension high, few people): First protect people (separate the parties, treat injuries, post a watch) and delay the hearing for a day or two to let tempers cool (Vol08 Ch2 §3.9). Use temporary restraint only where a life is at risk (Vol08 Ch2 §3.5), state the reason in the record, review it within 24 hours, and use the lightest option (separation, supervised work, curfew) before the heaviest. Table 9 shows why continuous watch cannot last more than days.

**Last-resort condition** (no panel, no clerk, fewer than 10 adults, or a panel itself is accused): The community meets once; the accused is heard; a person from outside the parties, chosen by lot from those not related to either, writes the facts and the proposed repair; only reversible remedies are used; any proposal for exile or confinement is postponed until a neighbouring community or a wider assembly can review it. Write the case down, however crude, and state in the record that it was an emergency procedure with no review.

## 16. Steps for one case (standard condition)

1. **Open** the case card; write the day number; the Clerk fills in the deadlines from Table 8 and the case clock rule.
2. **Safety first**: ask "anyone frightened, hurt or coerced?" (Vol08 Ch2 §6.13). If yes, protect people and go to the panel; otherwise offer mediation (Vol08 Ch2 §5–6).
3. **Draw the panel** by lot from the pool, excluding relatives, anyone with a stake, and anyone who has spoken publicly on the case; check the draw with the counter of Ch1A §10. Use Table 1 to choose k.
4. **Define the pool of possible actors** (N) from opportunity; write N on the card.
5. **Hear** both sides and witnesses in the open; each clue is written with a stated estimate of how many innocent people would also fit (Table 5).
6. **First-impression slips**, counted aloud; then deliberate (Section 8).
7. **Decide** with the agreed threshold (Table 4); write the reasons in the Book.
8. **Set the remedy** from the lowest rung that works; price it in work-days (Section 10); write the schedule on Form 2.
9. **Appeal** window per the case card; **follow-up** at 2 weeks and 2 months (Vol08 Ch2 §4.8); close the case when the ledger is cleared.

## 17. Measurements, tests and checks

- **Count check:** two people count the slips and tokens; totals must agree before any announcement.
- **Arithmetic check:** each total (Section 10) is added twice, in different order, by two people.
- **Draw audit:** after a year, tally how often each person served; with N = 30 and panels of 5 the expected service count for each person is 5/30 per case; a person with far more or far fewer sittings than others indicates a flawed draw (Ch1A §10).
- **Deadline audit:** each month the Clerk lists cases with missed deadlines; any miss is reported to the assembly.
- **Outcome audit:** appeals, reversals and breaches of agreements are tallied each season; a reversal rate above about one in five should prompt a review of procedure, but no threshold is sourced.

## 18. Failure modes and troubleshooting

| Failure | Cause | Remedy |
|---|---|---|
| A faction fills several panels in a row | Chance (Table 1), a standing panel captured, or a rigged draw | Check the draw; add agreed seats; cap standing seats at three of seven; allow challenge. |
| Panel votes unanimously every time | Shared influence (Table 3), a dominant speaker | Written first impressions; youngest speaks first; observer notes. |
| Conviction on a match | Neglecting the pool (Table 5, 6) | Require the panel to state N and the "how many innocents fit" number. |
| Debt too heavy, offender defaults | Contribution above capacity (Table 7) | Cap; share with household; panel review at 52 and 104 wd. |
| Case waits weeks | Utilisation near 1 (Section 13) | Add a second hearing day or panel. |
| Guard burn-out, escape | Custody above capacity (Table 9) | Lighter remedy; rotate; limit to days. |
| Finders conceal goods | Detection low, share small (Table 11) | Register, fine, publicity. |
| Revenge killings | Delay, perceived unfairness | Faster hearing; protect the injured; mediate the families. |
| Scapegoating after a disaster | Group panic | Delay the hearing; use the strict standard (Section 9, rule 4). |

## 19. Corrections and additive notes (not edits to the original)

Recorded in registers/CORRECTION-REGISTER.md as C-A08-4 to C-A08-6 (arithmetic and internal-consistency items; originals unchanged):

- **C-A08-4**, original §7.4: "finder's share 10–25 % … to encourage honest reporting". The arithmetic of Table 11 shows the share alone does not do this unless detection is high; add the fine and the open register.
- **C-A08-5**, original §3.3 and §3.4: panel and jury sizes (3; 5–7; jury of 5–9) are given without odds. Table 1 and Table 4 add them; no change to the sizes, a note that a panel of 3 is captured by a 30 % faction about one time in five.
- **C-A08-6**, original §3.4, §3.7 and §4.6: time limits are stated (1–3 days, 7 days, 30 days) without a counting rule; Section 11 gives one. No numeric change.

## 20. Risks, limits and what needs specialist review

- **Legal and ethical review.** All statements about guilt, remedies and exile need review by someone with experience of arbitration, community justice or restorative practice. Nothing here is legal advice for the pre-collapse world.
- **Models are illustrations.** Table 2 and Table 4 assume independence and symmetric accuracy; Table 5 assumes equal prior suspicion; Table 10 and the queue assume invented rates. None has been tested against real panels.
- **Bias in the pool.** Narrowing the pool (Section 9 rule 1) can embed prejudice, since "who could have done it" is easily "who do we dislike". Require reasons from opportunity, not reputation.
- **Juveniles, mental illness, addiction** (Vol08 Ch2 §3.12): panel arithmetic does not apply to people who did not understand their act; follow Vol08 Ch2 and Vol03 Ch6, and obtain mental-health review.
- **No physical test**; nothing is physically built; nothing here constitutes a weapon, restraint device or interrogation method, and none is described.

## 21. Maintenance and resource use

Resources are paper, time and attention. Panel time at the highest rate in Table 10 is about 1 % of adult working hours. The Clerk's upkeep is a few hours a month. Review the Odds card, the Book and the work-day ledger every season; recompute Table 1 for the current community size using the formula in Section 7 (a pencil and Pascal's triangle suffice for small panels). Archive closed cases at the end of the year; keep copies in two places (Vol07 Ch6).

## 22. Environmental limits

Everything here is paper-based and independent of climate except the working calendar: winter reduces available work-days and daylight for hearings, and harvest or planting weeks make the "contribution c" less affordable; schedule repayment contributions around the labour calendar (Ch4A) and suspend them in the hungry months if the offender's own household is below a safe ration.

## 23. Cross-references

Vol08 Ch1 and Ch1A (panels, lots, quorums, recall); Vol08 Ch2 (§3 trials, §4 remedies, §5–6 mediation, §7 property, §8 contracts); Vol08 Ch4A (person-days and rations; labour calendar); Vol08 Ch5A (kinship, for recusal on grounds of relation: count steps to find conflicts); Vol03 Ch6 (trauma, mental health); Vol01 Ch4 (injuries, care of the restrained); Vol07 Ch6 (records). Forthcoming: Vol08 Ch3 (money and trade) will supply prices in work-days.

## 24. Forms (reproduce by hand on ruled paper)

**Form 1 — Case card.** Case no. ___ Opened day ___ Parties ___ / ___ Screening due ___ Hearing due ___ Pool N ___ Panel k ___ drawn by ___ checked by ___ First-impression slips: guilty ___ not proven ___ Verdict ___ Votes needed ___ Reasons (in the Book, page ___) Remedy (rung ___) Total wd ___ Appeal due ___ Review due ___ Closed day ___ Clerk's mark ___ Witness ___

**Form 2 — Work-day ledger.** Debtor ___ Creditor ___ Case no. ___ Debt D ___ wd Weekly contribution c ___ wd Weeks planned ⌈D/c⌉ ___ Week 1 ___ 2 ___ 3 ___ … Running total ___ Balance ___ Review at 52 wd: ___ Signatures ___

## 25. Illustrations

- **A08-F04** Chance a faction holds a panel majority (panel of 3, 5, 9; community of 60); development/illustrations/A08/A08-F04-panel-capture-by-lot.svg.
- **A08-F05** Finder's share needed against detection chance, with the 10–25 % band shaded; development/illustrations/A08/A08-F05-finders-share-vs-detection.svg.
Both were generated by review/calc/A08_make_justice_figures.py, rendered in Chromium and viewed; label overlaps found on first render were fixed. Not print-proofed.

## 26. Sources and verification status

| Item | Label | Basis |
|---|---|---|
| Hypergeometric capture odds (Table 1) | Calculation-checked | Exact fractions; brute-force list of all panels for N = 12, F = 5, k = 3 gave 4/11 |
| Majority accuracy (Tables 2, 3, 4) | Calculation-checked | Exact fractions; enumeration of all 32 vote patterns for k = 5, p = 0.7 |
| Evidence odds (Tables 5, 6) | Calculation-checked | Odds-form of Bayes' theorem; hand check 20/79 = 0.2532 |
| Restitution formulas and repayment (Table 7) | Calculation-checked | Assertions on worked example (20.30 wd; 30.45 wd) |
| Case clock (Table 8) | Calculation-checked | Counting rule applied by script; hand check of the day 2 row |
| Custody and case-load (Tables 9, 10) | Calculation-checked | Arithmetic only; staffing hours and incidence rates are assumptions |
| Queue (Section 13) | Calculation-checked | Textbook single-server formula, one hand check (ρ 0.8 → 4.0 weeks); model assumptions not validated |
| Finder's share (Table 11) | Calculation-checked | Expected-value formula; behavioural assumptions unvalidated |
| Panel design, thresholds, caps, standards of proof | **Draft** | Reasoning and the original manuscript; planning conventions with no outside source |

Not source-checked: any historical statement about wergild, juries or quarantine in the original; no outside source was consulted for this chapter. Not done: independent re-run of the script by a second person; paper walkthrough of a mock case with a group; print proof. Run by one author. Remaining specialist review: restorative-justice or mediation practitioner; lawyer or arbitrator; mental-health professional (Section 20).
