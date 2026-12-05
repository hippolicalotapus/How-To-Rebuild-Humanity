# D09 Chapter 2. Factory layout, material flow and bulk handling

Volume D09, Industrial engineering and large-scale manufacturing. Status: complete draft (manuscript chapter). Verification level: arithmetic checked by script (`calc/ch02_calc.py`, output `calc/ch02_calc.out.txt`); nothing here has been tried in a real works. Every assumed constant, load figure, friction coefficient and bulk density is the author's estimate or recollection and is marked [UNVERIFIED] where it is used, and again in section 19. The worked data sets are invented and are labelled as such. This chapter folds in section 20 of `development/D09/D09-ch1-20261204T090000Z-production-flow-and-process-control-arithmetic.md` ("Factory layout and material flow" and "bulk materials handling").

Region: where winter, frozen ground and daylight matter the text says "central Alberta". Snow load on roofs, frozen stockpiles, ice on yards and short winter days change what is practicable; each is flagged where it applies.

## 1. Purpose and when to use this chapter

Once a community has several workshops making one product, the walking, carrying and waiting between them often costs more than the work itself. A good layout makes material move in one direction, by the shortest practicable path, with the fewest touches. This chapter lets a works manager do that with pencil and paper. Use it to:

1. draw the real flow of material through a works and find the places where it doubles back or waits (section 6);
2. compare layouts by a single number, load-metres per day, and find a better one (section 7);
3. choose how to move each kind of load: carry, barrow, cart, tram truck, sled or crane (sections 8 and 9);
4. size stores, stockpiles and floor space, and keep floors and stacks within safe loads (section 10);
5. plan the receiving, storage and issue of bulk material such as grain, coal, charcoal, sand, ore and bar stock (section 11);
6. check that the layout leaves room for guards, exits, fire breaks and the people who work there (section 5 and section 12).

It is not the chapter on transport between settlements (D07), on rigging and lifting theory (D05 ch 2, D07 ch 10), on the building structure of a works (A06) or on the flow arithmetic of takt and queues (D09 ch 1). It uses those results. It does not apply to a single workshop with one worker, where the bench is the layout.

## 2. Warnings first

1. **Floors and stacks fall down.** Grain, coal, sand and metal stock are heavy. One metre of grain is about 7 kPa on a floor [UNVERIFIED] and a timber upper floor that is sound for people may carry less than that (section 10.3). A stack of bar, sacks or timber that is tall, uneven or on soft ground can topple. Stores that are heavy go on the ground floor, on a bed prepared and drained, and upper floors carry only what the builder has checked (A06 ch 1 and ch 2).
2. **Structural loads on the crane, the beam and the lifting point.** A jib, gin pole, beam or hook is rated for a safe working load, with a factor of safety, and the rating is painted on it. Never lift over a person; never let anyone stand under a raised load; never lift on an unproved beam. Rope, chain, hooks and tackle are inspected before each use and proof-tested after repair (D05 ch 2, D07 ch 10). The jib arithmetic in section 9 is a planning check, not a design.
3. **Moving machinery and vehicles.** A layout that puts a barrow path through a belt run, past a rotating shaft, between a press and a wall, or across a tram line at a blind corner will injure someone. Keep walkways clear of belts, shafting and flywheels by the distance in section 5. Guard belts and shafts, and use lockout for cleaning and clearing (D09 ch 3, D09 ch 6; until ch 6 is written apply A09 ch 1 and D05 ch 1).
4. **Fire and dust.** Grain dust, flour, sawdust, charcoal dust, coal dust, shavings and oily rags burn fast; some explode in air when finely dispersed and confined. Stores of fuel, charcoal and dusty material stand apart from furnaces, forges and engines, with fire breaks and a water supply (A06 ch 6; A05 ch 6 for charcoal). Piles of coal, charcoal, damp hay and oily waste can heat themselves; keep them small, turn them and check temperature (section 10.5). No smoking, no open flame, no hot work in dusty areas.
5. **Tram trucks, carts and barrows run away on a grade.** A loaded truck on a slope of a few per cent can be hard to stop (section 8.3). Rails need stops, buffers and brakes (D07 ch 7). Never lean a person or a hand between a moving truck and a wall.
6. **Winter.** In central Alberta ice on yards and ramps turns a barrow run into a fall; frozen coal, grain and sand set hard in the pile; snow on a roof adds to the stored load. Sand and ash the walks, shovel roofs, break piles with the proper tools, and keep thawing fires away from stock.
7. **Strain.** A barrow or a sack carried too far, too often, injures backs and shoulders long before it shows in a table of output. Set loads by the limits in section 8.1 and rotate heavy tasks. Pace never overrides safety (D09 ch 1 section 2).
8. **Do not design a layout by looking only at distance.** A shorter path through a crowded, unguarded or dark place is worse than a longer clear one.

## 3. Prerequisites and cross-references

- D09 ch 1 sections 7 to 9 (takt, stock, Little's law); the queue results are used here to size buffers.
- D09 ch 3 (power distribution) for the placement of line shafts and belts, which fixes where machines must stand; D09 ch 6 (safety management) for guarding and lockout; D09 ch 5 (maintenance) for access to machines.
- D07 ch 7 (tramways and light railways) for the design of rails and trucks; D07 ch 10 (lifting, loading, securing and packaging) for lifting and loading practice; D07 ch 2 (resistance, grade, payload and braking) for the rolling-resistance basis.
- D05 ch 2 (lifting, rigging, structural loads and pressure vessels) for slings, tackle, ropes and test loads; D05 ch 1 for shop safety.
- A06 (volume level): buildings, floor loads, roofs, drainage, fire breaks and settlement layout. A09 ch 2 (moving heavy loads and salvage handling). A04 (forging and workshop layout at the single-trade level). A05 ch 4 (shafts, belts and driven machines) and ch 6 (charcoal storage). A07 ch 6 (force, work, friction). A08 (volume level) for labour, tolls and who may use the yard and depot.

You need to be able to measure a floor and a yard with a tape or chain (A07 ch 5), keep a count tally, and do the arithmetic of A07 ch 2.

## 4. Materials and units

Paper, pencil, a large sheet of ruled or squared paper (one square equals 1 m is convenient), a tape or measuring line, a stopwatch or sand-glass (A07 ch 4), cards or counters to represent departments, a notebook for a flow count, and a floor plan of the works. Units: metre (m) for distance, kilogram (kg) and tonne (t) for mass, newton (N) for force (1 kgf is 9.81 N), kilopascal (kPa) for floor loading (1 kg per square metre is 0.00981 kPa), watt (W) for power, hour (h) and person-hour (ph) for labour. "Load" in this chapter means one movement of one unit of material, such as a barrow, a cart or a sack, and is counted per day.

## 5. Condition tiers

- **Standard**: a works of five to ten workshops with a plan, a surveyed yard, rails or a good road between buildings, a store, and a crane or beam at the main work stations. Measurement as in sections 6 and 7.
- **Resource-constrained**: a few workshops in existing buildings. The layout is fixed by what stands; the improvement is in the order of work, the path markings and moving one or two machines.
- **Emergency**: one shed and a yard. Put the heaviest, hottest and dirtiest work nearest the door and the water, keep one clear exit, keep fuel and dust out, and carry by barrow and sled.
- **Last resort**: hand carry only. Limit loads to the person (section 8.1), keep paths short, and stack stock where it is used.

## 6. Reading the flow before changing it

### 6.1 The product route and the flow diagram

For each product, list the operations in order: receive material, store, cut, forge, machine, assemble, finish, inspect, pack, dispatch. Draw each operation as a box on the plan, and join boxes with arrows in the order the product visits them. Mark each arrow with the number of loads per day it carries and the length of the path in metres. Three standard symbols help: a box for work, an arrow for movement, and a triangle for a wait or storage. Count the triangles: every wait is a pile of unfinished work, a place for stock to be lost, and a cost in lead time (D09 ch 1 section 8.1).

### 6.2 What to look for

- **Backtracking**: an arrow that goes back to a place it passed. It means two operations are in the wrong order on the floor.
- **Crossing**: two heavy flows crossing each other or a walkway. Crossings need a rule or a separation.
- **Long arrows with large loads**: the biggest products of load and distance are the first to shorten.
- **Re-handling**: material lifted, put down and lifted again. Count touches per product; each touch is a risk and a cost.
- **Dead stock**: a triangle where material waits longer than the work takes.

### 6.3 A flow count

For three ordinary days, a person stands at each connection or follows a batch and tallies loads moved and path length. Count every movement, including the rework loop and returns of empty containers. Average the days. Use the real count, not what people remember. A flow matrix (from, to, loads per day) in section 7.1 is the result.

### 6.4 The principles in one list

Straight-line flow from receipt to dispatch; heavy and bulky work nearest to the receiving door; hot and dusty work apart from precise work (the forge and furnace away from the measuring room and the library of gauges); stores close to where used, with the issue point in sight; guards, walkways and exits first, then production space; room to expand in the direction the flow runs; and nothing placed where a maintenance person cannot reach it (D09 ch 5).

## 7. Comparing layouts by load-metres

### 7.1 The measure

For every pair of departments i and j, write the loads per day f(i,j) and the distance d(i,j) in metres along the real path. The daily cost of the layout is

C = sum of f(i,j) times d(i,j)

in load-metres per day. A layout with a smaller C moves the same material a shorter way. This is a standard method for small layouts; it is simple and its use here rests on the author's recollection of common practice [UNVERIFIED as to source].

### 7.2 Worked example 1 (invented data): six departments

A works has six departments: Stores, Forge, Machine, Assembly, Finish and Dispatch. The flow count (invented) gives these daily loads between pairs:

| Pair | Loads per day |
|---|---|
| Stores - Forge | 12 |
| Stores - Machine | 10 |
| Forge - Machine | 14 |
| Machine - Assembly | 16 |
| Assembly - Finish | 12 |
| Finish - Dispatch | 12 |
| Stores - Assembly | 4 |
| Machine - Finish | 3 |

That is 83 loads per day. There are six cells in a block of two rows of three, each cell 15 m from its neighbour, and distance is measured as the sum of the east-west and north-south steps (the way a barrow must travel along streets) in steps of 15 m. The script `calc/ch02_calc.py` evaluates every one of the 720 ways to put six departments in six cells:

- The layout in the order listed (Stores, Forge, Machine along the front row; Assembly, Finish, Dispatch along the back row) costs 1920 load-metres per day.
- A poor "history" layout, where Stores and Assembly have swapped places, costs 2190.
- The best of the 720 costs 1440, which is 25 percent below the order listed. Its arrangement puts Stores at the corner, Forge below it, Machine beside the Forge, Assembly above the Machine, Finish beyond the Assembly and Dispatch below the Finish. The worst costs 2670.
- By mirror symmetry there are only 180 genuinely different layouts, so a small committee can examine them by cards on a table without a computer.

Read the result carefully. At a walking speed of 1.0 m/s (an assumed loaded speed, [UNVERIFIED]) the listed layout takes 1920/3600 = 0.53 person-hours of walking per day and the best 0.40: a saving of 0.13 person-hour. That is small. The point is the lesson, not the saving: where loads are light and distances short, the time lost is in loading, unloading and waiting (section 8.2), not in walking. Distance matters more when loads are heavy, paths are long, or the path is hard (grade, mud, ice), and above all when it causes double handling. Do not rebuild a works for a 0.13 person-hour gain. Do rebuild one where a flow count shows many loads on a long, hard path.

### 7.3 A hand method that needs no computer

1. Write the departments on cards and the flow matrix on a sheet.
2. Place the pair with the largest flow adjacent.
3. Add the next department that has the largest flow to the ones placed, adjacent to its partner.
4. Work down the matrix until all are placed.
5. Compute C for the result, then try swapping each pair of cards and keep a swap if C falls. Stop when no swap helps.

For more than about eight departments the number of arrangements grows beyond hand checking; the swap method gives a good layout, not a proved best one.

### 7.4 What the measure leaves out

C ignores noise, dust, heat, the need for daylight at the bench, fire spacing, who must be near whom to talk, the path of the boss, and the cost of moving machines and shafts. Heavy machines on a line shaft cannot be moved cheaply (D09 ch 3): for those the layout follows the shaft and the flow is bent to suit it, or the shaft is changed. Treat the lowest C as one input to the decision, and weigh it against the rules in sections 5 and 12.

### 7.5 Process layout and product layout

Where many different products use the same machines in different orders, group like machines (all lathes together): this is a process layout and the flow diagram is tangled but flexible. Where one product is made in large numbers in the same order, put the machines in the order of work along a line (D09 ch 1 section 7): this is a product layout and the flow diagram is a straight arrow. A works usually has both: a line for the commonest product and a general shop for the rest. Do not force a line on low volume (the machines stand idle), and do not leave a high-volume product in a tangled general shop.

## 8. Moving material: choosing the means

### 8.1 What a person can carry and push

The planning figures below are assumed and [UNVERIFIED]; treat them as limits to be tested and adjusted for the workers present, not as targets.

| Task | Planning limit | Note |
|---|---|---|
| Carry by hand, sack or box | 25 kg for most adults | More for short distances, less for repeated work, none for the smallest or the injured |
| Wheelbarrow payload | 80 kg | Barrow weight is extra; 40 percent of the weight rests on the wheel (assumed) |
| Sustained push or pull on a cart or truck | 150 N | About 15 kgf; breakaway 250 N briefly |
| Sustained power of an adult | 75 to 100 W | The collection's planning figure (A05 ch 1 section 4.1) |
| Hoisting line pull, sustained | 150 N | More only for short lifts with a second person |

### 8.2 The handling cycle

The cycle time of a movement is the loaded walk plus the empty return plus the time to load and unload:

cycle = d / v(loaded) + d / v(empty) + t(load and unload)

Trips per hour = 3600 / cycle times 0.75 (the 0.75 allows for rest and delay, [UNVERIFIED]). Throughput = trips per hour times payload. Person-hours per tonne is the reverse of that.

Worked example 2 (invented data and assumed speeds and times) from the script: speeds 0.9 to 1.0 m/s loaded and 1.2 to 1.4 m/s empty; loading time 20 s for a sack, 60 s for a barrow, 150 s for a hand cart and 180 s for a tram truck.

| Means | Payload | At 30 m | At 100 m | At 300 m |
|---|---|---|---|---|
| Carry a sack | 25 kg | 1.11 ph/t | 3.00 ph/t | 8.41 ph/t |
| Wheelbarrow | 80 kg | 0.52 ph/t | 1.07 ph/t | 2.66 ph/t |
| Hand cart | 250 kg | 0.31 ph/t | 0.51 ph/t | 1.09 ph/t |
| Tram truck | 400 kg | 0.22 ph/t | 0.34 ph/t | 0.68 ph/t |

(ph/t is person-hours per tonne, one-way distance.) Three things follow. Carrying a sack by hand is costly beyond a few metres. The barrow is the best means at short distances for small flows. And the cart and tram truck pay as the distance and the flow rise. Where loading takes much of the cycle, a bigger load per trip is the cheapest improvement: shorten the distance only after you have shortened the loading.

### 8.3 Push forces and grades

The force to keep a wheeled load rolling on the level is F = c times m times g, where c is the rolling coefficient, m the total mass on the wheels, and g 9.81 m/s². Each 1 percent of grade adds 1 percent of the weight (0.01 m g). Assumed coefficients [UNVERIFIED] (compare D07 ch 2): barrow on dirt 0.10; barrow on plank 0.04; hand cart on packed earth 0.05; iron-tyred truck on wooden rail 0.015; truck on iron-strap rail 0.010.

From the script, a loaded tram truck of 550 kg total on wooden rail needs 81 N on the level and 108 N on a 0.5 percent grade, 135 N on 1 percent (inside a 150 N sustained limit) but 189 N on 2 percent and 297 N on 4 percent, which needs two people or an animal, and on the downward slope needs a brake. A hand cart (330 kg total) on packed earth needs 162 N on the level, already beyond the one-person limit. Set the grade of a tram line at under 1 percent where one person must push the load, and put stops, buffers and a brake on every line that has any fall.

### 8.4 Barrow and cart rules

- The load goes over or just ahead of the wheel so that the person carries little of it.
- Plank runs (two parallel planks, 250 to 300 mm wide) cut the push by more than half against soft dirt in the example (0.04 against 0.10).
- Keep runs level or ramped at no more than 1 in 10 for a barrow [UNVERIFIED].
- Never leave a loaded barrow on a slope; chock it.
- In winter, sand the plank runs; frozen mud is hard but slippery, and snow on planks hides gaps.

### 8.5 Tram trucks: when they pay

A tram truck on rails moves the largest payloads per person (section 8.2). The rails cost labour to lay and to keep. Worked example 3 (invented): assume 2.0 person-hours per metre to lay and level a wooden or strap-iron rail [UNVERIFIED, a guess]. A 100 m line costs 200 person-hours and saves 1.07 minus 0.34, that is 0.73 person-hours per tonne against the barrow, so it pays back after 272 tonnes. A 300 m line costs 600 person-hours and saves 1.98 person-hours per tonne, which pays back after 303 tonnes. Compare the payback tonnage with the real throughput: if the works moves 20 tonnes a week on that route, 272 tonnes is 14 weeks; at 2 tonnes a week it is more than two and a half years and the rail is not justified. The design of rails, turnouts and trucks is D07 ch 7. Curves have radius of about ten wheelbases or more [UNVERIFIED], so a 0.9 m wheelbase truck wants 9 m or more; a turntable at junctions avoids wide curves.

### 8.6 Sleds, animals and engines

For heavy loads over snow and ice a sled on packed snow can be much easier to pull than a wheeled cart on the same ground (D07 ch 5); animal and engine haulage inside a works is reserved for bulk and long runs (D07 ch 4 and ch 9). Never bring an animal or an engine into a crowded building. Fumes of an engine in a closed store are a carbon monoxide hazard (A05 ch 5).

## 9. Lifting: beams, jibs and tackle

### 9.1 Why the crane is placed on the flow diagram

Lifting the heavy item once, at the work station that needs it, can remove the longest and most dangerous handling. Place a gantry, a jib or a beam with a hoist where the heaviest parts are lifted most often: at the forge for the big work-piece, at the foundry for the ladle and mould, at the machine shop for the heavy casting, and at the loading dock. Mark the swing circle on the floor and keep it clear.

### 9.2 Tackle arithmetic (invented example)

A load of 500 kg weighs 500 times 9.81 = 4905 N. A tackle of n parts of rope at the moving block cuts the pull on the hauling line to roughly W / (n times efficiency). Assumed efficiencies [UNVERIFIED]: 1 part 0.95, 2 parts 0.90, 3 parts 0.87, 4 parts 0.85, 6 parts 0.80. From the script:

| Parts | Line pull | In kgf | Rope to haul for a 3 m lift |
|---|---|---|---|
| 1 | 5163 N | 526 | 3 m |
| 2 | 2725 N | 278 | 6 m |
| 3 | 1879 N | 192 | 9 m |
| 4 | 1443 N | 147 | 12 m |
| 6 | 1022 N | 104 | 18 m |

Note that the "In kgf" column is the pull in kilograms-force; the person's sustained limit of 150 N is only about 15 kgf. Even the 6-part tackle pulls 1022 N (104 kgf), roughly seven times what one person can hold, so no hand tackle in the table is a one-person lift of 500 kg. Such a lift needs a drum, windlass or winch with a handle of long radius (the lever of A07 ch 6) and a holding pawl or brake, or a crew on the line, and the extra rope length of a many-part tackle (18 m of travel for 3 m of lift) must be paid out without tangling. Lifting 500 kg through 3 m is 14 715 J of work, which is 196 seconds of a person's full 75 W output, so in practice the lift takes several times longer once friction and rests are counted. Do not take these numbers as proof that a lift is safe for a crew. Test every lift with a trial load (D05 ch 2).

### 9.3 A jib crane: the forces

A horizontal jib with a tie-rod from the tip back to the post at an angle a above the horizontal, with the load W at the tip, has tie tension T = W / sin a and jib compression C = W / tan a. From the script for a 500 kg load: a tie at 30 degrees carries 9810 N and the jib 8496 N; a tie at 45 degrees carries 6937 N and the jib 4905 N. A shallow tie angle multiplies the force, so a jib is made with a steep tie. The post and its footing resist an overturning moment W times the radius; at a 3 m radius this is 14.7 kN m. These checks are only a part of the design, which also includes the bending of the jib, the connections and the footing (D05 ch 2, A06 ch 2).

### 9.4 Factors of safety and tests

A rule used for hoisting rope, chain and tackle is a factor of safety of 5 on the breaking load [UNVERIFIED as a universal rule; it is a commonly stated figure]. For the 500 kg example, the block and hook need a rating of 5 times 4905 = 24 525 N, and the rope for a 4-part tackle a breaking load of about 7200 N on the line [UNVERIFIED]. Rope, chain and hooks that are old, kinked, rusted, frozen and cracked, or whose history is unknown, are not used. Proof-test the lifting beam and tackle to 1.25 times the rated load [UNVERIFIED] before first use, and after any repair, with nobody near (D05 ch 2).

## 10. Stores, stockpiles and floor loads

### 10.1 The store as part of the flow

A store is a triangle on the flow diagram. Place it where material enters and where it is used; keep fast-moving items near the door and heavy items on the ground floor; label bins and shelves; keep an issue point where a person can see all that goes out; and keep a record of what comes in and goes out (D09 ch 8 for stock levels; A07 ch 12 for records). Keep a clear aisle for the barrow or truck: from the script, 0.7 m barrow width plus 0.3 m clear each side gives 1.3 m one way and about 2.0 m for two-way traffic, and a 0.9 m wide truck needs about 1.9 m with 0.5 m each side [UNVERIFIED planning widths].

### 10.2 Bulk densities and floor load

Floor load in kilopascals for a depth h of material of density rho is rho times g times h divided by 1000. Assumed bulk densities [UNVERIFIED] and the load from the script:

| Material | Density (kg/m³) | 1 m deep (kPa) | 2 m deep (kPa) |
|---|---|---|---|
| Wheat or other grain | 750 | 7.36 | 14.71 |
| Coal | 850 | 8.34 | 16.68 |
| Charcoal | 220 | 2.16 | 4.32 |
| Sand | 1600 | 15.70 | 31.39 |
| Iron bar, stacked | 3500 | 34.34 | 68.67 |
| Split firewood, stacked | 400 | 3.92 | 7.85 |

### 10.3 What the floor can carry

Assumed allowances for a sound timber upper floor, planning only [UNVERIFIED]: about 2.5 kPa for a dwelling and about 5 kPa for a works floor built for it. The floor above must be checked by a person who understands timber (A06 ch 1; D05 ch 2 for the beam method). By these figures 1 m of grain (7.4 kPa) is above a 5 kPa works floor; the greatest depth of grain that such a floor takes is 0.68 m, and then only if the floor really is rated at 5 kPa. Iron bar at 1 m stacked is 34 kPa; bar stock goes on the ground, on timbers laid across the ground, and the stack is kept low. Charcoal at 1 m is 2.2 kPa and fits on a dwelling-grade floor, but it is a fire and self-heating problem (section 10.5).

### 10.4 Heaps and piles

A loose heap rests at its angle of repose; take 35 degrees for coal and grain-like material [UNVERIFIED, varies with moisture and grain size]. A cone of height h has radius h / tan 35 and volume pi r² h / 3. From the script, a conical pile 3.0 m high has a base radius 4.3 m, a volume of 57.7 m³ and holds about 49 tonnes of coal; at 2.0 m it has a 2.9 m radius, 17.1 m³ and 14.5 tonnes. The base area is large: a heap's footprint is the number to plan with, because the toe of a heap is a walking hazard and a pile too close to a wall pushes on it. Never let the toe of a pile press on a building wall that was not built for it. A person who climbs a heap of grain or sand can sink and be buried; never enter a bin or silo without a second person outside, a rope and a rule that the outflow is shut and locked (A01 for rescue principles; the danger is grain engulfment).

### 10.5 Stacking, drying and self-heating

Firewood and timber are stacked on bearers off the ground, with air gaps, under a roof or cover, at a height at which the stack is stable (about 2 m is used in the script for a 100 m² firewood store of 120 m³ at 60 percent fill, [UNVERIFIED]). Coal, charcoal and damp organic material heat themselves in the heap; limit pile height (the author recalls 2 to 3 m for coal, [UNVERIFIED]), keep each pile to one type and one age, check the temperature by pushing a metal rod in and feeling it after a few minutes, and if it is too hot to hold, dig out and spread the pile, with water on hand and the fire watch warned. Freshly burned charcoal is stored apart and cool before stacking (A05 ch 6). Grain goes in dry and cool; wet grain heats, moulds and ferments.

### 10.6 Store sizing in one line

Store area = (daily use times days of stock) / (stack depth times fill factor). For the firewood example: 120 m³ (30 days) divided by 2.0 m height and 0.6 fill gives 100 m². Days of stock are set by the reorder rule in D09 ch 8 and the buffer in D09 ch 1 section 8.3.

## 11. Receiving, handling and issuing bulk material

### 11.1 Procedure

1. **Receive** at a marked area with a weighing or counting point (D10 for weighing): count or weigh every load in, reject damaged or doubtful loads, and record the date, supplier, quantity and quality (section 12.2).
2. **Check** the material against the order, and keep a sample of bulk material for later checks. Use the lot number and batch record of D09 ch 10.
3. **Put away** in the planned place, oldest at the front (first in, first out), with the label facing out.
4. **Issue** against a written request to the person who needs it; record what left and where it went.
5. **Reconcile** by count every month, and after any loss; unexplained loss is a warning of theft, spoilage or counting error.
6. **Return** or scrap what is spoiled, and record it.

### 11.2 Hand, barrow and cart handling of bulk

Shovel and fork loads are small; the work of loading a barrow from a heap is a large part of the cycle (section 8.2). Raise the heap's working face to the height of the barrow (a loading bank or platform) so that no one lifts above the waist, put the barrow where it can be loaded without turning, and dump over a chute or a tilt tray, not by hand. For grain and sand, a sloped chute and a gate do the lifting by gravity: place the store above the user and let material fall, since lowering costs nothing and raising costs a person's power.

### 11.3 Gravity and flow

Wherever the site permits, receive at the highest point, and let material move down by chute, hopper and gate through the works. A hopper's side slope must be steeper than the material's angle of repose by an ample margin, or it will bridge and stick, and bridging is cleared from outside the hopper, never by a person inside it [UNVERIFIED rule of thumb: 60 degrees or steeper for damp or fine material]. Wet or frozen bulk bridges worst.

### 11.4 Dust

Keep grain, flour, sawdust and charcoal handling in a separate, ventilated room with smooth surfaces on which dust does not lie, no belts and open drives inside the dust cloud, and no flame, hot surface or spark source. Sweep wet, not dry. A dust explosion needs a cloud of fine dust in a closed space and a spark; the way to prevent it is to keep clouds from forming and sparks out [UNVERIFIED as a statement of the mechanism, from the author's recollection].

### 11.5 The yard in winter (central Alberta)

Plan the yard for the cold half of the year: snow cleared to the stores and fire points, sanded approaches, covered stacks, thaw-proof gates and chutes, and some stocks (firewood, coal, grain) built up before freeze-up, when the roads are firm. Short winter days cut the working light at the store; place lamps (A05) and keep walkways marked.

## 12. Layout checklist: space for people and safety

### 12.1 Clearances (planning figures, [UNVERIFIED])

| Item | Minimum |
|---|---|
| Walkway beside a moving belt, shaft or flywheel | 1.0 m clear and a rail or guard |
| Main aisle, one-way barrow | 1.3 m |
| Main aisle, two-way | 2.0 m |
| Space round a machine for the operator and the work | 1.0 m on each working side |
| Two exits from every workshop | 1, and a second wherever fire or fumes are possible |
| Furnace or forge to stored fuel or dust | clear gap, with a fire break (A06 ch 6) |
| Standing room at a crane swing | clear to the full swing radius plus 1 m |

### 12.2 Records of material

Receiving and issue records are kept as in D09 ch 10 (lot numbers) and A07 ch 12 (records). A plain table of date, item, quantity in, quantity out, balance and signature is enough.

### 12.3 Layout review

Before moving a machine or building a store, walk the new layout with the people who work there: where would you stand to do this job; where does the barrow go; where does the smoke, dust or noise go; where do you run if something fails? Mark the floor with chalk and rehearse the move with empty barrows first.

## 13. Procedure: improving a works layout

1. Make the plan of the works and yard to scale (A07 ch 5). Mark buildings, doors, shafts, belts and rails.
2. List the products and operations; draw the route of each (section 6.1).
3. Count the flows for three days (section 6.3) and write the flow matrix.
4. Mark the arrows on the plan; find backtracking, crossing, re-handling and long heavy paths (section 6.2).
5. Compute C for the present layout (section 7.1).
6. Make two or three alternatives that obey the rules in sections 5, 7.4 and 12, and compute C for each.
7. Choose by C, safety and cost to move; do the cheapest improvements first (shorten loading time, add a platform, mark walkways).
8. Check heavy loads against floors (section 10.3), cranes and beams (section 9), fire separation and exits.
9. Make the change in small steps, outside the busiest season, and measure the flow again afterwards.
10. File the plan and the counts; review every year or when a major change in products happens.

## 14. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Heaps of work in front of one machine | Bottleneck or a mismatch of batches | D09 ch 1 section 9; check batch sizes |
| Barrows jam at a door | One door for both flows | Make a second door; rule for one-way traffic |
| Loads dropped on the run | Poor path, ice, holes, overload | Mend or plank the path; sand; cut the load |
| Floor creaks, sags or cracks | Over-loaded floor | Unload at once; have the floor checked (A06) |
| Stack leans | Soft ground, bad stacking | Unstack from the top; re-lay bearers |
| Heap warm to the hand | Self-heating | Spread and cool; reduce height; watch |
| Dust in the air | Handling or sweeping dry | Ventilate; wet sweep; no flame |
| Tram truck runs away | Grade, no brake or stop | Stop use; add stops, brake, sprag; reduce grade (D07 ch 7) |
| Rope or chain wear | Age, load, frost | Retire; replace and proof-test |
| Store count does not match | Issue without record, theft, spoilage | Count; tighten the issue rule; find the cause |
| Walkway blocked | Stock stored in aisle | Mark aisle with paint, enforce |

## 15. Inspection, maintenance and records

Inspect daily: aisles clear, exits free, rope and chain condition on the hoist, tram rails free of stones and ice, brakes and stops working, barrows sound, floors not deflecting, piles not warm. Inspect weekly: tackle, hooks, sheaves and beam fixings; floor loads against the plan; fire buckets and water. Inspect yearly: the floor, the crane post and footing, rails and sleepers, and the layout against the flow count. Log each hoist's proof test, repairs and the date of its next test (D09 ch 5).

## 16. Resource use and environmental limits

Layout is done with paper and time. Rails need timber or strap iron and spikes; barrows need timber and a wheel; cranes need timber, rope and metal fittings (A04 and A09 ch 2 for making them). Bulk stores take land and roof; a store for grain, coal or charcoal needs the fire and drainage rules of A06. Drains keep spilled material out of streams; dust and runoff from coal, ore and ash heaps are kept from water that people drink (A01, A06).

## 17. Quick-reference table

| Question | Rule or number | Section |
|---|---|---|
| Layout cost | C = sum of loads per day times metres | 7.1 |
| Handling cycle | d/v(loaded) + d/v(empty) + load time | 8.2 |
| Trips per hour | 3600 / cycle times 0.75 | 8.2 |
| Push on level | F = c m g (barrow 0.04 to 0.10, rail 0.010 to 0.015) | 8.3 |
| Grade effect | add 1 percent of weight per 1 percent grade | 8.3 |
| Hand tackle pull | W / (parts times efficiency) | 9.2 |
| Jib tie and strut | T = W / sin a; C = W / tan a | 9.3 |
| Factor on hoisting rope | 5 | 9.4 |
| Floor load | density times g times depth / 1000 kPa | 10.2 |
| Grain depth on a 5 kPa floor | 0.68 m | 10.3 |
| Heap radius | h / tan 35 degrees | 10.4 |
| Aisles | 1.3 m one-way barrow; 2.0 m two-way | 10.1, 12.1 |
| Tram grade for one person | under 1 percent | 8.3 |
| Payback of a tram line | laying hours / (barrow ph/t minus tram ph/t) | 8.5 |

## 18. Figure list (for the illustrator)

- D09-F12: a flow diagram of the invented six-department works, with arrows weighted by loads per day and the triangles for waits.
- D09-F13: the 2 by 3 grid of cells with the listed layout and the best layout, load-metre cost under each.
- D09-F14: a bar chart of person-hours per tonne against one-way distance for carry, barrow, hand cart and tram truck (the table in section 8.2).
- D09-F15: a jib crane with its tie, the angle a, and the tie and strut forces; a swing circle on the floor plan.
- D09-F16: a cross-section of a store: bearers, stacks, aisles, floor load labels, and a hopper with its slope.
- D09-F17: a conical heap with its angle of repose, radius and toe, and a "stay out of the toe" mark.

## 19. Verification notes and sources

- Re-run this session: all numbers in sections 7 to 10 by `calc/ch02_calc.py` (output `calc/ch02_calc.out.txt`). The six-department example, the cycle table, the push forces, the tackle table, the jib forces, the floor loads and the heap volumes are as the script prints them.
- Assumptions in the script (A1 to A13), all [UNVERIFIED]: loaded and empty speeds; load and unload times; the 0.75 rest factor; rolling coefficients; the 150 N and 250 N person limits; the 2.0 person-hours per metre for rails; tackle efficiencies; the bulk densities; the 2.5 and 5 kPa floor allowances; the 35 degree repose; the aisle widths; the 10-wheelbase curve rule.
- Sources used: the structure of the load-distance layout method and of the cycle-time method are from the author's recollection of common industrial-engineering practice and not from a text read this run [UNVERIFIED]. The proposal to write this chapter is `development/D09/...` section 20 only; it gave titles, not content. D07 ch 2, 7 and 10, D05 ch 1 and 2, A06, A09 ch 2 and A05 ch 4 and 6 are cited for what their plans say they will hold; they may not yet be written and were not read for numbers. No web lookup was made for this chapter.
- Not done: any trial in a real works, any measurement of real walking or loading speeds, any floor or crane test, specialist review by a structural engineer, a safety officer and an industrial engineer, print proof.

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
