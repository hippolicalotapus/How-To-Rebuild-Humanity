# D03 Chapter 2. Fluids, oral rehydration and the clinic water supply

Volume D03, Advanced Medicine and Pharmaceutical Production. Status: complete draft, 2026-12-05. Safety class 1.

**Verification status.** No figure here was checked against a source in the writing run. Figures are carried from `development/A03/A03-ch1-20261203T200000Z-rehydration-field-chapter.md` (which says it partly matched WHO/UNICEF material read on 2026-12-03 and a script, `review/calc/A03_rehydration_calc.py`) and from `central-alberta-library/v03-c03` section 2.1. Dose and volume figures are tagged `[UNVERIFIED]` for task X18. Consult a clinician where available, especially for infants, malnourished children, pregnant women, the old, and anyone with heart or kidney disease.

---

## 1. Purpose and when to use this chapter

Diarrhoea, vomiting, fever, burns and heat all drain water and salts. Most deaths from diarrhoea are from dehydration, and most are preventable by replacing fluid by mouth. This chapter lets a clinic worker:

1. classify how dehydrated a person is from signs, without instruments;
2. mix a safe oral rehydration solution (ORS) from packets or from salt, sugar and boiled water;
3. calculate how much to give, by weight, hour by hour;
4. keep feeding and give zinc where available;
5. recognise the patient who is failing and must go to better care at once;
6. run the water, container and record side of an ORS corner so that the drink itself does not harm.

The household version is in A03 ch 4. This chapter is the clinic version: batch quantities, a monitoring chart, stock arithmetic and failure analysis.

**Scope limit.** Intravenous fluids and nasogastric tube feeding need a trained clinician and sterile product. They are not taught here and no recipe for sterile intravenous fluid is given. Making an injectable fluid at home is forbidden in this volume because contamination can kill within hours.

## 2. Warnings first

1. **Too much salt is dangerous, especially in small children.** Measure level spoons. Never use a "pinch". Never use seawater. If the drink tastes as salty as tears or more, throw it away and remake.
2. **Too much sugar worsens diarrhoea.** Do not use soda, undiluted juice, sports drinks or sweetened tea as ORS.
3. **Water must be safe.** Boil for at least one minute at a rolling boil, cover and cool, or use water treated as in A01 ch 1. Contaminated water in ORS gives a new infection to a child who is already ill.
4. **Do not stretch a printed packet into more water than the packet says.** Dilution gives too little salt; concentration gives too much.
5. **Honey is never given by mouth to a child under 12 months.** It can carry botulism spores. Use sugar.
6. **Plan C (severe dehydration) is an emergency.** Start sips of ORS while you arrange transport. Do not delay transport to prepare ORS.
7. **Swelling of the eyelids or face during ORS means too much fluid or a kidney or heart problem.** Stop ORS, give plain water and breast milk only, and seek a clinician.
8. **Profuse watery diarrhoea (a person losing a litre or more each hour, "rice water" stool) can kill an adult in hours.** Give ORS continuously and move them toward care. Isolate the patient and follow A03 ch 4 outbreak steps.
9. **Cannot swallow, unconscious, or vomiting everything:** nothing by mouth except teaspoon sips with a clinician's guidance. Position on the side.
10. **Malnourished children and infants under 6 months** use the more cautious low-sodium regimens given by clinicians. Where none is available, use the lower weight estimate and the smaller volumes, and reassess every 30 minutes.

## 3. Prerequisites and cross-references

- Safe water (A01 ch 1). Hand-washing with soap (A03 ch 1). Bleach arithmetic for the stool bucket and cleaning (A03 ch 1, section 8).
- Outbreak steps: A03 ch 4; collection C02 for pandemic and epidemic management.
- Weight by scale, or estimation (section 6).
- A person able to watch the patient continuously for four hours and to write the chart (section 11).
- Later in D03: ch 3 (zinc and salvaged drugs), ch 9 (vital signs), ch 12 (records).

## 4. How ORS works, in plain words

Diarrhoea pushes water and sodium out of the body. Glucose in the gut helps sodium and water cross the gut wall together. That coupling still works during diarrhoea, which is why a drink with the right amounts of salt and sugar can replace fluid lost, even while the patient is still passing watery stool.

Ideal contents per litre (WHO low-osmolarity formula, as carried in the source draft) `[UNVERIFIED]`:

| Ingredient | Grams per litre |
|---|---|
| Sodium chloride | 2.6 |
| Potassium chloride | 1.5 |
| Trisodium citrate dihydrate | 2.9 |
| Anhydrous glucose | 13.5 |

Giving about sodium 75 mmol/L, glucose 75 mmol/L, osmolarity about 245 mOsm/L `[UNVERIFIED]`.

The home recipe (1/2 level teaspoon salt and 6 level teaspoons sugar per litre) gives lower sodium (about 43 to 51 mmol/L depending on spoon size) and about 156 to 190 mOsm/L, calculated by script `[UNVERIFIED]`. It is a weaker, hypo-osmolar drink: acceptable as an interim measure, but packets are preferred, especially for infants and for cholera-like diarrhoea.

## 5. Materials and quantities

| Item | Standard | Resource-constrained | Last resort |
|---|---|---|---|
| ORS packet (WHO low-osmolarity) | Dissolve one packet in exactly the litre printed on it | Use packets first for infants and the severely ill | Never stretch a packet into more water |
| Salt | Plain table salt, level measure | Any clean edible salt, weighed if possible | Coarse salt: dissolve, taste for "less salty than tears" |
| Sugar | White sugar | Brown sugar; honey only over 12 months | Cooked cereal water (section 9) |
| Water | Boiled and cooled | Filtered then boiled | Cleanest available, chemically treated (A01 ch 1) |
| Container | 1 L marked bottle or jug | Any vessel calibrated to 1 L | Count cups of known size |
| Spoons | Measuring spoons | A teaspoon calibrated by weighing | Marked stick method (below) |
| Cup, teaspoon, small syringe (no needle) | Clean, scalded | Same | Same |
| Chart and pencil | Printed chart | Ruled paper | Notches on a board |

### 5.1 The 1 litre marked bottle
1. Take a cup or jug of known volume (a printed bottle or a purchased 250 mL measure).
2. Fill it with water, pour into your unmarked vessel, repeat to a total of 1 L (for example four times 250 mL).
3. Scratch or tie a string at the water line. Check once; repeat error should be under 5 percent (50 mL) `[UNVERIFIED]`.
4. Tie a card to the neck: "1 L ORS: sugar 6, salt 1/2, level".

### 5.2 Calibrating spoons
A level teaspoon is nominally 5 mL, but real spoons vary. A level teaspoon of table salt is about 5 to 6 g and of white sugar about 4 to 5 g `[UNVERIFIED for your spoon]`. If you have a scale, weigh a level spoon of each and write the mass on the clinic card. Sodium changes by about 9 mmol/L per 0.5 g of salt error in a litre `[UNVERIFIED]`, which stays tolerable, but a heaped spoon can double the salt.

No scale: level the spoon with a straight knife blade; never heap. For salt, fill a spoon level and press a stick into it to notch the depth, so the same spoon is repeated.

### 5.3 Taste test
A correct mix tastes less salty than tears and slightly sweet. This is a check, not a measure. If you can taste salt like seawater, discard.

## 6. Classify the patient

First check weight. If not weighed, estimate for ages 1 to 10 years: weight (kg) is about 2 x (age in years + 4). For a malnourished child use a lower number `[UNVERIFIED rule of thumb]`. The older Central Alberta text writes the same rule as 2 x age + 8; the two forms are algebraically identical `[UNVERIFIED: rule from memory in the sources]`. If a child looks small for age, round down.

### 6.1 Signs (print-friendly card) `[UNVERIFIED: check against the current WHO text]`

| Sign | No dehydration | Some dehydration (Plan B) | Severe (Plan C) |
|---|---|---|---|
| General condition | Well, alert | Restless or irritable | Lethargic, floppy, or unconscious |
| Eyes | Normal | Sunken | Very sunken |
| Thirst | Drinks normally | Drinks eagerly, thirsty | Drinks poorly or cannot drink |
| Skin pinch (goes back) | Immediately | Slowly (under 2 seconds) | Very slowly (over 2 seconds) |

Two or more signs in a column set the plan. Also note: baby's soft spot sunken, no tears, dry mouth, no urine for 6 to 8 hours, fast breathing.

### 6.2 Red flags needing a clinician at once
Blood in stool; fever above 39 C in a child under 3 months; stool or vomit green or like coffee grounds; persistent vomiting of everything; swollen belly; seizure; diarrhoea beyond 7 days (2 days in an infant under 6 months); no urine for 8 hours; confusion; severe malnutrition; known heart or kidney disease; pregnancy `[UNVERIFIED: thresholds]`.

## 7. Making ORS

### 7.1 One litre of home ORS
1. Wash hands 20 seconds with soap. Rinse the container with boiled water.
2. Pour 1 L of boiled, cooled water into the marked bottle.
3. Add 6 level teaspoons (about 25 to 30 g) sugar and 1/2 level teaspoon (about 2.5 to 3 g) salt `[UNVERIFIED]`.
4. Cap and shake until dissolved.
5. Taste: less salty than tears.
6. Label date and time. Cover. Use within 24 hours; in hot weather within 12 hours; discard the rest `[UNVERIFIED]`.

### 7.2 Packets
Dissolve one packet in the exact litre named on the packet. Check the expiry date. Packets keep for years if dry; once mixed, same 24-hour rule.

### 7.3 Table 1. Batch quantities for a clinic `[UNVERIFIED: scaled from the single-litre recipe]`

| Litres | Level tsp sugar | Level tsp salt |
|---|---|---|
| 1 | 6 | 1/2 |
| 2 | 12 | 1 |
| 5 | 30 | 2 1/2 |
| 10 | 60 | 5 |
| 20 | 120 | 10 |

Rule: do not make more than one day's use. A bucket of ORS sitting in a warm room is a bucket of bacteria. For large batches, weigh instead of counting spoons.

## 8. Plans A, B and C

### 8.1 Plan A: prevent dehydration (no signs)
After each loose stool give ORS or clean fluid: under 2 years, 50 to 100 mL; 2 to 10 years, 100 to 200 mL; older children and adults as much as they want `[UNVERIFIED]`. Continue food and breast milk. Recheck in 24 hours or sooner if worse.

### 8.2 Plan B: some dehydration
Give 75 mL of ORS per kg body weight over 4 hours `[UNVERIFIED]`.
- Total (mL) = 75 x weight (kg). Per hour = total / 4.
- Worked example: child 8 kg: 75 x 8 = 600 mL; 600 / 4 = 150 mL per hour; 150 / 4 is about 38 mL every 15 minutes, about 2 1/2 teaspoons every 5 minutes.
- Give by teaspoon or small cup, slowly. A baby is given with a spoon or a clean syringe without needle, never a feeding bottle.
- Reassess every hour using section 6. If improving, move to Plan A. If worse, treat as Plan C.
- Add extra ORS for each stool or vomit after the first hour: about 50 to 100 mL under 2 years, 100 to 200 mL from 2 to 10 years `[UNVERIFIED]`.

Table 2: Plan B quantity by weight `[UNVERIFIED: computed by the earlier script, not re-run]`

| Weight kg | Total mL in 4 h | mL per hour | mL per 15 min |
|---|---|---|---|
| 4 | 300 | 75 | 19 |
| 6 | 450 | 112 | 28 |
| 8 | 600 | 150 | 38 |
| 10 | 750 | 188 | 47 |
| 12 | 900 | 225 | 56 |
| 15 | 1125 | 281 | 70 |
| 20 | 1500 | 375 | 94 |
| 30 | 2250 | 562 | 141 |
| 40 | 3000 | 750 | 188 |
| 50 | 3750 | 938 | 234 |
| 60 | 4500 | 1125 | 281 |
| 70 | 5250 | 1312 | 328 |

Large adults will not manage the full totals if vomiting. Give what is tolerated and keep going; never force. For a large adult the target is guided by thirst, urine and signs.

### 8.3 Plan C: severe dehydration (emergency)
Needs intravenous fluid and skilled care. Move the patient toward the best available care at once. While waiting or travelling: if the patient can swallow, give ORS by spoon or sip, 20 to 30 mL every few minutes `[UNVERIFIED]`; keep warm; lay on the side; if unconscious or unable to swallow, give nothing by mouth. Intravenous or nasogastric fluid at home is not covered here and needs training. If no care exists within hours, continue sips for as long as the patient can swallow, and record every dose.

## 9. Cereal-based ORS (when packets and sugar are short)

Cook 50 g of rice (about 1/4 cup raw) in 1 L of water until very soft; mash; add 1/2 level teaspoon salt per litre; cool and strain. Use within 12 hours; starch drinks spoil quickly. The exact weights are a proposed practical recipe, not a verified formulation `[UNVERIFIED]`. Cereal ORS is widely described as an acceptable home fluid when packets are unavailable, but evidence for the exact salt level in home preparations is weaker than for packets.

Other acceptable fluids when ORS is not available and the patient is not severely dehydrated: breast milk, soup with a little salt, rice water, yoghurt drink without sugar. Avoid sweet drinks, caffeinated drinks and alcohol.

## 10. Feeding, zinc and breastfeeding

- Continue breastfeeding throughout. Offer ORS between feeds.
- Offer small frequent meals of soft familiar food (rice, porridge, potato, banana) as soon as the patient will take them. Do not starve a sick child. Do not withhold food for more than 4 hours `[UNVERIFIED]`.
- Zinc, if available: 20 mg per day for 10 to 14 days for children over 6 months; 10 mg per day under 6 months `[UNVERIFIED]`. It shortens the illness. Do not exceed these without a clinician.
- Antibiotics do not treat most watery diarrhoea. For blood in stool or suspected cholera, follow ch 3 and A03 ch 6 for salvaged drug options and dosing, and consult a clinician where available.
- Avoid anti-diarrhoea drugs in children; they can hide fluid loss.

## 11. Monitoring chart (print and copy)

For each patient on Plan B or C, a chart with these columns: date | time | weight (if re-weighed) | signs (general, eyes, thirst, skin) | ORS given in this period (mL) | cumulative mL | stool count | vomit count | urine passed (yes/no/volume) | notes | initials.

Pass criteria: urine passed within 6 hours and signs improving. Fail: any sign moving toward Plan C, no urine at 8 hours, new swelling, new blood in stool, or convulsion. Failure triggers section 8.3 and the transfer decision.

## 12. Maintenance fluid and fluid arithmetic for a sick patient who is not diarrhoeal

Daily maintenance (the Holliday-Segar rule, as carried in the source draft) `[UNVERIFIED]`: 100 mL per kg for the first 10 kg; plus 50 mL per kg for the next 10 kg; plus 20 mL per kg above 20 kg. Example: 15 kg is 1000 + 250 = 1250 mL per day. Fever raises the need, about 10 percent per degree above 37 C is a common rule `[UNVERIFIED]`. These are for planning drinking volumes, not for intravenous prescriptions.

Adults with fever, heat or hard work: extra 0.5 to 1 L per day above ordinary intake as a planning figure `[UNVERIFIED]`.

## 13. Clinic stock and water arithmetic

- **Packet stock.** A clinic keeps at least 20 packets per 10 people served `[UNVERIFIED: proposed stock level, not from a source]`. Check expiry each month; rotate old stock to the front.
- **Sugar and salt stock.** One litre of home ORS uses about 30 g sugar and 3 g salt `[UNVERIFIED]`. A treated day for ten children at Plan B (average 10 kg, 750 mL each) is 7.5 L: about 225 g sugar and 22 g salt.
- **Water.** Each litre of ORS needs a litre of boiled water, plus fuel (A04 and A05). Plan the daily boiled-water supply before an outbreak.
- **Containers.** Use jugs that can be scalded. Do not use jerry cans that held fuel or chemicals.

## 14. Failure modes and troubleshooting

| Failure | Cause | Effect | Prevention |
|---|---|---|---|
| Mix too salty | Heaped spoon | Salt overload, vomiting | Level measure, taste test |
| Mix too sweet | Extra sugar, juice | Worsens diarrhoea | Level measure; no sodas or juice |
| Contaminated water | Not boiled | New infection | Boil at least 1 minute |
| Old solution | Over 24 h | Bacterial growth | Label time; discard |
| Giving too fast | Large gulps | Vomiting | Spoon feed |
| Cereal drink spoiled | Warm storage | Infection | Use within 12 h |
| Packet over-diluted | Misreading volume | Too little salt | Use the marked litre |
| Plan chosen from one sign | Mistaken reading | Under-treatment | Two or more signs rule |

| Symptom | Likely cause | Action |
|---|---|---|
| Vomits every dose | Too fast or too large | Rest 10 minutes, then 1 teaspoon every 1 to 2 minutes |
| Refuses drink | Too salty or too sweet | Discard, remake with level measures |
| Swollen eyelids | Excess fluid or kidney or heart issue | Stop ORS; plain water and breast milk; seek care |
| No urine at 6 to 8 h | Dehydrated | Continue Plan B; escalate |
| Diarrhoea past 7 days (2 days in an infant) | Persistent infection | Escalate to a clinician |
| Seizure | Severe salt imbalance or fever | Lay on side; protect; move to care |
| Blood in stool | Dysentery | Escalate; see ch 3 and A03 ch 6 |

## 15. Variants

- **Standard:** packets, scale, charts.
- **Resource-constrained:** home recipe, calibrated spoons, age-based weight estimate, paper chart.
- **Emergency:** no spoons: use a bottle cap calibrated against water (count teaspoons of water it holds), no scale: estimate by age and use the lower number, no clean water: do not give ORS to an infant until the water has been boiled or treated; accept the lower sodium and watch.

## 16. Worked example: a day in a clinic

A mother brings a child of 4 years, estimated 16 kg (2 x (4 + 4)), irritable, sunken eyes, drinking eagerly, skin pinch slow but under 2 seconds. Two signs in the "some dehydration" column: Plan B.
1. Total = 75 x 16 = 1200 mL over 4 hours `[UNVERIFIED]`. Per hour = 300 mL. Per 15 minutes = 75 mL, about 15 teaspoons.
2. Mix 1.5 L ORS: 9 level teaspoons sugar and 3/4 level teaspoon salt in 1.5 L boiled water.
3. Give 75 mL every 15 minutes by cup, slowly. After each loose stool add 100 mL.
4. At 4 hours: urine passed, eyes less sunken, playing. Move to Plan A. Give zinc 20 mg daily for 10 days if available. Continue feeding.
5. Chart each step. Teach the mother the 1 L mix and the danger signs. Ask her to return the next day.

## 17. Quick-reference card

| Item | Value `[UNVERIFIED]` |
|---|---|
| 1 L home ORS | 6 level tsp sugar, 1/2 level tsp salt, 1 L boiled water |
| Plan A | 50 to 100 mL (under 2 y); 100 to 200 mL (2 to 10 y); adults as wanted, after each stool |
| Plan B | 75 mL per kg over 4 h; reassess hourly |
| Plan C | Emergency; sips and move |
| Use-by | 24 h (12 h in hot weather or cereal) |
| Zinc | 20 mg a day for 10 to 14 days (10 mg under 6 months) |
| Honey | Never under 12 months |
| Stop ORS if | swollen eyelids |

## 18. Figure list (for the illustrator)

- F-D03-04 ORS mixing card: bottle, 1 L mark, six sugar spoons, half a salt spoon, taste warning.
- F-D03-10 skin pinch and sunken eye illustrations.
- F-D03-11 monitoring chart form.
- F-D03-12 Plan B volume nomogram (weight to mL per 15 minutes).

## 19. Sources and verification notes

- `development/A03/A03-ch1-20261203T200000Z-rehydration-field-chapter.md`: all Plan A and B quantities, batch tables, WHO composition, classification card, cereal ORS. Its sources: WHO/UNICEF reduced-osmolarity ORS adopted 2003 with Na 75, glucose 75, osmolarity 245 (stated as read on 2026-12-03 by the earlier author; not re-opened here). Gram composition from the WHO monograph by memory, cross-checked by calculation at about 244 mOsm/L.
- `central-alberta-library/v03-c03-herbal-medicine.md` section 2.1 and `v03-c03-herbal-medicine-pass2-addendum.md` for the original home recipe.
- Not verified this run: classification table against the current WHO text; Plan A volumes; the 75 mL/kg figure; weight estimation rules; cereal recipe weights; stock levels; zinc doses; the red-flag thresholds; all chart pass or fail limits.
- Clinician review of all dose bands is needed before any print run.
