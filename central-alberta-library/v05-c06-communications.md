# Vol 5, Ch 6: Communications: Signals, Radio, Messaging & Printing

*Volume 5 (Energy, Machines & Transport). Private working copy of "How To Rebuild Humanity". Pass 1 + Revision passes 1–2.*

**Flag conventions:** **[!]** = safety-critical. **[?]** = approximate figure or method, from history or general engineering knowledge; test locally. **[UNVERIFIED]** = could not be checked against a surviving source.

**Scope.** Wire telegraph, the Morse letter table, crystal set, detectors, tubes, tuned-circuit maths and radio-hut networks are in **Vol 9 Ch 3 §4–§5**; not repeated here. This chapter adds: (1) sound and visual signals, (2) courier networks, (3) salvaged radios, simple transistor receivers and transmitters, antennas and propagation, (4) learning and operating Morse and handling messages, (5) letterpress printing including type casting. Paper, ink, copying and binding stay in **Vol 7 Ch 6**. Section numbers are cited by Vol 9 Ch 3 (§5.1, §6.4–6.5, §7.1–7.3, §8.2, §9.7) and are kept stable.

---

## 1. Choosing a Communication Method

Start with the cheapest method that does the job.

| Need | Best first method | Setup time | Range | Needs |
|---|---|---|---|---|
| "Danger now" to a whole settlement | Bell, horn, whistle code (§2) | Hours | 1–5 km [?] | Metal, horn, agreed code |
| Daytime message to a hill 10–40 km away | Mirror heliograph or flags (§3) | Days | 10–30 km realistic, clear weather [?] | Mirror, line of sight, sun |
| Night warning, large area | Beacon chain (§3.4) | Weeks | 10–30 km per tower [?] | Fuel, watchers |
| Written news between settlements | Courier relay (§4) | Weeks | Unlimited, at relay speed | People, animals, paths |
| Fast urgent news, long range | Radio (§5–§8) | Months, if salvage works | 5 km to thousands of km | Power, antenna, trained operator |
| Many identical copies (primers, rules, maps) | Letterpress or woodblock (§9) | Months to years | Spread by courier | Type, press, ink, paper |

**Rule 1: redundancy.** Pair a fast fragile method (radio) with a slow robust one (couriers).
**Rule 2: pre-agree everything.** A signal means nothing unless both ends agreed it and wrote it down.
**Rule 3: a message not acknowledged is not delivered.** Build a receipt into every system.

---

## 2. Sound Signals

Sound can be set up in the first week and works at night and in fog.

### 2.1 Devices and rough ranges (open country)

| Device | Range | Notes |
|---|---|---|
| Whistle | 0.5–1 km [?] | One per patrol, child and herder |
| Animal horn or hunting horn | 1–3 km [?] | Hollow it, shape the tip, test the note |
| Bell (church, school, ship) | 2–5 km [?] | A salvaged bell is a priority find |
| Hanging rail, plough disc or iron triangle struck with a bar | 1–3 km [?] | Easiest to make |
| Log drum | 1–3 km [?] | Rain muffles it |
| Vehicle horn on a battery | 1–3 km | Power-hungry; reserve a battery |

**[!] Never cut or strike a compressed-gas cylinder, even one believed empty. Residual gas or pressure can explode.** Use a rail, disc or bell.

Wind (a headwind can halve range), trees, hills, rain and snow cover shorten range; still, cold night air carries furthest. Test each device on a calm day with a helper walking away and record the distance in the signal log.

### 2.2 A simple, fail-safe code

**This table is the library-wide standard, aligned in Revision pass 2 with Vol 10 Ch 2 §30. If the two ever differ, Vol 10 Ch 2 §30 wins.**

| Signal | Meaning | Response |
|---|---|---|
| 1 long, repeated every 10 s | Assemble at the usual place | Come, unhurried |
| 3 short, pause, repeat | **Help needed** (injury, lost person, small fire, other trouble) | Go toward the sound with water, first aid, rope |
| Continuous ringing | **EMERGENCY:** fire in the settlement, attack, wildfire or evacuation | Drop work, go to the muster point, head-count against the name list (Vol 8 Ch 4) |
| 3 long, pause, repeat | **FIRE** in a building or the village (sent with or after the continuous signal to say which emergency) | Bucket lines, barrels, wet neighbouring roofs (Vol 6 Ch 6 §8) |
| 2 short, 1 long | Flood, ice jam, rising water | Move people, animals and stores to high ground (Vol 6 Ch 6 §9) |
| 2 long, 1 short | Strangers approaching, peaceful | Greeters go to the gate |
| 1 short every minute | Lost-person beacon | Searchers home in; lost person stays put |
| 4 long | **ALL CLEAR** | Stand down; report for head-count |

**Known weak point:** "2 short + 1 long" (flood) and "2 long + 1 short" (strangers) are easy to confuse under stress. If drills show confusion, give strangers a different sound (a horn, or "1 long + 1 short") and record the change in the signal log and on the hall wall.

Keep to **eight signals or fewer**. Teach it to every child by age six; drill quarterly at a time not announced to the households, but warn visitors that drills happen.

**Common mistakes:** too many signals; no "all clear"; one bell reachable by one person; unannounced tests that frighten strangers and livestock; a horn that sounds like a cow.

---

## 3. Visual Signals

### 3.1 Principles and site choice

1. **Line of sight is everything.** Survey on a clear day, then confirm with a test signal.
2. **Contrast:** dark flag against sky or snow, bright against dark forest; carry both.
3. **Binoculars or a telescope** double to quadruple practical range; salvage them.
4. **Fixed schedule windows** (08:00 and 16:00, say) so watchers are ready.
5. Haze, snow, smoke and heat shimmer cut range; log conditions on every test.

**How far can a hill see?** Geometric horizon distance d ≈ 3.57 × √h km (h in metres of eye or station height above the level between). Two stations can see each other if their horizons overlap; atmospheric bending adds a little, trees and buildings subtract.

| Height h | Horizon, one station | Two equal stations |
|---|---|---|
| 10 m | 11 km | 23 km |
| 30 m | 20 km | 39 km |
| 100 m | 36 km | 71 km |
| 300 m and 100 m | 62 km and 36 km | 98 km |

Use it to pre-select hills on a map, then walk to confirm. The haze limit often bites first.

### 3.2 Mirror heliograph (daytime)

Historic heliographs with larger mirrors were reported to work at 50 km or more, and links over 100 km are recorded **[?]**. A hand mirror realistically works about **10–30 km** in clear air.

**Beam geometry.** The sun is about 0.5° across, so a flat mirror's beam spreads to roughly **9 m wide per km** of range: 90 m at 10 km. A watcher inside that circle sees a bright flash; the difficulty is aiming, not narrowness. The sun moves 15° an hour, so the beam moves 15° as well (the mirror itself must turn about half as much); **re-aim every 5–10 minutes**.

**Materials:** flat mirror 10–15 cm square (glass or polished metal), a stick or tripod, a hinged board shutter or a hand to cut the beam.

**Steps:**
1. Stand so the sun is **behind or beside** you relative to the station. If the sun is in front of you, use a second mirror to bounce light onto the first.
2. **Aim** with the "V": make a V with two fingers, put the target in the V, and tilt the mirror until its reflected spot (watch your shadow or fingertip) lands between your fingers.
3. **Sighting-hole method [?]:** if a hand mirror has a small unsilvered spot or hole in its centre, look at the target through it. Tilt the mirror until the light spot cast on your hand or a stick falls back onto that hole; the beam is then on target.
4. **Check** by slowly sweeping: the watcher sees a flash as the beam passes.
5. **Send** by interrupting the beam with a shutter: short flash = dot, long = dash (Morse, §6) at **5–8 wpm** (dot ≈ 150–240 ms).
6. The far station answers by heliograph or flag.

**Mistakes:** watcher not told the schedule; not re-aiming as the sun moves; sending too fast; a mirror so perfect its spot is a pinpoint (a slightly scratched or cloudy mirror spreads the cone and is easier to catch).

**[!] Never look at the sun in the mirror or through binoculars. Never flash toward aircraft or road drivers.**

### 3.3 Flags, panels and arm signals

**Semaphore:** *Flag [UNVERIFIED]: this chapter does not reproduce the two-flag semaphore letter table, because an error would silently spoil messages. If a printed chart survives (scouting handbooks, naval manuals), copy it into the community signal book and protect the copy. If not, use the Polybius code.*

**Polybius code (easy to invent and teach).** Alphabet in a 5×5 square (I and J share a cell). Send each letter as two counted groups: row, pause, column.

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **1** | A | B | C | D | E |
| **2** | F | G | H | I/J | K |
| **3** | L | M | N | O | P |
| **4** | Q | R | S | T | U |
| **5** | V | W | X | Y | Z |

**H** = row 2, column 3: two flashes, pause, three flashes. Use lamp flashes, flag waves, drum beats or stones dropped on a plank. Practical speed about 10–15 letters per minute [?], hard to misread if the pause is clear. Agree a "word-end" signal (a double-length pause) and an "error" signal (eight quick beats).

**Ground panels:** cloth or stone shapes at least 3 m long, high-contrast. If a chart of ground-to-air signals is found, copy it; otherwise agree your own (a large **X** = need medical help, an **arrow** = direction travelled).

### 3.4 Beacon chains and smoke

A chain of hilltop fires passes a one-bit message ("danger") hundreds of kilometres in hours; Spanish and English coastal systems worked this way **[?]**.

**Build a tower:**
1. Pick hills with line of sight to the next two beacons (§3.1; confirm with a test fire).
2. Stone or earth base 2–3 m wide inside a **cleared firebreak of bare ground extending at least 30 m in every direction** (matches Vol 6 Ch 6 §2 and Vol 10 Ch 2; wider in dry summer; no grass, brush or trees inside it).
3. Roofed fuel pile: dry wood, resinous branches, a barrel of pitch or old oil with sawdust. Keep a **separate** day pile of green boughs for smoke.
4. Watcher shelter with water, a bell or horn, a log book, two people.
5. Rules: *Light only on the agreed signal; never for a test without a test notice.*

**Day and night:** fire at night, smoke by day. White smoke (damp or green vegetation) shows against dark forest; dark smoke against sky. **[!] Burning tyres or plastics makes toxic smoke; last resort only, stay upwind.**

**[!] A signal fire is a wildfire hazard.** Never light in drought alert, high wind or without a firebreak and water. Central Alberta's spring and late-summer seasons are highest risk (Vol 1 Ch 3).

**Meanings (example):** 1 fire = strangers approaching; 2 = armed threat or large group; 3 = medical emergency, send a messenger. Keep it to three.

### 3.5 Lamps

An oil or electric lamp behind a hinged shutter (like the old Aldis lamps) sends Morse at night. A polished tin reflector concentrates light; narrow beams are visible several kilometres [?]. Shield the lamp when not signalling.

---

## 4. Courier and Relay Networks

Couriers are the most robust network.

### 4.1 What history suggests (all [?])

Relay posts beat single riders: the Persian royal post reportedly covered about 2,700 km in a week; the Mongol *yam* (stations every 25–40 km) 200–300 km/day for urgent riders; the Inca *chasqui* (runner relays) about 200 km/day; the Pony Express (stations 16–24 km apart) about 10 days across a continent. A lone rider sustains 50–80 km/day, a lone runner 30–60.

### 4.2 Designing a local courier line

1. **Map the route** between settlements. Rest points every 15–25 km for riders, 5–10 km for runners.
2. **Build stations:** hut with stove, water, hay, bed, first-aid kit, **log book**.
3. **Staff** each with a keeper or family, paid in food or tax relief (Vol 8 Ch 3).
4. **Letter protocol:** write in **duplicate** (one copy stays); fold, **seal** (wax or clay with the sender's mark), label TO, FROM, DATE, PRIORITY; carry in an oiled-leather or waxed-cloth pouch; each station signs the log with time in, time out, rider's name.
5. **Priority classes:** (1) danger/medical; (2) trade and harvest; (3) personal and general news. Class 1 takes the best horse and breaks any queue.
6. **Receipt:** the recipient sends a short receipt by the next courier. No receipt in twice the expected time means resend.
7. **Safety:** daylight travel, never alone on dangerous stretches, fire-making kit, water, map. In winter (central Alberta), carry a bivouac kit; cancel runs below about −30 °C or in whiteout (Vol 1 Ch 2–3).

**Worked budget [?]:** an 80 km link. *Riders:* 20 km legs at 10–12 km/h (about 2 h each), 3 mid-stations, plus 15 minutes per changeover: about 9 hours, one day. *Runners:* 8 km legs at 8–9 km/h (about 1 h each), 9 mid-stations: about 10–11 hours. Riders need fewer stations but feed and shelter for horses (Vol 2 Ch 5).

### 4.3 Homing pigeons

Pigeons fly home to the loft where they were raised, one way only, carrying a tiny paper roll, at about 60 km/h over hundreds of kilometres **[?]**. To link A to B you **breed them at B and carry them to A**. Train from short distances (1, 5, 10, 20 km and on) [?]. Hawks and weather kill birds: a side channel only.

### 4.4 Common courier mistakes

Single-copy messages; unsealed or unlabelled letters; no receipt, so lost and ignored look the same; one rider or horse overworked; smudging ink in rain (use carbon ink and waxed pouches, Vol 7 Ch 6 §5.5); couriers given no authority, so gates delay them.

---

## 5. Radio Systems: What Is Realistic

**Principle.** A transmitter makes a radio-frequency oscillation, an antenna radiates it, a distant antenna catches a trace, and a receiver selects and makes it audible. In Morse (**CW**, continuous wave) the transmitter is simply keyed on and off: the simplest, narrowest, most power-efficient mode. A few watts can cross a region or, with good conditions, a continent **[?]**.

**Choices, best to worst:**
1. **Salvaged working transceivers and handhelds** (amateur HF, CB, marine, public-safety) (§5.1).
2. **Rebuilt salvaged parts:** a regenerative receiver and a crystal CW transmitter (§7).
3. **Crystal set** (receive only; Vol 9 Ch 3 §4.7). It hears keyed CW only as clicks.
4. **Spark gap: do not build.** It splatters across the band and jams others, including distress calls (Vol 9 Ch 3 §4.5).

### 5.1 Salvage and testing of ready-made radios

**Where:** amateur-radio homes, electronics shops, police, fire and ambulance stations, farm co-ops, ships, taxi firms, school science rooms, trucks (CB), scanners.

**First-test procedure:**
1. **Look:** swollen or leaking batteries (remove them), corrosion, cracked boards.
2. **Power** from a known-good supply at the **labelled** voltage (often 12–14 V DC for mobiles). Check polarity twice; reversed power can kill a radio instantly. Put a small fuse or lamp in series for the first power-up.
3. **Receive test:** attach any antenna, open the squelch, listen for hiss; any station heard means the receiver works.
4. **Transmit test: only into an antenna or dummy load (§7.3). Never transmit with nothing connected; the output stage can be destroyed.**
5. **Record** results in the equipment log.

Handhelds reach 1–5 km (more from a hill); batteries age quickly, so keep spare packs and learn to charge from a 12 V or solar source (Vol 5 Ch 3). Lithium packs that are swollen, hot or dented are a fire risk: **[!] do not charge them; store outdoors in sand or a metal box.**

**[!] Do not open vacuum-tube transmitters or old TV/CRT sets: capacitors stay lethally charged after power-off. Discharge through a 10 kΩ, several-watt resistor on insulated leads, then check with a meter (Vol 9 Ch 3 §1). Never use a bare screwdriver.**

### 5.2 Power

| Item | Typical draw | Notes |
|---|---|---|
| Receiver (transistor) | 0.1–1 W | Headphones beat a speaker |
| Handheld, receive | 0.2–0.5 W | Standby 20–50 mA [?] |
| Handheld, transmit | 2–6 W from battery | 1–5 W RF [?] |
| QRP CW transmitter, 5 W out | about 10 W in | ~0.8 A at 12 V key-down |
| Salvaged HF set at 100 W | 20–25 A at 13.8 V | Too heavy for small systems; use low power if the set allows |

### 5.3 Worked example: winter power budget for a radio hut (central Alberta)

Daily load: receiver 1 W × 3 h = 3 Wh; QRP transmit 12 W × 0.25 h = 3 Wh; handheld and phone charging 5 Wh; one 3 W LED lamp × 4 h = 12 Wh. Total **23 Wh/day**; add 50 % for wiring, charge-controller and battery losses: **about 35 Wh/day**.

- **Panel:** assume only **1.5 full-sun hours** in midwinter [?] (check Vol 5 Ch 3 §2.3) and 70 % system efficiency: 35 ÷ (1.5 × 0.7) ≈ **33 W**; fit a **40 W** panel, snow-cleared and steeply tilted.
- **Battery:** five dark days: 35 × 5 = 175 Wh usable. Lead-acid should not go below 50 % discharge: 350 Wh, about **30 Ah at 12 V**. Cold cuts capacity (roughly 40 % at −30 °C [?]), so size up to **about 50 Ah** or keep the battery in an insulated box inside the hut. A discharged lead-acid battery can freeze and split; keep it charged.
- **Check:** a 40 W panel in summer gives ten times the need; add a dump load or use surplus for charging handhelds (Vol 5 Ch 3 §8).

### 5.4 VHF/UHF handhelds and a hill repeater (added in pass 2)

Above about 30 MHz signals travel nearly line of sight, so **height is range**. Radio horizon with normal air bending is about **d ≈ 4.12 × √h km** per station [?]:

| Station heights | Approx. range |
|---|---|
| Both hand-held at 2 m, flat ground | 6–10 km at best; **1–5 km** through trees or buildings |
| 30 m tower + 2 m handheld | about 29 km |
| Hill 100 m + hill 100 m | about 82 km if clear |

Handhelds are weak. A simple multiplier is a **hill-top repeater**: a receiver and transmitter on different frequencies, wired so what one hears the other resends. Salvaged commercial repeaters, or two handhelds on different frequencies joined by an audio lead, can be made to work. **Flag [?]:** untested. **Caution:** a two-handheld repeater must run on **separate antennas about 10 m apart** (or on different bands, with filters), or the transmitter deafens the receiver; keep the transmitter's power low and never leave it unattended in a heat or lightning risk. If you have no repeater, **walk or ride a handheld up a hill** at scheduled hours for long hops.

---

## 6. Morse Code: Learning, Sending, Operating

The letter table and timing are in **Vol 9 Ch 3 §4.2**. Here is how to teach and use it.

### 6.1 How to learn

**Learn by sound, not by dots on paper.** "Di-dah" is a rhythm, not "dot-dash".

**Koch method:**
1. Send each character at **15–20 wpm character speed** but with long gaps, so you cannot count dits.
2. Start with two characters (K and M); practise until 90 % copy.
3. **Add one character at a time**, keeping the 90 % rule. One common order (any order works) is K M R S U A P T L O W I . N J E F 0 Y , V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X [?].
4. Shrink the gaps gradually to raise overall speed.

**Speed and timing:** dot length (ms) = 1200 ÷ wpm.

| wpm | 5 | 8 | 10 | 12 | 15 | 20 |
|---|---|---|---|---|---|---|
| Dot (ms) | 240 | 150 | 120 | 100 | 80 | 60 |

Use 5–8 wpm for heliograph, lamp and drum links.

**Practice:** two people swap sending (key, buzzer or flashlight) and writing. Fifteen minutes twice a day beats an hour a week. Most learners reach 5 wpm in 2–4 weeks and 15 wpm in a few months [?].

**Sample 8-week class plan (added in pass 2) [?]:** weeks 1–2: the first 10 characters, 15 min twice daily; weeks 3–4: all letters, simple words; weeks 5–6: digits, punctuation, procedure signals (§6.3), copying a short message; weeks 7–8: message forms and a full practice exchange (§6.4), using a buzzer, lamp and key. Teach in pairs, four to six learners per teacher; keep a **qualified list** of those who can copy 10 wpm.

### 6.2 Key and sounder tips

- **Straight key:** wrist loose; dots 1 unit, dashes 3, gaps as in Vol 9 Ch 3 §4.2. Uneven spacing is the commonest fault.
- **Practice oscillator:** buzzer and battery, or a one-transistor oscillator with an earphone. Salvaged parts suffice.
- Paddles and keyers need electronics; a straight key is enough.

### 6.3 Procedure signals and shorthand

| Signal | Sent as | Meaning |
|---|---|---|
| CQ | -.-. --.- | "Calling anyone" |
| DE | -.. . | "This is" |
| K | -.- | "Go ahead" |
| R | .-. | "Received" |
| AR | .-.-. (run together) | End of message |
| SK | ...-.- (run together) | End of contact |
| BT | -...- | Separator |
| ? | ..--.. | Say again |
| SOS | ...---... (run together) | Distress; real emergencies only |

**Q-codes:** QRS send slower; QRZ? who is calling; QRT I am stopping; QSL I acknowledge; QSY change frequency; QTH location; QRM man-made interference; QRN static. *Flag [?]: historical amateur and maritime use; write plain words if unsure.*

### 6.4 The message form

```
MESSAGE NO. ___   PRIORITY: 1 / 2 / 3
FROM: ____________  TO: ____________
DATE/TIME SENT: ________   CHECK: ___ words
TEXT: ______________________________________
SIGNED: ______  RECEIVED BY: ______ AT: _____
```

- Count the words, send the count first, then the text, then repeat the count ("CHECK 12").
- Spell uncommon names; **send numbers twice**.
- Keep texts under 25 words: "FLOOD RISING SOUTH CREEK. NEED SANDBAGS TWENTY. SEND TODAY."
- Log every message with times in and out.

**Example exchange (stations N and S):**
`CQ CQ DE N K` → `N DE S K` → `S DE N MSG 4 P2 CHECK 9 [text] CHECK 9 AR` → `N DE S R R4 K` → `S DE N SK`.
N calls, S answers, N sends message 4 at priority 2 with its check count, S confirms receipt of message 4, N closes.

### 6.5 Operating discipline

- **Listen a minute first.** Never transmit over someone sending an emergency.
- **Short schedules** (Vol 9 Ch 3 §4.9); agree a calling frequency and a move-to frequency.
- Keep a **net log** (who answered, signal quality, time).
- **Emergency priority:** any station hearing "SOS" or "MAYDAY" writes down time and details and relays by a second route.

### 6.6 Authentication and privacy

False orders are the real danger of an open channel. Agree **before** you separate:
1. **Challenge words** from a written list, one per day, never reused; the sender replies with the next word. Do not send the list by radio.
2. **Courier confirmation** for any order that moves people, food or arms.
3. For privacy, share **one-time sheets of random digits** (made by drawing digits from a bag). Add each message digit to the sheet digit, mod 10, and send the result; subtract to read. Use each sheet **once** and burn it. *Flag [?]: simple and strong if truly random and truly never reused; weak if either rule is broken.*

---

## 7. Simple Radio Circuits from Salvage

*All circuits are starting points, not tested designs. Values depend on your parts; test each stage with a meter before joining [?].*

### 7.1 Coil design

For a single-layer air-core coil, Wheeler's approximation (inches, µH):

**L ≈ r²n² ÷ (9r + 10l)**, r = radius, l = length, n = turns. Accurate to a few per cent for typical coils [?].

**Worked example (7.1 MHz, 200 pF):** L = 1 ÷ ((2πf)² C) ≈ **2.5 µH**. A 1-inch (25 mm) diameter form, 1 inch long (r = 0.5, l = 1) gives L = 0.0172 n², so n ≈ √145 ≈ **12 turns** of 0.8–1 mm wire spread over 25 mm. Compress or spread turns to trim. **Measure it** with the oscillator and a receiver that covers the band.

**Turns for 200 pF on the same 1-inch form (computed; stray capacitance of 20–30 pF means fewer turns, typically 1 turn less):**

| Band (MHz) | 3.6 | 5.3 | 7.1 | 10.1 | 14.2 |
|---|---|---|---|---|---|
| L needed (µH) | 9.8 | 4.5 | 2.5 | 1.2 | 0.63 |
| Turns | 24 | 16 | 12 | 8–9 | 6 |

For the broadcast band (Vol 9 Ch 3 §4.7, §4.12) use many turns on a larger form or a ferrite rod.

### 7.2 A regenerative receiver (one stage)

A **regenerative** receiver feeds part of the detected signal back to boost it; with one transistor it hears weak CW and voice on shortwave. It is the best simple receiver, and the only simple one that reads CW as a tone. (The tube version is Vol 9 Ch 3 §5.6.)

**Parts:** Q1 small RF NPN (2N2222, 2N3904, BC547 class); L1 and tickler L2 per §7.1; C1 100–365 pF tuning; Ca 10–30 pF; C2 100 pF; C4 1 nF; C5 0.1 µF; R1 1 MΩ; potentiometer P1 10 kΩ; headphones 2 kΩ+ (or small transformer with low-ohm phones); 9 V battery; 10–20 m wire antenna and ground.

**Connections:**
1. Wind L1 per §7.1; wind **L2 (3–5 turns)** on the same form 3–5 mm from the **ground end** of L1, same direction.
2. C1 across L1; bottom end of both to ground (battery −).
3. Antenna → Ca → top of L1.
4. Top of L1 → C2 → base of Q1. R1 from +9 V to base (bias).
5. Emitter to ground.
6. Collector → L2 → junction J. J → C4 → ground (RF return).
7. J → headphones → P1 (as variable resistor) → +9 V. C5 across the battery.

```
ANT--Ca--+--C2--+-------- B  Q1  C ----L2----J----C4----GND
         |      |            E               |
        L1 || C1 R1(1M)      |               +--phones--P1--+9V
         |      |           GND        (C5 0.1uF across battery)
        GND    +9V      L2 wound beside the GROUND end of L1
```

Start R1 at 1 MΩ: the headphones' DC resistance limits the collector current to about 1 mA, so the collector must sit around half the supply; if the circuit will not oscillate, lower R1 toward 220 kΩ.

**Adjusting:** turn P1 until a soft "rush" or "plop" shows oscillation starts. For **voice**, back off just short; for **CW**, let it oscillate gently and tune across a signal until a whistle appears. Same antenna and ground rules as Vol 9 Ch 3 §4.6.

| Symptom | Cause | Fix |
|---|---|---|
| No rush or plop at any setting | L2 reversed, too few turns, bad bias | Swap L2 leads; add a turn; try R1 lower |
| Howl or squeal | Too much feedback | Back off P1; fewer L2 turns; lower supply |
| Pitch changes when hand moves | Hand capacitance | Metal case; long insulated knob |
| Dead | Power, wiring, phones | Check battery; use 2 kΩ+ phones |

**[!] A regenerative receiver radiates a little from its antenna and can disturb a neighbour's receiver. Keep the antenna coupling small (Ca) and do not leave it oscillating on a net frequency.**

### 7.3 A simple crystal CW transmitter

A crystal-controlled oscillator, keyed, followed by a low-pass filter. Crude but works; **0.05–0.5 W** is typical from a small transistor, and even 100 mW at 7 MHz can cover regional distances with a good antenna by NVIS (§8.3) **[?]**.

**Stage A: Pierce crystal oscillator.** Parts: Q1 2N2222-class; crystal X (7.0–7.2 MHz, salvaged and labelled); RFC 100 µH–1 mH; Cb 150 pF; Cc 100 pF; R1 47 kΩ; Re 100 Ω with 0.01 µF bypass; 12 V battery; straight key.
1. +12 V → **key** → RFC → collector of Q1.
2. **X between collector and base.**
3. Cb from base to ground; Cc from collector to ground.
4. R1 from the keyed +12 V to base. Re from emitter to ground (bypassed).
5. Output from the collector through 100 pF.

```
+12V--KEY--+--RFC--+--------+---100pF---> to filter (Stage C)
           |       |        C (Q1)
           R1(47k) Cc       X (crystal) from C to B
           |       |        B (Q1)--Cb--GND
           +-------+--> B   E--Re 100R || 0.01uF--GND   (Cc: collector to GND)
```

If it will not start: alter Cb and Cc (try 47–330 pF), lower R1. Confirm oscillation by listening with the §7.2 receiver in another room. Keyed this way the note may "chirp"; a 0.1 µF capacitor across the oscillator supply softens clicks [?].

**Stage B (optional, for 1–3 W):** a power transistor from a CB set (class C, no bias). Base to ground through a small coil or RFC; drive from Stage A through 100 pF; emitter grounded; collector → RFC → +12 V (unkeyed), output from the collector. Heat-sink it; **never run it without a load**. *Flag [?]: component values vary widely; adjust by test. A tested Stage B remains open.*

**Stage C: low-pass filter (do not skip).** Oscillators emit harmonics that interfere on other bands. A 3-element Butterworth "pi" filter for **50 Ω**, cutoff ≈ 1.15 × the operating frequency: C1 = C3 = 1 ÷ (2π fc R), L = 2R ÷ (2π fc).

| Band (MHz) | 3.6 | 7.1 | 10.1 | 14.2 |
|---|---|---|---|---|
| C1 = C3 (pF) | 770 | 390 | 270 | 195 |
| L (µH) | 3.8 | 1.95 | 1.4 | 0.97 |
| Turns, 1-inch form (§7.1) | 15 | 11 | 9 | 7.5 |

Order: transmitter → C1 → L → C3 → antenna, with C1 and C3 each to ground.

**First test: dummy load.** Ten **470 Ω, 1 W carbon resistors in parallel = 47 Ω, about 10 W** (short key-down only; wire-wound resistors act as inductors). A flashlight bulb in the lead glows with RF current but is not a 50 Ω load. **Estimate power** with a germanium diode, 1 nF capacitor and a meter across the load: P ≈ Vpeak² ÷ (2R). For example 7.1 V peak across 47 Ω is about 0.54 W.

**Tuning to the antenna:** after the dummy load, connect the antenna through the filter and adjust (or tap) for maximum RF indication, checking with a nearby receiver.

**[!] RF burns:** keep antennas out of reach; never touch one while transmitting.
**[!] Tube supplies (200–600 V) kill:** follow Vol 9 Ch 3 §5.7.
**Crystal stability:** a crystal fixes the frequency and makes a net practical; salvage crystals from CB sets and computers and label every one. **Plan two crystals: one near 3.5 MHz for night, one near 7 MHz for day (§8.3).**
**Frequencies:** old-world licences are moot, but **avoid known emergency and shipping frequencies** and keep power low; agree your own network frequencies and write them down [?].

### 7.4 Troubleshooting radios

| Symptom | Likely cause | Action |
|---|---|---|
| Nothing on any band | Power, headphones, antenna | Test each; Vol 10 Ch 4 §9 |
| Only static | Poor antenna, wrong band/time | Add antenna; try another band (§8.3) |
| Strong hum | Poor ground, mains nearby | Battery power; move away |
| Transmitter has no output | Not oscillating, bad key, crystal | Listen with receiver; vary Cb/Cc; check key |
| Meter shows power but nobody hears | Antenna, filter, frequency, time | Check antenna and filter; change schedule |
| Signal drifts | Temperature, hand effect | Crystal; shield; fixed capacitors |

---

## 8. Antennas, Grounds and Propagation

*Dipole formula and power-line warning are also in Vol 9 Ch 3 §4.6; this section builds on them.*

### 8.1 Basic antennas

| Antenna | Length | Setup | Notes |
|---|---|---|---|
| Half-wave dipole | **143 ÷ f(MHz)** m total, centre-fed | Two equal wires in a line, or inverted V | Best simple antenna |
| Quarter-wave vertical | **71.5 ÷ f(MHz)** m | Vertical wire + radials | Needs ground plane |
| Long wire | ≥ ½ wavelength | As high as possible; ground at set | Needs a tuner (§8.4) |
| Random wire | Any 10–30 m | Use a tuner | Emergency compromise |

**Lengths by band (computed):**

| Band (MHz) | 3.6 | 5.3 | 7.1 | 10.1 | 14.2 |
|---|---|---|---|---|---|
| Dipole total (m) | 39.7 | 27.0 | 20.1 | 14.1 | 10.1 |
| Quarter-wave (m) | 19.9 | 13.5 | 10.1 | 7.1 | 5.0 |

Cut long, then trim a little at a time for best signal [?]. Insulated wire is shorter-resonant by a few per cent; measure.

**Feed line:** salvaged 50 Ω coax, or homemade **open-wire ladder line**: two parallel wires 5–10 cm apart with plastic or wood spacers every 0.3–0.5 m (works well with a tuner [?]). Keep feed lines off metal and uncoiled.

**Radials:** a vertical needs at least **4, preferably 8–16**, quarter-wave wires on or just under the ground [?].

**Height:** for **regional (0–500 km) work on 3–7 MHz**, a dipole **low (3–10 m)** works well because the signal goes almost straight up and returns by the ionosphere: *near-vertical-incidence skywave* (NVIS) [?]. For long distances higher is better.

### 8.2 Masts, supports and safety

1. **[!] Never place an antenna where, if it fell, it could reach power lines.** Keep at least **1.5 × mast height** (mast plus wires) from any line.
2. Living trees only as a last resort (they sway and strain wires). Prefer a dead pole, a guyed mast or a building.
3. **Insulate** each wire end with ceramic, glass or plastic; never tie bare wire to metal.
4. **Guy ropes** in at least three directions; test in wind.
5. **[!] Lightning:** disconnect and ground the lead outside in a storm approach. A ground rod at the entry and a **disconnect switch** (knife switch or plug) is a basic protector (Vol 5 Ch 3 §9).
6. **Raise masts with three people or more**; never raise a metal mast alone.

### 8.3 Frequencies and propagation in plain words

The ionosphere (charged gas layers about 100–400 km up) bends shortwave signals. What gets through depends on time of day, season and solar activity.

| Band (MHz) | Day | Night | Use |
|---|---|---|---|
| 1.8–3.5 | Short, absorbed | Regional and farther | Night regional [?] |
| 3.5–5 | Regional, near solar minimum | Regional | Night and winter-day regional [?] |
| 5–7 | Regional (NVIS) | Often skips over nearby stations | Day regional [?] |
| 7–14 | Medium to long | Medium | Good long-range band |
| 14–28 | Long | Often closed | Needs high solar activity [?] |
| Above 30 | Line of sight | Line of sight | Local, handhelds (§5.4) |

**Practical pair [?]:** choose **a lower band for night (about 3.5 MHz) and a higher band for day (about 7 MHz)**; switch at agreed sunrise and sunset schedule times. Near solar minimum, the higher band may go quiet in daytime regionally, so keep a middle fallback (about 5 MHz). **Rules of thumb [?]:** if a band is dead, try the next; long-distance openings may last minutes, so use schedules; the 11-year solar cycle governs the high bands. **Aurora and solar storms** can black out HF for hours in central Alberta: if nothing is heard on any band for hours, suspect it, try later and use couriers meanwhile.

### 8.4 A simple antenna tuner

For a random wire or a dipole on the "wrong" band: a coil of **about 25 turns on a 2-inch form** (L ≈ 20 µH by Wheeler: L = n² ÷ 29) with taps every 3 turns, and a **365 pF** variable capacitor. Try two arrangements: **(a)** antenna to a coil tap, capacitor in series to ground, for short wires; **(b)** capacitor from the antenna lead to ground, coil in series to the radio, for long wires. Move taps and capacitor for the **brightest RF indicator lamp or best received noise**; the arrangement that lights up is the right one. Test with a dummy load in the circuit first. *Flag [?]: empirical; expect to experiment.*

### 8.5 Common antenna and radio mistakes

Antenna too low, among trees or under power lines; no ground or radials; metal roof shielding it; not disconnecting in storms; transmitting into no load; trying one band only; high power when low would do.

---

## 9. Letterpress Printing

**Why print?** More than a few dozen identical copies (a primer per child, rule sheets, survival cards, maps, seed lists) are cheaper to print than to copy. Printing takes years of metalwork skill; start simple. This section builds on Vol 7 Ch 6 §9.4 (stamps, woodblock, wooden type).

### 9.1 Ladder of methods

| Rung | Method | Needs | Copies |
|---|---|---|---|
| 1 | Hand copying (Vol 7 Ch 6) | Paper, ink | 1 per copyist |
| 2 | Stencil, stamps | Cutting tools | Dozens |
| 3 | Woodblock | Carving tools | Hundreds |
| 4 | **Salvaged metal type** and a press | Type case, press | Hundreds to thousands |
| 5 | **Home-cast metal type** | Metallurgy, moulds, steel punches | Thousands |

The big saving of movable type is **reuse**: the same letters are rearranged for each page.

### 9.2 Salvaging type and print-shop equipment

**Look for:** old print shops, school and museum print rooms, newspaper offices, signmakers, hobby letterpress studios. **Gear:** drawers of metal type (founts), composing sticks, **chases** (iron frames), furniture (wooden or metal spacers), **quoins** (wedges), galleys, bodkins, proof presses, platen presses, type cases, leads and slugs (spacing strips), brayers (ink rollers), inks, instruction books.

**[!] Metal type is mostly lead.** Wash hands after handling; no eating or smoking near it; do not let children mouth type. Store in labelled cases, dry.

**Minimum start:** one complete fount (a set of letters of one size and style), a press, a chase, a composing stick and quoins.

### 9.3 How type works

- Each piece is a small metal block with a **raised mirror-image letter** on one end.
- All pieces must have **exactly the same height**: historically **0.918 in (23.3 mm)** in English-language printing. If you cast your own, choose one height and keep to it; **0.05 mm (0.002 in)** of difference shows as a weak or heavy letter [?].
- Size is in **points** (about 1/72 in); a **pica** is 12 points (4.2 mm). 10–12 point is a good reading size.
- Letter widths vary. **Spaces** are blank blocks cast lower than type height so they do not print.

### 9.4 How many letters?

For one 2,000-character page with room to set the next while the first prints, plan **3,000–5,000 pieces**. Per 1,000 English letters (rounded; rare ones rounded up): e 127, t 91, a 82, o 75, i 70, n 67, s 63, h 61, r 60, d 43, l 40, c 28, u 28, m 24, w 24, f 22, g 20, y 20, p 19, b 13, v 10, k 8, j, x 2 each, q, z 1 each. Add about 18 spaces per 100 letters, extra capitals, at least 30 of each digit and 25–50 each of comma and full stop [?].

**Type case layout (added in pass 2).** Build a shallow wooden tray divided into boxes: **box size proportional to the count above**. Put the large boxes (e, t, a, o, i, n, s, h, r) nearest the compositor's right hand and in the middle; rare letters (j, x, q, z) at the far edges; the space boxes in the centre front; capitals and figures in a **second tray above** the lower-case one. Label every box and keep a copy of the layout. *Flag [?]: the traditional "California job case" arrangement may differ; any consistent layout works.*

### 9.5 Casting your own type (the hard part)

**Needs:** steel for **punches**; copper or brass for **matrices** (the mould for each letter); a **hand mould** (adjustable two-part metal box); type metal; a ladle or crucible; a charcoal or wood fire; a file; a flat stone.

**Type metal [?]:** lead with antimony and tin; typical type metals run about **60–85 % lead, 10–30 % antimony, 3–12 % tin** (harder ones carry more antimony). Antimony hardens the lead and makes it expand slightly on cooling, filling the mould sharply; tin helps it flow. **Best first source: melt down worn salvaged type.** Others: old lead-antimony battery plates (newer calcium batteries contain little antimony), lead pipe (nearly pure; too soft alone), solder and pewter (for tin; **old pewter may be leaded**), tin-antimony bearing metal (babbitt, small additions). *Flag [UNVERIFIED]: test any alloy by casting a letter and printing 100 impressions; look for rounding.*

**Steps (outline):**
1. **Cut a punch:** carve the letter *reversed* on the end of a steel rod, **harden** and temper it (Vol 4 Ch 2). One per letter per size.
2. **Strike a matrix:** drive the punch into a copper or brass blank; file it flat and square.
3. **Fit the mould:** clamp the matrix on the end of the hand mould; set mould width to the letter width.
4. **Melt** just enough to flow cleanly, about **300–380 °C** [?]. Overheating fumes and oxidises the metal. *No thermometer?* A pine splinter or paper strip dipped briefly should **scorch brown**; if it flames at once, the metal is too hot. **Flag [UNVERIFIED]: calibrate against a known-good first casting.** Skim dross with a dry iron spoon.
5. **Cast:** pour in one motion and **jerk the mould sharply** so metal is driven into the letter; open and drop the piece.
6. **Dress:** break off the tail (the *jet*), rub and file the sides and base to exact height on a flat stone using a gauge. Test a line in a composing stick.
7. **Print a test line**; adjust.

**[!] Lead and casting safety:**
- Cast **outdoors or with strong ventilation**; lead and antimony fumes are toxic. Do not overheat.
- **Water on molten metal explodes.** Keep moulds, ladles and every scrap of added metal **dry and preheated**; never add damp or wet scrap. Battery plates: wash off all acid and dry fully first.
- Gloves, long sleeves, face shield, apron.
- No food, drink or smoking at the site; wash hands and face.
- **Keep children and pregnant people away.**
- Keep dross in a marked, covered container; never in the garden.

**Time [?]:** a skilled hand caster might make a few hundred pieces an hour, but the **first fount, with punches, can take months of trial**. Treat it as a multi-year project.

### 9.6 Composing and the press

**Composing:**
1. Place type in the **composing stick**, reading upside down and left to right, one line at a time.
2. **Justify** each line with spaces until tight.
3. Move lines to a **galley**. When the page is complete, **lock up** the chase with furniture and quoins.
4. **Proof:** ink, take an impression, correct errors **before** the run. Errors are permanent in every copy.

**A simple screw press.** **Parts:** heavy frame; screw with lever bar through the top beam; flat **platen**; sliding **bed** for the locked chase; **tympan** (padded frame holding the paper) hinged to the bed; **frisket** (a mask) hinged to the tympan.

1. Build a **strong oak frame**, pinned and braced; it must not flex.
2. Fit a **large wooden or iron screw** with lever bar (Vol 4 Ch 1–2, Vol 7 Ch 2 for threads and levers).
3. Mount a **flat, smooth platen**; press paper over type and check evenness.
4. Add the **bed**.
5. Test with a small block: gentle pressure gives sharp, not deep, impressions; too much damages type and paper.

**Starting dimensions for a small press (added in pass 2) [?]:** forme 10 × 15 cm; platen 12 × 18 cm, at least 40 mm thick hardwood or iron, faced flat; two oak posts about 100 × 100 mm; top beam about 120 × 150 mm, braced with diagonal struts; screw 40–50 mm diameter hardwood or iron, pitch 12–50 mm; lever bar 1 m; bed travel 25–30 cm so the forme slides clear for inking; 5–10 cm of lift under the platen. Put the platen guide rails on the posts so the platen cannot twist. *Not tested: build a model first, and strengthen any joint that flexes or creaks.*

**Sizing the pressure.** Mechanical advantage (ideal) = 2π × lever length ÷ screw pitch. A 1 m lever and a 50 mm pitch give **about 126**; a 200 N push, with perhaps 20 % efficiency in a wood screw [?], gives about **5,000 N (about 500 kgf)**. That suits a small forme of roughly **10 × 15 cm (150 cm²)**: print a page **in halves** until you have a stronger press. Lever and screw are cheap to try: a cheese or wine press prints handbills.

**Inking:**
- **Ink:** lampblack (soot) ground into **boiled linseed or walnut oil varnish** (Vol 7 Ch 6 §9.4, Vol 4 Ch 6). Tacky ink prints best: a thread drawn between finger and thumb should break short [?]. **[!] Boiling oil is a serious fire risk:** outdoors, small batches, lid and sand ready, never unattended. Oily rags self-heat: spread to dry or store in a lidded metal can with water.
- **Apply** with two **ink balls** (leather over wool on a handle) or a **roller** of glue and glycerine or molasses (historic composition). *Starting recipe [?]: soak glue in an equal weight of water, melt, stir in glycerine (or molasses) at 1.5–2 times the dry glue weight, pour into the roller mould; test and adjust.* Rollers sweat and soften in humid weather and crack when dry; keep them cool and covered. Dab until black but not clogged.
- **Paper:** dampen slightly, print one side at a time, dry thoroughly [?].

**One impression:** (1) ink the type; (2) place paper on the tympan; (3) lower frisket and tympan; (4) slide the bed under the platen; (5) pull the lever; (6) return; (7) lift and hang the sheet. A two-person team (one inks, one pulls) did about **100–250 impressions an hour** historically [?].

**Distribution (clean-up):** wash type with a brush and **soap-and-water or lamp-oil solvent**; do not use lye, which attacks type metal. Lamp oil is flammable: no flame. Dry, then return each letter to its compartment. Wrong-box type is the commonest source of errors on the next job.

### 9.7 What to print first

| Priority | Item | Why |
|---|---|---|
| 1 | Reading primer (alphabet, numbers, words) | Multiplies literacy (Vol 7 Ch 6) |
| 2 | Survival cards: water, fire, first aid, sanitation (one page each) | Used daily |
| 3 | Seed and planting calendars, local maps | Farm productivity |
| 4 | Community rules, laws, standards of measure | Governance (Vol 8 Ch 1–2) |
| 5 | Selected chapters of this book | Preservation |

### 9.8 Common printing mistakes

| Mistake | Result | Fix |
|---|---|---|
| Unequal type height | Light and dark letters | Dress type to a gauge |
| Too much ink | Filled-in letters, smear | Less ink, thinner layers |
| Too little pressure | Faint print | Add tympan packing |
| No proof | Permanent errors | Proof every forme |
| Mixed founts | Crooked lines | One size per case |
| Reversed letters in the stick | Mirror text | Practise reading upside down |
| Lead dust | Lead exposure | Wet-wipe, wash, ventilate |
| Forme larger than the press can print | Weak, patchy print | Print in halves (§9.6) |

---

## 10. Building a Community Communications System

**Month 0–1:**
1. Build the **sound alarm** (§2) and teach the code.
2. Appoint a **Keeper of Signals** and a deputy.
3. Draw a **signal map**: neighbours, hills, line of sight (§3.1).
4. Start a **signal log** (every test: date, device, range, weather).

**Month 1–6:** 5. mirror, flag or beacon links (§3); 6. a courier route (§4); 7. salvage radios, batteries, panels, wire, crystals (§5, Vol 9 Ch 3 §3); 8. teach Morse to at least four people (§6).

**Month 6–24:** 9. antennas and one radio hut on schedule (§8); 10. regenerative receiver and CW transmitter if no sets survive (§7); 11. hand-copy and woodblock-print the primer and survival cards (Vol 7 Ch 6, §9).

**Year 2 onward:** 12. press, then type (§9); 13. extend couriers and beacons, drill each season; 14. **every role has two trained people.**

### 10.1 Station checklists

**Radio hut (daily)**
- [ ] Battery voltage checked and logged
- [ ] Antenna, ground and mast inspected after wind or storm
- [ ] Scheduled listen done and logged
- [ ] Messages filed in order; copies kept
- [ ] Spare headphones, key, fuse, paper, pencil present
- [ ] Antenna disconnected if lightning is forecast

**Courier station**
- [ ] Log signed for every arrival and departure
- [ ] Water, food, feed for animals
- [ ] Waterproof pouches in stock
- [ ] Spare horse or runner on duty
- [ ] First-aid kit

**Print shop (weekly)**
- [ ] Type returned to cases and counted
- [ ] Ink sealed; oily rags in a lidded metal can
- [ ] Proof signed before each run
- [ ] Lead-handling station: wash basin, no food
- [ ] Masters and finished prints stored in a second building

**Beacon and heliograph station**
- [ ] 30 m firebreak of bare ground cleared, water present, fuel dry and covered
- [ ] Mirror clean, shutter works, signal book present
- [ ] Test notice sent before any test

**First-net checklist (added in pass 2)**
- [ ] Two stations, two trained operators each, written schedule (times, bands, backup band)
- [ ] Challenge-word list exchanged by courier (§6.6)
- [ ] Message forms printed or hand-copied; logs started
- [ ] Both ends tested on a dummy load, then antenna; a signal heard and logged both ways
- [ ] Courier receipt sent after the first radio message, to prove the loop

### 10.2 Master troubleshooting table

| Problem | Likely cause | Action |
|---|---|---|
| Neighbour does not answer mirror or flag | No line of sight, wrong time, haze | Retest on a clear day; agree times; re-aim (§3.2) |
| Courier late | Weather, injury, lost route | Second rider; waymarkers |
| Radio hears nothing | Antenna, power, band, solar disturbance | §7.4, §8.3 |
| Messages garbled by radio | Fast sending, noise | Slow down; repeat; check count |
| Fake or unverified messages | No authentication | Challenge words; courier confirmation (§6.6) |
| Printing is blotchy | Ink, pressure, height | §9.8 |
| People confuse alarm signals | Similar patterns | Change one signal; drill (§2.2) |

---

## 11. Safety Summary Card

> **Never look at the sun in a mirror, binoculars or glass.**
> **Keep antennas far from power lines; disconnect in lightning.**
> **Never transmit into no antenna or load; never touch an antenna while transmitting.**
> **Discharge capacitors through a resistor; tube supplies kill.**
> **Molten metal and water explode: keep everything dry.**
> **Lead: ventilate, wash, keep children and pregnant people away.**
> **Boiling oil: outdoors, lid and sand, never unattended.**
> **No signal fire in drought or high wind; keep a 30 m bare-ground firebreak.**
> **Do not cut or strike gas cylinders.**

**Top mistakes:** one method only; signals not written down; one person holds all skills; no receipt system; unproofed print runs; all master copies in one building.

## 12. Cross-References

Telegraph, Morse table, crystal set, tubes: **Vol 9 Ch 3**. Batteries, solar, lightning, grounds: **Vol 5 Ch 3 §9**. Paper, ink, copying, woodblock: **Vol 7 Ch 6**. Casting, steel hardening: **Vol 4 Ch 1–2**; oils and lye: **Vol 4 Ch 6**. Levers, screws, waves: **Vol 7 Ch 2**. Alarm plans, roles, trade: **Vol 8 Ch 1, 3, 4**. Horses: **Vol 2 Ch 5**. Fire safety: **Vol 1 Ch 3**; burns, shock: **Vol 1 Ch 4**. Radio troubleshooting tree: **Vol 10 Ch 4 §9**. Unified alarm code: **Vol 10 Ch 2 §30**.

---

## Revision pass 1 — log (summary)

Fixed: discharge instruction (10 kΩ resistor), letter frequency for b, lye warning, pour temperature and type-metal ranges, dummy load, frisket hinge, heliograph beam geometry. Added: horizon table, courier budget, winter power budget, Morse speed table and Koch order, message example, authentication, regen receiver connections, crystal CW transmitter with pi filter, band tables, antenna tuner, press sizing, roller recipe, beacon checklist.

## Revision pass 2 — log

**Errors fixed / aligned:**
- §2.2 alarm code now matches Vol 10 Ch 2 §30 (continuous ringing = general emergency; 3 long = fire; flood/strangers confusion warning; eight signals or fewer).
- §8.3 propagation: the old row implied 3.5–7 MHz works the same day and night; replaced with a night/day band pair and a fallback, and a two-crystal note in §7.3.
- §9.5: the "paper strip should brown without igniting" temperature test was inconsistent with typical paper behaviour; replaced with a scorch test flagged [UNVERIFIED].
- §1 heliograph range matches the realistic 10–30 km used in §3.2 and Vol 10.
- All computed values (horizon, coil turns, pi filter, dipole lengths, power budget, press advantage) re-verified by hand against their formulas; no arithmetic errors found.

**Added:** sighting-hole heliograph method; Polybius word-end and error signals; winter courier safety; VHF/UHF radio-horizon table and repeater note (§5.4); lithium-pack warning; ASCII diagrams for the regenerative receiver and Pierce oscillator; regenerative-receiver interference warning; 8-week Morse class plan; two-band night/day plan; type-case layout; starting press dimensions; roller humidity note; first-net checklist; extra troubleshooting row.

**Still open (Revision pass 3):**
- Verify against surviving sources: heliograph and beacon ranges, courier speeds, type-metal and temperature figures, roller recipe, press efficiency, ink tack test, radio-horizon factor.
- Semaphore alphabet once a verified chart exists.
- Test the regenerative receiver and Pierce oscillator values on real parts; replace ASCII with drawn diagrams; a press drawing.
- A tested Stage B power-amplifier circuit; a tested two-handheld repeater.
- Cross-check Vol 10 Ch 1 timeline placement.

*Revision pass 2 complete. Next: Revision pass 3.*
