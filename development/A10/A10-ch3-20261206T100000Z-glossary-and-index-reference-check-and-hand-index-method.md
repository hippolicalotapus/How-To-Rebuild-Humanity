# A10 Chapter 3 supplement A: Glossary and Master Index — reference check, and how to keep an index by hand

*How To Rebuild Humanity, Volume A10 (technical references). Additive supplement to original Vol10 Ch3 (Glossary & Master Index). The original is not edited. Written 2026-12-06T10:00Z.*

**Verification status: Draft; Calculation-checked by the author's scripts only** (`review/calc/a10_ch3_glossary_xref_check.py`, `a10_ch3_term_in_section_check.py`, `a10_ch3_index_method_numbers.py`, outputs saved beside them). The scripts test whether headings exist and whether a word occurs where the index points. They do **not** test whether a definition is correct. No specialist review, no independent re-run, no print proof, no physical test.

> **How to read this supplement.** Part 1 says what the check found about the *existing* Ch3, so that a reader knows how far to trust its "✔" marks. Parts 2–10 teach the reader how to build, check and repair a glossary and index **by hand, on paper**, with no computer — the skill that keeps a printed library usable when the original files cannot be searched. Every number is in a script; a person with pencil and paper can repeat the small ones (Part 6).

---

## 1. What this supplement checks (purpose)

Original Vol10 Ch3 is a 2,100-line glossary, subject index, chapter key and materials list. In the starter archive it holds **726 glossary entries, 588 table rows, 2,278 chapter-code mentions and about 30,000 words** (script `a10_ch3_index_method_numbers.py`). Its opening note says "✔ = section checked against the chapter text; [CHECK] = verify next pass."

Three questions are tested here, each by script against the text of Vol01–Vol09 in the starter archive:

1. **Does the cited section exist?** (Heading-existence check.)
2. **Is the cited section the one that talks about the term?** (Term-in-section check; weaker, flags for a person to read.)
3. **Which parts of the key cannot be tested by heading at all?**

The index is the part of the library that every other volume depends on to be found. A wrong pointer for "Tourniquet" costs minutes when minutes matter, so the check is worth doing even though it is mechanical.

## 2. Findings on the existing Ch3

### 2.1 Reference existence (script 1)

Of **1,458** section references of the form "V#-C# §x" or "V#-C# Part x" found outside the chapter-key table:

| Result | Count | Share |
|---|---|---|
| Label is a heading inside the named chapter's heading span | 1,367 | 93.8 % |
| Label exists elsewhere in the same volume file (chapter has no own heading, is the "w" water chapter, or the span differs) | 90 | 6.2 % |
| Label not found anywhere in that volume | 1 | 0.1 % |

The single "not found" is a parsing artefact: the line quotes another chapter's reference to "Vol 1 Ch 1 §1.9.2", which exists (Vol01 line 811, water chapter). **So every section number the Ch3 cites is a real heading** in the archive. The 90 "same volume" cases are, by chapter code: V1-C1w 46 (the second "Chapter 1", the water chapter, which the Ch3 itself flags), V8-C1 25 and V8-C5 16 (these chapters have no `# Volume 8, Chapter n` heading of their own in the originals, so only the volume can be tested), V4-C4 2 and V2-C4 1 (quotations of other chapters' mistaken references, not pointers).

*Limit.* A heading with that number exists; that is all. The script cannot tell whether Ch3 means the right one of two chapters that both have a "§4.2".

### 2.2 Does the term occur in the cited section? (script 2)

For each glossary entry the longest word of the term is cut to five letters (the "stem") and searched in the cited section's text (heading to next heading of the same or higher level, at most 400 lines). Results over **548 entry-reference pairs** (221 with a ✔ and 327 without):

| Entry marker | Pairs | Stem found | Stem not found | Hit rate |
|---|---|---|---|---|
| ✔ (claimed checked) | 221 | 208 | 13 | 94.1 % |
| no ✔ | 327 | 284 | 43 | 86.9 % |

Wilson 95 % intervals on the "no-hit" shares are 3.5–9.8 % (✔) and 9.9–17.2 % (no ✔) (script 3, T3). The ✔ marks therefore carry real information: ticked entries are about half as likely to be flagged. A no-hit is **not** an error by itself. Reading the 13 ticked no-hits against the text:

| Term cited (Vol10 line) | Cited | What the text shows | Verdict |
|---|---|---|---|
| Tourniquet (4477) | V1-C1 §3 ✔; V1-C4 §5 | V1-C1 §3 is "The 72-Hour Plan"; word absent from that chapter's §3. The technique is under **V1-C4 §5 "Massive Bleeding"** (the tourniquet kit list is also in V1-C4, not V1-C1) | **Wrong first citation** (C-A10-20) |
| Potash (4443) | V3-C1 §3.5 ✔; V4-C6 | §3.5 is "Soap"; it speaks of "soap", not "potash"; potash is explained under V4-C6 | Weak: point to V4-C6 first |
| Pyroligneous acid (4445) | V5-C2 §5.4 ✔ | §5.4 (Drum retort) calls it "wood vinegar" | Wording only; resolves |
| Greywater (6069) | V6-C6 §5 ✔ | §5 uses "Graywater" | Spelling variant; resolves |
| Hot-short / cold-short, Lost-wax casting, R-value, 3-4-5 rule | V4-C2 §4.6, §7.2; V1-C2 §4; V6-C1 §4.4 | The stem chosen (`short`, `casti`, `value`, `rule`) is generic and does occur; flagged only because my stem rule is crude | Resolve on reading |
| Allowable stress, Basin, Gate (field), Pier, Shoring | V6-C5 §3.3, V6-C1 §7.6, V6-C5 §4.7, V6-C1 §5.4, V6-C1 §13 | Concept present under other wording ("working stress", "bearing", "shore" verb); the Basin entry is about cross-grain bearing, mis-labelled "Basin (irrigation)" in one line | Needs a person to read each; do not re-tick until read |

I read the cited sections for the tourniquet, potash, pyroligneous, greywater and shoring lines only. The other ticked flags were classified from the script's own hit counts, not read. That classification is therefore an *opinion* from counts, not a verified result.

### 2.3 Where the key cannot be tested

V8-C1 (Governance) and V8-C5 (Population, Family and Genetics) have no chapter-level heading in the original files; the same weakness was found for V6-C3, V7-C1 and V9-C4 before the heading rule was widened (they now resolve). **Remedy:** the assembly front matter should carry a table of "chapter code → first line number or first heading". This supplement proposes it (C-A10-22).

## 3. Principles of an index that survives

1. **One pointer is one promise**: chapter code, section number and a catch-word from the heading. Without the catch-word, a changed numbering cannot be detected.
2. **Mark what was checked and how.** "✔" must mean one defined thing. Proposed definition: *a person opened the section and found the term defined or used there*. Machine-only checks get a different mark (here "○": heading exists).
3. **Duplicate numbering is the main enemy** (two "Chapter 1"s; "Part 6" versus "§6"). Always cite chapter code plus section.
4. **The index is a derived document.** If a chapter changes, the index lines that cite it must be re-read. Keep a *cited-by list* on the chapter side so that this can be done.
5. **Errors are rare enough that sampling works** (Part 6, T1 and T2).

## 4. Prerequisites

- Reading and basic arithmetic. A second person for the independent check.
- The printed volumes (or hand copies) with section numbers visible.
- Cross-references: V7-C6 (literacy, records, libraries); V7-C1 (arithmetic, rounding); V4-C6 (paper, ink); V8-C6 (preserving memory); V10-C5 (reading orders).

## 5. Materials, tools and how to make them

| Item | Standard | Resource-constrained | Emergency | Last resort |
|---|---|---|---|---|
| Slips | Cut card or heavy paper, 7.5 × 12.5 cm (about 3 × 5 in), 4–5 slips per A4 sheet | Cut leftover paper to any uniform size with a straight-edge and knife | Torn page margins, uniform to 2 cm | Writing in pencil or charcoal on smooth bark or slate with a wet cloth to wipe |
| Ink or pencil | Iron-gall or carbon ink with a quill (V4-C6) | Graphite or charcoal pencil (low smear, no drying time) | Charred stick on paper | Scratch with a nail on wax or clay tablet (V7-C6) |
| Letter boxes | 26 shallow trays, each labelled A–Z | A drawer with 26 card dividers, or 26 folded sheets | One long table with 26 labelled piles | Piles on the floor on a cloth, weighted by stones |
| Straight-edge and ruling | Wooden rule from seasoned wood, checked against a taut thread | A planed board edge | Folded paper edge | Taut cord snapped with chalk |
| Binding | Sewn signatures (V4-C5 thread) | Cord through punched holes | Clips of bent wire | Stack held by two boards and a strap |

**Making slips straight:** fold a sheet in half, then in half again; cut on the creases against the rule. A slip box is a shallow box 14 cm wide, 9 cm deep; a hardwood or card box is fine; height 8 cm holds about 200 slips of ordinary card (planning figure; not measured).

## 6. Formulas, tables and worked examples

All values below are produced by `review/calc/a10_ch3_index_method_numbers.py` (output `.out.txt`).

### 6.1 How many clean checks prove a low error rate (T1)

If you check *n* random entries and find **no** error, the true error rate is below *p* with confidence *c* when

n = ln(1 − c) / ln(1 − p).  (Rule of three: n ≈ 3 / p for c = 95 %.)

| Target error rate below | n for 90 % confidence | n for 95 % confidence |
|---|---|---|
| 10 % | 22 | 29 |
| 5 % | 45 | 59 |
| 2 % | 114 | 149 |
| 1 % | 230 | 299 |

*Worked example.* To state with 95 % confidence that fewer than 5 % of pointers in a 726-entry glossary are wrong, pick 59 entries by a random method (see 6.5), open each cited section and find all 59 correct. If **one** is wrong, the clean-sample formula no longer applies; use the Wilson interval (6.3).

### 6.2 Two independent checkers (T2)

If each checker catches a fraction *q* of the wrong pointers, independently, then after *k* checkers the share still hidden is (1 − q)^k.

| q (each checker) | k = 1 | k = 2 | k = 3 |
|---|---|---|---|
| 0.7 | 0.300 | 0.090 | 0.027 |
| 0.8 | 0.200 | 0.040 | 0.008 |
| 0.9 | 0.100 | 0.010 | 0.001 |

*Worked example.* Two checkers who each catch 80 % leave 4 % hidden. The assumption of independence fails if both copy the same index; they must work from the chapters, not from each other's notes.

### 6.3 Observed rates with an honest interval (T3)

Wilson 95 % interval for *k* wrong out of *n*:  centre = (p̂ + z²/2n)/(1 + z²/n); half-width = z·√(p̂(1−p̂)/n + z²/4n²)/(1 + z²/n), with z = 1.96.

| Observed in this run | k / n | Rate | 95 % interval |
|---|---|---|---|
| Section label not found | 0 / 1,458 | 0.0 % | 0.0–0.3 % |
| Ticked pairs with no stem hit | 13 / 221 | 5.9 % | 3.5–9.8 % |
| Unticked pairs with no stem hit | 43 / 327 | 13.1 % | 9.9–17.2 % |
| Ticked pairs with a confirmed wrong first citation | 1 / 221 | 0.5 % | 0.1–2.5 % |

The last row is a minimum: I read only five of the thirteen no-hit cases (Part 2.2). Use 0.5 % as a floor, 5.9 % as a ceiling on the ticked set.

### 6.4 Effort and pages for a hand index (T4, T5)

Sort slips into 26 letter boxes, then insert each within its box. With *N* slips the average box holds N/26; a linear scan costs N × (N/26)/2 comparisons; looking up by halving costs about N × log₂(N/26).

Planning assumptions (mine, unmeasured): 20 s to write a slip, 60 s to open a section and verify one pointer, 3 s per comparison.

| Slips N | Per box | Linear comparisons | Halving comparisons | Person-hours | Index pages (2 columns × 60 lines) |
|---|---|---|---|---|---|
| 200 | 7.7 | 769 | 588 | 5.1 | — |
| 500 | 19.2 | 4,807 | 2,132 | 15.1 | 4.2 |
| 800 | 30.8 | 12,307 | 3,954 | 28.0 | 6.7 |
| 1,500 | 57.7 | 43,269 | 8,775 | 69.4 | 12.5 |

*Worked example.* The 726 glossary entries of Ch3: about 25 person-hours to write and verify, about 8 of them sorting, and about six printed pages if set as a two-column index. Doubling the slips more than doubles the sorting time, so **split into sub-boxes by the second letter once a box exceeds about 40 slips** (A, then Aa–Am, An–Az).

### 6.5 Choosing a random sample by hand

Number the entries 1…N. Draw a start and step from two dice and a coin: step = (sum of two dice) + 1; start = a number in 1…step by dice re-roll. Take every *step*-th entry. This is a systematic sample; it is fair unless the list has a repeating pattern of length equal to the step. Check by changing the step once.

## 7. Step-by-step method (four operating conditions)

### 7.1 Standard condition (paper, ink, two people, a reading table)

1. Decide the **scope** (e.g. one volume) and the **entry format**: TERM — definition in one sentence — pointer (chapter code, section, catch-word).
2. Read the chapter once, section by section. For each term that a reader might look up, write one slip. Use the catch-word of the *heading*, not your own words.
3. Sort by letter into 26 boxes; within a box, by the second letter, then the third.
4. **Verify**: a second person takes the slips, opens each cited section, and marks ✔ (term found and defined or used), ○ (section exists but term not found; needs reading) or ✗ (wrong).
5. Copy the sorted slips into the book in two columns. Keep the slips; they are the master.
6. Run the sample check (6.1) and record n, errors, date and checker names on the last page.

### 7.2 Resource-constrained (one person, little paper)

Write slips on both sides; use one box with a divider every two letters; verify one in every five slips immediately and the rest at a later sitting. Use the sample table 6.1 to decide how many to re-check: for 95 % confidence of below 10 % wrong, 29 clean checks suffice.

### 7.3 Emergency (hours, one reader, one volume)

Index only the **safety-critical terms**: bleeding control (V1-C4 §5), water purification, fire and carbon-monoxide danger, cold injury, medication warning terms. List perhaps 30–60 terms on one sheet, with the first page number or section. Do not try to be complete. Verify every pointer by opening it; with 60 slips the whole check is about an hour (60 s each from Part 6.4).

### 7.4 Last resort (no paper, no ink)

Teach it by voice and by place: each chapter gets a *room* in a memory walk and each key term an object in it; the keeper recites the chapter key (V1-C1 to V10-C5) in order once a week. A spoken index decays, so write it as soon as a surface exists (scratch on slate, V7-C6). This is a stop-gap with no tested retention figure; label any claim about how long it lasts as unverified.

## 8. Inspection and tests

- **Existence test:** every pointer's chapter code is in the chapter key; every section exists. Failure → ✗.
- **Term test:** open the section and find the term, a synonym or the concept. Spelling variants (graywater, greywater) are accepted but listed.
- **Round-trip test:** open a chapter at random, choose a technical term in it, and look it up in the index. In a good index this succeeds. Do 20 of these per volume; fail rate above 2 of 20 means the index needs a new pass.
- **Order test:** read each box from top; any slip out of alphabetical order is moved (the cheapest error to detect and fix).
- **Duplicate test:** two slips with the same term and different pointers are merged into one slip with both pointers.

## 9. Failure modes and troubleshooting

| Failure | Cause | Detection | Fix |
|---|---|---|---|
| Pointer to a deleted or renumbered section | Chapter revised after the index | Existence test | Re-read the chapter's changes; re-point; date the slip |
| Two chapters share a code (V1-C1 twice) | Assembly numbering collision | Code appears with and without "w" | Always write the catch-word; use V1-C1w for water |
| Pointer to the wrong chapter that mentions the word | Writer indexed from memory | Term test or the round trip | Re-index from the heading |
| Safety term pointed to a mention, not the instruction (tourniquet) | Indexing from the first occurrence | Term test plus reading | Point to the instruction first, mentions second |
| Slip lost | Handling | Count slips against the count written on the box lid | Re-create from the book column; the book is the backup |
| Smudged ink | Wet or oily hands, ink not dry | Visual | Use pencil for working slips; ink only for the book copy |
| Mould or damp on paper | Humidity above about 70 % in storage (rule of thumb, unverified here) | Smell, spots | Dry; store off the floor |
| Checker copies the author | No independence | Same errors repeated | Checker works only from the chapter, never from the slip's definition |

## 10. Maintenance, resource use, environment, risks

- **Maintenance.** Re-run the sample check each time a chapter is revised or every 12 months. Keep two copies of the book column in different buildings (fire). Replace a worn slip box lid yearly.
- **Resource use.** A 726-entry index costs about 25 person-hours and 6 printed pages (6.4); a card per entry is about 0.94 m² of card per 100 slips of 7.5 × 12.5 cm (computed: 100 × 0.009375 m²).
- **Environmental limits.** Cold below about −10 °C makes liquid ink freeze and quills useless; pencil works. High humidity swells card; keep boxes closed. Direct sun fades iron-gall ink slowly (no tested figure here).
- **Risks.** The risk is not to the body but to decisions: a wrong pointer in a medical or safety entry can send a reader to the wrong page. Never mark a safety-critical entry ✔ from a machine check alone. Entries on medicine, poison, electricity, explosives or confined spaces need a second human reader and, for medicine, specialist review which this supplement does not provide.

## 11. Proposed corrections (additive; Tier 1-type cross-reference changes; none applied to originals)

| ID | Where | Finding | Proposed note | Basis |
|---|---|---|---|---|
| C-A10-20 | Vol10 Ch3 Part A, "Tourniquet" (line 4477) | First citation V1-C1 §3 ✔ is the 72-hour plan; it contains no tourniquet instruction | Cite **V1-C4 §5 (Massive Bleeding)** first; drop V1-C1 §3 for this term | Script 2 + reading the sections |
| C-A10-21 | Vol10 Ch3 "✔" legend | ✔ is undefined in practice; 13 of 221 ticked pairs have no term hit (5.9 %; interval 3.5–9.8 %) | Define ✔ as "a person read the section and found the term"; add ○ for "heading exists, term not read"; re-read the 13 flagged | Scripts 1–3 |
| C-A10-22 | Chapter key / assembly | V8-C1 and V8-C5 (and others in the original zip) have no chapter heading, so pointers can only be tested at volume level | Add a front-matter table: chapter code → first heading and line | Script 1 |
| C-A10-23 | Vol10 Ch3 line 5999 | "Basin (irrigation)" shares a line with "Bearing (cross-grain)" and cites the bearing section | Separate the two entries; give Basin its own pointer (V6-C4) | Reading line 5999 |

## 12. Cross-references (which A volumes depend on what is here)

- V7-C6 Literacy, education and records (slips, tablets, libraries); V4-C6 ink and paper; V4-C5 thread and binding; V8-C6 preserving memory; V10-C5 reading orders and teaching plans; V10-C4 troubleshooting trees (whose pointers need the same check).
- Within A10: Ch1 supplement (timeline arithmetic), Ch2 supplements A–C (tables), Ch4 supplement A (numbers behind the trees); this is the first Ch3 supplement.

## 13. Illustrations

- **Plate A10-P07**, `development/illustrations/A10/A10-P07-glossary-reference-checks-20261206T100000Z.svg`: bars for the reference-existence results (Panel A) and the term-stem hit rate for ticked and unticked pairs (Panel B). Monochrome, labelled, rendered and viewed.
- Not yet drawn: a slip-and-box sketch with dimensions (7.5 × 12.5 cm slip, 14 × 9 × 8 cm box) and a sorting-sequence figure; both proposed.

## 14. Sources and verification

- Primary text: Vol01–Vol10 originals in the starter archive (read-only; checksums in the archive).
- Method references (statistics): the "rule of three" and the Wilson interval are standard; formulas were implemented from memory of the standard form and exercised by script, not checked against a text this run.
- Planning assumptions in 6.4 (seconds per task, slips per box) are the author's, unmeasured.
- **Label: Draft; Calculation-checked (author's scripts, re-run once).** Not independently re-run. No specialist or physical test.

## 15. Not done in this supplement

Glossary definitions were not checked for correctness; Part B subject-index and Part C materials-list pointers were checked for heading existence only (they are within the 1,458); Parts E and E2 (pending list) not read; Ch5 not developed; V8-C1 and V8-C5 pointer attribution untestable.
