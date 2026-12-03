# A08 Chapter 3A — Keeping Honest Books: Check-Sums, Audit Samples, Record Copies, the Public Reserve, Seed Loans, Write-Downs and Trade Balances

**Volume:** A08 Society, governance, psychology and economics. **Companion to:** original Vol 8 Ch 3 "Economy, Trade, Barter and Money" (§3.7, §6, §7, §11, §15, P3.4, P3.8, P4.1, P4.6–P4.8, all retained unchanged). **Status: DRAFT, Calculation-checked by the author only** (script `review/calc/A08_economy_calc.py`, output saved in `review/calc/A08_economy_calc.out.txt`). **Not specialist-reviewed. Not field-tested. No outside source was consulted for this chapter, so nothing here is Source-supported.** Print-first: every figure is given as a table or a formula; nothing needs a computer or a screen.

The original chapter explains *what* a mutual-credit ledger, a granary band, a seed loan or a trade pact is. This chapter does the counting those tools need in order to work, and checks the original's own numbers while doing it. It answers eight questions a market-keeper, a granary-keeper or a council will actually face:

1. How do we catch a slip in a column of figures before it becomes a quarrel? (§7)
2. How many ledger lines must we check each month to find a bad one? (§8)
3. How much paper does a year of records take, and how many copies keep them safe? (§9)
4. How likely is it that our public grain reserve fails in a run of bad years? (§10)
5. Does the seed-loan failure clause of the original behave sensibly? (§11 — it has a flaw, and a repair is proposed)
6. How long does a capped write-down of hopeless debts really take? (§12)
7. When does a trade imbalance between two settlements reach its trigger? (§13)
8. Does the median test for inflation hold up with a small basket? (§14)

Two short sections close the arithmetic: what an unequal-arm scale error does after a pan swap (§15) and how many recording hours a market day takes (§16).

---

## 1. Purpose

A community that trades, lends and stores grain will make arithmetic and recording mistakes every week. Most are honest. A few are not. Both kinds do the same damage: trust falls, and the people who keep the books are blamed. This chapter gives the keepers paper-only methods that

- detect most slips at the moment they are made (§7),
- bound the chance that a bad line survives a monthly audit (§8),
- keep the records alive through fire, flood and seizure (§9),
- size and test the public reserve against runs of bad years (§10),
- make loans that cannot trap a borrower in a failure year (§11, §12), and
- keep inter-settlement accounts bounded and reconciled (§13).

## 2. Principles

1. **Checks are cheap; disputes are expensive.** A check that takes thirty seconds at the table saves a council session later.
2. **No check is complete.** Every check in this chapter has a stated blind spot (§7 gives the exact slips each misses). Use two different checks for sums that move seed, food or tools.
3. **Sample honestly.** A monthly audit of a *sample* finds frequent errors reliably and rare errors almost never (§8). Rare errors must be found by *totals*, not samples.
4. **Records are a community asset.** Copies in two separate places beat many copies in one (§9).
5. **A rule that punishes a good harvest is a bad rule.** A repayment clause must never leave a borrower worse off at a higher yield (§11).
6. **Write-offs are paid for by named people, openly** (original P4.1). The arithmetic of when they finish belongs on the same page as the rule (§12).
7. **Say which numbers are assumed.** Trade frequency, loss odds, bad-year odds and time per sale are *planning assumptions*, not measurements. Replace them with your own counts after the first year.

## 3. Prerequisites

- A written or agreed unit of account and a posted price board (original Ch 3 §3, §17.3).
- A ledger in use or planned (original §6) and at least two people able to read and write numerals and add, subtract, multiply and divide by hand.
- A public reserve, or a plan for one (original §11.5, §11.8), with a keeper and an outside auditor (original Ch 4 §1, §8: receiver, recorder, auditor).
- The council's rules for lending, write-downs and inter-settlement pacts (original §11.6, P4.1, §15).

## 4. Materials

| Item | Standard | Resource-constrained | Emergency | Last resort |
|---|---|---|---|---|
| Writing surface | Ruled paper pages, 25 lines to the page | Back sides of salvaged paper, ruled by straightedge; slate or board for daily work | Slate or whitewashed board, copied to paper weekly | Knotted cords and split tally sticks (§5) |
| Ink or pencil | Ink or pencil as supplied by the crafts volumes (dependency: paper and ink are not yet made in A-series; flagged in the handoff) | Pencil or charcoal; ink only for sealed totals | Charcoal on slate | None: notches and knots |
| Weights and scale | Balance and weights tested to ±0.5 % (original P4.7) | Balance with reference sack (Ch4A §4) | Balance with one stone of known weight, swap-and-average (§15) | Count equal containers; weigh one in ten |
| Check card | One card per keeper with the §7 tables and the form of §26 | Copy on the back of the price board | Memorised: "sum of digits, from the right, plus and minus" | Two witnesses add separately |
| Copy store | Two locked boxes in two separate buildings | One box in one building plus a second copy carried by a trusted household | One copy in a sealed jar buried or hidden at a second site | Public reading aloud, witnessed |

## 5. Tools and how to make them

**Check card.** Copy §7's two procedures and the table of slips in large letters on a card of stiff paper or a slate. Keep it with the ledger. *Making:* rule four boxes on a card; write "NINES", "ELEVENS", "SLIPS MISSED", "AUDIT". The tables themselves are in this chapter and need no tools.

**Ruled ledger page.** A ledger page with 25 lines, five columns (date, from, to, amount, initials of both parties) and a page-total box. *Making:* a straightedge and a pencil or a stylus; rule the lines 8 mm apart and the columns by marking the first sheet and folding the rest to match (fold, rub, rule). Rule 5 or 6 sheets at a time by laying them over a master with pinprick guides. The 25-line page is a planning figure used in §9 and is easily changed.

**Split tally stick (last resort, no paper).** The original describes tally sticks as historical records (original §6.3; details marked [verify] there). The method is simple and needs no writing:
1. Cut a straight stick of green hardwood or willow about 30–40 cm long. Notch the *debt* on one face with a knife. *Notch convention is local; agree it publicly and carve a key on the stick* (for instance, a wide notch = 10 Days, a narrow notch = 1 Day, a cut across the whole width = half).
2. Split the stick lengthwise so each half carries the same notches. The lender holds one half (the *stock*), the borrower the other (the *foil*).
3. At settlement both halves are laid together: a forged or altered notch will not match the grain and the cut. *Limit:* matching proves the notches match each other, not that the debt was fair.
4. Each stick carries the names or marks of the parties and a witness, burned or cut near one end.

**Knotted cord (last resort for tallies).** A cord with groups of knots for tens and units, one cord per account. It records a number; it cannot record who owes whom or why. Pair it with a witnessed oral statement.

**Counting board and slate.** The board of the original Ch 3 and A07 arithmetic aids is enough for all sums of this chapter.

## 6. Substitutions

- No ruled paper: rule once, copy forms by hand; or use slates and copy a weekly summary.
- No scale: count containers of equal size; sample-weigh one in ten (Ch4A §4).
- No second building for a copy: use a second household you trust, change which household holds it each year, and tell the council where the copy is.
- No outside auditor: use an auditor by lot (original Ch 1 lot-drawing; Ch1A §§ on sortition) from households with no debt to the keeper.
- No written arithmetic skill among the keepers: *teach* one more person the casting-out check; it takes minutes (§7).

---

## 7. Check-sums for hand arithmetic: what they catch and what they miss

The original P3.8.1 teaches **casting out nines**: reduce each number to its digit root and check that the roots add or multiply like the numbers. It notes the check misses some errors. This section counts exactly which ones, and adds a second check that covers the gaps.

### 7.1 Two checks

**Nines (digit root).** Add the digits; if the result has two digits, add again. Equivalent to the remainder after dividing by 9 (with 9 itself written as 0).

**Elevens (alternating sum).** Starting from the *right-hand digit*, add it, subtract the next, add the next, and so on. If the result is negative, add 11 until it is not; if above 10, subtract 11. This is the remainder after dividing by 11.

*Worked example.* 4,827 + 3,596 = 8,423.

| Number | Nines | Elevens (from right) |
|---|---|---|
| 4,827 | 4+8+2+7 = 21 → 3 | 7 − 2 + 8 − 4 = 9 |
| 3,596 | 3+5+9+6 = 23 → 5 | 6 − 9 + 5 − 3 = −1 → 10 |
| Roots/remainders added | 3 + 5 = 8 | 9 + 10 = 19 → 8 |
| Answer 8,423 | 8+4+2+3 = 17 → 8 ✔ | 3 − 2 + 4 − 8 = −3 → 8 ✔ |

Both checks pass, and 4,827 + 3,596 = 8,423 is right. (Script S1 re-derives the remainders; `n % 9` and `n % 11` agree with the digit rules for every number tested.)

### 7.2 What each check misses (exhaustive count)

The script tested every 5-digit amount from 10,000 to 99,999 against each kind of slip. "Missed" means the wrong number gives the *same* check value as the right one, so the check passes by mistake.

| Slip | Cases tested | Missed by nines | Missed by elevens |
|---|---:|---:|---:|
| One digit wrong | 3,960,000 | 1.818 % (only 0↔9) | **0 %** |
| Two neighbouring digits swapped (45 → 54) | 315,000 | **100 %** | **0 %** |
| Two digits with one between swapped (123 → 321) | 234,000 | 100 % | **100 %** |
| A stray zero added at the end (8,423 → 84,230) | 90,000 | **100 %** | 9.09 % |
| Any other random error in a column total (e between −9,999 and +9,999, not 0) | 19,998 | 11.11 % | 9.09 % (both together: 1.01 %) |

*What this means in practice.*
- **Nines miss every neighbour swap and every stray zero.** The original warned about transposition; it did not say that a zero added at the end (a very common slip when many amounts are written) is *always* missed, because multiplying by 10 changes the nines remainder by nothing.
- **Elevens catch every one-digit mistake and every neighbour swap**, and catch a stray zero except in about 1 case in 11.
- **Neither catches a swap of two digits with one digit between them** (123 written 321, 8,423 written 8,324). Add the numbers a second time *in a different order* for sums that matter (original P3.8.1 already says so).
- **Using both checks together** leaves about 1 random error in 100 undetected (11.11 % × 9.09 % ≈ 1.01 %; the exhaustive count gives exactly 202 of 19,998, 1.01 %).

*Worked slips.*
- 8,423 written **84,230**: nines 8 vs 8, passes; elevens 0−3+2−4+8 = 3 vs 8, **fails** ✔ caught.
- 8,423 written **8,243** (neighbour swap): nines 8, passes; elevens 3−4+2−8 = −7 → 4 vs 8, **fails** ✔ caught.
- 8,423 written **8,324** (swap with one digit between): nines 8 passes, elevens 4−2+3−8 = −3 → 8 passes ✘ **missed by both**; found only by re-adding.

### 7.3 Which check, when

| Sum | Minimum check | Why |
|---|---|---|
| Market sale of a few items | Say the sum aloud; buyer and seller each add | A short sum has few places to hide an error |
| Day's takings, page totals | Nines **and** elevens on the page total | Catches 99 % of random errors, all neighbour swaps |
| Seed, food reserve, tool loans, any account over 20 Days | Nines, elevens, and a second addition in reverse order, **by a second person** | The jump-swap hole must be closed by a different method |
| Annual settlement | Everything above, with the auditor adding separately | Final totals move value between households |

## 8. How many ledger lines must an auditor check?

A keeper cannot re-check every line every month. A *sample* works well when mistakes are common and badly when they are rare. The exact chance that a random sample of n lines out of N contains at least one of k bad lines is

> **P = 1 − C(N − k, n) ÷ C(N, n)**

(C is "choose": the number of ways to pick). The script evaluates it exactly and cross-checks it by listing every possible sample for a small case (N = 10, k = 2, n = 3 gives 8/15 both ways).

### 8.1 Table: lines to check for a given confidence (month of 600 lines)

| Bad lines in the month | Rate | Check for 90 % | for 95 % | for 99 % | Chance found if you check 30 | if you check 60 |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 1 % | 191 | 235 | 321 | 0.27 | 0.47 |
| 12 | 2 % | 104 | 132 | 190 | 0.46 | 0.72 |
| 30 | 5 % | 44 | 56 | 84 | 0.79 | 0.96 |
| 60 | 10 % | 22 | 28 | 43 | 0.96 | 0.999 |

For a month of 300 lines and of 1,200 lines the pattern is the same (script S2): the number needed depends mainly on the *rate* of bad lines, not on the size of the book. To find **one** bad line in 600 with 95 % confidence you must check **570 of the 600**: essentially the whole book.

### 8.2 What follows

1. **A sample of about 60 lines a month** (about an hour with two people, an assumed figure) finds a 5 % error rate 96 times in 100 but a 1 % rate only 47 times in 100. Use it to measure *how careless the book is*, not to prove it clean.
2. **Rare, large errors must be caught by totals.** Every page total is checked by nines and elevens (§7), every month's total by an independent addition, and every balance by the zero-sum rule of the mutual-credit ledger (original P3.4.3): the sum of all balances must be exactly zero. A ledger that does not sum to zero has an error *somewhere*; no sample is needed to know it.
3. **Pick the sample by lot, not by the keeper.** The auditor draws line numbers from a bag of numbered tokens, so the keeper cannot know which lines will be checked.
4. **Concentrate on large lines too.** If lines differ much in size, check **every line above a set size** (for example every line over 5 Days) in addition to the random sample. The tables above treat all lines as equal, which a real ledger is not. *This stratified rule is a design suggestion; its arithmetic is simple but it has not been simulated.*

---

## 9. Paper and copies: how much, and how many

### 9.1 How many lines a year (planning assumption)

> **Lines per year = households × recorded trades per household per week × 52**

The number of recorded trades per household per week is **an assumption**: it depends on how much trade goes through the ledger rather than being direct barter. At 25 lines to the page and two pages to the sheet:

| Households | Trades/week | Lines/year | Pages | Sheets (2-sided) | Sheets per 10 years |
|---:|---:|---:|---:|---:|---:|
| 30 | 1 | 1,560 | 63 | 32 | 320 |
| 30 | 3 | 4,680 | 188 | 94 | 940 |
| 60 | 1 | 3,120 | 125 | 63 | 630 |
| **60** | **3** | **9,360** | **375** | **188** | **1,880** |
| 60 | 5 | 15,600 | 624 | 312 | 3,120 |
| 150 | 3 | 23,400 | 936 | 468 | 4,680 |
| 150 | 5 | 39,000 | 1,560 | 780 | 7,800 |

*Reading.* A 60-household settlement at three recorded trades per household per week fills about **375 pages (188 sheets) a year**; ten years' records need about 1,900 sheets, plus copies. If paper is scarce this is a reason to **keep the ledger to value moved above a stated size** and leave small exchanges to direct barter and trust. It is also a reason to teach a compact page layout and to summarise closed years into one page per household.

### 9.2 How many copies

If each copy has an independent chance **q** of being lost over a decade, the chance that at least one of **n** copies survives is **1 − qⁿ**.

| q (loss per copy per decade) | 1 copy | 2 | 3 | 4 | Copies for 99 % | for 99.9 % |
|---|---:|---:|---:|---:|---:|---:|
| 0.10 | 0.900 | 0.990 | 0.999 | 0.9999 | 2 | 3 |
| 0.20 | 0.800 | 0.960 | 0.992 | 0.998 | 3 | 5 |
| 0.33 | 0.667 | 0.889 | 0.963 | 0.988 | 5 | 7 |
| 0.50 | 0.500 | 0.750 | 0.875 | 0.938 | 7 | 10 |

The *q* values are **assumed**, not measured. Damp, mice, misfiling and fire all contribute; assess your own storage and use the row that fits.

### 9.3 Copies in one place are not copies

Fire, flood or seizure takes out every copy in a building at once. The script separates site loss (probability **u** per decade, takes everything at that site) from independent copy loss (**q** = 0.10):

| Site loss per decade u | 3 copies in 1 site | 2 sites × 2 copies | 3 sites × 1 copy | 2 sites × 3 copies |
|---:|---:|---:|---:|---:|
| 0.05 | 0.949 | 0.9965 | 0.9970 | 0.9974 |
| 0.10 | 0.899 | 0.988 | 0.993 | 0.990 |
| 0.20 | 0.799 | 0.957 | 0.978 | 0.960 |

*Reading.* **Three copies in one building survive less often than two copies in two buildings** (0.899 against 0.988 at u = 0.10), and *three single copies in three places* do slightly better again; six copies in two sites (last column) are barely better (u = 0.05) or worse (u = 0.10 and 0.20) than three single copies in three sites. The script confirms the two-site formula by listing every combination of site and copy loss (all 64 cases). *Rule:* spread copies over **at least two buildings owned by different households**, three if the settlement is large.

## 10. The public reserve over a run of years

Original §11.8 sizes a reserve (20 t for 200 people, a 40 % shortfall) and notes that two bad years running empty it. This section puts a number on the risk, using a simple yearly model with stated assumptions:

- A **bad year** (40 % shortfall of one year's need) occurs independently with probability *p* each year; the original's "about one year in ten" gives *p* = 0.10.
- The reserve pays the shortfall as far as it goes. In a good year buyers add **refill** units (extra buying at the buy price). Quantities are in tenths of one year's need.
- The reserve starts full. Shrinkage (about 3 % a year in the original §11.8) is **left out**, which makes every figure here slightly optimistic.
- **Independence is an assumption and a weak one**: droughts and wet cycles run in spells. Treat the numbers as a lower bound on risk.

The script computes the exact probability of *at least one year in which the reserve cannot cover a bad year's shortfall* by following every reserve level year by year, and checks the method against all 4,096 possible 12-year sequences for two settings.

| Reserve (share of one year's need) | Refill per good year | 10 years | 20 years | 30 years | 50 years |
|---|---|---:|---:|---:|---:|
| **40 %** (original §11.8) | 10 % | 0.199 | **0.390** | 0.535 | 0.730 |
| 40 % | 20 % | 0.134 | 0.265 | 0.376 | 0.551 |
| 60 % | 10 % | 0.139 | 0.279 | 0.397 | 0.579 |
| 60 % | 20 % | 0.084 | 0.171 | 0.249 | 0.384 |
| 80 % | 10 % | 0.041 | 0.108 | 0.171 | 0.282 |
| **80 %** | **20 %** | 0.019 | **0.045** | 0.070 | 0.119 |
| 80 % | 40 % | 0.008 | 0.017 | 0.027 | 0.046 |
| 120 % | 20 % | 0.002 | 0.007 | 0.011 | 0.020 |

For an 80 % reserve with 20 % refill, a rarer or commoner bad year changes the 20-year figure to **0.006** (p = 0.05), **0.045** (p = 0.10) and **0.270** (p = 0.20).

Two bad years in a row somewhere in 20 years, at p = 0.10, happens with probability **0.161** (0.080 in 10 years, 0.235 in 30).

*What follows.*
1. **The original 40 % reserve has about a 2 in 5 chance of failing at least once in 20 years** under these assumptions. It is a one-bad-year insurance, as the original said, and a second bad year within the refill time defeats it. This does not make 40 % wrong; it makes the *refill rule* (extra buying in good years) as important as the size.
2. **Doubling the reserve to 80 % cuts the 20-year failure chance from 0.39 to about 0.11 at the same refill (10 %), and to 0.045 if refill is 20 %.** Refill rate and size trade against each other.
3. **Space and shrinkage rise with size.** An 80 % reserve for 200 people is 40 t, about 52 m³ at 770 kg/m³ (40,000 ÷ 770 = 52); at 3 % shrinkage about 1.2 t a year of rotation loss. Whether that is worth it is a council judgement; this section only prices the choice.
4. **Mutual-aid pacts count.** A neighbour's reserve under the pact of the original Ch 4 §10 can be modelled as extra reserve. The independence assumption holds *less* between neighbours (shared weather) — treat pacts as a smaller bonus than their size suggests.

## 11. Seed loans: checking the failure clause

Original §11.10 gives a 100 kg seed loan repaid with 120 kg at harvest, and a failure clause: if the harvest is **below 5 kg per kg sown**, repayment is cut to **15 % of the actual harvest**. The script tabulates the borrower's position.

| Yield (kg per kg sown) | Harvest (kg) | Fixed 120 kg: borrower keeps | Original clause: repays / keeps | Proposed min-rule: repays / keeps |
|---:|---:|---:|---:|---:|
| 2.0 | 200 | **80** | 30.0 / 170.0 | 30.0 / 170.0 |
| 3.0 | 300 | 180 | 45.0 / 255.0 | 45.0 / 255.0 |
| 4.0 | 400 | 280 | 60.0 / 340.0 | 60.0 / 340.0 |
| 4.9 | 490 | 370 | 73.5 / **416.5** | 73.5 / 416.5 |
| **5.0** | 500 | 380 | **120.0 / 380.0** | 75.0 / 425.0 |
| 6.0 | 600 | 480 | 120.0 / 480.0 | 90.0 / 510.0 |
| 7.0 | 700 | 580 | 120.0 / 580.0 | 105.0 / 595.0 |
| 8.0 | 800 | 680 | 120.0 / 680.0 | 120.0 / 680.0 |
| 10.0 | 1,000 | 880 | 120.0 / 880.0 | 120.0 / 880.0 |

### 11.1 What the table shows

1. **A fixed 120 kg leaves the borrower short of replanting seed** whenever the harvest is below 220 kg (yield under 2.2): at yield 2 the borrower keeps 80 kg and cannot even re-sow the 100 kg borrowed. The original is right that a fixed repayment is dangerous in a failure year.
2. **The original clause has a cliff at yield 5.** At yield 4.9 the borrower repays 73.5 kg and keeps 416.5 kg. At yield 5.0 the borrower repays 120 kg and keeps **380 kg — 36.5 kg *less* for a *better* harvest.** The repayment jumps by 46.5 kg across a difference of 10 kg in the harvest. The borrower is only back at the yield-4.9 position when the harvest exceeds 536.5 kg (yield 5.365).
3. **A cliff invites cheating and quarrels.** A borrower with a 505 kg harvest has an obvious reason to report 495 kg, and the lender has an obvious reason to dispute the weighing. This is a design flaw, not a fact about people: any rule where more harvest leaves you worse off will be tested.

### 11.2 The proposed min-rule (additive, for the council to adopt or reject)

> **Repayment = the smaller of (a) the agreed fixed amount, and (b) the agreed share of the actual harvest.**

With 120 kg and 15 %, the two are equal at a harvest of 120 ÷ 0.15 = **800 kg (yield 8)**. Below that the borrower pays 15 % of the harvest; above it, 120 kg. The repayment rises smoothly with the harvest and *never falls when the harvest rises*, so there is no cliff, and the borrower always keeps more with a better yield. The lender gives up the 120 kg guarantee in yields below 8 — the same sacrifice the original clause makes below yield 5, extended to a wider band. A council that wants the lender to carry less risk can set the share higher (say 20 % at yield 6 gives 120 kg at 600 kg) — the rule's form stays the same.

*Worked example.* Harvest 300 kg (yield 3): fixed 120 kg would take 40 % and leave 180 kg; the min-rule takes 0.15 × 300 = **45 kg**, leaving **255 kg**, enough for 100 kg of replanting seed and 155 kg of food. Harvest 900 kg: min(120, 135) = **120 kg**, the original fixed amount.

### 11.3 Does 20 % pay the lender? (re-run of original P4.6)

With seed bought at 0.20 Days/kg at harvest and a holding cost bringing the spring break-even to 0.236 Days/kg, the break-even surcharge is 0.236 ÷ 0.200 − 1 = **18 %**. A 20 % surcharge earns a real return of (24.0 − 23.6) ÷ 23.6 = **1.7 %** — the original's figure is confirmed. If the spring premium is smaller, the same 20 % surcharge earns more; if larger, less:

| Spring price above harvest price | Real return to lender of a 20 % surcharge |
|---:|---:|
| 8 % | +11.1 % |
| 18 % | +1.7 % |
| 27 % | **−5.5 %** |

So **tie the surcharge to the observed spring price premium**, as the original recommends: a flat 20 % rate loses money in a year when seed is unusually dear and is a heavy burden when it is not.

## 12. Capped write-downs: how long do they take?

Original P4.1.2 caps the yearly write-off at 5 % of the positive balances (420 Days of positives, 100 Days of hopeless debt) and computes about 100 ÷ 21 ≈ 4.8, "about five years". That assumes the cap stays at 21 Days each year. But the write-off is a levy on the *positive balances themselves*, which shrink as they pay. If the cap is recomputed each year as 5 % of the *current* positives, the schedule is slower:

| Cap | Year-1 write-off | Years if cap fixed at c × 420 | Years if cap on current positives | Cleared by then |
|---:|---:|---:|---:|---:|
| 2 % | 8.4 | 11.9 (12) | 14 | 103.5 |
| **5 %** | **21.0** | 4.76 (5) | **6** (5.3 exactly) | 111.3 |
| 10 % | 42.0 | 2.38 (3) | 3 | 113.8 |

Cumulative cleared after t years = 420 × (1 − (1 − c)ᵗ). At c = 5 % that is 21.0, 41.0, 59.9, 77.9, 95.0 and 111.3 Days after 1 to 6 years — so five years clears only **95.0** of the 100 Days, and a sixth round is needed. The positives end at 420 − 111.3 = about **309 Days**. A holder with +55 Days pays 2.75 Days in year 1, about 2.24 Days in year 5 (the balance has shrunk), and holds about 40.4 Days after six rounds. Everyone's balance shrinks in the same proportion — about 26 % in six years at 5 % — which is the *price of the write-down*, the same for all, openly.

*Rule:* **state in the council's rule whether the cap is a share of the original positives or of the current positives**, and say how many years that gives. The two readings differ by one year at 5 %.

## 13. Trade balances between settlements

Original P4.8 sets a limit of −200 kg wheat-equivalent with a trigger at 75 % (150 kg). This table gives the number of caravan seasons before the trigger and the limit, if one settlement runs steadily behind by a fixed amount each season.

| Drift against A per season (kg) | Seasons to trigger (150 kg) | Seasons to limit (200 kg) | Balance at the trigger |
|---:|---:|---:|---:|
| 10 | 15 | 20 | −150 |
| 25 | 6 | 8 | −150 |
| 40 | 4 | 5 | **−160** |
| 50 | 3 | 4 | −150 |
| 75 | 2 | 3 | −150 |

*Reading.* A season-by-season drift of 40 kg overshoots the trigger by 10 kg: balances are only checked at caravans, so the trigger is a *minimum*, not an exact moment. Set the trigger a drift-size below where you want to act, or check more often than the caravan.

*Zero-sum check at every reconciliation.* A's balance with B and B's balance with A must be equal and opposite: −150 and +150 sum to zero. Both market-keepers sign. If they do not sum to zero, one set of books has an error; use §7's checks on both, then go through the disputed items one by one (original P4.8, rule 4: remove a disputed item from the account until a panel decides).

## 14. Telling inflation from a one-good shock: a safer rule for small baskets

The original P3.4 flags inflation when the **median** price change across the basket is over 5 %, and calls a spread of changes across most goods the sign of inflation. With a basket of four goods the median is the average of the two middle values. The script shows what that rule does when *k* of *n* goods jump by 60 % and the rest do not move:

| Basket size n | k = 1 | k = 2 | k = 3 | k = 4 |
|---:|:--:|:--:|:--:|:--:|
| 4 | no | **flagged** | flagged | flagged |
| 5 | no | no | flagged | flagged |
| 6 | no | no | flagged | flagged |
| 8 | no | no | no | flagged |

*(F = flagged as inflation by the median test.)* In a four-good basket, **two goods jumping and two staying put gives a median of 30 % and a flag for "inflation"**, although half the basket did not move. A two-good shock is the commonest real pattern: a bad harvest raises both wheat and flour; a washed-out road raises wheat and salt. In the original's own Scenario 3 (wheat +60 %, firewood +40 %, others 0) the median is +20 % and the original rule flags inflation incorrectly.

**Proposed refinement (additive):** flag inflation only if **at least 3 in 4 goods rose by more than 5 % *and* the spread (largest change minus smallest) is under 20 percentage points**. Re-run on the original scenarios: Scenario 1 (changes +60, 0, 0, 0): one good in four rose, so *relative shock* ✔. Scenario 2 (+12, +10, +15, +12.5): all four rose, spread 5 points, so *inflation* ✔. Scenario 3: two of four rose, so *not inflation* ✔. Basket totals re-run: 23.0 base; 26.0 and 26.1 in the two scenarios; index 113.0 and 113.5 — the original's figures hold. **The 3-in-4 and 20-point limits are starting points to argue about**; they have not been tested against real price series.

## 15. How much unequal-arm error does swap-and-average absorb?

A balance with arms of slightly different length reads high on one side and low on the other. If the true weight is W and the arm ratio is r, the first weighing reads W × r and the swapped weighing W ÷ r. The *geometric mean* √(W r × W ÷ r) = W exactly (original §7.2, 20/21 and 1.05 example). A simpler habit is the *arithmetic mean* of the two readings, which is not exact; its error is **(r + 1/r)/2 − 1**.

| Arm ratio r | Error of one weighing | Error of the average of two |
|---:|---:|---:|
| 1.002 | 0.200 % | 0.0002 % |
| 1.005 | 0.500 % | 0.0012 % |
| 1.01 | 1.000 % | 0.0050 % |
| 1.02 | 2.000 % | 0.0196 % |
| 1.05 | 5.000 % | 0.119 % |
| 1.10 | 10.000 % | 0.455 % |

*Worked example.* A true 5.000 kg load on a scale with r = 1.01 reads 5.050 kg and, after the pan swap, 4.9505 kg. The average is 5.00025 kg (error 0.005 %); the geometric mean is 5.000 kg. A **single** weighing passes the original P4.7 staple tolerance (±0.5 %) only if r ≤ 1.005. The **average of a swap pair passes it up to r ≈ 1.105**, so an unequal-arm balance is perfectly usable for fair dealing *if both weighings are done and averaged*. It is still not acceptable for a keeper's market scale if buyers weigh once; the master scale of the original P4.7 must still pass the ±0.5 % test in a single weighing.

## 16. The market-keeper's time

How many keepers does a market day need? If recording each sale (weigh or count, agree, write, witness initials) takes *t* minutes:

| Households at market | Sales each | Sales | Hours at 2 min | at 3 min | at 5 min |
|---:|---:|---:|---:|---:|---:|
| 30 | 1 | 30 | 1.0 | 1.5 | 2.5 |
| 60 | 1 | 60 | 2.0 | 3.0 | 5.0 |
| 60 | 2 | 120 | 4.0 | 6.0 | 10.0 |
| 150 | 2 | 300 | 10.0 | 15.0 | 25.0 |

At 3 minutes a sale and a 4-hour market, one keeper copes with a 60-household market of one sale each (3.0 hours), two keepers with 60 households at two sales each, **four** with 150 households at two sales each (15 hours of recording ÷ 4 hours), and six with three sales each. *The 3 minutes is an assumption.* The practical conclusion is the original's: **record only value above a stated size** and leave the rest to trust; a keeper who is writing cannot also be watching the scale, and a book kept in a hurry is a book with errors.

---

## 17. Four operating conditions

| | Standard | Resource-constrained | Emergency | Last resort |
|---|---|---|---|---|
| **Situation** | Settled community with paper, a scale and two or more literate keepers | Paper short, one keeper, scales rough | Crisis (famine, flood, epidemic): grain and credit are the whole economy | No paper, no scale; trust and memory only |
| **Ledger** | Full ledger; both checks on every page; second addition on totals over 20 Days | Record only exchanges above a stated size; slates for small ones; weekly copy to paper | Record only: grain in, grain out, loans of seed and food, labour credit. One page a day | Split tally sticks and knotted cords for loans; public oral statement before three witnesses for everything else |
| **Checks** | Nines and elevens; monthly sample of 60 lines by lot; zero-sum check | Nines on every total; monthly 30-line sample; zero-sum check | Two people add every total separately; read to the council | Two witnesses count aloud; matching of tally halves |
| **Copies** | Two sites, different households | One copy plus a carried copy | One sealed second copy at a second site | Public reading each month; whole group remembers |
| **Reserve** | Size by §10; refill rule posted | Smaller reserve plus mutual-aid pact; accept §10's higher failure odds | Ration under Ch4A; reserve release by posted rule | Share stores openly, unrecorded loans prohibited for seed and food |
| **Seed and food loans** | Min-rule (§11), seed never security | Min-rule | Seed loans only with failure clause; no new debt for food: gift or ration | No loans of seed; gift only |
| **Inter-settlement** | Credit limits and triggers (§13) | Goods for goods; deposit | Mutual aid first, accounts after | Barter in presence of witnesses |

## 18. Steps for a monthly close (standard condition)

1. **Close the books:** stop writing in the month's pages; the keeper initials the last line.
2. **Page checks:** for each page, the keeper computes the page total; a second person computes it separately; both check by nines and elevens (§7.3).
3. **Zero-sum check:** add all positive and all negative balances; they must be equal and opposite. If not, **stop** — find the error (step 7) before anything else.
4. **Draw the sample:** the auditor draws line numbers from a bag (about 60 lines from 600; §8) plus every line over the agreed size; checks each against the other party's record or witness.
5. **Reserve card:** count the stored grain by the three-person rule; compare with the book; update the reserve card (§26.2).
6. **Trade accounts:** for each pact partner, compare balances (§13); sign; mark any triggered settlement.
7. **If an error is found:** write the *correcting line*, never erase; note the date, the cause and the initials of both the keeper and the auditor.
8. **Publish:** post the month's totals, the reserve figure and the sample result on the board (original Ch 3 §16).
9. **Copy:** copy the closed month to the second site within a week.
10. **Archive:** seal and sign; one person other than the keeper holds the key.

## 19. Measurements, inspection and tests

| Check | Method | Pass | Action on fail |
|---|---|---|---|
| Page total | Nines and elevens by two people | Both agree | Re-add in reverse order |
| Zero-sum | Sum of balances | Exactly zero | Find the error (step 7) |
| Sample | 60 lines by lot | Error rate under 2 % | Raise sample to 120; re-train |
| Reserve count | Three-person count | Within 1 % of the book (assumed convenience limit) | Inspect for loss, theft, spoilage |
| Copy store | Annually compare copy and master | Identical | Recopy; investigate |
| Scale | Original P4.7 three-load test | ±0.5 % staples | Adjust, retest |
| Seed loan record | Read both halves of the tally or both copies | Match | Panel (original §15.3) |

Record every result on the monthly audit form (§26.1). A run of ten clean months justifies a quarterly sample (as with scales in original P4.7); do not reduce the page-total and zero-sum checks.

## 20. Failure modes and troubleshooting

| Failure | Cause | Warning sign | Fix |
|---|---|---|---|
| Totals pass but a figure is wrong | Slip missed by both checks (§7.2: swap with one digit between) | Customer or neighbour disputes an amount | Second addition in reverse order; check against the other party's record |
| Stray zero not caught | Nines check only | Ledger totals ten times too big, but nines pass | Use elevens; read the total aloud against the items |
| Audit finds nothing for months, then a large error appears | Sample too small for a rare error (§8) | Zero-sum fails once | Add a size-threshold check; audit totals each page |
| Records destroyed | Copies in one building | Fire or flood | Second site (§9.3) |
| Reserve empty in a second bad year | Refill too slow (§10) | Reserve below 40 % | Raise refill; use pact; ration (Ch4A) |
| Borrower under-reports harvest | Cliff in a repayment clause (§11.1) | Reported yields cluster just below 5 | Adopt min-rule; weigh harvest in presence of a witness |
| Write-down runs longer than promised | Cap on original not current balance (§12) | Year 6 arrives with debt left | Restate the rule with the years it takes |
| Trade balance overshoots trigger | Checking only at caravans (§13) | Balance −160 at a −150 trigger | Lower the trigger by one season's drift |
| Wrong diagnosis of inflation | Four-good basket and the median (§14) | Council raises limits when a harvest was the cause | Use the 3-in-4 and spread rule; widen the basket |
| Keeper overwhelmed at market | Too many sales per hour (§16) | Queue; lines left unwritten | Record only large sales; add a second keeper |
| Disputes over tally sticks | Notch key not agreed | Parties disagree what a notch means | Carve the key on the stick; keep a key stick in the council store |

## 21. Corrections and additive notes (not edits to the original)

All are logged in `registers/CORRECTION-REGISTER.md` as proposals. Each is derived from arithmetic or internal consistency reproduced by `review/calc/A08_economy_calc.py` (DECISION-002 Tier 1: no outside fact needed); none changes the original text.

| ID | Original | Note |
|---|---|---|
| C-A08-7 | Vol08 Ch3 §11.10 failure clause | 15 % below 5 kg/kg, 120 kg otherwise has a cliff: yield 4.9 keeps 416.5 kg, yield 5.0 keeps 380 kg. Proposed min(120, 15 % of harvest) |
| C-A08-8 | Vol08 Ch3 P4.1.2 | "about five years" holds if the cap is fixed at 21 Days; if the cap is 5 % of current positives it is 5.3 years (6 rounds) and five years clears 95.0 of 100 |
| C-A08-9 | Vol08 Ch3 P3.4.2 | Median > 5 % rule flags a two-good shock in a four-good basket (median 30 %, 20 % in the original's wheat-and-firewood case); proposed 3-in-4 and spread rule |
| C-A08-10 | Vol08 Ch3 P3.8.1 | Casting out nines always misses a stray zero added at the end and every neighbour swap; elevens catches all neighbour swaps and 91 % of stray zeros; neither catches a swap with one digit between |
| C-A08-11 | Vol08 Ch3 §11.9 | Items sum to 742.5, not 742 (teacher 412.5); 12.4 Days per household unchanged. Rounding note only |

## 22. Risks, limits and what needs specialist review

- **All behavioural and incidence numbers are assumptions:** trades per household per week, 25 lines a page, loss per copy per decade, site loss, bad-year probability and independence, time per sale, 5 % write-down cap, 3-in-4 and 20-point rule. None has been measured or taken from a source.
- **The reserve model ignores shrinkage, price changes, partial shortfalls and weather correlation** (§10); real risk is higher.
- **Sample sizes are for random errors.** A dishonest keeper who falsifies a few large lines is found by totals and by the other party's records, not by sampling (§8.2).
- **No accountant, auditor, lawyer or economist has reviewed this chapter.** A community with real money, wages or taxes should seek one. The tally-stick history is the original's ([verify] there) and is not independently checked here.
- **Mental load and conflict.** Audits and write-downs expose people to shame and accusation. The council should discuss each result as a question about the *system*, not the person (original Ch 1 §9.3; Ch 2 mediation).
- **Nothing here replaces a lawful contract or advice** where the community is dealing with outside parties under existing law.

## 23. Maintenance and resource use

- **Keeper time:** about 2 hours per month for two people for the checks of §18 at 600 lines (page checks, sample, zero-sum, reserve card), more in the first year. *Estimate, not measured.*
- **Paper:** §9.1 table (about 188 sheets a year for 60 households at three trades a week), plus a second copy.
- **Training:** one afternoon to teach the two checks; refresh annually. Rotate keepers so more than two people can do the checks.
- **Annual review:** re-measure trades per household per week, error rate in the sample and spring price premium; replace each assumption in this chapter by the measured value.

## 24. Environmental limits

- **Damp and cold** destroy paper and blur pencil; store in dry boxes off the floor; cold-weather slates freeze. In the original's central-Alberta setting (cold winters, spring thaw), keep the copy box away from outside walls and the cellar.
- **Fire, flood and rodents** are the main loss routes; the second site should differ in exposure (upstairs v. outbuilding; different side of the river).
- **Grain reserve** limits are in original §11.8 and Ch 4: dry, ventilated, rodent-proof, never filled to the ceiling.
- **Tally sticks** shrink and may split on drying; cut and split from green wood and store dry in cloth.

## 25. Cross-references

- Original Vol 8 Ch 3 §3.7 (storage premium), §6 (ledger), §11 (inflation, granary, loans), §15 (trade), P3.4, P3.8, P4.1, P4.6–P4.8; Ch 4 §6–§8 (reserves, inventory), §10 (mutual aid); Ch 1 (lot-drawing, roles) and **Ch1A** (sortition, thresholds); **Ch2A** §14 (finder's share) for how to reward honest reporting of finds and **Ch2A** §§10–11 (work-day restitution, deadlines); **Ch4A** (person-days, ration fraction, burn-down).
- Arithmetic aids: A07 (mathematics and measurement): *to confirm by X3*.
- Paper, ink and bookbinding, and wood for tally sticks: **dependency — not yet supplied by an A volume; recorded for X3.**
- Mental-health and grief support for people exposed by an audit or a write-down: original Vol 3 Ch 6 (A03).

## 26. Forms (copy by hand on ruled paper)

**26.1 Monthly audit sheet**
```
MONTH: ______  KEEPER: ______  AUDITOR (by lot): ______
Lines this month (N): ____   Sample size (n): ____   Lines over agreed size checked: ____
Page totals (page: total / nines / elevens / second adder):
 ____ / ____ / ____ / ____ / ____
Sum of positive balances: ____   Sum of negative balances: ____   Zero-sum? Y / N
Errors found in sample: ____ of ____   Rate: ____ %   (over 2 %: raise sample next month)
Errors corrected by correcting line? Y / N     Copy to second site on: ________
Signed: Keeper ____  Auditor ____  Witness ____
```

**26.2 Reserve status card**
```
DATE: ______   GRAIN (kind): ______
Counted by: receiver ____ recorder ____ auditor ____
Quantity counted (kg): ____   Book quantity (kg): ____   Difference (kg, %): ____
Reserve as % of one year's need: ____   Refill bought this year (% of need): ____
Years since last draw: ____   Next harvest date: ____
Oldest grain (year): ____   Rotated out this autumn (kg): ____
Posted: buy price ____  sell price ____  (reset each year)
```

**26.3 Seed or food loan card (min-rule)**
```
LENDER: ____  BORROWER: ____  WITNESS: ____  DATE: ____
Quantity lent (kg): ____  Kind: ____  Fixed repayment (kg): ____
Share of actual harvest (%): ____ (planning 15)
Repayment = the SMALLER of fixed repayment and share x actual harvest.
Harvest weighed in presence of a witness on: ____  Harvest weight (kg): ____
Repayment due (kg): ____   Paid on: ____   Balance: ____
Seed, tools and home are never security for this loan.
Note surcharge limit: not above spring price premium observed this year (___ %).
```

**26.4 Pact balance card (one per partner)**
```
PARTNER: ____  UNIT: kg wheat-equivalent   LIMIT: ____   TRIGGER (75 % minus one season's drift): ____
Caravan date | We sold (kg) | We bought (kg) | Balance this season | Running balance | Signed both keepers
Zero-sum check with partner's card: ____ + ____ = 0 ?
```

**26.5 Price index card (four to eight goods)**
```
SEASON: ____  BASE SEASON: ____
Good | Base price | Price now | Change % | Up more than 5 %? (Y/N)
Goods up more than 5 %: ____ of ____    Spread (largest - smallest change): ____ points
Inflation if at least 3 in 4 goods up AND spread under 20 points; otherwise relative shock or no change.
Credit outstanding: ____ Days   Monthly trade: ____ Days   Ratio: ____
```

## 27. Illustrations

- **A08-F06** Bars of slips missed by casting out nines and elevens (§7.2) — `development/illustrations/A08/A08-F06-casting-out-checks-missed-slips.svg`.
- **A08-F07** Lines of the borrower's balance after repayment by yield under three rules, showing the cliff of the original clause (§11) — `A08-F07-seed-loan-borrower-kept.svg`.
- **A08-F08** Lines of the chance a public reserve fails in a run of years for three reserve sizes (§10) — `A08-F08-granary-reserve-failure-odds.svg`.

All three are black, white and dash patterns only, with fixed axes, and are generated by `review/calc/A08_make_economy_figures.py` from the same exact numbers; they were rendered in a browser and viewed, but not printed. A split tally stick and a ledger page layout are described in words (§5); a drawn plate is still to be made.

## 28. Sources and verification status

**Label: Draft. Calculation-checked by author only.** No outside source consulted; no accountant, auditor, economist or lawyer has reviewed this; no field test.

| Item | Status |
|---|---|
| §0 Re-run of original numbers (§11.8, §11.9, P4.6, P4.8) | Calculation-checked; all agree with the original within rounding (742.5 not 742) |
| §7 check-sum miss rates | Calculation-checked by exhaustive enumeration of all 5-digit amounts; mathematical facts, not assumptions |
| §8 audit sample sizes | Calculation-checked, exact hypergeometric formula and a brute-force check of a small case |
| §9.1 paper volume | Arithmetic exact; trades per week and 25 lines per page are **assumptions** |
| §9.2–9.3 copy survival | Arithmetic exact and brute-force checked for one site layout; loss probabilities are **assumptions** |
| §10 reserve failure | Exact dynamic programme, brute-force checked over 4,096 sequences for two settings; bad-year odds and independence are **assumptions**, shrinkage omitted |
| §11 seed-loan clause | Arithmetic exact; the min-rule is a **design proposal**, not tested in any community |
| §12 write-down timing | Arithmetic exact; cap level and trigger are original's starting points |
| §13 trade drift | Arithmetic exact; drift is an illustration |
| §14 inflation test | Table exact; the 3-in-4 and 20-point rule is a **proposal**, not tested on price data |
| §15 unequal arms | Formula exact; no physical scale was tested |
| §16 market time | Arithmetic exact; 3 minutes per sale is an **assumption** |
| Tally-stick method | Described from the original's description; not tested; history [verify] in the original |

*Run to reproduce:* `python3 review/calc/A08_economy_calc.py` (exit 0; output in `review/calc/A08_economy_calc.out.txt`) and `python3 review/calc/A08_make_economy_figures.py`.

**Remaining for Ch3 (not done in this increment):** price anchoring and the grain-money scheme beyond what is in the original; guild, co-operative and market-keeper templates; interest-free credit limits derived from the arithmetic here; trade with outsiders and caravans; recorded history verification (WIR, Wörgl, Exchequer tallies) against primary sources; independent re-run by a second person; specialist review.
