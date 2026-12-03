# D08 Ch1 — Signalling without electricity: line-of-sight range, mirror beams, Morse timing and error-checked paper messages

Additive draft, UTC 2026-12-04. Volume D08 (working title "Communications, computing and information technology"; Collection D scope unreconciled, see registers/MASTER-DEVELOPMENT-REGISTER.md). Status: DRAFT. Arithmetic by script (review/calc/D08_signalling_calc.py, output D08_signalling_calc.out.txt); the check-digit and parity claims were tested exhaustively or by 5,000 random trials in that script. No field test of any signalling method here has been done; nothing is validated. Sources and verification levels in section 19.
Scope: the first communications problem after infrastructure loss is carrying a short, correct message a few kilometres to tens of kilometres with no electricity. This chapter covers how far you can see (and so how to space stations), a mirror (heliograph) and what its beam does, how long a Morse message takes at a given speed, how a relay line's delay and capacity are estimated, and how to put a check on a message copied by hand. Radio, wire telegraphy and computing are later chapters (section 18). No weapon content.
Cross-references: A07 Ch1A (length and angle measurement, shared standards); A01 (fire safety, signal fires); A04 field-measurement increments (measuring angles and small lengths); development/CERAMICS-001 and METALLURGY-003 (glass, polished metal, copper); D05 Ch1 (dimensional control for mounts); C03 and C04 (grid and solar-storm loss: why electric links may be unavailable); C13 Ch1 (restart order; communications are a shared reserve).

## 1. Purpose
Let a reader (a) compute how far apart two signalling stations can stand and how high each must be, (b) build and aim a mirror signal and know what beam width to expect, (c) send and time a Morse message by light, flag or sound, (d) estimate delay and capacity of a relay line, and (e) add a simple check so a hand-copied number or grid of marks can be tested for error.

## 2. Principles
1. Light travels in straight lines, but the Earth curves away from them. For eye height h above level ground or water the geometric horizon distance is d = √(2Rh + h²) with R = 6371 km; for h in metres and d in km this is d ≈ 3.57·√h. Two stations of heights h1 and h2 can see each other (over smooth ground) out to d1 + d2.
2. The atmosphere bends light slightly towards the ground. Treat this as a larger effective radius R_eff = R/(1 − k). The coefficient k ≈ 0.13 is an assumed typical value for visible light (published figures differ; UNVERIFIED here); it raises ranges about 7%. Because k varies with weather, do not rely on it: use the geometric range for planning and treat the refracted value as a possible bonus.
3. The practical limit is almost always terrain, haze and sight lines, not curvature, once stations are under about 15 km apart (Table 6.2 shows curvature needs only a few metres of height at that spacing).
4. A mirror reflecting the Sun makes a beam no narrower than the Sun's own angular size, about 0.53° across (assumed standard value). At D km the beam is at least about 9.3·D metres wide. So a mirror does not need to be pointed precisely, but it must be pointed.
5. Information in a signal is limited by how many distinguishable signs there are and how often one can be sent: rate = log₂(M) / t_sign bits per second for M signs at one per t_sign seconds.
6. Errors in copying are the main failure of any hand relay. A check digit costs one extra character and catches the commonest errors (section 9).

## 3. Prerequisites
Arithmetic, square roots (a table is given so none is needed), angle-by-ruler (A04: angle ≈ opposite/adjacent for small angles). Clock or pulse counting for timing (section 8 gives a pendulum method).

## 4. Materials
- Mirror: a flat, rigid glass mirror 80 to 130 mm across (a bathroom or vehicle mirror), a polished tin or steel lid, or a polished sheet of any metal. Glass mirrors reflect more but break; polished metal is rugged but dull. Reflectance of 85% is assumed in Table 7.1 (UNVERIFIED for any particular surface).
- Sighting parts: two small pieces of wood or metal, a thin rod, a cross made from two thin lines or hairs, a small hole or notch; a stand or a person's steady hand.
- Cloth or board flags with strongly contrasting colours or tones (see section 11); a drum, bell or horn for sound.
- Pencil and paper, ruled grid paper or a ruled grid drawn by hand; a pendulum (string and weight) for timing.

## 5. Condition tiers
- **Standard** (supplies work): purpose-made signal mirror or lamp, spotting scope or binoculars, stopwatch. This chapter then checks ranges and timings.
- **Resource-constrained**: scrap mirror, hand-made sight, flags, pendulum timing, grid paper.
- **Emergency**: one sender, one receiver, a hand mirror held steady and aimed by the shadow-spot method (section 11), short messages only, each repeated.
- **Last resort**: a person on a high point waving a large dark cloth against sky or snow on a pre-agreed pattern (count of waves) that means yes/no or "come". Carries 1 bit at a time; make no other claim.

## 6. How far: horizon, station height and spacing
### 6.1 Formulas
Geometric horizon d = √(2Rh + h²). Two-station mutual range d1 + d2. Height of two equal stations needed to see each other across level ground, spacing S: h = (S/2)² / (2R). Mid-span bulge of the ground (how much the Earth rises between two points S apart): S² / (8R).

### 6.2 Worked examples
Example 1: eye at 2 m (standing). d = √(2 × 6 371 000 × 2 + 4) m = 5 048 m = 5.05 km.
Example 2: an observer at 2 m and a signaller on a 10 m tower: 5.05 + 11.29 = 16.34 km (geometric, level ground).
Example 3: spacing S = 12 km between equal towers: h = 6000² / 12 742 000 = 2.83 m. A 5 m tower at each end gives 2.2 m spare for the curve; it will not clear a hill or forest.
Example 4: spacing 30 km, bulge S²/(8R) = 900 000 000 / 50 968 000 = 17.7 m. Stations must be high or on hilltops.

Table 6.1 (script D08_signalling_calc.py; R = 6371 km; refracted uses assumed k = 0.13):

| Height h (m) | Geometric horizon (km) | Refracted, assumed (km) |
|---|---|---|
| 2 | 5.05 | 5.41 |
| 5 | 7.98 | 8.56 |
| 10 | 11.29 | 12.10 |
| 20 | 15.96 | 17.11 |
| 50 | 25.24 | 27.06 |
| 100 | 35.70 | 38.27 |
| 300 | 61.83 | 66.29 |

Table 6.2 (equal-height stations at spacing S; height only to clear the curve, not terrain):

| Spacing S (km) | Needed h, geometric (m) | Needed h, refracted (m) | Mid-span bulge (m) |
|---|---|---|---|
| 10 | 1.96 | 1.71 | 1.96 |
| 12 | 2.83 | 2.46 | 2.83 |
| 15 | 4.41 | 3.84 | 4.41 |
| 30 | 17.66 | 15.36 | 17.66 |

Figure D08-F01 (development/illustrations/D08/D08-F01-horizon-distance-vs-height.svg) plots Table 6.1 as two curves. Historical note, from search excerpts only: the French optical telegraph network of the 1790s onward formed a star of over 5,000 km linking 29 cities through 550 stations [S3]; station spacing in the range 10 to 15 km is reported by one weak source and is not relied on here (UNVERIFIED).

## 7. Mirror signalling (heliograph)
### 7.1 Formulas
Beam diameter at distance D: w ≈ m + D·tan(0.533°), m = mirror width. tan(0.533°) = 0.00930, so beam width per km = 9.30 m. Mirror turn θ moves the reflected beam 2θ. Reflected power upper bound P = E·A·ρ with E = 1000 W/m² (assumed bright-Sun value), A = π(m/2)² and ρ = 0.85, valid only with the mirror facing the Sun, so treat as an upper limit. Mean beam irradiance = P / (π w²/4).

### 7.2 Worked example
5 inch (127 mm) mirror: A = π × 0.0635² = 0.01267 m²; P = 1000 × 0.01267 × 0.85 = 10.8 W. At D = 10 km: w = 0.127 + 9.303 × 10 = 93.2 m, area π × 46.6² = 6 820 m², mean irradiance 10.8/6 820 = 1.58 mW/m².

Table 7.1 (script output):

| D (km) | Beam diameter (m) | Mean irradiance (mW/m²) |
|---|---|---|
| 5 | 46.6 | 6.30 |
| 10 | 93.2 | 1.58 |
| 25 | 232.7 | 0.253 |
| 50 | 465.3 | 0.063 |

Irradiance falls with the square of distance (×¼ per doubling). Whether a receiver can see a given irradiance depends on background brightness; I have no verified threshold and give none. Historical heliographs with 3 to 10 inch mirrors are reported in use from the 1870s to the 1960s [S4, excerpt only]; reported ranges are not used here.

### 7.3 Aiming
The Sun's width (0.53°) is the aiming tolerance. A sight rod 0.5 m long carrying a 2 mm target subtends 0.229°, a little less than the Sun's half-width 0.267°, so a sighted mirror aimed by a rod and target is accurate enough. Turning the mirror 0.1° moves the beam 0.2°, which is 34.9 m at 10 km, so a hand tremor of 0.1° is acceptable at that distance.

## 8. Morse timing, flags and sound
International Morse: dot = 1 unit, dash = 3, gap inside a letter = 1, gap between letters = 3, gap between words = 7 [S1, S2]. Speed is defined by the standard word "PARIS" followed by a word gap = 50 units [S1, S2]; the script confirms PARIS is 43 units without and 50 with the closing gap. Unit length in seconds = 1.2 / WPM (WPM = words per minute).

Table 8.1: 5 WPM dot 240 ms, dash 720 ms; 10 WPM 120 and 360 ms; 15 WPM 80 and 240 ms; 20 WPM 60 and 180 ms.

Example: "SEND WATER PUMP PARTS TO NORTH CAMP" (35 characters including spaces) is 299 units (8.5 units per character). At 10 WPM: 299 × 0.12 = 35.9 s. At 5 WPM: 71.8 s. Beginners should start at 5 WPM or slower and use even spacing: errors from uneven spacing are worse than slowness.
Light: sender opens/shuts a shutter (a hand over the mirror, a hinged lid) for dot and dash. Flags and sound: dot and dash as short and long motions or notes. A dark-on-bright background and a side-view silhouette (not end-on) are needed for flags.
Timing without a clock: a pendulum of length L = 0.994 m (T² = 4π²L/g, g = 9.81 m/s², small swings) beats 2.00 s per full swing; one unit can be set at 1/2 swing (1 s) for slow practice. [Own derivation, not tested.] Shorter units need counting by voice.

## 9. Making a hand-copied message checkable
### 9.1 Number groups with a check digit
Use a weighted sum modulo 11. For digits d1…dn, check c = (1·d1 + 2·d2 + … + n·dn) mod 11; write c after the number, with c = 10 written as "X". To verify, recompute and compare.
Example: 47193: 4 + 14 + 3 + 36 + 15 = 72; 72 mod 11 = 6, so write 471936.
Script tests with every 4-digit message (10 000 messages, 909 of which end in X): all 360 000 single-digit substitutions and all 27 000 adjacent swaps of unlike digits were detected, none missed. The reason: 11 is prime and the weights 1…n are non-zero modulo 11. A plain sum modulo 10 detects single-digit errors but missed all 27 000 adjacent swaps in the same test; do not use it where order matters.
Limits: does not detect all double errors or non-adjacent swaps; it detects but cannot correct.

### 9.2 Grid parity for bit patterns (flags, lamps, marks on paper)
Write a message as a 5 × 5 grid of 0 and 1 (25 data bits). After each row write a parity mark (1 if the row has an odd number of 1s, else 0); below each column the same. Ten extra marks per 25 bits is 40% overhead. A single wrong cell is found at the crossing of the one row and the one column that fail, and so can be corrected; in 5,000 random trials it was located exactly every time. No two-bit error went undetected in the exhaustive test of all 300 two-cell patterns (a row check or column check always fails); four cells in a rectangle would escape. Detecting is not correcting: anything beyond a single error should be re-sent.

### 9.3 Procedure for a relay station
Receive, write down, read back to the sender (by agreed sign), check the check digit, forward only after the check passes. Keep a log (section 14).

## 10. Relay lines: delay and capacity
Latency for the first sign through N stations, each taking t_hop seconds to see, copy and re-send: T = N·t_hop. Messages of K signs then pipeline at one every t_sign: T_total = N·t_hop + (K − 1)·t_sign. Example (assumed values, not measured): N = 30 stations at 12 km spacing = 360 km, t_hop = 30 s, t_sign = 20 s, K = 100: 900 + 1 980 = 2 880 s = 48 minutes. Signs M = 2, 8, 16, 64 at 20 s per sign give 0.05, 0.15, 0.2 and 0.3 bit/s. Stations in line must also have a shared daily clock and a rule for what to do when a link fails (section 13). The delay is dominated by the number of stations and the human handling time, not by the speed of light.

## 11. Tools and how to make them
- Sighted mirror: mount the mirror on a post with two pivots (up-down, left-right) made from nails or wooden pegs. A sight rod 0.5 m long is fixed beside it with a small target 2 mm wide at the end; a cross-wire or notch is the near sight. Check by sighting a distant mark.
- Shadow-spot aiming (no sight): hold the mirror; the bright spot it casts on a hand or card held near the mirror is the beam. Move the spot onto the receiver's position using the spot and an extended hand, and watch the receiver's reaction. This is the emergency method; accuracy is limited and UNVERIFIED.
- Shutter: a small board hinged on a post, operated by a string; one hand holds the mirror, another the shutter.
- Flags: two cloths 0.5 to 1 m across, dark on light backgrounds and the reverse; fix them to sticks.
- Pendulum timer: string, weight, ruler (section 8).
Substitutions: mirror → polished tin lid or sheet metal; hair or thread cross sight → a sliver of pencil lead or a thin wire; clock → pendulum or counting aloud.

## 12. Steps (procedure)
1. Choose station sites using Table 6.1 and 6.2. Walk the line: confirm each pair sees the other, with a mark and a flag, in daylight.
2. Record site coordinates or bearings on paper for each pair (A07).
3. Agree codes: letter alphabet (Morse), the start signal, end signal, "repeat", "error", "received" (all need to be agreed on paper and copied to every station).
4. Agree schedule: fixed times, and what to do in poor weather.
5. Compose the message in plain numbers and short words; add check digits to numbers (section 9).
6. Send at 5 WPM or slower for new operators. Receiver reads back.
7. Log each message in section 14's form. Keep logs.

## 13. Inspection, failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Receiver sees nothing | No line of sight, haze, aim off, cloud on Sun | Check line with a flag; reposition; use a different time of day |
| Flash seen but not readable | Sender too fast, uneven spacing, mirror shaking | Slow to 5 WPM; steady the mirror; practise spacing |
| Check digit fails | Copying error | Ask for repeat of the group |
| Beam seems to wander | Mirror mount loose | Tighten; shim |
| Station silent | Operator ill, weather | Next station signals a rider/relay by another route (not provided here) |
Inspection: before use, send a test word both ways in daylight; check the log shows the same message at both ends.

## 14. Writable batch sheet (print and copy)
Message log: Date / Time / From / To / Message number / Text (with check digits) / Check digit OK? (Y/N) / Repeated? (Y/N) / Sent at / Received by (initials).
Station sheet: station name; height of site above ground (m); bearing to each neighbour (°); distance (km); line-of-sight tested (date, by whom); code table version.

## 15. Maintenance
Clean the mirror with a soft cloth and water only; check pivots, check flags for fading and tears; refresh the code table copy each month.

## 16. Resource use and environmental limits
Needs daylight and clear air for light signals (haze, rain, snow or fog may stop them); low Sun angle changes mirror aiming; mirror signalling is useless at night or under thick cloud. Sound carries shorter distances than light and depends on wind (not quantified here). No fuel or electricity needed. A signal fire consumes wood (A01) and needs a fire guard.

## 17. Risks and specialist review
Never look at the Sun through a sight or at a mirror reflection of it; sight by shadow or target, not by eye along the beam. A sunlit mirror can focus or reflect enough to dazzle; do not aim at aircraft, road traffic or any person's face; repeated or long-duration beams at a close target can cause eye discomfort (no verified threshold). Signal fires are an ignition source for dry grass and forest: keep to bare ground with a firebreak and water to hand. Mirrors can break: handle glass edges with care. High sites bring fall risks and lightning risk. Specialist review needed: optics (reflectance, beam spread), a signals or surveying practitioner, a safety review of fire signals, human-factors testing of error rates and training.

## 18. Cross-reference and next chapters (proposed, not an approved plan)
Proposed: sound signalling and drums; paper records, ledgers and indexing; codes and ciphers for authentication (non-weapon); wire telegraph and line building (with D04); simple radio (spark-free) and its legal/safety issues; printing; mechanical calculators and slide rules; computing from first principles; data storage on paper and film; power for equipment (D04); instruments (D10).

## 19. Sources and verification status
- [S1] morsecode.world, "Morse Code Timing" (search excerpt, PARIS = 50 units and formulas), https://morsecode.world/international/timing/ , seen 2026-12-04. Excerpt only.
- [S2] morsecoder.us, "Morse Code Timing & WPM Guide" (excerpt: PARIS = 50 units, dot ms = 1200/WPM), seen 2026-12-04. Excerpt only. S1 and S2 agree.
- [S3] Fondation La main à la pâte, "The Chappe Telegraph and Long-distance Communication" (excerpt: more than 5,000 km, 29 cities, 550 stations), https://fondation-lamap.org/sites/default/files/upload/media/minisites/projet_europe/PDF/chapPisteen.pdf , seen 2026-12-04. Excerpt only.
- [S4] Flickr signalmirror heliograph pages (excerpts: Mance heliograph use 1870s to 1960s; mirror sizes 3, 5, 8, 10 in), seen 2026-12-04. Collector pages; weak.
- Horizon formula d = √(2Rh + h²): geometry (Pythagoras on a tangent line); search results restated the same form; coefficient 3.57 reproduced by script. Earth radius 6371 km, Sun 0.533°, refraction coefficient 0.13, solar irradiance 1000 W/m², mirror reflectance 0.85 are from the author's recollection or assumption and are UNVERIFIED against a primary source.
Verification level: DRAFT, calculation-checked by script only. Checked: all tables regenerated from script; worked examples 1 to 4 and the heliograph example recomputed by hand; check-digit and parity claims by exhaustive or randomized test. Not checked: primary sources for constants, any field test, optics specialist review, human-factors error rates, pendulum-timer accuracy, legal rules on signalling and radio, second-person re-run, print proof. 1 figure, XML well-formed, not rendered.
