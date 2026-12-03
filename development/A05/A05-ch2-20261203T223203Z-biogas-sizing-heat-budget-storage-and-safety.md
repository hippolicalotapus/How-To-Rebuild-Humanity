# A05 Chapter 2C — Biogas: sizing the digester, the winter heat budget, gas storage, pipes, burners and the hazards

Status: DRAFT, calculation-checked by the author only (review/calc/A05_biogas_calc.py; output in review/calc/A05_biogas_calc.out.txt; 26 checks, 0 fail; figures by review/calc/A05_biogas_make_figures.py). Develops Vol05 Ch2 Section 8 (Biogas, 8.1 to 8.7) and the biogas lines of checklist 14. The original text is unchanged in the archive. **Not specialist-reviewed. No digester was built, filled, fired or measured. This is not a tested plan.** Where this chapter says "assumed" the number is a planning guess to be replaced by your own measurement. Three additive correction notes are proposed in Section 19 (C-A05-5, C-A05-6, C-A05-7).

## 1. Purpose
The original says what biogas is, gives a rough size table for a family of five, lists four digester types and tells the builder to heat, insulate and be careful. It does not show how big the gas holder must be, how much heat a winter digester needs compared with the gas it makes, why a propane burner fails, how wide the gas pipe must be, what the leak and poison limits are in a real room, or how long a filter lasts. This chapter supplies those checks as arithmetic a reader can do with a pencil, so that a farm can decide whether a digester is worth building, size one, and run it without being killed by it.

The most important result is a negative one, and it is stated first: in central Alberta a digester that is heated in January burns most of the gas it makes if it is heated from its own gas (Section 8). The honest plan is a seasonal digester, or a digester heated from wood or a heater already running, and not a "free gas all winter" machine.

## 2. Principles
- **Biogas is fuel plus poison plus asphyxiant.** About 55 to 65 % methane, 35 to 45 % carbon dioxide and traces of hydrogen sulphide (the original). Methane burns and explodes; carbon dioxide displaces air; hydrogen sulphide (H2S) kills at concentrations lower than the explosive limit (Section 14).
- **Energy.** Methane's lower heating value is about 35.8 MJ/m3 (the IEA gives about 36 MJ/m3 for biomethane and 16 to 28 MJ/m3 for biogas). At 60 % methane the gas holds 21.5 MJ/m3, 5.97 kWh per m3, about 0.57 of natural gas at 38 MJ/m3 (script Section 1). The original's 20 to 25 MJ/m3 and "three-fifths of natural gas" both reproduce.
- **Bacteria set the schedule.** The original's rule is that the rate falls by half for each 10 C drop and nearly stops below about 15 C. Everything in Sections 6 to 8 follows from taking that rule seriously. The rule is the original's and is flagged [UNCERTAIN] there; real methanogens fall off faster than this at the cold end.
- **Low pressure everywhere.** The gas is held at 400 to 1000 Pa (4 to 10 cm of water), roughly one hundredth of an atmosphere. That is enough to push gas through a short, wide pipe and through a burner jet, and not enough to forgive a narrow pipe or a long one (Section 11).
- **The digester is a thermal mass that wants to be a seasonal store.** A 6 m3 buried, insulated tank has a time constant of about 79 days with no feeding (script Section 5): it carries warmth across weeks but not across a winter.
- **Nothing here replaces firewood.** Biogas cooks and lights; the original calls it a supplement. The numbers below support that.

## 3. Prerequisites
A01 Chapter 3 (wood fuel and the fuel log) and Chapter 4 (carbon monoxide). A02 for manure, livestock housing and fertiliser use; Vol 2 Chapter 6 (compost, biochar) and Vol 3 Chapters 1 and 2 (hand washing, sanitation). A04 clay and brick chapters (lime-clay mortar, bricklaying). A05 Ch2A (carbon monoxide bounding in a room) and Ch2B (the rocket heater, which can heat a digester). Ability to use a level, tape, plumb line, a clear-hose water level and a U-tube manometer (Section 5); to weigh manure; to read a thermometer.

## 4. Materials and conditions of use
| Condition | What it means here | Materials |
|---|---|---|
| **Standard** | Housed cattle or pigs, a masonry or tank digester, a steel gas drum, wide pipe, a burner made for low-pressure gas, a filter, a CO alarm in the kitchen | Section 7 |
| **Resource-constrained** | Plastic tube or a salvaged tank; hose for pipe; a salvaged propane burner with an enlarged jet; rusty steel wool | Sections 7.3, 12 |
| **Emergency** | Gas is wanted fast, or the digester has failed or leaks | Section 15 |
| **Last resort** | No safe equipment | Do not make biogas; use wood (Section 15) |

## 5. Tools and how to make them
- **U-tube manometer.** A clear hose (about 6 to 8 mm bore), 1 m long, bent into a U on a board with a ruler behind it, half filled with water (a drop of ink helps). The height difference between the two water surfaces in cm is the pressure in cm of water; 1 cm of water is 98 Pa. This measures the gas pressure, tests the pipe, and sets the burner. Cost: nothing. Without it nothing in Sections 9 to 12 can be checked.
- **Gas meter by marks.** On a floating drum, paint a scale on the guide pole or the drum wall in litres (rise in cm × drum area in m2 × 10). A 1.0 m diameter drum holds 7.85 L per cm of rise.
- **Thermometer.** A stem thermometer in a sealed tube in the slurry or a probe on a string, read daily at the same hour.
- **Soap-water bottle** for leak tests (never a flame).
- **Rope, harness and a second person** for any work at a manhole (Section 14.4). The harness is for pulling someone out from outside; nobody goes in.
- **Weighing:** a hanging balance or a pole-and-counterweight for manure, and a 20 L bucket marked at 10 and 20 L.
- **Pipe cutter, hose clamps, a sharp knife, a file** for the pipe work. Clamp a hose on a barb with two stainless or galvanised clamps.
- **Substitutes:** a hose and a bucket of water replace a manometer in an emergency (blow gently into the hose; the depth to which it dips is the pressure); a candle flame is NOT a leak detector.

## 6. Sizing the digester
### 6.1 Check of the original's manure and gas figures
The original gives 0.025 to 0.04 m3 of gas per kg of fresh cattle manure, 40 to 60 kg/day for a family, a 1:1 mix with water (6 to 10 % solids) and 100 L/day of slurry. The script cross-checks them:

| Check | Result | Verdict |
|---|---|---|
| Volatile solids of 1 kg fresh cattle manure, assumed 12 % total solids × 85 % volatile | 0.102 kg | assumed, not measured |
| Implied specific yield at 0.025 and 0.04 m3/kg | 0.25 and 0.39 m3 gas per kg volatile solids fed | within the usual 0.2 to 0.4 range for cattle manure (order of magnitude from general knowledge and literature search excerpts; no primary table read) |
| Solids in a 1:1 mix of 50 kg manure with 50 L water | 6.0 % | the low end of the original's 6 to 10 % |
| Gas from 40, 50, 60 kg/day at 0.025 to 0.04 | 1.00 to 1.60; 1.25 to 2.00; 1.50 to 2.40 m3/day | the cooking need (1.5 to 2) needs about 50 to 60 kg/day |

The original reproduces. The weak point is the manure input, not the gas figure: a fresh-manure supply of 40 to 60 kg/day is the collectable manure of several housed cattle, and the original notes this ("about 2 to 3 housed cattle"). A herd on pasture leaves the dung in the field.

### 6.2 Cooking demand and what it saves
**Formula.** Daily gas = persons × 0.3 m3 (the original). Energy = gas × 21.5 MJ/m3. Useful heat = energy × burner efficiency.
**Worked example.** Five people: 1.5 m3/day (the original's table is 1.5 to 2; this chapter designs for the midpoint 1.75 m3/day). At 1.75 m3/day: 37.6 MJ/day gross, 20.7 MJ useful at an assumed 55 % burner efficiency. If the same cooking were done on a wood fire at an assumed 15 % efficiency it would take 9.6 kg/day of air-dry wood (14.3 MJ/kg); at 10 % 14.5 kg/day; at 25 % 5.8 kg/day (script Section 3). The wood saving is real but it depends entirely on the cooking efficiency you replace; measure yours.

### 6.3 Volume
**Formula.** Liquid volume = daily slurry × retention time. A tank has about 20 % extra for gas headspace; a tube about 50 % extra (it is filled two-thirds).

| Retention | Liquid at 100 L/day | Tank with 20 % headspace | Tube (one third gas) |
|---|---|---|---|
| 40 days | 4.0 m3 | 4.8 m3 | 6.0 m3 |
| 60 days | 6.0 m3 | 7.2 m3 | 9.0 m3 |
| 90 days | 9.0 m3 | 10.8 m3 | 13.5 m3 |

The original's 4 to 7 m3 warm and 5 to 10 m3 cool volumes agree with this arithmetic at 40 to 90 days. The temperature link is the problem:

**Temperature scaling by the original's own rule.** If the rate halves per 10 C and 4 m3 serves at 35 C, the same gas needs 5.7 m3 at 30 C, 8.0 at 25, 11.3 at 20 and 16.0 m3 at 15 C. Read the other way, the original's "cool" volumes of 5 to 10 m3 correspond to a digester running at about 32 to 22 C, not at the 15 C where the original says the process nearly stops. A reader who builds 8 m3 and expects full gas at 15 C is expecting a quarter of it. This is proposed as additive note C-A05-6 (Section 19).

## 7. Building the digester (standard and resource-constrained)
### 7.1 Floating-drum digester (original Section 8.4), with checks
The original's outline stands. The additions are the dimensions and the checks.
1. **Tank.** A cylinder of 2.0 m inside diameter and 2.0 m depth holds 6.3 m3 of slurry at full depth and has a wall and floor area of 18.8 m2 (script Section 5). Line with brick or concrete in lime-clay or lime-cement mortar; plaster the inside in several thin coats; fill with water for 1 to 2 days and watch the level before burying.
2. **Dividing wall.** A thin wall from the floor to just below the slurry level, down the middle of a round tank, makes the slurry travel under it from inlet to outlet (Figure A05-F07, part 4). It reduces short-circuiting of fresh feed to the outlet.
3. **Inlet and outlet.** A 150 mm pipe at the inlet dipping 0.2 m under the slurry surface; an outlet pipe whose lip is a little lower than the inlet lip (original), discharging into an overflow tank. The level stays constant; every litre fed pushes a litre out.
4. **Gas holder.** An inverted drum sized by Section 9, guided by a pole, with its skirt dipping into the slurry or into a separate water ring. A deep water seal (the drum skirt below the surface) keeps the gas in.
5. **Insulation bank** 0.3 m of dry straw or sawdust around the walls, kept dry by a roof or cover (damp insulation loses most of its value; the assumed conductivity of 0.06 W/m K is for dry material).
6. **Site and distances** as the original: south of a wall, within 30 m of the stove, at least 30 m from wells and creeks (original).

### 7.2 Fixed-dome (original Section 8.4b), with geometry and loads
A cylinder of radius 1.25 m topped by a spherical cap of rise 0.55 m (sphere radius 1.70 m) has a cap volume of 1.44 m3. With a cylinder 0.9 m high the total is 5.9 m3 and the cap is 25 % of it; with 1.2 m, 7.3 m3 and 20 % (script Section 12). The original's "dome about one-fifth of the volume" matches the taller version.

Two load checks the original does not give:
- **Uplift.** The gas pressure acts on the whole footprint of the dome. At 50 cm of water head the pressure is 4.9 kPa and the uplift on the 4.9 m2 footprint is 24 kN (about 2.5 tonnes-force); at 100 cm, 9.8 kPa and 48 kN. The earth cover needed to balance it at 1800 kg/m3 (assumed) is 0.28 m and 0.56 m. The original's range of 50 to 100 cm of water in the displacement tank therefore needs a soil cover of at least 0.3 to 0.6 m over the dome, in addition to the masonry's own weight. Do not run the displacement tank higher than the soil cover supports.
- **Manhole plug.** A 600 mm plug at 1.0 m of water head takes a force of 2774 N (283 kgf). It must be weighted or keyed; a loose plank will be lifted. The plug is for installation and repair only; nobody enters (Section 14.4).

The tank and dome both need to hold gas at 5 to 10 kPa: this is far more pressure than the floating drum, and the dome's gas tightness and strength are the least certain parts of the design. Build a small pilot, test it, and treat plaster-and-tallow or bitumen-type sealants as [UNCERTAIN] (the original's tag).

### 7.3 Tube (bag) digester (original Section 8.4a), with volumes
For a polyethylene tube the geometry follows from the flat width: the circumference is twice the flat width and the round area is π r2 with r = flat width / π.

| Flat width × length | Total | Liquid at two-thirds | Retention at 100 L/day |
|---|---|---|---|
| 1.2 m × 8 m | 3.7 m3 | 2.4 m3 | 24 days |
| 1.2 m × 10 m | 4.6 | 3.1 | 31 |
| 1.5 m × 8 m | 5.7 | 3.8 | 38 |
| 1.5 m × 10 m | 7.2 | 4.8 | 48 |

The original's 8 to 10 m by 1.2 to 1.5 m tube therefore holds 2.4 to 4.8 m3 of liquid: at 100 L/day it keeps the slurry 24 to 48 days, the short end of the warm-season figure. Feed it less (60 to 80 L/day) or lengthen it. A tube is a summer machine.

**Film stress.** A relief jar set at 15 cm of water (1472 Pa) loads a tube of 0.45 m radius with a film tension T = p r = 656 N/m, a stress of 1.64 MPa in 0.4 mm (two layers of 0.2 mm, assumed). That is far below the strength of new polyethylene (order 8 to 12 MPa, assumed, not read); the real weaknesses are sunlight, cuts and seams, not the pressure. Use the original's cover, fence and relief jar.

### 7.4 Batch barrel digester (original Section 8.3 item 4)
A closed, sealed barrel or tote of manure and water, left a season, makes gas that must not be stored in the same plastic container (the original says the same). Treat as a learning device for starting a culture; the gas goes to a separate bag or drum. Do not use a container that held chemicals.

## 8. The winter heat budget
This is the calculation that decides whether to build.

### 8.1 Model
A buried, insulated cylindrical tank: D = 2.0 m, H = 2.0 m, 6.28 m3, area 18.8 m2. Insulation: 0.30 m dry straw (k = 0.06 W/m K assumed) plus 0.1 m2K/W for walls and film (assumed): U = 0.196 W/m2K, UA = 3.70 W/K. Thermal mass 25.1 MJ/K (slurry specific heat 4.0 kJ/kg K assumed). Feed: 100 kg/day (50 kg manure + 50 L water), no colder than 0 C (assumed; the latent heat of frozen manure is ignored, so the real winter figures are higher).

The surrounding ground follows the air with damping and lag: air amplitude 13.9 K (Red Deer A, Environment Canada 1991-2020 normals, page read 2026-12-03: monthly means -11.6, -9.8, -4.6, 3.6, 9.7, 13.7, 16.2, 15.2, 10.4, 3.5, -4.7, -10.3 C; annual 2.6 C). At 1.5 m depth with an assumed diffusivity of 0.5e-6 m2/s the amplitude is 7.1 K and the lag 39 days; a 2 K snow-cover offset is assumed. Heat to warm the feed acts like extra conductance: 100 kg/day × 4.0 kJ/kg K = 4.63 W/K, larger than the walls' 3.70 W/K. **Feed heat is 56 % of the total loss.** Neither the soil model nor the insulation was measured; they are planning values.

### 8.2 Heat needed to hold 35 C
| Month | Ground, C | Walls W | Feed W | Total W | MJ/day | Share of the gas (37.6 MJ/day gross) |
|---|---|---|---|---|---|---|
| Jan | -0.8 | 132 | 162 | 294 | 25.4 | 68 % |
| Feb | -2.4 | 138 | 162 | 300 | 25.9 | 69 % |
| Mar | -2.2 | 137 | 162 | 299 | 25.9 | 69 % |
| Apr | -0.2 | 130 | 145 | 275 | 23.8 | 63 % |
| May | 3.1 | 118 | 117 | 235 | 20.3 | 54 % |
| Jun | 6.8 | 104 | 99 | 203 | 17.5 | 47 % |
| Jul | 9.9 | 93 | 87 | 180 | 15.5 | 41 % |
| Aug | 11.6 | 87 | 92 | 178 | 15.4 | 41 % |
| Sep | 11.3 | 87 | 114 | 201 | 17.4 | 46 % |
| Oct | 9.3 | 95 | 146 | 241 | 20.8 | 55 % |
| Nov | 6.0 | 107 | 162 | 269 | 23.3 | 62 % |
| Dec | 2.3 | 121 | 162 | 283 | 24.4 | 65 % |

Heating through a boiler or coil that is 80 % efficient from the digester's own gas takes **85 % of the gas in January** (script Section 5). Even in July it is 41 % of the gross gas before the 80 % efficiency. The conclusion for the original's Section 8.6 strategy 1 (pre-heat the feed water): heating only the feed is 162 W (14.0 MJ/day) at its worst, 37 % of the gross gas without any wall loss.

**Heating with wood instead.** The same January duty from wood at an assumed 70 % heat-transfer efficiency is 2.5 kg/day of air-dry wood. The gas it allows replaces 9.6 kg/day of cooking wood (at 15 % cooking efficiency). Net saving 7.1 kg/day; at 10 % cooking efficiency 11.9; at 25 % 3.2. So a wood-heated winter digester still saves wood, and the saving shrinks as the stove you replace gets better. It also costs daily labour (feeding, stoking) and a hot-water loop or heat exchanger that the original does not detail and this chapter does not specify.

### 8.3 What a passive digester does
A monthly simulation of the same tank with feeding and a constant free heat gain G (a sunny cover, a compost jacket; both assumed) gives the monthly mean temperatures below (script Section 5; Figure A05-F08).

| G, W | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Months at 15 C or above | Output index |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1.6 | 0.2 | -0.5 | 0.2 | 2.9 | 6.5 | 9.9 | 12.1 | 12.0 | 9.7 | 6.4 | 3.6 | 0 | 0.00 |
| 100 | 13.6 | 12.2 | 11.5 | 12.2 | 14.9 | 18.5 | 21.9 | 24.1 | 24.0 | 21.7 | 18.4 | 15.7 | 7 | 0.22 |
| 200 | 25.6 | 24.2 | 23.5 | 24.2 | 26.9 | 30.5 | 33.9 | 36.1 | 36.1 | 33.7 | 30.4 | 27.7 | 12 | 0.70 |
| 300 | 37.6 | 36.3 | 35.5 | 36.2 | 38.9 | 42.5 | 45.9 | 48.1 | 48.1 | 45.7 | 42.4 | 39.7 | 12 | 1.00 |

(The output index is the fraction of the 35 C output, with rate halving per 10 C and zero below 15 C, summed over the year. It is a planning index, not a gas forecast.)

**Reading it.** A buried, insulated, fed tank with no help from the sun or compost does not reach 15 C in any month in central Alberta (maximum 12.1 C in August). The original's "useful gas only from about June to September" therefore needs a free gain of the order of 100 W or more (about 2.4 kWh per day), which a clear south cover, a compost-heat jacket or a warm barn wall must supply; 100 W is a number to measure on your own tank, not a promise. The original's strategies 2 to 5 (compost-heat jacket, insulate hard, warm barn wall, accept a seasonal digester) are the ones the arithmetic supports.

**Cooling after the warm season.** A tank at 30 C in 0 C surroundings, with no heating and no feeding, needs 55 days to fall to 15 C (time constant 79 days, the biology's own heat ignored). So hard insulation extends the season by about two months at the shoulder; it does not carry the winter.

## 9. Gas storage and holder pressure
### 9.1 How much storage
**Method.** Steady production Q per day (1.75 m3/day), burning only in meal windows. The holder must hold the maximum cumulative surplus (script Section 6, minute-step simulation).

| Cooking pattern | Store needed | In hours of production |
|---|---|---|
| One 3 h window (17:00-20:00) | 1.53 m3 | 21.0 h |
| Two windows of 1.5 h (06:30-08:00 and 17:00-18:30), 40/60 | 0.94 m3 | 12.9 h |
| Three 1 h windows (07, 12, 18), equal | 0.87 m3 | 12.0 h |

The original's "about half a day's production" (0.88 m3 at 1.75 m3/day) is correct for two or three meals and too small for a single long cooking period. Size for your own pattern.

### 9.2 The 200 L drum is too small by a factor of four
The original names "a 200 L steel drum for the gas holder". A standard drum has an inside volume of about 0.224 m3 (0.57 m diameter, 0.876 m height; nominal 0.208), which is **3.1 hours of production at 1.75 m3/day and 24 % of the two-meal store.** A 200 L drum is the right holder for a plant making about 0.4 m3/day, a single small cooker or a lamp, not for a family's cooking gas. It is proposed as C-A05-5 (Section 19). A drum for a family is about 1.0 m in diameter and 1.3 m high.

### 9.3 Pressure from the weight
**Formula.** p = m g / A (the drum floats, and its weight divided by its area is the gas pressure).
**Worked example.** A 200 L drum of 18 kg (assumed) has A = 0.255 m2: p = 18 × 9.81 / 0.255 = 692 Pa = 7.1 cm of water, which is inside the original's 5 to 15 cm range and above the minimum for a burner.
For a 1.0 m diameter, 1.27 m high drum (1.0 m3):

| Steel sheet | Mass | Pressure | In cm of water |
|---|---|---|---|
| 1.0 mm | 38 kg | 469 Pa | 4.8 |
| 1.5 mm | 56 kg | 704 Pa | 7.2 |
| 2.0 mm | 75 kg | 938 Pa | 9.6 |

(1.2 m diameter, 1.5 m3: 417, 626 and 835 Pa at 1, 1.5 and 2 mm.) Thin sheet gives less than 5 cm of water; add weight on top (stones, a sand-filled ring) to reach 7 to 10 cm, as the original says ("add weight for more pressure"). The water seal must stand at least p/(ρ g) = 7.1 cm deep outside the skirt (692 Pa) or the gas will blow out under the rim.

### 9.4 Safety valve
Every holder needs a path for the gas to escape harmlessly when it is full: a water seal that blows bubbles (the floating drum's rim does this), or in a tube digester the original's relief jar. Relief gas is vented outdoors, upward, away from any ignition source and away from windows and the intake of any fan.

## 10. Water in the gas
The gas leaves the slurry saturated: 39.4 g of water per m3 at 35 C, 17.2 at 20 C and 6.7 at 5 C (Antoine equation, script Section 11). Cooling from 35 to 5 C along the pipe leaves 33 g per m3, 49 g per day at 1.75 m3/day. This is a small amount but it collects in sags and freezes in winter pipes. Slope the pipe 1 to 2 % toward a trap at the lowest point; fit the trap below frost or inside a warm space; check it weekly; and drain it never into a drain connected to a building (the water carries H2S).

## 11. Gas pipes
**Formulae.** Biogas density 1.155 kg/m3 (60 % methane, 40 % CO2 at 15 C), specific gravity 0.94 relative to air, viscosity 1.25e-5 Pa·s (assumed). Velocity v = Q / A; Reynolds number Re = ρ v d / μ; friction factor f = 64/Re if Re < 2300 (Hagen-Poiseuille), else 0.316 Re^-0.25; loss Δp = (f L/d + K) ½ ρ v2, with K = 3 for fittings assumed.

**Worked example** (script Section 7): one burner of 0.6 m3/h (3.58 kW gross).

| Inside diameter | 15 m run | 30 m run |
|---|---|---|
| 6 mm | 2157 Pa | 4253 Pa |
| 8 mm | 554 Pa | 1088 Pa |
| 12 mm | 65 Pa | 127 Pa |
| 15 mm | 27 Pa | 52 Pa |
| 20 mm | 8 Pa | 16 Pa |

A 692 Pa holder cannot drive a burner through 8 mm of pipe over 15 m: the loss is 80 % of the pressure. At 12 mm and 15 m the loss is 9.4 % of the holder pressure, acceptable; at 15 mm 3.9 %. These bear out the original's "12 to 15 mm for runs under 15 m". With **three burners at once** (1.8 m3/h) the loss in 12 mm × 15 m is 567 Pa, 82 % of the holder's pressure; a household with several burners needs 20 mm pipe or a short run. The values assume the pipe is smooth and the flow is steady; sags with water in them can block flow entirely.

## 12. Burners and why a propane burner fails
**Formula.** The jet velocity v = sqrt(2 Δp / ρ); flow Q = Cd A v. Cd = 0.8 (assumed, sharp-edged orifice).
**Worked example** (script Section 8). Biogas 0.6 m3/h at 500 Pa at the burner: v = 29.4 m/s, jet area gives a diameter of **3.00 mm**. Propane for the same 3.58 kW (0.147 m3/h, 2740 Pa, gas density 1.9 kg/m3): **1.10 mm**. Jet area ratio 7.5. An unmodified 1.10 mm propane jet on biogas at 500 Pa passes 0.080 m3/h = 0.48 kW, **13 % of the heat needed**: a weak, small, slightly yellow flame that will not boil water in reasonable time. Wobbe index (lower-heating-value basis) is 22.1 MJ/m3 for biogas against 49.1 for natural gas, a ratio of 0.45; the burner must pass about twice the gas volume at the same pressure, and a propane or natural-gas burner passes less than that.

Air demand: 60 % methane needs 5.7 m3 of air per m3 of gas (methane alone 9.5). At 500 Pa the jet carries only about 5.7 mN of momentum and draws little primary air, so the flame is partly premixed and partly diffusion: expect a blue cone with a soft tip, not the sharp blue of a pressurised burner. If the flame is yellow at the tips it makes carbon monoxide and soot.

**Making and adjusting a burner.** (1) Take a burner of the right shape (an injector with a mixing tube), drill the jet to 1.5 mm, test, drill to 2.0, 2.5, 3.0 mm, stopping when the flame is blue, steady and sits on the ports; do not exceed the size that gives a steady flame. (2) Adjust the primary air opening in steps; stop when a yellow tip appears and back off. (3) Light it outdoors (Section 13). (4) Use a flame trap (a tube of steel wool or coarse gravel) near the stove, as the original says. The original's [UNCERTAIN] tag stands for the numbers in this paragraph: they are a starting point, not a verified design.

## 13. Procedure: commissioning and daily running (standard conditions)
1. **Leak test of the digester and holder** by water (tank) and by soap-water bubbles on a pressurised line, using the U-tube manometer (a hose, a U of water, and a short lung-blown pressure of no more than 10 cm of water; hold it for an hour and compare).
2. **Fill** with fresh manure and warm water to the working level (original). Add starter slurry from a working digester or rumen contents if you can.
3. **Vent the first gas.** The first gas is mostly air and CO2 and will not burn; vent it away from flames for several days (original). Light only a test jet at the end of a short hose outdoors, at a distance from the digester (a flame at the digester is a flash risk); never test with a flame at a joint.
4. **Start feeding** once the gas burns steadily (1 to 3 weeks in warm weather, original). Feed the same quantity at the same hour every day. Do not overfeed.
5. **Log** each day: feed (kg, L), slurry temperature, drum height or gas volume, pressure, and whether the gas lights. These are the data that will allow the next batch to be sized for real.
6. **Regular tasks.** Weekly: drain the trap; check the water seal; inspect the filter. Monthly: check pipe joints with soap; lubricate and paint the drum. Seasonal: see Section 18.

## 14. Hazards
### 14.1 Methane: fire and explosion
The original gives 5 to 15 % methane in air and 6 to 12 % for biogas. Use the lower figure, 6 %, as the design limit.
- Gas to reach the limit in a closed 30 m3 room, well mixed: 1.8 m3. A full 1.0 m3 holder released into the same room gives 3.3 %, below the limit if it mixes, which it will not.
- With ventilation Q_v and a steady leak q, the mean concentration is q/Q_v. For 25 % of the limit (1.5 %) in a 30 m3 room at 0.5 air changes per hour (15 m3/h): 225 L/h; at 0.25 air changes per hour: 112 L/h.
- Pooling and layers make local concentrations far higher than these means. Biogas at 60/40 is about 0.94 as dense as air (slightly lighter); CO2-rich cooler gas and pure CO2 are heavier (1.52). It can rise to a ceiling or lie in a low corner. Keep the holder, the trap and the valve outdoors and the stove in a ventilated room.
- A leak of 1 % of burner flow (6 L/h) at 0.5 air changes per hour makes 0.04 % gas in the room: harmless on average and still a smell.
- **No flame, spark, cigarette, switch, radio or lantern near a digester, holder or pipe. Test with soap water.**

### 14.2 Hydrogen sulphide
Occupational health information for H2S (OSHA hazards page, read 2026-12-03): odour threshold 0.01 to 1.5 ppm; 20 ppm possible fatigue, headache, dizziness; 100 ppm loss of smell after 2 to 15 minutes, with drowsiness after 15 to 30; 100 to 150 ppm olfactory paralysis; 500 to 700 ppm staggering and collapse within 5 minutes and death in 30 to 60; 700 to 1000 ppm rapid unconsciousness and death within minutes. The NIOSH value immediately dangerous to life or health is 100 ppm. The NCBI AEGL document gives the same loss-of-smell pattern (olfactory fatigue at about 100 ppm and paralysis at 150 ppm). Not smelling it is therefore not proof of safety, as the original says.

**Where it matters.** Raw H2S is assumed to be 200 to 5000 ppm in the biogas (a range of the right order for manure gas; not measured, not read from a primary source). In a room where the gas has leaked, the H2S is the raw concentration times the gas fraction:

| Raw H2S, ppm | In a room at 1 % gas in air | At 6 % gas (the explosive limit) | SO2 in a 30 m3 room at 0.5 air changes/hour with 0.6 m3/h of unscrubbed gas burning |
|---|---|---|---|
| 200 | 2 ppm | 12 ppm | 8 ppm |
| 500 | 5 | 30 | 20 |
| 1000 | 10 | 60 | 40 |
| 2000 | 20 | 120 | 80 |
| 5000 | 50 | 300 | 200 |

At 1000 ppm raw gas, a room that has reached the explosive limit already holds 60 ppm H2S, above the 20 ppm symptom level; at 2000 ppm, above 100 ppm. In a small, closed space the **poison threshold is reached before the explosive threshold** at raw concentrations above about 1700 ppm (100 ppm / 6 %). An unfiltered stove in a closed kitchen also burns the H2S to sulphur dioxide: 40 ppm in the example with 1000 ppm raw gas. Occupational limits for SO2 are low single-digit ppm (from general knowledge; not checked this run). The conclusions are the filter in Section 14.3, a ventilated stove, and a hood or flue to the outdoors for any appliance that runs for long.

### 14.3 The H2S filter
**Reaction.** Fe2O3 + 3 H2S → Fe2S3 + 3 H2O. Theoretical capacity 0.640 g of H2S per g of Fe2O3 (3 × 34.08 / 159.69).
**Worked example** (script Section 10, assumptions: oxide share of rusty steel wool 30 %, practical capacity 30 % of theory). Capacity per kg of wool: 1000 × 0.30 × 0.640 × 0.30 = 58 g of H2S. The gas carries 1.75 m3/day × raw ppm × 1.44 kg/m3:

| Raw H2S | H2S per day | Life of 1 kg of rusty wool |
|---|---|---|
| 200 ppm | 0.43 g | 133 days |
| 500 | 1.08 | 53 |
| 1000 | 2.16 | 27 |
| 2000 | 4.32 | 13 |

Use a tube long enough to put 2 or 3 kg in the gas path, change it on a calendar, not by smell, and (because a filter that has stopped working is invisible) fit a second tube in series so the first can be changed while the second backs it up. **Regenerating spent wool is dangerous**: the reaction with air is exothermic and can ignite steel wool (original). Spread thin outdoors on bare ground, with a bucket of water and sand beside. Treat spent material as hazardous waste: it holds sulphur and ferrous sulphide that can give off H2S when wetted with acid.

### 14.4 Confined spaces and digestate pits
The original's rule stands without change and is repeated here because it is the most lethal item in the chapter: **never enter a digester, a manhole, a displacement tank or a manure pit. Never lean over a hatch to rescue anyone. The first person down has no warning; the second person dies too.** What works:
1. Put a **lid, a cover and a sign** on every opening; keep them locked.
2. If someone is down: **shout for help; do not enter; do not breathe over the hatch**. Ventilate from upwind with a fan or by opening more hatches, if possible, from a distance. Pull with a rope and a harness already attached, only if the rescuer is not exposed. Call anyone with breathing apparatus.
3. A person lifted out is breathing or not; start rescue breathing and A01 first aid; move them to fresh air; call for medical help. **This chapter does not give resuscitation or medical procedure and it needs specialist review.**
4. Maintenance of a tank is done by emptying it, ventilating for days, **measuring** the air with a calibrated instrument for oxygen and H2S, using a rope and watcher and a harness. Without the instrument the answer is: do not enter.

### 14.5 Digestate and hygiene
The original's rules (hold digestate at least two months, compost for root and leaf crops, keep raw manure or digestate off crops at least 120 days before harvest if the edible part touches soil and 90 days otherwise [UNCERTAIN], gloves and hand washing) are repeated and unchanged. **They have not been checked against Alberta or Canadian food-safety guidance in this chapter**; they are the original's figures. Store: a 60-day hold of 100 kg/day needs a separate store of 6.0 m3; a year's slurry is 36.5 m3 (script Section 13). Keep the store covered, fenced and away from wells (the original's 30 m), and treat its air as a pit.

## 15. The four operating conditions
**A. Standard.** Housed cattle or pigs, a masonry or tank digester sized to Section 6, a steel holder sized to Section 9, 12 to 20 mm pipe sized to Section 11, an enlarged-jet burner, an H2S filter, a CO alarm in the kitchen, a manometer and a log. Run it seasonally unless a wood heater or heat gain is built in.

**B. Resource-constrained.** A tube digester or a salvaged tank; hose pipe; a modified propane burner; rusty steel wool; no meter but a marked pole. Size by Section 6.3 and the tube table; expect 24 to 48 days of retention in the tube and a June to September season. Test on a small scale first (a batch barrel with a separate bag); build the burner by the stepped-jet method; keep the filter and the CO alarm; keep the holder and the gas line outdoors.

**C. Emergency.** (a) *Gas is needed quickly:* a digester will not deliver in days (1 to 3 weeks to first gas in warm weather); use wood (Ch2B heaters and stoves). (b) *A leak or a smell in a building:* shut the valve at the digester if it is outdoors and safe to reach; open doors and windows; put out all flames; do not operate switches; leave the area; test with soap water from outside before returning. (c) *Fire at a burner:* shut the gas valve at the stove or at the digester; the flame trap and valve exist for this. (d) *Someone is down at a pit or hatch:* Section 14.4. (e) *Holder or tube ruptured:* the gas is vented; extinguish flames, ventilate, and do not relight until the cause is found.

**D. Last resort.** No tank, no tested materials, no way to keep the gas out of a room: **do not make biogas.** Cook with wood on the stoves of A01. A batch barrel venting its gas outdoors (and nowhere else) is the only low-risk way to learn the process, and only in warm weather.

## 16. Inspection and tests
| Test | Method | Pass |
|---|---|---|
| Water tightness of tank | Fill, mark level, 1 to 2 days (original) | No fall beyond evaporation |
| Gas tightness of dome | Blow in air to design pressure, hold (original), read the manometer | Pressure does not fall over an hour; to be set by the builder; not verified here |
| Pipe joints | Soap water at working pressure | No growing bubbles |
| Holder pressure | U-tube at the burner while the drum floats | 5 to 10 cm of water (500 to 1000 Pa) |
| Gas quality | Does it burn with a steady blue flame; is the filter life as calculated | Steady; not yellow |
| Temperature | Daily reading | Logged |
| Feed rate | Weigh | Same each day |
| H2S filter | Calendar | Replaced at the planned interval |
| Carbon monoxide | Alarm in the kitchen | Silent |

## 17. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| No gas after weeks | Cold, no starter culture, too little feed, acid (overfed), leaks | Check temperature, add starter, reduce feed, test for leaks |
| Gas but will not light | Early gas is air and CO2; or too much CO2 | Vent; wait; check for air in the line |
| Weak yellow flame | Jet too small or air too lean; or gas low | Open the jet in steps; check pressure and pipe size (Sections 11, 12) |
| Burner pulses or dies | Water in the pipe | Drain the trap; fix the slope |
| Drum jams | Rust, guide pole bent, scum | Paint, straighten, break scum |
| Pressure too low | Light drum | Add weight (Section 9.3) |
| Foam or crust | Fibre in feed; high solids; a thick scum | Chop straw; stir; keep solids near 6 % |
| Smell of rotten eggs at the stove | Filter spent or a leak | Shut the valve, ventilate, replace the filter; do not trust the nose |
| Output falls in autumn | Cooling (Section 8.3) | Accept the season |
| Frozen pipe or trap | Condensate (Section 10) | Slope, insulate, keep the trap below frost; thaw with warm water, not flame |
| Torn tube | Sun, animals, cuts | Fence, cover, patch only above the liquid line (original: no seams in the lower half) |

## 18. Maintenance
Daily: feed, temperature, log. Weekly: trap, seal level. Monthly: soap test, drum paint, pipe slope. Every filter life: replace. Every year in early autumn: drain the gas bag or lower the drum (original: let the tube go dormant), insulate, and in spring restart with starter slurry from the pile. Dispose of spent filter material outdoors. Keep records for the next builder.

## 19. Proposed correction notes (additive; originals unchanged)
- **C-A05-5 (gas holder size).** Original Vol05 Ch2 Section 8.4 materials list a 200 L steel drum as the gas holder while Section 8.2 asks for about half a day of production (0.88 m3 at 1.75 m3/day). The drum holds 0.22 m3, 3.1 hours of production. Proposed note: size the holder by Section 9.1; a 200 L drum fits a plant of about 0.4 m3/day. Reproduced by script; arithmetic only, Tier 1 type (internal consistency); not yet written into the book.
- **C-A05-6 (volume against temperature).** Original Section 8.2 gives 5 to 10 m3 for "cool" retention while Section 8.1 says the rate halves per 10 C and nearly stops below 15 C. By the original's own rule, the cool volume corresponds to 22 to 32 C and a digester at 15 C needs about 16 m3 for the same gas. Proposed note: state the temperature the table assumes. Internal consistency of the original's own rule; Tier 1 type.
- **C-A05-7 (H2S and SO2 exposure in a room).** Original Section 8.5 and 8.7 describe H2S and filtering; a room containing gas at the explosive limit holds H2S above the 20 ppm symptom level when raw gas exceeds about 330 ppm and above 100 ppm (IDLH) when it exceeds about 1700 ppm. Unscrubbed gas burning in a small room raises SO2. Proposed note: add the filter-life estimate and the ventilation rule. Depends on an unmeasured raw H2S and on OSHA and NCBI pages read as excerpts; Tier 2 (needs the primary source check); safety item, Not specialist-reviewed.
The note numbering continues from C-A05-1 to C-A05-4 already logged.

## 20. Resource use, environmental limits, risks, cross-references, sources
**Resource use.** Construction: a tank or tube, 20 to 100 m of pipe, a steel drum of 40 to 75 kg, a burner, insulation, manometer. Labour: 20 to 30 minutes a day to feed and log. Output: about 1.75 m3/day at 35 C, a seasonal fraction otherwise; digestate 100 kg/day. Winter heat: Section 8.

**Environmental limits.** Frost depth in central Alberta is 1.5 to 2.5 m (original): a tank 2 m deep is in the frost zone at the top; insulate the surface. Cold manure, snow cover and wind increase the losses beyond this chapter's model. Wet insulation fails. Digestate must not reach wells or creeks.

**Risks and specialist review needed.** Methane explosion, H2S poisoning and oxygen-free confined space (Section 14); burns and fire at the stove; CO from a yellow flame; dome collapse or lifting (Section 7.2); contamination from digestate (Section 14.5). **Needs specialist review:** burner jet sizes and flame stability; dome structure and gas tightness; H2S levels and filter capacity; confined-space entry and rescue; digestate safety intervals under Alberta guidance; every item marked assumed or [UNCERTAIN].

**Drawings.** A05-F07 floating-drum digester and gas line, section, 10 numbered parts (development/illustrations/A05/A05-F07-floating-drum-digester-section.svg). A05-F08 digester temperature against free heat gain (development/illustrations/A05/A05-F08-digester-temperature-vs-free-heat.svg, from review/calc/A05_biogas_make_figures.py, which runs the calculation).

**Cross-references.** Original Vol05 Ch2 Sections 8.1 to 8.7 (unchanged); A05 Ch2A (CO bounding, Section 9.6) and Ch2B (rocket heater to heat the digester, draft and room air); A01 Chapters 3 and 4 (wood fuel, CO); A02 (manure, livestock housing and fertiliser); Vol 2 Chapter 6 (compost); Vol 3 Chapters 1 and 2 (washing and sanitation); A04 (clay, brick, lime mortar, forming metal); Vol 6 (building and fire-safe spacing, spillway C-A06-12 for the reuse of the weir figure if a dam is involved); B02 (Alberta supplement) for local regulations.

**Sources and verification status. Verification level: Draft; calculation-checked by the author only; source-supported only where marked.**
- Original Vol05 Ch2 Section 8 (archive, read this run): all sizes, warnings and procedures are the original's. Preserved; not edited.
- Environment Canada Climate Normals 1991-2020, Red Deer A (climate ID 3025480), page scraped 2026-12-03: monthly daily-average temperatures (-11.6, -9.8, -4.6, 3.6, 9.7, 13.7, 16.2, 15.2, 10.4, 3.5, -4.7, -10.3 C; annual 2.6 C). Used as read.
- OSHA, Hydrogen Sulfide - Hazards page, and NCBI Bookshelf NBK208170 (AEGL document), search excerpts read 2026-12-03: H2S concentration-effect table, NIOSH IDLH 100 ppm, olfactory fatigue near 100 ppm and paralysis near 150 ppm. Excerpts only; full pages not read. CCOHS H2S profile (excerpt) lists collapse, "knockdown"; not otherwise used.
- IEA, An introduction to biogas and biomethane (excerpt): lower heating value of biogas 16 to 28 MJ/m3 and biomethane about 36 MJ/m3. Methane 35.8 MJ/m3 is a standard value from general knowledge.
- Antoine constants for water, specific volumes and other textbook constants are general knowledge, not looked up this run. Flammability limits, the 0.94 specific gravity and the Wobbe numbers use the original's limits and textbook densities.
- Manure total solids (12 %), volatile fraction (85 %), specific yields (0.2 to 0.4 m3/kg VS), raw H2S range, filter capacity, insulation conductivity, ground diffusivity, snow offset, free heat gains, discharge coefficient, cooking efficiencies, drum mass, steel density and film strength are assumptions. Literature search excerpts for digester performance (a PMC article on cow manure feed rate, Linke 2013, a Rumen-fluid solids study) were seen as titles and snippets only and were not used for any number.
- Calculation script review/calc/A05_biogas_calc.py run, exit 0, 26 checks passed, output saved. The first run failed two checks that were written from guesses (storage 1.4 m3 and pipe loss under 10 Pa); the model values (0.94 m3 and 65 Pa) were kept and the checks corrected, and the pipe-loss and storage conclusions in this chapter use the model values. Independent re-run: not done.
- Not verified: digester performance in Alberta; any gas yield; dome and tube strength; burner jet sizes; filter capacity; confined-space procedures; digestate safety intervals; the heat-budget model's soil and insulation values. No physical test, no specialist review, no print proof.

## 21. Remaining for A05
Ch2 ethanol and biodiesel (original Sections 9, 10; to be written with safety limits only and without distillation or synthesis step detail beyond the original); Ch1 breast, undershot and horizontal wheels, shafts and bearings, belts, saw, hammer, windmills, pumps and ram; Ch3 electricity; Ch4 engines and steam; Ch5 transport; Ch6 communications; the additive C-A05-1 spillway note; independent calculation re-run; specialist review.
