# A09 Chapter 2A — Steel and cast iron: cementation, crucible, blast furnace and cupola, with the numbers that decide whether they work

Status: DRAFT. NOT SPECIALIST-REVIEWED. NOT PHYSICALLY TESTED. Develops Vol09 Ch2 Part 2 (three village-scale routes to steel and iron) and the working sheets R2 (cementation), R3 (crucible steel), R4 (small blast furnace) and R5 (cupola). The original text is unchanged in the archive. Where this chapter's arithmetic disagrees with it, the disagreement is logged as a proposed correction (C-A09-15 to C-A09-19) and the original is not edited. Every number below comes from review/calc/a09_ch2a_steel_routes_calc.py (output saved beside it). No furnace was built, no iron was melted, and no steel was made for this chapter.

Verification label: Draft; arithmetic Calculation-checked by the author only (one script run, key results hand-checked); physical constants and the carbon-diffusion constants are RECALLED textbook values, not read from a source this run (so no "Source-supported" claim is made); everything about Alberta ores, local clays, real furnace behaviour, real fuel use and real people's endurance is UNVERIFIED. Safety banner: not specialist-reviewed; molten-metal, furnace and carbon-monoxide work needs an experienced person to supervise the first runs.

Scope note: this chapter is for tools, machines, farm and workshop hardware. It deliberately covers no firearm or ordnance manufacture.

## 1. Purpose
To let a community that already has a working bloomery, charcoal, clay and a woodlot (A04) decide, before it commits months of labour and tens of tonnes of wood, which of four routes to better iron it can actually run: cementation (blister steel), crucible steel, a small blast furnace, or a cupola for castings. For each route the chapter gives the quantity that governs it (days, kilograms of fuel, cubic metres of air, people on the bellows), a method for checking the number with local test pieces, and the fallback if the route cannot be run.

## 2. Principles
1. **Steel is iron with a controlled amount of carbon.** Below about 0.1 % carbon the metal is wrought iron: soft, cannot be hardened. About 0.6–1.2 % carbon is tool steel: it hardens by quenching. About 2–4 % carbon is cast iron: it melts at a far lower temperature than steel, pours well and is brittle. All four routes are ways of putting the right amount of carbon into iron, or of melting it.
2. **Cementation is a diffusion problem, and diffusion obeys a square law.** Carbon from hot charcoal gas enters the bar's surface and creeps inward. Time to reach a given depth grows as the square of the distance. A bar twice as thick takes four times as long. A bar 50 °C hotter takes about 0.59 times as long near 1,000 °C (Section 9.1).
3. **Melting steel is a heat problem, not a recipe problem.** Steel with 1 % carbon is fully liquid only above about 1,480 °C, and a pourable melt needs another 50–100 °C. A charcoal fire reaches that only with a strong, well-fed blast, and a clay pot softens in the same range. Grey cast iron melts about 300 °C lower (about 1,150–1,250 °C). That difference of about 250–300 °C is why most communities should make castings first.
4. **A blast furnace is an air pump with a chimney on it.** Each kilogram of charcoal carbon burned to carbon monoxide at the tuyere needs about 4.5 m³ of air (at standard conditions). The air supply and its pressure set how much iron can be made, how many people or what water wheel is needed, and how big the bellows must be. Charge weights follow from the air, not the other way round.
5. **Poor ore means more slag and more fuel.** Every kilogram of rock that is not iron must be melted and carried off as slag. Ore at 35 % iron makes about 2 kg of slag per kg of iron; ore at 60 % makes 0.6 (Section 9.3). The fuel ratio in Original Part 2.3 assumes a good ore and a good furnace.
6. **Hand power is small.** A person sustains about 75 W of useful mechanical output for a work shift (ASSUMED, a common planning figure). Blast power is flow times pressure, divided by the bellows efficiency. A small blast furnace at 3 tonnes a week needs about 7–8 people on hand bellows at 10 kPa, or about 15 at 20 kPa. A water wheel is not a luxury (Section 9.4).
7. **Fuel, not ore, is usually the limit.** Charcoal is made from wood at 15–25 % by mass. One tonne of iron at 1.5 tonnes of charcoal needs 6–10 tonnes of dry wood (Section 9.3). Plan the woodlot first (A04 charcoal chapter).
8. **Carbon monoxide has no smell.** Furnace tops, tap holes, cupola charging doors and mounds all vent it. Work outdoors or under an open-sided roof, upwind, with a second person watching. See A09 Ch1A for gas testing.

## 3. Prerequisites
A working bloomery and its iron, charcoal making and measuring charcoal quality, clay and refractory testing, and forge welding (A04). Water-wheel or treadle power and bellows construction (Vol05 Ch1, with A05 for any electrical use). Coke from A09 Ch1D if coke is to be used. Ore washing, roasting and iron-content estimation from A09 Ch1E. A balance (A04 and A05 give a beam balance). A habit of weighing every charge and writing every melt in a log; without the log none of the numbers below can be improved.

## 4. Materials
- **Iron stock:** bloomery iron or wrought iron bars, forged to 6–12 mm thick and scale-cleaned; clean grey cast iron pieces; clean mild steel scrap. No oil, paint, galvanising, or sealed hollow pieces.
- **Carbon:** hardwood charcoal in lumps and as fine powder (sieved); bone, shell or wood ash in small amounts as energiser (Original: 10–15 %, unverified).
- **Clay and sand:** fireclay (test by firing a pinch at the highest heat reached), coarse grog, silica sand, graphite or charcoal flour for crucible bodies.
- **Flux:** crushed glass or lime in spoonfuls for crucible melts; limestone or shell lime for blast furnace and cupola.
- **Ore:** roasted, washed, crushed to walnut size (A09 Ch1E).
- **Fuel:** charcoal; coke if made.
- **Timber, stone, brick or rammed clay** for the furnace; leather, wood and a rope or pulley set for bellows.
- **Fibre** for luting clay (chopped straw).

## 5. Tools and how to make them
- **Beam balance.** Straight dry beam, knife-edge pivot of hardened steel, two pans. Calibrate with water: 1 litre is 1 kg. Without a balance, none of the charge recipes can be followed.
- **Crucible tongs and a skimmer.** Forge them from bars; the tong jaws must be shaped to the pot's taper (make the pot first, then shape the tongs around a spare pot). Tongs and skimmer must be preheated and bone-dry before touching metal.
- **Test bars and a bar-breaker.** A short bar clamped in a vise and a hammer; this is the working "analyser" for cementation and crucible steel (grain chart R2.3 in the Original).
- **Temperature ladder (instead of a pyrometer).** Use the colour of the glow (dull red to white) together with a ladder of things that melt: common salt melts at about 801 °C, brass about 900–940 °C, silver 962 °C, copper 1,085 °C, grey cast iron about 1,150–1,250 °C, steel about 1,400–1,500 °C (recalled handbook values, UNVERIFIED here). A pinch of salt on a clean fire-tile that liquefies tells you the tile is above about 800 °C, which is the quench temperature range for a 1 % carbon steel (Original R3.4: 780–800 °C). Dropping a copper wire into a pot that melts tells you 1,085 °C was passed.
- **Bellows.** The Original gives a 1.0 × 0.5 m board with a 0.4 m stroke (0.2 m³ per stroke). The pressure it can deliver is limited by the force on the board: 0.5 m² × 5 kPa = 2.5 kN (about 255 kg-force). A bellows for 10 kPa or more must be smaller in area (Section 9.4).
- **Tuyere.** A clay or stone nozzle of 5–8 cm bore for furnaces, 6 × 8 cm rectangular for the cupola; protect from the hottest zone with a clay wash and replace after each campaign.
- **Moulding flasks and ladles.** Wooden boxes with pins; ladles of forged sheet iron lined with clay and preheated to dull red.
- **Regulating chamber.** A wooden box or a leather bag to even out bellows pulses. A weight sized for 10 kPa on a 0.5 m² board would be 510 kg, so use a smaller board (0.1 m² needs about 100 kg) or a spring or water-column regulator.

## 6. Substitutions
| If missing | Substitute | Cost or risk |
|---|---|---|
| Graphite clay for crucibles | Fireclay with 30–40 % grog and 10–20 % charcoal flour | Shorter life; expect to lose one pot in 2–4 melts |
| Pyrometer | Colour plus the melting ladder above | Colour is judged by eye and varies with daylight; shade the work |
| Coke | Hardwood lump charcoal | Roughly 1.5 to 2 times the volume; charcoal is weaker under load, so the stack height and charge weight must be lower |
| Water wheel | 8 to 16 people on bellows in shifts, or a treadle | Not sustainable for a multi-week campaign; limits the scale to the 1 t/week furnace |
| Salvaged crucible | Fireclay-grog pot (Section 7) | Slow to make, many failures |
| High-carbon steel stock | Case-hardening of mild steel (Section 7, last-resort) | Skin only; good for wear parts, not for files |
| Borax flux | Dry sand for forge-welding, crushed glass for crucible slag | Unverified for local sand |
| Limestone | Shell lime or calcined bone | Unverified; test a small batch |

## 7. Procedure
### Standard conditions (a community with a working bloomery, a woodlot, clay, a water wheel or coke, a balance and at least six trained hands)

**Route A: Cementation (blister steel) for tool steel**
1. Choose bars 6–8 mm thick; thickness is the lever you control (time goes as thickness squared). Forge them clean and straight.
2. Pack the box: powdered charcoal floor of 3 cm, bars with 1 cm gaps, layers of charcoal between, 3–4 cm on top. Pack tight; leave a small vent and a test-bar hole (Original R2.1).
3. Dry the box and furnace slowly for the first 12 hours. The box centre lags the furnace by about 5 hours because packed charcoal conducts heat poorly (Section 9.1).
4. Hold the furnace at 950–1,050 °C. Do not exceed this; if bars weld together you ran too hot: lower the heat one colour step and lengthen the time.
5. Use the diffusion table (Section 9.1) to schedule: 8 mm bars at 1,000 °C should reach about 0.6 % at the centre after about 2.5 days and a mean of 0.8 % after about 1.6 days, by diffusion alone. At 950 °C the times are 4.9 and 3.6 days. The Original's 4–5 days at 1,000 °C is therefore a safe upper allowance, with the real time depending on how well charcoal gas reaches the bar and how well the furnace holds temperature. Draw test bar 1 at 60 % of the predicted time and test bar 2 at 100 %.
6. After cooling for 24–48 hours, open the box, break a test bar, sort and fold-weld (Original R2.4). Never weld above a bright yellow heat.
7. Plan fuel: for a 19 kg load, about 7–32 kg of charcoal per kg of steel made (Section 9.1; ASSUMED furnace losses). For one box load that is roughly 130–600 kg of charcoal, or 650–3,000 kg of dry wood. Cementation is a tool-steel process only.

**Route B: Crucible steel**
1. Make at least a dozen pots (Original R3.1). Size the pot from the charge, not the other way round: the loose volume of 2.55 kg of pieces under 3 cm is about 700–1,100 cm³, so a pot that holds 2.5 kg of charge two-thirds full must have at least about 1,400 cm³ inside (about 20 cm tall, 12 cm wide at the mouth). A 15 cm pot with 830 cm³ inside takes only about 1.3–1.9 kg of loose charge two-thirds full (Section 9.2). Top up the pot as the first pieces melt down if the charge will not fit at once.
2. Choose the cast-iron share from the target carbon: x = (C_target − C_wrought)/(C_cast − C_wrought). For 0.6 %, 0.8 %, 1.0 %, 1.2 % carbon use 16 %, 22 %, 27.5 %, 33 % cast iron (cast iron 3.5 % carbon, wrought 0.05 %; both unknown for your metal). The result is sensitive: a 3.0 to 4.0 % carbon range in the cast iron and 0.02 to 0.15 % in the wrought iron shifts a nominal 1.0 % target by about −0.17 to +0.21 % (Figure A09-F12). Burn-off during the melt lowers it further, by about 0.1 % carbon per 10 % of carbon lost. Always run a test melt and break the test ingot.
3. Preheat the empty lidded pot to bright red. Add the charge, flux and lid. Blast to yellow-white. Hold until a rod shows no lumps. A steel of 1 % carbon is fully liquid only above about 1,480 °C; pour at 1,530–1,580 °C. If the pot interior looks only orange (1,100–1,200 °C) the iron is not liquid; it is a cast-iron melt at best.
4. Lift with preheated tongs (two people). Skim. Pour in one stream into a dry, preheated ingot mould.
5. Forge from a low heat, with light blows. Anneal. Harden by the A04 heat-treatment chapter; test each batch with a test bar.
6. Plan fuel: about 1.6–4.2 kg of charcoal per kg of steel for a 3–8 % efficient pot furnace (Section 9.2; ASSUMED). A melt of 2.4 kg uses about 4–10 kg of charcoal and a pot.

**Route C: Blast furnace (for communities with a water wheel, a woodlot and six or more people)**
1. Check the air first. For a given output, air is 4.47 m³ per kg of carbon burned to CO (STP), and the Original's 1.3 kg of carbon per kg of iron gives about 5.8 m³ of air per kg of iron. A furnace making 3 t/week (17.9 kg/h) needs about 1.7 m³/min at the tuyere (Section 9.3).
2. Check the round before you build. The Original's round (30 kg charcoal, 40 kg roasted ore, 6–10 kg lime) holds 25.5 kg of carbon, which makes about 19.6 kg of iron at 1.3 kg C per kg iron. At 3 t/week the round lasts about 66 minutes, not the 20–30 minutes the Original gives. And 40 kg of ore at 35 % iron makes only 13.4 kg of iron per round (2.2 kg charcoal per kg of iron). Choose the round so that both agree: for ore of 35 % iron, about 60 kg ore per 30 kg charcoal, one round about every hour (Section 9.3, Table B). Record each round's weights and iron to find your own ratio.
3. Size the blast for the pressure: 7–20 kPa. A 10 kPa blast at 1.7 m³/min is about 280 W of air power, 570 W of shaft power at bellows efficiency 0.5; a 3 m head of water at 34 L/s supplies that (Section 9.4).
4. Dry the furnace for 14 days, warm for 3–4 days, charge in quarter-size rounds, and raise the ore ratio over days (Original R4.4). Tap every 4–8 hours. At 17.9 kg/h that is 71–143 kg per tap, easily inside a hearth 0.6 m wide holding up to about 490 kg of iron below the slag notch (Section 9.3).
5. Handle slag: ore at 35 % iron makes about 2 kg of slag per kg of iron, about 36 kg/h at 3 t/week, which the hearth must discharge by the slag notch every hour or so. Melting slag costs about 2 MJ/kg (ASSUMED): at 1.5 kg of slag per kg of iron that is about 54 MJ/h, roughly 2 kg of charcoal an hour at 100 % efficiency.
6. Refine pig iron in a finery (Original 2.3) or remelt in a cupola. A first campaign makes a poor first tap (chilled, low-carbon); do not judge the furnace by it.

**Route D: Cupola for castings**
1. Choose the size from the blast you can supply, not from the iron you want. A 45 cm cupola on 8–12 m³/min at 2–5 kPa needs 7–27 people on hand bellows (Section 9.4). A 30 cm cupola on 5 m³/min at 3 kPa needs about 7. With two treadlers at 150 W each (ASSUMED), the blast is about 3 m³/min and a 250 kg melt takes 1.8–3.6 hours.
2. Charge by the Original's table (R5.2: 25 kg iron, 8 kg charcoal, 1 kg limestone per charge). That is a thermal efficiency of about 14 %; coke at 8–10 kg of iron per kg of coke would be 38–47 %, which is at the top of what a small cupola does. Start with coke at 5:1 and move up by test heats.
3. Light the bed, blast low until the bed glows at the peepholes, charge, blast to full. Iron appears in 15–30 minutes. Tap 20–40 kg ladles with a dry, preheated ladle.
4. Drop the bottom from the side with a rope; wet nothing near iron.

### Resource-constrained conditions (charcoal only, hand-powered, no pyrometer, few people)
- Choose Route D (small cupola, 30 cm) or Route B with cast iron only (1,150–1,250 °C, far easier than 1,500 °C) to make castings; leave steel to cementation of thin bars.
- Cementation with 6 mm bars and a slightly higher hold (1,000 °C) cuts the time to about 0.9–1.5 days for 0.8–1.0 % mean carbon (Table 1). Check the test bar at 24 hours.
- Run a crucible melt with a small pot (about 1.5 kg charge) on charcoal with a double-acting bellows. The air need for the pot furnace is only about 1.5 m³/min at 5 kPa (125 W air power; about 3 people), which hand bellows can supply. The limit is reaching 1,500 °C and the pot surviving it; expect many failures.
- Use the salt, brass, copper melting ladder for temperature instead of a pyrometer.
- Do not attempt a blast furnace. The 1 t/week size (0.6 m³/min at 10 kPa, about 3 people) is the smallest furnace anywhere near hand power, and it is a skilled campaign of weeks.

### Emergency conditions (steel for a repair is needed this month)
Do not make steel. Salvage it: leaf springs, files, saw blades, axle shafts and shear blades are carbon steel. Cut, anneal, forge and re-harden (A04 heat treatment). Spark-test every piece. Case-harden a mild-steel tool by packing it in charcoal and bone in a clay-sealed tube for 2–4 hours at bright red; the skin depth after 24 hours at 1,000 °C is about 2.3 mm (Section 9.1), after 2–4 hours at 1,000 °C roughly 0.65–0.9 mm (scaling as the square root of time; less at the lower heat of a bright-red fire), which is enough for a cold chisel edge or a wear surface but not for a file. Mark what is salvage steel in the tool register so it is not mistaken for a known grade.

### Last-resort conditions (no furnace, no ore, no time)
Reforge and re-temper broken tools. Bind and lash instead of forging. Recycle every scrap of steel and iron; do not discard any. Case-harden mild-steel edges in a forge fire with charcoal and bone dust. This extends a tool's life but does not make steel.

## 8. Drawings
- **A09-F10** Cementation: mean carbon against days at 900, 950, 1,000 and 1,050 °C for an 8 mm bar (development/illustrations/A09/A09-F10-cementation-carbon-vs-days-20261206T120000Z.svg). Monochrome line styles; axes labelled; assumptions in the caption.
- **A09-F11** People needed to drive the blast for eight furnace cases (A09-F11-blast-power-in-people-20261206T120000Z.svg).
- **A09-F12** Crucible charge: cast-iron share against target carbon with the sensitivity band (A09-F12-crucible-charge-cast-iron-fraction-20261206T120000Z.svg).
- Furnace and box cross-sections are in Original R2.1 and R4.2 (text drawings) and are not redrawn here.

## 9. Measurements and formulas (with worked examples)

### 9.1 Cementation: diffusion time, thickness and temperature
Plate of thickness 2l, both faces exposed, surface carbon C_s held constant, start carbon C_0. Diffusivity (carbon in austenite): D = D₀ exp(−Q/RT), D₀ = 2.3 × 10⁻⁵ m²/s, Q = 148 kJ/mol, R = 8.314 J/mol/K, T in kelvin (recalled textbook constants). Surface carbon is approximated as the austenite solubility line interpolated between 0.77 % at 727 °C and 2.14 % at 1,147 °C (my interpolation of recalled diagram points): 1.33 % at 900 °C, 1.50 % at 950 °C, 1.66 % at 1,000 °C, 1.82 % at 1,050 °C.

Fractional approach to saturation (Fo = Dt/l²):
- Mean over thickness: 1 − Σ 8/((2n+1)²π²) · exp(−(2n+1)²π² Fo/4)
- Centre: 1 − (4/π) Σ (−1)ⁿ/(2n+1) · exp(−(2n+1)²π² Fo/4)

**Worked example.** 8 mm bar (l = 4 mm), 1,000 °C. D = 1.947 × 10⁻¹¹ m²/s. Target: centre at 0.6 % from start 0.05 %. Fraction = (0.6 − 0.05)/(1.66 − 0.05) = 0.342; solving the centre series gives Fo = 0.267; t = Fo × l²/D = 0.267 × 1.6 × 10⁻⁵ / 1.947 × 10⁻¹¹ = 2.19 × 10⁵ s = 2.53 days.

Table 1. Days at temperature, diffusion only, for the centre of the bar to reach 0.6 % and the mean to reach 0.8 % and 1.0 % (script section 1):

| Bar | T | Centre 0.6 % | Mean 0.8 % | Mean 1.0 % |
|---|---|---|---|---|
| 6 mm | 900 °C | 5.7 | 4.8 | 8.1 |
| 6 mm | 950 °C | 2.8 | 2.0 | 3.3 |
| 6 mm | 1,000 °C | 1.4 | 0.9 | 1.5 |
| 6 mm | 1,050 °C | 0.8 | 0.4 | 0.7 |
| 8 mm | 900 °C | 10.2 | 8.5 | 14.4 |
| 8 mm | 950 °C | 4.9 | 3.6 | 5.9 |
| 8 mm | 1,000 °C | 2.5 | 1.6 | 2.6 |
| 8 mm | 1,050 °C | 1.4 | 0.8 | 1.3 |
| 12 mm | 950 °C | 11.0 | 8.0 | 13.2 |
| 12 mm | 1,000 °C | 5.7 | 3.7 | 5.9 |
| 12 mm | 1,050 °C | 3.1 | 1.8 | 2.9 |

Check against the Original's rule of thumb (8 mm, about 1,000 °C: 0.3 % at 24 h skin, 0.6–0.8 % through the core at 4–5 days, about 1 % at 6–8 days): the diffusion limit gives the centre at 0.6 % after 2.5 days and a mean of 1.0 % after 2.6 days at the interpolated surface value, so the Original's times are about twice the diffusion limit. That margin is plausible for a real box: charcoal gas supply to the surface is slower than the ideal, the box centre lags the furnace by about 5 hours, a real furnace swings in temperature, and wrought iron contains slag stringers. The surface depth reaching 0.4 % carbon is 2.3 mm after 24 hours and 3.2 mm after 48 hours at 1,000 °C (semi-infinite solid, assumes constant surface carbon), so "skin only" after the first day is right for an 8 mm bar.

Temperature rule. D(1,050)/D(1,000) = 1.70, so +50 °C shortens the time by a factor 0.59, not 0.5. Between 900 and 950 °C the factor is 0.54. The Original's "about half" is fair near 900–950 °C and slightly generous above. The 6 mm bar saves (1 − (6/8)²) = 44 %, about 2 days of 4.5. The Original's "a day or two" is right.

Caveat: the model assumes the whole bar is austenite. Pure iron changes from ferrite to austenite near 912 °C; carburising lowers the temperature at which this happens, but the 900 °C row is at the edge of the model and should be used only as an order-of-magnitude guide.

Box warm-up. Charcoal powder is an insulator. With thermal conductivity 0.1 W/m/K, bulk density 250 kg/m³, specific heat 1.0 kJ/kg/K (ASSUMED), α = 4.0 × 10⁻⁷ m²/s; for the centre of a 15 cm wide box (half-width 7.5 cm) to reach 95 % of a step in furnace temperature, Fo = 1.31 and t = Fo L²/α = 1.31 × 0.075² / 4.0 × 10⁻⁷ = 18,400 s = 5.1 hours. This matches the Original's 24-hour approach (R2.2).

Fuel. Heat to bring the 19 kg of bars to 1,000 °C is 12 MJ (0.4 kg of charcoal); the bars absorb about 161 g of carbon. The real cost is the furnace walls holding 1,000 °C for six days. With wall conduction q = kΔT/L for three assumed cases (k 0.5–1.0 W/m/K, thickness 0.25–0.35 m, area 2.5–4.0 m²) the loss is 3.5–15.7 kW, or 1.8–8.1 GJ over a six-day hold. Burning charcoal at 29 MJ/kg (recalled), with the flue gas leaving at furnace temperature, only 46 % of the fuel's heat is usable at 20 % excess air and 13 % at 100 % excess air. The result is 135–606 kg of charcoal for the hold at 20 % excess air, which is 7–32 kg of charcoal per kg of a 19 kg load; at 100 % excess air it is 25–112 kg/kg. Use these only as an order of magnitude: furnace insulation, damper control and load size dominate. Larger loads give less fuel per kilogram. This supports the Original's remark that cementation uses "a lot of charcoal for little product" and means the process should be reserved for tool steel (files, taps, cutters, springs), not general stock.

### 9.2 Crucible steel: charge carbon, pot size, melting energy
Cast-iron fraction: x = (C_t − C_w)/(C_c − C_w).

| Target C | 0.4 % | 0.6 % | 0.8 % | 1.0 % | 1.2 % | 1.5 % |
|---|---|---|---|---|---|---|
| Cast iron share | 10.1 % | 15.9 % | 21.7 % | 27.5 % | 33.3 % | 42.0 % |

(C_c = 3.5 %, C_w = 0.05 %.) The Original's 27 : 73 mix gives 0.98 %, its worked batch (0.7 kg cast iron, 1.8 kg wrought) 1.02 %, and its 1 : 5 spring mix 0.62 %. These are arithmetically right. The inputs are not known: cast iron 3.0–4.0 % and wrought iron 0.02–0.15 % move the batch between 0.85 % and 1.23 % (Figure A09-F12). Carbon lost during the melt lowers the result by about 0.1 % per 10 % carbon lost; the pot's own graphite may add carbon. Treat the recipe as a starting point for a test melt.

Liquidus approximation (my linear fit to recalled Fe–C diagram points, C up to 1.5 %): T_liq ≈ 1,538 − 55 C. That gives 1,532 °C at 0.1 % C, 1,505 °C at 0.6 %, 1,483 °C at 1.0 % and 1,456 °C at 1.5 %. A pourable melt needs 50–100 °C above the liquidus: 1,530–1,580 °C at 1 % carbon. The Original's "about 1,450–1,500 °C" is the lower end of this range.

Pot sizing. Loose charge volume = mass/(7.8 g/cm³ × packing); packing 0.30–0.45 for pieces under 3 cm (ASSUMED). For 2.55 kg that is 726–1,090 cm³. The molten volume of 2.4 kg is only 348 cm³. A truncated cone pot of inside depth 13 cm and radii 5.0 and 4.0 cm has 830 cm³ inside; two-thirds full holds 1.3–1.9 kg of loose charge, not 2.55 kg. A pot of inside depth 17 cm and radii 6.0 and 4.5 cm has 1,482 cm³; two-thirds full holds 2.3–3.5 kg, enough. The second pot, with 2 cm walls, weighs about 3.2 kg fired (1.9 g/cm³ ASSUMED). So the Original's "tapered pot 15–20 cm tall, hold capacity 2–5 kg" is internally consistent only for the taller pots; the 15 cm pot holds about 1.5 kg.

Melting energy. Steel 2.4 kg from 20 to 1,550 °C at 0.75 kJ/kg/K mean plus 0.27 MJ/kg latent heat: 3.4 MJ. The 3.2 kg pot to 1,550 °C at 1.1 kJ/kg/K: 5.3 MJ. Total 8.7 MJ. At furnace efficiencies of 3 %, 5 % and 8 % (ASSUMED; a pit furnace with a hot flue is a poor heat exchanger) the charcoal is 10.0, 6.0 and 3.8 kg per melt, or 4.2, 2.5 and 1.6 kg per kg of steel. Divided by a 20 % charcoal yield that is 8–21 kg of dry wood per kg of steel. The pot costs more heat than the steel.

### 9.3 Blast furnace: air, round balance, slag, hearth, wood
Air per kg of carbon: to CO, 0.5 × (1/0.012 mol) × 0.0224 m³/mol / 0.209 = 4.47 m³ (STP); to CO₂ 8.93 m³.

**Worked example (air).** 3 t/week = 3,000/168 = 17.9 kg/h. Carbon at 1.3 kg per kg iron: 23.2 kg/h. Air: 23.2 × 4.47 = 104 m³/h = 1.73 m³/min. This confirms the Original's table: 1 t/week 0.58 m³/min, 3 t/week 1.73, 17 t/week 9.8 (the Original says 9).

Round balance (Table B). Iron per round = ore mass × Fe fraction × 0.90 recovery / 0.94 (pig iron 94 % Fe; both ASSUMED).

| Roasted-ore Fe | Iron per 40 kg ore | Charcoal per kg iron (30 kg round) | Round interval for 17.9 kg/h | t/week if round every 25 min |
|---|---|---|---|---|
| 30 % | 11.5 kg | 2.6 kg | 39 min | about 4.6 |
| 35 % | 13.4 kg | 2.2 kg | 45 min | about 5.4 |
| 40 % | 15.3 kg | 2.0 kg | 51 min | about 6.2 |
| 50 % | 19.1 kg | 1.6 kg | 64 min | about 7.7 |
| 60 % | 23.0 kg | 1.3 kg | 77 min | about 9.3 |

(The last column assumes a round every 25 minutes, the midpoint of the Original's 20–30: 2.4 rounds an hour.) To hold 1.5 kg of charcoal per kg of iron (20 kg of iron per 30 kg charcoal), the ore needed per round is 70, 60, 52, 42 or 35 kg for ore at 30, 35, 40, 50, 60 % iron. The Original's round and its interval cannot both be right for a 3 t/week furnace unless the ore is rich; see C-A09-15. Air for one round (to CO) is 25.5 kg × 4.47 = 114 m³; a round every 25 minutes would need 4.6 m³/min, a round every 66 minutes 1.7 m³/min.

Slag. Slag mass per round = gangue (ore × (1 − Fe/0.699)) + CaO from the flux (8 kg limestone = 4.5 kg CaO) + charcoal ash (3 %: 0.9 kg) + unreduced iron oxide (the lost 10 % of iron as Fe₂O₃). For 40 kg of ore: at 35 % iron 27 kg of slag (2.0 kg per kg of iron); at 50 % 20 kg (1.0); at 60 % 14 kg (0.6). At 3 t/week and 1.5 kg of slag per kg of iron, melting it takes about 54 MJ/h at 2 MJ/kg (ASSUMED). Calcining 8 kg of limestone takes 14 MJ per round, about 1.6 % of the round's 870 MJ of charcoal heat. Slag and flux are therefore small fuel items; the main cost is carbon for reduction and for heating.

Hearth. A hearth 0.6 m round with 0.25 m of iron below the slag notch holds 71 L, 488 kg of iron at 6.9 g/cm³. Tapping every 4 or 8 hours at 17.9 kg/h gives 71 or 143 kg per tap.

Wood. Charcoal per tonne of iron 1.0, 1.5, 3.0 t. Dry wood at a 15–25 % charcoal yield: 4–7 t, 6–10 t, 12–20 t per tonne of iron. The Original's "5 to 15 tonnes of dry wood" matches the middle but understates the top: 3 t of charcoal needs up to 20 t (C-A09-17). Woodlot (yield ASSUMED, 60 t of dry wood per hectare from a 20-year coppice stand): a 12-week campaign at 3 t/week (36 t of iron, 54 t of charcoal at 1.5 t/t, 270 t of wood) clears 4.5 ha and a year at 3 t/week clears 19.5 ha, which on a 20-year rotation needs about 390 ha of woodlot. A year at 1 t/week needs about 130 ha. This is the true size of the decision.

### 9.4 Blast power: how many people, what water wheel, what bellows
Air power P_air = Q × ΔP. Shaft power = P_air/η, with η = 0.5 for a leather bellows including leaks (ASSUMED). People = shaft power/75 W (ASSUMED sustained mechanical output).

| Case | Q (m³/min) | ΔP (kPa) | Air power | Shaft power | People |
|---|---|---|---|---|---|
| Blast furnace 1 t/week | 0.6 | 10 | 100 W | 200 W | 2.7 |
| Crucible pot furnace | 1.5 | 5 | 125 W | 250 W | 3.3 |
| Cupola 30 cm | 5.0 | 3 | 250 W | 500 W | 6.7 |
| Cupola 45 cm (low) | 8.0 | 2 | 267 W | 533 W | 7.1 |
| Blast furnace 3 t/week | 1.7 | 10 | 283 W | 567 W | 7.6 |
| Blast furnace 3 t/week | 1.7 | 20 | 567 W | 1,133 W | 15.1 |
| Cupola 45 cm (high) | 12.0 | 5 | 1,000 W | 2,000 W | 26.7 |
| Blast furnace 17 t/week | 9.0 | 15 | 2,250 W | 4,500 W | 60.0 |

Water wheel for 500 W of shaft power at overall efficiency 0.5 needs 1 kW of hydraulic power: Q = P/(ρ g H) = 1,000/(1,000 × 9.81 × H): 51 L/s at 2 m head, 34 L/s at 3 m, 20 L/s at 5 m.

**Worked example (bellows size).** The Original's 1.0 × 0.5 × 0.4 m bellows displaces 0.2 m³ a stroke. At volumetric efficiency 0.5 it delivers 0.1 m³ a stroke, so 10 m³/min needs 100 strokes a minute (1.7 a second) and 1.7 m³/min needs 17 a minute. The force on its 0.5 m² board is ΔP × A: 1.0 kN at 2 kPa, 2.5 kN at 5 kPa, 5.0 kN at 10 kPa, 10 kN at 20 kPa (102, 255, 510 and 1,019 kg-force). A person pushes a lever with perhaps 300–400 N; a lever arm of 10:1 or a water-wheel crank is needed above about 2 kPa. A regulating weight on the same board would need 510 kg at 10 kPa; a board of 0.1 m² needs 102 kg. For furnace pressures use small, tall bellows, or two cylinder-and-piston blowers (Vol05 Ch1).

### 9.5 Cupola: charge energy and blast
Heat to bring cast iron from 20 to 1,450 °C: 0.75 kJ/kg/K × 1,430 K + 0.25 MJ/kg latent = 1.32 MJ/kg (ASSUMED values). 25 kg: 33.1 MJ. 8 kg of charcoal at 29 MJ/kg: 232 MJ. Thermal efficiency 14 %. For coke at 28 MJ/kg: iron:coke 4, 6, 8, 10 gives 19 %, 28 %, 38 %, 47 %. The Original's 8–10:1 for coke is at the very top of what a cupola achieves, so begin with 5:1.

Air per charge: 6.8 kg of carbon needs 30 m³ (to CO) to 61 m³ (to CO₂) at STP. At 8–12 m³/min one charge lasts about 2.7–8.2 minutes, so ten charges (250 kg) melt in about 33–65 minutes at 10 m³/min. That is consistent with the Original's blast number; the problem is power (Section 9.4). With two treadlers at 150 W each (ASSUMED) at 3 kPa the blast is 3 m³/min and the same 250 kg takes 109–218 minutes. The cupola area is 0.159 m². Three tuyeres of 6 × 8 cm total 0.0144 m², and 10 m³/min through them is 11.6 m/s. The bed of charcoal 0.5–0.6 m above the tuyeres at bulk density 180–250 kg/m³ is 14–24 kg, so the Original's 20–25 kg needs the dense end.

## 10. Inspection and tests
- **Break test every bar and every ingot.** Fine, even, silvery grain right to the core and no fibres = steel; coarse bright crystals = too much carbon or overheated; fibrous = still iron (Original R2.3).
- **Spark test and hardness check** (file bite) on each batch; record against the batch weights and temperatures.
- **Melt log** for every pot (Original R3.3), **round log** for every furnace round with weights in and iron out, **bellows log** (strokes per minute).
- **Weigh iron out per round for the first ten rounds.** This replaces the assumed recovery (0.90) and pig iron composition (94 % Fe) and fixes the real round interval.
- **Temperature ladder** (Section 5) at the start of every heat.
- **Furnace and pot condition:** record cracks, lining loss, tuyere wear.

## 11. Failure modes
| Failure | Cause | Result | Control |
|---|---|---|---|
| Moisture in the pot, mould or furnace | Damp charge or lining | Steam explosion, metal thrown | Bake everything; dry the furnace 14 days |
| Box leak | Cracked luting | Bars scale, no carbon | Re-lute; test-bar hole; vent plug |
| Bars weld together | Too hot | Lost load | Hold lower; use thinner bars longer |
| Over-cemented bars | Too long or too hot | Brittle, glassy | Dilute by folding with soft iron |
| Pot cracks | Heated too fast | Spilled melt | Slow preheat; spare pots |
| Pasty pot | Not hot enough | Lumps of unmelted iron | More blast; coke; check tuyere |
| Charge not fitting | Pot too small (Section 9.2) | Partial melt | Top up; use larger pot |
| Furnace hangs | Fines in the charge | Stack stops | Reduce blast; poke from top |
| Chilled hearth | Too much ore for the fuel | Cold iron and pasty slag | Charge less ore (Section 9.3) |
| Blast too weak | Not enough people or power | Low melt rate, cold iron | Smaller furnace; water wheel |
| Cupola low melt temperature | Blast too weak | Iron freezes in ladle | Shorter charges; more blast |
| Carbon monoxide poisoning | Furnace top and tap hole | Unconsciousness without smell | Outdoors; second person watching |

## 12. Troubleshooting
| Symptom | Likely cause | Response |
|---|---|---|
| Test bar grey and fibrous after 4 days | Box leak or cold hold | Check seal; raise heat by one colour |
| Steel from pot fibrous and dull | Too little carbon or never fully liquid | Raise cast-iron share by 3–5 points; hotter and longer |
| Ingot has white lumps | Too much cast iron or too little time | Reduce cast iron share; hold longer |
| Slag dark and iron-rich | Too much ore for the fuel | Reduce ore per round |
| Slag stiff white lumps | Too much lime | Reduce flux |
| Iron cold at tap | Low blast or low charcoal | Check bellows rate and force; add charcoal |
| Cupola iron freezes | Blast low, charge too heavy | Smaller charges; check tuyeres |

## 13. Maintenance
Reline furnaces after each campaign. Replace tuyeres and bellows leathers (grease with tallow). Check the lining before every cupola heat and patch while warm. Dry all moulds and ladles. Keep crucibles in a dry place and discard cracked ones. Keep logs; retire recipes that fail twice.

## 14. Resource use
Wood and charcoal dominate: 6–10 t of dry wood per tonne of iron in a good furnace, 8–21 kg per kg of crucible steel, 35–160 kg per kg of cementation steel (7–32 kg charcoal × 5 kg wood). Labour: a blast furnace campaign is about 6 people for weeks plus a charcoal crew; a cementation load is one or two attendants for a week; a crucible melt takes four hands for a day. Water: a wheel with about 34 L/s at 3 m head. Clay: pots and linings. All figures use ASSUMED inputs where marked.

## 15. Environmental limits and context
Central Alberta winters: frozen ground and ice in a furnace foundation cause steam explosions in spring; build on a drained dry-stone foundation (Original R4.2) and dry through the thaw. Water wheels freeze: keep the channel running or plan a stone shelter. Wood supply is limited by the boreal and parkland coppice growth rate (3 t/ha/yr ASSUMED); the woodlot, not the ore, limits the output. Smoke and slag heaps need a downwind, runoff-safe site. Coal and bog or siderite ironstone in the region are local sources for coke and ore, unverified here (see A09 Ch1D and Ch1E).

## 16. Risks
Molten metal and steam are the leading hazard: protective clothing, dry tools, a clear 3 m pouring zone. Carbon monoxide at furnace tops, tap holes and cupola doors. Silica dust from sand, clay and lining work: wet methods, mask. Lifting heavy castings and pots: use levers and tackle. A furnace dried too fast cracks and fails. A blown or burst bellows or cylinder injures. No procedure here is specialist-reviewed or tested; a first campaign must be supervised by an experienced iron worker if one can be found.

## 17. Cross-references
A04 (bloomery, charcoal, clay, heat treatment, forge welding); A09 Ch1A (gas testing), Ch1D (coal and coke), Ch1E (ore preparation and sulphur); Vol05 Ch1 (water power, bellows, blowing cylinders); A05 (electrical use of the iron); the Original Vol09 Ch2 Parts 2–3, R2–R6; later chapters in this volume (A09 Ch2B: threads, gauges, lathe building, and Ch2C: quality control) are not yet written and nothing in this chapter depends on them.

## 18. Sources and verification status
- Original Vol09 Ch2 Parts 2.1–2.3, R2, R3, R4, R5 (archive copy), read 2026-12-06.
- Carbon-diffusion constants, the Fe–C diagram points, specific heats, latent heats, charcoal heating value 29 MJ/kg, the melting-point ladder, and the 0.209 oxygen fraction of air are recalled standard values. No outside page was fetched this run. They are therefore not labelled Source-supported.
- Furnace wall conduction, flue loss, human power (75 W), bellows efficiency (0.5), furnace efficiency (3–8 %), recovery (0.90), pig iron content (94 % Fe), slag heat (2 MJ/kg), packing fractions, woodlot yield and charcoal bulk density are ASSUMED. They are the numbers most in need of local measurement.
- Not checked: any real furnace, pot, charge, ore, fuel or bellows; Alberta coppice yield; sustained human power; a second-person re-run of the script; specialist review of the molten-metal and furnace procedures.

Verification label: **Draft**. Calculation-checked by the author only (one script run; hand-checked: 0.267 × 1.6 × 10⁻⁵ / 1.947 × 10⁻¹¹ = 2.19 × 10⁵ s = 2.53 d; 0.27 × 3.5 + 0.73 × 0.05 = 0.98 %; 17.9 × 1.3 × 4.47 = 104 m³/h; 567 W / 75 W = 7.6; 8/0.1 × 0.178 = 14.2 MJ). Not specialist-reviewed. Not physically tested.

Proposed corrections (additive, in registers/CORRECTION-REGISTER.md): C-A09-15 (R4.5 round weights and interval inconsistent with 3 t/week), C-A09-16 (R5.1 cupola blast 8–12 m³/min at 2–5 kPa needs 7–27 people; bellows board force), C-A09-17 (Part 2.3 wood range 5–15 t understates 20 t), C-A09-18 (pot size versus charge), C-A09-19 (cementation: add the diffusion table beside the rule of thumb; temperature factor 0.59 per 50 °C). None edits the original.
