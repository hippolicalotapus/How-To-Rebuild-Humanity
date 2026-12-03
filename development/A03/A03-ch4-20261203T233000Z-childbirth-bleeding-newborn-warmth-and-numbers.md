# A03 Ch4 supplement — Childbirth and newborn: bleeding numbers, newborn warmth, drug arithmetic, the clock card and the supply budget

Status: additive development draft for Volume A03 (Medicine, healthcare and public health). It extends original Vol 3 Ch 4 (Childbirth, Infant and Child Care), which is not edited. Labels: **Draft; Calculation-checked by the author (review/calc/A03_ch4_birth_calc.py, output saved); Source-supported at excerpt level for the WHO figures named in §20. NOT specialist-reviewed. No physical test.** Every dose and concentration in this chapter must be read against the label of the product in your hand and, wherever possible, confirmed by a trained midwife, nurse or doctor. This chapter does not teach any procedure that needs hands-on training; it adds the numbers, cards, tests and supply sums that make the original's procedures easier to apply correctly.

## 1. Purpose
Roughly 85–90% of births go well with warmth, clean hands and patience (original Vol 3 Ch 4, "Read this first"). The deaths that remain are concentrated in a few events: heavy bleeding after birth, infection, obstructed labour, seizures from pregnancy blood pressure, a baby that does not breathe, and a newborn that grows cold or stops feeding. Of these, bleeding and the cold or non-breathing baby can often be reversed by people with no equipment, provided they notice early and act in minutes.

This supplement gives a birth team five things the original states in words but not in numbers:
1. **How to count blood loss** from cloths, pads and weight, and how to turn it into a percentage of the mother's blood (§8.1–8.2).
2. **A shock-index lookup grid** that tells you from pulse and blood pressure whether the mother is slipping (§8.3, Fig 6).
3. **Uterotonic and tranexamic-acid arithmetic** — tablet counts and millilitres for the doses the original already names — with a refusal to go beyond the label (§8.4).
4. **Why drying and warming the newborn works**, as a calculated upper bound (§8.5, Fig 7), with temperature bands, feeding volumes and the weight-loss line (§8.6–8.8).
5. **A clock card and a supply budget** so that the team knows the time thresholds before they are needed and a community knows how many kits and tablets it needs per year (§8.9–8.10, Fig 8).

## 2. Principles
1. **Normal birth is normal.** The best intervention in most births is to keep the room warm, keep the mother upright and fed, and keep your hands out. Numbers in this chapter exist to detect abnormal, not to justify meddling.
2. **Count, don't guess.** People underestimate blood loss by about half (original §6.1). A counted soaked-cloth tally, or a weighed cloth, beats an impression.
3. **Time is the main variable.** Bleeding is judged by rate (mL/min), labour by clock, newborn breathing by seconds. A watch or hourglass is as important as any drug.
4. **Warmth is a treatment.** A wet newborn can lose a large share of its heat to evaporation in minutes (§8.5). Drying, a hat and skin-to-skin are cheap and, for most newborns, enough.
5. **Dose is not a guess.** Fixed WHO doses are used here only as arithmetic examples. Strength per tablet or ampoule varies by product; the label governs.
6. **Honesty about limits.** Obstructed labour, eclampsia and severe sepsis need surgery, magnesium or antibiotics that a field team may not have. Prevention and comfort are then the answers, and the team says so plainly.

## 3. Prerequisites
- Original Vol 3 Ch 4 read through, especially §0 emergency cards, §3.8 (six-hour watch) and §6.1 (bleeding).
- Hand-washing and sterilising skills (Vol 3 Ch 1 §3 and §5; A03 disinfectant and steriliser supplements).
- A trained lead attendant if anyone has delivered babies; if none, the group has agreed in advance who leads, who records and who runs (original §1 birth team).
- A watch, clock or measured hourglass (§12.3), pencil and paper (Fig 8).
- For the drug sections: the actual product, its label, and a second person to read the label aloud.

## 4. Materials and standards
| Item | Standard conditions | Resource-constrained | Emergency / last resort |
|---|---|---|---|
| Blood-loss measure | Graduated jug under a bedpan or drape; weigh cloths on a kitchen scale | Count soaked pads and towels (Table 2) | Compare soaked cloth to a known object: a full cup (250 mL), a full tea mug |
| Pulse | Watch with seconds hand | Count in a known time against any steady rhythm (§8.3) | Count to a steady tune; accept ±10/min error |
| Blood pressure | Cuff and stethoscope | Pulse alone (§8.3); colour, thirst, alertness | Same |
| Thermometer | Digital or glass thermometer, axillary | Hand on chest or back of baby: warm = adequate, cool = cold (§8.6) | Same, and treat as cold if in doubt |
| Newborn blanket and hat | Wool or fleece over cotton | Several dry cloths, a knitted hat, a mother's shirt | Dry cloth around head and body; baby inside her clothing against bare skin |
| Misoprostol (stock) | 200 mcg tablets, labelled strength read aloud | Any strength on the label, tablets counted by strength | None; do not improvise a uterotonic from herbs (§13) |
| Tranexamic acid (stock) | 100 mg/mL ampoules or equivalent by label | Ampoules of other strength, volume by Table 4 | None; do not give by mouth for bleeding as a substitute (original §6.1, unverified) |
| Scale | Baby scale or hanging spring scale | Kitchen scale, weigh adult holding baby minus adult alone | A sling hung from a calibrated luggage scale |

## 5. Tools and how to make them
### 5.1 A bleeding-estimation jug and drape
Place a clean basin or marked jug under the mother's buttocks on a washable sheet before the baby is born. Mark the jug at 100, 250, 500 mL by pouring in known volumes from a calibrated cup (see A03 rehydration chapter §5.2). Blood that falls into the jug is read directly; blood in cloths is counted by Table 2 or weighed (§12.2).

### 5.2 A pulse timer
Hang a string 1.0 m long with a heavy nut: a pendulum with period about 2.0 s (T = 2π√(L/g) = 2.006 s). One full swing back and forth is about 2.0 s, so about 15 swings = 30 s (a 1.0 m string gives 15.0 swings in 30 s). Use it only if no watch exists; verify against a known 60-s interval if any clock is available. Calculation: T = 2π√(1.0/9.81) = 2.007 s (script section 13; small swings only; unverified in hand).

### 5.3 Making a Pinard horn (to hear the baby's heart)
A cone of wood or rolled metal about 20 cm long, wide end (about 6 cm across) against the belly, narrow end (about 2 cm) against the listener's ear. Not a validated device; a plain cardboard tube also transmits sound. Use only after a contraction has ended, for a full 15 s.

### 5.4 A cord tie and blade, from the original
Boiled cotton tape or string, 20 cm; blade boiled 20 minutes in a lidded pot and kept in a sealed jar (original §2.5; steriliser supplement for pressure at altitude).

### 5.5 The newborn warm-up pocket
A sewn pouch of wool with a head opening, large enough to hold a 3.5 kg baby against the mother's bare chest with her shirt over both. It keeps the baby upright and skin-to-skin while she moves. Substitute: a wrap or scarf tied round both. This is a convenience, not a tested device; check the baby's colour and breathing every few minutes.

## 6. Substitutions and tool-making paths
- **No scale:** estimate soaked cloths from Table 2, or use a cup. A fully soaked towel holds about 250–500 mL (original §6.1); a small cup holds 250 mL, so compare it to a cup of water poured in.
- **No watch:** use the pendulum (§5.2), a candle marked in hours (A05 lighting chapter when available), or the sun's position; the timekeeper writes each reading on paper.
- **No thermometer:** warm hand to the baby's chest and the sole of the foot; cold feet and a cool trunk mean act.
- **No cuff:** use pulse alone (§8.3). A pulse of 110/min or more after birth is the original's alarm.
- **No misoprostol or tranexamic acid:** the non-drug measures (breast, massage, emptying the bladder, compression) are the plan; no herb substitutes (§13).
- **No clean cloth:** boil any cotton cloth 10 minutes and dry it in sun or in a hot-iron press; see Vol 3 Ch 1 §5.3.

## 7. Prevention first
Prevention beats rescue because the supplies and time are never enough once bleeding starts:
- **Before labour:** treat anaemia in pregnancy (iron-rich foods, original §2.3); plan the birth room and stove (original §2.5); identify high-risk women (original §2.2) and plan to have the best-trained helper near.
- **During labour:** keep her drinking and eating, empty bladder every 2 hours, upright positions.
- **At birth:** baby on the chest, delay cord cutting 1–3 minutes, no pulling on the cord, immediate breastfeeding.
- **After birth:** fundal massage and the six-hour watch (original §3.8).

## 8. Steps and numbers (standard conditions first)

### 8.1 Estimating blood loss after birth
**Normal:** about 300–500 mL (original §3.6). **Heavy bleeding (PPH):** loss over 500 mL, or bleeding that is rapid, or any sign of shock (§8.3).

**Table 2. Count of soaked items to blood volume** (assumptions: a heavy pad holds 50–100 mL and a towel 250–500 mL, from original §6.1; these are not measured values).

| Soaked heavy pads | Soaked towels | Blood lost (mL) low–high |
|---|---|---|
| 2 | 0 | 100–200 |
| 4 | 0 | 200–400 |
| 6 | 0 | 300–600 |
| 0 | 1 | 250–500 |
| 2 | 1 | 350–700 |
| 4 | 1 | 450–900 |
| 0 | 2 | 500–1,000 |
| 4 | 2 | 700–1,400 |

Worked example: four pads and one towel are soaked. Low = 4 × 50 + 1 × 250 = 450 mL; high = 4 × 100 + 1 × 500 = 900 mL. The honest statement is "between 450 and 900 mL, so probably over the 500 mL line; treat as PPH".

**Rate.** A loss of 500 mL in 30 minutes is 16.7 mL/min. If a pad soaks in under 30 minutes (original §6.1), treat as heavy bleeding whatever the total.

**Weighing.** If a scale is available, weigh each soaked cloth, subtract the dry cloth weight, and assume 1 g ≈ 1 mL of blood. The assumption is close but unverified at the 5% level.

### 8.2 Percent of blood lost
Assumption: near-term blood volume of about 100 mL/kg (a commonly quoted obstetric planning figure; not re-verified this run). Then:

percent lost = blood lost (mL) ÷ (100 × body mass kg) × 100.

**Table 3.**
| Mother's mass | Blood volume | 500 mL | 1,000 mL | 1,500 mL |
|---|---|---|---|---|
| 45 kg | 4,500 mL | 11.1% | 22.2% | 33.3% |
| 55 kg | 5,500 mL | 9.1% | 18.2% | 27.3% |
| 65 kg | 6,500 mL | 7.7% | 15.4% | 23.1% |
| 75 kg | 7,500 mL | 6.7% | 13.3% | 20.0% |

Worked example: a 55 kg mother loses 1,000 mL. 1,000 ÷ 5,500 = 0.1818 = 18.2%. The same loss is 22.2% for a 45 kg mother. Small, anaemic or underweight mothers have less reserve, which is why anaemia treatment in pregnancy is prevention. This table says how much blood is gone, not how sick she is; read it with §8.3.

### 8.3 Shock index: pulse ÷ systolic blood pressure
**Formula:** SI = pulse (beats/min) ÷ systolic blood pressure (mmHg).
**Reading** (Fig 6; thresholds from the literature are about 0.9 to 1.0; a 2016 cohort found 0.52–0.89 as the normal range in the first postpartum hour): under 0.90 usual; 0.90–0.99 watch every 5 minutes; 1.00 or more act now as for shock. Worked example: pulse 110, systolic 100: 110 ÷ 100 = 1.10; act.

**Pulse counting.** Count beats at the wrist for 15 s and multiply by 4 (resolution 4/min), or 30 s × 2. A 6-second count × 10 is coarse (resolution 10/min). Count the pulse in the same hand's wrist each time and write it down.

**Without a cuff.** Use pulse alone: the original treats a pulse above 110/min after birth as an alarm. At a systolic of 100 mmHg, a pulse of 90 gives SI 0.90 and a pulse of 100 gives 1.00. So at normal pressures, a pulse that climbs from 80 to 100 over an hour after birth is a rising warning even if no blood is seen. Add colour (pale lips, inner eyelids), thirst, yawning, restlessness, cold sweat (original §3.8).

**What to do** when SI is 0.9 or higher with bleeding: follow the original §6.1 sequence (shout for help, baby to breast, fundal massage, empty bladder, check placenta and tears, compression if trained), then lie flat with legs raised, keep warm, give sips of salted or sweet drink if awake and not vomiting.

### 8.4 Uterotonic and tranexamic-acid arithmetic
**Warning.** These are drugs. Give them only if you have them, if the label confirms the strength, and ideally with a trained person. Doses below are the fixed WHO figures that the original Vol 3 Ch 4 §6.1 already cites; the arithmetic is the new part. Not specialist-reviewed.

**Misoprostol (tablet strength assumed 200 mcg; read your label).**
| Purpose | Dose | Tablets of 200 mcg | Route |
|---|---|---|---|
| Prevention when oxytocin is unavailable (right after birth, WHO) | 600 mcg | 600 ÷ 200 = 3 | by mouth |
| Treatment of heavy bleeding when no IV oxytocin (WHO) | 800 mcg | 800 ÷ 200 = 4 | under the tongue |
If the tablets are 100 mcg, the tablet count doubles (6 and 8); if 25 mcg, it multiplies by eight. **Count tablets against the label strength, every time, aloud with a second person.** Fever and shivering for a few hours are known side effects, not infection. Do not give more than the label directs. Do not give in pregnancy before birth (it causes contractions).

**Tranexamic acid, within 3 hours of birth (WHO).** The WHO text read this run: women with clinically diagnosed PPH should receive 1 g (as 100 mg/mL solution) intravenously at 1 mL per minute (over 10 minutes), within 3 hours of delivery, followed by a second 1 g dose if bleeding continues after 30 minutes or resumes within 24 hours.
- 1 g at 100 mg/mL = 1,000 ÷ 100 = 10 mL; at 1 mL/min = 10 min.
- If the ampoule is 500 mg in 5 mL (100 mg/mL), one dose = 2 ampoules, two doses = 4 ampoules.
- If the strength is different, work from the label: volume (mL) = dose (mg) ÷ strength (mg/mL).
- Intravenous giving needs training. This chapter does not teach it. Oral tranexamic acid is not an established treatment for bleeding after birth (original §6.1, unverified).

**Oxytocin** needs refrigeration and injection; it will probably not exist (original §6.1).

### 8.5 Why drying and warming matter: the evaporation bound (Fig 7)
A wet newborn has water on skin and hair. Evaporating water takes heat of about 2,430 kJ per kg (assumption; latent heat near skin temperature). If that heat came only from the baby's body, with body heat capacity about 3.5 kJ/kg/K, the fall in temperature would be

ΔT = (water g ÷ 1000 × 2430) ÷ (baby mass kg × 3.5).

Worked example: a 3.5 kg baby with a 30 g film of fluid: (0.030 × 2430) ÷ (3.5 × 3.5) = 72.9 ÷ 12.25 = 5.95 °C. Table 5 (computed in the script):

| Baby mass | 10 g | 20 g | 30 g | 50 g |
|---|---|---|---|---|
| 2.5 kg | 2.8 °C | 5.6 °C | 8.3 °C | 13.9 °C |
| 3.5 kg | 2.0 °C | 4.0 °C | 6.0 °C | 9.9 °C |
| 4.5 kg | 1.5 °C | 3.1 °C | 4.6 °C | 7.7 °C |

**This is an upper bound with assumed film masses.** Real babies get heat from the room, the mother and their own metabolism, and cool by other routes (convection, conduction, radiation) as well, so true falls will differ. The lesson is size and direction: small babies cool fastest, and even a thin film of wet matters. Dry thoroughly, replace the wet cloth, put on a hat, place skin-to-skin, cover both.

**Temperature bands** (WHO, as quoted in two PMC reviews read this run): normal axillary 36.5–37.5 °C (97.7–99.5 °F); mild hypothermia 36.0–36.4 °C; moderate 32.0–35.9 °C; severe below 32 °C.

### 8.6 Checking the newborn's warmth without a thermometer
Place a bare hand on the baby's chest and then the foot. Chest warm and foot warm: adequate. Chest warm, foot cool: borderline, wrap and keep close. Chest cool: cold; act now. This hand test is a teaching rule, unverified in field studies, and is not a substitute for a thermometer.

**If cold:** skin-to-skin on the mother's bare chest, covered with a blanket and hat; room at about 24 °C (original §2.5); feed as soon as the baby will suckle; recheck in 30 minutes. If still cold after an hour, or if the baby is also floppy, not feeding, or breathing fast, treat as a danger sign (§8.8).

### 8.7 Baby not breathing: counting the rhythm
The original card says: dry and rub 10–15 s, head neutral, 5 rescue breaths over mouth and nose, check heart rate, compressions only if the heart rate is below 60 after 30 s of good breaths (§7.1 of the original). Arithmetic you need:
- **Breaths:** 40–60 a minute = one breath every 1.5 to 1.0 s.
- **Compressions with breaths (3:1):** 120 events per minute = 90 compressions + 30 breaths per minute; one 4-event cycle = 2 s.
- **Heart-rate threshold:** 60/min = 15 beats in 15 s; fewer than 15 beats in 15 s means below 60/min.
- **Resolution:** a 6-second count × 10 has a resolution of 10/min; use 15 s.
Teach the team to say "one-and-two-and-three-and-breathe" aloud, each cycle 2 seconds. Practise on a doll or a rolled blanket.

### 8.8 Newborn danger signs and escalation
From WHO young-infant danger signs (recalled from IMCI; X4 to confirm against the current WHO text): not feeding well, convulsions, fast breathing at 60/min or more, severe chest indrawing, fever 37.5 °C or higher, low temperature below 35.5 °C, movement only when stimulated, red or pus-draining navel with spread to the skin. Any one means: keep warm, keep feeding, reach the most skilled help available the same day, and use antibiotics if stocked (Vol 3 Ch 3 and Vol 9 Ch 4; dose by label). Without antibiotics, a newborn with sepsis often dies; prevention (clean cord, clean hands, dry cord stump) is the only reliable measure.

**Breathing count.** Count chest rises for one full minute while the baby is calm. 60 or more is fast. Do not count while crying.

### 8.9 Weight, feeding and the 10% line
Newborns lose weight in the first days and usually regain it by about two weeks (assumption: common clinical teaching, secondary sources). A loss of more than 10% of birth weight is the usual concern line.

| Birth weight | 7% loss | 10% loss (concern) | Regain target (by day ~14) |
|---|---|---|---|
| 2.5 kg | 2.325 kg | 2.250 kg | 2.5 kg |
| 3.0 kg | 2.790 kg | 2.700 kg | 3.0 kg |
| 3.5 kg | 3.255 kg | 3.150 kg | 3.5 kg |
| 4.0 kg | 3.720 kg | 3.600 kg | 4.0 kg |

Feed on demand, 8–12 times per 24 hours (assumption). Wet nappies: about one on day 1, two on day 2, three on day 3, four on day 4, six or more from day 5 (assumption: common teaching rule; unverified here). Stomach capacity is tiny at first: about 5–7 mL per feed on day 1, 22–27 mL on day 3, 45–60 mL by day 10 (secondary sources; unverified). Cup-feeding expressed milk if the baby cannot suckle: 60 mL/kg/day on day 1 is 210 mL/day for a 3.5 kg baby, about 26 mL per feed at 8 feeds; 150 mL/kg/day by day 7 is 525 mL/day, about 66 mL per feed at 8 feeds. These are planning figures from commonly cited ranges, not verified; breastfeeding on demand needs no calculation and is first choice. A baby who feeds poorly, is floppy or very sleepy is a danger sign (§8.8).

### 8.10 The clock card (Fig 8)
Write the times before you need them. If waters break at 06:00, the 18-hour mark is 00:00 the next day; labour starts at 06:00, the 24-hour line is 06:00 the next day; pushing starts at 06:00, the 2-hour mark is 08:00 and the 3-hour mark 09:00; the placenta due by 06:30 (30 min) and 07:00 (60 min); the six-hour watch ends 12:00. Calculated in the script §11. Fetal heart rate normal 110–160/min: in a 15 s count that is 27.5–40 beats, so more than 40 or fewer than 28 beats in 15 s is outside the normal range (original §3.3).

### 8.11 Dating the pregnancy (Naegele)
Due date = first day of last period + 280 days (40 weeks; 280 ÷ 7 = 40). The calendar form "add 7 days, subtract 3 months" can differ from the 280-day count by 0–2 days depending on month lengths (script §1: for a last period on 31 March 2026, +280 d = 5 January 2027, calendar form 7 January 2027). Use +280 days as the standard; either is accurate only to about ±2 weeks in practice. The 37-week and 42-week marks from the same start are the "term" and "post-term" lines; with a last period on 31 March 2026 they fall on 15 December 2026 (37 weeks) and 19 January 2027 (42 weeks). Fundal height in cm roughly equals weeks between 20 and 36 weeks (±2 cm; original §2.1); at week 28, expect 26–30 cm.

## 9. Standard, resource-constrained, emergency and last-resort conditions
| Condition | What changes |
|---|---|
| **Standard** | Trained attendant, thermometer, cuff, scale, sterile kit, misoprostol and tranexamic acid in date; a clean warm room; transport to surgery within hours; full use of §8. |
| **Resource-constrained** | Counting cloths, pulse alone, hand test for warmth, kitchen scale; non-drug measures first; a stockpile that is counted and rotated (§10); shared training. |
| **Emergency** | No trained attendant: follow original §0 cards in order; use Fig 8 and Table 2; call for the most experienced person in the group; keep mother and baby together and warm; use what the label allows. |
| **Last resort** | Nothing but hands and cloth: baby on chest, fundal massage, empty bladder, firm pressure on bleeding tears, legs raised, warm drinks, and honest presence. No herbs to start contractions (§13). Obstruction or eclampsia may be fatal without surgery or magnesium; comfort is the care. |

## 10. Resource use and supply budget
Assumptions: crude birth rate 12–20 per 1,000 people per year (15 used), PPH about 6% of births (a commonly quoted global figure, not Alberta-specific, unverified here).

| Population | Births/yr | Prevention tablets (3 each) | Expected PPH/yr | Treatment tablets (4 each) | Chance of at least one PPH in a year |
|---|---|---|---|---|---|
| 100 | 1.5 | 4.5 | 0.09 | 0.36 | 8.6% |
| 300 | 4.5 | 13.5 | 0.27 | 1.08 | 23.7% |
| 1,000 | 15.0 | 45.0 | 0.90 | 3.60 | 59.3% |
| 3,000 | 45.0 | 135.0 | 2.70 | 10.80 | 93.3% |
The probability column is 1 − e^(−λ), λ = births × 0.06. For a community of 1,000 with 15 births a year, plan 45 prevention tablets plus enough for three treatments (12), 57 tablets per year, and note that the chance of three or more PPH events in one year is about 6.3% under these assumptions. Rotate stock by expiry date; heat and humidity degrade misoprostol (check label).

**Birth kits.** Per birth (original §2.5): 2 cord ties, 1 blade, 6–10 clean cloths, 30 pads. For 15 births a year: 30 ties, 15 blades, 90–150 cloths, 450 pads. Make cloths from worn cotton; pads can be re-boiled and re-used.

**Fuel and water.** A birth needs about 10 L boiled-and-cooled water (original §2.5), plus warm-room fuel (A05 heating chapters).

## 11. Environmental limits
- **Cold (prairie and boreal winter):** the room must be warmed before labour (original: stove running 2 hours beforehand); keep draughts off the baby; delivery outdoors or in a cold shelter risks newborn hypothermia at once; see §8.5 and Fig 7.
- **Heat:** do not over-wrap; a hot, flushed baby is also a danger sign. Keep out of direct sun.
- **Smoke and carbon monoxide:** a stove in a closed birth room needs ventilation (Vol 1 Ch 3); headache, drowsiness or flushed skin in mother or baby is an emergency.
- **Altitude and distance:** transport times determine whether obstetric emergencies are survivable. Count hours to the nearest skilled care; plan relocation of high-risk women before term (original §2.2).
- **Wet and mud:** keep the birth area dry and clean; mud contamination of the cord stump increases tetanus and infection risk.

## 12. Inspection and tests
1. **Blood-loss tally check:** two people count soaked items separately and compare; disagreement over 100 mL means weigh them.
2. **Pulse-count test:** each team member counts the same person's pulse for 15 s and multiplies by 4; differences over 8/min mean re-train.
3. **Dose-reading test:** every time, the person drawing a dose reads the label aloud and a second person confirms strength, dose and tablet/ampoule count. Record in the log.
4. **Timer test:** compare the pendulum or hourglass against a clock over 10 minutes; record error.
5. **Warmth drill:** practise drying, hatting, skin-to-skin and cord care on a doll; time it; target under 60 seconds to dry and cover.
6. **Resuscitation rhythm drill:** practise "one-and-two-and-three-and-breathe" for 2 minutes with a metronome or watch; target 90 compressions and 30 breaths per minute.
7. **Paper-only walkthrough:** have a person who has not read the chapter use Fig 6 and Fig 8 and Tables 2 and 4 to work three invented cases without help.

## 13. Failure modes
| Failure | Cause | Result | Prevention |
|---|---|---|---|
| Blood loss underestimated | Visual guess; hidden bleeding inside the womb | Delayed treatment | Count and weigh; watch the womb, pulse and colour |
| Wrong tablet count | Strength misread; 100 mcg tablets treated as 200 mcg | Under- or overdose | Read the label aloud; second person checks |
| Misoprostol given before birth | Confusion with prevention dose | Contractions; baby harmed | Give only after the baby is born |
| Herbal "labour starters" or ergot-type plants | Belief that natural is safe | Ruptured womb, bleeding, fits (original §4) | Do not use; Vol 3 Ch 3 §6.6 |
| Wet newborn left uncovered | Delay | Cold stress, low sugar, poor feeding | Dry, hat, skin-to-skin, feed |
| Overlong pushing with no clock | No timer | Exhaustion, infection, missed obstruction | Fig 8 clock; escalate at 2–3 h |
| Cord pulled | Impatience | Retained placenta, inverted womb, bleeding | Wait; gentle controlled traction only per original §6.3 |
| Dirty hands, cloths | Poor hygiene | Mother and baby infection | Vol 3 Ch 1 |
| Pulse counted wrongly | Short count | False comfort or false alarm | 15 s count, two counters |

## 14. Troubleshooting
| Symptom | First check | Likely meaning | Action |
|---|---|---|---|
| Soaking a pad in under 30 min | Womb firm? | Atonic womb or tear | Massage, empty bladder, check placenta and tears; original §6.1 |
| Womb soft and high | Bladder full? | Atony | Empty bladder, massage, breastfeed |
| Pulse rising, bleeding looks small | Womb size, colour | Hidden bleeding | Treat as PPH; raise legs, keep warm |
| Baby cold, sleepy | Chest hand test | Cold stress | Skin-to-skin, hat, feed, recheck |
| Baby breathing over 60/min | Count a full minute | Possible infection | Keep warm, feed, seek skilled help; antibiotics if stocked |
| Mother fever after day 1 | Temperature twice daily | Infection | Fluids, rest, antibiotics if stocked (original §6.7) |
| Weight down over 10% | Feeding positions, number of feeds | Poor milk transfer | Feed 8–12 times, check latch, weigh again in 24 h |
| Pushing over the time line | Position, fluids | Slow progress or obstruction | Change position, drink, rest, escalate per original §6.2 |

## 15. Maintenance
- **Kits:** re-boil cloths and blades after each use; re-check ties and jars monthly; replace sealed items every 6 months in winter conditions (condensation).
- **Drugs:** read expiry dates on receipt and every 3 months; keep misoprostol dry and cool; record each dose and the reason.
- **Skills:** repeat drills twice a year; teach one new person each spring.
- **Records:** keep a bound birth log (Fig 8 plus notes) per birth; review each outcome with the group.

## 16. Risks and limits of this chapter
- **Not specialist-reviewed.** Dose figures are fixed examples from WHO text read by search excerpt; they are not a prescribing reference.
- **Estimates are not measurements.** Blood-volume per kilogram, soaked-item holdings, film mass on a newborn, stomach capacities and wet-nappy rules are labelled assumptions.
- **Physiology differs.** A small, anaemic, ill or twin-pregnancy mother may be unsafe at figures that suit others.
- **Obstructed labour, eclampsia, severe sepsis and some bleeding cannot be treated in the field.** Prevention, early relocation and honest comfort are the response.
- **No unvalidated procedure** is recommended here. Bimanual compression, aortic compression and manual removal of the placenta need hands-on training (original §6.1, §6.3).

## 17. Cross-references
- Original Vol 3 Ch 4 §0 (emergency cards), §2.5 (supplies), §3 (normal birth), §4 (mistakes), §6 (complications), §7 (newborn resuscitation), §8 (newborn care), §13.3 (log).
- Vol 3 Ch 1 (hand-washing, sterilising, wounds, tetanus table; see A03 wound care and disinfectant supplements, correction notes C-A03-2 and C-A03-5).
- A03 rehydration chapter (ORS) for diarrhoea in infants and children.
- Vol 3 Ch 3 §1 and §6.6 (antibiotics; plants not to use in pregnancy); Vol 3 Ch 5 (surgery limits); Vol 3 Ch 6 (maternal mental health).
- Vol 1 Ch 1 §1.10 (nitrate in infant water); Vol 1 Ch 3 (heating); Vol 1 Ch 4 (bleeding, shock, CPR).
- Vol 8 Ch 5 (community maternal-child programme); Vol 9 Ch 4 (drug stock and shelf life); Vol 10 Ch 2 and Ch 4 (quick cards and decision trees).
- A05 heating and lighting chapters for room warming and a time-keeping candle (when drafted).

## 18. Illustrations
- **A03 Fig 6** shock-index lookup grid, with hatch patterns for each band: development/illustrations/A03/A03-fig6-shock-index-lookup-grid.svg
- **A03 Fig 7** upper-bound cooling of a wet newborn, axes in grams and °C, three baby masses in different line styles: development/illustrations/A03/A03-fig7-wet-newborn-cooling-bound.svg
- **A03 Fig 8** birth-room clock card for hand-copying: development/illustrations/A03/A03-fig8-birth-room-clock-card.svg
All three are original monochrome SVG, not to scale (charts have printed axes), generated by review/calc/A03_ch4_make_figures.py, rendered and viewed once; print proof and paper walkthrough pending.

## 19. Printed cards (copy by hand)
**Card A — Bleeding after birth.** Shout for help. Baby to breast. Massage the womb until hard. Empty the bladder. Check placenta and tears. Count cloths (4 pads + 1 towel = 450 to 900 mL). Pulse every 5 min: 100 or more and rising, or SI 1.0 or more, act now. Legs up, warm, sips. Drugs only by label.
**Card B — Baby just born.** Note the time. Dry hard. Hat. Skin to skin. Count breathing: 60 or more per minute is fast. If not breathing by 30 s: breaths 1 per 1 to 1.5 s, heart under 60 (fewer than 15 beats in 15 s) then 3 compressions : 1 breath.
**Card C — Clock.** Waters 18 h. Labour 24 h. Pushing 2 h later baby, 3 h first baby. Placenta 30 min, 60 min. Watch 6 h.

## 20. Sources and verification status
**Label: Draft; Calculation-checked; Source-supported at excerpt level only for the items named below; Not specialist-reviewed; Not physically tested.**
- WHO PPH recommendations (2012 IRIS PDF; tranexamic acid text quoted in a 2022 PMC scoping review PMC9223501; uterotonic summary PMC12071287), search excerpts read 2026-12-03: oral misoprostol for prevention when oxytocin unavailable, 800 mcg sublingual for treatment, tranexamic acid 1 g IV over 10 min within 3 h, second 1 g after 30 min if bleeding continues or within 24 h if it resumes. The 600 mcg prevention figure and tablet strength were not independently read in full this run; the original already states it.
- Shock index: PMC5173287 (normal range 0.52–0.89 in first postpartum hour); other search excerpts give thresholds about 0.9–1.0. Excerpts only; threshold choice here is a working choice.
- Newborn temperature bands: PMC3001630 and PMC6491068 (WHO bands quoted), and a WHO thermal-protection brief (36.5–37.4 °C); excerpts only.
- Calculations: review/calc/A03_ch4_birth_calc.py; output review/calc/A03_ch4_birth_calc.out.txt; 0 check failures; own arithmetic only; not independently re-run by a second person.
- **Unverified:** blood volume 100 mL/kg, soaked pad and towel holdings, film mass of fluid on newborns, latent heat and heat capacity values, pendulum timer in hand, stomach capacities, feeding mL/kg/day, wet-nappy counts, PPH incidence 6%, crude birth rate, WHO IMCI young-infant signs (recalled), Pinard horn dimensions, warm-room fuel requirements, all hand tests.
- **Needs specialist review before any reliance:** every dose; shock-index action thresholds; newborn danger signs; bimanual and aortic compression (not taught here); any antibiotic use; Alberta-specific transport and regulation.
- **Needs physical test:** pendulum timer, hand-warmth test, pulse-count agreement, dose-reading drill, warm-up pouch, doll drills.
