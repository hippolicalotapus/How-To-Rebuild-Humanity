# B03 Chapter 3: Seasonal budgets: cold, heat and water

Volume B03 Continental and prairie. Chapter status: complete draft, written 2026-12-05 by task T2. Not specialist-reviewed, not field-tested, no print proof. It folds in the dated draft `development/B03/B03-ch1-20261203T230000Z-prairie-cold-heat-and-water-budgets.md`. Arithmetic was re-run on 2026-12-05 with `review/calc/B03_prairie_seasonal_calc.py` (every assertion passed) and with one extra script for the heating degree-day and monthly water-balance tables (section 8.6 and 8.7; the arithmetic is shown in the text so it can be redone by hand). Anything not checked against an opened source in this run is marked `[UNVERIFIED]`; section 17 lists every such item, safety-critical first. All monthly temperatures and rains in this chapter are ILLUSTRATIVE round numbers for a central-prairie site at 52 degrees N, not station normals. Replace them with your own records (form in section 8.8).

## Purpose and when to use this chapter

The prairie differs from the other regions of this library in three measurable ways: wind with no cover, a very large yearly swing in temperature, and a summer water demand that is larger than the rain. This chapter lets a household or settlement do five things with a thermometer, a rain gauge, a way to time wind, paper and a pencil:

1. Judge how long people and animals can be outdoors in winter (wind chill and frostbite bands, sections 8.1 and 9).
2. Estimate how much fuel the cold season asks for, in relative terms, from heating degree-days (section 8.6).
3. Count the warmth available to ripen a crop (growing degree-days, section 8.2).
4. Estimate how much water a summer crop needs beyond the rain, month by month (sections 8.3 and 8.7).
5. Plan work around summer heat (section 8.5 and the hazard section).

Use it before chapters 5 to 8 of this volume (crops, water, shelter and fuel, livestock), which all take numbers from here. The life-critical part is wind chill and the exposure rules (sections 1, 8.1, 10); read those even if you read nothing else.

## 1. Safety warnings (read first)

1. **Wind chill is a danger number for bare skin and for living things, not a thermometer reading.** Skin and faces freeze as though the air were colder than it is. Pipes, water, soil and engines do not cool below the air temperature. Use wind chill for people and animals; use air temperature for everything else.
2. **Below a wind chill of -28 the risk of frostbite on exposed skin is high (10 to 30 minutes by the official table in section 8.1), and it gets worse quickly.** Do not leave shelter for non-essential tasks in that band. Below about -22 C air temperature, almost any breeze puts bare skin in that band (section 8.1).
3. **A whiteout between buildings kills people within sight of their own door.** Run a rope or guideline from the house door to the barn, the well and the privy before the first blizzard, and never let go of it. Do not leave a rope or marked line behind. Rope-between-buildings is long-standing prairie practice `[UNVERIFIED]` as a quantified safety measure here; it is a rule you can test yourself and it costs almost nothing.
4. **Do not warm a frostbitten part by rubbing it or by putting it near a fire or stove if it may freeze again before you reach shelter.** First response, and the rewarming rules that need a clinician's text, are in A01 ch 8 and A03; this chapter does not repeat doses or procedures. Numb skin cannot feel a burn from a stove.
5. **Heat kills in the same week as it burns the crop.** Hard work in the heat of the afternoon, with too little drinking water, can bring on heat stroke within an hour or two. A person who stops sweating, is confused or collapses is an emergency (A01 ch 8). Work at dawn and dusk, rest in shade at midday.
6. **A cold, wet, windy day above freezing can kill by hypothermia.** The wind chill chart is not designed for wet clothing; wet clothing and wind together are worse than the chart says. First response: A01 ch 8.
7. **Plan on the unfavourable year.** The climate varies strongly from year to year. An average rain or an average frost date hides drought, early frost and blizzard years. One year of records is not a climate; keep records for years (section 6).
8. **Do not build the plan on illustrative numbers.** Every monthly temperature and rain in this chapter is a round number for teaching. Before a planting or fuel decision depends on a table, replace the table with your own log or a station record (section 8.8).

## 2. Prerequisites and cross-references

- This volume: ch 1 (reading the continental plains and which volume to follow where two apply); ch 2 (immediate response, which uses the exposure bands here); ch 4 (soils, which takes ET0 and the water budget from here); ch 5 to 8 take their numbers from this chapter; ch 9 (storms and travel); ch 12 (the wind chill card and blank forms are repeated there in print-ready form).
- A volumes: A01 ch 8 (cold, heat and illness: frostbite, hypothermia, heat stroke), A01 ch 2 (water), A01 ch 6 (heating a room and carbon monoxide), A03 ch 4 (rehydration; doses cited there only), A07 ch 1 (how far to trust one year of readings), A07 ch 4 (units), A07 ch 10 (earth, weather, sky and calendar).
- Skills you need: read a thermometer, time with a count or a seconds pendulum (A07 ch 10; the draft cited A02 section 4.2 for the pendulum, not re-opened), measure an area, keep a daily log.
- Other B volumes: B01 ch 1 (far north: the same wind chill method at lower temperatures, where the formula's limits are exceeded; read it there).

## 3. Materials and tools, with local substitutes and how to make them

**3.1 Thermometer.** Any liquid-in-glass thermometer. To calibrate: ice-water slurry reads 0 C. Record the ice-point error and correct all readings by it. Boiling water reads about 100 C at sea level and about 1 C lower for each 300 m of elevation `[UNVERIFIED]` (central Alberta is roughly 700 to 1000 m above sea level, so boiling is a poor second check there; use the ice point). Hang it in the shade, open to the air, about 1.5 m above the ground and clear of walls. A thermometer in sun or against a wall reads high.

**3.2 Max-min record without a special thermometer.** Read at fixed times, morning and mid-afternoon. The morning reading approximates the daily minimum and the afternoon reading the maximum. Limitation: this misses extremes, especially short cold snaps in the night.

**3.3 Wind estimate (anemometer substitute).** If there is no meter, use the field scale in Table 1. The ranges are the usual Beaufort-style ranges, not re-opened in this run `[UNVERIFIED]`; treat any estimate as plus or minus one class. On open prairie, trees and buildings are scarce, so the signs most often available are grass, smoke, snow drift, your own walking and a flag made from a strip of cloth.

Table 1. Field wind estimate `[UNVERIFIED]` ranges (approximate)

| Sign | Approx. km/h |
|---|---|
| Smoke drifts, vane still | 1 to 5 |
| Wind felt on face, leaves rustle | 6 to 11 |
| Leaves and small twigs in motion, flag extended | 12 to 19 |
| Dust and paper raised, small branches move | 20 to 28 |
| Small trees sway, walking into the wind is effort | 29 to 38 |
| Large branches move, hard to walk into the wind | 39 to 49 |
| Whole trees move, walking very difficult | 50 to 61 |

**3.4 Rain gauge.** A straight-sided can (any smooth cylinder), flat base, set level in the open and away from walls. Depth of water in the can in millimetres equals rainfall in millimetres directly, because 1 mm over 1 m2 is 1 L. Measure depth with a ruled stick. Check level with a plumb line. Limitations: wind causes under-catch, so shield it on the windward side but do not put it on an exposed hilltop; snow must be melted before it is measured. A common rule of thumb is about 10 mm of water per 100 mm of fresh snow `[UNVERIFIED]`; wet spring snow holds more and dry cold snow less, so melt a measured core of your own snow (dig the can into the drift, cut and melt) and record the ratio you find.

**3.5 Record sheet.** Section 8.8, copied by hand and repeated full-size in chapter 12.

**Substitutions at a glance.** No thermometer: use physical thresholds (water freezes at 0 C; frost on eyelashes or a nostril that sticks shut on breathing in suggests very cold air, qualitative only). No wind meter: Table 1. No rain gauge: any straight-sided container, measured daily. No watch: count with a seconds pendulum (A07 ch 10).

## 4. Region data: the plains year at a glance (illustrative)

Table 2 gathers the illustrative inputs used in every worked example. They are the draft's round numbers; none is a station record. The ET0 and GDD columns are results from the calculation script; the heating degree-day column is from the extra arithmetic of section 8.6.

Table 2. Illustrative monthly climate for a central-prairie site, 52 degrees N

| Month | Mean temp, C | Ra, mm/day equivalent | ET0, mm/month | GDD (base 5 C, monthly approx.) | HDD (base 18 C) |
|---|---|---|---|---|---|
| Jan | -9.5 | 3.14 | 6 | 0 | 852 |
| Feb | -7.0 | 5.40 | 13 | 0 | 700 |
| Mar | -2.0 | 8.63 | 34 | 0 | 620 |
| Apr | 5.5 | 12.56 | 73 | 15 | 375 |
| May | 11.0 | 15.57 | 120 | 186 | 217 |
| Jun | 15.0 | 16.98 | 144 | 300 | 90 |
| Jul | 17.0 | 16.33 | 152 | 372 | 31 |
| Aug | 16.0 | 13.78 | 124 | 341 | 62 |
| Sep | 10.5 | 10.06 | 71 | 165 | 225 |
| Oct | 5.0 | 6.39 | 36 | 0 | 403 |
| Nov | -3.0 | 3.66 | 12 | 0 | 630 |
| Dec | -8.5 | 2.59 | 6 | 0 | 822 |
| Year | | | 789 | 1379 | 5027 |

Daylight at 52 degrees N (extraterrestrial, from the script) runs from about 7.5 hours at midwinter to about 16.5 hours at midsummer: Dec 7.5, Jan 8.0, Feb 9.7, Mar 11.5, Apr 13.6, May 15.5, Jun 16.5, Jul 16.0, Aug 14.4, Sep 12.4, Oct 10.3, Nov 8.5 hours. Use the long summer evenings for heavy work in the heat.

## 5. The principles in short

1. **Wind multiplies cold.** The wind chill index turns air temperature and wind speed into an equivalent "feels like" temperature for exposed skin (Environment Canada, 2001 formula).
2. **Crops respond to accumulated warmth, not to the calendar.** Growing degree-days (GDD) add up the daily excess of mean temperature over a base temperature (5 C for cereals in Alberta practice; the base must be confirmed locally `[UNVERIFIED]`).
3. **Fuel follows the cold, not the date.** Heating degree-days (HDD) add up the daily shortfall of mean temperature below a comfortable indoor-balance temperature (18 C is the usual Canadian base `[UNVERIFIED]`). A house with the same insulation uses fuel roughly in proportion to HDD; it is a planning ratio, not a measurement of any one building.
4. **Water demand follows sun, warmth and dry air.** Reference evapotranspiration (ET0) is the water a short green grass cover would lose if never short of water. Crop need is a crop coefficient (Kc) times ET0, less effective rain.
5. **Shelter changes all three.** A windbreak cuts wind over a distance downwind that scales with its height H, lowering wind chill, fuel use and evaporation (section 8.4).
6. **Plan on the unfavourable year.**

## 6. Steps: the settlement's daily and yearly routine

**Standard variant.**

1. Install the thermometer and gauge (3.1, 3.4). Begin the daily log (form in 8.8). Keep it for years.
2. Each winter morning: read air temperature T, estimate wind V (Table 1), look up wind chill in Table 3, apply the exposure rules of Table 4, and say it aloud at the door so the household hears the number.
3. Each spring record the date of the last frost (0 C or below), each autumn the first. Subtract to get the frost-free period.
4. Each summer day record Tmax and Tmin and compute GDD (8.2). Add to the running total.
5. Each month compute or look up ET0 (8.3) and compare it with the rain caught.
6. Decide irrigation, planting date and outdoor work limits from the results (sections 8.5, 8.7, 9).
7. At the end of each year write a one-page summary: coldest morning, highest wind, last and first frost, total rain, total snow water, GDD. Store it with the earlier pages.

**Resource-constrained variant.** One reading per day; the Table 1 wind estimate; the monthly approximation of GDD; rain by container; the printed Table 3 and Table 4 on the wall by the door.

**Emergency variant (blizzard, power and fuel out).** Use Table 4. Do not leave shelter for non-essential tasks below a wind chill of -28. Travel between buildings only along the rope. Details of staying warm in a closed refuge: A01 ch 6 and ch 8. Beyond this chapter: chapter 2 and chapter 9 of this volume.

**Last resort (no instruments).** Rely on Table 1 and on skin and breath cues. These are qualitative and unmeasured. Assume the High band whenever it is windy and your breath freezes in your scarf.

## 7. Wind chill reference (what to put on the wall)

Table 3 is the printed lookup. Table 4 gives the official risk bands. Table 3 values are rounded to 0.1 from the script.

Table 3. Wind chill, C

| T (air, C) \ V (km/h) | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|
| -10 | -15.3 | -17.9 | -19.5 | -20.8 | -21.8 | -22.6 |
| -20 | -27.2 | -30.5 | -32.6 | -34.1 | -35.4 | -36.5 |
| -30 | -39.2 | -43.1 | -45.6 | -47.5 | -49.0 | -50.3 |
| -40 | -51.1 | -55.7 | -58.7 | -60.9 | -62.7 | -64.2 |

Table 4. Risk bands as published by Environment and Climate Change Canada (canada.ca wind chill page, read 2026-12-03 per the draft; not re-opened in this run)

| Wind chill | Risk | Exposed skin can freeze in |
|---|---|---|
| 0 to -9 | Low | not stated |
| -10 to -27 | Moderate | not stated (risk with long unprotected time) |
| -28 to -39 | High | 10 to 30 minutes |
| -40 to -47 | Very high | 5 to 10 minutes |
| -48 to -54 | Severe | 2 to 5 minutes |
| -55 or colder | Extreme | under 2 minutes |

In sustained winds over 50 km/h frostbite can occur faster than the table shows. The McGill copy of the chart gives slightly different time statements (for example "10 to 15 min" at -35); the official table above is the one to use.

## 8. Measurements and formulas, with worked examples

### 8.1 Wind chill

WCI = 13.12 + 0.6215 T - 11.37 V^0.16 + 0.3965 T V^0.16

T is air temperature in C and V is wind speed in km/h. This is the Environment Canada 2001 formula as reproduced on a McGill course page (the primary ECCC technical page was not opened: secondary source). The chart it reproduces covers T from 5 down to -45 C and V from 5 to 80 km/h; **use outside that range is unsupported.** Use on the far-north side of the plains (below -45 C) is outside it; see B01 ch 1.

**Worked example.** T = -20 C, V = 30 km/h.

- V^0.16 = exp(0.16 x ln 30) = exp(0.16 x 3.4012) = exp(0.5442) = 1.7232.
- 13.12.
- 0.6215 x (-20) = -12.43.
- -11.37 x 1.7232 = -19.59.
- 0.3965 x (-20) x 1.7232 = -13.66.
- Sum: 13.12 - 12.43 - 19.59 - 13.66 = -32.56, about -33 C (script: -32.568). That is the High band: 10 to 30 minutes to frostbite on exposed skin.

**What the arithmetic cannot tell you.** It does not know how long you have been cold, whether your clothes are wet, whether you are tired or thin, whether the skin is covered, or whether the child, the old person or the sick person is tolerant. Everyone is worse in those conditions than the table. When in doubt, use the next band down the table and go in.

**Wind needed to reach the -28 (High) band, from the script (solved numerically).**

| Air temperature, C | Wind needed, km/h |
|---|---|
| -15 | 44.6 |
| -18 | 20.2 |
| -20 | 11.9 |
| -22 | 7.0 |
| -25 | band already reached at 4.8 |

Lesson: below about -22 C nearly any breeze puts bare skin in the freezing band. On the prairie there is nearly always a breeze.

### 8.2 Growing degree-days

Daily GDD = max(0, (Tmax + Tmin)/2 - Tbase), with Tbase = 5 C `[UNVERIFIED]` locally. Season GDD is the sum of the daily values.

Monthly approximation (use only when daily data are missing): GDD_month = max(0, Tmean - 5) x days in month. It understates warm days in cool months because negative days cannot be netted out.

**Worked example (illustrative July).** Tmax 24, Tmin 10, so Tmean = 17; GDD_day = 17 - 5 = 12; x 31 days = 372 (script). The illustrative season by the monthly approximation: Apr 15, May 186, Jun 300, Jul 372, Aug 341, Sep 165; total 1379.

Check of one other month by hand: May Tmean 11.0 gives (11.0 - 5) x 31 = 186. September 10.5 gives 5.5 x 30 = 165.

No crop GDD requirement is claimed here. **Crop GDD requirements are `[UNVERIFIED]`; take them from the local agricultural extension tables once checked** (chapter 5 gives the method of comparison).

### 8.3 Reference evapotranspiration (Hargreaves) and water need

ET0 (mm/day) = 0.0023 (Tmean + 17.8) (Tmax - Tmin)^0.5 Ra, with Ra in mm/day equivalent = Ra (MJ m-2 day-1) x 0.408.

Ra comes from the FAO-56 equations: Ra = (24 x 60 / pi) Gsc dr [ws sin(phi) sin(delta) + cos(phi) cos(delta) sin(ws)], where Gsc = 0.0820 MJ m-2 min-1; dr = 1 + 0.033 cos(2 pi J/365); delta = 0.409 sin(2 pi J/365 - 1.39); ws = arccos(-tan phi tan delta); J is the day of the year and phi the latitude in radians. The script reproduces the FAO-56 Example 19 values at J = 274 (dr = 1.0001, delta = -0.0753 rad; re-run 2026-12-05: pass).

**The Hargreaves coefficients (0.0023, 17.8, exponent 0.5) were written from memory of FAO-56 Eq. 52 and were not re-read in an opened source `[UNVERIFIED]`.** Hargreaves was developed for use when only temperature data exist. Its accuracy under prairie wind and hot dry advection is `[UNVERIFIED]`; wind makes real water loss higher than this formula says, so treat results as a floor.

Table 5. Ra at 52 degrees N, mid-month (from the script)

| Month | J | Ra, MJ m-2 d-1 | Ra, mm d-1 |
|---|---|---|---|
| Jan | 15 | 7.7 | 3.14 |
| Feb | 46 | 13.2 | 5.40 |
| Mar | 74 | 21.2 | 8.63 |
| Apr | 105 | 30.8 | 12.56 |
| May | 135 | 38.2 | 15.57 |
| Jun | 166 | 41.6 | 16.98 |
| Jul | 196 | 40.0 | 16.33 |
| Aug | 227 | 33.8 | 13.78 |
| Sep | 258 | 24.6 | 10.06 |
| Oct | 288 | 15.7 | 6.39 |
| Nov | 319 | 9.0 | 3.66 |
| Dec | 349 | 6.3 | 2.59 |

**Worked example, July (illustrative Tmax 24, Tmin 10, Tmean 17).** Tmax - Tmin = 14; the square root is 3.742. ET0 = 0.0023 x (17 + 17.8) x 3.742 x 16.33 = 0.0023 x 34.8 x 3.742 x 16.33 = 4.89 mm/day; x 31 days = 151.6 mm for the month (script).

Illustrative monthly ET0, mm (script): Jan 6, Feb 13, Mar 34, Apr 73, May 120, Jun 144, Jul 152, Aug 124, Sep 71, Oct 36, Nov 12, Dec 6; annual 789. In January the formula gives only 0.20 mm/day, which is effectively zero because the ground is frozen and snow-covered; do not use the formula for frozen months except as a ratio.

### 8.4 Shelterbelt geometry

The protected distance downwind scales with the height H of the shelter. The planning rule "wind reduction felt out to about 10 H, useful out to 20 to 30 H" is quoted widely but **was not verified in this run `[UNVERIFIED]`**; treat it as a first guess. Arithmetic only: H = 8 m gives 80 m and 160 m; H = 6 m gives 60 m and 120 m; H = 12 m gives 120 m and 240 m (script). Row spacing, species and density must come from a forestry source (A06 siting; B03 ch 10 for shelterbelts as a settlement element). A shelterbelt takes years to grow; a snow fence, a hay-bale wall or a dense row of cut brush does part of the work in the first winter.

### 8.5 Summer heat: what to measure and what to do

No heat-stress threshold is given as a verified number in this chapter. The method is relative:

1. Read the air temperature in the shade at mid-afternoon and at dawn. A large day-night range is normal on the prairie and helps: the cool of early morning and evening is the working time.
2. Record Tmax each day in the log. A run of days at the top of your own record, with little wind and a rising feeling of closeness, is the danger time.
3. Apply the rules of section 10 (heat hazards): shorten work hours, shift them to dawn and dusk, shade, drink on a schedule.
4. Draft animals and stock need the same: A02 (library v02 c5) and chapter 8 of this volume.

Humidex and heat-index numbers were not opened and are not given `[UNVERIFIED]`.

### 8.6 Heating degree-days (fuel planning ratio)

Daily HDD = max(0, 18 - Tmean); monthly HDD = max(0, 18 - Tmean) x days in the month. Base 18 C is the common Canadian convention `[UNVERIFIED]` here; a well-insulated, well-heated dwelling with heat from people, lamps and stoves needs heat only below about that outdoor temperature. In a draughty, poorly insulated, intermittently heated sod house the effective base is higher. The monthly figures in Table 2 are by hand arithmetic from the illustrative means, for example January: (18 - (-9.5)) x 31 = 27.5 x 31 = 852.5, shown as 852 (script rounding down; 853 if you round up, which makes no difference to planning). July: (18 - 17) x 31 = 31.

**Worked example (illustrative).** Annual HDD = 852 + 700 + 620 + 375 + 217 + 90 + 31 + 62 + 225 + 403 + 630 + 822 = 5027. The heating season October to April sums to 403 + 630 + 822 + 852 + 700 + 620 + 375 = 4402, which is 88 % of the year's total. The coldest three months (Dec, Jan, Feb) = 822 + 852 + 700 = 2374, which is 47 % of the year. So half the year's fuel is burned in three months, and a store must not be sized from the average month. To turn HDD into a fuel mass you need a measured house heat loss and fuel energy (A01 ch 6 and A05 ch 5 to 7; and chapter 7 of this volume); this chapter supplies the ratio only.

Use of the ratio: if last year you burned X cords or tonnes with Y HDD recorded, a year with 1.1 Y HDD needs about 1.1 X. Unlike averages, the colder years are the ones that matter.

### 8.7 Monthly water balance for a summer crop

Crop water need = Kc x ET0 - effective rain. The mid-season cereal coefficient Kc = 0.8 is an **assumed round value, `[UNVERIFIED]`**.

**Worked example, illustrative monthly rains (invented in this run for teaching; the draft gave only the May to August total of 270 mm).**

| Month | ET0, mm | Kc x ET0 (Kc 0.8), mm | Rain, mm (illustrative) | Deficit, mm |
|---|---|---|---|---|
| May | 119.6 | 95.7 | 50 | 45.7 |
| Jun | 143.8 | 115.0 | 80 | 35.0 |
| Jul | 151.6 | 121.3 | 75 | 46.3 |
| Aug | 124.3 | 99.4 | 65 | 34.4 |
| May to Aug | 539.3 | 431.4 | 270 | 161.4 |

So the draft's headline holds: ET0 May to August is 539 mm; times 0.8 is 431 mm; against 270 mm of rain the deficit is about 161 mm.

Convert to volume: 1 mm over 1 ha = 10 m3, so 161 mm = 1610 m3/ha. At 70 % application efficiency (assumed `[UNVERIFIED]`) the gross is 1610 / 0.7 = 2300 m3/ha. For 0.1 ha (a large garden): 230 m3. Check against supply: 230 m3 is 230,000 L, which is several times what one household uses for drinking, cooking and washing in a year (take the household figure from A01 ch 2; the comparison is `[UNVERIFIED]` until you put your own number in); a well or dugout (chapter 6) must be able to deliver it, in a year when the rain is below average. If it cannot, grow a smaller area, sow earlier, use fallow (chapter 5) or accept a lower yield. Do not plant more than the water will carry.

Drought-year note: in a year with 150 mm instead of 270 mm for May to August, the same arithmetic gives 431 - 150 = 281 mm of deficit, which is 1.7 times the average-year figure. The settlement that planned for the average year runs out of water in July. Chapter 5 and chapter 10 return to this.

### 8.8 Daily log form (copy by hand)

One line per day: Date | Time read | T (C) | Tmax | Tmin | Wind class (Table 1) | Rain mm | Snow depth mm | Wind chill (from Table 3) | Notes (frost? dust? storm? hail?) | GDD today | Running GDD. At the foot of each month: total rain, total snow water, monthly mean, HDD total, GDD total.

## 9. Seasonal calendar for the plains

Table 6. The plains year at 52 degrees N (illustrative; adjust to your own dates)

| Months | Phase | What the numbers say | Priorities |
|---|---|---|---|
| Dec, Jan, Feb | Deep winter | Mean -7 to -9.5 C; HDD 700 to 850 a month; wind chill in the High band on many mornings | Stay in; keep the rope lines; feed and water stock; fuel use at its peak; test for carbon monoxide risk (A01 ch 6) |
| Mar | Late winter and first thaw | HDD still 620; melting snow; mean near -2 C | Watch for flood and ice jams (chapter 9); catch snowmelt (chapter 6); wet-clothing hypothermia risk rises |
| Apr | Spring | Mean 5.5 C; GDD begins; ET0 73 mm | Prepare ground; test soils (chapter 4); sow cold-hardy crops when soil workable |
| May | Seed time | GDD 186; ET0 120 mm | Seeding; late frost still possible `[UNVERIFIED]` for your own site; hail season starts |
| Jun | Early summer | GDD 300; longest day 16.5 h; ET0 144 mm | Weeding; start irrigating if the gauge says deficit |
| Jul | High summer | GDD 372; ET0 152 mm, the largest | Heat work rules; grass fire danger rises as grass cures (chapter 9) |
| Aug | Late summer | GDD 341; ET0 124 mm | Hay and early harvest; first cool nights; first frost possible by end |
| Sep | Autumn | GDD 165; ET0 71 mm; heating begins again | Harvest, thresh, store; first frost; last hay |
| Oct | Late autumn | Mean 5 C; HDD 403 | Fuel in; livestock to winter quarters; freeze-up preparations |
| Nov | Freeze-up | Mean -3 C; HDD 630 | Ropes up; first blizzard; wells and troughs protected from ice |

## 10. Hazards and warnings

**What kills, early signs, what to do (cold).**

- Frostbite: skin goes white or waxy, then hard and numb. The numbness is the warning that fails first. Rule: check each other's faces every few minutes in the High band; cover skin; go in. First response: A01 ch 8.
- Hypothermia: shivering that becomes violent, then stops; clumsiness, slurred speech, apathy, odd behaviour. Wet clothes and wind make it happen above freezing. First response: A01 ch 8; sickroom rehydration and care: A03 ch 4.
- Whiteout and loss of direction near buildings: stay on the rope; if you lose it, stop, turn your back to the wind, do not wander in circles. If with a party, hold hands in a line. Chapter 9.
- Carbon monoxide when the house is sealed against wind: headache, nausea, drowsiness in a room with a stove. Open air, get everyone out. A01 ch 6 and A05 ch 5.

**What kills, early signs, what to do (heat).**

- Heat exhaustion: heavy sweating, headache, nausea, cramps, weakness. Rest in shade, drink, loosen clothes.
- Heat stroke: confusion, hot dry or hot sweaty skin, collapse. Emergency. Cool the body and get help; first response A01 ch 8.
- Dehydration of workers and stock in hot dry wind: more water than in cooler weather; see chapters 6 and 8.

**What the weather numbers cannot tell you.** A single frost can end a crop outside any average. A late May snowfall does so too. Hail arrives in minutes. A blizzard may drop the wind chill by 20 C in an hour. Records tell you the odds, not the day.

## 11. Inspection and tests

- Calibrate the thermometer at the ice point (3.1) at the start of every winter.
- Check the rain gauge is level with a plumb line; clear debris each month.
- Re-run one cell of Table 3 by hand (the worked example) before trusting a copy of the table.
- Re-run one month of ET0 by hand before trusting a printed Table 2.
- After one full year compare your logged Tmax and Tmin with the monthly inputs used in planning and replace the illustrative values. After three years, average them and note the worst year as well as the mean.
- Check that the exposure rule is understood by every person who goes out: ask a child or a new arrival to read the wind chill and say what to do.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Thermometer reads warm at midday | In sun or against a wall | Shade it and move it out from walls |
| Treating wind chill as a temperature for pipes, soil or engine | Misreading the index | Use air temperature for these |
| GDD jumps in a cool spring | Monthly approximation used | Use daily data |
| ET0 seems too low in a windy dry year | Hargreaves understates advection | Raise the estimate; watch crop leaves |
| Early autumn frost before maturity | Season too short or variety too late | Choose shorter-season varieties; log frost dates (step 3) |
| Gauge reads low in wind | Wind under-catch, or placed on a hilltop | Shield it; move it to sheltered open ground |
| Snow melt gives different water than the 10 mm per 100 mm rule | Snow density varies | Measure your own snow; record the ratio |
| Fuel runs out early in winter | Sized from an average month | Size from the coldest three months (8.6) |
| Rope between buildings buried or lost | Not renewed after drift | Re-run in daylight; put a post at each end |
| Crop dies in July despite a plan | Plan used the average year | Re-plan from the dry-year figure (8.7) |

## 13. Maintenance

Check the thermometer at the start of each winter. Clear debris from the gauge. Renew the log sheets each year. Store annual summaries, one page per year. Re-paint or replace the rope-line posts each autumn. Update the wall chart (Tables 3 and 4) when the log shows your site's real figures.

## 14. Resource use and limits

Time: about 5 minutes a day. Materials: a thermometer, a can, a ruler, paper and a pencil. Formulas assume level, open ground and 52 degrees N for Ra (recompute with the local latitude using the code lines in the script). The wind chill chart is valid only from 5 to -45 C and from 5 to 80 km/h. Hargreaves assumes a well-watered short-grass reference. HDD assumes a stable indoor balance temperature.

## 15. Quick-reference table (one page, printable)

| Item | Rule or value |
|---|---|
| Wind chill formula | 13.12 + 0.6215 T - 11.37 V^0.16 + 0.3965 T V^0.16 (T C, V km/h) |
| Worked check | -20 C at 30 km/h gives -32.6 C |
| Low band | 0 to -9 |
| Moderate | -10 to -27 |
| High | -28 to -39: frostbite in 10 to 30 min |
| Very high | -40 to -47: 5 to 10 min |
| Severe | -48 to -54: 2 to 5 min |
| Extreme | -55 and colder: under 2 min |
| Wind that reaches -28 at -20 C | 11.9 km/h |
| Do not go out for non-essential tasks | wind chill below -28 |
| GDD daily | max(0, (Tmax + Tmin)/2 - 5) |
| HDD daily | max(0, 18 - Tmean) |
| ET0, July example | 4.89 mm/day, 152 mm/month |
| 1 mm on 1 ha | 10 m3 |
| 1 mm on 1 m2 | 1 L |
| Summer deficit, illustrative May to Aug | 161 mm = 1610 m3/ha net |
| Shelterbelt effect (first guess) | felt to 10 H, useful 20 to 30 H `[UNVERIFIED]` |
| Rope | house to barn, well and privy before first blizzard |

## 16. Cross-references by volume and chapter

- B03: ch 1 (zone and year), ch 2 (immediate response), ch 4 (soils: the soil side of the water budget), ch 5 (crops and rotations), ch 6 (water), ch 7 (shelter and fuel), ch 8 (livestock), ch 9 (storms, fire, flood, travel), ch 10 (settlement), ch 12 (cards and forms).
- A01 ch 2, 3, 6, 8; A03 ch 4 and ch 6 (doses); A05 ch 5 to 7; A07 ch 1, 4, 10; A02 library v02 c1, c5, c6; A06 library v06 c4.
- B01 ch 1 (far north, colder than the wind chill chart's limit); B02 (forest: shelter from trees); B08 (dry country, where heat dominates).

## 17. Figure list

- Figure 3.1. Wind chill card: a two-axis chart with wind speed (5 to 80 km/h) on the horizontal axis and wind chill (0 to -65 C) on the vertical axis; four lines for air temperatures -10, -20, -30 and -40 C, each with a different line pattern (solid, dashed, dotted, dash-dot) so it reads in black and white; horizontal bands shaded in four grey levels at -9, -27, -39, -47 and -54 labelled Low, Moderate, High, Very high, Severe, Extreme with the exposure times written in the band. Plot from Table 3.
- Figure 3.2. Monthly water balance chart: twelve months along the bottom; bars for ET0 (from Table 2) and, beside each, bars for the household's own measured rain; a shaded area where ET0 x Kc exceeds rain, labelled "irrigate or fallow"; the May to August deficit of 161 mm marked with a bracket. Axis in mm.
- Figure 3.3. Daily-log page: ruled form of section 8.8, one month per page, with the monthly totals line at the foot.
- Figure 3.4. Rope line: a plan of a yard showing house, barn, well and privy with a rope between each, a post at each end, and a figure with one hand on the rope and the arm pointing along it.
- Figure 3.5. Shelterbelt reduction: side view of a belt of height H with horizontal distance in units of H (0 to 30 H) and wind speed shown as a falling then recovering arrow set; labelled "first guess `[UNVERIFIED]`".

## 18. Sources and verification notes

Sources per the draft's own list; none re-opened in this run unless stated.

- Wind chill formula: Environment Canada 2001, as reproduced at jhanley.biostat.mcgill.ca/c609/material/CanadaWindChill.pdf (opened 2026-12-03 by the draft). Primary ECCC technical page not opened: SECONDARY.
- Risk bands (Table 4): canada.ca wind chill page (canada.ca/en/services/environment/weather/severeweather/wind-chill-index.html), opened 2026-12-03 by the draft; source-confirmed there, not re-opened here.
- Ra equations: FAO-56 (author's knowledge, numerical check at J = 274 against FAO-56 Example 19, which the script re-ran on 2026-12-05). FAO-56 chapter 3 and Eq. 52 text not opened.
- Arithmetic in the tables of this chapter: re-run by script 2026-12-05 (pass). The HDD table and the monthly water-balance table were computed by a short extra script in this run (the hand arithmetic is in the text).

Items marked `[UNVERIFIED]` (every one, safety-critical first):

1. (Safety-critical) The rope-between-buildings rule as validated practice; given as long-standing prairie custom, not tested here.
2. (Safety-critical) Wind chill formula and risk bands taken from a secondary and the draft's earlier reading; the formula is outside its stated chart range below -45 C and above 80 km/h. The "10 to 30 minutes" style statements are as published, but wet clothing, fatigue and sustained wind above 50 km/h make them optimistic.
3. (Safety-critical) Wet or windy above-freezing hypothermia: no numeric threshold is given in this chapter; A01 ch 8 holds the first response.
4. Heat stress thresholds (humidex or heat index): not given; not opened.
5. Beaufort-style field wind ranges (Table 1).
6. Base temperature 5 C for cereal GDD; base 18 C for HDD.
7. Crop GDD requirements (none given).
8. Hargreaves coefficients and its accuracy in prairie wind.
9. Kc = 0.8; application efficiency 70 %.
10. Snow water ratio of about 10 mm per 100 mm; boiling-point lapse of 1 C per 300 m.
11. Shelterbelt reduction distances (10 H, 20 to 30 H).
12. Late May frost and first-frost dates: your own record replaces them.
13. All monthly climate inputs, rains and HDD, ILLUSTRATIVE.

Open items for the verifier task: obtain central Alberta station normals and frost dates (ECCC) to replace Table 2; open FAO-56 chapter 3 and Eq. 52; crop GDD and Kc from an Alberta extension source; shelterbelt data; paper-only walkthrough; independent re-run of the scripts by a second person; an agrometeorologist and a clinician (frostbite text) to review.

## Chapter summary

Read the wind chill each winter morning and stay in below -28; run a rope to the barn before the first blizzard; log temperature, wind, rain and snow every day for years; size the fuel store from the coldest three months, not the average; plan the crop on the dry year, because on the illustrative figures the summer deficit is 161 mm in an average year and about 281 mm in a dry one.
