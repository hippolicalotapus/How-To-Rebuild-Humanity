# A05 Chapter 2A — Charcoal: yield, energy, kiln sizing, burning and storing it safely

Status: DRAFT, calculation-checked by the author only (review/calc/A05_charcoal_calc.py, output saved in review/calc/A05_charcoal_calc.out.txt, all assertions pass). Develops Vol05 Ch2 Section 5 (Charcoal) and the charcoal parts of Section 11 (Carbon monoxide). The original text is preserved unchanged in the archive. No kiln was built, no charcoal was made or weighed, and no specialist reviewed this text. Not publication-approved. Where this chapter says "assumed" the number is a planning guess to be replaced by your own record.

## 1. Purpose
To let a person decide, with pencil and paper, whether charcoal is worth making, how much wood and labour a year's supply costs, which kiln fits the wood and the tools to hand, how big a batch will be, and how to run, cool, store and burn it without a fire or a carbon monoxide death. The original gives yields and a method list. This chapter adds the energy accounting (charcoal is a poor way to get heat from wood and an excellent way to get a clean, hot, portable fuel), batch sizes, earth and fuel quantities, the reason the vent flame matters, and a bounding calculation of what charcoal does to the air in a room.

## 2. Principles
- **Charcoal is wood with the water and volatile matter driven off.** Heated with very little air, the wood gives off steam, then combustible gas and tar, and leaves mostly carbon. The original gives 20 to 25 % of the wood weight remaining and about 29 to 30 MJ/kg. A literature excerpt consulted this run gives carbon content of retort charcoal as 78 to 90 % by weight and bulk density of loose charcoal around 180 to 220 kg/m³; the original says 200 to 250. Treat both ranges as unverified until you weigh your own.
- **Mass yield is not energy yield.** Yield y (kg charcoal per kg oven-dry wood) times charcoal heat HC (29 MJ/kg) divided by wood heat HD (18.5 MJ/kg, as in A01 Chapter 3) is the share of the wood's energy that you keep: 25 % yield keeps 39 % of the energy; 10 % yield keeps 16 %. Make charcoal only where charcoal does something wood cannot (Section 4.1 below), not to heat a house.
- **Why it matters for fuel.** The energy that is not kept leaves as gas and tar. In a drum, about 60 % of the wood energy is in that gas (412 MJ of 678 MJ for one load, Section 9.3). If it burns off the vent as a torch, the heat is wasted; if it is piped into the fire under the drum, it can drive the process once under way (Section 9.3). That is the single biggest saving in the method.
- **Air is the enemy during the burn and again during the cooling.** Air during the burn turns charcoal to ash; air on hot charcoal afterwards re-ignites it. Every method is a way of keeping air out and then keeping it out until the charcoal is cold.
- **Charcoal burns with little smoke and a lot of carbon monoxide.** The danger is invisible (Section 9.6 and Section 15).
- **Yield scales with control.** Open burning gives under 5 to 10 % (original); a mound 10 to 20 %; a controlled retort 20 to 30 %. A literature excerpt reports 8 to 12 % for traditional kilns and 12 to 17 % for brick kilns (source not read in full). The original's ranges and that excerpt are consistent in order, not in value; plan on the lower end until you have measured.

## 3. Prerequisites
A01 Chapter 3 (wood moisture, stacked volume, cord mass). A01 Chapter 4 (stoves, chimneys and carbon monoxide). Vol 4 Ch 1 tools (axe, saw, splitting wedge) and Vol 4 Ch 3 for clay. Vol 4 Ch 2 for where the charcoal goes (forge). A04 for a balance or spring scale and a measured container, so that yield and bulk density can be measured here instead of trusted from this page. A fire-safe outdoor site (Section 7 step 1). A second person.

## 4. Materials
- **Wood.** Dry, split to 8 to 10 cm, pieces of similar size. Birch is densest and best for forging; aspen is plentiful and lighter; spruce and pine are crumbly but suit cooking and filters (original). Never use treated, painted, glued or salvaged building timber, or wood from pressure-treated posts, plywood or pallets of unknown origin: the smoke and the charcoal carry the preservative.
- **Retort (standard).** One steel drum of about 200 L, bare steel, removable or cut-out lid, a 30 to 40 mm vent hole or pipe stub; an outer firebox of stones, bricks, sods or a second drum cut open; bricks or flat stones for supports.
- **Clay** for sealing the lid and plugging the vent (Vol 4 Ch 3); or sand and wet sacking as a short-term plug.
- **Earth and water** for mound and pit methods; at least one full bucket for every square metre of burning area, plus sand.
- **Gloves, tongs, long steel rod, shovels, rake.**

### 4.1 When charcoal is worth the wood
Charcoal is worth making when you need (a) a hot, clean forge fuel for smithing and bloomery work, (b) a fuel to carry when weight matters (1 kg of charcoal holds as much heat as 1.57 kg of oven-dry wood, Section 9.2), (c) a low-smoke cooking fuel used **outdoors only**, or (d) a filtering or soil material. If the only goal is heat for a room, burn the wood.

## 5. Tools and how to make them
- **Digging and shaping tools for mound and pit:** a spade or shovel. If none exists, a hardwood blade 25 cm wide, 3 cm thick, shaved to a wedge edge and fire-hardened (char the edge only briefly in a fire, scrape, repeat; unverified for strength), on a straight ash or birch handle 1.2 m long. A digging stick for loosening ground. A stout rake or hook from a forked branch to move embers.
- **Vent and air-hole stoppers:** balls of wet clay (Vol 4 Ch 3 gives clay selection) or wedges of green wood wrapped in wet cloth. Make several; keep a bucket of wet clay by the kiln.
- **Chimney pole for a mound:** a straight green pole 2 m long, pulled out after stacking to leave the central flue (Section 7.2).
- **Stack-height gauge:** a stick marked in 10 cm steps so that two people can place the same layer each time.
- **Drum preparation without shop tools:** burn off paint and liner in an open fire. If a lid must be cut, use a cold chisel (Vol 4 Ch 2 can forge one from spring steel or a file) and a hammer; a hot-cut with a sharpened wedge works on thin sheet. Bore the vent by punching through the lid with a drift or by cutting with the chisel; file the edge smooth. If no drum exists, use a mound or pit (Sections 7.2 and 7.3), or a clay-lined hole retort (unverified, Section 8 condition C).
- **Weighing:** a balance and sealed-container weights (A04) so that wood weights and charcoal weights can be recorded for every batch.

## 6. Substitutions
- No drum: a pit lined with clay and a lid of overlapping slabs or sheet metal plastered with clay works as a retort with a vent; this is an unverified improvisation. A mound or flame-cap pit needs no manufactured part.
- No lid wire: use stakes and a clay collar, or weigh the lid down with stones; the vent must stay open as gas flows.
- No dry wood: stack split wood under cover 3 to 6 months (A01 Chapter 3). Wet wood costs extra heat in the firebox and gives a smokier, lower-yield burn (Section 9.3).
- No balance: measure yield by volume and use loose bulk density only as a rough guess (it varies by 25 % in the cited ranges).
- Charcoal and clay seal sizes are rules of thumb; record your own.

## 7. Procedure (standard conditions)

### 7.1 Drum retort
1. **Site.** Open, level, outdoors, at least 5 m from buildings, hay, fuel, grass and tree branches, with the ground cleared of leaves. Calm weather. No fire ban. **Never under a roof or inside.**
2. **Prepare the drum** (Section 4). Do not use a drum that held fuel, solvents or chemicals unless you are certain what it held. **Never heat galvanized (zinc-coated, silver-grey) steel in a closed space or breathe the fumes** (metal-fume fever; original).
3. **Weigh and record** the wood (kg), its moisture class, and species.
4. **Pack the retort tightly** with dry, upright wood, leaving about 5 cm at the top. A full load of aspen is about 37 kg; birch about 50 kg (Section 9.1).
5. **Seal the lid** (wire or clamp) and plaster the joint with wet clay. Leave only the vent open. Keep the vent open whenever gas is coming out.
6. **Set the drum on supports** inside the firebox, with space beneath. If you fit a gas return pipe from the vent to the firebox, it must be metal, short, supported, and set so that the flame cannot reach the wood stack or you.
7. **Build the fire** around and under the drum from scrap wood and bark. Hold it hot for 1 to 3 hours (original).
8. **Read the vent.** First white steam; then thick yellow-white smoke (wood gas and tar, flammable); then thin blue smoke; then nothing. The gas may light and burn as a torch at the vent. Stay clear and keep the flame away from the wood pile.
9. **At the end of smoke and flame (about 3 to 6 hours, original), plug the vent** with clay. Do not open it. Remove the fire from the firebox or let it die; do not add fuel.
10. **Cool completely** (8 to 12 hours or overnight, original), vent plugged, drum untouched. Do not open the lid until it is cool enough to touch and no heat can be felt from it.
11. **Open and inspect.** Good charcoal is black, hard, rings when two pieces are knocked together, and breaks with a shiny face (original). Brown, soft pieces ("brands") are under-burnt: put them in the next load.
12. **Weigh the charcoal and record yield** = charcoal kg ÷ oven-dry wood kg. If the wood was not oven-dry, correct it using the moisture of your sample (A01 Chapter 3).
13. **Leave it open outdoors for several hours before bagging** (Section 11).

### 7.2 Earth mound
1. Choose the site as in 7.1 step 1. Level the ground and lay a bed of dry sticks.
2. Stand the chimney pole upright. Stack dry wood upright around it in a dome, leaving small gaps for draught.
3. Cover with leaves or straw and 5 to 10 cm of damp earth, leaving a ring of small air holes at ground level.
4. Pull the pole to leave the flue; light the flue from the top.
5. Burn in calm weather; stay by it. Smoke is white-grey (steam), yellow (tarry gas), then thin blue (done). Close the holes with earth as each sector goes blue (original).
6. Seal completely; leave at least 24 hours, large mounds 2 to 3 days (original). Open from the side away from the wind; wet down anything glowing (Section 9.5, small amounts); recheck an hour later and next morning.
7. A 2 m dome holds about 0.5 cord and a 3 m dome 1.5 to 2 cords (original); geometry checks it (Section 9.4). Start small.

### 7.3 Flame-cap pit
1. A trough about 1 m deep by 1.5 to 2 m wide, filled from the bottom, lit from the top. Add a layer as each begins to burn.
2. When full with a glowing bed, douse in small amounts of water or cover with soil and wet sacking. **Never use a pit in wet ground** (steam throws hot material; original).
3. Water quantities are large (Section 9.5): add slowly and from upwind.

## 8. Four operating conditions
**A. Standard.** Dry hardwood or aspen, a clean 200 L drum, a firebox, balance, clay, two people, a clear site and calm weather. Gas return pipe fitted. Record yield every batch.
**B. Resource-constrained.** No drum or no scrap iron: earth mound or flame-cap pit with spade, axe, saw and clay. Expect lower yield (10 to 20 % in the original) and more attention. Reuse and sieve the fines. Burn smaller mounds twice before trying a large one.
**C. Emergency.** Wood is the only fuel and warmth is the urgent need: do not make charcoal for heating; it keeps only 16 to 39 % of the wood energy. If charcoal is needed for iron work, make a single small mound or flame-cap burn of dry birch, tolerate a low yield, and do not leave it. A clay-lined hole with a slab lid and a vent is a possible emergency retort; it is untested here and may crack or fail to seal.
**D. Last resort.** No suitable wood and no time: use any stored charcoal, burnt-over wood from a forest fire (partly charred, mineral-contaminated, uncertain quality; unverified) or the least bad dry wood. **Never char treated or painted wood, building debris, plastics or unknown pallets.** Do not char wood that came from a house fire.

## 9. Formulas, worked examples and tables
Numbers come from review/calc/A05_charcoal_calc.py; "assumed" inputs are not measurements.

### 9.1 Yield, batch size and the original check
Charcoal mass = y × oven-dry wood mass. True cord = 128 ft³ = 3.6246 m³ (A01 Chapter 3). Oven-dry mass per cord from A01: aspen 783 kg, birch 1074 kg.
Check of the original (Section 5.2): 1.5 cords = 5.44 m³ (original about 5.4); 1300 kg dry wood at 25 % = 325 kg (original about 330); at 200 to 250 kg/m³ that is 1.30 to 1.62 m³ (original about 1.5). The original reproduces. Its 1300 kg for 1.5 cords is 867 kg/cord, between the A01 aspen and birch values.
Drum batch: height fill = (0.876 − 0.05)/0.876 = 0.943; wood volume = 0.200 × 0.943 = 0.189 m³ (assumed inside height 0.876 m); load = V × (stacked dry density) × 0.9 (assumed: a round container packs 10 % worse than a stacked cord).

| Wood | Load, kg oven-dry | Charcoal at 20 % | at 25 % | at 30 % |
|---|---|---|---|---|
| Aspen (216 kg/m³ stacked) | 36.7 | 7.3 | 9.2 | 11.0 |
| Birch (296 kg/m³ stacked) | 50.3 | 10.1 | 12.6 | 15.1 |

A drum gives roughly 7 to 15 kg of charcoal per batch.

### 9.2 Energy kept
Energy kept (%) = 100 × y × HC / HD with HC = 29 MJ/kg (original, unverified here) and HD = 18.5 MJ/kg (A01).
Worked example: y = 0.25: 0.25 × 29 / 18.5 = 0.392, 39.2 %.

| Yield y | Energy kept | Energy lost to gas, tar, steam |
|---|---|---|
| 10 % | 15.7 % | 84.3 % |
| 15 % | 23.5 % | 76.5 % |
| 20 % | 31.4 % | 68.6 % |
| 25 % | 39.2 % | 60.8 % |
| 30 % | 47.0 % | 53.0 % |

Figure A05-F04 plots this on fixed axes. One kilogram of charcoal replaces 29/18.5 = 1.57 kg of oven-dry wood by heat content. The weight ratio wood:charcoal is 4:1 at 25 % and 10:1 at 10 %, so the weight saved in transport is real even where energy is lost. Heating 1 L of water from 5 to 100 °C needs 0.398 MJ; at an assumed 0.25 efficiency that is 55 g of charcoal or 111 g of air-dry wood (20 % moisture), the same wood basis as A01.

### 9.3 Where the energy goes in a drum, and why the vent gas matters
For a 36.7 kg aspen load at 25 % yield: wood energy 678 MJ; charcoal 9.2 kg = 266 MJ (39 %); the remaining 412 MJ is gas, tar and steam. Released over 2, 3 or 4 hours that is a mean of 57, 38 or 29 kW. That is the power of a large furnace, which is why the vent burns as a torch.
The heat needed to run the process (assumed: wood specific heat 1.7 kJ/kg·K, drum 18 kg of steel at 0.49 kJ/kg·K, wood and drum heated from 20 to 450 °C, 12 % moisture; heat of the pyrolysis reactions ignored): wood 26.8 MJ, drum 3.8 MJ, water 13.9 MJ, total 44.5 MJ. An open fire delivers only part of its heat to the drum (assumed 10 to 20 %). Firebox fuel at 14.31 MJ/kg (20 % moisture, A01 formula):

| Fire-to-drum transfer | Heat input needed | Firebox wood | Per kg of charcoal |
|---|---|---|---|
| 10 % | 445 MJ | 31.1 kg | 3.4 kg |
| 15 % | 296 MJ | 20.7 kg | 2.3 kg |
| 20 % | 222 MJ | 15.5 kg | 1.7 kg |

So the firebox can burn more wood than the drum holds. The gas energy is about 1.4 times the heat input at 15 % transfer; once the drum is hot enough to be giving off gas, burning the gas under the drum in the firebox can supply most or all of the heat, and the outside wood fire is needed mainly to start. This is a calculated possibility, not a tested saving, and it needs a gas pipe that keeps its gas out of the stack and away from you (a leak or a blocked pipe can burn or burst). The vent must always have a path out.
Moisture is expensive: each kilogram of water in the wood costs 2.44 MJ to evaporate plus 0.33 MJ to warm, so 5 kg of water in a load costs 13.9 MJ of the 44.5 MJ.

### 9.4 Mound size, earth and yield
Hemisphere volume V = (2/3)πr³. Using a cord of 3.6246 m³ and an assumed 0.85 for the flue and gaps:

| Dome diameter | Hemisphere | Upper bound, cords | Practical (×0.85) | Cover area | Earth at 5 to 10 cm |
|---|---|---|---|---|---|
| 2 m | 2.09 m³ | 0.58 | 0.49 | 6.3 m² | 0.31 to 0.63 m³ = 0.5 to 0.9 t (assumed 1500 kg/m³) |
| 3 m | 7.07 m³ | 1.95 | 1.66 | 14.1 m² | 0.71 to 1.41 m³ = 1.1 to 2.1 t |

The original's 0.5 cord (2 m) and 1.5 to 2 cords (3 m) are consistent with the geometry (the upper bound is 0.58 and 1.95). The 0.85 was chosen to be reasonable, not fitted to data.
Charcoal from aspen (783 kg per cord): 2 m mound 385 kg wood gives 38, 58 or 77 kg at 10, 15 or 20 %; 3 m mound 1298 kg wood gives 130, 195 or 260 kg.

### 9.5 Quenching with water
Cooling m kg of charcoal from T₁ to 100 °C and boiling off water needs m × c × ΔT, with c about 1.0 kJ/kg·K (assumed). Per kg of water (10 °C to steam): 4.186 × 90/1000 + 2.26 = 2.64 MJ/kg.
Worked example: 100 kg from 400 to 100 °C removes 30 MJ and boils off 11.4 kg of water, which is 19 m³ of steam at 100 °C (specific volume 1.672 m³/kg). Water thrown on a hot pit therefore flashes into a large volume at once. Add it in small amounts, from upwind, and prefer sealing and waiting. The original's warning against pits in wet ground stands.

### 9.6 Carbon monoxide from charcoal in a room (bounding, illustrative)
CO produced = m × fc × 1000/12.011 × φ × 24.05 litres, with fc = 0.80 (assumed, from the 78 to 90 % range) and φ the fraction of carbon leaving as CO (assumed; smouldering gives more than flaming). Room 30 m³ assumed.

| Burn | φ | CO | Sealed room |
|---|---|---|---|
| 0.25 kg | 5 % | 20 L | 667 ppm |
| 0.25 kg | 10 % | 40 L | 1335 ppm |
| 0.25 kg | 30 % | 120 L | 4005 ppm |
| 1.0 kg | 10 % | 160 L | 5340 ppm |

Ventilated, over a 3 h burn (0.25 kg, φ = 10 %, G = 3.71 mL/s): C(t) = G/Q × (1 − e^(−ACH·t)), Q = ACH × room.

| Air changes per hour | Q, L/s | Steady ppm | ppm after 3 h |
|---|---|---|---|
| 0.1 | 0.8 | 4450 | 1153 |
| 0.5 | 4.2 | 890 | 691 |
| 1 | 8.3 | 445 | 423 |
| 2 | 16.7 | 222 | 222 |
| 5 | 41.7 | 89 | 89 |

Compare the original's table (Section 11.2): 400 ppm is dangerous in 1 to 2 hours; 800 ppm brings convulsions in about 45 minutes. Even at five air changes an hour a quarter kilogram of charcoal gives a steady 89 ppm, above the 25 ppm one-hour guideline. These effects are the original's approximate values, marked unverified there. The assumptions (φ, fc, room, burn time) are guesses chosen to show scale, not a prediction for any real room. The conclusion does not depend on them: indoors, charcoal is a poisoning risk at any realistic ventilation.

## 10. Inspection and tests
- **Before the burn:** drum clean and bare; vent and lid seal sound; clay ready; site cleared 5 m; water and shovels at hand; wood dry, split and sorted. Weigh the load.
- **After cooling:** rings when knocked, black, shiny fracture (original). Brands set aside. Record kg and yield.
- **Self-heating test (precaution, unverified as a standard):** leave a batch in an open container outdoors for hours and look and feel for warmth before bagging.
- **Yield record** per batch: wood species, moisture class, load kg, method, hours, charcoal kg, yield. Use the same form as the A01 fuel log; add a column for batch number.
- **Bulk density test:** fill a measured container (A04) loosely with charcoal, level, weigh; record kg/m³. Compare with the 200 to 250 kg/m³ in the original and 180 to 220 from the cited excerpt.

## 11. Storing, handling and moving charcoal
1. Cool fully; leave it open outdoors overnight before bagging (original). Warm charcoal in a closed sack can heat itself and ignite.
2. Store in dry, covered, ventilated containers (metal bins with loose lids, baskets in an open shed), away from the house, hay and fuel (original).
3. Dust is flammable and dirty; wear a mask or cloth when crushing; sieve fines for soil or filters (original).
4. Never store in a bedroom, living space or sealed pantry.
5. Storage volume of 100 kg at 200 to 250 kg/m³ is 0.40 to 0.50 m³.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Heavy white smoke for hours | Wet wood; too little heat | Wait; next time season longer |
| Yellow smoke will not stop | Fire too cool; vent partly blocked | Feed fire, clear vent; check for leak |
| All ash in the retort | Air leak; vent left open too long; lid cracked | Reseal with clay; plug at the first sign of "no smoke" |
| Retort burst or lid blown | Vent closed while gas flowed | Never close the vent during gas flow; check vent |
| Brown, soft brands | Cold spots; too short a burn | Reload with next batch |
| Charcoal reignites on opening | Opened while hot | Reseal and wait; do not pour water into a closed hot drum |
| Mound blows out or collapses | Wind; thin cover; steep slope | Rebuild cover; stand upwind; burn only in calm weather |
| Pit throws steam and embers | Wet ground; water thrown on hot bed | Retreat; wait; seal with soil instead of water |
| Zinc taste, fever after burning drum | Galvanized steel | Stop, fresh air, medical help (Vol 1 Ch 4); do not reuse drum |
| Headache and sleepiness near stored charcoal indoors | CO from smouldering | Open air at once (Section 15) |

## 13. Maintenance
Drum: wire-brush; check the lid seat, vent and welds for cracks or burn-through; re-form the lid seat; replace a drum that has thin or flaking metal. Clay: fresh batch each burn. Tools: edge and fire-harden wooden blades; check handles. Record yield and any cracks.

## 14. Resource use and environmental limits
- **Wood:** a drum burn consumes the load plus firebox wood (Section 9.3). To make 100 kg of charcoal at 25 % you need 400 kg of oven-dry wood, 0.51 cord of aspen (reserve table below); at 15 % (mound) 667 kg, 0.85 cord.
- **Labour:** the original gives mound burns of 2 to 4 days of constant watching; drum burns 4 to 8 hours plus overnight cooling. Not measured here.
- **Land and wood supply:** use dead standing and thinning wood first; do not clear for charcoal. A forest budget is in original Vol05 Ch2 Section 1.3 and A01 Chapter 3.
- **Reserve table (assumed drum batch of 9.2 kg):**

| Charcoal needed per year | Dry wood at 25 % | Aspen cords | Drum batches | Dry wood at 15 % (mound) | Cords at 15 % |
|---|---|---|---|---|---|
| 25 kg | 100 kg | 0.13 | 3 | 167 kg | 0.21 |
| 50 kg | 200 kg | 0.26 | 6 | 333 kg | 0.43 |
| 100 kg | 400 kg | 0.51 | 11 | 667 kg | 0.85 |
| 200 kg | 800 kg | 1.02 | 22 | 1333 kg | 1.70 |
| 500 kg | 2000 kg | 2.55 | 55 | 3333 kg | 4.26 |

- **Environment:** the burn is outdoors only; smoke is a nuisance and fire risk. Do not burn in a fire ban, high wind, or dry grass conditions. Cold weather needs a larger firebox and more wood; frozen ground does not help seal a mound; snow cover on a pit or mound changes steam behaviour (untested). Heavy rain can collapse a mound cover and flood a pit.

## 15. Risks and specialist review needed
- **Carbon monoxide.** Charcoal, including coals that look "burnt out", gives off CO in any space. **Never burn or cool charcoal indoors, in a tent, snow shelter, vehicle or closed garage.** Alarm and ventilation rules are in the original Section 11.3 and A01 Chapter 4.
- **Fire.** Escape of hot embers, collapsing mounds, re-ignition of charcoal in bins; keep water, sand and a clear site; never leave a burning kiln; never light a mound in wind.
- **Burst or explosion.** A sealed hot retort with a plugged vent can rupture; never close the vent during gas flow. Wood gas and charcoal dust are flammable. Do not light near the vent.
- **Steam.** Water on hot charcoal produces large volumes of steam (Section 9.5).
- **Burns.** Drum and firebox stay hot for hours; use gloves and tongs.
- **Fumes.** Never heat galvanized steel or a drum with a liner or unknown contents; treated or painted wood.
- **Wood vinegar and tar.** The original says these are toxic and not for drinking; condensing smoke is not covered here. Treat as optional and unverified.
- **Needs specialist review:** gas return piping (fire and burst safety), retort metal thickness, safe quench quantities, CO modelling, and any claim of yield for a given species.

## 16. Drawings
- **A05-F03** Drum retort in a firebox, section, numbered parts, not to scale (development/illustrations/A05/A05-F03-drum-retort-section.svg).
- **A05-F04** Energy kept in charcoal against mass yield, fixed axes 0 to 35 % and 0 to 60 % (development/illustrations/A05/A05-F04-charcoal-energy-kept-vs-yield.svg, from review/calc/A05_charcoal_make_figure.py).
Drum dimensions are standard 55-gallon values (about 0.57 m across, 0.88 m high); verify against your drum.

## 17. Cautions
Everything above is a planning draft. Assumed inputs: 0.876 m drum height, 0.9 packing, 12 % wood moisture, wood and steel specific heats, drum mass 18 kg, 10 to 20 % fire-to-drum transfer, 0.85 mound factor, 1500 kg/m³ earth, charcoal specific heat 1.0, carbon fraction 0.80, φ, 30 m³ room. None was measured. The heat of pyrolysis was ignored. The unverified source ranges (charcoal 29 to 30 MJ/kg, 20 to 25 % yield, bulk densities) are the original's and the excerpt's, not checked against full texts.

## 18. Cross-references
A04 Stage 04 (development/A04/A04-stage04-20261203T223000Z-charcoal-making-yield-kiln-and-fuel-budget.md) was pushed in parallel by another run and covers charcoal for toolmaking (yield, kiln, fuel budget). The two were written independently and were not reconciled: where their numbers differ, neither is preferred; an X-series audit should compare them. This chapter's own focus is energy accounting, batch sizing, quench steam and CO.
A01 Chapter 3 (wood moisture, cord mass, fuel log); A01 stove and carbon monoxide chapter; A04 weighing and volume measures; Vol 2 Ch 6 (biochar in soil); Vol 3 Ch 1 (water treatment: charcoal is not a purifier); Vol 4 Ch 1 (tools); Vol 4 Ch 2 (forge and charcoal for smithing); Vol 4 Ch 3 (clay); Vol 6 Ch 6 (fire-safe spacing); original Vol05 Ch2 Sections 1, 3, 4, 11; A05 Chapter 1A and 1B (mechanical power) for later charcoal-fired forge use. Development files development/METALLURGY-004-CHARCOAL.md (earth mound kiln, FAO Forestry Paper 41 chapter 6.2) for the source behind the mound design.

## 19. Remaining for A05
Rocket mass heater and masonry heater (original Ch2 Sections 6, 7); biogas (Section 8); ethanol and biodiesel (Sections 9, 10; to be written with safety limits only and without distillation or synthesis step detail beyond what the original contains); Ch1 breast/undershot/horizontal wheels, shafts and bearings, belts, saw, hammer, windmills and pumps; Ch3 electricity; Ch4 engines and steam; Ch5 transport; Ch6 communications; independent calculation re-run; specialist review.

## 20. Sources and verification status
**Verification level: Draft; calculation-checked by author only; source-supported only where marked.**
- Original Vol05 Ch2 Sections 5 and 11 (archive, read this run): methods, yields, warnings, CO table. Preserved; not edited.
- A01 Chapter 3 (repository): HD = 18.5 MJ/kg, 2.44 MJ/kg water, cord 3.6246 m³, dry mass per cord, net heat formula.
- Web excerpts consulted 2026-12-03 (search result excerpts only, pages not read in full): PubChem Charcoal entry (retort charcoal carbon 78 to 90 wt %; approximate analysis 70 to 75 % fixed carbon); sapub.org article on briquette charcoal (bulk density 180 to 220 kg/m³); iris.polito.it SRF carbonization paper (reported yields 8 to 12 % traditional kilns, 12 to 17 % brick kilns); FAO wood energy portal listing (Kenya charcoal manual; not read). These support the ranges only; they were not checked against primary tables.
- Steam specific volume 1.672 m³/kg at 1 atm saturation is a standard steam-table value given from general knowledge, not looked up this run.
- Calculation script review/calc/A05_charcoal_calc.py run, exit 0, output saved. Independent re-run: not done.
- Not verified: charcoal heat value, yields by method, mass of drum, fire-to-drum transfer, gas return-pipe behaviour, vent timing, any CO fraction, all figures marked assumed. No physical test, no specialist review, no print proof.
