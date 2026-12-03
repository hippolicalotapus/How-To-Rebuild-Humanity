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
