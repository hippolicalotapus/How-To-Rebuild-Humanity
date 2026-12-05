# C01 Chapter 4: Shelter and shielding: choosing, improving and building it, and living in it

Volume C01 Chapter 4: Shelter and shielding: choosing, improving and building it, and living in it. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. Nothing in this chapter has been built, loaded, measured with a meter or lived in. The arithmetic was re-run in code (`manuscript/C01/calc/ch04_calc.py`, output in `ch04_calc.out.txt`). Every number that was not checked against a page read in this run is marked `[UNVERIFIED]`. No new web lookup was made for this chapter; the shielding figures come from the two source sets carried in the earlier draft and the source cache. This volume covers protection, detection, decontamination, treatment and recovery only. It does not describe how any weapon works.

## Purpose and when to use this chapter

Fallout gives off penetrating radiation (gamma rays, chapter 1). The only things that stop it are **distance** and **weight of material between you and the dust**. This chapter tells you how to pick the best place within reach, how much material is enough, how to put it there without bringing a roof down on your own head, and how to live in the result for up to two weeks without suffocating, freezing, cooking or running out of water.

Use it in three situations:

1. **You have hours or days of warning** (or fallout has not yet reached you, chapter 2). Do sections 2 to 6 now.
2. **You are already shut in** and have time and strength to improve the place (hours 6 to 48 are the best use of effort, chapter 3).
3. **Before any event**, to plan and stock a shelter (sections 6, 10 and 12).

If dust is falling now and you are outside, do chapter 2 first. This chapter does not replace its first-hour list.

## Triggers and warning signs

- A flash, a warning, or reports of a burst or a plant release: chapter 2 sets the clock, then come here.
- You are sheltering in a place with a window, a thin roof, or an upper floor: improve it (section 5).
- The inside reading is more than about a tenth of the outside reading, or you can see daylight through the walls or roof (section 8).
- The roof or floor sags, cracks or drops dust (section 9: leave that room).
- Air feels stuffy, heavy or hot, or people are getting headaches and drowsy: ventilation problem (section 7.1).

## Safety warnings first

1. **A collapsing roof or floor kills faster than fallout.** Earth weighs about 1.4 tonnes per m² for every 0.9 m of depth (14 kN/m²); ordinary floors and roofs are not built for it `[UNVERIFIED: ordinary design loads are a few kN/m², from memory; A06 ch 1 gives the method]`. **Never pile earth, water, bags or books on an ordinary floor or roof** without the check in section 6.4. Put weight on the ground (basement slab, trench floor) or carry it to the ground on props.
2. **Never sit or work in a trench deeper than your waist that is not shored or sloped** in loose, sandy, wet or thawing soil. Keep spoil at least 0.6 m from the edge `[UNVERIFIED]`. Never dig alone.
3. **A sealed room runs out of air in hours** (section 7.1). Seal only while dust is falling, then ventilate. **No flame, stove, lamp, candle or engine in a sealed shelter:** carbon monoxide kills quietly (A01 ch 6; A05 ch 5). Use electric torches.
4. **Thick is not the same as safe.** The tables are for an ideal slab; real shelters give less (section 3.4). Print the cautious figure, keep a step of margin, and measure if you can (section 8).
5. **These numbers are not a safe-dose promise.** They tell you which plan is better. Whether a stay is survivable depends on the outside rate and a dose limit this book does not give (chapter 3, section 7.1).
6. **Where official instructions or a trained person are available, follow them** when they differ from this chapter.

## 1. Four ideas in plain words

**Protection factor (PF).** PF is the rate in the open divided by the rate where you sit. PF 10 means a tenth of the open-air rate; PF 100 a hundredth. Dose inside = dose outside ÷ PF (chapter 3).

**Half-value layer (HVL).** One half-value layer of a material is the thickness that cuts the rate in half. Two layers cut it to a quarter, three to an eighth, ten to about a thousandth. In sums: **PF = 2 raised to the power (thickness ÷ HVL)**, and **thickness = HVL × log₂(PF)**. About 3.3 layers give PF 10, about 6.6 give PF 100, and about 10 give PF 1,000. Layers of different materials add: count the layers in each and add them.

**Why the roof counts.** The dust lies on the ground and on your roof. Every direction from which dust can see you is a direction that needs mass. A deep wall with a thin roof is a poor shelter. Radiation also bends around edges and bounces off air and ground above and beside the shelter (called **skyshine** or scatter): that is why a thick slab sum overstates real protection and why the roof side and the openings need extra.

**Distance helps too, but less than mass.** Going from the top floor to the basement adds both mass (floors above) and distance from the roof dust. Being in the middle of a large room, away from the walls nearest the outside ground, is better than sitting against a thin wall.

## 2. Ranking the places within reach

The order is the writer's ranking from the principle of section 1 (mass overhead and all round, distance from roof and ground dust). Only the basement figures in row 3 come from a source (section 17); no other PF is given for a building `[UNVERIFIED ranking]`.

| Rank | Place | Why | What to do |
|---|---|---|---|
| 1 | Underground room under earth (covered trench, root cellar, buried culvert) | Mass overhead and all round | Check roof and ventilation (sections 6, 7) |
| 2 | Deep basement corner with earth outside two walls, away from windows and stair | Earth on two sides; floors above | Add mass to the above-ground wall band and stair (section 5) |
| 3 | Ordinary basement: one published example gives about **PF 10**, and about PF 100 with 0.46 m (18 in) of earth added on walls and windows (OTA, as carried in D1) | Roof is a wooden floor | Section 5 |
| 4 | Core of a large masonry or concrete building (stair or lift shaft, inner corridor), middle floors, away from outside walls and roof | Many floors above and below | Cover openings; stay in the core |
| 5 | Windowless inner room of a brick or stone house, ground floor | Walls round, thin roof | Mass on the floor against the walls (not overhead) |
| 6 | Light wooden house | Very little mass | Leave for a better place if reachable in time |
| 7 | Vehicle, open ground | Almost none | Last resort (chapter 2, section 5.3) |

**Decision rule.** If a better place can be reached **before dust arrives and without crossing dust**, go. Public guidance says 10 minutes or more may pass before fallout begins to arrive (US Ready.gov, read 2026-12-04, as recorded in chapter 2). If dust is already falling, stay where you are and improve it. Moving through falling dust costs more dose than most improvements save (chapter 2, section 10).

**Ground floor or basement?** Basement, always, if it is not flooded and has a way out that dust cannot block. Every metre below ground adds earth on the sides and distance from the roof dust.

**Where in the room?** The middle of the lowest room is not always best. In a basement, the best spot is a corner where the floor outside is highest (earth against both walls), furthest from the stair and from any window or vent. In a room with a heavy floor above, the best spot is under the part of the floor with the most above it (a room above, not an open stairwell).

## 3. How much material: thickness for a chosen protection factor

### 3.1 The two source sets, side by side

Two sources read on 2026-12-04 give half-value layers that differ by a factor of about **1.6** (correction register item C-C01-1). **T6 note, 2026-12-05 (V-T6-04):** Kearny, Nuclear War Survival Skills (1987), ch 1, gives about 9 cm of packed earth and 6.1 cm of concrete per halving, which agrees with the thin Set A (8.4 and 5.6 cm), not the thick Set B. The thick set stays the planning figure because it is the safer one; the primary reports behind Set B were not read, so the conflict is narrowed, not closed:

- **Set A: US Army FM 8-10-7, Appendix B, Table B-1** (the "thin" set, read in full by the earlier draft). Half-value layers: steel 1.8 cm, brick 5.0, concrete 5.6, earth 8.4, water 12.2, wood 22.4. The Health Physics Society answer Q14423 (2022) quotes the same brick, concrete, earth and wood figures. An older text read by the verifier task (Kearny, *Nuclear War Survival Skills*, 1987 edition, first part only; source cache entry) gives packed earth about 9 cm and concrete about 6.1 cm, which agrees with this set.
- **Set B: US Office of Technology Assessment, *The Effects of Nuclear War*, chapter III** (the "thick" set). It gives the thickness that cuts the dose to a tenth: steel 3.7 in, concrete 12 in, earth 18 in, water 26 in, wood 50 in. Divided by 3.32 this implies half-value layers of steel 2.8, concrete 9.2, earth 13.8, water 19.9 and wood 38.2 cm.

Both may be right for different radiation energies or definitions; the reader of this chapter has not seen the working behind either `[UNVERIFIED]`. A third check that bears on it: FM 8-10-7 itself lists a **closed shelter with 91 cm of earth cover at a residual transmission of 0.005**, which is PF about **200**. The slab formula with Set A gives PF 1,825 for 91 cm (nine times more than the manual's own shelter figure). The slab formula with Set B gives PF **98**, about half of it. So Set A's slab sum overstates what a real shelter achieves by roughly an order of magnitude, and Set B's slab sum lands below the manual's figure, on the safe side `[UNVERIFIED reading of one table]`.

### 3.2 The cautious figure: what this book prints for planning

> **Plan with Set B (the thicker figures, Table 1). Then do not plan above PF 100 for any improvised shelter unless you have measured it (section 8).**

The cap of 100 is the writer's rule `[UNVERIFIED]`: it is about half the manual's own closed-shelter figure, to allow for gaps, scatter and builders' error. If you build more than Table 1 says for PF 100, take the extra as margin, not as a higher PF.

**Table 1. Thickness for a chosen PF: the cautious figure (Set B, cm).** Print this one on the card.

| PF wanted | Layers (HVL) | Steel | Concrete | Earth | Water | Wood |
|---|---|---|---|---|---|---|
| 2 | 1.0 | 2.8 | 9.2 | 14 | 20 | 38 |
| 10 | 3.3 | 9.4 | 30.5 | 46 | 66 | 127 |
| 100 | 6.6 | 18.8 | 61 | 91 | 132 | 254 |
| 1,000 | 10 | 28.2 | 91 | 137 | 198 | 381 |

Brick has no value in Set B. Planning figure: treat brick as slightly poorer than concrete, **8 cm per layer** (Set A's 5.0 scaled by 1.6, the writer's step `[UNVERIFIED]`): PF 10 needs about 27 cm, PF 100 about 53 cm.

**Table 2. The same, the thin figure (Set A, cm).** Given so the reader can see the gap. **Do not plan from this table.**

| PF wanted | Steel | Brick | Concrete | Earth | Water | Wood |
|---|---|---|---|---|---|---|
| 10 | 6.0 | 16.6 | 18.6 | 27.9 | 40.5 | 74.4 |
| 100 | 12.0 | 33.2 | 37.2 | 55.8 | 81.1 | 148.8 |
| 1,000 | 17.9 | 49.8 | 55.8 | 83.7 | 121.6 | 223.2 |

**Rule of thumb you can remember:** to get from nothing to PF 10 takes about **half a metre of packed earth**; each further **46 cm of earth** (a bit more than a forearm) multiplies the protection by 10 on paper, but stop counting at PF 100 (about 0.9 m of earth) without a measurement. Concrete is one third as thick (30 cm per ten), water one and a half times as thick, wood nearly three times as thick.

### 3.3 Mixed layers and other materials

Count layers in each material and add. Example, Set B: 20 cm concrete (2.2 layers) plus 30 cm earth (2.2) is 4.4 layers, **PF about 20** (Set A would say about 140). Use Set B.

- **Packed earth:** 1,602 kg/m³ (100 lb/ft³, OTA as carried in D1); wet earth about 1,900 `[UNVERIFIED]`. Earth in sacks packs worse: add about 20 % to bag counts `[UNVERIFIED]`.
- **Water:** a full 200 L drum is about 0.57 m through, **about 2.9 layers (PF 7) on Set B** per row. Useful because you must store it anyway, but a row is about 7.8 kN/m² on the floor under it (script): basement slab or ground only.
- **Wood, books, stored goods:** count as wood (38 cm per layer on Set B). **A full bookcase 30 cm deep is under one layer.** Sacks of grain or beans are probably better but unmeasured `[UNVERIFIED]`.
- **Steel** is compact (9.4 cm for PF 10) but rarely at hand. **Air, glass, curtains, plywood and thin walls count as nothing.**

### 3.4 What the slab sum cannot tell you

The tables describe a flat, uniform wall with no gaps. Real shelters have: openings (one can set the PF of the whole room); scatter over and around the roof edge, which reduces PF most for thin roofs and small shelters `[UNVERIFIED size]`; people sitting near edges and openings; dust carried in on shoes and clothes (chapter 2, section 5.1; chapter 6); rushed building, with gaps and thin corners (add a tenth to thickness `[UNVERIFIED]`); and no measurement of your shelter (section 8).

The honest statement is: *"By the cautious table this is about PF [x]. It might be better, if the thin set is right. It is probably not better than PF 100."*

## 4. Gaps, doors, baffles and the roof edge

**Openings first.** A shelter that is thick everywhere except one opening is a shelter with that opening's PF.

1. **Windows.** Cover the whole opening with mass: bags, bricks, boxes of earth, a stack of water containers. Build the stack **at least 0.6 m wider and higher than the opening on every side**, so that rays coming in at a slant also pass through mass. Where the opening faces a lower yard, cover the window well too. Boards or sheet over the glass only stop dust, not radiation.
2. **Doors and the stair.** A straight entrance is a straight path for radiation. Build a **baffle**: a wall of mass in front of the entrance, or an entrance with two right-angle turns, so that no straight line runs from outside to the people inside. For a basement stair, stack bags or water drums across the stair so that one must climb over or round them, leaving a gap only wide enough for one person to pass. A curtain does nothing. The door in the baffle is closed with a heavy board or mass after the last person is in.
3. **Pipes and ducts** through a wall: pack with earth, mortar, or tightly rolled cloth, and put a bag across them inside.
4. **Roof or ceiling.** The roof (or the floor above, for a basement) needs mass by the same table. In a basement, the best cheap addition is to support mass (water drums, filled bags) **on props or on a separate platform standing on the basement slab under the ceiling**, not on the floor above (section 5, step 4).
5. **The roof edge and above-ground wall.** The part of a basement wall that stands above ground level is the weak band: dust lies on the ground against it. Raise earth or bags **against it up to at least the height of the ceiling**, and as thick as you can make it (section 5, step 2). The rays from the ground outside come in at a low angle through this band.

## 5. Improving a basement or inner room in hours

Use when dust has not yet fallen, or when you are sealed in with days to work. Most protection per hour first `[UNVERIFIED ordering]`.

**Pick the shelter corner:** earth highest outside, furthest from stair and openings, solid floor above. Allow about 1.5 m² of floor per person for two weeks (6 people, 9 m²) `[UNVERIFIED]`.

1. **Move the stores in:** water, food, bucket latrine, clothes, torches, log book (A01 ch 1, ch 2). Put water against the walls nearest the outside.
2. **Wall band above ground.** Fill bags with earth, stack like brickwork with joints offset, tamp. A wall 0.45 m thick takes **30 bags per m² of face** (about 720 kg per m²); add 20 % for loose packing (script). A band 3 m wide and 2 m high is about 180 bags and 4.3 tonnes. Before dust falls, **pile loose earth against the outside of the wall** up to the sill height or higher: no bags needed.
3. **Windows and the stair baffle** (section 4), stacked to head height.
4. **Overhead mass** is the hardest and most dangerous. Best: a roof of heavy table, door or planks **on posts standing on the basement slab**, in the shelter corner only, sized by section 6.4. Next: no overhead mass; put mass against the walls and across the corner and sit in the corner under the floor above. Never load the floor above without a calculation; if you must, prop under the joists from the basement on a firm base at 1 m or less each way `[UNVERIFIED]` and load in layers (section 6.4).
5. **Stack height.** Base at least half the stack's height `[UNVERIFIED]`; a tall thin stack falls on people.
6. **Close vents** but keep one inlet and one outlet that open (section 7.1).
7. **Lie low,** below the top of the mass wall. Put children, pregnant people and the sick in the best spot (chapter 8; `[UNVERIFIED]`).

**House with no basement.** Use an inner ground-floor room with no outside wall (bathroom, under the stair). Pile mass **on the floor against the walls** (full water containers, heavy furniture, bags) to at least 1 m. Put heavy tables over sleepers but **no mass on the tables** unless the floor is checked. A light wooden house gives little: go to a better place if you can (section 2).

## 6. A shelter dug in the ground: trench and earth-covered shelter

Use when there is no basement or the building is poor and you have **hours and several people to dig**. Best protection per hour of work, and the most dangerous to build.

### 6.1 Site

Dry higher ground, not a gully, low spot or stream bed; clear of trees, power lines and buildings that could fall in (their own height away). Firm clay or loam stands; sand, gravel and wet soil slump, so shore them. **Frozen ground** (central Alberta winter) cannot be dug fast by hand: dig and cover before freeze-up, stockpile loose earth, or use a basement and mass above ground. Never thaw ground with a fire in or near a shelter. Dig a drain ditch round the top and a sump at the low point.

### 6.2 The open trench (last resort)

An open trench cuts the dose to about 20 to 30 % of the open value (**PF about 3 to 5**) per FM 8-10-7 as recorded in D1 `[UNVERIFIED, table not reopened]`. Dust drifts in and settles on you, so it needs a roof to count as a fallout shelter. Size: **0.9 m wide, 1.2 m deep, 0.8 m of length per person** (0.86 m³, about 1.4 tonnes of soil each; 5 m for six people, 8 tonnes). Throw spoil to one side; leave a bench to sit on.

### 6.3 The covered trench

1. Dig as above, with a **stepped or L-shaped entrance** at one end and a **second hatch** at the other that is never earthed over.
2. **Shore** loose walls with upright planks held by cross-struts every 1 m.
3. **Roof beams** across the trench (section 6.4), 0.2 to 0.4 m apart, resting on **sills** laid along the edge, not on the trench wall, with at least 0.3 m of bearing beyond the edge.
4. **Boards or doors** over the beams, then **plastic sheet** to keep out soil and water.
5. **Earth** 0.6 to 0.9 m deep in layers, mounded to shed rain. On the cautious set 0.9 m gives about PF 93 on paper and 0.6 m about PF 20 (script). A roof 1.4 m by 5.2 m at 0.6 m depth takes 4.4 m³ (about 290 bags).
6. **Vent pipes** with bends and screens (section 7.1); a **baffle** at the entrance (section 4).
7. **Mark the mound** so nobody drives or stacks weight on it.

### 6.4 The roof-load check: do it before you pile anything on

**What you must know.** The weight of earth per square metre of roof (Table 3), the span of each beam, and the strength of each beam. The strength of a beam depends on its wood, size, span and spacing, and is worked out by the beam method in A06 ch 1. **This chapter does not give beam sizes**, because no tested table was available. It gives the load, the checks, and the rules for what to do when the method is not available.

**Table 3. Earth weight on a roof (1,602 kg/m³ dry; wet earth about 18 % more).**

| Depth of earth (m) | Weight (kg per m²) | Load (kN per m²) | Wet earth, about (kN per m²) |
|---|---|---|---|
| 0.1 | 160 | 1.6 | 1.9 |
| 0.3 | 481 | 4.7 | 5.6 |
| 0.45 | 721 | 7.1 | 8.4 |
| 0.6 | 961 | 9.4 | 11.2 |
| 0.9 | 1,442 | 14.1 | 16.8 |
| 1.2 | 1,922 | 18.9 | 22.4 |

(The earlier draft's 1,458 kg/m² for 0.91 m and 1,922 kg/m² for 1.2 m are the same sums to rounding.)

**Load on one beam.** Load on one beam per metre of its length = load per m² × spacing between beams. Example: 0.9 m of earth (14.1 kN/m²) on logs 0.3 m apart is **4.2 kN per metre of log**, about 430 kg per metre of length. A 2 m clear span carries about 8.5 kN (about 0.87 tonne) on each log. Load per prop on a 1 m × 1 m grid with 0.6 m of earth is 9.4 kN (about 1 tonne); with 0.9 m of earth, 14 kN (about 1.4 tonnes).

**What to do.**

1. **Method available (A06 ch 1):** size beams and posts for Table 3 (wet value if rain or snow is possible) with that chapter's safety factor. Snow, vehicles and people on the mound add load (A06 ch 1, ch 3).
2. **Method not available:** short spans (**not over 1.2 m clear** `[UNVERIFIED]`), the largest timber you have, 0.2 m apart, boards in two crossed layers, a **post under the middle of each beam** on a flat stone or plank, and no more than **0.6 m** of earth `[UNVERIFIED]`: PF about 20 on paper.
3. **Always load in stages of 10 cm** (1.6 kN/m² each). After each, stretch a cord across the roof and measure mid-span sag with a ruler; write it down. **Stop and prop, or take a layer off, if the sag keeps growing an hour after loading, a beam cracks or groans, or sag exceeds 1/100 of the span `[UNVERIFIED limit]`.**
4. **An existing floor or roof** has unknown strength. **Treat more than about 1 kN/m² of added load (6 cm of earth) as unsafe** `[UNVERIFIED]` unless checked by A06 ch 1 or carried on props to the ground.
5. **Load from outside; nobody under the roof while loading.** Check daily for the first week and after rain, snow or thaw: sag, cracks, wet patches, falling dust.

## 7. Living in it for two weeks

Daily routines are in chapter 2 (sections 8 and 9); this section adds what depends on the shelter.

### 7.1 Air without drawing in dust

An adult at rest breathes out about 20 litres of carbon dioxide an hour and uses about as much oxygen (assumed `[UNVERIFIED]`). Six people in a sealed 29 m³ room (3 × 4 × 2.4 m) reach **1 % carbon dioxide in about 2.4 hours** and lose 3 points of oxygen in about 7 hours (script). One percent brings headache and drowsiness `[UNVERIFIED threshold]`. Holding carbon dioxide to 0.5 % takes **about 4 m³ of fresh air an hour per person** (about 1.2 L/s; for six, about 26 m³/h, nearly one air change an hour here) `[UNVERIFIED target]`.

1. **Seal only while dust is falling** (the first hours, chapter 2). Do not stay sealed for more than a few hours.
2. **Then open one low inlet and one high outlet,** far apart and away from the entrance. Warm air rises out of the high one and draws air in by the low one. Test airflow with a thread or feather, never a flame.
3. **Keep dust out:** build each vent as a pipe or box with **two right-angle bends** and a downward-facing hood; hang damp, closely woven cloth across the inlet and change it every few hours with gloves into a lidded bucket, then wash hands (chapter 6). Cloth cuts airflow, so make the opening larger.
4. **If outside dust is heavy, close the inlet** until the wind shifts or the dust settles, and watch the room: headache, yawning, drowsiness or breathlessness at rest mean open up.
5. **Carbon monoxide.** Nothing burns inside. Keep every engine and fire away from the inlet and downwind of it (A01 ch 6; A05 ch 5). A published hand-operated ventilation pump design exists (Kearny, 1987); it was not read for this chapter `[UNVERIFIED lead for ch 11]`.

### 7.2 Heat and cold

**Heat:** each person gives off about 100 W `[UNVERIFIED]`. Earth round a basement or trench soaks up much of it; a pit under a steel roof in sun does not. Open the ventilation first, drink more (A01 ch 2), strip down, rest in the coolest low spot. **Heat can force you out before radiation does** (chapter 2, section 10.3). **Cold:** insulate the floor (planks, cardboard, folded blankets), share warmth, wear everything, keep dry, and keep vents no larger than section 7.1 needs (A01 ch 4). Wipe condensation; keep wet clothes out of the sleeping area.

### 7.3 Water, waste, light and order

- **Water:** 4 L per person per day (chapter 3, planning figure; A01 ch 2): **336 L for six people for 14 days.** Closed containers, against the outside walls where the mass helps; keep it from freezing (chapter 7).
- **Latrine:** lidded bucket with a bag in the corner furthest from sleepers and nearest the outlet, with a screen; cover each use with ash, soil or sawdust; tie off bags into a lidded container; wash hands (A03 ch 1, ch 5). Do not empty buckets outside in the first days; combine it with a needed trip (chapter 3, section 8). About one bucket per 5 to 10 people `[UNVERIFIED]`.
- **Light:** torches and headlamps (A05 ch 9). **No flame.**
- **Order:** children, pregnant people, the sick and the old in the best-shielded spot (chapter 8, `[UNVERIFIED]`); fit adults nearest the entrance, who take the trips. Post a written plan: seats and beds, log and clock, vent check every 2 hours, water, latrine, daily roof check, trip rota. Give frightened people jobs (A03 ch 12; A08 ch 1). Screen off a sick person on the ventilated side (A03 ch 4).

## 8. Testing the shelter

### 8.1 Without a meter

These tests find openings and thin places, the commonest failures. They give no PF.

1. **Light test.** Lamps off: any light reaching the inside (window, door gap, hole in the mound, roof crack) marks a path radiation can take. Seal it. Light is not a thickness test: gamma passes through what stops light.
2. **Line-of-sight test.** From each sleeping place, ask whether a straight line runs from the outside ground to your body through an opening without crossing mass. If so, baffle it.
3. **Thickness count.** Measure each wall, roof and band in cm, read PF from Table 1 for the **thinnest** part, take **one step down** for gaps and scatter `[UNVERIFIED margin]`, and **cap at 100**.
4. **Bag and sag check:** short, loose or burst bags; sag and cracks (section 6.4).

Log it as "PF computed, cautious set, no meter: about [x]". If PF is a guess, use a lower one; a guessed PF that is too high is the dangerous mistake (chapter 3).

### 8.2 With a meter

Check the meter first, and mind the **zero-reading warning** (chapter 5). Then:

1. Read at the **roof side**, **centre**, the **low corner where people sleep**, and beside each opening. The highest is the planning value.
2. Read **outside** at about 1 m above ground at about the same time (probe on a cable through a small opening, or a door held open briefly; cost in chapter 3, section 8.3). Rates fall with time, so an old outside reading is useless.
3. **PF = outside ÷ inside,** same unit, same moment. Two meters or ranges carry two calibration errors, combined as the square root of the sum of squares: ±15 % each gives PF 10 ÷ 0.05 = **200 ± 21 % (±42)** (script; D2 section 8.6).
4. Log it. **A measured PF replaces the computed one** and may exceed the cap for that spot, but is only as good as the meter.
5. If inside is **more than about a tenth** of outside and you expected PF 100, find the highest reading and fix that opening. If inside **rises** while outside falls, dust has got in (chapter 6).

## 9. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Inside rate higher than computed PF predicts | Opening, thin roof, scatter, dust inside | Find the highest reading, fix it; change clothes; damp-wipe (chapter 6) |
| Daylight through wall or roof | Gap or thin patch | Pack with earth; add a bag layer behind |
| Roof sags, creaks, cracks, drops dust | Overload or failing beam | **Leave that room now.** Unload from outside or prop; do not sit under it |
| Trench wall slumps | Loose soil, rain, load at the edge | Shore, move spoil back; leave if more than a trickle |
| Water in the shelter | Rain, melt, groundwater | Drain ditch, bail to sump, raise a platform; move if uncontrollable |
| Headache, yawning, drowsiness, breathlessness | Carbon dioxide, low oxygen | Open vents now; sleepers to the inlet |
| Dizziness, nausea, headache near a stove or engine | Possible carbon monoxide | **Everyone to fresh air at once;** put the fire out (A01 ch 6) |
| Heat, confusion | Heat | Vents, water, coolest place; leave at the cheapest time for dose (chapter 3) if no relief |
| Cold, wet bedding | Draught, condensation | Insulate floor, share warmth (A01 ch 4) |
| Bags burst, stack leans | Poor stacking, rot | Rebuild with a wider base; use rot-proof sacks |
| Quarrels about leaving | Fear, crowding | Show the log and trip costs (chapter 3, sections 7 and 8); agree the rule; record it (A08 ch 1) |

**If the shelter fails altogether** (roof down, flooded, fire, bad air): **life first.** Get out and go the shortest way to the next best place (a neighbour's basement, a masonry building, a covered trench), carrying only water, the log and what you wear, with the nose and mouth covered. Use the entry routine there (chapter 2, section 5.1) and log the time. A poor shelter you can live in beats a good one that kills you.

## 10. Materials, tools and substitutions

Spade or shovel (A04 ch 1; planks, pans or buckets will do). Sacks or bags of about 15 litres (assumed): feed sacks, pillowcases, boxes, buckets and crates of stones all work; woven plastic does not rot. Timber for props and roof (size by A06 ch 1), doors and planks. Plastic sheet or tarpaulin (roofing felt or thick bags opened out), overlapped and weighed down. Rope, tape, nails. Water containers, which are also mass (ground floor or basement only). Cloth for vent filters (A04 ch 4). Torches and batteries (A05 ch 9). A tape or marked stick. A meter, if there is one (chapter 5). Planning figure for digging firm soil: about 0.5 to 1 m³ per person-hour `[UNVERIFIED, assumed]`; bagging and stacking takes about as long again. Plan in tens of hours. Stores to hold in advance are in chapter 11.

## 11. Variants

- **Standard** (warning, basement, tools, people): section 5, roof check, ventilation, 14 days of water, PF about 100 on paper, measured if possible.
- **Resource-constrained** (no meter, few tools, light house): inner ground-floor room, mass on the floor against the walls, nothing overhead, plan on PF 10 to 20 and stay longer (chapter 3, section 7.3).
- **Emergency** (dust falling, poor place): shut up while dust falls, move to the lowest part, fix the biggest opening first, use whatever is heavy.
- **Last resort** (no building): covered trench (section 6); with no time, an open trench with doors or boards and earth on top only if it can bear it.
- **Winter, central Alberta:** stockpile loose earth and filled sacks before freeze-up; insulate under sleepers; keep water indoors. **Summer:** shade the mound; ventilation and water matter most.
- **Community shelter (before the event):** a roofed pit or tunnel with two exits, a ventilation shaft, water, latrine and stores, designed by A06 ch 1, ch 2 and ch 6 and A08 ch 4.

## 12. Preparation and maintenance

Choose, mark and measure the shelter place now and write the numbers on a card. Store clean sacks, tape, sheet, a spade, a tape measure, props of the right length, torches, water containers, a bucket with bags, a clock and a log book (chapter 11). Keep a heap of loose earth or sand under cover where frost will not lock it in. Each year check stored sacks and timber, damp, rodents and vents, and run a one-hour set-up drill. Keep Table 1 and the plan on one sheet on the shelter wall.

## 13. What NOT to do

1. Do not plan from Table 2 or treat a slab sum as a promise; do not lift the cap of PF 100 without a measurement.
2. Do not pile earth, water or books on an ordinary floor or roof without the load check; do not load a roof with people under it.
3. Do not work in an unsupported deep trench, or alone.
4. Do not light a flame, stove or engine in a closed shelter or near the vent inlet.
5. Do not stay sealed for days: ventilate once the dust has fallen.
6. Do not leave an opening uncovered because the wall is thick; glass, curtains, plywood and one layer of brick are not shielding.
7. Do not cross falling dust to reach a better shelter, or justify an early trip by a guessed high PF (chapter 3).

## 14. Quick-reference card

**Choose:** deep underground; basement corner with earth outside; middle of a big building. Never top floor, car or open.
**Layers:** each half-value layer halves the dose: PF 10 is 3.3 layers, PF 100 is 6.6.
**Plan with the thick table (cm), PF 10 / PF 100:** earth 46 / 91; concrete 30 / 61; water 66 / 132; wood 127 / 254; steel 9 / 19. **Cap: PF 100** unless measured; take one step down for gaps.
**Cover:** windows 0.6 m beyond the opening all round; baffle door and stair; roof side first.
**Earth weighs** 4.7 kN/m² per 0.3 m, 14.1 at 0.9 m (about 1.4 tonnes per m²). Check the roof first; load in 10 cm layers; measure the sag.
**Air:** seal only while dust falls; then low inlet, high outlet, about 4 m³ per hour per person; no flames.
**Water:** 4 L per person per day; 336 L for six people for 14 days.
**Test:** light and line-of-sight tests, thickness count; with a meter PF = outside ÷ inside at the same moment.
**If the roof sags or the air turns bad: leave that room.**

## 15. Cross-references

C01 ch 1 (exposure routes), ch 2 (first hour, entry routine, trips, when to move), ch 3 (decay, dose, exit time), ch 5 (meters, measuring PF), ch 6 (dust inside), ch 7 (water and food), ch 8 (children, pregnancy, the sick), ch 11 (stores), ch 12 (cards). A01 ch 1 to 4 and ch 6; A03 ch 1, ch 4, ch 5 and ch 12; A04 ch 1 and ch 4; A05 ch 5 and ch 9; A06 ch 1, ch 2, ch 3 and ch 6; A07 ch 1 and ch 4; A08 ch 1 and ch 4. C03 (nothing here needs electronics); C07 (a cold year).

## 16. Figure list (plain descriptions an illustrator can draw)

1. **Best and worst places.** Cross-section of a house with basement, a block of flats and a covered trench, numbered 1 to 7 as in section 2, dust on roofs and ground.
2. **Half-value layers stacked.** Slabs labelled 1, 2, 3, 3.3 (PF 10), 6.6 (PF 100), 10 (PF 1,000), with earth thickness in cm beside each (cautious scale).
3. **Two source sets.** Bars of earth thickness for PF 10 and PF 100: thin 28 and 56 cm, thick 46 and 91 cm; thick marked "plan with this".
4. **Baffled entrance.** Plan view: mass wall before the door, double turn, dotted straight line from outside blocked.
5. **Basement upgrade.** Cut-away: bags outside and inside the above-ground wall band, stacked window, stair baffle, corner platform on posts standing on the slab.
6. **Covered trench.** Cross-section and long section: shoring, sills, beams, boards, sheet, mound, stepped entrance, two bent vent pipes, second exit.
7. **Roof props and sag check.** Beam on a mid-span post with a plank base, load arrows, a stick and cord measuring sag.
8. **Ventilation path.** Low inlet with bend, hood and damp cloth; high outlet; warm air rising; dust arrow stopped.
9. **Window cover.** Elevation with the stack 0.6 m beyond the opening on each side.

## 17. Sources

Read in earlier runs and carried here (the page text was not reread in this run): US Army FM 8-10-7 Appendix B, Tables B-1 and B-2 (http://www3.med.unipmn.it/did/will/MCR/appendb.htm); Health Physics Society Ask the Experts Q14423, 2022 (https://hps.org/publicinformation/ate/q14423/); US Office of Technology Assessment, *The Effects of Nuclear War*, chapter III (https://www.atomicarchive.com/resources/documents/effects/ota/chapter-3-2-2.html); source cache entry of 2026-12-04 for Kearny, *Nuclear War Survival Skills*, 1987 edition, first part only; US Ready.gov "Radiation Emergencies" (2024-06-14) as recorded in chapter 2; chapter 5 and D2 section 8.6 for PF uncertainty.

## 18. Verification notes

**Safety-critical numbers, first.**

1. **Thicknesses for a chosen PF** (Tables 1 and 2): arithmetic re-run in `ch04_calc.py`; the half-value layers behind them were not reread and are secondary. The two sets disagree by 1.6 (C-C01-1, unresolved) `[UNVERIFIED]`.
2. **Cap of PF 100, one-step-down and add-a-tenth margins:** the writer's rules, resting on one table entry (the manual's closed shelter, PF about 200) `[UNVERIFIED]`.
3. **Roof loads** (Table 3): arithmetic from 1,602 kg/m³ (OTA); wet density assumed. **No beam size is given**; A06 ch 1 gives it. Staged-loading limits (10 cm layers, sag 1/100 of span, 1 kN/m² on existing floors, 1.2 m spans, 0.6 m of earth) are the writer's cautious rules `[UNVERIFIED]`.
4. **Open trench PF 3 to 5** and the ranking of places: from D1's reading of FM 8-10-7 and from principle `[UNVERIFIED]`.
5. **Ventilation sums:** breathing figures (20 L/h CO₂, 21 L/h O₂ per person), the 0.5 % target and danger thresholds are assumed or from memory `[UNVERIFIED]`.
6. **Planning figures:** 1.5 m² per person, one bucket per 5 to 10 people, 4 L per person per day, digging rate, 0.6 m spoil distance, 15 L bags, window cover 0.6 m, stack base half the height, props at 1 m `[UNVERIFIED]`.

**Checked this run (arithmetic only, `manuscript/C01/calc/ch04_calc.py`, output `ch04_calc.out.txt`):** Set B half-value layers and ratio to Set A (1.57 to 1.71); Tables 1 to 3; closed-shelter comparison (slab PF 1,825 on Set A, 98 on Set B, 200 in the manual); mixed-layer example; line loads; bag counts; drum figures; trench volumes; air sums; PF uncertainty. The script checks sums, not sources or safety. No independent re-run.

**Untested:** nothing here has been built, loaded or measured. No engineer, health-physics or ventilation review. No print proof.

**For the verifier:** resolve C-C01-1 from the primary reports and fix Tables 1 and 2; read Kearny's shelter and ventilation chapters; check CO₂ and O₂ limits and wet-earth density; check A06 ch 1 beam and post tables against these loads.

## 19. Sources folded into this chapter

D1 sections 4, 6, 7, 9.3, 9.4, 13 to 17 (materials, tools, substitutions, shielding tables and the source conflict, inspection, maintenance, earth loads, risks); D2 section 8.6 (measured PF). First-hours procedure and no-meter plan are in chapters 2 and 3. Script `review/calc/C01_fallout_calc.py` extended in `manuscript/C01/calc/ch04_calc.py`.
