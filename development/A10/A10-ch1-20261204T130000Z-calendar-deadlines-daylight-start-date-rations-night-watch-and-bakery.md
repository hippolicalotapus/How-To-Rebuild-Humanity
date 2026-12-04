# A10 Chapter 1 supplement B — Calendar arithmetic re-run: hard deadlines, tender-crop margin, day length, ration fraction by start date, night-watch rota, bakery firings and the burn-down line

Status: DRAFT, calculation-checked by the author in code (review/calc/a10_ch1_calendar_daylight_watch_recheck.py, output a10_ch1_calendar_daylight_watch_recheck.out.txt). Not specialist-reviewed, not field-tested, no print proof. This supplement checks numbers in Vol10 Ch1 Parts 22, 28, 35, 36, 37 and 40. The original text is untouched. Proposed corrections are C-A10-30 to C-A10-34 in registers/CORRECTION-REGISTER.md.

## 1. Purpose
Vol10 Ch1 turns the timeline into calendars: a table of deadlines (Part 22), a wall calendar (Part 28), a day-by-day first fortnight (Part 35), a month-by-month plan for a December start (Part 36), a yearly rhythm (Part 37) and dependency chains (Part 40). Calendars carry numbers that look like dates but are really arithmetic: days between two dates, hours of light, shifts per night, loaves per firing. This supplement lets a reader with a pencil (a) check any deadline by counting days, (b) see how much margin a tender crop has before frost, (c) know how many hours of light each month gives, (d) see how the ration fraction changes with the start date, (e) size a night fire-watch rota, and (f) check the bakery and burn-down figures.

## 2. Principles
1. A date is a count of days. Convert every deadline to "days from now" and compare with the days the task needs.
2. A window is closed from both ends. A crop needs warm soil at the start and a frost-free tail at the end; compute both.
3. A planning number built for one start date is wrong for another. Re-derive it for the actual start.
4. A rota must be sized for the longest night, not the average one.
5. Round up for people and equipment (shifts, firings), never down.

## 3. Prerequisites
Four-function arithmetic; a calendar with day numbers; the stores count (A08 Ch4A; Vol10 Ch1 Part 21; A10 Ch1 supplement A §6). Weather diary (Vol07 Ch5 §4.6) to replace the central-Alberta dates with local ones.

## 4. Materials and tools (and how to make them)
- Standard: paper, pencil, a wall calendar. Day-count table in §5.
- Resource-constrained: a notched board with 365 notches, one per day, marked at month ends (30, 31 alternating; February 28); count the notches between two marks.
- Emergency: count on the knuckle rule (knuckles are 31-day months, the gaps between them 30 or fewer) to get days between months.
- Last resort: no calendar at all; use the moon (about 29.5 days per cycle) and the sun's rising point, and keep one tally stick per day from the event.
- Day length instrument (no almanac): a stick of known height and a measured shadow, or sunrise and sunset noted each week in the weather diary; see §7.4.

## 5. Conditions (the four operating cases)
| Condition | What it means here | What to do differently |
|---|---|---|
| Standard | Calendar, weather diary, stores count, adults list available | Use every table; recheck on the 1st of each month |
| Resource-constrained | Dates known only to the week; counts approximate | Use the early-frost column (1 Sep) and the longest-night row; round shifts up |
| Emergency | Start in winter with short food and fuel | Use §8 (start-date table) first; decide ration and rota the same day |
| Last resort | Fewer than 8 adults, or fewer than 40 days of food | Cut the watch to what the night length and group allow (§9.3); protect seed and sleep before everything |

## 6. Hard deadlines re-counted (Vol10 Part 22; script T2)
### 6.1 Formula
Days between dates = later − earlier, counted as calendar days (Python date arithmetic; 2027 is not a leap year, 2028 is).

### 6.2 Results
| Item in Part 22 | Count | Result |
|---|---|---|
| Last adobe bricks "mid-July", 4 sunny weeks to cure, walls by mid-August | 15 Jul + 28 d | 12 Aug: holds. For walls by 15 Aug the last brick date is 18 Jul |
| 1 September to the Great Count (about 15 October) | 1 Sep to 15 Oct | 44 days |
| 15 October to the 1 June stock check | | 229 days |
| 1 September to 1 January | | 122 days |
| Winter "160–180 days" from 1 October | | ends 10 Mar to 30 Mar |
| Winter "160–180 days" from 15 October | | ends 24 Mar to 13 Apr |
| 1 June stock check to the 1 September deadline | | 92 days |
| Seeding danger span 25 Apr to 15 May | | 21 days |
| Harvest danger span 15 Aug to 15 Sep | | 32 days |

Reading: the deadlines hold. The winter length quoted fits an October start only if the thaw is in late March to mid April, which matches the "Mid-March ditches" and "April fire-break" rows; in a cold year, add two weeks to the fuel and hay plans (see A10 Ch1 supplement A §11).

## 7. Tender crops: how much margin 1 June leaves (Vol10 Part 22; script T3)
### 7.1 The claim
Part 22: "About 1 June: tender crops planted; 100 frost-free days." Vol02 (the source chapter) gives about 90–120 frost-free days, last spring frost about mid-May (frost can return into early June), first fall frost early to mid September, all marked approximate.

### 7.2 Formula
Harvest-ready date = planting date + days to maturity. Latest planting date = frost date − days to maturity.

### 7.3 Results
- 1 June + 100 days = 9 September. First frost on 1 September gives 92 days; on 15 September, 106 days. So a 100-day crop planted on 1 June is ready 8 days after an early frost and 6 days before a late one: the margin is plus or minus a week, not a comfortable buffer.
- Table 7.1, harvest-ready date by planting date and days to maturity (`*` after 1 Sep; `**` after 15 Sep):

| Plant | 55 d | 65 d | 75 d | 85 d | 95 d | 105 d |
|---|---|---|---|---|---|---|
| 25 May | 19 Jul | 29 Jul | 8 Aug | 18 Aug | 28 Aug | 7 Sep* |
| 1 Jun | 26 Jul | 5 Aug | 15 Aug | 25 Aug | 4 Sep* | 14 Sep* |
| 8 Jun | 2 Aug | 12 Aug | 22 Aug | 1 Sep | 11 Sep* | 21 Sep** |
| 15 Jun | 9 Aug | 19 Aug | 29 Aug | 8 Sep* | 18 Sep** | 28 Sep** |

- Latest planting date so the crop is ready by 1 Sep (early frost) / 15 Sep (late frost): 55 d: 8 Jul / 22 Jul; 65 d: 28 Jun / 12 Jul; 75 d: 18 Jun / 2 Jul; 85 d: 8 Jun / 22 Jun; 95 d: 29 May / 12 Jun; 105 d: 19 May / 2 Jun.
- Potatoes planted 10–20 May with 100–120 days to maturity: ready 18 Aug to 17 Sep. Cereals sown 25 Apr–15 May with 90–110 days: ready 24 Jul to 2 Sep.

The days-to-maturity columns are generic seed-packet style values chosen for the table, not taken from Vol02; use the figure on your own seed record.

### 7.4 Rule for the printed card
"Write the days to maturity on each seed packet. Count that many days from your planting date. If the date lands after 1 September, plant a shorter variety or protect the crop; if after 15 September, do not plant it as a main crop." Cover or smoke-free night covers are a Vol02 matter; this chapter only supplies the count.

## 8. Ration fraction depends on the start date (Vol10 Part 21.1 and Part 36; script T4)
### 8.1 The problem
Part 21.1 gives 122 days of food for a 100-person village (29.3 million kcal at 2,400 kcal per person per day) and says the ration fraction is days of food ÷ 335 = 36 %. The 335 days is "an autumn start to the next autumn harvest". Part 36 reuses the 335-day target for a **1 December** start. A December start is already two months into that cycle.

### 8.2 Formula
Ration fraction f = days of food ÷ days to the first usable harvest T. Food days needed for a fraction floor p: p × T.

### 8.3 Table 8.1 (122.1 days of food)
| Start | T to 1 Sep | T to 15 Sep | T to 1 Nov | f at 1 Sep | f at 15 Sep | f at 1 Nov |
|---|---|---|---|---|---|---|
| 1 Oct | 335 | 349 | 396 | 36.4 % | 35.0 % | 30.8 % |
| 1 Nov | 304 | 318 | 365 | 40.2 % | 38.4 % | 33.4 % |
| 1 Dec | 274 | 288 | 335 | 44.6 % | 42.4 % | 36.4 % |
| 1 Jan | 243 | 257 | 304 | 50.2 % | 47.5 % | 40.2 % |
| 1 Feb | 212 | 226 | 273 | 57.6 % | 54.0 % | 44.7 % |
| 1 Mar | 184 | 198 | 245 | 66.3 % | 61.7 % | 49.8 % |
| 1 Apr | 153 | 167 | 214 | 79.8 % | 73.1 % | 57.0 % |

Reading: 1 December plus 335 days is 1 November the next year, which is after any main harvest. The same 122 days of food gives 44.6 % to the main harvest on 1 September, or 36.4 % only if nothing is harvested before 1 November. Part 36 says "9–10 months" to harvest; 1 Dec to 1 Sep is 274 days (9.0 months) and to 1 Oct is 304 (10.0 months). The "under about 40 % is not survivable" rule needs 110 food days to reach 1 September from 1 December (0.40 × 274), and 134 from 1 October.

Caution: this is arithmetic only. It assumes the whole stock is eaten at one ration with no hunting, fishing, gleaning, early greens or purchases, and that nothing is harvested before the date used. It does not say a 44 % ration is safe; nutrition limits belong to A03 and A10 Ch2 supplement B.

### 8.4 Worked example
A group of 100 starts on 1 December with 29.3 million kcal. Days of food = 29.3 ÷ (100 × 2,400 ÷ 1,000,000) = 122.1. Days to 1 September = 274. f = 122.1 ÷ 274 = 44.6 %. To reach 40 % they need 110 days of food, which they have, so by the Part 21.1 rule they are above the floor with 12 days spare; but a bad spring (A10 Ch1 supplement A §10) or a loss of 10 % of the stock pushes them under.

## 9. Day length and the night fire-watch (Vol10 Part 36 and Part 28; script T1, T6; figure A10-P09)
### 9.1 Day length at 53.5 N
Method: the standard sunrise equation with solar declination from the day of year, horizon at −0.833 degrees. Estimated accuracy about ±10 minutes; not compared with an almanac in this run.

| Month | Day on 1st | Night on 1st | Day on 15th | Night on 15th |
|---|---|---|---|---|
| Jan | 7.58 | 16.42 | 8.00 | 16.00 |
| Feb | 8.85 | 15.15 | 9.72 | 14.28 |
| Mar | 10.68 | 13.32 | 11.68 | 12.32 |
| Apr | 12.91 | 11.09 | 13.92 | 10.08 |
| May | 15.02 | 8.98 | 15.87 | 8.13 |
| Jun | 16.66 | 7.34 | 17.00 | 7.00 |
| Jul | 16.95 | 7.05 | 16.53 | 7.47 |
| Aug | 15.67 | 8.33 | 14.79 | 9.21 |
| Sep | 13.60 | 10.40 | 12.59 | 11.41 |
| Oct | 11.43 | 12.57 | 10.43 | 13.57 |
| Nov | 9.30 | 14.70 | 8.49 | 15.51 |
| Dec | 7.80 | 16.20 | 7.50 | 16.50 |

Solstices: 21 December 7.47 h of daylight, 21 June 17.04 h. Part 36 tells "daylight pairs" to hunt and trap in January: the usable light is about 7.6–8.0 h, less if the sun is behind trees or a hill; allow a return trip inside that.

### 9.2 Formula for the rota
Shifts per night = ceiling(night hours ÷ shift length). Watchers per night = people on watch × shifts. Nights between turns for one person = adults available ÷ watchers per night.

### 9.3 Results (two on watch, four-hour shifts)
| Month (15th) | Night h | Shifts | Watchers | 8 adults | 12 | 20 | 30 |
|---|---|---|---|---|---|---|---|
| Jan | 16.0 | 4 | 8 | 1.0 | 1.5 | 2.5 | 3.8 |
| Feb–Mar | 14.3–12.3 | 4 | 8 | 1.0 | 1.5 | 2.5 | 3.8 |
| Apr, May | 10.1, 8.1 | 3 | 6 | 1.3 | 2.0 | 3.3 | 5.0 |
| Jun, Jul | 7.0, 7.5 | 2 | 4 | 2.0 | 3.0 | 5.0 | 7.5 |
| Aug, Sep | 9.2, 11.4 | 3 | 6 | 1.3 | 2.0 | 3.3 | 5.0 |
| Oct, Nov | 13.6, 15.5 | 4 | 8 | 1.0 | 1.5 | 2.5 | 3.8 |
| Dec | 16.5 | 5 | 10 | 0.8 | 1.2 | 2.0 | 3.0 |

Reading: Part 36 prescribes a two-person night watch in four-hour shifts from December. On 15 December the night is 16.5 hours, which needs 4.1 shifts (five short ones, or four shifts of about 4.1 hours): ten watcher-turns, 40 person-hours a night. A group of 8 adults would put every adult on watch every night, which no one can sustain. At 12 adults each person stands a turn every 1.2 nights; at 30 adults, every 3 nights. A single person on watch halves these numbers.

Practical rules: (1) below about 20 adults, put one person on watch with a rope, bell or sounding device that wakes the second sleeper, and check the stove on the hour; (2) never ask the same person for two shifts in a row; (3) a person on watch in a heated room is not the same load as one outside, so split the shift list into "indoor" and "outdoor"; (4) write the real rota in the weather diary so the next winter starts from experience.

### 9.4 A shadow-stick day-length check
Put a vertical stick 1 m tall in level ground. Mark the shadow tip every 30 minutes around solar noon; the shortest shadow marks noon. The shadow length at noon in cm gives the sun's height: height angle = arctan(100 ÷ shadow length). At 53.5 N the noon angle is about 59.9 degrees on 21 June (shadow about 58 cm), about 36.5 degrees at an equinox (shadow about 135 cm) and about 13.1 degrees on 21 December (shadow about 4.3 m). These noon figures come from script T9 (shadow = 100 ÷ tan(height)).

## 10. Bakery and burn-down (Vol10 Parts 40 and 37; script T7, T8)
### 10.1 Bakery
Part 40: about 61 loaves a day for 100 people, "three firings" at 20–25 loaves per firing.
- 100 people × 0.363 kg flour = 36.3 kg; × 1.35 = 49.0 kg of bread; ÷ 0.8 kg per loaf = 61.3 loaves.
- Firings: 61 ÷ 25 = 2.44, so 3; 61 ÷ 20 = 3.05, so **4**. "Three firings" holds only at the upper loaf count. A 20-loaf oven fed 100 people needs four firings; per firing it feeds 33 people at 20 loaves, 41 at 25.
- Oven that bakes 61 loaves in three firings must hold at least 21 loaves per firing; 21 is the minimum capacity for three firings. (61 ÷ 3 = 20.3, rounded up to 21.)

### 10.2 Burn-down line
Part 37 sample line: 100 % on 1 October to about 8 % plus reserve by September. Taking 8 % at 1 September (335 days) gives a straight-line fall of 0.275 percentage points a day, 8.3 points a month: 91.5 % on 1 Nov, 74.7 % on 1 Jan, 58.5 % on 1 Mar, 41.8 % on 1 May, 33.3 % on 1 Jun, 16.5 % on 1 Aug. A real line is not straight (consumption is higher in cold months when work and heating needs are higher, and the stock may be eaten by perishables first); draw the straight line as a reference and compare your counts against it.

### 10.3 Hay on 1 March (Part 36)
"A third left on 1 March": with uniform feeding from 1 November to 30 April (180 days), 33.3 % is left, which matches. From 15 October to 30 April, 30.5 % is left; from 1 November to 15 May, 38.5 %. The rule holds for a 1 Nov–30 Apr feeding season; lengthen the season by two weeks and the "third" becomes a third plus.

## 11. Measurements and tests
- Day count: count the notches or days between two dates twice, by different routes (months added; days summed). Two answers must agree.
- Seed packets: write days to maturity on each; compute the harvest date; mark on the calendar.
- Rota: log each night's actual watch hours for a week; compare with Table 9.3.
- Bakery: count the loaves that fit in the oven on one firing; weigh one loaf.
- Day length: log sunrise and sunset weekly; compare with §9.1 (within about 15 minutes is good).

## 12. Inspection and failure modes
| Failure | Cause | Sign | Fix |
|---|---|---|---|
| Crop caught by frost | Planting date plus maturity beyond first frost | Blackened leaves before maturity | Table 7.1; plant shorter varieties; keep seed for a second sowing date |
| Ration plan too harsh or too soft | 335-day target used for a December start | Fraction differs from §8.3 | Recompute with the start date |
| Watch collapses | Rota sized for average night | Skipped shifts in December | §9.3; one watcher plus alarm; more adults on the list |
| Bread short | Three firings assumed at 20 loaves | Under 60 loaves a day | Four firings or a bigger oven |
| Window missed | Deadline written as a date, not a count | Task starts late | Write "days left" next to every date on the wall calendar |

## 13. Troubleshooting
- Totals disagree by one day: you included both end dates; count differences, not days on the list.
- Night length looks wrong: check latitude; on 15 December the night is about 15.8 h at 49 N and 17.5 h at 58 N (script T9); use your own.
- No food count yet: use §8.3 with your best estimate and log the real count within three days.

## 14. Maintenance and resource use
Re-copy the wall calendar each year with local dates from the weather diary. Resources: paper and time; the rota uses 40 person-hours a night in December at the printed pattern, which is why it is worth moving to one watcher with an alarm in small groups.

## 15. Environmental limits and risks
Dates assume central Alberta (about 53.5 N, 650–1,000 m). South of 50 N or on a cold site the frost dates move by a week or more, and the day length by tens of minutes. Risks: frost, exhaustion of night watchers, fire from an unattended stove, and hunger from a mis-sized ration. This supplement is arithmetic; it does not replace a weather record or a nutrition adviser.

## 16. Cross-references
Vol10 Ch1 Parts 17, 21, 22, 28, 34–37, 39–40; A10 Ch1 supplement A (days of food, wood by month, spring teams); A10 Ch2 supplement B (rations and food quantities); A02 (crop calendar and frost dates); A03 (rations and nutrition); A06 (fire watch, wildfire clock); A08 Ch4A (counts). Figure A10-P09.

## 17. Sources and verification status
- Inputs: Vol10 Ch1 text as printed; Vol02 frost-free values and Vol08 bread figures as quoted in the original manuscripts (read 2026-12-04 from How-To-Rebuild-Humanity-starter.zip). Vol02 and Vol08 numbers are used only as printed and are not independently verified here.
- Day length: sunrise-equation approximation, author-implemented, not compared with an almanac. Maturity days in Table 7.1 are chosen illustrative values.
- Verification level: **Draft; calculation-checked by author** (dates and counts reproduced in code, output saved). Not independently re-run, not specialist-reviewed, not field-tested.
- Open items: C-A10-30 to C-A10-34; Alberta frost-date records and an almanac check of day length are not opened.
