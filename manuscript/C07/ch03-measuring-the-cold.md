# C07 Chapter 3: Measuring the cold: the observing station, the log and the arithmetic of a cooled year

Volume C07 Chapter 3: Measuring the cold: the observing station, the log and the arithmetic of a cooled year. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run; see section 21. All arithmetic was run by `manuscript/C07/calc/ch03_calc.py` (output beside it, `ch03_calc.out.txt`).

How the A volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed plans; A02, A04, A06, A08 and A10 by their central Alberta library chapter, written "A04 (Vol 4) ch 3" and so on. Region: every worked table is for central Alberta (Edmonton International Airport monthly normals, about 53.3° N, 723 m, cold continental). The **method** works anywhere; the **numbers** do not. Section 12 shows how to build the same table for your own place, and gives a blank one. In the southern hemisphere, shift every date by six months and swap "north" and "south" wherever the text names a compass side.

## Purpose and when to use this chapter

Use this chapter to do four things:

1. **Build a small weather station** that gives honest readings (sections 5 and 6), or, if there is no thermometer, keep the frost dish and the five season dates that do the same job (section 7).
2. **Keep a log** that will still be readable and trusted in five years (section 8).
3. **Turn temperatures into the two numbers that matter**: the warmth a crop can collect (growing degree-days) and the cold a house must fight (heating degree-days), and from them the length of your growing season (sections 9 to 11).
4. **Know how much each degree of cooling costs you**, and how many years of log it takes before you can say the climate has changed (sections 12 to 14).

Use it early. Chapter 2 tells you to start the log in the first two hours; this chapter makes the log worth keeping. Chapters 4, 5 and 9 use the tables built here. If you have no thermometer and no time, read only section 7 and section 1, and start the dish tonight.

Nothing here needs anything but a pencil, a notebook and the ability to add and subtract. The arithmetic is spelled out with worked examples; if a worked number does not come out when you repeat it, the mistake is in your adding, not in the book.

## 1. Which part do I need?

Thermometer: sections 5, 6, 8. No thermometer: section 7, then 8. A log of some years: section 13. Twelve monthly means for your place: sections 9 to 12.

## 2. Safety warnings (read these first)

1. **Lime burns skin and eyes.** Lime wash (section 5.3) is made from slaked lime. Wear eye protection (glass spectacles, goggles, a clear face cover) and gloves or wrap the hands in cloth; wear long sleeves. Slaking lime gives off strong heat, spits and can scald. If lime gets in an eye, hold the eyelids open under gently running clean water for at least 15 minutes `[UNVERIFIED duration, general first-aid practice; see A01 ch 8]` and keep flushing on the way to any trained help. Never rub the eye. Lime on skin: brush off dry lime first, then wash with plenty of water. Making and slaking lime is described in A04 (Vol 4) ch 3; follow its safety text. Keep lime and wash away from children and animals, and never in a food or drink container.
2. **A broken thermometer.** Old thermometers may contain mercury, which is poisonous. If one breaks: keep children and animals out; do not use a broom or a vacuum (they spread it); open windows; pick up the beads with stiff paper into a closed jar with a lid; keep it away from people, food and the stove. Do not heat it. Treat a red-liquid thermometer as lower-risk but still do not put it in the mouth `[UNVERIFIED: general precaution]`.
3. **Frost-night walks.** Going out at dawn to read the dish on ice or frozen ground is a fall risk. Put the dish and the shelter where the path to them is clear, marked and kept free of ice (A01 ch 8 for cold injury; B01 ch 3 for clothing).
4. **Never put a candle, lamp or stove inside the shelter** to "keep it from freezing". The shelter must read the true air temperature.
5. **Do not let the log decide who eats.** The log guides planning. It must not be used to withhold food from a person who is hungry today (chapter 7).

## 3. Prerequisites

A07 ch 10 (weather record, day count), ch 4 (fixed points of a thermometer), ch 2 (arithmetic) and ch 12 (durable records); A04 (Vol 4) ch 3 (lime) and ch 1 (tools); C07 ch 1 section 7.2 (the test for a run of years) and ch 2 (the log starts there). Chapters 4, 5 and 9 use the tables built here. B03 and B02 drafts use the same degree-day method and are cited, not copied.

## 4. Materials and what stands in

| Need | Good | What stands in |
|---|---|---|
| Thermometer, readable to 1 °C or better, plus a **spare** | Glass liquid-in-glass thermometer with a scale in degrees; best of all a minimum-maximum thermometer | A salvaged room, oven or fridge thermometer; a dial thermometer (less steady; check often) |
| Shelter box | Wood slats, white coat | Pottery or tin box with the bottom out and slits cut; a wooden crate with louvres of split sticks; a thatched cone |
| White coat | Lime wash (section 5.3) | Whitewash of chalk and water with flour paste; white clay slip; pale paint. Any pale, matt, non-metal coat |
| Notebook, pencil | Bound book, graphite pencil (does not fade or run) | Folded sheets sewn together; charcoal stick |
| Shallow dish | Saucer or plate with 2 cm of water | Any clean flat lid |
| Watch or clock | To read at the same times each day | A sun mark (a stick whose shadow reaches a fixed stone at a fixed time of day; A07 ch 10) |

## 5. The station: where to put it and how to build the shelter

### 5.1 The site

A reading is only worth keeping if it is the same kind of reading every day, from the same place. Choose the place once and do not move it. If you must move it, write the date and the reason in the log, and read both places side by side for at least a month.

The site should be:

- on **level ground** with **short grass or the ordinary ground cover** of your land, not bare earth, gravel, a path or a roof;
- **not in a hollow** (cold air pools there and reads low on still nights) and **not on a steep slope** (WMO guide, page read 2026-12-05);
- **well away from trees, buildings, walls and fences**, which block the sky, hold heat and shelter from the wind. As a working rule, at least twice the height of the nearest tall thing away from it, and four times is better `[UNVERIFIED for temperature; the WMO text read gives that rule for rain gauges only]`;
- **away from heat sources**: chimneys, stove pipes, warm walls, compost heaps, a water trough, a pond;
- **near enough to reach in the dark, in snow, on a bad morning**: within about 50 m of the door `[UNVERIFIED: a practical rule of this volume]`. A site that is too far is not read.

Keep the station on the land whose frosts you need to know, not on the warm corner by the house, which hides the frosts that kill the crop.

### 5.2 The shelter box (a Stevenson-type screen)

**Why a shelter.** Direct sun on a thermometer bulb makes it read several degrees too warm; a clear night makes a bulb in the open read too cold, because it loses heat to the sky. A white, ventilated box keeps the sun and the sky off the bulb and lets the air move through. Without it, readings cannot be compared from year to year.

**Dimensions** (a design for this volume; no source gives them `[UNVERIFIED]`):

| Part | Size |
|---|---|
| Inside of the box | about 30 cm wide, 30 cm deep, 40 cm high |
| Slats, left and right and back | 8 cm wide boards or split laths, sloping down and outward, with a 1 cm gap between each and the next |
| Floor | slats with 1 cm gaps, or a board with many holes |
| Roof | two layers with an air gap of about 3 cm between them, sloping so that rain and snow shed outward; overhang of about 5 cm all round |
| Door | on the side away from the sun at noon: **north side in the northern hemisphere, south side in the southern**. A slatted door that opens downward or sideways |
| Legs or post | so that the bulb is **1.2 to 1.5 m above the ground** `[UNVERIFIED: the WMO figure 1.1 labels 1.5 m; the draft rule is 1.2 to 1.5 m]` |
| Paint | white inside and out |

Fix it so that the wind cannot blow it over. Hang the thermometer by a loop of string from a nail in the middle of the box, so that the bulb is in the middle of the air space and touching no wood. A second, spare thermometer lies flat on a shelf in the same box.

**Deep snow** reflects sunlight and chills the air. If the box is near the snow, raise it or dig a clear space, and note the depth in the log.

### 5.3 The white coat: lime wash

Mix **slaked lime and clean water to the thickness of thin cream**. Slaking and its dangers are in A04 (Vol 4) ch 3. Put on two thin coats, not one thick one, and let each dry. Renew the coat every year before the dark season, or whenever it looks grey or flakes. Safety is in section 2, item 1. If lime is not to be had, use a white substitute from the table in section 4; chalk wash is safer to handle.

### 5.4 The frost dish

A shallow dish of water set outside at dusk, and looked at at dawn, is a minimum-temperature indicator that needs no instrument.

1. At dusk, put about **2 cm of clean water** in a saucer or plate. A glass or clear plastic dish is best; it shows the ice clearly.
2. Stand it on a **board or flat stone on the open ground**, on the same spot every time, under open sky, not under a tree or eave.
3. At dawn, look at the water. Write one of three words: **no ice**, **skin** (a thin film or a few needles), or **solid** (a crust that does not break at a touch).
4. Empty and refill the dish each evening. If rain or snow filled it, tip some out so it is shallow again.

What the dish tells you: whether the ground-level air fell to freezing during the night. That is the **frost that kills crops**, and it can happen on a night when a thermometer in a shelter 1.2 to 1.5 m up reads a degree or more above zero. On a still clear night, the air near the ground is colder than the air at the shelter `[UNVERIFIED as to size; your log will show it]`. For that reason the dish is not a poor man's thermometer: it is a different and, for crops, important measurement. If you have both, keep both, and write both.

## 6. The thermometer: reading it, checking it and what the readings mean

### 6.1 Reading it

1. Read at the **same times every day**. Two times are the least that work: **just after sunrise** (near the coolest part of the day) and **in the middle of the afternoon** (near the warmest), about 14:00 to 15:00 local solar time `[UNVERIFIED as timings; the log should record the actual clock or sun-mark time]`.
2. Open the door only long enough to read; stand with your back to the sun; do not breathe on the bulb; read at eye level so that you are not looking up or down at the scale.
3. Write the figure at once, in pencil, to the nearest whole degree (or half degree if the scale allows).
4. If a **minimum-maximum thermometer** can be had, read it once a day at the same hour in the morning, write both marks, and reset it. It gives the day's true extremes and so a far better daily mean (section 9.2).

### 6.2 What the daily mean is

The number the arithmetic wants is the day's **mean temperature**. With a minimum-maximum thermometer, the best simple estimate is half the sum of the day's highest and lowest: (highest + lowest) ÷ 2. With two readings a day, the mean of the two is a **rough substitute**; the error can be a few degrees, because the readings may not fall at the true low and high `[UNVERIFIED size]`.

**How to find your own error.** On one clear and one cloudy day in each season, read every 3 hours for 24 hours (eight readings) and compare their average with the average of your two usual readings. Invented example: 2, 1, 4, 9, 12, 11, 7 and 4 °C average 6.25; a sunrise 1 and an afternoon 12 average 6.5, so the two-reading method read 0.25 °C high. If the error is steadily one way over several days, subtract it and say so in the log.

### 6.3 Checking the thermometer at the ice point

A thermometer can read wrong from the day it is made, or drift with age or after a knock. The simple, safe check is melting ice.

1. Fill a clean cup with **crushed ice from clean water**, packed to the top.
2. Add just enough clean cold water to fill the gaps, so that the ice floats and the cup is a slush of ice with a little water. Do not add so much water that the ice is a few lumps in a cup of water.
3. Stir. Put the bulb in the middle of the slush, **not touching the sides or bottom**, and leave it for about 3 minutes `[UNVERIFIED time]`. Stir again, and read.
4. Melting ice with water is at **0 °C**. If your thermometer reads 0, it is right at that point. If it reads something else, write down the difference: that is its **ice-point error**.

**Worked example** (invented). The thermometer reads +1.5 °C in melting ice. It reads about 1.5 °C too high near zero, so subtract 1.5 from each reading near that temperature. A reading of 11.0 is then taken as about 9.5 °C. This correction is certain only near 0 °C; at 11 °C the error may be a little different. Check against a second thermometer on a day in each season, in the shelter, side by side; if the two differ by more than 1 °C, one of them is wrong and a third reading decides (A07 ch 4).

Do the ice-point check **at the start and again every autumn**, and after any knock or fall. The boiling-point check described in some books is not used here: it needs a correction for altitude and weather, and scalds. Where an accurate thermometer is available, it is a reference: keep it dry and wrapped, use it only for checks.

**Making a thermometer.** This volume does not attempt it; A07 ch 4 gives the fixed points. Use section 7 if there is none.

## 7. With no thermometer: the frost dish and the five season dates

The frost dish (section 5.4) gives you the frost log. The five season dates give you the warmth of the year. Write each date every year, **from the same sources every year**:

1. **Last spring frost**: the last morning with a skin or solid ice on the dish.
2. **First leaf** on one named tree (the same tree every year; name it in the book).
3. **Ice-out**: the day the ice goes out of one named pond, lake or stretch of river.
4. **First autumn frost**: the first morning with ice on the dish after the summer.
5. **First snow that stays**: the first day the snow does not melt away within a day.

Also count the **days with ice on the dish in June, July and August** (zero in a normal year in most temperate places), and note the day the first crop comes up and the day it ripens or fails (chapter 4).

**The size of the cooling from the dates.** If you know the normal dates from the oldest farmers (chapter 1, section 7.2), add the days by which the last spring frost came later and the first autumn frost came earlier. At Edmonton, each 9 or 10 days of lost season corresponds to about 1 °C (table in section 11) `[UNVERIFIED; central Alberta only]`. **Worked example** (invented dates): normal last frost 12 May, this year 22 May, a loss of 10 days; normal first autumn frost 15 September, this year 4 September, a loss of 11 days. Together 21 days; 21 ÷ 9.5 is about 2.2 °C. Your own place has a different figure per degree, which section 12 shows how to find. Until then, treat the answer as an alarm, not a measurement.

## 8. The log

### 8.1 What goes in it, and how often

**Every day** (a minute): date and day number (A07 ch 10); morning reading and afternoon reading (or minimum and maximum); dish result; sky (clear, hazy, cloud, rain, snow); wind (calm, light, strong); one word on anything odd.

**Every week:** the sum of the week's daily means; the number of frosts; the week's growing degree-days (section 9.1). Check that no day is missing and that the readings are not obviously wrong (a reading of 25 °C in a cold week means a slip).

**Every month:** the monthly mean (sum of daily means ÷ number of days) and the month's total of growing degree-days and heating degree-days. Compare with the same month of earlier years.

**Every season and event:** the five dates (section 7), sowing date, date each crop came up, flowered and ripened or failed, harvest date, yield (kg harvested per kg sown), and the reason for every failure (cold, drought, hail, pests, late sowing). **Stores** (food, seed, fuel) are in the same book on a separate page (chapter 7).

### 8.2 The form

Copy it by hand on a page of the book, or rule a page:

```
Year ____  Site ____  Elevation ____ m  Thermometer: own error ____ (checked on ____)
Frost dates: last spring frost ____ ; first autumn frost ____
Days with ice on the dish: June ____  July ____  August ____
Season dates: ice-out ____  first leaf ____  first snow that stays ____
Sowing ____  up ____  flowering ____  ripe ____  harvest ____  yield ____ kg per kg sown

Day | date | morning | afternoon | (or min | max) | mean | dish | sky | wind | note
```

Keep the monthly total beneath each month's last day. Rule a second form for stores.

### 8.3 Keeping the log safe

- **Two copies, two buildings.** At the end of each week copy the week's lines into the second book; it lives in a different building (a fire destroys one).
- **Pencil, not ink,** unless you have ink that does not run (A07 ch 12). Do not erase a wrong figure: strike a line through it and write the right one beside it with the date. A log with visible corrections is more trusted than one that looks perfect.
- **One keeper, one deputy.** Name both, in the book. The deputy reads the thermometer when the keeper is away or sick and signs the line. If the keeper changes, write the date and the new name.

## 9. The arithmetic of heat: degree-days

### 9.1 Growing degree-days

A plant grows only when the day is warmer than a certain temperature, its **base**. Below the base it waits. Above, it grows roughly in proportion to the excess. The warmth a crop collects over a season is the sum of the daily excess.

For one day: **growing degree-days = the day's mean temperature minus the base, or zero if that is negative.** This chapter uses a **base of 5 °C**, a common choice for cool-season crops `[UNVERIFIED as the right base for each crop; Alberta Agriculture's page was not readable this run; chapter 4 uses each crop's own base]`. The text says GDD5 when the base is 5 °C and GDD0 when it is 0 °C.

**Worked example 1.** Three days with means of 9, 4 and 12 °C. GDD5 = (9 − 5) + 0 + (12 − 5) = 4 + 0 + 7 = **11**. If each day were 1 °C colder (8, 3 and 11), GDD5 = 3 + 0 + 6 = **9**. One degree off took 2 of 11, which is 18 %. The cooler a day already is, the larger the share lost. That is why the loss falls hardest at the two ends of the season.

**Worked example 2, from a maximum and a minimum.** A day with highest 14 and lowest 2 °C has mean (14 + 2) ÷ 2 = 8, and GDD5 = 8 − 5 = **3**. A day with highest 9 and lowest −1 has mean 4, and GDD5 = **0**, although part of that day was above 5 °C. The method undercounts a little on days that swing across the base; it is the standard rough method and is good enough for comparing years.

**Changing the base.** If every day in a run of *N* days has a mean above both bases, then GDD(base 0) − GDD(base 5) = *N* × 5 exactly. Example: ten days all at 12 °C give GDD0 = 120 and GDD5 = 70, and 120 − 70 = 50 = 10 × 5. Use it to move a crop's figure from one base to another only for days that are warm enough to be above both bases; for cold days the shortcut is wrong.

### 9.2 Heating degree-days

A house needs heat in proportion to how far the outside is below the temperature wanted inside, added up over the year. For one day: **heating degree-days = 18 °C minus the day's mean, or zero if that is negative.** (The 18 °C base is a convention `[UNVERIFIED]`.) **Example:** days at 12, 5, −8 and 19 °C: 6 + 13 + 26 + 0 = **45**.

**A useful fact.** Where *every* day of the year is below the 18 °C base, each degree of cooling adds exactly **365** heating degree-days a year (one per day). At Edmonton, where no day reaches 18 °C in the normal year, 2 °C of cooling adds 730. In a warmer place, days above 18 °C contribute nothing before and after, so the gain per degree is a little less than 365 (see the mild-place example in section 12). The use of this figure for fuel is in chapter 9.

## 10. From twelve monthly means to a daily curve

Often the only record available is twelve monthly mean temperatures (an almanac, an old farm diary, a weather book). That is enough to build the tables of this chapter.

### 10.1 The method

1. **Write the twelve monthly means** in a column (section 12 has the blank table).
2. **Place each at the middle of its month.** Count days from 1 January as day 0. The middle days are: 15.5, 45, 74.5, 105, 135.5, 166, 196.5, 227.5, 258, 288.5, 319 and 349.5 (a year of 365 days, no leap day).
3. **Join the points with straight lines.** Between two neighbouring months the temperature changes by the same amount each day: daily change = (later month's mean − earlier month's mean) ÷ (days between the two middles).
4. **Subtract the cooling** from every day's value to get the cooled curve.
5. **Add up** the growing degree-days (section 9.1) and heating degree-days (section 9.2) over the year, and count the longest run of days with a mean at or above 5 °C.

Doing step 5 for all 365 days takes about two hours by hand. The shortcut in 10.3 gives nearly the same answer with 37 days.

### 10.2 Worked example: one stretch of the curve (Edmonton)

June mean 14.1 °C (day 166), July 16.2 °C (day 196.5). Change per day = (16.2 − 14.1) ÷ (196.5 − 166) = 2.1 ÷ 30.5 = 0.0689 °C. On day 181 (15 days after mid-June): 14.1 + 0.0689 × 15 = **15.13 °C**. At a cooling of 1 °C the day is 14.13 °C, whose GDD5 is 9.13, against 10.13 before: one degree-day lost for that day, as any warm day does.

**Where the curve crosses 5 °C.** April mean 3.5 (day 105), May mean 10.1 (day 135.5). The curve passes 5 °C after (5 − 3.5) ÷ (10.1 − 3.5) = 0.227 of the way, which is 0.227 × 30.5 = 6.9 days after day 105, so on day 111.9: about 22 April. In autumn, September 10.3 (day 258) to October 3.4 (day 288.5): (10.3 − 5) ÷ (10.3 − 3.4) = 0.768 of the way, 23.4 days after day 258, so day 281.4: about 9 October. The run between them is 281.4 − 111.9 = **169.5 days**, in agreement with the 169-day figure in the table of section 11.

### 10.3 The 10-day shortcut

Take every tenth day (day 5, 15, 25 and so on, 37 values for the year). For each, work out the day's growing degree-days. Add them and **multiply by 10**. In the Edmonton test, the 10-day step gave 1,211 against 1,213 for the full daily sum (normal), 1,048 against 1,048 (1 °C cooler) and 890 against 892 (2 °C cooler), so a 10-day step is accurate to about 2 degree-days of 1,200 (0.2 %) there. A 15-day step was off by 8. Use 10 days or less, and check your own place by one full sum.

### 10.4 The one-harmonic hand check

With warmest monthly mean *W* and coldest *C*: *Tm* = (*W* + *C*) ÷ 2 and *A* = (*W* − *C*) ÷ 2. The warm-season length with cooling *dT* is about *L* = (365 ÷ π) × (π − arccos((*Tm* − *dT* − 5) ÷ *A*)) days, with arccos in radians and the bracket between −1 and 1 (A07 ch 2). Edmonton: *Tm* = 1.95, *A* = 14.25; at no cooling the bracket is −0.214, arccos is 1.787, π − 1.787 = 1.355 and *L* = 157 days, against 169 from the full curve. A cosine is not the shape of a real year, so use this only to **catch a slip** (a difference over about 20 days means a mistake) and for the **trend**: 157, 149, 140 and 122 days at 0, 1, 2 and 4 °C.

## 11. Table: what each degree of cooling costs (central Alberta)

Computed from the monthly means of section 10 by the daily curve, with every month cooled by the same amount (script `ch03_calc.py`, part C). Input temperatures are a secondary copy of the Edmonton normals and have not been compared with the national climate service `[UNVERIFIED]`.

| Cooling (°C) | GDD5 (°C-days) | Share of normal | Heating degree-days (base 18) | Extra heating | Warm days (mean 5 °C or more) | Warmest daily mean (°C) |
|---|---|---|---|---|---|---|
| 0 | 1,213 | 100 % | 5,680 | 0 % | 169 | 16.2 |
| 0.5 | 1,130 | 93 % | 5,862 | +3.2 % | 165 | 15.7 |
| 1 | 1,048 | 86 % | 6,045 | +6.4 % | 160 | 15.2 |
| 2 | 892 | 74 % | 6,410 | +12.9 % | 152 | 14.2 |
| 3 | 746 | 61 % | 6,775 | +19.3 % | 142 | 13.2 |
| 4 | 608 | 50 % | 7,140 | +25.7 % | 134 | 12.2 |
| 5 | 479 | 39 % | 7,505 | +32.1 % | 124 | 11.2 |
| 6 | 361 | 30 % | 7,870 | +38.6 % | 112 | 10.2 |
| 7 | 257 | 21 % | 8,235 | +45.0 % | 97 | 9.2 |
| 8 | 166 | 14 % | 8,600 | +51.4 % | 83 | 8.2 |

**The cost of each next degree** (the same computation):

| Step | Growing degree-days lost | Warm days lost | Extra heating degree-days |
|---|---|---|---|
| 0 to 1 | 165 | 9 | 365 |
| 1 to 2 | 156 | 8 | 365 |
| 2 to 3 | 147 | 10 | 365 |
| 3 to 4 | 138 | 8 | 365 |
| 4 to 5 | 129 | 10 | 365 |
| 5 to 6 | 118 | 12 | 365 |
| 6 to 7 | 104 | 15 | 365 |
| 7 to 8 | 90 | 14 | 365 |

**How to read it.** The first degree costs the most warmth (165 of 1,213, about one-seventh) and nine warm days. Each later degree costs less warmth but takes the season shorter faster, because less is left. The heating cost per degree stays the same (365). The warm-days column is irregular by a day or two (straight lines between months); do not read one step too closely.

**A check you can do in your head.** The degree-days lost for the first degree are about equal to the number of warm days, because each warm day loses about one degree-day when cooled by 1 °C. At Edmonton there are 169 warm days before and 160 after, so the loss must lie between 160 and 169; the computed 165 does. If your own table fails this check, look for an adding mistake.

## 12. Your own table, and a blank to fill in

### 12.1 Method (a few hours at a table, once)

1. Get twelve monthly means for your place from the best source you have: your own log (at least a year), an old farm diary, a weather book. Write the source and the years.
2. Fill the **blank table** below, row 0 only: for each month write the mean and the month's middle day (section 10.1).
3. Build the daily curve (section 10) at steps of 10 days.
4. Total the growing degree-days (base 5, or the base of your crops) and the heating degree-days (base 18), and find the warm-day count.
5. Repeat with every day lowered by 1 °C, then 2 °C, 3 °C, 4 °C. (Between 0 and 1 °C only, a quarter-degree lets you see the shape.)
6. Check each row with the head check in section 11, and check row 0 against the one-harmonic estimate (section 10.4).

```
Place ____  Elevation ____ m  Source of monthly means ____  Years ____
Month:  J   F   M   A   M   J   J   A   S   O   N   D
Mean:  ___ ___ ___ ___ ___ ___ ___ ___ ___ ___ ___ ___
Mid-day: 15.5 45 74.5 105 135.5 166 196.5 227.5 258 288.5 319 349.5

Cooling (C) | GDD5 | % of row 0 | HDD18 | extra heating % | warm days | warmest daily mean
0           |      |  100       |       |  0              |           |
1           |      |            |       |                 |           |
2           |      |            |       |                 |           |
3           |      |            |       |                 |           |
4           |      |            |       |                 |           |
```

### 12.2 A worked example for an invented mild place

An invented place with monthly means 2.0, 3.0, 6.0, 10.0, 14.0, 17.0, 19.0, 18.5, 15.0, 10.0, 5.0 and 2.5 °C gives (script, part F) GDD5 of 2,116, 1,870, 1,638 and 1,421 at cooling of 0, 1, 2 and 3 °C, and heating degree-days of 2,877, 3,210, 3,575 and 3,940; warm days 254, 239, 225 and 211. One degree costs it 12 % of its warmth (Edmonton 14 %) and 15 warm days (Edmonton 9). Its first degree adds 333 heating degree-days, not 365, because 51 days of the normal year have a mean above 18 °C and add nothing. Every place has its own numbers: build yours.

## 13. Reading the log: how many years make a trend

Weather varies by itself. Two summers can differ by a degree or two with no lasting change at all (chapter 1, section 7). The trend is read by comparing a **run of recent years** with a **run of earlier years**.

**What the arithmetic says.** Suppose the monthly mean varies from year to year by about 1 °C (an assumed spread `[UNVERIFIED]`; your own log will show yours). The average of *n* years then has an uncertainty of about 1 ÷ √*n*: for 1 year, 1.0 °C; for 3, 0.58; for 5, 0.45; for 10, 0.32. A difference between a recent 3-year average and an earlier 5-year average has an uncertainty of about √(1/3 + 1/5) = 0.73 °C; with 10 earlier years, 0.66 °C. So **a difference smaller than about 1 °C between a few years and a few years is not safe evidence on its own**; a difference of 1.5 °C or more, in every one of the recent years, is.

**The working rule of this volume** (the same as chapter 1, section 7.2):

1. Keep **at least five years** of earlier figures if you can, and use the warmest month's mean temperature or the season's GDD5.
2. Find the lowest earlier year. Each autumn compare the new year with it.
3. One year below it is a warning; two running is real; three running means plan for it to continue.
4. The **size of the cooling** is the mean of the earlier years minus the mean of the recent years, entered in the table of section 11 or your own.

**Worked example** (invented). Earlier July means of 15.1, 15.8, 14.9, 16.2 and 15.5 °C sum to 77.5: mean 15.5, lowest 14.9. Recent Julys of 14.4, 14.1 and 14.6 are each below 14.9: three years running. Their mean is 43.1 ÷ 3 = 14.37, so cooling is 15.5 − 14.37 = about **1.1 °C**: row 1 of the table, about a seventh of the season's warmth and nine warm days at Edmonton. A figure this close to the uncertainty above is a reason to act on the cheap steps of chapter 1 and keep logging, not to stake the harvest on it.

Do not read one cold week or month as a trend, nor one warm year as the end (chapter 10).

## 14. The limits of the method

1. **One station.** The table is the monthly means of one airport at 723 m. Your land differs in height (each 100 m of height is cooler by roughly half a degree to a degree `[UNVERIFIED]`), aspect, shelter and soil. Build your own table.
2. **Equal cooling in every month is assumed.** A volcanic or smoke cooling is probably stronger in summer than in winter `[UNVERIFIED]`, and cooling from another cause may be stronger in winter. The log shows which; if summer has cooled more than winter, the growing cost is worse and the heating cost is less than the table says.
3. **Straight lines between months understate** the real day-to-day swings. The daily curve misses cold snaps and warm spells, and frost counts are not modelled. Growing degree-days are somewhat off; **frost frequency can matter as much as the mean**.
4. **Haze and sun.** Dim sunlight, haze and cloud reduce growth in ways that temperature does not show. A year with a normal mean but a dim sky can still fail.
6. **Bases are conventions.** 5 °C and 18 °C are rough choices; chapter 4 gives crop bases.
7. **The two-reading mean can be off by degrees.** Measure your own error (section 6.2).
9. **The tables have not been checked** against the national climate service, against published degree-day totals, or against any field record `[UNVERIFIED]`.

## 15. Failure modes and troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Readings 3 °C or more above a neighbour's, or well above your own dish | Thermometer in the sun, by a wall, too low | Move and re-shelter; compare for a month (section 5) |
| Thermometer will not read 0 in melting ice | Instrument error | Subtract the error; or use the spare (section 6.3) |
| Two thermometers differ by 1 °C or more | One is wrong | Ice-point check both; a third decides |
| A gap in the log | Keeper ill, away, or forgot | Write "not read" (not a guess), name the deputy; do not fill in later |
| GDD far below the table at the same cooling | Instrument bias, or the curve understates | Recompare thermometers; use your own log |
| Crop fails in a year with a good mean | Frost at a bad moment, dim sky, wet | Read the frost dates and the sky line, not the mean (section 14) |
| Log lost in a fire or flood | One copy only | Copy weekly to the second book (section 8.3) |

**Failure modes of the whole method:** a shelter too sunny or open; one instrument only; no check at the ice point; moving the station without a note; tidying figures; a log of one or two years trusted as a trend; mistaking one cold year for the cooled climate, or the reverse; using the Edmonton table in another region.

## 16. What NOT to do

- Do not change the place or the time of reading without a note in the log.
- Do not guess a missing day; write "not read".
- Do not rub out figures. Do not use the Edmonton table for your own land, or one season's log to say what the climate is.
- Do not put the thermometer on a wall, in the sun or indoors.
- Do not use boiling water to test the thermometer; it scalds and needs an altitude correction.

## 17. Inspection, maintenance and variants

**Daily** read and write. **Weekly** total and copy to the second book. **Each autumn:** ice-point check; compare with the spare; renew the white coat; check the shelter's door, slats, roof and fixing; fill in the card of chapter 1. **Each spring:** clean the shelter, refill the dish, rule the new form.

**Standard:** thermometer, spare, shelter, two people, a second book. **Resource-constrained:** any pale ventilated box, two readings a day, the dish and the five dates, the Edmonton table as a rough guide only. **Emergency:** the dish and the five dates, two minutes a day; the line "ice on the dish, yes or no" is the one that must not be dropped.

## 18. Quick-reference card (copy by hand; print at one page)

```
MEASURING THE COLD   (C07 ch 3)

STATION   level, short grass, no hollow, away from walls and trees
          box: white, slatted, roof with air gap, door to the pole-side
          away from the sun (north in north hemisphere)
          bulb 1.2 to 1.5 m up, touching no wood
          second thermometer in the box; spare kept dry
READ      same times daily: just after sunrise; mid-afternoon
          (or read a min-max thermometer once, then reset)
          write at once, in pencil; "not read" if missed
DISH      2 cm water in a saucer on a board in the open at dusk
          dawn: no ice / skin / solid
ICE POINT crushed ice + a little water, stir, bulb in middle,
          wait 3 min, read: should be 0. Write the error.
          Do it at the start and every autumn.
DAY MEAN  (highest + lowest) / 2
GDD5      mean minus 5, or 0 if below
HDD18     18 minus mean, or 0 if below
FIVE DATES last spring frost / first leaf / ice-out /
          first autumn frost / first snow that stays
TREND     5 earlier years least. 1 year below the lowest = warning,
          2 = real, 3 = plan for it to last.
COOLING   mean of earlier years - mean of recent years
          (or days lost / about 9 to 10 days per C at Edmonton)
EDMONTON  1 C = -165 GDD5 (-14 %), -9 warm days, +365 HDD (+6.4 %)
          2 C = -321 GDD5 (-26 %), -17 days, +730 HDD (+12.9 %)
          4 C = -605 GDD5 (-50 %), -35 days, +1,460 HDD (+25.7 %)
COPY      weekly, to a second book in a second building
LIME      eyes and skin burn: protect, flush 15 min with clean water
NEVER     move the station unrecorded, tidy numbers, guess a day
```

## 19. Cross-references

A01 ch 8; A04 (Vol 4) ch 1 and ch 3; A07 ch 2, ch 4, ch 10, ch 12; A08 (Vol 8) ch 3; B01 ch 3; B02 and B03 drafts; C07 ch 1 (section 7.2), ch 2, ch 4, ch 5, ch 7, ch 9, ch 10, ch 11, ch 12.

## 20. Figure list (plain descriptions for the illustrator; no figure files yet)

1. **Figure C07-F01 (exists as a draft)**: growing degree-days and heating degree-days against cooling, from section 11. Two lines on one page, with the cooling in °C along the bottom, the GDD falling and the HDD rising. Existing draft: `development/illustrations/C07/C07-F01-gdd-hdd-vs-cooling.svg` (not print-proofed).
2. **Thermometer shelter.** Front and side view of the box on a post, with the dimensions of section 5.2 marked: 30 cm wide and deep, 40 cm high, bulb 1.2 to 1.5 m above short grass, slats sloping down and out, double roof with an air gap, door away from the sun, and a thermometer hanging in the middle.
3. **Frost dish.** A saucer on a board on the ground, three small pictures: no ice, a skin, solid ice, with the words.

4. **Daily curve from twelve points.** A yearly graph with twelve dots at mid-month and straight lines joining them; the line at 5 °C; the warm days shaded; the same curve lowered by 2 °C with the lost area hatched.
6. **Ice-point check** and **log page**: a cup of crushed ice with a thermometer in the middle, and a ruled page with the headings of section 8.2.

## 21. Sources, verification notes and what was not done

**Safety-critical items first (all `[UNVERIFIED]` unless stated):**

1. **Lime safety (sections 2 and 5.3).** The 15-minute flush of the eyes and the steps for skin are general first-aid practice, not checked against a source this run, and not compared with A01 ch 8 or A04 (Vol 4) ch 3. The verifier must check that nothing here is weaker than those chapters.
2. **Mercury thermometer breakage (section 2).** General precaution only; no source was read. Must agree with A01 ch 8 and A03.
3. **The ice-point check** is a standard method; the wait of about 3 minutes and the packing of the cup are not from a source `[UNVERIFIED]`. The statement that melting ice with water is at 0 °C is standard physics (A07 ch 4).
4. **Shelter height 1.2 to 1.5 m and siting.** Read in the WMO Guide (WMO-No. 8, a copy on weather.gov, page read 2026-12-05, first 100,000 characters only): level ground; short grass or a surface representative of the locality; not on a steep slope or in a hollow; well away from trees, buildings, walls and obstructions; figure 1.1 labels 1.5 m at the screen. **Not read:** the stated height range, the door direction and the distance rule for temperature screens. The dimensions of the box and the 50 m reach rule are this volume's design.
5. **The 5 °C and 18 °C bases** are conventions, not sourced; the Alberta Agriculture page that would have given the crop base could not be read (robots refusal).
6. **Edmonton monthly means** are a secondary copy (as reproduced on a Wikipedia page by the draft's author on 2026-12-04, said to derive from Environment and Climate Change Canada). Not compared with the national climate service. The normal-year 5,680 heating degree-days was not compared with a published value. The "9 or 10 days per degree" rule is derived from this table alone.
7. **The 1 °C year-to-year spread** (section 13) is assumed to show the arithmetic; the "5 years least" rule is carried from the drafts (chapter 1) and is a planning rule, not a statistical result.
8. **The temperature difference between the dish and the shelter on clear still nights**, the **cooling per 100 m of height** and the **strength of cooling by season** are general statements, unsourced.

**Arithmetic re-run** by `manuscript/C07/calc/ch03_calc.py` (run with `python3 -I`; standard library only): the tables of sections 11 and 12.2 (all rows), the day-curve examples of section 10.2 (0.0689 °C per day; 15.13 °C on day 181; crossings on day 111.9 and day 281.4; 169.5 days), the 10-day and 15-day step tests of section 10.3 (1,211, 1,221 and 1,213 for the normal year), the one-harmonic check of section 10.4 (157, 149, 140, 122 days), the worked examples of sections 6.2, 6.3, 7, 9 and 13. The table agrees with draft D1 and chapter 1; that is two scripts by one hand, not an independent check. "Invented" figures only show the method.

**Sources actually read this run:** the WMO-No. 8 extract above (logged in `registers/SOURCE-CACHE.md`); two other lookups gave nothing usable (a search with no text, a refused fetch; both logged). The rest rests on drafts D1 and D2 (`development/C07/`, D2 sections 7.1 and 7.2) and chapters 1, 2 and 7 of this volume.

**Not done:** no field test of the shelter, the dish or the ice-point check; no comparison against a real thermometer record; no check against national climate normals; no paper walkthrough with a household; no specialist review; no print proof of the figures.
