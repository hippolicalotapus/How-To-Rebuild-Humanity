# D07 Chapter 3: Wheels, axles, bearings, brakes and vehicle design

Volume D07 Transportation and Logistics Engineering. Chapter status: complete draft, written 2026-12-05 by task W16. Not specialist-reviewed and not field-tested. Every strength, friction and wear figure here is an assumed planning value marked `[UNVERIFIED]` unless stated. Arithmetic was run in `manuscript/D07/calc/ch03_calc.py` (output `ch03_calc.out.txt`).

## Purpose and when to use this chapter

This chapter turns the loads of chapter 2 into a vehicle that will carry them without breaking. It covers the wheelbarrow, the hand cart, the two-wheel cart, the four-wheel wagon, the cycle trailer and the salvaged-axle trailer: how big the wheels must be for the ground, how an axle and a bed behave as beams, how hubs and plain bearings are sized and lubricated, how a vehicle steers and tracks, how it is coupled to the team or to another vehicle, how brakes are sized and tested, and how a finished vehicle is proof-tested. Building steps for the common vehicles are in A05 ch 11; wheelwright's timber and tyre-setting craft is in A04; D07 gives the design numbers and the checks that decide whether a vehicle is rated for a load.

Use it when you must rate a vehicle (what load is it safe for), design a new one, or choose among salvaged parts. The brake section is safety-critical: read it before you take any wheeled load down a hill.

## 1. Warnings first

1. **A brake that has not been tested loaded at the top of the hill is not a brake.** Test every brake on the real slope with the real load, with the animals unhitched and the wheels chocked in front (section 10).
2. **A wagon with no brake does not go down a hill.** On a grade above the self-running grade (chapter 2) the load pushes the animals; the animals die first and the driver next.
3. **Never ride on the pole, the shafts or a drawbar,** and never between the animal and the vehicle (chapter 1).
4. **Never work under a vehicle held by a jack alone.** Support it on sound blocking (cribbing) and chock the wheels left on the ground. A jack lifts; it does not hold.
5. **Hot tyre setting is a burn and fire hazard.** Quenching throws steam and spatter: stand upwind, wear leather gloves, keep children and animals away, and have buckets ready before lighting the fire. A tyre that is too tight crushes the wheel; too loose falls off at speed.
6. **Salvaged vehicles carry hidden hazards.** Fuel tanks hold explosive vapour even when "empty": never cut, grind or weld near an unremoved tank or fuel line; remove the tank and leave it open outdoors for days. Airbag modules and seat-belt pretensioners contain small pyrotechnic charges: remove them whole, never cut, drill, burn or crush. Batteries: acid burns; carry upright; never short the terminals. Truck spring-brake canisters can release violently: leave them alone. (From A05 ch 11; this is a safety rule for salvage, not a recipe.)
7. **A trailer that sways can overturn a team.** Keep the load low and forward, the hitch free to pivot, and the speed down.
8. **Do not exceed the rated load.** An axle that breaks under a load breaks suddenly and at the worst place. The rating of this chapter is the limit.
9. **Overheated hubs start fires** in dry grease and dry wood. Never leave a hot hub in a closed shed (section 9).

## 2. Prerequisites and cross-references

- Chapter 1 (safety card, chocks, hitching order); chapter 2 (resistance, grade, payload, braking; sections 6.5 and 6.6 especially).
- Chapter 4 for harness and the pull on the vehicle; chapter 5 for sled hitches (the same hold-back and brake design); chapter 6 for wheel loads on bridges; chapter 7 for rail wheelsets.
- A04 for wheelwright timber, forge work, cordage and leather; A07 ch 7 for beam formulas; A05 ch 11 for the build steps of hand carts, the salvaged-axle wagon and the Red River cart; A05 ch 4 for shafts and bearings; D01 for iron; D05 for fits and bearing materials; A09 ch 6 for forged and machined parts.

## 3. Materials and tools, with substitutions

| Item | Use | Substitute / how to make |
|---|---|---|
| Seasoned hardwood (oak, elm, ash, birch; hard maple) | Hubs, spokes, felloes, axle beds | Local hardwoods in section 6; never Manitoba maple (box elder), aspen or spruce for hubs and spokes (A05 ch 11) |
| Iron strap and bar (8 to 10 mm thick) | Tyres, axle spindles, shoes, tie-rods | Salvaged bar and plate; leaf springs forge to shoes; D01 |
| Tallow, lard, tar | Grease (section 8) | Animal fat; spruce or pine tar (A04 ch 6) |
| Hardwood and iron for bushings | Plain bearings | Hardwood bushings (A05 ch 11); salvaged ball or roller hubs where whole |
| Rawhide | Wet-shrunk bands; temporary tyres | Wet rope bindings |
| Plumb bob, 2 m straightedge, string compass | Wheel alignment and dish | A stretched cord and a plumb stone |
| Chocks, hardwood wedges | Safety | Chapter 1 section 4.1 |
| Draft meter | Pull measurement | A02 |
| Steelyard and test masses | Proof load | A02, A05 |
| Forms D07-3A, D07-3B (section 17) | Rating and proof records | Any ruled sheet |

## 4. Wheel size, tyre width and the ground

### 4.1 Why diameter matters: climbing a step

A wheel of radius R lifted over a step of height h by a horizontal pull at the axle needs F/W = sqrt(2 R h − h²) / (R − h), where W is the load on that wheel (statics; script A). Small wheels need far more pull to climb the same obstacle:

| Wheel diameter | Step 5 cm | Step 10 cm | Step 15 cm |
|---|---|---|---|
| 0.35 m (wheelbarrow) | 0.98 W | 2.11 W | 6.93 W |
| 0.60 m (hand cart) | 0.66 W | 1.12 W | 1.73 W |
| 1.0 m | 0.48 W | 0.75 W | 1.02 W |
| 1.2 m (wagon rear) | 0.44 W | 0.66 W | 0.88 W |
| 1.4 m (Red River cart) | 0.40 W | 0.60 W | 0.79 W |

Larger wheels also sink less in soft ground and roll over ruts. The cost is weight, cost and a higher centre of gravity.

### 4.2 Recommended sizes (starting values from A05 ch 11, `[VERIFY]`)

- Wheelbarrow: wheel 35 to 40 cm; load 60 to 100 kg over the wheel, not behind it.
- Hand cart: wheels at least 55 cm diameter for rough ground; small wheels dig in.
- Light farm wagon: front wheel about 1.0 to 1.1 m, rear about 1.2 to 1.3 m.
- Red River cart: 1.4 to 1.5 m, 12 spokes, no iron.
- Salvaged wheels (bicycle 26 inch, pram, garden cart, trailer, truck): salvage first; wide soft tyres at lower pressure float better on soft ground; keep them out of the sun.

### 4.3 Tyre width and ground pressure

A narrow tyre cuts into soft ground and its resistance grows with the depth of the rut. A wide tyre spreads the load. A06 and A05 recommend about 4 to 5 cm of iron tyre width, 8 to 10 mm thick, for farm wagons `[VERIFY]` and wide wheels for mud and tussocks. For soft ground or break-up roads choose wide tyres or lay planks (chapter 2 section 12). The ground pressure of a 5 kN wheel on a tyre 5 cm wide with a contact length of 8 cm would be 1.25 MPa (a figure for a firm road); soft soils bear far less, so the tyre sinks until the contact area grows. No bearing capacity values for soils are given here (A06 ch 2).

### 4.4 Track, tracking and ruts

Track width 1.4 to 1.5 m between wheel centres (the historic 1.435 m) suits existing ruts `[VERIFY]`; check the local road before building. A vehicle that runs in the ruts has lower Crr and better tracking; a vehicle of a different width rides the rut edges and tips. On new routes, set the track by the heaviest common vehicle, then keep to it.

## 5. The wooden wheel: proportions and construction

A wheel has a **hub (nave)**, **spokes**, **felloes (rim segments)** and usually an **iron tyre**. Plan on 3 to 6 weeks for a first wheel and several failures (A05 ch 11). Salvage ready-made wheels first (old wagons, garden carts, trailers, implements, truck and trailer wheels).

### 5.1 Dimensions for a light farm wagon (starting values, A05 ch 11, `[VERIFY]`)

- **Hub:** 25 to 30 cm long, 20 to 25 cm diameter at the widest; seasoned elm, oak or hard maple. Regional woods (central Alberta): bur oak, American elm (river valleys), green ash, paper birch. **Manitoba maple (box elder) is weak: never use it for hubs or spokes.** Aspen and spruce are too soft. Hickory does not grow in Alberta.
- **Spokes:** 12 in rear wheels, 10 in front; ash, oak or birch, straight-grained, seasoned one to two years if possible; tenon into the hub and a smaller tenon into the felloe.
- **Felloes:** 6 segments for 12 spokes, 4 to 5 cm thick, curved grain.
- **Dish:** 1 to 2 cm concavity gives strength against side loads.
- **Axle spindle** 4 to 5 cm for a light wagon (hardwood beam or salvaged steel).

### 5.2 Steps (summary; the craft is A04's)

1. Season all parts; green wood shrinks and the wheel loosens within weeks.
2. Cut hub mortises evenly; drive spoke tenons with a mallet and hide glue (A04).
3. Fit felloes on the spoke tenons; check the circle with a string compass.
4. Set the iron tyre (section 5.3).
5. Mark wheel and tyre so they re-seat in the same place; tyre bolts through the felloes (flat head on the tyre side) help hold it.
6. Check dish, run-out (wobble) on the axle, and hub-to-rim true to a few millimetres.

Maintenance: keep wooden wheels from drying out in summer (shade, occasional soaking); inspect for loose spokes, split hubs and worn tyres; grease the axle (section 8).

### 5.3 Setting an iron tyre

The tyre iron is about 4 to 5 cm wide and 8 to 10 mm thick `[VERIFY]`. Steel expands about 12 millionths per kelvin: from 20 °C to dull red at about 550 °C the expansion is 0.64 % (script E). The wheelwright's rule from A05 ch 11 is to make the tyre loop shorter than the wheel circumference by roughly 1 to 1.5 times the tyre thickness, that is about 10 to 15 mm for 10 mm iron on a 3.8 m circumference (0.3 to 0.4 %), and to start at 0.3 to 0.5 % `[VERIFY: test on scrap]`. For wheel diameters of 1.0, 1.2 and 1.4 m the circumference is 3.14, 3.77 and 4.40 m, and a 0.3 % shortening is 9.4, 11.3 and 13.2 mm (0.5 %: 15.7, 18.8 and 22.0 mm). A tyre made 0.4 % short has a hot slack of 7 to 10 mm (script E), enough to drop over the wheel. As the tyre cools it shrinks and compresses the wood; if the full strain were elastic the stress would be 600 MPa (0.3 % times a steel modulus of about 200 GPa), above the yield of wrought iron, so the real compression is taken up by the wood and the iron's yield. This is why the rule is empirical and **must be tested on scrap before any good wheel is used.**

Steps:

1. Measure the wheel's circumference with a marked measuring wheel (a small wheel rolled along the rim, counting turns).
2. Forge-weld or rivet a loop shorter than the circumference by the chosen amount.
3. Heat evenly to dull red (not white) in a ring fire of dry wood or charcoal; wet the felloes so they do not burn.
4. Lift with tongs, drop over the wheel lying flat, hammer down all the way round, and **quench continuously** as it contracts.
5. Without iron: wet rawhide bands shrink as they dry; renew when worn; for soft ground only.

## 6. Axles, beds and beams

### 6.1 The axle spindle as a beam

The load on the wheel acts at the hub bearing and bends the spindle about the shoulder where it joins the axle body. For a wheel load P (N) acting a distance a (m) from the shoulder, the bending moment is M = P a and the stress in a round spindle of diameter d is σ = 32 M / (π d³). So the diameter needed for a working stress σ is d = (32 M / (π σ))^(1/3).

Design values (all ASSUMED, `[UNVERIFIED]`): a = 0.12 m; a dynamic factor of 2 on the static wheel load for jolts; working stress 60 MPa for wrought iron or mild steel (well below yield, to allow for fatigue and notches); working stress 8 MPa for sound oak or ash. Results (script B):

| Static load on one wheel | Spindle diameter, iron or steel | Spindle diameter, oak or ash |
|---|---|---|
| 200 kg | 43 mm | 84 mm |
| 400 kg | 54 mm | 106 mm |
| 800 kg | 68 mm | 134 mm |
| 1,200 kg | 78 mm | 153 mm |

A05 ch 11 gives about 4 to 5 cm at the spindle for a light farm wagon (wheel loads around 200 to 400 kg), which agrees with the 43 and 54 mm of the iron column, and the wooden figures show why a wooden axle is thick (the Red River cart's wooden axle). A smaller spindle is acceptable only if the arm a is shorter or the material is better; do not shrink the diameter, as the stress rises with the cube of the reduction. **Never notch or file a groove across a spindle** (the notch concentrates the stress and starts a fatigue crack). Round every internal corner at the shoulder.

### 6.2 The axle body or bed as a beam

For an axle body or bed bearer carrying a central load P between supports a span L apart, M = P L / 4 (simply supported). With a design load of 1,000 kg doubled for dynamics (19.6 kN) on a span of 1.2 m (script K): M = 5.9 kN·m; a round steel body at 60 MPa needs 100 mm diameter, a square hardwood bearer at 8 MPa a side of 164 mm. Real wagons are lighter because the body is carried on springs, on a sidebar frame, on a truss, or on a truss rod under the axle (a tension rod under a beam doubles its strength); the figures are conservative upper bounds `[UNVERIFIED]`. Use the formula in A07 ch 7 to check your own section and pick the rating by the weakest member.

### 6.3 Rating a vehicle

A vehicle's rated load is the smallest of: (1) the spindle rating (section 6.1); (2) the bed and bearer rating (section 6.2); (3) the wheel and tyre rating (spokes, tyre width, section 5); (4) the bearing rating (section 7); (5) the brake rating (section 9); (6) the hitch rating (section 11); (7) what the animal can pull (chapter 2) and what the bridges on the route can carry (chapter 6). Write the rated load on the vehicle and on Form D07-3A. A salvaged car or light-truck chassis used as a wagon is kept to about 500 to 700 kg of payload `[VERIFY]`, more on a three-quarter-tonne truck axle (A05 ch 11).

### 6.4 Load placement, balance and tipping

Heavy items go low and over the axle: just ahead of the axle on a two-wheeled cart, between the axles on a wagon. For a two-wheel cart with the saddle or shaft support a distance l ahead of the axle, the weight carried on the animal's back is W x / l, where x is the distance of the load's centre of gravity ahead of the axle. For 5 to 10 % on the animal and l = 2.0 m, x = 0.10 to 0.20 m (script J): an 800 kg total at 7.5 % puts 60 kg on the animal, `[VERIFY]`. Too far forward overloads the animal; too far back lifts the shafts. A two-wheel hand cart's axle is set just behind the balance point so 10 to 15 % of the weight (20 to 30 kg on a 200 kg load) rests on the puller's hands.

A loaded vehicle tips sideways when the line of weight leaves the wheels' track: tan θ = (track / 2) / h, with h the height of the centre of gravity. For a track of 1.45 m (script I): h = 1.0 m tips at 36° (72 % slope), 1.5 m at 26° (48 %), 2.0 m at 20° (36 %); for a track of 1.2 m the figures are 31°, 22° and 17°. The static values are upper limits: a wheel dropping into a rut or a shifting load cuts them by half or more. Keep the loaded centre of gravity below about 1.2 m and do not take a high load on a side slope (chapter 1 section 2.1 rule 9).

## 7. Hubs and plain bearings

### 7.1 Types

- **Iron-on-iron or iron-on-wood skein and box:** an iron spindle in a wooden hub with an iron box (hub liner), the standard wagon arrangement (A04).
- **Hardwood bushings:** hardwood sleeves or blocks on an iron or hardwood axle (A05 ch 11; MECHANICS-001 item 057 shows a model); acceptable for slow hand carts.
- **Salvaged ball or roller hubs** from cars, trailers and bicycles: the best bearing available. Keep clean and greased and replace pitted balls from other bikes (A05 ch 11).

### 7.2 Sizing: bearing pressure

For a plain journal of diameter d and length l carrying a static wheel load P, the mean pressure is p = P / (d l). Typical results (script C): 200 kg on 30 by 80 mm, 0.82 MPa; 400 kg on 40 by 100 mm, 0.98 MPa; 800 kg on 50 by 120 mm, 1.31 MPa; 1,200 kg on 60 by 150 mm, 1.31 MPa. Keep the mean pressure below about 1.5 MPa for a greased iron-on-iron journal at wagon speeds `[UNVERIFIED planning value]`; hardwood bearings wear faster and need lower pressure. Lengthen the bearing (l about 2.5 d is common) rather than raising the pressure.

### 7.3 Friction at the bearing

A wheel of radius R on an axle of radius r adds about μ_a r / R to the rolling resistance coefficient. For R = 0.6 m (script D): at r = 25, 40 and 50 mm and μ_a = 0.3 (dry metal on wood), the increments are 0.0125, 0.020 and 0.025; at μ_a = 0.1 (poorly greased) 0.0042, 0.0067, 0.0083; at 0.05 (greased) 0.0021, 0.0033, 0.0042; at 0.03 (oiled steel, a proxy) 0.0013, 0.0020, 0.0025. A dry hub costs 0.02 or more, while the whole road coefficient on a good road is 0.02 to 0.05: grease is worth more than most road repairs (chapter 2). Smaller axles and larger wheels reduce the increment; do not shrink the spindle below its strength rating to save friction.

### 7.4 Alignment

The axle must be square to the frame and the wheels parallel within a few millimetres; a misaligned wheel scrubs and adds resistance. The "dish" of a wheel and a slight inward toe or camber of the spindles keep the wheel against the linch pin and help hold it on (A04). Check by comparing diagonal lengths and the wheel-to-wheel distance front and back.

## 8. Lubrication

Grease recipes (A05 ch 11):

- **Tallow and lard, equal parts**; for winter add a little oil (flax or goose fat) so it does not stiffen.
- **Spruce or pine tar** (A04 ch 6) at 1 part to 4 parts tallow adds tackiness; keep tar off harness leather.
- **Interval**: re-grease every 1 to 2 days on heavy hauling, weekly on light use (A05 ch 11); about every 20 km (assumed, `[UNVERIFIED]`).
- **Clean first**: wipe off dirt before greasing, since grit wears bearings quickly. Historic Red River carts ran their wooden axles ungreased because grease collects dust; hardwood axle ends and wooden bushings must then be replaced as they wear; greasing for short use on clean roads is acceptable (A05 ch 11).

Hubs warm to the touch after 5 km mean dry or tight bearings: stop and grease. A hub too hot to hold the hand on for a few seconds is a fire risk with dry grease and dry wood.

## 9. Brakes

### 9.1 The task

From chapter 2: the hold-back force a descent needs is F_b = m g (sin θ − Crr cos θ). The brake and the animal's breeching together must supply at least twice that at the design grade. For a 2,000 kg wagon on a 10 % grade at Crr 0.05, F_b = 976 N and the required brake is 1,952 N (script F).

### 9.2 Types (A05 ch 11)

| Brake | How it works | Notes |
|---|---|---|
| Block brake (lever) | Wooden block pressed on the tyre by a lever and rod | Simple; replace blocks often |
| Screw brake | Block pressed by a screw (mechanical advantage large) | Strong; slow to apply |
| Chain drag or rough-lock | A chain round the felloe tied to the frame so the wheel cannot turn | Wears the tyre; steep descents only |
| Skid pan or drag shoe | Steel or wood shoe placed under a wheel | Reliable on long downgrades |
| Breeching | Strap on the animal | Backup only (chapter 4) |

### 9.3 Sizing a block brake

The retarding force at the rim of one wheel is μ_b N, where N is the force pressing the block on the tyre and μ_b the friction of block on tyre (wood on iron about 0.2 to 0.4, assumed `[UNVERIFIED]`). A lever of ratio n with hand force H gives N = n H. A 6 to 1 lever with 300 N gives 1,800 N on the block and, at μ_b = 0.3, 540 N at the rim (script H of chapter 2). To supply 1,952 N total on two rear wheels, N per wheel must be 3,254 N at μ_b 0.3 (4,881 N at 0.2; 2,440 N at 0.4) (script F). A lever alone would need a ratio of about 11 to 1 for each wheel at 300 N of hand force, which is long and clumsy, so use a **screw brake**: a 30 cm handle on a screw of 15 mm pitch gives an ideal advantage of 2π × 0.3 / 0.015 = 126; at an efficiency of 0.3 (assumed) 38; 300 N on the handle gives 11,300 N axial (script F). That is enough force; the blocks and tyre must carry it.

### 9.4 Drag shoe and rough-lock

A shoe under one rear wheel, which carries about 30 % of the total weight (assumed), holds about μ × 0.3 m g (script G) for a 2,000 kg wagon: 3.8 kN on dry earth, 2.4 kN on wet earth, 0.9 kN on hard snow, 0.4 kN on ice. Therefore a drag shoe is strong on earth and nearly useless on ice: the chapter 2 limit grades (snow 15 %, ice 7 %) apply. Place the shoe in advance at the top of the descent with the wagon at a stand; never put it under a moving wheel at speed. The shoe wears a flat spot on the tyre; use it only for steep descents.

### 9.5 Heat

Braking turns the lost height into heat: a 2,000 kg wagon descending 30 m dissipates about 589 kJ (script H); if the animals' breeching takes half, about 294 kJ goes into the blocks and tyres. Wooden blocks can scorch or catch fire on a long descent; stop at the half-way point to cool, pour water on iron tyres (never on a hot hub), and carry spare blocks.

### 9.6 Hand carts and trailers

A hand cart has no brake: on a descent the person goes down backwards with the cart uphill of them, or two people use a hold-back rope from the uphill side (chapter 1). A cycle trailer must keep downhill speed under 15 km/h (A05 ch 11), with a free-pivoting low hitch and a brake on the bicycle. A trailer behind a team needs its own brake if the load is heavy enough to overrun.

## 10. Proof test of a finished vehicle

Do these in order, and write the result on Form D07-3B.

1. **Visual**: no cracks, loose bolts, worn bearings; wheels true; tyre tight; linch pins in place.
2. **Weigh** the empty vehicle.
3. **Static test**: load to **1.5 times the rated load** `[UNVERIFIED margin]`, wheels chocked, vehicle on level ground, for one hour with nobody under it. Measure the sag of the bed and axle (a stretched string) before and after. Any permanent set, crack or creak: stop, unload, find the cause.
4. **Dynamic test, empty**: take it over rough ground and up a hill with a calm team, hub temperature checked after 5 km.
5. **Half load, then full load**, on a slope, with a light-load trial of the brake at the top, then the real load (chapter 2 section 11).
6. **Brake test**: on the real descent with the load on, apply the brake with the team unhitched and the vehicle chocked in front, and hold for one minute; it must hold. If it creeps, do not descend.
7. **Record** the rated load, test date and signatures on Form D07-3B and paint or carve the rated load on the vehicle.

Repeat the static visual test every season and after any repair or heavy shock.

## 11. Steering, couplings and hitches

### 11.1 Steering

A four-wheel wagon steers by turning the front axle on a **fifth wheel** (a turntable) or a **king-bolt**: the whole front axle turns with the tongue. The front wheels must clear the body at full lock; leave a gap or cut the body. For a salvaged-axle wagon, lock the original steering of the salvaged axle and add the fifth wheel (A05 ch 11 steps). Off-tracking on curves is in chapter 6.

### 11.2 Couplings

- **Tongue (pole) and doubletree:** hardwood tongue 3 to 3.5 m, 8 to 10 cm diameter, bolted or pinned to the front axle; a neck yoke or pole strap holds it up (A05 ch 11); keep the tongue long enough that the animal does not touch the wagon.
- **Hitch pin:** an iron pin through the clevis, retained with a cotter or a bent wire; a hardwood peg or nail with wire bent over is the field substitute (A05 ch 11).
- **Quick-release hitch** for ice and winter (chapter 5): a pin that can be pulled with one hand, so the animals go free if the load goes through.
- **Trailer hitch** (cycle trailer): low and free-pivoting, so the trailer cannot lift the bicycle's rear wheel.
- **Keep fingers out of couplings**: guide a pin with a stick or the flat of the hand, never with fingers through the eye (chapter 1 section 2.2).

### 11.3 Order of hitching

Chapter 1 and chapter 4: the hold-back (breeching or pole straps) is fastened before the traces when hitching and released after the traces when unhitching.

## 12. Salvaged-axle vehicles and cycle trailers

### 12.1 The salvaged-axle wagon (A05 ch 11 summary)

The fastest practical wagon: a car or light-truck chassis with a solid axle and sound tyres, used as a horse-drawn wagon (a practice of the 1930s prairie). Follow the safety warnings of section 1 (remove engine, tank, battery, airbags whole), lock the steering, fit a fifth wheel, a hardwood tongue and a doubletree, fit a lever hand brake or a drag shoe (the hydraulic brakes will not work), deck with 5 cm spruce planks, sides 30 to 40 cm, and test empty, half and full. Keep to the rated load of section 6.3. Soft tyres leak slowly; pneumatic tyres at lower pressure float better on soft ground; keep them out of the sun.

### 12.2 Cycle trailer and carrier

A two-wheeled trailer (steel tube or hardwood frame, 20 inch wheels) carries 30 to 60 kg; load low and close to the axle; hitch low and free-pivoting; keep downhill speed under 15 km/h. Panniers (leather or canvas) on a rear rack carry 10 to 15 kg per side (A05 ch 11). A bicycle is a messenger, not a bulk hauler (chapter 1). Upkeep tables for bicycles are in chapter 12.

## 13. Failure modes and troubleshooting

| Symptom | Cause | Remedy |
|---|---|---|
| Axle breaks | Overload; notch or groove; fatigue | Replace; strengthen; round corners; do not exceed rating |
| Hub overheats | Dry or tight bearing; dirt | Clean, grease, check fit (D05) |
| Wheel wobbles | Loose spokes; bent axle; bad dish | Tighten tyre; re-set; replace spoke |
| Wheel dishes or loosens | Felloes dried out; tyre loose | Soak; re-set tyre (section 5.3) |
| Lost tyre | Tyre too loose; felloes shrunk | Wrap in wet rawhide or tight rope; re-set (A05 ch 11) |
| Lost linch pin | Missing retainer | Hardwood peg or nail with bent wire; make an iron pin |
| Broken shaft or tongue | Overload; knock | Splint with a straight pole, lash at 3 to 4 points, wrap with wet rawhide; replace (A05 ch 11) |
| Loose spoke | Dry-out | Wedge with a hardwood sliver and glue; re-tyre |
| Cart sinks | Crr high; narrow tyre | Wait for frost; widen tyres; lay planks |
| Load shifts | Not tied | Retie; lash and block (chapter 10) |
| Wagon overruns team | No brake or untested brake | Brake, breeching, unload (chapter 2) |
| Brake blocks scorch | Heat on a long descent | Stop and cool; spare blocks; shorten the descent |
| Trailer sways | Load high or too far back | Load low and forward; slow down |
| Tipped on a side slope | High load; wheel in rut | Load low; cut a bench; chapter 1 |
| Axle spindle bends | Overload; hit | Straighten only once; replace |

Field repair kit (A05 ch 11): spare axle pins, rope, wire, a hand axe, auger, hide strips and grease.

## 14. Maintenance

Inspect tyres, spokes, linch pins, hub temperature, brake blocks and chains before each trip; grease hubs at the interval of section 8; replace brake blocks when half worn; oil bare iron with tallow and keep it dry; soak wooden wheels that are drying out; re-set a loose tyre promptly (a loose tyre loosens the whole wheel); log the rated load, last proof test, and repairs on Form D07-3B.

## 15. Variants

**Standard**: spoked wheels with iron tyres, greased iron-on-iron hubs, a tested screw or block brake, breeching and a drag shoe. **Resource-constrained**: hardwood bushings and wooden axles on hand carts, wide wheels on soft ground, a rough-lock chain for steep pitches. **Emergency**: salvage whole wheels and axles from any vehicle and put them under a plank bed; carry and drag with the lever and wheel arrangements of chapter 2; no wheel-making.

## 16. What does not transfer between regions

Hub and spoke timbers, grease materials, tyre iron, track width and soil all vary. Central Alberta has bur oak, elm, ash and birch for wheels; no hickory; box elder is weak. Hot, dry climates shrink felloes and loosen tyres quickly; wet climates rot hubs. In hill country brakes decide the vehicle; in flat country wheel size and tyre width decide.

## 17. Forms

**Form D07-3A Vehicle rating sheet**: Vehicle ____ Type ____ Empty mass kg ____ Wheel dia m ____ Tyre width cm ____ Track m ____ Spindle dia mm ____ material ____ Bed section ____ Bearing d x l mm ____ pressure MPa ____ Brake type ____ force available N ____ Rated load kg (smallest of spindle, bed, wheel, bearing, brake, hitch) ____ limited by ____ Rated by ____ Date ____

**Form D07-3B Proof test record**: Vehicle ____ Date ____ Static load kg (1.5 x rated) ____ Duration ____ Sag before/after mm ____ Permanent set mm ____ Dynamic test km ____ Hub temp ____ Brake test slope % ____ load kg ____ held Y/N ____ Repairs ____ Signed ____ Next test ____

## 18. Summary (one-page card)

```
Step climb: F/W = sqrt(2Rh - h^2)/(R-h): big wheels, less pull.
Spindle: d = (32 P a /(pi sigma))^(1/3). Never notch it.
Bearing pressure p = P/(d l) < 1.5 MPa (planning). Grease is worth more than road repairs.
Tyre: loop shorter than wheel by about 0.3-0.5 %. Test on scrap.
Brake: required = 2 x m g (sin th - Crr cos th). Screw brake > lever.
Shoe holds mu x 0.3 m g: great on earth, useless on ice.
Proof: 1.5 x rated static, brake held one minute, loaded, at the top.
Tipping: tan th = (track/2)/h. Load low.
```

## 19. Figure list

- **Figure 3.1** Wheel climbing a step: geometry with R, h and the pull line.
- **Figure 3.2** Spoked wheel exploded: hub, spokes, felloes, tyre, dish, with dimensions of section 5.1.
- **Figure 3.3** Setting a tyre: ring fire, tongs, quench buckets, tyre shorter than wheel.
- **Figure 3.4** Spindle as a cantilever: load P, arm a, shoulder radius, fatigue notch warning.
- **Figure 3.5** Hub and bearing section: wooden hub, iron box, spindle, linch pin, grease cavity.
- **Figure 3.6** Block brake lever; screw brake; rough-lock chain on a felloe; drag shoe and chain.
- **Figure 3.7** Balance of a two-wheel cart: axle, saddle, load x ahead of axle.
- **Figure 3.8** Tipping angle on a side slope: track, centre-of-gravity height.
- **Figure 3.9** Proof test layout: chocks, string at midspan, test masses, nobody under.
- **Figure 3.10** Fifth wheel and tongue on a four-wheel wagon.

## 20. Verification notes

| Item | Status | Basis | Still needed |
|---|---|---|---|
| Step-climb formula; tipping angle; M = P a; M = P L / 4; p = P / (d l) | Calculation-verified (statics) | `ch03_calc.py` | None for algebra |
| Spindle and bed working stresses (60 MPa iron, 8 MPa hardwood), dynamic factor 2, arm 0.12 m | `[UNVERIFIED]` | Assumed | Material tests; D01, D05 |
| Bearing pressure limit 1.5 MPa | `[UNVERIFIED]` | Assumed | Bearing trials |
| Block μ 0.2 to 0.4; screw efficiency 0.3 | `[UNVERIFIED]` | Assumed | Brake trials |
| Shoe share 30 % of weight | `[UNVERIFIED]` | Assumed | Trial |
| Tyre shrink 0.3 to 0.5 % | `[VERIFY]` | A05 ch 11; physics gives only hot expansion 0.64 % | Wheelwright scrap test |
| Dimensions of wheel, hub, spokes, felloes, dish, tongue, tyre | `[VERIFY]` | A05 ch 11 | Wheelwright review |
| Grease recipes and intervals | `[VERIFY]` / assumed | A05 ch 11 | Hub tests |
| Proof factor 1.5 | `[UNVERIFIED]` | Assumed | Engineer review |
| Salvaged chassis payload 500 to 700 kg | `[VERIFY]` | A05 ch 11 | Axle ratings |
| Cycle trailer 30 to 60 kg; 15 km/h | `[VERIFY]` | A05 ch 11 | Trial |

Sources: `central-alberta-library/v05-c05-transportation.md` sections 2.1 to 2.7 (carts, wagons, wheels, axle grease, loads, brakes, field repairs) and 4.3 (trailer and carrier); `development/D07/D07-ch1-20261204T080000Z-moving-loads-resistance-grade-and-braking.md` sections 8.3, 8.5, 8.7, 13, 14, 18; `development/MECHANICS-001.md` items 056 and 057 (wheel and axle, plain bearing, as bench demonstrations only); chapters 1 and 2 of this volume. No web lookup was made.
