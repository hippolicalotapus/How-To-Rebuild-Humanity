# A08 Chapter 1B — Roles, safeguards against capture, recall, emergency powers and federation votes: the working rules and their arithmetic

Status: DRAFT. Extends Vol08 Ch1 sections 4.5, 5 (roles, separation of duties, rotation), 6 (guardrails against tyranny), 8.1 to 8.3 (wards, federation, federal decisions), 12 (Templates 4, 8, 9, 11) and 13.3 (the recall example). The original text is preserved unchanged in the archive. Verification label: **Calculation-checked** for the arithmetic only (review/calc/A08_roles_safeguards_calc.py, output in review/calc/A08_roles_safeguards_calc.out.txt; exact integer and fraction arithmetic, brute-force and seeded Monte Carlo cross-checks, 0 failures). The governance advice is **Draft**: it rests on the original manuscript and on common sense; no outside source was consulted in this run, so it is not Source-supported; no person experienced in running a cooperative, council or federation has reviewed it. Not specialist-reviewed. Not tested with a real group. Not publication-approved. Every probability of dishonesty or absence, every number of hours, every attendance rate and every threshold marked "assumed" or "proposed" is a planning value that a real group should replace with its own record.

## 1. Purpose
Ch1A counted how groups decide: meeting time, quorum, thresholds, proxies, lots. This chapter counts how groups keep the people who carry out those decisions from taking them over. The original (Vol08 Ch1 sections 5 and 6) lists the right structures: written roles, two keys on the store, rotation, recall, sunset clauses on emergency powers, federation by equal votes. A list does not say whether a rule actually works at 30 people or at 150, or what it costs in evenings. This chapter answers seven practical questions with numbers a clerk can compute on paper:

1. How many adults does it take to fill the nine core roles with a holder and a backup each, without anyone holding two, and how many hours a week does that ask of each person? (Sections 7 and 10.)
2. How likely is it that the three powers over stores, force and records end up in one household, and how do you draw them to avoid it? (Section 10.)
3. How small a faction can force a recall, when a petition of 20% is combined with "two-thirds of votes cast" and attendance is poor? What floor stops a low-turnout removal? (Section 8.)
4. How likely is it that both keyholders of the store are dishonest, and how often will an honest pair be unable to open it? (Section 9.)
5. How long does emergency power last if each renewal must pass a vote, and what does a schedule of renewals cost in meetings? (Section 11.)
6. In a federation, does weighting delegates by population protect the large village, the small one, or neither? (Section 12.)
7. How long does a "return to us for instruction" take when the villages are 15, 50 or 100 km apart? (Section 12.)

It also supplies a one-page check a group can run each quarter on itself (Section 13) so that drift toward rule by a few is seen by number and not by rumour.

## 2. Principles
1. **A safeguard is a number as well as a sentence.** "There is a recall procedure" is not a safeguard until the signature count, the base of the vote, the floor and the cooldown are written down (Section 8). A rule with no numbers is read by whoever holds power in the way that suits them.
2. **Separate the powers by person and by household.** Original 6.3 says no one person may control the stores, the force and the record. In a small group, relatives act as one person; the rule needs a household clause (Section 10.3, Table 7).
3. **Two keys protect against one dishonest person, not against two, and they cost availability.** A two-key store is still captured whenever both holders are dishonest; it fails to open whenever either holder is away. Alternates fix the second problem and must be drawn, not chosen, to avoid fixing the first (Section 9).
4. **Rotation by lot spreads the burden and the skill, but it is slow.** A pool of 30 with six offices to fill each year takes five years to reach everyone once if no one is drawn twice, and about one person in nine is never drawn in ten years if draws repeat (Table 6).
5. **Emergency power must expire by default.** A rule that lapses unless renewed beats a rule that continues unless revoked. The cost is a meeting each week; the escalating schedule in Section 11 raises the bar for long emergencies without costing more hours.
6. **Weights are not power.** In a federation of three villages of 120, 90 and 60 people, population-weighted votes give each village exactly the same power as one vote each (Table 9). Always count power, not votes.
7. **Delegates carry instructions and instructions take days.** Distance sets how often a federation can safely say "return to your assembly" (Table 9). A mandate card that never needs the trip is better than a rule that forces it.
8. **Name every assumption.** Where the chapter assumes 28 hours of office work a week, 0.6 adults per person in the settlement, 10% dishonesty, or 80% attendance, the number is printed so the group can change it.

## 3. Prerequisites
Vol08 Ch1 sections 3.2 (tiers), 5 (roles), 6 (guardrails), 8 (federation) and Templates 4, 8, 9 and 11; Ch1A (rounding up, the base of a vote, drawing lots, quorum tables); Vol08 Ch2 (fairness process and the appeal route) for Section 8; Ch4A (stock counting) for the second key in Section 9. Arithmetic: multiplication, division, percentages, powers, one square root (Penrose weights, Section 12). Paper and pencil.

## 4. Materials
Paper and pencil or chalk and board; a ruled roll book of members with household marked (Vol08 Ch1 9.1); a bag of identical tokens; a watch or marked candle; two different keys or two different locks (Section 5); ballot slips; a petition sheet ruled in numbered lines; a seal or a cord and clay for a tamper mark. No manufactured part beyond these is needed.

## 5. Tools and how to make them
- **Two-lock box or two-key door.** The aim is a store that opens only when two people have each done something. Three ways, easiest first:
  1. *Two padlocks in series on a hasp* (a hasp with two staples, or a chain run through two locks): each keyholder holds one key. If padlocks are unavailable, make a **two-bar door**: a heavy beam across the door held by two wooden pegs that go through the beam into the frame; each peg is held in place by a pin that only one holder can remove (the pin is a hardwood dowel bound with a unique knot cord; the knot cord is renewed at each key change). This is a deterrent against casual action, not against a determined person with a tool; it works only as part of the record-and-count system of Section 9.
  2. *Clay and cord seal.* A cord run across the door and through a lump of clay pressed with each holder's own mark. A broken seal is visible. Check the marks at every opening. This detects entry; it does not prevent it.
  3. *Ledger as the second key.* The counter holds the ledger, not a key. The steward may open the store only with the counter present and each release entered before the door closes (Vol08 Ch1 5.2 and 5.3).
- **Lot bag.** As in Ch1A Section 10: identical tokens, one per eligible person, drawn in public from a cloth bag, marked underneath. Keep a second bag for households (one token per household) if you need to draw a household first, then a person from it.
- **Petition sheet.** Numbered lines (1 to N), each with a signature or a mark and the signer's household. The record keeper, not the officeholder, holds the sheet. Printing is not needed.
- **Office board.** A board or sheet ruled into the nine core offices; two columns, "holder" and "backup"; start date and end date for each; a final column "household". Post it where everyone sees it.
- **Hours log.** A page where each office holder writes the hours spent each week. Section 13 uses it.

## 6. Substitutions
No keys: the clay and cord seal plus a counter. No paper: marks on a wax or clay tablet, or knotted cords for counts (one knot per signature, a second cord kept by the record keeper as a check). No bag: a hat, a bowl covered by cloth, or coloured and plain pebbles in a pot with the draw made by someone whose hand cannot see. No trained facilitator: the outgoing facilitator chairs the next meeting (Vol08 Ch1 5.4) with a second person timekeeping. No second household available for a counter: borrow a counter from a neighbouring settlement (Section 12) or from the oldest households by lot.

## 7. Procedure (standard conditions): setting up the offices
**Step 1. List the offices and the hours.** Use the nine core roles of Vol08 Ch1 5.2. Planning hours per week for each, **assumed**: facilitator 2; clerk 3; steward of stores 4; counter or auditor 1; health lead 6; watch captain 4; mediator pool 2; envoy 1; teacher or keeper of knowledge 5. Total 28 hours a week of office work across the settlement. Replace these with your own after one month of the hours log (Section 13).

**Step 2. Count slots.** Each office needs a holder and a backup (original 5.1, item 5). Nine offices make **18 slots**. If no adult is to hold two slots, the group needs at least **18 adults**. If adults are about 60% of the settlement (assumed; children, the very old and the sick are the rest), that is a settlement of **30**. Below 30 people, some adults must hold two slots; Section 10 says how to make that safe.

**Step 3. Write a charter for each office** (Template 4). Four lines suffice: purpose, limits (what it may not do), term, reporting duty. Add the household column: no two of the three power offices (steward of stores, watch captain, clerk) may be held by members of one household. See Section 10.

**Step 4. Fill the offices.** For routine offices (facilitator, clerk, mediator pool, counter), draw by lot from willing adults who are not related to the current holder. For skilled offices (health lead, teacher, steward), ask for volunteers, then draw among those who meet the skill test; do not hand over political power merely because the person is skilled (original 5.4). Draw backups in the same way, after the holders.

**Step 5. Check the household rule.** After the draw, look at the three power offices (stores, watch, record). If two come from one household, redraw the later office. Table 7 gives the chance of a clean first draw; most settlements need at most two attempts.

**Step 6. Post the office board** and enter dates. Each holder reads the charter aloud at the next meeting, in the presence of the backup.

**Step 7. Review the board every quarter** (Section 13). Terms end on the written date unless the community votes otherwise by the tier stated in the agreement.

## 8. Recall: counting the petition, the vote, the floor and the cost

### 8.1 The rule in the original
Vol08 Ch1 6.3 proposes a petition of 20–25% of voting members, a vote within about two weeks, and removal by a majority or two-thirds. Template 8 gives the form. The worked example 13.3 uses 20% of about 150 voters (30 signatures) and two-thirds of votes cast (109 voters, threshold 73; the vote was 78 to 31). That example reproduces exactly: 20% of 150 is 30, two-thirds of 109 is 72.67, so 73; 78 meets 73. Nothing in the example needs correction.

### 8.2 Signatures needed
Round up (Ch1A principle 2). Table 1 gives the signatures for a petition share.

**Table 1. Signatures needed for a recall petition (rounded up).**

| Voting members | 15% | 20% | 25% |
|---|---|---|---|
| 20 | 3 | 4 | 5 |
| 30 | 5 | 6 | 8 |
| 60 | 9 | 12 | 15 |
| 100 | 15 | 20 | 25 |
| 150 | 23 | 30 | 38 |

Reading it: in a settlement of 30, a 20% petition is six signatures, which is two households. Decide in advance whether six people from two families should be enough to force a vote of the whole settlement. A common guard is "signatures from at least three households".

### 8.3 The problem: low attendance and the base of the vote
Ch1A (Table 4) showed that "two-thirds of those present" can pass with under half of all members. Recall is the vote where this matters most, because a faction that wants an officeholder gone can organise attendance, while the officeholder's supporters may not turn up. Let a faction make up share f of all voters and attend in full; let everyone else attend at rate a (a between 0 and 1). The faction wins a "two-thirds of votes cast" recall when its yes votes are at least twice the no votes, that is

  f ≥ 2a / (1 + 2a)  (two-thirds of votes cast)
  f ≥ a / (1 + a)  (simple majority of votes cast)

**Table 2. Smallest faction that can force a recall.**

| Others' attendance a | Faction needed, 2/3 of cast | Faction needed, simple majority |
|---|---|---|
| 1.00 | 66.7% | 50.0% |
| 0.75 | 60.0% | 42.9% |
| 0.50 | 50.0% | 33.3% |
| 0.25 | 33.3% | 20.0% |

Check by brute force at 60 voters: with everyone else attending, 40 yes votes are needed (66.7%); at half attendance, 30 (50%); at one-quarter attendance, 20 (33.3%). The brute-force count in the script agrees with the formula. Figure A08-F13 plots both curves.

Reading it: if only a quarter of the other members attend, a third of the voters can remove an officeholder under the two-thirds rule, and a fifth can under a simple majority. That is not tyranny by the faction; it is a rule that lets an organised minority remove anyone on a day when most people stay home. The remedy is not to raise the percentage of votes cast. The remedy is a **floor on yes votes counted against all eligible voters**.

### 8.4 Proposed floor
**Proposed:** a recall passes only if (a) yes votes reach the threshold of votes cast written in the agreement **and** (b) yes votes are at least 40% of all eligible voting members. The 40% is a proposed planning value; the group chooses its own. Floors for 40%: 12 yes at 30 members, 24 at 60, 60 at 150. Worked example, 150 members: if 109 vote, two-thirds of cast is 73 and the floor 60 is passed, so 73 governs. If only 70 vote, two-thirds of cast is 47 but the floor is 60, so 60 governs; a vote of 47 to 23 fails and the question is held over to a meeting with higher attendance.

Because a floor can protect an officeholder who is actually abusing power, add the safety valve: **if a failed recall reached at least the signature level of Table 1 in yes votes, a second vote is held after 14 days with notice to every household by name, and the floor drops to 33%.** This is a proposal, untested; groups may choose another valve, provided it is written down.

### 8.5 Cost and cooldown
A recall takes time from every member present. **Assumed** costs: a 45-minute hearing and one minute per person to cast and count a ballot. Person-hours for one recall: 18.4 for 30 members with 24 present; 34.5 for 60 members with 45 present; 83.6 for 150 members with 109 present (10.4 person-days of 8 hours). A settlement that allows recall votes without limit will spend its meeting time on them. **Proposed cooldown:** at most one recall vote per office in any 6 months, unless the petition is signed by at least 40% of voting members. At 150 members, two recall votes a year is about 167 person-hours.

### 8.6 Procedure for a recall (standard condition)
1. The petitioner writes the reason on the sheet: specific, factual, referring to the agreement or a record (Template 8 and the first step in 13.3).
2. Signatures are collected on the numbered sheet, with household marked. The record keeper, not the officeholder, holds the sheet and counts.
3. The record keeper checks signatures against the roll book and announces the count at the next meeting or within three days.
4. The officeholder steps aside from the contested duties during the hearing; the backup acts (original 13.3, step 4). The accusation, the reply and the facts are written down before the vote.
5. A facilitator who is not on the council and not related to either side runs the meeting.
6. **The threshold and the floor are written on the board before any ballot is cast.** The counters are drawn by lot from members not related to the officeholder or to the first three petitioners.
7. The vote is by secret ballot. Two counters count; a third checks (Ch1A tally sheet).
8. The result is announced and entered in the record the same day. A removed officeholder remains a member with full rights (original 13.3, step 5) and has the same appeal route as any member (Vol08 Ch2).
9. The community decides the replacement by lot among willing members under the rule of Section 7, Step 4.

## 9. The two-key store: capture, availability and alternates

### 9.1 What two keys protect against
Original 5.3: no one person may take, record and verify at once. A store with two keyholders, or one keyholder and a counter, defeats a single dishonest person. It does not defeat two. The arithmetic is below. Everything in this section assumes that dishonesty is independent between persons, which is a best case: relatives, friends and debtors are not independent.

### 9.2 Chance that a pair is corrupt
If each holder is dishonest with probability q, independently, one pair is corrupt with probability q². Over m pairings (monthly rotation gives 12 a year), the chance that at least one pair is corrupt is 1 − (1 − q²)^m.

**Table 3. Chance that at least one keyholder pair is dishonest.**

| q | q² | 12 pairings | 36 pairings | 60 pairings |
|---|---|---|---|---|
| 0.02 | 0.0004 | 0.5% | 1.4% | 2.4% |
| 0.05 | 0.0025 | 3.0% | 8.6% | 13.9% |
| 0.10 | 0.0100 | 11.4% | 30.4% | 45.3% |
| 0.20 | 0.0400 | 38.7% | 77.0% | 91.4% |

Compare a single keyholder who serves 12 terms: 46% corrupt at some point at q = 0.05 and 72% at q = 0.10. The second key cuts the risk by a factor of 15 at q = 0.05 over a year (46.0% to 3.0%). It does not remove it. A simulation (seed 8, 200,000 runs) agrees with the exact figures to within 0.1 percentage points (11.39% against 11.36% at q = 0.10; 38.68% against 38.73% at q = 0.20).

### 9.3 A pool with known bad members
If the pool of eligible keyholders has P members and c are corrupt, the chance that a randomly drawn pair is wholly corrupt is C(c,2) / C(P,2). With P = 12 and c = 3 that is 3 in 66, 4.5%; with P = 6 and c = 3 it is 20%. **Larger pools dilute capture** (P = 20 with c = 3 gives 1.6%). If you cannot know who is corrupt, draw the pair from the whole eligible adult body and change it every month.

### 9.4 Availability: the price of two keys
If each key must be present at an opening and each holder is absent with probability u, the store opens on time with probability (1 − u)². With an alternate for each key (primary or alternate present), the figure is (1 − u²)². At two openings a week:

**Table 4. Store opens on time with two keys, two openings a week.**

| u | open on time, no alternates | open on time, with alternates | missed openings per year, no alternates | with alternates |
|---|---|---|---|---|
| 0.05 | 90.3% | 99.5% | 10.1 | 0.5 |
| 0.10 | 81.0% | 98.0% | 19.8 | 2.1 |
| 0.20 | 64.0% | 92.2% | 37.4 | 8.2 |

Reading it: with ten percent absence, a store with two keys and no alternates fails to open on time about once a fortnight. People will then be tempted to hand over a key permanently, and the safeguard dies of convenience. **Provide an alternate for each key**, drawn in the same way as the primary, and enter any use of an alternate in the ledger.

### 9.5 Procedure (standard condition)
1. Each month, draw the two key positions and two alternates from the willing adult pool by lot. No two holders from one household; no holder related to the clerk.
2. Enter the names, the key marks and the date in the ledger. The counter signs.
3. At every opening, enter the date, time, the two names, the release (item, quantity), and the signatures or marks of both.
4. Once a month, a rotating third party counts the stock and reads the result at the general meeting (original 5.3).
5. Any opening by an alternate is read out at the next meeting.

### 9.6 Failure and emergency conditions
- **Resource-constrained:** one lock and one counter, with the counter holding the ledger. The store opens only with the counter present; the counter's absence means a delayed opening, not a free key.
- **Emergency:** if a person is dying of hunger or the store is on fire, anyone may open it. The opener enters the break in the ledger within one day and reports to the next meeting (the written, time-limited exception of original 5.3).
- **Last resort:** if both keyholders are dead or missing, draw two new holders by lot at once, and have the counter and a third person count the store together before the first release. Do not leave the store with one key.

## 10. Rotation by lot, role load, and keeping the three powers in separate households

### 10.1 Role load
The nine core offices carry 28 hours a week (assumed, Section 7). Spread over adults (assumed 60% of the settlement):

**Table 5. Office load by settlement size.**

| Settlement n | Adults | Slots per adult (18 slots) | Office hours per adult per week | Share of a 48-hour working week |
|---|---|---|---|---|
| 10 | 6 | 3.00 | 4.67 | 9.7% |
| 15 | 9 | 2.00 | 3.11 | 6.5% |
| 20 | 12 | 1.50 | 2.33 | 4.9% |
| 30 | 18 | 1.00 | 1.56 | 3.2% |
| 50 | 30 | 0.60 | 0.93 | 1.9% |
| 100 | 60 | 0.30 | 0.47 | 1.0% |
| 150 | 90 | 0.20 | 0.31 | 0.65% |

Reading it: under 30 people, each adult holds more than one slot. A group of 10 asks nearly 10% of its working time for the offices alone, on top of the roughly 5% meeting share of Ch1A (Table 6 there). Merge the offices (one person as clerk and counter is not acceptable; clerk with facilitator is) and say so openly. Above 50 people the offices are light for any one person; the danger shifts from overload to the same few names filling them.

### 10.2 Rotation by lot: how long it takes to reach everyone
Suppose k offices are filled each year from n eligible adults and every adult remains eligible each year (draws repeat). The chance that a given person has never been drawn after ten years is (1 − k/n)^10.

**Table 6. Rotation by lot.**

| Eligible n | Drawn per year k | Never drawn in 10 years | Years to reach everyone once if no one is drawn twice (n/k, rounded up) |
|---|---|---|---|
| 18 | 3 | 16.2% | 6 |
| 18 | 6 | 1.7% | 3 |
| 30 | 6 | 10.7% | 5 |
| 60 | 6 | 34.9% | 10 |
| 120 | 9 | 45.9% | 14 |

Reading it: if every person should serve at least once in a working life, run a **no-repeat cycle**: put all eligible names in the bag, draw until the bag is empty, then refill. Pure repeated lots leave a third of a 60-person settlement without office after ten years. Skilled offices cannot follow the cycle, but their backups can: always draw a backup from the skill-holders' apprentices (original 5.4).

### 10.3 The three powers and the household
Original 6.3: no single person may control the stores, the force and the record. Relatives often decide together. If N adults live in households of equal size h and three people are drawn at random and distinct, the chance that all three are in different households is

  P = (N − h)(N − 2h) / ((N − 1)(N − 2))

**Table 7. Chance that three drawn offices fall in three different households.**

| Adults N | Household size h | All three different | Two or more share a household | Expected draws until clean |
|---|---|---|---|---|
| 18 | 3 | 66.2% | 33.8% | 1.51 |
| 30 | 3 | 79.8% | 20.2% | 1.25 |
| 30 | 5 | 61.6% | 38.4% | 1.62 |
| 60 | 5 | 80.4% | 19.6% | 1.24 |
| 150 | 5 | 92.1% | 7.9% | 1.09 |
| 150 | 10 | 82.5% | 17.5% | 1.21 |

The formula was checked by counting every three-person set exactly for 12 people in households of 3, 15 in households of 5 and 20 in households of 4: all three counts equal the formula. Unequal household sizes give different numbers; for those, count with the roll book.

Reading it: in a small settlement of 30 adults in households of 5, nearly two draws in five put two of the three powers in one household. Redraw the later office until the three differ (it takes 1.6 draws on average). Never choose the person to fix the problem; choose a different token.

### 10.4 Watching who proposes
A cheap sign of capture is that the same few people propose almost everything. If decisions were proposed equally by all members, the share of 20 decisions proposed by the top two proposers would, on average, be 36% in a group of 12 (95% of groups below 45%), 25% in a group of 30 (below 35%), and 20% in a group of 60 (below 25%) (simulation, seed 8, 20,000 runs). The Section 13 check uses these as warning lines: a top-two share above 50% of 20 decisions in a group of 30 or more should happen about once in ten thousand by chance (0.01% in the simulation), so it is a signal to ask who is deciding in practice. In a group of 12 the same share happens by chance 3% of the time and means little.

## 11. Emergency powers with an automatic end

### 11.1 The rule in the original
Template 9 sets an automatic end of not more than 7 days unless noted, two reviewers who are not the declarer, a list of powers taken and a list always excluded. Original 6.1 notes the Roman limit of six months. The arithmetic below tests whether the weekly rule works over a long emergency.

### 11.2 Number of renewal votes
For an emergency of D days renewed weekly, the renewal votes number ceil(D/7) − 1: 0 for 7 days, 1 for 14, 4 for 30, 8 for 60, **12 for 90**, and **25 for 182 days (the Roman six months)**.

### 11.3 How long power lasts if each renewal must pass
If each weekly renewal passes with probability p (independent votes, a simplification), power is still in force after r renewals with probability p^r and its mean life is 7/(1 − p) days.

**Table 8. Chance emergency power survives weekly renewal votes.**

| p per vote | after 4 renewals | after 12 renewals (90 d) | mean days |
|---|---|---|---|
| 0.5 | 6.3% | 0.02% | 14 |
| 0.6 | 13.0% | 0.22% | 17.5 |
| 0.7 | 24.0% | 1.4% | 23.3 |
| 0.8 | 41.0% | 6.9% | 35 |
| 0.9 | 65.6% | 28.2% | 70 |

Figure A08-F15 plots the curves. The lesson is two-edged. Where the community is split, repeated votes end the power quickly, as intended. Where a clear majority (nine in ten at each vote) supports the declarer, the power survives 90 days more than a quarter of the time, and still has a 7% chance at six months (0.9^25). Weekly votes protect against a power that slowly loses support. They do not protect against a power that keeps its support by manufacturing fear, which is why the exclusions in Template 9 (no banishment, no punishing critics, no taking stores) matter more than the vote.

### 11.4 What the weekly vote costs
**Assumed:** a renewal meeting lasts 30 minutes and 80% of members attend. Twelve weekly renewals in a 90-day emergency cost 12 × 0.5 h × attendees: 144 person-hours at 30 members, 288 at 60 and 720 at 150. That is real labour taken from the work the emergency needs.

### 11.5 Proposed escalating schedule
**Proposed (untested):** the first declaration lasts 7 days. The first two renewals are by simple majority of those present and last 7 days each (to day 21). Every renewal after that needs the tier-3 threshold counted on **all eligible members** (two-thirds of all: 20 yes at 30, 40 at 60, 100 at 150, which is 83% of those present at 80% attendance) and lasts at most 14 days. No more than 60 days of emergency power in any 180 without a general meeting that reviews the powers taken and the use of force. Over 90 days this schedule has periods of 7, 7, 7, 14, 14, 14, 14, 14 days (91 days) and **7 renewal votes instead of 12**. The meeting hours turn out the same as for weekly renewals (144, 288 and 720 person-hours), because the five tier-3 reviews are assumed to take 60 minutes each: the schedule does not save time. What it changes is the bar. A power that holds only a bare majority loses its right to continue on day 21, and the decision to go beyond three weeks needs two-thirds of the whole community.

### 11.6 Emergency, last resort and stop conditions
- Powers taken are listed; nothing else is allowed (Template 9). Powers always excluded: banishment, taking stores for oneself, changing the agreement, punishing critics.
- The declarer is not one of the two reviewers.
- Any person may report an abuse to the dissent contact (original 6.3) who brings it to the review.
- **Last resort:** if the community cannot meet (flood, disease, siege), the declared power lapses at its written end date anyway and the reviewers call the meeting as soon as it is safe. If the declarer holds the stores, the counter and one other member jointly hold the second key throughout.
- **Stop condition:** the declarer's authority ends at the written time even if no one has noticed. Posting the end time on the office board and at the store door is part of the declaration.

## 12. Federation: voting power, contributions, and the time cost of a mandate

### 12.1 Weighted votes: a count of power
Original 8.3 offers equal delegates per settlement or numbers weighted by population with a floor, and notes that equal votes may overweight the small and weighting may let the large dominate. The usual measure of power is how often a delegate's vote is **decisive**: the number of winning coalitions in which removing that delegate makes the coalition lose. Normalised, this is the **Banzhaf power index** (named for a lawyer who used it in the 1960s; the definition here is from general knowledge, not checked against a source). The script counts it by listing every coalition.

**Three villages of 120, 90 and 60 people.** Equal votes (two delegates each): each village has one-third of the power. Population-weighted votes (120, 90, 60; quota 136 of 270): each village has **exactly one-third of the power** as well. Any two villages can pass anything and no village can pass anything alone, so the weights make no difference at all. The original example 13.5 (equal votes on policy, contributions scaled to use) is therefore not merely a compromise; for three villages it is the only meaningful choice.

**Five villages of 400, 100, 50, 50 and 50 people (650 in all).**

**Table 9. Voting power of the 400-person village in a five-village federation.**

| Rule | Large village's share of power | Each small village | Notes |
|---|---|---|---|
| Equal votes (1 each, quota 3 of 5) | 20.0% | 20.0% | The large village (61.5% of people) has a fifth of the power; three small villages can outvote it. |
| Population weights (quota 326 of 650) | **100%** | **0%** | The large village alone has a majority (400 of 650): it is a dictator and the four others have no power. |
| Square-root weights (about 20, 10, 7, 7, 7; quota 257 of 513) | 63.6% | 9.1% | The square-root rule is a known compromise (credited to Penrose; from general knowledge, not source-checked), but at this size ratio it still hands the large village most decisions. |
| 3, 1, 1, 1, 1 (quota 5 of 7) | 47.8% | 13.0% | The large village needs at least two partners; it cannot decide alone. |

Reading it: population weights are only safe when no village has more than half the weight. Figure A08-F14 shows the large village's power under the four rules. **Proposed:** weight votes only within a rule that forbids any one settlement from carrying a decision alone (a "big village needs a partner" quota); when one village has a majority of people, choose equal votes and scale the burdens by use. These are arithmetic results for the stated sizes; real federations have more members and unequal interests, and the same count must be run for the real pact.

### 12.2 Contributions scaled to use
The reserve in example 13.5 is 5% of each harvest and labour for the mill is scaled to grain milled. With **assumed** harvests of 120, 90 and 60 tonnes: the reserve is 6.00, 4.50 and 3.00 tonnes (13.50 tonnes in all) and, at an **assumed** 0.5 labour-day per tonne milled, mill labour is 60, 45 and 30 labour-days (135 in all: 44.4%, 33.3% and 22.2%). A village that grows half as much grain pays half as much; each village has an equal voice. Check the sums each autumn: contributions must add to the stated total.

### 12.3 Delegates carry instructions: the time a "return to us" costs
Template 11 lists matters the delegate may not agree to without returning. Return takes time. At **assumed** 4 km/h and 6 walking hours a day (24 km a day), a one-way trip over d km takes ceil(d/24) days. If the delegate must go home, the assembly must meet (1 day), and the delegate must go back, the loop takes 2·ceil(d/24) + 1 days.

**Table 10. Days for a delegate's 'return to us' loop.**

| Distance (km) | One way (days) | "Return to us" loop (days) |
|---|---|---|
| 5 | 1 | 3 |
| 15 | 1 | 3 |
| 30 | 2 | 5 |
| 50 | 3 | 7 |
| 100 | 5 | 11 |

These are travel days only; the delegate may also have to wait for the next federal sitting. Reading it: for villages 50 km apart a "return to us" costs a week; for 100 km, nearly a fortnight. Federations over 30 km should (a) hold sittings at fixed dates, (b) put the likely questions on the mandate card in advance with a stated range ("may agree between ___ and ___"), and (c) give a standing instruction for the matters that cannot wait ("mill repairs under a set cost bind the village without its vote", example 13.5).

### 12.4 Federal meeting size
With two delegates per village and the Ch1A figure of 2.5 minutes a speaker, one round at the council table takes 15 minutes for 3 villages (6 delegates), 25 for 5, 40 for 8 and 60 for 12. The number of links among villages is k(k − 1)/2: 3, 10, 28 and 66 for those four sizes. Beyond about eight villages, the federation needs sub-groups (a mill committee, a granary committee) in the manner of original 4.3, with their reports read to the council.

### 12.5 Procedure for a federal vote (standard condition)
1. Each assembly issues its mandate card before the sitting (Template 11); a copy goes to the federal clerk and one stays with the record keeper.
2. The clerk reads the pact's voting rule and the quota on the board before any item.
3. Each delegate states the instruction, not their own view.
4. The count is announced as votes and as power, if weights are used.
5. Any item beyond a mandate is marked "returned" and the clerk records the return date (Table 10).
6. The federal chair rotates each sitting (original 8.3).
7. Open records: each settlement may inspect the accounts and the reserve count (original 8.3). The reserve is counted each autumn by a counter from a different village each year.

## 13. A quarterly self-check against drift toward rule by a few

Run these seven counts each quarter and write them on the Governance Health Check (original Template 7 and Form 1 below). Warning lines are proposals, not facts; each is paired with the section that supports it.

| # | Measure | Warning line | Basis |
|---|---|---|---|
| 1 | Offices held past their written end date, in days | any, for more than 7 days | principle 5; original 5.1 |
| 2 | Offices held by one household among the three powers | any two in one household | Section 10.3, Table 7 |
| 3 | Share of last 20 decisions proposed by the top two proposers | above 35% in a group of 30; above 25% in a group of 60 (the 95th percentiles) | Section 10.4 |
| 4 | Requests to inspect a record that were refused or delayed beyond 3 days | any | original 6.3 |
| 5 | Openings of the store without both keys or the counter | any outside the written emergency exception | Section 9.5 |
| 6 | Emergency days used in the last 180 | over 60 | Section 11.5 |
| 7 | Hours per adult spent on offices, per week | over 2× the Table 5 figure for the settlement size | Section 10.1 |

Answering "yes" to any line is not proof of wrongdoing. It is a reason to put the item on the next agenda and to ask the dissent contact whether concerns have been raised.

## 14. The four operating conditions

| Condition | What you do | Residual risk | Stop condition |
|---|---|---|---|
| **Standard** | Full offices with holders and backups; two keys and a counter; lots for rotation; the recall rule of Section 8 with floor; weekly or escalating emergency renewal; mandate cards for delegates | Collusion between two holders at q² per pairing; slow rotation; low attendance at recall votes | Warning line breached in Section 13 |
| **Resource-constrained** (fewer than 30 people, paper short) | Combine offices as in Section 10.1 but never let one person be steward and counter, or watch captain and clerk; use a clay and cord seal and the ledger as the second key; keep records on one shared roll | One person may hold two offices; collusion between relatives is not independent | Any office held by relatives of another power-holder |
| **Emergency** (store on fire, outbreak, siege) | Template 9 with a stated end; anyone may open the store to save a life, and writes it down within a day; skip routine rotation | Emergency power renews itself; honest breaks of rules go unrecorded | Written end time; review by two people who are not the declarer |
| **Last resort** (no meeting possible, officers dead or absent, no ledger) | The senior surviving members draw new holders by lot for the stores and the record from the nearest willing adults; the powers lapse at the end date written on the posted declaration; the first count of stock is done by two people | Dispute over legitimacy afterwards; unknown stock | First general meeting at which an ordinary agreement can be read |

Consequences of inaction: offices drift into the hands of the same few people; a store has a single key and a single record; emergency power continues unreviewed; and a federation's large member quietly decides everything. None of these is announced. Each appears as a convenience and ends as a loss of trust that is hard to repair.

## 15. Forms (copy by hand)
**Form 1. Governance health check (quarterly).** Date: ____ Prepared by (not an officeholder): ____
1. Offices past end date: ____ (office, days). 2. Power offices in one household: Y/N ____. 3. Top two proposers' share of last 20 decisions: ____% (people: ____, ____). 4. Records refused or delayed: ____. 5. Store openings without both keys or counter: ____ (list). 6. Emergency days in last 180: ____. 7. Hours on offices per adult per week: ____ (your figure ____ ; Table 5 figure ____). Items raised at next meeting: ____.

**Form 2. Office board.** Office | Holder | Backup | Household | Start | End | Charter read aloud (date).

**Form 3. Store opening line (ledger).** Date | Time | Keyholder 1 (mark) | Keyholder 2 or counter (mark) | Item and quantity out | Purpose | Entered before door closed (Y/N).

**Form 4. Recall tally.** Office: ____ Threshold of votes cast: ____ Floor (40% of eligible = ____) Voting: ____ Yes: ____ No: ____ Passes (both tests): Y/N Counters (drawn): ____, ____, third check: ____.

**Form 5. Emergency renewal line.** Declared: ____ Ends: ____ Renewal no.: ____ Yes ____ No ____ Present ____ Of all eligible: ____ Tier met: ____ New end date: ____ Reviewers (two, not declarer): ____, ____.

**Form 6. Federal mandate return log.** Item ____ Beyond mandate: Y/N Delegate left: ____ Assembly met: ____ Back: ____ Days used: ____ (Table 10 figure ____).

## 16. Inspection and tests
- **Re-run the arithmetic.** Run review/calc/A08_roles_safeguards_calc.py (python3, standard library only). It prints 0 failures. To redo it by hand: Table 1 is ceil(share × n); the faction formula is checked by trying every faction size at 60 voters; Table 3 is q² and (1 − q²)^m by pocket calculator; Table 7 is checked by counting every three-person set for 12 people in households of 3.
- **Paper walkthrough (not yet done).** Gather 8–10 volunteers, hand out the office board, draw the offices by lot, run a mock recall with the floor, a mock store opening and a mock mandate return. Note every step that people did not understand and rewrite it. Record results in the verification register; no such walkthrough has been done for this draft.
- **Seal test.** Make a clay and cord seal, break it, and try to restore it so that the marks match; if you can, make the seal harder to copy (a mark in the clay that includes a feature of the holder's own ring or knife blade).
- **Lot test.** Draw 100 times from a bag of 10 tokens, replacing each time, and count each token. A token that appears more than 20 times, or fewer than 3 times, suggests the bag is not fair.

## 17. Failure modes
1. **One person holds all the keys "for convenience".** Detect by Form 3 (one signature repeated). Fix: redraw the keyholders.
2. **Recall by a low-turnout meeting.** Detect by Form 4 (voting well under half of eligible members). Fix: the floor of Section 8.4.
3. **Recall as harassment.** An officeholder faces vote after vote. Fix: the cooldown of Section 8.5.
4. **Floor protects an abuser.** A real abuse fails a recall because most members stayed home. Fix: the second vote with notice, Section 8.4. If the structure fails twice, use the appeal route in Vol08 Ch2 and consider an outside arbitrator (federation, Section 12).
5. **Alternates drawn by the officeholder.** The alternate becomes a nominee. Fix: draw alternates in public from the same bag.
6. **Emergency power by habit.** Renewal votes become a formality. Fix: the escalating bar of Section 11.5 and the reviewer rule.
7. **Weighted votes without a count.** The large village holds every decision. Fix: Banzhaf count, Section 12.1.
8. **Mandate card ignored.** The delegate commits beyond the card. Fix: the pact says any commitment beyond the card binds no one until the assembly ratifies it (original 8.3).
9. **A watch with no records.** Original 6.4: record every use of force and review it at the next general meeting.
10. **A role filled by the only person who can do it.** Skills concentrate power. Fix: apprentices, backups, written practice (Vol07 Ch6 for records).

## 18. Troubleshooting
| Question | Answer |
|---|---|
| Nobody wants an office. | Offices rotate by lot among willing adults; if the willing pool is under the slots needed (Section 7, Step 2), reduce offices or merge them, or share paid labour credit (Vol08 Ch1 5.5). |
| A draw produced two relatives for two power offices. | Redraw the later office; do not choose (Section 10.3). |
| The recall failed on the floor but the abuse is real. | The second vote after notice; if that fails, the appeal route and an outside arbitrator. |
| One key is lost. | Change the lock or the whole set of marks the same day; enter the loss in the ledger. |
| The alternate is the primary's relative. | Not allowed; redraw. |
| A delegate agreed beyond a card. | The agreement binds no one until ratified; note it in the return log and repeat the item (Form 6). |
| Is a weighted vote ever safe? | When no member has more than half the weight and a count (Section 12.1) shows the powers are close to the shares. |

## 19. Maintenance
Quarterly: Form 1. Monthly: draw keyholders and alternates (Section 9.5). Each term end: office board, read charters. Each year: review thresholds and the floor against turnout in real votes (record the numbers: members, present, voting); recompute Tables 1, 7 and 9 for the current size and household list; replace the assumed hours with the hours log. Each autumn: count the reserve by a counter from another village. Keep the originals; mark corrections as additions.

## 20. Resource use, environmental limits and risks
**Resource use.** Paper, pencil or chalk, tokens, a cloth bag, clay and cord. Hours: a recall costs 18 to 84 person-hours (Section 8.5); emergency renewals 144 to 720 person-hours over 90 days (Section 11.4); the offices 28 hours a week in total (Section 7). **Environmental limits.** Walking time and weather limit the federation: winter travel or flooding can double the days in Table 10. Paper stores damp and fire badly: keep the roll book and ledger in two places (Ch6A, copies and sites). **Risks.** The procedures here can be abused by those who write them, which is why the numbers are published, the counters are drawn, and the roll book is open. A group of fewer than ten cannot separate the powers and should say so and rely on the kin-neutral hearers of Ch2B Section 15 for any grievance. No weapons or force procedures are given.

## 21. Cross-references
Vol08 Ch1 sections 3 (decisions), 4.5 (succession), 5 and 6 (roles, guardrails), 7 (records), 8 (federation), 12 (templates), 13.3 and 13.5 (worked examples). Ch1A (thresholds, base of a vote, lots, speaking time). Ch2A (panels by lot, case clock). Ch2B (mediation, newcomers, hearers in small groups). Ch3A (ledger checks, reserves, the Day as a unit). Ch4A (stock counts). Ch6A (copies and sites). Vol07 Ch6 (records and teaching reading). Vol03 Ch6 (morale, for officeholders under strain). Vol01 Ch6 (first 90 days).

## 22. Sources and verification status
| Item | Status |
|---|---|
| Table 1 signatures, tables for faction share, floors, recall cost, key pair odds, availability, role load, rotation, household draw, emergency renewals, Banzhaf indices, mandate loop | **Calculation-checked** by author only: exact fractions and integers with brute-force checks (60-voter faction search; household formula by full counting for 12, 15 and 20 people; Banzhaf by full coalition counts) and two seeded Monte Carlo cross-checks (S2b agrees to 0.1 point; proposer shares are simulation only) |
| Worked recall example (Vol08 13.3): 30 signatures, threshold 73, vote 78 to 31 | Reproduced exactly; no correction |
| Concept of "iron law of oligarchy", Ostrom's design features, Roman six-month limit | Taken from the original manuscript; not re-checked against a primary source in this run |
| Banzhaf index, Penrose square-root rule | From general knowledge; definitions not checked against a source in this run; the counts themselves are exact for the stated weights |
| 40% floor, 33% second-vote floor, cooldown, escalating emergency schedule, 'big village needs a partner' quota, warning lines in Section 13 | **Draft** proposals; untested; not drawn from any source |
| 28 hours of offices, 60% adults, 45-minute hearing, 30-minute renewal meeting, 80% attendance, dishonesty q, absence u, walking speed | **Assumed** planning values; no source |
| Any advice on trust, tyranny, justice or federation | **Draft**; Not specialist-reviewed |

Open items: independent re-run by a second person; paper walkthrough with a real group; check of the 40% floor and escalating schedule by someone who has run a cooperative or council; replacement of assumed hours and rates by a group's own logs; source check of the oligarchy, Ostrom and Roman statements in the original; confirm cross-references to chapters in other volumes.
