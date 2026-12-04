# A01 Chapter 4B development increment — First-aid panels: cold injury and rewarming numbers, frostbite bath, heat stroke cooling, splint sizing and stiffness, recovery-position panel, a pendulum metronome for CPR

> **NOT SPECIALIST-REVIEWED. NOT MEDICALLY REVIEWED. NOT PHYSICALLY TESTED.**
> Verification label: **Draft; Calculation-checked by the author only; Source-supported only for the items marked SRC in section 19 (read as web-page excerpts on 2026-12-04, not as full papers).** Arithmetic is in `review/calc/a01_ch4b_cold_splint_panels_checks.py` (output `review/calc/a01_ch4b_cold_splint_panels_checks.out.txt`, 68 checks, 0 failures). Every physiological planning value that is not marked SRC (foot mass, fraction of tissue water frozen, shivering and resting heat, insulation values, splint-segment fractions, material strengths) is the author's recollection or assumption and is listed as UNVERIFIED in section 20. A hands-on first-aid or wilderness first-aid course is the proper way to learn these skills; this chapter is a numerical back-up for people who cannot get one and a companion for those who have. **Where this chapter and a trained instructor, a clinician or local protocol disagree, follow them.**

Supplements, and does not replace, original Vol 1 Chapter 4 (retained unchanged; "O§" below means that chapter) and the first increment `A01-ch4-20261203T212400Z-first-aid-trauma-numbers-and-tools.md` ("Ch4" below, which handled bleeding, burns, fluids, CPR cycle arithmetic, insulation under a casualty and stretcher poles). This increment fills the open gaps Ch4 listed in its section 20: cold-injury rewarming, heat illness, splints by site and recovery position. It does not repeat Ch4 Table 8 (bed thickness) or Ch4 section 9.6 (CPR cycle times).

Companion chapters: cold-refuge heat budget (`A01-stage01-20261203T190403Z`), fuel and firewood (`A01-ch3-20261203T201012Z`), stove, chimney and CO (`A01-ch3-20261203T210900Z`), threat assessment and the 72-hour plan (`A01-ch1-20261203T223000Z`, wind chill figure F12), navigation and the first 90 days (`A01-ch6-20261204T001225Z`).

---

## 1. Purpose

The original chapter gives a layperson the order of actions for cold injury (O§15), heat illness (O§16), fractures (O§10) and the unresponsive person (O§6). It does not say how long rewarming takes, how much a hot-water bottle actually adds, how much insulation a casualty needs to stop losing heat, how large a frostbite bath must be to stay in range, how long a heat-stroke casualty needs to be cooled, how long a splint must be or why a folded card works as a splint, or how a group with no watch can keep compressions at the right rate. A team that can answer these makes better choices with improvised gear, and can see when the improvised gear cannot do the job.

This increment gives, in order: (a) the heat arithmetic of a cold casualty (section 9.1), which shows that rewarming is slow and that insulation does more than added heat; (b) what a warm bottle adds and what it costs in fuel (9.2); (c) the insulation needed to hold a resting casualty in balance at any air temperature (9.3); (d) immersion times and what the "1-10-1" rule does and does not say (9.4); (e) the frostbite rapid-rewarming bath: volume, top-up, fuel and time, and the refreeze rule (9.5); (f) a check interval that fits the frostbite clock in the original (9.6); (g) heat-stroke cooling energy, time and water (9.7); (h) splint length by height and stiffness of a folded splint (9.8–9.9); (i) the reassessment workload (9.10); (j) a pendulum metronome for chest compressions (9.11); (k) paper panels for recovery position, CPR hands and splint cards (section 17).

## 2. Principles

1. **A cold casualty is a heat-balance problem.** Net heat = production + added heat − loss. The body holds about 210–240 kJ per degree (70 kg), so 40 W of net gain raises mean body temperature only about 0.6 °C per hour (Table 1). Stop the loss first; added heat is the smaller term.
2. **Insulation and a vapour barrier do the work; bottles help a little.** Four litres of 45 °C water add about 0.7 °C to the whole body (Table 2). A wrap with too little insulation loses more than any bottle supplies (Table 3).
3. **Never rewarm a frostbitten part that may freeze again.** A thaw that is followed by a refreeze is worse than staying frozen (O§15.3). If walking out on frozen feet is necessary, do not thaw them first. The bath is for the shelter, with fuel for the whole thaw and for keeping the casualty warm afterwards.
4. **Water for a frostbite bath is mostly an energy and volume problem.** One thawing foot absorbs about 240 kJ (assumed), enough to cool 10 L of bath by 5.7 °C. Prepare more water than seems necessary, in two vessels, with a thermometer or a trusted elbow (Table 5).
5. **Check at the speed of the hazard.** The original's 15–30 minute buddy check does not fit its own frostbite clock below a wind chill of about −28 (Table 6).
6. **Heat stroke is a race of minutes; cooling is the treatment.** Immersion in cold water cools about 0.15–0.35 °C per minute in the literature excerpts read; evaporation methods must lose about 0.4 kg of water per half hour to match (Table 7).
7. **A splint is a length and a stiffness.** The length is set by the casualty's own limb (Table 8); the stiffness is set by shape, not by the material (a folded trough is hundreds of times stiffer than a flat card of the same width, Table 9).
8. **Reassessment is work.** A splinted or tourniquet casualty needs about 30 checks in 24 hours (Table 10). A community that splints four people has pledged six watcher-hours a day.
9. **Rates are counted, not guessed.** A 29.6 cm pendulum gives a beat every 0.545 s; people drift fast or slow without one (Table 11).
10. **State what you do not know.** The tables use ranges; a trend over 15 minutes beats a single number.

## 3. Prerequisites

Read O§6, O§10, O§15 and O§16 and Ch4 sections 2 and 17. Be able to take a pulse and count a breath rate for 30 seconds. Arithmetic: multiplication, division, percentages. A working clock or a pendulum (9.11). A thermometer that reads at least 0–50 °C for water (a household dairy or stove thermometer, or a cooking one); a clinical thermometer that reads 28–42 °C is useful but rare. Know the casualty's weight and height to within 10 percent.

## 4. Materials, tools and how to make them

### 4.1 Standard conditions (manufactured items available)
Sleeping bag and closed-cell pad, vapour barrier (space blanket or bag), hot-water bottles with covers, insulated pail or basin (two), dairy or stove thermometer, low-reading clinical thermometer, triangular bandages, padded aluminium splints, elastic bandage, scissors, tape, stopwatch or watch with a seconds hand.

### 4.2 Resource-constrained (some items; substitute the rest)
| Need | Substitute | How to make it |
|---|---|---|
| Vapour barrier | Garbage bag, bread bag, tent fly, heavy plastic sheet | Inside the outer insulation, outside dry inner layers. Cut a hole for the head; the face stays free. A plastic layer against skin sweats; a thin dry layer sits between |
| Insulation under a casualty | Spruce boughs, straw, spare coats, a rolled sleeping pad | See Ch4 Table 8. Add 50 percent to the thickness for compression |
| Hot-water bottle | Metal fuel bottle with a screw cap (not one that has held fuel), glass bottle in a sock (not for heat above 60 °C), a leak-proof drink bottle, a pot lid wrapped in a towel | Fill with water at about 45 °C (section 9.2), check the seal by inverting over a sink, wrap in at least 1 cm of cloth. Never fill a plastic drink bottle with boiling water |
| Water bath vessels | Pail, basin, stock pot, cooler, dishpan | Two vessels of at least 10 L each. One is the soak; the other is the top-up kettle bath |
| Thermometer for water | Dairy, jam or stove thermometer; a thermometer from a fridge or baking oven | Calibrate in a mix of crushed ice and water (0 °C) and, if possible, in boiling water (about 100 °C at sea level, roughly 97 °C at 1 000 m; recalled, not read). The dial needle must not be forced |
| Splint | Folded cardboard trough, rolled magazine, rolled sleeping pad, board 19 × 89 mm, ski, snowshoe, curtain rod, two sticks and a coat | Section 9.9 for the trough; pad with a towel 2–3 cm thick over bony points |
| Ties | Triangular bandages folded to a cravat, scarves, belts, strips of sheet | Fold a 1 m square cloth to a band of about 5 cm and tie with a reef knot over the splint, not over the injury |
| Metronome | String and a small weight, 29.6 cm | Section 9.11 |

### 4.3 Emergency and last-resort tools
- **Emergency (alone, or no kit).** Body-to-body warming in a sleeping bag with a second person for a mild case (O§15.2 step 4), a body-warm bottle under the arm, a hat. For a frostbitten hand: warm it in your own armpit or against a partner's belly (frostnip only). For a fracture: tie the injured leg to the other leg with cloth and stuff the gap with clothing.
- **Last resort (resources exhausted).** For a casualty that cannot be rewarmed in the next hours and who is dying: comfort, shelter, shade or warmth, small sips if swallowing, and the plan for who will watch overnight. Record what happened. Where a hospital is reachable, go early; the numbers in section 9 are for cases where it is not.

## 5. Substitutions that must not be made

- **No hot-water bottle above about 45 °C against numb or unconscious skin.** The casualty cannot warn you. (Planning value ASSUMED; the SRC guideline excerpt warns that small chemical heat packs carry burn risk and do not supply enough heat for core rewarming.)
- **No hand warmers as a core-rewarming source.** SRC (Wilderness Medical Society hypothermia guideline excerpt): small chemical heat packs do not provide enough heat to change core temperature and risk burns. They are fine for a glove or boot.
- **No open fire, stove top, hot stones or a heat pack applied directly to frostbitten skin.** It is numb and burns without pain (O§15.3).
- **No rubbing, no snow, no walking on a thawed foot** unless the alternative is death.
- **No alcohol as a "warmer"** (O§15.2).
- **No ice or very cold water for burns over 20 percent of the body** (O§11.1) and **no ice bath for a hypothermic casualty**; the reverse is true for heat stroke (9.7).
- **No rope, wire or cord as a splint tie** on a limb; use a flat band that spreads the pressure (Ch4 section 9.2).
- **No splint tied over the break itself**, and no splint that hides the fingers or toes (you need them to check circulation).

## 6. Steps

### 6.1 Cold casualty (hypothermia), standard / resource-constrained
1. Make the scene safe: out of wind, wet and snow, in a warm room if one exists (stage 01 refuge numbers).
2. Handle gently. Keep horizontal. Cut off wet clothing; every minute of exposure costs heat (T12: 250 W of extra loss for 3 minutes is 45 kJ, about 0.19 °C of the whole body).
3. Put insulation **under** the casualty first (Ch4 Table 8), then wrap: dry inner layer, insulation, vapour barrier over, outer wind layer. Cover the head, leave the face free.
4. Compare the wrap with Table 3. At −20 °C air a resting casualty needs about 7.7 clo (a sleeping bag rated to −30 and a pad); in a +5 °C room only about 4 clo. If the insulation is thin, **move the casualty to the warm room** before adding bottles.
5. Add warm (not hot) bottles to the trunk (armpits, chest, neck, groin) after the wrap, outside the dry inner layer. Bottle skin temperature stays at or below 45 °C (section 9.2).
6. Warm sweet drinks only if the casualty is awake and swallowing. Offer food (O§15.2).
7. Record every 15 minutes: breathing, pulse, alertness, shivering, skin, wrap changes. Re-warm bottles every 1–2 hours.
8. Keep flat and watched for 24 hours after rewarming (O§15.2).

**Emergency (alone, a partner in the same bag, a coat and no bottles):** wrap both in everything; body heat of a resting partner is about 80 W (assumed), which is more than a bottle gives (5.8 W per litre over two hours, section 9.2). Do not let both of you get cold; cap the time and re-assess.

**Last resort:** if the casualty has no pulse and no breathing, O§15.2 step 6 and CPR continue; the continuation time is **[UNCERTAIN]** in the original and is **not resolved here** (no reviewed source read). Stop only for the conditions listed in O§15.2: frozen solid, obviously lethal injuries, rescuers in danger.

**Stop conditions:** the casualty is awake, warm, drinking and has stopped shivering because they are warm (not because they are cold); the casualty is recovering from shivering, not sinking.

### 6.2 Frostbite, standard
1. Treat hypothermia first. Remove rings, tight boots, wet gloves (O§15.3).
2. Decide: **will the part stay warm after thawing, with no refreeze risk, with fuel and shelter for at least 24 hours?** If not, do not thaw. SRC (WMS frostbite guideline excerpt) also advises passive thawing when rapid and sustainable rewarming is not possible.
3. Prepare two vessels and heat water (section 9.5): 20 L (two feet) takes about 24 minutes at 2 kW to the water and 1.3 kg of dry wood at 15 percent efficiency (assumed). Heat it **before** the casualty arrives if possible.
4. Mix to **37–39 °C** (SRC). Mixing rule: for a bath of 20 L at 5 °C start, 7.1 L of boiling water and 12.9 L of cold gives 38.5 °C (T5). **Always add hot to cold, stir, measure, then lower the part.** Test with an uninjured hand held in the bath for at least 30 seconds if no thermometer (SRC, WMS excerpt).
5. Immerse the part up to the healthy tissue, loosely. Keep the temperature in range: remove 2 L and add 2 L of 60 °C water when it falls below 36 °C (T5: restoring a 10 L bath from 33 to 38.5 °C needs 2.04 L).
6. Continue until the part is **soft and pliable** (SRC: approximately 30 minutes, variable). Expect severe pain; see O§15.3 for analgesia (doses are in Vol 3, not here).
7. Dry gently, loose bulky dressing, cotton between toes and fingers, leave blisters, elevate. No walking on thawed feet unless essential.

**Resource-constrained:** one pail; use a thermometer; divide into hand and foot sessions; keep a second pot of water on the stove at 60 °C (never boiling in the pail); insulate the pail with a coat and a lid.

**Emergency (no thermometer, no second pot):** gradually warm the part in the armpit or against a partner's belly (frostnip); for deep frostbite, passive thawing in the warm room is better than an overheated bath.

**Last resort:** if the part cannot be kept warm afterwards, **do not thaw**; protect it from further cold, and make sure the casualty's trunk and head are warm.

### 6.3 Heat illness, standard
O§16 gives the signs. For **heat stroke** (confusion, collapse, hot skin): move to shade or a cool room; strip; cool at once. If cold water is available in quantity, immerse to the neck for **about 10–20 minutes**, with the head held clear and a person at the head (SRC rates). If not, soak the skin and fan hard; ice or snow packs at the neck, armpits and groin (O§16). Stop when the temperature is about **38.5 °C** (O§16; SRC: the study excerpt used 38.6 °C as the safe cooling limit) or the casualty is shivering, whichever comes first, then dry and watch. Do not wait for transport.

### 6.4 Fractures and splints, standard
1. Control bleeding and life threats (Ch4 section 6).
2. Check **CSM** below the injury (O§10.2): circulation, sensation, movement.
3. Splint as found. Measure the casualty's **good** limb for length (section 9.8).
4. Pad bony points 2–3 cm. Tie at least four ties for a thigh splint: above and below the break, at the joints above and below, none over the break.
5. Re-check **CSM** within 5 minutes of the last tie and then on the schedule in section 9.10.
6. Elevate if comfortable; cold pack in cloth, 20 minutes on and 20 off (O§10.2).

**Resource-constrained:** use the trough (9.9) or a rolled sleeping pad; tie the legs together if a rigid splint is not possible.

**Emergency:** body splint: tie the injured limb to the other limb or the arm to the chest.

**Last resort:** accept a poorly aligned limb rather than the loss of the casualty; the order is life first.

### 6.5 Unresponsive and breathing: recovery position
Use the panel (F34, section 17). Kneel, arm out at 90°, far arm across to the cheek, far knee up, roll toward you, top knee at about 90°, head tilted back with the mouth lowest; check breathing every minute. **Spine injury suspected:** keep the head, neck and trunk in a line and log-roll with at least three helpers (O§6.2). Never leave an unconscious breathing person on their back (O§6.5).

### 6.6 CPR: place the hands, count the rate
Floor, firm surface, **heel of one hand on the lower half of the breastbone**, other hand on top, 5–6 cm deep, 100–120 per minute (O§6.6). Use a pendulum (9.11), a watch or a counted song. Swap every 2 minutes (220 compressions at 110 per minute).

## 7. Drawings

- **A01-F31** rewarming rate against net heat, and clo needed against air temperature. Monochrome SVG; no dimensions in mm because it is a chart.
- **A01-F32** frostbite bath temperature after a part has thawed against bath volume.
- **A01-F33** splint length against height, and flat card against folded trough cross-section (dimensions in mm).
- **A01-F34** recovery position, four steps (schematic panel). Not dimensioned; not clinician-checked. A redraw by a person who has done the manoeuvre is recommended.
- Not drawn: CPR hand position on the chest (the landmarks are in O§6.6), sling and swathe (original O§10.3 text), the dairy-thermometer calibration, pendulum hanger.

All four figures are Draft, XML-valid, and were rendered in Chromium and viewed; labels were moved after the first render. None is print-proofed.

## 8. Measurements

| Measurement | How | Accuracy needed |
|---|---|---|
| Water temperature for the bath | Thermometer, or an uninjured hand for 30 s | ± 1 °C for the band 37–39 °C |
| Casualty body temperature | Low-reading thermometer, or the signs in O§15.1 | ± 0.5 °C; the signs are enough for planning |
| Bath volume | Count litres in a marked jug | ± 10 percent |
| Splint length | Measure the casualty's good limb against the splint, joint to joint | ± 2 cm |
| Compression rate | Pendulum, watch, or count 100 in 55 s | ± 5 per minute |
| Time of each check | Written on the chart | ± 1 minute |
| Pendulum length | String from pivot to centre of the weight | ± 3 mm (T11: 1 cm of error is 1.8 per minute) |

## 9. Formulas, worked examples and tables

Planning mass M = 70 kg unless stated. Body specific heat c: **the widely used 3.47 kJ/kg·K was, according to a 2023 paper (SRC, excerpt), assumed and not measured; the paper calculates about 2.98 (range 2.44–3.39).** The two differ by 16 percent, so every rate below is quoted with both values.

### 9.1 Heat storage and rewarming rate
Heat needed to raise the mean body temperature by ΔT: Q = M c ΔT. Rate: dT/dt = P_net / (M c), with P_net in W.

**Worked example.** 70 kg, c = 3.47: heat capacity 242.9 kJ/K = 67.5 Wh/K. To raise by 3 K needs 729 kJ = 202 Wh. At 40 W net: 40 × 3.6 / 242.9 = 0.59 °C/h; 3 K takes 5.1 h (4.3 h at c = 2.98).

**Table 1 — rewarming rate of a 70 kg adult (T1).**
| Net heat gain (W) | °C/h (c 3.47) | °C/h (c 2.98) | Hours for 3 K (3.47) | (2.98) |
|---|---|---|---|---|
| 10 | 0.15 | 0.17 | 20.2 | 17.4 |
| 20 | 0.30 | 0.35 | 10.1 | 8.7 |
| 40 | 0.59 | 0.69 | 5.1 | 4.3 |
| 60 | 0.89 | 1.04 | 3.4 | 2.9 |
| 80 | 1.19 | 1.38 | 2.5 | 2.2 |
| 100 | 1.48 | 1.73 | 2.0 | 1.7 |

**Caution.** This is a lumped model of the **mean** body temperature. It does not model "afterdrop" (the core can keep falling as cold blood returns from the limbs) and it does not predict the core temperature a thermometer will show. Use it to see scale, not to schedule.

**Shivering.** SRC (StatPearls excerpt): shivering can raise metabolic heat production several-fold above rest. A casualty who has stopped shivering and is still cold has used up this reserve (O§15.1 moderate stage).

### 9.2 Warm bottles: usable heat and fuel
Usable heat per litre when the bottle cools to skin temperature (35 °C): q = 4.186 × (T_fill − 35) kJ.

**Table 2 — usable heat per litre (T2).**
| Fill (°C) | Usable kJ/L | 1 L bottles per 1 °C of whole body (c 3.47) |
|---|---|---|
| 40 | 20.9 | 11.6 |
| 45 | 41.9 | 5.8 |
| 50 | 62.8 | 3.9 |
| 55 | 83.7 | 2.9 |

**Worked example.** Four litres at 45 °C: 4 × 41.86 = 167.4 kJ = 0.69 °C of whole body (0.80 at c = 2.98). Spread over 2 hours a single 1 L bottle at 45 °C supplies only 5.8 W. **Lesson:** a bottle's main value is comfort and local warmth at the trunk, and as a hot-water supply for drinks; the insulation and vapour barrier are the treatment. SRC: hot-water bottles are named in the WMS hypothermia guideline excerpt among external heat sources; small chemical packs are not.

**Fuel to heat the bottles.** 4 L from 5 to 45 °C needs 669.8 kJ. At 15 MJ/kg dry wood and 10, 15, 25 percent water-heating efficiency (assumed): 447, 298, 179 g. Cross-reference: fuel chapter for stove efficiency.

### 9.3 Insulation needed to break even
For a casualty with skin at 33 °C (assumed) and body area 1.8 m² (REC), steady loss through a wrap of resistance R is L = A (T_skin − T_air) / R. To hold the casualty in balance at metabolic output P: R = A (T_skin − T_air) / P. 1 clo = 0.155 m²K/W.

**Worked example.** −20 °C air, resting 80 W: R = 1.8 × 53 / 80 = 1.19 m²K/W = 7.7 clo. In a +5 °C room with a hypothermic 60 W: R = 1.8 × 28 / 60 = 0.84 m²K/W = 5.4 clo.

**Table 3 — clo needed for balance (T3).**
| Air (°C) | 60 W (hypothermic) | 80 W (rest) | 120 W (light shivering) |
|---|---|---|---|
| +10 | 4.5 | 3.3 | 2.2 |
| +5 | 5.4 | 4.1 | 2.7 |
| 0 | 6.4 | 4.8 | 3.2 |
| −10 | 8.3 | 6.2 | 4.2 |
| −20 | 10.3 | 7.7 | 5.1 |
| −30 | 12.2 | 9.1 | 6.1 |

**Loss through a given wrap** (clo values are ASSUMED and cannot be measured without a heated manikin, so treat them as comparative only): 5 clo at −20 °C loses 123 W; 8 clo at +5 °C loses 41 W; 10 clo at −20 °C loses 62 W. A casualty who produces 60 W needs 10.3 clo to break even at −20 °C (Table 3), more than most field wraps give; **the casualty must be moved to shelter or the refuge heated**. This is the same conclusion as the stage 01 heat budget reached from the room side.

### 9.4 Cold-water immersion: scale and the 1-10-1 rule
Time for the mean body temperature to fall 3 K at a net loss L: t = M c × 3 / L. **Table (T4):** 50 W → 243 min (c 3.47) / 209 (2.98); 100 W → 121 / 104; 200 W → 61 / 52; 400 W → 30 / 26; 800 W → 15 / 13 minutes. Real immersion losses depend on clothing, fat, motion and water temperature and were not looked up (recalled to be several hundred watts, unverified); the model sets scale, not prediction.

SRC (CSBC and Giesbrecht pages, excerpt): the 1-10-1 rule names three phases in cold water — about 1 minute of cold-shock breathing, about 10 minutes of useful movement of arms and legs before cold incapacitation, about 1 hour before unconsciousness from hypothermia — and says to keep the airway clear and wear a lifejacket. SRC (National Center for Cold Water Safety page, excerpt) argues the rule is misread: the loss of breathing control lasts longer than a minute, ability declines continuously through the 10 minutes, and drowning from incapacitation usually comes before hypothermia. **Use:** self-rescue starts in the first minute; do not plan on a fixed 10 minutes; do not enter cold water in an emergency without a flotation aid; for a person pulled out of ice water see O§15.5.

### 9.5 Frostbite rapid-rewarming bath
Heat absorbed by a thawing part: Q = m c_t (T_end − T_start) + m w f L_f, with m the part mass, c_t tissue specific heat (3.3 kJ/kg·K assumed), w water fraction of tissue (0.65 assumed), f fraction of that water frozen (0.5 assumed), L_f = 334 kJ/kg, start −5 °C, end 35 °C (assumed).

**Worked example (one foot, m = 1.0 kg incl. ankle, assumed).** Sensible 132.0 kJ + latent 108.6 kJ = 240.6 kJ. A hand (0.45 kg) is 108.3 kJ. Bath temperature drop = Q / (V × 4.186): 10 L: 5.7 K; 20 L for two feet: 5.7 K; 5 L: 11.5 K.

**Table 5 — temperature drop of bath by thawing alone (T5).**
| Bath (L) | One foot (K) | Two feet (K) | One hand (K) |
|---|---|---|---|
| 5 | 11.5 | 23.0 | 5.2 |
| 10 | 5.7 | 11.5 | 2.6 |
| 15 | 3.8 | 7.7 | 1.7 |
| 20 | 2.9 | 5.7 | 1.3 |
| 30 | 1.9 | 3.8 | 0.9 |

**Pail losses.** An uninsulated pail with 0.25 m² of surface in 5 °C air loses about 82 W at 38 °C (h = 10 W/m²K, assumed): 148 kJ in 30 minutes, 3.5 K from 10 L. **Total without top-up for one foot in 10 L over 30 minutes: 9.3 K, falling from 38.5 to 29.2 °C — below the 37–39 °C band** (SRC). So the bath must be topped up and insulated.

**Top-up rule.** To restore V litres at T_low to T_goal with water at T_add, remove x = V (T_goal − T_low) / (T_add − T_low) and add the same volume. 10 L at 33 °C with 60 °C water: 2.04 L (check: ((10−2.04)×33 + 2.04×60)/10 = 38.5).

**Heating the water.** 20 L from 5 to 40 °C: 2 930 kJ. At 2 kW to the water: 24.4 min. Dry wood at 15 percent: 1.30 kg. **To reach 38.5 °C by mixing boiling and cold:** hot fraction = (38.5 − 5)/(100 − 5) = 0.353 → 7.1 L boiling in 20 L. Pour boiling water only into the cold, never into the pail where the foot is.

**Warning.** Altitude lowers the boiling point; use the thermometer, not the colour of the water.

### 9.6 Check interval against the frostbite clock
The original (Vol 1 Ch2 s1.3, "Frostbite Clock") gives earliest frostbite times by wind chill; O§15.4 recommends face checks "every 15–30 minutes" in strong wind or below −25 °C. Planning rule (ASSUMED): check interval τ ≤ t_low / 2 so that signs are caught before the earliest time.

**Table 6 — interval against the clock (T6).**
| Wind chill index | Earliest frostbite | τ at most | Original 15–30 min |
|---|---|---|---|
| −10 to −27 | low risk | 30 min | adequate |
| −28 to −39 | 10 min | 5 min | **too long** |
| −40 to −47 | 5 min | 2.5 min | **too long** |
| −48 to −54 | 2 min | 1 min | **too long** |
| −55 and colder | under 2 min | none | cover all skin or stay in |

The practical answer is a **buddy system with facing glances every few minutes**, and no bare skin below −40. The wind-chill figure F12 and formula are in `A01-ch1-20261203T223000Z`.

### 9.7 Heat-stroke cooling
Heat to remove from 41 to 38.5 °C: Q = M c ΔT = 70 × 3.47 × 2.5 = 607 kJ (521 kJ at c = 2.98). SRC (consensus statement excerpt): recommended minimum cooling rate 0.15 °C/min (4.5 °C in 30 minutes); cold-water immersion in ideal conditions up to 0.35 °C/min, practical about 0.22. SRC (Gagnon 2010 excerpt): in that study it took 8.8 ± 2.6 minutes to reach a safe rectal limit of 38.6 °C.

**Table 7 — time to cool 2.5 °C (T7).**
| Rate (°C/min) | Time (min) | Equivalent power (W) |
|---|---|---|
| 0.35 (ideal) | 7.1 | 1 417 |
| 0.22 (practical) | 11.4 | 891 |
| 0.15 (minimum) | 16.7 | 607 |

**Tub water.** 150 L (assumed) absorbs 607 kJ with a rise of 0.97 K; the tub stays cold. 1.8 kg of ice would absorb the same. **Evaporation alone.** Latent heat 2.43 MJ/kg (REC); with 150 W of metabolic heat (assumed) the heat to remove in 30 minutes is 877 kJ, i.e. **0.36 kg of water must evaporate** (not drip off), a mean removal of 487 W; in 60 minutes 0.47 kg, 319 W. Soaked cloth that is dripping wet does little; the water has to leave the skin as vapour, so fan.

**Safety.** The cooling rates SRC are for athletes with exertional heat stroke; elderly or sick casualties and those with classic heat stroke may respond differently (unverified). **Do not use ice-cold immersion for a casualty who is already hypothermic or shivering.**

### 9.8 Splint length by height
Using segment fractions of height H (Drillis-Contini style, REC, not re-read): forearm 0.146 H, upper arm 0.186 H, thigh 0.245 H, knee-to-ankle 0.246 H, ankle height 0.039 H, knee height 0.285 H, hip 0.530 H. Outer leg splint (armpit, taken as 0.72 H, to ankle) = 0.681 H; inner leg splint (groin 0.47 H to ankle) = 0.431 H.

**Worked example.** H = 1.70 m: outer 115.8 cm; inner 73.3 cm; knee to ankle 41.8 cm; forearm 24.8 cm.

**Table 8 — segment lengths (cm), T8.**
| H (m) | Forearm | Upper arm | Knee–ankle | Thigh | Outer leg splint | Inner leg splint |
|---|---|---|---|---|---|---|
| 1.00 | 14.6 | 18.6 | 24.6 | 24.5 | 68.1 | 43.1 |
| 1.20 | 17.5 | 22.3 | 29.5 | 29.4 | 81.7 | 51.7 |
| 1.50 | 21.9 | 27.9 | 36.9 | 36.8 | 102.1 | 64.6 |
| 1.70 | 24.8 | 31.6 | 41.8 | 41.6 | 115.8 | 73.3 |
| 1.85 | 27.0 | 34.4 | 45.5 | 45.3 | 126.0 | 79.7 |

**Rule:** measure the **uninjured** limb; add 5 cm each end; use the table only to choose material before the casualty arrives. A child's proportions differ from an adult's (head and trunk are larger), so for under-12s measure.

### 9.9 Splint stiffness: board and folded trough
Bending stress of a board of width b and thickness t carrying a uniform load w over span L: M = wL²/8, Z = bt²/6, σ = M/Z. Deflection δ = 5wL⁴/(384 E I), I = bt³/12.

**Worked example.** A 1×4 board (19 × 89 mm), 1 m span, 15 kg leg (assumed): M = 18.4 N·m, Z = 5.36 × 10⁻⁶ m³, σ = 3.4 MPa; the strength margin to 40 MPa (REC for clear spruce, much lower with knots or green wood) is 11.6; δ = 4.2 mm at E = 9 GPa (REC). **Boards are rarely strength-limited as splints; length, padding and fastening are.**

**Folded trough.** A flat card of width 140 mm and thickness 3 mm has I = bt³/12 = 3.15 × 10⁻¹⁰ m⁴. Folding the same card into a trough with a 60 mm floor and two 40 mm walls (centroid 13.8 mm from the outside of the floor) gives I = 7.97 × 10⁻⁸ m⁴, **253 times stiffer**; a 20 N midspan load on a 0.45 m forearm splint deflects 241 mm for the flat card and 1.0 mm for the trough (E = 0.5 GPa for corrugated card, ASSUMED). **Lesson:** fold or roll; do not rely on thickness. Newspapers rolled into a tube, or a coat sleeve stuffed with straw and tied, work by the same principle.

### 9.10 Reassessment schedule
Check circulation, sensation, movement, pain and the ties: every 15 minutes for the first hour, every 30 minutes for the next three hours, hourly to 24 hours: 4 + 6 + 20 = **30 checks**; at 3 minutes each, **1.5 watcher-hours** per casualty per 24 hours (T10). Four casualties need 6 h; ten need 15 h. Add this to the community's duty roster (see the A08 roles material).

### 9.11 Pendulum metronome
A simple pendulum has period T = 2π√(L/g). Beating on both extremes, one beat = T/2. With g = 9.81 m/s²: L = g T² / (4π²).

**Table 11 — length for a beat rate (T11).**
| Rate per min | Beat interval (s) | Period (s) | Length L (cm) |
|---|---|---|---|
| 100 | 0.600 | 1.200 | 35.8 |
| 110 | 0.545 | 1.091 | 29.6 |
| 120 | 0.500 | 1.000 | 24.8 |

**Worked example.** 110 per minute: L = 9.81 × 1.091² / 39.48 = 0.2957 m. A 1 cm error in L changes the rate by 1.8 per minute. **Use:** a weight (key, nut) on a string from a nail at the edge of a shelf; start it swinging a few degrees (small amplitude; the period barely depends on amplitude below about 10°); push on the **extreme** each time (two pushes per period). Calibrate once against 100 beats counted over 55 s (for 110 per minute; T11). Ventilation clock: one breath every 6 s is 10 per minute; every 5 s is 12.

## 10. Inspection and tests

| Item | Test | Pass |
|---|---|---|
| Thermometer | Ice-water 0 °C ± 1; boiling at your altitude | within 1 °C |
| Bottle | Fill, seal, invert, press | no drip for 1 minute |
| Wrap | A volunteer in dry clothing lies in it for 30 minutes in a cold unheated porch or tent, with the air temperature written down | volunteer warm, not sweating, not shivering |
| Bath | Fill, add hot to cold, stir, 30 s forearm test | 37–39 °C on thermometer |
| Splint | Fit on a volunteer's good limb | joint above and below included, no tie over the joint |
| Trough | Hold on edge across two chairs 45 cm apart, load 2 kg | sag below 5 mm |
| Pendulum | 100 beats | 55 ± 1 s (110 per minute) |

## 11. Failure modes

| Failure | Cause | Effect | Prevention | Recovery |
|---|---|---|---|---|
| Bath temperature falls below 36 °C | No top-up, thin pail, small volume | Slow thaw, pain | 20 L for two feet, insulate, top up | Restore with 60 °C water (9.5) |
| Scald in bath | Boiling water poured in with the foot | Burn on numb skin | Add hot to cold first, measure | Treat as a burn (Ch4 9.4) |
| Refreeze | Walking out after thaw | Deeper injury | Thaw only at shelter | Re-protect; do not re-thaw immediately |
| Hot bottle burn | Above 45 °C against numb skin | Burn | 45 °C, 1 cm cloth, check skin hourly | Burn first aid |
| Casualty keeps cooling in the wrap | Under-insulated for the air temperature (Table 3) | Death spiral | Move to warm room, add insulation under | Re-wrap, warm room |
| Afterdrop collapse | Rough handling, limb rewarming first | Arrhythmia | Gentle, trunk first (O§15.2) | CPR if needed |
| Heat-stroke cooled too little | Soaked cloth that drips, no fan | Rate under 0.15 °C/min | Immersion or ice + fan | Increase surface, move air |
| Over-cooling | No stop at 38.5 °C | Shivering, hypothermia | Stop at 38.5 or at shivering | Dry, wrap |
| Splint too short | Not measured on the good limb | Joint moves | Table 8 + measure | Add a second splint |
| Splint too tight | Ties over the break, swelling | Circulation loss | Fingers visible, loosen at 5 min | Re-check CSM |
| Trough collapses | Card too thin or wet | No immobilisation | Two folds, double layer, dry | Replace |
| Pendulum off | String stretches, wrong length | Rate error | Re-check against 100 beats in 55 s | Shorten or lengthen |
| Compressions too slow | Fatigue | Poor flow | Swap every 2 min | Swap now |
| Recovery position not stable | Top knee not resting on floor | Casualty rolls onto back | Knee at 90° resting on floor | Re-position |

## 12. Troubleshooting

| Symptom | Likely cause | First action |
|---|---|---|
| Casualty keeps shivering after 2 hours in a wrap | Wrap too thin, wet, or room too cold | Check Table 3, move or add insulation |
| Casualty stops shivering but is still cold and drowsy | Moderate hypothermia | Treat as moderate (O§15.1); handle gently, trunk heat, no drink if not swallowing |
| Bath water too hot to hold a hand in | Over 40 °C | Add cold, stir, re-measure before the foot goes in |
| Part is soft but still white after 40 minutes | Deep injury | Continue the bath if temperature is kept, seek help |
| Heat-stroke casualty has no change at 20 minutes | Not enough contact or air movement | Immerse more of the body, add ice, fan |
| Splint feels loose after 30 min | Swelling went down | Re-tie, add padding |
| Splint feels tight, toes cold or pale | Swelling or tie too tight | Loosen ties, re-check CSM; go to the nearest help if still pale |
| Rescuers arguing about the rate | No metronome | Use the pendulum |

## 13. Maintenance

Keep thermometers dry; re-check at 0 °C every 6 months. Re-sew or replace hot-water bottles every year; check threads. Store two spare pail liners. Re-measure the pendulum string each year; weights can be re-hung. Replace padding that has been wet. Update the splint table when a new casualty height is recorded. Drill: once a quarter, each member makes a recovery-position, a trough splint and a bath mix on a volunteer or dummy (not with real injury).

## 14. Resource use

- Fuel: 20 L bath 5 → 40 °C is 2.9 MJ, about 1.3 kg dry wood (15 percent assumed); four 1 L bottles at 45 °C is 0.67 MJ, 0.3 kg.
- Water: 20–40 L for baths; 150 L for a heat-stroke tub if a tub is available; otherwise 0.4–0.5 kg to evaporate per half to one hour.
- Cloth: a 1 m square for a sling; two for a leg splint and ties; a bath insulation coat.
- People: 1.5 watcher-hours per casualty per day (9.10); two people per bath.
- Time: 30 minutes for a frostbite bath, 10–20 minutes for heat-stroke immersion, 24 hours of watching after rewarming.

## 15. Environmental limits

- Below −20 °C, work in shelter (O§15.4); keep water and bath vessels warm, as water freezes.
- At altitude, the boiling point is lower; use a thermometer.
- In a warm summer room, a bath will cool slower (smaller pail loss, T5 with 20 °C air: 10 × 0.25 × 18 = 45 W).
- Cold-water immersion in lakes: hypothermia is not the first risk; cold shock and incapacitation are (9.4).
- Heat stroke needs shade; direct sun increases the load.
- Wet snow and rain destroy insulation (Ch4 section 9.7).

## 16. Risks and consent

Rewarming can cause cardiac arrhythmia; the thaw is painful and can cause blisters; hot water can scald numb skin; ice immersion can induce cold shock and drowning risk if the head is not supported; splints can cut off blood flow; CPR breaks ribs. Ask consent where the casualty can give it. For unconscious casualties act in their interest. A community must agree **beforehand** what it will and will not attempt without a clinician (for example "no reduction of dislocations", "no amputation", "no hot-bath rewarming of the trunk"), and write it on the card. Do not claim a treatment works when the numbers say it is too slow or too weak; say so and act on what does work (insulation, shelter, transport, watching).

## 17. Charts and forms (paper)

**Form 17.6 — Cold casualty chart.** Name, weight, age; time found; stage by signs (O§15.1); wrap layers (list); air temperature; bottles (time, fill temperature); checks every 15 min: breathing, pulse, alert, shivering (Y/N); drinks; time warm; 24-hour watch signed.

**Form 17.7 — Frostbite bath log.** Part; start time; water temperature at start, every 5 minutes; top-ups (litres at 60 °C); end time; part soft? (Y/N); dressings; analgesia (name, time) per Vol 3.

**Form 17.8 — Heat-illness log.** Time; temperature if measured; cooling method; temperature or signs every 5 minutes; stop time (38.5 °C or shivering).

**Form 17.9 — Splint card.** Site; casualty height; good-limb measurement; splint material and length; ties (number); CSM at 5 minutes then on schedule; elevation; ice on/off times.

**Panel P1 — Recovery position** (F34): kneel; arm at 90°; far arm across to the cheek; far knee up; roll; top knee 90° resting on floor; head back, mouth lowest; recheck breathing every minute.

**Panel P2 — CPR hands:** lower half of breastbone, heel of hand, other hand on top, arms straight, 5–6 cm, 100–120 per minute, swap at 2 minutes; metronome length 29.6 cm for 110.

**Panel P3 — Splint:** measure the good limb; joint above and below; pad bony points; four ties; fingers and toes visible; CSM at 5 minutes.

## 18. Cross-references

- Original Vol 1 Ch4: O§6.2 recovery, O§6.5 mistakes, O§6.6 CPR, O§10 fractures and splints, O§11 burns, O§15 cold injuries, O§16 heat illness, O§17 allergic reactions (not here).
- Original Vol 1 Ch2 s1.3 Frostbite clock; Vol 1 Ch3 s4.8 warming a cold person at the fire.
- A01 Ch4 first increment: Table 8 bed thickness, section 9.2 tourniquet, 9.6 CPR cycle, 17 charts.
- A01 stage 01 refuge heat budget; A01 fuel chapter; A01 stove/CO chapter (hot water on a stove, burns).
- A01 Ch1 threat/72-hour chapter: wind chill, F12; A01 Ch6 navigation (casualty evacuation and sled load, F24).
- Vol 3 for medicines and doses; Vol 7 for percentage and statistical work; Vol 9 (tools) for making a trough or board.

## 19. Sources and source status

**Read as web excerpts on 2026-12-04 (not full texts; SRC items):**
- Wilderness Medical Society frostbite guideline summaries (2019 and 2024 updates, wms.org and journals.sagepub.com excerpts): water 37–39 °C, thermometer or 30-second tolerance test of an uninjured hand, about 30 minutes until soft and pliable, passive thawing if rapid sustainable rewarming is not possible.
- Wilderness Medical Society accidental hypothermia guideline summary (2019 update, wms.org excerpt, and a copy of the guideline text found by search): chemical heat packs, forced air and hot-water bottles are named as heat sources; small hand-warmer packs do not supply enough heat for core rewarming and risk burns (evidence grade 1B in the excerpt).
- StatPearls "Hypothermia" (excerpt): shivering raises metabolic heat production several-fold.
- "The specific heat of the human body is lower than previously believed" (Temperature toolbox, PMC10274559, excerpt): 3.47 kJ/kg·K was assumed; about 2.98 calculated (range 2.44–3.39).
- CSBC "1-10-1 Principle" and coldwaterbootcamp.com excerpt; National Center for Cold Water Safety "The 1-10-1 Myth" excerpt.
- NAEMSP consensus statement article bite on exertional heat stroke (excerpt): minimum cooling 0.15 °C/min; ideal immersion 0.35; practical 0.22. PMC2938313 (Gagnon 2010 excerpt): 8.8 ± 2.6 minutes to 38.6 °C rectal.

**Not read:** primary papers behind these excerpts; Health Canada or Alberta Health guidance; Red Cross or St John first-aid manuals for recovery position and splints; ILCOR/Heart and Stroke text on compression depth and rate (the values 5–6 cm and 100–120/min are from O§6.6); any anthropometric table (segment fractions REC); wood strength tables.

**Physics and arithmetic** (heat capacity, latent heat, beam bending, pendulum) are textbook and are re-derived in the script. Constants recalled: 4.186 kJ/kg·K water; 334 kJ/kg fusion; 2.43 MJ/kg evaporation; 1 clo = 0.155 m²K/W; body area 1.8 m²; g = 9.81 m/s².

## 20. Verification status and open items

| Item | Level | Open |
|---|---|---|
| Arithmetic tables 1–11 | Calculation-checked (author, 68 checks, 0 fail after 6 hand-expected values were corrected during the run) | Independent re-run (X1) |
| Bath 37–39 °C, 30 min, passive-thaw advice | Source-supported (excerpt) | Read the full guideline (X4) |
| Cooling rates, 38.5 °C stop | Source-supported (excerpt); original O§16 consistent | Full text; classic vs exertional heat stroke |
| Specific heat range | Source-supported (excerpt) | Which value to adopt |
| Foot mass, fraction frozen, bath loss, clo of wraps, metabolic outputs | Draft, UNVERIFIED (assumed) | Measurement; clinician review |
| Segment fractions and splint lengths | Draft, UNVERIFIED (recalled) | Anthropometric source; child proportions |
| Trough stiffness | Draft; E assumed | Bend test |
| Recovery-position drawing F34 | Draft schematic | Redraw by someone trained; instructor check |
| Hypothermia CPR duration | Not resolved (original [UNCERTAIN]) | Specialist source |
| All clinical content | Not specialist-reviewed | First-aid instructor, physician, wilderness medicine reviewer (domain 2 under DECISION-002) |
| No physical test | Not tested | Bath, bottle, wrap, splint and pendulum trials |

**Corrections proposed (additive, original not edited):** C-A01-CP-1 (frostbite check interval), C-A01-CP-2 (bottle value and insulation first), C-A01-CP-3 (bath volume and top-up), C-A01-CP-4 (body specific heat range), C-A01-CP-5 (heat-stroke cooling quantity); see the correction register.

Banner: **Not specialist-reviewed.** Not covered here and still to write: fracture and crush specifics by site (O§10.4–10.6), head and spine, anaphylaxis, sudden-illness guide, wounds and bites, choking panel numbers, child and infant CPR panels, medication doses (Vol 3), full CPR duration in cold cases.
