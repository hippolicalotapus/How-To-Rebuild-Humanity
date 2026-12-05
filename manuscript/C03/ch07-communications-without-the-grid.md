# C03 Chapter 7: Communications without the grid: radio, signals and message discipline

Volume C03 Chapter 7: Communications without the grid: radio, signals and message discipline. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. Not field tested by the writer. No web source was read for this chapter; every figure that was not worked out in code is marked `[UNVERIFIED]`. Arithmetic was re-run in code (`manuscript/C03/calc/ch07_calc.py`, output `ch07_calc.out.txt`, run with `python3 -I`).

How the A volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed plans; A02, A04, A06, A08 and A10 by their central Alberta library chapter, written "A08 (Vol 8) ch 4". Where a cited chapter is not yet written, the plan row is meant. This chapter **cites and does not copy** the radio building and operating material of A05 ch 12 and A09 ch 9, and the ionospheric effects in C04 ch 5.

## Purpose and when to use this chapter

Use this chapter when the telephone, the mobile network, the internet and perhaps the broadcast stations have stopped, and you need to do four things: **find out what is happening**, **tell someone else what you need**, **keep people who are apart in touch**, and **do it without using up the energy you need for medical devices, water and heat** (chapter 5). It covers, in order:

- what stops when power stops, and what keeps working a while longer (section 5);
- receiving: news, warnings and time, with a battery or crank radio (section 6);
- short-range two-way radio for a household, a street or a community (section 7);
- the spare radio set, kept protected for the day the working ones fail (section 8; the method is chapter 4);
- signals and runners that need no electricity at all (section 9);
- the message form, the net and the discipline that make a poor radio link carry real information (sections 10 to 12);
- the power budget for all of it (section 13);
- who may transmit, and when the rules do not matter (section 14).

It is written to be used alone. If a person's life is at stake right now, go to the **emergency card** in section 3: it is complete in itself.

## 1. Safety warnings first

1. **Never delay a life-saving act to use a radio.** Stop the bleeding, move the person from smoke, start the breathing support (A03 ch 1) first. Send the message when someone else can send it, or when the person is safe.
2. **Aerials and power lines.** Raising an aerial, mast or wire that touches or falls on an overhead line kills. Keep any mast at least **one and a half times its own height plus 3 m** away from every power line `[UNVERIFIED: a common rule of thumb; use a bigger margin, and never erect anything in wind or under a storm]`. Never put up an aerial in a thunderstorm, and disconnect it from the set and ground it outside the building when lightning is near (A05 ch 12).
3. **Batteries.** Do not charge non-rechargeable cells. Do not short any battery. Do not leave a charging battery on a car seat, in direct sun or under a blanket. For lead-acid and the carbon monoxide rules for any generator you use to charge radios, use chapter 5 section 1 in full.
4. **Transmitting energy.** A small handheld is far below a danger level at arm's length; a high-power set held against the body or an aerial touched while transmitting can burn. Keep the aerial away from the face and do not transmit with the aerial touching a person `[UNVERIFIED: exposure limits not checked; the rule is conservative]`.
5. **Do not transmit false alarms.** A wrong "contamination", "fire" or "attack" report moves people and costs lives. Say what you saw, not what you think it means (section 10).
6. **Do not travel on an unconfirmed message.** A radio rumour is not a reason to leave a shelter or a safe house (A01 ch 1; C01 ch 4; C05 ch 3). Send a runner to look or ask for a second source.
7. **Weak, medically dependent people come first** in the power budget (section 13). A radio never outranks an oxygen concentrator on a small bank. The person's clinician rules (chapter 8).
8. **Security is defensive.** Assume anyone can hear what you send. Do not broadcast where food, fuel, medicine or people sleeping alone are held, or when a house is empty (section 12). This chapter says nothing about listening to private traffic or jamming anything.

## 2. Prerequisites and cross-references

You need paper, a pencil, a watch or clock that runs without the mains, and one radio that receives at least the medium-wave (AM) broadcast band. Everything else is added as you can.

Builds on A05 ch 12 (how radios and aerials work and are built), A09 ch 9 (radio and information networks) and A07 ch 12 (records and teaching). Cite C03 ch 4 for protecting the spare radios and C04 ch 5 for what a disturbed upper atmosphere does to long-distance short-wave radio. C03 ch 5 gives the energy accounting this chapter uses; ch 6 gives light and heat without power; ch 8 gives the vulnerable-people list that decides who is called first; ch 9 gives community power; ch 10 gives restart order.

## 3. The emergency card: if you read nothing else

**Goal: get one useful message to one person who can act.**

1. Make sure the person in danger is safe from fire, smoke, cold and bleeding (A01 ch 1; A03 ch 1).
2. Try the cheapest working route first, in this order, spending no more than **10 minutes** on each: (a) walk or send a runner to the nearest manned post, clinic, fire station or neighbour who has a radio; (b) a telephone only if you hear a dial tone (a copper line telephone may work for a while on exchange power, section 5); (c) a handheld radio on the agreed call channel (section 7); (d) a signal that can be seen or heard from the road (section 9).
3. Write the message first (section 10): **who, where, what, how many, what you need, call-back**. Fifteen words. Read it aloud before sending.
4. Send it in this order: **"PRIORITY, PRIORITY, PRIORITY. This is [name/place]. Message follows."** then the message, then **"I repeat"** and the message again, then **"How copy?"** and listen.
5. If no answer, wait 1 minute, repeat once, move to higher ground or away from metal and walls, and try again. Then go to step 2(a).
6. Write down the time, the channel and what you sent. Do not stay on the air; listen for **5 minutes** after every call before you call again.

**What not to do:** do not shout on the radio; do not give a long story; do not give your supplies or an empty house; do not leave the person alone to find a signal if you can send someone else.

## 4. Principles

1. **Listening costs almost nothing; transmitting costs a lot.** Receive freely, transmit only when you have something worth the battery (section 13).
2. **Short, standard, written, repeated.** A bad link carries a few words well and a story badly.
3. **Line of sight rules at VHF and UHF.** Height beats power (section 7.3).
4. **A net is better than a crowd.** One person speaks at a time at a planned time; everyone else listens (section 11).
5. **Two ways in, always.** One radio plus one non-radio route (a runner, a post box in a known place, a signal board) so that one failure does not isolate you.
6. **Protect a spare, and test it.** A spare radio that has never been switched on is a hope, not a spare (chapter 4).
7. **The quiet radio is not necessarily broken.** The band may be empty because the transmitters have no power or because the upper atmosphere is disturbed (C04 ch 5). Test the radio on a known source before you decide it has failed (section 15).
8. **Keep the record.** A log of what was sent and heard is the only memory of the event for the people who come after (A07 ch 12).

## 5. What stops, and what keeps working a while longer

When mains power fails, communications fail in a rough order. These are the typical durations `[UNVERIFIED: all depend on local design, battery size, and whether fuel can be delivered]`:

| Service | What it depends on | Typical behaviour in a long outage |
|---|---|---|
| Cordless home telephone | Mains base station | Fails at once |
| Corded telephone on a copper line | Exchange battery and generator | May work hours to days; fails when the exchange fuel or batteries run out |
| Mobile phone network | Tower batteries (hours), tower generators (days if refuelled), backhaul | Congestion first, then tower by tower going dark; the phone itself works as a clock, torch and camera until its battery is empty |
| Internet to the home | Router, local node, long-distance links, data centres | Fails at the house first, then in the street |
| Broadcast radio (AM, FM) | Transmitter mains or generator and a studio | A few stations with generators may continue for days; some are designated emergency stations in some countries `[UNVERIFIED: varies by country]` |
| Emergency services radio | Repeater sites on batteries and generators | Degrades; handhelds directly to each other still work at short range |
| Satellite telephones and beacons | Their own battery, a clear sky, the satellite and a ground station | Work if the satellites and ground stations stay up; fail in the storm and pulse cases of C04 and C03 ch 3 |
| Your own battery handheld radios | Your batteries | Work at short range as long as the charge lasts |

**Rule: plan for the day the exchange goes quiet.** Do the first three actions of section 3 before then: know where the nearest manned post is and how long it takes to walk there, write the call channels on a card, and put a radio in the spare set.

## 6. Receiving: news, warnings and time

### 6.1 What to buy, keep or build

A battery or crank AM/FM radio is the single most useful communications item in a grid loss. A cheap analogue set with a telescopic aerial and a tuning knob uses **about 0.5 to 3 W** when playing `[UNVERIFIED: depends on volume and model; chapter 5 section 6 uses 3 W as a safe planning figure]`. Short-wave (3 to 30 MHz) lets you hear stations hundreds or thousands of kilometres away, news from outside the disaster, and time signals. Many such radios also receive weather and public-warning bands in some countries.

**Selection rule:** a radio that takes ordinary AA or AAA cells, that has a telescopic aerial and a socket for an outside wire, that you can read without a light, and whose price was low enough that you can keep a second one. Avoid sets that need a lithium pack you cannot replace, and avoid digital tuners that need a menu to find a station.

### 6.2 How to listen

1. Switch on for **a fixed time** twice a day (say 07:00 and 19:00 by your clock), not all day. Chapter 5 shows what all-day listening costs.
2. Start on the **AM (medium-wave)** band. Tune from one end to the other slowly and write down every station that comes in, with the dial position. Medium-wave reaches 100 km or more by day and much farther at night `[UNVERIFIED]`.
3. Try **FM**. FM gives better sound but a shorter range (line of sight, 50 km or less typically).
4. Try **short-wave** in the evening and at night for stations from other regions. Note the dial positions and the time they were heard (A05 ch 12).
5. In a disturbed upper atmosphere the short-wave band may be silent or full of noise. That does not mean the radio is broken; test against a local AM station (section 15).
6. Write a **news log**: time, station, what was said, whether it is official, whether it is a rumour. Mark each item **reported** (a named source said it), **repeated** (a second station said it), or **seen** (someone you trust saw it).

### 6.3 Time signals

Some national time stations transmit on fixed short-wave frequencies, and a few broadcast stations give a time pip or a spoken time signal `[UNVERIFIED: which exist, and on what frequencies, depends on the country and has not been checked here]`. Use them to set a mechanical clock. A clock set to within a minute or two is enough for schedules (section 11). Do not fix a position or a time of day from a single unconfirmed pip.

### 6.4 What not to do when receiving

- Do not leave the radio on at full volume; it drains the cells and attracts attention at night.
- Do not act on one unconfirmed report (section 4.6 of this chapter, safety item 6).
- Do not take a rumour about a place's safety as a reason to travel (A01 ch 1).
- Do not forget to take the cells out of a stored radio.

## 7. Short-range two-way radio

### 7.1 What it is for

A pair or set of handheld two-way radios lets a household, a street or a community talk over **a few kilometres on the flat and further from high ground** `[UNVERIFIED: see 7.3]`. Their uses: calling for help from the next house, coordinating a search or a move, a nightly roll call, a warning from a lookout.

### 7.2 What to keep

- Two or more handheld radios of the same kind, with a charger that you can run from your own battery bank (chapter 5) or a small solar panel (A05 ch 5), and spare cells.
- Aerials: the short flexible aerial that comes with the set, and (better) a longer wire or telescopic aerial on a roof or a tree.
- A card with channels, call signs or names, and the net times (sections 10 and 11).

**Rules on equipment type** `[UNVERIFIED: not checked against any national rule; check your own country's rules, section 14]`: licence-free handheld families exist in many countries (short-range, low power, a fixed set of channels). Their range is limited by law and by design. Amateur and business radios are more capable but need a licence in normal times.

### 7.3 How far will it go? (use the arithmetic)

The main limit at VHF and UHF is the **radio horizon**: the straight line between aerials, bent a little by the air. The simple rule, with heights in metres and the result in kilometres, is

**d = 4.12 × (√h1 + √h2)** `[UNVERIFIED: standard 4/3-earth planning formula, recalled, worked in code]`.

From `ch07_calc.out.txt`:

| Aerial 1 height | Aerial 2 height | Radio horizon |
|---|---|---|
| 1.7 m (a person standing) | 1.7 m | 10.7 km |
| 1.7 m | 10 m (roof) | 18.4 km |
| 10 m | 10 m | 26.1 km |
| 30 m (hilltop or tall tree) | 30 m | 45.1 km |
| 100 m (high ridge) | 1.7 m | 46.6 km |

These are the best case over flat or smooth ground with nothing in the way. **Buildings, trees, hills and wet foliage cut them hard**: in a town or in forest, expect **a fraction** of these figures, often 1 to 3 km for a handheld `[UNVERIFIED: wide range, depends on terrain]`. A handheld transmits only a few watts at most, so the power limit sets in before the horizon in difficult ground. The free-space loss at 150 MHz over 5 km is 89.9 dB and over 20 km is 102.0 dB; at 460 MHz the same distances cost 99.7 and 111.7 dB. Higher frequency loses about 10 dB more at the same range, which is why a lower-frequency set often does better in trees `[UNVERIFIED: the figures are free-space values from a formula, not measurements of real ground]`.

**Rule of thumb:** **go up.** A radio held at the top of a rise, on a roof or at a window high in a building may reach three or four times as far as the same radio at street level.

### 7.4 Using a handheld well

1. Charge fully **before** the night's net, not during it.
2. Hold the radio upright, aerial vertical, mouth 5 cm from the microphone, a few centimetres from the head `[UNVERIFIED]`.
3. Press the transmit button, **wait one second**, speak, release. Cutting off the first word is the commonest error.
4. Speak slowly, in short phrases, and spell any name or number that matters (section 10.3).
5. If the other person cannot hear you, move up and away from metal, and try again. A few steps can change a link completely.
6. Use the **lowest power setting** that works. Low power saves battery and is harder for strangers to hear.
7. Keep a list of **who has which radio**, serial or name, and a record of the channel used.

### 7.5 What not to do

- Do not key the radio on and off to "test"; give your name and ask for a check.
- Do not use a channel as a chat line; the channel is for the net and the emergency.
- Do not hold the transmit button while walking in a pocket (a stuck key blocks the channel and drains the battery). Lock the keypad.
- Do not carry a charged lithium cell loose in a pocket with keys or coins.

## 8. The spare radio set

A pulse or a surge can destroy an ordinary radio and its charger in use (C03 ch 3). The cheap defence is a **protected spare** (chapter 4): one analogue AM/FM or short-wave radio, one handheld pair, a short aerial wire, cells stored dry and separate, wrapped and enclosed. Write what is in each container and when you last tested it. Do the AM test of chapter 4 section 11 each season. If the spare has not been opened for a year, open it, replace the cells and check that it works.

**Rule: never rely on one radio.** Two sets that fail together (same make, same surge, same cells) are one set.

## 9. Signals and runners that need no electricity

### 9.1 Why bother

In a long outage the best link may be a person on foot, a sound or a sight. These methods are slow but they work in a pulse, a storm, a flat battery or a silent band. All depend on **a code agreed beforehand and written down**.

### 9.2 Runners and couriers

1. Choose **two** people for every route, never one. Give each a written copy of the message **and** the call-back location.
2. Plan the route in daylight, with a known stopping place every few kilometres and a rule for the time the runner is overdue (say **twice** the planned time `[UNVERIFIED: planning figure]`, then send a second runner on a different route).
3. Walking pace is about 5 km/h on the level; an 8 km round trip is 1.6 hours (code). Children and the weak should not be sent alone (A01 ch 11).
4. The runner carries water, a light, a whistle and the written note, and tells someone the route (A01 ch 11).
5. Messages are written on paper with a time, a name, a place and a signature. A reply is written on the same sheet.

### 9.3 Post boxes and message boards

At the community post a **message board** or a lockable box lets people leave notes without meeting. Pin up dated notices; remove old ones; write "seen by" with initials. Never post who is alone in a house or where supplies are held (section 12).

### 9.4 Sound signals

Three blasts of a whistle repeated at intervals is a widely used call for help `[UNVERIFIED: a common convention; agree your own in the community]`. Agree four or five **simple** signals: help, all well, come here, danger, meeting. Do not use more than six; people forget. Bells and gongs carry across a village but also bring unwelcome attention at night.

### 9.5 Light signals

- **Mirror flash** by day. A small mirror or any bright metal can flash a beam over many kilometres on a clear day `[UNVERIFIED: the figure of 15 km in the calculation is a rule of thumb for a clear line, not a tested range]`. Aim by holding the mirror near the eye, sighting along a finger at the target, and tilting the mirror until the spot falls on the finger.
- **Torch** at night: three flashes and a pause for help. Do not use a bright torch where it may be mistaken for a danger.
- **Fire or smoke** from a signal fire on a high point. Never light one near dry vegetation or under power lines. Control the fire (A01 ch 5; C05 ch 5 for ash).
- **Signal boards or cloth**: a large light cloth on a dark roof, an agreed pattern at a window (A01 ch 1).

### 9.6 Flags and boards

A cloth of a fixed colour at the gate can mean **"all well"** or **"need help"**. The street rule: **if the cloth is not out by 10:00, a neighbour looks in.** Check each day. Remove the cloth when the person is safe.

### 9.7 What not to do

- Do not invent a code on the spot in an emergency.
- Do not use a code that strangers might read as an attack or a distress call (a fire or a flag at an unusual place).
- Do not leave the post unattended during an alert.

## 10. The message form and discipline

### 10.1 The six-line message

A good message is **short, standard and complete** so it can be sent once and understood. Use this form on paper, by radio and by runner:

1. **FROM** (name, place)
2. **TO** (person or post, or "all")
3. **PRIORITY** (see 10.2)
4. **WHAT** (what you saw or need, in one sentence of at most 15 words)
5. **WHERE and HOW MANY** (location, number of people)
6. **CALL-BACK** (how to reply: radio channel and time, or location)

Write it. Read it back. Cut every word that does not change what the reader does.

### 10.2 Priority

- **EMERGENCY**: a life in danger now (bleeding, breathing, fire, collapse, flood, a flash or blast). Send first and repeat.
- **PRIORITY**: a hazard or need that becomes an emergency within hours (a person needing medicine, a fire close by, a failing shelter).
- **ROUTINE**: everything else (stores count, roll call, request for a tool).
- **WELFARE**: asking whether a person is safe.

Every net controller answers EMERGENCY first and stops all else.

### 10.3 Spelling and numbers

Names and numbers are the most often misheard. Spell a name once using agreed words (A for Anna, B for Bread, and so on, written on the net card, A09 ch 9). Say numbers digit by digit ("one-five" for 15). Say "**repeat**" when you mean to send a number again and "**say again**" when you ask for it. Avoid the word "again" alone and avoid "copy" as a request when you mean "repeat".

### 10.4 Read-back

For any message that changes what someone must do, the receiver **reads it back**. The sender says "**correct**" or corrects it. Read-back fixes more errors than any other habit. It costs about 1.7 minutes per 25-word message at a spoken pace (code), which is why messages must be short.

### 10.5 Say what you saw

Report, in this order: **what you saw** (direct), **what you heard** (second-hand, with the source), **what you think** (flagged "I think"). Never reverse the order. Do not give the cause of an event you did not see.

### 10.6 Log everything

Every message sent or received goes in the log: date, time, channel, from, to, text, who handled it. The log is the community's record (A07 ch 12). Use a bound book, not loose sheets.

## 11. The net

### 11.1 What a net is

A net is a **planned time and channel** at which a group listens and talks in turn under a controller. It saves battery (radios are off the rest of the day), keeps the channel clear, and makes sure everyone is counted.

### 11.2 Setting one up

1. **Choose a channel** that every set can use and write it on the card. Choose a **backup channel** and an agreed rule for when to move.
2. **Choose the times**: for a small community, two nets of **30 minutes** a day, say at 07:30 and 19:30 by the clock. Add an **emergency call-up** rule: anyone with an EMERGENCY calls on the net channel at any time, and anyone who hears it answers.
3. **Choose a controller** and a deputy for each net. The controller calls the roll, takes EMERGENCY traffic first, then PRIORITY, then ROUTINE, and closes the net.
4. **Choose a rule for silent stations**: a station that misses two nets running is visited (section 9.2).
5. **Choose where each station is**, so that a home with no radio can send a runner to the nearest one.
6. **Keep the equipment charged and tested** in the hour before the net.

### 11.3 A net script (for the controller)

- "**This is the [name] net. Net opens at [time]. Is there any EMERGENCY traffic?**" (listen 10 seconds; if yes, handle it now)
- "**Roll call: stations answer in turn: [list].**" (each says name and "no traffic" or "traffic for [name]")
- "**Traffic: [call stations in priority order]**"
- "**Any other business?**"
- "**Net closes at [time]. Next net at [time] on [channel].**"

### 11.4 Capacity

With about 1.7 minutes per message including the call-up, a 30-minute net can pass about **17 messages** (code). If you have more, set a second net, use runners for the routine items, and tell people to keep it short.

### 11.5 Discipline

- One speaker at a time; wait for "over".
- No opinions on the channel; no names of children; no addresses of the weak.
- If the controller loses the link, a named deputy takes over; if both are absent, the stations move to the backup channel and call "**net control, anyone**".
- Keep emergency channels clear of chatter.

## 12. Operating security (defensive only)

1. **Assume everyone can hear.** On an open radio channel, anyone with a receiver can listen. Never give the location of food, fuel, medicine or weapons, or the times a house is empty.
2. **Use codes for names, not for secrets.** A shared set of nicknames for places and people limits what a stranger learns; real security comes from not sending the information.
3. **Do not reply to unknown calls with details.** Ask who and where; offer help in general terms; send a runner to check.
4. **Do not follow orders from an unknown voice.** Authenticate by a **challenge word** agreed beforehand (written on the net card, changed each month) for any instruction that moves people or goods `[UNVERIFIED: a simple practice, not a substitute for trust built in person]`.
5. **Record and report real attacks or threats** to the community leaders and, if working, to the authorities (A08 ch 5).
6. **Do not jam, spoof or copy another's voice.** These harm the net and are outside this book.

## 13. The power budget for communications

### 13.1 The principle

Radios use little energy if you use them in a plan. The large costs are **leaving a set on** and **transmitting too much** (section 13.3). Use chapter 5's method: count watt-hours.

### 13.2 Typical loads

| Item | Power | Daily use | Daily energy |
|---|---|---|---|
| Battery AM/FM radio, planning figure | 3 W | 4 h | 12 Wh |
| A small efficient set | 0.5 W | 4 h | 2 Wh |
| Handheld two-way receive only | 0.2 W | 24 h | 4.8 Wh |
| Handheld transmitting | 6 W (planning) | 5% of the time | see 13.3 |

All power figures `[UNVERIFIED: planning values; measure your own with the method of chapter 5 section 5]`.

### 13.3 The net saves energy

A handheld left on for a day with 5% transmitting uses **11.8 Wh**; with 10% transmitting, **18.7 Wh**. The same handheld on **two 30-minute nets** a day with 5% transmitting uses **0.49 Wh** (code). That is **24 times less**. **Scheduled operation is the main saving.** Charge one pack in the day while the other is in use.

### 13.4 Cells and cranking

Four AA 2400 mAh NiMH cells at 1.2 V hold **11.5 Wh** (code), which runs a 0.5 W radio for about 23 hours or **5.8 days at 4 h a day**. A crank at 60 W with 40% overall efficiency yields 0.4 Wh a minute, so 4 hours of a 0.5 W radio (2 Wh) costs about **5 minutes of cranking** `[UNVERIFIED: the 60 W figure is a hard but short effort for an adult; a sustained figure is lower, chapter 5 section 10]`. Share cranking among people; give the sick and the old no cranking.

### 13.5 Where the power comes from

In order: **dry cells in the spare store** (limited), **rechargeable cells** charged from the bank (chapter 5) or a small solar panel (A05 ch 5), **hand crank**, and last a **generator** (only if you are already running one for a larger need; never run a generator only for a radio). A solar panel of 10 to 20 W `[UNVERIFIED]` and a small charge controller (A05 ch 5) feeds a handheld and a radio in sunshine.

### 13.6 Putting it in the load list

Add the radio as a **Tier 2** load in chapter 5's list (communication and light), below life-support medical devices and above space heating. If battery capacity is short, drop a net before dropping oxygen.

## 14. Who may transmit

1. **In an emergency, any person may use any radio to call for help.** International practice is that distress calls override licensing rules; you do not need a licence to call for help `[UNVERIFIED: stated in many national rules; check your own country]`. You should not be punished for calling to save a life.
2. **In normal times, transmitting without authority is illegal** in most countries, and amateur or business bands need a licence `[UNVERIFIED]`. A short course and exam for an amateur licence is the best preparation; it is cheap, it teaches the aerials of A05 ch 12 and it gives you the right to use many bands in practice.
3. **After a long outage**, rules may be relaxed, ignored or unenforceable. The community should **name an operator or two**, decide the channels and times, and tell the authorities when they return.
4. **Do not interfere** with emergency-service or aircraft frequencies. If you hear a distress call on any channel, listen and, if you can help, say who you are and what you can do.
5. **Keep a record** of every distress call you made and why. It protects you and informs the authorities.

## 15. Checks and tests (do these before an outage)

1. **Radio test.** Switch on each radio monthly; check the AM station you know. Record in the log.
2. **Cell test.** Check the cells; replace leaking or empty ones.
3. **Range test.** Walk with a handheld to the places you will actually need: the clinic, the next house, the water point, the lookout. Note where the link works and fails; mark it on a map.
4. **Net test.** Hold a practice net each month, with a deliberate EMERGENCY message and a read-back.
5. **Runner test.** Time a runner over each route.
6. **Spare test.** Open one spare set each season and test (chapter 4, section 11).
7. **Challenge word.** Check everyone knows the current word and the rule for changing it.

## 16. Failure modes and what to do

| What you see | Likely cause | What to do |
|---|---|---|
| No sound from any radio | Flat or reversed cells; broken switch | Replace cells, check polarity, tap contacts clean |
| Hiss only on every band, even AM | Dead radio; loose aerial | Test with a known-good radio; check the aerial; try the spare |
| AM works, short-wave silent | Disturbed upper atmosphere (C04 ch 5); daytime | Try at night; do not conclude the radio is broken |
| Handheld hears but is not heard | Low battery, poor aerial, low spot | Charge; use the full-length aerial; go up |
| Strong hum or crackle | Interference from a nearby inverter, charger or motor | Switch off nearby electronics; move away |
| Everyone talks at once | No net control | Controller takes over; restate the rules (section 11) |
| Messages garbled | Spelling and read-back not used | Spell names; read back (section 10) |
| Same rumour keeps arriving | Echo, not new information | Mark "repeated", not "confirmed" (6.2) |
| Runner overdue | Injured, lost or detained | Send a second runner by another route (9.2) |
| Net stations missing | Sick, lost, flat radios | Visit the silent station (11.2) |

## 17. Maintenance

- Keep radios in a **dry, cool** place, not in a vehicle, and not in direct sun.
- Remove cells from radios not in use; store them separately.
- Keep contacts bright; replace corroded springs.
- Keep a **short aerial wire** with the radio, in the same bag.
- Keep a printed card in each radio bag: channels, net times, names and the challenge rule.
- Review the card every month; change the challenge word.

## 18. Standard, resource-constrained and emergency variants

**Standard.** A battery AM/FM/short-wave radio, a pair of handheld two-way sets with a charger on the bank, a net twice a day, a card of signals, two named runners, a protected spare set, a logbook and written practice nets each month.

**Resource-constrained.** One radio with spare cells, one handheld or none, a daily listening time, a runner roster and a signal cloth. Join a neighbour's net by runner if you have no handheld.

**Emergency.** No radio at all: runner and sound signals only; a message board at the post; the cloth at the gate; a daily walk to the nearest working radio, which may be at a clinic, a police or fire post or a vehicle. Use section 3.

## 19. What not to do (collected)

1. Do not delay first aid to find a signal.
2. Do not run a generator only to power a radio (chapter 5 section 9).
3. Do not leave a radio on all day.
4. Do not erect an aerial near a power line or in a storm.
5. Do not send names, locations of supplies, or empty-house times on an open channel.
6. Do not send a rumour as a fact; say what you saw, then what you heard.
7. Do not act on an unconfirmed order to move; check it with a second source or a runner.
8. Do not keep only one radio.
9. Do not store a spare unprotected or untested.
10. Do not transmit on emergency-service or aircraft frequencies except to call for help.

## 20. Worked example: a street of twelve households, a week without power

**Situation.** A winter storm has taken the grid and the mobile network for a week. A street of 12 households has two handheld radios (A and B), one AM/FM radio, 30 AA NiMH cells, a 20 W solar panel and a small battery bank. Two households include an oxygen user and a diabetic needing refrigeration (chapter 8).

**Plan.**
1. **Receiving.** The AM/FM radio is on for 30 minutes at 07:00 and 19:00. Its cells last: 2 h/day at 0.5 W is 1 Wh/day, so 11.5 Wh of cells run the set for **over a week** (code basis: 11.5 Wh at 0.5 W is 23 h).
2. **Net.** Two 30-minute nets daily at 07:30 and 19:30 on a chosen channel. Handheld A is with the controller at the corner house with a good aerial height; handheld B is with the house of the oxygen user, so help can be called. Each net passes up to 17 messages (code).
3. **Runners.** Two named runners per route; the nearest clinic is 2.4 km away (a round trip of 1 h at 5 km/h).
4. **Signals.** A cloth at the gate: out by 10:00 means "all well"; the street checks any house without one.
5. **Power.** Two handheld packs of 11.5 Wh. Net use is 0.49 Wh per day per radio (code), so a pack lasts **weeks**; charging comes from the solar panel in the day (no generator is run for the radios).
6. **Message.** At 08:10 a household reports: "FROM 14 Elm. TO net control. PRIORITY. Oxygen user, concentrator off, backup cylinder 2 hours left. 14 Elm, 2 people. Call back net channel in 10 minutes." The controller reads it back, finds the nearest cylinder, sends a runner, and logs it.

**Result.** The oxygen need is met by a runner and a cylinder in 70 minutes; no generator was run for communications; the log records all 24 messages of the week.

## 21. Quick-reference card (copy by hand; one page)

**COMMUNICATIONS CARD**

- Life first. Message second.
- Order of routes: walk to a post > corded phone if dial tone > handheld on the call channel > signal.
- Message: FROM, TO, PRIORITY, WHAT (15 words), WHERE and HOW MANY, CALL-BACK. Read back.
- Priority: EMERGENCY (life now), PRIORITY (hours), ROUTINE, WELFARE.
- Call: "PRIORITY x3, this is [name/place], message follows"; repeat; "How copy?"; wait 1 minute; repeat once; go up.
- Net: 30 min at ____ and ____, channel ____, backup ____; controller ____; deputy ____.
- Radio on only at the agreed times. Lowest power that works.
- Go up: roof, ridge, high window. Away from metal and walls.
- Whistle: three blasts, repeat, for help. Cloth at gate by 10:00 or a neighbour looks in.
- Security: no supplies, no empty houses, no children's names. Challenge word: ________.
- Never put up an aerial near a power line or in a storm.
- Spare radio protected: tested ____ (date).

## 22. Blank forms

**Message form.** FROM ____ TO ____ PRIORITY ____ TIME ____ WHAT ____ WHERE ____ HOW MANY ____ CALL-BACK ____ SENT BY ____ READ BACK (Y/N) ____

**Net log.** Date ____ Net ____ Controller ____ Stations present ____ Stations absent ____ Traffic count ____ EMERGENCY traffic (Y/N) ____ Next net ____

**Equipment card.** Item ____ Make ____ Cells ____ Last tested ____ Who holds it ____ Where stored ____

**Route card.** Route ____ Distance ____ Planned time ____ Runners ____ Stopping places ____ Overdue rule ____

## 23. Figure list (plain descriptions for the illustrator; no figure files yet)

- **C03-F07-1 The radio horizon.** A side view of two people with the earth curve between, a straight line from aerial to aerial, a higher aerial reaching farther; a small table of distances beside it.
- **C03-F07-2 The six-line message form.** One sheet with the six labelled boxes filled in with the oxygen example of section 20.
- **C03-F07-3 The net clock.** A circle of 24 hours with two shaded 30-minute slots and the rest labelled "radio off".
- **C03-F07-4 Signal cloth and whistle code.** A gate with a cloth, three whistle blasts, a torch pattern and a mirror flash, each with its meaning.
- **C03-F07-5 Runner routes.** A simple street map with two routes to the clinic, stopping places and a time for each.

## 24. Cross-references

A01 ch 1 (threat assessment), ch 5 (fire), ch 11 (travel and pacing); A03 ch 1 (life threats); A05 ch 5 (solar), ch 12 (radio); A07 ch 12 (records); A08 ch 5 (security); A09 ch 9 (radio and information networks); C01 ch 4; C03 ch 3 (pulse), ch 4 (spares), ch 5 (power), ch 6, ch 8 (vulnerable people), ch 9, ch 10; C04 ch 5 (ionosphere and radio); C05 ch 3 and ch 5.

## 25. Sources and verification notes

**Sources.** No web source was read for this chapter. It was built from the development drafts `development/C03/C03-ch1-20261204T020000Z-grid-loss-autonomy-and-critical-loads.md` (section 7.7 load list, radio rows, substitution b) and `development/C03/C03-ch2-20261204T040000Z-pulse-effects-and-shielding-spare-equipment.md` (section 8.1 spares list, AM test), the chapters of this volume named above, and general knowledge of radio practice recalled by the writer. The radio-horizon formula, the free-space path loss formula, the energy figures and the net capacity were worked in `manuscript/C03/calc/ch07_calc.py`; they are arithmetic on stated inputs, not measurements.

**Safety-critical items, all `[UNVERIFIED]`.**

1. The clearance for a mast from a power line (1.5 times height plus 3 m) is a rule of thumb, not a standard; use more.
2. The rule that anyone may call for help on any radio without a licence is stated in many national rules but not checked for any country here.
3. The whistle code, the 10:00 cloth rule and the overdue-runner rule (twice the planned time) are community conventions invented for planning, not standards.
4. The exposure advice (aerial away from the face) is conservative and unchecked.
5. The mirror flash range (15 km) and the typical urban handheld range (1 to 3 km) are rules of thumb.

**Other unverified items.** Power draws of radios (0.2, 0.5, 3, 6 W); the typical durations in the table of section 5; the 60 W cranking figure; medium-wave range by day; the existence and frequencies of time stations; the 10 to 20 W solar panel size.

**Not done.** No field test; no check against A05 ch 12 or A09 ch 9 (not yet written, plan rows only); no specialist review; no illustrations; no comparison with national emergency-radio guidance for any country.
