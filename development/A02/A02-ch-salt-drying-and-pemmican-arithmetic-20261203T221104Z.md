# A02 — Keeping meat and fish without a freezer: salt, drying and pemmican arithmetic

Status: DRAFT, calc-checked (review/calc/a02_preservation_checks.py, output saved beside it as a02_preservation_checks.out.txt, 32 checks pass). Safety limits partly Source-supported (water-activity limits read in excerpts of FDA, Virginia Tech and K-State pages, 2026-12-03). Not field-tested. **Not specialist-reviewed** (food-safety inspector or food scientist). Written 2026-12-03. Supplements Vol02 Ch3 §3.4 (drying), §3.5 (smoking) and §3.6 (curing) with numbers; it does not replace them. Food preservation is item 5 on the DECISION-002 review list: treat every figure as a planning aid until a reviewer has signed it.

## 1. Purpose
To let a household decide, with a scale and a notebook, (a) how much salt a given weight of meat or fish needs, and why a "3 % salt" cure is a cold-keeping aid and not a preservative, (b) how dry a strip must be, as a number to weigh to, (c) how long salt takes to reach the middle of a piece, and so how thin to cut, (d) how strong a brine to make and what it freezes at, (e) how much pemmican a person needs per day and how much raw meat and fat that is, (f) how much fuel drying by heat costs, and (g) how much salt to put by. Every figure is traceable to a formula and a script; every constant that is not source-checked is labelled ASSUMED, and the sensitive ones are shown across a range.

## 2. Principles
1. **Microbes need free water, not just water.** Water activity (a_w) is the share of water available to them: pure water is 1.00. Sources read this run: *Clostridium botulinum* types A and B do not grow below about 0.94 (Virginia Tech FST-485); FDA technical guide 39 puts the botulinum minimum at about 0.93 and "as high as 0.96" depending on the product, and treats a finished product at 0.85 or below as water-activity controlled; *Staphylococcus aureus* grows to about 0.86 in air (K-State MF3674). **Planning rule used here: 0.94 stops botulinum on paper; 0.85 is the shelf-stable target; between 0.85 and 0.94 the food must also be kept cold.**
2. **Salt works through the water phase.** What matters is salt as a share of salt plus water in the tissue (brine-phase salt, S). Adding 3 % salt by weight to meat that is 72 % water gives S = 4.0 % and a_w about 0.976 (§8.2): nothing that spoilage organisms care about. A cure at that dose is a flavour-and-keeping aid that works only in the cold. Salt becomes a preservative only at S near 10 % (a_w 0.935) or more, and shelf-stable at S near 19 % (a_w 0.85), unless drying removes water so the same salt makes a stronger brine (§8.3).
3. **Drying and salt share the work.** Every gram of water removed raises S. Heavy salt without drying is too salty to eat (about 17 % of raw weight, §8.2); heavy drying without salt needs moisture:protein near 0.5 or lower (§8.4). The efficient design is moderate salt plus a drying target to weigh to (§8.3).
4. **Cold is the free control in central Alberta.** Cure at 2–4 °C (Morton Salt: 36–40 °F). Below freezing the salt does not penetrate; much above 5 °C the meat can spoil before the salt arrives (Vol02 Ch3 §3.6.2 says the same).
5. **Diffusion is slow and scales with thickness squared.** Double the thickness, four times the days (§8.5). Thin cutting is the whole of the cheap engineering in this chapter.
6. **Cooking is not a cure for toxins.** Botulinum toxin is destroyed by boiling, but staphylococcal toxin is heat-stable, and spores survive boiling. Cleanliness, cold, salt and dryness must keep the organism from growing in the first place.
7. **No nitrite is assumed.** Modern cures add nitrite to guard against botulinum. After a collapse it may be unobtainable. This chapter therefore designs with salt, drying, cold and, for wet products, short keeping times only. It does not give nitrite doses.

## 3. Prerequisites
- A balance good to 1–5 g for lots up to a few kg and a larger scale or counted-weights method for 10–50 kg (D10 Ch1 mass and density; Vol07).
- A thermometer reading to 1 °C, checked in melting ice. A cold place that holds 0–4 °C through the curing period (§4.4).
- A knife, a flat board and a way to cut uniform slices (§4.2).
- Clean, non-reactive tubs (wood, glazed crock, food-grade plastic, enamel without chips). Not galvanised or bare copper, zinc or aluminium for brine (reasoned; salt brine attacks them).
- Vol02 Ch3 §3.2 (botulism and other food killers) read first.

## 4. Materials, tools and how to make them
**4.1 Salt.** Preferred: plain non-iodised salt (iodine is harmless but can cloud brine). Anti-caking additives are harmless but may cloud. Volume per mass varies: Vol02 Ch3 §3.3.2 gives 1 level tablespoon of fine salt ≈ 18 g. **Weigh a level cup of your own salt once and write it on the lid of the salt box**; coarse salt packs lighter than fine, and a volume measure of salt is accurate only for the salt it was calibrated on. Salt-making and sources are in Vol02 Ch3 §3.3.2.
**4.2 Slicer guides.** Two sticks of the target thickness (3 mm, 6 mm) laid either side of the meat make a gauge for the knife blade to ride on. Partly frozen meat (an hour outdoors in winter) slices thinner and more evenly. Cut with the grain for chewy strips, across for easy eating (Vol02 Ch3 §3.4.2).
**4.3 Drying racks.** Frames of untreated wood (not resinous softwood, which taints) strung with cord, or willow or hardware-cloth screens; strips hung on string without touching. A rack of clean sticks over a low fire needs smoke, not flame: scorched strips are cooked and case-hardened.
**4.4 Cold place.** An unheated shed or north-side box in late autumn to early spring; a root cellar (A02 storage chapter §8.8) in the shoulder seasons. Put a thermometer in it and log a daily minimum and maximum. A mouse- and bear-proof lid or wire box matters as much as the temperature (Vol02 Ch3 §3.5 on bears).
**4.5 Smokehouse.** Build from Vol02 Ch3 §3.5.3. Hot-fire dangers (flare-up, creosote, carbon monoxide if used in a closed space) are in §15.
**4.6 Drying log sheet.** Paper, a pencil: date, weight at start, weight at each check, target weight (§8.4). A scale that you trust once is better than an exact scale you do not use.

## 5. Substitutions and alternatives
- **No scale:** use volume measures calibrated by §4.1, count the strips and use equal-weight batches (a cup of salt to a known tub of strips). Check each batch by hanging a sample on a stick against a counterweight and compare lost weight (equal-arm balance from A07/D10).
- **No salt:** do not cure. Dry thin and fast in cold wind, freeze outdoors, eat fresh, or render fat and make pemmican from fully dried lean. Dry without salt only to the lower moisture:protein targets in §8.4, never to 0.75.
- **No smoke:** smoke contributes flavour and a surface barrier; the a_w arithmetic does not need it. A tight-drying rack in dry wind is enough.
- **No cold place in warm weather:** do not wet-cure meat (Vol02 Ch3 §3.1: "Cold room (summer): eat fresh, dry thin and fully, or ferment vegetables; do not cure meat"). Dry thin strips fully in a smoke/heat chamber or eat fresh.
- **Fatty meat:** fat does not carry water or salt. Trim it for drying (it goes rancid); render it for pemmican and cooking (Vol02 Ch3 §3.1 table: fatty cuts dry-cure cold only, never jerky).

## 6. Four operating conditions
**Standard (cold place, scale, salt, time).** Cut thin, weigh, dose salt by weight to the design in §8.3, hold at 2–4 °C, log the dry-down against a target weight, condition and store dry. Keep wet products (brined or dry-salted pieces not dried) only while the cold place stays at or below 4 °C and use them within the period in §11.
**Resource-constrained (little salt, no scale, limited cold).** Cut to 3 mm or less. Salt lightly (about 2 % of weight). Dry hard in cold wind or over low heat to the lowest-moisture target. Treat the result as short-keeping (weeks) unless the weighed target is met; make up the difference by keeping it frozen outdoors in winter.
**Emergency (cold, dry, windy winter; salt nearly gone).** Freeze outdoors and keep frozen; thin strips freeze-dry in dry cold wind (hang off the ground, protected from scavengers) over days. Heat-treat before eating (§8.9). Use pemmican (§8.10) to make the dried lean last; it keeps by dryness and stays palatable with fat.
**Last resort (summer heat, no cold place).** Eat fresh meat the same day. If you must keep it, thin-slice and dry fully over heat with a salt rub heavy enough to give a gritty crust (about 5 % of weight), then re-heat to 71 °C before eating; accept loss of quality and treat all of it as risky. Do not seal damp meat in jars or under fat (§12).

## 7. Step-by-step: from carcass to stored food
1. **Decide the fate of each cut by water, fat and thickness** (Vol02 Ch3 §3.1 chooser). Lean muscle: dry. Fat: trim and render. Bone and offal: cook and eat fresh, or boil for stock. Bear, wolf, cougar, walrus and pork or wild boar: cook thoroughly (74 °C); never dry, cure or smoke only (Vol02 Ch3 §3.2.2, Trichinella).
2. **Cool the carcass quickly.** Remove heat before cutting for curing. Winter air does it; in warm weather cut at once into slabs and put them in cold water or shade.
3. **Cut to a uniform thickness** with the §4.2 guides. Thin means 3 mm; 6 mm is the maximum for a single day's soak and a day's drying.
4. **Weigh the pieces.** Write the raw weight on the log sheet.
5. **Choose the process** by §8.3: salt then dry (most meat), brine then dry (fish and thin strips), box cure (thick cuts in cold, long keeping, §8.2), or dry only (winter wind, §8.4).
6. **Apply the salt** by weight to the design. For a dry rub, work it into all faces and turn at least every day. For a brine, make it to strength (§8.6), submerge fully with a weight, and keep cold.
7. **Hold the time** (§8.5): thin strips hours; 2.5 cm pieces about a week at 2–4 °C and a further equalising week in the cold.
8. **Rinse (if too salty).** Cured meat is raw meat. Rinse the surface, pat dry.
9. **Dry** to the target weight (§8.4) on racks in wind, over low heat, or in a smoke chamber. Weigh at set times and stop at the target weight, not the clock.
10. **Heat step** for strips: bring to 71 °C throughout (74 °C for poultry and any bird or game in doubt, §8.9).
11. **Condition 5–7 days** in a loosely closed jar or bag, shaking daily; beads of moisture inside mean more drying (Vol02 Ch3 §3.4.2).
12. **Store** dry, cool, dark and ventilated or in sealed dry containers, mouse-proof. Check monthly and discard anything with mould, a slimy or ammonia smell, or beads of moisture.

## 8. Measurements and formulas, each with a worked example
All of §8 is computed in review/calc/a02_preservation_checks.py (output a02_preservation_checks.out.txt). Table references below are copied from that output.

### 8.1 Brine-phase salt and water activity (script P1)
Brine-phase salt S = salt ÷ (salt + water), by mass, in the water phase of the meat. Molality m = 1000 S ÷ [(1 − S) × 58.44] mol/kg. Water activity of NaCl solution: a_w = exp(−φ × 2 × m × 0.018015), where φ is the osmotic coefficient. φ values (ASSUMED, recalled from standard electrolyte tables, not re-read this run) are tabulated in the script. **The same formula is checked against three read figures:** 1 mol/kg gives 0.9668 (tables: 0.9669); saturated salt (26.5 %) gives 0.7527 (FDA slush standards run from 0.758 upward); 12 % falls inside the 0.95–0.91 band that K-State lists for foods containing 12 % NaCl.

| S, salt in water phase | m (mol/kg) | a_w (model) |
|---|---|---|
| 3 % | 0.53 | 0.983 |
| 5 % | 0.90 | 0.970 |
| 8 % | 1.49 | 0.950 |
| 10 % | 1.90 | 0.935 |
| 12 % | 2.33 | 0.919 |
| 15 % | 3.02 | 0.892 |
| 18 % | 3.76 | 0.862 |
| 20 % | 4.28 | 0.839 |
| 24 % | 5.40 | 0.788 |
| 26.5 % (saturated) | 6.16 | 0.753 |

Required S: **a_w 0.94 at S = 9.4 %; 0.93 at 10.7 %; 0.90 at 14.2 %; 0.85 at 19.1 %.** The model ignores proteins and other solutes in meat. Those lower a_w further, so reading the curve overstates a_w: the error is on the safe side (plate A02-P09). It is still a model: **unverified against a measured a_w of any real product.**

### 8.2 What a salt dose does to meat that is not dried (script P2)
Lean meat assumed 72 % water, 28 % solids, 21 % protein (ASSUMED typical, not measured). Salt s grams per kg raw: S = s ÷ (s + 720).

| Salt as % of raw weight | S in water phase | a_w (model) |
|---|---|---|
| 2 % | 2.7 % | 0.984 |
| 3 % | 4.0 % | 0.976 |
| 4 % | 5.3 % | 0.969 |
| 5 % | 6.5 % | 0.960 |
| 10 % | 12.2 % | 0.917 |
| 15 % | 17.2 % | 0.870 |

**Worked example.** 5 kg of belly at 3.5 % salt is 175 g (Vol02 Ch3 §3.6.3). S = 175 ÷ (175 + 3,600) = 4.6 %, a_w ≈ 0.972. **Result: the original's bacon-style cure is a cold-keeping cure (weeks, at or below 4 °C) and cannot be a pantry cure.** The original says exactly that ("Cold only; keep ≤ 4 °C"); the arithmetic confirms it.
To reach a_w 0.94 by salt alone without drying: **74 g per kg (7.4 %)**; to reach 0.85: **170 g per kg (17 %)**, which is the heavy "box cure" range (Vol02 Ch3 §3.6.4: 15–20 % of weight) and must be soaked before eating. The original's 15 % box cure computes to S = 17.2 %, a_w 0.870 (above 0.85, hence its cold storage and soaking); its 20 % computes to 0.818.

### 8.3 Salt plus drying: the design table (script P3)
Per 1,000 g raw lean. After drying, remaining water W_r = s × (1 − S_target) ÷ S_target, product mass = 280 + s + W_r, and the weigh-out target is that product mass.

| Salt s (g/kg raw) | Target a_w | Remaining water (g) | Product mass (g) | Salt in product | Moisture:protein |
|---|---|---|---|---|---|
| 20 | 0.94 | 194 | 494 | 4.1 % | 0.92 |
| 20 | 0.85 | 85 | 385 | 5.2 % | 0.40 |
| 30 | 0.94 | 291 | 601 | 5.0 % | 1.38 |
| 30 | 0.85 | 127 | 437 | 6.9 % | 0.61 |
| 40 | 0.94 | 388 | 708 | 5.7 % | 1.85 |
| 40 | 0.85 | 170 | 490 | 8.2 % | 0.81 |
| 60 | 0.85 | 255 | 595 | 10.1 % | 1.21 |
| 100 | 0.85 | 424 | 804 | 12.4 % | 2.02 |

**Worked example.** 2.000 kg of strips with 40 g/kg salt (80 g): the target for model a_w 0.85 is 2 × 490 = 980 g. Weigh at intervals; **stop drying when the whole batch reaches about 980 g** (water removed 2 × 550 = 1,100 g). Mass balance by script: 1,000 − 550 + 40 = 490 g. At that point salt is 8.2 % of the product, which is salty but edible after soaking or in stews.
**Cross-check with Vol02 Ch3 §3.4.2** (brine soak 60–80 g salt per litre, then dry to 15–20 % moisture): equilibrium with a 5.7–7.4 % brine puts 43–58 g salt per kg raw (4.3–5.8 %) in the meat if the strip equilibrates. Strips dried to 20 % moisture then have S above 26 %: a_w limited by saturation at about 0.75, comfortably below 0.85. **Even with only 15 g salt per kg raw, strips at 15 % moisture compute to a_w 0.81 and at 20 % to 0.87 (model), so the original's 15–20 % moisture target is consistent with the arithmetic when the strips took up even modest salt; at 20 % moisture 17.5 g per kg raw (1.8 %) is the minimum for model a_w 0.85.** Recorded as C-A02-11 (Noted).

### 8.4 Drying without salt: moisture:protein ratio (script P4)
A moisture:protein ratio (MPR) is a way to set a weigh-out target with no meter. A US federal jerky guideline uses 0.75:1 as a shelf-stable target; **the figure is recalled, not read this run: unverified**. By arithmetic with 72 % water and 21 % protein: MPR 0.75 keeps 157 g water per kg raw (yield 43.8 % of raw weight, 36 % moisture wet basis); **MPR 0.50 keeps 105 g (yield 38.5 %, 27 % moisture); MPR 0.30 keeps 63 g (yield 34.3 %, 18 % moisture).**
**Worked example.** 2.000 kg raw strips, no salt, target MPR 0.5: final mass = 2,000 × (1 − 0.72) + 0.5 × 210 × 2 = 560 + 210 = **770 g**. The same formula with any water fraction w₀ and protein fraction p: final mass = M₀ (1 − w₀) + MPR × p × M₀.
**Planning rule here:** for storage without cold or heat step, aim for MPR 0.5 or lower and for the §8.3 salt design where salt is available. For short keeping in winter cold, MPR 0.75 is the floor. **Unverified until the guideline is read.**

### 8.5 How long salt takes to reach the middle (script P5, plate A02-P10)
Slab of thickness 2L, both faces held at full strength, uniform start, diffusion coefficient D. Centre fraction θ = 1 − (4/π) Σ [(−1)ⁿ ÷ (2n+1)] exp[−(2n+1)² π² Fo ÷ 4], Fo = D t ÷ L². By the script: **Fo = 0.379 for 50 % of surface strength and 1.031 for 90 %** (hand check with the first series term: ln[4 ÷ (0.1π)] ÷ 2.467 = 1.031). Time t = Fo L² ÷ D.
**D is ASSUMED: 1 × 10⁻¹⁰ m²/s used for planning (range 0.5–2 × 10⁻¹⁰ m²/s).** I have not found a primary measurement for cold meat; the range reflects expected sensitivity to temperature, fat and cut.

| Thickness | Days to 90 % (D = 0.5e-10) | (D = 1e-10) | (D = 2e-10) |
|---|---|---|---|
| 2 cm | 24 | 12 | 6 |
| 5 cm | 149 | 75 | 37 |
| 10 cm | 597 | 298 | 149 |
| 15 cm | 1,343 | 671 | 336 |

**Worked example.** A 10 cm thick ham muscle needs about 298 days to equilibrate at D = 1e-10 and holds the surface at full strength for all of it. That is a far longer cure than the home recipes imply, which means **thick pieces are not cured through by home salting, and the unsalted middle is where spoilage begins.** The rule: **cut to 5 cm or less for a long cure, and to 3 mm for strips (3 mm strip: 6.4 h to 90 % at D = 1e-10, 3.2 h at 2e-10; 6 mm: 25.8 h and 12.9 h).** This also explains the 4–12 hour brine soak in Vol02 Ch3 §3.4.2: it equilibrates 3 mm strips but not 6 mm ones.
**Check of Vol02 Ch3 §3.6.3 (7 days per 2.5 cm).** At D = 1e-10 the model puts the centre of a 2.5 cm slab at 50 % of surface strength after 6.8 days and 90 % after 18.6 days; a 4 cm belly reaches 50 % at 17.5 days (D = 1e-10) or 8.8 days (D = 2e-10), against the original's 10–12 days. The rule is consistent with a D between 1.5 and 2 × 10⁻¹⁰ and with a 50 % centre. **Add an equalising hold of about the same length at 2–4 °C before judging a piece cured** (C-A02-13, Noted).

### 8.6 Brine by weight (script P7)
Salt per kg of water = S ÷ (1 − S) × 1,000 g.

| Brine S (w/w) | Salt per kg water |
|---|---|
| 5 % | 52.6 g |
| 10 % | 111.1 g |
| 15 % | 176.5 g |
| 20 % | 250.0 g |
| 26.5 % (saturated) | 360 g |

**Worked example.** 20 % brine for 8 kg of water: 8 × 250 = 2,000 g salt. Weigh the water and the salt, not the jar. **Dilution:** 10 kg of strips (7.2 kg water) in 8 kg of 20 % brine (1.6 kg salt in 6.4 kg water) will dilute to 10.5 % if no salt enters the meat (1.6 ÷ 15.2 kg). Top up the brine or use a fresh batch after each load; never reuse a brine that has held raw meat without boiling and re-strengthening it.
**Check of Vol02 Ch3 §3.6.5 (100 g per litre brine).** 100 g per kg of water is 9.1 % and a model a_w of 0.942, which is **just above the 0.94 botulinum line (VT) and below the 0.96 FDA upper range**. A 100 g/L brine therefore holds meat only in the cold and only for short periods (the original says several days for thick roasts). It is not a keeping brine. Recorded as C-A02-12.
**Egg-float check** (Vol02 Ch3 §3.3.2): not checked this run (it needs brine density). Use the weighed recipe.

### 8.7 What brine freezes at (script P8; ASSUMED points)
Freezing point of brine falls with strength: **5 % about −3.0 °C; 10 % −6.0 °C; 15 % −10.9 °C; 20 % −16.5 °C; eutectic 23.3 % at −21.1 °C** (recalled textbook values, ASSUMED, linearly interpolated). A 15 % brine stays liquid in all but the coldest Alberta nights; **at 2–4 °C there is no freezing risk**, and curing should be done above freezing anyway (§2.4).

### 8.8 Salt budget (script P11)
Salt for a household's meat: a dry-salt-and-dry design at 4 % of raw weight uses 2.0 kg per 50 kg, **4.0 kg per 100 kg and 8.0 kg per 200 kg** of raw meat. A 10 % brine-phase soak without drying uses 3.7, 7.4 and 14.9 kg for the same lots. **A single moose (150–200 kg boneless, Vol02 Ch3 §3.10) cured to the 4 % design needs 6–8 kg of salt; cured to the heavy box cure (15 %) it needs 22–30 kg.** Plan salt before the hunt (Vol02 Ch3 §3.3.2: prioritise salt-making before summer ends).

### 8.9 Heat step and cooking temperatures
The original (Vol02 Ch3 §3.4.2) uses **71 °C (160 °F) for strips; 74 °C (165 °F) for poultry and any bird or game in doubt**; pork 71 °C; whole fish 63 °C minimum plain, 74 °C default; smoked fish at 70–85 °C until the middle reaches 74 °C (§3.5.5). A search excerpt of a US federal guidance page stated the 160/165 °F figures this run; **the Health Canada figures (C-A10-5: whole poultry 82 °C, fish 70 °C) are Tier 2 and still waiting for X4. Where two figures differ, use the higher.** Probe the thickest piece with a thermometer checked at the ice point. **Trichinella species in bear and other carnivores, pork and walrus: cook to 74 °C; salt, drying and smoke do not reliably kill it and northern strains survive freezing** (Vol02 Ch3 §3.2.2; not re-verified this run).

### 8.10 Pemmican arithmetic (script P9; ASSUMED composition)
Pemmican is dried lean meat pounded to a coarse powder and mixed with an equal weight of rendered fat. Composition of raw lean assumed: 72 % water, 21 % protein, 3 % fat. Dried to 10 % water, **1 kg raw gives 311 g of dried meat (protein 67.5 %, fat 9.6 %), 3.57 kcal/g** with Atwater factors 4/9/4 kcal/g. Mixing 1:1 by weight with rendered fat at 8.91 kcal/g gives **6.24 kcal/g (26.1 kJ/g)**; hand check 0.5 × 3.57 + 0.5 × 8.91 = 6.24. Protein is 34 % of its mass and **22 % of its energy**.

| Energy need | Pemmican/day | Per year | Raw lean/day | Raw lean/year | Fat/day |
|---|---|---|---|---|---|
| 2,000 kcal | 321 g | 117 kg | 0.52 kg | 188 kg | 160 g |
| 2,500 kcal | 401 g | 146 kg | 0.64 kg | 235 kg | 200 g |
| 3,000 kcal | 481 g | 176 kg | 0.77 kg | 282 kg | 240 g |

**Worked example.** One adult at 2,500 kcal a day entirely on pemmican eats 401 g, needs 0.64 kg of raw lean meat and 200 g of fat a day, **235 kg of raw lean a year**: more than one moose of lean per person. **Pemmican is a travel and bridge food, not a one-food diet.** Protein is 135 g a day at that intake. **It supplies almost no vitamin C and little calcium** (not computed here; verify against A03 nutrition and scurvy material), so berries, green plant food, bone broth and organ meats are needed; this limit is carried into §15. Dryness keeps pemmican, but any moisture or unsealed fat turns it rancid: pack it in clean dry skins, jars or sealed tins and keep it dry and cool.

### 8.11 Fuel to dry by heat (script P10; ASSUMED constants)
Water to remove per 100 kg raw lean: 56 kg at MPR 0.75, 61.5 kg at MPR 0.5. Heat = water × 2.26 MJ/kg (latent heat, ASSUMED) ÷ drying efficiency; wood is taken at 15 MJ/kg (air-dry, ASSUMED). **Open smokehouse and rack efficiency is poor; 5–20 % is a guess to be replaced by a measurement.**

| Efficiency | Wood for 100 kg raw to MPR 0.75 | to MPR 0.5 |
|---|---|---|
| 5 % | 169 kg | 185 kg |
| 10 % | 85 kg | 93 kg |
| 20 % | 42 kg | 46 kg |

**Worked example.** A 150 kg moose (about 100 kg lean) dried by heat at 10 % efficiency to MPR 0.5: 61.5 kg water × 2.26 ÷ 0.10 ÷ 15 = **93 kg of wood**. Winter wind and cold-dry air do this for nothing: **dry what you can outdoors in cold wind, and spend wood on the last stage only.** Fuel figures cross-refer to A05 charcoal and heater arithmetic.

### 8.12 Drying time scales with thickness (script P6)
In the falling-rate period drying time rises roughly as thickness squared: a 6 mm strip takes at most 4 times as long as a 3 mm strip (9 mm: 9 times; 12 mm: 16 times). This is an upper bound; constant-rate drying early on lowers the exponent. Calibrate in your own conditions by weighing.

## 9. Resource use
- **Salt:** 4 % of raw weight for the standard design (§8.8). A wet cure uses more.
- **Cold space:** curing needs 2–4 °C for days to weeks; a year-round plan is October to April.
- **Fuel:** wind first; heat for the last stage only (§8.11).
- **Labour:** slicing 100 kg of meat to 3 mm strips is a day or more for two people (not measured; hunt and butcher labour are in Vol02 Ch3 §3.10).
- **Water:** boil and rinse water for brines and soaking, 1–2 L per kg of cured piece (reasoned).

## 10. Environmental limits
- **Warm weather:** do not wet-cure above about 5 °C. Strips dried in summer must be started over smoke or indoors in the first hours because of flies (Vol02 Ch3 §3.4.1).
- **Humid or rainy days:** drying stalls; bring racks in at night; dew rewets.
- **Winter below −15 °C:** curing stops; salt will not penetrate frozen meat. Freeze outdoors and keep it frozen; cure when it thaws above 0 °C in a cold room.
- **Smoky summers:** ash settles on racks; cover with cheesecloth.
- **Bears:** autumn smoking and drying attract black bears; build an enclosure and never leave meat unattended overnight (Vol02 Ch3 §3.5).

## 11. Inspection and tests
- **Weight-to-target (§8.3, §8.4):** the principal test. Pass: the whole batch at or below the target weight, three weighings over 24 hours unchanged.
- **Bend test:** a dried strip bends and cracks but does not snap and shows no moisture when cut; quick screen only, not a safety test (judge by feel; Vol02 Ch3 §3.4 common mistakes).
- **Conditioning test:** after 5–7 days loosely sealed, no beads of moisture and no softening. A bead means redry.
- **Cold-keeping life (my planning figures, unverified):** wet or lightly dry-salted meat (a_w above 0.94) at 2–4 °C: a few weeks at most, as the original says. Salted at 8–10 % of weight and held cold: months, but only as soaked salt pork. Dried to the §8.3 or §8.4 targets, stored dry: months to a year (Vol02 Ch3 §3.4.2).
- **Thermometer check of the cold place:** daily minimum and maximum; a day above 5 °C with wet meat in the box means use it within days and cook it hot.
- **Check on the model:** if a water-activity meter or reference is ever available, measure one batch and compare with §8.1. Until then, the a_w numbers are model values, not measurements.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | What to do |
|---|---|---|
| Meat slimy, sour or ammonia smell in the cure | Too warm, too little salt, too thick | Discard if the smell is bad; do not taste to test. Restart at ≤ 4 °C with thinner cuts |
| Dark centre, sweet or putrid smell in the thickest piece | Salt had not reached the middle (§8.5) | Discard. Cut thinner next time and add the equalising hold |
| Outside hard and dry, inside moist ("case-hardening") | Too thick or dried too fast over high heat | Slice thinner; lower the heat; lengthen the time |
| Mould fuzz on dried strips | Not dry enough, damp storage | Do not eat; check the weight target; dry again, store drier. Surface mould on dense dry cured whole pieces is a different matter; treat it as spoilage unless an expert says otherwise |
| Beads of moisture in the storage jar | Under-dried | Redry to target weight; condition again |
| Too salty to eat | Heavy cure, long time | Soak or boil in water and change the water; shorten next time (Morton Salt guidance) |
| Strips tough and burnt | Direct flame | Use smoke and low heat; keep the strips high above the fire |
| Rancid taste in pemmican or dried meat | Fat oxidised; air; warmth | Do not eat if it smells of paint or old oil; keep cool, dark, dry and sealed |
| Brine cloudy or ropy | Contaminated or reused | Discard and remake; never reuse a brine that held raw meat without boiling and re-strengthening |
| Bulging or sealed jar of wet meat or fish in fat or brine | Anaerobic growth, possible botulism | **Do not open or taste. Discard unopened; see Vol02 Ch3 §3.2.1** |

## 13. Record sheet (paper)
Date | Raw weight (kg) | Cut thickness | Salt (g and % of weight) | Method (rub/brine/box/dry) | Cold-place min/max | Day in | Weight at checks | Target weight | Heat step (°C) | Stored where | Remarks.

## 14. Maintenance
- **Scale:** check with known weights or a counted water volume at the start of each batch.
- **Thermometer:** ice-point check each season.
- **Cold place:** brush out, check for rodent entry and for any drip into the stored product.
- **Racks and tubs:** scrub, scald and dry between batches; discard cracked wood.
- **Stored food:** monthly inspection; use the oldest first.

## 15. Risks and hazards
- **Botulism.** The salted or brined meat in a sealed container or under fat can grow *C. botulinum* in the absence of air. No procedure in this chapter seals wet meat. Wet cures stay open and cold and are used within weeks. Dry products stay dry and are not sealed damp. **Type E (fish, northern foods) grows even when cold** (Vol02 Ch3 §3.2.1; FST-485 lists type E at 0.97). Do not hot-pack, jar or vacuum-seal damp fish.
- **Staphylococcal toxin** survives cooking. It comes from warm handling of meat that was salted lightly and not dried: keep it cold and clean.
- **Trichinella** (§8.9).
- **Nitrite omission is a real loss.** No nitrite means no guard against botulinum in damp cured meat; this chapter compensates by drying and cold only.
- **Protein and nutrient limits of a lean-meat diet** (§8.10); not evaluated here for health; refer to A03.
- **Salt intake.** A product at 8–12 % salt is a seasoning-level food, not a staple by weight. Soak or boil before eating; high-salt diets are a health risk for some people (not evaluated here).
- **Fire and smoke:** smokehouse flare-up; creosote; carbon monoxide if smoking indoors or in a closed building. Build and run outdoors; see A05 for heater and CO safety.
- **Knives and slicing:** cut away from the hand; use a guide; keep the blade sharp.
- **Bears and scavengers.** Meat on racks near a camp draws them (Vol02 Ch3 §3.5).
- **Specialist review needed:** every safety threshold here (a_w limits, 0.94 and 0.85, 71 and 74 °C, 4 °C cure, MPR 0.75, the heat step) needs a food-safety inspector or food scientist before any print run (DECISION-002 §D).

## 16. Cross-references
- Vol02 Ch3 §3.2 (botulism and other hazards), §3.4.2–3.4.3 (jerky and fish), §3.5 (smoking), §3.6 (curing), §3.9 (cold storage), §3.10 (year's food store). This chapter checks their numbers; it does not replace them.
- A02 storage chapter (grain and root cellar): the cellar for cold curing; the same loss-compounding and inventory logic.
- A02 livestock winter chapter: the carcass the meat came from and the carrying capacity decision (what to slaughter before winter).
- A02 draft power chapter: hauling the carcass.
- A05 charcoal, heater and CO chapters: fuel and smoke safety.
- A07/D10 Ch1 mass and density: scales, counted weights, weighing log.
- A03 (nutrition, scurvy, sepsis): the health limits of a lean diet and of salt.
- A10 correction C-A10-5 (Health Canada cooking temperatures; Tier 2, pending X4).
- Not yet written: A02 fish-specific chapter (split and dry fish, whitefish and pike, spawning-run planning), A02 dairy and egg preservation, A02 fat rendering and soap, fermentation arithmetic (brine for vegetables).

## 17. Corrections and flags raised by this chapter (also in registers/CORRECTION-REGISTER.md)
- **C-A02-11 (Noted).** Vol02 Ch3 §3.4.2 (brine 60–80 g/L, dry to 15–20 % moisture): arithmetic consistent; at 20 % moisture 1.8 % salt (17.5 g/kg raw) is the minimum for model a_w 0.85 and any soaked strip exceeds it. No change.
- **C-A02-12 (Proposed, Tier 3 style, owner review).** Vol02 Ch3 §3.6.5 100 g salt per litre brine computes to 9.1 % w/w and model a_w 0.942, at the botulinum line: add the note "keeping brine only in the cold, short term; not a shelf brine".
- **C-A02-13 (Noted).** Vol02 Ch3 §3.6.3 "about 7 days per 2.5 cm" equals the model's 50 % centre point at D = 1e-10: add an equalising hold of about the same length before judging a piece cured.
- **C-A02-14 (Open, X4).** Ask X4 to find a primary source for (a) the US federal jerky moisture:protein guideline, (b) salt diffusion coefficients in cold lean meat, (c) osmotic coefficients of NaCl solutions as published, (d) brine freezing points, (e) Canadian (Health Canada, CFIA) guidance on home curing.

## 18. Illustrations
- development/illustrations/A02/A02-P09-water-activity-vs-brine-salt-20261203T221104Z.svg (water activity against salt in water phase, with the 0.94 and 0.85 lines).
- development/illustrations/A02/A02-P10-salt-diffusion-days-vs-thickness-20261203T221104Z.svg (days against slab thickness for three diffusion coefficients, log scales).
Both are generated by review/calc/a02_preservation_make_figures.py from the same model code as the checks and were rendered and viewed once. Not drawn: strip-slicing gauge, rack and smokehouse plans (the latter are in Vol02 Ch3 §3.5.3).

## 19. Sources (read 2026-12-03 through a page scraper, excerpts only; no primary PDFs)
- FDA, Inspection Technical Guide 39, "Water Activity (aw) in Foods" (fda.gov): 0.85 control level; botulinum minimum about 0.93, up to 0.96; saturated-salt slush standards 0.758–0.969.
- Virginia Tech Cooperative Extension FST-485, "Interpreting Water Activity Lab Results for Food Producers": botulinum types A/B 0.94, type E 0.97, E. coli and Salmonella 0.95, B. cereus 0.93.
- Kansas State KSRE MF3674, "Water Activity of Foods": 0.95–0.91 band includes foods with 12 % NaCl; S. aureus minimum 0.86 aerobic, 0.91 anaerobic; botulinum about 0.93.
- Morton Salt, "Meat Curing Methods" (mortonsalt.com, 2026-10 edit): cure at 36–40 °F; thicker cuts longer; cured meat is raw meat; soak or boil to remove excess salt.
- NCHFP "Curing & Smoking" page (nchfp.uga.edu): general statement only; no figures taken.
- Vol02 Ch3 (manuscripts/C02/v02-c03-food-preservation.md in the starter archive): all "original says" figures.
- NOT read: US federal jerky guideline (MPR), Health Canada or CFIA home-curing guidance, any primary table of NaCl osmotic coefficients, brine freezing points, salt diffusion in meat, Atwater factors or latent heat of vaporisation.

## 20. Verification status
**Label: Draft; Calculation-checked for arithmetic.** Arithmetic by script (32 checks pass), hand checks recorded in the script comments; several of my first hand figures were wrong (product mass, Fourier numbers, a dilution figure, a wood figure, a salt minimum and a brine a_w) and are corrected in the script with the reason. Water-activity limits Source-supported at excerpt level. Not Source-supported: osmotic coefficients, brine freezing points, diffusion coefficient D, lean-meat composition, MPR 0.75, fuel constants, Atwater factors. No physical test, no a_w measurement, no field drying trial, no second-person re-run, no specialist review. **Not specialist-reviewed.** Not for print until a food-safety reviewer has signed the thresholds in §15.
