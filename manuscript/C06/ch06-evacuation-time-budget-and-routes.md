# C06 Chapter 6: Evacuation: the time budget, routes and the group on the move

Volume C06 Chapter 6: evacuation time budget, routes and group on the move. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist.

No web page was read for this chapter. The method, the tables and the worked example come from the earlier draft `development/C06/C06-ch2-...` (section 9 and Table 5), which this chapter extends. All arithmetic was re-run in code (`manuscript/C06/calc/ch06_calc.py`, output `ch06_calc.out.txt`). No procedure here has been tried by the writer. Every speed, time and margin in this chapter is a planning assumption, printed as one, and marked `[UNVERIFIED]` where it matters. Section 17 lists them, safety-critical ones first. The chapter tells you to time your own group and replace the assumptions with what you measure.

## Purpose and when to use this chapter

Use this chapter when you have been told, by an official warning or by good evidence, that an object will arrive at a certain time and place, and you must decide whether to move people away and, if so, how. It also serves a household or community that wants to plan and practise before any warning exists.

It answers six questions: go or stay (section 2); can we get far enough in the time we have (sections 3 to 5); how long will it take us to start moving, and how to measure it (section 6); who goes first and what do we carry (sections 7 and 8); where do we go (section 9); and how do we keep the group together, counted and on schedule, and when do we stop (sections 10 and 11).

Distance is the main protection against a damaging impact (chapter 4), and time is what pays for distance. This chapter is the arithmetic of that trade and the honest account of when it is a bad trade. Moving people has its own deaths: roads, exhaustion, cold, panic. For most small objects the better plan is a good inside room (chapter 2, section 4; chapter 4). A march is worth it when the zone is large or its position uncertain, and you have enough hours to get well clear with margin to spare.

If you have seconds or minutes, this is not the chapter to use. Go to chapter 2, sections 3 and 4: turn away from the light, move away from glass, get into the interior room, count.

## Triggers and warning signs

Read this chapter when an official warning names a place or corridor that includes or is near yours and gives a time at least a few hours ahead; when a warning gives a time and an uncertainty and you are not sure whether you are inside it; when an authority orders evacuation (follow it, section 2, and use this chapter to carry it out well); or when you care for children, sick or elderly people and want a plan before any warning.

Signs of a bad plan: no written record of who said what, when, and how sure they are (chapter 3); a destination but no walked route; a plan that assumes the slowest person keeps the pace of the fastest; nobody has timed how long it takes the group to get from decision to the gate.

## 1. Safety warnings first

1. **Never look at the flash and never stand at a window to watch.** If the event arrives while you are on the move, turn your back, get low, cover your head (chapter 2, section 3). A group on the move should rehearse this and have a person who calls it.
2. **Do not be on open ground, a road or a bridge at the predicted time unless you have no better choice.** The plan ends with the group inside sound shelter, away from glass, before the earliest plausible time (section 11).
3. **Follow the authority over this book.** If an official order says stay, stay. If it says go, go the way and at the time it says.
4. **Moving people kills people:** road crashes, exhaustion, heat or cold injury, lost children, falls. The margin in the sum allows for some of this. If the sum does not pass, do not start a march you cannot finish (section 2).
5. **Cold can be deadlier than the impact.** In winter a night in the open at the end of a failed march can kill more people than the object. A cold-weather march needs shelter at both ends and along the way (A01 chapter 4; section 8).
6. **Never leave a child, a sick person or an elderly person alone, and never split a group without a written plan** (section 7).
7. **Do not drive into a crowd, a jam, a flooded road, a fallen wire or a fire** (A01 chapter 11). Dry grass, forest and standing crops can burn after a flash (chapter 5).
8. **Carbon monoxide:** never run an engine, stove or charcoal inside a closed vehicle, tent or shelter (A01 chapter 6; A05 chapter 5).
9. **A person who cannot travel safely** (on powered medical equipment, very ill, very late in pregnancy) needs a plan made beforehand with a trained person (section 7).

## 2. Go or stay? The decision

Make the decision on paper, with the group, using the table. Write the answer and the reasons, and the time you decided.

Table 1. Go or stay.

| Question | If yes | If no |
|---|---|---|
| Does the official warning say to leave? | **Go**, by the route and at the time given. Use sections 6 to 12. | Continue. |
| Is your place inside the damaged zone plus the uncertainty (R_evac, section 3), or too close to the edge to be sure? | Continue to the next question. | **Stay** in the best interior room (chapter 2 section 10.3; chapter 4). You are outside the zone. |
| Does the sum in section 3 pass with the 25 percent margin, at the speed of your slowest member? | **Go.** | Continue. |
| Can the slow members go by faster transport, or can the group split with a written plan (section 7), and does each part pass the sum? | **Go, in parts.** | Continue. |
| Is there nowhere sheltered to go at the far end, or is the weather dangerous for a march (hard frost, heat, storm)? | **Stay.** A march with no shelter at the end is a trap. | Continue. |
| Is the time left under about two hours, or the delay in starting (t0, section 6) longer than half the time left? `[UNVERIFIED judgment]` | **Stay.** You cannot cover enough distance to matter (Table 3). Use the time to prepare the room. | Go if the sum passes. |
| Is the object small (a metres-across object bursting high), so that the main danger is glass and fire at a distance? | **Stay**, in a good room away from glass, unless the authority says go. | Continue. |
| Is the object large and your place inside its zone of destruction? | **Go as far as you can, as early as you can.** No room protects you (chapter 4). If you cannot get clear, take the best shelter you can reach and accept the risk. | Continue. |

The sum is the key row. The full method is in sections 3 to 5.

What "uncertainty" means here. Early in a warning, the predicted place is a long thin strip across the world, or a patch with a radius of tens or hundreds of kilometres. The strip narrows as telescopes make more observations (chapter 3). If the uncertainty is large, the safe distance is large (section 3). If an agency has given you a corridor, you are told U, the half-width in kilometres. If you have not been given U, write "unknown", assume the worst credible value for your region, and ask the authority.

If you are not told that your place is in or near the zone, do not move on a rumour. Log the source (chapter 3), keep the room ready, and wait for a better message.

## 3. The sum

### 3.1 The symbols

| Symbol | Meaning | Unit |
|---|---|---|
| R_zone | the radius of damage the agency announces for the energy, from the predicted point | km |
| U | the uncertainty in where the impact will fall (half-width of the corridor or radius of the patch) | km |
| R_evac | the distance you must get from the predicted point | km |
| s | the speed of your slowest group, including rests | km/h |
| t0 | time from the decision to the group actually moving | h |
| T_avail | the time between now and the earliest plausible arrival | h |
| T_need | the time you need, start to finish | h |

### 3.2 The formulas

1. **Distance you must travel:** R_evac = R_zone + U (km). If you are already some distance from the predicted point, you need only R_evac minus that distance, but measure the distance from the centre of the predicted position, not its edge.
2. **Time you need:** T_need = t0 + R_evac / s (hours).
3. **The plan works if** T_need is no more than three-quarters of T_avail. That is a **25 percent margin** (a judgment value `[UNVERIFIED]`). The margin pays for the sick, the lost, the road blocked, the rests that run long, and the warning that turns out earlier than stated.
4. **Farthest radius you can plan for:** R_max = s × (0.75 × T_avail − t0), in km. If the number is zero or negative, you cannot get away in time at that speed.
5. **Distance covered:** d = s × T (km = km/h × h). **Time for a distance:** T = d / s.

R_zone for the energy comes from the agency or from chapter 4. If you are given only a size, use the larger of two estimates.

### 3.3 The speeds

All speeds below are assumed planning values `[UNVERIFIED]`. Time a walk and replace them (section 6).

| Mode | Speed (km/h) | Notes |
|---|---|---|
| Walking, a group with children, old or ill people | 3 | Moving speed on a flat road or track. |
| Walking, fit adults, light load | 5 | Not sustainable all day with a load. |
| Bicycle or hand cart, flat road | 10 | A loaded hand cart pushed by people is slower; see example C. |
| Vehicle in a traffic jam | 5 | Local experience varies widely. |

**Rests are in the speed.** The tables below are moving speeds. A group that stops 10 minutes in every hour travels at five-sixths of its moving speed (50/60 = 0.83). A 3 km/h group is then effectively 2.5 km/h, and 30 km takes 12.0 hours, not 10.0 (script T8). Either use the lower speed in the sum, or add the rest time. Do not use the moving speed and forget the rests.

**The group goes at the speed of its slowest member.** Use that person's speed in the sum, not the average.

### 3.4 Hours to cover a distance (Table 2)

Hours at moving speed, rests not included (script T2). Distance covered is speed times hours: 1 h at 5 km/h is 5 km.

| Distance (km) | Walk group (3) | Walk adult (5) | Bicycle or cart (10) | Vehicle in jam (5) |
|---|---|---|---|---|
| 2 | 0.67 | 0.40 | 0.20 | 0.40 |
| 5 | 1.67 | 1.00 | 0.50 | 1.00 |
| 10 | 3.33 | 2.00 | 1.00 | 2.00 |
| 20 | 6.67 | 4.00 | 2.00 | 4.00 |
| 50 | 16.67 | 10.00 | 5.00 | 10.00 |

### 3.5 The farthest you can plan for (Table 3)

R_max in km, from formula 4, with the 25 percent margin. This is the table to read first. It shows at once whether a warning of a given length is any use to a group of a given speed. (Script T4. Read down the column for the time you have.)

With a start-up time t0 of 1.5 hours (the assumed value):

| T_avail (h) | Walk group (3 km/h) | Walk adult (5 km/h) | Bicycle or cart (10 km/h) |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 4 | 4.5 | 7.5 | 15 |
| 6 | 9 | 15 | 30 |
| 12 | 22.5 | 37.5 | 75 |
| 24 | 49.5 | 82.5 | 165 |

With a start-up time t0 of 0.5 hour (a group that has drilled and packed in advance):

| T_avail (h) | Walk group (3 km/h) | Walk adult (5 km/h) | Bicycle or cart (10 km/h) |
|---|---|---|---|
| 2 | 3 | 5 | 10 |
| 4 | 7.5 | 12.5 | 25 |
| 6 | 12 | 20 | 40 |
| 12 | 25.5 | 42.5 | 85 |
| 24 | 52.5 | 87.5 | 175 |


**What the tables say.** Every hour cut from t0 adds one hour of travel, which is 3 km for a walking group with children and 10 km for a cart. On a short warning, a drilled start matters more than a faster mode. With 2 hours, a drilled group walking at 3 km/h gets 3 km and an undrilled one gets nowhere. The typical best warning of a small object was a few hours (chapter 3), and the median was about 7 hours `[from the earlier draft, a tertiary list; chapter 3]`. In that time a walking group can move only a short way. That distance may be enough to leave a small zone, and it will rarely be enough for a large one. This is why, for small objects, the better plan is the room.

## 4. Worked examples

All use the formulas in section 3.2 and were re-run in code (`ch06_calc.py`).

### Example A: the earlier draft's example, with the margin

A warning gives R_zone = 20 km, U = 10 km, and 12 hours. Start-up t0 = 1.5 h. R_evac = 20 + 10 = 30 km. The limit for T_need is 0.75 × 12 = 9.0 h.

| Mode | T_need | Margin left | Passes (T_need no more than 9.0 h)? |
|---|---|---|---|
| Walk group, 3 km/h | 1.5 + 30/3 = 11.5 h | 4 percent | **No.** |
| Walk adult, 5 km/h | 1.5 + 30/5 = 7.5 h | 38 percent | Yes. |
| Bicycle or cart, 10 km/h | 1.5 + 30/10 = 4.5 h | 62 percent | Yes. |

(Script T3. Hand check: 30/3 = 10, plus 1.5 = 11.5; 30/5 = 6, plus 1.5 = 7.5; 30/10 = 3, plus 1.5 = 4.5. Margin = (12 − T_need)/12.)

The group that walks with children at 3 km/h has a 4 percent margin and also has not allowed for rests. It is not safe to rely on. Start at once, put the slowest on the fastest transport, or split the group (example D).

### Example B: the median warning, a small zone

The median warning of the 13 predicted impacts was about 7.4 hours `[tertiary list; chapter 3]`. Suppose R_zone = 8 km, U = 5 km, R_evac = 13 km, t0 = 1.5 h. The limit is 0.75 × 7.4 = 5.55 h.

- Walk group, 3 km/h: T_need = 1.5 + 13/3 = 5.83 h. **Fails** (limit 5.55 h).
- Walk adult, 5 km/h: 1.5 + 13/5 = 4.10 h. Passes.
- Cart, 10 km/h: 1.5 + 13/10 = 2.80 h. Passes.

(Script T6.) A group with children passes if it cuts t0 to about 1 hour (1 + 13/3 = 5.33 h, under 5.55 h). This is the value of the drill in section 6: the same group fails with an undrilled start and passes with a drilled one.

### Example C: splitting the group

Same warning as example A (R_evac = 30 km, T_avail = 12 h, limit 9.0 h). The group has 8 fit adults and 5 people who cannot walk 5 km/h: two old people and three small children. The slow group has a hand cart loaded with the five and pushed by two adults. Assume the loaded cart makes 6 km/h `[UNVERIFIED]`, and the slow group needs 2.0 hours to load and start (t0 = 2.0).

| Part | Speed | T_need | Passes (limit 9.0 h)? |
|---|---|---|---|
| Fit walkers (6 adults) | 5 km/h | 1.5 + 30/5 = 7.5 h | Yes |
| Slow group on the cart (5 plus 2 pushers) | 6 km/h | 2.0 + 30/6 = 7.0 h | Yes |
| Slow group walking | 3 km/h | 2.0 + 30/3 = 12.0 h | **No** |

(Script T9.) The cart moves the sum from a fail to a pass. If there is no cart, the five do not walk 30 km in time. Then the options are to move them to a nearer place that passes the sum (R_evac is fixed by the zone, so they would be inside it), to take the best shelter and accept the risk, or to carry them in turns, which is slower than walking. Write the choice and its reason.

### Example D: the progress check

The group in example A walks at a planned 5 km/h, t0 = 1.5 h, 12 h available. At hour 4.5 (3.0 hours of walking) they have covered 9 km. Actual speed = 9/3.0 = 3.0 km/h. Remaining 21 km needs 7.0 more hours. Projected total = 4.5 + 7.0 = 11.5 h. (Script T16.)

That is inside 12 h but far outside the 9 h limit and within half an hour of the deadline. The group has fallen behind. See section 11 for what to do.

## 5. What the sum ignores

It leaves out blocked roads (use the jam speed or avoid the road, section 9), the sick and very young (section 7), the weight of water and food (section 8), hours lost to argument (section 6), weather, darkness and terrain (hills, mud, snow and ice slow a group sharply `[UNVERIFIED]`), and an arrival earlier than announced. The margin covers some of these, not all. Where T_need is close to the limit, prefer shelter over a march that might end in the open at the time of impact (chapter 2, section 11.2).

## 6. Mobilisation time and the drill

**t0 is the number most groups get wrong.** It is the time from the moment the group decides to go to the moment the last person is walking out of the gate with water, food, the list and the right clothes. The earlier draft assumed 1.5 hours, with a range of 1 to 2 hours `[UNVERIFIED]`. A group that has never practised will often need more. A drilled group may do it in half an hour or less. The tables above show how much this matters (Table 3).

### 6.1 What t0 is made of

1. **Hearing the message and agreeing on it.** Who confirms the warning? Who decides? (A08, Vol 8, chapter 1.) Arguing costs the most time of any item.
2. **Gathering everyone.** Calling in children from school, workers from the field, a neighbour at the end of the road.
3. **Packing and loading.** Water, food, clothing, medicines, papers, the list of names (section 8).
4. **Closing the house.** Gas off, stove out, doors shut (chapter 5), animals fed and watered or released with a plan, valuables stored.
5. **Counting and forming up.** The roll-call (section 10) and the first rest-stop plan.

### 6.2 The drill

Run the drill once a year, and again after any change in the group. Plan on a half day. Use a watch or the pendulum count (chapter 3; A07 chapter 4).

1. **Prepare the sheet** (chapter 12): date, weather, number of people, the plan, blank time columns.
2. **Write the scenario.** For example: "A warning has arrived. The predicted time is in 8 hours. The route is the north road to the school at the creek, 12 km. Go."
3. **Start the clock** when the leader reads the scenario aloud. Write that as time zero.
4. **Record the time of each item:** decision made; last person gathered; packs and water loaded; house closed; roll-call complete; first person through the gate; last person through the gate.
5. **Walk the first part of the real route** with the slowest member, fully loaded, for one hour. Measure the distance covered (pace count, a surveyed distance or a map; A01 chapter 11; A07 chapter 5).
6. **Compute the numbers.** t0 = time from step 3 to the last person through the gate. s = distance in step 5 divided by the walking time, with the rests actually taken included.
7. **Replace the assumptions.** Write the measured t0 and s on the planning card (chapter 12) and use them in the sum. Do not keep the book's values.
8. **Find the three biggest delays and fix them.** Typical fixes: a pre-packed bag by the door, a list of names on the wall, a named person for each task, a cart kept ready.
9. **Repeat in a different season.** A winter drill, with winter clothes and short daylight, gives a different t0 and s than a summer one.

Pass mark (a judgment): t0 is no more than half an hour for a drilled household, or no more than 1 hour for a community of tens of people `[UNVERIFIED]`. If the drill takes longer, the tables will tell you what warning you need before a march is any use.

## 7. The slowest member first

The group moves at the speed of its slowest member, and the slowest members are the ones in the most danger if the plan fails. Plan for them first.

1. **List them.** Children who cannot walk far, the old, the sick, the disabled, the pregnant, people on powered equipment or cold-stored medicine, people with dementia or who cannot be left alone. Keep a **household register of needs** on one sheet (chapter 12), updated every season.
2. **Find them faster transport, first.** A cart, a bicycle trailer, a sled in snow, a vehicle if fuel and a road exist (A05 chapter 11 on transport; A01 chapter 11 on hauling). Put the slowest members on it and send it ahead or with the group.
3. **Test the sum at their speed** (examples A and C). If the group cannot pass the sum at the slowest member's speed, split the group, or choose to stay.
4. **If you split, write the plan.** Each part has an adult in charge, a copy of the list, a meeting place, a route, a time to set out, and a time to be inside shelter. Neither part leaves a child or a dependent person alone. The parts do not depend on meeting on the road.
5. **Keep helpers with the slow.** Each person who cannot walk needs one helper at least. Count those helpers out of the fast group. A cart needs two people to push it.
6. **When not to move someone.** A person who would be harmed by the journey (a patient on a machine, someone with a spine injury, someone very late in pregnancy, someone with a severe heart or breathing illness) should be moved only on the advice of a trained person, or by an authority. If none is reachable and the sum does not pass, the better plan for the group may be to stay together in a good room (chapter 2, section 12). That is a hard choice. Make it before the day, and write it down (A03 chapter 12 on mind, grief and morale).
7. **People who cannot say where they are or who they are** (small children, people with dementia): write the name, a contact and a note of any medicine on a card tied to the clothing or placed in a pocket. Keep them within sight of a named adult.

## 8. What to carry

Weight kills speed. Pack for the journey, one night and one day at the far end (A01 chapters 2 and 9). Chapter 11 has the full go-bag list.

| Item | Planning quantity |
|---|---|
| Water | Journey plus one day at 3 L per person per day `[UNVERIFIED; A01 chapter 2 governs]`. Twelve people for one day: 36 L, about 36 kg (script T15). |
| Food | 3 days, eaten without cooking |
| Warm layer, rain layer, hat, gloves, blanket | One set each. In winter these decide whether the march is survivable (A01 chapter 4). |
| Sturdy shoes, spare socks | One pair each, broken in |
| Torch with spare batteries; whistle | One torch per two people, one whistle each |
| Medicines for 7 days; first-aid kit (A01 chapter 7) | Medicines in the pocket; one kit per sub-group |
| List of names, plan, map and route sheet | Two copies in different hands, in a waterproof cover |
| Radio with spare batteries | One per sub-group, on at low volume |

**Pack weight.** As a starting rule, about one-tenth of body mass for an adult on a long march (60 kg adult: 6 kg; a 20 kg child: 2 kg), with water and tools on a cart `[UNVERIFIED assumed fraction; test it in the drill]` (script T14).

**Do not carry** anything you could not still carry at the end of the day. Never run an engine, stove or brazier inside a closed shelter (section 1).

**Winter.** Plan so the group is under cover at night, and so that those at the end of the line are not freezing while those at the front are warm. Wind and wet matter more than air temperature (A01 chapter 4). In hard frost (about -20 C and colder, an assumed figure `[UNVERIFIED]`) a long march on foot with children, the old or the ill is dangerous, and a warm sound room is often the better choice.

## 9. Choosing the destination and the route

### 9.1 The destination first

A destination:

1. lies outside R_evac by a clear margin. Plan on 5 to 10 km more than the sum asks if it can be reached `[UNVERIFIED judgment]`.
2. has **sound shelter**: a strongly built building with an interior room away from glass (chapter 4), or a host who has agreed to take you. A field or tent is not a destination for the moment of the event.
3. has water, a toilet (A01 chapter 3), warmth and food, or a plan to bring them.
4. is not on the coast, low ground near the sea, a river mouth, or below a dam (chapter 7).
5. is not a place that will be crowded. Spread the group among several smaller places if possible.

Agree it with the people there in advance. If you cannot, choose two, "A" and "B", and tell every sub-group both.

### 9.2 The route

1. **Two routes**, walked beforehand in daylight with a pace count and a watch. Write the distances, landmarks, water and hazards, and draw a map (A01 chapter 11; A07 chapter 5).
2. **Shortest way out of R_evac, directly away from the predicted point.** Do not guess the track of a fireball from the sky (chapter 3); the correct action for a flash is chapter 2 whatever its direction.
3. **Minor roads and paths over the main road** when the main road will jam (about 5 km/h in the jam assumption).
4. **Avoid choke points** near the event time: bridges, underpasses, tunnels, narrow gaps. They jam and may fail (chapter 4).
5. **Avoid dry forest, tall dry grass and standing crops** (fire; chapter 5), low ground by the sea (chapter 7), fallen wires, gas smell and damaged buildings (A09 chapter 1).
6. **Waypoints with a "must be here by" time** (section 11), and a trip note left with someone behind (A01 chapter 11).

### 9.3 Vehicles

A vehicle is quick only when the road is clear; in a jam it goes at walking pace. With fuel and a clear road it carries the slowest, the water and the heavy items. Fill the tank at the start and do not start a drive that needs more fuel than you hold. Do not join a jam if another route exists; leave the vehicle and walk if the jam will not move in time. Pull an abandoned vehicle clear, lock it and leave a note of names and destination. Never drive through water of unknown depth, over a bridge you doubt, or through smoke.

### 9.4 Where not to go

Not toward the predicted point (check the direction on a map). Not to a place only just outside the line, because U may grow. Not to the low coast if the event may be near the sea. Not into a city "to be with the authorities" unless told to go to a named place (B11). Not to open ground with no shelter at the end. Not back once you have started, unless the authority says so, the route is blocked and your best shelter is behind you, or the group is in danger. A turn-back needs a decision, a reason and a time written down.

## 10. Keeping the group together and counted

A group that loses a child on the road loses the evacuation. Counting is a safety measure.

1. **One list, two copies:** every person, age, one line of need (medicine, allergy, glasses, cannot walk far), a contact. One copy with the leader, one with the sweeper; a third left at home or with a trusted person.
2. **Pairs.** Everyone has a named partner who checks them at every halt. Each child is paired with an adult, written on the list.
3. **Roles**, named before the day (A08, Vol 8, chapter 1): **leader** (decides, carries plan and clock); **navigator** (route, pace count, map); **sweeper** (walks last, carries the second list); **timekeeper** (watch or pendulum, calls rests, reads the progress check); **medic** (A01 chapters 7 and 8); **water and food keeper**. Name a second in command.
4. **Roll-call** at the start, every halt, every junction and on arrival: count heads, then names against the list, twice in different orders. A count that differs from the list is a stop; nobody moves until it is settled.
5. **Order of march.** The slowest set the pace near the front with the leader; the strong behind and at the sides; the sweeper last.
6. **Rests.** About 10 minutes in each hour `[UNVERIFIED]`. Water at each; check feet at the first.
7. **Signals**, agreed beforehand: for example one long whistle blast "halt", two "close up", three "come to the leader" `[UNVERIFIED assumed code]`. One word, such as "Down", means: turn away, drop, cover the head, count (chapter 2).
8. **Night and weather.** Avoid night marching with children. If it is needed, keep the group closer and use a rope or hand-holds. Stop and shelter in storm, lightning or heavy snow, take the time off the budget and re-run the sum.
9. **Morale.** At each halt say the time, the distance done and the distance to go (A03 chapter 12).

### Communities

Dozens or hundreds of people, mixed speeds, one road (A08, Vol 8, chapter 4).

- **Stage the departure:** the slowest and most dependent first on the fastest transport, then walkers with children, then the fit. Everyone at once jams the exit.
- **One transport pool:** list carts, bicycles, trailers, vehicles and fuel and give them to the slow first. A cart can make a second trip: 10 km out at a loaded 6 km/h, back at 10 km/h, an hour loading, is about 3.7 hours a round trip, so a second load arrives after about 5.3 hours (script T12). Count on a second trip only if the time allows.
- **Officers:** one at each junction to keep traffic moving; one at the destination to count arrivals and assign rooms and water; a rear patrol to check houses and farms, marking each checked door (an assumed convention `[UNVERIFIED]`).
- **Livestock:** decide in advance. Animals that can walk go with a separate herder; others are left with water and an open pen. Do not delay people for animals (A02, Vol 2, chapter 5).

## 11. On the road: the clock, the progress check and the stop conditions

### 11.1 The clock

Write on the plan, before leaving:

- the **earliest plausible time** of arrival of the event (T_avail is counted to this);
- the **shelter-now time**: the time by which the group must stop moving and be inside sound shelter. Set this 30 minutes before the earliest plausible time at the latest, and earlier if the authority says so (chapter 2, section 11.3, sets a room time of 15 to 30 minutes before) `[UNVERIFIED judgment]`;
- a **time for each waypoint.**

The timekeeper calls the time at each halt and compares it with the plan.

### 11.2 The progress check

At each waypoint and at least once an hour, compute (script T10, T16):

- actual speed = distance covered ÷ time spent moving (since leaving the gate);
- projected total = time now + (distance remaining ÷ actual speed).

Compare the projected total with the limit of 0.75 × T_avail, and with T_avail minus half an hour.

| Projected total | Action |
|---|---|
| Within 0.75 × T_avail | Carry on. |
| Over 0.75 × T_avail but at least half an hour before T_avail | **Act now:** lighten loads, put more people on transport, send the fast ahead to prepare the shelter, shorten rests slightly, or choose a nearer destination that is still outside R_evac. |
| Within half an hour of T_avail, or beyond it | **Stop looking for the far destination.** Choose the best sound shelter within reach and go to it now (section 11.3). |

In example D the projected total is 11.5 h, which is both above the 9 h limit and within half an hour of the 12 h deadline. The group should act at once and, at the next check, if the numbers have not improved, go to the nearest sound shelter.

### 11.3 The stop conditions

Stop and take the best nearby shelter if:

1. the shelter-now time has come;
2. the route is blocked, and no clear alternative is within reach;
3. the group is exhausted, or one or more people cannot continue and cannot be carried;
4. the weather turns dangerous (storm, deep cold);
5. the head count is wrong and a person cannot be found within a short search;
6. a flash is seen or a blast is heard, in which case chapter 2 is the instruction (turn away, cover, count) and the march waits;
7. the authority says to stop.

The best nearby shelter, in order (the room rules are in chapter 4):

1. a strongly built building with an interior room away from glass, on the lowest floor, with the group inside;
2. any building, in the interior, away from windows;
3. a ditch, a hollow or the lee of a bank or a heavy wall, with everyone low and the face covered, as a last resort (chapter 2, section 3).

Stay in cover for the count and for the time chapter 2 sets after the last blast, and then count the group again before any more moving.

### 11.4 At the destination

Count (roll-call) and send word back that the group has arrived. Put the slow and the cold inside first with water, warmth and food (A01 chapters 2, 4, 5, 6). Make the shelter room ready (chapter 2, section 11.3). Keep a radio on and log messages with the time (chapter 3). Everyone is in the room by the shelter-now time and stays until the all-clear. Do not go back until the authority says it is safe or, with no authority, until the time chapter 2 sets has passed and fire, wires and structure have been checked (chapters 2 and 5); go back in small parties with a plan and a lookout.

## 12. What NOT to do

1. Do not start a march that fails the sum. Staying in a good room is a plan, not a failure.
2. Do not keep the book's speeds and t0 once a drill has given you your own.
3. Do not plan at the average speed; plan at the slowest member's, and count the rests.
4. Do not leave late "to see what happens". Each hour lost is an hour of travel lost.
5. Do not walk toward the predicted point, follow a fireball, or choose a destination just outside the line or with no shelter.
6. Do not leave anyone alone, and do not move a seriously ill or injured person without a trained person's advice unless staying is more dangerous.
7. Do not enter a jam, crowd, flood, smoke or fire, or be on a bridge, in a tunnel or on open ground at the predicted time if you can avoid it.
8. Do not look at the flash or watch for it. Turn away at once.
9. Do not run an engine, stove or brazier inside a closed shelter (A01 chapter 6; A05 chapter 5).
10. Do not go back early to fetch something, and do not spread an unchecked warning (chapter 3).
11. Do not rely on window tape or film in the destination room (chapter 2, section 11.3).

## 13. Failure modes

| What goes wrong | What to do |
|---|---|
| Arrival late: t0 and speed were assumed, no progress check | Run the check early and hourly (section 10.2). Drill (section 6). |
| Group strung out, a child lost: no pairs, no sweeper | Stop everyone, re-count, search in pairs with a time limit. Do not go on until the numbers agree. |
| Jam does not move | Leave the vehicle, take side routes, send the slowest by cart. |
| Route blocked ahead | Use the second route, or shelter if the time has gone. |
| U grows or the time moves earlier | Re-run the sum with the new U and the earliest plausible time. If it fails, go to the nearest sound shelter. |
| A person cannot go on | Shelter with a helper at the nearest sound building; the rest go on only if the sum says so and the plan was written. |
| Arrival with no room | Use destination B; split across several buildings. |
| Flash on the road | Chapter 2, sections 3 and 4, then shelter. |
## 14. Quick-reference card (print on one page)

**EVACUATION: GO OR STAY**

**Seconds or minutes? No march.** Turn away, get to the interior room, count (chapter 2).

**Warned? Write:** who, when, the predicted time, the place or corridor, U (km), the size, what the authority says. **Follow the authority.**

**The sum**
- R_evac = R_zone + U (km)
- T_need = t0 + R_evac ÷ s (h), at the speed of the SLOWEST person, rests included
- It works only if T_need is at most 3/4 of the time left.
- Farthest you can plan for: R_max = s × (0.75 × T_left − t0)

**Quick table, t0 = 1.5 h (km you can plan for)**
| Time left | Walk 3 km/h | Walk 5 km/h | Cart 10 km/h |
|---|---|---|---|
| 2 h | 0 | 0 | 0 |
| 4 h | 4.5 | 7.5 | 15 |
| 6 h | 9 | 15 | 30 |
| 12 h | 22.5 | 37.5 | 75 |
| 24 h | 49.5 | 82.5 | 165 |
Every hour cut from t0 adds one hour of travel: +3, +5 or +10 km. Drilled (t0 = 0.5 h) gives walk 3 km/h: 3 km at 2 h, 7.5 km at 4 h.

**Does not pass? STAY** in the best interior room (chapter 4). A good room beats a march that cannot finish.

**Go: before leaving**
1. Destination outside R_evac, with sound shelter and water. A and B.
2. Two routes, walked. Waypoints with times.
3. Slowest on the fastest transport. Written plan for any split.
4. List of names in two copies. Pairs. Roles: leader, navigator, sweeper, timekeeper, medic.
5. Water, food, warm layer, shoes, torch, whistle, medicines, radio.
6. Gas off, stove out, doors shut.

**On the road**
- Count at the start, at every halt, at every junction, on arrival.
- Hourly: speed so far, time to go. If the projected total is over 3/4 of the time left, act (lighten, transport, nearer goal). If within 30 min of the deadline, shelter now.
- Shelter-now time: no later than 30 min before the earliest plausible time.
- Flash: turn away, drop, cover head, count (chapter 2).

**Never:** walk toward the point; leave anyone alone; join a jam; be on a bridge or open ground at the time; run an engine indoors; go back early.

## 15. Sources and verification notes

### 15.1 What was read

No web page was read and no lookup was made. Nothing was added to `registers/SOURCE-CACHE.md`. The chapter extends `development/C06/C06-ch2-20261203T203600Z-warning-time-evacuation-budget-and-fireball-sighting-records.md` (its sections 2, 4, 9, 11 and 12), and agrees with chapter 2 of this volume (section 11.2 there). The draft's own sources (Wikipedia's list of predicted impacts, the NASA/JPL Torino Scale page and a NASA/JPL page on 2008 TC3) were not re-read.

### 15.2 Arithmetic

Re-run in `manuscript/C06/calc/ch06_calc.py` (output `ch06_calc.out.txt`): Table 2 (T2), example A (T3), Table 3 (T4), examples B, C, D (T6, T9, T16), rests (T8), the shuttle (T12), pack weight (T14), water (T15). The earlier draft's tables match. Table 3 and examples B, D and E are new. No independent re-run.

### 15.3 Safety-critical items for the verifier, first

1. **All speeds** (section 3.3): assumed; replace by drill; an emergency-management planner should check them.
2. **t0 = 1.5 h and the drilled 0.5 h** (sections 3.5, 6): assumed; the drill pass marks are a judgment.
3. **The 25 percent margin** (section 3.2): judgment from the earlier draft; may be too small for children, snow or night.
4. **Shelter-now time, 30 minutes before** (section 11.1): judgment; it must agree with chapter 2 (15 to 30 minutes) and depends on timing accuracy (chapter 3).
5. **The "stay" rule for small objects and for under two hours** (section 2): judgment from Table 3 and chapter 2's reasoning that glass is the main injury from a small airburst; needs a blast-effects or emergency-management specialist.
6. **Cold limit, about -20 C** (section 8): assumed; A01 chapter 4 must set it.
7. **Pack weight, one-tenth of body mass; water, 3 L a day** (section 8): assumed; A01 chapter 2 governs water and must be reconciled with chapter 2 of this volume.
8. **Moving a seriously ill person** (section 7): precaution only; needs a medical reviewer.

### 15.4 Other unverified items

The loaded cart speed (6 km/h), loading time and return speed in example C and script T12; the whistle code and door marking; the 5 to 10 km destination margin; the 7.4 h median warning (tertiary list, chapter 3); the right-angle-to-the-corridor idea (geometry, untested). Flood and surge evacuation is left to C09.

### 15.5 Not done

No specialist review, no drill or field test, no print proof, no figure drawn, no reading of an emergency-management source on evacuation speeds or the harm evacuation does. Chapters 3, 4, 5, 7, 8, 10, 11 and 12 were not yet written, so the numbers cited for them are the planned ones; the planning card, household register of needs, roll-call sheet and drill score sheet are listed for chapter 12 and do not yet exist.

## 16. Cross-references

C06: chapter 2 (immediate response; sections 3, 4, 11), chapter 3 (warning, corridor, the clock), chapter 4 (blast, zones, rooms), chapter 5 (fire), chapter 7 (coastal wave), chapter 11 (go-bag), chapter 12 (planning card, roll-call, register, drill sheet). A01 chapters 1 to 9, 11, 12; A02 (Vol 2) chapter 5; A03 chapter 12; A05 chapters 5, 11, 12; A07 chapters 2 to 5; A08 (Vol 8) chapters 1, 4; A09 chapter 1. B11 (cities). C01 chapter 1 (time, distance, shielding logic). C09 (flood evacuation). C13 (several catastrophes at once).

## 17. Figures (descriptions for the illustrator; no files yet)

1. **The evacuation budget bar.** A long bar for the time available with its last quarter shaded as margin; below it bars for T_need (small block for t0, long block for travel) for walking with children, walking, and cart. Bars that enter the margin are red.
2. **The route and stop-point map.** Plan view: predicted point, circles for R_zone and R_evac, two routes with timed waypoints, a destination building outside R_evac, a shelter-now point on each route, bridges and low ground marked.
3. **The order of march.** A column: leader and navigator in front, slowest with helpers close behind, strong at the sides, sweeper last; pairs holding hands.
4. **The drill timeline.** A line from zero to "last person through the gate" with the five parts of t0 as blocks.
