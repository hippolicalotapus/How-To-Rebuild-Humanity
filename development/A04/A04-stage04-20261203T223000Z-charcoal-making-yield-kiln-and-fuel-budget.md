# A04 — Making charcoal: earth-mound kiln, yield and wood budgets, burn control and fuel planning

Additive draft, UTC 2026-12-03. Proposed placement: quantitative companion to original Vol04 Ch2 Part 1 (§1.2 mound or pit method, §1.4 charcoal budget). Originals untouched. Verification level: **Draft; source-supported (FAO yield, mound geometry, burn stages); calculation-checked arithmetic** (review/calc/a04_charcoal_checks.py, output in a04_charcoal_checks.out.txt). No burn has been carried out by the author, no specialist has reviewed it, no print proof exists. Scope: making lump charcoal for forge, bloomery and glue/crucible work in a community smithy. Not a procedure for making any other product.

Cross-references: Vol04 Ch2 Part 0 (safety, carbon monoxide), Part 1 (fuel), Part 2 (forge), Part 6 (bloomery); development/A04/A04-stage02 (heat-treatment fuel budget); development/A04/A04-stage03 (bloomery charcoal ratios 4 to 7 kg per kg bloom); development/A01 stove, chimney and carbon-monoxide chapter (CO limits and symptoms); Vol02 Ch6 (coppice woodlot); Vol05 Ch2 (full charcoal and fuel economics, as cited by the original); development/D10 Ch1 (weighing); Figure A04-F04 (development/illustrations/A04/A04-F04-charcoal-earth-mound-section.svg).

## 1. Purpose
Every operation in this volume that reaches iron heat (forge, bloomery, tempering plate, crucible) depends on charcoal. Part 1 tells a crew how to build a mound and says to expect 10 to 20 % yield. It does not say how big a mound to build for a given job, how much wood to cut and dry, how the yield varies, what wet wood costs, how to read the burn, or how to store the product. This chapter gives those numbers and a paper log so the first burn is planned rather than guessed, and so every later burn improves on the last.

## 2. Principles
1. **Charcoal is wood with the volatile part driven off in too little air to burn.** Heat dries the wood (to about 100–120 °C), then at about 270 °C the wood begins to decompose and gives off heat itself (exothermic stage), reaching 500–700 °C when carbonisation is complete (FAO Forestry Paper 63, ch. 6, consulted 2026-12-03). After that stage, any air that reaches the hot charcoal burns it to ash.
2. **A mound is a controlled partial burn.** About a fifth to a quarter of the mass of dry wood is kept; the rest leaves as water, gases and smoke, and some wood is burnt to supply the heat. Air is let in only where and as much as needed.
3. **Yield is a range, not a constant.** FAO gives 1 tonne of charcoal from 4 tonnes of air-dry wood as good practice and 1 from 6 as more common. That is 25 % and 16.7 % by mass. The original Part 1.2 says 10–20 %. These agree at the low end; first burns should be planned at the low end.
4. **Water costs wood.** Every kilogram of water in the wood must be heated and evaporated by burning some of the charge (§7.5).
5. **Seal, watch, close.** Seal the cover, watch the smoke, feel the walls, close all openings the moment the smoke thins. Most failures are an air leak at the wrong time.
6. **Carbon monoxide and fire are the hazards.** Burners are present for the whole burn and must stay upwind and outdoors (§15).

## 3. Prerequisites
Read Vol04 Ch2 Part 0. Know how to measure length and volume with a marked stick and a measured container (A04 measurement chapters). Have a balance or steelyard good to about 1 kg for the wood and charcoal weighings (D10 Ch1); weighing is how §14 turns assumptions into your own numbers. A level, well-drained, cleared site at least 6 m across, away from buildings, standing trees, dry grass and fuel stores, with bare-soil margin all round (Part 0). A source of at least 100 litres of water (FAO figure for opening a kiln) and a pile of dry sand or earth.

## 4. Materials (standard condition)
- **Wood:** hardwood or mixed wood, air-dry (at least one summer split and stacked off the ground under a rain-shedding cover), cut to lengths up to 2 m for the centre and shorter at the edge, with small pieces for packing gaps. Local choices follow the original Part 1.1: birch, maple, ash, oak where found; aspen is plentiful and regrows from suckers; spruce and pine give lighter charcoal.
- **Base:** 10 cm diameter logs for the grid.
- **Cover:** straw, leaves or coarse grass for the first layer; sandy soil or loam for the second. FAO advises loam or sandy soil with low shrinkage and warns against very plastic clay, which cracks on drying and heating. Charcoal fines may be mixed into the earth.
- **Closing materials:** bricks or stones and clay or earth to seal the vents and the top.
- **Tools:** shovels, rake, a 2 m pole, buckets, a long-handled iron hook or poker, wet sacks, leather gloves, eye protection, boots, natural-fibre clothing (synthetics melt).
- **Light:** a shovel of live coals or burning wood, kindling.
- **Water:** at least 100 L within reach, kept for fire-fighting at the opening stage only (§10, step 12).

## 5. Tools and how to make them (no purchase, no "obtain a part")
- **Centre pole:** a straight green pole at least 2 m long, peeled. It is stood at the centre to lean the stack against and pulled out before lighting.
- **Rake and hook:** a rake of forked branch with nails or iron teeth if iron is at hand, otherwise a wooden hay-fork-style rake; a hook forged from 10 mm bar or bent from a crowbar blank (Vol04 Ch2 Part 2).
- **Wet-sack beater:** a damp sack on a pole to put out hot spots on the cover.
- **Vent plugs:** a fitted stone or a fired-clay brick for each vent, with a handful of clay beside it. Brick making is Vol04 Ch3; until bricks exist a flat stone and a daub of clay do the job.
- **Measure of volume:** a marked stick for the mound height and a string and two pegs for the base circle (A04 measurement chapters).
- **Weighing:** the balance of D10 Ch1, or a steelyard with a calibrated sack (weigh a known 20 kg of stones). Weigh wood into the stack in marked baskets so the charge mass is known (Basket calibration: weigh three full baskets, take the mean).
- **Wooden-peg thermometer substitute:** none. Temperature is read from smoke colour, the feel of the cover (back of the hand, never a palm on a hot spot) and the time since lighting (§9).

## 6. Substitution rules
1. No cover earth that is dry sand only: it runs. Mix sandy loam with a little clay-bearing soil; if all the soil is clay, mix in sand and charcoal fines (FAO).
2. No grass or straw: use leaves, bark or turf laid grass-down.
3. No vent bricks: a flat stone plus clay, or a clod pressed in with a shovel.
4. No 10 cm logs for the base: laid poles, split wood or stones in a spoke pattern. The purpose is air passage, not strength.
5. No chimney: the plain mound (§7.1). A chimney from joined drums (Casamance, FAO) improves yield but needs sheet-metal work; the simpler mound is the standard here.
6. No scale: use marked baskets and the volume rule in §7.2, accepting an error of at least 30 %.
7. No dry wood: do not burn. Stack, wait a season, cut earlier next year (§7.5 shows why).

## 7. Calculations with worked examples
All numbers below are produced by review/calc/a04_charcoal_checks.py and are planning values, not guarantees.

### 7.1 Mound size and wood charge
The typical village mound is a flattened hemisphere about 4 m across and 1.0–1.5 m high (FAO). Treat it as a spherical cap: **V = π·h·(3a² + h²) / 6**, with a = base radius and h = height.

Worked example. External shape a = 2.0 m, h = 1.2 m: V = π × 1.2 × (3 × 4 + 1.44) ÷ 6 = **8.44 m³**. The wood sits inside the 15 cm cover, so use a = 1.85 m, h = 1.05 m: V = π × 1.05 × (3 × 3.4225 + 1.1025) ÷ 6 = **6.25 m³ of stacked wood**. The "stacked" volume includes gaps; it is the volume of the pile, not of solid wood.

### 7.2 Wood mass in the pile
Mass of wood = stacked volume × mass per stacked cubic metre. The original Part 1.2 gives a cord (3.62 m³ stacked) of dry aspen as 900–1,000 kg, which is **249 to 276 kg per stacked m³**; the script uses 250 kg/m³ for aspen. Birch and maple are heavier: 350 kg/m³ is an assumed (unverified) figure. A tightly packed mound may exceed a loosely stacked cord, so weigh your baskets (§5).

| Wood | kg per stacked m³ | Wood in 6.25 m³ mound (kg) |
|---|---|---|
| Aspen (from original cord figure) | 250 | 1,563 |
| Birch or maple (assumed) | 350 | 2,188 |

### 7.3 Charcoal yield
Charcoal = wood × yield. FAO: 1:4 (25 %) good; 1:6 (16.7 %) common. For the 6.25 m³ mound:

| Wood | 1:6 yield (kg charcoal) | 1:4 yield (kg charcoal) |
|---|---|---|
| Aspen, 1,563 kg | 260 | 391 |
| Birch/maple, 2,188 kg | 365 | 547 |

Cross-check against the original: one cord of aspen (900–1,000 kg) at 16.7–25 % gives 150–250 kg, against the original's 100–150 kg at 10–20 %. The original is the lower, cautious figure; for planning a first burn, use it; for later burns, use your own log (§14). FAO's Casamance example gives 120 kg of charcoal per stere of wood, which is 25 % if a stere is 480 kg of wood and 16.7 % if 720 kg; tropical hardwood is denser than aspen, so this figure is not transferable to aspen.

### 7.4 What the charcoal is worth in energy
Charcoal heating values found in the sources are 27.5 MJ/kg (eucalyptus brick kiln), about 30.0 MJ/kg (earth mound) and 30.8 MJ/kg (a Rwandan kiln comparison); the basis (gross or net, dry or as received) is not stated in the summaries read, so treat them as one planning range of 27–31 MJ/kg. Air-dry wood is 15.5 MJ/kg gross (FAO T0269E, as used in stage02). Energy retained = yield × charcoal MJ/kg ÷ 15.5.

Worked: 1:4 yield at 30 MJ/kg: 0.25 × 30 ÷ 15.5 = **48 %**. 1:6 at 27.5 MJ/kg: 0.1667 × 27.5 ÷ 15.5 = **30 %**. So a mound keeps about a third to a half of the wood's heat energy, but delivers it in a form that burns hotter, with almost no sulphur, no smoke and a clean, steady bed (original Part 1).

### 7.5 What wet wood costs
Heating water from 15 °C to steam takes 0.085 × 4.186 + 2.257 = **2.61 MJ/kg** (standard property values, not re-fetched). Compare 1,000 kg of air-dry wood (15 % water = 150 kg) with 1,000 kg of freshly cut wood (40 % water = 400 kg, an assumed figure for green wood).
- Extra water: 250 kg. Extra heat: 250 × 2.613 = **653 MJ**, equal to burning about **42 kg** more air-dry wood (653 ÷ 15.5).
- Dry wood substance: 850 kg (air-dry) vs 600 kg (green). If the dry-basis yield stays at 0.20/0.85 = 23.5 %, the green charge gives 600 × 0.235 = **141 kg** charcoal against 200 kg: **29 % less**, before the burn runs cooler and leaves more brands.
That is the arithmetic behind the original's "dry the wood" rule and the winter warning: frozen and snow-covered wood is wet wood.

### 7.6 Carbon retained
With an assumed 50 % carbon in dry wood and 80 % in charcoal (both unverified), a 20 % mass yield retains 0.20 × 0.80 ÷ (0.85 × 0.50) = **38 %** of the carbon of air-dry wood. The rest burns, or leaves as tar and gas. This is why charcoal-making wastes more than half of the wood's carbon, and why the community cannot afford to burn more charcoal than the bloom or tool needs.

### 7.7 Vent layout
FAO gives 6 to 10 base inlets for a 4 m mound. Circumference = π × 4.0 = 12.57 m. Spacing: 10 inlets at 1.26 m; 6 inlets at 2.09 m. Open them in sets and close those below cold or red spots (§9). For larger kilns FAO gives openings every 3–4 m, not nearer to a chimney.

### 7.8 Planning wood for a job
Use charcoal need from the relevant chapter, then wood = charcoal × 4 to 6.

| Job | Charcoal need | Wood needed (kg) |
|---|---|---|
| 8 h smithing day (original 1–3 kg/h) | 8 to 24 kg | 32 to 144 |
| Bloom 5 kg (stage03: 4–7 kg/kg) | 20 to 35 kg | 80 to 210 |
| Bloom 8 kg | 32 to 56 kg | 128 to 336 |
| Bloom 10 kg | 40 to 70 kg | 160 to 420 |

Worked: 8 kg bloom, upper case: 8 × 7 = 56 kg charcoal; 56 × 6 = 336 kg wood = 0.215 of the aspen mound of §7.2 (336 ÷ 1,563). A single aspen mound at the low yield (260 kg) therefore supplies several bloomery runs or about ten smithing days at 24 kg/day. A first bloomery attempt at the original's upper figure (up to 120 kg of charcoal) needs up to 720 kg of wood.

### 7.9 Storage volume
Swedish earth-kiln charcoal from conifers is 130–160 kg/m³ (FAO). 100 kg occupies 0.625 to 0.77 m³. A 260 kg mound batch of that type needs about 1.6 to 2.0 m³ under cover. Denser hardwood charcoal packs smaller; weigh and measure your own and enter the bulk density in §14.

### 7.10 Small closed retort (drum) — resource-constrained option, unverified yield
A 200 L steel drum with a lid holds 0.2 m³ × 250 kg/m³ = **50 kg** of aspen (all assumptions), which at the mound range gives 8.3 to 12.5 kg of charcoal. The retort yield is not sourced in this run and may be higher; treat it as the mound figure until measured. §8.5 gives the layout.

## 8. Methods by operating condition

### 8.1 Standard condition: earth mound, 4 m, with dry wood and a tended burn
Use §10. Build Figure A04-F04. Place the weighed wood; cover; light; vent control; close; cool; open.

### 8.2 Resource-constrained: small mound, mixed wood, no scale
A mound 2.5 m across and 0.8 m high: a = 1.25, h = 0.8: V = π × 0.8 × (3 × 1.5625 + 0.64) ÷ 6 = 2.23 m³ outside. With a thinner 10 cm cover the wood pile is a = 1.15 m, h = 0.70 m: V = 1.63 m³. At 250 kg/m³ that is 408 kg of wood, giving 68 to 102 kg charcoal (1:6 to 1:4). Smaller mounds are easier to seal and watch but lose more heat to the surface. Fewer burners are needed (two, taking turns), but the burn still must not be left.

### 8.3 Emergency condition (fuel is needed now, wood is not dry)
Do not burn green wood if any dry wood, dead standing timber or old fence or timber can be used. Split green wood, stack it on end around an open fire for four or five days, and use that heat to dry it, but never indoors. Expect a yield 30 % below plan (§7.5) and many brands; put brands in the next burn. Accept a lower-quality charcoal for forging, but do not use it for bloomery work, where wet charcoal wastes the blast and the run. Stop condition: if smoke stays white and dense after about three days with all vents tuned, the charge is too wet; open the kiln when cool, spread the wood to dry, and start over.

### 8.4 Last resort (no wood to spare, no site, no time)
Use dry wood directly in a forge fire and live with a cooler, more variable heat. Do not char wood in a closed room. The only acceptable last resort in an enclosed place is not to char at all. If heat is the aim (not the metal), burn dry wood outdoors, in a stove built to the A01 chimney chapter, not charcoal in a closed room.

### 8.5 Drum retort layout (resource-constrained, untested)
 a 200 L steel drum with a tight lid and a 2 cm vent hole in the lid. Fill with dry split wood, lid on. Place in a hot wood fire so it is heated from all sides. Gas leaves through the hole and may burn; this is intended, and the flame must stay outdoors. When the flame at the vent dies, plug the hole with clay and leave the drum to cool with the fire out, fully closed, for at least a day. Never open a hot drum. This design is described in general terms only; no volumes, times or yields are sourced here.

## 9. Burn control: reading smoke and walls
From FAO, the sequence is: dense white smoke after lighting (water leaving); smoke turning bluish; then nearly clear when the wood is carbonised. White smoke is steam and light vapours, not finished charcoal. Practical rules:
| Observation | Meaning | Action |
|---|---|---|
| Thick white smoke from the top hole, vents closed | Drying stage | Open vents about every 1.3–2 m at the base to draw air (§7.7). Keep watching |
| Smoke turns blue, thinner | Carbonisation finishing | Keep vents only where hot spots persist; stop opening more |
| Smoke nearly clear | Charcoal beginning to burn | **Close all vents and the top at once** (FAO: seal with brick or stone and clay) |
| Cold patch on wall (back of hand) | Wood there not burning | Open the vent below it |
| Hot spot, cracks, or glow | Too much air there | Close the vent below, patch the cover with soft sandy soil, never with a tool that opens more |
| Red heat visible in a vent | Charcoal burning | Close that vent at once (FAO) |
| Cover sinks | Normal as wood shrinks | Fill the hollow with earth and grass |

Typical time: a mound this size takes days to burn and 2 to 3 days to cool (FAO, "if small"); the timing depends strongly on wetness. Stay with the mound through the burn; shifts of two or three people (FAO uses three burners for 100 m³).

## 10. Steps (standard earth mound)
1. Choose and clear the site: about 6 m across, level, compacted, drained, no roots.
2. Weigh or count baskets of dry wood: 1,563 kg for the 6.25 m³ aspen mound is the target. Record in §14.
3. Lay the 10 cm log grid on the ground, radiating from the centre, in a circle about 4 m across.
4. Stand the 2 m centre pole.
5. Stack the longest wood (to 2 m) on end against the pole; shorter wood to the edge to form a smooth dome. Pack small wood in the gaps.
6. Spread straw, leaves or grass on the dome.
7. Cover with 10 to 20 cm of earth and sand/loam, leaving the top hole of about 20 cm and 6 to 10 base inlets (FAO). Check for cracks; seal them.
8. Pull the pole; drop in a shovel of live coals and kindling; the fire takes in 15 to 20 minutes in the Casamance kiln (FAO), longer in a cold mound.
9. Watch the smoke and walls (§9). Keep the vents tuned.
10. When the smoke is nearly clear, seal the top and all vents with brick or stone and clay.
11. Let the mound cool 2 to 3 days (FAO, small mounds). Do not open early (original: opening early lets air in and the charcoal burns to ash).
12. Open from the base with a rake, a little at a time, with 100 L of water available (FAO). Cover fresh charcoal with sand or earth to keep it from igniting (FAO), rather than drowning it, since wetting lowers quality.
13. Sort: keep black, ringing lump charcoal; return brown brands to the next burn; sieve fines for earth cover or glue (original §6.1).
14. Weigh. Record yield, time, wood species, weather, problems (§14).

## 11. Inspection and tests
- **Good charcoal** (original Part 1.2): black all through, rings slightly when two pieces are dropped, burns without smoke or smell, leaves little ash, and does not leave heavy black on the fingers.
- **Brands:** brown or striped inside. Break three and look. Brands smoke and spit; return them to the next charge.
- **Yield check:** weighed charcoal ÷ weighed wood. Below 12 % means leaks, wet wood or too little time; above 25 % is suspicious and probably includes brands or a wrong weighing.
- **Break test for dryness before storing:** break one lump; it should be dry and brittle with no damp smell. Store only dry charcoal.
- **Forge test:** a bed of 5 kg burns steadily and evenly under blast without sparking or heavy smoke.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Remedy |
|---|---|---|
| Mostly ash, few lumps | Too much air; burning started too hot; vents left open | Close vents earlier; patch leaks; keep to §9 |
| Many brown brands | Wet wood; opened early; uneven gas flow | Dry wood longer; cool fully; return brands to the next burn |
| White smoke for days | Wet charge | Be patient; check cover for sealing; if three days pass, stop (§8.3) |
| Mound will not draw | Cover too thick or vents blocked | Clear vents; open the top; a small fire at the top hole |
| Cover cracks open | Clay-rich soil, shrinkage | Patch with sandy soil; next time add sand and fines |
| Rain on the mound | Water cools cover and soaks wood | Roof the site or burn only in dry months (original Part 1.2) |
| Charcoal ignites after opening | Opened while hot | Cover with sand or earth at once; wait longer next time |
| Tuyere or forge sparks, spits | Damp or resinous charcoal | Dry it; sieve to walnut size (original Part 2) |

## 13. Maintenance, resource use, environmental limits
Keep charcoal under a roof; wet charcoal does not light and crumbles (original §1.4). Store in sacks or bins off the ground. Do not store hot or freshly burned charcoal in a closed building; hot charcoal can ignite and gives off carbon monoxide. Burnt earth from the cover can be weathered and reused (FAO). Wood supply is the limit: one mound at 1,563 kg takes about 6.25 m³ of stacked wood; plan a coppice woodlot (Vol02 Ch6) and a rotation, and keep heating and cooking wood separate from charcoal wood. In Alberta, burn in late summer and early autumn, avoid frozen or snow-covered wood, and keep the base free of standing water; wind makes the mound burn unevenly, so shield the windward side. Observe local fire bans.

## 14. Printable charcoal burn log
| Date | Site | Wood species | Wood weighed kg | Moisture feel | Baskets × kg | Cover thick cm | Lit time | Smoke white/blue/clear (times) | Vents opened/closed | Sealed time | Opened time | Lump kg | Brands kg | Yield % | Bulk density kg/m³ | Problems |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## 15. Risks and what needs specialist review
- **Carbon monoxide** is produced by all charcoal fires and burning mounds (original Part 0 and A01 chapter). Work outdoors; stay upwind; never sleep beside a burning or cooling mound; headache, nausea or dizziness means go to fresh air and get others out.
- **Fire**: sparks, ignition of grass, unexpected re-ignition at opening. Bare-soil ring, water at the opening, no wind, no drought (original Part 0).
- **Collapse and burn through cover**: never stand on or walk over a burning mound; a hollow can hide hot embers.
- **Smoke inhalation** by burners; wind direction changes.
- **Burns** at opening; leather gloves, long hook, not hands.
- **Dust**: charcoal dust is a fire and lung hazard; wet-sieve or work outdoors.
- Environmental: smoke and condensate include acetic acid and tars; FAO advises letting the vapours escape in the chimney, not collecting them in a pit.
Specialist review is required for: the carbon-monoxide safe distances and exposure guidance for burners, kiln wall temperatures, and any enclosed or indoor charcoal burning, none of which is verified here.

## 16. Illustrations
Figure A04-F04: earth-mound kiln side section with numbered parts and dimensions (original monochrome SVG, draft). Figure A04-F05 (smoke-colour and vent-control sequence) and Figure A04-F06 (drum retort section) drawn 2026-12-03 (X2), monochrome SVG, draft: development/illustrations/A04/A04-F05-smoke-colour-and-vent-sequence-20261203T224142Z.svg and A04-F06-drum-retort-section-20261203T224142Z.svg.

## 17. Sources and verification status
Consulted 2026-12-03: FAO Forestry Paper 63, "Simple technologies for charcoal making," ch. 6 (fao.org/4/x5328e/x5328e07.htm: mound dimensions, base grid, vent count, cover thickness, soil advice, stages and temperatures, yield 1:4 to 1:6, 100 L water, Swedish kiln bulk density 130–160 kg/m³, 120 kg charcoal per stere); FAO Forestry "Wood energy" summary (yield of 1 kg of charcoal from 4 to 5 kg wood with good practice and 1 from 6 to 8 more common — read as a search excerpt only; not used for the calculations because it is a different, wider range than ch. 6); PMC10979137 (eucalyptus brick-kiln charcoal heating value 27.5 MJ/kg, excerpt only); a Rwanda comparison abstract (30.8 MJ/kg) and an academia.edu earth-mound paper (29.98 MJ/kg), both read as search excerpts only; FAO T0269E for air-dry wood energy (as used in stage02); original Vol04 Ch2 Part 1.
**Unverified:** carbon fractions, stacked wood densities beyond the original cord figure, green-wood moisture of 40 %, standard property values for water, retort yield and design, the basis of the heating values, drum safety and venting, safe exposure distances for burners. **Not done:** no burn, no weighing trial, no specialist (forestry, fire or industrial-hygiene) review, no print proof, no independent re-run. Level: Draft, source-supported, calculation-checked.
