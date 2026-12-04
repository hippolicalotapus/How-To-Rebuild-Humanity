# Volume 9, Chapter 2 — Steel, Machine Tools & Precision Manufacturing
## REVISION PASS 3 (addendum — read together with `book/v09-c02-steel-machine-tools.md` and `book/v09-c02-steel-machine-tools-pass2-addendum.md`)

*How To Rebuild Humanity — private edition. Same pattern as the earlier addenda: the main file (Pass 1 + Revision pass 1) and the pass-2 addendum are left untouched so nothing is lost or mistyped, and **everything below overrides both wherever they disagree**. Nothing was cut. Section numbers are **§P3.1 – §P3.18**; "R-numbers" are Revision-pass-1 sections (main file); "§P2.x" are pass-2 sections. Merge all three files at the next typeset.*

*Uncertainty flags are **[CHECK]**: textbook or historical values to confirm on your own furnace, steel, clay and ore. Where this pass re-derived a figure by arithmetic it says so.*

> **What this pass does.** (1) Re-checks pass 2 by arithmetic and reconciles one **safety-relevant contradiction** (grindstone rim speed: main file says 6 m/s, pass 2 said 10 m/s for unknown stones — §P3.1 settles it). (2) Closes the open items listed at the end of pass 2: **cutter-making** (drills, reamers, taps, dies, milling cutters, fly cutters, gear cutters, sharpening), **graded abrasives and micrometer-screw lapping**, **scraping the ways and line-boring**, **heat treatment of larger parts**, **boilers and steam safety**, **production engineering** (jigs, tolerance stack-up, sampling, control charts), a **first-lathe bill of materials with labour hours**, **dimensioned sketches and drawing conventions**, and an **independent-review package** for the safety content. (3) Adds **cold-climate shop notes** for central Alberta.

> **Scope reminder.** Tools, machines, farm and workshop hardware only. No firearm, ordnance, explosive or pathogen work is covered anywhere in this chapter or any addendum. Boilers (§P3.12) are covered **only** as low-pressure workshop power plant, with the safety checks first.

---

## §P3.1 — Corrections log and reconciliations (Revision pass 3)

| # | Where | Problem found | Correction |
|---|---|---|---|
| 1 | **Grindstone rim speed** — main file Part 6.5 and R14 say **about 6 m/s** for a hand- or water-driven stone of unknown strength; **§P2.1 item 8 and §P2.19.1 (pass 2)** said **10–12 m/s** for unknown stones. Pass 2 stated that it overrides the main file, so a reader following the "override" rule would run an unknown stone **about 1.7× faster** than the main file's deliberate, twice-corrected limit. Stress rises with the **square** of speed, so that is **≈ 2.8× the stress**. | A safety figure must never be silently loosened. | **Single rule, pass 3:** *unknown, salvaged, home-made-but-untested or cracked-looking stone → at most **6 m/s** (the lower figure).* **10 m/s** is allowed **only** for a stone that you cut from a bed whose behaviour you know, that has passed the ring test **and** a ≥ 10-minute no-load run behind a guard, **and** that has no water-soaked or frozen history (§P3.2). **15 m/s** is never exceeded for any natural sandstone at village scale. Table in §P3.16 (R-14 rpm values restated: 30 cm ≈ 380 rpm, 40 cm ≈ 285 rpm, 60 cm ≈ 190 rpm at 6 m/s). *Why the small number is still adequate:* traditional hand-cranked and treadle sharpening stones run at roughly 1–3 m/s, and that is enough to sharpen tools **[CHECK]**. A thin disc with a small axle hole has peak hoop stress about **(3+ν)/4 · ρ · v²** (ν ≈ 0.25, ρ ≈ 2,200 kg/m³): ≈ 64 kPa at 6 m/s, ≈ 180 kPa at 10 m/s, ≈ 400 kPa at 15 m/s. Sound sandstone has tensile strength of the order of 1–3 MPa, but a stone with a crack, a bedding-plane flaw, a soft band, or a water-weakened or frost-damaged structure may be **ten times weaker** — and you cannot see which you have. The 6 m/s limit is the margin that covers *the stone you cannot judge* **[CHECK]**. |
| 2 | §P2.5.3 power table | "164 W" and "490 W" were rounded oddly: 3.6 cm³/min × 45 W = **162 W**; 10.8 × 45 = **486 W**. | Use 162 W and 486 W (≈ 325 W and ≈ 730 W at the source with 50 % losses). Conclusions unchanged. |
| 3 | §P2.14.3 worked funnel | Chord of the 169.4° sector of radius 212.5 mm is **423.2 mm** (2 × 212.5 × sin 84.7°), not 423.1. | Trivial; use 423.2 mm. |
| 4 | §P2.13 | Several single-pair imperial change-gear ratios use tooth counts (86, 91, 95, 98, 100) that few village gear sets will contain. | Use the table only if you will actually cut those gears. §P3.5.6 adds a **compound-gear method** that reaches the same pitches with **only 20–60-tooth gears** (not repeated here in full: see the rule given there). |
| 5 | §P2.18.1 melting ladder | Brass entry "≈ 900 °C" is only the **melting range** of 60/40 brass (≈ 885–905 °C, solidus to liquidus); it is **poured** hotter, at ≈ 950–1,050 °C. Bronze 88/12 melts over ≈ 850–1,000 °C. | The ladder is a *marker*, not a pour temperature. Pour temperatures stay as in Part 3.2. |
| 6 | §P2.4.1 | Water-column gauge reads to ≈ 6 kPa on a 1.2 m board, but small blast furnaces (R4.3) quote 7–20 kPa. | For > 6 kPa, use a **taller U-tube mounted on a wall or tower (2 m ≈ 20 kPa)** or a **dead-weight piston gauge** (§P3.12.5). Never use mercury. |
| 7 | Main file Part 6.2 "Spindle … bored" | A **through-bore** spindle needs a deep-hole drill and a long boring bar that a village Mk 2 will not have. | A **solid spindle** with a **centre hole drilled only 30–50 mm deep** (for a live centre or a short taper) is acceptable for Mk 2; bar-feeding through the spindle is a Mk 3 feature. See §P3.14. |
| 8 | §P2.15.1 "efficiency 30–50 %" | Worm efficiency η = tan γ / tan(γ + ρ) with ρ = arctan μ. At γ = 4.6° it is ≈ 61 % (μ = 0.05), ≈ 44 % (μ = 0.10), ≈ 36 % (μ = 0.15). | "Plan on 35–60 %." Oil quality and a hard, smooth worm decide which end you get. |

**Arithmetic re-checks that passed in this pass** (recomputed by script): the whole involute table in §P2.11 (including the tip value, half-thickness 1.810° at r = 22 mm); the 36-block gauge-block set reaches **every** size 2.00–99.99 mm in 0.01 mm steps (checked by exhaustive enumeration, 0 misses); all **dividing numbers** for the 60-hole circle with a 40:1 head (every N ≤ 100 that divides 2,400); cone-pulley belt-length sums; back-gear centre distances (96 mm both pairs); screw-jack torque (80.3 N·m) and efficiency (31.7 %); cone-clutch torque (20.8 N·m); band-brake ratio (4.1); diffusion table for cementation; Napier-style safety-valve flow; spring and leaf-spring formulas; settling times for abrasives (§P3.7).

---

## §P3.2 — Cold-climate shop notes (central Alberta and similar)

The earlier text is correct for a shop at 15–25 °C. Central Alberta winters run to **−30 °C and below**; a village shop is unlikely to be warm all day. These are the effects that bite.

| Effect | What happens | Do this |
|---|---|---|
| **Dimensional drift** | Steel and cast iron grow ≈ **0.0117 mm per 100 mm per 10 °C** (iron ≈ 0.0105). A 900 mm bed that is 20 °C warmer at the headstock end than the tailstock end is ≈ **0.14 mm** longer on that side — twist and taper that no scraping fixes. | Fine work (0.01–0.02 mm) only when the whole shop has been within ± 2 °C for hours. Keep a **thermometer on the lathe bed**. Keep a stove at one end **well away** from precision machines; never let a draught or the sun fall on one end of a bed. Measure parts and gauges at the **same** temperature (let them sit together for an hour). |
| **Freeze damage to grindstones** | Sandstone soaks up water. Water in the pores that freezes can **split or spall** the stone, hidden inside. | **Never leave a sandstone standing in water, or wet, in a shop that can freeze.** Drain the trough; dry the stone; ring-test (R14) before the **first** run after any freeze, even if it looks fine. Treat any stone that has frozen wet as **unknown** (6 m/s limit, §P3.1). |
| **Frozen water traps** | Quench tanks, cooling troughs, water-wheel bearings, the U-tube blast gauge (§P2.4.1) freeze and burst. | Add stock salt or glycol-free brine to **quench tanks** (brine is an acceptable quench anyway); drain gauges; keep a small fire or lantern near key tanks. **Never** quench in a frozen-skinned tank — break the ice first, well away from the work. |
| **Frozen moulds and sand** | Green sand with 3–5 % water freezes into a rock and cannot be rammed. Frost in a mould sends metal out (steam). | Store sand **inside**, covered, and temper it (add water, mix) at room temperature on the day. Pre-warm flasks and cores. Do **not** pour into a mould that has felt cold-and-damp: dry it (Part 3.5, step 7). |
| **Refractory freeze–thaw** | Damp furnace and cupola linings crack and spall when water freezes in the clay. | Build and dry linings in the **warm season**; shelter furnaces from rain and snow; **slow-dry** every lining (Part 2.3) before the first fire of a campaign. |
| **Thickened oils and stiff belts** | Tallow and lard oil set; leather belts go hard and crack. | Use thinner mixed lubricant (**neat's-foot oil + a little rendered tallow, or lard oil with a little lamp oil/kerosene if any survives**); warm the oil can on the stove; dress leather belts with neat's-foot oil (not mineral substitutes) and warm them before the first run of the day; run the line shaft **at low load for 10–15 minutes** to warm bearings. |
| **Cold brittleness of iron and steel** | Wrought iron, mild steel and especially **phosphoric iron** (§P2.2) lose toughness below roughly −10 to −30 °C; chain links, hooks, axles, tines, lifting eyes, and cheap castings **snap suddenly at shock loads in deep cold** (transition temperature depends on the metal **[CHECK]**). | **Proof-load safety items in the cold** if they will be used in the cold; avoid shock (no sudden jerks on chains); prefer **fibrous, low-phosphorus wrought iron** and **normalised** steel for winter-service parts (§P3.11); never cast grey-iron lifting hooks; cold-bend-test (§P2.2) every batch. |
| **Condensation rust** | A cold tool brought into a warm shop sweats and rusts overnight. | Bring cold gauges and masters in **wrapped and oiled**; let them warm **before** unwrapping; wipe and re-oil before the day's use. Store masters in a **sealed oiled box** in the **warmest stable** place. |
| **Ageing castings** | Cold winters are *good* for castings: **freeze–thaw and large temperature swings relieve internal stress** — Part 3.7 recommends outdoor ageing. | Rough-machine, **leave outdoors one winter under cover** (stacked, supported at three points, rain-shielded), finish-machine in spring. |
| **Fire and CO** | Winter shops are closed up; furnaces and charcoal stoves make CO. | Same rules as Part 0, but **more strictly**: no unvented furnace indoors; a **draught vent** open at all times; never sleep in a shop with a charcoal fire. |
| **Hands and handling** | Cold hands lose feel; metal sticks to skin below ≈ −20 °C; cold-numb fingers slip on a lathe. | Warm-up breaks; **no bare skin on tools at below −20 °C**; liners under (not instead of) safe clothing; **still no gloves at a lathe or drill** (Part 0). |

---
## §P3.3 — Cutter-making I: drills and reamers

*(Closes the "cutter-making in depth" item of §P2.22. Tools here are plain carbon steel, 0.9–1.2 % C — crucible, shear, or old-file steel — so every speed in R11 and every hardness in §P2.16 applies. Taps and dies: §P3.4. Milling cutters: §P3.5. Sharpening: §P3.6.)*

### P3.3.1 Which drill for which job

| Drill | Make it | Good for | Weak point |
|---|---|---|---|
| **Spade (paddle) drill** | Forge a flat blade on a round shank and file the lips | Everything from 3 to 40 mm; the **first** drill to make; easy to re-grind | Holes wander unless a pilot hole or bush guides them; no flutes to clear chips, so withdraw often |
| **Straight-flute drill** | Round rod with two straight flutes filed or milled | Brass, soft metals, shallow holes | Packs chips in deep holes in steel |
| **Half-round ("pod") drill** | Round rod with half the section filed away at the end; the flat face is the cutting lip | Very accurate **short** holes and the first hole in a lathe centre | Deep holes need a pecking motion |
| **Hot-twisted flat drill** | Forge a flat blade, twist it hot 1–2 turns | Better chip clearance than a plain spade; roughly a "twist drill" | Poor geometry; weaker; fine for wood, soft metal and rough holes **[CHECK]** |
| **Milled-flute (true twist) drill** | Cut helical flutes with a form cutter on a geared mill (below) | Best, a real twist drill | Needs a lathe-mill, dividing head and gearing: a **Mk 3** project |

### P3.3.2 Spade drill: dimensions and steps

Dimensions for a drill of diameter **D**:

| Feature | Value |
|---|---|
| **Blade width** | D (make it 0.05–0.1 mm *over* for a clean, round hole; trim to size on a gauge) |
| **Blade thickness** | ≈ 0.15 D (minimum 1.5 mm) |
| **Blade length** | ≥ 3 D to reach into a hole, but **short is stiff**: use the shortest you can |
| **Point angle** (included) | **118°** for steel and iron; **130–140°** for hard metals; **90–100°** for soft brass/bronze if it grabs |
| **Lip relief** (clearance behind the cutting edge) | **8–12°** at the outer corner; **12–15°** towards the centre |
| **Body clearance** | The blade's back is relieved by ≈ 0.05–0.1 mm per 25 mm of length so the drill does not bind: file a slight back taper |
| **Chisel edge** | The very centre is a short flat; **thin it by filing** a small relief on each side so that it does not rub, but keep ≥ 0.1 D thickness at the centre for strength |
| **Rake** | Natural on a flat blade (≈ 0°–5°); for **brass**, make it truly **zero** by scraping the face flat; for **aluminium**, polish the face and use a keener lip |

**Steps (e.g., D = 10 mm, mild steel):**
1. Cut a 120 mm rod of **1 % C** steel, 10–12 mm diameter. Heat one end bright orange and **flatten** it to 1.5–2 mm thick, widening to ≈ 10.5 mm. Keep the shank round.
2. **Normalise** twice, then **anneal** fully (heat to red, ash-cool) so the file will cut.
3. File the blade symmetric about the axis: **both lips exactly equal in length and angle**. Unequal lips drill an oversize, bent hole and put all the load on one corner. Check with a **template** (sheet steel notched to the point angle) and a pair of dividers from the centre-point to each corner.
4. File the lip relief and the back taper. **Thin the chisel edge.**
5. **Harden:** heat the **blade only** to just past non-magnetic (cherry), quench **point-first, straight in, moved up and down** in water (small drills) or oil (thin or complicated). Do not quench the whole shank.
6. **Temper** to a **dark straw/brown (≈ 250 °C)** — hardness-ladder bar 3 (§P2.16) for steel; **straw (≈ 230 °C)** if you will cut only brass and soft metals (hard and sharp); **brown-purple** for rough work with shock. Re-polish the blade and watch the colour run **from the shank to the point**; quench when the colour reaches the lip.
7. **Test:** drill a scrap of **mild steel** at the R11 speed (≈ 12–20 m/min → 380–640 rpm for 10 mm). It should cut a smooth curl, not rub and squeal, and the **hole should be within 0.1 mm of size**. If it **chips at the corners** → temper higher; if it **blues and goes dull** → too hot (reduce speed, use oil) or too soft (retemper lower).

**Sharpening:** grind or file the two lips together; keep them **equal**; re-thin the chisel edge each time. A spade drill that is 20 mm long when new can be re-sharpened for years. **Never** hold the work by hand when drilling (Part 6.3).

### P3.3.3 Straight-flute and half-round drills

- **Straight-flute:** a round rod of steel, D mm; file or mill **two straight flutes** along it, each ≈ 0.3 D deep, leaving a **core** (web) ≈ 0.25–0.3 D thick at the point; the cutting lips are the flute edges at the point; point angle 118°; relief as above. **Back taper** 0.05–0.1 mm per 25 mm. Harden and temper as above.
- **Half-round ("pod") drill:** file away exactly half the round section for the last 2–3 D of the rod, so the end looks like a half-moon. The flat face passes **through the axis** — a very slight (0.02–0.05 mm) set *behind* the axis gives the cutting edge a small negative rake which resists grabbing in brass. The tip is ground to a flat **90° or 118°** point with lip relief. It makes a **very round, straight** hole, because its round back guides it. Withdraw often.

### P3.3.4 Milled-flute (twist) drills — the geared fluting set-up

A twist drill's two flutes are helical. The **helix angle h** and **lead** (axial advance per full turn) are linked by

**lead = π D / tan h**

| Material | Helix angle h | Why |
|---|---|---|
| Brass, bronze, soft | 15–20° | Slow helix does not pull in |
| Steel, cast iron | **25–30°** | General purpose |
| Aluminium, copper | 35–40° | Fast helix clears gummy chips |

**To cut a helix on a lathe-mill or universal mill** the work must turn through the right angle as the table moves. With a dividing head (worm 40:1, §P2.12) driven from the table leadscrew (pitch **P = 3 mm**, Part 6.2) through change gears, the head's worm shaft (crank) must make

**R = 40 × P ÷ lead = 120 ÷ lead** turns per leadscrew turn.

For **h = 30°** this simplifies to **R ≈ 22.05 ÷ D** (D in mm): the *smaller* the drill, the faster the head must turn per screw turn.

| D (mm) | Lead at 30° (mm) | R needed | Gears (screw : head) | Actual lead (mm) | Actual helix |
|---|---|---|---|---|---|
| 6 | 32.65 | 3.675 | 55 : 15 (R = 3.667) | 32.73 | 29.9° |
| 8 | 43.53 | 2.757 | 55 : 20 (R = 2.750) | 43.64 | 30.0° |
| 10 | 54.41 | 2.205 | 55 : 25 (R = 2.200) | 54.55 | 29.9° |
| 12 | 65.30 | 1.838 | 55 : 30 (R = 1.833) | 65.45 | 29.9° |

(Use whatever gear pairs your set has that give the same ratio: 11 : 3, 11 : 4, 11 : 5, 11 : 6. **Draw a sketch of your own gear train** — the direction of the helix depends on the number of idlers: a **right-hand drill** needs the same hand as a right-hand screw.)

**Steps**
1. Turn a round blank of D and about 10 D long; centre-drill the end for a **dead centre** and hold the other end in a collet or a **dividing-head chuck**.
2. **Swivel** the cutter axis (or the table) by **h** from the work axis so the flute runs along the helix. For a village lathe-mill, a **fly cutter** (single-point form tool) or a **small side-and-face cutter** on a vertical slide set at the helix angle is fine.
3. **Cutter profile:** the groove of a flute is roughly a **"J"** — a round-nosed cutter of radius ≈ 0.3 D with a flat back; cut to a depth leaving a **web ≈ 0.15–0.2 D** at the tip, thickening toward the shank to ≈ 0.3 D.
4. Cut the first flute along the full flute length (≈ 8–10 D); **index the work 180°** (= **20 turns of the crank** on the 40 : 1 head; no index plate needed); cut the second.
5. File or stone the **land margin** (the narrow cylindrical strip that guides the drill) to ≈ 0.1 D width, relieved **0.1–0.2 mm** behind the margin (**body clearance**).
6. Grind the point as for the spade drill: 118°, lip relief 10–12°, thin the web.
7. **Harden and temper** as above, **bar 3**. Fluted drills warp in the quench: dip **point-first, straight**, hold them in the bath and move vertically; straighten with a few light taps at ≈ 250 °C if needed.

**Honest expectation:** a village-made twist drill cuts well for a few dozen holes in mild steel and **many** in brass or cast iron; it is a **consumable**. A good sharpening routine (§P3.6) is worth more than a better first drill.

### P3.3.5 Reamers

A reamer finishes a drilled or bored hole to a **precise size and a smoother surface**. Remove **only 0.1–0.3 mm** per reaming (more makes the reamer chatter and cut a rough, oversize hole).

| Feature | Value |
|---|---|
| **Flutes** | 6 for 6–12 mm; 8 for 12–25 mm; 10 for 25–40 mm. Use **uneven spacing that stays symmetrical about the axis** so every flute still has a partner exactly opposite (you can then measure the diameter with a micrometer) and the chatter marks of successive teeth do not line up. Example for 6 flutes, spaced round the circle: 55°, 70°, 55°, 55°, 70°, 55° |
| **Flute depth** | ≈ 0.1–0.15 D |
| **Land width** (cutting-edge strip) | 0.5–1.0 mm for 10 mm; relieved behind with **≈ 5°** back clearance |
| **Chamfer (lead)** | **Hand reamer:** a long 1° taper over ≈ 1–1.5 D (starts the reamer true); **machine reamer:** 45° chamfer on the first 1 mm |
| **Margin/cylindrical land** | **0.1–0.15 mm** wide, hardened, **not** relieved, so the reamer keeps its size |
| **Size** | Cut to the **nominal** upper limit minus ≈ 0.01 mm; reamed holes often come out **0.01–0.02 mm larger** than the reamer **[CHECK]** — try one in scrap and **measure the hole with plug gauges** |
| **Material** | 1.1–1.2 % C steel, **fully hardened (bar 1–2)**; temper pale straw (≈ 210–230 °C) |
| **Taper reamer** | The same, ground to a **1 : 50 pin taper** (for taper pins) or the Morse taper of §P2.6.1 |

**Using reamers:** drill **0.2–0.4 mm under**; turn the reamer **only in the cutting direction** (never backwards: it chips the edges); use plenty of oil on steel (none on brass and cast iron); feed gently; withdraw **while turning**; **at half the drilling speed** on the machine (§P2.6.4) or by hand with a **tap wrench** held truly square.

**Mistakes:** reaming dry in steel (galls); reversing the reamer (chips teeth); leaving chips on the flutes (scores the hole); reaming more than 0.3 mm; letting the reamer drift because the pilot hole is bent (then bore with a boring bar, §P2.6.4, and ream last).

---

## §P3.4 — Cutter-making II: taps, dies and chasers (supplement to Part 7.3)

Part 7.3 outlines taps and dies in a paragraph each. Here is the bench detail.

### P3.4.1 A tap for M8 × 1.25 (worked dimensions)

| Feature | Value (mm) | Formula / note |
|---|---|---|
| Major (outside) diameter | **8.02–8.05** | Tap is cut **0.02–0.05 over nominal** so the tapped nut is not undersized after the tap wears |
| Pitch | 1.25 | |
| Thread depth (external) | **0.77** | 0.613 × 1.25 = 0.766 |
| Minor (core) diameter of the tap | **6.47** | 8.00 − 1.227 × 1.25 = 6.47 |
| Thread angle | 60° | Check with the 60° centre gauge (§P2.17 item 15) |
| Tap-drill (for the nut) | **6.8** | 8.00 − 1.25 = 6.75 → use 6.8 mm; ≈ 75 % thread engagement |
| Overall length | 70–80 | |
| Thread length | 28 (≈ 3.5 D) | |
| Shank diameter | ≈ 6.2 | A little under the **minor** diameter if you want the tap to pass through the nut; or equal to the major for strength |
| Square for the wrench | ≈ 5 | ≈ 0.6 D |
| Flutes | **3** (M3–M12), **4** for larger | A three-fluted tap is a stable cutter; **flute depth ≈ 0.25 D**, width ≈ 1/3 of the circumference |
| Chamfer (lead) | **Taper tap: 8–10 threads; plug: 3–5 threads; bottoming: 1–2 threads** | Taper the first threads to the minor diameter on the lathe, so each thread cuts a little deeper than the last |

**Steps**
1. Turn a blank of **1.0–1.1 % C** steel to 8.03 mm, taper the chamfer, cut the **shank and square**.
2. Cut the thread on the lathe with a 60° threading tool (Part 7.2 and R10). For a tap, **the thread-form accuracy** matters more than the surface finish: use the thread-pitch gauge at the end and **measure 10 pitches** against a trusted rule (R9) to confirm the pitch is 12.50 mm ± 0.05 mm.
3. **File or mill the 3 flutes** (round file, or a form cutter on the dividing head at three 120° positions). Remove burrs from the edges.
4. **Relieve** each land: file a **very slight relief (≈ 0.05–0.1 mm)** on the flank behind the cutting edge **of the chamfered portion only**, so each tooth cuts and does not rub. The full threads behind the chamfer should be left alone to guide the tap.
5. **Harden:** heat the whole threaded section evenly to just past non-magnetic; **do not overheat** (the thread crests burn off at yellow heat); quench in **oil** for a three-flute tap (thin lands) or **water for plain carbon steel only if the section is thick**; plunge **axially** and **stir gently**.
6. **Temper** to **dark straw/brown (≈ 250–260 °C)**; the shank square can be left **softer** (blue) by letting the colour run to it.
7. **Test** the tap on mild steel and cast iron, with oil. A tap that *snaps* is too hard; one that **dulls fast** is too soft. A **broken tap** in the hole: soak with oil, try to back it out with a thin screwdriver or punch **from the flute side**; as a last resort, **destroy it by tempering**: heat the part until the tap is **red hot**, then cool slowly; the tap anneals and can be drilled out.

### P3.4.2 A split adjustable die

| Feature | Value for M8 |
|---|---|
| Blank | 1 % C steel disc **≈ 25–30 mm** diameter (about 3–3.5 D) × **8–10 mm** thick (≈ D) |
| Bore | Drill and ream to **the major diameter minus 0.2 mm** (7.8 mm) |
| Thread | **Tap it with the finished tap** (so the thread is exact); lubricate; back the tap off every half turn |
| Cutting holes | Drill **4 relief holes** of **≈ 0.4 D = 3 mm**, **centred on the thread's root circle** and **spaced at 90°**, each cutting into the thread to leave **four cutting edges**; the die's front **lead** is a countersink chamfer **1.5–2 turns long** at ≈ 30° |
| Slot | Saw one **radial slot** through the wall (so you can close the die by ≈ 0.1–0.2 mm) |
| Holder | A cast or forged **stock** with two long handles; the die is **seated by a screw** that closes the slot, plus two set screws to open it |
| Heat treat | Harden in oil; temper to **dark straw (≈ 250 °C)** |

**Use:** start with the die **open** (loose) for the first cut, close the die for the second pass. **Chamfer** the end of the rod 45°; use **oil**; turn **half a turn forward, quarter turn back** to break chips. The die should be **square** to the rod — start with a **guide bush** or with the rod standing vertical in a vice.

### P3.4.3 Hand chasers and the "screw plate"

A **chaser** is a short, hardened bar with a **row of thread teeth** cut by a tap-like process (or filed to a 60° gauge). A skilled operator holds it on a rest against a **slowly turning** work piece (≈ 60–100 rpm) and "chases" a thread by hand, **the old way of cutting threads before leadscrews**. Use for short threads, re-cutting damaged threads, and cleaning scale from a finished thread. The older **screw plate**, a hardened plate with a graduated row of threaded holes, makes small screws and nuts: use it for clock, instrument and **micrometer-screw** work.

### P3.4.4 Thread standards: keep **one**

Do not make taps and dies in more than **one** standard. Write the chosen standard into the shop's standards book (Part 7.1) **and cut a set of taps and dies to it before anything else**. Imperial/metric mixes are a source of **stripped, cross-threaded and half-fitted fasteners**: reserve a **separate labelled box** for salvaged threads of the other standard and **never mix**.

---

## §P3.5 — Cutter-making III: milling cutters, fly cutters and gear cutters

### P3.5.1 Plain (slab) and side-and-face milling cutters

| Cutter diameter D (mm) | Teeth Z | Tooth pitch π D / Z (mm) | Tooth depth (mm) | Use |
|---|---|---|---|---|
| 25 | 6 | 13.1 | 5–6 | Small slots, keyways |
| 40 | 8 | 15.7 | 6–8 | General |
| **50** | **10** | **15.7** | **7–8** | Slabbing, flat faces — the first cutter |
| 63 | 12 | 16.5 | 8–10 | Wide faces |
| 80 | 14 | 17.9 | 9–11 | Large work |
| 100 | 16 | 19.6 | 10–12 | Heavy slabbing (needs power) |

**Geometry (carbon steel):** radial **rake 5–12° for steel, 0–5° for cast iron and brass**; **relief 5–8°** behind the cutting edge (primary), with a **land width of 0.5–1.0 mm** (the land is the strip that bears on the work); then a **secondary relief of 12–15°** behind the land to clear the tooth body.

**Steps (D = 50, Z = 10)**
1. Turn the blank to 50 mm, bore for an **arbor** (25 mm hole), and cut a **keyway**. Make the blank 10–25 mm wide (face width).
2. Mark out **10 equal divisions** with the dividing head (40 : 1 head, 60-hole circle: **4 turns** per tooth — §P2.12).
3. Cut the **tooth gullets** (spaces) with a **single-angle cutter** or by **hand-filing** to a template: gullet depth ≈ 7 mm, gullet radius ≈ 2 mm (a **round-bottomed** gullet resists cracking).
4. **Relieve** each tooth: file the relief behind the edge to the **5–8°** angle using a **guide jig** (a rest set at the correct angle against which the file lies). Check each tooth against an **angle gauge**. Make **every tooth the same height** within ≈ 0.02 mm (**run the finished cutter on an arbor and check runout with the lever indicator**, §P2.10).
5. **Harden:** a cutter with a bore, keyway and thin lands is **crack-prone**. Heat **slowly and evenly** to just past non-magnetic. Quench **in oil** (preferred) or **brine only for robust shapes**; dip with the **bore vertical** and move up-and-down. Cutters of D > 60 mm with 1 % C steel are **shell-hardened** (hard outside, tough core), which is actually helpful.
6. **Temper to a dark straw/brown (≈ 250 °C)** — hardness ladder bar 3.
7. **Stone the cutting edges** lightly to remove the burr.

**Cutting:** speeds from R11; **feed per tooth** f_z ≈ **0.03–0.08 mm** for mild steel, 0.05–0.12 for brass and cast iron. **Table feed = f_z × Z × rpm.** Example (D 50, Z 10, mild steel at V = 12 m/min): rpm = 1000 × 12 ÷ (π × 50) = **76 rpm**; f_z = 0.05 → feed = 0.05 × 10 × 76 = **38 mm/min**; a 2 mm × 25 mm cut removes 1.9 cm³/min ≈ **86 W** of cutting power (≈ 170 W at the source) — a medium water-wheel line shaft will do it, a treadle will not.

### P3.5.2 End mills and keyway cutters

A **two- or four-flute end mill** cuts with both its end and sides. Make it like a **straight-flute drill** (§P3.3.3) but with **end teeth** ground **slightly concave** (a 1–2° dish) so only the outer corners touch; two flutes can **plunge**, four cannot. Use **two flutes** for slotting, **four** for finishing. Relief **5–7°** on the periphery and end. Harden and temper as for milling cutters. A **"slot drill"** (two flutes, centre-cutting) is simpler.

### P3.5.3 Slitting saws

A **slitting saw** is a thin disc (**0.8–2 mm**) with **many small teeth** (pitch ≈ 3–5 mm). Make from **saw-steel sheet** (R18.2) or any hard spring steel; **file each tooth** on the dividing head; **set** the teeth alternately (a little each way) or **dish** the disc so the sides clear; run **slowly (V ≈ 15 m/min for steel), oiled**; use a **stiff, short arbor** and **take light cuts**: slitting saws **snap** if the work moves or if chips jam.

### P3.5.4 Fly cutters (the village workhorse)

A **fly cutter** is a **single cutting tool** held in an arm on an arbor. It makes **flat faces** (a large diameter swing gives a smooth, flat finish), **grooves**, **forms**, and — with a **form tool filed to the involute template** — **gears**.

**Making one:** turn an arbor with a **cross hole** in a **head 25 mm diameter**; fit a **1/4 in. (≈ 6 mm) square tool bit** (any carbon-steel bit) and a **set screw**; balance the head with a **counterweight** on the opposite side (an unbalanced fly cutter is a **vibration and safety** hazard).

**Speeds:** use the **swing diameter** for the cutting speed (R11 formula). With a swing D = 60 mm and V = 12 m/min for mild steel: rpm = 1000 × 12 ÷ (π × 60) = **64 rpm**; for brass at 30 m/min ≈ **160 rpm**.

**Cutting a gear with a fly cutter** (single-tooth form tool, §P2.11):
1. Make a **form tool** to the involute template (module m, **number of teeth z** you intend to cut: the profile depends on z; a **range of z** can share a tool if the error is acceptable — R12.1).
2. Set the blank on the dividing head (§P2.12), mounted square under the cutter's axis; set the **cutter's centre on the blank's axis** (to ≈ 0.05 mm).
3. **Cut the space in passes**: **0.3–0.5 mm** depth per pass until the full depth **2.25 m**.
4. **Index** and repeat. For **z = 40, m = 2**, the depth is 4.5 mm: ≈ 10–12 passes per space; **a gear takes an afternoon to a day** (≈ 3–8 h) **[CHECK]**.
5. Check the **tooth thickness** with the chordal gauge (R12.1), and run in mesh with marking compound.

### P3.5.5 Form (involute) cutters — the proper way

Real gear cutters are **relieved**: their profile stays the same as the tooth is **re-ground**. The relieving is done by a **cam-driven tool post** on the lathe (the tool is pulled in and out as the blank turns). **Not a village-year-one project**; use fly cutters until a relieving attachment is built. A **practical halfway** is to cut the form cutter **round-edged with a back-taper** and accept that after each sharpening the profile changes slightly: keep **two** cutters of each module, **one in use, one in reserve**, and **re-profile** from the template each time.

### P3.5.6 Compound-gear method for imperial threads with ordinary gear counts

Pass 2's imperial table (§P2.13) uses single gear pairs with tooth counts (86, 91, 95, 98, 100) that few village gear sets will contain. With **two pairs in series** — spindle gear *a* drives gear *b*; gear *c* (fixed on the same stud as *b*) drives leadscrew gear *d* — the ratio is (a/b) × (c/d), and the thread pitch is **3 mm × (a/b) × (c/d)** on a 3 mm leadscrew. Using **only gears of 20, 25, 30, 35, 40, 45, 50, 55 and 60 teeth** (nine gears, each cut once), an exhaustive search (checked by script in this pass) gives:

| TPI | Wanted pitch (mm) | a/b × c/d | Resulting pitch (mm) | Error |
|---|---|---|---|---|
| 8 | 3.1750 | 35/30 × 50/55 | 3.1818 | +0.22 % |
| 9 | 2.8222 | 30/35 × 55/50 | 2.8286 | +0.23 % |
| 10 | 2.5400 | 35/30 × 40/55 | 2.5455 | +0.22 % |
| 11 | 2.3091 | 35/50 × 55/50 | 2.3100 | +0.04 % |
| 12 | 2.1167 | 35/45 × 50/55 | 2.1212 | +0.22 % |
| 13 | 1.9538 | 20/35 × 40/35 | 1.9592 | +0.27 % |
| 14 | 1.8143 | 35/45 × 35/45 | 1.8148 | +0.03 % |
| 16 | 1.5875 | 40/55 × 40/55 | 1.5868 | −0.05 % |
| 18 | 1.4111 | 25/40 × 30/40 | 1.4062 | **−0.34 %** |
| 20 | 1.2700 | 20/30 × 35/55 | 1.2727 | +0.22 % |
| 24 | 1.0583 | 25/45 × 35/55 | 1.0606 | +0.22 % |
| 28 | 0.9071 | 20/30 × 25/55 | 0.9091 | +0.22 % |
| 32 | 0.7937 | 20/55 × 40/55 | 0.7934 | −0.05 % |

(Check one by hand: 20 TPI → 3 × (20/30) × (35/55) = 3 × 0.6667 × 0.6364 = **1.2727 mm**; the wanted 25.4/20 = 1.2700; error +0.21 %.)

**How much error is acceptable?** A pitch error of 0.22 % is **0.055 mm over 25 mm** of thread. That is smaller than the clearance of a normal running fit (R10.4), so a **short** (≤ 25–30 mm) bolt and nut cut with these gears **mate** — but a **long** thread (a leadscrew, a vise screw 300 mm long) accumulates **0.66 mm** over 300 mm and will not match a standard nut. **Rule: accept ≤ 0.3 % for threads shorter than 30 mm; do not cut long or precision imperial threads on a metric leadscrew without a 127-tooth translating gear** (127 = 5 × 25.4, which makes the ratio exact: §P2.13), and **use the 18 TPI entry (−0.34 %) only for non-critical work.** For critical imperial work **make a separate imperial leadscrew** (Part 7.4) rather than compromising.

**To set a gear train:** write the four tooth numbers on a card tied to the machine; **check the train rolls freely** (no binding; backlash 0.1–0.2 mm); **cut a trial thread on scrap and measure ten pitches** (R9) before cutting the real part.

---

## §P3.6 — Sharpening: jigs, angles and care of cutters

**Principles**
1. **Re-sharpen early.** A cutter that is only slightly dull restores with a few strokes; a **chipped** one needs grinding away 0.5 mm of steel.
2. **Do not overheat.** Blue or straw colour at the cutting edge means the temper is drawn: the edge is soft and will blunt at once. Grind **wet** (stone in a trough) or in **short passes**, dipping the work in water every few seconds (never plunge a **hot, hardened** tool in cold water if it is hard — thermal shock cracks it; let it cool in air or in **warm** water).
3. **Hold the angle.** Use a **rest** (a flat plate or finger rest) at the correct height and angle: the angle set **once** by a **template** or a **wooden wedge** at the right slope.
4. **Check, don't guess.** After sharpening, **inspect with a lens or the magnifying glass of a lamp** for burrs and nicks.

**Stones and abrasives for sharpening** (finest last):
- **Sandstone grindstone:** coarse, fast, for shaping; safe speeds (§P3.1, R14).
- **Fine-grained sandstone / "whetstone" / novaculite:** the stone for the final edge; **oil** it (lamp oil or a very thin oil) to keep it from clogging.
- **Slip stone** (shaped fine stone): for the **insides of gullets and flutes**.
- **Leather strop with fine abrasive** (jeweller's rouge on **leather** pasted on wood) removes the last wire edge.

**Drill sharpening jig (spade drill):** a **V-block with a swivel** set to **59°** (half the 118° included angle); the drill lies in the V with its axis at 59° to the stone face; **rotate the drill 180° between lips** so that the two lips are **equal**. A **sheet-metal point gauge** (with a notch at 118°) checks the point.

**Milling-cutter sharpening jig:** a **tooth rest** (a spring finger) at the **centre height** of the cutter against a tooth; the cutter is held on an **arbor** between centres; you **pass the stone** (or a **grinding wheel in a hand-guided tool post**) **along the relief face** until a thin burr forms at the cutting edge; **index** one tooth and repeat. Keep **all teeth the same**: finish by passing the stone **once lightly** over every tooth at the same setting.

**Lathe-tool angles:** see R11. A **cheap grinding jig** for lathe tools is a **small wooden block with a 7° slot** for relief and another for rake.

**Cutter register:** keep a **book** with each cutter's **number, type, diameter, number of teeth, steel, hardness bar, date of making, resharpenings, and remarks** ("chipped at tooth 4, re-ground 2026-02-10"). When a cutter's **overall diameter** has worn 2 mm, make a **new** one; use the old as a **blank for a smaller cutter**.

**Common cutter faults**

| Fault | Cause | Fix |
|---|---|---|
| Chips at the edge | Too hard (temper low), too heavy a cut, too much feed per tooth | Temper higher (a colour step), reduce f_z |
| Dulls in minutes | Too soft; too hot a cut; wrong speed | Re-harden, slow down, add lubricant |
| Rubs and squeals | No relief; relief lost after sharpening | Re-grind the relief |
| One tooth does all the work | Unequal tooth height | Re-grind **all** teeth to the same height, check runout |
| Cutter cracks on hardening | Sharp internal corners; uneven heat; hard quench | Round the gullets; heat slowly; use **oil** |
| Wavy surface | Chatter: loose arbor, long overhang, too fast | Shorten the arbor, support the end, slow down |

---
## §P3.7 — Graded abrasives by settling (levigation) and how to lap

*(Prepares the ground for §P3.8, the micrometer screw, and for gauge blocks, §P2.10. Everything that is lapped is lapped with an abrasive of known coarseness, and without a sieve fine enough you must **grade it by letting it settle in water**.)*

### P3.7.1 Why settling works (Stokes' law)

A small hard grain sinks slowly through still water at a speed that depends on its **size squared**:

**v = (ρ_grain − ρ_water) · g · d² ÷ (18 · μ)**

with g = 9.81 m/s², water viscosity μ ≈ 1.0 × 10⁻³ Pa·s (20 °C; **water at 5 °C is 1.5× more viscous, so sinking times grow 1.5×**), d in metres. Ten times smaller grains sink **a hundred times slower**. So if you stir a jar of crushed abrasive and let it stand a measured time, **grains bigger than a certain size are already on the bottom**, and the cloudy water above holds only the finer ones.

**Time for the grains of a given size to sink 10 cm in still water at 20 °C** (calculated; scale linearly with the depth of your jar):

| Grain size (µm) | Hematite (ρ ≈ 5,200) | Emery / corundum (ρ ≈ 3,950) | Quartz sand (ρ ≈ 2,650) |
|---|---|---|---|
| 100 | 4 s | 6 s | 11 s |
| 60 | 12 s | 17 s | 31 s |
| 40 | 27 s | 39 s | 69 s |
| 20 | 1.8 min | 2.6 min | 4.6 min |
| **10** | **7.3 min** | **10.4 min** | **18.5 min** |
| **5** | **29 min** | **41 min** | **1.2 h** |
| **2** | **3.0 h** | **4.3 h** | **7.7 h** |
| **1** | **12 h** | **17 h** | **31 h** |

**Caveats [CHECK]:** Stokes' law assumes smooth spheres in dilute suspension. Real grains are **angular and flat**, so they sink **more slowly** than the table says — the grains you collect are **somewhat finer** than the nominal size. That is the safe direction for lapping. Thick, muddy suspensions sink slower still (hindered settling): **use a thin slurry, about 1 part abrasive to 20 parts water**.

### P3.7.2 Sources of abrasive

| Source | Hardness (relative) | Notes |
|---|---|---|
| **Emery / corundum** (sand-like, dark grey–black; from salvaged grinding wheels, sharpening stones, old sandpaper) | Hard (cuts hardened steel) | Crush a **spent abrasive wheel or sharpening stone** in an iron mortar; the best village abrasive for hardened steel |
| **Crushed hematite / "jeweller's rouge"** (red iron oxide; roasted iron-rich earth or very rusty iron scale, calcined and ground) | Soft; fine polish | Good for finishing and polishing; also marks high spots as a "blue" |
| **Quartz sand / crushed flint / crushed glass** | Moderate | Fine for **brass, bronze and cast iron laps**; **wet-grind only**: dry quartz dust causes silicosis (Part 0) |
| **Silicon carbide** (salvaged grinding wheels, sandpaper) | Very hard | Excellent; **handle wet** |
| **Charcoal, bone ash, wood ash** | Very soft | Final polish only |

### P3.7.3 The decanting method

1. **Crush** the abrasive in an **iron mortar** with a **hardened pestle**; sieve through a **cloth** or **wire screen** (the finest you have) to remove coarse lumps.
2. **Wash** in water to remove dust and organic matter; let it settle, pour off the cloudy water, and repeat once. **Dry nothing** — keep it **wet** to avoid dust.
3. Put the washed abrasive in a **tall glass jar** (or a tall clay jar) with about **20 parts water** to 1 part abrasive. A 15 cm depth is practical.
4. **Stir thoroughly** and **start the clock**. After the time in the table for the **coarsest** grain you want to *exclude* (say **10 µm**), **decant** (siphon or pour gently) the **cloudy upper half** into a second jar. The sediment left behind is the **coarse fraction** — keep it **for a rougher lap**.
5. **Repeat** with the cloudy liquid, stirring and waiting for **5 µm** (29 min for hematite): the **sediment** now holds the **5–10 µm** grains; the **cloudy upper liquid** holds the **finer than 5 µm**, which you can settle out over **a few hours**.
6. **Label each jar** with the grade (grain range, date, source) and keep the lids on. A **3-jar set (≈ 20 µm, ≈ 5–10 µm, ≈ 1–5 µm)** is enough for gauge-block and micrometer lapping.

**Contamination rule:** **one coarse grain in a fine lap scratches every part**. Use a **separate lap, separate rag, separate oil dish and separate brush for each grade**, and **wash the work and your hands between grades**.

### P3.7.4 Laps and lapping practice

| Item | Rule |
|---|---|
| **Lap material** | **Soft grey cast iron** for hardened steel (the abrasive embeds in the lap and cuts the work); **copper or lead–tin alloy** for fine finishing; **hardwood** for polishing with rouge |
| **Flat lap** | A cast-iron plate, **scraped** or **self-lapped** by the three-plate cycle (R7) against two others, flat to a few µm; the **lap must be flatter than you need the work to be** |
| **Charging** | Roll the abrasive into the lap's surface with a **hardened steel roller** or a flat piece of glass, with a little oil: the grains embed and cut; excess abrasive just rolls and **rounds edges** |
| **Lubricant** | **Thin oil** (lamp oil, a little lard oil) or **kerosene-like solvent** if any; **water-based** for quartz and charcoal |
| **Pressure** | **Light**, just the weight of the part and a fingertip — **heavy pressure crushes the grains and scratches** |
| **Stroke** | **Long, figure-of-eight or randomly crossing strokes**, changing direction every few passes; never in a single line (grooves) and **never let the part rock** (rounded edges) |
| **Removal rate** | A 10 µm abrasive removes the order of **1–3 µm per minute** from hardened steel on a fresh iron lap, falling quickly as the lap loads **[CHECK]** — plan lapping jobs in **a few µm per sitting** |
| **Allowance** | Leave **0.01–0.03 mm** per surface for lapping; **more wastes hours** |
| **Cleaning** | Wipe the work and lap with a **clean cloth and oil**, then **wash with soap and water** and dry, **before the next grade** and **before measuring** |
| **Temperature** | **Wait for the part to cool**: warm steel (from your hands or the friction) reads **bigger**. Measure 20–30 minutes after you stop |

**Checks:** a lapped surface is **uniformly dull-grey**, free of scratches visible with the lens, and **wrings** to another lapped surface or a gauge block (a thin oil film, a feeling of suction, and a need for a twisting force to separate them). **If it does not wring, it is not flat.**

---

## §P3.8 — The micrometer screw: making, lapping and checking to about 0.005 mm

*(Expands §P2.9.3 and answers the open item "thread-grinding/lapping method for micrometer screws with accuracy better than 0.005 mm over 25 mm". **Honest scope:** an unground hand-made screw can reach **±0.005 mm over 25 mm** with great care and a good lathe. **±0.002 mm** is possible only with a long lapping nut and many hours **[CHECK]**.)*

### P3.8.1 Specification for a 0–25 mm micrometer

| Item | Value |
|---|---|
| Thread | **M6 × 0.5**, 60°, flat crest and root |
| Screw material | **0.5–0.7 % C steel**, normalised; hardened only the **anvil and spindle faces**; the screw itself is **left tough (tempered to dark blue ≈ 300 °C)** so it can be lapped and does not break |
| Pitch diameter | **E = D − 0.6495 P = 6.000 − 0.325 = 5.675 mm** |
| Thread depth | **0.613 P = 0.307 mm** (external) |
| Minor diameter | 5.386 mm |
| Length of threaded portion | ≥ **30 mm** (25 mm of travel + engagement) |
| Nut | **Split** (two halves, or one slit) in **bronze 88/12**; **length ≥ 12 mm (24 turns)** minimum, **longer is better** for averaging |
| Spindle diameter (plain part) | 6.35 mm or 6.00 mm, lapped to run in a bushing within **0.005 mm** |
| Thimble | **50 divisions**; **circumference 47–60 mm** so that marks are **0.94–1.2 mm** apart |
| Measuring force | **5–10 N** (set by a **friction ratchet**, §P2.15.3) |

### P3.8.2 Cutting the screw on the lathe

1. Turn a **blank** of 6.00 mm diameter (**major diameter 5.995 mm**), plus the plain bearing portion.
2. Set the **change gears** for 0.5 mm pitch (R10.2: with a 3 mm leadscrew use **20 : 120** or **25 : 150**; if your set lacks 120 and 150, use a **compound pair** with ratio 1/6, e.g., **(20/60) × (20/40) = 1/6**: **3 × 1/6 = 0.500 mm**).
3. Grind a **threading tool** with an **exact 60° point**, a **flat tip of ≈ 0.06 mm** (P/8), **zero rake**, honed. Check on the 60° centre gauge **with a lens**.
4. Run at **the lowest speed (≈ 13 rpm, back-gear)**, oil, and take **0.03 mm cuts**, finishing with **0.01 mm cuts** and **spring passes** (no further infeed) until no shavings come off. Cut to **0.307 mm total depth**.
5. **Never cut it in one setting and walk away**: pitch accuracy depends on the **leadscrew** (§R9). A pitch error of **0.02 mm over a 50 mm lead** (a 0.04 % screw) on your lathe becomes **0.01 mm over the 25 mm** of micrometer travel. **Measure the micrometer screw's pitch separately** (below), **not the lathe's.**

### P3.8.3 Measuring a fine thread: the three-wire method

**Pitch diameter** can be measured **to ≈ 0.003 mm** by laying **three equal wires** in the thread grooves (two on one side, one on the other) and measuring **over the wires**.

**Best wire size for a 60° thread: W = 0.57735 P.** For P = 0.5 mm, **W = 0.2887 mm**. **Measurement over the wires: M = E + 3W − 0.866 P** (with the best wire).

**Worked example (P = 0.5, E = 5.675):** 3W = 0.8660; 0.866 P = 0.4330; **M = 5.6752 + 0.8660 − 0.4330 = 6.1082 mm.** If the screw measures 6.114 over the wires, the pitch diameter is **0.0058 mm too large** → take a **light 0.005 mm** finishing cut.

**Wires:** salvaged **piano wire** of ≈ 0.29 mm (uniform to ≈ 0.002 mm **[CHECK]** — measure with the micrometer you are making, in several places, and **use the average**), or **hardened round drill-rod pieces**, or **needle shanks**. Keep **the wires as a labelled set** with their measured diameters.

### P3.8.4 Lapping the screw and nut together

1. Make a **lapping nut** of **soft grey cast iron or copper**: **5 × D long (≥ 30 mm)**, **tapped with the finished screw's thread** (using a **tap made from the screw itself**: cut flutes in an **extra screw** of the same pitch, harden and temper it), **split** along one side and held with a clamp collar so it can be **tightened** (to remove the clearance as it wears).
2. Mount the screw in the lathe at **20–40 rpm**; coat the screw with **oil and the 10 µm abrasive** (§P3.7.3).
3. Hold the **lapping nut** in the hand (**not** with the half-nut or carriage) and **traverse it back and forth** along the screw's full length; **tighten the collar a quarter turn** whenever the nut feels loose.
4. Clean thoroughly (**oil, soap, water, dry**); **re-measure over the wires**. **Do not remove more than 0.005 mm in one sitting.** Repeat with **5 µm** and then **≈ 2 µm** abrasive. **Do not lap past the size**: a screw too small will not engage the nut well.
5. Because the **long nut averages errors over many threads**, the screw becomes **more uniform in pitch** than the lathe that cut it. **This is the point of the process:** the nut sees the average of 40+ threads and **laps the high points on the screw's threads that are out of pitch**, a long-standing way to make an accurate screw from a less accurate lathe (R9, Part 7.4).
6. **Final nut:** the **bronze half-nut** of the micrometer is **tapped from the finished screw** (tap, lap with 2 µm abrasive and oil) so that nut and screw **mate along their entire engagement**.

### P3.8.5 Faces, frame, barrel and thimble

- **Anvil and spindle faces:** turned flat and **square**, **hardened (bar 1–2)**, tempered pale straw, then **lapped on a flat cast-iron lap** (§P3.7.4) with 10 µm, 5 µm and 2 µm abrasive to **flat within ≈ 0.002 mm**; edges chamfered 0.2 mm so they do not dig into the gauge or your fingers.
- **Flatness check (no optical flat):** wring each face against a **lapped gauge block** or a **lapped master**; a face that wrings **across its whole area** with a uniform feel is flat to a couple of µm. **Rock the face on the block**: any rocking shows a high centre or edge.
- **Parallelism check with a steel ball.** A **steel ball from a salvaged ball bearing** (round to < 0.001 mm) is the best parallelism gauge: **close the micrometer lightly on the ball at four positions around the faces** (top, bottom, left, right) and read the thimble each time. **The four readings should agree within 0.003 mm.** Differences show the faces are **not parallel** (a tilt of 0.003 mm over a 6 mm face = 0.03°); re-lap.
- **Frame:** a **forged or cast U-frame** with ample cross-section (≥ 8 × 12 mm at the thinnest), **stress-relieved** (normalised, then aged), with the **anvil** and the **barrel bush** bored **coaxial** in one setup (§P3.10 line-boring). Frame bend under a 10 N measuring force should be **< 0.002 mm [CHECK]**: test by clamping a rod across the frame and pulling with a spring balance.
- **Barrel (sleeve):** a tube carrying the **reference line** and **mm scale**; the bore carries the **nut**; the outside is scribed (lines every 1 mm above the reference line, half-mm below). **Rule the scale on the lathe or dividing head**, not by eye, from the **master rule** (§P2.17 item 1) with a **sharp diamond-ground steel point**.
- **Thimble:** a sleeve that slides over the barrel and is fixed on the screw by a **taper and a nut**. **50 divisions** are scribed on its tapered edge using the dividing head (50-division: **40 : 1 head, 4/5 turn = 48 holes of the 60-hole circle** — §P2.12.1) and a **sharp scriber** in the fixed tool post. **Label every 5th mark and every 10th with a longer line**; zero is on the **long** reference line.
- **Ratchet:** §P2.15.3, with a **light spring** that slips at **5–10 N**.
- **Lock:** a split collar clamp on the spindle.

### P3.8.6 Calibration and acceptance

1. **Zero:** clean the faces, close with the ratchet, read the thimble; **write the zero error** (+0.003 mm, say) on the card and **correct every reading** by it, or **adjust the barrel** until it reads 0.000.
2. **Five-point check against gauge blocks (§P2.10):** **5.00, 10.00, 15.00, 20.00 and 25.00 mm** (also 2.50, 7.50 etc. if you have them). Close the micrometer **only on the ratchet**; read the thimble; compute **error = reading − block**.
3. **Acceptance:** all errors within **±0.005 mm**. If they step **steadily** (+0.001, +0.003, +0.005 …) the **pitch is slightly wrong** — apply the **correction card** or make a **fresh thimble scale** with an **adjusted division spacing (1 : 1.0005)**. If errors **swing positive and negative along the turn** ("drunken" thread), the **screw is eccentric or bent** — re-turn and re-lap.
4. **Record** the results on a **calibration card** attached to the box, with date and tester; **recalibrate yearly** and **after any drop**.
5. **How to use:** hold by the **insulated frame handle**, **twist the thimble on the ratchet until it clicks twice**, read **before** removing from the work (or lock it). **Never use the micrometer to measure a part still turning** or hot.

---

## §P3.9 — Scraping the ways and fitting the saddle (procedure)

*(Part 6.2, steps 3–7, and R7–R8 name scraping but never walk through it. The bed is the **master** — it sets the accuracy of the lathe for life — so this is where the hours go.)*

### P3.9.1 What you need

| Item | Specification |
|---|---|
| **Scraper (flat)** | Old **file ground flat**, tang in a long wooden handle (30–40 cm), end **ground to a 5–10 mm wide edge** with a **slight convex curve** (radius ≈ 100 mm) and a **cutting angle ≈ 80–90° at the edge**, honed to razor sharpness on the whetstone; **a 2 mm-wide corner is used**, **not the whole width** |
| **Scraper (hook)** | Same file with the end **bent into a hook**, for **in-corner** and **V-way** work |
| **Marking compound** | Fine lampblack or **red ochre** mixed with oil to a **thin paste**, applied **very thinly** with a pad (**thick compound hides the spots** and lets you scrape the wrong places) |
| **Straightedge** | The **scraped master** (R7.4), longer than the bed's ways if you can (otherwise the ways are done in two halves, overlapped) |
| **Bridge/reference plate** | A **flat, scraped plate** that rests on both ways to compare them (a 200 × 60 × 20 mm bar, scraped to rest evenly on a flat way and a V way) |
| **Spirit level or water level** (Part R8) | To measure **twist**, not absolute level |
| **Winding sticks** | Two straight, **identical** sticks (≥ 300 mm) used to **see** twist by sighting along their top edges |
| **Support** | **Three** points (two at one end, one at the other) on a **very rigid** floor or bench; **a bed set on four feet will twist the moment it is supported unevenly** |

### P3.9.2 Steps

1. **Three-point support.** Set the bed on **three hardwood or iron blocks**, **no wobble**. Do not tighten any hold-downs.
2. **Measure twist** — lay a **level across the ways at both ends** and read the difference (R8 test 1), or **sight the winding sticks** (two sticks laid across the ways at each end must **look parallel**). **Do not move on until the twist is under 0.1 mm per 300 mm** (rough machining plus **shimming the three supports** can bring a poor casting this close).
3. **Rough scrape** — coat the **straightedge** lightly, rub it along the **flat way** (full length, two or three passes), lift it off **straight**, and **scrape the heaviest 10 % of marked spots** (the **shiny, dark high spots**) with **short pushing strokes**, **about 10–20 mm long**, **crossing the previous strokes at 45–90°**. **Take thin cuts**; one stroke should remove **a few µm**, not a visible chip.
4. **Repeat** after every round, **wipe clean** first, and **scrape fewer spots, smaller each round** (**spot count rising**, **spot size shrinking**). The flat way is done first; **check it along its length with the straightedge laid in several positions**.
5. **V (inverted-V) way** — scrape it **to a V-block master** (a V-shaped straightedge) or to a **short scraped V-bar** moved along the way; **at each step compare the V way and the flat way with the bridge plate**: a bridge that **rocks** means the ways are **not parallel** or **not coplanar**; scrape the **higher** way until the bridge rests evenly on both.
6. **Finish pattern:** **12–16 evenly distributed spots per 25 mm square** (**8–12 for the gib faces**) is the target for lathe ways; the contact area is typically **40–60 %** at that spot density **[CHECK]**. Faces are **left with spots**, **not polished**: each tiny pit **holds oil**.
7. **Twist and straightness recheck** with the level and a **taut wire or straightedge with feelers** (R8 tests 1–2) **after the bed is bolted to its stand** — a tight bolt can twist a casting by 0.1 mm. **Shim, don't force.**
8. **Fit the saddle to the bed** — the **bed is the master**, so **bluing goes on the bed** and the **saddle is scraped**: coat the ways thinly, **lower the saddle** (inverted) onto them, **slide it back and forth ≈ 50–100 mm**, lift **straight**, and **scrape the high spots on the saddle's bearing faces**. Repeat until the saddle bears evenly (12 spots per 25 mm square), moves **smoothly** along the whole bed **without shake or tight spots**, and has **0.00–0.02 mm** of shake before the gib is adjusted.
9. **Gibs:** scrape the **gib strips** to bear on **their side faces**, tapered **1 : 50–1 : 100** and adjustable by a screw at each end; the gib must **take up wear** without binding.
10. **Oil channels:** cut **shallow oil grooves** (1 mm wide, 0.5 mm deep) in the saddle's bearing faces — **not** in the bed — in a **herringbone** pattern. Add **felt wipers** at each end of the saddle (to clean chips and swarf from the ways).

### P3.9.3 Mistakes and fixes

| Mistake | Result | Fix |
|---|---|---|
| **Thick bluing** | Spots show as one big smear; you scrape the wrong places | Wipe nearly dry before pressing |
| **Scraping the saddle first** | Saddle "fits" a bed that is itself wrong | **Always** make the bed master, **then** fit the saddle |
| **Cuts too deep** | Pits and chatter marks | Light strokes, sharp scraper, **honed** edge |
| **Moving the bed between checks** | The twist reading changes | Mark the supports; **recheck** after any move |
| **Hot hands** | Temperature drift, 0.01–0.02 mm | Work in an even-temperature shop; **don't hold the bed** between readings |
| **Support wobble** | Twist | Three-point support; wedge or shim |
| **Over-scraping one zone** (a local "hollow") | The saddle rocks or goes slack there; turned work tapers | Lay the straightedge along the **whole** length every round and keep the bed flat within 0.03 mm (R8 test 2). Beds wear **hollow nearest the headstock** (most work is done there), so that is where the first re-scraping will be needed after years of use |

---

## §P3.10 — Line-boring the headstock and fitting the spindle bearings

*(Part 6.2 step 4 in detail. **Coaxial bearings are the single most important property of a lathe.**)*

### P3.10.1 Dimensions for the Mk 2 headstock

| Item | Value |
|---|---|
| Spindle journal diameter (front and rear) | **30.00 mm** |
| Bronze bush wall thickness | **6 mm** → bush OD **42 mm** |
| Housing bore (cast with a 36 mm core, bored to) | **42.00 mm** with **press-fit interference of 0.04–0.05 mm** (bush turned to 42.04–42.05 mm) |
| Bush length | **Front 45 mm (1.5 d); rear 40 mm** |
| Journal-to-bush clearance | **0.03 mm** (0.001 d; §8.2); lubricate by an **oil cup with a wick** to a **groove** (one axial and one circumferential, each 1 mm wide) |
| Distance between bearing centres | ≈ **160–200 mm** |
| Spindle nose | **M27 × 2** thread, 30 mm long, with a **shoulder face** square to the axis (**face runout ≤ 0.01 mm**) |
| Thrust | **Collar and adjusting nut** at the rear bearing, **bronze thrust washer**, **clearance 0.02 mm** |
| Tail end hole | **Drilled 30–50 mm deep, 12 mm**, reamed to a **Morse-type taper** for a live centre; no through-bore on Mk 2 |

### P3.10.2 Line-boring (a boring bar through both housings)

1. **Clamp the headstock casting** on a **mounting plate** on the Mk 1 lathe's saddle (or on the scraped bed of the new lathe if it can be moved under a fixed bar); **shim** so the two bearing bores are **level**.
2. Set a **boring bar** — a **stiff steel bar of 25–30 mm diameter** (stiffness goes with **diameter cubed**; use the largest that fits) — **between the lathe centres** or in the headstock spindle with a **steady rest or outboard bearing at the other end**; carry a **single cutter** in a cross-hole, locked with a set screw.
3. **Bore in a single setup** from one end to the other, **rough then finish**: rough at **2 mm depth** → finish at **0.1 mm**, **two light spring passes**, **oil**, **slow (≈ 60–80 rpm)**. **Both bores are cut by the same bar on the same axis**, so they are **coaxial by construction**.
4. **Check** with a **"test mandrel"** (a straight, ground bar 42 mm diameter) pushed through **both** bores — it should **slide freely** and not rock; confirm with the **lever indicator** (§P2.10.3) on the bar at each end (runout ≤ 0.01 mm).
5. **Press the bronze bushes** (cast and rough-bored 0.2 mm under, §8.2) into the housings; **line-ream** them **together** with a **long reamer**, or **bore them again with the same bar**. **Scrape-fit** each bush to the spindle journal with bluing (§P3.9) until **70–80 % of the length** carries evenly, **no ridges, 0.03 mm clearance**.
6. **Lock the bushes** with a **small set screw or pin** that sits in a drilled **recess** so they cannot rotate.

### P3.10.3 Fitting the spindle

1. Turn the spindle **between centres** in this order: **journals at 30.02 mm** (grinding allowance), nose thread, shoulder; **leave 0.02 mm** for **lapping** to the bush.
2. **Harden the journals only** (case-harden **R17**, or **heat the journals and quench** if the steel is 0.5 % C; the shaft must stay straight; **straighten at 250 °C** if it warps). **Do not harden the whole spindle.**
3. **Lap** the journals with the **bushes as laps**, using **10 µm hematite and oil** (§P3.7), until the clearance is **0.03 mm**, then **wash out all abrasive**.
4. **Assembly test:** the spindle should turn **by hand easily**, with **no shake** (rock the nose by hand: **< 0.02 mm**); after **an hour of running at 160 rpm with oil**, the bearings should be **warm, not hot** (you can hold a hand on them).
5. **Run-out tests** and acceptance: R8 tests 3–4.

**Mistakes:** boring the two bores at **different setups** (**misaligned, binds**); too stiff a **press fit** (distorts the bush bore: ream **after** pressing); no **oil recess**; **bushes that rotate** (they wear the housing away); **hard spindle in a soft bush with sand in the oil** (rapid wear): **clean oil**, **felt seals**, **cover** the spindle when idle.

---
## §P3.11 — Heat treatment of larger parts

*(Closes the pass-2 item "heat treatment of larger parts". R17, R20 and §P2.7 cover **small tools and case-hardened parts**. Here: what changes when the part is the size of a gear blank, a shaft, a bed casting or a weldment.)*

### P3.11.1 The mass effect: why big pieces don't harden through

A plain carbon steel has **low hardenability**: the surface cools fast enough in a quench to turn hard, but a thick piece cools slowly inside and does not. Rough guide for a **0.8–1.0 % C** steel quenched in agitated water **[CHECK]**:

| Section (diameter or thickness) | What a water quench gives | Oil quench |
|---|---|---|
| Up to ≈ 10 mm | Hard to the centre | Hard to the centre if ≤ ≈ 6 mm |
| 10–25 mm | Hard shell 3–6 mm deep; **tougher, softer core** | Shell 2–3 mm |
| 25–60 mm | Shell hardened only, **core unhardened (pearlitic)** | Little hardening |
| > 60 mm | Surface skin only | Almost none |

**Consequences.** (a) Big **cutters**, **dies** and **punches** come out **hard outside, tough inside** — usually a *benefit*. (b) **Large shafts and gears** should be **0.4–0.6 % C steel**, **normalised** (not hardened through), or **case-hardened** low-carbon steel (R17, §P2.7). (c) Don't expect a 50 mm bar of tool steel to be hard in the middle; if it must be, **make the part from thinner, laminated or forge-welded sections**. (d) A **thin-section part** (a saw blade, a spring) **quenches in oil**; a **thick part** that cracks in water **may be quenched in oil** (it will harden **less** but survive).

### P3.11.2 The four basic treatments, with the temperature for the carbon you have

Use the colour card (R20) and the **non-magnetic test** (a magnet stops sticking at ≈ 770 °C), and keep a **test piece** from each batch to confirm.

| Carbon in the steel | Normalise or full-anneal temperature (≈ °C) | Colour (dim light) |
|---|---|---|
| 0.10–0.25 % C (mild) | 900–930 | Orange |
| 0.30–0.50 % C | 850–880 | Bright cherry–orange |
| 0.60–0.80 % C | 820–850 | Bright cherry |
| 0.90–1.20 % C (tool steel) | 780–820 (**do not** go higher) | Cherry |

(The rule behind it: go **30–50 °C above the temperature where the steel is fully "transformed"**, no more; **overheating makes coarse grain** and **burns the carbon out of the skin** (**decarburisation**). **[CHECK]** — your steel's real transformation points differ; the **hardening test bar** tells you the right heat for **your** batch.)

| Process | Purpose | Procedure | Cooling |
|---|---|---|---|
| **Normalising** | Refine grain, even out forgings, remove forging stress, make steel **tougher in cold service** | Heat **uniformly** to the temperature above, **hold 1 hour per 25 mm** of the thickest section (min. 10–15 min for small parts) | **Still air**, out of draughts, on dry sand or a brick (not on a cold iron plate or in snow) |
| **Full annealing** | Softest condition for machining or filing | As for normalising | **Furnace-cool** (bury in a box of **dry ashes or lime** and leave overnight) |
| **Spheroidise annealing** (tool steel, > 0.8 % C) | The best machinable condition for **taps, cutters and files** blanks | Heat to **≈ 760–780 °C** (just above where it loses magnetism), hold, then **cool very slowly** (**≤ 20 °C per hour** to ≈ 600 °C) in a **sealed box packed with charcoal and ash** to prevent decarburisation; or **cycle** between ≈ 740 and ≈ 780 °C several times over a day | Slowly in the box |
| **Stress relief** (after heavy machining, welding, straightening, forge-welding thick bar) | Prevent warping and cracking | **Heat to ≈ 550–650 °C** (a **barely visible dull red in a dark shop**), hold **1 h per 25 mm** (min. 1 h), **no quench** | Cool slowly in the still furnace or in ashes |
| **Stress relief of grey-cast-iron** (beds, frames, large patterns) | Replace long natural ageing | **Heating rate ≤ 100 °C/h; hold ≈ 500–560 °C; 1 h per 25 mm of the thickest wall; cool ≤ 50 °C/h to ≈ 250 °C**; never above ≈ 600 °C (softens the iron) **[CHECK]** | In the furnace |

**A furnace for large pieces:** a **brick muffle or box oven** (inside ≈ 1.0 × 0.5 × 0.5 m for a bed section), charcoal- or wood-fired **in a firebox beneath** or beside, with a **flue** and a **draught control**, so the **flame does not touch the casting** and the **hot gas passes under and around it**. Use **fireclay or heat-resistant brick** lining; **dry slowly** (Part 2.3) before first use. **Heat the casting with the oven** — never plunge a cold casting into a hot furnace. Use **melting-point markers** (§P2.18.1) to check the top temperature (lead 327 °C is below the stress-relief range; **aluminium 660 °C is above it** — a lump of aluminium that has just **slumped** while another has not tells you you are near 650 °C).

### P3.11.3 Quenching large parts

| Rule | Why |
|---|---|
| **Quench the thick end first (shafts end-on, vertical), move the part** | Even cooling; no warp |
| **Blind holes upward** (or plug with clay) | Trapped air/steam pockets leave **soft spots** and **cracks** |
| **Quench tank volume ≥ 10–20 × the part's mass** (e.g., 100–200 L for 10 kg), **agitated** | The bath must not heat up much; steam blankets form in still, hot liquid |
| **Keep oil 40–60 °C** (warm, not hot); **cover (lid) ready** and **dry sand** beside it | Oil is the usual **fire** risk: a flaming quench can ignite the roof. **Never** quench in oil that is **above ≈ 100 °C** or **contaminated with water** |
| **Take the part out of the quench while still warm (≈ 100–150 °C, at the stage where you can just hold your hand near)**, and temper it **immediately** | **Delayed temper cracking:** a part left cold and hard may crack **hours later** |
| **Large parts: stack stress** — **never quench a stress-concentrator** (sharp internal corner, thread run-out) without a fillet | Quench cracks start at corners |
| **Straighten hot** (at the **tempering** temperature) with gentle pressure and a **brace**, not cold | Cold straightening of hardened steel **snaps** it |
| **Test:** the **file test** on a **tell-tale** or non-working surface; keep a **same-batch test bar** | You know it is hard, not just that it looks right |

**Quench-crack causes — quick table**

| Symptom | Likely cause | Fix |
|---|---|---|
| Crack at an internal corner or keyway | Sharp corner (stress raiser) | Fillet ≥ 2–3 mm; **oil** instead of water; **plug keyways** with clay before quenching |
| Crack along a bore | Thick-to-thin section jump | Redesign; **brine → water → oil** (a gentler quench) |
| Whole part cracks into pieces | Overheated (coarse grain) or too fast a quench | Lower heat (cherry only); gentler quench; **normalise first** |
| Crack appears **hours later** | No prompt temper | Temper **at once**, ≤ 15 min after the quench |
| Surface soft, core hard | Decarburised skin | Protect the part in a **charcoal/cast-iron-chip pack** during heating; grind away the skin |

### P3.11.4 Worked example: carburising a module-3 pinion in a pack

**Part:** 17-tooth pinion, **module 3**, face 30 mm, bore 20 mm, made of **mild steel (0.15–0.2 % C)**. R12.2 gives pitch dia 51 mm, whole depth 6.75 mm. Tooth thickness at the pitch circle is π m/2 = **4.71 mm**; at the **root** about **6–6.5 mm**.

1. **Target case depth:** **≈ 15 % of the root thickness ≈ 0.9–1.0 mm** (§P2.7 rule).
2. **Time at heat** (§P2.7 table, planning column): ≈ **6 h** for 1.0–1.1 mm; plus **1.5–2 h** for the pack to soak to 925 °C. **Total at-heat ≈ 7.5–8 h**.
3. **Pack:** a **cast-iron or sheet-steel box** with a lid; a bed of **60 % hardwood charcoal (lump, crushed to 5–10 mm), 30 % ground bone or shell, 10 % wood ash**; the pinion **15 mm from every wall**, **bore plugged with clay** (or the **arbor in** to keep the bore soft) and **keyway plugged**; **cover ≥ 20 mm** of pack; seal the lid with **clay**; leave a **small test hole with a tell-tale wire** (a 6 mm rod of the same steel) you can pull and break to check progress.
4. **Heat** in the muffle oven: bring to **≈ 600 °C over 3–4 hours** (slow), then to **≈ 925 °C** and **hold 7.5–8 hours** (fuel schedule: a **fire tender on watch, logged every hour**). **Pull the tell-tale** at 5 h and 7 h and **break it**: a bright, fine-grained **case** around a dark core of ≈ the depth you want.
5. **Cool slowly in the box** (overnight), **unpack the next day**, **reheat the pinion alone** to **780–800 °C** (just past non-magnetic; the core's temperature, because this refines the **core**; **the case will also harden**), and **quench in warm oil** (the gear teeth are thin: **oil**, not water). **Temper at 150–180 °C** (pale straw) for **1 h**.
6. **Check:** a **good file skates on the teeth** (case) but **bites into the bore** (core). **Break the tell-tale** to confirm depth.
7. **Fuel and labour:** a small box in a charcoal oven burns **≈ 20–40 kg of charcoal** over 14–16 h of firing **[CHECK]**, with two people on shifts. **Batch the work**: fill the box with **many parts** so the fuel cost is spread.

**Notes:** do **not** use cyanide or "prussiate" compounds (R17); **do not carburise parts that will be hard to straighten** (long slender shafts: use **case-hardened and ground** in short lengths); **allow 0.1–0.2 mm** for **distortion** on bores and teeth that will be finish-ground or lapped.

---

## §P3.12 — Boilers and steam: a safety-first design check

*(Replaces R21's "note only" with **numbers**. Scope: **low-pressure, small-volume, riveted or forge-welded wrought-iron or mild-steel boilers for workshop power or heat**. **A boiler is the one machine in the workshop that can kill everyone near it in an instant; the price of ignorance is paid by bystanders.** Use only after the rest of the shop is running well, and build the **first** boiler under the eye of someone who has run one.)*

### P3.12.1 What the hazard is (stored energy)

A boiler holds **hot water above 100 °C under pressure**. If the shell tears open, the pressure falls to atmospheric and a fraction of the water **flashes to steam instantly**, expanding **~1,700 times** in volume. The fraction that flashes is **x = (h_f at boiler temp − h_f at 100 °C) ÷ h_fg**, with h_f ≈ 419 kJ/kg at 100 °C and h_fg ≈ 2,257 kJ/kg:

| Gauge pressure | Boiler T (°C) | Flash fraction | Per 100 kg of water | Steam volume released at 100 °C and 1 atm |
|---|---|---|---|---|
| 100 kPa | 120 | ≈ 3.8 % | 3.8 kg | ≈ **6 m³** |
| 400 kPa | 152 | ≈ 9.8 % | 9.8 kg | ≈ **16 m³** |
| 900 kPa | 180 | ≈ 15 % | 15 kg | ≈ **25 m³** |

(Steam at 100 °C has a specific volume of ≈ 1.67 m³/kg.) **The explosion is the flash plus the sudden release of pent-up pressure: a 100-litre boiler at 400 kPa can throw its shell and fire tens of metres and scald everyone in range with 150 °C water and steam.** This is why **small, low-pressure, small-water-volume** designs are safer: **less water → less flash**.

**Saturated-steam temperatures** (absolute pressure; gauge = absolute − 101 kPa):

| Absolute pressure (kPa) | 100 | 150 | 200 | 300 | 500 | 700 | 1,000 |
|---|---|---|---|---|---|---|---|
| Steam temp (°C) | 100 | 111 | 120 | 134 | 152 | 165 | 180 |

### P3.12.2 Rules before any calculation

1. **No salvaged pressure vessels of unknown history** — propane and gas cylinders, fuel tanks, compressed-air tanks, old water heaters, fire extinguishers. Their wall thickness, corrosion and **residual contents** are unknown; **an old fuel tank can contain explosive vapour**. **Never** use one as a boiler or pressure vessel.
2. **No cast-iron pressure shells** (brittle). Cast-iron fittings only at **≤ 50 kPa** and never in a place a fracture would scald someone.
3. **No galvanised, zinc- or cadmium-plated plate** in a boiler (fume and flaking).
4. **No soft-soldered or brass-brazed seam is load-bearing.** Pressure seams are **riveted and caulked** or **forge-welded** (Vol 4 Ch 2); **R16** brazing is for **small fittings** at **≤ 100 kPa only**.
5. **No flat unstayed ends** (§P3.12.3 shows why). Use **domed (dished) ends** or **stayed flat surfaces**.
6. **First boilers ≤ 100 kPa gauge (1 bar, 15 psi) working pressure**, whatever the calculation says; first engines should be **low-pressure engines** (Vol 5 Ch 4).
7. **Two independent safety devices** (two safety valves, or one valve and a fusible plug), **two independent ways to see the water level**, **one reliable pressure indicator**, **one trained attendant**.
8. **Proof-test with water** at **1.5 × working pressure** before first use and after every repair. **Never use air or steam to test.**
9. **Never leave a fired boiler unattended.**
10. **A written log:** date, water level, pressure, safety-valve test, repairs, who was on duty.

### P3.12.3 Shell and end plates: simple stress arithmetic

**Cylindrical shell (hoop stress):** **σ = p D ÷ (2 t η)**, so the **allowable pressure p = 2 t η S ÷ D**, with D = shell diameter (mm), t = plate thickness (mm), η = joint efficiency, S = allowable stress (MPa). For **hand-riveted lap joints η ≈ 0.5–0.6**; for **a good double-riveted butt joint ≈ 0.7–0.8**; **forge-welded** seams **≈ 0.6–0.7** unless proved otherwise **[CHECK]**.

**Choose S = UTS ÷ 8** for the first boilers (hand-made, plate of unknown quality, riveted by hand). For plate with UTS ≈ 330 MPa (mild steel or good wrought iron), **S ≈ 41 MPa**.

**Maximum allowable working pressure for a shell of D = 600 mm, S = 41 MPa:**

| Plate t (mm) | η = 0.5 | η = 0.6 |
|---|---|---|
| 3 | 205 kPa | 246 kPa |
| 5 | 342 kPa | 410 kPa |
| 6 | 410 kPa | 492 kPa |

**Even the thinnest of these allows several times our 100 kPa limit**; the larger factor is **intentional** — it covers **corrosion, flaws, bad rivets, scale-induced overheating and uncertain plate**.

**Hemispherical or dished end:** the stress is about **half the hoop stress** of a cylinder of the same diameter: **σ ≈ p D ÷ (4 t)** for a hemisphere. A **flatter (shallow) dish** is worse (rising towards the cylinder's) — keep the dish height ≥ **¼ D**.

**Why flat unstayed ends are forbidden.** A **flat circular plate**, radius a, thickness t, simply supported at the edge and loaded by pressure p, has a **centre bending stress ≈ 1.24 p (a/t)²** (clamped at the edge ≈ 0.75 p (a/t)²). For **a = 300 mm, t = 5 mm, p = 0.1 MPa (100 kPa)**: **(a/t)² = 3,600 → 446 MPa simply supported, 270 MPa if rigidly clamped** — **above the strength of the plate** for even a little pressure. **A 600 mm flat end 5 mm thick will bulge or rupture at the *lowest* working pressure of this chapter.** A **stay bolt (rod through both ends)** at every ~150–200 mm turns the problem into small plates and works; **a dome end needs none**.

**Rivets:** diameter ≈ **1.5–2 × plate thickness**, **pitch ≈ 3 × rivet diameter** for a lap seam (R16.4); **caulk** (hammer the plate edge down with a blunt chisel) **with a caulking tool after riveting** for tightness; **no leaks in a hot test = good rivets**.

### P3.12.4 Safety valves

**Dead-weight lever valve**: a conical (45°) brass or bronze **disc** held on a **seat** by a **lever with a sliding weight**. The force the steam must overcome: **F = p × A**. For a **25 mm disc** (A = 491 mm²) at **100 kPa gauge: F = 49 N**. With the valve stem **50 mm** from the fulcrum and the weight **250 mm** from it, **W × 250 = 49 × 50 → W = 9.8 N = 1.0 kg** (plus the lever's own weight acts too: **calibrate with the dead-weight gauge**, §P3.12.5).

**Discharge capacity (the valve must pass *all* the steam the boiler can make):** a rough form of **Napier's formula** is

**W (kg/h) ≈ 0.0052 × A × P_abs** (A in mm², P_abs in kPa absolute) — then **× 0.5** for **real lift and flow losses** **[CHECK]**.

For A = 491 mm², P_abs = 200 kPa (100 kPa gauge): 0.0052 × 491 × 200 = 515 kg/h; × 0.5 ≈ **≈ 250 kg/h per valve**. A village boiler making ≈ 10–40 kg of steam an hour needs a valve rated for several times that; fit **two** valves, **each able to pass the whole output alone**.

**Rules**
1. **Test-lift each valve by hand every day** (a hand lever or a string): it must **lift freely**, **reseat tight**; a **stuck valve is a bomb**.
2. **The valve must not be lockable or loadable**: **never** hang extra weight on the lever **or** wedge it shut.
3. **The discharge pipe is open and unobstructed** — **never** put a stop valve between the boiler and its safety valve, and **never** let the discharge pipe end where it can scald the stoker.
4. **Re-grind the seat** if it leaks (a wet seat sticks).
5. **Winter:** **check for ice** in the valve and gauge before lighting.

### P3.12.5 Pressure indication and the dead-weight gauge

- **Low pressure (≤ 10 kPa):** a **water-column U-tube** (§P2.4.1).
- **To 100–200 kPa:** a **"spring-loaded safety valve plus indicator"** (the **lever's weight position** is itself a calibrated scale) **or** a hand-made **Bourdon gauge** (a flattened, coiled copper or brass tube that straightens under pressure and moves a pointer through a lever and sector gear) — **a Mk 3 project**.
- **Dead-weight piston gauge (the calibrator):** a **piston** of exactly known area in a **lapped cylinder** (§P3.7.4) filled with oil or water, loaded with **calibrated weights**: **p = W g ÷ A**. With **A = 100 mm² (piston diameter 11.28 mm)**, **1 kg gives 98.1 kPa**; 0.5 kg gives 49 kPa. Use it to **calibrate every pressure indicator and set every safety valve**; spin the piston by hand so it floats freely (**friction-free: the weight spins**). Make **one**; keep it **under oil and locked** (like a master).

### P3.12.6 Water level, feed and the fusible plug

- **Level indicators:** a **gauge glass** (a tube of heat-resistant glass between two cocks; **fit a guard around it**) **and** **three try-cocks** (high, middle, low): **steam from the high, water and steam from the middle, water from the low**.
- **Minimum water level:** **≥ 75 mm above the crown of the firebox or the top flue**; **never** let it drop. **Low water** is the commonest cause of boiler explosions.
- **Fusible plug:** a **tapered bronze plug** with a **core of pure tin (melts 232 °C)** screwed into the **crown (top of the fire-side plate)**. **Saturated steam at 100 kPa gauge is 120 °C**, so the plug melts **only if the plate is bare and overheated**, releasing steam and **warning you**. Replace it when the tin is **dull or leaks**.
- **Feed:** a **hand pump** (bronze piston, leather cup), later an **eccentric-driven feed pump** from the engine; feed **water that is clean** (melted snow and rainwater are soft; well water forms **scale** that overheats plate: **blow down** and clean) and **add it when the boiler is not hot-empty**.
- **If the water is lost** (the glass is empty, the plug has melted): **draw the fire, shut the steam stop valve, and let the boiler cool for hours** before adding any water. **Pouring cold water into a hot, dry boiler flashes it to steam and can burst it.**

### P3.12.7 Hydrostatic proof test (every new boiler and every repair)

1. **Remove or block** the safety valve and gauge fittings and replace them with **blanking plugs**; **fill the boiler completely with water**, **venting every air pocket** from the highest point (air is compressible and stores energy).
2. Connect a **hand pump** with a **dead-weight gauge** or **calibrated pressure indicator** (§P3.12.5).
3. **Raise the pressure slowly** to **1.5 × working pressure** (150 kPa for a 100 kPa boiler; **absolute minimum of the test pressure is the working pressure + 50 kPa**). **Stand clear** (a **barrier** between you and the boiler), **never over the filling point**.
4. **Hold for 30 minutes.** Check every **rivet, seam and joint for weeping**. **Caulk leaks** after releasing pressure (**never caulk under pressure**).
5. **Measure** the boiler's diameter and length **before and after** the test: **a permanent swelling of > 0.2 % is a failure** (the plate has yielded).
6. **Release pressure slowly**, fit the real valves and gauges, **repeat the safety-valve calibration**.
7. **Record** date, pressure, duration, result, and who witnessed.

### P3.12.8 Operating rules in one list

1. **Before lighting:** check the **water level**, the **safety valve (lift test)**, the **gauge**, the **feed pump**, **no ice**, the **chimney draught**, no one near the boiler.
2. **Raise steam slowly**: ≥ 30–45 minutes from cold; **expansion** and **rivet** loosening are worst when heated fast.
3. **Watch the water level every 5 minutes.** **Never leave** a fired boiler.
4. **Blow down** (drain) a little water **daily** to remove mud and scale (**stand clear — hot water**).
5. **Shutting down:** let the fire die; **do not** quench the fire with water on the grate; let the boiler cool **by itself** with the **steam stop valve closed** and the **vent open** to prevent a **vacuum** (a vacuum collapses the shell).
6. **Weekly:** check rivets, seams, stays; **tap the shell with a hammer**: a **clear ring** is good; a dull sound over **a corroded area** means **thinning**.
7. **Yearly:** **empty and open the boiler**, **scrape out scale**, **measure plate thickness** with small drilled **test holes** (plug them afterwards) and by hammer-tapping; **re-do the proof test**.
8. **Lagging** (insulation: **hardwood strips, asbestos-free clay-and-straw** or **wool felt**) saves fuel and **prevents scalds**.

**Cold-climate rule:** **drain the boiler and every pipe** in a freezing shop; **a frozen gauge line or frozen safety-valve pipe gives no warning and no relief.**

---
## §P3.13 — Production engineering: jigs, fixtures, tolerance stack-up, sampling and control charts

*(Closes the pass-2 item "production-engineering chapter". Part 7.6 and R10.5 told you to make interchangeable parts; this section tells you how to make **a hundred identical ones** without a hundred separate arguments.)*

### P3.13.1 Batch economics in three lines

**Time per part = setup time ÷ batch size + run time.** Setup (fitting the jig, setting the stop, sharpening, trying a first piece) is a **fixed cost per batch**; run time is per piece.

| Batch size N | Setup 2 h, run 10 min (0.167 h) | Hours per part |
|---|---|---|
| 1 | 2 h + 0.167 h | 2.17 |
| 10 | 0.20 + 0.167 | **0.37** |
| 25 | 0.08 + 0.167 | **0.25** |
| 100 | 0.02 + 0.167 | **0.19** |

Going from 1 to 10 saves **83 %**; from 10 to 100 saves only another **49 %**. **Batches of 25–100 are the sweet spot** for village products (nuts, bolts, hinges, pins, hooks). **A jig that costs J hours pays back after N = J ÷ (time saved per part)**: an 8-hour drill jig that saves 3 minutes (0.05 h) per part breaks even at **160 parts**. If you will make fewer than that, **do not make the jig**; mark and drill by hand.

### P3.13.2 Location principle for jigs and fixtures (the "3–2–1")

A solid body has **six degrees of freedom** (three slides, three rotations). To **locate** it exactly, **touch it at six points**:

- **3 points** on the **base face** (a plane) — stops it moving down and rocking;
- **2 points** on one **side** (a line) — stops it sliding sideways and turning;
- **1 point** on an **end** — stops it sliding forward.

Rules:
1. **Locate on machined or smooth faces**, never on a rough cast or forged surface (it will vary).
2. **Locate from the datum** used on the drawing (**the same face you will measure from**), so tolerances don't pile up.
3. **Clamp opposite a locating point**, **never** in space; clamping pressure must **push the part onto its locators**, not **bend** it.
4. **Make it foolproof:** shape the locators so the part **fits only one way**; a **missing or wrong part** should be **obvious** (a **dowel** that will not enter).
5. **Keep it clean:** leave **chip clearance** (a groove or gap) at every locating face.
6. **Hardened locators** (steel pins, tempered bar 3), **replaceable**.

**Drill jig (the first jig to make):** a **plate** with **hardened steel bushes** pressed in at the hole positions: **bush bore = the drill size + 0.02–0.03 mm** (a drill slides in), **bush length 1–1.5 × the drill diameter**, **gap between bush and work 0.5–1 × the drill diameter** (chip clearance). The plate is **fixed** to the work by **stops** and a **clamp**. **Example (a hinge plate, 4 holes, 6 mm):** make a plate 60 × 100 mm × 10 mm; mark the four holes from the **hinge drawing**; drill and ream four 10 mm holes; press four **6 mm bushes of 1 % C steel (hardened, bar 2)**; two **fixed pins** locate the hinge on its edge; one **hook clamp** holds it. **Time to make: ≈ 6–8 h; saves ≈ 2–3 minutes per hinge**; the holes are all **within ±0.05 mm** of the drawing.

### P3.13.3 Tolerance stack-up (the assembly that doesn't fit)

When several parts line up end to end, their errors **add**. For *n* parts, each with tolerance ±t:

| Method | Total tolerance | Use |
|---|---|---|
| **Worst case** | **± n t** | Safety-critical, or when every part could be at its limit |
| **Root-sum-square (RSS)** | **± t √n** | Ordinary batches, if the errors are random and centred |

**Example:** a stack of **4 parts**, each ±0.05 mm. Worst case ±0.20 mm; RSS ±0.10 mm. If the **gap** allowed in the assembly is ±0.15 mm, the **worst case does not meet it**, but the **RSS does** — **provided** the process is **centred** (average on the nominal). **Remedies** when it does not fit: (a) **tighten the tolerance on the biggest contributor** (or **the easiest to tighten**); (b) **make one dimension "adjustable"** (a shim, a set screw, a slotted hole); (c) **grade the parts by size** and match them ("select-fit": every shaft stamped by size, mated to a hole of the matching group); (d) **machine one dimension to fit** after assembly ("make to fit" for bearings and fits, **not** for interchangeable batch parts).

### P3.13.4 Gauges: tolerance, wear and the Taylor principle

1. **Gauge tolerance ≈ 10 % of the part tolerance.** For a part tolerance of 0.17 mm (an M10 bolt's major diameter), the gauge must be good to **±0.0085 mm**.
2. **Wear allowance:** make the **go** gauge **slightly** inside the part's maximum-metal limit by **≈ 5 %** of the tolerance, because it **wears larger** (plug gauges) or **smaller** (ring gauges) with every use. When the go gauge reaches its **wear limit**, it becomes a **no-go** or is retired.
3. **Taylor's principle:** the **go gauge** should have the **full form** (a complete thread plug, a full-length cylinder) so it checks **all** features at once; the **no-go gauge** should check **one feature at a time** (a point or short-land gauge) so a defect in a single place is found.
4. **Keep three sets**: **working gauges** (daily), **inspection gauges** (one set kept in the inspector's box), **masters** (locked; **checked yearly**).
5. **Never use a gauge on a hot or dirty part.**

### P3.13.5 Sampling plans: how many to check

100 % inspection is right for **safety parts** (§10.1). For ordinary batches use a **small sample** and a **rule**. The table shows **the chance that a batch is accepted** for **different true defect rates** (computed by the binomial formula).

| Plan | 1 % defective | 2 % | 5 % | 10 % | 20 % |
|---|---|---|---|---|---|
| **A: sample 10, accept if 0 bad** | 90 % | 82 % | 60 % | 35 % | 11 % |
| **B: sample 20, accept if ≤ 1 bad** | 98 % | 94 % | 74 % | 39 % | 7 % |
| **C: sample 32, accept if ≤ 2 bad** | 99.6 % | 97 % | 79 % | 37 % | 3 % |

**Reading the table:** plan A rejects a batch that is **really 10 % defective** about **65 %** of the time, and **accepts one with 5 % defective 60 % of the time** — a **weak** screen but fast. Plan C is **much better at catching bad (20 %) batches** (97 % rejected) and **more forgiving of good (1–2 %) ones**. **Use A** for cheap, non-critical items; **B or C** for items where a failure matters (hinges, pins, fasteners). **If a batch is rejected, 100 %-inspect it**, **find the cause**, and **write it in the scrap book** (§10.2).

**Do not average away a problem:** if **two parts in a row** fail, **stop the process**, don't wait for the sample.

### P3.13.6 Control charts by hand (the X̄–R chart)

A **control chart** shows whether the process is **drifting** before it makes bad parts.

1. Every **hour (or every 20 parts)** take **5 consecutive parts**, measure the **critical dimension** on each, record. Compute the **subgroup mean X̄** and **range R** (largest − smallest).
2. After **20 subgroups**, compute the **grand mean X̿** (average of X̄) and the **mean range R̄**.
3. **Control limits:** **X̄ chart:** X̿ ± A₂ R̄; **R chart:** upper limit D₄ R̄ (lower D₃ R̄ is zero for n ≤ 6).

| Subgroup size n | A₂ | D₃ | D₄ | d₂ |
|---|---|---|---|---|
| 3 | 1.023 | 0 | 2.574 | 1.693 |
| 4 | 0.729 | 0 | 2.282 | 2.059 |
| **5** | **0.577** | **0** | **2.114** | **2.326** |

4. **Process spread:** **σ ≈ R̄ ÷ d₂**. **Capability:** **Cp = tolerance ÷ 6σ** (how well the **spread** fits the tolerance) and **Cpk = (distance from the mean to the *nearer* limit) ÷ 3σ** (how well it fits **and is centred**). **Cpk ≥ 1.33** is good; **< 1.0** will make bad parts.

**Worked example — M10 bolt major diameter, tolerance 9.80–9.97 mm (T = 0.17 mm):** R̄ = 0.04 mm, X̿ = 9.90 mm.
- σ = 0.04 ÷ 2.326 = **0.0172 mm**
- **X̄ limits:** 9.90 ± 0.577 × 0.04 = **9.877 – 9.923 mm**; **R limit:** 2.114 × 0.04 = **0.085 mm**
- **Cp = 0.17 ÷ (6 × 0.0172) = 1.65**; **Cpk = min(9.97 − 9.90, 9.90 − 9.80) ÷ (3 × 0.0172) = 0.07 ÷ 0.0516 = 1.36**
- **Reading:** the **spread** fits well (Cp 1.65), but the process **sits 0.03 mm too close to the upper limit** (Cpk 1.36 < Cp). **Shift the cross-slide stop by ≈ 0.03 mm** to centre it at **9.885 mm** and Cpk rises toward 1.65.

**Signals to act on** (the "Western Electric" rules, simplified): (a) **one point outside the control limits**; (b) **seven points in a row on one side of the centre line**; (c) **six points rising or falling in a row**; (d) **an R point above the R limit** (the process has become more variable: **check the tool, the bearings, the clamp**).

### P3.13.7 Standard work cards

A **card** for each repeated job, **hung at the machine**, so any trained person can do it the same way:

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

**First-article rule:** the **first part of every batch** is **fully measured**, signed, and kept as the **batch sample** until the batch is finished.

### P3.13.8 Interchangeability audit (do once a year)

1. Pull **five random parts of each type from stock** — **do not choose the best ones**.
2. **Assemble them in different pairings** (any nut on any bolt, any hinge pin in any hinge, any bush on any spindle) and **record fits that bind or rattle**.
3. **Gauge** every part against the **current** master.
4. If **more than 1 in 20** fails, **trace** the cause to **the tool, the gauge, the process or the master**.
5. Write findings in the **standards book**; **retire** any worn gauge.

---

## §P3.14 — The first lathe: bill of materials, labour and schedule

*(Closes the pass-2 item "a worked first-lathe bill of materials with labour hours". The target is the **Mk 2 lathe** of Part 6.2, with the cone pulleys and back gear of §P2.5, the bearings of §P3.10, and a bed scraped by §P3.9. **All hours are estimates for a small team that has already built the surface plates, a dividing head and a set of taps, and has run a cupola** **[CHECK]**; **expect the first lathe to take the high end**.)*

### P3.14.1 Specification recap

| Item | Value |
|---|---|
| Centre height | **110 mm** (swing ≈ 220 mm) |
| Distance between centres | **600 mm** |
| Bed | Box-section grey iron, **inverted-V and flat ways**, length ≈ 900–1,000 mm, width ≈ 180 mm, depth ≈ 140 mm |
| Spindle | 30 mm journals, M27 × 2 nose, 30–50 mm centre hole (no through-bore), bronze bushes (§P3.10) |
| Speeds (countershaft 200 rpm) | **Direct:** 80 / 125 / 200 / 320 rpm; **back gear 6:1:** 13 / 21 / 33 / 53 rpm (§P2.5) |
| Leadscrew | 20 mm, 3 mm pitch, square or Acme thread; bronze split half-nut |
| Change gears | 9 gears: 20, 25, 30, 35, 40, 45, 50, 55, 60 teeth |
| Power | Line shaft or water wheel, flat leather belts; treadle for light work (§P2.5.3) |

### P3.14.2 Route A (cast bed) or Route B (fabricated bed)

| | **Route A: cast-iron bed** | **Route B: fabricated bed** |
|---|---|---|
| Bed | One **box-section casting ≈ 65 kg**, scraped ways (§P3.9) | **Two ≈ 40 × 25 mm steel bars** (forge-welded or salvaged rail, planed straight) bolted to **two cast or timber cross-members** with **spacers every 150–200 mm**; bars are **ground/scraped** in place |
| Rigidity | **High** (box section) | **Medium** (depends on spacers and bolts) — adequate for Mk 1 and light Mk 2 |
| Difficulty | **A 100 kg pour with gating** needs a **team of 4**, **two or three ladles**, and a **large mould** | **No big pour**; needs straight, hard bar stock and careful alignment |
| Risk | A **failed bed casting** wastes ≈ 100 kg of iron and 3–4 days; **budget for two attempts** | The **first rails warp** unless stress-relieved (§P3.11.2) |
| Choose if | You have run a cupola for several heats and have a **mould-handling crane** or **A-frame** | You have **no cupola yet**, or the **bed casting failed twice** |

**Recommendation:** make the **Mk 1 lathe with Route B** (it **builds the Mk 2 parts**), then cast the **Mk 2 bed** (Route A) **on the first lathe's machining capability**.

### P3.14.3 Castings list (grey iron)

| Casting | Finished mass (kg) |
|---|---|
| Bed | 65 |
| Headstock | 14 |
| Tailstock body | 7 |
| Tailstock base | 5 |
| Saddle (carriage) | 12 |
| Cross-slide | 5 |
| Compound slide | 3 |
| Tool post | 2 |
| Apron | 5 |
| Cone pulleys (2) | 13 |
| Gear blanks (back gear, bull gear, change-gear blanks) | 15 |
| Handwheels (3) | 2 |
| Brackets, bearing caps, miscellaneous | 10 |
| **Total finished** | **158 kg** |

**Metal to melt:** finished mass × **1.5** (gates, risers, sprues) = **≈ 237 kg**; add **≈ 7 %** melt loss (oxidation, slag) → **≈ 250 kg of iron**; plan **1.5–2×** for **novice founders' scrap rate (30–50 %)** → **≈ 375–500 kg of iron** **[CHECK]**. At **100 kg/h** for the 45 cm cupola (Part 3.6, R5) that is **3–5 heats of 2–3 hours**, over **two or three casting days**.

**Fuel and materials (charcoal cupola, 1 kg charcoal : 3 kg iron, R5.2):** ≈ **85–165 kg** of charcoal for the iron **plus ≈ 25 kg for each heat's bed** (3–5 heats: **75–125 kg**) → **≈ 160–290 kg of charcoal ≈ 0.6–2 t of dry wood** (at 15–25 % yield, Vol 5 Ch 2) **[CHECK]**. **Moulding sand:** about **8–10 × the weight of the casting** is in the flasks → **≈ 1.5–2 t** (**re-used**, re-tempered; **coal dust or charcoal powder** facing).

### P3.14.4 Other parts and materials

| Part | Material | Mass / size |
|---|---|---|
| **Spindle** | 0.45 % C steel bar, 32 mm | 420 mm long ≈ **2.7 kg** |
| **Leadscrew** | 0.3–0.5 % C steel, 20 mm | 800 mm long ≈ **2.0 kg** |
| **Cross-slide and compound screws** | Mild steel 12 mm | 3 × 0.4 kg ≈ **1.2 kg** |
| **Tailstock quill, centres** | Tool steel 25 mm, 15 mm | ≈ **1.0 kg** |
| **Gibs, keys, pins, washers** | Mild steel strip | ≈ **2 kg** |
| **Bolts, nuts, studs (≈ 40 × M8–M12)** | Mild steel; hand-made or salvaged | ≈ **3 kg** |
| **Bronze (bushes, half-nut, nuts, thrust washers)** | Bronze 88/12 | ≈ **4 kg** |
| **Leather belts** | Neat's-foot-oiled | ≈ 1.4 m × 40 mm (cone drive) + 4–6 m (line-shaft drive) |
| **Oil cups and wicks** | Tin or brass; wool wicks | 6–8 |
| **Stand and bench** | **Hardwood timber** (tamarack, birch, oak), **4 legs 100 × 100 mm, 2 rails 100 × 200 mm**, **bolted** with iron straps | **Rigid and heavy** (add **stone or sand ballast**): ≈ 100–150 kg |
| **Countershaft** | 30 mm steel shaft, 2 bearings, cone pulley, tight and loose pulleys | ≈ 15 kg |
| **Marking compound, hematite, scrapers, files** | Consumables | — |

### P3.14.5 Labour (person-hours; **low – high** estimate, **[CHECK]**)

| # | Task | Low | High |
|---|---|---|---|
| A1 | Surface plates (three, §R7) | 30 | 60 |
| A2 | Straightedge, square, scrapers | 10 | 25 |
| B1 | Patterns: bed (box-section, cores, ribs) | 40 | 70 |
| B2 | Patterns: headstock and tailstock | 40 | 65 |
| B3 | Patterns: saddle, slides, apron | 40 | 60 |
| B4 | Patterns: pulleys, gear blanks, miscellaneous | 30 | 55 |
| C1 | Sand preparation and moulding | 50 | 90 |
| C2 | Melting and pouring crew (3 heats) | 50 | 90 |
| D | Fettling and rough dressing | 30 | 55 |
| E1 | Rough machining of the ways (file, hand-plane, shaper) | 60 | 110 |
| E2 | Scraping the bed (§P3.9) | 50 | 90 |
| F1 | Headstock line-boring; cast and fit the bushes (§P3.10) | 40 | 70 |
| F2 | Spindle: turn, thread, harden journals, lap, fit | 40 | 70 |
| G1 | Tailstock | 30 | 50 |
| G2 | Saddle, cross-slide, compound, gibs | 70 | 120 |
| H | Leadscrew, half-nut, bearings (Part 7.4, R9) | 40 | 120 |
| I1 | Dividing head and cutters for the gears | 60 | 100 |
| I2 | Cutting back-gear and change-gear set | 40 | 70 |
| J | Cone pulleys: machining and balancing | 30 | 50 |
| K | Stand, countershaft, belts, guards | 40 | 70 |
| L1 | Taps, dies, reamers and gauges for the build | 50 | 90 |
| L2 | Assembly, alignment (R8 tests), run-in | 40 | 80 |
| | **Total** | **910** | **1,660** |

**Reading the total.** **910–1,660 person-hours** is about **23–42 person-weeks** at 40 h/week. At **≈ 35 productive hours per person-week** (allowing for supply gathering, furnace days and waiting), a **crew of 4** (two skilled workers and two helpers) needs **≈ 7–12 weeks of work**; a **crew of 2** needs **≈ 13–24 weeks**. The **calendar time is longer**, because castings should **age** (§P3.2, Part 3.7) and **fuel and sand** must be prepared.

### P3.14.6 A calendar (autumn start, central Alberta)

| Phase | Weeks | What | Gate (do not proceed until…) |
|---|---|---|---|
| 1 | 1–3 | Surface plates, straightedge, scrapers; patterns started | Three-plate spots ≥ 12 per 25 mm square |
| 2 | 3–7 | Patterns complete; sand, flasks, furnace and cupola check; **test casting** (a handwheel, R6.2) | Test casting sound (ring test, no cold shuts) |
| 3 | 7–9 | **Casting days** (2–3 days) | Each casting passes visual and ring checks |
| 4 | 9–10 | Fettling, rough dressing; **rough-machine** the ways leaving ≈ 1 mm | — |
| 5 | **Winter (10–22)** | **Outdoor ageing** under cover (or stress-relief oven, §P3.11) while **other parts** are made: spindle, leadscrew, gears, taps, tailstock | Castings aged ≥ 8–12 weeks of freeze/thaw |
| 6 | 22–26 | Finish-machine and **scrape the bed** (§P3.9); line-bore (§P3.10); fit saddle and slides | Bed twist ≤ 0.05 mm/300 mm |
| 7 | 26–28 | Fit spindle, bushes, tailstock, leadscrew; belts and stand | — |
| 8 | 28–30 | **R8 acceptance tests; test cuts; run-in with oil** | All R8 tests pass |

**Acceptance (all must pass):** (1) **R8 tests 1–11** within the table's limits; (2) **turn a 25 mm × 150 mm mild-steel bar between centres** to within **0.02 mm** along its length; (3) **cut an M10 × 1.5 thread** that **screws on a go-gauge nut by hand**; (4) **bore a 30 mm hole** in a test casting to within **0.03 mm**; (5) **face a 120 mm disc** **concave ≤ 0.02 mm**; (6) **run 8 hours at 160 rpm** with oil: bearings **warm, not hot**, no new noise; (7) **write the results in the standards book and tie the card to the machine**.

### P3.14.7 First products of the new lathe

1. **Spindle and bearings for lathe #2** (or **the replacement for whichever bearing wears first**).
2. **The change-gear set** and **spare half-nuts**.
3. **Standard bolts, nuts and washers** (R10.5) for the whole community.
4. **Taps and dies** in the chosen thread (§P3.4).
5. **Micrometer screws** (§P3.8).
6. **Drill-press spindles, mill arbors, and dividing-head parts.**

**Reminder:** if a **salvaged lathe** exists (Vol 9 Ch 6; Part 6.1), **maintain it first**; the bill above is for the **second and third** lathe, or for **the first one** where **no machine tool can be salvaged**.

---
## §P3.15 — Dimensioned sketches and drawing conventions

*(Partly closes "real drawings" (§P2.22 item 1). These are **text drawings** — they show layout and key dimensions, not manufacturing detail. **Redraw each on paper at 1 : 1 or 1 : 2 before building**, and keep the drawing in the standards book. All dimensions in mm.)*

### D1 — Lathe, front elevation (Mk 2, schematic, **not to scale**)

```
    HEADSTOCK              SADDLE (carriage)             TAILSTOCK
  ┌────────────┐          ┌────────────────┐           ┌─────────┐
  │ cone pulley│          │  compound slide│           │  quill  │
  │  ▓▓▓▓▓▓▓▓  │          │  tool post     │           │   ◄──►  │
  │ spindle ═══╪═══ centre line (110 above ways) ═══════╪═══ live │
  │ nose  ▐█▌  │          └──┬─────────┬───┘           │  centre │
  └─────┬──────┘      cross-slide    apron              └────┬────┘
 ═══════╧══════════════ BED  (inverted-V + flat ways) ═══════╧══════════
        ▲ leadscrew runs along the FRONT of the bed (below the ways)
 |←── 200 ──→|←────────────── 600 between centres ───────────→|←120→|
 |←─────────────────── bed length ≈ 950 (900–1,000) ───────────────→|
          bed width 180 · bed depth 140 · centre height 110
   three-point support on a heavy timber stand (§P3.14.4)
```

### D2 — Cross-slide dovetail section and gib (schematic)

```
          tool post here
        ┌──────────────┐
        │   top slide  │            60° dovetail, sloping faces
        └──────┬───────┘            male dovetail on the slide, female in the saddle
         ╱‾‾‾‾‾‾‾‾‾‾‾‾‾‾╲           gib strip: 4–5 mm thick × ≈ 10 mm wide,
        ╱   cross-slide   ╲          tapered 1 : 50 to 1 : 100 along its length,
       ╱ ┌───gib ───┐      ╲         moved lengthways by an adjusting screw at
      │  │ (tapered)│       │        each end (one pushes, one locks).
      └──┴──────────┴───────┘        Ways of the slide and saddle are SCRAPED,
         saddle (female dovetail)    oil grooves in the saddle (§P3.9.2 step 10)
```

### D3 — Back-gear arrangement (6 : 1, module 2, centre distance 96 mm for both pairs)

```
       SPINDLE (30)                         BACK SHAFT (behind the spindle)
   cone pulley LOOSE on spindle ───[ 24T pinion ] ─────mesh─────[ 72T gear ]──┐ pinned to the
   (belt-driven)                                                              │ back shaft
   bull gear 64T PINNED to spindle ◄───────mesh────────────────[ 32T pinion ]─┘ same shaft
       ▲ locking pin: cone ↔ bull gear = DIRECT DRIVE (80/125/200/320 rpm)
       ▲ pin OUT + back shaft swung into mesh on the eccentric = GEARED DRIVE (13/21/33/53 rpm)
   Pair 1: 24 : 72  (3 : 1), centre distance (24+72)×2/2 = 96     Total ratio 3 × 2 = 6 : 1
   Pair 2: 32 : 64  (2 : 1), centre distance (32+64)×2/2 = 96     Never pin AND mesh together.
```

### D4 — Micrometer, side view (0–25 mm, **not to scale**)

```
   ┌──────────────── U-frame (forged or cast; ≥ 8 × 12 mm section) ────────────────┐
   │                                                                               │
   │  anvil          measuring gap            barrel (sleeve)    thimble     ratchet│
   │  ┌──┐          (reading = gap)         ┌──────────────┐  ┌──────────┐ ┌──────┐ │
   │  │██│◄────── 0 – 25 mm ───────►┌──────┤ fixed scale  ├──┤ 50 marks ├─┤ click│ │
   │  │██│                     spindle face│  (mm, ½ mm)  │  │ (0.01 mm)│ │ 5–10N│ │
   │  └──┘   faces lapped flat &    ●──────┴─ M6 × 0.5 screw in split bronze nut ─┘  │
   │          parallel (±0.003)                                                      │
   └───────────────────────────────────────────────────────────────────────────────┘
   One turn of the thimble = 0.5 mm of travel; 50 marks → 0.01 mm each.
   Reading = barrel mm (+ 0.5 if the half-mm line is showing) + thimble mark × 0.01.
   Check parallelism with a steel ball at four positions (§P3.8.5); check size at 5/10/15/20/25 mm (§P3.8.6).
```

### D5 — Babbitt (or white-metal) bearing mould set-up

```
         pouring gate (funnel, 1 side)        vent (other side)
                  ╲                             ╱
   clay dam  ═══╗ ╲                           ╱ ╔═══  clay dam (seals the ends)
              ║  ┌────────────────────────────┐  ║
              ║  │   shell (iron/bronze) 150 °C │  ║  ← pre-warmed to ≈ 150 °C, TINNED inside
              ║  │      ┌──────────────┐      │  ║
              ║  │      │   MANDREL    │ ◄ steel/wooden dummy shaft, oiled+smoked,
              ║  │      └──────────────┘      │  ║    1–2 mm all round for the babbitt
              ║  └────────────────────────────┘  ║
   metal poured steadily, one stream, at 420–450 °C (§P2.1 item 6); cool slowly; remove mandrel;
   bore or scrape to 0.001 × D clearance; cut oil grooves.
```

### D6 — Index plate and sector arm (60-hole circle, 40 : 1 dividing head)

```
              plate of 120–150 mm diameter, 5–6 mm thick; 60 holes on one circle
                    · · · · ·              holes ≈ 5 mm apart on a circle of radius ≈ 48
                 ·             ·          index pin (spring plunger) on the crank
               ·       ╲  ╱      ·        SECTOR ARM: two radial arms, set apart by the
              ·    arm A╲╱arm B   ·          number of holes you need and LOCKED; after each
              ·          ●          ·        division swing the pin to the arm's far edge
               ·       worm shaft  ·        so you never count holes twice.
                 ·             ·          example N = 24: 1 turn + 40 holes (§P2.12.1)
                    · · · · ·
```

### D7 — Drawing conventions for the shop

| Item | Convention |
|---|---|
| **Projection** | Choose **one** system and write it in the standards book: **first-angle** (front view; **plan below**; right-side view on the **left**) or **third-angle** (plan **above**, right side view on the **right**). **Mark the sheet** with which one it is |
| **Scale** | **1 : 1** wherever the sheet allows; else 1 : 2, 1 : 5 (**write it in the title block**) |
| **Lines** | **Thick continuous** = visible edges; **thin continuous** = dimension and projection lines; **dashed** = hidden edges; **chain (long–short)** = centre lines and axes; **thick chain** = cutting plane for sections |
| **Dimensions** | **One dimension, once.** Measure from **a datum** (a machined face or the axis); place dimensions **outside** the view; **no closed chains** of dimensions (they stack tolerances: §P3.13.3). Units are **mm** only, stated once on the sheet |
| **Tolerance** | Written as **±0.05** (symmetric) or **+0.02 / −0.00** (hole) / **+0.00 / −0.02** (shaft); a **general tolerance** is written in the title block (e.g., *"unless stated: ±0.1"*) |
| **Fits** | Name the **fit class** from R10.4 (e.g., *"close running"*) next to the dimension and give the **actual limits** |
| **Surface and finishing** | **F** = machined (state allowance), **S** = scraped, **L** = lapped, **cast** = leave as cast |
| **Material and heat treatment** | In the title block: *"Steel 0.45 % C, normalised"*; *"hardness bar 3"* (§P2.16) |
| **Sections** | Cut a **section** whenever an internal feature would need many dashed lines; **hatch** at 45° |
| **Revision** | Number each change, date it, and **who approved it**; **cross out, never erase** old dimensions on a master drawing |
| **Copying** | **Two copies** of every master drawing, in **two buildings** (Vol 7 Ch 6) |

**Title block** (bottom right of each sheet):

```
┌──────────────────────────────┬──────────────┬─────────────┐
│ PART NAME                    │ DRAWING No.  │ SHEET 1 / 1 │
├──────────────────────────────┼──────────────┼─────────────┤
│ MATERIAL / HEAT TREATMENT    │ SCALE        │ PROJECTION  │
├──────────────────────────────┼──────────────┼─────────────┤
│ GENERAL TOLERANCE  ±___ mm   │ DRAWN BY     │ DATE        │
├──────────────────────────────┼──────────────┼─────────────┤
│ REV  DATE  CHANGE  APPROVED  │ CHECKED BY   │ GAUGE No.   │
└──────────────────────────────┴──────────────┴─────────────┘
```

---

## §P3.16 — Independent-review package for the safety content

*(Closes the last open item (§P2.22 item 9) **as far as the author can**: the author is the same author of the text, so a real review needs **a person with real machine-shop, foundry or boiler experience**. This package tells that person **exactly what to examine** and the community **what to do if they cannot find one**.)*

### P3.16.1 Who should review, and what to do if no one is available

1. **Best:** a **foundry worker**, **machinist/toolmaker** and (for §P3.12) **a steam or boiler attendant**, each reviewing their own sections.
2. **Second best:** **two** community members who **have run** a cupola, a lathe, and a furnace, who **read each claim below and test it small** (a **15-minute test**, not a full job).
3. **If no one:** **adopt the conservative number** (the lowest speed, lowest pressure, highest margin) **in every row below** and **mark the section "UNREVIEWED"** in the standards book. Revisit when a qualified person arrives.

### P3.16.2 Claim register (safety-critical statements to verify)

| ID | Topic (where) | Claim to verify | If wrong, the hazard is | How to check / conservative default |
|---|---|---|---|---|
| S1 | **Grindstone speed** (§P3.1, R14) | ≤ **6 m/s** rim speed for any unknown stone (10 m/s only after §P3.1 tests) | Stone **bursts** and strikes someone | Measure rpm with a **counter**; compute v = π D n ÷ 60; guard; start from the side. **Default: 6 m/s.** |
| S2 | **Moisture in moulds and charge** (Part 0, §P2.19.2) | Every mould, tool and scrap piece is **dry** before it meets molten metal | **Steam explosion**, metal thrown | Bake test: dry sand pieces rapped on a **cold** plate; **no fog on a cold mirror** |
| S3 | **Cupola drop-bottom** (R5.3 step 6) | Standing to the side, pulling the support prop with a rope, drops a **white-hot charge** safely | Burns; steam if the ground is wet | Dry sand bed **≥ 150 mm** below; **no one** in line with the doors; **walk-through the drop with a cold cupola** first |
| S4 | **Crucible lifting** (§P2.19.2) | Tongs must match the crucible's shoulder; two people lift above 5 kg | Dropped crucible, **splash** | Practice with an **empty hot** crucible and **sand** weights |
| S5 | **Carbon monoxide** (Part 0, §P3.2) | All furnaces, cupolas, charcoal stoves are used **outdoors or open-sided** | CO poisoning, **silent** | **Never** indoors; **vent open**; **no sleeping** near |
| S6 | **Zinc fume (brass, galvanised)** (Part 0, R16) | Work upwind, outdoors; never heat galvanised | **Metal-fume fever** (chills, fever hours later) | Recognise symptoms: **move to fresh air**, rest, fluids; passes in ≈ 24 h |
| S7 | **Lead** (R15.1, Vol 3 Ch 1) | Lead babbitt and solder only outdoors, never on food/water vessels | **Cumulative poisoning** | **Default:** use lead-free alloys for anything that touches food or water |
| S8 | **Quench-oil fire** (§P3.11.3) | Oil ≤ ≈ 60 °C; **lid and dry sand** ready | **Fire** during the quench | **Trial quench** of a small hot bar in a cold bath, with a lid beside it |
| S9 | **Case-hardening hazards** (R17, §P3.11.4) | **No cyanide/prussiate compounds**; CO from the hot box | **Poisoning**; CO | **Default: pack with bone-and-charcoal only**, outdoors |
| S10 | **Lathe and drill entanglement** (Part 0) | **No gloves, loose sleeves, hair, chuck key left in** | **Hand or head drawn in** | **Wall chart**, **chuck-key habit** (§Part 0), **guards** |
| S11 | **Belts and line shafts** (Part 6.6, §P2.15.4) | Guards on every belt and pulley; emergency stop at every machine | **Crush and entanglement** | **Walk-through**: can anyone **reach** a moving belt? Fit **belt-fork** stops |
| S12 | **Screw jacks** (§P2.15.2) | Never work under a jack alone; **cribbing** | **Crush** | **Proof-load** at 1.5× and use cribbing |
| S13 | **Lifting tackle** (Part 3.6, 10.1) | Chains, hooks, eyes **proof-loaded** at 1.5–2× working load and recorded | **Dropped load** | **Default:** proof-load; **cold-weather re-check** (§P3.2) |
| S14 | **Boiler shell stress** (§P3.12.3) | Hoop stress p D ÷ (2 t η); S = UTS ÷ 8; first boilers ≤ **100 kPa gauge** | **Boiler explosion** | **Default: ≤ 100 kPa, domed ends or stayed flats, proof test** |
| S15 | **Flat unstayed ends forbidden** (§P3.12.3) | Flat plate stress ≈ 1.24 p (a/t)² | **Rupture at low pressure** | **Hand calculation by two people**; **hydro test with swelling check** |
| S16 | **Safety valves** (§P3.12.4) | **Two**, each passing the **whole** output; daily lift test | **Overpressure** | **Test lift daily**; **dead-weight calibration** |
| S17 | **Low water** (§P3.12.6) | Water ≥ 75 mm over the crown; **never add cold water to a hot empty boiler** | **Explosion on feeding** | **Drill** the response; attendant **always present** |
| S18 | **Stress-relief furnace** (§P3.11.2) | Heating ≤ 100 °C/h, no flame on the casting; CO | **Cracked casting; CO** | **Trial** with a **sacrificial casting**; open vent |
| S19 | **Dust (silica)** (Part 0, §P3.7) | Wet methods for sand, grinding and abrasives | **Silicosis** (years later) | **Default:** wet handling; **cloth mask**; wash down |
| S20 | **Cold brittleness** (§P3.2) | Iron and steel parts may snap at −20 to −30 °C | **Sudden failure** of chains/hooks | **Warm-weather proof, cold-weather inspection; no shock loads** |
| S21 | **Soldering flux** (R16.1–R16.2) | Zinc chloride flux from zinc and HCl: fumes and hydrogen | **Fumes; flammable gas** | **Outdoors**, no flame near the dissolving zinc |
| S22 | **Hand scrapers** (§P3.9.1) | Handle and tang protect the palm | **Palm puncture** | **Wooden handle with a ferrule** and a **leather palm pad** |
| S23 | **Burn first aid** (§P2.19.2, Vol 1 Ch 4) | Cool running water 20 min; not on molten metal | **Worse burns** | Training drill; **do not** put water on **liquid metal** |
| S24 | **Flying chips and fragments** (Part 0) | Eye protection **always** | **Eye loss** | **Spectacles or goggles**; **face shield for grinding and pouring** |

**Reviewer sign-off (copy for each section):**

```
Section: ________  Claims tested: S__ S__ S__   Method: ______________
Result:  AGREE / DISAGREE / CHANGED TO: ______________________________
Reviewer (name, trade, years): ______________________   Date: ________
Second reviewer: __________________________________    Date: ________
Standards-book page where the change is written: ____
```

### P3.16.3 Stop-work rules (post on the shop wall)

1. **If a machine behaves in a new way** (noise, smell, vibration) — **stop it** and **find the cause**.
2. **If a mould is damp or a charge is wet** — **do not pour**.
3. **If the safety valve sticks, the water is not visible, or the plug has gone** — **draw the fire** and **let it cool**.
4. **If a stone is cracked** — **take it out of service and break it up**.
5. **If a person is tired, ill, or has been drinking** — **no casting, no grinding, no boiler duty**.
6. **If someone says "stop"** — **everyone stops**; **ask why after it is safe**.

### P3.16.4 Grindstone table restated (supersedes R14 and §P2.19.1 where lower)

| Diameter | **6 m/s (unknown or untested)** | 10 m/s (only after §P3.1 conditions) |
|---|---|---|
| 30 cm | ≈ **380 rpm** | ≈ 640 rpm |
| 40 cm | ≈ **285 rpm** | ≈ 480 rpm |
| 60 cm | ≈ **190 rpm** | ≈ 320 rpm |
| 80 cm | ≈ **145 rpm** | ≈ 240 rpm |
| 100 cm | ≈ **115 rpm** | ≈ 190 rpm |

(rpm = 60 × v ÷ (π D); a 40 cm stone at 285 rpm has a rim speed of **6.0 m/s**; **water-wheel-driven stones must also have a rope-brake or gate so a flood cannot over-speed them**.)

---

## §P3.17 — Cross-references added in Revision pass 3

- **Cutter-making** (drills, reamers, taps, dies, cutters, sharpening): *Vol 4 Ch 1* (hand tools, files); *Vol 4 Ch 2* (hardening and tempering); this chapter's §P2.16 (hardness ladder), R11 (speeds and tool angles), R20 (colours).
- **Abrasives, lapping and settling:** *Vol 7 Ch 3* (chemistry: densities, solutions); *Vol 4 Ch 3* (crushing and grinding minerals; glass tubing for gauges).
- **Micrometer, gauge blocks, ball tests:** *Vol 7 Ch 1* (measurement and error), *Vol 7 Ch 6* (records, calibration).
- **Scraping, line-boring, bearings:** Part 6.2, R7–R8, Part 8, §P2.6; *Vol 5 Ch 4 Part 6* (first lathes).
- **Heat treatment of larger parts:** *Vol 4 Ch 2*; *Vol 5 Ch 2* (charcoal and fuel); R17, §P2.7.
- **Boilers and steam:** *Vol 5 Ch 4* (engines and steam), *Vol 5 Ch 1* (water power as the safer alternative); *Vol 3 Ch 1* (burn and scald treatment), *Vol 1 Ch 4* (first aid); *Vol 6 Ch 6* (fire safety); *Vol 7 Ch 2* (pressure, levers); *Vol 8 Ch 2* (liability and rules for dangerous machinery).
- **Production engineering and standards:** *Vol 7 Ch 1* (statistics and averages), *Vol 7 Ch 6* (records), *Vol 8 Ch 3* (trade standards), *Vol 8 Ch 4* (community logistics and shifts).
- **Cold climate:** *Vol 6 Ch 3* (insulation and winter house), *Vol 1 Ch 4* (cold injury), *Vol 7 Ch 5* (weather).
- **Salvaged machines to maintain before building:** *Vol 9 Ch 6*.

---

## §P3.18 — Status of the pass-2 open items, and what remains

| Pass-2 open item (§P2.22) | Status after Revision pass 3 |
|---|---|
| 1. Real drawings | **Partly done:** seven **dimensioned text drawings** and drawing conventions (§P3.15); **hand-drawn, to-scale drawings on paper are still needed** |
| 2. Field measurement of the **[CHECK]** values | **Not done (cannot be done on paper).** §P2.18 tests 1–10 remain; **new tests 11–18** below |
| 3. Micrometer-screw lapping | **Done** (§P3.7, §P3.8) |
| 4. Steam and boiler design | **Done as a safety-first design check** (§P3.12); **an engine design remains in Vol 5 Ch 4** |
| 5. Heat treatment of larger parts | **Done** (§P3.11) |
| 6. Production-engineering section | **Done** (§P3.13) |
| 7. Cutter-making in depth | **Done** (§P3.3–§P3.6) except **relieved gear form cutters** (§P3.5.5: described, not yet built) |
| 8. First-lathe bill of materials | **Done** (§P3.14) |
| 9. Independent review | **Review package prepared** (§P3.16); **no independent person has reviewed it yet** |

**New field tests (add to §P2.18.2):**

| # | Test | How | Records |
|---|---|---|---|
| 11 | **Cutting power** | Run a measured cut with a known belt load or a **prony brake** on the line shaft | W per cm³/min for mild steel, cast iron, brass |
| 12 | **Quench depth (mass effect)** | Quench bars of 10, 15, 20, 30 mm in water and oil; break; measure the hard shell | Hard-shell depth vs diameter |
| 13 | **Lap removal rate** | Lap a hardened steel test disc with 10 µm abrasive for 10 min; measure | µm per minute per grade |
| 14 | **Settling grades** | Settle a known abrasive; **inspect the grade by a test lap's scratch width** against a known part | Table of actual vs nominal sizes |
| 15 | **Micrometer error** | Five-point check (§P3.8.6) at 20 °C and at 5 °C | Error card |
| 16 | **Boiler evaporation rate** | Measure feedwater used per hour at steady pressure | kg steam per m² heating surface per hour |
| 17 | **Safety-valve capacity** | Close the engine and measure steam output at the valve lift | kg/h at the set pressure |
| 18 | **Drill life** | Count holes in 10 mm mild steel per sharpening, spade vs twist | Holes per sharpening |

**Open for Revision pass 4:**
1. **To-scale drawings** on paper of D1–D6 and of the cupola, cementation box, saddle and apron.
2. **A merged, typeset chapter** (main + pass 2 + pass 3) in one numbering system.
3. **Planer/shaper construction**, **cylindrical grinder** (made from the lathe) and **drill-press and knee-mill construction** in the detail the lathe has had.
4. **Wire-drawing and rolling-mill construction** with power, drawing from Part 4.
5. **Relieved gear form cutters** (a cutter-relieving attachment).
6. **Rolling-bearing making** (hardened races and balls) — probably a Year 15+ goal, but a **repair-and-re-use** guide for salvaged bearings is needed.
7. **A one-page "first month" checklist** (what to do with a salvaged lathe on day one).
8. **A qualified reviewer**: the single most valuable addition.

*Revision pass 3 complete.*
