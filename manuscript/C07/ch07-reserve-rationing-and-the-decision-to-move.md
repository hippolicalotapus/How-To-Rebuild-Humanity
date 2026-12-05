# C07 Chapter 7: The food reserve, rationing, fair shares and the decision to move

Volume C07 Chapter 7: The food reserve, rationing, fair shares and the decision to move. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run; see section 22. The arithmetic in sections 4 to 9, 15 and 16 was run by `manuscript/C07/calc/ch07_calc.py` (output beside it, run with `python3 -I`). Two web pages were tried and could not be fetched; nothing in this chapter rests on a web source.

How the A volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed plans; A02, A04, A06, A08 and A10 by their central Alberta library chapter, written "A08 (Vol 8) ch 4" and so on. Where this chapter and a nurse, a doctor or a dietitian disagree about people's food, the nurse, doctor or dietitian is right.

## Purpose and when to use this chapter

Use this chapter when the question is no longer "will the crop ripen" but "will there be enough to eat until the next harvest we can trust, and how do we share it". It covers, in order: counting what there is; how big a reserve should be; how to work out what a run of bad years costs; how a community pools and rations; who has first claim; what hunger looks like and what needs a trained person; feeding again after hunger; keeping order and trust; trading and asking for help; and the hardest decision, whether to move.

It is written to be used alone. Chapter 2 gave the first-week actions; this chapter is the longer method behind them. If you are in the first hours of a crisis, do the three actions in chapter 2 section 5 and come back here.

Use it **before** the hungry year if you can. Every number below is easier to work out in a good autumn than in a bad spring.

## Triggers and warning signs

Work through this chapter when any of these is true:

- The harvest is in and the store, counted honestly (section 4), will not last to the next harvest you can trust.
- Two poor harvests in a row, whatever the store holds now.
- Neighbouring communities are asking for food, or you have started to wonder whether to ask them.
- Anyone has started hiding food, taking more than their share, or accusing others of it.
- People are losing weight, children have stopped playing, or ankles and faces are swelling (section 10).
- Someone proposes leaving: count first, do not pack.

## 1. Safety warnings first

1. **Never give a person who has been starved for days or weeks a big meal.** Small amounts of ordinary food, often, with a trained person if one can be reached (section 11).
2. **Children, pregnant and nursing women, the old and the sick fail first.** Share by need, not equally (section 8).
3. **This chapter prints no ration scale for children, pregnant women, the sick or the starved.** Those figures are medical and a wrong one could kill. The only energy figures are planning averages for adding up stores, marked `[UNVERIFIED]`. Where a nurse, doctor or dietitian can be reached, use their scale.
4. **Do not eat the seed.** It turns one hungry year into several. It is the last item to go, by decision of the whole group, written down (section 17.4).
5. **Do not move a community in winter, on ice, or on a rumour** (sections 15 to 17).
6. **Never settle a food dispute by force or by cutting off a person's food.** Take it to the group and to A08 (Vol 8) ch 2 (section 12.4).
7. **Mouldy grain, green or rotten potatoes and treated seed are not food**, even when hungry (chapter 6).
8. **Cold makes hunger worse.** Keep fuel first (chapter 9) and watch for cold injury (chapter 2 section 2.8; A01 ch 8).

## 2. Prerequisites and cross-references

You need pencil and paper, a way to weigh food (A08 (Vol 8) ch 4 gives the balance and reference-sack method), a list of every person (chapter 2 section 6) and the date of the next harvest you can trust.

Builds on A01 ch 9 and ch 12; A02 (Vol 2) ch 4; A03 ch 8 and ch 11; A08 (Vol 8) ch 1 to ch 4; C13. It **cites rather than copies** the A08 pooled-reserve and ration-fraction method and adds what a cooling changes: a run of bad years, the reserve to size for it, and the decision to move. Seed is chapter 4, dry storage chapter 6, animals chapter 8, fuel and cold injury chapter 9.

## 3. Principles

1. Count in one unit (kg of dry grain equivalent, section 4).
2. A cooling is a run of bad years: size the reserve for the run (section 6).
3. Seed and breeding stock are outside the count.
4. Ration early, by need, in the open; leaders take the same ration.
5. Do not move unless staying is certainly worse and the destination is known by people who have been there.

## 4. Counting what there is

### 4.1 The three lists

Make three lists on one sheet, dated, so a stranger could check them. **People:** each person, age band, pregnant or nursing, ill, doing heavy work (chapter 2 section 6). **Food:** each kind weighed or counted by two people; **doubtful food and seed are listed apart and not counted.** **Days:** today, and the date of the next harvest you can trust (the harvest, not the sowing).

### 4.2 One unit: kilograms of dry grain equivalent (kg-ge)

| Food | kcal per kg | kg-ge per kg |
|---|---|---|
| Dry grain, dry beans, peas | 3,400 to 3,500 | 1.0 |
| Cooking oil or fat | about 8,800 | 2.6 |
| Potatoes and roots, fresh | about 700 to 800 | about 0.22 |

All `[UNVERIFIED]`: the grain and oil values are the A08 (Vol 8) ch 4 and volume-draft planning figures, the potato value is from memory. **4 to 5 kg of fresh potatoes stand in for 1 kg of dry grain**, so a potato cellar is a smaller reserve than it looks (chapters 5 and 6). Do not count a live animal as a reserve until chapter 8's feed budget is done.

**Worked example (invented numbers; script section 7).** 24 people hold 2,400 kg of dry grain: 2,400 x 3,400 = 8,160,000 kcal. The group needs 24 x 2,000 = 48,000 kcal a day `[UNVERIFIED planning average; hard workers need more, small children less]`. Days = 8,160,000 / 48,000 = **170**. Take off a tenth for storage loss `[UNVERIFIED]`: 2,160 kg usable, **153 days**. (A08 (Vol 8) ch 4 uses 2,400 kcal per adult and person-days; the two agree if you keep to one. Use the real people list when you have it.)

### 4.3 The gap

Let D be the days to the next harvest you can trust, and the store last d days. The **ration fraction** you can afford if everyone is treated alike is f = d / D. The **gap** in kg-ge is (D - d) x N x c / e, where N is the number of people, c the daily energy (2,000 kcal) and e the energy per kg (3,400).

| Days to trusted harvest D | Store lasts d (days) | Ration fraction f | Gap to find (kg-ge) |
|---|---|---|---|
| 150 | 153 | 1.02 | 0 |
| 200 | 153 | 0.77 | 664 |
| 300 | 153 | 0.51 | 2,075 |

(24 people, 2,160 kg usable.) The gap is what to find by pooling, trade, gleaning, fishing, fast crops or outside help. If every one of these falls short and f is low, see section 17. **A fraction near 0.5 held for months means steady weight loss** `[UNVERIFIED caution]`; find the food, or have a trained person watch everyone (section 10).

### 4.4 The burn-down line

Draw a straight line from today's usable store to zero on the harvest date and mark each month. Weigh the store on the first of each month: on or above the line, you may relax slightly; below it, tighten or find food. A ration set by feel is nearly always too generous at the start (A08 (Vol 8) ch 4).

## 5. How large a reserve, in a cooled climate

### 5.1 One year of need

One person needs about 215 kg of dry grain equivalent a year (2,000 x 365 / 3,400), and **about 239 kg held in the store** once a tenth is allowed for loss. For a community of 100 that is 23,856 kg, for a household of six about 1,431 kg (script section 2).

The formula: **S = N x c x D / (e x (1 - L))**, where N is people, c is kcal per person per day, D is days, e is kcal per kg and L is the fraction lost in storage. (D1 section 10.5, re-run.)

### 5.2 Years of need, not years of harvest

Draw the reserve in "years of need". A reserve of 1.0 year feeds everyone for a year with no harvest at all. A bad year with harvest fraction **h** (h = 1 is a normal year, 0.4 means the land gave 40 per cent of the normal food) takes (1 - h) years of need from the reserve.

**h is not read from a table in this book.** The cooling tables of chapter 3 give heat, not harvest, and no one has shown that a 26 per cent fall in warmth is a 26 per cent fall in food. Work out h from your own log: kg harvested, in food energy, this year, divided by what the same land gave in a normal year, **after taking out seed and animal feed**.

### 5.3 Reserve levels

| Level | Years of need | Per person | Carries you through |
|---|---|---|---|
| Standing | 0.3 | about 72 kg | One mild bad year (harvest 70 per cent of normal); hold in every year |
| One year | 1.0 | about 239 kg | One year with no harvest, or two at half |
| Run of bad years | 1.6 to 3.1 | about 380 to 740 kg | The runs in section 6; costs real land and labour |

For a household of six: about 430 kg standing, 1,430 kg for one year. The 0.3 floor was the volume draft's planning rule `[UNVERIFIED]`.

## 6. The deficit-year method for a run of bad years

### 6.1 Steps

1. Write the harvest fractions h1, h2, h3 and so on for the years you expect or are in (guess, then replace by logged values).
2. For each year compute the shortfall (1 - h_k).
3. **Add them.** The sum is the reserve you need, in years of need.
4. Multiply by the one-year reserve (section 5.1) for your size of group.
5. Compare with what you hold. The difference is the gap to close by planting, pooling, trade or rationing.

### 6.2 Worked examples (script sections 3 and 4)

*A moderate run.* h = 0.5, 0.4, 0.6, 0.9. Shortfalls 0.5, 0.6, 0.4, 0.1; sum **1.6 years of need**. For 100 people, 1.6 x 23,856 = **38,170 kg**; for a household of six, 2,290 kg.

*A severe run.* h = 0.3, 0.2, 0.3, 0.5, 0.7, 0.9. Shortfalls 0.7, 0.8, 0.7, 0.5, 0.3, 0.1; sum **3.1 years**. For 100 people, **73,954 kg** (740 kg per person). Few communities can hold this. It tells you at once how much has to come from other sources: planting, trade, hunting, fishing and the decision to move.

The h values are assumptions to show the method; no measured harvest series was read.

### 6.3 A correction to the one-off table: loss repeats every year

The quick table (section 5.3) allows for storage loss once. In a run of several bad years the stock sits in the store through several years and **loses a tenth of whatever is left each year**. The script ran the moderate run year by year with 10 per cent lost from the opening stock each year:

| Year | Opening store (kg) | Shortfall met (kg) | Loss at 10 per cent (kg) | Closing store (kg) |
|---|---|---|---|---|
| 1 | 38,170 | 10,735 | 3,817 | 23,618 |
| 2 | 23,618 | 12,882 | 2,362 | 8,374 |
| 3 | 8,374 | 8,588 | 837 | **-1,052 (runs out)** |

The store that just lasts the run at 10 per cent loss is **42,886 kg**, about **12 per cent more** than the table's 38,170. With a good dry store losing 2 per cent a year `[UNVERIFIED]` it is 35,821 kg. **For a run longer than a year, add a tenth to the table value unless your own weighing shows less loss** (section 7.3, chapter 6). This correction came from the re-run and is not in the volume's draft.

## 7. A standing reserve in normal and good years

### 7.1 Rolling it

A reserve that is never eaten rots. A reserve that is eaten is not a reserve. The rule is **first in, first out**: keep the standing reserve in three lots by harvest year; each autumn eat or feed to stock the oldest lot and refill from the new harvest.

### 7.2 What it costs

A reserve of R years of need costs L x R of a year's food each year in loss. At 10 per cent loss the 0.3-year reserve costs **3 per cent of a year's food a year** (716 kg for 100 people) and a 1.0-year reserve 10 per cent; at 2 per cent loss, 0.6 and 2 per cent (script section 6). Cheaper, drier storage is the best investment in the volume (chapters 6 and 11).

### 7.3 Yearly routine

1. After harvest, weigh the store by the three-person rule (A08 (Vol 8) ch 3) and write it.
2. Set aside seed (chapter 4) before anything counts as food.
3. Compute days of food and the gap (section 4).
4. Reweigh monthly. A fall faster than planned means damp, mice or theft (chapter 6).
5. In a good year do not relax early: refill the reserve before extra goes to trade, feast or larger sowing (chapter 10).
6. Never sell or trade the reserve or seed after one good year.

## 8. Fair shares: who has first claim and how to divide

### 8.1 The order of first claim

This is chapter 2 section 12 in full; the order is general practice `[UNVERIFIED against A03 ch 8 in this run; where they differ, A03 ch 8 and a clinician win]`:

1. Infants and young children.
2. Pregnant and nursing women.
3. The sick and those recovering.
4. People doing heavy work the group needs to survive (cutting wood, carrying water, tending the stove, hauling).
5. Everyone else, including the old.

First claim means **first to be fed in full**, not "the rest may starve". The order says whose ration is cut last.

### 8.2 Shares by need, not equal shares

An equal split is simple and wrong. A 3-year-old, a nursing mother and a man cutting wood do not need the same. The method below divides a pool in proportion to need. **The weights are examples to show the arithmetic only `[UNVERIFIED]`. Ask a nurse or dietitian for real figures and replace them.**

**Worked example (script section 9).** 24 people share a usable pool of 2,160 kg for 170 days. Example weights (an adult doing ordinary work counts 1.0): infant 0.3, child 1 to 4 years 0.5, child 5 to 12 years 0.7, teenager 1.0, adult 1.0, person over 65 0.85, extra 0.15 for a nursing mother.

| Group | People | Weight each | Adult-equivalents |
|---|---|---|---|
| Infants | 2 | 0.30 | 0.60 |
| Children 1 to 4 | 3 | 0.50 | 1.50 |
| Children 5 to 12 | 4 | 0.70 | 2.80 |
| Teenagers | 2 | 1.00 | 2.00 |
| Adults (2 nursing) | 9 | 1.00 (+0.15 for 2) | 9.30 |
| Over 65 | 4 | 0.85 | 3.40 |
| **Total** | **24** | | **19.60** |

Share per adult-equivalent per day = 2,160 / (19.6 x 170) = **0.648 kg**; an equal split is 0.529 kg each. By the weights an infant gets 0.19 kg, a child of 1 to 4 gets 0.32 kg, a nursing adult 0.75 kg. The shares add back to 2,160 kg. The pool's average, about 1,800 kcal a head, is already under the 2,000 kcal planning average: this is the arithmetic of a shortage, not a ration to settle for.

**A food share is not only grain.** Milk, eggs, pulses and fat go first to children and pregnant or nursing women, and an infant at the breast needs the mother fed first (chapter 8; A03 ch 8). Grain alone for months is not enough for health (section 10).

### 8.3 Hard cases

- **A very sick person who may not recover.** Decide together, openly, with whoever nurses them; never by quietly feeding them less.
- **A heavy worker's extra** is for a stated job and time, written in the ledger, and ends with the job.
- **Visitors and newcomers** are counted from the day they arrive and share by need, unless the group decides otherwise aloud.
- **Someone who took extra:** do not starve them back to balance. Record it, ask for it back, keep them fed (section 12.4).
- **Leaders** take the same ration by need as everyone, in public.

## 9. Pooling between households

A single household with a good store is richer than it looks; one with a poor store is poorer. A pool shares the risk.

**Worked example (script section 8).** Three households hold the following (kg of dry grain, before loss), at 2,000 kcal and 3,400 kcal per kg.

| Household | People | Grain (kg) | Days of food alone |
|---|---|---|---|
| A | 4 | 600 | 255 |
| B | 5 | 200 | 68 |
| C | 3 | 1,000 | 567 |
| **Pooled** | **12** | **1,800** | **255 each** |

Alone, household B is out of food in about nine weeks while C has a store for a year and a half. Pooled, everyone has about 255 days. To reach that, **550 kg moves from C to B** (B needs 750 kg; it holds 200). The pool does not make food; it removes the unfairness of luck.

**Rules for a pool** (A08 (Vol 8) ch 3 and ch 4 have the long version):

1. The pool is agreed by the households in the open and written down: who joined, what each put in, what each may draw.
2. **Seed and breeding stock are not pooled.**
3. A hidden private store is theft from the pool; a small private store only if the group agrees.
4. A keeper and a witness hand out; the three-person rule covers weighing; the ledger is open on every handing-out day.
5. A household may leave with notice after the next harvest; no one is held by force. The pool may set a work duty but may never use food to punish (section 12.4).
6. At harvest, refill the pool before households take private shares (chapter 10).

## 10. Hunger, deficiency and what needs a trained person

### 10.1 What to look for

Check every person weekly and write it down. In a hungry year the signs come in this rough order `[UNVERIFIED as a list; general public-health knowledge, no source read]`:

- **Weight loss.** Weigh adults monthly with the same scale and the same clothes. A loss of **about 10 per cent of body weight over three months** (6 kg for a 60 kg adult) means that person needs more food and a trained person's attention `[UNVERIFIED threshold]`.
- **In children:** stopped growing, thin arms and legs, no energy, no playing, long illness. **A tape wound round the middle of the upper arm** (arm circumference) is the usual quick test in the very young: a reading under about 12.5 cm in a child of 6 months to 5 years is a warning and under about 11.5 cm is severe `[UNVERIFIED; a clinician's measure, not a household's]`. Use it only to decide to ask for help.
- **Swelling** of both feet or the face (not from injury). This can mean serious protein shortage in children and adults and **needs a trained person at once**.
- Constant tiredness, dizziness, cold all the time, slowness, apathy or irritability.
- Hair loss, sores that do not heal, easy infection.
- **Diarrhoea and vomiting** in a hungry person is more dangerous than in a fed one. Give oral rehydration fluid as in A03 ch 8 and A01 ch 8 and call for help.

### 10.2 Deficiencies that come with a cold, dim, grain-only winter

Stored grain with little fresh food can lack vitamins. Recognise these pictures; **each needs a trained person if one can be reached** `[UNVERIFIED]`:

| Missing | Looks like | Food that helps |
|---|---|---|
| Vitamin C (scurvy) | Bleeding gums, loose teeth, old scars reopening, aching joints; over months | Potatoes in quantity, cabbage family, rose hips, fresh meat and organs. Needle tea only from **identified** safe trees (some conifers are toxic): A01 ch 9 |
| Vitamin D | Soft or bowed leg bones in children, bone pain; dark winters | Oily fish, eggs, fish liver; sun on skin |
| Vitamin A | Poor sight in dim light | Liver, eggs, milk fat, dark vegetables |
| B vitamins | Weakness, numb painful feet, sore tongue, diarrhoea; one-milled-grain diets | Whole grain, pulses, meat, eggs |
| Iron | Pale, breathless, tired | Meat, organs, pulses, dark greens |

Widen the diet, raise the affected person's ration from the common store first, and never let one food be the only food for months if any other exists (chapters 5, 8 and 9). No quantities are printed.

### 10.3 What needs a trained person

Any child with swelling, severe thinness or a weight that stops rising; any pregnant or nursing woman losing weight; any adult who has lost a tenth of their weight or is weak, confused or fainting; anyone thin with diarrhoea or vomiting; any sign in section 10.2; and anyone about to be fed after weeks of hunger. If none can be reached, raise rations for the worst affected first, watch them daily and use A03 ch 8.

## 11. Feeding again after hunger, safely

A body that has been starved for weeks has shrunk: the heart is smaller, the gut is slow, and the body's salts and vitamins are out of balance. **Feeding it a lot at once can cause serious illness or death** (called refeeding syndrome by clinicians; the danger is greatest after about five days or more of very little or no food `[UNVERIFIED threshold; no source read this run]`). This is a rule of every famine and hospital, not a quirk.

**What to do (general precaution, not a medical dose):**

1. **Start small and often.** Give small portions of ordinary, easily digested food (thin porridge, soup, mashed potato, boiled egg if there is one), several times a day, not one meal. Do not give a large first meal even if the person begs for it.
2. **Fluids first if there is diarrhoea or vomiting** (oral rehydration fluid; A03 ch 8).
3. **Increase slowly over days, not hours.** Over a week or more, the amount builds to the full share.
4. **Keep them warm.** A starved person cannot make heat.
5. **Watch closely** for swelling of the ankles or face, shortness of breath, a racing heart, confusion or fits, new weakness. **Stop increasing, keep them still and warm, and get a trained person.**
6. **Do not rush a ration back up for the whole community.** When the harvest comes, raise rations step by step (section 14), and give those who were thinnest the most careful watching.
7. **Vitamins and minerals matter** as much as energy; varied food is better than a pile of one.

A person trained in refeeding will set amounts and times; the book cannot. **Where one is reachable, send for them before the first meal if you can.**

## 12. Keeping order and trust

Hunger destroys trust faster than anything. Most of what this chapter does is a way of making fairness visible.

### 12.1 The open ledger

One notebook kept by a named person, copied weekly to a second notebook in another place (A08 (Vol 8) ch 3); the stores line is in section 23. Once a week the balance and the days of food are read aloud to the group.

### 12.2 Witnesses and rumour

Every handing-out has a giver and a witness who is not the giver; every weighing has a receiver, a recorder and an auditor (A08 (Vol 8) ch 3). Rotate the roles. Food goes to children, the sick and the old, not the other way round. A rumour of shortage can cause hoarding before any shortage exists: read the count aloud, early and honestly. Bad news told early is worth more than good news told late.

### 12.4 Disputes and theft

- **Theft of food** is a serious breach and, in a hungry community, a danger to everyone. But the first question is *why*: a hungry child, a household that thinks the shares are unfair, a hidden store somewhere else. Ask before punishing.
- **Take it to the group**, in the open, and to the A08 (Vol 8) ch 2 process (panels, evidence, restitution, mediation).
- **Penalties are repayment, work and public record. Never starve, strike, beat, or expel into winter.** An expulsion in winter is a death sentence; refuse it.
- **Guards** come from the group, rotate and are fed from the store. **Strangers** who take food: A01 ch 12, defensive posture only.

## 13. Trading and asking for help

### 13.1 Before you ask

Count first (section 4). Know the **gap** in kg-ge (section 4.3). Know what you can offer. A request with a number ("we are 2,075 kg-ge short") is taken more seriously than "we have nothing".

### 13.2 Asking early, and trading

Ask while you still have something to give and neighbours still have something to spare; a refusal is a reason to count again, not to be angry. Trade in kind, by weight, written in both ledgers with the terms (A08 (Vol 8) ch 3). Do not trade seed or breeding stock for present food except by whole-group decision. Be wary of a very good offer. Trade in good years too, and agree reciprocal help in advance. Take only food your people will actually eat; mouldy or treated grain is worse than none.

### 13.4 What you can offer, and outside help

Labour, skills, tool repair, hay, seed of varieties others lack (chapter 4), and information: in a cooling, which varieties ripened where, which routes are open and who has surplus is food. If any working relief, medical or official service can be reached, ask them; they are preferred to this book where the two differ. Say how many people, how many children, pregnant and ill, days of food, the gap in kg-ge, the route to you and what you can offer.

## 14. When food comes back: relaxing rations

Wait until the harvest is in, dried and weighed (chapter 6). Seed first, then the reserve to its standing level (section 5.3), then relax rations, in steps over weeks, because a sudden large increase can hurt those who were thinnest (section 11). Keep the open ledger and weekly reading for a year after the last short ration. Chapter 10 has the recovery checklist.

## 15. Deciding to move: why it is the last choice

Moving a community is one of the most dangerous choices in this volume. Cold, hunger, weak travellers and unknown ground combine. In winter or on ice it is worse still. **Move only when staying is certainly worse and the way and the destination are both known.**

### 15.1 The first question: is there still a way to stay?

Check each in turn; if any can close the gap, do not move: a smaller fuel plan so wood is not costing food (chapter 9); pooling, trade and help (sections 9 and 13); fish, game, wild plants and gleaning, which supplement and do not replace a store (chapter 8, A01 ch 9); the fastest crops sown early, in frames if need be (chapters 4 and 5); sending a few people, never the seed or the weakest, to a known surplus; slaughtering animals that cannot be fed (chapter 8); rationing by need.

### 15.2 What must be known first

All of these, from people who have been there, **not from rumour**:

1. **The destination holds a food surplus now,** enough to feed your people through to a harvest, and **will accept you**. Better in writing.
2. **The route**: its length, its water, shelter and food along the way, and its hazards (rivers, ice, passes, thaw).
3. **The weakest traveller's pace.**
4. **What will travel and what will stay**: who cannot go and who will care for them; where the seed goes (with those who will sow it, or kept by those who stay, but never abandoned); the animals.
5. **What has been decided and by whom** (A08 (Vol 8) ch 1): the whole group, a written list of who goes and who stays and what each takes.

**A scout goes first and comes back.** If the scout cannot return in time, the move waits.

## 16. The arithmetic of the move

### 16.1 Food for the way

Pace for a mixed group with children and loads: **about 10 km a day** `[UNVERIFIED; the A01 ch 11 tables win]`. Add rest days. Heavy walking in cold needs more food: use **1.25 times the planning ration** `[UNVERIFIED; cold-weather energy figure not read]`.

**Worked example (script section 10).** 24 people, 120 km. Walking days = 120 / 10 = 12; add 3 rest days = **15 days**. Food = 24 people x 15 days x 2,500 kcal (1.25 x 2,000) = 900,000 kcal, or about **265 kg** of dry grain equivalent. **Carry half as much again for delay: about 397 kg.** That is a load of about 16.5 kg a person for 24 people, before shelter, fuel, clothing, tools and seed. The load is the real limit; a sled or cart (A06 (Vol 6)) changes it.

### 16.2 The turn-back rule

At every camp compare three things: days of food **left**, days of travel **ahead**, days of travel **back**. (Script section 10.)

- If food left is **at least** the days ahead (with a margin), go on.
- If food left is **less than** the days ahead, **turn back**, provided it is at least the days back; if it is less than both, send the strongest ahead for help and keep the rest still, warm and fed.
- Example: food 6 days, ahead 5, back 4: go on. Food 4 days, ahead 6, back 3: turn back.
- Chapter 2's rule: **if the food for the way is half gone before half the way is done, turn back** (chapter 2 section 13).

### 16.3 The community left behind

Count the stay-behind store for the **smaller group** and keep its ration fraction (section 4.3). A move that takes food with it and leaves people without any is a harm, not a rescue.

## 17. The stop conditions, and the last resort

### 17.1 When not to move, and when to turn back

**Do not move** in winter on open ground, high ground or ice (no lake or river crossing without the conditions of B01 ch 6; chapter 2 section 2.6); during the thaw; if the destination is only rumoured; if the weakest cannot walk it and cannot be carried; if the seed would be left or lost; if the food for the way cannot be carried; or if the group has not decided in the open with the list written.

**Stop and return** if anyone shows cold injury or collapse that cannot be treated; if the destination is short of food or unwilling; if the weather turns; if food is half gone before half the way is done; or if a scout fails to return.

### 17.2 Season and route

The best window is the warm half of the year, after the thaw has dried the ground and before the first autumn frost, when days are long and rivers are crossable at known places: in central Alberta roughly late May to early September `[UNVERIFIED; use your own log; shift six months in the southern hemisphere]`. A late spring or early frost shrinks it, so leave early in the window or wait for the next. A move after sowing, with some people left to tend and reap the crop, is a different decision from abandonment. Choose a route by water, shelter and known people, not speed; a known track you can return along beats a short cut.

### 17.4 The last resort: the seed grain

If starvation is near, nothing else is left, and the group has decided:

1. **Test the seed first** for germination (chapter 4 section 14; chapter 2 section 8).
2. **Eat the weakest lots first**, never the best.
3. Keep **enough to sow at least the smallest, fastest plot** (chapter 2 section 5.1).
4. **Record it**: the amount, who agreed, who ate and what remains. The record is the community's, not a confession.
5. **Treat it as a loan from the future** and plan how it will be repaid (chapter 10).

Eating seed grain ends next year's production and is not to be done to save a few weeks. Any step that leaves the community unable to sow next spring is a cascading harm and must be weighed against present need.

## 18. A decision table: what to do and when

| Situation | First action | Then | Do not |
|---|---|---|---|
| Store lasts to next harvest, margin under 15 per cent | Count weekly, start the burn-down line | Hold standing reserve; ration lightly | Relax early; trade the reserve |
| Gap under 10 per cent of need | Pool, fish, glean, plant fast crops | Ration by need; reweigh monthly | Cut all rations equally |
| Gap 10 to 40 per cent | All of the above; ask neighbours; slaughter excess stock | Tell the whole group; ration by need in the open | Wait until the store is nearly empty |
| Gap over 40 per cent and no source in reach | Meeting of the whole group; send a scout; ask outside help | Prepare for a move only if a known destination exists | Eat seed; go on a rumour; go in winter |
| People losing weight or swelling | Raise those people's ration; get a trained person | Weekly weighing; check the diet | Give a big meal |
| Someone accused of taking extra | Ask why; record | Group and A08 (Vol 8) ch 2 | Starve, beat or expel them |
| Harvest comes in | Seed, then reserve | Raise rations by steps | Feast; sell the reserve |

The gap percentages are working thresholds for deciding how serious the situation is `[UNVERIFIED planning thresholds]`; they are not tested.

## 19. Failure modes and what to do

| Failure | What to do |
|---|---|
| The count is wrong (uncounted spoiled lot, seed counted as food) | Recount with three people; list doubtful lots apart; subtract seed |
| Rations set by feel | Draw the burn-down line; weigh monthly |
| Equal shares | Share by need (section 8) |
| Hidden food | Open books, two witnesses, talk before punishing |
| Pool collapses | Written terms, weekly reading, exit rights |
| Loss bigger than planned | Chapter 6; reweigh monthly |
| Seed eaten, or a large meal to a starved person, or a move on a rumour | Sections 17.4, 11 and 15 |

## 20. Standard, resource-constrained and emergency variants

**Standard.** Hold a rolling standing reserve of at least 0.3 years of need, size reserves for a run of deficit years, run the open ledger, keep written pools and trade agreements, and keep a trained person informed of weights.

**Resource-constrained (no scale, few trained people).** Count sacks of equal size and weigh one in ten (A08 (Vol 8) ch 4). Use days of food as the unit. Ration by the order of section 8.1 without weights. Keep the ledger on slate and copy it to paper weekly.

**Emergency (store under about three months, failed harvest).** Count in the first hour, ration by need from the first day, seed first, shrink the heated space, hold the whole-group meeting within a week, send a scout and ask for help early.

**Last resort.** Pool everything, feed the first-claim list in full, ask outside help; move only by sections 15 to 17; eat seed only by section 17.4.

## 21. Quick-reference card (copy by hand; one page)

**COUNT.** People list. Food by weight (sound only; doubtful apart). Seed apart. Days to the next harvest you can trust. Days of food = (kg x 3,400) / (people x 2,000); take off a tenth.

**GAP.** Gap (kg) = (days to harvest - days of food) x people x 2,000 / 3,400.

**RESERVE.** One person-year of food held = about 239 kg of dry grain. Standing reserve 0.3 years (72 kg a person). Run of bad years: add (1 - h) for each year; multiply by 239 kg a person; add a tenth if the run is over a year.

**SHARE.** By need, not equal. First claim: infants and young children; pregnant and nursing women; the sick; heavy workers; the rest. Leaders take the same.

**OPEN BOOKS.** One ledger, two witnesses, read aloud weekly, copied to a second book.

**SEED.** Not food. Last of all, by whole-group decision, written down, weakest lots first.

**HUNGER SIGNS.** Weight loss over a tenth in three months; swelling of feet or face; children not growing; constant tiredness; bleeding gums; poor sight in dim light. **Ask a trained person.**

**FEEDING AGAIN.** Small portions, often; increase over days; keep warm; watch for swelling, breathlessness, confusion. No big meal. Get help.

**MOVE ONLY IF:** staying certainly worse; destination known to hold food and accept you; route known; weakest can walk it; seed and the weak provided for; not winter, not ice, not thaw; scout back; whole group decided and wrote it down.

**TURN BACK IF:** food left less than days ahead; food half gone before half the way; a scout fails to return; cold injury or collapse; the destination is short.

## 22. Verification notes

**Safety-critical items first (all `[UNVERIFIED]`; none checked against a source this run):**

1. **Refeeding (section 11):** small portions often, slow increase over days, warmth, and the watch-list; the "about five days of very little food" threshold is from memory. A reference page was tried and blocked. A clinician must check it. No quantity of food is printed.
2. **Hunger signs (section 10):** the 10 per cent loss in three months and the arm-circumference cut-offs (about 12.5 and 11.5 cm, children 6 months to 5 years) are from memory, to be used only as a reason to call a trained person; check against WHO or national guidance before printing.
3. **Deficiency table (10.2):** general nutrition knowledge; no conifer species is named and A01 ch 9 owns identification.
4. **Who is fed first (8.1)** is general practice, not compared with A03 ch 8. **Need-weights (8.2)** are invented to show arithmetic and are not a ration scale.
5. **Move figures (15 to 17):** 10 km a day, the 1.25 energy multiplier, the 1.5 delay factor and the late May to early September window are planning figures not checked against A01 ch 11. The turn-back rule is judgement, not tested.

**Other unverified items:** 2,000 kcal per person per day; 3,400 kcal per kg dry grain; about 8,800 kcal per kg oil (A08 draft value); about 700 to 800 kcal per kg potatoes (from memory); 10 per cent annual storage loss (2 per cent for a good store); the 0.3-year standing reserve; the gap thresholds in section 18.

**Arithmetic re-run** by `manuscript/C07/calc/ch07_calc.py` (output `ch07_calc.out.txt`, run with `python3 -I`): every figure in sections 4 to 9, 15 and 16 matches the output. Example inputs are invented.

**A correction to the volume's draft:** the draft's table allows storage loss once; section 6.3 shows that over a multi-year run it repeats and the need is about 12 per cent higher at 10 per cent loss.

**Not done:** no web source read (two fetches blocked); no paper walkthrough; no field test; no check against A01 ch 9, A03 ch 8, the A08 chapters or B01 ch 6; no specialist review; no illustrations.

## 23. Forms, cross-references, figures and sources

**Stores line (copy by hand):** Date ___ People ___ (children ___, pregnant or nursing ___, sick ___) Grain kg ___ Pulses kg ___ Potatoes and roots kg ___ Oil kg ___ Seed kg (apart) ___ Doubtful kg (not counted) ___ Days of food ___ Days to trusted harvest ___ Gap kg ___ Weighed by ___ Recorded by ___ Audited by ___.

**Cross-references.** A01 ch 9, ch 11 (travel and pacing), ch 12; A02 (Vol 2) ch 4; A03 ch 8, ch 11; A08 (Vol 8) ch 1 to ch 4; B01 ch 6 (ice); C07 ch 2 to ch 6, ch 8 to ch 10; C13.

**Figure list (plain descriptions for the illustrator; no figure files yet).**

- **C07-F07-1 The burn-down line.** A graph with the stock in kg (vertical) against days to the next harvest (horizontal); a straight line from the full store to zero; three dots (above the line, on it, below it) with the words relax, hold, tighten.
- **C07-F07-2 The deficit run.** Four bars, one per bad year, each divided into the share the land gave (h) and the share taken from the reserve (1 - h); a stack beside them showing the reserve falling from 1.6 years to zero.
- **C07-F07-3 Pooling.** Three sacks of different heights with their days of food, then three equal sacks after pooling, an arrow carrying grain from the tallest to the shortest.
- **C07-F07-4 The decision to move.** A flow chart through "destination known?", "route known?", "weakest can walk it?", "season?", "scout back?", "group agreed and written?" to "go", every "no" leading to "stay and count again".

**Sources.** No source was read for this chapter. Built from development draft D1 (`development/C07/C07-ch1-20261204T040000Z-...`) sections 10.5, 10.6, 11, 12, 14, 18 and 19, with the arithmetic re-run and extended; the A01, A03 and A08 chapters named; the A08 draft `development/A08/A08-ch4A-20261204T100000Z-ration-fraction-and-burn-down.md` (method and energy table, cited not copied); and C07 ch 1 and ch 2. Two reference pages (refeeding, famine relief) could not be fetched and are logged in `registers/SOURCE-CACHE.md`.
