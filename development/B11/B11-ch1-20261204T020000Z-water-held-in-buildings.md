# B11 Ch1 — Water already held in a city: inventory, recovery, disinfection and roof catchment for a multi-storey building

Additive draft, UTC 2026-12-04. Volume B11 (Urban and industrial environments). Status: DRAFT. All arithmetic is run by script (review/calc/B11_building_water_calc.py, output in review/calc/B11_building_water_calc.out.txt). Bleach dosing rates were read from three official pages on 2026-12-04 (CDC print sheet, Health Canada, HealthLinkBC, the last two as search excerpts) and two of them disagree (section 4.4, correction C-B11-1). Everything else numeric (tank volumes, runoff coefficient, first-flush depth, fuel use, rainfall) is ASSUMED or a physical constant and is labelled as such. No plumber, water-treatment, public-health or fire-protection review; no field test; no print proof.

Cross-references: A01 integrated water and sanitation (development/core/A01-integrated-water-sanitation.md; treatment, storage, latrines); A01 sanitation continuity (development/core/A01-stage01-20261202T233221Z-sanitation-continuity.md); A06 water continuity (development/core/A06-stage09-20261202T222032Z-water-continuity.md); A04 volume measures (development/core/A04-stage05-20261202T224717Z-volume-measures.md; measuring a tank with a stick and tape); B07 Ch1 (storage and loss arithmetic for open ponds, the rural counterpart); B04 Ch1 (damp and mould in closed buildings); C11 industrial contamination (not yet drafted; this chapter only says when to stop and ask); A09 salvage (not yet drafted for this topic). Proposed later B11 chapters, not approved: building habitability and heating without utilities (carbon monoxide, fire); sanitation and waste in dense housing; food stocks and cold chain in a city; safe entry, structural and fire hazards; salvage of metals, wire, pipe and glass as tool stock; industrial site hazards and chemical identification; fuel from wood, waste and scrap; community organisation of a block or district.

## 1. Purpose
When the pumps stop, a city loses piped water within hours to days, but a large amount of water is still inside the buildings: in water heaters, roof or basement tanks, toilet tanks, and the pipes themselves. This chapter lets a reader with a tape, a bucket, a few hand tools and household bleach (or a fire for boiling) (a) count that water before anyone uses it, (b) recover it safely, (c) decide what is fit to drink, what needs treatment and what must never be drunk, (d) set daily rations from the total, and (e) add roof catchment so the store is refilled rather than just spent.

## 2. Principles
1. **Count before you use.** Stored water is a fixed stock. Draw it down knowing the total and the days it must last: Days = usable litres ÷ (people × litres per person per day).
2. **Sanitation is the biggest hidden water user.** A flush toilet at about 6 L per flush (ASSUMED, check the tank) and four uses per person per day is 24 L per person per day, more than six times a drinking-and-cooking ration. Stop using flush toilets with potable water at once (bucket-flush with non-potable water, or latrines per A01).
3. **Water and gravity.** Each metre of height gives 9.81 kPa. A roof tank is a pressure source for the taps below it, and the water above the lowest open tap stays in the pipes until air is let in (section 7.6).
4. **Disinfection is not purification.** Bleach and boiling deal with most bacteria and viruses; they do not remove chemicals, fuel, solvents or metals (CDC: water contaminated with harmful chemicals or toxins cannot be made safe by boiling, disinfecting or filtering). A city has many more chemical hazards than a village (industry, vehicles, cleaning stores), so source choice matters more here.
5. **Clear water first.** Disinfectant is used up by dirt. Cloudy water gets a double dose (CDC) and, better, is settled or strained first.
6. **Never drink from systems that were never drinking systems:** fire sprinkler and standpipe lines, hydronic heating loops and boilers, air-conditioning condensate lines, swimming pools and fountains, and anything that has touched floodwater. Use them for flushing and washing only, if at all.

## 3. Prerequisites
- Ability to measure length, and compute a rectangle or cylinder volume (A04 measures, A07 standards).
- Hand-washing and clean-container discipline (A01 sanitation).
- A designated water keeper for the building who keeps the log (section 18).
- Knowledge of where the main shut-off valve and lowest drain tap of the building are (section 8, step 1).

## 4. Inputs, assumptions and conditions

### 4.1 Four operating conditions
| Condition | Water ration (drink + cook) | Wash and sanitation water | Source rule |
|---|---|---|---|
| Standard (municipal supply failing but not yet gone; authorities giving a boil notice) | Normal supply; boil or bleach all drinking water | Normal | Follow local authority; this chapter used as the backup |
| Resource-constrained (supply gone; stores intact; time to organise) | 4 L per person per day (Health Canada kit guidance is 2 L for drinking plus 2 L for cooking and cleaning; read 2026-12-04) | Bucket-flush with non-potable water; hand-wash 1–2 L | Heaters, roof or basement tanks, then rain; treat all |
| Emergency (stores falling, large group, no rain yet) | 2 L drink only (Health Canada minimum, same page); cook with the 2 L only if there is water for it | Latrine or pit, no flushing | Add toilet tank water and pipe-drain water after treatment; ration by log |
| Last resort (store at zero; no safe source reachable) | Whatever can be treated: surface water, snow, rain, after settling and boiling | None from stores | Accept that water source is untested; boil for at least one minute (3 minutes above 6,500 ft, CDC); for chemical sheen, odour or industrial run-off see section 12 and stop; move people to a cleaner source if one is reachable |

### 4.2 Assumed typical volumes (ASSUMED; measure your own)
- Tank water heater: nominal 40 or 50 US gallons (151 L or 189 L; 1 US gal = 3.785 L). Read the rating plate; assume about 90% is drainable (sediment and the dip tube).
- Toilet tank: about 6 L (ASSUMED for modern low-flush; older tanks hold more). Measure with a bucket.
- Pipe volume per metre of length is computed from the inside diameter (Table 1); measure the inside diameter of a cut piece or a spare fitting, never assume from the outside.
- Roof runoff coefficient C: 0.8 for asphalt shingle or tar, 0.9 for sheet metal, 0.7 for gravel or rough roofs (ASSUMED planning values, not measured). First flush discard: 1 mm of rain (ASSUMED).

### 4.3 Inputs for the worked example (used throughout)
A four-storey, 24-suite block with 60 residents. One 50-gallon heater per suite. One concrete or steel tank on the roof, 2.0 m × 2.0 m × 1.5 m deep, assumed full when supply fails, 80% usable (the lowest part holds sludge). Toilet tanks 6 L each, 80% usable. A 50 mm (inside diameter) riser, 40 m long. Roof footprint 400 m² (horizontal area).

### 4.4 Bleach dose: the sources, and where they disagree
| Source (read 2026-12-04) | Dose given | Computed dose* |
|---|---|---|
| CDC "Make Water Safe During an Emergency" (print-only sheet), 5–9% unscented bleach | 8 drops, "a little less than 1/8 teaspoon", per 1 US gallon (3.785 L); 16 drops or 1/4 teaspoon for cloudy water; wait at least 30 minutes | 8 drops at 0.05 mL per drop = 0.4 mL: 5.3 mg/L (5% bleach) to 9.5 mg/L (9%). 1/8 teaspoon = 0.616 mL: 8.1 to 14.6 mg/L |
| HealthLinkBC "Disinfecting drinking water", about 5.25% | 2 drops (0.1 mL) per 1 L; stand 30 minutes | 5.25 mg/L |
| Health Canada "Food and drinking water safety in an emergency" (page dated 2026-05-08), 5.25% | about 2 drops (0.2 mL) per 1 L; stand 30 minutes | 10.5 mg/L |
*Formula: mg/L = (mL bleach × % strength × 10) ÷ litres of water, treating the label percentage as grams per 100 mL. Real labels may be weight-based; the error (bleach density about 1.1 g/mL, an ASSUMED figure) is within the spread of the sources.

**Conflict (C-B11-1).** Health Canada's 2 drops = 0.2 mL implies 0.1 mL per drop; HealthLinkBC's 2 drops = 0.1 mL implies 0.05 mL per drop. The two figures differ by a factor of two in the actual dose. This book therefore gives the dose in millilitres, never in drops, and gives the range: **0.1 mL per litre as the minimum and 0.2 mL per litre for cloudy water or cold water** (5.25% bleach), consistent with the CDC cloudy-water doubling. A drop size varies with the dropper; a measured medicine syringe or a marked 5 mL spoon removes the problem. Which of these doses is adequate for a given water and temperature needs water-treatment review (section 17).

## 5. Tools and how to make them
| Tool | Purpose | If not available |
|---|---|---|
| Tape or knotted cord, folding rule | Tank dimensions | A marked straight stick (A04) |
| Bucket of known volume; marked 1 L container | Calibrate a tank by hand-filling; measure toilet tanks | Calibrate any pail by filling with a measured jug; mark the level with a scratch line |
| Garden hose or clear plastic tube, 5–10 m | Siphon and drain a tank or heater; read a water level | Hollow plant stem is not recommended; use a length of rubber or plastic tube salvaged from appliances; wash it first |
| Adjustable wrench, pipe wrench, screwdrivers | Open drain valves, unions | Any wrench of the right opening; for stuck valves apply penetrating oil and tap, do not force a brittle handle |
| Hacksaw or pipe cutter | Cut a pipe to drain a riser (last resort) | A file edge; or open a union |
| Clean containers with lids (food-grade) | Storage | Washed, rinsed food buckets and glass jars; never containers that held chemicals, fuel or paint |
| Medicine syringe, 5 mL measuring spoon, or a marked cup | Bleach dosing | Mark a clean spoon at 1/8, 1/4 and 1/2 of its volume with a file scratch after filling with measured water |
| Cloth, sand-gravel-charcoal strainer (A01) | Remove sediment before dosing | Several folds of clean cotton |
| Pot, fire, wood | Boiling | Metal drum cut open (A04) |

## 6. Substitution rule
No step may stop at "buy a manufactured part".
- No bleach: boil for at least one minute (CDC). If fuel is short, use the fuel table (Table 6) to plan; bleach is lighter and cheaper in fuel, but check its strength (section 7.3). CDC also lists chlorine dioxide tablets or iodine as options, used by label instructions. A long-term plan for making hypochlorite from salt is not in this chapter (needs electricity, a hazardous gas, and specialist review).
- No hose for siphon: scoop with a pot, or open the drain valve and catch water in buckets.
- No wrench for a drain valve: open the nearest low tap on the system; this only drains water below the tap.
- No gauge for the amount of bleach: use the marked-spoon method (section 5) with the volumes in Table 3; weak bleach is compensated by the strength factors in section 7.3.
- Bleach very old, unlabelled, scented, colour-safe or with added cleaners: do not use for drinking water (CDC specifies unscented bleach). Boil instead.

## 7. Calculations with worked examples

### 7.1 Volume of a tank or a pipe
Rectangular tank: V (L) = length (m) × width (m) × water depth (m) × 1000.
Cylinder: V (L) = (π/4) × d² × h × 1000 (metres).
Pipe: litres per metre = (π/4) × ID² × 1000, ID in metres.

**Table 1 — Litres per metre of pipe (computed)**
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

Worked example: the 50 mm riser, 40 m long: 1.963 × 40 = 78.5 L (script T8). A whole building's pipework is usually a small fraction of its stored water (here under 1%), so draining pipes is an emergency measure only.
Worked example: the roof tank, 2.0 × 2.0 × 1.5 m: 2 × 2 × 1.5 × 1000 = 6000 L; usable at 80% is 4800 L.
Worked example: a 50 US gal heater: 50 × 3.785 = 189.3 L; at 90% drainable, 170 L.

### 7.2 Building inventory and days of supply
Total (L) = Σ (usable volumes). Days = Total ÷ (people × rate).

For the example block (script T8): water heaters 24 × 50 gal × 0.9 = 4088 L; roof tank 4800 L; toilet tanks 24 × 6 × 0.8 = 115 L; total about 9003 L (rounded).
**Table 2 — Days of supply, 60 people, total 9003 L (all sources, including treated toilet-tank water)**
| Ration (L per person per day) | Days |
|---|---|
| 2 | 75.0 |
| 4 | 37.5 |
| 15 | 10.0 |
Only drink-grade sources (heaters and roof tank, 8888 L): 37.0 days at 4 L per person per day.
Reading it: the building has about five weeks of drink-and-cook water if nothing is spent on flushing. At 15 L per person per day (the humanitarian figure cited in B07, not re-read here) it has only ten days. The 24 L per person per day of flushing (4 uses at 6 L, section 2) would use the whole store in 9003 ÷ (60 × 24) = 6.3 days. The flush toilets are the problem to solve first.

### 7.3 Bleach volume for a tank, any strength
mL bleach = dose (mL per L) × litres × (5.25 ÷ actual strength %).
Strength factors (script T4): 3% → 1.75; 4% → 1.31; 6% → 0.88; 8.25% → 0.64; 12% → 0.44. Use only the labelled strength of an unscented, in-date product; if the strength is unreadable, boil.

**Table 3 — Bleach (5.25%) per volume of clear water, mL (and 5 mL teaspoons at the higher dose)**
| Water (L) | At 0.1 mL/L | At 0.2 mL/L | Teaspoons at 0.2 mL/L |
|---|---|---|---|
| 1 | 0.1 | 0.2 | 0.04 |
| 4 | 0.4 | 0.8 | 0.16 |
| 10 | 1.0 | 2.0 | 0.4 |
| 20 | 2.0 | 4.0 | 0.8 |
| 25 | 2.5 | 5.0 | 1.0 |
| 100 | 10.0 | 20.0 | 4.0 |
| 189 | 18.9 | 37.8 | 7.6 |
| 200 | 20.0 | 40.0 | 8.0 |
| 1000 | 100.0 | 200.0 | 40.0 |

Worked example: a 189 L heater (170 L actually drained) is disinfected at 0.2 mL/L with 6% bleach: 0.2 × 170 × (5.25 ÷ 6) = 29.8 mL, about 6 teaspoons. For roof-tank water that is cloudy, use 0.2 mL/L after settling. Measure the full 6000 L tank (usable 4800 L) in batches: 4800 × 0.2 = 960 mL at 5.25%, or about 1 L of bleach for the lot. Do not pour undiluted bleach into a tank; mix into a bucket of the tank's water and stir the bucket in.

Contact time: at least 30 minutes before use (CDC, HealthLinkBC, Health Canada all say so). A faint chlorine smell after the wait is a commonly taught sign that some disinfectant remains; this is NOT a source-read test and does not prove safety (unverified).

### 7.4 Gravity pressure from a roof tank
p (kPa) = 9.81 × h (m), with h the vertical height of the water surface above the tap.
**Table 4 — Head and pressure (script T6)**
| h (m) | kPa | psi |
|---|---|---|
| 3 | 29.4 | 4.3 |
| 6 | 58.9 | 8.5 |
| 9 | 88.3 | 12.8 |
| 12 | 117.7 | 17.1 |
| 15 | 147.2 | 21.3 |
| 30 | 294.3 | 42.7 |
Worked example: a tank surface 12 m above a basement tap supplies 117.7 kPa there; at the 3rd floor (6 m below the tank) 58.9 kPa. A tap higher than the tank surface gets nothing by gravity. This is why rooftop tanks tend to feed only the upper suites easily and the basement most strongly; draw from the lowest tap to empty the tank.

### 7.5 Roof catchment
Yield (L) = horizontal roof area (m²) × (rain depth in mm − first flush discard in mm) × C. (1 mm of rain over 1 m² is 1 L.) Use the horizontal projection (footprint), not the sloped length.
Table 5 (script T7, 400 m², 10 mm): C = 0.9 → 3600 L; 0.8 → 3200 L; 0.7 → 2800 L, before first-flush loss.
Worked example, illustrative month: 40 mm of rain (ASSUMED; replace with the local record), C = 0.8, first flush 1 mm: 400 × (40 − 1) × 0.8 = 12,480 L, or 416 L per day averaged over 30 days. That supports 104 people at 4 L per person per day, or 28 people at 15 L. The block's 60 residents therefore can be kept at the resource-constrained ration by a month of average rain, if the water is stored (needs 12,480 L of containers; the roof tank holds 6000 L, so a second store, or using the water first, is needed).
Snow: depth of water in snow is about one-tenth of the depth of snow for fresh dry snow (a common rule of thumb, unverified here; B02 deals with snow-melt fuel).
Caution on roofs: roof water contains bird droppings, dust, roofing and flashing material, and in cities fallout and soot. Treat as non-drinking until disinfected; discard the first flush; do not collect from roofs with chemical vents, from treated-wood or from roofs that carried ash after a fire (C-series volumes). Do not climb a wet or iced roof; use hand-held collection of drainage at the downspout.

### 7.6 Draining a riser and heater: order of operations
1. Shut the building main (stops backflow and keeps what is in the system).
2. Open the highest tap (admits air). Then open the lowest drain valve.
3. Volume that comes out is only the part below the highest open tap and above the drain; water in dead-end legs above stays.

### 7.7 Boiling fuel
Heat for 1 L from 10 °C to 100 °C: Q = m × c × ΔT = 1 kg × 4.186 kJ/(kg·K) × 90 K = 376.7 kJ (script T9; c = 4.186 kJ/kg·K is a standard value, not re-read from a source this run).
Wood needed = Q ÷ (heating value × efficiency). With 15 MJ/kg air-dry wood (ASSUMED; B02 uses 12–16 MJ/kg and A10 notes about 15 for deciduous and about 18 for resinous, none of which were re-verified for this chapter) and 10% efficiency in an open fire: 0.25 kg per litre; at 20% in a cooking stove, 0.13 kg per litre. 100 L: 25.1 kg at 10%.
**Table 6 — kg wood per litre (script T9)**
| Heating value (MJ/kg) | Efficiency | kg per L |
|---|---|---|
| 12 | 10% | 0.314 |
| 15 | 10% | 0.251 |
| 15 | 20% | 0.126 |
| 18 | 20% | 0.105 |
Reading it: boiling 240 L per day for 60 people at 4 L is about 60 kg of wood per day at 10% efficiency. It is far cheaper to chlorinate (a few millilitres) and to save the fuel for cooking; boil only if bleach is unavailable or its strength unknown. The latent heat of vapourisation is excluded: boiling for one minute adds a small amount.

### 7.8 Cooking-and-flushing demand check
A non-potable store for flushing, 60 people, 4 uses per day: 6 L per flush gives 1440 L per day; bucket-flush at about 2 L per use (ASSUMED) is 480 L per day (script T10). A pit latrine uses none (A01).

## 8. Procedure

### Step 1 — Count, do not draw (first two hours)
1. Walk the building with the water keeper. List every possible store in the log form (section 18): heaters, roof and basement tanks, cisterns, toilet tanks, bathtubs, buckets, pools, fire tanks.
2. Close the building main valve (prevents backflow). If its location is unknown, close the street-side stop at the meter room; note the time.
3. Do not drain heaters, tanks or toilets yet. First fill every clean container from the taps while pressure remains (even a trickle).

### Step 2 — Water heaters (potable-grade store)
Hazards: scalding, gas leak, electric shock, falling tank.
1. Turn off the electric breaker for the heater and shut the gas or fuel supply to it. If gas is smelled, leave and ventilate; do not operate switches (C-series and B11 later chapter on fire).
2. Let the tank cool for several hours; the water inside can be scalding hot.
3. Open a hot tap upstairs to admit air, then attach a hose to the drain valve at the tank base and run it to a bucket. The first litres may be rusty or have sediment: discard until clear; use only the clear water (the lowest part holds sediment, which is why only about 90% is counted).
4. Treat per section 7.3; label buckets "treated, time, dose".

### Step 3 — Roof or basement tank
1. Look at the tank before opening: lid, vermin, leaves, dead birds, any chemical smell. If it smells of solvents, fuel or has a sheen, stop (section 12).
2. Measure: length, width, and depth of water with a clean stick; compute volume (7.1).
3. Draw from the lowest outlet. Strain through cloth. Treat clear water at 0.1 mL/L; treat cloudy water at 0.2 mL/L (CDC doubling). Wait 30 minutes.
4. Cover the tank again; a covered tank loses nothing to evaporation (B07 describes the loss arithmetic for open water).

### Step 4 — Toilet tanks and other non-drinking stores
1. Toilet tank water (not the bowl) is usually clean tap water unless a cleaning tablet or dye has been used. Treat as non-drinking unless there is no other water (emergency tier), then treat as in 7.3 and boil or dose at 0.2 mL/L.
2. Bathtubs and buckets filled before the failure: use for washing and bucket-flushing.
3. Swimming pools, fountains, fire sprinkler and standpipe water, boilers and hydronic loops: non-drinking use only (principle 6).

### Step 5 — Set the ration and begin the log
From the total (Table 2) choose a ration (4.1). Post it. Count people daily. Re-compute days remaining every morning: Days left = litres remaining ÷ (people × ration).

### Step 6 — Add roof catchment
Clean the roof edge and gutters; attach the downspout to a barrel or tank; after the first 1 mm of rain, divert the flow into storage (a hinged elbow or a bucket swap); store covered and dark; treat and log as in Step 3.

## 9. Drawings
Plate B11-F01 (development/illustrations/B11/B11-F01-building-water-inventory.svg): sectional diagram of the example block showing the roof tank, riser, heaters, toilet tanks, shut-off, drain valve and the "air in at the top, drain at the bottom" rule. Monochrome, not to scale, with dimensions of the example. Draft, XML checked, not print-proofed.

## 10. Measurements, tolerances and logs
- Tank dimensions to ±1 cm; depth by stick, read twice. Error of ±2 cm on a 1.5 m deep tank is about 1.3%.
- Bleach doses to ±20% are adequate for the ranges in this chapter; the dose spread between sources is a factor of two, so measuring finer is pointless. Measure bleach in millilitres, not drops.
- Record: date, time, source, volume measured, bleach strength, mL added, time added, who, litres issued.

## 11. Inspection and tests
- Smell, colour, sediment, oil sheen: reject any source with fuel, solvent, sweet or chemical smell or a sheen.
- Test strip for free chlorine or a pool test kit, if available, may be used to see whether a residual remains after 30 minutes; no residual value is given here because the target was not confirmed from a primary source this run (unverified).
- Taste test is not a safety test.
- Walk the system for leaks every day; a falling tank level with no draw means a leak or theft.

## 12. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Rusty or black water from a heater drain | Sediment, corroded anode | Drain until clear; settle; strain; double dose |
| Sheen, solvent, fuel, or sweet chemical smell | Industrial or fuel contamination of source | Stop. Not treatable by chlorine or boiling (CDC). Mark the source; seek another; C11 |
| Strong smell of rotten eggs from a heater | Bacterial action in warm stored water | Do not drink; wash use only; or boil then discuss |
| Nothing flows from a drain although the tank is full | No air entering at the top | Open a high tap or vent; check for a closed valve |
| Chlorine smell very strong after dosing | Overdose or strong bleach | Let stand in an open container, or dilute with treated water; do not exceed double the doses |
| Cloudy after treatment | Particles, not germs | Settle, strain, then re-dose; boil as a last resort |
| Heater tank cold water only, no flow | Heater dip tube; cold inlet shut; air lock | Open hot tap and the drain; check the inlet |
| Roof water brown | Dust, leaf tannins, roofing | Discard first flush; settle |

## 13. Maintenance
- Daily log and ration review; weekly walk for leaks; cover and clean all stores monthly; cleaning containers with a weak bleach rinse then a rinse with treated water.
- Replace the first-flush discard routine after long dry spells. Keep stored water cool and dark.
- Re-dose water stored more than a few days if cloudiness or smell develops. Keep stored water covered.

## 14. Resource use
For the example block: bleach 1 L is enough for the 4800 L roof tank at 0.2 mL/L (960 mL); the 24 heaters need about 24 × 170 × 0.2 = 816 mL at 5.25%. Together about 1.8 L of bleach. Bleach loses strength over time (shelf life and storage temperature are unverified here; replace stock yearly where labelled). Labour: hand-filling and carrying 60 people × 4 L = 240 L per day is 24 trips of a 10 L bucket per day.

## 15. Environmental limits
- Freeze: a tank or exposed pipe can burst when it freezes; water expands about 9% on freezing (approximate, unverified here). In cold climates, drain exposed pipes and keep the stores inside heated space (B01, B02, B03).
- Heat: warm stored water breeds bacteria faster; keep cool and covered.
- Rain: the catchment assumes rain; in snow see B02. Ash and fallout (C-series) make roof water non-drinkable.
- Earthquake or fire damage: pipes broken, a tank may be damaged or contaminated.

## 16. Risks and hazards
- Scalding, falling, electric shock when working near heaters and roofs.
- Gas leaks: do not operate gas valves unless trained; the safest action is to close and leave.
- Bleach: do not mix with ammonia, acids, or other cleaners (toxic gas); use in ventilated space; keep from children; do not swallow undiluted; splashes need immediate rinsing. These are standard label precautions, not re-read this run.
- Falling from roofs while collecting or inspecting a tank.
- Disease from untreated water: diarrhoeal infections kill the weak first; give priority of treated water to infants, the sick, pregnant and the old. Medical review of rehydration is in A03.
- Chemical contamination in a city (fuel stations, workshops, laundry, labs): do not treat, avoid.
- Social risk: a water store attracts theft and conflict. Agree rations openly (A08).

## 17. Notes on checks
- Calculations: script run once by the author; independent re-run not yet done. The conflict C-B11-1 shows that the sources' dose differs by a factor of two; the drop sizes are inferred. The CDC "8 drops" corresponds to 0.4 mL only if a drop is 0.05 mL, an assumption.
- Sources read: CDC print sheet (full text, 2026-12-04); Health Canada page (full text, 2026-12-04, dated 2026-05-08); HealthLinkBC page as a search excerpt only.
- Not checked: bleach strength degradation; adequacy of 5 mg/L versus 10 mg/L for clear and cold water; minimum residual; effect of pH; Cryptosporidium resistance to chlorine (not stated in the sources read; CDC says disinfecting kills "most viruses and bacteria" and that filters labelled for parasites remove parasites); lead and copper in old plumbing; water-heater anode and sediment chemistry; sprinkler and boiler water content.
- Needs specialist review: public health, municipal water treatment, plumbing and gas safety, structural safety of roof access.
- Not tested: the draining sequence and the roof catchment have not been tried.

## 18. Paper forms

**Form B11-W1 — Building water inventory**
| # | Source (heater / roof tank / basement tank / toilet tank / tub / other) | Location | Measured volume (L) | Usable fraction | Usable L | Drink grade? | Treated? (time, mL) |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
(Ten blank rows.) Total usable: ____ L. People: ____. Ration: ____ L per person per day. Days remaining = total ÷ (people × ration) = ____.

**Form B11-W2 — Daily issue and dose log**
Date ____ Time ____ Keeper ____ Water source ____ Litres treated ____ Bleach strength ____ % Dose ____ mL/L Bleach added ____ mL Time added ____ Contact end time ____ Litres issued ____ Litres remaining ____ Notes (smell, colour, leaks) ____

**Form B11-W3 — Roof catchment**
Date ____ Rain depth (mm, measured with a straight-sided can) ____ Roof area (m²) ____ C ____ First flush (mm) ____ Yield (L) = area × (rain − flush) × C = ____ Stored in ____

## 19. Cross-references
A01 water and sanitation; A03 rehydration (sick children, adult dehydration) and disease; A04 volume and tank measuring; A05 power budget (for pumps later); A06 water continuity; A07 units; A08 rationing and trust; B01–B04, B07 for climate-specific water; C-series (flood, fallout, contamination) for source exclusion.

## 20. Sources and verification status
| Item | Source / status |
|---|---|
| Boil 1 min, 3 min above 6,500 ft; bleach 8 drops or just under 1/8 tsp of 5–9% unscented per gallon, 16 drops or 1/4 tsp if cloudy, wait 30 min; chemicals not removable; chlorine dioxide or iodine alternatives; filters remove parasites but most portable filters not bacteria or viruses | CDC "Make Water Safe During an Emergency (Print-only)" https://www.cdc.gov/water-emergency/media/pdfs/make-water-safe-during-emergency-p.pdf, full text read 2026-12-04 |
| 2 L drink plus 2 L cooking/cleaning per person per day; about 2 drops (0.2 mL) of 5.25% unscented bleach per litre, 30 min; boil first choice; list of non-uses for contaminated water | Health Canada, https://www.canada.ca/en/health-canada/services/food-drinking-water-safe-emergency.html, full text read 2026-12-04 (page dated 2026-05-08) |
| 2 drops (0.1 mL) of about 5.25% bleach per litre, 30 min | HealthLinkBC, https://www.healthlinkbc.ca/healthlinkbc-files/disinfecting-drinking-water, search excerpt only, not opened |
| 15 L per person per day | Cited in B07 Ch1 from the Sphere standard as a fetched summary; not re-read here |
| Tank volumes, toilet tank, runoff coefficient, first flush, rainfall, wood heating value and efficiencies, flush counts, bucket-flush volume, bleach density | ASSUMED, unverified |
| Water heat capacity 4.186 kJ/kg·K; 1 US gal 3.785 L; 1 mm over 1 m² = 1 L; p = ρgh | Standard physical or unit values; arithmetic checked by script; not individually source-opened this run |
| Everything in the chapter | DRAFT. Not source-verified beyond the rows above; not specialist-reviewed; not tested. |
