# Volume 8, Chapter 4 — Pass 3 Addendum: Corrections, Crop-Loss Simulation, the Small Band, the First Winter and Household Credit

*This addendum belongs to **Vol 8 Ch 4, "Community Logistics"** (`book/v08-c04-community-logistics.md`, passes 1–2, §1–§24). Read it after §24. Section numbers continue from §25. Where this addendum corrects a number in §1–§24, the correction (§25) wins.*

**Why a separate file:** the chapter is very long, and the project store can only replace a whole document at a time. Putting pass 3 here keeps the tested text of §1–§24 untouched, which is the same convention used by the other pass-3 addenda in Volumes 7 and 8. When the book is assembled, place this file directly after §24 of the main chapter (see `README-assembly.md`).

**What pass 3 adds:**
- §25 — four corrections found by re-running every worked calculation.
- §26 — a crop-loss simulation: what 25%, 50% and 75% crop failures do to a 100-person village, and what each ration level buys.
- §27 — the 30-person start-up band, whose arithmetic differs from the 100-person village.
- §28 — managing the first winter on salvage and wild food, before the first harvest.
- §29 — month-by-month labour demand, showing why the annual average hides the peaks.
- §30 — household labour credit and a sliding-scale share.
- §31 — cross-reference check, uncertainties, and the pass-3 log.

---

## 25. Corrections to §1–§24 (found by re-running the arithmetic)

Every worked calculation in §1–§24 was recomputed by script in this pass. Almost all of them check out (the 226,000 kcal/day total, the 15,920 person-day labour total, the Great Count, the 70%-ration example, the §15 corrected budget, the 300-person scaling, the haulage example). Four items need correcting or qualifying.

### 25.1 The §15 reserve is about 80 days, not 91

**What §1 and §6.2 promise:** a reserve of one quarter of a year, which is 365 ÷ 4 ≈ 91 days of the whole village's food (240,000 kcal/day × 91.25 = 21.9 million kcal).

**What §15 actually builds.** §15 applies the 25% reserve to the *weighed* foods only (grain, peas, fat) and moves the potato reserve into grain. The reserve it produces is:

| Part | Calculation | kcal |
|---|---|---|
| 25% of net grain, peas and fat | 0.25 × (13,362 × 3,400 + 3,200 × 3,400 + 830 × 8,840) = 0.25 × 63.65 M | 15.9 M |
| Potato reserve moved into grain | 960 kg × 3,400 | 3.3 M |
| **Total reserve** | | **19.2 M** |

19.2 M ÷ 240,000 kcal/day = **80 days**, not 91. The missing 2.7 million kcal is the quarter-year of milk, eggs, meat and garden produce (the "300 kcal/day, not budgeted by weight" line in §5.2), which is eaten fresh and cannot be held as a reserve.

**Fix.** Either (a) accept an 80-day reserve and say so in the village meeting, or (b) close the gap by adding 801 kg of grain (2.7 M ÷ 3,400 = 795; rounded up) to the §15 grain target: **grain gross ≈ 20,200 kg** instead of 19,400, which is another 0.6 ha of grain land. In a village that is labour-short (§4.2) most people will choose (a) for the first years and aim for (b) by year three. Either way, **do not tell the village it holds "a quarter-year reserve" if it holds 80 days.** The simulation in §26 uses the honest 80 days.

### 25.2 The cooperative-share denominator (§20.2) is too small

§20.2 divides the communal need (7,040 kg grain-equivalent) by a "total harvest" of 28,400 kg-eq and gets 25%. But the 28,400 is the *eating* target. It excludes three things that are also grown and are also in the communal need: the seed (1,540 + 972 kg), and the horse oats (2,400 kg). The true harvest is:

28,409 + 1,540 + 972 + 2,400 = **33,321 kg-eq**, and the share is 7,040 ÷ 33,321 = **21.1%** (about **24.5% of grain and pulses alone**, if potatoes stay in household cellars: 7,040 ÷ (19,400 + 4,400 + 1,540 + 972 + 2,400 = 28,712)).

So the traditional "20–25%" is about right, and the computation method in §20.2 is right, but the *denominator must include everything the fields produce,* including the seed and the oats. When the clerk sets the rate each year, use the full harvest as measured on the threshing floor.

### 25.3 Horse work-days: 200 or 110?

§17.1 budgets oats at 3 kg/day on about 200 working days (600 kg/yr). §17.5 then says a horse works about 100–120 days a year. These do not agree. The 600 kg figure is **cautious**. If a horse really works 110 days at 3 kg/day (330 kg) and eats about 1 kg/day of oats on the other idle days of the feeding season (say 150 days → 150 kg), oats come to **about 480 kg**; in a light-work year, 400 kg. Keep 600 kg as the *planning* figure (a working horse that loses condition in March cannot plough in April), but know it is a ceiling, not an average. If grain is short, trim oats first for horses that are idle (§17 is explicit: feed what the work needs).

A related note on §17.3: the horse-versus-labourers comparison counts the oats (3 kg/day) but not the hay (10–12 kg/day). A fair cost for a working day includes hay, which comes from the 0.8 ha of hay land per horse. The conclusion survives (a horse is still a bargain on heavy, time-critical jobs, because hay is cheap labour and cheap land compared with grain) but do not quote the 4.25 person-days figure as the *whole* cost.

### 25.4 The "protected groups" example mixes two women's rations

§6.5.1 counts four pregnant/nursing women at 2,700 kcal in the protected group, but the 226,000 kcal/day total of §5.1 counts all 25 women at 2,300. So the example village's true need is 4 × 400 = 1,600 kcal/day higher than 226,000 (**227,600**), and the 'rest of village' need falls by nothing (it contains 21 women at 2,300). The effect on the conclusion is small: at Level 3 the "rest" still gets about **60–62%** of need, not 62%. The lesson is unchanged. If your village has a lot of pregnant or nursing women, the protected-group bill is higher and the squeeze on everyone else is worse; work it out with the sheet in §22 before the meeting, not during.

---

## 26. A Crop-Loss Simulation for the 100-Person Village

§6.5 gives alert levels and §6.5.1 shows the arithmetic of one ration level. This section asks the question the steward will actually face in October after a bad summer: *"We lost a quarter, a half, three-quarters of the crop. What ration do we need, and how big is the hole?"*

### 26.1 Model and assumptions (all flagged)

Use the 100-person village of §15 (planning ration 2,400 kcal/day, **36,500 person-days (pd) of food a year**). Split the year's food into three streams, in person-days:

| Stream | Normal year (pd/yr) | Where it comes from |
|---|---|---|
| **Stable** (grain, peas, fat) | **26,085** | Fields and animal fat; the part that decides the summer |
| Potatoes (1 Oct–30 Apr only) | 5,441 | 16,960 kg × 0.3208 pd/kg |
| Other (milk, eggs, meat, garden) | 4,974 | Livestock and garden |
| **Total** | **36,500** | |

Assumptions:
1. The village enters October with an **80-day reserve (8,000 pd)** of stable food from the previous year (§25.1).
2. The fields normally produce stable food of 26,085 pd × 1.10 (to cover 10% storage and milling loss) **plus the seed** (1,540 kg grain + 972 kg peas ≈ 3,567 pd) — a gross field output of about 32,260 pd-equivalent. A crop loss of *L* cuts this gross output by the fraction *L*. The seed is set aside first.
3. Potato field output is 22,600 kg (20,350 kg eating + 2,250 kg seed potatoes), reduced by *L*, then by 20% storage loss.
4. The "other" stream is hit only 60% as hard as the crops (animals and gardens are partly independent of a hail track), flagged as a rough guess.
5. A ration cut of fraction *r* is applied to the village's total need; the potato and "other" streams are eaten first, and the stable stock must cover the rest. This is a simplification: in reality the cut falls unevenly (§6.5.1).

### 26.2 Results

Stable stock in hand on 1 October, in person-days, then the **balance** at the end of the year (surplus is positive; shortfall negative), at each ration level. "kg" is wheat-equivalent at 1.4167 pd per kg.

| Crop loss | Stable stock 1 Oct (pd; days per person) | Potatoes + other (pd) | Balance at **100%** ration | at **85%** (Level 2) | at **70%** (Level 3) | at **55%** (Level 4) |
|---|---|---|---|---|---|---|
| **0%** | 34,085 (341 d) | 10,197 | **+7,782** (= 78 days; the reserve) | +13,257 | +18,732 | +24,207 |
| **25%** | 26,755 (268 d) | 8,001 | **−1,744** (−1,231 kg) | **+3,731** (+2,633 kg) | +9,206 | +14,681 |
| **50%** | 19,425 (194 d) | 5,805 | −11,271 (−7,956 kg) | −5,796 (−4,091 kg) | **−321** (−226 kg) | **+5,154** (+3,638 kg) |
| **75%** | 12,095 (121 d) | 3,609 | −20,797 (−14,680 kg) | −15,322 (−10,815 kg) | −9,847 (−6,950 kg) | −4,372 (−3,086 kg) |

How to read it:
- **A normal year ends with a surplus of about 78 days** — the reserve, untouched. This agrees with §25.1.
- **A 25% loss is survivable on the reserve alone.** At the full ration the year ends 1,744 pd short (about 1,230 kg of wheat); a move to **Level 2 (85%)** closes the gap with 2,600 kg to spare. This is the case Level 2 was designed for.
- **A 50% loss is nearly a Level-3 year with no margin.** At 70% of the planning ration the village *just* breaks even (−321 pd, about 226 kg short — within the error of the model); at 55% it has about 5,150 pd (3,640 kg wheat) left. The village can survive on its own stores only by living for a year at **about 1,680 kcal/day** (Level 3) or less. That is the semi-starvation range of §6.5.1, for twelve months. In practice, it needs **outside help or very cheap extra food** (culling, hunting, fishing, trade) to avoid Level 4. A village with a 50% loss should send its trade parties in October (§10, §23), not in March.
- **A 75% loss cannot be survived without importing food or losing people,** even at 55% (shortfall 3,086 kg wheat). The choices are to receive grain from neighbours, to disperse part of the population to better-supplied kin or neighbouring settlements, or to accept deaths among the weakest. This is the situation the district network exists for; §10.5 warns that a village must not lend below its own Alert-2 line, so the pact has to be written knowing this.

### 26.3 What a 50% loss looks like month by month (70% ration from 1 October)

This is the stable stock the clerk would read off the sheet each month (person-days) if the village goes to Level 3 immediately and holds it to harvest:

| Month start | Stable stock | Burn in the month |
|---|---|---|
| 1 Oct | 19,425 | 1,535 |
| 1 Nov | 17,890 | 1,485 |
| 1 Dec | 16,405 | 1,535 |
| 1 Jan | 14,870 | 1,535 |
| 1 Feb | 13,336 | 1,386 |
| 1 Mar | 11,950 | 1,535 |
| 1 Apr | 10,415 | 1,485 |
| 1 May | 8,930 | **1,874** (potatoes gone; stable carries more) |
| 1 Jun | 7,056 | 1,814 |
| 1 Jul | 5,242 | 1,874 |
| 1 Aug | 3,368 | 1,874 |
| 1 Sep | 1,493 | 1,814 |
| next harvest | **≈ −320** | |

Notice two things. First, **the burn rate rises by about a quarter in May**, because the potatoes (which cover most of the winter) are gone and the stable stock must carry the whole ration. A village that watches only the winter burn will be surprised in May. Second, **the stock is exactly gone at harvest.** There is no room for a single further mishap, which is why §6.5 tells the steward to *start at Level 1 and 2 so as never to reach Level 3.*

### 26.4 Levers, and how much each is worth in a 50%-loss year (rough)

| Lever | Typical size (100 people) | Notes |
|---|---|---|
| Cut horse oats to the minimum for 2 working horses (instead of 4) | saves ~1,200 kg grain ≈ 1,700 pd | Sell or eat the other two (and their hay). Keep teams for spring |
| Cull grain-eating animals early (pigs, hens) | saves their grain; adds one-time meat (§6.3) | Pigs eat 2–3 kg grain/day; count it |
| No brewing, no feeding grain to stock (Alert-1) | a few hundred kg | §6.5 |
| Hunting and fishing | tens to a few hundred person-days | See §28.3: wild game feeds a village for days, not months |
| Grain bought or borrowed from neighbours | the only lever that can close a 2,000–8,000 kg hole | Needs the pact (§10) and a surplus somewhere else |
| Reduced work (§6.5.1, point 2) | 15–20% fewer calories for the people who cut work | Protect planting and seed work |
| Eating some of next year's seed | **No.** | §6.5: seed is never eaten |

**Uncertainty flag:** this is a model with round numbers. The assumptions (80-day reserve, 10% losses, 60% hit on animals and garden, uniform ration cut) are all adjustable on the sheet of §22. Its purpose is to show the *shape* of the problem — in particular that the reserve covers a 25% loss, a 50% loss is a year of hunger, and a 75% loss is a disaster for one village that only a network can absorb — not to predict a number.

---

## 27. The 30-Person Start-Up Band

Many survivors will not begin as a 100-person village. A band of 20–40 has a different arithmetic: **no specialists, no mill, no surplus labour, and no room for error.** This section works out what 30 people need and what they can realistically farm. (Genetic and family issues for small groups: Vol 8 Ch 5. Shelter, water and the first 90 days: Vol 1 Ch 2, Ch 6.)

### 27.1 The band

Example: 15 adults (7 men, 8 women), 3 teens, 4 children 6–12, 4 children under 6, 4 elders. That is 30 people. Adult-equivalents (§4.1): 15 + 3 × 0.6 + 4 × 0.2 + 4 × 0.4 − 1 (late pregnancy/illness) = **18.2 AE**. Capacity: 18.2 × 290 = **5,278 person-days/year**.

Energy: 30 × 2,400 × 365 = **26.3 million kcal/yr** (planning ration; the same 2,400 as §5.1).

### 27.2 Food and land (using the §15 method, scaled per person)

| Item | Calculation | Result |
|---|---|---|
| Potatoes, winter only (net) | 30 × 0.8 kg × 212 days | 5,088 kg |
| Potatoes (gross, +20% loss) | × 1.20 | **6,106 kg** |
| Grain, net (§15.4: 132.45 kg/person/yr) | 30 × 132.45 | 3,974 kg |
| Grain, gross (×1.10 loss × 1.25 reserve + potato-reserve grain) | ≈ 3,974 × 1.375 + 0.25 × 5,088 × 770 ÷ 3,400 × 1.1 | **≈ 5,780 kg** |
| Peas, net (30.1 kg/person/yr) | 30 × 30.1 | 903 kg |
| Peas, gross (×1.375) | | **≈ 1,240 kg** |
| Fat | 30 × 8.3 kg | ≈ 250 kg |

Land (net of seed, as in §15.3): grain 5,780 ÷ 1,390 = **4.2 ha**; potatoes 6,106 ÷ 13,500 = **0.45 ha**; peas 1,240 ÷ 820 = **1.5 ha**. That is **6.1 ha of calorie crops**. Add 33% for fallow/rotation and other crops: **≈ 8 ha**. Add a working team (two horses or oxen: ≈ 2.6 ha of oats and hay, §17) → **≈ 11 ha** under cultivation, plus pasture and about 12 t of hay (≈ 5 ha).

Storage: grain 5,780 ÷ 770 = **7.5 m³**; potatoes 6,106 ÷ 650 = **9.4 m³** of pile (plus aisles and ventilation, §5.4); peas 1,240 ÷ 800 = **1.6 m³**. A single well-made cellar and one bin store are enough, but **still keep two sites** (§1): a locked box of seed in a different building from the main store costs almost nothing.

### 27.3 Labour — the tight spot

Scale §4.2 to 30 people (field work in proportion to land; domestic work per head):

| Job | Basis | Person-days/yr |
|---|---|---|
| Grain and peas (≈ 5.7 ha × 20 pd/ha) | | 113 |
| Potatoes (0.45 ha × ~93 pd/ha) | | 42 |
| Garden (0.15 ha × 600 pd/ha) | | 90 |
| Hay (12 t × 5 pd/t) | | 60 |
| Firewood (8 households × 8 cords × 2.5 pd) | | 160 |
| Livestock (must be at least one person) | | 365 |
| Cooking, water, laundry, child care (96.5 pd per person, as in §4.2) | | 2,895 |
| Butchering, preserving | | 180 |
| Hand milling (3,974 kg ÷ 4 kg/h ÷ 8 h) | | 124 |
| Building, repair, tools, admin | ~30% of the 100-person figure | 900 |
| **Total** | | **≈ 4,930** |

Against 5,278 pd of capacity, that is **93%** — worse than the 90% of the 100-person village, even though the farm is small, because **domestic work does not shrink with the farm** and one person cannot be half a livestock-keeper. A band cannot afford the §4.2 sensitivity test (field work 50% over plan). Three practical rules follow:

1. **Cook and bake communally from day one.** The communal-kitchen saving of §18 (here taken as a 20% cut in cooking/care labour, 2,895 → ~2,316) drops the total to about 4,350 pd, or **82%**. At 30 people there is no case for 8 household stoves.
2. **Grow what the labour allows, not what the table allows.** If the band can only manage 6 ha, plant 6 ha well and make up the rest by hunting, trade and a smaller ration (Level 1) in the first years. A weedy 10 ha is worse than a clean 6.
3. **Do not specialise early.** Everyone does everything; one or two people are "best at" smithing, healing, teaching. The 8% specialist rule of §19.3 applies from about 150 people up. Below that, a specialist is a part-time role: two or three half-days a week.

### 27.4 Rota for a band of 30

The six-group rota of §4.4 is too big. Use **three groups of five** adults/older teens and a standing core (child care, infirmary, livestock, elders). Each group takes the kitchen (K) on two days, wood-and-water (W) on two days, and the field (F) on two days, with Sunday rest:

| Group | Mon | Tue | Wed | Thu | Fri | Sat | Sun |
|---|---|---|---|---|---|---|---|
| 1 | K | W | F | K | W | F | Rest |
| 2 | W | F | K | W | F | K | Rest |
| 3 | F | K | W | F | K | W | Rest |

*Check:* Mon: K=1, W=2, F=3. Tue: K=3, W=1, F=2. Wed: K=2, W=3, F=1. Thu: K=1, W=2, F=3. Fri: K=3, W=1, F=2. Sat: K=2, W=3, F=1. **Every day has exactly one kitchen group, one wood-and-water group and one field group.** That leaves only **five people in the field on any day**, which is why the peak all-hands rules (§4.3) will apply for much of the summer: in seeding, hay and harvest, put the wood-and-water group in the field and let the kitchen be run by the standing core.

### 27.5 Surplus, reserve and risk

A 30-person band with 8 ha can barely produce its year's food, so its reserve is thin. In a 25% crop loss (§26.2 scaled by 0.3) its reserve is the same ~78 days per person, but the 25% loss still leaves a **hole of about 520 pd** (30% of 1,744) at the full ration, about 17 days of food for 30 people. A Level-2 ration (85%) closes it with a small margin; the point is that a band has no second field to fall back on. Its one hail storm is also its whole harvest: it **cannot split fields five kilometres apart** (§6.4). The defences are: (a) plant several small plots across different soils and aspects within walking distance; (b) keep the "famine shelf" of dry peas, dried meat and rendered fat (§6.6) at 15% of annual energy instead of 10%; (c) establish contact with at least one neighbouring settlement in the first summer (§10.7) and agree a seed and grain loan before it is needed; (d) treat hunting, fishing, and the gathering of wild greens and berries as a planned part of the annual calendar, not an emergency.

### 27.6 When the band grows

At about **60–80 people** the arithmetic changes: a mill (hand querns cost ~2.5 pd per 100 kg of grain) starts to pay, a full-time cook/baker pair becomes worthwhile, and the three-person rule of §1 (receive, record, audit) can finally be staffed by different people. Below that, the same person may have to be keeper and clerk — in which case have a **second, unannounced counter** (any other member) check the stock at least once a month and sign the sheet.

---

## 28. The First Winter: Living on Salvage, Wild Food and a Late Crop

§1–§24 assume a village that has already harvested. Many groups will begin *without* a harvest: they will have a store of salvaged food, whatever they can hunt, fish and gather, and a late, small crop (if the start is early enough in the year to plant at all). This section shows how to count and ration that stock. (The first 90 days, hunting and foraging, and shelter are in Vol 1 Ch 2, Ch 5 and Ch 6; the master timeline is in Vol 10 Ch 1.)

### 28.1 Count salvaged food in person-days — and in two kinds

The salvage tally is the Great Count (§6.2) with different rows. Typical energy contents (approximate, from package data; **read labels while labels exist**):

| Item | kcal/kg (approx.) | Person-days per kg (÷ 2,400) | Keeps? |
|---|---|---|---|
| Dry staples (flour, rice, pasta, dry beans, oats) | 3,400–3,600 | 1.4–1.5 | Years if dry and pest-free |
| Cooking oil / shortening | 8,840 | 3.7 | Months to years; rancid oil is a flavour problem, rarely a poison |
| Sugar | 3,870 | 1.6 | Indefinitely if dry |
| Canned meat, fish, vegetables, fruit | 400–1,000 (mixed, with liquid) | 0.2–0.4 | Years beyond the printed date if the can is sound; discard bulging, leaking or deeply rusted cans (Vol 2 Ch 3, Vol 3 Ch 1) |
| Dry milk, instant foods | 3,500–4,900 | 1.5–2.0 | Months to years sealed |
| Salt | — | — | Indefinitely; count in kg (§7.1) |

**Worked example.** A group of 100 finds and secures: 6,000 kg dry staples; 4,000 kg canned goods; 400 kg cooking oil; 500 kg sugar.
- Dry staples: 6,000 × 3,500 = 21.0 M kcal
- Canned (at 700 kcal/kg average): 4,000 × 700 = 2.8 M kcal
- Oil: 400 × 8,840 = 3.54 M kcal
- Sugar: 500 × 3,870 = 1.94 M kcal
- **Total ≈ 29.3 million kcal.**

At the 2,400 kcal planning ration for 100 people (240,000 kcal/day), that is **122 days**. At a prudent 75% ration (1,800 kcal; **Level 2–3**, §6.5) it is **163 days**. A group that finds this much is in a good position for one winter — *if it also begins to grow, hunt and trade.* If it simply eats down the stock, it will have a winter's worth of food and no plan for the spring.

### 28.2 The salvage-year rules

1. **Count first; ration from day one.** Start at 75% of the planning ration and raise it only if the count justifies it. The decision rule is the same as the burn-down line (§6.1), but the line starts at the *salvage total*, not one year.
2. **Separate the stock into "eat now" and "keep".** Eat first what spoils (fresh and frozen foods in the first days — Vol 2 Ch 3; dairy; opened cans), then cans, then the dry staples. **Never eat the seed** — any intact seed packets, seed potatoes, garlic, and grain found are *seed first* (§6.5), counted and kept dry and cold.
3. **Seed is the most valuable salvage there is.** Four packets of garden seed in a cool dry place are worth more than 20 kg of canned food: they are next year's harvest. Vol 2 Ch 1 covers saving seed from what you grow.
4. **Use up the dry staples slowly and plant what you can.** A dry-bean, potato or grain lot that is still viable (germination test, §8.4) may be sown. The time to decide is *spring* (late April–May); in autumn, cure potatoes, store dry staples, and plant garlic and fall-sown grain only where Vol 2 Ch 2 supports it.
5. **Pace the cans.** A can is a one-time energy payment. Spend it in the *hungry gap* (April–July), not in October when cold, hunting and butchering give fresh food.
6. **Record everything on day one,** even on scrap paper (§8): what was found, where, how much, and in whose care (the three-person rule applies from the first day).

### 28.3 How much can wild food really contribute?

Wild food is a *supplement* with a big morale and nutrition value — not a replacement for stores. A reality check, with deliberately generous round numbers:

- One mature deer gives perhaps **60 kg of edible meat**. Lean venison is about **1,100 kcal/kg**, so a deer is about **66,000 kcal** — roughly **a quarter of one day's food for 100 people** (240,000 ÷ 66,000 = 3.6 deer per day).
- **50 deer** in a season (a very successful hunt; and one that must be sustainable, or the deer disappear) = 3.3 million kcal = **about 14 days** of food for 100 people.
- Fish, waterfowl, small game, berries, greens and nuts are *important* for vitamins, fat and morale (Vol 1 Ch 5) but each is worth days, not months, at village scale. **No village in history has fed itself on wild food at scale.** Hunting and gathering societies lived at densities of a few people per 100 km².

**Therefore:** a first-winter group must count wild food as a *bonus* that stretches the salvage by days or weeks, and must treat the salvage plus the first harvest as the real food supply. Protect game from over-hunting (Vol 1 Ch 5, Vol 7 Ch 4) — a depleted district feeds nobody next year.

### 28.4 A late first crop

If the group begins in **late May to mid-June**, it can still plant potatoes (up to about 10 June), early barley (before about 25 May in a normal year), peas, turnips, radishes and hardy greens, and perhaps buckwheat or fast oats where seed exists; the central-Alberta growing season is about 100–110 days (§2), and a late start sacrifices yield. A realistic first-year expectation, **flagged as a guess**: **half or less of the §15 yields**, because of late sowing, unfamiliar ground, weeds, inexperience, poor seed and pests. Plant everything that germinates and treat the first harvest as the seed for year two.

**Planning rule of thumb for the first year:** count the usable food in hand on 1 October (salvage remaining + late harvest + preserved wild food) in person-days, divide by the population to get *days of food*, and compare with the **about 335 days** from 1 October to the next harvest (≈ 1 September). The **ration fraction you can afford = days of food ÷ 335.** Example: 200 days of food ÷ 335 = 60%, which is Level 4 (§6.5) from the first day, so the group's priorities are trade, seed protection and a plan for spring. 270 days ÷ 335 = 81% is about Level 2 (85%). Anything under about 235 days (70%) means the group should expect to lose weight all winter and should consider joining or trading with a better-supplied settlement. State the figure at the first meeting. A group that **starts in October or later** meets this arithmetic at once, with the first spring crop (seeded by 15 May) as its only exit.

---

### 28.5 Checklist for the first month

- [ ] Count the population by age and sex (§5.1)
- [ ] Count all food found; compute person-days (§28.1)
- [ ] Set a ration and post it (§6.5); leaders eat the same
- [ ] Appoint receiver, recorder, auditor (§1, §8)
- [ ] Locate and secure all seed (§8.4); test germination of what you can
- [ ] Find water and a safe latrine site (Vol 1 Ch 1; Vol 3 Ch 2)
- [ ] Fix the first rota — even a crude one (§4.4 or §27.4)
- [ ] Send a courier to the nearest neighbours (§10.7)
- [ ] Start the village log (§9.1) on the first day

---

## 29. Month-by-Month Labour: Why the Annual Average Misleads

§4.2 shows that the village uses about 90% of its capacity over the whole year. That is true and also dangerously reassuring, because **the work is not spread evenly**. This section sketches the monthly demand.

### 29.1 The profile (illustrative)

Assume the monthly shares below for the seasonal jobs of §4.2 (these shares are guesses for central Alberta; replace with your own time records), spread the year-round jobs (cooking, child care, livestock, milling: 10,800 pd) evenly, and compare with capacity (17,700 pd, shared by days in the month). The 3,000 pd of building, repair and admin work is flexible and is left out; it fills the slack.

| Month | Seasonal work (pd) | Year-round work (pd) | Total (pd) | Capacity (pd) | Spare for flex work (pd) | % of capacity used |
|---|---|---|---|---|---|---|
| Jan | 75 | 917 | 992 | 1,503 | 511 | 66% |
| Feb | 75 | 828 | 903 | 1,358 | 454 | 67% |
| Mar | 125 | 917 | 1,042 | 1,503 | 461 | 69% |
| Apr | 103 | 888 | 991 | 1,455 | 464 | 68% |
| May | 194 | 917 | 1,111 | 1,503 | 392 | 74% |
| Jun | 118 | 888 | 1,006 | 1,455 | 449 | 69% |
| Jul | 258 | 917 | 1,175 | 1,503 | 328 | 78% |
| Aug | 285 | 917 | 1,202 | 1,503 | 301 | 80% |
| Sep | 349 | 888 | 1,237 | 1,455 | 218 | **85%** |
| Oct | 293 | 917 | 1,210 | 1,503 | 293 | 81% |
| Nov | 140 | 888 | 1,028 | 1,455 | 427 | 71% |
| Dec | 105 | 917 | 1,022 | 1,503 | 481 | 68% |
| **Year** | **2,120** | **10,800** | **12,920** | **17,700** | **4,780** | **73%** |

(Seasonal work: grain/pulses 380, potatoes 140, garden 300, hay 200, firewood 500, butchering/preserving 600 = 2,120. Together with the year-round jobs (10,800) and the flexible 3,000, the total is 15,920 pd, matching §4.2.)

### 29.2 What the table does and does not say

- On the monthly average, even September uses only about 85% of capacity. **That is the average of a whole month.** The real work arrives in lumps: the 349 pd of September field work does not fall evenly across 30 days; it falls on the **good-weather days**. If 60% of it (about 210 pd) must be done in the two best weeks (14 days), the field crew needs about 15 pd a day on top of the roughly 30 pd a day of year-round work: **about 45 pd a day against a long-run capacity of 48.5 pd a day — about 93%,** before any of the 3,000 flexible person-days of building and repair. During those two weeks, **the flexible work must stop completely** and the kitchen and wood-and-water crews must move to the field (§4.3).
- Similar lumps occur in **late April to mid-May (seeding)** and **the three dry days that make hay**.
- The **quiet months (November–April)** have 450–500 spare pd/month: **this is when building, tool-making, cloth, school, tanning, cutting next year's firewood and repairs get done.** The 3,000 pd of flexible work is mostly a winter job; do not plan it for August.
- A sick or injured crew in a peak fortnight is a much bigger loss than 3 AE would suggest: **cross-train** (§4.4 rotation does this) and keep at least five people who can run a team of horses, five who can mow, and three who can bake.

### 29.3 Using the table

1. Replace the shares with your own after year one (§9.1).
2. Mark the **two or three crunch fortnights** in the calendar in red; no non-essential tasks then.
3. Schedule building, tool-making and cloth for the months with the largest spare column.
4. If a month's total goes above about 90% of capacity (before flex), the plan for that month is wrong: cut tasks, borrow labour from a neighbouring village (§10.3 item 5) or move the work to a quieter month.

---

## 30. Household Labour Credit and a Sliding-Scale Share

§4.5 keeps a labour ledger and §20 sets a flat cooperative share. Real villages have households of very different size and strength, and a flat rule is unfair to a widow with five small children. This section gives a simple, written method; whether to use it is a village decision (Vol 8 Ch 1).

### 30.1 The obligation

Each household owes labour in proportion to its adult-equivalents (§4.1):

> household obligation (days/yr) = household AE × 290

**Three example households (from the 100-person village):**

| Household | Members | AE | Consumers | Dependency ratio (consumers ÷ AE) | Obligation (days/yr) |
|---|---|---|---|---|---|
| A | 2 adults, 2 children (8, 10) | 2 + 0.4 = 2.4 | 4 | 1.67 | 696 |
| B | 1 adult, 1 elder (0.4), 3 children under 8 | 1 + 0.4 = 1.4 | 5 | 3.57 | 406 |
| C | 3 adults, 1 teen (0.6) | 3.6 | 4 | 1.11 | 1,044 |

The village average dependency ratio is 100 ÷ 61 ≈ **1.64**. Household B carries more than twice that. Household C has fewer mouths per worker than average.

### 30.2 Credit and debt

At the end of the year (or each quarter) the clerk compares days actually worked (from the ledger, §4.5) with the obligation:

| Household | Days worked | Credit (+) or debt (−) | As % of obligation |
|---|---|---|---|
| A | 650 | −46 | −6.6% |
| B | 410 | +4 | +1.0% |
| C | 1,120 | +76 | +7.3% |

**Rules:**
- A debt below **10% of the obligation** is repaid by working extra in the next quarter (a day for a day, §4.4); nothing more is needed.
- A debt above 10%, or any debt that grows for **two quarters in a row,** goes to the stepped response of §21.3.
- A **credit** is not a prize; it is stored. Credit may be spent on a rest week, traded to another household for a debt (record on a split tally, §8.5), or paid back as a food credit from the cooperative share (**1 work-day ≈ 0.7 kg wheat-equivalent**, the labourer's own food, §10.4).
- **Credits and debts never carry past two years;** otherwise old debts become a grievance. The January meeting writes the slate clean, except for any open breach case.
- **Illness, pregnancy, injury, and childbirth** are exempted by the health lead (§4.5), not the foreman; days exempted are removed from the obligation, not counted as debt.

### 30.3 A sliding-scale share (one possible design)

A flat share (say 22%) takes the same fraction from a household of ten that has two workers as from a household of three with three workers. One simple alternative is to vary the rate with the dependency ratio:

> household rate = base rate − 1 point for each 0.2 that the household's dependency ratio exceeds the village average, **to a maximum reduction of 5 points**; and + 1 point for each 0.2 below the average, **to a maximum increase of 5 points.**

With a base rate of 22% (§25.2) and the average ratio of 1.64:

| Household | Dependency ratio | Difference from 1.64 | Rate |
|---|---|---|---|
| A | 1.67 | +0.03 (within 0.2) | 22% |
| B | 3.57 | +1.93 | 22 − 5 (capped) = **17%** |
| C | 1.11 | −0.53 | 22 + 2 (0.53 ÷ 0.2 = 2.65, rounded down) = **24%** |

*Why cap it:* an unlimited sliding scale would make it profitable to have large households or to hide production. The 5-point cap keeps the system a modest redistribution, the rest of the help going through the relief fund (§20.3 rule 5). **Revenue check:** the sliding scale should raise about the same total as the flat rate (the sum of rates times harvests across the village); if the clerk finds it raises less than 95% of the flat-rate total, nudge the base rate up and say so in the meeting.

*Flagged:* the numbers (1 point per 0.2, a 5-point cap) are a starting design, not a historical standard. Choose them at a village meeting by two-thirds vote (§9.3), try them for one year, and review (§9.3, last bullet).

### 30.4 Household credit sheet

```
HOUSEHOLD LABOUR CREDIT — Year: ______   Quarter: Q1 / Q2 / Q3 / Q4
Household (head): _____________  Members (AE each): ______________________
Household AE total: ______  Obligation (AE × 290, pro-rated for the quarter): ______ days
Exemptions approved by health lead (days): ______  Adjusted obligation: ______ days
Days worked (from ledger, signed by foreman): ______
Credit (+) / Debt (−): ______   % of obligation: ______
Carried over from previous quarter: ______    Running total: ______
Action:  [ ] none   [ ] swap duties   [ ] private talk (§21.3 step 1)   [ ] written account (step 2)
Clerk: ______   Household head: ______   Witness: ______
```

---

## 31. Cross-Reference Check, Uncertainties and the Pass-3 Log

### 31.1 Cross-references verified in this pass

The book's chapter list was checked against the references in §1–§30. These chapters exist in the project and match the use made of them: Vol 1 Ch 1–6 (water; shelter; fire, heat, light; first aid; foraging/hunting/fishing; navigation and the first 90 days); Vol 2 Ch 1–6; Vol 3 Ch 1–6 (infection and hygiene; sanitation; herbal medicine; childbirth and child care; dentistry/surgery/chronic illness; mental health and morale); Vol 4 Ch 1 (hand tools); Vol 5 Ch 1, Ch 2, Ch 5 (water/wind power; fuel, charcoal, heating; transportation); Vol 6 Ch 4–6 (wells/pumps/irrigation; roads, bridges, fences, mills; settlement planning and fire safety); Vol 7 Ch 1, 4, 5, 6 (mathematics and measurement; biology/ecology; earth science, weather, calendar; literacy, education, records); Vol 8 Ch 1–6; Vol 9 Ch 5 (mechanised farming); Vol 10 Ch 1 and Ch 4 (master timeline; troubleshooting decision trees). New cross-references in this addendum: Vol 8 Ch 5 (small-group genetics, §27); Vol 1 Ch 2, Ch 5, Ch 6 and Vol 10 Ch 1 (first-winter, §28); Vol 8 Ch 1 (governance of the sliding scale, §30).

**Not re-verified (content not re-read this pass):** the exact kcal figure Vol 2 Ch 4 uses per adult-year (§5.1 flags this); whether Vol 2 Ch 3 gives the same storage-moisture limits as §5.4 does; whether Vol 3 gives the same MUAC thresholds. A reader who finds a disagreement should treat the more detailed chapter (the one dealing with that subject) as the authority and correct this chapter.

### 31.2 Items still to verify locally (additions to §14)

- The 80-day reserve and 10% storage-loss rate (§25.1, §26): measure your own losses for a year.
- The 60% "animals and garden are hit less" assumption in the crop-loss simulation (§26.1).
- The monthly shares in the labour profile (§29.1): these are guesses; time yourselves.
- Salvaged-food energy values (§28.1): read the package labels while they exist.
- Venison edible-meat and energy figures (§28.3): typical values only; a lean carcass varies widely with the animal's condition and season.
- The late-planting dates in §28.4: they come from general prairie practice and are to be checked against your own frost log.
- The sliding-scale parameters in §30.3.

### 31.3 Revision pass 3

**Date of pass:** 2 December 2026.

**Verified by script (all correct):** the 226,000 kcal/day total; the 15,920 pd labour total and the 90%, 93% and 96% sensitivity figures; storage volumes; the §6.2 Great Count (37,998 pd; 76-day shortfall; 5,365 kg; 321-day and 197-day intervals); the §6.5.1 protected-group arithmetic; the whole of §15 (16,960; 20,350; 462; 960; 19,429 kg; 14.0, 1.5 and 5.4 ha); the §15.4 diet (2,400 kcal in each season; 132.45 kg grain; 30.1 kg peas); §17 land and labour figures; the §19 scaling and mill comparison; the §20.2 communal need (7,040 kg); the §23 salt-trip example; the §7.2 salt reorder level.

**Errors and weaknesses found:**
1. The §15 reserve is 80 days, not the 91 promised by §1 (§25.1).
2. The §20.2 cooperative-share denominator omitted seed and horse oats; corrected share ≈ 21% of the whole harvest (§25.2).
3. §17.1 and §17.5 disagree on the working days of a horse (200 vs 110); 600 kg of oats is a cautious ceiling (§25.3).
4. §6.5.1 mixes two rations for pregnant/nursing women; the conclusion holds (§25.4).

**New material added:** §26 crop-loss simulation (25/50/75% loss against four ration levels, with a monthly burn-down and a table of levers); §27 the 30-person start-up band (food, land, storage, labour at 93%, a three-group rota checked day by day, risk and growth); §28 the first winter on salvage, wild food and a late crop (energy table, worked 122-day example, the venison reality check, late-planting rules, a first-month checklist); §29 a month-by-month labour profile and the crunch-fortnight rule; §30 household labour credit and an optional sliding-scale share, with a fillable sheet; §31 cross-reference check and uncertainties.

**Candidate improvements for pass 4:** a worked example of splitting the pooled reserve across three wards (§19.5); a worked communal-kitchen time study to replace the order-of-magnitude saving in §18; a section on the logistics of the first spring (seed distribution day, field allocation); and a single-page "steward's year" wall chart that merges the calendar of §3, the burn-down of §6.1 and the labour peaks of §29.
