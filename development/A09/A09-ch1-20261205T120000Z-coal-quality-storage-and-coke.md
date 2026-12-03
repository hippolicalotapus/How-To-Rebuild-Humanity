# A09 Chapter 1D — Coal: field quality tests, as-fired energy, storage and self-heating, and coke

Status: DRAFT. NOT SPECIALIST-REVIEWED. Develops Vol09 Ch1 Part 5 (coal: know it, take it, store it, burn it) and Part 6 (making coke), with the field tests of Part 35 and Example A of Part 17. The original text is unchanged in the archive. Where this chapter disagrees with it, the disagreement is logged as a proposed correction (C-A09-8 to C-A09-10) and the original is not edited. Every number comes from review/calc/a09_coal_coke_calc.py (output saved beside it). No coal was tested, no mound was built and no stockpile was monitored. Energy figures for rank are from secondary copies of the ASTM D388 tables. Yield, bulk density and heat-up thresholds are ASSUMED or from the Original with its own [CHECK] tags. This chapter does not cover weapons, explosives or anything that is made to harm people.

Verification label: Draft; arithmetic Calculation-checked by the author only (one run, no second person); rank limits Source-supported (secondary copies, read 2026-12-04); everything about Alberta seams, caking behaviour, self-heating and mound performance is UNVERIFIED.

## 1. Purpose
To let a crew that has found an outcrop (a) decide in a day, with a kitchen balance and a tin can, whether the coal is worth hauling, whether it will coke, and what it will really deliver as fired; (b) size and rotate a stockpile so it does not heat itself; (c) burn it without poisoning the people who use it; and (d) make coke in a ground mound with a defined charge, shell, watch schedule and quench, and know what the coke will cost in coal.

## 2. Principles
1. **Coal is sold by energy, not by weight.** Water in the coal and ash in the coal both carry weight and no usable heat. Heat to boil off the water comes out of the fire. Net energy as fired: CV_net = CV_dry × (1 − M) − 2.44 × M (MJ/kg), where M is moisture as a fraction of wet mass and 2.44 MJ/kg is the heat needed to evaporate 1 kg of water at 25 °C. The formula ignores water made when the coal's own hydrogen burns, so it overstates by a small, unquantified amount.
2. **Rank is a ladder.** Rank runs from lignite through sub-bituminous and bituminous to anthracite. In ASTM D388 the sub-bituminous classes A, B and C span 19.3 to 26.7 MJ/kg gross on a moist, mineral-matter-free basis (8,300 to 11,500 Btu/lb), and high-volatile bituminous C, B and A span 26.7 to above 32.6 MJ/kg (11,500 to above 14,000 Btu/lb). Sub-bituminous coal is classed non-agglomerating (it does not fuse into a lump); only bituminous classes are commonly agglomerating. Those are lab bases, not what reaches your stove (Principle 1).
3. **Proximate analysis splits a dried sample into volatile matter, fixed carbon and ash.** The home tests below estimate the same three numbers with a balance and a lidded can. The can test is a relative measure only. It is not the standardised lab method and must never be compared to published volatile figures.
4. **Coking is a property of the coal, not of the method.** A coal either softens, swells and fuses as the volatile matter leaves, or it does not. Good coking coals are a narrow band inside the bituminous range. One reference puts good coking coal at 15–45 % volatile matter (dry, mineral-matter-free) and prime coking coals at 23–28 %. Not every bituminous coal cokes. The only answer for your seam is the swelling and can test (Section 7, step 9).
5. **Coke concentrates ash and sulphur.** Whatever ash and sulphur stays in the solid is divided by the yield. If all ash and sulphur stay in the coke, coke % = coal % ÷ yield. At 55 % yield that is a factor of 1.8. That is an upper bound, because some sulphur leaves in the gas.
6. **Heat that cannot escape starts fires.** Coal slowly takes up oxygen and warms itself. A pile loses heat through its surface and keeps it in its core, so a deep, fine, dusty, wet-then-dry pile with trapped air is the worst case. This chapter's rules are for reducing risk. The exact temperature thresholds below are ASSUMED and unverified.
7. **A mound is a leaky kiln.** In the ground-pile method (Original Part 6) a controlled share of the coal burns to bake the rest. Yield is lower than in a closed oven and the burn is difficult to regulate. The Original's closed-oven yield (55–70 %) and the mound's 45–60 % are both marked [CHECK] and stay unverified.
8. **Carbon monoxide has no smell.** Burning coal in any unvented space, or standing near a coking mound, can kill without warning. See the gas table in the Original Part 22.1, and A09 Ch1A for testing air.

## 3. Prerequisites
Original Parts 0, 5, 6, 20 and 35; A09 Ch1A (gas testing and ventilation) for any underground coal and for the gas hazards that apply to a surface pit; A09 Ch1C if the coal comes from an adit. A scale or balance (A05 and A04 for making one: a beam of straight dry wood, a knife-edge pivot and a pan on each side, standardised against known volumes of water). Vol05 Ch2 for stoves and chimneys. Vol04 Ch2 for why sulphur makes iron hot-short.

## 4. Materials
Lump coal (three samples per seam: top, middle and bottom of the face, from at least 1 m into the bank; Original Part 35). A steel can with a close lid (a food can with a lid wired on works); a hot fire; tongs; a clean, flat steel plate; a spoon; water; a thermometer if one survives, otherwise the hand-hold tests below. Clay or turf for shelling; straight poles for the chimney; dry wood for lighting; sand, shovels, rakes and water at the mound. Limestone dust is for tunnels (see Original 5.3) and is not needed here.

## 5. Tools and how to make them
- **Beam balance.** A 1.2 m straight dry pole, an iron nail through the middle held in two forked posts as a knife edge, and two hung pans of equal mass. Calibrate with 1, 2 and 5 litres of water (1 L ≈ 1 kg) in sealed containers. Section 9 item 2 shows that a balance resolution worse than 5 g makes moisture figures useless on a 200 g sample.
- **Sample can.** A tight lid with a single pinhole, about 2 mm. Without a pinhole, the can may burst; with a large hole, air enters and the coal burns instead of baking. Test the can empty first.
- **Heat probe for stockpiles.** A 2 m iron rod, pointed, with a cord handle and a wooden grip (rods conduct heat quickly to the hand). If no iron rod exists, a length of green hardwood with the end charred to a point is slower but safe.
- **Dust cover.** A damp cloth over the nose and mouth when handling dry fines. It does not filter smoke or CO; it only reduces dust.
- **Mound tools.** A long-handled rake (iron tines made as in A09 Ch2 once drafted, or hardwood pegs), a flat shovel, a bucket and a splash-board for quenching, a clay-mixing trough, and a pole to ram clay.
- **Watch table.** A board and chalk or charcoal to log time, colour of smoke and cracks sealed (Part 18 of the Original on records).

## 6. Substitutions
- **No balance:** compare equal volumes (a cup) of the dried and the wet sample by water displacement; this is crude and carries 10 % error. Better: build the beam balance above.
- **No steel can:** a clay crucible with a clay lid sealed with a pinhole works for the swelling test if it survives the fire. Test it empty first.
- **No clay for the mound shell:** turf cut with the grass inward, 15 cm thick, plus a cover of soil. Turf is leakier; expect a lower yield and more watching.
- **No iron rod for the stockpile probe:** use a long wooden pole and judge with the back of the hand after 2 minutes; warm to the touch means check again within a day.
- **Coal does not coke:** do not waste a mound on it. Burn it as it is; or make char briquettes as the Original says (1 part clay to 10 parts char). Use charcoal for smithing (Vol05 Ch2) until a caking seam is found.
- **No coal at all:** sub-bituminous coal averages about 1.2 to 1.4 times the energy of the same weight of dry wood (Original 5.1); charcoal is about twice. Plan with Section 14.

## 7. Procedure

### Standard conditions (a crew with a balance, a fire, time and a documented seam)
1. **Sample.** Dig 1–2 m into the bank. Take top, middle and bottom samples. Label them. Keep each in a closed tin so that moisture does not change before weighing.
2. **Moisture.** Weigh about 200 g, dry at 60–80 °C for a day, weigh again. Moisture % = (wet − dry) ÷ wet × 100. Worked example (calc section 1): 200 g to 150 g dry gives 25.0 %.
3. **Ash.** Burn the dried 150 g on a hot flat plate outdoors until only grey residue is left, then weigh it. Ash % (dry basis) = residue ÷ dry mass × 100. Example: 12 g gives 8.0 %. Ash on a standard-moisture basis = 8.0 × (1 − 0.25) = 6.0 %.
4. **Volatile (rough).** Heat the dried coal in the lidded can, 30–60 minutes, cool fully, weigh. Loss ÷ dry mass = rough volatile. Example: 48 g lost from 150 g gives 32.0 % (dry). Fixed carbon by difference = 100 − 8.0 − 32.0 = 60.0 % (dry).
5. **Rank screen.** Dry coal with volatile matter above about 30 % and no fused lump is low-rank; read the swelling test (step 9) before spending more.
6. **As-fired energy.** Use the chart (Figure A09-F06) or the formula. Example: dry gross 26.0 MJ/kg and M 25 % gives 18.89 MJ/kg net as fired. Dry 24, 28 and 32 MJ/kg at 15 % moisture give 20.0, 23.4 and 26.8 MJ/kg.
7. **Slacking, clinker, sulphur smell, drop test.** As Original Part 35. Record the result on the seam card.
8. **Decide.** Weigh as-fired energy (step 6), ash, slacking and handling together. Check against the Part 20 stripping ratio before opening a pit.
9. **Coking screen.** Put a pea-sized crushed sample on a hot spoon. A caking coal swells, bubbles, then sets as a puffed, fused lump. Run the can test on lumps: hard, silver-grey, ringing lumps are a promising sign; crumbs are a no. This is a screening result. Only a small trial mound (the 200 kg charge, Section 9 item 8) says what the coke will really be.
10. **Stockpile.** Build to Section 9 item 5 (under 2 m high, loose, air gaps); probe every day in the first month (Section 10).
11. **Coke mound.** Use the 200 kg trial charge first (calc section 6: inner dome 1.0 m wide, outside width 1.26 m with 12.5 cm clay). When it works, step up to the Original's 2 m × 1 m mound, which the calc shows holds about 1,100 kg of loose lump coal (Figure A09-F05).
    a. Clear and level a site of dry, firm ground 4 m across, with no tree or building within 10 m, upwind of any camp.
    b. Place the chimney pole upright, and lay 4–6 base air holes radially from the pole to the edge (a stick or a split log as the former).
    c. Stack lump coal (fist to egg size) around the pole in a dome. Keep fines out: they clog the air paths and burn away.
    d. Light a wood fire in the base holes until the coal is burning evenly and the first thick, yellow-brown smoke thins.
    e. Cover with 12.5 cm of wet clay or turf (about 0.8 m³, or 1,400 kg wet clay, for the 2 m mound; calc section 6), leaving the chimney open and closing most base holes.
    f. Pull the pole after lighting so that a hole is left in the top.
    g. Watch every 4 hours for the first 2 days, then 3 times a day: seal cracks with the reserve clay (about 20 % of the shell volume, 0.16 m³); log smoke colour and cracks.
    h. At the first clear blue, thin fume, close the top and base holes completely.
    i. When the clay is no longer hot to the hand and the mound has been smokeless for 12 h, open from the leeward side and quench the coke with the least water that stops glowing. Spread it to cool. Do not leave a hot heap.
12. **Weigh the output and log the yield.** Yield = coke mass ÷ coal charged. If below 40 %, the mound leaked; seal better next time. If above 70 %, the coal may not have baked fully; test a lump by breaking it.

### Resource-constrained conditions (no thermometer, one tin can, no scale)
Use the hand-hold and volume tests of Section 6. Estimate moisture by weighing equal volumes before and after drying. Run the can test and spoon test only. Treat all numbers as plus or minus 30 %. Make the trial mound 200 kg only. Do not scale up until three trial mounds give coke that rings when dropped.

### Emergency conditions (fuel is short this winter, the pit is flooded or frozen, and the people need heat)
Burn coal as it is, in a stove with a working chimney and a draught test (Vol05 Ch2). Stop making coke; it costs half the coal's weight. Dry what you will burn under a roof with side vents. Burn the oldest coal first. Never sleep in a closed room with a coal fire or glowing embers. Never burn coal in an unvented stove. A CO alarm cannot be assumed to exist; ventilate for at least a minute every hour and watch for headache.

### Last-resort conditions (no seam test is possible, no balance, no time)
Choose the seam on three things you can see: a black, hard, blocky coal that does not crumble when dropped from 1 m; low ash on a burn test; no rotten-match smell. Burn it for heat only. Do not use it for smithing or in an enclosed stove without a chimney. Do not attempt coke. Keep any pile small (the 2 t limit here is ASSUMED, not sourced). If nobody knows how, say so and ask for help rather than improvising a mine entry.

## 8. Drawings
- **A09-F05:** the ground-pile mound in section (Figure A09-F05, 2 m wide, 1 m high, 12.5 cm clay, 15 cm pole, base air holes).
- **A09-F06:** net as-fired energy against moisture for dry gross values of 24, 28 and 32 MJ/kg.
- **Text drawings:** Original 25.6 (coke mound section) and 25.2 stay as the Original's sketch; no change.

## 9. Measurements and formulas (with worked examples)
All values below are reproduced in review/calc/a09_coal_coke_calc.py.
1. **Moisture, ash, volatile, fixed carbon.** M = (m_wet − m_dry)/m_wet; A = m_ash/m_dry; V = m_lost/m_dry; FC = 100 − A − V (%, dry). Conversion to as-received multiplies each dry figure by (1 − M). Check: 6.0 + 24.0 + 45.0 + 25.0 = 100.0 %.
2. **Scale error.** For a reading resolution r, moisture error is about ±0.31 percentage points for r = 1 g, ±1.56 for 5 g, ±3.12 for 10 g on a 200 g sample (calc section 1). A 20 g sample would multiply each by 10.
3. **Net energy as fired.** Section 2 principle 1. Table:

| Dry gross CV (MJ/kg) | M = 5 % | M = 15 % | M = 25 % | M = 30 % |
|---|---|---|---|---|
| 24 | 22.68 | 20.03 | 17.39 | 16.07 |
| 28 | 26.48 | 23.43 | 20.39 | 18.87 |
| 32 | 30.28 | 26.83 | 23.39 | 21.67 |

4. **Village coal need.** Original Example A is confirmed. 3–5 t per household × 50 households = 150–250 t heating; plus 20–50 t other = 170–300 t. A six-person crew at 5 t/day for 60 days is 300 t, equal to the upper demand and 176 % of the lower. Energy cross-check: 4 t at 20 MJ/kg is 80 GJ, which equals 5.2 t of dry wood at 15.5 MJ/kg. The Original's wood equivalent of 4–6 t for 3–5 t of coal is narrower than the calc gives: 3 t at 18–22 MJ/kg is 3.5–4.3 t of wood, and 5 t is 5.8–7.1 t, so the full range is about 3.5–7.1 t (C-A09-10).
5. **Stockpile windrow.** Triangular section: base = 2h/tan φ, area = ½ × base × h, length = V ÷ area, V = tonnes × 1000/ρ. With ρ = 800 kg/m³ and φ = 35° (ASSUMED): a 2 m high pile has a base 5.71 m wide and a section of 5.71 m². 100 t (125 m³) needs 21.9 m; 300 t (375 m³) needs 65.6 m. At 1.5 m high, 100 t is 38.9 m long. Rotation: draw one-twelfth of the stock each month (100 t gives 8.3 t per month).
6. **Coke mass and energy.** Coke mass = y × charge. If coal is 30 MJ/kg dry and coke 29 (Original, CHECK), the share of energy kept in coke is y × 29/30: 44 % at y = 45 %, 53 % at 55 %, 58 % at 60 %, 68 % at 70 %.
7. **Ash and sulphur concentration (upper bound).** Coke % = coal % ÷ y. At y = 55 %: 6 % ash coal gives 10.9 % ash in coke, 10 % gives 18.2 %; 0.5 % sulphur gives 0.91 %, 1.0 % gives 1.82 %.
8. **Mound volume and clay.** A spherical cap with base radius a and height h has V = πh(3a² + h²)/6 and curved area S = π(a² + h²). Outside 2 m × 1 m: V = 2.09 m³, S = 6.28 m². With 12.5 cm clay, inner volume (less a 15 cm × 1 m chimney, 0.018 m³) is 1.39 m³, holding 1,108 kg of loose lump coal at 800 kg/m³. Clay volume about S × thickness = 0.79 m³ or 1,414 kg wet at 1,800 kg/m³ (ASSUMED). Charge sizes: 200 kg needs 0.25 m³ (inner width 1.01 m); 500 kg needs 0.62 m³ (1.35 m); 1,000 kg needs 1.25 m³ (1.69 m inner, 1.94 m outer, 0.97 m high with 12.5 cm clay).
9. **Mass leaving.** 1,000 kg at 55 % yield sheds 450 kg as tar, gas, water vapour and burned coal. No plume concentration is claimed.

## 10. Inspection and tests
- **Coal on receipt:** drop test (more than half fines is poor), a burned pea for sulphur smell, a spoon test for swelling, a water-soak test for slacking. Record against the seam.
- **Stockpile daily for the first month, weekly after:** rod probe at four points, 1 m apart, 1 m deep; compare to the pile mean. Steam, warm ground, sulphur smell and melted snow are alarms (Original 5.4).
- **Coke:** lumps should ring when struck, be silver-grey and hard, and survive a 2 m drop onto a stone with less than one-third breaking into fines. These thresholds are ASSUMED, not sourced. Burn a handful in a forge to check that it holds its shape and does not spall; test a weld or a bloom only after the first heat gives clean fire.
- **Records:** yield, coal source, date, watch log (Original Part 18).

## 11. Failure modes
| Failure | Cause | Sign | Response |
|---|---|---|---|
| Stockpile heats | Deep pile, fines, wet then dry coal, trapped air | Steam, warm ground, sulphur smell | Dig out and spread in thin layers; water gently; use that coal first |
| Mound burns to ash | Too much air, fines in the charge, early opening | Flame at shell; white ash | Seal cracks; close holes; reduce air; next time use lump only |
| Mound yields powder | Coal is non-caking | Crumbs after cooling | Stop making coke from that seam; briquettes or direct burn |
| Coke full of clinker or sulphur | High-ash or high-sulphur coal | Glassy lumps; hot-short iron | Use different coal; charcoal for smithing |
| Can bursts in test | No pinhole | Loud bang, flying lid | Always pinhole; stand back; wear eye cover |
| Dust explosion risk in storage or mine | Fine dust cloud, ignition | Dust deposits on beams | Wet down, sweep, keep ignition out; dust control as Original 5.3 |
| CO poisoning | Burning coal in a closed room | Headache, nausea | Move outside, fresh air, first aid (A01 Ch4); do not go back until vented |
| Quench steam burn | Pouring water on hot coke | Scald, steam | Standing back, a long hose or splash-board, little water |

## 12. Troubleshooting
- **Moisture result changes between tests:** sample dried unevenly; use smaller pieces; weigh until two readings agree.
- **Ash is high at the outcrop:** the outcrop is weathered and mixed with soil; dig deeper (Original Part 35).
- **Coke breaks when thrown into the forge:** under-baked or lumps too small; extend the burn; sieve and use only lumps larger than a walnut.
- **Smoke from the mound stays yellow after 4 days:** too little air or wet coal; open a base hole slightly in clear weather, close again after 6 hours.
- **Stove fills the room with soot:** the chimney is too short or damp; see Vol05 Ch2.

## 13. Maintenance
Coal sheds: roof with side vents, floor raised or drained, ash pit emptied weekly, stock rotated. Mound site: re-level and clear before each use; discard burned soil. Tools: dry, oil the iron, replace cracked cans. Balances: re-check with a water standard each season.

## 14. Resource use
Coke costs coal. At 55 % yield the heat saved over burning raw coal is only part of what you invested: 47 % of the coal's energy leaves in the tar and gas (calc section 5). Time: a 1,100 kg mound needs two to three people on watch for two to seven days, plus a day to build and a day to quench. Clay: about 1.4 t wet for the 2 m mound. If wood is available and the forge is small, charcoal is the cheaper way to reach smith heat; coke becomes worth the coal only when bloomery and forge demand outgrows charcoal supply (Original 6, Vol09 Ch2). Per 1 t of coke at 55 % yield, expect to mine 1.82 t of coal.

## 15. Environmental limits and context
Frost and wet ground lower the yield and make clay shells fail: avoid coking in frozen ground or heavy rain (Original Part 29). Wind drives air through the shell on the weather side; build a windbreak or choose a sheltered site. Smoke and tar reach long distances: keep away from water, gardens and the village. Do not use coal ash on food beds or in water filters (Original 5.6). Old coal seams can burn for decades; do not dig near any steaming ground.

## 16. Risks
Carbon monoxide; tar vapours (irritants and suspected carcinogens per Original); scalds from quench steam; burns; dust inhalation; spontaneous combustion; collapse at the pit face; hot-short iron if sulphur is high. Methane and dust explosions underground are covered by Original 5.3 and A09 Ch1A; no ignition source is allowed in a gassy heading. Specialist review required: chimney and stove design for coal, mine gas procedures, and any use of coal-derived tar in medicine or food contact (do not).

## 17. Cross-references
Original Vol09 Ch1 Parts 0, 5, 6, 17, 18, 20, 22, 25, 29, 35; A09 Ch1A (gas testing, ventilation); A09 Ch1B (salt: the evaporation fuel budget uses the same wood-and-coal energy figures); A09 Ch1C (adit and timber); A09 Ch2 (steel and machine tools, not yet drafted: it will use coke for iron smelting and forge fuel); Vol04 Ch2 (hot-short); Vol05 Ch2 (stoves, chimneys, charcoal); Vol06 Ch3 (house heating); A01 Ch4 (first aid); A05 and A04 (measuring tools).

## 18. Sources and verification status
- ASTM D388 rank limits, as tabulated on USGS Circular 891 Table 1 (pubs.usgs.gov/circ/c891/table1.htm) and a ScienceDirect "Coal Rank" excerpt, read 2026-12-04. Secondary copies; not read in the standard itself. Btu/lb to MJ/kg by 0.002326, run in code.
- Good coking coal ranges (volatile 15–45 % dry mineral-matter-free; prime 23–28 %): ScienceDirect, "Evaluation of coal for metallurgical applications", excerpt read 2026-12-04; secondary.
- Latent heat of water 2.44 MJ/kg at 25 °C: standard physical constant.
- The Original text of Vol09 Ch1 Parts 5, 6, 17, 22, 35 (archive copy), read 2026-12-04.
- Not checked: Alberta Geological Survey data for any named seam; any Alberta coal's caking behaviour; self-heating limits; mound yield; bulk density of any real Alberta coal; stove and chimney performance; any mining code. Nobody has tested coal or coke from this chapter.

Verification label: **Draft**. Calculation-checked by the author only (one script run, hand-checked examples: 200 → 150 g = 25.0 %; 12/150 = 8.0 %; 26 × 0.75 − 2.44 × 0.25 = 18.89; 2.09 m³ cap volume; 1,000 kg × 0.55 = 550 kg). Not specialist-reviewed. Not physically tested.

Proposed corrections (additive, in registers/CORRECTION-REGISTER.md): C-A09-8 (Original 5.1 energy values are lab bases, not as-fired); C-A09-9 (can-test volatile is not standard volatile matter); C-A09-10 (Original Example A's wood-equivalent range of 4–6 t is narrower than the energy arithmetic: 3.5–7.1 t).
