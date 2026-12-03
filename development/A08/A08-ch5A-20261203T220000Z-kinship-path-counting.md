# A08 Chapter 5A — Reading a family tree: computing relatedness and inbreeding on paper

Status: DRAFT. Extends Vol08 Ch5 sections 3.1 to 3.5, 15.3 and Template A/G (original text preserved unchanged in the archive). Arithmetic verified by script (review/calc/A08_kinship_calc.py), with two independent methods that agree. Not specialist-reviewed (no clinical geneticist or demographer has read it). Not publication-approved.

## 1. Purpose
To let a community, with paper, pencil and a family tree, work out how closely related any two people are and what the inbreeding coefficient F of their child would be. The aim is better-informed free choices and good records, never control over people. Vol08 Ch5 gives a table of F for common relationships; this chapter gives the method behind the table so that unusual cases (half-cousins, repeated marriages inside one family, relatives married twice over) can be worked out by anyone who can add and halve numbers.

## 2. Principles
F is the chance that the two copies of a gene in a child are copies of the same gene in a shared ancestor.
Each parent-to-child step passes on one of two copies, so a given gene survives one step with probability 1/2. A chain of steps multiplies the halves.
For two parents with a common ancestor A: follow the line from the father up to A (n1 steps) and from the mother up to A (n2 steps). A particular gene of A reaches the father along its line with chance (1/2)^n1 and reaches the mother with chance (1/2)^n2. A carries two genes (one from each of its own parents); the gene that reaches the father and the gene that reaches the mother are the same one of those two with chance 1/2. Multiplying gives (1/2)^(n1+n2) × 1/2 = (1/2)^(n1+n2+1).
If A is itself inbred (F_A above zero), A's two genes may already be copies of each other, which raises the chance by the factor (1 + F_A).
**Formula (Wright's path method): F = Σ over every separate path through every common ancestor of (1/2)^(n1+n2+1) × (1 + F_A).**
Add the paths, one term per ancestor per route. Do not count the same line twice.
This is the standard textbook formula. It was confirmed against several breeders' and teaching pages on 2026-12-03 (secondary sources only; no primary paper was read this run) and independently checked in code by a second method (Section 9).

## 3. Prerequisites
Vol08 Ch5 section 3.1 (what F means), 3.5 (the pedigree book) and Templates A, B and G. The consent-first rules in section 4.5 of that chapter apply to everything here. Knowing how to halve a fraction (1/16 → 1/32) and add fractions with the same bottom number.

## 4. Materials
Paper, pencil, ruler, an eraser. A family tree sheet (Template G of Vol08 Ch5). Optional: a slate or board for explaining a tree to a group; a row of beans or pebbles to mark ancestors you have counted.

## 5. Tools and how to make them
- **Ancestor strip.** A paper strip 4 cm wide and about 30 cm long, marked in 5 cm steps and labelled "parents, grandparents, great-grandparents, 2×great-grandparents, 3×great-grandparents, 4×great-grandparents". Lay it along the left edge of the family tree so you do not lose count of the generation. No manufactured part is needed.
- **Fraction card.** Write the table in Section 10 on one card; keep it with the pedigree book.

## 6. Substitutions
No paper: scratch the tree in sand or on a slate; copy it to bark or paper as soon as possible. Names uncertain: use a mark for an unknown person and a note ("father thought to be X, confidence low"); never guess silently (see Vol08 Ch5 section 16.4).

## 7. Procedure (standard conditions)
**Step 1. Draw the child and the two parents** as three boxes (circle = female, square = male is a common convention; any two clear shapes work). Label each box with a name and birth year.
**Step 2. Draw each parent's parents, then theirs,** upward, until you find the same person (or couple) on both sides. If the same person appears on both sides, you have found a common ancestor.
**Step 3. List common ancestors.** If a couple is shared, list each member separately (two ancestors). A full-sibling pair shares two parents: two ancestors.
**Step 4. For each common ancestor count n1 and n2.** n1 = number of arrows (parent to child steps) from the father up to that ancestor. n2 = the same from the mother. Count steps, not people. A parent is 1 step; a grandparent is 2.
**Step 5. Compute (1/2)^(n1+n2+1) for each route.** Use the lookup in Section 10: the exponent is n1 + n2 + 1.
**Step 6. If the ancestor is himself or herself inbred** (his or her own parents were related) work out that ancestor's F first by the same steps, then multiply the route by (1 + F_A).
**Step 7. Add the routes** to get F for the child.
**Step 8. Write the result in the pedigree book** with the date, who did the working, and the tree used. Keep the worksheet, not just the answer.

## 8. Four operating conditions
- **Standard:** at least two generations of records (preferably four); the working checked by a second person; results read by the people concerned only, in private, first.
- **Resource-constrained:** records survive only from memory. Work with what can be named; record a confidence level beside each person; present results as "at least this related" (unknown relatives can only add to the number, never lower it).
- **Emergency (a very small group, fewer than about 30 people, no neighbours known):** the point of the arithmetic is to choose among the partnerships that exist, ordering them by F (lower is better) and sharing the trade-off openly. Vol08 Ch5 section 3.4 gives the order of acceptability (unrelated, then third cousins, second cousins, first cousins); never relax to sibling, parent-child or half-sibling pairing. Do not mistake this for a validated medical judgement: the risk figures are population averages.
- **Last resort (no records, no paper):** ask the two people and their elders whether they know of any shared grandparent. If yes, treat them as at least first-cousin related. Do not guess higher precision than that.

## 9. Formulas, worked examples and tables
**Worked example 1: first cousins.** A and B are brothers/sisters with the same two parents (G1, G2). A's child is the father of the new child; B's child is the mother. Father → A → G1: 2 steps. Mother → B → G1: 2 steps. n1 + n2 + 1 = 5; (1/2)^5 = 1/32. G2 is the second common ancestor: another 1/32. F = 1/32 + 1/32 = **1/16 = 6.25%** (matches Vol08 Ch5 section 3.1).
**Worked example 2: half-siblings** (one shared parent G). n1 = 1, n2 = 1, exponent 3: (1/2)^3 = **1/8 = 12.5%**.
**Worked example 3: full uncle and niece.** Father is the mother's uncle. The mother's grandparents are the father's parents. Father → his parent: 1 step. Mother → her parent → that grandparent: 2 steps. Exponent 1 + 2 + 1 = 4: 1/16 each, two ancestors: **1/8 = 12.5%**. (A half uncle-niece, with one shared grandparent, gives 1/16 = 6.25%.)
**Worked example 4: first cousins whose shared grandparents were themselves first cousins.** Each of the two routes is 1/32 × (1 + 1/16) = 1/32 × 17/16 = 17/512. Two routes: 17/256 = **0.0664 = 6.64%**, slightly above the plain first-cousin value of 6.25%. If the grandparents were half-siblings (F_A = 1/8): 9/128 = 7.03%.
**Worked example 5: double first cousins** (two brothers marry two sisters; their children marry). Four shared grandparents, each route exponent 5: 4 × 1/32 = **1/8 = 12.5%**. This is the same as half-siblings, so Vol08 Ch5 section 3.1 correctly groups them.
**Table 1. F of a child by parents' relationship** (non-inbred shared ancestors; checked by both methods in the script)

| Parents are | Common ancestors | Route exponent each | F (fraction) | F (%) |
|---|---|---|---|---|
| Full siblings | 2 (both parents) | 3 | 1/4 | 25 |
| Parent and child | the parent is the ancestor | see note | 1/4 | 25 |
| Half-siblings | 1 | 3 | 1/8 | 12.5 |
| Full uncle and niece (or aunt and nephew) | 2 | 4 | 1/8 | 12.5 |
| Double first cousins | 4 | 5 | 1/8 | 12.5 |
| Half uncle and niece | 1 | 4 | 1/16 | 6.25 |
| First cousins | 2 | 5 | 1/16 | 6.25 |
| Half first cousins | 1 | 5 | 1/32 | 3.125 |
| First cousins once removed | 2 | 6 | 1/32 | 3.125 |
| Second cousins | 2 | 7 | 1/64 | 1.5625 |
| Third cousins | 2 | 9 | 1/256 | 0.39 |

Note on parent and child: treat the child's parent as the common ancestor with n1 = 0 (the parent is the father) and n2 = 1, exponent 2, 1/4 (and see the recursive check in the script). This case is in the table for completeness and as a warning: never arrange it.
**Worked example 6. How many relatives are in the way?** If every couple has c surviving children and all marry outside the family, a person has 2(c−1) aunts and uncles by blood and 2(c−1)×c first cousins. For c = 3: 4 aunts/uncles and 12 first cousins (of whom about half are of the opposite sex, so about 6 candidates). This agrees with the planning range of 9 to 12 cousins in Vol08 Ch5 section 15.3. c = 2: 4 cousins. c = 4: 24 cousins.
**Worked example 7. How much does F raise the chance that a recessive condition shows up?** For a recessive variant with population frequency q, the chance a child is affected is q² + F·q·(1 − q).
At q = 0.01: unrelated parents 0.0001 (1 in 10,000); first cousins 0.000719 (about 1 in 1,400, 7.2 times higher); second cousins 0.000255 (2.6 times higher).
At q = 0.1 (a common variant): unrelated 0.01 (1 in 100); first cousins 0.0156 (1.6 times higher).
The ratio is largest for rare variants but the absolute chance stays small. Most children of first cousins are healthy; see Vol08 Ch5 section 3.2 for the cited risk range and its uncertainty. The assumption here is a single variant at a single locus with random mating; real families may carry specific variants that make their own risk higher or lower.
**Table 2. Chance of an affected child, recessive variant, by F** (q, F from the script)

| q (variant frequency) | F = 0 | F = 1/64 | F = 1/16 | F = 1/4 |
|---|---|---|---|---|
| 0.10 | 0.0100 | 0.0114 | 0.0156 | 0.0325 |
| 0.03 | 0.00090 | 0.00136 | 0.00272 | 0.00818 |
| 0.01 | 0.00010 | 0.00026 | 0.00072 | 0.00258 |
| 0.003 | 0.000009 | 0.000056 | 0.000196 | 0.000757 |
| 0.001 | 0.000001 | 0.000017 | 0.000063 | 0.000251 |

## 10. Quick lookup for the card
Exponent (n1 + n2 + 1) → route value: 3 → 1/8; 4 → 1/16; 5 → 1/32; 6 → 1/64; 7 → 1/128; 8 → 1/256; 9 → 1/512. Each route adds to the total; two routes of exponent 5 = 1/16.
Multiply a route by (1 + F_A) if its common ancestor is inbred.

## 11. Re-check of Vol08 Ch5 numbers (independent re-run, this run)
Arithmetic of the following was re-computed in the script and agrees with the original text: the 10-birth lopsided-sex probability 112/1024 = 10.9%; 20 births 1.18% and 30 births 0.14% (original: 1.2% and 0.14%); Ne from unequal sexes (40, 32, 17.5); Ne from family-size variance at N = 100 (99.5, 66.3, 49.8; original rounds to 66 and 50); every row of the closed-group inbreeding table in section 2.4 (differences under 0.5 percentage point and consistent with rounding); the F_ST table (0.20, 0.111, 0.048, 0.024); the effective-migrant example (Ne·m = 1.67, F_ST = 0.13; 15 spouses per 90 breeders for Ne·m = 5); the cousin counts of section 15.3. **No arithmetic error was found in these items.** Not re-run: the island-model recursion table of section 16.2, the stochastic survival models of 17.5, the pedigree simulation of 16.3, and the "Ne is about 0.3 × adults aged 20 to 45" planning ratio, which is an assumption and remains unverified.

## 12. Inspection and tests
Self-test: a second person draws the tree from the same facts and computes F independently; the two answers must agree. Cross-check: two routes through the same couple always give equal contributions. Sanity bounds: F for a child can never exceed 1/4 unless there are several overlapping routes. Paper-only walkthrough of Worked Example 4 is recommended before relying on this chapter. Not done: no user test with a real community.

## 13. Failure modes and troubleshooting
| Symptom | Likely cause | Fix |
|---|---|---|
| F comes out too low | A route missed: half-siblings, adoptions, unrecorded fathers | Add routes marked "possible"; report as "at least" |
| F comes out too high | One ancestor counted twice, or a couple counted as one person | List each ancestor once; separate a couple into two |
| Answer is not a power of 1/2 | Several routes added | Correct: add routes |
| Two people disagree | Different step counts | Draw the tree on one sheet and number the arrows |
| A person feels judged | Result shared in public | Tell the two people privately, in plain words; Template J of Vol08 Ch5 |

## 14. Maintenance
Update the family tree at each birth, death and union. Re-read Table 1 yearly with a new apprentice so that at least three people can do the working (Rule of Three, Vol08 Ch5 section 9.2). Store a second copy of the pedigree book in a different building.

## 15. Resource use and environmental limits
Paper and pencil only. Cold or damp: keep the pedigree book in a dry container; pencil survives damp better than ink. Records are the scarce thing; protect them from fire and mice.

## 16. Risks and ethics
This chapter is arithmetic about averages. It does not say any particular child will or will not be affected. It must never be used to force, forbid or shame anyone; a person already in a close-cousin union and their children are full members. Information is given privately and with consent, and nobody is to be ranked by "breeding value" (see the "must never do" row in Vol08 Ch5 section 1). The figures are population risks; families with a known inherited condition need individual advice from someone with training, if one can be reached. Genetic counselling and risk figures are not reviewed by a specialist (unverified for any clinical use).

## 17. Cross-references
Vol08 Ch5 sections 3.1 to 3.6, 4.2, 4.5, 15.3, 16.2, 16.4, Template A, G, J. Vol07 Ch1 (mathematics) for fractions. Vol03 Ch4 (births, children).

## 18. Sources and verification status
- Wright path-counting formula: confirmed in secondary sources on 2026-12-03 (creatures.com COI guide; ovinapp.com Wright coefficient calculator page; sporthorse-data.com article; excerpts only). Not confirmed against Wright 1922 or a textbook (unverified at source level).
- Independent check: two methods in review/calc/A08_kinship_calc.py (path counting and a recursive kinship function) agree on all eight relationship types in Table 1 other than parent-child, which was checked by hand only.
- Recessive risk q² + F·q(1−q): standard single-locus result; re-derived in the script; not specialist-reviewed.
- Verification level: calculation-verified for the arithmetic; source-verified at secondary level only; no specialist review, no field test.

## 19. Illustrations
A08-F01 (development/illustrations/A08/A08-F01-first-cousin-path-count.svg): first-cousin pedigree with the arrows numbered. Not to scale. Rendering not yet inspected in a print test.

## 20. Open items
Primary-source confirmation of the Wright formula; clinician or genetic-counsellor review of Table 2 wording; paper-only walkthrough by a non-specialist; drawing of a second figure (half-sibling and uncle-niece cases).
