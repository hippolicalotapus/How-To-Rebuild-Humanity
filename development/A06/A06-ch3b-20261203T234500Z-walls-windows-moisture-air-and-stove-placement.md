# A06 Ch3 supplement B — The envelope of the winter room: wall fill, windows and shutters, doors, moisture and frost, air leakage, the sun, and where the stove goes

Additive draft. Extends original Vol 6 Ch 3 §2 (insulation targets and the one-room budget), §4 (natural insulation and wall assemblies), §5 (vapour control), §6 (windows), §7 (doors), §8 (draft-proofing) and §9 (stove placement). It continues the first Ch3 supplement (roof frame, thrust, heel, winter-room heat budget), which it does not repeat. Nothing in the original is replaced. Status: DRAFT, calculation-checked by the author (review/calc/a06_ch3b_envelope_calc.py and .out.txt, 41 assertions, all pass); NOT ENGINEER-REVIEWED; NOT SPECIALIST-REVIEWED; no physical test performed. Material properties are planning values; several are assumed and are marked ASSUMED. Stove clearances rest on secondary sources only and must be checked against the rating plate of the actual stove or a primary code before anyone relies on them.

## 1. Purpose

Give a builder with hand tools and no instruments beyond a thermometer a way to (a) decide how thick each wall fill must be to reach a stated R-value, and what happens to that R-value when the fill settles; (b) know where in a wall the frost line falls, so that the air barrier goes where it matters; (c) predict which surfaces will frost or grow mould at −33 °C and what indoor humidity the room can actually hold; (d) size windows, eaves and shutters from the real angle of the winter sun; (e) rank the air leaks by size, so the first hour of sealing goes to the biggest ones, and check that sealing does not starve the stove; (f) check doors, the vestibule and the thermal mass beside the stove against arithmetic; and (g) place the stove, shield, hearth and pipe. It also records where the original's numbers are confirmed, where they are loose, and where a reader should expect a different result.

## 2. Principles

1. Heat flow through a layered wall is dT ÷ RSI, where RSI is the sum of the layers plus a still-air film on each face. For the inside face the film is RSI 0.13, for the outside face 0.04 (ISO 6946 values quoted by BRE BR 443 and by CIBSE; search excerpts, see §20). An unventilated air layer of 15–25 mm is RSI 0.18. Imperial R = 5.68 × RSI.
2. Layers in series add. Layers in parallel (a stud beside the fill, a settling gap above the fill) do not: the low-resistance path takes more heat than its area suggests. A strip that is 2 % of the wall area can carry 13 % of the heat (§9.3).
3. At every point in the wall the temperature falls in proportion to the resistance passed. Because insulation is where the resistance is, almost all the temperature drop is across the fill. In the example double-stud wall (§9.3) the room-side face is 13.7 °C and the first 20 mm of boards are still at 12 °C, but the outer face of the fill is −31 °C.
4. Air holds water vapour, and the amount it can hold falls steeply with temperature. Room air at 15 °C and 35 % relative humidity carries 4.5 g of water per m³; air saturated at −33 °C carries only 0.25 g. Warm air that cools on its way out gives up the difference as frost. The dew point of the room air is the temperature at which this begins; it is the one number that decides whether a surface in the building will be wet, frosted or dry.
5. Air moves because of pressure differences. Warm air in a room is lighter than outdoor air, so the room is at a slight positive pressure near the ceiling and slight negative near the floor (about ±3 Pa in a 2.4 m room at −33 °C, §9.7). A 20 km/h wind adds about 15 Pa on the windward wall, five times as much. Leaks near the ceiling therefore carry room air out through the roof; leaks near the floor draw cold air in.
6. Solar altitude at local noon = 90° − latitude + declination. At 53 °N it is 13.6° on 21 December, 37.0° at the equinox and 60.4° on 21 June. The horizontal reach of a sunbeam through a window is height ÷ tan(altitude), so winter sun reaches far into a room and summer sun hardly at all.
7. Materials that store heat help only when they are inside the insulation and large enough. Mass is measured in kilowatt-hours: kg × specific heat × temperature swing ÷ 3,600.
8. Sealing a room lowers heat loss and also lowers the air available to the stove and to dilute moisture and combustion products. Sealing is limited by those, not by the cost of moss.

## 3. Prerequisites

A06 Ch1 supplement (member sizing, 80 % rule, test method); A06 Ch3 supplement (roof frame and the winter-room budget this chapter extends: base 1,997 W at design cold, 50.0 W/K with the floor at its own ΔT); original Vol 6 Ch3 §1–§2 (design cold −33 °C, 5,000–5,500 degree-days); a thermometer checked in melting ice (0 °C) and boiling water (about 100 °C at sea level, about 1 °C lower for each 300 m of altitude, a planning figure); a plumb line and straightedge; a balance (A05) for weighing fill by the bucket test; A01 (CO, stoves, chimney) for what the stove does.

## 4. Materials

- Fill, by original §4.1: dry shavings or planer chips, loose straw or hay, wool, cattail fluff, shredded paper, moss, straw bales (dry, density ≥ 100 kg/m³), straw-clay. Table 2 gives the thickness each needs. Never use sawdust or shavings from treated lumber (original §4.5).
- Boards for inner and outer faces: sound dry spruce, pine or fir, 15–25 mm.
- Air barrier on the room side of the fill: clay or lime plaster 1–2 cm, crack-free; or tarred or waxed paper lapped 15 cm; or salvaged polyethylene with sealed seams (original §5.2).
- Glass: salvaged panes (not tempered or laminated, original §6.3); putty of linseed oil with whiting or fine clay; or taut plastic film as a fallback.
- Shutters: two layers of 15 mm boards with dry fill between; felt or wool strip for the seat; turn-buttons.
- Doors: two board layers (22 mm each), diagonal brace, dry wool, paper or felt fill, felt, rope or leather sweep.
- For the stove area: brick, stone or fired clay for the hearth and screen; sheet metal for the shield; clay pipe or steel plate for thimbles; non-combustible fill-stop at the ceiling.

## 5. Tools (and how to make them)

- **Smoke taper or candle** for leak finding (original §8.1). A taper is a twisted strip of dry cloth dipped in tallow or wax; a candle flame leans toward a leak.
- **Dew-point tester (cold cup).** A bright metal cup or tin of water, a thermometer, and ice or snow. Stir ice into the water a little at a time and watch the outside of the cup from the side; the temperature at which a film of dew first forms is the dew point. Read the room humidity from Table 9 (§9.13). Check the thermometer first in ice water and in boiling water. Outdoors in winter, snow packed around the cup replaces ice; a dew point below 0 °C shows as frost on the cup.
- **Surface thermometer by touch.** A bare hand tells a surface at 45 °C from one at 25 °C only roughly. Use a thermometer pressed against the surface under a pad of felt for 2 minutes where numbers matter (§11).
- **Tamping paddle** for fill: a flat board 10 × 40 cm on a 1 m handle, used to pack fill in lifts of 30 cm.
- **Plumb line, level and straightedge** (A06 Ch2). A string and weight give true vertical; a transparent tube of water gives level.
- **Putty knife and glass cutter.** A steel-wheel cutter is a hardened steel disc turned from scrap; a diamond cutter cannot be made by hand. Without a cutter, use whole panes only.
- **Test lamp** for finding light slivers at night (original §8.1): any lamp, one person inside, one outside.
- **A ruler marked in cm and mm** from a seasoned straight board and a copied reference (A05) for crack widths.

## 6. Substitutions

No wool: shavings (RSI per 10 cm 1.4–2.1 against wool's 2.1–2.8). No salvaged glass: two layers of taut plastic film with a 15–20 mm gap, or oiled paper, as a bridge until glass is found; accept R-1 to R-2. No bale: straw-clay at 35 cm gives R-10 to R-20; add an inner stuffed stud wall for more. No clay for plaster: lime mortar; tarred paper or birch bark lapped and pitch-sealed for an air barrier. No hearth brick: stone, fired clay or a thick bed of sand and clay over sheet metal; never bare earth under a hot stove on a wood floor. No sheet metal for the shield: brick or stone on edge with a 25 mm air gap and open top and bottom. No hygrometer: use the cold cup of §5. No salvaged window frames: make fixed frames from boards with a rebate for the glass (original §6.4).

## 7. Steps

### 7.1 Standard condition (season May–September; sawn timber, a thermometer, time to cure; heating season is at least 4 months away)

1. **Choose the winter room** (original §2.2: one room of 25–30 m² or less) and decide the wall: log with an inner stud lining, double-stud, or timber frame with bale or straw-clay infill. Set the target by §10 (Table 2): R-20 as a floor for a first winter, R-30 as the aim.
2. **Build the inner air barrier first**, as one continuous skin on the room side of the fill: plaster, paper or sheet, lapped and sealed at every joint, at the sill, at the plate and around every window frame, door frame and pipe. It matters more than the thickness of fill (§9.3 and §9.5).
3. **Place fill in lifts of 30 cm**, packing each with the tamping paddle, to a density that does not settle. Weigh a measured box (bucket test) and keep a record. Leave no gap at the top: fit a tight cap board and a stuffed top plate. Plan a top-up each autumn for the first two years (§9.3).
4. **Keep the outer face vapour-open and rain-tight**: loose-fit boards, lime or clay plaster with an eave of at least 50 cm; a ventilated gap behind boards where possible (original §5.3). Never put a vapour barrier on both sides of a wall.
5. **Set the windows** (§9.8): most glass to the south, total glass 7–10 % of floor area and never over 12 %, heads at least 30 cm below the south eave. Make most windows fixed; allow one small opening hopper. Pack the frame gap with wool or tow and seal with clay or lime; in a log wall leave a settling gap above the frame (original §6.4).
6. **Build shutters** for every window: two 15 mm board layers with the fill between, 5–10 cm thick, fitted tight against a felt seat, turn-buttons at the corners (§9.9).
7. **Build the door** of two board layers with 2.5 cm of dry wool or paper between, a rebated frame, a felt or rope sweep, and a vestibule if the plan allows (§9.10). Fit the felt before the door is hung: an unfilled 5 mm gap round the door leaks as much air as the whole room is allowed (Table 6).
8. **Place the stove** inside the heated envelope, central, with the pipe straight up through the room (original §9.1). Set the clearance, shield, hearth and thimbles by Table 10. Provide a 100 mm combustion-air duct from outdoors to floor level beside the stove, with a damper.
9. **Test before heating season** (§11): smoke or candle test every joint at a windy time; cold-cup dew point after the first fire; thermometer survey of window glass, the sill and the corner.
10. **Record** every dimension, density, test and date in the house book (original Vol 6 Ch2 log).

### 7.2 Resource-constrained condition (limited timber, no glass cutter, partial insulation, building late)

1. Insulate one room only and treat the rest as a cold buffer (original §2.2).
2. Use whatever fill is dry: shavings, loose straw, moss, shredded paper. Choose thickness from Table 2 using the lowest R-per-inch figure, then add 15 % for settling.
3. Seal first (Table 6 shows which cracks are largest): door, window frames, sill, loft hatch, pipe pass. Then do the ceiling fill, then shutters, then walls (original §2.3 order; reconfirmed by §10).
4. Accept R-1 to R-2 at the glass; keep window area to the lower end (7 %); give every pane a tight shutter. If the shutter is only 2 cm of board it is R-1, not R-2 (Table 8); use a wool or paper core for R-3 to R-4 at 5 cm.
5. Use the cold-cup test to find the room humidity; where the glass frosts, expect it and plan for it (§9.5), rather than raising the heat.
6. Put thermal mass in the room only if the sun reaches it (Figure P10) or if a water barrel can sit 1 m from the stove (§9.11).

### 7.3 Emergency condition (shelter in days, before the first hard cold; no seasoning, no time to cure)

1. Build or choose a room small enough to heat from one stove, with a roof proven by A06 Ch3 and one door.
2. Fill the walls with whatever dry loose material exists, stuffed in 30 cm lifts; accept an air gap at the top if you cannot top up, and mark it for repair after the first week. Hang blankets, quilts or straw mats on the cold side of every bed.
3. Seal the door and window frames with moss or rag, pitch, tallow or clay; the door crack comes first (Table 6). Cover glass at night with a board or thick quilt; do not trust a thin curtain.
4. Place the stove at least 91 cm from any combustible wall, or 46 cm behind a metal shield with a 25 mm air gap, on a hearth with sheet metal under brick. Do not run single-wall pipe through a ceiling or wall.
5. Leave a 100 mm duct or 2 × 39 cm slot for combustion air; do not let the room go below 0.25 air changes per hour. Run the stove hot, not smouldering. Keep a watch while it is lit.
6. Accept frost on the glass and the sills. Dry it daily. Do not use the stove to dry large quantities of wet clothing in the same room.
7. Stop condition: if the stove smokes back, the headache rule (original §8.5) applies and everyone goes into fresh air first.

### 7.4 Last resort (no fill, no plaster, no sawn timber, no stove clearance possible)

1. Use a half-buried or snow-banked room with a roof proven by the A06 Ch3 pole table, short span (2 m or less), one low door with a sleeping platform higher than the door sill (warm air collects high; cold flows out of the door).
2. Insulate with whatever is on hand, as thick as it will go: a bank of dry hay, bark, leaves or snow packed against the outside (snow is R-0.5 to R-1 per inch of original §4.1; keep it off the wooden base).
3. Keep any fire small, in an earth or stone hearth, with a smoke hole above and open air at the floor. A fire inside a closed earth room is a CO hazard (A01); stand a watch.
4. The first signs of CO (headache, nausea, drowsiness, several people ill) mean leave. The first signs of frostbite or hypothermia mean warm, dry, together (A01).
5. Move to a better room as soon as materials allow; this is a bridge.

## 8. Drawings

Plate A06-P08 (development/illustrations/A06/A06-P08-wall-sections-temperatures-and-frost-plane-20261203T233632Z.svg): wall B (double-stud, shavings fill) with the temperature line at design cold, the 0 °C plane 84 mm into the fill, the settling void; wall A (log, 250 mm); wall C (straw bale 450 mm with plaster). Not to scale.
Plate A06-P09 (…/A06-P09-stove-clearances-hearth-pipe-and-combustion-air-20261203T233632Z.svg): stove, shield with 25 mm gap, hearth, pipe, thimble, ceiling clearance and the 100 mm combustion-air duct. Not to scale.
Plate A06-P10 (…/A06-P10-south-window-eave-and-winter-sun-geometry-20261203T233632Z.svg): room section with window, eave, December noon beams at 13.6°, the lit floor patch and the eave-shadow and solar break-even tables. Angles exact, room not to scale.
All three were rendered in Chromium and viewed; text overlaps found on the first render were corrected. Illustrations are original drawings; no rights issues.

## 9. Measurements, formulas, worked examples

Constants used in the script: ΔT = 48 K (15 °C in, −33 °C out); R = 5.68 × RSI; inside film 0.13, outside film 0.04, air layer 0.18 (m²K/W); wood k = 0.12 W/mK; air heat 0.34 Wh/m³K (original; the exact value is 0.335); stove 4 kWh/kg × 0.6; degree-days 5,200.

### 9.1 R per inch to RSI per 10 cm (original §4.1 parentheses)
Conversion: RSI per 10 cm = R per inch × 3.937 ÷ 5.68 = 0.693 × (R per inch).
All five parentheses of the original table reproduce: bale 1.5–2.4 R/in = 1.04–1.66; loose straw 1.5 = 1.04; shavings 2–3 = 1.39–2.08; wool 3–4 = 2.08–2.77; straw-clay 1–1.5 = 0.69–1.04. Wood (spruce, pine) is about R 1.1–1.25 per inch (k = 0.12 W/mK; AWC quotes R 1.1 per inch; a measured pine value is 0.1213 W/mK).

### 9.2 Thickness of fill for a target (fill only; script section 2)
Thickness (cm) = target RSI ÷ (RSI per 10 cm) × 10. Targets: R-20 = RSI 3.52; R-30 = RSI 5.28.

Table 2. Fill thickness in cm for the target, without boards or films, and with 15 % added for settling.
| Fill (R per inch) | RSI/10 cm | R-20 | R-20 + 15 % | R-30 | R-30 + 15 % |
|---|---:|---:|---:|---:|---:|
| Loose straw or hay (1.5) | 1.04 | 33.8 | 38.9 | 50.8 | 58.4 |
| Bale or straw-clay at 1.5 | 1.04 | 33.8 | 38.9 | 50.8 | 58.4 |
| Straw-clay at 1.0 | 0.69 | 50.8 | 58.4 | 76.1 | 87.6 |
| Shavings or moss at 2.0 | 1.39 | 25.4 | 29.2 | 38.1 | 43.8 |
| Shavings at 3.0 | 2.08 | 16.9 | 19.5 | 25.4 | 29.2 |
| Wool at 3.0 | 2.08 | 16.9 | 19.5 | 25.4 | 29.2 |
| Wool at 4.0 | 2.77 | 12.7 | 14.6 | 19.0 | 21.9 |
| Bale at 2.4 | 1.66 | 21.2 | 24.3 | 31.7 | 36.5 |

Worked example. A room wants R-30 with shavings of R 2 per inch. Fill thickness = 5.28 ÷ 1.39 × 10 = 38.1 cm; add 15 % for settling gives 43.8 cm. That is thicker than the original's 30 cm double-stud wall, which gives R-26.5 unsettled and R-22.9 settled (§9.3). For R-30 the cavity must be about 40 cm, or the fill must be wool.

### 9.3 Wall assemblies (original §4.2, §4.3, §4.6; script sections 3 and 12)
Series layers: RSI = films (0.17) + sum of layers.

Table 3. Wall results.
| Assembly | Computation | Result |
|---|---|---|
| A. Log wall, solid wood | 20 cm: 0.20 ÷ 0.12 = 1.67 RSI; 25 cm: 2.08; 30 cm: 2.50. Add films 0.17 | R-9.5 to R-14.2 wood alone; R-10.4 to R-15.2 with films. Original R-10–14 confirmed for solid wood. Chinking leaks (Table 6); a round log's mean wood path is 0.785 × diameter (25 cm log: 19.6 cm). |
| B. Double stud, 30 cm fill, boards 2 × 20 mm | Boards 0.33 RSI; fill 0.30 ÷ 0.0254 × R/in ÷ 5.68 | Loose straw R-20.6; shavings R-26.5; shavings R 3: R-38.3; wool R 3.5: R-44.2. With 15 % settling: R-17.9, R-22.9, R-33.0, R-38.0. Original R-20 to R-30 confirmed for shavings and wool; loose straw falls below R-20 once settled. |
| C. Bale 45 cm, plaster 2 × 25 mm (k 0.8 assumed) | 0.45 ÷ 0.0254 × R/in ÷ 5.68 | R-26.6 (1.5 R/in) to R-42.5 (2.4 R/in); with plaster R-27.9 to R-43.9. Original "R-27 to R-43" confirmed arithmetically; the per-inch values themselves remain UNCERTAIN. |
| Straw-clay 25–35 cm | 25 cm at R 1.0 per inch; 35 cm at R 1.5 | R-9.8 to R-20.7. Original R-10 to R-20 confirmed; R-20 is reached only at the thick, light end. |

**The settling void.** Shavings settle 10–20 % (original §4.1). In a closed cavity the fill drops away from the top, leaving an air gap above it. The gap is not insulation. For wall B, a gap of 3, 5 or 6 cm at the top of a 2.4 m wall (1.2, 2.1 or 2.5 % of the area) reduces the wall's resistance from RSI 4.66 to 4.35, 4.16 or 4.07 (7, 11 and 13 % worse) because the strip conducts 8, 13 and 15 % of all the heat through the wall. A 2 % strip costing 11 % is the same logic as the original's rule for windows: the weakest strip governs. Remedies: pack in lifts; install a tight cap; leave a fill port at the top plate so the cavity can be topped up each autumn; check by touch after the first −20 °C day, because a cold band under the top plate shows the void.

**Where it freezes.** At design cold (Table 3a; script section 12) the temperature through wall B is: room face 13.7 °C; behind the inner boards 11.9 °C; outer face of the fill −30.9 °C; outer face of the boards −32.6 °C. The 0 °C plane lies 84 mm into the 300 mm fill from the room side. The frost point of room air at 35 % humidity is −0.3 °C, 86 mm in; at 50 % it is 4.7 °C, 51 mm in. Any room air that crosses the first 50–90 mm of fill gives up its water as frost. This is why the air barrier belongs on the room face and has to be continuous. A diffusion-permeable inner face is acceptable only if it is airtight.

Table 3a. Temperature through the double-stud wall B at design cold.
| Plane | mm from room face | °C |
|---|---:|---:|
| Room surface | 0 | 13.7 |
| Behind inner boards | 20 | 11.9 |
| 0 °C plane (and −0.3 °C frost point at 35 % RH) | about 104 (84 into fill) | 0 |
| Outer face of fill | 320 | −30.9 |
| Outer face of boards | 340 | −32.6 |

**How much water can leak into a wall.** One m³ of room air at 15 °C and 35 % humidity carries 4.5 g of water. If it cools fully to −33 °C it deposits 4.2 g (to −20 °C: 3.6 g; to −10 °C: 2.3 g). If a single m³/h of room air leaks outward through a wall for a heating season of 3,600 h and all of it condensed inside, the wall would receive 8–15 kg of water (upper bound; real wall air paths dry as they warm). Vapour diffusion through solid boards was not quantified, because the permeance of hand-made materials is not known here. The comparison with leaking air is therefore from the original's "about 100 times" statement, which this chapter has not reproduced.

### 9.4 The heat budget with each upgrade (original §2.2–2.3, reconfirmed; script section 4)
Base room (5 × 6 × 2.4 m; walls 49 m² R-20, ceiling R-50, floor, two double windows, one door, 0.5 ACH): 668 + 164 + 150 + 274 + 154 + 588 = 1,997 W; UA with the floor at its own ΔT 50.0 W/K; 6,240 kWh per season; 2,600 kg of dry wood.

Table 4. Upgrades, design-cold watts and seasonal fuel (dry wood, ±40 %).
| Scenario | Design W | Saving W | Fuel kg per season |
|---|---:|---:|---:|
| Base | 1,997 | — | 2,601 |
| Air leakage halved (0.25 ACH) | 1,703 | 294 | 2,283 |
| Shutters R-4 (RSI 0.70) on both windows (closed 60 % of hours, ASSUMED) | 1,814 | 183 | 2,482 |
| Walls R-20 to R-30 | 1,774 | 223 | 2,360 |
| Door RSI 1.1 (wool-filled) in place of RSI 0.5 | 1,913 | 84 | 2,510 |
| Ceiling R-50 to R-60 | 1,969 | 28 | 2,571 |
| All four (air, shutters, walls, door) | 1,214 | 783 | 1,832 |

The three savings the original gives reproduce: air 294 W (original ~295), shutters 183 W (~185), walls 223 W (~225). Together the four upgrades cut the design load to 61 % of the base (1,214 W) and the seasonal wood by about 30 % (to 1,830 kg, with the 60 % shutter assumption). Note the order: air-seal first, then door, shutters, walls, and ceiling last for a house already at R-50; this agrees with original §2.3, adding that the door upgrade (84 W) is cheaper than the wall upgrade (223 W) per hour of labour.

### 9.5 Surface temperatures, frost on glass and mould (script section 5)
Saturation vapour pressure (Magnus form, over ice below 0 °C): es(15 °C) = 17.0 hPa; es(0 °C) = 6.11 hPa; es(−33 °C) = 0.28 hPa. Dew or frost point of 15 °C room air: 25 % RH −4.3 °C; 30 % −2.2; 35 % −0.3; 40 % 1.5; 50 % 4.7; 60 % 7.3 °C. The inside surface temperature of any assembly of total RSI r is 15 − 48 × 0.13 ÷ r. Condensation or frost forms on that surface when it is below the room's dew point; the relative humidity at which that happens is es(surface temperature) ÷ es(15 °C).

Table 5. Inside-surface temperatures at design cold.
| Surface | Total RSI | Surface °C | Frosts above room RH |
|---|---:|---:|---:|
| Single glass | 0.17 | −21.7 | 5 % |
| Double glass, 15 mm gap | 0.34 | −2.8 | 28 % |
| Storm pair, 40 mm gap | 0.40 | −0.6 | 34 % |
| Door of RSI 0.5 | 0.50 | 2.5 | 43 % |
| Door, 2.5 cm wool fill | about 1.1–1.2 | about 9.5 | about 70 % |
| Log wall 20 cm | 1.84 | 11.6 | 80 % |
| Log wall 30 cm | 2.67 | 12.7 | 86 % |
| R-20 wall | 3.69 | 13.3 | 90 % |
| R-30 wall | 5.45 | 13.9 | 93 % |
| 15 cm timber post through an R-20 wall | — | 10.6 | surface RH 47 % at room 35 % |
| Sill or corner joint with only chinking, RSI 0.6 (ASSUMED) | 0.6 | 4.6 | surface RH 70 % at room 35 % |

Reading: **ordinary double glass frosts at design cold whenever the room is above 28 % humidity.** The original asks for 30–40 % indoors and says frost round the windows means too much moisture or too little glass insulation (§5.5). At −33 °C, 30–40 % cannot be held without frost on double glass. Plan for it: a sill groove or a tin gutter to take the melt, a storm pair (34 %), a night shutter (but see §9.9), and a habit of wiping the glass in the morning. Frost means the glass is the coldest surface and the room's water goes there; it is a way of shedding humidity, not only a fault.

**Mould.** A surface is at risk when the air next to it reaches about 80 % relative humidity (planning criterion, not verified here). Room air at 35 %, 40 % and 50 % requires the surface to stay above 2.8, 4.7 and 7.9 °C. Walls, logs and doors of Table 5 stay well above; the cold joints and sills may not. The cure is warmth and sealing at that joint, not more heating of the room.

### 9.6 Moisture balance of the room (script section 6)
Steady state: moisture generated G = air flow × (indoor vapour density − outdoor vapour density). Outdoor air at −33 °C and 80 % RH (ASSUMED) holds 0.20 g/m³.

Table 5a. Water the room's ventilation can carry out (litres per day), 72 m³ room.
| Air changes per hour | m³/h | RH 30 % | RH 35 % | RH 40 % | RH 50 % |
|---:|---:|---:|---:|---:|---:|
| 0.10 | 7.2 | 0.63 | 0.74 | 0.85 | 1.07 |
| 0.25 | 18 | 1.57 | 1.85 | 2.12 | 2.68 |
| 0.50 | 36 | 3.14 | 3.70 | 4.25 | 5.36 |
| 1.00 | 72 | 6.29 | 7.39 | 8.50 | 10.71 |

Table 5b. Room humidity reached for a moisture source G (steady state).
| G (L/day) | 0.25 ACH | 0.5 ACH | 1.0 ACH |
|---:|---:|---:|---:|
| 2 | 38 % | 20 % | 11 % |
| 4 | 74 % | 38 % | 20 % |
| 5 | 92 % | 47 % | 24 % |
| 10 | above 100 % | 92 % | 47 % |
| 15 | above 100 % | 137 % (impossible: it condenses) | 69 % |

Reading. The original says a family of four adds 5–15 L of water vapour a day (§5.1, UNCERTAIN). One adult at rest gives off about 40–50 g/h (ASSUMED, not fetched), so four adults give about 4 L per day. A 72 m³ room at the original 0.5 air changes carries out 3.7 L/day at 35 %. Four people in this one room are therefore near the limit, and 10 L/day of cooking steam and wet clothing would take the room to 92 % and make water run down the walls. The consequence: **cooking steam and drying clothes must be vented out of the room (by a hood to the stove pipe, or outdoors), and the sleeping room must not be the laundry.** Also, a room sealed to 0.25 air changes holds 74 % at 4 L/day: there is a real trade between sealing and humidity, and humidity is the limit before heat loss is. Moisture stored in wood, bedding and plaster smooths the daily swing and releases it again; the steady-state result is the long-run average.

### 9.7 Air leakage (script section 7)
Pressures: stack at the ceiling about 2.9 Pa; wind 10, 20, 40 km/h gives 4.6, 18.5, 74 Pa dynamic (windward about 0.8 of that). Orifice flow: Q = 0.6 × A × √(2Δp ÷ 1.2). For 36 m³/h (0.5 ACH) at 3 Pa this is 75 cm² of open hole; at 0.25 ACH 37 cm²; at 0.1 ACH 15 cm². The orifice model overstates the flow in long thin felted cracks, so use it only to rank.

Table 6. Equivalent open area and heat carried, at 3 Pa and 48 K (upper bound).
| Leak | Area cm² | m³/h | W |
|---|---:|---:|---:|
| Door 0.9 × 2.0 m, perimeter 5.8 m, 1 mm gap | 58 | 28 | 457 |
| The same door with the original 5 mm each side left unfilled | 290 | 140 | 2,286 |
| Window frame 1.0 × 1.2 m, 1 cm packing gap left open | 440 | 213 | 3,468 |
| Window sash, 2 mm crack, perimeter 4.4 m | 88 | 43 | 694 |
| Sill plate, 22 m, 2 mm gap | 440 | 213 | 3,468 |
| Loft hatch 0.6 × 0.6 m, 3 mm gap | 72 | 35 | 568 |
| Chinked log joints, 12 courses × 22 m, 1 mm open | 2,640 | 1,275 | 20,810 |

Reading. The whole room's allowed leakage (0.5 ACH) is about 75 cm², and a single poorly fitted door, window or sill exceeds it several times. The log wall case (20,000 W as an upper bound) shows why the original puts such weight on chinking. Real rates are lower than the orifice figures; the ranking is correct. Door, window frames, sill and hatch come before anything else. The door detail in the original ("5 mm smaller each side for swelling", §7.1) is correct for a swelling wood door only if the gap is filled by a felt or hide strip in the rebate, as the original also says; this chapter makes the filling a numbered step.

**The stove must not starve (original §8.5; script section 7b).** At the design load the stove burns (1,997 ÷ 1,000) ÷ (4 × 0.6) = 0.83 kg/h of dry wood. Stoichiometric air for dry wood is taken as 5.7 kg of air per kg of wood (planning, not fetched), 4.75 m³ per kg; with 2 to 3 times excess air the stove needs 7.9 to 11.9 m³/h. A room at 0.1 air changes supplies 7.2 m³/h: below the stove's need, so it smokes and may make CO. At 0.25 supplies 18 m³/h: enough, with little margin in calm weather. Hence the original's 100 mm duct is justified: a 100 mm duct (78.5 cm²) passes 22 to 38 m³/h at 1–3 Pa as an upper bound, and so serves the stove at any pressure the room is likely to see. Its area equals a slot 2 cm wide and 39 cm long. The original's "~2 cm vent" should state a length; 39 cm is the equal-area figure.

**Chimney draft at design cold** (script section 7b): flue gas mean 120 to 200 °C, outdoor −33 °C, height 3 m gives 17 to 21 Pa; 4.5 m gives 25 to 32 Pa; at 15 °C outdoors the same stove gives 9.6 to 21 Pa. The draft at design cold is much stronger than the room pressure difference, so the stove draws its air from wherever leaks are; a duct to the floor beside the stove makes that path controlled.

**Roof vent area (original §5.3, 1 part in 300):** a 30 m² ceiling needs 0.10 m² = 1,000 cm² total, 500 cm² low and 500 cm² high. A 5 cm continuous eave slot on two 6 m eaves is 6,000 cm²: far more than needed. The limit is the 5 cm depth of the channel above the insulation, which must not be filled by fill.

### 9.8 The sun, the eave and the window (script section 8)
Noon altitude at 21 December: 53 °N (original) 13.6°; Red Deer (52.27 °N) 14.3°; Edmonton (53.55 °N) 13.0°. At the equinox 37.0° at 53 °N; on 21 June 60.4°. Eave shadow below the eave line = projection × tan(altitude).

Table 7. Eave shadow (cm), 53 °N.
| Eave projection | 21 Dec | Equinox | 21 Jun |
|---:|---:|---:|---:|
| 0.50 m | 12.1 | 37.7 | 88.2 |
| 0.60 m | 14.5 | 45.2 | 105.8 |
| 1.00 m | 24.1 | 75.4 | 176.3 |

The original's 12 cm and 25 cm are confirmed (to 24 cm for 1 m). In June, with the head 30 cm below the eave and a window 1.2 m tall, a 0.5 m eave shades 58 cm of the height, 48 %, at noon. This is the summer benefit the original describes.

**Sunbeam reach (December noon, sill at 0.9 m, head at 2.1 m, room 5 m deep).** The sill ray lands 0.9 ÷ tan 13.6° = 3.7 m from the south wall; the head ray would land 8.7 m in, so it meets the north wall at 0.89 m above the floor. The lit patch therefore runs from 3.7 m to the north wall and up it to 0.89 m. At the equinox the sill ray lands 1.2 m in. Put the thermal mass (brick floor, a plastered north wall, water barrels) where the patch falls. Cold air falling off the glass pools at the floor below the window, so the shutter and the sill seal matter as much as the glass.

**Does the window gain more than it loses?** Loss through the glass = ΔT ÷ RSI per m². Gain = SHGC × irradiance. The break-even irradiance on the glass is ΔT ÷ (RSI × SHGC). With double glass (RSI 0.35) and SHGC 0.75 (ASSUMED): 183 W/m² at ΔT 48 K, 114 at 30 K, 57 at 15 K. For single glass (RSI 0.17): 376, 235, 118. No irradiance data were fetched, so whether a given sunny December noon exceeds these is a test, not a claim. Test: on a clear day, if sun lands on the floor and the pane is warm to the hand, it is gaining; if the glass is cold at the centre and frosted at the edge, it is losing, and the shutter should go back on.

**Glass area.** Seven to ten per cent of 30 m² is 2.1–3.0 m²; 12 % is 3.6 m². The original's two windows (2 m²) are 6.7 %, just below its own 7 % lower band, and acceptable for a first winter.

### 9.9 Shutters (original §6.5)
A shutter of two 15 mm board layers (3 cm wood, RSI 0.25) with a core. The core adds 0.0254 m × R per inch × 6.93 RSI per m per R/in. Results (script section 8):

Table 8. Shutter resistance.
| Thickness | Core | RSI | R |
|---:|---|---:|---:|
| 2 cm solid board | none | 0.17 | R-0.9 |
| 5 cm | shavings R 2/in | 0.53 | R-3.0 |
| 5 cm | wool R 3.5/in | 0.74 | R-4.2 |
| 7.5 cm | shavings to wool | 0.87–1.34 | R-5.0 to R-7.6 |
| 10 cm | shavings to wool | 1.22–1.95 | R-6.9 to R-11.1 |

The original's "5 cm = R-4; 7–8 cm = R-5 to R-6; 10 cm = R-6 to R-8; 2 cm is only ~R-2" is confirmed for 5 cm with a wool-grade core, and for 7.5 and 10 cm; a 5 cm shutter with a shavings core is R-3, and a 2 cm board is nearer R-1 than R-2 (the original's figure may include the still-air film either side, 0.17 RSI = R-1, which this chapter does not add to the shutter itself). The effect on the room is Table 4: R-4 on both windows saves 183 W.

**The shutter and the frost.** With an R-4 shutter shut over double glass, the glass inner pane is about −20 °C or colder (the script gives −22.9 °C with one film counted). Any room air that leaks behind the shutter meets that glass and freezes. Frost on the window behind a shutter is evidence of a leaky shutter seat. Seat the shutter on a felt or wool strip and turn-button it hard; the original says the same and this chapter explains why.

### 9.10 Doors and the vestibule (original §7; script section 9)
A door of two 22 mm boards (RSI 0.37) with 2.5 cm of wool (R 3–4 per inch; RSI 0.52–0.69) has RSI 1.06–1.23 with films, about R-6 to R-7. The original asks R-2 to R-3 and budgets RSI 0.5 (R-2.8). So the survival target is conservative; the door at RSI 1.1 saves 84 W at design cold (Table 4). The door's heat loss through its leaf can be smaller than through its crack (Table 6).

**Vestibule.** The original says a vestibule cuts air loss at the door by about half and saves about 100 W (marked UNCERTAIN). Opening loss: each opening exchanges, say, 1.5 m³ of room air (ASSUMED), costing 1.5 × 0.34 × 48 = 24 Wh. Ten openings a day cost 10 W on average; twenty cost 20 W; fifty 51 W; a hundred 102 W. On this arithmetic a vestibule saves a large share of 100 W only where the door is opened about a hundred times a day, as in a workshop or a house with livestock. For a family the saving is about 10–20 W by this route; the other benefits (no direct blast of cold on the stove and beds, a place to shake off snow and keep frozen wood, a draught buffer when the main door seals poorly) stand without the watts. The original's 100 W is not supported by the opening-loss arithmetic alone and remains UNCERTAIN. The vestibule volume at 1.2 × 1.2 × 2.0 m is 2.9 m³; at 1.2 × 1.5 m 3.6 m³.

**Exits.** The original's escape window of "≥ 0.35 m², no side under 40 cm" is met exactly by 50 × 70 cm (0.35 m²). It is therefore at the limit, not above it; a 55 × 75 cm opening (0.41 m²) gives some margin.

### 9.11 Thermal mass (original §9.3; script section 10)
Energy stored = volume × density × specific heat × swing ÷ 3,600. Brick: density 1,800 kg/m³ and specific heat 0.84 kJ/kgK (ASSUMED; A06 Ch2 treats masonry weights as assumed). A screen 10 cm thick, 1 m wide and 1.8 m tall is 324 kg and stores 1.5, 2.3 or 3.0 kWh for swings of 20, 30 or 40 K. At design cold (1,997 W) 2.3 kWh is 68 minutes of heat; at a mild-weather load of 600 W it is 3.8 hours. The original's "releases it for hours" is true in mild weather only. A barrel of 200 L of water with a 20 K swing stores 4.6 kWh (a 100 L barrel 2.3). A masonry mass of 1,000 kg of brick with a 40 K swing stores 9.3 kWh: 4.7 hours at 2 kW. So a masonry heater (original §9.3: "may roughly halve fuel use", UNCERTAIN) holds an evening of heat; a thin screen holds an hour. This chapter does not verify the original's "halve fuel use" figure.

### 9.12 Stove clearances (original §9.2; script section 11)
Unlisted stove, clearance to a combustible wall: 36 inches = 91.4 cm in the secondary sources found (hearth forum excerpts quoting NFPA 211). The original's 90 cm is 1.4 cm short; use 91 cm. With a ventilated non-combustible shield with a 25 mm air gap, the same sources give a 50 % or 66 % reduction: 46 cm or 31 cm. The original's 45 cm (50 %) is a conservative choice and should round to 46 cm; do not use the 31 cm figure without a code. Single-wall pipe: 18 inches = 45.7 cm in the same family; the original's 45 cm rounds to 46 cm. None of these figures was checked against a primary code (NFPA 211, CSA B365) in this run; they are Source-supported only as far as the search excerpts show, and the label is DRAFT: not specialist-reviewed.

Table 10. Stove placement summary (cautious figures for an unlisted stove).
| Item | Original | This chapter |
|---|---|---|
| Stove side/back to combustible wall, bare | 90 cm | 91 cm |
| With shield, 25 mm gap, open top and bottom | 45 cm | 46 cm (31 cm only by a code) |
| Single-wall pipe to burnables | 45 cm | 46 cm |
| Stove top to ceiling | 1.2 m (about half shielded) | unchanged; not independently checked |
| Hearth | 10 cm brick, 45 cm in front, 15–20 cm sides | unchanged; not independently checked |
| Curtains, bedding, fill | 1 m | 1 m |
| Combustion air | ~2 cm vent or 100 mm duct | 100 mm duct (78.5 cm²) or a 2 × 39 cm slot |
| Chimney above roof | 0.9 m and 0.6 m above anything within 3 m | = 3 ft, 2 ft, 10 ft; unchanged |

**The touch test.** The original's "a wall you cannot touch for 5 seconds is too hot" is a screening tool. A hand can bear a surface only to about 45–50 °C for a few seconds; wood can ignite slowly at much lower temperatures after years of exposure (original text; no source fetched). Use distance, shield, and a thermometer: surfaces of combustible wall must stay under 60–70 °C at the hottest part of the fire (planning figure, UNVERIFIED); if the thermometer reads higher, move the stove or add shield.

### 9.13 Cold-cup humidity table (script section 13)
Table 9. Room relative humidity from the cold-cup dew point and the room air temperature.
| Dew point | air 12 °C | 15 °C | 18 °C | 21 °C |
|---:|---:|---:|---:|---:|
| −10 °C | 19 % | 15 % | 13 % | 10 % |
| −5 °C | 29 % | 24 % | 20 % | 16 % |
| −2 °C | 37 % | 30 % | 25 % | 21 % |
| 0 °C | 44 % | 36 % | 30 % | 25 % |
| 2 °C | 50 % | 41 % | 34 % | 28 % |
| 4 °C | 58 % | 48 % | 39 % | 33 % |
| 6 °C | 67 % | 55 % | 45 % | 38 % |
| 8 °C | 77 % | 63 % | 52 % | 43 % |
| 10 °C | 88 % | 72 % | 60 % | 49 % |

Worked example. Room at 15 °C; the cup shows frost at −2 °C: humidity 30 %. At that humidity, ordinary double glass (28 % limit) is just at frost. At 4 °C (48 %) the glass runs wet and the sills, nails and corners will follow.

## 10. Formulas in brief
- RSI = layer thickness ÷ k; R = 5.68 × RSI; layers in series add; films 0.13 inside, 0.04 outside.
- Fill thickness (cm) = target RSI ÷ (RSI per 10 cm) × 10, with RSI per 10 cm = 0.693 × R per inch. Add 15 % for settling.
- Surface temperature = Tin − ΔT × 0.13 ÷ RSI_total.
- Room humidity steady state: RH = (G ÷ Q + ρ_out) ÷ ρ_sat(Tin), G in g/h, Q in m³/h.
- Leak area (cm²) = Q ÷ (3,600 × 0.6 × √(2Δp ÷ 1.2)) × 10,000, ranking only.
- Sun altitude = 90° − latitude + declination; eave shadow = projection × tan altitude; reach = height ÷ tan altitude.
- Stored heat (kWh) = kg × cp (kJ/kgK) × ΔT ÷ 3,600.

## 11. Inspection and tests
- **Before filling:** air barrier continuous and sealed at every joint; plumb and straight faces; fill port at the top plate; vent channel above the roof insulation not blocked.
- **After filling and a first −20 °C day:** a thermometer pressed to the inside face of the wall at the top, middle and bottom; any band more than 3 K colder than the rest is a void or a leak. Densities: weigh the fill (bucket test) against the plan.
- **Smoke or candle test:** a cold windy day; slow taper at every joint; mark each leak and rank by Table 6.
- **Cold-cup humidity test:** weekly; keep a log. Aim for the lowest humidity the room can hold without frost on the glass.
- **Surface survey:** glass, sill, corner, door, hatch: surface thermometer reading; compare with Table 5; anything within 3 K of the room air is well insulated.
- **Stove test:** the stove draws without smoking back with the door shut and the duct open; close the duct, and the stove should starve; open it, and it should recover. CO alarm at the sleeping area where one survives; without one, the headache rule.
- **Shutter test:** with the shutter shut and a lamp behind it at night, no light slivers; after a −25 °C night, no frost on the glass behind it.
- **Test the thermometer** in ice water (0 °C) and boiling water before using it for any figure above.
- **Record every result** in the house book with date, outdoor temperature and wind.

## 12. Failure modes and 13. Troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Cold band under the top plate | settling void | open the fill port, pack, cap; repeat each autumn |
| Frost on the inside of the walls at corners | cold joint, no air barrier, or humidity above 50 % | seal the joint; plaster; ventilate steam; check dew point |
| Frost on glass behind the shutter | air leaking behind it | felt seat, turn-buttons, seal the frame |
| Frost on the whole window every morning | humidity above 28 % at design cold | accept; sill gutter; wipe; vent steam; consider storm pair |
| Water on the floor at the wall base | frost melting from cold sill, or wet fill | seal sill, stop the leak, dry the fill |
| Mould on the wall or ceiling | surface RH above 80 % locally | warm and seal that spot; vinegar or sunlight; reduce humidity |
| Wet fill in spring | air leakage carried vapour in | open, dry in sun, replace; repair the barrier |
| Stove smokes back or starves | room too tight (below 0.25 ACH) | open the duct; check the cap for frost; sweep |
| Stove pipe passes through a wall too hot to touch | no clearance, or a shield missing | add shield or move; never through a ceiling or wall with single-wall pipe |
| Drafts at the floor, warm head | stack effect; leaks at the sill | seal the sill; fit the duct to the stove only |
| Door sticks in winter | frost heave, swelling | plane in autumn; keep felt; vestibule |
| Window head wet in summer | no eave shade | extend the eave or add a shade board (Table 7) |
| Frost on the stovepipe cap | cold flue with moist smoke | burn hotter and drier wood; sweep; insulate the cap |

## 14. Maintenance
Check the air barrier and fill ports each autumn; top up fill and tamp. Re-seat shutters; renew felt each year; check door sweeps. Chinking: redo after the first winter, when logs have shrunk (original §8.4), then every 2–3 years. Re-putty windows every 5–8 years. Wipe window frost daily in the cold. Clean the stove, pipe and thimbles each season (A01). Re-check thermometers in ice water each autumn. Keep the vestibule floor drained.

## 15. Resource use
Table 2 shows the cost of the wall target: R-30 in shavings needs 44 cm of filled cavity including settling, compared to 29 cm for R-20; wool needs less than half of either. The ceiling is the cheapest place for extra R; the wall costs most per watt saved. A door's filling costs a day of labour and a few kilograms of wool and saves 84 W at design cold. Air-sealing costs moss, clay and hours and saves 294 W. A wool or paper shutter core costs about 5–6 kg of fill for 1 m² at 5 cm thick. The four upgrades together save about 30 % of the seasonal wood (about 770 kg of dry wood a winter at the base load). Vestibule construction costs the most timber and saves the least heat in a family house.

## 16. Environmental limits
−40 °C snaps are expected (original §1) and the budget is set at −33 °C: at −40 °C the loads in Table 4 rise by about 15 % (ΔT 55 K ÷ 48 K), and a double window's inside surface falls to about −6 °C. Chinooks bring 100 km/h gusts and sudden thaws: wind pressure (370 Pa at 100 km/h on the windward face) drives leaks far past the stack pressure, and frozen plaster and clay chinking crack with thaw–freeze cycles. Wet fill loses its R-value, and fill that stays wet grows mould and rots. Pegs and joints shrink in dry winter air. Glass breaks in extreme cold if heated unevenly (a hot stove next to cold glass). Wood below −30 °C is brittle.

## 17. Risks
Fire from stoves, hot pipe and combustible fill: keep insulation at least 46 cm from single-wall pipe and 1 m from the bare stove, with a non-combustible fire-stop at the ceiling; never run single-wall pipe through a ceiling or wall. Carbon monoxide from a starved or back-drafting stove, from a smouldering fire or from a blocked cap. Moisture: mould causes illness; wet insulation fails. Falls and cuts: salvaged glass, roof work. Frostbite and hypothermia in a cold room. Poisoning from borax or treated lumber in fill; ash is caustic. Trapping: two exits from every sleeping area (original §7.3). Oily rags self-heat and ignite (original §5.2). Specialist review needed before: any chimney through a roof or wall, any communal or public room, any roof over 5 m, any masonry heater, any use of sodium borate or other fire retardant, and the stove clearance rules. Not specialist-reviewed.

## 18. Conditions
Summarised from §7: Standard (season, tools, time to cure: air barrier first, fill in lifts with a fill port, shutters of 5–10 cm with a wool or paper core, door filled and felted, vestibule, 100 mm duct, test and record); Resource-constrained (one room only, thinnest-workable fill from Table 2, seal first, accept R-1 to R-2 at glass, cold-cup test); Emergency (shelter in days: loose fill in lifts, stuff the door and window cracks first, cover glass at night, stove at 91 cm or 46 cm behind a shield, 100 mm duct or slot, watch, accept frost); Last resort (earth or snow-banked room, a fire in an earth hearth with a smoke hole, leave at the first sign of CO).

## 19. Cross-references
Original Vol 6 Ch3 §2, §4–§9; A06 Ch3 supplement (roof and heat budget); A06 Ch1 (sizing, tests); A06 Ch2 (levelling, sill and foundation, masonry assumptions); A01 Ch3 (stove, CO, chimney) and A01 stage01 (refuge heat budget); A04 (tools, glass, hinges); A05 (balance, thermometer); A07/A08 (community shelter planning); A10 (reference cards for squares, square roots and tables); Vol 5 Ch2 (stove sizing, chimney, creosote); Vol 1 Ch2 (R-values) and Ch3–Ch4 (CO, frostbite).

## 20. Sources and verification status
- **Calculations:** review/calc/a06_ch3b_envelope_calc.py with saved output review/calc/a06_ch3b_envelope_calc.out.txt; 41 assertions, all pass on the final run. Figure script review/calc/a06_ch3b_make_figures.py. Method (series and parallel resistance, Magnus saturation vapour pressure over water and ice, orifice flow, solar geometry, stored heat) is standard and was derived, not looked up.
- **Fetched or searched 2026-12-03 (search excerpts only; no page was opened in full):** film resistances Rsi = 0.13 and Rse = 0.04 m²K/W and an unventilated air layer of 0.18 m²K/W, from BRE BR 443 (2006), CIBSE "Conventions for U-value calculations" and a Scottish Government worked example. Pine thermal conductivity 0.1213 W/mK, Thermtest HFM measurement; wood about R 1.1 per inch, American Wood Council; straw bale about 0.26 m²K/W per inch (Engineers Edge), consistent with the original's R 1.5 per inch lower bound. Stove clearance 36 in and a 66 % reduction with a 1 in air-gap shield, from forum and social-media excerpts (hearth.com thread; Facebook posts quoting NFPA 211): secondary and weak.
- **ASSUMED and not verified:** clay plaster k = 0.8 W/mK; brick density 1,800 kg/m³ and specific heat 0.84 kJ/kgK; SHGC 0.6–0.75; outdoor RH 80 %; moisture of 40–50 g/h per adult; stoichiometric air 5.7 kg/kg dry wood; exchange of 1.5 m³ per door opening; shutters closed 60 % of the heating hours; the mould threshold of 80 % surface RH; surface temperature limit 60–70 °C for combustible walls; the original's R per inch and wood heating figures, as in A06 Ch3.
- **Not checked:** any code-based clearance, hearth thickness, ceiling clearance; the "about 100 times" air-versus-diffusion comparison; vapour permeance of hand-made materials; irradiance in Alberta; the original's claims about masonry heaters and straw-clay drying; local snow, wind and degree-days (as in A06 Ch3).
- **Verification label:** Draft; Calculation-checked by the author (script); not independently re-run; no physical test; not engineer-reviewed; Not specialist-reviewed. The stove-clearance and temperature-limit statements are Draft only and are on the review list (DECISION-002 priority 3: CO, stoves, chimneys and fire).
- **Findings for the correction register (all proposed, originals unchanged):** C-A06-23 shutter R-values; C-A06-24 humidity: room's capacity to carry water and frost on double glass above 28 % RH; C-A06-25 settling void; C-A06-26 vestibule saving; C-A06-27 stove clearance rounding (91 / 46 cm, pending a primary source); C-A06-28 door filling and door R; C-A06-29 thermal-mass duration; C-A06-30 combustion-air slot length and the 0.25 ACH limit.
- **Still to do for Ch3:** straw-bale and straw-clay construction details (original §4.2, §4.6), the loft and sleeping platform over the stove with a thermal check, the cold-snap routine, doors and hinges in extreme cold, and the checklists and common mistakes sections (original §10–§15).
