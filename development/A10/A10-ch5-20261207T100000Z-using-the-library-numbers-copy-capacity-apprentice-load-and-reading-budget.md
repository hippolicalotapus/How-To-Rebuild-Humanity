# A10 Chapter 5 supplement A: Using the library — the numbers behind the reading orders, the copy plan and the apprenticeship

*How To Rebuild Humanity, Volume A10 (technical references). Additive supplement to original Vol10 Ch5 (How to Use This Library). The original is not edited. Written 2026-12-07T10:00Z.*

**Verification status: Draft; Calculation-checked by the author's scripts only.** Scripts: `review/calc/a10_ch5_library_size_copy_time.py`, `a10_ch5_curriculum_and_copy_error_model.py`, `a10_ch5_pointer_figure_reading_check.py` (outputs saved beside them as `.out.txt`). They read the starter archive and re-run the arithmetic; they do not test that a teaching plan works. Several inputs are **assumptions of this supplement** (words per hand-copied page, slip rate per copied number, age structure of a small community, reading speed); each is marked **[A]** and can be changed. No specialist review, no trial with a real class or copy team, no print proof. Not specialist-reviewed.

> **How to read this supplement.** Vol10 Ch5 is the chapter that tells a community how to use the library: reading orders (§3), a five-year apprenticeship (§4), lesson plans (§5), hand copying (§6), history (§7), failure modes (§8), worked examples (§9) and a toolkit (§14). Most of it is judgement, not arithmetic, and this supplement does not second-guess judgement. It does the parts that can be *counted*: how big the library is, how long copying takes, how many apprentices a small community can carry, how long the "common core" takes to read, and whether the chapter's own pointers and counts hold. Parts 1–2 give the findings. Parts 3–9 give methods you can use on paper. Parts 10–13 cover failure, upkeep, limits and the corrections proposed.

---

## 1. Purpose

Three planning sentences in Vol10 Ch5 carry numbers that a community will act on:

1. "A 400-page set takes a copyist 100–200 working days … A group of six copyists with checkers can produce a full copy in a winter term." (§6.5)
2. "Five years, in the pattern below" with "at most two apprentices per master", and Example B: "8 apprentices in the common core; two begin tracks in Year 2" in a hamlet of 40. (§4.2, §9.2)
3. The common core "about 15–20 hours of reading, spread over the first month." (§3.1)

A reader who plans a winter's copying or a school year from those sentences needs to know what they imply for the whole library, for a steady-state school and for a month of evenings. This supplement computes that, and checks the chapter's pointers and internal counts while doing so.

## 2. Findings in one table

| # | What was checked | Result | Where in this supplement |
|---|---|---|---|
| 1 | Size of the library (Vol01–Vol10 chapters, addenda included) | **1,086,352 words** in 60 chapter keys; 62 words are front matter outside any chapter | Part 4 |
| 2 | "400 pages" against the whole library | Whole library is **5.4 to 10.9 times** 400 pages (2,173 to 4,346 pages at 500 to 250 words a page **[A]**) | Part 4 |
| 3 | Six copyists, 400 pages, "a winter term" | **True and conservative**: 17–33 working days at 2–4 pages a day. **Not true for the whole library**: 91–362 working days for six copyists across the assumed page sizes | Part 4 |
| 4 | §6.10 priority list as written | Item 3 (V10C1–C4 whole) is 157,703 words, **61 % of items 1–3**; copying it whole costs more than all safety and food chapters together | Part 4 |
| 5 | Yearly pattern (§4.3): 20 + 12 + 8 + 8 weeks | Sums to 48; calendar months give 52.3 weeks; the 2–4 "rest and review" weeks fit only if they sit **inside** the terms | Part 5 |
| 6 | Example B: 8 apprentices a year in a hamlet of 40 | If repeated each year, five cohorts of 8 = **40 apprentices = the whole hamlet** | Part 5 |
| 7 | Common core "15–20 hours" of reading | **Holds as a reading-time budget**: 9.0–18.0 h for all 12 listed items at 300–150 words a minute, whole chapters; the glossary and quick cards are look-up works, so the real read is 5.1–10.2 h | Part 6 |
| 8 | Pointers | 145 internal "Section n" pointers: all resolve except the range end "Sections 1–13" (sections 11–13 do not exist). 102 external "V#C# §n" pointers: **0 not found**, 35 in the named chapter, 67 to addenda (label exists in the volume) | Part 7 |
| 9 | Quoted figures from V8C4-p3 and V7C6-p3 | Present in the cited chapters (80 days, 93 %, 82 %, 15 %, 450–500 person-days, twelve months, 2–3 hours); **presence only, not re-derived** | Part 7 |
| 10 | Internal counts | §5.3 is called "first ten skills" and has **12** rows; §5.4 weeks 1–12 have no gap; §8.1 has 39 sequential rows; numbered sections run 1–10 then 14 | Part 7 |
| 11 | Digit-sum ("casting out nines") as a number check on copies | Misses every adjacent swap (36/63, 12/21, 47/74 all agree mod 9); a mod-11 check digit is stronger (see C-A07-30) | Part 8 |

## 3. Principles, prerequisites, materials and tools

**Principles.**

1. Count before you plan. A copying team that does not know the size of the job will start at page 1 of Volume 1 and run out of winter in Volume 3.
2. Every planning figure here is a *range with an assumption attached*. Write the assumption in the margin next to the result.
3. A number that decides a person's safety (a dose, a temperature, a quantity of bleach) is checked more often than prose. The checker's time is proportional to the count of such numbers, not to the page count (Part 8).
4. Teaching capacity is limited by masters, not by willing learners (Part 5).
5. A planning table is a first draft; revise it after the first cohort or the first winter.

**Prerequisites.** Whoever runs the plan can count, multiply and divide with pencil and paper (V7C1 Parts 1–2); can read the library's chapter key (V10C3); has the actual page size and handwriting of the copyists in front of them.

**Materials.** Paper or any writing surface; pencil, ink or charcoal; a ruled ledger; a tally sheet (Part 4.4); a small set of counters (pebbles, beans, notched sticks) for the count of pages and numbers.

**Tools and how to make them.** *Ruler for page lines:* a straight-edged strip of wood or card with notches cut at the line pitch. *Tally sheet:* rule a page into columns "page | lines | marked numbers | copyist | reader | checker | date". *Word counter for a page:* count the words in five typical lines, multiply by the lines per page; do this on three pages and average. No manufactured part is needed anywhere in this chapter.

**Substitutions.** Any units the community uses can replace "pages": use "sheets" or "tablets" with their own words-per-unit count (Part 4.2). Reading speed can be replaced by a measured one: read one page aloud-in-the-head with a timer (pendulum or counted breaths) and count the words.

## 4. Part A — How big is the library, and how long does it take to copy?

### 4.1 What was counted

The scripts read every chapter of Vol01–Vol10 from the starter archive and counted whitespace-separated tokens, including table bars and markdown marks (a slight overcount, a few per cent). A chapter runs from its own heading to the next chapter heading, so pass addenda that follow a chapter are inside that chapter's count, which matches the library's "bind each addendum directly after its chapter" rule (Vol10 Ch5 §2.2).

| Volume | Words | Share |
|---|---|---|
| V1 | 65,804 | 6.1 % |
| V2 | 76,947 | 7.1 % |
| V3 | 59,652 | 5.5 % |
| V4 | 57,403 | 5.3 % |
| V5 | 59,455 | 5.5 % |
| V6 | 63,187 | 5.8 % |
| V7 | 76,992 | 7.1 % |
| V8 | 155,144 | 14.3 % |
| V9 | 275,548 | 25.4 % |
| V10 | 196,220 | 18.1 % |
| **All** | **1,086,352** | 100 % |

Volumes 8–10 are 57.7 % of the words. The "survival core" in Volumes 1–3 is 202,403 words, 18.6 %.

### 4.2 Formulas

Let *W* be words to copy, *w* the words on one finished page **[A]**, *r* the pages one copyist finishes per working day **including the reader and checker's time** (Vol10 uses 2–4), and *n* the number of copyists working in parallel with their own readers.

- Pages: **P = ⌈W / w⌉**
- Working days for a team: **D = ⌈P / (n · r)⌉**
- Pages a team finishes in a term of *T* working days: **P_term = n · r · T**

*Worked example (checked in the script).* The §6.10 item 1 chapters (V1C1, V1C1b, V1C3, V1C4, V3C1, V3C2) hold 55,674 words. At *w* = 350 **[A]**: P = ⌈55,674 / 350⌉ = 160 pages. One copyist at *r* = 3: D = ⌈160/3⌉ = 54 days. Three copyists: ⌈160/9⌉ = 18 days. Two copyists in a 100-day winter term finish 2 × 3 × 100 = 600 pages.

### 4.3 The priority list (§6.10) costed

Whole chapters are counted where §6.10 names a chapter; where it names only sections (V1C1b "the quantity, treatment, storage and well-safety sections", V6C6 "§1–§8") the whole chapter is counted, which is an upper bound. One copyist, *w* = 350 **[A]**:

| Through item | Cumulative words | Pages | Days at 4 / 3 / 2 pages a day |
|---|---|---|---|
| 1 Safety tables (V1C1, V1C1b, V1C4, V3C1, V3C2, V1C3) | 55,674 | 160 | 40 / 54 / 80 |
| 2 Seed, preservation, livestock (V2C1, V2C3, V2C5) | 99,566 | 285 | 72 / 95 / 143 |
| 3 Quick cards, timeline, glossary, trees (V10C2, C1, C3, C4) | 257,269 | 736 | 184 / 246 / 368 |
| 4 Shelter, fire-break, winter house (V1C2, V6C3, V6C6, V6C1) | 300,467 | 859 | 215 / 287 / 430 |
| 5 Governance and conflict (V8C1, V8C2) | 330,901 | 946 | 237 / 316 / 473 |
| 6 Mathematics and teaching (V7C1, V7C6) | 360,741 | 1,031 | 258 / 344 / 516 |
| 7 Craft (V4C1, V4C2, V4C3, V6C2) | 402,043 | 1,149 | 288 / 383 / 575 |

(Plate **A10-P08** draws this table. Tables for 250 and 500 words a page are in the script output.)

**What it shows.**

- Items 1 and 2 (safety, seed, food) are 285 pages: **72–143 days for one copyist, 12–24 days for six.** That is a realistic first winter job.
- Item 3 is the trap. The four Volume 10 chapters are 157,703 words, **61 % of everything in items 1–3**, because V10C2, V10C3 and V10C4 are long (39,916; 30,066; 55,468 words). Copied whole, they cost 1.6 times the safety and food chapters (items 1–2) together. Items 1 and 3 overlap in purpose (V10C2 cards repeat the dose and temperature tables); a community with one copy team should copy the **cards and the timeline one-pager**, the **trees for water, carbon monoxide, and first aid**, and leave the glossary to be rebuilt by hand index later (A10 Ch3 supplement, hand-index method). This is a recommendation of this supplement, proposed as C-A10-27; the original order is not changed.
- A whole-library copy at 350 words a page is 3,104 pages: **129–259 working days for six copyists, 65–129 for twelve** (91–362 for six across 500–250 words a page).

### 4.4 Checker workload: count the numbers, not the pages

§6.5 step 3 says to underline every dose, time, temperature, ratio and quantity and to have a second person re-read each. How many numbers is that? A regular-expression count of number-plus-unit tokens (an approximation; it misses bare numbers and over-counts ranges) gives:

| Chapter | Words | Unit-numbers | Per 1,000 words |
|---|---|---|---|
| V1C1 Threat assessment | 4,563 | 53 | 11.6 |
| V1C1b Water | 9,859 | 286 | 29.0 |
| V1C3 Fire | 9,032 | 84 | 9.3 |
| V1C4 First aid | 9,330 | 152 | 16.3 |
| V3C1 Hygiene | 10,217 | 184 | 18.0 |
| V3C2 Sanitation | 12,673 | 338 | 26.7 |
| **Item 1 total** | 55,674 | **1,097** | 19.7 |

At roughly **20 marked numbers per 1,000 words**, a 350-word page carries about 7 (compare the 7 marked numbers on the sample tally in §6.5). If the second reader checks each marked number in 20 seconds **[A]**, item 1 needs 1,097 × 20 s ≈ 6.1 hours of pure number-checking, small beside the copying but not beside the discipline: the check is skipped first when people are tired. Put it on the tally sheet so that a missing check is visible.

**Tally sheet (copy this page).**

```
Chapter ________  page ___ of ___   source: master / first-generation copy (circle)
Lines: ____   Marked numbers: ____   (list: ______________________________)
Copied by ____  Read back by ____  Numbers checked by ____  Date ______
Errata found on this page: ______________________________________
```

### 4.5 Four operating conditions

| Condition | Who and what | Plan |
|---|---|---|
| **Standard** | 6–12 literate copyists with readers and checkers, paper and ink available, a heated room, one winter term of 100 working days | Items 1–2 in the first 3 weeks (285 pages ÷ 6 copyists ÷ 3 pages = 16 days). Then item 3 as cards-and-trees, then items 4–7. Whole library in 1–2 terms (129–259 working days for six at 350 words a page). Keep a master that is never lent out |
| **Resource-constrained** | 2 copyists, scarce paper, one candle-hour of light a day in deep winter | Items 1–2 only (285 pages): 2 × 3 pages × 100 days = 600 pages per term covers them more than twice over. Copy on both sides of reclaimed paper; copy numbered steps and tables before explanation (§6.10 rule). Do not start item 3 until items 1–2 are checked |
| **Emergency** | One literate person plus one reader, weeks not months | Copy only the **tables of quantities and the safety rules** of items 1–2 (not the explanations): roughly one page in five of those chapters **[A]**, about 57 pages, 15–20 working days at 3 pages a day. Tally every page. Accept that errata will be found later |
| **Last resort** | One person, one evening a week, one sheet | Copy a single page: the water treatment quantities and the carbon monoxide rule, and the community alarm code and muster point. Check every number twice and keep the page where the next person will find it |

## 5. Part B — Apprenticeship: hours, calendar and how many learners a small community can carry

### 5.1 The yearly pattern against the calendar

§4.3's terms are 20, 12, 8 and 8 weeks = **48 weeks**, plus "2–4 weeks of rest and review around midwinter and midsummer" = 50–52. The calendar months named (Nov–Mar, Apr–Jun, Jul–Aug, Sep–Oct) contain 21.7, 13.0, 8.9 and 8.7 weeks = **52.3**. The difference is about 4 weeks, so the rest weeks fit only if they fall *inside* the terms (they are listed as "around midwinter and midsummer", which suggests they do). The reader should write the rest weeks into the term dates when drawing up a timetable; otherwise the year has 4 unused weeks or a 56-week plan. Proposed as a clarifying note (C-A10-29).

### 5.2 Hours a year

Using the chapter's own weekly hours:

| Learner | Rule in §4.2–4.3 | Hours a year |
|---|---|---|
| Adult or 16+, full pattern | Winter 20 wk × 25–30 h; 28 wk × 40–50 h | **1,620 to 2,000** |
| Age 16–17 | Up to about 40 h in peak season; assume winter at 30 h | up to 1,720 |
| Under 16 | 30 h a week at most, combined school and work, one rest day | at most **1,440** (48 weeks × 30 h) |
| Five years (adult / under-16 cap) | | 8,100–10,000 / 7,200 |

Two checks. (a) A 50-hour week with a rest day is 8.3 hours on each of six working days, long for hand work with edged tools; the chapter's own warning ("exhausted people make fatal mistakes") applies at the top of the range. (b) The teaching spine of one hour a week for 48 weeks is 48 hours a year, 144 hours over Years 3–5, small enough to keep in every track.

### 5.3 How many apprentices can a community carry?

Vol10's limits are: formal entry from about age 14; at most two apprentices per master at a time; a five-year course (§4.2). The count of people in the pipeline follows from the size of the yearly intake *c*:

- Apprentices at once, steady state: **A = 5c**
- Masters needed for the track years (3–5), at two apprentices each: **M = ⌈3c / 2⌉**
- Share of the community in training: **A / N**

*Worked example.* A hamlet of 40 (Example B) that takes in c = 2 a year has A = 10 apprentices (25 % of the hamlet) and needs M = 3 masters; at c = 8 it has A = 40 apprentices, the whole hamlet, and needs 12 masters (30 %).

| Community N | c = 1 | c = 2 | c = 4 | c = 8 |
|---|---|---|---|---|
| 15 | 5 apprentices (33 %), 2 masters | 10 (67 %), 3 | — | — |
| 30 | 5 (17 %), 2 | 10 (33 %), 3 | 20 (67 %), 6 | — |
| 40 | 5 (12 %), 2 | 10 (25 %), 3 | 20 (50 %), 6 | 40 (100 %), 12 |
| 100 | 5 (5 %), 2 | 10 (10 %), 3 | 20 (20 %), 6 | 40 (40 %), 12 |
| 300 | 5 (2 %), 2 | 10 (3 %), 3 | 20 (7 %), 6 | 40 (13 %), 12 |

Example B says "8 apprentices in the common core; two begin tracks in Year 2." Read as a **one-time first cohort** it is fine. Read as an annual intake it is not sustainable in a hamlet. The age structure points the same way: in a stationary population with a life expectancy of 50–70 years **[A]**, only 7–10 % of people are aged 14–18, so a hamlet of 40 has about 3–4 such people. The first cohorts must therefore be **adults**, which §4.8 already allows ("the 'apprentices' may be adults"), and an adult learner is a lost worker for the days spent in school (Part 5.4).

*Two per skill.* With four tracks and the rule "at least two certified in each critical skill", the community needs 8 journeymen. With one new journeyman per track per year, the first appears at the end of Year 5 and the second at the end of Year 6: **full two-per-skill cover cannot occur before the end of Year 6**, even in a community that starts all four tracks together.

### 5.4 Cost of training in the labour budget

V8C4-p3 §27 (quoted, not re-run here) finds that a band of 30 uses about 93 % of its labour on survival work, leaving about 2 person-equivalents (7 %) as a year average. Ten apprentices at c = 2 (33 % of 30) cannot be paid for from that slack. The practical consequences are those the chapter already states in §4.1 item 9 and §4.8: train in the November–April slack; stop lessons in the crunch fortnights; shrink to the common core plus one or two tracks.

### 5.5 Four operating conditions

| Condition | Plan |
|---|---|
| **Standard** (100+ people, masters in several trades) | Full five-year pattern with c = 2–4; masters at most two apprentices each; one cohort in the common core; report the apprentice share (A / N) at the annual review. Keep the under-16 cap and hazard list (§4.2) |
| **Resource-constrained** (30–50 people) | c = 1 a year; common core for all ages, one track at a time, chosen by greatest need; use the winter slack; adults enter by assessment. A / N held under about 15 % **[A: author's planning limit, not from Vol10]** |
| **Emergency** (about 15 people) | No tracks yet: common core for everyone; train **two people in each of two skills** (Example D); masters are the book plus any visitor; practise in low-risk settings; keep case logs |
| **Last resort** (one competent person, one learner) | One-to-one apprenticeship on the single most needed skill; shadow before doing; no hazardous work for anyone under 16; write down what was learned so a second learner can start from the notes |

## 6. Part C — Is "15–20 hours of common-core reading" right?

The core in §3.1 has 12 items. Counting whole chapters (addenda included) and V10C1 §0–§5 only:

| Item | Words | 150 wpm | 238 wpm | 300 wpm |
|---|---|---|---|---|
| V1C1 Threat assessment | 4,563 | 0.51 h | 0.32 h | 0.25 h |
| V1C1b Water | 9,859 | 1.10 h | 0.69 h | 0.55 h |
| V10C1 §0–§5 | 5,295 | 0.59 h | 0.37 h | 0.29 h |
| V1C2 Shelter | 12,875 | 1.43 h | 0.90 h | 0.72 h |
| V1C3 Fire | 9,032 | 1.00 h | 0.63 h | 0.50 h |
| V1C4 First aid | 9,330 | 1.04 h | 0.65 h | 0.52 h |
| V3C1 Hygiene | 10,217 | 1.14 h | 0.72 h | 0.57 h |
| V3C2 Sanitation | 12,673 | 1.41 h | 0.89 h | 0.70 h |
| V1C6 First 90 days | 9,127 | 1.01 h | 0.64 h | 0.51 h |
| V3C6 Mental health | 9,212 | 1.02 h | 0.65 h | 0.51 h |
| V10C2 Quick cards | 39,916 | 4.44 h | 2.80 h | 2.22 h |
| V10C3 Glossary | 30,066 | 3.34 h | 2.11 h | 1.67 h |
| **All 12** | 162,165 | **18.0 h** | 11.4 h | 9.0 h |
| Ten read-through chapters (no V10C2, V10C3) | 92,183 | 10.2 h | 6.5 h | 5.1 h |

Formula: **hours = words / (wpm × 60)**.

**Result.** The chapter's 15–20 hours is *consistent* with the sizes: reading everything listed at a slow study pace (150 wpm) takes 18 hours; at a normal pace 11 hours. Because V10C2 and V10C3 are look-up works rather than read-through texts, the true reading is about 6.5–10 hours, and the "15–20 hours" leaves time for study, discussion and practice. Note that the figures count whole chapters; §3.1 asks for only parts of V1C1b and V3C2, so they are upper bounds. The chapter's "spread over the first month" is easy: 18 hours is 36 minutes a day over 30 days.

*Speed inputs.* 238 wpm is recalled as the mean adult silent-reading rate for non-fiction from a published meta-analysis (Brysbaert 2019); it was **not re-opened this run and is unverified**. 150 wpm is the author's slow study-reading assumption **[A]**. Better than either: time one reader on one page from the actual chapter and use that rate.

**What the numbers do not cover.** Reading is not learning. First aid, fire safety and water treatment must be *practised* (§4.4 sign-off, §5.3). The reading budget is the time a person needs to *see* the text once.

## 7. Part D — Pointer and consistency check of Vol10 Ch5

Script `a10_ch5_pointer_figure_reading_check.py`; text of Ch5 is lines 10,646–12,615 of the original Vol10 (38,517 words including addenda and logs).

**Internal pointers.** 145 "Section n" pointers in the main text; all resolve to a Ch5 heading except the range end in §14.1: *"Sections 1–13 explain what to read, teach, copy and watch for."* The numbered sections run **1–10, then 14**; 11–13 do not exist, so "1–13" should read "1–10" (C-A10-24).

**External pointers.** 102 "V#C# §n" pointers: 35 resolve to a heading with that label inside the named chapter, 67 point at an addendum (V8C4-p3, V9C5-p3, V7C6-p3 and others) whose label exists somewhere in that volume, and **0 are missing**. *Limit:* the script confirms that a heading with that number exists; it does not confirm that the pointer is the right one of two such headings, nor that the content matches.

**Quoted figures.** Presence in the cited chapter span: reserve about 80 days (12 hits in V8C4), 93 % (6), 82 % (1), 15 % (2), 450–500 person-days (1), "twelve months" scribe course (1), 2–3 hours copying (3), CPR at V1C4 §6.6 (9), 20 May and 1 June frost dates on the V10C2 card (10 and 7). Also present: a **10 cm ice figure** in V1C6 (2 hits), V6C5 (10) and V1C1b (6), which Ch5 §1.4 flags as wrong and replaces with 15 cm on foot, 20 cm for a group, 25–30 cm for a horse and sled. Presence is not correctness: this supplement did not re-derive the V8C4-p3 labour model, and ice thickness is a safety matter for source-checking (A10 Ch4 supplement, A10 Ch2 supplements).

**Internal counts.**

- §5.3 is headed "Teaching the first ten skills" and lists **12** (rows 11 and 12 were evidently added later): retitle (C-A10-25).
- §5.4 teacher's course weeks 1–2, 3–4, 5–6, 7–8, 9–10, 11, 12 cover 1–12 with no gap.
- §8.1 failure-mode table has 39 numbered rows, 1 to 39, sequential.
- §14 intro cites "Sections 1–13" (above).

## 8. Part E — Copy errors: why "copy from the master", and what check to use

§6.5 says errors accumulate when copies are made from copies and that the master exemplar should be the source. A small model shows how much.

**Model [A].** Let *s* be the chance that one marked number is slipped when copied (assume 1 in 200 **[A]**); a reader catches a slip with probability *d* **[A]**; the checker likewise. The residual error per copy is **e = s · (1 − d)²**. Copying from the master each time gives an expected number of wrong numbers **N · e** in every copy. Copying from the latest working copy makes errors cumulative: after *g* generations, expected wrong = **N · (1 − (1 − e)^g)**, approximately **g · N · e** when e is small.

*Worked example* (N = 1,097 marked numbers, the §6.10 item 1 chapters):

| Reads catch (d) | e per copy | Master, any copy | Chain, 3 generations | Chain, 10 generations |
|---|---|---|---|---|
| 0 % | 5.0 × 10⁻³ | 5.5 wrong | 16.4 | 53.6 |
| 70 % | 4.5 × 10⁻⁴ | 0.49 | 1.48 | 4.93 |
| 90 % | 5.0 × 10⁻⁵ | 0.055 | 0.165 | 0.548 |

At 70 % detection, a set copied through ten generations carries on average **5 wrong numbers** in the safety chapters against **0.5** for a copy made directly from the master; for dose and temperature tables, one wrong number is the failure. The figures depend entirely on the assumed *s* and *d*; use the *ratio* (chain is *g* times worse), not the absolute counts. Measure *s* locally: have a copyist copy 200 marked numbers and count slips.

**Which check?** The tally (§6.5 step 4) counts numbers per page and so catches a **dropped or added** number but not a **changed** one. "Casting out nines" (V7C1 §1.3) detects most single-digit changes but **never detects a swap of adjacent digits**: 36 and 63, 12 and 21, 47 and 74 all have the same digit sum mod 9. Readers should therefore (a) have the reader read every marked number aloud and the checker tick it against the master; and (b) for tables whose entries are used as a code or ledger, use a stronger check such as the mod-11 check digit proposed in the A07 register (C-A07-30). The A08 register (C-A08-13, C-A08-14) models how many separate copies and how many "double-copied numbers" are needed; a community that follows both will have fewer errors than either rule alone.

## 9. Part F — Using the three methods together: a worked planning page

*Case.* A hamlet of 40, month 1 of the first winter, with one written set of V1–V3 only, 3 literate adults who can copy, 2 teenagers, no masters.

1. **Count.** Items 1–2: 285 pages at 350 words a page **[A]** (measure the real word count of a copyist's page first).
2. **Copy team.** 3 copyists at 3 pages a day: ⌈285 / 9⌉ = 32 working days, about 6 weeks. Two teenagers act as readers and are trained as checkers on the tally sheet (they are over 14, below the under-16 hazard limits; reading and checking is not hazardous work).
3. **Teach.** Common core for everyone, 18 hours of reading at 150 wpm spread over the month; read aloud in the evenings for those who read slowly or not at all.
4. **Apprentices.** First cohort c = 2 chosen from adults by assessment. Two masters needed in the track years only. Check A / N = 10 / 40 = 25 % at the annual review.
5. **Write the assumptions** (page size, slip rate, reading speed) at the top of the planning page and revise them with measured values in week 4.

## 10. Failure modes and troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Copying falls behind by week 3 | Page size or rate was optimistic (e.g. 250 words a page, 2 pages a day) | Re-measure; add a copyist or cut the list to items 1–2; do not skip the number checks to catch up |
| Checks "keep getting skipped" | Tally sheet not used; checker tired | Make the checker a separate person from the reader; no page goes to the shelf without a signed tally |
| Two copies disagree on a number | One is a copy of a copy | Master wins (§6.11); if the master is wrong, fix the master first, then the rest; record on the errata sheet |
| Apprentices outnumber masters four to one | Intake too large (Part 5.3) | Cut the next intake; stop new entries until a master is free (§4.2: more than four per master cannot be supervised safely) |
| Teachers exhausted in November | Training piled on top of harvest/storage | Move lessons to the slack months (§4.1 item 2); stop formal lessons in the crunch fortnights |
| The reading plan stalls at the glossary | A look-up work was scheduled as reading | Take the glossary and quick cards off the reading list; teach "how to look things up" in one session |

## 11. Maintenance, resource use, environmental limits and risks

- **Maintenance.** Re-measure page size, copying rate, slip rate and reading speed after each term; update the planning page; compare errata sheets first when two sets are compared (§6.11). Re-run the counts when a chapter is added or an addendum bound in: the word counts here are for the archive as extracted in this run.
- **Resource use.** Whole library at 350 words a page is about 3,100 sheets of one-sided writing space (1,550 sheets two-sided); priority items 1–2 are 285 pages (about 143 sheets two-sided). Candle or lamp hours, ink and paper per page are not computed here; **unverified**.
- **Environmental limits.** The library's frame is central Alberta (V10C1). Keep the master dry and in a room that does not freeze or flood; fire is the main risk to paper (§6.7). This supplement makes no claim about how long any paper or ink lasts in a given store; that needs a local test.
- **Risks.** (1) An error in a dose, quantity or temperature copied into a safety page. (2) Over-training: more apprentices than masters leads to unsupervised hazardous work. (3) Over-confidence: a planning table is not a test. (4) Fatigue: long copying stretches and 50-hour weeks. Banner for any safety page printed from this work: **Not specialist-reviewed.**

## 12. Corrections and notes proposed (additive; originals unchanged)

| ID | Where | Original | Proposed note | Basis | Tier type |
|---|---|---|---|---|---|
| C-A10-24 | Vol10 Ch5 §14.1 | "Sections 1–13 explain…" | Sections are numbered 1–10 then 14; write "Sections 1–10" | Script (internal pointer check) | Tier 1 type (internal consistency) |
| C-A10-25 | Vol10 Ch5 §5.3 | "Teaching the first ten skills" with a 12-row table | Retitle "first twelve skills" or mark rows 11–12 as additions | Script (row count) | Tier 1 type |
| C-A10-26 | Vol10 Ch5 §6.5 | "400-page set … 100–200 days … six copyists … a winter term"; "whole library far larger" | Add the size: whole library about 1.09 million words, 2,173–4,346 pages at 500–250 words a page; six copyists need 91–362 working days; the 400-page claim holds for a 400-page set | Script; words per page assumed | Proposed; inputs assumed |
| C-A10-27 | Vol10 Ch5 §6.10 item 3 | Copy V10C2, C1, C3, C4 | Whole chapters are 157,703 words (61 % of items 1–3); copy the quick cards, timeline one-pager and selected trees first; rebuild the glossary by hand index | Script | Proposed; judgement involved |
| C-A10-28 | Vol10 Ch5 §9.2 Example B; §4.2 | "8 apprentices in the common core" | State that 8 is a first cohort; a yearly intake of 8 for five years fills a hamlet of 40; use c = 1–2; state the age-structure limit (7–10 % aged 14–18 **[A]**) | Script (pipeline model) | Proposed; model assumed |
| C-A10-29 | Vol10 Ch5 §4.3 | Terms 20 + 12 + 8 + 8 weeks plus 2–4 rest weeks | State that the rest weeks lie inside the terms (calendar months give 52.3 weeks) | Script | Tier 1 type |

None of these is approved; DECISION-002 sets the tiers. They are logged in `registers/CORRECTION-REGISTER.md`.

## 13. Cross-references, sources and verification

**Cross-references.** Vol10 Ch5 §3.1, §4.2–4.3, §6.5, §6.10, §9.2, §14.1; Vol10 Ch2 quick cards and A10 reference cards R10-01 to R10-05 (development/reference); A10 Ch3 supplement (hand-index method; pointer check for Ch3); A10 Ch1 supplement (timeline arithmetic); V7C1 §1.3 (casting out nines); V7C6-p3 (scribe course, copying stretch); V8C4-p3 §25–§29 (reserve, 30-person band, monthly labour); registers C-A07-30 (mod-11 check digit), C-A08-13 and C-A08-14 (copy survival and two-teller model).

**Sources used.** The starter archive only (Vol01–Vol10 originals and the editorial addenda inside them), read by script. No web page was opened this run. The reading-rate figure of 238 wpm is recalled, not verified. Page size, copying rate (taken from Vol10), slip rate, detection rate, age structure and checker speed are assumptions or Vol10's own planning figures, not measurements.

**Verification status.**

| Item | Level |
|---|---|
| Library word counts, page and day tables, hours-a-year table, pipeline table, reading-time table, pointer and count checks | **Calculation-checked** by the author's scripts (outputs saved); not independently re-run by a second person |
| Copy-error model | Draft; illustrative; assumed inputs |
| Reading speeds | Draft; one recalled, unverified source |
| Teaching and copying plans | Draft; never tried with a real group; not specialist-reviewed |

**Not done.** V8C4-p3 labour figures not re-derived; the pointers were not read for correctness of content; hand-copying rates not tested; paper, ink and light needs not computed; the Ch5 history cases (§7) and failure-mode list (§8) are not checked; no independent re-run, specialist review, physical test or print proof.

**Plate.** A10-P08, `development/illustrations/A10/A10-P08-copy-days-vs-priority-list-20261207T000000Z.svg` (780 × 450 units; axes: cumulative pages 0–1,200, working days 0–600; three lines at 2, 3 and 4 pages a day; points 1–7 mark the §6.10 items). Generated by `a10_ch5_library_size_copy_time.py`.
