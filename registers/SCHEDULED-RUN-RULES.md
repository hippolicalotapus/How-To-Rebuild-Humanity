# Scheduled run rules (one hourly run per volume)

Each of the 44 scheduled tasks advances ONE volume per run. Read this file first, then do the steps.

## Steps
1. Attach and clone hippolicalotapus/how-to-rebuild-humanity (shallow, one clone, long timeout). Read PROJECT-MANDATE.md, PRINT-FIRST-STANDARD.md, COLLECTION-ARCHITECTURE.md, registers/MASTER-DEVELOPMENT-REGISTER.md and the newest files in handoffs/pipeline/ that mention your volume. The original manuscripts are in How-To-Rebuild-Humanity-starter.zip; extract to a separate empty temp directory, never into the repo.
2. Find your volume's status in registers/VOLUME-PROGRESS.md (create the row if missing). Pick the next incomplete chapter or gap. For A01–A10 continue from the matching original manuscript (Vol01–Vol10, presumed same order) rather than rewriting finished work. For B, C and D, build on the A-series chapters they depend on and cite them.
3. Produce ONE substantive increment: real instructional text, not an outline. Every instructional chapter follows the 20-element standard (purpose, principles, prerequisites, materials, tools and how to make them, substitutions, steps, drawings, measurements, formulas with worked examples, inspection and tests, failure modes, troubleshooting, maintenance, resource use, environmental limits, risks, cross-references, sources and verification status). Separate standard, resource-constrained, emergency and last-resort conditions. No procedure may end at "obtain a manufactured part" without a tool-making or substitution path. Print-first: no QR codes, no online-only content; every calculation gets a formula, worked example and, where useful, a table.
4. Check facts and arithmetic as you write: consult authoritative sources, record them with dates, run calculations in code and keep the script under review/calc/. Never fabricate references, test results or verification claims. Mark anything unverified as unverified.
5. Write new files only under development/<volume-id>/ using a unique timestamped name. Never edit or delete originals or other volumes' files. Illustrations: original monochrome SVG with dimensions and labels, under development/illustrations/<volume-id>/, listed in registers/ILLUSTRATION-REGISTER.md. Log corrections in registers/CORRECTION-REGISTER.md and verification levels in registers/VERIFICATION-REGISTER.md.
6. Update your row in registers/VOLUME-PROGRESS.md (what exists, what remains, percentage of planned chapters drafted, open verification items) and add a short handoff to handoffs/pipeline/.
7. Commit with a clear message. `git pull --rebase` then push to main as a fast-forward. Other volume runs push to the same repo: on rejection fetch, rebase and retry up to 5 times with short waits. Never force-push. If the clone returns HTTP 429, wait 5 seconds and retry once.

## Safety limits (all volumes)
- No weapon, explosive, toxin, pathogen-enhancement or drug synthesis detail. Named explicitly (2026-12-03): no synthesis, extraction, precursor or process detail for LSD or other ergot-derived compounds (including from rye ergot) and none for methamphetamine or other illicit drugs. Ergot is covered only as a food-safety hazard (recognising contaminated grain, cleaning and discarding it, ergotism symptoms and when to seek care); methamphetamine only as a contamination or exposure hazard where relevant. This applies to every volume and every task, including X1-X4. Where a catastrophe volume (nuclear, biological, chemical) touches these, cover protection, detection, decontamination, treatment and recovery only.
- Medical and hazardous procedures: state precautions, list what needs specialist review, and do not present unverified improvisation as proven.
- Do not publish anything publicly. No public release, no spending, no new public repositories or sites.

## Completion and self-stop
A volume is complete only when every planned chapter is written to the 20-element standard, its illustrations exist, cross-references resolve, its calculations are independently re-run, and remaining specialist or physical-test requirements are documented in the registers. When that is true, set the row to "Complete pending external review" and stop this scheduled task: find it with list_triggers (name starts with "RH <volume-id>") and disable or delete it with update_trigger or delete_trigger. Do not mark complete early to stop the schedule.

## Honest reporting
The handoff states what was actually written this run, what was checked and how, and what remains. Distinguish completed work from proposed work.

## Standing decisions (read before each run)
Read every file in handoffs/decisions/. They bind all runs: DECISION-001 (Collection D scope, B/C chapter lists), DECISION-002 (correction tiers, review banner rule, no spend). Tier 1 corrections may be written into chapters as additive notes now; Tier 2 only after X4 records a primary source; Tier 3 not at all.
