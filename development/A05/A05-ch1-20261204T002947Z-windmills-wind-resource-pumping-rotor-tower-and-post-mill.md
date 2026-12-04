# A05 Chapter 1D — Windmills: reading the wind, sizing a pumping windmill, rotor and pump, tower and footing, the post mill, and winter

Status: DRAFT, calculation-checked by the author only (review/calc/A05_wind_calc.py; output saved in review/calc/A05_wind_calc.out.txt; 19 checks, 0 fail; figures by review/calc/A05_wind_make_figures.py). Develops Vol05 Ch1 Section 9 (Windmills), Section 10.6 (Winter wind) and the windmill line of Section 11.1. The original text is unchanged in the archive. **Not specialist-reviewed. No windmill was built, climbed, loaded or measured. Not structural-engineer or tower-climbing reviewed.** Words such as "assumed" mark planning guesses to be replaced by your own measurement. Two additive correction notes are proposed in Section 18 (C-A05-13, C-A05-14).

## 1. Purpose
The original gives a Beaufort table, a recipe for refurbishing a farm windmill, a short outline for building a small one, a post-mill outline, and one worked pumping estimate. It does not say how to turn a wind log into a power figure, what tower height buys, which pump bore matches which rotor and lift, how big the footing must be, or how much the year's wind will really deliver. This chapter supplies those checks as pencil arithmetic, so that a builder can decide whether wind is worth building at a site, size the pump to the rotor, set a water tank to ride out calms, and see what loads the tower and footing must carry before anyone climbs it.

## 2. Principles
- **Power goes with the cube of speed.** Doubling the wind gives eight times the power in it. The mean speed therefore understates what the wind can do. For a typical (Rayleigh) wind distribution the cube-mean speed is 1.24 times the mean, and the mean of the cubes is 1.91 times the cube of the mean (script section 3). A site with 4.5 m/s mean has the power of a steady 5.6 m/s wind.
- **A rotor catches only part of it.** Power in the wind = ½ ρ A v³. A rotor delivers Cp times that: the original assumes 15–20 % for a farm windmill (Cp 0.15–0.20, assumed here as 0.17), 12–15 % for sails.
- **Air is heavier in the cold.** At 650 m and 93.8 kPa the density is 1.134 kg/m³ at +15 °C, 1.197 at 0 °C and 1.344 at −30 °C (script section 2): 18.5 % more power in the same wind in the Alberta winter than in summer. The original's 0.6 × A × v³ uses the sea-level density 1.2: about 6 % too high for a summer day at this height, about 12 % too low at −30 °C.
- **A pump is a fixed load, wind is not.** A piston pump asks the same force per stroke at any wind speed. The mill starts only when the rotor can lift the water column plus friction. Below that speed it makes nothing.
- **The tower pays for the storm, not for the breeze.** Tower and footing are sized for the worst wind with the rotor not furled (Section 10), because furling fails by rust, ice and a snapped cable.
- **Wind is the second choice.** The original says it and the arithmetic agrees: where flowing water exists, mill with water (A05 Ch1A–1C). Wind pumps water to a tank; it grinds grain only as a last resort (Section 13).

## 3. Prerequisites
A05 Ch1A (power arithmetic, P = ρ g Q H), Ch1B (millstone energy 50–100 Wh/kg, gear ratios). A06 or the original Vol 6 Ch 4 for well yield, pump rods, weep-hole depth and frost depth. A04 for metal (blades, pin, bearings). A07 for rope, levels and layout. The ability to use a plumb line, a level and a long measuring tape, and to work at height with a harness and a partner on the ground. You must be able to do the arithmetic in Sections 6 to 12 with a pencil.

## 4. Materials and conditions of use
| Condition | What it means here | What you use |
|---|---|---|
| **Standard** (supplied) | A sound salvaged farm windmill and lattice tower with a known well | Section 9: inspect, clean, re-oil, new leathers, furling cable, tank |
| **Resource-constrained** | No windmill, but sheet metal, timber, scrap steel, rope | Sections 10–11: a 1.8–3 m homebuilt rotor, wooden or angle-iron tower, buried deadmen |
| **Emergency** | Water needed within days, wind available, no time for a tower | A rotor on a short guyed pole beside a shallow well, or hand pumping (Section 15) |
| **Last-resort** | Nothing built, no pump | Stored water, rain catchment and rope-and-bucket lifting; do not climb a damaged tower |

## 5. Tools and how to make them
- **Wind log sheet** (ruled paper): date, time, Beaufort class, direction, temperature. Morning and evening for a year if possible (Section 6).
- **Hand anemometer substitute:** a light ball (a ping-pong ball on a thread, or a feather) hung from a stick against a quarter-circle protractor board. The angle the thread lifts from the vertical gives a rough speed class (calibrate against the Beaufort table; assumed accurate to about one class).
- **Tall measuring pole and plumb line** for the height of obstacles, which sets the minimum hub height (Section 7).
- **Torque gauge substitute:** a spring balance on a 1 m arm on the stopped rotor shaft, used to see what force it takes to turn the pump (the friction check of Section 8).
- **Climbing kit:** a full-body harness and two lanyards (rope), a helmet, a ground partner with a radio substitute (whistle signals), and a rescue plan (Section 14). If you cannot buy them, make a rope harness only for practice on a low structure; do not rely on it at height.
- **Template** for cutting blades: a good blade traced onto cardboard, then onto plate.

## 6. Reading the wind (without instruments)
**Beaufort check.** The original table agrees with the usual fit v = 0.836 B^1.5 m/s (assumed fit, not source-read) within 0.1 m/s at every class edge (script section 1). Class midpoints: B2 2.4, B3 4.3, B4 6.7, B5 9.3, B6 12.3 m/s.

**Procedure.**
1. At the proposed hub height (or the nearest you can get: a ladder, a barn roof) record the Beaufort class morning and evening, plus any storm days.
2. Convert each reading to a speed (midpoint). Compute the **mean** and the **cube-mean** (average the cubes, then take the cube root).
3. Use the cube-mean for power arithmetic; use the mean for comparing with published means.

**Worked example (script section 11).** A sample of 355 readings: 20 at B1, 70 at B2, 110 at B3, 90 at B4, 45 at B5, 15 at B6, 5 at B7. Mean 5.5 m/s; cube-mean 7.0 m/s; the cube factor 2.06, close to the 1.91 expected for a Rayleigh distribution. (This sample is made up for the example, not measured; your own log replaces it.) A log with a cube factor much above 2.5 means gusty winds with long calms: a pump with a tank copes; a mill does not.

**How often does it blow?** For a mean of 4.5 m/s and a Rayleigh distribution the share of hours at or above 3, 4, 5 and 6 m/s is 71 %, 54 %, 38 % and 25 % (6,179, 4,710, 3,322 and 2,168 h per year; script section 9). The original's "4–8 windy-equivalent hours a day" is consistent with these hours at the 5–6 m/s class.

**Central Alberta.** The original gives 4–5 m/s mean at 10 m [verify locally], stronger on ridges and in the Chinook zone. Two web searches for Edmonton mean wind and the national building-code design wind pressure returned only page titles, not readable figures, so **both stay unverified**: treat 4–5 m/s as the original's figure and use the survival speed of Section 10 as a planning number only.

## 7. Siting and tower height
The original asks for the rotor **at least 10 m above anything within 100 m**. Keep that rule; this section shows what a taller tower buys.

**Formula.** Speed rises with height as v₂/v₁ = (h₂/h₁)^α; power rises as (h₂/h₁)^(3α). α is about 0.14 for open grass, 0.20 for parkland with scattered trees (assumed), 0.30 for trees and buildings (assumed).

| Raise hub from 10 m to | α 0.14 (open) | α 0.20 (parkland) | α 0.30 (trees) |
|---|---|---|---|
| 8 m | power ×0.91 | ×0.87 | ×0.82 |
| 12 m | ×1.08 | ×1.12 | ×1.18 |
| 15 m | ×1.19 | ×1.28 | ×1.44 |

(Script section 7.) Going from 10 to 15 m gains about 28 % in the parkland and 44 % near trees, a good return when the extra legs and rods are cheap, a poor one when every extra metre adds to the fall risk and to the moment on the footing (Section 10). Prefer a clear ridge or a site cleared of upwind trees to a taller tower in the lee of a tree line.

## 8. The pumping windmill: what it delivers and how to match the pump
### 8.1 Output model
**Formula.** Shaft power P_s = Cp × ½ ρ A v³ − P_f (P_f = friction), held at its 8 m/s value above 8 m/s (the rotor furls or the pump is full) and zero above 14 m/s (furled) and below the cut-in speed of 3 m/s (all assumed). Water lifted per day = Σ over the wind distribution of P_s × η_pump × 24 h / (ρ_w g H), η_pump = 0.6.

**Worked check of the original.** At 6 m/s the 2.4 m rotor (A = 4.52 m²) has 586 W in the wind at sea-level density (the original says 580). 100 W at the shaft × 0.6 = 60 W lifts 0.245 L/s from 25 m (the original: 0.25 L/s), 0.88 m³ per hour (the original: 0.9). The original's arithmetic reproduces.

**Daily volume (script section 4), 25 m lift, m³ per day.**
| Rotor | Mean 4.0 m/s | 4.5 | 5.0 |
|---|---|---|---|
| 1.8 m | 3.5 | 5.0 | 6.6 |
| 2.4 m | 7.7 | 10.8 | 13.7 |
| 3.0 m | 13.5 | 18.4 | 23.2 |
| 3.7 m | 21.9 | 29.5 | 36.9 |

For the 2.4 m rotor at 4.5 m/s mean, lift 10 m gives 26.9 m³/day, 25 m gives 10.8, 40 m gives 6.7. **Sensitivity (2.4 m, 25 m, m³/day):** with Cp 0.10 the means 3.0, 3.5, 4.0, 4.5 give 1.1, 2.2, 3.7, 5.4; with Cp 0.17 they give 2.7, 4.9, 7.7, 10.8.

**Reading this honestly.** The original's 2–6 m³/day for a 2.4 m rotor at 25 m lies at the low end of the model at 4.5 m/s mean and Cp 0.17 (10.8) and agrees with the model at Cp 0.10 or a 3.5–4.0 m/s mean. The model is assumed throughout (Cp, friction, cut-in, the shape of the wind) and not checked against any measured pump. **Plan from the lower figure.** If the real mill makes more, you have a margin; if it makes the lower figure you still have water.

**Cold gain.** With air at −30 °C instead of +15 °C the same mill pumps 23 % more water in the model, because density is 18.5 % higher and cut-in is reached more often. The gain is real only while the pump, pipes and tank have not frozen (Section 12).

### 8.2 Starting wind and rotor speed
**Rotor speed.** A multi-blade rotor runs near a tip-speed ratio of 1 (assumed): n = λ v / R × 60/(2π). For R = 1.2 m and v = 6 m/s the rotor turns **47.7 rpm**, below the original's 60 rpm limit for a direct crank. With a 2:1 back-gear the pump makes 24 strokes per minute.

**Starting speed.** The mill starts when Cp(low) × ½ ρ A v³ exceeds the friction in the head, rod, guides and pump. With Cp at start 0.10 (assumed) and ρ 1.2: friction 10 W starts at 3.3 m/s, 20 W at 4.2 m/s, 30 W at 4.8 m/s (script section 5). **A mill that does not start below 5 m/s has too much friction**: check for a dry bearing, a tight leather cup, a bent rod or a rod rubbing in its guides before suspecting the wind.

### 8.3 Choosing the pump bore
**Formula.** The rotor delivers about 60 W of hydraulic power at 6 m/s (100 W × 0.6). Flow Q = P_h / (ρ_w g H). Bore d from Q = (π/4) d² × stroke × strokes per minute/60 × 0.85 volumetric efficiency (assumed). Load on the rod = ρ_w g H × (π/4) d².

| Lift | Stroke 0.15 m bore | Rod water load | Stroke 0.20 m bore | Rod water load |
|---|---|---|---|---|
| 10 m | 124 mm | 1,183 N | 107 mm | 887 N |
| 25 m | 78 mm | 1,183 N | 68 mm | 887 N |
| 40 m | 62 mm | 1,183 N | 54 mm | 887 N |

(24 strokes per minute; script section 5.) The rod load is the same at every lift because a bore chosen for a fixed hydraulic power always gives the same force at the stroke rate. That load, about 0.9–1.2 kN (90–120 kgf) plus the weight of the rod string, is what a farm windmill's rod, crank and head must carry at 6 m/s. **A larger bore than the table is a stall:** the rotor cannot turn the pump below 6 m/s. A smaller bore wastes wind above it. For a well that is hard to start, pick the bore one size smaller and accept less water.

### 8.4 Storage
**Worked example (script section 12).** A household of 5 people at 50 L, 10 head of livestock at 60 L and 20 poultry at 3 L uses 910 L per day. A 6- to 7-day tank holds **5.5–6.4 m³**. A 2.4 m mill at 4.5 m/s mean supplies 10.8 m³ per day in the model, 12 times the demand, so the tank, not the mill, sets the calm-spell reserve. Note also the well: before anything is pumped, check the well's sustainable yield (original Vol 6 Ch 4 §6), because the mill can pump a small well dry in a windy week.

## 9. Standard condition: restoring a salvaged farm windmill
Follow the original steps 1–7 of Section 9.2. The additions below are checks.
1. **Tower:** reject any leg with section loss, cracked welds, or footing with heave or cracks. Measure the leg spread at the base; you need it in Section 10.
2. **Climb only with the ground partner, in calm, dry, above-freezing weather,** harness tied off at every move. Never climb in wind above about 5 m/s (B3), in frost, ice or rain.
3. **Before climbing, furl the rotor and tie the furling cable** so the head cannot swing. A tail that unfurls while you work on the rotor can hit you.
4. **Head and gearbox:** drain and clean, check the main bearing for play (more than about 1 mm at the blade tip is too much), refill with the light oil of the original. In winter use thin oil [verify].
5. **Blades:** straighten; make replacements to a template. Bend a replacement to the same pitch and twist as its neighbours; a single wrong blade unbalances the rotor. Check the balance by hanging the rotor on its shaft in a still barn: it should stop at a different angle each time.
6. **Pump and rod:** new oiled leather cups; test the pump by hand before connecting the rod.
7. **Furling cable or lever** reachable from the ground, tested with the rotor turning in a light wind first.
8. **Tank** sized by Section 8.4, frost-proof by Section 12.

**Inspection and tests (before regular use).** Rotor spins freely by hand with the rod off. With the rod on, it starts in a 4–5 m/s wind. The furl works at 8 m/s, and the rotor stops turning when furled. The delivery pipe slopes back toward the well; the weep hole is open (original Vol 6 Ch 4 §5.3).

## 10. Resource-constrained condition: building a small rotor, tower and footing
### 10.1 Rotor and vane
Follow the original Section 9.3 for a 2–3 m rotor with 8–12 blades set 15–25° pitch. Check the **solidity** (blade area over swept area): 8 blades 0.2 × 0.8 m on a 2.4 m rotor give 0.28; 10 blades 0.2 × 0.9 m give 0.40; 12 blades 0.25 × 1.0 m give 0.66 (script section 6). A farm windmill is near 0.4–0.7 (assumed); below 0.3 it starts poorly and above 0.7 it stalls. Start with 10 blades. **Vane:** area at least 1/6 of the swept area = 0.75 m² for a 2.4 m rotor, on an arm 1.8 m (1.5 radii) behind the rotor.

### 10.2 Loads on the rotor and the tower
**Formula.** Thrust on a rotor facing the wind T = ½ ρ A v² C_t, with C_t 0.9 (assumed); moment at the base = T × hub height + drag on the tower × its mean arm.

**Worked example (2.4 m rotor, −30 °C air, hub 10 m; script section 8).**
| Wind | Thrust, rotor facing wind | Moment at 10 m |
|---|---|---|
| 6 m/s | 99 N | 985 N·m |
| 12 m/s | 394 N | 3.9 kN·m |
| 25 m/s | 1.7 kN | 17.1 kN·m |
| 30 m/s | 2.5 kN | 24.6 kN·m |
| 40 m/s | 4.4 kN | 43.8 kN·m |

A **properly furled** rotor (assumed projected area 10 % of the swept area) plus its vane carries about 285 N at 25 m/s and 730 N at 40 m/s: 6 times less than the unfurled load at 25 m/s (figure A05-F12). **The tower and footing are sized for the unfurled case.** A furling cable can rust through, ice can lock a hinge, and the person who was to furl may be absent.

A lattice tower of 10 m, 1.2 m wide, with 20 % solidity (assumed) and drag coefficient 2 (assumed) takes about 2.9 kN at 30 m/s, with a mean arm of 5 m, adding 14.5 kN·m. **Total worst case (rotor unfurled at 30 m/s): 39 kN·m.**

**Survival speed.** The 30 m/s used here is a planning guess (about 108 km/h): it was not read from the building code (the two searches above returned no figures). Replace it with a recorded design wind for your site.

### 10.3 Footing and deadman
**Formula.** With four legs 1.8 m apart and a tower and head of 600 kg (assumed), the two windward legs share the overturning couple: uplift per leg = M / (2 × base) − W/4.

**Worked example.** M = 39.1 kN·m: uplift = 39,146 / (2 × 1.8) − 600 × 9.81 / 4 = **9.4 kN**, equal to the weight of 958 kg. Buried rock-filled pit (2,000 kg/m³ assumed, which counts only the soil cone over the anchor and not friction): safety factor 1.5 needs **0.72 m³** (a pit about 0.9 m on a side), factor 2.0 needs **0.96 m³** (about 1.0 m on a side) per windward leg. All four legs get the same pit, since the wind may come from any direction.

**Rules.** (a) Bury the anchor **below frost depth** (original: crushed rock beneath; wet clay heaves). (b) Tie the leg to the anchor with a steel strap or rod that goes through the leg, never a nail or a bolt in wood. (c) Tamp the backfill in layers. (d) A taller tower raises the moment in proportion, and a wider base reduces the uplift in inverse proportion: widening from 1.8 to 2.4 m cuts the leg uplift by a quarter. (e) **Guyed towers** need three or four anchors set 0.8 × the tower height out from its base (a figure used in common practice and not source-read here), all of them buried below frost.

## 11. Emergency and last-resort conditions
**Emergency.** If you must have water this week: a hand pump or rope pump (original Vol 6 Ch 4 §5.4) is faster than any mill; a 1.8 m rotor on a 6 m guyed pole directly above a shallow well (under about 10 m) makes 3.5–5 m³ per day at 4–4.5 m/s mean at 25 m lift and about 2.5–3 times that at 10 m lift by the table of Section 8.1 scaled by lift. Use a small pole, with a guy line in four directions and the rotor on a swivel head you can swing out of the wind from the ground with a rope. Never put the rotor where a falling mast could hit a person or a building.
**Last resort.** Do not climb a damaged tower. Use rope-and-bucket lifting, rain catchment, or move to water. A mill that cannot be furled from the ground is a hazard, not a supply: take it down in calm weather with a rope, or leave it fixed in the furled position.

## 12. Winter and ice (original Section 10.6, quantified)
- **Cold air gives more power** (Section 2). **Oil stiffens:** thin the head oil, expect a higher starting speed (a few tenths of a metre per second per 10 W of added friction, Section 8.2).
- **Rime ice and glaze.** A 5 mm glaze on 10 blades of 0.9 × 0.2 m, both faces, weighs about 1.65 kg per blade and 16.5 kg on the rotor (script section 10). If one blade sheds and the others hold, the imbalance of 5 kg at 0.7 m gives about 87 N of centrifugal force at 48 rpm (against 49 N of weight): enough to shake a poorly guyed head and to strain the bearing. **Stop and furl on ice; never climb an iced tower;** wait for a thaw or for the ice to drop.
- **Pump and pipe freezing.** The weep hole depth and frost depth are from the original: weep hole about 2.7 m, 0.3 m below frost depth (Vol 6 Ch 4 §5.3 and §11); Vol 1 Ch 1's 2.5 m is the shallower figure, and the original says use the deeper. A tank above ground freezes: bury it below frost or keep it in a heated barn, and slope the delivery pipe back to the well so it drains.
- **Brittle steel:** avoid shock; do not strike cold cast parts with a hammer to free them.

## 13. Milling windmills and the post mill (original Section 9.4)
**The original's arithmetic reproduces** (script section 9): swept area of a 6 m radius is 113 m²; wind power at 6 m/s is 14.7 kW at sea-level density (14.6 original); 12–15 % gives 1.76–2.2 kW; at 3 m/s the wind power is 1.83 kW and 12–15 % gives 0.22–0.27 kW (original 0.25 kW); tip speed ratio 2–2.5 gives sail rpm of 19.1–23.9; gear 64/10 = 6.4:1 gives stone speed of 122–153 rpm at 6 m/s.

**Output.** The original says 18–40 kg/h of flour. With stone energy of 50–100 Wh/kg (the figure used in Ch1B, not source-confirmed) and sail power 1.75–2.2 kW, the model gives 18–44 kg/h if the drive were lossless, and **14–35 kg/h with an 0.8 drive efficiency** (assumed). The original's range holds; plan on the lower end.

**Hours and tonnes.** At a mean of 4.5 m/s, with sails working only between 4 and 14 m/s and 12 % capture, the annual shaft energy is about 11.5 MWh, or at most **120 t of flour a year** at 75 Wh/kg and 0.8 drive efficiency. That is an upper bound with no repair downtime, no night-time shutdown, and a miller who is present at every gust. Count on a third to a half of it. A village mill wants that scale and a miller; a household does not.

**Shaft loads.** At 1.75 kW and 19.1 rpm the windshaft torque is about **875 N·m**; the torsional shear in a 0.35–0.40 m timber shaft is only 0.07–0.10 MPa (script section 9). The shaft is not limited by torque. It is limited by the bending of its weight and the sail thrust, by its bearings, and by cracks (checks) across the mortises: inspect these and keep the **brake** operational.

**Gale rule.** Sail thrust varies as the square of the wind and a solid sail at 20 m/s carries 16 times the load it does at 5 m/s. Reef or turn the buck out of the wind **before** the wind reaches B6 (11–14 m/s), not at B8.

**Savonius rotor.** The original gives a Savonius rotor at 15–20 % efficiency. Published Savonius coefficients are often lower than that (about 0.1–0.2 at best, not source-confirmed here); treat the original's figure as optimistic and use the 0.10 column of the sensitivity table.

## 14. Steps (summary of the procedure)
1. Log the wind for at least a month; compute the cube-mean (Section 6).
2. Decide the demand and the tank (Section 8.4); check the well's yield.
3. Choose a rotor and bore from Sections 8.1 and 8.3. Plan from the lower of the model and the original.
4. Choose the site and the tower height (Section 7).
5. Compute the footing (Section 10.3) and bury below frost depth.
6. Assemble on the ground. Test by hand, then in a light wind with the furling cable in hand.
7. Raise in calm weather with at least four people and ropes; never raise a tower under a power line.
8. Record the water pumped per day against the wind class in a log (Section 16). After a month compare it with the model, and **replace every assumed figure in this chapter by your own**.

## 15. Failure modes and troubleshooting
| Symptom | Likely cause | Check or remedy |
|---|---|---|
| Does not start below 5 m/s | Friction (Section 8.2): dry bearing, tight leather, rod rubbing | Spin the rotor by hand with the rod off, then with it on; oil; replace leather |
| Starts, then stalls | Pump bore too large for the rotor (Section 8.3) | Use a smaller bore or a shorter stroke |
| Runs fast, no water | Pump valve stuck or leather worn, or the water level fell | Pull the cylinder and test it by hand |
| Rotor shakes | Blade pitch differs, bent blade, ice, loose blade bolt | Stop, furl, inspect from the ground with binoculars or from a pole mirror; climb only in calm |
| Head will not turn into the wind | Dry yaw pin or sleeve; ice | Grease; thaw |
| Tower sways, footing moves | Loose anchor strap, heave, soft soil | Redo the anchor below frost; add guys; stop using the mill until fixed |
| Mill unfurled in a gale | Cable rusted or snapped, hinge iced | Stay clear of the fall zone (at least 1.5 × tower height); do not climb |
| No water in a long calm | Tank too small or demand too high | Section 8.4; ration; hand-pump a fixed amount |
| Tank frozen | Above ground, not drained | Bury it, or drain the pipe back |

## 16. Maintenance, resource use and logs
- **Weekly:** look for loose or missing bolts from the ground. **Monthly:** oil the head (Section 9), grease the yaw pin. **Yearly in calm, dry, warm weather:** climb with a partner, replace the leathers, check each leg and the anchor strap, note any rust.
- **Log:** date, wind class, volume pumped (tank gauge), start speed class, any noise. After a year you have your own Cp, your own cut-in and your own output: write them over the assumed ones here.
- **Resource use:** steel for blades and tower, timber for a homebuilt rotor, a pit of rock. A salvaged farm windmill needs only the oil, leather and the cable.

## 17. Environmental limits and risks
- **Falls kill.** Falling from a tower is the main hazard of this chapter. Work only in calm, dry, above-freezing weather with a harness tied off at every move and a ground partner who knows the rescue (lower the person with a rope on a pulley). A person hanging in a harness can lose consciousness within minutes, so rescue must be planned before the climb.
- **A falling tower or rotor** can reach about the tower height and a thrown blade much farther: keep people and animals out of the area when the wind is above B5 and during raising.
- **Never stand in the plane of the sails** of a post mill or in the line of a rotating farm rotor. Lock the rotor before work.
- **Power lines:** never raise a mast within the mast height plus 3 m of a line.
- **Wind in the Chinook zone** gusts well above the means used here; the tower and furling must be designed for the gusts, not the mean.
- **No structural engineer, climbing instructor, tower-load code or building-code check** was involved. The footing arithmetic is a planning aid: **before anyone relies on a tower for safety, have a structural engineer or experienced rigger review it.**

## 18. Cross-references, corrections and verification
**Cross-references.** A05 Ch1A (power arithmetic), Ch1B (gear train, millstone energy), Ch1C where written (wheels and shafts), Ch3A (a small generator on a windmill: dump load, wiring), A04 (metals, bearings), A06 (frost depth, footings, original Vol 6 Ch 4 pumps and wells), A01 (cold and falls first aid), A07 (rope, levels, layout).

**Proposed additive corrections (not applied to the original).**
- **C-A05-13** (original Vol05 Ch1 §9.2 and §9.4, power in the wind written as 0.6 × A × v³): this is a sea-level density (1.2 kg/m³). At about 650 m (assumed site) the density is 1.134 at +15 °C and 1.344 at −30 °C, so the constant is 0.567 in summer and 0.672 in the winter cold (script section 2). Label: Calculation-checked; the site height is assumed.
- **C-A05-14** (original §9.2 "about 2–6 m³/day" for a 2.4 m rotor at 25 m lift): in the model the figure is 5.4 m³/day (Cp 0.10) to 10.8 m³/day (Cp 0.17) at a 4.5 m/s mean and 2.7–4.9 at 3.0–3.5 m/s. The original is a safe planning range at the low end. Label: Draft; model assumptions (Cp, friction, cut-in, Rayleigh winds) are unverified.

**Verification status.**
- Draft, Calculation-checked by the author only (19 script checks passed; no independent re-run).
- Checked by arithmetic: the original's Beaufort bounds (within 0.1 m/s), wind power examples, pumping estimate, post-mill numbers and gearing.
- Assumed and unverified: Beaufort fit, Cp (0.10–0.17, sails 0.12), cut-in 3 m/s, friction 20 W, pump 60 %, tip speed ratio 1 (rotor) and 2–2.5 (sails), solidity band, Rayleigh wind shape, shear exponents, thrust coefficient 0.9, furled area 10 %, tower solidity and drag, tower mass 600 kg, soil 2,000 kg/m³, survival speed 30 m/s, 5 mm ice, stone energy 50–100 Wh/kg, drive 0.8, post-mill capture 12–15 %.
- Sources: two web searches (2026-12-04) returned titles only; **no published wind, building-code or windpump figure was read**, so none is cited as support. The cited lists of results are not evidence.
- **Not done:** no windmill built, loaded, climbed or measured; no tower or footing engineering review; no tower-climbing or rescue review; no print proof of the figures.
- Figures: A05-F11 (water pumped per day vs mean wind, three rotor sizes), A05-F12 (tower overturning moment, furled vs facing wind); both XML-valid and viewed after rendering.
