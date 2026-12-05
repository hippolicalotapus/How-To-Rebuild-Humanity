# B02 Boreal: volume plan

Task T2. Plan fixed 2026-12-05. A volume is finished when every chapter below is DONE.

## Title
How To Rebuild Humanity, Volume B02: Boreal. Living, building and feeding a community in the closed northern conifer forest, where winters are long and severe, timber is plentiful, the ground is often wet or frozen muskeg, and fire, insects and short summers set the year.

## Reader
A household or small community inside the continuous northern forest of spruce, pine, fir, larch and birch, from the cold edge of the tundra transition down to the line where mixed forest and farmland begin. The reader has the A volumes, hand tools and salvage, and no outside supply. Every life-saving instruction is complete in this volume.

## Scope and boundaries
- In scope: closed forest with enough standing timber to build and heat with, long severe winters (mean of the coldest month roughly below -15 °C [UNVERIFIED as a boundary]), short warm summers, and poor, acid, often boggy soil. Chapter 1 gives field signs in place of a number.
- Treeless or sparse northern country is B01. Open plains and parkland are B03. Mountain forest is B09. Cool wet coastal forest is B04. Where two apply, chapter 1 tells the reader which chapter of which volume to follow.
- Pandemic, prolonged cooling and other catastrophes are C volumes (C07 cites this volume).

## Region definition
Boreal: closed conifer forest north of the farmland belt. The Alberta northern forest around and north of the central Alberta baseline of `central-alberta-library/` (about 53° N and northward) is the reference region: the A volumes already describe cold-continental farmland with wood; this volume covers the same conditions turned harsher, wetter underfoot and more forested. Numbers that depend on place are given as a method plus one worked example.

## Prerequisites
Chapters 1 and 2 are the entry points. Chapter 3 (water and ice) before any winter travel in chapter 7 or fishing in chapter 8. Chapter 5 (wood heat) before chapter 4 (permanent cabin) is occupied for a winter. Chapter 6 (forest fire) before the first dry season on a new site.

## Cross-references to the A volumes
A01, A03, A05, A07 and A09 have fixed plans and are cited by those numbers: A01 ch 1 threat and first 72 hours, ch 2 water, ch 3 safe water and sanitation, ch 4 shelter and clothing, ch 5 fire, ch 6 heating a room and carbon monoxide, ch 7 first aid I, ch 8 first aid II (cold, heat, illness), ch 9 food I, ch 10 food II, ch 11 finding the way, ch 12 scavenging and group rules. A03 ch 1 infection control, ch 2 wounds, ch 3 treating infection, ch 4 sick-room and rehydration, ch 5 sanitation, ch 6 medicines, ch 7 to 8 birth and newborn, ch 12 mind and morale. A05 ch 1 power sites, ch 5 firewood, stoves and carbon monoxide, ch 6 charcoal, ch 7 masonry heaters, ch 11 transport, ch 12 communications. A07 ch 1 fair tests and arithmetic of risk, ch 4 units, ch 5 surveying, ch 7 structures, heat and fluids, ch 10 earth, weather, sky and calendar, ch 11 teaching. A09 ch 1 salvage hazards, ch 3 quarrying, ch 4 fuels and minerals. A02, A04, A06, A08 and A10 have no fixed plan yet and are cited by central Alberta library chapter (A02 = `v02-*`: c1 gardening and seeds, c2 grains, c3 preservation, c4 cooking and nutrition, c5 livestock, c6 soil; A04 = `v04-*`: c1 hand tools, c3 ceramics, brick, lime, glass, c4 textiles and leather, c5 cordage, basketry, adhesives; A06 = `v06-*`: c1 timber, c2 masonry and earth, c3 roofs and insulation, c4 wells, pumps, irrigation, c5 roads, bridges, fences, c6 settlement and fire safety; A08 = `v08-*`: c3 economy and trade, c4 community logistics, c5 population; A10 = `v10-*`: c2 quick reference, c4 troubleshooting). The editor task X17 updates these when those plans are fixed.

## Safety classes used in the table
- S1 life-critical: an error can kill or disable within hours or days (water safety, heat or cold injury, carbon monoxide, fire, collapse, drowning). Instructions are complete in the chapter and carry a warning box first.
- S2 serious: an error causes injury, loss of a store or crop, or failure of a structure, but not usually within hours.
- S3 routine: an error costs time or materials.

## Content limits for this volume
No weapon or explosive instructions, no toxin, pathogen or illicit drug production. Hazards are covered for recognition, avoidance and first response only. Medical doses are cited to A03 and not repeated. Anything where an error drops a structure, drowns a party or burns a building states what the arithmetic cannot tell the reader and when to stay out or not build. Every number not checked in the writing run is marked `[UNVERIFIED]`. Local and Indigenous or long-practised local knowledge is to be preferred over this book where the two differ.

## Sources
- D-cabin = `development/B02/B02-ch-cabin-heat-20261203T202002Z-log-cabin-heat-loss-and-winter-wood-supply.md` (UA and air-change arithmetic, ceiling fill, winter wood per household; sections 1 to 18).
- D-water = `development/B02/B02-ch-winter-water-20261203T230000Z-snow-melt-fuel-and-ice-load.md` (snow-melt fuel, Gold ice loading; sections 1 to 18). B01 ch 6 owns the full ice treatment and this volume cites it.
- Central Alberta library chapters for fire, heating, shelter, foraging, timber (v01 c2 to c5, v05, v06 c1 to c3).
- Calculation scripts named in the drafts live under `review/calc/`.

## Chapters

Status values: TODO, PART n, DONE.

| No. | File | Title | Scope (one sentence) | Safety | Sources to fold in | Cross-references | Figures | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | ch01-what-changes-from-the-core.md | What changes from the core: reading the boreal forest | How to tell closed boreal forest from the zones on either side (B01 to the north, B03 to the south and west, B09 and B04 where mountains or sea set the weather), what the forest year looks like (freeze-up, break-up, mud, fire season, insects), and a table of which A instructions hold, which change and which fail in a forest of conifer, birch and muskeg with severe winters. | S2 | New. Cite A01 to A10 as listed above. Draft sections named in the assignment table where they give the region's baseline. | B-volume neighbours as named in Scope; A07 ch 10 (weather and calendar) | Zone and season diagram; forest-year calendar | DONE |
| 2 | ch02-immediate-response.md | Immediate response: the first hours, first night and first week | A stand-alone action list for a person or party in the forest in deep winter or in the mud seasons: stay warm and dry, fire made safely from forest fuel, shelter from snow and boughs, water without losing heat, signals, when to stay and when to walk out, and the first week's camp. | S1 | New. Life-saving steps are complete here. Builds on A01 ch 1, ch 2, ch 4, ch 8. | A01 ch 1, 2, 4, 5, 8; B01 ch 2 (deeper cold) | Bough shelter and fire lay; walk-out decision flow | DONE |
| 3 | ch03-winter-water-snow-and-ice.md | Winter water, snow-melt fuel and ice loads | Getting water from snow, lake and river ice and open water in deep cold, the fuel cost of melting and how to cut it, keeping a water hole open, treating meltwater, and a short ice-load table that defers to B01 ch 6 for the full method. | S1 | D-water §1 to §18 in full; B01 ch 6 cited not copied. | A01 ch 2 and 3; B01 ch 5 and 6 | Melt-pot arrangement; water hole and cover; ice load table card | DONE |
| 4 | ch04-log-building-and-cabin-heat.md | Log building and the cabin heat budget | Choosing logs, cutting and notching, moss and clay chinking, sill and roof, and the heat-loss arithmetic that tells how thick the walls, how much ceiling fill and how much firewood a cabin needs. | S2 | D-cabin §1 to §16 in full (principles, formulas, tables, fill testing, failure modes, maintenance). | A06 library v06 c1, c3; A07 ch 7 | Log corner notches; wall and roof section; heat-loss table | DONE |
| 5 | ch05-wood-heat-and-winter-wood.md | Wood heat, chimneys and the winter wood supply | Stoves, masonry and rocket heaters in a log house, chimney and clearance rules, carbon monoxide, cutting, splitting, drying and stacking wood, and the firewood budget per person per winter. | S1 | D-cabin §6 to §10, §13 to §14 (wood supply); A05 ch 5 and ch 7 cited; A01 ch 6. | A05 ch 5, 6, 7; A01 ch 6; B11 ch 4 | Stove and chimney clearances; wood stack and drying; fuel budget table | DONE |
| 6 | ch06-forest-fire-and-smoke.md | Forest fire, smoke and the fire season | Reading fire danger, clearing and firebreaks around a settlement, fighting small fires with hand tools and water, evacuation to water and burned ground, smoke exposure, and rebuilding after a burn. | S1 | New. Builds on A06 library v06 c6 and A01 ch 5. | A06 library v06 c6; A01 ch 1; B07 ch 4 (grass fire contrast) | Defensible space plan; evacuation route sketch; fire danger card | DONE |
| 7 | ch07-mud-muskeg-and-travel-by-season.md | Muskeg, mud seasons and travel by season | Moving over frozen muskeg, rivers and winter roads, freeze-up and break-up, boats and portages in summer, snowshoes and sleds, corduroy and plank roads, and travel plans and overdue procedure. | S1 | New. Builds on A05 ch 11, A01 ch 11, A07 ch 5; B01 ch 7 (ice and winter travel) cited. | A05 ch 11; A01 ch 11; B01 ch 6, 7 | Season calendar for travel; corduroy road section; portage and canoe sketch | TODO |
| 8 | ch08-forest-food-fish-game-and-short-season-crops.md | Forest food: fish, game, berries and short-season crops | The northern food year, fishing through ice and with nets, smoking and drying, berries, sap and edible plants with the deadly look-alikes, a short season garden on acid soil, insect control and the food arithmetic for a winter. | S1 | New. Builds on A01 ch 9 and 10, A02 library v02 c1 and c3, A08 library v08 c4. | A01 ch 9, 10; A02 library v02 c1, c3, c4; B01 ch 8 | Smoke rack; raised bed on bog soil; calendar of foods | TODO |
| 9 | ch09-woodlot-forestry-and-milling.md | Forestry, timber and the woodlot | Felling and handling logs safely, sawing boards by hand, drying, choosing species for each use, managing a woodlot so the community never runs out, and pitch, tar, charcoal and bark products. | S2 | New. Builds on A04 library v04 c1, A05 ch 6 (charcoal), A06 library v06 c1. | A04 library v04 c1; A05 ch 6; A06 library v06 c1 | Felling cuts and escape routes; pit saw; woodlot rotation | TODO |
| 10 | ch10-long-term-recovery.md | Long-term recovery: a settlement that lasts | Choosing a permanent site, the forest's seasonal round, the woodlot as a renewable resource, clearing and growing food in a short season on poor acid soil, fur, fish and game without exhausting them, trade by water and winter road, and the decision to stay or move south. | S2 | New. Builds on A02 (library v02), A03 ch 7 to 8 and ch 12, A06 (library v06 c6), A08 (library v08 c4 and c5), A09 ch 1. | A10 library c1 timeline; the C volume that most often threatens the region (see Scope) | Woodlot rotation and clearing layout; settlement on well-drained ridge | TODO |
| 11 | ch11-materials-and-alternatives.md | Materials and alternatives: what replaces what here | What replaces farm and plains materials: logs, bark, boughs, spruce root, birch bark, pitch, sap, moss, peat, clay under the muskeg and salvage, with uses, working method, failure modes and the A chapter each stands in for. | S3 | New. Builds on A04 (library v04 c1, c3, c4, c5), A06 (library v06 c1 to c3), A09 ch 1, ch 3 and ch 4. | A04 library v04 c3 to c5; A06 library v06 c1 | Bark, root and pitch uses; log joint types | TODO |
| 12 | ch12-contraindications-and-printable-tables.md | Contraindications, quick cards and printable tables | A numbered list of core instructions that must not be followed, or must be changed, in this region and why, followed by one-page cards and blank log forms for the whole volume. | S1 | New, compiled from ch 1 to ch 11 once they are DONE; every table and form from the earlier chapters is repeated here in print-ready form. | A10 library c2 quick reference and c4 troubleshooting | Cards: life-critical rules of the region; water; shelter and heat; hazards; seasonal calendar blank; log forms | TODO |

Standard supplement chapters: what changes from the core = ch 1; immediate response = ch 2; long-term recovery = ch 10; materials and alternatives = ch 11; contraindications = ch 12 (first half); printable tables = ch 12 (second half).

## Assignment of dated drafts
- D-cabin (`B02-ch-cabin-heat-...`): ch 4 (building and heat budget) and ch 5 (wood supply).
- D-water (`B02-ch-winter-water-...`): ch 3, with ice loading handed to B01 ch 6 and summarised.
- ch 1 to 2, 6 to 9 and 10 to 12: new.

## Writing order
1, 2, then the region-specific chapters in the order of the table (the two chapters that already have drafts first because their numbers are worked), then 10, 11, 12. Chapter 12 is written last because it is compiled from the others.

## Open verification items carried into the chapters
- Heat-loss inputs (U values, air changes, ceiling fill conductivity) are assumed in D-cabin.
- Ice loading carries the same open items as B01 ch 6.
- All new chapters: every number is `[UNVERIFIED]` until checked; safety numbers (carbon monoxide, chimney clearances, fire, food safety, ice) are listed first in each chapter's verification notes.

## Log
- 2026-12-05 T2: plan created.
