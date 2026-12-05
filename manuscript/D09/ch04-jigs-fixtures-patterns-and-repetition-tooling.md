# D09 Chapter 4. Jigs, fixtures, patterns and repetition tooling

Volume D09, Industrial engineering and large-scale manufacturing. Status: complete draft (manuscript chapter). Verification level: arithmetic checked by script (`calc/ch04_calc.py`, output `calc/ch04_calc.out.txt`); no jig, fixture, pattern or gauge described here has been built or tested. Every figure that is not a restatement of the baseline is an assumption marked [UNVERIFIED]; the list is in section 22. Worked data sets are invented and labelled as such. Sources folded in: `central-alberta-library/v09-c02-steel-machine-tools.md` (Parts 3.2 to 3.7, 7.5, 7.6, 10.2) and `central-alberta-library/v09-c02-steel-machine-tools-pass3-addendum.md` (section P3.13 and P3.6). Tolerances, fits and gauge making are cited to D05 ch 3, not repeated.

Region: "central Alberta" marks places where cold shops and dry winter air change the work (section 16).

## 1. Purpose and when to use this chapter

A works earns its keep by making the same part again and again, so that the hundredth is as good as the first and is made by someone who has never seen the drawing. Tooling moves skill out of the worker and into the shop: a plate with hardened bushes puts holes where they belong, a stop fixes every length, a pattern fixes every shape, a gauge says yes or no without argument. Use this chapter to:

1. decide by arithmetic whether a jig pays (sections 6 and 7);
2. locate and clamp a part and make the first drill jig (sections 8 to 10);
3. make a pattern with the right allowances (sections 11 and 12);
4. add up stacked errors and choose a remedy (section 13);
5. make, issue and retire gauges (section 14) and group parts into families (section 15);
6. write the job card and run a first article (section 17).

It does not teach measuring or fits (D05 ch 3), casting metal (A09 ch 5; D05 ch 10), forging and heat treatment (D01 ch 9, 10) or lathe building (D05 ch 9). Flow arithmetic is in D09 ch 1; where tooling stands in the works is in D09 ch 2.

## 2. Warnings first

1. **Moving machinery kills and maims.** Never hold a part in the hand while it is drilled: the drill picks it up and spins it in a fraction of a second. Clamp it or hold it against a stop. Keep hair, sleeves and gloves clear of spindles, belts and chucks; stop the machine before any adjustment (D05 ch 1; D09 ch 3 section 2).
2. **Clamps fail and throw the work.** Locators and stops carry the cutting force; clamps only hold the part against its locators (section 9). Scrap cracked, bent or stripped clamps; do not mend them.
3. **Molten metal and moisture.** A damp pattern, sand, core or ladle flashes to steam and throws metal, the commonest serious foundry injury (A09 ch 5). Bake everything dry; keep people without protective kit away from the pour.
4. **Dust.** Sanding patterns, shaking out sand and grinding castings make silica and wood dust that scars lungs over years. Wet the sand, wear a cloth mask, wash floors down (baseline Part 1).
5. **Quenching.** Hardened bushes and gauges crack in the quench or later, and the fragments fly. Wear eye and face protection when quenching or breaking hardened parts (D01 ch 10).
6. **Heavy lifts.** Flasks, large patterns and cast jig plates weigh tens of kilograms. Lift with levers, rollers and tackle (D05 ch 2).
7. **A gauge that lies is worse than none.** Safety parts (hooks, chain links, sheave axles, boiler fittings) are inspected 100 percent and proof loaded whatever the sample plan says (baseline 10.1; D05 ch 2).
8. **Tooling does not set the pace.** A good jig can out-produce what people can safely do. Pace never overrides safety, rest or guarding (D09 ch 1 section 2).
9. **Cold.** Steel clamps and dowels are brittle at low temperature; do not strike them cold (section 16).

## 3. Prerequisites and cross-references

- D09 ch 1 (batch size, sampling plans and control charts: arithmetic used here, not repeated), D09 ch 2 (place of tool crib and pattern store), D09 ch 3 (power at the machine), ch 5 (maintenance and spares of tooling), ch 6 (safety), ch 7 (job cards and instruction), ch 10 (quality systems). Chapters 5, 6, 7 and 10 may not yet exist; those references are planned.
- D05 ch 3 (tolerance, fits, go/no-go gauges), ch 1 (safety), ch 2 (lifting, proof tests), ch 9 (lathe and drilling), ch 10 (casting patterns), ch 12 (inspection tables).
- D01 ch 1 (tool station and tags), ch 2 (measuring and marking), ch 5 (salvaged metal for plates and bushes), ch 10 (tool steel, heat treatment).
- A09 ch 1 (shop hazards), ch 5 (foundry), ch 7 (surface plates and scraping).

Those chapters are cited by plan and heading; their text was not read for numbers.

## 4. Materials and units

Units: millimetre (mm), hour (h), minute (min), newton (N), newton metre (N m), kilogram (kg), degree. Tooling cost is counted in labour hours (D09 ch 1; A08 for exchange).

| Item | Material | First-set quantity | Source |
|---|---|---|---|
| Jig plate | Mild steel plate 8 to 12 mm, or cast grey iron | 1 per jig, about 60 by 100 mm | Salvage (D01 ch 5) |
| Locating pins | Silver steel or 1 percent carbon rod, hardened | 4 to 8 per jig [UNVERIFIED] | D01 ch 10 |
| Drill bushes | 1 percent carbon steel, hardened | 4 per drill jig | baseline P3.13.2 |
| Clamps | Hook, strap, wedge, screw | 1 to 3 per jig | Smithy |
| Pattern wood | Seasoned clear pine, basswood or birch | 0.02 to 0.1 m³ per set [UNVERIFIED] | Woodlot |
| Finish | Shellac or varnish; beeswax or lampblack | 0.2 L per set [UNVERIFIED] | D01 |
| Gauges | 1 percent carbon steel, lapped | working, inspection and master set per critical size | D05 ch 3 |

Tools: surface plate and straightedge (A09 ch 7), scriber, calipers, micrometer to 0.01 mm, square, drill, reamers, files, shrink rule (section 11.2), a notebook for the tool register.

## 5. Condition tiers

- **Standard**: drilling machine, lathe, foundry, seasoned pattern store, locked gauge masters, tool register, job cards, batches of 25 to 100.
- **Resource-constrained**: hand drills and a lathe; jigs from salvaged plate; one gauge set and one master.
- **Emergency**: wooden drilling block with a steel wear plate, a fixed stop, a notched stick as gauge; accept about ±0.3 mm [UNVERIFIED].
- **Last resort**: a master part and dividers; mark every piece by hand against the master. Fewer than ten of any part.

## 6. The case for repetition tooling

### 6.1 Batch economics

Time per part is the setup time divided by the batch size, plus the run time (baseline P3.13.1). Setup is the work of fitting the jig, setting the stop, sharpening, trying a first piece. Run time is per part. Worked data set (invented): setup 2 h, run 10 min (0.167 h).

| Batch size | Hours per part |
|---|---|
| 1 | 2.17 |
| 10 | 0.37 |
| 25 | 0.25 |
| 100 | 0.19 |
| 400 | 0.17 |

Going from 1 to 10 saves 83 percent; from 10 to 100 saves a further 49 percent; beyond that the saving is small. The baseline puts batches of 25 to 100 as the sweet spot for village products such as nuts, bolts, hinges, pins and hooks [baseline P3.13.1; the range is the baseline's judgement, not a measurement]. The same arithmetic tells you that a very good jig used for a batch of three has not paid for itself.

### 6.2 Terms

A **jig** guides the tool (a drill bush); a **fixture** holds the part against a machine that supplies the guidance; a **stop** fixes length; a **gauge** checks a result; a **pattern** shapes a mould; a **master** is the reference from which others are made or checked. A jig is justified by quantity, by position accuracy, or by the need for a less trained person to work safely, never by tidiness.

## 7. Does the jig pay? Break-even arithmetic

A jig that costs J hours to make, and saves d hours per part, pays back after N = J / d parts (baseline P3.13.1). Worked examples from the script (all invented unless noted):

| Jig cost J (h) | Saving per part | Break-even parts |
|---|---|---|
| 8 | 3 min | 160 (baseline example) |
| 6 | 2.5 min | 144 |
| 40 | 3 min | 800 |
| 20 | 0.5 min | 2400 |

If fewer than N parts will ever be made, mark and drill by hand. Subtract load and unload time: at 0.25 h per batch and a saving of 3 min per part, the net saving is 1.5 min at a batch of 10 and 2.85 min at 100. Scrap avoided adds to the saving. Record the real saving on the jig's card.

A hinge-plate example (invented, from the script): a drill jig of 7 h, hand time 9 min a hinge, jig time 6 min a hinge. The saving is 3 min a hinge; break-even is 140 hinges. Three batches of 50 hinges is 150 hinges: net gain 0.5 h. Marginal. The case for the jig then rests on position accuracy and on the less skilled operator, not on time. State that on the card.

## 8. Locating a part: the 3-2-1 rule

A solid body can slide along three axes and turn about three axes: six degrees of freedom. To locate it exactly, touch it at six points (baseline P3.13.2):

- 3 points on the base face (a plane) stop it moving down and rocking;
- 2 points on one side face (a line) stop it sliding sideways and turning;
- 1 point on an end face stops it sliding forward.

Rules from the baseline, with explanations:

1. Locate on machined or smooth faces, never on a rough cast or forged surface. A rough surface varies from part to part and moves the part by the roughness.
2. Locate from the datum used on the drawing, the face from which the dimension is measured, so tolerances do not pile up (section 13).
3. Clamp opposite a locating point, never in space. A clamp that pushes a part into the air pushes it out of position or bends it.
4. Make the jig foolproof. Shape the locators so that the part fits only one way, and so that a missing, wrong or wrong-way part is obvious: for example a dowel that will not enter.
5. Keep it clean. Leave chip clearance, a groove or gap, at every locating face; chips under a locator move the part by a chip's thickness.
6. Use hardened, replaceable locators: steel pins, tempered rod.

Practical points: use three pins on a base face (four rock); spread the two side pins as far apart as possible; a V-block locates a cylinder on its axis [UNVERIFIED, recollection].

## 9. Clamping

Clamp over the locators, not between them, and push the part onto its locators, not along a line that bends it. Hook clamps, straps, wedges, cams and toggles suit batches; screw clamps suit one-offs. Time to clamp and unclamp is part of the run time.

**How much force (invented data, from the script).** Assume a tangential cutting force of 400 N, friction coefficient 0.2 between part and jig, safety factor 3 [all UNVERIFIED]. Holding by friction alone needs 3 × 400 / 0.2 = 6000 N, or 3000 N per clamp with two. An M10 screw turned with 15 N m gives about T / (k d) = 15 / (0.2 × 0.010) = 7500 N, taking k = 0.2 [UNVERIFIED]. So friction can hold the part, but with no margin, and a vibrating cut will loosen it. Design so that the cut pushes the part into a stop; the clamp only keeps it there. If the cut would lift the part, add a clamp opposed to the cut.

## 10. The first jig: the drill jig

The baseline calls the drill jig the first one to make (P3.13.2). It is a plate with hardened steel bushes pressed in at the hole positions.

**Sizing rules (baseline):**

- Bush bore = the drill size + 0.02 to 0.03 mm, so that a drill slides in.
- Bush length = 1 to 1.5 times the drill diameter.
- Gap between the bush and the work = 0.5 to 1 times the drill diameter, as chip clearance.
- The plate is fixed to the work by stops and a clamp.

**Worked example from the baseline: a hinge plate, 4 holes of 6 mm.** Make a plate 60 by 100 mm by 10 mm. Mark the four holes from the hinge drawing. Drill and ream four holes of 10 mm in the plate. Press in four bushes of 6 mm made from 1 percent carbon steel, hardened (bar 2 in the baseline's numbering). Two fixed pins locate the hinge on its edge; one hook clamp holds it. Time to make: about 6 to 8 h. Saves about 2 to 3 min per hinge. The holes are all within ±0.05 mm of the drawing [all baseline claims; none tested here].

**Steps:** fix the datum faces; mark and punch the hole positions from the drawing on a surface plate; drill the plate undersize and ream for the bush press fit (D05 ch 3); make, harden and temper the bushes (D01 ch 10); press them in and check each bore and spacing; fit pins and clamp; prove the jig on a first part measured against the drawing and find the cause of any error before making more; enter it in the tool register.

**Position error.** Hole position depends on bush position, drill-to-bush clearance and drill wander. Invented data: clearance 0.03 mm (half of it counts, 0.015), wander 0.04 mm, bush position error 0.05 mm; the sum is 0.105 mm, against ±0.15 mm allowed [UNVERIFIED values; the script rounds to 0.11]. If it does not fit, tighten the bush position or shorten the drill stickout.

**Wear.** A bush that has opened by more than about 0.01 mm no longer guides the drill [UNVERIFIED]. At an assumed 0.002 mm per 100 holes, replace after 500 holes. Press bushes into a liner so a worn bush does not cost the plate.

## 11. Patterns

### 11.1 Why patterns are repetition tooling

The pattern is the master from which every casting inherits its error. Treat it with the discipline of a jig (baseline Part 3.3; A09 ch 5).

### 11.2 Shrinkage and the shrink rule

Metal shrinks as it cools in the mould. Make the pattern larger by the shrinkage percentage of the metal. Baseline values:

| Metal | Shrinkage allowance | 200 mm part: pattern dimension |
|---|---|---|
| Aluminium | about 1.3 percent | 202.6 mm |
| Bronze (88 Cu : 12 Sn) | about 1.5 percent | 203.0 mm |
| Brass | about 1.5 percent | 203.0 mm |
| Grey cast iron | about 1 percent | 202.0 mm |
| Cast steel | about 2 percent | 204.0 mm |

A **shrink rule** is a rule marked 1 percent long: a "metre" of 1010 mm for grey iron, 1015 mm for bronze. Make the pattern by reading the finished dimension and measuring it with the shrink rule, and no arithmetic is needed in the shop. Keep one marked rule per metal. After the first casting, measure it and correct the pattern or rule; write the result in the standards book [baseline allowances are rounded and unverified here].

### 11.3 The pattern rules

From the baseline Part 3.3, with the arithmetic from the script:

1. **Draft.** Taper all vertical faces by 1 to 3 degrees so that the pattern lifts out without tearing the sand: 1 degree is about 1.75 mm per 100 mm of height, 3 degrees about 5.2 mm per 100 mm. A 150 mm deep face moves 2.6 mm at 1 degree, 7.9 mm at 3 degrees. Use more draft on deep, narrow features.
2. **Fillets.** Round inside corners with a 3 to 6 mm radius. Sharp corners crack as the metal cools.
3. **Machining allowance.** Add 2 to 5 mm on faces that will be cut, and more on large flats cast facing up, where dross collects.
4. **Split patterns.** Divide at the widest plane; align the halves with dowel pins.
5. **Core prints.** Extensions of the pattern that locate a sand core for holes and hollow spaces.
6. **Even walls.** Avoid thick-thin joints. For cast iron the minimum useful wall is about 6 mm; for beds, 8 to 12 mm, using ribs rather than mass.

**Worked example (invented):** a pulley of overall 200 mm, two faces machined with 3 mm allowance each, in grey iron: pattern dimension = (200 + 2 × 3) × 1.01 = 208.06 mm.

### 11.4 Making a pattern

Draw the finished part with datum faces and add machining allowance; choose the parting line at the widest plane; cut seasoned wood to shrink-rule dimensions, glue and peg (no nails where a cut might strike); plane draft and fillets; seal with shellac, polish, add parting aid; make core box and prints; check against the drawing with the shrink rule; mould, cast and measure the first casting and correct the pattern before making a set.

### 11.5 Match plates

For many castings, mount the two halves of a pattern on opposite faces of a flat plate so the moulder lays the plate on the flask; several identical patterns on one plate give several parts per pour. This is the usual shop method from the author's recollection [UNVERIFIED].

## 12. Moulds, cores and the first casting

The baseline method (Part 3.5, not tested here): a flask in two halves, cope and drag, aligned by pegs; pattern halves on a board; parting powder; facing then backing sand rammed in layers; sprue and riser pins; venting with a wire; the pattern rapped lightly and withdrawn; gates cut. Small thin castings are poured green; large brass and iron castings are skin-dried. Risers sit on the thickest section at the top, about two-thirds its diameter. Cores are sand with oil or flour-paste binder, baked and vented.

For repetition work the change is discipline:

1. Same pattern, sand mix and ramming each time; record moisture, pour temperature and time.
2. Measure the first casting fully (first article, section 17).
3. If the casting is small, the allowance was wrong; read surface faults from the table in section 19.
4. After each batch inspect the pattern for worn edges, loose dowels and cracked fillets.
5. Age large castings outdoors for a season or two of freeze and thaw, or rough-machine, rest and finish (baseline 3.7).

## 13. Tolerance stack-up

When parts line up end to end, their errors add. For n parts, each with tolerance ±t (baseline P3.13.3):

| Method | Total tolerance | Use |
|---|---|---|
| Worst case | ±n t | Safety-critical, or when every part could be at its limit |
| Root-sum-square (RSS) | ±t √n | Ordinary batches, if errors are random and centred |

Worked examples from the script. Four parts, each ±0.05 mm: worst case ±0.200 mm, RSS ±0.100 mm. If the assembly allows a gap of ±0.15 mm, the worst case does not meet it, but the RSS does, provided the process is centred (the average of each dimension is on the nominal). Six parts of ±0.05: worst ±0.300, RSS ±0.122. RSS needs random, centred errors; a worn tool that drifts one way makes them add straight.

**Remedies** (baseline P3.13.3): (a) tighten the biggest or easiest contributor: parts of 0.08, 0.05, 0.05 and 0.03 give RSS 0.111, and tightening the 0.08 to 0.05 gives 0.087; (b) make one dimension adjustable (shim, set screw, slotted hole); (c) grade parts by size and match them; (d) machine one dimension to fit after assembly (for bearings, not interchangeable batch parts). Measuring from two faces adds a term; keep to one datum (section 8).

## 14. Gauges: tolerance, wear, and the Taylor principle

The baseline's rules (P3.13.4; D05 ch 3 section 14 for how to make them):

1. **Gauge tolerance** is about 10 percent of the part tolerance. For an M10 bolt major diameter tolerance of 0.17 mm (9.80 to 9.97 mm), the gauge must be good to a total band of 0.017 mm, which is ±0.0085 mm. A 6 mm bush bore with a tolerance of 0.03 mm needs a gauge band of 0.003 mm.
2. **Wear allowance** about 5 percent of the part tolerance: make the go gauge slightly inside the part's maximum-metal limit, because it wears. The baseline says plug gauges wear larger and ring gauges smaller; the author's recollection is the reverse, since a plug is a male surface that rubs away to a smaller size and a ring is a female surface that opens larger [UNVERIFIED; to be settled with a real gauge and a micrometer at the first yearly check]. Whichever it is, the gauge's wear moves it toward passing parts that should fail, so it must be checked.
3. **Taylor's principle.** The go gauge has the full form (a full-length cylinder, a full thread plug) so that it checks all features together; the no-go gauge checks one feature at a time (a short land or a point gauge) so that a defect in one place is found.
4. **Three sets.** Working gauges are used daily; inspection gauges are kept in the inspector's box; masters are locked away and checked yearly.
5. **Never use a gauge on a hot or dirty part** (section 16 for cold).

**Worked data set (invented, from the script):** a hole 25.000 to 25.025 mm (tolerance 0.025 mm). Gauge band 0.0025 mm; wear allowance 0.0012 mm. A new go plug is made to 25.0012 to 25.0038 mm; its wear limit is the part's minimum hole, 25.000 mm. The no-go plug is 25.0225 to 25.0250 mm. If the go gauge wears 0.001 mm per 1000 uses [UNVERIFIED], it has about 1250 uses before it is at its wear limit. A micrometer to 0.01 mm cannot measure bands this small. Match the part tolerance to the tooling the works has (D05 ch 3 section 8): at ±0.02 to 0.05 mm (baseline Part 6) a part tolerance below about 0.2 mm cannot be gauged to 10 percent. Tighter is not better: it costs labour (baseline Part 7.6).

Templates and notched sticks are gauges too and are kept in sets.

## 15. Standard part families and group tooling

A family is a group of parts that differ in size but share a shape, so one set of tooling serves all: hinges of 40, 60 and 80 mm plate with the same hole pitch share one drill jig with a changeable end stop; pulleys share one pattern with loose pieces or different cores. Fix the sizes first, in a preferred series (D09 ch 10; D05 ch 3), then design the tooling. Cluster parts by shape and process, make the tooling for the largest member with adjustable parts for the smaller, and test it on the smallest and largest before the batch.

**Yearly interchangeability audit** (baseline P3.13.8): pull five random parts of each type from stock, not the best; assemble them in different pairings and note fits that bind or rattle; gauge each against the current master; if more than 1 in 20 fails, trace the cause to the tool, gauge, process or master; record findings in the standards book and retire worn gauges.

## 16. Winter and central Alberta practice

- **Temperature and size.** Steel grows about 0.012 mm per 100 mm per 10 C (baseline): a 100 mm part differs by about 0.024 mm between 5 C and 25 C, as large as the finer gauge bands in section 14. Keep the gauge room steady, soak parts and gauges together in it (an hour, [UNVERIFIED]) and write the temperature on the card.
- **Wood patterns** shrink in dry winter air and swell in humid summer; store at steady humidity and recheck against the master each season.
- **Sand** that is frozen cannot be rammed; keep it above freezing and dry cores before use.
- **Cold steel** clamps and dowels are brittle: warm them and do not strike them. Use winter oil grades (D09 ch 3 section 16).
- **Light.** Winter days are short [UNVERIFIED as to hours]; light the inspection bench, with no flame near oily rags.

## 17. Procedure: from a repeat order to a tooled job

1. **Decide the order size** and how often it will recur. If fewer than the break-even number (section 7), do not tool; mark and drill by hand.
2. **Choose the process** for each feature (drill, turn, file, cast, forge) and which feature is critical.
3. **Select the datum** and the locating faces (section 8).
4. **Design the jig or fixture** on paper: locating points, clamps, bush sizes, chip clearance, foolproof shape.
5. **Estimate tooling hours** and the payback (section 7); write it on the card.
6. **Make the tooling from the best material available**, with hardened locators and bushes (section 10).
7. **Make the gauges** for each critical dimension, with a master set (section 14).
8. **Prove the tooling** on a trial part: measure it all, write the result.
9. **Write the job card** (below) and hang it at the machine.
10. **Run the first article**: the first part of every batch is fully measured and signed and kept as the batch sample until the batch is finished (baseline P3.13.7).
11. **Sample thereafter** by the plans in D09 ch 1 section 12. The baseline's plans A (sample 10, accept on 0 bad), B (20, accept on 1 or fewer) and C (32, accept on 2 or fewer) accept a lot with 5 percent defective 60, 74 and 79 percent of the time; two failures in a row stop the process (baseline P3.13.5; script reproduces the figures).
12. **Review tooling for wear** each batch (section 18); retire worn tooling.

**Job card** (from the baseline P3.13.7; one per repeated job, hung at the machine):

```
JOB CARD No. ____   Part: ______________  Drawing: ______  Material: ______
Machine: ________  Jig/fixture: ________  Cutter/tool: ________
Speed: ____ rpm  Feed: ____  Lubricant: ______
Step 1: ____________________________  Gauge: ________  Limit: ______
Step 2: ____________________________  Gauge: ________  Limit: ______
First-article check: [ ]  Sample every ___ parts
Safety notes: ______________________________________
Last revised: ______  By: ______   Rejects last batch: ____ / ____
```

A **tool register** has one line per jig, fixture, pattern or gauge: number, part, store location, date made, hours spent, parts made, wear-check dates and condition.

## 18. Inspection and maintenance of tooling

Tooling wears invisibly, so the schedule must not rely on memory (D09 ch 5 gives the method). Every batch: look at locators and bushes for wear and chips, check clamps, wipe and oil. Every 500 holes or month: check bush bores with the plug gauge [500 from the invented wear rate]. Every quarter: check working gauges against the inspection set; check patterns for warp, loose dowels and cracks. Every year: check masters against the length standard (D10; D05 ch 3) and run the audit (section 15). Keep masters cleaned, oiled and locked, used only by the foreman and one deputy (baseline 10.2). Keep spare bushes, pins and clamps. Demote a worn gauge a rank before scrapping it.

## 19. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Holes drift away from the drawing over a batch | Bush wear, loose bush, loose locator, chips under the part | Gauge the bushes; replace; clean; tighten |
| Parts fit the jig but not the assembly | Wrong datum; stack-up; gauge error | Check the datum (section 8) and the stack (section 13) |
| First part good, later parts bad | Tool wear, jig wear, loosened clamp | Stop; check the tool and the jig; reset |
| Part rocks in the jig | Four pins on a plane; chip; burr on the part | Use three pins; clean; deburr |
| Part is bent when clamped | Clamp between supports; clamp force too high | Clamp over the locators |
| Work lifts under the cut | Clamp on the wrong side; friction only | Add a stop against the cut; add an opposing clamp |
| Casting is oversize or undersize | Wrong shrink allowance; a swollen or shrunk pattern; wrong rule | Measure; correct the pattern or the rule; seasonal check |
| Casting tears at the face | Too little draft; pattern pulled without rapping; soft sand | Add draft; rap lightly; ram firmly |
| Sand falls from the mould | Pattern with undercut; soft ramming; vent too deep | Split the pattern; ram harder; vent to 1 cm above the pattern |
| Shrinkage cavity | Riser too small or misplaced | Enlarge the riser; place on the thickest section (baseline 3.7) |
| Cracks in the casting | Sharp corners; thick-thin joint; wall too thin | Add fillets (3 to 6 mm); even the walls |
| Gauge passes bad parts | Gauge worn; hot or dirty part; gauge dropped | Check against the master; retire |
| Two parts in a row fail | Process has changed | Stop; find the tool, jig, gauge or master (baseline 10.2) |
| Pattern warps | Damp or unseasoned wood; damp store | Season wood; seal; store dry and flat |
| Locating pin broken | Hit with a hammer; cold; unhardened pin | Replace; temper; do not strike when cold |

## 20. Quick-reference table

| Question | Formula or number | Section |
|---|---|---|
| Time per part | setup / batch + run | 6.1 |
| Jig break-even | N = J / d | 7 |
| Location | 3 + 2 + 1 points; locate from the drawing datum | 8 |
| Friction clamp force | F = safety × cutting force / mu; stops carry the cut | 9.3 |
| Drill bush bore | drill + 0.02 to 0.03 mm | 10 |
| Bush length | 1 to 1.5 × drill diameter | 10 |
| Shrinkage | Al 1.3, bronze and brass 1.5, grey iron 1.0, steel 2.0 percent | 11.2 |
| Pattern dimension | (finish + machining allowance) × (1 + shrinkage) | 11.3 |
| Draft | 1 to 3 degrees: 1.75 to 5.2 mm per 100 mm | 11.3 |
| Stack-up | worst ±n t; RSS ±t √n | 13 |
| Gauge tolerance | about 10 percent of the part tolerance | 14 |
| Sampling | plans A, B, C; first article; stop if two fail in a row | 17 |
| Audit | five random parts of each type, yearly; more than 1 in 20 fails: trace | 15 |
| Always | clamp, never hold by hand; stops carry the cut | 2 |

## 21. Figure list (for the illustrator)

- D09-F26: 3-2-1 location of a block with arrows.
- D09-F27: a drill jig for a hinge plate: plate, four bushes, two pins, hook clamp.
- D09-F28: a bush in section with bore, length, gap and liner.
- D09-F29: clamp positions, right and wrong.
- D09-F30: a split pattern with dowels, draft, fillets, core print and allowance.
- D09-F31: a shrink rule beside an ordinary rule.
- D09-F32: stack of four parts, worst case and RSS against the allowed gap.
- D09-F33: go and no-go plug gauges with band, wear allowance and wear limit.

## 22. Verification notes and sources

- Re-run this session: all arithmetic in sections 6 to 15 by `calc/ch04_calc.py` (output `calc/ch04_calc.out.txt`). Baseline values reproduced: hours per part 2.17, 0.37, 0.25, 0.19; savings 83 and 49 percent; break-even 160 parts; stack-up 0.200 and 0.100 mm; sampling acceptance percentages; draft 1.75 and 5.24 mm per 100 mm (baseline 1.7 and 5).
- Baseline folded: `central-alberta-library/v09-c02-steel-machine-tools.md` Parts 3.2 to 3.7, 7.5, 7.6, 10.2; `v09-c02-steel-machine-tools-pass3-addendum.md` P3.13.1 to P3.13.8 and P3.6.
- Assumptions, all [UNVERIFIED]: setup, run and jig times; cutting force 400 N; friction 0.2; clamping safety factor 3; k = 0.2; bush wear 0.002 mm per 100 holes and the 0.01 mm limit; drill wander 0.04 mm; gauge wear 0.001 mm per 1000 uses; densities of pine and iron; the batch sweet spot (baseline judgement); the diamond-pin, V-block and match-plate descriptions (recollection); the one-hour soak; wood and finish quantities; the ±0.3 mm emergency tolerance; winter daylight.
- **Baseline discrepancy flagged:** the baseline says a plug gauge wears larger; the author expects a plug to wear smaller and a ring larger. Not settled by test; measure a real gauge before relying on either.
- Cross-references to D05, D01, A09, D09 ch 5, 6, 7, 10, D10 and A08 are to chapters named in plans; not read for numbers. Check the section numbers when those volumes are complete.
- No web lookup was made. Not done: any trial, measurement of a real jig, pattern or gauge, second-person recalculation, specialist review (toolmaker, foundryman, safety officer), print proof.

Chapter status: complete draft, written 2026-12-05. Not specialist-reviewed.
