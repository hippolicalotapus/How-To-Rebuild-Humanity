# B01 Arctic and Subarctic: volume plan

Task W06. Plan fixed 2026-12-04. A volume is finished when every chapter below is DONE.

## Title
How To Rebuild Humanity, Volume B01: Arctic and Subarctic. Living, travelling, building and feeding a community where winter lasts most of the year, the ground is frozen, the sun disappears for weeks and there is little or no wood.

## Reader
A household or small community north of the continuous forest, or at its thin northern edge: tundra, Arctic coast, sea ice margin, treeless barrens and the open subarctic woodland where trees are too small or too sparse to build and heat with freely. The reader has the A volumes, hand tools and salvage, and no outside supply. No previous experience of the far north is assumed, so every life-saving instruction is complete in this volume. Where a living local or Indigenous practice exists, it has been tested for far longer than anything written here: the reader is told to learn it from the people who hold it and to prefer it over this book when the two differ.

## Scope and boundaries
- In scope: regions with a mean temperature of the warmest month of roughly 10 to 12 °C or less (tundra), and the subarctic belt south of it with long severe winters, permafrost in patches or throughout, and sparse or stunted trees [UNVERIFIED as a boundary definition; chapter 1 gives the field signs to use instead of a number].
- Closed forest with enough standing timber to build and heat with is B02 (boreal). Open plains with cold winters and warm summers are B03. High mountains are B09. Ice-free cold coasts are B04 and B10. Where two volumes apply, chapter 1 tells the reader which chapter of which volume to follow.
- Prolonged cooling that pushes these conditions south is C07, which cites this volume.

## Prerequisites
- Chapters 1 and 2 are the entry points. Chapter 2 is written to be used alone by a cold, tired person on the first day.
- Chapter 3 (clothing and cold injury) before any travel under chapters 6 and 7. Chapter 6 (ice) before chapter 7 (travel) and before any fishing through ice in chapter 8. Chapter 4 (shelter and heat) before chapter 9 (permanent building).
- From the A volumes (cited by volume and chapter, not repeated). The A manuscripts are still being written, so A01 to A06, A08 and A10 are cited here by their central Alberta library chapter (A0N = Vol N, file `central-alberta-library/vNN-cNN-*`), and A07 and A09 by their fixed plan numbers. When each A plan is fixed, the editor task updates these numbers from that plan's old-to-new table.
  - A01 (Vol 1): ch 1 threat assessment and first 72 hours; ch 1 water; ch 2 shelter (cold exposure, frostbite clock, quinzhee, snow trench and snow cave in §6); ch 3 fire, heat and light; ch 4 first aid (hypothermia and frostbite in §15); ch 5 foraging, hunting and fishing; ch 6 navigation.
  - A02 (Vol 2): ch 1 gardening and seeds; ch 3 food preservation; ch 4 cooking and nutrition; ch 5 livestock.
  - A03 (Vol 3): ch 1 infection and hygiene; ch 2 sanitation; ch 4 childbirth and child care; ch 6 mental health and morale.
  - A04 (Vol 4): ch 1 hand tools; ch 4 textiles and leather (cold-weather clothing and footwear); ch 5 cordage.
  - A05 (Vol 5): ch 2 fuel and heating; ch 5 transportation (sleds, draught animals); ch 6 communications.
  - A06 (Vol 6): ch 1 timber building; ch 2 masonry and earth; ch 3 roofs, insulation and the winter house; ch 4 wells; ch 6 settlement planning and fire safety.
  - A07: ch 4 units and standards (cold-weather measuring); ch 5 surveying; ch 7 heat and structures; ch 10 earth, weather, sky, calendar and navigation by the sky.
  - A08 (Vol 8): ch 4 community logistics (stores, rationing, vitamin C); ch 5 population.
  - A09: ch 1 salvage priorities and hazards; ch 4 coal, oil and fuels (for salvaged fuel only).
  - A10 (Vol 10): ch 2 quick reference (library-wide ice thickness card); ch 4 troubleshooting trees.

## Note on A chapter numbers (added 2026-12-04 with ch 1)
A01, A03, A05, A07 and A09 now have fixed manuscript plans. Chapters of this volume cite those five by their fixed plan numbers (for example cold injury is A01 ch 8, carbon monoxide A01 ch 6 and A05 ch 5, sanitation A03 ch 5, morale A03 ch 12, transport A05 ch 11, communications A05 ch 12). The library numbers in the list above and in the source column below remain as pointers to the source files. A02, A04, A06, A08 and A10 are still cited by library chapter until their plans exist.

## Regional note
The A volumes were written for central Alberta (about 53° N), which is cold-continental farmland with wood, soil and a 100-day growing season. This volume states for each topic what in that baseline still holds and what fails north of the trees. Numbers that depend on place (daylight, freeze-up and break-up dates, thaw depth, snow density, tide and sea ice behaviour, game and fish seasons) are given as a method for measuring them locally plus one worked example, never as a table to be trusted everywhere.

## Content limits for this volume
- No instructions for making weapons or explosives. Chapter 8 covers nets, traps for fish, snares only as already given in A01 ch 5, safe handling and storage of meat and fish, and the food arithmetic. It names hunting as a food source and sends the reader to A01 ch 5 and to local teachers. It does not describe how to make any weapon.
- No toxin, pathogen or illicit drug production detail. Food-poisoning hazards (botulism in sealed or fermented meat and fish, trichinosis, vitamin A in the liver of some animals, shellfish poisoning) are covered for recognition, avoidance and first response only.
- Medical procedures (rewarming, frostbite care, carbon monoxide poisoning, cold-water rescue, snow blindness) state their precautions and what needs a trained person. Drug doses are not given here: they are cited to A03.
- Ice loads, foundations on frozen ground and anything else where an error collapses a structure or drowns a party carry a plain statement of what the arithmetic cannot tell the reader and when to stay off or not build.

## Sources
- D1 = `development/B01/B01-ch1-20261203T230000Z-ice-travel-load-assessment.md` (ice cover, Gold's formula, measuring, go or no-go, rescue; sections 1 to 20). Calculation: `review/calc/B01_ice_load_calc.py`.
- D2 = `development/B01/B01-ch2-20261203T202000Z-building-on-frozen-ground.md` (thaw depth by Stefan's equation, heated floor on frozen ground, settlement from excess ice, pile geometry, survey procedure; sections 1 to 20). Calculation: `review/calc/B01_permafrost_calc.py` and `.out.txt`.
- Every substantive section of D1 and D2 is assigned to a chapter below. Their "verification status" and "open items" sections are not reprinted: the open items go into the verification notes of the chapter that takes the text, and every figure they list as unverified is carried as `[UNVERIFIED]`.
- Library-wide ice thickness table: `central-alberta-library/v01-c01-threat-assessment-first-72-hours-pass2-addendum.md` item B1 and `v05-c01-water-wind-power-pass2-addendum.md` item B1. Chapter 6 must agree with it or state the difference and why.
- Related drafts owned by other volumes are cited, not copied: `development/B02/` (snow-melt fuel and log-cabin heat loss: B02), `development/B09/` (wind chill and mountain weather: B09), `development/C07/` (cooling: C07), `development/A10/A10-ch4-*` (cold-house and water numbers: A10).
- The proposal recorded in `registers/VOLUME-PROGRESS.md` row B01 (sea ice and coastal travel, food storage and caching, cold injury, clothing and insulation, heating and fuel in the dark season, water in freeze-up, light and darkness, community winter logistics) was never approved. All eight of its topics are kept and placed below. See "Proposed list to fixed list".
- Chapters 3, 4, 5, 7, 8, 10 and 11 have no existing draft. They are written new, on the A chapters named, with every number that was not checked in the writing run marked `[UNVERIFIED]`.

## Chapters

Status values: TODO, PART n, DONE.

| No. | File | Title | Scope (one sentence) | Sources to fold in | Status |
|---|---|---|---|---|---|
| 1 | ch01-what-changes-from-the-core.md | What changes from the core: reading the far north | How to tell which northern zone you are in from field signs, what the year looks like (light, freeze-up, break-up, thaw), and a volume-by-volume table of which A instructions hold, which change and which fail north of the trees, with the B01 chapter that replaces each. | New. D1 §1, §2 (why ice matters), §17. D2 §1, §2 (why frozen ground matters), §14. Cite A01 to A10 as listed under Prerequisites; A07 ch 10 for daylight and season by latitude. | DONE |
| 2 | ch02-immediate-response.md | Immediate response: the first hours, the first night and the first week | A stand-alone action list for a person or party caught in deep cold with no wood: stop heat loss, get out of the wind, build a snow shelter, make water without losing heat, light and ventilate safely, signal, decide whether to stay or move, and set up the first week's camp. | New; life-saving steps complete here. D1 §10 (go or no-go summary only), §11 (emergency crossing and self-rescue summary). Builds on A01 ch 1 (72 hours), A01 ch 2 §1 and §6 (cold exposure, snow shelters), A01 ch 4 §15 (hypothermia, frostbite). | DONE |
| 3 | ch03-clothing-bedding-and-cold-injury.md | Clothing, bedding and cold injury | The layered clothing system for dry cold and wet cold, hands, feet, face and eyes, bedding and sleeping warm, managing sweat and frost in clothing, making and repairing it from skins, salvage and cloth, and recognising, preventing and treating hypothermia, frostbite, immersion foot, snow blindness and cold-water immersion. | New. Builds on A04 ch 4 (textiles, leather, footwear), A01 ch 2 §1.3 (frostbite clock), A01 ch 4 §15, A05 ch 6 pass-2 addendum item G1 (wind-chill frostbite thresholds). Cite A03 for drugs and follow-up care. | DONE |
| 4 | ch04-shelter-heat-fuel-and-light.md | Shelter, heat, fuel and light in the dark season | Snow houses and banked tents for weeks not nights, the sod, stone and salvage winter house, heating with fat lamps, driftwood, peat, dung and salvaged fuel, the fuel budget per person per winter, ventilation and carbon monoxide, fire safety where water is frozen, and light, sleep and work routines through the polar night. | New. Builds on A01 ch 2 §6, A01 ch 3, A05 ch 2, A06 ch 3, A03 ch 6 (morale in darkness), A07 ch 7 (heat loss arithmetic). Cite B02 for wood heat where wood exists. Covers the proposed topics "heating and fuel in the dark season" and "light and darkness". | DONE |
| 5 | ch05-water-ice-and-sanitation-in-the-freeze.md | Water and sanitation when everything is frozen | Choosing snow, lake ice, river ice or old sea ice for water, the fuel cost of melting and how to cut it, keeping a water hole open, storing water without bursting the vessel, treating meltwater, and handling human waste, wash water and the dead when the ground cannot be dug. | New. Builds on A01 ch 1 water, A03 ch 2 sanitation (frost heave note in §"Frost heave"), A03 ch 1. Cite `development/B02/` snow-melt fuel draft through B02, not copied. Covers the proposed topic "water supply in freeze-up". | DONE |
| 6 | ch06-ice-cover-thickness-load-and-rescue.md | Ice cover: thickness, load, sea ice and rescue | How ice forms and rots on lakes, rivers and the sea, how to measure it, how to turn thickness into an allowed load with reductions for ice type, cracks, weather and speed, sea ice and tide-crack hazards, the go or no-go procedure, self-rescue and party rescue, and when to stay on shore. | D1 §1 to §18 in full (principles, tools and how to make them, substitution rule, calculations and worked examples, measuring procedure, go or no-go, constrained and emergency variants, inspection, failure modes, log, risks, limits). Sea ice section new (D1 states sea-ice values are absent). Agree with the library-wide ice table (see Sources). Cite A04 ch 1 for the ice chisel. Covers the first half of the proposed topic "sea ice and coastal travel". | TODO |
| 7 | ch07-travel-navigation-and-winter-logistics.md | Travel, navigation and community winter logistics | Travel on snow, tundra, sea ice and open water margins by foot, snowshoe, ski, sled and small boat, loads and daily distances, whiteout, wind and overflow, route marking, emergency shelter on the trail, navigation where the compass and the sun are unreliable, caches and depots, travel rules and overdue-party procedure, and the community's seasonal transport calendar. | New. D1 §14 (ice log and route record), §15 (resource use). Builds on A01 ch 6, A05 ch 5, A05 ch 6, A07 ch 5 and ch 10, A08 ch 4. Covers the second half of "sea ice and coastal travel" and the proposed topic "community winter logistics". | TODO |
| 8 | ch08-food-storage-caching-and-nutrition.md | Food: sources, storage, caching and nutrition | The northern food year from sea, river, land and shore, fishing through ice and with nets, safe butchering and handling in the cold, freezing, drying, ice cellars and caches that keep animals out, the dangers of sealed and fermented meat and fish and of certain livers, getting vitamin C, vitamin D and enough fat without plants, and the ration arithmetic for a winter. | New. Builds on A01 ch 5 (including §5.7.3 pemmican), A02 ch 3, A02 ch 4, A08 ch 4 (vitamin C and stores). No weapon making (see Content limits). Covers the proposed topic "cold-climate food storage and caching". | TODO |
| 9 | ch09-building-on-frozen-ground.md | Building on frozen ground | How to survey a site for ice-rich ground, estimate summer thaw depth, keep a heated building from thawing its own foundation with insulation, an air space, pads and piles, estimate settlement, build roads, paths, cellars and stores on permafrost, and inspect and maintain all of them. | D2 §1 to §17 in full (principles, materials and four operating conditions, substitutions, survey steps, Stefan equation and worked example, heated floor with and without insulation, settlement from excess ice, pile geometry, inspection, failure modes, troubleshooting, maintenance, resource use, limits, risks). Builds on A06 ch 1, ch 2, ch 3, ch 6 and A07 ch 7. Ice cellar construction is given here and used by ch 8. | TODO |
| 10 | ch10-long-term-recovery.md | Long-term recovery: a settlement that lasts | Choosing and laying out a permanent site, the seasonal round of work, growing what can be grown (cold frames, raised and covered beds, short-season crops) and its limits, dogs, reindeer and other animals, renewable supplies of fuel, skins and materials, keeping from over-harvesting, health, births and teaching through the winter, trade with the south, and the decision to stay or move south. | New. Builds on A02 ch 1 and ch 5, A03 ch 4 and ch 6, A06 ch 6, A07 ch 11 (teaching), A08 ch 4 and ch 5, A09 ch 1 (salvage of northern stations and settlements). | TODO |
| 11 | ch11-materials-and-alternatives.md | Materials and alternatives north of the trees | What replaces wood, soil, clay, plant fibre, charcoal and farm products: snow, ice, sod, stone, peat, driftwood, bone, antler, horn, sinew, skin, gut, fat, baleen, feathers and settlement salvage, with for each the uses, working method in the cold, how it fails, and the A chapter whose method it stands in for. | New. D1 §5, §6 (tool making and substitution rule). D2 §4, §5 (materials and substitutions). Builds on A04 ch 1, ch 4, ch 5 and A06 ch 2. How steel, plastic, rubber, glue, batteries and fuel behave in deep cold (A06 ch 1 cold-work note; A07 ch 4 cold-weather measuring). | TODO |
| 12 | ch12-contraindications-and-printable-tables.md | Contraindications, quick cards and printable tables | A numbered list of core instructions that must not be followed, or must be changed, in the far north and why, followed by one-page cards and blank log forms for the whole volume. | New, compiled from ch 1 to ch 11 once they are DONE. D1 §7 tables, §9, §10, §12, §14 log form. D2 §6 survey form, §9, §12. Cards: cold-injury signs and first actions; snow shelter; carbon monoxide; ice go or no-go and load table; self-rescue; melt-water fuel; cache and food-safety rules; thaw-depth and foundation checks; travel plan and overdue-party sheet; seasonal calendar blank. | TODO |

Standard supplement chapters required by the run rules and where they are: what changes from the core = ch 1; immediate response = ch 2; long-term recovery = ch 10; materials and alternatives = ch 11; contraindications = ch 12 (first half); printable tables = ch 12 (second half).

## Proposed list to fixed list
The eight proposed topics and the two drafted chapters from the progress register, and where each now lives. Nothing is dropped.

| Earlier item | Fixed chapter |
|---|---|
| Draft Ch1, ice cover load assessment | ch 6 (tables and log form repeated in ch 12) |
| Draft Ch2, building on frozen ground | ch 9 (survey form repeated in ch 12) |
| Sea ice and coastal travel | ch 6 (sea ice) and ch 7 (travel) |
| Cold-climate food storage and caching | ch 8 (ice cellar construction in ch 9) |
| Cold-injury prevention and treatment | ch 3 (first actions also in ch 2) |
| Clothing and insulation | ch 3 |
| Heating and fuel in the dark season | ch 4 |
| Water supply in freeze-up | ch 5 |
| Light and darkness | ch 4 |
| Community winter logistics | ch 7 (settlement-scale planning in ch 10) |

## Writing order
1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, one chapter (or one part of a chapter) per run. Chapters 6 and 9 are expected to need two parts each. Chapter 12 is written last because it is compiled from the others.

## Figures planned (for the illustrator; final list is in each chapter)
Zone and season diagram (ch 1). Snow shelter sections and vent positions (ch 2, ch 4). Clothing layers and foot system (ch 3). Fat lamp and its ventilation (ch 4). Water hole and melt arrangement (ch 5). Ice types in section, crack patterns, load spacing, rescue sequence (ch 6; two exist as descriptions in D1 §8). Sled loading and trail markers (ch 7). Cache and ice cellar sections (ch 8, ch 9). Thaw bulb under a heated floor and the raised floor on pads and piles (ch 9; two exist as descriptions in D2 §7). Settlement layout (ch 10).

## Open verification items carried into the chapters
From the progress register and the drafts' own notes, to be marked `[UNVERIFIED]` where the text is folded in:
- Ice (ch 6): sources S1 to S3 were secondary only; the risk coefficient values, the half-credit rule for white ice and the 70% reduction are unverified; no sea-ice values; no field test.
- Frozen ground (ch 9): sources read by summary only; the heated-floor equation (D2 §8.2) is the draft author's own derivation and needs a specialist check; soil conductivity, water content, density, insulation conductivity and ice density are assumed; no adfreeze strength, pad thickness or air-gap design values; no geotechnical review or field test.
- All new chapters: every number is `[UNVERIFIED]` until the verifier task checks it. Safety-critical numbers (ice thickness, rewarming temperatures, carbon monoxide limits, food-safety temperatures and times) are listed first in each chapter's verification notes.
