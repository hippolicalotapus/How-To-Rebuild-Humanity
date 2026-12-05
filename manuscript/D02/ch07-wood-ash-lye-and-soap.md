# D02 Chapter 7: Wood ash, lye and soap (with causticizing and lime)

Volume D02. Status: DRAFT, folded into the manuscript from `development/D02/D02-ch1-20261204T060000Z-alkali-lime-and-soap-stoichiometry.md` (original kept unedited) by task T4 on 2026-12-05. Nothing was removed from the draft's text. The notes below were added; the draft's own verification labels (SOURCE-READ, SCRIPT-CHECKED, UNVERIFIED, ASSUMED) are unchanged.

**Safety page, read first.** The draft's own risk statement, repeated here:

Strong lye and quicklime cause severe chemical burns, eye damage and blindness. Precautions: wear eye cover, cover skin, add lye to water or fat (not water to dry caustic) slowly; keep children and animals out; keep running water or a large vessel of clean water within reach. First aid commonly taught: remove contaminated clothing and flush skin or eyes with clean water for at least 15 minutes, then seek care. That duration was not verified from an authoritative page in this run. Do not generate steam or sprays; do not mix lye with acids. Needs specialist review: chemist or toxicologist (hazards, concentrations), a soap maker or lab for SV and strength testing, an occupational health reviewer. No sodium-hydroxide manufacture is given.

**Cross-references by volume and chapter.** A01 ch 3 and A03 ch 5 (hand-washing, hygiene); A04 (Vol 4) and D01 ch 6 (fire, kilns, fuel); D02 ch 2 (safety at the site); D02 ch 4 (lime burning); C11 ch 3 (chemical contamination); C10 ch 5 (ash as a soil input competes with this use); A07 ch 4 (mass and volume by weighing).

**Time ordering.** Work in the order of the sections: ash, causticizing, lye strength, fat arithmetic, batch. Plan a batch day; soap cures over weeks.

**Calculation check.** `review/calc/D02_alkali_soap_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly.

## Original draft header

Additive draft, UTC 2026-12-04. Volume D02 (working title "Chemistry and chemical manufacturing"; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D02_alkali_soap_calc.py, output D02_alkali_soap_calc.out.txt) and key values hand-checked. No kitchen, laboratory or field test of any procedure; nothing here is validated. Reference values were read from web pages on 2026-12-04 (section 19).
Scope: the first reusable chemical a recovering community needs, a strong alkali, and its best-known use, soap (hygiene is a disease-control tool, A01/A03). No explosive, toxin, drug or weapon chemistry is given or intended.
Cross-references: A01 (water, sanitation, hand washing); A03 Ch1 (infection control context); A04 Ch2 and development/METALLURGY-004-CHARCOAL.md (fire, kilns, fuel); development/CERAMICS-001.md (glazed vs unglazed vessels); A07 Ch1A (mass and volume by weighing, water cube); C11 Ch1 (chemical contamination triage); C10 Ch1 (potassium and ash as soil inputs competes with this use).

## 1. Purpose
Give a reader who has wood ash, limestone or shell, and animal or plant fat a worked, arithmetic-checked route to (a) estimate how much alkali their ash can supply, (b) make it caustic with lime, (c) judge lye strength with only a jar and a scale, and (d) calculate how much lye a given fat needs so the soap is neither lye-heavy nor greasy.

## 2. Principles
1. Wood ash leached with water gives mainly potassium carbonate, K2CO3 (a weak-to-moderate alkali). Caustic potash, KOH, is made from it by adding slaked lime: K2CO3 + Ca(OH)2 → 2 KOH + CaCO3 (insoluble chalk settles out). Standard inorganic chemistry; the conversion efficiency in a crude batch is UNVERIFIED.
2. Soap is made by saponification: a fat (triglyceride) reacts with KOH or NaOH. KOH gives soft soap; NaOH gives hard soap. Ash lye leads to potassium (soft) soap unless sodium is imported (sea salt does not substitute for it; this chapter gives no sodium route).
3. The saponification value (SV) is mg of KOH needed per g of fat [S1]. Grams of KOH per kg fat equals SV. Different fats differ by about 30%, so a single "recipe" is unsafe; compute per fat.
4. Always make soap slightly fat-rich (superfat, here 5%): lye-heavy soap burns skin and eyes; a little extra fat is harmless.
5. Strong alkali is a chemical burn and eye-blinding hazard (section 17). Treat any lye stronger than a mild ash leachate as dangerous.

## 3. Prerequisites
Fire and charcoal (A04, METALLURGY-004); a balance or the water-cube method (A07 Ch1A); the ability to multiply and divide; clean water.

## 4. Materials
- Hardwood ash, dry, from a clean fire (no painted, treated or plastic waste: contaminated ash is a metals and chemical hazard, see C11). Ash that has been rained on has lost soluble potash [S2: rained-on ash had the lowest liming value, 57% vs 71–89% dry].
- Water (rain or clean, soft if possible).
- Lime: limestone, chalk, marble or shell burned to quicklime (section 8), then slaked.
- Fat: rendered tallow, lard or plant oil.
- Vessels that resist alkali: wood, glazed or well-fired ceramic, enamel, stainless or cast iron. Never aluminium, tin or zinc (galvanised) with strong alkali (they dissolve and release gas), and never lead-glazed ware.

## 5. Condition tiers
- **Standard** (supplies work): buy or use manufactured KOH/NaOH flake, measure by scale, use section 10 arithmetic only.
- **Resource-constrained**: leach ash, causticize with lime, test strength by density (section 9), compute fat quantity (section 10).
- **Emergency**: if no lime or scale: use a weak ash-water wash (not soap) for greasy hands and cloth; strong lye without measurement is not recommended. Boiled ash water of mild strength cleans surfaces; test on a small area; keep away from skin and eyes.
- **Last resort**: if no safe way to measure alkali exists, rely on hot water, friction and sand/ash scouring and on hand washing with plain water for sanitation (A01); do not improvise soap by guess, because a lye-heavy bar is worse than none.

## 6. How much alkali is in ash (formula, worked example, table)
Wood ash is reported as containing "from 1 to 10 percent potash or K2O" [S2]. Convert K2O to K2CO3 with molar masses K2O 94.195 and K2CO3 138.204 g/mol: mass K2CO3 = mass K2O × 1.4672.
**Table A** (ash K2O % → K2CO3 % of ash if all potassium is carbonate): 1 → 1.47; 2 → 2.93; 5 → 7.34; 8 → 11.74; 10 → 14.67.
**Worked example 1.** 10 kg dry hardwood ash, 5% K2O, 80% of the K2CO3 recovered by leaching (the 80% is an ASSUMPTION, not measured): K2O = 0.50 kg; K2CO3 = 0.50 × 1.4672 × 0.80 = 0.587 kg. Hand check: 0.5 × 1.4672 = 0.734; × 0.8 = 0.587 ✓.
Unit warning: ash analyses are often given as K2O or as K; do not mix them.

## 7. Causticizing with lime (formula, worked example)
K2CO3 + Ca(OH)2 → 2 KOH + CaCO3. Mass ratios from molar masses: KOH per kg K2CO3 = 0.8119; Ca(OH)2 per kg K2CO3 = 0.5361; quicklime CaO per kg K2CO3 = 0.4058; Ca(OH)2 per kg CaO = 1.3213.
**Worked example 2** (continuing): 0.587 kg K2CO3 → KOH = 0.587 × 0.8119 = 0.477 kg; Ca(OH)2 needed (stoichiometric) = 0.587 × 0.5361 = 0.315 kg, i.e. CaO 0.238 kg. Use a small excess of lime (about 10%, UNVERIFIED rule of thumb) because lime is not pure; the excess lime stays as sediment.
Procedure sketch: leach ash in a vessel with a drain (a barrel with straw or gravel filter and a spout), pour water through slowly, collect the leachate; dilute the leachate to a volume you can measure; heat gently; stir in slaked lime in small portions; let stand covered until the chalky precipitate settles; pour or siphon off clear lye. Whether conversion is complete cannot be confirmed without a test (a sample that still fizzes when a few drops of vinegar are added still contains carbonate; this fizz test is a common field indication, UNVERIFIED in this volume).

## 8. Making quicklime (stoichiometry only)
CaCO3 → CaO + CO2 when strongly heated in a kiln. Mass yield per kg limestone: CaO 0.5603 kg; CO2 0.4397 kg (so 1 kg limestone loses 44% of its mass). Slaking: CaO + H2O → Ca(OH)2, 1 kg CaO gives 1.3213 kg Ca(OH)2, and gives off a lot of heat and spits. Kiln temperature and fuel need are NOT given here (to be written in a later D02 chapter on lime burning; see A04 kiln and fuel data). Quicklime and slaked lime burn skin and eyes.

## 9. Judging lye strength with a jar and a scale
Weigh 1.000 L of clear, cooled, clarified lye. Density in g/mL = mass kg / 1 L. For KOH solutions at 20 °C, interpolated from a published density table [S3] (ESTIMATES; the source page lists 0.01 g/mL steps):
**Table C**
| KOH % by mass | density g/mL | g KOH per L | litres per kg lard (SV 198, 5% superfat) |
|---|---|---|---|
| 5 | 1.044 | 52.2 | 3.603 |
| 10 | 1.090 | 109.0 | 1.726 |
| 15 | 1.138 | 170.7 | 1.102 |
| 20 | 1.186 | 237.2 | 0.793 |
| 25 | 1.236 | 309.0 | 0.609 |
| 30 | 1.288 | 386.4 | 0.487 |
Formula: g KOH per L = density (g/mL) × 1000 × (% / 100). Between table rows interpolate linearly.
**Worked example 3.** A litre of lye weighs 1.160 kg: between 15% (1.138) and 20% (1.186): % = 15 + (1.160 − 1.138)/(1.186 − 1.138) × 5 = 17.3%; g KOH/L = 1160 × 0.173 = 200.6; litres per kg lard = 188.1/200.6 = 0.938 L.
**Limits:** this table is for pure KOH in water. Lye made from ash and lime still contains dissolved carbonate and other salts, so density over-reads KOH content; treat the result as an upper bound and lean toward less lye per kg fat only after a small batch test shows the soap is not greasy. Salt-rich or carbonate-rich leachate density does not follow Table C (no carbonate table is entered here: UNVERIFIED). Temperature: weigh at about 20 °C.

## 10. Fat-to-alkali arithmetic (formula, tables, worked example)
KOH needed (g) = fat mass (kg) × SV × (1 − superfat). NaOH equivalent = KOH × 0.7129 (39.997/56.105). SV theory check: for pure triolein (MW 885.45), SV = 3 × 1000 × 56.105/885.45 = 190.1 mg/g, consistent with the olive-oil range below [S1].
SV ranges from [S1] (mg KOH/g): lard 192–203; olive 184–196; coconut 248–265; palm 190–209. Tallow was not in the source fetched (UNVERIFIED; do not assume tallow equals lard).
**Table B** (grams of alkali per kg fat at 5% superfat; low–high SV): 
| Fat | KOH g/kg | NaOH g/kg |
|---|---|---|
| Lard | 182.4–192.8 | 130.0–137.5 |
| Olive | 174.8–186.2 | 124.6–132.7 |
| Coconut | 235.6–251.8 | 168.0–179.5 |
| Palm | 180.5–198.5 | 128.7–141.5 |
To be safe against lye-heavy soap, use the LOW end of the SV range when the fat's true SV is unknown.
**Worked example 4.** Lard, SV 198 (mid of 192–203), 5% superfat: KOH = 198 × 0.95 = 188.1 g per kg. The 0.477 kg KOH from example 2 soaps 0.477/0.1881 = 2.53 kg of lard. Hand check: 0.1881 × 2.53 = 0.476 ✓.
Mixed fats: compute each fat's KOH separately and add.

## 11. Making soap (outline of method, resource-constrained)
Measure fat, warm it until liquid; measure the lye volume from Table C; add lye to fat slowly while stirring continuously with a wooden paddle; heat gently and keep stirring until the mass thickens and a drop on a cool plate sets without a greasy ring; rest covered; cut after cure. Potash soap stays soft and paste-like. Timings and temperatures are NOT given because none were verified in this run. A small test bar must be made before a full batch (section 13).

## 12. Tools and how to make them
- Balance: A07 Ch1A (double weighing, water-cube standard).
- Litre jar for density: mark with 1 kg of water at about 4–20 °C (1 L ≈ 1 kg).
- Leach barrel: wooden barrel or bucket with a hole near the bottom, a spout of wood or glazed pipe, a layer of straw then gravel; no metal other than iron/steel/enamel/stainless.
- Paddle: hardwood, no varnish. Mould: wood lined with cloth or greased.
- Eye protection: no manufactured goggles? Use a clear face shield made from a clean glass or mica pane in a wooden frame, plus a cloth wrap. UNTESTED improvisation; it does not replace avoiding splashes.

## 13. Inspection and tests
- Lye clarity: clear to pale yellow, no chalky cloud.
- Fizz test (section 7). 
- Soap: a lye-heavy bar feels soapy-sharp, stings on a damp fingertip tip touched very briefly then rinsed at once. This "zap" check is widely used by soap makers but is unverified here and carries a burn risk; prefer making the bar slightly fat-rich by calculation and allowing weeks of cure. Never test on eyes, mouth or cut skin.
- Record every batch: date, fat, SV used, lye density, volume used (paper batch sheet, section 14).

## 14. Writable batch sheet (print and copy)
Date ____ Fat ______ kg ___ SV used ___ Superfat ___% KOH needed = ___ × ___ × ___ = ___ g | Lye density ___ g/mL → ___ % → ___ g KOH/L | Lye volume = ___ g ÷ ___ g/L = ___ L | Appearance after 1 day ______ | After 4 weeks ______ | Result ☐ ok ☐ greasy ☐ harsh.

## 15. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Greasy, separating | too little lye, weak lye, or SV overestimate removed alkali | re-heat and stir in a little more measured lye |
| Harsh, stings | too much lye or overestimated strength | re-melt with extra fat (about 5% of fat mass at a time) |
| Lye no stronger than expected, weak foam | incomplete causticizing, rained-on ash | add lime, re-test fizz, use fresher ash |
| Won't thicken | wrong ratio, too much water | boil off water gently, stir |
| Cloudy lye | chalk | settle longer, siphon |
These causes are standard soap-making reasoning, not tested here.

## 16. Maintenance, resource use, environment
Resource use: one soapmaking batch of 2.5 kg lard (example 4) uses about 10 kg of ash (5% K2O assumption) and about 0.24 kg CaO. Ash competes with the soil potassium budget (C10): record both. Fuel for leaching and boiling: see A04/METALLURGY-004. Lime burning consumes substantial wood (section 8, to be quantified). Environment: spent lime/ash sludge is alkaline; do not discharge to wells or streams used for drinking; bury or spread thinly on non-food land; keep cold-wet ash away from wells. Maintenance: wooden leach tubs dry and crack; store lime dry (quicklime reacts with air moisture and CO2).

## 17. Risks and specialist review
Strong lye and quicklime cause severe chemical burns, eye damage and blindness. Precautions: wear eye cover, cover skin, add lye to water or fat (not water to dry caustic) slowly; keep children and animals out; keep running water or a large vessel of clean water within reach. First aid commonly taught: remove contaminated clothing and flush skin or eyes with clean water for at least 15 minutes, then seek care. That duration was not verified from an authoritative page in this run. Do not generate steam or sprays; do not mix lye with acids. Needs specialist review: chemist or toxicologist (hazards, concentrations), a soap maker or lab for SV and strength testing, an occupational health reviewer. No sodium-hydroxide manufacture is given.

## Earlier draft's notes, kept for reference (the plan in PLAN.md governs)
Planned D02 topics, not yet written: lime burning (kiln temperature, fuel); salt from sea and brine; pH indicators from plants; titration with household materials to measure alkali; charcoal and wood distillation products (tar, wood vinegar) with safe handling; glass and glaze chemistry cross-linked to CERAMICS; fermentation, vinegar and ethanol with safe handling; dyes and mordants; acids safety-first overview; waste neutralisation. A scope reconciliation of Collection D is pending with the owner.

## 19. Sources and verification status
- [S1] Wikipedia, "Saponification value", fetched 2026-12-04 (SV ranges and definition; equations did not render, standard forms used; secondary source, UNVERIFIED against primary standards).
- [S2] Alabama Cooperative Extension System, "Wood Ashes For Lime And Potash", fetched 2026-12-04 (K2O 1–10%; liming values 57–89%).
- [S3] Steffen's Chemistry Pages, density of potassium hydroxide, fetched 2026-12-04; values here interpolated by the fetch tool at 5% steps, so ESTIMATES; must be replaced by a primary table (CRC Handbook) before any use.
- Molar masses: standard atomic weights as coded in the script (K 39.098, Na 22.990, O 15.999, H 1.008, C 12.011, Ca 40.078), entered from memory, not checked against IUPAC in this run.
- Arithmetic re-run by script and hand-checked on examples 1, 2, 3 and 4. No second-person re-run.
- Unverified: ash leaching efficiency 80%, lime excess 10%, fizz test, first-aid duration, tallow SV, behaviour of ash-lye density, all procedure steps in sections 7 and 11, improvised eye shield. No physical test performed.

## Section finder (quick reference)
| Section | Topic |
|---|---|
| 1 | Purpose |
| 2 | Principles |
| 3 | Prerequisites |
| 4 | Materials |
| 5 | Condition tiers |
| 6 | How much alkali is in ash (formula, worked example, table) |
| 7 | Causticizing with lime (formula, worked example) |
| 8 | Making quicklime (stoichiometry only) |
| 9 | Judging lye strength with a jar and a scale |
| 10 | Fat-to-alkali arithmetic (formula, tables, worked example) |
| 11 | Making soap (outline of method, resource-constrained) |
| 12 | Tools and how to make them |
| 13 | Inspection and tests |
| 14 | Writable batch sheet (print and copy) |
| 15 | Failure modes and troubleshooting |
| 16 | Maintenance, resource use, environment |
| 17 | Risks and specialist review |
| 19 | Sources and verification status |

## Figure list for this chapter
1. Lye density lookup (exists: figures/D02-F01-lye-density-lookup.svg)
2. Leach tub for ash lye (to draw)
3. Batch sheet (section 14, to draw)

## T4 verification note
Folded, not rewritten: the arithmetic and sources are those of the original draft. `review/calc/D02_alkali_soap_calc.py` was re-run by T4 on 2026-12-05 and its output matched the saved `.out.txt` exactly. No new web lookups were made for this chapter. No specialist has reviewed it. Items the draft marks UNVERIFIED or ASSUMED stay so.
