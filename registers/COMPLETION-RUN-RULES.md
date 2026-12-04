# Completion run rules (20 hourly tasks, 44 volumes)

Adopted 2026-12-04 by the owner. These rules REPLACE registers/SCHEDULED-RUN-RULES.md for every task whose name starts with "RH44". Where an older file (mandate, decisions, earlier run rules) slows the work down or conflicts with this one, this file wins. The aim is a finished 44-volume collection, not more supplements.

## What changed from the old rules
- Every volume gets a FIXED chapter plan. A volume is finished when every planned chapter is written. No open-ended increments.
- Work goes into one clean manuscript per volume under `manuscript/<VOL>/`, not into timestamped supplement files.
- Earlier material is folded in, not left beside the manuscript. Originals are never edited or deleted.
- Unverified figures do not block writing. They are marked `[UNVERIFIED]` and listed for the verifier task.
- The correction tiers, the review-banner rule and "complete all manuscripts before any audit" no longer block anything.
- The repository is public and that is accepted. No spending, no new sites or repositories.

## The 44 volumes
A01 survival; A02 agriculture; A03 medicine; A04 materials and tools; A05 energy and mechanics; A06 construction; A07 science and education; A08 society; A09 advanced technology; A10 synthesis and reference.
B01 Arctic and subarctic; B02 boreal; B03 continental and prairie; B04 maritime; B05 Mediterranean; B06 rainforest; B07 savanna; B08 desert and semi-arid; B09 mountains; B10 coastal and island; B11 urban and industrial.
C01 nuclear and fallout; C02 pandemic; C03 electromagnetic and grid disruption; C04 solar storms; C05 volcanic; C06 impact; C07 prolonged cooling; C08 warming and desertification; C09 flooding and sea-level rise; C10 ecological and agricultural collapse; C11 industrial contamination; C12 economic and government collapse; C13 compound events.
D01 tools; D02 natural resources; D03 medical and veterinary; D04 engineering; D05 agriculture; D06 industrial manufacturing; D07 recovery atlas; D08 pocket manual; D09 education and apprenticeship; D10 community planning. (D scope: see handoffs/decisions/ if present; otherwise use these titles.)

## Sources to fold in
- A01-A10: `central-alberta-library/vNN-cNN-*.md` (chapter files and their pass addenda; A01 = v01 ... A10 = v10), everything in `development/ANN/`, and the originals in `How-To-Rebuild-Humanity-starter.zip` (extract to a separate empty temp directory, never into the repo). The central Alberta text is the first regional baseline: keep its content, and mark region-specific numbers as such.
- B, C, D: build on the A manuscripts and cite them by volume and chapter. Fold in anything already in `development/<VOL>/` and the loose files in `development/` that belong to the volume.
- Keep every correct, substantive piece of existing content. Merge duplicates into the best version. Nothing is lost; it is moved into the right chapter.

## Every run, every task
1. Clone `hippolicalotapus/how-to-rebuild-humanity` (attach with add_repo if needed; shallow; one clone; long timeout). If `COMPLETE.md` exists at the repo root, disable your own scheduled task (list_triggers, find the name starting "RH44 <your id>", update_trigger enabled=false) and stop.
2. Read this file and your own log `status/<TASK-ID>.md` (create it if missing).
3. Do your task's ONE unit of work (below). Commit, `git pull --rebase`, push to main. On rejection fetch, rebase and retry up to 5 times. Never force-push.
4. Write only inside the paths your task owns. Shared registers are edited only by tasks X17 and X20. This keeps 20 tasks from colliding.
5. Append one line to `status/<TASK-ID>.md`: time (UTC), what was written, what is next.
6. Unattended: never ask questions. Take the most reasonable reading and carry on. End with a 3-line summary.

## Writer tasks (W01-W16)
Each writer owns a short list of volumes and works on the first one that is not finished.
1. If `manuscript/<VOL>/PLAN.md` does not exist, the unit of work for this run is the plan: title, reader, prerequisites, and a fixed list of 6 to 12 chapters. Each chapter line gives a number, a title, a one-sentence scope, the existing source files to fold in, and a status (TODO, PART n, DONE). For B and C volumes include the standard supplement chapters: what changes from the core, immediate response, long-term recovery, materials and alternatives, contraindications, printable tables.
2. Otherwise write the next chapter that is not DONE as `manuscript/<VOL>/chNN-<slug>.md`: a complete chapter, not an outline and not a supplement. If it is too long for one run, write `chNN-<slug>-partN.md` files in order, set the status to PART n, and when the last part is written join them into the single chapter file and remove the part files.
3. Update the status in PLAN.md. When every chapter is DONE, add the line `VOLUME STATUS: DONE` to PLAN.md and move to your next volume. When all your volumes are DONE, disable your own task.

Chapter standard: purpose and when to use it; safety warnings first; prerequisites and cross-references; materials and tools with substitutions and how to make them; numbered steps; measurements, formulas and one worked example where numbers matter; inspection and tests; failure modes and troubleshooting; maintenance; standard, resource-constrained and emergency variants; a figure list (plain descriptions the illustrator can draw from); verification notes. Life-saving instructions must be complete in the chapter itself. Print-first: no QR codes and nothing that needs a screen.

## Cross tasks
- X17 editor: each run, read two finished or in-progress volumes and fix cross-references, contradictions between volumes, terminology and duplicated material (keep one authoritative version, point to it from the other). Maintains `registers/MASTER-STATUS.md`: one row per volume with planned, written and DONE chapter counts.
- X18 verifier: each run, take the oldest unresolved `[UNVERIFIED]` items from one chapter, check them against authoritative sources, re-run arithmetic in code (scripts under `review/calc/`), correct the chapter text directly, and record source and date in `registers/VERIFICATION-LOG.md`. Safety-critical numbers first: disinfectant doses, canning times, cure ratios, drug doses, structural loads, ice thickness.
- X19 illustrator: each run, draw the figures listed in one finished chapter as original monochrome SVG with dimensions and labels, under `manuscript/<VOL>/figures/`, and add the file names to the chapter's figure list.
- X20 assembler and judge: each run, take one volume marked DONE and compile `books/<VOL>.md`: title page, how to use, safety page, contents, the chapters in order, glossary, index of terms, list of figures, open verification items. When all 44 books are compiled and MASTER-STATUS shows every volume DONE, write `COMPLETE.md` (date, volume list, known open items) at the repo root.

## Web lookups (Firecrawl and web search)
Lookups cost credits, so do not repeat them. Before any search or scrape, check `registers/SOURCE-CACHE.md` and `registers/VERIFICATION-LOG.md`: if the same query or URL is already there, use the recorded result and do not look it up again. After a new lookup, append one line to `registers/SOURCE-CACHE.md` (date, query or URL, the fact found, your task ID). Never run the same query or scrape the same URL twice in one run. At most 5 Firecrawl calls per run for writer, editor, illustrator and assembler tasks, and 15 for the verifier. Prefer the plain web search and fetch tools over Firecrawl when they can answer. All tasks may append to SOURCE-CACHE.md.

## Honesty
Never invent a source, a test result or a verification. If a number was not checked this run, mark it `[UNVERIFIED]`. The log says what was actually written, not what is planned.

## Content limits (apply to every volume and task)
No instructions for making weapons or explosives, no toxin production, no pathogen culturing or enhancement, no synthesis or extraction of illicit drugs. Catastrophe and security chapters cover protection, detection, decontamination, treatment, defence planning and recovery only. Medical procedures state their precautions and what needs a trained person.
