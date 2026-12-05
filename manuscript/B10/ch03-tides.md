# B10 Chapter 3: Tides without a tide table

Volume B10 Coastal and island. Chapter status: complete draft, written 2026-12-05 by task T2, in one part. It builds on the development draft D1 (`development/B10/B10-ch1-20261204T010000Z-tides-timing-and-shore-access-windows.md`) and on B10 ch 1. Not specialist-reviewed, not reviewed by a mariner or a pilot, not field-tested: no pole, log, window or stream measurement in this chapter has been tried by the writer. All tide arithmetic was re-run in code on 2026-12-05 (`manuscript/B10/calc/ch03_calc.py`, output `ch03_calc.out.txt`; the older script `review/calc/B10_tide_calc.py` was also re-run and its output is identical to the saved file). The only web lookup that bore on tides in this run returned nothing (section 18), so every tide figure here is either derived by the script from textbook constants entered from memory, or carried from D1, whose own sources were a NOAA teaching page on the lunar day and an encyclopaedia page on the rule of twelfths. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run. The crossing and window rules are safety-critical: they carry margins, and a plain statement of what the arithmetic cannot tell you (section 1 warning 1 and section 5.14).

## Purpose and when to use this chapter

Use this chapter whenever the water's edge matters: before you walk on a flat, a bar, a reef or a causeway, before you gather shellfish, set a trap or a weir, land or launch a boat, haul a boat out, camp near the water, site a wharf or a pole, or work in a channel or between islands. The sea rises and falls on a schedule that you can learn in a few days with a pole, a notebook and a way of counting time, and that you can then predict. It does eight things.

1. It says why the sea rises and falls, and why the pattern is not the same everywhere (section 5.1).
2. It tells you how to find out which pattern your shore has, in three days (section 5.2).
3. It shows how to make a tide pole and keep a tide log (sections 5.3 and 5.4).
4. It gives the time of the next high water from one observation, and from the Moon when you have none (sections 5.5 and 5.6).
5. It explains springs and neaps and gives the height of the water at any hour and the time at which a given level is covered or uncovered (sections 5.7 to 5.9).
6. It gives the weather correction (section 5.10).
7. It covers tidal streams, narrows, headlands, bores and river mouths, where the water moves sideways and kills boats and waders (sections 5.11 and 5.12).
8. It sets out one procedure for a crossing or working window on a causeway, bar, flat or reef, with its margins and its turn-back rule (section 5.14).

It does not give tide predictions for any named place. Nobody can, from a book, without the place. It also does not use tidal power: that is not covered in the core volumes and is not attempted here (B10 ch 1).

## 1. Safety warnings (read first)

1. **A calculation in this chapter is an estimate with a margin. It is never permission to cross, launch or stay.** The model is a smooth wave; real water is also moved by wind, pressure, swell and rivers, and by shapes of the shore that you have not measured. **What the arithmetic cannot tell you:** whether the channels behind you are already full; whether fog will hide the shore; whether the sill you measured is the highest point on the route; whether a swell will wash a crossing the model says is dry; whether the person you send is slower than your assumed walk; whether your clock is right. If any of these is in doubt, do not go. **When not to go:** with no pole record and no local advice; alone; in fog or rain that hides the far side; in wind from the sea or after a storm; at night, unless the crossing is routine for the people who live there; with a window shorter than the round trip plus the margins in section 5.14; with anyone who cannot walk fast.
2. **Do not cross, wade, gather or launch until you have watched two full tides** (about 24.8 hours, B10 ch 2 section 5.9). If you must move earlier, move only while the water is going out and turn back the moment it turns.
3. **The tide is at its fastest in the middle of the cycle, and the water is not the only thing that moves.** Half the range comes in the two middle hours (section 5.8). In the same hours the streams in channels are often at their strongest. A flat that looked dry and far from the water an hour before the middle of the tide can be knee-deep and cut off by channels an hour later.
4. **Never go alone, and never go without telling a second person the route and the return time.** Write both on the camp board (section 5.14, step 7). Carry a rope, a whistle, a stick and a dry layer.
5. **The turn-back rule is not negotiable.** At the planned turn-around time, or the moment the water edge begins to advance across the flat or the stream is felt to turn, whichever comes first, you start back. You do not finish the task first. You do not discuss it.
6. **A tidal stream is not the tide's height.** It is the water running sideways in a channel, between islands, round a headland or through a gap. It can run faster than you can row (section 5.11). It does not always turn at high and low water. Never swim, wade, anchor or row across a stream whose speed you have not measured. Never moor or stand at the down-stream side of a gap, a rock or a pier with the stream running (it can pin a boat or a person against it).
7. **A bore, a wall of water running up a funnel-shaped river or channel on a big tide, is possible in some estuaries.** Do not stay in a channel, on a bar or on a river bank at the time local people say it comes. Ask. The arithmetic here does not predict one.
8. **Weather raises the sea above the prediction.** Low pressure, an onshore wind and a swell can add half a metre or much more (section 5.10). A storm on a spring tide is the most dangerous combination (B10 ch 5). In wind from the sea and a falling barometer, add to every high water and shorten every window.
9. **Cold-water entry, mud, soft sand, slippery weed and rock, and fog** are the hazards of the tide's work. Cold water disables before it drowns and soft mud holds; see B10 ch 2 section 1 warnings 3, 4 and 8, which are complete and stand alone.
10. **Local knowledge outranks this chapter.** People who fish, gather and cross here know the hours, the bores, the bad channels, the sinking sand and the streams, and know them better than any log. Ask them. Write down what they say. Where they differ from this chapter, follow them, and learn why.
11. **A published tide table for a place, if one survives, is better than anything in this chapter for that place.** Use it, and use these methods as a check on it, not the other way round. A table is made for one place, to a stated datum and clock, and is wrong a few kilometres away in an estuary or round a headland. Check it against the pole.

## 2. Prerequisites and cross-references

You should be able to tell the time or count it, count days, add and subtract hours and minutes, and mark a stick in equal parts. You should have read B10 ch 1 sections 4 to 8 (reading the shore, the sea's day and month, the first measurements) and B10 ch 2 sections 1 and 5.9 (the first hours and the two-tide watch). Nothing here needs mathematics beyond the use of one table and, for two formulas, a calculator or a table of cosines. Worked examples are given for each.

- This volume: ch 1 (field signs, the eye-height staff, the first log, the sea's day, month and year), ch 2 (emergency rules, pegs, the cut-off drill), ch 5 (surge, which adds to every high water), ch 6 (landings and tide windows for boats), ch 7 (tidal stream and passages), ch 8 (gathering windows), ch 10 (a long record and sea-level change), ch 12 (blank logs and cards).
- A volumes: A07 ch 4 (units, time keeping and the seconds pendulum), A07 ch 5 (levelling and surveying a shore height), A07 ch 10 (the Moon, day count, weather and sky; the library text is `central-alberta-library/v07-c05-earth-science-weather-calendar.md` section 6), A08 ch 4 (watch rosters), A01 ch 11 (travel plans and signals), A06 ch 5 (causeways, slips and small piers).
- Other volumes: B01 ch 6 (sea ice and tide cracks), C09 (flood and sea-level rise as a catastrophe), B04 and B06 (climate and coast).

The library chapter already gives a short rule (section 6.2 there): two highs and lows a day about 12 h 25 min apart, spring tides a day or two after the new and full Moon, high water about 50 minutes later each day, and a local timing rule from the time of high water at the new or full Moon ("high water on full and change", section 5.6 here). This chapter keeps those rules, shows where they come from, and adds the rest.

## 3. Materials and tools, and how to make them

### 3.1 What you need

| Item | Standard | Local substitute or how to make |
|---|---|---|
| Tide pole (staff gauge) | A straight 3 to 4 m squared timber or pole, notched | A post, a boat's spar, a pier leg, a bamboo, a flat rock face with notches cut or painted; a row of pegs up the beach |
| Marking tool | A knife, saw or chisel; paint or soot and oil | A flint or shell edge; charcoal and fat; tar |
| A measuring rule | A tape or marked stick | A stick cut to a known body length (a forearm, a pace, a person's height recorded with their name); a cord with knots every 10 cm |
| A clock | Watch or clock | Counting; a sand-glass checked against the sun; a seconds pendulum (A07 ch 4); sun and shadow |
| Plumb line | A cord and stone | A cord and a nut or a shell |
| Notebook | Paper | Slate, scraped board, a smooth wood with a charcoal mark, knotted strings (one knot per day) |
| Float for streams | A stick or a bottle half full | A bunch of weed, an orange, a coconut, a small cloth bag with a stone |
| Measured length for streams | 50 m of cord | A known number of paces measured on dry beach |
| Beach pegs | 0.5 m stakes | Sticks, bones, stones |
| A way to count the Moon | A calendar | A tally stick (one notch per day from a new Moon); watching the Moon |

### 3.2 The tide pole

1. **Material and size.** A straight pole or squared timber, **3 to 4 m** long, longer than the largest range you expect plus about 1 m (if you do not know, guess long). It should be dense wood or a hard post that the sea will not rot in a month, or a wall or rock face. `[UNVERIFIED sizes]`
2. **Zero.** Choose the lowest water you have seen at a big ebb and set the zero there, or just below it. That is your own datum: all heights are measured from it, not from any official level. If a lower tide comes, move the zero down by a full number of tenths and note the change, or let readings run below zero as negative numbers. Never change the zero without writing it down.
3. **Marks.** Cut a notch every 0.1 m up from zero, a longer notch every 0.5 m, and a numeral every 1 m. Paint, tar or blacken the notches so they can be read from a distance. If you have no measuring rule, mark the pole in body lengths and write down whose.
4. **Fix.** Drive the pole 1 m into hard ground, or lash it to a pier or jetty leg or a post set in rock, vertical, checked with a plumb line from two directions. It must stand where there is water at every tide, in a sheltered place where waves do not break on it (the lee of a rock, a pier, a bay's inner shore), and where it can be read from dry ground. If a wave splashes the pole, you read the mean level of the wave, not the splash.
5. **A beach version.** If you have no pole: drive a row of pegs from the low water edge up the beach, 0.5 m of height apart if you can level them (A07 ch 5), and note which is wet. Or mark a rock face or a wall with paint. Every system must be linked to one fixed point, a **bench mark**: a notch in a rock or a corner of a wall above all tides. Measure from the bench mark to the pole zero, and write down the number. If the pole fails you can set a new one from the bench mark.
6. **Check** the pole for tilt and for the zero after every storm and every spring tide, with the plumb line and with the bench mark.

### 3.3 Substitution rule

No step ends at "consult a tide table". If a table is lost: observe (section 5.3), then predict (sections 5.5 and 5.6), then plan (section 5.14). If a clock is lost: count, or use the sun (A07 ch 10), and double the margins. If the pole cannot be built: use pegs and a bench mark (section 3.2, step 5). If you cannot observe at all: the last-resort rule of section 12.

## 4. Region-specific data: what is the same everywhere and what is not

| Quantity | Value or range | Same everywhere? | Where it comes from |
|---|---|---|---|
| Lunar day | 24 h 50.5 min (24.841 h) | Yes | Derived (section 6.1): 24 h x 29.5306 / 28.5306; compare the 24 h 50 min of a NOAA page, read for D1 |
| Time between two high waters on a regular coast | 12 h 25.2 min | Yes if the coast is a regular two-tide coast | Derived; same source |
| Time from low to high water | 6 h 12.6 min | As above | Derived |
| Daily delay of the same tide | 50.5 min (about 49 to 51 observed) | Yes for the Moon; the observed value varies a little | Derived; D1 example 49.3 min |
| Spring to spring | 14.77 days | Yes | Derived (half a synodic month, 29.5306 days) |
| Delay of the biggest tides after new or full Moon | commonly 1 to 2 days `[UNVERIFIED]` | No | Observe |
| High-water interval (time of high water after the Moon crosses the meridian) | 0 to 12 h and a fixed number for each place `[UNVERIFIED]` | No | Observe (section 5.6) |
| Tidal range | under 1 m (some enclosed seas) to over 10 m (a few funnel-shaped bays), commonly 1 to 6 m `[UNVERIFIED]` | No | Pole |
| Spring range compared with the mean range | about 1.5 times; neap range about half `[UNVERIFIED]`; ratio of springs to neaps about 2.7 in the two-component model of section 6.7 | Roughly, on two-tide coasts | Model; log |
| Number of high waters a day | 2 (regular), 1 (daily), 2 unequal (mixed) | No | Three-day test, section 5.2 |
| Weather effect | 1 cm per hPa of pressure change (0.995 cm in the script) | Yes for pressure; wind and swell vary | Derived |
| Tidal streams | 0 to over 5 knots in narrows `[UNVERIFIED]` | No | Float test, section 5.11 |

The first four rows are astronomy and arithmetic. They are the same on every sea shore. The rest are your shore, and are found by watching.

## 5. Numbered steps

### 5.1 Why the sea rises and falls, and why not everywhere the same

The Moon and the Sun pull on the sea. The sea does not simply bulge toward the Moon: oceans, bays and seas are basins with their own shapes and their own natural swing, and the Moon's pull sets them rocking, as a hand pushing a tray of water. Three results follow.

1. **The rhythm is the Moon's.** The Moon returns to the same place in the sky every **24 h 50 min** (the lunar day, section 6.1), because while the Earth turns, the Moon moves on in its own orbit. A regular coast has **two** high waters each lunar day, **12 h 25 min** apart, and two low waters between them. So the same tide comes about **50 minutes later each day**.
2. **The size depends on the Sun's help.** When the Sun and the Moon pull along one line (new and full Moon) the tide is bigger: **spring tides**. When they pull at right angles (the first and last quarter) it is smaller: **neap tides**. Spring to spring is half a lunation, **14.77 days**. (Spring has nothing to do with the season.)
3. **The shape and the clock belong to the place.** How high the tide gets, whether it has one high a day or two, and how long after the Moon crosses overhead the high water falls are set by the shape and depth of the sea and shore: a wide bay can have a range of a metre and a narrowing bay nearby a range of several; two harbours on one coast can have their high waters at different times. **These cannot be got from first principles with a notebook. They are found by looking at the water.**

A fourth point matters just as much: **there are three kinds of tide**, and the first test of any coast is which kind it has.

| Kind | What you see | Share of the world `[UNVERIFIED]` |
|---|---|---|
| Regular two-tide (semi-diurnal) | Two highs and two lows a lunar day, nearly equal | A large share of coasts |
| Daily (diurnal) | One high and one low a lunar day (24 h 50 min between highs) | Some coasts and seas |
| Mixed | Two highs and two lows a day of clearly unequal height, or a pattern that changes between a daily and a twice-daily form through the month | A large share of coasts |

Some places have double high waters or double low waters (the water stands, falls a little and rises again), and some enclosed seas have a tide so small that wind and pressure move the water more than the Moon does. D1 names Poole Harbour, the Solent and Weymouth Bay as places with double highs. Estuaries and rivers add their own levels. **The rules of sections 5.5 to 5.9 are for the regular two-tide coast. Section 5.13 says what to do where yours is not.**

### 5.2 Which kind of tide do you have? The three-day test

1. Fix a pole (section 3.2) or at least a row of pegs where the water is wet at every tide.
2. For **three days** read it **every hour** through the day and every 2 hours at night if you can, and at every change. Record the height and the time (section 5.4). If you cannot read it at night, read every time you wake, and record the times.
3. **Plot** the readings on paper: time along, height up (A07 ch 1 or any squared sheet). Or simply list the clock times and heights of every high and every low.
4. **Read the result.**
   - **Two highs and two lows a day, about equal, about 12 h 25 min apart:** a regular coast. Sections 5.5 to 5.9 apply as written.
   - **Two highs of clearly different height, or highs not evenly spaced:** a mixed coast. Section 5.13.
   - **One high and one low a day, 24 h 50 min apart:** a daily coast. Section 5.13.
   - **Highs and lows that do not follow a pattern, or a tide of a few centimetres that wind shifts:** a small-tide or weather-driven sea. Section 5.13.
   - **Two highs close together, or a double low:** a double tide. Section 5.13.
5. Also look at **the first three days' highs and lows and the daily lag.** Highs and lows move later each day by about 50 minutes if the Moon drives them. If they do not move later, or move much more or less, something else (a river, a lagoon, a wind) is running the tide.
6. **Keep the pole and the log for a lunar month at least** (section 5.7): the first month tells you the range at springs and neaps and the delay of springs after the new and full Moon.

### 5.3 Reading the pole

Read the water at the pole at the same distance every time, with your eye level with the water so the notch is read straight. In waves read the mean of the highest and lowest the water reaches over 10 seconds. A pole reads to about **0.05 m** in calm water `[UNVERIFIED, untested]`, and to about the height of the waves when it is rough. **High water and low water are flat**: the height changes very little for 20 to 30 minutes around the peak `[UNVERIFIED]`, so record the time by the **middle** of the stand (the average of the time it stops rising and the time it starts to fall), or by the turn of the floating weed line, and not by the first reading at the greatest height.

### 5.4 The tide log

Write down, for every observation: **date; clock time; Moon age in days (or the shape of the Moon); pole reading in metres; whether the water is rising, falling or still; wind direction and force; the barometer in hPa if you have one; notes** (swell, rain, fog, a river in flood). Two highs and two lows to a group of lines. A form is in section 7.4 and in ch 12.

Keep the log **every day, by the same two observers if you can**. After one lunar month you have your own table. After one year you have the whole pattern and the year's extremes, and after many years you have the sea level (ch 10). A tide log is among the most valuable records a shore community keeps: copy it, store it dry in two places, and teach the next generation to keep it.

**Worked example of a log use.** From the first three days of readings in the D1 and ch 1 example, high water was seen at 14:10 on day 0 and 16:38 on day 3. That is 148 minutes in 3 days, a mean lag of 49.3 minutes a day, against the 50.5 minutes the Moon gives. A difference of 1.1 minutes a day is 16 minutes in 14 days (ch03_calc, item 18), well inside the margins of this chapter. If your daily lag is more than 5 minutes different from 50, something other than the Moon is at work, or your timing is poor.

### 5.5 The next high waters from one observation (regular coast)

**Formula.** Later high waters = the observed high water + k x **12 h 25.2 min** (k = 1, 2, 3 ...). The same tide on the next day = the observed time + **50.5 min** per day. Low water falls about half a period, **6 h 12.6 min**, between highs.

**Worked example** (run in `ch03_calc.py`, item 2). High water seen at 14:10 on day 0.

| k | High water | Day |
|---|---|---|
| 0 | 14:10 | 0 |
| 1 | 02:35 | 1 |
| 2 | 15:00 | 1 |
| 3 | 03:26 | 2 |
| 4 | 15:51 | 2 |
| 5 | 04:16 | 3 |
| 6 | 16:41 | 3 |
| 7 | 05:07 | 4 |
| 8 | 17:32 | 4 |

Low waters fall about 6 h 12.6 min after each high (20:23 after the first high, 08:48 after the second: the script gives these for the first three highs).

After 7 days the same tide is 7 x 50.47 = 353 minutes, or 5 h 53 min, later. After 14.77 days (one spring to the next) the same tide is 12 h 25 min later, which is the other high water of the day: that is why a spring tide at midday on one fortnight is a spring tide at midnight the next.

**Limits.** This assumes a regular two-tide coast and a steady Moon. The real interval between high waters varies by roughly 15 to 30 minutes through the month in many places `[UNVERIFIED, planning figure]`. **After 7 days re-observe and correct.** Do not plan a crossing on a prediction more than a week old without a fresh observation, and never a crossing whose margin is smaller than the error you have found in your own log.

### 5.6 The next high waters from the Moon (when you have no recent observation)

If you have no pole record, and the Moon is visible, you can find the time of high water from the Moon alone, provided you know one fact about your shore: the **high-water interval** (I), the time from the Moon crossing the meridian to high water. You find it by one observation (below), after which it holds for that place.

**Step 1. The Moon's age.** The age is the number of days since the last new Moon (dark). Count by the Moon's shape if you have no calendar: new = 0, first quarter about 7.4, full about 14.8, last quarter about 22.1 days (the script: a quarter of 29.53 days is 7.4). A day count made earlier (A07 ch 10) is better. As a reference only, one secondary source (not confirmed against an almanac) gave a new Moon on 9 December 2026 at 00:51 UTC; from it the script gives the Moon's age as 8.0 days on 17 December and 15.0 days on 24 December `[UNVERIFIED]`. The true new Moon can differ from the mean count by up to half a day `[UNVERIFIED]`.

**Step 2. The Moon's crossing.** Looking toward the equator (due south in the northern hemisphere, due north in the southern), the Moon is highest at its **upper transit**. At new Moon it crosses at about 12:00 local mean solar time, and each later day about **50.47 minutes** later:

transit time = 12:00 + 50.47 min x (Moon age in days), wrapped to 24 h.

| Moon age (d) | Upper transit (local mean solar time) | Lower transit |
|---|---|---|
| 0 (new) | 12:00 | 00:25 |
| 1 | 12:50 | 01:16 |
| 3.7 | 15:07 | 03:32 |
| 7.4 (first quarter) | 18:13 | 06:39 |
| 11.1 | 21:20 | 09:45 |
| 14.8 (full) | 00:27 | 12:52 |
| 18.5 | 03:34 | 15:59 |
| 22.1 (last quarter) | 06:35 | 19:01 |
| 25.8 | 09:42 | 22:07 |

(The script. High water follows both transits, the lower one being 12 h 25 min after the upper.) Local mean solar time differs from a clock by your longitude offset, any summer-time shift and up to 16 minutes through the year (the equation of time; A07 ch 10). All these unknown clock conventions are removed by calibrating I with your own observation, as follows.

**Step 3. Calibrate I once.** Observe one high water at the clock time H on a day when the Moon's age is a. Then I = H minus the transit time for age a, wrapped to 12 h 25 min. **Worked example.** High water seen at 16:30 at new Moon (transit 12:00): I = 4 h 30 min. At first quarter (age 7.4, transit 18:13) high waters are predicted at 18:13 + 4:30 = **22:43**, and 12 h 25 min later, 11:09 the next morning (the script gives 22:43 and 11:09). At full Moon (transit 00:27): 04:57 and 17:22. At age 3: 19:01 and 07:27. At age 10: 00:55 and 13:20.

**Step 4. The quick form: "high water on full and change" (HWFC).** The same result in a form that needs no table of transits: note the time of high water on a **new or full Moon day** at your spot, HWFC. High water on any other day is about

**HW = HWFC + 50.47 min x (days since the nearest new or full Moon),**

adding days after and subtracting days before (this is the library's rule, `v07-c05` section 6.2, with the 50 minutes made exact). **Example** with an invented HWFC of 16:30: 1 day after, 17:20 (and 12 h 25 min earlier or later); 3.7 days after, 19:37 (the same as the transit method with I = 4 h 30, which the script confirms); 3.7 days before, 13:23; 7.4 days after (a quarter Moon), 22:43. The pair of highs of each day are that time, and the time 12 h 25 min before or after. Reset the count at each new and full Moon: the method restarts every 14.77 days, and using 14.8 d instead of 14.77 d makes a 1.5-minute error, which is nothing.

**Limits.** The high-water interval is not quite constant: at some places it changes through the month `[UNVERIFIED]`. **Assume ±1 hour** until your own log shows better. Do not plan a crossing with less than the margins of section 5.14.

### 5.7 Springs and neaps

**What they are.** At new and full Moon the tides are biggest (springs); around the quarters smallest (neaps). On most coasts the biggest tide comes **one to two days after** new or full Moon `[UNVERIFIED as a general figure]`. Find your own delay: it is the number of days after the new or full Moon on which the log shows the greatest range.

**How big.** On a regular coast two main components decide the range: the Moon's (about 12 h 25 min period) and the Sun's (12 h exactly). A two-component model, with the Sun's amplitude 0.46 of the Moon's (a figure from memory, `[UNVERIFIED]`), gives these results (script, item 8): spring range about **1.46 times the mean range**, neap range about **0.54 times** it, and a ratio of spring range to neap range of about **2.7**. The beat between the two components comes to **14.77 days**, which is spring to spring. So for a mean range of 3.6 m, springs are about 5.3 m and neaps about 1.9 m; for 2.0 m, about 2.9 m and 1.1 m; for 6.0 m, about 8.8 and 3.2 m (the script). Real shores differ. Your log will give your own ratio.

**What this means for work.**
- **Spring lows** are the lowest of the month: the best shellfish and weed gathering, the widest flats. They are also the day the furthest-out people are caught by the fastest tide.
- **Spring highs** reach the spring line (ch 1 section 4.1) and, with a storm, the storm line. Stores and boats are kept above them.
- **Neap tides** do not uncover the flats and cover less of the beach. **A boat hauled out on the top of a spring tide may not float again for a week or more** `[UNVERIFIED]` (B10 ch 2 section 5.12).
- **A causeway or bar that is usable at springs may not be usable at neaps**, and the reverse. A crossing that is open at low water on a spring tide can be **closed at neaps** because the low water does not fall as low. The script's worked case (section 5.14): sill 1.8 m, margin 0.3 m, limit 1.5 m; with a neap low of 1.5 m the limit is never below the water: no usable window.
- **Low water at springs falls at about the same clock time, month after month, at any one place** (because springs come at new and full Moon, when the Moon crosses at about noon and midnight) `[UNVERIFIED as stated; follows from section 5.6]`. Once the log shows that time for your shore, you know the hours of the best gathering tides for good.
- **Equinoxes and solstices.** Tides are often larger near the equinoxes (March, September) and smaller springs near the solstices `[UNVERIFIED]`. Re-observe near them.

### 5.8 Height of the water at any hour: the rule of twelfths and the cosine curve

The water rises and falls like a smooth wave: slowly near high and low water, fastest in the middle.

**The rule of twelfths.** Divide the half-cycle (about 6 h 12.6 min, from low to high or high to low) into six equal intervals of about **1 h 02 min** each (6.21 h / 6 = 1.035 h; the script). In the six intervals the water changes by **1, 2, 3, 3, 2, 1 twelfths** of the range. After 1, 2, 3, 4, 5 and 6 intervals it has covered 1/12, 3/12, 6/12, 9/12, 11/12 and 12/12 of the range. **Half the range comes in the two middle intervals.** The rule is a rough approximation: it assumes a smooth wave and ignores double highs and lows, and should be used with great caution for navigation (the encyclopaedia page read for D1 said so).

**The cosine curve.** The smoother model used in the scripts: height above low water = R x (1 − cos(π t / 6.2103)) / 2, where R is the range and t the time in hours since low water. Fraction of the range risen at t = (1 − cos(π t / 6.2103)) / 2.

**Worked example** (invented round values; LW 0.5 m, HW 4.1 m, so R = 3.6 m; script item 5).

| Interval | Hours after LW | Twelfths model (m above datum) | Cosine model (m above datum) | Difference (m) |
|---|---|---|---|---|
| 0 | 0.00 | 0.50 | 0.50 | 0.00 |
| 1 | 1.04 | 0.80 | 0.74 | +0.06 |
| 2 | 2.07 | 1.40 | 1.40 | 0.00 |
| 3 | 3.11 | 2.30 | 2.30 | 0.00 |
| 4 | 4.14 | 3.20 | 3.20 | 0.00 |
| 5 | 5.18 | 3.80 | 3.86 | −0.06 |
| 6 | 6.21 | 4.10 | 4.10 | 0.00 |

The largest difference between the two is 0.016 x R: 0.06 m for R = 3.6 m. That is smaller than the errors from weather and from the place. **Use the rule for estimates in a notebook. Never use it for water depth over a bar or channel where less than about 0.5 m of margin would drown a boat or a person** (planning figure, `[UNVERIFIED]`).

**Rate.** The water rises fastest at mid-tide at **πR / (2 x 6.21)** metres an hour: 0.25 m/h for R = 1.0 m, 0.51 for 2.0, 0.91 for 3.6, 1.52 for 6.0 and 2.53 for 10.0 (script). In the first interval it rises R/12 only (0.30 m for R = 3.6), and in the two middle intervals R/2 (1.8 m). **That is why the flat is dry and then suddenly not.**

**Falling tide.** The same numbers in reverse order.

### 5.9 When is a given level covered or uncovered?

**Formula** (cosine model). For a level h at the fraction f = (h − LW) / R of the range, the time from low water to reaching h on the rise is

**t = (6.2103 / π) x arccos(1 − 2f) hours,**

and the same time before low water on the fall. The water is **below** the level h for a window of **2t** centred on low water.

**Worked table** (LW 0.5 m, HW 4.1 m; script item 6):

| Level h (m) | f | Time from LW to reach it | Window below it, centred on LW |
|---|---|---|---|
| 0.8 | 0.083 | 1 h 09 min | 2 h 19 min |
| 1.2 | 0.194 | 1 h 48 min | 3 h 37 min |
| 1.5 | 0.278 | 2 h 12 min | 4 h 23 min |
| 2.0 | 0.417 | 2 h 46 min | 5 h 33 min |
| 2.3 | 0.500 | 3 h 06 min | 6 h 13 min |
| 2.8 | 0.639 | 3 h 40 min | 7 h 19 min |
| 3.4 | 0.806 | 4 h 24 min | 8 h 49 min |

**If you have no calculator.** Use the rule of twelfths backwards. On the mid-tide level (f = 0.5) the time is 3 h 06 min. For a level at f = 1/4 the time is about 2 h 04 min (two intervals) and at f = 1/12 about 1 h 02 min (one interval); the table above gives the cosine values. For a quick plan use the next lower row of the table and add a margin.

**Check the answer against the pole** the next time the tide passes the level.

### 5.10 Weather: pressure, wind and swell

**Pressure.** Low pressure lets the sea rise. The effect is Δh = Δp / (ρ g) = 100 Pa / (1025 kg/m³ x 9.81 m/s²) = **0.00995 m per hPa**, about 1 cm per hPa (script; sea-water density is a standard value not checked here). A fall from the standard 1013.25 hPa to 1000 hPa raises the sea 0.13 m; to 990, 0.23 m; to 980, 0.33 m; to 970, 0.43 m; to 960, 0.53 m; to 940, 0.73 m. High pressure depresses it: at 1030 hPa the sea stands about 0.17 m below. This needs a barometer. If you have none, the signs are the weather's (A07 ch 10).

**Wind and swell.** Wind blowing toward the shore piles water up against it, and swell and breaking waves raise the water level further and wash above it. **These are not calculated here** (B10 ch 5). Storm surges of several metres are reported in the literature `[UNVERIFIED]`.

**Rule.** When the barometer is **below about 1000 hPa and the wind is onshore, add at least 0.5 m to every predicted high-water height**, take the camp and store line above it, and shorten every window (planning rule, assumed). With a gale or a swell and no barometer, assume more. **A high water that comes earlier or higher than predicted is the sea telling you to leave the flat.**

**Offshore wind and high pressure** make the low waters lower and the highs lower than predicted. A window that opens longer in such weather is not a reason to stay longer: the water returns.

**Rivers.** After heavy rain or snowmelt a river adds water at the head of an estuary and slows the fall of the tide there; the low water in the estuary is higher than at the coast, and may not fall at all. **A level that will not fall is a flood or a surge: stay above the wrack line** (section 11).

### 5.11 Tidal streams: the water that moves sideways

**What they are.** The rise and fall is the height. In channels, between islands, round headlands, over bars and through gaps the water also runs sideways, in and out, as a **tidal stream** (or tidal current). It is not the same as the tide's height. It does not always turn at high and low water. A stream may run most strongly when the water is at mid-height, and be slack at high and low water (so-called standing-wave coasts), or run most strongly near high and low water and be slack at mid-height (progressive coasts) `[UNVERIFIED as stated]`. At most places the stream is a mix, and turns an hour or more away from high or low water. **Find the time of the turn at your places by observing it** and write it as "the stream turns about so many hours before or after high water at the pole".

**How strong.** A tidal stream is measured in knots (nautical miles an hour); 1 knot = 1.852 km/h = 0.514 m/s. A rowed boat makes about 4 km/h `[UNVERIFIED]`. A stream of 2 knots is 3.7 km/h, about 1 m/s. In narrows, round headlands and across bars, streams of many knots are reported `[UNVERIFIED]`. **A stream the same speed as your boat holds you still, and a stronger one carries you backward**: no rowing helps (ch 6 and ch 7).

**Where it is strongest.**
- **Gaps and narrows.** By continuity, water that passes through a narrower gap must go faster: A1 v1 = A2 v2. A channel 400 m wide and 5 m deep with a stream of 1 km/h that narrows to a gap 100 m wide and 5 m deep speeds up to 4 km/h. A gap 5 times narrower gives a stream 5 times faster (script, item 10).
- **A bay with a small mouth.** A bay of 2 km² and a range of 3 m must pass 6 million m³ of water in the half-tide of 6.2 hours: a mean flow of 268 m³ per second. Through a gap 100 m wide and 5 m deep that is a mean stream of 0.54 m/s, and the fastest, mid-tide, is faster (script). **The bigger the bay compared with its mouth, the stronger the stream in the mouth.**
- **Headlands.** The stream accelerates round a point and often throws up a race (a line of steep, confused waves) off it, and an eddy behind it that runs the other way. The foot of a headland is also the commonest place to be cut off on foot (ch 1 section 4.5).
- **Over a bar at an inlet or a river mouth.** The outgoing stream against an incoming swell makes a wall of steep breaking waves (ch 6).
- **Estuaries.** The stream may run out for much longer than it runs in, because the river flow adds to the ebb.

**Signs.** Smooth and rough bands side by side, lines of foam and weed, swirls, boils, standing waves in a channel, a buoy or a post leaning, a moored boat swung and lying against the wind. Water that looks like a river is moving like one.

**To measure a stream.** Mark 50 m on the shore (50 m of cord, or about 70 paces if your pace is about 0.7 m `[UNVERIFIED]`). Throw a float in at the upstream end and time it over 50 m. Speed = 50 / seconds (script, item 17):

| Float takes for 50 m | Stream |
|---|---|
| 100 s | 0.50 m/s, 1.8 km/h, 1.0 knot |
| 60 s | 0.83 m/s, 3.0 km/h, 1.6 knots |
| 30 s | 1.67 m/s, 6.0 km/h, 3.2 knots |
| 20 s | 2.50 m/s, 9.0 km/h, 4.9 knots |
| 10 s | 5.00 m/s, 18 km/h, 9.7 knots |

A person wading is unsteady in water at about 1 m/s (50 m in 50 s) and deeper than the knee `[UNVERIFIED]`. A rowed boat of 4 km/h (1.11 m/s) cannot make headway against a stream that carries a float 50 m in 45 s or less.

**Log the stream.** At the narrows and gaps you use, time the float at **every hour for a tide cycle**, and write the speed, the direction, and the pole height at the same time. After two cycles you know when it turns and how fast it runs. Add the Moon age. Springs run harder than neaps (more water to move).

**Stream and a boat's course.** A boat that steers straight across a stream drifts down it. To hold a line across a stream of speed s with a boat speed b, steer **up-stream** of the line by an angle a with sin a = s / b, and make good a speed of √(b² − s²). With b = 4 km/h: stream 1 km/h, steer 14 degrees up, make good 3.9 km/h; stream 2 km/h, 30 degrees, 3.5 km/h; stream 3 km/h, 49 degrees, 2.6 km/h; stream 4 km/h, no course holds (script, item 10). While stopped, a stream of 2 km/h for 3 hours carries you 6 km. Ch 7 has the full triangle.

**Wading and streams.** Never wade across a stream you have not measured, and do not cross one running at more than about 1 m/s `[UNVERIFIED]` unless you must, in line, on a rope, with a stick. The tide turns in a channel: a crossing started at slack may be in running water when the stream comes on.

### 5.12 Bores, river mouths, bars and lagoons

- **Bore.** In a few funnel-shaped estuaries and channels a big tide arrives as a steep wave or a rushing front running up the river against the flow, sometimes at a walking pace or faster `[UNVERIFIED]`. If local people speak of one, learn when (usually the biggest spring tides), where, and keep boats and people out of the channel and off the low banks at those times. The arithmetic here does not predict a bore.
- **River mouths.** The river's own level is added to the sea's. Up the river the tide arrives later than at the coast, the range falls, and the river's flow can stop the water falling at low tide (section 5.10). Put a pole at each place that matters and log the **lag** (time at the pole against time at the coast pole). The lag is steady enough to plan with after a lunar month.
- **Bars.** Water over a bar is shallower than the channel on each side and breaks when the swell meets the ebb. Never cross a bar on the ebb with a swell running. Wait for the flood or for the swell to drop (ch 6).
- **Lagoons and enclosed bays.** A lagoon with a narrow mouth has a smaller and later tide than the open sea: the water cannot flow through the mouth fast enough to follow the sea. Its high water is later and its range smaller. Measure with a pole.
- **Reef platforms and atolls.** The tide covers and uncovers the reef flat; the pass through the reef carries a strong stream. Assume no safety on the reef flat at the turn of the tide (ch 8).

### 5.13 If your coast is not a regular two-tide coast

The rules of sections 5.5 to 5.9 do not apply as written. What to do:

**Daily coast (one high a day).** The period between highs is the lunar day, **24 h 50.5 min**; each day's high is **50.5 minutes later** than the day before (the same rule as before, but the single high water is the one you track). Low water is about **12.4 hours** after high (script, item 1). The rule of twelfths applies to the half-cycle of about 12.4 h, with an interval of 2.07 h instead of 1.035 h `[UNVERIFIED as a general statement]`. Find the Moon's link (section 5.6) with one observation: I is the interval between the Moon's upper transit and the single high, repeated each 24 h 50 min.

**Mixed coast.** Heights of the two highs, and of the two lows, differ, and the difference changes through the month. **The model (script, item 9)** of one twice-daily and one daily component shows it: with the daily part half the size of the twice-daily, the two highs of a day are of different heights (0.70 and 1.37 in the units of the script, so one high is much lower than the other); with the daily part equal in size, the highs are unevenly spaced (the script's 36 h example gives highs at hours 1, 11 and 25: 10 and 14 hours apart); with the daily part twice the size, there is one high a day (hours 1 and 26, 25 hours apart). The shapes in nature run between these. **What to do:** record every high and low for a lunar month, make a table by Moon age of the time and height of **both** highs and **both** lows, and use the table, not the formulas. **Plan on the lower high water's lower height for a crossing that needs the water to stay up, and on the higher low water for a crossing that needs the water to stay down.** In other words, for gathering and crossing, use the higher of the two low waters; for camping and mooring, use the higher of the two highs.

**Double high or double low.** The water stands, falls slightly and rises again. For a crossing, count the low that is not the lowest as a low only after the log shows its height. Use the lowest level of the long window, not the first low.

**Small tide, weather-driven.** If the range is a few centimetres to a few tens of centimetres, wind and pressure decide the level more than the Moon (section 5.10). Use a pole, and treat any rise as a surge. The windows of section 5.14 are then set by the weather, not the tide.

**Not sure.** Keep logging, use the log, and use the last-resort rule (section 12).

### 5.14 Setting a safe window on a causeway, bar, flat or reef

This is the one procedure of the chapter. It is for a **crossing** (a route that is dry or shallow only around low water) or a **working window** (gathering, trap tending, boat work on a flat). Do it every time, on paper, before going.

**Worked case** (invented round values). A causeway runs 1.5 km from the shore to an island. Its **sill** (the highest point of the route, found by levelling it, ch 1 section 7.1 and A07 ch 5) is **1.8 m** above your pole datum. At the next low water, observed or predicted, the pole reads 0.5 m at 06:00; the next high water is predicted at 4.1 m at 12:12. The round trip on foot is 1.5 km each way. Walking speed on wet sand is 2.5 km/h (assumed: **time yourselves**).

1. **Find the highest point of the route, the sill, by levelling the whole route**, not by looking. Mud and sand change; re-level the sill each spring. **Do not take it from memory.**
2. **Decide the safe water level.** The sill height minus a margin for waves and error: **0.3 m** in calm weather (assumed), **0.5 m or more** in swell or onshore wind. Limit = 1.8 − 0.3 = **1.5 m.**
3. **Fraction of range.** f = (1.5 − 0.5) / 3.6 = **0.278.**
4. **Half-window** = (6.2103 / π) x arccos(1 − 2f) = 1.9768 x 1.1105 = **2.195 h** = 2 h 12 min. The water is below the limit from 06:00 − 2 h 12 min = **03:48** to 06:00 + 2 h 12 min = **08:12**. Window length 4 h 23 min (script; D1 gives it as 4.39 h).
5. **Take the time margin off each end.** Do not step on the route until **60 minutes after the window opens** (the early water may be higher than planned), and be **back on dry ground 60 minutes before it closes** (assumed margins; double them if you have no clock or no pole). The usable window is 04:48 to 07:12 = **2 h 23 min**. At 2.5 km/h the 1.5 km take 36 minutes each way (22 minutes at 4 km/h; script item 15), so the round trip is 72 minutes and the party has about **1 h 11 min** to spend on the far side.
6. **Set the turn-back time.** The turn-back time is the latest moment you may start back. Work it backward from the end of the usable window: **07:12 minus the 36-minute walk = 06:36**. Out at 04:48, across by 05:24, on the far side 05:24 to 06:36. Write the **time of the turn-around** and the **moment the edge turns** as two triggers. **Whichever comes first, you go. If the tide is an hour wrong in the unsafe direction (the 08:12 limit really 07:12), the margin absorbs it.**
7. **Tell a second person** the route, the party, the turn-around time and the time you will be back, and write it on the camp board. If you are not back one hour after the end of the usable window, that person raises the alarm (ch 7, the overdue procedure, applies the same rule to boats).
8. **Check the water at the start.** The pole height now against the plan: **if the water is higher than the plan says it should be at this time, do not go.** If the tide is late or weather has raised it, the plan is wrong.
9. **Mark the highest water.** At each high drive a peg at the wet line; compare it with the previous peg and with the pole. This is how weather and spring-neap changes show in the field.

**How sensitive is the window to the sill and the margin?** The script (item 7) gives, for the same tide (LW 0.5 m, HW 4.1 m, centred on 06:00), a 60-minute time margin at each end, and the 72-minute walk:

| Sill (m) | Limit (sill − 0.3 m) | Window open | Usable (60 min off each end) | Time to spend over there |
|---|---|---|---|---|
| 1.0 | 0.7 | 1 h 53 min | 0 | none: do not cross |
| 1.4 | 1.1 | 3 h 20 min | 1 h 20 min | 8 min |
| 1.8 | 1.5 | 4 h 23 min | 2 h 23 min | 1 h 11 min |
| 2.2 | 1.9 | 5 h 19 min | 3 h 19 min | 2 h 07 min |
| 2.6 | 2.3 | 6 h 13 min | 4 h 13 min | 3 h 01 min |
| 3.0 | 2.7 | 7 h 06 min | 5 h 06 min | 3 h 54 min |

| Margin on the sill (m) | Limit | Window open | Usable (60 min off each end) | Time to spend over there |
|---|---|---|---|---|
| 0.3 | 1.5 | 03:48 to 08:12, 4 h 23 min | 04:48 to 07:12, 2 h 23 min | 1 h 11 min |
| 0.5 | 1.3 | 04:04 to 07:56, 3 h 53 min | 05:04 to 06:56, 1 h 53 min | 41 min |
| 0.8 | 1.0 | 04:29 to 07:31, 3 h 01 min | 05:29 to 06:31, 1 h 01 min | none: do not cross |

Read this: a sill 0.4 m higher gives about an hour more window; a margin of 0.5 m instead of 0.3 m (needed in swell) costs about 30 minutes of working time; **a margin of 0.8 m on this causeway leaves less than the round trip.** The model says the crossing is closed. **A closed window is an answer. Do not shorten the margin to make the window fit.**

**Neaps and springs.** The same sill, 1.8 m, with a neap tide (invented: LW 1.5 m, HW 3.5 m, range 2.0 m): the limit of 1.5 m equals the low water: f = 0, **no usable window at neaps** (script). At springs (invented: LW 0.0, HW 5.0, range 5.0 m), the half-window for the limit of 1.5 m is 2 h 17 min: about the same as at the middling tide, but starting from a lower low water. A causeway therefore has **windows of different length through the fortnight, none at some neaps**, and the log by Moon age gives them.

**The four conditions.**
- **Standard.** The numbers above, with the pole and the log, a clock, a rope, a second person.
- **Resource-constrained.** No clock, or no pole, only pegs: **double** the time margin (2 hours each end) and use the peg line. Cross only on the first half of the window.
- **Emergency.** No records. Cross only when two consecutive observations on the same Moon age confirm the window, never alone, and with margins doubled. Use the 50-minute rule from a single seen high or low (section 5.5).
- **Last resort.** No information at all: **do not cross.** Move only along high ground above the wrack line.

**Gathering and trap windows.** Use the same arithmetic for a rock platform or reef flat: the water level that covers the work area is the limit; the window is the time below it; the margin is the time to climb off to a place the water cannot reach, plus 60 minutes, and the turn-back is the turn of the water. On a reef platform and a rock shelf **swell** adds to the margin: use 0.5 m or more and never turn your back on the sea. Gathering is ch 8.

**Refloating a boat.** A boat aground at low water refloats when the water reaches the level at its keel. Use section 5.9 with the level of the keel (read it with the pole or a stick) and add a margin of 0.3 m. Then the time from low water to float is t. A boat left on the top of a spring tide may not float at neaps (section 5.7).

### 5.15 Keeping the tide table: your own tide book

After one lunar month of the log (about 29.5 days, two springs and two neaps) you can make a **table for the next month**:

1. List the days from one new Moon to the next, by Moon age 0 to 29.
2. Beside each, write the observed times of high and low water and their pole heights, for both tides of each day (mixed coasts) or one (daily).
3. Check the table against the **HWFC rule** and the transit method (sections 5.6): the differences are your errors.
4. Fill any gaps by the 50.5-minute rule. Mark every number **observed** or **calculated**. Use only the observed ones for a critical crossing.
5. Next month, repeat it and compare. The record should settle in two or three months.

Keep a **year book**: the highest water of each month, the month's biggest range, the time of the spring lows, and the storms, with the wind and pressure. That is the tide table of your shore. Ch 10 turns it into a record of the mean sea level.

## 6. Formulas and worked examples

All figures come from `manuscript/B10/calc/ch03_calc.py` (output `ch03_calc.out.txt`). Constants entered from memory and not checked in this run: synodic month 29.530589 days, sidereal month 27.321662 days, sidereal day 23.934470 h, sea-water density 1025 kg/m³, g = 9.81 m/s².

### 6.1 The lunar day and tide period

The Moon goes round the Earth in the same sense as the Earth turns, so it crosses the same meridian once every 24 h x S / (S − 1) hours, S the synodic month: 24 x 29.5306 / 28.5306 = **24.8412 h** = 24 h + 50.47 min. A tide period is half of that: **12.4206 h = 12 h 25.2 min**. Low to high is a quarter of the lunar day: **6.2103 h = 6 h 12.6 min**. A cross-check from the sidereal day and sidereal month, 23.9345 / (1 − 1/27.3217), gives 24.8438 h, 0.003 h different. NOAA's rounded figures (24 h 50 min, 12 h 25 min) agree.

### 6.2 Drift of the tide

The same tide shifts 50.47 min a day: in 7 days 353 min (5 h 53 min); in 14.77 days 12 h 25 min, so that a high at 14:10 returns at 14:10 after a lunation of 29.53 days.

### 6.3 Moon age and transit

Transit time = 12:00 + 50.47 min x age. The table of section 5.6 is from the script. An error of 1 day in the age gives about 50 minutes of error in the high water. **That is why the Moon method is ±1 h at best.**

### 6.4 High-water interval

I = H − transit(a), taken modulo 12 h 25 min. Example: H = 16:30, a = 0, I = 4 h 30 min. Predictions follow (section 5.6).

### 6.5 Height at any time

h(t) = LW + R (1 − cos(π t / 6.2103)) / 2. Twelfths model: the cumulative 0, 1, 3, 6, 9, 11, 12 over 12 at each of the 6 intervals. The largest difference of the two is 0.016 R.

### 6.6 Time a level is crossed

t = (6.2103 / π) arccos(1 − 2f). The inverse check: the height 2 h after low water (LW 0.5 m, HW 4.1 m) is 1.35 m (script), and the table of section 5.9 gives 1.2 m at 1 h 48 min and 1.5 m at 2 h 12 min: consistent.

### 6.7 Springs and neaps (two components)

For amplitudes M (Moon) and S (Sun) the range is 2 (M + S) at springs and 2 (M − S) at neaps. With S/M = 0.46 (from memory, `[UNVERIFIED]`): spring range 2.92 M, neap range 1.08 M for M = 1 (ratio 2.70); the beat of periods 12 h and 12.4206 h is 1 / (1/12 − 1/12.4206) = 354 h = **14.77 days**.

### 6.8 Daily and mixed tides

Model h(t) = cos(2π t / 12.4206) + r cos(2π t / 23.93 − 1.0) over 36 hours: r = 0: two equal highs a day; r = 0.5: two unequal highs (heights 0.70 and 1.37 in the units of the model); r = 1: unevenly spaced highs; r = 2: one high in about 25 hours. The model has no more than two components and shows the **form** of mixed tides. It does not give any real shore's pattern.

### 6.9 Weather

0.995 cm per hPa. 33 hPa below standard gives 0.33 m; 53 hPa, 0.53 m.

### 6.10 Streams

Continuity: v2 = v1 A1 / A2. Float speed: 50 m / seconds. Steering angle: asin(s / b). The bay-and-gap flow: volume = area x range; mean flow = volume / (6.21 x 3600 s); mean speed = flow / (width x depth).

### 6.11 Long records

At 2 to 4 mm a year (a figure of the order sometimes quoted for sea-level rise `[UNVERIFIED]`) the sea changes by 0.02 to 0.04 m in 10 years and 0.10 to 0.20 m in 50 years; at 10 mm a year 0.5 m in 50 years. One pole reading has an error of about 0.05 m, so a single year's mean from many readings is needed to see a trend: a 3 mm a year trend takes many years to exceed the error of one reading (about 17 years; averages of many readings shorten it, script item 13). Ch 10.

## 7. Tables

### 7.1 Tide summary for a regular coast

| What | How |
|---|---|
| Next high waters | observed HW + k x 12 h 25 min |
| Same tide tomorrow | + 50 min (50.5) |
| Low water | HW ± 6 h 13 min |
| HW from Moon | transit + I; transit = 12:00 + 50.5 min x age |
| HW from HWFC | HWFC + 50.5 min x days from new or full Moon |
| Heights by hour | 1, 2, 3, 3, 2, 1 twelfths of range, each interval about 1 h 02 min |
| Level covered | t = 1.977 x arccos(1 − 2f) hours from LW |
| Weather | +1 cm per hPa below 1013; add 0.5 m if below 1000 hPa and onshore wind |
| Springs | 1 to 2 days after new and full Moon; 14.77 days apart |

### 7.2 Window arithmetic card (fill in before every crossing)

| Line | Value | Example |
|---|---|---|
| 1 Sill height above pole datum | | 1.8 m |
| 2 Margin (0.3 calm, 0.5 swell or onshore wind) | | 0.3 m |
| 3 Limit = 1 − 2 | | 1.5 m |
| 4 LW height and time (observed or predicted) | | 0.5 m at 06:00 |
| 5 HW height | | 4.1 m |
| 6 Range R = 5 − 4 | | 3.6 m |
| 7 f = (3 − 4) / 6 | | 0.278 |
| 8 Half-window = 1.977 x arccos(1 − 2 x 7) | | 2 h 12 min |
| 9 Window = LW time ± 8 | | 03:48 to 08:12 |
| 10 Walking time one way | | 36 min |
| 11 Time margin at each end | | 60 min (double without a clock or pole) |
| 12 Usable window = 9 plus 11 at the start, minus 11 at the end | | 04:48 to 07:12 |
| 13 Turn-back time = end of usable window minus 10 | | 06:36 |
| 14 Second person told; alarm time | | alarm if not back by 08:12 |
| 15 Go or no-go | | |

### 7.3 Stream and boat

| Stream | Boat 4 km/h: steer up-stream | Speed made good |
|---|---|---|
| 1 km/h | 14° | 3.9 km/h |
| 2 km/h | 30° | 3.5 km/h |
| 3 km/h | 49° | 2.6 km/h |
| 4 km/h | cannot hold the line | none |

### 7.4 Tide log form

| Date | Clock time | Moon age (d) | Pole (m) | Rising / falling / still | Wind (dir, force) | Pressure (hPa) | Notes |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Group two highs and two lows to a day. Keep a second page for streams: time, pole height, float time over 50 m, direction.

## 8. Inspection and tests

- **Test of the regular-tide assumption.** Three days of hourly readings through two highs and two lows a day, plotted. Two roughly equal highs per day about 12 h 25 min apart supports sections 5.5 to 5.9.
- **Test of the 50-minute rule.** Observed lag per day over 3 days; the example gives 49.3 min against 50.5. Acceptable if within 5 minutes.
- **Test of I and the HWFC.** Compare predicted and observed high waters over one full lunar month; record the worst error and use it as the time margin.
- **Test of the rule of twelfths on your shore.** At one tide, read the pole every 62 minutes from low water; compare with 1, 3, 6, 9, 11, 12 twelfths of the range.
- **Test of the pole.** After each storm and spring tide: plumb, zero against the bench mark.
- **Test of a window.** Before the first real crossing, do a **dry run** at the start of a window with the whole party, to the half-way point, and back, timing yourselves. If the dry run takes longer than the plan, the plan changes.
- **Test of the sill.** Re-level the route each spring tide cycle; sand shifts.
- **Test of the stream log.** Measure the stream at the same gap at the same point of the tide on two different days; the speeds should agree within about a fifth `[UNVERIFIED]`.

## 9. Seasonal calendar

| When | What changes | What to do |
|---|---|---|
| Every day | The tide is about 50 minutes later | Read the pole; update the board |
| Every fortnight | Springs and neaps | Check the window against the springs' and neaps' ranges |
| Each month | Moon cycle | Remake the month's table; recalibrate I |
| Near the equinoxes (March, September) | Larger tides in many places `[UNVERIFIED]` | Re-observe; extra margin |
| Near the solstices | Smaller springs `[UNVERIFIED]` | |
| Storm season | Surge; low pressure; swell | Margins up; camps and stores above the storm line (ch 5) |
| After a storm | Sand moved; the pole tilted | Re-set the pole; re-level the sill |
| After heavy rain or snowmelt | River raises the estuary | Expect water that will not fall |
| Each year | The year's extremes | Update the year book |

## 10. Hazards, warning signs and what to do

| Hazard | Warning sign | What to do |
|---|---|---|
| Cut off on a flat or by a headland | Water in the low channels; the edge turns | Section 5.14 turn-back; B10 ch 2 section 1 warning 3 |
| A window that is closing early | Higher than plan at the start; swell; wind from the sea | Do not go; or go back now |
| Stream across a channel | Foam lines; leaning marks; a float moving fast | Measure; keep out above 1 m/s on foot, or the boat's speed |
| Race off a headland | Steep confused water in a line | Keep out; go round wide or wait for slack |
| Bar on the ebb with a swell | Breaking line across the mouth | Do not cross; wait |
| Bore | Local report; a distant white line up the river | Out of the channel and off the low banks, before it comes |
| Water that will not fall | River in flood or surge | Stay above the wrack line; do not cross |
| Mud and soft sand | Shine; quivering ground | Not alone; pole; spread your weight (B10 ch 2) |
| Fog on the flat | Shore gone | Do not start; if caught, stay put above the water or follow your own tracks back, with the rope |
| Cold water | Wind; cold sea | B10 ch 2 section 1 warning 4 |
| A wrong clock | Water different from plan | Re-time with the pole; double margins |

## 11. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Observed highs are not 12 h 25 min apart | Mixed or daily tide, or wind | Observe 3 days; use the pattern you see; drop the twelfths |
| Predicted high water is 1 to 2 hours wrong | I not constant; clock error; weather | Observe, correct, widen the margin |
| Water over the limit before predicted | Surge, swell, onshore wind, low pressure | Section 5.10; leave early; widen margin |
| The pole drifts or tilts | Soft ground; storm | Reset; re-zero from the bench mark |
| Two highs of different heights | Mixed tide | Record both; plan on the lower |
| The water will not drop | River flood or surge | Treat as an emergency; stay above the wrack line |
| The daily lag is 60 min or 40 min | Wind or a bad timing | Re-time; check the pole's stand |
| Spring tides not at the Moon you expect | Local delay; wrong Moon age | Look at the log; correct the age |
| Window figure comes out negative | Limit below low water | Never usable at this tide: no crossing |
| A stream different from the log | Spring or neap; river; wind | Measure again at that tide |
| Two people read the pole 0.2 m apart | Parallax; waves | Read eye level; the mean of 10 seconds; one reader |

## 12. Four operating conditions

- **Standard.** Pole, log, clock, rope, two observers, a lunar month of record, local advice. Use sections 5.5 to 5.14.
- **Resource-constrained.** No clock: count seconds, the sun's position, a sand-glass; record by sun, shadow and the Moon's shape. Pegs for the pole. Double all time margins.
- **Emergency.** No records at all. Use the 50.5-minute rule and the HWFC or the Moon from any one high water you see. Double margins. Cross only with two matching observations.
- **Last resort.** An unknown coast, no observation possible before you must move. **Do not enter flats, bars or causeways.** Move along high ground above the highest wrack line. Wait one full day (two highs) and mark the water edge with pegs at the start of the wait.

## 13. Maintenance

**Daily:** read the pole; log; update the board. **Weekly:** check the pole's tilt and zero; recompute the daily lag. **Monthly:** remake the month's table; recompute I. **After storms and each spring tide:** re-set the pole; re-level the sill; re-measure the highest water. **Seasonal:** observe near equinoxes and solstices. **Yearly:** the year book. **Always:** copy the log to a second place, and train a second reader.

## 14. Resource use

Two observers for about 15 minutes per observation; a training run of 3 days for the type; a lunar month for the table. A pole, some pegs, a rope and a notebook. The saving is fuel, boat risk and lost gathering days. No quantity of saving is claimed `[UNVERIFIED]`.

## 15. Quick-reference table (print on one page)

**TIDES WITHOUT A TABLE**

1. **Two full tides watched before any flat, bar, causeway or headland** (24.8 h).
2. **Which kind?** Three days of hourly pole readings. Two equal highs about 12 h 25 min apart = regular. Otherwise: plan on the worse case, log a month.
3. **Next highs:** observed high + 12 h 25 min each; same tide + 50 min a day; low = high ± 6 h 13 min.
4. **From the Moon:** HW = HWFC + 50 min x days from the nearest new or full Moon. Moon age: new 0, first quarter 7.4, full 14.8, last quarter 22.1. Precision ±1 h.
5. **Springs** 1 to 2 days after new and full Moon, every 14.8 days. Neaps between. Springs about 1.5 x mean range, neaps about half (check yours).
6. **Height:** 1, 2, 3, 3, 2, 1 twelfths of the range in six intervals of 1 h 02 min. Fastest in the middle.
7. **Level covered:** t = 1.977 x arccos(1 − 2f) hours from low water; f = (level − LW) / range.
8. **Weather:** below 1000 hPa and sea wind: add 0.5 m to every high; shorten windows; a level that will not fall means flood or surge.
9. **Streams:** float over 50 m. 50 / seconds = m/s. Above 1 m/s do not wade. Narrow gap = faster. Streams do not turn at high and low water: find your turn.
10. **WINDOW:** limit = sill − 0.3 m (0.5 m in swell). Half-window from line 7. Take the walk and 60 min off each end. Two triggers: the turn-back time or the edge turning, first one goes. A closed window is an answer.
11. **Tell a second person.** Route, party, back-by time, alarm time.
12. **Never alone. Never in fog. Never in sea wind after a storm.** If in doubt, do not go.

## 16. Cross-references and figure list

By volume and chapter: B10 ch 1 (field signs, eye-height staff, log), ch 2 (first hours, two-tide watch), ch 5 (surge), ch 6 (boats, landings, bars, windows), ch 7 (streams, passages, overdue procedure), ch 8 (gathering windows), ch 10 (long record), ch 12 (cards and logs); A01 ch 11; A06 ch 5; A07 ch 4, 5, 10; A08 ch 4; B01 ch 6; C09.

**Figures.**
- **B10-F01** (exists): rule of twelfths against the cosine curve for a rising tide, axes 0 to 6.21 h and 0 to 3.6 m, parts numbered 1 and 2: `development/illustrations/B10/B10-F01-rule-of-twelfths-20261204T010000Z.svg` (script `review/calc/B10_make_figure.py`).
- **B10-F09** (not yet drawn): the tide pole, with notches, zero, bench mark and plumb line.
- **B10-F10** (not yet drawn): spring and neap diagram: the Moon, Sun and Earth at new, quarter and full, with the range.
- **B10-F11** (not yet drawn): Moon-age dial with transit time.
- **B10-F12** (not yet drawn): causeway section with the sill, the limit and the margin line, and the window against the tide curve.
- **B10-F13** (not yet drawn): the tidal-stream triangle and a gap with a race.

## 17. Sources and verification notes

### Sources

- D1: `development/B10/B10-ch1-20261204T010000Z-tides-timing-and-shore-access-windows.md` (sections 1 to 16 and 18 folded in; sections 17 and 20 not reprinted). The draft's two numeric sources, as read for D1 on 2026-12-03 and 2026-12-04, are a NOAA teaching page on the lunar day (a lunar day is 24 h 50 min; highs 12 h 25 min apart) and an encyclopaedia page on the rule of twelfths (assumptions; "a rough approximation only"); a third, a secondary web page giving a new Moon at 00:51 UTC on 9 December 2026. They were not re-read in this run.
- `central-alberta-library/v07-c05-earth-science-weather-calendar.md`, section 6.2 (the four tide rules and the HWFC rule).
- `review/calc/B10_tide_calc.py` and `.out.txt`, re-run 2026-12-05: output identical.
- `manuscript/B10/calc/ch03_calc.py` and `.out.txt` (this run).
- B10 ch 1 and ch 2 of this volume.

### Verification notes (`[UNVERIFIED]` items, safety-critical first)

1. **Crossing and window margins:** the sill margin of 0.3 m (0.5 m in swell), the 60-minute time margin at each end, the 2 x margin rule in the resource-constrained case, the walking speeds of 2.5 and 4 km/h, the 0.5 m margin over a bar, the 1 m/s limit for wading and the stream figure of 1 m/s are **assumptions, not measurements.** Their arithmetic was run, their values were not tested. The user must time the party and measure the route. Never shorten a margin.
2. **The tide model:** the cosine curve is a model. The rule of twelfths differs by 0.016 of the range at most on a smooth wave and by more on a real shore. Neither describes a double high, a mixed tide or a stream.
3. **Moon method:** the astronomical constants (synodic month 29.5306 d, sidereal month, sidereal day) were entered from memory and cross-checked against each other (24.8412 h against 24.8438 h) and against the NOAA figures (24 h 50 min, 12 h 25 min); the reference new Moon of 2026-12-09 00:51 UTC rests on one secondary web source and was not confirmed against an almanac; the high-water interval being constant through the month, ±1 h as a planning accuracy, the Moon age by sight, and the delay of springs after the new and full Moon (1 to 2 days) are unchecked.
4. **Springs and neaps:** the Sun-to-Moon amplitude ratio of 0.46 (from memory) gives spring 1.46 and neap 0.54 times the mean; spring to neap ratio about 2.7. Not checked against any record. The beat period of 14.77 days follows from arithmetic.
5. **Weather:** 0.995 cm per hPa is arithmetic from the sea-water density (1025) and g (9.81); the rule "add 0.5 m below 1000 hPa and onshore wind" is an assumed planning rule; storm surge heights are not given.
6. **Streams:** the standing-wave and progressive-wave statements about when the stream is strongest, stream strengths in narrows, the continuity arithmetic (exact for equal depth), the bay-and-gap example (invented values), bore speed and occurrence are unchecked or invented examples.
7. **Daily and mixed tides:** the one-high-a-day period (24 h 50.5 min), the half-cycle of 12.4 h and the twelfths on a 12.4-h half-cycle are the same arithmetic on a different assumption, not checked. The mixed-tide demonstration is a two-component toy model with invented amplitudes. Shares of coasts of each kind are not given a number.
8. **Equinoxes and solstices tide sizes, tide ranges (under 1 m to over 10 m), tidal range of lagoons and the effect of river flood** are textbook statements, unchecked.
9. **Pole reading ±0.05 m, 20 to 30 min stand at high water, and the 1 cm per hPa:** untested; the first two are planning figures.
10. **Sea-level trends (2 to 4 mm a year):** quoted as an order of magnitude, unchecked.
11. **No field test, no review by a mariner, a pilot or a surveyor, no second person has re-run the calculation.**

### Inconsistencies noted

- The draft script (`B10_tide_calc.py`) prints the lower transit of the Moon at age 0 as 00:13; section 3 of the new script gives 00:25 (12:00 + 12 h 25 min). The new value follows from the definition. Other draft numbers match.
- The draft states the window at the worked case as "4.39 h"; the script gives 4 h 23 min (4.39 h is the unrounded decimal of 4 h 23.4 min, so the two agree).
- B10 ch 1 section 6.1 says the water edge "outruns people" on flat shores; B10 ch 2 section 6.1 shows that it does so only on the flattest shores with the biggest tides, and that most cut-offs come from channels filling behind the party. This chapter follows ch 2.
- The draft D1 says the margin is "the return-trip time plus 60 min" and then uses 60 min only. This chapter takes 60 minutes off each end of the window and then sets the turn-back time so that the walk back ends at the usable window's end.

## 18. Web lookups made in this run

All dated 2026-12-05, task T2. The four lookups of this task are also listed in B10 ch 2 section 18; the one that concerned tides is:

1. Search, restricted to NOAA tide-education domains: spring and neap tides and tide types. Result: no web results returned. Nothing recorded; the spring and neap statements stay `[UNVERIFIED]`.
