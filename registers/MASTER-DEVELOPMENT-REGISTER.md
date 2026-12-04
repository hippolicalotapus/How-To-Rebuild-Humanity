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

## X3 re-scan, 2026-12-04 (run 2; additive, nothing above edited; 28 new A-series chapter files since the first scan)
Method: scripted scan of every .md added to development/A01 to A10 since the first X3 commit (a3015ea), for file paths, "A0x ChN" and "VolNN ChN" pointers and wording such as "not yet developed", "later supplement", "cited from its title only"; then read in context. Result of the path check: no dangling file path found in the new files (calc scripts and figures cited exist). Real clock at the start of the run: 2026-12-04T02:10Z.

### Closed since the first scan (the thing now exists; the old pointer text is stale until the owning chapter is next touched)
| ID | Was | Now |
|---|---|---|
| X3-D01 | A01 Ch1 points to food procurement as unwritten | A01 Ch5 exists (development/A01/A01-ch5-20261203T230800Z-food-procurement-energy-ledger-and-safe-handling.md). Add as stale pointer X3-S08 |
| X3-D02 | navigation and first 90 days unwritten | A01 Ch6 exists (A01-ch6-20261204T001225Z-navigation-travel-scavenging-and-the-90-day-count.md); it points to A07 Ch1E for latitude and the equal-length circle. Stale pointer X3-S09 |
| X3-D09 | C03 and D04 point to "A05 (original Vol05 Ch3)"; electricity not developed | PARTLY closed: A05 Ch3 small-DC supplement exists (A05-ch3-20261203T232812Z-small-dc-electricity-budget-battery-wiring-dump-load-generator-match.md): battery, cable, fuse, dump load, generator match, hydrogen and ventilation. Still missing there: panels (original s3), rewinding (s8.5), AC and household wiring, grounding/lightning, EMP protection of A-side loads. RP-6 updated |
| X3-D10 | A02 threshing, seed rates; cold-climate and seed-saving unwritten | A02 now also has cold-climate crop calendar and seed-saving chapters. Fish, dairy and egg preservation, fat rendering and soap, fermentation brine, draft for sleds/wagons/mowers remain unwritten |
| X3-D11 | A03 Ch4 pre-eclampsia, Ch5 dentistry and chronic medicine unwritten | A03 Ch4B (pre-eclampsia, eclampsia, labour clock) and Ch5 (dental infection, chronic-condition continuity) exist. A03 Ch2 sanitation, Ch3 medicines (herbal/drugs), Ch5 surgery and anaesthesia alternatives, Ch6 mental health remain; RP-2 updated |
| X3-D06 | A09 Ch1 points to "A09 Ch2 (steel and machine tools), not yet drafted" | A09 Ch2 now has steel and cast-iron routes, foundry, rolling/drawing/lathe files (three files in development/A09/). Stale pointer text in A09 Ch1C/D/E (X3-S10) |
| X3-D08 | A05 Ch1 wind and mechanisms not drafted | A05 Ch1 windmill and mechanisms files exist. Ethanol and biodiesel (original Ch2 s9, s10) still unwritten |

### Open dependencies (a chapter points to something not yet written) and new ones
| ID | Pointer (file, line) | What is needed | Volume that must supply it |
|---|---|---|---|
| X3-D04 | A01 Ch1 "A01 Ch2" (shelter, insulation, clothing) | still unwritten; A01 has Ch1, Ch3 (three files), Ch4 (two), Ch5, Ch6 and the cold-refuge stage file, no Ch2 | A01 (Ch2) |
| X3-D05 | A08 Ch3A line 453; A08 Ch6A line 32; A07 Ch6A line 505 | paper, ink, printing, bookbinding, protecting books. Source in the original is Vol04 Ch6 (basic chemistry: soap, lye, alcohol, vinegar, paper, ink, dyes; as in the first scan). A04 has no paper or ink chapter yet. A07 Ch6A defers s5 (paper, ink), s8 (library), s9.4 (printing) and s11 (protecting books); A08 Ch6A assumes the A volumes will supply paper, ink and clay | A04 (original Vol04 Ch6), with A07 Ch6 later supplements |
| X3-D13 | A05 Ch3 (line 260) "s3 panels; not yet developed here", "s8.5 rewinding, not yet developed here"; line 94 sun-hours table cites original s3.2 | solar panel selection and wiring, rewinding of salvaged motors and generators | A05 (Ch3 further supplements); D04 for the electronics side |
| X3-D14 | A02 seed-saving (line 332) says D06 Ch1 (seed moisture, longevity, germination error, regeneration population size) "was cited by the A02 seed-rate chapter from its title only; its numbers have not been compared" | D06 Ch1 now exists (development/D06/D06-ch1-20261204T080000Z-seed-moisture-longevity-and-regeneration-size.md). Needed: a numeric comparison of the A02 seed-rate and seed-saving figures against D06 Ch1, recorded in the correction register. Not done by X3 (X3 records, does not draft) | A02 (next run) with D06 |
| X3-D15 | A01 Ch3 ignition (line 677) "Vol 2 Ch 5 (beeswax and candles), Vol 4 Ch 3 (glass for lamp chimneys). Not yet developed here" | beeswax and candles; glass for lamp chimneys. Glass melting now exists in A04 stage10 (glass salvage, remelt, annealing), but lamp-chimney forming, window glass and lead or borosilicate glass are marked open there | A02 (candles), A04 (lamp chimneys; window glass) |
| X3-D16 | A04 stage10 (line 311) | open in that file: lead and borosilicate glass, glass blowing, window-pane casting, optical glass, glaze chemistry (Vol04 Ch3 s7.1), measured melt trials | A04 |
| X3-D17 | A01 Ch6 (lines 69, 398, 573, 585) | ice-travel loads are owned by B01 Ch1 (Gold's formula, source S1). Checked by X3 2026-12-04: A = 3.5 to 4 in A01 Ch6 matches B01 Ch1 (its section 2 and Table 3 rows). Still open: A01 Ch6 reads the original's "white ice is roughly half" two ways (half strength 10.6 cm, half thickness 7.5 cm) and uses the stricter 7.5 cm "until B01 Ch1's source is read"; B01 Ch1 should state which reading its source supports | B01 (owner); A01 Ch6 (pointer) |
| X3-D18 | A06 Ch6 (line 174, "treat the water (A03)") and B08 Ch2 s11 | well shock dose. **B08 Ch2 s11 uses 50 mg/L** (labelled "SOURCE AHS Table 1"), while DECISION-002 retires 50 mg/L as the standard and adopts at least 100 mg/L (Tier 2, X4 confirmed). Needed: owner direction on how B volumes reconcile (see OPEN-DECISIONS item 14). B content not touched | B08 (owner of s11), A01 water chapter |
| X3-D07, X3-D12 | unchanged from the first scan, except X3-D12: CO poisoning first aid is now at A01 Ch4 s6, s9.6 | (see first scan) | A07 Ch5/6; A01 Ch4 with RP-2 |

### New stale pointers (fix by additive note when next touched)
| ID | Where | Says | Now |
|---|---|---|---|
| X3-S08 | A01 Ch1 lines 8, 290 | food procurement not written | A01 Ch5 exists |
| X3-S09 | A01 Ch1 lines 8, 41, 290 | navigation / 90 days not written; shadow-stick north | A01 Ch6 exists; A07 Ch1E has the circle |
| X3-S10 | A09 Ch1C line 24, 210; Ch1D line 138; Ch1E | "A09 Ch2 (steel and machine tools), not yet drafted" | A09 Ch2 files exist (steel and cast iron routes, foundry, rolling/drawing/lathe) |

### Cross-chapter consistency checks that failed (record only; no chapter edited)
1. **Chimney draught minimum.** A01 Ch3 stove chapter (s.8.6 step 4, line 73) quotes "about 12 Pa" as a minimum often quoted for wood stoves (UNVERIFIED). A06 Ch2B s9.8 gives a target of 12.5 to 25 Pa at the collar and "below 10 Pa expect smoke", sourced at excerpt level to RDOS British Columbia (0.05 to 0.10 in w.c. = 12 to 25 Pa) and a vendor page (0.04 to 0.08 in w.c. = 10 to 20 Pa). A01 Ch3 Table 11 is a conversion table for 4 to 30 Pa of "typical drafts", not a pass range, but the first version of owner test sheet TS-05 used 4 to 30 Pa as its pass range, so a reading of 4 to 8 Pa would have passed. TS-05 corrected additively (see its update note).
2. **Whole game birds.** A01 Ch5 s9.12 keeps 74 C for pieces of game birds and points to A10 for whole birds; A10 Ch2 supplement B says 82 C for "whole poultry, whole game birds"; A02 salt chapter s8.9 uses 74 C. Health Canada: 82 C is stated for whole poultry only (C-A10-5a). Already OPEN-DECISIONS item 3; now three chapters.
3. **Pain-drug ceilings.** A03 Ch5 s8.3 shows that the original's "ibuprofen 400 mg every 6 to 8 h, max 1,200 mg/day" and "acetaminophen 500 to 1,000 mg every 6 to 8 h, max 3,000 mg/day" are self-contradictory at the short interval (1,600 and 4,000 mg/day), logged as C-A03-13 and C-A03-14. Reproduced by X3 (review/calc/X3_packet_spotchecks_20261204.py). Goes to RP-2 for a pharmacist.
4. **Whole-volume counts.** VOLUME-PROGRESS A04 row says "Original Vol04 has 2 chapters"; the original has six (Ch1 stone/wood/hand tools, Ch2 blacksmithing/smelting, Ch3 ceramics/brick/lime/cement/glass, Ch4 textiles/leather, Ch5 cordage/basketry/adhesives, Ch6 basic chemistry/paper/ink; ARCHIVE-INVENTORY lists 6 sections, and the A04 stage08 and stage10 files cite Vol04 Ch3 and Ch5). Corrected by dated note in VOLUME-PROGRESS.
