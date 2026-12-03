# C05 Ch1 — Ashfall: what it weighs, when a roof is in danger, how to stay indoors, keep the air and water usable, and clear it safely

Additive draft, UTC 2026-12-04. Volume C05 (Major volcanic eruptions). Status: DRAFT. Arithmetic checked by script (review/calc/C05_ashfall_calc.py, output in C05_ashfall_calc.out.txt). Sources were read as web pages on 2026-12-04 (section 20); none is a primary engineering code. No field test, no structural review, no health review. Do not treat any threshold here as a guarantee.
Cross-references: A01 shelter, water, sanitation and cold-refuge chapters (development/core/A01-*, development/A01/); A06 Ch1 beam sizing (development/A06/) for roof capacity; A07 Ch1A for mass and time keeping; B05 Ch1 and B11 Ch1 for tanks, roof catchment and bleach dosing; C01 Ch1 (a different hazard, but the same "shelter in place, then plan the exit" logic); C07 (prolonged cooling, not yet developed) for the climate effect of very large eruptions, which this chapter does not cover.
Scope of this chapter: ASHFALL ONLY (tephra settling from the air at distances where you can survive and shelter). It does not cover pyroclastic flows, lava, lahars, ballistic rocks, volcanic gas, tsunamis or eruption forecasting. Those hazards can kill far faster than ash; if you are within reach of them, leaving the area comes before anything here (section 19 lists the planned chapters).

## 1. Purpose
Ash is the most widespread product of an eruption and, for most people who survive the first hours, it is a weight, a dust and a water problem rather than a fire problem. This chapter lets a reader with a ruler, a scale or a bucket and the A06 beam method (a) convert an ash depth to a load on a roof, (b) decide when a roof must be cleared or the household must move to a stronger room, (c) keep ash out of the living space and out of the lungs, (d) keep drinking water usable, and (e) clear and dispose of ash without injuring themselves or the roof.

## 2. Principles
1. **Load = density × depth × gravity.** Tephra load P (pascal) = ρ g h, with ρ in kg/m³, h in metres, g = 9.80665 m/s². In kg per square metre: ρ h. Load is counted on the horizontal (plan) area under the roof, not the sloped area, because depth is measured vertically over a flat surface [S2].
2. **Wet ash is much heavier than dry ash.** USGS says wetted ash is up to twice as dense as dry [S1b]. Spence reports 1200–1600 kg/m³ dry and 1500–2000 kg/m³ wet at Clark Air Base after Pinatubo, and a typhoon's rain forming mud of double the dry density [S2]. Dry values reported range from about 400 to over 1600 kg/m³ [S2]. Density depends on the eruption, grain size and distance, so measure it (section 8).
3. **Rain can double the load in an hour.** The depth does not change when ash is wetted; the weight does.
4. **Roofs fail by span, slope, overhang and material, not only by depth.** Spence reports worse damage for long spans (> 5 m), timber frames, wide overhangs and non-residential buildings, and an ambiguous effect of pitch [S2]. USGS says non-engineered, long-span, low-pitched roofs can fail at around 100 mm or less, while engineered short-span roofs are unlikely to be structurally damaged below 300 mm [S1b]. Gutters and overhangs fail first.
5. **Rare is not never.** USGS calls roof collapse "very rare" and typically needing > 100 mm, yet roof collapse under wet ash after Pinatubo (15 June 1991, with typhoon rain) killed hundreds (USGS: nearly 300; Spence: more than 300, estimates vary widely) [S1b, S2].
6. **Going on the roof is itself dangerous.** Spence notes advice to sweep roofs during the 1973 Heimaey fall "may be difficult or dangerous", leading to extra casualties [S2]; USGS warns roofs may be slippery and at the limit of their capacity [S1c].
7. **Ash is sharp, fine glass and rock.** It scratches, clogs and abrades, and fine fractions are the harmful ones to breathe [S1a]. Wearing a fitted mask matters more than which cloth you choose.
8. **Fine particles settle slowly in water.** Section 11 gives the physics so a reader can plan settling time instead of guessing.

## 3. Prerequisites
A01 shelter and water chapters; arithmetic including multiplication and a table lookup (no calculator is required for Tables 1 and 2); A06 Ch1 for the beam capacity method if the roof is to be checked from first principles; a scale or balance (A07 Ch1A shows a balance by double weighing) for section 8.

## 4. Materials and inputs
| Item | Value or use | Basis |
|---|---|---|
| g | 9.80665 m/s² | standard value |
| Dry ash density | 400–1600 kg/m³, planning default 1000 | range from Spence [S2]; default ASSUMED mid-range |
| Wet ash density | 800–2000 kg/m³, planning default 1500–1800 | range from Spence [S2]; default ASSUMED |
| Roof capacity, thin sheet or light timber roof | design loads of about 1–2 kPa typical for sheet roofs; some survived 7 kPa | Spence [S2] |
| Observed damage onset / collapse (surveys) | > 2 kPa damage; > 7.5 kPa likely collapse | Spence, from Pinatubo and Rabaul data [S2] |
| Snow-design roofs | northern Europe design snow load 0.5–1.0 kPa (a comparison only) | Spence [S2]; Canadian codes differ, not checked |
| Mask | well-fitting N95 (also called P2, FFP2, DS2) | USGS/IVHHN [S1a] |
Physical materials: a ruler or rod with mm marks, a flat catch tray or box of known area (a shallow tray 0.5 m × 0.5 m = 0.25 m² works), a balance or spring scale, plastic sheet, tape, towels, rope, a ladder, planks, shovel, buckets, goggles, long clothing, gloves.

## 5. Condition tiers
- **Standard**: warning of hours to days. Seal one inner room, store water and food for two weeks (A01), fit a catch tray and depth rule, pre-check the roof, clear gutters and move vehicles under cover.
- **Resource-constrained**: no scale. Use the depth rule and Tables 1–2 with the wet-ash column whenever rain is possible; choose the room under the shortest span.
- **Emergency**: ash is falling now. Go indoors, close openings, wet towels at doors, no outdoor work unless the roof is at its limit (section 9). Stay out of the open; avoid exertion.
- **Last resort**: roof failing or weak and no stronger building. Move to a room with the shortest roof span or a masonry/vaulted ceiling or the lee side under a strong wall; or leave during a lull when the ash is not too deep to walk, wearing eye protection and a fitted mask. Do not shelter under a ridge beam or long ceiling joist that is bowing or cracking.
Residual risks in every tier: respiratory irritation, eye injury, falls from roofs, collapse, heat in a sealed room, carbon monoxide from fuel burning indoors, blocked water, loss of power and engines.

## 6. Tools and how to make them
- **Depth stick**: a straight wooden rod, mm marks from a ruler, a flat plate nailed to the base so it does not sink into ash. Stand it on a flat surface that is not a roof edge. Mark every 10 mm with a file notch. Substitution: a ruler pushed down to a hard flat surface in several places and averaged.
- **Catch tray**: a flat-bottomed tray or box with straight sides of area A. Put it on a flat sheltered-from-wind surface (for example a flat part of the roof reached from a ladder, or the ground). Load in kg/m² is mass of ash ÷ A (method in section 8). Never put the tray on a roof you cannot safely reach.
- **Balance**: A07 Ch1A double-weighing balance, or a kitchen scale.
- **Roof access**: a ladder tied at the top, planks to spread your weight over rafters, a rope tied to a strong anchor on the far side of the building.
- **Water settling tank**: any clean drum (B05, B11).

## 7. Substitutions
Plastic sheet may be tarpaulin or a bag; tape may be strips of cloth with flour paste (weak when wet); towels may be any cloth; a mask may be a pleated surgical mask or a folded cloth over a better mask if no N95 exists, accepting less protection (section 11.2). A barbecue grill, stove, brazier or open fire indoors is NOT a substitute for heat in a sealed room (CO risk; USGS says do not use unflued gas heaters or barbecues indoors [S1a]).

## 8. Measuring: how much ash is on the roof
### 8.1 By depth
Measure depth h in several places (at least five spread over the area), average, convert mm to m, and read Table 1 or 2 or compute P = ρ g h.

### 8.2 By weighing (preferred; no density needed)
Place a tray of area A (m²). When ash has fallen, scrape all the ash from the tray into a bucket, weigh it (mass m, kg), and compute **load = m ÷ A kg/m²**, **P = (m/A) g/1000 kPa**. Worked example: 0.80 kg on 0.25 m² gives 3.2 kg/m², or 0.0314 kPa (script W2). Repeat after rain, because the tray's mass rises as ash takes up water; this directly captures the wet-ash effect. Remember that a tray that is sheltered by a wall or by roof geometry may under-sample drifts and valleys; check the deepest accumulation against the average.

### 8.3 By density sample
Press a straight-sided container of volume V into the ash, scrape it level, weigh, and ρ = m/V. Use this density with measured depth for the whole roof. Sample both the surface and the deeper ash; the lower layer may be coarser.

## 9. Method: is the roof safe, and when to clear it
### 9.1 Formulas
P = ρ g h (Pa); h_limit = P_limit ÷ (ρ g); time to the limit t = h_limit ÷ rate of fall (mm/h).
### 9.2 Tables (script T1, T2, T3)
Table 1. Dry ash load, kPa, by thickness and density (ρ in kg/m³):
| h (mm) | 400 | 700 | 1000 | 1300 | 1600 |
|---|---|---|---|---|---|
| 10 | 0.04 | 0.07 | 0.10 | 0.13 | 0.16 |
| 25 | 0.10 | 0.17 | 0.25 | 0.32 | 0.39 |
| 50 | 0.20 | 0.34 | 0.49 | 0.64 | 0.78 |
| 100 | 0.39 | 0.69 | 0.98 | 1.27 | 1.57 |
| 150 | 0.59 | 1.03 | 1.47 | 1.91 | 2.35 |
| 200 | 0.78 | 1.37 | 1.96 | 2.55 | 3.14 |
| 300 | 1.18 | 2.06 | 2.94 | 3.82 | 4.71 |
Table 2. Wet ash load, kPa:
| h (mm) | 800 | 1200 | 1500 | 1800 | 2000 |
|---|---|---|---|---|---|
| 10 | 0.08 | 0.12 | 0.15 | 0.18 | 0.20 |
| 25 | 0.20 | 0.29 | 0.37 | 0.44 | 0.49 |
| 50 | 0.39 | 0.59 | 0.74 | 0.88 | 0.98 |
| 100 | 0.78 | 1.18 | 1.47 | 1.77 | 1.96 |
| 150 | 1.18 | 1.77 | 2.21 | 2.65 | 2.94 |
| 200 | 1.57 | 2.35 | 2.94 | 3.53 | 3.92 |
| 300 | 2.35 | 3.53 | 4.41 | 5.30 | 5.88 |
Table 3. Thickness (mm) at which the load reaches a target P:
| P | ρ 400 | 700 | 1000 | 1300 | 1600 | wet 1500 | wet 1800 | wet 2000 |
|---|---|---|---|---|---|---|---|---|
| 1 kPa | 255 | 146 | 102 | 78 | 64 | 68 | 57 | 51 |
| 2 kPa | 510 | 291 | 204 | 157 | 127 | 136 | 113 | 102 |
| 3 kPa | 765 | 437 | 306 | 235 | 191 | 204 | 170 | 153 |
| 7.5 kPa | 1912 | 1093 | 765 | 588 | 478 | 510 | 425 | 382 |

### 9.3 Worked examples
1. Dry ash 1000 kg/m³, 100 mm: P = 1000 × 9.80665 × 0.1 = 981 Pa = 0.98 kPa. Rain turns it to 1800 kg/m³ at the same depth: 1.77 kPa, a factor 1.8 (script W1).
2. Falling at 20 mm/h at 1000 kg/m³: time to 2 kPa = 204 mm ÷ 20 = 10.2 h; at wet 1500 it is 136 ÷ 20 = 6.8 h (W3). So a long ashfall with rain can reach the survey damage level within a night.
3. Check against the literature: Spence says Castellejos had about 200 mm of tephra and about 3 kPa; 200 mm × 1500 kg/m³ × g = 2.94 kPa, consistent [S2] (W4).

### 9.4 Action levels (ASSUMED; NOT from a code)
The sources give damage onset > 2 kPa and likely collapse > 7.5 kPa for surveyed buildings, and sheet roofs designed for only 1–2 kPa [S2]. This book proposes:
| Condition | Action |
|---|---|
| Computed or measured P < 0.5 kPa, wet-ash column | Monitor; clear gutters and valleys when safe |
| 0.5–1.0 kPa on a light, long-span or low-pitch roof (or any roof of unknown strength) | Prepare to clear; limit people to the room under the shortest span; check ceiling sag with a string line |
| 1.0–2.0 kPa | Clear in dry conditions if it can be done safely (section 10); otherwise move to the strongest room |
| > 2.0 kPa | Treat roof as in danger; clear from the safest position or leave the building |
The 0.5 and 1.0 kPa levels are the author's conservative planning lines to leave margin below the 2 kPa survey onset. They are unverified assumptions. A building built for snow or inspected by a competent engineer may justify higher levels.
Capacity check (optional): use A06 Ch1 to compute the allowable uniform load on a rafter or joist, convert to kPa by dividing by the tributary width; compare with Table 1 and 2. Do not use dead-load-only capacity; see A06 caution on grading and moisture.

## 10. Clearing the roof safely
1. Clear before rain, and clear when load approaches the action level; do not wait until the building is cracking.
2. Wear goggles, a fitted mask, gloves and long clothes. Wet the ash lightly with water before moving it where water is available and the roof can bear it (USGS: dampen ash before cleanup [S1a]); avoid fire-hose force on roofing [S1c].
3. Use a ladder tied at the top, roof ladders/planks to spread weight over supports, and a rope to an anchor; work with another person at the base. Shovel evenly rather than leaving one side heavily loaded (author's caution, unverified), and do not stand where the roof is sagging.
4. Do not walk on thin sheet, glass, fibre-cement or lightweight panels that may crack; the weight of a person plus wet ash may exceed capacity (Spence's examples show roofs close to the limit [S2]).
5. Never work on a roof during active ashfall in poor visibility, in lightning, or with a person alone.
6. Throw the ash clear of walls and drains, not against walls; piles beside a wall load it sideways. Do not wash ash into drains or storm drains (EPA ash guidance, excerpt [S5]).
7. Do not clear if a collapse seems imminent; evacuate the room first.
8. After clearing, re-measure in the tray and keep checking: ash can be re-mobilised by wind and traffic (USGS) [S1a].

Labour estimate (script L): 80 m² plan roof at 100 mm = 8 m³ (8000 kg at 1000 kg/m³, 14,400 kg if wetted to 1800). At an ASSUMED 0.5 / 1 / 2 m³ per person-hour that is 16 / 8 / 4 person-hours. The real rate depends on pitch, reach and fatigue and is unverified.

## 11. Air, indoor space and water
### 11.1 Staying indoors
USGS/IVHHN: close doors and windows, seal large gaps with tape and plastic sheet or rolled towels, use one entry/exit and leave ashy clothes and shoes outside, do not use appliances that suck air from outside, clean ash with damp cloths and not vacuum cleaners, avoid unnecessary exertion, keep children indoors; if staying a long time, do not let the space become too hot, do not use smoke-producing stoves or heating or unflued gas heaters or barbecues indoors, do not smoke [S1a]. A tight room also raises CO2 and heat; see A01 cold-refuge and ventilation guidance for the carbon monoxide and CO2 limits (A01 values are themselves unverified).

### 11.2 Masks
Best: a well-fitted certified N95 (P2/FFP2/DS2). A pleated surgical mask that fits well is good; rectangular simple healthcare masks, nuisance-dust and fashion masks and cloth are less effective; wetting does not improve a mask; more cloth layers help but not to N95 level; facial hair spoils the seal; a mask worn over spectacle frames may leak [S1a]. Seal check per USGS: cover the mask with both hands, breathe out sharply (or in, with a valve) and feel for edge leaks [S1a]. Disposable masks may be worn until clogged or hard to breathe; store in a clean bag; do not wear while sleeping [S1a]. People with heart or lung disease should seek a clinician's view before using tight masks [S1a]. Eyes: goggles; contact lenses may trap grit (not verified in sources read).

### 11.3 Water
Do not assume the water is chemically poisoned; USGS says physical effects of ash generally outweigh chemical contamination of supplies, and that high demand follows ashfall for cleaning [S1d, S3]. CDC: if drinking water has ash in it, use another source until it can be tested [S4].
Plan:
- Before and during ashfall, disconnect roof downpipes from tanks (B05/B11) or cover tanks with a sheet and weighted lid; discard the first runoff after the ashfall has ended.
- Collect ash-laden water in a settling drum: Stokes' law, v = (ρp − ρw) g d² ÷ (18 μ). With ρp = 2600 kg/m³ (ASSUMED rock density), ρw = 1000, μ = 1.0 × 10⁻³ Pa·s: 50 µm settles at 7.8 m/h, 20 µm at 1.26 m/h, 10 µm at 0.31 m/h, 5 µm at 0.078 m/h, 2 µm at 0.0125 m/h, 1 µm at 0.0031 m/h. Time to fall 0.5 m: 3.8 min (50 µm), 24 min (20 µm), 1.6 h (10 µm), 6.4 h (5 µm), 40 h (2 µm), 159 h (1 µm) (script S). Reynolds number is below 0.11 for all, so Stokes applies. Real ash particles are not spheres and clump, so times are only a guide; very fine ash may stay cloudy for days.
- After settling, siphon or ladle from the top without disturbing the sediment, then disinfect by the A01/B11 methods (boiling, or bleach dosing with the unresolved dose conflict in B11). Cloudiness reduces the effect of chlorine and the UV/sunlight methods; filtering through cloth first helps.
- Boiling does not remove ash or dissolved chemicals. Fluoride and other leachates: not covered here; specialist testing needed, source (USGS water treatment sheet) not read.
- Keep stored water covered; ash in a bucket can make it gritty and damage pumps.

## 12. Failure modes and troubleshooting
| Problem | Cause | Response |
|---|---|---|
| Ceiling bows, cracks, creaks | Roof beam or rafter overloaded | Leave the room now; prop only if trained; clear the roof after people are out |
| Gutter pulled off, leaking | Ash blocks and loads gutters | Clear gutters when safe; remove ash from them by hand |
| Mask clogs, breathing hard | Dust load | Replace; stop heavy work |
| Seal check leaks | Poor fit, beard, glasses | Adjust straps, nose clip, find another model; stay indoors |
| Water gritty or cloudy | Fine ash | Settle 24–48 h, decant, filter, disinfect; use bottled/stored if possible |
| Ash re-blown | Wind and traffic | Damp down before sweeping, slow vehicles, avoid outdoor work on windy days |
| Hot sealed room | Heat and no ventilation | Open and filter air cautiously; leave if it gets too hot (USGS) |

## 13. Maintenance and inspection
Check depth stick and tray after every fall, daily during ongoing ashfall; log date, time, depth, weight, rain (use a log like C01 Table 6 with columns: time, mm, tray kg, kPa, rain Y/N). Inspect ceiling by string line across the span: more than a few millimetres of new sag is a stop sign (ASSUMED, not tested). Keep masks dry and clean.

## 14. Resource use
Water for settling and dampening during cleanup is large; plan, for the 80 m² example, to damp-clear with a few buckets rather than a hose. Labour from section 10. Masks: one per person per day of exposure as a planning figure (ASSUMED; the packaging says up to 8 h).

## 15. Environmental limits
Not tested in freezing conditions, where wet ash can freeze to the roof and snow adds to load (the combined snow and ash load is not computed here; do it as a sum of loads in kPa). Not tested on very high-sulfur, fresh acidic ash, which may corrode metals and irritate eyes more (USGS notes corrosion of metal roofs and fastenings [S1b]; amounts not read).

## 16. Risks and specialist review
Falls from roofs and collapse are the main avoidable killers in this chapter. Respiratory risk (including long-term silica risk with very prolonged exposure) needs clinician and occupational-health review; this chapter does not give exposure limits. A structural engineer should confirm the action levels in section 9.4 for any building that will be relied on for refuge. Treat every number marked ASSUMED as untested.

## 17. Cross-reference notes and conflicts
- USGS: collapse "typically > 100 mm" and rare; the Pinatubo and Rabaul surveys show damage at 2–3 kPa, which at ordinary densities is 150–300 mm dry or 100–200 mm wet (Table 3). The sources do not conflict, but the margin is thin on weak roofs, and wet ash narrows it.
- Fatality figure for Pinatubo roof collapses differs: "nearly 300" (USGS) vs "more than 300, estimates vary widely" (Spence). Logged as C-C05-1.
- A01 CO2 and CO limits remain unverified; use A01's caution.

## 18. Drawings
C05-F01 (development/illustrations/C05/C05-F01-ash-load-vs-thickness.svg): load (kPa) against thickness (mm) for dry 700 and 1300 kg/m³ and wet 1500 and 2000 kg/m³, with horizontal lines at 2 kPa and 7.5 kPa. Planned, not drawn: depth stick and catch tray, sealed-room section, roof-clearing positions, settling drum.

## 19. Plan for the rest of C05 (proposal, not approved)
Proposed chapters: eruption warning signs and evacuation; hazard zones (pyroclastic flows, lahars, ballistic rocks, lava); gas hazards (CO2 in low ground, SO2, H2S) and detection; ash and agriculture (livestock, crops, fluorosis); engines, air filters and machinery; long-term remobilised ash and health; ash in water systems and sewage; large-eruption climate effects with C07; food stocks and caching; community recovery and clean-up logistics; compounds (ash plus rain, ash plus snow, ash plus earthquake).

## 20. Sources and verification status
Pages read 2026-12-04:
- [S1a] USGS Volcano Hazards Program, Protecting Against Ash (IVHHN guidelines), https://volcanoes.usgs.gov/volcanic_ash/protecting_against_ash.html — read in full.
- [S1b] USGS, Buildings, https://volcanoes.usgs.gov/volcanic_ash/buildings.html and Roof Loading, https://volcanoes.usgs.gov/volcanic_ash/roof_loading.html — read in full. The linked Density & Thickness page (density_thickness.html) was not opened.
- [S1c] USGS, Buildings & Households, https://volcanoes.usgs.gov/volcanic_ash/buildings_households.html — read in full.
- [S1d] USGS, Water & Wastewater, https://volcanoes.usgs.gov/volcanic_ash/water_wastewater.html — read in full; the Water-treatment.pdf [S3] was seen as a search excerpt only.
- [S2] Spence, R.J.S. et al. 2005, Residential building and occupant vulnerability to tephra fall, Nat. Hazards Earth Syst. Sci. 5, 477–494, https://nhess.copernicus.org/articles/5/477/2005/ — full text read through a scrape; values quoted from it.
- [S4] CDC, Safety Guidelines: After a Volcanic Eruption — search excerpt only.
- [S5] US EPA, Protect Yourself from Ash (wildfire context) — search excerpt only.
Verification: formulas and tables recomputed by script; hand re-derived 1000 × 9.80665 × 0.1 = 981 Pa, 0.8 ÷ 0.25 = 3.2, 1600 × 9.80665 × 1e-10 ÷ 0.018 = 8.7e-5 m/s. Not verified: dry and wet density default choices; action levels; shedding by pitch; particle density 2600; settling in real ash; labour rate; health thresholds; no test, structural review or print proof.
