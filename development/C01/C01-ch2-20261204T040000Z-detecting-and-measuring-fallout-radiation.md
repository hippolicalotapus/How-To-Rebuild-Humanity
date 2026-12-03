# C01 Ch2 — Detecting and measuring fallout radiation: meters, their limits, and how to use readings

Additive draft, UTC 2026-12-04. Volume C01. Status: DRAFT, arithmetic checked by script (review/calc/C01_ch2_detection_calc.py, output C01_ch2_detection_calc.out.txt). Sources are web pages read 2026-12-04 (section 20); none is a primary standard. No instrument was built or tested. No health-physics review, no print proof. Scope: detection, protection and planning only. Nothing here concerns making or using any weapon.
Cross-references: C01 Ch1 (decay rule R = R1·t^-1.2, PF = 2^(x/HVL), Table 1, log form); A07 Ch1A (clocks); A01 shelter chapters; proposed C01 Ch3 decontamination.

## 1. Purpose
Ch1 predicts fallout from time alone. This chapter lets a reader decide what an instrument reading means: which instruments exist and what range they cover; why some meters read ZERO in a strong field; how to correct and judge a reading; how to turn readings into R1, a measured shelter protection factor and an exit decision; and what to do with an electroscope-type meter when no manufactured meter survives.

## 2. Principles
1. **Gamma dose rate is what matters for shelter decisions.** Meters used here read dose rate in roentgen per hour (R/h) or milliroentgen per hour (mR/h); 1 R/h = 1000 mR/h.
2. **Two families.** Ionization-chamber meters (current proportional to dose rate, robust at high rates) and Geiger–Müller (GM) meters (count pulses; very sensitive, but they saturate). Electroscopes (section 9) measure dose by how fast a charge leaks away.
3. **A GM meter can fail silently.** A GM tube is blind for a short "dead time" after each pulse. At very high rates it can read low or near zero; one source states the CD V-700 "will go dead in a high radiation field" and has no over-range alarm [S3, S4]. **A zero or low reading is not proof of safety** until the meter has been checked on its check source (section 10).
4. **Counts are random.** If N counts are recorded the 1-sigma relative uncertainty is 1/√N (Table 2). Count long enough.
5. **A reading is a number with a tolerance.** Manufactured civil-defence meters were rated about ±10 to ±15% when new [S2, S3]; decades of age, moisture and batteries make that unproven.
6. **Measure with the smallest exposure.** Readings taken outside cost dose (section 11).

## 3. Prerequisites
Ch1 sections 2, 9 and 12; arithmetic with exponents; a watch or clock. Calculator not required for the tables.

## 4. Materials and inputs
| Item | Standard | Resource-constrained | Emergency / last resort |
|---|---|---|---|
| Dose-rate meter | Ion-chamber survey meter (e.g. CD V-715 class, four ranges 0–0.5, 0–5, 0–50, 0–500 R/h [S2]) plus a GM meter for low levels | GM civil-defence meter (CD V-700 class: 0–0.5 mR/h up to 0–50 mR/h standard, 0–500 mR/h with extended range [S3]) | Home-built electroscope (section 9); or no meter and the time rule of Ch1 |
| Check source | Source supplied with the instrument | Same | Not available: say so in the log and treat reading as unverified |
| Batteries, desiccant | Spare cells, silica or dry-salt desiccant in a sealed box | Same | — |
| Log, clock, pencil | Ch1 Table 6 | Same | Same |
Assumed values (unverified unless a source is named): GM dead time tau = 100 µs (typical metal tube, about 100 µs; end-window 90–150 µs) [S4].

## 5. Condition tiers
- **Standard**: ion-chamber and GM meters available, tested and with fresh batteries; take readings per section 10.
- **Resource-constrained**: one old GM meter: know its top range; use it only for levels it can read; use the decay rule above that.
- **Emergency**: one meter of unknown condition; decide by time rule and treat the meter only as extra information; never go outside on the strength of a low reading from an unchecked GM meter.
- **Last resort**: no meter; build an electroscope (section 9) if materials and time allow; otherwise rely on Ch1 time planning with its large margins.
Residual risks: false reassurance, meter drift, battery failure, dose taken during outside checks.

## 6. Tools
Screwdriver, small pliers, ruler, watch with seconds, paper log. To make a count timer without a watch seconds hand: a weighted string pendulum of length 0.994 m has a period near 2 s (T = 2π√(L/g), g = 9.81 m/s²; check by counting 30 swings against any clock when possible). This is physics, not a tested field procedure.

## 7. Substitutions
Ion chamber ↔ GM: use GM for low levels only. A damaged or missing meter ↔ electroscope (section 9). A missing check source ↔ compare against a second meter reading the same spot, or note "unchecked". Desiccant ↔ dry rice or dry salt in a sealed jar is a plausible but UNVERIFIED substitute.

## 8. Method: turning readings into planning numbers
### 8.1 Dead-time correction (GM, non-paralyzable model)
Indicated rate m (counts/s), true rate n: **n = m ÷ (1 − m·tau)**, equivalently m = n ÷ (1 + n·tau). Largest possible indicated rate 1/tau = 10 000 counts/s (600 000 counts/min) for tau = 100 µs. Worked: 30 000 counts/min = 500 counts/s → n = 500 ÷ (1 − 0.05) = 526.3 counts/s, a 5.0% loss. Table 1 (script):
| Indicated (counts/min) | 300 | 3 000 | 30 000 | 100 000 | 300 000 |
|---|---|---|---|---|---|
| Indicated (counts/s) | 5.0 | 50.0 | 500 | 1666.7 | 5000 |
| True (counts/s) | 5.0 | 50.3 | 526.3 | 2000 | 10 000 |
| Loss | 0.05% | 0.5% | 5.0% | 16.7% | 50% |
Rule: do not correct above about 20% loss; at 50% loss the correction is not reliable and the meter is effectively over range. Many tubes are "paralyzable": past a peak the indicated rate FALLS as the true rate rises (peak 1/(e·tau) = 3679 counts/s = 220 700/min for tau = 100 µs, Figure C01-F02). Whether a given tube does this is unknown without testing, so treat any reading above about 1/3 of full-scale range, or any fall in reading when a stronger field is expected, as suspect.
### 8.2 Counting statistics
Table 2: counts N → 1-sigma relative uncertainty 100/√N %: N = 25 → 20%; 100 → 10%; 400 → 5%; 1600 → 2.5%. For about 95% confidence double it. At background-level rates, count at least 400 events.
### 8.3 Units
1 Sv = 100 rem; 1 Gy = 100 rad; for gamma, 1 Sv = 1 Gy. 1 R in air corresponds to 2.58×10⁻⁴ C/kg × 33.97 J/C = 8.76 mGy (script; both constants are standard physics values used from memory and NOT re-checked against a primary source). Hence the Ch1 shortcut "1 R ≈ 0.01 Gy" overstates air dose by about 14%; tissue dose factors were not checked. Use the meter's own unit in the log and convert last.
### 8.4 From a reading to R1 (extends Ch1 section 8)
R1 = R(t) × t^1.2, t in hours since burst. Worked: 2.0 R/h at t = 6 h gives R1 = 2.0 × 6^1.2 = 17.17 R/h; expected later readings 0.871 R/h at 12 h, 0.379 R/h at 24 h, 0.165 R/h at 48 h. If the next reading is much higher than expected, more fallout may be arriving: stay in.
### 8.5 Do not fit the exponent from two close readings
n = ln(R_a/R_b) ÷ ln(t_b/t_a). Worked: 4.0 R/h at 5 h and 1.5 R/h at 12 h give n = 1.12. With each reading uncertain by ±15%, the 1-sigma uncertainty of n is √2·0.15 ÷ ln(2.4) = 0.24, so n = 1.12 is consistent with 1.2 and with 1.0. Use the standard exponent unless readings span a factor of 10 in time.
### 8.6 Measured protection factor
PF = R_outside ÷ R_inside. Uncertainties of independent readings combine in quadrature: relative uncertainty = √(a² + b²). Worked: 10 R/h outside, 0.05 R/h inside, each ±15%: PF = 200 ± 21% (±42). A low-range GM probe may be needed inside and a high-range ion chamber outside; the two meters then carry separate calibration errors.

## 9. Electroscope meter (the "Kearny fallout meter" principle)
**What is documented.** ORNL-5040 (1978/1979) describes a homemade electroscope-capacitor meter (KFM) built from household materials, used with a table and a watch; it states ±25% accuracy and a range of 30 mR/h to 43 R/h, and that most untrained test families built and used one [S1]. Some originally suggested leaf-suspension materials (sewing thread, unwaxed dental floss) may no longer insulate well, and ORNL did not test the suggested substitutes [S1].
**What is NOT given here.** Dimensions, the reading table and the calibration are not reproduced: the full text was not read this run, and invented dimensions would be false. Obtain the ORNL-5040 text and print it into the volume under specialist review (open item).
**Principle (general physics).** A charged insulated conductor with light foil leaves repels itself; ionizing radiation makes the air conductive, so the charge leaks and the leaves close at a rate that rises with dose rate. A reading is the change in leaf separation over a timed interval, looked up in a table. Failure causes: damp (surface leakage closes the leaves with no radiation), poor insulator, draughts, handling charge. Always run a "no radiation" leak test of at least one hour outside the field and subtract it before exposure readings.
**Calibration cannot be assumed.** A home-built unit is only trustworthy when built to the documented design; calibration against a known dose rate is not possible without a known source. Record this in the log as "KFM, design-calibrated, ±25% (source claim)".

## 10. Procedure: using a manufactured meter (standard, resource-constrained)
1. Before use: batteries fresh (spare in the box); zero; switch on; expose the probe to the check source and confirm the expected reading (CD V-700 sources gave about 1–2 mR/h at the source when new, and decay with time [S3]).
2. Start on the HIGHEST range and step down. For a GM meter, a reading that is falling on a higher range while the real field is rising is a warning of saturation.
3. Gamma only: beta shield closed. Hold the probe at the stated height (about 1 m above ground outdoors) and facing the stated direction; record range, reading, time since burst, date and position.
4. Read an average over a stable interval; for counts, at least 400 events (Table 2).
5. Inside the shelter: take readings at the roof side, centre and low corner; the highest is the planning value.
6. Recheck on the check source at the end of the day. If it fails, mark all readings since last good check "unverified".

## 11. The dose cost of looking outside
Outside check at rate R(t), duration d minutes: D = R(t) × d ÷ 60. With R1 = 17.17 R/h (the section 8.4 example), a 2-minute outside check costs: at 6 h, 0.0667 R; at 24 h, 0.0126 R; at 48 h, 0.0055 R; at 168 h, 0.00122 R (script). Prefer a probe on a pole or cable passed through an opening, or read through a door held open for the minimum time. Dose limits are in Ch1 section 9.6; specialist guidance on dose is not given here.

## 12. Inspection and tests
Meter: zero, battery, check-source response, probe seal intact, no cracked case, desiccant colour (if indicating). Electroscope: leak test (section 9). Record each test in the log. Any test result not in tolerance is a failure, not a note.

## 13. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Reads zero everywhere, including near check source | dead battery, broken probe, or saturation | check source; replace battery; do not go outside on this reading |
| Reads zero or low only after a high-field reading | GM saturation, paralyzable tube | wait; step up range; confirm with check source |
| Reading drifts with humidity | leakage in electronics or electroscope | dry; warm gently; mark readings unverified |
| Erratic reading | moisture, low battery, nearby radio/electrical interference | replace battery, move away from interference |
| Two meters disagree by more than 30% | calibration error or different energy response | log both, use the higher for planning |
| Rate falls much slower than Table 1 | new fallout arriving, or other bursts | stay sheltered |

## 14. Maintenance
Store with batteries removed and desiccant inside; run the meter for 8 hours or more periodically (FEMA 1991 guidance for CD V-715 as reported in [S2]); check the zero and check source monthly in the log.

## 15. Resource use
One D cell lasts about 150 h in a CD V-715 [S2]; keep spares. Paper: one log sheet per day.

## 16. Environmental limits
Operating range for CD V-700 class limited by the battery to −10 to 40 °C [S3]. Moisture shifts the calibration of the ion chamber [S2]. Cold slows batteries; keep the meter inside the clothing but probe outside. Electroscopes are humidity-sensitive.

## 17. Risks and cautions
- False reassurance from a saturated GM meter is the main danger of this chapter.
- Internal voltage up to about 900 V in GM meters [S3]; do not open a case with the battery in.
- Do not eat, drink or touch the face while handling a probe that has been outside; wrap the probe in a thin plastic bag and discard the bag (Ch3, proposed).
- Do not rely on any home-built detector for life-and-death decisions without the documented calibration.
- Specialist review needed for every dose and calibration claim.

## 18. Cross-references
Ch1 decay, shielding, exit plan, log; A07 time; A01 shelter ventilation. Proposed Ch3 decontamination (probe bagging, surface survey).

## 19. Remaining C01 chapters (proposal, not approved)
Decontamination; shelter construction detail; water and food after fallout; medical care (specialist text only); reactor accidents and isotopes (iodine, caesium, strontium behaviour; protective actions); recovery and land return; community dose allocation; psychology and follow-up.

## 20. Sources and verification status (all read 2026-12-04, secondary or museum/summary level)
[S1] OSTI, "The KFM, A Homemade Yet Accurate and Dependable Fallout Meter", ORNL-5040: https://www.osti.gov/biblio/814086 (record page only; full text not read).
[S2] ORAU Health Physics Museum, CD V-715 ion chamber: https://orau.org/health-physics-museum/collection/civil-defense/cdv-instruments/cdv-715.html
[S3] Wikipedia, CD V-700: https://en.wikipedia.org/wiki/CD_V-700 (tertiary; check against a primary manual).
[S4] Dowell, "Deadtime" note (qsl.net): https://www.qsl.net/k0ff/Nuclear_Physics_101_by_George_Dowell/1.2%20ADVANCED%20DETECTOR%20THEORY/Deadtime.pdf (defines dead time and typical values; does not give correction formulas).
Unverified: dead-time formulas (standard textbook physics, from memory, not cited to a source); pendulum and unit constants; tau = 100 µs for any particular tube; all meter ranges and tolerances apply to new instruments; KFM details; no meter or electroscope test; no health-physics review.

## 21. Illustration
Figure C01-F02: development/illustrations/C01/C01-F02-gm-dead-time-response.svg (indicated vs true rate, tau = 100 µs, ideal, non-paralyzable and paralyzable curves). Generated by review/calc/C01_ch2_make_figure.py; XML validity only.

## 22. Log form addition (extends Ch1 Table 6)
Columns: date/time | hours since burst | meter and range | reading | check-source result | counts N if counted | location and probe height | corrected? | initials.
