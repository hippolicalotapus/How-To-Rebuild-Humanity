# A09 Chapter 2B — Foundry work: patterns, moulding sand, moulds, melting and casting, with the numbers that decide whether a casting comes out

Status: DRAFT. NOT SPECIALIST-REVIEWED. NOT PHYSICALLY TESTED. Develops Vol09 Ch2 Part 3 (foundry work: patterns, moulds, melting and casting) and the working sheet R6 (pattern-making worked examples). The original text is unchanged in the archive. Where this chapter's arithmetic disagrees with it, the disagreement is logged as a proposed correction (C-A09-20 to C-A09-24) and the original is not edited. Every number below comes from review/calc/a09_ch2b_foundry_calc.py (output saved beside it). No pattern was made, no mould was rammed and no metal was melted for this chapter.

Verification label: Draft; arithmetic Calculation-checked by the author only (one script run after fixing format-string errors; the key results were hand-checked, see Section 18); densities, specific heats, latent heats, shrinkage, the Chvorinov constant, wood movement and emissivity are RECALLED textbook-type values, not read from a source this run, so no "Source-supported" claim is made; everything about local sand, local clay, real pattern wood, real furnaces and real pouring is UNVERIFIED. Safety banner: not specialist-reviewed; molten metal, steam and zinc fume can kill. A first pour must be supervised by someone who has poured metal before, if one can be found.

Scope note: this chapter is for pulleys, handwheels, bearings, stove parts, machine parts and farm hardware. It covers no firearm, ammunition or ordnance casting.

## 1. Purpose
To let a workshop that already has iron, bronze, brass or aluminium scrap and a furnace (A09 Ch2A) turn it into shaped parts without weeks of filing. The chapter gives the pattern sizes, the moulding-sand mix, the weights on the cope, the gate and riser sizes, the pour timing and the fuel per kilogram for four metals, and a way to check each number on the first few castings. It also separates four working conditions (standard, resource-constrained, emergency, last-resort) so that a community without a split pattern, a shrink rule or a good cupola can still make something useful.

## 2. Principles
1. **A casting is a copy made in two steps, and each step shrinks or grows.** Wood or metal pattern → sand cavity → solid casting. The cavity is slightly larger than the pattern (the pattern is rapped to free it); the casting is slightly smaller than the cavity (the metal shrinks as it cools). The pattern must be made larger by the shrink percentage of the metal, and every surface that will be machined must carry extra metal (Section 9.1).
2. **A pattern must come out of the sand.** Every face parallel to the lifting direction needs draft, a taper of 1–3°. At 2° the face moves 3.49 mm sideways for every 100 mm of height (tan 2° × 100). Without draft the sand tears and the casting is rough or the mould is wasted.
3. **Metal pushes up as hard as it pushes down.** Liquid iron is about 6.9 times as dense as water. The metal in the sprue pushes up on the cope with a force equal to the metal's weight density times the height of the sprue top above the cavity times the cavity's projected area. For a 208 mm pulley, 15 cm of head, that is 35 kgf of uplift, more than the cope itself weighs (Section 9.5). A cope that floats lets the metal run out.
4. **Metal freezes from the thin parts inward, and from the outside in.** A thin wall freezes first; a thick hub freezes last and, if nothing feeds it, shrinks into a hole. The time to freeze grows as the square of the modulus M = volume ÷ cooling surface (Chvorinov's rule, Section 9.6). The riser must freeze after the part it feeds.
5. **Metal loses heat while you carry it.** An open ladle of iron radiates heat like a small stove. Five kilograms in an open ladle lose 17–41 K a minute from the surface alone (Section 9.9). An 8 mm thin section of iron freezes in about 19–38 s and a 16 × 8 mm spoke in 9–17 s (Section 9.6). Mould ready, tools ready, people ready: the pour is the shortest step.
6. **Water is the enemy.** Damp scrap, a wet mould, a cold wet ladle, a wet skimmer or a damp furnace lining turn to steam in a fraction of a second and throw metal. Aluminium poured onto damp or rusty steel can do the same. Everything that touches the metal is dried and preheated.
7. **Fuel per kilogram differs by a factor of two or more between metals.** Aluminium and iron take about 1.1–1.3 MJ/kg of ideal heat; bronze and brass 0.5–0.6 MJ/kg. At realistic furnace efficiency this is between 0.25 and 1.1 kg of charcoal per kilogram of metal (Section 9.4). A casting that is cast, found faulty and re-melted spends the same fuel again.
8. **Zinc is a fume, not a metal, at pouring temperature.** Brass is poured above the boiling point of zinc (907 °C, recalled). The fume ("brass-founder's ague") is a real illness. Work in the open air, upwind, with the zinc added last and quickly.
9. **Silica dust is a long-term hazard.** Dry sand, parting dust and fettled castings produce fine quartz dust. Keep sand damp, sweep wet, wear a cloth mask over nose and mouth when fettling.

## 3. Prerequisites
A working furnace for the metal (A09 Ch2A: crucible furnace or cupola; A04: charcoal, clay, forge welding and tongs); a balance (A04, A05); clay and sand tests (A04); woodworking, planing and shellac making (Vol 4 Ch 5); basic measuring and marking tools (A09 Ch2 Part 5 and R7, to be written). Gas testing and ventilation habits (A09 Ch1A). A habit of weighing every charge and logging every pour.

## 4. Materials
- **Pattern wood:** clear, straight-grained, seasoned pine, basswood or birch (Original). Seasoned means at constant weight indoors. Laminated stock (three layers, grain alternating) moves less.
- **Pattern sealer:** shellac (alcohol resin), thin varnish, or linseed-oil and beeswax in a pinch; lampblack in grease as a parting aid.
- **Sand:** clean, sharp, fine sand free of salt and organic matter; 85–92 % by weight (Section 9.8).
- **Clay binder:** fireclay or any plastic clay that dries hard: 8–12 % by weight of the dry mix.
- **Facing:** charcoal dust, ground coal or "sea-coal" substitute, 2–5 % (iron only).
- **Water:** clean, 3–5 % by weight.
- **Parting powder:** dry fine charcoal, talc, or very fine dry sand.
- **Core binder:** linseed or other drying oil, or flour paste; dried clay for the simplest cores; chaplets (small iron supports) for heavy cores.
- **Metal:** clean scrap sorted by the density test in A09 Ch1E: grey iron, bronze, brass, aluminium. No galvanised, painted, oily or sealed hollow pieces. Zinc or tin ingots for alloying.
- **Flux:** limestone (3–5 % of iron weight in a cupola); crushed glass or clay as a slag cover in crucible work.
- **Flask wood and fixings:** two matching boxes with pegs and slots; clamps or wedges; weights (iron scrap, stones in sacks).

## 5. Tools and how to make them
- **Shrink rule.** A straight-edge marked so that each nominal 1,000 mm is 1,010 mm long for iron (1,013 mm aluminium, 1,015 mm bronze and brass, 1,020 mm cast steel). Make it by measuring a master rule, then marking a second rule at 1.01 × each interval; cut notches with a fine saw. For one-off work, multiply every dimension by 1.01 instead. The difference between "multiply by 1.01" and "divide by 0.99" is 0.020 mm on 200 mm, which is far below the error of hand work, so either is acceptable.
- **Draft gauge.** A wooden wedge of 2°: a right triangle with base 100 mm and height 3.5 mm. Held against the pattern face it shows whether the face leans enough.
- **Flasks.** Two open boxes (cope top, drag bottom), 300 × 300 mm inside and 100 mm deep each for the pulley example; 2 cm boards, dovetailed or nailed with iron straps; two iron pegs in one half and slots in the other so they register. The sand wall around the pattern should be at least 30–40 mm; the 300 mm flask gives 46 mm around a 208 mm pulley.
- **Moulding board and rammer.** A smooth flat board larger than the flask; a rammer with a flat end (butt) and a wedge end (peen) from hardwood, about 4 cm across.
- **Riddle (sieve).** A wooden ring with a mesh of wire or woven wire-mesh scrap; 3 mm openings for facing sand.
- **Sprue pin, riser pins, vent wire, slick, trowel, gate-cutter, rapping spike, bellows or brush.** Sprue pin: a smooth tapering stick, 12–20 mm at the bottom; vent wire: a 3 mm steel wire sharpened to a point; slick: a spoon-shaped smoother of sheet iron.
- **Ladle.** Forge a bowl of sheet iron, line with clay 5 mm thick and dry it slowly. Preheat to dull red before use. A bent iron handle on a long rod; for 20 kg ladles, a shank carried by two people.
- **Skimmer.** A flat iron paddle used to hold back slag; preheat.
- **Tongs and a lifting yoke for crucibles** (A09 Ch2A).
- **Moisture dish.** A small iron pan and a spirit lamp or hot plate to dry a sand sample on the balance (Section 9.8).
- **Vernier or dividers and a steel rule** for checking the casting against the pattern card.

## 6. Substitutions
| If missing | Substitute | Cost or risk |
|---|---|---|
| Clear pine pattern wood | Hardwood laminated from three layers; plaster; fired clay patterns; casting from an existing broken part | Hardwood cuts slowly; plaster is brittle; clay patterns shrink on firing and must be oversized by 10–15 % (test) |
| Shellac | Several coats of thin pine-resin varnish; beeswax rubbed hot | Slower to dry; may stick the sand if too tacky |
| Bentonite (the Original's "bentonite substitute") | Fireclay, or any dry plastic clay; add 1–2 % flour paste for dry strength | Test the sand: Section 9.8 |
| Shrink rule | Multiply by 1.01 on paper before cutting | Works for any metal if the factor is changed |
| Split pattern | One-piece pattern bedded into the drag with the parting plane at the widest face; "bedding in" | Needs a flat back; the shape of the parting line becomes cut work |
| Core box | Hand-modelled sand core on a flat plate, baked in the oven | Sizes vary; allow 1 mm extra |
| Core binder (oil) | Flour paste or dextrin | Weaker; keep cores small and fully dried |
| Chaplets | Short nails of the same metal as the casting | The nail may not fuse; fine for non-load faces |
| Parting powder | Dry fine sand, clean wood ash | Rougher surface |
| Weights | Sacks of stones or scrap iron, a loaded sled | Count the weight by balance, not by eye |
| Ladle liner clay | Burnt brick dust and fireclay | Test small |

## 7. Procedure

### Standard conditions (a workshop with a furnace, seasoned wood, two flasks, a sand mix and at least three trained people)
**A. Design the part for casting (do this before touching wood).** Draw the finished part with dimensions. Choose the parting plane at the widest section and flat if possible. Add 3 mm to every surface to be machined (more on faces that will be uppermost in the mould, where dross collects). Give 2° draft to every face parallel to the lift. Make inside corners with 3–6 mm fillets. Keep walls within 2:1 of each other (Original R6.3); the pulley rim cast with 3 mm of machining stock is 11 mm thick, not 8 mm. In modulus terms (volume ÷ cooling surface, Section 9.6) the cored hub (0.62 cm) is only 1.1 times the as-cast rim (0.55 cm) and 2.3 times the spoke (0.27 cm), so the thin spokes freeze long before the hub.

**B. Make the pattern.** Cut the wood so the grain runs along the long dimension of each piece. Plane to the shrink-rule dimension. Split patterns: two halves pinned with two dowels set 15–20 mm from the edge on the parting plane. Core prints: add a print of at least 25 mm at each end of a hole and taper them 2° (a core print is a cylinder that locates a sand core). Seal with two or three coats of shellac; sand between coats; leave two days to dry; wax or lampblack the surface. Paint prints black, machined faces red, and write the pattern card (material, shrink used, weight, pour temperature, pattern-maker, date).

**C. Prepare the sand.** For 100 kg, mix 88–92 kg of dry sand with 8–12 kg of dry clay (Table 9.8). Mix dry, then add 3–5 kg of water by sprinkling while turning with a shovel. Test: squeeze a handful; it should hold the shape of the fist and break cleanly in two, not crumble or smear. Check moisture by drying a 200 g sample (Section 9.8). For iron add 2–5 % facing (charcoal dust) to the face sand only. Riddle the face sand through a 3 mm sieve.

**D. Ram the drag.** Place the drag upside down on the moulding board, pattern half face-down in the middle, parting powder on both. Riddle 25–40 mm of facing sand over the pattern; pack by hand around it; fill with backing sand in layers of about 50 mm, ramming each layer with the peen near the pattern and the butt in the open areas; keep the rammer 15 mm clear of the pattern surface. Strike off level. Place a second board and roll the drag over. Remove the first board.

**E. Ram the cope.** Dust the parting plane with parting powder. Set the other half of the pattern on its dowels. Place the cope on its pegs. Place the sprue pin 25–40 mm from the pattern edge and riser pins over the hub or the last-to-freeze region. Riddle facing sand, backing sand, ram, and strike off. Vent through the cope with the vent wire to about 10 mm above the pattern (Section 9.8: 25 mm spacing). Pull the sprue and riser pins; cut a funnel (pouring basin) on top of the sprue.

**F. Draw the pattern.** Lift the cope off to one side; wet the edge of the pattern slightly with a brush; rap each half lightly in two perpendicular directions (so the cavity widens by about 0.3–0.5 mm) and lift straight out. Repair loose sand corners with the slick and a dab of damp sand. Cut the gate (runner) from the sprue bottom to the cavity: choke area 1.5–2.0 cm² (14–16 mm round) for the 6 kg pulley pour (Section 9.6). Blow loose sand out with the bellows. Place the core on its prints.

**G. Close and weight.** Replace the cope. Weight the cope with at least 1.5 times the uplift of Section 9.5, less the weight of cope sand and flask. For the pulley with 15 cm head: about 37 kg of extra weight (Section 9.5). Clamp the flasks together with wedges or clamps so they cannot slide.

**H. Melt.** Charge by weight with the melt allowance of Section 9.10; keep a record of the weights and temperatures. Preheat the ladle to dull red and skimmer to hot. Have the moulds closed and weighted before the metal is tapped (Section 9.11).

**I. Pour.** Skim slag. Carry the ladle to the mould within one minute (loss 17–41 K per open-ladle minute, Section 9.9; spokes freeze in 9–17 s once the metal touches them). Keep the sprue full throughout; pour in one smooth stream in 3–6 s for a 6 kg pour; stop when the risers show metal. Do not touch the weights for at least an hour.

**J. Cool, shake out, fettle.** Leave small iron castings in the sand at least one hour and thick ones overnight; aluminium and brass can be taken out when below visible red. Knock off the gate and risers with a hammer; chip the sand skin with a wire brush. Inspect (Section 10). Weigh; compare with the predicted casting weight and the pattern card.

### Resource-constrained conditions (one person, few tools, one flask, no shrink rule)
- Make a **one-piece pattern** with a flat back (a "flat-back" part, such as a wheel half or a bracket) and bed it in the drag sand with the back flush with the parting plane. No dowels needed.
- Use a **single flask** and an open-faced mould for simple plates (stove-door furniture, weights, forge anvils' "pig" bases): a depression pressed into damp sand, filled by pouring from a ladle; the top surface is rough but no cope is needed. Add 5 mm to the thickness for dross scraped off after.
- **Weight** the cope with sacks of stones counted on the balance; do not rely on the eye.
- **Check shrink** by casting one sample bar 200 mm long and measuring it cold: shrink % = (pattern length − casting length) ÷ pattern length × 100. If the number is not within 0.3 % of 1.0 (for iron), mark the real number on the pattern card.
- **Cores** are hand-modelled and baked on the fire's edge (Section 9.8 note); keep holes below 25 mm diameter and cast them solid if the hole can be drilled instead.
- **Aluminium** is the forgiving first metal: 0.47 kg of charcoal per kg at 8 % efficiency (Section 9.4), 740 °C pour, small ladle, low uplift (8–20 kgf for the pulley), no cupola needed. Practise on aluminium, then on bronze, then on iron.

### Emergency conditions (a broken part must be replaced this week)
- **Copy the broken part.** Fit the pieces together, bed the part in the drag, ram the cope, draw, and fill with metal of the same family. Use a larger mould allowance: the pattern is a worn, scratched, already-shrunk part. The new casting will be 1 % smaller than the old part. If the dimension matters, add a shim to the pattern or machine the mating part.
- **Cast oversize and machine down** by 3–5 mm.
- **Take the first ladle as a test**: pour a plate and a test bar before the real mould; break the bar (grey iron should break with a grey, finely granular fracture; white, silvery fracture means the iron is too hard to machine and needs reheating and slow cooling).
- Use **aluminium or bronze scrap** for anything that is not a high-load or high-temperature part; cast iron only if the machine shop (R7 to R10 of the Original) can finish it.
- **Do not cut corners on drying and preheating**; an emergency does not change steam physics.

### Last-resort conditions (no furnace, no sand, no time)
- **Forge or file the part from bar**, or fix the broken casting by brazing (R16 of the Original) or by a riveted plate.
- **Ingot and slab casting.** Even without patterns, pouring bronze, brass or aluminium scrap into an open sand tray gives an ingot that can be forged or hammered into plate. This does not need a cope, risers or vents but still needs a dry tray and a clear pouring zone.
- **Use the broken casting as a pattern** the moment a furnace exists again; keep the pieces.

## 8. Drawings
- **A09-F13** Half-section of the 200 mm flat-belt pulley pattern showing the parting line, 2° draft, the 1 % shrink and 3 mm machining allowance, and the 25 mm core prints (development/illustrations/A09/A09-F13-pulley-pattern-half-section-20261204T180000Z.svg). Dimensioned; the 2° draft is to scale, other features at 3 px per mm.
- **A09-F14** Cope uplift in kgf against sprue-head height for bronze, grey iron and aluminium, with the weight of cope sand and flask marked (A09-F14-cope-uplift-vs-sprue-head-20261204T180000Z.svg).
- **A09-F15** Ladle temperature loss against time (three emissivities) with the 8 mm thin-section freezing-time band (A09-F15-ladle-cooling-vs-rim-freeze-time-20261204T180000Z.svg).
- The Original's two-flask text drawing and ladle sketches are not redrawn here.

## 9. Measurements and formulas (with worked examples)

### 9.1 Pattern allowances: shrink, machining, draft, core
**Pattern dimension = (finished dimension + machining allowance) × (1 + s/100)** for outside dimensions; for a hole, the **core** dimension = (cast hole size) × (1 + s/100), where the cast hole size is the finished bore minus twice the machining stock.

Table 9.1 (script section 1A) shrink factors (recalled; the Original's table is in Part 3.2):

| Metal | Linear shrink s | 200 mm finished → pattern | A 1,000 mm nominal mark on a shrink rule |
|---|---|---|---|
| Aluminium | 1.3 % | 202.60 mm | 1,013 mm |
| Bronze | 1.5 % | 203.00 mm | 1,015 mm |
| Brass | 1.5 % | 203.00 mm | 1,015 mm |
| Grey iron | 1.0 % | 202.00 mm | 1,010 mm |
| Cast steel | 2.0 % | 204.00 mm | 1,020 mm |

Heavy sections and sand moulds that resist contraction shrink less than the table; a long thin casting that is free to move shrinks more. The table is an average; a test bar (Resource-constrained conditions) gives the local number.

**Worked example: the flat-belt pulley (Original R6.1), script section 1C.** Finished rim OD 200, 3 mm machining on each side → 206 mm; × 1.01 → **208.06 mm**. Finished width 60 plus 2 mm each face → 64; × 1.01 → **64.64 mm**. Bore finished 25, cast 19 (3 mm stock per side); core diameter 19 × 1.01 = **19.19 mm**. Draft 2° on a 32 mm half-depth rim: 32 × tan 2° = **1.12 mm** at the parting plane (Original: about 1.1 mm). Draft table (script section 1B): 1° = 1.75 mm per 100 mm; 1.5° = 2.62; 2° = 3.49; 3° = 5.24. The Original's "1° ≈ 1.7 mm, 3° ≈ 5 mm" is right.

**Worked example: handwheel 150 mm (Original R6.2).** Rim OD 150 + 6 = 156 mm × 1.01 = **157.56 mm**; bore cast 14 mm, core 14 × 1.01 = **14.14 mm**; finished bore 20 mm leaves 3 mm per side.

### 9.2 Casting weight and pour weight (a correction to Original R6.1)
Volume of a ring = π/4 (D_o² − D_i²) × L. Cast iron 7.2 g/cm³ (recalled; the Original also uses 7.2).

Finished pulley (script section 2): rim 290 cm³ = 2.08 kg; hub 88 cm³ = 0.64 kg; four elliptical spokes averaged between 20 × 10 mm at the hub and 16 × 8 mm at the rim over 67 mm = 35 cm³ = 0.25 kg. Total **2.97 kg**; the Original gives about 3.1 kg, agreeing within 5 % (the 1.5 mm crown ignored here).

As-cast pulley: the 3 mm machining stock on the rim OD makes the cast rim 11 mm thick (OD 206, ID 184), not 8 mm; the hub is 50 mm OD × 64 mm with a 19 mm bore. Rim 3.11 kg, hub 0.77 kg, spokes 0.25 kg: **4.13 kg as cast**, 1.39 times the finished weight. With gates, sprue and risers adding 40–70 % (Original) the **pour weight is 5.8–7.0 kg, about 6.4 kg**, and not "about 5 kg" as Original R6.1 states from the finished weight. The pour weight is 13–29 % low. The casting yield (casting ÷ poured) is 0.59–0.71.

Handwheel (script section 2): rim 0.32 kg, hub 0.12 kg, spokes 0.05 kg = 0.49 kg as cast; at +40–70 %, 0.69–0.84 kg poured. The Original's 0.7 kg is consistent. The 0.7 kg is the fraction that goes into a small crucible; the arithmetic is the same as for the pulley.

Melt loss (iron 3–5 %, ASSUMED): charge **6.6–6.7 kg** of iron to pour 6.4 kg. Keep the sprue, gates and risers, break them up and remelt: they are about 30–40 % of the pour.

### 9.3 Pattern wood movement
Pine moves about 0.20–0.25 % of its tangential width for every 1 % change in moisture content (recalled; unverified for local pine). A 208 mm board across the grain:

| Moisture swing | Move at 0.20 %/% | Move at 0.25 %/% |
|---|---|---|
| 2 % | 0.83 mm (0.40 %) | 1.04 mm (0.50 %) |
| 4 % | 1.66 mm (0.80 %) | 2.08 mm (1.00 %) |
| 6 % | 2.50 mm (1.20 %) | 3.12 mm (1.50 %) |

A swing of 4–6 % moisture across a season can move a wide pattern by as much as the entire 1 % shrink allowance. Three consequences: season the wood in the shop that holds the pattern (a month per 25 mm of thickness is a rule of thumb, unverified); seal all faces equally; build wide parts from narrow laminated strips with alternating grain; and re-check wide patterns against the cold casting each season. Patterns that live in damp sheds will not match their cards.

### 9.4 Melting energy and charcoal per kilogram of metal
Ideal heat = c_solid (T_melt − 20) + L + c_liquid (T_pour − T_melt) (script section 4; recalled constants, ASSUMED furnace efficiency):

| Metal | Pour T | Ideal heat | Charcoal/kg at 4 % | at 8 % | at 15 % |
|---|---|---|---|---|---|
| Aluminium (clean scrap) | 740 °C | 1.09 MJ/kg | 0.94 kg | 0.47 | 0.25 |
| Bronze 88/12 | 1,150 °C | 0.63 MJ/kg | 0.54 kg | 0.27 | 0.14 |
| Brass 65/35 | 1,000 °C | 0.54 MJ/kg | 0.47 kg | 0.23 | 0.13 |
| Grey iron | 1,370 °C | 1.26 MJ/kg | 1.09 kg | 0.54 | 0.29 |

(Charcoal 29 MJ/kg, recalled.) Efficiency of a hand-blown crucible furnace is likely 4–10 %; a cupola with good coke, 15–30 %, as covered in Ch2A. The table is a floor, not a promise.

**Worked example.** Pulley pour of 6.4 kg plus 4 % melt loss = 6.7 kg of iron. At 8 % efficiency: 6.7 × 1.26 ÷ 0.08 ÷ 29 = **3.6 kg of charcoal** (7.2 kg at 4 %). A 3 kg aluminium casting at 8 % uses 1.4 kg; 10 kg of bronze at 8 % uses 2.7 kg. Crucible iron at 4 % costs 1.09 kg of charcoal per kg, which is 5–8 kg of wood per kg of iron at 15–25 % charcoal yield; use the cupola for iron if one exists.

### 9.5 Cope uplift and the weight needed on top
Uplift F = ρ_metal × g × h × A_projected, where h is the vertical height of the sprue top (the metal level in the basin) above the cavity top, and A the cavity's area projected on the parting plane. Liquid densities recalled: iron 6.9, bronze 8.0, aluminium 2.38 g/cm³.

**Worked example (script section 5), 208 mm pulley, A = π/4 × 0.208² = 340 cm².** Grey iron, h = 15 cm: F = 6,900 × 9.81 × 0.15 × 0.034 = **345 N = 35.2 kgf**. Table (kgf):

| Head h | Iron | Bronze | Aluminium |
|---|---|---|---|
| 10 cm | 23.4 | 27.2 | 8.1 |
| 15 cm | 35.2 | 40.8 | 12.1 |
| 25 cm | 58.6 | 68.0 | 20.2 |

The cope: 300 × 300 × 100 mm of rammed sand at 1,600 kg/m³ is 14.4 kg, less the cavity share (1.7 kg) = 12.7 kg; plus about 3 kg of flask wood (ASSUMED) = 15.7 kgf. For iron at 15 cm head the **extra weight needed is 35.2 − 15.7 = 19.5 kg; with a 1.5 safety factor on the uplift 37 kg**. Aluminium at 15 cm head (12 kgf) is carried by the cope's own weight but add 10 kg anyway; bronze needs 25 kg without the factor.

A core is buoyant too: net uplift = (ρ_metal − ρ_core) × g × V_core. The 19.19 mm bore core (18.7 cm³) lifts 0.99 N (0.10 kgf) and is held by its prints; an 80 mm × 150 mm core (754 cm³) lifts 40 N (4.1 kgf) and needs prints of at least one diameter's length each or chaplets.

Clamping with wedges transmits the uplift to the flask and not to the weights; both are used in practice. Weights go over the cavity, not over the sprue.

### 9.6 Gating, pour time and the freeze race
Sprue exit velocity v = C_d √(2 g h) with C_d 0.5–0.8 (recalled; ASSUMED). Pour time = V_metal ÷ (A_choke × v). The choke is the smallest area in the path (usually the sprue bottom or the ingate); runner and ingate are sized from it.

**Worked example (script section 6).** 6.4 kg of iron is 0.93 L. With h = 15 cm and C_d 0.5–0.8, v = 0.86–1.37 m/s. A choke of 1.2 cm² (12.4 mm diameter) pours it in 5.6–9.0 s; 2.0 cm² (16 mm) in 3.4–5.4 s; 0.8 cm² (10 mm) in 8.4–13.5 s. The thin spokes freeze in 9–17 s (below), so 1.2 cm² is marginal and **1.5–2.0 cm² is the working choke for this pulley**. Free fall over 15 cm would give 1.72 m/s without friction (the upper bound). Sprue shape: for a constant flow the area at 2 cm head must be √(15/2) = 2.74 times the area at the 15 cm bottom; a tapered sprue prevents metal pulling away from the wall and drawing in air. The Original's "runner area about equal to sprue bottom area" works; for a non-pressurised system use runner and ingates at least 1.5–2 times the choke.

**The freeze race.** Chvorinov: t_solid = B × M², M in cm. With B 2–4 min/cm² for iron in green sand (recalled; UNVERIFIED), (script section 7):

| Section | M (cm) | Freeze time |
|---|---|---|
| Spoke 16 × 8 mm (four faces cooled) | 0.27 | 9–17 s |
| 8 mm plate (thin wall, handwheel rim) | 0.40 | 19–38 s |
| Pulley rim as cast, 11 mm | 0.55 | 36–73 s |
| 12 mm wall | 0.60 | 43–86 s |
| Hub 50 × 60 with 19 bore | 0.62 | 46–91 s |
| Solid hub 50 × 60 | 0.88 | 93–186 s |
| 25 mm bed web | 1.25 | 188–375 s |

(The solid-hub row shows what the bore does. The spoke modulus is M = ab ÷ (2(a + b)) for an a × b rectangle cooled on four faces.) Metal reaching a spoke after 9–17 s of contact with cold sand has frozen there; a pour that takes longer than the freeze time of the thinnest section risks a cold shut where two streams meet. A pour of 3–6 s through a 1.5–2.0 cm² choke is inside that limit; a ladle taking 30 s to empty a 6 kg pour through a hand-held spout will cold-shut the spokes and thin rim parts.

### 9.7 Risers: modulus and feed volume
Two tests. **(1) Freeze later:** M_riser ≥ 1.2 × M_section. A cylindrical riser with height = diameter, top and side cooled, has M = D/5. **(2) Feed enough metal:** the riser must supply the shrinkage volume of the part it feeds, and a sand riser delivers only about 14 % of its volume (recalled, UNVERIFIED): riser volume ≥ shrink_V × V_section ÷ 0.14.

**Worked example (script section 7): the cored hub of the pulley, V = 100.8 cm³, cooling area 163.7 cm², M = 0.62 cm.** The Original's rule is a riser of about two-thirds the diameter of the section (33 mm for a 50 mm hub). Test 1: M_r = 33/5/10 = 0.66 cm; ratio to hub 1.07 (needs 1.2): marginal. Diameter needed: 1.2 × 0.62 × 5 × 10 = **37 mm = 0.74 × the hub OD**. Test 2 for volumetric shrinkage (recalled: aluminium 6.6 %, bronze 6.0 %, brass 5.5 %, grey iron about 1 % net after graphite expansion):

| Metal | Feed volume | Riser volume | Riser D = H | Ratio to hub OD |
|---|---|---|---|---|
| Aluminium | 6.7 cm³ | 48 cm³ | 39 mm | 0.79 |
| Bronze | 6.0 cm³ | 43 cm³ | 38 mm | 0.76 |
| Brass | 5.5 cm³ | 40 cm³ | 37 mm | 0.74 |
| Grey iron | 1.0 cm³ | 7 cm³ | 21 mm | 0.42 |

So for the non-ferrous metals the 2/3 rule falls short by about 10 %; use **0.75–0.8 × the section diameter** and place the riser directly on the hub with a neck at least 0.6 times the riser diameter. For grey iron the volume test is satisfied by a small riser, but the modulus test still wants 0.74, so use 0.75 for safety until a local test casting shows a small one is enough. Because the rim and spokes also feed the hub in practice, these values are upper bounds; the ones in the Original are a lower bound.

### 9.8 Moulding sand: mix, moisture, flask size, steam, vents
**Mix per 100 kg (script section 8).** 92 kg sand + 8 kg clay + 3 kg water; 90 + 10 + 4; 88 + 12 + 5 (clay as dry weight; water is on top). Face sand for iron adds 2–5 % charcoal dust. Strength tests: squeeze a handful (should hold and break cleanly); drop the squeezed lump from 30 cm (should break into 2–3 pieces, not powder); press a thumb in (should leave a smooth print, not stick).

**Moisture by drying.** Dry a weighed sample: 200 g green sand dried to 190 g has lost 10 g, which is 5.0 % of the wet weight and 5.3 % of the dry weight. Aim at 3–5 % (Original); adjust by mixing with dry sand or by wetting.

**Flask size.** Flask length and width ≥ pattern + 2 × (30 to 40) mm; the 208 mm pulley needs 268–288 mm inside, so 300 mm gives 46 mm. The sand weight of a 300 × 300 × 200 mm flask is 28.8 kg, less the cavity.

**Steam to vent.** The 5 mm skin of sand nearest the cavity of a 208 × 64 pulley (face area about 1,100 cm²) is 0.88 kg of sand, holding 35 g of water at 4 %. Evaporated at 100 °C, 35 g of water makes about 60 L of steam (1.70 m³/kg). That gas must escape through the sand or the vents within seconds, or it will blow back through the metal as holes and bubbles. A 3 mm vent wire hole is 7 mm² of opening; with 20 holes (141 mm²) the average exit speed needed to pass 60 L in 10 s is of the order of 40 m/s (script section 8; an upper-bound illustration, not a pressure calculation), so more and larger vents, a drier face or skin-drying (Original step 3.5.7) are needed for thick cast-iron work. Vent every 25 mm over the cavity top, down to 10 mm above the pattern; do not pierce through the cavity face.

**Cores.** A core is baked until dry; weigh it before and after baking to check it has lost its water. Bake at a steady low heat (an oven's back, a pan on a warm hearth) so the oil binder cures and does not scorch.

### 9.9 Ladle cooling
Radiation from the open metal surface: q = ε σ (T⁴ − T_a⁴) A, with ε 0.3–0.7 (ASSUMED), T = 1,643 K, A = 100 cm² for a 5 kg ladle, c_p = 0.85 kJ/kg·K. (Script section 9.)

| ε | Loss (kW) | Rate (K/min) |
|---|---|---|
| 0.3 | 1.24 | 17 |
| 0.5 | 2.06 | 29 |
| 0.7 | 2.89 | 41 |

A 20 kg ladle with 250 cm² open surface loses 11–26 K/min. These rates include only the open surface and the first minute; a cold ladle wall can add 50–100 K in a few seconds (ASSUMED). Available superheat over the iron's liquidus (1,180–1,200 °C, recalled) at a 1,370 °C pour is about 180 K. So **one minute in the open takes a tenth to a quarter of the superheat (17–41 K of 180 K); two minutes a fifth to a half**. Slag cover, a lid on the ladle and a preheated bowl halve the loss (ASSUMED). The practical rule: tap, skim, carry and pour in under a minute. If not, return the metal to the furnace.

### 9.10 Alloy charges, losses and density checks
For a target mass M and a minor element fraction f with oxidation loss ℓ: charge of minor = f M ÷ (1 − ℓ). (Script section 10; losses ASSUMED.)

| Target | Charge | Notes |
|---|---|---|
| 10 kg of 88/12 bronze | Tin 1.22 kg (loss 2 %), copper 8.89 kg (loss 1 %); total 10.11 kg | Melt the copper, add the tin and stir, pour at 1,150 °C |
| 10 kg of 65/35 brass | Zinc 3.80 kg (loss 8 %), copper 6.57 kg; total 10.37 kg | Zinc added last by plunging; fume above 907 °C |
| 3 kg aluminium casting | Pour 4.5 kg with +50 % gating; charge 4.6–4.7 kg at 3–5 % loss | No steel, no water |

Density check by ideal mixing: 88/12 bronze 8.72 g/cm³; 65/35 brass 8.23 g/cm³ (script section 10). The handbook density of brass is about 8.4–8.5 g/cm³ (recalled), so ideal mixing under-reads by about 3 %: density sorts the families (Al 2.7, brass 8.4–8.5, bronze 8.7–8.9, copper 8.9–9.0, iron 7.2–7.9, lead 11.3) but cannot give a composition to ±1 %. Use it only to prevent mixing aluminium or lead into a bronze charge. Lead is a bearing-metal ingredient, not a casting-bronze one; keep leaded and unleaded scrap apart.

### 9.11 Production plan for one heat
(Script section 11.) A pour weight of 6.4 kg per pulley and a 4 % melt loss: a heat of 20 kg of iron makes **3.0** pulleys; 50 kg makes 7.5; 100 kg makes 15. At about 4 min per pour, 3 pulleys take 12 min of ladle work. Moulds are the long pole: at 45–90 min of two people's time each (ASSUMED), a 20 kg heat needs 3 moulds closed and weighted before the furnace is tapped, 2–5 person-hours of work before lighting. The sand for 3 flasks is 86 kg and is reused after re-tempering. Plan the day around the moulds, not the furnace.

## 10. Inspection and tests
- **Pattern check:** before moulding, measure the pattern against the pattern card with the shrink rule; check draft with the wedge; check dowel fit; check that the pattern slides out of a trial sand block.
- **Sand check:** squeeze test, drop test, moisture by drying (Section 9.8).
- **Mould check:** cavity is free of loose sand, vents are open (blow through the sprue and listen at the riser), weights and clamps in place; sprue pin tapered, basin deep.
- **Pour log:** time from tap to pour, metal colour, weight poured, head height, ambient temperature, sand moisture.
- **Casting check:** weigh, measure against the pattern card (target pattern ÷ 1.01), look for cold shuts (a thin line), blow holes (smooth round holes on the top surface), shrinkage cavities (rough hole near the hub when sectioned), warping (lay on the surface plate: R7 of the Original).
- **Break test of the gates:** grey iron's break should be grey and fine; white or mottled means hard iron (reanneal or recharge).
- **Shrink verification:** cast one 200 mm bar per heat; measure cold; record the real shrink on the pattern card.
- **Weight reconciliation:** casting plus gates plus risers plus spillage should equal the metal poured within 3 %; unexplained loss suggests metal left in the ladle or lost in the sand.

## 11. Failure modes
(Original Part 3.7 extended with the quantities of this chapter.)

| Defect | Cause | Quantity or fix |
|---|---|---|
| Cold shut / misrun | Metal too cold or pour too slow | A pour taking longer than the thin sections' freeze time (spokes 9–17 s, 8 mm walls 19–38 s) or an open ladle held for over a minute (17–41 K/min); enlarge the choke (1.5–2 cm²) and pre-heat the ladle |
| Gas holes / blow | Sand too wet (>5 %), poor venting, damp core | 35 g of water in the face skin = 60 L of steam; vent every 25 mm; skin-dry the face; check core is dry by weighing |
| Shrinkage cavity | Riser too small or neck freezes first | Riser ≥ 0.75 × section for non-ferrous (Section 9.7) |
| Run-out (metal leaks through the joint or the cope floats) | Cope weight below the uplift | Weight ≥ 1.5 × uplift less cope weight: 37 kg for the iron pulley (Section 9.5) |
| Sand wash / inclusions | Stream too fast, mould too soft | Pour into a basin and keep the sprue full; ram firmly; sprue taper |
| Warp or crack | Uneven cooling, thick-thin junction | Ribs; fillets 6 mm; slow cooling under dry sand; wall ratio within 2:1 (as-cast rim 11 mm against 8 mm spokes; hub modulus 0.62 cm against spoke 0.27 cm) |
| Rough skin / burn-on | Sand too coarse, no facing | Finer face sand, charcoal dust 2–5 % |
| Oversize or undersize casting | Wrong shrink allowance, pattern moved with moisture | Compare pattern card to cold casting; pattern wood swing of 4–6 % MC moves the pattern as much as the allowance |
| Hard iron (white) | Fast cooling in thin sections, low carbon or silicon | Slow cooling; heat to 900 °C and cool slowly; mix a share of old grey iron into the charge |
| Brass pits and a fume cloud | Zinc boiling off | Add zinc last at the lowest working temperature; work upwind |
| Explosion at pour | Wet mould, wet ladle, wet scrap, rusty hollow pieces | Dry everything; pour no scrap that has been rained on |
| Aluminium spits | Hydrogen from damp scrap or oily scrap | Dry the charge, hold the melt 5 min at temperature, skim |

## 12. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Pattern sticks in the sand | No draft, too little parting powder, pattern surface rough | Re-shellac, draft ≥ 2°, rap before lifting |
| Edges of the cavity crumble | Sand too dry, weak, or rammed too softly | 3–5 % water; clay 10–12 %; ram firmer at the edges |
| Casting heavy on one side | Pattern halves misaligned | Check dowels; flask pegs |
| Metal enters but stops early | Gate too small or blocked with slag or sand | Enlarge to 1.5–2 cm²; skim; blow loose sand |
| Heavy flash along the parting line | Cope not weighted, parting uneven | Level the drag; add weight to 1.5 × uplift |
| Casting too short in length by 1.5 % | Shrink table too small for this sand and this metal | Measure the test bar; update the pattern card |
| Casting hard under the file | White skin or white iron | Anneal or accept; use a carbide-free tool; machine the hard skin through |
| Holes on the cope face of the casting | Gas not vented, sand too wet | Vents every 25 mm; skin-dry |
| Hub has a hole or a depression | Riser too small or neck too thin | Size per 9.7 |
| Zinc cloud or white smoke from brass | Overheated | Lower temperature, add zinc last; the fume is dangerous |

## 13. Maintenance
Dry and re-temper moulding sand each use; sieve out lumps and burnt sand; replace a fifth of the heap with new sand and clay each week of heavy use. Wax, shellac and re-check patterns every season; store them dry and flat; label each pattern with the pattern card. Check flask pegs and straps for wear and keep the flask surfaces flat. Re-line ladles after each campaign; keep them dry. Keep a pattern register (pattern, metal, shrink, last use) and a pour log; retire a recipe that fails twice.

## 14. Resource use
- **Fuel:** 0.23–1.09 kg of charcoal per kg at 4–8 % efficiency (Section 9.4); 3.6–7.2 kg of charcoal (14–50 kg of wood) for one pulley's iron.
- **Metal:** pour weight 1.4–1.7 × casting weight; remelt gates and risers.
- **Sand:** 28.8 kg for a 300 × 300 × 200 mm flask; 86 kg for three flasks; about 20 % of the heap is renewed each week of use.
- **Labour:** 45–90 min of two people per mould (ASSUMED); one person for the pattern, one for sand, two to pour; three to four hands on a pour day.
- **Wood for patterns:** 2–6 board-feet per pattern; patterns last years if sealed and kept dry.
- **Clay:** 8–12 % of the sand mass plus ladle and furnace linings; the recipe test in A04.
- **Water:** 3–5 kg per 100 kg of sand; little else.

## 15. Environmental limits and context
Central Alberta winters freeze damp sand and swell damp patterns: keep sand, patterns and moulds in a heated shop; never pour into a frozen mould (ice in the sand is steam in the metal). Frost can shatter a damp clay-lined ladle. Cold air shortens the ladle time: the open-ladle loss rates above assume still air and no wind; wind adds convective loss. Summer thunderstorms and damp days are poor days to pour: the Original's rule that large castings should rest outdoors for one or two seasons (aging) applies to machine beds, not to small parts (and is marked CHECK in the Original). Brass and aluminium work should be done outdoors, upwind, under an open-sided roof with a firm dry floor; molten metal on concrete can spall it (a spall can throw splinters). Sand heaps should be kept covered, as wet and frozen heaps are hard to temper. Wood supply for patterns and charcoal is subject to the same woodlot limits as A09 Ch2A.

## 16. Risks
- **Molten metal burns and steam splashes:** leather apron, leather or wool (not synthetic) clothing, boots outside the trousers, face protection, dry gloves, a clear 3 m pouring zone, no spectators; a bucket of dry sand for spills; never pour over wet ground.
- **Run-out and floating cope:** keep faces and feet away from the mould joint; stand to the side of the flask.
- **Steam and gas:** wet moulds, wet scrap, rusty hollow parts; dry everything; never cover a hollow piece into the melt.
- **Zinc fume (metal-fume fever) and aluminium dross:** work in open air, upwind; stop if a metallic taste, shivering or headache starts; bring the person to fresh air and seek medical advice.
- **Carbon monoxide** from charcoal and coke furnaces: A09 Ch1A and Ch2A.
- **Silica dust:** keep sand damp, mask when fettling or sweeping dry.
- **Lead:** do not melt lead-bearing scrap in the same pot or area as food equipment; see the lead safety card in A09 Ch1E.
- **Heavy lifting:** a 37 kg weight set and a flask are two-person lifts; use a lever or a tackle.
- **Specialist review is needed** for every molten-metal and furnace step above before a community depends on them. The numbers here are arithmetic aids, not tested procedures.

## 17. Cross-references
A04 (charcoal, clay, bloomery, forge welding, tongs, heat treatment); A09 Ch1A (gas testing and ventilation), Ch1D (coal and coke), Ch1E (scrap density sort, lead safety card, sulphur), Ch2A (cupola, crucible and furnace; this chapter's melting section depends on it); A09 Ch2 R7 to R10 (flat surfaces, lathe, threads, to be developed) for machining cast blanks; Vol 4 Ch 5 (resins, shellac); A05 (balance and measuring); A08 for team size and rota. The Original's Part 3 and R6; the Original's Part 8 bearings (to be developed) for bronze bearing castings.

## 18. Sources and verification status
- Original Vol09 Ch2 Part 3 (3.1 to 3.7) and R6 (R6.1 to R6.3), archive copy, read 2026-12-04.
- No outside page was fetched this run. Recalled, not Source-supported: the linear and volumetric shrink values, densities of solid and liquid metals, specific heats, latent heats, melting points (grey iron liquidus 1,180–1,200 °C), charcoal 29 MJ/kg, steam density 1.70 m³/kg at 100 °C, the Chvorinov constant range 2–4 min/cm² for iron in green sand, the 14 % sand-riser feed efficiency, the 1.2 modulus ratio, pine tangential movement 0.20–0.25 % per % moisture, the sprue coefficient C_d 0.5–0.8, and the zinc boiling point 907 °C.
- ASSUMED (the numbers most in need of local measurement): efficiencies of 4–15 %, melt losses (iron 3–5 %, tin 2 %, copper 1 %, zinc 8 %, aluminium 3–5 %), emissivity 0.3–0.7, ladle open area 100 and 250 cm², gate and riser additions of 40–70 % of casting weight, sand density 1,600 kg/m³, flask wood 3 kg, moulding time 45–90 min per mould, a rammed-sand skin of 5 mm.
- Hand-checks of key results: 32 × tan 2° = 32 × 0.0349 = 1.12 mm; 208.06 = 206 × 1.01; rim volume π/4 (200² − 184²) × 60 = 289,530 mm³ → 289.5 cm³ × 7.2 = 2.08 kg; as-cast rim π/4 (206² − 184²) × 64 = 431,300 mm³ → 3.11 kg; 6,900 × 9.81 × 0.15 × 0.03398 = 345 N = 35.2 kgf; 1.26 × 6.7 ÷ 0.08 ÷ 29 = 3.64 kg of charcoal; 0.5 × 5.67 × 10⁻⁸ × (1,643⁴ − 300⁴) × 0.01 = 2.06 kW.
- Not checked: any pattern, sand, ladle, furnace, pour or casting; the real Alberta clay and sand; a second-person re-run of the script; specialist review of the molten-metal, steam and fume procedures.

Verification label: **Draft**. Calculation-checked by the author only. Not specialist-reviewed. Not physically tested.

Proposed corrections (additive, in registers/CORRECTION-REGISTER.md): C-A09-20 (R6.1 pour weight about 5 kg is low: as-cast pulley is 4.1 kg and pour weight 5.8–7.0 kg), C-A09-21 (Part 3.5 riser size "about 2/3 of the section diameter" is marginal by modulus and short by feed volume for non-ferrous metals: use 0.75–0.8), C-A09-22 (Part 3.5 step 7 "place weights or clamps": add the uplift formula and the 37 kg figure), C-A09-23 (Part 3.3 pattern wood: add the moisture movement table), C-A09-24 (Part 3.6 step 5 "within a minute or two": add ladle loss rates and rim freeze time). None edits the original.
