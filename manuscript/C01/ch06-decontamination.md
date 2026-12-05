# C01 Chapter 6: Decontamination: people, clothing, animals, buildings, tools and ground

Volume C01 Chapter 6: Decontamination: people, clothing, animals, buildings, tools and ground. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. Nothing in this chapter has been field tested or checked with a meter. One source was read this run (CDC, section 22); every other number is `[UNVERIFIED]` unless it is marked as taken from a named page. The arithmetic was re-run in code (`manuscript/C01/calc/ch06_calc.py`, output `ch06_calc.out.txt`, run with `python3 -I`). Example inputs are invented to show the method.

How the A volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed plans; A02, A04, A06, A08 and A10 by their central Alberta library chapter, written "A04 (Vol 4) ch 4" and so on. Where this chapter and a trained responder, a doctor or an official instruction differ, follow them.

## Purpose and when to use this chapter

Fallout is mostly dust: specks of soil and debris that have been made radioactive and have settled on everything outdoors (chapter 1). Dust can be removed. Most of the harm done to people who live through the first days comes from two things: radiation from dust lying around them (answered by shelter and waiting, chapters 3 and 4) and dust on or in their own bodies (answered by this chapter). Taking the dust off a person, a room or a tool is the cheapest protection there is. It needs soap, water, cloth, bags and discipline, not equipment.

Use this chapter when:

1. You have been outdoors, or someone has come in from outdoors, after fallout began or may have begun (section 1 and section 3).
2. You are setting up the way into a shelter or house so that dust stays outside (section 2).
3. You must treat a casualty who is covered in dust (section 6).
4. Clothing, bedding, pets, livestock, vehicles, tools or salvage have to be brought in, moved or reused (sections 7 to 10).
5. You are cleaning roofs, yards, rooms or roads after the first days (sections 11 and 12).
6. You need to decide where washings and sweepings go and how to protect the people doing the work (sections 13 and 14).
7. You want to know whether the job is done, with or without a meter (section 15).

It is written to be used alone. The rate falls fast with time (chapter 3); do not leave a shelter to decontaminate anything unless chapter 3 says the trip is worth it. The meter and its use are chapter 5; where this chapter says "meter" it means the reading method given there.

## Triggers and warning signs

Treat a person, thing or place as contaminated when any of these is true:

- It was outdoors while fallout was falling or after it, or touched anything that was.
- You can see fine grey or sandy dust, or a thin dry coat of "ash" or "grit", on it. Fallout may also be invisible; absence of visible dust proves nothing.
- A meter reading near it is higher than the background reading beside it (chapter 5).
- It was rained on in a fallout area, or walked through water that was.
- It came from a place where a reading was high (chapter 3), or from a person who had been there.

Act on the first of these without waiting for the others.

## Safety warnings first

1. **The aim is to move dust, not to spread it.** Shaking clothes, sweeping dry, brushing hard and running a fan all put dust in the air and into lungs. Remove clothes slowly and roll them outwards. Damp-wipe instead of dry-sweep.
2. **Wash gently.** Do not scald, scrub or scratch skin. Damaged skin lets dust in and does not remove more of it. This is the advice on the CDC page read for this chapter (section 22).
3. **Cover cuts and sores before washing** and wash around them last (CDC; section 5). Wounds that are contaminated are cleaned as in A03 ch 2, and a life-threatening injury comes before any decontamination (section 6).
4. **Never delay lifesaving care for decontamination.** Control bleeding and open the airway first; take outer clothing off as you go (section 6).
5. **Do not wash with anything that is not meant for skin.** No bleach, no solvent, no petrol, no strong scouring powder on people or animals. Soap, shampoo and water are enough.
6. **Use tap, well or rain water for washing if nothing else is available.** CDC says tap water may be unsafe to drink but is still usable for washing skin, hair and clothing, because radioactive material that reaches water supplies is diluted. Do not drink water from open sources that may hold fresh fallout (chapter 7).
7. **Do not eat, drink, smoke or touch your mouth, nose or eyes while working,** and wash hands at the clean line before doing any of them.
8. **The people who do the work are the people most at risk.** Rotate them, keep every job short and keep the dust away from the shelter (sections 13 and 14).
9. **Whatever you do, do not leave a safe shelter for a long cleaning job in the first days.** The rate outside is highest then (chapter 3 section 2).
10. **Washing cannot remove radiation that has already passed through you,** and it cannot fix dust that has soaked into the body or into porous materials. See section 16 and chapter 8 for what that means.

## 1. What you are removing and why it comes off

Fallout particles are loose and mostly dry. They cling to rough surfaces, skin oils, hair, wool, fur, wet surfaces, and damp ground. They come off with:

- **Removal of the outer layer** (clothes): the CDC page read for this chapter says taking off the outer layer of clothing can remove up to 90 % of radioactive material.
- **Wiping with something damp**, then throwing the cloth away.
- **Rinsing and soap**, which carry fine dust off skin and hair.
- **Time**: the strength of the dust falls with decay (chapter 3, section 2), so a thing that is awkward to clean may be left alone for weeks.
- **Distance and shielding**: if you cannot clean something, put it away from people and under earth (section 13).

Two terms are used throughout. **Contamination** is dust on or in a person or thing. **Exposure** is radiation reaching a person from any source. A contaminated person who is not washed goes on being exposed to the dust they carry. A person who is clean can still be exposed to the dust on the ground outside. This chapter deals with the first; chapters 3 and 4 deal with the second.

Washing does not make a thing "radioactive-free"; it moves most of the dust into the water, the cloth or the bag. That material is still dangerous and must be put somewhere (section 13). A rule of thumb to hold in mind: **take off the outside, wash what is left, bag everything that touched the dust, and keep the bags away from people.**

Arithmetic for the layers: if clothes off removes 90 % and a gentle wash then removes half of the rest, 5 % of the original dust is left on the person; if the wash takes 80 %, 2 % is left; if 90 %, 1 % is left (`ch06_calc.py`). The wash fractions are invented to show the method `[UNVERIFIED]`; only the 90 % is read from a source. The lesson is that clothing removal is the biggest single step and washing cleans up the rest.

## 2. The clean line: a way in that keeps dust out

A **clean line** is a marked place at the entrance to a shelter or house where everything dusty stops and everything clean passes. Set it up once, before anyone goes out, and use it every time.

### 2.1 Layout

Choose the entrance that people will use. Divide the space just inside it into three zones, using string, tape, a bench or a chalk line:

1. **Dirty zone (outside and the doorstep).** Where dusty people stand. Spread plastic sheet, cardboard or old blankets on the floor of the doorway so that the dust can be rolled up afterwards. Place one bin or large bag for clothing and one for wipes and towels `[UNVERIFIED sizes: bag at least 60 L]`. A bucket of water with a cloth is for wiping boots.
2. **Wash zone (a small step in).** Where outer clothing comes off and skin is washed. A bath, shower tray, basin, or a plastic sheet with a bucket can serve (section 4). A cleaning bucket and a rinse bucket.
3. **Clean zone (inside the line).** Where fresh clothes, towels and a mirror are kept. Nothing from outside crosses into this zone without being wiped, washed or bagged.

If the shelter has only one room, put the clean line across the room with the dirty zone nearest the door and the people furthest from it. A blanket hung from a line works as a divider but is not a seal.

### 2.2 The entry routine (each time anyone comes in)

1. **Stop at the dirty zone.** Do not walk through the house first.
2. **Check yourself in pairs.** One person who stays clean helps the other. Look for dust on hair, collar, hood, sleeves, pockets and shoes.
3. **Take off outer clothing in the order: hat, outer coat, gloves, scarf, shoes, trousers, jumper.** Roll each item outwards, so the dusty outside is folded in, and place it in the bag or bin without shaking. Keep your face turned away. Hold your breath or wear a damp cloth over your nose and mouth if you can.
4. **Put a damp cloth over mouth and nose while undressing** (a clean cloth wetted at the clean side; see A04 (Vol 4) ch 4 for coverings) `[UNVERIFIED effectiveness]`.
5. **Wash** (section 4 or 5).
6. **Put on clean clothes** from the clean zone. Do not put on anything from the dirty zone.
7. **Seal the bag** and carry it by the neck, at arm's length, to its resting place (section 13). Wash hands again.
8. **Wipe the floor of the dirty zone with a damp cloth** or roll up the sheet inwards; bag it.

### 2.3 Who goes out

Send as few people as possible, for as short a time as possible, and the same ones each time so that fewer people are contaminated. Do not send children, pregnant women, or anyone with open wounds. Use chapter 3, section 8, to plan trips and share the dose. For the first days, nothing outside needs doing that cannot wait (chapter 2).

### 2.4 Breaks in the line

- A dusty person who walks straight in: stop, guide them back to the dirty zone, and treat the path they took as contaminated (section 11).
- A pet that runs in: section 8.
- A door that is left open: wipe the door handle, frame and floor within reach with a damp cloth. Close the door; do not run a fan.

## 3. Who needs washing, and how fast

| Situation | What to do first | How soon |
|---|---|---|
| Outdoors during fallout, no injury | Remove outer clothing, then wash (sections 4 and 5) | As soon as inside, before eating or sleeping |
| Outdoors only briefly, in a covered vehicle or porch | Remove outer clothing; wash face, hands and any bare skin | Same hour |
| Came in from a trip outside and wore a coverall and hat | Remove covering at the clean line; wash hands and face; bag the covering | Same hour |
| Casualty with serious injury | Treat the injury first, cut or pull away clothing as you go (section 6) | During or right after treatment |
| Child or baby | Wash by an adult; keep warm (section 6) | As soon as safe |
| Pets and animals | Section 8 | After the people |
| Food and water containers brought in | Wipe the outside; chapter 7 | Before they cross the line |
| Nothing known about exposure | Assume contaminated | Do the routine |

**If in doubt, wash.** A wasted wash costs water and time; a missed one leaves dust on the skin and in the shelter.

## 4. Washing a person with water

CDC advice read for this chapter: after removing outer clothing, if you can take a shower, take a warm shower and gently wash yourself with lots of soap; wash your hair with shampoo or soap; do not scald, scrub or scratch the skin; keep cuts and abrasions covered while washing. If you cannot take a shower, wash hands, face and uncovered body parts at a sink with soap and plenty of water.

### 4.1 With a shower or a bath

1. Undress at the clean line (section 2.2) and bag the clothes.
2. Stand where the water runs away from the clean zone. Use warm or tepid water. Hot water opens pores and chills do harm; cold water for a long time chills the very young and old.
3. Wash from the top down: **hair first**, then face, ears, neck, arms, trunk, groin, legs, feet. Use soap and shampoo and plenty of water. Hair holds dust; rinse it twice.
4. Pay attention to under the nails, between the fingers and toes, behind the ears, the creases of the neck, and around the eyes.
5. Blow the nose gently into a tissue and wipe the eyelids, lashes and ears with a clean wet cloth (CDC); put the cloth in the bag.
6. Rinse until the water running off is clear. Dry with a clean towel from the clean zone.
7. **Time:** about 5 to 10 minutes `[UNVERIFIED]`. Longer rubbing does not help.

### 4.2 With little water

Water for washing is scarce in many shelters. A reasonable ladder, from least to most water for one person (figures are planning values for adding up supplies `[UNVERIFIED]`):

| Method | About how much water | When to use |
|---|---|---|
| Wipe-down with a damp cloth or wipe, each used once, hands and face first | 1 L | Water very scarce; short exposure |
| Basin wash with two basins (wash, rinse), hair included | 8 L | Normal for the first days |
| Shower or bath | 30 L | When water is plentiful and the water heater and drain work |

For a household of six these come to about 6 L, 48 L and 180 L (`ch06_calc.py`). Do the wipe-down first for everyone and the full wash only for those who were outside longest, if water is short; A01 ch 3 gives ways to wash with little water and A01 ch 2 gives the supply. Do not use stored drinking water if another source of washing water is available (section 4.3).

**Basin method (two basins).**

1. Set the wash basin and the rinse basin on the plastic sheet in the wash zone. Add soap to the wash basin.
2. Wet a clean cloth; wipe the **hair and scalp** first, rinsing the cloth in the wash basin and wringing it out; use a fresh cloth for the face and neck.
3. Wipe the arms, trunk, legs and feet, each with a clean part of the cloth. Never put a dirty cloth back into the rinse basin.
4. Pour a little rinse water over the hair into a catch basin or onto the sheet; towel dry.
5. Pour used water into a container that is labelled and kept at the dirty side (section 13). Throw away or bag the cloths.

### 4.3 Where the water comes from

- **Stored water** (water heater, toilet tank, bottled) is free of fresh dust (CDC says this for water in a toilet tank and water heater in a related page; chapter 7) and is best for drinking.
- **Tap water** can be used for washing even when it is not safe to drink (CDC, read for this chapter).
- **Rain, ponds and open wells** may carry fallout. Use them for washing or cleaning only if nothing better exists, and do not drink them (chapter 7).
- **Do not heat water in an open pot on an indoor fire** for washing in an unventilated space. A01 ch 6 and A05 ch 5 cover carbon monoxide.

## 5. Hair, eyes, mouth, nose, ears and wounds

- **Hair.** Wash twice with shampoo or soap, rinsing well. Do not use a hair-conditioner, which can hold dust. If hair is badly contaminated and water is short, cutting it is acceptable: cut it over the plastic sheet, bag the clippings, and do not shave the scalp so close that the skin is nicked (cuts let dust in) `[UNVERIFIED]`.
- **Eyes.** Rinse gently with clean water or saline, from the inner corner outwards, with the head tilted so the water runs away from the other eye. Do not rub. Remove contact lenses, wash the hands first and discard disposable lenses (A03 ch 2).
- **Nose and mouth.** Blow the nose gently into tissue. Rinse the mouth and spit; do not swallow the rinse. Brush teeth with clean water.
- **Ears.** Wipe the outer ear with a damp cloth. Do not push anything into the ear canal.
- **Wounds.** Cover cuts and sores with a clean dressing **before** washing the skin around them so that dust does not enter. Then uncover the wound and rinse it with clean water, wiping outwards from the wound edges, and re-dress it with a clean dressing (A03 ch 2). Bag the old dressing. Do not scrub a wound.
- **Burns and blisters.** Do not break blisters. Rinse with clean water and cover with a clean cloth (A03 ch 2). Burn care is outside this chapter.

If a person swallowed or breathed in a lot of dust (for example, from a sudden dust cloud), washing the outside is not enough; see chapter 8 for what it means and for iodine.

## 6. The injured or helpless person, children and the contaminated casualty

1. **Life first.** If a person is not breathing, bleeding heavily, or in shock, treat that first (A03 ch 1). Do not wait to remove dust. The risk to the helper from the casualty's dust is small compared with the risk of letting the casualty die `[UNVERIFIED but widely held in responder guidance]`.
2. **Cut off clothing** if it cannot be pulled off without moving an injured limb. Cut along the seams and roll the cloth outward, away from the face (section 2.2); bag it.
3. **Wrap and stabilise,** keep them warm, then wash gently as in section 4, starting with hair and any bare skin.
4. **Dry-wipe first if the casualty cannot be moved:** a damp cloth over the face and hands, then the hair; cover the wounds with clean dressings.
5. **Helpers** wear gloves, a damp cloth over nose and mouth, and an outer cover (coat or plastic) that they take off at the clean line afterwards (section 14).
6. **Children** are washed by an adult at the same steps; keep them warm and wrapped. Wash a baby in a basin with warm water; support the head. Give clean clothes straight away. Children touch their mouths: wash their hands again before food.
7. **The helpless** (frail, confused, unconscious) are done at the dirty zone by two helpers. Do not let them lie in dusty clothes while you hunt for water.
8. **The dead.** Handle remains with gloves and cover; bag clothing; wash if possible. Do not delay burial (A03 ch 5; A01 ch 12). The dead are not a radiation hazard to the living once clothes are removed, but the dust on them can be `[UNVERIFIED]`.
9. **Pregnant women** are washed with the same gentle methods; keep them out of the work group for dust jobs (section 14).

## 7. Clothing, bedding and soft goods

1. **Treat the outer clothes of everyone who went outside as contaminated.** After removing them (section 2.2) bag them, tie the bag, and put it in the bag place (section 13), not in the living space.
2. **Do not shake or beat.** If clothes must be cleaned, wash them in a tub or machine with detergent and plenty of water, outdoors or in a place where the washings can be disposed of (section 13). Wear gloves and a damp-cloth mask while handling them (section 14).
3. **How many washings:** repeat until the clothes are clean by meter (section 15) or until they have had one to three normal washes and are acceptable by the group `[UNVERIFIED count]`. Clothing that is still contaminated after washing may be stored for months and re-checked; decay does the rest (chapter 3).
4. **Clothes that cannot be washed (leather, thick wool, fur) and heavy bedding:** brush them gently with a damp brush in the open, wiping outwards, or leave them aside in a bag for weeks. If fuel for fire is short, they can be used outside by workers as a first layer that is later bagged.
5. **Bedding from the shelter** is washed or aired in the usual way, but only after its dirty top is removed. In the first days, do not carry it out; put fresh covers over the bedding instead.
6. **Shoes.** Scrape mud into a bucket, wipe the sole with a damp cloth, leave outdoor shoes in the dirty zone, and keep indoor shoes for the clean zone. If boots cannot be cleaned, bag them; keep the clean pair for indoors.
7. **Spare clothes.** Pack extra clothes per person in a sealed bag in the clean zone before the first outing; one set per trip, plus one spare. Count bags into the plan (section 3 table; chapter 4 section 7 for what to hold).

## 8. Pets, livestock and other animals

CDC has a page on decontaminating pets, which was not read for this run `[UNVERIFIED]`. The method here is the same as for people.

1. **Keep animals inside, if possible, during fallout.** Feed and water them with food that was stored indoors.
2. **At the door:** put the animal on a plastic sheet in the dirty zone. Wear gloves and a damp mask.
3. **Brush the fur** slowly with a damp cloth or brush, away from the face, then wash with warm water and a mild pet soap or ordinary mild soap; rinse well. Wash the face last, wiping with a damp cloth, not pouring water near the eyes and nose.
4. **Dry the animal** with a towel and bag the towel.
5. **Do not let the animal lick** its fur or your hands until it is dry and washed; dust that is licked is swallowed.
6. **Livestock** cannot be taken indoors in numbers. Keep them in a barn or shed with cleaned feed and water for the first days. After the early period, clean hides, hooves and udders with a damp cloth; do not drink milk or eat meat from animals fed on contaminated pasture without reading chapter 7. Do not move herds through contaminated ground without need; plan feed (A02 (Vol 2) ch 5).
7. **Dead animals:** treat as in section 13, with burial deep enough and away from water.
8. **The people who handle animals** follow section 14.

## 9. Vehicles, tools, equipment and salvage

1. **Vehicles.** Wipe the outside with a damp cloth, from the roof down; wash the wheel arches, tyres and underside last, where the most dust is. Clean the inside only if people or goods must travel in it. Change or damp-wipe the air filter, and wear a mask while doing it; use a bucket for the water. A vehicle that cannot be cleaned is parked as far from living spaces as possible.
2. **Hand tools.** Wipe, wash and rinse, then dry. Metal with smooth surfaces cleans easily; wood handles and rope hold dust. Rough or rusty tools may need a wire brush used with water, in the open, and the brushings bagged.
3. **Salvage from contaminated places.** Salvage inside buildings is usually less dusty than outdoors but is not clean. Take it to the dirty zone and wipe it before bringing it across the clean line. A09 ch 1 covers dust hazards in salvage. Do not bring in anything porous (carpet, upholstered furniture, mattress) if you can avoid it.
4. **Food in packaging.** Wipe tins, bottles and bags with a damp cloth at the clean line and wash your hands before opening. See chapter 7.
5. **Water containers.** Wash the outside before bringing them in. Fill from sources that chapter 7 allows.
6. **Order of work.** Clean the things you need first (water containers, fuel, tools for the clean job), not the things you could do without.
7. **Meters and instruments.** Wrap the probe in a thin plastic bag to keep dust off and replace the bag after each use (section 15; chapter 5). Dust on a probe gives false readings.

## 10. The house, shelter and rooms

Dust gets in on people and on air. After the first days, clean the inside where dust has settled.

1. **Start at the clean line and work out to the dirty zone.** That way you do not recontaminate cleaned areas.
2. **Damp-wipe, do not dry-sweep.** Use a cloth wetted with soapy water, wipe in one direction, rinse the cloth in a separate bucket, and wring out. Bag disposable cloths.
3. **Vacuum cleaners** put fine dust back in the air unless they have a good filter; avoid them `[UNVERIFIED]`. A household vacuum with a good filter used by a person with a mask is better than dry sweeping, but wipe afterwards.
4. **Order:** ceilings and shelves, walls, table tops, floors last. Hard surfaces (tile, metal, glass, sealed wood, plastic) clean easily; carpets, rugs and cloth do not.
5. **Carpets and upholstery:** roll up carpet inwards and bag or store it; cover it if you cannot move it.
6. **Ventilation.** Where a vent or a gap let dust in, wipe the opening and the surrounding wall, then seal it better (chapter 4 section 4).
7. **Air.** Do not run fans, air conditioning or the furnace blower until the air intake is filtered or the outside dust has settled (chapter 4 section 7).
8. **Water pipes and tanks.** Do not drain or flush household tanks as a cleaning job; ask chapter 7.
9. **Sleeping areas** are the last to be cleaned and the first to be kept clean.

## 11. Roofs, gutters, yards and ground

Most of the dust that falls on a house lies on the roof, in the gutters, on the paving and on bare soil. It keeps giving off radiation to the people inside and around the house.

1. **Wait.** In the first days the rate outside is the highest and it falls quickly (chapter 3). Most outdoor cleaning can wait until the rate is much lower. Use chapter 3, section 7, to decide when to go out at all.
2. **Roofs:** wash dust down with a hose or buckets from the ridge to the eaves, **working from a ladder with a harness and a partner**, or from the ground with a long-handled brush when the roof is low `[UNVERIFIED]`. Falls from roofs kill; the dust is a smaller risk than the fall. Direct the washings to a pit, not into the neighbour's yard (section 13).
3. **Gutters and downpipes** collect the dust and keep it close to the wall. Empty them into a bucket, bag the sludge, and wash the gutter.
4. **Paving and paths:** damp-sweep, with a squeegee or broom, toward a collection point; wash with water. Do not use a high-pressure sprayer, which throws dust into the air and splashes it onto walls `[UNVERIFIED]`.
5. **Bare soil and lawns:** scrape off the top 2 to 5 cm of soil and turf with a spade and bury it (section 13); this removes much of the dust that stays near the surface `[UNVERIFIED depth]`. Wear a damp-cloth mask and gloves, and keep the wind behind you.
6. **Gardens:** remove leaves and mulch; do not compost them. Chapter 7 covers food from gardens.
7. **Order:** areas where people stand or children play first; then places where you walk; then the rest.
8. **Rain and wind** move dust: a wash that has been done can be undone by a new fall or by dust blowing in from uncleaned ground. Clean from upwind of the work and repeat the check (section 15).
9. **Large areas** (fields, forests, roads) cannot be cleaned by hand. Avoid or mark them (chapter 10).

## 12. What washing and cleaning can and cannot fix

- **It works well** on smooth, hard surfaces and on skin, hair and clothing within the first days, while the dust is dry and loose.
- **It works poorly** on porous material (unsealed wood, concrete, brick, soil), because dust gets into the surface; on wet dust that has dried onto surfaces; and on particles that have been rained in.
- **It does nothing** about radiation from dust that has settled somewhere else, such as the street or a field.
- **It cannot undo** dust that has been breathed in or swallowed, or radiation that has already passed through the body.
- **It is not always worth it.** Removing a little dust from a place where the background is already low gains little. The best use of washing is on the places people spend time (shelter, kitchen, bed, water supply, food store).

If a surface still reads above the background after several cleanings, stop cleaning it, cover it (with earth, plastic, boards or paint) or keep people away from it, and let the dust decay (chapter 3; chapter 10).

## 13. Where the dust goes: washings, sweepings, bags and burial

All the dust you take off a person or thing is now in water, cloth, paper or soil. It is still dangerous. The aim is to **put it where it is far from people, away from water, and covered**.

### 13.1 The bag place

1. **A temporary resting place for bags:** at least several metres from living space and from the house wall, in the shade, downhill of any well. A shed or corner of the yard works. Mark it with a rope and a sign.
2. **Distance helps.** For a small concentration of dust a bag at 2 m reads about a quarter of what it does at 1 m, at 4 m a sixteenth (`ch06_calc.py`, inverse-square for a compact source, a rough guide `[UNVERIFIED]`). A large flat spread of dust does not fall off this fast. Carry bags by the neck at arm's length and do not store them against walls.
3. **Label** each bag with its content, date and the highest meter reading, if known.

### 13.2 Washings

- **Do not pour washings into a drain that runs to a well, spring, stream or neighbour's water.** Put them into a pit or a shallow trench in soil at least 30 m from any well or water source and downhill of it `[UNVERIFIED distance]`, then cover with 30 cm or more of earth. Wash water from people is not highly radioactive; the concern is putting it where people drink.
- In an apartment, if no yard is available, the toilet or drain may be the only choice. Pour the washings into the toilet with plenty of water; CDC does not say this is wrong `[UNVERIFIED]`. Do not put solid sweepings down a toilet.
- Keep a bucket for rinse water that is not poured on the ground until the end of the job.

### 13.3 Sweepings, cloths, clothing and soil

- **Burial** is the best answer for solids. Dig a pit or trench away from houses, wells, gardens and watercourses, on the downhill side of any slope. Use the earth to cover the bags with at least 30 cm of soil; 50 cm is better.
- Cover depths: an earth cover of 30 cm cuts the dose from the buried dust by a factor of about 5 to 12, and 50 cm by a factor of about 13 to 60, depending on which half-value layer set in chapter 4 section 3 is right (the two sets disagree by about 1.6; `ch06_calc.py`) `[UNVERIFIED]`. This is shielding, not removal.
- **Do not burn** contaminated waste. Smoke carries the dust into the air and into lungs.
- **Do not compost, bury in a garden, or put contaminated waste in the sea or a stream.**
- Record the place, date, content and rough dose rate (section 20 form), so that no one digs it up by accident.

## 14. Protecting the people who do the work

1. **Rotate.** Share the jobs so that no one person has all of the dust time. Use the ledger in chapter 3, section 6. Example: a 4-hour job in a place reading 0.02 Gy/h done by one person gives that person 0.08 Gy; split among four people it gives each 0.02 Gy (`ch06_calc.py`; the rate is invented and is not a limit; chapter 3 section 7.1 explains why this book gives no limit).
2. **Cover.** Wear a coat or overalls, gloves, a hat or hood, and boots; seal sleeves and trouser cuffs with tape. Put a damp cloth or a mask over nose and mouth (A04 (Vol 4) ch 4). Eye protection (goggles) helps in dusty jobs `[UNVERIFIED]`.
3. **Do not eat, drink, smoke or chew gum** in the work area.
4. **Work from clean to dirty** and finish at the clean line.
5. **Wash after every job.** Hands and face first, then the full routine (sections 2.2, 4 and 5).
6. **Who should not do the work:** pregnant women, children, people with open wounds or lung disease, and anyone who has already had a long outdoor job (chapter 3 section 8). Prefer healthy adults.
7. **Short jobs, with a plan.** Plan the job beforehand, take only the tools needed, and go straight there and back. Time outside is dose.
8. **Tell someone** where you are going and when you will be back.
9. **Do not do the job when it can wait.** The best decontamination plan in the first days is to do nothing outside; chapter 3 section 8.

## 15. Checking the result, with and without a meter

### 15.1 With a meter (chapter 5)

1. **Bag the probe** in a thin plastic bag so that it does not itself become dusty (replace it if it is). Chapter 5 gives the reading method.
2. **Take a background reading** at a clean place well away from the work, with the probe the same distance from the same kind of surface.
3. **Survey the cleaned area** by holding the probe about 1 to 5 cm from the surface and moving it slowly; record the highest reading. A beta-sensitive instrument sees surface dust; a gamma-only dose-rate meter at waist height does not see small amounts of surface dust at all `[UNVERIFIED]`. Chapter 5 says what the available meter can do.
4. **Compare.** If the reading is back to about the background, the job is done. If it is clearly above, clean again (damp-wipe, wash, or scrape and bury) and re-check. Stop after about three tries; further cleaning rarely helps and may spread the dust (section 12).
5. **Record** the readings with place, time and instrument (section 20).

### 15.2 Without a meter

1. **Look.** Visible dust on a damp cloth wipe after cleaning means more is left; a cloth that comes away clean after a wipe is a good sign but not proof.
2. **Do the sequence once more** after the visible dust is gone: all-clothes off, full wash; do this for every person who went outside.
3. **Control the paths.** Any floor, step or handle that a person touched after coming in from outdoors is wiped.
4. **Time.** If the area is still doubtful, treat it as contaminated and avoid it until it has decayed (chapter 3).
5. **Do not count on taste, smell or feeling.** You cannot detect radiation or dust with your senses.
6. **A person who feels well after being outside is not proof they are clean.** Wash everybody who went out.

## 16. When washing is not enough: what to watch for

Wash everyone who may be dusty, but also know the limits.

- **Skin redness or burns** from dust left on skin for many hours, or from very high doses, are outside this chapter. Call for help and read chapter 8.
- **Nausea, vomiting, diarrhoea, a metallic taste, or hair loss** can follow large exposure; they are not caused by clean-up work done well. Chapter 8.
- **Swallowed or breathed dust** (a person who was in a dust cloud, or who drank or ate contaminated material): wash, rinse the mouth, and read chapter 7 and chapter 8, including the thyroid advice.
- **A wound with embedded dust or fragments:** clean as in A03 ch 2; if debris is deep, do not probe and seek care.
- **Fear and fatigue** are real. A person who is washed and in clean clothes is likely to feel better. Rest and food help (A01 ch 9).

## 17. Decision table: what to do now

| If this happens | Then do | Section |
|---|---|---|
| Someone comes in from outside, no injury | Stop at the dirty zone; clothes off, bag; wash hair and skin; clean clothes | 2.2, 4 |
| Someone is hurt and dusty | Life first; cut clothes off; wash after | 6 |
| Water is very short | Wipe-down with a damp cloth, hair and face first | 4.2 |
| A pet or animal comes in | Plastic sheet, gloves, brush, wash, dry; bag the towel | 8 |
| The meter reads high at the doorway | Keep the door shut; clean the doorway; use another entrance | 2, 10 |
| Clothes are contaminated but needed | Bag them; wash in a tub, outdoors or in a place for washings | 7 |
| Washings need to go somewhere | Pit away from water, covered with earth | 13.2 |
| You want to clean the roof in the first week | Wait; check chapter 3 | 11 |
| Surface still reads high after three cleanings | Cover it or avoid it; let it decay | 12 |
| Helper is about to do a long job | Plan, rotate, cover, record | 14 |
| Cut in the skin before washing | Cover first, wash around it, then rinse the wound | 5 |
| Someone swallowed dust | Rinse the mouth; read chapters 7 and 8 | 16 |

## 18. Failure modes and troubleshooting

| Problem | Likely cause | What to do |
|---|---|---|
| Dust inside the clean zone | Clean line not respected; dust carried on shoes | Wipe floors and handles; add a mat at the dirty zone; repeat the routine |
| People still dusty after a wash | Hair or nails missed; towels dirty | Wash again; fresh towel; check hair, ears and nails |
| Skin red or sore after washing | Too much scrubbing or hot water | Stop scrubbing; cool water; dress as needed (A03) |
| Clothing still reads high after washing | Dust soaked into fibres | Bag and store; decay; or use outside only |
| Not enough bags or containers | Underplanned | Use sealed buckets, boxes or lined bins; chapter 11 |
| The meter reads high on the probe | Dust on the probe | Replace the bag; wipe the probe, re-zero |
| Washings gathered near a well | Poor disposal | Move away from water, cover with earth; chapter 7 |
| Animals lick contaminated fur | Done too late | Wash and watch; chapter 8 |
| Workers tired or careless | Long jobs | Rotate; shorter jobs; rest |
| Wind blows the dust back | Cleaned downwind | Clean upwind to downwind; wait for a calm period |

## 19. Variants

- **Standard (house with water and a bath):** sections 2 to 15 as written.
- **Resource-constrained (no running water, a camp, a car):** use the wipe-down (section 4.2), bags for clothing, a corner for the clean line, and bury the bags (section 13). Wash with bottled or stored water; keep a small supply for this purpose in the water plan (A01 ch 2).
- **Emergency (someone injured, no help, no water):** treat the injury first; remove clothing; wipe skin with a damp cloth; wash as soon as possible.
- **Apartment:** the entry hall is the clean line; washings go to the toilet or the drain; bags can be stored on the balcony or in a stairwell at the far end of the building `[UNVERIFIED]`.
- **Farm:** a work area near the barn door can serve as the dirty zone; use hoses for animals and troughs for washings (section 8).
- **Community:** one decontamination point at the edge of the group, staffed by volunteers with a rota, a log, a water supply and a bag area (chapter 10; A08 (Vol 8)).

## 20. Records and forms

**Decontamination log (copy by hand):** Date/time ___ Name ___ Outdoors from ___ to ___ Place ___ Clothes bagged (Y/N) ___ Washed (hair/body) ___ Wounds (covered/dressed) ___ Meter before ___ after ___ Helper ___

**Waste log:** Date ___ Content (clothes/cloths/soil/washings) ___ Bags/volume ___ Highest reading ___ Place (map sketch) ___ Depth of cover ___ Who buried ___

**Surface check:** Place ___ Date ___ Instrument ___ Background ___ Before cleaning ___ After cleaning ___ Number of cleanings ___ Result (done / cover / avoid) ___

## 21. What NOT to do

- Do not shake or beat dusty clothes, or sweep dry.
- Do not wash with bleach, solvent, petrol, vinegar or scouring powder on skin.
- Do not scrub or scald skin.
- Do not delay lifesaving first aid to wash a casualty.
- Do not eat, drink, smoke or touch your face while decontaminating.
- Do not take dusty clothes or bags into the living space.
- Do not pour washings or sweepings into wells, streams or drains that reach them.
- Do not burn contaminated waste, compost it or bury it in a garden.
- Do not clean roofs or yards in the first days unless chapter 3 says it is worth the dose.
- Do not use a high-pressure washer or a dry brush on dust.
- Do not send children, pregnant women or the injured to do the work.
- Do not treat a bag of dust as harmless because it looks small; keep distance.
- Do not rely on feeling well as a sign that you are clean.

## 22. Quick-reference card (copy by hand; one page)

**COMING IN FROM OUTSIDE**
1. Stop at the dirty zone. Damp cloth over nose and mouth.
2. Clothes off, slowly, rolling the dirty side in. Bag them. Tie the bag.
3. Hair first, then face, body, feet. Soap and plenty of water. Do not scrub or scald.
4. Cover cuts before washing; clean them after.
5. Fresh clothes from the clean zone. Wash hands again.
6. Bag at arm's length to the bag place. Wipe the dirty zone.

**WITH LITTLE WATER:** wipe hair, face, hands, then body with a damp cloth, a new part each time; about 1 L per person for a wipe-down, about 8 L for a basin wash `[UNVERIFIED]`.

**INJURED PERSON:** stop bleeding and open the airway first; cut clothes off; wash after.

**PETS:** plastic sheet, gloves, brush, wash, dry, no licking.

**WASTE:** pit, 30 cm of earth or more, away from water and houses; never burn it; write down where.

**WORKERS:** rotate, cover, short jobs, wash after every job; no pregnant women, children or the injured.

**CHECK:** meter at the same height as background; if still high after three cleanings, cover or avoid it.

**ROOFS AND YARDS:** wait; do it only when the rate has dropped (chapter 3).

**CDC (read for this chapter):** outer clothing off can remove up to 90 % of the dust; shower gently with lots of soap; wipe eyelids, lashes and ears; tap water can be used for washing.

## 23. Verification notes

**Safety-critical items first (`[UNVERIFIED]` unless a CDC page is named):**

1. **Up to 90 % with outer clothing; gentle washing; no scrubbing or scalding; cover cuts; wash hair; wipe eyelids, lashes, ears; bag clothing away from people and pets; tap water usable for washing:** read on the CDC page "How to Self-Decontaminate after a Radiation Emergency" (reviewed 2024-04-15) this run. Everything else in sections 4 and 5 beyond those points is general practice, not read from a source.
2. **Water per person (1, 8, 30 L):** invented planning values to show the arithmetic; none read from a source.
3. **Wash fractions (50, 80, 90 %)** in section 1: invented.
4. **Burial depth (30 to 50 cm), distance from wells (30 m), scrape depth (2 to 5 cm):** planning figures from memory; no source read. A responder or local official should replace them.
5. **Inverse-square falloff for bags:** physics for a compact source, not checked for dust bags.
6. **Half-value layers for earth:** the two disagreeing sets in chapter 4 section 3 (8.4 cm and 13.4 cm); not re-read.
7. **Decontamination of casualties before treatment (section 6):** the order (life first) is standard responder doctrine from memory; not read this run.
8. **Pets (section 8):** CDC has a pets page that was not read.
9. **Vacuum, high-pressure washing, roof washing, hair cutting and the apartment variant:** judgement from memory.
10. **Dose example in section 14:** the rate is invented; it is not a limit.

**Arithmetic re-run** by `manuscript/C01/calc/ch06_calc.py` (output `ch06_calc.out.txt`, `python3 -I`); every figure in sections 1, 4.2, 13 and 14 matches the output.

**Not done:** no meter test of any wash method; no check against A03 ch 1, ch 2 and ch 5, A01 ch 3 or A04 (Vol 4) ch 4 text; no review by a health physicist or nurse; no illustrations.

## 24. Cross-references

A01 ch 2 (water supply), ch 3 (washing with little water), ch 6 (heating and carbon monoxide), ch 9 and ch 12; A02 (Vol 2) ch 5 (livestock); A03 ch 1, ch 2 (wounds), ch 5 (waste); A04 (Vol 4) ch 4 (coverings and masks); A05 ch 5; A08 (Vol 8); A09 ch 1 (dust in salvage); C01 ch 1 to ch 5 and ch 7 to ch 10; C11 (chemical decontamination is not covered here).

## 25. Figure list (plain descriptions for the illustrator; no figure files yet)

1. **C01-F06-1 The clean line.** A plan view of an entrance divided into three zones: dirty (plastic sheet, clothing bag, bucket), wash (basin or shower), clean (clothes, towel); an arrow shows the one-way path.
2. **C01-F06-2 Taking clothes off.** Three panels: rolling a coat down from the shoulders with the dirty side in; lifting a hood over the head with eyes closed; stepping out of trousers and shoes without touching the outside.
3. **C01-F06-3 Two-basin wash.** A wash basin and a rinse basin on a sheet, with a cloth, soap, towels and a bag, labelled in order of use.
4. **C01-F06-4 Hair, eyes, ears and wounds.** Close-ups of rinsing the eye from the inner corner outwards, wiping the ear outer rim, and a dressing placed before washing around a cut.
5. **C01-F06-5 Pet wash.** An animal on a sheet with gloved hands brushing from head to tail and a towel in a bag.
6. **C01-F06-6 Waste pit.** A cross-section of a trench: bags at the bottom, 30 to 50 cm of earth over them, a mark post, a drain direction away from a well drawn nearby.
7. **C01-F06-7 Distance and bags.** A graph of relative rate against distance from a compact source (1 m = 1, 2 m = 0.25, 4 m = 0.06, 8 m = 0.016), with a bag on a stick.
8. **C01-F06-8 Roof washing safety.** A figure showing a ladder, a harness and a partner, working from the ridge to the eaves, with the washings going to a pit.

## 26. Sources

- CDC, "How to Self-Decontaminate after a Radiation Emergency", https://www.cdc.gov/radiation-emergencies/prevention/self-decontaminate.html (reviewed 2024-04-15), read in full by scrape this run. Search excerpts of three further CDC pages (infographic "Decontamination for Yourself and Others", "Safety Guidelines: Decontamination of Radioactive Material" and the radiation emergencies FAQ) agree on the 90 % clothing figure and on soap and plenty of water; those pages were not read in full.
- CDC, "Food, drinking water and medicine safety" (read by an earlier task; see `registers/SOURCE-CACHE.md`): bottled water, fridge drinks, toilet tank and water heater water are free of fallout.
- Chapter 4 section 3 for half-value layers and chapter 3 for the decay rule and its sources (DHS Quick Reference Guide 2016; REMM).
- Development drafts `development/C01/C01-ch1-...` (entry routine, strip and wash steps) and `development/C01/C01-ch2-...` (probe bagging and surface survey, proposed there as a decontamination topic) were the base for the structure; their contents were not copied beyond the steps cited.
- No other source was read. No claim in this chapter has been verified by a specialist.
