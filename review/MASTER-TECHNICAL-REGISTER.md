# Master technical register
Version 0.1 — 2026-12-02. Draft control register, not a validated field manual.

## Initial procedure inventory
| Permanent ID | Subject | Status | Review authority / candidate source |
|---|---|---|---|
| WATER-001 | Source selection and contamination screening | Partial review | CDC emergency water guidance |
| WATER-002 | Boiling and altitude | Partial review | CDC / EPA emergency water guidance |
| WATER-003 | Chlorine disinfection and product strength | Correction required | EPA emergency disinfection |
| WATER-004 | Well recovery and testing | Open | Alberta Health Services / CDC |
| WATER-005 | Storage and dispensing | Open | WHO / CDC |
| WATER-006 | Winter water collection and fuel constraints | Open | Regional field review |
| MED-001 | Instrument cleaning, disinfection and sterilization | Open | WHO / CDC |
| MED-002 | Wound irrigation and care | Open | Clinical specialist |
| RESCUE-001 | Structural collapse and responder risk | Open | Technical rescue specialist |
| RESCUE-002 | Well and confined-space rescue | Open | Confined-space specialist |
| FIRE-001 | Wildfire evacuation and entrapment | Open | Wildfire authority |
| FOOD-001 | Preservation and botulism prevention | Open | USDA / Health Canada |
| SHELTER-001 | Heating, ventilation and carbon monoxide | Open | Fire and building specialist |
| TOOL-001 | Primitive toolmaking and inspection | Open | Materials and craft specialist |

Prior audit: V01-technical-audit-001.md. Statuses inherited from that audit where applicable; no new external verification claimed.

## Required record fields
ID; revision; procedure title; exact original volume/chapter/segment and line range; original checksum; every repeated occurrence; proposed correction and rationale; sources with edition/date/page; units and calculations; prerequisites; resource-constrained alternatives; emergency tradeoffs and stop conditions; regional applicability; illustration IDs; reviewer and verification evidence; publication status.

## Integration rules
Keep original files immutable. Record corrections in additive files until integration. Preserve full local instructions in each operational volume; never replace them with a bare cross-reference. Link each superseded passage to its archived original and correction. Check all repetitions, tables, captions and quick-reference cards. No release with unresolved critical conflicts. A source check is not a field test or specialist approval.

## Acceptance checks
- Original archive checksums unchanged.
- All source segments mapped to revised text or explicitly linked archival correction.
- Every repeated procedure has matching approved revision or documented regional exception.
- Numerical examples independently recalculated; units and assumptions explicit.
- Illustrations match the approved procedure and have provenance.
- Each volume remains usable offline on its own.
- Open critical issues visibly marked; no unsupported publication approval.

## Next batch
Populate exact occurrence mappings from the ten manuscripts, beginning with WATER-001 through WATER-004. Resolve source discrepancies before authoring dosing illustrations. The organized manuscript package is not yet synchronized to GitHub.

## Status update — 2026-12-03
WATER-003 and WATER-004 occurrence maps and independent checks: review/WATER-003-004-occurrence-map.md. Correction entries: registers/CORRECTION-REGISTER.md. WATER-003 changes from "Correction required" to "Source-checked, calculation-checked; corrections proposed (aged-bleach rule, stock design, drop calibration)"; WATER-004 is now "Source-checked; correction proposed (well shock dose below CDC target)". Audit W03's ~45 mg/L figure was not reproduced; both records retained. Alberta/Health Canada checks, specialist review and physical testing remain open. The archive is now inventoried: registers/ARCHIVE-INVENTORY.md.
