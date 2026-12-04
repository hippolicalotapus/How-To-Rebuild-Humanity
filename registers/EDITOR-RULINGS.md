# Editor rulings (task X17)

One authoritative home for each instruction, number or table that appears in more than one volume. Writers print the authoritative version in its home chapter. Any other chapter that needs it prints only what the reader must have on the spot (life-saving steps stay complete where they are used), with the same numbers, and points to the home chapter. Rulings are added volume pair by volume pair as the editor reads them. A ruling says which text wins. It is not a verification: numbers keep `[UNVERIFIED]` until task X18 records a source.

## 1. Where the old-to-new chapter maps are

Earlier text cites the central Alberta library as "Vol N Ch M". Convert every such citation to the new volume and chapter with the map in the plan of the cited volume.

| Cited as | Map |
|---|---|
| Vol 1 | `manuscript/A01/PLAN.md`, "Old chapter to new chapter map" |
| Vol 3 | `manuscript/A03/PLAN.md`, "Old to new numbering" |
| Vol 5 | `manuscript/A05/PLAN.md`, "Old to new numbering" |
| Vol 7 | `manuscript/A07/PLAN.md`, "Old to new numbering" |
| Vol 9 | `manuscript/A09/PLAN.md`, "Old to new numbering" |
| Vol 2, 4, 6, 8, 10 | No plan yet. Cite as "A0N (Vol N ch M)" until the plan exists; the editor converts these later. |

Trap: the library has two files numbered Vol 1 Ch 1 (`v01-c01-threat-assessment-first-72-hours` and `v01-c01-water`). "Vol 1 Ch 1" for water quantity, sources or storage is now A01 ch 2. For water treatment, bleach doses or boiling it is A01 ch 3. For threat assessment and the 72-hour plan it is A01 ch 1.

## 2. Rulings: A01 Survival and A03 Medicine (read 2026-12-04, plans and source files; no chapter text exists yet)

| No. | Subject | Authoritative home | What the other volume does | Basis in the sources |
|---|---|---|---|---|
| R-001 | Drinking-water treatment: bleach drops per litre, contact time, strength table, boiling time, iodine | A01 ch 3 | A03 prints no separate drinking-water dose table. A03 ch 1, 4 and 5 say "boil or treat as in A01 ch 3" and may repeat the one-line boil rule. | `v03-c01-infection-hygiene.md` revision note already removed drinking-water bleach dosing from Vol 3 to avoid a mismatch. `v01-c01-threat...pass2-addendum.md` names `v01-c01-water.md` §1.6.5 as the only table. Sources agree: 2 drops per litre clear and warm 30 min, 4 drops per litre cloudy or cold 60 min, 5 % bleach; rolling boil 1 minute. |
| R-002 | Bleach strengths for surfaces, hands, laundry and body fluids (0.05 %, 0.1 %, 0.5 %), mixing from any stock | A03 ch 1 | A01 ch 3 prints only the container-sanitising mix and the hand-washing point it needs, labelled "not a drinking-water dose", and points to A03 ch 1. | A03 plan writing note (bleach dilutions home is ch 1). `development/core/A01-integrated-water-sanitation.md` line 45 already labels its mix "container sanitation only". |
| R-003 | Hand-washing method | A03 ch 1 (full method, stations, washing with no soap) | A01 ch 3 prints the short method (soap, all surfaces, at least 20 seconds, rinse under poured water) and the tippy-tap, then points to A03 ch 1. | Sources agree on 20 seconds (`v03-c01` §3, `A01-integrated-water-sanitation.md`, `v01-c01-water-pass2-addendum.md`). |
| R-004 | Emergency sanitation in the first days against permanent systems | A01 ch 3 for the first 72 hours (bucket, trench, waste when sewers fail). A03 ch 5 for every system meant to last more than a few weeks, soak pits, frozen ground, compost toilets, pests. | A03 ch 5 opens with a short "day one" list that matches A01 ch 3 and cites it. A01 ch 3 gives no latrine design beyond the emergency trench and cites A03 ch 5. | Both plans already split the material this way; this fixes the direction of the pointers. |
| R-005 | Home oral rehydration solution: recipe, spoon check, how much to give | A03 ch 4 | A01 ch 8 prints the same recipe (1 litre safe water, 6 level teaspoons sugar, half a level teaspoon salt, "no saltier than tears"), the sip rule and the burn-fluid use, with the spoon ranges of correction C-A03-1, and points to A03 ch 4 for dosing by weight. | `v03-c03-herbal-medicine-pass2-addendum.md` item 7 already names Vol 3 as the authority for people. A01 and A03 development files give the same recipe; sodium works out at about 43 to 51 mmol per litre in both. |
| R-006 | Adult and child doses of acetaminophen, ibuprofen, aspirin and every other medicine | A03 ch 6 | A01 ch 8 pain-control table prints adult first-aid doses only, copied from A03 ch 6 once that chapter is DONE, and applies corrections C-A03-13 and C-A03-14 (below). Child doses are cited to A03 ch 6, not reprinted. | A03 plan writing note (every dose table home is ch 6). `v01-c04` §18 and `v03-c03` §1.2 carry the same adult figures. |
| R-007 | Wound cleaning, irrigation volume, close-or-leave-open decision, dressings, tetanus | A03 ch 2 | A01 ch 8 prints the first-hour version (stop bleeding, irrigate, tape only a clean straight fresh cut, otherwise leave open, dress, recheck daily) and points to A03 ch 2. A03 ch 10 (suturing) uses the ch 2 decision table and does not print a second one. | See contradiction X-003. |
| R-008 | Hypothermia, frostbite, heat illness, burns first aid, splints, bleeding, CPR | A01 ch 7 and ch 8 | A03 does not reprint these. A03 ch 10 "cite A01 for splints" means A01 ch 8. A03 prerequisites "A01 for first aid" means A01 ch 7 and ch 8. | Both plans. |
| R-009 | Vital signs without instruments, infection ladder, sepsis signs | A03 ch 3 | A01 ch 8 "wounds, bites and infection" prints the danger signs that mean "this is beyond first aid" and points to A03 ch 3. | A03 plan writing note. |

### Exact chapter numbers for citations the two plans leave open

| Plan text | Read as |
|---|---|
| A01 ch 3: "Cite A03 for sanitation systems and outbreak care" | A03 ch 5 (sanitation systems), A03 ch 4 (outbreaks, sick-room, ORS), A03 ch 1 (disinfectant strengths) |
| A01 ch 8: "Cite A03 for continuing care" | A03 ch 2 (wounds), ch 3 (infection), ch 4 (rehydration), ch 6 (doses), ch 11 (long-term illness), ch 12 (distress and grief) |
| A01 prerequisites: "A03 (illness, sanitation systems, longer medical care)" | A03 ch 3 and 4, ch 5, ch 2 and 6 |
| A03 prerequisites: "A01 for water treatment and first aid" | A01 ch 3; A01 ch 7 and ch 8 |
| A03 ch 5: "Cite A01 for the first 72 hours" | A01 ch 3 (emergency sanitation); A01 ch 1 for the 72-hour plan itself |
| A03 ch 10: "A01 for splints" | A01 ch 8 |
| A03 sources: "`v01-c04` first aid (A01)" | A01 ch 7 and ch 8 |
| Any A03 source text saying "Vol 1 Ch 1" for water | A01 ch 3 (treatment) or A01 ch 2 (supply); see the trap in section 1 |

### Contradictions found in the sources (to settle when the chapters are written)

| No. | Where | The two statements | Ruling until X18 checks it |
|---|---|---|---|
| X-001 | A01 ch 8 against A03 ch 6 and ch 9 | `v01-c04-first-aid-trauma.md` §18 (lines 555 to 556) gives ibuprofen 200 to 400 mg "every 6–8 hours", max 1,200 mg a day, and acetaminophen 500 to 1,000 mg "every 6–8 hours", max 3,000 mg a day. Corrections C-A03-13 and C-A03-14 show that the top dose every 6 hours breaks the stated daily maximum (1,600 mg and 4,000 mg). The A03 plan applies them in ch 9 and ch 6. The A01 plan does not list them. | A01 ch 8 applies the same two corrections: at most 3 doses of 400 mg ibuprofen in 24 hours; at most 3 doses of 1,000 mg (or 6 of 500 mg) acetaminophen in 24 hours. The daily maximum is the rule; the interval follows from it. Keep `[UNVERIFIED]`: the register records a calculation check, not a specialist review. |
| X-002 | Inside A03: ch 1 against ch 2 | The disinfection ladder (`v03-c02-sanitation-pass3-addendum.md` §2.12.1, going to ch 1) says boil "cloths, dishes, instruments, small items" 5 to 10 minutes. `v03-c01-infection-hygiene.md` §4.1 quick table says 10 to 20 minutes and §5.2 (going to ch 2) says 20 minutes for instruments, timed from a full rolling boil, and `A03-ch1-...-wound-irrigation-and-steam-sterilising.md` says not to shorten the 20 minutes. | Ch 2 is the home for instrument and dressing times: 20 minutes from a full rolling boil. Ch 1 keeps 5 to 10 minutes only for dishes, household cloths and small items in routine cleaning, removes "instruments" from that line and points to ch 2. Both figures `[UNVERIFIED]` for X18. |
| X-003 | A01 ch 8 against A03 ch 2 and ch 10 | Age of a wound that may still be closed. `v01-c04` §12.2 (lines 410 to 411): tape if under 6 hours, leave open if over 12 hours, nothing stated for 6 to 12 hours. `v03-c01` §6.3: under 6 hours. `A03-ch1-...-wound-care-irrigation-closure-and-escalation.md`: older than 6 hours counts against closing, 12 hours on face or scalp. `v03-c05` §6.3: under 6 to 8 hours, face up to 24 hours. | Home is A03 ch 2. Until X18 checks: closing is considered only under 6 hours (the figure all four sources share); the longer face and scalp window is printed once, in A03 ch 2, with both source figures (12 and 24 hours) shown and marked `[UNVERIFIED]`. A01 ch 8 prints "under 6 hours, otherwise leave open" and nothing longer. A03 ch 10 follows ch 2. |
| X-004 | Inside A03: ch 6 against ch 9 | Child acetaminophen. `v03-c03` §1.4: 10 to 15 mg per kg every 4 to 6 hours, up to 5 doses in 24 hours. `v03-c03` pass-2 addendum part G and `v03-c05` §4.8: 15 mg per kg at most every 6 hours, 4 doses in 24 hours, as the safer rule for an inexperienced carer. | Home is A03 ch 6. Print the safer rule (4 doses in 24 hours) as the instruction and the 5-dose label limit as the ceiling never to exceed, as addendum part G already does. Ch 8 and ch 9 copy ch 6. |

### Terms to use in both volumes

| Use | Not | Note |
|---|---|---|
| oral rehydration solution (ORS); "home ORS" for the salt and sugar mix | oral rehydration mix, rehydration drink (as a name) | A01 development text says "mix"; A03 says "solution". |
| hand-washing, hand-washing point | handwashing, hand-wash station (mixed) | Both plans already use the hyphen. |
| household bleach (about 5 % sodium hypochlorite); always state the strength | bleach (alone), chlorine (for the liquid) | Doses change with strength: A01 ch 3 strength table. |
| acetaminophen (paracetamol) on first use in a chapter, then acetaminophen | Tylenol, paracetamol alone | Matches both source tables. |
| latrine for a dug pit or trench; toilet for bucket and compost systems | privy, outhouse (except when describing an existing building) | A03 ch 5 is the home for definitions. |
| "central Alberta" label on place-dependent numbers | "local", "here" | Both plans' regional notes. |

## 3. Rulings: A05 Energy and mechanics and A07 Science and education (read 2026-12-04: A05 ch 1 and A07 ch 1 in full, both plans, and every citation of A05 or A07 in the other written chapters)

| No. | Subject | Authoritative home | What the other volume does | Basis |
|---|---|---|---|---|
| R-010 | Ice thickness table (person, group, snowmobile, horse and sled, loaded team) | A01 ch 1 section 10.11 for the table; A01 ch 11 for planned crossings on foot; A05 ch 11 for sleds, horses and teams | A05 ch 1 prints the figures it needs at the creek, the same numbers, and points to A01 ch 1. A01 ch 2 section 9.3 already cites the table. A05 ch 2, A05 ch 11 and B01 ch 6 copy the table and do not use the baseline text's 10 cm figure. | A01 ch 1 and A05 ch 1 agree as written: 15 cm, 20 cm, 25 to 30 cm, 40 cm or more. The horse and team rows stay `[UNVERIFIED]` in both. This settles the open item from the first run for the A volumes; A10 and B01 ch 6 follow when written. |
| R-011 | White, grey and snow ice | A01 ch 1 section 10.11: about half as strong, double every figure | A05 ch 1 keeps its stricter rule (unsafe at any thickness) for ice at a weir, intake, rack, spillway and tailrace and on a drawn-down pond. The two rules apply in different places and both stand. | Not a contradiction once the place is stated. |
| R-012 | Cold-water rescue, the cold-water time rule, hypothermia care, resuscitation | A01 ch 7 (resuscitation) and A01 ch 8 (cold injury), as R-008 | A05 ch 1 keeps its complete short card in section 1, because the survey puts people beside cold water, and cites A01 ch 7 and ch 8. The 1 minute, 10 minutes, 1 hour rule is printed so far only in A05 ch 1 and is `[UNVERIFIED]`; A01 ch 8 should carry it with a source once X18 has checked it. | A05 ch 1 cited "A01 and A03"; A03 does not reprint first aid (R-008). Citation fixed in the chapter. |
| R-013 | Planning power of a person, horse, ox, wheel and windmill | A05 ch 1 section 4.1 | A07 ch 6 teaches work, energy and power as principles and cites that table; it uses 75 W for a person in examples. A05 ch 3, 4 and 11, D01 and D04 use the same figures. | Only A05 ch 1 prints them so far. All `[UNVERIFIED]`. |
| R-014 | Work, energy, power and torque as principles; friction values; safe loads for rope and chain | A07 ch 6 | A05 ch 1 section 5 repeats only the formulas it uses, with the same constants (9.81 N per kg, 746 W per horsepower). | Both plans. A07 ch 1 and A05 ch 1 both use 9.81. |
| R-015 | Repeated readings, averaging, the 95 % band, deciding between two materials, the record page | A07 ch 1 | Other chapters say how many readings to take for their own job and cite A07 ch 1. A05 ch 1 (three bucket tests, five float runs, head measured twice) now cites it. | B04, B07 and C01 ch 1 already cite A07 ch 1 correctly. |
| R-016 | Seconds pendulum (0.994 m), the metre, the litre and the kilogram from water | A07 ch 4 | A05 ch 1 section 3 prints the pendulum length for timing and cites A07 ch 4. A07 ch 1 section 4.5 prints the water rule and cites ch 4. | A05 ch 1 cited "A07 ch 1 for making a metre"; corrected to ch 4. |
| R-017 | Levelling instruments: hose (water) level, A-frame level, and their checks | A07 ch 5 | A05 ch 1 section 9 keeps its working steps for measuring head. A07 ch 5 must print the same leg-swap check and the same bubble and kink warnings. A01 ch 2 cites A07 ch 5 for laying out a ditch. | A07 ch 5 is not written yet; note placed in the A07 plan. |
| R-018 | Stream flow by bucket, float and V-notch; head; weir and spillway sizing | A05 ch 1 | A06 (dams, when planned) starts from A05 ch 1 Table 3 and its freeboard rule and does not reprint the baseline spillway rule, which A05 ch 1 shows to be wrong by a factor of about 1.8. | A05 ch 1 section 13 and section 23. |
| R-019 | Lathes | A09 ch 7 for building a metal lathe, acceptance and alignment tests, threads | A05 ch 10 keeps the pole lathe, the treadle-lathe outline, speeds and feeds and safe operation, and cites A09 ch 7 for building and alignment. | Question raised in the A05 plan. B v09-c02 holds the Mk 2 specification and tests (R8); B v05-c04 Part 6 is the shorter text. |
| R-020 | Printing | A05 ch 12 for letterpress: press, type, casting, shop equipment. A07 ch 12 for copying, proof-reading, error control and the simple methods | Each cites the other and prints no second version. | Question raised in the A05 plan. B v05-c06 section 9 (8 subsections) is the fuller letterpress text; B v07-c06 section 9 is copying and simple methods. |

### Citations checked this run

Every citation of an A05 or A07 chapter in the written chapters of A01, A03, A09, B01, B04, B07, B10, C01 and C04 was read against the two plans. All point to the right chapter. Corrected inside the pair: A05 ch 1 "A07 ch 1 for making a metre" (now ch 4), and A05 ch 1 citations of "A01" and "A03" by volume only (now A01 ch 1, 2, 3, 7, 8, 11 and A03 ch 5).

### Smaller points

| No. | Where | Point | Ruling |
|---|---|---|---|
| X-005 | A07 ch 1 section 4.1 against A05 ch 1 section 3 | A07 listed a counted pulse among ways to keep time; A05 says pulse counting is too variable for a flow test. | A07 ch 1 now says a counted pulse is the roughest method and is not for timing a test. |
| X-006 | A01 ch 6 against A05 ch 5 (neither written) | Both plans cover stoves, chimneys and carbon monoxide. | A05 ch 5 is the full version for a permanent installation; A01 ch 6 the emergency version. Same clearances and carbon monoxide thresholds in both. To be checked when both exist. |
| X-007 | `manuscript/A01/PLAN.md` chapter table, row 2 | The row has an empty extra cell before the status (as A07 row 1 had). | `build_master_status.py` now reads the status correctly either way. A07 fixed; A01 to be fixed when A01 is next in the pair. |

### Terms (added to the table in section 2)

| Use | Not | Note |
|---|---|---|
| head (gross head, net head) | fall, drop (as the name of the quantity) | A05 ch 1 section 9. "Fall" is fine for a channel's slope. |
| weir for the low overflow structure of A05 ch 1; dam for anything higher or storing water (A06) | dam (for both) | A05 ch 1 section 12.1. |
| spread (with "standard deviation" in brackets on first use in a chapter) | scatter and spread used as two different things | A07 ch 1 section 6. |
| mean on first use, then average | | A05 ch 1 and A07 ch 1 use both for the same thing; either is accepted. |
| kgf only for a pull or load a person feels; newtons in formulas; always state 1 kgf = 9.81 N once | kg for a force | A07 ch 1 section 14. |

## 4. Open for later runs

- B01 asks the editor to convert its Vol 1 to Vol 6, Vol 8 and Vol 10 citations once each A plan is fixed (`manuscript/B01/PLAN.md`, Prerequisites). A01, A03, A05, A07 and A09 are fixed; A02, A04, A06, A08 and A10 are not.
- Ice thickness: ruled for the A volumes (R-010). B01 ch 6 and A10 to be checked against A01 ch 1 section 10.11 when written.
- A01 ch 6 against A05 ch 5 (X-006), and the cold-water time rule (R-012), when those chapters exist.
