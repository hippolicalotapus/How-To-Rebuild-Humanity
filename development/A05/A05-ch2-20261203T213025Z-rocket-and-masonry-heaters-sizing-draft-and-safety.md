# A05 Chapter 2B — Rocket mass heaters and masonry heaters: sizing the fire, the draft, the mass and the safety margins

Status: DRAFT, calculation-checked by the author only (review/calc/A05_heaters_calc.py; output saved in review/calc/A05_heaters_calc.out.txt; 21 checks, 0 fail; figures by review/calc/A05_heaters_make_figures.py). Develops Vol05 Ch2 Sections 6 (Rocket mass heaters) and 7 (Masonry heaters) and the heater lines of Section 11 and checklist 14.2. The original text is unchanged in the archive. **Not specialist-reviewed. No heater was built, fired or measured. Not a substitute for a tested plan.** Where this chapter says "assumed" the number is a planning guess to be replaced by your own measurement. Two additive correction notes are proposed in Section 17 (C-A05-3, C-A05-4).

## 1. Purpose
The original describes how a rocket mass heater (RMH) and a masonry heater are laid out and run, and gives dimensions "from builders' references" with an [UNCERTAIN] tag. It gives no way to check whether a design suits a given building, how long the bench may be, how hot a surface gets, or why the warnings it lists (bench too long, chimney cold, closed damper) are true. This chapter supplies those checks as arithmetic you can do with a pencil, so that a builder can size a heater to a heat load, see which dimensions the draft allows, set the first-year burn schedule, and find the safety limits before lighting anything.

## 2. Principles
- **Both heaters trade peak power for storage.** A hot, short fire puts a lot of heat into a mass; the mass gives it back slowly. The fire stays clean (little creosote and CO) because it is hot and well supplied with air, which a damped stove cannot manage.
- **Energy first.** Wood heat value, 14.3 MJ per kg of air-dry (20 % moisture) wood (18.5 MJ/kg dry × 0.8 − 2.44 × 0.2; the original says 14–15). Delivered heat = wood mass × 14.3 × efficiency. The efficiency 0.70–0.85 is the original's [UNCERTAIN] figure; this chapter uses 0.75.
- **Draft is the engine.** The only thing that moves the gas is the difference in weight between hot and cold gas columns. A rising hot column (riser, chimney) helps; a falling column (the gap between riser and barrel) hurts. Every bend and every metre of duct costs pressure. Section 8 does the sum.
- **The mass sets how big a burn it can take.** Burn too large for the mass and the surface gets hot enough to burn skin; too small and the house is cold by morning (Sections 9–10).
- **Carbon monoxide is the failure that kills.** Everything about the commissioning order, the alarm and the damper rule exists for it (Section 14, and Ch2A Section 9.6 for the room-air arithmetic).

## 3. Prerequisites
A01 Chapter 3 (wood moisture, cord mass, heat value) and Chapter 4 (stoves, chimneys, carbon monoxide). Vol 4 Chapter 3 and A04 clay chapter (firebrick, cob, shrinkage). A05 Ch2A (charcoal, CO bounding). A02 or B02 for the building's heat loss (a UA figure in W/K; Section 6 shows a quick way if you have none). Ability to use a level, plumb line and tape; to mix clay and sand and test a brick; to read a thermometer on a pole.

## 4. Materials and conditions of use
| Condition | What it means here | Materials |
|---|---|---|
| **Standard** (supplied) | Firebrick, steel drum, steel or masonry chimney, CO alarm | As the original Section 6.3 |
| **Resource-constrained** | Local clay, sand, rubble, salvaged drum and pipe | Section 11 |
| **Emergency** | Cold now, no time for a bench | A drum-and-riser fired outdoors or in an open shed for warmth, with the chimney out of the building (Section 15) |
| **Last-resort** | Nothing built; need a warm room tonight | Heated stones or bricks beside a fire, never a sealed room with coals (Section 15) |

## 5. Tools and how to make them
- **Water level** (clear hose with water; level to within 2 mm over 6 m) to set the 1–2 cm/m duct slope.
- **Plumb line** and **straightedge**. A rounded stick the size of the duct pulled through the cob while it is wet makes a smooth duct (a **former**, see A04 for forming).
- **Pole thermometer:** a metal probe thermometer on a wooden pole, to read gas at the chimney base. If none: a candle flame and a strip of paper at the feed show direction of draft only, not temperature.
- **Stack scale:** hanging balance or pole-and-counterweight to weigh each burn (Ch2 Section 1.1 in the original).
- **Burn gauge:** mark a stick with the burn size in kg by weighing; every burn is laid out to the mark. Without a scale: a standard bundle (tied length and girth) counted per burn; weigh one bundle once.
- **Substitutes:** a masonry thermometer is not needed; the hand test is not allowed above 44 °C (Section 10, burn table).

## 6. Sizing the heater to the building
**Formula.** Daily heat need Q = UA × ΔT × 24 h. Wood per day m = Q / (14.3 MJ/kg × η). Burns per day = m / burn size.

UA (W/K) is the building's total heat loss per degree. If you do not have it, take the heater's rated reach from the table below.

**Worked example (script section 2).** Design day −30 °C outside, 20 °C inside, ΔT 50 K, η 0.75.
| UA W/K | Heat need MJ/day | Wood kg/day | Burns of 10 kg |
|---|---|---|---|
| 60 | 259 | 24 | 2.4 |
| 100 | 432 | 40 | 4.0 |
| 150 | 648 | 60 | 6.0 |
| 200 | 864 | 81 | 8.0 |

At three burns of 15 kg a day, the largest building a single 15 cm RMH can cover on a −30 °C day is UA ≈ 112 W/K (script). That is a small, well-insulated building: a rough count for a 6 × 6 m single room (R-20 walls, R-40 roof, 4 m² of windows, 0.5 air changes per hour) gives about 45–60 W/K by hand arithmetic not in the script; measure or compute yours with A02/B02. The original says an RMH is "best for small buildings"; the arithmetic agrees and says how small. A larger building needs a larger heater or more than one; do not scale a 15 cm RMH up casually (Section 8).

## 7. The fire: how much air and how hot
**Stoichiometric air.** For dry wood assumed C 50 %, H 6 %, O 43.5 %: oxygen needed 43.1 mol per kg, air 5.94 kg per kg of dry wood (script section 1). Real fires use more: write λ for the ratio of actual to stoichiometric air.

**Worked example.** A burn of 6.7 kg/h of air-dry wood (10 kg in 1.5 h, within the original's 1–3 h) is 5.4 kg/h of dry wood. At λ = 2 the air is 64 kg/h and the flue gas about 19.6 g/s; fire power 26.6 kW.

**Why λ matters.** The same fire gives a riser exit of about 1300 °C at λ 1.5, 1030 °C at λ 2, 710 °C at λ 3 and 550 °C at λ 4 (script; all assume 15 % of the heat is lost from the riser, which is itself an assumed figure and real riser temperatures are not given in the original). Too much air cools the riser below the temperature at which smoke and CO burn out. The sign of the effect is certain; the numbers are a model. In practice: the fire should roar, the flame should leave the feed mouth horizontally, and the stick layout should leave no gap that lets air bypass the fire.

**Air drawn from the room.** At λ 2 and 6.7 kg/h the heater takes about 56 m³/h from the room, far above the original's 10–20 m³/h for an indoor stove. A tight house cannot supply it. Bring air from outdoors in a duct to the feed mouth, or open a window; do not rely on leaks (see Section 14).

## 8. The draft budget and the bench length
**Formulae.** Gas density ρ = P M / (R T); P ≈ 93.8 kPa at 650 m (assumed site elevation), M = 0.0295 kg/mol, R = 8.314. Buoyancy of a column of height h and temperature T: Δp = g h (ρ_room − ρ_gas). Net draft = riser + chimney − barrel-gap column. Losses = Σ K × ½ ρ v² (inlet, turns, bends, duct friction f ≈ 0.035 assumed for rough cob, chimney).

**Worked example (script section 3).** 15 cm round duct, area 177 cm². Riser 1.1 m, barrel gap 0.85 m, chimney 3.0 m, three bends, burn 6.7 kg/h, λ 2, bench-to-gas heat transfer U 12 W/m²K (assumed). Gas leaves the riser at about 1030 °C, the barrel at 610 °C, the bench at 184 °C. Draft 13.9 Pa, losses 14.7 Pa: the margin is −0.8 Pa.

**What this means.** The design is draft-limited: the system cannot sustain a 6.7 kg/h burn with a 5.5 m bench in this model, so the flow, and with it the burn, settles lower. A negative margin is not a prediction of failure at 5.5 m; it shows that a 15 cm system sits near the edge of what draft can carry, so a longer bench, a shorter chimney, a cold chimney or an extra bend tips it into smoke at the feed. The original says exactly this ("bench too long"); the figures make it specific:

| Bench length m | Exhaust °C | Draft Pa | Losses Pa | Margin Pa | Share of fire to bench % |
|---|---|---|---|---|---|
| 2 | 386 | 20.8 | 15.3 | +5.6 | 19 |
| 4 | 249 | 16.7 | 14.8 | +2.0 | 31 |
| 5.5 | 184 | 13.9 | 14.7 | −0.8 | 36 |
| 8 | 117 | 9.9 | 14.8 | −4.9 | 42 |
| 12 | 68 | 6.0 | 15.4 | −9.3 | 46 |
| 20 | 44 | 3.6 | 17.2 | −13.6 | 48 |

(Figure A05-F06 plots the margin and exhaust temperature.) The trade is plain: a longer bench takes more of the fire into the mass (36 % at 5.5 m, 46 % at 12 m) but cools the gas, which weakens the draft, until the margin is negative. A short bench is hot at the exhaust (386 °C at 2 m: wasteful, and a chimney fire risk).

**Sensitivity (script).** With U of 6, 12 or 20 W/m²K the exhaust at 5.5 m is 327, 184 or 97 °C and the margin +3.4, −0.8, −5.4 Pa. The model is therefore most uncertain exactly where the answer matters. **Use the table to understand the shape, never to certify a length.** The tested rule is the original's: 5–6 m for a 15 cm system, and a tall, warm chimney if you go longer.

**Do not scale up casually.** Doubling the diameter quadruples the area and the gas flow it can carry, but the draft per metre of height does not quadruple. Stay at 15 cm until a dozen good fires (original).

## 9. The barrel and the walls near it
**Barrel surface temperature.** The barrel area is 1.83 m² (57 cm × 88 cm, top included). Surface losses: radiation (emissivity 0.8 assumed) plus convection (8 W/m²K assumed). If the barrel takes 20 %, 30 % or 40 % of the 26.6 kW fire, its surface settles at about 180, 235 or 275 °C (script section 4).

**Wall near the barrel.** The radiant flux onto a wall facing the barrel is bounded by the infinite-cylinder view factor F = r/d (r = barrel radius 0.285 m, d = distance from the barrel axis). That overstates the flux for a finite barrel, so it is an upper bound. The steady surface temperature of a bare wall (absorptivity 0.9, convection 8 W/m²K assumed) is:
| Barrel °C | 0.3 m | 0.6 m | 1.0 m clear |
|---|---|---|---|
| 250 | 105 | 79 | 63 |
| 350 | 172 | 132 | 102 |
| 450 | 250 | 196 | 155 |

**Findings.** (a) At the barrel temperatures the model predicts (up to 275 °C), a bare wall 1 m away reaches about 70 °C: the original's 1 m rule is reasonable. (b) A barrel that glows or reaches 350 °C needs more than 1 m or a shield, because 102 °C steady on wood is not acceptable. (c) The original allows 60 cm "only with a stone or clay shield": at 0.6 m from a 250 °C barrel a bare wall reaches 79 °C, and a shield is needed for any combustible wall. (d) A non-combustible wall (brick, stone, cement board on air gap) removes the question. Fire-code clearances for your jurisdiction are not checked here; no code was consulted.

## 10. The thermal mass: bench and masonry heater
**Storage formula.** Heat stored Q = m c ΔT; mean temperature rise = heat delivered to the mass ÷ (m c). Mass density 1700 kg/m³ and c 900 J/kgK for clay-sand are assumed (not measured).

**Worked example — rocket bench (script section 5).** Bench 5.5 m × 0.55 m × 0.50 m with a 15 cm duct: 1.42 m³, 2,410 kg, 2.17 MJ/K. A 10 kg burn delivers 107 MJ (η 0.75); if 70 % goes to the bench, its mean temperature rises 35 K (52 K at 15 kg, 17 K at 5 kg). That sets the burn size by the mass: a 1–2 t bench taking 10 kg burns is at the upper end of what keeps the bench surface near the original's 40–90 °C.

**Worked example — masonry heater (script section 5, lumped model).** Assumed: 2,000 kg of brick, c 900, 6 m² surface, 9 W/m²K, one 10 kg burn a day (114 MJ at 80 % kept). Time constant C/UA = 9.3 h; mean surface rise 25 K; surface peaks at 84 °C and sinks to 26 °C with one burn a day. With the same wood split into two half burns twelve hours apart the peak is 60 °C and the minimum 33 °C (mean 45 °C either way). A burn of 5, 10, 15 or 20 kg once a day peaks at 52, 84, 115 or 147 °C. To keep the peak at or under 60 °C with one 10 kg burn a day the model needs about 3.2 t of mass at that surface ratio.

**Wall thickness and release time.** For a slab heated on one side, time constant τ ≈ 4L²/(π²α), α = 4.3×10⁻⁷ m²/s (brick, assumed): 10 cm 2.6 h, 20 cm 10.4 h, 30 cm 23 h. The original's "12–24 hours" release corresponds to walls of about 20–30 cm effective thickness; thin walls give up their heat in a few hours.

**Contact burn limits (source-supported, secondary).** BS EN 13202, as tabulated in a 2010 conference deck (Arora, Medora, Pinnangudi, IEEE PSTC; read in full 2026-12-03), gives the temperature at which touching ceramics, glass or stone becomes an injury hazard by contact time:
| Contact time | 1 s | 10 s | 100 s | 1,000 s | 10,000 s |
|---|---|---|---|---|---|
| Ceramics, stone, glass | 80 °C | 66 °C | 56 °C | 47 °C | 44 °C |
The same deck: pain begins at about 47.5–48.5 °C; lowest temperature to damage epidermis is 44 °C held 6 h; above 70 °C injury outruns the body's reaction on a high-heat-capacity surface. So the original's statement that a masonry heater surface of 40–90 °C is "gentle to sit against" is true only of the low end. A person who rests against 60 °C for a minute is burned; a child, an infant, someone asleep or impaired is at higher risk. The original text is correct as a description of surface range and wrong as a comfort claim at the upper end (C-A05-3, Section 17). Design for a peak at or under 55 °C where anyone can lean, or fence the hot face.

## 11. Construction: standard, then resource-constrained
**Common first steps.**
1. Choose the site: ground slab or floor that can carry the mass (the 2.4 t bench over a 5.5 × 0.55 m footprint of about 3 m² is about 0.8 t/m²; a masonry heater of 2–3 t on a 1 m² footprint is 2–3 t/m²). Check the floor against A06 (loads, when drafted); a wood floor needs engineering you cannot do from this book alone. On doubt, build on the ground.
2. Build the dry-stacked test unit outdoors (original 6.4) and fire it. A rocket roars.
3. Dry-fit the path, check slopes with the water level.
4. Mud the bench in 5–10 cm layers, tamped, around a former or the actual duct; dry slowly (Section 12 below, drying).

**Standard materials.** Firebrick (feed, tunnel, riser liner), perlite-clay or burnout brick for riser insulation, steel drum, clay-sand bench, steel or masonry chimney.

**Resource-constrained route (no purchased parts).**
- **Firebrick:** fired clay brick made as in A04 (check heat tolerance by a small test fire first; ordinary brick spalls near the tunnel at white heat; replace the first liner as needed).
- **Riser insulation:** sawdust-clay "burnout" bricks (sawdust mixed into clay, fired so the sawdust burns out and leaves air pockets) or dry wood ash packed behind the liner. Ash conducts little heat when dry and must stay dry.
- **Barrel:** salvaged steel drum, burned out outdoors first. A fired-clay or stone dome can replace it, but build it only to a tested plan.
- **Chimney:** steel pipe, or a clay-and-brick stack; lined, insulated, above the roof ridge.
- **Bench mix:** one part clay to three of sand, tested by a brick that does not crack on drying; add chopped straw if shrinkage cracks appear.
- **No level:** the water level (Section 5).
**Masonry heaters** are different: they are built to a proven plan (contra-flow or bell), not from a description. A person with no plan has two safe options: study a surviving heater or brick chimney core and measure it, or build a rocket heater, which has fewer joints and can be tested as a pile first.

## 12. Drying, commissioning and the first fires
**Water in a new bench.** A tamped clay-sand mix at 15 % water by dry mass (assumed) holds about 360 L in this bench (dry mass 2,410 kg), needing 816 MJ to evaporate. At 5, 10 or 15 L/day lost it takes about 72, 36 or 24 days to dry. The original's "several weeks" is correct; the arithmetic says it can be ten weeks in a cold, damp room. Heat in the ducts should be gentle at first: a 20-minute fire of 1.5 kg of wood gives about 17 MJ (80 % kept), a mean bench rise of about 8 K, and could drive off at most 7.6 L if all of it went into drying. Keep the early fires short and small (the original: 15–20 minutes, once a day, two weeks) and raise gradually. A fire hot enough to make steam in the mass is where cracks come from.

**Commissioning tests (all before the heater is used for warmth).**
1. Roll-of-paper test: the flame at the feed should lean horizontally into the tunnel at once.
2. Smoke test at every joint with incense: no leak.
3. CO alarm: on, tested, sited as in A01 Ch4 and the original Section 11.3.
4. Two-hour fire: look for glowing metal, hot spots on the wall, cracks.
5. Chimney base thermometer: exhaust should be above the chimney dew point; if it is below, shorten the bench, insulate the chimney or burn hotter (Section 13).
6. Record: wood weighed, burn time, exhaust temperature, room temperature before and after.

## 13. The chimney and the cold
**Dew point of the flue gas.** Burning 1 kg of air-dry wood makes 35 mol of water (24 mol from hydrogen and 11 mol from the wood's moisture). At λ 1.6 water is 11.8 % of the flue gas by moles, giving a dew point of 48 °C at 93.8 kPa; at λ 2, 44 °C; at λ 3, 37 °C (script section 1). Flue gas cooled below its dew point deposits water and, with the creosote vapours that cool on the same surface, a corrosive brown liquid.

**Chimney wall temperature.** Gas at 80 °C, outdoors −30 °C, film coefficients 10 inside and 25 W/m²K outside (assumed), insulation conductivity 0.04 W/mK (assumed, mineral wool). Inner wall temperature:
| Insulation | 0 mm | 25 mm | 50 mm | 100 mm |
|---|---|---|---|---|
| Inner wall °C | 1.4 | 66 | 72 | 76 |
Uninsulated pipe outdoors in an Alberta winter runs at roughly the outside temperature plus a few degrees and condenses all the time; 25 mm of insulation is enough to put the inner wall above the 48 °C dew point in this bounding calculation. (The gas itself cools as it rises, so this is optimistic for a tall exterior chimney.) The original's warning to run the chimney up through the heated building, or insulate it thickly, is supported.

## 14. Running it and using it safely
- Burn **dry** wood, 3–6 cm diameter sticks, weighed to the burn gauge. Damp wood cools the riser.
- **Burn hot and open; never damp the air.**
- **Never cap the feed or chimney while any glow remains.** A sealed system with hot coals makes CO that has only one way out.
- **Masonry heater damper:** rake the coals to grey ash and close only when all coals are cold. If unsure, leave it open and accept the loss.
- **Room air:** deliver outside air to the feed mouth (Section 7); a window open 2 cm does not supply 56 m³/h.
- **CO alarm** at the sleeping area and in the room. Without one, treat an unexplained headache with the heater lit as an alarm.
- **Ash:** metal bucket, outdoors, left for two days before it goes anywhere near wood.
- **Never leave a lit heater with children or animals unattended.**
- **Hot surfaces:** fence the barrel and any masonry face above 55 °C.

## 15. Four operating conditions
| Condition | Plan |
|---|---|
| **Standard** | 15 cm RMH or tested masonry plan, tested outdoors first, firebrick liner, insulated chimney in the heated space, CO alarm, burns weighed and logged. |
| **Resource-constrained** | Local brick and clay; test fire the brick; burnout brick or dry ash for the riser; salvaged drum; water level for slope; drying 5–10 weeks; no alarm means the headache rule and a vented chimney path checked by smoke each day. |
| **Emergency** | A drum-and-riser fired outdoors or in an open-sided shed as a radiant source you sit near, its chimney outside any enclosed space; no bench, so no drying wait. Do not move it into a closed room or shelter. |
| **Last-resort** | Heat stones or bricks (by the fire outside) and bring them in wrapped: a hot-stone bed, not a fire. Heat the stones in a fire outdoors, let any flame and smoke clear, wrap them in cloth and bring them in; how much heat a stone holds depends on its mass and temperature and was not computed here. No coals, no sealed room. |

## 16. Failure modes and troubleshooting
| Symptom | Likely cause | Check, fix |
|---|---|---|
| Smoke at the feed | Draft margin negative: bench too long, chimney cold or short, extra bend, wind down the chimney, wet wood | Prime the chimney; measure exhaust temperature; shorten bench or insulate chimney; Section 8 table |
| Fire sputters | Sticks too thick or wet; air short | Thin dry sticks; supply outdoor air; Section 7 |
| Barrel glows | Fire too big for gap; gap too small; riser too tall | Smaller burn; open the gap; barrel at glow is above 450 °C and walls must be shielded; Section 9 |
| Bench cold | Duct blocked or leaking; short fires | Clean; seal with clay slip; extend burn |
| Bench cracks | Fast drying or heating | Keep early fires small (Section 12); fill cracks |
| Condensation, brown drips | Chimney or bench exit below dew point | Section 13 |
| Surface too hot to touch | Burn too big for the mass; thin wall | Split the burn; add mass; fence; Section 10 |
| Heater loses heat by morning | Mass too small; burn too small | Weigh the burn; compare Section 6 |
| CO alarm sounds | Backdraft, closed damper, blocked flue, no air supply | Out first; windows; do not relight until found |

## 17. Corrections, uncertainty and verification
**Proposed additive notes (originals unchanged).**
- **C-A05-3 (surface comfort).** Original Section 7.1: "Surface temperature stays about 40–90 °C: gentle to sit against." Correction: the range may be right; "gentle" is true only below about 44 °C; contact with ceramics or stone at 60 °C gives epidermal injury in about 100 s, at 80 °C in about 1 s (BS EN 13202 table as quoted in IEEE PSTC slides). Treat 55 °C as the design peak where people can lean. Label: Source-supported (secondary source, conference slides) and Calculation-checked (script section 6); safety item, banner "Not specialist-reviewed".
- **C-A05-4 (room air).** Original Section 11.3: a stove uses 10–20 m³/h; this holds for an airtight stove at small burns. A rocket heater at 6.7 kg/h and λ 2 takes about 56 m³/h from the room (script section 9). Label: Calculation-checked; depends on the assumed λ.

**Unverified (do not rely on):** the heat to riser, barrel and bench split; U 12 W/m²K; friction factor; riser temperature; clay-sand density, c and moisture; brick α; film coefficients; wall emissivity; the masonry lumped model; the drying rate. **Not checked against any source:** firing loads and burn sizes for masonry heaters (Masonry Heater Association page and ASTM E1602 were not reachable or not opened). **No physical test, no specialist review, no independent re-run, no print proof.** The fire code for your jurisdiction was not consulted.

## 18. Maintenance, resource use and environmental limits
- **Maintenance:** open cleanouts every week or two the first winter; chimney sweep every fall; check riser liner each spring (cracks, spalls); re-seal with clay slip.
- **Resource use:** wood per day from Section 6; clay and sand about 1.4 m³ of mix per 5.5 m bench; water for mixing; 4–8 weeks of drying.
- **Environmental limits:** cold ground and a wet building lengthen drying; wind at the chimney top raises or breaks the draft; below about −25 °C the chimney cap must be checked daily for ice.

## 19. Cross-references
Vol05 Ch2 original Sections 1, 6, 7, 11 and 14.2 (archive). A05 Ch2A (charcoal and CO bounding). A01 Ch3–4 (wood, stoves, chimneys, CO, first aid for CO). A02 (house heat loss), B02 (cabin heat budget), A04 (clay, brick, firing), A06 (loads and floors), A10 (troubleshooting trees).

## 20. Sources and verification status
- Wood heat 18.5 MJ/kg dry: A01 Ch3; 14–15 MJ/kg air-dry: original Vol05 Ch2 Section 1.1.
- Contact burn thresholds: BS EN 13202 and ASTM C1055 as quoted in A. Arora, N. K. Medora, B. Pinnangudi, "Accessible Hot Surfaces & Burn Hazards", IEEE Product Safety Engineering Society, Chicago chapter slides, 2010 (ewh.ieee.org/r4/chicago/pstc/…), read in full 2026-12-03. Secondary source; the standards themselves were not read.
- Water vapour pressure: Antoine constants (water, 1–100 °C), checked at 100 °C.
- Everything else: original text or this chapter's assumed values (Section 17). Label: **Draft; arithmetic Calculation-checked by author only; one secondary Source-supported item (contact burn). Not specialist-reviewed.**

*Figures:* A05-F05 (rocket heater section, labelled), A05-F06 (draft margin and exhaust temperature versus bench length).
