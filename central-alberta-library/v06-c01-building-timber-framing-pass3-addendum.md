# Volume 6, Chapter 1 — Revision Pass 3 Addendum
## Site Selection, Building Design & Timber Framing

*Timber-frame builder and cold-climate architect voice. Read this **together with** `v06-c01-building-timber-framing.md` (pass 1 plus revision pass 2). Where this addendum disagrees with the main chapter, **this addendum wins** (corrections in Part A). The main chapter is already past its word budget, so pass 3 adds only what was wrong or missing. Items marked **[UNCERTAIN]** are approximations; when in doubt, **use the bigger timber, the shorter span and the drier site.***

---

## Part A. Corrections to the Main Chapter

Every table was re-derived from the §7.1 assumptions (bending stress 5 MPa, E = 6,000 MPa, load 3.0 kPa). The joist, beam, round-timber, post and footing figures all **check out**. These did not:

| # | Where | Problem | Correction |
|---|---|---|---|
| A1 | §2.2, overhang example | The text says a 0.6 m overhang "shades it fully in June" for a window whose bottom is 1.6 m below the eave. A 0.6 m overhang casts only **1.04 m** of shadow at June noon. | Use the overhang table in Part B1. For a window whose bottom is 1.2 m below the eave you need **0.7 m** of overhang; for 1.6 m you need **0.9 m**. |
| A2 | §7.8 and §6.4, "ties only at the bents" | With ties only at the three bents (3 m apart), the **plate** has to carry the roof's outward thrust sideways between the ties, on top of its vertical load. For the worked house that adds up to about **110 % of allowable stress** on the 18 × 28 cm plate (56 % vertical + 56 % sideways; see Part B2). | **Tie every rafter pair** at plate level (ceiling joists or small ties pegged to the rafter feet and lapped on the plates), *and* keep the heavy tie beams at the bents. Then the plate carries almost no sideways load. |
| A3 | §5.8, settling gap | The gap is stated as one number for every opening. In fact it is **shrinkage % × the wall height between the frame's fixed point and the underside of the header**. | Use the formula and table in Part B3. The old 5–8 cm stays as the safe figure for a **door** in a 2.3 m wall. Windows need less. |
| A4 | §6.4 tie-beam joints | "2 pegs each end" is fine for a light roof only. | Light roof: tie each rafter pair; heavy (sod) roof: thrust per pair doubles, see B2. |
| A5 | Open item from pass 2: sod weights | Vol 6 Ch 3 says 150–250 kg/m² dry, 300+ wet; §7.4 said 250–450. | **Settled:** dry **150–250 kg/m²**, saturated **300–450 kg/m²** (matches Vol 10 Ch 2). Design on the wet figure. |
| A6 | Open item: Vol 10 Ch 2 §15.1 post line | It says a 48 kN post can be 18 × 18 cm; this chapter says **20 × 20 cm** if the post bears across the grain on a wooden beam or sill. | **This chapter governs.** 18 × 18 cm only on stone or an iron plate. (Vol 10 Ch 2 should be edited to match; noted in the progress file.) |
| A7 | §5.1 and §9.1, wall-log volume | "8–10 m³" for the 4 × 5 m cabin. 265 m of 22 cm log is **about 10 m³** and about **7 tonnes green**. | Plan for **10 m³ / 7 t**; each wall log is about 150 kg green. Raise the upper courses with skid ramps and a rope (§3.5), never by hand-lifting. |

---

## Part B. Fixes in Detail

### B1. Overhang Shading Table (53–54° N, noon)

Shadow depth below the eave = overhang × tan(sun height). Sun heights: June **60°** (×1.73), equinox **36.5°** (×0.74), December **13°** (×0.23).

| Overhang | Shadow, June noon | Shadow, equinox noon | Shadow, December noon |
|---|---|---|---|
| 0.4 m | 0.69 m | 0.30 m | 0.09 m |
| 0.6 m | 1.04 m | 0.44 m | 0.14 m |
| 0.7 m | 1.21 m | 0.52 m | 0.16 m |
| 0.9 m | 1.56 m | 0.67 m | 0.21 m |

**How to use it**

1. Decide the glass height: top of window at depth *T* below the eave, bottom at depth *D*.
2. **Full June shade at noon:** overhang ≥ **D ÷ 1.73**. **Full equinox sun on the glass:** overhang ≤ **T ÷ 0.74**.
3. *Example:* window from 0.6 m to 1.2 m below the eave: overhang ≥ 0.69 m for June shade and ≤ 0.81 m for equinox sun, so **0.7 m** works. Winter sun reaches the whole pane (the December shadow, 0.16 m, ends above the glass).
4. The table is for **noon only**. Low morning and evening sun comes from the side and under the overhang. Add a board on the east and west edges of the window or a deciduous shrub, or accept some summer sun: in central Alberta, winter heat matters far more than summer cooling.
5. **Night loss:** a single pane loses heat many times faster than an insulated log wall of the same area (glass is only about R-1, against R-8 to R-10 for the logs). **Always** close tight insulating shutters (R-4 or better) at dusk, and open them again when the sun reaches the glass.

### B2. Roof Thrust and Tie Check (Frame Houses)

A pair of rafters on plates pushes the plates outward unless something ties the feet together. For a uniformly loaded rafter pair with a tie at plate level:

> **H = q × L² ÷ (8 × h)**
> *q* = roof load per metre of horizontal run along one rafter pair (kPa × rafter spacing, in kN/m); *L* = building width between plates (m); *h* = rise from plate to ridge (m).

**Worked example: the 4.0 × 6.0 m house of §7.8.** 9:12 pitch, half-span 2.0 m, so *h* = 1.5 m. Rafters at 0.6 m, total roof load 3.0 kPa: *q* = 1.8 kN/m.

- **H = 1.8 × 16 ÷ (8 × 1.5) = 2.4 kN per rafter pair** (about 245 kg pulling each foot outward).
- Over a plate bay of 3.0 m (five rafter pairs) the plate is loaded sideways at 4 kN/m: moment = 4 × 3² ÷ 8 = **4.5 kNm**. The 18 × 28 cm plate can resist about 8.1 kNm sideways (5 MPa) and 12.5 kNm vertically. The vertical load already uses 6.75 kNm. **6.75 ÷ 12.5 + 4.5 ÷ 8.1 = 1.10**, over the limit.
- **Sod roof (6 kPa total):** *q* = 3.6 kN/m, **H = 4.8 kN per pair**; double everything.
- Tie tension if only the three bents tie the walls: 5 pairs × 2.4 = **12 kN per plate side** (24 kN for sod). That is a lot to ask of two pegs; one failing peg lets the wall go.

**Rule adopted:**

1. **Tie every rafter pair** at plate level (ceiling joist, pole or small hewn tie), lapped on the plate and pegged or nailed to each rafter foot. A tie then carries only **2.4 kN (light)** or **4.8 kN (sod)**. Allow **about 3–5 kN per 25 mm hardwood peg in single shear [UNCERTAIN]**, so use **2 pegs per joint for sod**.
2. Keep the heavier **tie beams at the bents** as well; they stiffen the frame and take uneven snow loads.
3. If you build a **ridge beam on posts** and lay rafters on it, the thrust nearly disappears, but the ridge beam and its posts carry everything (size the beam from §7.3 with the tributary width = half the building width).
4. **Never** build a roof with no ties and no ridge beam on posts. Every old barn with a bowed ridge and bulging walls shows the result.

### B3. Settling Gap Formula

> **Gap above frame = shrinkage % × distance from the frame's fixed point up to the underside of the header** (+ 1–2 cm for safety).

Typical shrinkage in height: **1.5–3 % seasoned, 4–6 % green** **[UNCERTAIN]**.

| Opening (2.3 m wall) | Fixed point to header | Seasoned (1.5–3 %) | Green (4–6 %) |
|---|---|---|---|
| **Door** (frame on the floor) | about 2.0 m | **4–7 cm** | **9–13 cm** |
| **Window** (frame fixed 0.9 m up, header at 2.0 m) | about 1.1 m | **2–4 cm** | **5–8 cm** |

Round up. **Gaps always go above the frame, not beside it.** Fill them loosely with wool or moss and cover them with a trim board nailed to the frame only. If the walls are green, put the roof on and **let the shell stand a full summer and winter** before the interior goes in.

---

## Part C. Site and Drainage in More Detail (Water Decides Everything)

### C1. Walk the Site in April

Wait for the spring melt if you can. On the day the snow goes:

1. **Stake where water flows or stands** (sticks and string; chalk a line on trees at the highest wet mark).
2. Draw the **drainage sketch**: arrows for each stream or sheet of water, X where it stands.
3. Place the house at least **15 m from any arrow** and **0.5 m or more above** any X.
4. If there is no choice but a wet site, build a **gravel pad** (C3) and **cut-off ditch** (C2) *before* the first sill goes down.

### C2. Cut-off Ditch (Interceptor)

Stops sheet water from the uphill side reaching the house.

1. Dig a ditch across the slope **3–5 m uphill** of the building: **60 cm wide, 30–45 cm deep**.
2. Slope it **1–2 cm per metre (1–2 %)** along its length toward a discharge point at least **15 m from the building and downhill**.
3. Throw the soil on the **downhill** side as a low bank; line the bed with turf. Where it falls faster than about 5 % on bare soil, set stones across it so it doesn't wash out **[UNCERTAIN]**.
4. Clear it **every fall** and again at thaw. Ice and leaves block it.

### C3. Gravel Pad and Footing Drain

1. **Strip** the topsoil and turf from the building footprint plus **60 cm all round**; stack the turf for later.
2. **Fill** with **20–30 cm of coarse gravel or crushed stone** (little fine material), packed in layers, sloping **2–5 cm per metre** away from the centre. On clay or silt, lay **brush or a bark layer** between soil and gravel to stop fines creeping up.
3. **Footing drain (if the ground is wet):** a trench **30–45 cm wide and 45–60 cm deep** around the outside, falling **1 cm per metre** to a daylight outlet; fill with clean **2–4 cm stone** and cap with upside-down turf or birch bark so silt can't enter. This does **not** replace frost-depth footings (Vol 6 Ch 2); it keeps water away from them.
4. **Eave drip trench:** a **30 cm wide, 20 cm deep** stone-filled strip under the roof edge where water lands, sloped away from the wall. It stops splash-back that rots the lowest log and digs holes in the ground.
5. **Ground slope next to the wall:** **5 cm per metre for the first 3 m**, then 1–2 cm per metre. Never let soil or snow bank up against the wall higher than the sill.

### C4. Snow Fence and Wind

- A **50 % porous fence** (poles with gaps equal to the pole width) 1.2–1.5 m high drops its drift mostly **within 10–15 fence heights downwind** **[UNCERTAIN]**. For a 1.5 m fence that is **15–22 m**.
- **Place it 20–25 m upwind** of the door, well and woodpile, so the drift falls on empty ground between fence and yard. A **solid** fence builds a short, deep drift right behind it; **never** put one beside a door.
- Plan the **winter path** from the door to the woodshed and privy on the **windward** side of buildings, where the snow is scoured thin, not in the lee where it piles up.

### C5. Snow Weight Field Rule

Weigh your roof with a ruler. Pressure (kPa) = depth (m) × density (kg/m³) × 0.00981.

| Snow | Density | Load per metre of depth |
|---|---|---|
| Fresh, light | 50–100 kg/m³ | 0.5–1.0 kPa |
| Settled, mid-winter | 200–300 kg/m³ | 2.0–3.0 kPa |
| Wet spring or rain-on-snow | 350–450 kg/m³ | 3.5–4.5 kPa |

**60 cm of settled snow ≈ 1.2–1.8 kPa**, close to the design snow load of 2.0 kPa once drifts are allowed for. That is why the main chapter says to rake or shovel at about **60 cm**. **After a chinook or rain on snow, shovel earlier.**

---

## Part D. Joinery: Layout and Cutting Detail

### D1. Layout Rule: One Reference Face

The commonest frame failure is **joints that don't meet** because each timber was measured from a different edge.

1. On every timber choose **one reference face** (the flattest, facing the outside of the frame) and **one reference edge**. Mark them with a chiselled "R" or a notch.
2. Take every measurement and gauge line **from the reference face only**.
3. **Mark the centre line of every joint** with the storyrod (§4.4); then mark joint sizes from the centre line, not from the end.
4. Number each joint on **both** parts in matching carved symbols (I, II, III, X and so on). Keep a written list.
5. **Test-fit the whole bent flat** before raising (§6.5).

### D2. Mortise and Tenon: Proportions

```
Plan view of a pegged tenon seated in a post (post cut through the peg hole)

     ┌─────────────┬─────────┐
     │  post       │ mortise │   ┌── beam (tenon end is inside the post)
     │             │ ┌─────────┴──────────┐
     │             │ │ tenon   ●peg       │
     │             │ └─────────┬──────────┘
     │             │         │
     └─────────────┴─────────┘
       peg hole in the tenon is 3-5 mm nearer the shoulder than the
       holes in the mortise cheeks (draw-bore)
```

| Dimension | Rule |
|---|---|
| Tenon thickness | **⅓ of the timber** it comes from (5 cm on a 15 cm piece) |
| Tenon width | Up to ⅔ of the timber depth; **leave a 3–4 cm shoulder at the edge** |
| Tenon length | **7–10 cm** (up to 12 cm at a tie beam in a post) |
| Mortise depth | tenon length + **1 cm** (so the shoulder seats) |
| Distance, mortise to the timber's end | **at least 8–10 cm** or the end splits out; leave a spare "horn" of wood above a plate mortise until the frame is up, then saw it off |
| Peg diameter | **25 mm** for 15–20 cm timbers |
| Draw-bore offset | **3 mm** with dry hardwood pegs, **up to 5 mm** in green, soft timbers. Too much and the peg shears or splits the tenon. |
| Peg position | **≥ 10 cm from the tenon end; ≥ 2.5 cm from edges** |
| Peg count | **1 peg** in a brace, **2 pegs** (spaced 8–10 cm apart along the grain) in a tie or plate joint |

**Cutting order**

1. Mark the centre line and gauge lines from the reference face.
2. **Bore the mortise** (a chain of overlapping auger holes through the waste), then **chop** square from both faces toward the middle.
3. **Saw the tenon cheeks** along the grain, then the shoulders across it; **pare** the cheeks to a snug fit.
4. **Test.** The tenon should go in by hand to within a few millimetres, then seat with firm mallet blows. If it goes in loose, cut a new tenon; do not pack it with wedges.
5. **Peg holes:** bore through the mortise cheeks with the tenon *seated*; mark the tenon through the hole; **withdraw** and drill the tenon hole **3–5 mm closer to the shoulder**.
6. **Pegs:** split from straight-grained dry hardwood, whittle to a **taper at the point**, **eight-sided**, and cut about 3 cm longer than the joint is thick. Never saw them; sawn pegs have short grain and snap.

### D3. Other Joints, Specific Sizes

| Joint | Detail |
|---|---|
| **Half-lap with a peg** (sill or plate corners) | Each piece cut to **half its depth**; lap length at least **1.5× timber width**; 1 peg at the centre |
| **Dovetail lap** (tie beam on a plate) | Slope **1:6**; depth **⅓ of the plate** at most; the wide end of the tie goes **inward** so the plate can't slide outward; 2 pegs |
| **Housed dovetail** (joist into a beam) | Housing no deeper than **¼ of the beam depth**; cut on the **upper** side; joist notch ≤ ¼ of its own depth at the bearing |
| **Scarf with wedges** | Length **≥ 3× the timber depth**; place **over or near a post**; peg and wedge; never within the middle third of a span |
| **Birdsmouth** | Seat no deeper than **¼ of the rafter depth** (never more than ⅓); seat width at least **7 cm** on the plate |
| **Brace** | Tenon at each end, **1 peg each**; braces at about 45° and **0.9–1.2 m** long |
| **Tusk tenon** (through-tenon with a wedge, for a tie beam through a plate or post) | Tenon projects through the post **at least 10 cm**; a wedge in a slot in the projecting tenon locks it from the outside. Easiest to loosen later for repairs. |

### D4. Wide Roofs (Beyond a 4–5 m Span)

The §7.4 rule (rafter run ≤ about 2 m for 7.5 × 20 cm rafters) limits a plain rafter house to about **4–5 m wide**. For a wider building:

1. **Purlin and post:** a **purlin** (15–25 cm timber) halfway up each roof slope, carried on a post or a cross-wall every 3 m or less, halves the rafter run. Post load = 3.0 kPa × roof width carried by the purlin × post spacing; check it with §7.6. The post must stand on a **cross-wall or its own footing**, never on a floor joist mid-span.
2. **Ridge beam on posts:** removes the thrust of B2 (but check the loads on the posts).
3. **King-post truss** (tie beam, two principal rafters, a central post hung from the ridge, two struts) at 3 m centres, with purlins between trusses. At 6 m width the thrust is **roughly 18 kN** at the tie ends and the joints are demanding **[UNCERTAIN]**. Build and test **one** truss on the ground with sandbags or barrels first; do not use a truss you have not loaded to at least **1.5 × the design load**.

---

## Part E. Building Season, Cold Weather and First-Winter Plan

### E1. A Central-Alberta Build Calendar (Log Cabin)

| When | Work |
|---|---|
| **Dec–Mar (year 0)** | Cut logs; drag them out on snow or ice sleighs |
| **April** | Walk the site during melt (C1); dig ditches; lay the gravel pad once the ground has thawed and is **firm, not boggy** |
| **May–early June** | Peel logs while the bark slips easily (a spud or drawknife is needed on winter-cut logs); stack them off the ground; set piers and sills; floor. *Last spring frosts usually end in late May to early June* **[UNCERTAIN: check local records]** |
| **June–August** | Raise walls; cut openings; roof frame and covering **before** September |
| **September** | Door, window, chimney and stove; chink in dry, frost-free weather |
| **October** | Bank the walls, insulate, split and stack firewood (**3–6 cords**); move in |
| **November onward** | Interior work only |

### E2. Working in Cold

1. **Lime, clay and mortar must not freeze for at least 5 days after placing**, and should be placed only when the air stays above **+5 °C**. Frozen lime mortar crumbles in spring.
2. **Ice on logs, skids and ladders kills.** Clear it first and dust the footing with sand or ash.
3. **Frozen wood chops badly and checks:** steel is brittle below about **−25 °C [UNCERTAIN]**; warm axes and chisels inside your jacket; do cutting work in the afternoon.
4. **Winter raising is the last resort.** Use it only if the roof must go on before a snowfall that cannot be avoided. Joints cut or pegged in frozen wood loosen when it thaws and dries.
5. **Daylight** in December is about **7 hours**; plan for it, with light and a second person.

### E3. Racing the First Snow: The Priority Order

If you are building late and freeze-up is close:

1. **Roof first** (a plain, steep, boarded roof with sod or bark over it is faster than shakes).
2. **Close the walls** (moss and mud chinking, even if rough; it is repaired next summer).
3. **Door** (a heavy plank door on leather or iron hinges, with an inside latch).
4. **Stove and chimney** with a **non-combustible** base and clearance (**Vol 1 Ch 3**, **Vol 6 Ch 2**).
5. **Firewood stacked** inside the shelter (3 cords minimum) and a **second exit** or a window large enough to climb out of.
6. Floor, shutters, interior and finish last.

### E4. Post-in-Ground Buildings (Barns, Sheds)

Cheap and quick, **but the post rots at ground level in 10–20 years** (perhaps 30–40 with tamarack and charring) **[UNCERTAIN]**.

1. Use **tamarack, or peeled, seasoned, charred spruce**. Set each post with its **wide butt end down**.
2. Dig the hole **at least 1.0–1.2 m deep** (about **¼ to ⅓ of the post's length**) and **at least 30 cm wider** than the post.
3. Put a **flat stone or 15 cm of gravel** under the butt; **backfill with gravel or stone**, tamped in 15 cm layers, **not clay** (clay holds water at the rot line).
4. **Char** the buried length and 30 cm above it; tar it (**Vol 4 Ch 6**). **Slope the surface** away from the post.
5. **Frost jacking:** a smooth, peeled, gravel-backfilled post is lifted less. Spike a **cleat or hardwood cross-piece** to the post about 30 cm above the butt to resist uplift from wind on a barn roof.
6. **Brace** with diagonals; poles in soil alone **rack** in wind.

---

## Part F. More Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| **Plates bow outward between bents; rafters slip off** | Ties only at bents (B2) | Add a tie to every rafter pair now; a rope or iron strap is a stop-gap |
| **Ridge sags 3–6 cm after a first heavy snow** | Rafters too light, no purlin or ties | Shore under the ridge with a post; shovel the roof from the ground; add a purlin (D4) |
| **Summer glare and overheating through the south window** | Overhang too short | Lengthen the overhang (B1) or add a removable awning pole and brush screen |
| **Spring pool at one wall** | No drip trench or wrong ground slope | C3 steps 4–5; dig out and regrade |
| **Mice or squirrels in the loft** | Open gaps at the eaves | Close with stone chips set in lime; mesh |
| **Powdery wood (frass) below a beam** | Wood-boring beetles | Peel any remaining bark; cut out the damaged section; do not use such timber for load-bearing members; keep it dry. (A probe sinking more than 5 mm = rot; powdery frass = borers.) |
| **Carpenter ants in a wet corner** | Moisture in the log | Find and fix the leak first; replace soft wood; they follow moisture |
| **Damp, mouldy sill on one side** | Soil banked against the wall; drip splash | Remove the bank; add a gravel strip; extend the eaves |
| **Smoke smell or heat from the chimney wall** | Insufficient clearance | Stop using it; restore 45–60 cm clear air gap or a masonry shield |
| **Joint won't close on raising day** | Not test-fitted flat, or green swelling | Pare tenon cheeks; never drive it with a heavy maul; check the numbering first |
| **Peg splits when driven** | Peg too thick, too wet or offset too much | Taper the point; use dry hardwood; reduce the offset to 3 mm |

---

## Part G. Added Checklists

### G1. Before Raising a Frame (Go / No-Go)

- [ ] Sills level (water level within 5 mm) and **diagonals equal within 10 mm**
- [ ] Every joint numbered on **both** parts and **test-fitted flat**
- [ ] Pegs: right length, tapered, dry hardwood, count checked
- [ ] Drawbore offsets checked (3 mm dry, up to 5 mm green)
- [ ] Temporary braces cut, **pegged to stakes at 45°**, in place
- [ ] Rope team, pike-pole team, leader and calls agreed; **crew ≥ 1 person per 25 kg** of the heaviest bent
- [ ] Ground clear, boards under ladders, no one under the bent
- [ ] **Wind below 20 km/h**, not raining or icy; ground thawed and firm
- [ ] First-aid kit and a runner who knows where help is (**Vol 1 Ch 4**)
- [ ] Rehearsed on a **1:10 model**

### G2. Weekly Checks, First Year

- [ ] Doors and windows free? If not, widen the gaps (B3)
- [ ] New cracks in the chinking: patch in dry weather
- [ ] Any pegs backing out: tap them back
- [ ] Probe sills and post bases (more than 5–6 mm = rot)
- [ ] Snow depth on the roof (C5); drifts at the door
- [ ] Drip trench and ditch clear

---

## Part H. Practice Drills Added (continue the numbering of §14)

10. **Thrust model:** a stick triangle with a string tie; load the ridge with a bucket of sand; cut the tie and watch the feet splay. Do it before you leave any house without ties.
11. **Window-shade test:** hold a ruler out from a wall at your planned overhang length and mark the shadow at noon on one date each month.
12. **Gravel pad trial:** build a 2 × 2 m pad and see after the spring melt how dry it stays; copy it under the house if it works.
13. **Peg test:** make five pegs and drive them into a draw-bored scrap joint; hang buckets and weights on the tenon until it slips. Record the load in your own wood and use it in place of the 3–5 kN guess.

---

## Part I. Uncertainty Added in Pass 3

- **Peg capacities (3–5 kN per 25 mm hardwood peg)**, **king-post thrust numbers**, **snow-fence drift distances**, **shrinkage percentages**, **frost-free dates** and **post-in-ground lifespans** are all **approximate** and **untested**; verify locally before relying on them.
- All **thrust and plate calculations** use plain hand mechanics (pinned rafters, uniform load, 5 MPa allowable stress). Real roofs have uneven snow (drifts, one-sided loading), which is why **ties on every pair and an extra margin** are required.
- Vol 10 Ch 2 §15.1 still carries an out-of-date post line (see A6); a later pass on that chapter should fix it.

---

## Revision pass 3 (2026-12-02): what changed

**Errors fixed:** June window-shading example (A1); plate overloaded by roof thrust when only bent ties were used (A2/B2); one-size settling gap (A3/B3); sod weight inconsistency (A5); post-size conflict with Vol 10 (A6); wall-log volume (A7).
**Added:** overhang shading table and design rule; thrust formula with worked example and "tie every pair" rule; settling gap formula; April site walk, cut-off ditch, gravel pad, footing drain, eave trench, snow-fence rules, snow-weight field rule; joinery layout (reference face), proportion table, cutting order, other-joint sizes, wide-roof options; central-Alberta build calendar, cold-weather rules, first-snow priority order, post-in-ground rules; extra troubleshooting rows; go/no-go raising checklist; weekly first-year checks; four more drills.
**Still open:** field-verify frost depth, ground snow load, shrinkage and peg strength; illustrations (joints, bent raising, shading); update Vol 10 Ch 2 §15.1; trim the main chapter by about 1,500 words in a final editing pass (roof and insulation material duplicated from Vol 6 Ch 3 first).
