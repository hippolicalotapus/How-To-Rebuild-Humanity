# A04 — Glass: salvage, remelting, annealing, batch design and the furnace arithmetic

Additive draft, UTC 2026-12-04. Proposed placement: quantitative companion to original Vol04 Ch3 Section 7 (7.2 the honest state of glass, 7.3 salvaging, 7.4 remelting and slumping, 7.5 making glass from raw materials, 7.6 windows without glass), with the glass items of the Vol04 Ch3 pass 3 addendum. Originals untouched. Verification level: **Draft; source-supported at excerpt level (soda-lime glass properties and viscosity fixed points, annealing definitions, wood-ash potash content, OSHA shade table); calculation-checked arithmetic** (review/calc/a04_glass_checks.py, 63 checks, output in a04_glass_checks.out.txt; figures by review/calc/a04_glass_make_figures.py). **Not specialist-reviewed.** No glass has been melted, slumped, annealed or tested by the author; no furnace has been built; no polariscope or sag-bar reading has been taken. No print proof exists. Scope: salvaging and reusing existing glass first, then making a small amount of new glass from sand, ash and lime with a charcoal pot furnace. Optical glass, lead glass, borosilicate, glass blowing technique and large sheet are outside this increment.

Cross-references: Vol04 Ch3 Section 7 (original glass text), Section 6 (lime, which supplies the lime of the batch), Section 4 and 5 (clay pots, bricks and kilns for the pot and furnace); Vol04 Ch2 Part 0 (safety), Part 1 (charcoal), Part 2.2 (bellows); Vol04 Ch6 (lye and potash, original); development/A04/A04-stage03 (blast and bellows arithmetic: litres per minute and stroke volume), A04-stage04 (charcoal and wood fuel, yield 1:4 to 1:6, heating values), A04-stage05 (clay, fireclay pot, temperature witnesses zinc 419.5 and aluminium 660.3 °C, fired-clay boxes), A04-stage07 (lime from limestone and slaked lime; Section 7.1 gives the CaO per kilogram used below); development/A01 (daylight and window area; stove, chimney and carbon monoxide); development/A03 (burns and eye injury); Vol09 Ch4 (laboratory glass, to be protected); D10 Ch1 (weighing and measuring); Figures A04-F18, A04-F19, A04-F20, A04-F21 (development/illustrations/A04/).

> **Verification label: Draft, calculation-checked. Not specialist-reviewed. Not physically tested.** The glass numbers below come from a viscosity fit through three published points and from textbook elastic constants. They give the scale and the trend. Real glasses differ by tens of degrees, so Section 7.8 shows how to measure your own glass with a bar of the glass itself and a metal witness, and Section 11 shows how to see stress with a polariscope made from salvaged parts. Where a number is assumed it is marked.

## 1. Purpose
The original chapter is honest about glass: salvage first, remelt second, make new glass last. It then gives a recipe and a few rules ("heat about 200 °C per hour", "anneal at 520–550 °C for an hour or more, then cool over 12–24 hours", "hold 1,100–1,200 °C for 12 hours or more"). A crew that follows them blindly will still lose glass, because the rules do not say how far they scale. This chapter adds the numbers that decide whether a window pane, a lamp chimney or a thick lens blank survives:

1. What the recipe really contains, oxide by oxide, and which of its ambiguities (limestone or slaked lime? how pure is the potash?) changes the glass (Sections 7.1 to 7.3).
2. How much wood the potash costs, which turns out to dwarf every other cost of making new glass (Section 7.4).
3. How big the pot must be, and how much charcoal one melt really costs against the glass that comes out (Sections 7.5 and 7.6).
4. How hot slumping and fusing must be, and why 850 °C is too hot for a pane (Sections 7.7 to 7.9).
5. Why the melt needs hours at temperature, in terms of bubble rise (Section 7.10).
6. How slowly a piece must cool, which depends on the square of its thickness and on whether it lies on a shelf (Section 7.11).
7. Why two salvaged glasses cannot always be fused together, how to tell them apart with a scale, and how to look at stress (Sections 7.12, 7.13, 11).
8. How much radiant heat a furnace opening throws at the face (Section 7.14).

## 2. Principles
1. **Glass is a liquid that has become too thick to flow.** Its viscosity climbs smoothly by a factor of ten for every 30 to 35 K of cooling around 600 °C (Section 7.7). Everything that happens to it — slumping, fusing, bubble rise, stress, annealing — is set by viscosity at the temperature it is held.
2. **Salvage beats making.** Remelting cullet needs 700–850 °C or less and a small kiln. Making glass from sand needs about 1,150 °C or more for many hours, a pot that survives that, and a flux (potash or soda) that, from wood ash, costs hundreds of kilograms of wood per kilogram of glass (Section 7.4).
3. **Stress is made by cooling too fast through the strain range and is locked in.** The allowable cooling rate falls as the square of thickness; a piece lying on a shelf cools only from its upper face and needs four times the time of a piece cooling from both faces (Section 7.11).
4. **Two glasses that expand differently cannot be joined.** A difference of 0.1 ppm/K in expansion already leaves several megapascals of stress across a seam (Section 7.12). Mixed salvage must be tested or avoided.
5. **Heat is the largest cost, and most of it goes into the furnace, not the glass.** For one 10 kg pot in a heavy clay furnace, the glass takes about 2 % of the heat. Insulation, small thermal mass and running the furnace for days on end are the levers (Section 7.6).
6. **The hazards are heat, radiation to the eyes, caustic ash and dust, and glass itself.** Section 16 and the safety lines in each method apply before any step is taken.

## 3. Prerequisites
Read Vol04 Ch2 Part 0 and Section 16 here first. Be able to weigh to about 1 g at 100 g and 0.1 kg at 10 kg (D10 Ch1 steelyard or a kitchen scale), to build a small clay kiln or furnace (A04 stage05, stage07), to blow air steadily (A04 stage03 bellows arithmetic: 30 L per stroke for a 40 × 60 cm board, 25 cm gap), and to read temperature by glow colour and metal witnesses (A04 stage05 Section 9 and 7.10). Know how to make charcoal (A04 stage04) and lime (A04 stage07).

## 4. Materials (standard condition)
**Cullet (the first source).** Window panes and bottles of soda-lime glass. Soda-lime density is about 2.52 g/cm³ (Wikipedia soda-lime page, 2026-12-04); borosilicate is a little over 2.2 and lead glass near 3 (recalled; see Section 7.13 for the weighing test that tells them apart).
**Sand.** Clean, pale, washed quartz sand, sieved to grains below about 0.3 mm so that they dissolve in the melt (grains do not move in a melt this stiff, Section 7.10). The iron in the sand sets the colour: expect green.
**Alkali (new glass only).** Soda ash if any survives; otherwise potash from leached wood ash (Vol04 Ch6). The wood cost is in Section 7.4.
**Lime.** Quicklime, limestone or whiting, or slaked lime, from A04 stage07. The form matters (Section 7.2).
**Pot.** Fireclay crucible or thick pot of refractory clay with grog (A04 stage05 Section 7.4 gives clay mass for a pot; the heat-resistance test for firebrick candidates is in the original Vol04 Ch3 Section 5).
**Furnace and kiln.** Clay-lined charcoal furnace with forced air (A04-F20); separately, a small slumping and annealing kiln that can hold 520–650 °C for hours and cool slowly (Section 8).
**Mould and release.** Fired clay tray or iron plate dusted with whiting, chalk or fine clay (original 7.4).
**Eye and body protection.** Dark filter glass (Section 7.14 and 16), leather gloves, long sleeves, boots, a damp cloth over the nose and mouth when handling dry batch.

## 5. Tools and how to make them (no purchase, no "obtain a part")
| Tool | Made from | Notes |
|---|---|---|
| Steelyard or balance | D10 Ch1; salvaged scale | Needed for batch weights and the density test. |
| Water-weighing rig | A bucket of water, a thread loop, the steelyard hung above it (A04 stage07 uses the same trick for stone density) | Weigh the piece in air, then hanging fully submerged and not touching the sides. |
| Glass-cutting scorer | A hard stone point, a nail ground to a point and hardened (A04 stage09), or a salvaged cutter wheel | Score once, bend over a wire to snap; wear eye protection. |
| Mould, tray and shelf | Fired clay slab (A04 stage05), or scrap iron plate | Whiting dust release. Flat to within 1 mm per 100 mm or the piece will slump to the dip. |
| Slumping and annealing kiln | A fired-clay box or brick chamber about 40 × 40 × 40 cm with a thick base, fire below, damper above | Light (insulating) brick holds heat with less fuel (Section 7.6). A hole for a viewing sherd and a witness shelf. |
| Pot furnace | Clay, brick, fireclay, 150 mm walls, working hole 150 × 150 mm, flue about 90 × 90 mm (A04-F20) | Dimensions are scale sketches only, untested. |
| Glass-gathering and handling irons | Mild steel rod 8–10 mm, flat iron paddle; pliers from salvage | Preheat before touching glass; cold iron chills and cracks it. |
| Peephole filter | Salvaged welding plate; two or three layers of dark salvaged sunglass lens or dark photographic film in a tin frame | OSHA shade table has no glass-furnace entry; welding shade 3–5 is the usual starting range (Section 7.14). Test by looking at a clear sun-lit sky first: if it hurts or you cannot see detail, go darker. |
| Polariscope | Two polarising sheets salvaged from sunglasses, a liquid-crystal screen or camera filters, and a lamp (Section 11) | Used for stress, not for strength. |
| Sag-bar jig | Two fired-clay supports 150 mm apart on the kiln shelf | Holds a 3 mm × 150 mm glass bar for the viscosity test (Section 7.8). |
| Metal witnesses | Zinc, aluminium pieces (A04 stage05 Section 7.10) | Never lead, cadmium or galvanised unknowns. |

## 6. Substitution rules
- **No sheet glass for a mould blank:** flatten a bottle by cutting the base and neck off and slumping the cylinder (Section 9.2).
- **No fireclay pot:** use the best refractory clay with 30–40 % grog and test it by firing a lid-sized piece with a salt-free glass chip melted in it (the glass will eat weak clay, so the test fails fast and cheaply; no number is claimed).
- **No bellows:** a natural-draught chimney furnace only reaches slumping temperature, not melting; do not attempt a raw-material melt without forced air.
- **No soda or potash:** do not melt sand alone; there is no substitute. Use cullet for everything. Seaweed ash and sodium-rich evaporite crusts are possible alkali sources but their composition here is unmeasured and local availability is unverified.
- **No polarising sheets:** use the delayed-failure method of the original (hold a few days and see which pieces crack) and the thermal test in Section 11.3.
- **No dark glass for the eyes:** work with a clay shield that blocks the line of sight to the hole and look only through a small slit or a sooted-glass sheet; limit looks to seconds (Section 7.14).
- **No scale:** compare pieces by volume displaced in a graduated vessel (water jar marks) and by weight with the steelyard; the error is larger (Section 7.13).

## 7. Calculations with worked examples
All values come from review/calc/a04_glass_checks.py and its saved output. Symbols: ρ glass density 2,520 kg/m³; g 9.81 m/s²; E Young's modulus 72 GPa; α expansion 9 × 10⁻⁶ /K; ν Poisson 0.22; κ thermal diffusivity 3.6 × 10⁻⁷ m²/s (k 1.0 W/m/K, cp 1.1 kJ/kg K assumed within the Wikipedia range 0.7–1.3 W/m/K for k). Molar masses (g/mol): SiO₂ 60.084, Na₂O 61.979, K₂O 94.195, CaO 56.077, Na₂CO₃ 105.988, K₂CO₃ 138.204, CaCO₃ 100.086, Ca(OH)₂ 74.092.

### 7.1 What the original recipe makes (oxide composition)
Original recipe by weight: 100 parts sand, 40–50 parts potash, 15–20 parts lime (limestone, whiting or slaked lime). When the batch melts, carbon dioxide and water leave. What stays is SiO₂ (sand about 98 % assumed), K₂O from the potash (mass fraction K₂O/K₂CO₃ = 0.6816), and CaO from the lime.
Formula: glass K₂O = potash × purity × 94.195/138.204; glass CaO = lime × (56.077/100.086 for limestone, 56.077/74.092 for slaked lime).
Worked: 100 sand, 40 pure potash, 15 limestone: SiO₂ 98.0, K₂O 27.26, CaO 8.40, total 133.66, so the glass is 73.3 % SiO₂, 20.4 % K₂O, 6.3 % CaO, and a batch of 155 kg gives 133.7 kg of glass (86.2 %; the rest is carbon dioxide).

| Potash parts / purity | Lime parts and form | SiO₂ / K₂O / CaO, wt % | Glass kg per 100 kg batch | CaO mol % | K₂O mol % |
|---|---|---|---|---|---|
| 40 / pure | 15 limestone | 73.3 / 20.4 / 6.3 | 86.2 | 7.2 | 14.0 |
| 40 / pure | 20 limestone | 71.8 / 20.0 / 8.2 | 85.3 | 9.4 | 13.7 |
| 40 / pure | 20 slaked lime | 69.8 / 19.4 / 10.8 | 87.7 | 12.3 | 13.2 |
| 40 / 70 % | 15 limestone | 78.1 / 15.2 / 6.7 | 81.0 | 7.6 | 10.2 |
| 50 / 70 % | 20 limestone | 73.7 / 17.9 / 8.4 | 78.3 | 9.6 | 12.2 |
| 50 / pure | 20 limestone | 68.4 / 23.8 / 7.8 | 84.3 | 9.1 | 16.5 |
| 40 / 50 % | 15 limestone | 81.6 / 11.4 / 7.0 | — | 7.8 | 7.5 |

Reading: the range in the original covers glasses from 7.5 to 16.5 mol % alkali and from 7 to 12 mol % lime. Low lime with high alkali is exactly the glass the original warns about ("too little lime gives glass that dissolves and turns cloudy"). The original's own test (boil a chip; leave another a week in damp air) is therefore not optional: it is the only check the recipe has.

### 7.2 The lime ambiguity: 20 parts of what?
The original lists lime as "limestone, whiting or slaked lime" in one range of 15–20 parts. The CaO delivered per 20 parts is 11.21 for limestone, 15.14 for slaked lime and 20.00 for quicklime. Slaked lime delivers 1.351 times the CaO of the same weight of limestone (M(CaCO₃)/M(Ca(OH)₂)). Measure lime in the form you use and state it in the log. **The additive rule:** use limestone or whiting at 15–20 parts, or slaked lime at 11–15 parts, and move up in steps of 2 parts if the water test clouds the glass.

### 7.3 Designing a batch for a target glass
A durable soda-lime window glass is about 70–74 % SiO₂, 12–16 % Na₂O and 5–12 % CaO (recalled typical range; not re-fetched; the modern recipe also has magnesia and alumina, ignored here). Target used in this chapter: SiO₂ 73, Na₂O-equivalent 15, CaO 10, other 2 (wt %), about 74 / 15 / 11 mol %.
Procedure: sand kg = 73/0.98; alkali carbonate kg = (15/M(Na₂O)) × M(carbonate)/purity; limestone kg = 10 × M(CaCO₃)/M(CaO).
Worked (per 100 kg glass): sand 74.49 kg; soda ash 25.65 kg (= 15/61.979 × 105.988); limestone 17.85 kg (= 10 × 100.086/56.077). Batch 117.99 kg gives 100 kg glass (84.8 %).
With potash replacing soda at equal moles of alkali: pure K₂CO₃ 33.45 kg; at 70 % purity 47.78 kg; at 50 % purity 66.90 kg. Expressed per 100 sand: **44.9 parts pure potash, 64.1 at 70 %, 89.8 at 50 %.** The original's 40–50 parts therefore equals this target only for nearly pure potash. For the impure wood-ash potash that the original says it needs, 64–90 parts are needed for the same alkali; at 50 parts of 70 % potash the glass has 12.2 mol % alkali, less flux, a stiffer melt and a harder furnace job. The calculation does not say which glass melts at 1,150 °C in your pot; it says the recipe as printed is not self-consistent.

### 7.4 What the potash costs in wood
Sources (Connecticut Agricultural Experiment Station Bulletin 198, Jenkins, 1917, excerpt read 2026-12-04): household hardwood ashes average 5.99 % water-soluble potash (range 2.93–7.51 %); a cord of wood weighing 3,250 lb has about 24.4 lb of ash (0.75 %) and about 1.5 lb of potash. The bulletin does not define "potash"; the fertiliser convention (K₂O) is taken, and the K₂CO₃ reading is given as the optimistic bound. Assumed: 80 % of the potash is leached out.
Formula: wood per kg K₂CO₃ = 1/(ash fraction × K₂O fraction of ash × leach × 1.4674), with 1.4674 = M(K₂CO₃)/M(K₂O).
Worked: 1/(0.0075 × 0.0599 × 0.80 × 1.4674) = **1,896 kg of wood per kg of K₂CO₃** (2,782 kg if the figure is already carbonate; 1,513–3,877 kg across the bulletin's ash range). Ash to leach and boil: 14.2 kg per kg K₂CO₃ (0.65 of a 48 lb bushel).
So the 33.45 kg of pure potash in 100 kg of glass costs about **63 tonnes of wood** (93 t at the other bound): **634 kg of wood per kg of glass.** For comparison, the furnace fuel for the same kilogram in a heavy furnace is 8.5 kg of charcoal after a 14-day campaign (Section 7.6), about 43 kg of wood at a 20 % charcoal yield. The potash is some fifteen times larger than the furnace. The numbers are from a single New England source; the order of magnitude is what matters.
Raw (unleached) ash as the flux, as medieval forest-glass makers used: 100 sand to 100 ash (bulletin household ash 5.99 % K₂O, 33.58 % lime, 2.68 % phosphoric acid as received; other oxides not counted) gives about 69.9 % SiO₂, 4.3 % K₂O, 23.9 % CaO, 1.9 % P₂O₅ and costs about 95 kg of wood per kg of glass. That is one sixth of the leached-potash route, but the glass has little alkali and a lot of lime: expect a very stiff melt, devitrification and poor durability. **Unverified and untested; direction only.**
Conclusion for the plan: new glass from wood-ash potash is an expensive late project. Cullet is the main supply (Section 8). Soda from a natural source, if one is found and tested, changes the economics entirely; that is an open item (Section 16).

### 7.5 Batch volume and pot size
Loose batch is bulky: assumed 1.2 kg/L; molten glass is 2.52 kg/L. For the soda target 1.180 kg of batch gives 1 kg of glass, so 0.983 L of loose batch yields 0.397 L of melt: **loose batch is 2.48 times the volume of the glass.**
| Glass per pot | Melt volume | Loose batch volume | Pot volume at 80 % melt fill |
|---|---|---|---|
| 5 kg | 1.98 L | 4.9 L | 2.5 L |
| 10 kg | 3.97 L | 9.8 L | 5.0 L |
| 20 kg | 7.94 L | 19.7 L | 9.9 L |
Worked: for a pot with height equal to diameter and 80 % melt fill, 10 kg of glass needs 4.96 L, diameter (4V/π)^(1/3) = 18.5 cm, melt depth 14.8 cm. A single fill of the batch would need twice the pot, so **charge in 3–4 portions** as the melt sinks, with the working hole closed between charges. A deep pot also lengthens fining (Section 7.10); a wide shallow pot melts and fines faster but exposes more glass to the fire.

### 7.6 Heat to melt, and fuel
Melt heat per 10 kg of glass (model): sensible heat to 1,150 °C at a mean 1.1 kJ/kg K = 12.43 MJ; carbon dioxide (0.185 kg per kg of glass, 15.7 % of the batch mass) carried out at 1,150 °C and 1.2 kJ/kg K = 2.51 MJ; net reaction heat assumed 0.4–1.3 MJ/kg = 4–13 MJ. **Total 19–28 MJ, or 1.9–2.8 MJ/kg of glass.** (The reaction term is an assumption. The sensible-heat part is robust.)
Furnace costs: 0.5 m³ of clay at 1,700 kg/m³ and 0.9 kJ/kg K heated to a mean 700 °C stores 850 × 0.9 × 680/1,000 = **520 MJ**. A 150 mm clay wall with k = 1.0 W/m/K and an outside film of 10 W/m²/K loses (1,200 − 20)/(0.15/1.0 + 1/10) = 4,720 W/m²; for 3 m² of wall that is 14.2 kW, or **612 MJ over a 12-hour hold.**
Fuel: charcoal at 28 MJ/kg (A04 stage04 range 27.5–30.8) needs 9.73 kg of air per kg (0.85 C, 23.3 % O₂ by mass). With 30 % excess air and gases leaving at 1,000 °C, 16.7 MJ per kg of charcoal (60 %) goes up the flue and 11.3 MJ is left. One 10 kg melt in the heavy furnace needs (19–28) + 612 + 520 = 1,151–1,160 MJ, or **about 102–103 kg of charcoal (10.3 kg per kg of glass) and about 510 kg of wood at a 20 % charcoal yield**; only 0.7–1.0 % of the fuel heat reaches the melt. Mean air demand over a 16-hour day is about 868 L/min, as large as the 800 L/min the bloomery needs (A04 stage03), so a one-pair bellows crew cannot sustain it without relief.
| Campaign | Heavy clay furnace (0.5 m³, 3 m² wall) | Light insulated furnace (0.3 m³ at 600 kg/m³, k 0.25 W/m/K, 2 m² wall; assumed) |
|---|---|---|
| 1 day, one 10 kg pot | 103 kg charcoal (10.3 per kg glass) | 25 kg (2.5 per kg) |
| 3 days | 270 kg (9.0 per kg) | 67 kg (2.25 per kg) |
| 7 days | 606 kg (8.7 per kg) | 152 kg (2.2 per kg) |
| 14 days | 1,192 kg (8.5 per kg) | 300 kg (2.1 per kg) |
Rule: **an insulating, low-mass furnace run in a campaign cuts fuel per kilogram by a factor of about four.** A clay-sawdust or straw-clay burn-out lining (original Vol04 Ch3) and a roughly 0.3 m³ body is the design direction; its conductivity is unverified. Overnight re-heat from a cooled body (300 → 700 °C) is assumed and counted.

### 7.7 Viscosity against temperature (the reference curve)
Three published points for soda-lime glass (Wikipedia, 2026-12-04): 10⁴ poise (10³ Pa·s) near 900 °C; 10⁸ poise near 700 °C; about 10¹⁴ poise near 500 °C. They fit a straight line in 1/T to within 0.02 decades: **log₁₀ η(poise) = −15.311 + 22,667/T(K)**, valid roughly 500–900 °C; outside it the real curve bends and the fit is not used here (the 1,100–1,200 °C melt viscosity is **not** estimated; Section 7.10 treats it as a bracket).
Fixed points from the Lehigh lecture definitions mapped through the fit:
| Point | Viscosity | Temperature from the fit | Meaning |
|---|---|---|---|
| Working | 10⁴ poise | 901 °C | Formable |
| Softening | 10⁷·⁶⁵ poise | 714 °C | A thin fibre sags at 1 mm/min under its own weight |
| Annealing | 10¹³·⁴ poise (10¹².⁴ Pa·s) | 516 °C | Internal stress relaxes in about 15 min |
| Annealing (Wikipedia) | about 10¹⁴ poise | 500 °C | Wikipedia states 10¹⁴ poise near 500 °C; the two sources disagree about the viscosity of "annealing" by 0.6 decades (see Section 15) |
| Strain | 10¹⁴·⁵ poise | 487 °C | Stress relaxes in about 15 h |
Decade rule: near 600 °C viscosity changes by a factor of 10 for each 33.6 K. Viscosity at selected temperatures (Pa·s): 500 °C 1.0 × 10¹³; 550 °C 1.7 × 10¹¹; 600 °C 4.5 × 10⁹; 650 °C 1.8 × 10⁸; 700 °C 9.6 × 10⁶; 750 °C 7.0 × 10⁵; 800 °C 6.5 × 10⁴; 850 °C 7.4 × 10³; 900 °C 1.0 × 10³ (Figure A04-F18).
**Other glasses are shifted by tens of degrees.** Potash-lime and impure salvage glass will not follow this curve exactly. Section 7.8 measures the shift.

### 7.8 Slumping, and measuring your own glass
A glass sheet spanning a gap sags under its own weight like a viscous beam. Treating it as a beam with the elastic modulus E replaced by 3η (the viscous analogue, Trouton), midspan sag rate is
**v = (5/96) ρ g L⁴ / (η h²)**, L the span, h the thickness.
Check: numerical double integration of the same bending moment gives the same rate within 0.1 %; doubling the span multiplies the rate by 16, doubling the thickness divides it by 4.
Worked: 3 mm window glass over a 150 mm gap sags 20 mm in the times below (reference glass).
| Temperature | η, Pa·s | Sag rate | Time to sag 20 mm |
|---|---|---|---|
| 550 °C | 1.7 × 10¹¹ | 0.026 mm/min | 775 min |
| 600 °C | 4.5 × 10⁹ | 0.97 mm/min | 21 min |
| 625 °C | 8.5 × 10⁸ | 5.1 mm/min | 3.9 min |
| 650 °C | 1.8 × 10⁸ | 25 mm/min | 48 s |
| 700 °C | 9.6 × 10⁶ | 453 mm/min | 2.6 s |
| 750 °C | 7.0 × 10⁵ | 6,230 mm/min | 0.2 s |
Reading: **a pane reaches a slump over a 150 mm gap in minutes at 600–650 °C and in seconds at 700 °C or above.** The original's "700–850 °C until the glass slumps and fuses" is right for fusing chips (Section 7.9) but too hot and too fast for slumping a pane without a close-fitting mould: at 850 °C a pane flows like thick syrup. The additive rule is to heat quickly to 550 °C, then slowly through 600–650 °C while watching the glass, and to stop the moment the slump has met the mould (closing the damper and starting the anneal at once).
**Sag-bar test (to find your own glass's offset).** Place a 3 mm × 150 mm bar of the glass across the two supports in the kiln with a witness piece of aluminium (melts at 660.3 °C, A04 stage05) beside it. Heat at 100–200 K/h. Time the bar from the moment the aluminium melts: the reference glass would sag 5 mm in 0.108 min (η = 9.4 × 10⁷ Pa·s at 660.3 °C). Formula to convert a measured sag: **η = (5/96) ρ g L⁴/(h² v)**, v the sag rate.
Worked example: a bar sags 5 mm in 10 min: v = 8.33 µm/s, η = 8.69 × 10⁹ Pa·s, which the reference glass reaches at 590 °C. If the witness shows 640 °C, the glass is about 50 K stiffer than the reference; shift every temperature in this chapter up by 50 K (an approximation; the shape of the curve differs between glasses). Zinc (419.5 °C) melting and aluminium not melting brackets the anneal range of the reference glass (487–516 °C).
Time for the bar to sag 5 mm against viscosity: 10⁷ Pa·s 0.7 s; 10⁸ 6.9 s; 10⁹ 1.15 min; 10¹⁰ 11.5 min; 10¹¹ 115 min.

### 7.9 Fusing chips: viscous sintering
Cullet chips fuse when surface tension (assumed 0.3 N/m) pulls them together faster than they cool: Frenkel time t ≈ 3ηr/(2γ), r the chip radius. Worked (r = 1 mm, η = 10⁶ Pa·s): 3 × 10⁶ × 10⁻³/(2 × 0.3) = 5,000 s. Reference glass, minutes to fuse:
| Chip radius | 700 °C | 750 °C | 800 °C | 850 °C |
|---|---|---|---|---|
| 1 mm | 799 | 58 | 5.4 | 0.62 |
| 3 mm | 2,400 | 174 | 16 | 1.9 |
Reading: fused sheet of coarse chips needs 750–800 °C for 15–60 minutes; 850 °C is quick but runs the glass and rounds the edges. Bubbles stay between chips unless the hold is long (Section 7.10). For a flat piece, use a fine frit (crush below about 2 mm, eye and face protection) and a hold of 30 min at 800 °C, then drop at once to the anneal soak. The numbers are first-order, not tested.

### 7.10 Bubbles: why the melt needs hours
A bubble in a stiff liquid rises at v = 2r²ρg/(9η) (a rigid bubble, Stokes); a free-surface bubble rises 1.5 times faster. Figure A04-F21 shows the rise time for 0.1 m of melt. The melt viscosity at 1,100–1,200 °C is not measured here (the fit is not used outside 500–900 °C). 10–300 Pa·s is taken as a bracket for a hot, runny soda-lime-like melt.
Worked: d = 0.2 mm, η = 100 Pa·s, rise 0.10 m: v = 2 × (1 × 10⁻⁴)² × 2,520 × 9.81/(9 × 100) = 5.5 × 10⁻⁷ m/s, 50.6 h. Rise times (hours, rigid / free-surface):
| η, Pa·s | 0.1 mm | 0.2 mm | 0.5 mm | 1 mm |
|---|---|---|---|---|
| 10 | 20 / 13 | 5.1 / 3.4 | 0.81 / 0.54 | 0.20 / 0.13 |
| 30 | 61 / 40 | 15 / 10 | 2.4 / 1.6 | 0.61 / 0.40 |
| 100 | 202 / 135 | 51 / 34 | 8.1 / 5.4 | 2.0 / 1.4 |
| 300 | 607 / 405 | 152 / 101 | 24 / 16 | 6.1 / 4.1 |
Smallest bubble (diameter) that clears 0.10 m in 12 h: 0.23 mm at 30 Pa·s, 0.41 mm at 100 Pa·s, 0.71 mm at 300 Pa·s. **The original's 12-hour hold is the right order only if the melt is runny and shallow.** Tiny bubbles stay: that is why home-made glass is full of seed. Deep pots lengthen it linearly; hot melt (low η) and shallow depth shorten it. Sand grains of 0.3 mm sink in a melt at 100 Pa·s at only 0.06 µm/s, so there is no stirring by settling; fine, well-washed sand and a stirring rod are the only controls. The original's advice to add 10–50 % cullet speeds melting and also reduces gas to remove (cullet carries no carbonate).

### 7.11 Annealing: cooling schedule from thickness
A plate cooling at constant rate q develops a centre-to-surface temperature difference ΔT = q a²/(2κ), a the half-thickness for two cooling faces or the full thickness for a piece resting on an insulating shelf. While the glass is rigid, the surface stress is σ = (2/3) E α ΔT/(1 − ν). Solving for the rate that leaves a chosen permanent stress σ:
**q = 2κ σ / ((2/3)(Eα/(1 − ν)) a²)**, with Eα/(1 − ν) = 0.831 MPa/K.
Worked: 12 mm piece on a shelf (a = 12 mm), σ = 1 MPa: ΔT = 1/(0.6667 × 0.831) = 1.805 K; q = 2 × 3.607 × 10⁻⁷ × 1.805/(0.012)² = 9.04 × 10⁻³ K/s = **32.6 K/h.** Stress-optical coefficient 2.5 Brewster (assumed): 1 MPa shows as 2.5 nm of retardation per millimetre of path.
Allowed rate through the strain range (K/h):
| Thickness | One face on a shelf, 1 MPa | One face, 2 MPa | Both faces free, 1 MPa |
|---|---|---|---|
| 3 mm | 521 | 1,042 | 2,084 |
| 6 mm | 130 | 261 | 521 |
| 12 mm | 32.6 | 65 | 130 |
| 25 mm | 7.5 | 15 | 30 |
| 50 mm | 1.9 | 3.8 | 7.5 |
Soak first. The soak must let the temperature equalise and the stress relax. Thermal equalisation time constant for a one-face slab τ = 4a²/(π²κ): 3 mm 0.2 min; 6 mm 0.7; 12 mm 2.7; 25 mm 11.7; 50 mm 46.8 min (hold for 3τ). Stress relaxation time (Maxwell, η/G with G = 29.8 GPa): 84 s at 516 °C, 336 s at 500 °C, 1,060 s at 487 °C. Holding 28 K below the annealing point multiplies the time to relax to 5 % by about 11: 4.2 min at 516 °C, 14 min at 502 °C, 48 min at 488 °C, 173 min at 474 °C, 11 h at 460 °C. Because the kiln temperature is uncertain by ±30 K, **soak for 1 h at the anneal temperature plus 3τ**, and keep the soak temperature from drifting above the softening of your own glass (Section 7.8).
Below the strain point the stresses are temporary; the limit is thermal shock. For 5 MPa allowed (flawed recycled glass, assumed) the centre-to-surface difference must stay within 9.0 K, giving one-face rates in either direction of 2,605 K/h at 3 mm, 651 at 6 mm, 163 at 12 mm, 37.5 at 25 mm and 9.4 at 50 mm (Figure A04-F19 shows the controlled range). The original's "about 200 K/h" is safe to about 12 mm lying on a shelf and unsafe above. A sudden chill (cold iron, a draught, water) is limited by ΔT = σ(1 − ν)/(Eα) = 48 K for fresh glass at 40 MPa and about 6 K at 5 MPa: **cold glass must never go into a hot kiln, nor hot glass onto a cold surface.**
Whole cycle for a one-face slab (1 h soak, 100 K at the 1 MPa rate, then 450 K at the 5 MPa rate): 3 mm 1.4 h; 6 mm 2.5 h; 12 mm 6.8 h; 25 mm 26 h; 50 mm 102 h. The original's 12–24 hours is therefore right for about 25 mm, far too long for window glass and bottles (2 h is enough for 3–6 mm), and far too short for 50 mm blocks.

### 7.12 Compatibility: why mixed salvage fails
Stress across a seam between two glasses with expansion difference Δα, built up from the strain point (about 480 °C) to room temperature: σ ≈ E Δα ΔT/(1 − ν), ΔT = 460 K. Worked at Δα = 1 × 10⁻⁷ /K: 72 × 10⁹ × 10⁻⁷ × 460/0.78 = 4.2 MPa.
| Δα (×10⁻⁷ /K) | Stress, MPa | Retardation per mm of path, nm |
|---|---|---|
| 1 | 4.2 | 10.6 |
| 2 | 8.5 | 21.2 |
| 3 | 12.7 | 31.8 |
| 5 | 21.2 | 53.1 |
| 10 | 42.5 | 106 |
Reading: a geometric factor of about 0.5–1 applies (the number ranks risks, it does not predict failure). Even a 3 × 10⁻⁷ /K mismatch (3 % of the expansion of ordinary glass) can reach 13 MPa, a third of the strength of fresh glass and well above what a flawed recycled piece bears. This is why the original's compatibility test works and why it must be run on every combination (Section 11.2). **Tempered, laminated, borosilicate, lead glass: do not melt.** Plain window and bottle glass is soda-lime but from different makers expands within a few percent: sort by source and colour before melting.

### 7.13 Telling salvage glass apart by weighing
Archimedes: density = m_air/(m_air − m_water) in g/cm³ (water 1.00). Typical soda-lime 2.52; borosilicate about 2.2–2.3 and lead crystal about 2.9–3.1 (recalled; check once with a known pane or Pyrex dish).
Worked: a 100 g chip of soda-lime reads 60.32 g in water. A reading error of ±0.5 g gives density 2.489–2.552; ±1.0 g gives 2.458–2.585. To separate borosilicate (2.23) from soda-lime (2.52) the midpoint is 2.375; a 100 g piece shifts by 2.42 g in the underwater reading across it. **A steelyard good to 0.5 g at 100 g is enough.** Use pieces of at least 50 g, remove bubbles clinging to the glass, and repeat three times.

### 7.14 Radiant heat from the furnace opening
Blackbody emission at 900 °C is 107 kW/m²; at 1,150 °C it is 233 kW/m² (σ T⁴). A 150 × 150 mm working hole at 1,150 °C, face-on, throws a flux of σT⁴ A/(πr²): **6.7 kW/m² at 0.5 m, 1.67 at 1.0 m, 0.42 at 2 m and 0.19 at 3 m** (sunshine is about 1 kW/m²). The distance at which the flux falls to 1.4 kW/m² (assumed "uncomfortable on bare skin" level; not a safety limit) is 1.09 m. A 50 × 50 mm peephole cuts the flux by 9 times. Practical rules: keep the working hole as small as the job allows and plugged when idle; wear long sleeves, gloves, a face shield and filter glass; work in short bursts at the hole; keep bystanders more than 2 m back and off the line of the opening. OSHA 29 CFR 1910.133 has no glass-furnace entry (torch brazing shade 3; gas welding 4–6; oxygen cutting 3–5), so shade 3–5 is a starting range only; infrared cataract in glass workers is a long-term hazard that no shade table in this chapter proves safe. **Unverified.**

## 8. Methods by operating condition
### 8.1 Standard (workshop, time, a few days, salvage plus some new glass)
Sort cullet (Section 7.13), clean, dry, crush to chips of 2–5 mm for fused work or keep whole panes for slumping. Build the light, low-mass slumping and annealing kiln (A04-F20 shows the pot furnace; the kiln is a smaller sibling). Use a measured heating schedule (Section 9.1). Measure your glass with a sag bar (Section 7.8). For new glass, make a trial of 1–2 kg in a small pot with 50 % cullet in the batch, log the whole run, and check the glass by the water-resistance test (Section 11.1). Campaigns of several days with the pot kept hot at night beat single-day melts (Section 7.6).
### 8.2 Resource-constrained (few tools, short season, fuel limited)
Only slump and fuse salvage; no raw-material melt. Use a covered clay box kiln fired from below with wood or charcoal; hold temperature with the damper, not with fuel quantity. Thin pieces (≤ 6 mm) anneal in 2–3 hours. Do not mix glasses of unknown origin; use one source per batch. Keep the heating rate under 150 K/h for pieces up to 12 mm. Record time, witness status and cooling hours.
### 8.3 Emergency (need a sheet, lamp chimney or jar now)
Use the salvage and cold-working options first: snap a pane to size, fit a cracked jar with a clay-and-fat seal, glaze with oiled cloth or plastic sheet (original 7.6). If a piece must be reshaped: slump in the covered box above 600 °C for only the few minutes the pane needs, and anneal 2 h per 6 mm. **Skipping the anneal is the most common cause of delayed breakage.** Never use tempered or laminated glass.
### 8.4 Last resort (no kiln, no fuel for a long fire)
Do not heat glass. Use it cold: snap flakes for scrapers and razors (original 2.5), keep whole panes and lenses whole, bury splinters. Use oiled hide, oiled cloth or clear plastic for light (original 7.6). The A01 daylight work gives window area for a given room.

## 9. Steps
### 9.1 A slumping and annealing day (salvaged soda-lime, 3–6 mm, one-face on a shelf)
1. Sort, clean, dry; confirm density (7.13) if the glass origin is uncertain.
2. Level the shelf; dust with whiting; place the piece on the mould or tray; place a zinc and an aluminium witness on the shelf and a sag bar of the same glass.
3. Light the kiln at small fire; heat the kiln at about 100–150 K/h to 400 °C (zinc melts at 419.5 °C), then 150 K/h to 550 °C. The upper limit for 6 mm one-face is 650 K/h in the elastic range (7.11), so 100–150 K/h is conservative.
4. From 550 °C, 50 K per 10–15 min; look in through the peephole every 5 min with eye protection.
5. When the piece touches the mould (aluminium melts at 660.3 °C only if the kiln is hot enough; do not chase it), close the damper and drop to the anneal soak.
6. Soak at the anneal temperature (516 °C reference, adjusted by the sag-bar offset) for 1 h plus 3τ (6 mm: 1 h).
7. Cool at the Section 7.11 rate through 100 K (130 K/h for 6 mm at 1 MPa), then at up to 650 K/h to 20 °C. Keep the door shut and the damper closed, stack insulation around the kiln.
8. At 100 °C open the kiln; remove at room temperature; look in the polariscope (Section 11.3).
### 9.2 Slumping a bottle into a flat tile
Cut the base and neck off a bottle with a scoring cut and a hot-wire (hot thread soaked in oil around the cut and cooled with water, a standard method not tested here); fire the cylinder lengthwise in the kiln so it opens and flattens under gravity; anneal as a 3 mm sheet with a 12 mm effective thickness if it lies in a crease (use the thicker figure).
### 9.3 A melt campaign (new glass, 1–2 kg trial)
1. Make the batch to Section 7.3 with measured weights; add 50 % cullet by weight; mix dry with a damp cloth over mouth and nose.
2. Make the pot (Section 5 and A04 stage05), fire it empty slowly to 800 °C over 8 h, bring it up to 1,150 °C with forced air.
3. Charge the batch in 3–4 portions at 20–30 min intervals, the working hole open only for the charge.
4. Hold at 1,100–1,200 °C. Watch the melt with the peephole every 30 min. Hold hours per Section 7.10 (12 h minimum; longer is better for deep pots).
5. Test a gather on a cold-preheated iron rod: look for seeds (bubbles) and stones (undissolved grains). Fine bubbles or seeds mean a longer hold or more heat; stones mean coarser sand than 0.3 mm or a lean batch.
6. Gather or ladle onto a preheated dusted plate, press with a preheated plate to a plain button or into the mould, transfer at once to the annealing kiln already at its anneal temperature.
7. Anneal as 9.1 with the thick figure. Keep the pot hot for the next run (campaign).
8. Weigh the glass produced against the batch; record the yield (Section 10) and compare with the model 84.8 % for the soda target.

## 10. Measurements and records
Record: cullet source and density; weighed batch (sand, alkali form and purity, lime form, cullet %); pot and furnace dimensions; fuel weighed in and out; time to first glow, to 800 °C, to hold, to charge; witnesses melted and times; hold hours; sag-bar offset; glass yield; seed and stone count (below); anneal soak temperature and time; cooling rate and hours; polariscope reading; water test result; breakages. Use the log in Section 12. Efficiency check: glass produced ÷ fuel burned should rise as the campaign lengthens (Section 7.6).

## 11. Inspection and tests (household tools)
### 11.1 Water resistance (new glass)
Boil a chip 30 min in clean water; leave another chip a week in damp air (original 7.5). Clouding, a sticky film, or a salty taste means too little lime or too much alkali: add 2 parts of limestone per 100 sand (or 1.5 parts of slaked lime) and retry. Do not use clouding glass for food contact. Not a standard test; no pass number is claimed.
### 11.2 Compatibility fuse test
Fuse a 20 mm chip of each glass side by side in the kiln, anneal as 9.1 and look daily for seven days for cracks, and in the polariscope on day 1. Crack or strong colour at the seam = incompatible (Section 7.12). Sort by result and keep separate.
### 11.3 Polariscope
Cross the two polarising sheets until the light from a lamp is dark. Place the glass between them. Strain shows as light or coloured bands. Retardation in nm ≈ stress (MPa) × 2.5 × path (mm). Gray-white light at about 100 nm and a magenta tint near 575 nm are the first milestones. A 12 mm piece with 1 MPa of permanent stress shows 30 nm, faint grey; a piece with 4 MPa is 120 nm, clearly bright. Uniform pale = well annealed. Bright fringes at edges or around inclusions = poorly annealed; re-anneal (re-soak at the anneal temperature for 1 h plus 3τ and cool at half the rate). **Not a strength test; a glass without visible strain can still have flaws.**
### 11.4 Thermal-shock proof
Pour 40 °C water on a piece that has been at 20 °C: any crack means the piece is not safe for a lamp. Do not use hotter water on a flawed piece (Section 7.11: about 6 K on a flawed piece and 48 K fresh).
### 11.5 Seeds and stones
Hold a 10 mm slab to a lamp. Count bubbles larger than 0.5 mm and stones in a cm³. The recipe is good when counts drop between runs.

## 12. Printable log (copy and fill in)
| Date | Glass source / batch | Weight kg | Alkali form, purity | Lime form, parts | Cullet % | Pot / furnace | Fuel in kg | Hold h and °C est. | Witnesses melted | Sag-bar offset K | Yield % | Seeds / stones | Anneal soak °C × h | Cool rate K/h | Polariscope | Water test | Breakages |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | | |

## 13. Failure modes and troubleshooting
| Symptom | Likely cause | Fix |
|---|---|---|
| Piece cracks within hours in the kiln | Cooled too fast, or cold glass in a hot kiln | Cool at the Section 7.11 rate; put pieces in cold kilns; one-face rates are four times slower than two-face |
| Piece cracks days or weeks later | Not annealed, or mixed glasses (Section 7.12) | Re-anneal; test compatibility; polariscope |
| Slumped piece has lost its surface, sags through the mould | Too hot or too long above 650 °C | Lower peak; measure offset with a sag bar; stop as soon as the slump is done |
| Chips stay as separate grains, bubbles in a fused sheet | Below 750 °C or too short | Hold 800 °C for 30 min with fine frit; accept some seed |
| Melt is full of seeds | Too short a hold; too cold; too deep | More hours; 1,150–1,200 °C; shallower pot; add cullet (Section 7.10) |
| Stones (white or gritty) in the glass | Coarse sand, lean alkali | Sieve to 0.3 mm; check alkali purity; stir |
| Cloudy or sticky glass | Too little lime, too much alkali | Add lime in 2-part steps; retest (Section 11.1) |
| Pot wall dissolved, glass leaks | Pot clay too fusible, alkali attack | Use the best refractory clay with grog; line with a pre-fired glaze; keep spare pots |
| Furnace cannot hold 1,100 °C | Blast too low; wall too thin or wet; flue too large | Check 868 L/min mean (Section 7.6); dry the furnace; reduce flue; add insulation |
| Fuel use far above the model | Short runs, heavy body, leaks | Run campaigns; line with light brick; plug the working hole |
| Green or brown colour | Iron in sand, carbon in melt | Accept it; wash sand; do not add poisons to "fix" colour |
| Violent bubbling when charging | Wet batch or carbonate/chloride | Dry the batch; charge in smaller portions |

## 14. Maintenance, resource use and environmental limits
**Maintenance.** Keep irons and plates preheated and dry; replace pots after any crack; inspect the furnace wall after every cooling and patch with clay and grog; keep the damper and peephole clean; dust moulds with fresh whiting each run. **Resource use.** Per kilogram of cullet remelted in the light kiln: about a few kilograms of charcoal (Section 7.6 light case, 2.1–2.5 kg/kg for glass melted; slumping uses far less because 600–650 °C is much lower than 1,150 °C and the thermal mass is smaller, but the model does not cover this; unverified). Per kilogram of new glass from wood-ash potash: hundreds of kilograms of wood (Section 7.4). **Environment.** In central Alberta frost: never put cold or damp glass in a hot kiln (6–48 K limit); warm the piece to room temperature first; keep the kiln out of wind and wet; keep batch and cullet dry and covered; clay and pots must be fully dry (A04 stage05 drying times) before firing; run outdoors with the wind at the back. Cold furnace walls lose heat faster; allow extra fuel.

## 15. Corrections and additive notes (originals unchanged; see registers/CORRECTION-REGISTER.md)
- **C-A04-GL-1** (Section 7.2): the "lime 15–20 parts" in Vol04 Ch3 Section 7.5 names three different forms that deliver CaO in the ratio 11.2 : 15.1 : 20.0 per 20 parts. Additive note: state the form; use 15–20 limestone or 11–15 slaked lime.
- **C-A04-GL-2** (Section 7.3): "40–50 parts potash ... wood-ash potash is impure, so more is needed" is only consistent with a 15 mol % alkali glass for nearly pure potash (44.9 parts). Impure potash needs 64–90 parts, so the printed range is a lean-alkali glass. Additive note; Calculation-checked.
- **C-A04-GL-3** (Section 7.4): the recipe hides the wood cost: about 1,900 kg of wood per kg of K₂CO₃ (1,500–3,900 across ash K₂O 7.5–2.9 %), i.e. roughly 630 kg of wood per kg of glass from leached potash. Source-supported only at one 1917 bulletin; ash fraction and leach assumed. Additive note with a recommendation that new glass be a late project and cullet the main supply (the original already says this; the number is new).
- **C-A04-GL-4** (Sections 7.7, 7.8): the temperature range "700–850 °C until the glass slumps" and the heating rate of about 200 °C/h are right only in part. Slumping of 3 mm glass over a 150 mm gap takes 21 min at 600 °C and 2.6 s at 700 °C; 200 K/h is safe only for pieces of 12 mm or thinner resting on a shelf and 25 mm needs under 37 K/h. Additive notes; Tier 2 class (temperatures come from a three-point fit and secondary sources, to be confirmed at X4).
- **C-A04-GL-5** (Section 7.11): "anneal at 520–550 °C for an hour or more, then cool over 12–24 hours": the soak is consistent (4 min at 516 °C, 48 min at 488 °C; hold 1 h because of ±30 K error) but the cooling time scales with thickness squared: 2–3 h for 3–6 mm, 7 h for 12 mm, 26 h for 25 mm, 100 h for 50 mm. Additive note. Source conflict: Wikipedia (annealing in 15 min at about 500 °C, 10¹⁴ poise) versus Lehigh (annealing point 10¹³·⁴ poise, 15 min; 10¹⁴·⁵ poise strain point, 15 h): reported both, ranges overlap.
- **C-A04-GL-6** (Section 7.10): "holding 1,100–1,200 °C for 12 hours or more" is the right order for a runny, shallow melt (0.2 mm bubbles at 30 Pa·s rise 0.10 m in 15 h) and too short for a deep or stiff one. Additive note; the melt viscosity is not measured here.
- **C-A04-GL-7** (Sections 7.12, 7.13): the original's compatibility test (fuse, anneal, wait a day) is kept; add the mismatch arithmetic and the density weighing, and extend the wait to seven days. Additive note.
- **C-A04-GL-8** (Section 7.6): wall heat loss and flue loss mean 99 % of the fuel heat does not reach the glass; the 12-hour-hold single-pot melt costs 103 kg of charcoal in a heavy furnace. Additive note.
All Tier 2 class items wait for X4 to record a primary source.

## 16. Risks and what needs specialist review
- **Burns and radiant heat.** Section 7.14. Long sleeves, gloves, face shield, leather boots; no plastics near the hole. Keep a bucket of clean water for flushing burns (cool running water 20 minutes, A03).
- **Eyes.** Infrared and flying glass; dark filter glass; eye protection when scoring, snapping and crushing. Wash eyes 15 minutes for caustic ash or lime in the eye (original safety card). OSHA has no shade entry for glass furnaces; the shade range here is unverified.
- **Silica dust and fine glass dust.** Crushing, sieving and dry mixing release respirable crystalline silica; wet the work, mix outdoors, use a damp cloth or better, and do not sweep dry. The occupational exposure limit for respirable crystalline silica is very low (recalled 0.05 mg/m³ as a time-weighted average from NIOSH and OSHA; not re-fetched); no home measure can show a safe level.
- **Caustic potash and lime.** Wood-ash lye and quicklime burn skin and eyes (Vol04 Ch6, A04 stage07).
- **Fumes.** Do not heat laminated, coated or lead glass, fluorescent tubes (mercury), TV tubes, or any glass with unknown additives; no lead, arsenic, cadmium or battery material in a batch or glaze. Carbon monoxide from the charcoal fire (A01 stove and chimney chapter); work outdoors or under a hood.
- **Furnace and pot failure.** A cracking pot spills molten glass; stand with a sand bed under the pot and no one in line with the hole.
- **Delayed breakage.** An unannealed or mismatched piece can burst days later; do not use such pieces for food, lamps or children's use.
- **Needs specialist review:** every temperature; the viscosity fit and the shift method; the reaction heat; the furnace wall and loss model; the potash wood figure; the eye-protection rule; the stress-optical coefficient; the density references; the mismatch model; the raw-ash batch. No glass has been melted or tested for this chapter.

## 17. Illustrations
- **A04-F18** Viscosity of soda-lime glass against temperature with working ranges (development/illustrations/A04/A04-F18-viscosity-vs-temperature-and-working-ranges-20261204T170000Z.svg).
- **A04-F19** Controlled cooling rate against thickness (development/illustrations/A04/A04-F19-cooling-rate-limit-vs-thickness-20261204T170000Z.svg).
- **A04-F20** Small pot furnace section, scale sketch (development/illustrations/A04/A04-F20-pot-furnace-section-20261204T170000Z.svg).
- **A04-F21** Hours for a bubble to rise 100 mm in the melt (development/illustrations/A04/A04-F21-bubble-rise-time-20261204T170000Z.svg).
All four are generated by review/calc/a04_glass_make_figures.py, XML-valid, rendered and viewed; they are monochrome, calculated, not measured, not print-proofed. F20 is a layout sketch and shows no tested design.

## 18. Sources and verification status
Consulted 2026-12-04, excerpts only: Wikipedia, "Soda–lime glass" (density 2.52 g/cm³, E 72 GPa, shear modulus 29.8 GPa, expansion 9 ppm/K, thermal conductivity 0.7–1.3 W/m/K, viscosity 10⁴ poise near 900 °C, 10⁸ near 700 °C, 10¹⁴ near 500 °C, Tg about 564–573 °C); M. Hubert, Lehigh IMI-NFG course lecture 9 "Annealing and tempering" (strain, annealing, softening and working point viscosities and relaxation times); E. H. Jenkins, Connecticut Agricultural Experiment Station Bulletin 198, "Domestic Supplies of Potash" (1917; household ash 5.99 % water-soluble potash, cord 3,250 lb, ash 0.75 %); OSHA 29 CFR 1910.133(a)(5) (shade table; no glass-furnace entry); PNNL-13994 (batch reaction study; no usable figure found for heat of fusion). Not read: SCHOTT TIE-27 (stress-optical coefficient 2.5 Brewster is recalled), ASTM C338 and C336 (fixed-point definitions are from the Lehigh lecture), any primary glass-melting source, a measured furnace efficiency, the NIOSH silica pages.
Verification level: **Draft; Source-supported at excerpt level for the quoted constants; Calculation-checked by the author** (review/calc/a04_glass_checks.py, 63 checks, 0 fails; three of the author's expected values were wrong at first and were corrected by hand arithmetic: a body-heat constant of 578 MJ typed where 520.2 is correct, a rate check that used 0.9231 where Eα/(1−ν) = 0.8308 is correct, and a sign error in a density gap; the furnace wall area was also raised from 2 to 3 m² after the figure was drawn to scale). **Not specialist-reviewed. Not physically tested. Not print-proofed.**
Assumed or unverified, in order of effect: the viscosity of a 1,100–1,200 °C melt (bracket 10–300 Pa·s only); the three-point fit outside 500–900 °C; sand and potash purities; leach recovery 80 %; ash fraction; the K₂O reading of "potash"; reaction heat; furnace wall conduction and area; clay and brick densities; the light-furnace conductivity; the charcoal heating value and yield; the 5 MPa design stress; the 1 MPa permanent-stress target; the stress-optical coefficient; the expansion of the salvaged glass; the surface tension 0.3 N/m; the beam analogue for sag (checked numerically against its own formula, not against an experiment); the eye-protection shades; the silica limit.
Open and not drafted in this increment: lead and borosilicate glass, glass blowing, window-pane casting and sheet-making, optical glass and lenses, glaze chemistry (Vol04 Ch3 Section 7.1), measured melt trials, a local alkali source survey, and a worked furnace build with bills of materials.
