# Volume 8 — Chapter 5 — Revision Pass 3 Addendum
# Population, Family, Genetic Diversity & Raising the Next Generation

*How To Rebuild Humanity — private working draft. **Append this file after `v08-c05-population-family-genetics.md`** (see `README-assembly.md`). It extends §1–§16 of the main chapter (pass 1 + revision passes 1–2); nothing in the main file has been cut. Where this addendum corrects something, the corrected text is given in §17.2 so a reader can write it in the margin of a printed copy. Setting-neutral, with notes for a cold-climate inland region.*

> **If you read only one paragraph.** Pass 3 re-ran the pedigree simulation (it agrees with pass 2 within sampling error), re-checked every earlier table by script, found **one real error in a count** (how many children currently have lost a parent was overstated about two-fold), **one inconsistent instruction** (the Ne calculator's step 3), **one wrong explanation** (why the simulation and the exchange formula differ: they do not differ), and **four places needing a more careful statement** (a carrier calculation, birth spacing, the first-cousin risk range, and the Rule of Three when holders are old or share a disaster). It adds a stochastic survival model for small founding groups, a check of the age structure, a skills-succession pipeline, a section on why clan and kin-term rules are *not* genetic rules, and a concrete plan for a group of **fewer than 30 people**. The four habits at the top of the main chapter have not changed: **write down who is related to whom; bring in unrelated partners every generation; let many people, not a few, have children; care for mothers, children, elders and disabled members as if the future depends on it.** All of it stays **voluntary, consent-first and non-coercive**.

**Cross-references used in this addendum.** Pregnancy, birth, breastfeeding, wet-nursing → Vol 3 Ch 4. Newcomer quarantine → Vol 3 Ch 1. Mental health and grief → Vol 3 Ch 6. Signals, notices and long-distance messages → Vol 5 Ch 6. Finding your way, travel safety and the first 90 days → Vol 1 Ch 6. Governance, newcomer admission and records → Vol 8 Ch 1 (including §9). Fairness process, abuse and conflict → Vol 8 Ch 2. Travel between settlements and gatherings → Vol 8 Ch 4. Stories, rituals and memory → Vol 8 Ch 6. Literacy, schooling and records → Vol 7 Ch 6. Probability and averages → Vol 7 Ch 1. Heredity → Vol 7 Ch 4.

---

# 17. Revision Pass 3

*How the numbers in this part were made.* Every table below was computed by script. Models are deliberately simple, their assumptions are stated beside them, and results that depend heavily on assumptions are flagged **[UNCERTAIN]**. Earlier simulation tables were re-run from scratch with fresh random seeds and fewer repeats (16 per row instead of 40), so small differences from pass 2 are sampling noise.

## 17.1 What pass 3 found and changed

| # | Type | Finding | Fixed in |
|---|---|---|---|
| 1 | **Correction** | §16.5 applied the chance a child *will* have lost a parent **by age 15** to the children who are **alive now** (average age ~7). That overstates the number of children currently without a parent by roughly **two-fold**. A population simulation gives the current figures. | §17.6; replacement text in §17.2 item B |
| 2 | **Correction** | Template K step 3 told the reader to multiply by 0.5/0.7/0.9 *and* gave Ne ≈ 0.3 × breeders as the rule of thumb. The two instructions give different answers. | §17.3; replacement text in §17.2 item C; new Template N |
| 3 | **Correction** | §16.3 point 6 explained a gap between the pedigree simulation and the exchange formula by saying the simulated settlements had Ne ≈ 40 instead of 30. That is wrong. The simulated settlements have Ne ≈ 60, and once the formula is matched to them (Ne = 60, m = e ÷ 60) **the two agree to within about half a percentage point**. | §17.4; replacement text in §17.2 item D |
| 4 | **Clarification** | §16.6 Case 3 says a first cousin on the family line where a recessive variant arose has a 1-in-4 chance of carrying it. That is true *only if the variant is known to have come down through the shared grandparents*. For a first cousin of a known carrier when the side is unknown, the figure is **1 in 8**. | §17.2 item A |
| 5 | **Clarification** | §5.4 and §15.7 say "births at least 2 years apart". The usual international advice is **at least 24 months from a live birth to the *next pregnancy***, i.e. about **33 months between births**; 24 months between births is the floor below which risk clearly rises. | §17.8; item E |
| 6 | **Update** | First-cousin added risk: the planning range is widened from "about 2–3 points" to **about 2–4 percentage points** (roughly a doubling of a 2–3% baseline), after a larger cohort study was consulted. | §17.9; item F; revised Template J wording |
| 7 | **Qualification** | §9.6 says the risk of losing any critical skill within 5 years is "below 1%" after three years of apprenticeship. That is true only if the holders are young and independent. With older holders, apprentices not yet released, or one shared disaster, it can be several times higher. | §17.7; item G |
| 8 | **Partial verification** | Founder counts. The Hutterite *genetic* founder count (64 in one 13-generation pedigree) is confirmed from a published source and is far below the *census* count. Amish, Tristan da Cunha and Pitcairn counts remain approximate. | §17.13; item H |
| 9 | **New** | Reconciliation of Ne with head-count; a stochastic model of whether small founding groups survive demographically; an age-structure check; the skills-succession pipeline; why clan rules are not genetic rules; a plan for a group under 30; text diagrams; Templates L–N; common mistakes 22–28. | §17.3, §17.5, §17.7, §17.10–17.12, §17.14–17.15 |

## 17.2 Replacement text — write these into the margins of a printed copy

**A. §16.6 Case 3, the carrier arithmetic.** Replace the sentence beginning "If the partner is a first cousin through the family line in which the variant arose…" with:

> A *known* carrier who has a child with an *unrelated* partner (where perhaps 1 person in 500 carries the same rare variant) has about 1/500 × 1/4 = **1 in 2,000** chance of an affected child. If the partner is a **first cousin of the carrier** and nothing is known about which side the variant came down, the chance that the cousin carries the *same* variant is about **1 in 8** (a first cousin shares, on average, one-eighth of any one rare gene copy), so the chance of an affected child is about 1/8 × 1/4 = **1 in 32 (about 3%)**, roughly **60 times higher**. If it is *known* that the variant came down through the grandparents the two cousins share, the chance the cousin carries it is **1 in 4**, giving 1/4 × 1/4 = **1 in 16 (about 6%)**, over a hundred times higher. Either way the information lets the family choose freely: "partner from outside the lineage" becomes a fact people can act on rather than a rule imposed by others.

**B. §16.5, the orphan table and the planning counts.** Keep the table's first three columns (they are the chance a child **will have lost a parent by its 15th birthday**). **Delete the last two columns** ("In a settlement with 55 children…"), because they applied a lifetime figure to children who are, on average, only half-way through childhood. Replace the sentence "A settlement of 150 should expect a handful of children who have lost both parents at any moment, and 15–25 who have lost one…" with:

> In a settlement of 150 in ordinary harsh preindustrial conditions, expect about **6–10 children at any moment who have lost one parent**, and **usually none or one who has lost both**. Across a whole childhood, roughly **a quarter to a third of all children** will lose at least one parent before 15 (§17.6). Plan a standing orphan-care rota for about one child in six, and a household ready for one double orphan at a time.

In the "What to do with this" paragraph, replace "if there are ~3 double orphans and ~17 single-parent children" with "if there is ~1 double orphan and ~8 single-parent children".

**C. Template K, step 3.** Replace step 3 with:

```
3. Choose Ne using ONE of these (do not combine them):
   (a) No records yet: Ne ≈ 0.3 × B.   (cautious default; see §17.3)
   (b) You have one generation of records: use Template N (the family-size method);
       Ne is usually 0.4–0.6 × B when family sizes are fairly even,
       and 0.2–0.3 × B when a few families have most of the children.
   Apply the sex-ratio formula in step 2 first only if M and F differ by more than 20%.
```

**D. §16.3 point 6.** Replace the explanation in parentheses ("the difference reflecting the settlements being a little larger in the simulation (Ne ≈ 40 rather than 30)") with:

> The simulated settlements (60 adults each) have Ne ≈ 60, and 5 exchange couples per generation is m = 5 ÷ 60 ≈ 0.083, which is Ne·m ≈ 5. With those inputs the island-model recursion gives a 50% cut in inbreeding at generation 10 and the simulation 49%: they agree (§17.4). The 40% and 66% figures in §16.2 refer to different settlement sizes (Ne = 30), not to a disagreement.

**E. §5.4 and §15.7, birth spacing.** Replace "Births at least 2 years apart (best ~3)" with:

> **Aim for about 3 years between births** (WHO-style advice is at least 24 months from a live birth before the next pregnancy, about 33 months between births). **Treat 2 years between births as the minimum**; clearly higher risks to mother and baby are reported for shorter gaps (§17.8).

**F. §3.2, §13, §14, §16.6 Case 1 and Template J.** Replace "about 2–3 percentage points over the baseline" and "roughly 4–6% instead of 2–3%" with **"about 2–4 percentage points over the baseline (roughly 4–7% instead of 2–3%)"**, and "about 94–96% healthy" with **"about 93–96% healthy"**. In Template J, replace "about two or three in a hundred more than usual" with "about **two to four** in a hundred more than usual" (§17.9).

**G. §9.6, last bullet.** Replace "the risk of losing any single critical skill within 5 years is below 1%" with:

> the risk of losing any single critical skill within 5 years is **about 0.3% if the three holders are typical independent adults, but 1–4% if they are mostly over 60, and higher if they live in one household or one building** (§17.7). An apprentice counts as **half a holder** until released as a master.

**H. §16.9, founder counts.** Replace "[UNVERIFIED: no source consulted in this pass…]" for the Hutterites with: "The South Dakota Hutterite pedigree used in published genetic work (13 generations, 3,657 people) traces to **64 founders**; another source gives 67. Other founder counts remain unverified (§17.13)."

---

## 17.3 Ne versus head-count: where "0.3" comes from, and when to stop using it

The main chapter plans with **Ne ≈ 0.3 × B**, where B is the number of people aged 20–45. That ratio is a **cautious default**, not a law of nature. This section shows where it comes from, so that a community with a few generations of records can replace it with a better number.

**The standard formula (for a stable population, mean 2 surviving children per adult):**

> Ne = (4N − 2) ÷ (Vk + 2)

N is the number of adults of one generation, and Vk is the **variance** in how many children each of them has who survive to adulthood, **counting adults with no children as zeros**. If everyone's family size were left to chance alone (a Poisson spread), Vk = 2 and Ne ≈ N. Real families are more uneven.

| Vk (spread of family sizes) | Ne ÷ N | What it looks like |
|---|---|---|
| 2 | ≈ 1.0 | Family sizes left to chance only |
| 4 | ≈ 0.67 | Some families of 5–6, several with none |
| 6 | ≈ 0.50 | A few families have a large share of the children |
| 8 | ≈ 0.40 | Strongly uneven; common where one or two men father many children |
| 12 | ≈ 0.29 | Very uneven; this is where the 0.3 rule of thumb sits |

**Further reductions** that the formula does not include, each modest: unequal numbers of men and women (§2.3, usually 0.9–1.0); a past dip in numbers (the harmonic-mean rule, §15.1; 0.7–0.9); the overlap of generations. Together these multiply the family-size factor by roughly **0.6–0.9**. Taking Vk of 4–8 (**[UNCERTAIN]**: published human values vary with culture and marriage system) and these reductions gives **Ne ≈ 0.25–0.6 × B**. So:

- **0.3 × B is the cautious end of the plausible range.** Planning with it errs toward *more* exchange and *earlier* action, which is the safer error.
- With records, **calculate** (Template N). In an even, well-run community the true ratio may be nearer 0.5.

**Effect on the "how big would a closed group have to be" numbers (§2.5).** With adults aged 20–45 being about 37% of a stable-to-growing population (§17.5):

| Ne ÷ B | People needed for Ne = 50 | People needed for Ne = 500 |
|---|---|---|
| 0.3 (cautious default) | ~440 | ~4,400 |
| 0.4 | ~330 | ~3,300 |
| 0.5 | ~270 | ~2,700 |

So the pass-1 figures ("400+" and "4,000+") are the **cautious** ends; a fair, records-based community might need about 270–330 and 2,700–3,300. **The practical conclusion does not change:** no single settlement is large enough on its own, so exchange is the answer.

**Worked example (the family-size method).** A settlement keeps records. Its 20 adults aged 20–45 have had this many children who survived to age 15:

> 0, 0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 7 (total 46; mean 2.3)

The variance (dividing by N − 1) is Vk ≈ 4.96. The mean is a little above 2, so the group is growing, and the general form of the formula is better:

> Ne ≈ (N·k̄ − 1) ÷ (k̄ − 1 + Vk ÷ k̄) = (20 × 2.3 − 1) ÷ (1.3 + 4.96 ÷ 2.3) = 45 ÷ 3.46 ≈ **13**

So Ne ≈ **0.65 × N** here, over twice the cautious default (0.3 × 20 = 6). The "mean 2" version of the formula would give 11.2, which is similar. **Reading it:** this settlement is not as fragile as the default suggested, **but** six of the twenty adults have no surviving children, and the seven children of the most fertile adult are 15% of the next generation by themselves. That concentration, not the average, is what to watch (§4.4).

**Caution.** The formula assumes random mating and constant size. It is a guide to scale. A settlement with only 20 adults has a small-numbers problem in any case (§17.11).

## 17.4 Partner exchange: the formula and the simulation agree

Pass 2 gave an island-model table (§16.2) and a pedigree simulation (§16.3). Pass 3 compared them directly with matched inputs, because a community may use either as a guide.

**Matching the inputs.** The simulated settlements have 60 adults (30 women, 30 men). Each woman picks a man at random, and each child picks a random couple of its own settlement, so family sizes are about Poisson, so **Ne ≈ 60**. "e exchange couples per settlement per generation" means e of the 30 couples include one incoming partner, so **m = e ÷ 60**.

**Average inbreeding of the children at generation 10 (no kinship rule), five settlements:**

| Exchange couples per settlement per generation (e) | Share of unions | Island-model formula at Ne = 60, m = e ÷ 60 (generation 9–10) | Pedigree simulation, pass 2 (40 runs) | Pedigree simulation, pass 3 (16 runs) | Cut vs closed (formula) |
|---|---|---|---|---|---|
| 0 (closed) | 0 | 7.3–8.0% | 7.1% | 7.7% | — |
| 2 | 1 in 15 | 5.4–5.8% | 5.3% | 5.3% | 26% |
| 5 | 1 in 6 | 3.7–4.0% | 3.6% | 3.8% | 49% |
| 10 | 1 in 3 | 2.6–2.7% | 2.5% | 2.6% | 64% |

*(The simulation's "generation 10" is the tenth generation of children, whose first generation of founders' children has F = 0; in the formula the first generation already has F = 1/(2 Ne). So simulation generation g matches formula generation g − 1. Both columns of the formula are given for that reason. The agreement is within about half a percentage point.)*

**All 14 rows of the pass-2 pedigree table were re-run (16 repeats each) and agree with it to within about one percentage point.** The largest differences were at 30 adults, where a few lines of descent dominate chance: closed, no rule, F at generation 10 was 13.6% (pass 2: 14.4%); with the rule 10.6% (11.5%). The share of first-cousin-or-closer unions agreed within about five percentage points in every row (largest difference: 30 adults, closed, no rule, generation 5: 38% against 33%), and the qualitative pattern is identical: the rule removes nearly all such unions at 60 or more adults; at 30 adults they reach 100% by generation 10 with or without it.

**Why this matters.** Two things in the main chapter looked inconsistent and are not:

1. "5 exchange couples per generation cuts inbreeding by about half" (§16.3) and "5 incoming spouses cuts it by 40%" (§16.2) describe **different settlements** (60 adults and Ne = 60, giving Ne·m = 5; versus 250 people and Ne = 30, giving Ne·m = 1.7). In both cases it is **Ne·m**, the number of *effective* migrants, that sets the benefit (§16.2).
2. **Do not use the simple shortcut** F ≈ (1 − m)² × [1/(2 Ne) + …] with migrants treated as unrelated strangers forever. It ignores that the network itself grows related. The table below shows how much it overstates the benefit for five settlements of Ne = 30 (pass 2 used the correct five-settlement recursion):

| Incoming spouses per settlement per generation | Closed | Shortcut (migrants always unrelated) | Correct five-settlement recursion | Shortcut overstates the cut by |
|---|---|---|---|---|
| 5 | 15.5% (gen 10) | 8.8% | 9.3% | small |
| 10 | 15.5% | 5.4% | 6.7% | 1.3 points |
| 15 | 15.5% | 3.6% | 5.4% | 1.8 points |
| 22 | 15.5% | 2.2% | 4.4% | **2.2 points: the shortcut halves the true figure** |

The more partners a community brings in, the worse the shortcut, because the five settlements share more and more ancestors. The floor is the complete-mixing figure (3.3% at generation 10 for Ne = 150), which no exchange schedule beats.

**Net result: the "at least 5, goal about 10, stretch 15" targets stand.**

## 17.5 Will a small founding group survive at all? A stochastic model

§2.2 asked only whether a lopsided run of births could leave a group short of partners. This section asks the larger question: if a small group has no outside contact for a century, how often does it simply die out by bad luck?

### Method (so it can be re-created)

- Individuals have an age and a sex; one-year steps for 100 years; 300 repeats per row.
- **Founders:** equal numbers of men and women aged 18–40.
- **Deaths:** annual chance by age from a two-version life table:
  - *Good conditions* (life expectancy at birth about 57): 10% die in infancy, 1.5% a year at ages 1–4, 0.3% at 5–14, 0.4% at 15–44, 1% at 45–59, 3.5% at 60–74, 10% at 75+.
  - *Harsh conditions* (life expectancy about 39): 20% die in infancy, 4% a year at 1–4, 0.6% at 5–14, 0.8% at 15–44, 2% at 45–59, 5.5% at 60–74, 14% at 75+.
  - Plus a **maternal-death chance per birth** of 0.5% (good) or 1.2% (harsh).
- **Births:** each woman has a yearly chance of a birth by age (natural-fertility pattern giving a total of 6.1 children per woman; "spaced births" scales this down to 4.6), provided at least one fertile man (15–60) is alive. 105 boys per 100 girls.
- **Shocks:** some scenarios add a **2%-a-year chance of an epidemic or famine year** in which every death rate is tripled.
- **"Collapse"** = no fertile woman (15–49) or no fertile man (15–60) is alive. **No outside help, no skills requirement, no violence, no injury beyond the above.** The model only asks: *does the group stop being able to have children?*

### Results — share of groups still able to continue after 100 years (and median size)

| Scenario | 12 founders (6+6) | 20 founders | 40 founders | 80 founders |
|---|---|---|---|---|
| Good conditions, spaced births (TFR 4.6) | 94% (median 84 people) | 99.7% (127) | 100% (277) | 100% (552) |
| Same, with 2%/yr epidemic years | 95% (72) | 100% (130) | 100% (245) | 100% (535) |
| Harsh conditions, natural fertility (TFR 6.1) | 90% (70) | 99.7% (117) | 100% (223) | 100% (461) |
| Same, with 2%/yr epidemic years | 90% (61) | 99% (106) | 100% (210) | 100% (418) |
| **Harsh, spaced births (TFR 4.6), epidemic years** | **76% (27)** | **93% (42)** | 100% (83) | 100% (168) |

### How to read it

1. **Demographic extinction by bad luck is not the main danger for groups of 20 or more** under these assumptions. A group of 40 never collapsed in any scenario here. (This is the same message as §2.2 and agrees with the growth table in §15.6: 40 survivors become 83–277 in a century.)
2. **A group of 12 is a different matter.** Between 5% and 24% of them cannot continue in a century even with no catastrophe beyond ordinary bad years, and those that do continue are small (27–84 people at year 100), which is **genetically tiny** (Ne in single figures to low tens). Survival is not thriving.
3. **Growth depends on child survival and fertility together** (the last row). With harsh mortality and spaced births, a group of 40 grows only to about 83 in 100 years (about 0.7% a year); with natural fertility it reaches 210–223. This is the practical meaning of §5.2: the way to a larger group is **keeping children alive**, not demanding more births. It is also not a reason to abandon spacing: spaced births at good survival (first row) give about 1.9% growth.
4. **Break-even.** In the same life tables, a woman needs about **3.7 children** on average for the population to stay level under *harsh* conditions, and about **2.6** under *good* ones (deterministic calculation; it ignores maternal deaths, so the true harsh figure is a little higher). This is within about 10% of the replacement figures in §5.2.

| Total fertility (children per woman) | Harsh: net daughters per daughter (R0) and growth | Good: R0 and growth |
|---|---|---|
| 6.1 (natural) | 1.70; +1.9% a year | 2.31; +2.9% |
| 4.6 (spaced) | 1.28; +0.8% | 1.74; +1.9% |
| 3.7 | 1.02; +0.1% | 1.39; +1.1% |

**Not in the model:** skills, sex-ratio runs among *survivors* of the first catastrophe, violence, abandonment, famine beyond the tripled-death years, migration, and any delay in forming couples. It also assumes a partner is always available to every fertile adult. **[UNCERTAIN]**: treat the table as a statement of scale.

### Checking the age structure (§5.3)

The same life tables give the share of people in each age band when the population has settled at a steady growth rate.

| Conditions and growth | Aged 0–14 | 15–49 | 50–64 | 65+ | 75+ | Aged 20–45 (B) | Dependants per 100 aged 15–64 |
|---|---|---|---|---|---|---|---|
| Harsh, level (0%) | 27% | 50% | 15% | 8.4% | 2.8% | 37% | 55 |
| Harsh, +1% a year | 34% | 49% | 11% | 5.5% | 1.7% | 36% | 65 |
| Harsh, +2% a year | 41% | 47% | 8% | 3.4% | 1.0% | 34% | 81 |
| Good, level | 23% | 47% | 17% | 13.8% | 6.0% | 35% | 57 |
| Good, +1% | 29% | 48% | 13% | 9.2% | 3.7% | 35% | 63 |
| Good, +2% | 37% | 47% | 10% | 5.8% | 2.2% | 34% | 74 |

("Dependants" = those aged 0–14 plus 65 and over.)

**What this confirms and what it changes.**

- §5.3's 35–40% children and 3–5% elders is right for a *harsh, growing* community (1–2% a year). The share aged 20–45 is 34–37% in every row, so the "adults aged 20–45 ≈ 37%" used in §2.5 is sound.
- **In a community that is doing well and growing slowly, the elder share can be two to three times higher: 9–14% aged 65+.** A settlement of 150 would then have about **14–21** people over 65 (not 6–8), and 5–9 over 75. **Elder-care rosters (§7.3, §15.9) should be planned for the higher figure whenever child survival and adult health are good.** This is a success to prepare for, not a problem to prevent.

## 17.6 How many children have no parent? Corrected counts (replaces the last two columns of §16.5)

**What went wrong in pass 2.** The table gave the chance that a child will have lost a parent *by its 15th birthday*. That is the right figure for a *cohort followed through childhood*. It is the wrong figure for the children who happen to be alive today: a three-year-old has been exposed for three years, not fifteen. Average exposure among children aged 0–14 is about 7½ years, so the share *currently* orphaned is about **half** the lifetime figure.

**A direct check.** A population simulation (about 4,000–8,000 people, individual mothers and fathers tracked, same life tables as §17.5, held near level size) gives, for the children alive at the end:

| Conditions (total fertility needed to stay level) | Children aged 0–14 | Lost mother | Lost father | **Lost at least one parent** | **Lost both** |
|---|---|---|---|---|---|
| Harsh (about 3.5–3.7) | 27–28% of people | 7–8% | 9% | **15–17%** | **about 1%** |
| Good (about 2.6–2.7) | 22–24% of people | 3–4% | 4.5–6% | **7.5–10%** | **0.2–0.5%** |

*(Two runs per row; the population drifted slowly up or down, so treat these as ±2 points. Fathers were assigned at random from men aged 18–55; remarriage and the death of a surviving parent after a child is 15 are not tracked.)*

**Settlement planning counts (replace pass 2's).**

| Settlement | Children aged 0–14 | Without one parent | Without both |
|---|---|---|---|
| 150 people, harsh, level | ~40 | ~6–7 | 0–1 |
| 150 people, harsh, growing 1–2% | 50–60 | ~8–10 | ~0.5–1 |
| 150 people, good, level | ~34 | ~3 | ~0–0.2 |

**Lifetime view (unchanged).** The §16.5 figures stand as *lifetime* chances: with adult mortality of 1–1.5% a year, **26–36% of children will lose at least one parent before 15, and 2–4% both.** Over a decade, many children pass through the status of "a child who has lost a parent" even though only some are in it at any one time. A community that thinks in snapshots under-plans: **keep the standing arrangements** (a register, a guardian-witness rota renewed yearly, Template D) rather than waiting to see how many there are.

**Why the maternal share matters.** In the harsh runs roughly 45% of parental losses came through the mother, with childbirth adding to her risk. Making birth safer (§15.7, Vol 3 Ch 4) is one of the parts of this problem a community can influence directly, and it lowers orphan numbers before any placement scheme is needed.

**After a catastrophe** the figures are far higher (§15.11 gave a scenario with 7.5% of survivors parentless); this section is the *steady-state* baseline to plan the long-term institution around.

## 17.7 The Rule of Three, tested: older holders, shared disasters and the apprenticeship pipeline

### 17.7.1 How the odds change with how likely a holder is to be lost

*(Probability that every holder of a skill is lost, for any reason: death, illness, injury, leaving. h = chance of losing one holder per year, assumed independent.)*

| h (per holder per year) | Who it describes | 1 holder | 2 holders | 3 holders | 4 holders |
|---|---|---|---|---|---|
| 1% | Healthy person under 35 | 4.9% / 9.6% | 0.24% / 0.9% | 0.012% / 0.09% | ~0 |
| 3% | Typical adult (pass 2's assumption) | 14.1% / 26.3% | 2.0% / 6.9% | 0.28% / 1.8% | 0.04% / 0.5% |
| 5% | Person in their 50s or 60s | 22.6% / 40.1% | 5.1% / 16.1% | 1.2% / 6.5% | 0.26% / 2.6% |
| 8% | Person over ~65 | 34.1% / 56.6% | 11.6% / 32.0% | 4.0% / 18.1% | 1.4% / 10.2% |

*(Each cell: chance **within 5 years** / chance **within 10 years**.)*

**Reading it.** Three holders is the right target only if they are not all old. **Two holders aged over 65 and one under 25** (10-year risk: 0.566 × 0.566 × 0.096) fail together in about **3%** of ten-year spans; **three over 65** fail in about **18%**. This is the quantitative reason for the Rule of Three's clause "at least one under 25".

### 17.7.2 Shared disasters: the fourth holder does not help, a second location does

Add to the independent losses a chance **s per year** that a fire, flood, epidemic or departure removes *every* holder who lives together. With h = 3%:

| Shared-disaster chance per year | 1 holder | 2 | 3 | 4 |
|---|---|---|---|---|
| 0.5% | 16.3% | 4.4% | 2.8% | 2.5% |
| 1% | 18.3% | 6.8% | 5.2% | 4.9% |
| 2% | 22.4% | 11.4% | 9.9% | 9.6% |

(Chance the skill is entirely lost within 5 years.)

Once shared disaster dominates, a **third and fourth holder in the same place add almost nothing**. What helps is **location**: with s = 1% and two holders, putting both in one settlement gives a 6.8% five-year loss; putting **one in each of two settlements** gives about **3.4%**, half as much. So:

- Spread each critical skill across at least **two households and, where possible, two settlements** (this is a good use of apprentice exchange, §15.5).
- Keep the written guide, a **model or spare tool** and a **demonstration piece** in a second place.
- Do not count three holders under one roof as three.

### 17.7.3 The apprenticeship pipeline: how many people must be in training at any moment

For a skill with k holders whose working life is L years and whose training takes T years, **in a steady state** the community must finish k ÷ L new masters a year, so about **k × T ÷ L apprentices are in training at once**. Summed over all critical skills ("slots" = number of skills × holders):

| Slots | Working life L | Training T | New masters a year | Apprentices at one time | Share of 70 working adults |
|---|---|---|---|---|---|
| 60 (20 skills × 3) | 30 yr | 4 yr | 2.0 | 8 | 11% |
| 60 | 35 yr | 5 yr | 1.7 | 8.6 | 12% |
| 40 (13 skills × 3) | 30 yr | 4 yr | 1.3 | 5.3 | 8% |

Individual skills: a midwife (L ≈ 30, T ≈ 3, three holders) needs a new master about every 10 years, so an apprentice is in training about one year in three; a smith (L ≈ 35, T ≈ 6) needs about 0.5 apprentices at a time per three holders, so an apprentice is in training about half the time: **start the next apprentice soon after the last one is released**. **[UNCERTAIN: working lives and training lengths vary with craft and place.]**

**Planning lessons.**
1. **Roughly one adult in eight to ten is an apprentice** at any time if a settlement of 150 holds twenty critical skills with three holders each (about one in thirteen with only thirteen skills). One person may hold two skills, which lowers this; apprentices also work part-time on real tasks (perhaps half their time, **[UNCERTAIN]**), so the net labour cost is about **5–6% of adult work**. This is the price of "the Rule of Three". Count it in the work log (Vol 8 Ch 1 §5.5).
2. **Count an apprentice as half a holder** until the master releases them; **never count an apprentice who has not started** (Template M).
3. **Stagger.** Do not take on three smith's apprentices in one year: they will all finish at once and then all be old together.
4. **Women and men both.** Apprenticeships restricted by sex halve the available pool and make shared-disaster losses more likely (§17.7.2).

## 17.8 Birth spacing, stated carefully

**What the evidence says.** International guidance (WHO) recommends waiting **at least 24 months after a live birth before the next pregnancy**, which is about **33 months between births** (24 months plus nine months of pregnancy). Large analyses of household survey data from dozens of countries reaffirm this: pregnancies started less than 24 months after a live birth carry higher risks of perinatal and infant death. One pooled analysis found roughly **1.5–1.6 times the odds of neonatal and infant death for birth intervals under 24 months** compared with longer intervals. **[UNVERIFIED in detail: read as a search summary in this pass; the exact reference interval was not checked.]**

**What this means for the chapter.** "At least 2 years between births" (§5.4) is a **floor**, not a target. A target of **about 3 years** matches full breastfeeding for the first six months, continued breastfeeding well into the second year, and recovery of the mother's iron stores (Vol 3 Ch 4, Vol 2 Ch 4).

**Spacing does not stop growth.** A woman who has her first child at 20 and one every three years has seven births by 38 if she is fully fertile throughout (the practical figure is usually 5–6 with subfecundity and miscarriage). That is a total fertility of 5–6, comparable to the "spaced births" scenario in §17.5, and in good conditions it gives a growing population. **Spacing and population growth are compatible; spacing and child survival are positively linked.**

**Support, not pressure** (§5.4, §15.8). Provide information on breastfeeding-based spacing, fertility awareness and barrier methods; do not set quotas, give bonuses, or shame anyone, whether they have many children or few. A short interval after a loss (stillbirth or miscarriage) does not carry the same risk as a short interval after a live birth, and a grieving woman should not be told to wait or hurry (Vol 3 Ch 6).

## 17.9 First cousins: the updated planning range and how to say it

**Two sources, two ranges.**

- A widely cited review (Bennett and colleagues, 2002; main chapter §3.2): added risk of serious defects and early childhood death of **about 1.7–2.8 percentage points** above the baseline of 2–3%.
- A large modern cohort (Born in Bradford; Sheridan and colleagues, 2013): congenital anomalies in about **6.5%** of children of first cousins against about **2.5%** in non-consanguineous couples, an adjusted risk ratio of about **2.2** (read from the study's summary page this pass; the full paper was not opened). That is about **+4 points** crude, and about +3 after adjustment for age, deprivation and other factors **[approximate]**.

**Why they differ (partly).** Bradford counted all coded congenital anomalies, including less severe ones, and its families often had cousin marriages across several generations, which raises homozygosity beyond what a single first-cousin union does **[UNCERTAIN]**. Bennett's figure concerns serious outcomes only. **Planning range, revised: about 2–4 percentage points of added risk, roughly doubling a baseline of 2–3%, with most children (about 93–96%) unaffected.**

**What does not change.** The advice in §3.4 (the "no common grandparent" guidance), the non-coercive approach in §3.6, and the family-history point in §15.2 (a known inherited condition in the family matters more than the label "cousins"). The first-cousin *risk* is real and modest; **the community's response is information and good antenatal and newborn care, never pressure.**

**Revised Template J wording (one sentence changed):**

> "Our records show that you two share a grandparent. That means your children would have a somewhat higher chance, about **two to four in a hundred more than usual**, of a serious inherited illness. Most children of cousins, more than nine in ten, are perfectly healthy, and many couples go ahead…"

## 17.10 Kinship systems are not genetic rules

Societies built many marriage customs (§4.1). Several of them **look** protective and are **only partly** so. This matters because a community may hold the custom sincerely, believe it protects, and still produce close-kin unions.

There are four kinds of first cousin, and genetically **all four are the same (F of a child = 1/16)**:

| First cousin type | Relationship | Unilineal clan systems usually treat it as |
|---|---|---|
| Father's brother's child (FBC) | "Parallel", same male line | Siblings if descent is through fathers |
| Mother's sister's child (MZC) | "Parallel", same female line | Siblings if descent is through mothers |
| Father's sister's child (FZC) | "Cross" | Marriageable if descent is through fathers |
| Mother's brother's child (MBC) | "Cross" | Marriageable if descent is through fathers |

**What common rules actually exclude** (assuming each family type is equally common):

| Rule | Which first cousins are barred | Share of first-cousin pairings removed |
|---|---|---|
| Marry outside your father's clan only (patrilineal exogamy) | FBC only (plus unrelated clan members) | about **one quarter** |
| Marry outside both your own and your mother's clan | FBC and MBC | about **half** |
| "Parallel cousins are siblings; cross cousins are preferred partners" | Bars FBC and MZC; **encourages** FZC and MBC | **half barred, half encouraged** |
| Hawaiian-style kin terms (all cousins called siblings) | All first cousins | all |
| **"No common grandparent"** (§3.4) | All first cousins, double first cousins, half-siblings, uncle-niece | **all** |

**Three cautions.**
1. **Cross-cousin preference is genetically a first-cousin marriage.** In societies that prefer it, the custom raises relatedness; it was chosen for social reasons (keeping property and alliances in the family), not genetic ones. A community adopting it should know the F of the child is 1/16, no different from any other first-cousin pair.
2. **Clan rules are over-broad in a small group.** If a settlement of 80 comes from two founder families that formed two "clans", exogamy forces **every** marriage across the two clans, which keeps the pairing outbred in the short run but makes the pool of partners tiny and brings both lines into closer shared descent each generation. In a small group the clan rule is a social tool, not a substitute for exchange with other settlements.
3. **Kin terms drift from biology** (§4.1). Two people may be "siblings" by custom but unrelated, or "strangers" by custom but second cousins. **Keep the pedigree book, and use the clan or kin-term rule as a cultural layer on top of the genetic check.**

**Practical recommendation.** Adopt the "no common grandparent" guidance as the *minimum* genetic check (§3.4); respect and keep any community custom that further widens choice or builds friendship (festivals, fosterage, trade partners); and **do not adopt a custom that encourages cousin pairing** without understanding its effect.

## 17.11 A group of fewer than 30 people: merge, federate or aggregate

The main chapter says repeatedly that very small groups need partners from outside. This section turns that into a plan. **Throughout, every step is voluntary: no one is moved, matched or "traded"; people may decline, stay or leave.**

### 17.11.1 How to know you are in this situation

Any one of these is a trigger:

- Fewer than about **20 adults aged 20–45** (a group of roughly 55 people or fewer).
- Fewer than **three** unrelated, unattached candidates for each young adult within the group (Template A; §15.3: a 30-person settlement has about three unattached opposite-sex adults of suitable age, most of them cousins or siblings).
- Template K says **red** (Ne < 20).
- One sex among the 16–35-year-olds numbers **fewer than three**.

### 17.11.2 Do not panic, and do not wait

- **Demographic collapse is not imminent.** A group of 20 survived 93–100% of the time over a century in §17.5, and a group of 12 survived 76–95%.
- **The pressure point is the 20-year clock.** A group of 12 adults (six couples) with one birth per couple every three years produces about two births a year. With harsh child survival (about 64% reach 18), that is about **1.3 young adults a year, roughly 25 by year 20**. Every one of them has the same parents, grandparents or a handful of unrelated founders as potential partners. **The time to find neighbours is the first five years, not the twentieth.**
- **Do not let sibling and parent-child pairing become anyone's "only option"** (§3.4: never relax this).

### 17.11.3 Finding other people

The number of people within walking distance is roughly **π × R² × ρ**, where R is the radius and ρ the population density. Post-catastrophe densities are unknown, so the table shows a range. Hunter-gatherer densities are about 0.01–0.1 people per km², pre-industrial farming areas 5–50.

| People per km² | Radius needed to reach 60 people | 150 people | 500 people |
|---|---|---|---|
| 2 | 3 km | 5 km | 9 km |
| 0.5 | 6 km | 10 km | 18 km |
| 0.1 | 14 km | 22 km | 40 km |
| 0.05 | 20 km | 31 km | 56 km |
| 0.01 | 44 km | 69 km | 126 km |
| 0.005 | 62 km | 98 km | 178 km |

*(Straight-line distances; on foot with a load in a cold inland region, allow 15–20 km a day over open ground, less in rough country.)* At 0.01 people per km², a **three-day walk (60 km)** reaches about **110 people**; at 0.05, more than 500. So **a search radius of two to four days' walk is usually enough to find somebody if anyone is alive**. **[UNCERTAIN: density, terrain and route safety dominate.]**

**How to search safely.**
1. **Never send a lone young person.** A party of two to four, with an adult who can handle first aid and navigation (Vol 1 Ch 4 and Ch 6), with a plan to be back by a stated date and a second party ready to follow.
2. **Signal and post notices** (Vol 5 Ch 6): a standing notice at every crossroads, bridge, mountain pass, river crossing, hilltop and well on your side of the country, giving **a date, the number of people, the direction and the distance to your settlement, what you can offer (hospitality, trade), and a recognised sign of friendly intent**. Keep it up each season; other groups will be searching too, and messages often cross months late.
3. **Carry a letter of introduction** (written, on paper or bark) and gifts of food or seed.
4. **Treat what you find with care.** Approach openly, do not enter buildings or fields uninvited, and offer a meeting on neutral ground. Expect suspicion: people who have been hurt may be afraid of strangers.
5. **Keep a search log** (Template L).

### 17.11.4 Options once other groups are found

| Option | What it is | Genetic effect | Costs and cautions |
|---|---|---|---|
| **Merge** | Two groups become one settlement on one site | Largest and fastest gain | Land and food; shared governance (Vol 8 Ch 1); mistrust; newcomers' quarantine (Vol 3 Ch 1). Merge as equals. |
| **Federate** | Keep separate settlements; hold shared gatherings; exchange partners and apprentices (§15.5) | Strong if three or more groups within a day or two | Needs peace and safe roads (Vol 8 Ch 4) |
| **Seasonal aggregation** | Meet in summer or at harvest, as hunter-gatherer bands did, and disperse | Good: this is how human networks worked for most of history (§4.1) | Needs a neutral, defensible gathering site |
| **Fostering and work exchange** | Young people spend a season or two years with another group as apprentices or guests | Builds friendships and, over time, partnerships | Protect guests (named sponsor, right to return); never a disguised trade of people |
| **Welcome individuals and families** | Take in survivors who arrive | Good, if unrelated | Quarantine; fair admission rules (Vol 8 Ch 1 §9) |
| **Remain small and careful** | No contact possible | Slow rise in relatedness (§2.4) | Strict records; prefer the most distantly related partners; never sibling, half-sibling or parent-child; accept that first-cousin unions may occur and support those families (§3.4, Case 1) |

### 17.11.5 Merging well

- **Equal standing**: votes, food shares, work credit and access to land the same for both groups' members from the first day (Vol 8 Ch 1).
- **No arranged unions.** The merger is a chance to meet; **choice stays with the individuals** (§4.5). A host settlement does not provide partners.
- **Children and elders first**: joint school, joint care roster (§7, §15.9).
- **Join the pedigree books**: copy each group's book to the other and re-run the relatedness check on any couple formed in the merger (Template A). Founders from different origins can be treated as unrelated for planning; founders from the same valley should be treated as possible cousins (§16.4).
- **Keep what each group knows**: update the skills ledger (Template C); the combined group probably now meets the Rule of Three in more skills.

### 17.11.6 What a total isolate does in the meantime

Record everything (§16.4). Keep the standing notices and the yearly search. Teach every child a skill that is useful to *any* group (reading, first aid, a craft), so they are welcome when contact comes. Keep children informed about their ancestry and the reason for the search, without making them feel they are a problem. Hold gatherings where possible with whoever is within reach. If contact does not come by the time the first children are about 15, **review the search and the options openly with them and with their parents**; decisions about partnership and children remain each person's own.

## 17.12 Diagrams in text

**How two first cousins are related** (the pair for whom a child has F = 1/16):

```
        Grandmother ═══ Grandfather        (the shared grandparents)
                │
        ┌───────┴───────┐
     Parent A        Parent B              (A and B are siblings)
        │                │
    Cousin X  ══?══  Cousin Y              (X and Y are first cousins)
        │
     child: F = 1/16 = 6.25%
```

**Second cousins** share only great-grandparents, one generation further up (F = 1/64 = 1.6%).

**Five settlements, a ring of exchange** (§15.5). Solid lines are the annual road-fair circuit; each settlement receives partners from all four others over a generation:

```
              A
           /     \
         E         B        Settlements A–E, each about 250 people
         |  \   /  |        Every settlement sends and receives about
         |    X    |        5–10 spouses per 27-year generation
         D --- --- C        (one exchange union every 2–5 years)
```

The simplest rule to remember: **each settlement should have a partner in each of the other four.**

## 17.13 Founder populations: what has been verified

| Population | What the sources say | Status |
|---|---|---|
| **Hutterites (South Dakota)** | A published 13-generation pedigree of 3,657 individuals traces to **64 founders**; another source says 67. The number of immigrants in the 1870s is higher (hundreds); the difference is the point: **genetic founders are far fewer than the census.** | Genetic founder count **verified from a published source**; the immigrant total remains approximate |
| **Amish (Old Order)** | Often described as descending from a few hundred people | **Unverified** |
| **Pitcairn Island (1790)** | Settled by 9 mutineers and 18 Polynesians: 6 men and 12 women, **27 in all** | Widely stated history; not re-checked this pass |
| **Tristan da Cunha** | Population descended from a handful of families (about 15 ancestors in the genetic literature) | **Unverified** |

**Lesson for a rebuilding community.** A group of 40 survivors from one town may have **fewer than 20 effective founders**, because many are close relatives. Count founders by their *pedigree*, not by head, and treat "founders from the same small origin" as possible cousins (§16.4).

## 17.14 New common mistakes (continuing the list in §10)

22. **Applying a lifetime orphan rate to today's children.** The chance a child *will* lose a parent by 15 is about twice the share of children *currently* without one (§17.6).
23. **Treating 0.3 × breeders as a law.** It is a cautious default; use the family-size method (Template N) once there are records (§17.3). And do not use the "migrants are always unrelated" shortcut to promise results from exchange (§17.4).
24. **Counting three holders of a skill under one roof, or counting an apprentice as a master.** The fourth holder in the same place adds almost nothing; a second location does (§17.7).
25. **Assuming a clan or kin-term custom prevents first-cousin unions.** It usually bars only some of the four cousin types, and cross-cousin preference creates the very pairings the genetic rule avoids (§17.10).
26. **Reading "survival" as "thriving".** A group that avoids extinction for a century (§17.5) may still be genetically tiny, skill-poor and fragile.
27. **Delaying the search for other settlements until the children are grown.** The 20-year clock starts at the first birth (§17.11.2).
28. **Treating "two years between births" as the aim.** It is the floor; about three years is the target (§17.8).

## 17.15 New templates (L–N)

### Template L — Small-Group Viability and Search Sheet

```
Date ____   People ____   Breeders aged 20–45: M ___ F ___   Ne ≈ ____ (0.3 × B, or Template N)
Young adults 16–35: M ___ F ___.   Unrelated candidates per young adult (Template A) ___
The 20-year clock: oldest child born ____ → turns 18 in ____ (target: contact before ____)
Traffic light (Template K): red / amber / green
SEARCH LOG
 Date | Direction | Distance (km) | Party (names) | Back by | Found? | Signs of people | Notes
NOTICES POSTED
 Place | Date | Wording (summary) | Who maintains | Last checked
OPTIONS CONSIDERED  (merge / federate / aggregate / foster-exchange / welcome individuals / remain)
 Decision ____  Date ____  Discussed at general meeting? Y / N
 Everyone asked privately about their own wishes about partnership and children? Y / N (no pressure)
```

### Template M — Apprenticeship Pipeline Plan

```
Skill | Holders (name, age, household, settlement) | Loss rate class (1% / 3% / 5% / 8% per year)
      | Apprentices (name, start date, stage 0–3) | Counted holders (apprentice = ½ until released)
      | Written guide? | Spare tool / model? | Next planned start | Notes
Pipeline totals: slots ___ ÷ working life ___ yr = ___ new masters per year;
                 × training ___ yr = ___ apprentices needed at once (≈ ___% of adults)
Check: any skill with all holders in ONE household or building?  Y / N  → move one or add a second site.
```

### Template N — Ne from Records (the family-size method)

```
1. List every adult aged 20–45 (N).   2. Beside each, the number of children who survived to age 15 (k),
   zero if none.   3. Mean k̄ = total ÷ N.   4. Vk = Σ(k − k̄)² ÷ (N − 1).
5. Ne ≈ (N·k̄ − 1) ÷ (k̄ − 1 + Vk ÷ k̄)    (if k̄ = 2 exactly: Ne = (4N − 2) ÷ (Vk + 2))
6. Ne ÷ N = ___  (compare 0.3 default)    Largest share of next generation from one adult ___ %
Reading: Ne ÷ N above 0.5 = even; 0.3–0.5 = typical; below 0.3 = concentrated: act on §4.4.
Do this every generation or after any famine, plague or arrival of newcomers.
```

## 17.16 Updated uncertainties and open items

- **New or newly stated uncertainties:** the Vk range for human communities (§17.3); the shared-disaster rates (§17.7.2); the settlement density figures used for search radii (§17.11.3); the stochastic model's assumptions (§17.5: always a partner, no violence, no skills requirement); the one pooled estimate for short birth intervals (§17.8); and the Bradford figures, read from a summary page rather than the paper (§17.9).
- **Verified this pass:** all pass-2 tables for F, F_ST, island recursion, growth, replacement fertility, recessive risk, harmonic-mean Ne, lifetime maternal risk, skill-loss odds and the 14-row pedigree simulation. All agree with the text except the items in §17.1.
- **Still open for a later pass:**
  1. Verify Amish, Tristan da Cunha and Pitcairn founder counts and the Hutterite immigrant total against sources.
  2. Read the Born in Bradford paper and a current consanguinity review in full (Bittles; Hamamy) to confirm the planning range.
  3. Confirm the WHO birth-interval figures and the pooled odds ratio from the original papers.
  4. Add a drawn (not text) kinship chart and exchange ring, and a worked age-structured projection of a specific founding group with overlapping generations and forming couples.
  5. De-duplicate with Vol 8 Ch 6 (culture, rituals) and Vol 7 Ch 6 (schooling) on the knowledge-transfer sections.
  6. Add a short section on **non-genetic** inherited fragility: lactose tolerance, folate and iodine in diet, and regional anaemias, linked to Vol 2 Ch 4 and Vol 3 Ch 3.

## 17.17 Revision pass 3 — summary

- **Re-verified by script:** sex-ratio odds (10.9%, 1.2%, 0.14% for 10, 20, 30 births), the F table, Ne formulas, island recursion, growth projections, replacement fertility, skill-loss odds, recessive risk, maternal risk, orphan hazards and the pedigree simulation (14 rows).
- **Corrected:** orphan counts for settlements (§17.6, item B); Template K step 3 (item C); the explanation of the simulation-versus-formula gap (§17.4, item D).
- **Clarified:** the carrier arithmetic (item A); birth spacing (§17.8, item E); the first-cousin planning range (§17.9, item F); the Rule of Three under older holders and shared disasters (§17.7, item G); founder counts (§17.13, item H).
- **Added:** Ne reconciliation (§17.3); stochastic survival model of small founding groups, break-even fertility and age-structure check (§17.5); apprenticeship pipeline (§17.7.3); kinship systems and genetic rules (§17.10); a plan for a group under 30 including search radii (§17.11); text diagrams (§17.12); Templates L–N (§17.15); common mistakes 22–28 (§17.14).
- **Principle unchanged:** information, records, gatherings and care; **never quotas, pressure or coercion** (§4.5).

---

*Revision pass 3: corrections and additions listed in §17.1 and §17.17; new calculations (stochastic founding-group survival, steady-state orphan prevalence, Ne from family-size variance, stable age structures, skill-loss sensitivity and shared-disaster model, succession pipeline, search-radius table) run by script; all earlier tables re-checked; the pass-2 pedigree simulation re-run and confirmed within about one percentage point.*
