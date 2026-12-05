# Chapter 5: Ashfall: weight, roofs and clearing

Volume C05 Chapter 5: Ashfall: weight, roofs and clearing. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist.

## 1. Purpose and when to use this chapter

Use this chapter when ash is falling on your building, or is forecast, or has fallen and you must decide whether the roof will hold and whether to climb up and clear it.

Ash is a weight. A roof is built for its own covering plus the snow and wind it was designed for. Ash adds a load the builder may never have considered, it does not melt, and rain can make it nearly twice as heavy within an hour. In most ashfalls nothing fails. In a few, roofs collapse; in others people die falling off roofs they climbed to save. This chapter shows how to turn depth or weight of ash into a roof load (sections 4 to 6), judge weak roofs (7), check a timber roof with the A06 chapter 1 beam tables (8), decide with a table whether to watch, prepare, clear or move (9), handle rain and snow (10), prepare (11), clear with fall protection first (12) and act if the roof fails (13). Masks and sealing a room are chapter 6; gas is chapter 7; water and food are chapter 8; the leave-or-stay decision is chapter 2. If you are in a valley or low ground near the volcano, chapter 4 comes before any roof. Tables 1 to 3 give answers without a calculator.

## 2. Triggers and warning signs

Start here, and keep reading as ash falls, if: ash is building a layer on a flat surface; a forecast gives an ash depth for your area; rain is falling or forecast onto ash on the roof; snow lies under the ash; the building creaks or ticks, a ceiling bows or cracks, a door sticks that did not before, plaster drops or a gutter pulls away; or ash on your roof is over 30 mm (1 inch) and still falling (the point to start measuring, not the point of danger).

Roof collapse is rare. USGS says it needs very thick falls, typically over 100 mm, but non-engineered, long-span, low-pitched roofs can fail at around 100 mm or less [S1]. You do not know which kind yours is until you have looked, so measure.

## 3. Safety warnings first

1. **Falls from roofs and ladders are the avoidable killers here.** Advice to sweep roofs at Heimaey in 1973 was reported to have caused extra casualties [S3, UNVERIFIED]. Never go on a roof alone, at night, in lightning, in rain, in wind, in heavy ashfall, when tired, or when the roof is sagging. If in doubt, do not go up.
2. **Do not walk on a roof that is sagging, cracking or creaking.** Get everyone out from under it.
3. **A gutter, overhang or veranda is not worth a life.** They fail first [S1]. Keep people out from under them.
4. **Ash slides.** A tonne can drop on anyone below. No one stands under the eave being cleared.
5. **Fitted mask and goggles for all roof and ground work** (chapter 6). Dampen ash lightly to keep dust down.
6. **Do not prop a failing roof** unless trained.
7. **No hose force on roofing**, and do not wash ash into drains.
8. **Roof work comes after the leave-or-stay decision.** If an order says leave, or flows or floods threaten (chapter 4), do not stay to clear a roof.
9. **No fire for heating in a sealed room** (carbon monoxide: chapter 6 section 14, A01 chapter 6, A05 chapter 5).

## 4. The load: what ash weighs

### 4.1 The one formula

**Load (kPa) = density (kg per cubic metre) x depth (metres) x 9.807 / 1000.**

kPa means kilopascal, a pressure. 1 kPa is about 102 kg of weight on each square metre. A load of 1 kPa is therefore about 100 kg per square metre of roof, measured on the flat (plan) area under the roof, not along the slope. A 100 mm layer of anything with density 1000 kg/m3 (the density of water) is 100 kg per square metre, which is 0.98 kPa.

Quick shortcut for ash: **load in kPa is roughly the layer in millimetres times the density in kg/m3, divided by 102,000.** Or use Tables 1 to 3.

### 4.2 Dry and wet ash

Ash density varies by eruption, grain size and distance from the vent. USGS gives the specific weight of dry ash as 400 to 700 kg/m3 in its text, and in its comparison table gives dry uncompacted ash as 500 to 1,300 kg/m3 and wet compacted ash as 1,000 to 2,000 kg/m3 [S2]. These two statements on the same USGS page overlap but do not match, so treat the dry range as about 400 to 1,300 kg/m3 until you have measured your own ash (section 6). USGS says rainwater can increase the density by 50 to 100 per cent or more, sometimes above 2,000 kg/m3, and that wetted ash is up to twice as dense as dry [S1, S2].

This book uses two planning densities when you have not measured. **Dry: 1,000 kg/m3. Wet: 1,500 to 1,800 kg/m3.** Both are within the USGS ranges, but the choice of the default is this book's own and is ASSUMED. Use the wet value any time rain has fallen, or may fall in the next day, or the ash looks damp.

**The depth does not change when ash is wetted. The weight does.** A roof that was fine at 100 mm dry (0.98 kPa) is at 1.77 kPa at the same 100 mm after rain turns it to 1,800 kg/m3 (calc script: factor 1.8). You will not see this by looking.

### 4.3 Ash is not snow

USGS compares 100 mm layers: new snow 0.05 to 0.07 kPa, settled snow 0.2 to 0.3, dry uncompacted ash 0.5 to 1.3, wet compacted ash 1.0 to 2.0 kPa [S2]. Ash does not melt and clogs gutters, which collapse especially after rain [S2]. A roof that sheds a metre of snow can be in trouble under 150 mm of wet ash.

### 4.4 Table 1. Load of dry ash, in kPa

Computed by calc/ch05_calc.py (formula in 4.1). Columns are dry densities in kg/m3.

| Depth (mm) | 400 | 700 | 1000 | 1300 | 1600 |
|---|---|---|---|---|---|
| 10 | 0.04 | 0.07 | 0.10 | 0.13 | 0.16 |
| 25 | 0.10 | 0.17 | 0.25 | 0.32 | 0.39 |
| 50 | 0.20 | 0.34 | 0.49 | 0.64 | 0.78 |
| 100 | 0.39 | 0.69 | 0.98 | 1.27 | 1.57 |
| 150 | 0.59 | 1.03 | 1.47 | 1.91 | 2.35 |
| 200 | 0.78 | 1.37 | 1.96 | 2.55 | 3.14 |
| 300 | 1.18 | 2.06 | 2.94 | 3.82 | 4.71 |

### 4.5 Table 2. Load of wet ash, in kPa

Columns are wet densities in kg/m3. Use this table if it has rained, or may.

| Depth (mm) | 1000 | 1200 | 1500 | 1800 | 2000 |
|---|---|---|---|---|---|
| 10 | 0.10 | 0.12 | 0.15 | 0.18 | 0.20 |
| 25 | 0.25 | 0.29 | 0.37 | 0.44 | 0.49 |
| 50 | 0.49 | 0.59 | 0.74 | 0.88 | 0.98 |
| 100 | 0.98 | 1.18 | 1.47 | 1.77 | 1.96 |
| 150 | 1.47 | 1.77 | 2.21 | 2.65 | 2.94 |
| 200 | 1.96 | 2.35 | 2.94 | 3.53 | 3.92 |
| 300 | 2.94 | 3.53 | 4.41 | 5.30 | 5.88 |

Cross-check against USGS: 100 mm at 500 to 1,300 kg/m3 gives 0.49 to 1.27 kPa and at 1,000 to 2,000 gives 0.98 to 1.96, which matches the USGS table of 0.5 to 1.3 and 1.0 to 2.0 kPa [S2]. The script reproduced these.

### 4.6 Table 3. Depth of ash (mm) that reaches a given load

Use this to turn a load limit into a depth you can measure with a ruler.

| Load | Dry 700 | Dry 1000 | Dry 1300 | Wet 1500 | Wet 1800 | Wet 2000 |
|---|---|---|---|---|---|---|
| 0.5 kPa | 73 | 51 | 39 | 34 | 28 | 25 |
| 1.0 kPa | 146 | 102 | 78 | 68 | 57 | 51 |
| 2.0 kPa | 291 | 204 | 157 | 136 | 113 | 102 |
| 3.0 kPa | 437 | 306 | 235 | 204 | 170 | 153 |
| 7.5 kPa | 1093 | 765 | 588 | 510 | 425 | 382 |

### 4.7 Worked examples

**Rain doubles the problem.** Dry ash at 1,000 kg/m3, 100 mm: 0.98 kPa, about 100 kg per m2. Rain wets it to 1,800 kg/m3 at the same depth: 1.77 kPa. An 80 m2 roof carries about 8 tonnes dry and 14.4 tonnes wet (calc script).

**How fast?** Ash at 20 mm per hour (an example rate, not a forecast) at 1,000 kg/m3 reaches 2 kPa at 204 mm in 10.2 hours; wet at 1,500 it reaches 2 kPa at 136 mm in 6.8 hours. At 10 mm per hour wet, the 0.5 kPa line (34 mm) comes in 3.4 hours. Write down when you will reach each action level and wake someone to check.

## 5. What the evidence says

USGS: collapse is very rare and typically needs more than 100 mm; non-engineered long-span low-pitch roofs may fail at 100 mm or less; engineered short-span roofs are unlikely to be damaged below 300 mm; roof collapse in the Pinatubo eruption of 15 June 1991 (with typhoon rain) killed nearly 300 [S1]. Spence and others (2005) give more than 300 and, from surveys, damage above about 2 kPa and likely collapse above about 7.5 kPa, with sheet roofs often designed for only 1 to 2 kPa [S3, not re-read, UNVERIFIED]. The sources differ on the death toll (register conflict C-C05-1); take it as "hundreds". A survey case of 200 mm and about 3 kPa checks out: 200 mm x 1,500 kg/m3 = 2.94 kPa (calc script). These are survey values, not guarantees, and your roof may be weaker than average.

## 6. Measuring how much ash is on the roof

You need to know two things: how deep it is, and how heavy. Depth is easy. Weight is better.

### 6.1 Depth: the stick

A straight rod marked every 10 mm with a flat foot plate (a tin lid) so it does not sink. Stand it on a flat hard surface the ash has settled on (car roof, table, wall top, slab), never at the roof edge, and read five or more places. Without a stick, push a ruler down to the hard surface. Wind scours some parts and piles others: find the deepest place visible from the ground (valleys, lee of ridges, behind chimneys, lower roofs). Drifts can hold about double the average [ASSUMED by analogy to snow].

### 6.2 Weight: the tray (preferred)

1. Take a flat-bottomed tray or box with straight sides. Measure its inside area in square metres (0.5 m x 0.5 m = 0.25 m2).
2. Put it flat in a sheltered-from-wind, ash-collecting place, not under a drip line.
3. When some ash has fallen, scrape all the ash from the tray into a bucket, weigh it (kitchen scale, spring scale or the double-weighing balance in A07 chapter 4), and divide mass by tray area. This is **kilograms per square metre.**
4. Multiply by 0.0098 to get kPa. Example: 0.80 kg on a 0.25 m2 tray is 3.2 kg/m2, which is 0.031 kPa. (If the same tray holds 3.2 kg, that is 12.8 kg/m2 and 0.13 kPa.)

The great advantage of weighing is that you do not have to guess density, and if you leave a second tray out through rain you will see the weight go up as the ash takes up water. Re-weigh after rain. A tray under a wall or in a roof valley may under- or over-sample, so check it against depth.

### 6.3 Density: a sample

Press a straight-sided container of known volume into the ash (a 1-litre tin, volume 0.001 m3), scrape level, weigh it. **Density = mass in kg divided by volume in cubic metres.** A full 1-litre tin of ash weighing 1.0 kg is 1,000 kg/m3. Weigh surface and deeper ash separately, because the lower layer may be coarser. Multiply by depth by the formula in 4.1.

### 6.4 The log

Keep a paper log every time you measure: time, depth (mm), tray weight (kg/m2), load in kPa, rain yes or no, roof state (sag, noise), and who measured. A blank log is in chapter 12. During a heavy fall, measure every hour; after the fall ends, every 6 hours for the first day and then daily. Also write down the time of any rain. Wet ash is the most dangerous state.

## 7. Which roofs fail, and why

| Feature | Why it matters | What to do |
|---|---|---|
| Long span (over about 5 m) | Doubling the span quarters the load a beam carries | Shelter under a shorter span; clear earlier |
| Low pitch or flat roof | Nothing sheds; rain ponds on the ash | Weakest case; clear first |
| Thin sheet, fibre-cement, glass | Often designed for 1 to 2 kPa and brittle [S3, UNVERIFIED] | Never walk on; clear from a ladder at the eave or the ground |
| Wide overhangs, verandas, gutters | Fail first [S1] | Keep people and cars out from under |
| Old, rotted, undersized or notched timber | Below table capacity | Treat as weak; cut spans by one-third (A06) |
| Steep smooth roof | May shed some, but the effect of pitch is ambiguous [S3] | Do not count on shedding |
| Sod, thick thatch, clay tile | Large dead load, little spare | See 8.5 |
| Halls, barns and warehouses with wide spans | Did worse in surveys [S3, UNVERIFIED] | Do not shelter there in heavy ashfall |

Ash blown into the attic adds load: cover roof and eave vents before ash falls (section 11) and keep heavy stores out of the attic. Walls matter as much as roofs; a cracked, leaning or weak (earth, unreinforced masonry, single-skin board) wall fails first. A06 chapter 2 covers walls.

## 8. Checking a timber roof against the A06 beam tables

This section lets you decide whether a particular beam, joist, rafter or purlin will carry an ash load you have measured. It uses the tables in A06 chapter 1 (central-alberta-library v06-c01, section 7) and scales them. It is a hand calculation with large assumptions, not an engineered check. If you need to rely on a building for refuge, ask a competent person to look at it.

### 8.1 What the A06 tables assume

From A06 chapter 1 section 7.1 [S4], the span tables are conservative hand tables:

- total load of 3.0 kPa on the plan area (for roofs: snow of 1.5 to 2.0 kPa in the Edmonton to Red Deer region, plus roof weight and an allowance for rain and sliding);
- allowable bending stress of 5 MPa and a modulus of 6,000 MPa, "deliberately low" for green or air-dry, knotty, hand-graded spruce or pine;
- a simple single span, evenly loaded, resting on two supports;
- deflection limit of span divided by 240;
- members not cut deeper than one-third of their depth;
- safety rule: **working span no more than 80 per cent of the table span**; reduce spans by one-third for aspen or poplar, wany or very knotty timber; bearing at least 10 cm at each end.

Bending governed every row of the tables, so the table spans can be scaled for another load.

### 8.2 The scaling rule

For a given member, the bending moment is proportional to load times span squared. If the load goes up, the span the member can safely carry goes down by one over the square root of the load. Working it backwards:

**Total load the member can carry (kPa) = 3.0 x (0.8 x table span / actual span) squared.**

Here "table span" is the A06 table value for that size and spacing (after the tributary-width scaling in A06 section 7.3 and the 0.9 factor for long steep rafters in section 7.4, if they apply), and "actual span" is your measured horizontal span. The 0.8 builds in the A06 safety rule. If the actual span is exactly 0.8 of the table span, the member is good for 3.0 kPa total. If it is shorter, it is good for more; if longer, for less.

**Ash allowed = total load the member can carry minus the dead load of the roof itself.** Dead load (the weight of the roof covering, sheathing, rafters, ceiling, insulation) for a light timber roof is about 0.3 to 1.0 kPa [ASSUMED; A06 chapter 3 covers coverings, not re-read]. Use 0.5 kPa for a light roof, 1.0 kPa if it has thick insulation or tiles. For a sod or thatch roof see 8.5.

Then read the depth that this ash load allows from Table 3 or the formula in 4.1, using the wet density.

### 8.3 Worked example 3: a 4.0 m by 6.0 m frame house

This is the A06 section 9.2 house: rafters 7.5 x 20 cm at 60 cm spacing, table span 3.0 m, horizontal run 2.0 m (half of the 4.0 m width) with a tie at plate level.

- Allowed total = 3.0 x (0.8 x 3.0 / 2.0) squared = 3.0 x 1.2 squared = 3.0 x 1.44 = **4.32 kPa** (calc script).
- Minus dead load 0.5 kPa gives ash allowed of 3.82 kPa. At wet 1,500 kg/m3 that is a depth of 260 mm. At dry 1,000 it is 390 mm. With a heavier roof (dead load 1.0 kPa) it is 3.32 kPa, 226 mm wet.
- If the roof is long and steep so that the A06 0.9 factor applies (table span 2.7 m): allowed total 3.5 kPa, ash allowed 3.0 kPa with dead load 0.5, which is 204 mm wet at 1,500.

So a house built to the A06 snow tables has a good margin against ash: a rafter that works in snow of 2.0 kPa carries about 200 mm of wet ash. That is no reason to leave it: the plates, walls, ties, nails and joints also matter, and the rafters were assumed sound.

### 8.4 Worked example 4: a weak roof, too long a span

A small outbuilding has 38 x 184 mm rafters at 60 cm, spanning 2.4 m horizontally. A06 section 7.2 gives table span 2.1 m. The 2.4 m span is already longer than the table span, never mind the 80 per cent rule.

- Allowed total = 3.0 x (0.8 x 2.1 / 2.4) squared = 3.0 x 0.49 = **1.47 kPa** (calc script).
- Dead load 0.3 (a light sheet roof) gives ash allowed of 1.17 kPa: wet 1,500 kg/m3 gives 80 mm; dry 1,000 gives 119 mm.

This agrees with the USGS warning that non-engineered long-span roofs can fail at about 100 mm or less [S1]. This roof is a candidate for clearing at about 40 mm wet (the 0.5 kPa line) and for no human shelter. Mid-span support (a purlin and post, A06 chapter 1 section 9.2) halves the span and multiplies the capacity by four, but only if the post stands on something that can take it. Do not try that in an emergency unless you have built it before.

### 8.5 Other members and heavy roofs

Beams, plates and purlins: use A06 section 7.3 and the same scaling. A 184 x 286 mm beam with tributary width 2.4 m has table span 3.7 m; at 3.0 m actual span, allowed total = 3.0 x (0.8 x 3.7 / 3.0) squared = 2.92 kPa. A 25 cm round purlin, tributary 2 m, table 3.1 m, at 3.0 m span allows 2.05 kPa total. Subtract dead load. Another tributary width: table span times the square root of (1.8 / width); 184 x 286 at 2.0 m gives 4.08 m (calc script). A wet sod roof alone is 2.5 to 4.4 kPa (A06 section 7.4), so with 2.0 kPa of snow it already totals 5 to 6.5 kPa, double the table load, and has almost nothing left for ash: look for a stronger room.

### 8.6 What this check does not cover

Connections, nails and notches; sheet roofing between purlins; rotten or cracked members; wall strength; trusses and steel; the effect of days-long loading on timber; ponding. Where the answer is close, take the cautious choice and treat the roof as in danger.

### 8.7 The sag check

Whatever the arithmetic says, the roof tells you the truth. Stretch a string tight across the underside of the ceiling from one wall to the other (or a straightedge). Measure the gap between the string and the ceiling at the middle. A06 uses a limit of span divided by 240 under design load (12.5 mm on a 3.0 m span, 8.3 mm on 2.0 m, 16.7 mm on 4.0 m) (calc script). If the gap is larger than that, or grows by a few millimetres between checks while ash is on the roof, the member is overloaded. Mark the sag with a pencil on the wall and a date and time. **A sag that is increasing is a reason to leave the room, not a reason to take more measurements.** This use of the A06 limit as a stop sign is ASSUMED.

## 9. Action levels: when to watch, prepare, clear, or leave the room

The sources give damage onset above about 2 kPa, likely collapse above about 7.5 kPa, and weak roofs designed for as little as 1 to 2 kPa [S3, UNVERIFIED]; USGS gives about 100 mm for weak roofs and 300 mm for engineered short-span ones [S1]. This book sets lower, more cautious lines of its own. **They are not from a building code and are ASSUMED.** A building made for heavy snow, or checked by a competent engineer (or by section 8), can justify higher ones.

| Load (kPa), measured or from Table 1 or 2 (use wet if rain is possible) | About this deep (mm) at dry 1000 / wet 1500 | Action |
|---|---|---|
| Under 0.5 | under 51 / under 34 | Monitor every hour while ash falls. Clear gutters and valleys only if it can be done safely from a ladder and you have nothing better to do. Cover vents. |
| 0.5 to 1.0 on a light, long-span, low-pitch, rotted or unknown roof | 51 to 102 / 34 to 68 | Prepare to clear. Move people to the room under the shortest span. Rig the ladder, rope, planks and tools. String-line the ceiling. Do not wait for rain. |
| 1.0 to 2.0, any roof | 102 to 204 / 68 to 136 | Clear in dry weather if you can do it safely (section 12); otherwise move people to the strongest room and keep out of the weakest. Check the sag every 30 minutes. |
| Over 2.0, or any sag, crack or creak | over 204 / over 136 | The roof is in danger. Clear from the safest position (the ground, a ladder at the eave), or leave the building. Do not stay under it. |

If you know the roof is strong (an engineered building, a roof built to carry 2 kPa or more of snow, a short-span roof verified by section 8), you may move each line up one step. If you know it is weak, move each line down one step.

The most useful depth to remember is the one you can read with a ruler: **at 50 mm of damp or wet ash, start preparing; at 100 mm wet, clear or move.** That puts a weak roof at about 0.74 and 1.47 kPa (Table 2, wet 1,500).

Choose the strongest room now: the shortest roof span, load-bearing walls on more than one side, not a basement if gas is possible (chapter 7). Move beds out from under the longest span and heavy stores out of the attic. Never leave a person alone under a bowing ceiling. If an official order says leave, leave.

### 9.2 Worked example 5: deciding with only a ruler

A farmhouse has a 5 m span of unknown strength. A ruler shows 45 mm of ash falling at 15 mm per hour, dark clouds but no rain yet. Dry 1,000: 0.44 kPa. Wet 1,500: 0.66 kPa. Reaching 100 mm wet takes (100 - 45) / 15 = 3.7 hours. Action now: rig the ladder and tools, brief the crew, move beds, clear in the next dry hour if the roof is walkable, and be ready to move to the smallest-span room.

## 10. Ash combined with rain, snow, cold and shaking

### 10.1 Rain

Rain is the multiplier: it raises density 50 to 100 per cent or more and ponds on flat roofs, in valleys and behind blocked gutters. Clear before rain. Once heavy rain has started on a roof near its limit, do not go up: move people to the strong room and watch the sag. Re-weigh the tray afterward. Disconnect downpipes from tanks before ash falls (chapter 8).

### 10.2 Snow

**Add the loads.** Total = snow load + ash load + dead load. A06 gives Edmonton to Red Deer region snow loads of 1.5 to 2.0 kPa, and says drifts can double behind a ridge or on a lower roof next to a higher one [S4]. Example (calc script): snow 1.5 kPa plus 100 mm of wet ash at 1,500 kg/m3 (1.47 kPa) is 2.97 kPa, and snow 2.0 kPa plus the same ash is 3.47 kPa, both already above the 2 kPa survey damage level. Snow already on a roof used up part of its design capacity before the ash came.

Ash on snow does not make the roof lighter if the snow melts: ash does not melt. Snow that is wetted by rain and mixed with ash is heavier than either. Do not clear ash on a snow-covered roof alone: you will be standing on snow of unknown depth and on a slippery surface. If snow plus ash exceed the action levels, the roof is in danger and it is a matter for the shortest-span room (section 13).

In cold weather, wet ash can freeze into a crust that is harder to shovel and holds the roof at a fixed load. Not tested; see section 15.

### 10.3 Wind, shaking and night

Wind piles ash in valleys, behind chimneys and on lower roofs; measure the deepest place you can see. After any strong earthquake, re-check the sag and the walls, and do not clear a roof during aftershocks. Do not go on a roof at night unless the roof is failing and you must; use the dark for sag checks from inside and for sleeping in shifts. Compound events are in C13.

## 11. Preparing before the ash arrives

With hours to days of warning, from the ground or a ladder at the eave, in daylight:

1. Choose and stock the strongest room (water, food, light, a bucket toilet). Chapter 6 covers sealing it.
2. Clear loose items, leaves and snow from the roof and gutters.
3. Disconnect downpipes from tanks; cover tanks and wells; move vehicles under cover (chapter 8).
4. Cover roof, eave and chimney vents with taped sheet or fine screen. Never cover the flue of a stove you will use.
5. Stage tools dry and reachable: ladder, rope 20 m or more, three planks about 3 m x 25 cm x 4 cm, wide light shovels, buckets, broom, goggles, masks, gloves, boots with grip, head torch.
6. Put out the tray and stick and start the log.
7. Check the roof for rot, loose rafters, long spans and cracked ties; mark weak places and decide where people will not be.
8. Name the crew: one or two fit adults on the roof, a ladder-holder, a lookout. Children, the old, the ill and the tired do not go on roofs.

## 12. Clearing the roof safely

### 12.1 Should you clear at all?

Many roofs never need it. Clear when section 9 says so, or when a weak roof nears 100 mm wet, or rain is coming and the load is near a line. Every minute on a roof is a risk of a fall. Do not clear if the roof sags, the weather is bad, the crew is tired, or no one can hold the ladder.

### 12.2 Order of preference

1. **Move people out of the weak room.** This often removes the need.
2. **Clear from the ground** with a pole and board, push-broom or roof rake, taking down the lowest metre or two of a low roof. Stand to the side, never below. This unloads only the eave, so it is no substitute for clearing the middle; it suits gutters and verandas.
3. **Clear from a ladder at the eave** with a short tool, without stepping onto the roof. Use this for fragile roofs.
4. **Clear from the roof**, restrained by a short rope, on planks over the rafters, with a helper at the base (12.4).
5. **Do not clear.** Take people to a stronger room.

### 12.3 Gear

Ladder reaching at least 1 m above the eave, tied at the top, foot about 1 m out per 4 m of height (0.75 m at 3 m; about 76 degrees) [UNVERIFIED]. Planks laid across, not along, the rafters. A rope of 20 m or more to a firm anchor on the far side, tied short so you cannot reach the edge (work restraint; a waist rope is not fall arrest, so use a proper harness if you have one). Wide light shovels, broom, buckets, a light water spray. Goggles, fitted mask, gloves, long sleeves, hat, boots with grip. A second person at the base and a third as lookout.

### 12.4 Method

1. **Choose the time:** daylight, dry, still, ashfall slowed or stopped; not in lightning or if anyone is dizzy.
2. **Brief the crew:** who goes up, who holds the ladder, who watches, the stop signal. No one goes up alone.
3. **Look from the ground** for sag and cracks; mark places not to stand.
4. **Dampen lightly** with a bucket or fine spray (USGS advises dampening ash before cleanup [S5]). Soaking a roof near its limit adds weight; skip it in freezing weather.
5. **Climb with both hands free** (tools on a rope), rope tied short, weight on planks over rafters. Never step on thin sheet, glass, fibre-cement, skylights or marked weak places.
6. **Take ash off in strips parallel to the ridge,** equal amounts from both slopes, never one slope entirely. Leave a thin layer (about 10 to 20 mm) on the covering [ASSUMED].
7. **Throw ash clear** of walls, drains, doors, vents and people.
8. **Stop at once** if the roof creaks, sags or cracks, rain starts, lightning begins, you tire, visibility drops or ash falls heavily. Descend facing the ladder.
9. **Re-measure** (tray, stick, sag string) and log it. Wind and traffic lift ash again, and a second fall adds to the first.

### 12.5 Labour and disposal

Volume is plan area times depth. An 80 m2 roof at 100 mm is 8 m3: 8 tonnes dry, 14.4 tonnes wet at 1,800 kg/m3. At an ASSUMED 0.5, 1 and 2 m3 per person-hour that is 16, 8 and 4 person-hours (calc script; the rates are unsourced, [UNVERIFIED]). A 120 m2 roof at 150 mm is 18 m3. Four people at 1 m3 per person-hour clear 8 m3 in about 2 hours of work, about 3 with one-third rest [ASSUMED]. Rotate every 20 to 30 minutes with water. Put the ash in a heap on open ground downwind of where people live, at least 2 m from walls [ASSUMED], not in drains, streams, wells or tanks, and not on neighbours. Chapter 9 covers community disposal. Wet ash is slippery and heavy: do not walk on it on a pitched roof; if the roof is in danger, clear only what you can reach from the eave ladder and move people.

## 13. If the roof is failing

Signs: ceiling bowing or cracking, creaking, falling plaster, jamming doors, a gutter pulled away, light through a crack, a dip in the ridge line.

1. **Everyone out of the room now,** calmly, leaving belongings.
2. **Go to the room with the shortest span,** a masonry or strongly walled space, or the lee side under a strong load-bearing wall. Stay out from under long spans, bowing beams and overhangs.
3. **If the whole building is failing, leave it** during a lull, in mask and goggles, walking not running in deep ash (it hides holes and kerbs). Go to a stronger building or open ground away from walls, trees, wires and eaves. Rope people together in darkness. Chapter 2 section 4.2 has the leaving list.
4. **Do not go back for things,** do not prop, and do not clear a failing roof from above; if at all, from the ground after everyone is out.
5. **Do not re-enter** a cracked or failed building until a competent person says it is safe.

## 14. Failure modes and troubleshooting

| Problem | Likely cause | What to do |
|---|---|---|
| Ceiling bows, cracks or creaks | Rafter, joist or beam overloaded | Leave the room now; clear from outside only when no one is inside |
| Ash seems light, but load is high | Rain has wetted it; depth looked the same | Weigh the tray; use Table 2 |
| Someone falls | See below | Do not move a person who may have a neck or back injury unless there is danger; call for help; A01 chapter 7 |

A person who has fallen from a roof may have injuries that are not obvious: head, neck, back and internal bleeding. Keep still, keep warm, watch breathing, and get trained help. Chapter 2 and A01 chapters 7 and 8 cover first aid.

## 15. Variants and limits

**Standard:** warning of hours to days; follow section 11. **Resource-constrained:** no scale, use the ruler and Table 2; no ladder rope or harness, do not go on the roof, work from the ground and move people. **Emergency:** go indoors, choose the room, count people, no outdoor work unless the roof is in danger and it is safe. **Cold:** not tested; wet ash freezing, snow plus ash and iced roofs are all bad; add the loads (10.2). **Fresh acidic ash:** may corrode metal roofs; not read. **Monsoon or typhoon:** plan on the wet column and clear before rain. **Communities:** one trained crew serves weakest roofs, halls, clinics and shelters first (chapter 9). Maintenance: check stick and tray after every fall; inspect the roof after the ashfall for cracked sheets and loose fixings; keep a record of the maximum load seen; re-check the sag string after clearing; ash wears rope and tools quickly.

## 17. What NOT to do

Do not go on a roof alone, at night, in rain, lightning or heavy ashfall. Do not walk on thin sheet, glass, fibre-cement or a sagging roof. Do not stand under an eave being cleared. Do not prop a failing roof. Do not use dry-ash numbers when rain is possible. Do not hose roofing or wash ash into drains. Do not pile ash against walls, on tanks or on neighbours. Do not clear one slope only. Do not stay under a bowing ceiling. Do not risk a life for a gutter, veranda or car. Do not clear when told to leave. Do not heat a sealed room with fire. Do not treat this book's ASSUMED action levels as a guarantee.

## 18. Quick-reference card (print and keep)

**ASH ON THE ROOF**

1. People first. Strongest room = shortest span, solid walls. Out from under long spans, overhangs, bowing ceilings.
2. Measure: ruler in 5 places, tray kg per m2. Log time, depth, rain.
3. Load (kPa) = density x depth (m) x 9.807 / 1000. Dry about 1000, wet 1500 to 1800 kg/m3 [ASSUMED]. Rain nearly doubles weight at the same depth.
4. Depth for 0.5 / 1 / 2 kPa: about 51 / 102 / 204 mm dry; 34 / 68 / 136 mm wet.
5. Levels [ASSUMED]: under 0.5 watch; 0.5 to 1.0 prepare (weak roofs); 1.0 to 2.0 clear if safe or move; over 2.0 roof in danger. At 50 mm damp ash start preparing; at 100 mm wet clear or move.
6. Sag over span/240 (12.5 mm on 3 m), cracks or creaks: LEAVE THE ROOM.
7. Timber check: allowed total kPa = 3.0 x (0.8 x A06 table span / actual span) squared; minus dead load 0.5 to 1.0 = ash allowed. Add snow to ash.
8. Clear in daylight, dry, still; 2 to 4 people, never alone; ladder tied, planks across rafters, short rope, mask, goggles. Both slopes evenly; leave 10 to 20 mm; ash 2 m from walls; never under the eave.
9. 80 m2 at 100 mm = 8 m3 = 8 to 14 tonnes = 4 to 16 person-hours.
10. Failing roof: out, short-span room or leave in a lull, no props. Leave orders and flows come before any roof (chapter 4).

## 19. Cross-references

Chapter 2 (leave or stay, first hour); chapter 4 (flows and floods override roofs); chapter 6 (masks, sealed room, carbon monoxide); chapter 7 (gas); chapter 8 (tanks, downpipes, engines); chapter 9 (crews, disposal); chapter 10 (remobilised ash, C07 handoff); chapter 12 (log sheet and tables). A01 chapters 4, 6, 7, 8 and 11; A06 chapter 1 (section 7 tables, 7.4 rafters, 9.2 house), A06 chapter 2 (walls) and chapter 3 (coverings, not re-read); A07 chapters 1, 2 and 4; your B volume for snow, rain or desert; C13 for compound events.

## 20. Figure list (plain descriptions for the illustrator)

1. Load against depth: kPa (0 to 6) against mm (0 to 300), lines for dry 700 and 1300 and wet 1500 and 2000 kg/m3, dotted lines at 2 kPa and 7.5 kPa, shaded band 0.5 to 1.0 (existing C05-F01).
2. Depth stick (notches every 10 mm, foot plate) and a 0.5 m square tray beside a scale: "0.8 kg / 0.25 m2 = 3.2 kg per m2".
3. House side view with deepest ash in valley, lee of ridge and lower roof, shallowest on the windward slope.
4. Ceiling with string line and ruler measuring sag, "limit span/240".
5. Roof clearing: ladder tied at the top, helper at the foot, planks across rafters, short rope to a far anchor, strips parallel to the ridge on both slopes, keep-out zone below the eave.
6. Ash heap 2 m from a wall, and a crossed-out heap against a wall.
7. Floor plan with the strongest room marked and long-span rooms shaded.
8. Decision flow: leave order, flows or floods, load over level, sag, rain; then clear, move or watch.

## 21. Sources

- [S1] USGS Volcano Hazards Program, Roof Loading, https://volcanoes.usgs.gov/volcanic_ash/roof_loading.html (page modified 2015-12-09). Read in full on 2026-12-05 this run.
- [S2] USGS Volcano Hazards Program, Density and Thickness of Ash Are Necessary for Calculating Load, https://volcanoes.usgs.gov/volcanic_ash/density_thickness.html (page modified 2015-12-10). Read in full on 2026-12-05 this run.
- [S3] Spence, R.J.S. and others, 2005, Residential building and occupant vulnerability to tephra fall, Natural Hazards and Earth System Sciences 5, 477 to 494. Read by an earlier drafting task on 2026-12-04; values here are taken from that draft and were not re-read this run.
- [S4] A06 (central Alberta library volume 6) chapter 1, Building: Timber Framing (central-alberta-library/v06-c01-building-timber-framing.md), section 7 (load and span tables, section 7.1 assumptions, 7.3 beams, 7.4 rafters, 7.7 beam test) and its pass-4 addendum. Read this run.
- [S5] USGS, Protecting Against Ash (IVHHN guidelines), https://volcanoes.usgs.gov/volcanic_ash/protecting_against_ash.html. Read by an earlier drafting task on 2026-12-04, not re-read this run.
- Folded-in draft: development/C05/C05-ch1-20261204T030000Z-ashfall-roof-load-shelter-air-and-water.md (sections 1 to 4, 6 to 10, 12, 13, 15 to 18).
- Calculation: manuscript/C05/calc/ch05_calc.py.

## 22. Verification notes

Safety-critical numbers first.

1. **Thresholds.** Read this run on the USGS roof-loading page: collapse typically above 100 mm; weak long-span low-pitch roofs about 100 mm or less; engineered short-span roofs unlikely damaged below 300 mm; wetted ash up to twice as dense; Pinatubo nearly 300 deaths. The USGS density page gives dry ash 400 to 700 kg/m3 in its text but 500 to 1,300 in its table; the difference is noted, not resolved. The 2 kPa damage, 7.5 kPa collapse and 1 to 2 kPa sheet-roof figures, the 5 m span effect, the pitch ambiguity and "more than 300" deaths are from Spence 2005 as read by an earlier task: [UNVERIFIED]. The 0.5, 1.0 and 2.0 kPa action levels, the "50 mm prepare, 100 mm wet clear or move" rule and the over-3.0 kPa leave line are this book's own: ASSUMED. No structural engineer has checked them.
2. **Densities.** 1,000 dry and 1,500 to 1,800 wet are ASSUMED within USGS ranges. Measure your own.
3. **Beam scaling.** Total = 3.0 x (0.8 x table span / span) squared is this book's derivation from A06 section 7.1 (bending governs, 3.0 kPa total, 80 per cent rule). It assumes bending only and sound timber. Dead loads of 0.3 to 1.0 kPa are ASSUMED. The A06 tables are themselves marked uncertain. Results (4.32, 3.5, 1.47, 2.92, 2.05 kPa; 260, 226, 204, 80 mm; 4.08 m) were run in calc/ch05_calc.py.
4. **Sag limit** span/240 (12.5 mm on 3 m) is A06's deflection limit, used here as a stop sign: ASSUMED, untested.
5. **Ladder angle 4 to 1, work restraint, planks over rafters:** general practice, not sourced this run [UNVERIFIED]. A waist rope is not fall arrest; a harness and a trained person are preferred.
6. **Labour rates** (0.5, 1, 2 m3 per person-hour), one-third rest, 20 to 30 minute rotation, 10 to 20 mm layer left, 2 m pile distance, and the valley-drift factor of 2 are ASSUMED. Arithmetic was rerun.
7. **Tables 1 to 3** were recomputed and match the USGS 100 mm table. The wet column of 800 in the earlier draft was changed to 1,000 to match USGS.
8. **Not checked:** ash on snow, freezing, metal and truss roofs, long-duration timber loading, corrosion, any country's building code, agreement with A01 chapter 6 and A05 chapter 5 on carbon monoxide (owed), compound cases (C13).

Count of [UNVERIFIED] or ASSUMED items: about 25. No field test, no structural, health or industrial-hygiene review. Calculations: manuscript/C05/calc/ch05_calc.py, run with python3 -I on 2026-12-05; output matched hand checks.
