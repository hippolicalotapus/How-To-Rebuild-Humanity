# A08 Chapter 1A — The arithmetic of group decisions: meeting time, quorum, thresholds, proxies and drawing lots

Status: DRAFT. Extends Vol08 Ch1 sections 2.4, 3.2 to 3.8, 4.2 and 4.5 (original text preserved unchanged in the archive). Verification label: **Calculation-checked** for the arithmetic only (review/calc/A08_governance_calc.py, output saved in review/calc/A08_governance_calc.out.txt, exact integer and fraction arithmetic). The governance advice itself is **Draft**: it rests on the original manuscript and on common sense, not on a new source check, and no person experienced in running community or co-operative meetings has reviewed it. Not specialist-reviewed. Not publication-approved.

## 1. Purpose
Small groups that have lost their institutions usually fail at decisions long before they fail at skills. Meetings that run all night, votes whose threshold nobody can compute, a "quorum" that lets four people decide for forty, a proxy system that gives one person five votes, and a draw "by lot" that is quietly rigged are all arithmetic problems. This chapter gives the sums, look-up tables and paper procedures to settle them in advance, so that the argument at the table is about the proposal and not about how to count.

It does not replace Vol08 Ch1, which says which methods exist and when to use each. It supplies the numbers that make those methods run: how long a meeting must take, how many votes are needed, how many people must be present, how to limit proxies, and how likely a randomly drawn panel is to be captured by one faction.

## 2. Principles
1. **Decide the counting rule before the argument.** Write the threshold, the quorum and the base (all eligible members, or those present) in the founding agreement. A rule invented during a quarrel is read by each side to its own advantage.
2. **Always round up.** A threshold of "two-thirds" of 109 is 72.67 votes; 72 is not two-thirds. The threshold is the smallest whole number at or above the fraction. Rounding down quietly lowers the bar.
3. **The base matters more than the fraction.** Two-thirds of those present can pass with under half of all members (Section 8, Table 4). Name the base.
4. **Attention is the scarce resource.** A talking round costs time proportional to the number of speakers. The number of possible one-to-one relationships grows with the square of the group. A method that works for 12 fails at 60 for reasons of simple time, not bad faith.
5. **Chance is a fair tool only if the draw is open, repeatable and counted.** Drawing lots protects against campaigning and capture, but a panel of seven from a group with one large faction will sometimes be dominated by it. Know the odds (Section 10, Table 7) and design for them.

## 3. Prerequisites
Vol08 Ch1 sections 3.1 (menu of methods), 3.2 (tiers), 3.5 (voting practicalities), 7 (meetings and records) and Templates 2, 3 and 8. The ability to multiply, divide and round to a whole number. A way to write numbers down. Nothing else.

## 4. Materials
Paper and pencil (or chalk and a board), a list of eligible members, a bag or hat, beans, pebbles or marked bark tokens, a watch or a candle-and-notch clock (Section 5), a second person to check the count. If no list of eligible members exists, make one first (Vol08 Ch1 section 9.1).

## 5. Tools and how to make them
- **Threshold card.** Copy Table 2 onto a card the size of a playing card. Add rows for your own group size. Keep it with the founding agreement. If your group is larger than any row, compute with the formula in Section 7, Step 3.
- **Speaking-time keeper.** Any watch, or a marked candle (a candle burns at a nearly steady rate; mark a candle at each 3-minute length against a watch the first time you have one, and the marks stay usable after the watch stops), or a sand or water timer set to 2–3 minutes (a pierced pot of water drains in a few minutes; calibrate it by counting slowly to 150 and mark the water level). The timekeeper's accuracy matters less than that the same timer is used for everybody.
- **Lot tokens.** Make as many identical tokens as there are names (identical beans or pebbles, one per person, with each person's mark scratched or inked on the underside or drawn out of sight). Test that tokens feel the same: the draw is unfair if one token is warmer, larger or rattles. Use a cloth bag; shake before each draw.
- **Tally sheet.** Ruled paper with columns: token number, name, yes / no / abstain, with a final row for totals (Section 11, Form 1).
No manufactured part is required.

## 6. Substitutions
No watch: candle notches or water-pot timer (above), or count the speaker's breaths out loud; a count of 120 slow seconds is a reasonable 2 minutes. No beans or pebbles: scratched potsherds, knots on cords, or marked bark scraps. Illiterate members: pictographic marks beside each name on the tally sheet, and a reader beside every written text. No paper: a notched stick (one notch per vote) kept by each witness, compared at the end.

## 7. Procedure (standard conditions): setting up the counting rules
Do this once, at the first meeting after the first month, and re-check yearly.

**Step 1. Fix the list of eligible members** (age, residence, other tests as in Vol08 Ch1 section 9.1). Write the number N and the date. Update it at each meeting where someone joins, leaves, is born or dies, and write the new N.

**Step 2. Fix the base.** The agreement should say, for each tier: "the threshold is calculated from all eligible members" or "from those voting". For Tier 3 (changing the agreement, expulsion, land, war and peace, Vol08 Ch1 section 3.2) use *all eligible members*, or insist that the quorum be high enough (Step 4) that a small group cannot decide. The reason is explained in Table 4.

**Step 3. Compute thresholds.** For a fraction f = a/b of a base B (all eligible members, or the number voting, as chosen in Step 2):

> Threshold T = the smallest whole number that is at least f × B = ceiling(a × B / b).

Simple majority of B is floor(B/2) + 1 (more than half), not B/2. Worked examples:

- *Two-thirds of 109:* 2 × 109 / 3 = 72.67, so T = 73 (this is the example in Vol08 Ch1 section 3.5, and the script confirms 73, not 71).
- *Three-quarters of 30:* 0.75 × 30 = 22.5, so T = 23.
- *Majority of 30:* floor(30/2) + 1 = 16.
- *Two-thirds of 30:* 2 × 30 / 3 = 20 exactly, so T = 20 (no rounding needed).

**Step 4. Fix the quorum.** Vol08 suggests half of eligible members for Tier 2 and two-thirds for Tier 3. Compute with the same ceiling rule. A quorum is the number present *before* the vote opens; count heads at the start and write the number.

**Step 5. Fix the proxy rule.** Name who may carry a proxy, how many each (Vol08 suggests one or two), and how a proxy is given (written, dated, naming the carrier, and naming the instruction: "vote yes on item 3", not "vote as you think best"). A proxy counts toward the quorum only if the agreement says so (see Section 9).

**Step 6. Fix the tie rule and the draw rule.** Ties on a proposal: the existing rule stands. Ties between people: draw by lot (Section 10).

**Step 7. Write all of Steps 1 to 6 on one page,** have it read aloud, and record who agreed. This page is what Template 3 (Decision Record) points back to.

## 8. Look-up tables

### Table 1. One round of speaking, 2.5 minutes per person
| People n | Pairs of people n(n−1)/2 | Minutes for one round (2.5 n) | Hours for two rounds |
|---|---|---|---|
| 5 | 10 | 12.5 | 0.42 |
| 10 | 45 | 25 | 0.83 |
| 20 | 190 | 50 | 1.67 |
| 30 | 435 | 75 | 2.50 |
| 50 | 1,225 | 125 | 4.17 |
| 100 | 4,950 | 250 | 8.33 |
| 150 | 11,175 | 375 | 12.50 |
| 300 | 44,850 | 750 | 25.00 |

Reading it: Vol08 Ch1 section 2.4 suggests a 45–90 minute weekly meeting. A single full round (Vol08 Ch1 section 3.3, "each person speaks once") at 2.5 minutes each consumes the whole 90 minutes at n = 36 (90 / 2.5) and cannot be combined with a clarifying round and a second round above about n = 18 (two rounds = 5 n minutes = 90 at n = 18). This is the arithmetic behind the manuscript's remark that meetings above 30–50 people need a council. Figure A08-F03 shows the same numbers. Treat the 2.5 minute figure as a planning value; the group's actual average should be timed once and substituted.

### Table 2. Thresholds, rounded up (base = eligible members N)
| N | Majority (more than half) | 60% | Two-thirds | Three-quarters |
|---|---|---|---|---|
| 9 | 5 | 6 | 6 | 7 |
| 12 | 7 | 8 | 8 | 9 |
| 15 | 8 | 9 | 10 | 12 |
| 20 | 11 | 12 | 14 | 15 |
| 25 | 13 | 15 | 17 | 19 |
| 30 | 16 | 18 | 20 | 23 |
| 40 | 21 | 24 | 27 | 30 |
| 50 | 26 | 30 | 34 | 38 |
| 60 | 31 | 36 | 40 | 45 |
| 80 | 41 | 48 | 54 | 60 |
| 100 | 51 | 60 | 67 | 75 |
| 109 | 55 | 66 | 73 | 82 |
| 120 | 61 | 72 | 80 | 90 |
| 150 | 76 | 90 | 100 | 113 |

### Table 3. Quorum (smallest number present), rounded up
| N | Half | Two-thirds |
|---|---|---|
| 9 | 5 | 6 |
| 12 | 6 | 8 |
| 15 | 8 | 10 |
| 20 | 10 | 14 |
| 25 | 13 | 17 |
| 30 | 15 | 20 |
| 40 | 20 | 27 |
| 50 | 25 | 34 |
| 60 | 30 | 40 |
| 80 | 40 | 54 |
| 100 | 50 | 67 |
| 109 | 55 | 73 |
| 120 | 60 | 80 |
| 150 | 75 | 100 |
Note: "half" in this table is the quorum of *at least* half (ceiling of N/2), which differs from the "more than half" majority in Table 2 when N is even.

### Table 4. Why the base matters: a two-thirds vote of a bare quorum
| N | Quorum (two-thirds of N) | Yes votes for two-thirds of those present | Yes votes as a share of all N |
|---|---|---|---|
| 30 | 20 | 14 | 46.7% |
| 60 | 40 | 27 | 45.0% |
| 150 | 100 | 67 | 44.7% |
So a "two-thirds" rule whose base is "those present" and whose quorum is two-thirds can pass a foundational change with fewer than half of all members voting yes. That may be acceptable for routine tier 2 matters; for tier 3 it is not. Either calculate from all N, or raise the quorum.

### Table 5. How many "no" votes block a super-majority (base = all N)
| N | 2/3 needs | blocked by | 3/4 needs | blocked by |
|---|---|---|---|---|
| 20 | 14 | 7 (35%) | 15 | 6 (30%) |
| 30 | 20 | 11 (37%) | 23 | 8 (27%) |
| 50 | 34 | 17 (34%) | 38 | 13 (26%) |
Blocking number = N − T + 1. A 75% fallback (Vol08 Ch1 section 3.4) can therefore be blocked by about a quarter of members: a real minority, but not one stubborn person. That is the point of a fallback: it has a number attached.

### Table 6. Weekly governance time as a share of working time
Model: everyone attends a daily check-in of 10 minutes six days a week and a weekly meeting of 90 minutes, and works a 50-hour week.
| People | Daily person-hours | Weekly person-hours | Total | Share of working hours |
|---|---|---|---|---|
| 20 | 20.0 | 30.0 | 50.0 | 5.0% |
| 30 | 30.0 | 45.0 | 75.0 | 5.0% |
| 50 | 50.0 | 75.0 | 125.0 | 5.0% |
The share is the same at any size because both meetings scale with n; it is 5.0% = (60 + 90) minutes ÷ (3,000 minutes). For 100 people with only group leads at daily check-in, a 60-minute weekly all-hands (100 person-h), a 7-person council meeting 3 hours weekly (21 person-h) and six committees of four meeting 2 hours (48 person-h): total 169 person-hours ≈ 3.4% of 5,000. The point: governance costs about one working day in twenty. If your meetings cost more than about 5–6% of working time, they need shortening before the harvest or winter work is hurt.

### Table 7. Chance a random panel is captured by one faction
Panel drawn without replacement from N willing adults; faction of K people; "captured" means the faction holds a majority of the panel (exact hypergeometric probability).
| N | Faction K (share) | Panel size | Seats for majority | Probability |
|---|---|---|---|---|
| 40 | 10 (25%) | 7 | 4 | 5.2% |
| 40 | 16 (40%) | 7 | 4 | 27.3% |
| 40 | 20 (50%) | 7 | 4 | 50.0% |
| 100 | 30 (30%) | 7 | 4 | 11.8% |
| 100 | 40 (40%) | 7 | 4 | 28.4% |
| 100 | 45 (45%) | 7 | 4 | 38.8% |
| 100 | 30 (30%) | 9 | 5 | 8.9% |
| 100 | 40 (40%) | 9 | 5 | 25.8% |
Reading it: a 25% minority controls a 7-person panel about one time in twenty; a 40% faction about one time in four. A panel drawn by lot is *representative on average*, not guaranteed. For a decision of high consequence, use a larger panel (9 is better than 7 at the same share) or stratify: draw a fixed number from each household or work group.

## 9. Proxies and absent members: worked example
Group of 60 eligible, 30 present. Thirty are absent (shift workers, herders, the sick).
- Limit of one proxy per carrier: at least 30 carriers are needed to cover all absentees; the largest bloc one person can cast is 2 votes (own plus one).
- Limit of two proxies per carrier: at least 15 carriers needed; the largest bloc is 3 votes.
The cap trades accessibility against concentration. At cap 2 a person who gathers two proxies has 3 votes, which is 10% of a 30-vote room. Choose the cap so that the biggest possible bloc is well under a blocking minority from Table 5. Do not let a proxy count toward quorum unless the agreement says so: otherwise a handful of people can hold the quorum with a pocketful of slips. Never accept an open proxy ("vote however you think best") for tier 3 or for votes about named people.

## 10. Drawing lots fairly: procedure and worked examples
**Use for:** breaking ties between people, filling council seats among willing candidates (Vol08 Ch1 section 4.2), choosing juries (Vol08 Ch2), and choosing replacements when too many people have stepped out for conflict of interest (Vol08 Ch1 section 3.7).

1. **List the pool** on the tally sheet in the order of the membership roll. Count it. Check the count with the second person.
2. **Remove the ineligible:** those with a declared conflict (3.7), those recalled, those who decline. Write each removal and the reason. Count the pool again.
3. **Make one token per person.** Mark each token (a scratched number matching the list). Put all tokens in the bag.
4. **Shake the bag, draw one token without looking, in public,** read the number aloud, and have a witness tick it on the list. Do not return it. Repeat until the panel is full.
5. **Reserve alternates** by continuing the draw (the next two names are alternates in order).
6. **Record** the list, the removals, the order of the draw and the witnesses.

**Worked example (conflicts).** A panel of 7 is needed from 30 members, but 5 are conflicted in the matter. The chance a naive draw from all 30 includes at least one of the five is 1 − C(25,7) / C(30,7) = 76.4% (C(n,k) is the number of ways to choose k from n). Better to remove the five first and draw from 25. If you draw first and redraw if a conflicted person appears, the expected number of draws is 1 / (1 − 0.764) ≈ 4.2. This is why Step 2 (remove first, then draw) saves time and bad feeling.

**Worked example (jury balance).** A 12-person jury drawn from 60 people in two kin groups of 30: the chance all 12 come from one named group is C(30,12) / C(60,12) ≈ 6.2 × 10⁻⁵ (about 1 in 16,000), and from either group twice that, about 1 in 8,000. A one-sided jury is thus almost never a result of chance. If it happens, suspect the draw, not the luck: repeat the draw with a different witness.

## 11. Forms (writable on paper)
**Form 1. Vote and tally sheet.** Item: ____. Date: ____. N eligible: ____. Present at the start: ____. Quorum required: ____. Met? yes / no. Threshold rule (fraction and base): ____. Threshold number T: ____ (computed by ____ and checked by ____). Votes: Yes ____ No ____ Abstain ____ Spoiled ____. Total tokens issued ____; total tokens returned ____ (must match). Passes? yes / no. Witness 1: ____ Witness 2: ____.
**Form 2. Draw by lot.** Purpose: ____. Pool size before removals: ____. Removals (name, reason): ____. Pool size after removals: ____. Tokens made: ____ (must equal pool size). Order of draw: 1 ____ 2 ____ 3 ____ ... Alternates: A1 ____ A2 ____. Witness 1: ____ Witness 2: ____.
**Form 3. Governance time check (quarterly).** Total minutes of daily check-ins last week: ____. Weekly meeting minutes: ____. Council and committee minutes (sum over people): ____. Total person-hours: ____. Working-hours total (people × hours each): ____. Share: ____ %. If over 6%, name one meeting to shorten or merge.

## 12. Four operating conditions

**Standard.** Written founding agreement with thresholds, quorum, proxy and draw rules; the threshold card; a keeper of time; tokens and a bag; a second person checks every count. Meetings fit the time in Table 1; if not, delegate (Vol08 Ch1 section 3.2, tier 1) or form a council.

**Resource-constrained.** No paper or tokens in quantity: use notched sticks and a chalked board for the tally, a scratch tally witnessed by two people, and stones from two piles (yes pile, no pile). Cut the speaking round to two minutes and use hand signals (Vol08 Ch1 section 3.3). Cut the agenda: put routine items in a consent block. Do not drop the threshold computation or the second counter, because those are what prevent disputes.

**Emergency.** Decisions in hours go to the designated incident lead (Vol08 Ch1 section 3.2, tier 4), with no vote. The lead writes down the decision, the time, and the reason. At the next meeting the group reviews it; the emergency powers end automatically (Template 9). Do not use an emergency to change thresholds, the roll or the agreement. If a vote is unavoidable, use a show of hands of those present and record that it was an emergency vote; it is reviewed with a full count as soon as practicable. Residual risk: a rushed count favours whoever is present; the correction is the full review.

**Last resort.** The group is too fragile, too small or too divided to run counts (for example, five people at an outpost after losses): decide by reading each person's view aloud in turn, make a note of dissent, keep to reversible decisions, and defer irreversible ones to the first time more people can be gathered. A decision by a bare quorum can be reversed; a draw cannot unmake an expulsion. Stop condition: when the group reaches a size where Table 1 shows rounds exceeding the meeting time, move to the standard arrangements as soon as it can.

## 13. Inspection and tests
- **Count test.** At the first use of a new threshold card, have two people work the sums independently from the formula in Step 3 for the current N; they must agree with each other and with Table 2.
- **Token test.** Draw all tokens from the bag in turn: the number drawn must equal the number made; any duplicate or missing token means redo the setup.
- **Timing test.** Time one full round at an ordinary meeting and enter the average minutes per speaker. If it exceeds 2.5, use the real figure in Table 1 (time = average × n).
- **Fairness test for the draw.** Run 10 practice draws of three names from ten tokens and tally how often each name appears: expect about 3 of 10 each; a large imbalance (one name over six times) is evidence that the tokens differ in feel. This test is a rough screen, not a statistic: with only ten draws chance alone gives wide variation, so repeat the test with a fresh bag before discarding the tokens.
- **Paper walkthrough.** At least once a year, run a mock vote on a trivial item (Vol08 Ch1 section 13.2 style) using Forms 1 and 2 only.

## 14. Failure modes and what to do
| Failure | Likely cause | Check | Fix |
|---|---|---|---|
| Disputed threshold after a vote | Fraction rounded down, or base unclear | Recompute with Step 3 | If the vote fell short on a correct count, the decision is not made; hold it again |
| A decision passes with fewer than half of members yes | Base was "those present", quorum low | Table 4 | Move the base to all members; raise tier 3 quorum |
| Meeting overruns every week | Round lengths exceed meeting time | Table 1, Form 3 | Delegate, form a council, use consent agenda, cut speaking time |
| A person holds many proxies | Cap not set or not enforced | Count slips at the start | Reduce cap; list carriers on Form 1 |
| Lots look rigged | Tokens differ; drawer not neutral | Token test; ask a different person to draw | Redo with new tokens and different witnesses |
| Panel dominated by one faction | Chance (Table 7) or pool imbalance | Count panel by group | Stratify, or enlarge the panel |
| Count and tokens do not match | Miscount, spoiled tokens, extra token | Form 1 counts issued vs returned | Recount in public; if unresolved, repeat the vote |

## 15. Troubleshooting questions
*Everyone agrees except one person; do we need a count?* If the agreement's rule is consent, no vote is needed, only the objection test (Vol08 Ch1 section 3.3). If the agreement uses a threshold, record the count anyway; it costs a minute.
*A baby is born or a newcomer arrives between meetings.* Write the new N at the top of the next Form 1. Tell the group the new thresholds if they change (look up the row).
*A member is in the middle of a recall.* The member is out of the draw pool for that matter (Section 10, Step 2).

## 16. Maintenance
Re-check N and thresholds at every meeting that changes the roll, and every year at the governance health check (Template 7). Recopy the threshold card annually onto fresh material. Keep the old cards: the dated card is evidence of the rule that applied at the time of a past decision. Replace worn tokens. Archive tally sheets with the minutes (Vol08 Ch1 section 7.4).

## 17. Resource use
Paper: one tally sheet per significant vote; reuse the reverse of a spoiled page. Time: about 5% of the working week at the model in Table 6. Tokens: a few dozen pebbles or beans, reusable.

## 18. Environmental limits
Water-timer: freezes and thaws; use a candle or a counted breath in cold weather. Paper tallies: keep dry; tallies for tier 3 matters should be copied twice and stored separately (Vol08 Ch1 section 7.4). Outdoor meetings in rain or cold: shorten rounds; very cold groups decide badly and quickly, so postpone irreversible items.

## 19. Risks
- **Arithmetic power.** The person who computes thresholds holds quiet power. Always have two independent calculators and publish the formula.
- **Overweighted procedure.** Too many forms can bury a small group. Use Form 1 only for tier 2 and 3 votes.
- **Lot used for the wrong tasks.** Lots pick fairly among willing and able people; they are the wrong tool for skills (Vol08 Ch1 section 3.1: poor for roles needing special skill).
- **False precision.** The tables are exact only for the stated rules. Real groups have disputes about who is "eligible". The arithmetic does not decide that.
- **Probabilities misread.** A 5% chance of capture is not "never": expect it about once in twenty draws.
No safety hazard (fire, poison, injury) arises from the procedures here.

## 20. Cross-references
Vol08 Ch1: sections 2.4 (rhythm), 3.2 (tiers), 3.3 (consent procedure), 3.4 (fallbacks), 3.5 (voting), 3.7 (conflicts of interest), 4.2 (council and sortition), 4.5 (succession), 7 (records), Templates 2, 3, 7, 8, 9. Vol08 Ch2 (justice, jury selection; supplement still to be written in A08). A08 Ch4A (counts of people and rations: the same ceiling-and-base discipline applies to the food ledger). A08 Ch5A (kinship records used to decide who is related to whom for conflict-of-interest lists). Figure A08-F03 (speaking-round time).

## 21. Sources and verification status
| Item | Level | Basis |
|---|---|---|
| Threshold, quorum, blocking-number, time-share and speaking-round tables | Calculation-checked | review/calc/A08_governance_calc.py (exact arithmetic; assertions for 73 of 109 and the Section 3.5 example); single author; no independent re-run |
| Hypergeometric probabilities (Table 7, Section 10 examples) | Calculation-checked | Same script, exact combinatorics via math.comb; formula is the standard hypergeometric distribution, not source-fetched this run |
| 2.5 minutes per speaker, 5% time share, 6% warning level | Draft | Planning values chosen by the author; no source |
| Governance advice (base, quorum, proxy cap, lot procedure) | Draft | Extends the original Vol08 Ch1; no new external source read this run |
| Water timer, candle clock, bag and token practice | Draft | Not tested physically |
| Specialist review | None | No facilitator, parliamentarian or co-operative-governance practitioner has read this chapter |
The original manuscript's historical examples and the Dunbar-number remark (Vol08 Ch1 sections 3.1 and 4.1) were not re-checked here; they stay as flagged in the original ("debated", "verify before relying on it").

Open items: independent re-run of the script by another person; paper walkthrough with a real group; check of the 2.5-minute and 5% planning values against a group's actual meeting times; review by someone with experience of consent-based or co-operative decision-making.
