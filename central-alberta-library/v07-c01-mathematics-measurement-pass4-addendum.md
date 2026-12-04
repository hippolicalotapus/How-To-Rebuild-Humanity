# Volume 7, Chapter 1 — Pass 4 Addendum
## Mathematics, Measurement & Surveying: corrections, safety for survey parties, the Alberta survey grid as a ruler, cold-weather measuring, field cards and planners

> **Status.** Add-only companion to `v07-c01-mathematics-measurement.md` (main text, pass 2) and `v07-c01-mathematics-measurement-pass3-addendum.md` (Sections A–K). Nothing in either file has been removed. Section letters here continue as **Part A–J** so they do not clash with the pass-3 letters. Where this addendum disagrees with either earlier file, **this addendum wins**; where it disagrees with `ERRATA-qa-major-items.md`, the ERRATA wins. Written 2026-12-04. Numeric examples were recomputed by machine before writing.
>
> **Tags used:** **[UNCERTAIN]** best-available figure; **[GEN]** general figure from memory; **[VERIFY]** needs a label, test, map or reference. Figures checked against a source on 2026-12-04 are marked **[CHECKED]** with the source in Part I.

---

## Part A — Cross-reference corrections

The chapter map in `00-front-matter.md` is the authority. Every "Vol X Ch Y" reference in the main chapter and the pass-3 addendum was checked.

| Where | Says | Problem | Correct target |
|---|---|---|---|
| Main chapter §7.8, first bullet ("gravity-fed water routes (Vol 1 Ch 1; Vol 6 Ch 4)") | Vol 1 Ch 1 | Vol 1 Ch 1 is *Threat Assessment and the First 72 Hours*. Water is its own file. | **Water = `v01-c01-water.md`** (Vol 1 Ch 1b). Pipes, gradients, wells and irrigation: `v06-c04-wells-pumps-irrigation.md` (Vol 6 Ch 4). |
| Pass-3 §E.3 and §K ("careful clock-making (Vol 9 Ch 2)", "Precision clock-making and master standards: Vol 9 Ch 2") | Vol 9 Ch 2 | Vol 9 Ch 2 is *Steel and Machine Tools*. It is the right place for making precise metal parts, but timekeeping itself (sundials, equation of time, pendulum, water clock) is taught in **Vol 7 Ch 5** (`v07-c05-earth-science-weather-calendar.md`) and **Vol 7 Ch 2 Experiment 7** (`v07-c02-physics-mechanics.md`). | Use Vol 7 Ch 5 and Vol 7 Ch 2 for method; Vol 9 Ch 2 only for machining gear wheels and arbors. **[VERIFY: whether Vol 9 Ch 2 contains a clock-making section; the pointer is kept as "machining only" until checked.]** |
| Pass-3 §E.2 ("Southern Cross method in Vol 1 Ch 6") | Vol 1 Ch 6 | Correct file, but irrelevant in Alberta; the Southern Cross is not visible. Harmless; do not teach it first. | `v01-c06-navigation-first-90-days.md` (Pole Star and noon-sun methods are the Alberta ones). |
| Header and §K ("Navigation: Vol 1 Ch 6") | Vol 1 Ch 6 | Correct. | — |
| Header ("Calendar, sun angles and weather: Vol 7 Ch 5"; "Teaching and record-keeping: Vol 7 Ch 6"; "Forces, levers, machines: Vol 7 Ch 2") | Vol 7 Ch 5 / 6 / 2 | Correct. | — |
| Header and §7.5 ("Wells, pumps and irrigation gradients: Vol 6 Ch 4"; "Roads and mill races: Vol 6 Ch 5, Vol 5 Ch 1"; "Roof framing, masonry layout, site planning: Vol 6 Ch 1–3, Ch 6") | Vol 6 / Vol 5 | Correct. | — |
| Header and §K ("Weights, measures and fair trade: Vol 8 Ch 3"; "Population doubling: Vol 8 Ch 5"; "Binary: Vol 5 Ch 6; Vol 9 Ch 3") | Vol 8 / 5 / 9 | Correct. | — |
| §7.8 ("contour ploughing (Vol 2 Ch 6)") | Vol 2 Ch 6 | Correct (soil and permaculture). | — |

**Wrong-way pointers to *this* chapter that other chapters may carry** (check on assembly): any chapter that sends a reader here for "dosage arithmetic" should go to **Vol 3 Ch 3 §1** for the dose itself; this chapter teaches only the arithmetic and the checking habit (Card 7 below).

**Ambiguity fixed.** The pass-3 addendum's "Part 7.6 of the main chapter" (declination, in §E.4) means main-chapter **§7.6, step 5**, now superseded by Card 2 below for central Alberta numbers.

---

## Part B — QA-report and ERRATA items that touch this chapter (resolved, safer value used)

`ERRATA-qa-major-items.md` has **no numbered item** that edits this chapter. `QA-report.md` lists these for V7C1; each is closed here.

### B1. Diagonals (QA: "§3.3/§7.9 diagonals" — open)
**Problem.** Main §3.3 step 4 says "Equal diagonals = square corners" and §7.9 says "equal diagonals = square". Equal diagonals are **necessary but not sufficient**: a symmetrical trapezoid (one end longer than the other) also has equal diagonals, and a four-sided shape can have equal diagonals and still be skewed if the sides were pegged unequal.

**Corrected rule (use this).** A four-cornered layout is a true rectangle only when **both** hold:
1. **Opposite sides are equal** (A–B = D–C and B–C = A–D), each pair within 1 cm in 10 m; **and**
2. **The two diagonals are equal** within the tolerance below.

**Tolerance.** For a layout with sides *a* × *b* and diagonal *d*, a corner out of square by a small angle ε (radians) changes the diagonals by Δd ≈ 2abε/d. Worked case, 10 m × 8 m (d = 12.81 m): **1 cm of diagonal difference = 0.046° = about 6 mm of sideways error across the 8 m side.** That is acceptable for a timber house. **Rule: diagonals equal within 1 cm in layouts up to 12 m; within 2 cm up to 25 m; re-peg if worse.** [GEN]. The earlier "1 cm in 10 m" wording (§7.9 step 2) is ambiguous — it could be read as "1 cm of diagonal difference per 10 m of diagonal length"; the figures just given replace it.

**Exercise 4 of Exercises 7** (28.3 vs 28.1 m, a 20 cm difference): the answer stands — not square; and note the opposite sides must also be checked.

### B2. Interpolation overclaim (QA: "§4.2 interpolation overclaim" — open)
Main §4.2 says the 5° table's interpolation error is "under 0.001 for sin and cos (about 0.05°)". Recomputed:
- The **forward** statement is true: finding a sine or cosine value from an angle, the error never exceeds **0.00095** (worst midpoints; relative error about 0.1 %).
- The "**about 0.05°**" is **not** true in reverse. Finding an *angle* from a value near the flat parts of the curve is far worse. Interpolated sin 87.5° = 0.9981 (true 0.9990); reading 0.9981 back gives **86.5°, a full 1° too small**. The same happens for cos near 0°/5° and for sin near 90°.
- **tan** interpolation errors (5° table): at 67.5° **+1.3 %**; at 72.5° **+2.1 %**; at 77.5° **+4.2 %**; at 82.5° **+12.6 %**. Above 70° never interpolate tan; use **tan θ = 1 ÷ tan(90° − θ)** with the 1° table in E1 below.

**Rule.** The 5° table is for quick forward work. For finding an **angle from a ratio** above 75° (or tan above 65°), or whenever you need better than ±0.5°, use the **1° table in Part E1**. For angles near 90°, work with the *complement* (the small angle), where sin ≈ tan ≈ angle in radians.

### B3. "Safety: N" in the QA status table (open)
The chapter had no safety content at all. Surveying kills people through ice, water, lightning, power lines, cliffs, trenches, wildlife, cold and sun-glare, and **wrong arithmetic can kill** (doses, loads, spans). **Part C below supplies the missing safety section.** Safety status should be upgraded from N to Y once Part C is merged.

### B4. Declination figure disagrees across chapters (new)
The library gives three different numbers: V1C6 and V7C5 say **13–15° E**; V10C2 (Quick Reference) says **14–16° E [UNCERTAIN]**. The World Magnetic Model (WMM2025, epoch 2025.0) gives **Calgary +13.29°, Red Deer +13.40°, Edmonton +13.51° east [CHECKED, Part I]**. The Quick Reference value is about 1–2° too high for the 2020s. **Safer working value for the whole central-Alberta region: 13–14° east, to be confirmed by the shadow method (Card 2) before any long walk.** Because the error from a wrong value grows with distance (1° ≈ 1.7 m per 100 m ≈ 175 m per 10 km), a stale 15° instead of 13.5° costs about 260 m over 10 km. **Action for V10C2 on assembly:** change "~14–16° E" to "~13–14° E (2025); check against noon Sun or Pole Star".

### B5. Frost depth and snow-load pointers (QA minor list)
This chapter places benchmarks, datums and foundation levels (§7.9) but never states the frost depth. Footings must go below frost; the authoritative figure is in **Vol 6 Ch 2** (`v06-c02-masonry-earth-building.md`). The Glossary (V10C3) was reconciled to **2.4 m** — use that until Vol 6 Ch 2 says otherwise **[UNCERTAIN]**. Roof design snow load for pitch tables (main §4.6): **2.0 kPa** (Vol 6 Ch 1/Ch 3); not 1.5.

### B6. Swell factor (open item from pass 3)
The 20–30 % swell in pass-3 §C.5 remains **[UNCERTAIN]**. A field test is given in Part E7 (dig, heap, measure). Until a community has done it, add **30 %** for planning haul volumes in clay soils and 20 % for sandy soils.

### B7. Items on the wider QA list that this chapter does **not** carry
Potato dates, hantavirus, anthrax burial, quarantine days, grain-bin line, ammonia, grindstone speed, lye vinegar, alcohol weights, wool scour temperature: none appear here. No action.

---

## Part C — Safety for surveyors, measurers and calculators (new; add to the front of the chapter on assembly)

> **Rule 0.** Never survey alone. Two people minimum; tell someone where you are going and when you will return (library rule). Carry a whistle and a rope.

### C1. Hazards in the order they kill
| Hazard | What happens | Rule |
|---|---|---|
| **Ice** (levelling or measuring across a frozen slough, lake or river) | Breakthrough, cold-water shock, drowning | Stay off until at least **15 cm for one person on foot (20 cm group; 25–30 cm horse and sled; 40 cm+ loaded team)** (library rule). Ice varies: a river, a creek mouth, springs, reeds and snow-covered patches are thinner. **Measure thickness by drilling at every 15–30 m**, with a rope-tied second person on the shore. Do not run a traverse across ice if there is a land route. **[GEN]** |
| **Water** (river width, ford, gully) | Drowning | Measure river width by the **no-crossing** methods in §4.4/§7.4C. Never wade to place a rod. Never survey a flooded ford. |
| **Cut banks and gullies** | Collapse | Stay back from the edge of a cut bank at least **1.5 × its height** **[GEN]**. Sight across; do not stand at the edge to hold a rod. |
| **Wells, cellars, pits, bins, mines** | Bad air, collapse | Measure a well's depth **from the top** with a weighted, marked line. Never enter any of these to measure unless the air is tested by ventilation and a rope-and-lookout rule is followed (Vol 1 water chapter, Vol 6 Ch 4). A flame is not a dependable gas test. |
| **Trenches and pits you are laying out** | Collapse, burial | Do not enter a trench deeper than your waist without sloped or shored sides and a second person on top **[GEN]**. Spoil heap at least 0.6 m back from the edge. |
| **Overhead and fallen power lines** | Electrocution | Treat every old power line as live. **Do not raise ranging poles, levelling rods or staffs near any line** — a 3 m pole raised carelessly can touch. Look up before every raise. Stay clear of a fallen line by at least a span's length and do not cut or move it. |
| **Lightning** | Death | Count seconds from flash to thunder: **about 3 s per kilometre** at 20 °C (3.2 s/km at −30 °C, so the rule is slightly pessimistic in winter). **If the count is under 30 s (≈ 10 km), stop work, drop poles and tapes, leave ridges, open ground and lone trees, and crouch in a low spot (not under a tree).** Stay 30 minutes after the last thunder. Wet wooden or metal poles are poor insulators. **[GEN]** |
| **The Sun** | Permanent eye damage | **Never look at the Sun through a sight, tube, clinometer, glass lens or mirror.** Take noon-Sun altitudes by **shadow only** (stake and shadow, Card 3). A pinhole image on a card is also safe. |
| **Snow glare** | Snow blindness | In late winter and spring, wear slit goggles or a dark band; do not stare at a sunlit snowfield through a long sighting day (**[VERIFY which Vol 1 chapter covers snow blindness: Ch 2–4]**). |
| **Cold** | Frostbite, hypothermia | At −20 °C or colder do not do fine instrument work with bare fingers for more than a couple of minutes; plan sights in short bursts; keep a warm shelter and fire at the base station (Vol 1 Ch 2–3). A lantern or stove for warmth is used outdoors or with full ventilation: **no combustion indoors without ventilation.** |
| **Wildlife** | Bear, moose, cougar, wolf | Make noise in bush; keep the party together; carry deterrents; keep lines of sight clear (Vol 1 Ch 5, Ch 6). Do not run a long traverse alone through brush at dawn or dusk. |
| **Heights** (ladders, towers, trees, roofs) | Falls | Do not climb trees or towers for a sight. Use a sighting platform, a hill, or similar triangles from the ground. Roof work is not for children under 16. |
| **Fire** | Grass and bush fire | In dry spring and late summer, never burn a "sighting fire" or use fire to mark lines. Carry water or a wet sack when working in dry grass; keep a firebreak where you cook. |
| **Children** | Sharp tools, ice, water, height | Children under 16 may do **calculation, pacing, tally and mapping practice**; they do not do ice, river, trench, well, roof or felling work (library rule). |

### C2. Safety of calculation itself
A wrong number kills slowly and silently: a wrong dose, a beam too light, a well rope too short, a water pipe sloped uphill. **Critical calculations** are anything that decides a medicine dose, a structural load or span, a mixture of chemicals, a bleach dilution, a brine strength or a fuel mixture. For these, follow **Card 7**. Never use a slide rule, a log table or interpolation for a dose or a chemical strength; use long arithmetic, in the units on the label, by two people independently.

---

## Part D — Duplicate material: where the single authoritative copy lives

Do not delete the copies here (nothing is cut). Point readers to the first-named location when the details differ.

| Topic | Copies | **Authoritative location** | Note |
|---|---|---|---|
| Sun declination by date, noon-Sun altitude, shadow length | Pass-3 §E.1 table; V7C5 §2 (sun table); V1C6 §2.x | **V7C5** (`v07-c05-earth-science-weather-calendar.md`, §2 and §8.3) for the daily table | The pass-3 declination table (to ±0.5°) stays as a quick check. V7C5's table is at 53° N and has day length and sunrise direction; use it for planning. |
| True north from the Sun and stars; shadow-circle method | Pass-3 §E.4; V7C5 §8.1; V1C6 | **V7C5 §8.1** (full figure and accuracy statement) | Card 2 here adds only the Alberta numbers. |
| Latitude from noon Sun and Pole Star | Pass-3 §E.1–E.2; V7C5 §8.3; V1C6 | **V7C5 §8.3** | This chapter's Card 3 adds the central-Alberta noon-clock table and the township check. |
| Declination conversion (subtract/add) | Main §7.6; V1C6 §2.3 conversion card; V7C5 §8.1 | **V1C6 §2.3 (conversion card)** | Card 2 here uses the same sign rule: map → compass **subtract** east declination; compass → map **add** it. |
| Alberta survey grid, range roads and township roads, dead reckoning | V1C6 §2.2; Part E2 below | **V1C6 §2.2** for walking and dead reckoning | Part E2 gives the grid as a *measuring standard* (lengths, areas, true north, latitude/longitude check). |
| Roof pitch and rafter factors | Main §4.6; V6C3; V6C1 | **Vol 6 Ch 3** for snow and pitch rules; main §4.6 for the arithmetic | Snow load 2.0 kPa. |
| Seconds pendulum 0.994 m | Main §5.1, §5.4; pass-3 §G; V7C2 Exp 7; V7C5 §7; V10C2 | **This chapter, §5.1 and pass-3 §G** (procedure); V10C2 for the one-line value | Local g effect is in Part E6 (0.9938–0.9941 m across central Alberta). |
| Unit conversions (inch, acre, gallon, psi…) | Main §5; pass-3 §H; V10C2 conversion cards; V8C3 | **V10C2** (Quick Reference) for printed cards; **V8C3** for market standards; this chapter for how the units are rebuilt | Imperial gallon note in Part E5. |
| Boiling point vs altitude (1 °C per 300 m) | Main §5.5; V1 water; V2C3 canning; V10C2 | **`v01-c01-water.md`** for water treatment; **Vol 2 Ch 3** for canning adjustments | Table in Part E6 gives local values; **canning times are not given here** — see Vol 2 Ch 3 **[VERIFY against current Health Canada guidance]**. |
| Volumes and grain bin capacities | Pass-3 §C.5; V8C4; V9C5; V2C2 | **V2C2 and V8C4** for seed and yield planning; this chapter for geometry | Bushel conversions in Part E5. |
| Hand-washing, bleach tables, ergot brine, ghee, sand filters, boiling fuel | — | Not in this chapter | Nothing to point. |

---

## Part E — New content

### E1. Sine and tangent at every degree (closes the pass-3 "open item")

Computed directly (not by recurrence), four decimals. **Row = tens of degrees; column = units.** Example: sin 37° = row 30, column 7 = **0.6018**. Cosine: **cos θ = sin(90° − θ)** (cos 37° = sin 53° = 0.7986). Linear interpolation between adjacent 1° entries is good to ±0.00004 for sin and cos; it is good for tan up to about 75°.

**Sine**

| θ | 0° | 1° | 2° | 3° | 4° | 5° | 6° | 7° | 8° | 9° |
|---|---|---|---|---|---|---|---|---|---|---|
| **0°** | 0.0000 | 0.0175 | 0.0349 | 0.0523 | 0.0698 | 0.0872 | 0.1045 | 0.1219 | 0.1392 | 0.1564 |
| **10°** | 0.1736 | 0.1908 | 0.2079 | 0.2250 | 0.2419 | 0.2588 | 0.2756 | 0.2924 | 0.3090 | 0.3256 |
| **20°** | 0.3420 | 0.3584 | 0.3746 | 0.3907 | 0.4067 | 0.4226 | 0.4384 | 0.4540 | 0.4695 | 0.4848 |
| **30°** | 0.5000 | 0.5150 | 0.5299 | 0.5446 | 0.5592 | 0.5736 | 0.5878 | 0.6018 | 0.6157 | 0.6293 |
| **40°** | 0.6428 | 0.6561 | 0.6691 | 0.6820 | 0.6947 | 0.7071 | 0.7193 | 0.7314 | 0.7431 | 0.7547 |
| **50°** | 0.7660 | 0.7771 | 0.7880 | 0.7986 | 0.8090 | 0.8192 | 0.8290 | 0.8387 | 0.8480 | 0.8572 |
| **60°** | 0.8660 | 0.8746 | 0.8829 | 0.8910 | 0.8988 | 0.9063 | 0.9135 | 0.9205 | 0.9272 | 0.9336 |
| **70°** | 0.9397 | 0.9455 | 0.9511 | 0.9563 | 0.9613 | 0.9659 | 0.9703 | 0.9744 | 0.9781 | 0.9816 |
| **80°** | 0.9848 | 0.9877 | 0.9903 | 0.9925 | 0.9945 | 0.9962 | 0.9976 | 0.9986 | 0.9994 | 0.9998 |

**Tangent** (above 80° the numbers change fast; use tan θ = 1 ÷ tan(90° − θ))

| θ | 0° | 1° | 2° | 3° | 4° | 5° | 6° | 7° | 8° | 9° |
|---|---|---|---|---|---|---|---|---|---|---|
| **0°** | 0.0000 | 0.0175 | 0.0349 | 0.0524 | 0.0699 | 0.0875 | 0.1051 | 0.1228 | 0.1405 | 0.1584 |
| **10°** | 0.1763 | 0.1944 | 0.2126 | 0.2309 | 0.2493 | 0.2679 | 0.2867 | 0.3057 | 0.3249 | 0.3443 |
| **20°** | 0.3640 | 0.3839 | 0.4040 | 0.4245 | 0.4452 | 0.4663 | 0.4877 | 0.5095 | 0.5317 | 0.5543 |
| **30°** | 0.5774 | 0.6009 | 0.6249 | 0.6494 | 0.6745 | 0.7002 | 0.7265 | 0.7536 | 0.7813 | 0.8098 |
| **40°** | 0.8391 | 0.8693 | 0.9004 | 0.9325 | 0.9657 | 1.0000 | 1.0355 | 1.0724 | 1.1106 | 1.1504 |
| **50°** | 1.1918 | 1.2349 | 1.2799 | 1.3270 | 1.3764 | 1.4281 | 1.4826 | 1.5399 | 1.6003 | 1.6643 |
| **60°** | 1.7321 | 1.8040 | 1.8807 | 1.9626 | 2.0503 | 2.1445 | 2.2460 | 2.3559 | 2.4751 | 2.6051 |
| **70°** | 2.7475 | 2.9042 | 3.0777 | 3.2709 | 3.4874 | 3.7321 | 4.0108 | 4.3315 | 4.7046 | 5.1446 |
| **80°** | 5.6713 | 6.3138 | 7.1154 | 8.1443 | 9.5144 | 11.43 | 14.30 | 19.08 | 28.64 | 57.29 |

**Checks (do these when you copy the table).** sin 30° = 0.5000; sin 45° = 0.7071; sin 60° = 0.8660; sin 90° = 1; tan 45° = 1.0000; sin²θ + cos²θ = 1 for any row (sin 37° = 0.6018, sin 53° = 0.7986: 0.3622 + 0.6378 = 1.0000 ✓). Exercises 4 re-done: sin 22° = **0.3746** exactly (the 5° table gave 0.3742).

**Using the 1° tables.**
- *Angle from a ratio.* A roof rises 1.9 m over a 4.0 m run: tan θ = 0.475 → between 25° (0.4663) and 26° (0.4877): (0.475 − 0.4663)/(0.4877 − 0.4663) = 0.41 → **25.4°**.
- *Height from a distance and an angle.* From 40 m away the top of a barn is seen at 31.5°: tan 31.5° = 0.6009 + 0.5 × (0.6249 − 0.6009) = **0.6129**; height above eye = 40 × 0.6129 = **24.5 m**. (Add eye height.)

### E2. The Alberta survey grid as a ready-made ruler and compass

Rural central Alberta was laid out by the **Dominion Land Survey** (DLS). If any roads, fences or survey posts survive, the grid gives you **a distance standard, a true-north reference, and an independent check on latitude and longitude** without any instruments. V1C6 §2.2 covers walking and counting roads; this section covers the *measuring* uses.

**Facts [GEN; section size and numbering CHECKED, Part I; road-allowance widths and spacing [VERIFY] against a surviving map or the roads themselves].**
- A **section** is about **1 mile square = 1,609 m = 640 acres = 259 ha**. A **quarter section** is **805 m (½ mile) on a side = 160 acres = 64.7 ha**. A **township** is 36 sections (6 × 6 miles ≈ 9.66 km square ≈ 9,324 ha).
- Sections are numbered in a snake pattern: **1 at the south-east corner of the township, running west to 6; 7 is above 6 and runs east to 12; 13 above 12 runs west to 18; … 36 at the north-east corner.**
- A **legal description** reads, for example, **NE 14-38-27 W4**: north-east quarter of section 14, township 38, range 27, west of the 4th meridian. The **4th meridian is 110° W** (the Alberta–Saskatchewan border); the **5th is 114° W**. Townships are counted **north** from the 49th parallel (the US border); ranges are counted **west** from each meridian.
- **Road allowances** were reserved along the section lines: **1 chain wide (66 ft = 20.1 m)**, north–south about every mile and east–west about every two miles (in practice, the "range roads" run about every 1.6 km and the "township roads" about every 3.2 km; V1C6 §2.2). Many are unbuilt. About every **24 miles (4 townships) a "correction line"** makes roads jog sideways.
- Iron survey posts and stones mark some section corners. Treat them as **historical monuments of known position**; note them in your master record (Part H, planner P3).

**E2.1 Distance standard.** Count the **range roads** (north–south roads about 1 mile apart) you pass: *n* roads = about *n* × 1.61 km. Calibrate your odometer or pace on a stretch of 4–5 miles (V1C6). A section line gives you a calibration line of **exactly 1 mile ≈ 1,609 m** between centrelines **[UNCERTAIN: ± a road width; jogs at correction lines]**.

**E2.2 True north from a range road.** Range lines are run along **true meridians**. On a **straight, unbent range road** (one that follows the allowance, not a diagonal highway), a compass sighting along the road centreline gives the **local declination** directly: *declination = bearing of true north (0°) minus compass reading along the road*. Example: you sight north along the road and the needle reads **346.5°** (i.e. 13.5° west of the road line) → the road is at true 0°, magnetic north is **13.5° east** of true north. Check the result against the shadow method (Card 2) before trusting it; some roads bend slightly or are not on the allowance **[UNCERTAIN: ±1°]**.

**E2.3 Latitude check from the township number [UNCERTAIN, ±0.1°].** Townships are 6 miles = 9.656 km = **0.0868° of latitude** high. Township *T* starts at

  **φ(south edge of township T) ≈ 49.00° + (T − 1) × 0.0868°**

and ends 0.0868° farther north. *Examples:* Township 38: 49 + 37 × 0.0868 = **52.21° to 52.30°** (Red Deer, 52.27° N, falls inside — **[GEN]** the town is in Township 38; check the road signs). Township 52 starts at **53.43°**; Township 53 starts at **53.52°**. Use this as an **independent check on the noon-Sun latitude of Card 3**: if the two differ by more than 0.5°, one of your readings is wrong.

**E2.4 Longitude check from the range number [UNCERTAIN, ±0.1°].** Each range is 6 miles (9.656 km) wide, so a range is **9.656 ÷ (111.3 × cos φ)** degrees of longitude wide. At 52.5° N that is 0.1425°; at 53.5° N, 0.1459°.

  **λ(west edge of range R) ≈ meridian + R × 9.656 / (111.3 × cos φ)** (W of 4th: meridian 110°; W of 5th: 114°)

*Check:* Range 27 W4 at 52.27° N: 110 + 27 × 0.1421 = **113.84° W** (Red Deer is at 113.81° W). Range 24 W4 at 53.5° N: 110 + 24 × 0.1459 = **113.50° W** (Edmonton centre at 113.49° W). Range 20 W4 at 53.0° N: **112.88° W** (Camrose at 112.84° W). Use this to fix your **longitude to about ±0.1° (≈ 7 km)** — far better than the ±4° (300 km) available from the Sun and a clock (pass-3 §E.3).

**E2.5 Worked example — fencing a quarter section.** A quarter section is 805 m × 805 m. Perimeter 4 × 804.7 = **3,219 m (3.2 km)**. Posts at spacing *s*: N = 3,219 ÷ s → **1,073 posts at 3 m, 805 at 4 m, 644 at 5 m**, plus extra bracing at corners and gates. Post spacing and wire rules: Vol 6 Ch 5 (`v06-c05-roads-bridges-fences-mills.md`). Area 64.75 ha; for what a quarter section can feed and how many workers it needs, use Vol 2 Ch 2 and Vol 8 Ch 4 (this chapter gives only the geometry).

### E3. One-page cards

**CARD 1 — Square corner and layout check (fixes main §3.3 and §7.9)**
1. Peg the four corners. Measure **both pairs of opposite sides**; each pair equal within 1 cm in 10 m.
2. Measure **both diagonals**; equal within **1 cm (layouts to 12 m), 2 cm (to 25 m)**.
3. Rope-square each corner with 3-4-5 (or 6-8-10, 9-12-15) as a cross-check.
4. Drive batter boards 1 m behind each corner; transfer lines; re-check after digging.
5. Mark the datum and set its height with the water or A-frame level; footing depth is below frost (Vol 6 Ch 2, **2.4 m [UNCERTAIN]** from V10C3).
*Example, 8 m × 6 m cabin:* diagonals must each be **10.00 m** (a 6-8-10 triangle). 10.02 and 9.99 → difference 3 mm: fine. 10.05 and 9.95 → difference 10 cm: re-peg.

**CARD 2 — Declination, central Alberta (replaces the 14–16° figure)**
- **Working value: 13–14° EAST of true north** (WMM2025: Calgary 13.3°, Red Deer 13.4°, Edmonton 13.5°) [CHECKED]. Further north and west (Grande Prairie, Hinton) may be 1° more; check.
- **Map → compass (planning a walk): SUBTRACT 13.5°** from the true bearing. True west 270° → set **256.5°** on the compass.
- **Compass → map (plotting what you saw): ADD 13.5°**. Compass 150° → true **163.5°**.
- **Error check.** If you subtract when you should add (or the reverse), your error is **twice** the declination (27°): over 1 km that is **450 m off course**.
- **Calibrate it yourself, same day:** (a) the shadow-circle line (V7C5 §8.1) lies true north–south; lay the compass on it; the needle's angle from the line is your declination. (b) Or sight along a straight range road (E2.2). Write the value, date and place in planner P4.
- **Change with time.** The declination drifts a fraction of a degree a year in this region, and the sign of the drift can change **[UNCERTAIN]**. Re-measure **every year**. A topographic-map margin diagram gives *grid* declination for its publication year; correct for the **convergence angle** to get the true declination (NRCan).
- **Daily wobble.** A compass seldom wanders more than about **2°** in southern Canada from magnetic activity (NRCan); in an aurora storm treat bearings as ±2–5° **[GEN]**.
- **Stay 3 m from iron** (belt buckle, knife, vehicle, wire fences, power lines): a fence can swing the needle by 10° or more.

**CARD 3 — Latitude from the noon Sun, with a stake (central Alberta)**
1. Plant a stake exactly vertical (plumb bob), 1.00 or 2.00 m of it above level ground.
2. From a few minutes before solar noon, mark the tip of its shadow every 5 minutes. The **shortest** shadow is solar noon. Measure it.
3. Altitude α = arctan(stake ÷ shadow); zenith distance z = 90° − α; **latitude = z + δ** (δ from V7C5 §2 or pass-3 §E.1; Sun south of you).
4. *Worked example (central Alberta).* 1 Nov: 2.00 m stake, shortest shadow **4.92 m**. tan α = 0.4065 → α = **22.1°**; z = 67.9°; δ(1 Nov) = −15.4°; **latitude = 67.9 − 15.4 = 52.5° N**. ✓ (Red Deer 52.3°, Lacombe 52.5°.)
5. Compare with the township check (E2.3). Differences over 0.5° mean a leaning stake, a sloped ground, or a timing error.
6. **Expected noon altitudes at 52.5° N** (noon altitude = 90° − 52.5° + δ): 21 Dec **14.1°**; 1 Feb 20.0°; 1 Mar 29.2°; **21 Mar / 23 Sep 37.5°**; 1 May 52.4°; **21 Jun 60.9°**; 1 Aug 55.4°; 1 Nov 22.1°. **Shadow of a 1 m stake at noon:** 21 Dec ≈ **4.0 m**; 1 Mar 1.8 m; equinox **1.3 m**; 1 May 0.8 m; 21 Jun **0.56 m**.

**When is solar noon on the clock?** A salvaged watch may still show Mountain Standard Time (MST), or Daylight Time (MDT = MST + 1 h) in summer. **Solar noon in mean time** = 12:00 + 4 min × (longitude west of 105°) **− equation of time** (EoT is positive when the Sun is ahead of the clock; **[GEN]**):

| Place | Long. W | Mean solar noon (MST) | Place | Long. W | Mean solar noon (MST) |
|---|---|---|---|---|---|
| Lloydminster | 110.0° | 12:20 | Wetaskiwin | 113.4° | 12:34 |
| Camrose | 112.8° | 12:31 | Edmonton | 113.5° | 12:34 |
| Drumheller | 112.7° | 12:31 | Red Deer | 113.8° | 12:35 |
| Stettler | 112.7° | 12:31 | Calgary | 114.1° | 12:36 |
| Lacombe | 113.7° | 12:35 | Rocky Mountain House | 114.9° | 12:40 |

Then **subtract the EoT** (add 1 hour for MDT): **Edmonton: 1 Jan 12:37; 11 Feb 12:48 (Sun 14 min late); 21 Mar 12:41; 14 May 12:30; 21 Jun 12:36; 26 Jul 12:41; 21 Sep 12:27; 3 Nov 12:18 (Sun 16 min early); 21 Dec 12:32** (all MST; **[GEN, ±2 min]**). Town positions are **[GEN]**; check against a map.

**CARD 4 — Level-run protocol (one page)**
1. Instrument midway between points; **BS distance ≈ FS distance** (cancels curvature and tilt).
2. Record every reading in the field book (planner P1). Never erase; strike through.
3. HI = elevation + BS; new elevation = HI − FS. **Sights under 60 m for careful work (100 m maximum).**
4. **Arithmetic check at the end of every page:** ΣBS − ΣFS = last elevation − first elevation.
5. **Close the loop** to the start; tolerance **10 mm × √(km)** careful, **30 mm × √(km)** rough. A 250 m run is 0.25 km; √0.25 = 0.5; careful tolerance **5 mm**.
6. Leave benchmarks on a **deep-set post or large stone below frost depth**; a shallow stake moves with frost heave (several cm). Re-check benchmarks each spring.
7. **Winter:** frozen ground heaves and thaws, so winter levels are for rough work only; re-shoot final grades after the thaw. Do not use a water level when the tube water is near freezing; see E4.

**CARD 5 — Calibrate your own pace, cord and chain (once a season)**
1. Measure a 100 m course with the master rod or a tape (two directions, within 1 part in 1,000).
2. Walk it 3× normal, 3× fast, 3× carrying a load; record paces. In **snow or snowshoes** your pace is **much shorter** (often 10–20 % **[GEN]**): calibrate on snow in winter.
3. Compare the cord or chain against the master rod; wax and stretch new cord; record the stretch.
4. Record in planner P2.

**CARD 6 — Which method for which job (decision card)**
| I need… | Use | Accuracy | Where |
|---|---|---|---|
| a square corner now | 3-4-5 or 6-8-10 rope; check both diagonals **and** opposite sides | ±5 mm per 10 m | Card 1 |
| height of a tree or barn | similar triangles, shadows, or clinometer + tan (E1) | ±2–3 % | main §3.4, §4.4 |
| river width | congruent-triangle method | ±2 % | main §7.4C |
| fall of a ditch or pipe | water level or A-frame, closed run | ±10 mm × √km | Card 4 |
| true north | shadow circle (V7C5 §8.1) or straight range road (E2.2) | ±1–2° | Card 2 |
| declination | compass vs shadow north | ±1° | Card 2 |
| latitude | noon stake shadow (Card 3) cross-checked with township (E2.3) | ±0.5° | Card 3 |
| longitude | range number (E2.4) | ±0.1° | E2 |
| distance, fast | pacing or counting range roads | ±3–5 % | Card 5; V1C6 |
| field area | triangles, shoelace, offsets (main §7.6; pass-3 §C.4) | ±1–2 % | main §7.6 |

**CARD 7 — Critical-calculation protocol (doses, loads, chemical strengths, spans)**
1. **Write the formula first**, then the numbers with units, then the answer with units.
2. **Estimate** in one digit before calculating; if the answer is more than 10 % away from the estimate, stop and find the error.
3. **Second person recomputes** independently from the original numbers (not from yours), by a different method if possible.
4. **No slide rule, log table or interpolation** for a dose or strength. Long arithmetic only.
5. **Read the label or source again** for the units (mg versus g, litre versus millilitre, mm versus m).
6. If doses: round **down**, not up. Doses are in Vol 3 Ch 3 §1; first-response only.
7. Write the final figure, who calculated and who checked, and the date in the field book.

### E4. Cold-weather measuring (central Alberta winters to −30 °C)
- **Steel tape or chain** contracts: **0.012 mm per metre per °C [GEN]**. A tape standardized at 20 °C used at −30 °C (ΔT = 50 °C) is **6 cm per 100 m too short**, so you will *record* distances **0.06 % too long**: 100.00 m measured becomes 99.94 m true. Correction per 100 m: **1.2 cm for 10 °C, 2.4 cm for 20 °C, 3.6 cm for 30 °C, 4.8 cm for 40 °C, 6.0 cm for 50 °C**.
- **Cord and rope:** length changes with **moisture and frost** more than with temperature. A wet cord that freezes stiffens and may shorten; a dry waxed cord is steadier. Calibrate against the master rod **on the same cold day** (Card 5).
- **Wooden rods:** stable in length with temperature but swell with moisture (up to ~0.1–0.2 % across the grain; much less along it **[GEN]**). Use seasoned, painted hardwood; keep the master rod indoors.
- **Pegs in frozen ground:** drive pilot holes with a steel bar and mallet; frozen-in stakes loosen in thaw. Use stones and snow-tamped cairns for temporary marks.
- **Water (hose) level in cold:** water in the tube **must not freeze**; a frozen tube is a pipe-bursting hazard and gives a false level. Keep the tube inside your coat until used. A **strong salt brine (about 20 % salt by weight, freezing near −16 °C [GEN])** lowers the freezing point; use the **same liquid in both arms** and no air bubbles. Below about −15 °C, level indoors, with an A-frame or a plumb-bob level, or wait for a thaw.
- **Sound in cold:** speed of sound ≈ **331.3 + 0.606 T (m/s)**, so **343 m/s at 20 °C, 331 at 0 °C, 313 at −30 °C**. The thunder rule is **3.2 s per km** at −30 °C. Winter thunder is rare; the same rule applies to echo ranging.
- **Snow depth** changes datum: record the date and snow depth with every winter level reading; re-shoot critical levels in thaw.
- **Short days:** noon Sun is only **14° high on 21 December** and the shadow of a 2 m stake is **8 m** — plan the whole session between 10:00 and 14:00 and keep a lantern for note-reading indoors, not inside a closed shelter without ventilation.

### E5. Units and conversions peculiar to Alberta

**Grain bushels (Canadian legal weights per bushel [GEN]; check any salvaged label [VERIFY]):**

| Crop | lb/bu | kg/bu | **1 bu/acre = kg/ha** | 1 t/ha = bu/acre |
|---|---|---|---|---|
| Wheat | 60 | 27.2 | **67.3** | 14.9 |
| Peas | 60 | 27.2 | 67.3 | 14.9 |
| Rye | 56 | 25.4 | 62.8 | 15.9 |
| Flax | 56 | 25.4 | 62.8 | 15.9 |
| Canola | 50 | 22.7 | 56.0 | 17.8 |
| Barley | 48 | 21.8 | 53.8 | 18.6 |
| Oats | 34 | 15.4 | 38.1 | 26.2 |

*Example:* an old farm record says "wheat 50 bu/ac" → 50 × 67.3 = **3,365 kg/ha (3.4 t/ha)**. A **bushel in the grain trade is a weight**, not a volume, so a "2,000-bushel bin" of wheat holds 2,000 × 27.2 = **54.4 t**, filling about **70 m³** (the volume bushel is 35.24 L; check by weighing, as in Part 5.3 of the main chapter). For seed rates and yields use Vol 2 Ch 2 (**hand-broadcast seed rates are higher than drilled**: V2C2 §6.2).

**Gallons.** **Canadian containers, signs and older records before the 1980s may use the *imperial* gallon (4.546 L)**; US goods use **3.785 L**. A salvaged "gallon" can is the wrong size by 20 %: test it with a litre cube (main §5.3) before using it for a recipe, brine or fuel mix.

**Land and distance:** 1 mile = 8 furlongs = 80 chains = 320 rods = 1,609 m; 1 chain = 20.12 m; 1 section = 640 acres = 259 ha; ¼ section = 160 acres = 64.7 ha; 1 acre = 0.4047 ha; **1 hectare = 2.471 acres** (main §Exercises 5 uses this).

### E6. Local values for standards and constants

**Seconds pendulum, central Alberta.** Local gravity falls slightly with height and rises with latitude. Computed from the standard gravity formula **[GEN]**: **Edmonton (53.55° N, 668 m) g = 9.8118 m/s² → L = 0.9941 m; Red Deer (52.27° N, 855 m) 9.8101 → 0.9940 m; Calgary (51.05° N, 1,045 m) 9.8084 → 0.9938 m.** So **0.994 m is correct for the whole region to 0.02 %**; the pendulum is not limited by gravity but by timing and measurement. Expected cycle count in a 200 s test: 100.0 for a 0.9940 m pendulum with small swings (pass-3 §G).

**Boiling point of water, central Alberta [GEN, ±0.3 °C]:** boiling point ≈ 100 − (elevation in m) ÷ 300 °C.

| Place | Elevation | Boiling point |
|---|---|---|
| Edmonton | 668 m | **97.8 °C** |
| Red Deer | 855 m | 97.2 °C |
| Rocky Mountain House | ~1,000 m | 96.7 °C |
| Calgary | 1,045 m | 96.5 °C |

Use it to check thermometers and to adjust cooking times (Vol 2 Ch 4), **not** as a substitute for the boiling and treatment rules for drinking water in `v01-c01-water.md`: **a rolling boil is still the signal for safe drinking water; the altitude does not change the rule.** Canning-time adjustments are in Vol 2 Ch 3 **[VERIFY against current Health Canada or NCHFP guidance before using any time]**.

**Speed of sound and echo ranging:** 331.3 + 0.606 T m/s; see E4.

### E7. Worked examples for central Alberta

**W1 — Staking a cabin 8 m × 6 m on a gentle slope.**
1. Level a datum post 30 cm above the highest corner. Using the water level, transfer the datum to all four corner stakes. Highest corner reads 0.00; others read +0.12, +0.31, +0.44 (they are lower by those amounts).
2. The cabin on stone piers needs the sill level: piers rise from the footing, so the downhill pier is **44 cm** taller than the uphill pier. Check a second time from the opposite direction.
3. Diagonals each **10.00 m** (8 and 6 make a 3-4-5). Opposite sides each 8.00 and 6.00 m (±1 cm).
4. Footings **below frost depth** (Vol 6 Ch 2).
5. Check again after digging. Record in planner P1.

**W2 — Ditch to drain a low spot to a creek 400 m away.**
1. Level run from the low spot (BM = 100.00 m): after four set-ups the creek bank reads **99.20 m**. Total fall available **0.80 m over 400 m = 1 in 500 (0.2 %)**: this is a gentle channel, appropriate for a field drain (Vol 6 Ch 4; V2C6). **[VERIFY drain-grade ranges against Vol 6 Ch 4.]**
2. The ditch invert must be **above** the creek's spring-flood level; check the water mark.
3. Peg every 20 m with the design invert height; cut to the pegs.
4. Re-run the levels after the first thaw.

**W3 — Drain on a slope of 1 in 28.** A paddock slopes **1 in 28** (3.6 %). A straight downhill ditch of that gradient scours (erodes). Instead, run the ditch **across** the slope at a small angle θ to the contour: **sin θ = (ditch gradient) ÷ (slope gradient)**. For a ditch gradient of **1 in 200**: sin θ = 28 ÷ 200 = 0.14 → **θ = 8.0°**; for **1 in 500**: sin θ = 0.056 → **θ = 3.2°**. Find the contour direction with the level (Exercise E8), then lay the ditch off the contour by θ.

**W4 — Tracking the declination of the year.** At the start of each spring set the compass on the shadow-circle north line (V7C5 §8.1); the needle's angle from that line is your declination (**Card 2**). Record in planner P4; two consecutive years' readings show the drift.

**W5 — Distance by echo, in winter.** At −20 °C, c = 319 m/s. A shout returns from a bluff in 2.5 s: distance = 319 × 2.5 ÷ 2 = **399 m**.

### E8. Contour-map exercise (closes the pass-3 "open item")
Spot heights (m) on a 25 m grid, east (x) and north (y). Rows from north to south:

| y \ x | 0 | 25 | 50 | 75 |
|---|---|---|---|---|
| **75** | 101.8 | 102.6 | 103.5 | 104.0 |
| **50** | 101.2 | 102.0 | 102.9 | 103.6 |
| **25** | 100.7 | 101.4 | 102.2 | 103.0 |
| **0** | 100.2 | 100.9 | 101.7 | 102.5 |

Tasks: (1) Draw the **102.0 m contour** by interpolating along each row. (2) What is the slope between (0, 0) and (75, 75)? (3) Where would a ditch at 1 in 200 start at (75, 0) and run to the west? (4) How steep is the straight route along the south edge, (75, 0) to (0, 0)?

**Answers.** (1) Row y = 75: 101.8 → 102.6: 102.0 is 0.25 of the way, **x = 6.3**. Row y = 50: 102.0 occurs at **x = 25** exactly. Row y = 25: 101.4 (x = 25) → 102.2 (x = 50): 0.75 of the way, **x = 43.8**. Row y = 0: 101.7 (x = 50) → 102.5 (x = 75): 0.375, **x = 59.4**. Join (6.3, 75), (25, 50), (43.8, 25), (59.4, 0): a line running north-west to south-east. (2) Rise 104.0 − 100.2 = 3.8 m over √(75² + 75²) = 106.1 m → **1 in 27.9 (3.6 %)**. (3) A ditch at 1 in 200 along its length must leave the contour at sin θ = 27.9/200 → **θ = 8.0°** to the contour. (4) South edge: fall 102.5 − 100.2 = **2.3 m over 75 m = 1 in 32.6 (3.1 %)**: too steep for a ditch without drop structures or stones (Vol 6 Ch 4).

### E9. Quick checks for the log, slide-rule and trig tables
- **Log table spot-checks:** log 2 = 0.3010; log 3 = 0.4771; log 7 = 0.8451. Check: log 6.3 (row 6.3, column 0) = 0.7993; log 7 + log 9 = 0.8451 + 0.9542 = 1.7993 → 63 → mantissa 7993 ✓.
- **Trig-table spot-checks:** sin 30° = 0.5000 ✓; sin 17° = 0.2924 and sin 73° = 0.9563 (cos 17°); 0.2924² + 0.9563² = 0.0855 + 0.9145 = 1.0000 ✓.
- **Slide-rule check:** 2 × 3 = 6 (7.53 + 11.93 = 19.46 cm = 25 × log 6 = 19.45 ✓).

---

## Part F — Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| Layout's diagonals differ by more than 1–2 cm | Corner out of square; a peg moved; tape sagged or too slack | Re-measure with tape taut and level; move the **corner peg** that is common to the *longer* diagonal by half the difference along the other diagonal; re-check sides and diagonals |
| Diagonals are equal but the shape looks lopsided | Trapezoid, not rectangle (equal diagonals alone are not enough) | Check opposite sides; fix whichever side pair differs |
| Level loop does not close (error over tolerance) | Reading error; unequal sight lengths; rod not plumb; bench mark moved (frost heave) | Re-run the section; hold the rod with a plumb bob or a rocking technique (read the *lowest* value as the rod rocks forward and back); compare the benchmark with another |
| Traverse closing error over 1 in 300 | Compass bearing error (iron nearby); a pace-length error; a skipped leg | Take **forward and back bearings** on each leg: they must differ by exactly 180°; a difference of 2° or more means local attraction (iron) at one station — re-take from a clear spot. Re-measure the longest leg. |
| Compass reading changes when you move a few steps | Iron nearby | Step 3 m away; remove knives, wire, vehicles |
| Declination looks wrong | Sign applied the wrong way; stale 15° or 14° | Card 2: subtract for map → compass, add for compass → map; re-measure by shadow |
| Noon-Sun latitude 1–2° off | Stake not vertical; ground sloped; timing wrong; declination used the wrong way | Plumb the stake; level the ground; mark the shadow tip every 5 min; draw the sun and horizon before choosing + or − |
| Pendulum period drifts | Cord stretching; swing too wide; bob large; draught | Pass-3 §G; use a metal wire or fine sinew; amplitude under 10° |
| Slide-rule answers wrong in the last digit | Marks drawn too thick; scales not identical | Re-draw with a fine point; compare C and D scales against the table at ten points |
| Log-table answers off by a factor of 10 | Decimal point (characteristic) | Estimate first; write the number in scientific notation |
| Cord or chain keeps reading long | Stretched | Compare with the master rod; re-stretch; wax |
| Pegs lean or lift | Frost | Re-set after thaw; use deeper pegs |
| Tape reads short or long in cold | Thermal contraction (E4) | Apply the correction or calibrate on the same cold day |
| Arithmetic check fails (casting out nines) | Transposed digits, a carry error | Recompute carefully; casting out nines misses swapped digits (§1.3) |
| Grain or hay estimate is off | Bulk density differs | Weigh a known volume (main §5.3) |
| Ditch does not drain | Reversed fall; blockage; lip higher than invert | Re-level from the outlet back to the head; confirm the last peg elevation |

---

## Part G — Fillable planners (copy into the field book)

**P1 — Level-run field book**
| Station | BS | HI | FS | Elevation | Distance | Remarks |
|---|---|---|---|---|---|---|
| BM ____ | | | | | | |
| | | | | | | |
| | | | | | | |
| | | | | | | |
| Σ | ____ | | ____ | | | |

Check: ΣBS − ΣFS = ______; last − first elevation = ______; **difference = ______ (limit 10 mm × √km careful, 30 mm × √km rough)**. Date ______ Observer ______ Rod ______ Weather/snow ______

**P2 — Cord, chain, pace calibration**
| Date | Tool | Reading on 100 m course | Correction | Temperature / wet or dry | Who |
|---|---|---|---|---|---|
| | | | | | |

**P3 — Master standards register (rod, litre cube, kilogram, pendulum, benchmarks)**
| Standard | Made/found (date) | Material and place kept | Value / length | Compared with (date) | Difference | Keeper |
|---|---|---|---|---|---|---|
| Master rod | | | | | | |
| 10-cm water cube | | | | | | |
| 1 kg weight | | | | | | |
| Pendulum 0.994 m | | | | | | |
| Benchmark 1 (position, height, depth below frost) | | | | | | |
| Survey post / stone (legal description) | | | | | | |

**P4 — Yearly compass and sun check**
| Date | Place | Method (shadow / road) | Declination measured | Latitude by noon Sun | Latitude by township | Longitude by range | Notes |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**P5 — Noon-Sun log**
| Date | Stake height | Shortest shadow | α = arctan | δ (from table) | Latitude | Clock time of shortest shadow | EoT note |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

**P6 — Traverse sheet**
| Leg | Length (m) | Fore bearing (magnetic) | Back bearing | Difference from 180° | True bearing (add declination) | Northing | Easting |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
Closing error ______ m; ÷ perimeter = 1 in ______ (limit 1 in 300–500 compass work).

**P7 — Annual survey-teaching schedule (per settlement)**
| Month | Job | People | Done |
|---|---|---|---|
| Mar–Apr (thaw) | Re-check benchmarks; re-measure declination; recalibrate cord | 2 | |
| May | Lay out fields and gardens; square corners (Card 1) | | |
| June | Noon-Sun latitude at solstice; pendulum test | | |
| Sept | Level drains before freeze-up; re-check water lines | | |
| Dec | Winter solstice sun check (noon altitude 14°); indoor tables and teaching | | |

---

## Part H — Additional exercises with answers

1. A cabin is staked **9 m × 7 m**. What diagonal must each measure, and what difference between diagonals is acceptable?
2. A quarter section is fenced with wire on posts every 4 m. How many posts for the perimeter (ignore gates)?
3. A 1.5 m stake casts a **2.70 m** shadow at solar noon on 1 March. Latitude? (δ = −8.3°)
4. A compass reads **346.5°** along a straight range road known to run true north. Declination?
5. A steel tape standardized at 20 °C measures 150.00 m at −25 °C. True length?
6. Find the angle whose tangent is **0.475** (use E1).
7. An old record gives oats 70 bu/acre. Convert to kg/ha.
8. Repeat the check: 0.2924 (sin 17°) and 0.9563 (cos 17°): what is the sum of squares?
9. A ditch must have a gradient of 1 in 300 on a slope of 1 in 30. At what angle to the contour should it run?
10. A mile of fence (1,609 m) with posts every 3.5 m needs how many posts?

**Answers.**
(1) √(81 + 49) = √130 = **11.40 m**; tolerance **1 cm** (layout under 12 m). (2) 3,219 ÷ 4 = **805 posts** (+ corners and gate posts). (3) tan α = 1.5 ÷ 2.70 = 0.5556 → α = **29.1°**; z = 60.9°; latitude = 60.9 − 8.3 = **52.6° N**, matching the expected noon altitude of 29.2° at 52.5° N (Card 3). Always compare with the expected value before accepting a result. (4) 360 − 346.5 = 13.5° → **13.5° east**. (5) Tape too short: ΔT = −45 °C; 150 × 12 × 10⁻⁶ × 45 = 0.081 m. The tape is 8.1 cm short, so the true length is **149.92 m** (i.e. a recorded 150.00 m means 149.92 m on the ground). (6) 25° gives 0.4663, 26° gives 0.4877: **25.4°**. (7) 70 × 38.1 = **2,667 kg/ha (2.7 t/ha)**. (8) 0.0855 + 0.9145 = **1.0000** ✓. (9) sin θ = 30 ÷ 300 = 0.1 → **θ = 5.7°**. (10) 1,609 ÷ 3.5 = **460 posts** (+ the end post = 461).

---

## Part I — Verification log (figures on the verify list that appear in this chapter)

| Figure | Where in chapter | Result | Source |
|---|---|---|---|
| **Magnetic declination, central Alberta** | main §7.6 step 5; pass-3 §E.4; Card 2 | **Calgary +13.29°, Red Deer +13.40°, Edmonton +13.51° east** (World Magnetic Model WMM2025). NRCan confirms declination is **slowly changing** (rate depends on place; "annual change does not remain constant"), that **topographic-map margin values are grid declination**, and that **fluctuations seldom exceed ~2°** in southern Canada. The library's V10C2 range (14–16° E) is too high; V1C6/V7C5 (13–15°) are acceptable. Use **13–14° E**. [CHECKED] | magnetic-declination.com city pages (Edmonton 334750; Red Deer 337316; Calgary 334022; WMM2025); NRCan "Magnetic declination" (geomag.nrcan.gc.ca/mag_fld/magdec-en.php, modified 2025-12-15); NOAA NCEI Geomagnetic Calculator (ngdc.noaa.gov/geomag-web/) is the recommended source for a current value. |
| Section and township size, section numbering | E2 | 1 section ≈ 1 mile square ≈ 640 acres; 36 sections per township; snake numbering. [CHECKED for size and numbering] | Pioneer Acres "Alberta's land survey system"; "Understanding Western Canada's Dominion Land Survey System"; Wikipedia "Dominion Land Survey". Road-allowance widths/spacings, meridian positions: [GEN]/[VERIFY]. |
| Latitude/longitude from township and range | E2.3–E2.4 | Method tested against Red Deer, Edmonton and Camrose positions (±0.05°). Accuracy ±0.1° [UNCERTAIN]. | Computed; compare with the town positions from the map. |
| Local gravity and pendulum length | E6 | 0.9938–0.9941 m across central Alberta. [GEN] | Standard gravity formula (international gravity formula with free-air correction), computed. |
| Boiling point vs altitude | E6 | 100 − h/300 °C; Edmonton 97.8, Calgary 96.5 °C. [GEN] | Rule of thumb; canning-time adjustments **not** given here. |
| Ice thickness | Part C | 15 cm one person on foot; 20 cm group; 25–30 cm horse and sled; 40 cm+ loaded team (library rule in `00-front-matter.md`; not modified). [UNCERTAIN; field-check by drilling] | Library safety principles. |
| Speed of sound, steel expansion, bushel weights | E4, E5 | [GEN]; bushel weights **[VERIFY]** against current Canada Grain Act schedule or a salvaged label. | — |
| Bleach/chlorine doses, canning times, cure ratios, selenium/copper, varroa control | — | **Not present in this chapter.** No verification needed here. | — |

---

## Part J — Revision pass 4 summary and open items

**Added.** Cross-reference corrections (one wrong reference; clock-making pointer clarified); QA closures (diagonals rule, interpolation limits, safety section, declination reconciled to 13–14° E, frost and snow pointers, swell-factor note); **Part C survey-party safety** (ice, water, cut banks, wells, trenches, power lines, lightning, the Sun, snow glare, cold, wildlife, heights, fire, children) and critical-calculation safety; duplicate-material pointer table; **1° sine and tangent tables**; **Alberta survey grid as a ruler** (distance standard, true north from a range road, latitude from township number, longitude from range number, quarter-section fencing); **seven one-page cards** (square corner, declination, noon-Sun latitude with solar-noon clock table, level run, calibration, method decision card, critical-calculation protocol); cold-weather measuring; Alberta units (bushels, gallons, land); local pendulum and boiling-point values; five worked examples; contour-map exercise with answers; troubleshooting table; seven fillable planners; ten new exercises with answers.

**Open items remaining.**
1. **Field test** of the pendulum, noon-Sun and township-latitude methods by a real settlement.
2. **Merge** Part C safety into the front of the chapter and raise V7C1's safety rating.
3. V10C2 on assembly: change "14–16° E" to "13–14° E (2025)".
4. **[VERIFY]** road-allowance spacing and widths, correction-line positions, and the township numbers of named towns, against a surviving map or the roads themselves.
5. **[VERIFY]** bushel weights against the Canada Grain Act or a salvaged label; canning time adjustments (Vol 2 Ch 3).
6. **[VERIFY]** whether Vol 9 Ch 2 has a clock-making section (pointer).
7. Swell factors on local soils (E7/B6 test); drain-grade ranges versus Vol 6 Ch 4.
8. A hand-drawn contour map from a real level survey and a worked longitude-by-signal example (pass-3 open item) remain to be done in the field.
