# B08 Chapter 3: Water, the heat budget of a working person, shade and the solar still

Volume B08 Desert and semi-arid. Chapter status: complete draft, written 2026-12-05 by task T2. Not specialist-reviewed (no physician, physiologist or engineer has read it), not field-tested, not checked by anyone who has worked a desert summer. Folded from development/B08/B08-ch1-20261203T193500Z (dated 2026-12-03). Arithmetic in the tables and examples was run in `review/calc/B08_desert_water_calc.py` and re-run on 2026-12-05 with identical output; the extra examples F and G were computed in a one-off check in this run. `[UNVERIFIED]` means the number or rule was not checked against a source in this run, or comes from a draft that marked it unverified. Physical constants (latent heat of water) are standard-table values entered from knowledge. Every physiological figure is a planning input, not a measurement. Section 17 lists every unverified item, safety-critical first.

## Purpose and when to use this chapter

Use this chapter when water is the first limit on your life: you are in hot desert or dry steppe, or in the dry southern Alberta (Palliser) belt in a hot spell, and you have to decide how much water people need, when they work, what they wear, where they rest, and whether a solar still is worth building. It lets a reader with a notebook, a bathroom-type scale and the tables below:

1. estimate the water a person or group needs per day at rest and at work;
2. see how much shade, clothing and timing of work cut that need;
3. plan carried and stored water, and the distance it allows;
4. judge honestly what a solar still can produce, and when it is not worth building;
5. recognise dehydration and heat illness early enough to act.

The one idea: in hot dry country the body can only get rid of heat by evaporating sweat once the air is as warm as the skin, and sweat is water you have to carry. Every saving here (shade, timing, clothes, rest) is a saving of water. Chapter 2 holds the first-hours action list; this chapter is the arithmetic behind it. Chapter 4 is about getting more water out of the ground and the rain.

## 1. Safety warnings (read first)

1. **Heat stroke kills within an hour or two and is an emergency.** A person who is confused, acting strangely, collapses, stops sweating or is hot to the touch with a fast pulse has heat stroke until proved otherwise. Do not wait. Move them to shade, strip outer clothing, and cool the whole body at once with water, wet cloth and fanning (section 12). Cooling first, transport second. See A01 ch 8 (heat illness) and A03 ch 4. No drinking if they are not awake and able to swallow.
2. **Thirst is a late and unreliable signal, and in dry air you will not feel wet.** Sweat evaporates as fast as it forms; a person can lose litres without damp clothes. Drink on a schedule and weigh people (section 9); do not drink "when thirsty" only.
3. **Do not ration water by sitting in the sun with it in the container.** The water in your body does more for you than the water in the can. Common survival teaching is: reduce sweat (shade, rest, clothing), drink what you need, do not hoard. `[UNVERIFIED here]`.
4. **Do not work in the middle of the day.** Hard work between about 11:00 and 16:00 solar time costs the most water for the least safe output and brings heat stroke closest. Work at dawn and dusk; rest in shade (section 8). The timing is a starting rule `[UNVERIFIED]`; adjust it by your own temperature log.
5. **Too much plain water can also harm.** Drinking several litres of plain water in a short time after heavy sweating, with no salt or food, can dilute body salts and cause headache, confusion, vomiting and fits. Drink steadily, and take salt with food or use the rehydration mixture in A03 ch 4. Doses are in A03 ch 6 and are not repeated here.
6. **Never drink urine, blood, seawater or unknown liquids to "stretch" water.** Cactus and plant sap, alcohol and untested fluids are not validated and several are harmful. This chapter does not recommend any of them.
7. **Do not walk out of a vehicle or camp without a decision.** If you are stranded, the default is to stay in shade near the vehicle or known landmark and signal (ch 2, ch 8). A walk to water is a proportionality decision (section 10, Example C): compare the days of water you hold with the days the walk needs. Leave a written note first.
8. **Digging in the heat costs water.** A stranded party that digs a pit in the sun can lose more water in sweat than the pit yields (section 11, Example F). Do not dig a still or a well in the heat of the day, and never enter a deep shaft: read chapter 4 first.
9. **All collected water is suspect until treated.** Still water is clean of most things but not all (it does not remove every volatile contaminant, `[UNVERIFIED]`). Treat everything as in A01 ch 3.
10. **Nights can be near freezing in cold and high desert and in southern Alberta.** A person who sweated by day and is wet or thinly dressed at night can become cold-injured. Keep dry layers; see A01 ch 4 and ch 8, and chapter 5 of this volume.
11. **Local knowledge comes first.** People who have lived here through many summers know where shade, water and cooler air are, and when to move. Where their practice and this chapter differ, prefer theirs and record the difference in your log.

## 2. Prerequisites and cross-references

Reading a scale and a thermometer; arithmetic with the tables (no exponents are needed); A07 ch 4 if you have no ruler or standard length.

- This volume: ch 1 (field signs, the year); ch 2 immediate response; ch 4 wells, cisterns and rock catchment (where more water comes from); ch 5 shelter, shade and cooling; ch 6 dryland farming (salinity of water); ch 8 dust, flash floods and travel; ch 12 printable cards and the log form (section 15 here is printed there).
- A01 ch 2 (water), ch 3 (safe water and sanitation), ch 4 (shelter and clothing), ch 8 (first aid: cold, heat, illness). A03 ch 4 (sick-room and rehydration), ch 6 (medicines and doses). A05 ch 1 (water survey, runoff after rain). A06 library v06 c4 (wells and irrigation; see chapter 4). A07 ch 1 (fair tests), ch 4 (units), ch 7 (heat and fluids), ch 10 (weather and calendar).
- Other B volumes: B06 ch 3 (the plan names it for rain and dew collection; not re-read in this run) and B05 for the dry-summer neighbour. C08 for warming and desertification (drought lasting years).

## 3. Materials and tools, with substitutes and how to make them

| Item | Purpose | Standard | Substitute | How to make it |
|---|---|---|---|---|
| Water containers of known volume | Know what you hold | Marked jerrycan or tank, lid, in shade | Clay jar, skin bag, gourd; mark by pouring in measured volumes | Pour in one litre at a time, notch the stick or scratch the inside |
| Stick gauge | Level in tanks and jars | Straight dry stick | Knotted cord with a weight | Notch at each added litre. Accuracy needs straight vertical sides; read twice |
| Scale | Weigh people before and after work | Bathroom scale, 0.1 to 0.5 kg | Plank beam balance with known masses (A07 ch 4) | Balance a plank on a fulcrum; weigh in light clothes at the same hours |
| Thermometer | Log temperature | Alcohol or mercury thermometer, in shade | Time of day and a hand-test only, noted as such | Keep it in shade, out of wind, 1.5 m above ground |
| Shade structure | Cut sun load | Poles with two layers of cloth | Branches, thatch, woven mat, tarpaulin, vehicle in shadow | Two layers of loosely woven cloth at least 30 cm apart, sides open on the windward side; frame from poles (A06) |
| Clothing | Reduce sun load and keep sweat useful | Loose, long, light-coloured, breathable cloth and head cover | Any pale cotton or wool wrap, a headcloth, a wide-brim hat of woven palm or reed | Wrap loosely, covering arms, legs and neck, with air under the cloth |
| Dew-point check | Test if dew is worth collecting | Cold glass or polished can in evening air | A clean metal can filled with cool water | See section 11.4 |
| Still sheet | Condensing surface | Clear film or glass | Salvage glass pane, sloped (A09 ch 1 for salvage hazards); or skip the still | Section 11 |
| Log book | Records | Notebook, pencil | Charcoal on smoothed board or plastered wall | Rule the columns of section 15 |

Water is mass. One litre is about 0.998 kg at 20 °C, so 20 L is about 20 kg. Carriage, not supply alone, limits how far a party can go.

## 4. Region-specific data

### 4.1 What the heat does to the water budget

Heat produced by the body (metabolism, less any useful external work) plus heat gained from sun and hot air must leave. When the air and surroundings are cooler than skin, most of it leaves dry, by radiation and convection. When they are as hot as skin or hotter, only evaporation works. Each kilogram of sweat that evaporates from skin removes about 2.42 MJ (latent heat of vaporisation near 34 °C, standard-table value).

**Sweat needed (hot upper bound):**

Sweat (L/h) = Q × 3600 / (2.42×10^6 × e)

where Q is the net heat to be lost by evaporation in watts and e is the fraction of sweat that actually evaporates. Sweat that drips off cools nothing. e is about 1.0 in very dry moving air, lower in humid air or under heavy clothing; use 0.6 to 1.0, and 0.8 for planning `[UNVERIFIED]`. This is a cap-style estimate: it assumes no dry heat loss, so cool nights need less.

Planning net heat by class `[UNVERIFIED]`: rest 100 W; light work 250 W; moderate 400 W; heavy 500 W. Real values depend on body size, load and ground.

### 4.2 Tables (from `B08_desert_water_calc.py`, re-run 2026-12-05)

**Table 1. Sweat needed, L/h.**

| Q (W) | e = 1.0 | e = 0.8 | e = 0.6 |
|---|---|---|---|
| 100 | 0.15 | 0.19 | 0.25 |
| 200 | 0.30 | 0.37 | 0.50 |
| 300 | 0.45 | 0.56 | 0.74 |
| 400 | 0.60 | 0.74 | 0.99 |
| 500 | 0.74 | 0.93 | 1.24 |
| 600 | 0.89 | 1.12 | 1.49 |

**Table 2. Sun load and its water cost.** Absorbed power = A_eff × G × (1 − a), with A_eff the sun-facing area of a standing adult (about 0.25 m², 0.35 m² as a high-exposure case), G sun power at the ground (800 to 1000 W/m² on a clear noon) and a the cloth's reflectance (about 0.6 for white, 0.3 for darker cloth). All three are `[UNVERIFIED]`.

| A_eff (m²) | G (W/m²) | a | Absorbed W | L/h at e = 0.8 | L per 8 h |
|---|---|---|---|---|---|
| 0.25 | 800 | 0.6 (white) | 80 | 0.15 | 1.19 |
| 0.25 | 800 | 0.3 (dark) | 140 | 0.26 | 2.08 |
| 0.35 | 1000 | 0.3 (dark) | 245 | 0.46 | 3.64 |

**Table 3. 24-hour water need, litres** (hot upper bound, e = 0.8; the remaining hours are at rest, 100 W). Sun loads from Table 2 are not yet added; add them for the hours worked in sun.

| Work class | 4 h work | 8 h work |
|---|---|---|
| Light, 250 W | 5.58 | 6.69 |
| Moderate, 400 W | 6.69 | 8.93 |
| Heavy, 500 W | 7.44 | 10.41 |

Table 3 counts sweat only. Add drinking water for cooking, washing and animals separately, and a margin of 20 to 25 % (a planning rule, not derived).

**Table 5. Body-mass loss, kg, for 2, 3 and 5 % of body mass.**

| Mass (kg) | 2 % | 3 % | 5 % |
|---|---|---|---|
| 50 | 1.0 | 1.5 | 2.5 |
| 60 | 1.2 | 1.8 | 3.0 |
| 70 | 1.4 | 2.1 | 3.5 |
| 80 | 1.6 | 2.4 | 4.0 |
| 90 | 1.8 | 2.7 | 4.5 |

**Table 6. Stored water in days.**

| Litres held | Need (L/person/day) | Days |
|---|---|---|
| 20 | 4 | 5.0 |
| 20 | 6 | 3.3 |
| 40 | 6 | 6.7 |
| 60 | 8 | 7.5 |

(Table numbers 4 and 4b are in section 11 with the still.)

Loss of about 2 % of body mass is widely quoted as the point where work capacity falls `[UNVERIFIED here]`; the precaution rule below is proposed in this chapter, not taken from a source.

## 5. Four operating conditions

- **Standard (settlement or base camp).** Marked and covered water containers in shade, a scale, a thermometer, a shade structure, the log form (section 15), and a weekly check. Water is planned by section 6.
- **Resource-constrained.** No scale: use urine colour (dark and small amounts) and the body-mass proxies only as warnings, not measurements. Keep containers marked with stick gauges. Work at dawn and dusk, rest in shade 11:00 to 16:00 solar time `[UNVERIFIED]`, adjusted by the local temperature log.
- **Emergency (stranded, little water).** Cut sweat before anything else: shade, rest in the cooler hours, no unnecessary walking, drink the water you have rather than keeping it in the container, signal, and stay near vehicle or landmark unless a nearer water is certainly known. Chapter 2 has the action list.
- **Last resort.** The decision to walk to water follows section 10 Example C. Walk only in the cooler hours and leave a written note with direction, time and number of people. Any untested improvisation is not validated.

## 6. Steps: planning a day's water

1. Choose person classes: rest (about 100 W), light work (about 250 W), moderate (about 400 W), heavy (about 500 W).
2. For each class read L/h from Table 1 (use e = 0.8 unless you have measured better).
3. Add hours: working hours × work L/h + remaining hours × rest L/h. Table 3 does this for 24 h.
4. Add sun load from Table 2 for hours worked in sun; subtract it if there is real shade for the working hours.
5. Add cooking, washing and animal needs separately, then a margin of 20 to 25 %.
6. Multiply by people and days, then convert to mass: litres × 0.998 kg.

## 7. Shade, clothing and timing

Direct sun on a standing person is a heater of 80 to 245 W (Table 2). Rules that follow from the heat balance:

1. **Clothing.** Loose, long, light-coloured, breathable clothing and a head cover save more water than bare skin in sun, because the cloth shades the skin without trapping sweat. Dark tight cloth, and heavy layers, lower e and cost water.
2. **Shade.** A roof with an air gap (two layers of loosely woven cloth 30 cm or more apart, windward side open) cuts the load. Rest in it. Shade beside a sunlit wall that radiates heat is poor; a thick wall in shade or a dug-in space is better (ch 5).
3. **Ground.** Sleep and rest off hot ground in cooler air where you can. Sand in the sun can be much hotter than air `[UNVERIFIED]`.
4. **Timing.** Hard work between about 05:00 and 10:00, and again after about 17:00, adjusted to measured temperature. In the late hot season, move the work earlier and the rest longer.
5. **Wind.** Moving dry air helps evaporation; sheltering inside a closed, still hot hut does not. Open the sides of shade, close doors against hot wind in the day and open them at night (ch 5).
6. **Humid heat.** Near a coast or irrigation, humid air stops sweat evaporating and the arithmetic fails: the numbers in Table 1 with e well below 0.6 apply, and heat stroke can occur at lower air temperatures. Treat these places as more dangerous than the tables suggest `[UNVERIFIED]`.

## 8. A day plan (worked schedule)

A working adult, with moderate work 05:00 to 10:00 (5 h at 400 W), light work 17:00 to 19:00 (2 h at 250 W), and rest or sleep for the remaining 17 h at 100 W, all at e = 0.8:

- morning: 5 × 0.74 = 3.72 L;
- evening: 2 × 0.46 = 0.93 L (250 W is 0.465 L/h in the exact calculation);
- rest: 17 × 0.19 = 3.16 L;
- sweat total: 7.81 L, with a 25 % margin 9.76 L.

For a party of 10 for 4 days that is 10 × 4 × 9.76 = 390.5 L, or about 389.7 kg of water to hold or carry. That is more than 6 people can carry on foot, which is the arithmetic reason why a party in country without water sources stays near its store and why the long carry is done by animals (ch 7) or in several legs from caches.

The rest figure is a cap: sleeping hours at night in cool desert need much less than 0.19 L/h. Replace it by your weighed measurements as they accumulate.

| Time (solar) | Activity | Clothing and place |
|---|---|---|
| 05:00 to 10:00 | Hard work: digging, hauling, building, water carrying | Light loose cloth, head cover, drink every 20 to 30 minutes |
| 10:00 to 11:00 | Wind down, check people and water | Move to shade |
| 11:00 to 16:00 | Rest, light shaded tasks (cordage, repair, teaching), sleep | Shade with air gap; weigh and log |
| 16:00 to 17:00 | Water and fuel chores near camp | Shade where possible |
| 17:00 to 19:00 | Moderate work | As morning |
| After dark | Eat, repair, sleep; add layers if the night is cold | Dry layers (A01 ch 4) |

## 9. Measurements: body-mass and water log

Weigh each person in light clothing before work, after work and next morning. Percentage loss = (mass before − mass after) / mass before × 100. Table 5 gives kilograms for 2, 3 and 5 %.

- Replace the lost mass, plus what was drunk during work. Take salt with food.
- **Precaution rule (proposed here, `[UNVERIFIED]`): stop hard work at a 2 % loss and rest in shade until the mass returns.** At 3 % or more, or with any warning sign in section 12, the person stops work for the day.
- A person who gains mass beyond their start with headache, confusion or vomiting after drinking only plain water may be diluting body salts; give salt and food, rest, and seek help (A03 ch 4 and ch 6).
- Dark or scanty urine is a warning, not a measurement.

Keep a gauge reading of each container at the same hour every day.

## 10. Worked examples

**A. Sweat for moderate work.** Q = 400 W, e = 0.8: 400 × 3600 / (2.42×10^6 × 0.8) = 1 440 000 / 1 936 000 = 0.744 L/h. For 8 h: 5.95 L (Table 1 and Table 3).

**B. Solar still ideal limit.** See section 11 Example B: 2.75 kg/m²/day, an upper-end estimate.

**C. Days of water and the walk-out decision.** 18 L carried, need 6 L/day: 18 / 6 = 3.0 days of water in total. Walking out and back to a place 1.5 days away needs all 3.0 days and leaves no margin, so it fails the 20 to 25 % margin in section 6 step 5. Choices: carry more; shorten the trip; or go one way only, to water known to exist. Distance walked per day is a local decision not tabulated here `[UNVERIFIED]`. What the arithmetic cannot tell you: whether the water at the far end is there, whether the walkers will be able to walk 1.5 days on 6 L a day, and whether the party at the camp will still be alive when you return. When in doubt, stay and signal.

**D. Shade saving.** Table 2 row 1 against row 2: shade or a white garment cuts 140 − 80 = 60 W, which is 0.26 − 0.15 = 0.11 L/h, or 0.89 L per 8 h (exact 2.08 − 1.19).

**E. Mass.** 40 L in a camp tank is 40 × 0.998 = 39.9 kg.

**F. Is a pit still worth the digging?** A 1 m² pit still is a day's work for a small party. Suppose one person digs for 1.5 h of heavy work (500 W, e = 0.8): 0.93 × 1.5 = 1.39 L of sweat. At a yield of 1.0 L/m²/day (the most that should be assumed of a simple pit still, section 11) the still repays that water only after 1.4 days, and the digger must also not collapse in the heat. If the yield is 0.5 L, it takes 2.8 days. Digging in the heat of the day can cost more than it returns. Dig at dawn, or not at all.

**G. How much a 70 kg person can lose.** 2 % of 70 kg is 1.4 kg (Table 5): about 1.4 L of net water loss. A person who sweats the 7.81 L of the day plan and drinks only 6.4 L is at 2 % loss by evening.

## 11. The solar still: what it can really do

### 11.1 Energy limit

Yield (kg/m²/day) = η × H × 3.6×10^6 / λ

with H the daily solar energy on the collector in kWh/m²/day (about 4 to 7 on clear desert days, `[UNVERIFIED]`), η the fraction of that energy that ends up evaporating water, and λ = 2.36×10^6 J/kg (near a 60 °C basin, standard-table value).

**Table 4. Still yield, kg/m²/day.**

| H (kWh/m²/day) | η = 0.2 | η = 0.3 | η = 0.4 | η = 0.6 |
|---|---|---|---|---|
| 4 | 1.22 | 1.83 | 2.44 | 3.66 |
| 5 | 1.53 | 2.29 | 3.05 | 4.58 |
| 6 | 1.83 | 2.75 | 3.66 | 5.49 |
| 7 | 2.14 | 3.20 | 4.27 | 6.41 |

**Example B.** H = 6, η = 0.3: 0.3 × 6 × 3.6×10^6 / 2.36×10^6 = 6.48×10^6 / 2.36×10^6 = 2.75 kg/m²/day. This is an upper-end estimate; a measured value is needed before relying on it. Practical basin stills commonly sit in the lower part of the range. Reported yields vary, and the draft saw them only as search excerpts (not read), so no yield here is taken from a source. **A simple pit still made from one plastic sheet should be treated as 1 L/m²/day or less until measured here.**

### 11.2 Area needed

**Table 4b. Still area for 3 L/person/day.**

| Yield (L/m²/day) | Area per person (m²) | For 20 people (m²) |
|---|---|---|
| 0.5 | 6.0 | 120 |
| 1.0 | 3.0 | 60 |
| 2.0 | 1.5 | 30 |
| 3.0 | 1.0 | 20 |

That is a large construction. A still is a supplement, or a way to salvage brackish or ground moisture, not a rescue from no water. It is hard to justify if it costs more water in digging sweat than it yields (Example F).

### 11.3 Building a simple still (steps, standard and resource-constrained)

The draft gave no step list for building; the following is the common basin or pit still, entered from general practice `[UNVERIFIED]`, and should be tested for a week with a measuring jar before anyone relies on it.

1. Choose sunny open ground and a spot of damp soil or a place where brine, brackish water or green leaves can be put in.
2. Dig at dawn: a bowl about 1 m wide and 0.5 m deep, shallow-sided and not so deep that the sides can slump on the digger.
3. Set a clean container in the centre of the bowl to catch water. Put the water source (damp soil, brackish water in a separate dish, or chopped green plants, not poisonous plants) around it.
4. Cover with clear film or glass, sealed at the edges with soil, with a small stone in the centre so the sheet slopes down towards the container.
5. Condensation on the underside of the cover runs down to the stone and drips into the container. Empty at the same time every day. Wipe the sheet to remove salt or dirt. Seal leaks.
6. Treat the output like any collected water (A01 ch 3).

If there is no clear sheet, skip the still: build cisterns, hand-dug wells and rock catchments (ch 4).

### 11.4 Dew and fog

Dew is small: a night's dew of 0.1 to 0.3 L/m² is the order often quoted for good surfaces `[UNVERIFIED]`. Do not plan on it in deep desert. Test first: in the evening, put a clean cold metal can or glass of cool water in the air; if droplets form quickly, the dew point is near the air temperature and dew collection is plausible; if the can stays dry through the cool of the night, it is not worth the labour.

## 12. Hazards: what kills, early signs, and what to do

Recognition and first response only. Specialist (physician) review of this section is still required.

| Condition | Early signs | What to do |
|---|---|---|
| Dehydration | Dark small urine, headache, dry mouth, fatigue, mass loss of 2 % or more | Stop work, shade, drink steadily, salt with food, weigh again |
| Heat cramps | Painful muscle cramps during or after work | Rest in shade, drink with salt |
| Heat exhaustion | Heavy sweating, pale or flushed skin, headache, dizziness, nausea, fast weak pulse | Move to shade, loosen clothing, cool with wet cloth, sip water if awake; watch for worsening |
| Heat stroke | Confusion, odd behaviour, collapse, fits, hot skin (dry or sweaty), very fast pulse | Emergency. Shade, strip, pour water and fan, wet cloths on neck, armpits and groin, keep cooling until they are alert and cooler, then continue watching. Do not give drinks to someone who cannot swallow. A01 ch 8, A03 ch 4 |
| Overdrinking | Headache, confusion, vomiting after large plain-water drinks | Stop plain water, give salt and food, rest, seek help |
| Night chill after sweat | Shivering, wet clothes, cold wind | Dry layers, shelter (A01 ch 4 and ch 8) |

This is general first-aid doctrine, not checked in this run `[UNVERIFIED]`. Do not use alcohol or untested fluids. Children, the old, the ill and anyone on medicines that affect sweating or thirst are at greater risk and need the shade and drinking schedule more strictly.

## 13. Seasonal calendar

The hot-desert row is a method, since the desert numbers are method-only; local measurement overrides it.

| Season | Hot desert (generic) | Semi-arid southern Alberta (Palliser) |
|---|---|---|
| Hot season | Highest sweat need, work only at dawn and dusk, shade and rest at midday, water by Table 3 with sun loads added | July and August hot spells: same arithmetic, smaller numbers; cooler air gives more dry heat loss (section 14) |
| Cool season | Lower sweat need, cold nights: layers, fuel | Winter: freeze risk for water stores (section 14); dehydration is still possible in dry cold air |
| Rainy spell or flood | Catch rain (ch 4), keep out of dry channels (ch 8), refill tanks | Spring melt and storms: catch and store |
| Late dry season | Stores are lowest and heat highest; check tanks weekly, tighten the plan | Late summer: dugouts low, evaporation highest |

## 14. Semi-arid and southern Alberta note

The same method applies, but the air is cooler, so dry heat loss is large and Tables 1 and 3 overstate need on cool days. Use Q net of dry loss (the heat-balance method of A01 ch 8, with the sign reversed). The larger semi-arid problem is irrigation and stock water, and evaporation from open tanks and dugouts; open-water evaporation is not calculated here (see ch 4 Table 5 and the gaps list). Frost can burst stored water; chapter 4 section 13 and A01 ch 4 cover freezing. Cold nights apply to both climates.

## 15. Inspection, tests, maintenance and the log

- Test Table 1 for your own group: weigh before and after a fixed 1-hour task in shade and in sun, drinking measured water, and compare (mass lost + water drunk − urine). Repeat on three days; record temperature, wind, clothing.
- Test any still in your own setting for a week with a measuring jar and keep the daily output.
- Test the container gauge by pouring known volumes.
- Weekly: check tanks, lids, gauge marks, still seals and clothing.

Log form (rule it on paper or board; printed in ch 12):

| Date | Time | Temp (°C) | Shade or sun | Person | Mass before | Mass after | Water drunk (L) | Notes |
|---|---|---|---|---|---|---|---|---|

## 16. Failure modes and troubleshooting

| Symptom | Probable cause | Action |
|---|---|---|
| Water gone by midday | Used for work in the first hours or leaks | Reschedule work, check containers and seals, re-plan with Table 3 |
| Still gives nothing | Leaks, basin too cold, dirty film, no water source | Seal, clean, move to sun, re-wet soil, accept low yield |
| Salt crust in the still | Brine accumulating | Scrape; do not drink the crust |
| Water warm and flat | Heat, no air | Boil or treat (A01 ch 3), do not discard |
| Tank drops without use | Evaporation or leak | Cover with a lid, shade it, test for leaks (ch 4) |
| People drowsy, headachy, cramping | Dehydration or heat | Section 12 |
| Scale disagrees day to day | Clothing, bowel or food changes | Weigh in the same clothes and at the same hours; trend counts, not one reading |
| Shade too hot | Roof touching, no air gap, lined with dark cloth | Add a second layer 30 cm higher, open the windward side |

## 17. Quick-reference table (printable, one page)

| Rule | Value |
|---|---|
| Water per working person, hot, 8 h moderate work | About 9 L sweat, 11 L with margin and drink |
| Rest | About 4.5 L sweat in 24 h at e = 0.8 |
| Sweat per hour at 400 W | 0.74 L |
| 1 L of water | 0.998 kg |
| Stop hard work | At 2 % mass loss |
| 2 % of 70 kg | 1.4 kg |
| Work hours | About 05:00 to 10:00 and after 17:00 |
| Shade | Two layers, 30 cm apart, side open |
| Simple pit still | At most 1 L/m²/day until measured |
| Area for 3 L/person/day at 1 L/m² | 3 m² per person |
| Heat stroke | Cool first, call for help |
| 18 L at 6 L/day | 3 days total |

Table-lookup values above are from this chapter's tables and are subject to the same `[UNVERIFIED]` planning assumptions.

## 18. Cross-references by volume and chapter

- B08: ch 1, 2, 4, 5, 6, 7, 8, 12.
- A01: ch 2, 3, 4, 8. A03: ch 4, 6. A05: ch 1. A06: library v06 c4. A07: ch 1, 4, 7, 10. A09: ch 1.
- B05, B06 (rain and dew sizing, not re-read), C08.

## 19. Figure list

- **Figure 3.1 Heat flows on a working person and a basin still.** A person standing in sun: arrows for sun on skin, hot air and ground radiation arriving, metabolic heat from the body, and sweat evaporation leaving. Beside it a basin still in section: sun through the film, vapour rising, condensation on the underside, drip along the sloped sheet into a catch container. Plan figure code B08-F01 from the draft (development/illustrations/B08/B08-F01 was planned and is not checked).
- **Figure 3.2 Heat budget table, one page.** Tables 1 to 3 on one printable sheet with the planning classes (rest, light, moderate, heavy) and the e = 0.8 column marked.
- **Figure 3.3 Pit still sketch.** A cross-section: a bowl in the ground 1 m wide and 0.5 m deep, container in the centre, damp soil or plant matter around it, clear sheet sealed at the edges with soil and weighted at the centre by a stone, and condensation drops running down.
- **Figure 3.4 Day plan.** A 24-hour clock face or bar with 05:00 to 10:00 work, 11:00 to 16:00 shade and rest, 17:00 to 19:00 work, with water use in litres beside each block.
- **Figure 3.5 Shade structure.** Poles and two layers of cloth 30 cm apart, windward side open, with an arrow showing the air gap.

## 20. Sources

- s1. Latent heat of vaporisation: standard thermodynamic tables (2.42 MJ/kg near 34 °C; 2.36 MJ/kg near 60 °C), from knowledge, not opened in this run.
- s2. Hydration and work capacity (2 % body mass) and hot-climate sweat rates: the draft lists NASEM and NCBI Bookshelf hot-climate water texts (https://www.ncbi.nlm.nih.gov/books/NBK231133/ and https://books.nap.edu/read/10925/chapter/14); per the draft's source list, not re-opened; they were not read when the draft was written either. Figures used are planning values.
- s3. Solar still yields: the draft lists https://www.nap.edu/read/11241/chapter/6, https://publications.aston.ac.uk/id/eprint/28467/1/Solar_stills.pdf and https://nmwrri.nmsu.edu/publications/technical-reports/tr-documents/tr387.pdf, per the draft's source list, not re-opened and not read; no yield figure here is taken from them.
- s4. Calculation script: `review/calc/B08_desert_water_calc.py`.
- s5. A01 ch 3, A01 ch 8, A03 ch 4 and ch 6 for treatment, heat illness and rehydration: cited by fixed number, not re-read.

No web lookups were made in this run.

## 21. Verification notes (every `[UNVERIFIED]` item, safety-critical first)

Safety-critical:

1. The heat-illness recognition and first-response table (section 12) and the instruction to cool first for heat stroke: general first-aid doctrine, not checked against A01 ch 8 or any source in this run; physician review needed.
2. The 2 % mass-loss stop rule (section 9) is proposed here; the 2 % figure is a widely quoted value, not checked.
3. The overdrinking guidance (safety 5, section 9): general warning, not sourced.
4. The advice to drink rather than ration in the sun and to stay near a vehicle (safety 3, 7): common survival teaching, not sourced.
5. The walk-out decision rule and the 20 to 25 % margin (Example C): planning rules, not derived.
6. The 11:00 to 16:00 rest and 05:00 to 10:00 work hours: starting rules to be fixed by a local temperature log.
7. The claim that humid heat stops evaporation and makes the tables unsafe (section 7.6): physical principle, thresholds not given.

Other:

8. Net heat classes (100, 250, 400, 500 W) and e = 0.6 to 1.0, with 0.8 as planning value.
9. Sun-load inputs (A_eff 0.25 and 0.35 m², G 800 to 1000 W/m², a 0.6 and 0.3).
10. Solar energy H of 4 to 7 kWh/m²/day, still efficiency η of 0.2 to 0.6, and the 1 L/m²/day ceiling for a pit still; the step list for a pit still (section 11.3) from general practice, not tested.
11. Dew yield of 0.1 to 0.3 L/m² per night and the can test (section 11.4).
12. Ground-heat statement in section 7.3.
13. The statement that stills do not remove every volatile contaminant.
14. The 20 to 25 % margin and the 25 % in the day plan.
15. Table 3 counts sweat only, with sun loads not added; the day plan uses 250 W at 0.465 L/h (rounded to 0.93 L for 2 h).
16. The 2026-12-03 draft's physical constants (s1) were not re-opened.
17. Figure B08-F01 file existence not checked.
