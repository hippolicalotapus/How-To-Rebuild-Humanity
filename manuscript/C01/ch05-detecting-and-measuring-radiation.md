# C01 Chapter 5: Detecting and measuring radiation

Volume C01 Chapter 5: Detecting and measuring radiation. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a health physicist. No meter, electroscope or badge was built, tested or used for this chapter. The arithmetic was re-run in code (`manuscript/C01/calc/ch05_calc.py`, output `ch05_calc.out.txt`, run with `python3 -I`). The sources are the pages read on 2026-12-04 for development draft D2 (listed in section 22); no new lookup was made this run. Every number not read from one of those pages is marked `[UNVERIFIED]`. Scope: detection, protection and planning only.

How the A volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed plans; A02, A04, A06, A08 and A10 by their central Alberta library chapter, written "A08 (Vol 8) ch 4" and so on.

## Purpose and when to use this chapter

Fallout cannot be seen, smelled or felt. A meter turns it into a number you can act on. A wrong meter, or a right meter used wrongly, can kill you in two opposite ways: by telling you to stay in when it is safe (wasted days, hunger, cold) or, far worse, by telling you it is safe to go out when it is not.

This chapter tells you: what kinds of meter you may find and what each can and cannot read; how to check a meter before you trust it; how to take, correct and log a reading; how to turn readings into the numbers chapter 3 needs (the reference rate R1 and the measured protection factor of your shelter); how to survey a person, a room and a field; how to keep a meter alive for years; and what to do when you have no meter at all.

Use it in three situations:

1. **Before anything happens**, if you hold a meter or can get one: sections 3 to 8 and 17.
2. **In the shelter**, when you must decide whether the rate is falling as the decay rule says: sections 9 to 12.
3. **After fallout**, when someone must go out, or a salvaged object might be a radiation source: sections 13 to 15 and chapter 9.

## Triggers and warning signs

Work through this chapter when any of these is true:

- You have found, or been given, a meter and do not know whether to believe it.
- A meter reads **zero or very low** and you are about to go out because of it. Stop and do section 7 first.
- Someone is about to leave the shelter on the strength of a reading.
- Readings do not follow the decay rule of chapter 3 (they fall far slower or faster than expected, or rise).
- You must decide how good your shelter really is (chapter 4, section 8).
- You have no meter and no way to get one (section 16).

## Safety warnings first

1. **A zero or low reading from a Geiger-Müller (GM) meter is not proof of safety.** A GM tube can go blind in a very strong field and read low or zero [S3, S4]. Never go outside because of a low reading until you have checked the meter on its check source in the same session (section 7), and even then use the time rule of chapter 3 as the main guide.
2. **Never go outside to "just have a look" in the first 48 hours.** Looking costs dose (section 12). Use a probe on a cable or pole through an opening where you can.
3. **Do not open a GM meter with the battery in.** Internal voltage can reach about 900 V [S3].
4. **A meter that has been outside is contaminated.** Wrap the probe in a thin plastic bag before taking it out; discard the bag afterwards (chapter 6). Do not eat, drink or touch your face while handling it.
5. **Never treat a home-built detector as a life-and-death instrument** unless it was built to a documented design and its limits are written in the log (section 11).
6. **When two meters disagree by more than 30 per cent, plan on the higher.**
7. **Dose limits and medical meaning of a dose are in chapter 3 and chapter 8, not here.** This chapter gives no rule for how much dose is acceptable.
8. **Radioactive sources found in salvage** (a heavy lead-shielded box, a device with a trefoil symbol) are not to be opened or carried. See chapter 9.

## 1. Prerequisites and cross-references

You need: chapter 3 (the decay rule R = R1 × t^-1.2, the log form, the exit plan) and chapter 4 (shelter and protection factor); a watch or any clock; pencil and paper. A calculator is helpful, not required: the tables below cover the usual cases. Builds on A07 ch 1 and ch 7 (measurement, clocks and logging), A05 ch 9 (batteries) and A09 ch 9 (electronics).

## 2. Principles

1. **Dose rate is the number that matters for shelter decisions.** In this chapter it is read in roentgen per hour (R/h) or milliroentgen per hour (mR/h): 1 R/h = 1000 mR/h. Many civil-defence meters are marked this way. Newer meters read in microsievert per hour (µSv/h) or mSv/h (section 8).
2. **Three families of detector.**
   - *Ionization chamber:* current proportional to dose rate. Reads high rates well, reads very low rates poorly, robust.
   - *Geiger-Müller (GM) tube:* counts pulses. Very sensitive at low rates, but blind for a short "dead time" after every pulse, so it saturates in strong fields.
   - *Electroscope:* measures how fast a charge leaks away through air made conductive by radiation (section 11). No electronics.
3. **Counts are random.** If you record N counts, the 1-sigma relative uncertainty is about 1/√N (Table 2). Count long enough.
4. **A reading is a number with a tolerance.** Civil-defence meters were rated about ±10 to ±15 per cent when new [S2, S3]. After decades, moisture and weak batteries, that is unproven. Assume ±30 per cent unless you have checked it.
5. **Most meters read gamma radiation, which is what shelter decisions need.** Beta radiation from dust on skin or clothing is a different hazard (chapter 6) and many meters shield it out with the beta window closed.
6. **Measure with the least exposure.** Every minute outside costs dose.
7. **A log beats memory.** Write every reading with time, range and place (section 14).

## 3. What meters you may find

Table 1 lists the common kinds. Ranges are for new instruments; yours may differ.

**Table 1. Meter types and ranges**

| Meter | Type | Typical range | Strength | Weak point |
|---|---|---|---|---|
| CD V-715 class | Ion chamber | four ranges, 0 to 0.5, 0 to 5, 0 to 50, 0 to 500 R/h [S2] | Reads strong fields; cannot go blind | Poor at low levels; moisture shifts reading [S2]; fragile |
| CD V-700 class | GM | 0 to 0.5 mR/h up to 0 to 50 mR/h standard, 0 to 500 mR/h extended [S3] | Sensitive; good for "is there anything" and for low levels | Reported to go dead in a high field and has no over-range alarm [S3] |
| Modern pocket "Geiger counter" | GM or scintillator | often µSv/h; top range commonly a few mSv/h `[UNVERIFIED]` | Cheap, light, may log | Top range often far below shelter fields; check the label |
| Dosimeter pen or badge | Integrating | dose, not rate | Records dose taken | Must be read or charged; see section 10 |
| Home-built electroscope | Leak-rate | documented design: about 30 mR/h to 43 R/h, ±25 per cent [S1] | Needs no electronics | Humidity, insulation, no calibration without a source |

**What each range means in practice.** A fallout field one or two hours after a nearby burst can be tens or hundreds of R/h at the surface `[UNVERIFIED]`; after a week it is a hundredth of that (chapter 3 gives the decay rule and the 7-10 rule). So:

- A meter whose top range is 0.5 mR/h or a few µSv/h **cannot tell you anything about shelter-time fields**. It can only tell you when things have become small. Use it late, not early.
- A meter with a 500 R/h top range cannot see below about 0.05 R/h. It is the one for the first days.
- If you have only a low-range counter, treat any reading at the top of its scale, or any reading of zero after a period when it was reading, as **over range** (section 5).

## 4. Condition tiers

- **Standard:** one ion-chamber meter and one GM meter, both tested, with fresh batteries and the check source. Follow sections 6 to 9.
- **Resource-constrained:** one old GM meter. Know its top range. Use it only for levels it can read. Above that, use the decay rule of chapter 3.
- **Emergency:** one meter of unknown condition. Decide by the time rule and treat the meter only as extra information. Never leave the shelter on a low reading from an unchecked GM meter.
- **Last resort:** no meter. Build an electroscope if you have the documented plan and the materials (section 11); otherwise follow chapter 3's time planning, which has large margins (section 16).

Residual risks in every tier: false reassurance, drift, flat batteries, dose taken while checking.

## 5. Why a meter can read zero in a deadly field

A GM tube is blind for about 100 microseconds after each pulse `[UNVERIFIED]` (typical metal tube about 100 µs, end-window 90 to 150 µs [S4]). In a weak field that hardly matters. In a strong field the pulses arrive so fast that many are missed. The meter shows a lower number than the truth, and in some tubes the number then **falls as the field rises**.

**Dead-time correction (non-paralyzable model).** If the meter indicates m counts per second and the true rate is n:

- n = m ÷ (1 − m × τ), where τ = dead time (100 µs = 0.0001 s assumed).
- The largest rate the meter can ever indicate is 1/τ = 10 000 counts per second (600 000 per minute).

**Table 2. Dead-time loss for τ = 100 µs (script)**

| Indicated (counts/min) | 300 | 3 000 | 30 000 | 100 000 | 300 000 |
|---|---|---|---|---|---|
| Indicated (counts/s) | 5 | 50 | 500 | 1667 | 5000 |
| True (counts/s) | 5.0 | 50.3 | 526.3 | 2000 | 10 000 |
| Loss | 0.05% | 0.5% | 5.0% | 16.7% | 50% |

**Rules.**

1. Do not correct above about 20 per cent loss. At 50 per cent loss the correction is unreliable and the meter is over range.
2. Many tubes are "paralyzable": past a peak, the indicated rate falls as the true rate rises. For τ = 100 µs the peak is at about 3679 counts per second (220 700 per minute). Whether your tube does this is unknown without testing.
3. **Treat any reading above about one third of the top of the scale as suspect, and any fall in reading while a stronger field is expected as a sign of saturation.**
4. A meter that shows zero in a place where it showed readings an hour ago, with the battery good, has probably been overwhelmed. Check it on the check source (section 7) away from the strong field.

This is the main danger in the chapter. Read it twice.

## 6. Counting statistics: how long to count

Radiation arrives at random. Count N events and the 1-sigma uncertainty is 100/√N per cent.

**Table 3. Counts and uncertainty**

| Counts N | 25 | 100 | 400 | 1600 |
|---|---|---|---|---|
| 1-sigma uncertainty | 20% | 10% | 5% | 2.5% |

For about 95 per cent confidence, double the figure. At low rates, count at least 400 events. Time needed for 400 counts: at 0.5 counts/s, 800 s; at 5 counts/s, 80 s; at 50 counts/s, 8 s (script). Most meters give a needle or display reading that is already averaged; a steady reading over a minute or more is better than a glance.

## 7. Checking a meter before you trust it

Do this the first time, then once a day while the meter is in use, and always before a decision to go out.

1. **Look.** Case not cracked, probe seal intact, no corrosion at the battery contacts, desiccant (if any) not wet.
2. **Batteries.** Fit fresh cells; carry spares. One D cell lasts about 150 hours in a CD V-715 [S2].
3. **Zero.** With the switch on and no source nearby, the needle should sit at zero (ion chamber) or give a low count (GM, the natural background).
4. **Check source.** Many civil-defence meters carry a small check source on the case. Hold the probe to it. The reading should be the marked value (CD V-700 sources gave about 1 to 2 mR/h at the source when new, and they decay [S3]). A reading within ±20 per cent of the marked value `[UNVERIFIED]` is acceptable. **If it is outside, mark every reading since the last good check "unverified".**
5. **No check source?** Compare two meters at the same spot, or note "unchecked" in the log. An unchecked meter has an upper limit of trust: it can raise an alarm but never give permission to go out.
6. **Highest range first.** Switch on at the highest range and step down. A reading that falls when you go to a higher range, or that sticks at full scale, is over range.
7. **After a strong reading**, check again on the source. If it fails, wait, then recheck.

## 8. Units and conversions

- 1 R/h = 1000 mR/h.
- 1 Sv = 100 rem; 1 Gy = 100 rad. For gamma radiation, 1 Sv = 1 Gy [S5, general physics, not re-checked].
- 1 R in air corresponds to 2.58 × 10⁻⁴ C/kg × 33.97 J/C = 8.76 mGy `[UNVERIFIED]` (both constants from memory; the script reproduces the product). The shortcut "1 R ≈ 0.01 Gy" used in chapter 3 therefore overstates the dose in air by about 14 per cent. That is the safe direction for planning. Tissue dose factors were not checked.
- A modern meter in µSv/h: 1 mSv/h ≈ 0.1 R/h to the same order `[UNVERIFIED]`; use the meter's own units in the log and convert last.

Do not mix units in one log line. Write the unit next to every number.

## 9. Taking a reading outside, step by step

Only if the exit plan of chapter 3 has said someone may go out, or a reading is essential to a decision.

1. Check the meter (section 7) inside, away from windows.
2. Put the probe in a thin plastic bag (section "Safety" item 4). Close the beta window if the meter has one. Set the highest range.
3. Decide in advance the spots (for example: the doorstep, the middle of the yard, the roof edge) and the order. Write them on the log sheet.
4. Wear what chapter 6 says for going out. Go with a partner who waits at the door and has a clock.
5. At each spot: hold the probe about 1 m above the ground, pointing as the meter's instructions say, for the planned time (at least 30 s on a stable reading; 400 counts for a GM at low rates).
6. Record range, reading, time since the burst, date and spot, before moving.
7. Return the same way. Change out of outer clothes and clean as in chapter 6.
8. Recheck the meter on the check source, inside.

**Planning figure for the cost of looking.** Outside for d minutes at rate R(t) costs D = R(t) × d ÷ 60. With R1 = 17.17 R/h (the worked example of section 10), a 2-minute check costs, by the time after the burst:

| Time after burst | 6 h | 24 h | 48 h | 168 h |
|---|---|---|---|---|
| Dose for a 2-minute check | 0.067 R | 0.0126 R | 0.0055 R | 0.0012 R |

(script). These numbers are for illustration only. Prefer a probe on a long cable or pole through an opening, or a window held open for the minimum time.

## 10. From a reading to planning numbers

**10.1 R1, the reference rate.** R1 = R(t) × t^1.2, with t in hours after the burst. Worked example: 2.0 R/h measured at t = 6 h gives R1 = 2.0 × 6^1.2 = 17.17 R/h. The rates to expect later are 0.871 R/h at 12 h, 0.379 R/h at 24 h and 0.165 R/h at 48 h (script). Chapter 3 gives the decay rule and its limits.

**10.2 If the next reading is much higher than expected** (say twice), more fallout may be arriving or the first reading was wrong. Stay in. Recheck the meter.

**10.3 Do not fit the exponent from two close readings.** n = ln(Ra/Rb) ÷ ln(tb/ta). Example: 4.0 R/h at 5 h and 1.5 R/h at 12 h gives n = 1.12. With each reading uncertain by ±15 per cent, the 1-sigma uncertainty of n is about 0.24, so 1.12 is consistent with both 1.0 and 1.2. Use the standard exponent 1.2 unless your readings span a factor of ten in time.

**10.4 Measured protection factor of your shelter.** PF = R(outside) ÷ R(inside). Uncertainties of independent readings combine in quadrature (relative uncertainty = √(a² + b²)). Example: 10 R/h outside, 0.05 R/h inside, each ±15 per cent: PF = 200, with uncertainty about ±21 per cent (±42). You may need a low-range GM probe inside and a high-range ion chamber outside; the two instruments then carry separate calibration errors. Take inside readings at the roof side, the centre and the lowest corner; plan on the highest.

**10.5 Surface contamination versus air dose rate.** A meter held 1 m up reads the dose rate from everything around. A meter held against a surface reads that surface and reads more. Do not mix the two. Always log the probe height.

## 11. Dose-recording devices and the electroscope

**11.1 Dosimeter pens and badges.** They record the dose a person has taken, not the rate. Pocket pens and film or thermoluminescent badges were common in civil defence `[UNVERIFIED]`. A pen needs a charger and a reader; many surviving ones are discharged or leak. Check by charging, zeroing and leaving it for a day; if it drifts by more than a few per cent of its scale it is not usable. Give pens to those who go out, and write their readings, with time, in the log. A **badge** or a pen cannot warn; it only records.

**11.2 The electroscope meter (the "Kearny fallout meter" principle).** ORNL-5040 (1978) describes a homemade meter of this kind made from household materials, with a table and a watch. Its record states ±25 per cent accuracy and a range of about 30 mR/h to 43 R/h, and that most untrained test families built and used one [S1]. Some of the thread and floss it suggested may no longer insulate [S1]. The full text was not read for this chapter.

**What is not given here:** dimensions, the reading table and the calibration. They were not read, and invented dimensions would be false. Obtain the ORNL-5040 text and print it into the volume under specialist review (open item).

**Principle (general physics).** A charged, insulated conductor with light foil leaves repels itself. Ionizing radiation makes the air conductive, so charge leaks and the leaves close faster as the dose rate rises. A reading is the change in leaf separation over a timed interval, read from a table.

**What goes wrong.** Damp (surface leakage closes the leaves with no radiation), poor insulation, draughts, static from handling. Always run a no-radiation leak test of at least an hour outside the field and subtract it. Log it as "KFM, design-calibrated, ±25% (source claim)". Without a known source it cannot be calibrated, so never rely on a home-built unit alone for a life-and-death decision.

## 12. Surveying a person, a room and a field

**Person (after being outside).** Chapter 6 gives the full method. Short form: meter on the lowest range with the beta window open for this task only, probe 1 to 2 cm from the body `[UNVERIFIED]`, move slowly (about 5 cm per second) from head to feet, front and back, hands and shoes last. Compare with the reading of the same place on a clean person or the background. Any steady rise above background marks a place to wash or remove (chapter 6). Do not touch the probe to the skin.

**Room or shelter.** Walk the probe along the floor, walls and ceiling at 1 m, plus the low corner and roof side. Record the highest. A reading near a window, door or vent is the leak path to fix (chapter 4, sections 4 and 8).

**Field or yard.** Mark a grid of spots (for example every 10 m `[UNVERIFIED]`), read each at 1 m for the same time, record. Contaminated areas are patchy: rain and wind move dust into low spots, roof drains and corners.

**Water, food and objects.** A meter held against a bottle or sack cannot give a safe-to-eat reading; many meters are not sensitive to the radiation that matters in food. Chapter 7 gives the rules. Use the meter only to find a surface that is a source (a pile of dust) or an unexpected object (chapter 9).

## 13. Maintenance: keeping meters alive for years

1. Store with batteries removed, in a sealed box with desiccant (silica gel, or dry salt or dry rice in a sealed jar; the last two are plausible but `[UNVERIFIED]`).
2. Run the meter for 8 hours or more periodically; FEMA guidance for the CD V-715 as reported in [S2] `[UNVERIFIED]` as to the exact interval.
3. Once a month: fit fresh cells, zero, check source, log.
4. Keep one spare complete meter if possible, stored separately in a second place.
5. Check the operating temperature: CD V-700 class is limited to about −10 to 40 °C by its battery [S3]. Cold slows batteries; keep the meter body inside your clothing and put the probe out.
6. Moisture shifts the ion chamber calibration [S2]. Dry slowly and gently; do not bake.
7. Write each test and repair in the log. A failed test is a failure, not a note.

For batteries, see A05 ch 9. For repair of electronics, A09 ch 9 and C03.

## 14. The log

Use the chapter 3 log (Table 6 of that chapter) with these columns added:

| Date/time | Hours since burst | Meter, range | Reading | Check-source result | Counts N if counted | Location, probe height | Corrected? | Initials |
|---|---|---|---|---|---|---|---|---|

Rules: every entry written when taken; no overwriting (cross out and rewrite); each line shows the unit; a reading taken with a failed or unchecked meter is marked "unverified".

## 15. Decision table: what a reading allows

| Situation | What it means | Action |
|---|---|---|
| GM reads zero, battery good, **check source passes**, other readings also zero | Low field **or** meter has not been in a field strong enough to matter | Plausible low field. Use the time rule of chapter 3 before any decision to leave |
| GM reads zero or low and **check source fails** | Meter broken or saturated | Do not use it. Stay in |
| GM reads zero or low after a high reading | Possible saturation | Wait 10 minutes `[UNVERIFIED]`, check source, step up range |
| Reading at top of scale | Over range | Treat as dangerous. Stay in. Use a higher-range meter |
| Reading falls as expected from the decay rule | Normal | Continue plan |
| Reading falls slower than expected | New fallout or a second event | Stay in; log |
| Reading rises | New fallout arriving | Stay in; log; seal gaps |
| Two meters disagree by more than 30% | Calibration or energy response | Log both; plan on the higher |
| Reading inside is a large fraction of outside | Poor shelter or a leak | Chapter 4, section 8; move to the lowest corner farthest from the roof |
| Unchecked meter, no other information | Cannot be trusted | Use as alarm only; never as permission |

## 16. When there is no meter at all

1. **Use the time rule of chapter 3.** The decay rule needs the time since the burst, not a meter. Stay in for at least the planned period (chapter 3 gives the periods and the reasons).
2. **Use a very cautious exit schedule:** go out only when necessary and for the shortest time, in the order chapter 3 gives.
3. **Look for cues that need no meter:** where rain has washed dust into drains and corners (probable hot spots), where roofs and gutters have collected dust, shielding by buildings between you and the field.
4. **Build an electroscope only to a documented design** (section 11.2).
5. **Borrow.** Ask nearby groups, a school, a hospital, a factory, a laboratory or an emergency service whether they hold a meter. Share it with the group (chapter 9 of volume A08 or the relevant community chapters).
6. **Log what you can:** times, weather, wind direction, visible dust, and sickness (chapter 8). That log is data for later.

A meterless household has to plan with larger margins than a household with a meter. The margins in chapter 3 were chosen for this.

## 17. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Reads zero everywhere, even at the check source | Dead battery, broken probe or switch | Replace battery; test again; do not go outside on this reading |
| Reads zero or low only after a high reading | GM saturation | Wait; check source; use another meter |
| Needle sticks at full scale | Over range, or short in the electronics | Move to a higher range; if none, treat as high |
| Reading drifts with humidity | Leakage in electronics or electroscope | Dry gently; mark readings unverified |
| Erratic reading | Moisture, low battery, radio or electrical interference | Replace battery; move away from interference |
| Reading near zero but check source reads fine | Real low field | Use time rule; then, if needed, go out per section 9 |
| Alarm or clicks with the probe indoors | Contaminated probe | Re-bag; clean per chapter 6; use another probe |
| Pen or badge reads too high or too low | Leakage or discharge | Do not rely on it; compare with another |
| Meter shows readings but no check source | Lost source | Log as "unchecked" |

## 18. Standard, resource-constrained and emergency variants

- **Standard:** two meter types, checked and logged; badges for those going out.
- **Resource-constrained:** one GM meter and a documented electroscope; strict limits on what the GM is used for.
- **Emergency:** one unknown meter and the time rule; the meter is for alarms only.
- **Community variant:** one trained reader per group, with a written list of their instruments and their last check dates. The reader goes out for the whole group so that fewer people take dose.

## 19. What NOT to do

- Do not go out because a meter reads zero if you have not checked it on its check source in the same session.
- Do not open a meter's case with the battery in.
- Do not correct a dead-time loss above about 20 per cent.
- Do not fit a decay exponent from two close readings.
- Do not use a meter to declare food or water safe (chapter 7).
- Do not carry a salvaged radioactive source or a lead-shielded container home (chapter 9).
- Do not rely on a home-built meter whose design you have not got in writing.
- Do not store meters with batteries in.
- Do not leave a strong reading unlogged.

## 20. Quick-reference card (copy by hand; one page)

**DETECTING RADIATION: CARD**

1. Check the meter first: battery, zero, **check source** (±20% `[UNVERIFIED]`).
2. Start on the **highest range**. Step down.
3. A GM meter can read **zero in a deadly field**. A low reading is never permission to go out.
4. Treat a reading above one third of full scale as suspect; at full scale it is over range.
5. Count at least 400 events for 5% uncertainty.
6. Write down: time, range, reading, place, probe height.
7. R1 = R(t) × t^1.2 (t in hours). Expect R(t) = R1 × t^-1.2.
8. PF = outside ÷ inside.
9. Reading higher than expected: more fallout. Stay in.
10. Two meters disagree: plan on the higher.
11. Outside check costs D = R × minutes ÷ 60.
12. No meter: use the time rule of chapter 3.
13. Never carry a found source.
14. Bag the probe; clean it after outside use.

## 21. Cross-references, figures and forms

**Cross-references.** C01 ch 1 (hazards), ch 3 (decay, dose, exit), ch 4 (shelter and protection factor), ch 6 (decontamination and surveying people), ch 7 (water and food), ch 8 (injury), ch 9 (reactor accidents, sources), ch 12 (cards); A05 ch 9 (batteries); A07 ch 1 and ch 7 (measurement, clocks, logs); A09 ch 9 (electronics); A08 (Vol 8) community chapters; C03 (electronics repair).

**Figure list (plain descriptions for the illustrator).**

- **C01-F02. Dead-time response of a GM tube.** Graph: true rate horizontal, indicated rate vertical, for τ = 100 µs; a straight "ideal" line, a non-paralyzable curve that levels at 10 000 counts per second and a paralyzable curve that peaks near 3679 counts per second and then falls. Mark "over range" on the right. (An earlier draft of this figure exists at `development/illustrations/C01/C01-F02-gm-dead-time-response.svg`.)
- **C01-F05-1. Check-source routine.** Hand holding a probe to the marked source on the case; a needle in a green band.
- **C01-F05-2. Bagged probe.** A probe in a thin plastic bag, tied at the handle.
- **C01-F05-3. Survey of a person.** Probe 1 to 2 cm from the body, path head to feet.
- **C01-F05-4. Electroscope principle.** Two foil leaves apart, then closing as charge leaks.

**Form.** The log columns of section 14.

## 22. Sources

- [S1] OSTI, "The KFM, A Homemade Yet Accurate and Dependable Fallout Meter", ORNL-5040: https://www.osti.gov/biblio/814086 (record page only; full text not read).
- [S2] ORAU Health Physics Museum, CD V-715 ion chamber: https://orau.org/health-physics-museum/collection/civil-defense/cdv-instruments/cdv-715.html
- [S3] Wikipedia, CD V-700: https://en.wikipedia.org/wiki/CD_V-700 (tertiary; check against a primary manual).
- [S4] Dowell, "Deadtime" note: https://www.qsl.net/k0ff/Nuclear_Physics_101_by_George_Dowell/1.2%20ADVANCED%20DETECTOR%20THEORY/Deadtime.pdf (defines dead time and typical values; no correction formulas).
- [S5] Unit relations (1 Sv = 100 rem and so on) are standard physics from memory, not cited to a page this run.

All were read on 2026-12-04 (development draft D2) at secondary or museum level; none is a primary standard.

## 23. Verification notes

**Safety-critical items first (all unchecked by a health physicist):**

1. **GM saturation (section 5).** Supported only in part by [S3] (CD V-700 reported to go dead in a high field, no over-range alarm) and [S4] (definition and typical values of dead time). The formulas are textbook physics from memory.
2. **Check-source tolerance of ±20 per cent** is a planning choice, not a standard.
3. **Section 3 field strengths** (tens to hundreds of R/h soon after a nearby burst) are from memory and from the 7-10 rule (chapter 3), not checked here.
4. **The wait of 10 minutes after a high reading** is a judgement.
5. **Electroscope details** are not given; the design must be read from ORNL-5040 first.

**Other `[UNVERIFIED]` items:** τ = 100 µs for any particular tube; all meter ranges and tolerances apply to new instruments; the 1 R = 8.76 mGy constants; the mSv-to-R conversion; the person survey distance and speed; the 10 m field grid; the pen or badge behaviour; the 8-hour run interval; salt and rice as desiccant.

**Arithmetic re-run** by `manuscript/C01/calc/ch05_calc.py` (output `ch05_calc.out.txt`): Tables 2 and 3, the R1 example, the exponent example, the protection factor example, the outside-check doses, the counting times and the pendulum length (0.994 m for a 2 s period) all match the output. Example inputs are invented.

**Not done:** no new web source read; no meter or electroscope tested; no check against A07 ch 1 or ch 7, or A05 ch 9; no specialist review; no illustrations beyond the earlier draft figure.
