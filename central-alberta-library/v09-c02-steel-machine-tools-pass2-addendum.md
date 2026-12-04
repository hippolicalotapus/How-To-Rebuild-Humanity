# Volume 9, Chapter 2 — Steel, Machine Tools & Precision Manufacturing
## REVISION PASS 2 (addendum — read together with `book/v09-c02-steel-machine-tools.md`)

*How To Rebuild Humanity — private edition. This addendum follows the same pattern as the Vol 8 Ch 6 pass-3 and Vol 9 Ch 3 pass-2 addenda: the main file (Pass 1 + Revision pass 1, about 25,000 words) is left untouched so nothing is lost or re-typed wrongly, and **everything below overrides the main file wherever the two disagree**. Merge at the next typeset. Nothing was cut. Section numbers are **§P2.1 – §P2.22**; "R-numbers" (R1–R25) are the Revision-pass-1 sections of the main file.*

*Uncertainty flags are **[CHECK]**: textbook or historical values you must confirm on your own furnace, clay, ore and steel. Where this pass re-derived a figure by arithmetic, it says so.*

> **What this pass does.** (1) Re-checks every number in the main file that can be checked by arithmetic and fixes the ones that were wrong or internally inconsistent (§P2.1). (2) Adds the things the main file said it still lacked (R25): vernier and micrometer construction, gauge blocks, a lever indicator, an involute gear template, sheet-metal work, worm gears, screw jacks, ratchets and clutches, a hardness ladder, a starter inventory for the tool-and-gauge room, bellows/blast measurement. (3) Fills gaps found on re-reading: **impurities (sulphur, phosphorus)**, **cone pulleys and back gear** (the lathe in Part 6.2 had no way to run slowly), **work-holding and lathe tooling** (chucks, mandrels, centres, tapers), **cutting power budgets**, **dividing-head tables**, and a **field-test plan** for the **[CHECK]** values.

> **Scope reminder.** Tools, machines, farm and workshop hardware only. No firearm, ordnance, explosive or pathogen work is covered anywhere in this chapter or this addendum.

---

## §P2.1 — Corrections log (Revision pass 2)

| # | Where (main file) | Problem found | Correction |
|---|---|---|---|
| 1 | **Part 2.3**, "Fuel reality" | "1–3 t charcoal needs 5–15 t of wood" does not follow from the stated 15–25 % yield. 1 t charcoal at 25 % yield = **4 t** wood; 3 t charcoal at 15 % yield = **20 t** wood. | Read as **4–20 t of dry wood per tonne of iron** (central estimate ≈ 8–10 t). Plan woodlots on the central figure and expect the high one in the first campaign. |
| 2 | **R4.5**, charge "round" for a "3 t/week" furnace | A round of 40 kg roasted ore yields about 16–20 kg iron (ore ≈ 40–50 % Fe, ≈ 90 % recovery). 3 t/week = 18 kg/h, so you need **about one round per hour**, not "every 20–30 min" (which would be a 6–9 t/week furnace needing roughly three times the air in R4.3). | One round **per hour** for the 3 t/week example. Residence time check: one round ≈ 0.2 m³ of burden (30 kg charcoal ≈ 0.15 m³ at ≈ 200 kg/m³, plus ore and flux ≈ 0.05 m³); a ≈ 4.5 m³ stack holds ≈ 22 rounds ≈ **≈ 22 h** from top to tuyere — which is the right order for a charcoal furnace **[CHECK]**. |
| 3 | **Part 3.6** and **R5.1**, cupola blast "8–12 m³/min" | Burning charcoal for 100 kg/h of iron needs far less air than that (§P2.4: ≈ 3–4 m³/min). 8–12 m³/min is a *coke*-cupola figure for several hundred kg/h. Too much blast on a charcoal bed burns the bed away, oxidises the iron (white, brittle, "dead" metal, black slag) and blows sparks from the charge door. | **3–6 m³/min** for the 45 cm charcoal cupola (§P2.4). Start at the low end. |
| 4 | **R3.2**, "one stroke per second … 12 m³/min" then "adequate" | The need is 1–2 m³/min; real bellows lose about half of the swept volume. One stroke per second would be about six times too much. | One stroke every **3–4 s** (double-acting, 0.2 m³ swept per stroke, ≈ 50 % delivered) gives ≈ 1.5–2 m³/min. Two workers alternating is for **stamina**, not need. |
| 5 | **R13.1 / R13.2**, spring formulas | (a) The **Wahl factor** is not "≈ 1.1–1.3 for all springs": it depends on spring index C = D/d (table in §P2.8). For the worked example (C = 8) it is **1.18**, not 1.1. Corrected stress ≈ **289 MPa**, not 270; corrected "maximum safe deflection at 450 MPa" ≈ **15.5 mm**, not 17 mm. (b) The "free length" formula was garbled. | Use §P2.8. Free length = solid height **(n + 2) d** (closed, ground ends) + working deflection + **10–15 %** of the deflection as clearance. Spring rate (4.8 N/mm) was right. |
| 6 | **R15.1**, babbitt "melts ≈ 240 °C" | 240 °C is where the alloy *starts* to melt (solidus). It is fully liquid only at **≈ 350–370 °C** and is poured at **≈ 420–450 °C** **[CHECK]**. Pouring at 250 °C gives a misrun. | Pour 420–450 °C (dull cherry glow *not* visible in daylight; a dry pine splinter dipped in the melt scorches brown in seconds). |
| 7 | **R17**, case-hardening rate | "≈ 0.2 mm per hour" understates the early rate and ignores that case growth goes roughly with the **square root of time**. Harris's rule for pack carburizing near 925 °C: **case depth ≈ 0.64 mm × √(hours at heat)** (1 h ≈ 0.64 mm; 4 h ≈ 1.3 mm). Real village packs (charcoal + bone) are slower, so treat this as a **ceiling**, and note the box takes 1–2 h to soak through before the clock starts. | Use §P2.7 table; the old "2–4 h for 0.5–0.8 mm" remains a safe estimate. |
| 8 | **R14**, grindstone speed | 15 m/s is a reasonable ceiling for a *good, ring-tested, known* natural sandstone. A salvaged or unknown wheel could be weaker. | For unknown stones use **10–12 m/s** (rpm for 40 cm: ≈ 480–570). See §P2.19. |
| 9 | **R19**, coal and ironstone | The note "foothills coals can be coking" is right but could mislead: **plains coals (Drumheller, Edmonton–Wabamun) are sub-bituminous/lignite and do not make coke.** And the Peace River/Clear Hills oolitic ironstones are a *low-grade, high-phosphorus* ore type **[CHECK]**. | See §P2.2 on phosphorus (cold-short iron) and *Vol 9 Ch 1* for coal ranks. |
| 10 | **Part 6.4**, "a plain plate with 60 holes lets you divide by 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60" | True for **direct** indexing only. With the 40:1 worm head the same 60-hole circle divides **every N that divides 2,400** (table in §P2.12), a much longer list. | §P2.12. |
| 11 | **Part 6.2**, cone pulley "80/160/320/640 rpm" | No pulley diameters were given, the flat-belt length does not stay equal from step to step, and a 4-step cone alone cannot cut slowly or take heavy cuts: **no back gear** was described. | §P2.5. |
| 12 | **R3.4 vs Part 2.2** | "hot-short" and "red-short" were used as if different. They are **the same defect** (cracking when worked hot). | §P2.2 gives one vocabulary: *hot-short = red-short* (sulphur), *cold-short* (phosphorus). |
| 13 | **R10.2**, 20 TPI on a 3 mm leadscrew "21:50, 0.8 % error" | Better ratios exist with ordinary tooth counts. | Table in §P2.13: e.g. 20 TPI → **36 : 85** (error 0.05 %); full table in §P2.13. |
| 14 | **R2.3**, "carbon vs time" | No theoretical check was given. Done in §P2.3 from diffusion arithmetic. The old statements (4–5 days for a 8 mm bar at ≈ 1,000 °C) **hold up**. | §P2.3. |

**Arithmetic re-checks that passed in this pass:** pulley casting weights (rim 2.1 kg, hub 0.64 kg, spokes 0.25 kg); bellows swept volume (0.2 m³); air per kg carbon (4.45 m³ to CO); blast-furnace air table; M10 thread geometry (0.92 mm external depth, 8.16 mm minor, 8.38 mm tap hole); every row of the R10.2 change-gear table; module-3 gear example including chordal thickness (4.706 mm, 4.711 mm) and chordal addendum (3.109, 3.036 mm); grindstone rpm table; bearing pressure example (0.5 MPa); fit table clearances/interferences; seconds pendulum (0.993 m); thermal growth (0.0117 mm per 100 mm per 10 °C); cementation bar mass (1.56 kg per 8×25×1000 mm bar).

---

## §P2.2 — Impurities: sulphur, phosphorus, silicon, manganese (what makes bad iron)

The main file talks about carbon almost alone. In practice most "mystery failures" come from **two impurities** and a handful of tests find them.

| Impurity | Where it comes from | Effect | How it shows | What to do |
|---|---|---|---|---|
| **Sulphur (S)** | Pyrite ("fool's gold", brassy specks) in ore; **coal and coke** (0.5–1 % S in many coals); some bog ores | **Hot-short = red-short**: iron cracks and crumbles under the hammer at orange/red heat, though it may be tough cold | Edge cracking when drawn out at a bright heat; "rotten" red-hot fracture. Smell of sulphur when ore is roasted. | Roast ore thoroughly (drives off S as gas); use **charcoal**, not coal, for smelting and forge fires; use plenty of limestone flux; manganese (from some ores, or spiegel-type pig) counteracts S. Forge *lower* (dull orange). |
| **Phosphorus (P)** | Many bog ores (vivianite — blue-stained earth), oolitic ironstones, bone-rich slags, scrap that has been bone-case-hardened | **Cold-short**: tough when hot, **brittle and snappy when cold**, especially under shock; bad above ≈ 0.2 % P | Bar breaks short with *bright, large crystalline* grain when bent cold or hit on a corner. Nails and thin bars snap. | Cannot be removed in a bloomery and only partly in a finery with strongly oxidising slag. **Do not use for**: tools, chains, hooks, axles, springs, wheel tyres, lifting gear, bolts under shock. **Do use for**: thin, fluid, intricate **castings** (stoves, grates, pots, ornaments) — phosphorus makes cast iron very runny; and farm hardware where shock is low. |
| **Silicon (Si)** | Sand in ore and lining; reduced at high furnace temperature | In cast iron: **makes it grey** (soft, machinable). Too little → white (hard, brittle). In steel: stiffens | Grey iron: dark fracture with graphite; white iron: bright silvery fracture, file skates | For machine castings want **grey** iron: ≈ 2–3 % Si; get it by a hot cupola, slow cooling, and adding clean grey scrap, never white pig. |
| **Manganese (Mn)** | Some ores; ferro-manganese would be a luxury | Offsets sulphur; toughens | — | If a local ore carries Mn (black/brown staining, "wad"), note it: it can rescue a sulphury melt. |
| **Copper / tin from scrap** | Mixed scrap, brass fittings, solder | Red-short; weakens | Cracking in forging | Sort scrap by spark and magnet; never melt brass fittings into steel charges. |

**Quick bar tests for a new batch (do all three and write the result in the shop log):**

| Test | Procedure | Result → meaning |
|---|---|---|
| **Hot bend** | Heat a 10 mm bar to **bright orange**, bend 180° over the anvil edge. | Cracks on the outside of the bend → **hot-short (sulphur)**. |
| **Cold bend** | Bend a 10 mm bar **cold** 90° over a rounded anvil edge; then try to bend it back. | Snaps short with bright crystals → **cold-short (phosphorus)**. Fibrous tearing bar = good wrought iron. |
| **Nick and break** | File a notch halfway through, clamp in the vice with the notch at the jaw, strike sharply. | Clean fibrous grey = good wrought iron; **bright crystalline** = phosphoric or burnt; **fine silver grain** = steel; **dark grey with flakes** = grey cast iron. |

**Why crucible steel tolerates a dirty fuel.** A sealed crucible keeps coke gases away from the metal, so crucible melting with coke does not add sulphur from the fuel; **a cupola does**, because fuel and iron touch. Cupola iron melted over coke picks up ≈ 0.05–0.1 % S **[CHECK]**: usually tolerable in castings, never in forging iron. Charcoal-melted iron picks up almost none.

**Alberta note.** Bog ores of the muskeg and lowlands are often phosphoric **[CHECK]**; so are the Clear Hills ironstones. Plan to use them first for **castings and general farm hardware**, make **tools and springs from scrap steel, cementation stock or any low-P local ore you find**, and test every ore with the cold-bend test before committing a campaign.

---

## §P2.3 — Cementation: theory check and a time–temperature table

**Why it matters.** Pass 1 and R2 gave 5–10 days from experience of historic practice. A diffusion check shows whether the numbers are plausible and lets you plan for other bar thicknesses.

Carbon moves into austenitic iron by diffusion. For a bar of thickness *t* carburised from both faces, the carbon is roughly uniform to the core when **√(D·time) ≈ t/4** (half-thickness divided by two). The diffusion coefficient of carbon in austenite is about **D = 2.3×10⁻⁵ · exp(−148,000 / RT) m²/s** (R = 8.314 J/mol·K) **[CHECK]**, which gives:

| Temp (°C) | D (m²/s) | Time to near-uniform carbon, 6 mm bar | 8 mm bar | 12 mm bar |
|---|---|---|---|---|
| 900 | 5.9×10⁻¹² | ≈ 106 h (4.4 d) | ≈ 188 h (7.8 d) | ≈ 423 h (17.6 d) |
| 950 | 1.1×10⁻¹¹ | ≈ 57 h (2.4 d) | ≈ 101 h (4.2 d) | ≈ 227 h (9.5 d) |
| 1,000 | 1.9×10⁻¹¹ | ≈ 32 h (1.3 d) | ≈ 57 h (2.4 d) | ≈ 128 h (5.3 d) |
| 1,050 | 3.3×10⁻¹¹ | ≈ 19 h (0.8 d) | ≈ 34 h (1.4 d) | ≈ 76 h (3.2 d) |

**What the table tells you**

1. **Thickness enters as the square.** Doubling the bar thickness quadruples the time. Forging stock down to **6 mm** instead of 12 mm cuts the soak by four.
2. **Temperature matters more than time**: going from 950 → 1,000 °C cuts the time by about 40 %; "every 50 °C hotter roughly halves the time" in R2.3 is a fair rule between 900 and 1,000 °C.
3. **Theory is a minimum.** A real box must heat through (add 12–24 h), leaks and uneven heat slow it, and charcoal supplies carbon less aggressively than idealised gas. **Add 50–100 %.** That lands on the 5–10 day range in the main file, which is why that range holds.
4. **Do not exceed ~1,050 °C**: bars sag, weld to each other and to the box, and the structure coarsens.
5. **Skin vs core:** stopping early gives *case steel* (hard skin, soft core) which is still valuable for wear parts (R17 covers the same effect more cheaply for finished parts).

**Test-bar log (add to the R2.2 firing schedule):** `Day | hours at heat | test bar drawn | fracture (R2.3 chart) | spark test | verdict`.

---

## §P2.4 — Blast: pressure, flow, nozzle sizing and a water-gauge you can build

Pass 1 gave blast *volumes* but no way to **measure** them. Without that, a furnace is run by guesswork. Two cheap instruments fix it.

### P2.4.1 Water-column pressure gauge (U-tube)

**Build.** A clear flexible tube (aquarium air line, medical tubing, a salvaged clear hose; if none, a glass tube bent in a flame — *Vol 4 Ch 3*) bent into a U and fixed to a board beside a ruler; fill half way with water coloured with soot or ink. One leg is open to the air, the other is connected through a small **side stub (3–6 mm bore)** to the **wind box or blowpipe close to the tuyere**.

**Reading.** **Pressure (Pa) = 9.81 × height difference in mm of water.** (200 mm → 1.96 kPa; 500 mm → 4.9 kPa; 1,000 mm → 9.8 kPa.) A 1.2 m board reads up to about 6 kPa.

**Cautions.** (1) Water in the tube blows into the furnace line if the pressure exceeds the board — start with the bellows gentle, and put a small **trap bottle** in the line. (2) **Never use mercury.** (3) Read with the bellows running and the tuyere open.

### P2.4.2 Flow from pressure and nozzle size

Air leaves a tuyere nozzle at velocity v = √(2ΔP/ρ), ρ = 1.2 kg/m³. With a discharge coefficient **Cd ≈ 0.65** for a plain clay or iron nozzle **[CHECK]**:

| ΔP (Pa) | ≈ mm water | Jet speed (m/s) | 30 mm nozzle (m³/min) | 40 mm | 50 mm | 60 mm |
|---|---|---|---|---|---|---|
| 500 | 51 | 29 | 0.8 | 1.4 | 2.2 | 3.2 |
| 1,000 | 102 | 41 | 1.1 | 2.0 | 3.1 | 4.5 |
| 2,000 | 204 | 58 | 1.6 | 2.8 | 4.4 | 6.4 |
| 5,000 | 510 | 91 | 2.5 | 4.5 | 7.0 | 10.1 |
| 10,000 | 1,019 | 129 | 3.6 | 6.3 | 9.9 | 14.2 |

**Use:** read ΔP off the gauge, pick the nozzle diameter from the table, and you know the flow. Check that the number is not above what the fuel can use: **air needed ≈ 4.45 m³ per kg of carbon burnt to CO** (blast furnace, bloomery), **≈ 8.9 m³ per kg of carbon burnt to CO₂** (cupola, open hearth, forge).

**Rules of thumb** (all **[CHECK]**; bloomery/forge/cupola pressures are lower than furnace-stack pressures because there is less burden on top of the tuyere):

| Furnace | Typical wind-box pressure | Nozzle |
|---|---|---|
| Smith's forge | 0.5–1.5 kPa (50–150 mm water) | 20–30 mm |
| Bloomery | 1–3 kPa | 25–40 mm per tuyere |
| Crucible pot furnace | 2–4 kPa (coke needs more) | 40–60 mm |
| Cupola, 45 cm, charcoal | 1.5–3 kPa | 3 × 50 mm |
| Small blast furnace | 5–20 kPa (high end only for large, tall stacks) | 50–80 mm, 1–2 tuyeres |

### P2.4.3 Regulating the blast: dead-weight bellows pressure

A weighted bellows regulator delivers pressure **p = W·9.81 / A**. A top board of 0.3 m² loaded with 90 kg gives 2.9 kPa. A 1 m × 0.5 m board (0.5 m²) would need 100 kg for 2 kPa. If the working pressure is higher than the weights can reasonably supply (blast furnace, 5–20 kPa), the bellows must be **driven by the water wheel's cams and levers, not merely weighted** (*Vol 5 Ch 1*), and the regulator is replaced by a **wind chest (bag or double-bellows pair)** to smooth the pulses.

### P2.4.4 Cupola blast correction (supersedes Part 3.6 and R5.1)

Charcoal at about 1 kg per 3 kg of iron (R5.2) means 100 kg/h of iron burns ≈ 33 kg/h of charcoal ≈ 28 kg/h of carbon. At about 6–8 m³ of air per kg of carbon (mixed CO/CO₂ in a cupola), that is **170–230 m³/h ≈ 3–4 m³/min**. Allow headroom: **3–6 m³/min** for the 45 cm charcoal cupola. At 2 kPa that is about a **50 mm × 3 nozzles** arrangement (the table above gives ≈ 4.4 m³/min through one 50 mm nozzle, so three nozzles would be too much — use **three 30 mm** nozzles, ≈ 1.6 × 3 ≈ 4.8 m³/min, or drop the pressure).

**Symptoms of too much blast:** flame and sparks from the charge door; the bed burns down in 20–30 minutes; slag black, thick, rich in iron; tapped iron dull, thick, white-fracture castings. **Too little:** iron does not appear in 45 min; slag stiff; tap hole freezes. **Fix by changing one thing per heat and logging it.**

---

## §P2.5 — Cone pulleys, back gear and a cutting-power budget (completes Part 6.2)

### P2.5.1 Design a 4-step cone pair that keeps the belt tight

For an open flat belt the length is **L = 2C + π(D + d)/2 + (D − d)²/(4C)** (C = centre distance, D and d = the two pulley diameters at that step). To keep L equal at every step, the *sum* D + d must be a little **larger on the extreme steps** (where D and d differ most). The correction is **(D − d)² / (2πC)**.

**Worked design:** countershaft 200 rpm; spindle speeds 80 / 125 / 200 / 320 rpm (step ratio ≈ 1.6, so each speed is 1.6 × the one below); centre distance C = 500 mm.

| Step | Speed (rpm) | r = D_counter ÷ D_spindle | Sum D + d (mm) | Countershaft cone D (mm) | Spindle cone d (mm) |
|---|---|---|---|---|---|
| 1 (slow) | 80 | 0.40 | 243.4 | 69.5 | 173.9 |
| 2 | 125 | 0.625 | 241.0 | 92.7 | 148.3 |
| 3 | 200 | 1.00 | 240.0 | 120.0 | 120.0 |
| 4 (fast) | 320 | 1.60 | 241.0 | 148.3 | 92.7 |

The **countershaft cone is the mirror image** of the spindle cone. Maximum spindle cone diameter 174 mm fits a lathe with centre height ≥ 100 mm. Make each step **crowned** (≈ 1 mm higher at the middle of a 50 mm step) so the belt tracks, and **polish** the faces.

*Speeds higher than 320 rpm* (the old 640 rpm step) need a faster countershaft or a smaller range; for brass and aluminium turning of small diameters, run the line shaft faster instead of making the cone steeper.

### P2.5.2 Back gear (the slow-speed, heavy-cut gear train)

A back gear is a two-stage reduction that lets the cone pulley turn **freely** on the spindle while the spindle is driven through gears at a much lower speed with much greater torque.

**Design (6 : 1, module 2):** both gear pairs must have **the same centre distance** (the back shaft sits behind the spindle), so choose tooth counts with **equal sums**:

| Pair | Teeth (driver : driven) | Pitch dia. (mm) | Ratio | Centre distance |
|---|---|---|---|---|
| 1: pinion on cone pulley → gear on back shaft | 24 : 72 | 48 : 144 | 3 : 1 | **96 mm** |
| 2: pinion on back shaft → bull gear on spindle | 32 : 64 | 64 : 128 | 2 : 1 | **96 mm** |

Total 6 : 1. Resulting speeds with the cone pair above: **13 / 21 / 33 / 53 rpm** (80, 125, 200, 320 ÷ 6).

**Engagement:** the **bull gear is pinned to the spindle**; the **cone pulley runs loose on the spindle** with the 24-tooth pinion attached to it. A **locking pin** through the cone into the bull gear gives direct drive; withdraw the pin and swing the **back shaft eccentric** into mesh for geared drive. The eccentric lets you set backlash by trial: gears should have **0.1–0.2 mm** of backlash. **Stop the lathe before changing.** Never lock the pin *and* mesh the gears together.

**Use the back gear for:** facing and turning above ≈ 50 mm diameter, threading (slow, easy to stop), knurling, boring, parting off, anything that chatters at higher speed. Rim speed at 53 rpm on a 90 mm bar = 15 m/min (R11 mild-steel value); on 13 rpm you can cut a 100 mm bar at 4 m/min, suitable for threading and heavy roughing.

### P2.5.3 Power budget — how much can a treadle or a water wheel cut?

Metal-removal rate **MRR (cm³/min) = V × f × d**, with V in m/min, feed f in mm/rev and depth d in mm (the unit conversions cancel exactly). Check: 12 m/min × 0.2 mm × 1.5 mm = **3.6 cm³/min**.

**Specific cutting power** (watts per cm³/min, sharp carbon-steel tools, **[CHECK]**; dull tools need 30–100 % more):

| Material | W per cm³/min |
|---|---|
| Aluminium | ≈ 14 |
| Brass / bronze | ≈ 18–25 |
| Cast iron | ≈ 27 |
| Mild steel | ≈ 45 |
| Tool steel (annealed) | ≈ 55–70 |

Add **50 % losses** (belts, bearings, friction) to get power at the source.

| Cut (mild steel) | V, f, d | MRR | Cutting power | At the source |
|---|---|---|---|---|
| Finishing | 15, 0.08, 0.2 | 0.24 cm³/min | 11 W | ≈ 20 W |
| Light roughing | 12, 0.2, 1.5 | 3.6 | 164 W | ≈ 330 W (0.45 hp) |
| Heavy roughing | 12, 0.3, 3 | 10.8 | 490 W | ≈ 740 W (1 hp) |

**A person gives about 75 W sustained** (0.1 hp). A **treadle lathe** therefore does light finishing and small parts only (~0.25 cm³/min of mild steel). A **small water wheel** of 1–2 kW can carry a whole line-shaft shop; a heavy roughing cut on a 100 mm bar uses most of one hp. **If the belt slips or the wheel slows, reduce depth first, then feed, then speed.**

---

## §P2.6 — Work-holding and lathe tooling (missing from Pass 1)

### P2.6.1 Centres, tapers and mandrels

- **Centres:** hardened-steel cones with a **60° included angle**, matching **centre holes** drilled in the work ends. A **centre drill** (a short combined drill and 60° countersink) makes the hole; lubricate it with grease or tallow. **A live (rotating) centre** is better in the tailstock for fast work; a **dead centre** must be oiled and its tip kept soft enough not to crack, hard enough not to wear (hardened, tempered to blue).
- **Morse-type self-holding tapers (about 1 : 20)** hold centres and drill chucks in the spindle and tailstock by friction: *Morse No. 1 ≈ 12.065 mm at the gauge line, No. 2 ≈ 17.780 mm, No. 3 ≈ 23.825 mm* **[CHECK]**; taper about **1 : 20 (≈ 2.9° included)**. If you make your own, choose a single taper (1 : 20, 1 : 16 or 1 : 12) and **copy it exactly** between spindle, centres, drills and chucks. **Prove a taper** by smearing the plug with marking compound and turning it in the socket: a good fit rubs off ≥ 70 % of the compound along its whole length.
- **Mandrel:** a hardened, ground steel bar with a **very slight taper** (≈ 0.05 mm over 100 mm), centred, on which a bored part is pressed to be turned true. Press it in until it grips; the bore is then concentric with the outside once turned.
- **Offsetting the tailstock to turn a taper:** **offset = (total length of work × taper per unit length) ÷ 2**; e.g. a full-length **1 : 20** taper on a 200 mm bar: 200 × (1/20) ÷ 2 = **5 mm**. Offset the tailstock *sideways* by that amount; check the first cut with a gauge.

### P2.6.2 Chucks and faceplates

| Holder | How to make it | Use |
|---|---|---|
| **Lathe dog and driving plate** | Forged "C" clamp with a tail; driving plate with a slot | Work between centres |
| **Faceplate** | Cast-iron disc, flat-faced, threaded or tapered onto the spindle nose, with slots and tapped holes | Large or odd work held by bolts and clamps |
| **4-jaw independent chuck** | Cast disc with four radial slots and four jaw screws (square-threaded, 8–10 mm); scribed concentric rings help centre | Square, odd and bored work. The **first** chuck you can build; **scroll** (3-jaw) chucks need a scroll cut with a hob — wait for Mk 3. |
| **Collets** | Split steel sleeves taper-seated in the spindle bore and drawn in by a **draw tube/nut** | Fast, accurate for small round stock; make one per diameter in 1 % C steel, harden, **temper to blue** |
| **Steady rest** | A ring with three adjustable bronze-tipped fingers bolted to the bed | Long slender work |
| **Follower rest** | A rest that follows the tool on the saddle | Thin bars while turning |
| **Boring bar** | A stiff steel bar with a clamped cutter, stout as possible, held in the tool post or between centres | Boring holes true; **a boring bar's stiffness is by its *diameter cubed*** — bigger is far better |

### P2.6.3 Lathe tools, shapes and common sharpening

| Tool | Shape (carbon steel) | Notes |
|---|---|---|
| **Roughing** | Straight with a small nose radius (1 mm) | Takes the deepest cuts |
| **Finishing** | Broad flat nose or large radius | Fine feed; hone the edge |
| **Facing** | Left-hand side-cutting | Cut from centre outward on small work |
| **Parting (cut-off)** | Narrow blade, ≈ 2–3 mm wide, relieved on both sides, edge on centre height | **Run slow, oil, feed steadily, support the work from the tailstock side** — the commonest tool breakage |
| **Threading** | 60° point, ground with a template; zero rake for a clean thread | R10 |
| **Boring** | Small-radius point on a bar | Clearance angle must not exceed the hole radius or the heel rubs |
| **Round-nose** | Ball-ended | Radii and grooves |

**Set the tool exactly on centre height** (tip level with the centre point): above centre → rubs and chatters; below centre → digs in and may climb. Check by bringing the tip to a centre in the tailstock. **Keep the tool overhang as short as possible.**

### P2.6.4 Knurling, reaming and boring in the lathe

- **Knurling:** two hardened steel wheels with fine straight or diamond ridges, pressed into the work while it turns slowly (≈ 20–40 rpm) with oil. Used for handles and nuts.
- **Reaming** (from the tailstock): drill 0.2–0.5 mm under, ream with a 4–8 fluted straight reamer at **half the drilling speed with plenty of oil, never reversing** the reamer; this gives round holes to ±0.01–0.02 mm.
- **Boring** gives a better axis than drilling; bore, then ream. **Measure with the inside calipers or a go/no-go plug.**

---

## §P2.7 — Case hardening: depth table and quench schedule (supplements R17)

**Harris's relation** for pack carburizing at about 925 °C: **case depth ≈ 0.64 mm × √(hours)** (maximum; village packs are slower — use 60–70 % of this as a plan) **[CHECK]**:

| Hours at 925 °C (after soak) | Ceiling (mm) | Planning value (mm) | For |
|---|---|---|---|
| 1 | 0.64 | 0.4 | Thin pins, small gear teeth |
| 2 | 0.90 | 0.6 | General gears, cam followers |
| 4 | 1.27 | 0.8–0.9 | Pins, shafts under load |
| 6 | 1.56 | 1.0–1.1 | Heavy wear parts |
| 8 | 1.80 | 1.2 | Rare; most parts do not need this |

Add **1–2 h soak** for a box of parts 10–15 cm across before counting hours. **Rule for deciding depth:** a gear tooth case should be ≈ **15 % of the tooth thickness at the root**; a pin or shaft ≈ 5 % of the diameter.

**Quench schedule (low-carbon steel, 0.1–0.25 % C core)**

| Method | What it does | When |
|---|---|---|
| **Direct quench** from the box into water or brine | Hard case, core stays soft/tough. Simple, some distortion. | Pins, bushings, simple shapes |
| **Slow cool in the box, then reheat to ≈ 780 °C and quench** | Finer-grain case, less brittle, more work | Gears, cams, anything critical |
| **Double: reheat to ≈ 880 °C, quench, then 780 °C, quench** | Refines both core and case | Highest quality; skilled work |

Always **temper at 150–200 °C** (pale straw), and **test a tell-tale rod from each batch** (break, grain, file). **Never use cyanide salts or "prussiate" compounds** (R17).

---

## §P2.8 — Springs: Wahl factor, free length and a corrected worked example

### P2.8.1 Spring index and Wahl factor

**Spring index C = D/d** (mean coil diameter ÷ wire diameter). The stress at the inside of the coil is higher than the simple formula says; the **Wahl factor** corrects it:

**K = (4C − 1)/(4C − 4) + 0.615/C**

| C | 4 | 5 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| K | 1.40 | 1.31 | 1.25 | **1.18** | 1.15 | 1.12 |

Stress under load F: **τ = K · 8FD / (π d³)**. Keep **C between 6 and 12** for hand-wound springs; C < 4 cracks the wire in winding, C > 15 tangles and buckles.

### P2.8.2 Corrected worked example (supersedes R13.2)

Wire d = 2 mm, outside diameter 18 mm → D = 16 mm, C = 8, n = 8 active coils. Rate **k = 79,000 × 2⁴ / (8 × 16³ × 8) = 4.82 N/mm** (unchanged).

At 10 mm deflection, F = 48 N: τ = 1.18 × 8 × 48 × 16 / (π × 8) ≈ **289 MPa** (not 270). For a **long-life design stress of ≈ 450 MPa [CHECK]**, maximum force = 48 × 450/289 ≈ 75 N, or **≈ 15.5 mm** of deflection.

**Free length for closed, squared ends** = solid height (n + 2) d + working deflection + 10–15 % of the deflection as clearance. Here: (8 + 2) × 2 = 20 mm solid + 15 mm + ≈ 2 mm = **≈ 37 mm**.

**Fatigue note:** springs that cycle thousands of times (valve springs, bench-hammer returns) should run at ≈ **60–65 %** of the static design stress; springs that are loaded once and held (door-latch) can run at the full value.

### P2.8.3 Torsion spring and leaf-spring arithmetic (not covered before)

- **Leaf (cantilever) spring**, rectangular section b × h, length L: deflection **δ = 4 F L³ / (E b h³)** with E ≈ **205,000 N/mm²**; maximum bending stress **σ = 6 F L / (b h²)**. A 600 × 40 × 6 mm steel strip clamped at one end, 100 N at the free end: σ = 6 × 100 × 600/(40 × 36) = **250 MPa** (safe for tempered spring steel ≈ 600 MPa), δ = 4 × 100 × 600³/(205,000 × 40 × 216) = **≈ 49 mm**. A **leaf spring in a stack** (graduated leaves) spreads the same load across more plates and cuts stress.
- **Torsion (clock/hinge) spring:** wound like a coil; stress is **bending**, σ = 32 M K_i/(π d³) (K_i ≈ 1.1–1.2); size wire so that σ ≤ 600–800 MPa after proper temper **[CHECK]**.

---

## §P2.9 — Vernier calipers and micrometers: how to build them

*(Closes the "vernier and micrometer" item in R25.)* Both need a **trusted straight length** (the master rule, Part 7.5) and, for micrometers, a **good screw** (Part 7.4, R9).

### P2.9.1 Vernier scale principle and reading

A vernier scale makes a *sliding* scale whose marks are slightly shorter than the main scale's, so exactly one pair of marks line up and tells you the fraction:

| Vernier | Construction | Resolution |
|---|---|---|
| **10-division** | 9 mm of the main scale divided into 10 equal parts (each 0.9 mm) | 0.1 mm |
| **20-division** | 19 mm divided into 20 parts (0.95 mm each) | 0.05 mm |
| **50-division** | 49 mm divided into 50 parts (0.98 mm each) | **0.02 mm** |

**To read:** read the whole millimetres on the main scale to the left of the vernier zero; then find the vernier mark that lines up exactly with *any* main-scale mark; its number × resolution is the fraction. Example (50-division): zero is just past 23 mm on the main scale; vernier mark 17 lines up → 23.00 + 17 × 0.02 = **23.34 mm**.

### P2.9.2 Making a vernier caliper (steel strip, 0.1 mm or 0.05 mm)

1. **Main beam:** a 3–4 mm thick, 15–20 mm wide steel bar ≈ 200 mm long, **scraped flat on the reference edge**; fixed jaw filed square to the edge (test with the three-way square check, Part 5.3).
2. **Slider:** a bronze or steel block, filed and **scraped** to slide with no shake along the beam; a fixed jaw at 90°; **thumb screw** as locking set screw.
3. **Mark the main scale** against the master rule using a **fine diamond scribe** (a sharp hardened point) and a **dividing engine** (a leadscrew-driven slide) or by **ruling from a longer master**; every mm; label every 10 mm. Always **rule the whole scale in one pass from one end** to avoid accumulating errors.
4. **Mark the vernier** the same way but at 0.9 mm (or 0.95, 0.98) spacing: **cut a strip with 10 (20, 50) spaces covering 9 (19, 49) mm**; use a divider set to the *exact* 49 mm measured against the main scale and step it carefully into 50 parts by trial.
5. **Check:** close the jaws — zero marks coincide and **no light shows**. Measure gauge pieces of known size (§P2.10) at 5 positions. Record errors on a card on the box.
6. **Depth bar and inside jaws** (optional): a thin tongue in the beam end; stepped inside jaws that add a fixed width (record it).

**Realistic accuracy:** ±0.05 mm for a careful first caliper; ±0.02 with a good beam and hand-ruled vernier.

### P2.9.3 Making a micrometer (0–25 mm, 0.01 mm)

| Part | Spec |
|---|---|
| **Screw** | **0.5 mm pitch**, 6–8 mm diameter, travel 25 mm; hardened steel; cut on the lathe with change gears (R10.2: pitch 0.5 mm = 3 × 1/6 → 20 : 120 or 25 : 150), then **lapped with its nut** (R9). Or **1.0 mm pitch with 100 thimble divisions** if 0.5 mm pitch cannot be cut. |
| **Frame** | U-shaped, forged or cast, normalised to remove stress; faces parallel to ≈ 0.005 mm |
| **Anvil and spindle faces** | **Hardened and lapped flat** (to ≈ 0.002 mm) and parallel; ≈ 6 mm diameter |
| **Sleeve (barrel)** | Fixed tube with a **long reference line** and **millimetre marks** (every mm above, every half-mm below the line) |
| **Thimble** | Rotating cylinder fixed to the screw; **50 divisions** on its edge. 50 divisions × 0.5 mm = one revolution per 0.5 mm → each division = 0.01 mm |
| **Thimble marks** | On a thimble of 15 mm diameter, the circumference is 47 mm, so marks are ≈ 0.94 mm apart; scribe them with a dividing head or from a paper strip wrapped on the thimble |
| **Ratchet stop** | A friction clutch (a spring-loaded pawl on a ratchet, §P2.15) so every measurement uses the same **light** force — the single biggest source of micrometer error is over-tightening |
| **Locking device** | A small split collar or screw to lock the spindle |

**Reading:** sleeve mm (and half-mm) + thimble reading × 0.01. Example: sleeve shows 7.5 mm; thimble line 23 at the reference → **7.73 mm**.

**Calibration:** use gauge blocks (§P2.10) or a set of **lapped end rods** of known length. Check zero; check at 5, 10, 15, 20, 25 mm; **a screw error larger than ≈ 0.005 mm** means the screw needs to be re-lapped or the readings corrected by a **calibration card**. A **micrometer is a good scientific instrument only after you have checked it at several lengths** — do not trust the thimble alone.

**Temperature:** hold by the **insulated frame handle** (a wooden or leather pad on the frame); body heat lengthens it by several microns.

---

## §P2.10 — Gauge blocks, end rods and a lever indicator

### P2.10.1 Gauge blocks (slip gauges)

Hardened, lapped steel blocks, flat and parallel to a few thousandths of a millimetre, that **wring** together by molecular adhesion (a thin oil film), so any size can be built up from a few blocks.

**A 36-block village set (steel) that builds every size from 2.00 to 99.99 mm in 0.01 mm steps** (checked by computer enumeration in this pass):

| Series | Sizes (mm) | Number |
|---|---|---|
| A | 1.01, 1.02, 1.03, 1.04, 1.05, 1.06, 1.07, 1.08, 1.09 | 9 |
| B | 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9 | 9 |
| C | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 9 |
| D | 10, 20, 30, 40, 50, 60, 70, 80, 90 | 9 |

**To build a size:** choose the block whose second decimal matches (A), then the block for tenths (B), then units (C) and tens (D), subtracting each from the target. Example **37.47 mm** = 1.07 + 1.4 + 5 + 30 (and check 1.07 + 1.4 + 5 + 30 = 37.47). Fewer blocks → less error from wrung joints (each joint adds ≈ 0.0002–0.001 mm).

**Making blocks (cheaply):**
1. Forge or cut blanks from **1 % C tool steel** (blister, crucible or an old file). Machine to 0.1–0.3 mm oversize on a good lathe or planer, faces parallel. Blocks 9 × 30 mm cross-section are standard.
2. **Harden** (water or oil per carbon), **temper at ≈ 150–180 °C**, then **age** them: cycle between ≈ −10 °C (outdoors in winter) and ≈ +100 °C a few times and rest for **weeks** — freshly hardened steel changes size slowly (retained austenite). **Without ageing, blocks grow by several microns in a year.** **[CHECK]**
3. **Lap** on a cast-iron lap with fine abrasive (jeweller's rouge or very fine ground hematite) and oil; use a **hardened flat** as the guide. Check flatness by wringing to a master plate: a well-lapped face wrings with a thin film and needs force to separate.
4. Measure thickness against **end rods** and a lever indicator (§P2.10.3); record the **actual** size of each block on a card (don't pretend 5.000 when it is 5.003).
5. Store in oil in a closed box; **never** handle with sweaty hands; wipe and re-oil after use.

### P2.10.2 End rods and length standards

For anyone without gauge blocks: **end rods** (hardened steel cylinders of lengths 25, 50, 75, 100, 150, 200 mm) with **flat lapped ends** are checked against the master; one rod of **25.000 mm** ± 0.005 mm calibrates a micrometer; the **master metre bar** (Part 7.5) calibrates the longest. Re-check yearly.

### P2.10.3 Lever indicator (a dial-indicator substitute)

A **lever indicator** converts a tiny movement of a probe into a large movement of a pointer.

- **Build:** a 1.5–2 mm thick steel lever pivoting on a hardened pin; **short arm 5 mm** (probe tip), **long arm 100 mm** (pointer). **Magnification = 100/5 = 20 ×**; a 0.01 mm probe movement moves the pointer tip 0.2 mm, easily seen against a scale scribed with 0.2 mm divisions. A light hair-spring or a **thin flat spring** holds the probe against the work.
- **Mount:** on a magnetic or clamped stand; the probe must touch **at an angle < 15° to the surface** for accuracy (cosine error).
- **Uses:** checking spindle runout, tailstock height, machine alignment (R8), straightness of ways and flatness; setting work in a 4-jaw chuck.
- **Calibrate** against gauge blocks (two sizes 0.1 mm apart should produce 2.0 mm pointer travel).

---

## §P2.11 — Involute gear template: draw and file your own tooth form

*(Closes the "involute template" item in R25.)* Use when you must **file** gears rather than mill them, or when you need to make a **form cutter** profile.

**Geometry (20° pressure angle).** For module m and z teeth: pitch radius r_p = m z/2; **base radius r_b = r_p cos 20° = 0.9397 r_p**. The **involute** is the curve a point on a taut string traces as the string unwinds from the base circle. A point at radius r on the involute has **pressure angle α = arccos(r_b/r)** and is offset from the start of the involute by the **involute function inv α = tan α − α** (radians).

**Tooth outline for centre-line symmetry.** The half-thickness angle of the tooth at radius r is

**φ(r) = π/(2z) + inv 20° − inv α(r)**, with inv 20° = 0.014904 rad.

(The tooth is symmetric about its centre line; the other flank mirrors the first.) The **tip** is at r = r_p + m, the **root** at r_p − 1.25 m. **Below the base circle, the profile is a radial line** (or a root fillet).

**Worked table: module 2, 20 teeth** (r_p = 20 mm, r_b = 18.794 mm, tip 22 mm, root 17.5 mm):

| Radius r (mm) | Pressure angle α (°) | Half-thickness angle φ (°) | Half-thickness arc r·φ (mm) | Tooth-flank point (x across, y along centre line) |
|---|---|---|---|---|
| 18.794 (base) | 0.00 | 5.354 | 1.756 | 1.754, 18.712 |
| 19.0 | 8.45 | 5.292 | 1.755 | 1.752, 18.919 |
| 19.5 | 15.47 | 4.967 | 1.690 | 1.688, 19.427 |
| **20.0 (pitch)** | **20.00** | **4.500** | **1.571** (= π m/4) | 1.569, 19.938 |
| 20.5 | 23.54 | 3.933 | 1.407 | 1.406, 20.452 |
| 21.0 | 26.50 | 3.288 | 1.205 | 1.204, 20.965 |
| 21.5 | 29.06 | 2.577 | 0.967 | 0.967, 21.478 |
| **22.0 (tip)** | 31.32 | 1.810 | 0.695 | 0.695, 21.989 |

At the tip the full tooth width is 2 × 0.695 = **1.39 mm** — comfortably over **0.25 m = 0.5 mm**, so the tip is not pointed. Pitch-circle thickness is **π m/2 = 3.14 mm** ✓.

**Steps to make a template (plate or sheet steel)**

1. Draw on a flat sheet a circle of radius **r_p** (pitch), and concentric circles at **r_b, root, tip** (use a pair of **beam compasses** or trammels; for large radii use a nail on a scribed line).
2. Mark the tooth centre line (vertical).
3. For each row in the table, plot a point at radius r from the centre, at angle φ to **each side** of the centre line (or use the x, y columns); join with a smooth curve (a flexible steel or wooden batten); mirror to the other side.
4. Cut out the tooth space with a fine saw, file to the line, **test against a scribed circle at the pitch radius**: the template's thickness at the pitch circle should be 3.14 mm.
5. Use the template to check every filed tooth and to rough-out a form-cutter profile (Part 6.4).

**Why 20° (not 14.5°):** stronger, narrower tooth, less undercutting (a 17-tooth pinion needs no undercut with 20°; the old 14.5° system needs ≥ 32). Pick **20° as the single standard** and write it in the standards book (Part 7.1).

---

## §P2.12 — Dividing: tables for the 40 : 1 head, plates, and making a circle with no existing divider

### P2.12.1 What a 60-hole circle and a 40 : 1 worm head can do

Turns per tooth = **40 / N**. With a plate hole count *H*, you need **(40/N) × H** to be a whole number of holes. For H = 60: **2,400 ÷ N** must be an integer, so N must **divide 2,400** (= 2⁵ × 3 × 5²):

**Divisions available with a 60-hole circle (N from 5 to 100):** 5, 6, 8, 10, 12, 15, 16, 20, 24, 25, 30, 32, 40, 48, 50, 60, 75, 80, 96, 100.

| N | Turns of crank | Plate holes |
|---|---|---|
| 5 | 8 | — |
| 6 | 6 + 40/60 | 6 turns + 40 holes |
| 8 | 5 | — |
| 10 | 4 | — |
| 12 | 3 + 20/60 | 3 turns + 20 holes |
| 15 | 2 + 40/60 | 2 turns + 40 holes |
| 16 | 2 + 30/60 | 2 turns + 30 holes |
| 20 | 2 | — |
| 24 | 1 + 40/60 | 1 turn + 40 holes |
| 25 | 1 + 36/60 | 1 turn + 36 holes |
| 30 | 1 + 20/60 | 1 turn + 20 holes |
| 32 | 1 + 15/60 | 1 turn + 15 holes |
| 40 | 1 | — |
| 48 | 50/60 | 50 holes |
| 50 | 48/60 | 48 holes |
| 60 | 40/60 | 40 holes |
| 75 | 32/60 | 32 holes |
| 80 | 30/60 | 30 holes |
| 96 | 25/60 | 25 holes |
| 100 | 24/60 | 24 holes |

**Tooth counts to avoid** with only a 60-hole circle: **17, 19, 23, 29, 31, 37, 41 …** (primes and anything whose 40/N has a denominator outside 60's factors), unless you have another circle. The "hunting" pair advice (R12.2) conflicts with this: choose **one** of (a) tooth counts that your plate divides, or (b) a **second plate** (below).

### P2.12.2 A second plate: standard circles

A classic **Brown & Sharpe-type** plate set has three plates: **15, 16, 17, 18, 19, 20** / **21, 23, 27, 29, 31, 33** / **37, 39, 41, 43, 47, 49** holes **[CHECK — as remembered]**. With the 40 : 1 head these cover every N up to 50 and most up to 100–400 (e.g. N = 17: 2 turns + 6 holes on the 17-hole circle). If you make only one extra plate, choose **17 or 19** holes to give you the missing primes. A **sector arm** (two radial arms that you set apart and lock) prevents counting errors.

### P2.12.3 Making a hole circle without an existing divider

*(Goal: a 60-hole or 120-hole plate, accurate to a fraction of a hole.)*

**Method 1 — Construction from the circle itself (no accumulated error).**
1. On a flat iron disc scribe a circle of radius R (e.g. 100 mm).
2. **Stepping R round the circle** marks 6 points at 60° (a hexagon); bisect each arc to get 12 (30°).
3. Mark **10 points at 36°** using the golden-ratio chord: **chord(36°) = 0.618 R** (= R(√5 − 1)/2). 36° steps give the decagon.
4. Now the arc between the nearest 12-fold and 10-fold points is **6°** (36° − 30°): its chord is **0.1047 R**. Step this 6° chord from the known points to fill the other multiples of 6° (never more than two or three steps from a known point); you now have **60 points**.
5. **Bisect** every 6° arc with dividers to get **120 points** if needed.
6. **Verify closure and balance:** measure a few diameters; opposite points should be R × 2 apart and, when divided, should coincide.

**Method 2 — Walk the dividers with closure correction.** Set dividers to a trial chord; step around the circle; note the **closing gap**; **adjust the dividers by gap ÷ number of steps** and repeat until it closes. This gives equal chords but an unknown *absolute* error; check with Method 1 at the 5° and 6° points.

**Drilling:** use a **centre-punch and a drill jig** in a 4–5 mm drill; **ream the holes** with a taper reamer so the index pin seats; the plate disc is typically 120–150 mm in diameter, 5–6 mm thick; the **index pin** sits on a **spring plunger**. Fit a **second set of marks** on the rim for angular checks.

**Tolerance check:** a 60-hole circle with a 5 mm hole pitch (R ≈ 48 mm) needs positional error < 0.05 mm for 0.06° (about 1/100 of a division): this is easily achieved with hand tools.

---

## §P2.13 — Change-gear table: imperial pitches on a 3 mm leadscrew

Pitch cut = 3 mm × (spindle gear teeth ÷ leadscrew gear teeth) (R10.2). For imperial threads (pitch = 25.4 / TPI) the best ordinary-tooth-count pairs, error in %:

| TPI | Pitch (mm) | Spindle : leadscrew | Resulting pitch (mm) | Error |
|---|---|---|---|---|
| 8 | 3.175 | 91 : 86 | 3.174 | 0.02 % |
| 9 | 2.822 | 79 : 84 | 2.821 | 0.03 % |
| 10 | 2.540 | 83 : 98 | 2.541 | 0.03 % |
| 11 | 2.309 | 77 : 100 | 2.310 | 0.04 % |
| 12 | 2.117 | 67 : 95 | 2.116 | 0.04 % |
| **13** | 1.954 | **28 : 43** | 1.9535 | 0.02 % |
| **14** | 1.814 | **26 : 43** | 1.8140 | 0.02 % |
| **16** | 1.5875 | **18 : 34** (= 9 : 17) | 1.5882 | 0.05 % |
| 18 | 1.411 | 16 : 34 (= 8 : 17) | 1.4118 | 0.05 % |
| **20** | 1.270 | **36 : 85** | 1.2706 | 0.05 % |
| 24 | 1.058 | 18 : 51 (= 6 : 17) | 1.0588 | 0.05 % |
| 28 | 0.907 | 26 : 86 (= 13 : 43) | 0.9070 | 0.02 % |
| 32 | 0.794 | 18 : 68 (= 9 : 34) | 0.7941 | 0.05 % |

Compound gearing (two pairs in series) can reach even closer; the table keeps to **single pairs**. **Check the first thread cut by measuring ten pitches** against a trusted rule (R9) and adjust. The classic cure for imperial threads on a metric leadscrew is a **127-tooth "translating" gear** (127 teeth = 5 × 25.4); if salvage supplies one, use it and write down the original ratio.

**Worm threads (§P2.15):** a worm for module m has axial pitch **π m**. Using π ≈ 22/7 (error 0.04 %) on a 3 mm leadscrew, module 1.5 (pitch 4.712 mm) is cut with **55 : 35** (= 11 : 7 → 4.714 mm). A worm whose *pitch is a round number* (circular-pitch worm, e.g. 6 mm = 2 × 3 mm leadscrew via a 2 : 1 gear pair) needs no π approximation at all; §P2.15 uses that approach.


---

## §P2.14 — Sheet-metal work and tinsmithing

*(Closes the "sheet-metal" item in R25. Roofing sheets and flashings: Vol 6 Ch 3. Pots and stoves: Vol 5 Ch 2.)*

### P2.14.1 Materials

| Material | Thickness | Source | Notes |
|---|---|---|---|
| **Mild-steel sheet** (tank, drum, car-body, appliance panels) | 0.5–1.5 mm | Salvage, rolled stock (§4.2 of the main file) | Rusts unless oiled, painted or tinned |
| **Tinned iron ("tinplate")** | 0.2–0.4 mm | Cans, roofing, hot-dip tinning | Cans: cut and flatten; **do not use for food after soldering with lead solder** |
| **Galvanised sheet** | 0.4–0.8 mm | Roofing, ducts | **Never heat or braze** (zinc fume — metal-fume fever); cold-work and mechanical seams only |
| **Copper, brass sheet** | 0.3–1.0 mm | Boilers, pipes (split and flatten) | Anneal by heating to dull red and quenching — copper softens in water; brass must be cooled slowly |
| **Aluminium sheet** | 0.5–2 mm | Signs, car panels, lithographic plates | Cold-works well; solders only with special flux, rivet instead |

**Hot-dip tinning (steel to tinplate):** clean sheet to bright metal, flux with zinc chloride, and dip in **molten tin at ≈ 250–300 °C** covered with a layer of tallow (keeps the tin bright, prevents oxide). A 100-gram tin bath coats about one square metre of 0.3 mm sheet **[CHECK]**. Tin is scarce; see Vol 8 Ch 3 on trade.

### P2.14.2 Tools and the first shop

| Tool | How to make |
|---|---|
| **Snips (tinman's shears)** | Forge two blades from 0.8 % C steel, pivot on a rivet; blades hardened, tempered to straw (R20); 25–30 cm long handles give leverage |
| **Stakes (small anvils of many shapes)** | Forged or cast iron on a bench socket: "beak horn" (conical), "hatchet stake" (folding edge), "bottom stake" (flat). The village set needs about six |
| **Mallets** | Hardwood (maple, oak) or rawhide; **never hammer sheet metal with an iron hammer on a stake** — you stretch it |
| **Folding bar / hatchet stake** | A flat bar with a square edge, clamped in the vice or bench plate |
| **Seam set, groover, punches, rivet set, bick-iron** | Short steel rods with tailored ends |
| **Rolls (slip rolls or "bending rolls")** | Two or three iron rolls 25–40 mm diameter on a stout frame; rolls a cylinder in seconds. Make rolls from 40 mm shafting, bronze-bushed |
| **Soldering iron (copper bit)** | A copper bar 25–30 mm thick, tapered, on an iron rod; heated in the charcoal fire, tinned with solder and zinc chloride |

### P2.14.3 Pattern development (marking out the flat blank)

All sheet work begins with the **flat pattern**: the shape that rolls or folds into the part. Add **seam allowance** (see below), scribe from a fine pencil/awl, and cut ½ mm outside the line.

| Part | Flat pattern |
|---|---|
| **Cylinder (bucket, pipe)** of diameter D, height H | Rectangle **π D × H** plus seam allowance on the long edge (≈ 6–10 mm) |
| **Rectangular box** L × W × H (open top, folded from one sheet) | Cross-shaped blank: central L × W; side flaps of height H on each edge; corners **cut square** (H × H) and **soldered or double-folded**; allow 6 mm on each folded edge |
| **Cone** (funnel, roof, cap) base radius R, slant length S | A **sector of radius S** and angle **θ = 360° × R / S** (degrees). Check: arc length = 2πR |
| **Frustum of a cone** (funnel, bucket taper) with top radius R₁, bottom R₂, vertical height h | Slant s = √(h² + (R₁ − R₂)²). Distance to apex: **S₁ = R₁ s / (R₁ − R₂)** (large end), **S₂ = R₂ s / (R₁ − R₂)** (small end). Pattern = **annular sector between radii S₁ and S₂, angle θ = 360° × R₁ / S₁** |
| **Mitred elbow** | A 90° elbow in *n* segments (n = 2: one mitre of 45°; n = 3: two mitres of 22.5° each, etc.) — pattern cut with the sine-curve (a "stretch-out") for each segment |

**Worked frustum (a funnel):** top diameter 200 mm (R₁ = 100), bottom 40 mm (R₂ = 20), height 150 mm. Slant s = √(150² + 80²) = **170.0 mm**. S₁ = 100 × 170/80 = **212.5 mm**; S₂ = 20 × 170/80 = **42.5 mm**; θ = 360° × 100/212.5 = **169.4°**. Verify: arc of the large edge = 212.5 × 2.957 rad = 628.3 mm = π × 200 ✓. Lay out: scribe an arc of 212.5 mm and another of 42.5 mm from the same centre; mark off 169.4° (use a chord: **chord = 2 × 212.5 × sin(84.7°) = 423.1 mm**); cut; add 6 mm for the lap seam on one edge.

### P2.14.4 Seams and edges (hand tinsmith's catalogue)

| Joint | Make | Strength / use |
|---|---|---|
| **Lap soldered** | Overlap 6–10 mm, flux, tack, solder | Tight, light; low-pressure containers, stove pipe |
| **Riveted lap** | Overlap 10–15 mm, rivets at 3 × diameter spacing | Strong; fix with solder to make watertight |
| **Grooved (locked) seam** | Fold each edge over 5–6 mm in opposite directions, hook, close with seam set and mallet | **Stronger than solder alone**, no heat needed; use for galvanised and tin |
| **Double (Pittsburgh/bottom) seam** | Fold edge of bottom disc 6–8 mm, wrap body edge, hammer down, double-lock | Buckets, pans, drums |
| **Wired edge** | Wrap sheet edge around a wire **2.5 × the wire diameter** and hammer tight | Stiffens the rim, protects hands |
| **Hem (safe edge)** | Fold edge over 3–5 mm and flatten | Hand-safe |

**Seam allowances (add to the flat pattern, [CHECK] with trial pieces):** lap 6–10 mm; grooved seam ≈ 3 × the width of the lock per edge (≈ 12 mm total on each part); wired edge ≈ 2.5 × wire diameter + 3 mm; bottom seam ≈ 8–10 mm on the body, 8 mm on the disc.

### P2.14.5 Soldering and brazing sheet

- **Soft soldering** (R16.2): clean, flux (zinc chloride for steel/galvanised; rosin for tinplate and copper), **heat the work, not the solder**; wash flux afterwards (it corrodes). **No lead solder in anything that touches food or water.** Tin–zinc or tin-only solders are safer but run hotter.
- **Brazing** (R16.1): for steel and copper; **brass spelter and borax**; keep seams to **0.05–0.15 mm** gap.
- **Riveting** (R16.4): the dependable method for thick sheet and for anything with galvanising.

### P2.14.6 Spinning and raising (round vessels)

**Spinning**: a disc of soft metal (copper, brass, aluminium; 0.5–1.5 mm thick) is clamped against a wooden **former** (a turned plug of hardwood) on the lathe and **forced over it** with a smooth, hard **burnishing tool** (a rounded steel rod on a long wooden handle with a pivot pin in the rest). Speeds ≈ 800–1,500 rpm for small work; lubricate with tallow or soap. **Anneal** between passes. Hazards: a thin disc can crack and fly; wear eye protection, **no loose sleeves**, keep the tool rest solid.

**Raising**: a disc is hammered into a hollow form over a **stake** or **sandbag** with a **raising hammer**, working in concentric rings from the centre outward and **annealing** often; slower, needs no lathe.

### P2.14.7 Common mistakes

| Mistake | Result | Fix |
|---|---|---|
| Hammering sheet with an iron hammer directly on the stake | Stretched, thin, wavy | Wood or rawhide mallet; support the sheet properly |
| No allowance for seams | Part ends up 12 mm too small | Make a **paper pattern first**, then the metal |
| Heating galvanised sheet | Fume fever | Cold seams, rivet |
| Soldering with dirty metal or old flux | Weak, leaky joint | Clean to bright; fresh flux |
| Folding along the rolling direction in hard sheet | Cracks | Fold **across** the grain or anneal |
| Cutting without safe edges | Cut hands | Hem or wire every exposed edge |

---

## §P2.15 — Worm gears, screw jacks, ratchets, pawls and clutches

*(Closes R25 items; the micrometer ratchet in §P2.9 refers here.)*

### P2.15.1 Worm gears (the dividing head, the winch, the slow drive)

A **worm** is a screw that meshes with a toothed wheel; one turn of a single-start worm advances the wheel by **one tooth**. Ratio = **number of wheel teeth ÷ worm starts**. A single-start worm with a 40-tooth wheel gives **40 : 1**, exactly what the dividing head needs (§P2.12).

**Design in circular pitch (so that the worm needs no π approximation):** choose axial pitch **p = 6 mm** (= 2 × the 3 mm leadscrew, so a 2 : 1 change-gear pair cuts it). Then:

| Quantity | Formula | Example (p = 6 mm, z = 40, worm pitch dia 24 mm) |
|---|---|---|
| Wheel pitch diameter | z·p/π | **76.4 mm** |
| Centre distance | (d_worm + d_wheel)/2 | **50.2 mm** |
| Lead angle γ | tan γ = lead / (π d_worm) | tan γ = 6/(π × 24) = 0.080 → **4.6°** |
| Wheel face width | ≈ 0.7 × worm pitch dia | ≈ 16 mm |
| Worm material | Hardened steel (tempered straw), ground smooth | |
| Wheel material | **Bronze (88 Cu : 12 Sn)** | Soft wheel wears first and is cheap to replace |

**Self-locking:** a worm drive holds the load (cannot be back-driven) only if **tan γ < μ** (the friction coefficient, ≈ 0.05–0.15 for lubricated steel on bronze). At γ = 4.6°, tan γ = 0.08: **marginal — do not count on it**. For anything with a falling load (hoist, winch) add a **ratchet and pawl** (§P2.15.3) or a brake. Worm drives are **inefficient** (≈ 30–50 % at low lead angles), so provide ≥ 2 × the power you calculated.

**Cutting a worm wheel with a hob (the practical village method):**
1. **Turn a "hob"**: make a worm in tool steel to the same pitch, add **4 straight flutes** (gashes) along its length to make cutting teeth, **harden and temper to dark straw (R20)**.
2. **Blank** the wheel (bronze) to outside diameter and **gash it first** — index the blank on the dividing head and cut **notches of ≈ 1 mm depth at every tooth position** so that the hob has the right starting indexes (this fixes the tooth count; the hob cannot).
3. Mount the blank **free to turn** on an arbor, and the hob in the mill/lathe spindle with their axes at 90° and at the **calculated centre distance** (the final depth is reached gradually).
4. Run the hob slowly (≈ 30–60 rpm), oil on, **feed the blank toward the hob by 0.2 mm per few turns**, letting the hob's thread drive the blank; stop at full depth; check by running the finished pair together with marking compound.
5. **Error check:** a tooth-to-tooth spacing error of > 0.1 mm will be felt as a jerk in the worm.

**Mistakes:** hob and wheel centre distance wrong (binding, rapid wear); skipping the gashing step (random tooth count); soft worm on a soft wheel (galls: harden the worm); no oil.

### P2.15.2 Screw jacks and lifting screws

A jack lifts by turning a screw in a nut. The **torque** needed is

**T = F × (d_m/2) × (tan γ + μ) / (1 − μ tan γ)**, where F = load, d_m = mean thread diameter, γ = lead angle (tan γ = pitch/(π d_m)), μ = thread friction (0.12–0.18 oiled steel on bronze, 0.15 used here).

**Worked example (20 kN ≈ 2 t):** screw 40 mm, mean diameter 36 mm, pitch 8 mm (single start), bronze nut. tan γ = 8/(π × 36) = 0.0707 (γ = 4.0°); **T = 20,000 N × 0.018 m × (0.0707 + 0.15)/(1 − 0.15 × 0.0707) = 80.3 N·m**. A **0.5 m handle** needs **160 N** of hand force (add collar friction, ≈ 20–30 %). **Efficiency = tan γ (1 − μ tan γ)/(tan γ + μ) ≈ 32 %.** Because friction exceeds lead angle the screw is **self-locking** — but vibration can still back it off.

**Rules for a safe jack:**
- Nut length ≥ **1.5 × the screw diameter** (here 60 mm) so that the thread pressure is under ≈ 15 MPa.
- A **buckling check** for long screws: keep unsupported length < ≈ 15 × the screw diameter; otherwise guide it.
- **Proof load** each new jack at 1.5 × working load (Part 10.1) and record it.
- **Never work under a load held by a jack alone.** Always add **cribbing** (stacked timbers) as you lift.
- **Ball-bearing thrust washer** or a lubricated bronze collar under the load cuts the collar friction.

### P2.15.3 Ratchets and pawls

A **ratchet** is a toothed wheel and a spring-loaded **pawl** that lets the wheel turn one way and locks it the other. Uses: hoists, winches, micrometer force-limiter, clockwork, drilling braces.

**Tooth form:** asymmetrical "saw" teeth with a nearly radial locking face. Number of teeth: **12–24** for small work; tooth pitch should be at least **2–3 × the pawl thickness**.

**Layout rule of thumb [CHECK]:** place the pawl pivot so that the **line from the pivot to the pawl tip is approximately perpendicular to the radius to the tip** and the locking face leans about 15° so the load **pulls** the pawl **into** the tooth; use a light flat spring. The **pawl must be thick enough in bearing** (face width ≥ 1 × tooth pitch) and from **mild steel case-hardened (R17)** or tool steel tempered purple.

**Testing:** proof-load the pawl and ratchet at **2 × the working load**; check teeth for chipping.

**Hoist rule:** a **second pawl**, offset by half a tooth, halves the "slip" distance and doubles safety.

### P2.15.4 Clutches and belt shifters

| Type | Construction | Torque / use | Notes |
|---|---|---|---|
| **Jaw (dog) clutch** | Two faces with interlocking square teeth, one sliding on a key | Positive drive (no slip), engage at rest or very low speed | Dangerous at speed |
| **Cone clutch** | A conical male (half-angle α ≈ 12–15°) pressed into a female cone by a lever or screw; **leather or wood lining** | **T = μ F r_m / sin α**: μ = 0.25 (leather on iron), F = 300 N axial, r_m = 60 mm, α = 12.5° → **T ≈ 21 N·m** | Smooth start; slips if overloaded; < 8° half-angle jams |
| **Band clutch/brake** | A flexible band (leather or iron) wrapped round a drum and tightened by a lever | Lines up with **capstan formula**: tension ratio T₁/T₂ = e^(μθ). For μ = 0.3, wrap 270° (4.71 rad): ratio e^1.41 = **4.1** | Simple, strong, good for hoists and a **line-shaft brake** |
| **Loose and fast pulleys** | Two pulleys side by side on a shaft; the belt shifts from the loose (free-running) to the fast (keyed) | Stops a machine without stopping the line shaft | Use a **belt fork** (shifter) with a hardwood guide; the **single most useful** line-shaft control |

**Safety:** guard every clutch and brake; never shift a belt while standing close to a moving pulley — use the fork on a lever; keep an **emergency stop** (a rope pulling the belt fork) at every machine.

---

## §P2.16 — A file-hardness ladder (no hardness tester needed)

*(Closes the R25 "file-hardness ladder" item.)* A **ladder of reference bars** of known hardness lets you rate any tool, spring or casting by scratching and filing.

**Make eight bars from one batch of steel (≈ 1 % C):**

1. Cut eight bars 10 × 5 × 60 mm, mark each with notches (0–7).
2. **Bar 7:** leave **annealed** (cool slowly from cherry red in ashes). Soft.
3. Heat **bars 0–6** together to the proper hardening heat (just above non-magnetic; R20) and **quench the same way** (water), then **temper individually**:

| Bar | Temper | Colour | Approximate hardness (HRC) **[CHECK]** | Meaning |
|---|---|---|---|---|
| 0 | none (glass-hard) | — | 62–65 | Files skate; brittle |
| 1 | ≈ 200 °C | pale straw | 60–62 | Razors, scrapers |
| 2 | ≈ 230 °C | straw | 58–60 | Lathe tools, drills |
| 3 | ≈ 255 °C | brown | 56–58 | Taps, dies, knife |
| 4 | ≈ 280 °C | purple | 52–55 | Chisels, axes |
| 5 | ≈ 300 °C | dark blue | 48–52 | Springs, saws |
| 6 | ≈ 330 °C | light blue | 44–48 | Soft springs, tough tools |
| 7 | annealed | — | ≈ 18–22 | Soft stock |

(The HRC figures are textbook-style approximations for plain 1 % C steel; *your* steel, quench and furnace will vary by several points. **Rank is reliable; absolute numbers are not.**)

**How to rate an unknown piece:**
- **File test**: a new good file (hardness about bar 0) **skates** off anything harder than ≈ 60 HRC, bites with difficulty at 55–60 and bites easily below ≈ 50. Draw the file across each ladder bar and the unknown; the unknown's rating is the bar it behaves most like.
- **Scratch test**: try to scratch the unknown with the corner of each bar, starting from the softest; **record the first that scratches it**; then try to scratch each bar with the unknown; its hardness lies between the hardest bar it scratches and the softest that scratches it.
- **Spark/anneal check** (R20): if it *feels* too hard or too soft, retemper and re-rate.

**Use of the ladder:** write **"hardness 3–4"** on a tool card; a lathe tool should be **2–3** for steel, **1–2** for brass cutting; a chisel **4**; a spring **5**; a file **0–1**; saw **5**; a mild-steel case-hardened pin **0–1** on the case. **Store the bars in oil; rate every new batch against them**, because tempering colours alone mislead if steel carbon varies.

---

## §P2.17 — Tool-and-gauge-room starter inventory: the first 50 precision tools, in order

*(Closes the R25 inventory item.)* Build in this order. Items marked ★ are the **hand-made masters** that every later tool is checked against; keep them locked and oiled (Part 10.2).

| # | Tool | Made from / how | Purpose | Where |
|---|---|---|---|---|
| 1 | **Steel rule (master, "the metre bar")** ★ | Hardened bar with scribed marks, checked against a pendulum or any surviving rule | Length standard | Part 7.5 |
| 2 | **Scribe and centre punch** | 1 % C steel, hardened tempered brown | Marking | Vol 4 Ch 1 |
| 3 | **Dividers, 150 mm** | Two forged legs and a rivet joint | Stepping, circles | Vol 4 Ch 1 |
| 4 | **Outside calipers (pair)** | Forged legs, firm joint, ring spring | Comparing lengths | Part 7.5 |
| 5 | **Inside calipers (pair)** | Forged legs, firm joint | Bores | Part 7.5 |
| 6 | **Straightedge (300 mm)** ★ | Scraped flat | Flatness | R7.4 |
| 7 | **Surface plates (set of three)** ★ | Scraped | Flat reference | Part 5.2, R7 |
| 8 | **Try-square (150 mm)** ★ | Scraped, flip-checked | Square | Part 5.3 |
| 9 | **Marking compound (blue/ochre)** | Lampblack/red oxide + oil | Show high spots | Part 5.2 |
| 10 | **Scraper (flat and hook)** | Old file, ground & honed | Scraping | R7 |
| 11 | **V-block pair** | Cast iron, scraped | Hold round work | Part 3.5 |
| 12 | **Parallels (pair)** | Ground hardened strips, equal thickness | Support work | |
| 13 | **Angle plate** | Cast iron, scraped square | Hold work vertical | |
| 14 | **Surface gauge (scribing block)** | Base + pillar + scriber | Height marking | |
| 15 | **Centre gauge (60° thread)** | Sheet steel | Set thread tools | R10 |
| 16 | **Screw-pitch gauge (set)** | Thin hardened leaves, filed to pitches | Identify threads | R10 |
| 17 | **Feeler gauges** | Strips of spring steel, rolled/ground to 0.05, 0.10, 0.15, 0.20 mm | Gap checks | |
| 18 | **Thread plug gauges (go/no-go)** ★ | Hardened bolt blanks lapped | Test nuts | R10.5 |
| 19 | **Thread ring gauges (go/no-go)** ★ | Hardened nuts lapped | Test bolts | R10.5 |
| 20 | **Plain plug gauges (go/no-go)** ★ | Turned, hardened, lapped | Test holes | Part 7.6 |
| 21 | **Snap/gap gauges** | Forged U-frames set to size | Fast shaft checks | |
| 22 | **Depth gauge** | Rule with a sliding stock | Depth | |
| 23 | **Taps (taper/plug) in the chosen standard** | Part 7.3 | Internal threads | |
| 24 | **Dies (adjustable) in the standard** | Part 7.3 | External threads | |
| 25 | **Reamers (set 6–25 mm)** | Straight-fluted, hardened | True holes | §P2.6.4 |
| 26 | **Spade/straight-flute drills (set)** | Forged tool steel | Holes | Part 6.3 |
| 27 | **Countersinks, centre drills** | Tool steel | Centres | §P2.6.1 |
| 28 | **Files (set: flat, round, half-round, square, triangular; 4 grades)** | R18 | Everything | |
| 29 | **Hacksaw frames and blades** | R18.2 | Cutting metal | |
| 30 | **Vernier caliper (0.1 or 0.05 mm)** | §P2.9 | Measurement | |
| 31 | **Micrometer 0–25 mm** | §P2.9 | Fine measurement | |
| 32 | **Gauge-block set (36)** ★ | §P2.10 | Calibration | |
| 33 | **End rods (25–200 mm)** ★ | §P2.10 | Length check | |
| 34 | **Lever indicator (×20)** | §P2.10 | Alignment, runout | |
| 35 | **Magnetic or clamp stand for the indicator** | | | |
| 36 | **Combination set (square, protractor, rule)** | Sheet steel & scrap | Angle layout | |
| 37 | **Sine bar (100 mm)** | Hardened bar + two equal rollers | Set angles | |
| 38 | **Spirit level (or water level)** | Glass tube, tinted spirit, or a hose "water level" | Bed level | R8 |
| 39 | **Dividing head with 60-hole plate** | §P2.12, Part 6.4 | Gear cutting | |
| 40 | **Second index plate (17/19-hole)** | §P2.12 | Awkward tooth counts | |
| 41 | **Gear form cutters (module 2, set)** | Part 9.1, R12 | Cut gears | |
| 42 | **Involute template** ★ | §P2.11 | Gear check | |
| 43 | **Lathe dogs, centres, mandrels** | §P2.6 | Turning | |
| 44 | **4-jaw chuck, faceplate** | §P2.6 | Work-holding | |
| 45 | **Collets (set)** | §P2.6 | Small round stock | |
| 46 | **Steady rest and follower rest** | §P2.6 | Slender work | |
| 47 | **Boring bars (set)** | §P2.6 | Bores | |
| 48 | **Knurling tool** | §P2.6.4 | Grips | |
| 49 | **Hardness ladder** ★ | §P2.16 | Rate tools | |
| 50 | **Standards book** ★ | Handwritten, two copies | All sizes, tolerances, tests (Vol 7 Ch 6) | Part 7.1, Part 10 |

**How many years this takes:** items 1–29 are the working set of a **Year 1–3** shop with salvage and hand tools; 30–42 need a **Mk 2 lathe** and a **leadscrew** (Year 3–8); 43–50 complete the room by **Year 8–12**. If you only have the hands to build **ten things**, build **1, 6–8, 18–20, 30 and 50**.

---

## §P2.18 — Temperature by melting points and the field-test plan for the [CHECK] values

### P2.18.1 A furnace-temperature "ladder" from melting points

You do not have a pyrometer. **Put small test pieces of known melting point in the furnace** (in a covered clay cup) and see which melt:

| Test piece | Melts at (°C) | Notes |
|---|---|---|
| Tin | 232 | Soldering |
| Lead | 327 | **Toxic fume — small piece, outdoors, upwind** |
| Zinc | 420 | **Fume fever — small piece, outdoors, upwind** |
| Aluminium (clean can) | 660 | Easy first marker |
| Brass (60/40) | ≈ 900 | Zinc fume |
| Silver (old coin) | 962 | If available; do **not** destroy useful currency |
| Bronze (88/12) | ≈ 1,000 | Bearing, bushing metal |
| Copper | 1,085 | Clean wire |
| Grey cast iron | ≈ 1,150–1,250 | **Cupola or crucible only** |
| Mild steel | ≈ 1,500 | Needs coke and a strong blast |

**Read it like a ladder:** if copper melts and cast iron does not, the furnace sits between ≈ 1,085 and 1,150 °C. Combine with **colour (R20)**. Record the fuel, the blast pressure (§P2.4), and the time to reach each marker; **this table is your own pyrometer.**

### P2.18.2 Ten field tests (and what to write in the standards book)

| # | Test | How | Records |
|---|---|---|---|
| 1 | **Blast pressure and flow** | §P2.4 U-tube + nozzle table | mm water, nozzle, m³/min at each furnace |
| 2 | **Pot-furnace temperature** | §P2.18.1 ladder, with a stopwatch | Time to Al, brass, copper, cast iron |
| 3 | **Charcoal per kg of iron** | Weigh the charge and fuel for each cupola heat | kg charcoal / kg iron; compare R5.2 |
| 4 | **Charcoal yield from wood** | Weigh wood in and charcoal out for each burn (*Vol 5 Ch 2*) | % by weight; compare 15–25 % |
| 5 | **Ore yield** | Roast, weigh, smelt a known mass in a bloomery | % Fe recovered |
| 6 | **Cold-short / hot-short** | §P2.2 bend tests on each ore and each batch | pass/fail card |
| 7 | **Cementation progress** | Draw a test bar at 24-h intervals (R2.3) | Fracture photos or sketch, spark rating |
| 8 | **Shrinkage allowance** | Cast a 200 mm test bar in each metal, measure after cooling | actual shrinkage % |
| 9 | **Leadscrew pitch error** | R9 sheet | cumulative error table |
| 10 | **Bearing wear** | Measure shaft/bush clearance at set intervals | wear rate, µm/month |

**Rule:** a **[CHECK]** in this chapter is closed only when the number measured on *your* equipment is written in the standards book next to the textbook number, with the date and the person who measured it.

---

## §P2.19 — Grindstone and workshop safety supplements

### P2.19.1 Rim-speed limit for unknown stones (supplements R14)

| Diameter | 15 m/s (**known good** stone) | 12 m/s | 10 m/s (**unknown/salvaged**) |
|---|---|---|---|
| 30 cm | 955 rpm | 764 rpm | 637 rpm |
| 40 cm | 716 rpm | 573 rpm | 478 rpm |
| 60 cm | 477 rpm | 382 rpm | 318 rpm |
| 80 cm | 358 rpm | 286 rpm | 239 rpm |
| 100 cm | 286 rpm | 229 rpm | 191 rpm |

Rpm = 60 × v / (π D). **For a stone you did not make and have no maker's number for, use the right-hand column.** The wheel must be **ring-tested** (R14) at every re-mounting. Add:

- **Work-rest gap ≤ 3 mm** from the wheel; adjust as the wheel wears (work caught between rest and wheel breaks the wheel and the hand).
- **Grind on the face only**, never the side of a straight wheel.
- **Dress the wheel** to keep it round; an out-of-round wheel shakes itself apart.
- **No water-wheel direct drive without a governor or a rope-brake/gate** (flood = overspeed; R14).
- **Stand to the side** at start-up for the first minute after any mounting.

### P2.19.2 Pouring, lifting and crucible safety checklists

**Before any pour:** (1) moulds dry and weighted; (2) pouring area clear **and dry** (no puddles, no bare wet soil); (3) ladle, skimmer and tongs **preheated to red** and dry; (4) escape routes clear in two directions; (5) two people at least — one pours, one watches; (6) a bucket of **dry sand** (never water) for spills; (7) metal ingots for leftover metal ready.

**Lifting:** lift crucibles with tongs matched to the crucible's shape (tongs that grip the **shoulder**); **two-person lift** for crucibles over 5 kg; never lift above chest height; set it down on a **dry** sand-covered plate.

**Crucible rule:** never reuse a crucible with cracks, glazed-through bottoms or visible slag penetration; **tap-test** (clear ring good, dull bad) at each use.

**Burn first-aid** (see *Vol 1 Ch 4*): brush or pick off any solid metal, then **cool the burn with clean, cool running water for 20 minutes**; never put water on *molten* metal. Do not pull off stuck clothing.

**Fume rule:** brass, bronze and anything galvanised: **work upwind outdoors, do not stand in the plume, take a break if you feel chills or a metallic taste**.

---

## §P2.20 — Cross-references added in Revision pass 2

- **Impurities, bloomery ore choice:** *Vol 4 Ch 2 Part 6* (bloomery), *Vol 9 Ch 1* (ore mining and prospecting). 
- **Blast and bellows** (power, wheels, cams): *Vol 5 Ch 1*. **Charcoal yield and burn:** *Vol 5 Ch 2*. **Water gauge tubing:** *Vol 4 Ch 3* (glass).
- **Work-holding, tapers, lathe tooling:** *Vol 5 Ch 4 Part 6* (first lathes); *Vol 9 Ch 6* (reverse-engineering salvaged machines and chucks).
- **Gears, hobs, worm drives and the dividing head:** *Vol 7 Ch 2* (levers and gearing), *Vol 7 Ch 1* (arithmetic and trigonometry), this chapter's Parts 6.4, 9.1, R12.
- **Sheet metal:** *Vol 6 Ch 3* (roofing), *Vol 5 Ch 2* (stoves), *Vol 2 Ch 3* (cans and canning), *Vol 3 Ch 2* (no lead in food and water vessels).
- **Standards, calibration and record-keeping:** *Vol 7 Ch 6*; trade between communities: *Vol 8 Ch 3*.
- **Mechanized farming parts (the first factory products):** *Vol 9 Ch 5*. **Electronics components made in this shop:** *Vol 9 Ch 3*.
- **First aid for burns and eye injuries:** *Vol 1 Ch 4*; **fume and dust hazards:** *Vol 3 Ch 2*.
- **Governance of the shop and apprentices:** *Vol 8 Ch 1* and *Vol 8 Ch 4*.

---

## §P2.21 — Status of the Revision-pass-1 open items (R25)

| R25 item | Status after Revision pass 2 |
|---|---|
| Drawings of cementation box, cupola, lathe saddle/gibs, three-plate cycle, index plate, babbitt set-up | **Partly done**: text and ASCII sketches exist (R2.1, R4.2, R7, §P2.12); **real drawings still open** |
| Vernier and micrometer construction | **Done** (§P2.9) |
| Involute tooth-profile construction | **Done** (§P2.11, with a computed table) |
| Sheet-metal work and tinsmithing | **Done** (§P2.14) |
| Worm gears, screw jacks, ratchets, clutches | **Done** (§P2.15) |
| Hardness comparison from files | **Done** (§P2.16) |
| Re-verify all **[CHECK]** values | **Partly done**: arithmetic re-checked (§P2.1); **empirical values need field tests** (§P2.18) |
| Tool-and-gauge-room starter inventory | **Done** (§P2.17) |
| Field-test bellows airflow with a U-tube | **Done as a method** (§P2.4); **real measurement still to be done** |
| *New in this pass* | Impurities (§P2.2), cementation theory (§P2.3), blast measurement (§P2.4), cone pulleys/back gear/power (§P2.5), work-holding (§P2.6), case-hardening depth (§P2.7), springs corrected (§P2.8), gauge blocks and lever indicator (§P2.10), dividing tables (§P2.12), imperial change gears (§P2.13), melting-point ladder (§P2.18), grindstone/pour checklists (§P2.19) |

---

## §P2.22 — Open items for Revision pass 3

1. **Real drawings** (hand-sketch-friendly): cementation box, cupola, lathe saddle and gibs, three-plate cycle, index plate and sector arm, Babbitt mould, back-gear arrangement, cone-pulley belt layout, micrometer sections, funnel layout.
2. **Field measurement** of the §P2.18 tests; replace **[CHECK]** values with measured ones, in the standards book and here.
3. **Thread-grinding / lapping method** for micrometer screws with accuracy better than 0.005 mm over 25 mm (the weak link of §P2.9).
4. **Steam and boiler design** (R21 only warns): pressure vessel proof-testing procedure, safety-valve sizing, in coordination with *Vol 5 Ch 4*.
5. **Heat treatment of larger parts** (carburising a gear in a pack with measured case depth, normalising castings, stress relief of weldments).
6. **Production-engineering chapter**: batch size, jigs and fixtures, simple statistical process control (sampling plans) for nuts, bolts, taps and hinges.
7. **Cutter-making in depth**: drills (twist-drill generation), taps, reamers, milling cutters; relief angles; sharpening jigs.
8. **A worked "first lathe" bill of materials with labour hours** (castings, scraping, bearings, leadscrew) from start to a passed R8 test.
9. **Independent review** by anyone with a real machine-shop or foundry background: the safety content (pouring, grinding, boilers) first.

*Revision pass 2 complete. Next pass: drawings, field-measured values, cutter-making, boiler safety and the first-lathe bill of materials.*
