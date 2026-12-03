# Master development register

Updated 2026-12-03 against repository main 9038072 (shallow clone) and the starter ZIP. Separates work that exists from work that is proposed. No volume is complete.

## Architecture and the master brief
The 2026-12-03 master brief defines 44 volumes: A01–A10 core, B01–B11 geographic, C01–C13 catastrophe, D01–D10 specialist. Repository records differ on Collection D, and both are kept until the owner reconciles them (the brief itself marks its D titles as subject to reconciliation):

| Source | Collection D |
|---|---|
| Master brief (2026-12-03) | Ten volumes: metallurgy and mining; chemistry; advanced medicine and pharmaceuticals; electrical and electronics; mechanical and precision manufacturing; advanced agriculture and genetics; transportation and logistics; communications and computing; industrial engineering; scientific instrumentation |
| COLLECTION-ARCHITECTURE.md | Optional, no fixed count: tools; natural resources; medical/veterinary; engineering; agriculture; industrial manufacturing; recovery atlas; pocket manual; education/apprenticeship; community planning |
| PROJECT-MANDATE.md | "Nine specialized editions initially" |

A, B and C lists match across all three sources (Collection B in the mandate is described as regional editions with Central Alberta first). Release status: no public release or expenditure is authorized; none has occurred.

## Actual status by collection
| Collection | Manuscript status | Evidence |
|---|---|---|
| A01–A10 | Ten original draft manuscripts exist (Vol01–Vol10, 6,285,340 bytes), verified intact. Presumed one-to-one with A01–A10; mapping to be confirmed. Not integrated, not publication-ready. | registers/ARCHIVE-INVENTORY.md |
| A-series increments | A01 integrated water and sanitation chapter and three stage increments; A04 field-measurement, volume-measure and layout-gauge chapters and four plates; A06 water continuity; A08 two increments; A10 two reference-card increments. Plus toolmaking, metallurgy, ceramics, mechanics and workshop development notes in development/. | development/, handoffs/pipeline/ |
| B01–B11 | No manuscripts in repository. Proposed only. | — |
| C01–C13 | No manuscripts in repository. Proposed only. | — |
| D | No manuscripts. Scope unreconciled (above). | — |

## Corrections and verification
See registers/CORRECTION-REGISTER.md and registers/VERIFICATION-REGISTER.md. This session logged seven proposed corrections for WATER-003 and WATER-004; one earlier audit finding (W03) was not reproduced. No correction is approved.

## Known gaps
- Repository holds the archive only as a ZIP. Section-level and addendum files are not yet in the tree.
- Handoffs mention missing stage03, stage04, stage07, stage08 and cycle-2 stage06/stage09 handoffs and an unmerged organized manuscript package. They were not found on main.
- ZIP notes a duplicate Vol01 chapter number.
- No technical drawings beyond four A04 plates.
- Alberta/Health Canada source checks pending for every water item.

## Next actions, in order
1. Add WATER-001, -002, -005, -006 occurrence maps and correction entries (same method as WATER-003/004).
2. Reassemble each volume from sections and addenda and compare to the original byte for byte; record the 2-byte residue.
3. Integrate corrected A01 water chapter text additively, keeping originals and local full instructions.
4. Produce planned plates T88-A, T88-B, then W-01 to W-04 once corrections are settled.
5. Begin Phase 2 (B03 Temperate continental and prairies, B02 Boreal first, given the Alberta baseline) only after A01–A10 integration is on track.

## Decision 2026-12-03 (DECISION-001)
Collection D scope settled: the ten volumes in the master brief (D01–D10). PROJECT-MANDATE.md's "nine editions" is superseded on count only; COLLECTION-ARCHITECTURE.md's optional D items are folded into D01/D03/D05/D06/D09, A07, A08 and A10. B01–B11 and C01–C13 proposed chapter lists are approved as working plans, amendable by addition, with no duplication of A volumes, protective-only C content and unchanged phase order. See handoffs/decisions/DECISION-001-collection-d-scope-and-bc-chapter-lists.md. The scope-conflict table above is kept as history.

## Cross-reference dependencies and stale pointers (X3 scan of development/A*/, 2026-12-03T23:17:31Z)
Method: scripted scan of every .md in development/A01 to A10 for (a) paths to files and calc scripts, (b) "A0x ChN" chapter labels, (c) wording such as "not yet written", "to be written", "will supply", "forthcoming"; then read in context. **Result of (a): every cited file path and calc script exists (0 dangling paths).** Result of (b) and (c) below. Additive: no chapter was edited. Chapter files are named per run, so labels such as "A09 Ch1A" and "A05 Ch2B" are not in file names; the label map is given at the end.

### Dependencies: a chapter points to something not yet written (volume that must supply it)
| ID | Pointer (file, line) | What is needed | Volume that must supply it |
|---|---|---|---|
| X3-D01 | A01 Ch1 threat/72 h (A01-ch1-20261203T223000Z, lines 8, 290) | food procurement (original Vol01 Ch5: foraging, hunting, trapping, fishing) | A01 |
| X3-D02 | A01 Ch1 (lines 8, 41, 290) | navigation and first 90 days; shadow-stick north. Latitude by noon sun and true north from a shadow are now in A07 Ch1E (Part 7 E.1), so a pointer there can close the gnomon item | A01 (navigation chapter), pointer to A07 Ch1E |
| X3-D03 | A01 Ch1 (line 43) | crystal set / battery-free radio, attributed to "A04 volume". The original has it in Vol09 Ch3 (Vol05 Ch6 points there), not in Vol04 | A09 Ch3 (and A05 Ch6 communications); fix the attribution when A01 Ch1 is next touched |
| X3-D04 | A01 Ch1 (lines 74, 116, 267: "A01 Ch2", refuge room, fuel) | A01 Ch2 shelter, insulation and clothing. Only the cold-refuge heat budget (A01-stage01) exists, which is partial | A01 (Ch2) |
| X3-D05 | A08 Ch3A (line 453; also line 53) | paper, ink, bookbinding and tally-stick wood. "dependency: not yet supplied by an A volume; recorded for X3" | A04 (original Vol04 Ch6: paper, ink) with A07 Ch6 (records and libraries) |
| X3-D06 | A09 Ch1C shallow mine (lines 24, 210), A09 Ch1D coal (line 138), A09 Ch1E ore prep | saws, wedges, rails in iron: "A09 Ch2 (steel and machine tools), not yet drafted" | A09 (Ch2); iron production pointer to A04 Ch2 |
| X3-D07 | A07 Ch1E (lines 326, 491); A07 Ch1B (line 183) | original Vol07 Ch5 (calendar, equation of time, navigation by the sky) and Ch6 (records, libraries) not developed. Ch1B cites "A07 Ch5 (latitude by noon sun)", but that material is now in A07 Ch1E | A07 (Ch5, Ch6) |
| X3-D08 | A05 Ch2A and 2C (lines 230, 329) | ethanol and biodiesel (original Ch2 sections 9, 10), "safety limits only"; Ch1 breast, undershot, horizontal wheels | A05 |
| X3-D09 | C03 Ch1 and Ch2, D04 Ch1 point to "A05 (original Vol05 Ch3)" for electricity | rebuilding electricity: salvaged solar, generators, batteries, wiring and safety (original Vol05 Ch3, lines 1487-2296). Also needed by review packet RP-6 | A05 (Ch3) |
| X3-D10 | A02 salt/drying/pemmican (line 247); A02 draft power (line 213) | fish-specific chapter, dairy and egg preservation, fat rendering and soap, fermentation brine arithmetic; threshing; draft for sleds, wagons, mowers. (Soap arithmetic exists in D02 Ch1; cross-reference only, do not duplicate) | A02 |
| X3-D11 | A03 (progress row) and A10 Ch3 sick-room/pests/sanitation | A03 Ch1 sick-room and isolation, Ch2 sanitation (overlaps A01), Ch3 medicines, Ch5 dentistry/surgery, Ch6 mental health | A03 |
| X3-D12 | A01 Ch3 stove (line 255 says first aid not drafted) | CO poisoning first aid now at A01 Ch4 (s.6, s.9.6); treatment of poisoning still needs specialist review | A01 Ch4 (exists), RP-2 |

### Stale pointers: the thing now exists, the text still says it does not (fix by additive note when next touched)
| ID | Where | Says | Now |
|---|---|---|---|
| X3-S01 | A01 Ch3 stove, lines 5, 255, 273 | "A01 first-aid increment NOT YET DRAFTED" | A01 Ch4 exists (development/A01/A01-ch4-20261203T212400Z-...) |
| X3-S02 | A05 Ch2A charcoal line 17; A05 Ch2B rocket line 16 | "A01 Chapter 4 (stoves, chimneys and carbon monoxide)" | Stove, chimney and CO is A01 Ch3 (second file, A01-ch3-20261203T210900Z); A01 Ch4 is first aid. Wrong chapter number |
| X3-S03 | A07 Ch1C line 210; A07 Ch1D line 357 | "Vol07 Ch1 Part 7 (surveying) not yet developed" | A07 Ch1E (development/A07/A07-ch1E-20261203T224406Z-...) |
| X3-S04 | A08 Ch1A line 227 | "Vol08 Ch2 (justice) supplement still to be written" | A08 Ch2A exists (A08-ch2A-20261204T120000Z-..., but see timestamp note in registers/VOLUME-PROGRESS.md) |
| X3-S05 | A08 Ch2A line 345 | "Forthcoming: Vol08 Ch3 (money and trade) will supply prices in work-days" | A08 Ch3A exists (posted price board, unit of account); whether it supplies work-day prices has not been checked |
| X3-S06 | A02 draft power line 213 | "not yet written: crop-specific seed rates, sowing by broadcast and drill calibration" | A02 seed-rate chapter exists (A02-ch-seed-rate-and-sower-calibration-20261203T200452Z); threshing and sled/wagon draft remain unwritten |
| X3-S07 | A02 livestock line 50 | "Preserve the meat of every animal removed (later chapter; Vol02 Ch5)" | A02 salt, drying and pemmican chapter exists |

### Label map (sub-chapter labels used inside the chapters, not in file names)
- A05: Ch1A = water-power survey and sizing (A05-ch1-20261203T210000Z); Ch1B = overshot wheel, gear train, millstone (A05-ch1-20261203T230000Z); Ch2A = charcoal (A05-ch2-20261203T211605Z); Ch2B = rocket and masonry heaters (A05-ch2-20261203T213025Z); Ch2C = biogas (A05-ch2-20261203T223203Z).
- A09: Ch1A = mine ventilation and air testing; Ch1B = salt brine and evaporation fuel; Ch1C = shallow mine pillars, timber sets, haulage; Ch1D = coal quality, storage and coke; Ch1E = ore preparation, sluices, scrap sorting, sulphur. File names all begin A09-ch1-; use the timestamp or topic words.
- A02 files carry no chapter number (A02-ch-...). A04 files are "stage" numbered; stage numbers are not original chapter numbers.

### X3 addendum, 2026-12-03 (after rebase onto newer main)
Two runs landed between the scan and the push. X3-D10 (A02 threshing) is now partly supplied by the A02 harvest, threshing and winnowing chapter (development/A02/, commit e3a3a10); fish, dairy and egg preservation, fat rendering and fermentation remain unwritten. X3-D11 (A03 sick-room and isolation) is now partly supplied by the A03 Ch1 sick-room supplement (commit 72e8c27); Ch2, Ch3, Ch5, Ch6 remain. The next X3 run re-scans these two files for new pointers and adds their claims to packets RP-1 and RP-2 if they bear on water or doses.
