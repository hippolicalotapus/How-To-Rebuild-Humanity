# C02 Chapter 5: Hands, water, food and surfaces: closing the gut and contact routes

Volume C02 Chapter 5: Hands, water, food and surfaces. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist.

No procedure here has been tried by the writer. The arithmetic was re-run in code (`review/calc/C02_ch2_hygiene_calc.py`, output identical to the stored output, section 20). No new web lookup was made for this chapter; facts come from lines already in `registers/SOURCE-CACHE.md` (section 19). Every number not read from a source is marked `[UNVERIFIED]`. The hand-washing times, the sanitiser rule, the boiling times, the cooking temperatures, the laundry figures and the 30 m latrine distance were read in cached source lines; the station counts, hole sizes, fuel and soap budgets are the writer's own arithmetic on assumed inputs.

## Purpose and when to use this chapter

Use this chapter when an illness may be travelling **from one person's body to another person's mouth** by hands, water, food, cups, cloths, toilets or surfaces. Typical signs are loose stools, vomiting, and cases that appear in people who share a kitchen, a water point or a latrine rather than a bed. It covers:

1. How much of the spread a barrier can close, and how to check that it did.
2. Where to put hand-washing stations, how many, and how to build one from a bucket.
3. Soap and water budgets.
4. Making drinking water safe by boiling or bleach, storing it and serving it.
5. Food: cooking, keeping, serving.
6. Surfaces, dishes, laundry and cleaning.
7. The sick person's waste.
8. What to do when soap, fuel, buckets or bleach are gone.

**Which illnesses this works against.** Hands, water and food carry gut illnesses (loose stool, vomiting) and some contact and skin illnesses well. They carry illnesses spread mostly by breath less well, though hands still pass those too. If the sick have fever and cough and few have loose stools, this chapter is only half your defence: use C02 ch 6 (breath and ventilation) beside it. Do not promise more than the route allows.

A **barrier** is anything that blocks one link in the chain of spread: a washed hand, a boiled cup of water, a covered pot. The **dirty side** of a toilet or sick room is where stool, vomit and used cloths are; the **clean side** is where food and drinking water are handled. A **station** is one place to wash hands.

This chapter stands alone and may be used first. Chapters 4 (detection) and 7 (isolation) will help you decide who is sick; you do not need them to build a station today.

If a doctor, nurse, water engineer, public-health worker or an official sheet can be reached, take their figures in place of every `[UNVERIFIED]` figure here.

## 1. Safety warnings first

1. **Bleach burns skin, eyes and lungs, and gives off a poison gas if mixed.** Never mix bleach with ammonia, urine, vinegar, any acid, or any other cleaner. Mix and use it outdoors or by an open window, wearing gloves and eye protection. Add bleach to water, not water to bleach. Splash in the eye: rinse with clean water for at least 15 minutes and keep rinsing on the way to help (A03 ch 1 section 2). Strengths and the mixing table are in A03 ch 1 section 8; this chapter does not replace them.
2. **Boiling water scalds.** Keep children out of the cooking area, put the pot where it cannot be knocked, and lift with a cloth. A scald is an open wound and a way in for infection (A01 ch 7 and ch 8).
3. **Fuel fire and carbon monoxide.** Cook and boil outdoors or under a roof with open sides. No stove, charcoal or brazier in a closed room (A01 ch 6, A05 ch 5).
4. **Do not drink bleach water that smells strongly of chlorine, and never use bleach on skin at strong strength.** The hand-dip strength is for dipping at a sick-room door, not for ordinary washing; it dries and cracks skin, and cracked skin is a route in.
5. **Caustic lye, ash lye and strong cleaners are poisons and burns.** Never put lye or strong ash-water on hands, in food or in drinking water.
6. **Do not let clear water fool you.** Clear, odourless water can be unsafe. Treat every drinking source as unsafe during a gut outbreak until boiled or bleached.
7. **Do not wash hands, cloths, pots or the sick person's things in or near a drinking-water source.** Wash 30 m or more away, downhill (section 7).
8. **A well person who sits with the sick should not also cook or fetch water in the same shift.** The people who clean up after the sick must not prepare food (section 11).
9. **Do not skip drinking for fear of the water.** A person with diarrhoea or vomiting who gets too little fluid can die in a day or two. If you cannot make the water safe, give the best available water with the oral rehydration drink (A03 ch 4) rather than none.

## 2. Prerequisites and cross-references

- A03 ch 1 (hygiene, hand-washing, disinfectants and the bleach formula, sections 8 and 9) for hand-rub, bleach strengths and burn warnings. A01 ch 3 (safe water and emergency sanitation) for water treatment methods beyond boiling and bleach. A03 ch 5 (sanitation) for latrine and pit design. A03 ch 4 for rehydration, A01 ch 2 for finding and protecting a source, A01 ch 5 and ch 6 for fires and stoves.
- A02 (Vol 2) ch 3 for food preservation.
- C02 ch 2 gives short first-day rules; this chapter is the full version. C02 ch 3 supplies R and the 1 minus 1 over R threshold used in section 5. C02 ch 7 covers the sick-room door and protective clothing; C02 ch 8 covers nursing and rehydration; C02 ch 9 covers rotas when carers are ill; C02 ch 11 covers the dead.
- A07 ch 9 (germs and breaking the chain) for the idea behind it all; A08 ch 1 for naming keepers and ch 4 for stores.
- Tools: a bucket or jug with a lid, a nail or drill, a measuring cup or medicine measure, string, a cloth bag, a clock or a way to count seconds.

## 3. Triggers and warning signs

**Start the full set of barriers (sections 6 to 12) today if any one of these is true:**

| Sign | What it suggests |
|---|---|
| Two or more people in different beds with loose stools or vomiting within 3 days | Gut spread; a shared kitchen, water or toilet is the likely link |
| Loose stool is defined as 3 or more loose stools in a day (WHO diarrhoeal disease fact sheet, read 2026-12-05) | Use this to decide who is a case |
| Cases cluster by shared water point, shared food or shared toilet | Water, food or hands |
| A carer of the sick is ill after nursing them | Hands, cloths or waste |
| A child, a cook or a water carrier is ill | Higher spread risk; act at once |
| Fever and cough with few gut signs | Breath route first (C02 ch 6); keep this chapter running beside it |

**Danger signs in a person with loose stool or vomiting** (from the WHO dehydration scale, read 2026-12-05): very sleepy or hard to wake; sunken eyes; cannot drink or drinks very poorly; skin pinched on the belly goes back very slowly (2 seconds or more). Two or more of these: **severe dehydration, a life-threatening emergency**. Give small sips of the rehydration drink continually on the way to the best help you have (A03 ch 4, C02 ch 8). Restless or irritable, sunken eyes, and drinking eagerly is **some dehydration**: start rehydration at once.

**Check that the barriers work.** Log new cases daily (C02 ch 4). If new cases per day have not fallen after 2 to 3 weeks `[UNVERIFIED]`, a route is still open: go to section 17.

## 4. The first-day set (do this if you do nothing else)

1. **A station at each toilet, at the kitchen door, at the sick-room door and where people eat.** A bucket with a tap-hole and a bar of soap is enough (section 7).
2. **Boil all drinking water** (rolling boil, section 8), or treat with bleach (A03 ch 1, A01 ch 3). Store it covered, with a small outlet or a long ladle. Pour; never dip a cup.
3. **One latrine or bucket for the sick**, away from the water source, with ash or soil to cover; those who empty it do not cook (section 11).
4. **Cook food through, eat it hot, keep raw and cooked apart** (section 9).
5. **Wash soiled cloths separately**, in hot water or the bleach soak (section 10).
6. **Name a station keeper for each site** and start the daily log (section 12).
7. **Teach the moments** (section 6): after the toilet, after cleaning a child, before cooking, before eating or feeding, and before and after touching the sick.

## 5. How much of the spread can a barrier close?

Think of the spread route as a pipe. A barrier shuts part of it. Let **c** be the share of people who use the barrier properly at the moments that matter, and **e** the share of spread along that route it stops when used. Then:

**R after the barrier = R × (1 − c × e).** Spread falls below the threshold (C02 ch 3) when **c × e is more than 1 − 1 ÷ R.**

| R before | c × e needed |
|---|---|
| 1.2 | 0.17 |
| 1.5 | 0.33 |
| 2 | 0.50 |
| 3 | 0.67 |

R after a hand barrier, by coverage and effect (calc section A):

| R | c 0.9, e 0.3 | c 0.9, e 0.5 | c 0.7, e 0.3 | c 0.5, e 0.3 |
|---|---|---|---|---|
| 1.5 | 1.09 | 0.83 | 1.19 | 1.27 |
| 2 | 1.46 | 1.10 | 1.58 | 1.70 |
| 3 | 2.19 | 1.65 | 2.37 | 2.55 |

**Worked example.** A gut illness has R = 1.5. Soap hand-washing is taken to stop e = 0.3 of spread. The D2 draft cites a Cochrane review of hand-washing promotion in low- and middle-income communities that found about one quarter fewer diarrhoea episodes (rate ratio 0.71, 95 percent range 0.62 to 0.81); that figure was seen only in a search excerpt in the earlier draft and is `[UNVERIFIED]` in this run, and it applies to diarrhoea only. With 90 percent coverage, R after = 1.5 × (1 − 0.27) = 1.095. Hand-washing alone does not stop the outbreak. Adding safe drinking water with e = 0.5 on the water route `[UNVERIFIED, assumed]` gives (1 − 0.27) × (1 − 0.45) = 0.40, so R after = 0.60 if the two barriers act independently `[UNVERIFIED]`. Routes overlap, so this is a planning direction, not a forecast.

**What this teaches.** (1) A perfect station nobody uses closes nothing: coverage is half the sum. (2) One barrier is rarely enough; stack hands, water, food, waste and surfaces. (3) Check with your case log, not with how tidy the station looks.

## 6. Hands: when, how, and what to use

### 6.1 The moments

Wash:
- after the toilet, after cleaning a child, after handling the sick person's waste, cloths, bedding or vomit;
- before cooking or touching food, before eating, before feeding a child or a sick person;
- before and after nursing a sick person, and after touching the dead (C02 ch 11);
- when hands are visibly dirty.

### 6.2 Soap and water: the method

Wet the hands, soap them, rub palms, backs, between the fingers, thumbs and under the nails, rinse, and dry on a clean cloth used by one person or air-dry. **The whole wash should take 40 to 60 seconds** (WHO hand-hygiene brochure, read 2026-12-05). Soap and water, not rub, are the choice when hands are visibly dirty or soiled with blood or body fluids, after the toilet, and when germs that form hardy spores are suspected (same source).

### 6.3 Alcohol hand-rub

Use only the strength in A03 ch 1 section 9. Rub a palmful into all parts of the hands for **20 to 30 seconds** until dry (WHO brochure); the CDC hand-sanitiser page (read 2026-12-05) says at least 60 percent alcohol, about 20 seconds, not on visibly dirty or greasy hands, and that soap and water work better against norovirus, Cryptosporidium and C. difficile. **Hand-rub does not replace soap after the toilet or with soiled hands.** Drinking spirits of 40 percent are below the effective range (A03 ch 1 section 9).

### 6.4 Bleach on hands

A weak bleach dip (0.05 percent) was used for hands at some Ebola response sites, but the CDC page (read 2026-12-05) says chlorine is not for routine hand hygiene because it damages skin. Use it only at the sick-room door if A03 ch 1 or ch 7 tells you to. Do not use strong bleach on skin at all.

### 6.5 If there is no soap

See section 15. Short answer: running water for 40 to 60 seconds with a good scrub is still worth doing; ash and sand are a last resort and their benefit is uncertain.

## 7. Stations: where, how many, and how to build one

### 7.1 Where

Put a station:
1. at every toilet, outside the door, so that nobody can leave without passing it;
2. at the kitchen, before the food area;
3. at the sick-room door and at the carers' clean side (C02 ch 7);
4. where people eat or queue for food;
5. at the water point, if people touch the outlet.

Make the station impossible to miss: a path, a rope, a sign for children, a person at the door at mealtimes at first.

### 7.2 How many (queue count)

Number of stations = N × f × s ÷ (W × 60 × u). N is the people, f the share washing in the window, s the seconds each takes, W the window in minutes, u how full you let each station be (1.0 means no slack; 0.7 keeps queues short). With f = 0.8, s = 45 seconds, W = 20 minutes (all `[UNVERIFIED]` assumptions; calc section B):

| People | u = 1.0 | u = 0.7 |
|---|---|---|
| 100 | 3 | 5 |
| 300 | 9 | 13 |
| 1,000 | 30 | 43 |

**Worked example, N = 300:** 300 × 0.8 × 45 = 10,800 station-seconds. One station gives 1,200 seconds in 20 minutes, 840 at u = 0.7. 10,800 ÷ 840 = 12.86, so 13. Two meal sittings halve the number. Put stations where people already queue, so coverage stays high.

### 7.3 Build the bucket station (Figure C02-F02)

**Materials:** a lidded bucket or jug of about 15 litres; a nail, drill or hot spike; a wooden peg or cork; two posts and a shelf; soap in a cloth bag on a string; stones and gravel; a spare bucket and peg.

**Steps:**
1. Choose the hole size from table 7.4. **Start with 3 mm.**
2. Mark the hole **30 mm above the inside floor** of the bucket, on the side wall.
3. Make the hole: drill, or push a nail heated in a fire through, then widen by a rolled strip of hard wood. Smooth the inner edge. Check the size against a drill bit, a wire or a nail of known diameter.
4. Fix the shelf so the hole is about **930 mm above the ground**, so hands under the stream are at about 830 mm. Pour no water yet.
5. Dig a pit **300 mm square and 300 mm deep** under the stream, fill with stones, and keep it **30 m or more from any drinking source** and not upslope of a well. The 30 m is the minimum toilet-to-source distance in the Global WASH Cluster quality standards (FSM TWiG 2021, read 2026-12-05); it does not apply if the pit is fully lined with no overflow, and the distance should be greater in fissured rock or limestone. Pit sizing is `[UNVERIFIED]`.
6. Fill with clean water, put the lid on, put the peg in the hole.
7. Hang the soap on a string so it dries. Hang a cloth or leave a drying line; **one cloth per person or air-dry**.
8. Test the flow (section 7.5).

**Tipping jug (no drilling).** A jug hung by its handle from a crossbar and tilted by a foot rope pulls water through a short spout. Mark on the frame the tilt that gives a 10-second stream. Use it only if you have no bucket or no way to make a hole.

**Substitutes.** No bucket: a clay pot, a gourd, a large bottle with a hole in the side or a hollowed log. No drill: a heated nail or hard-wood spike. No posts: hang the container from a beam or branch.

### 7.4 The size of the hole (orifice arithmetic)

Flow from a sharp round hole: Q = 0.6 × (π d² ÷ 4) × √(2 × 9.81 × h), with the 0.6 an **assumed** discharge coefficient for a hand-made hole `[UNVERIFIED]`. Q in millilitres per second:

| Hole d | h = 100 mm | h = 150 mm | h = 200 mm |
|---|---|---|---|
| 2 mm | 2.6 | 3.2 | 3.7 |
| 3 mm | 5.9 | 7.3 | 8.4 |
| 4 mm | 10.6 | 12.9 | 14.9 |

h is the depth of water above the hole. **Worked example, 3 mm, h = 150 mm:** A = π × 0.0015² = 7.07 × 10⁻⁶ m². √(2 × 9.81 × 0.15) = 1.716 m/s. Q = 0.6 × 7.07 × 10⁻⁶ × 1.716 = 7.3 mL/s. A 10 second rinse uses about **73 mL**; 15 seconds about **109 mL**. Flow falls as the bucket empties; the last third is slow.

**Emptying time** (15-litre bucket, 0.26 m across, water 0.27 m above the hole): 3 mm hole, from full to 50 mm head takes about 28 minutes of continuous flow (start 9.8 mL/s); 4 mm takes about 16 minutes. The peg stops flow between users, so a bucket usually lasts a day or more. **Check the real flow with the measuring cup and a 10-second count.** The target is about 7 mL/s (4 to 10 mL/s is acceptable); widen the hole a little or plug it and re-drill if the real flow differs. Your hole will not match the table exactly.

**Counting 10 seconds without a clock:** count "one, two, three" at about a second a count, or swing a 1 m string pendulum, which takes about 2.0 seconds per full swing (standard physics, 2π√(L ÷ g)).

### 7.5 Daily keeper checklist

- [ ] Water level above the hole; refill to the mark.
- [ ] Peg in; hole flow 7 mL/s in a 10-second cup test (4 to 10 acceptable).
- [ ] Soap in the net; dry; spare bar in store.
- [ ] Pit not overflowing; no standing water.
- [ ] Drying cloth clean or line free.
- [ ] Tally of uses (marks on a board) and a note of any problem.
- [ ] Log initials, time.

Weekly: scrub the bucket and shelf with soapy water, then 0.1 percent bleach (A03 ch 1 section 8), rinse. Check the hole has not enlarged (flow above about 14 mL/s at 3 mm means it has). Monthly: posts, shelf, spare bucket, peg, nail, string.

### 7.6 Soap and water budget (N = 300)

Soap per day = N × washes × grams per wash; water per day = N × washes × litres per wash (calc section F; all inputs `[UNVERIFIED]` assumptions):

| Washes a day | Soap per wash | Water per wash | Soap per day | Soap per 30 days | Water per day |
|---|---|---|---|---|---|
| 4 | 0.5 g | 0.10 L | 0.60 kg | 18 kg | 120 L |
| 6 | 1.0 g | 0.15 L | 1.80 kg | 54 kg | 270 L |
| 8 | 1.0 g | 0.15 L | 2.40 kg | 72 kg | 360 L |

The D2 draft, from a search excerpt of the older Sphere Handbook (2004), gives 250 g of bathing soap and 200 g of laundry soap per person per month (`[UNVERIFIED]` here; the 2018 edition was not opened): for 300 people that is 75 kg and 60 kg a month. Hand-washing alone at 6 to 8 washes a day (54 to 72 kg) can use nearly all the bathing soap. **If soap is short, order of priority: (1) after the toilet and before food; (2) nursing the sick; (3) other washing; (4) bathing and laundry.** Sick-room carers: 6 carers × 12 hand-cleans × 0.15 L = 10.8 L a day, plus laundry and cleaning water.

**Water per person for all uses.** The Sphere standard summary (read 2026-12-05) gives at least 15 litres per person per day, up to 20 in extreme climate or high medical or cooking need, within 500 m, 30 minutes or less waiting and filling, and no more than 250 people per tap or hand pump. These are for planning; in a crisis set drinking and cooking first (3 L per person per day is the planning figure used here, `[UNVERIFIED]`), then hand-washing, then the rest.

## 8. Water: make it safe, store it safe, serve it safe

### 8.1 Decision table

| Situation | Do this |
|---|---|
| You have fuel and a pot | Boil (8.2) |
| Short of fuel, or large volumes | Boil drinking and mouth-contact water; bleach the rest (A03 ch 1, A01 ch 3) |
| No fuel, bleach available | Bleach (8.3) |
| Cloudy water | Let settle, filter through clean cloth, then boil or bleach |
| Nothing to treat with | Take water upstream of all people and animals, filter, settle; admit it is unsafe; treat as soon as possible; give rehydration drink regardless (A03 ch 4) |
| Radiation fall-out is also a risk | Boiling does not remove radioactive material (CDC, read 2026-12-05); see the relevant volume |

### 8.2 Boiling

**Rolling boil: bubbles breaking steadily across the surface. Count the time from when the full rolling boil starts, not when the pot is first warm.**

- **1 minute** at or below 1,000 m above sea level; **3 minutes above 1,000 m.** The EPA page (read 2026-12-04) and the CDC page (read 2026-12-04) give 1 minute, and 3 minutes above a stated height. The EPA page prints that height as "5,000 feet (1,000 meters)" but 5,000 ft is about 1,524 m (task T6 check, `registers/SOURCE-CACHE.md`); CDC prints 6,500 ft (about 1,981 m). **This chapter uses the stricter rule: 3 minutes above 1,000 m.** Extra boiling does not harm.
- Boiling point drops with height (standard atmosphere, calc section D): 0 m 100.0 C; 500 m 98.3 C; 800 m 97.3 C; 1,000 m 96.7 C; 1,500 m 95.0 C; 2,000 m 93.4 C; 3,000 m 90.0 C.
- Put the time on a card by the pot. Boiling stopped early to save fuel is a common failure.
- Let it cool covered; do not stir with a hand.

**Fuel per litre** (assumed inputs, `[UNVERIFIED]`): heating plus 5 percent lost as steam, from 5 C to the boiling point at 800 m (97.3 C): 4.186 × 92.3 = 386 kJ plus 0.05 × 2,257 = 113 kJ, or **499 kJ per litre.** Wood at 15 MJ per kg (the D2 draft noted this runs about 3 to 5 percent low for 20 percent moisture wood) gives 333 g of wood per litre at 10 percent open-fire efficiency (666 g at 5 percent; 133 g at an unmeasured 25 percent improved stove). For a community of 300 at 3 L a day (900 L): about **300 kg of wood a day** at 10 percent, **120 kg** at 25 percent. This is why you cannot boil every litre for a large group: **boil drinking, cooking and baby-feeding water; bleach the rest.** Treat fuel as a ledger item (A01 ch 5, ch 9).

### 8.3 Bleach for water

Use the amounts from A03 ch 1 and A01 ch 3 for your bleach strength; do not guess. For checking: the EPA page gives 2 drops per litre of 6 or 8.25 percent bleach (8 drops of 6 percent per gallon), and the CDC page gives 2 drops, about 0.1 mL, of 5 to 9 percent bleach per litre; both say **double for cloudy, coloured or very cold water, stand 30 minutes, and if there is no slight chlorine smell repeat and wait 15 minutes** (both read 2026-12-04). Filter cloudy water through cloth first. **Never use scented, colour-safe or added-cleaner bleach for water**; use regular unscented bleach of 5 to 9 % only, and not one whose percentage is not stated (CDC, read 2026-12-05). Iodine and chlorine tablets do not kill Cryptosporidium; chlorine dioxide does if used as directed (CDC, read 2026-12-04). Do not use iodine in pregnancy, thyroid disease or iodine sensitivity, or for more than a few weeks (same source).

### 8.4 Storing and serving

- **Covered container with a small outlet (a tap or peg-hole) or a long-handled ladle used only for that container.** Never dip cups, hands or jugs.
- Keep it off the ground, in shade, away from animals, and away from the sick area.
- Boil or bleach again if it has stood more than a day in warm weather `[UNVERIFIED]`.
- Wash the container weekly with soap and 0.1 percent bleach, and rinse (A03 ch 1 section 8).
- Mark "safe" and "unsafe" containers with different colours or cloth bands.
- Children and visitors drink from the safe container only.

### 8.5 Protecting the source

Fence the source. No washing, no animals, no latrine within 30 m `[UNVERIFIED planning figure; see 7.3 for its sourcing]` and none upslope. Draw water upstream of any use. Wells: A01 ch 2 and A06 ch 4; to disinfect a contaminated well, the CDC well page (read 2026-12-04) gives about 2 L of 5 to 9 percent bleach per 1,000 L of well water for more than 100 mg/L chlorine, mixed in 12 to 19 L of water, left at least 12 hours; boil water until tested.

## 9. Food

1. **Cook through; eat hot; eat soon.** Health Canada safe internal temperatures (read 2026-12-04): ground meat 71 C; poultry pieces and ground poultry 74 C; whole poultry 82 C; egg dishes 74 C; fish 70 C; shellfish 74 C; leftovers 74 C; all game meat 74 C (game birds, whole, 82 C). Without a thermometer: cook until juices run clear and the middle is steaming hot `[UNVERIFIED]`.
2. **Keep raw and cooked apart:** separate boards, knives and cloths, or wash with soap and hot water between. Never put cooked food back on the plate or board that held raw.
3. **Wash produce in safe water.** Wild-picked foods can carry animal droppings. The CDC pages on fox tapeworm (read 2026-12-04) say wash wild-picked foods carefully or cook them, and do not eat wild fruit or vegetables picked directly from the ground; keep dogs off carcasses and wash hands after handling dogs and before food.
4. **Cooks and servers:** no cook who has loose stool, vomiting, or has nursed the sick that shift. Hands washed at the start, after the toilet and after touching any raw food. Hair tied, nails short.
5. **Serving:** serve from one covered pot with one ladle; no hands in the common pot; people bring their own bowl and spoon, washed by them in hot water, or a server fills bowls.
6. **Do not keep leftovers warm.** Cool quickly, cover, reheat to steaming hot throughout `[UNVERIFIED]`.
7. **Food for the sick** is cooked separately and carried in covered pots to the sick-room door (A02 ch 4 for what to feed).
8. **Flies and pests:** cover food and waste; screens or cloth over openings; rubbish buried or burned.

## 10. Surfaces, dishes, laundry and cleaning

### 10.1 Bleach strengths for cleaning (from A03 ch 1 section 8)

For a **5 percent** bottle: **0.05 percent is 10 mL bleach per litre of mix; 0.1 percent is 20 mL; 0.5 percent is 100 mL.** For a 3.5 percent bottle: 14.3, 28.6 and 142.9 mL (calc). Make fresh each day: bleach loses strength with light and age, and mixed solution should be made daily (CDC and MSF pages, read 2026-12-04). Plastic or glazed containers only; label them. Put the bleach into the water. If the bottle strength is unknown, the figures are wrong: check A03 ch 1 section 8.

| Job | Strength | Contact |
|---|---|---|
| Soaking washed cloth, gowns, linen | 0.05 percent | 15 minutes, no longer, then rinse (MSF, read 2026-12-04) |
| Surfaces, floors, tables, dishes after illness, toilet seats, taps | 0.1 percent | Visibly wet at least 1 minute; 10 to 15 if you can |
| Vomit, stool, blood; bedpans, commodes | 0.5 percent | 10 minutes, then wipe up and rinse |

Clean first with soap and water (bleach does not work well on dirt), then disinfect. Use gloves and a fresh cloth for each bed or table. Work from clean to dirty and high to low.

### 10.2 Dishes and cups

Scrape, wash in hot soapy water, rinse in hot or boiled water, air-dry on a clean rack; no drying cloths. During an outbreak, **no shared cups.** Sick people have their own bowls and cups, washed last, separately.

### 10.3 Laundry

- **Never shake bedding or clothes of the sick.** Roll them with the soiled side inward and carry in a covered bucket.
- The CDC healthcare page (read 2026-12-04) gives, for soiled linen, hot water at 70 to 80 C for 10 minutes with detergent; by hand, a detergent soak and scrub, then boiling water or a disinfectant soak for the contact time, rinse, and dry fully, ideally in the sun. The CDC body-lice page gives hot water at least 130 F (54 C) for lice.
- Without a strong enough fire: soap scrub, then the 0.05 percent soak for 15 minutes, rinse, sun-dry. No bleach: soap, hot water, scrubbing, boiling the cloth for at least 10 minutes `[UNVERIFIED]` and strong sun.
- Wash the sick person's cloth **last and apart**, downhill of the water source, by someone who then washes hands and changes outer clothes.
- Dry away from the kitchen and the well.

### 10.4 Daily cleaning round

Tables, rails, door handles, taps, stools and toilet seats first with soapy water, then 0.1 percent bleach. Empty and rinse buckets. Wash cloths. Wash hands. Sick-room cleaning is in C02 ch 7 section 11.

## 11. The sick person's waste

1. **A separate toilet, pit or bucket for the sick** if you can (A03 ch 5 for the design), on the downhill side, 30 m or more from the water source `[see 7.3]`.
2. Use a bucket with a lid at the bedside or door; after each use, cover stool with ash or soil, or add enough 2 percent bleach to cover it and leave 15 minutes (MSF cholera guide, App. 15: 2 percent for excreta and vomit; 0.5 percent is the CDC figure for blood and body-fluid surfaces and is the least to use; from 5 percent bleach, 2 percent is 1 part bleach to 1.5 parts water, V-T6-02); never add bleach to urine-contaminated containers in a closed room.
3. **The person who empties it wears gloves and an apron or old clothes, then washes hands and changes.** They do not cook, serve food or fetch drinking water that day.
4. Empty into the sick latrine or a deep pit; cover with soil. Rinse the bucket with 0.5 percent bleach (A03 ch 1 section 8) and leave it to dry in the sun, outside the clean area.
5. **Vomit:** cover with 0.5 percent bleach for 10 minutes, wipe with gloves and a cloth you will burn or boil, then clean with 0.1 percent. Do not splash; do not leave it.
6. **Babies and small children's nappies and soiled cloth:** as bedding (10.3).
7. **Never** empty the sick's waste near the water point, the kitchen, the stream upstream of any use, or on ground that drains into any of these.

## 12. Organisation: keepers, log, teaching

1. **Name a keeper for each station and each water store** (A08 ch 1), with a relief person. Duties: fill, check flow, soap, pit, log.
2. **A daily log**: date, station, water level, flow ok, soap ok, pit ok, uses tally, problems, initials.
3. **A weekly look at the case log (C02 ch 4):** if new gut cases fell, the barriers are working; if not, go to section 17.
4. **Watch coverage:** once a week one person watches a station in a mealtime window and counts how many wash with soap. Target 90 percent or more of people (c = 0.9); write the real figure down.
5. **Teach the moments** (6.1) to everyone, children first, and again after each new group arrives. Children copy adults: leaders wash first and in sight.
6. **Stagger mealtimes** to avoid crowds at stations, which can themselves spread breath-borne illness (C02 ch 6).
7. **Keep the area of toilets and stations dry and clean**, so people want to use them.

## 13. What NOT to do

1. Do not drink, serve or wash with water you have not made safe in a gut outbreak.
2. Do not dip cups or hands into the storage container.
3. Do not mix bleach with anything but water; do not use it strong on skin.
4. Do not let anyone who has emptied the sick's waste cook or serve food that day.
5. Do not wash cloths, pots or hands in or beside a water source.
6. Do not put a station uphill of a well or near the source.
7. Do not share a drying cloth.
8. Do not shake the sick person's bedding.
9. Do not trust clear water, or a clean-looking station, as proof; use the case log.
10. Do not use ash, sand or lye as a substitute for soap if soap can be made or found; never put lye on skin.
11. Do not boil briefly to save fuel; do not boil in a closed room.
12. Do not withhold fluids because the water is doubtful; give rehydration drink and treat later (A03 ch 4).
13. Do not use drinking spirits of 40 percent as hand-rub.
14. Do not lock, shun or shame a person with loose stool; they need water, a toilet, soap and care.
15. Do not leave a station without a keeper.

## 14. Quick-reference card

| Question | Answer |
|---|---|
| Washes needed | After toilet or cleaning a child; before cooking, eating, feeding; before and after the sick or the dead; when dirty |
| Hand-wash time | 40 to 60 seconds soap and water; hand-rub 20 to 30 seconds, only on clean-looking hands |
| Stations (300 people, 20 min meal window) | 9 to 13; at toilets, kitchen, sick-room door, eating place |
| Hole | 3 mm, 30 mm above floor, shelf about 930 mm up, flow about 7 mL/s |
| Soap (300 people) | 0.6 to 2.4 kg a day `[UNVERIFIED]`; priority after toilet and before food |
| Water for all uses | At least 15 L a person a day (Sphere summary); drinking and cooking about 3 L |
| Boil | Rolling boil 1 minute; 3 minutes above 1,000 m (stricter rule) |
| Wood to boil 900 L | About 120 to 300 kg `[UNVERIFIED]` |
| Bleach for cloth soak / surfaces / spills | 10 / 20 / 100 mL per litre of 5 percent bleach (0.05 / 0.1 / 0.5 percent) |
| Cloth soak | 15 minutes, no longer |
| Cook | Ground meat 71 C, poultry pieces 74 C, whole bird 82 C, leftovers 74 C, game 74 C |
| Store water | Covered, small outlet or long ladle, never dip |
| Latrine and source | 30 m or more apart (planning minimum), not upslope |
| Sick person's waste | Separate bucket or pit, ash or soil, emptier does not cook |
| Danger signs | Very sleepy, sunken eyes, cannot drink, slow skin pinch: severe; rehydrate and get help |
| Check it works | Gut cases per day falling in 2 to 3 weeks |

## 15. Variants and when things are missing

**No soap.** Rinse with running water for 40 to 60 seconds, rubbing hands together, after the toilet and before food. Make soap by A04 (soap, lye and alcohol chapter). Ash-water or sand scrub is a **last resort** and only if the skin stays whole; the Cochrane rapid review CD013597 (read 2026-12-04) found 14 studies and could not say whether ash works as well as soap (very low certainty, no data on unwanted effects). **Do not use lye on skin.** Alcohol hand-rub (A03 ch 1 section 9) does not replace soap after the toilet or on dirty hands.

**No bucket.** Clay pot, gourd, bottle with a hole, hollowed log, hanging jug.

**No fuel.** Bleach for water (A03 ch 1); if none, filter through cloth, settle, take upstream water, and boil as soon as you can; treat the water as unsafe until then and give the rehydration drink anyway.

**No bleach.** Hot soapy water, scrubbing, boiling cloth for 10 minutes, strong sun; boil drinking water.

**No latrine.** Dig a pit toilet downhill and 30 m or more from the source (A03 ch 5); cover with soil each time; a fixed toilet area is better than open ground.

**Freezing weather (central Alberta winters).** Water stations freeze. Use indoor stations in a heated room, empty buckets at night, use a pit of stones that drains below the frost line `[UNVERIFIED]`, keep soap from freezing, and keep stored water from freezing and splitting containers. Take extra care with stove and carbon monoxide rules (A01 ch 6).

**Heat.** Shade buckets, refill more often, cover food, expect more flies and dehydration.

**Floods or a high water table.** Raise the toilet area and station pits, move stations to higher ground, and do not rely on the 30 m figure; the WASH standards ask for pit bottoms at least 1.5 m above the water table (FSM TWiG 2021, read 2026-12-04).

**High elevation.** Boil 3 minutes; add fuel.

**Crowded camps or shared houses.** More stations, staggered meals, a keeper on each; a hand-washing queue marshal at peak.

## 16. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Stream weak | Hole clogged, low water | Clear with thin wire; refill |
| Stream too fast; bucket empties by noon | Hole too wide | Plug with wooden peg, re-drill smaller |
| Stream too thin, people skip it | Hole too small | Widen slightly; test with the cup |
| Long queue at peak | Too few stations or one sitting | Section 7.2; stagger meals; add stations |
| Soap stolen or fouled | Open dish | Net on a string; spare bar kept by keeper |
| Standing water, flies | Soak pit too small | Enlarge pit, add stones |
| Stored water recontaminated | Dipping, no lid | Small outlet or long ladle; scrub container |
| Gut cases keep appearing despite stations | Another route is open | Section 17 |
| Fuel short | Boiling all water | Boil drinking and cooking water only; bleach the rest |
| Hands cracked from washing | Too much bleach or harsh soap | Plain soap; moisturise with clean fat or oil; no bleach on hands |
| Station not used | Hard to find, no soap, no water, no example | Move to the door; keeper at mealtime; leaders wash first |

## 17. When cases do not fall: route checklist

Go down the list in order. Fix the first one that is open, then wait 3 to 5 days and look at the case log.

1. **Drinking water:** is any unboiled, unbleached water drunk, even by children or at night?
2. **Storage:** are cups dipped; is any container open or unwashed?
3. **Toilets:** are the stations at the door with soap? Is the sick latrine near a well?
4. **Cooks and servers:** is a cook ill or recently nursing? Is food cooked through and served hot?
5. **Sick-room waste and cloths:** who handles them and what do they do next?
6. **Hands at mealtimes:** measure coverage (section 12).
7. **Flies and animals:** food and waste uncovered?
8. **Another route:** if all of this is closed and the sick have fever and cough, it may be breath (C02 ch 6), blood and fluids (C02 ch 8 and ch 11), animals or insects (C02 ch 6).
9. **Seek help:** nearest clinician, health worker or radio (A05 ch 12).

## 18. Cross-references and figure list

- A01 ch 2, 3, 5, 6, 7, 8, 9; A02 ch 3, 4; A03 ch 1, 4, 5; A04 soap, lye and alcohol chapter; A05 ch 5, ch 12; A06 ch 3, 4; A07 ch 9; A08 ch 1, 4.
- C02 ch 2 (first-day rules), ch 3 (R, threshold, case log), ch 4 (case definition), ch 6 (breath and ventilation), ch 7 (sick room, door routine), ch 8 (nursing, rehydration), ch 9 (workforce), ch 11 (the dead).
- **Figure C02-F02:** hand-washing station, bucket with tap-hole (original, dimensions in mm, not to scale; `development/illustrations/C02/C02-F02-handwashing-station-bucket-tap.svg`).
- **Figure C02-F03:** site plan (original, schematic, not to scale; `manuscript/C02/figures/ch05-fig03-site-plan-water-toilets.svg`; only the 30 m clearance is a stated dimension, planning figure).
- **Table list:** 5 (R after barrier), 7.2 (stations), 7.4 (hole flow), 7.6 (soap and water), 10.1 (bleach strengths).

## 19. Sources

**Read this run: none newly.** All facts below come from lines already in `registers/SOURCE-CACHE.md`; no new lookup was made.

**From the cache (page read on the date shown, by an earlier task):**
- WHO, "How to Handrub, How to Handwash" brochure (afro.who.int, Hand_Hygiene_Why_How_and_When_Brochure.pdf): hand-wash 40 to 60 seconds, hand-rub 20 to 30 seconds, soap and water when soiled or after the toilet.
- CDC hand sanitizer page (cdc.gov/clean-hands/about/hand-sanitizer.html, 2024-03-12): at least 60 percent alcohol, about 20 seconds; soap better for norovirus, Cryptosporidium, C. difficile.
- CDC chlorine-use page (cdc.gov, no date): chlorine not for routine hand hygiene; solutions prepared fresh daily.
- MSF cholera guide, Appendix 15 (medicalguidelines.msf.org): contact 15 minutes, laundry 15 minutes and no longer, replace solutions daily, plastic containers, put product into water.
- EPA emergency disinfection (updated 2026-02-24) and CDC water-emergency page (reviewed 2024-09-19): boil times, drops of bleach per litre, doubling for cloudy water, 30 minutes standing.
- CDC well disinfection (2025-05-29).
- CDC radiation emergency water (2024-04-15).
- Health Canada safe internal cooking temperatures (modified 2020-05-29).
- CDC echinococcosis pages (2024): wash or cook wild foods; dogs.
- CDC body lice (2024-06-24) and CDC healthcare laundry appendix D (2024-03-19).
- Global WASH Cluster FSM TWiG quality standards for sanitation in emergencies (July 2021): toilets 30 m from sources; pit bottoms 1.5 m above the water table.
- Sphere summary (interactive.spherestandards.org): 15 L a person a day, 500 m, 30 minutes, 250 people per tap; older Sphere page for queue and tap flows (not used for numbers here).
- WHO diarrhoeal disease fact sheet (7 Mar 2024): 3 or more loose stools, dehydration signs.
- Cochrane rapid review CD013597 (2020): ash against soap, uncertain.
- T6 arithmetic check: 5,000 ft is 1,524 m; 6,500 ft is 1,981 m.

**Relied on, not re-read:** `development/C02/C02-ch2-20261204T060000Z-hand-hygiene-water-and-gut-spread.md` and `review/calc/C02_ch2_hygiene_calc.py` (station count, orifice, fuel, soap budgets); the Cochrane 2021 hand-washing review (Ejemot-Nwadiaro et al., PubMed 33539552, rate ratio 0.71), seen only in a search excerpt in the D2 draft; Sphere 2004 soap figures (search excerpt in the D2 draft); A03 ch 1 sections 2, 8 and 9, A03 ch 4, A03 ch 5 and A01 ch 3 (not yet re-read in this run; they win where they differ).

**Not read:** any trial of bucket-station performance, any measurement of Cd for hand-made holes, any guidance on cooks' exclusion periods, soap-substitute performance, flies as carriers, cooling and reheating times.

## 20. Verification notes

**Safety-critical numbers first.**

1. **Boil 1 minute, 3 minutes above 1,000 m:** EPA and CDC pages read 2026-12-04 give 1 minute and 3 minutes above a height that differs (EPA's printed 1,000 m equals 3,281 ft, not 5,000 ft; CDC 6,500 ft). The chapter takes the stricter figure; 5,000 ft = 1,524 m (T6). The 1,000 m threshold is the writer's cautious choice.
2. **Bleach strengths 0.05, 0.1, 0.5 percent and mL per litre (10, 20, 100 for a 5 percent bottle; 14.3, 28.6, 142.9 for 3.5 percent):** strengths from A03 ch 1 section 8 via C02 ch 2 and ch 7 (not re-read); mL recomputed this run. MSF cholera strengths (0.2, 2 percent) differ in layout and were not adopted.
3. **Bleach drops per litre for water:** EPA and CDC pages read 2026-12-04; A03 ch 1 and A01 ch 3 govern.
4. **Hand-wash 40 to 60 seconds, hand-rub 20 to 30 seconds:** WHO brochure, read 2026-12-04. CDC says about 20 seconds for sanitiser; different instructions, similar range.
5. **Cooking temperatures:** Health Canada chart, read 2026-12-04.
6. **30 m from toilet to source:** minimum in the FSM TWiG 2021 quality standards, read 2026-12-04. Bucket-station pit sizing 300 mm square and deep: `[UNVERIFIED]`.
7. **Cochrane 0.71 for hand-washing and diarrhoea:** carried from the D2 draft, which saw it in a search excerpt; not verified in this run.
8. **Assumptions, all `[UNVERIFIED]`:** 80 percent washing in a 20-minute window, 45 seconds per wash, 4 to 8 washes a day, 0.5 to 1 g soap and 0.1 to 0.15 L water per wash, Cd = 0.6, wood 15 MJ per kg, efficiencies 5, 10, 25 percent, 5 percent steam loss, 3 L per person per day, independence of barriers, e values of 0.3 and 0.5, 2 to 3 weeks to see a fall, the 10-minute cloth boil, ash or soil covering stool, 10 minutes bleach on stool.
9. **Danger signs and dehydration scale:** WHO fact sheet, read 2026-12-05 (via cached line, not re-read this run).

**Arithmetic re-run this run:** `python3 -I review/calc/C02_ch2_hygiene_calc.py` produced output identical to `review/calc/C02_ch2_hygiene_calc.out.txt` (threshold table; R after; station counts 3, 5, 9, 13, 30, 43; hole flows 2.64 to 14.94 mL/s; drain times 28 and 16 minutes; boiling points 100.0 to 90.0 C; 499 kJ per litre and wood 133, 333, 666 g; soap and water table; 10.8 L a day for carers). The mL of bleach per litre were recomputed by hand and in a line of Python. No independent second-person check; no field flow test.

**Lookups:** 0 of 5 used; no source lines added to the cache. **Not done:** no review by a nurse, doctor, water or sanitation engineer or public-health worker; no field test of the station, hole size, boiling times or bleach mixes; no print proof of the card; A03 ch 1, 4, 5 and A01 ch 3 not yet written or re-read, so references to them follow the PLAN's numbering. The figure of the site plan is still to be drawn.
