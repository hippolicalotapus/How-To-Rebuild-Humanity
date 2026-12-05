# B11 Chapter 3: Water already held in a city: inventory, recovery, disinfection and roof catchment

Volume B11 Urban and industrial. Chapter status: complete draft, written 2026-12-05 by task T2 from development/B11/B11-ch1-20261204T020000Z-water-held-in-buildings.md. Not specialist-reviewed (no plumber, water-treatment, public-health or fire-protection review), not tested by a group, no field test of the draining sequence or roof catchment. Numbers marked `[UNVERIFIED]` were not checked against a source in this run; the list is in the verification notes at the end, safety-critical items first. Arithmetic was re-run on 2026-12-05 with `review/calc/B11_building_water_calc.py`; its output is identical to the saved `review/calc/B11_building_water_calc.out.txt`. The reader is assumed to be in a multi-storey block in a cold-winter city; central Alberta (Edmonton and Calgary) is the reference climate.

## Purpose and when to use this chapter

Use this chapter in the first hours after the taps stop, and again every time you add a building to the block's water plan. A city loses piped water within hours to a few days when the pumps stop, but a large quantity is still held inside its buildings: in water heaters, roof or basement tanks, toilet tanks, bathtubs and the pipes themselves. With a tape, a bucket, a few hand tools and either household bleach or a fire for boiling, this chapter lets you:

1. count that water before anyone uses it;
2. get it out safely;
3. decide what is fit to drink, what needs treatment and what must never be drunk;
4. set a daily ration from the total and keep a log; and
5. add roof catchment so that the store is refilled rather than only spent.

The one idea: a stock you have counted can be planned; a stock you have not counted is usually spent in a week on flushing toilets. In the worked block below, flush toilets would use the whole building store in about six days; the same store, rationed and not flushed, lasts more than five weeks.

If you have no time to read, do these four things now and return: fill every clean container from the taps while any water still comes; shut the building main; stop flushing toilets with drinking-grade water; name one water keeper. The full action list for the first hours is in B11 ch 2.

## 1. Safety warnings (read first)

1. **Count before you draw.** Stored water is a fixed stock. Days of supply = usable litres divided by (people x litres per person per day). Do not let anyone start using the store until the keeper has written the total down (Form B11-W1).
2. **Stop flushing with drinking-grade water at once.** A flush at about 6 L, four times a day, is 24 L per person per day, six times a drinking-and-cooking ration. Use bucket-flush with non-drinking water or a latrine (A03 ch 5, A01 ch 3; B11 ch 5). `[UNVERIFIED: 6 L per flush and four flushes are assumed]`
3. **Disinfection is not purification.** Bleach and boiling deal with most bacteria and viruses. They do not remove fuel, solvents, other chemicals or metals. A city has far more chemical hazards than a village. Water with a sheen, a fuel, solvent, sweet or chemical smell is rejected, not treated; mark the source and take another (section 11 and B11 ch 9).
4. **Never drink from systems that were never drinking systems:** fire sprinkler and standpipe lines, hydronic heating loops and boilers, air-conditioning condensate, swimming pools and fountains, and anything that has touched floodwater. They may be used for flushing and washing only, if at all.
5. **Gas, electricity and scalding come before water.** Before you open a water heater, switch off its breaker and shut its gas or fuel supply. If you smell gas (rotten-egg odour), leave the building, touch no switch, light no flame, and return only when a competent person has cleared it (B11 ch 7). Heater water can be scalding for many hours.
6. **Bleach: read the label first.** Use only unscented household bleach, in date, with its strength printed. Do not use scented, colour-safe or "with cleaner" products. Never mix bleach with ammonia, acids or other cleaners (toxic gas). Use in a ventilated space; keep from children; rinse splashes from skin and eyes at once. If the strength is unreadable or the bleach is old, boil instead. These are standard label precautions; none was re-read in this run. `[UNVERIFIED]`
7. **Do not climb a wet, icy or snow-covered roof.** Collect at the downspout from the ground or from a landing. A fall from a roof kills; a bucket of water does not justify it. Do not collect from a roof that carried ash or fallout (C01, C11).
8. **Do not leave water in pipes and tanks to freeze in an unheated building** (section 9). A burst riser can flood the floors below and ruin the store you were counting; frozen tanks cannot be drawn.
9. **Cloudy water gets a double dose, but settle it first.** Dirt uses up disinfectant. Strain through folded clean cloth before dosing.
10. **Sick people, infants, pregnant women and the old get treated water first.** Diarrhoeal infection kills the weak first. Rehydration is in A03 ch 4; doses are given only there.
11. **A water store attracts theft and quarrels.** Agree rations openly, post the figures and let more than one person witness the log (A08 library v08 c4).
12. **Local practice outranks this book.** Where there are people who have drawn from a particular well, creek or cistern for years, or a long-serving building superintendent who knows which valve does what, ask them first and note any difference in the log.

## 2. Prerequisites and cross-references

- This volume: ch 2 (immediate response; the first-hours list sends you here), ch 4 (one warm room; the same freeze arithmetic and the fire-fighting stock), ch 5 (sanitation and waste; where the water you do not flush goes), ch 7 (safe entry and gas), ch 9 (chemical contamination), ch 12 (printable cards and forms).
- A01 ch 2 (water: sources, settling and storing, well and pit safety) and ch 3 (making water safe, boiling, sanitation). A03 ch 4 (rehydration) and ch 5 (sanitation). A07 ch 1 (fair tests and arithmetic of risk) and ch 4 (units and measuring a length). A07 ch 7 (structures, heat and fluids) for pressure and head.
- Other B volumes: B02 ch 5 (cold-climate wood, stoves and snow melt fuel); B07 ch 4 for open-pond storage and loss arithmetic (the rural counterpart; not needed in a covered tank). C01 and C11 for fallout and industrial contamination; C09 for floodwater.
- Skills needed: measure a length, compute the volume of a rectangle or cylinder, keep a written log, and wash hands before touching clean containers.
- People needed: a **water keeper** (one named adult who keeps the log and the keys); a second person for every roof, tank and heater job (nobody works alone at height or in a plant room).
- Know before you start: where the building's main shut-off valve is, where the lowest drain tap is, and where the gas meter is.

## 3. Materials and tools, with substitutes and how to make them

| Tool | Purpose | If not available |
|---|---|---|
| Tape, knotted cord or folding rule | Tank dimensions and water depth | A marked straight stick; A07 ch 4 gives ways to recover a length standard |
| Bucket of known volume; a marked 1 L container | Calibrate a tank by hand-filling; measure toilet tanks | Fill any pail from a measured jug and scratch a line at the level |
| Hose or clear plastic tube, 5 to 10 m | Siphon or drain a tank or heater; read a water level | Salvaged rubber or plastic tube from appliances, washed first; hollow plant stems are not recommended |
| Adjustable wrench, pipe wrench, screwdrivers | Open drain valves and unions | Any wrench of the right opening. For a stuck valve use penetrating oil and tap; do not force a brittle handle |
| Hacksaw or pipe cutter | Cut a pipe to drain a riser (last resort) | A file edge, or open a union |
| Clean lidded food-grade containers | Storage | Washed food buckets and glass jars. Never use containers that held fuel, paint, solvents or chemicals |
| Medicine syringe, 5 mL spoon or a marked cup | Dosing bleach | Mark a clean spoon at 1/8, 1/4 and 1/2 of its volume with a file scratch after filling with measured water |
| Cloth, or a sand-gravel-charcoal strainer (A01 ch 2) | Remove sediment before dosing | Several folds of clean cotton |
| Pot, fire, wood; or a metal drum cut open (A04 library v04 c1) | Boiling | Any metal pot; fire is lit outdoors or at a vented stove (B11 ch 4) |
| Thermometer; pool-test or chlorine test strips if found | Checking stored water and residual chlorine | Smell and observation only; see section 11 |
| Notebook and pencil, or chalk on a board | Logs | Charcoal on smoothed board; never rely on a screen |

Substitution rule: no step stops at "buy a manufactured part". If there is no bleach, boil. If there is no hose, scoop with a pot or open the drain valve over buckets. If there is no wrench for a drain valve, open the nearest low tap (this drains only the water below it). If there is no measuring device for bleach, use the marked-spoon method and the volumes in Table 4. Bleach very old, unlabelled, scented or with added cleaners is not used for drinking water; boil instead.

Making hypochlorite from salt needs electricity, makes a hazardous gas and needs specialist review; it is not in this chapter.

## 4. Region data: what a block holds and how it is rationed

### 4.1 Four operating conditions

| Condition | Ration (drink and cook) | Wash and sanitation water | Source rule |
|---|---|---|---|
| Standard: municipal supply failing but not yet gone; boil notice | Normal supply; boil or bleach all drinking water | Normal | Follow the local authority; this chapter is the backup |
| Resource-constrained: supply gone; stores intact; time to organise | 4 L per person per day (Health Canada kit guidance: 2 L drinking plus 2 L for cooking and cleaning) | Bucket-flush with non-drinking water; hand-wash 1 to 2 L | Heaters, roof or basement tanks, then rain; treat all |
| Emergency: stores falling, large group, no rain yet | 2 L drink only (Health Canada minimum); cook only if water is left | Latrine or pit, no flushing | Add toilet-tank water and pipe-drain water after treatment; ration by log |
| Last resort: store at zero, no safe source reachable | Whatever can be treated: surface water, snow, rain, after settling and boiling | None from stores | Boil at least 1 minute (3 minutes above 1,000 m); any chemical sheen or odour means stop and move people to a cleaner source if one is reachable |

Both ration figures come from Health Canada's emergency page (read in the draft run 2026-12-04, not re-opened). Sick people and nursing mothers need more; A03 ch 4.

### 4.2 Typical volumes (assumed; measure your own)

| Item | Planning value | Note |
|---|---|---|
| Tank water heater | 40 or 50 US gallons = 151 L or 189 L (1 US gal = 3.785 L) | Read the rating plate; about 90% drainable (sediment, dip tube) |
| Toilet tank | about 6 L, older tanks more | Measure with a bucket; 80% usable |
| Roof or basement tank | measure it | Assume 80% usable; the lowest part holds sludge |
| Runoff coefficient C | 0.9 sheet metal; 0.8 asphalt shingle or tar; 0.7 gravel or rough | Planning values, not measured |
| First-flush discard | 1 mm of rain | Planning value |

All of these are `[UNVERIFIED]`: they are assumptions from the draft, not measurements.

### 4.3 The worked-example block (used throughout)

A four-storey, 24-suite block with 60 residents. One 50-gallon heater per suite. One steel or concrete tank on the roof, 2.0 m x 2.0 m x 1.5 m deep, assumed full when supply fails, 80% usable. Toilet tanks of 6 L each, 80% usable. A riser of 50 mm inside diameter, 40 m long. Roof footprint 400 m2 (horizontal area).

### 4.4 Bleach dose: the sources, and where they disagree

| Source (read 2026-12-04 in the draft run) | Dose given | Computed dose* |
|---|---|---|
| CDC "Make Water Safe During an Emergency" (print-only sheet), 5 to 9% unscented bleach | 8 drops ("a little less than 1/8 teaspoon") per US gallon (3.785 L); 16 drops or 1/4 teaspoon if cloudy; wait at least 30 minutes | 8 drops at 0.05 mL = 0.4 mL: 5.3 mg/L (5%) to 9.5 mg/L (9%). 1/8 teaspoon = 0.616 mL: 8.1 to 14.6 mg/L |
| HealthLinkBC "Disinfecting drinking water", about 5.25% (a search excerpt only, never opened) | 2 drops (0.1 mL) per litre; 30 minutes | 5.25 mg/L |
| Health Canada "Food and drinking water safety in an emergency" (page dated 2026-05-08), 5.25% | about 2 drops (0.2 mL) per litre; 30 minutes | 10.5 mg/L |

*mg/L = (mL bleach x % strength x 10) / litres of water, treating the label percentage as grams per 100 mL. Real labels may be weight-based; the error (bleach density about 1.1 g/mL, assumed) is smaller than the spread between the sources. Re-run in `B11_building_water_calc.py` section T3.

**Conflict.** Health Canada's "2 drops = 0.2 mL" implies 0.1 mL per drop; HealthLinkBC's "2 drops = 0.1 mL" implies 0.05 mL per drop. The actual doses differ by a factor of two. This book therefore gives bleach in millilitres, never in drops, and gives a range: **0.1 mL per litre as the minimum and 0.2 mL per litre for cloudy water or cold water** (5.25% bleach), consistent with the CDC doubling for cloudy water. Drop size varies with the dropper; a measured syringe or marked spoon removes the problem. Whether 5 mg/L or 10 mg/L is adequate for a given water and temperature needs water-treatment review `[UNVERIFIED]`.

## 5. Formulas, with worked examples

All the arithmetic in this section was re-run by script on 2026-12-05 and agrees with the draft.

### 5.1 Volume of a tank or a pipe

Rectangular tank: V (L) = length (m) x width (m) x water depth (m) x 1000.
Cylinder: V (L) = (pi/4) x d^2 x h x 1000, dimensions in metres.
Pipe: litres per metre = (pi/4) x ID^2 x 1000, ID in metres. Measure the inside diameter of a cut piece or spare fitting; never assume it from the outside.

**Table 1: litres per metre of pipe (script T1)**

| Inside diameter (mm) | L per metre |
|---|---|
| 12 | 0.113 |
| 15 | 0.177 |
| 20 | 0.314 |
| 25 | 0.491 |
| 32 | 0.804 |
| 40 | 1.257 |
| 50 | 1.963 |
| 75 | 4.418 |
| 100 | 7.854 |

Worked example, riser: 1.963 L/m x 40 m = 78.5 L. A whole building's pipework is usually a small fraction of its stored water (here under 1%), so draining pipes is an emergency measure, or a freeze precaution (section 9), not a supply.
Worked example, roof tank: 2.0 x 2.0 x 1.5 x 1000 = 6,000 L; at 80% usable, 4,800 L.
Worked example, heater: 50 x 3.785 = 189.3 L; at 90% drainable, 170 L.
A 0.57 m diameter by 0.88 m barrel holds 224.6 L (script T2).

### 5.2 Building inventory and days of supply

Total (L) = sum of the usable volumes. Days = total / (people x ration).

For the example block: heaters 24 x 50 gal x 0.9 = 4,088 L; roof tank 4,800 L; toilet tanks 24 x 6 x 0.8 = 115 L (115.2); total 9,003 L.

**Table 2: days of supply, 60 people, 9,003 L (all sources, treated toilet-tank water included)**

| Ration (L per person per day) | Days |
|---|---|
| 2 | 75.0 |
| 4 | 37.5 |
| 15 | 10.0 |

Drinking-grade sources only (heaters and roof tank, 8,888 L): 37.0 days at 4 L per person per day.

Reading it: the block has about five weeks of drink-and-cook water if nothing is spent on flushing. At 15 L per person per day (the humanitarian planning figure cited in B07 from the Sphere standard; not re-read here `[UNVERIFIED]`) it has only ten days. Flushing at 24 L per person per day would consume 9,003 / (60 x 24) = 6.3 days of store. Stopping the flush is the first problem to solve.

A bucket-flush at about 2 L per use (assumed) for 60 people at four uses a day is 480 L per day; at 6 L it is 1,440 L per day (script T10). A pit or bucket latrine with no flush uses none (B11 ch 5).

### 5.3 Bleach volume for a tank, any strength

mL bleach = dose (mL per L) x litres x (5.25 / actual strength %).
Strength factors (script T4): 3% gives 1.75; 4% gives 1.31; 6% gives 0.88; 8.25% gives 0.64; 12% gives 0.44. Use only the labelled strength of an unscented, in-date product.

**Table 4: bleach (5.25%) per volume of clear water**

| Water (L) | mL at 0.1 mL/L | mL at 0.2 mL/L | 5 mL spoons at 0.2 mL/L |
|---|---|---|---|
| 1 | 0.1 | 0.2 | 0.04 |
| 4 | 0.4 | 0.8 | 0.16 |
| 10 | 1.0 | 2.0 | 0.4 |
| 20 | 2.0 | 4.0 | 0.8 |
| 25 | 2.5 | 5.0 | 1.0 |
| 100 | 10.0 | 20.0 | 4.0 |
| 189 | 18.9 | 37.8 | 7.6 |
| 200 | 20.0 | 40.0 | 8.0 |
| 1,000 | 100.0 | 200.0 | 40.0 |

Worked example: a heater drains 170 L. Dose at 0.2 mL/L with 6% bleach: 0.2 x 170 x (5.25 / 6) = 29.75 mL, about 6 teaspoons (5 mL each). (The script's T5 gives 37.9 mL for a full 189 L at 5.25% and 33.1 mL at 6%.)
Worked example: the 4,800 L usable in the roof tank at 0.2 mL/L is 960 mL of 5.25% bleach, about one litre.
Never pour undiluted bleach into a tank: mix the dose into a bucket of the tank's own water, stir, then stir the bucket into the tank.

Contact time: at least 30 minutes before use (CDC, HealthLinkBC and Health Canada agree). A faint chlorine smell after the wait is commonly taught as a sign that some disinfectant remains; it is not a test of safety `[UNVERIFIED]`.

For the whole example block: heaters 24 x 170 x 0.2 = about 816 mL plus the roof tank 960 mL: about 1.8 L of 5.25% bleach for the first treatment of every drink-grade source. Bleach loses strength with age and heat; shelf life is not verified here `[UNVERIFIED]`.

### 5.4 Gravity pressure from a roof tank

p (kPa) = 9.81 x h (m), with h the vertical height of the water surface above the tap.

**Table 5: head and pressure (script T6)**

| h (m) | kPa | psi |
|---|---|---|
| 3 | 29.4 | 4.3 |
| 6 | 58.9 | 8.5 |
| 9 | 88.3 | 12.8 |
| 12 | 117.7 | 17.1 |
| 15 | 147.2 | 21.3 |
| 30 | 294.3 | 42.7 |

Worked example: a tank surface 12 m above a basement tap gives 117.7 kPa there; at a floor 6 m below the tank, 58.9 kPa. A tap higher than the tank surface gets nothing by gravity. Draw from the lowest tap to empty the tank. A roof tank is the only pressure left in the building; a riser that is open at the bottom will empty it by itself into any broken pipe below (shut the main and the tank's own outlet valve when you are not drawing).

### 5.5 Roof catchment

Yield (L) = horizontal roof area (m2) x (rain depth in mm minus first-flush discard in mm) x C. One millimetre of rain over one square metre is one litre. Use the footprint, not the sloped length.

Table 6 (script T7; 400 m2; 10 mm): C = 0.9 gives 3,600 L; 0.8 gives 3,200 L; 0.7 gives 2,800 L, before first-flush loss. One millimetre alone at C = 0.8 is 320 L from this roof.

Worked example, one illustrative month: 40 mm of rain (assumed; replace with your own gauge record), C = 0.8, first flush 1 mm: 400 x (40 - 1) x 0.8 = 12,480 L, or 416 L per day averaged over 30 days. That supports 104 people at 4 L per person per day, or 27.7 people at 15 L. The block's 60 residents can therefore be held at the resource-constrained ration by a month of average rain, provided the water is stored: 12,480 L of containers are needed and the roof tank holds 6,000 L. Use the stock first to make room, or add barrels (a 0.57 x 0.88 m barrel holds about 225 L).

Snow: fresh dry snow carries about one-tenth of its depth as water (a common rule of thumb, `[UNVERIFIED]`). Melting needs heat: 1 kg of ice at 0 degrees C takes about 334 kJ (93 Wh) just to melt (standard latent heat, not re-checked this run `[UNVERIFIED]`), and melting then warming 1 kg to 80 degrees C is about 669 kJ. Melt on a stove or fire you are running anyway (B11 ch 4; B02 ch 5).

Roof water carries bird droppings, dust, roofing and flashing material and, in cities, soot. It is non-drinking until disinfected; discard the first flush; do not collect from roofs with chemical vents, treated-wood or those that carried ash after a fire (C01, C11).

### 5.6 Draining a riser and heater: what comes out

Closing the main stops backflow and keeps what is in the system. Open the highest tap to admit air, then open the lowest drain valve. Only the water below the highest open tap and above the drain comes out; water in dead-end legs above it stays. Nothing drains from a closed system without air entering.

### 5.7 Boiling fuel

Heat for 1 L from 10 to 100 degrees C: Q = m x c x dT = 1 kg x 4.186 kJ/(kg K) x 90 K = 376.7 kJ (script T9; c is a standard value, not re-opened this run).
Wood needed = Q / (heating value x efficiency). With 15 MJ/kg air-dry wood `[UNVERIFIED: assumed; B02 uses 12 to 16 MJ/kg and A10 about 15 for deciduous and 18 for resinous, none re-checked]` and 10% efficiency in an open fire: 0.25 kg per litre; at 20% in a cooking stove, 0.13 kg per litre. 100 L at 10% needs 25.1 kg.

**Table 7: kg of wood per litre (script T9)**

| Heating value (MJ/kg) | Efficiency | kg per L |
|---|---|---|
| 12 | 10% | 0.314 |
| 15 | 10% | 0.251 |
| 15 | 20% | 0.126 |
| 18 | 20% | 0.105 |

Reading it: boiling 240 L a day for 60 people at 4 L is about 60 kg of wood a day at 10% efficiency (240 x 0.251 = 60.2). It is far cheaper in fuel to chlorinate (a few millilitres) and to save the wood for cooking and heat. Boil only when bleach is unavailable or its strength unknown. Latent heat of vapourisation is excluded; one minute of boiling adds a little.

## 6. Procedure

### 6.1 Standard variant (building intact, bleach available, time to organise)

**Step 1: count, do not draw (first two hours).**
1. Walk the building with the water keeper. List every possible store on Form B11-W1: heaters, roof and basement tanks, cisterns, toilet tanks, bathtubs, buckets, pools, fire tanks.
2. **First** fill every clean container from the taps while any pressure remains, even a trickle. Fill bathtubs only after scrubbing them if time allows; tub water is for washing and bucket-flushing, not drinking.
3. **Then** close the building main valve (prevents backflow into the street system as pressure drops). If its location is unknown, close the street-side stop at the meter room. Note the time. Closing the main before filling would leave only what gravity brings from the roof tank.
4. Do not drain heaters, tanks or toilets yet.

**Step 2: water heaters (drinking-grade store).** Hazards: scalding, gas leak, electric shock, falling tank.
1. Switch off the heater's breaker and shut its gas or fuel supply. If gas is smelled, leave and ventilate (warning 5).
2. Let the tank cool for several hours.
3. Open a hot tap upstairs to admit air, attach a hose to the drain valve at the tank base and run it to a bucket. The first litres may be rusty or full of sediment: discard until clear. Use only clear water; the lowest part holds sediment, which is why only about 90% is counted.
4. Strain and treat (Table 4); label each bucket "treated, time, dose".

**Step 3: roof or basement tank.**
1. Look before opening: lid, vermin, leaves, dead birds, chemical smell. A smell of solvent or fuel, or a sheen, means stop (section 11).
2. Measure length, width and water depth with a clean stick; compute volume (5.1).
3. Draw from the lowest outlet. Strain through cloth. Treat clear water at 0.1 mL/L; cloudy water at 0.2 mL/L after settling. Wait 30 minutes.
4. Cover the tank again. A covered tank loses nothing to evaporation.

**Step 4: toilet tanks and other non-drinking stores.**
1. Toilet-tank water (the tank, not the bowl) is usually clean tap water unless a cleaning tablet or dye has been used. Treat it as non-drinking unless there is no other water (emergency tier); then dose at 0.2 mL/L or boil.
2. Bathtubs and buckets filled before the failure: washing and bucket-flushing.
3. Pools, fountains, fire sprinkler and standpipe water, boilers and hydronic loops: non-drinking only (warning 4).

**Step 5: set the ration and begin the log.** From the total (Table 2) choose a ration (4.1). Post it. Count people daily. Recompute every morning: days left = litres remaining / (people x ration). Use Form B11-W2.

**Step 6: add roof catchment.** Clean the roof edge and gutters from a safe place; attach the downspout to a barrel or tank; after the first 1 mm of rain, divert the flow into storage (a hinged elbow or a bucket swap); store covered and dark; treat and log as in Step 3. Record every rain on Form B11-W3.

### 6.2 Resource-constrained variant (no bleach, no tools, no hose)

- No bleach: boil at a rolling boil for at least 1 minute (3 minutes above 1,000 m), using wood from Table 7. CDC also lists chlorine dioxide tablets and iodine, used by label instructions.
- No hose: scoop with a pot or open the drain valve over buckets.
- No wrench: use a low tap; accept that it drains only the part below it.
- No containers: fill bathtubs, the toilet tanks themselves, clean bins lined with a clean plastic bag, and every pot. Do not use containers that held chemicals.
- No time to measure a tank: take the lid off, measure the water depth with a stick, and count it as length x width x depth anyway; a tank you have not counted is assumed to be half what it looks.

### 6.3 Emergency variant (a store falling, no rain yet, group large)

1. Drop to the emergency ration (2 L drink) for all but the sick, infants and nursing mothers (A03 ch 4).
2. Add treated toilet-tank water to the drink-grade count; drain the riser into buckets (about 79 L in the example, under 1%).
3. Stop all washing with stored water. Hand-washing only, at a measured 1 to 2 L per person per day, with the same bucket poured over hands (A03 ch 1).
4. Send two-person, equipped parties to named, pre-checked outside sources (creek, river, ice, rain barrels in nearby yards). Everything from outside is settled, strained and boiled or dosed; any chemical sign means that source is dropped.
5. Review leave-or-stay (B11 ch 2, B11 ch 10) if the store cannot reach the next rain or the next thaw.

## 7. Seasonal calendar (central Alberta baseline)

Values below are reference figures from general knowledge of the Edmonton and Calgary climate and are `[UNVERIFIED]`; replace them with your own gauge and thermometer records (A07 ch 10).

| Months | Water situation | What to do |
|---|---|---|
| Nov to Mar (hard frost; mean temperatures well below freezing) | Rain catchment ends. Exposed pipes, roof tanks and unheated heaters freeze and may burst. Snow is the only incoming water, and melting it costs fuel | Move drinkable water into the warm room (B11 ch 4). Drain exposed riser and branch lines before the freeze if they will not be used. Insulate or drain roof tanks. Collect clean snow from areas away from roads and roofs, melt at the stove you already run |
| Apr (thaw) | Snowmelt and thaw-freeze cycles; refill windows for tanks | Clear gutters and downspouts from a safe position; check for burst pipes by listening and looking for ceiling stains before reopening any valve |
| May to Jun | Rain begins; roof catchment is productive; first flush carries winter dirt, bird droppings and grit | Discard a larger first flush; fill barrels; start Form B11-W3 |
| Jul to Aug | Warm; storm rain; stored water warms and grows bacteria faster | Keep stores covered, cool and dark; re-dose water stored more than a few days if smell or cloudiness develops |
| Sep to Oct | Last rains; freeze approaches | Top up every store; plan drainage; move small stores indoors |

Summer water is plentiful but spoils faster; winter water is slow to fetch and costs fuel. Plan the first winter to carry ice-free water in the warm room, not hope to thaw a roof tank.

## 8. Hazards and warnings (what kills, early signs, what to do)

| Hazard | Early signs | What to do |
|---|---|---|
| Diarrhoeal disease from untreated water | Loose stools, cramps, vomiting in several people, children and the old first | Treated water only for everyone; rehydration per A03 ch 4; isolate the sick; re-check that the source and the dose are right |
| Chemical contamination (fuel, solvent, paint, acid, industrial run-off) | Sheen, sweet or solvent smell, colour, dead vegetation or insects near the source, headache or dizziness after drinking | Stop drinking. Treatment does not remove it. Mark the source; move to another (B11 ch 9) |
| Bleach gas | Sharp smell, coughing, eye pain after mixing with another cleaner | Leave, ventilate, no re-entry until the smell is gone; fresh air; medical help if breathing is difficult (A03 ch 6) |
| Scald, burn, shock at the heater | Hot tank, wet floor near electrics | Cool for hours; electricity off first; never stand in water while touching a live panel |
| Gas leak at the heater | Rotten-egg smell | Leave, touch no switch, light no flame, shut the meter valve only if reachable without a spark, warn the building (B11 ch 7) |
| Fall from a roof or ladder | Wet or icy surface | Use the downspout from below; two people; no roof work in wet, ice, wind or dark |
| Frozen or burst pipe | Silence where flow was expected, a ceiling stain, a trickle on a lower floor | Close the nearest valve above the break, drain the section; move the store to the warm room |
| Theft or conflict over the store | Locked doors forced, lowered levels with no draw | Two keys, witnessed measurements, an agreed written ration (A08 library v08 c4) |
| Lead and copper from old plumbing | Not detectable by eye | Do not use water that has stood in old plumbing for infant formula; prefer heater and roof-tank water to the first draw from long pipes `[UNVERIFIED]` |

## 9. Freezing, and the cold-weather rule

Water expands about 9% on freezing (approximate `[UNVERIFIED]`), enough to split a pipe, a heater tank or a thin tank wall. In central Alberta an unheated block will reach freezing in its exposed pipes and roof tank within days to weeks of a hard cold snap, depending on how much heat the building still holds (B11 ch 4; the example room's neighbours were assumed at 2 degrees C when outside was -5 degrees C). Therefore:

1. In the autumn, top up every store, then move the drinking ration into the warm room (B11 ch 4) in plastic or metal containers filled to about nine-tenths so that ice can expand. Only the few people living in one room can be served this way: 4 people x 4 L x 7 days is 112 L, a dozen buckets. The block's whole month (60 x 4 x 30 = 7,200 L) cannot be warmed; accept that the big tanks may freeze and plan to draw them down first, in the autumn.
2. Drain any riser, branch or heater that will not be used before the freeze, by the sequence in 5.6. Draining is a freeze precaution here even though it recovers little water.
3. Leave a few containers outdoors, covered, to harvest ice that falls out of the sky and is not touched by roofs.
4. Do not thaw a frozen pipe with a flame in a building with timber or foam; wrap and pour warm water, or leave it until a thaw.

## 10. Measurements, tolerances and logs

- Tank dimensions to +/- 1 cm; depth by stick read twice. An error of +/- 2 cm on a 1.5 m depth is about 1.3%.
- Bleach doses to +/- 20% are adequate; the dose spread between sources is a factor of two, so measuring finer is pointless. Measure in millilitres, not drops.
- Record: date, time, source, volume measured, bleach strength, mL added, time added, who, litres issued.
- A falling tank level with no recorded draw is a leak or a theft.

## 11. Inspection and tests

- Smell, colour, sediment, oil sheen: reject any source with fuel, solvent, sweet or chemical smell, or a sheen. Do not taste to find out.
- Test strip for free chlorine or a pool kit, if found, may show whether a residual remains after 30 minutes. No target residual value is given here because it was not confirmed from a primary source `[UNVERIFIED]`.
- A taste test is not a safety test.
- Walk the system daily for leaks, wet ceilings and dripping risers.
- Measure the stored volume weekly and compare with the log.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Rusty or black water from a heater drain | Sediment, corroded anode | Drain until clear; settle; strain; double dose |
| Sheen, solvent, fuel or sweet chemical smell | Industrial or fuel contamination | Stop. Not treatable by chlorine or boiling. Mark the source; use another; B11 ch 9 |
| Rotten-egg smell from a heater | Bacterial action in warm stored water | Do not drink; wash use only, or boil and re-judge |
| Nothing flows from a drain although the tank is full | No air entering at the top | Open a high tap or vent; check for a closed valve |
| Chlorine smell very strong after dosing | Overdose or strong bleach | Let stand open, or dilute with treated water; do not exceed double the doses in Table 4 |
| Cloudy after treatment | Particles, not germs | Settle, strain, then re-dose; boil as a last resort |
| Heater gives cold water only, no flow | Dip tube; cold inlet shut; air lock | Open a hot tap and the drain; check the inlet |
| Roof water brown | Dust, leaf tannins, roofing | Discard first flush; settle |
| Pipe split after a cold night | Freeze | Close the valve above it; drain the section; move the store into the warm room |
| Tank level falls with no draw | Leak or theft | Walk the system; check valves and seals; lock the outlet and keep a witnessed log |

## 13. Maintenance

- Daily: log and ration review. Weekly: walk for leaks and check covers. Monthly: clean and cover all stores; rinse containers with a weak bleach rinse then treated water.
- Re-dose water stored more than a few days if cloudiness or smell develops; keep it cool, dark and covered.
- After long dry spells restart the first-flush routine with a larger discard.
- Replace bleach stock yearly where labelled; check the strength printed on the bottle each time you use a new one.
- Before each freeze: drain, insulate or move (section 9).

## 14. Resource use

For the example block: about 1.8 L of 5.25% bleach for the first treatment of heaters and roof tank. Labour: hand-filling and carrying 60 x 4 = 240 L a day is 24 trips of a 10 L bucket. A first-day inventory takes two to four person-hours per floor `[UNVERIFIED]`. Boiling instead of dosing the same 240 L costs about 60 kg of wood a day (Table 7).

## 15. Quick-reference table (one page, printable)

| Question | Answer |
|---|---|
| First four things | Fill containers; close the main; stop flushing; name the keeper |
| Heater (50 gal) | 189 L, about 170 L drainable; breaker and gas off first; air in at the top, drain at the bottom |
| Tank volume | Length x width x depth (m) x 1000 = litres; take 80% as usable |
| Pipe volume | L/m: 15 mm 0.18; 20 mm 0.31; 25 mm 0.49; 50 mm 1.96 |
| Days left | Litres remaining / (people x ration) |
| Rations | 4 L per person per day standard; 2 L emergency drink only |
| Bleach (5.25%, unscented) | 0.1 mL per L minimum; 0.2 mL per L cloudy or cold; 30 minutes' wait; 1 L water: 0.2 mL; 10 L: 2 mL; 100 L: 20 mL |
| Weaker or stronger bleach | Multiply by 5.25 / strength % |
| No bleach | Boil at a rolling boil 1 min (3 min above 1,000 m) |
| Never drink | Sprinkler, standpipe, boiler, heating loop, pool, fountain, flood water, anything with sheen or odour |
| Roof catchment | Area (m2) x (rain mm minus 1) x C; C 0.9 metal, 0.8 shingle, 0.7 gravel |
| Head | 9.81 kPa per metre of height above the tap |
| Freeze | Water expands about 9%; fill containers to nine-tenths; drain unused pipes |
| Stop signs | Gas smell; chemical smell or sheen; roof wet or icy |

## 16. Cross-references by volume and chapter

- B11: ch 2 (first hours; leave-or-stay), ch 4 (one warm room, freeze arithmetic, fire-fighting water stock), ch 5 (sanitation; the water you do not flush), ch 6 (food and cooking water), ch 7 (gas and entry), ch 9 (chemical sites), ch 10 (long-term water for a block), ch 12 (printed cards and forms).
- A01 ch 2, ch 3; A03 ch 1, ch 4, ch 5, ch 6; A07 ch 1, ch 4, ch 7, ch 10; A08 library v08 c4; A04 library v04 c1 (tools, drums).
- B02 ch 5 (cold-climate fuel and snow melt); B07 ch 4 (open-water loss arithmetic); C01, C09, C11 for fallout, flood and contamination.

## 17. Figure list

- **Figure 3.1 Riser and tank sketch.** Elevation of the four-storey example block: roof tank (2.0 x 2.0 x 1.5 m) on top; a 50 mm riser down the building; a heater and a toilet tank on each floor; the main shut-off valve at the street; the lowest drain valve at the bottom; arrows showing "air in at the highest tap, water out at the lowest drain". Dimensions labelled; not to scale.
- **Figure 3.2 Heater drain sequence.** Four panels: breaker and gas off; open a hot tap upstairs; hose to the drain valve and a bucket; strain and dose.
- **Figure 3.3 Roof catchment.** A downspout feeding a first-flush bucket that fills first, then a hinged elbow swung to a covered barrel; a note "1 mm of rain on 400 m2 = 400 L at C = 1".
- **Figure 3.4 Bleach dose card.** A table of Table 4 with a 5 mL spoon drawn at 1/8, 1/4 and 1/2 marks and the strength factors.
- **Figure 3.5 Water log forms.** Forms B11-W1, W2, W3 drawn full size, ruled with blank rows (printed again in B11 ch 12).
- **Figure 3.6 Freeze map.** A section through a cold block showing which pipes, tanks and heaters freeze first (outside walls, roof, top floor) and a warm room with stored water and an air gap in each container.

## 18. Paper forms

**Form B11-W1: Building water inventory**

| # | Source (heater, roof tank, basement tank, toilet tank, tub, other) | Location | Measured volume (L) | Usable fraction | Usable L | Drink grade? | Treated? (time, mL) |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |

Ten blank rows. Total usable ____ L. People ____. Ration ____ L per person per day. Days remaining = total / (people x ration) = ____.

**Form B11-W2: Daily issue and dose log.** Date ____ Time ____ Keeper ____ Source ____ Litres treated ____ Bleach strength ____ % Dose ____ mL/L Bleach added ____ mL Time added ____ Contact end time ____ Litres issued ____ Litres remaining ____ Notes (smell, colour, leaks) ____.

**Form B11-W3: Roof catchment.** Date ____ Rain depth (mm, straight-sided can) ____ Roof area (m2) ____ C ____ First flush (mm) ____ Yield (L) = area x (rain - flush) x C = ____ Stored in ____.

## 19. Sources

| Item | Source and status |
|---|---|
| Boil 1 min, 3 min at altitude; bleach 8 drops or just under 1/8 tsp of 5 to 9% unscented per gallon, 16 drops or 1/4 tsp if cloudy, wait 30 min; chemicals not removable; chlorine dioxide or iodine as alternatives; filters remove parasites but most portable filters not bacteria or viruses | CDC "Make Water Safe During an Emergency (Print-only)", https://www.cdc.gov/water-emergency/media/pdfs/make-water-safe-during-emergency-p.pdf. Per the draft's source list (full text read 2026-12-04), not re-opened in this run |
| 2 L drink plus 2 L cooking and cleaning per person per day; about 2 drops (0.2 mL) of 5.25% unscented bleach per litre, 30 min; boil first choice; list of non-uses for contaminated water | Health Canada, https://www.canada.ca/en/health-canada/services/food-drinking-water-safe-emergency.html (page dated 2026-05-08). Per the draft's source list, not re-opened |
| 2 drops (0.1 mL) of about 5.25% bleach per litre, 30 min | HealthLinkBC, https://www.healthlinkbc.ca/healthlinkbc-files/disinfecting-drinking-water. A search excerpt only in the draft; never opened |
| 15 L per person per day | Cited in B07 from the Sphere standard; not re-read |
| Heat capacity 4.186 kJ/kg K; 1 US gal = 3.785 L; 1 mm over 1 m2 = 1 L; p = rho g h | Standard values; arithmetic re-run by script 2026-12-05; not individually source-opened |
| Everything else numeric (tank volumes, toilet tank volume, runoff coefficient, first flush, rainfall, wood heating value, efficiencies, flush counts, bucket-flush volume, bleach density, regional climate) | Assumed or general knowledge; `[UNVERIFIED]` |

## 20. Verification notes

**Safety-critical `[UNVERIFIED]` items (verifier first):**
1. Bleach dose range 0.1 to 0.2 mL per litre of 5.25% bleach and the 30-minute contact time. The three sources disagree by a factor of two in the dose; only the CDC sheet and the Health Canada page were read in full, HealthLinkBC only as an excerpt. Needs water-treatment review, including cold water, pH, and Cryptosporidium (chlorine does not reliably kill it; the sources read do not say this either way).
2. Rejection rule for chemical contamination (sheen, solvent or sweet smell) and that boiling or bleach cannot remove it; per CDC and Health Canada as reported in the draft, not re-opened.
3. Gas-smell response and heater-draining safety (breaker, fuel off, cooling time); no plumber or gas-safety review.
4. Non-drinking classes of water (sprinkler, standpipe, boiler, heating loop, pool, fountain, flood).
5. Freeze guidance: 9% expansion; the idea that unheated blocks freeze within days to weeks; fill to nine-tenths. Not measured.
6. Lead and copper from old plumbing; not tested.
7. Bleach label precautions and bleach shelf life (not re-read).
8. Roof safety guidance; not reviewed by anyone with fall-protection training.

**Other `[UNVERIFIED]` items:** heater volumes and drainable fraction, toilet-tank volume, roof tank assumed full and 80% usable, runoff coefficients, first flush of 1 mm, 40 mm monthly rain, wood heating values and efficiencies, flush counts, bucket-flush volume, bleach density, 15 L Sphere figure, snow water ratio of one-tenth, latent heat of melting, the seasonal calendar and all Edmonton and Calgary climate statements, the hours of labour.

**Not checked and not tested:** minimum chlorine residual; anode and sediment chemistry in heaters; sprinkler and boiler water content; the draining sequence and roof catchment have not been tried. **Needs specialist review:** public health, municipal water treatment, plumbing and gas safety, roof access.

**Calculation check:** `review/calc/B11_building_water_calc.py` re-run 2026-12-05; output identical to the saved output file. The extra figures in sections 5.5, 5.7 and 9 (latent heat, 7,200 L per month) were computed by hand-run Python in this run, not saved to a script.

**Inconsistencies in the draft, corrected here:** (1) the draft's step 1 closed the main before filling containers "while pressure remains"; the order is now fill first, then close. (2) The draft gave altitude boiling as 6,500 ft; this chapter uses 2,000 m as the other chapters of the book do (these agree to within a few metres). (3) The draft's closing-the-main step and its section 7.6 differ in order; both are now one sequence in 5.6 and Step 1.
