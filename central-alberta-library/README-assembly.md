# README — Assembly and Printing

*Updated QA run 3 (2026-12-02). All 60 chapter files exist (Vol 1 has 7 files, Vol 10 has 5; there is no V10C6).*

## Concatenation order (per volume)
Front matter first (`book/00-front-matter.md`), then each volume in this order. Shell globbing `v01-c*.md` sorts correctly. **Revision-pass addenda** (`*-passN-addendum.md`) hold later corrections and expansions: append each addendum **after** its main chapter file (glob `v09-c03-*.md` already sorts the main file first, then the addenda).

- **Vol 1:** v01-c01-threat-assessment-first-72-hours, v01-c01-water, v01-c02-shelter, v01-c03-fire-heat-light, v01-c04-first-aid-trauma, v01-c05-foraging-hunting-fishing, v01-c06-navigation-first-90-days
- **Vol 2:** v02-c01-gardening-seeds, v02-c02-grains-field-crops, v02-c03-food-preservation, v02-c04-cooking-nutrition-fermentation, v02-c05-livestock, v02-c06-soil-permaculture
- **Vol 3:** v03-c01-infection-hygiene, v03-c02-sanitation, v03-c03-herbal-medicine, v03-c04-childbirth-child-care, v03-c05-dentistry-surgery-chronic, v03-c06-mental-health-morale
- **Vol 4:** v04-c01-hand-tools, v04-c02-blacksmithing-metallurgy, v04-c03-ceramics-brick-lime-glass, v04-c04-textiles-leather, v04-c05-cordage-basketry-adhesives, v04-c06-basic-chemistry
- **Vol 5:** v05-c01-water-wind-power, v05-c02-fuel-charcoal-heating, v05-c03-electricity-batteries, v05-c04-engines-machines, v05-c05-transportation, v05-c06-communications
- **Vol 6:** v06-c01-building-timber-framing, v06-c02-masonry-earth-building, v06-c03-roofs-insulation-winter-house, v06-c04-wells-pumps-irrigation, v06-c05-roads-bridges-fences-mills, v06-c06-settlement-planning-fire-safety
- **Vol 7:** v07-c01-mathematics-measurement, v07-c02-physics-mechanics, v07-c03-chemistry-principles, v07-c04-biology-ecology-germ-theory, v07-c05-earth-science-weather-calendar, v07-c06-literacy-education-records
- **Vol 8:** v08-c01-governance-decision-making, v08-c02-law-justice-conflict, v08-c03-economy-trade-money, v08-c04-community-logistics, v08-c05-population-family-genetics, v08-c06-culture-ethics-memory
- **Vol 9:** v09-c01-mining-quarrying-fuels, v09-c02-steel-machine-tools, v09-c03-electronics-computing, v09-c04-medical-technology, v09-c05-mechanized-farming-fertilizer, v09-c06-salvage-reverse-engineering
- **Vol 10:** v10-c01-master-timeline, v10-c02-quick-reference, v10-c03-glossary-index, v10-c04-troubleshooting-decision-trees, v10-c05-using-this-library

Exclude `PROGRESS*.md`, `QA-report.md`, `COMPLETE.md` and this README from printed volumes.

## Build a PDF per volume (pandoc)
Download the files from the Project into a folder called `book/` first.
```
for v in 01 02 03 04 05 06 07 08 09 10; do
  pandoc book/00-front-matter.md book/v$v-c*.md -o vol$v.pdf \
    --toc --toc-depth=2 -V geometry:margin=2cm -V fontsize=11pt \
    --pdf-engine=xelatex
done
```
Without LaTeX, convert to HTML (`pandoc … -o volNN.html --toc -s`) and print to PDF from a browser. Chapters are long (7,000–30,000 words each, plus addenda); a volume may run 300–800 pages. Consider printing per chapter and binding chapters separately. Very wide tables may overflow in PDF; use landscape for V10C2 and V10C3. Emoji/box characters (☐, ✔) may need a font such as DejaVu Sans.

## Print layout suggestions
- A4 or US Letter, portrait, 2 cm margins, 11 pt serif body, tables in 9 pt. Single-sided for workshop use; double-sided to save paper.
- Start each chapter on a new page; put the chapter summary and safety section on their own pages where possible so they can be pulled out.
- Print V10C2 quick-reference cards and V1C1 on heavy paper, laminated if possible.
- Binder: 3-ring, one binder per volume (Vols 2, 3, 9 and 10 may need two), tab dividers per chapter. Keep two copies at separate sites.
- Long-term storage: acid-free or laser-printed paper (not inkjet), sealed in plastic with desiccant, in a dry, frost-free place.
- **Print the corrections.** Attach the "Open issues" list from `QA-report.md` to the front of each binder and write the corrected value in the margin until the chapter text is fixed.

## Hand-copying the key chapters (no printer)
Priority order:
1. V1C1 threat assessment and 72-hour plan.
2. V1C1b water (sections 1.1, 1.6, 1.9, 1.13).
3. V1C4 first aid (bleeding, CPR in §6.6, the pocket card).
4. V3C2 sanitation (2.1–2.3, 2.12) and V3C1 hand-washing and wound card.
5. V1C2–C3 shelter, fire, stove and carbon monoxide rules.
6. V2C3 preservation and V2C1–C2 seed and planting calendar.
7. V10C2 quick-reference cards; V10C1 timeline; V10C4 decision trees.
8. V6C1–C3 winter house, V6C4 wells, V6C6 fire safety.
Copy numbered steps, tables of quantities and safety lists first; skip explanations. Use pencil or carbon ink, write dates and chapter names on each page, double-check numbers, and copy the **corrected** figure, not a known error.

## Known gaps before printing
- 16 of 60 chapters have three recorded revision passes; the rest are still being revised hourly.
- Several MAJOR items remain open in `QA-report.md` ("Open issues"); do not print for field use without the corrections sheet.
- No PDF has been built yet (text still changing; build when QA reports all chapters at R ≥ 3).
