# B08 Chapter 4: Hand-dug wells, covered cisterns and rock catchment

Volume B08 Desert and semi-arid. Chapter status: complete draft, written 2026-12-05 by task T2. Not specialist-reviewed (no engineer, hydrogeologist, masonry or confined-space specialist has read it), not field-tested. Folded from development/B08/B08-ch2-20261203T210000Z (dated 2026-12-03). Arithmetic was run in `review/calc/B08_ch2_wells_calc.py` and re-run on 2026-12-05; the output is identical to `review/calc/B08_ch2_wells_calc.out.txt`. One source page was read by the draft's author (Alberta Health Services, "Shock Chlorination Procedure for Contaminated Wells", opened 2026-12-03); it was not re-opened in this run. `[UNVERIFIED]` means not checked against a source in this run or marked unverified by the draft. **Digging a well is among the most lethal jobs in this book. Read section 1 before you pick up a spade.**

## Purpose and when to use this chapter

Use this chapter when you need to hold or reach water without a pump or a drilling rig: (a) a hand-dug well to shallow groundwater, (b) a covered cistern filled from a prepared rock or hardpan catchment, or (c) a rock-hollow or earth-dam store used only where nothing better exists. It gives the arithmetic to size each, and it says plainly when not to dig. It follows chapter 3, which tells you how much water people need; chapter 5 and chapter 6 use the water you obtain here. The wider well, pump and irrigation material is in A06 library v06 c4 and is not repeated.

## 1. Safety warnings (read first)

1. **Never dig, enter or deepen a well or pit alone.** At least three people for any digging: a digger, a person at the surface who never leaves, and a runner or relief. A shaft that is only a few metres deep can kill.
2. **Never work below an unlined face deeper than about 1.0 m** (rule of thumb, `[UNVERIFIED]`; collapses at lesser depths have killed). In loose sand or silt, line as you dig or sink a ring (section 7). If you cannot line it, dig a wide sloped pit instead of a vertical shaft (section 5, last resort), or do not dig.
3. **Collapse, falling objects and bad air are the three killers.** Soil, stones and tools fall on the digger. Oxygen-poor or carbon-dioxide-rich air collects at the bottom of a shaft and can overcome a person in seconds with little warning.
4. **Never send a second person down after a digger who has collapsed, gone quiet or complained of dizziness.** The second descent into bad air is the classic fatal sequence. Haul the first person up by the harness line from the surface. If they do not come up, the writers of this chapter have no rescue procedure to offer beyond "do not make it two victims". Rescue from a well needs trained people with breathing apparatus.
5. **The candle or lamp check is a crude traditional test and it can fail.** It does not detect all bad air, it cannot detect carbon monoxide, and an open flame can ignite flammable gas. Use it only as an extra check after ventilation, and do not enter where there is any doubt (section 7 step 9). A gas meter is far better where one exists (confined-space practice is to enter only if oxygen is 19.5 to 22 %, per the draft's OSHA 29 CFR 1915.12 search excerpt, which is not a well manual).
6. **No one stands under the bucket.** A dropped tool is a projectile. Tools stay off the shaft edge. The digger wears a hard hat or hardwood-and-leather helmet and a chest harness on a belay line held by the surface person, separate from the bucket rope.
7. **Dry channels flood without warning.** A dry wadi can run bank-full from a storm that fell out of sight upstream. Never dig, camp or leave goods or stock in a dry bed in or near the rainy season; build wells above flood height on the bank (ch 8).
8. **Heat.** A digger in hot ground in the sun is at risk of heat stroke (ch 3). Dig at dawn, in shade, with water at the surface.
9. **Chlorine bleach is corrosive.** Goggles and rubber gloves; ventilate; never mix with acids or ammonia.
10. **An empty buried tank can float.** Groundwater uplift can lift or crack a buried empty tank (Example D).
11. **What the arithmetic cannot tell you:** how stable the soil is, whether the ground has gas, whether the lining is bonded, or how deep the water is. If in doubt, stay out and do not build.
12. **Local knowledge comes first.** People who have dug and kept wells in this ground know the water, the flood levels and the soil. Where their practice and this chapter differ, prefer theirs.

## 2. Prerequisites and cross-references

- This volume: ch 3 (daily water need, treatment, heat); ch 5 (shelter and cooling); ch 6 (salinity before you irrigate); ch 8 (flash floods, travel); ch 12 (printable cards).
- A01 ch 3 (safe water and sanitation: purification, siting away from latrines). A05 ch 1 (water survey and runoff). A06 library v06 c4 (wells, pumps and irrigation). A07 ch 4 (tapes, levels and units), ch 5 (surveying), ch 7 (heat and fluids). A09 ch 3 (quarrying) and ch 1 (salvage hazards).
- Other B volumes: B05 ch 3 (the plan names it; runoff control and cistern sizing in the dry-summer climate, not re-read in this run). B04 and B06 roof-catchment, first-flush and bleach-dosing material was cited by the draft second-hand.
- Basic masonry or clay work (A06 library v06 c2, A04 library v04 c3 for lime and clay), a rope and a sound anchor.

## 3. Materials and tools, with substitutes and how to make them

| Item | Purpose | Standard | Substitute | How to make it |
|---|---|---|---|---|
| Digging tools | Dig and lift | Pointed spade, short pick, bucket, rope | Hardwood digging stick with fire-hardened tip (loose sand only); pick with hafted hard stone or forged point (A05, A04 ch 1) | Haft the stone with hide or cord; fire-harden stick tips in ash |
| Lining | Hold the shaft | Stone, fired brick or concrete rings, mortar | Dry-stone or mud-mortar laid on a wide base; clay rings | Lay long stones bonded into the soil (section 7) |
| Curb | Foundation ring of the lining | Timber or stone ring | Heavy stone ring or sunk ring (section 7) | Ring of timber or heavy stones as foundation |
| Windlass | Lift bucket | Log barrel on two forked posts with a crank | Pole-and-rope windlass, simple pulley | Barrel on two forked posts, rope wound around it, size with Example E |
| Plumb line | Check vertical | Stone on a cord | Any weight on a cord | Mark every 0.5 m for depth and water level |
| Harness and belay | Digger's life line | Chest harness with a separate line | Wide cloth or hide chest band, braided rope | A04 library v04 c5 for cordage; never tie to the bucket rope |
| Air check | Crude check after ventilation | Lit candle or small oil lamp on a cord | A gas meter if any exist | See safety 5 and section 7 |
| Lime plaster | Seal for a cistern | Burn limestone, slake, mix with sand (A04 library v04 c3) | Clay plaster, for cisterns only | Plaster is a seal and never structural |
| Screens | Keep debris out | Cloth or fine wire | Woven reed or mat | Place at the inlet and overflow |
| Bleach | Disinfection | Household bleach, 5.25 %, no additives (per the draft's AHS source) | Per A01 ch 3 | See section 12 |

Preferred materials: stone, brick or concrete rings, lime or cement mortar, timber for shoring and a strong cover, rope, pulley and bucket, plastic or ceramic-lined cistern. An ash or charcoal filter takes out grit only; it is not a disinfectant. Palm and plant-fibre rope strength is `[UNVERIFIED]`: inspect it every use.

## 4. Region-specific data

### 4.1 Where groundwater is found

Groundwater is found where water collects and stays: below the beds of dry streams (alluvium), at the foot of cliffs and dunes, on the outside of bends, where green plants persist through the dry season, and where rock changes. None of these is a guarantee. Plant indicators are regional: rushes, willows and cottonwood in the north, tamarisk and acacia in hot deserts `[UNVERIFIED as indicators here]`.

### 4.2 Rain and catchment

1 mm of rain on 1 m² is 1 L. Dry-country rain is rare, intense and uneven, so the store must carry water through whole seasons or years. Cover beats size: in hot dry air an open water surface can lose metres of depth a year (Table 5, `[UNVERIFIED]`), while a covered tank loses almost none. A smaller covered cistern often holds more usable water than a larger open pond.

Planning runoff coefficients C (all `[UNVERIFIED]`; A05 ch 1's rational method has its own values, use the lower number): bare rock on a gentle slope with crevices 0.5 to 0.7; hard-packed clay or plastered catchment 0.5; sandy soil 0.1 to 0.3.

### 4.3 Formulas

- Water in a cylindrical well, litres: V = π × (d/2)² × h × 1000, d and h in metres.
- Catchment yield, litres: Y = A × P × C (A in m², P in mm, C the runoff coefficient).
- Cistern volume for a dry period, m³: Vc = n × q × D / 1000 (n people, q L/person/day, D days), plus a reserve of 20 % for evaporation, silting and spills.
- Shock chlorination dose: water volume V litres at 50 mg/L; household bleach at 5.25 % contains 52.5 g/L = 52 500 mg/L; mL of bleach = V × 50 / 52 500 × 1000 (draft's AHS source).
- Recovery rate of a well, L/min: q = (π × (d/2)² × s × 1000) / t, with s the metres of water that returned in t minutes after bailing.
- Tank wall load: for an open-top cylindrical wall, hoop tension at the base T = ρ × g × h × r (N per metre of wall height), ρ = 1000 kg/m³, g = 9.81.

### 4.4 Tables (from `B08_ch2_wells_calc.py`, re-run 2026-12-05)

**Table 1. Water in a vertical lining.**

| Inside diameter | L per metre of depth | L per foot |
|---|---|---|
| 4 in (0.10 m) | 8.1 | 2.47 |
| 6 in | 18.2 | 5.56 |
| 8 in | 32.4 | 9.88 |
| 36 in (0.91 m) | 656.7 | 200.2 |
| 48 in (1.22 m) | 1167.5 | 355.8 |

**Table 2. Check against the AHS dose table (50 mg/L, 5.25 % bleach).** The draft's source gives 4.75, 10.5 and 18 mL for 5, 10.9 and 19.1 L of water per foot of casing at 4, 6 and 8 in. The script's arithmetic gives 4.76, 10.38 and 18.19 mL, all within 6 % of the source, consistent with source rounding. The source's volume of water per foot is about 1.9 to 2.0 times the casing's own volume (the script's ratio: 2.02, 1.96 and 1.93), so the source dose treats roughly twice the standing volume. This chapter's rule is to mix **1.5 to 2 times** the standing volume `[UNVERIFIED: the factor is the draft's reading of the source, not re-opened]`.

**Table 3. Rock or hardpan catchment yield, litres.** Rainfall depths are illustrative; use your own rain jar log.

| Area (m²) | 150 mm, C 0.5 | 150 mm, C 0.7 | 250 mm, C 0.5 |
|---|---|---|---|
| 200 | 15 000 | 21 000 | 25 000 |
| 500 | 37 500 | 52 500 | 62 500 |
| 1000 | 75 000 | 105 000 | 125 000 |

**Table 4. Cistern volume for a dry period, m³, before the 20 % reserve.**

| People | L/person/day | Days | m³ |
|---|---|---|---|
| 10 | 10 | 180 | 18.0 |
| 10 | 5 | 180 | 9.0 |
| 20 | 10 | 240 | 48.0 |

**Table 5. Open-water loss, assumed 2.5 m/yr × 0.7 pan factor, `[UNVERIFIED]`.**

| Surface area (m²) | Loss (m³ per year) |
|---|---|
| 2 | 3.5 |
| 5 | 8.75 |
| 10 | 17.5 |

**Table 6. Cylindrical cistern: volume and wall load.**

| Diameter (m) | Height (m) | Volume (m³) | Hoop tension at base (N/m) |
|---|---|---|---|
| 2 | 3 | 9.42 | 29 430 |
| 3 | 3 | 21.21 | 44 145 |
| 4 | 2.5 | 31.42 | 49 050 |

These are the loads a wall must carry if it is a free-standing open tank full of water; a tank buried in firm ground is propped by the soil but a cracked buried wall cannot be checked. Table 6 does not design a stone cistern: seek a masonry specialist for walls above 2 m depth.

### 4.5 Digging effort

A pair can excavate roughly 1 to 2 m³ of soil per person-day in easy soil `[UNVERIFIED]`. The draft counted 1.13 m³ per metre of a 1.2 m shaft (script area 1.131 m²). That area is for the inside of the lining. You dig a larger hole than the finished bore: with 0.2 m of lining on each side the dug diameter is 1.6 m and the area is π × 0.8² = 2.01 m², or about 2.0 m³ of soil per metre of depth (a correction made in this run; the draft's figure undercounts the soil). Lifting soil out of a deep shaft adds to the labour. Lime burning uses fuel (A01 ch 5).

## 5. Four operating conditions

- **Standard.** Stone, fired brick or concrete rings, lime or cement mortar, timber for shoring and a strong cover, rope, pulley and bucket, a lined or plastered cistern, screens, bleach.
- **Resource-constrained.** Dry-stone or mud-mortar lining laid on a wide base; clay-plastered stone cistern; a pole-and-rope windlass; ash or charcoal filter for grit only.
- **Emergency (people stranded at a seep or dry wadi).** Dig a **scoop hole** no deeper than shoulder height beside, not in, the lowest damp point. A scoop is not a well: nobody works below head height. Let it fill, bail the first silty water, protect it with branches against animals, treat the water before drinking (ch 3, A01 ch 3). If water does not appear by roughly knee-to-hip depth below the damp sand, stop and do not dig a deep shaft with fewer than three people (judgement rule, `[UNVERIFIED]`). Dig at dawn or dusk and drink as you work (ch 3 Example F).
- **Last resort.** If a shaft must go deeper than 1.5 m with no shoring materials, dig a wide, stepped, sloped-sided pit rather than a vertical shaft: side slopes no steeper than the ground will stand, in loose sand about 1 horizontal to 1 vertical or flatter (`[UNVERIFIED]`). It moves much more soil but avoids burying a person. A pit that is not lined will slump; watch for cracks at the edge and for soil trickling, and get out.

## 6. Finding a site

1. Walk the ground in the dry season after a hot spell. Mark damp sand, green plants, converging animal tracks and bird flight lines at dusk.
2. Dig test scoops (shoulder height, nobody below head height) at three to five points along a dry stream bed, on the outside of bends and where rock narrows the channel and forces water up.
3. Record each hole: depth to damp sand, depth to free water, time to fill, taste. Very salty water cannot be used for crops or most drinking; chapter 6 covers salt in soil, and a separate brackish-water chapter does not exist in this volume yet.
4. Choose the site with the shallowest water and nothing dirty uphill. Place the well at least 30 m from any latrine, stable or compost, and up-gradient of them (a common planning figure, `[UNVERIFIED]`; check A01 ch 3).
5. Avoid the channel centre where flash floods scour. Build above flood height on the bank, with the apron sloped away.

## 7. Steps: digging and lining a hand-dug well (standard)

1. Mark a circle on the ground. A diameter of 1.0 m inside the lining is the minimum for one digger; 1.2 m gives room to work (Table 1).
2. Dig the first 1 m and lay a **curb**: a ring of timber or stone as the foundation of the lining. The lining sits on it and can be lowered as soil is dug beneath it (the curb method; in soft sand the ring sinks as soil is removed from inside).
3. Build or place the lining in lifts: dry-stone with long stones bonded into the soil, brick or concrete rings. Keep the shaft vertical with the plumb line every 0.5 m.
4. Never let anyone work below an unlined face deeper than about 1.0 m. In loose sand or silt, line as you dig or use the sinking-ring method.
5. A person at the surface at all times, in sight and talking. The digger wears a hard hat or hardwood-and-leather helmet and a chest harness with a belay line held by the surface person (not tied to the bucket rope).
6. Lift soil and rocks in a bucket with a lid or a rope net. No one stands under the bucket. Keep tools off the edge.
7. Raise the lining 0.3 m above ground as a rim and build a sloped **apron** of clay or lime around it, 1 m wide, draining away from the well.
8. Cover with a heavy lid with a small hatch. Leave a bucket and rope in a clean place; a hand-pulled bucket should not be set on the ground.
9. **Ventilate before every descent.** Lower a branch bundle, or hang a sheet of cloth in the shaft on a rope and flap it for 10 minutes, then do the lamp check (safety 5). Repeat each day, because gas may collect overnight. If a digger feels dizzy, headachy, breathless or unusually tired, haul him up at once by the harness. Do not send a second person down to help.
10. When the digging reaches water, continue only 0.5 to 1 m below the water surface, with a bailing party. Deepen at the driest time of the year, when the water table is lowest.
11. Bail the well dry, or as dry as possible, and record the recovery (Example C). Then clean the floor and put in a bed of clean gravel 0.2 m thick.
12. Disinfect (section 12).

## 8. Building a covered cistern from rock or hardpan catchment (standard and resource-constrained)

1. Choose a rock slab or hardpan with a natural fall to a low corner. Clean it of soil, dung and loose stone. Build a low stone or clay lip (0.1 m) along the upslope edge to keep out runoff from dirty ground, and low guide walls to funnel flow to one inlet.
2. At the inlet dig a **settling pit** 0.5 m deep as a silt trap, with a cloth or fine wire **screen**. Then a **first-flush diverter**: the first minutes of rain wash dust and droppings off the rock. Starting rule: about 10 L per 50 m² of catchment (the draft cites B06 and its source yourhome.gov.au; second-hand, `[UNVERIFIED]`); scale up for dusty rock. A movable diverting board is fine.
3. Dig or build the tank in cooler ground or in shade: a cylinder of dry-stone or brick lined with lime or clay plaster, or clay rings. Table 6 gives hoop loads. A stone cistern is not designed by this chapter beyond rules of thumb.
4. Put a sloped, sealed roof or flat lid with a locked hatch, a screened overflow pipe higher than the inlet, and a drawing-off pipe 0.2 m above the floor so that silt stays behind, with a tap or a bucket well.
5. Cure the plaster by keeping it damp for at least several days (`[UNVERIFIED]`), and fill slowly.
6. At first fill, discard the first tank-full if it tastes of lime. Treat the water as in section 12.
7. Anchor or fill an empty buried tank against uplift (Example D).

A rock-hollow or earth-dam store, the third option, is a last choice: it evaporates and is fouled by animals. In the Palliser belt prairie sloughs and dugouts are the realistic storage, but they evaporate and freeze, so treat them as secondary to a covered tank (section 14).

## 9. Worked examples

**A. Standing volume and dose.** A well lined 1.2 m inside diameter has 3 m of water. V = π × 0.6² × 3 × 1000 = 3393 L. Mix 1.5 × V = 5089 L of solution at 50 mg/L. Bleach = 5089 × 50 / 52 500 × 1000 mL = 4847 mL, about 4.8 L of 5.25 % bleach. Contact for 8 hours (draft's AHS source), then flush; sample after 7 days (sampling needs a lab or a test kit, not always available).

**B. Cistern from rock.** 10 people, 10 L/person/day, 180 dry days: 18 m³, plus 20 % = 21.6 m³. A catchment of 500 m² at 150 mm and C 0.5 yields 37 500 L = 37.5 m³ in one year of average rain. One good year fills the cistern, but a year at 60 % of average gives 22.5 m³, which only just does. Plan a second year of storage or a second cistern if possible. What the arithmetic cannot tell you: whether the rain will come, in what bursts, and whether the cistern's walls will hold when full.

**C. Recovery test.** Bail a 1.2 m well down 0.5 m; it refills 0.5 m in 40 min. q = π × 0.6² × 0.5 × 1000 / 40 = 565.5 / 40 = 14.1 L/min = 20 358 L/day at that low head. Inflow falls as the level rises and falls in the dry season, so plan on a **fraction** (for example one third, an arbitrary planning cut, `[UNVERIFIED]`) and re-test every dry month. Even a third, 6 786 L/day, would be too good to be true in a patchy shallow aquifer: measure, do not assume.

**D. Uplift.** An empty buried round tank of 7.85 m³ displaced volume experiences about 7.85 × 1000 × 9.81 = 77 kN of uplift when groundwater surrounds it. Wet-season flooding can float an empty tank. Keep it full, or anchor it, or site it high.

**E. Windlass load.** Bucket (4 kg) plus 20 L water (20 kg): 24 kg × 9.81 = 235 N before dynamic and friction factors. Design with at least 4 times margin (planning rule, `[UNVERIFIED]`).

## 10. Seasonal calendar

| Phase | Hot desert (generic) | Semi-arid southern Alberta |
|---|---|---|
| Dry season, lowest water table | Deepen wells now (step 10); recovery test each month; rope and lid check | Late summer: wells and dugouts at their lowest |
| Hottest weeks | Dig only at dawn; keep the cistern covered; check evaporation loss | Same, smaller numbers |
| Rain or flood | Clean silt pits and screens; first-flush; fill the cistern; keep out of dry channels | Spring melt and storms: catch, clean, test |
| Cold season | Cold nights; low demand | Frost: cover below frost depth or insulate; a shallow open apron will heave (section 14) |
| Annually | Re-disinfect if tests are positive; inspect lining for bulging and gaps | Same |

## 11. Hazards: what kills, early signs, what to do

| Hazard | Early signs | What to do |
|---|---|---|
| Shaft collapse | Trickling soil, cracks at the edge, bulging lining, stones loosening | Everyone out; backfill; rebuild; do not re-enter |
| Bad air | Digger dizzy, drowsy, headachy, breathless, unusually tired; lamp flame dims | Haul up at once; ventilate; do not descend after them |
| Falling objects | Tools near the edge, bucket without a lid | Lidded bucket; no one under it; tools off the edge |
| Drowning | Bailing party below the water line, failing rope | Bail from above; rope check each use |
| Flash flood | Distant storm, rising water in the bed | Leave the channel at once; build above flood height |
| Heat | Headache, confusion in the digger | Shade, water, stop digging (ch 3) |
| Chlorine | Eye or skin splash, fumes | Goggles and gloves; flush with water; ventilate |
| Salt or contamination | Salty taste, foul smell, cloudy water | Do not drink or irrigate until treated and tested (A01 ch 3, ch 6) |

## 12. Water safety: disinfection and drinking

Every well and cistern is contaminated until proven otherwise.

1. **Disinfect a new well, or one after flooding (shock chlorination).** Per the draft's AHS summary: fix the cause first (cap, casing, drainage); store 24 h of water; mix a 50 mg/L solution in a clean tank; introduce it into the well and wash the lining top to bottom; leave 8 h; flush to ground away from vegetation, water bodies and latrines; sample after 7 days. Wear goggles and rubber gloves and ventilate. In a hand-dug well, pour in the dose and wash the lining with a bucket. Shock chlorination treats the well, not the aquifer.
2. **Drinking water** from the well or cistern: boil for 1 minute at sea level, or use household bleach drops (the draft cites B04 citing AHS: 2 or 4 drops per litre of 5.25 %; `[UNVERIFIED]`, the authoritative figures are in A01 ch 3). Filtering through cloth and clean sand removes particles only.
3. Do not draw by a dirty bucket; hang the bucket off the ground. Keep animals away with a fence, and a trough fed by overflow.
4. Test taste and look; test salinity before irrigating (ch 6).

## 13. Inspection and tests

- Monthly: lid, apron cracks, rope, windlass, ponding near the well.
- After every rain: look for contaminated runoff into the well; clear silt pits and screens.
- Quarterly: recovery test (Example C); tank leak test (mark the level, wait 24 h with no draw, compare; a drop beyond evaporation indicates a leak).
- Annually: re-disinfect if tests are positive; inspect the lining for bulging and gaps.
- Measurements to log: depth to water each day at the same hour; level before and after bailing; time to refill; water temperature; chlorine test result; rainfall (a marked straight-sided jar).

## 14. Southern Alberta (Palliser semi-arid belt) note

Same arithmetic, different constraints. Frost: wells and cisterns need cover below frost depth or insulation; a shallow open apron will heave. Shallow aquifers are patchy. The draft's AHS source recommends a licensed well contractor for chlorination unless the person is familiar with the work, and Alberta sampling and licensing rules (permits for digging, drilling and diverting water) apply to anyone operating under normal law; in a collapse scenario those rules may not apply, but the contamination risks do. Prairie sloughs and dugouts are the realistic storage in this belt (B03 and B05 for soil and runoff), but they evaporate and freeze.

## 15. Failure modes and troubleshooting

| Symptom | Probable cause | Action |
|---|---|---|
| Well yields little | Seepage-limited aquifer, or silted floor | Recovery test; deepen only if safe; clean the floor; add a second well 10 m or more away |
| Water salty | Brackish aquifer, evaporation concentration | Do not irrigate until tested; see ch 6 |
| Lining bulges or settles | Undermined or unbonded | Stop; backfill and rebuild; do not enter |
| Cistern leaks | Cracked plaster, joint | Empty, re-plaster, test again |
| Cistern water foul | Roof or rock debris, dead animal, no first flush | Empty, scrub, re-disinfect, fit a screen |
| Digger dizzy, drowsy | Oxygen-poor or CO2-rich air | Haul up at once; ventilate; do not descend after him |
| Tank cracked after rain | Uplift, empty tank | Fill or anchor (Example D) |

## 16. Maintenance

Replace rope each season or when worn; check lid and hatch seal; re-clay the apron; clear screens after each rain; empty the silt pit; clean and disinfect the cistern annually; keep the log (section 13). Overdrawing a shallow well lowers the water table and may dry neighbouring wells, so check recovery before adding users.

## 17. Quick-reference table (printable, one page)

| Item | Rule or value |
|---|---|
| People to dig | At least 3 |
| Work below unlined face | Not deeper than about 1.0 m |
| Gas | Ventilate 10 min before every descent; never send a second person |
| 1 mm rain on 1 m² | 1 L |
| Catchment | Y = A × P × C; C 0.5 to 0.7 rock, 0.5 hardpan, 0.1 to 0.3 sand |
| Cistern | n × q × D / 1000 plus 20 % |
| Well water | π × (d/2)² × h × 1000 L |
| Disinfect | 50 mg/L, 8 h contact, 1.5 to 2 times standing volume |
| Bleach for 3393 L | About 4.8 L of 5.25 % for 1.5 × V |
| Open water loss | About 1.75 m a year `[UNVERIFIED]` |
| Latrine distance | At least 30 m, up-gradient |
| Empty buried tank | Fill, anchor or site high |
| Recovery test | 0.5 m in 40 min in a 1.2 m well = 14.1 L/min |

## 18. Cross-references by volume and chapter

- B08: ch 3, 5, 6, 8, 12.
- A01: ch 3, ch 5. A05: ch 1. A06 library: v06 c4, c2. A07: ch 4, 5, 7. A09: ch 1, 3. A04 library: v04 c1, c3, c5.
- B05 ch 3, B03, B04 and B06 for neighbouring sizing; C08 for longer drought.

## 19. Figure list

- **Figure 4.1 Well section.** A vertical cross-section of a hand-dug well: curb at the base, lined shaft, 0.3 m rim, sloped 1 m apron, lid with hatch, windlass on forked posts, water level with 0.5 to 1 m below it, and 0.2 m gravel bed. Planned figure B08-F02 in the draft; dimensions are planning values, not validated; file existence not checked.
- **Figure 4.2 Rock catchment and cistern.** A plan and section of a rock slab with an upslope lip, guide walls, settling pit, screen, first-flush diverter, tank with sealed lid, overflow above the inlet, and a draw-off 0.2 m above the floor.
- **Figure 4.3 Shaft safety.** The digger on a chest harness with a separate belay line held by a surface person, a lidded bucket and a person standing clear of it, a ventilation cloth hanging in the shaft, and a dotted line for an unlined face limit of about 1 m.
- **Figure 4.4 Where to dig.** A plan of a dry stream with bends, rock narrowing the channel, flood height, and test scoops on the outside of bends and on the bank above flood height.
- **Figure 4.5 Stepped pit.** A section of a wide stepped pit with side slopes about 1 horizontal to 1 vertical.

## 20. Sources

1. Alberta Health Services, "Shock Chlorination Procedure for Contaminated Wells" (albertahealthservices.ca/news/Page4323.aspx), opened 2026-12-03 by the draft's author, page modified 2026-02-18; not re-opened in this run. 50 ppm dose, 5.25 % and 12 % bleach table, 8 h contact, flush, 7-day sample, safety text. Dose arithmetic reproduced by script.
2. OSHA 29 CFR 1915.12: search excerpt only, per the draft's source list, not re-opened; the 19.5 to 22 % oxygen entry limit is used as context.
3. B04 ch 2 and B06 ch 2 (repo): bleach-drop dosing, first flush, roof catchment, second-hand in the draft and not re-read.
4. Calculation script `review/calc/B08_ch2_wells_calc.py`, output `review/calc/B08_ch2_wells_calc.out.txt`; assertions pass.
5. All other numbers are standard engineering knowledge entered from memory and unverified.

No web lookups were made in this run.

## 21. Verification notes (every `[UNVERIFIED]` item, safety-critical first)

Safety-critical:

1. The unlined-face limit of 1.0 m, the three-person rule and the sloped-pit side slope of 1 horizontal to 1 vertical.
2. The lamp or candle air check (it cannot detect carbon monoxide and may ignite gas) and the 10-minute ventilation rule.
3. The 30 m distance from latrines, stables or compost.
4. The 1.5 to 2 times standing-volume dose factor, and the AHS dose and contact figures (from a page not re-opened).
5. The bleach-drop figures for drinking water (2 or 4 drops per litre).
6. The entire digging safety, shoring and rescue content has had no specialist review.
7. The cistern wall design (Table 6 loads, plaster as seal only, walls above 2 m).
8. Uplift of empty buried tanks (Example D) and the windlass 4 times margin and rope strength.

Other:

9. Runoff coefficients (0.5 to 0.7 rock, 0.5 hardpan, 0.1 to 0.3 sand) and rainfall depths of 150 and 250 mm are illustrative.
10. Open-water evaporation of 2.5 m a year and pan factor 0.7.
11. The first-flush rule of about 10 L per 50 m².
12. Plaster curing time and lime burn fuel use.
13. Digging output of 1 to 2 m³ per person-day and the soil volume per metre (corrected in this run to 2.0 m³ for a 1.6 m dug bore).
14. Plant indicators of groundwater (rushes, willow, cottonwood, tamarisk, acacia).
15. The one-third recovery planning cut.
16. Figure B08-F02 existence not checked.

Inconsistency noted in the draft: the soil volume per metre used the inside diameter of the lining, not the dug diameter; section 4.5 corrects it. The draft also refers to a "brackish chapter, not yet written"; this volume has no such chapter, so ch 6 (salt in soil) is cited instead.
