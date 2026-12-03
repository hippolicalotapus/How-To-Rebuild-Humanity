# B03 Ch1 — Temperate Continental and Prairie Regions: Cold, Heat and Water Budgets
Volume B03 (Temperate continental regions and prairies). Draft chapter, run 2026-12-03 (UTC 23:00).
Status: DRAFT. Calculation-checked (review/calc/B03_prairie_seasonal_calc.py, all assertions pass; output saved beside it). Not field-tested, not specialist-reviewed, no print proof. See section 20.
Builds on and cites: A01 water and cold-refuge chapters (development/A01/), A02 draft-power chapter, A04 measurement and layout chapters, A06 water continuity, A10 Ch2 unit conversions. Central Alberta (about 52 degrees N) is the baseline region. **All monthly temperatures in this chapter are ILLUSTRATIVE round numbers for a central-prairie site, not station normals. Replace them with your own records (form in section 8.4).**

## 1. Purpose
The prairie differs from other regions in three measurable ways: wind with no cover, a very large annual temperature swing, and summer water demand that exceeds rainfall. This chapter lets a settlement (a) judge how long people and animals can be outdoors in winter, (b) count the heat available to ripen a crop, and (c) estimate how much water a summer crop needs beyond rainfall, using only paper, a thermometer, a rain gauge and a way to time wind.

## 2. Principles
1. **Wind multiplies cold.** Skin loses heat faster in moving air. The wind chill index (WCI) turns air temperature and wind speed into an equivalent "feels like" temperature (Environment Canada, 2001 formula). It is not a thermometer reading: objects and water do not cool below air temperature, but exposed skin does lose heat as if they did.
2. **Crops respond to accumulated warmth, not calendar date.** Growing degree-days (GDD) add up the daily excess of mean temperature over a base (5 C for cereals in Alberta practice; base should be confirmed locally, unverified here).
3. **Water demand follows sun, warmth and dry air.** Reference evapotranspiration (ET0) is the water a short green grass cover would lose if never short of water. Crop need is a fraction of it (crop coefficient Kc) times ET0.
4. **Shelter changes all three.** A windbreak (shelterbelt) cuts wind speed over a distance downwind that scales with its height H, lowering both wind chill and evaporation.
5. **Plan on the unfavourable year.** The prairie climate varies strongly between years; averages hide frost, drought and blizzard years.

## 3. Prerequisites
Ability to read a thermometer, time with the seconds pendulum (A02 §4.2), measure area (A04), keep a daily log. Water supply and refuge basics: A01.

## 4. Materials, tools and how to make them
**4.1 Thermometer.** Any liquid-in-glass thermometer. Substitute for calibration: ice-water slurry reads 0 C, boiling water reads about 100 C at sea level and about 1 C lower per 300 m of elevation (approximate, unverified here; central Alberta is roughly 700-1000 m). Record the ice-point error and correct all readings.
**4.2 Max-min record without a special thermometer.** Read at fixed times (morning and mid-afternoon) and log; the morning reading approximates Tmin, the afternoon reading Tmax. Limitation: misses extremes. Shade the thermometer and keep it about 1.5 m above ground, clear of walls.
**4.3 Anemometer substitute (wind estimation).** Time a light object or use a hand-held vane; if no meter exists use the Beaufort-style field scale in Table 1. The ranges are approximate and **unverified here** (Beaufort ranges are standard but were not re-opened this run); treat results as plus or minus one class.

Table 1. Field wind estimate (approximate)
| Sign | Approx. km/h |
|---|---|
| Smoke drifts, vane still | 1-5 |
| Wind felt on face, leaves rustle | 6-11 |
| Leaves and small twigs in motion, flag extended | 12-19 |
| Dust and paper raised, small branches move | 20-28 |
| Small trees sway, walking into wind is effort | 29-38 |
| Large branches move, hard to walk into wind | 39-49 |
| Whole trees move, walking very difficult | 50-61 |

**4.4 Rain gauge.** A straight-sided can (any smooth cylinder), flat base, set level in the open. Depth of water in mm equals rainfall in mm directly if the sides are straight (1 mm over 1 m2 = 1 L). Measure depth with a ruled stick. Limitation: wind under-catch; snow must be melted (snow water equivalent typically about 10 mm water per 100 mm fresh snow is a common rule of thumb, unverified here).
**4.5 Record sheet.** Section 8.4.

## 5. Substitutions
No thermometer: use physical thresholds (water freezes at 0 C; see frost signs, section 10). No wind meter: Table 1. No rain gauge: any straight-sided container, measured daily. No watch: seconds pendulum, A02 Table 4.2.

## 6. Steps (procedure for the settlement)
1. Install thermometer and gauge; begin the daily log (Form 8.4). Keep it for years: one year is not a climate.
2. Each winter morning: read T, estimate V, look up WCI in Table 2, apply the exposure rule of Table 3.
3. Each spring: record the date of the last frost (0 C or below) and each autumn the first. Subtract to get the frost-free period.
4. Each summer day: record Tmax, Tmin; compute GDD (section 8.2). Add to the running total.
5. Each month: compute ET0 (section 8.3) and compare to rain.
6. Decide irrigation, planting date, outdoor work limits from the results (sections 9, 11).

## 7. Drawings
Figure B03-F01 (development/illustrations/B03/B03-F01-wind-chill-chart-20261203T230000Z.svg): wind chill versus wind speed at four air temperatures, fixed axes, monochrome line patterns, plotted from Table 2 values.

## 8. Measurements and formulas, with worked examples

### 8.1 Wind chill
WCI = 13.12 + 0.6215 T - 11.37 V^0.16 + 0.3965 T V^0.16
T = air temperature in C; V = wind speed in km/h (formula as published by Environment Canada 2001; the chart this was read from covers T from 5 to -45 C and V from 5 to 80 km/h; use outside that range is unsupported).
Worked example: T = -20 C, V = 30 km/h. V^0.16 = exp(0.16 ln 30) = exp(0.5442) = 1.7232. Terms: 13.12; 0.6215(-20) = -12.43; -11.37(1.7232) = -19.59; 0.3965(-20)(1.7232) = -13.66. Sum = 13.12 - 12.43 - 19.59 - 13.66 = -32.56, so about -33 C (script: -32.568).

Table 2. Wind chill (C), rounded to 0.1, from the script
| T \ V (km/h) | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|
| -10 | -15.3 | -17.9 | -19.5 | -20.8 | -21.8 | -22.6 |
| -20 | -27.2 | -30.5 | -32.6 | -34.1 | -35.4 | -36.5 |
| -30 | -39.2 | -43.1 | -45.6 | -47.5 | -49.0 | -50.3 |
| -40 | -51.1 | -55.7 | -58.7 | -60.9 | -62.7 | -64.2 |

Table 3. Risk bands as published by Environment and Climate Change Canada (canada.ca wind chill page, read 2026-12-03)
| Wind chill | Risk | Exposed skin can freeze in |
|---|---|---|
| 0 to -9 | Low | not stated |
| -10 to -27 | Moderate | not stated (risk with long unprotected time) |
| -28 to -39 | High | 10 to 30 minutes |
| -40 to -47 | Very high | 5 to 10 minutes |
| -48 to -54 | Severe | 2 to 5 minutes |
| -55 or colder | Extreme | under 2 minutes |
In sustained winds over 50 km/h frostbite can occur faster than shown. The McGill chart copy gives slightly different time statements (e.g. "10-15 min" at -35); use the official table above.

Wind needed to reach the -28 "High" band (script, solved numerically): at T = -15 C, 44.6 km/h; -18 C, 20.2 km/h; -20 C, 11.9 km/h; -22 C, 7.0 km/h; at -25 C the band is reached even at 4.8 km/h. Lesson: below about -22 C, nearly any breeze puts bare skin in the freezing band.

### 8.2 Growing degree-days
Daily GDD = max(0, (Tmax + Tmin)/2 - Tbase), Tbase = 5 C. Season GDD = sum of daily values.
Monthly approximation (use only when daily data are missing): GDD_month = max(0, Tmean - 5) x days in month. It understates warm days in cool months because negative days cannot be netted out; flagged limitation.
Worked example (illustrative July): Tmax 24, Tmin 10, Tmean 17; GDD_day = 12; x 31 = 372 (script). Illustrative season totals: May 186, Jun 300, Jul 372, Aug 341, Sep 165, Apr 15; sum 1379 (monthly approximation). No crop GDD requirement is claimed here: **crop GDD requirements are unverified; take them from the local agricultural extension tables in A02 once verified.**

### 8.3 Reference evapotranspiration (Hargreaves) and water need
ET0 (mm/day) = 0.0023 (Tmean + 17.8) (Tmax - Tmin)^0.5 Ra, with Ra in mm/day equivalent = Ra(MJ m-2 day-1) x 0.408.
Ra (FAO-56 equations 21-25): Ra = (24 x 60 / pi) Gsc dr [ws sin(phi) sin(delta) + cos(phi) cos(delta) sin(ws)], Gsc = 0.0820 MJ m-2 min-1; dr = 1 + 0.033 cos(2 pi J/365); delta = 0.409 sin(2 pi J/365 - 1.39); ws = arccos(-tan phi tan delta); J = day of year, phi = latitude in radians.
Verification: script reproduces the FAO-56 Example 19 values at J = 274 (dr = 1.0001, delta = -0.0753 rad). The Hargreaves coefficients (0.0023, 17.8, exponent 0.5) are from the author's recollection of FAO-56 Eq. 52 and were **not re-read in an opened source** (the FAO chapter fetch was refused); verify before reliance. Hargreaves was developed for use when only temperature data exist; accuracy under prairie wind and advection is unverified.

Table 4. Ra at 52 N, mid-month (script)
| Month | J | Ra MJ m-2 d-1 | Ra mm d-1 |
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

Worked example, July (illustrative Tmax 24, Tmin 10, Tmean 17): Tmax - Tmin = 14, sqrt = 3.742. ET0 = 0.0023 x (17 + 17.8) x 3.742 x 16.33 = 0.0023 x 34.8 x 3.742 x 16.33 = 4.89 mm/day; x 31 = 151.6 mm for the month (script).
Illustrative monthly ET0 (mm): Apr 73, May 120, Jun 144, Jul 152, Aug 124, Sep 71; annual 789 (script, all months).
Crop water need: need = Kc x ET0 - effective rain. Kc 0.8 is an **assumed round value for a mid-season cereal, unverified**. Example: May-Aug ET0 = 539 mm; x 0.8 = 431 mm; assumed May-Aug rain 270 mm (illustrative); deficit 161 mm. Volume: 1 mm over 1 ha = 10 m3, so 161 mm = 1610 m3/ha; at 70 % application efficiency (assumed) gross 2300 m3/ha. For 0.1 ha: 230 m3, which A01/A06 water sources must be able to deliver; compare with household use before committing.

### 8.4 Daily log form (copy by hand)
Date | Time read | T (C) | Tmax | Tmin | Wind class (Table 1) | Rain mm | Snow depth mm | Notes (frost? dust? storm?) | GDD today | Running GDD. Provide one line per day; tally monthly.

### 8.5 Shelterbelt geometry
Protected distance downwind scales with height: planning rule "reduction felt out to roughly 10 H, useful out to 20-30 H" is quoted widely but **not verified this run; treat as unverified**. Arithmetic only: H = 8 m gives 80 m and 160 m (script); H = 12 m gives 120 m and 240 m. Spacing of rows, species and density must come from a forestry source (A06 siting chapter; unwritten here).

## 9. Inspection and tests
- Calibrate thermometer at ice point (4.1). Check gauge level with a plumb line.
- Re-run Table 2 for one cell by hand (worked example) before trusting a copy.
- After one full year, compare logged Tmax/Tmin with the monthly inputs used in planning; replace illustrative values.

## 10. Failure modes and troubleshooting
- Reading thermometer in sun or against a wall: reads high. Shade and move.
- Treating WCI as temperature for water pipes, soil, or engine: wrong; use air T for these.
- Using GDD monthly approximation in a cool spring: overstates or understates; use daily data.
- Hargreaves fails in strong dry wind or on irrigated oasis edges: raise estimate; observe actual crop wilting.
- Early autumn frost before maturity: choose shorter-season varieties; log frost dates (step 3).
- Gauge reads low in wind: shield, place away from structures but not on exposed hilltop.

## 11. Conditions of use
**Standard:** daily records, thermometer and gauge, Tables 2-4 as printed.
**Resource-constrained:** one reading per day, Table 1 wind estimate, monthly approximation of GDD, rain by container.
**Emergency (blizzard, power and fuel out):** use Table 3. Do not leave shelter for non-essential tasks below WCI -28. Travel only with a rope or guideline between buildings (a rope from door to barn is standard prairie practice; not validated here). See A01 cold-refuge heat budget.
**Last resort:** if no instruments exist, rely on Table 1 and on skin and breath cues (frost on eyelashes or nostril sticking implies very cold air); these are qualitative and unmeasured.

## 12. Maintenance
Check thermometer at the start of each winter; clear debris from gauge; renew log sheets yearly; store annual summaries (one page per year).

## 13. Resource use
Time: about 5 minutes per day. Materials: thermometer, can, ruler, paper, pencil. Compare irrigation volume in 8.3 with the water budget in A01/A06.

## 14. Environmental limits
Formulas assume level, open ground and 52 N latitude for Ra (recompute with local latitude, code lines in the script). WCI chart limits: T 5 to -45 C, V 5 to 80 km/h. Hargreaves assumes a well-watered short-grass reference.

## 15. Risks
Frostbite and hypothermia (Table 3), whiteout losing direction near buildings, heat stress for working animals (see A02), and crop loss in drought. This chapter is planning advice, not medical advice: frostbite first aid requires clinician-reviewed text (A03, pending).

## 16. Cross-references
A01 water and cold-refuge chapters; A02 draft power (hours of work, animal welfare in cold or heat); A03 first aid (frostbite and hypothermia, pending); A04 measurement tools; A06 water continuity and siting; A10 Ch2 unit conversions. B03 Ch2+ (planned, not written): sod and soil, crop sequence, grain storage, livestock overwintering, prairie fire, shelterbelts.

## 17. Planned B03 chapters (proposed, not yet fixed)
1 Seasonal budgets (this chapter); 2 prairie soils and sod-breaking; 3 dryland crops and rotations; 4 water on the plains (wells, dugouts, snow catch); 5 shelter and fuel on treeless ground; 6 livestock overwintering; 7 storms, prairie fire and travel safety; 8 settlement siting.

## 18. Sources and verification status
- Wind chill formula: Environment Canada 2001 as reproduced in jhanley.biostat.mcgill.ca/c609/material/CanadaWindChill.pdf (opened 2026-12-03). Primary ECCC technical page not opened: SECONDARY.
- Risk bands: canada.ca/en/services/environment/weather/severeweather/wind-chill-index.html (opened 2026-12-03): source-confirmed.
- Ra equations: author's knowledge of FAO-56; numerical check against FAO-56 Example 19 (fao.org X0490E chapter 4 page, partial values) at J = 274. Chapter 3 text not opened (fetch refused).
- Hargreaves coefficients: UNVERIFIED against an opened source.
- Tbase 5 C, Kc 0.8, snow-water ratio, boiling-point lapse, Beaufort ranges, shelterbelt distances, application efficiency: UNVERIFIED or assumed.
- All monthly climate inputs: ILLUSTRATIVE.

## 19. Verification status summary
Arithmetic: verified by script (every table cell). Method sources: partly confirmed (see 18). Physical test: none. Specialist review (agrometeorologist, forester, clinician for frostbite text): none. Print proof and paper walkthrough: not done.

## 20. Open items
Obtain Central Alberta station climate normals and frost dates (ECCC) to replace illustrative inputs; open FAO-56 Ch. 3 and Eq. 52; crop GDD and Kc values; shelterbelt reduction data; paper-only walkthrough; independent re-run of the script by a second person.
