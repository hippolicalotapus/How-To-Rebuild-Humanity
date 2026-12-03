# A03 — Wound care that works without a clinic: irrigation you can measure, the close-or-leave-open decision, sterilising at altitude, and an escalation card

**Verification label: Draft. Calculation-checked for arithmetic only. Source-supported for the tetanus table, the irrigation volume and pressure ranges, and the sepsis and fast-breathing thresholds (sources in section 19). NOT SPECIALIST-REVIEWED. No physical test of any improvised tool in this chapter.**

Status: additive development draft for Volume A03 (Medicine, healthcare and public health). It extends original Vol 3 Ch 1 sections 5 (sterilising and cloth), 6 (wound care) and 7 (recognising infection), and Checklists B and C. It does not replace them and does not edit them. It contains no drug doses except one figure quoted from the Canadian Immunization Guide in section 11. Antibiotic and pain-relief dosing belongs to Vol 3 Ch 3 and is not repeated here. Calculations: review/calc/A03_wound_care_calc.py (output saved beside it as A03_wound_care_calc.out.txt, 0 failed checks). Illustrations: A03-fig3, A03-fig4, A03-fig5 in development/illustrations/A03/.

## 1. Purpose

Infection of an ordinary wound is the most predictable way a person who was healthy on Monday dies of something small by the following Friday once hospitals and antibiotics are gone. The original chapter gives the right principle (clean it hard, do not seal dirt in, watch it daily) but leaves five things unmeasured:

1. How much water, at what pressure, is "enough" to irrigate, and how to know your improvised irrigator delivers it.
2. How to tell, without a gauge, which of two close-or-leave-open choices to make, and when a delayed closure is allowed.
3. What a pressure canner must read to sterilise dressings and instruments at your elevation, which the original states as a range.
4. What to count when you suspect the infection has entered the blood (pulse, breathing, mind), how to count it with no watch, and what numbers mean "act now".
5. How to budget cloth, water, fuel and carer time for several wounded people for ten days.

This chapter supplies those, with formulas, worked examples and print-ready cards. It does not teach surgery, stitching, amputation or abscess incision; those stay with Vol 3 Ch 5 and need a trained person.

## 2. Principles

1. **Dilution and mechanical force beat chemistry.** Bacteria are removed from a wound mainly by the volume and the moderate pressure of the liquid, not by what is dissolved in it. Clean drinkable tap or well water is as good as sterile saline for irrigation (Cochrane review, section 19). Do not delay washing a fresh dirty wound to boil water if the water is clear and drinkable.
2. **Moderate pressure, not maximum pressure.** The sourced target for syringe irrigation is about 5 to 8 psi (35 to 55 kPa). Too little leaves debris; very high pressure can drive bacteria into tissue (the upper limit is not checked here: stay inside 5 to 8 psi, see section 9.2).
3. **A closed dirty wound is an incubator.** Closing traps bacteria and dead tissue in a warm, airless space, which is exactly where tetanus and gas gangrene grow. When in doubt, leave it open, pack loosely, and re-check.
4. **Look every day, mark the edge, write it down.** Most deaths from wound infection are in people whose first warning was seen and not acted on. A ruled ink line and a written time turns a feeling into a measurement.
5. **Prevention of tetanus is the vaccine.** Wound cleaning alone does not prevent it. Record who has had which dose and when.
6. **Spend scarce things on the high-risk wounds.** Hand, face, joint, bite, puncture, open fracture, farm or manure contamination, and anyone who is diabetic, pregnant, newborn, malnourished or old (original sections 6.5, 7.6).
7. **Say what you did not verify.** Everything in this chapter marked UNVERIFIED is a reasoned planning value, not a tested one.

## 3. Prerequisites

- Bleeding controlled (Vol 1 Ch 4). Bleeding is stopped before irrigation, never after.
- Clean water in volume: a minimum planning figure is 1 litre per small wound and 3 to 5 litres for a dirty or large wound (original section 6.2; table in 9.1 below). See Vol 1 Ch 1 and the A01 water chapter for sources of water.
- Soap, a way to heat water, a light, a clean working corner (original section 5.1), and a helper to hold the light and the limb.
- Hand-washing and glove or plastic-bag barrier (original sections 3 and 5.4). Disinfectant strengths come from the A03 disinfectant chapter, not from memory.
- A written card for each patient (Figure A03-fig5).
- Read first: A03 rehydration chapter (a sick person needs fluid as well as a clean wound), A03 disinfectant arithmetic chapter.

## 4. Materials and standards, in four conditions

| Item | Standard | Resource-constrained | Emergency | Last resort |
|---|---|---|---|---|
| Irrigation liquid | Drinkable tap or well water, or boiled-and-cooled; sterile saline if stocked | Clear stream or lake water, filtered through clean cloth, then boiled and cooled; or boiled if you have time | Clear drinkable-looking water at once (do not wait to boil) if the wound is fresh and dirty | Any clear water; the larger the volume the better; do not use water that smells of sewage or fuel |
| Irrigator | 20 to 60 mL syringe with no needle, or a 20 mL syringe with a plastic catheter tip | Soft plastic bottle with 1 to 2 holes in the cap; turkey baster; bulb syringe; enema bag hung above the patient | A cup or jug poured from 30 to 50 cm above the wound, many times | Run the wound under a tap or a trickling hose for several minutes |
| Light | Headlamp or lantern held by a helper | Window light, candle lantern with reflector | Daylight; move the patient outside in warm weather | Hold a mirror or foil to bounce light |
| Closure | Medical tape or butterfly strips; sterile gauze | Strips of clean cloth tape with dry skin and trimmed hair | Leave open; pack loosely with moist clean cloth | Leave open. Do not use household glue (original 6.3, unverified for skin) |
| Dressing | Boiled or pressure-sterilised cotton; honey or petroleum jelly layer | Washed, boiled, dried cotton or linen; keep in a scalded closed jar | Cleanest cloth you have, ironed or oven-dried, applied dry over the wound | Sun-dried clean cloth; replace as soon as possible |
| Sterilising | Pressure canner at the gauge in section 9.4 | Boiling 20 min for tools that touch skin only | Flame-heat then cool for a needle or tweezer tip; wipe with boiled-water-rinsed cloth | Scalding with boiling water, wiped dry |
| Thermometer, timer | Clinical thermometer; watch | Pulse counted against the string pendulum (section 5.4) | Count aloud against a steady drumbeat | Estimate; write "estimate" on the card |

## 5. Tools and how to make them

### 5.1 The one-hole and two-hole bottle irrigator

Use a clean, soft plastic bottle (a 500 mL drinking-water or juice bottle, not a hard shell) and a cap that seals. Heat a nail or a needle in a flame, push it through the centre of the cap while holding the cap with a cloth, and make **one hole about 1.5 mm across** (about the thickness of a heavy sewing needle or a pencil lead). A second hole 5 mm away is allowed. Rinse the cap. Fill the bottle, close it, squeeze firmly.

What the arithmetic says (section 9.3): a 1.5 mm hole passes about 8.8 mL per second at 5 psi. One litre therefore needs nearly two minutes of steady squeezing with one hole. Two holes double the flow but lower the pressure you can hold by hand. **Make the hole, then run the jet range test in section 5.3 before first use on a patient.**

### 5.2 Syringe irrigator and the barrel diameter rule

A syringe makes pressure by force divided by area (section 9.2). A smaller barrel gives more pressure for the same thumb force. For a 60 mL barrel you need about 19 N (about 2 kg of push) to reach 5 psi and 31 N to reach 8 psi; for a 20 mL barrel you need about 10 N and 16 N. Use a 20 mL syringe if you want pressure and the patient's wound is small; use a 60 mL syringe if you need to move volume and your thumb is strong. **Do not attach a needle** to the irrigating syringe: the jet becomes too narrow and too fast, and needle-stick risk is high. If you have a plastic catheter or IV-cannula sheath (no needle), it can serve as a tip.

Making an irrigator without a manufactured syringe: a clean bulb syringe, a turkey baster, a medicine dropper bottle with a large drop volume, or an enema bag hung 1 to 2 m above the wound can all deliver 0.5 to 1 L (see 9.3 for the hang-height rule). A hose or bag hung at height h delivers pressure P = ρ g h = 9.81 kPa per metre of height; 1 m of height gives about 1.4 psi, so a bag hung about 3.5 m above the wound would give 5 psi but is impractical. Elevation alone does not reach target pressure; combine it with a nozzle and squeezing.

### 5.3 The jet range test (measure your irrigator without a gauge)

Hold the irrigator so the hole is **1.00 m above a flat floor** and squirt horizontally. Measure how far from the point directly below the hole the stream lands.

| Distance the stream lands from the hole (h = 1.00 m) | Ideal pressure at least |
|---|---|
| 1.7 m | 1 psi |
| 2.4 m | 2 psi |
| 2.9 m | 3 psi |
| 3.75 m | 5 psi |
| 4.7 m | 8 psi |
| 5.3 m | 10 psi |

(from review/calc/A03_wound_care_calc.py section 3; see Figure A03-fig3). Formula: P = ρ g x² / (4 h), where x is the landing distance and h is the height. **Real jets lose speed to friction and air, so the pressure you read this way is a lower bound.** If the stream lands 1.5 m away from a hole 1.0 m high, the pressure is at least 0.8 psi: too gentle for a dirty wound. If it lands 3.75 m away, you have at least 5 psi. A stream that lands near 3.0 m is a poor-man's 3 psi: squeeze harder or use a smaller hole.

The test is derived from ideal-flow physics and has not been compared with a real pressure gauge. UNVERIFIED as a clinical measure. The 5 to 8 psi target is quoted from a clinical reference summary (section 19), not tested here.

### 5.4 The 2-second string pendulum (a timer for pulse and breathing)

Without a watch you can still count against time. A string with a small weight (a nut, a stone) swings with period T = 2π √(L/g), where L is the length from the pivot to the centre of the weight. For a full swing (out and back) of 2.00 s, L = 0.994 m. So **tie a weight to a string and adjust until the pivot-to-centre length is 0.99 m (about 1 m, slightly short of a yard). Thirty full swings take 60 seconds.** Keep the swing small (under 15 degrees). A 1 cm error in length changes each period by 0.5 per cent, about 0.3 s over a minute, which is smaller than the error of counting itself. For a shorter timer, L = 0.248 m gives a 1 s period. Check against a known clock when you have one and write the correction on the card.

### 5.5 Dressing, wound zone and card

The dressing cloth, pressure canner steps, and sharps rules are in original sections 5.1 to 5.5 and are not repeated. Make the wound card (Figure A03-fig5): hand-copy it onto a piece of card or the back of a clean paper bag, one per patient, and keep it in the wound zone.

## 6. Substitutions and tool-making paths

- **No syringe, no bottle:** pour from a jug held 30 to 50 cm above the wound over a basin; repeat many times. The pressure is low (about 0.4 psi at 30 cm) but the volume, if large (3 to 5 L), still removes debris. Compensate with more volume and gentle brushing of loose grit with clean wet gauze from the middle outward.
- **No tweezers:** a pair of clean wooden chopsticks or fine pliers, boiled 20 minutes. A thorn can often be removed with a flamed needle tip, then rinsed.
- **No tape:** cut a long narrow strip of clean cloth, spread a thin film of flour paste (cooked flour and water, cooled) on it, let it dry, and press to dry skin. Strength and safety UNVERIFIED; use only when no tape exists and the wound is clean and straight.
- **No clean cloth:** boil any cotton garment for 10 minutes; if you cannot, use the innermost, least-soiled part of a washed cotton shirt and expose it to direct sun for several hours. Sterility is not assured.
- **No honey:** petroleum jelly, or plain boiled cloth with no layer at all. Do not give raw honey to infants under 12 months, and do not use raw honey in deep wounds; medical-grade honey is preferred (UNVERIFIED: no study read here).
- **No soap:** original section 3.4 (ash-water, etc.) and the A03 disinfectant chapter.
- **No gloves:** a clean plastic bag over the hand, or a cloth-wrapped, boiled-and-dried hand wash with 0.05 per cent chlorine (original and A03 disinfectant chapter).

## 7. Steps

### 7.1 Standard conditions (supplies on hand)

1. Control bleeding. Seat or lay the patient; warm room if possible.
2. Wash your hands (original 3.1), put on gloves and eye cover.
3. Give pain relief if you have it (Vol 3 Ch 3). Do not delay if the wound is bleeding badly.
4. Write the time of injury and the cause on the card. Note tetanus status (section 11).
5. Wash the skin around the wound, wiping away from the edge.
6. Irrigate. Use volume from the table in 9.1. Use the best-tested irrigator (5 to 8 psi by the range test, or a 20 mL syringe pressed steadily). Hold the tip 2 to 5 cm from the wound, aimed so the stream flows out across the surface and away from you.
7. Look with a light for grit, glass, fibres and loose dead tissue. Remove loose pieces with clean tweezers. Do not probe deep.
8. Irrigate again, same volume as the first pass (or at least another 500 mL).
9. Decide close or leave open with section 8. Apply a thin layer of honey or petroleum jelly to the pad.
10. Dress. Snug but not tight: a finger slides under. Check fingers or toes (colour, warmth, feeling).
11. Raise and rest the limb. Offer drinks, food, warmth.
12. Write on the card: time, litres used, what was removed, closure or open, dressing type, tetanus action.
13. Re-check at 12 to 24 hours and daily (section 10).

### 7.2 Resource-constrained conditions

Same order. Replace the syringe with the bottle irrigator tested in 5.3. Replace sterile cloth with boiled-and-dried cotton (original 5.3). Use clean tap or well water; boil only when the wound is not freshly dirty and you have time. Keep a water bucket of 10 L per day for each patient with an open wound.

### 7.3 Emergency conditions (many injured, few helpers)

Triage which wounds get your time first: (1) hand, face, joint, bite, puncture and open fracture wounds, (2) contaminated farm or flood wounds, (3) clean straight cuts. For group waves, one person can irrigate with a hose or jug while another holds the light and a third dresses. Use 1 L minimum per wound and give extra to the dirty ones. Skip optional steps (second look, honey), not irrigation and not the written card.

### 7.4 Last-resort conditions (no water to spare, no light, no cloth)

Wash with whatever clear water you can find at least once, even 250 mL, and let the wound drain. If there is no water at all, use the cleanest cloth, press and keep the wound open and dry, elevate. Accept that risk is high, tell the patient honestly, and prioritise watching for infection. **Do not close the wound.** This path has no test or evidence behind it beyond principle.

## 8. The decision to close or leave open

The original table (section 6.3) is adopted unchanged. This section adds the scoring card that makes the call repeatable. Score each yes as shown; total scores of 0 or 1 permit loose tape closure; 2 or more mean leave open.

| Question | Points if yes |
|---|---|
| Is the wound older than 6 hours (or older than 12 h on face or scalp)? | 1 |
| Is it a bite, puncture, crush, or gunshot? | 2 |
| Soil, manure, flood water, rust, vegetable matter in it, visible after irrigation? | 2 |
| Is it on a hand or foot? | 1 |
| Is the person diabetic, malnourished, a newborn, or pregnant? | 1 |
| Are the edges ragged or the tissue obviously dead or bruised? | 1 |
| Would you be unable to look at it daily? | 1 |

**Reading:** 0 to 1 = may tape closed loosely if the wound is straight and edges meet without tension; 2 or more = leave open and pack loosely with moist clean cloth, re-clean daily; if still clean and pink at day 3 to 5 you may bring the edges together with tape (delayed closure, original 6.3). The score is an aid to thought and was devised for this chapter: it is **not validated** against outcomes. The 6-hour and 12-hour times follow the original and are not re-sourced here.

**Never stitch if untrained.** Stitching is outside this chapter.

## 9. Measurements and formulas, with worked examples

### 9.1 Irrigation volume

Formula: minimum volume V = 50 to 100 mL per cm of wound length, but not less than 250 to 500 mL, and 1,000 mL or more if contaminated (quoted from a clinical reference summary, section 19). Worked example: a clean 5 cm cut needs 250 to 500 mL; a 10 cm cut needs 500 to 1,000 mL; a dirty 5 cm cut needs at least 1,000 mL and the original's 3 to 5 L is within the safe side for a large contaminated wound.

| Wound length | Clean wound | Contaminated wound |
|---|---|---|
| 1 cm | 250 to 500 mL | 1,000 mL |
| 2 cm | 250 to 500 mL | 1,000 mL |
| 5 cm | 250 to 500 mL | 1,000 mL (3 to 5 L if large and dirty) |
| 10 cm | 500 to 1,000 mL | 1,000 mL minimum, 3 to 5 L |
| 20 cm | 1,000 to 2,000 mL | 2,000 mL minimum, 3 to 5 L |

Time: at an assumed 10 mL/s with a 60 mL syringe, 500 mL takes 9 fills and about 50 seconds; 3 L takes about 5 minutes; 5 L takes about 8 minutes (assumed rate). The original's 0.5 to 1 L for a small cut and 3 to 5 L for dirty ones fits inside the sourced ranges.

### 9.2 Syringe pressure

Formula: P = F / A, with A = π d² / 4. Worked example: a 60 mL barrel with inner diameter 26.7 mm has area 5.60 cm². With 10 N (about 1 kg of push), P = 17.9 kPa = 2.6 psi. To reach 5 psi (34.5 kPa) you need F = 19.3 N; to reach 8 psi, 30.9 N. The barrel diameters used (10 mL 14.5 mm, 20 mL 19.1 mm, 35 mL 23.5 mm, 60 mL 26.7 mm) are **assumed typical values**: measure your own barrel's inner width with a ruler and recompute. The result is the static pressure in the barrel, an upper bound of what leaves the tip.

| Barrel | F = 5 N | 10 N | 20 N | 30 N |
|---|---|---|---|---|
| 10 mL | 4.4 psi | 8.8 psi | 17.6 psi | 26.3 psi |
| 20 mL | 2.5 psi | 5.1 psi | 10.1 psi | 15.2 psi |
| 35 mL | 1.7 psi | 3.3 psi | 6.7 psi | 10.0 psi |
| 60 mL | 1.3 psi | 2.6 psi | 5.2 psi | 7.8 psi |

The 10 mL row shows that a firm push on a small barrel exceeds the 5 to 8 psi target quickly; use a 20 mL or larger barrel for irrigation or push gently. I did not read a source for the upper safe limit; stay in 5 to 8 psi.

### 9.3 Orifice flow (squeeze bottle)

Formula: Q = Cd A √(2 ΔP / ρ). Worked example: hole 1.5 mm, A = 1.77 mm², ΔP = 5 psi = 34.5 kPa, Cd = 0.6 (assumed), ρ = 1,000 kg/m³: v = √(2 × 34,474 / 1,000) = 8.3 m/s; Q = 0.6 × 1.77 × 10⁻⁶ × 8.3 = 8.8 × 10⁻⁶ m³/s = 8.8 mL/s. Time for 1 L = 113 s = 1.9 min. A 1.0 mm hole gives 3.9 mL/s (2.1 min per 500 mL); 2.0 mm gives 15.7 mL/s (32 s per 500 mL); 3.0 mm gives 35.2 mL/s. The pressure a hand can hold in a squeezed soft bottle is not measured here: use the range test in 5.3.

### 9.3b Hanging bag or tank

Formula: P = ρ g h = 9.81 kPa per metre = 1.42 psi per metre. A bag 2 m above the wound gives about 2.8 psi. Alone this is under the target; add a narrow tip and squeezing.

### 9.4 Pressure sterilising: gauge reading by elevation (replaces the range in original 5.2 step 4 for planning)

Physics: steam at 121 degrees C has absolute saturation pressure 205.0 kPa (IAPWS-IF97 equation; Antoine cross-check 204.3 kPa; script section 5). A dial gauge reads **gauge** pressure = absolute minus local air pressure, so the needed reading rises with elevation. Air pressure from the standard barometric formula P = 101.325 × (1 − 2.25577 × 10⁻⁵ h)^5.25588 kPa. Worked example, Edmonton at an assumed 668 m: air pressure 93.55 kPa; gauge = 205.04 − 93.55 = 111.5 kPa = **16.2 psi** (sea level: 15.0 psi, so +1.1 psi).

| Elevation (assumed) | Air pressure | Water boils at | Gauge needed for 121 C | Extra over sea level | Fixed 15 psi weight reaches |
|---|---|---|---|---|---|
| Sea level | 101.3 kPa | 100.0 C | 15.0 psi | 0 | 121.0 C |
| 668 m (Edmonton) | 93.6 kPa | 97.7 C | 16.2 psi | +1.1 psi | 119.7 C |
| 929 m (Lethbridge) | 90.7 kPa | 96.9 C | 16.6 psi | +1.6 psi | 119.3 C |
| 1,045 m (Calgary) | 89.4 kPa | 96.5 C | 16.8 psi | +1.7 psi | 119.1 C |
| 1,383 m (Banff) | 85.8 kPa | 95.4 C | 17.3 psi | +2.3 psi | 118.5 C |

Elevations are assumed from memory, to the nearest metre guessed; use your own known elevation. Figure A03-fig4 plots the curve. **Reading against the original:** the original says "+1.5 to 2 psi at 650 to 900 m"; the calculation gives about +1.1 to +1.6 psi, so the original is slightly high at the low end (safe unless the vessel rating is exceeded) and its statement that a fixed 15 psi weight gives "about 119 C" is right (119.7 to 119.3 C). The original "30 to 40 minutes" for a weighted canner is not tested here. The 20 to 30 minutes at 121 C figure is the original's; this chapter did not re-source the holding time. An electric multicooker at about 70 kPa gauge reaches about 115.4 C at sea level and about 114.0 C at 668 m: it **sanitises but does not sterilise** (original 5.2 step 5 holds).

Boiling at open air does not reach 100 C at elevation: 97.7 C at 668 m. Boiling does not kill bacterial spores at any elevation; it makes instruments **clean, not sterile**. Anything that will enter deep tissue or a birth needs the pressure method.

### 9.5 Salt water and soak temperature

Original soak: 1 level tsp salt per 500 mL. If a level teaspoon is 5 to 6 g (assumed; weigh or compare with a kitchen scale if you have one) that is 1.0 to 1.2 per cent, versus 0.9 per cent (9 g/L, normal saline). For true saline use 1.5 to 1.8 level tsp per litre. The original soak is fine for soaks; the difference does not matter. For **mixing a safe soak temperature** from hot and cold water: fraction hot = (T_target − T_cold) / (T_hot − T_cold). Example: 2 L at 42 C from 90 C and 10 C water: 40 per cent hot = 0.8 L hot + 1.2 L cold. Check on the inner wrist and with the back of the hand; the temperature figure itself is not sourced here. Do not use hot soaks on a patient who cannot feel the water (diabetic nerve loss, unconscious, young infant); use a thermometer if you have one and stay well below the limit of comfort.

### 9.6 Dressing, water, fuel budget

Formula: pieces per day = patients × changes per day × pieces per change; stock = 2 × pieces per day (one set in use, one set drying); water per day = patients × changes per day × litres per change + soak litres.

Worked example (script section 10): 6 patients, 1.5 changes per day average, 3 pieces per change (2 pads and 1 outer wrap). Uses 27 pieces per day; hold at least 54 pieces; piece-uses over 10 days = 270, so each piece is reused many times and **washing and boiling capacity is the limit**, not cloth. Irrigation water at an assumed 0.75 L per change is 6.75 L per day; two patients soaking three times a day at 2 L adds 12 L; total about 19 L of clean water per day. Fuel: heating 10 L of water from 5 to 100 C needs 3.98 MJ. At 14.3 MJ/kg of wood at 20 per cent moisture (the A01 firewood chapter value) and stove efficiency 10, 20, 30 per cent, that is 2.8, 1.4 or 0.9 kg of wood. A daily boil for washing dressings uses a few kilograms; budget about 3 to 5 kg of dry wood a day for a six-patient wound zone and check against A01.

## 10. Inspection and tests

### 10.1 Daily check (use the card, Figure A03-fig5)

At each dressing change: look, smell, touch. Take the pulse and count breaths for a full 60 seconds. Mark the edge of any redness with ink or charcoal and write the time. Do this every day for at least 10 days, and every 4 hours if there is concern.

**Counting rule:** a count over 15 seconds multiplied by 4 has a resolution of 4 beats per minute, over 30 s of 2, over 60 s of 1. For thresholds near 100 per minute or 22 breaths per minute, count the full minute. Count at rest, not after the patient was moved.

**Spread rate** (record only): rate = distance moved ÷ time. Example: the edge was marked at 08:00; at 12:00 it is 1.5 cm beyond the line; that is 0.38 cm per hour, about 9 cm per day. The rate is not a decision threshold: **any advance beyond the line is escalation.**

### 10.2 Danger signs (copy to the card)

- Adult: breathing 22 or more per minute, new confusion or unusual drowsiness, systolic blood pressure 100 mmHg or lower if you have a cuff (qSOFA, the Sepsis-3 bedside screen; two or more of three marks higher risk). The original chapter's pulse over 100 and temperature below 36 C remain as extra signs.
- Child 12 to 59 months: 40 or more breaths per minute counts as fast breathing. 2 to 11 months: 50 or more. Under 2 months: 60 or more (WHO IMCI).
- Whichever the patient: red streaks, a hot tight shiny limb, pain out of proportion, dark skin, spasms or stiff jaw.

### 10.3 Tests of your tools

- **Jet range test** (5.3) for every new irrigator.
- **Syringe diameter check:** measure the inner barrel width with a ruler; recompute 9.2.
- **Pendulum check:** count 30 swings against any clock you can find (a radio time signal, a phone before the batteries are gone); write the true time per 30 swings on the card.
- **Dressing jar:** scald jars at least once per fortnight and look at stored dressings for damp, dust, mould or odour.
- **Pressure canner:** inspect the seal and vent every use; compare the gauge against a second gauge if you ever have one; wrap a small test load and check it comes out dry (not sterile proof).

## 11. Tetanus

The original table (6.6) is largely correct; this section checks it against the Canadian Immunization Guide (read 2026-12-03) and records one difference.

| History | Clean minor wound | All other wounds |
|---|---|---|
| Unknown or fewer than 3 doses | Tetanus vaccine: yes. TIg: no | Vaccine: yes. TIg: yes |
| 3 or more doses, last booster less than 5 years ago | No, no | No, no |
| 3 or more doses, last booster 5 to 10 years ago | No, no | Vaccine yes; TIg no |
| 3 or more doses, last booster more than 10 years ago | Vaccine yes; TIg no | Vaccine yes; TIg no |

TIg is also given when a humoral immune deficiency is known. TIg dose: 250 units by deep intramuscular injection for ages 7 and up; for children under 7, 4 units per kg, though the guide notes it may be advisable to give the whole 250 units whatever the size (script section 11 lists 4 units/kg for 10, 15, 20 and 25 kg as 40, 60, 80 and 100 units). Vaccine and TIg go in different sites with separate syringes. Incubation is generally 3 to 21 days (range 1 day to several months).

**Difference from the original (proposal C-A03-5):** the original groups "last dose over 10 years ago, or unknown" and says "booster **and** immune globulin if any exists" for dirty wounds. The guide gives TIg only when the history is unknown or under 3 doses; a fully vaccinated person (3 or more doses) more than 10 years since the last booster needs the vaccine but **not** TIg unless immune-deficient. In a world with a few doses of TIg this matters: use it where it is needed. Original not edited.

## 12. Failure modes (what goes wrong, why, what to do)

| Failure | Cause | Detect | Response |
|---|---|---|---|
| Wound abscess after closure | Dirt sealed in; closed a bite, puncture or old wound | Pain rising, swelling, fever on day 2 to 4 | Open the closure; irrigate; warm soaks; stage-2 care (original 7.2) |
| Irrigator too weak | Hole too large, bottle too stiff or too full of air, syringe too wide | Jet range test lands under 3 m | Smaller hole, softer bottle, 20 mL syringe |
| Irrigator too strong | Needle or very small orifice; 10 mL syringe pushed hard | Tissue blanches, blood oozes more; patient flinches | Larger nozzle, lighter push; stay at 5 to 8 psi |
| Wound re-contaminated | Dirty hands, dirty cloth, flies, pets | Foul smell, maggots (original 7.4) | Redo irrigation; cover; screen the wound zone |
| Dressing too tight | Over-wrapped; swelling | Pale, cold, numb, tingling fingers or toes | Loosen at once; elevate; check every hour |
| Dressing stuck | Dried blood, no non-stick layer | Pain at change | Soak with warm clean water; do not rip |
| Wrong pressure on canner | Altitude not accounted for | Instruments not sterile; infection after procedure | Use 9.4 table; vent 10 min before closing the vent (original 5.2) |
| Sepsis missed | No count, no card, no marking | Breathing fast, confused, urine low | Use the card; act on any danger sign |
| Tetanus | No vaccine, deep wound, closed dirty | Jaw stiffness 3 days to 3 weeks | Vaccine is the only real defence; supportive care (original 7.3) |
| Boiled water scalded patient | Soak too hot | Red skin, blistering | Cool with clean lukewarm water, cover, treat as a burn (Vol 1 Ch 4) |

## 13. Troubleshooting

| Symptom | Likely cause | Try |
|---|---|---|
| Bottle jet sprays wide | Hole ragged | Make a fresh smooth hole with a heated, tapered nail |
| Bottle only drips | Hole too small or bottle too hard | Enlarge to 1.5 mm; use a softer bottle; shake out air |
| Syringe plunger sticks | Dry rubber, dirt | Wet with boiled water; use a new syringe; lubricate with a dab of petroleum jelly outside the barrel only |
| Cannot count pulse | Cold fingers, weak pulse | Warm your hand; use neck (carotid) or inside of the elbow; count over the full minute |
| Pendulum drifts | Swing too wide, knot slipping | Keep under 15 degrees; knot the pivot; recheck length |
| Redness mark washed off | Water on ink | Use charcoal or a grease pencil; redraw and note time |
| Dressing smells even after changing | Dead tissue left in; infection | Irrigate again; drain; escalate (original 7.2); check for maggots |
| Wound gapes after tape | Tension; swelling | Remove tape and leave open; dress loosely; recheck in 24 h |

## 14. Maintenance

- Wash and dry the irrigator after each use; boil bottle caps and syringes 10 minutes between patients (rubber may degrade with repeated boiling; replace when sticky).
- Re-wrap and re-date dressing packs weekly (original 5.2 storage).
- Check canner gasket and vent pipe each use; wipe and dry.
- Rewrite the card each morning; keep an index of patients and dates in a bound notebook.
- Keep a tally of cloth pieces: out, washed, in use. Retire pieces that are thin, stained or stiff.

## 15. Resource use

Per wound: 0.5 to 5 L of clean water, 1 to 3 pieces of cloth (washable), a few minutes of fuel per boil. A wound zone for six patients uses about 19 L of water per day, 27 cloth pieces cycled, and about 3 to 5 kg of dry wood (planning value, worked from the A01 net-heat figure, not measured). The scarce items are carer time and the clean-water supply, not the irrigator.

## 16. Environmental limits

- **Cold (Alberta winter):** water and bottles freeze; keep the irrigation jug, syringes and dressing jars in the warm zone. Do not soak in a cold room; warm the patient first. Cold slows healing and masks pain; frostbitten tissue is wound-care plus Vol 1 Ch 4.
- **Heat and flies:** maggot risk in warm months (original 7.4); cover wounds; change dressing more often; screen the room.
- **Flood and manure:** treat every wound as contaminated and give 3 to 5 L irrigation, leave open.
- **Altitude:** use 9.4 for the canner and for boiling time (water boils at 97.7 C at 668 m, so lengthen boiling-only steps; the A03 chapter does not give an extra time).
- **No power or light:** the string pendulum and a window or lantern do the job.

## 17. Risks and limits of this chapter

- Wound care can hurt people. Strong irrigation, picking out debris, soaks and tape all have risks. A tourniquet, deep wounds of the chest, belly or head, eye penetration, or arterial bleeding are outside this chapter (original 6.5 and Vol 1 Ch 4).
- **Not specialist-reviewed.** A nurse, physician, wound-care specialist and infection-control reviewer must check: the closure scoring in section 8, the irrigation pressure and volume ranges, the sepsis and breathing thresholds as used at the bedside, the tetanus table and the soak guidance.
- The jet range test, bottle irrigator, flour-paste tape, cloth sterilisation and string pendulum are proposed improvisations with no test. They are marked UNVERIFIED.
- Closure scoring (section 8) was devised here and has no outcome data.
- Hot soaks and drainage of abscesses carry burn and injury risk.
- The advice that most infected cuts get better with drainage and soaks is in the original (7.6); it is not re-sourced here. Sepsis kills without antibiotics.

## 18. Corrections and proposals

- **C-A03-5 (new):** original section 6.6, row "Last dose more than 10 years ago, or unknown": for a dirty wound it advises booster and TIg. The Canadian Immunization Guide gives TIg only for unknown or fewer than 3 doses; people with 3 or more doses need the booster but not TIg (unless humoral immune deficient). Proposed: split the row. Tier 2 under DECISION-002 (needs primary-source agreement; the Canada.ca page was read in full for the table, so Source-supported is the most this note can claim). Not specialist-reviewed.
- **C-A03-6 (new):** original section 5.2 step 4 says about +1.5 to 2 psi at 650 to 900 m. Calculation: +1.1 psi at 668 m, +1.6 psi at 929 m (+1.7 at 1,045 m, +2.3 at 1,383 m). Proposed: replace the range with the table in 9.4 and tell readers to use their own elevation. A fixed 15 psi weight reaches 119.7 C at 668 m, in agreement with the original's "about 119 C". Tier 1 type (arithmetic, script reproduces it), but the elevations are assumed from memory; label Calculation-checked, not specialist-reviewed.
- **Noted, no change:** the original 1 level tsp per 500 mL salt soak is about 1.0 to 1.2 per cent, not 0.9; adequate for soaks.
- Existing C-A03-1 (home ORS) and C-A03-2 (0.5 per cent bleach) are in registers/CORRECTION-REGISTER.md and the earlier A03 chapters.
- **Overlap and conflict with the parallel A03 chapter** (development/A03/A03-ch1-20261203T211623Z-wound-irrigation-and-steam-sterilising.md, pushed minutes before this one by a parallel run): it also gives a jet range test and an altitude gauge table, and it independently finds +1.1 psi at 668 m (this chapter's C-A03-6 and its C-A03-3 agree). It uses a working irrigation pressure of 8 to 15 psi; this chapter quotes about 5 to 8 psi from an FP Notebook summary. Neither is confirmed at primary-source level. Logged as C-A03-7, open. Until resolved, treat the figure as a range from 5 to 15 psi with 8 psi the point where both agree; a gentle jet that still washes grit away is better than none, and very high pressure is untested here.

## 19. Cross-references

Vol 1 Ch 1 (water), Ch 4 (bleeding, burns, frostbite, rabies). Vol 3 Ch 1 sections 3 (hand-washing), 4 (disinfectants), 5 (sterilising and cloth), 6 (wound care), 7 (infection), 9 (sick-room), 11 (supplies), Checklists B and C. Vol 3 Ch 2 section 2.13 (dehydration). Vol 3 Ch 3 (pain relief, antibiotics). Vol 3 Ch 4 (childbirth and puerperal fever; vaccine storage). Vol 3 Ch 5 (stitching, abscess, dental). A03 rehydration chapter (ORS), A03 disinfectant arithmetic chapter (bleach strengths), A01 firewood and fuel chapter (net heat), A01 water and sanitation drafts. Figures: A03-fig3 jet range, A03-fig4 gauge vs elevation, A03-fig5 wound card.

## 20. Sources and verification status

Read in this run (2026-12-03):
- Public Health Agency of Canada, Canadian Immunization Guide Part 4, "Tetanus toxoid", Table 1 (guide to tetanus prophylaxis in wound management), TIg dose text, incubation: page read in full for the table and dose paragraph. Source-supported for section 11.
- FP Notebook, "Wound Irrigation" (read): tap water as safe and effective as saline (citing Fernandez, Cochrane 2012 and Weiss BMJ Open 2013); syringe irrigation about 5 to 8 psi; minimum 250 to 500 cc or 50 to 100 mL per cm wound length, 1,000 cc or more if contaminated; avoid hydrogen peroxide and stock-strength povidone iodine inside the wound. This is a clinical reference summary, not a primary study. Cochrane and PMC pages were seen in search result excerpts only (Fernandez 2022, "Water for wound cleansing"); I did not read their conclusions beyond the excerpt, and I did not verify the 5 to 8 psi figure or any upper pressure limit against a primary source.
- Sepsis-3 (Singer et al., JAMA 2016; PMC4968574) and qsofa.org: qSOFA = respiratory rate 22 or more, altered mentation, systolic BP 100 or less; seen in search result excerpts only. Source-supported for the thresholds, not for how the card uses them.
- WHO IMCI chart booklet and NCBI DCP3 table: fast breathing at 50 or more for 2 to 11 months and 40 or more for 12 to 59 months; under 2 months 60 or more (the latter from search excerpts of a WHO-linked paper and a student site; WHO page not fully read). One NCBI excerpt wrote "<=40" for 12 to 59 months, which looks like a typo for 40 or more; the WHO booklet excerpt says "40 or more".
- Steam saturation: IAPWS-IF97 region 4 equation implemented from memory of the published coefficients and checked against a known point (101.418 kPa at 100 C, close to the table 101.42) and against an independent Antoine fit within 1 kPa; ISA barometric formula from memory. Elevations of cities assumed from memory.

Arithmetic: review/calc/A03_wound_care_calc.py, run in this session, exit 0, 0 failed checks; output saved in review/calc/A03_wound_care_calc.out.txt. Hand-checked: 10 N / 5.60 cm² = 17.9 kPa; sqrt(2 × 34,474 / 1,000) = 8.30 m/s; 0.6 × 1.767 × 10⁻⁶ × 8.30 = 8.8 × 10⁻⁶ m³/s; 205.04 − 93.55 = 111.5 kPa = 16.17 psi; 10 × 4.186 × 95 = 3,977 kJ.

NOT verified: the 5 to 8 psi target at primary-source level and any upper limit; the 6 and 12 hour closure windows; the closure score; hot-soak temperature limits; flour-paste tape; moss or cloth improvisations; raw honey cautions; boiled-water spore statement beyond general knowledge; 20 to 30 minutes holding time at 121 C and 30 to 40 minutes for a weighted canner at altitude; 0.4 psi from a 30 cm pour; catheter-tip improvisation; the daily wood budget (worked from A01, assumed efficiency).

No clinician, nurse, infection-control practitioner or wound-care specialist has reviewed this chapter. No physical test or print proof. Label: Draft; Source-supported for the items named above; Calculation-checked for arithmetic only. **Not specialist-reviewed.**
