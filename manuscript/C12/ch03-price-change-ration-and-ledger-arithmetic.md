# C12 Chapter 3: Price change, ration and ledger arithmetic

Volume C12. Status: DRAFT, folded into the manuscript from `development/C12/C12-ch1-20261204T050000Z-price-change-ration-and-ledger-arithmetic.md` (original kept unedited) by task T4 on 2026-12-05. Nothing was removed from the draft's text. The notes below were added; the draft's own verification labels (SOURCE-READ, SCRIPT-CHECKED, UNVERIFIED, ASSUMED) are unchanged.

**Safety page, read first.** The draft's own risk statement, repeated here:

- Nutritional adequacy, age weights, minimum rations and any decision on who goes short: dietitian or physician review. Weights here are assumed to demonstrate the method.
- Fairness and legality of rations, debts and enforcement (what happens on default): legal and community review; the chapter provides arithmetic only.
- Vulnerable people (infants, pregnant or nursing women, the ill): rations by proportion can fail them; seek clinical advice.
- Record keeping can be used as a tool of exclusion; the open public reading of balances and rules (6.5, 12) is a safeguard, not a guarantee.
- No weapon, enforcement or coercion method is described.

**Cross-references by volume and chapter.** A07 ch 2 (arithmetic) and ch 12 (records); A08 (Vol 8) ch 3 (economy, trade, barter, money; sections 2, 4, 6, 11 and 12 are the base); A01 ch 9 (food ledger); C07 ch 7 and C10 ch 3 (same 2,000 kcal and loss figures; this draft uses 2,100 kcal in Table 4, to be reconciled); C03; C13 ch 5.

**Time ordering.** First day: section 6 (method) and the paper log (section 18). First week: ration fractions (Table 4). First month: price indices and purchasing power (Tables 2 and 3).

**Calculation check.** `review/calc/C12_ledger_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly.

## Original draft header

Status: DRAFT 2026-12-04. Not reviewed by an economist, accountant, nutritionist or legal adviser. Not field tested. Print proof pending. Tags: [S] read in a source on the date in section 21; [A] assumed; [U] unverified.
Volume C12 of the C-series (economic and government collapse). Overlaps: C03 (grid loss; no electronic payments), C07 (food reserve arithmetic), C10 (ecological and agricultural collapse) and C13 (compound events). Original text this builds on: Vol08 Ch3 (Economy, Trade, Barter and Money), especially s2 (barter), s4 (commodity money), s6 (community ledger), s11 (hoarding and inflation) and s12 (worked ledger examples). This chapter does not replace those sections; it adds arithmetic checks they lack. It is about arithmetic and record keeping only. Governance, law and emergency powers are in Vol08 Ch1 and Ch2 and are not reworked here.

## 1. Purpose
To let a reader (a) measure how fast prices are rising from a short list of goods, with pencil and paper; (b) decide how long money received today can safely be held; (c) work out how many days a shared food store lasts and what fraction of a full ration it can pay for until the next harvest; (d) divide a shortfall by a stated, visible rule instead of by argument; and (e) keep a mutual-credit ledger whose balances provably sum to zero, so that fraud and error show up as arithmetic.

## 2. Principles
1. Money is a promise that others will accept it. When that promise fails, the number on the note stops mattering and what it buys matters. Measure what it buys (section 6.1).
2. Rates compound. A rise of d per day is not d times 30 per month. The conversion is (1+d)^30 - 1 (section 10.1).
3. Holding cash has a cost that grows faster than intuition expects. At 5% per day the money kept for a week buys 0.711 of what it bought on day 0 (Table 2).
4. A shared store is a stock with a daily draw. Days of supply = stock / daily need. The only decision is how to share the shortfall (section 10.3).
5. A written rule applied to everyone, with the arithmetic posted, is cheaper than disputes. The rule may be hard; it must be visible.
6. A ledger where every entry is a transfer between two named parties always sums to zero. If it does not, something was written wrongly or altered (section 10.5).
7. Nothing here is validated by use. The numbers are examples and many inputs are assumed (Table 1). The reader replaces them with local measurements.

## 3. Prerequisites
Arithmetic with percentages and powers (a table is given where a power is needed); a weighing method (A07 Ch1A, balance double weighing); a count of people by age band; the Vol08 Ch3 sections named above. Helpful: C07 Ch1 section 10.5 (food reserve).

## 4. Materials
- Paper notebook, ruled by hand (section 5.1), pencil. Graphite does not fade. Two copies of every ledger, kept in different buildings.
- A unit of account that exists physically: a weighed mass of dry grain, salt, or another good the community can store and measure (section 6.2).
- Tally sticks (section 5.2) or numbered tokens as an optional second record.
- A balance and masses (A07) or a marked container for volume measures.
- Dry, rodent-proof storage for the common store; see A01 and C07 s4.

## 5. Tools and how to make them
### 5.1 Ledger book
Rule columns by hand with a straightedge: date, payer, payee, item, quantity, amount in the unit of account, payer's initials, payee's initials, running balance for each party. Sew or tie the pages so none can be removed without a visible gap; number every page at the top before use. An ink-free book is acceptable if two copies are kept and compared weekly (section 13).
### 5.2 Split tally stick (second record)
Material: a straight-grained stick of dry hardwood or willow, about the length of a forearm [A]. Method: cut notches for the amount (a deep notch for 10 units, a shallow notch for 1 unit [A]; the community fixes its own scheme and posts it). Write the names of the parties and the date on the flat side. Split the stick lengthwise so that each party holds one half with the same notches. Test: at settlement the halves are laid together; notches and the grain must match. This is an old method [U, historical details not sourced here]; its value is that a forged half is hard to match. It is a second record only. Substitute if no suitable wood: a notched strip of folded paper torn along a wavy line, one half each.
### 5.3 Measure for the unit of account
A cup or scoop calibrated to a fixed mass of the chosen grain, using the A07 balance: weigh three scoops of the dry grain, average, and record the mass on the scoop. The scoop is a volume measure, so grain moisture and packing change the mass; weigh a scoop at each settlement as a check.

## 6. Method
### 6.1 Measure price change (the basket index)
1. Pick 4 to 8 goods the community buys and sells every week and can measure (grain, salt, lamp oil, firewood, a standard tool, a day of labour). Fix the quantity of each, once.
2. Once a week, on the same day, ask three sellers the price of each fixed quantity in whatever money is in use. Take the middle price.
3. Basket cost C = sum of (quantity x price). Weekly ratio r = C(this week) / C(last week). Daily rate d = r^(1/7) - 1. Table 3 gives common conversions.
4. Write C, r and d on the log (section 18). Do not change the basket quantities after week 0; if a good vanishes from the market, record that fact and drop it for all weeks from a stated date.

### 6.2 Choose a unit of account
A unit of account is the thing prices and debts are written in. When d is more than about 1.4% per day (10% per week) [A, decision threshold not sourced; chosen so that money held a week loses 9% of its value], write ledger entries and wages in the unit of account (for example "kg of dry grain") and settle in whatever money is accepted at the rate agreed that day. Properties wanted: can be stored for a year, can be divided and measured, is wanted by everyone (see Vol08 Ch3 s4.2 rules for commodity money). Grain is subject to the loss of C07 s10.5 (assumed 10%); the unit of account is a measure, not a store: an entry of "1 kg" is a claim, and the community must hold stock to match claims or must publish how many claims exceed stock.

### 6.3 Stock-take and days of supply
1. Weigh or measure every food item in the common store. Convert to grain-equivalent kg using a kcal per kg figure (assumed 3,400 kcal/kg in the example [A]; replace with the label or a reference for your food).
2. Count people by age band (section 10.4).
3. Days of supply = stock (kg) / daily need (kg). Daily need = people x kcal per person per day / kcal per kg.
4. State the date of the next possible harvest, H days away. Ration fraction f = days of supply / H, capped at 1.

### 6.4 Share a shortfall
When f < 1, shares are set by a published rule. The default offered here is proportional to a relative-need weight per age band (section 10.4). Whether to depart from proportional sharing (for example, to favour children, pregnant or nursing women, or heavy workers) is a community decision; the chapter shows the arithmetic and does not decide it. Rations below the survival requirement, and any decision about who goes short, need clinical or nutritional advice and a record of who agreed [U; not validated; see section 19].

### 6.5 Run a mutual-credit ledger
1. Each household signs on with balance 0. A credit limit L (a negative number) is agreed and posted. Suggested starting rule [A]: L = about one month of that household's typical purchases from others in the unit of account.
2. Every transfer is one line: payer, payee, amount, date, both initials. The payer's balance falls by the amount, the payee's rises by the same amount.
3. A transfer that would take the payer below L is refused or covered by a named guarantor with a written line.
4. Monthly, add all balances. The sum must be 0 (section 10.5). Read out balances at a public meeting; any person may check their own.

## 7. Table 1. Inputs used (all from section 6 unless marked)
| Input | Value used | Tag |
|---|---|---|
| Days per month for rate conversion | 30 | A (convention) |
| Energy need, planning average | 2,100 kcal/person/day | S (Sphere, 10-12% energy from protein, 17% from fat; "minimum estimates for planning", adjust to context) |
| Energy density of grain-equivalent | 3,400 kcal/kg | A (same as C07) |
| Relative-need weights by age band: 0-4 y 0.50; 5-14 y 0.85; 15-59 y 1.00; 60+ y 0.85 | as shown | A (not from a dietary standard; used only to demonstrate the method) |
| Community in example | 100 people: 12, 20, 55, 13 in the four bands | A (illustrative) |
| Stock in example | 12,000 kg grain-equivalent | A (illustrative) |
| Time to next harvest H | 300 days | A |
| Ledger credit limit | -60 units | A |
| Panic-buying inputs h, k | 0.1-0.5, 7-14 days | A |

## 8. Table 2. Purchasing power of 1 unit of cash held t days (script review/calc/C12_ledger_calc.py, section 2)
Value = 1/(1+d)^t.
| daily rise d | t = 1 | t = 3 | t = 7 | t = 14 |
|---|---|---|---|---|
| 1% | 0.990 | 0.971 | 0.933 | 0.870 |
| 5% | 0.952 | 0.864 | 0.711 | 0.505 |
| 19% | 0.840 | 0.593 | 0.296 | 0.088 |
| 41% | 0.709 | 0.357 | 0.090 | 0.008 |
Figure C12-F01 plots these curves (development/illustrations/C12/C12-F01-cash-value-vs-holding-time.svg).
A weekly wage at 5% per day, spent in seven equal parts on days 0 to 6, keeps 0.868 of its face value in goods on average; spending it all on day 0 keeps 1.000. The lesson is to be paid and to spend or convert as close together as possible, or to be paid in the unit of account.

## 9. Table 3. Rate conversions (30-day month; script section 1)
| Given | Daily | Monthly (30 d) | Doubling time |
|---|---|---|---|
| 50% per month | 1.361% | 50% | 51.3 days |
| 322% per month (Germany, average Aug 1922 to Nov 1923 [S]) | 4.92% | 322% | 14.4 days |
| 19% per day (Hungary 1946 [S] says "more than 19,000 percent per month, or 19 percent per day") | 19% | 18,368% | 3.98 days |
| 41% per day (Germany, Oct 1923 peak [S]) | 41% | 2,996,118% | 2.02 days |
Note on the sources' own numbers: 1.19^30 gives 18,368% per month, slightly under the "more than 19,000" quoted, so the daily figure is rounded in the source. The German 322% per month is an average over about 15 months; the 41% per day is a one-month peak; they are not conversions of each other. 50% per month is the figure economists "generally reserve" for the word hyperinflation [S]; it is a naming convention, not a point at which a community should act (section 6.2 gives the action rule).

## 10. Formulas with worked examples
### 10.1 Rate conversion
Daily d from monthly m (30 days): d = (1+m)^(1/30) - 1. Monthly from daily: m = (1+d)^30 - 1. Doubling time T = ln 2 / ln(1+d) days.
Worked: m = 50% -> d = 1.5^(1/30) - 1 = 1.361%; T = 30 x ln 2 / ln 1.5 = 30 x 0.6931 / 0.4055 = 51.3 days. For a pencil: T is about 70 / (d in percent) for small d (70/1.361 = 51.4).
### 10.2 Basket index (example)
Basket: grain 10 kg (2.00 to 2.60 per kg), salt 0.5 kg (8.0 to 10.0), lamp oil 2 L (5.0 to 7.5), firewood 1 load (20 to 25).
Week 0 cost = 20 + 4 + 10 + 20 = 54.00. Week 1 cost = 26 + 5 + 15 + 25 = 71.00. r = 71/54 = 1.3148, weekly 31.5%. d = 1.3148^(1/7) - 1 = 3.99% per day; 30-day equivalent 223%; doubling 17.7 days. By section 6.2 (threshold 1.4% per day) this community moves to a unit of account.
### 10.3 Days of supply and ration fraction
Need per day = N x e / c. Example: 100 x 2,100 / 3,400 = 61.76 kg/day. Stock 12,000 kg lasts 12,000 / 61.76 = 194.3 days. Harvest in 300 days: f = 194.3 / 300 = 0.648, an average of 0.648 x 2,100 = 1,360 kcal per person per day.
### 10.4 Proportional shares by need weight
Weights w_i, counts n_i. Sum S = sum(n_i x w_i) = 12 x 0.50 + 20 x 0.85 + 55 x 1.00 + 13 x 0.85 = 6 + 17 + 55 + 11.05 = 89.05. Available per day A = 12,000 / 300 = 40.00 kg. Ration per person in band i = A x w_i / S.
| Band | n | w | g per person per day | band total kg/day |
|---|---|---|---|---|
| 0-4 | 12 | 0.50 | 224.6 | 2.70 |
| 5-14 | 20 | 0.85 | 381.8 | 7.64 |
| 15-59 | 55 | 1.00 | 449.2 | 24.71 |
| 60+ | 13 | 0.85 | 381.8 | 4.96 |
The band totals add to 40.00 kg/day (checked by the script). Warning: an adult share of 449 g is 1,527 kcal at 3,400 kcal/kg, well under 2,100. The method says how to divide; it does not say the result is survivable or healthy. Other food, gathering, hunting, a smaller harvest gap or an earlier harvest change f; see section 12.
### 10.5 Ledger invariant and exposure
If every line subtracts x from one balance and adds x to another, the sum of all balances is 0 after every line. Worked: six households A-F, 12 transfers listed in the script, limit -60. Final balances A -2, B -15, C 53, D -11, E 15, F -40; sum = 0 (hand-summed and script-checked). Sum of credits (C and E) = 68 = sum of debts (A, B, D, F) = 68. That number is the most that creditors lose if every debtor defaulted. If the monthly sum is not 0, find the line that was written in only one balance, or altered, by comparing both ledger copies page by page.
### 10.6 Panic-buying multiplier
If a share h of customers each buys k extra days of normal use in a day, demand that day is (1 + h k) times normal. h = 0.3, k = 7 gives 3.1; a store holding 14 days of normal supply then lasts 14 / 3.1 = 4.5 days. The effect is a ratio, not a forecast; h and k are assumed. Defence: publish the stock count and a per-household limit (a "no more than X per household per week" rule) before shelves empty.

## 11. Table 4. Ration fraction f for a store of 100 people (Table values use e = 2,100, c = 3,400, script-checked formula in 10.3)
Days of supply = stock x 3,400 / (100 x 2,100) = stock / 61.76.
| Stock (kg) | Days of supply | f if harvest in 150 d | f if harvest in 300 d |
|---|---|---|---|
| 6,000 | 97.1 | 0.648 | 0.324 |
| 9,000 | 145.7 | 0.971 | 0.486 |
| 12,000 | 194.3 | 1.000 (capped; 1.295) | 0.648 |
| 18,000 | 291.4 | 1.000 (capped; 1.943) | 0.971 |
(Rows computed by hand from the 61.76 kg/day figure: 6,000/61.76 = 97.1; 6,000/61.76/150 = 0.648; 12,000/61.76/300 = 0.648. Only the 12,000 / 300 cell was also run in the script.)

## 12. Condition tiers
- Standard (money still mostly works, d under about 1.4% per day): keep the basket log, keep a store count monthly, keep prices in money, keep a paper ledger for community debts. Review all Vol08 Ch3 s6 rules.
- Resource-constrained (money unreliable, d above the threshold, trade by barter): prices and debts in the unit of account; weekly basket; posted per-household purchase limits; a second ledger copy.
- Emergency (f below 1 for the common store): publish stock, f and the sharing rule at an open meeting; ration by the rule; record dissent. Look for other food (C07, A02) and for neighbouring stores (Vol08 Ch3 s15 trade between communities) before cutting rations. Proportional sharing is a default, not a verdict.
- Last resort (f low enough that survival is in doubt): specialist nutrition and medical advice is needed; where none exists the community decides openly, records who decided and why, and protects the ability of the community to survive as a whole (PROJECT-MANDATE emergency doctrine). Nothing in this chapter validates a particular minimum ration. Stop condition: any decision that cannot be explained to those it harms in a public meeting should be reconsidered.

## 13. Inspection and tests
- Weekly: compare the two ledger copies line by line; initials present on every line.
- Monthly: sum of balances = 0; page numbers continuous; physical stock weighed against the stock book.
- Test of the basket: have two people collect prices separately in one week; if their r differs by more than a few percent, find out why (different sellers, different quantities).
- Test of the unit of account: weigh a scoop at three settlements; spread of more than 5% [A] means re-calibrate.
- Paper-only walkthrough: another reader reproduces Table 3 and section 10.2 with a pencil from this text alone (pending).

## 14. Failure modes
- Basket quantities changed to suit a seller or a story: index meaningless. Fix quantities at week 0.
- Claims in the unit of account exceed grain actually held. Recorded entries are promises; publish both numbers.
- One person writes the ledger, holds the store and sets rations. See Vol08 Ch1 s5.3 on separating duties.
- Credit limit too generous: exposure (10.5) can exceed what creditors can lose.
- Ration posted in grams but measured in volume with a drifting scoop.
- Rates quoted from different periods compared as if equal (Table 3 note).

## 15. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Monthly sum is not zero | line written in one balance only; arithmetic slip; page torn | compare copies page by page; re-add each page |
| Index jumps one week then falls | one scarce good dominates | check which item; report the index with and without it |
| People refuse the money but accept grain | d above threshold | move to unit of account (6.2) |
| Store weight less than book | spoilage, loss, theft or scale error | re-weigh with a second balance; check pests; record loss rate, replace the C07 10% assumption |
| Ration disputes | rule not posted or not understood | work 10.4 at a public meeting with the posted numbers |

## 16. Maintenance
Keep the ledger and store book in dry boxes; recopy a book before it becomes illegible, with both copies compared and signed; keep the oldest copy as an archive (zero information loss doctrine). Re-weigh the scoop and balance monthly. Review the credit limit when the number of households changes.

## 17. Resource use and environmental limits
Paper and pencil are the only material consumed; a book of 100 pages ruled by hand is a day of labour at most [A, not measured]. The method works without electricity, internet or software. Limits: it assumes literacy and arithmetic in at least two people who can check each other; it assumes a community small enough that all parties can be named and recognised (the example is 6 to 100 people).

## 18. Paper log form (copy by hand)
Weekly price log: Week no. / Date / Recorder / for each basket item: quantity, price 1, price 2, price 3, middle / Cost C / r = C ÷ last week C / d = r^(1/7) - 1 (use Table 3 or a pencil calculation) / Decision (cash or unit of account) / Initials.
Monthly store sheet: Date / Item / Weight (kg) / grain-equivalent kg / total kg / people by band / need per day / days of supply / H / f / posted rule / Initials of two checkers.
Ledger sheet: as section 5.1.

## 19. Risks and specialist review needed
- Nutritional adequacy, age weights, minimum rations and any decision on who goes short: dietitian or physician review. Weights here are assumed to demonstrate the method.
- Fairness and legality of rations, debts and enforcement (what happens on default): legal and community review; the chapter provides arithmetic only.
- Vulnerable people (infants, pregnant or nursing women, the ill): rations by proportion can fail them; seek clinical advice.
- Record keeping can be used as a tool of exclusion; the open public reading of balances and rules (6.5, 12) is a safeguard, not a guarantee.
- No weapon, enforcement or coercion method is described.

## Earlier draft's notes, kept for reference (the plan in PLAN.md governs)
Cross-references: Vol08 Ch3 s2, s4, s6, s11, s12, s15; Vol08 Ch1 s5.3; C07 Ch1 s10.5; A07 Ch1A; A01; PROJECT-MANDATE emergency doctrine.
Proposed C12 chapters, not approved: Ch1 this chapter; keeping essential services running when authority lapses (water, records, order); community decision rules and recall; land and property records without a registry; dispute resolution and restitution; trade between communities and credit across distance; wages, labour exchange and public works; hoarding and black markets; schools and records continuity; legitimacy and the transition back to wider government.
Open: Vol08 Ch3 s11 and s12 numbers not yet re-run against this chapter's method; figures F02 (ledger page layout) and F03 (tally stick) not drawn.

## 21. Sources and verification status
Level: draft; arithmetic calculation-checked once by an author script (review/calc/C12_ledger_calc.py and .out.txt) with hand-derived assertions; no second-person re-run.
- [S] Econlib, "Hyperinflation" (Encyclopedia of Economics), fetched 2026-12-04 via a summarising tool: the 50% per month convention (not attributed to Cagan on that page); Germany 322% per month (Aug 1922 to Nov 1923), up to 41% per day in Oct 1923; Hungary "more than 19,000 percent per month, or 19 percent per day" (Aug 1945 to Jul 1946). Quotes taken from the summary, not read in full by the author. The commonly repeated "prices doubled every 3.7 days" for Germany was searched for and not confirmed; it is not used.
- [S] Sphere Handbook, Food assistance standard 6.1 guidance, p. 199 (UNHCR-hosted PDF, fetched 2026-12-04 via a summarising tool; only the first part of the long text was read): 2,100 kcal per person per day, 10-12% protein, 17% fat, "minimum estimates" for planning.
- [A] Grain 3,400 kcal/kg; age weights; credit limit rule; thresholds; days per month; tally stick dimensions.
- [U] Tally history; Vol08 Ch3 numerical sections not re-run; no check on whether actual communities followed any rule here.
- Not verified: any legal claim, any nutritional minimum, any historical claim beyond the two quoted episodes.

## Section finder (quick reference)
| Section | Topic |
|---|---|
| 1 | Purpose |
| 2 | Principles |
| 3 | Prerequisites |
| 4 | Materials |
| 5 | Tools and how to make them |
| 6 | Method |
| 7 | Table 1. Inputs used (all from section 6 unless marked) |
| 8 | Table 2. Purchasing power of 1 unit of cash held t days (script review/calc/C12_ledger_calc.py, section 2) |
| 9 | Table 3. Rate conversions (30-day month; script section 1) |
| 10 | Formulas with worked examples |
| 11 | Table 4. Ration fraction f for a store of 100 people (Table values use e = 2,100, c = 3,400, script-checked formula in 10.3) |
| 12 | Condition tiers |
| 13 | Inspection and tests |
| 14 | Failure modes |
| 15 | Troubleshooting |
| 16 | Maintenance |
| 17 | Resource use and environmental limits |
| 18 | Paper log form (copy by hand) |
| 19 | Risks and specialist review needed |
| 21 | Sources and verification status |

## Figure list for this chapter
1. Cash value against holding time (exists: figures/C12-F01-cash-value-vs-holding-time.svg)
2. Ration fraction against store size (to draw)
3. Ledger page layout (to draw)

## T4 verification note
Folded, not rewritten: the arithmetic and sources are those of the original draft. `review/calc/C12_ledger_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly. No new web lookups were made for this chapter. No specialist has reviewed it. Items the draft marks UNVERIFIED or ASSUMED stay so.
