# D06 Ch1 — Seed preservation arithmetic: moisture, storage life, germination testing and regeneration population size

Additive draft, UTC 2026-12-04. Volume D06 (working title "Advanced agriculture, genetics and seed preservation"; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D06_seed_calc.py, output D06_seed_calc.out.txt) and key values hand-checked. No seed was dried, stored or tested for this chapter; nothing here is validated. Source values were read from web pages on 2026-12-04 (section 19).
Scope: the numbers that decide whether a saved seed lot is still alive and whether regrowing it keeps its genetic diversity. Crop breeding, grafting, tissue culture and recalcitrant (non-dryable) seeds are not covered. No pathogen-enhancement, toxin or other hazardous biology is given or intended.
Cross-references: A04 Ch2 and A07 Ch1A (weighing, water cube, thousand-seed weight by balance); A01 (clean water for tests); B-series climate volumes (cool, dry storage sites; B03 prairie seasons for Alberta); C10 (soil and food recovery, seed as the scarcest input); CERAMICS-001.md (sealed glazed jars); AGRICULTURAL-TOOLS-001.md (sowing and threshing tools); D02 Ch1 (lime and ash, a non-food use of the same ash that must not contaminate seed).

## 1. Purpose
Let a reader who has a handful of saved seed (a) measure how dry it is, (b) dry it to a storage-safe level, (c) predict roughly how long it will stay viable, (d) test germination with an honest error bar, and (e) decide how many plants to grow out so the next seed crop still carries the variety's diversity.

## 2. Principles
1. Most food-crop seed is "orthodox": it survives drying and cooling, and its life lengthens as moisture and temperature fall [S1]. Seed that cannot be dried (many tree crops: avocado, mango, citrus types, oak, cocoa) is "recalcitrant" and is outside this chapter; it must be kept growing or sown fresh.
2. Moisture content (MC) is the controllable variable. Genebank practice dries orthodox seed to about 3–7% MC (fresh-weight basis) at 10–15% relative humidity, 10–20 °C, then stores it sealed, cold, at about −18 °C [S1, S2]. The values vary by species (oily seed is stored drier than starchy seed by equilibrium); the source ranges are used here and the species-specific values are UNVERIFIED.
3. Harrington's thumb rules: each 1 percentage-point fall in MC (between about 5% and 14%) roughly doubles storage life; each 5.6 °C (10 °F) fall in temperature (roughly 0–50 °C) roughly doubles it [S3]. These are approximations, not laws; below about 5% MC extra drying does not keep helping [S3, wording of range UNVERIFIED].
4. A germination percentage from a finite sample is an estimate with an error. 100 seeds at a true 90% will often read anywhere from about 84% to 96%.
5. Each saved generation draws on the plants actually grown. Too few parent plants loses rare alleles at once and raises inbreeding every generation. Sampling theory gives a minimum (Marshall and Brown 1975) [S4, S5].

## 3. Prerequisites
A balance or the water-cube method (A07 Ch1A) readable to 0.1 g (smaller if seed lots are small, see section 9); an oven or other controlled dry heat (section 7); clean airtight containers; a cool, dry, dark place; ability to multiply, divide and use powers of two.

## 4. Materials
Seed (a named variety, harvest year, source field recorded); airtight containers (glass jars with gasketed lids, glazed ceramic with wax or fat seal, metal tins; not paper alone); drying agent (section 7: dry heat from sun is the base option; dried rice or wood-ash/lime are UNVERIFIED desiccants and flagged); labels in pencil or carbon ink inside and outside the container.

## 5. Condition tiers
- **Standard** (supplies work): laboratory-style drying room at 15% RH, moisture meter, sealed foil packs, freezer at −18 °C [S1].
- **Resource-constrained**: sun- and air-drying in low-humidity weather, oven-dry moisture checks with a balance, sealed jars with desiccant, cool cellar or cold-climate storage (Alberta winter ground store below 0 °C is plausible but UNVERIFIED for specific seed).
- **Emergency**: no balance. Use the bite and snap tests (section 11) and keep seed in the coolest, driest, sealed place available; plant a portion every year (section 14).
- **Last resort**: if storage is impossible, grow the variety out each season (living collection) and share seed between households so no lot rests on one site.

## 6. Tools and how to make them
- **Seed drying tray**: a shallow wooden frame with woven cloth or net bottom, 0.5 m × 0.5 m, so air passes under and over. Make with sawn lath and cord (see PRIMITIVE-WORKSHOP notes).
- **Moisture oven**: seed MC by oven-drying needs a steady heat source. Primitive substitute: a clay or metal container on a stable low heat; temperature cannot be controlled without a thermometer, so this is an approximation (see section 7). Do not exceed boiling temperature of water by a wide margin: seed charring invalidates the weighing.
- **Sieve and sorting trays** for removing debris and broken seed; aspirated by wind winnowing.
- **Weights**: a balance of two pans with known masses made from coins or water volumes (A07). For small samples use the water-cube method at 1 mL = 1 g.
No step here ends at "buy a manufactured meter or freezer": every one has a balance-and-heat or cool-place substitute.

## 7. Method A — Moisture content by oven-drying
**Formula.** Wet-basis moisture content: MC = (W − D) / W, where W = fresh sample mass and D = dry mass after heating. (Genebank and seed-testing laboratories commonly use dry heat at about 103 °C for 17 hours, or 130 °C for shorter times by species [S6, UNVERIFIED in this run; confirm the ISTA rule before reliance].)
**Worked example 1.** A 100 g sample dried to 88 g: MC = 12/100 = 12.0% (script check).
**Steps (resource-constrained).**
1. Take a representative sample: at least three small handfuls from different depths of the container, mixed.
2. Weigh W into a light dish with the dish mass known.
3. Heat gently and long, stirring rarely; a seed that darkens is overheated (discard that sample).
4. Cool in a sealed jar (seed re-absorbs moisture in open air within minutes), then weigh D.
5. Compute MC. Repeat once; if two results differ by more than 0.5 percentage points, repeat a third time.
**Limits.** Seeds high in oil can lose volatile compounds in prolonged heat, so MC is slightly overestimated; this error is UNVERIFIED in size.

## 8. Method B — Drying to a target and the water to remove
**Formula.** For seed mass m at MC1 dried to MC2 (fresh-weight basis): dry mass D = m(1 − MC1); final mass F = D/(1 − MC2); water to remove = m − F.
**Worked example 2.** 1.000 kg at 12% → 6%: D = 0.880 kg; F = 0.880/0.94 = 0.9362 kg; remove 63.8 g (script). 1.000 kg at 14% → 7%: remove 75.3 g. 10.000 kg at 10% → 5%: remove 526.3 g.
**Table 8.1 — Water to remove from 1 kg**
| MC1 | MC2 | Remove |
|---|---|---|
| 12% | 6% | 63.8 g |
| 14% | 7% | 75.3 g |
(10 kg at 10% → 5%: 526.3 g.)
**Procedure.** Spread the seed 1–3 cm deep on trays in shade with moving, dry air (not hot sun on seed: heat above about 35–40 °C can damage some seed; threshold UNVERIFIED). Weigh and re-compute MC by Method A on a side sample every day until the target is reached. Dry before sealing: a sealed jar of damp seed moulds and heats.
**Desiccant sizing.** If a desiccant of capacity c grams of water per gram is used (c must be measured by weighing a known sample before and after exposure; no value is assumed here), mass of desiccant = water to remove ÷ c. A desiccant held in a separate cloth bag in the sealed jar, not mixed with seed.

## 9. Method C — Predicting storage life (Harrington)
**Formula.** Life multiplier = 2^(ΔMC) × 2^(ΔT / 5.6) where ΔMC is percentage points of MC lowered and ΔT is °C of storage temperature lowered [S3]. Valid for orthodox seed, MC about 5–14%, T about 0–50 °C.
**Worked example 3.** Dry from 10% to 6% (ΔMC = 4) at the same temperature: 2^4 = 16× life. Cool by 11.2 °C and dry by 3 points: 2^3 × 2^2 = 32×. Cool 10 °C alone: 2^(10/5.6) = 3.45×. (Script.)
**Reading it.** The rule is relative: you need one measured data point (the lot's present half-life or a known storage life at a known condition) to turn a multiplier into years, and the rule fails at the extremes (script row "MC drop 5, temp drop 20" gives ×380, well outside tested range: do not use).
**Planning.** Choose the cheaper lever first: a 4-point drying (×16) beats a cellar that is 10 °C cooler (×3.45), and costs only a balance and dry weather.

## 10. Method D — Germination test with an error bar
**Steps.** Count four lots of 25 (or two of 50 or one of 100) seeds, evenly sampled. Lay them on damp (not wet) cloth or paper in a covered dish, kept at a steady room temperature (many crops germinate best near 20–25 °C; exact species temperatures UNVERIFIED). Count normal seedlings (strong root and shoot) after the species' typical period (4–14 days is common; UNVERIFIED by species), removing and counting as you go. Do not count weak or deformed sprouts.
**Formula.** Germination p = normal seedlings / n. Standard error SE = √[p(1 − p)/n]; 95% interval ≈ p ± 1.96 SE (normal approximation, unreliable for p near 0 or 1 or very small n).
**Table 10.1 — 95% half-width in percentage points**
| True p | n = 100 | n = 200 | n = 400 |
|---|---|---|---|
| 0.95 | ±4.3 | ±3.0 | ±2.1 |
| 0.90 | ±5.9 | ±4.2 | ±2.9 |
| 0.80 | ±7.8 | ±5.5 | ±3.9 |
| 0.50 | ±9.8 | ±6.9 | ±4.9 |
**Worked example 4.** 88 normal of 100: p = 0.88; SE = √(0.88×0.12/100) = 0.0325; ±1.96 SE = ±6.4 points → 82–94%. (Hand-check; table row p = 0.90 gives ±5.9.) Conclusion: a drop from 90% to 85% between two 100-seed tests is NOT evidence of ageing.
**Decision.** Re-test when you expect a real change, using at least 200 seeds for lots you cannot replace. Record date, MC, storage place, temperature, n and result on the batch sheet (section 13).

## 11. Emergency checks without a balance
- **Snap or bite test**: a seed that cracks cleanly (brittle) rather than bending or denting is probably dry enough for storage in cool conditions. Qualitative only, UNVERIFIED as a threshold; do not rely on it for lots you cannot replace.
- **Float test** in water: hollow or insect-damaged seed floats; sinking seed is not proof of viability.
- **Cut test**: a firm, white or cream interior (species dependent) is a weak sign of life; shrivelled or discoloured interior is a sign of death. Weak evidence; a germination test is the only reliable check.

## 12. Regeneration: how many plants to grow out
**Principle.** The chance that at least one copy of an allele with frequency q is in a sample of g gametes is 1 − (1 − q)^g. To reach probability P: g ≥ ln(1 − P) / ln(1 − q).
**Worked example 5 (q = 0.05, P = 0.95).** g = ln 0.05 / ln 0.95 = 58.4 → 59 gametes [S4]. An outcrossing plant contributes two gametes to this sampling → 30 plants. A fully self-pollinated plant contributes one effective gamete (its two are identical) → 59 plants. This matches the published statements: 30 plants for outcrossers, 59 for selfers [S5].
**Table 12.1 — Plants to sample (script)**
| q | P | gametes | outcrossing plants | selfing plants |
|---|---|---|---|---|
| 0.10 | 0.95 | 29 | 15 | 29 |
| 0.05 | 0.95 | 59 | 30 | 59 |
| 0.05 | 0.99 | 90 | 45 | 90 |
| 0.02 | 0.95 | 149 | 75 | 149 |
**Practical floor.** Sample and later grow at least 30 (outcrossing) to 60 (selfing) plants; published guidance for seed collecting suggests about 50 plants for crop species [S4], which sits between the two. Use more where seed is scarce for rare traits.
**Inbreeding per generation.** ΔF = 1 / (2 Ne); Ne = 4 Nm Nf / (Nm + Nf); after t generations F = 1 − (1 − ΔF)^t (standard population genetics; formulas not source-checked in this run).
**Table 12.2 — Examples (script)**
| Males Nm | Females Nf | Ne | ΔF per generation | F after 10 gen |
|---|---|---|---|---|
| 25 | 25 | 50.0 | 1.00% | 9.6% |
| 10 | 40 | 32.0 | 1.56% | 14.6% |
| 5 | 5 | 10.0 | 5.00% | 40.1% |
| 1 | 49 | 3.9 | 12.76% | 74.4% |
**Worked example 6.** One pollen-donor plant fertilising 49 seed-bearing plants (Nm = 1, Nf = 49): Ne = 4×1×49/50 = 3.92, not 50. Diversity is set by the scarcer sex or pollen source.
**Isolation.** Cross-pollinated crops must also be spaced or separated so varieties do not mix; distances are species-dependent and not given here because no verified table was obtained this run (UNVERIFIED, to be added).
(Figure D06-F01 plots plants needed against allele frequency for this section.)

## 13. Sowing plan and batch sheet
**Formula.** Seeds to sow = plants wanted ÷ (germination × field emergence fraction).
**Worked example 7.** Want 60 plants; germination 85%, field emergence 80% → 60/0.68 = 88.2 → sow 89. At germination 60% → 125; at 30% (emergence 70%) → 286.
**Thousand-seed weight.** Mass of n seeds = TSW × n / 1000: TSW 40 g, 50,000 seeds → 2,000 g; TSW 3 g, 20,000 seeds → 60 g.
**Packet rule.** Keep at least 400 seeds for testing plus a reserve of 500 (900 total) for a lot of any value; smaller lots must be grown out earlier.
**Batch sheet (print and copy).** Variety ______ Harvest year ____ Field ______ Plants harvested ___ (pollination type ___) | MC after drying __% (Method A, n=__ runs) | Container ______ Desiccant ______ | Storage place ______ Temp range __–__ °C | Germination test: date ____ n=__ normal=__ p=__ ±__ | Re-test due ____ | Notes ______.

## 14. Inspection, tests and maintenance
- Check sealed jars monthly in the first season for condensation, mould odour or insect holes; any sign means re-dry and re-seal, discarding visibly mouldy seed.
- Keep two copies of every lot in two places (fire, flood, rodents).
- Re-test germination at set intervals (e.g. every 2–3 years in resource-constrained storage; interval UNVERIFIED) and grow out when germination falls below a threshold you decide in advance (many practitioners use about 85% of the starting level; UNVERIFIED).
- Grow out a share of every lot each year as an insurance copy in emergency conditions.

## 15. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Mouldy seed in sealed jar | sealed above safe MC; leak | discard visibly mouldy seed; re-dry remainder; re-test |
| Weevil holes, fine dust | insects present at harvest | isolate; freeze/cold treatment and sealing (details UNVERIFIED); screen new seed |
| Germination falls fast | MC too high or warm store | apply section 9; grow out now |
| Test varies widely between runs | n too small | n ≥ 200, section 10 |
| Variety changes appearance after grow-out | too few plants; cross-pollination | section 12; isolate; select to type |
| Seed does not dry below 15–20% MC and is tougher or fatty | recalcitrant or intermediate species | do not dry further; sow fresh; use living collection |

## 16. Resource use, environment and limits
Resource use: one 60-plant grow-out of a 40 g/1000-seed crop at a yield of 1 g seed per plant needs no extra land beyond the plot but takes a season; ash, fuel and cloth for drying are small. Environmental limits: humid climates (B03/B04 volumes) make drying in open air slow; use stove-side or sealed-desiccant drying. Hot lowlands shorten life (Harrington). Cold, dry storage: freezing seed with MC above about 12–14% can cause ice damage (UNVERIFIED threshold): dry first.

## 17. Risks and specialist review
- Mould (aflatoxin-producing species on peanuts, maize, tree nuts) can make seed unsafe to eat; never feed mouldy stored seed to people or animals.
- Treated seed (dyed or chemically coated in the old world) is NOT food; this volume assumes untreated seed and leaves chemical treatment topics to D02 and C11.
- Rodents and insects: use sealed metal or glass.
- Specialist review needed before reliance: plant breeder or seed technologist (species-specific MC, test temperatures, intervals); population geneticist (isolation distances; selfing vs outcrossing ratio); food-safety reviewer (mould).

## 18. Cross-reference and next chapters (proposed, not an approved plan)
Planned D06 topics, not yet written: isolation distances and crop-by-crop pollination table (verified source needed); hand pollination and seed purity; selection and landrace maintenance; grafting and cuttings for perennial fruit; soil fertility and crop rotation arithmetic with C10; composting numbers; livestock breeding and inbreeding control; grain storage and pest control at scale; tool-making for threshing and winnowing; seed vault design for a community.

## 19. Sources and verification status
- [S1] FAO, Genebank Standards (document aj680e), search excerpt read 2026-12-04: standards concern orthodox seed; drying and storage conditions summarised. Full document not read this run.
- [S2] CASRAI seed storage and genebank pages, search excerpts 2026-12-04: FAO standards (2014) −18 °C ± 3 °C, MC 3–7% fresh weight, drying at 15–20 °C and 10–15% RH; secondary source, UNVERIFIED against primary FAO text.
- [S3] Harrington's thumb rules, SavePlants.org and Bayer Crop Science (South Africa) excerpts, 2026-12-04; 1% MC and 5.6 °C (10 °F) halving; secondary sources.
- [S4] Marshall and Brown 1975, "Optimum sampling strategies in genetic conservation" (search excerpt: 59 gametes for 95% certainty at q = 0.05); and Kallow et al. 2021, PMC8431884 (30 outcrossers, 59 selfers).
- [S5] Rosenberger et al. 2024 (UChicago repository excerpt: 50 individuals conserve at least 95% of common alleles for crops, citing Marshall and Brown).
- [S6] ISTA oven-drying rules: not consulted; stated values are UNVERIFIED.
- Arithmetic re-run by script and hand-checked on examples 1, 2, 4, 5 and 6. No second-person re-run.
- Unverified: all species-specific values, thresholds noted above, desiccant capacities, drying temperature limits, overheat effect on oil seed, insect treatments, inbreeding formulae, isolation distances. No physical test performed. Figure D06-F01 not rendered or viewed.
