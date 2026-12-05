# C03 Chapter 8: Medical devices, medicines and vulnerable people

Volume C03 Chapter 8: Medical devices, medicines and vulnerable people. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. No clinician has reviewed this chapter. No procedure in it has been tried by the writer. Every device figure in it is an assumed example for arithmetic, never a statement about a real device. The arithmetic was run in code (`manuscript/C03/calc/ch08_calc.py`, output `ch08_calc.out.txt`). Four lookups were made in this run and are recorded in `registers/SOURCE-CACHE.md`; anything else is marked `[UNVERIFIED]`.

## 1. Purpose and when to use this chapter

Use this chapter when the electricity has gone out, or may go out, and someone near you:

- depends on a machine that runs on mains power (oxygen concentrator, ventilator, sleep-apnoea machine, suction, feeding pump, powered bed or mattress, home dialysis);
- depends on a medicine that must be kept cold (insulin is the common example);
- cannot look after themselves in the dark, the cold or the heat: a baby, a frail old person, someone confused, someone who lives alone;
- or you are the person who looks after such people for a street, a village or a care home.

Chapter 2 of this volume (section 6) gives the first-hour decision table and is complete on its own. This chapter goes further: it gives the runtime arithmetic and says plainly where the arithmetic stops being useful, it gives a plan for each kind of dependence, it sets up a **register** (a written list) of people who need checking and says who goes to each, it says when to move a person and where to, and it says what to do on the day when nobody made a plan.

**This chapter gives precautions, not treatment.** What a person needs is decided by their doctor, nurse or equipment supplier. Where such a person can be reached, they beat this book. Where they cannot, this chapter keeps the person safe until they can be.

## 2. Triggers and warning signs

Act on this chapter at once when the lights are out (or a storm, ice, heat wave or announced outage is coming) and any of these is true:

- someone in the house or street uses oxygen, a breathing machine or a powered bed: their back-up clock started when the power failed;
- someone injects insulin or keeps other medicines in a refrigerator (probably safe longer than you fear, section 8.3, if kept cool and never frozen);
- an old person, a baby or a sick person is in an unheated or uncooled home (A01 ch 7, ch 8);
- a person on the register does not answer: treat as an emergency until proved otherwise;
- breathlessness, blue lips, confusion, very fast or slow pulse, no urine for a day, fits, or sugar illness: medical emergencies in any outage (A03 ch 4).

## 3. Safety warnings first

> 1. **Oxygen makes fire burn fast and fierce.** Where oxygen is in use there is **no smoking, no candle, no match, no wood stove, no gas flame, no oil lamp, no camp stove in the room.** Keep oxygen cylinders at least 1.5 m (5 ft) from any heat source, open flame or electrical device. Keep oil, grease, hand lotion and aerosol sprays away from the equipment and the person's face (NFPA tip sheet, read this run). Oxygen soaks into clothes, bedding and hair. In a dark house the temptation to light a candle by the bed is strong: use a battery torch or lamp instead.
> 2. **Carbon monoxide kills silently.** Never run a generator, car, charcoal burner, barbecue, camp stove or gas oven inside a house, garage, porch or any enclosed space to power a machine or warm a person, even with doors and windows open. The generator stands outdoors at least 6 m (20 ft) from windows, doors and vents `[UNVERIFIED: distance rule not confirmed against the page; see ch 2 section 1]`. Headache, dizziness, nausea, drowsiness: everybody into fresh air at once (A01 ch 6, A05 ch 5).
> 3. **Never plug a generator into a wall socket or house wiring.** It sends current back into the street lines and can kill a line worker or a neighbour. Plug the medical device directly into the generator with a cord in good condition, or use a battery bank built to A05 ch 9. A transfer switch is for a licensed electrician only.
> 4. **Never let a machine that keeps someone alive be the only plan.** Every breathing aid, every pump, every battery fails sooner or later. A person who cannot breathe without a machine is moved to a place with trained staff and power **before** the back-up runs low, not when it does.
> 5. **Never freeze insulin, and never put it in direct contact with ice or a frozen pack.** Frozen and then thawed insulin is inactive and must not be used (IDF compilation, read this run).
> 6. **Do not stop or change a person's medicine because the power is out.** Do not share, ration or swap prescription medicines unless a trained person says so. If no trained person can be reached, keep giving what has always been given and follow A03 ch 6.
> 7. **Do not leave a dependent person alone in the dark.** Someone stays within earshot, with a lamp and a way to call.
> 8. **Never open a meter box, panel, substation or fallen line to restore a supply.** The nearest powered place is a better answer.
> 9. **Hot water bottles can scald a person who cannot feel their skin**: wrap them and check the skin (A01 ch 4, ch 6).

## 4. Prerequisites and what to prepare in advance

Nothing is needed to start in an emergency. If you have time, these turn a crisis into a routine.

1. **Ask the clinician and equipment supplier, in writing, for a power-failure plan** for each device: battery life on the label, the back-up, what to do if it fails, and the point at which the person goes to hospital. Keep it next to the device.
2. **Write the device's power (watts) and battery life** on a card taped to it. Charge back-up batteries on the first of each month (ch 5).
3. **Keep a 7-day supply of medicine** where the prescriber allows, in one labelled bag with the dose list and diagnosis `[UNVERIFIED planning figure]`.
4. **Cold kit** for medicines that need it: insulated box, ice or gel packs in the freezer, thermometer (section 8.3).
5. **Register the person** with the utility's medical-priority list, the supplier and the community register (section 11).
6. **Know the nearest powered place** and a way to get there that does not depend on the person walking.

## 5. The method in one page

The whole chapter is four questions, asked in this order for each person.

1. **Who?** Name the person and what they depend on (section 6).
2. **How long?** How long does the back-up last, by label, by gauge and by arithmetic (section 7)? Subtract a reserve. The result is the **deadline**.
3. **What next?** Is there a way to keep the person safe beyond the deadline at home, or must they move (section 12)? Decide at the start, not at the deadline.
4. **Who goes?** Who is responsible for this person, and when do they next check (section 11)?

Write the answers on paper. A decision that is written down survives panic, a change of watch and a night's sleep.

## 6. Dependence by dependence: precautions and what to do

This is the stand-alone table. It expands the table in ch 2 section 6. **Every row ends in "ask a trained person" because that is the correct end of every row.**

| Dependence | Find out at once | Do now | What needs a trained person |
|---|---|---|---|
| Oxygen concentrator (mains powered) | Is there a back-up cylinder or an internal battery? Gauge reading? Prescribed flow (L/min)? | Switch to the back-up. Keep the person upright and calm, resting. No flame (section 3 warning 1). Count the cylinder time (section 7.2) and set the move deadline | Any change in flow rate. Whether the person can safely go without oxygen for a time. Any decision to share oxygen between people |
| Oxygen cylinders only | Gauge, prescribed flow, how many full cylinders | Use the lowest flow the prescription allows only if the prescription allows a range; do not alter the flow otherwise | Any change in flow |
| Ventilator, or breathing machine that someone cannot live without | Does it have an internal battery and an external battery? How many hours, on the label? Is there a hand-operated bag the family has been trained to use? | **Life-dependent: this is an emergency from the first minute.** Switch to the back-up, call for emergency help by every means, and prepare to move the person to a powered place with trained staff well inside the deadline | Everything. Hand-bagging is learned from a clinician, never from this book |
| CPAP or bilevel machine for sleep apnoea (comfort or sleep-dependent) | Is the person otherwise able to breathe without it? Is there a battery? | Without the machine, many people sleep better propped up on pillows or on one side if their clinician has said so `[UNVERIFIED general advice]`; keep a person to watch the sleeper on the first night if the apnoea is severe. Run the machine from a battery bank (A05 ch 9, ch 5) if the label watts allow; the heated humidifier uses much more than the blower and is switched off first | Whether the person can go without it, especially a person with heart or lung disease |
| Suction, nebuliser, cough assist | Battery runtime; manual alternative | Use the manual alternative the clinic taught. Keep a spare supply of the disposable parts | Any decision on airway care |
| Insulin or other cold-stored injectable medicines | Label: how long out of the refrigerator? Is the vial or pen in use, or unopened? | Keep cool, never frozen (section 8.3). Do not throw away. Keep testing glucose if a meter and strips are available; battery-less methods are in A03 ch 11 | Dose changes. Switching to another insulin type. Whether a rising reading or illness means moving the person |
| Home dialysis, or in-centre dialysis | Date of last session, next due, how the machine is powered, whether a manual exchange method (peritoneal) is in use | Tell the dialysis unit or any health worker at once. Avoid heavy salt, potassium-rich food and extra fluid until advised `[UNVERIFIED general advice]` | Everything. Missed dialysis becomes dangerous within days `[UNVERIFIED how many days; depends on the person]`; arrange transport to a unit early |
| Powered bed, hoist, pressure-relieving mattress | Does the mattress hold air with the pump off? Can the bed be lowered by hand? | Turn the person by hand at least every 2 hours (12 times in 24 hours, 4 times in a night) to protect the skin; use the manual release as shown in the instructions | Pressure sores already present. A person who cannot be moved safely by one helper |
| Feeding pump, infusion pump | Battery; hand method taught? | Call the clinic; use the manual method they taught | Everything |
| Pacemaker or implanted defibrillator | Nothing needs plugging in | These carry their own batteries inside the body. A grid failure does not switch them off. Keep routine check-ups on the calendar for when services return. What a pulse or solar storm does to implants is not known to this book `[UNVERIFIED]`; ask a clinician | Any new chest symptoms, fainting, a shock from the device |
| Wheelchair user, stair-dependent person | Powered chair charge level; floor level | Plan a route and helpers for stairs in daylight. A charged chair that goes flat leaves a person stranded: keep the pushing method (manual freewheel) in mind | Lifting techniques if the person is heavy |
| Regular medicines (heart, blood pressure, epilepsy, mental health, thyroid, transplant, hormones) | Names, doses, days left | Keep taking them as prescribed. Count days left. Do not stop suddenly. Keep them dry and cool | Any dose change, any missed doses for several days, any new symptoms (A03 ch 6, ch 11) |

## 7. Runtime arithmetic, and what it cannot tell you

### 7.1 A battery bank running a device

Energy is power times time. A battery bank that holds a given energy runs a device for energy divided by power. For the bank used throughout this volume (four 12 V, 100 Ah batteries, planned to half discharge, through an inverter of 85 percent efficiency, all assumed, see ch 5):

4 x 12 V x 100 Ah = 4,800 Wh nominal; x 0.5 = 2,400 Wh; x 0.85 = **2,040 Wh** at the outlet.

| Assumed device on the label | Power (W) | Hours on the bank | With a 10 percent reserve | Days |
|---|---|---|---|---|
| Sleep-apnoea machine without humidifier | 40 | 51 | 46 | 2.1 |
| Same with heated humidifier | 80 | 25.5 | 22.9 | 1.1 |
| Suction or nebuliser | 100 | 20.4 | 18.4 | 0.8 |
| Oxygen concentrator | 300 | 6.8 | 6.1 | 0.3 |

(Computed in `calc/ch08_calc.py`.) **These powers are assumed. Read the real figure on the device.**

**Reading the table.** A sleep-apnoea machine without its humidifier can be carried by one bank for a couple of nights. A concentrator cannot be carried by it past one night. To run a 300 W concentrator for 24 hours takes 7,200 Wh a day, which is about 14 batteries of this size charged and used **every day**, 42 batteries for three days with no recharging and about 99 for seven days (script). No household has that, which is why the real answers for a concentrator user are (a) a generator run in the safe manner of ch 5, (b) a stock of cylinders arranged with the supplier, or (c) moving the person.

### 7.2 An oxygen cylinder

How long a cylinder lasts is the usable volume divided by the flow. The usable volume of a given cylinder is marked on the cylinder or in the supplier's leaflet, and the gauge shows how full it is.

| Usable volume (assumed examples) | 1 L/min | 2 L/min | 3 L/min | 5 L/min |
|---|---|---|---|---|
| 200 L | 3.3 h | 1.7 h | 1.1 h | 0.7 h |
| 400 L | 6.7 h | 3.3 h | 2.2 h | 1.3 h |
| 680 L | 11.3 h | 5.7 h | 3.8 h | 2.3 h |

(Script. The volumes are placeholders; the cylinder in your house has its own.) A person on 2 L/min from a cylinder with 400 L left has 3.3 hours. **Half of that, 1.7 hours, is the time by which the move must have started**, because moving takes time and the road, the car or the helpers may not be ready. The rule below applies to any back-up.

> **The half-time rule.** Divide the back-up time by two. That is the time by which the move to a powered place has begun. Never plan to arrive as it runs out.

### 7.3 What the arithmetic cannot tell you

- **The real device.** Draw varies with setting, room temperature, breathing effort, humidifier and battery age. Old batteries hold much less.
- **The person.** How long anyone can go without oxygen, a ventilator or dialysis is a clinical question. This book never says anyone can go without.
- **The back-up's health.** Test it on a calm day.
- **The road.** The deadline has the travel time inside it.
- **Who comes first.** If power or transport can serve only one of two people, a trained person decides; failing that, a rule fixed in advance (section 12.5).

## 8. The main groups in more detail

### 8.1 Oxygen users

1. Switch from the mains concentrator to the cylinder or battery at once.
2. Remove every flame from the house, not only the room. The wood stove is the main risk: heat the person's room another way, or keep the stove in a separate room behind a closed door `[UNVERIFIED practical rule]`, or move to a shared warm place. No smoking anywhere near; it is the leading cause of home-oxygen fires (NFPA tip sheet).
3. Never run a petrol or diesel generator indoors to power the concentrator. From an outdoor generator, bring the cord in through a door or window gap, not under a rug and not past hot parts.
4. Keep tubing away from stoves, lamps and hot surfaces. Write the cylinder reading and time every hour on a card by the bed.
5. The move starts at the half-time of the back-up (section 7.2).

### 8.2 Breathing machines (ventilators, CPAP)

A person who cannot breathe without a machine is the highest priority in the district. Call a hospital, ambulance or supplier in the first ten minutes if any can be reached. Keep the internal battery topped and a second battery if the supplier provides one. A CPAP used for sleep is a different case from a ventilator (section 6): give it the best battery power available, blower only. A person with severe apnoea, or with heart or lung disease, cannot safely be left without it. No home-made substitute for a ventilator is described in this book.

### 8.3 Insulin and other medicines that need cold

What is known comes from one source read this run, a compilation by the International Diabetes Federation that quotes US guidance and studies (IDF, read in full; the studies it cites were not read).

- **Insulin must never be frozen.** Once thawed it is inactive. Do not use frozen insulin.
- **Opened vials and pens** are normally kept at room temperature, 15 to 30 deg C (59 to 86 deg F), for up to **28 days**. This is the ordinary rule of use and not an emergency exception.
- **Unopened insulin** is normally kept in a refrigerator at 2 to 8 deg C (36 to 46 deg F) until the expiry date. After a power cut it is not ruined: in an emergency, unrefrigerated insulin is much better than none, and insulin kept above 30 deg C may be used if necessary, then replaced with properly stored insulin as soon as it can be (IDF compilation). **In an emergency do not throw away insulin that has been without refrigeration until replacement is available.** Insulin slowly loses strength when it is warm, so watch the blood sugar more closely if you can.
- **Keep it out of direct heat and sunlight.**
- **Cool storage without power.** A closed insulated box with ice or gel packs, **with the insulin wrapped and separated so that it cannot touch the ice** (the pack and vegetables in a bag can freeze it); gel bricks keep cool for about half a day to a day once out of the freezer, frozen vegetables for less (IDF); a clay pot kept wet in a breeze lowers the temperature by roughly 3 to 8 deg C (IDF quoting a 2016 study); a cellar or a deep shaded hole; a bucket of water in shade. In cold climates the usual danger is freezing, not heat: the unheated shed that holds food at -15 deg C will freeze insulin. Keep it inside the house in the coolest, **non-freezing** place, near the person's body-warm room but away from the stove (A01 ch 1).
- **Ice arithmetic for a cool box.** If heat leaks into a cooler at an assumed 5 W, it melts about 1.3 kg of ice a day (5 W x 86,400 s / 334,000 J/kg, script); at 3 W 0.8 kg, at 10 W 2.6 kg `[UNVERIFIED heat gain; measure it]`. A small box with a kilo or two of ice therefore stays cool for a day or two in a cool room.
- **How long a supply lasts** is units in the vial divided by units used a day. A 1,000-unit vial at 40 units a day lasts 25 days; at 20 units a day, 50 days; a 300-unit pen at 30 units a day, 10 days (script, assumed numbers). The person's own doses are on their prescription.
- **Other cold-stored medicines** (some biologics, eye drops, hormones, vaccines) differ. The leaflet or the pharmacist gives the time out of the refrigerator `[UNVERIFIED: not looked up]`. Do not throw anything away; ask (A03 ch 6).
- **Glucose testing** without a meter: see A03 ch 11. Signs of high blood sugar (thirst, passing much urine, sleepiness, deep fast breathing, fruity breath) or low blood sugar (sweating, shaking, hunger, confusion) are an emergency; give sugar by mouth for low sugar only if the person is awake and can swallow, and get a trained person for anything else.
- **Used needles and pen needles** are sharps: store in a hard container and never leave loose (A03 ch 1). Single-use items are reused by the same person only in a dire emergency and only on advice (IDF says this is a reasonable emergency option for individuals).

### 8.4 Dialysis, beds and regular medicines

- **Dialysis.** Missed dialysis is dangerous in days. Tell the unit or any health worker early; hospitals and units usually have generators and priority, so going there is the plan. Some people use a gravity home method; ask the unit beforehand what supplies they hold and record it in the register. A trained person decides food and drink.
- **Powered beds and mattresses.** Skin breaks down: turn every 2 hours. Keep a lamp, a way to call and a clear route from bed to door.
- **Medicines that must not be interrupted** (heart, blood pressure, epilepsy, mental health, transplant, thyroid, hormones): count the days left for each person. If stock runs out inside 14 days, tell the register leader, who looks for pooled supply or a clinic (A08 Vol 8 ch 4, A03 ch 6, ch 11). Do not share prescription medicine unless a trained person says so.

## 9. Infants and small children

- **Breastfeeding needs no power and is the safest feed.** Keep the mother warm, fed and drinking (A03 ch 12). A mother who has stopped may be able to restart; ask a trained person.
- **Formula.** Powdered formula is not sterile `[UNVERIFIED: not read this run]`. Use clean, boiled water, and clean and sterilise the bottles and teats by boiling (A01 ch 3). Ready-to-feed liquid formula needs no water but is dear and heavy to store. Mix formula exactly as the label says, never thicker or thinner. Do not water it down to make it last.
- **Water and fuel for boiling.** Raising one litre of water from 10 to 100 deg C takes about 0.105 kWh (script, 4.186 kJ per kg per kelvin); a family needing 2 litres a day for a baby's feeds and bottles needs about 0.21 kWh of heat a day, roughly half a kilogram of dry wood in a cooking fire at 10 percent efficiency `[UNVERIFIED wood heat value and stove efficiency; assumed]`. Fuel for boiling the baby's water is a first call on the stock.
- **Warmth.** An infant loses heat fast. Dress in layers and a hat; keep in the warmest room; skin-to-skin with a carer under a blanket is very effective (but not asleep, and never under heavy covers `[UNVERIFIED practical advice]`). **Do not put a baby to sleep in a cold room, near a stove or heater, or in an adult bed with heavy covers.** A baby sleeps on its back in its own space.
- **Heat.** In heat, a baby needs light clothing, shade and more feeds; signs of heat illness are in A01 ch 8. Never leave a child in a parked vehicle.
- **Dehydration** shows as dry mouth, no tears, sunken soft spot on the head, fewer wet nappies, drowsiness. This needs a trained person; give small, frequent sips of the right fluid (A03 ch 4) while waiting.
- Young children copy adults' fear: keep a meal time, a story, a task (A03 ch 12). Nappies and washing: A03 ch 1, ch 5.

## 10. The elderly, the isolated, the disabled and the confused

Many of the dead in a long outage are not on machines. They are old, alone, cold or hot, dehydrated and unnoticed.

- **Cold.** The old feel cold late and are in danger early. Check hands and face, drowsiness, shivering that stops, slurred speech (A01 ch 7). Give a warm room, a warm drink and dry clothes; move the person to a shared warm place if the home is below about 10 deg C `[UNVERIFIED threshold]`.
- **Heat.** Shade, a damp cloth on the neck, small drinks often, loose clothing (A01 ch 8).
- **Thirst.** The old drink too little. Put a labelled jug of safe water beside them each morning and check it at night.
- **Dark and falls.** One lamp in the room, a clear floor, a torch in reach.
- **Confusion or dementia.** Familiar faces, routine, a quiet room. A confused person can wander out into the cold, so doors are watched.
- **Living alone or disabled.** The register is built for them. Each has a named person and a way to call. A battery smoke and carbon monoxide alarm helps a person who cannot smell or wake quickly; a visitor helps more.

## 11. The register of people who need power or checking

### 11.1 Purpose

A register is a paper list. It exists so that, in a dark and confusing week, **no person who needs help is forgotten and no person is checked twice by three helpers while a fourth is missed.**

### 11.2 What goes on it

One line per person (a form is in ch 12):

| Column | Entry |
|---|---|
| Name and age | As used locally |
| Address and the way in | Which door; whether a key is hidden; dogs |
| What they depend on | Oxygen, ventilator, insulin, dialysis, mobility, memory, alone |
| Back-up and hours | By label; date last checked |
| Move deadline | By the half-time rule |
| Medicines | Names and days left (copy of list, not in this register if private) |
| Next of kin or carer | Name, where they live |
| Responsible person | Named person who checks |
| Check interval | Hours (see below) |
| Last checked | Date, time, by whom, result |

### 11.3 Privacy

The register holds private medical facts. Keep it on paper with the responsible leader, never on a public board. A runner needs the door, the name and what to look for, not the diagnosis. Ask the person if they can answer; if too ill, list them in their own interest. Hand over or destroy it when the emergency ends.

### 11.4 Who goes to each person, and how often

| Person | Check | By whom |
|---|---|---|
| Life-dependent on a machine | Stay with them, or no more than 1 hour between checks | A trained person or a trained family member; a second person to run for help |
| Oxygen user on a back-up | Every 1 to 2 hours until moved | A family member or neighbour |
| Insulin user | Morning and evening, and when ill | A family member or a neighbour who knows the routine |
| Frail, bed-bound or confused | Every 2 to 4 hours by day, and each morning | The carer or a named neighbour |
| Elderly person living alone | Every morning and evening | A named neighbour |
| Baby | Continuous (with carer) | The carer |
| Others on the register | Daily | Any runner |

These intervals are planning figures `[UNVERIFIED]`.

### 11.5 Arithmetic for the round

One runner spending 15 minutes at each visit and 10 minutes between visits covers 6 people in 2.5 hours, 12 in 5 hours, 24 in 10 hours (script). To finish a full round in about 3 hours:

| People on the register | Runners needed |
|---|---|
| 6 | 1 |
| 12 | 2 |
| 24 | 4 |
| 48 | 7 |

Divide the area into patches and give each runner a patch. Runners go in daylight where they can, in pairs at night, with a lamp and a whistle. They check **the person, not the machine**: breathing, colour, warmth, drink, mind, then the equipment (section 6), then the next check time.

A person who needs a watcher day and night needs two carers on 12-hour shifts or three on 8-hour shifts (script). That is the true price of keeping a very sick person at home. Count it before deciding to keep them there.

### 11.6 Building the register

Before an outage, knock on doors on a calm afternoon and ask who might need help in a power cut. On day 1 the first runner round builds the list and marks each door in an agreed way (for example a window card, green side "we are fine", red side "we need help"; A01 ch 12, A08 Vol 8 ch 1). Update weekly, and link it to the pooled stores of medicines, batteries, cylinders and vehicles (A08 Vol 8 ch 4).

## 12. When to move a person

### 12.1 Move early, move well

**When in doubt, move.** The cost of a needless move is a tiring day. The cost of a late move can be a life.

### 12.2 Decision table

| Situation | Decision |
|---|---|
| Life-dependent on a machine and no certain back-up beyond the hours left | Move now, in daylight if possible; call ahead; go to a hospital |
| Oxygen user and back-up time less than the expected outage | Move at the half-time of the back-up to a powered place |
| Home below 10 deg C or above 35 deg C and the person is frail or ill | Move to a shared warm or cool place `[UNVERIFIED thresholds]` |
| Dialysis due within about 2 days `[UNVERIFIED]` | Move toward a unit or hospital early, with a helper |
| Insulin user, supply cannot be kept cool and no clinician reachable | Stay together; move if the blood sugar cannot be managed or the person is ill |
| Frail person with no carer, no heating and no water | Move to someone's house, a care home or a community centre |
| Fire, flood, smoke, carbon monoxide, structural damage | Leave at once; then deal with the device |
| Roads closed, no fuel, no vehicle, bad weather | Do not start a journey you cannot finish; send for help first and keep the person warm and watched. This is when the register and the community matter most |

### 12.3 What to take, and where

Take the device, charger and cord, leaflet, power-failure plan, all medicines in one labelled bag with the list of doses and diagnoses, glucose meter and strips, spare batteries, water, food, blankets. Leave a note on the door and tell the register keeper. Destinations in order of preference: hospital; clinic with a generator; care home; community centre with a powered room and a named helper; a neighbour's house with a generator or bank run safely (outdoors, cord through a gap; section 3).

### 12.5 When two people need the same thing

If one back-up or one seat can serve only one of two people, the decision belongs to a trained person where one can be reached. Where none can, the group decides in public by a rule agreed beforehand and records it (A08 Vol 8 ch 1). A rule fixed in calm is fairer than a choice made in fear. This book does not supply the rule.

## 13. What to do when no plan was made

Most readers will be here. It is not too late.

### 13.1 First hour

1. Find the people (ch 2 section 5, step 3).
2. Ask each: "Is there anything that needs electricity or a refrigerator that you cannot do without?"
3. Write the answer; follow section 6 for each person.
4. Read the labels. Do the arithmetic of section 7 once, on paper.
5. Decide the deadline; write it where everyone can see it.
6. Try every means of reaching a clinician, supplier, ambulance or hospital: telephone, text, a neighbour with a working radio or vehicle.
7. If no means works and the person is life-dependent, **go in person**: take the person and the device to the nearest hospital or clinic.

### 13.2 First day

Start the register and the checks. Bring all medicines to one place and list them. Find who has a generator, a large battery bank, spare cylinders, a fuelled vehicle, a nurse, a first-aider, a doctor. Choose a shared warm or cool room with a lamp and a powered outlet (A08 Vol 8 ch 4).

### 13.3 First week

Build the pooled list of medicines, devices and batteries. Rotate carers: sleep is a medical resource. Agree beforehand what is done if a person dies at home: who is told, how the body is cared for, how the family is supported (A03 ch 12).

## 14. The ladder by time

| Time | For the vulnerable |
|---|---|
| First hour | Go to the people; read labels; back-up on; no flames near oxygen; deadline written; call for help made |
| First day | Register started; medicines in one place; cool box set up; warm or cool room chosen; first runner round; movers moved |
| First week | Daily checks; carers rotated; medicines counted; pooled devices; those who cannot be kept safe moved |
| First month | A care room with a generator or bank (ch 9); weekly register review; stock counted every 7 days |
| First year | Train carers and first-aiders; manual aids from A09 ch 3 where a clinician agrees; records (A07 ch 12); A03 ch 11 |

**Honest note.** In a long collapse, some people who depend on machines or on manufactured medicine will not survive, however hard others try. This chapter makes sure every person is found, no avoidable harm is done, those who can be saved are, and nobody dies alone.

## 15. What needs a trained person (never improvise)

- Any change in oxygen flow or ventilator setting.
- Hand-bagging or any airway care.
- Dialysis of any kind.
- Insulin dose changes.
- Stopping or starting any prescribed medicine.
- Deciding who gets a scarce resource.
- Any case of chest pain, fainting, fits, confusion, blue lips, severe breathlessness, severe dehydration, no urine, very high or low blood sugar.
- Care of a newborn who is feeding poorly, jaundiced or floppy.
- Pressure sores.

If no trained person can be reached, get the person to one by the best means available. Write what was done and when.

## 16. Worked examples

All numbers are assumed; the person's own label rules.

**Example 1. A 70-year-old on a 300 W oxygen concentrator, prescribed 2 L/min, central Alberta, -25 deg C, 19:00, outage.**

1. Switch to the cylinder. Gauge: about 400 L left. At 2 L/min that is 3.3 hours. Write: back-up ends 22:20; half-time 1.7 hours, so the move starts by 20:40.
2. The stove is not lit in the room while the person is on oxygen; the family warms the house by the sealed stove in a different room and keeps the door shut. No candles; a battery lamp is on the table.
3. The family has a bank of four batteries (2,040 Wh). On the bank the concentrator runs 6.8 hours. That is a night at the most, so it is a bridge to the hospital, not a plan.
4. The daughter tries the supplier's line; no answer. The nearest powered place is a hospital 12 km away. She starts the car at 20:00, early, to be sure it starts and to warm it.
5. At 20:15 they leave, with the cylinder, the concentrator, the cord, the leaflet and the medicine bag. A neighbour is told and writes it on the register. They go with the car heater on and a window slightly open; the cylinder travels upright, secured, with no flame or cigarettes.

**Example 2. A 45-year-old on injected insulin, summer, 32 deg C, three days without power.**

1. Opened pens stay at room temperature (28 days is the normal limit). Four unopened pens go in a lidded box in the cellar, wrapped in a towel with gel packs on either side, not touching; thermometer 18 deg C.
2. Gel packs are re-frozen daily in a neighbour's generator-run freezer.
3. Blood sugar is tested and written down. A reading far from the usual, or illness, means calling a clinician or moving.
4. When power returns, check the pens against the leaflet and discard any that froze.

## 17. What NOT to do

| Do not | Why |
|---|---|
| Light a candle, stove or lamp near oxygen | Fire burns fast and fierce in oxygen |
| Run a generator indoors to power a device | Carbon monoxide |
| Plug a generator into a wall socket | Back-feed kills line workers |
| Freeze insulin or press it against ice | Frozen insulin is inactive |
| Throw away insulin that was just warm | In an emergency it is usually better to use it |
| Plan to stay until the back-up is nearly gone | The move needs time; use the half-time rule |
| Stop or ration a prescribed medicine without advice | Many cannot be stopped suddenly |
| Share one person's medicine with another | Dose, allergy and interaction risks |
| Leave a life-dependent person alone | Alarms fail; people die unnoticed |
| Put a baby to sleep near a heater or in heavy bedding | Overheating, suffocation `[UNVERIFIED]` |
| Water down infant formula to make it last | Malnutrition and salt imbalance |

## 18. Failure modes and troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Machine alarm sounds on mains loss | Normal: it is now on battery | Check the display, count the hours, set the deadline |
| Battery shows less than the label | Old or unused battery, cold | Move earlier; warm the battery inside the house (cold cuts capacity) `[UNVERIFIED]` |
| Concentrator off, cylinder empty | Misread gauge or leak | Another cylinder or move at once; check no flame |
| Person drowsy, headache, nausea in a room with any burner or engine | Carbon monoxide | Fresh air for all; fire out; call help; do not return until aired |
| Insulin was frozen | Ice contact | Discard frozen insulin; use another vial; get more |
| Blood sugar high with thirst, nausea, fast breathing | Illness or missed doses | Trained person now; fluids by mouth in small sips if awake |

## 19. Quick-reference card (print and keep with the register)

**1. Go to the person. Stay near. Light, warmth, water.**
**2. What do they depend on?** Oxygen, breathing machine, insulin, dialysis, bed, baby, alone.
**3. Back-up on. Read the label. Read the gauge.**
**4. Hours left (section 7). Deadline = half of that. Write it.**
**5. No flame near oxygen. No engine indoors. No generator to the wall.**
**6. Insulin: never frozen, never on ice, never thrown away. Keep cool.**
**7. Call a trained person by every means. If none, go in person.**
**8. Register: name, door, dependence, deadline, who checks, when.**
**9. Check by the table: machine users hourly; the frail 2 to 4 hourly; the alone each morning and evening.**
**10. When in doubt, move, early, in daylight, with a helper.**
**11. Baby: breast first; boiled water for formula; warm, not hot.**
**12. Never leave a dependent person alone.**

## 20. Cross-references

This volume: ch 2 (first-hour table), ch 5 (loads, batteries, generators), ch 6 (water, heat, food), ch 7 (calling for help), ch 9 (community power, a care room), ch 10 (restart, medical first), ch 11 (materials), ch 12 (cards and the register form). A01 ch 1, 3, 4, 6, 7, 8, 12; A03 ch 1, 4, 5, 6, 11, 12; A05 ch 5, 9; A07 ch 12; A08 (Vol 8) ch 1, 4; A09 ch 3. Neighbours: C04, C01, C12, C13, B01 to B11.

## 21. Figures (descriptions for an illustrator)

1. **Medical-dependant decision tree.** "Power out" leads to "Does anyone depend on powered equipment or cold medicine?" Yes: "Switch to back-up", "Read label and gauge", "Hours left", "Half = move deadline", "Move or stay". A crossed-out flame sits beside the oxygen branch.
2. **The half-time bar.** A bar for a back-up time (example 3.3 hours) split in half: left half "decide and move", right half hatched "never plan to be here".
3. **Oxygen safety.** A bedroom from above: bed, concentrator, cylinder with a 1.5 m ring, crossed-out candle, stove, cigarette and aerosol, and a battery lamp.
4. **Insulin cool box section.** Insulated box, towel, wrapped insulin, ice packs each side with a gap, thermometer; a crossed-out arrow where insulin touches ice.
5. **Register page and runner map.** The blank table of section 11.2 with one filled line, beside a village map divided into runner patches with the care room at the centre.

## 22. Sources

Read this run:
- IDF, "Resources for Storing and Delivering Insulin During a Disaster" (media.idf.org, 2026 upload; a compilation that quotes US guidance, Ogle 2016, Kaufmann 2021 and a 2023 Cochrane review; those originals were not read). Read in full.
- NFPA oxygen safety tip sheet (hosted by Maine State Fire Marshal, downloaded 2026-04-28). Read in full.

From the earlier drafts and the source cache, as used in ch 2: the carbon monoxide and generator rules (CDC, summary only) and the food holdover times. Earlier drafts: D1 (`development/C03/C03-ch1-...`) section 7.2 and 16. No source on dialysis, ventilators, oxygen-cylinder capacities, infant formula or pacemakers was read; those parts are `[UNVERIFIED]`.

## 23. Verification notes

**Safety-critical numbers, first.**

| Item | Value in chapter | Status |
|---|---|---|
| Oxygen cylinder at least 1.5 m (5 ft) from heat, flames, electrical devices; no smoking or candles or wood stoves | Section 3 | Read this run in the NFPA tip sheet |
| Generator at least 6 m (20 ft) from windows, doors, vents | Section 3 | `[UNVERIFIED]` wording of the rule not confirmed against the page |
| Insulin never frozen; frozen insulin inactive; do not use | Section 8.3 | Read this run (IDF compilation) |
| Insulin: opened 15 to 30 deg C up to 28 days; unopened 2 to 8 deg C; above 30 deg C emergency use; gel bricks half to one day | Section 8.3 | Read this run (IDF; not checked against a label) |
| Dialysis dangerous in days | Section 6 | `[UNVERIFIED]` |
| Move at half the back-up time | Section 7.2 | A planning rule invented for this chapter, not a standard |
| Cylinder usable volumes (200, 400, 680 L) | Section 7.2 | Placeholders, `[UNVERIFIED]`; the person's cylinder governs |
| Device powers (40, 80, 100, 300 W) | Section 7.1 | Assumed, `[UNVERIFIED]` |
| Check intervals, 10 deg C and 35 deg C move thresholds, 7-day medicine supply | Sections 4, 10, 11, 12 | `[UNVERIFIED]` planning figures |
| Bank 2,040 Wh | Section 7.1 | Recomputed in `calc/ch08_calc.py` (assertion passes); assumptions are ch 5's |

**Arithmetic.** Re-run in `manuscript/C03/calc/ch08_calc.py` (output `ch08_calc.out.txt`): bank hours by device, batteries needed per day (about 14.1) and for 3 and 7 days (about 42 and 99), oxygen cylinder hours, cool box ice melt, boiling energy for one litre (0.105 kWh), turns per day, register round times and runners, carer shifts, vial lasting days, unit conversions. Not independently re-run.

**Count of `[UNVERIFIED]` items in this chapter:** about 24, marked in place.

**Not done.** No clinician has reviewed any part. No device was tested. No source on dialysis, ventilators, formula or implants was read. Specialists needed: a physician or nurse (all of sections 6 and 8 to 10), a pharmacist (cold-chain medicines), a paediatrician (section 9), an electrician (bank and generator cords), a fire officer (oxygen), a public health worker (register privacy).
