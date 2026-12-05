# D07 Chapter 10: Lifting, loading, securing and packaging

Volume D07 Transportation and Logistics Engineering. Chapter status: complete draft, written 2026-12-05 by task W16. Not specialist-reviewed and not field-tested. Every rope, timber and soil strength and every density in this chapter is an assumed planning value marked `[UNVERIFIED]`: nothing was checked against an outside source. Arithmetic was run in `manuscript/D07/calc/ch10_calc.py` (output `ch10_calc.out.txt`). The bench demonstrations of levers, ramps, pulleys and drums are those of `development/MECHANICS-001.md` items 053, 054, 055 and 058; they are models, not load-rated machinery.

## Purpose and when to use this chapter

Most injuries in a haulage system happen not on the road but at the shed door and the landing: a barrel that rolls, a sack stack that falls, a log that slips off its skids, a wagon box dropped from a jack, a rope that parts under a lift. This chapter tells the loader what a load weighs before it is lifted, how to move it with levers, rollers, ramps, jacks and tackle without lifting it over people, what a rope or pole can safely hold, how to sling it, how to load a vehicle so that it neither tips nor shifts, how to lash and block it against braking and bumps, how to pack it in standard units that people can handle, and how to protect it from wet, frost, heat, vermin and theft. It ends with the rules for hazardous cargo.

Moving salvaged machines and heavy rigging (engines, boilers, mill stones) is A09 ch 2. This chapter covers routine cargo handling and load securing. If an item is beyond the limits here, do not improvise; follow A09 ch 2 with a trained rigger.

## 1. Warnings first

These repeat chapter 1 section 2.6 and 2.2.

1. **Nobody stands or passes under a lifted load, or between a lifted load and anything solid.** This includes a wagon box on a jack, a boat on trestles and a log on a skid.
2. **Unknown rope, chain, hook, sling, jack or tackle lifts nothing over or near a person** until inspected and proof-tested. Salvaged lifting gear is not safe because it looks strong.
3. **A jack lifts; it does not hold.** Before any part of a body goes under a raised load, support the load on solid blocking (cribbing: stacked sound timber, crossed in layers) and chock the wheels on the ground.
4. **Estimate the mass before lifting.** If nobody can say what it weighs, it is not lifted over anything that matters.
5. **Never try to catch a falling load.** Step away.
6. **Never stand downhill of a load** on skids, rollers or a ramp. Work from the uphill side or the side with a clear way to step back.
7. **Logs, barrels, pipes and stones roll.** Block them before releasing the last lashing, and release lashings from the end or the uphill side, never from in front.
8. **Steer a swinging load with a rope from a distance,** never by hand. One person gives the signals; everyone obeys a shout of STOP.
9. **A rope loaded to its breaking strength stores energy and whips when it parts.** Stand clear of the line of a loaded rope, tackle or guy.
10. **Backs and knees.** Lift with the legs, not the back; limit the unit loads (section 9); use two people or a lever; stop when it hurts.
11. **Hazardous cargo** (fuel, acids, lye, lime, compressed gas, salvaged chemicals, infectious waste): packing, segregation, labelling and refusal only. If you do not know what it is, do not move it (section 11).
12. **Loads are not secured by hope.** A wagon braking on dry earth decelerates at about two thirds of gravity (section 6.2); an unsecured load slides forward into the animals.

## 2. Prerequisites and cross-references

- Chapter 1 (safety card, chocks, crush zones, lifting rules); chapter 2 (the braking deceleration used in section 6); chapter 3 (axle load and tipping); chapter 6 (bridge ratings: a heavy load needs its mass known).
- A07 ch 6 for the lever, the inclined plane and mechanical advantage; A04 for cordage, knots, cooperage and basketry; A09 ch 2 for rigging and moving salvaged machines; A02 and A10 for food storage limits; A08 ch 4 for stockpiles and what is moved.
- Chapter 11 for waybills, tallies and seals; chapter 12 for the inspection of lifting gear.

## 3. Materials and tools, with substitutions

| Item | Use | Substitute / how to make |
|---|---|---|
| Steelyard and test masses (A02, A05) | Weighing | Spring balance; platform made on a lever |
| Pry bars, long levers, fulcrum blocks | Levering | Sound hardwood poles 2 to 3 m with iron point |
| Skids, planks, rollers | Moving | Peeled logs 10 to 15 cm diameter; hardwood rollers |
| Ramp planks | Loading | Two 5 by 25 cm planks, 3 to 4 m, cleated |
| Screw or bottle jack | Lifting small distances | Lever and cribbing; screw jack made from a forged screw (A09) |
| Cribbing timbers 10 to 15 cm square, 1 m long | Holding | Sound logs, flattened |
| Fibre rope of known diameter and condition | Slings, tackle | Hand-twisted rope (A04); never use rope of unknown history |
| Wooden blocks (pulleys) with sheaves | Tackle | Salvaged pulleys; hardwood sheaves on iron pins |
| Windlass (drum, crank, pawl) | Heavy pulls | Wooden drum on a frame (MECHANICS-001 item 058) |
| Gin pole, shear legs, tripod | Lifting frames | Straight peeled poles; deadman anchors |
| Chocks, wedges | Safety | Chapter 1 section 4.1 |
| Lashings, wooden stakes, headboards | Securing | Rope; chain; wedges; sacks as packing |
| Sacks, barrels, crates, baskets | Packaging | A04 cooperage and basketry |
| Tarpaulin, hides, thatch | Weather protection | Oiled canvas; birch bark |
| Forms D07-10A, D07-10B (section 14) | Records | Any ruled sheet |

## 4. Knowing the mass

### 4.1 Weigh when you can

Weigh by steelyard or platform. Where you cannot, estimate by volume times density. Densities below are textbook values from memory, `[UNVERIFIED]`; they vary with moisture and packing, so weigh a sample if possible.

| Material | Density, kg per m³ |
|---|---|
| Water | 1,000 |
| Ice | 917 |
| Grain (wheat, loose), approximate | 770 |
| Dry spruce | 450 |
| Dry birch or oak, approximate | 650 |
| Green wood, approximate | 900 |
| Dry earth | 1,600 |
| Wet clay | 1,900 |
| Stone | 2,600 |
| Steel or iron | 7,850 |

### 4.2 Examples (script A)

- A log 30 cm in diameter and 4 m long: volume π × 0.15² × 4 = 0.283 m³; green (900) 254 kg; dry spruce (450) 127 kg.
- A stone block 0.5 m on a side: 0.125 m³ × 2,600 = 325 kg.
- A barrel of water of 200 litres weighs about 200 kg plus the barrel, about 20 kg: 220 kg. It cannot be lifted by hand; it is rolled up a ramp (section 5.4).
- A stacked cord of firewood (3.62 m³ stacked, solid fraction taken as 0.65 `[UNVERIFIED]`): dry spruce about 1,060 kg, dry birch about 1,530 kg.
- Add the mass of the vehicle for the total used in chapter 2.

If the load is mixed, add the parts; if you cannot estimate it within 25 %, treat it as the heavier case and lift it only with a margin.

## 5. Moving without lifting

### 5.1 Levers (MECHANICS-001 item 053)

A lever balances when F1 d1 = F2 d2 for perpendicular forces about the pivot. A bar of length 2 m with the pivot 0.25 m from the load gives a mechanical advantage of 1.75 / 0.25 = 7; 300 N of hand force lifts the equivalent of about 214 kg at the load end (script M), neglecting the pivot's rise and the bar's weight. Use a pry bar to raise one end of a load a few centimetres for a skid or a block, never to hold it. The pivot (fulcrum) must be firm and stable against rolling and the bar must be pulled or pushed downward from a position where a slip does not drop it on a hand or a foot.

### 5.2 Skids and rollers

Slide on greased skids or roll on rollers. A load of 2,000 kg on rollers needs a pull of about 981 N if an effective coefficient of 0.05 is used (script K, an assumed value `[UNVERIFIED]`); sliding on dry ground (0.3) takes six times as much. Rollers: peeled logs 10 to 15 cm in diameter, hardwood if possible, longer than the load is wide, laid at right angles to the line of motion; move the rear roller to the front as the load advances; keep fingers clear of the nip. The load is steered by sliding the rollers at a slight angle, not by pushing the load sideways. On any slope, block the load with a snub rope or a chock so it cannot run onto the rollers.

### 5.3 Ramps and inclined planes (MECHANICS-001 item 054)

The ideal mechanical advantage of a ramp is its length divided by the rise. A 4 m plank to a 1 m rise gives about 4 (script J: the slope length is 4.12 m per metre of rise at 1 in 4). Friction adds to it: a 500 kg barrel pulled up a 1 in 4 ramp needs about 1,428 N on rollers (μ 0.05) and 2,617 N sliding (μ 0.3), against 1,189 N for the weight component alone. Rolling a barrel up a ramp with two ropes, one on each side looped under it and passed over the top, halves the effort at the top. Keep the ramp at 1 in 4 or flatter, cleated, with a side rail, anchored at the top and the foot, and **never stand below the load**.

### 5.4 Barrels and drums

A full barrel is rolled on its side by two people with a ramp or by a rope sling; never lift it by hand above the knee. Roll it uphill from the foot, with the helpers beside, not below. Barrels of fuel or lye follow section 11.

## 6. Loading a vehicle and securing the load

### 6.1 Load placement

Heavy goods go on first, low, over or between the axles (just ahead of the axle on a two-wheeled cart) (chapters 1 and 3). Keep the centre of gravity low: a load of width 1.2 m tips under a deceleration of (b/2)/h times gravity, that is 1.0 g at h = 0.6 m, 0.6 g at 1.0 m, 0.4 g at 1.5 m and 0.3 g at 2.0 m (script H), static values that a rut or a slope halves. Do not load above about 1.2 m on a side slope. Balance the load left and right within a few per cent; an offset load overloads one wheel and one spindle (chapter 3).

### 6.2 What the lashings must resist

A wagon that brakes on dry earth with a locked wheel decelerates at μ g = 0.65 g = 6.4 m/s² (script G); on hard snow 0.15 g, on ice 0.07 g. A sudden stop, a collision with a rut or a team that checks up gives a similar or larger deceleration. For design, take **0.8 g forward** and **0.5 g sideways and backward** `[UNVERIFIED planning values; the freight standards of other countries use similar fractions, from memory]`. A 1,000 kg load restrained against 0.8 g needs 7,848 N of restraint; the friction between load and bed gives only part: with μ = 0.3 the friction is 2,943 N and the rest, 4,905 N, must come from blocking or lashing (script S).

**Friction lashing alone is poor.** To hold a load by friction a vertical lashing force F_v is needed with F_v = m g (a/g / μ − 1) (script F): at 0.8 g and μ 0.3 it is 1.67 times the load's own weight, at μ 0.5 it is 0.6. A rope tied over the top cannot supply that. **Block the load instead:** a headboard, stakes or cleats at the front, wedges, or other cargo, and use the lashings to hold the load against the blocking and against tipping.

### 6.3 Steps

1. Chock the vehicle and set the brake. Check the rated load (chapter 3). Check the mass of the load and the axle shares.
2. Load heavy items first, low and central. Fill gaps with sacks or straw so nothing shifts.
3. **Block** against forward movement at the headboard, with stakes or cleats on the sides.
4. **Lash** from the bed over the load and back, with at least two lashings on every load, three on a long load, each independently anchored. Use the knots of A04 (a quick-release hitch for the end the loader will untie from the side). Pad rope corners.
5. **Tie everything down** (A05 ch 11); a shifting load causes overturns and crushes the person who tries to catch it.
6. **Inspect** the load after the first kilometre and at each rest; lashings loosen as a load settles.
7. **Logs** are loaded butt-first across the bolsters and bound with two or more chains; never leave a loaded sled or wagon on a slope; downhill on snow, rough-lock both runners and keep the team ahead (A05 ch 11; chapter 5).
8. **Unload** from the uphill side, releasing lashings from the end, with the vehicle chocked.
9. Record the load on the waybill (chapter 11).

### 6.4 Loose, liquid and live loads

Loose loads (grain, earth) in a lined bed shift and flow; use sacks or a tarpaulin and keep the bed wall height. Liquids in open containers surge: fill barrels full and bung them. Live loads (animals) are tied with a quick-release; they need partitions and cannot share a bed with a hazardous cargo.

## 7. Jacks, cribbing and supports

1. A jack has a rated load and a stroke. Use only to lift a few centimetres, then **crib**.
2. Place the jack on a firm base (a wide plank on compacted ground); never on sand or mud alone.
3. **Cribbing**: stack sound timbers in alternate directions in a square, each layer perpendicular to the one below. A 10 by 10 cm contact across the grain bears about 15 kN, and a 15 by 15 cm contact about 34 kN, at a cross-grain bearing stress of 1.5 MPa (assumed from A06 ch 1, script I). A crib of two contacts per layer carries twice that. Keep the crib's height under three times its width, and square to the load.
4. Raise a small distance, add a layer, lower onto the crib, remove the jack. Do not work under a load held by a jack.
5. **A wagon box on a jack, a boat on trestles, a log on a skid** are all lifted loads: chapter 1 rule 2.6.

## 8. Rope, tackle and lifting frames

### 8.1 Rope and its safe working load

Fibre rope breaking strength is taken as k D² (kN, with D in mm), with k = 0.04 for new rope and 0.02 for hand-made or aged rope (A06 ch 5 assumed values, not published figures; **test one length to destruction by hanging weights, doubling each time, to get the real k before any trust**). A knot cuts a rope's strength about in half `[UNVERIFIED rule of thumb]`. Take the safe working load (SWL) as the knotted strength divided by a factor of 5, that is **SWL = 10 % of the break load**:

| Rope diameter | New: break / SWL | Aged or hand-made: break / SWL |
|---|---|---|
| 10 mm | 4.0 kN / 41 kg | 2.0 kN / 20 kg |
| 12 mm | 5.8 kN / 59 kg | 2.9 kN / 29 kg |
| 16 mm | 10.2 kN / 104 kg | 5.1 kN / 52 kg |
| 20 mm | 16.0 kN / 163 kg | 8.0 kN / 82 kg |
| 25 mm | 25.0 kN / 255 kg | 12.5 kN / 127 kg |
| 32 mm | 41.0 kN / 418 kg | 20.5 kN / 209 kg |

These loads are small because fibre rope is weak, knots weaker still, and lifts are dangerous. **Where a lift would pass over or near a person, the SWL does not apply: no lift over people.** Inspect rope before each lift: cut, frayed, chafed, rotten, stiff or wet-and-frozen rope is condemned. A rope worn over an edge is padded with sacking. Never use rope of unknown history for a lift.

### 8.2 Slings

A load hung on two slings makes each carry W / (2 cos α), α being each leg's angle from vertical (script Q): 0.5 W at 0°; at 30° 0.577 W, at 45° 0.707 W, at 60° W, at 75° 1.93 W per leg. Keep the included angle between slings under 90° (α under 45°) and **never use slings at more than 120° included**. Sling around sharp edges only with padding. Use a round turn and two half hitches, or a bowline; the knots are A04's. Do not use a sling shorter than the load needs.

### 8.3 Tackle

A tackle with n parts of rope supporting the load needs a haul of T = W / (n η) where η is the friction factor; take η = 0.9 per sheave (assumed `[UNVERIFIED]`), so η_total = 0.9^n (script C). For W = 500 kg (4,905 N): two parts need 3,028 N, three parts 2,243 N, four parts 1,869 N, five 1,661 N, six 1,538 N, against the ideal W/n of 2,453, 1,635, 1,226, 981 and 818 N. Count supporting parts of rope, not wheels. The block and its anchor carry the load plus the haul: for four parts, 4,905 + 1,869 = 6,774 N, and every anchor, hook and ring must be rated for that. Fixed blocks are anchored to deadmen or trees (section 8.5), not to a wagon.

**The rope sets the load.** The maximum load on a tackle is W = s n η_total, where s is the SWL of the rope per part (script P). For 20 mm new rope (SWL 163 kg per part): two parts 264 kg, three 357 kg, four 428 kg, five 482 kg, six 520 kg; for 20 mm aged rope, 132, 178, 214, 241 and 260 kg; for 25 mm new rope 413, 557, 669, 752 and 813 kg. **No hand-made rope tackle lifts a tonne over a person.** For heavier moves use rollers, ramps and animals, or the rigging of A09 ch 2.

### 8.4 Windlass and drum (MECHANICS-001 item 058)

A windlass of drum radius 0.1 m with a crank 0.5 m long has an ideal advantage 5, so 200 N on the crank at 70 % efficiency pulls 700 N (about 71 kg) (script L). Rope layers raise the effective drum radius and reduce the pull: three layers of 20 mm rope take the radius to 0.16 m and the advantage to 3.1. Always fit a **pawl and ratchet** so the drum cannot unwind, keep clothing and hands out of the drum and rope, never leave the crank free when the load is on, and never use a windlass without a brake. The model of MECHANICS-001 item 058 moves a light object on a bench; it is not a hoist.

### 8.5 Gin pole and shear legs

**Gin pole.** A single pole with its foot in a shallow pit or on a base plate, a backstay guy to a deadman, and a sheave at the top. The pole leans slightly toward the load, and the guy resists the horizontal thrust. For a vertical load V (the load plus the haul line's pull) and a lean γ from vertical: compression in the pole C = V / cos γ; the backstay horizontal H = V tan γ; with the guy 45° below horizontal the guy tension is H / cos 45° (script D). For V = 500 kg at 15° lean: C = 5.08 kN, H = 1.31 kN, guy tension G = 1.86 kN; at 20° G = 2.52 kN; for 1,000 kg at 15° G = 3.72 kN.

Check the pole as a slender column. Euler buckling of a round pole pinned at both ends is P_cr = π² E I / L² with E = 8,000 MPa `[UNVERIFIED]` and I = π d⁴ / 64. With a safety factor of 5 (script E): a 20 cm pole of 6 m allows 34.5 kN (3.5 t); of 4 m 77 kN; of 8 m 19 kN; a 15 cm pole of 6 m allows 10.9 kN (1.1 t); a 25 cm pole of 6 m 84 kN. The compression of 5.1 kN in the 500 kg example is well within the 34.5 kN of a 20 cm, 6 m pole. **The guy is the weak link:** the 500 kg example needs a guy of at least 1.86 kN of safe working load, which is 25 mm new rope (2.5 kN), not 20 mm new (1.6 kN) and certainly not aged rope. Use two guys at 90° to each other if the load is swung.

**Anchors (deadmen).** The A06 assumed passive resistance of a log 2 m long buried with its top 1.7 m deep and bottom 2.0 m is about 60 kN dry and 30 kN saturated (A06 ch 5, assumed values `[UNVERIFIED]`). Use half of that for working, and test any anchor by pulling it with a load before using it for a lift.

**Shear legs.** Two poles lashed at the top and spread at the base, with a backstay. For a plumb pair of legs of 6 m with the base spread 1.5, 2.0 and 3.0 m, each leg carries about 4.9, 5.0 and 5.1 kN for a 1,000 kg load, with a sideways thrust at each base of 0.6, 0.8 and 1.3 kN (script O): the legs need their feet tied to each other or to the ground. The leg's own check is as for the gin pole. The apex lashing is the weak point: use a round-turn lashing with frapping turns and inspect it on every lift.

### 8.6 Lifting steps

1. Estimate or weigh the mass (section 4). Choose gear with a rated load at least twice the mass (more for a lift near people, but see the rule: not over people).
2. Inspect rope, block, hook, pole and anchors. Condemn what fails.
3. Rig; set the guys; test the anchor with a pull.
4. **Test lift** a few centimetres, hold, and look at everything. Lower and fix.
5. Lift; steer with a tag line from a distance; keep everyone out of the swing and out from under.
6. Lower onto blocking; **crib before releasing**.
7. Record the lift on Form D07-10B.

## 9. Packaging: standard units

A community that moves goods by wagon, sled and boat saves much effort by packing in a few standard units. Standard units also make waybills, tallies and loss accounting (chapter 11) simple.

1. **Sacks.** Woven or sewn cloth sacks filled to a standard mass. A one-person routine lift: no more than about 25 kg, two people 50 kg `[UNVERIFIED planning limit]`; a 40 kg grain sack is the heaviest a single strong person should carry, and only for short distances. Tie the neck with a standard knot and seal (chapter 11).
2. **Barrels and kegs.** Coopered barrels (A04) of about 100 to 200 litres; a full water barrel of 200 litres is 220 kg. Roll, do not lift. Fill full for transport; bung tight.
3. **Crates and boxes.** Planked boxes of a standard size that stack: for example 0.5 by 0.5 by 0.4 m, rated 40 kg, with rope handles.
4. **Baskets and bundles** (A04): for light goods, fodder, firewood; bundle with two ties.
5. **Pallets (skids).** A flat platform of boards about 1.0 by 1.2 m, with bearers that let a lever or a hand truck under; loaded in layers, bound, and lifted only by rolling or by a tackle with a rated frame.
6. **Wrapping.** Tarpaulin, hide, oiled canvas or birch bark, tied.
7. **Marking.** Label each unit with contents, mass, destination and date.

## 10. Protecting cargo

- **Wet:** tarpaulin over the whole load, lapped like roof shingles; goods on dunnage above the floor; in boats, keep above the bilge. Grain wets and heats; keep it dry (A02, A10).
- **Frost:** liquids and roots freeze and burst; pack in straw; keep above the freezing point when it matters.
- **Heat:** fuel and food away from the stove and sun; ventilation.
- **Vermin:** closed containers, hanging sacks, no loose grain in a depot.
- **Theft and tampering:** seals on sacks and crates (chapter 11), locks, watch, escort as witnesses; the community's rules are A08. Convoy security is limited to protection: lighting, locks, watch, records and the decision not to travel.
- **Shock:** pad fragile goods (jars, glass, instruments) with straw and fix them so they do not move.

## 11. Hazardous cargo (packing and refusal only)

This chapter gives only the packing, segregation, labelling, spill response and refusal rules. It does not describe how to make or use any dangerous substance.

1. **Know what it is, or refuse.** An unlabelled drum, a cylinder with unknown contents, an unmarked bottle or a bag of unknown powder is **not moved**. Mark it, keep people away, and report it to the person in charge (A08).
2. **Fuel** (petrol, diesel, alcohol, oil): in sound sealed metal containers, upright, filled not more than about 95 % to allow expansion `[UNVERIFIED]`, labelled; carried away from sources of heat, sparks and passengers; no smoking and no flame near; never in a closed space; vapour is heavier than air and runs along the ground; transfer only outdoors with the engine off (chapter 9 and chapter 1 section 2.7).
3. **Acids, lye and lime:** in tight non-metal or compatible containers, labelled, upright, in a crate padded and sealed; **never together** (acid and lye react violently; lime and water produce heat). Wear gloves and eye protection when handling; carry water and a clean cloth for splashes (A03 for first aid). Quicklime must be kept dry.
4. **Compressed gas cylinders:** upright, secured against rolling and falling, valve caps on, away from heat, never dropped, never carried by the valve. **Do not move a cylinder whose contents you do not know.**
5. **Salvaged chemicals and batteries:** keep the originals in their containers; do not mix; carry batteries upright; never short the terminals (chapter 3).
6. **Infectious waste and medical sharps** (C02, A03): sealed containers, labelled, carried only on the community's instruction and delivered to the nominated place; **if in doubt, refuse.**
7. **Segregation:** food and animals are never carried with fuel, acids, lye, lime or chemicals. Put hazardous cargo at the rear and on the outside of a vehicle where it can be thrown clear, not under people.
8. **Spills:** stop the vehicle, keep people upwind, remove ignition sources, contain the spill with sand or earth, never wash fuel into a drain or stream, and report it.
9. **Refusal:** the driver may refuse any hazardous cargo that is not packed to this chapter. Nobody may overrule the refusal on the road.

## 12. Variants

**Standard**: weighed loads, rated vehicles, headboards and stakes, rated lifting frames, standard sacks and barrels, waybills. **Resource-constrained**: estimate mass by volume, roll and slide with ramps and rollers, levers and animals, lash with rope, pack in baskets and sacks. **Emergency**: people carry and drag; no lifting over anyone; two people for anything above 25 kg; use rollers and ramps; secure with whatever rope exists, checking at each rest.

## 13. Failure modes and troubleshooting

| Failure | Cause | Warning | Remedy |
|---|---|---|---|
| Rope parts in a lift | Rope condemned or overloaded; knot; chafe | Fraying, stretch | Stop; rest the load on blocking; replace rope; reduce load; pad edges |
| Pole buckles or kicks | Lean too great; weak guy; poor foot | Bend, creak | Lower the load; shorten the lean; upgrade the guy; step the foot |
| Guy parts | Rope too small | Stretch | Use 25 mm new rope for 500 kg; two guys |
| Deadman pulls out | Shallow; wet soil | Ground heaves | Deepen; add a second log in series; test |
| Jack slips | Soft base | Tilt | Wide plank; crib; never work under it |
| Crib collapses | Not square; tall | Lean | Rebuild; height under 3 times width |
| Load shifts on the road | Not blocked; loose lashing | Creak, lean | Stop; block; retie; recheck after 1 km |
| Load tips | High centre of gravity; side slope | Wheel lifts | Unload from the uphill side; reload low |
| Barrel runs away | Ramp steep; nobody uphill | Roll | Snub rope; chocks; never stand below |
| Sack splits | Overfilled; rough handling | Leak | Double-sack; standard mass |
| Cargo wet | Tarpaulin torn; lapped wrong | Dampness | Re-lap; dunnage; dry out at once |
| Wrong cargo opened | Label lost | Smell, powder | Close; mark; refuse (section 11) |

## 14. Forms

**Form D07-10A Load and securing sheet**: Vehicle ____ Rated load kg ____ Load kg ____ Mass method (weighed/estimated) ____ CG height m ____ Blocking (head/side/stakes) ____ Lashings n ____ Each rated N ____ Checked at 1 km Y/N ____ Hazardous items Y/N ____ Packed to chapter 10 section 11 Y/N ____ Loaded by ____ Checked by ____ Date ____

**Form D07-10B Lift record**: Date ____ Object ____ Mass kg (weighed/estimated) ____ Gear (rope dia mm, new/aged; blocks; parts n; pole dia x length; guys) ____ Rated load kg ____ Anchor tested to N ____ Test lift done Y/N ____ Cribbed Y/N ____ Nobody under Y/N ____ Signals by ____ Result ____ Signed ____

## 15. Summary (one-page card)

```
Mass first: volume x density; weigh if you can. Unknown: not lifted over anything.
Nothing over people. Jack lifts, crib holds. Chock. Steer with a tag line.
Rope SWL = 10 % of break (break = 0.04 D^2 kN new, 0.02 aged; D in mm).
Tackle haul T = W/(n x 0.9^n). Load max = rope SWL x n x 0.9^n.
Gin pole: guy G = V tan g /cos 45; 500 kg at 15 deg needs 1.9 kN: 25 mm new rope.
Lash: design 0.8 g forward, 0.5 g side. Block first; friction alone fails.
Units: 25 kg one person, 50 kg two. Barrels: roll. Unknown cargo: refuse.
```

## 16. What does not transfer between regions

Densities of local timber, rope fibre and its strength, soil for anchors, frost depth for anchor pits, and the climate hazards to cargo (heat, damp, vermin) vary. Test local rope to destruction. In wet climates rot and mildew; in dry climates dust and fire; in tropical regions insects and heat. Regional detail is in the B volumes.

## 17. Figure list

- **Figure 10.1** Lever and fulcrum: bar of 2 m with the pivot 0.25 m from the load, forces and arms labelled.
- **Figure 10.2** Rollers and skids: plan and side view with rear roller moved to front.
- **Figure 10.3** A ramp for a barrel: 1 in 4, cleats, rope loops, helpers beside, nobody below.
- **Figure 10.4** Cribbing: alternate layers square, height under three times width, jack and crib.
- **Figure 10.5** Two-leg sling: tension against the angle from vertical.
- **Figure 10.6** A four-part tackle: parts counted, block load W + T.
- **Figure 10.7** A gin pole: pole, lean, hoist, backstay, deadman, forces C, H, G.
- **Figure 10.8** Shear legs: legs, apex lashing with frapping turns, backstay, base tie.
- **Figure 10.9** A wagon load: blocking against the headboard, stakes, two lashings, centre of gravity height.
- **Figure 10.10** Standard sack, barrel, crate and pallet drawn to scale with masses.
- **Figure 10.11** Hazardous cargo segregation: layout on a wagon bed.

## 18. Verification notes

| Item | Status | Basis | Still needed |
|---|---|---|---|
| Lever, ramp, sling, tackle, gin pole statics; Euler formula | Calculation-verified | `ch10_calc.py` | Independent review |
| Densities | `[UNVERIFIED]` textbook values from memory | None | Weigh samples |
| Rope break load k D² (0.04, 0.02) | `[UNVERIFIED]` assumed (A06) | A06 ch 5 | Destruction test of local rope |
| Knot loss 50 %; safety factor 5 | `[UNVERIFIED]` | Rule of thumb | Test |
| Sheave efficiency 0.9 | `[UNVERIFIED]` | Assumed | Measure |
| Timber E = 8,000 MPa; cross-grain bearing 1.5 MPa | `[UNVERIFIED]` | A06 ch 1 | Test of local timber |
| Deadman 60 kN dry, 30 kN wet | `[UNVERIFIED]` | A06 ch 5 | Pull test |
| Design decelerations 0.8 g forward, 0.5 g side/back | `[UNVERIFIED]` | From memory of freight practice | Check standards |
| Roller coefficient 0.05 | `[UNVERIFIED]` | Assumed | Measure |
| One-person lift 25 kg, two 50 kg | `[UNVERIFIED]` | No verified source | Review |
| Fuel container 95 % fill | `[UNVERIFIED]` | From memory | Check against A05 ch 8, ch 10 |

Sources: `development/MECHANICS-001.md` items 053, 054, 055, 058 (as bench models only); `central-alberta-library/v05-c05-transportation.md` sections 2.5 (loads and hills) and 3.2a (log hauling) and 2.2 safety (salvage hazards); `development/A06/A06-ch5-20261203T223436Z-roads-culverts-bridges-ice-ferry-calc-recheck.md` section 10.8 (rope break-load coefficients, deadman) and `central-alberta-library` A06 ch 1 planning values via A06 ch 5; chapters 1, 2, 3 of this volume. Sections 7 of `v05-c05` (planning a trip) and Vol 8 ch 4 section 7 (stockpiles) were not re-read in this run, and their packing content is therefore not folded in here; chapter 11 will carry it. No web lookup was made.
