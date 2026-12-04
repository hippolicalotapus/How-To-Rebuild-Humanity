# Volume 9, Chapter 6 — Salvage & Reverse Engineering: **Revision Pass 2 (Addendum)**

*How To Rebuild Humanity — private edition. This addendum **belongs to and is read with** `book/v09-c06-salvage-reverse-engineering.md` (pass 1 + revision pass 1, about 19,700 words, kept intact: nothing was cut). Where this addendum corrects the main text, **this addendum wins** until the main file is next re-assembled (see README-assembly). Section numbers continue the main chapter's numbering (e.g. **4.14** follows **4.13**).*

*Central-Alberta context throughout: parkland and boreal fringe, −40 °C winters, oil-and-gas country, grain-and-cattle farms, towns of 1,000–10,000 on the Edmonton–Red Deer–Calgary corridor and its feeder highways. Items marked **[VERIFY]** or **[UNCERTAIN]** need checking against a label, a test, a local expert, or a surviving reference book.*

> **Standing rules for this addendum.** Benign content only: no weapons, no explosives, no pathogen work. Where explosives, ammunition, fireworks or radioactive sources appear, the guidance is **recognise, do not touch, mark, leave, tell the group** and nothing more.

**Contents of this addendum.**
Part A Errata (corrections to pass 1 and revision pass 1) · Part B Protective equipment that actually works (and what it does not protect against) · Part C Salvage injuries: first response and the rescue rule · Part D Town triage plan (worked example) · Part E Farm-yard walk-through plan · Part F Deeper hazard material (4.14–4.22) · Part G Deeper site material (hospital and pharmacy, library, school lab, fire hall, water and sewage plants, arena) · Part H Batteries, fuel and wire: tests and budgets · Part I Lifting and rigging gear inspection; grinding wheels · Part J Reverse engineering, deepened (6.13–6.22) · Part K Seasonal calendar for central Alberta · Part L Team roles, ledger and inventory codes · Part M Additional mistakes, checklists and decision trees · Part N Cross-references added · Part O Status of the "still uncertain" list · Part P Revision log (pass 2)

---

## Part A — Errata: corrections to the main chapter

Each row names the place in the main text, what it said, and what is correct. **Apply these before relying on the original.**

| # | Where | Said | Correct | Why it matters |
|---|---|---|---|---|
| A1 | **6.8** tap-drill table, 7/16 in coarse (UNC, 14 tpi) | "U (8.5 mm)" | **U is 0.368 in = 9.35 mm** (use **9.3–9.4 mm**). 8.5 mm is the **M10** tap drill; the two had been confused | An 8.5 mm hole is far too small for a 7/16-14 tap: the tap breaks or the thread is cut dangerously deep |
| A2 | **6.11** bushing press-fit | "about 0.05–0.1 mm per 25 mm of diameter" interference | **About 0.025–0.05 mm per 25 mm** (0.001–0.002 in per inch) for a solid bronze bushing in a rigid iron housing; **less** for thin-walled bushings in soft housings. Always confirm by trial on scrap | Too much interference splits or collapses a thin bushing and closes up its bore |
| A3 | **3.5** "a dead cell ... or a reading well below about 12.4 V with the battery rested and full" | A fully charged, rested 12 V lead-acid battery reads **about 12.6–12.8 V**; 12.4 V is **about 75 %** charge; 12.0 V is about 25 %; under about 11.9 V is flat (table in **H1**) | A battery reading 12.4 V is not "full". Many salvaged batteries were judged on this wrong number |
| A4 | **2.6** vehicle seat belts: "make good webbing" | True for the **webbing**, but **cut the belt free of the retractor and leave the retractor/pretensioner unit in the vehicle**; pretensioners are pyrotechnic (same rule as airbags) | Cutting, heating or drilling a pretensioner can fire it |
| A5 | **2.2** farm hazards | Grain-bin hazards listed CO₂, nitrogen oxides, engulfment. **Omitted: phosphine from grain fumigants** (aluminium-phosphide tablets or pellets) | See **4.14**. Treated bins can hold a lethal, **nearly invisible** gas for days after treatment and sometimes when wet grain contacts residue |
| A6 | **4.6** cylinders | Colour is unreliable (correct) | Add the **thread-handedness clue**: **fuel-gas** cylinder connections (acetylene, propane, hydrogen, etc.) use **left-hand threads, usually with a notch cut in the hex nut**; oxygen and inert gases use **right-hand** threads. Use as a clue **in addition to** the label, never instead of it **[VERIFY by label and a surviving fittings guide]** |
| A7 | **4.12** UN number list | Short list | Extended list in **F6** below |
| A8 | **4.7** SLOWPOKE reactor | "believed to have been shut down" | Still **[VERIFY]**; treat any **university building** with a trefoil-signed room as a **no-entry** site until a person with training says otherwise. Do not rely on the reactor having been removed |
| A9 | **3.4** fuel table, propane "re-test about 10 years" | Fine as a planning figure | Add: **cylinders past their date stamp, dented, rusted, with a damaged valve or pooled around by fire damage: do not refill, do not move by the valve; leave and mark** |
| A10 | **6.10** lathe "run-out > 0.05 mm" | Fine as a first screen | Clarify: run-out is measured **at the spindle nose or on a precision test bar**, not at the chuck jaws (a chuck can be worse than the spindle and still be usable with a bored soft-jaw set); **[UNCERTAIN]** |
| A11 | **1.3** "Whistle for each person" | OK | Add **a second signal that does not depend on hearing**: a coloured flag or lamp on a rope at the entrance, because wind, running machinery and masks defeat whistles |
| A12 | **4.13** survey sheet | OK | Add fields: **"phosphine / fumigant sign?"**, **"ammonia or chlorine plant?"**, **"explosives / ammunition sign?"** (see **4.14, 4.17, 4.18**) |
| A13 | **3.1** water-pipe copper | "pre-1990 plumbing may have lead solder" | Canada banned lead solder for drinking-water plumbing in the **late 1980s [VERIFY]**; treat **any** soldered copper plumbing of that age or older as **lead-bearing** and never melt it indoors |
| A14 | **Part 9** timeline | Seasonal timing not tied to the Alberta calendar | See **Part K** (seasonal calendar) |

---

## Part B — Protective equipment that actually works

> **The most important sentence in this part: a mask filters particles or certain vapours. It does not make air that lacks oxygen safe, and it does not protect against carbon monoxide, and it is not reliable against high hydrogen sulfide.** If the air itself is bad, **leave**.

### B1 What each item protects against

| Hazard | Item that works | Item that does **not** work | Notes |
|---|---|---|---|
| **Asbestos, dust, mould spores, rodent droppings, lead dust, fibreglass** | **P100 (HEPA-class) particulate respirator**, half-mask with two cartridges or a filter disc, properly fitted | Cloth mask, bandana, paper dust mask, N95 for asbestos or heavy mould | Fit **and a clean-shaven seal** matter more than price. A beard under the mask edge leaks |
| **Solvent and paint vapour, fuel vapour at low concentration** | **Organic-vapour (OV) cartridge** (colour code **black** in Canada/US practice **[VERIFY]**), usually combined with a P100 pre-filter | P100 alone (it does not stop vapours) | Cartridges **saturate**: when you smell the solvent, they are spent; **discard** and never reuse after weeks in air |
| **Ammonia vapour (low level)** | **Ammonia/methylamine cartridge** (green) **[VERIFY]** | OV cartridge, P100 | **Anhydrous ammonia leak = leave upwind; do not rely on a cartridge** |
| **Acid gases** (chlorine from pool chemicals, HCl) | **Acid-gas cartridge** (white) **[VERIFY]** | OV, P100 | Not for a big release; **leave** |
| **Carbon monoxide** | **Nothing a salvager has** (CO cartridges exist for escape only, and are not reliable) | Every ordinary mask and cartridge | **Ventilate and stay out** |
| **Low oxygen** (silos, tanks, pits, closed cellars, sealed grain bins) | **Supplied air or self-contained breathing apparatus (SCBA) used by trained people** | Any filter respirator | **Never enter** (Part 4.9) |
| **Hydrogen sulfide** | **Supplied air/SCBA** | Filter cartridges (not rated for the concentrations that kill) | **Leave upwind and uphill** (4.4) |
| **Eyes: dust, splash, sparks** | Sealed goggles for chemicals and dust; safety glasses with side shields for flying chips; **face shield over goggles for grinding** | Ordinary glasses, sunglasses | Wear for **every** pry, chisel, grind and cut |
| **Cuts** | Cut-resistant gloves for glass and sheet metal (leather palm; Kevlar-type or steel-mesh liner) | Cloth gloves | Winter: **thin cut-resistant liner under insulated mitt shell** |
| **Chemical skin contact** | **Nitrile or neoprene gloves** (not thin latex or vinyl for solvents) | Leather, cloth | Check inside for tears; discard after contact |
| **Foot punctures** | Steel-toe boots **with puncture-resistant midsole** | Running shoes, rubber boots | Nails, rebar, glass |
| **Falling objects** | Hard hat | Toque | Mandatory under racks, machinery, in barns |
| **Hearing** | Plugs or muffs | None | Grinding and machinery in a shop are loud; hearing loss is permanent |
| **Cold** | Layered wool and synthetic, windproof shell, insulated mitts, **face cover, goggles with anti-fog** | Cotton, tight boots | See **4.17** |
| **Falls from height** | Harness and rope, anchor, **second person** | A rope tied round the waist | Roofs, silos, towers: **avoid** |

### B2 Respirator care and checks (a half-mask is a tool; maintain it)

1. **Inspect** valves and straps before each use; replace cracked rubber (rubber hardens in cold storage; keep the mask warm in an inner pocket).
2. **Seal check each time you don masks:** (a) **negative-pressure check** — cover the filter inlets with the palms, breathe in gently; the mask should pull slightly to the face and stay; (b) **positive-pressure check** — cover the exhalation valve and breathe out gently; no leaking around the edge.
3. **Store sealed** (zip bag) away from dust, sunlight, solvents and heat. **Sealed, unopened filters last for years.**
4. **Replace** a particulate filter when **breathing becomes hard** or it is visibly clogged or wet; a cartridge when you **smell or taste** the contaminant.
5. **Clean** the face-piece with warm soapy water, rinse, dry; **never** use solvent on rubber.
6. **Do not share** masks without cleaning.
7. **Beards, scars, glasses frames and caps under the seal** all defeat the fit. If a team member cannot get a seal, **that person does not do dust, mould or asbestos work**.
8. **Teach every team member** to do the seal check. A mask worn wrongly is worse than none (false confidence).

### B3 Improvised protective measures (for when proper gear is gone)

These are **last-resort reductions** and **not substitutes**; the real answer is to **skip the job**.

| Hazard | What you can do |
|---|---|
| Dust (not asbestos, not mould-heavy) | **Wet it first** (spray water; in freezing weather use a damp cloth and work outside); work **upwind**; use a **many-layered damp cloth mask** as a poor second best |
| Fumes from heated metal | Work **outdoors, upwind**; do not heat coated or plated metal at all |
| Sharp glass and sheet | Heavy leather gloves over cloth liners; sleeves taped at wrist; thick clothing; **a leather apron** |
| Splash | Sealed goggles made from clear-plastic bottle cut-offs are **not safe** — use real goggles or **do not work with liquids** |
| Eyes | **Glass or clear-plastic safety glasses are salvage priority A** (hardware stores, optician shops, school shops) |

**Respirators and cartridges are Tier A salvage** (sealed, long shelf life). Search hardware and farm-supply stores, **paint and auto-body shops, welding suppliers, school shops, farm chemical dealers and fire halls.**

---

## Part C — Salvage injuries: first response and the rescue rule

> **Rescue rule (kills more rescuers than any other mistake): REACH, THROW, TOW — do not GO.** Reach with a pole, throw a rope, tow with a line, **from outside the hazard**. **Do not enter a gas-filled space, pit, bin, tank, well, water or live-wire area to "grab" someone** unless you have the right equipment and training. A second casualty is the usual result of an enthusiastic rescue.

### C1 Quick table (see **Vol 1 Ch 4** and **Vol 3** for full first aid)

| Situation | Do now | Do **not** |
|---|---|---|
| **Collapse in a pit, bin, tank, cellar, well, silo, closed building** | **Raise the alarm; ventilate from outside (open doors, fan, bellows); pull the person out with a rope/pole only if you can without entering**; then breathing and recovery position | Go in "for a second"; hold your breath and run in |
| **Carbon monoxide suspected** (headache, dizziness, confusion, drowsiness in a heated or engine-running space) | **Everyone out to fresh air at once**; open doors and windows; lay down; **keep warm**; give oxygen if you have it (medical oxygen concentrator or cylinder) and **seek care**. Symptoms may **return** hours later | Wait to see if it passes; re-enter before the source is fixed |
| **Ammonia, chlorine, acid gas** | Out, **upwind and uphill**; **fresh air**; flush eyes and skin with **clean water for 15 minutes**; remove contaminated clothes outdoors | Rub eyes; use neutralisers on skin |
| **Chemical or acid splash in the eye** | **Hold the eyelids open under gently running clean water for at least 15 minutes**; then cover loosely and get care | Rub; delay while looking for "the right" treatment |
| **Petrol/diesel/solvent on skin or clothing** | **Remove clothing; wash skin with soap and water** | Wear fuel-soaked clothes near a stove |
| **Swallowed fuel or chemical** | **Do not induce vomiting**; rinse mouth; get help (Vol 3) | Give milk or salt water to make them vomit |
| **Electric shock** | **Switch off or separate the person from the source using a dry non-conducting pole or a dry rope/plank**; do not touch them while live; then check breathing and burns | Touch the person while they are in contact |
| **Fall from height/roof or ladder** | **Do not move if head/neck/back injury is possible** unless there is a fire or gas; control bleeding; keep warm | Sit them up; remove helmet unless airway demands it |
| **Crush injury (limb trapped under a heavy load)** | **Free the person safely if you can lift or crib it**; if trapped > 15 min, crush injury is **serious** (delayed kidney and heart danger on release); tell whoever has medical skill **[VERIFY with Vol 3 Ch 1]** | Pull the person out by force while load is moving |
| **Deep cut or amputation** | **Direct pressure; tourniquet above the injury if pressure fails (note the time)** (Vol 1 Ch 4) | Remove soaked dressings; use a thin cord as a tourniquet |
| **Glass in the eye** | **Cover both eyes** loosely (to stop the eyes moving together); do not rub; get care | Try to pull it out |
| **Puncture by a used sharp** | **Wash well with soap and water; encourage bleeding; do not suck the wound**; log the date; seek medical advice about infection risk (Vol 3) | Ignore it |
| **Frostbite** (numb, waxy, white skin) | **Get indoors; remove wet clothing; rewarm in warm (not hot) water 37–39 °C only if there is no chance it will refreeze**; do not rub | Thaw and let it refreeze; rub with snow; use a stove or fire directly |
| **Hypothermia** (shivering, slurring, clumsy → confused, shivering stops) | **Shelter; remove wet clothes; insulate from the ground; warm sweet drinks if awake; gentle handling** | Rapid rough rewarming; alcohol |
| **Burns (fuel flash, hot metal)** | **Cool with clean cool water for 10–20 minutes**; cover loosely; do not burst blisters | Ice, butter, ointments on a fresh burn |
| **Bite (dog, bat, wild animal)** | **Wash for 15 minutes with soap and water**; seek care; bats: any contact is a rabies concern (Vol 3) | Pick up a bat bare-handed |
| **Hantavirus-exposure illness weeks later** (fever, aches, cough, shortness of breath) | Get care early; tell them about the **rodent-contaminated building** | Wait it out |

### C2 Pre-agreed emergency plan (set it before the first trip)

- **A rally point** outside every site (upwind). Count heads on exit.
- **Two signals:** **three whistle blasts = come now**; **a red cloth or lamp on the door = stop work, everybody out**.
- **Who goes for help** and **where the nearest competent medical person is** (Vol 3). Know the route and the **time to reach them** by sled/wagon/foot. A deep wound 2 h from help needs your first-aid skills **now**.
- **A first-aid kit and a stretcher** (two poles and a blanket or a sled) at **every** site.
- **A tally board:** who entered, who left, and **a recheck time**. **Nobody is "done" until counted out.**

---

## Part D — Town triage plan (worked example)

*Purpose: turn the lists in Part 2 into a **sequence** for a real central-Alberta town of about 3,000–6,000 people. **All time and quantity figures below are planning guesses [UNCERTAIN]**; adjust to your group size, season and what you find. Use the **three-tier system (1.2)**, the **site sheet (4.13)** and the **STOP card (4.11)**.*

### D1 Principles for the sequence

1. **Perishable and life-critical first** (water, fuel for heat, medicines, food that will spoil or freeze-burst, livestock).
2. **Contested and attractive second** (anything others will take: pharmacy, hardware, fuel, library). Check ownership and talk to neighbours (1.4; Vol 8 Ch 2).
3. **Hazardous sites last**, with the best-prepared team, and **often never** (refinery-type, gas plant, chemical stock, ammonia plant, water-plant chlorine).
4. **Heavy and durable last** (machine tools, steel): they will still be there if you do not stack them in the way.
5. **Move a whole category in one trip**, to **one central store** (the bone yard, 8.4), **tagged by site**.

### D2 Sample triage table for a prairie town

| Order | Site type | What it holds (Tier) | Time pressure | Main hazards (see Part) | Rough effort [UNCERTAIN] |
|---|---|---|---|---|---|
| **0** | **Your own houses** | Water heaters, toilet tanks, blankets, tools, stoves | Immediate | Scalds, mould, CO from improvised heating | Hours |
| **1** | **Neighbouring houses and farms (occupied or not)** | People first; then water, food, fuel, livestock | **First days** | Occupants, dogs, CO, pipes bursting | Ongoing |
| **2** | **Pharmacy and clinic** | **Tier A**: dressings, antibiotics, analgesics, oral rehydration, gloves, syringes, thermometers, references | **Days–weeks** (others will come; heat/cold damage) | Sharps, controlled drugs, biohazards (2.3, G1) | 2–4 team-days |
| **3** | **Grocery and food-service** | Dry goods, cans, oil, salt, sugar, yeast, jars, pots, cutlery | **Days** (frozen/thawed goods rot; pests) | Rot, rodents, ammonia-refrigeration, cans (3.9) | 3–6 team-days |
| **4** | **Fuel stations and bulk plants** | **Tier A/B** fuel in underground tanks; barrels; lubricants | **Weeks–months** (water ingress; gas ages) | Fuel fire and vapour, confined spaces (3.4, 4.8) | 2–5 team-days (draw once, store) |
| **5** | **Hardware and farm-supply stores** | **Tier A**: hand tools, fasteners, saw blades, rope, wire, chain, respirators, paint | **Weeks** | Chemicals, collapsing shelves, treated seed (2.1) | 5–10 team-days (it is large) |
| **6** | **Library, school, college (shops, labs, book rooms)** | Books, tools, glassware, microscopes, school shops | Weeks–months (damp, cold, mice) | Mould, old chemicals (G3), collapsing shelves | 4–8 team-days |
| **7** | **Auto-parts, tire, welding-supply, garage** | Bearings, belts, hoses, batteries, torches, regulators, rods | Weeks | Cylinders (4.6), aerosols, battery acid | 3–6 team-days |
| **8** | **Farm-equipment dealer and farm shops** | Tractors, parts, bearings, belts, chains, shop tools | Months | Pits, hydraulics, tyres, PTO (2.2) | Many |
| **9** | **Town public-works yard** | Pipe, culvert, valves, hydrants, **diesel tank**, salt, graders and loaders, pumps, tools | Months | Fuel, chemicals (road salt, herbicides), heavy plant | 3–6 team-days |
| **10** | **Grain elevator, feed mill, rail siding** | Seed grain (dry), scales, augers, belts | **Check before spring seeding** | Dust explosion, engulfment, phosphine (4.14) | 2–4 team-days |
| **11** | **Fire hall** | Hose, axes, hand tools, pumps, ladders, **air cylinders (for trained use only)**, extinguishers, fuel | Months | SCBA cylinders are pressure vessels; foam concentrates (4.3) | 1–2 team-days |
| **12** | **Hospital (if any)** | Beds, instruments, sterilisers, oxygen; **do not strip while patients remain** | Immediate if people are alive, otherwise weeks | Biohazard, radiological sources, sharps, bodies (G1, 4.7) | Large; plan separately |
| **13** | **Arena and curling rink** | **Often ammonia refrigeration**: leave; roof trusses may be unsafe; lighting, benches, boards | Months | Ammonia plant, collapsing roof, ice (4.4, 4.1) | **Usually leave** |
| **14** | **Water-treatment and sewage plants** | Pumps, valves, motors; **chlorine cylinders on-site** | Weeks (for water continuity) | **Chlorine gas, confined spaces, sewage gas** (G5) | **Leave unless trained** |
| **15** | **Industrial, oilfield, gas-plant and chemical sites** | Pipe, steel, motors | Months–years | Sour gas, NORM, chemicals, pressure (4.4, 4.7) | **Do not salvage early; mostly never** |

### D3 How the order changes with the season

- **Freeze-up (Oct–Nov):** water systems first (drain and take clean water before pipes burst), stoves and chimney pipe, **insulated clothing and boots**, firewood.
- **Midwinter (Dec–Feb):** heavy moves on **packed snow by sled**; inside-the-building work in **short shifts**; avoid roofs.
- **Breakup (Mar–Apr):** **roads become impassable mud**; salvage within walking distance; check buildings for **snow-melt flooding**; **seed grain** must be located now.
- **Summer:** hot-weather machines, outdoor stacks, solar panels, wire pulling, long-distance trips; **wildfire smoke** and storms.
- **Harvest and early freeze:** fuel and food stores; **bring in everything that cannot freeze**.

### D4 A town salvage log (minimum record per site)

| Field | Example |
|---|---|
| Site, address or map reference | "Co-op hardware, Main St" |
| Date, team, weather | "Dec 3, A. B. C., −22 °C, calm" |
| Entry route and hazard marks | "Back door; basement flooded — no entry" |
| Tier A found / taken / left | "Hand tools: 12 axes taken; files: 6 boxes taken, 4 left" |
| Tier B found / taken / left | "Pump jack: marked, not moved" |
| Hazards remaining | "Pool chemicals in back room; aerosols in cold store" |
| What the next team must know | "Roof sags over loading dock" |
| Items still needed here | "Respirator cartridges, glass cutter" |

---

## Part E — Farm-yard walk-through plan

A central-Alberta farmstead (house, shop, machinery shed, fuel tank, grain bins, barn, corrals, maybe a quonset and a dugout) is **the best single salvage target per hour** and **the most dangerous per item** if you skip the survey. **Never rush a farm.**

### E1 Sequence

| Step | Do | Why |
|---|---|---|
| 1 | **Approach by the lane, stop 50 m out, watch and listen** for people, dogs, running engines, cattle bawling (unfed animals), smoke | Occupied farm? Hungry livestock? Living people always come first (1.4) |
| 2 | **Knock and call** at house, shop and barn | |
| 3 | **Walk the perimeter**: gate and fences, bins, tanks, dugout, old well, manure pit, power lines, wellsite or oil lease on the quarter | Pits, wells, bins, sour-gas sites and wires are the killers |
| 4 | **Animals first** (water, feed, shelter; Vol 2 Ch 5) if any survive | **Water within hours** in winter |
| 5 | **House**: people, water heater, stove, bedding, food, medicine | |
| 6 | **Shop (workshop)**: tools, welder, lubricants, batteries, bearings, chains | The richest room |
| 7 | **Machinery shed**: **old mechanical diesel tractors and implements**, spare parts, tyres | Take notes before moving |
| 8 | **Fuel tank and drums**: jar test, draw (3.4) | |
| 9 | **Grain bins and seed**: **dry? mouldy? fumigated?** (4.14) | **Seed is Tier A** |
| 10 | **Barn, loft, hay**: heat-and-fire check (4.8), **never in the dark** | |
| 11 | **Chemical shed**: **leave sealed** unless you know every label | Treated seed, pesticides, anhydrous ammonia |
| 12 | **Scrap and boneyard**: springs, axles, wheels, steel | Heavy; later |

### E2 What to look for in a farm shop, in order

1. **Hand tools** (wrenches, sockets, files, chisels, hammers, hand saws, bar clamps, vices).
2. **Measuring tools** (tape, calipers, squares, levels, micrometre).
3. **Fasteners and bolt bins**; **chains, binders, cable, rope**; **belts and pulleys**; **grease guns and grease**.
4. **Welding gear** (stick welder, torch, rods; **cylinders: 4.6**).
5. **Bench grinder, drill press, bench vise**; **anvil** (rare but great).
6. **Batteries, battery chargers, jumper cables, extension cords** (**check cords for damage; they are copper**).
7. **Lights**: lanterns, headlamps, work lights.
8. **Books**: **operator manuals and parts books for every machine** (**Tier A**: reverse engineering depends on them).
9. **Paint, oil, sealants, cleaning products** (check for freezing and spills).
10. **Manuals, service logs, spare-parts bins** (**take the whole bin; keep the labels**).

### E3 Tractors and engines: go/no-go at the farm

(Engines: **Vol 5 Ch 4**. This is a **salvage screen**, not a repair guide.)

| Check | Good sign | Bad sign |
|---|---|---|
| Oil dipstick | Dark but oily | **Milky or foamy (water or coolant in oil: cracked block, bad head gasket, or frozen)** |
| Coolant | Clean, correct level | Rusty, oily, **missing** (frozen cracks) |
| **Block and head for freeze cracks** | Dry castings | Cracks, weeping at **freeze plugs (expansion plugs pushed out)**, wet streaks |
| Turn by hand (**power off, in neutral, with the key out**) | Smooth, resistance regular | Frozen solid (seized), grinding, loose and sloppy |
| Cylinder look (remove injector or plug) | Light oil film | **Rust**, water, scored walls |
| Fuel | Clear (jar test) | Water, algae, black slime |
| Air intake | Clean | Mouse nest in filter |
| Tyres | Hold air, no cracks | Dry-rotted sidewalls |
| Battery | Charged or rechargeable | Frozen, cracked, flat for years |
| Hydraulics | No fresh leaks | Hoses perished, cylinders weeping |
| **Age and type** | **Old mechanical-injection diesel with no computer** | Computerised, emissions-controlled, modern electronics (**parts source only**) |

**Never start an engine in a closed building; CO.** Start a farm engine **outdoors or with the door wide open**. **Never crank with a hand starter where a kickback can break a wrist** (follow the machine's manual); **never use starting fluid aerosols near a hot manifold, near an open flame or in glow-plug diesels** (fire/engine damage).

### E4 Livestock and feed salvage notes

- **Water first, then feed, then shelter.** In winter, cattle can go a day or two without good water, **not many more**. Cattle drink about **40–80 L per head per day [UNCERTAIN, depends on class, feed and cold]**; horses about **25–40 L**; chickens 0.2–0.4 L; sheep 4–10 L. Ice-free water is the bottleneck in January.
- **Do not move livestock onto roads** or into the wild. **Brand/ear-tag ownership** (Vol 8 Ch 2) and **temporary custody** rules apply.
- **Mouldy hay and grain** can sicken or kill stock; **do not feed it**.
- **Dead stock**: **remove, bury or burn downwind** away from water (Vol 3 Ch 2).

---

## Part F — Deeper hazard material (4.14–4.22)

### 4.14 Grain fumigants (phosphine) and bin sampling

- **What:** grain is sometimes fumigated with **aluminium-phosphide or magnesium-phosphide tablets, pellets or sachets**, which release **phosphine gas** when they meet moisture. Phosphine is **highly toxic**, **nearly invisible**, and may smell faintly of **garlic or decaying fish** (but **do not rely on smell**). It can be present in a **treated bin for days or weeks** and may be **re-released** when the grain is disturbed or gets wet.
- **Clues:** **warning placards ("FUMIGATION — DANGER — POISON")** on bins and elevators, **small grey-green tablets or pellets** among the grain, **spent powder** (grey-white ash), **sealed hatches with tape or plastic**, the smell of garlic.
- **Rules:** **Treat every sealed commercial bin and elevator as possibly fumigated**; **do not open hatches, climb in or sample without proper breathing equipment** and a **written fumigation clearance** (a clearance from the previous operator is not available in an apocalypse, so **assume not cleared**). **Leave a sealed bin shut. Sample grain from a spout or an already-open hatch, outdoors, upwind**; never put your head in a hatch.
- **Symptoms:** headache, nausea, tight chest, cough, dizziness; **can worsen after leaving the exposure**; get fresh air and **medical advice** (Vol 3).
- **Seed use:** **recently fumigated grain** that is later **well aired** is generally safe, but **uncertainty here is exactly why you should not harvest from a sealed unknown bin early**. If **seed** is essential, **take it from a bin you can see is open and aired**, or from a **barn, granary or small bin that clearly was not fumigated**, and **plant-test a handful** (Vol 2 Ch 1) before committing the field.

### 4.15 Improvised ventilation and air-quality precautions (for the enter-anyway case)

> **Default: do not enter any confined space (4.9).** The following are **minimum precautions for a rescue, a vital repair, or a life-critical need** and **do not make the space safe**; only experienced, equipped people enter.

1. **Do not rely on a flame or a canary.** A candle or lantern burning normally **does not prove** that CO, H₂S or phosphine are absent (and a flame can ignite flammable gas); a lamp that goes out is a warning but is **not a test**.
2. **Ventilate for a long time**: open **every** door, hatch and vent from outside; use **a fan or bellows blowing in** from the upwind side; **at least 10–20 air changes** is a common rule of thumb for small rooms **[UNCERTAIN]**, so for a cellar or tank this is **many minutes to hours**.
3. **Test the air with an electronic multi-gas meter if one survives** (O₂, LEL, CO, H₂S). **Calibrate against fresh air**; meters have **batteries and sensors with limited life** **[UNCERTAIN]**.
4. **Attendant outside, always**, with a rope tied to the entrant's harness, a tripod or gin-pole and winch if possible, **and no one else enters**.
5. **Supplied air or SCBA** for the entrant; **escape breathing air** at hand.
6. **Time limit and signals**: **tug signals** on the rope; **recall at the first sign of dizziness, odour or tug**.
7. **Everyone knows the rescue plan before anyone enters.**

### 4.16 Fire-damaged buildings and smoke residues

- **Do not enter** buildings with fire damage to roofs, floors or walls (4.1). If you must salvage from a **burned-out shell**, work **from outside by reach** (long pole, hook, rope) and **shift nothing structural**.
- **Soot and ash** may contain **lead, cadmium, dioxins, PAHs and asbestos fibres**: **do not dry-sweep**; **wet**, wear **P100**, **wash after**.
- **Burned plastics, batteries and treated wood** release toxic residues: treat all **fire-site material** as **contaminated** and **not for food or water contact**.
- **Water used to fight fires** can freeze into **ice sheets and ice-loaded beams**: collapse risk until thawed, **and again in the thaw**.

### 4.17 Cold-weather salvage hazards (central Alberta specifics)

| Hazard | What happens | Counter |
|---|---|---|
| **−30 °C and colder: cold-brittle steel** | Pry bars, hooks, chain links, hammer faces **snap or chip** at much lower loads | Steady pull; no shock loads; warm tools before use; **never trust a cold chain or hook for an overhead lift** (1.3) |
| **Bare skin sticks to metal** | Tears skin | Gloves; warm; **breathe on it or use warm water to free** |
| **Frostbite on cheeks, nose, fingers, toes** | White, waxy, numb patches | Face cover, mitts, buddy checks every 15–30 minutes |
| **Vehicle or engine cold-start fires** | Cold fuel and aerosol starting fluid | **Do not use ether/starting fluid in glow-plug diesel engines or near flame**; use a block heater or a warm shed |
| **Whiteout and ground blizzard** | Disorientation within **100 m** of the farm | A **guide rope** from door to building; **never leave a lit-and-known route** |
| **Short daylight** | Edmonton winter solstice day about **7 h**; **dusk work in a building with no light** | **Start early; be out before dark**; headlamps with warm spare batteries (alkaline loses output in cold; lithium AAs do better **[VERIFY]**) |
| **Ice under the snow, on ramps, ladders, roofs** | Falls | Cleats, ladders footed by a second person, **no roof work in ice or wind** |
| **Warm-up shelters** | CO from stoves and engines | **Ventilate; no engine running in a closed shelter** |
| **Frozen pipes, tanks and cylinders** | Bursts; **never thaw with a flame near fuel** | Thaw slowly with warm cloths from the tap end |
| **Moving heavy loads on snow** | Sleds run away downhill | **Rope brake or snub post** (3.8) |

### 4.18 Explosives, ammunition, fireworks and other energetic items: **recognise and avoid only**

Central Alberta has **mines, quarries, seismic crews, oilfield service companies, farms and hunters**, so such materials **may be found**. **This chapter gives no guidance beyond recognition and avoidance.**

- **Signs:** TDG **orange** placard (class **1**), **"EXPLOSIVES"** signs, **locked steel magazines** (often on lonely sites), labelled cartons, flares, **detonator or "blasting cap" boxes**, perforating equipment in oilfield yards, **fireworks displays**, ammunition boxes.
- **Rules:** **do not touch, move, open, shake, heat, hit or burn.** **Do not take them as "useful".** **Mark the site** with the hazard code (Vol 1 Ch 6) and **tell the group**. **Keep away from radios** (a transmitting radio near some detonators is a hazard), **open flames and static** (**[VERIFY]**).
- **Old or damp explosives can become more dangerous.** That is a reason to **leave them**, not to "clear" them.

### 4.19 Old chemical stockrooms and unknown containers

- **Where:** school science rooms, hospital labs, college stores, old farm sheds, hardware back rooms, pharmacies, vet clinics.
- **Recognise as "do not open or move":** **crusted or crystallised caps; bulging or rusted lids; unlabelled jars; very old glass bottles; containers of ether or other solvents that are decades old; containers with white crystals around the cap; metal drums with unreadable labels; anything in a cabinet marked "poison" or "explosive".** Peroxide-forming solvents and old reagents can become **shock- or friction-sensitive**; opening or twisting a stuck cap can **initiate** them.
- **What to take:** **glassware (clean, empty), balances, thermometers, microscopes, burners, stands, notebooks**; **leave reagents** unless the labels are **clear, intact and the container is recent and sealed** (and even then, take only what Vol 4 Ch 6 and Vol 7 Ch 3 say you need, e.g. **sulphur, charcoal, salt, soda, lime**, **not** a random shelf).
- **Record the location** and **mark the door**.

### 4.20 Abandoned and orphan well sites, pipelines and oilfield facilities

- **Wellheads** (Christmas trees: valves and gauges on a stub of pipe), **pump jacks ("nodding donkeys")**, **tank batteries**, **flare stacks**, **compressor buildings**, **"line heaters"**, **separators**.
- **Dangers:** **H₂S (sour gas)**, **hydrocarbon vapours**, **stored pressure**, **hot surfaces**, **chemicals**, **spills that contaminate water**, **pump jacks that can start by themselves from stored energy or a remaining power source** (counterweights, gas engine).
- **Rules:** **do not open or tamper with anything.** **Do not climb tanks.** **Do not light a flame, strike steel, start an engine or smoke within 100 m of a tank battery or wellhead.** **Approach from upwind and uphill.** Treat any **"H₂S"** or **"SOUR"** signage, any **rotten-egg smell**, any **hissing or spray** as **leave now**.
- **Alberta context:** thousands of wells and pipelines, often unmarked in the field; the **county or rural-municipality maps and land-ownership atlases** (**salvage Tier A in the library, 2.4**) show well and pipeline rights-of-way **[VERIFY]**. **Buried pipelines** may be **under pressure with sour gas**; **never dig or drive stakes along a right-of-way** without checking maps and signs.

### 4.21 Mould in water-damaged buildings and long-closed freezers

- **Mould**: see **4.10**. **P100** and goggles; **no eating** in the area; **remove porous materials** (carpet, drywall, mattresses, books) **only if you need the space**, outdoors, wet.
- **Freezers and fridges with spoiled food** (a house or store where power failed months ago): **the smell is overwhelming, and the contents can be liquefied and slick**. **Do not open indoors.** **Tape shut, carry out (two people), and bury, or leave closed in a cold outbuilding until you can deal with it** (Vol 3 Ch 2). **Wear gloves, goggles and a P100 respirator** if you must open one. **Leave the appliance outdoors for a month before reuse.** The **rubber seals** and **insulated cases** are salvage items **after** cleaning with **dilute bleach (1:10)** and airing.

### 4.22 Warm-season hazards

- **Wildfire smoke and fire**: stay **away** from burning areas; **smoke** hazards; **radiant heat**; **roads cut**.
- **Thunderstorms**: lightning on roofs, wires and tall metal; **hail on glass**.
- **Wasps and hornets** in sheds and eaves: **check before reaching into dark corners**; keep an **epinephrine auto-injector** where a team member is allergic (their decision; Vol 3).
- **Ticks** (present in parts of Alberta): **check skin and clothes after bush or long-grass work**; **remove a tick promptly with fine tweezers** (Vol 3).
- **Heat stress** in metal buildings: water, shade, breaks.
- **Spiders and snakes** are a **minor** risk in central Alberta (no dangerous snakes in the parkland; **garter snakes harmless**).

### F6 Extended UN-number card (recognition only, **[VERIFY by label]**)

| UN number | Material | Note |
|---|---|---|
| **1005** | Anhydrous ammonia | Farm fertiliser tanks; toxic gas |
| **1017** | Chlorine | Water plants, pools; toxic gas |
| **1053** | Hydrogen sulfide | Sour gas; leave |
| **1072** | Oxygen, compressed | Fire promoter |
| **1001** | Acetylene, dissolved | Welding; keep upright |
| **1978** | Propane | Heavier than air |
| **1075** | Liquefied petroleum gases (LPG) | Propane/butane mixes |
| **1971** | Natural gas / methane, compressed | Lighter than air |
| **1202** | Diesel fuel | Also heating oil |
| **1203** | Gasoline | |
| **1223** | Kerosene | |
| **1863** | Jet fuel | |
| **1170** | Ethanol | |
| **1230** | Methanol | **Toxic**; also washer fluid |
| **1789** | Hydrochloric acid | Corrosive |
| **1830** | Sulfuric acid | Battery acid |
| **1824** | Sodium hydroxide solution | Lye; corrosive |
| **1791** | Hypochlorite solution | Bleach |
| **2014** | Hydrogen peroxide solution | Oxidiser at high strength |
| **2067** | Ammonium-nitrate-based fertiliser | Oxidiser; keep **dry and away from fuel** |
| **3480** | Lithium-ion batteries | **Class 9**; fire risk |
| **1950** | Aerosols | Pressurised; heat |
| **1006 / 1066 / 1013** | Argon / nitrogen / carbon dioxide | Asphyxiants (non-toxic, **displace oxygen**) |

**If you cannot identify the placard, treat the tank or vehicle as dangerous.**

---

## Part G — Deeper site material

### G1 Hospital, clinic and pharmacy: a more careful sequence

**Principles.** (1) **Patients and staff first**; **never strip a ward that still has patients.** (2) **Supplies in order of life-saving value and time-sensitivity.** (3) **Record and secure** controlled drugs. (4) **No dose guesses** from memory or from veterinary labels (Vol 3 Ch 3).

| Category | What to take | What happens to it | Notes |
|---|---|---|---|
| **Dressings, gauze, bandages, tape, gloves** (sealed) | All | Long-lived if dry | Tier A |
| **Sterile instruments** in **sealed packs** | All | **Do not open a sealed pack to "look"**; once opened it is no longer sterile | Vol 3 Ch 5 |
| **Antibiotics: dry tablets and capsules** (e.g. penicillin-type, cephalexin-type, SMX-TMP, metronidazole, ciprofloxacin-type) | Take the **sealed blister packs and bottles with labels** | Most **keep much of their strength past the printed date** if cool and dry **[VERIFY]**; **a weak dose breeds resistance** | **Do not use outdated tetracycline-type** drugs (old degraded tetracycline can be harmful); modern doxycycline is a different case but **[VERIFY]**. **Never guess doses** (Vol 3 Ch 3) |
| **Liquid suspensions** (children's antibiotics) | Take but treat as **short-lived** | Often **unusable within weeks** after mixing; unmixed powder may last longer | |
| **Pain medicine** (acetaminophen, ibuprofen, aspirin) | All | Keep well | **Different drugs; different cautions** (Vol 3 Ch 3) |
| **Insulin, vaccines, biologics, eye drops, many injectables** | Take only if **cold-chain was kept**; otherwise **write "suspect"** | **Insulin out of refrigeration: generally good for about four weeks (unopened vial, room temperature) and degrades in heat or freezing [VERIFY]** | Keep for those who need it **if** potency can be checked by effect |
| **Epinephrine auto-injectors** | Take | **Lose potency; discoloured or cloudy = discard** | Life-saving for allergic reactions |
| **Nitroglycerin tablets** (heart) | Take | **Lose potency quickly after the bottle is opened; need a tight glass bottle** | |
| **Oral rehydration salts, salt, sugar** | All | Long-lived | Tier A |
| **Opioids, sedatives, stimulants** (controlled) | Take **immediately** into **locked storage**; **count and log** | Dry tablets keep; liquids shorter | Vol 8 Ch 2; Vol 3 Ch 6 |
| **Oxygen cylinders, regulators, masks; oxygen concentrators** | Take | Cylinders are fire/pressure hazards (4.6); **concentrators need power** | **No oil or grease near oxygen** |
| **Thermometers (glass, mercury or alcohol), BP cuffs (manual), stethoscopes** | All | | Mercury: sealed jar |
| **Microscopes, slides, glassware, centrifuges (hand)** | All | | Vol 7 Ch 4 |
| **Sterilisers (autoclaves), stainless trays, sinks** | Tier B | Heavy | **Pressure vessels; inspect before use** |
| **AED/defibrillators** | Take (they can save a life from cardiac arrest if you have charged batteries and **unexpired pads**) | **Pads and batteries expire**; a dead AED is a plastic box | **[UNCERTAIN]** |
| **Medical references, drug references, nursing manuals** | **All** | | Tier A |
| **Imaging equipment (X-ray), radiotherapy rooms, nuclear-medicine labs** | **Leave** | | **4.7**; trefoil signs |
| **Biohazard waste, lab cultures, morgue** | **Leave sealed** | | Vol 3 Ch 1 |
| **Sharps** | **Do not handle used sharps**; take **sealed new** ones | | Metal can, tongs |
| **Chemical stores** | **Leave unless labels are clear** (4.19) | | |

**Pharmacy-specific notes.** Keep **tablets in original labelled containers**; **write the date, source and storage history on the container**; **do not mix batches**; **store cool, dry, dark, locked**; **never decant without a label**; **record every dispensing** (**who, what, when, why**). **Veterinary stock** (syringes, needles, wound care, some antibiotics) is **useful** but **dose with a vet reference**, not by "scaling down" (Vol 3 Ch 3).

### G2 Libraries, archives and microforms

- **Order of rescue:** (1) **trade, farm, medical, engineering and science books**; (2) **maps and atlases** (**county ownership maps, Alberta Township Survey sheets, 1:50,000 topographic sheets, aerial photographs**); (3) **dictionaries and encyclopedias**; (4) **textbooks and primers**; (5) **local records, land-title copies, church and school registers**; (6) **fiction, poetry, music, religious texts of every tradition** (**morale and memory**, Vol 8 Ch 6).
- **Microfilm and microfiche:** **libraries and government offices often held newspaper and records archives on microfilm.** A **polyester-based film** can last **a century or more** in cool, dry storage; **old acetate film** can suffer **"vinegar syndrome"** (smells of vinegar; curls and degrades; **don't store beside good film**) **[VERIFY]**. Reading needs only **light and a magnifier**; **a reader with a lamp is a bonus**. **Take the readers, the lamps, the lenses and the spare bulbs** along with the film.
- **Wet or frozen books:** **in an Alberta winter, books that froze while wet are stabilised** (mould cannot grow while frozen). **Keep them frozen** until you can dry them. To dry: **thaw slowly in a cool room with good air, stand books on their tail edge with pages fanned slightly, interleave with absorbent paper (unprinted newsprint or blotting paper) and replace it often; do not use heat or direct sun**. **Mouldy books**: dry first, then **brush outdoors with a soft brush wearing a P100**; do not use bleach.
- **Packing for transport:** **flat, spine down, in cartons or wooden crates with paper between layers;** **lids on**; **labelled by subject and source**. A **banker's box holds 15–20 hardcover books** and weighs **about 15–25 kg**.
- **Do not duplicate**: **one good copy of each, with a second at another site** (Vol 7 Ch 6; Vol 10 Ch 5).

### G3 School science rooms and school shops

- **School shop** (wood and metal shops, auto shops, home economics): **often better stocked than a hardware store for tools, hand tools, files, vices, sewing machines, ovens.** **Take the manuals, project plans and teacher's guides.**
- **Science room:** **take** glassware, balances, thermometers, microscopes, hand lenses, magnets, wire, batteries, bell wire, meters (galvanometers, voltmeters), **the textbooks and lab manuals**, **hot plates** (if you have power), **tongs, crucibles, mortars**.
- **Leave** reagent cabinets (4.19). Note them on the site sheet; **the chemical store may help much later with trained people** (Vol 7 Ch 3).

### G4 Fire hall

- **Hand tools** (axes, pike poles, pry bars, bolt cutters, hand saws), **hose and fittings** (**canvas and rubber, plus couplings**), **portable pumps** (**outdoor use, fuel**), **ladders**, **extinguishers** (**pressure vessels; inspect**), **rope, harnesses**, **lights**, **turnout (bunker) gear** (**warm, durable**), **first-aid**, **radios**.
- **Air cylinders (SCBA)**: **high-pressure cylinders (about 300 bar for composite types [VERIFY])**; **only usable by trained people**; **cylinders have dated test marks and can fail if corroded or damaged**; **refill requires a compressor and clean air**. Treat as **"keep for trained rescue use only"**, not as scuba gear.
- **Foam concentrates** may contain **PFAS or other chemicals**: **do not use on food crops or near drinking water; leave sealed**.

### G5 Water-treatment and sewage plants

- **Chlorine**: plants often hold **one-tonne chlorine cylinders (or smaller)** or **hypochlorite tanks** and **sulphur dioxide or other chemicals**. **A leak makes a heavy, yellow-green choking cloud that follows the ground**. **Do not enter a chlorine room or open a chlorine cylinder.** **Mark and leave.** Upwind and uphill if you smell chlorine.
- **Sewage plants and lagoons** release **H₂S and methane**; **manholes and wet wells** are **confined spaces** (4.9): **do not enter**.
- **What to take if safe (outside the chlorine/chemical rooms):** **pumps, motors, valves, fittings, pipe**, **tools in the maintenance shop**, **spare parts and manuals**.
- **Water continuity**: the town's **water tower** and **reservoirs** are **a stored water supply** — **do not draw from a pipe that might be contaminated without treatment (Vol 1 Ch 1)**; **treat and boil** water from **any** salvaged supply.

### G6 Arenas, curling rinks and rink refrigeration

- **Ammonia refrigeration** is common in older arenas and rinks. **A leaking plant room** can release **ammonia**; **do not enter the plant room**. **Rink ceilings and roof trusses** are **big-span timber or steel** (4.1): **collapse risk**.
- **Take only from outside areas** or **after a roof check**: **lighting, benches, tools, skate sharpeners**, **maintenance-shop tools**, **concession equipment**, **first-aid supplies**.

---

## Part H — Batteries, fuel and wire: tests and budgets

### H1 Lead-acid batteries: state-of-charge and health tests

**Open-circuit voltage** (rested at least **several hours**, no load, **20 °C**) for a **12 V** lead-acid battery **[VERIFY by your own meter and a surviving reference]**:

| State of charge | Voltage (12 V battery) | Hydrometer specific gravity (flooded cells) |
|---|---|---|
| 100 % | **12.6–12.8 V** | about **1.265–1.280** |
| 75 % | about **12.4 V** | about **1.225** |
| 50 % | about **12.2 V** | about **1.190** |
| 25 % | about **12.0 V** | about **1.155** |
| 0–10 % | **11.9 V or less** | about **1.120 or less** |

**Reading these:**
- **Cell-to-cell difference in specific gravity of more than about 0.050** after a full charge means **one bad cell** (**dying battery**).
- **Cold lowers the reading**; **correct for temperature** if you have a reference **[VERIFY]**.
- **A battery that will not hold 12.4 V after hours of charging** is **sulphated or damaged**; use it **only for non-critical jobs**.
- **A "home-made hydrometer"**: a glass tube with a rubber bulb and a floating bead (some **antifreeze testers** are close; **not a perfect substitute**).
- **Frozen battery**: **never charge it** (4.5, 3.5). **Thaw it indoors to room temperature slowly**, **inspect for cracks and bulges**, then test.
- **Load test (crude):** connect a **known load (e.g. a 55 W halogen headlamp, ≈ 4.6 A)** **[UNCERTAIN]** and **watch voltage over 15 minutes**: a **healthy** battery stays **above about 12.0 V**; a **tired** one drops quickly.
- **Charging, equalising and rebuilding:** **Vol 5 Ch 3**. **Only charge outdoors or in a well-ventilated place; hydrogen gas is explosive.**

### H2 Fuel budget: a worked example (central-Alberta town, **[UNCERTAIN]** figures)

**The question:** *we have found three underground fuel tanks at a service station and a large farm diesel tank. How should we use fuel so that it lasts?*

**Step 1 — Estimate what you have.** Underground station tanks often hold **tens of thousands of litres**; for the example, **one 30,000 L diesel tank** (**jar-test it; sample from the pump line and the fill pipe**).

**Step 2 — Decide uses by priority (cross-ref Vol 5 Ch 2, Vol 9 Ch 5):**
1. **Seeding and harvest** (the job fuel exists for).
2. **Pumping water** (when hand or wind or water power is not yet built).
3. **Generators** for **medical and communications** (short hours).
4. **Moving heavy salvage** once.
5. **Not joyriding**.

**Step 3 — Rough budget.** A mid-sized **diesel tractor (about 75 kW / 100 hp)** at moderate field load burns **roughly 10–15 L/h [UNCERTAIN]**. Suppose a community needs **200 tractor-hours per year** (seeding, harvest, haying, hauling): **200 h × 12 L/h = 2,400 L/yr**. **30,000 L** is then about **12 years of tractor use** **if it stays good**, **which it will not** (diesel ages: **1–5 years in a clean cool tank; shorter if wet, warm or contaminated**). **So the practical plan is:** draw **2–4 years' worth** into **sealed, small, clean, cold, labelled containers**, **filter** it, **treat** it if you have an additive, and **use the oldest first**. **Gasoline** is **shorter-lived**; **use it first** for **chainsaws, generators and small engines**; **keep it cold and sealed**. **Tell the group the total in the log (Vol 8 Ch 3) so that no one thinks it is unlimited.**

**Step 4 — Winter diesel.** **Summer-grade diesel waxes at about −10 to −15 °C.** If a tank holds summer-grade fuel, **blend with kerosene or heating oil, store warm, or use engine block heaters and a heated fuel tank; test small batches [VERIFY ratios locally]** (3.4).

**Step 5 — Stop when fuel is bad.** **Do not feed sour, cloudy, black or slimy fuel to a good engine.** Use **old fuel** in **stoves, lamps, fire-starter, or burn pits** (outdoors).

### H3 Copper and wire yield, and what to keep intact

| Source | Typical yield (approx.) | How to take |
|---|---|---|
| **Small house wiring** | A few hundred metres of 14/2 or 12/2 cable; **1.7 kg of copper per 30 m of 14/3 with ground (about 56 g/m)** | **Breakers off or service cut**, pull from walls, **strip by knife, not by fire** |
| **Large cable (service entrance, feeders)** | **Kilograms per metre** | **Cut dead only** (4.5); keep **long lengths** |
| **Motors and transformers** | **Fine enamelled wire**: **motor windings are the best source** | **Take whole; rewind (6.12)** |
| **Alternators and starters** | Wire, magnets, bearings, **a ready-made generator head (Vol 5 Ch 3)** | Take whole |
| **Appliances (washers, dryers, fridges, microwaves)** | Motors, wire, **magnets, springs, steel sheet** | **Microwave capacitors: do not open (4.5)**; fridges: **refrigerant, isobutane (3.1)** |
| **Plumbing** | **Soft copper pipe**, fittings | **Lead solder; flush** (A13) |

**Keep it as it was:** **label every coil, roll or length with its gauge and length**; **do not cut it into short pieces**; **store dry and off the floor**. **Copper is money and a generator.**

### H4 Heavy-load reference (add to **1.5**)

| Item | Approx. weight |
|---|---|
| **205 L (45-gal) steel drum**, empty | about **18–25 kg** |
| **205 L drum full of diesel** | about **170–200 kg** (diesel 0.84 kg/L → **172 kg** of fuel, plus the drum) |
| **205 L drum full of gasoline** | about **150–175 kg** (0.74 kg/L → **152 kg** of fuel, plus the drum) |
| **1,000 L plastic tote (IBC) of diesel** | about **840 kg of fuel** plus tote and cage (**about 900–950 kg**) |
| **Propane "100 lb" cylinder (45 kg)** | about **45 kg propane + 30–35 kg steel** **[VERIFY]** |
| **Small square hay bale** | about **18–25 kg** (wet: much more) |
| **Dry spruce lumber** | about **450 kg/m³** (wet or green: **700 kg/m³ or more**) |
| **Concrete** | about **2,400 kg/m³** |
| **Steel** | **7.85 t/m³** (3 mm plate ≈ **23.6 kg/m²**) |
| **Cast iron** | about **7.2 t/m³** |
| **Large animal (cow) carcass** | **500 kg and up**: do not try to "lift" |
| **Banker's box of books** | **15–25 kg** |

---

## Part I — Lifting and rigging gear inspection; grinding wheels

**Never lift people. Never stand under a lifted load. If you cannot estimate the load, do not lift.** Proof-load testing and the shop-quality system are in **Vol 9 Ch 2 §10**; mechanics in **Vol 7 Ch 2**.

### I1 Wire rope, chain, hooks and ropes: retire criteria (planning figures **[VERIFY against a surviving rigging handbook]**)

| Item | **Retire if you see ...** | Notes |
|---|---|---|
| **Wire rope** | **Six or more randomly distributed broken wires in one rope lay length, or three broken wires in one strand in one lay length**; **kinks, "birdcaging" (strands opened outward), crushed or flattened sections, heavy rust pitting, heat damage or welding spatter, diameter noticeably reduced (about 5–7 % or more)** | Count wires at the **worst spot**; **ends and the section over the sheave wear first** |
| **Chain** | **Stretched links (gaps and links elongated, often about 3–5 % or more of length), twisted, bent or nicked links, cracks, gouges, welded repairs, heat discolouration, wear at bearing surfaces (reduces link thickness by about 10 % or more)** | **Never weld or heat a hardened alloy chain**; **never use a chain with a knot or bolt in it**; **do not shock-load cold chain** (4.17) |
| **Hooks** | **Throat opening increased (about 15 % or more), twisted (more than about 10°), cracks, worn or nicked bearing surface, bent shank**; **the safety latch missing** | A hook that is **opened out** will **let the load slip** |
| **Shackles, rings, turnbuckles** | Bent pin, **stretched or worn body**, **thread damage**, **deformation** | **Pin should be fully threaded or fully seated** |
| **Fibre rope (manila, sisal, hemp)** | **Glazed, hard, stiff or brittle in places; cut strands; heavy mildew/rot; bleached or weakened from sun; chemical or acid damage** | **Pull-test a short sample to destruction** to judge strength; **do not use as a lifting sling if in doubt** |
| **Synthetic webbing and slings** | **Cuts, frayed edges, melted spots, UV-faded and stiff, chemical damage, torn stitching** | **Seat belts are not rated for lifting** |
| **Pulleys and blocks** | Cracked sheave or cheek, **sheave groove worn to a sharp edge**, bent axle, **seized**, **cracked casting** | A cracked block **can fail suddenly** |

**Safety factors.** Plan a **working load limit** of **about one-fifth of the breaking strength for wire rope and chain slings** and **keep loads well under that when the equipment is old or of unknown grade** **[VERIFY by handbook]**. If you do not know the rating, **test it by proof-loading from a safe distance** to **1.5–2× the planned working load** (Vol 9 Ch 2 §10.1), **inspect**, and **write down the result**; **do not use it for a load over that figure**.

**Rigging rules:** **angled slings carry more load per leg** (a 60° leg angle is ok; a **very low angle can multiply the load** so that each leg carries **several times** the load/2). **Keep sling angles above about 60° from horizontal** where possible. **Pad sharp corners** (a sling on a sharp edge **cuts** at a fraction of its rated load). **Anchor the tackle on something that can carry several times the load.** **Stand outside the line of any rope or chain under load.**

### I2 Grinding wheels and stones: inspect before you mount

**Wheels explode.** A cracked or overspeed wheel can **throw pieces at lethal speed**.

1. **Ring test (vitrified wheels):** suspend by the arbor hole on a finger or a cord, **tap lightly on the side with a non-metallic tool** (wood handle). **A clear "ring" = sound; a dull thud = cracked; do not use.** (Resin-bonded wheels do not ring clearly and **need visual inspection**.)
2. **Check the label for maximum speed (rpm) and that your grinder is below it.** **If the label is missing, do not mount the wheel on a fast power grinder**; use it on a **slow hand- or foot-turned grindstone** where speeds are low **[UNCERTAIN]**.
3. **Check the fit:** the wheel should slide on the arbor **freely but without slop**; flanges must be **flat, clean, and at least about one-third the wheel diameter**; **soft washers (blotters) on both faces** **[VERIFY]**.
4. **Run a new mount at no load for about 1 minute behind a guard with everyone standing aside** (not in line with the wheel).
5. **Do not grind on the side of a straight wheel.**
6. **Storage:** dry, flat or on edge in racks; **resin- and rubber-bonded wheels degrade with age** (their useful life is **limited**; **discard if old and unlabelled**); vitrified wheels last much longer if undamaged.
7. **Natural sandstone grindstones** (farm and hand-powered): **check for cracks, never use a cracked stone, keep it from freezing wet (water in a stone splits it)**; **wear eye protection.**

---

## Part J — Reverse engineering, deepened (6.13–6.22)

*These sections extend **6.1–6.12** of the main chapter. Gear-making, heat treating and casting details are in **Vol 9 Ch 2**, **Vol 4 Ch 2** and **Vol 4 Ch 3**; this addendum teaches how to **work out what the original was** so that you can copy it.*

### 6.13 Fits and tolerances in plain language

A **tolerance** is how much a dimension may vary. A **fit** is how two mating parts relate: **clearance** (shaft smaller than the hole), **transition**, or **interference** (shaft larger than the hole: a press fit). Without standard tolerance tables, use these **planning values per 25 mm (1 in) of nominal diameter**, **[UNCERTAIN]**, **always confirm by trial**:

| Job | Fit | **Planning value (per 25 mm of diameter)** | Notes |
|---|---|---|---|
| **Slow shaft in an oiled bronze or babbit bearing** | Running clearance | **0.025–0.075 mm** | **Tighter for light, fast, clean shafts; looser (up to ~0.1 mm) for dirty, slow, hot or poorly oiled work** |
| **Sliding fit (a lathe tailstock quill, a gib)** | Close sliding | **0.01–0.03 mm** | Needs good finish |
| **Locating fit (a pin in a hole)** | Transition | **about 0 ± 0.01 mm** | Often finished by reaming |
| **Bronze bushing in an iron housing** | **Light press** | **0.025–0.05 mm interference** | **See A2.** Chill the bushing, warm the housing slightly |
| **Wheel hub on a shaft (keyed)** | **Medium press** | **0.02–0.05 mm interference** | Add a **key** and a **set screw**; see 6.3 (key softer than shaft) |
| **Shrink-fit ring or tyre** | **Heavy interference** | **Use a measured calculation or trial on scrap** | **Do not guess**; split rings are unsafe if wrong |
| **Gear on a shaft (slip with key)** | Close running | **0.01–0.04 mm** | Check that it slides |
| **Cylinder and piston (hand pump)** | **Running with a leather or packing seal** | **Leather seal takes up clearance; keep bore round to ±0.1 mm** | See **6.9** |

**Allow for wear when you copy.** A worn shaft or bore is **not** the original size. **Measure the least-worn area** (the unloaded end of a shaft; the end of a bore away from the main contact) and **measure at three places along the length and at two angles (to detect out-of-round and taper)**. **Never copy the worn dimension of a part to a new part** unless you want a **worn-sized** part.

**Temperature.** **Steel grows about 0.012 mm per metre per °C** (12 × 10⁻⁶ per °C). **A 100 mm shaft warmed by 30 °C grows about 0.036 mm**, which is bigger than many fits' clearance. **Measure when the part and the gauge are at the same temperature.**

### 6.14 Copying a gear (a worked example)

**Why this matters:** broken or missing change gears, gear train teeth, and drive gears are common failures. **The module (metric) or diametral pitch (imperial) system** lets you work out the original from a **few measurements**. Standard systems and the gear table are in **Vol 9 Ch 2 §9.1**; this is the **reverse-engineering** side.

**Metric (module)**
1. **Count the teeth z.**
2. **Measure the outside diameter OD** (across the tips of the teeth; for an **odd number of teeth** measure across **tip-to-tip carefully** or measure from a tooth tip to the opposite **root** and adjust).
3. **Module m = OD ÷ (z + 2).**
4. **Round to the nearest standard module** (**common: 0.8, 1, 1.25, 1.5, 2, 2.5, 3, 4, 5**). **The "tooth depth" check: 2.25 × m**.
5. **Verify by meshing:** centre distance with a mating gear **C = m(z₁ + z₂)/2** (**Vol 9 Ch 2 §9.1**).

*Example:* a gear has **z = 32** teeth, **OD = 68.0 mm.** **m = 68 ÷ 34 = 2.0.** **Pitch diameter = m × z = 64 mm.** **Tooth depth 2.25 × 2 = 4.5 mm.** **Centre distance with a 48-tooth mate: 2 × (32 + 48)/2 = 80 mm.**

**Imperial (diametral pitch, DP)**
1. Count **z**; measure **OD** in inches.
2. **DP = (z + 2) ÷ OD.**
3. **Round to the standard DP** (**common: 4, 5, 6, 8, 10, 12, 16, 20 teeth per inch of pitch diameter**).

*Example:* **z = 26**, **OD = 3.50 in → DP = 28 ÷ 3.5 = 8.** **Pitch diameter = z ÷ DP = 3.25 in.**

**Do not mix** module and DP gears (**close in some sizes but do not mesh properly**: **module 3.175 ≈ DP 8; module 2.54 ≈ DP 10** for a rough match, **but the tooth form may differ and wear fast [UNCERTAIN]**).

**Tooth form:** most industrial gears use the **20° pressure angle involute** form; **older gears may be 14.5°** (they do **not** mesh well with 20° gears). **Match** by **using a template of a mating tooth** or **checking the flank angle against a protractor**. **Wooden or cast cogs for slow mill work** use the **cog-and-stave method** in **Vol 5 Ch 1 §6**.

**Make the replacement:** cut by hand-filing to a template for **large, slow** gears; **mill with a form cutter and a dividing head** (**Vol 9 Ch 2**); **cast and finish** from a pattern (6.16). **Test mesh with chalk** and **adjust the centre distance** so contact is **mid-tooth**.

### 6.15 Copying a thread and a lead screw; lathe change gears

**Measure a thread's pitch** by laying a **rule across the crests** and **counting threads over a known length**: **imperial**: threads per inch (**TPI**); **metric**: **pitch = length ÷ number of pitches**.

*Example:* **10 threads span 12.7 mm** → **pitch = 1.27 mm** (**20 TPI**, since 25.4 ÷ 1.27 = 20).

**Lathe change-gear arithmetic (simple geared lathe)**

**Ratio = (lead-screw turns per spindle turn) = (lead-screw TPI) ÷ (desired thread TPI).**

*Example:* **lead screw 8 TPI; want 20 TPI.** **Ratio = 8 ÷ 20 = 0.4 = 2/5.** So the **driving gear : driven gear** (as given in your lathe's manual) could be **40 : 100** or **20 : 50** (**0.4 either way**). The carriage then advances **0.4 × (1/8 in) = 0.05 in = 1/20 in per turn → 20 TPI ✓.**

**To cut a metric thread on an imperial lathe**, the **famous "127-tooth" gear** is used: **1.5 mm pitch ÷ (25.4/8 = 3.175 mm lead-screw pitch) = 0.47244 ≈ 60 ÷ 127.** So **a gear pair 60:127** gives **1.5 mm pitch to within about 0.0001 mm.** **Without a 127-tooth gear**, **approximate** and **accept a small error** (e.g. **19:40 = 0.475**, an error of about **0.5 %**, **fine for short thread lengths and loose fits, **not** for long lead screws or tight nut fits).

**Copy a lead screw:** **measure the pitch and form** (square, **Acme/trapezoidal**, **V**); **measure major and minor diameters**; **make the nut first as a brass or bronze split nut**; **cut the thread with change gears**, **taking many light passes**; **measure over several threads** to check **pitch error** (**cumulative**; a small error per turn grows over length).

**Wear check:** compare **thread thickness** at **different positions** along the screw; **the middle (most-used) section wears first**.

### 6.16 Copying a part by pattern and casting (allowances)

(Casting methods: **Vol 4 Ch 2**, **Vol 9 Ch 2**. **Always check the original is castable and sound.**)

**Pattern allowances (planning values, **[VERIFY]**):**

| Allowance | Typical value | Why |
|---|---|---|
| **Shrinkage** (make the pattern bigger than the finished part) | **Cast iron ≈ 1 %**; **aluminium ≈ 1.3–1.6 %**; **brass/bronze ≈ 1.2–1.5 %**; **steel ≈ 2 %** | The metal shrinks as it cools |
| **Machining allowance** | **About 2–3 mm** on surfaces to be machined | Rough castings need cleaning up |
| **Draft** (taper on vertical faces) | **1–3°** | The pattern must pull out of the sand |
| **Corner radii** | **Fillets 3–6 mm** | Sharp internal corners crack |
| **Wall thickness** | **Keep even; thick sections shrink and crack** | |

**Make the pattern** from **dry hardwood or a good softwood**, **sealed with shellac or varnish**; **split it** where the mould is parted; **add core prints** for holes; **keep it for further castings**.

**Copying a worn or broken casting:** **the broken half** gives the **inner dimensions**; **make the pattern whole** from **the best half** and a **matching mate**; **never cast a part that is under high stress or that holds pressure** (steam, hydraulics) **without a pressure and proof test**.

### 6.17 A salvaged farm windmill and pump: what to do (worked example)

(Windmill and pump **design** and **building**: **Vol 5 Ch 1 §9**; **well and pump** details: **Vol 6 Ch 4**. This is the **salvage-and-restore** view.)

**What an old farm windmill is:** a **tower (usually a four-leg lattice)** carrying a **wheel (rotor) of many blades**, a **gearbox (back-geared) that turns rotation into an up-and-down stroke**, a **tail vane**, a **furling/brake lever or cable**, a **sucker rod** running down the tower into the well, and a **pump cylinder** at the bottom. **They were built to last 50–100 years** and **many Alberta farms still have them.**

**Step-by-step inspection from the ground:**
1. **Check the surroundings**: **overhead wires**, **ice, wind, a gas well or pipeline on the lease**, **the well cover** (**rotted covers; open wells**).
2. **Look at the tower**: **leg bolts, cross braces, rust, bent steel, foundations (frost heave)**, **the ladder (missing steps, rust)**. **A rusted-out tower is not climbed.**
3. **Look at the wheel and tail**: **bent or missing blades**, **broken tail**, **bird nests**, **"which way would it face?"**.
4. **Listen and watch (in a light wind)** from a safe distance: **does the wheel turn? Does the pump rod move? Is the gearbox noisy or dry?**
5. **At the base**: **pump rod (sucker rod) wear**, **the stuffing box or packing**, **the pipe**, **the tank or trough**, **leaks and freeze damage**.

**Climbing (only if you must, and only on a calm day above about −15 °C):** **harness, two ropes, a second climber or two ground crew, tools tied to the climber, no climbing on ice or in wind, and **never** work with the wheel unfurled.** **Furl it first from the ground (pull the lever or cable), lock the brake, and **tie it off**.** **If the tower is in doubt, don't climb;** instead **tip or drop it deliberately with a plan (and a lot of room)** or **salvage the pump and rods from the well**.

**What to take (in order):** **leathers (cup seals), valves, the pump cylinder (brass-lined is best) and drop pipe, sucker rod, gearbox (for the gears, bearings and oil), blades (a good template for copying)**, then **the tower steel**.

**Typical repairs (see 6.5, 6.9, 6.11):** **new leathers**, **new bushings**, **fresh oil in the gearbox (Alberta winter: use a **light oil that flows when cold**; heavy grease stiffens and stops the machine in January)**, **blade straightening or replacement from sheet to a template**, **new rod couplings**, **re-leaded or re-tarred joints**. **Check the "cold" handling** of **old oils and greases** — **they may have gelled** (**warm and replace**).

**Well hygiene:** **a well opened for salvage is a contamination point**; **close it**, **disinfect (Vol 1 Ch 1; Vol 6 Ch 4)** and **cap it** before leaving.

### 6.18 How to draw a part so someone else can make it

**A good part sketch (on paper) has:**
1. **A title, material, quantity, and date.**
2. **Views:** **front, top and side**, **a section cut if there is a hole or recess**.
3. **Dimensions from a reference edge (datum), not chained end to end** (**errors add up if you chain**).
4. **Centre lines** for holes and shafts.
5. **Tolerance notes** (e.g. **"bore 25.00 +0.03 / −0.00"** or **"press fit"**).
6. **Thread callouts** (**"3/8-16 UNC"**, **"M10 × 1.5"**) and **depth**.
7. **Surface finish note** (**"ground"**, **"turned"**, **"as cast"**).
8. **Heat-treatment note** (**"hardened and tempered to blue"**).
9. **Mating-part reference** (**"fits shaft part 14"**).
10. **Sketch-by-measurement caution** (**"as measured; original worn at A"**).

**Part card (keep with the machine notebook):**

| Field | Example |
|---|---|
| Part no. / name | **P-014 Cross-slide nut** |
| Machine / location | Lathe L-1 |
| Material (tested) | **Bronze** (spark: none; magnet: no) |
| Key dimensions | **ID 16.0 mm; OD 28.0; L 22; thread 8 TPI Acme left** |
| Fit / tolerance | Running on screw; backlash ≤ 0.2 mm |
| Made by / date / lathe used | A. B. / 02 Dec / L-2 |
| Source / copy of | Worn original (Part N-014-old) |
| Tested | Fits; 50 h run OK |
| Spares made | 2 |
| Notes | Make from tin-bronze, not lead-bearing brass **[UNCERTAIN]** |

### 6.19 Standardising: choose a local standard and stick to it

1. **One system per community**: **metric or imperial for shafts, bolts and threads** (**both will be found in salvage**).
2. **One master set**: **a labelled drill index, a labelled bolt-and-nut board (a "thread library", 6.8), a labelled gauge block (or steel-ruler) set, a few **go/no-go plug gauges** for the commonest holes.**
3. **A parts board** with **actual samples** of **every bolt, nut, washer, key, pin and bearing size you have**, **each labelled**.
4. **Keep master gauges locked** and **use working copies**.
5. **Teach the community's standard** to every apprentice.

### 6.20 Reading old circuit boards and parts: a first step (benign electronics salvage)

(Electronics theory and building: **Vol 9 Ch 3**; **communications**: **Vol 5 Ch 6**. This is about **recognising and sorting** parts.)

**Resistor colour code (4-band):**

| Colour | Digit | Multiplier | Tolerance |
|---|---|---|---|
| Black | 0 | ×1 | |
| Brown | 1 | ×10 | ±1 % |
| Red | 2 | ×100 | ±2 % |
| Orange | 3 | ×1,000 | |
| Yellow | 4 | ×10,000 | |
| Green | 5 | ×100,000 | |
| Blue | 6 | ×1,000,000 | |
| Violet | 7 | | |
| Grey | 8 | | |
| White | 9 | | |
| Gold | | ×0.1 | ±5 % |
| Silver | | ×0.01 | ±10 % |

*Example:* **yellow–violet–red–gold = 4, 7, ×100 = 4,700 Ω ±5 %.** **Check with a multimeter** (a resistor in circuit reads low).

**Recognising common parts:** **resistors (small cylinders with bands)**, **electrolytic capacitors (cans with a polarity stripe; **can burst if reversed**)**, **ceramic capacitors (small discs)**, **diodes (cylinders with a band at one end)**, **transistors (3-legged)**, **ICs (many-legged rectangles)**, **inductors/coils**, **crystals (small metal cans)**, **relays**, **transformers**.

**Sort and store** by **type and value** in **small labelled boxes**; **record the source board**; **keep boards that still work** (**radios, controllers, chargers**) **whole** rather than stripping them (**a working board is worth more than its parts**).

**Safety:** **remove power and **discharge** capacitors before handling** (4.5); **solder contains lead (wash hands)**; **do not burn boards**; **avoid breathing flux smoke**.

### 6.21 Reverse engineering a failed machine: a systematic fault-finding method

1. **Describe the symptom exactly** (**"it runs but loses power after 10 minutes"**).
2. **List the possible causes** by **system**: **fuel, air, spark, compression, lubrication, cooling** (engines); **supply, switch, winding, bearing, load** (motors); **seal, valve, leather, air leak, inlet** (pumps); **belt, gear, key, bearing, alignment** (drives).
3. **Test the cheapest and most likely cause first**; **change one thing at a time**.
4. **Record** what you did and the result.
5. **If you cannot reproduce or understand it, stop; **do not** "try things" on a hot, pressurised, fuel-wet or electrically live machine**.
6. **Compare with a working twin** (a **second machine of the same type** is the **best teacher**; **swap parts to find the faulty one**).

### 6.22 What to do with machines you cannot understand or run: keep them

**Not every machine is useful now.** **Wind turbines, MRI machines, big presses, robots, CNC equipment, computers** are **beyond early rebuilding**. **Do not destroy them.** **Strip the **motors, bearings, gears, wire, steel, magnets, glass and electronics**, and **keep the **manuals** and the best **whole examples** in a **dry building** for a future generation that can read them (**Vol 7 Ch 6**; **Vol 8 Ch 6**). **Photograph or draw** them if you can (**paper drawings** outlast photos).

---

## Part K — Seasonal calendar for central Alberta salvage

*(Approximate; weather varies year to year. **Daylight figures for Edmonton latitude (about 53.5° N): roughly 7 h around the winter solstice and about 17 h around the summer solstice.** **[VERIFY locally]**)*

| Month | Typical conditions | Salvage focus | Cautions |
|---|---|---|---|
| **Nov** | Freeze-up, short days, first deep cold, snow | **Water, firewood, winter clothing, stoves, batteries charged**; draw fuel | Ice on ramps; **batteries and water freeze**; **frostbite starts** |
| **Dec–Jan** | **−20 to −40 °C**, 7–8 h daylight | **Sled hauls on packed snow**, **indoor work**, **books and records**, **machine work in the shop**, **bone-yard planning** | **Brittle steel (4.17)**; **short shifts**; **CO**; **no roof work** |
| **Feb** | Cold, lengthening days; **Chinook thaws** can **freeze-thaw** snow and ice | **Plan seed and spring work**; **find seed grain** | **Ice and slush**, **roof snow slides**, **roads that thaw then freeze** |
| **Mar–Apr** | **Breakup**: mud, meltwater, **flooded basements** | **Seed grain (dry)**, **tools**, **hand repairs**, **hay**, **indoor sorting** | **Roads impassable**, **meltwater pits**, **collapsing snow-laden roofs**, **ice-out on rivers**, **spring floods** |
| **May** | Seeding window; mud drying | **Seed, tools, fuel for tractors, fencing**, **plant** | **Livestock and farm hazards**; **water in pits** |
| **Jun–Jul** | Long days (**~17 h**), warm, **thunderstorms, hail, wildfire smoke** | **Long trips**; **building salvage**; **solar panels, wire, glass**; **heavy machines on dry ground** | **Heat in metal buildings**, **storms**, **wasps**, **ticks**, **mosquitoes** |
| **Aug–Sep** | **Harvest**, dry; **first frost possible late Aug–Sep** | **Harvest tools, binders, threshing gear, fuel**, **storage containers**, **jars and lids** | **Dust and grain-bin hazards**, **machinery** |
| **Oct** | Falling leaves, frost, **first snow** | **Stock winter fuel and food**, **bring in everything that can freeze**, **preserve** | **Early ice**, **short days** |

---

## Part L — Team roles, ledger and inventory codes

### L1 Roles for a salvage party of four to six

| Role | Duties |
|---|---|
| **Party leader** | Plans, decides go/no-go, **has the authority to call everyone out**, owns the site sheet |
| **Safety officer** | **Surveys, smells, tests floors, watches the weather and the clock**; **can veto**; carries the **STOP card (4.11)** |
| **Outside person ("topside")** | **Never enters**; holds the rope, whistle, flag, first-aid kit and **the tally board** |
| **Pickers (one or two)** | **Select, tag and carry** at the leader's direction |
| **Recorder** | **Logs items, hazards, marks, weights** |
| **Loader/driver** | **Loads the sled or wagon**, **checks the load**, **controls the draft animal or engine** |

**Rotate roles.** **Exhausted people cause accidents.** **No role is "too junior" to call a stop.**

### L2 Inventory codes (one system for the whole community)

**Format:** `[Site code]-[Tier]-[Category]-[Number]`

| Part | Example |
|---|---|
| **Site code** | **HW1** (hardware store 1), **FM12** (farm #12), **PH1** (pharmacy) |
| **Tier** | **A / B / C** |
| **Category** | **T** hand tool, **F** fastener, **W** wire, **E** electric/electronic, **B** book, **M** medical, **C** chemical, **L** fuel/lubricant, **S** seed, **G** glass, **V** vehicle part, **X** machine, **R** rigging |
| **Number** | 001, 002 … |

*Example:* **`HW1-A-T-014`** = hardware store 1, tier A, hand tool, item 014. **Write it on a tag or scratch it on the item.** **Keep a master book** (**one per storekeeper**) and a **copy** at a second site (**Vol 7 Ch 6**).

### L3 Salvage ledger and shares

- **Every item** is **logged in, out, lent, returned or consumed**.
- **Finder's shares and group ownership** follow **Vol 8 Ch 2 §7.4** and **Vol 8 Ch 3** (**lending with deposits**).
- **Controlled drugs, fuel and seed** are **counted regularly by two people.**
- **Never** let one person hold **sole** control of **life-critical** stock (**medicine, seed, fuel, rescue gear**).

---

## Part M — Additional mistakes, checklists and decision trees

### M1 Additional common mistakes (continuing the numbering of Part 7)

25. **Trusting a sealed grain bin or a pit because "it looked fine from the hatch"** (4.14, 2.2).
26. **Using ether-type or other starting fluid in a cold diesel** (fires and engine damage; 4.17).
27. **Treating a cartridge respirator as protection against CO, low oxygen or high H₂S** (Part B).
28. **Reading a battery as "full" at 12.4 V** (A3, H1).
29. **Leaving the retractor/pretensioner in place and cutting only the webbing — or the reverse, cutting the pretensioner** (A4).
30. **Thawing frozen wells, pumps or tanks with a flame near fuel.**
31. **Going up a windmill tower in wind, ice or without a ground crew** (6.17).
32. **Taking a lead "pig" or shielded container because it "looks like scrap"** (4.7).
33. **Using a salvaged chain, rope or sling for a lift without inspecting or proof-testing** (Part I).
34. **Mounting an unlabelled grinding wheel on a fast grinder** (I2).
35. **Copying a worn part's worn dimension** (6.13).
36. **Using a tap drill from memory instead of the table** (A1).
37. **Opening a freezer of rotten food indoors** (4.21).
38. **Moving a gas cylinder by the valve, or in a hot closed vehicle** (4.6).
39. **Cutting or burning "empty" propane bottles or drums that held fuel** (4.6).
40. **Salvaging an unfamiliar farm chemical shed "to see what is there"** (2.2, 4.4).
41. **Failing to mark a hazard and to record it where the next team will see it** (4.13, D4).
42. **Using the wrong-grade diesel in January** (H2, 3.4).
43. **Sending one person for help and leaving the injured one alone in the cold** (C2): pair up, or send two.
44. **Not telling a new team member how to do the respirator seal check** (B2).
45. **Treating salvaged drugs as "expired = useless" or "expired = fine"** instead of **sorting by type and storage history** (G1).

### M2 Additional checklists

**M2.1 Five-minute walk-through (before anyone enters)**

- ☐ Wind direction known; **everyone upwind of tanks, pits and openings**
- ☐ Roofs, walls, wires, tanks, pits, wells, drums and cylinders **looked at from outside**
- ☐ **Smell and listen at the door; ventilate**
- ☐ **Occupants?** (**knock, call**)
- ☐ Fire, flood, collapse signs? **→ do not enter**
- ☐ **Trefoil, placards, "fumigation", "sour" or "explosives" signs? → mark and leave**
- ☐ **Rally point, signals, who goes for help**
- ☐ **Roles and time limit**

**M2.2 Acceptance test cards (one per item class)**

| Item | Accept if ... | Reject or quarantine if ... |
|---|---|---|
| **Tool** | Edges sound, handle tight, no cracks | Cracked head/handle, burred or mushroomed striking face, soft or bent |
| **Battery (lead-acid)** | Case intact; rests ≥ 12.4 V after charge; cells even (H1) | Bulging, cracked, frozen, one dead cell |
| **Solar panel** | Intact glass; in sun gives about the label's open-circuit voltage | Delaminated, broken glass, burnt spots |
| **Fuel** | Clear, no water, clean smell; jar test (3.4) | Water, sludge, sour, black, slime |
| **Wire** | Insulation intact, correct gauge noted | Bare, cracked, burned, unknown |
| **Medicine** | Sealed, labelled, cool/dry history (G1) | Moist, discoloured, crumbled, unlabelled |
| **Book** | Dry, intact binding (or can be dried) | Rotten, mouldy, fire-damaged |
| **Machine** | Turns freely; castings sound; accessories present (6.10) | Cracked castings, seized and rusted, missing key parts |
| **Rope/chain/sling** | Passes I1 inspection | Any retire sign |
| **Respirator filters** | Sealed, in date, intact | Wet, opened and old |

**M2.3 Minimum salvage kit by weight (one party of four, one day, central Alberta winter) [UNCERTAIN]**

| Group | Items | Approx. weight |
|---|---|---|
| **Safety** | 4 respirators + spare filters, 4 goggles, 4 pairs cut gloves, first-aid kit, tourniquets, whistles, flag | 3–5 kg |
| **Tools** | Pry bars (2), bolt cutters, hacksaw + blades, hammers (2), wrenches, pliers, screwdrivers, pole | 12–18 kg |
| **Rope and rigging** | 30 m rope, snatch block, 2 slings, 2 shackles, chain with hook | 8–12 kg |
| **Containers** | Sacks, boxes, 2 lidded buckets, metal can for sharps | 4–6 kg |
| **Warmth and food** | Thermos, food, spare mitts and socks, tarp | 6–10 kg |
| **Records** | Notebook, pencils, chalk/paint, site sheets | 1 kg |
| **Hauling** | Sled or handcart | 10–30 kg |

### M3 Additional decision trees

**11.5 Can I use this lead-acid battery?**
1. **Cracked, bulging or leaking?** Yes → **discard (acid, lead)**, handle in gloves and goggles.
2. **Frozen (ice visible, case bulged, no voltage)?** Yes → **thaw slowly indoors; inspect; do not charge until at room temperature**; if cracked → discard.
3. **Rests at 12.4 V or above after a charge (H1)?** Yes → **use**. **No** → charge slowly outdoors/ventilated; retest next day.
4. **Cells uneven (>0.050 SG apart)?** Yes → **weak; use for non-critical loads only.**
5. **Will it hold voltage under a load for 15 minutes?** Yes → **keep, label date and use.** No → **bone-yard (lead recycling later).**

**11.6 Can I use this medicine?**
1. **Is it labelled, sealed or in its original container?** No → **do not use.**
2. **Is it a liquid, injectable, cream, eye drop, insulin or vaccine?** Yes → **assume short-lived; check storage history; ask Vol 3 for the drug.** No (dry tablet or capsule) → continue.
3. **Colour, smell, texture normal; no moisture or crumbling?** No → **discard**.
4. **Is the dose known from a reliable reference or the label?** No → **do not use** (**Vol 3 Ch 3**).
5. **Is it the right drug for the actual illness?** (**Antibiotics do not treat viral illnesses; do not use them "just in case".**) **Vol 3.**

**11.7 Is this space safe to enter? (Nearly always: no.)**
1. **Is it a pit, bin, tank, silo, well, cellar, culvert or sealed room?** Yes → **treat as a confined space (4.9)**; go to 2. **No** → normal entry rules (11.1).
2. **Is there an urgent, life-critical reason to enter?** No → **do not enter.**
3. **Is the space ventilated (4.15), tested if possible, and is there an attendant outside, a rope and a rescue plan?** No → **do not enter.**
4. **Does the entrant have supplied air/SCBA?** No → **do not enter.**
5. **Yes to all** → **enter briefly; recall at the first sign of trouble.**

**11.8 I smell gas or something is leaking. What do I do?**
1. **Stop. Do not use a light switch, lighter, phone, radio, or start an engine.**
2. **Everyone out upwind and uphill; count heads at the rally point.**
3. **Rotten egg (H₂S): treat as lethal; keep going upwind; do not return.**
4. **Natural gas (sulfur/cabbage odour): close the valve if you can reach it safely from outside; ventilate.**
5. **Propane: stays low; keep out of basements and ditches.**
6. **Do not re-enter until the smell is gone and it has been ventilated for at least 30 minutes; if it persists, mark and leave.**

---

## Part N — Cross-references added in pass 2

| Topic | Where |
|---|---|
| Gears, module and DP tables; heat treating; proof loads | **Vol 9 Ch 2 §9.1, §10.1** |
| Windmill and pump design; cogs and staves | **Vol 5 Ch 1 §6, §9** |
| Well, hand-pump and pump-house details | **Vol 6 Ch 4** |
| Batteries, generators, motor rewinding | **Vol 5 Ch 3**; **Vol 9 Ch 3** |
| Engines (starting, fuels, repair) | **Vol 5 Ch 4** |
| Fuel properties and diesel cold-flow | **Vol 5 Ch 2**; **Vol 9 Ch 1** |
| Mechanized farming and fertiliser (for grain and ammonia hazards) | **Vol 9 Ch 5** |
| Medicines, doses and drug references | **Vol 3 Ch 3**; **Vol 9 Ch 4** |
| Wound care, crush, frostbite, burns | **Vol 1 Ch 4**; **Vol 3 Ch 1** |
| Sanitation, dead animals, well hygiene | **Vol 3 Ch 2**; **Vol 1 Ch 1** |
| Metals tests (spark, magnet, density), toxic metals | **Vol 7 Ch 3 §5** |
| Books, records, drawing and record-keeping | **Vol 7 Ch 6** |
| Law, ownership, controlled substances, shares | **Vol 8 Ch 2 §7.4**; **Vol 8 Ch 3** |
| Cold, shelter and CO | **Vol 1 Ch 2–3** |
| Troubleshooting trees and quick reference | **Vol 10 Ch 2, Ch 4** |

---

## Part O — Status of the "Still uncertain" list from revision pass 1

| # | Item | Pass 2 status |
|---|---|---|
| 1 | Canadian asbestos, PCB, lead-paint, CCA dates | Recalled with reasonable confidence (asbestos ban in force **late December 2018**; last Quebec asbestos mine ended operations **2011**; **PCB** restrictions from **1977** with equipment surviving much longer; **CCA** residential phase-out **end of 2003**; **lead solder in drinking-water plumbing** restricted **late 1980s**). **Still [VERIFY] before quoting as exact.** Practical rule unchanged: **assume pre-1990 buildings have asbestos, pre-1960 have lead paint, pre-1980 electrical gear may have PCBs.** |
| 2 | SLOWPOKE reactor status; plant locations | **Still [VERIFY]**; treat as no-entry (A8). Locate industrial complexes on **local maps** (Fort Saskatchewan, Joffre and many gas plants). |
| 3 | Lead-acid freezing table; silo-gas timing | Freezing table is **consistent with standard references within a few degrees**; **rest remains [VERIFY]**. Silo gas: **highest risk in the first days to weeks after filling**. |
| 4 | Acetylene stand time, cylinder re-test, colours | **15 psi (about 1 bar) gauge acetylene limit** is a **well-established** rule. Stand time and re-test **remain [VERIFY]**. **Colour: use labels; plus thread-handedness clue (A6).** |
| 5 | Diesel blends, ethanol shelf life | **Still [VERIFY] locally**; method (**small test batches**) in **H2**. |
| 6 | Solar voltages and inverter types | Unchanged; **label** governs. |
| 7 | Lathe run-out; bushing fit | **Corrected press-fit (A2)**, **fits table (6.13)**; **all [UNCERTAIN], confirm by trial.** |
| 8 | Tap-drill values | **One error found and fixed (A1)**; **all others re-checked** against the standard drill-size equivalents (**#7 = 5.1 mm; F = 6.5 mm; 5/16 = 7.9 mm; U = 9.35 mm; 27/64 = 10.7 mm; 31/64 = 12.3 mm; 17/32 = 13.5 mm; 21/32 = 16.7 mm**). Suction-lift at Alberta elevations: **about 6 m practical** **[VERIFY]**. |
| 9 | Possible additions | **Windmill worked example added (6.17)**; **STOP/survey/pictogram cards remain text tables** (drawn versions need paper and ink; see **Vol 10 Ch 5**); **measuring-tool diagrams not added** (cannot draw reliably in text). |
| 10 | Duplication check vs Vol 1 Ch 6 §3, Vol 4 Ch 2 Part 0, Vol 5 Ch 3, Vol 10 Ch 2 | **Done in this pass by search**: gear and proof-load material lives in **Vol 9 Ch 2**, windmill/pump design in **Vol 5 Ch 1**, toxic-metal basics in **Vol 7 Ch 3 §5**; **this chapter now points to them rather than repeating**. Overlap in **hazard summaries** (asbestos, PCB, lead) is **deliberate** because the **salvage** context requires it; **future assembly may shorten the Vol 10 quick-reference copies to a pointer.** |

**New items to verify in a later pass:** phosphine clearance and re-release behaviour; lithium AA cold performance; microfilm longevity figures; SCBA cylinder pressures; wire-rope and chain retire thresholds; ISO-style planning values in the fits table; electrolyte-temperature correction for hydrometers.

---

## Part P — Revision log (pass 2)

**Corrections (Part A):** tap drill for 7/16-14 UNC (9.35 mm, not 8.5); bushing interference halved; battery "full" voltage; seat-belt pretensioner caution; fumigant hazard added to farm hazards; fuel-gas left-hand thread clue; extended UN card; vehicle-age lead-solder note; reactor status flag.

**Sections added:** **Part B** protective equipment (what protects against what; respirator seal checks; improvised measures) · **Part C** injury first response and the **reach–throw–tow** rescue rule · **Part D** town triage plan with timings and seasonal changes and a site log · **Part E** farm-yard walk-through, farm-shop priorities, **tractor go/no-go**, livestock water quantities · **4.14–4.22** (phosphine fumigants, improvised ventilation, fire-damaged sites, cold-weather hazards table, **explosives/ammunition recognition-and-avoid only**, old chemical stockrooms, orphan wells and pipelines, mould and spoiled freezers, warm-season hazards) · **Part G** hospital/pharmacy table, library and **microfilm**, school shop and lab, fire hall (SCBA caution), water and sewage plants (chlorine), arenas (ammonia) · **Part H** battery state-of-charge and hydrometer table, worked **fuel budget**, copper yield table, heavy-load reference · **Part I** wire-rope/chain/hook/rope retire criteria, safety factors and sling angles, **grinding wheel and stone inspection** · **6.13–6.22** (fits and tolerances, **copying a gear** with arithmetic, **thread pitch and lathe change gears** including the 60:127 metric ratio, pattern allowances for casting, **salvaged windmill and pump**, drawing a part and a part card, standardisation, resistor colour code and parts sorting, fault-finding method, keeping machines you cannot yet use) · **Part K** seasonal calendar · **Part L** team roles, inventory codes, ledger · **Part M** additional mistakes (25–45), checklists (walk-through, acceptance cards, minimum kit) and decision trees (11.5–11.8).

**Arithmetic checked by running it:** gear module (68 ÷ 34 = 2.0), diametral pitch (28 ÷ 3.5 = 8), change-gear ratio (8 ÷ 20 = 0.4 = 40/100), metric-on-imperial ratio (1.5 ÷ 3.175 = 0.47244 ≈ 60/127), fuel weights (205 L diesel = 172 kg; 1,000 L diesel = 840 kg), 3 mm steel plate (23.6 kg/m²), 3 mm glass (7.5 kg/m²), hand-pump stroke volume (424 cm³ = 0.42 L), U drill (0.368 in = 9.35 mm).

**Not done on purpose:** **no content trimmed** (no length cap); **no guidance on weapons, explosives or pathogens** (explosives, ammunition and radiological sources are **recognise-and-avoid** only); **no drawn figures** (text tables only); **no dosing** (drug doses are always deferred to Vol 3 and to labels).

**Honest limits.** Many numbers here are **planning figures from general knowledge**, **not measured in your area**. **They are flagged [UNCERTAIN] or [VERIFY]** and **should be confirmed by trial, by label, or from a surviving reference book** before a life or a machine depends on them. **When in doubt, leave it, mark it, and come back with more knowledge.**
