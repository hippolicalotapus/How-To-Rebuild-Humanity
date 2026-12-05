# D08 Chapter 2. Sound, beacons and running a relay line

Volume D08, Communications, computing and information technology. Status: complete draft (manuscript chapter). Verification level: arithmetic checked by script (`calc/ch02_calc.py`, output `calc/ch02_calc.out.txt`); no sound, beacon or roster method in this chapter has been field tested; every figure marked [UNVERIFIED] has not been read from a primary source. Extends chapter 1 (section 8 on sound and flags, sections 10 to 14 on relay lines and logs). Ranges for sound devices and the alarm code table are taken from the central Alberta library chapter on communications (v05-c06, sections 2 to 4), which marks them as unchecked; they are repeated here only with that mark.

## 1. Purpose and when to use this chapter

Chapter 1 showed how to see a neighbour and how to send one correct message. This chapter covers what a community needs once it has more than one link: a way to warn everyone at once without sight lines or electricity, a way to pass one important signal a long way fast, and a way to keep a chain of manned stations working week after week.

Use this chapter to:

- choose a sound device (drum, horn, bell, struck rail) and set up a short, fail-safe alarm code that every child and visitor can learn;
- build and operate a beacon (fire by night, smoke by day), and work out how long a chain of beacons takes and how much fuel each station must hold;
- use a lamp at night to send Morse or a counted code;
- agree a code table, a message form and a station log so that every station reads signals the same way;
- plan a duty roster: how many people a chain of stations really needs, how long a watch may last in cold, and how to relieve it;
- plan for failure: what to do when a station is silent, how to skip a dead station, how to acknowledge and retry, and how to stop a queue from growing without limit.

A beacon or an alarm carries almost no information (a few meanings, no details). A relay line of manned stations with codes and logs can carry short texts but slowly. Anything longer, or anything needing a signature, goes by courier (D07, chapter 11 of this volume). Authentication and message forms are in chapter 3; wire and radio are in chapters 4 and 5.

## 2. Warnings first

1. **A beacon is a fire lit on purpose, in the open, often in the dry seasons.** It can start a wildfire that costs more than the message was worth. Never light one, test or real, in a drought alert, in high wind, on dry grass or near standing timber, or without a cleared firebreak, water and a person who stays until it is out. The source library asks for a break of at least 30 m in every direction round a beacon [UNVERIFIED as sufficient; ch 1 used 3 m for a small signal fire, which is not enough for a large pile]. A 30 m radius means clearing about 0.28 ha (script, section F). Increase it in dry weather. See A01 and A08 (who may order a beacon lit).
2. **Smoke can poison.** Never burn tyres, plastics, treated timber or old oil. Use dry wood for fire, green boughs for smoke, stay upwind, never burn in a closed hut.
3. **Never strike or cut a gas cylinder as a gong**, even one believed empty; residual pressure can burst it. Use a rail, plough disc, iron triangle or bell.
4. **A false alarm costs lives later.** A community woken by false alarms ignores the true one. Do not test an alarm without notice (section 4.4).
5. **High posts kill.** Chapter 1 warning 4 applies: no ladder alone, rail or rope on every platform, come down at the first thunder.
6. **Cold.** In central Alberta winter a watcher standing still in hard frost can be injured in under an hour [UNVERIFIED; no threshold is given]. Relieve the post every hour, keep a heated hut near, check hands, face and speech at each change (A01 for first aid).
7. **Fatigue.** A watcher awake all night alone is not a reliable station; the roster arithmetic (section 9) puts a cost on this.
8. **A signal does not command, and cannot be trusted by default.** Anyone with fire or a bell can send one. Where lives depend on a message, check it by a second route (ch 1 warning 7; chapter 3).
9. **Hearing damage.** A bell, horn or drum at close range can harm; do not hang a bell at the ringer's ear and keep children away from a ringing bell. No exposure threshold is given.

## 3. Prerequisites and cross-references

- Chapter 1 of this volume: horizon and spacing (Tables 6.1 and 6.2), Morse timing (section 8), relay-line delay (section 10), the station log (section 14).
- A01 (fire, smoke, being found, cold injury); A04 (making a hollow horn, a bell mount, rope); A05 chapter 12 (couriers and messages at operating level); A07 chapters 2 and 4 (arithmetic, units) and chapter 12 (records).
- A08 (governance: who may order an alarm or a beacon, how a community decides its signal rules); D07 (relay riders, route cards; the courier is the fallback when a station fails).
- C03 and C04 (grid and solar-storm loss: why the electric alternatives may be gone); C13 (restart order: a signal system is one of the first shared services).

## 4. Sound signals

### 4.1 Devices and rough ranges

Sound is the first signal system a community can build, because it needs no sight line, works at night and in fog, and uses what is at hand. Its limit is range and wind. The ranges below are carried over from the source library and have not been measured; test each device yourself (section 4.3).

Table 4.1. Sound devices (open country; ranges from v05-c06, all [UNVERIFIED])

| Device | Rough range (km) | Notes |
|---|---|---|
| Whistle | 0.5 to 1 | One for each patrol, herder and child sent out of sight of home |
| Animal horn or hunting horn | 1 to 3 | Hollow it, shape the tip, test the note |
| Bell (church, school, ship) | 2 to 5 | A salvaged bell is a priority find; hang it so it can swing freely |
| Hanging rail, plough disc or iron triangle struck with a bar | 1 to 3 | Easiest to make |
| Log drum | 1 to 3 | Rain muffles it |
| Vehicle horn on a battery | 1 to 3 | Uses battery charge; reserve one battery for it (ch 6) |

Wind and obstacles change these ranges. The source library notes that a headwind can halve the range, that trees, hills, rain and snow cover shorten it, and that cold, still night air carries furthest [UNVERIFIED]. Do not plan a link of a given length on the strength of a table; plan it on the test in section 4.3.

### 4.2 Spreading and delay

Sound from a small source in open air falls about 6 dB for every doubling of distance, ignoring absorption, wind and ground (script: 20 dB per factor of ten, 6.02 dB per doubling). A bell assumed to be 100 dB at 1 m (assumed, not measured) falls to about 40 dB at 1 km and 34 dB at 2 km by spreading alone; whether anyone hears that depends on background noise and no verified threshold is given. Raising a bell onto a tower or opening shutters does more than doubling the ringer's strength.

Sound is slow. With c = 331.3 sqrt(T_K / 273.15) m/s [constant UNVERIFIED] the script gives:

Table 4.2. Speed of sound and delay (script, section A)

| Air temperature (C) | Speed (m/s) | Delay per km (s) |
|---|---|---|
| 20 | 343.2 | 2.91 |
| 0 | 331.3 | 3.02 |
| -10 | 325.2 | 3.08 |
| -20 | 318.9 | 3.14 |
| -30 | 312.6 | 3.20 |

A drum 3 km away is heard about 9 s late in summer and 9.6 s late at -30 C. That is small for an alarm but makes a quick counted code hard to follow at long range.

### 4.3 Testing a device

1. Choose a calm day. One person sounds the device on a fixed plan (three signals, one minute apart); another walks away along a chosen route.
2. The walker stops where the sound can no longer be recognised, not merely heard, and notes the place, the time and the weather. Repeat on the other three sides. Record the least distance of the four as the planning range.
3. Repeat in wind, rain or snow, and at night, since each changes the range. Record the results in the signal log (section 12).
4. Use the planning range, not the best range, to place relay posts.

### 4.4 A simple, fail-safe alarm code

The source library gives a standard alarm table with a rule that it must not exceed eight signals and a note that the table is "the library-wide standard" which defers to a later chapter of the central Alberta library (v10-c02, section 30) wherever the two differ. This manuscript has not compared the two tables, so check the community's actual code against that chapter or against A10 once it is available. The table below reproduces the v05-c06 version so that the time arithmetic can be shown; a community should adopt its own table, write it down and teach it.

Table 4.3. Alarm code (from v05-c06; a short code is a safety measure, not a style choice)

| Signal | Meaning | Expected response |
|---|---|---|
| 1 long, repeated every 10 s | Assemble at the usual place | Come, unhurried |
| 3 short, pause, repeat | Help needed (injury, lost person, small fire, other trouble) | Go toward the sound with water, first aid, rope |
| Continuous ringing | Emergency: fire in the settlement, wildfire or evacuation | Drop work, go to the muster point, head count |
| 3 long, pause, repeat | Fire in a building or the village (after or with the continuous signal) | Bucket lines, wet neighbouring roofs |
| 2 short, 1 long | Flood, ice jam, rising water | Move people, animals and stores to high ground |
| 2 long, 1 short | Visitors approaching, peaceful | The greeters go to the gate |
| 1 short every minute | Lost-person beacon | Searchers home in; the lost person stays put |
| 4 long | All clear | Stand down; report for head count |

The source library flags a known weak point: "2 short, 1 long" (flood) and "2 long, 1 short" (visitors) are easy to confuse under stress. If drills show confusion, move the visitors signal to a different device or pattern and record the change in the signal log and on the hall wall. Do not add signals to fix confusion; a longer table is the common mistake.

Time cost, with the assumed lengths short = 0.5 s, long = 1.5 s, gap 0.5 s and a 3 s pause between repeats (script, section C):

| Signal | One burst (s) | Burst plus pause (s) | Repeats in 60 s |
|---|---|---|---|
| Assemble (1 long) | 1.5 | 4.5 | 13 |
| Help (3 short) | 2.5 | 5.5 | 10 |
| Flood (2 short, 1 long) | 3.5 | 6.5 | 9 |
| Visitors (2 long, 1 short) | 4.5 | 7.5 | 8 |
| Fire (3 long) | 5.5 | 8.5 | 7 |
| All clear (4 long) | 7.5 | 10.5 | 5 |

The longest burst is 7.5 s, so a listener who hears only a part of one burst still has several chances in a minute to hear a whole one. The ringer must keep the lengths even; uneven lengths cause more errors than slow ringing.

Rules for the alarm:

- **Two ringers trained for each device**, and the device reachable by more than one person. A bell that only one person can reach is a single point of failure.
- **A definite "all clear".** An alarm with no end invites people to ignore the next one.
- **Drills four times a year** [the figure follows the source library; the drill rate is a judgement, not a measurement], at a time not told to households but announced to visitors, and logged. Say beforehand to neighbouring communities that a drill may sound, so they do not light a beacon in answer.
- **Teach every child by about age six** [UNVERIFIED age].
- **Record every real alarm**: time, signal, who rang, who answered, how long to muster. The log is the only way to learn whether the system works.

### 4.5 Sound relay along a valley

Where posts lie a few kilometres apart, each can repeat the signal it hears. The rule: repeat what you hear, once, at once, and add nothing. The script (section D) gives N = 10 posts at 2 km spacing in air at -10 C (325 m/s): 262 s (4.4 min) over 20 km at a reaction time of 20 s, and 512 s (8.5 min) at 45 s. The reaction time of a person, not the speed of sound, sets the delay. A mis-heard signal that is repeated becomes a false alarm that spreads, so use a sound relay only for the simplest signals (assemble, help, fire, all clear) and a courier for anything else.

## 5. Lamps and counted codes at night

A lamp behind a hinged shutter can send Morse at night over short distances; a polished tin reflector narrows the beam. The source library says narrow beams are visible several kilometres [UNVERIFIED]. Shield the lamp when not signalling (a steady lamp reads as a house or a fire) and never face it at a road.

Counting codes are easier to learn than Morse. The source library gives a 5 by 5 square (I and J share a cell): each letter is sent as two counted groups, row then column, by flashes, flag waves or drum beats. At an assumed 0.5 s flash, 0.5 s gap, 2 s between groups and 4 s between letters (script, section G), "HELP" takes 47 s by counting and 8.9 s by Morse at 5 WPM; "ALL WELL" takes 77 s against 17.5 s. Use counting only for a handful of words (HELP, FIRE, YES, NO). Agree a word-end signal (double pause) and an error signal (a burst of fast flashes).

Table 5.1. Lamp message timings at 5 and 8 WPM (script, section G; units from ch 1 rule)

| Message | Units | At 5 WPM (s) | At 8 WPM (s) |
|---|---|---|---|
| R (received) | 7 | 1.7 | 1.1 |
| OK | 23 | 5.5 | 3.4 |
| HOLD | 43 | 10.3 | 6.5 |
| ALL WELL | 73 | 17.5 | 10.9 |
| N 07 OK | 77 | 18.5 | 11.5 |
| STN 3 DOWN USE RIDER | 157 | 37.7 | 23.6 |

The short procedure words (R, OK, HOLD) are cheap. Use them in the station log form: R means "received and copied", OK means "check passed", HOLD means "do not forward".

## 6. Beacons: fire by night, smoke by day

### 6.1 What a beacon carries

A chain of fires on hilltops can pass a single meaning ("danger") a long way in a short time. The source library cites coastal chains in Spain and England as examples [UNVERIFIED]; no figure from those is used here. A beacon carries about one bit: lit or not lit. With a count (one, two or three fires) it can carry a choice of three meanings, which is log2(3) = 1.58 bits, but each relay must count correctly and repeat the same count, and a miscount is a false message. The source library advises keeping to three meanings; this chapter agrees. Example meanings (the library's own, for a community to replace): one fire for strangers approaching, two for a large or threatening party, three for a medical emergency and a messenger needed. Weapons and military meanings are outside this volume; a community writes its own meanings in its own code table.

Because a beacon cannot say who lit it or why, use it only for the pre-agreed events in the table, and always follow it with a rider or a manned message to supply detail (D07).

### 6.2 Where to put beacons

Each beacon must be seen from the next two (so that one dead station can be skipped). Use ch 1 Tables 6.1 and 6.2 for the height and spacing needed to clear the curve, and then confirm by a test fire in daylight smoke or at night. A fire is more visible than a mirror in poor light but is more affected by haze, cloud and smoke; the source library gives spacing of 10 to 30 km per tower [UNVERIFIED]. Use 12 to 15 km as a planning figure until tested.

### 6.3 How long a chain takes

The delay of a beacon chain is the sum, over the stations, of the time to notice the signal, decide it is genuine and light the next fire, plus any flight time (negligible). The script (section E) gives, for an assumed 120 s and 300 s of watcher reaction and lighting per station:

Table 6.1. First-signal delay along a beacon chain (script, section E; reaction times assumed)

| Line length (km) | Spacing (km) | Hops | Stations | Delay at 120 s per station | Delay at 300 s per station |
|---|---|---|---|---|---|
| 60 | 12 | 5 | 6 | 10 min | 25 min |
| 120 | 15 | 8 | 9 | 16 min | 40 min |
| 360 | 15 | 24 | 25 | 48 min | 120 min |

Stations needed = ceiling(length / spacing) + 1. The delay is dominated by human reaction, not distance. Two things shorten it: a watcher who watches the next station in the direction of the signal continuously (not by schedule), and a fire already laid and ready to light with one match or one brand. Two things lengthen it: a rule that the watcher must wake a superior first, and a rule that the signal be checked by courier before it is passed on. Decide that rule in advance and write it into the station sheet (section 12).

The watcher should not light the next fire from a half-seen glimmer. A reasonable rule is two separate looks, at least a minute apart [the interval is a judgement, not a measurement; the script treats two scans of 60 s as 120 s]. A glimmer that is seen once is logged and watched.

### 6.4 Building and stocking a beacon station

1. **Site.** A hill or built platform, visible from the next two stations, with access in the dark by a rope-guided path.
2. **Firebreak.** At least 30 m of bare ground in every direction from the fire pile (warning 1). Scrape, do not burn, the strip. Water in barrels and a shovel at the site.
3. **Base.** A stone or earth base 2 to 3 m wide on the cleared ground (from the source library), so that burning wood does not touch grass.
4. **Fuel.** A roofed pile of dry wood, split small and resinous branches at the bottom, and a separate day pile of green boughs for smoke. For one night fire, the arithmetic is: burn rate assumed 20 kg of dry wood per hour for a fire large enough to be seen far off [UNVERIFIED; burn rates vary greatly], 2 hours lit per alarm, 3 alarms stocked and a spare factor of 1.5 gives 180 kg, or about 0.67 m3 of stacked wood at an assumed 450 kg/m3 and 60 percent fill (script, section F). A pile 1 m by 1 m by 0.7 m is about that size. Check the pile after each rain and replace fuel used in a test.
5. **Shelter.** A hut with a stove or a way to warm the watcher, water, a bell or horn to call the next person, a log book and a lamp.
6. **People.** Two persons at an active post when lit, one when quiet (section 9).
7. **Lighting.** Pre-lay the fire; fire only on the agreed signal. The source library rule is "light only on the agreed signal; never for a test without a test notice."

### 6.5 Day smoke and what a beacon cannot do

Fire by night, smoke by day. White smoke from damp or green vegetation shows against dark forest; dark smoke shows against sky and snow [source library, UNVERIFIED]. Smoke is the first signal lost to wind, cloud and snow; keep a mirror or flag (ch 1) as the day alternative.

A beacon cannot be answered: the only acknowledgement is that the next beacon lights. A watcher who cannot see the next beacon after an agreed time (10 minutes is suggested, a judgement) sends a rider or lamp message (section 11). A beacon cannot be authenticated, so a false one must be assumed possible, and the person who lit it is named in the log.

## 7. Agreed code tables

A relay line needs one written code table for every station, with a version number and a date, copied by hand with a second person checking each copy (chapter 3). It holds: the alphabet and digits; the procedure words (START, END, REPEAT, ERROR, RECEIVED, HOLD, ALL CLEAR, and one word for "I am not sure"); the alarm and beacon tables; a one-letter or one-digit code for each station; the message form and check-digit rule (chapter 3, section 4); the test-notice rule (who is told, how a test is marked in the log). A change is announced by courier to every station before it takes effect, and the old table is kept, marked "withdrawn" with the date, so an old log can still be read. A station whose table differs by one signal is a hidden fault that shows only when that signal is used; the cure is a monthly exchange of versions (section 13).

## 8. Message handling at a station

For each message received the station does the following (extending ch 1 section 9.3).

1. Write each sign as it arrives, then decode it into a second column.
2. Check the check digit or parity (ch 1 section 9, ch 3). If it fails, send ERROR and the group number.
3. Read back, or send RECEIVED with the message number.
4. Decide the route: deliver here, forward, or HOLD (not forwarded until released).
5. Forward only after the check and read-back passed. A station that forwards an unchecked message becomes a source of error for every station after it.
6. Log times, initials and the route. Keep the first copy; mark corrections as corrections, so the evidence of what was sent survives.

A gap in the message numbers (12 then 14) is logged and the previous station is asked for 13. It is the line's only protection against a silently dropped message.

## 9. Station duty rosters

### 9.1 The arithmetic

A station that is watched cannot be watched by one person for more than a few hours at a time. A roster turns that into a count of people. The unit used here is the person-hour: persons on post times hours staffed. If a person can give 8 hours of watch on each working day and works 6 of every 7 days, one person supplies 8 x 6/7 = 6.86 watch-hours per day on average. The number of people needed is the daily person-hours divided by 6.86, rounded up, and with a reserve for sickness and absence. The script (section H) gives:

Table 9.1. People needed for a relay line (8 h watch, 6 of 7 days; reserve 20 percent; script, section H)

| Stations | Staffing | Person-hours per day | People | With 20 percent reserve |
|---|---|---|---|---|
| 6 | 1 on post, daylight 8 h | 48 | 7 | 9 |
| 6 | 2 on post, daylight 8 h | 96 | 14 | 17 |
| 6 | 1 awake round the clock | 144 | 21 | 26 |
| 12 | 1 on post, daylight 8 h | 96 | 14 | 17 |
| 12 | 1 awake round the clock | 288 | 42 | 51 |
| 12 | 2 on post round the clock | 576 | 84 | 101 |
| 30 | 1 on post, daylight 8 h | 240 | 35 | 42 |
| 30 | 1 awake round the clock | 720 | 105 | 126 |
| 30 | 2 on post round the clock | 1440 | 210 | 252 |

The numbers are the main reason to avoid a round-the-clock line. A line of 12 stations watched day and night by one awake person costs 42 people, with 51 when sickness is allowed for; a line watched only in daylight costs 14 to 17. A community should therefore decide what the line is for. A line for daily news and orders can work in daylight on a schedule (fixed times for sending, section 10). A line that carries only a danger beacon needs a minimum of one person per station on a standing watch at times of danger, and a looser watch otherwise (for example at dawn and dusk). Both choices should be written into the station sheet (section 12) and the decision (A08) recorded.

### 9.2 Shift length

The script gives the number of changeovers for each shift length: a 1 h shift means 24 changeovers per 24 h, 2 h gives 12, 4 h gives 6, 8 h gives 3. In central Alberta hard frost, relieve the person on post every hour, and let the person who comes off warm up in the hut; a post that stands in a hard frost for a full night therefore needs two people at least, taking one hour each in turn. This is the reason why Table 9.1 has a line for two people on post.

In a mild season a 4 h shift is a reasonable maximum for an alert watcher; beyond that mistakes grow [UNVERIFIED; the figure is a rule of thumb, not a measurement]. Set the shift length by observation of the station log error rate (section 13), not by the table.

### 9.3 The roster form and handover

For each station keep a weekly sheet with a row per shift and a name in each cell: two named persons per shift, a reserve person for each week and the way to reach the reserve. Change a roster only by a signed change on the sheet. Rotate nights so that no person always has the worst shift. Pay or credit for watch duty is a matter for A08; a watch that is unpaid, unrecognised and cold will not be kept long.

Each station has two trained persons for every role. At handover the leaving person reads aloud the last three log entries, the fuel and lamp-oil state, any open message and any known fault, and the arriving person repeats them. A handover that is not spoken is a handover that is skipped.

## 10. Schedules and routine traffic

A schedule is a fixed time at which stations look for each other. It converts a continuous watch into a few watched minutes: for example each station watches its neighbours for 15 minutes at the start of each daylight hour, and a station with a message calls at the start of the quarter. A station that sees no call logs "nothing" and stands down. This needs a clock at every station (a pendulum, ch 1 section 8, a sundial, or a watch set from noon).

- Write the times on the station sheet; use the same times at every station.
- Use a fixed "all well" call so that a missing call means a fault. "ALL WELL" costs 17.5 s at 5 WPM (Table 5.1).
- A station that cannot signal for weather logs "weather" and sends a rider, so that the next station does not think it dead.
- Danger traffic comes before trade and news traffic (the courier priority classes of the source library); any station may interrupt lower traffic by the agreed interrupt sign.

## 11. Failure handling

### 11.1 Station silent

When a station does not answer its scheduled call:

1. Repeat the call twice, ten minutes apart, by the best signal (lamp at night, mirror by day).
2. Try the station beyond it, if it is in sight (the bypass of section 11.3).
3. Send a rider or runner from the nearer station (D07) with a written note and a check word.
4. Log the time, the action and the result at both stations.
5. Report to the line officer at the next opportunity.

Do not assume that a silent station is down because of weather; the station may have simply a failed lamp or a sick watcher. Plan a rider for each hop, not each line.

### 11.2 Acknowledge and retry

Every message that is forwarded is acknowledged by the next station within a fixed time (the ack timeout). The sender repeats the message after the timeout and at most twice more; a third failure is a station fault. The script (section J) gives the expected time for the first sign to cross a 12-station line with 60 s per hop and a 120 s ack timeout: 12.0 min with no loss, 13.9 min if 5 percent of hops need a retry, 16.0 min at 10 percent and 21.0 min at 20 percent. With a per-hop loss of 0.05, the chance that at least one of the 12 hops needs a retry is 0.46, so retries are normal, not exceptional. A limit of three attempts leaves a failed-hop probability of 0.001 at a loss of 0.10 and 0.008 at 0.20 (assuming the losses are independent [UNVERIFIED]; in real weather they are not, and a fog bank fails all attempts together).

### 11.3 Bypass

If every station can see the second station ahead as well as the first (the beacon rule of section 6.2), a dead station can be skipped. Let p be the chance a station is up on a given day. The script (section I) gives the chance that the whole line works:

Table 11.1. Chance that a line is up (script, section I; p assumed, stations independent [UNVERIFIED])

| p | N = 12, no bypass | N = 12, skip one | N = 30, no bypass | N = 30, skip one |
|---|---|---|---|---|
| 0.99 | 0.886 | 0.979 | 0.740 | 0.977 |
| 0.97 | 0.694 | 0.933 | 0.401 | 0.919 |
| 0.95 | 0.540 | 0.883 | 0.215 | 0.846 |
| 0.90 | 0.282 | 0.745 | 0.042 | 0.631 |

The "skip one" figure treats the line as broken only when two neighbouring stations are down at once, and requires the first and last stations to be up; a Monte Carlo run of 200 000 trials for N = 12, p = 0.95 gave 0.883 against the exact 0.883. At p = 0.95 a 30-station line without a bypass is up on only about one day in five (0.215). That is the case for a short line, a bypass, a courier fall-back, and a reserve person for every station.

To use a bypass the line needs: a sight line to the second station (this is the extra cost, checked from Table 6.2 of chapter 1), a rule that the first station asks the second to confirm "I will skip you", and a log entry at every station.

### 11.4 Queues

A station can handle only so many messages. Let the arrival rate be lambda messages per hour and the service time s minutes for each. The utilisation is rho = lambda s / 60. The script (section K): at 2 messages an hour and 10 minutes each, rho = 0.33; at 4 an hour, 0.67 and a mean wait of 20 min under a simple queue model (an assumed model, not a measurement); at 5 an hour, 0.83 and 50 min; at 6 an hour, rho = 1.00 and the queue grows without limit. A station that takes 6 minutes per 35-character message including copying, checking and read-back (assumed) can handle at most about 10 messages an hour; a station that merely sends at 5 WPM can send about 50 messages of that length an hour, ignoring everything else. The difference is the real limit: handling time, not sending time. When the queue rises, the station applies the priority rule of section 10 and tells the line officer; the cure is shorter messages, more people, or a courier for long traffic.

## 12. Station sheet and log forms (print and copy)

Station sheet (one per station, kept in the station log):

- Station name and number; coordinates or bearing and distance to each neighbour (ch 1 section 14); height of site.
- The code table version and date.
- Device list and test ranges (section 4.3) and the date of each test.
- Fuel stock (kg of dry wood, litres of lamp oil) and date checked.
- Names of the two trained persons for each role and the roster sheet.
- The ack timeout, the schedule times, the rider route and the person to call for a failure.
- Test notice rule and the person who may order a beacon lit.

Log entry (one line per signal or message): date; time; direction (in or out); station; message number; signal or text; check passed (Y or N); acknowledged (Y or N); forwarded at; initials. Add a "fault" column for failures and notes.

Daily summary: number of messages in and out, faults, weather, and fuel used.

## 13. Inspection, maintenance and failure modes

Before each shift: lamp and shutter work; fire laid and dry; water full; bell, horn or rail whole; log, pencil and code table present; first-aid kit and warm clothing at the post. Weekly: a test message each way with a test notice, and compare logs at both ends (any difference is a fault). Monthly: check the firebreak, count fuel, compare code table versions, review the log for faults, rotate reserve persons. Each season: test every device (section 4.3), drill the alarm code, clear grass before the dry season, service the hut stove before winter.

Table 13.1. Failure modes

| Symptom | Likely cause | Action |
|---|---|---|
| Alarm not heard at far houses | Wind, wet, device weak or low | Raise it, add a relay post, retest (4.3) |
| Alarm confused with another | Two similar patterns | Change one; drill; log (4.4) |
| False alarm | Wrong signal or unauthorised ringing | Sound all clear; log; find cause; do not punish honest reporting |
| Beacon not seen by next station | Haze, cloud, watcher not looking | Repeat after a set time; rider (11.1) |
| Fire spreads from beacon | Firebreak narrow, wind, dry fuel | Water and tools at once; revise rules |
| Watcher missed a signal | Fatigue, cold | Shorter shifts, two on post, warm hut |
| Logs differ at two ends | Copying error, missed message | Compare logs; re-send with check digits |
| Station silent | Illness, weather, lost lamp | Section 11.1 |
| Queue growing | Too many or long messages | Section 11.4; courier for long ones |
| Old code in use | Table not updated | Monthly exchange of versions |

## 14. Resource use and environmental limits

Sound and fire need no electricity but need people, fuel and discipline, and the people are the main cost (Table 9.1). One station stocking 180 kg of wood is small; a chain of 25 is 4.5 tonnes [from the script figure, assumed burn rate], and wood has other uses (A01, A04). Haze, rain, snow, fog and ice fog stop light and smoke; wind and rain limit sound. In central Alberta short winter days reduce daylight signalling, and spring and late summer are the high-risk times for fire.

## 15. Risks and specialist review

See section 2. Specialist review needed: fire safety (beacon sites, firebreak width, fuel storage); acoustics (device ranges, sound level and hearing safety); human factors (shift length, error rates under stress, alarm code confusion); a community governance review of who may order an alarm or a beacon (A08). The text assumes no regulator survives; where one does, its rules on open fires and signals take precedence.

## 16. Quick-reference card (cut out)

| Item | Rule |
|---|---|
| Sound delay | about 3 s per km (2.9 s at 20 C, 3.2 s at -30 C) |
| Sound level | falls 6 dB per doubling of distance (spreading only) |
| Alarm code | eight signals at most; one all-clear; two ringers per device |
| Beacon spacing | plan 12 to 15 km until tested; must see the next two |
| Beacon stations | ceiling(length / spacing) + 1 |
| Beacon firebreak | 30 m minimum, more when dry |
| Beacon fuel | burn rate x hours x alarms x 1.5 spare |
| Chain delay | sum of reaction times: 25 stations at 120 s = 48 min |
| People for a line | station count x persons on post x hours / 6.86, plus 20 percent |
| Frost | relieve the post every hour |
| Retry | ack timeout, then at most 2 more tries, then fault |
| Queue | rho = lambda s / 60; never let it reach 1 |
| Never | cylinder as gong; light a fire in drought or wind; test a beacon without notice; forward an unchecked message |

## 17. Cross-references

Chapters 1, 3, 4, 5, 6, 11 and 12 of this volume; A01, A04, A05 chapter 12, A07 chapters 2, 4 and 12, A08, D07, C03, C04, C13. Library sources: v05-c06 sections 2 to 4 and 6; v08-c04; v10-c02 section 30 (alarm code; takes precedence over v05-c06 where they differ).

## 18. Figure list (for the illustrator)

- D08-F08: sound devices with test-range rings in four directions and a wind arrow.
- D08-F09: the alarm code as short and long bars on a 60 s time axis.
- D08-F10: beacon station plan: fire base, 30 m cleared circle, fuel piles, hut, water barrels.
- D08-F11: beacon chain along a ridge with sight lines to the next two stations (bypass dashed).
- D08-F12: the 5 by 5 counted square with an example letter.
- D08-F13: weekly roster sheet layout.
- D08-F14: station message flow: receive, decode, check, read back, forward or hold, log.
- D08-F15: line reliability against number of stations, with and without bypass (Table 11.1).

## 19. Verification notes and sources

Sources used:

- [B1] `central-alberta-library/v05-c06-communications.md`, sections 2 (sound signals, Table 4.1 ranges, alarm code), 3.3 (counted square), 3.4 (beacon chains), 3.5 (lamps), 4 (courier practice, receipts, priority classes); used as an unchecked design source. All ranges in it carry a query mark and are repeated here as [UNVERIFIED].
- [B2] `central-alberta-library/v08-c04-community-logistics.md` (tally and courier practice, signal agreements between neighbours): used for the idea of agreed signals and written notes; no figures used.
- [D1] `manuscript/D08/ch01-line-of-sight-signalling-morse-and-check-digits.md` sections 8 to 14: Morse unit rule, relay-line delay formula, station log; reused here.
- No web lookups were made for this chapter.

Checked by script (`calc/ch02_calc.py`, output `calc/ch02_calc.out.txt`, run 2026-12-05): sound speed and delay (Table 4.2); spreading loss; alarm code timing; sound relay delay; beacon chain delay (Table 6.1); beacon fuel; Morse and counted timings (Table 5.1); roster arithmetic (Table 9.1); chain reliability by exact calculation and Monte Carlo (Table 11.1); retry expectation; queue utilisation.

[UNVERIFIED] list (for X18): speed-of-sound constant 331.3 m/s; all device ranges in Table 4.1; the assumed 100 dB bell level; wind and weather effects on range; the 30 m firebreak as sufficient; the beacon burn rate of 20 kg/h, wood density 450 kg/m3 and stack fill 60 percent; beacon spacing of 10 to 30 km; the watcher reaction times of 120 s and 300 s; the hard-frost relief interval of one hour and the 4 h maximum shift; the 8 h watch per person and 6 of 7 days; the 20 percent reserve; the independence of failures used in section 11; the simple queue model; the age of six for teaching the code and four drills a year.

Not checked: any field test; the match between the v05-c06 alarm table and v10-c02 section 30; fire safety, acoustics or human-factors specialist review; any legal rule on open fires or signals; print proof; second-person re-run of the script.

Chapter status: complete draft, written 2026-12-05 by task T5. Not specialist-reviewed.
