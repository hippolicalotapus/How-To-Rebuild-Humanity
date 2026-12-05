# D06 Advanced Agriculture, Genetics and Seed Preservation: volume plan

Plan fixed 2026-12-04 by the D06 writer run. A volume is finished when every chapter below is DONE.

## Scope reading taken (for the editor, X17)
`registers/COMPLETION-RUN-RULES.md` lists D05 as "agriculture" and D06 as "industrial manufacturing". `handoffs/decisions/DECISION-001-collection-d-scope-and-bc-chapter-lists.md` is in force and names D06 "Advanced agriculture, genetics and seed preservation" (D05 mechanical engineering and precision manufacturing; D03 medical and veterinary). The one existing draft in `development/D06/` matches the DECISION-001 title. This plan uses DECISION-001. Veterinary content is a section of D03 under that decision; D06 covers **livestock breeding, herd records and animal husbandry genetics at a practical level** only (ch 10), and cites D03 for disease, treatment, surgery and birth emergencies.

A02 (agriculture) has no manuscript plan yet. It is cited in this volume by its library volume and draft names: "A02 Vol 2 Ch n" means `central-alberta-library/v02-cNN-*.md`, and A02 drafts are cited by file name under `development/A02/`. When A02's manuscript plan exists, the editor X17 should change these to A02 chapter numbers.

## Title
How To Rebuild Humanity, Volume D06: Advanced Agriculture, Genetics and Seed Preservation. Keeping seed alive and testing it, saving and selecting varieties without losing diversity, simple crossing and grafting, designing a community seed bank, soil fertility budgets, pest management, livestock breeding records, tools for seed and field work, and a northern quick-reference. Written from central Alberta first.

## Reader
A community's seed keeper and farm manager: the person trusted with next year's seed. The reader has worked through A02 (Vol 2 Ch 1 gardening and seed saving, Vol 2 Ch 2 grains, Vol 2 Ch 5 livestock, Vol 2 Ch 6 soil), can do the percentage, power and logarithm arithmetic of A07 ch 2, has a balance (or can build one, A07 ch 1), a notebook, jars or tins, a plot of ground, and time to test before relying on anything. No formal training in plant or animal breeding is assumed. Where a procedure needs a trained specialist, the chapter says so and gives the inspection that refuses unsafe work.

## How D06 differs from A02
- A02 is the working farm: sow, tend, harvest, store, feed. It names seed saving as one section and tells you to keep seed.
- D06 is the design level of seed and breeding. It gives the arithmetic to dry, store and test seed with an error bar, to decide how many plants to grow so diversity survives, to select and cross without wrecking a variety, to design a seed bank with redundancy, and to keep a herd's genetic records. It cites A02 for operating routines and does not repeat them.
- Every life-critical rule (mould and ergot, treated seed, never eating the seed reserve, never a single store) is complete in ch 1 and repeated in short form where needed.

## Prerequisites
- Ch 1 before everything; ch 2 before any chapter that asks for a germination figure; ch 3 before ch 4, 5, 7; ch 4 before ch 5; ch 7 after ch 1 to 3.
- From other volumes (cited, not repeated): A01 for water, fire and shelter; A03 and D03 for poisoning (mycotoxins, ergot, bitter cucurbits, treated seed) and for animal disease and birth; A04 for balances, sieves, tins, wax and metal tools; A06 for woodwork and buildings (seed store, drying racks); A07 ch 1, ch 2, ch 4 for measurement, statistics and units; A08 for the community's seed rule and who may take seed; B01 to B11 for climate-specific seasons and storage; C10 for ecological and agricultural collapse and food after crop failure; D02 for lime, ash and treated-seed chemistry; D05 for tool-making and gearing; CERAMICS-001 and CERAMICS-002 for sealable glazed jars; AGRICULTURAL-TOOLS-001 for hoe, harrow, seed spacing guide, gravity dispenser, winnowing and threshing (items 075 to 080).

## Regional note
The baseline sources were written for central Alberta (about 53 degrees N): a short frost-free season, a dry autumn good for drying seed, a long cold winter good for storage, and low humidity indoors. Figures that depend on place (frost-free days, cellar and shed temperatures, isolation distances, test temperatures, planting dates) are labelled central Alberta or [UNVERIFIED], and each is followed by the method to re-derive it for another place.

## Content limits for this volume
- No pathogen culturing or enhancement, no toxin production, no weaponisation. Disease and pest chapters cover recognition, hygiene, rotation, resistance, exclusion and safe disposal only.
- No synthesis of agrochemicals. Any chemical named is named as a hazard or as a salvaged item with its handling rule; formulation and production is out of scope and cited to D02 if a safe method exists.
- Breeding means selection, crossing, grafting and record-keeping of food, feed and fibre crops and domestic animals. It does not include genetic engineering of organisms, and tissue culture is mentioned only as a limit (what cannot be done without a laboratory).
- Animal procedures that need a trained person (surgery, difficult births, artificial insemination beyond the simple method) are marked and cited to D03.

## Sources
- D = `development/D06/D06-ch1-20261204T080000Z-seed-moisture-longevity-and-regeneration-size.md`: folded whole into ch 1 (moisture, drying, Harrington, emergency checks, batch sheet, failure table), ch 2 (germination test, error bar, sowing arithmetic) and ch 3 (allele capture, effective size, inbreeding tables); its section 18 topic list is absorbed into this plan.
- A02-draft = `development/A02/A02-ch-seed-saving-population-isolation-viability-and-reserve-20261204T011109Z.md` (viability equation, Wilson interval, isolation table, reserve arithmetic, founder lot), and the other A02 drafts listed per chapter below.
- AT = `development/AGRICULTURAL-TOOLS-001.md` (items 075 to 080).
- L = `central-alberta-library/v02-c01-gardening-seeds.md` (and pass 3 addendum), `v02-c02-grains-field-crops.md`, `v02-c05-livestock.md` (with pass 3 and 4 addenda), `v02-c06-soil-permaculture.md` (with pass 4 addendum).
- Calculation scripts: `manuscript/D06/calc/chNN_calc.py` and `chNN_calc.out.txt`, one per written chapter.

## Chapters

Status values: TODO, PART n, DONE.

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-seed-moisture-drying-and-storage-longevity.md | Seed moisture, drying and storage longevity | Measuring seed moisture by balance and gentle heat, drying to a target with the water-to-remove arithmetic, sealing and storing orthodox seed, predicting how long it lasts (Harrington rules and the wheat viability equation), and the mould, ergot, treated-seed and fire hazards. | D (whole of sections 1 to 11, 13 to 17). A02-draft section 8.6. L v02-c01 section 7. | DONE |
| 2 | ch02-germination-testing-and-seed-lot-records.md | Germination testing and seed lot records | The tray and rag-doll test, normal and abnormal seedlings, dormancy and hard seed, the Wilson error bar, how many seeds to test, the retest rule, sowing-rate arithmetic from germination and emergence, test schedule and batch sheets. | D sections 10, 13. A02-draft section 8.7. L v02-c01 sections 3.6, 7.5. | DONE |
| 3 | ch03-saving-seed-pollination-isolation-and-regeneration-size.md | Saving seed true to type: pollination, isolation and regeneration size | How a plant makes seed, selfers and crossers, isolation by distance, time, barrier and hand pollination, roguing arithmetic, how many parent plants (allele capture, effective size, inbreeding), equal contribution, biennials and a seed-saving year, multiplying a small founder lot. | D sections 12, 18. A02-draft sections 8.1 to 8.5, 8.9. L v02-c01 section 7 and pass 3. | DONE |
| 4 | ch04-selection-and-simple-breeding.md | Selection and simple breeding of open-pollinated crops | The breeder's equation worked in plain numbers, mass selection, pure-line selection, how selection shrinks the parent number, plot design and controls, F2 sizes and backcross arithmetic, landrace maintenance and when to replace a variety. | A02-draft sections 8.1 to 8.4; A02 crop-calendar and variety-choice draft; L v02-c01 sections 6, 7; L v02-c02 (variety choice). | DONE |
| 5 | ch05-crossing-technique-and-hybrid-pitfalls.md | Crossing technique and hybrid pitfalls | Emasculation and bagging for the main crop groups (cereals, peas and beans, squash, brassicas, tomato, maize), recording a cross, F1 and F2 handling, why saved F1 seed fails, and the tools to make for crossing. | L v02-c01 section 7 (hand pollination); ch 3 section 6; ch 4 section 7. New material needs sources. | TODO |
| 6 | ch06-grafting-cuttings-and-clonal-crops.md | Grafting, cuttings and clonal crops | Whip-and-tongue, cleft and budding grafts, rootstocks and scionwood storage, cuttings and layering, tubers and cloves (potato, garlic) with disease control, fruit trees and bushes hardy to central Alberta, recalcitrant-seed crops kept as living collections. | L v02-c01 (orchard and potato sections); L v02-c06 (perennials); ch 1 section 3 (recalcitrant seed). New material needs sources. | TODO |
| 7 | ch07-seed-bank-design-reserves-and-redundancy.md | Seed bank design, reserves and redundancy | Community seed bank layout and rooms, containers and sealing, a two-site rule, reserve sizing against failed seasons, the seed-is-not-food rule, accession register and rotation, regeneration schedule, fire, flood and rodent protection, and who holds keys. | D section 14. A02-draft section 8.8 (reserve, failed-season runs), A02 grain-and-root storage draft. ch 1 to 3. A08 for rules. | TODO |
| 8 | ch08-soil-fertility-and-nutrient-budgets.md | Soil fertility and nutrient budgets | Nitrogen, phosphorus and potassium budgets for a field, manure and legume credits, rotation arithmetic, compost, liming and salt checks, and what the soil tests of A02 can and cannot tell you. | `development/A02/A02-ch-soil-fertility-manure-legume-nitrogen-and-phosphorus-budget-20261204T210000Z.md`. L v02-c06. Cite C10. | TODO |
| 9 | ch09-pest-and-disease-management.md | Pest and disease management for crops and stored seed | Recognition, hygiene, rotation, resistance, exclusion, insect and rodent control in stores, seed-borne disease (bean anthracnose, tomato canker, smuts, ergot, late blight), roguing and safe disposal; no pathogen culturing. | L v02-c01 (pests, potato blight); L v02-c03 (storage pests); L v02-c06. ch 1 section 16. | TODO |
| 10 | ch10-livestock-breeding-records-and-inbreeding-control.md | Livestock breeding, records and inbreeding control | Practical herd and flock genetics: breeding calendar and gestation table, how many males and females, effective size and inbreeding per generation, record sheets, culling rules, exchanging stock between communities, breed choice for central Alberta. Disease and births cited to D03. | L v02-c05 sections 5.2.5, 5.2.6 and species breeding sections, pass 4 addendum 5.36.5 (heritage breeds). ch 3 section 8 (same arithmetic). Cite D03. | TODO |
| 11 | ch11-tools-for-seed-and-field-work.md | Tools for seed and field work | Making and using the tools of the volume: balances and masses, sieves and winnowing trays, drying racks, seed spacing guide, gravity dispenser, hoe and harrow, threshing bag, grafting knife and wax, hand-pollination kit, and what to measure with each. | AT items 075 to 080. A02 seed-rate and sower-calibration draft; A02 harvest, threshing and winnowing draft; A02 draft-power and ploughing draft (cited). A04 and D05 cited. | TODO |
| 12 | ch12-northern-calendar-tables-and-quick-reference.md | Northern calendar, tables and quick reference | A year calendar for central Alberta seed work, collected printable tables and formula cards of ch 1 to 11, a field checklist, and the open [UNVERIFIED] list of the volume for the verifier. | All chapters. A02 cold-climate crop calendar draft. L v02-c01 sections 1, 6, 9. | TODO |

## Proposed-chapter check
The D draft (section 18) proposed these topics; each has a place: isolation distances and pollination table ch 3; hand pollination and seed purity ch 3 and ch 5; selection and landrace maintenance ch 4; grafting and cuttings ch 6; soil fertility and rotation arithmetic ch 8 (with C10); composting numbers ch 8; livestock breeding and inbreeding control ch 10; grain storage and pest control ch 9 and ch 7; tool-making for threshing and winnowing ch 11; seed vault design for a community ch 7.

## Writing notes for later runs
- Chapters written so far run 4,300 to 6,100 words; ch 1 is long and may be trimmed by the editor. All carry their calc script in `calc/`.
- Each calc script prints every number used in the chapter. New chapters should add a `chNN_calc.py` and `.out.txt` there.
- Open [UNVERIFIED] lists end each chapter and are the verifier's input. The highest-risk ones: the wheat-only viability constants, all isolation distances, test temperatures and count days, mould-risk moisture thresholds, heritability illustrations.
- Ch 7 reuses the reserve and failed-season-run arithmetic of the A02 draft (section 8.8); re-run it in code when writing.
- Ch 10 must keep to practical herd genetics. Disease, treatment, surgery and birth emergencies belong to D03.
- Ch 5, 6, 9, 10, 11 need sources for technique details (graft success temperatures, emasculation methods). Do not invent them; mark [UNVERIFIED] or find a source with the lookup rules of `registers/COMPLETION-RUN-RULES.md`.
