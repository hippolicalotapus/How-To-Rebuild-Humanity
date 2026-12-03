# A04 — Lime: burning, slaking, putty and mortar arithmetic

Additive draft, UTC 2026-12-03. Proposed placement: quantitative companion to original Vol04 Ch3 Section 6 (6.1 to 6.7, with the pass 3 addendum items A, D.1 to D.3). Originals untouched. Verification level: **Draft; source-supported at excerpt level (stoichiometry and standard constants, slaking heat, bulk densities, putty density, CO2 and CO exposure limits, hydroxide dehydration temperature); calculation-checked arithmetic** (review/calc/a04_lime_checks.py, 90 checks, output in a04_lime_checks.out.txt; figures by review/calc/a04_lime_make_figures.py). **Not specialist-reviewed.** No kiln has been built or burnt, no lime slaked, no mortar mixed and cured by the author. No print proof exists. Scope: making and using building lime, whitewash and sanitary lime in a community or household setting. Not a procedure for any other product.

Cross-references: Vol04 Ch3 Section 6 (original lime text), Section 4.2 (clay-sand mortar for fireboxes), Section 5 (brick laying); Vol04 Ch2 Part 0 (safety), Part 1 (fuel); development/A04/A04-stage04 (charcoal, wood fuel and the wet-wood penalty); development/A04/A04-stage05 (clay and ceramics, brick 22 x 11 x 7 cm, kiln drying, fixed-point witnesses); development/A01 stove, chimney and carbon-monoxide chapter (CO symptoms); development/A03 (chemical burns and eye flushing); Vol02 Ch6 (soil liming), Vol03 Ch2 (latrines and lime), Vol04 Ch4 (hide liming), Vol06 Ch2 (masonry and earth building), Vol06 Ch4 (cisterns, which need the hydraulic option of original Section 6.6); D10 Ch1 (weighing); Figures A04-F09, A04-F10, A04-F11 (development/illustrations/A04/).

## 1. Purpose
The original chapter tells a crew what lime is, how to burn it, how to slake it and what to mix it with. It leaves the crew to guess how much stone to quarry for a job, how many days of wood to cut, why the slaking tub boils, how much putty a bucket of lumps will make, how much lime a wall needs, and how to tell a good burn from a bad one without a laboratory. This chapter gives those numbers, shows where the original's figures are consistent and where they need a note, and gives test methods that a household with a kitchen scale and a bottle of vinegar can use. The aim is that the first batch is planned from the job (so many bricks, so many square metres of plaster), and every later batch is corrected from a written log.

## 2. Principles
1. **Burning removes carbon dioxide; slaking adds water; setting puts the carbon dioxide back.** CaCO3 → CaO + CO2 (about 44 % of the mass of pure stone leaves as gas). CaO + H2O → Ca(OH)2 (heat released, mass up by 32 %). Ca(OH)2 + CO2 → CaCO3 + H2O (mass up by 35 %, slowly, from the air). Every quantity below follows from those three lines.
2. **The stone is a mass balance.** 100 kg of pure stone gives at best 56 kg of lime, whatever the kiln. Impure stone gives more product mass, but less of it is lime. Weighing the product against the charge tells you how complete the burn was (Section 7.2).
3. **Heat has to reach the middle of every lump and the gas has to get out.** Lump size 5 to 15 cm, an open-packed charge and a long, even flame (wood) are the three controls. Too cool leaves a grey core; far too hot closes the pores and gives lime that slakes badly (original Section 6.3 warns of this above about 1,200 °C).
4. **Burning is cheap in the second hour and expensive in the first.** Each batch has to warm the walls and the whole charge. A small batch pays the same wall cost for less lime, so the fuel per kilogram of product rises steeply as the batch shrinks (original addendum A gives a factor of five below about 200 kg; Section 7.5 supports the direction).
5. **Slaking is a heat problem.** One kilogram of quicklime releases about 1.14 MJ when it slakes, enough to boil the water around it at the water ratios the original recommends (Section 7.6, Figure A04-F10).
6. **Lime sets by drawing carbon dioxide out of the air, so it is slow, it needs moisture and air at the same time, and it is ruined by frost in the first weeks.**
7. **Gases and dust are the hazards.** A burning kiln makes carbon dioxide and some carbon monoxide; the product is caustic to eyes, skin and lungs. Both are covered in Section 14.

## 3. Prerequisites
Read Vol04 Ch2 Part 0 and the safety Section 14 below before anything is lit or slaked. Be able to measure length, volume and mass with the tools in the A04 measurement chapters and D10 Ch1: a marked bucket of known size (Section 5), a balance good to about 0.1 kg for charges and 1 g for test pieces if available (a kitchen scale is enough), and a thermometer or the colour-witness method of A04 stage05. Two people at every slaking and every burn; one watches and holds the water. Know where the nearest clean water supply is and how long it takes to reach it.

## 4. Materials (standard condition)
**Stone.** Limestone, chalk, hard marl or shell, as described in original Section 6.2. In central Alberta the nearest large limestone is in the foothills and mountain front (original, UNCERTAIN there; unchanged here), so the first practical sources are glacial-gravel limestone cobbles, marl balls dried hard, and shell. Sieve out powder below about 3 cm for kiln use (original addendum D.1). Avoid chert, flint and quartz cobbles and any wet river stone (original); they shatter.
**Fuel.** Dry wood (hardwood best), air-dry, split to 5 to 8 cm. Amounts in Section 7.4. Charcoal if you have it; coal as in original Section 6.3.
**Kiln.** Shaft of stone that is **not limestone** (it would burn), or fired brick, set in clay-sand mortar; **never lime or cement mortar in the fire zone** (original Section 4.2; Section 8.1 below gives the reason with a number). Large flat stones for the arch.
**Water.** Clean, plentiful; at least 100 L within reach of any slaking.
**Sand for mortar.** Clean, sharp, mixed-grain, silt under about 10 % by the jar test (original Section 6.5).
**Protective gear (all of it before any quicklime is touched):** eye protection that seals around the eyes, rubber or plastic gloves, long sleeves, boots, a damp cloth over mouth and nose.

## 5. Tools and how to make them (no purchase, no "obtain a part")
| Tool | Made from | Notes |
|---|---|---|
| Volume box or bucket of known size | Any bucket; fill with a measured litre jug (itself calibrated from a measured 1 L of water on a scale: 1 L of clean water is about 1.00 kg) and scratch the marks | Used for stone bulk density, lump volume, putty volume and sand. A 20 L bucket is a good size. |
| Weighing | Steelyard or balance, D10 Ch1; kitchen scale if one survives | Weighing stone in, product out and a litre of putty is the whole control system. |
| Sieve, 3 mm | Perforated sheet punched with a nail on a wooden frame; salvaged window screen or hardware cloth; woven split willow or wire as a last resort | For slaked slurry (original Section 6.4 step 4) and for sand. A second, 1 mm sieve for finish coats. |
| Slaking tub | Wooden barrel or half-barrel, or a metal tub (not plastic or glass, original); a lined pit for ageing | A thick wooden tub is best; metal gets too hot to touch. |
| Stirring pole | Straight green pole 2 m long, split end | Keeps hands out of the tub. |
| Eye protection (resource-constrained) | Salvaged swimming or ski goggles, or safety glasses worn under a clear plastic visor cut from a bottle or sheet and tied on | A visor alone is inferior to a sealed goggle. Do not slake without something over the eyes. UNVERIFIED as protection; tested by no one. |
| Hoe, long-handled shovel, wooden mallet | Hand tools, Vol04 Ch1 | For charging and for beating mortar. |
| Lime-proof gloves | Salvaged rubber or plastic gloves; leather soaks through when wet, so do not trust it | Wet lime burns. Keep a bucket of clean water beside you to rinse at once. |
| Calibrated vinegar | Household vinegar sold as 5 % acetic acid | For the acid tests in Section 11. Stock a litre. Check the label; do not use stronger acids. |

## 6. Substitution rules
- **No limestone nearby:** marl balls, shell and, as a poor last resort, eggshell and small shell fragments (all calcium carbonate). Their yield per tonne is lower (water, organics, clay) and shell and marl burn at lower heat for less time (original Section 6.2, UNCERTAIN, unchanged). Burn a 1 kg test lot first and weigh it (Section 7.2).
- **No wood:** coal or charcoal (original Section 6.3). Charcoal costs more wood than burning wood directly (A04 stage04 gives the loss; the original lime text tolerates it).
- **No clean sand:** wash sand in a tub until the water runs clearer; or substitute crushed fired brick or tile for part of the sand (this also helps the hydraulic effect, original Section 6.6).
- **No sealed goggles:** do not substitute for the whole slaking job; delay the slaking until protection exists, or use the substitute in Section 5 with a second person standing by with water.
- **No lime at all:** for mortar, use clay-sand mortar (original Section 4.2) indoors and in the firebox. For sanitation, burial and soil cover are the main control (Vol03 Ch2); wood ash is a weaker alkali and is not a mortar lime (original Section 6.2); its sanitary efficacy is UNVERIFIED.
- **Salvaged lime products:** hydrated lime in bags is already slaked; make it into putty with water and age it at least 24 hours (original addendum D.1); agricultural limestone is only crushed rock and will not set. Old concrete and cement are not lime sources (original).

## 7. Calculations with worked examples
All values come from review/calc/a04_lime_checks.py and its saved output. Symbols: M(CaCO3) = 100.086, M(CaO) = 56.077, M(CO2) = 44.009, M(H2O) = 18.015, M(Ca(OH)2) = 74.092 g/mol.

### 7.1 Stoichiometry (what pure stone gives)
| Quantity | Value |
|---|---|
| CaO per kg pure CaCO3 | 0.5603 kg |
| Stone per kg CaO | 1.785 kg (original: "about 1.8"; agrees) |
| CO2 lost per kg pure stone | 0.4397 kg |
| Hydrate Ca(OH)2 per kg CaO | 1.321 kg (National Lime Association table: 1.32) |
| Water chemically taken up per kg CaO | 0.321 kg |
| Combined water in hydrate | 24.3 % of mass (commercial hydrate 23 to 24 %, NLA) |
| CO2 absorbed per kg hydrate when it sets | 0.594 kg; mass gain 1.351 |

**Dolomitic stone** (CaMg(CO3)2, 184.4 g/mol) loses 47.7 % on burning, against 44.0 % for calcite, a difference too small to see on a kitchen scale. Use the powder-versus-lump fizz test of the original (Section 6.2) to tell them apart. Dolomitic quicklime hydrates in two ways (the National Lime Association fact sheet says that under atmospheric slaking only the calcium part hydrates), so it behaves differently; the original calls it acceptable for mortar and marks that UNCERTAIN; this chapter leaves it unchanged.

### 7.2 Stone purity, loss on ignition, and how complete the burn was
Let p be the CaCO3 fraction of the dry stone and α the fraction of that carbonate burnt. Per kilogram of stone:

- product mass = 1 − 0.4397 p α
- CaO in product = 0.5603 p α
- available CaO fraction of the product = (0.5603 p α) / (1 − 0.4397 p α)

| Purity p (full burn) | Product, kg per kg stone | Stone per kg product | Loss on ignition of dry stone |
|---|---|---|---|
| 1.00 | 0.560 | 1.785 | 44.0 % |
| 0.95 | 0.582 | 1.717 | 41.8 % |
| 0.90 | 0.604 | 1.655 | 39.6 % |
| 0.85 | 0.626 | 1.597 | 37.4 % |
| 0.80 | 0.648 | 1.543 | 35.2 % |
| 0.70 | 0.692 | 1.445 | 30.8 % |

**Worked example (planning case used in this chapter).** Stone 95 % pure, 95 % of the carbonate burnt: product = 1 − 0.4397 × 0.95 × 0.95 = 0.6032 kg per kg stone; CaO = 0.5603 × 0.9025 = 0.5057 kg; available CaO = 0.5057 / 0.6032 = 83.8 %. With 97 % burnt (the Figure A04-F09 case) the product is 0.5948 kg per kg stone and the available CaO is 87 %.

**Note on the original's figure.** "1 tonne of limestone gives about 0.55 tonne of quicklime" (Section 6.3) is below the theoretical minimum product mass of pure stone, 0.560 t per t, because 0.560 t is what even perfect stone leaves. Real product is 0.58 to 0.65 t per t of stone. Of that, the lime itself (CaO) is 0.50 to 0.54 t; the one small-kiln source consulted says "slightly less than half a tonne" of quicklime per tonne of stone (Wingate, via lowimpact.org; secondary). Plan on **0.5 t of CaO per tonne of stone**. This is logged as C-A04-LM-1.

**Field loss-on-ignition test (the stone's purity, no laboratory).** Break a typical piece, crush to pea size, dry in the sun or beside a fire and weigh 100.0 g (the A04 measurement chapters give a gram balance from a levelled beam). Heat in a small clay crucible or old iron pan in a forge or hot charcoal bed to bright red for one hour, let it cool with a lid, weigh again as soon as it is cool (it picks up moisture from the air in minutes). Loss on ignition (LOI) = (start − end) / start. Purity p = LOI / 0.4397. **Example:** 100.0 g becomes 60.0 g, LOI 40.0 %, p = 0.40 / 0.4397 = 0.910. A result near 44 % is nearly pure calcium carbonate; below 30 % is mostly clay or sand, not worth burning for mortar. LOI cannot separate dolomite from limestone and counts any water or organic matter as carbonate; a test burn of dry sample is only as good as the drying.

**Checking a whole batch.** Weigh the stone in. When the batch is cold and the lumps are separated from ash and fines, weigh the product out. R = product / stone. The fraction burnt is α = (1 − R) / (0.4397 p). **Example:** p = 0.95 and R = 0.65 gives α = 0.35 / 0.4177 = 0.838, so about 16 % of the carbonate was not burnt. Fully burnt 95 % stone gives R = 0.582. Fines lost in handling push R down and hide the underburn, so weigh the fines separately.

### 7.3 Decomposition temperature and the kiln gas
The reaction CaCO3 ⇌ CaO + CO2 has ΔH = +177.8 kJ/mol and ΔS = +160.5 J/mol/K near 25 °C (general-chemistry textbook values; CK-12 flexbook excerpt). Equilibrium needs T = ΔH / (ΔS − R ln P), with P the CO2 partial pressure in atmospheres and R = 8.314 J/mol/K.

| CO2 partial pressure P | Equilibrium T (constant ΔH and ΔS) |
|---|---|
| 1.00 atm (pure CO2) | 835 °C |
| 0.50 | 796 °C |
| 0.20 (flue gas of a wood kiln, typical order) | 749 °C |
| 0.10 | 717 °C |
| 0.05 | 686 °C |
| 0.03 | 664 °C |

**What this means.** A kiln gas thinned by air lets the stone decompose at a lower temperature; this is why the original addendum says an open kiln starts near 800 to 850 °C while pure CO2 needs about 900 °C. The table is a **direction guide, not a specification**: it uses 25 °C constants and gives a lower number than the roughly 900 °C usually quoted for 1 atm; both original numbers (800 to 850 °C start, plan on 900 to 1,000 °C in the stone) stand. The rate of burning is the real limit: a lump needs time for heat to reach its centre and for gas to leave, which is why lumps are 5 to 15 cm and the hold is a day or more.

**Hydrate in a firebox.** Ca(OH)2 gives its water back at 510 to 512 °C at 1 atm steam pressure (Schaube et al. 2012, excerpt). Lower steam pressure lowers the figure. The original (Section 4.2) says "450 to 550 °C, UNCERTAIN"; this fits as a range and the reason to keep lime mortar out of any firebox, flue or hearth stands. Logged as C-A04-LM-4.

### 7.4 Energy and fuel (Table 7.4)
Heat needed to split pure stone = 177.8 kJ/mol ÷ 0.100086 kg/mol = 1.776 MJ/kg of stone, or 3.17 MJ per kg of CaO produced. Heating the stone from 15 to 900 °C adds about 0.885 MJ per kg of stone (specific heat assumed 1.0 kJ/kg/K; unverified), most of which a counter-flow shaft kiln recovers and a batch kiln does not. Wood at 15.5 MJ/kg (air-dry, gross, as in A04 stage02 and stage04).

- Wood to supply only the reaction heat, at 100 % efficiency: 3,170 MJ per tonne CaO ÷ 15.5 = **205 kg per tonne**. This is the floor.

**Table 7.4 — what the quoted fuel figures imply**
| Source figure | Wood per tonne quicklime | Efficiency against the 205 kg floor |
|---|---|---|
| Continuous wood-fired shaft kiln, 250 kg wood per tonne limestone (Wingate via lowimpact.org, secondary), 98 % pure | 455 kg | 45 % |
| Original, low end | 1,000 kg | 20 % |
| Original, middle | 2,000 kg | 10 % |
| Original, high end (and addendum "plan for the high end") | 3,000 kg | 7 % |

**Reading the table.** A well-run continuous kiln that never lets the fire go out may use a quarter to a half of what a batch kiln uses. The original figures belong to batch kilns and clamps where the whole structure cools between burns. The two sets are not in conflict; they describe different kilns. **For a first batch plan on 2 t of wood per tonne of quicklime; plan for 3 t if the charge is under 500 kg or the wood is not dry; log the real figure and replace the plan with it.** Logged as C-A04-LM-2.

**Worked example (1.7 t charge).** A 1.2 m shaft with a 1.0 m stone column holds π × 0.6² × 1.0 × 1,500 = 1,696 kg of stone (Table 7.5). At 95 % purity and 97 % burnt it gives 1,009 kg of product (R = 0.5948). Wood at 1 t/t = 1,009 kg; at 2 t/t = 2,018 kg; over a 48 hour burn that is 21 kg/h and 42 kg/h. Air-dry aspen at 250 kg per stacked m³ (A04 stage04 assumption) is 4.0 m³ stacked at 1 t/t and 8.1 m³ at 2 t/t; birch at 350 kg/m³ is 2.9 and 5.8 m³. Cut and dry that wood **before** loading the stone. Wet wood costs more (A04 stage04 Section 7.5).

### 7.5 Kiln charge, shrinkage and gas volume (Table 7.5)
Stone mass = π D² / 4 × H × bulk density, with D the inside diameter and H the height of the stone column above the arch. Bulk density of broken limestone is assumed 1,400 to 1,600 kg/m³ (unverified); **measure it by filling a calibrated 20 L bucket with your own stone and weighing it.**

**Table 7.5 — stone charge in kg at 1.5 t/m³ (range ±7 % for 1.4 to 1.6)**
| Shaft diameter | H = 0.8 m | H = 1.0 m | H = 1.2 m |
|---|---|---|---|
| 0.8 m | 603 | 754 | 905 |
| 1.0 m | 942 | 1,178 | 1,414 |
| 1.2 m | 1,357 | 1,696 | 2,036 |
| 1.5 m | 2,121 | 2,651 | 3,181 |

The original calls for a shaft 1 to 1.5 m across and about a tonne of stone per batch; the table agrees. The addendum's minimum of 300 to 500 kg corresponds to the first row.

**The charge settles only a little.** Pure stone at 1,500 kg/m³ gives lime lumps at about 920 kg/m³ (the National Lime Association gives 881 to 961 kg/m³ for pebble quicklime); the bulk volume falls only to 91 % of the stone's, and for 95 % stone burnt 97 % it falls by about 3 %. **Do not use the sinking of the charge as the end-of-burn signal;** use Section 11.

**Gas.** 500 kg of 95 % stone sends out 209 kg of CO2, about 114 m³ at 20 °C (24.06 L/mol); at 900 °C the same gas fills four times that. Spread over a 24 hour burn, 4.8 m³/h. In a closed 20 m³ shed with no air change that reaches 40,000 ppm in about 10 minutes (Section 14 gives the exposure limits). **A kiln is outdoors.**

### 7.6 Slaking: heat, water and steam
Slaking heat is 15,300 cal/mol = 64.0 kJ/mol (National Lime Association; another source gives 65.2 kJ, a 2 % difference), or 1,142 kJ per kg of pure CaO. For w kg of water per kg of CaO starting at 10 °C, the combined heat capacity of the products is (w − 0.321) × 4.186 + 1.321 × 1.21 kJ/K. If 1,142 divided by that exceeds 90 K, the mix reaches 100 °C and the excess heat boils off water at 2.257 MJ/kg.

| Water per kg CaO | Final temperature (no heat loss) | Water boiled off per kg CaO |
|---|---|---|
| 1.0 | 100 °C | 0.33 kg |
| 1.5 | 100 °C | 0.25 kg |
| 2.0 | 100 °C | 0.16 kg |
| 2.5 | 100 °C | 0.08 kg |
| 3.0 | 99 °C | 0 |
| 4.0 | 77 °C | 0 |
| 5.0 | 64 °C | 0 |
| 6.0 | 55 °C | 0 |

**Reading it.** The original's "2 to 3 parts water per part of lumps by volume" is 2.2 to 3.3 kg of water per kg of CaO at 0.92 kg/L, **exactly where the tub reaches the boil**. Lumps do not react evenly, so expect violent local boiling and spitting even above 3 kg per kg (Figure A04-F10). Practical rules that follow: slake in a large tub with at least 4 kg water per kg of lumps if you want a cooler, calmer tub; keep clean water beside the tub to top up the steam loss; stand upwind; never lean over the tub. The pole stays in; the hands stay out. The original rule, add quicklime to water and never the reverse, stands.

**Putty yield.** Putty is Ca(OH)2 solids in water. If putty has density ρ (kg/L), its mass fraction of solids is φ = (1 − 1/ρ) / (1 − 1/2.34), using a hydrate solid density of 2.34 (National Lime Association range 2.3 to 2.4). Putty volume per kg CaO = 1.321 / (φ ρ).

| Putty density (weigh 1 L) | Solids | Putty per kg CaO | Putty per litre of lumps |
|---|---|---|---|
| 1.25 kg/L | 34.9 % | 3.03 L | 2.78 L |
| 1.30 | 40.3 % | 2.52 L | 2.32 L |
| 1.35 | 45.3 % | 2.16 L | 1.99 L |
| 1.40 | 49.9 % | 1.89 L | 1.74 L |

The original's "one volume of lumps makes roughly 1.5 to 2 volumes of putty" is the dense putty (1.35 to 1.4 kg/L) end. A building lime guide gives 1.35 kg/L as the minimum density of putty matured 90 days (Scottish Lime Centre) and a bagged putty data sheet gives 1.25 t/m³. **Control method with a scale only:** weigh a clean, levelled 1 L container of putty; the number is ρ, the table gives the solids and the yield. A thinner putty makes more volume but less lime; a mortar mixed from it is weaker for the same volume. Logged as C-A04-LM-3.

### 7.7 Dry slaking (hydrate powder for sanitation, soil and limewash)
Stoichiometric water is 0.321 kg per kg of CaO. Add water in small portions to a heap of lumps only under the full safety conditions of Section 14; the heap steams and falls to powder. Water above 0.32 kg per kg is lost as steam in this method, so the needed amount is larger and must be found by trial (a few litres more per 10 kg). Sieve the powder; keep it dry and tightly closed. UNVERIFIED as a field procedure; the stoichiometry is checked, the water to use in practice is not.

### 7.8 How much lime a job needs (the chain from wall to stone)
Mortar volume is close to the volume of the sand when the putty fills the sand's voids. Sand bulk density about 1.6 t/m³ and grain density 2.65 give 40 % voids (assumed, unverified; measure by pouring a measured litre of water into a measured litre of sand), so putty of 1 part to 3 parts sand (33 %) fills the voids and the mortar is **the sand volume**, as the pass 3 addendum states; 1 : 2 gives 1.10 times the sand volume, 1 : 1 gives 1.6 times.

**Mortar in a brick wall.** One-brick-wide wall of 22 x 11 x 7 cm bricks (the A04 clay chapter size) in stretcher bond. Mortar per brick = (22 + j)(11)(7 + j) − 22 × 11 × 7 in cm³, j the joint thickness in cm.

| Joint | Mortar per 1,000 bricks, no waste | With 25 % waste |
|---|---|---|
| 8 mm | 0.262 m³ | 0.328 m³ |
| 10 mm | 0.330 m³ | 0.413 m³ |
| 12 mm | 0.399 m³ | 0.498 m³ |
| 15 mm | 0.503 m³ | 0.629 m³ |

The original's 0.5 to 0.6 m³ per 1,000 bricks (marked UNCERTAIN) holds for hand-made bricks with 12 to 15 mm joints or 10 to 12 mm joints plus waste. For tight machine-made brick it is high. Logged as C-A04-LM-5.

**Worked example (1,000 bricks, 0.5 m³ mortar, 1 : 3).**
- Putty = 0.5 / 3 = 0.1667 m³ = 167 L.
- At 1.35 kg/L putty (2.16 L per kg CaO): CaO = 167 / 2.16 = 77 kg.
- Stone (95 % pure, 97 % burnt): 77 / (0.5603 × 0.95 × 0.97) = 149 kg.
- Quicklime product = 149 × 0.5948 = 89 kg.
- Wood: 44 kg at 0.5 t/t, 89 kg at 1 t/t, 178 kg at 2 t/t of product.
So **about 150 kg of stone, 90 kg of quicklime and 180 kg of wood lay 1,000 bricks** at the plan figures.

**Plaster.** 15 mm total thickness (12 mm base coat and 3 mm finish), 25 % waste, 1 : 3: mortar 0.01875 m³/m², putty 6.25 L/m², CaO 2.89 kg/m², stone 5.6 kg/m². A 100 m² room of walls and ceiling: putty 625 L, CaO 289 kg, stone about 560 kg.

**Limewash.** Coverage depends on the wall and the skill of the brush and is **not computed here**. Measure it: mix 1 L of putty with enough water to reach milk consistency, paint measured areas with a measured volume, and record m² per litre of putty. That measured figure replaces any guess.

### 7.9 Setting (carbonation): why it is slow
In a 1 m² coat of 15 mm, 1 : 3 plaster there is 3.82 kg of hydrate (6.25 L of 1.35 kg/L putty at 45.3 % solids). Setting takes 0.594 kg of CO2 per kg of hydrate: 2.27 kg of CO2, 1.24 m³ at 20 °C, which is the CO2 content of about 2,950 m³ of air at 0.042 % (assumed value for outdoor air). Carbonation advances inward from the surface by diffusion, so the depth grows roughly with the square root of time, d = k √t.

**Worked illustration (invented figures, not measurements).** If a coat were found to be carbonated to 3 mm after 30 days, k = 3 / √30 = 0.548 mm per √day; 5 mm would take (5 / 0.548)² = 83 days and the whole 15 mm coat 750 days (about two years). **That is why original Section 6.5 says strength comes over weeks to years, why thin coats work and thick coats do not, and why the mortar must stay damp but not frozen.** Find your own k: break a cured sample and drop vinegar on the fresh face (Section 11.5); the fizzing zone is carbonated.

### 7.10 Hot-mixed mortar: the heat is too high for a casual mix
Mix 1 L of quicklime lumps (0.92 kg) into 3 L of damp sand (4.5 kg dry sand with 6 % moisture, 0.27 kg water; assumed). Slaking releases 0.92 × 1,142 = 1,050 kJ and needs 0.296 kg of water, more than the 0.27 kg in the sand. Heat capacity of sand and hydrate is about 5.1 kJ/K, so if no water moved, the rise would be about 207 K, far past boiling; the water boils off and the mix steams and spits unless water is added at once and the mix is turned. This is consistent with the description that the bulk of a hot mix never exceeds 100 °C because the excess leaves as steam (a building-conservation article, excerpt). It is the reason the original addendum (D.2) says to learn hot mixing beside an experienced person and not for finish plaster. **Nothing here proves any hot-mix proportions.** The addendum's 1 part lumps to 3 to 4 parts damp sand is unchanged and remains UNCERTAIN until trialled.

## 8. Methods by operating condition

### 8.1 Standard: batch shaft kiln of about 1.7 t (Figure A04-F11)
- **Site.** A bank or a stone shell on a flat area, well away from buildings, trees overhead and anything flammable, downwind of nothing you want to keep. The fire hole faces the wind to draw.
- **Build.** Shaft 1.2 m inside diameter, stone or fired brick not limestone, clay-sand mortar, wall 25 cm. Arch of the largest stones over a fire chamber with a stoke tunnel about 0.5 m wide. Dry the new kiln with a small fire for a full day (original). **Why no lime mortar in the fire zone:** hydrate loses its water at about 510 °C (Section 7.3), so lime mortar falls to powder on the first hot burn.
- **Prepare the charge.** Break the stone to 5 to 15 cm, sieve out under 3 cm, weigh and record the mass in. Measure the stone bulk density from a 20 L bucket. Cut and stack the wood (Section 7.4) and cover it from rain.
- **Charge.** Big pieces low, small high, gaps for the gas (original). Top with a cap of turf or clay 5 to 8 cm thick and a vent about 10 cm across.
- **Warm slowly** for 4 to 6 hours with a small fire so water in the stone leaves without cracking it. Then raise the fire to strong red-orange heat and **feed evenly**: about 20 to 40 kg of wood an hour for a 1.7 t charge (Section 7.4). Do not let the fire go out. Hold 24 to 72 hours (original, UNCERTAIN; log your own).
- **Judge.** A glowing top and white, light stone at the surface are signs, not proof (the charge settles only about 3 %, Section 7.5). Use the water test, the vinegar test and the batch mass check (Section 11).
- **Cool** one to two days with all openings closed against rain. Draw the product from the fire chamber end. Weigh it, sort lumps from fines, and store at once in sealed barrels or tight boxes.

### 8.2 Resource-constrained: small clamp or pit, at least 300 kg
Use a layered pit or clamp burn: alternate layers of stone and wood or charcoal, cover with clay, leave a vent. It works but the fuel per kilogram of product is worse and the burn is uneven. Because of the fixed cost of warming the structure, **do not burn under 300 kg of stone unless the need is urgent** (original addendum). Expect underburnt and overburnt pieces; sort them. Use the batch mass check and discard grey-cored pieces. If no scale is available, the water test and the vinegar test in Section 11 still work.

### 8.3 Emergency: lime needed now for sanitation or mortar
- **Salvaged hydrate or old putty first.** Bagged hydrated lime from builders' stock is usable at once as a sprinkle for latrines and middens (Vol03 Ch2) and, mixed to putty, for repairs after 24 hours of soaking (original addendum D.1).
- **Quick small burn.** A forge or a hot charcoal bed can burn a few kilograms of pea-sized stone in crucibles or clay pots in a few hours (the same method as the LOI test, Section 7.2). The fuel cost per kilogram is high; do it only to meet a specific need, and slake only what you need in a small tub under the full protection of Section 14.
- **Mortar without lime:** clay-sand mortar (original Section 4.2) for indoor and firebox work; accept that it washes out in rain and plan to render it later with lime.
- **Never** make an emergency substitute by mixing salvaged pool chemicals with fuel or organic matter: calcium hypochlorite is an oxidiser (original addendum D.1).

### 8.4 Last resort: no limestone, no hydrate, no time
Shell, eggshell, bone and marl are the only local sources, in small quantities (Section 6). Burn shell in a clay pot in a charcoal fire, weigh before and after, and expect a yield well under the stone figures because shell contains water and protein. Treat the product like any quicklime (Section 14). For sanitation, rely first on burial and soil cover and distance from water (Vol03 Ch2); the effect of wood ash as a latrine additive is **unverified** in this volume. Do not claim sanitation from whitewash alone.

## 9. Steps

### 9.1 Slaking to putty (original Section 6.4, with the numbers added)
1. Put on all protective gear. Work outdoors, upwind, two people, water at hand.
2. Weigh or measure the lumps. Put 4 or more litres of water per litre of lumps into the tub (this is above the boil point shown in the slaking table of Section 7.6 and gives a calmer tub), or 2 to 3 litres if you want the original thick slurry and accept boiling.
3. Add lumps a few at a time with the pole; **never pour water onto a heap of quicklime.** Stand back, keep the face away from the steam.
4. When the reaction slows, stir, add water if the surface is dry, and pass the slurry through a 3 mm sieve into a lined pit or tight barrel. Sieve residue is unburnt stone and grit.
5. Cover with 5 cm of water and a lid; age at least 3 to 4 weeks (months for plaster, original). Write the date and the lump mass on the lid.
6. Weigh a litre of settled putty (Section 7.6) and write the density in the log. Cover the pit with boards and mark it.

### 9.2 Mixing mortar and plaster
1. Check the sand by the jar test (silt under about 10 %).
2. Measure putty and sand by volume in the calibrated bucket at the ratios in original Section 6.5; beat with little or no added water until smooth and sticky.
3. Dampen the brick or stone. Lay in thin coats; mist for the first days.
4. Protect from frost, sun and rain for 2 to 4 weeks (original). The original sets the lower limit near 5 °C at night; a US masonry supplier excerpt gives 40 °F (4 °C) for a minimum of seven days. Practical season in central Alberta: late May to mid-September (original).

### 9.3 Storing quicklime
Sealed, dry, off the floor. Air takes up moisture and CO2; an industrial source says lime coming out of the kiln may be 93 % available CaO and falls in store. Use within weeks; slake the stock you will not use soon to putty and keep it under water, where it keeps for years (original).

## 10. Measurements and records
Weigh in, weigh out; log the date, weather, stone source, stone mass, fuel mass and species, hours of firing, product mass, fines mass, the water test result, the mass of lumps slaked, the density of the putty, the yield in litres and the test results of the mortar. A log sheet is in Section 15.

## 11. Inspection and tests (all with household tools)
1. **Quicklime water test (original Section 6.3).** A cooled piece that is white, light and that hisses and steams in water is lime. A grey, heavy core that does not react is underburnt. Count the fraction of sorted pieces with grey cores and record it.
2. **Batch mass check (Section 7.2).** R = product / stone and α = (1 − R) / (0.4397 p). Target α above 0.95.
3. **Soundness (popping).** Make a thumb-thick patty of slaked putty, let it dry a day and put it in a dish of water. Pitting or flaking means unslaked pieces: sieve again and age longer.
4. **Vinegar fizz tests.** Household vinegar (5 % acetic acid) reacts 2 : 1 with calcium carbonate: **1 g of CaCO3 needs 1.20 g of acetic acid, i.e. 24 g of 5 % vinegar**. A 10 g stone sample needs at least 240 mL; use 400 mL for margin. (a) Stone: vigorous fizz on the rock is carbonate; fizz only when powdered suggests dolomite. (b) Insoluble residue: weigh 10 g dry crushed stone, soak in 400 mL of vinegar until fizzing stops (days), strain through a cloth, rinse, dry, weigh. The residue is clay and sand; 10 to 25 % points toward a hydraulic lime stone (original Section 6.6 Option B, UNCERTAIN, trials needed). (c) Quicklime lumps should not fizz; underburnt cores do.
5. **Putty consistency.** The knife-stands-upright test and shiny trowel cut of the original (Section 6.4), plus the 1 L weighing for density.
6. **Hydraulic proof test (original Section 6.6).** Cast three thumb-thick blocks, cure damp 3 days, submerge. Record "sets in 1 to 2 days under water" as strong, "hard after 1 to 2 weeks" as fair, "soft or dissolving" as not hydraulic; test again at 28 days before relying on it.
7. **Field carbonation depth.** Break a cured joint; drop vinegar on the fresh face. The depth of the fizzing band is the carbonated depth; use it to find k (Section 7.9). The sand may contain limestone grains and fizz; compare with a sample of the dry sand.

## 12. Failure modes and troubleshooting
| Observation | Likely cause | Check or action |
|---|---|---|
| Grey, heavy cores | Underburnt; lumps too big; too short a hold; cold spots | Batch mass check; smaller lumps (5 to 15 cm); longer hold; sort and re-burn the cores |
| Product slakes slowly or gritty | Overburnt (dead-burned) lump; stone with clay or magnesia | Note position in kiln; avoid hotter burns; accept as grit and screen |
| Product falls to powder in the kiln | Stone shattered by wet stone, chert or a fast start | Dry the stone; warm slowly; sieve out chert, flint, quartz |
| Wall of kiln crumbles | Limestone or lime mortar in the fire zone | Rebuild with non-limestone and clay-sand mortar |
| Fuel use far above plan | Small batch, wet wood, open top | Log it; larger batch; dry the wood; cap and vent |
| Tub boils over | Too little water, lumps added all at once | Section 7.6; add more water and fewer lumps; stand back |
| Putty thin and watery | Too much water on top, or fine lumps not fully slaked | Pour off water; age longer; weigh a litre |
| Putty gritty | Unslaked cores | Rescreen at 3 mm |
| Mortar cracks in drying | Too much putty, too fast drying, sun | More sand; mist and shade for days; thin coats |
| Mortar powders after winter | Frozen in the first weeks | Redo; do not lay below about 5 °C (Section 9.2) |
| Plaster pops weeks later | Unslaked lumps in the plaster | Age longer; sieve finer; soundness test (Section 11.3) |
| Mortar will not set in a wet place | Plain lime is not hydraulic | Use brick dust, hydraulic stone or salvaged cement (original Section 6.6) |
| Eye or skin burn | Splash or dust of lime | Section 14 |

## 13. Maintenance, resource use, environmental limits
- **Kiln:** after each burn, inspect the arch and wall for cracks; patch with clay-sand mortar, never lime. Keep the interior dry between burns.
- **Tools:** scrub tubs and poles with clean water after use; lime on wood dries it out. Store the sieves flat.
- **Storage:** barrels sealed, off the ground, in a dry shed away from fuel and straw; see Section 14.
- **Resource use per 1,000 bricks laid (plan, 1 : 3 mortar, 0.5 m³):** 150 kg stone, 90 kg quicklime, 180 kg wood at 2 t/t (Section 7.8). **Per 100 m² of 15 mm plaster:** 560 kg stone, about 290 kg CaO. Quarrying and hauling the stone is a heavy job; the stone is usually the limit, not the wood.
- **Environment:** burning limestone releases 0.44 kg of CO2 per kg of pure stone besides the fuel's; burn in a few large batches a year, not many small ones. Wood needs a managed woodlot (Vol02 Ch6). Wash water from slaking is strongly alkaline; do not run it to a well, spring or stream.
- **Season:** burn and lay lime in the long days (original: burn July to August; lay late May to mid-September). Keep fresh mortar frost-free.

## 14. Risks and what needs specialist review
**Banner: Not specialist-reviewed. The numbers below are exposure limits from occupational-health sources and are not a guarantee of safety.**
- **Carbon dioxide.** NIOSH recommended exposure limit 5,000 ppm over 8 hours, 30,000 ppm short-term, and an "immediately dangerous to life or health" level of 40,000 ppm (cdc.gov/niosh). A kiln of 500 kg gives about 114 m³ of CO2 (Section 7.5). CO2 is heavier than air and collects in pits, tunnels and low ground. **Never enter or lean over a kiln, a stoke tunnel or the vent; never site a kiln in or beside a pit or enclosed shed.**
- **Carbon monoxide** is made by every smouldering fuel bed and kiln fire. NIOSH recommends 35 ppm over 8 hours and gives 1,200 ppm as the immediately dangerous level (cdc.gov/niosh). Stay upwind, outdoors, and never sleep or shelter near a firing kiln. Symptoms and first response: A01 stove, chimney and carbon-monoxide chapter.
- **Quicklime and wet lime** are strongly caustic (a saturated hydrate solution has pH about 12.5, National Lime Association). Dust burns eyes and lungs; wet mortar and slurry can burn deeper than they feel and a burn can seem mild and then worsen over hours (original addendum F). **Eyes: flush with clean water for at least 15 minutes and seek the best care available.** Skin: rinse with plenty of clean water, remove wet clothing. **Do not use vinegar or any acid on a burn** (original). Chemical-burn care: A03.
- **Fire from wetted quicklime.** Wetting heats the lime to well over 100 °C (Section 7.6); wet quicklime can start a fire in wood or straw (original). Store away from water, rain and fuel.
- **Hot-mixing, steam and spitting** (Section 7.10): learn it beside an experienced person.
- **Kiln collapse and burns.** Never work under an arch or stack that has been loaded and fired; wear heavy gloves and boots when drawing product; let the kiln cool at least a day.
- **Pool chemicals** (calcium hypochlorite) are not lime and are an oxidiser (original addendum D.1).
- **Needs specialist review before reliance:** kiln safety margins and arch design; the slaking procedure and protective equipment; the hot-mix proportions; the first-aid text; the frost limits; any structural use of lime mortar (load-bearing walls, chimneys, cisterns). All figures marked assumed in Section 17.

## 15. Printable lime log (copy and fill in)
```
LIME BURN LOG   date ______  crew ______  weather ______
Stone source ______  p (LOI test) ____  bulk density ____ kg/m3  lump size ____ cm
Stone in ____ kg   charge  D ___ m  H ___ m   cap/vent ok? ___
Wood: species ____  air-dry? ___  stacked ____ m3  mass ____ kg
Light ____ h   hot ____ h   hold ____ h   end ____ h   fuel fed ____ kg/h
Observations (smoke, colour, vent): _____________________________
Cold:  product ____ kg   fines ____ kg   R = product/stone = _____
alpha = (1 - R)/(0.4397 p) = _____   grey-cored pieces ____ %
Water test: ______   soundness test: ______
Wood used per tonne product: ____ kg    (plan 2000; write the real number)
SLAKING LOG   date ____  lumps ____ kg (____ L)  water ____ L  peak? boiled? ____
Putty ____ L   1 L weighs ____ kg  -> solids ____ %  yield ____ L per L lumps
Aged until ____ (min 4 weeks)   pit/barrel ______
MORTAR LOG   mix 1 : ___   sand test ____ % silt   laid ____ m2 / ____ bricks
Night low ____ C   protected ____ days   cracks? ____   vinegar depth ____ mm at ____ d
```

## 16. Illustrations
- **A04-F09** Lime cycle mass flow per 100 kg of stone (development/illustrations/A04/A04-F09-lime-cycle-mass-flow-20261203T233000Z.svg).
- **A04-F10** Slaking: final temperature and steam loss versus water (A04-F10-slaking-temperature-and-steam-vs-water-20261203T233000Z.svg).
- **A04-F11** Batch lime kiln section (A04-F11-batch-lime-kiln-section-20261203T233000Z.svg).
All are monochrome, plotted or labelled from review/calc/a04_lime_make_figures.py, rendered and viewed once; not print-proofed.

## 17. Sources and verification status
**Consulted 2026-12-03.** National Lime Association, "Lime Terminology, Standards & Properties" fact sheet, 2007 revision (lime.org: hydration heat 15,300 cal per mol; pebble quicklime bulk density 55 to 60 lb/ft³; hydrate specific gravity 2.3 to 2.4; specific heats 0.19 and 0.29 Btu/lb/°F; hydrate composition; CaO to Ca(OH)2 ratio 1.32; hydrate solution pH 12.45 at 25 °C); CK-12 Chemistry flexbook excerpt (ΔH 177.8 kJ/mol, ΔS 160.5 J/mol/K for CaCO3 decomposition) and several course-source excerpts at about 178 and 160; Schaube et al. 2012, Thermochimica Acta (Ca(OH)2 dehydration equilibrium 510 to 512 °C at 1 atm steam; excerpt); LibreTexts calcium hydroxide page (slaking heat 65.2 kJ; 512 °C decomposition; excerpt); lowimpact.org "Burning lime" (Wingate, *Small-scale Lime Burning*: about 250 kg wood per tonne of limestone, slightly under half a tonne of quicklime per tonne of stone, about 900 °C with wood, over 1,200 °C closes the pores; secondary); 911Metallurgist (core of 3 to 5 % in commercial lime; lime loses available CaO in storage; secondary); Scottish Lime Centre "Technical Advice Guide: Mortar Specification" (matured putty minimum bulk density 1.35 kg/L; excerpt); a bagged lime putty data sheet (1.25 t/m³; excerpt); building-conservation hot-mix article (bulk temperature does not exceed 100 °C; excerpt); two lime-mortar winter-working excerpts (about 4 to 5 °C minimum, several days; excerpts); NIOSH Pocket Guide and IDLH documents for carbon dioxide and carbon monoxide (cdc.gov/niosh); original Vol04 Ch3 Section 6 and pass 3 addendum.
**Calculation-checked (author, script):** stoichiometry, stone purity and loss on ignition, burn fraction from product mass, equilibrium temperature table (constant 25 °C ΔH and ΔS), reaction heat and wood floor, implied efficiencies, kiln charge table, CO2 mass and volume, slaking temperature and steam table, putty density, solids and yield, mortar volumes, joint volumes, plaster quantities, carbonation CO2, vinegar demand, hot-mix heat illustration; 90 checks pass; several of my own expected values were wrong at first and were corrected by hand arithmetic (the pipeline handoff says which).
**Unverified (assumed):** stone bulk density 1.4 to 1.6 t/m³; limestone specific heat 1.0 kJ/kg/K; sand grain density and bulk density and 40 % voids; damp sand 6 % moisture; outdoor CO2 0.042 %; the example carbonation depth (invented for illustration); the 10-minute closed-shed figure (illustrative); wood heating value and stacked densities from A04 stage04; kiln dimensions and arch design; the rate of burning and hold times; putty yield of local lime; limewash coverage; hot-mix proportions; dry-slaking water; the performance of improvised goggles; wood ash as a sanitary additive; shell and marl yields; hydraulic stone clay range.
**Not done:** no kiln built, no burn, no weighing trial, no slaking, no mortar cured, no strength or frost test, no specialist (masonry, chemical-safety or occupational-health) review, no print proof, no independent re-run by another person. Level: Draft; Source-supported (excerpts); Calculation-checked (author). Not specialist-reviewed.
