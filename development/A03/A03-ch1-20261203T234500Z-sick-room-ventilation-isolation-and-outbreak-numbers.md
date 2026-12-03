# A03 Ch1 supplement — Sick-room, airing, isolation clocks and outbreak numbers

Status: additive development draft for Volume A03 (Medicine, healthcare and public health). It extends original Vol 3 Ch 1 §8.3–8.4, §9 (Sick Rooms, Isolation and Outbreaks) and Checklist D, none of which is edited. Labels: **Draft; Calculation-checked by the author (review/calc/A03_ch1_sickroom_calc.py, output saved in review/calc/A03_ch1_sickroom_calc.out.txt, 0 fails); Source-supported at excerpt level only for the three figures named in §20. NOT specialist-reviewed. No physical test; no room in this chapter has been measured.** The Wells-Riley risk figures are a planning model fed by assumed inputs: they rank options, they do not predict who will fall ill. Nothing here replaces a trained nurse, doctor or public-health officer; where one exists, their instruction overrides this text.

## 1. Purpose
The original tells a settlement to put a sick person in a separate room, open a window "for 10 minutes several times a day", isolate "about 5–7 days", and quarantine arrivals "7–14 days". Those are the right instincts, and they are stated without numbers. In a cold climate that is exactly where groups fail: a window is shut because the stove cannot keep up, a patient is released a day early because nobody wrote down the start date, a carer is exposed for eight hours in an unventilated 30 m³ room, and one case becomes twelve.

This supplement adds:
1. **How much air a window moves, and how long it takes to clear a room** (§8.1–8.2, Fig 9), so airing is timed, not guessed.
2. **What airing costs in firewood**, so that a winter group can plan it (§8.3).
3. **A carbon-dioxide rule of thumb** for telling a stale room from an aired one without instruments for germs (§8.4).
4. **A relative-risk table** (Wells-Riley) showing how room air changes, hours of exposure and a patient's mask change a carer's risk (§8.5).
5. **An outbreak-size table and a "how much spread must we stop" rule**, with the arithmetic of why a small settlement cannot wait (§8.6, Fig 10).
6. **An isolation calendar method** that turns "until 48 h after the last symptom" into a date and hour on a card (§8.7).
7. **A sick-room layout, dressing order and supply budget** for a 60-person settlement through a 14-day outbreak (§8.8, §8.9, Fig 11).

## 2. Principles
1. **Separate first, explain second.** A sick person alone in an aired room is less of a danger than the same person in the main living space with the best intentions.
2. **Air is the cheapest disinfectant, and the one that costs heat.** Every air change in winter is a measurable bundle of firewood (§8.3). Short bursts beat a permanently cracked window.
3. **Write the clock down.** Every isolation rule in the original is a time rule. A rule without a start date and hour written on a card is a rule that will be broken by kindness.
4. **Control by source, not by blame.** Never shame the sick (original §9.5). People hide illness they fear will be punished, which is the opposite of what the numbers need.
5. **Protect the carers.** If the two or three people who nurse are lost, the rest of the group loses its safeguard. Preserve essential personnel (project doctrine, 2026-12-02).
6. **Models are lanterns, not maps.** The risk numbers in §8.5 and §8.6 assume a well-mixed room and a well-mixed group. Real rooms have corners and real groups have clusters. Use the tables to compare options, and say plainly when a number is an assumption.
7. **Honesty about untreatable illness.** Isolation cannot cure measles, severe influenza or TB. It limits spread and lets carers focus. The chapter does not suggest that any measure here replaces treatment.

## 3. Prerequisites
- Original Vol 3 Ch 1 read through §2 (how infections spread), §3 (hand-washing), §4.2 (bleach table), §8.4 (laundry), §9 (sick rooms) and Checklist D.
- A03 disinfectant arithmetic supplement (bleach strengths, decay) and A03 rehydration chapter (ORS mixing) for diarrhoeal illness.
- A watch or timer, or the pendulum timer described in the A03 Ch4 supplement §5.2 (about 2.0 s period for a 1.0 m string; calculation T = 2π√(L/g) = 2.006 s, small swings only).
- A tape or string marked in metres, a notebook, and a pencil that is kept in the room for the patient card (§8.7).
- Someone named as the settlement's hygiene lead (original §9.5) with authority to close a room.

## 4. Materials and standards
| Item | Standard condition | Resource-constrained | Emergency / last resort |
|---|---|---|---|
| Room | Separate room, door and window, near latrine if diarrhoea | A lean-to, cabin end or tent with a door flap | A curtain line across a corner, patient's bed against an outside wall and a window opening (distance at least 2 m from the next bed) |
| Window | Opening sash of at least 0.25–0.5 m² | A pane removed or hatch propped | A door held open with a draught screen; cut a vent hole in a tarp |
| Water and soap at door | Jug, basin, bar soap, cloth for each person | Bucket with a nail-hole spigot, ash lye soap or plain ash and water | Water poured by a helper onto cupped hands; hand-rub as in original §4.3 |
| Mask for carer | N95 for measles and TB if any exist; cloth mask otherwise | Three layers of tightly woven cotton, washed daily | Cloth over nose and mouth, replaced when damp; keep distance |
| Mask for patient | Surgical or cloth mask for coughing patient | Cotton cloth, three layers | A scarf worn loosely over mouth and nose while carers are in the room |
| Gloves | Disposable gloves for body fluids | Washable rubber gloves, scrubbed with 0.1% bleach between uses | Clean bags over hands, tied at wrist; wash hands afterwards |
| Bleach | 5% bleach stock, measured by syringe or marked spoon | Any stock, strength rescaled by the label (A03 disinfectant supplement) | No stock: scalding water and soap, then sun and air-drying |
| Laundry | Boil or hot wash at 60 °C or more | Soak in 0.1% bleach 30 minutes, rinse | Keep soiled cloth in a sealed bag for 1–2 weeks (original §8.3 lice entry); treat separately |
| Record | Printed patient card (§8.7) | Hand-ruled card | Note chalked inside the door with date and hour of onset |

## 5. Tools and how to make them
### 5.1 A measured window
1. Measure the open part of the window: width × height in metres. A common sash window open fully is about 0.5 m × 1.0 m = 0.5 m². Record it on the room card.
2. If the window is too small, open the door too (see §8.1 on cross-flow). Never open a door to the hall of a shared dwelling if the air will blow into the living space; open an outside door instead.
3. Place a strip of paper or a thread on a stick near the opening to watch the air direction. If it hangs still, the airflow is almost nothing, and the time in §8.2 will be longer than the table says.

### 5.2 A hand-wash station that runs on little water
A bucket (10–20 L) with a nail hole 3 mm across drilled near the base and plugged with a twig; pull the twig to wash and replace it afterwards. Planning figure in §8.9: 0.5 L per wash (assumption; measure your own and replace it). Soap on a string beside it.

### 5.3 A chalk or pencil room card
Fixed beside the door; holds: patient name, date and hour symptoms began, date and hour last symptom ended, isolation end (§8.7), name of carer, and the last airing times. A card is worth more than an instruction because it cannot forget.

### 5.4 A smoke test
To see the direction of airflow safely: a pinch of chalk dust or flour puff, or the thread in §5.1. Do not use burning materials near bedding or oxygen of any kind.

### 5.5 A cloth mask
Three layers of tightly woven cotton (a tea-towel or shirt weave that you cannot see through held against daylight), cut 20 × 15 cm, hemmed, with ties at the corners or loops around the ears. Wash daily at 60 °C or boiled 10 minutes; dry fully before reuse. Planning count in §8.9: three per carer in rotation. A cloth mask is not tested here; the original (§9.2) says it mainly protects others from the wearer.

## 6. Substitutions and tool-making paths
- **No separate room.** Use a bed on the far side of the largest room, a curtain, and a second window or door opened. Move everyone else out for the day if the illness is airborne (measles, TB, chickenpox). A shared sleeping space is the worst case: put the sick person nearest the outside wall.
- **No window opens.** Remove a pane, saw a vent hole in a plank wall, or lift a roof sheet. A vent hole 0.1 m² (about 30 × 30 cm) high on one wall and another low on the opposite wall gives cross-flow.
- **No bleach.** Soap and hot water for hands and surfaces; boiling for cloth and dishes; sunlight and drying for mattresses. A03 disinfectant supplement covers which of these is not enough for faecal material.
- **No mask.** Distance (more than 2 m where possible), short visits, a cloth held over the nose for the carer and a scarf for the patient, and airing before and after each visit.
- **No thermometer.** Use hand-on-forehead and the vital-sign methods in original Vol 3 Ch 1 revision pass 4 addendum §B.
- **No watch.** Count the pendulum or a steady tune; the card records the day number rather than the hour if the hour is not known.

## 7. Steps — the sick-room procedure in four operating conditions
### 7.1 Standard conditions
1. **Choose the room** (§4): door, window, 30 m³ or similar, close to the latrine if diarrhoea. Record the volume (length × width × height).
2. **Set up the door station** (Fig 11): jug, basin, soap, cloth, bleach dip for boots (0.05%), hook, masks, gloves.
3. **Assign one carer per patient** (not pregnant, not a small child, not an older adult, not immunocompromised). A second carer is trained to relieve.
4. **Write the patient card** (§5.3, §8.7) on the first day. Fix start and end dates by the table in §8.7.
5. **Air by the clock** (§8.2): open the window fully for the time in the table, at least four times a day, and always before a carer enters for a long task and after a coughing fit.
6. **Clean**: wipe touched surfaces with 0.1% bleach daily, commode with 0.5%, floor once daily with a wrung cloth. Quantities in §8.9.
7. **Handle laundry as in §8.9**; do not shake soiled cloth.
8. **Close the room only when the card says the clock has run out** and the patient has been well for the stated time.

### 7.2 Resource-constrained conditions
Same steps, but: one bucket station used by carer only; one mask rotated with daily washing; bleach replaced by hot soapy water for hands, dishes and cloth; airing by bursts timed with the pendulum; patient and carer eating separately from the group; the card kept in chalk. Reduce the number of visits to the room: a "round" brings water, food, medicine, bedding and the commode change in a single entry, rather than five separate ones.

### 7.3 Emergency conditions
Several people sick at once and one room too few: **cohort** (group) patients with the same illness, with the same carer, in one aired room, rather than spreading carers across several. Never cohort a patient with an unknown illness with one who has a known illness. Use a second room for suspected cases. Everyone arriving at the door station washes and dons mask and apron. Apply §8.6: if more than half of the likely spread cannot be stopped, the plan must also reduce the number of contacts (cancel gatherings, stagger meals, split work parties). Keep records (original §9.3).

### 7.4 Last resort
The group has no spare room, no bleach and no masks and an airborne disease has appeared. In order of value: **(1)** open the nearest large space to the sick (barn, shed, tent) and move the sick there, if they can be kept warm; **(2)** move the well out to a second shelter and leave the sick with one carer; **(3)** keep the sick person at the window end, all others at the far end with their backs to the sick, and air the room by cross-flow; **(4)** at all times keep the carer's visits short and the carer's face covered; **(5)** accept that carer infection is likely and plan a replacement. Consequences of inaction at this point: for a measles-like illness the number of people infected approaches the whole susceptible group (§8.6). Stop condition: when the number of ill carers makes continued nursing impossible, move the entire group out of the contaminated space to clean quarters and stay until the clock in §8.7 has run out.

## 8. Measurements, calculations and worked examples
All numbers below are reproduced by `review/calc/A03_ch1_sickroom_calc.py`. Assumptions are marked.

### 8.1 Room volume and air through a window
**Formula.** Room volume V = length × width × height. Air through an open window in a steady wind, estimated as **Q = E × A × U**, where A is the open area (m²), U the wind speed (m/s) and E an effectiveness number, **assumed 0.25–0.35 for wind at right angles to the opening** (this is a commonly quoted engineering rule of thumb; no primary source was checked in this run). Air changes per hour **ACH = 3600 × Q / V**.

**Worked example.** Room 3 m × 4 m × 2.5 m = 30 m³. Window open 0.5 m², wind 1 m/s, E = 0.3. Q = 0.3 × 0.5 × 1.0 = 0.15 m³/s = 540 m³/h. ACH = 540/30 = **18**.

| Open area A (m²) | Wind U (m/s) | E | Q (m³/h) | ACH in 30 m³ |
|---|---|---|---|---|
| 0.10 | 0.5 | 0.25 | 45 | 1.5 |
| 0.25 | 1.0 | 0.30 | 270 | 9.0 |
| 0.50 | 0.5 | 0.25 | 225 | 7.5 |
| 0.50 | 1.0 | 0.25 | 450 | 15.0 |
| 0.50 | 1.0 | 0.35 | 630 | 21.0 |
| 0.50 | 2.0 | 0.35 | 1,260 | 42.0 |

(All rows are in the script output; the 0.25 m² row uses E = 0.30 and is checked there.) **On a calm day (U near 0) the formula gives almost nothing**: rely on the stove draught and a second opening, and lengthen airing. A closed winter room leaks about **0.3–1 air changes per hour** (assumed; real rooms vary widely).

### 8.2 How long to clear a room
After the source of contamination is removed or reduced, well-mixed old air falls as **fraction left = e^(−ACH × t)**. Time to remove a fraction p: **t = −ln(1 − p) / ACH**.

| ACH | 90% cleared (min) | 99% cleared (min) | 99.9% cleared (min) |
|---|---|---|---|
| 0.5 | 276 | 553 | 829 |
| 1 | 138 | 276 | 414 |
| 3 | 46 | 92 | 138 |
| 6 | 23 | 46 | 69 |
| 12 | 12 | 23 | 35 |
| 18 | 8 | 15 | 23 |

**Worked example.** At 18 ACH, 10 minutes leaves e^(−3) = 0.0498, about 5% of the old air. At 6 ACH, 10 minutes leaves e^(−1) = 0.368, 37%. At 0.5 ACH (closed room), 99% takes 9.2 hours (552.6 min; hand check ln 100 = 4.605; 4.605 / 0.5 = 9.21 h).

**Reading the table.** The original says measles stays infectious in the air for about two hours after the patient leaves. Two hours at 0.5 ACH clears only 1 − e^(−1) = 63%; at 3 ACH, 1 − e^(−6) = 99.75%. A closed small room should therefore be treated as contaminated for the whole two hours unless aired for 20–30 minutes at high flow. **The WHO guideline on natural ventilation (excerpt seen: "airborne precaution room: ≥12 ACH") is the benchmark** for rooms nursing airborne infections; the original's "10 minutes several times a day" gives air changes that vary from 3 to 18 depending on the day and window, but does not give 12 ACH continuously. For an illness that spreads on the breath, for such illnesses open the window for at least the 99% time in the table for your estimated ACH (23 minutes at 12 ACH, 46 minutes at 6 ACH) before a carer stays long in the room, and keep it open whenever the stove allows.

### 8.3 What airing costs in firewood
Heating air by ΔT needs energy **E = V × ρ × cp × ΔT**, with ρ = 1.2 kg/m³ and cp = 1,005 J/(kg·K). One full air change of 30 m³ at ΔT = 35 K (indoor 15 °C, outdoor −20 °C) needs 30 × 1.2 × 1,005 × 35 = **1.27 MJ** (0.35 kWh). Assuming dry wood gives 15 MJ/kg and the stove delivers half of that to the room (assumption), one air change costs 1.27 / 7.5 = **0.17 kg wood**.

| Air changes | Energy at ΔT 35 K | Dry wood (assumed 7.5 MJ useful/kg) |
|---|---|---|
| 3 | 3.8 MJ | 0.51 kg |
| 6 | 7.6 MJ | 1.01 kg |
| 18 | 22.8 MJ | 3.04 kg |
| 12 ACH held 24 h | 365 MJ | 48.6 kg |

**Interpretation.** Bursts of 10 minutes at 6–18 ACH cost 1–3 kg of wood each. Four bursts a day cost about 4–12 kg wood. Holding 12 ACH all day costs about 49 kg a day, which is unrealistic in a cold settlement; therefore **use bursts, time them, and keep the patient warm and well covered by the stove during airing** (original §9.1 step 6). Air-only energy underestimates real cost, because walls and bedding also cool and must be reheated.

### 8.4 A carbon-dioxide rule of thumb for stale air
People exhale CO₂; stale air in a room rises in CO₂ roughly in proportion to the people per unit of ventilation. **Steady rise above outdoor air = G × n / Q**, with G the CO₂ produced per resting adult (assumed 0.0052 L/s) and n the number of people.

| People in 30 m³ room | ACH | Steady CO₂ (ppm; outdoor 420 ppm assumed) |
|---|---|---|
| 1 | 0.5 | 1,668 |
| 1 | 1 | 1,044 |
| 1 | 3 | 628 |
| 1 | 6 | 524 |
| 2 | 1 | 1,668 |
| 2 | 3 | 836 |
| 4 | 1 | 2,916 |
| 4 | 6 | 836 |

**What a group can do with it.** Without a CO₂ meter, the table is a guide: **a closed room (0.5 ACH) with one resting person reaches about 4 times outdoor CO₂ (1,668 vs 420 ppm); four people at 1 ACH reach about 7 times (2,916 ppm); four people at 6 ACH about 2 times (836 ppm)**. Headaches, stuffiness and sleepiness in a closed room are a prompt to air it. The numbers are model values; a primary source for a numerical CO₂ target is not checked here, and this chapter gives no pass/fail ppm limit (correction C-A01-SH-1 is gated on a source).

### 8.5 Relative risk for a carer or room-mate (Wells-Riley model)
**Formula.** P = 1 − exp(−I × q × p × t / Q), with I the number of infectious people, q the "quanta" emitted per hour, p the breathing rate (assumed 0.48 m³/h, resting 8 L/min), t the exposure time (h) and Q the room's clean airflow (m³/h = ACH × V). The quantum is a modelling unit defined by outbreaks; the q values below are assumptions: influenza-like q = 15, tuberculosis q = 1.25 and measles q = 100, the last chosen inside the range 79–128 per hour reported (seen in a search excerpt of a published reanalysis) for a measles outbreak. **The quanta rates were not verified in a primary source in this run and are very uncertain; do not quote the percentages as probabilities.**

**Worked example.** Influenza-like, 1 case, 30 m³ room at 0.5 ACH (Q = 15 m³/h), carer in the room 8 h: exponent = 15 × 0.48 × 8 / 15 = 3.84; P = 1 − e^(−3.84) = **97.9%**. At 6 ACH (Q = 180) the same exposure gives 1 − e^(−0.32) = **27.4%**.

| Illness (assumed q) | Closed room, 0.5 ACH, 1 h | 3 ACH, 1 h | 12 ACH, 1 h | 12 ACH, 8 h |
|---|---|---|---|---|
| Influenza-like (15) | 38.1% | 7.7% | 2.0% | 14.8% |
| TB (1.25) | 3.9% | 0.7% | 0.2% | 1.3% |
| Measles (100) | 95.9% | 41.3% | 12.5% | 65.6% |

**Effect of a mask on the patient** (assumed to reduce emitted q to a fraction f; value of f for cloth is unverified): influenza-like, 8 h, 0.5 ACH: f = 1.0 → 97.9%; f = 0.5 → 85.3%; f = 0.25 → 61.7%. At 6 ACH the same f values give 27.4%, 14.8% and 7.7%. **Reading:** ventilation and mask reduce risk by comparable amounts, together by more; neither takes risk to zero for a susceptible carer sitting for a long time with a coughing patient. This is why the original advises short visits and why measles is nursed only by carers who are already immune (people who have had it, or who were vaccinated, if that is known).

### 8.6 Outbreak size and the "how much must we stop" rule
For a well-mixed group with no prior immunity the fraction ultimately infected z satisfies **z = 1 − e^(−R₀ z)** (solved by repeated substitution in the script). The share of spread that must be stopped to keep each case from replacing itself is **1 − 1/R₀**, which is also the immune share needed to prevent sustained spread.

| R₀ | Share of group ultimately infected | Spread to stop (and immune share needed) |
|---|---|---|
| 1.2 | 31.4% | 16.7% |
| 1.5 | 58.3% | 33.3% |
| 2 | 79.7% | 50.0% |
| 3 | 94.0% | 66.7% |
| 5 | 99.3% | 80.0% |
| 12 | 100.0% | 91.7% |

**Worked example.** A settlement of 60 with an influenza-like illness at R₀ ≈ 2 and no control: 0.797 × 60 = **48 people** infected over the outbreak. If isolation, cohorting, masks and airing together prevent half of transmission, effective R falls to 1.0 and the outbreak does not take off. If the effective prevention is 40%, R_eff = 1.2, and about 31% (19 people) are infected. This is why "a little isolation" does not work and "a lot" does.

**When part of the group is already immune** (final size among 60 for one introduced case; the script's section 6):

| R₀ | 0% immune | 25% | 50% | 75% |
|---|---|---|---|---|
| 2 | 79.7% | 43.7% | 0% | 0% |
| 3 | 94.0% | 64.0% | 29.1% | 0% |
| 12 | 100.0% | 75.0% | 49.9% | 23.5% |

The zeros mean "the model gives no sustained spread", not "no one is infected": a few cases can still occur in a small group, and a real group is not well mixed. These figures show the logic for vaccination and for prior illness records: **an immune adult is an ideal carer**.

### 8.7 The isolation calendar (write it, do not remember it)
For every patient the card carries four lines: **onset (date/hour); last symptom (date/hour); earliest release (date/hour); who decided.** The original's periods are repeated with the arithmetic for each; "[UNCERTAIN — varies by disease]" in the original stays attached.

| Illness (from original §9.4) | Rule | Worked card example |
|---|---|---|
| Diarrhoea/vomiting | 48 h after the last loose stool or vomit (longer for typhoid or hepatitis A) | Last episode 10 Jan 18:00 → release 12 Jan 18:00 |
| Influenza-like | About 5–7 days from onset, and fever-free 24 h | Onset 10 Jan → earliest 15 Jan if fever-free from 14 Jan |
| Measles | From 4 days before to 4 days after rash onset; CDC surveillance manual states this, excerpt seen | Rash 10 Jan → infectious 6 Jan to 14 Jan (9-day window) |
| Chickenpox | Until all blisters crusted | Mark each day blisters are counted |
| Whooping cough | About 3 weeks of cough if untreated | Onset of cough 10 Jan → 31 Jan |
| TB | Months; ventilate; do not share small rooms | No date; treat as a long-term separation |
| Scabies/lice | Until treated and laundry done | Treatment and laundry both written |
| Impetigo | Until crusts have healed | Mark crust check dates |

**Contacts.** A person who was close to a measles case without immunity is conventionally watched for **21 days** after the last exposure (this figure is a recall of public-health practice, **not confirmed against a source in this run**; in the card, keep it with the label "unverified"). Counting from last exposure on 10 Jan gives 31 Jan (10 + 21 days). **Arrival quarantine** of 14 days from 1 Feb ends 15 Feb. The arrival-quarantine rule in the original is 7–14 days; the longer period covers more of the incubation spread of the illnesses likely to arrive by travellers, and the choice depends on how far the traveller has come and what illnesses are active where they came from.

**A ring-fenced check.** The card makes the end date a fact: the carer does not decide by mood, and the hygiene lead can check without a quarrel.

### 8.8 Dressing order and door station (Fig 11)
Figure 11 shows a 3 m × 4 m room with the door station on the hall side, the bed away from the door and the window at the far side so that cross-flow passes over the bed before leaving. The order of putting on and taking off is repeated from the original §9.1, now on a card to be fixed beside the door. **Taking off is where infection happens**: gloves first (peeled inside out), hands, eye cover, apron by the ties, mask by the ties, hands again.

### 8.9 Supply budget for a 14-day outbreak in a settlement of 60
Assumptions (each can be replaced by a measured figure): **three sick rooms**; each room-day uses 1 L of 0.1% for surfaces, 2 L of 0.5% for the commode, 3 L of 0.05% for the boot and hand dip, and 2 L of 0.1% for the floor.

| Item | Per room-day | 14 days, 3 rooms |
|---|---|---|
| 5% bleach for surfaces 0.1% (1 L × 20 mL/L) | 20 mL | 0.84 L |
| 5% bleach for commode 0.5% (2 L × 100 mL/L) | 200 mL | 8.4 L |
| 5% bleach for dip 0.05% (3 L × 10 mL/L) | 30 mL | 1.26 L |
| 5% bleach for floor 0.1% (2 L × 20 mL/L) | 40 mL | 1.68 L |
| **Total 5% bleach** | **290 mL** | **12.18 L** |

**Hand-washing water and soap.** At the assumed 0.5 L and 1.5 g of soap per wash, 60 people washing six times a day use 60 × 6 × 0.5 = 180 L of water and 0.54 kg of soap per day; doubling for outbreak (sick-room entries) gives 360 L/day; 14 days of soap is 7.56 kg. (The 0.5 L and 1.5 g are planning assumptions, not measurements.)

**Laundry.** Assume 3 kg of soiled cloth per patient per day and 10 L water per kg: 30 L. Heating from 5 °C to 60 °C needs 30 × 4,186 × 55 = 6.9 MJ (1.92 kWh), about 0.92 kg dry wood at 7.5 MJ useful per kg, for the water alone (pot and flue losses extra). Boiling 10 minutes (original §8.4) costs more.

**Masks and gloves.** Cloth masks: 3 rooms × 2 carers × 3 in rotation = 18. If N95-type respirators exist, a rotation among five paper bags of five days' rest per wearer is a practice reported in public-health guidance (unverified here): 6 carers × 5 = 30 respirators. Gloves, 8 pairs per room-day: 336 pairs for 14 days; if gloves are washed and reused the count halves, but washable gloves must be scrubbed with 0.1% bleach.

**Bleach strength.** All counts assume 5% bleach. If your label states another strength, scale by 5 / label percent (A03 disinfectant supplement; bleach loses strength with age and heat, so for old stock multiply by two as the original advises, flagged uncertain).

## 9. Inspection and tests
- **Smoke or thread test** (§5.1, §5.4): direction and rough speed of air through the window and door.
- **Timed airing test:** open the window fully and time how long a puff of chalk dust or steam from a kettle takes to clear from the far wall. Rough: if it clears in about 3 minutes, flow is high; if it hangs for more than 10 minutes, ACH is low (qualitative; not a measurement).
- **Door-station check:** daily, the hygiene lead tests that jug is full, soap is present, bleach dip is mixed fresh that day, and masks are dry. Cost: 5 minutes.
- **Card check:** each shift, the carer reads the card aloud and signs the next entry.
- **Water-per-wash check:** measure a real wash with a marked cup and replace the 0.5 L assumption.
- **Mask fit check:** with the mask on, breathe out hard; air should not escape at the sides.

## 10. Failure modes
| Failure | Cause | Result | Fix |
|---|---|---|---|
| Window kept shut to save heat | Fuel shortage, discomfort | Air stagnates at 0.3–1 ACH; carers exposed (§8.5) | Short timed bursts; cover patient; fuel plan (§8.3) |
| Released early | No dated card | Spread to the next room | Card with dated end line |
| One carer shared across rooms | Staff shortage | Cross-infection between cohorts | One carer per cohort, or treat as one cohort |
| Cloth mask worn damp | No spares | Mask loses its value | Rotation of three; dry by the stove |
| Bleach mixed with ammonia or acid | Mixed cleaners | Toxic gas | Original §4.2 safety box; one cleaner at a time |
| Door left open into the hall | Habit | Air flows from the sick room into the shared space | Door station and closed door; window outward |
| Everyone helps | Kindness | Many exposed; no one rests | Named carers, visitors limited |
| Soiled cloth shaken | Habit | Aerosols and contamination | Do not shake; bag; wash as §8.9 |
| Patient hides symptoms | Fear of blame | Late recognition | Never shame the sick (original §9.5) |

## 11. Troubleshooting
| Observation | Likely cause | Action |
|---|---|---|
| Room smells stale after airing | Window open area too small, no cross-flow | Open a second opening; extend time (§8.2) |
| Carer gets the same illness | Long close exposure, no mask, or long shifts | Rotate carers, shorten visits, mask both; check card for onset date |
| New case in a separate room | Shared bucket, shared towel, shared carer | Review the chain; the list and timeline (original §9.3) |
| Many cases within two days | A common source (water, meal) rather than person-to-person | Boil all water; check latrine and shared food (original §8.1–8.2) |
| Heating cannot keep up | Airing too long or too often | Move the patient closer to the stove, thicker bedding, bursts not continuous (§8.3) |
| No bleach left | Stock used or aged | Hot soapy water for hands and surfaces; boil cloth and dishes; do not dilute further |
| A carer is exhausted | Long shifts | Rotate; two shifts; the settlement feeds the carer |

## 12. Maintenance
- **Daily:** card entries; door station refilled; fresh 0.05% dip and 0.1%/0.5% bleach (diluted bleach loses strength in a day or two, original §4.2).
- **Weekly:** check masks and gloves; wash and dry the curtains and mats; review the supply list (§8.9).
- **After each patient:** air the room for the time in §8.2 at the highest practical flow, wash the bed frame with 0.1% bleach, launder or boil bedding, and leave the room empty for the clearance time of the illness (two hours for measles at least).
- **Seasonal drill** (original §9.5): a 30-minute practice of door station, dress order and card writing; time it and write the time on the settlement record.

## 13. Resource use
| Resource | Quantity | Note |
|---|---|---|
| Wood for airing | About 4–12 kg per room-day | §8.3, air only, ΔT 35 K |
| Wood for laundry water | About 0.9 kg per patient-day | §8.9, heat only |
| Bleach 5% | 12.2 L for 14 days, 3 rooms | §8.9 |
| Water for hand-washing | 180–360 L/day for 60 people | assumption 0.5 L per wash |
| Soap | 0.54 kg/day | assumption 1.5 g per wash |
| Carer hours | 2 carers per room, 3 shifts, plus relief | Staff plan in settlement record |
| Paper and pencil | One card per patient | Print-first; no online dependence |

## 14. Environmental limits
- **Cold:** the patient must be kept warm by stove and bedding while airing; keep the aired room above freezing for the patient and the water jug; bleach can freeze (original §11.2).
- **Wind:** airing in a gale throws a draught on the patient; use a screen. Calm days give low flow (§8.1).
- **Smoke events or wildfire days:** do not air with the window if outdoor air is smoky; use the stove draught and close, then re-air when the air clears. (Smoke is not covered here; see A01 refuge chapters when available.)
- **Altitude:** boiling and steam times for sterilising laundry or utensils follow the A03 steriliser supplement.
- **Dampness:** damp laundry in a closed room feeds mould and chills the patient; dry by the stove on a rack (original §8.4).

## 15. Risks
- **Carer exposure and strain.** Carers face the highest exposure (§8.5). Preserve essential personnel: rotate, feed and rest them.
- **Chemical hazards.** Bleach on skin and in the eyes; chlorine gas if mixed (original §4.2). Gloves, eye cover and a ventilated space.
- **Fire.** More stove time and more drying cloth; keep cloth off the stove, keep a bucket of water, and do not leave a burning stove unattended near bedding.
- **Cold injury.** Airing a room in winter can chill the patient if bedding is thin; check the patient's hands and nose.
- **Stigma and concealment.** If isolation is experienced as punishment, illness is hidden; the hygiene lead explains the reason, and meals and warmth are provided.
- **False confidence.** The tables in this chapter are models. Do not tell a family that a figure "proves" safety.
- **Consent.** Isolation of a person against their will is a serious step; the group agrees the rule in advance, applies it equally and reviews it at each outbreak.

## 16. Cross-references
- Original Vol 3 Ch 1 §2 (spread), §3 (hand-washing), §4.2 (bleach table), §8.3–8.4 (pests, laundry), §9 (sick rooms), Checklist D; Vol 3 Ch 2 §2.12 (outbreak, ORS) and §2.9 (the dead); Vol 3 Ch 5 and Ch 6 (carer strain).
- A03 disinfectant arithmetic supplement (bleach decay, strength scaling); A03 rehydration chapter (ORS cards for diarrhoeal illness); A03 wound-care supplements (infection ladder); A03 Ch4 supplement (newborn and pregnancy in sick-room settings; pendulum timer).
- A01 refuge and ventilation chapters (cold refuge heat budget and sealed-room ventilation) for fuel and air in small shelters; A05 heating chapters for stove output; A08 and A10 for settlement records and glossary.
- Planned but not yet written: A03 Ch1 pest and food hygiene detail (original §8.2–8.3), and A03 Ch2 sanitation (dependency for diarrhoeal outbreaks).

## 17. Corrections and additive notes
- **C-A03-10 (proposed, additive note).** Original §9.1 step 6 "open a window for 10 minutes several times a day" gives no flow. Add: window open area, wind and the 12 ACH benchmark (§8.1–8.2); say airing time depends on wind, and give the clearance table. Label Calculation-checked; Source-supported at excerpt level for the 12 ACH figure.
- **C-A03-11 (proposed).** Original §9.4 isolation table has no dated worked example. Add §8.7 card method. The 21-day contact watch figure is unverified.
- **C-A03-12 (proposed, Tier 2 gate).** Add the Wells-Riley table of §8.5 only after X4 records a primary source for the q values; until then keep as a planning aid with the stated warning.

No original text is changed.

## 18. Verification status and sources
**Draft. Calculation-checked by the author:** every formula, table and sum in §8 is produced by `review/calc/A03_ch1_sickroom_calc.py` (output in `review/calc/A03_ch1_sickroom_calc.out.txt`, 0 failed checks). The figures were drawn by `review/calc/A03_ch1_sickroom_make_figures.py` from the same formulas. Two checks initially failed because the expected values had been typed wrongly (552.1 for 552.6 min; 2.0064 for 2.0061 s); they were corrected after a hand recalculation shown in the script, not by changing the model.

**Source-supported, excerpt level only (accessed 2026-12-03):**
- CDC Manual for the Surveillance of Vaccine-Preventable Diseases, Chapter 7: Measles — infectious from four days before to four days after rash onset. https://www.cdc.gov/surv-manual/php/table-of-contents/chapter-7-measles.html
- WHO, Natural Ventilation for Infection Control in Health-Care Settings (2009) — definition of an airborne-precaution room as ≥ 12 ACH. https://iris.who.int/bitstream/handle/10665/44167/9789241547857_eng.pdf
- A search excerpt of a published reanalysis (Rudnick and Milton cited) of Riley's measles school outbreak giving quanta rates of the order 79–128 per hour. Seen on scite.ai: https://scite.ai/reports/risk-of-indoor-airborne-infection-025zdy . Not checked in the paper itself.

**Not source-checked:** window effectiveness E = 0.25–0.35; the 21-day contact watch; the five-day rotation for respirators; q values for influenza-like illness and TB; breathing rate; CO₂ generation 0.0052 L/s; the mask factor f; dry-wood energy and stove efficiency; per-wash water and soap; laundry mass and water use; all bleach volumes per room-day (these are planning assumptions).

**Required before publication-approved status:** specialist review by a public-health or infection-control nurse or physician; a physical airing test in a real room with a smoke or CO₂ method; independent re-run of the script; primary-source confirmation of the quanta rates, the contact-watch period and the respirator rotation.

## 19. Illustrations
- **A03-fig9** — airing clearance curves (fraction left vs minutes for six ACH values). development/illustrations/A03/A03-fig9-airing-clearance-curves.svg
- **A03-fig10** — group infected and spread to stop vs R₀. development/illustrations/A03/A03-fig10-outbreak-final-size-and-threshold.svg
- **A03-fig11** — sick-room plan with window, door station and dress order. development/illustrations/A03/A03-fig11-sickroom-plan-and-dress-order.svg
All three are original monochrome SVGs, rendered and viewed in a browser once; fig 9 legend and fig 10 title were moved after the first render. None has been print-proofed.

## 20. Standard checklist — the 20 elements and where they are
1 Purpose §1 · 2 Principles §2 · 3 Prerequisites §3 · 4 Materials §4 · 5 Tools and making them §5 · 6 Substitutions §6 · 7 Steps (four conditions) §7 · 8 Drawings §19 · 9 Measurements §8–9 · 10 Formulas with worked examples §8 · 11 Inspection and tests §9 · 12 Failure modes §10 · 13 Troubleshooting §11 · 14 Maintenance §12 · 15 Resource use §13 · 16 Environmental limits §14 · 17 Risks §15 · 18 Cross-references §16 · 19 Sources and verification status §17–18 · 20 Corrections §17.

**Honest gaps.** This supplement does not teach nursing care, treatment of any illness, or the antibiotic choices; it does not cover pests and food hygiene (original §8.2–8.3), which remain a planned A03 Ch1 chapter. A reader must not use the §8.5 percentages as individual risk. Every dose-like figure here (bleach mixes) is a dilution of a household product that the label and the A03 disinfectant supplement govern, and none is specialist-reviewed.
