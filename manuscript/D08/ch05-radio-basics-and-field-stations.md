# D08 Chapter 5. Radio basics and field stations

Volume D08, Communications, computing and information technology. Status: complete draft (manuscript chapter). Verification level: wavelength, antenna length, horizon, path-loss, mast-geometry, power-budget and battery arithmetic checked by script (`calc/ch05_calc.py`, output `calc/ch05_calc.out.txt`, run 2026-12-05); no radio, antenna or mast here has been built or tested for this volume; propagation, receiver sensitivity, wind loads, insolation and every constant from the library or from memory are marked [UNVERIFIED]. Not reviewed by a radio engineer, a rigger or a line worker.

Scope limit. Civil and defensive communications only: links between settlements, clinics, farms and watch posts. No jamming, no interception of other people's traffic, no content designed to mislead. Transmitting rules, licensing and frequency allocations differ by place and by time, and this chapter does not assume any regulator survives (section 11).

## 1. Purpose and when to use this chapter

Radio reaches where wire cannot be strung and works while lines are down. It is also an open channel: everyone with a receiver hears it. This chapter gives the minimum theory, the choice of equipment, the station and mast, the power budget and the operating etiquette needed to keep a radio link running with salvaged parts. It covers:

- what is realistic: salvage first, home-built continuous-wave (CW, Morse) second (section 4);
- antennas, wavelength, and the range you can expect (sections 5 and 6);
- a first test of salvaged radios and a crystal receiver (sections 7 and 8);
- putting up a mast safely (section 9);
- the power budget of a field station (section 10);
- shared-frequency etiquette, schedules and message discipline (section 11);
- faults (section 12).

It assumes D04 ch 1 (electrical safety), ch 4 (cells) and ch 8 (earthing and lightning), chapter 1 of this volume (Morse) and chapter 3 (message form, check digits and authentication).

## 2. Warnings first

1. **Mast and tower work at height can kill from the fall alone.** Do not climb a mast unless it has been inspected and you have a harness, a second person on the ground, a plan for rescue, and no wind, ice, rain or lightning. Do not climb a pole or tower you have not tested at the base. Prefer a mast that is raised and lowered from the ground (section 9). A tower over about 10 m, or any tower near power lines, is a trained rigger's job [UNVERIFIED threshold].
2. **A mast or antenna that touches a power line electrocutes everyone holding it.** Keep every mast, guy and wire antenna clear of power lines by at least 1.5 times the mast height (library source section 4.6) [UNVERIFIED]; remember that a falling wire antenna reaches further than the mast. Never raise a mast under or beside a power line. A fallen wire is live until a line worker says otherwise: stay 10 m away.
3. **Lightning.** Disconnect the antenna and ground the lead in a storm; stop work and get under cover when thunder follows the flash within 30 seconds, and wait 30 minutes after the last thunder (D04 ch 8 section 16.2). A radio mast is the tallest conductor on the site. Never transmit in a storm. A surge arrester helps with small spikes, not with a direct strike.
4. **Mains and salvaged equipment.** Treat every salvaged set as live and dangerous until proved otherwise. Disconnect everything first; discharge capacitors; do not open a mains-powered set, a power supply or any set with a vacuum-tube high-voltage supply without D04 ch 1 section 7 isolation. Tube sets run at 45 to 90 V or hundreds of volts (library source P2.9). Chapter 10 of this volume (when written) covers salvage assessment.
5. **Radio-frequency burns and eye safety.** Do not touch an antenna or a feed while the transmitter is keyed; high power at a point or a loose connector burns skin. Keep the antenna out of reach, and keep people away from a mast base while a transmitter is on [UNVERIFIED].
6. **Never transmit into a bad load.** A transmitter keyed with no antenna, or into a loose or wet connector, can destroy its output stage and burn the operator. Test first into a dummy load: a lamp or power resistor (section 7).
7. **Batteries.** Lead-acid cells produce hydrogen and burn through short circuits; fuse every battery lead and ventilate (D04 ch 4). Hand cranking, a pedal generator and a solar panel all feed a battery; connect the battery first and never run a generator unloaded (library pass 2 section P2.3).
8. **A radio is not private.** Anything said on it is heard by everyone in range. Do not send a secret, a name or a stock location in clear that you would not shout; authenticate orders by chapter 3 methods and confirm important orders by courier.
9. **Do not use spark or arc transmitters.** They produce very wide, noisy signals that spoil every receiver nearby; the library says to avoid them unless nothing else exists. This chapter does not describe one.
10. **Heavy loads and cold.** Winter lowers battery capacity and makes rope, plastic and solder joints brittle; metal sticks to bare skin below about minus 20 degrees C [UNVERIFIED]. Plan winter work for the warmest hours and keep antenna insulators clean of ice.

## 3. Prerequisites and cross-references

- D04 ch 1 (safety, Ohm's law, power), ch 4 (cells and charging), ch 5 (transformers, for the mains-to-low-voltage supply), ch 8 (earthing, lightning, clearances).
- A09 ch 1 (salvage priorities and trips: amateur, marine, aviation, CB and public-safety radios, antennas, coax, headphones, batteries and chargers are first-priority salvage) and the library's `v09-c03-electronics-computing.md` section 4.5 to 4.9 and pass 2 sections P2.3, P2.9 and P2.10.
- D10 ch 11 (electrical measurement and instrument making) for a meter and a frequency check; D07 ch 6 for the route and the road a mast crew uses.
- C03 and C04 (grid and solar-storm loss): why mains-powered links may be unavailable, and why a solar storm can disturb or silence shortwave and damage unplugged electronics (read the volume for the severity).
- This volume: chapter 3 (message form and authentication), chapter 4 (a wire line carries the same forms; antenna and line lightning rules match), chapter 6 (power, batteries and grounding for equipment), chapter 2 (a roster and a relay line of stations).
- Library source: `central-alberta-library/v09-c03-electronics-computing.md` section 4.5 to 4.9; the pass 2 addendum P2.9 and P2.10 (battery tubes, converter); and `v05-c06-communications` for the first test and message forms (cited by the library; not re-read here).

## 4. What is realistic

| Stage | What | Needs | Range |
|---|---|---|---|
| 1 | Crystal receiver (AM voice or tone-modulated Morse) | Wire, coil, capacitor, detector, headphone | Hearing only; local unless a transmitter exists |
| 2 | Salvaged transceiver on battery power | Amateur, CB, marine, aviation, public-safety sets with antennas and coax | Local to long distance, depending on band |
| 3 | Home-built CW transmitter and regenerative or tube receiver | Salvaged tubes or transistors | Tens to thousands of km on shortwave [UNVERIFIED] |
| 4 | Voice (AM, FM or SSB) | Salvaged sets | As stage 2 |

(After library source 4.5. The spark and arc transmitter in that source's table is omitted on purpose, warning 9.) **Strong recommendation:** salvage radios, antennas and coax first. A salvaged shortwave transceiver with battery power will outperform anything homemade for the first years; keep it intact, replace its capacitors and test its tubes (library P2.9). Salvage walkie-talkies, chargers and battery packs as well.

A plain crystal set cannot turn an unmodulated keyed carrier into a tone; you hear only clicks as the carrier starts and stops. To read ordinary CW you need an oscillating (regenerative) detector, a beat-frequency oscillator, or a transmitter that modulates its carrier with a tone (library source 4.5, correction).

## 5. Minimum theory: wavelength, resonance and antennas

### 5.1 Wavelength and frequency

Wavelength in metres is 299.8 / f, with f in MHz (script A). The library uses 300 / f. A half-wave dipole is about 143 / f metres long (the library rule; the true figure is a few percent below half a free-space wavelength, because of end effect [UNVERIFIED]). Script A gives:

| Frequency (MHz) | Wavelength (m) | Half-wave dipole (m), arms each half | Quarter-wave vertical (m) |
|---|---|---|---|
| 1.8 | 166.6 | 79.4 (39.7) | 39.7 |
| 3.5 | 85.7 | 40.9 (20.4) | 20.4 |
| 7.0 | 42.8 | 20.4 (10.2) | 10.2 |
| 14.0 | 21.4 | 10.2 (5.1) | 5.1 |
| 28.0 | 10.7 | 5.1 (2.6) | 2.6 |
| 50.0 | 6.0 | 2.9 (1.4) | 1.4 |
| 146.0 | 2.05 | 0.98 (0.49) | 0.49 |

**Cut the wire long and trim it** while measuring the received signal or the transmitter's reflected power; do not trust the table to the centimetre.

### 5.2 Resonance of a coil and capacitor

f (MHz) = 159.15 / sqrt(L (microhenries) x C (picofarads)). Script B: L = 240 microhenries with a 20 to 365 pF capacitor tunes 0.54 to 2.30 MHz. With 160 microhenries and a typical 100 pF antenna load the range moves to about 0.58 to 1.15 MHz. A coil of 4 microhenries needs 129 pF to resonate at 7.0 MHz. Wheeler's formula for a single-layer air coil in inches, L = r squared x n squared / (9r + 10l) microhenries, gives the first winding; **always tune a test coil on a receiver and adjust turns**, because wiring and antenna add 50 to 150 pF (library source 4.12 table, computed from the formula and not tested).

### 5.3 Which antenna

Longer and higher is better, within reason. Use a half-wave dipole of two equal wires fed in the middle by coax (or by twin wire), hung as high as safely possible and in the clear, or a quarter-wave vertical with radial wires. A 7 MHz dipole is 20.4 m long (arms of 10.2 m): easy to hang between two masts or a mast and a tree, but trees move and drop limbs. Salvage antennas, whip antennas and coax before making any (A09 ch 1).

### 5.4 Feed line, mismatch and loss

A mismatch between feed line and antenna reflects power back. Script L: standing-wave ratio (SWR) 1.5 reflects 4 percent, 2.0 11 percent, 3.0 25 percent and 5.0 44 percent, a loss of 0.18, 0.51, 1.25 and 2.55 dB. A mismatch of up to SWR 2 costs little. Feed-line loss rises with frequency: a thin coax at 146 MHz might lose about 1 dB per 10 m, so 30 m loses 3 dB or half the power (assumed values, [UNVERIFIED]; script K). Keep the feed short, especially on VHF.

## 6. Range

### 6.1 Line of sight and the radio horizon

At VHF and above, and for local links, range is set by the horizon. With heights h1 and h2 in metres, the radio horizon is about 4.12 x (sqrt(h1) + sqrt(h2)) km, with a 4/3 earth to allow for bending (script C [UNVERIFIED]; optical figures use 3.57):

| Heights (m) | Radio horizon (km) | Optical (km) |
|---|---|---|
| 2 and 2 (hand-held) | 11.7 | 10.1 |
| 10 and 2 | 18.9 | 16.3 |
| 10 and 10 | 26.1 | 22.6 |
| 15 and 15 | 31.9 | 27.7 |
| 30 and 30 | 45.1 | 39.1 |
| 60 and 60 | 63.8 | 55.3 |

Doubling the mast height buys about 40 percent more range, not twice. Hills, buildings, and forest block the path; central Alberta has long open prairie and also wooded river valleys; survey the path.

### 6.2 Free-space loss

Free-space path loss in decibels is 32.44 + 20 log10(f in MHz) + 20 log10(d in km) (script D): 105.3 dB at 146 MHz over 30 km, 111.3 dB over 60 km, 89.3 dB at 7 MHz over 100 km and 103.3 dB over 500 km. It is a floor, not a forecast. Ground, trees, hills and the ionosphere change real loss by tens of decibels.

### 6.3 What power buys

Script E (receiver floor assumed at minus 120 dBm [UNVERIFIED], free space, a dipole at both ends): 5 W at 146 MHz over 30 km arrives at minus 68 dBm, a 52 dB margin in free space; going from 5 W to 50 W adds only 10 dB. Ten times the power is 10 dB; twice the power is 3 dB. A better antenna, a higher mast and a lower noise receiver are cheaper than a bigger transmitter. Real margins are far smaller; test every link, and keep a margin of at least 20 dB against fading [UNVERIFIED].

### 6.4 Shortwave

On shortwave (roughly 3 to 30 MHz) signals reflect from the ionosphere and can cross hundreds or thousands of kilometres, with strong variation by hour, season, solar activity and storm. No propagation model is given here. In practice a community learns by logging: which band reaches which station at which hour. A lower frequency is better at night and a higher frequency by day, as a rule of thumb [UNVERIFIED]; solar storms (C04) can black out a band for hours or days. Keep a paper chart of what worked.

## 7. First test of a salvaged radio

1. Disconnect everything. Take the set out of its case on a clean, dry bench; look for burnt parts, swollen capacitors and corrosion; remove batteries.
2. Check the supply voltage and polarity on the label. Use a low-power, current-limited supply or a fused battery; start with 60 to 70 percent of the rated voltage (the same method as for a relay, library source section 4.4) and raise it slowly while watching current.
3. Connect a dummy load (a lamp or a power resistor of the right impedance) in place of the antenna before any transmission. Never key into an open connector.
4. Power on the receiver and listen: noise, a carrier, a clock or station. Check the audio and the dial.
5. Key the transmitter into the dummy load, briefly, and watch the load and the current. A transmitter that draws far more than its label, smells, or heats, is switched off at once.
6. Only then connect a tested antenna, with the transmitter at low power, and check the standing-wave ratio with a meter or a lamp indicator.
7. Log the make, the fault, the repair, the test result and the date.

(After the library source's first-test procedure in v05-c06, cited by the library at section 5.1; not re-read here.)

## 8. A crystal receiver for the receiving half of your network

A crystal set (coil, tuning capacitor, detector, headphone, long wire antenna and earth) needs no battery. It hears only a strong AM signal within tens of kilometres, more at night, so after the collapse it may hear nothing. Build it as the receiver half of your own network: a nearby transmitter with a key or microphone gives a short-range link with a wire, a coil and a diode. Coil data (library 4.12, Wheeler's formula, 5.0 cm form, 0.5 mm enamelled wire): 40 turns about 89 microhenries, 60 turns 160, 80 turns 237, 100 turns 318. To cover the old medium-wave band, 0.5 to 1.7 MHz, with a 20 to 365 pF capacitor and a 100 pF antenna you need about 40 to 60 turns; with 80 to 100 turns the top is only about 1 MHz. Tap the antenna 10 to 20 percent up the coil, or use two loosely coupled coils, for better selectivity. Test the coil with a receiver or signal; the table has not been tested.

For reading CW, add a regenerative (oscillating) detector or a beat oscillator; use the tube or transistor circuits of the library (source 5.6, with the caution to look up each tube's pin-out) and keep any salvaged tube radio intact, with its capacitors replaced (library P2.9).

## 9. Masts and antenna supports: the safe way

### 9.1 Choose the support

Use, in this order: an existing building, a tree trunk (for a wire end, not a mast); a short mast raised and lowered from the ground; a guyed mast of wood or pipe up to about 10 m; and only with trained help a tower over 10 m [UNVERIFIED]. A taller mast gives more range (section 6.1) but its hazard rises with height, and its fall zone is as long as the mast.

### 9.2 Fall zone and clearances

From script F, for masts of 6, 10, 15 and 20 m: the fall radius is the mast height; the library's 1.5 times clearance to a power line is 9, 15, 22 and 30 m; guy anchors at 0.7 times the height are 4.2, 7.0, 10.5 and 14.0 m from the base. Mark the fall zone with a rope and keep everyone else out during raising.

### 9.3 Guys and loads

Use at least three guys, 120 degrees apart, at two-thirds of the height (more for a taller mast). Script F: for a 10 m mast with anchors at 7 m and guys at two-thirds height, a horizontal load F taken by one guy causes a tension of about 1.38 F and a vertical pull of 0.95 F; 500 N of load gives 690 N tension and 476 N lift, and 1 000 N gives 1 381 N and 952 N. A wind load estimate for a 10 m mast and wire, 0.5 m2 effective area at 25 m/s wind, is about 225 N (0.5 x 1.2 x 25 squared x 1.2 x 0.5; the coefficients are assumed, [UNVERIFIED]). Use guy rope or wire rated for at least five times the working load [UNVERIFIED], anchors buried or tied to heavy posts, and tension each guy equally. Insulate guys with sections of insulator or break them with a glass or ceramic insulator every 1 to 3 m near a transmitting antenna [UNVERIFIED]; a long metal guy can resonate and burn.

### 9.4 Raising procedure

1. Choose a calm, dry day. Walk the site; look up for power lines and down for trenches and cables.
2. Lay the mast on the ground, with its foot at the base plate or a hole; fit the antenna, feed line, guys and a lightning earth lead before raising.
3. Anchor all guys. Brief the crew: one leader, signals, a rope team at each guy, and nobody under the mast.
4. Raise slowly from the ground on a gin pole or hinged base, with one team holding the guys and a second pulling the rope. Stop if anyone shouts.
5. Plumb it, tension guys equally, and fix them.
6. Connect the feed line with a drip loop, and an earth lead from the mast to a rod.
7. Log date, height, guys, load, who did what, and the date for the next inspection.

### 9.5 Inspect and lower

Inspect guys, anchors and joints after every storm, thaw and freeze. Lower the mast before an expected severe storm if it can be lowered. Do not climb a mast that can be lowered.

## 10. Power budget for a field station

### 10.1 Loads

A receiver draws about 1 W or less; a low-power transmitter draws 5 to 50 W while the key is down (library source 4.9) [UNVERIFIED]. Script G, with 1 W receive and 15 W transmit at 12 V:

| Pattern | Receive (h/day) | Transmit (h/day) | Wh/day | Ah/day at 12 V |
|---|---|---|---|---|
| Two schedules, 1 h each, 10 min transmit | 2 | 0.17 | 4.5 | 0.38 |
| Four schedules, 4 h receive, 30 min transmit | 4 | 0.5 | 11.5 | 0.96 |
| Continuous watch, 24 h, 1 h transmit | 24 | 1.0 | 39.0 | 3.25 |

A CW transmitter that sends Morse is key-down about 40 to 50 percent of the time while sending; with 45 percent on a 15 W rig the average is about 6.8 W, and with an amplifier efficiency of 50 percent the input is about 30 W for 15 W of output (script J, assumed). 5 W of output at 50 percent efficiency draws 10 W, or 0.83 A at 12 V.

### 10.2 Battery

Capacity (Ah at 12 V) = daily Wh x autonomy days / 12 V / allowed depth of discharge / cold factor. For the four-schedule pattern at 11.5 Wh/day, 50 percent depth and 0.7 for minus 20 degrees C (an assumed derating, [UNVERIFIED]; D04 ch 4 section 12 for the real cold behaviour): 3 days 8.2 Ah, 5 days 13.7 Ah, 7 days 19.2 Ah (script H). At 20 degrees C the same figures are 5.8, 9.6 and 13.4 Ah. A salvaged battery is probably worth more than the figure: use it.

### 10.3 Panel and crank

Panel watts = daily Wh / (peak sun hours x 0.7). With assumed central Alberta values of about 1.0 peak sun hours in December, 2.5 in March and October and 5.5 in June [UNVERIFIED], a 11.5 Wh/day station needs about 16 W in December, 6.6 W in spring and autumn and 3.0 W in June (script I). Size for December. A hand crank yields 20 to 50 W for a short time (library P2.3): 14 to 34 minutes a day for 11.5 Wh at 50 to 20 W, which is tiring; a pedal generator gives about 75 to 100 W for an hour for a fit adult (library P2.3 [UNVERIFIED]). Use human power to keep the hut alive when panels fail, not for routine supply. The converter that raises 12 V to 90 V for a battery-tube set is a hazard of its own (library P2.10): high voltage from a battery is still lethal.

### 10.4 Conservation

Receive on a schedule rather than continuously; lower the volume; switch off dial lamps; keep transmissions short and use the check-digit forms of chapter 3 so that a repeat is rare. A battery hut that has been silent a month has probably lost its antenna or a battery: check the earth and antenna before blaming the tubes (library P2.9).

## 11. Operating: shared frequencies, schedules and etiquette

1. **Listen before you send.** Another station may already be on the frequency. If it is, wait or move. The channel is shared.
2. **Schedule.** Agree times of day and a frequency list in advance (for example, 10:00 and 18:00 local, library 4.9). A schedule saves power and settles who is listening.
3. **Identify.** Use the station call sign from the chapter 2 station sheet at the start and end of each exchange and every 10 minutes [UNVERIFIED].
4. **Priority.** Danger and medical first, then harvest, trade and travel, then personal (chapter 3 form, priority D, T, N). A station that has priority traffic may break in; others stop.
5. **Keep it short.** Use plain words, numbers with check digits, and a read-back (chapter 3). Repeat key numbers twice.
6. **Use the lowest power that works.** It leaves room for others and saves battery. 10 dB less power in a quiet band is rarely missed.
7. **Do not interfere deliberately.** No jamming, no deliberate disruption of other stations, no false callsigns, no interception for harm. If your link spoils another's, change frequency and apologise by courier.
8. **Narrow signals share better.** A CW signal at 12 words per minute occupies about 30 Hz (script M, rule of thumb [UNVERIFIED]); a 500 Hz filter can separate several stations. Voice takes about 3 kHz.
9. **Authenticate.** Radio is open: false orders are the main danger. Use challenge words and confirmation by courier for any order that moves people, food or tools (chapter 3 section 7, which also states that the simple keyed methods are weak).
10. **Law and licences.** Where a regulator exists, follow it. This chapter does not assume one does, and it makes no claim about which frequencies are free [UNVERIFIED]. In either case the rules of etiquette above apply.
11. **Log.** Time, frequency, station, message numbers, signal report and faults, in the chapter 3 log.
12. **Drills.** Practise the storm drill (lower and ground the antenna), the power-out drill (hand crank to run the hut), and the loss-of-schedule drill (listen on the fallback frequency every hour).

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Nothing heard | Antenna or feed line broken; battery flat; set faulty; wrong band for the hour | Check antenna, feed, battery and earth first; try another band; test with a known set |
| Strong noise, weak signal | Poor antenna, local interference, poor earth | Raise or lengthen the antenna; move away from wires and engines; improve earth |
| Set draws too much current or smells | Fault; shorted capacitor; failed output stage | Switch off at once; disconnect; check polarity and fuses |
| Transmitter output low or hot | Bad load; high SWR; loose connector | Test with the dummy load; check the feed and the antenna length |
| Reports "weak" or "distorted" | Low battery voltage; over-driven audio; antenna too short | Test the battery under load; reduce drive; lengthen the antenna |
| Link works at night, not by day (or the reverse) | Propagation changes with the hour | Move to another band; log the pattern |
| Link lost after a storm | Mast, guys or antenna damaged; lightning damage | Inspect from the ground; lower the mast; replace parts |
| Link lost in winter | Ice on antenna; battery cold; frost heave at the earth | De-ice from the ground; warm the battery; re-check the earth |
| No answer at the schedule | Other station absent, battery flat, wrong time | Wait; use the fallback; send a courier |
| Unknown station on the frequency | Another user | Do not answer with a name or a place; authenticate; log |
| An order that does not authenticate | False sender or error | Chapter 3 section 7; confirm by courier |

## 13. Quick-reference table

| Item | Value | Basis |
|---|---|---|
| Wavelength | 299.8 / f (MHz) metres | Script A |
| Half-wave dipole | 143 / f (MHz) metres: 20.4 m at 7 MHz; 0.98 m at 146 MHz | Script A |
| Resonance | f (MHz) = 159.15 / sqrt(L microhenry x C pF) | Library 4.6; script B |
| Radio horizon | 4.12 x (sqrt h1 + sqrt h2) km: 26 km for 10 m and 10 m | Script C [UNVERIFIED] |
| Free-space loss | 32.44 + 20 log f + 20 log d (dB) | Script D |
| Power | 10 times is 10 dB; 2 times is 3 dB | Script E |
| SWR | 2.0 reflects 11 percent (0.51 dB) | Script L |
| Mast clearance to power line | at least 1.5 times mast height | Library; [UNVERIFIED] |
| Guy tension, 10 m mast, 500 N | about 690 N | Script F |
| Station budget, four schedules | 11.5 Wh/day; 0.96 Ah/day at 12 V | Script G |
| Battery, 5 days, minus 20 C | about 13.7 Ah at 12 V, 50 percent depth | Script H [UNVERIFIED] |
| Panel for 11.5 Wh/day | 16 W in December; 3 W in June | Script I [UNVERIFIED] |
| Storm | disconnect and ground; 30/30 rule | D04 ch 8 |
| Never | key into no load; raise a mast near power; climb alone; transmit in a storm; send a secret in clear | Section 2 |

## 14. Figure list (for the illustrator)

- D08-F32: half-wave dipole with dimensions at 7 MHz, feed in the middle, coax and drip loop.
- D08-F33: radio horizon for two masts, with the 4/3 earth curve.
- D08-F34: a guyed 10 m mast: base, three guys at 120 degrees, anchors at 7 m, fall zone circle and the 1.5 times clearance circle.
- D08-F35: raising sequence for a hinged mast, four panels.
- D08-F36: crystal receiver wiring: antenna, coil with tap, variable capacitor, detector, headphone, earth.
- D08-F37: dummy load test set-up: transmitter, lamp or resistor, meter.
- D08-F38: station power block diagram: panel, fuse, battery, receiver and transmitter, hand crank, earth.
- D08-F39: schedule card and log sheet layout.

## 15. Sources, verification notes and unchecked items

Sources used (no external lookups were made for this chapter):

- [B1] `central-alberta-library/v09-c03-electronics-computing.md` sections 4.5 to 4.9, 4.12 and 5.6 (realistic stages, antennas, crystal set, network design, coil table, tube receiver); pass 2 addendum P2.3 (human power for the radio hut) and P2.9 to P2.10 (battery-tube set, 12 V to 90 V converter); pass 5 (cold start, station log). Used as an unchecked design source.
- [B2] `central-alberta-library/v05-c06-communications` (first-test procedure, antennas and message forms), named by the library; not re-read for this chapter.
- [D1] D04 ch 1, 4, 5 and 8; D08 ch 1, 3 and 4; A09 ch 1.

Checked by script (`calc/ch05_calc.py`, run 2026-12-05): wavelength and dipole table; tuned-circuit frequencies; radio horizon; free-space loss; power and link margin; mast fall-zone and guy geometry and the wind-load estimate; power budgets, battery and panel sizing; SWR losses; Morse bandwidth rule; thunder distance. The arithmetic is checked; the physical assumptions are not.

[UNVERIFIED] list (for X18): 299.8 and the 143 / f dipole rule; the 4/3 earth factor and 4.12 and 3.57 constants; the minus 120 dBm receiver floor and 20 dB margin; coax loss figures; the wind load and its coefficients; the five times guy safety factor; the 10 m tower threshold; the RF burn distance; the 1.5 times clearance (carried from the library); the 15 W and 1 W loads and the 50 percent amplifier efficiency; the 0.7 cold factor and 0.7 system factor; the peak-sun-hour values for central Alberta; crank and pedal outputs; the 2.4 x WPM bandwidth rule; the 10 minute identification interval; day and night band behaviour.

Not checked: any physical radio, antenna, mast or battery; real receiver sensitivity; real propagation; any regulation or frequency allocation; any structural load rating. A radio engineer, a rigger or line worker, and an operator who has run a link should review sections 2, 6, 9 and 11 before a station is raised.

Chapter status: complete draft, written 2026-12-05. Not specialist-reviewed.
