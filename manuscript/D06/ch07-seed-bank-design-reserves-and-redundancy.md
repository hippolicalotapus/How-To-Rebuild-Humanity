# D06 Chapter 7: Seed bank design, reserves and redundancy

Volume D06, Advanced agriculture, genetics and seed preservation. Arithmetic re-run in code: `manuscript/D06/calc/ch07_calc.py`, output `ch07_calc.out.txt` ("script section n" below refers to its numbered blocks). Numbers marked `[UNVERIFIED]` are collected in section 15. Not field tested: no seed bank was built in writing this chapter, and the arithmetic has not been re-run by a second person.

Sources: the reserve-sizing and failed-season run material of the A02 seed-saving draft (`development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md`, section 8.8 and its Table 10); the seed-budget rules of the central Alberta library Vol 2 Ch 2 section 3.3 (seed first, a second reserve in another building, never eat the seed pile); the seed-for-next-year sums of C10 ch 3 section 6; and the viability, germination-test and population-size results of D06 ch 1, 2 and 3. The A02 grain-and-root storage draft was not re-read, so bin sizes use assumed bulk densities. Room, fire, flood and rodent details are from general knowledge; no source was opened. Check each on your own building.

Region: central Alberta (about 53 degrees N, winters to about minus 35 degrees C) [UNVERIFIED]. The design needs no freezer and no mains power.

## Purpose and when to use this chapter

A seed bank is a place, a set of containers, a register and a set of rules. Its job is one sentence: **after any one bad event, the community can still sow every variety it cares about.** Bad events are a failed harvest, fire, flood, rodents, theft, a hungry winter, a lost notebook and a keeper who dies. This chapter turns the sentence into numbers: how much seed to hold, in what, in how many places, who may open it, how often to renew it, and how to know it is working. Ch 1 told you how to dry, seal and age-predict seed; ch 2 how to test it; ch 3 how many plants to regrow. This chapter ties them into a system and does not repeat their methods.

If you have one hour: read sections 1, 3 and 4, set up two sites and write down the seed-is-not-food rule. If you have a season: size the reserve (section 5), build the register (section 8) and run the first renewal list (section 9).

## 1. Safety warnings first

1. **Seed is not food. This is the first rule of the bank.** Starving communities have eaten their seed and had no next year (Vol 2 Ch 2 section 3.3 rule 3). Agree the rule in writing while people are not hungry (A08). A two-sowing wheat reserve for 100 people would feed them about 24 days if eaten, and would produce about 72 days of food if sown and harvested at 6-fold (script section 7; 6-fold is an assumption [UNVERIFIED]). Eating it is a poor trade even on cold arithmetic.
2. **Treated seed is poison.** Dressed seed (usually dyed pink, red or blue) must never be eaten or fed to animals. Store it apart, labelled, in another room (A03, D03, D02). Do not bank treated seed unless you can say what the treatment is.
3. **Mould, ergot and mycotoxins.** Seed that smells musty, has grey-green or black dust, or shows purple-black ergot bodies is a hazard, not a lot. Open a bad container outdoors, wear a cloth mask, do not feed it to animals, and burn or bury it (ch 1 section 1; A03).
4. **No poison baits in the store.** Use exclusion and traps first (section 7). A poisoned mouse in a jar is a contamination.
5. **Fire.** No stove, lamp, candle or heater in the seed room, and no drying on a stove. Keep chaff and flour dust swept: grain dust burns fast and can explode in air [UNVERIFIED].
6. **Cold to warm.** Seed from a freezing building sweats in a warm room. Bring sealed containers in unopened and let them reach room temperature first (ch 1 section 11).
7. **Keys and records are life-critical.** One key, one keeper and one notebook is one accident from total loss (section 10).
8. **Shelves.** Pails of grain weigh hundreds of kilograms; anchor shelving and never climb it (A06).

## 2. Prerequisites and cross-references

- D06 ch 1 (moisture, sealing, the viability equation and storage-life table), ch 2 (germination test, test schedule, lot record sheet), ch 3 (regrowth plant numbers, founder lots), ch 4 and 5 (what a lot is; why hybrids and mixtures are not single accessions), ch 6 section 10 (living collections and the clone register), ch 9 (pests, grain-store pest control), ch 11 (balances, sieves, tins, wax).
- A02: Vol 2 Ch 1 section 7, Vol 2 Ch 2 section 3.3 (working seed rules); A02 seed-saving draft section 8.8 (folded in here).
- C10 (Ecological and Agricultural Collapse): ch 3 section 6 (seed for next year, 17 per cent of the cereal crop in its example); ch 2 (first season after a failure). The C10 plan lists a ch 4 on seed keeping and a community seed bank; its text was not available to this run, so no figure here comes from it.
- A08 (who holds keys, who may withdraw, how the rule is changed); A06 (building, shelves); A04 (tins, wax); A03 and D03 (poisoning); A07 ch 1, 2, 4 (balance, percentages, binomial arithmetic); B01 to B11 (regional cold, damp and flood).

## 3. Principles: what a seed bank must survive

Three rules carry the design, in the order to defend them.

1. **Two sites at least.** A single building can burn, flood, be robbed or be locked by one death. Keep a full set of every important lot in a second building, far enough away that one fire, one flood and one key cannot reach both (Vol 2 Ch 2 section 3.3 rule 2).
2. **A reserve of seasons, not of kilograms.** Size it by how many failed seasons in a row you will cover (section 5). The unit is a **sowing**: the seed to plant the whole planned area of one crop once.
3. **Aged seed is not a reserve.** A reserve is only as long as the life of its seed in its store. Always state the store with the years (section 5.3).

**Why the arithmetic is strict.** Cereals multiply only 6 to 10 times in a hand-farmed year (Vol 2 Ch 2 section 3.3). One sowing is 1/m of one harvest at m-fold yield: 12.5 per cent at 8-fold, 16.7 per cent at 6-fold [UNVERIFIED]. A two-sowing reserve takes a quarter to a third of a harvest from the people, so the community must choose its size on purpose.

**Three kinds of redundancy.** Of copies (same lot in two places); of kinds (several crops and varieties, C10 ch 1); of knowledge (register and test records copied by hand into different buildings).

**What a bank does not do.** It does not keep seed for ever (ch 1), keep a variety true if regrown carelessly (ch 3, 4), or replace the living field, which is also a store.

## 4. Redundancy arithmetic: how many sites

**Both lost over the years.** Let p be the chance in one year that one site loses its seed. The chance a given site is lost at least once in 20 years is 1 minus (1 minus p) to the power 20; with k independent sites that are never rebuilt, the chance every one is lost at some time in the 20 years is that figure to the power k (script section 5). At assumed values of p [UNVERIFIED]:

| Annual loss chance per site | One site, 20 y | Two sites | Three sites |
|---|---|---|---|
| 0.5 per cent | 9.5 per cent | 0.91 per cent | 0.09 per cent |
| 2 per cent | 33.2 per cent | 11.0 per cent | 3.7 per cent |
| 5 per cent | 64.2 per cent | 41.2 per cent | 26.4 per cent |

A second site helps greatly only if p is small; at 5 per cent a year, fix the store (sections 6 and 7). The 20-year horizon is a planning horizon, not a forecast.

**Repair beats copying.** The table assumes a lost site stays lost. If both sites are checked yearly and a lost copy rebuilt from the survivor within the year, ruin needs both to fail in the same year: at p = 2 per cent, 0.04 per cent a year, 0.8 per cent over 20 years (script section 5). Do both: second site and yearly check.

**Common causes break the multiplication.** One fire across a farmyard, one mislabelled batch, one flood, mice carried between stores in a sack: these hit both sites. With a common-cause chance c per year added to p = 2 per cent, c = 0.2 per cent raises the 20-year chance of losing everything from 0.8 to 4.7 per cent, and c = 1 per cent raises it to 18.9 per cent (script section 5). **Separate the sites on every shared cause you can name:** separate roofs, walls and chimneys, 100 m or more apart or on different farms [UNVERIFIED], separate keepers, keys and register copies.

**How much protection for what.** Three classes keep effort in proportion (reserve counts are planning values [UNVERIFIED]):

| Class | What | Copies | Reserve |
|---|---|---|---|
| A: staples | main cereals, peas, potato and garlic stock | 2 sites, 3 if possible | 2 sowings in the better store, 1 in the other |
| B: supporting | vegetables, oil and fibre crops, forage legumes | 2 sites | 1 sowing, or a packet per site from a regrowth |
| C: rare and local | landraces, old and one-packet lots | 2 sites, small packets | what the lot allows; grow out first (ch 3) |

## 5. Reserve sizing against failed seasons

### 5.1 One sowing and its cost

Take the C10 ch 3 example: 6.3 ha of wheat at 125 kg per hectare, crop 6,011.8 kg. One sowing is 6.3 x 125 = 787.5 kg. C10 adds a 1.3 safety factor (1,024 kg, 17 per cent of the crop) [UNVERIFIED]; for a reserve use the plain 787.5 kg and correct for germination (ch 2 section 9): at 95 per cent germination hold 829 kg, at 85 per cent 926 kg, at 70 per cent 1,125 kg (script section 1). If germination is low, fresh seed is the fix, not more kilograms. A reserve of j sowings costs j x 787.5 / 6,011.8 of one harvest: 13.1 per cent for j = 1, 26.2 per cent for j = 2, 39.3 per cent for j = 3.

### 5.2 How often a run of failed seasons happens

Treat each season as failing independently with chance q (no crop worth keeping seed from). The chance in Y years of at least one run of j failures in a row is found by stepping through the years and tracking the current run length (script section 2); it agrees with a 200,000-season Monte Carlo to 0.1 percentage point in the case checked.

Table 1. Chance in 20 years of at least one run of j failed seasons in a row.

| q per season | j = 1 | j = 2 | j = 3 | j = 4 |
|---|---|---|---|---|
| 0.03 | 45.6 per cent | 1.7 per cent | 0.05 per cent | 0.00 per cent |
| 0.10 | 87.8 per cent | 16.1 per cent | 1.6 per cent | 0.15 per cent |
| 0.20 | 98.9 per cent | 48.8 per cent | 11.2 per cent | 2.2 per cent |
| 0.21 | 99.1 per cent | 52.0 per cent | 12.8 per cent | 2.6 per cent |

The q = 0.03 and q = 0.21 values come from the A02 crop-calendar draft (chance nothing matures, with barley and wheat mixed on two lots, and wheat alone); they belong to an illustrative simulated climate there, not to measurement. Vol 2 Ch 2 plans one poor year in five, but a poor year is not a total failure, so q = 0.20 is pessimistic. Use Table 1 as an arithmetic lookup.

**Reading it for reserves.** A reserve of j sowings is overrun only by a run of j + 1 failures: the failed season used normal stock and each following season draws one reserve sowing. Read one column to the right (20-year chances, script section 2):

| q | 1 sowing overrun | 2 sowings | 3 sowings |
|---|---|---|---|
| 0.03 | 1.7 per cent | 0.05 per cent | under 0.01 per cent |
| 0.10 | 16.1 per cent | 1.6 per cent | 0.15 per cent |
| 0.21 | 52.0 per cent | 12.8 per cent | 2.6 per cent |

Decision rule: **for a staple hold two sowings where q is thought to be 10 per cent or more, one where q is about 3 per cent.** At q = 0.21 even three sowings leave 2.6 per cent; there the answer is more kinds and more sites, not only more seed.

### 5.3 The reserve must survive the wait

A reserve of j sowings may be used after up to j + 1 years, so its seed must stay good that long. Using the ch 1 wheat constants (years from 99 to 85 per cent germination, set B to set A, script section 3):

| Store | Years to 85 per cent | j = 1 (2 y) | j = 2 (3 y) | j = 3 (4 y) |
|---|---|---|---|---|
| heated house, 12 per cent, 20 C | 0.6 to 1.3 | no | no | no |
| unheated shed, 0 C mean, 14 per cent | 1.8 to 4.5 | set A only | set A only | set A only |
| cool cellar, 12 per cent, 5 C | 2.9 to 6.5 | yes | set A only | set A only |
| sealed jar, 10 per cent, 5 C | 8.5 to 16.6 | yes | yes | yes |
| freezer, 12 per cent, minus 18 C | 12.1 to 29.9 | yes | yes | yes |

The two constant sets are secondary-source figures for wheat and differ by 1.7 to 2.8 times (ch 1 section 10); other crops are [UNVERIFIED]. Plan on set B. **State the store with the years:** "two sowings in sealed 10 per cent jars at 5 C" is a statement; "two years of seed" is not.

### 5.4 Reserve by kind of seed

Dry seed goes in jars or pails (section 6). Potatoes, garlic, Jerusalem artichoke, rhubarb and cuttings are living tissue: the reserve is a second planting at each site (ch 6 sections 8 and 10). Short-lived seed (onion, leek, parsnip, carrot [UNVERIFIED]) is regrown every two to three years. Recalcitrant seed (oak, chestnut) cannot be dried; keep living trees (ch 1 section 3).

## 6. Rooms, containers and sealing

### 6.1 The room

In order of importance: cool, dry, dark, rodent-proof, fire-resistant, locked and reachable in winter. An unheated frost-free cellar or north room holds 0 to 5 C through much of a winter in central Alberta [UNVERIFIED; ch 1 section 11]. Options: a **cellar** with concrete or earth floor and screened vents (also best for potatoes and garlic); a **north room** away from any stove; a **winter-frozen outbuilding** (only for seed dried below about 12 to 14 per cent moisture [threshold UNVERIFIED], containers brought in unopened); a half-buried stone or concrete store. Do not put the bank in the same building as a stove, forge, fuel or animal pen; keep seed 30 cm from an outside wall that weeps in a thaw.

### 6.2 Containers

| Container | Use | Notes |
|---|---|---|
| Glass jar with gasket lid, 0.5 to 1 L | small and rare lots | breakable; ceramic jar with wax seal (CERAMICS-001/-002) is a substitute |
| Metal tin, lid waxed along the joint | mid lots | rodent-proof; rusts if damp |
| Food-grade plastic pail with gasket lid, 20 L | staples, about 13 kg wheat at 85 per cent fill and 770 kg per m3 [UNVERIFIED] | light and stackable; determined rats chew plastic |
| Foil or heavy bag inside a rigid container | small lots | a bag alone is not rodent-proof |
| Desiccant in a cloth bag, apart from the seed | extra drying | ch 1 section 8 |

**Steps for a lot into the bank.**

1. Dry to the ch 1 target and record the figure and method. Test germination (ch 2). A lot without a test is not banked.
2. Cool the seed to room temperature before sealing so no water condenses inside.
3. Fill to within 2 cm of the lid. The jar's air is small; opening the jar is what moves moisture (ch 1 section 11).
4. Seal with gasket and clamp, or wax along the whole joint.
5. Label inside and outside: crop, variety, lot number, harvest year, moisture, germination and date, site.
6. Shelve off the floor and away from the wall, in the cool end.
7. Send an identical container to the second site under the same lot number.
8. Enter it in the register the same day (section 8).

### 6.3 What the reserve costs in space

One sowing of wheat (787.5 kg) is about 61 pails. Two sowings at each of two sites is 3,150 kg, 4.1 m3, about 241 pails (peas, at an assumed 300 kg per hectare on 1.5 ha and 780 kg per m3 [UNVERIFIED]: about 136). Stacked two high on two tiers that is about 6.6 m2 of footprint, 13 m2 with aisles (script section 8). Three hundred small accessions at three jars each is 900 jars, about 2.3 m2 on four tiers. A staples bank is a room, not a cupboard, and 3.15 tonnes on shelves must be designed for (A06).

### 6.4 Layout

Zone A near the door: working stock and test lots. Zone B, cool wall: sealed reserve pails. Zone C, coldest corner: rare and oldest lots. Zone D, apart: treated seed and tools. Put a table, a light, a sand bucket, a thermometer and a hygrometer by the door. Number every shelf and position ("site 2, shelf C3, jar 14") with paint or carving, since paper falls off in damp. Heavy pails at floor level. If summer humidity exceeds about 65 per cent use only sealed jars and tins [UNVERIFIED].

## 7. Protection: fire, flood, rodents, insects, theft

**Fire.** The second site is the main protection. Build of stone, concrete or earth; keep thatch and loose wood out; sealed glass and metal in a closed stone room survive better than in a wooden shed [UNVERIFIED]. No flame inside; never store fuel, oil, straw or hay in the building; sand and a wet sack at the door (A01).

**Flood and meltwater.** Put the floor above the highest meltwater or rain level on record; ask the oldest residents and look for tide-marks. Shelve at least 15 to 30 cm above the floor [UNVERIFIED]. Do not build in a low spot or beside a slough; a flooded root cellar is the common way a seed bank is lost. A floor sump with a cover helps; do not rely on a pump without power.

**Rodents.** A plastic jar or cloth bag is no barrier.

- Seal every gap larger than about 6 mm with metal, cement, stone or hard mesh [UNVERIFIED]; screen vents; sheathe the door foot in metal.
- Keep seed in glass, ceramic, metal or heavy rigid plastic, never cloth or paper bags on open shelves.
- Shelves on legs with metal collars, away from walls; no spilt grain or straw nests.
- Use traps and check them; cats help [UNVERIFIED]. No poison near seed (section 1, rule 4).

**Insects.** Weevils and grain moths breed in warm rooms; cold below about 5 C slows most [UNVERIFIED]. Quarantine an infested lot in a sealed container outside the bank (ch 9).

**Theft and tampering.** Two locks, or a lock and a seal; a wax or paper seal on each pail lid shows opening [UNVERIFIED]; weigh a sample pail at each inventory.

## 8. The accession register

An accession is one lot of one variety. The register is a book with one line per accession and one per container; it extends the ch 2 lot sheet.

| Field | Example |
|---|---|
| Accession number (crop letter, year, serial; never reused) | W-2026-03 |
| Crop, variety, source | spring wheat, local landrace, Smith farm |
| Harvest year, parent plants (ch 3) | 2026; 60 plants |
| Moisture and method | 10 per cent, oven-dried |
| Germination, date, n | 94 per cent, 12 Nov 2026, n = 400 |
| Quantity, containers, sites | 14 kg, 1 pail, site 1 shelf B2; copy site 2 |
| Class (A, B, C) | A |
| Next test, next regrowth due | Nov 2027; 2030 |
| Deposits and withdrawals | date, quantity, two signatures, reason |
| Remarks | quarantine, ergot, treated |

Rules: number the accession on both containers and the register. Keep **two copies of the register in two buildings**, the second hand-written and signed within a week of any change. Never erase; strike through and add a dated note. At each annual inventory count containers against the register. Every withdrawal has a signed line; an unsigned withdrawal is a theft until shown otherwise. Keep the book in a tin or oilcloth. Inspecting 300 accessions at about 5 minutes each is about 25 hours (script section 10; assumed time): plan it as a two-person job over several days.

## 9. Regeneration (renewal) schedule

Seed ages and must be regrown before it falls below a usable germination. **The interval:** regrow at 80 per cent of the predicted time to 85 per cent germination (set B, wheat only, script section 3) [85 per cent floor and 20 per cent margin UNVERIFIED]:

| Store | Years to 85 per cent (set B) | Renewal interval |
|---|---|---|
| cool cellar, 12 per cent, 5 C | 2.9 | about 2.3 years |
| sealed jar, 10 per cent, 5 C | 8.5 | about 6.8 years |
| freezer, 12 per cent, minus 18 C | 12.1 | about 9.6 years |

Correct with the actual ch 2 tests: if a lot falls faster than predicted shorten its interval; do not lengthen one without two tests.

**Workload.** Regrowths per year is accessions divided by interval (script section 4):

| Accessions | 3-year interval | 5-year | 8-year | 12-year |
|---|---|---|---|---|
| 60 | 20 per year | 12 | 7.5 | 5 |
| 150 | 50 | 30 | 18.8 | 12.5 |
| 300 | 100 | 60 | 37.5 | 25 |

A community with 150 accessions in 10 per cent, 5 C jars (about a 7-year interval) regrows about 21 lots a year of 30 to 60 plants each (ch 3 section 8). Keep only as many accessions as will actually be regrown.

**Seed an accession must hold.** Ch 2's schedule (100 seeds at harvest, 200 at each test in years 1, 2, 3, 5 and 8 [intervals UNVERIFIED]) uses about 1,100 seeds over 8 years. A regrowth of 30 plants at 85 per cent germination sows 36 seeds, 60 plants sows 71 (script section 4). With the ch 2 rule of 400 for testing plus 500 reserve, an accession needs about 1,640 to 1,670 seeds over 8 years; a packet under about 900 seeds must be grown out first (ch 2 section 11, ch 3 section 11).

**Regrowth steps.**

1. List the due lots from the register (due year, lowest germination first, then rare lines).
2. Test each lot (ch 2); regrow from the best portion, with a larger sowing if germination is low.
3. Sow a regeneration plot at the ch 3 numbers and isolation for the crop.
4. Select as little as possible: a bank maintains, it does not improve (ch 4).
5. Harvest, dry, test, seal, label with a new accession number linked to the parent.
6. Send a duplicate to the second site; update both registers.
7. Retire the old lot only after the new lot has a passing test and is sealed at both sites.

Clonal crops (ch 6) are renewed each season by replanting and go on the same list with their own interval.

## 10. Who holds keys: custody and withdrawal

The bank is a shared trust: nobody should take seed alone and nobody should be unable to reach it in an emergency. With n holders of whom k must be present, each unavailable on the day with chance u = 10 per cent and acting against the rule with chance d = 2 per cent [both assumed, UNVERIFIED] (script section 6):

| Scheme | Access when needed | k holders defect together |
|---|---|---|
| 1 holder | 90.0 per cent | 2.0 per cent |
| 2 holders, both needed | 81.0 per cent | 0.04 per cent |
| 3 holders, 2 needed | 97.2 per cent | 0.12 per cent |
| 3 holders, all needed | 72.9 per cent | 0.001 per cent |
| 5 holders, 3 needed | 99.1 per cent | 0.008 per cent |
| 5 holders, 2 needed | 99.95 per cent | 0.38 per cent |

A single keeper fails one time in ten and robs the bank one time in fifty. Two keepers who must both come is worse than one for access. **Three holders with two needed** is a good small-community balance; five with three suits a larger group. Independence fails if the holders are kin or under the same pressure: pick them from different households.

**Rules (adapt in A08).**

1. Three keepers per site, two present to open; separate keys or locks.
2. Keepers are chosen by the community for a stated term; handover includes the register and keys.
3. Withdrawals are for sowing, the regrowth schedule or a stated emergency elsewhere in the community; two signatures; the quantity is replaced from harvest.
4. **Never withdrawn for food.** Only a full community meeting can change this (A08).
5. Sharing with another community is by a copy of the lot, never the last copy; tell the receiver the test result and disease record (ch 9).
6. The second site has its own keepers, not the first site's.
7. Keys are not kept in the bank; the register says who holds each.
8. Post the rules on a board inside the bank and in the register.

## 11. Step-by-step: setting up and running the bank

**Year 0.** Choose crops, classes and the number of accessions the community will regrow (section 9). Choose two sites 100 m or more apart. Repair the rooms: seal gaps, fit locks, anchor shelves, add thermometer and hygrometer. Have the community agree the seed-is-not-food and key rules. Prepare the register and labels. Train three keepers per site.

**Autumn.** Dry, test, seal, label and register new lots; carry duplicates to the other site; set each class's reserve by section 5; replace the oldest reserve with fresh seed and sow the old reserve if it still tests well (Vol 2 Ch 2 section 3.3 rule 5).

**Winter.** Inventory both sites and sign; run the tests due (ch 2 section 11); draw up the renewal list.

**Spring.** Withdraw sowing seed by the signature rule; sow the regeneration plots; leave the reserve intact.

**After a bad event.** Record it, find surviving copies, test them, re-copy within the year, and fix the siting that failed.

## 12. Standard, constrained and emergency variants

- **Standard.** Two sites at 0 to 5 C, sealed pails and jars, two register copies, annual inventory, three keepers with a two-key rule.
- **Constrained.** Two households as the two sites; sealed glass and tins in the coolest dry rooms; a hand-copied register; two keepers; renew every two to three years in a warm house.
- **Emergency or last resort.** One site, no power: seal key lots in glass or glazed ceramic, put a duplicate of every staple in a neighbour's house, sow a share each year (ch 1 section 14). With no safe store, grow every important variety out each season and share seed among households (ch 6 section 10).

## 13. Failure modes and troubleshooting

| Failure | Cause | Remedy |
|---|---|---|
| Whole reserve lost to one event | single site, shared cause | second site now; separate every shared cause (section 4) |
| Reserve dead when needed | store too warm, seed sealed wet, reserve older than the store allows | state store and years; test; shorten interval |
| Mould in the jar | sealed above target moisture; opened in damp | discard safely (section 1); redry future lots |
| Mice in the room | gaps, open bags, scraps | seal gaps; metal and glass; traps; clean |
| Register lost | one copy | second copy at the other site; rebuild from container labels |
| Seed eaten in a hungry winter | no agreed rule; keepers overruled | rule in advance, two-key lock, community meeting |
| Variety drifted after regrowth | too few parents, crossing, selection | ch 3 and 4 numbers; isolation; keep the old lot until the new is checked |
| Treated seed in the bank | accepted unchecked | quarantine; label; never eat |

## 14. Quick-reference table and figure list

| Item | Rule or figure |
|---|---|
| Purpose | after any one bad event, every important variety can still be sown |
| Seed is not food | agreed in advance; two signatures on any withdrawal |
| Sites | at least 2, separate buildings and keepers, 100 m or more apart [UNVERIFIED] |
| Reserve unit | one sowing = area x rate / germination |
| Reserve size | 1 sowing at q 3 per cent; 2 at q 10 per cent or more; add kinds and sites at q 21 per cent |
| Overrun (20 y, q 10 per cent) | 1 sowing 16 per cent; 2 sowings 1.6 per cent; 3 sowings 0.15 per cent |
| Cost | j sowings = j/m of a harvest per year held; 25 per cent for 2 at 8-fold |
| State the store | sealed 10 per cent jar at 5 C: about 8.5 years or more (wheat, ch 1) |
| Gaps | seal anything larger than about 6 mm [UNVERIFIED] |
| Containers | glass, tin or heavy plastic with gasket, within 2 cm of the lid, labelled in and out |
| Register | two copies, two buildings, never erased, annual inventory |
| Renewal | 80 per cent of predicted time to 85 per cent germination |
| Keys | 3 holders, 2 needed, separate households |

Figures: D06-F43 two-site plan with shared hazards; F44 seed room zones; F45 chance of losing every copy (section 4); F46 reserve overrun against q (section 5.2); F47 years to 85 per cent germination by store (section 5.3); F48 sealing and labelling; F49 rodent exclusion; F50 register page; F51 regrowths per year; F52 key-holder rules board.

## 15. Sources and [UNVERIFIED] items

Sources:

- A02 seed-saving draft section 8.8 (`development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md`): reserve share, run calculation, Table 10, two-site and seed-is-not-food rules. Its q values belong to an illustrative simulated climate in the A02 crop-calendar draft.
- `central-alberta-library/v02-c02-grains-field-crops.md` section 3.3; Vol 2 Ch 1 section 7.
- `manuscript/C10/ch03-land-seed-and-nitrogen-budget.md` section 6 (wheat example, factor 1.3) and its 3,400 kcal per kg, 10 per cent loss, 2,000 kcal per person per day figures.
- D06 ch 1, 2, 3 and 6 as cited. Arithmetic: `calc/ch07_calc.py`, `ch07_calc.out.txt`; the run calculation matches a 200,000-season Monte Carlo for q = 0.10, j = 2, Y = 20.
- Room, container, fire, flood, rodent and insect details: general knowledge; no source opened, no web lookup.

**[UNVERIFIED] items for the verifier task:** (1) annual site-loss and common-cause chances and independence; (2) q = 0.03, 0.10, 0.20, 0.21 for central Alberta, and the 6-fold to 8-fold yield; (3) the C10 factor 1.3 and energy figures; (4) ch 1 wheat constants applied to other crops, the 85 per cent floor, the 20 per cent renewal margin; (5) bulk densities, fill, pail capacity, the 300 kg per hectare pea rate, shelf loads; (6) cellar, shed and outbuilding temperatures, the 12 to 14 per cent ice-damage moisture, the 65 per cent humidity limit; (7) the 6 mm gap, cats, cold against weevils, fire resistance of glass and metal, grain-dust explosion; (8) 100 m separation, 15 to 30 cm shelf height, wax seals; (9) short-lived seed list and regrowth interval; (10) key-holder chances u = 10 and d = 2 per cent; (11) 5 minutes per accession, test intervals in years 1, 2, 3, 5, 8, and the class reserve table.

Chapter status: complete draft, written 2026-12-05. Not specialist-reviewed.
