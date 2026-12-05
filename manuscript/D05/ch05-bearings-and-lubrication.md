# D05 Chapter 5: Bearings and lubrication

Volume D05 Mechanical Engineering and Precision Manufacturing. Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run and are listed in section 21. Every worked number was computed by `manuscript/D05/calc/ch05_calc.py` (output beside it as `ch05_calc.out.txt`; items are cited below as B1, B2 and so on).

Cross-references: D05 ch 1 (shop safety, guarding, lock-out), D05 ch 2 (lifting, pressure), D05 ch 3 (fits, measuring), D05 ch 4 (shaft and key sizing), D05 ch 6 (belts, chains, couplings, which put side loads on the bearings sized here), D05 ch 12 (machine log, fault-finding), A05 ch 4 (shafts, bearings, belts, driven machines), A04 vol 4 ch 2 (forging, working hot metal), D01 ch 5 (salvaged metal), D04 ch 7 (motor bearings). Region: oil thickness depends on temperature, so section 12 matters in central Alberta winters; the rest is place-independent.

## Purpose and when to use this chapter

A bearing lets a shaft turn while something else holds it up. Every machine in this volume has several. A good bearing makes the machine easy to turn, quiet and long-lived; a poor one wastes power as heat, wears the shaft, and in the end seizes, which can break a shaft, shred a belt or stop a mill. This chapter tells you how to size, make, fit, lubricate and read the wear of **plain bearings** (a shaft turning in a hole), how to choose and look after **rolling bearings** (balls and rollers) from salvage, how to set up the housings and align a row of them, how to take **thrust** along the shaft, and how to keep everything oiled at central-Alberta temperatures.

Use it when you are:

- mounting a lineshaft, a lathe spindle, a mill shaft or a pump crank;
- replacing a worn bearing and deciding whether to make a new one or find a rolling bearing;
- choosing oil or grease from what you have;
- finding out why a machine is hot, noisy or hard to turn (also ch 12).

Where a rated, labelled bearing with a maker's load figure disagrees with a number here, the maker's figure wins. A bearing in a lifting device, a vehicle or a boiler feed is not sized from this chapter without specialist review (ch 2).

## 1. Warnings first

1. **Lock out before you touch a bearing.** Checking, oiling or adjusting a bearing on a running shaft puts your hand beside a rotating key, set screw or coupling. Stop, isolate, tag and test as in ch 1 section 11 before any hands-on work. Oil only from a **safe position** with a long-spout can, a drip feeder or a lubricator that reaches outside the guard.
2. **Loose clothing, hair, gloves and cuffs are caught by a turning shaft.** A shaft as slow as 60 rpm will wind a sleeve. See ch 1 section 4.3. Never wipe a moving shaft with a rag held in the hand.
3. **A hot bearing is a fire and a burn hazard.** Oil soaked into wood, sawdust or rags beside an overheating bearing can ignite. Keep the area clean; keep a bucket of sand and a fire plan (ch 1 section 3). Do not touch a bearing that has smoked; wait until it is cool enough to hold a hand against it for five seconds.
4. **Never pour molten metal into a wet or damp mould.** Pouring babbitt or bronze (section 6) into a mould with moisture on it can throw molten metal. Dry and preheat every mould and every tool that touches the melt, work in a ventilated place, and wear face shield, long sleeves, leather apron and boots. Do not cast lead-bearing alloys indoors without ventilation; the fume is a poison. This is a hazard of the process, not an optional extra (ch 1 section 8).
5. **Heating a rolling bearing to shrink it on a shaft** (section 8.4) must be done in oil at a measured temperature, never with a torch on the race. A bearing heated to a blue colour has lost its hardness. Beware hot oil: it can flash and burn skin.
6. **A bearing that has seized on a shaft has stored energy in the shaft and driver.** Do not try to start a machine again after a seize; free it by hand with the driver locked out, and look for the reason first (section 15).
7. **Do not use a bearing of unknown history in anything that lifts, brakes or runs near people** without the proof checks of section 9. A rolling bearing with a cracked race can break apart.
8. **Fine abrasive dust and grit are the commonest killer of bearings.** Cover them, keep dust out, and wipe grease nipples before you grease. Never mix sand, emery or valve grinding paste into a bearing "to bed it in" unless you wash it out completely afterwards (section 7.5).
9. **This chapter contains no weapon content.** Nothing here is a design for a firearm, projectile or explosive component.

## 2. Prerequisites and cross-references

- D05 ch 1 (safety) and ch 3 (fits and measuring tools: a micrometer or caliper that reads to 0.02 mm at least, and the idea of hole and shaft limits). Ch 3 gave the example H7/f6 on 25 mm: clearance 0.020 to 0.054 mm.
- D05 ch 4 for shaft diameter, stress, keys and the distinction between steady and shock loads.
- A05 ch 4 for lineshafts, the plain bearing in a hand-turned model, and the way a shaft sits in a frame. Item 057 of `development/MECHANICS-001.md` sets the model: a smooth shaft in aligned replaceable wooden bearing blocks, check free movement, side play and wear, and compare unloaded rotation before and after alignment. That item says loaded bearing dimensions and lubricant compatibility need separate review; this chapter is that review at workshop level, and it too is not specialist-checked.
- A04 vol 4 ch 2 for forging and tempering; D01 ch 5 for judging salvaged metal.
- A07 ch 1 for the error in your measurements; A07 ch 6 for friction and work.
- D05 ch 6 for the belt side loads that decide the load on each bearing.

## 3. Materials, tools and quantities

**For a plain-bearing job on a 30 mm lineshaft (the running example of this chapter), with 90 mm bearing length:**

| Item | Quantity | Notes and substitutes |
|---|---|---|
| Shaft, ground or turned mild or medium-carbon steel | 30.00 mm, length as needed | Salvaged axle or drawn shaft; a smooth, round, straight shaft matters more than hardness (see ch 4) |
| Bearing shell: cast iron, bronze or brass sleeve | 1 per bearing, 30 mm bore, 36 mm outside, 90 mm long | Substitute: a steel sleeve lined with babbitt (section 6.2); or hardwood (section 6.1) |
| Babbitt (soft white-metal alloy, tin-rich) | about 28 cm³ per bearing, about 200 g (B14; density 7.3 g/cm³ is [UNVERIFIED]) | Substitute: scrap type metal or solder is not a substitute; it can be too soft and may contain lead (warning 4). Prefer bronze. |
| Lubricant, light machine oil | 0.5 L per bearing season | See section 11 for substitutes |
| Grease | tin of tallow-based or lime-soap grease (section 11.3) | Rendered tallow with a little beeswax |
| Bearing housing (pedestal, plummer block) | cast iron, timber, or a steel plate with bolts | Two bolts per block at least; M12 or larger for a 30 mm shaft [UNVERIFIED] |
| Shims, brass or tin sheet | 0.05 mm, 0.10 mm | Cut from sheet or foil |
| Feeler leaves or strips of paper of measured thickness | 0.02 to 0.10 mm | Shim stock; see ch 3 |
| Engineer's blue, or soot and oil | a little | For marking the bearing contact |
| Scraper (a flat file ground to a thin edge, tempered) | 1 | Scraping is in ch 10 |
| Oil can with long spout, wick or drip feeder | 1 per machine | |
| Thermometer or the "five-second hand test" | | Your hand is the thermometer; see section 10 |

**For a rolling-bearing job:** the bearing itself (section 8), a puller, a soft drift of brass or hardwood, an oil bath and thermometer for hot fitting, and clean rags. Do not hammer on the outer race of an assembled bearing to drive the inner race.

## 4. Principles: what a bearing is doing

### 4.1 Friction, wear and the oil film

When dry metal slides on metal, friction is high, heat rises, and the surfaces tear. Oil cures this by keeping the surfaces apart on a thin film. There are three regimes:

1. **Boundary:** the film is thinner than the roughness; surfaces touch; friction coefficient about 0.05 to 0.15 [UNVERIFIED]. It occurs at slow speed, at start and stop, and with poor oil.
2. **Mixed:** some touching, some film.
3. **Full film (hydrodynamic):** the turning shaft drags oil into the narrowing gap and builds pressure that floats the journal. Friction coefficient falls to about 0.005 to 0.02 [UNVERIFIED]. It needs speed, clean oil, correct clearance and enough oil.

Slow machines (a hand-turned model, a 60 rpm waterwheel shaft) never get a full film; they live in boundary lubrication, so material choice and grease matter more than oil viscosity. Faster machines (a 300 rpm lineshaft) can reach a film if the clearance is right.

### 4.2 Petroff's rule: the friction of a floating journal

For a lightly loaded journal running on a full film, the friction coefficient is approximately

μ ≈ 2π² (η N / p) (r / c),

where η is the oil viscosity (Pa s), N is shaft speed in revolutions per second, p is the bearing pressure W/(d L) in Pa, r is the shaft radius and c is the radial clearance. This is a standard approximation; it is stated here from general knowledge and not checked against a printed reference (marked [UNVERIFIED]). It tells you the useful lesson: friction **rises with oil thickness and speed and falls with pressure**, and a thicker oil is not always better.

Worked example (B4): the 30 mm shaft at 300 rpm (N = 5 rev/s), load 400 N on a 90 mm long bearing (p = 148 kPa), radial clearance 0.03 mm.

| Oil | η (Pa s) | μ | Friction torque | Power lost |
|---|---|---|---|---|
| Light machine oil, warm [UNVERIFIED] | 0.03 | 0.010 | 0.060 N m | 1.9 W |
| Heavier oil | 0.10 | 0.033 | 0.20 N m | 6.3 W |
| Cold, stiff oil (−20 °C) [UNVERIFIED] | 1.0 | 0.33 | 2.0 N m | 63 W |

The last row shows why a cold shop gives a hard-to-turn machine: not the bearing, but the oil. Section 12 gives the fixes.

### 4.3 Pressure, speed and the p·v product

Two simple numbers decide whether a plain bearing will last:

- **Projected pressure** p = W / (d L), the load divided by the shaft diameter times the bearing length (B1). For 400 N on 30 mm by 90 mm: 0.148 MPa. For 2000 N on 40 mm by 120 mm: 0.417 MPa. For 5000 N on 50 by 150: 0.667 MPa.
- **Surface speed** v = π d n / 60 (B3). For 30 mm at 300 rpm: 0.47 m/s. For 40 mm at 600 rpm: 1.26 m/s.

Their product p·v measures the rate at which friction heat is made per unit area. The planning limits in the table of section 5 [UNVERIFIED] are on p and p·v. Heat that cannot leave the bearing raises its temperature until the lubricant fails (B7, section 10).

### 4.4 Length and diameter

The ratio L/d governs how the pressure spreads and how well the bearing tolerates slight misalignment. For lineshafts, practice was L/d between about 2 and 4 [UNVERIFIED]; a bearing that is too long edge-loads when the shaft sags or the frame twists; one that is too short has a high pressure and the oil squeezes out of the ends. The running example is d = 30 mm, L = 90 mm, so L/d = 3. If you size by pressure alone (B2: 400 N at 0.7 MPa needs only 19 mm), the answer is much shorter than practice. The practical rule is **never shorter than the length that keeps pressure within limit, and ordinarily L = 2 to 4 × d for shafting**, because the length also tolerates wear, misalignment and dirt.

## 5. Choosing the bearing material and limits

Planning figures only. All are [UNVERIFIED] and are for oiled bearings at modest speed; a rated bearing with a maker's data overrides them.

| Material | Mating shaft | Pressure limit (MPa, steady) | p·v (MPa m/s) | Notes |
|---|---|---|---|---|
| Hardwood (maple, oak, lignum vitae-type), end-grain or lengthwise, oiled or soaked in tallow | steel or iron, smooth | 0.5 to 1 | 0.1 to 0.3 | Easiest to make; swells in water; chars if it runs dry; good in a wet mill with water as the lubricant if the wood is a dense, oily hardwood |
| Cast iron | steel | 1 to 2 | 0.3 to 0.8 | Self-lubricating from the graphite, hard on the shaft if dirty |
| Babbitt (tin-rich white metal) lining | steel | 3 to 5 | 1 to 2 | Soft, forgiving of dirt and slight misalignment; melts at low temperature; needs a shell |
| Bronze or brass (leaded bronze best) | steel | 4 to 8 | 1.5 to 3 | Strong and tough; common for plain bearings; needs good oil |
| Plain steel on steel | | avoid | | Seizes; only for slow pins with grease |
| Rolling bearing | steel | by maker's rating | | See section 8 |

Compare the worked loads of section 4.3: all three runs (0.148, 0.417, 0.667 MPa) are within the pressure limit of hardwood, cast iron and babbitt, and the highest p·v (0.52 MPa m/s at 40 mm and 600 rpm) is within the cast iron and bronze limits but above the usual hardwood limit. That is why the faster shaft is better in bronze or babbitt than in wood.

## 6. Making plain bearings

### 6.1 Hardwood bearing blocks (the first project; follows MECHANICS-001 item 057)

For a slow shaft (under about 100 rpm) and a modest load, a block of dense hardwood is the easiest bearing to make and replace.

1. **Choose the wood.** Dense, fine-grained, dry hardwood. Avoid knots and cracks. Cut the block with the grain running along the shaft or, better for wear, with the **end grain** facing the shaft. Soak it in tallow or oil by simmering (hot, not boiling; ventilated) for an hour [UNVERIFIED]; it will take up lubricant and swell a little, so allow for it.
2. **Mark and drill.** Mark the centre line on both faces of the block. Drill the shaft hole **0.1 to 0.3 mm over the shaft diameter** for a 30 mm shaft; wood swells, so measure again after the oil soak. Ream with a bit sharpened and run straight.
3. **Split the block in two** (cap and base) along the shaft centre line if the shaft cannot be end-fed. Drill the bolt holes through both halves, with a small gap (shim) between the halves so the cap can be brought down as it wears.
4. **Assemble** with the shaft in, cap bolted down just snug. Turn by hand: it should rotate freely with no binding and no clatter.
5. **Test** for free movement, side play and wear before loading it, as MECHANICS-001 item 057 sets: turn the shaft unloaded, then compare unloaded rotation before and after aligning the blocks.
6. **Run in** at a quarter load for the first hour, with generous oil, and check for heat (section 10).

Failure modes of wood: swelling and seizing in damp air; charring if it runs dry; compression and loss of fit as the fibres wear. Expect to renew a block yearly in constant use [UNVERIFIED].

### 6.2 Babbitt-lined bearings

Babbitt is a soft, low-melting white alloy lining poured into a shell. Its virtue is that dirt embeds into it, and a hot spot melts the lining instead of cutting the shaft. It is the ordinary lineshaft and engine bearing.

1. **Make the shell** from cast iron, bronze or steel pipe with a bore larger than the shaft by twice the lining thickness: for a 30 mm shaft and a 3 mm lining, bore the shell to 36 mm (B14: lining volume 28 cm³, about 200 g). Cut **dovetail grooves** or drill holes in the shell's bore so the lining cannot turn or slip.
2. **Prepare the surfaces.** Clean to bright metal and tin the shell with flux and a thin layer of the alloy, or the babbitt will not bond. Do this in a ventilated place (warning 4).
3. **Set up the mould.** Put the **shaft or a dummy mandrel of the exact shaft diameter** (or 0.1 mm over for finishing allowance, the choice depends on whether you will scrape) centred inside the shell on end, blocked with clay or sheet metal at both ends, with a funnel gate at the top. **All parts must be dry and preheated** (warning 4).
4. **Melt and pour.** Melt the babbitt to a temperature just above its melting point (the exact figures depend on the alloy; do not overheat; use a thermometer or a pine stick that just chars [UNVERIFIED]). Pour in one steady stream, so no cold shuts form.
5. **Cool slowly, then break out** the mandrel, trim, and **bore or scrape** the lining to size.
6. **Fit with a scraper:** mark the lining with blue on the shaft, turn, and scrape the high spots until contact is at least 70 % over the loaded half of the bore [UNVERIFIED]. Cut **oil grooves** that run along but never to the ends of the bearing so oil is held in rather than pumped out (section 7.3).
7. **Clearance.** Aim for diametral clearance of about 0.001 d [UNVERIFIED], 0.03 mm for the 30 mm shaft (B5); with the example of ch 3 (H7/f6, 0.020 to 0.054 mm) as a reference range. Measure the shaft and the bore, then shim.

Cautions: do not overheat babbitt (it becomes oxide and brittle); do not pour onto a wet shell; scrap alloys of unknown composition can contain lead and may not bond.

### 6.3 Bronze and brass bushings

A bronze sleeve pressed into a housing is a sturdier bearing. You can turn a bush from a salvaged bronze or brass bar (valves, fittings, lamp bases) if it is clean and free of cracks.

1. **Turn the outside** to a press fit in the housing (ch 3: H7/p6 or similar light interference; a 36 mm bore wants about 0.02 to 0.04 mm interference [UNVERIFIED]).
2. **Bore** to the shaft size plus the clearance. Face the ends.
3. **Press in** with the housing warm and the bush cold, or use a drift and a hand press. Do not hammer directly on a bronze bush; use a soft block.
4. **Finish bore** with a reamer or scraper, or re-bore in place to ensure alignment (section 9).
5. Cut oil grooves in the bush: a **spiral or figure-of-eight groove** across the unloaded half spreads oil along the length (section 7.3).
6. Fit a **retaining pin or grub screw** into the housing so the bush cannot turn.

### 6.4 Split bearings and adjustment

For heavy shafts, a **split bearing** (cap and base) lets you bring the halves together as they wear. Keep a **shim stack** between the halves (0.05 mm leaves), peeling off a leaf to take up wear. After each adjustment, turn by hand and tighten the cap bolts evenly and equally; a bearing nipped up too hard will heat (section 10).

## 7. Lubricating plain bearings

### 7.1 What the lubricant has to do

It must (a) form a film, (b) carry away heat, (c) keep dirt and water out, (d) not corrode, and (e) stay in the bearing. A bearing needs a **steady small supply** rather than a big dose.

### 7.2 Methods of supply

| Method | How it works | Use |
|---|---|---|
| Hand oiling with a can | You squirt oil in at intervals | Slow, intermittent machines; poor in practice for continuous running |
| Drip (needle or sight-feed) lubricator | Oil drops from a reservoir at a set rate | Lineshafts, engines; 5 drops per min of 0.05 mL is only 15 mL/h (B13) |
| Wick feed | A strand of wool or cotton draws oil from a cup by capillarity | Small shafts; stops if the wick clogs; trim wicks [UNVERIFIED] |
| Oil ring | A loose ring rides on the shaft and dips into a sump, carrying oil up | Medium-speed shafts; the ring must turn freely; a ring that sticks is a sign of a problem |
| Oil bath | The bearing sits in oil | Slow heavy shafts |
| Grease cup | A cap that is screwed down to push grease in | Slow shafts and pins, wet or dusty places |
| Total-loss | Oil runs through and is wasted | Outdoor work, small machines |

### 7.3 Grooves

The bearing carries load on one side (the "loaded half") and is relieved on the other. Cut oil grooves **in the unloaded half**, starting at the oil hole. Grooves **in the loaded half** break the film and raise pressure. **Stop every groove short of the bearing ends** by 5 to 10 mm [UNVERIFIED], so oil is held in, and bevel the leading edges of the bearing halves so they scoop oil. The oil hole should be at the top of a belted lineshaft, where the load is down (belt weight and tension) or opposite the load.

### 7.4 Starting and stopping

A plain bearing runs in boundary lubrication at starting and stopping because the film needs speed. Wear is highest then. Where possible, **oil before starting**, and avoid frequent stop-start cycles of heavy shafts. A **flywheel** coasting for minutes (ch 1 section 7) keeps the film.

### 7.5 Running in and cleaning

New bearings (especially a babbitt or bronze fitted by scraping) should run light and cool for several hours, with oil changed or flushed after the first day, because wear metal and scraping dust circulate. Keep oil covers on. **Never leave grit in the oil.** If you must lap a bearing to the shaft with abrasive, wash the shaft and bore with clean paraffin or lamp oil and dry them before assembly.

## 8. Rolling bearings from salvage

Ball and roller bearings, taken from old machines, motors, wheels, pumps, bicycles and vehicles, are among the most useful salvage. They turn with a fraction of the friction of a plain bearing at slow speed, need little oil, and take both radial and axial loads (some types). They also fail suddenly and are unforgiving of dirt, misalignment and wrong fits.

### 8.1 Kinds

- **Deep-groove ball bearing:** the common type; takes radial and some thrust load.
- **Cylindrical roller:** high radial load, no thrust.
- **Tapered roller:** radial and thrust together, usually fitted in pairs and adjusted.
- **Thrust ball:** thrust only.
- **Self-aligning ball:** tolerates shaft tilt.
- **Needle:** very thin; high load in small space; sensitive to misalignment.

### 8.2 Judging a salvaged bearing

Spin and feel each bearing clean and dry, and reject it at the first fault:

1. **Look.** Reject if the races or balls show pits, rust, blue heat colour, cracks, dents, or flaking. A bright, even track is good; dull spots are damage.
2. **Clean.** Wash in kerosene or lamp oil (away from flame) with a brush; dry with clean cloth. Do not spin a dry bearing with compressed air, which can spin it fast enough to damage it.
3. **Feel.** Hold the inner race and turn the outer slowly. It should turn smooth and quiet, with no catching, no grating, no clicks. Rock it by hand: there should be a **very small** play, not a rattle.
4. **Measure.** The markings on the face (number and maker) give the dimensions: inner diameter, outer diameter, width. Even if you cannot read the load rating, measure the bore, outside and width with calipers, and match the shaft and housing to it (section 8.4).
5. **Do not trust an unlabelled bearing for a lifting, braking or high-speed duty.** Use it for slow, light work, and test it (section 9).

### 8.3 Life and load

For a ball bearing, the basic life in millions of revolutions is approximately L10 = (C / P)³, where C is the maker's dynamic load rating and P the equivalent load. This relation is stated from general knowledge and is [UNVERIFIED]. It is the load rating cubed: a **doubling of load cuts life by a factor of 8** (B8). For C = 14 kN and P = 1.5 kN at 300 rpm, L10 is 813 million revolutions, about 45,000 hours; at P = 3 kN it is 102 million revolutions, about 5,600 hours; and a smaller bearing with C = 6 kN at P = 1.5 kN at 1200 rpm gives 64 million revolutions, about 890 hours. These figures are examples, not ratings. **For a salvaged bearing without a rating, C is unknown**; treat it as lightly loaded, and as having a short life if loaded heavily. A rule of the workshop: **a bearing of a given size should never carry more than a quarter of its rated load**, and in this chapter any load is just a planning figure [UNVERIFIED].

### 8.4 Fits and fitting

The bearing's inner race normally fits the shaft with a **light interference** (a tight, "press" fit) when the shaft turns and the load direction is fixed, and the outer race fits the housing with a **light clearance** or slide fit. The rotating race must be the tight one so that it cannot creep. In ISO terms (ch 3), shafts typically are j5 to k5 for light loads, and housings H7 [UNVERIFIED]. Practical rules:

1. Measure shaft and bore to 0.01 mm. A shaft 0.01 to 0.02 mm over the bearing bore is a typical tap-on press fit for a small bearing [UNVERIFIED].
2. **Press or tap through the race that is being fitted**, never through the balls. Press the inner race when fitting onto a shaft; the outer when fitting into a housing. Use a tube that bears only on the race.
3. For a heavier press fit, **heat the bearing in clean oil** to about 80 to 100 °C [UNVERIFIED], never over 120 °C; this expands the bore by the thermal growth of ch 3: with α ≈ 11.5 × 10⁻⁶ per K for steel [UNVERIFIED], a 30 mm bore grows about 0.03 mm for a 90 K rise (11.5e-6 × 30 × 90 = 0.031 mm, hand arithmetic; not in the script). Slide it on at once.
4. Do not hammer a bearing straight on a shaft or knock it with a steel hammer.
5. Seat the race **squarely against the shoulder**. A race cocked on a shaft will run with a wobble that destroys it.

### 8.5 Lubricating rolling bearings

Fill a ball bearing one-third to one-half full of grease [UNVERIFIED]. Too much grease causes churning and heat; too little leads to wear. Regrease by weight: roughly G = 0.005 D B grams, with D and B the outside diameter and width in mm [UNVERIFIED rule]. For D = 62, B = 16: 5.0 g; D = 80, B = 21: 8.4 g; D = 100, B = 25: 12.5 g (B9). A sealed or shielded bearing from salvage, once pried open, should be cleaned and repacked and closed again (shield replaced), or run open with greased covers.

## 9. Housing, alignment and loads

### 9.1 Side load from belts

The load on a lineshaft bearing is the weight of the shaft and pulleys plus the **belt tension on both sides combined** (T₁ + T₂). In the ch 6 example (2 kW belt at 9.4 m/s) the combined tension is about 510 N, which is a bearing load far greater than the shaft weight. Resolve the loads vertically and horizontally and take the larger. A shaft with a pulley between two bearings splits the load; with a pulley overhung the near bearing carries more than the whole.

### 9.2 Aligning a row

A row of bearings must be in a straight line, level or at the intended slope. Misalignment concentrates load at one end (B12: a 0.1 mm tilt over a 90 mm bearing, 0.064 degrees, fully closes a 0.03 mm radial clearance at one end).

1. **Rough line:** stretch a tight cord or fine wire along the intended shaft centre, and measure from it to each bearing's bore centre to 0.5 mm.
2. **Spirit level or water level:** ch 3 and A07 describe levels. Set the shaft bed level in both directions.
3. **Fine alignment with the shaft itself:** set the bearings with the shaft in, the caps loose; turn the shaft by hand; add or remove shims under each foot until the shaft turns freely with the caps just touching and **no bearing is bearing hard**. Then tighten the caps lightly and test again.
4. **Check the span.** A 30 mm steel shaft's own weight sags (B11) 1.4 mm in a 2 m span and 7.2 mm in a 3 m span; sag is proportional to the fourth power of the span. Keep bearings close enough that the sag across a bearing is much smaller than the clearance, in practice no more than about 2 m for a 30 mm shaft [UNVERIFIED].
5. **Foundation.** Bolt the pedestals to something that will not move: a masonry pier, or a heavy timber beam that does not shift with damp. A frame that sways drags the shaft out of line (ch 2, ch 12).
6. Mark the position of each bearing and shims in the machine log (ch 12) so you can reset them.

### 9.3 Thrust

A shaft may be pushed along its length by a worm gear, a screw, a bevel gear or a sloped belt. A **thrust collar** (a ring fixed on the shaft that bears against the end of a bearing) takes this. Its friction torque is μ F r_m (B10): for F = 1.5 kN at a mean radius 25 mm, oiled (μ = 0.1) the torque is 3.75 N m or 118 W at 300 rpm; dry (μ = 0.3) it is 11.3 N m or 353 W [UNVERIFIED coefficients]. That is far more loss than the journal itself, so **keep thrust small and fix the thrust on one bearing only** so the shaft is free to grow with temperature on the other.

For heavy thrust, use a **tapered roller** or a **thrust ball bearing**, or a flat face of bronze with oil grooves. Where a shaft with a thrust face must be located both ways, put the thrust on the **bearing nearest the driving load** and leave the other bearing free to slide a few millimetres.

### 9.4 Seals and covers

Keep grit and water out with felt rings, leather lips, or a labyrinth (a stepped gap). Cover every oil hole when idle with a hinged lid or cork. A **slinger** (a ring on the shaft that throws oil outward) keeps oil off belts: oil on a belt makes it slip (ch 6).

## 10. Inspecting and testing

- **Hand test.** After a run, touch the bearing housing for five seconds. If you cannot, it is over about 60 °C [UNVERIFIED]. A bearing in good condition on a fast shaft should run warm to the touch, not hot. **Using the hand test means standing near moving machinery; touch only parts that are stationary or behind a guard, or after a stop.**
- **Temperature rise.** In B7 the heat from friction in the 30 mm bearing is 1.9 W at μ = 0.01, 9.4 W at μ = 0.05 and 28 W at μ = 0.15, which on a housing area proxy of 4 d L and a convection coefficient of 10 W/m² K [UNVERIFIED] gives rises of about 18, 87 and 260 K. The last is a bearing in boundary friction that will char wood and melt babbitt; it is the signal that something is wrong.
- **Sound.** A rumble or clatter signals wear; a squeal signals a dry bearing; a regular click signals a damaged rolling element.
- **Play.** Rock the shaft by hand with the machine locked out; measure the movement with a dial or a feeler. Increase by more than about five times the original clearance (B15 example: 0.03 mm to 0.08 mm in a year is 2.7 times) calls for rescraping or replacement [UNVERIFIED].
- **Oil condition.** Gritty, dark, or milky oil means dirt or water; change it.
- **Record** each inspection in the machine log (ch 12).

## 11. Choosing and making lubricants

### 11.1 Oils

Use the **thinnest oil that holds a film**. Light machine oil suits fast, light shafts; heavier oil suits slow, heavily loaded ones. Emergency substitutes from the library (B Part 2 §2.5), best first: lighter hydraulic or gear oil; automatic-transmission fluid; then rendered animal fat or vegetable oil for **slow, low-load** bearings, which gum with time and thicken to sludge below about −10 °C [from `central-alberta-library/v05-c04-engines-machines.md`, itself marked CHECK].

Do not use used engine oil in a precision bearing without settling and filtering through fine cloth, and do not use it in a rolling bearing. Do not use water, fuel oil or lamp oil as a lubricant. Do not use vegetable oil in a bearing you will leave unused for months; it will gum.

### 11.2 Grease

Grease is oil held in a soap. It stays put, seals out dirt, and suits slow shafts, rolling bearings and wet places. It cools poorly and resists flow in the cold.

### 11.3 Making a tallow grease

The library gives "tallow plus a little beeswax, or lime-soap and oil" for open bearings [CHECK]. A workshop procedure that follows it:

1. Render fat (beef or mutton tallow) by melting gently and straining through cloth; this removes meat and water. Do the heating outdoors or ventilated; never leave it unattended, and keep water away from hot fat, which spits.
2. For about 1 kg of grease, melt 800 g of clean tallow, and stir in 100 to 200 g of light mineral or vegetable oil to soften it in winter [UNVERIFIED proportions] and **up to 50 g of beeswax** to stiffen it for summer.
3. Stir until smooth as it cools. Pour into a tin and cover.
4. Test: it should be soft enough to smear but firm enough not to run at 40 °C. If it runs, add tallow; if it cracks, add oil.
5. **Keep it clean.** Wipe the tin, use a clean stick, and keep the lid on.

Animal-fat greases go rancid and gum in months; renew annually. A lime-soap grease requires slaked lime and oil and is not described in detail here because the proportions are unverified; see D01 or the grease entries of the technical library when they are written.

### 11.4 Graphite and solid lubricants

Flake graphite mixed into grease helps slow, heavily loaded, dirty bearings and hot ones [UNVERIFIED]. Do not put graphite in a rolling bearing.

## 12. Cold-weather lubrication (central Alberta)

At −30 °C oil is many times thicker than at the shop's 20 °C. B6 uses the planning rule that viscosity roughly halves for every 11 °C of warming [UNVERIFIED]. Starting from 0.10 Pa s at 40 °C, the table gives:

| Temperature (°C) | Viscosity (Pa s) | Times the 40 °C value |
|---|---|---|
| 40 | 0.10 | 1 |
| 16 | 0.45 | 4.5 |
| −8 | 2.1 | 21 |
| −20 | 4.4 | 44 |
| −32 | 9.3 | 93 |

The pattern is the main point: expect friction torque of ten to a hundred times higher on a cold start (section 4.2: 63 W in a cold-oil bearing against 1.9 W warm). To manage it:

1. **Use thinner oil in winter** (a light or "winter-grade" oil, or add 10 to 20 % of lamp oil or kerosene to a heavier oil away from flame [UNVERIFIED]) and renew it in the autumn.
2. **Keep the bearings warm** in a heated shop, or warm a housing by the stove before starting (never by an open flame under oil).
3. **Warm up slowly:** run the machine light and slowly for several minutes before loading it, so oil thins in the bearing before the load comes on. Do not start a heavy lineshaft cold from full engine power.
4. **Choose greases for the winter:** a softer grease (more oil in the mix) for outdoor bearings.
5. **Cold steel is brittle** (ch 4 section 4.4): do not hammer on a frozen housing or bearing race, which can crack. Warm first.
6. **Rolling bearings** in a cold-start machine need the lightest grease; a stiff grease can make the bearing skid rather than roll.
7. To re-derive outside Alberta: use the local winter minimum in the same halving rule, and test the machine cold by hand turning against a spring balance on the pulley rim; record the torque as the starting benchmark.

## 13. Steps: building and commissioning a lineshaft bearing set (worked job)

**Job:** a 30 mm shaft, 3 m between end bearings, carrying a 150 mm pulley that takes 2 kW from a belt at 300 rpm (ch 6), with four babbitt-lined cast-iron bearings (L/d = 3).

1. **Lock out and tag** the drive (ch 1 section 11). Read ch 6 section 1.
2. **Compute the bearing load** (ch 6 T6: side load about 510 N on the pulley bearing, plus the shaft weight of about 54 N/m per metre [B11]). With two bearings on either side of the pulley, each takes about 300 N [UNVERIFIED, shared load]; the pressure is 0.11 MPa on 30 × 90 mm, well within the babbitt limit (B1).
3. **Set the span.** Keep bearings no more than 2 m apart (section 9.2), so four bearings are used with one at each pulley side.
4. **Measure the shaft** at three places and in two directions; record the smallest and largest. Reject a shaft out of round by more than 0.02 mm [UNVERIFIED].
5. **Make or prepare each bearing** (section 6.2 or 6.3); check clearance 0.03 mm.
6. **Mount the pedestals** on a level beam; align with cord and shims (section 9.2).
7. **Install the shaft;** fit caps, tighten the bolts a little at a time, **alternately**.
8. **Turn by hand;** it should rotate with the effort of a finger. If it drags, find the tight bearing by loosening one cap at a time.
9. **Fit oil supply** (section 7.2) and the thrust collar against one bearing only (section 9.3). Fit the guard before running (ch 1 section 9).
10. **Run empty** slowly (using a hand crank or a slipped belt) for 30 minutes; check temperatures (section 10).
11. **Run loaded** at a quarter load for an hour, then half; check heat at each stage.
12. **Re-check alignment and bolt tightness** after the first day and the first week; record in the machine log (ch 12).

## 14. Condition tiers

| Tier | Condition | Use |
|---|---|---|
| A | New, measured, scraped, lubricated, tested | Any ordinary workshop duty in this chapter's limits |
| B | Salvaged and cleaned, measured, passed hand and play tests | Slow, light, supervised work |
| C | Salvaged, unknown history, only visually checked | Models, demonstrations, tests; not for load-bearing duty |
| D | Cracked, pitted, blued, loose, or rough | Scrap; strip for parts |

## 15. Failure modes and troubleshooting

| Symptom | Likely cause | Check or fix |
|---|---|---|
| Hot bearing, smoke | Dry, too tight, dirt, misalignment, cold oil, overload | Stop, lock out, cool, check clearance, oil, alignment; compare B7 loss figures |
| Squeal | No oil, dry boundary friction | Oil; check feed |
| Rumble or growl | Worn plain bearing; damaged roller | Measure play; replace |
| Knock once per turn | Loose key; flat on the shaft; cracked race | Check key, shaft, race |
| Bearing loose in housing | Wear; wrong fit; housing worn | Bush the housing; replace |
| Shaft scored | Dirt, hard spot in babbitt, dry running | Clean; re-turn shaft; new bearing |
| Babbitt cracked or smeared | Overload; poor bond; overheating | Re-pour (section 6.2) |
| Bronze bush wiped | Starved of oil; misaligned | Check oil, alignment |
| Wood block charred | Ran dry | Replace; add oil feed |
| Rolling bearing noisy | Dirt, wrong fit, damaged race | Clean and test; replace |
| Rolling bearing runs hot | Too much grease, too tight a fit, cold stiff grease | Remove excess; check fit; use soft grease |
| Race spinning on the shaft | Fit too loose | Use a better-fitting shaft sleeve; do not use a loctite-type fix on unknown grade |
| Oil runs off or leaks | Grooves run to the ends; failed seal | Re-cut grooves; replace seal |
| Belt slips and fouls with oil | Over-oiling; leaking bearing | Fit slinger; reduce oil (ch 6) |
| Machine hard to start in the cold | Stiff oil (B4, B6) | Thin oil, warm bearings (section 12) |
| Shaft end float is excessive | Thrust collar loose | Refit and pin collar |

## 16. Maintenance

- **Daily** (running machines): oil each point as scheduled (drip feed rate, ring turning, grease cups); feel the housings after a stop; listen.
- **Weekly:** wipe each bearing; check oil level; check bolts and set screws.
- **Monthly:** check play with the machine locked out; check alignment marks.
- **Seasonally (autumn):** change to winter oil; refresh grease; test a cold start.
- **Yearly:** strip, clean, measure and record each bearing's clearance (ch 3); re-line or replace as needed.
- Log every action in the machine log (ch 12).
- Keep a clean oil store: covered, labelled, with a funnel and a cloth for each oil.

## 17. Quick-reference table

| Quantity | Rule or formula | Example from `ch05_calc.py` |
|---|---|---|
| Bearing pressure | p = W/(d L) | 400 N, 30 × 90 mm: 0.148 MPa |
| Shaft length of bearing | L = 2 to 4 d [UNVERIFIED] | 30 mm shaft: 60 to 120 mm |
| Journal speed | v = π d n / 60 | 30 mm at 300 rpm: 0.47 m/s |
| p·v | p × v | 0.07 MPa m/s (30 mm, 300 rpm) |
| Diametral clearance | about 0.001 d [UNVERIFIED] | 0.03 mm for 30 mm |
| Friction (Petroff) | μ = 2π² (η N / p)(r / c) | 0.010 (warm light oil); 0.33 (cold) |
| Heat loss | P = μ W v | 1.9 W (μ 0.01) to 28 W (μ 0.15) |
| Ball bearing life | L10 = (C/P)³ million revs | C/P = 9.3 gives 813 million |
| Regrease | G = 0.005 D B grams | 62 × 16: 5 g |
| Thrust friction | T = μ F r | 1.5 kN, r 25 mm, μ 0.1: 3.75 N m |
| Shaft sag | 5 w L⁴/(384 E I) | 30 mm steel, 2 m: 1.4 mm |
| Cold oil factor | doubles per about 11 °C of cooling [UNVERIFIED] | −20 °C: 44 times the 40 °C value |

## 18. Figure list

1. **F-D05-30.** Plain journal, loaded half and unloaded half, with the oil wedge and the position of the oil hole and grooves.
2. **F-D05-31.** Section of a split babbitt bearing in a cast-iron block: shell, dovetail grooves, lining, shims, cap bolts.
3. **F-D05-32.** Mould set-up for pouring a babbitt lining around a mandrel, with gate and clay dams.
4. **F-D05-33.** Hardwood bearing block with end-grain facing the shaft and a cap with a shim.
5. **F-D05-34.** Oil supply methods: drip lubricator, wick, ring, grease cup.
6. **F-D05-35.** Rolling bearing types in section, with the pressing tube bearing on the correct race.
7. **F-D05-36.** Aligning four pedestals with a tight cord and shims.
8. **F-D05-37.** Thrust collar and bearing, and the friction ring.
9. **F-D05-38.** Graph of oil viscosity against temperature using the halving rule, with the −30 °C region marked.

## 19. Sources

- `development/MECHANICS-001.md` item 057 (plain bearing model, free movement, side play, wear, compare unloaded rotation before and after alignment; note its reservation that loaded dimensions and lubricants need separate review).
- `central-alberta-library/v05-c04-engines-machines.md` Part 2 §2.5 (oil and lubrication: emergency substitutes, grease from tallow and beeswax or lime-soap, thickening below about −10 °C; the grease line is itself marked CHECK in that file).
- `development/D05/D05-ch1-20261204T070000Z-dimensional-control-fits-and-screw-measurement.md` section 20 (proposed chapter "bearings and lubrication"), and ch 3 of this volume for the fit values used.
- **No web lookups were made in this run. No standard (ISO 286, ISO 281, DIN, SAE, ASTM B23 for babbitt) was read.** The formulas of Petroff, projected pressure, p·v and L10 are standard mechanics stated from memory and re-run, not checked against a printed text.

## 20. Safety-critical items for the reviewer

Flag first: the allowable pressure and p·v limits (section 5), the L10 relation and the quarter-load rule (section 8.3), hot-fitting temperatures (section 8.4), babbitt pouring hazards (warning 4), and the cold viscosity rule (section 12).

## 21. Open [UNVERIFIED] items

Pressure and p·v limits for wood, cast iron, babbitt and bronze; friction coefficient bands by regime; Petroff relation and the viscosities used; clearance ratio 0.001 d; length-to-diameter 2 to 4; groove stop distance; babbitt density and melting practice; contact area of 70 %; fit classes for bearings (j5 to k5, H7) and the bush interference; hot-fitting temperature and the thermal growth figure; the one-third to one-half grease fill; the regrease formula; life exponent and the quarter-load rule; the convection coefficient 10 W/m² K; five-second hand test (60 °C); wooden block service life; viscosity-halving rule per 11 °C; tallow grease proportions; kerosene dilution; maximum span of 2 m for a 30 mm shaft; shaft out-of-round limit; wear limit of five times the clearance.

## 22. Not covered and sent elsewhere

Gears and their thrust (ch 7); thread cutting (ch 8); lathe spindle bearings (ch 9); pumps (ch 11); fault-finding method, machine log, balancing (ch 12); electric motor bearings (D04 ch 7); vehicle wheel bearings (D07); foundry casting of large bearings (D09).

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
