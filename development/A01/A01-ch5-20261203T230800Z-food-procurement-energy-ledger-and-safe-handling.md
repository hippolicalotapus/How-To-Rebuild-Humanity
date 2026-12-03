# A01 Chapter 5 development increment — Getting and keeping food: energy ledger, protein limit, snare and net sizing, fish and meat yields, cooling a carcass, pemmican and sap fuel, safe-handling numbers

> **NOT SPECIALIST-REVIEWED. NOT MEDICALLY REVIEWED. NOT PHYSICALLY TESTED.**
> Verification label: **Draft; Calculation-checked by the author only; Source-supported at excerpt level for the items marked SRC in section 19.** Arithmetic is in `review/calc/a01_food_procurement_checks.py` (output `review/calc/a01_food_procurement_checks.out.txt`, 0 failures). Food values come from the Canadian Nutrient File (Health Canada); cooking temperatures and the fiddlehead rule from Health Canada pages; chronic wasting disease handling from Alberta government pages. All of these were read as search excerpts on 2026-12-03, not as full documents. Catch rates, walking costs, meat thermal properties and every figure marked ASSUMED are the author's planning values and have not been measured. Plant and mushroom identification is **not** taught here: use the original chapter's lists, a local field guide and a person who knows the plants.

This supplements, and does not replace, original Vol 1 Chapter 5 (Foraging, Hunting, Trapping and Fishing), which is retained unchanged. Section numbers written "O§" refer to that chapter. Where this increment and a trained local hunter, trapper, fish-and-game officer or food-safety authority disagree, follow them.

Companion chapters: first aid and trauma (A01 Ch4 increment, file `A01-ch4-20261203T212400Z`), firewood and fuel budget (A01 Ch3, file `A01-ch3-20261203T201012Z`), threat assessment and 72-hour plan (A01 Ch1 increment, file `A01-ch1-20261203T223000Z`), water and sanitation (A01 water increments).

---

## 1. Purpose

The original chapter says what to hunt, how to set a snare, how to dress a deer and how to dry meat. It gives a ledger and a few worked examples, but it leaves open questions that decide whether a group eats through the winter: *how many snares?* *How many kills?* *Why can I eat all day and still weaken?* *How long can a carcass sit?* *What does a drying rack need to hold?* *What does a litre of syrup cost in wood?* This increment supplies: (a) a food ledger and ration rule, with the original's own worked example re-checked (section 9.1); (b) the protein limit as a percentage of energy rather than a fixed gram figure, with a lean-meat ceiling (9.2); (c) the energy in a hare, corrected against Health Canada data (9.3); (d) snare-line sizing and break-even catch rate (9.4); (e) fish yields from moisture and what lean fish alone cannot do (9.5); (f) strips, racks and drying water (9.6); (g) pemmican arithmetic and the fat bottleneck (9.7); (h) how many hours a thick cut takes to cool (9.8); (i) sap-syrup fuel cost and berry budgets (9.9, 9.10); (j) a gill-net mesh rule (9.11); (k) the safe-temperature, fiddlehead and wild-game handling numbers that have a source (9.12); (l) four operating conditions, paper forms and drills.

## 2. Principles

1. **Count first.** You cannot ration, plan or hunt sensibly without a ledger of kilocalories in hand and kilocalories needed (9.1). Do it on day 1 and every Sunday.
2. **Energy return decides what you do.** A method that returns less food energy than it costs in walking, cutting and fuel is a loss, however clever. Snare lines and set lines return 5 to 10 times their cost (9.4); fire-drying meat or boiling sap returns a fraction of the fuel it burns (9.6, 9.9).
3. **Protein is not the same as food.** Lean meat and lean fish are 75 to 90 % protein by energy. A human can use only about 30 to 35 % of daily energy as protein safely (O§5.9). So lean meat can fill at most about 40 % of the day; fat and starch must fill the rest (9.2, Figure F17).
4. **Fat is the scarce resource.** It is needed to eat lean meat, to make pemmican, to light and to waterproof. Count rendered fat as a stock item in its own right (9.7).
5. **Heat and time spoil meat, so remove heat early.** A thick bone-in quarter holds its heat for a day in near-freezing air; in air at 4 °C or above the core never cools below 4 °C (9.8, Figure F15). Bone out, cut thin, split the carcass, get it into cold, or dry it.
6. **Cook it.** Cooking to the stated temperatures (9.12) is the control for most parasites and bacteria in wild meat and fish. Freezing, drying and smoking are not substitutes for cooking in this setting.
7. **Do not take the whole stock.** Leave half the width of a stream, rest a trap line after two to three weeks, take part of a clutch (O§5.0, 5.20).
8. **A plant you cannot name is a plant you do not eat.** No arithmetic in this chapter overrides O§5.2.
9. **Numbers are planning aids.** Catch rates, yields and cooling times vary by animal, season and weather. Measure your own after two weeks and replace the planning values with your own.

## 3. Prerequisites

Read O§5.0 to 5.9 and 5.16 to 5.24, and A01 Ch3 (fuel) and Ch4 (first aid for cuts and for poisoning). Be able to keep a written log (A01 Ch1 s17 forms). Know how to sharpen and safely use a knife. Know the deadly-plant table (O§5.2.2) well enough to name each entry without looking. Arithmetic: multiplication, division, percentages. Water must already be safe to drink and to cook with (A01 water increments).

## 4. Materials, tools and how to make them

### 4.1 Standard conditions (manufactured items, stored food in reach)
Knives and stones, snare wire (about 1 mm brass or soft steel), fishing line, hooks and weights, gill net or seine of known mesh, folding saw, game bags, scale, food thermometer (range at least 0 to 100 °C), notebook, salt, large pots, drying racks with cloth or screen.

### 4.2 Resource-constrained (some items; substitute the rest)
| Need | Substitute | Note |
|---|---|---|
| Snare wire | Picture wire, soft fence wire, strands of bicycle brake cable (separate the strands), braided fishing leader; thin cord as a last fallback | Anneal brittle wire gently in a fire; nylon cord can be chewed through (O§5.4.1) |
| Hooks | Safety pins bent to a J and filed to a point; thorn lashed to a shank; gorge hook (O§5.3.3 B) | Hooks inside a fish are a hazard when cleaning: feel before cutting |
| Net | Garden or hockey-goal netting, knotted parachute-cord inner strands, salvaged gill net from boats and cabins | Measure the mesh with a ruler (9.11) |
| Scale | A balance beam from a pole with a known weight, a spring balance from a luggage scale, or count items (strips, hares) | Used for rations: record kg or count, not guesses |
| Food thermometer | Boil the meat in water (100 °C at sea level; about 93 to 95 °C at 1,500 to 3,000 m) and judge by juices running clear, firm flesh and opaque fish | A thermometer is far better: the figure is a temperature in the thickest part |
| Drying rack | Poplar or willow poles lashed in a frame, strips hung over a rail on cord; cloth screens against flies | Rack size from 9.6 |

### 4.3 Emergency tools (made on the spot)
- *Skinning and boning knife from a broken blade, glass edge or sharpened can lid*: wrap the handle, keep the cutting hand behind the edge. Cuts from improvised blades are a first-aid problem (A01 Ch4); sharp clean cuts are worse for hands that are cold and wet.
- *Fish funnel trap from a 2 L bottle* (O§5.3.3 D). *Ice spud* from a bar or chisel lashed to a pole (see B01 Ch1 for ice thickness and load).
- *Stone-boiling*: only dry, dense, non-porous stones; never river or lake stones (O§5.6.4).

### 4.4 Last-resort conditions
Starvation conditions: if the ledger shows under 25 % of need (9.1) and no large source is within reach, the order of use is stored food first, then fish and passive snares, then large game only with a processing plan, then foods in the "learn before eating" list only if a person who knows them is present. The universal edibility test (O§5.2.4) is **not** reliable, can kill, and is not endorsed here. Never eat unknown mushrooms.

## 5. Substitutions that must not be made
- Unknown plant for a known one; "animals eat it so I can" (O§5.10).
- Raw or lightly cooked meat or fish because fuel is short: fuel for cooking has priority over fuel for drying (A01 Ch3, fuel budget).
- Spruce, pine or other resinous wood for smoking (O§5.7.1).
- Airtight packing of lightly smoked or salted fish or meat (botulism, O§5.7.2).
- River or lake stones for stone-boiling.
- A fixed "300 g protein" limit for a small person on a small ration: use the percentage rule (9.2).
- Treated seed grain, mouldy or ergot-bearing grain, green potatoes, the sick or found-dead animal (O§5.16, 5.17).

## 6. Steps

### 6.1 Day 1 and every Sunday: count (ties to Figure F14 and form 17.1)
1. List every food item with its mass or count.
2. Convert to kilocalories with the table in 9.1 (grain 3,400 to 3,600 kcal/kg, dried meat 2,500 to 3,500 in the original (Health Canada lists dried moose at 3,750), rendered fat about 8,000 to 9,000, dried fish 2,500 to 3,000; the original's order-of-magnitude values are kept for grain, fat and fish).
3. Need = people × daily kcal × days to the next harvest or reliable source. Use the actual activity: 2,500 for light work; 3,000 to 4,000 for heavy work or deep cold (O Daily calorie targets).
4. Percentage of need = stock ÷ need. Days at full ration = stock ÷ (people × daily kcal).
5. Apply the rationing rule (9.1) and decide the week's targets.

### 6.2 Setting a snare line (Figure F16, form 17.2)
1. Walk the area and mark active runs (O§5.4.2). Draw a loop route that you can walk in about 1.5 to 2.5 hours. Flag each set.
2. Cut 60 to 80 cm of soft wire per snare. Make a running noose with a loop 10 to 12 cm across, bottom of the loop 10 to 12 cm above the snow or ground, anchor to a stake or sapling (the original's passes give 10 to 12 cm and 12 to 15 cm for the loop; these differ, so start at the smaller and adjust to the tracks).
3. Funnel the run with guide sticks. Keep sets at least 100 m from camp and paths.
4. Space sets 20 to 50 m on good runs. Size the line with 9.4: for four people wanting 40 % of their energy from hare, plan 25 to 50 snares.
5. Check at dawn, and again at dusk if you can. Kill quickly and humanely. Record catch per snare-night; replace the planning rate with your measured rate after 14 days.
6. Rest the line for about a month after two to three weeks.

### 6.3 Setting lines and nets
Follow O§5.3.3. Add: measure the net mesh and use 9.11; lift nets at dawn; record fish per net-night. Leave at least half of a stream width open.

### 6.4 After a large kill (ties to Figure F15)
1. Gut within 30 to 60 minutes (O§5.6.3). Wear gloves. Do not cut through the brain, spinal cord or backbone (9.12).
2. Remove heat now: open the chest, split or quarter, **bone out thick parts**, hang strips or small pieces in shade and wind, or put them into snow in a roofed, animal-proof cache. Use Figure F15: a 25 to 30 cm bone-in quarter in 0 °C still air still needs 29 to 39 hours to cool its core to 4 °C, so thick pieces are not "cooled" by hanging overnight.
3. Cut strips 6 mm thick for drying (O§5.7.1; 9.6). Cook a meal of fresh meat the same day.
4. Move offal and waste 100 m or more downwind (O§5.6.5, 5.19).
5. Enter everything in the ledger (6.1).

### 6.5 Plants
Follow O§5.2 and O§5.17.1. Add only these checks: (a) two-person identification before eating a new plant; (b) cook fiddleheads 15 minutes in plenty of boiling water (or steam 10 to 12 minutes) and discard the water (9.12); (c) do not harvest cattails or other water plants from ditches, sewage lagoons, wellsites or runoff ponds (O§5.18).

## 7. Drawings
- **A01-F14** food ledger bar and gap for the original's worked example (`development/illustrations/A01/A01-F14-food-ledger-gap.svg`).
- **A01-F15** hours for the core of a thick cut to cool from 38 °C to 4 °C against thickness and air temperature (`A01-F15-carcass-core-cooling-time.svg`).
- **A01-F16** hare snare set, side view and plan, dimensions from the original (`A01-F16-hare-snare-set-geometry.svg`).
- **A01-F17** share of a 2,500 kcal day that is protein, against lean-meat fraction (`A01-F17-lean-meat-protein-share.svg`).
Each is monochrome and labelled for print. The figures show a day's lean-meat energy only: the rest of the day (fat and starch) is not drawn in F17.

## 8. Measurements
| Quantity | Tool | Practice |
|---|---|---|
| Food mass | Beam or spring balance, or counted units | Weigh a sample (10 strips, one hare) once and multiply |
| Internal temperature | Food thermometer, thickest part, not touching bone | Wait until the reading stops rising |
| Net mesh, stretched | Ruler: pull the mesh flat, measure knot to opposite knot | Mean of 10 meshes |
| Snare height and loop | Ruler or a hand-width gauge (a stick with notches at 10 and 12 cm) | Recheck after snowfall |
| Strip thickness | A notched stick at 6 mm | Cut a trial strip and compare |
| Air temperature | Thermometer in shade, 1.5 m above ground | Read at dawn and mid-afternoon |

## 9. Formulas, worked examples and tables

All numbers below are reproduced by `review/calc/a01_food_procurement_checks.py`. SRC = read from the named source; ORIG = from the original chapter; ASSUMED = author planning value.

### 9.1 Food ledger, days of food, rationing (T1 to T3, Figure F14)

Need = P × k × D (people × kcal per person-day × days). Percentage of need = stock ÷ need. Days at ration fraction r = stock ÷ (P × k × r).

**Worked example (the original's own, O§5.22):** 6 adults × 2,500 × 120 days = 1,800,000 kcal. Stock: 80 kg wheat × 3,500 = 280,000; 20 kg dried meat × 3,000 = 60,000; 10 kg fat × 8,500 = 85,000; 15 kg dried fish × 2,750 = 41,250 (the original rounds to 40,000). Total 466,250 kcal = 25.9 % of need; gap 1,333,750 kcal.

**Check of "roughly 4 moose-sized kills".** At the original table's 200,000 kcal per moose the gap needs 6.7 moose. Using the Canadian Nutrient File value for raw moose (124 kcal/100 g, SRC) and the original's 150 to 250 kg edible, one moose is 186,000 to 310,000 kcal (mid 248,000), so the gap needs 4.3 to 7.2 moose (5.4 at the midpoint). "Roughly 4" holds only if every kill is a 250 kg moose; at the original table's own value it is 6.7 (correction C-A01-FP-1).

**First-winter target (O§5.16.3).** 2,500 × 180 = 450,000 kcal per adult. At 3,000, 3,500 and 4,000 kcal/day the target is 540,000, 630,000 and 720,000 kcal (1.2, 1.4 and 1.6 times). The original's own table gives 3,000 to 4,000 for heavy labour or winter cold, so a group doing heavy work in deep cold should plan with the larger figure (C-A01-FP-5).

**Days of food, same stock, 6 adults at 2,500:** 31.1 days at a full ration; 41.4 days at 75 % (1,875 kcal each); 56.5 days at 55 %. A ration of 1,875 kcal is below the original's heavy-labour band, so reduced rations must come with reduced work (and with the highest priority for children, the pregnant and the sick, as the original says).

**Rule used here:** if stock < 70 % of need to the next dependable harvest, start the 75 % ration at once, and put the extra hunting time into the highest-return method (9.4, 9.5).

### 9.2 Protein limit as a percentage (T4 to T6, Figure F17)

Energy: protein 4 kcal/g, fat 9 kcal/g, carbohydrate 4 kcal/g (general Atwater factors, ASSUMED). Protein cap fraction c = 0.30 to 0.35 of daily energy (ORIG O§5.9, 5.18).

Grams of protein at the cap = c × daily kcal ÷ 4:

| Daily kcal | 30 % cap | 35 % cap | "300 g" as % of energy |
|---|---|---|---|
| 2,000 | 150 g | 175 g | 60 % |
| 2,500 | 188 g | 219 g | 48 % |
| 3,000 | 225 g | 262 g | 40 % |
| 4,000 | 300 g | 350 g | 30 % |

The original's "no more than about 300 g a day" is therefore at the cap only for 4,000 kcal/day and is far above it for a small ration (C-A01-FP-3). Use the percentage.

**Lean meat ceiling.** Lean moose raw (SRC): protein 22 g, fat 3 g per 100 g, so 88 of its 115 kcal (77 %) are protein. Lean wild rabbit raw (SRC): protein 21.5 g, fat 1.05 g, so 90 % of its energy is protein. The largest share of the day that such meat can supply while keeping protein at or under the cap is c ÷ (protein share of the meat):

- lean moose: 0.35 ÷ 0.765 = 46 % (0.30 ÷ 0.765 = 39 %);
- lean rabbit or hare: 0.35 ÷ 0.90 = 39 % (0.30 ÷ 0.90 = 33 %).

**Worked example, 2,500 kcal day, lean moose-type meat:** if lean meat is 40 % of the day (1,000 kcal = 0.81 kg of meat), protein is 191 g, or 31 % of the day's energy; the other 1,500 kcal must be fat and starch (167 g if all fat). At 60 % lean meat, protein is 46 %; at 100 %, 77 %. **Working rule: no more than about 40 % of calories from lean meat or lean fish; the rest from fat, grain, tubers, berries, marrow, brains and fat fish.** If headache, nausea, diarrhoea or hunger-despite-eating appear on a lean diet, add fat and starch at once (O§5.18).

### 9.3 Energy in a hare (T4)

The original table gives snowshoe hare 0.7 to 1 kg edible with about 1,000 to 1,200 kcal. The only Health Canada record for a comparable animal is "Game meat, native, rabbit, wild, raw": moisture 75.5 g, protein 21.5 g, fat 1.05 g per 100 g, listed energy 64 kcal/100 g (SRC). The listed energy is lower than the record's own macronutrients give (4 × 21.5 + 9 × 1.05 = 95.5 kcal/100 g), so the record is not internally consistent. Both readings are well below the original:

| Basis | kcal per 100 g | Hare of 0.7 kg | 0.85 kg | 1.0 kg |
|---|---|---|---|---|
| CNF listed energy | 64 | 448 | 544 | 640 |
| CNF macronutrients (Atwater) | 95.5 | 668 | 811 | 954 |
| Original table (implied: 1,000 to 1,200 kcal for 0.7 to 1 kg) | about 100 to 170 | 1,000 | 1,000 to 1,200 | 1,200 |

Use the Atwater column for planning (811 kcal for a 0.85 kg hare) and 544 as a pessimistic case. A person then needs 3.1 hares a day at 2,500 kcal (Atwater) or 4.6 (listed), against the original's 2 to 3. Snowshoe hare is not wild rabbit (the nearest record), and the weights are the original's: **unverified for Alberta snowshoe hare** (C-A01-FP-2).

### 9.4 Snare line sizing and energy return (T7, T8, Figure F16)

Hares per day = people × 2,500 × share ÷ H, with H = 811 kcal (Atwater, 0.85 kg).
Snares needed = hares per day × s, where s = snare-nights per hare (original: 5 to 10; ASSUMED, no trapper's manual read).
Loop time = N × spacing ÷ speed + N × handling time. ASSUMED: spacing 30 m, 2 km/h through snow, 2 min per snare, 315 kcal/h (4.5 MET × 70 kg).

| People | Hare share of energy | s | Hares/day | Snares | Check loop | Cost (kcal) | Gain (kcal) | Gain ÷ cost |
|---|---|---|---|---|---|---|---|---|
| 4 | 25 % | 5 | 3.1 | 15 | 0.7 h | 235 | 2,500 | 10.7 |
| 4 | 25 % | 10 | 3.1 | 31 | 1.5 h | 469 | 2,500 | 5.3 |
| 4 | 40 % | 5 | 4.9 | 25 | 1.2 h | 375 | 4,000 | 10.7 |
| 4 | 40 % | 10 | 4.9 | 49 | 2.4 h | 751 | 4,000 | 5.3 |
| 6 | 40 % | 10 | 7.4 | 74 | 3.6 h | 1,126 | 6,000 | 5.3 |

**Break-even.** A 30-snare line walked twice a day costs about 914 kcal, which needs 1.13 hares a day: 0.038 hares per snare-night, or 1 hare per 27 snare-nights. The original's expected rate (1 per 5 to 10, i.e. 0.10 to 0.20) is 2.6 to 5.3 times that. If your measured rate falls near 1 in 27, the line is not paying: move it, or rest it. Remember that hare is a lean food (9.2) and that hare numbers cycle on about 8 to 11 years (O§5.4.2).

**Worked example.** Four people, hare 40 % of energy, 10 snare-nights per hare: 4 × 2,500 × 0.40 ÷ 811 = 4.93 hares a day; 49 snares; a check loop of 49 × 30 m ÷ 2 km/h = 0.74 h walking plus 49 × 2 min = 1.63 h handling, 2.4 h in all.

### 9.5 Fish: yields from moisture; lean fish is lean meat (T10)

From the Canadian Nutrient File (SRC): raw northern pike moisture 78.5 %, lake whitefish 75.5 %, walleye 79.3 % (protein 19.1 g/100 g); "total refuse" for the whole raw fish is 65 %, so the fillet is 35 % of the whole fish. Dried whitefish moisture is 15 %.

Dried yield per kg of fresh material = (1 − moisture_raw) × (fraction kept) ÷ (1 − moisture_dried):

| Fish | Dried per kg whole fish | Whole fish per kg dried | Dried per kg fillet | Fillet per kg dried |
|---|---|---|---|---|
| Pike | 0.089 kg | 11.3 | 0.253 kg | 4.0 |
| Whitefish | 0.101 kg | 9.9 | 0.288 kg | 3.5 |
| Walleye | 0.085 kg | 11.7 | 0.243 kg | 4.1 |

The original (O§5.21) says "4 to 5 kg fresh makes about 1 kg dried". That matches **fillet weight** (3.5 to 4.1 ideal, plus trimming and salt loss); on **whole fish** the ratio is 10 to 12 to 1. Say which you mean (C-A01-FP-4).

**Lean fish alone.** Walleye fillet energy is about 87 kcal/100 g (protein 19.14 g read; fat 1.2 g ASSUMED), 88 % from protein. One person on 2,500 kcal of lean fish would eat 2.9 kg of fillet (8.2 kg of whole fish) and about 548 g of protein a day: far past the cap in 9.2. Pike, walleye and suckers need fat and starch with them; whitefish and lake trout are fattier and better as the main fish (O§5.3.1).

### 9.6 Jerky strips, racks and drying water (T11)

Strip 6 × 30 × 300 mm at 1,050 kg/m³ is 57 g, so 15 kg of fresh meat is 265 strips. At 20 mm pitch on a rail: 5.3 m in one row, or 1.8 m on each of three rails. Moose raw is 73 % moisture and Health Canada's dried moose is 8 % (SRC): 15 kg fresh makes 4.40 kg dried (3.41 : 1) and removes 10.6 kg of water.

**Fire versus sun.** Evaporating 10.6 kg takes about 25 MJ (latent heat 2.4 MJ/kg with warming, rounded). A smoke fire that puts 10 % to 25 % of its heat into the meat (ASSUMED) uses 18 to 7 kg of wood at 14.3 MJ/kg (A01 Ch3). So use sun, wind and a low smoke only to finish and to keep flies off; dry thin, not hot, so the surface does not harden (case-hardening, O§5.7.6). The original's pasteurise-then-dry rule (heat the **meat** to 74 °C, O§5.18) still applies to wild-game jerky.

### 9.7 Pemmican arithmetic and the fat bottleneck (T12)

Dried moose (SRC: 375 kcal/100 g, protein 79.5 g, fat 4.7 g, moisture 8 %) mixed 1 : 1 by weight with rendered fat (ASSUMED 8,800 kcal/kg):

- energy = 0.5 × 3,750 + 0.5 × 8,800 = **6,275 kcal/kg**;
- protein = 0.5 × 795 = 398 g/kg = **25 % of energy**, inside the 30 to 35 % cap, so pemmican is a safe lean-meat food;
- a person on 2,500 kcal uses 0.40 kg a day, **72 kg for 180 days**;
- fresh lean meat per kg pemmican = 0.5 × (1 − 0.08) ÷ (1 − 0.73) = 1.70 kg; fat 0.50 kg. For 72 kg: **122 kg fresh lean meat and 36 kg rendered fat per adult**.

**Fat bottleneck.** One deer with 30 kg of lean (ASSUMED) makes 17.6 kg of pemmican but needs 8.8 kg of rendered fat; a wild deer carries perhaps 2 to 4 kg (ASSUMED, unverified). So the fat comes from other animals (beaver, bear, waterfowl, fatty fish, tallow from feral cattle). **Count rendered fat in the ledger as a separate line and do not plan a pemmican store without it.**

### 9.8 Cooling a thick cut (T15, Figure F15)

Model: a bone-in cut as an infinite cylinder of diameter D, core initially 38 °C, in air at T∞ with surface coefficient h (10 W/m²K still air, 25 breezy; ASSUMED). Meat k = 0.48 W/mK, ρ = 1,060 kg/m³, c = 3,500 J/kgK, so α = 1.29 × 10⁻⁷ m²/s (all ASSUMED). One-term series: θ = (T_core − T∞)/(38 − T∞) = C₁ exp(−ζ₁² αt/R²), so

t = R² ÷ (α ζ₁²) × ln(C₁ ÷ θ),

with ζ₁ from ζ J₁(ζ)/J₀(ζ) = Bi = hR/k. The script checks the series against an explicit finite-difference solution (13.86 h against 13.93 h for D = 15 cm, 0 °C, h = 10) and the two agree to 0.5 %.

Hours for the core to reach 4 °C:

| D (cm) | −10 °C, h 10 | 0 °C, h 10 | 2 °C, h 10 | 0 °C, h 25 |
|---|---|---|---|---|
| 10 | 4.7 | 8.1 | 10.2 | 4.7 |
| 15 | 8.2 | 13.9 | 17.4 | 8.8 |
| 20 | 12.5 | 20.9 | 26.1 | 14.2 |
| 25 | 17.6 | 29.1 | 36.3 | 20.9 |
| 30 | 23.5 | 38.6 | 48.0 | 28.8 |

Air at or above 4 °C: the core never reaches 4 °C. **Reading:** a 25 to 30 cm bone-in hind quarter in near-freezing still air needs a day or more; in warm air it never cools. This is the arithmetic behind "bone out, cut thin, get it cold or dry it now" and behind bone-sour meat in warm weather (O§5.23). The model ignores the bone, fat cover, ends and wind-stripped hair or hide; a hide left on slows cooling. **A cooling time is not a hold time**: the food-safety danger zone is 4 to 60 °C (recorded by X4 for A10; Health Canada) and meat does not become safe by passing through it slowly.

### 9.9 Sap syrup: fuel cost (T13)

Sap-to-syrup ratio r (maple or box-elder about 40 : 1, birch about 100 : 1; ORIG). Heat per kg syrup = (r − 1) × 2.257 MJ (latent heat of water) + r × 4.186 × 98 K ÷ 1000 (warm sap from 2 °C to 100 °C): 104 MJ at 40 : 1, 264 MJ at 100 : 1. Wood at 14.3 MJ/kg net (A01 Ch3), an open pan at 15 % to 30 % (ASSUMED): **24 to 49 kg of wood per kg of maple syrup; 62 to 123 kg per kg of birch syrup.** One kg of syrup is about 2,550 kcal (66 % sugar, ASSUMED), so at 15 % efficiency the wood burned holds about 65 times the energy of the food. Raw sap as a drink is cheap; boiling it down is a luxury and a use of the firewood budget (A01 Ch3, the same wood runs a stove for hours).

### 9.10 Berries (T14)

The original gives 1 L fresh saskatoons as about 0.6 kg and 350 kcal, which implies 58 kcal/100 g. The author recollects about 85 kcal/100 g for serviceberries (510 kcal/L) but **no Canadian Nutrient File record for saskatoon was found**; both are unverified. At 1 to 2 L an hour (ASSUMED) a picker gains 350 to 1,000 kcal an hour against a cost of about 210 kcal an hour (3 MET × 70 kg): berries pay for the picking even at the low value, and pay far more when dried for winter. 1 L fresh (0.6 kg at 80 % water, ASSUMED) dries to about 140 g at 15 % water (4.3 : 1).

### 9.11 Gill-net mesh (T16)

Stretched mesh s (knot to opposite knot, pulled flat) has perimeter 2s. A fish is held when its gill girth is near that perimeter. With gill girth 0.8 of maximum girth and maximum girth 0.42 of length (both ASSUMED, from no source), the modal length caught is 2s ÷ (0.8 × 0.42): 30 cm for a 5 cm mesh, 36 cm for 6 cm, 42 cm for 7 cm. This agrees in magnitude with the original (5 to 7 cm for mid-sized fish) and says a smaller mesh takes smaller fish. Use it to choose, then test a net for a week and record the length of the catch (form 17.3).

### 9.12 Safe-handling numbers that have a source

| Item | Original | Source reading | Action |
|---|---|---|---|
| Fish internal temperature | 63 °C (145 °F) (O§5.3.4) | Health Canada safe cooking temperatures: fish **70 °C (158 °F)** (SRC) | Cook fish to 70 °C; flakes easily and opaque (C-A01-FP-6) |
| Small game (beaver, muskrat, hare) | 74 °C | Health Canada: 74 °C (SRC) | Agree |
| Large game (bear, bison) | 74 °C | Health Canada: 74 °C (SRC) | Agree |
| Game birds and waterfowl | 74 °C | Health Canada page lists them but the figure was not in the excerpt read | Keep 74 °C for pieces; for whole birds see A10 (C-A10-5, whole poultry rule) |
| Fiddleheads | boil 10 to 15 min (O§5.2.3) | Health Canada: **boil 15 min or steam 10 to 12 min**, discard water (SRC) | Use 15 min boiling (C-A01-FP-7) |
| CWD: avoid brain, spinal cord, spleen, lymph nodes | listed, plus eyes | Alberta MyHealth: avoid brain, spinal cord, spleen, lymph nodes; a separate CWD site adds eyes and tonsils; "debone" advice (SRC) | Agree |
| Eggs | boil hard 10 min | not checked | Keep, unverified |

Cooking does not destroy prions (CWD), so cooking is not a control for that risk; avoiding the listed tissues and rejecting sick animals is (O§5.5.3).

## 10. Inspection and tests
- **Ledger test:** two people count the same items separately; totals must agree within 5 %.
- **Snare check:** every flagged set is inspected each day; record empty, caught, sprung, chewed.
- **Thermometer test:** boiling water must read about 100 °C at sea level (about 93 to 95 °C at 1,500 to 3,000 m); an instrument off by more than 3 °C is replaced or corrected.
- **Meat condition at kill:** healthy-looking, no cysts or white spots on liver, no bloat, no off smell (O§5.5.3, 5.8). Reject anything found dead without cause (O§5.17.2).
- **Dried meat:** cracks but does not snap; no moist spots; no mould; weigh strips before and after (expect about 3.4 : 1 by mass for lean meat).
- **Dried fish:** stiff, leathery, no soft spots; weigh before and after and compare to 9.5.
- **Pemmican:** smell and taste a small sample from each batch; discard anything rancid or sour (O§5.7.6).
- **Net test:** one week of recorded catch against the mesh.
- **Drill (see O§9 style drills):** twice a year, process a mock carcass (a set of bags weighing 35 kg) through the F15 steps against a clock, and count the strips and rack length needed.

## 11. Failure modes
| Failure | Likely cause | Effect | Control |
|---|---|---|---|
| Eating more but weakening, headache, diarrhoea | Lean meat or lean fish above about 40 % of energy (9.2) | Protein poisoning | Add fat and starch at once; ration lean fish and hare |
| Ledger overstated | Item energies from the original used without checking; "roughly 4 moose" (C-A01-FP-1); hare at 1,000 to 1,200 kcal (C-A01-FP-2) | Under-planning of kills and rations | Use 9.1 and 9.3; weigh and recount |
| Snare line costing more than it brings | Poor runs, wrong height, scent, empty line walked twice a day | Net energy loss | Break-even test (9.4); move line |
| Thick quarter spoils | Heat not removed (9.8) | Bone-sour, illness | Bone out, cut thin, cold cache |
| Meat dried hard outside, wet inside | Fire too hot | Spoilage, wasted fuel | Dry thin, in wind, low heat |
| Pemmican goes rancid | Wet meat, poorly rendered fat | Loss of the stock | Dry meat harder, small batches, test samples |
| Fish illness | Fish cooked to 63 °C or not cooked | Parasites | Cook to 70 °C |
| Plant poisoning | Misidentification | Death; no field antidote | O§5.2.2; two-person check; do not eat umbellifers or unknown bulbs |
| Fish or smoked food poisoning (blurred vision, drooping eyelids, difficulty swallowing) | Airtight lightly smoked fish (botulism) | Emergency | Never seal; burn the batch; A01 Ch4 airway care and seek care |
| Bear and wolf visits | Offal, fish waste and drying racks near camp | Injury | O§5.19: 50 m or more, cache high, burn or bury waste |
| Ice break-through | Thin or unsound ice | Hypothermia, drowning | O§5.3.3 E; B01 Ch1 for loads; A01 Ch4 cold injury |

## 12. Troubleshooting
| Symptom | Check | Fix |
|---|---|---|
| Ledger says "26 % of need" | Count again, then check days of food | Start 75 % rations; raise high-return work; plan large kills with 9.8 and 9.6 |
| Hares fewer than planned | Population cycle, sets off run, snow covered runs | Clear and reset; move; shift to fish |
| Fish dried at 11 : 1 and you planned 4 : 1 | Basis (whole versus fillet), 9.5 | Re-plan the winter fish store on whole-fish weight |
| Pemmican supply limited | Rendered fat short | Collect fat from every animal; fatty fish and waterfowl; use dried meat plus berries, starch and tubers as a substitute |
| Drying stalled in damp weather | Humidity | Finish indoors near, not over, a low fire; thin the strips; cook and eat the fresh |
| Net takes only small fish | Mesh too small | Use a larger mesh; 9.11 |
| Hunters returning empty and cold | Cold, wet, no food | Stop; warm and eat; hypothermia kills faster than hunger (O§5.10 item 9) |

## 13. Maintenance
Keep knives sharp and dry. Dry and oil snare wire; replace kinked or brittle wire. Mend nets and lines on rest days. Sweep racks and caches weekly for mould, droppings and flies. Replace the ledger page weekly (form 17.1). Re-weigh the scale against a known mass monthly. Clean pots and surfaces after raw meat or fish; wash hands after offal (A01 water increments for hand washing).

## 14. Resource use
Hours: the original's weekly time budget sums to 38 to 52 hours per adult, 5.4 to 7.4 hours a day every day, so wild food is essentially a full-time job for a group (T9). Fuel: cooking and boiling water first (A01 Ch3); drying mostly by sun and wind (9.6); sap syrup is a luxury (9.9). Water: boil, clean or treat all water for cooking and washing. Wire, cord, hooks, net: reuse and repair; keep a stock of spare wire and hooks in the grab bag (A01 Ch1 s5).

## 15. Environmental limits
- **Heat:** warm weather shortens the time to spoilage; above 4 °C the core of a thick cut never cools (9.8). Process in hours, not overnight.
- **Cold:** below −10 °C hands, wire and nets become stiff and fingers freeze; wear gloves (A01 Ch4 for cold injury); do not handle wet net in wind.
- **Snow:** hides runs and changes snare height; recheck after every fall.
- **Ice:** thickness and soundness (O§5.3.3 E; B01 Ch1); freeze-up and break-up are the dangerous weeks.
- **Season:** the original's calendar (O§5.12, 5.17.3) sets the targets; fall is the time to fill the stock.
- **Altitude:** water boils below 100 °C; boil longer for water (A01 water increments); for cooking meat use a thermometer, not time alone.

## 16. Risks and consent
- **Poisoning:** this chapter does not teach plant or mushroom identification. A person who does not know a plant must not eat it, and nobody may be pressed to eat anything.
- **Zoonoses:** tularemia, brucellosis, Trichinella, anthrax, rabies, avian botulism: gloves, no sick or found-dead animals, cook to the stated temperatures (O§5.8).
- **CWD:** prion risk is not removed by cooking; avoid the listed tissues and sick animals.
- **Cuts and hook injuries:** first aid (A01 Ch4); infected wounds can kill without care.
- **Bears, wolves, other people:** do not hunt or butcher alone in thick bush; keep a watch (A01 Ch1).
- **Humane handling:** check traps and snares daily; kill quickly.
- **Needs specialist review:** all nutrition limits, the CWD and cadmium advice, the Trichinella and parasite advice, and any plant-identification text, by a dietitian, a food-safety officer and a local wildlife or Indigenous knowledge-holder before print.
- No weapon-use instruction is given here, nor any production of poisons.

## 17. Charts and forms (paper)
### 17.1 Food ledger (weekly)
| Date | Item | Mass or count | kcal per unit | Total kcal | Where kept | Use by |
|---|---|---|---|---|---|---|
| | | | | | | |
Totals: stock ____ kcal; people ____; kcal per person-day ____; days to next supply ____; need ____; stock ÷ need ____ %; days at full ration ____; ration decided ____.

### 17.2 Snare and line record
| Date | Set no. | Empty / caught / sprung / chewed | Species | Mass | Notes |
|---|---|---|---|---|---|
After 14 days: catch per snare-night = caught ÷ (sets × nights) = ____ ; compare with 0.038 (break-even for a 30-snare line walked twice a day) and with 0.1 to 0.2 (the original's expectation).

### 17.3 Net, line and fish record
| Date | Net or line | Mesh (stretched) | Hours set | Fish (species, length) | Total mass | Notes |
|---|---|---|---|---|---|---|

### 17.4 Large-kill card
Kill time ____ ; gutted by ____ (target 30 to 60 min); air temperature ____ ; thickest part (cm) ____ ; boned out Y/N ; strips cut ____ ; cache location ____ ; offal moved 100 m Y/N ; entered in ledger Y/N.

## 18. Cross-references
- Original Vol 1 Ch 5 (all sections cited as O§); Vol 1 Ch 6 (navigation, scavenging and the first 90 days: not yet developed in A01).
- A01 Ch1 increment (72-hour plan, days of supply, grab bag, forms), A01 Ch3 (fuel and wood heat values), A01 Ch4 (cuts, burns, hypothermia, poisoning care), A01 water and sanitation (cooking and wash water, waste disposal).
- B01 Ch1 (ice travel load assessment, for ice fishing and ice thickness); A02 (gardens, grain, livestock, storage; Vol 2 Ch 1, 3, 4, 5 are the long-term food chapters); A03 (infection, scurvy, dehydration); A04 (cordage, nets and baskets, knife and wire making); A08 (food sharing and logistics; its ration-fraction and burn-down chapter, development/A08/A08-ch4A-20261204T100000Z, extends the ledger of 9.1 to a month-by-month check); A10 (A10 correction C-A10-5 for whole poultry and the food danger-zone record).
- Dependencies not yet written: A02 preservation (salting, canning, root cellars), A02 cooking and nutrition, A04 net and cordage chapters. These are named here so that this increment does not stand in for them.

## 19. Sources and source status
Read this run (search excerpts, 2026-12-03; not full documents):
- **SRC-1** Health Canada, Safe cooking temperatures: https://www.canada.ca/en/health-canada/services/general-food-safety-tips/safe-internal-cooking-temperatures.html : fish 70 °C (158 °F); small game (beaver, muskrat, hare) 74 °C; large game (bear, bison, musk-ox, walrus) 74 °C; game birds listed (figure not in excerpt).
- **SRC-2** Health Canada, Food safety tips for fiddleheads: https://www.canada.ca/en/health-canada/services/food-safety-fruits-vegetables/fiddlehead-safety-tips.html : boil 15 min or steam 10 to 12 min; discard the water.
- **SRC-3** MyHealth Alberta, Chronic Wasting Disease overview: https://myhealth.alberta.ca/Alberta/Pages/Chronic-Wasting-Disease-Overview.aspx : avoid eating the brain, spinal cord, spleen and lymph nodes of any harvested animal. Alberta, CWD information for hunters: https://www.alberta.ca/chronic-wasting-disease-information-for-hunters : debone where possible. cwd-info.org (secondary): also eyes and tonsils.
- **SRC-4** Canadian Nutrient File (Health Canada, CNF 2015 online, via data provider): food codes 3595 (wild rabbit raw), 3587 (moose raw), 5819 (moose dried), 3036 (northern pike raw), 3208 (lake whitefish raw), 3202 (walleye raw), 5923 (whitefish smoked, dried); https://food-nutrition.canada.ca/cnf-fce/ . Values used are quoted in section 9. The wild rabbit record's listed energy (64 kcal/100 g) is lower than its macronutrients imply (95.5): noted as an internal inconsistency.
- **SRC-5** (carried from X4, A10 and A01 work): food danger zone 4 to 60 °C (Health Canada, recorded in the verification register); wood net heat 14.3 MJ/kg and latent heat of water 2.257 MJ/kg (physical constant).
Not read, not verified (ASSUMED or ORIG only): snare height, loop size and catch rate; walking speed and energy cost; meat thermal properties and surface coefficients; fat per deer; rendered-fat energy; saskatoon energy; gill girth ratios; hare edible mass; hunting calendars; cadmium advice; Trichinella and tapeworm freezing; ice thickness figures (B01 Ch1 deals with them); sap sugar content and ratios; ledger energies for grain, fat, dried fish; the original's boil, smoke and brine figures. No trapper's manual, Alberta Fish and Wildlife regulation, or dietetic source was read. After a collapse, regulations are moot but local knowledge and a trapper's guide would improve every ASSUMED figure here.

## 20. Verification status and open items
**Draft. Calculation-checked by the author only (0 failures); source-supported at excerpt level for the items in section 9.12 and for the Canadian Nutrient File values. Not specialist-reviewed. Not medically reviewed. Not physically tested. No independent re-run yet (X1 has not audited this file).**

Corrections proposed (additive, logged in registers/CORRECTION-REGISTER.md):
| ID | Subject | Status |
|---|---|---|
| C-A01-FP-1 | "roughly 4 moose-sized kills" holds only for 250 kg moose (4.3); the original table's 200,000 kcal gives 6.7, the midpoint 5.4 | Tier 1 style (arithmetic from the original's own table) |
| C-A01-FP-2 | Hare energy 1,000 to 1,200 kcal is high; CNF wild rabbit gives 450 to 950 kcal for 0.7 to 1.0 kg | Source-supported excerpt; weight and species unverified |
| C-A01-FP-3 | Protein "about 300 g" should be stated as 30 to 35 % of energy | Tier 1 style (arithmetic) |
| C-A01-FP-4 | Dried fish yield ("4 to 5 kg fresh") basis: fillet, not whole fish (10 to 12 : 1) | Tier 1 style (moisture arithmetic from CNF values) |
| C-A01-FP-5 | First-winter target 450,000 kcal assumes 2,500 kcal/day; 3,000 to 4,000 gives 540,000 to 720,000 | Tier 1 style |
| C-A01-FP-6 | Fish cook to 70 °C, not 63 °C | Tier 2 style: Health Canada page read; needs X4 record |
| C-A01-FP-7 | Fiddleheads: boil 15 min (or steam 10 to 12 min) | Tier 2 style: Health Canada page read; needs X4 record |
| C-A01-FP-8 | Saskatoon 350 kcal/L may be low (510 kcal/L if 85 kcal/100 g); CNF has no saskatoon record | Open; unverified |

Open items: field measure of snare catch rate, meat cooling and drying; independent re-run of the script; confirm snowshoe hare and fat-per-deer values from a trapper's or wildlife source; confirm dried-fish energy and fattier-fish values from CNF (energy fields not read); game-bird temperature figure; specialist review of every nutrition and food-safety statement; print proof of F14 to F17. Remaining A01 gaps after this increment: navigation and the first 90 days (Vol 1 Ch 6); ignition and light; first-aid panels (recovery position, CPR hands, splints, cold-injury); water chapter integration; X4 source checks for the Draft items in A01.
