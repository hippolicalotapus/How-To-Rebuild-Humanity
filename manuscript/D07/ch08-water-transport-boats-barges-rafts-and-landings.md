# D07 Chapter 8: Water transport: boats, barges, rafts, ferries and landings

Volume D07 Transportation and Logistics Engineering. Chapter status: complete draft, written 2026-12-05 by task W16. Not specialist-reviewed and not field-tested; no boat in this chapter has been built or loaded by the author. Numbers marked `[UNVERIFIED]` were not checked against an outside source. Arithmetic was run in `manuscript/D07/calc/ch08_calc.py` (output `ch08_calc.out.txt`). Figures marked "regional" are for central Alberta (cold, slow rivers that freeze; Chinook thaws; spring break-up late March to May).

## Purpose and when to use this chapter

A boat carries many times what a person or an animal can on land, if there is a river or a lake going the right way, and it is the most dangerous way to move goods in cold water. Downstream is fast and heavy loads float; upstream is slow, so plan one-way trips or tow from the shore. This chapter gives the arithmetic to rate and load any hull (buoyancy, freeboard, stability), how a raft or scow is built to a given load, how propulsion (oars, poles, towing, simple sail) is rated against a current, how to read a river for a loaded boat, how the reaction and cable ferry fit into a route, how landings and ramps are laid out, and the loading and rescue rules that keep the crew alive.

Building a skiff, a canoe or a bullboat is A05 ch 11; building a cable ferry's works is A06 ch 5 (section 3.8); cordage, tar and adhesives are A04. D07 keeps the rating and the loading rules. Sea and coast are B04 and B10; flood is C09.

## 1. Warnings first (the water safety card)

Chapter 1 section 2.5 is complete and governs; this card repeats it for the boat shed and the landing.

```
WATER TRANSPORT CARD (D07 ch 8)                         date _____
 1  COLD WATER KILLS FAST. Below about 10 C: about 1 minute of
    gasping (cold shock), about 10 minutes of useful movement,
    about 1 hour to unconsciousness (1-10-1, not exact).
 2  FLOTATION ON EVERYONE on or beside the water: boats, rafts,
    ferries, landings, ice edges, fords.
 3  CAPSIZED: control your breathing. STAY WITH THE BOAT. Climb on
    the hull. Swim only if the shore is very close.
 4  NEVER OVERLOAD. Load to the marked load line, never less than
    20 cm of freeboard on calm water and more on open water.
    Load LOW, in the middle, and tied in. Nobody stands up in a
    small boat under way.
 5  STRAINERS, SWEEPERS, LOG JAMS, BRIDGE PIERS, ANCHORED CRAFT:
    stay off the outside of bends. A boat is pinned and flooded.
 6  LOW DAMS, WEIRS, STANDING WAVES: PORTAGE. Never run them,
    never wade or swim below them.
 7  NO TRAVEL in flood, ice-run, break-up, rising wind, darkness,
    or alone. Check the stick: if it outpaces a brisk walk, scout.
 8  ROPES: never tie a rope round a person in moving water, never
    stand in a bight, never make a towing line fast in current.
    A loaded cable or tow line whips if it parts: stand clear.
 9  RESCUE: reach, throw, row, do not go. Untrained swim = two dead.
10  TRIP NOTE left: who, route, return time, turn-back time.
    One hour overdue: the overdue plan begins (chapter 1).
11  FIRE: never heat pitch or tar in the boat. Fuel stays ashore.
12  TIRED, COLD, WET, HURRIED: the load waits.
```

### 1.1 If someone is in the water

Shout. Do not jump in. **Reach** with a pole, oar or branch (lying down on the landing or ice); **throw** a line with a float, tell them to hold on and kick; **row** to them if there is a boat and a trained crew; **do not go** into the water unless trained, tied to a line held from the bank and wearing flotation. After rescue treat for cold immersion (A01 ch 8; chapter 1 section 10.4): out of the wind, wet clothing off gently, dry insulation, warm sweet drink only if awake, rescue breathing and compressions if not breathing. A cold casualty may be revived after a long time.

### 1.2 Other hazards in short

- **Glacial rivers** (regional: Bow, North Saskatchewan, Athabasca) are very cold, silty and fast in June and July melt, slower in late summer.
- **Wind on lakes**: waves build quickly; stay near shore; do not sail loaded in whitecap winds.
- **Fallen trees in the current**: sweepers; keep off the outside of bends.
- **Hot pitch**: heating pitch in the boat is a fire (A05 ch 11 mistake list).
- **Loaded lines**: rope that holds a loaded boat in current carries enough energy to kill if it parts.

## 2. Prerequisites and cross-references

- Chapter 1 (safety card, section 2.5, forms, flotation drill and throw-line drill 9.5), chapter 2 (resistance by analogy), chapter 6 (landings as route points), chapter 10 (securing cargo; hazardous cargo), chapter 11 (waybills and loading plans).
- A05 ch 11 for building a skiff, scow, canoe or bullboat; A06 for ferry works and ice crossings; A07 ch 7 for fluids and buoyancy; A04 for caulking, pitch, cordage and sails; A01 ch 7 and ch 8 for first aid and cold immersion; A07 ch 10 for weather.
- B04 and B10 for sea and coast; C09 for flood.

## 3. Materials and tools, with substitutions

| Item | Use | Substitute / how to make |
|---|---|---|
| Flotation (life vests, sealed jugs, bladders) | Everyone aboard | Sealed jugs lashed to the chest; each 4 litre sealed jug gives about 3.9 kg of lift; at least 3 jugs for an adult as a rough start `[UNVERIFIED]` |
| Throw line, 15 to 20 m, with float | Rescue | Rope with a sealed jug tied to the end |
| Pole 3 to 4 m, spare paddle, bailer | Safe handling | Bucket as a bailer |
| Rope, 15 m or more | Lines | A04 |
| Dry bag with fire kit, change of clothes | Survival | Oiled canvas bag |
| Load line marks (cut or painted) | Rating | Notches at each 5 cm of freeboard |
| Measuring tape or stick | Freeboard and draft | A straight stick marked in centimetres |
| Caulking fibre (flax, nettle tow), pitch (spruce gum, fat, charcoal) | Repairs | A05 ch 11 |
| Oars, thole pins, oarlocks | Rowing | Hardwood; A05 ch 11 |
| Mooring posts, cleats, ramp planks | Landing | Logs; chapter 10 |
| Forms D07-8A, D07-8B (section 14) | Records | Any ruled sheet |

## 4. Buoyancy, load and freeboard

### 4.1 Archimedes

A hull floats when the weight of water it displaces equals the weight of the hull and its load. The displacement in kilograms is the volume of the immersed part in cubic metres times 1,000. For a flat-bottom hull of length L, beam B, and draft d, the displacement is Δ = 1,000 C L B d, where C is a waterplane coefficient below 1 because the bow and stern curve in and the bottom has a rise (rocker). A05 ch 11 gives the waterplane of a 4.5 by 1.2 m flat-bottom skiff as about 4 m², a coefficient of 0.74 on the 5.4 m² of the box; use **C = 0.74** for a plank skiff (a starting value `[UNVERIFIED]`; measure your hull by lowering it a known load and reading the draft).

### 4.2 Load rating of a skiff

For a skiff of 4.5 m by 1.2 m, sides 40 cm high, empty mass 125 kg (A05 gives 100 to 150 kg), at four freeboards (script A):

| Freeboard | Draft | Displacement | Cargo (less 125 kg hull) |
|---|---|---|---|
| 15 cm | 25 cm | 999 kg | 874 kg |
| 20 cm | 20 cm | 799 kg | 674 kg |
| 25 cm | 15 cm | 599 kg | 474 kg |
| 30 cm | 10 cm | 400 kg | 275 kg |

Each 10 cm of draft carries about 400 kg (A05: about 0.4 t; script A). At the A05 rule of 20 cm of freeboard the cargo is about 670 kg; A05 gives 500 to 650 kg and requires at least 15 cm of freeboard; this chapter uses **20 cm as the minimum on calm water** and more with waves or current. **Cargo includes people, bags and water**: the crew counts. If water is within 15 cm of the gunwale, take something out.

### 4.3 Larger hulls

A scow of 6 m by 1.8 m, sides 60 cm, empty 300 kg (script A): cargo 3.3 t at 15 cm freeboard, 2.9 t at 20 cm, 2.5 t at 25 cm. A barge of 10 m by 3 m, sides 80 cm, empty 1,200 kg: cargo 13.2 t at 15 cm freeboard, 12.1 t at 20 cm, 11.0 t at 25 cm. These assume a plank hull of strength to match; the frames, bottom planks and caulking limit the safe load more than the buoyancy does and must be checked by the builder (A05 ch 11: bottom planks 3 cm, sides 2.5 cm, ribs and knees every 60 cm). **Do not trust a large hull's rating until it has been loaded in stages in shallow water, with freeboard read at each stage.**

### 4.4 The load line

Cut or paint a **load line** on each side at the freeboard for the rated cargo, and a mark at each 5 cm below it. The load line is a hard limit: it is not a target; it is lower for rough water, for current and for cold. For open water, double the freeboard (a starting rule, `[UNVERIFIED]`). Load one stage at a time and read each side; a different freeboard on the two sides shows a list.

### 4.5 Loading steps

1. Rope the boat to the landing, bow upstream. Chock cargo on the landing.
2. Weigh or estimate the load (chapter 10) and add the crew.
3. Load heavy items first, in the middle and low; light items and people toward the ends; tie all in.
4. Balance left and right; read freeboard at the marks at the bow, middle and stern on both sides.
5. If any mark is under the water, remove cargo.
6. Test in the shallows; check seams for leaks (new dry planks swell in a day or two and close small leaks, A05 ch 11).
7. Record on Form D07-8A.

## 5. Stability

### 5.1 The idea

A hull stays upright if, when heeled, the buoyancy force acts at a point (the metacentre) above the centre of gravity. The height of the metacentre above the centre of gravity is GM. For a box hull of beam B at draft d with the centre of gravity KG above the keel, GM = (B²/(12 d)) − (KG − d/2) (script B). A real plank hull is not a box, so a factor of 0.7 is applied to the first term as a conservative allowance for the waterplane shape (an assumed correction, `[UNVERIFIED]`). A positive GM above about 0.05 to 0.1 m is stable. **A tall, narrow, heavy load makes GM small and a boat that flips.**

### 5.2 Worked examples (script B and C)

| Hull | Draft | KG | GM | Verdict |
|---|---|---|---|---|
| Skiff 1.2 m beam | 0.20 m | 0.25 m (load low) | 0.27 m | Stable |
| Skiff 1.2 m beam | 0.20 m | 0.40 m | 0.12 m | Marginal |
| Skiff 1.2 m beam | 0.25 m | 0.50 m (tall load) | −0.04 m | Unstable: capsizes |
| Scow 1.8 m beam | 0.30 m | 0.45 m | 0.33 m | Stable |
| Scow 1.8 m beam | 0.30 m | 0.90 m (tall load) | −0.12 m | Unstable |
| Barge 3.0 m beam | 0.50 m | 0.80 m | 0.50 m | Stable |

A load that is high (sacks piled well above the gunwale, a person standing) raises KG and can turn a stable boat into a capsize. A person standing in a skiff of 4.5 by 1.2 m with a displacement of 700 kg, when 80 kg are carried 1.0 m above the keel, raises KG from 0.25 to 0.33 m and cuts GM from 0.27 to 0.17 m (script D): that is why **nobody stands up in a small boat under way.**

### 5.3 Heel from an off-centre load

A load w kg a distance y m off the centreline in a boat of displacement Δ and metacentric height GM heels it by tan φ = w y / (Δ GM) (script C). For w = 100 kg at y = 0.4 m, Δ = 700 kg, GM = 0.22 m: heel 14.6°, and with a poor GM of 0.07 m, 39°. For w = 200 kg at 0.5 m on a 1,500 kg scow with GM 0.33 m, 11.4°. Keep the load centred; a heel of more than about 10° brings a gunwale near the water, and the freeboard on the low side is cut by the heel.

### 5.4 Rules from the arithmetic

1. Load low. Keep the centre of gravity of the whole load, cargo and people, below about half the depth of the hull `[UNVERIFIED]`.
2. Load central; balance left and right to within 5 %.
3. Tie in the cargo so it cannot slide to one side; loose cargo is a free-surface problem: a barrel of water half full sloshes, a pile of grain flows.
4. Passengers sit low in the middle; no standing, no changing places under way.
5. Wide beats narrow: GM rises with the square of the beam.

## 6. Rafts, scows and barges for bulk cargo

### 6.1 Rafts of logs

The net buoyancy of a log is (1,000 − density) kg per cubic metre: dry spruce (450 kg/m³) 550 kg per m³; dry birch (650) 350; green wood (900) only 100 (script E). Green logs hardly float; **use dry logs**. For a raft of twenty dry spruce logs 25 cm in diameter and 6 m long: volume 5.89 m³, mass 2,651 kg, net buoyancy when fully submerged 3,239 kg. A raft with logs 75 % submerged can carry 1,767 kg but the cargo sits just above the water and the logs cannot be used as decking when waves wash over; plan to carry at most **half the net buoyancy**, about 1,600 kg `[UNVERIFIED]`, on a deck of planks above the logs. A raft is large, hard to steer and one-way; reuse the logs (A05 ch 11). A raft in a current is a kill zone for anyone caught between logs: flotation, ropes cleared, no standing on loose logs.

### 6.2 Scow and barge

A **scow** is a flat-bottom box hull with a raked bow and stern, built of plank on a log frame, caulked with fibre and pitch (A05 ch 11, A06 for the ferry hull). It is the best bulk carrier for the cold regions: stable, simple, cheap, with a high load for its draft. Starting construction: the A05 ch 11 skiff dimensions scaled with the rule that bottom plank thickness and rib spacing hold (3 cm bottom, 2.5 cm sides, ribs every 60 cm); check the hull's strength by loading in stages. Sides at least 40 cm for a skiff and 60 cm for a scow of 6 m `[UNVERIFIED]`.

### 6.3 Salvaged boats

Aluminium boats, fibreglass canoes and plastic kayaks last decades and make the easiest first boats (marinas, cottages, lakes); patch aluminium with riveted sheet and pitch; patch fibreglass with resin if any survives, otherwise hide and pitch (A05 ch 11). Their ratings must be set by the maker's mark if it survives, or by a staged loading test (section 4.5). A plastic kayak or a small canoe is not a cargo boat.

## 7. Propulsion

### 7.1 Current and the day's distance

A river's current does the work downstream. At 1 m/s a boat drifts 3.6 km an hour: about 29 km in eight hours; at 0.5 m/s about 14 km (script G). Upstream the boat must make good more than the current. A rower at about 4 km/h (an assumed loaded speed, `[UNVERIFIED]`) against a 1 m/s current (3.6 km/h) makes good 0.4 km/h; against 0.5 m/s (1.8 km/h) 2.2 km/h (script F). **Upstream against more than about 0.5 m/s is not worth rowing:** tow from the bank or portage the goods.

Hull speed (the speed above which the boat will not go without planing) is about 2.43 √L km/h for L in metres (script F): 5.2 km/h for a 4.5 m hull, 6.0 km/h for 6 m, 7.7 km/h for 10 m. A loaded cargo boat rows at about 3 to 4 km/h.

### 7.2 Oars, paddles and poles

- **Paddle**: solid spruce or maple, blade 15 to 20 cm wide, 60 to 70 cm long; grip at chin height (A05 ch 11).
- **Oars**: a 3 m pair in thole pins or oarlocks on the skiff; the stroke is long and slow.
- **Poling** upstream with a 3 to 4 m pole in shallow rapids (A05 ch 11); never in deep or fast water, never with a pole stuck in the bottom while the boat moves past it (the pole can pull the person out).

### 7.3 Towing from the bank (lining and tracking)

Walk the bank pulling a bow rope while a partner fends off with a pole; a horse can do this on a towpath (A05 ch 11). The tow force is the hull's drag in the water relative to the boat. As an order-of-magnitude estimate, a scow of 1.8 m beam at 0.3 m draught has a wetted frontal area of 0.54 m²; with a drag coefficient of 0.5 (assumed `[UNVERIFIED]`) the drag at 1 m/s relative water speed is about 135 N and at 1.5 m/s about 304 N (script H), well within one horse's sustained pull of 490 N, but the figure rises with the square of the relative speed. **Never wrap a line round a hand or tie it fast to the boat in current: it must be releasable.** The towline should be long, light, with a quick release at the boat end and a person at the boat to cast off; keep out of any bight.

### 7.4 Simple sail

A lug or square sail of tight cloth (A04) on a skiff helps with a following wind on large lakes; it needs a keel or leeboard; do not sail loaded in whitecap winds (A05 ch 11). No sail areas, masts or stability limits are rated here (`[UNVERIFIED]`); sailing a loaded cargo boat is for a skilled crew.

## 8. Reading a river for a loaded boat

1. **Judge the current** by throwing in a stick: if you can easily walk along the bank faster than the stick, the current is gentle (under about 3 km/h); if the stick outpaces a brisk walk (over about 5 km/h) the river needs a skilled crew and scouting from the bank. Time a chip over 10 m: 10 s is 1.0 m/s and 6.7 s is 1.5 m/s (script J).
2. **Scout every bend and rapid**; portage anything uncertain.
3. **Dangers**: strainers and sweepers; low dams and weirs and their recirculating tailwater; standing waves; log jams; bridge piers; anchored craft; fast water at narrows; the outside of bends.
4. **Seasons**: spring break-up (regional late March to May) means ice-choked flooded rivers: no travel. Glacial rivers run highest in June and July. Midwinter Chinook thaws can make rivers rise within a day.
5. **Depth**: a loaded scow draws 20 to 60 cm: probe the channel and mark it; shoals move after floods.
6. **Wind**: waves build on lakes; stay near shore.
7. **Record** the river on a strip map (chapter 6) with the dangers marked and the portages.

## 9. Ferries as links in the route

### 9.1 The reaction ferry (A06 ch 5 section 10.8)

A scow on a pulley on an overhead rope, angled to the current so that the stream's own push drives it across. Hull force F = ½ ρ v² A C_N with ρ = 1,000 kg/m³, A the hull side area (a 10 m scow of 0.4 m draught has 4 m²) and C_N a hull coefficient of 0.3 to 1.0 (0.6 used, assumed). For v = 1.0, 1.5, 2.0 m/s: F = 1.2, 2.7, 4.8 kN (script I). The cable is deflected downstream: T = F L / (4 d) for span L and lateral deflection d. For L = 100 m and d = L/20 (a lateral deflection assumed by A06, `[UNVERIFIED]`), T = 6.0, 13.5, 24.0 kN; with d = L/15, 4.5, 10.1, 18.0 kN. A06 gives the rope that this demands: new fibre rope of 27, 41 and 55 mm diameter at 1.0, 1.5 and 2.0 m/s with a break-load factor 5, and 39, 58 and 77 mm for hand-made or aged rope (assumed constants).

**Rule: do not operate a hand-made fibre-rope reaction ferry on a 100 m span above 1.5 m/s, and prefer 1.0 m/s** (A06 ch 5 section 10.8). Take the cable down before freeze-up and in spring flood and ice-run; **a loaded cable that parts whips back across the river**: nobody stands in the line of the cable, in a bight, or on the deck's cable side; keep people out of the line and shut the ferry in flood. Test one length of rope to destruction by hanging weights to find the real strength before any trust. Anchors: a deadman log 2 m long buried with its top 1.7 m deep gives about 60 kN dry, 30 kN saturated (assumed, A06); for T = 13.5 kN the saturated factor is 2.2.

A hand-hauled rope ferry on a narrow slow stretch is a last resort for people and light loads, with a lifeline (A06 section 7.4).

### 9.2 Ferry operating rules

1. The ferry is closed whenever the stream exceeds the limit, in flood, in ice-run, in wind, in the dark and when the cable is chafed. The ferry operator may close it and nobody may overrule that on the day.
2. Load limit posted on the ferry (the hull rating of section 4 with the 20 cm freeboard rule), in vehicles and people; animals led on and tied; wagon wheels chocked, brakes on.
3. Wagons driven on and off one at a time; nobody between the wagon and the ramp or the rail.
4. Everyone aboard wears flotation.
5. The route card (chapter 6) records the ferry's limit and status.

## 10. Landings, ramps and cargo handling

1. **Siting**: a firm bank, a sheltered reach, a gentle current, not on the outside of a bend; clear of the highest flood; with a drying and storage place above flood and a stage for goods.
2. **Ramp**: a gentle slope for wagons of 1 in 6 to 1 in 8 (12 to 17 %) `[UNVERIFIED]`; for hand carts and barrels 1 in 4 (25 %) (chapter 10). Surface it with logs or planks across the slope, cleated, graded to the water at the lowest summer level, and keep it clear of mud. Chock wagons at the top and the foot.
3. **Mooring**: stout posts above flood level; bow line and stern line, and a spring line; the boat tied bow upstream; a line that can be released.
4. **Cargo handling**: stage the cargo on the landing; load heavy items first and low (section 4.5); lift only with the methods of chapter 10 and never from a boat to the landing across a gap; use a plank. Slippery ground and wet planks: rail and sand.
5. **Hazardous cargo** (fuel, acids, lye, lime, compressed gas, salvaged chemicals): chapter 10 section 11; carry only if packed as there and never in a small boat with people.
6. **Records**: waybill and tally at each landing (chapter 11).

## 11. Variants

**Standard**: a plank scow with marked load lines, rated crew flotation, tested lines, an operating ferry with a rated cable. **Resource-constrained**: a salvaged boat or a bullboat for one or two people, a hand-hauled raft on a rope for crossing a slow stretch; short days; nothing in flood. **Emergency**: use whatever floats: sealed jugs, barrels lashed with a plank deck (one barrel of 200 litres gives about 200 kg of lift minus its own mass); cross only slow shallow water; flotation; a rope from the bank; never alone.

## 12. Failure modes and troubleshooting

| Failure | Cause | Warning | Remedy |
|---|---|---|---|
| Boat swamps | Overload; waves | Freeboard under 15 cm | Unload; bail; beach; keep off open water |
| Capsize | High load; standing; off-centre load; GM small | Heel | Load low and central; sit; stay with the hull |
| Leak | Dry planks; broken caulking | Water in the bilge | Bail; beach; re-caulk (A05 ch 11) |
| Pinned on a strainer | Current into a snag | Boat slides | Lean toward the obstruction (downstream), not away; never tie to it; rescue by throw line |
| Hull cracks | Overload; frame too light | Creak, working | Unload; stage-load test |
| Rope parts | Overload; chafe; weak | Stretch | Stand clear of the line; replace; destruction test |
| Ferry cable slackens | Stream force underestimated | Stretch | Take out of service; see section 9.1 |
| Raft logs separate | Lashings fail | Gaps | Beach; relash with spare rope |
| Boat does not turn | Bow-heavy load; no rudder or steering oar | Rides straight | Trim; add a steering oar |
| Hypothermia after a dunking | Cold water | Shivering | Section 1.1; A01 ch 8 |
| Lost cargo | Poor tying | Items afloat | Tie in; waterproof; list |

## 13. Maintenance

Inspect hulls before every trip: seams, bottom planks, ribs, rot, cracks; re-caulk and pitch; dry the hull between trips and keep it out of the sun and frost; drain it; check oars, thole pins and lines; replace worn rope; mark and remark the load line; log trips; inspect landings after high water; take the ferry cable down and store it dry for the winter.

## 14. Forms

**Form D07-8A Boat rating and loading sheet**: Boat ____ Type ____ L x B x depth m ____ Empty kg ____ Waterplane coefficient C ____ Load line freeboard cm ____ Rated cargo kg ____ Crew n ____ People kg ____ Cargo kg ____ Total kg ____ Freeboard bow/middle/stern left ____ right ____ List deg ____ GM check (KG m) ____ Flotation count ____ Throw line Y/N ____ Weather ____ River speed (10 m in s) ____ Trip note left Y/N ____ Signed ____

**Form D07-8B Landing and ferry log**: Date ____ Landing ____ Water level ____ Ramp condition ____ Mooring lines ____ Ferry in service Y/N ____ Cable inspected ____ Stream speed m/s ____ Load limit ____ Closed because ____ Signed ____

## 15. Summary (one-page card)

```
Displacement kg = 1000 x C x L x B x draft (C = 0.74 for a plank skiff).
Per 10 cm of draft: about 400 kg for a 4.5 x 1.2 skiff.
Freeboard at least 20 cm on calm water. Load low, central, tied in.
GM = 0.7 B^2/(12 d) - (KG - d/2): tall loads capsize narrow boats.
Raft: dry logs only; carry at most half the net buoyancy.
Upstream is not worth rowing over 0.5 m/s. Stick faster than a walk: scout.
Ferry: not over 1.5 m/s on 100 m span; cable whips: stand clear.
Cold water 1-10-1. Flotation. Stay with the boat. Reach, throw, do not go.
```

## 16. What does not transfer between regions

Rivers, ice seasons, flood, tide, sea state, boat types and timber all vary. This chapter is for inland, cold, slow rivers and lakes of the central Alberta region; sea and coast need B04 and B10 (tides, surf, offshore wind, much greater freeboard, and sea-going boats not covered here); flood needs C09. In warm water the 1-10-1 sequence is slower but drowning is not; flotation still applies. In tropical rivers, hazards include animals and fast monsoon flood.

## 17. Figure list

- **Figure 8.1** Displacement and freeboard of a skiff: draft and freeboard against cargo (table 4.2).
- **Figure 8.2** Load line marks on a hull side, with 5 cm graduations.
- **Figure 8.3** Metacentre and GM: a floating box, heeled; the buoyancy force and weight couple.
- **Figure 8.4** Safe and unsafe loading: a low central load against a tall pile.
- **Figure 8.5** A log raft with a plank deck: net buoyancy and the half rule.
- **Figure 8.6** Lining a boat from the bank: tow rope, quick release, fender pole, person at the boat.
- **Figure 8.7** Reaction ferry: cable, bridle lines, angle to the current, forces F and T.
- **Figure 8.8** A landing: ramp slope, posts, flood level, stage, ramp surface.
- **Figure 8.9** Throw-line rescue and the "stay with the boat" position.
- **Figure 8.10** Float-time test: a chip over a 10 m marked bank.

## 18. Verification notes

| Item | Status | Basis | Still needed |
|---|---|---|---|
| Archimedes, GM, heel and tow-drag formulas | Calculation-verified (physics) | `ch08_calc.py` | None for algebra |
| Waterplane coefficient 0.74; GM factor 0.7 | `[UNVERIFIED]` assumed | A05 4 m² waterplane | Loading test of each hull |
| Skiff rating 674 kg at 20 cm freeboard | Calculation-checked; compare A05 500 to 650 kg | A05 ch 11 | Test in shallows |
| 20 cm minimum freeboard; double for open water | `[UNVERIFIED]` | A05 15 cm; chapter 1 hand-span rule | Review |
| 1-10-1 | `[UNVERIFIED]` as precise numbers | A05 ch 1 addendum; chapter 1 | Primary source |
| Raft half-net-buoyancy rule | `[UNVERIFIED]` | Assumed | Trial |
| Rower 4 km/h loaded; hull-speed formula | `[UNVERIFIED]`; formula from memory | Assumed | Trial |
| Drag coefficient 0.5 for tow | `[UNVERIFIED]` | Assumed | Measure with a draft meter |
| Reaction ferry numbers | `[UNVERIFIED]` | A06 ch 5 10.8 (assumed C_N, k, deflection) | Rope and anchor tests |
| Ramp slopes | `[UNVERIFIED]` | Assumed | Trial |
| Flotation 3 jugs | `[UNVERIFIED]` | Assumed | Test |

Sources: `central-alberta-library/v05-c05-transportation.md` sections 5.1 to 5.6 (water dangers, boat options, skiff dimensions and load estimate, birch bark canoe, paddling, ferries and sails, river safety checklist); `central-alberta-library/v06-c05-roads-bridges-fences-mills.md` section 3.8 (cable ferry) as used through `development/A06/A06-ch5-20261203T223436Z-roads-culverts-bridges-ice-ferry-calc-recheck.md` section 10.8 (reaction ferry); `central-alberta-library/v05-c01-water-wind-power-pass2-addendum.md` B1 and D1 (cold-water card); chapters 1, 5, 6 and 10 of this volume. Section 3.8 of the v06 base chapter was not re-read separately in this run. No web lookup was made.
