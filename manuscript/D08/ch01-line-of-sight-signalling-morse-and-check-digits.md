# D08 Chapter 1. Line-of-sight signalling: range, mirrors, flags, Morse and check digits

Volume D08, Communications, computing and information technology. Status: DONE (manuscript chapter). Verification level: calculation-checked by script; no field test of any signalling method has been done; constants marked [UNVERIFIED] have not been read from a primary source. Folds in `development/D08/D08-ch1-20261204T090000Z-line-of-sight-signalling-morse-timing-and-check-digits.md` in full, with additions (mirror aiming geometry, station count, worked message timings, warnings, quick-reference tables).

## 1. Purpose and when to use this chapter

The first communications problem after the loss of electricity and the telephone network is to carry a short, correct message a few kilometres to a few tens of kilometres. Use this chapter to:

- compute how far apart two signalling stations can stand and how high each must be;
- build, aim and use a mirror (heliograph) and know how wide its beam is;
- send and time a Morse message by light, flag or sound;
- estimate the delay and capacity of a relay line of several stations;
- add a check to a number or a grid of marks copied by hand, so that a copying error is found before it is acted on.

Radio, wire telegraph and computing are later chapters (ch 4, 5, 9). Sound and beacons, and running a relay line day to day, are in ch 2. Records and authentication are in ch 3.

## 2. Warnings first

1. **Never look at the Sun, or at a bright mirror reflection of it, through a sight, along a beam or at a mirror face.** Sight by shadow or by a target on a rod, not by eye along the beam. Permanent eye damage can result from looking at the Sun directly.
2. **A sunlit mirror dazzles.** Never aim a mirror at aircraft, a moving vehicle, a boat helm, an animal handler, or any person's face. Aim only at the receiving station, and stop when the receiver has acknowledged. No verified safe-exposure threshold is given here; treat repeated or long beams at a close target as harmful.
3. **Signal fires are an ignition source.** Light them only on bare ground or gravel, with a cleared firebreak at least 3 m wide [UNVERIFIED as a sufficient width for dry prairie grass], water or sand to hand and a person who stays until the fire is out. Do not light a signal fire in a dry, windy spell or under or near standing timber. See A01 for fire safety.
4. **High sites kill.** Tower, roof, hill and tree stations bring falls and lightning. No signalling post is worth a fall: build a rail or use a rope, never stand on a loose ladder alone, come down at the first thunder. Never stand on a hilltop or tower in a thunderstorm. Count seconds from flash to bang; under 30 s [UNVERIFIED rule of thumb] means come down now.
5. **Glass cuts.** Mirror edges are sharp: file or wrap them. Wear gloves when cutting or breaking glass.
6. **Cold.** Standing still at a signal post in winter causes cold injury (A01 ch 7 and ch 8 for first aid). Relieve the watch every hour or less in hard frost, and keep the signaller's hands warm enough to work.
7. **A signal does not command.** A message that cannot be checked must never be the only reason to start a dangerous act (open a sluice, evacuate a building, send a team out in a storm). Read it back first (section 12). Where lives depend, send two independent messages by different routes.

## 3. Prerequisites

Arithmetic and square roots (a table below means none is needed), small-angle measurement by ruler (A04, A07 ch 2 and ch 4), a clock or pulse counting for timing (section 8 gives a pendulum). Chapter 1 of D10 (laboratory safety) is not needed here; D05 ch 1 is useful for mounts.

## 4. Materials and units

Units used: metre (m), kilometre (km), second (s), degree (deg), watt (W), watt per square metre (W/m2), words per minute (WPM). A "unit" in Morse timing is one dot length.

- Mirror: a flat, rigid glass mirror 80 to 130 mm across (bathroom or vehicle mirror), a polished tin or steel lid, or polished sheet metal. Glass reflects more but breaks; polished metal is rugged and duller. Reflectance of 0.85 is assumed in Table 7.1 [UNVERIFIED for any given surface].
- Sighting parts: two small pieces of wood or metal, a thin rod, a cross of two thin lines or hairs, a small hole or notch; a stand or a steady hand.
- Flags: cloth or board with strongly contrasting tones; a drum, bell or horn for sound.
- Pencil, paper, ruled grid paper; a string and weight for a pendulum.
- Optional: spotting scope or binoculars (A04, D10 ch 6 for how to make a lens), a stopwatch.

## 5. Condition tiers

- **Standard** (supplies work): a purpose-made signal mirror or lamp, spotting scope, stopwatch. This chapter then checks ranges and timings.
- **Resource-constrained**: scrap mirror, hand-made sight, flags, pendulum timing, grid paper.
- **Emergency**: one sender, one receiver, a hand mirror aimed by the shadow-spot method (section 11), short messages only, each sent twice.
- **Last resort**: a person on a high point waving a large dark cloth against sky or snow on a pre-agreed pattern (count of waves) meaning "yes", "no" or "come". It carries one bit at a time. Make no other claim for it.

## 6. How far: horizon, station height and spacing

### 6.1 Principles and formulas

Light travels in straight lines, but the Earth curves away from them. For eye height h above level ground or water, with Earth radius R = 6371 km [UNVERIFIED against a primary source this run], the geometric horizon distance is

d = sqrt(2Rh + h^2), which for h in metres and d in km is about 3.57 sqrt(h).

Two stations at heights h1 and h2 can see each other over smooth ground out to d1 + d2.

The air bends light slightly toward the ground. A common treatment uses an effective radius R/(1 - k) with k about 0.13 for visible light, raising ranges about 7 percent. Published values of k differ and the true value varies with weather [UNVERIFIED], so **plan with the geometric range and treat the refracted value as a possible bonus.**

Once stations are less than about 15 km apart, the practical limit is nearly always terrain, haze and trees, not curvature (Table 6.2 shows curvature needs only a few metres of height at that spacing).

For two equal stations spaced S apart, the height needed only to clear the curve is h = (S/2)^2 / (2R). The mid-span bulge of the ground between two points S apart is S^2 / (8R).

### 6.2 Worked examples (script `calc/D08_signalling_calc.py`)

- Example 1. Eye at 2 m: d = sqrt(2 x 6 371 000 x 2 + 4) m = 5 048 m = 5.05 km.
- Example 2. Observer at 2 m, signaller on a 10 m tower: 5.05 + 11.29 = 16.34 km (geometric, level ground).
- Example 3. Spacing S = 12 km between equal towers: h = 6000^2 / 12 742 000 = 2.83 m. A 5 m tower at each end leaves 2.2 m spare for the curve. It will not clear a hill or forest.
- Example 4. Spacing 30 km: bulge = 900 000 000 / 50 968 000 = 17.7 m. Stations must be high or on hilltops.
- Example 5 (added; `calc/D08_ch01_extra.py`). Two hilltop stations at 30 m and 60 m above the level plain between them: 19.55 + 27.65 = 47.2 km geometric.
- Example 6 (added). A 60 km line at 12 km spacing needs 5 hops and so 6 stations (ceiling of 60/12, plus one).

Table 6.1. Horizon distance (R = 6371 km; refracted uses assumed k = 0.13)

| Height h (m) | Geometric horizon (km) | Refracted, assumed (km) |
|---|---|---|
| 2 | 5.05 | 5.41 |
| 5 | 7.98 | 8.56 |
| 10 | 11.29 | 12.10 |
| 20 | 15.96 | 17.11 |
| 50 | 25.24 | 27.06 |
| 100 | 35.70 | 38.27 |
| 300 | 61.83 | 66.29 |

Table 6.2. Equal-height stations at spacing S (height only to clear the curve, not terrain)

| Spacing S (km) | Needed h geometric (m) | Needed h refracted (m) | Mid-span bulge (m) |
|---|---|---|---|
| 10 | 1.96 | 1.71 | 1.96 |
| 12 | 2.83 | 2.46 | 2.83 |
| 15 | 4.41 | 3.84 | 4.41 |
| 30 | 17.66 | 15.36 | 17.66 |

Historical note, from search excerpts read on 2026-12-04, not relied on: the French optical telegraph network from the 1790s formed a star of over 5000 km linking 29 cities through 550 stations [S3]. One weak source gives station spacing of 10 to 15 km [UNVERIFIED].

## 7. Mirror signalling (heliograph)

### 7.1 Formulas

- Beam diameter at distance D: w = m + D tan(0.533 deg), where m is the mirror width. tan(0.533 deg) = 0.00930, so the beam grows about 9.30 m per km. The Sun's angular size (0.53 deg, assumed standard [UNVERIFIED]) sets the narrowest beam a flat mirror can make.
- Turning the mirror by an angle theta moves the reflected beam by 2 theta.
- Reflected power upper bound P = E A rho, with E = 1000 W/m2 (assumed bright-Sun irradiance [UNVERIFIED]), A = pi (m/2)^2 and rho = 0.85. This holds only while the mirror faces the Sun and is an upper limit. Mean beam irradiance is P divided by the beam area pi w^2/4.

### 7.2 Worked example and table

A 5 inch (127 mm) mirror: A = pi x 0.0635^2 = 0.01267 m2; P = 1000 x 0.01267 x 0.85 = 10.8 W. At D = 10 km: w = 0.127 + 9.303 x 10 = 93.2 m; beam area pi x 46.6^2 = 6 820 m2; mean irradiance 10.8 / 6 820 = 1.58 mW/m2.

Table 7.1 (script output)

| D (km) | Beam diameter (m) | Mean irradiance (mW/m2) |
|---|---|---|
| 5 | 46.6 | 6.30 |
| 10 | 93.2 | 1.58 |
| 25 | 232.7 | 0.253 |
| 50 | 465.3 | 0.063 |

Irradiance falls with the square of distance (a quarter per doubling). Whether a receiver can see a given irradiance depends on background brightness; no verified threshold is given. Historical heliographs with 3 to 10 inch mirrors are reported in use from the 1870s to the 1960s [S4, excerpt only]; their reported ranges are not used here.

### 7.3 Aiming geometry

The mirror normal must point halfway between the direction to the Sun and the direction to the receiver (the angle of incidence equals the angle of reflection). Worked example (script, added): Sun at azimuth 180 deg (south), elevation 30 deg; receiver due east (azimuth 90 deg) on the horizon. The mirror normal must be set to azimuth 130.9 deg, elevation 20.7 deg. In practice nobody computes this in the field: use the sight (section 11) and watch the receiver. The computation is useful for planning a fixed station and for understanding why a mirror cannot signal to a station that lies close to the Sun's direction (the mirror would have to face the receiver nearly edge-on to it) or in the direction opposite the Sun when the Sun is low (the mirror would face nearly into the Sun; use a second mirror to relay the beam).

The Sun's width (0.53 deg) is the aiming tolerance. A sight rod 0.5 m long carrying a 2 mm target subtends 0.229 deg, a little less than the Sun's half-width of 0.267 deg, so a sighted mirror is accurate enough. A mirror turn of 0.1 deg moves the beam 0.2 deg, which is 34.9 m at 10 km, so a hand tremor of 0.1 deg is acceptable at that distance.

Because the beam is about 90 m wide at 10 km, the receiver does not need to be exactly on the beam axis. The receiver must be in the beam for the whole of the flash, so a steady mirror matters more than a precisely aimed one.

## 8. Morse timing, flags and sound

International Morse timing: dot = 1 unit, dash = 3 units, gap inside a letter = 1, gap between letters = 3, gap between words = 7 [S1, S2]. Speed is defined by the standard word PARIS followed by a word gap = 50 units; the script confirms PARIS is 43 units alone and 50 with its closing gap. Unit length in seconds = 1.2 / WPM.

Table 8.1. Dot and dash lengths

| WPM | Dot (ms) | Dash (ms) |
|---|---|---|
| 5 | 240 | 720 |
| 10 | 120 | 360 |
| 15 | 80 | 240 |
| 20 | 60 | 180 |

Worked example 7. "SEND WATER PUMP PARTS TO NORTH CAMP" (35 characters including spaces) is 299 units (8.5 units per character). At 10 WPM: 299 x 0.12 = 35.9 s; at 5 WPM: 71.8 s. Added examples (script): SOS is 27 units (6.5 s at 5 WPM); "BRIDGE OUT AT 4 7 1 9 3 6" is 227 units (54.5 s at 5 WPM); the bare number group 471936 is 97 units (23.3 s at 5 WPM). Digits are long in Morse (each digit is 5 signs): this is why numbers cost more time than words and why a check digit adds about 17 percent on a five-digit group (97 units for 471936 against 83 for 47193, letter gaps included).

Beginners should start at 5 WPM or slower and keep spacing even. **Uneven spacing causes more errors than slowness.** Use short plain words and agreed abbreviations.

Light: the sender opens and shuts a shutter (a hand over the mirror, a hinged lid) for dot and dash, or turns the mirror on and off the receiver. Flags and sound: dot and dash as short and long motions or notes. Flags need a dark-on-bright background and a side view; end-on flags cannot be read.

Timing without a clock. A pendulum of length L has period T with T^2 = 4 pi^2 L / g (small swings, g = 9.81 m/s2). L = 0.994 m gives T = 2.00 s per full swing; L = 0.2485 m gives 1.00 s. One slow unit can be one half-swing of the 0.994 m pendulum (1 s, equal to 1.2 WPM, only useful for first practice). Shorter units need counting aloud. [Own derivation, not tested.]

## 9. Making a hand-copied message checkable

### 9.1 Number groups with a check digit

Use a weighted sum modulo 11. For digits d1, d2, ..., dn, the check is c = (1 d1 + 2 d2 + ... + n dn) mod 11, written after the number, with c = 10 written as "X". To verify, recompute and compare.

Worked example 8: 47193: 4 + 14 + 3 + 36 + 15 = 72; 72 mod 11 = 6; send 471936. Further examples (script): 20817 gets check X (65 mod 11 = 10); 5519 gets X (54 mod 11 = 10). A receiver who writes 41793 (the 7 and 1 swapped) computes 1 not 6 and detects the error; one who writes 47183 computes 2 and detects it.

Script tests. For every 4-digit message (10 000 messages, of which 909 end in X), all 360 000 single-digit substitutions and all 27 000 adjacent swaps of unlike digits were detected, none missed. The reason is that 11 is prime and the weights 1 to n are non-zero modulo 11. **A plain digit sum modulo 10 detects single-digit errors but missed all 27 000 adjacent swaps in the same test; do not use it where order matters.**

Limits: the check does not detect all double errors or non-adjacent swaps, and it detects but cannot correct. It works for numbers of up to 10 digits for the weights 1 to n used here; for longer numbers split into groups of 10 or fewer, each with its own check.

### 9.2 Grid parity for patterns (flags, lamps, marks on paper)

Write a message as a 5 x 5 grid of 0 and 1 (25 data bits). After each row write a parity mark (1 if the row has an odd number of 1s, otherwise 0); under each column do the same. The ten extra marks are an overhead of 40 percent. A single wrong cell is at the crossing of the one row and one column that fail, so it can be found and corrected; in 5000 random trials it was located exactly every time. No two-cell error went undetected in the exhaustive test of all 300 two-cell patterns. Four wrong cells at the corners of a rectangle escape. Anything beyond a single error should be re-sent.

### 9.3 Procedure for a relay station

Receive, write down, read back to the sender by an agreed sign, check the check digit, and forward only after the check passes. Keep a log (section 14).

## 10. Relay lines: delay and capacity

For N stations each taking t_hop seconds to see, copy and re-send a sign, the first sign arrives after T = N t_hop. A message of K signs, sent one every t_sign seconds, arrives after T_total = N t_hop + (K - 1) t_sign.

Worked example 9 (assumed values, not measured): N = 30 stations at 12 km spacing (360 km), t_hop = 30 s, t_sign = 20 s, K = 100: 900 + 1 980 = 2 880 s = 48 minutes. The rate for M distinguishable signs at one per t_sign seconds is log2(M) / t_sign bit/s: with 20 s per sign, M = 2, 8, 16, 64 give 0.05, 0.15, 0.2 and 0.3 bit/s. The delay is dominated by the number of stations and human handling time, not by the speed of light. Stations in line also need a shared daily schedule and a rule for what to do when a link fails (ch 2).

## 11. Tools and how to make them

1. **Sighted mirror.** Mount the mirror on a post with two pivots (up-down and left-right) made from nails or wooden pegs. Fix a sight rod 0.5 m long beside it, with a 2 mm target at the far end and a cross-wire or notch at the near end. Check by sighting a distant mark. Substitutions: tin lid or sheet metal for glass; a sliver of pencil lead or thin wire for a hair cross.
2. **Shadow-spot aiming (no sight).** Hold the mirror; the bright spot it casts on a hand or card held close is the beam. Move the spot to the receiver's position along the line from the mirror to the receiver, and watch the receiver's response. This is the emergency method; its accuracy is limited and unmeasured [UNVERIFIED].
3. **Shutter.** A small board hinged on a post, worked by a string; one hand holds the mirror, another the shutter.
4. **Flags.** Two cloths 0.5 to 1 m across, dark on light backgrounds and the reverse, on sticks.
5. **Pendulum timer.** String, weight, ruler (section 8).

## 12. Steps (procedure)

1. Choose station sites from Tables 6.1 and 6.2. Walk the line and confirm each pair sees the other, in daylight, with a mark and a flag.
2. Record site coordinates or bearings for each pair on paper (A07 ch 5 for surveying).
3. Agree codes on paper and copy them to every station: alphabet (Morse), start signal, end signal, "repeat", "error", "received".
4. Agree a schedule of fixed times and what to do in poor weather.
5. Compose the message in plain numbers and short words. Add check digits to numbers (section 9).
6. Send at 5 WPM or slower for new operators. The receiver reads back by an agreed sign.
7. Log each message on the form in section 14. Keep logs.

## 13. Inspection, failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Receiver sees nothing | No line of sight, haze, aim off, cloud on the Sun | Check the line with a flag; reposition; use another time of day |
| Flash seen but unreadable | Sender too fast, uneven spacing, mirror shaking | Slow to 5 WPM; steady the mirror; practise spacing |
| Check digit fails | Copying error | Ask for the group to be repeated |
| Beam seems to wander | Loose mirror mount | Tighten; shim |
| Station silent | Operator ill, weather | The next station sends a rider or relays by another route (ch 2, D07) |
| Same message differs at the two ends | Relay copying error | Compare logs; re-send with check digits |
| Mirror glare on a nearby person | Aim not confined to the receiver | Stop; screen the beam |

Inspection before use: send a test word both ways in daylight; check that the log shows the same message at both ends.

## 14. Writable batch sheet (print and copy)

Message log: date; time; from; to; message number; text (with check digits); check digit OK (Y/N); repeated (Y/N); sent at; received by (initials).

Station sheet: station name; height of site above ground (m); bearing to each neighbour (deg); distance (km); line of sight tested (date, by whom); code table version.

## 15. Maintenance

Clean the mirror with a soft cloth and water only. Check pivots, check flags for fading and tears, refresh the code-table copy each month, and replace a cracked mirror at once.

## 16. Resource use and environmental limits

Light signals need daylight and clear air. Haze, rain, snow or fog may stop them. A low Sun changes the aiming geometry (section 7.3). A mirror is useless at night or under thick cloud. Sound carries a shorter distance than light and depends on wind (not quantified here). No fuel or electricity is needed. A signal fire consumes wood (A01) and needs a guard. In central Alberta winter the Sun stays low, so mirror use is short; the clear cold air can improve visibility, but heat shimmer and ice fog can both defeat it.

## 17. Risks and specialist review

See section 2. Specialist review needed: optics (reflectance, beam spread), a signals or surveying practitioner, a safety review of fire signals, and human-factors testing of error rates and training.

## 18. Quick-reference card (cut out)

| Item | Rule |
|---|---|
| Horizon | d (km) = 3.57 sqrt(h in m) |
| Two stations | d = d1 + d2 |
| Equal stations, spacing S km | h (m) = 0.0196 S^2 (gives 1.96 m at 10 km; S in km) |
| Mid-span bulge | 0.0196 S^2 m, S in km |
| Mirror beam | width (m) = mirror + 9.3 x D(km) |
| Morse | dot 1, dash 3, in-letter 1, letter 3, word 7; unit (s) = 1.2 / WPM |
| Check digit | c = sum(i x d_i) mod 11, X for 10 |
| Relay | T = N t_hop + (K - 1) t_sign |
| Never | look at the Sun in a mirror; light fires on dry grass; climb in storms |

(The coefficient is 1000 / (8 x 6371) = 0.01962 m per km squared; at S = 10 km the formula gives 1.96 m and at 30 km 17.66 m, matching Table 6.2.)

## 19. Cross-references

A01 (fire safety, signal fires, cold injury, being found); A04 (angles by ruler, polished metal and glass, cordage); A05 ch 12 (couriers and messages at operating level); A07 ch 2 and ch 4 (arithmetic, units), ch 5 (surveying), ch 12 (records); A08 (rules on who may send what); D04 (electric alternatives, ch 4 of this volume); D05 ch 1 (dimension control for mounts); D07 (relay riders, route cards); D10 ch 6 (lenses, for a spotting scope); C03 and C04 (why electric links may be unavailable); C13 (restart order: communications are a shared reserve); D08 ch 2 (sound, beacons, running a line), ch 3 (codes, records), ch 12 (pocket digest).

## 20. Figure list (for the illustrator)

- D08-F01 (exists in development): horizon distance against height, two curves (geometric and refracted), from Table 6.1.
- D08-F02: sketch of the curve between two stations, showing the earth bulge, station heights and sight line (labelled S, h, bulge).
- D08-F03: sighted heliograph on a post: mirror with two pivots, sight rod, target, near notch, shutter and string, with dimensions (rod 0.5 m, target 2 mm).
- D08-F04: mirror geometry: Sun ray, receiver direction and the normal midway between them, with angle labels.
- D08-F05: Morse chart: letters and digits with dot and dash drawn as bars on the 1 and 3 scale, with gap lengths.
- D08-F06: grid parity example: 5 x 5 grid with row and column parity, one cell flagged at the failing crossing.
- D08-F07: relay line plan: stations in a row, timeline of a message through them.

## 21. Verification notes and sources

- [S1] morsecode.world, "Morse Code Timing" (search excerpt: PARIS = 50 units), seen 2026-12-04, excerpt only.
- [S2] morsecoder.us, "Morse Code Timing and WPM Guide" (excerpt: PARIS = 50 units, dot ms = 1200/WPM), seen 2026-12-04, excerpt only. S1 and S2 agree.
- [S3] Fondation La main a la pate, "The Chappe Telegraph and Long-distance Communication" (excerpt: over 5000 km, 29 cities, 550 stations), seen 2026-12-04, excerpt only.
- [S4] Flickr signal mirror and heliograph pages (excerpts: use 1870s to 1960s, mirror sizes 3, 5, 8, 10 in), seen 2026-12-04. Collector pages; weak.
- Horizon formula: geometry (Pythagoras on a tangent line); coefficient 3.57 reproduced by script.
- [UNVERIFIED] Earth radius 6371 km, Sun angular size 0.533 deg, refraction coefficient 0.13, solar irradiance 1000 W/m2, reflectance 0.85, firebreak width, 30 s lightning rule, shadow-spot accuracy, pendulum accuracy.
- Checked this run: all tables regenerated from `calc/D08_signalling_calc.py` (output `calc/D08_signalling_calc.out.txt`); added examples from `calc/D08_ch01_extra.py` (output `calc/D08_ch01_extra.out.txt`); check-digit and parity claims by exhaustive or randomised test in the first script.
- Not checked: primary sources for constants, any field test, optics specialist review, human-factors error rates, legal rules on signalling, print proof, second-person re-run.
