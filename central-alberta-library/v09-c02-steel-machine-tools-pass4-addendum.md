# Volume 9, Chapter 2 — Steel, Machine Tools & Precision Manufacturing
## REVISION PASS 4 (addendum — read after `v09-c02-steel-machine-tools.md`, pass-2 and pass-3 addenda)

*How To Rebuild Humanity — private edition. Written 2026-12-04 (scheduled task T11, cycle 1). Add-only: the main file and the pass-2 and pass-3 addenda are untouched. Where this addendum disagrees with any of them, **this addendum wins**, and where this addendum disagrees with `ERRATA-qa-major-items.md` or the Quick Reference (Vol 10 Ch 2), **the safer value wins**. Sections are numbered §P4.1 – §P4.12. Tags: **[UNCERTAIN]** best-available figure; **[GEN]** general figure from memory; **[VERIFY]** needs a label, test or reference.*

> **Scope reminder.** Tools, machines, farm and workshop hardware only. No firearm, ordnance, explosive or pathogen work is in this chapter or any addendum, and none is to be added. Boilers are covered only as a safety design check (§P3.12).

---

## §P4.1 — Cross-reference corrections

Authority: the chapter map in `00-front-matter.md`. Line numbers refer to the main file (M), pass-2 addendum (P2) and pass-3 addendum (P3) as staged on 2026-12-04.

| # | Where | Text says | Problem | Correct target |
|---|---|---|---|---|
| 1 | M line 614 (timeline table, Year 0–1) | "*Vol 1 Ch 6* (scavenging)" | Vol 1 Ch 6 is **navigation and the first 90 days**, not salvage. | Salvage and scavenging: **Vol 9 Ch 6** (`v09-c06-salvage-reverse-engineering.md`). Vol 1 Ch 6 is still fine for *moving and finding things* in the first 90 days. |
| 2 | M line 629 | "Dust and fume hazards: *Vol 3 Ch 2*" | Vol 3 Ch 2 is **sanitation, waste and disease prevention**. It is not a fume or dust chapter. | There is **no dedicated metal-fume chapter**. Use this chapter's Part 0 toxic-fume row and §P4.2 item 6; burns and eye injuries: **Vol 1 Ch 4**; wound infection: **Vol 3 Ch 1**; breathing trouble: **Vol 1 Ch 4**. |
| 3 | M line 1204 (babbitt, "lead is a cumulative poison (*Vol 3 Ch 1*)") | Vol 3 Ch 1 | Vol 3 Ch 1 is infection and hygiene; there is no lead-poisoning section there **[VERIFY]**. | Rule stands in this chapter (lead only outdoors, upwind, never on food or water vessels, wash before eating). Pointer: **Vol 3 Ch 2** (no lead in food and water vessels) and **Vol 3 Ch 1** (hand-washing). Do not expect treatment advice in either. |
| 4 | M line 1241, P2 line 831, P3 line 1124 ("no lead solder on food or drinking vessels", Vol 3 Ch 2 / Vol 3 Ch 1) | Two different targets for the same rule | Inconsistent. | Single pointer: **Vol 3 Ch 2** (vessels) with the rule restated in this chapter §P4.2 item 6. S7 in the P3.16 safety register should read "Vol 3 Ch 2". |
| 5 | M lines 128, 630, 1305 ("woodlot / coppice … *Vol 2 Ch 6*") | Vol 2 Ch 6 (soil and permaculture) | Plausible but coppice details may not all be there **[VERIFY]**. | Primary: **Vol 2 Ch 6** (woodlots as perennial systems); fuel yields: **Vol 5 Ch 2**; settlement woodlot planning: **Vol 6 Ch 6**. |
| 6 | M line 1236 ("borate sources … *Vol 4 Ch 6*") | Vol 4 Ch 6 (basic chemistry) | Not re-read in this pass. | **[VERIFY]** that Vol 4 Ch 6 actually names a borate source. If not, borax is a **trade or salvage** item: **Vol 8 Ch 3** (trade) and **Vol 9 Ch 6** (salvage). |
| 7 | M line 1246 ("acetylene … calcium carbide … *Vol 7 Ch 3*") | Vol 7 Ch 3 (chemistry principles) | Principles only; no generator build exists anywhere in the library, deliberately. | Keep the warning: **do not attempt** carbide/acetylene work. Principles: Vol 7 Ch 3. |
| 8 | M line 1246 ("electricity (*Vol 5 Ch 3*)") | OK | — | Vol 5 Ch 3 is electricity and batteries. Arc welding is a later-stage topic; see also **Vol 9 Ch 3** §2 for electrical safety (never cut an old power line). |
| 9 | M lines 1300, 1395 ("*Vol 9 Ch 1* … *Vol 7 Ch 5* for geology") | OK | — | Vol 9 Ch 1 mining; Vol 7 Ch 5 earth science. Confirmed against the chapter map. |
| 10 | M lines 405, 1345, P3 1181/1197 ("engines and steam: Vol 5 Ch 4; first lathes Part 6") | OK | — | Vol 5 Ch 4 is engines and machines. Boiler pressure limits: see §P4.2 item 2. |
| 11 | M line 631, P2 line 833 ("Mechanized farming parts: *Vol 9 Ch 5*") | OK | Correct as farming. Reminder only: **Vol 9 Ch 5 is farming, never medicines.** Medicines are in Vol 3 Ch 1 and Ch 3 and Vol 9 Ch 4. | No change. |
| 12 | M lines 625–631 (list of references) | OK except as noted above | All other Vol 4, 5, 7, 8, 9 pointers match the chapter map. | No change. |
| 13 | P3 line 972 ("salvaged lathe, Vol 9 Ch 6; Part 6.1") | OK | — | Also see §P4.5 below for the salvaged-lathe first-month checklist. |

**No "Vol 1 Ch 1 = water" errors and no "Vol 9 Ch 5 = medicines" errors were found in this chapter or its addenda.** (Searched for "Vol 1 Ch 1", "Vol 1 Ch 2", "water", and "Vol 9 Ch 5" contexts.) Water, where the shop needs it (quench tanks, cooling, wheel water), is in **`v01-c01-water.md`**; water wheels are **Vol 5 Ch 1**.

---

## §P4.2 — QA-report and ERRATA items that touch this chapter (closed here)

| # | Item | Source | Resolution (safer value wins) |
|---|---|---|---|
| 1 | **Grindstone rim speed.** QA-report open item 2 and ERRATA §2 say P2 §P2.19.1 (and the table at P2 line 795) must not give 10–15 m/s. | QA-report MAJOR 2; ERRATA §2 | **Final rule for this library:** *Grindstone rim speed about 6 m/s (about 300 rpm for a 40 cm stone; the pass-3 table gives ≈ 285 rpm, which is the same limit computed exactly). Never exceed the speed stamped on the stone; never use a cracked stone.* This **overrides** P2 §P2.1 item 8, P2 §P2.19.1 and the P2 table (15 / 12 / 10 m/s columns): **ignore those columns completely.** It also removes, as a default, the "10 m/s only after §P3.1 conditions" option in P3 §P3.1 row 1 and the middle column of the P3 §P3.16.4 table. A 10 m/s run is **not recommended in this library**; if a known stamped stone permits more, the stamp governs, never a village guess. Rpm for a 6 m/s limit: 30 cm ≈ 380, 40 cm ≈ 285, 60 cm ≈ 190, 80 cm ≈ 145, 100 cm ≈ 115 (rpm = 60 v / (πD); checked: 0.4 m × π × 285 / 60 = 5.97 m/s). **Water-wheel-driven stones must have a gate or rope-brake so a flood cannot over-speed them.** Also stand beside, never in line with, the stone plane when starting it. |
| 2 | **Boiler pressure.** ERRATA §3 gives V5C4's engine example with a boiler ≤ 200 kPa; P3 §P3.12.2 rule 6 says first boilers ≤ 100 kPa gauge. | ERRATA §3; P3 §P3.12 | Use the **lower figure for anything built from this chapter: ≤ 100 kPa gauge for a first boiler, whatever any calculation says.** Vol 5 Ch 4's ≤ 200 kPa is a ceiling for an experienced, inspected, hydro-tested boiler, not a starting point. Keep two safety devices, two water-level indications, hydro test at 1.5 × working pressure with **water only** (never air or steam). |
| 3 | **Flame as a gas test** (ERRATA §2; QA-report MAJOR 2, 6). No such permission exists in this chapter. | — | Confirmed absent. Where this chapter touches pits, cellars, charcoal stores or a furnace pit: *a flame (or lantern, or candle) is not a dependable test for gas. Ventilate, use a rope and a second person outside, and do not enter if in doubt.* Also: never enter an old fuel tank, boiler or drum to repair it (P3 §P3.12.2 rule 1). |
| 4 | **Grain-bin line** (ERRATA §5). Not this chapter. | — | Pointer only: where a hopper, grain bin or bulk-sand bin is used in a shop, *never walk on or enter it; second person outside with a rope.* |
| 5 | **Lye / vinegar** (ERRATA §4). This chapter mentions lye only in passing (pickling, cleaning). | — | If you handle lye or acids for cleaning steel: **flush with plenty of clean running water for at least 20 minutes. Do not use vinegar or any neutraliser. Protect the eyes; seek help for any eye splash.** The chapter's zinc-chloride flux is made by dissolving scrap zinc in hydrochloric acid: **hydrogen gas is released (fire/explosion risk), the fumes are corrosive: outdoors, no flame nearby, goggles, gloves** (Vol 4 Ch 6). |
| 6 | **Lead and zinc fume** (consistency). | Pass-3 S7; M line 19 | Single rule: **lead babbitt and lead solder only outdoors, upwind, small amounts, hand-washing before eating, never on food or drinking vessels** (Vol 3 Ch 2). **Zinc (brass casting, galvanised stock)** gives metal-fume fever; **never heat galvanised or cadmium-plated stock** for casting, forging or brazing. |
| 7 | **Cyanide hardening compounds.** | M line 1265 | Still correct and safer: **do not use "prussiate"/ferrocyanide or cyanide case-hardening compounds.** Use pack carburising (bone, charcoal, leather) outdoors only (CO). |
| 8 | **Weapon/explosive guard.** | Library rule | Confirmed (M line 1397: "Firearm/ordnance/explosives/pathogen work — deliberately omitted"). Add nothing. If a reader asks to make a barrel, lock, or any weapon part with these shop methods, the answer in this library is **no**: tools, farm gear and civilian machinery only. |
| 9 | **Gasoline shelf life, hay moisture, stove clearance, firebreak.** | ERRATA §6–7 | Not stated in this chapter. For shop fuels note: gasoline 3–6 months untreated (1–2 years stabilised, full and cold); store fuels outside the shop, away from furnaces; stove clearance 45 cm single-wall, 15 cm with a proper shield **(use these if the shop stove is placed from this chapter)**. |
| 10 | **Verification list** (bleach, canning, cure ratios, magnetic declination, ice thickness, selenium/copper, varroa). | Task rule | **None of these figures appear in this chapter.** Nothing to verify from that list. No web access was used for this pass. |

---

## §P4.3 — Duplicate and overlapping material: pointers to the single authoritative place

Nothing was cut. These pointers say where to look first.

| Topic | Appears in | Authoritative location |
|---|---|---|
| Grindstone speed | M Part 0 (row "Bursting grindstones"), M line 400, M Part 6.5/R14 and line 1175, P2 §P2.1, P2 §P2.19.1 and its table, P3 §P3.1, P3 §P3.16.4 | **§P4.2 item 1 (this addendum)**; calculation and rpm table: P3 §P3.16.4 (6 m/s column only). |
| Imperial thread change gears | P2 §P2.13 (single pairs with 86/91/95/98/100 teeth) and P3 §P3.5.6 (compound gears with 20–60-tooth gears) | **P3 §P3.5.6** unless you have cut those large gears. |
| Heat-treatment temperatures | M Part 6.4/R6, P2 §P2.16 hardness ladder, P3 §P3.11 (large parts) | Small cutters: **M R6 + P2 hardness ladder**; parts thicker than ≈ 25 mm: **P3 §P3.11**. For tempering colour/temperature see **Vol 4 Ch 2**. |
| First-lathe construction | M Part 6, P3 §P3.14 (BOM and hours), Vol 5 Ch 4 Part 6 (outline) | **P3 §P3.14** for bill of materials and acceptance tests; **Vol 5 Ch 4 Part 6** for the bootstrapping outline only. |
| Boiler and steam safety | P3 §P3.12 and Vol 5 Ch 4 | **P3 §P3.12** for design check; **Vol 5 Ch 4** for engine design. Pressure: §P4.2 item 2. |
| Salvaged machine maintenance | M Part 6.1, P3 §P3.14 note, Vol 9 Ch 6 | **Vol 9 Ch 6** for finding and appraising; **§P4.5 (this addendum)** for the first month of use. |
| Quench oil, burn first aid | M line 558, P2 §P2.19.2, Vol 4 Ch 2, Vol 1 Ch 4 | Burns: **Vol 1 Ch 4** (cool running water 20 min; not on molten metal). Quench hazards: **Vol 4 Ch 2**. |
| Hand-washing and bleach tables (library-wide) | Vol 3 Ch 1 vs Ch 2 | Not repeated here; if a shop clean-up station is wanted, use **Vol 3 Ch 1** tables. |

---

## §P4.4 — One-page card: SHOP START-UP AND SAFETY (print and nail to the door)

**Before any fire or machine is started, say aloud: air, guards, eyes, escape, second person.**

1. **Air:** furnace and charcoal fires outdoors or under a roof with open sides. Charcoal and forge CO kills without warning; **never sleep in a shop with a fire**. No flame is a gas test.
2. **Guards:** belts, pulleys, flywheels, gears and the grindstone have a guard. **No loose sleeves, hair, jewellery or gloves near rotating parts** (gloves only at the forge and when handling hot stock, never at the lathe or drill).
3. **Eyes:** goggles or a face shield on every grinding, chipping, turning, casting and pouring task. Hearing protection for long hammering.
4. **Escape:** two exits clear; a bucket of dry sand and a bucket of water at the door; no water onto molten metal or hot oil (steam burst); **a quench tank has a lid** to smother an oil fire.
5. **Second person:** no casting, boiler firing or grindstone start-up alone.
6. **Grindstone:** ≤ 6 m/s (§P4.2 item 1), ring-tested, guarded, dry in winter, started with everyone out of its plane.
7. **Pressure:** first boilers ≤ 100 kPa, hydro-tested with water, two safety devices, never left unattended.
8. **Dry everything that meets molten metal:** damp scrap, damp sand, damp moulds and damp furnace linings cause steam explosions. Pre-warm all ladles and scrap.
9. **Fume:** lead, zinc, cadmium, galvanised stock: outdoors, upwind or not at all.
10. **Children under 16 do not work in the forge, foundry, boiler or machine shop** (library rule).
11. **Stop word:** anyone may say "stop"; everyone stops; ask why after it is safe.
12. **Log:** date, who, what was made, what failed, any injury or near miss.

---

## §P4.5 — "First month with a salvaged lathe" checklist (closes a pass-3 open item)

For a machine found by Vol 9 Ch 6 methods. Do not run it under power in week 1.

**Week 1 — inspect and clean, no power.**
1. Photograph and sketch the machine; number every belt, gear and handwheel; start a **machine file** (see §P4.9 register).
2. Check for **trapped or stored energy**: springs, flywheels, raised weights, old oil that may be rancid or fire-prone. Leave any electric motor and any wiring dead and disconnected; **treat any old power line as live; do not cut it** (Vol 9 Ch 3).
3. Clean with a scraper, rags and a **non-flammable or high-flash solvent used outdoors**, then oil. Collect rags in a metal can (oily-rag heating can ignite them).
4. **Turn by hand:** spindle should turn smoothly, without grinding, with no more than ≈ 0.02–0.05 mm radial play at the nose **[GEN]**. Rock the spindle; a clicking or axial shake means worn or loose bearings.
5. **Ways:** feel for steps, rust pits, chips embedded in grease, and for a "hump" worn near the headstock. A worn bed (taper in the bar you turn) can be tolerated for farm work but tells you the lathe's limit.
6. **Gear teeth and leadscrew:** look for broken, chipped or stripped teeth; turn the leadscrew and count how many turns of handwheel are lost reversing (backlash) and note it.
7. **Bearings:** if rolling bearings are present see §P4.6 before deciding to reuse.

**Week 2 — level, mount, hand-drive.**
8. Place on a **rigid base** (stone, timber on gravel, or a masonry plinth); shim to level with a spirit level or a water-trough level; **bolt down**; check twist with the test bar (main file tests 1–18; P3 §P3.14 acceptance tests).
9. Drive by hand crank or treadle only, with **belt guards in place**, before any water wheel or motor.
10. Check **tailstock alignment** by turning a short bar and measuring both ends with a micrometer/caliper; correct taper by shimming or scraping.

**Week 3 — first useful cuts.**
11. First jobs: facing a bar, plain turning on mild steel, a **brass bush**, a bolt thread (M8 using the change gears in P3 §P3.4). Take light cuts. Keep a **cutting-speed table** nearby: HSS-like village tool steel on mild steel ≈ 10–15 m/min, brass 20–30 m/min **[GEN]** (so a 50 mm bar ≈ 64–95 rpm in steel **[UNCERTAIN]**).
12. **Cold shop:** warm the machine and oil to above freezing before running; thick oil makes a bearing seize or run hot (see §P3.2 and §P4.8).

**Week 4 — accept or reject.**
13. Run the acceptance tests; write down measured values. If the lathe passes the **farm-work standard** (turn a 25 mm bar to within 0.05 mm over 100 mm), put it on the **work list**; if not, put it on the **repair list** (scrape ways, replace bushes) and keep using it for rough work only.
14. Give the lathe a **name or number and a log book**; list the **jobs it must not do** (for example: no bar over 40 mm, no heavy interrupted cuts).

---

## §P4.6 — Salvaged rolling bearings: inspect, clean, reuse or replace

Rolling bearings (ball and roller) are among the most valuable salvage and are also hard to make. They fail dangerously (a seized spindle at speed). Plain bronze or babbitt bearings (main file, P2, P3 §P3.10) are what the village can make.

**Inspect (reuse only if every answer is yes):**
1. **Spin** the bearing by hand while holding the outer ring: smooth, quiet, no grit feel, no clicks, no catching.
2. **Looseness:** radial play should be very small; a bearing that rocks like a loose bucket is worn out.
3. **Look at raceways and balls/rollers** with a lens and strong light: **no pits, flaking, dull rough patches, scratches you can feel with a fingernail, or blue/brown heat discolouration.** Any of those = **reject**.
4. **Cage** (the ring that spaces the balls): not cracked, bent or loose.
5. **Seals/shields** intact if it is a sealed bearing.
6. **Corrosion:** surface rust that wipes away is acceptable only if the surface beneath is smooth; deep rust pits reject.

**Clean:** soak in kerosene or a high-flash solvent **outdoors with no flame nearby**, brush gently, rotate by hand, dry with clean rag. **Never spin a bearing with a high-pressure air jet** (balls can be flung out; the bearing overspeeds); never spin it dry with a stick. Re-oil lightly or pack with clean grease (tallow-based village grease: Vol 4 Ch 6 and main file line 514).

**Fit:**
- Press by the **ring that is being fitted tight** (inner ring onto shaft, outer ring into housing), using a tube or sleeve that bears only on that ring. **Never hammer through the balls.**
- If heating the inner ring to ease it on, use a **hot oil bath at ≤ 100–120 °C** [GEN]; never an open flame (it softens the steel and ruins the temper), and wear heat-proof gloves and goggles.
- Keep the fit close: loose bearings spin on the shaft and wreck both.

**Do not:** reharden or retemper a bearing, grind a bearing race by hand, or reuse a bearing that has run hot (colour change), run dry, or been rusted while wet. Mark every reused bearing in the machine file ("recovered, tested, date").

**Replace with a plain bearing when:** the bearing size cannot be matched, the machine runs slowly (< 300 rpm; a plain bronze bush is fine and cheaper), or the salvaged bearing fails the inspection. Bronze bush working surface speed: 1–3 m/s comfortably with good oil (main file line 508).

---

## §P4.7 — Dimensioned text drawings: treadle/water-driven drill press and simple shaper

These are **design guides**, not tested plans; the dimensions are best-available figures **[UNCERTAIN]** and every load-bearing part needs the first-article tests in P3 §P3.16.

### P4.7.1 Drill press (column drill) for 3–16 mm holes in mild steel

```
                 ┌──────────────┐  <- flywheel/pulley cone (cast iron, Ø 250–400 mm)
   belt guard ── │   belt  ││   │
                 └───┬──────┘
       ┌─────────────┴─────────────┐
       │  HEAD (cast or welded      │  quill travel 80–100 mm,
       │  iron box, 2 bearings      │  return spring or counterweight
       │  300 mm apart)             │
       └──────────┬────────────────┘
                  │  SPINDLE (steel, Ø 20 mm, Morse-type taper end or
                  │  three-jaw chuck)
                  │
          chuck ──┴─   DRILL
                  ║
       ┌──────────╨──────────┐  TABLE (cast iron, 250 × 250 × 25 mm,
       │       work          │  with T-slots or holes for clamps)
       └─────────┬───────────┘
                 │  COLUMN (steel pipe or bar, Ø 50–60 mm, 800–1,000 mm)
                 │
        ┌────────┴────────┐
        │  BASE 400 × 600 │  bolt to floor or bench
        └─────────────────┘
```

Key sizes **[UNCERTAIN]**: spindle-to-column distance (throat) 150–200 mm; table height adjustable over 200–300 mm; feed lever length 400–500 mm gives ≈ 5:1 mechanical advantage on the quill rack.

**Speeds (rpm = 1,000 v / (π D)); v in m/min; checked by calculation:**

| Drill diameter | Carbon-steel drill in mild steel, v ≈ 10 m/min | Brass, v ≈ 25 m/min |
|---|---|---|
| 3 mm | ≈ 1,060 rpm | ≈ 2,650 rpm |
| 6 mm | ≈ 530 rpm | ≈ 1,330 rpm |
| 10 mm | ≈ 320 rpm | ≈ 800 rpm |
| 13 mm | ≈ 245 rpm | ≈ 610 rpm |
| 16 mm | ≈ 200 rpm | ≈ 500 rpm |
| 20 mm | ≈ 160 rpm | ≈ 400 rpm |

A treadle or water drive realistically gives 200–600 rpm at the spindle **[GEN]**: it suits drills of 6 mm and above in steel, and **small drills (< 5 mm) need a speed-up gear or cone pulley** (use the cone-pulley and back-gear methods in P2). **Too fast in steel burns the point; too slow with a heavy feed breaks the drill.** Feed by feel, clear chips often, lubricate steel with lard or vegetable oil; **drill brass and cast iron dry** [GEN].

**Safety:** clamp the work (**never hold it by hand** — a jammed drill spins the work and breaks fingers); guard the belt; no gloves; sheet metal needs a backing board and a clamp.

### P4.7.2 Simple shaper (planing small flat faces, keyways, T-slots) — a village machine, not essential

```
        ←── stroke 150–200 mm ──→
   ┌──────────────────────────────┐
   │   RAM (steel bar, sliding in  │── tool post with a single-point tool
   │   two bronze ways, 400 mm)   │
   └──────┬─────────────────┬─────┘
          │  crank/slotted link or rocker (quick return)
          │
   ┌──────┴─────────────────┴─────┐
   │  frame (cast iron or timber  │
   │  and iron, bolted to floor)  │
   └──────────────┬───────────────┘
                  │
   ┌──────────────┴───────────────┐
   │ vice on a cross-feed table   │  work held in the vice,
   │ (hand-fed by a ratchet or    │  table advanced a little each stroke
   │ the operator)                │
   └──────────────────────────────┘
```

Average cutting speed with a quick-return ratio of 3:2 (60 % of the stroke time is cutting): **v = stroke × strokes per minute ÷ 0.6** (e.g. 0.15 m × 30/min ÷ 0.6 = 7.5 m/min; checked). Do not exceed ≈ 10 m/min with a hand-made tool in steel **[UNCERTAIN]**. The tool must **lift or swing on the return stroke** (a hinged "clapper box") or it will rub and dull. **Hands never go between the ram and the work while moving.** A simple hand-fed shaper and a good file and scraper are an alternative to a milling machine for flats.

---

## §P4.8 — Worked example: a winter morning in a central-Alberta machine shop (−28 °C)

A village shop runs a treadle lathe, a drill press and a charcoal forge in a log building heated by a masonry stove. It is −28 °C outdoors; indoors the stove keeps the air at ≈ +8 °C but the far corner is below freezing.

1. **Thermal growth check.** Steel grows 0.0117 mm per 100 mm per 10 °C (P3 §P3.2). A 1,000 mm lathe bed that is 10 °C warmer at the headstock end than at the tailstock end differs in length by 0.0117 × 10 × 1 = **0.117 mm** between sides; enough to put a taper on a long bar. **Plan:** do precision cuts after the shop has been steady for an hour, not just after lighting the stove; measure the finished work at room temperature.
2. **Oils.** Tallow is stiff at −20 °C. Warm the oil can on the stove (not near an open flame); use the thin lubricant mixture from P3 §P3.2 on exposed ways.
3. **Grindstone.** Drain the trough every evening; dry the stone overnight. A stone that froze wet is **suspect** (§P4.2 item 1); do the ring test again before use.
4. **Quench tank.** Quenching oil gets thick; warm it to 40–60 °C (M line 558) in a bath of hot water, not by direct flame. If using brine, **a 10 % salt solution freezes at about −6 °C and the eutectic (23 % salt) at about −21 °C [GEN]**, so a brine tank must live **inside, above freezing**.
5. **Cold metal.** Mild steel and especially phosphoric iron lose toughness at these temperatures (P3 §P3.2). **Do not hammer cold, thin, notched or tool-edge stock below about −10 °C; let it warm first.** Chains, hooks and axles made of such iron should not be proof-loaded outdoors in deep cold.
6. **Bringing tools in.** A micrometer carried in from outdoors fogs and rusts; leave it wrapped in its cloth for an hour.
7. **Outcome record (use §P4.9 log):** time, indoor and outdoor temperature, what was made, what broke.

**Trouble table for cold-weather shop work [UNCERTAIN, verify by shop experience]:**

| Symptom | Likely cause | Fix |
|---|---|---|
| Lathe seizes or squeals at start | Thick oil or frozen grease in the bearings | Warm the headstock and oil; turn by hand first |
| Taper on a long bar that wasn't there yesterday | Uneven shop temperature | Wait for an even temperature; re-measure |
| Cracked casting or tool | Cold, brittle iron; quench too cold | Warm the work; avoid thin sections; temper promptly |
| Frost in the mould | Sand stored outdoors | Store sand indoors; dry moulds slowly (no water to molten metal) |
| Belt slipping or cracking | Stiff leather | Dress with neat's-foot oil; keep belts indoors |
| Furnace lining cracks and spalls | Freeze–thaw of damp clay | Slow-dry linings in warm season; shelter furnace |
| Water frozen in cooling lines or quench tank | Tank outdoors or unheated | Move inside; drain; add salt where safe |

---

## §P4.9 — Fillable planners and registers (copy into the shop book; two copies, two buildings)

### P4.9.1 Machine register

| ID | Machine | Source (salvaged / built) | Date in service | Drive | Max stock size | Known faults | Last overhaul | Allowed jobs | Not allowed |
|---|---|---|---|---|---|---|---|---|---|
| M-01 | | | | | | | | | |
| M-02 | | | | | | | | | |
| M-03 | | | | | | | | | |

### P4.9.2 Steel and stock inventory (spark/file-test identified; see P2 field tests)

| Lot | Description (bar, plate, tube; Ø or W × T) | Length / weight | Source | Test result (spark, file, bend) | Probable class (mild / medium / high carbon / cast / wrought) | Stored where | Use first for |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### P4.9.3 Cutter and tool register (extends the cutter register of P3 §P3.6)

| No. | Type (drill / tap / reamer / lathe tool / file) | Size | Steel | Hardness bar (P2 ladder) | Made / found date | Sharpenings | Notes |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

### P4.9.4 Shop day log

Date ____ Outdoor °C ____ Indoor °C ____ Workers ____ Apprentices (age) ____
Jobs started: ________ Jobs finished: ________ Charcoal used (kg): ____ Iron cast (kg): ____
Scrap/rejects (what, why): ________ Injuries / near misses: ________ Guards checked? Y / N
Grindstone checked (ring, rpm, guard)? Y / N Boiler (if any) pressure/log signed? Y / N
Signed (foreman): ________ Witness: ________

### P4.9.5 Apprentice skill sign-off (suggested sequence; sign when demonstrated, not when told)

| Skill | Demonstrated (date) | Signed by | Notes |
|---|---|---|---|
| Safe use of file, hacksaw, vice | | | |
| Spark test, file test, bend test of unknown steel | | | |
| Marking out, centre-punching, drilling (clamped) | | | |
| Grinding a lathe tool (with guard and goggles) | | | |
| Facing and turning mild steel to ±0.1 mm | | | |
| Cutting an M8 thread (tap and die) | | | |
| Reading a micrometer / vernier correctly | | | |
| Starting and stopping a lathe safely, belt guard in place | | | |
| Pouring a small aluminium or bronze casting (dry mould, preheated ladle) | | | |
| Hardening and tempering a chisel | | | |
| First aid for burns and cuts (Vol 1 Ch 4) | | | |

---

## §P4.10 — Shop-made hand wire-drawing plate and wire sizes (civilian: nails, fence wire, snares-for-fish excluded, springs, needles)

Wire is needed for fencing, springs, nails and needles. A **draw plate** is a hard steel plate with a row of tapering holes.

1. **Plate:** 5–6 mm thick, tool steel or file steel, hardened and tempered to a **dark straw (≈ 250 °C)**; **drill** a series of holes about 0.2–0.5 mm apart in diameter, each opened to a **taper (≈ 10–15° half-angle in the entry, short parallel land of ≈ 1 mm)**, finished with a reamer or a hardened taper pin and polished with fine abrasive.
2. **Wire:** anneal (heat to dull red, cool slowly), file one end to a taper, push it through the hole, grip it with pliers or tongs, and **draw steadily** (the wire gets longer and harder; a pull of several hundred newtons for 3–4 mm iron wire is plausible **[UNCERTAIN]**).
3. **Lubricate** with soap, tallow or beeswax. **Anneal after each 20–30 % reduction in area** or the wire cracks.
4. **Safety:** the plate is bolted to a bench or post; **a draw bench with a windlass or lever** is safer than hand-pulling a stuck wire. A wire that breaks may whip: **eye protection**.

**Wire-gauge conversion (reference):** area ∝ d². Reducing 4.0 mm to 3.0 mm wire removes 1 − (3/4)² = 44 % of the area; do it in **two draws** with an anneal in between.

---

## §P4.11 — Heritage and sourcing notes for central Alberta (steel, iron and fuel)

1. **Salvage first.** The first iron and steel in the first years is **salvaged**: leaf springs and coil springs (spring steel, ≈ 0.5–0.9 % C), farm-machinery shafts (medium carbon), files (≈ 1.0–1.2 % C), railway track, rebar (mild, variable), and wheel rims. Identify by file and spark tests before use (P2 field tests). **Never forge hot stock of unknown coating** (galvanised, plated) without first removing the coating outdoors with a file or fire in open air and upwind.
2. **Ore** is a long-term resource: bog iron, siderite concretions in river valleys, and ironstone are in M lines 1300–1305 and Vol 9 Ch 1; **charcoal quality** matters: aspen is soft and crumbles, hardwoods (birch) and spruce/tamarack lump better (M line 1305). Plant coppice early.
3. **Limestone and fireclay** are limited on the plains; see M line 1302 and Vol 4 Ch 3.
4. **Gear and bearing metal:** bronze (copper + tin) and brass (copper + zinc) come from salvage first (plumbing, wiring); **tin is scarce** (P2: 100 g of tin coats about 1 m² of sheet **[CHECK]**).
5. **Skills:** a small steel and machine shop needs 4–6 trained people (smith, founder, machinist, patternmaker, toolmaker, apprentices) and decades of recorded practice (Vol 7 Ch 6; Vol 8 Ch 4 for community labour).

---

## §P4.12 — Open items after pass 4 and verification status

**Still open (carry forward to pass 5):**
1. To-scale **paper drawings** (not just text diagrams) and a measured **tolerance book**.
2. **Field measurement of every [CHECK] value** (tests 1–18) — only the shop can do this.
3. **An actual independent reviewer** for the 24-item safety claim register (P3 §P3.16.2); this addendum updates S1 (grindstone → 6 m/s only), S7 (lead pointer → Vol 3 Ch 2) and the boiler pressure (→ ≤ 100 kPa).
4. **Merged, typeset chapter** (main + P2 + P3 + P4 merged in one file, with the §P4.2 item 1 grindstone rule inserted at Part 0 and Part 6.5).
5. Shaper/planer and cylindrical grinder construction beyond the outlines in §P4.7; rolling-mill build; relieved gear form cutters; salvaged bearing repair beyond inspection (§P4.6).
6. **[VERIFY]** items from §P4.1: Vol 4 Ch 6 borate source; Vol 2 Ch 6 coppice detail; lead pointers in Vol 3.

**Verification list (task item e).** Bleach and chlorine doses, canning times at 650–1,000 m, cure ratios, magnetic declination, ice thickness, selenium/copper advice for Alberta forage, and varroa control **do not appear in this chapter**; nothing was checked online in this pass. Figures in this chapter that are tagged [CHECK], [UNCERTAIN], [GEN] or [VERIFY] remain tagged: they are shop-measurement or reference items, not fixed by this pass. Arithmetic re-checks done by script in this pass: grindstone rpm (0.4 m × π × 285 / 60 = 5.97 m/s), drill-press rpm table, shaper cutting speed (7.5 m/min), thermal-growth example (0.117 mm per metre per 10 °C), brine freezing points (general chemistry values, [GEN]).

*End of pass-4 addendum.*
