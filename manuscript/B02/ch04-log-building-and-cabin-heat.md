# B02 Chapter 4: Log building and the cabin heat budget

Volume B02 Boreal. Chapter status: complete draft, written 2026-12-05 by task T2. Not specialist-reviewed, not field-tested, not checked by anyone who has built a log house in the boreal forest. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run (or came from a dated draft that marked them so); see section 18. The heat-loss arithmetic was re-run on 2026-12-05 with `review/calc/B02_cabin_heat_calc.py` (all assertions pass, output matches the draft). The log-building sections (choice of logs, notches, sill, chinking, roof) are general practice written without a source and are [UNVERIFIED] as a whole; the arithmetic of heat loss is the part with worked numbers. Heating-season figures are illustrative, not climate data.

## Purpose and when to use this chapter

Use this chapter when you will spend a winter in a house you build or repair from round or hewn logs, or when you already live in one and need to know why it is cold and how much wood it will eat. It does four things:

1. It tells you how to choose and prepare logs, lay a sill, cut corner notches, chink the walls, set openings and raise a roof that carries the snow, in the order you will do them.
2. It gives the arithmetic that turns the size of the cabin into watts lost per degree of cold, so you can see which part to fix first.
3. It turns that heat loss into kilograms and stacked volume of wood per day and per season, so you can decide how much to cut before the snow comes.
4. It says what to do when wood is short: heat a smaller space, seal what leaks, and decide when to move.

This chapter does not make a stove or a chimney safe. Stoves, chimneys, clearances, carbon monoxide and the cutting and drying of firewood are chapter 5, A05 ch 5 and A01 ch 6. Read their warnings before you light the first fire in a new cabin.

## 1. Safety warnings (read first)

1. **A heavy log can kill you on a skid, on a wall and on a roof.** Logs weigh several hundred kilograms each (section 6.6 gives the arithmetic). Never stand below a log being rolled, lifted or hauled up skids. Never stand in line with the roll. Use skids at a shallow slope, rope turns round a post (a snubbing line) and at least three people for any wall log above the waist. If the log slips, let go and step aside; do not try to catch it.
2. **A wall under construction can fall.** A wall of loose, unpinned logs with no corner interlock stands only by weight. Do not climb or lean on an unfinished wall, and do not work under a log held by one person. Pin each course (section 5.5) as it goes up.
3. **Felling is the most dangerous task in this chapter.** Dead and leaning trees, a hung-up tree, a spring-loaded sapling and a split butt can all kill. Felling and handling are in ch 9. If you have not read it, fell only small dry-standing trees of clear straight stem in open ground, and never alone.
4. **Axe and adze wounds are deep and bleed a lot.** Stand so that a slip carries the blade away from your legs, not into them. Work on a stable block. Keep the edge sharp (a dull axe glances). Wounds: A03 ch 2. Cut cold flesh heals slowly; keep wounds clean.
5. **A roof under deep snow can fail without warning.** Snow weight is real (section 6.7). A cabin roof must be built for the snow you will have. The arithmetic here does not tell you your roof is strong enough. If a roof sags, creaks, drips along one line, or doors and windows jam in the middle of winter, **get everyone out, shovel snow off the roof from the edges in toward the ridge only if you can do it from a ladder and not from the roof, and do not sleep under a roof you doubt.** Stay out of a cabin whose ridge pole has visibly bowed.
6. **Carbon monoxide kills people who are asleep.** A tighter cabin is warmer and is also better at trapping poison. Do not run any stove in an occupied closed room without a chimney that draws, and without fresh air entering. See ch 5, A01 ch 6 and A05 ch 5. Do not seal every leak in a cabin with a stove until the stove has been proved to draw (section 11).
7. **Fire: moss, dry grass, shavings and sawdust are fuel.** Do not pack combustible ceiling fill, moss or bark against a stovepipe, a chimney or a stove, closer than the clearances in ch 5 and A05 ch 5. A chimney that passes through a roof or ceiling full of fill must be fitted with a non-combustible sleeve and a gap. A cabin fire in deep cold usually takes the whole house and the winter's supplies.
8. **Do not build on a flood line, under a leaning dead tree, in a stand of dead spruce, or on permafrost without reading section 5.1.** Heat from a floor can thaw frozen ground and drop the house.
9. **Wet, sagging logs and rot are not cosmetic.** A sill log that has rotted lets a wall settle and a stove tip. Inspect the sill each autumn (section 12).
10. **Local and long-practised knowledge outranks this chapter.** People who have built here know which trees hold their heat, how fast logs settle, how deep the frost goes, where the ground heaves, how the snow loads the roof. Ask, watch, and when they differ from this chapter, follow them.

## 2. Prerequisites and cross-references

You should be able to measure length with a marked stick or tape (A07 ch 4), multiply and divide, and read a thermometer. You should have done basic fire, stove and chimney practice (A01 ch 5 and ch 6; A05 ch 5), and know the signs of cold injury (A01 ch 8).

- This volume: ch 2 (immediate response: first night and week before a cabin exists), ch 3 (winter water: the fuel for water is part of the wood budget below), ch 5 (wood heat, chimneys, wood supply), ch 6 (forest fire: siting, clearing, and the roof material), ch 9 (felling, sawing, woodlot), ch 10 (permanent site), ch 11 (materials: bark, moss, clay, pitch and other uses).
- A volumes: A01 ch 4 (shelter and clothing), A01 ch 5 and 6 (fire; heating a room and carbon monoxide), A01 ch 8 (cold injury), A03 ch 2 (wounds), A05 ch 5 (firewood, stoves and carbon monoxide), A05 ch 7 (masonry heaters), A07 ch 4 (units), A07 ch 7 (structures, heat and fluids), A09 ch 1 (salvage hazards if you recycle old timber).
- Library chapters: A06 library v06 c1 (timber), v06 c2 (masonry and earth, for clay and foundation), v06 c3 (roofs and insulation), v06 c6 (settlement and fire safety); A04 library v04 c1 (hand tools).

## 3. Materials and tools, with local substitutes and how to make them

### 3.1 Tools

| Tool | Standard | Local substitute or how to make |
|---|---|---|
| Felling and limbing axe | 1.5 to 2 kg head, straight handle | Salvaged axe; a splitting maul; a hatchet for limbing only |
| Broad axe or adze | Hewing flat faces | A heavy axe sharpened on one side only; an adze made from a bent hardwood haft and a ground iron blade |
| Saw | Two-man crosscut | A bow saw with a long blade; see A04 library v04 c1 and ch 9 |
| Peeling spud | Chisel-edged bar to strip bark | A flattened antler or a ground iron chisel on a long handle; the back of an axe |
| Scribe (compass or dividers) | Fixed-gap marker for scribing logs to each other | A stick with a nail at each end and a pencil of charcoal; two sticks tied at a pivot |
| Chisel and mallet | 25 to 50 mm chisel | Ground iron bar; a hardwood mallet |
| Level | Water level | A shallow trough of water on a plank, or a clear tube; a plumb bob of cord and a stone |
| Skids, cant hook | Long poles and a pole with a hooked iron | Round poles of 4 to 6 m laid at a shallow slope; two ropes round the log for a parbuckle |
| Chinking tools | Wooden paddles and trowels | A flat board; a hardwood tamping stick; a wire-brushed hand |
| Measuring stick | Marked in centimetres | A straight stick or a tape |

### 3.2 Materials

| Material | Use | Notes and local sources |
|---|---|---|
| Logs, round or hewn | Walls, sill, roof beams | Standing dead spruce that is sound is best for walls: it is dry and light (section 6.6) but must be sound. Tamarack is dense and rot-resistant for sills. See Table 4.1. |
| Moss | Insulation and chinking between logs | Sphagnum or feather moss gathered from the muskeg or forest floor, dried, kept clean of dirt. |
| Clay | Outer chink, stove base, daub | See A06 library v06 c2 and ch 11; often under the muskeg. |
| Sod and bark | Roof cover | Birch bark in large sheets under sod; spruce bark shingles; see ch 11. |
| Poles | Rafters, purlins, ridge | Straight spruce or pine of 10 to 15 cm at the butt. |
| Splitting wedges | Slabs, shakes, planks | Iron wedges or hardwood wedges. |
| Wooden pegs | Pinning courses | Dry hardwood pegs (birch or tamarack) 25 mm diameter. |
| Fill for ceiling | Insulation | Dry moss, dry wood shavings, dry sawdust, dry grass or dry peat fibre. **Its conductivity is not sourced in this chapter.** Section 9 gives a way to compare materials. |

### 3.3 Choosing logs

**Table 4.1: wood conductivity across the grain at 12 % moisture, FPL Wood Handbook Table 4-7 (reproduced), with the equation result in brackets (draft script re-run)**

| Species | G (specific gravity) | k, W/m/K |
|---|---|---|
| White spruce | 0.37 | 0.11 (0.109) |
| Black spruce | 0.43 | 0.12 (0.123) |
| Balsam fir | 0.37 | 0.11 (0.109) |
| Jack pine | 0.45 | 0.13 (0.128) |
| Quaking aspen | 0.40 | 0.12 (0.116) |

Tamarack and paper birch conductivities were not in the pages read for the draft. Use the equation of section 6.1 with a measured or published G, and treat the result as [UNVERIFIED].

General guide to species (practice, [UNVERIFIED]):

- **White and black spruce, jack pine, balsam fir:** straight, light, easy to work. Spruce and pine are the standard wall logs. Balsam fir rots faster and is a poor sill. [UNVERIFIED]
- **Tamarack (larch):** heavy, dense and rot-resistant when dry; hard to notch; best for sill logs, floor beams and posts in or near the ground. [UNVERIFIED]
- **Aspen and poplar:** straight and easy to cut but rot fast; suitable for rafters and temporary frames, poor for sills. [UNVERIFIED]
- **Birch:** strong but rots in a log wall; use for pegs, handles and fuel. [UNVERIFIED]

Logs of 15 to 25 cm at the thin end are the usual wall logs. Cut them in late autumn or winter when the sap is down; they check (split) less and dry as they stand. Peel the bark soon after felling, in late spring or early summer when it slips easily, or later with a spud: unpeeled logs hold insects and rot. Do not use logs with more than a slight twist, a long spiral check, a rotten heart (hollow when tapped), or dark and soft sapwood. Dead standing timber with wind-dried, tight-grained wood is often the best choice, if it is not dead from rot or from fire that has charred below the surface. [UNVERIFIED]

## 4. Region-specific data

| Item | Value or range | Status |
|---|---|---|
| Design winter outdoor temperature | -30 to -40 °C for weeks | Use your own log; the tables here run from -10 to -40 °C |
| Season of heating | Six to eight months | [UNVERIFIED]; use your own record |
| Degree-days used in the season tables | 3000 to 6000 K·day (indoor 15 °C) | Illustrative only, not climate data |
| Frost depth | Often 1 m or more in cleared ground; less under snow and moss | [UNVERIFIED] |
| Snow on roof | 0.5 to 1.5 m of settled snow | Measure; a roof is not safe because a number says so |
| Log shrink and settle after building | A few per cent of wall height over the first one to two years | [UNVERIFIED]; leave room, section 5.6 |
| Air-dry wood density | 414 to 563 kg/m³ for G 0.37 to 0.45 at 12 to 25 % moisture | Script, section 6.6 |

## 5. Numbered steps

### 5.1 Choose the site

1. Choose a dry knoll, ridge or well-drained gravel or sand, above flood line, and out of dead timber. Avoid a low spot where cold air and snow collect, and muskeg that is wet or sinking.
2. Avoid permafrost where the ground under the moss does not thaw in summer. If you must build, build on piers above the ground with a ventilated airspace, not on a floor in contact with the soil, and do not strip the moss round the cabin. Heat from a house floor thaws frozen ground and the house settles unevenly. Permafrost and heated floors on frozen ground are outside the draft's scope [UNVERIFIED]; treat the ground as unsafe if you meet frozen soil, and ask people who build locally.
3. Put the cabin where trees will not fall on it, with the long wall facing south or south-east if the ground allows, and the door away from the prevailing winter wind. Keep a clear space around it for fire safety (ch 6) and a path to water, wood and latrine.
4. Keep the doorway on the downwind side of drifts; a door that opens into a drift is a trap in a blizzard.

### 5.2 Standard: choose, cut and prepare logs

1. Plan the cabin on paper: floor 4 m × 5 m is the worked example here, with walls 2.4 m high.
2. Count the logs: at 0.17 m of net height per course (a 0.20 m log scribed down on the one beneath) a 2.4 m wall needs about 14 courses (script); four walls of 4 m and 5 m need about 14 logs of each length per wall, or about 56 wall logs plus sill, ridge, rafters and plate. Cut 10 % more.
3. Fell trees in winter or late autumn. Limb them. Cut to length with 0.5 m extra at each end for the corner notch.
4. Peel the logs. Lay them off the ground on skids (poles) so air passes under; stack them with spacers (stickers) so that they dry for one to two seasons if you have the time. If you do not, build with green logs and expect greater settling and leaks (section 5.6).
5. Sort logs by diameter: the thick ends and thin ends alternate round the wall so that each course stays level. Lay the largest logs low and keep the best straight ones for the top courses and the doorways.

### 5.3 Lay the sill

1. Mark the corners with stakes and cord. Check the diagonals are equal (a 4 × 5 m rectangle has diagonals of 6.40 m, from the square root of 4² + 5² = 41).
2. Set rot-resistant stones, tamarack posts, or large flat rocks at each corner and at the middle of each long wall, 1.5 to 2 m apart, with the tops level. The ground under them must be well drained and at or below frost depth where you can dig it (otherwise the frost will move them each winter).
3. Lay the sill logs on the piers: the best tamarack or the largest dry log of the stand, flattened on top and bottom. The sill must be off the soil by 20 cm or more, so water and ground cold cannot reach it. Never lay sill logs directly on wet moss or ground.
4. Check level in two directions with the water level. Wedge with stone or shingle, not with wood that will rot.

### 5.4 Cut the corner notches

1. **Saddle notch (round logs):** cut a rounded notch on the underside of the upper log to sit on the log below, and a shallow groove on its top. Both logs stick out past the corner by 30 to 50 cm. It is the simplest and strongest; it sheds water when the top groove is cut shallow and the notch is sealed. Figure 4.1.
2. **Scribed full-scribe (Scandinavian) wall:** each log is scribed to fit the one below along its full length with a continuous groove cut on its underside, so it sits tight on the log below without a gap. It needs time and a scribe, but the wall is tight and needs little chinking.
3. **Dovetail or V notch (hewn logs):** logs are hewn flat on two faces and the corner is cut as a dovetail, the upper log locking the lower and holding the wall against spreading. It needs a broad axe and skill.
4. **Rules for any notch:** cut the notch on the underside so that water runs off; do not cut deeper than one third of the log's diameter or you weaken it; leave a log's top surface slightly rounded so rain does not pool in the joint; coat the cut ends with pitch or oil. Logs should never be notched on the upper face where they will hold rain. [UNVERIFIED]
5. **Test fit** each notch dry; adjust with the axe and chisel. A tight, gap-free notch is half of a warm wall.

### 5.5 Raise the walls

1. Lay the first course on the sill. Check level at every corner.
2. For each course: roll the log up two skids, set it in place, scribe it to the one below, roll it back, cut the groove and notches, set it again.
3. Pin every course with two wooden pegs per log (25 mm hardwood in a 25 mm hole bored through the log into the one below, at 1 m spacing). Pegs keep the wall from twisting and walking.
4. Between courses lay a roll of moss or a strip of felt moss along the groove before setting the log. The moss is the first seal.
5. Leave openings for door and windows: at the window and door lines, cut the logs after the wall is up, not before. Use a straight-edge to mark; saw down; fit a plank frame ("buck") nailed or pegged to a vertical tongue at the log ends, so the wall can settle past the frame without crushing it (section 5.6). Leave 5 to 8 cm of loose fill (moss) above the frame so that the wall can drop.
6. Keep the wall level at all times; check with the water level every third course.

### 5.6 Allow for settling

A new log wall loses height as logs dry and bed down. The settling is a few per cent of height in the first one or two years [UNVERIFIED]. Leave a gap above every door and window frame, hang the doors loosely, and leave the stovepipe and chimney on a floor-free arrangement that can slide, with a collar a hand's breadth (not nailed to the ceiling), so that the settling does not crush them or tilt the stove. If green logs were used, check the gaps monthly in the first winter.

### 5.7 Build the roof

1. Set a top plate on the end walls and the ridge on posts. Choose a pitch of 30 to 45° [UNVERIFIED] so snow slides in a steady shed rather than building a deep load; or a low pitch with a roof you intend to keep shovelled.
2. Lay rafter poles from ridge to eave at 60 to 80 cm spacing; notch each at the plate; peg them. Lay horizontal poles or boards across them ("purlins"), and then cover.
3. Cover with a layer of birch-bark sheets overlapped from eave to ridge (water-shedding), then 10 to 15 cm of sod or clay on top, or a layer of split shakes or bark shingles (ch 11). Keep sod roofs for low-pitch roofs; the moisture weighs and must be accounted for (section 6.7). [UNVERIFIED]
4. Extend the roof 40 to 60 cm past the walls so that dripping water and snow slide clear and the logs stay dry.
5. Make a ceiling of boards or poles across the beams; this is where the ceiling fill goes. Leave a firm walking line through the loft and a hatch above the stove for inspecting the chimney.
6. A fire gap: a stovepipe passing through the ceiling and roof is set in a non-combustible collar with a gap of the clearance given in ch 5, fill kept back, and a rain collar above. Never pack fill against the pipe.

### 5.8 Chink the walls

1. When the walls are up and the roof is on, but before frost: pack dry moss into every gap and joint, tightly, with a wooden paddle, inside and outside. Pack the moss hard; a loose pack leaks.
2. Over the moss on the outside, apply a layer of clay or a clay and sand mix, pressed in with a trowel, and finish as a bevel so water sheds. Clay on the outside sheds wind; do not cover the moss on the inside. A mixture of clay with chopped dry grass helps hold it. [UNVERIFIED]
3. Re-check the chinking each autumn (section 12). Clay cracks as logs move.

### 5.9 Standard, resource-constrained and emergency variants

- **Standard:** dry logs, scribed or saddle-notched, pegged courses, moss and clay chinking, 200 mm or more of ceiling fill, windows with night panels, and a stove with a chimney that draws.
- **Resource-constrained:** green logs, saddle notches, a low sod roof, moss chinking only. Expect more settling and leakage; fix the ceiling and the draught first because these cost labour only (section 7).
- **Emergency:** if the winter is already on you and no cabin exists, build a half-sunk or banked shelter, a lean-to of poles and boughs with a fire in front, or a small log hut of 2 × 3 m (about a third of the floor area, so the heat is concentrated). See ch 2 and A01 ch 4. Heat a small room first: you can add a second room after the freeze.

## 6. Formulas and worked examples

### 6.1 Conductivity of wood across the grain

For moisture x below 25 %, G above 0.3, near 24 °C, in W/m/K: k = G × (B + C × x) + A, with A = 0.01864, B = 0.1941, C = 0.004064. G is specific gravity based on oven-dry mass and volume at moisture x (USDA Forest Products Laboratory, FPL-GTR-282, Wood Handbook ch. 4, eq. 4-17, per the draft's source list, not re-opened). Actual conductivity may differ by up to 20 % from the equation.

Worked example, white spruce, G = 0.37, x = 12: k = 0.37 × (0.1941 + 0.004064 × 12) + 0.01864 = 0.37 × 0.24298 + 0.01864 = 0.1085 W/m/K (the table prints 0.11).

Heat flows 1.5 to 2.8 times faster along the grain than across it (FPL); this matters for log ends at corners, which lose more than the wall face.

### 6.2 Resistance and U for a layer stack

R_layer = t / k. U = 1 / (R_in + sum of R_layer + R_out). Surface film resistances used here: R_in = 0.12 and R_out = 0.03 m²·K/W (standard building-physics values, not re-verified in this run; wind lowers R_out) [UNVERIFIED].

Worked example, the wall. A 0.20 m white spruce log with k = 0.11: R = 0.20 / 0.11 = 1.818. Total = 1.818 + 0.12 + 0.03 = 1.968. U = 1 / 1.968 = 0.508 W/m²/K. The cabin is 4 m × 5 m with walls 2.4 m high: gross wall area = 2 × (4 + 5) × 2.4 = 43.2 m²; less windows 0.96 m² and a door 2.0 m² gives net 40.24 m². UA(walls) = 40.24 × 0.508 = 20.45 W/K.

Wall thickness check (my extra arithmetic, k = 0.11, same films, net wall 40.24 m²): 0.15 m gives R 1.36 and UA 26.6; 0.20 m gives 1.82 and 20.45; 0.25 m gives 2.27 and 16.6; 0.30 m gives 2.73 and 14.0 W/K. Thicker logs help the wall but the wall is not the largest loss in a plain cabin (Table 4.2).

Assumptions: chinking treated as wood; no thermal bridge at corners; no snow-bank credit. Real walls are leakier; use the air term.

A 0.20 m log wall gives RSI about 1.8 (about R-10 in imperial units). Most cabins are limited by the ceiling, the air leakage and the openings, not the logs.

### 6.3 Air leakage

UA(air) = 0.335 × ACH × V, where ACH is air changes per hour and 0.335 W·h/m³/K = 1.2 kg/m³ × 1005 J/kg/K ÷ 3600 (the same constant as A01 ch 6's cold-refuge heat balance). Worked example: ACH 0.5, V = 48 m³ (4 × 5 × 2.4): 0.335 × 0.5 × 48 = 8.04 W/K. ACH values here (0.3 for a tight cabin to 1.5 for a loose one) are planning assumptions, not measurements [UNVERIFIED].

### 6.4 Other parts (planning assumptions)

- **Window:** 4 mm glass (k = 1 W/m/K, FPL's quoted value for glass) with films gives U about 6.5. With a 50 mm board panel closed over it at night, R rises by 0.05 / 0.11 = 0.45; no credit is taken for the air gap.
- **Door:** 40 mm plank: R = 0.04 / 0.11 = 0.36.
- **Ceiling:** 25 mm boards plus loose fill of thickness t and conductivity k_fill: R = 0.025 / 0.11 + t / k_fill. **k_fill = 0.05 W/m/K is an assumed planning value, not sourced.** Table 4.4 shows the sensitivity.
- **Floor:** loss = floor area × 0.6 W/m²/K × 0.5 (half the air difference). Both numbers are assumed, not sourced.

### 6.5 From UA to wood

Q (W) = UA × (T_in − T_out) minus internal gains. Each person gives about 80 to 100 W (A01 ch 6); subtract only if you trust the number.

Wood per day (kg air-dry) = Q × 86 400 / (η × Hu × 10⁶), with Hu the net heat of the wood as burned in MJ/kg and η the stove efficiency.

Hu two ways: Eberhard (University of Cape Town, 1988): Hu = (1868 − 2.4 m) / (100 + m) MJ/kg, with m the moisture on a dry basis in per cent; and the A01 form (from FAO): Hu = 18.5 (1 − w) − 2.44 w, with w the moisture on a wet basis. At 20 % wet basis (m = 25): 14.46 against 14.31 MJ/kg, 1.1 % apart. Use 14.3 below. At w = 0.15: 15.4; at w = 0.30: 12.2; at w = 0.50: 8.0 MJ/kg.

Season wood (kg) = UA × HDD × 86 400 / (η × Hu × 10⁶), where HDD (K·day) is the sum over the season of (target indoor temperature − daily mean outdoor temperature), counting only days when that is positive. Count it from your own log. The values 3000 to 6000 K·day below are illustrative.

**Worked example.** The cabin with 200 mm ceiling fill, windows without panels, ACH 0.5 has UA = 49.2 W/K (Table 4.3 case 3). At -30 °C outside and 15 °C inside, ΔT = 45 K and Q = 49.18 × 45 = 2213 W. With η = 0.45: kg/day = 2213 × 86 400 / (0.45 × 14.312 × 10⁶) = 191 203 200 / 6 440 400 = 29.7 kg/day. Add the water wood from ch 3 (about 4 to 10 kg per day for a household at -30 °C, depending on stove efficiency) to get the whole day's fuel.

### 6.6 Volume and weight of wood and logs

Density of air-dry wood = 1000 × G × (1 + u) kg/m³ (reproduces FPL Table 4-6 at 12 %: G 0.42 gives 470 kg/m³ against 29.4 lb/ft³ = 471). For aspen (G 0.40) at u = 25 % moisture: 500 kg/m³.

Script values: G 0.37 gives 414 kg/m³ at 12 % and 463 at 25 %; G 0.40 gives 448 and 500; G 0.43 gives 482 and 538; G 0.45 gives 504 and 563.

Stacked volume = solid volume ÷ solid fraction. A01 ch 5 cites about 0.62 (79 ft³ solid in a 128 ft³ cord, UW-Extension). Worked: 3299 kg ÷ 500 = 6.60 m³ solid; ÷ 0.62 = 10.6 m³ stacked; ÷ 3.62 m³ per cord = 2.9 cords.

**One wall log.** A log of 0.20 m mean diameter and 5 m long has volume π × 0.10² × 5 = 0.157 m³; at 450 kg/m³ (air-dry spruce) that is about 71 kg, and green logs weigh 40 to 100 % more [UNVERIFIED as a ratio]. A 6 m sill or a ridge pole of 0.30 m mean diameter has volume π × 0.15² × 6 = 0.424 m³ and weighs about 190 kg dry and 300 kg or more green. These are the loads your skids and your people must hold.

The cabin's walls (net 40.24 m² at 0.20 m thick) hold about 8 m³ of wood, or roughly 3.6 t at 450 kg/m³ air-dry, before roof and floor [my arithmetic, [UNVERIFIED] density for your logs].

### 6.7 Snow on the roof

Snow load per m² of roof area = snow depth × density. At 250 kg/m³ and 1 m depth: 250 kg/m², or 2.45 kPa. For a 20 m² roof plan area with a pitch factor of about 1.1, that is about 5.5 t sitting over the room at 1 m depth. (At 150 kg/m³: 150 kg/m² and 1.47 kPa; at 400 kg/m³: 400 kg/m² and 3.9 kPa; rain on snow raises density.) A sod roof adds its own weight, often 100 to 200 kg/m² wet [UNVERIFIED]. **The arithmetic does not tell you the span your poles can carry.** There is no span table for log rafters here; for a roof that spans more than about 4 m, or carries sod, take advice from builders in your area, A07 ch 7 and A06 library v06 c3, build at a steeper pitch, and keep it shovelled. If the roof sags or creaks, leave the cabin.

## 7. Tables (from the script; assumptions as in 6.4)

**Table 4.2: UA by part, baseline cabin (no ceiling fill, ACH 0.5, floor 20 m²), W/K**

| Part | UA |
|---|---|
| Walls | 20.45 |
| Windows | 6.23 |
| Door | 3.89 |
| Ceiling, 25 mm boards only | 53.01 |
| Floor | 6.00 |
| Air leakage | 8.04 |
| **Total** | **97.6** |

**Table 4.3: effect of fixes, total UA W/K**

| Case | UA |
|---|---|
| 1 boards only | 97.6 |
| 2 + 100 mm fill | 53.0 |
| 3 + 200 mm fill | 49.2 |
| 4 + 300 mm fill | 47.7 |
| 3 + night panels on windows | 44.5 |

The first 100 mm of ceiling fill removes 45 % of the heat loss; the next 100 mm removes 7 % of what is left. **Seal and insulate the ceiling before anything else.**

**Table 4.4: sensitivity to the assumed fill conductivity (200 mm fill), UA W/K**

| k_fill, W/m/K | 0.04 | 0.05 | 0.07 | 0.10 |
|---|---|---|---|---|
| UA | 48.3 | 49.2 | 50.8 | 53.0 |

**Table 4.5: sensitivity to air leakage (200 mm fill, no panels), UA W/K**

| ACH | 0.3 | 0.5 | 1.0 | 1.5 |
|---|---|---|---|---|
| UA | 46.0 | 49.2 | 57.2 | 65.3 |

Reducing leakage from 1.5 to 0.5 ACH saves 16.1 W/K, more than all window panels (4.7 W/K). Loose log walls can double the leakage term.

**Table 4.6: wood per day, UA 49.2 W/K, indoor 15 °C, air-dry wood 14.3 MJ/kg, kg per day**

| Outdoor, °C | Q, W | η 0.30 | η 0.45 | η 0.60 |
|---|---|---|---|---|
| -10 | 1230 | 24.7 | 16.5 | 12.4 |
| -20 | 1721 | 34.6 | 23.1 | 17.3 |
| -30 | 2213 | 44.5 | 29.7 | 22.3 |
| -40 | 2705 | 54.4 | 36.3 | 27.2 |

**Table 4.7: wood per season, same cabin, illustrative degree-days, kg air-dry**

| HDD, K·day | η 0.30 | η 0.45 | η 0.60 |
|---|---|---|---|
| 3000 | 2969 | 1979 | 1485 |
| 4000 | 3959 | 2639 | 1979 |
| 5000 | 4948 | 3299 | 2474 |
| 6000 | 5938 | 3959 | 2969 |

An open fire at η 0.30 needs 50 % more than a tight stove at 0.45, and twice as much as 0.60. The middle value of 3299 kg is about 2.9 cords at the stated density, in line with the 2 to 4 cords a cold-country household is usually told to expect (A01 ch 5; [UNVERIFIED] as a regional figure). Cutting, splitting, drying and stacking the wood are in ch 5 and ch 9; the real cost is labour.

**Table 4.8: what the heat budget says to do first (rank by UA saved per day of work)**

| Order | Action | UA saved, W/K | Cost |
|---|---|---|---|
| 1 | Fill ceiling with 200 mm dry fill | about 48 (from 97.6 to 49.2) | A few days of gathering and drying |
| 2 | Stop air leaks: moss and clay, door seals | up to 16 (ACH 1.5 to 0.5) | Labour and clay |
| 3 | Night panels on windows | 4.7 | Boards and a day |
| 4 | Thicker or double wall (0.30 instead of 0.20 m) | 6.4 (20.45 to 14.0) | Whole new wall |
| 5 | Bank snow or sod against base and skirt the floor | Not computed | Labour |

(Items 1 and 2 in separate cases: the table shows each against the baseline of its own case. Item 4 is my arithmetic and an unrealistic change to make after the cabin is built.)

## 8. Inspection and tests

- **Daily log**, one line per day on paper: date, outdoor temperature morning and evening, indoor temperature at bedtime, kg of wood burned (count armfuls × a weighed armful), wood species and moisture class, chimney checked yes or no. Weekly: total kg ÷ total HDD gives the measured kg per K·day; compare with Table 4.7 and refit η (A01 ch 5 method).
- **Draught test:** on a calm cold day hold a candle or a feather at log joints, door and window edges; flame movement marks leaks to fill. Do not use an open flame near fill or dry moss; use a feather or a thread of smoke from a safe taper held away from fill.
- **Direct UA test (best test):** burn a known mass of dry wood for 24 hours in steady cold, record mean indoor and outdoor temperature; UA is about (mass × Hu × η × 10⁶ / 86 400) ÷ ΔT. η is still uncertain, so use this only to compare before and after a repair.
- **Wall tests:** with a long level or plumb line, check each wall for lean and bow once a month the first winter. Test the corners for gaps; check that door and window frames still open.
- **Roof tests:** measure the depth of snow on the roof after each fall and note signs of sag; press a hand against the ceiling poles at the middle of each span: any new deflection is a warning.
- **Sill check:** probe the sill with an awl in autumn: a soft spot that takes the awl deeper than 5 mm is rot [UNVERIFIED as a threshold].

## 9. Making and testing ceiling fill

You can compare two fills with no instrument. Build two identical open-top boxes of boards, 200 mm deep and the same floor area. Fill one with the candidate and one with a reference (dry moss). Put the same weight of warm water (about 1 L at 50 °C in a sealed jar) in the centre of each and cover. Read the jar temperature after a fixed time in the same cold place. The fill that holds the temperature longer has the lower conductivity. This ranks materials; it does not give k. Keep fills dry: wet fill loses most of its value (conductivity rises with moisture for wood per FPL; for fills it is unverified).

Dry fill in the ceiling is a fire hazard. Keep it clear of the stovepipe and chimney by the clearances of ch 5; use a non-combustible barrier (clay, stone slab or metal collar) round the pipe where it passes through the ceiling.

## 10. Seasonal calendar for building and heat

| Month, phase | Task |
|---|---|
| June to August, short warm summer | Cut and peel logs; gather moss; dig sill piers; build walls and roof; chink with clay while it will dry; gather ceiling fill and let it dry |
| September | Finish the roof and ceiling fill; chink outside; hang doors; test the stove draw and chimney; fill the woodshed; skirt the floor with sod |
| October to November | Re-chink as logs shrink; panel the windows; bank sod or snow round the base; stock the wood for the year |
| December to February, deep cold | Keep the daily log; check roof and snow depth after each fall; check the chimney; keep leaks sealed; do not open the roof except for emergency |
| March | Watch roof for meltwater and ice; clear the eaves of ice; check for frost damage at corners |
| April to May, break-up | Re-chink; renew compacted fill; dry the loft; fix leaks; check sills for rot as the ground thaws |

[UNVERIFIED as dates: general phases for the northern forest; replace with your own record.]

## 11. Hazards, warning signs and what to do

| Hazard | Early signs | What to do |
|---|---|---|
| Roof overload | Creak, sag, new ceiling cracks, doors jam, drips | Everyone out; clear snow from edges, from a ladder, not from the roof; do not sleep inside until the roof is shored with posts and checked |
| Wall collapse during raising | Racking, a log that rolls, a pin that tears out | Clear the area; pin every course; use snubbing ropes |
| Chimney fire | Roaring in the pipe, sparks, red-hot pipe | Close the stove damper; do not pour water on a hot pipe; get out and watch the roof and ceiling fill; see ch 5 |
| Carbon monoxide | Headache, nausea, drowsiness, sleepy children, a smoky room | Open doors and windows; move the sick into fresh air; do not light the stove again until the chimney is checked; A01 ch 6 |
| Cold injury | Pale waxy skin, numbness, shivering, confusion | A01 ch 8 |
| Frost and condensation | Frost on inner log faces; ceiling dripping | Reduce humidity sources (do not dry wet clothes indoors in a cabin that is tight); keep a vent crack; see section 12 |
| Wood runs short | The woodpile at a mid-winter mark below plan | Heat a small room first (A01 ch 4); burn the driest wood; see section 13 |
| Rot at the sill | Soft wood, fungus, a tilting stove | Replace the sill log; do not use the stove until level and firm |
| Fire from fill | Smell of burning, smoke from the ceiling | Out; bucket and snow; A01 ch 5; ch 6 |

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Wood use far above Table 4.6 | Leakage, wet wood (Hu 12.2 MJ/kg at w = 0.30 and 8.0 at 0.50), low η from a leaky stove, ceiling never insulated | Fill ceiling; re-chink; split and dry wood; check the stove for leaks |
| Frost on inner log faces; ceiling dripping | Warm moist air reaching cold surfaces | Reduce indoor humidity; keep a little ventilation (A01 ch 6) |
| Ceiling fill compacted or wet | Roof leak, settled fill | Repair the roof; renew the fill |
| Cold floor | Cold from ground; no skirt | Skirt the outside of the base with snow, sod or fill; raise the bed or sleeping platform |
| Stove tilts or pipe bends | Wall or sill settling | Reset the stove; leave the pipe sliding; see section 5.6 |
| Doors and windows jam | Settling of walls onto fixed frames | Cut the frame back; leave a settling gap; see 5.6 |
| Wall bows outward | Roof thrust or poor pinning | Tie the wall plates with a cross-beam; pin and brace |
| Damp patches in walls | Poor roof overhang or clay cracked | Re-clay; extend the eave |

## 13. Four operating conditions

- **Standard:** ceiling filled to 200 mm or more, draught-sealed logs, night panels on windows, a tight stove (η about 0.45 to 0.60, assumed), air-dry wood at w about 0.20, a wood log kept. Use Tables 4.6 and 4.7 as the plan and keep a one-season reserve.
- **Resource-constrained:** mixed species, partly seasoned wood (w about 0.30: Hu 12.2 MJ/kg, about 17 % more wood than at w = 0.20), open fireplace η about 0.30 (assumed): expect about 50 % more wood than the middle column of Table 4.7. Fix the ceiling and chinking first because they cost labour only.
- **Emergency:** wood is short. Heat only a small inner space (A01 ch 4: a room within a room; hang blankets or bark mats; sleep together), take the Table 4.6 column from your own measured η, burn the driest wood first.
- **Last resort:** no stove and little wood: use the body-heat budget of A01 ch 4 and ch 6; keep one person awake; no combustion in a closed room without a working chimney; plan to move to a better-supplied site (a decision rule, not a calculation; ch 10).

## 14. Maintenance

Re-chink log joints each autumn before frost; re-check window panels and door seals; renew compacted ceiling fill; probe the sill; reset the stove and pipe after settling; keep the log and the stacked wood volume recorded; clean the chimney on the schedule of A05 ch 5 and ch 5 of this volume; keep roof overhangs clear of ice; re-clay the outside at the end of the first summer.

## 15. Resource use

About 20 to 30 kg of air-dry wood per day at -30 °C for a 20 m² cabin with a ceiling filled and a stove at η 0.45 (Table 4.6); 2 to 4 t per season (Table 4.7, illustrative degree-days); about 3 cords stacked. Add the fuel for water (ch 3). Building the shell takes roughly 60 wall logs, 20 to 30 rafters and poles, and several weeks for a small party [UNVERIFIED]; the real cost is labour in cutting, hauling and splitting.

## 16. Quick-reference table (print on one page)

| Item | Value or rule |
|---|---|
| Wall conductivity (spruce, 12 %) | 0.11 W/m/K; 0.20 m wall gives U 0.51 W/m²/K |
| UA, 4 × 5 × 2.4 m cabin, boards only | 97.6 W/K |
| UA with 200 mm ceiling fill, ACH 0.5 | 49.2 W/K |
| Heat air constant | 0.335 W·h/m³/K |
| Q at -30 °C (indoor 15 °C), UA 49.2 | 2213 W |
| Wood per day at -30 °C, η 0.45 | 29.7 kg |
| Wood per season | 2 to 4 t (3 cords); illustrative |
| Net heat of wood | 15.4 / 14.3 / 12.2 / 8.0 MJ/kg at 15 / 20 / 30 / 50 % |
| Fix first | Ceiling fill; then leaks; then window panels |
| Snow on roof at 1 m and 250 kg/m³ | 250 kg/m²; 2.45 kPa |
| Settling | Leave a gap above frames; unpinned pipe |
| Stay out | Of a cabin with a sagging roof, a cracked ridge, or no proved chimney |

## 17. Cross-references and figure list

Cross-references by volume and chapter: B02 ch 2, 3, 5, 6, 9, 10, 11, 12; A01 ch 4, 5, 6, 8; A03 ch 2; A05 ch 5, 7; A07 ch 4, 7; A06 library v06 c1, c2, c3, c6; A04 library v04 c1; B11 ch 4 (heating).

**Figure 4.1: Log corner notches.** Isometric views of the saddle notch, the full-scribe notch and the dovetail on one corner each, with the rule "notch on the underside, shallow groove on top" marked, and a peg through two logs.

**Figure 4.2: Wall and roof section.** Cross-section of the cabin: stone pier, tamarack sill 20 cm above ground, log wall 0.20 m thick with moss and clay chinking, window with night panel, floor skirt, rafters, bark and sod roof, ceiling boards with 200 mm of fill, a non-combustible collar round the stovepipe with the fill held back, a snow line on the roof marked at 1 m.

**Figure 4.3: Heat-loss table and bar chart.** Bars of UA by part for four cases: boards only, 100 mm fill, 200 mm fill, 200 mm fill with night panels; a fixed 0 to 100 W/K axis, grayscale patterns, numbered case labels (the draft's figure B02-F02, `development/illustrations/B02/B02-F02-cabin-heat-loss-bars.svg`, not re-opened here).

**Figure 4.4: Settling gap.** Detail of a door frame with a tongue in the log ends, a 5 to 8 cm gap of moss above, and a sliding stovepipe collar.

**Figure 4.5: Raising a log.** Side view of two skids, a log and a snubbing line round a post, with the "stand clear" zone marked.

## 18. Sources and verification notes

### Sources

- Dated draft: `development/B02/B02-ch-cabin-heat-20261203T202002Z-log-cabin-heat-loss-and-winter-wood-supply.md` (sections 1 to 18). Its source list, not re-opened in this run: USDA Forest Products Laboratory, Wood Handbook ch. 4 (FPL-GTR-282, 2021): eq. 4-17, Table 4-7, structural softwood 0.10 to 0.14 W/m/K, glass 1, mineral wool 0.036, the along-grain factor 1.5 to 2.8, Table 4-6b density; A. A. Eberhard, University of Cape Town, 1988 (net heat formula; South African species, not boreal samples); A01 ch 5 (FAO net-heat form and the 0.62 stacked fraction from UW-Extension).
- Calculation script: `review/calc/B02_cabin_heat_calc.py`, re-run 2026-12-05, assertions pass; every table in sections 6 and 7 matches the output. Extra arithmetic in this run (not saved as a script): wall thickness check, log weights, snow load, log counts, the 6.40 m diagonal.
- The log-building steps (sections 3.3, 5.1 to 5.8) were written without a source or a re-run and are general practice, not checked.
- No web lookups in this run.

### Verification notes ([UNVERIFIED] items, safety-critical first)

1. [UNVERIFIED] Roof strength and snow load: there is no span table for log rafters or for sod roofs in this chapter; pitch (30 to 45°), spacing (60 to 80 cm), sod weight (100 to 200 kg/m²) and snow density values are not sourced. Treat as untested. A07 ch 7 and local builders govern.
2. [UNVERIFIED] Ceiling fill and stovepipe clearances: no clearance number is given here; ch 5 and A05 ch 5 govern. The fill's conductivity (0.05 W/m/K) is assumed.
3. [UNVERIFIED] Carbon monoxide risk of tighter cabins: the draft's statement; ACH values (0.3 to 1.5) are assumed, not measured.
4. [UNVERIFIED] Log handling, skid slope and crew size (section 1): general practice, not sourced.
5. [UNVERIFIED] Permafrost advice (section 5.1): the draft did not cover it; piers and ventilated airspace are general practice.
6. [UNVERIFIED] Notch depth (one third of the log's diameter), notch types and pegs, sill species, rot threshold of 5 mm and sill height of 20 cm: general practice, not sourced.
7. [UNVERIFIED] Species notes (tamarack rot-resistant, balsam fir poor, birch rots in a wall); tamarack and birch conductivities not in the table pages read.
8. [UNVERIFIED] Surface film resistances (0.12 and 0.03), floor-loss model, stove efficiencies (0.30, 0.45, 0.60), illustrative degree-days, the effect of cold on wood conductivity (slightly conservative at -30 °C, not quantified), wind, snow banking, hand-chinked wall performance.
9. [UNVERIFIED] Settling of a few per cent of height, frost depth, snow depth on roof, the 2 to 4 cord regional figure, labour and log counts.
10. [UNVERIFIED] Green-to-dry weight ratio of logs (40 to 100 % heavier), and the weights of logs in 6.6 (my arithmetic with assumed density).
11. [UNVERIFIED] Season dates in section 10.
12. Independent re-run of the calculations by a second reviewer is still pending (the draft's note); this run re-ran the author's script only.

### Inconsistencies noted in the draft

- The draft cites "original Vol01 Ch2 (shelter)" and "original Vol01 Ch3 (fire, stoves, chimneys)", which are not the fixed A volume numbers; this chapter replaces them with A01 ch 4, ch 5 and ch 6 and A05 ch 5.
- The draft's cross-reference to "B03 cold budget" (a volume that is not the boreal one) and to "D10 balance" is dropped; the cold budget is in A01 ch 4 and ch 6.
- The draft says the heat-flow ratio along the grain is 1.5 to 2.8 and also says "most cabins are limited by the ceiling"; consistent, but the corner-loss from log ends is not in the UA model (noted above as a possible underestimate).
- The efficiency range for water melting in ch 3 (0.1 to 0.4) and the room-heater range here (0.30 to 0.60) differ because a pot loses more than a room heater; measure your own.
- The draft's open item on a cabin cross-section drawing is mapped to Figure 4.2.
- Wall thickness comparisons in section 6.2 and Table 4.8 are added in this run and are not in the draft.
