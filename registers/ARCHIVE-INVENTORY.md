# Archive inventory — original manuscripts (starter ZIP)

Generated 2026-12-03 from How-To-Rebuild-Humanity-starter.zip (SHA-256 b10f62afe663bada7ba28fecfead9c1e7f468e8b95464dae25a2211ea9b0d9bc) at repository main 9038072. Originals are byte-identical to the checksums in the ZIP's own originals/SHA256SUMS (10/10 verified with sha256sum -c). Nothing in the ZIP has been modified.

| Vol | First heading | SHA-256 | Bytes | Sections | Section bytes | Addenda | Addenda bytes | Unaccounted bytes |
|---|---|---|---|---|---|---|---|---|
| Vol01 | Volume 1, Chapter 1: Threat Assessment and the First 72 Hours | `c2b30f2ad640a5558f81bb5d84e09787f4f401bd3c712a5d2296bc10b386b549` | 383,102 | 7 | 359,013 | 2 | 24,087 | 2 |
| Vol02 | Volume 2, Chapter 1 — Gardening, Seed Saving & Season Extension | `aebc26bde5a4e0a4d842b71b9c02c0c0324c414c58a6c1bdda984ac763364c5e` | 451,843 | 6 | 392,371 | 4 | 59,470 | 2 |
| Vol03 | Volume 3, Chapter 1 — Infection Control, Hygiene & Wound Care | `9ddf496e9daee7091dcf3f60687ab98aa9a78d776c5e03dafc715deea789f766` | 356,152 | 6 | 321,175 | 2 | 34,975 | 2 |
| Vol04 | Volume 4, Chapter 1 — Stone, Wood & Hand Tool Making | `97fa3be35f9889cc5bac489714aff526f4b003abcacfcceb5d37d208ea8d78af` | 331,028 | 6 | 293,840 | 3 | 37,186 | 2 |
| Vol05 | Volume 5, Chapter 1 — Water Wheels, Windmills & Mechanical Power | `c1ca400f010fac3d0963fb81fe193ee41b91b730a7ead5aab1698a87224e9a21` | 339,570 | 6 | 339,568 | 0 | 0 | 2 |
| Vol06 | Volume 6, Chapter 1: Site Selection, Building Design & Timber Framing | `13d9bcfdbeda94f080ecea261f01cde73617b179f447dd7b5538ccb7ee97f9ec` | 350,283 | 6 | 282,010 | 4 | 68,271 | 2 |
| Vol07 | Volume 7 — Knowledge & Science | `1734e2bea7130df852a26aa6aab0f59365e722bdefd382cbef030aefa0a34da5` | 421,699 | 6 | 329,180 | 6 | 92,517 | 2 |
| Vol08 | Volume 8 — Society | `f57094a70cd95c6ca3aa1c4d82ae26b653f7a83d51bd5523e1339f54e3b5ee0e` | 922,787 | 6 | 585,608 | 10 | 337,177 | 2 |
| Vol09 | Volume 9, Chapter 1 — Mining, Quarrying, Coal, Oil & Mineral Processing | `ecb91d9b597736b507ff24e8870b9550ffe9ca642ec00a9e9adb45a9485a14ee` | 1,597,147 | 6 | 647,225 | 13 | 949,920 | 2 |
| Vol10 | Volume 10, Chapter 1 — The Master Timeline: Day 1 to Year 100 | `f0952e9c32a3376724882f113d26e3272cda61565a9407ef24fd65a751fbe601` | 1,131,729 | 5 | 545,755 | 9 | 585,972 | 2 |

Totals: 6,285,340 original bytes; 60 extracted sections (4,095,745 B); 53 addenda (2,189,575 B); unaccounted 20 B.

## Parity finding
For every volume, extracted section bytes plus addendum bytes equal the original byte count minus exactly 2. The 2-byte residue is consistent across all ten volumes and is most likely a trailing newline or separator at the split boundary; its content was not individually inspected. Extraction is therefore lossless at byte-count level. A byte-for-byte reassembly test (ordering of sections and addenda inside each original) has NOT been performed and remains open.

## Open items
- Mapping of Vol01–Vol10 to A01–A10 is presumed one-to-one by order; confirm each volume's subject against the A-series subject list before relying on it.
- Section (Cnn) and addendum files carry pass numbers (pass2–pass5); the original files already incorporate those passes. Pass-by-pass history of earlier revisions is not in the archive.
- ZIP also holds expansions/ (R01–R11, S01–S09 README placeholders), editorial/inventory.json, TOOLMAKING.md, illustrations/README.md; these were not audited here.
- Duplicate V01 chapter number noted in ZIP PROJECT-STATUS.md; not yet reconciled.

## Reassembly test 2026-12-03
Byte-for-byte reassembly performed: all ten originals match SHA256SUMS; every section and addendum in editorial/inventory.json is an exact contiguous substring of its original, with 0 missing, 0 overlaps and 0 gaps. The 2-byte residue is two leading newlines (0x0A 0x0A). Open item closed. See handoffs/decisions/DECISION-002-corrections-reassembly-and-review.md.
