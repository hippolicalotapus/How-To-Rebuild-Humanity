# Volume C04 Chapter 3: Warning and watching: forecasts, the travel-time window and your own observing station

Volume C04 Chapter 3: Warning and watching. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. No method here has been field tested. Arithmetic was re-run in code (`manuscript/C04/calc/ch03_calc.py`). One page was read this run (NOAA scales, section 23); other numbers are marked `[UNVERIFIED]` or traced to earlier drafts.

## Purpose and when to use this chapter

This chapter is about knowing what is coming, as early as the world allows.

- **Half one (sections 4 to 7): the warning that exists.** While a national space-weather service can be reached, it is the best warning there is. Learn to read its words and scales, turn "a cloud has left the Sun" into a clock, and know what each warning is worth.
- **Half two (sections 8 to 15): your own watch.** With no service you still have the Sun, the sky, a compass, a radio and a wire. Build a small station from wood, paper and a compass: find how exposed your place is, look at the Sun safely, record the aurora, detect a compass disturbance, notice signs on radios and long wires, and keep a log for years.

Use it before a storm (build, take the quiet-day record), during a watch (sections 7 and 16), and after services have gone (from section 8). **If the lights are out or a warning has just come, do C04 ch 2 first.**

**An honest limit.** An observer with no service **cannot see a cloud coming.** It travels in the dark for one to four days and nothing on the ground shows it until it arrives. You can see an active Sun (big sunspot groups), the radio effect of a flare, and then the storm itself. The station is a way to **recognise and record** a storm and learn the pattern of your own place, not a prediction machine.

## 1. Safety warnings first

> 1. **Never look at the Sun:** not with the eye, sunglasses, smoked glass, film, a mirror, binoculars, a telescope or a camera. It blinds in seconds, often without pain. **The only method here is to look at the image the Sun throws on a card, with your back to it** (section 9). A low, red or smoky Sun is still not safe.
> 2. **Do not project the Sun through binoculars, a telescope or a lens.** No method is given. Tubes heat, lenses crack and burn, a child can look through.
> 3. **Watch from the ground,** not a roof, pole, ladder or hill. Keep away from long wires, fences and pipelines (C04 ch 1 section 1 rule 4, C04 ch 4).
> 4. **Never touch a telegraph or telephone wire, long fence or rail to see if it is live.** Voltage can appear across a gap in a long metal run in a storm `[UNVERIFIED by a utility source]`. Observe from a distance (section 13).
> 5. **No battery wire near the compass stand.** A current moves a needle and gives a false storm.
> 6. **Night watching is cold work.** Dress for it, go out in pairs, set a time to come in (A01 ch 4). Never leave a stove or candle burning while outside (A01 ch 5, ch 6).
> 7. **The watch never comes before chapter 2's work** (water, people who need power). A perfect log and a household without water is a failure.
> 8. **A compass reading is a hint, not a safety decision.** Do not use it alone to decide whether to work near power lines or whether someone may travel.

## 2. Triggers and warning signs

| Situation | Go to |
|---|---|
| A service watch, warning or alert for a storm of G3 or more, or "a cloud is expected" | Sections 5 to 7, then C04 ch 2 column A |
| A report of a very large flare in the last day or two | Section 6, then C04 ch 2 column A |
| A large sunspot group seen by projection, or a daytime radio fade-out | Sections 9 and 13; state AMBER (section 14) |
| Aurora far nearer the equator than usual; compass beyond your limit; sparks or noise on a long wire | Sections 10, 12, 13; state RED; C04 ch 2 column B |
| No service and you want to build a watch | Sections 8, 11, 12 and 15, in that order |

## 3. Prerequisites and cross-references

C04 ch 1 (storm basics, terms); C04 ch 2 (the action lists this chapter triggers); arithmetic and sines from a table, averages (A07 ch 1 to ch 3); one true-north line (A07 ch 5, ch 10, or the noon shadow in C04 ch 6); needle magnetising (A04 Vol 4 ch 2) and cord and plumb line (A04 Vol 4 ch 5); a watch or day count good to 15 minutes (exact timekeeping is C04 ch 6); telegraph practice (A09 ch 9); durable paper and ink (A07 ch 12). Radio detail is C04 ch 5; long-conductor physics is C04 ch 4.

## 4. Three kinds of warning, and what each is worth

| Warning | Source | Lead time | Reliability |
|---|---|---|---|
| **Flare seen, cloud reported** | A service watching the Sun | Hours to about 4 days (section 6) | Arrival time uncertain by many hours; strength not known until the cloud passes a satellite `[UNVERIFIED]` |
| **Last-hour alert** | A satellite sunward of Earth measuring the cloud as it passes | **10 to 60 minutes** (section 7) | Better on strength; almost no time |
| **Your own watch** | You, with Sun, sky, compass, radio | **None before arrival.** Signs of an active Sun (days); recognition at arrival | Good for records, poor for prediction |

**The window is made by the cloud's travel time, and only a service can see it leave.** Without a service you have only the last two rows, so plan for an outage at all times (C04 ch 2 column C, C04 ch 8).

## 5. Reading the official alerts and the G, R and S scales

### 5.1 The words

Services differ by country; if you have one, use its own definitions. The general sense is `[UNVERIFIED this run]`:

| Word | Meaning | You do |
|---|---|---|
| **Watch** | Conditions exist for a storm; often a cloud has left the Sun | Start chapter 2 column A at the pace the hours allow |
| **Warning** | Storm expected or begun, usually with a time | Finish column A; column B when it starts |
| **Alert** | A set level (for example Kp 7) has been reached | Column B |
| **Summary** | What already happened | Log it |

### 5.2 The three scales

The US National Oceanic and Atmospheric Administration (NOAA) rates three kinds of disturbance from level 1 (minor) to 5 (extreme):

- **G, geomagnetic storm:** shaking of Earth's magnetic field. This can fail the grid. Measured by **Kp**, a 0 to 9 disturbance index (G1 is Kp 5, G5 is Kp 9).
- **R, radio blackout:** X-rays from a **flare** arrive in about 8 minutes and black out long-distance radio on the **sunlit** side for minutes to hours. Flare classes A, B, C, M, X; each is ten times the one below. R3 is X1, R4 is X10, R5 is X20.
- **S, solar radiation storm:** fast particles; harm satellites, blank polar radio, add dose at high flight altitude and latitude. NOAA lists no effect on the ground (C04 ch 7).

**Table 1. Scales in short form. Source: NOAA Space Weather Scales page, read 2026-12-05.** Frequency is per 11-year cycle (days in brackets where NOAA gives them).

| Level | Measure | How often | Main effects listed |
|---|---|---|---|
| **G5** | Kp 9 | 4 (4 days) | Some grids may collapse; transformers may be damaged; pipeline currents hundreds of amps; HF radio impossible in many areas 1 to 2 days; satellite navigation degraded for days; aurora to Florida and southern Texas (**about 40 deg geomagnetic**) |
| **G4** | Kp 8 | 100 (60 d) | Possible widespread voltage problems; protection may wrongly trip lines; HF sporadic; navigation degraded hours; aurora **about 45 deg** |
| **G3** | Kp 7 | 200 (130 d) | Voltage corrections; false protection alarms; intermittent navigation; aurora **about 50 deg** |
| **G2** | Kp 6 | 600 (360 d) | High-latitude voltage alarms; long storms may damage transformers; aurora **about 55 deg** |
| **G1** | Kp 5 | 1700 (900 d) | Weak grid fluctuations; aurora commonly at high latitudes |
| **R5 / R4 / R3** | X20 / X10 / X1 | <1 / 8 (8 d) / 175 (140 d) | HF blackout on the sunlit side: hours / 1 to 2 hours / about 1 hour |
| **R2 / R1** | M5 / M1 | 350 (300 d) / 2000 (950 d) | HF loss tens of minutes / occasional |
| **S5 to S1** | 10^5 to 10 particles per cm2 per s per sr (>= 10 MeV) | <1 / 3 / 10 / 25 / 50 | Polar HF blackout and satellite damage at S4 to S5; minor at S1 to S2 |

### 5.3 What "how often" means

G5 is **4 days per cycle**, not four separate storms. Shares of all days (4018 days in 11 years; calc output):

| Level | Days per cycle | Share of days | Days per year |
|---|---|---|---|
| G1 | 900 | 22.4 % | 82 |
| G2 | 360 | 9.0 % | 33 |
| G3 | 130 | 3.2 % | 12 |
| G4 | 60 | 1.5 % | 5.5 |
| G5 | 4 | 0.1 % | 0.36 |

- These are **long-run averages**; one cycle may have far more or fewer.
- **G5 is the top of the scale, not of what can happen.** The 1859 and 1989 storms (C04 ch 1 section 4) may have matched or exceeded it.
- **A small yearly share is not "it will not happen to me."** Chapter 2's plan costs little if no storm comes.
- **G1 and G2 are common** and seldom matter to a household below about 55 degrees geomagnetic latitude. Do not exhaust people with a full alert at every G1.

## 6. The travel-time window: the clock that starts at the flare

### 6.1 Formula

The cloud (C04 ch 1 section 4) is seen **leaving**, not arriving. **Time = distance / speed.** The Sun is 149 600 000 km away. Divide by speed in km each second for seconds; divide by 3600 for hours.

### 6.2 Worked examples (calc output)

1. **Light.** 149 600 000 / 299 792 = 499 s = **8.3 minutes.** A flare gives no warning.
2. **Fast cloud, 1600 km/s.** 149 600 000 / 1600 = 93 500 s = **26.0 hours.**
3. **Slow cloud, 800 km/s.** 187 000 s = **51.9 hours.**
4. **1859.** An encyclopaedia (secondary, not re-read) gives about 17.6 hours: 149 600 000 / (17.6 x 3600) = **2361 km/s** mean. Speed changed on the way, so this is a rough guide `[UNVERIFIED 17.6 h]`.
5. **Late news.** Flare seen 06:00, you hear at 12:00, cloud about 1600 km/s. Transit 26.0 h minus 6 h gone = **20 hours left.** At 2400 km/s: 17.3 - 6 = **11.3 hours left.** Six hours of late news cost over a third of the window.

**Table 2. Travel time at steady speed (calc output).**

| km/s | Hours | Days |
|---|---|---|
| 400 | 103.9 | 4.3 |
| 800 | 51.9 | 2.2 |
| 1200 | 34.6 | 1.4 |
| 1600 | 26.0 | 1.1 |
| 2000 | 20.8 | 0.9 |
| 2400 | 17.3 | 0.7 |
| 2800 | 14.8 | 0.6 |

### 6.3 Rules for using it

1. **Count from the launch, not from your news.** Subtract the hours since the flare.
2. **Round down.** A real cloud may arrive earlier, or many hours later `[UNVERIFIED]`. Be ready by the earliest time in any range, less a few hours.
3. **If the service gives an arrival time, use that,** not Table 2.
4. **A fast cloud is not a strong storm.** Strength depends mostly on whether the cloud's own magnetic field points **south** (drives a storm) or north (does little). That is known only 10 to 60 minutes ahead. Treat an alert as **permission to prepare**, not a promise.
5. **Several clouds** may come from one busy group, and a later one can overtake. Do not stand down while the group is still on the Sun's face (section 9).

### 6.4 What it cannot do

With no service you cannot see the launch or measure speed. A sudden daytime radio fade-out (section 13) shows a flare happened, not that a cloud followed; some flares are followed by a cloud and many are not `[UNVERIFIED]`. The rule: **a large flare plus a large sunspot group near the middle of the Sun's face means state AMBER for three days** (section 14). Not panic.

## 7. What the last hour is worth

A satellite about 1.5 million km sunward `[UNVERIFIED distance]` reads the cloud as it passes; the rest of the trip takes 1.5 million km / speed (calc output): 400 km/s 62 min; 800 km/s 31 min; 1600 km/s 16 min; 2400 km/s 10 min. A message "storm within the hour, G4 or G5" is the signal for the **one-hour jobs only**: unplug what you value, count heads, stay in, touch nothing long and metal. Water, fuel and medicines must have been done at the first watch.

## 8. Your own place: geomagnetic latitude

### 8.1 Why

Aurora, ground effects and polar radio trouble are organised around the Earth's **magnetic** poles. Your **geomagnetic latitude** is your angle from the magnetic equator. NOAA's aurora figures use it (Table 1). In North America it runs several degrees **higher** than the map latitude; elsewhere it may be lower or similar. Use the south pole's version in the southern hemisphere.

### 8.2 How to find it

**Method A: Table 3.** Take map latitude (nearest 10) and longitude (nearest 30; west negative); read across and estimate between cells. In the south, use the size and ignore the minus.

**Table 3. Geomagnetic latitude, centred-dipole model, 2025 pole 80.79 N 72.76 W `[UNVERIFIED: pole from an earlier draft's reading of the NCEI model page]` (calc output).** Columns are map longitude, E positive.

| Map lat | -180 | -150 | -120 | -90 | -60 | -30 | 0 | 30 | 60 | 90 | 120 | 150 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 70 | 66 | 70 | 75 | 78 | 79 | 75 | 71 | 66 | 63 | 61 | 61 | 63 |
| 60 | 56 | 61 | 65 | 69 | 69 | 66 | 61 | 57 | 53 | 51 | 51 | 53 |
| 50 | 47 | 51 | 56 | 59 | 59 | 56 | 52 | 47 | 43 | 41 | 41 | 43 |
| 40 | 37 | 41 | 46 | 49 | 49 | 46 | 42 | 37 | 33 | 31 | 31 | 33 |
| 30 | 27 | 32 | 36 | 39 | 39 | 37 | 32 | 28 | 24 | 21 | 21 | 23 |
| 20 | 17 | 22 | 26 | 29 | 29 | 27 | 22 | 18 | 14 | 11 | 11 | 13 |
| 0 | -3 | 2 | 6 | 9 | 9 | 7 | 3 | -2 | -6 | -9 | -9 | -7 |
| -30 | -32 | -28 | -24 | -21 | -21 | -23 | -27 | -32 | -36 | -39 | -39 | -37 |
| -50 | -52 | -47 | -43 | -41 | -41 | -43 | -47 | -51 | -56 | -59 | -59 | -56 |

**Method B: formula** (calculator or A07 ch 3 sine table). sin(geomagnetic latitude) = sin(lat) x sin(80.79) + cos(lat) x cos(80.79) x cos(long + 72.76), with north and east positive.

**Worked example 6. Red Deer (52.27 N, 113.81 W).** Longitude term: -113.81 + 72.76 = -41.05. sin 52.27 = 0.7908; sin 80.79 = 0.9871; cos 52.27 = 0.6121; cos 80.79 = 0.1602; cos(-41.05) = 0.7541. Sum = 0.7806 + 0.0739 = 0.8545; asin = **58.7 degrees** (calc output). Table 3 at lat 50/60, long -120 gives 56 and 65: consistent.

Other calc outputs: Edmonton 60.0; Chicago 50.7; London 53.4; Oslo 59.7; Reykjavik 68.8; Miami 34.9; Tokyo 27.8; Nairobi -4.3; Sydney -40.2.

### 8.3 What the number tells you

**Table 4. Using it.** Aurora from NOAA (Table 1); grid statements are `[UNVERIFIED]` and depend on ground and lines (C04 ch 4).

| Geomagnetic latitude | Aurora likely low or overhead in | Meaning |
|---|---|---|
| 65 and above | Almost any night | Strong effects on radio and long wires even at G2 or G3; plan as if any G3 can cause an outage |
| 55 to 65 | G2 and above | Among the most exposed populated places; act at G3, plan for G4 |
| 50 to 55 | G3 and above | Act at G4 |
| 45 to 50 | G4 and above | Grid effects only in the strongest storms |
| 40 to 45 | G5 only | Outage possible only at the top |
| Below 40 | Rarely, low in the sky | Grid, radio and navigation can still fail at G5; odds lower |

Cautions. **Hard, dry old rock** sends more current along lines than through the ground, so equal latitudes differ (C04 ch 1 section 8). **NOAA says "typically":** the oval moves. **Near the magnetic equator** do not use the aurora test; use radio and compass signs.

## 9. Watching the Sun safely: the sunspot projection

### 9.1 What to look for

A **sunspot** is a dark patch on the Sun. Flares come mostly from **large, tangled groups.** The Sun's turning carries a group across the face in about 13 to 14 days `[UNVERIFIED]`; groups near the middle are likelier to aim a cloud at Earth. This tells you the Sun **may** throw one, nothing more.

### 9.2 What size you will see

The Sun spans 0.0093 of the distance to the card, so the image is **1/108 of the hole-to-card distance** (calc output).

| Distance | Sun's image | 1 mm equals | A 100 000 km group looks |
|---|---|---|---|
| 1 m | 9.3 mm | 150 000 km | 0.7 mm: not seen |
| 2 m | 18.6 mm | 75 000 km | 1.3 mm: just seen |
| 3 m | 27.9 mm | 50 000 km | 2.0 mm: seen if dark |

Earth is 12 742 km across, a quarter of a millimetre at 3 m. **You will see only the largest groups,** and no detail. A 1 mm hole blurs by about 1 mm.

### 9.3 Building the viewer (no lens, never looking at the Sun)

Materials: a dark-inside box or tube about 2 to 3 m long (or a darkened room with a window); stiff foil or thin card; a needle; white card for a screen; tape; pencil.

1. At one end cut a window about 5 cm square, cover with foil or card, and prick **one round hole about 1 mm** wide.
2. At the other end fix the white card flat and square. Cut an opening in the **side** near the screen, covered with dark cloth, so you look at the screen from the side with your **back to the Sun.**
3. Point the pinhole end at the Sun by moving the box until its own **shadow** is smallest and a bright round spot appears on the screen. You never look along the box.
4. Mark the round image's outline in pencil. Dark specks inside are spots. Draw them at once; the image drifts across the card in minutes (a clamp helps).

**Do not** put an eye or face at the pinhole end, look in from the Sun side, replace the hole with a lens, magnifier or spectacles (a bright hot image burns), or leave a child alone with the box.

### 9.4 Record and rule

Once each clear day at about the same time, draw the outline and spots, noting date, time, number of groups, rough size (small, medium, large against the image) and place (near east edge, middle, near west edge). Write "new large group on the east edge", "grew since yesterday".

- **Rule:** a **large group in the middle part of the face** (within about half the radius of the centre, `[UNVERIFIED rule of thumb]`) keeps the station in AMBER, about four days either side of centre.
- **A day without an image** (cloud, haze, smoke) is "no view", not a quiet day.

## 10. The aurora as a sign, and what its absence does not prove

**What it looks like.** A glow, arcs or curtains in the upper sky: pale green commonest, red or pink above, sometimes blue or purple at the lower edge; in strong storms rays that seem to meet overhead. In strong storms it reaches far toward the equator and red may dominate `[UNVERIFIED]`. It is harmless to watch.

**What it means.** Low on your usual northern horizon: an ordinary active night; log it. Far higher in the sky, or far nearer the equator than Table 4 says for your place: **a strong storm is under way** (RED).

**What absence does not prove.**

- Cloud, bright Moon, village light or smoke may hide it.
- A storm in **daylight** shows no aurora, and may be over by dusk.
- Near the equator it may never be seen even in a bad storm.
- It does not measure grid danger, which depends on the lines (C04 ch 4).
- A few hours of weak aurora a month is normal at high latitude, so one sighting alone proves little.

**Recording.** At arm's length a **closed fist is about 10 degrees**, a **spread hand about 20**, a **finger about 1.5 to 2** `[UNVERIFIED: varies by person; check yours against a known angle]`. Write time, direction of the lowest edge, top in fists, colour, movement, rays overhead. Have a second observer check.

## 11. The compass stand and the needle compass

### 11.1 What it is for

A needle points along the horizontal part of Earth's field. A storm changes that field quickly; the needle may swing **several degrees** and settle `[UNVERIFIED size]`. On a steady stand, read the same way each time, it is a cheap **detector of a storm that has arrived**, not a predictor.

### 11.2 The stand

Materials: a liquid-filled compass with 1 or 2 degree marks (or the needle compass below); a board about 20 cm square, **wood only, no nails or steel staples**; a wooden post or flat rock; wooden pegs or glue.

1. Place it **5 m or more** from steel-framed buildings, vehicles, stoves, fences, pipes and wires; **1 m or more** from small iron you carry.
2. Fix the board **level** on the post (a bubble in a clear bottle of water on it will show).
3. Scribe one line on the board toward **true north**, found once (A07 ch 5, C04 ch 6). Write the date on the board.
4. Peg the compass with its north mark on the line. The needle will not sit on the line (local declination plus compass error). That does not matter. **Only the change from your own reading matters.**
5. **Test:** turn the board 90 degrees and back; readings agree within 1 degree. If not, iron is near; move 5 m and repeat.
6. **Read the same way:** from directly above, same eye height, nothing in your pockets, to the nearest **0.5 degree**, after tapping the case and letting the needle settle.

### 11.3 The needle compass

Materials: a steel sewing needle; a magnet or lodestone; a cork slice or dry leaf; a dish of still water that is **not iron or enamelled steel**; a wooden stand.

1. Stroke the needle 30 times from eye to point along the same end of the magnet, always the same direction, lifting clear each stroke (A04 Vol 4 ch 2).
2. Float it on the cork in the middle of the dish, out of draught. It settles north-south.
3. Mark the rim where the needle ends and measure its angle from the true-north line.
4. **Accuracy about 3 to 5 degrees** `[UNVERIFIED]`: for **large** swings only. Cover the dish; re-magnetise each season.

### 11.4 What swing to expect

A needle turns d = arctan(change in field / horizontal field). Field is in microtesla (1 uT = 1000 nT). Horizontal field is about 10 uT near the poles, 15 to 30 uT in middle latitudes, 30 or more near the equator `[UNVERIFIED]`.

**Table 5. Swing in degrees (calc output).**

| Horizontal field (uT) | 0.1 uT | 0.3 | 0.5 | 1.0 | 2.0 | 5.0 |
|---|---|---|---|---|---|---|
| 10 | 0.6 | 1.7 | 2.9 | 5.7 | 11.3 | 26.6 |
| 15 | 0.4 | 1.1 | 1.9 | 3.8 | 7.6 | 18.4 |
| 20 | 0.3 | 0.9 | 1.4 | 2.9 | 5.7 | 14.0 |
| 30 | 0.2 | 0.6 | 1.0 | 1.9 | 3.8 | 9.5 |

**Worked example 7.** At 15 uT, a change of 1 uT gives arctan(1/15) = **3.8 degrees.** A change of 0.2 uT gives 0.76 degree, unreadable. Small disturbances (0.1 to 0.3 uT) swing under 2 degrees, **below the rule in section 12:** this compass will not see a G1 or a quiet G2. Near the magnetic pole the field is weak, so swings are larger, but the needle is also sluggish `[UNVERIFIED]`.

## 12. The quiet-day baseline and the reading rule

### 12.1 Baseline

1. For **seven days** read the compass at the same three times daily (after sunrise, noon, before dark): 21 readings.
2. Reject a reading only for a written reason (aurora that night, radio disturbed, iron near, a reported storm).
3. Take the **median** (sort; the middle one). It resists one wild reading, unlike an average.
4. The largest gap between any quiet reading and the median is the **quiet scatter.**

**Worked example 8 (calc output).** Twenty-one readings: twenty between 11.5 and 12.5 and one of 19.0 on a night with aurora (rejected, noted). Median **12.0**; quiet scatter **0.5.** The mean (12.4) and spread (1.5) are dragged up by the wild reading; the median is not.

### 12.2 The reading rule (a proposal, untested)

**Limit = the larger of 2 degrees and 3 x quiet scatter.** Example: 3 x 0.5 = 1.5, so the limit is **2 degrees.**

| Reading minus baseline | State | Action |
|---|---|---|
| Within the limit | Quiet | Nothing |
| Beyond once | Possible | Move the compass 5 m, check iron; re-read in 10 minutes |
| Beyond on **two readings 10 minutes apart**, iron checked | **Disturbed** | RED if aurora or radio signs too; else AMBER and read every 10 minutes for an hour |
| Beyond 3 x limit, or swinging back and forth | **Strongly disturbed** | RED; chapter 2 column B |

Example: baseline 12.0, limit 2.0. A reading of 16.5 is 4.5 above: re-read at once. 14.0 is on the line: re-read. 12.5 is quiet.

### 12.3 Limits, honestly

- **Untested.** The 2 degrees was chosen to exceed reading error, not from measurements.
- **It cannot give the level** (5 degrees may be G2 or G5) **or early warning** (the needle moves only when the disturbance reaches the ground).
- **It misses quick swings** between hourly readings. In a watch read every 10 minutes.
- **A stuck needle** looks like a disturbance. Tap the case.
- **Daily drift** is small, tenths of a degree `[UNVERIFIED]`; read at baseline times.
- **A current or moved steel** is the commonest false storm. Check every time.
- **If quiet scatter exceeds 1 degree** (magnetic rock, buried pipe), move the stand.
- **Renew** the baseline each spring and autumn and after any move.

## 13. Signs on wires and radios

Notice and write down from a distance. These are not tests.

**Long wires (telegraph, telephone, fences).** In strong storms, long lines have reportedly shown relays or sounders chattering with no key pressed, sparks or buzzing at a break, a bell ringing, lines working with batteries off `[UNVERIFIED]`. **Look and listen from 3 m or more** `[UNVERIFIED distance]`; do not open a switch, break a circuit or bridge a gap. Disconnect the line from your **instrument** by a method already known safe (A09 ch 9) **before** the storm, not during it. Keep off long fences (C04 ch 4). Record what, when, and who saw it.

**Radio** (battery AM or shortwave HF set, with a record of how it sounds on quiet days at the same hours; all `[UNVERIFIED this run]`, see C04 ch 5):

1. **Sudden daytime fade-out:** distant stations weaken or vanish and the hiss falls too, recovering in minutes to hours. Typical of a **flare** on the sunlit side. Write the time to the minute.
2. **Warble or flutter on distant stations** in the evening, especially from the north: an active sky.
3. **Days of poor long-distance HF** with local stations normal: a geomagnetic or radiation storm (C04 ch 5, ch 7).

A faint radio alone proves nothing: night, season, a failed set or local noise do the same. Test the set on a known local station first.

## 14. The station log and the three watch states

### 14.1 States

| State | Triggers (any one) | Station | Household |
|---|---|---|---|
| **GREEN** | None below | Compass 3 times a day; Sun on clear days; weekly stand check | Ordinary readiness (C04 ch 8, ch 9) |
| **AMBER** | Official watch G3+; large group mid-face; daytime fade-out; a large flare reported in the last 3 days | Compass every 3 h by day, 1 to 2 times at night; Sun daily; aurora look at dusk and bed-time | Chapter 2 column A: **start the long jobs.** Name a watcher |
| **RED** | Official warning or alert; aurora far toward the equator; compass beyond limit; sparks on a wire; general long-distance radio failure; lights fail | Compass every 10 minutes; hourly log; watcher does nothing else | Column B or C: **stay in; unplug; no long metal** |

**Stepping down** `[assumption by the writer]`: RED stays for **24 hours** after the last disturbed reading and last aurora; then AMBER 3 days; then GREEN. Storms come back in waves.

### 14.2 The log (copy by hand)

Columns: **Date | Time (say which clock) | Compass | Minus baseline | Iron checked? | Sky (cloud %, Moon, aurora colour, direction, top in fists) | Radio (clear/noisy/none; band) | Wires or lights | Sun (none/small/large, place) | State | Initials.**

Write a line at every reading, even a quiet one. Never rub out; cross out so the first figure stays legible. Sign each page. Put baseline and limit on page one. Write "no view" rather than a blank. Keep two columns for news: **what I saw** and **what I was told.** A **baseline sheet**: 21 lines (date, time, reading) and a line for median, quiet scatter, limit and the date made. Sizes (calc output): 3 readings a day for a year is 1095 lines, about 46 pages at 24 lines; a 48-hour RED watch is 2 pages.

## 15. Keeping the station going for years

**People.** Two watchers and an understudy. A child who can read to 0.5 degree and write a line can do routine readings, but not a night RED watch alone. Rotate.

**Time.** Routine is minutes a day: tie it to breakfast, noon, supper.

**Things.**
- **Stand and post:** every season check for rot, frost-heave, lean, stray iron; repeat the 90 degree test.
- **Compass:** replace a liquid compass if a bubble above about 3 mm persists; keep from magnets and speakers. Re-magnetise the needle each season.
- **Pinhole plate:** replace if the hole is dented or enlarged; keep to 1 mm.
- **Paper and ink:** A07 ch 12. Keep a **second copy** of each finished year in another building.
- **True north line:** recheck each spring.

**Records.** New baseline each spring and autumn. Each year, a **one-page summary** at the front: AMBER and RED days, strongest aurora (latitude, date), biggest swing, radio events, outages. After any RED, write what happened in plain words within two days, including what you got wrong.

**Handover.** A new watcher takes a week's baseline next to the old stand; a difference over 1 degree means a change at the stand, not the Sun.

**Sharing.** Pool daily logs (C04 ch 9). Three stations a kilometre or two apart that see the same swing are far less likely to be reading a nearby iron source.

## 16. What to do at each state

| You learn | State | Do now | Then |
|---|---|---|---|
| Watch G3+, cloud due in about 2 days | AMBER | Column A items 1 to 10, spread over the time; watcher named | Re-check news every few hours |
| Warning with arrival time within 12 h | AMBER, RED at arrival | Finish column A; unplug; stay home | RED at the time |
| Alert: G4 or G5 reached | RED | Column B; hourly log | Step down per 14.1 |
| No service; large group mid-face | AMBER | Stores up; watcher; Sun daily | GREEN 3 days after it passes the middle with nothing else |
| No service; daytime fade-out | AMBER, 3 days | Note the minute | RED if aurora or compass follow |
| No service; aurora far too low, or compass beyond limit twice | RED | Column B or C; compass every 10 min | Compare neighbours' logs |
| Lights out, nothing else seen | Unknown | Column C first; then C04 ch 1 section 7 | Start the log |
| Rumour only | AMBER, low | Fill water, charge; seek a second source | Never RED on a rumour |

## 17. What NOT to do

- Do not look at the Sun by any means except the pinhole screen; do not use binoculars, telescope or lens.
- Do not touch a long wire, fence or pipe to see if it is live.
- Do not keep a battery lamp, magnet, speaker or knife near the compass.
- Do not call RED on one reading or a rumour; do not call GREEN early.
- Do not trust a hazy-day image; log "no view."
- Do not predict a storm from compass or aurora; they show one that has arrived.
- Do not use a phone's compass or clock as the station.
- Do not let the watch replace chapter 2's work, or send a watcher out alone for hours in the cold.

## 18. Failure modes and troubleshooting

| What you see | Likely cause | Do |
|---|---|---|
| Needle moves when people walk up | Keys, buckle, watch | Stand 1 m back; read from a marked spot |
| Reading shifts 3 degrees after the stand moved | Board tilted or moved | Re-level; repeat the 90 degree test; new baseline |
| Quiet scatter above 1 degree | Iron or a wire near; sticky needle; draught | Move 5 m; switch off batteries; tap the case; cover the dish |
| Swing does not return | Needle stuck; lasting iron change | Tap; check iron; compare next day |
| Image oval or soft | Hole too big; screen not square; box short | Remake at 1 mm; square the screen; lengthen |
| No spots on days with reported groups | Image faint or small | Lengthen the box; darken the screen end |
| Radio quiet on all bands at night | Set, aerial, flat battery | Test on a known local station |
| Log gaps | Watcher tired | Write the gap and reason; add a watcher |

## 19. Variants

**Standard (service, grid, internet).** Read the service's levels (Table 1), compute your geomagnetic latitude once, stay GREEN, decide with sections 4 to 7 and 16. The compass and sunspots are for learning and fallback.

**Resource-constrained (grid up, no service).** Build the viewer and stand, take the baseline, keep the log, hold a standing outage reserve (C04 ch 8), since you will get no hours.

**Emergency (service lost, storm suspected).** Build nothing first. Hand compass on a flat stone, one log line an hour, your eyes for aurora. Chapter 2 first.

**Last resort (years after collapse).** A notebook, a magnetised needle on a cork, a pinhole in a board, a watcher. Keep the three states and the log. A station of this kind **recognises** storms and teaches your community its pattern; it never promises warning hours.

## 20. Quick-reference card

> **WARNING AND WATCHING. CUT OUT AND KEEP BY THE LOG.**
>
> **NEVER LOOK AT THE SUN.** Pinhole screen only, back to the Sun.
>
> **THE CLOCK.** Light 8 minutes. Cloud: 2400 km/s = 17 h; 1600 = 26 h; 800 = 52 h; 400 = 104 h. **Count from the flare, not the news.** Last-hour alert 10 to 60 minutes.
>
> **SCALES.** G (field): G1 Kp5, G3 Kp7, G5 Kp9. R (radio): R3 = X1, R5 = X20. S: polar radio, satellites. **G4 and G5: act. G1 and G2: usually watch.**
>
> **AURORA AT** (geomagnetic latitude): G5 40, G4 45, G3 50, G2 55. Find yours in Table 3. Far lower than your row: **RED.**
>
> **STATES.** GREEN: 3 readings a day, Sun on clear days. AMBER: watch G3+, big group mid-face, or fade-out; start column A; compass every 3 h. RED: warning, odd aurora, compass beyond limit, sparks, lights out; stay in, unplug, compass every 10 min, hourly log. Step down: 24 h after the last sign, then AMBER 3 days.
>
> **COMPASS.** Baseline = middle of 21 quiet readings. Limit = larger of 2 degrees and 3 x quiet scatter. Two readings 10 min apart beyond it, iron checked: disturbed.
>
> **ALWAYS.** Watch from the ground. Touch no wire, fence or pipe. Water first.

## 21. Cross-references

C04 ch 1 (arrivals, terms, Table 5 travel times; its section 7 uses this chapter's compass); ch 2 (action columns); ch 4 (induced currents); ch 5 (radio); ch 6 (true north, noon, time); ch 7 (radiation storm); ch 8 (long outage); ch 9 (alert chain, pooled logs); ch 11 (materials); ch 12 (printable forms). A01 ch 4, ch 5, ch 6; A04 (Vol 4) ch 2, ch 5; A07 ch 1 to ch 3, ch 5, ch 10, ch 12; A09 ch 9; C03 for grid-loss and pulse questions.

## 22. Figure list

For the illustrator; plain monochrome line drawings.

1. **C04-F01. Flare-to-storm time line** (exists, `development/illustrations/C04/C04-F01-flare-to-storm-timeline.svg`): log time axis 1 minute to about 7 days; markers at 8.3 minutes, 17.6 hours, 2 days. Add a short bar for the last-hour alert and check labels against Table 2.
2. **C04-03-2. Three warnings:** satellite watching the Sun (days to hours), satellite near Earth (10 to 60 minutes), person at a compass stand (at arrival).
3. **C04-03-3. Scales:** three ladders (G, R, S), five levels each, with aurora latitude beside G2 to G5.
4. **C04-03-4. Geomagnetic latitude:** world map with straight map-latitude lines and curved geomagnetic lines; three sites with both values.
5. **C04-03-5. Pinhole viewer:** side view of a 2 m box (foil hole one end, white screen the other, side opening with cloth, person with back to the Sun); a crossed-out person looking at the Sun; a card with a Sun outline and spots.
6. **C04-03-6. Compass stand:** post, level board with bubble bottle, pegged compass, true-north line, 5 m clearance arrow.
7. **C04-03-7. Needle compass:** dish of water, cork with needle, rim marks, north line.
8. **C04-03-8. Aurora sketch sheet:** horizon with fist scale (10 degrees each), compass rose, colour key.
9. **C04-03-9. Baseline and limit:** a week's readings as a flat band, baseline, two dotted limit lines, one excursion.
10. **C04-03-10. Three states:** GREEN, AMBER, RED panels with triggers and actions.
11. **C04-03-11. Log page** with the columns of section 14.2.

## 23. Sources

**Read this run.** US National Oceanic and Atmospheric Administration, Space Weather Prediction Center, "NOAA Space Weather Scales", https://www.swpc.noaa.gov/noaa-scales-explanation, read in full 2026-12-05 through a page-fetch tool. Source of Table 1 (levels, measures, frequencies, effects, aurora latitudes). Logged in `registers/SOURCE-CACHE.md`.

**Taken from earlier drafts, not re-read.** Draft D1 (`development/C04/C04-ch1-20261204T030000Z-...md`): stand, needle compass, first reading rule, log layout, 17.6 hour example, share-of-days arithmetic. Draft D2 (`development/C04/C04-ch2-20261204T120000Z-...md`): geomagnetic latitude formula and the 2025 pole (80.79 N, 72.76 W), which D2 says it read on a National Centers for Environmental Information model page. The Carrington 17.6 hours is from a secondary encyclopaedia page via D1.

The pinhole viewer, sunspot rule, baseline-and-limit rule, watch states, step-down periods and station notes are the writer's own, untested.

## 24. Verification notes

**Safety-critical items first.**

| Item | Status |
|---|---|
| Never look at the Sun; no binoculars, telescope, lens, sunglasses, film | Standard eye-safety rule, **no named source read** `[UNVERIFIED]` |
| Pinhole projection is safe with back to the Sun; lens warning | Standard method, **not checked this run** `[UNVERIFIED]`; an eye-safety or astronomy source should confirm before print |
| Keep off long wires, fences, pipes; observe from 3 m | **No utility source read**; 3 m is the writer's choice, unlike 10 m for a fallen line in C04 ch 2 (also unverified) `[UNVERIFIED]` |
| Stand 5 m from iron or wires, 1 m from small iron | Writer's practical rules, untested `[UNVERIFIED]` |
| Aurora latitudes G2 to G5 (55, 50, 45, 40) and Table 1 levels, measures, frequencies | **Read this run** on the NOAA page |
| Travel times, light time, last-hour times | Arithmetic from 149 600 000 km; re-run in code; the 1.5 million km satellite distance and 17.6 hours are `[UNVERIFIED]` |

**Other `[UNVERIFIED]` items.** (1) Meanings of watch, warning, alert, summary. (2) Forecast timing error, and that strength is known only 10 to 60 minutes ahead. (3) That many flares have no cloud. (4) Sun's rotation time; the mid-face rule. (5) Aurora colours, hand angles. (6) Horizontal field ranges, storm swing sizes, sluggish needle near the pole. (7) The 2 degree limit, factor 3, 10 minute interval, 24 hour and 3 day step-down, and the whole compass indicator: proposals, untested. (8) Needle daily drift; wire and radio behaviour in section 13. (9) The 2025 pole position and the centred-dipole model, which only approximates real boundaries. (10) Needle compass accuracy and floating method. (11) NOAA's per-level day counts treated as a share of days (a planning simplification).

**What was done.** Arithmetic of sections 5 to 12 re-run in `manuscript/C04/calc/ch03_calc.py` (output `ch03_calc.out.txt`); examples 1 to 6 re-derived by hand. One page read. **Not done:** independent re-run; field test of the viewer, stand, needle compass or rule; reading a service's own definitions; an eye-safety source; print proof; specialist review (space weather, power, radio, eye safety).
