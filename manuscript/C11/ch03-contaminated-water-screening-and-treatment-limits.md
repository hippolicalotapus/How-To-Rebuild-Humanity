# C11 Chapter 3: Contaminated water: screening, treatment limits and what not to drink

Volume C11 Industrial Contamination. Status: DRAFT, folded from `development/C11/C11-ch1-20261204T050000Z-contaminated-water-screening-boil-down-blending-and-still.md` (original kept unedited) by task T4, 2026-12-05. Arithmetic was checked by script and by hand in the original (`review/calc/C11_contamination_calc.py`); T4 re-ran the script on 2026-12-05 and its output matched the saved output file exactly. No laboratory test, specialist review or field trial.

**Safety page, read first.** (1) Boiling and bleach kill germs; they do not remove chemicals, and boiling can concentrate some. (2) A fuel or solvent smell, an oily film, foam, dead fish or plants, or a known spill or fire upstream means do not drink, cook with, wash food in or bathe a baby in that water. (3) Never dilute or distil water of unknown chemistry to make it acceptable. (4) Babies and small children are the limiting case. (5) Nothing in this chapter makes contaminated water safe; it tells you what can be ruled out, what cannot, and how to cut the risk when no laboratory exists.

**Cross-references.** Germs, settling, boiling and bleach: A01 ch 2 and ch 3. Rehydration and fluid need: A03 ch 4. Pots, fuel and fire: A04 (central-alberta-library v04) and D01 ch 6. First action at a release and leave-or-stay rules: C11 ch 2. Air and fumes: C11 ch 4. Soil and food: C11 ch 5. Floodwater: C09 ch 5. Rain catchment, deep wells and filters as clean supplies: C11 ch 9. Same shelter-then-exit logic: C01 ch 1, C05. Alternative sources: B05 and B11.

**Time ordering.** First hour: section 6 (triage chart) and section 5 tiers. First day: find an alternative source (C11 ch 9). First week: measure, blend or distil only for the cases the chart allows. Long term: C11 ch 10.

## 1. Purpose and when to use this chapter
After infrastructure loss, treatment plants stop and industrial sites leak, burn or corrode. Boiling and bleach, which fix germs, do not fix chemicals. This chapter lets a reader (a) triage a water source by what is known about it, (b) understand why boiling can make chemical contamination worse, (c) calculate dilution with a cleaner source for slow-acting (chronic) contaminants, (d) build and budget a simple pot still for the contaminants a still can remove, and (e) recognise the cases where the only correct action is "do not drink it".

## 2. Principles
1. **Germs and chemicals are different problems.** Boiling, chlorine and filters for germs (A01) do not remove chemicals. CDC states "Boiling will not remove chemicals from water" [S2]. EPA says for nitrate: boiling does not reduce it and "will make the level of nitrate worse" because water evaporates and nitrate does not [S3].
2. **Common drinking-water chemicals** listed by CDC: arsenic (natural or industrial), copper, lead (mostly pipes and fittings), nitrate (fertilizer, septic, feedlots, industrial or food-processing waste), PFAS, radon [S2]. Industrial sites add solvents, fuels, acids, metals and unknowns.
3. **Chronic vs acute.** Guideline values (section 4) are set for lifetime or long-term intake. They are not a safe level for a one-off heavy release, and do not apply to unknown mixtures. Acute poisons (a strong fuel or solvent smell, oily film, dead fish or vegetation, burning taste, chemical-plant spill nearby) mean: do not drink, cook with, or wash food in the water.
4. **Smell and taste are not tests.** Many harmful chemicals (nitrate, arsenic, lead, many PFAS) have no smell or taste. A clean smell proves nothing; a chemical smell proves a problem.
5. **Babies are the limiting case.** A 5 kg infant drinks about 0.75 L/day, so the same concentration gives about 5 times the dose per kg of an adult (Table 3). Nitrate is the classic infant hazard; Health Canada's nitrate guideline is built around infants [S1b — see section 20, UNVERIFIED detail].
6. **Dilution works only for slow-acting substances with a known concentration and a clean source in hand.** Never dilute an unknown or acute contaminant to "make it OK".
7. **Distillation removes non-volatile things (salts, nitrate, most metals) but not solvents and fuels.** A state public-health page says distillation is effective against heavy metals, dissolved solids and nitrate and "is not effective at removing most volatile organic compounds" [S4].
8. **Prevention beats treatment.** Source choice, storage and keeping stock out of the contaminated zone cost less than any improvised treatment.

## 3. Prerequisites
A01 water chapter (collection, settling, boiling for germs); A04 fire and heat basics; ability to multiply, divide and read a table; a marked container (litre marks, A07 Ch1A for volume by weighing if no measure exists).

## 4. Materials and reference values
| Substance | Health Canada MAC (mg/L) | Notes |
|---|---|---|
| Nitrate | 45 as nitrate (= 10 as nitrate-nitrogen) | Do not mix the two units; 45 mg/L as NO3 ≈ 10 mg/L as N |
| Nitrite | 3 as nitrite (1 as nitrite-N) | |
| Lead | 0.005 | = 5 µg/L |
| Arsenic | 0.010 | = 10 µg/L; table also lists ALARA |
| Benzene | 0.005 | |
| Uranium | 0.02 | |
Source: Health Canada, Guidelines for Canadian Drinking Water Quality, Summary Tables, December 2025 table, page modified 2026-01-21 [S1]. MAC = maximum acceptable concentration. Alberta or other authorities may differ; check the current table if it is obtainable (print it into the local library before it is needed).
Materials for sections 9–10: two clean marked pots or a covered pot and a collecting vessel, a lid that slopes to a drip point, a heat-proof tube or the pot-lid-and-bowl arrangement, clean cloth, fuel, a thermometer or the "gentle rolling boil" visual. Pots and tubing must be food-safe metal or glazed ceramic; no lead-glazed ware, no galvanised or painted metal, no car radiator parts (lead solder, coolant residue).

## 5. Condition tiers
- **Standard** (transport and labs partly working): send samples to a laboratory; use a certified treatment unit; use bottled or tanker water for infants.
- **Resource-constrained** (no lab): use the triage chart (section 6), choose the source least likely to be contaminated (upstream, deep, sealed, rainwater from a clean roof), use blending or the still for chronic non-volatile contaminants only.
- **Emergency** (no alternative and thirst is the threat): prefer untreated water of unknown chemistry from the best available source over no water for a short time (days), because dehydration kills sooner than most chronic contaminants. Exclude any water with fuel, solvent, chemical smell, film or known acute release; exclude infants if the source is suspected nitrate-rich; limit to the shortest period and seek a better source daily. This is a proportionality judgement, not a validation: it is not safe, only the lesser risk.
- **Last resort**: if the only water is obviously chemical (film, strong smell), stop drinking it; collect rain, dew or condensation, or move people. State the stop condition in advance: any vomiting, confusion, blue-grey skin colour (infants), or breathing difficulty after drinking means stop that source at once and get specialist help if any exists.

## 6. Triage chart (print and paste at the water point)
1. Fuel, solvent or chemical smell, film or rainbow sheen, dead fish or plants, foam, or known spill/fire upwind or upstream? → **STOP. Do not drink, cook, wash food or bathe a baby.** Use another source.
2. Source is a shallow well near farms, feedlots, septic fields or a plant? → treat as possibly nitrate-rich; **no infants** on it; consider blending or a still (sections 8–10) if nitrate is the main worry.
3. Water ran through old pipes, brass fittings, lead solder, or sat in them? → flush the first litres from the tap, use cold water only for drinking and cooking (hot dissolves more); old-building and lead concerns apply. [Flush and cold-water advice is a common public-health recommendation; the volume to flush is UNVERIFIED here.]
4. Known only germ risk (flood, sewage)? → use A01 treatment.
5. None of the above and no knowledge of the area: assume unknown; use the least risky source and see section 5 tiers.

## 7. Tools and how to make them
- **Litre measure**: a container marked by pouring in 1 kg of water at a time (1 L ≈ 1 kg near 4–20 °C) on a balance (A07 Ch1A) or by volume of a known jar.
- **Pot still**: see section 10. Nothing in it requires a manufactured part beyond a pot, a lid or bowl and a tube or cloth wick; substitutes in the table in section 10.
- **Clean-water storage**: sealed food-safe containers; label contents and date.

## 8. Boil-down: why boiling can make chemicals worse
For a non-volatile dissolved substance and no loss of solute, the concentration after boiling is C₁ = C₀ × V₀ / V₁, where V₀ is the starting volume and V₁ the remaining volume. If a fraction f of the water boils away, V₁/V₀ = 1 − f, so C₁ = C₀ / (1 − f).
**Table 1** (concentration factor): f = 0.05 → ×1.053; 0.10 → ×1.111; 0.20 → ×1.250; 0.30 → ×1.429; 0.50 → ×2.000.
**Worked example 1.** Well water at 40 mg/L nitrate (as nitrate) is boiled for germs and 20% evaporates. C₁ = 40 / 0.80 = 50 mg/L, above the 45 mg/L guideline [S1]. Hand check: 0.8 × 50 = 40 ✓.
**Table 1b** (boil-away fraction at which a starting value reaches 45): start 30 → 33.3%; 35 → 22.2%; 40 → 11.1%; 44 → 2.2%. Rule: when nitrate is suspected, boil only as long as necessary, keep the lid on, top up from the same source, and never boil down to save volume.
Limitation: the formula assumes the substance does not boil off. Volatile substances leave with steam, which is a breathing hazard (do not boil water that smells of solvent or fuel indoors).

## 9. Blending with a cleaner source (chronic, non-volatile, known levels only)
Mix volumes V_b of bad water at C_b with V_c of clean water at C_c: C_mix = (C_b V_b + C_c V_c) / (V_b + V_c). The clean-water fraction x = V_c/(V_b+V_c) needed to reach target T is x = (C_b − T)/(C_b − C_c).
**Table 2** (nitrate, clean water 5 mg/L, target 45): bad 60 → x = 0.273 (3.75 L clean per 10 L bad); bad 90 → 0.529 (11.25 L); bad 135 → 0.692 (22.5 L).
**Worked example 2.** Bad 90 mg/L, clean 5: x = (90 − 45)/(90 − 5) = 45/85 = 0.529. Check: 0.471 × 90 + 0.529 × 5 = 42.4 + 2.6 = 45.0 ✓ (script).
Rules: you need a measured concentration (a laboratory, a test kit, or a prior record); if you do not know the concentration, do not blend. Blend to well under the target when the water is for infants; for infants use another source. Blending does nothing for unknowns, acute poisons, or contaminants without a safe threshold (lead has no known safe level in practice; Health Canada's 5 µg/L is a limit, not a safe level).

## 10. Pot still (removes salts, nitrate, most metals; not volatile organics)
**Principle**: boil in one vessel, condense the steam in a cooler path, collect distillate. Non-volatile solutes stay in the residue.
**Build (substitution paths)**: Option A pot-lid-bowl: a pot of contaminated water; a floating clean bowl (or a bowl on a stand of stones above the water line) inside the pot; an inverted, sloped lid whose low point is over the bowl; cool the lid top with wet cloth or ice/cold water, renewed. Option B coiled tube: a metal or glazed-clay tube from a sealed lid to the collector, run through a cold-water trough. Substitutes: food-grade metal bowl for glazed ceramic; stone ring for a trivet; clay-lute (A04/CERAMICS) around the lid seam; wet cloth wrap if no trough. Avoid lead solder, galvanised steel and zinc coatings, plastic that softens, and any vessel that held fuel or solvent.
**Energy (formula)**: Q per litre = c·ΔT + L, with c = 4186 J/(kg·K), L = 2257 kJ/kg (latent heat of vaporization at 100 °C, standard physical constant), ΔT = 100 − T₀.
**Table 3** (MJ per litre of distillate): start 0 °C → 2.676; 10 °C → 2.634; 20 °C → 2.592.
**Worked example 3.** 10 L from 10 °C: Q = 10 × (4186 × 90 + 2 257 000) = 26.3 MJ (7.3 kWh). At an ASSUMED still efficiency (heat into water ÷ fuel heat) of 10/20/30% and ASSUMED air-dry wood 15 MJ/kg, wood needed is 17.6 / 8.8 / 5.9 kg. Real efficiency of an open pot still is UNMEASURED; weigh fuel and measure yield in a trial.
**Operating plan**: charge 20 L, collect 16 L (80%), stop; residue 4 L is ×5 concentrated and must be discarded away from wells, gardens and animals, not used. Never run dry. Do not distil if a fuel or solvent smell is present: volatile compounds carry over and the vapours are a fire and inhalation risk; the state page [S4] says to remove volatile organics before distillation and advises retesting; I did not find a source for a "discard the first part" rule and no number is given as verified (a 5% first-fraction discard, 0.8 L of 16 L, is only a precaution, UNVERIFIED).
**Fire safety**: ventilate, keep steam outlets clear, never seal a boiling vessel without a vent path, keep children away, burns are the commonest harm.

## 11. Measurements and dose arithmetic
Intake per kg per day = C × V / body weight. **Table 4** at 45 mg/L nitrate: adult 2 L, 70 kg → 1.29 mg/kg/day; child 1 L, 10 kg → 4.50; infant 0.75 L, 5 kg → 6.75. At 5 µg/L lead: adult 0.143 µg/kg/day; child 0.500; infant 0.750 (script). Body weights and volumes are planning assumptions of this book and are NOT taken from a specific guideline page. Use to compare groups, not to declare a dose safe.

## 12. Inspection and tests
Visual: colour, film, foam, floating oil, dead life upstream. Odour: sniff only from a short distance and briefly, outdoors; do not inhale deeply from unknown water. Laboratory test is the only way to confirm nitrate, metals, PFAS, most organics. Test strips for nitrate exist but are UNVERIFIED here for accuracy.

## 13. Failure modes
Drank water that was only "boiled" (chemicals unchanged or concentrated); blended with an unmeasured source; still used with a solvent source; leaded or galvanised vessel; residue dumped near the source; infant fed from the nitrate-rich source.

## 14. Troubleshooting
No distillate: lid not cooled, steam leaking at the seam, fire too low. Distillate tastes of smoke or metal: lid or bowl contaminated, soot splash; clean and discard the first portion. Distillate cloudy: boil-over into the bowl; reduce fire, add a splash guard.

## 15. Maintenance
Scrub scale from the pot each batch; keep a log (date, source, volume in/out, fuel, who drank); label bottles; store distillate sealed; flush stored water lines before use.

## 16. Resource use
Section 10: roughly 6–18 kg of wood per 10 L distilled under the assumptions above. This is expensive; reserve distillation for infants and the vulnerable, or for cases where no clean source can be reached. Blending needs no fuel but needs clean water in the first place.

## 17. Environmental limits
Cold lids cool faster (higher yield); wind cools the pot (lower efficiency). Freezing damages sealed ceramics. High altitude lowers the boiling temperature (B09) but distillation still works; energy per litre changes slightly (not computed).

## 18. Risks and specialist review needed
Acute chemical poisoning; fire; burns; fume exposure; false confidence. Needs specialist review: all guideline values and their application to this book's conditions (toxicologist or provincial drinking-water authority), the pot-still design, infant and pregnancy advice, any decision to drink water of unknown chemistry. Do not present these methods as proven by this draft.

## 19. Quick-reference table
| Situation | Do | Do not |
|---|---|---|
| Fuel, solvent or chemical smell, film, foam, dead life, known spill | Stop. Use another source, collect rain or dew | Drink, cook, wash food, bathe a baby |
| Shallow well near farms, feedlots, septic fields or a plant | Treat as nitrate-rich; no infants; blend only with a measured value | Boil it down; give it to infants |
| Old pipes, lead solder, brass | Flush first litres, drink and cook from cold water only | Use hot tap water for drinking or formula |
| Only germs feared (flood, sewage) | A01 ch 3 treatment | Assume that treatment also removes chemicals |
| Chronic non-volatile contaminant, known level, clean source on hand | Blend by the formula in section 9 | Blend unknowns |
| Non-volatile contaminant, no clean source, fuel available | Pot still, section 10 | Distil if there is any solvent or fuel smell |
| Thirst is the threat, no alternative | Emergency tier, days only, daily search for better source | Include infants if nitrate is suspected |

## 20. Figure list
1. Triage chart as a stand-alone page for the water point (section 6).
2. Concentration factor against fraction boiled away (Table 1) as a line graph.
3. Blending nomogram: clean fraction needed against contaminant level (Table 2).
4. Pot-lid-bowl still section and coiled-tube still section, with the low point of the lid marked.
5. Litre-marked container made by weighing.

## 21. Sources and verification status
[S1] Health Canada, Guidelines for Canadian Drinking Water Quality, Summary Tables (December 2025; page modified 2026-01-21), canada.ca; read 2026-12-04. Values in section 4 copied from the table. [S1b] The statement that the nitrate guideline is built around infants is from background knowledge and was not checked on the technical document: UNVERIFIED.
[S2] CDC, "Chemicals That Can Contaminate Tap Water", cdc.gov/healthywater/drinking/contamination/chemicals.html; read 2026-12-04.
[S3] US EPA, "Will boiling my water help?", epa.gov/mn/will-boiling-my-water-help; read 2026-12-04 (nitrate only).
[S4] Connecticut Department of Public Health, Distillation Treatment Systems for Private Drinking Water Systems (portal.ct.gov); read 2026-12-04.
Physical constants: c of water 4186 J/(kg·K), latent heat 2257 kJ/kg, standard values from general physics, not re-fetched.
Verification levels: arithmetic SCRIPT-CHECKED + hand-checked (T1 example, T2 example, T3 energy); guideline values SOURCE-READ (web, secondary to the primary technical documents); everything else DRAFT/UNVERIFIED. Print-first: no QR codes; all values are printed in this chapter; the triage chart (section 6) is intended as a stand-alone page.

T4 additions 2026-12-05: calc script re-run, output identical to the saved file (review/calc/C11_contamination_calc.out.txt). Nothing new was looked up and no source was added to `registers/SOURCE-CACHE.md`. The sources above were read on 2026-12-04 by the earlier task and are carried with their caveats. The proposed chapter plan that ended the original draft is superseded by `manuscript/C11/PLAN.md`. [UNVERIFIED] items: flush volume for tap lines; accuracy of nitrate test strips; first-fraction discard of 5%; real still efficiency; infant dose assumptions (body weights and volumes are this book's planning values); nitrate guideline being built around infants.
