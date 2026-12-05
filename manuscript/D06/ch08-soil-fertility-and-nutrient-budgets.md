# D06 Chapter 8: Soil fertility and nutrient budgets

Volume D06, Advanced agriculture, genetics and seed preservation. Arithmetic re-run in code: `manuscript/D06/calc/ch08_calc.py`, output `ch08_calc.out.txt` ("script section n" below refers to its numbered blocks). Numbers marked `[UNVERIFIED]` are collected in section 15. Not field tested: no soil, manure or compost was sampled or analysed in writing this chapter, and the arithmetic has not been re-run by a second person.

Sources: the A02 soil-fertility draft (`development/A02/A02-ch-soil-fertility-manure-legume-nitrogen-and-phosphorus-budget-20261204T210000Z.md`, referred to below as "the A02 fertility draft"), which carries the only external sources read in this chain: a Manitoba solid beef manure analysis (93 samples), Swift Current pulse fixation figures and Saskatchewan legume guidance, all second-hand from that draft; the soil, compost, manure, legume, bone, ash, lime, salt and rotation sections of the central Alberta library Vol 2 Ch 6 (`central-alberta-library/v02-c06-soil-permaculture.md`, sections 2, 3, 4, 5, 6); and the nitrogen summary of C10 ch 3 section 7. No external source was opened in this run and no web lookup was made. Every concentration, yield and loss term is a planning value to be replaced by your own records.

Region: central Alberta (about 53 degrees N). Black and Dark Brown Chernozem in the parkland belt; Gray Luvisol on the boreal edge (Vol 2 Ch 6 section 1) [UNVERIFIED].

## Purpose and when to use this chapter

A farm is a pipe, not a well. Every tonne of grain, potatoes or hay that leaves carries nitrogen (N), phosphorus (P) and potassium (K) with it. The soil stock is large and the yearly draw small, so the loss is silent for decades and then shows as yield. This chapter lets you answer four questions with a pencil: what does each crop take off; what do manure, legumes, compost, bone and ash put back; does the whole rotation come out ahead, level or behind; and if behind, how long can the soil cover the gap. It also says what the simple soil tests of A02 can and cannot tell you, and gives liming and salt checks. It adds numbers to Vol 2 Ch 6 and does not replace its practices.

If you have one hour: read sections 3 and 4 and start a field card (section 12). If you have a season: mark a trial strip and write the first balance (section 8).

## 1. Safety warnings first

1. **Never enter a manure pit, tank or sealed cellar.** Hydrogen sulfide, methane and ammonia kill in a few breaths and kill rescuers (Vol 2 Ch 6 section 3.9). Stack manure in the open.
2. **Fresh manure carries pathogens.** Wear gloves, wash before eating, keep children from the heap. Put fresh manure only on fields, at least 120 days before harvest of crops touching soil and 90 days for others (Vol 2 Ch 6 section 4.1 as cited in the A02 fertility draft). Never put pig, dog, cat or human waste on raw-eaten crops (A03; Vol 2 Ch 6 section 4.6).
3. **Tetanus and wounds.** Clean any cut contaminated with manure or soil and take tetanus precautions (A03).
4. **Lime and ash are caustic.** Wet wood ash and quicklime burn skin and eyes. Wear gloves, goggles and a cloth mask, work upwind, use a metal bucket. Quicklime is slaked with care and used at about half the weight of limestone (section 10).
5. **Bone dust and carcass bones.** Do not handle bones from an animal that died of unknown disease; burn the carcass instead (anthrax spores survive; A03, D03).
6. **Compost fire.** Large dry piles can self-ignite; keep them off buildings.
7. **Contaminated land** (old fuel, treated lumber, railway yards) gets no manure or crops until checked (Vol 2 Ch 6 section 2.9).
8. **A white crust means salt, not richness** (section 11).
9. **Do not eat the seed to cover a poor harvest;** see ch 7 section 1.

## 2. Prerequisites and cross-references

- A scale reading to 1 kg (or counted barrows of known weight), a notebook with a page per field, and a yield record per field.
- A02: Vol 2 Ch 6 (soil tests section 2, compost 3, manure 4, legumes, bone, ash, lime and the budget 5, rotations 6) and Vol 2 Ch 2 (yields); the A02 fertility draft is the source of the folded-in figures.
- C10 ch 3 section 7 (nitrogen summary: 1,500 kg per hectare of cereal removes about 30 to 40 kg N; legumes fix 50 to 150 kg [UNVERIFIED]); C10 ch 8 (feed budget and manure supply). The C10 plan lists a ch 5 on soil fertility; it was not present when this was written and nothing is taken from it.
- D06 ch 7 section 1 and section 8 (seed is not food; register discipline), ch 3, ch 9 (rotation against pests), ch 11 (scales).
- D02 (lime, ash, quicklime chemistry); A03 and D03 (poisoning, disease); A07 ch 1, 2, 4 (percentages, error); B03 (prairie soils and water).

## 3. Principles

1. **Nitrogen can be made on the farm; phosphorus and potassium cannot.** Legumes with the right bacteria pull N from the air. P and K can only be moved (hayfield to potato field by way of the cow), recycled (manure, bone, ash) or drawn from the soil stock.
2. **Manure moves fertility; it does not create it.** The cow turns the ley's nutrients into manure for the potato field. The potato field gains, the ley loses, and some is lost on the way.
3. **Only part of manure nitrogen helps the first crop.** In the Manitoba analysis of 93 solid beef manures (as given in the A02 fertility draft), 5.29 kg N per tonne was present and 1.9 kg per tonne, 32 to 36 per cent, was first-year available, not "about half" (Vol 2 Ch 6 section 5.9). Sample values ran from 2.7 to 8.5 kg N per tonne.
4. **A pea crop taken as grain removes about as much or more N than it fixed** at Swift Current yields. Legumes build N for the next crop only as ley, green manure or with residue returned.
5. **Dose by the crop's removal, not by habit.** Compost and bone are bulky or scarce; the Vol 2 Ch 6 garden doses are building rates, not maintenance rates.
6. **Phosphorus runs short first** (section 9).
7. **Measure on your own land.** Every table here averages widely varying material; the dosed and undosed plot side by side is the test that counts (section 12).

## 4. What the soil tests of A02 can and cannot tell you

Vol 2 Ch 6 section 2 gives tests that need no laboratory. Know what each answers.

| Test (Vol 2 Ch 6) | Tells you | Does not tell you |
|---|---|---|
| Squeeze test (2.0) | whether soil is ready to work | nutrient status |
| Ribbon and jar (2.1, 2.2) | texture: sand, silt, clay | N, P or K |
| Drainage, compaction (2.3, 2.4) | water movement, depth | fertility |
| Worms and smell (2.5) | biological activity, roughly | amounts of anything |
| Slake test (2.6) | aggregate stability | nutrients |
| Vinegar fizz and cabbage indicator (2.7) | free carbonates (fizz suggests pH above about 7.5); acid, near neutral or alkaline | exact pH, or how much lime to add |
| White crust, ring growth (2.8) | probable salinity | which salt, or how much |
| Contamination history (2.9) | whether the land is safe | residue levels |
| Plant signs (2.10) | pale lower leaves suggest N, purple tint P or cold soil, scorched edges K | early shortage: yield is lost before signs show |

**What none of them gives is a number for available N, P or K.** A hand test cannot tell a soil that will give 1.5 t per hectare from one that will give 2.5. The balance in sections 5 to 9 is arithmetic about what leaves and what returns; it tells you the direction the soil is heading, not its level. The pH tests are coarse (test topsoil and subsoil, Vol 2 Ch 6 section 2.7), and plant signs are late and can come from cold, drought or disease. A lab test, if ever available, is better; until then keep the field card and the trial strip (section 12).

## 5. What a crop carries off the field

Removal per hectare is yield times concentration. Using the mid-values of the Vol 2 Ch 6 section 5.9 planning table (approximate, plus or minus 50 per cent) (script section 1):

| Crop and yield | N, kg/ha | P, kg/ha | K, kg/ha |
|---|---|---|---|
| Wheat grain 1.5 t/ha | 33.8 | 5.2 | 6.8 |
| Wheat grain 2.0 t/ha | 45.0 | 7.0 | 9.0 |
| Wheat grain 3.0 t/ha | 67.5 | 10.5 | 13.5 |
| Potatoes 15 t/ha | 52.5 | 8.3 | 67.5 |
| Hay 3 t/ha | 60.0 | 7.5 | 52.5 |

Per tonne used: wheat 22.5 N, 3.5 P, 4.5 K; potatoes 3.5, 0.55, 4.5; hay 20, 2.5, 17.5. Barley or oats (19 N, 3.5 P, 4.5 K per tonne) and peas (36 N, 2.8 P, 10 K per tonne) are assumptions [UNVERIFIED].

**Cross-check of nitrogen.** Grain N is protein divided by 5.7 for wheat: 11, 13 and 14 per cent protein give 19.3, 22.8 and 24.6 kg N per tonne, inside the Vol 2 range [factor recalled, UNVERIFIED]. C10 ch 3 section 7 agrees: 1,200 kg wheat at 2 per cent N removes 24 kg.

**Straw.** If straw leaves the field it takes mostly K: 2 t per hectare at an assumed 6 N, 1 P and 12 K per tonne removes 12 N, 2 P and 24 K more [UNVERIFIED]. Straw that goes through the cow and returns as manure is a move, not a loss. **Return straw not needed for bedding.**

**Hay is a potassium export.** A 3 t hay cut takes about 52 kg K, nearly as much as a 15 t potato crop.

## 6. Manure: what it holds and what the first crop gets

The Manitoba solid beef manure averages (units converted to kg per tonne; as given in the A02 fertility draft): total N 5.29, ammonium N 0.77, first-year available N 1.90 (range 0.86 to 4.82), P 1.02, K 5.22. Its rule for available N is 25 per cent of organic N plus 75 per cent of ammonium N, giving 32.3 per cent of total N; the table mean gives 35.9 per cent (script section 2). The two do not agree with each other (A02 fertility draft section 8.2); **plan on 32 per cent until you have your own trial.** C10 ch 3 section 7 takes fresh manure at about 0.5 per cent N, which agrees with 5.3 kg per tonne.

**Worked example, the Vol 2 Ch 6 dose.** 25 t per hectare on the potato field gives 132 kg total N, 48 kg first-year available N, 25.5 kg P and 130 kg K (script section 2). The P is three potato crops' worth (8.25 kg each at 15 t) and the K twice what the crop removes.

**Do not dose by nitrogen alone.** To supply 60 kg of available N from this manure takes 31.6 t per hectare, which brings 32 kg P, nearly four potato crops' worth (script section 2). Repeated every year, 25 t per hectare against a potato crop's 8.25 kg P builds a surplus of 17 kg P per hectare in one year, 52 kg in three, 172 kg in ten; every third year it nearly balances (script section 11). A **P-based rate** for a 15 t potato crop is 8.1 t per hectare, which supplies only 15 kg available N. So:

- The legume ley, not manure, is the nitrogen engine.
- Heavy manure doses go on a field every second to fourth year, with the legume between.
- Take a fresh sample for each heap: one sample "may be just as inaccurate as a book value" (the Manitoba authors, via the A02 fertility draft). A 25 t dose of the extreme samples is 68 to 211 kg total N.

**What one cow returns.** Vol 2 Ch 6 section 4.2 gives 4 to 5 t of manure and bedding for a cow wintered five months. At the Manitoba mean, 4.5 t holds 23.8 kg N, 4.6 kg P and 23.5 kg K (script section 2): about the N in one tonne of wheat grain. A cow is a way of moving fertility, not of making it.

**Measuring the dose.** A 0.15 m3 barrow at an assumed 500 kg per m3 holds about 75 kg; 25 t per hectare is 333 barrows, or 3.3 per 100 m2. Weigh three barrows and write the mean on the cart; re-weigh each season as water content changes.

## 7. Compost

**Mixing for carbon to nitrogen.** For dry brown with C:N b and dry green with C:N g, x kg of brown per kg of green gives a mix of C:N = (x + 1) / (x/b + 1/g). For a target of 27.5 (the middle of Vol 2 Ch 6 section 3's 25 to 30), x = (T/g - 1) / (1 - T/b) (script section 3):

| Brown and green | kg dry brown per kg dry green |
|---|---|
| straw (80) with bedded manure (25) | 0.15 |
| straw (80) with kitchen scraps (17) | 0.94 |
| straw (80) with poultry droppings (8) | 3.71 |
| leaves (60) with fresh grass (20) | 0.69 |

C:N values are the Vol 2 midpoints, [UNVERIFIED]. The "2 to 3 parts brown to 1 green by volume" rule fits scraps and grass but not heavy, wet manure or droppings: use the weight formula, or heat and smell (Vol 2 Ch 6 section 3.8).

**What the book's dose adds up to.** Vol 2 Ch 6 section 3.7 gives 2 to 5 cm a year; at an assumed 600 kg per m3 and 1.5 kg P and 7.5 kg N per tonne, 2 cm is 200 m3 and 120 t per hectare, 900 kg N and 180 kg P; 5 cm is 300 t, 2,250 kg N and 450 kg P (script section 3). A 15 t potato crop removes 8.3 kg P. To replace 8 kg P takes 5.3 t of compost, 8.9 m3, a layer 0.09 cm thick; for 20 kg P (a hungry vegetable crop [UNVERIFIED]), 13.3 t and 0.22 cm. So 2 to 5 cm a year is 9 to 56 times the P replacement. It is a **building rate** for a new garden on Gray Luvisol (which may need it, Vol 2 Ch 6 section 7.10), not a **maintenance rate**. Once built, maintain with 0.1 to 0.5 cm of compost plus the legume rotation and check by trial strip. For a 100 m2 bed, 0.5 cm is 500 L, about 300 kg. Most compost N is slow and does not feed the first crop.

## 8. Legume nitrogen and the rotation balance

**Fixation.** At Swift Current (barley reference, inoculated seed), mean N fixed was faba bean 67 kg per hectare, field pea 54 kg (54 per cent of the crop's N), with grain yield of pea 2.4 t per hectare, lower than earlier studies (second-hand via the A02 fertility draft section 8.5). Saskatchewan quotes wide ranges: alfalfa 114 to 300, sweet clover 5 to 250, field pea 2 to 200 kg per hectare. Soil N above about 34 kg per hectare can delay fixation, and a legume left to set seed moves its N into the seed.

**Peas for grain.** Pea seed at 21 to 24 per cent protein is 3.4 to 3.8 per cent N. At 2.4 t per hectare that is 82 to 92 kg N removed against 54 fixed: net minus 28 to minus 38. At 1.5 t per hectare removal is 51 to 57 and the net is about zero (script section 4); break-even yield is about 1,500 kg per hectare at 3.6 per cent N. A pea crop for grain helps the next crop only because it took less from the soil than a cereal would; return the straw and roots to credit it. For N, use pea as green manure.

**Ley.** A ley ploughed in returns what it fixed: take 80 kg N per hectare as the base (40 low, 120 high, assumed within Vol 2's 50 to 150 [UNVERIFIED]).

**The whole rotation.** Take Vol 2 Ch 6 Plan B (section 6.4): five fields of 1 ha in the order potatoes (manured), barley or oats with clover undersown, clover ley, wheat or rye, peas. Planning yields (assumed, hand-farmed prairie [UNVERIFIED]): potatoes 15 t, barley 2.2, wheat 1.8, peas 1.5, ley hay 3.0. Atmospheric N input 5 kg per hectare per year; losses (leaching, denitrification, ammonia) 20 kg per hectare per year; manure N retained after storage 75 per cent (all assumed). Straw is returned. Three variants (script section 5; kg per hectare of rotation per year; net = in minus out):

| Variant | N in | N out | N net | N net, no loss term | P net | K net |
|---|---|---|---|---|---|---|
| A. 25 t/ha manure on potatoes, ley ploughed in (forage not accounted) | 51.7 | 57.8 | -6.0 | +14.0 | -0.2 | +6.0 |
| B. Closed farm, ley cut for hay, 0.9 cow, 4 t/ha manure | 35.1 | 69.8 | -34.6 | -14.6 | -6.0 | -26.4 |
| C. No animals, ley ploughed in | 31.9 | 57.8 | -25.9 | -5.9 | -5.3 | -20.1 |

N and P match the A02 fertility draft's table (its P for A is minus 0.4, mine minus 0.2); the K column is new here and rests on assumed K values.

Reading the table:

1. Without outside inputs every variant draws down N, P and K from the soil, except A, which imports fertility in manure from forage grown elsewhere.
2. The N deficit depends heavily on the assumed loss term: with no loss at all, C is minus 6 and B minus 15. Treat the N deficit as direction, not magnitude.
3. The closed farm B is worse than animal-free C: the hay is carried off the ley and only part comes back to the potatoes. **The cow is a way of moving fertility, not of making it.**
4. P and K are negative or zero everywhere, and **hay exports K** (B: minus 26).

**The forage gap.** Vol 2 Ch 6 section 4.2 says about one cow per hectare of whole rotation, which for 5 ha is 5 cows. One cow needs about 3.34 t of stored hay a winter (A02 livestock chapter, as cited in the A02 fertility draft). The ley gives 3 t on 1 ha: 0.9 cow; five cows need 5.6 ha of hay (script section 5). At 2 t per hectare the ley carries 0.6 cow, at 4 t, 1.2. The manure of 0.9 cow is 4 t, that is 4 t per hectare on the potato field, not 25. Before you adopt Plan B with animals, solve the feeding capacity: meadow hay, pasture off the rotation, bought feed, or fewer animals and a smaller manure dose (C10 ch 8).

**What closes a deficit.** Variant C's 25.9 kg N per hectare is 130 kg N a year on 5 ha: 24.5 t of average manure, or an extra ley year. Realistic fixes are a larger area with pasture, a green-manure year on half the ground, or accepting lower yields.

## 9. How long can the soil cover a deficit?

Soil N in the plough layer is bulk density times depth times N fraction. At 1.2 t per m3, 15 cm and 0.30 per cent N the stock is 5,400 kg N per hectare (3,300 at 1.1 and 0.20 per cent; 7,800 at 1.3 and 0.40 per cent; all assumed [UNVERIFIED], script section 6). A constant deficit of 30 kg per hectare per year leaves 3,900 kg, 72 per cent, after 50 years; the whole stock lasts 180 years, half of it 90. A deficit of 80 would leave 26 per cent in 50 years. Mineralisation falls with the stock: at 2 per cent a year, from 108 to 78 kg N per hectare per year, a 28 per cent drop in the N the soil supplies. **Rule: a 30 kg per hectare per year deficit costs about a quarter of the soil's N supply in 50 years.** Intensive gardens show it in a few seasons (Vol 2 Ch 6 section 5.9).

**Phosphorus is faster.** With an assumed plant-available pool of 30 to 60 kg P per hectare [UNVERIFIED] and a removal of 5.3 kg per hectare per year (Variant C) the pool lasts 5.7 to 11 years; at Variant B's 6.0 kg, 5 to 10 years. P has no legume; it needs bone, manure or an outside source. This is why Vol 2 Ch 6 puts bone first.

## 10. Bone, wood ash and lime

**Bone phosphorus.** Pure hydroxyapatite is 18.5 per cent P (script section 7), so bone ash at 17 to 18 per cent is at the mineral's ceiling; take 13 to 17 per cent as realistic [lower figure UNVERIFIED]. A 500 kg cow with a skeleton of 10 to 14 per cent of live weight and ash at 25 to 35 per cent of that fresh weight (assumed) gives 12.5 to 24.5 kg ash and 1.6 to 4.2 kg P, mid-estimate 2.7 kg: about one twelfth of a year's removal on 5 ha. The bones of all a household's animals do not replace what its crops take. The garden dose of Vol 2 Ch 6 section 5.4, 25 to 50 g ash per m2 every 3 years at 17 per cent P, is 14 to 28 kg P per hectare per year: a replacement or building rate for a garden (a vegetable crop removes perhaps 8 to 20 kg), not a field rate. The field rate of 100 to 200 kg bone meal per hectare every 3 to 5 years at 12 per cent P is 2.4 to 8 kg P per hectare per year. On alkaline soil bone dissolves slowly; band it in the planting hole.

**Wood ash for potassium.** Hardwood ash at 20 to 50 kg K per tonne, 100 to 200 g per m2 (1 to 2 t per hectare), returns 20 to 100 kg K per hectare, **only on acid soil below pH about 6.5**, never on potatoes (scab) or alkaline chernozem, and no more often than every 2 to 3 years (Vol 2 Ch 6 section 5.5). Ash is strongly liming (below).

**Lime for acid Gray Luvisol.** Vol 2 Ch 6 section 5.6: start at about 200 to 300 g per m2 of ground limestone for pH 5 to 5.5, mixed into the top 10 to 15 cm 2 to 4 months before planting, re-test the next year [approximate; verify by trial]. That is 2 to 3 t per hectare, 20 to 30 kg on a 100 m2 bed (script section 8). The top 15 cm of a hectare weighs about 1,800 t at 1.2 t per m3, so 2.5 t of lime is only 0.14 per cent of its mass: it must be mixed in finely and thoroughly. Burnt lime (quicklime, CaO) neutralises 1 kg of limestone with 0.56 kg; slaked lime (Ca(OH)2) with 0.74 kg (stoichiometry, script section 8); both are caustic. Wood ash substitutes only at an assumed 25 to 50 per cent of limestone's neutralising value [UNVERIFIED], so 100 to 200 g per m2 of ash is about 25 to 100 g of limestone-equivalent. Never lime or ash alkaline soil: over-liming locks up iron, manganese and zinc. Test topsoil and subsoil pH first (section 4); confirm with a trial strip.

## 11. Salt checks

The A02 tests give a white crust and ring growth (Vol 2 Ch 6 section 2.8) as signs of salt; they cannot give a concentration. Two checks add arithmetic.

**Mass balance.** Irrigation water carries salt: 1,000 mg per L (1,000 g per m3) applied as 300 mm adds 300 g per m2, 3,000 kg per hectare; 500 mg per L at 100 mm adds 50 g per m2 (script section 9) [water salinities assumed]. If water leaves by evaporation and crops, salt stays. The soil water concentrates by the ratio of applied depth to drainage depth, so keeping that factor below about 3 needs about a third of applied water to drain below the roots [UNVERIFIED].

**Manure salt.** The Manitoba samples had electrical conductivity from 1.7 to 18.7 (units not stated in the A02 draft's extract); the authors warn of build-up on borderline saline soils in dry settings. No conversion was attempted.

**Remedies** (Vol 2 Ch 6 section 5.7, rates unknown without a source): salt-tolerant perennial grasses, sweet clover and barley; improve drainage; do not irrigate with salty water; gypsum where it can be found, trial on a small patch; deep digging that brings in calcareous subsoil; heavy mulch; accept that some spots stay grass. **Stop manure on a crusted field.**

## 12. Testing on your own land: the field card and the trial strip

**The field card** (copy of the A02 fertility draft's record sheet, ch 7 section 8's discipline). For each field and year record: crop, yield in kg; removal N, P, K from section 5; additions (manure barrows times weight times section 6 values; compost m3; ash and bone kg; legume ley type, area, plough-down date); balance; trial strip result; remarks. Keep a running three-year total. Copy the card by hand into two notebooks in different buildings. Replace the assumed removal values with your own after three seasons.

**The trial strip.** Mark two adjacent strips 1 m by 10 m on uniform ground. Dose one; leave the other untreated. Same crop and sowing date. At harvest cut and weigh a fixed length (5 m of row) of each. Repeat in two places. How much difference can you trust? If plot-to-plot scatter is a coefficient of variation CV (assumed 10 to 25 per cent [UNVERIFIED]), the standard error of a paired difference is CV times the square root of 2/n for n pairs, and a difference needs to exceed about twice that (script section 10):

| CV | n = 1 | n = 2 | n = 4 | n = 8 |
|---|---|---|---|---|
| 10 per cent | 28 per cent | 20 per cent | 14 per cent | 10 per cent |
| 15 per cent | 42 per cent | 30 per cent | 21 per cent | 15 per cent |
| 25 per cent | 71 per cent | 50 per cent | 35 per cent | 25 per cent |

So the A02 draft's rule that a difference under about 10 per cent is within the scatter holds only for good ground with about eight pairs. A single strip pair on uneven ground shows only large effects: repeat across seasons. **Nodule check:** at flowering slice a nodule; pink or red inside is working (Vol 2 Ch 6 section 5.1). **Manure sample:** 10 forkfuls from different depths, mixed and dried to constant weight.

## 13. Steps for a fertility year

1. **Winter.** Count animals, weigh or count barrows, record and cover the heap (packed floor, sump of wet straw, 30 m from wells).
2. **Early spring.** Squeeze test; spread overwintered manure on the potato field and work it in within a day to cut ammonia loss.
3. **Sowing.** Inoculate peas, faba and clover from the roots of the same group; undersow clover in the cereal before next year's ley.
4. **Summer.** Mark trial strips; note leaf colour; cut ley hay at flowering or plough in at mid to late flowering.
5. **Harvest.** Weigh yields, compute removal, enter it, return straw.
6. **Autumn.** Burn and crush bones, spread at the section 10 dose; sow fall rye after legumes.
7. **After freeze-up.** Compare the year's balance with plan; adjust animals, ley area or dose; file the card.

## 14. Variants, failure modes and quick reference

**Variants.** *Standard:* yield records, per-field removal, own manure samples, a trial strip per new dose. *Constrained:* no scale or lab; return all straw, count barrows, manure to potatoes only, clover and pea for N, bone for P. *Emergency (new land):* take the whole crop two years and record yield; if year two is under about two thirds of year one with small weeds, suspect low N [UNVERIFIED] and put every load on the best strip. *Last resort:* peas or faba as green manure on half the ground, cereal on the rest, swapping yearly; compost all dung and weeds; bury bones 30 cm under potatoes.

| Failure | Cause | Remedy |
|---|---|---|
| Potatoes poor after manure | strawy manure tied up N, or thin dose | rotted manure; legume residue; trial strip |
| Plants burnt or stunted | fresh poultry droppings, heavy fresh manure | compost, or a quarter rate |
| Yields slide over 3 to 5 years | removal exceeds inputs | balance sheet; ley, manure, bone; keep straw home |
| Not enough hay for planned cows | ley too small | fewer cows; add pasture or meadow; cut the manure dose |
| P builds up under heavy manure | N-based dosing | dose by P removal, every 2 to 4 years |
| Salt crust | salty manure or water | stop manure; perennial grass; gypsum trial |

| Item | Rule or figure |
|---|---|
| Removal | yield times concentration; wheat 22.5 N, 3.5 P, 4.5 K per t |
| Manure first-year N | 32 to 36 per cent of total; plan 32 per cent |
| Manure by P, not N | 8 t per ha replaces a potato crop's P |
| Compost maintenance | 0.1 to 0.5 cm, not 2 to 5 cm |
| Pea for grain | net N about zero at 1.5 t per ha; negative above |
| Plan B closed farm | 0.9 cow, not 5; N, P and K all negative |
| 30 kg N per ha deficit | quarter of soil N supply in 50 years |
| Limestone, acid soil | 200 to 300 g per m2, 2 to 4 months ahead |
| Ash | acid soil only; never potatoes |
| Trial strip | 1 m by 10 m pairs; 8 pairs to see 10 per cent |

Figures: D06-F53 the pipe: removal and return arrows for one field; F54 removal bars for crops in section 5; F55 manure dose by N against P (section 6); F56 compost thickness against P replacement (section 7); F57 pea net N against yield (section 8); F58 Plan B balance by variant; F59 years of soil N and P against deficit (section 9); F60 trial strip layout and detectable difference table.

## 15. Sources and [UNVERIFIED] items

Sources:

- The A02 fertility draft (`development/A02/A02-ch-soil-fertility-manure-legume-nitrogen-and-phosphorus-budget-20261204T210000Z.md`), sections 2, 5, 8.1 to 8.10, 11 to 14, 17 (correction flags C-A02-30 to C-A02-35). Its own external sources, read there and not here: the Manitoba solid beef manure characterisation (Loro, 2005); a Canadian Agronomist summary of Hossain et al. 2017 (pulse fixation); Government of Saskatchewan green-manuring guidance. Its search-excerpt-only items were not used.
- `central-alberta-library/v02-c06-soil-permaculture.md` sections 1, 2, 3, 4, 5.1 to 5.9, 6.4; C10 ch 3 section 7 (`manuscript/C10/ch03-land-seed-and-nitrogen-budget.md`).
- D06 ch 7 (seed rule, register discipline).
- Arithmetic: `manuscript/D06/calc/ch08_calc.py`, `ch08_calc.out.txt`. Results for rotation N and P match the A02 draft's script within rounding (A: P minus 0.2 against its minus 0.4); K is new.
- No external source was opened in this run; no web lookup was made.

**[UNVERIFIED] items for the verifier task:** (1) all per-tonne concentrations (Vol 2 Ch 6 section 5.9, plus or minus 50 per cent), including the barley, pea and straw values; (2) the Manitoba manure figures and the availability formula discrepancy, as second-hand; (3) the Swift Current and Saskatchewan fixation figures, second-hand; (4) planning yields, the 5 kg deposition, 20 kg loss, 75 per cent manure retention, and ley N of 40, 80, 120; (5) 3.34 t hay per cow; (6) soil bulk density, depth, N fraction, and the 30 to 60 kg P pool; (7) skeleton and ash fractions and the 13 per cent ash P; (8) compost density 600 kg per m3, compost N and P per tonne, C:N midpoints; (9) the limestone rates, the ash neutralising value of 25 to 50 per cent, and the liming depth; (10) water salinities and the leaching fraction of one third; (11) the CV of 10 to 25 per cent; (12) barrow weight 500 kg per m3; (13) protein-to-N factors 5.7 and 6.25; (14) the 20 kg P of a vegetable crop; (15) the C:N 20 tie-up threshold and the emergency two-thirds rule.

Chapter status: complete draft, written 2026-12-05. Not specialist-reviewed.
