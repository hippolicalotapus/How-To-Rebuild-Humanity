# C07 Chapter 2. Choosing crops and varieties by heat requirement in a cooled growing season

Status: DRAFT 2026-12-03. Not reviewed by an agronomist. Not field tested. Print proof pending. Tags: [S] read in a source on the date in section 21; [A] assumed; [U] unverified; [C] computed by script review/calc/C07_ch2_crop_gdd_calc.py (output review/calc/C07_ch2_crop_gdd_calc.out.txt).
Depends on C07 Ch1 (cooling arithmetic, monthly normals, interpolated daily curve). Cross-refs: A02 (agriculture, seed), B03 (prairie seasonal budgets), C05 Ch1 (ash), C10 (ecological collapse, planned).

## 1. Purpose
To let a reader in central Alberta decide, with a table and a pencil, which grain, oilseed, pulse and root crops can still ripen if the climate cools by a stated number of degrees, how much margin each has, and how to choose among varieties of the same crop by trial instead of by guess.

## 2. Principles
1. A crop ripens when it has accumulated a fixed amount of heat between sowing and maturity, not after a fixed number of days. The same crop needs about the same degree-days in a cool year and a warm one; the cool year has fewer to give [S, Montana MontGuide, below].
2. The heat available is the area under the daily temperature curve inside the safe window (last spring frost to first autumn frost). Cooling shortens the window at both ends and lowers the curve inside it, so loss is faster than the cooling figure suggests: in section 8, 1 C of cooling costs 219 of 1,840 GDD (12%) and 10 days of 137.
3. Earliness matters more than yield potential. When margin is thin, the earliest variety that still fills a grain beats a heavier but later one that freezes at the dough stage.
4. Spread risk across crops with different heat needs and frost tolerance; do not sow everything on one date or in one kind of plant.
5. Local trial results beat every table in this chapter. Tables here are Saskatchewan and Manitoba figures applied to Edmonton [A].

## 3. Prerequisites
Ch1 sections 5 to 8 (thermometer, log, degree-days). Ability to add a column of numbers. A seed supply of at least two varieties of each candidate crop.

## 4. Materials
Notebook; thermometer in shade box (Ch1 5.1); string and four pegs per plot; a bag or tin per variety, labelled in pencil on wood or card; a scale or measure to compare yield by volume or weight.

## 5. Tools and how to make them
Plot pegs and string: cut stakes 30 cm long, sharpen one end; stretch string for a 2 m x 2 m trial plot [A size]. Label stakes by carving or pencil. No manufactured part is needed. Daily temperature: Ch1 section 5; if no thermometer, use the date log in Ch1 5.4 and Table 3 below only by its days column.

## 6. Method: from cooling figure to a crop list
Step 1. Choose the cooling figure dT (C) from the local record (Ch1 section 18), never from rumour.
Step 2. Read the window length and the GDD (base 0 C) available from Table A (section 8). Interpolate linearly between rows by hand.
Step 3. Read the crop requirement from Table B (section 9): low end = early, favourable; high end = late, cool or wet conditions [S].
Step 4. Margin M = available GDD - required GDD. Positive at the high end of the range: sow normally. Positive only at the low end: sow earliest variety, earliest date, expect some loss, and keep 25% or more of the land in a safer crop. Negative at the low end: do not rely on it for grain; use as forage or green feed or drop it.
Step 5. Check days: window days must exceed the crop's days to maturity (Table 4) [S], but the GDD test is the stricter one in a cool season because days to maturity were measured in warmer conditions.

## 7. Formulas
7.1 Daily GDD with base b: g = max(0, (Tmax + Tmin)/2 - b); sum from sowing to the date of interest [S, Manitoba Agriculture; Montana MontGuide].
7.2 Conversion between bases for a run of N days all above both bases: GDD(b1) - GDD(b2) = N (b2 - b1) [exact identity; checked [C]: residual 0.0 in every row]. Example: Table A dT = 1, N = 127 days: GDD0 - GDD5 = 1,621 - 986 = 635 = 127 x 5 exactly [C].
7.3 Margin M = G_available - G_required. Fractional margin m = M / G_required.
7.4 Cooling that a crop can absorb: dT_max is the largest dT with G_available(dT) >= G_required; read from Table B or find by interpolating Table A.
7.5 Interpolation: dT_max = dT1 + (G(dT1) - G_req)/(G(dT1) - G(dT2)) x (dT2 - dT1).
Worked example (barley to maturity, low end 1,269): G(2.5) = 1,278, G(3) = 1,165. dT_max = 2.5 + (1,278 - 1,269)/(1,278 - 1,165) x 0.5 = 2.5 + 0.0398 = 2.54, matching the script value 2.55 [C].

## 8. Table A. Heat available in the sowing window, Edmonton monthly normals cooled by dT [C]
Window: start when the interpolated daily mean first reaches 8.59 C, end when it falls below 8.83 C after the peak. These two thresholds are calibrated so that at dT = 0 the window is 9 May to 22 September, the secondary figure in Ch1 section 6.4 [A]; the script gives 9 May to 23 September, 137 days.
| dT (C) | Start | End | Days | GDD base 0 | GDD base 5 |
|---|---|---|---|---|---|
| 0 | 9 May | 23 Sep | 137 | 1,840 | 1,155 |
| 0.5 | 12 May | 20 Sep | 131 | 1,721 | 1,066 |
| 1 | 14 May | 18 Sep | 127 | 1,621 | 986 |
| 1.5 | 16 May | 16 Sep | 123 | 1,524 | 909 |
| 2 | 20 May | 13 Sep | 116 | 1,404 | 824 |
| 2.5 | 24 May | 9 Sep | 108 | 1,278 | 738 |
| 3 | 28 May | 6 Sep | 101 | 1,165 | 660 |
| 4 | 4 Jun | 31 Aug | 88 | 957 | 517 |
Hand check dT = 0: mean temperature in the window = 1,840 / 137 = 13.4 C, between the window-end temperatures (8.6) and the warmest monthly mean (16.2), as it must be [C].
Limits: monthly normals interpolated to days (smooths real variation), no frost model (frost can fall on days with mean above 0), start and end proxies calibrated to a secondary source, one station (Edmonton airport), window ignores seed-bed moisture and soil temperature.

## 9. Table B. Heat required, seeding to maturity (base 0 C) and the cooling each crop absorbs
Requirements are from Saskatchewan field trials at Swift Current and Scott, 1993 to 1998, as published in the Montana State University MontGuide "Using Growing Degree Days to Predict Plant Stages" (read 2026-12-03). The range covers 95% of observations; low end for dry years, high end for wet [S]. Maturity = stage 8.9 (grain fully mature, drying down); dough = stage 8.5 (survives frost with reduced quality [U]).
| Crop and stage | GDD0 required | Largest dT at low end | Largest dT at high end |
|---|---|---|---|
| Barley, maturity | 1,269 - 1,522 | 2.55 | 1.50 |
| Barley, soft dough | 1,193 - 1,438 | 2.85 | 1.85 |
| Wheat (hard red), maturity | 1,538 - 1,665 | 1.35 | 0.75 |
| Wheat, soft dough | 1,434 - 1,556 | 1.85 | 1.30 |
| Oat, maturity | 1,483 - 1,738 | 1.60 | 0.40 |
| Flax, maturity (90% seed colour change) | 1,603 - 1,801 | 1.05 | 0.15 |
Margins at dT = 1 (GDD0 available 1,621): barley +352 to +99; wheat +83 to -44; oat +138 to -117; flax +18 to -180. At dT = 2 (1,404): barley +135 to -118; wheat -134 to -261 [C].
Reading: barley is the safest cereal by a wide margin; hard red wheat, oat and flax lose their margin between 0.75 and 1.5 C of cooling in a wet year. The MontGuide table also gives canola, mustard, pea, lentil, chickpea and sunflower stages; those rows were not transcribed this run [U].
Not used: the oat dough-stage row is printed "380-1625" in the source page, an evident typo; excluded.

## 10. Table 4. Days to maturity in Manitoba and comparison with the window
Days to maturity from Manitoba Agriculture, "Agricultural Climate of Manitoba" (read 2026-12-03) [S]: barley 60-90; oats 85-88; wheat 90-100; field peas 90-100; flax 85-100; buckwheat 80-90; lentils 85-100; early canola 73-83; potatoes 110-140; grain corn 110-120; sunflowers 120-130.
Window minus upper days (spare days) [C]:
| dT | Window (d) | Barley | Oats | Wheat | Field peas | Flax | Potatoes |
|---|---|---|---|---|---|---|---|
| 0 | 137 | 47 | 49 | 37 | 37 | 37 | -3 |
| 1 | 127 | 37 | 39 | 27 | 27 | 27 | -13 |
| 2 | 116 | 26 | 28 | 16 | 16 | 16 | -24 |
| 3 | 101 | 11 | 13 | 1 | 1 | 1 | -39 |
Caution: this test says wheat and flax survive to dT = 3 while Table B says they fail near 1; trust Table B. Days to maturity were measured in Manitoba conditions that are warmer than a cooled Edmonton. Potato and grain corn need their own heat measures (potato physiological days with a 7 C base, optimum 21 C [S, Manitoba]; corn heat units, earliest grain hybrids 2,200-2,400 CHU [S, Manitoba]); no Edmonton P-day or CHU computation is made here [U], and grain corn is not a sound planning crop for central Alberta even at normal climate [A].
Manitoba also states: cereals and canola need about 1,200 GDD above 5 C [S]; our Table A at dT = 0 gives 1,155 above 5 C inside the window, so on that rule even normal Edmonton is marginal for the slowest crops. This agrees with Table B only roughly; the two use different bases and sources [U].

## 11. Substitutions
No local thermometer: use the date log (Ch1 5.4) and Table A by the start and end dates. No scale: compare yield by filled volume of equal containers. No printed variety data: rank varieties by the observed date of heading and ripeness in the local trial (section 12).

## 12. Steps: variety trial that needs no statistics
1. For each crop, sow at least two and preferably four varieties on the same day in adjacent plots of equal size, same soil, same depth, same seed count.
2. Repeat the whole set on a second site (the other side of a slope or a different soil). Two repeats are the minimum for telling variety effect from patch effect [A].
3. Record dates of emergence, heading or flowering, soft dough, ripeness; first frost and its effect on each plot.
4. Rank varieties by ripeness date first, then by yield; keep seed from the earliest varieties that ripen fully in both repeats.
5. Save seed from the best 20 to 50 plants rather than the whole plot where that is practical (see planned seed-saving chapter) [A].
6. Next year sow the winners on most of the land and keep one trial plot for new material.
Worked example: four barley plots A to D at site 1 reach soft dough on 28 Jul, 3 Aug, 1 Aug and 9 Aug; at site 2 on 30 Jul, 5 Aug, 1 Aug, 11 Aug. Average rank of days (mean of two sites): A 29 Jul, B 4 Aug, C 1 Aug, D 10 Aug. A is earliest, 3 days ahead of C and 6 days ahead of B. If a cooling of 1 C is expected, section 8 says the window is 10 days shorter, so A is the variety with the safest margin.

## 13. Condition tiers
Standard: full trial, Table B margin test, multiple crops, two sowing dates.
Resource-constrained: one site, two varieties of barley and one of a pulse; use dates only.
Emergency: sow barley and any early pea or buckwheat that exists; sow as early as soil can be worked; accept low yield; keep all seed back for next year first and eat the rest [A].
Last resort: if seed is scarce, plant the earliest-maturing small grains in the warmest, most sheltered plot (south slope, lee of a wall); eat nothing needed for next year's seed until germination has been tested [A].

## 14. Inspection and tests
Germination test: 50 seeds on damp cloth at room temperature in a dish, count sprouts at 7 days; percent = sprouts/50 x 100. Reject below 80%, or sow 25% thicker if no other seed exists [A, thresholds unverified]. Record each result.
Plot inspection weekly: stage, frost damage (blackened leaves), lodging, disease.

## 15. Failure modes and troubleshooting
Late frost at flowering: sterile heads, empty grain. Early frost before dough stage: shrivelled grain. Wet cool summer: high end of the GDD range, delayed maturity. Cold soil at sowing: slow emergence; wait for a rise rather than sow into ice. Single-crop dependence: one frost removes the harvest. Seed from a frosted crop: test germination.

## 16. Maintenance
Keep the trial running every year; retire a variety after two failures; refresh seed supply by buying or swapping from far-away sources [U for practicality in a collapse].

## 17. Resource use and environmental limits
Land is the main resource; a trial of 2 m x 2 m plots x 4 varieties x 2 repeats = 8 plots x 4 m2 = 32 m2 per crop. Window length and heat are local; altitude and slope shift them (Ch1). At dT = 4 C the window (88 days, 957 GDD0) is below even the lowest dough-stage requirement in Table B (1,193) [C]; beyond about 3 C cooling no listed cereal can be planned on for grain.

## 18. Paper form (copy by hand)
Year | Crop | Variety | Seed source | Sow date | Emerged | Heading/flower | Soft dough | Ripe | First autumn frost | Yield (weight or volume) | Germination % | Keep seed? (Y/N)
Cooling log lines are in Ch1 section 18.

## 19. Risks and specialist review needed
Review by a prairie agronomist: Table B transfers Saskatchewan base-0 GDD to Edmonton; window calibration; frost tolerance by stage; seed germination thresholds; trial design. No health claim is made. Safe practice: never sow or eat seed treated with fungicide or insecticide dyes (unspecified compounds, toxic) [A].

## 20. Cross-references and open work
Needs next: seed saving and storage (C07 Ch3); potato, root and cabbage systems with P-day calculation (Ch4); cold frames and greenhouses (Ch5); grain drying (Ch6). Pulses, oilseeds and sunflower stage tables still to be transcribed from the MontGuide. A real daily Edmonton temperature series would replace the interpolation.

## 21. Sources and verification status
[S] Montana State University Extension, MontGuide "Using Growing Degree Days to Predict Plant Stages" (research of Miller and Brandt, Agriculture and Agri-Food Canada, Saskatchewan, 1993-98), https://extension-store.montana.edu/montguides/using-growing-degree-days-to-predict-plant-stages, read 2026-12-03 (tables transcribed from the fetched page).
[S] Manitoba Agriculture, "Agricultural Climate of Manitoba", https://www.gov.mb.ca/agriculture/weather/agricultural-climate-of-mb.html, read 2026-12-03 (days to maturity, crop base temperatures, 1,200 GDD rule, P-days, CHU).
[S] Monthly normals and growing season dates: see Ch1 section 21 (secondary).
Verification level: calculation-checked once by author script; hand checks of the interpolation example, the base conversion identity and the window mean. Not done: independent re-run, specialist review, field test, print proof. Figures: none this chapter.
