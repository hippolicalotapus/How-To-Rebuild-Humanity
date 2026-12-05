# D04 Chapter 4: Cells and batteries

Volume D04 Electrical Engineering and Electronics. Chapter status: complete draft, written 2026-12-05. Not reviewed by an electrician, a battery maker or a clinician. Not field tested. Numbers marked `[UNVERIFIED]` were not checked against a source in the writing run; see section 22. Every worked number in sections 5 to 15 was computed by `manuscript/D04/calc/ch04_battery_calc.py`; its output is `ch04_battery_calc.out.txt` beside it.

How other volumes are cited: A01, A03, A05, A07 and A09 by the chapter numbers of their fixed manuscript plans; A04, A06, A08, D01, D02 and D05 by volume only. Chapters of this volume are "ch 1", "ch 2" and so on.

Region: the source text was written for central Alberta (about 53 N, winter lows of -30 C and colder). Cold affects capacity, charging voltage, freezing and the siting of the bank, so sections 12 and 13 carry Alberta figures, labelled, and the way to re-derive them elsewhere.

## Purpose and when to use this chapter

Use this chapter when you must **choose, build, charge, protect and keep alive a battery bank**, or make a small primary cell for a signal or an instrument. A05 ch 9 tells a household how to keep a salvaged battery working; this chapter is the design level: how a cell works, how strong the electrolyte is, how to read state of charge, how to size and wire a bank, how to charge it in stages, what limits repair, and how to stay alive around acid, lead and hydrogen.

It does six jobs:

1. Explain how a cell makes a voltage, so the numbers in the tables make sense (section 5).
2. Give simple primary cells for signalling and instruments, made from scrap (section 6).
3. Give lead-acid cells in depth: types, state of charge, charging, equalising, sulphation, testing, repair and its limits (sections 7 to 11).
4. Design a bank and protect it: sizing, series and parallel wiring, fusing, siting and ventilation (sections 13 and 14).
5. Cover cold weather (section 12).
6. Cover nickel-iron and lithium packs as found objects, with the plain rules for not being hurt by them (section 16).

## 1. Do this first: the battery card

Copy and pin at every battery bank.

```
BATTERY CARD                              place ________  date ______
 1  EYE COVER. GLOVES. NO RINGS, NO WATCH. NO METAL ON THE TOP.
 2  NO FLAME, NO SPARK, NO SMOKING. Charging gives HYDROGEN.
    Air must move: vented box with a pipe to the outside, or a
    shed vented HIGH and LOW.
 3  Make the LAST connection away from the battery (to the frame or
    the far end of the negative cable). Break it FIRST.
 4  Every wire leaving the bank has a fuse AT THE BANK.
 5  ACID ON SKIN OR IN EYE: FLUSH WITH CLEAN WATER AT ONCE, 15
    MINUTES OR MORE, then get help. Do not rub.
 6  NEVER ADD WATER TO STRONG ACID. Acid into water, a little at a
    time, never the other way.
 7  Rotten-egg smell or hot case: DISCONNECT THE CHARGER, ventilate,
    keep away. Do not lean over the cells.
 8  Lead is poison. No eating, drinking or smoking while working.
    Wash hands. Children and animals keep out.
 9  Two people at any bank above 24 V or when lifting (15-25 kg
    per car battery).
10  WHERE IS THE MAIN SWITCH?  ________________________________
```

**If you do only three things:** fuse every wire at the battery, keep air moving where batteries charge, and keep the top clean and dry.

## 2. Safety warnings (read twice)

1. **A battery cannot be switched off.** A charged battery is live all the time, and its short-circuit current is hundreds to a thousand or more amperes (section 14.5). A spanner across the terminals melts and throws molten metal. A ring or watch strap touching a terminal and a frame welds and burns to the bone.
2. **Charging makes hydrogen and oxygen.** Hydrogen explodes in air from about 4% [from the source; UNVERIFIED against a standard] and a spark from a switch, a loose terminal or static is enough. A closed cupboard is a bomb with a long fuse (section 13).
3. **Acid burns skin and blinds.** Flush with water at once for 15 minutes or more (source figure; [UNVERIFIED] as to duration) and continue to flush while getting help. A03 gives the burn care. Acid on clothing eats it slowly; on concrete it etches.
4. **Lead is a slow poison.** Never burn old batteries, scrape lead dust, or let children handle plates. Do not eat or drink while working. Wash hands after (section 17).
5. **Sealed batteries are not safe from fire.** Overcharge, short circuit and heat can split a case and spray acid. AGM and gel batteries must never be equalised or charged above their limit.
6. **Frozen batteries burst.** Never charge a frozen battery. Thaw slowly in a cool room, then check for leaks and bulging.
7. **An alternator running into an open circuit makes a damaging voltage spike.** Never disconnect the battery of a running alternator or generator.
8. **Salt water, chlorine and rotten-egg gas.** Salt water in a charging bath, or a graphite electrode in salt solution, makes chlorine, which is poisonous. An overcharged or abused lead cell can give off hydrogen sulphide (rotten-egg smell). Leave the area, ventilate, switch off the charging at a distance if you safely can. D02 gives the chemistry.
9. **Unknown lithium packs can start a fire that water does not stop quickly.** Treat swollen, hot or damaged lithium cells as a fire hazard (section 16).
10. **Mixed old and new batteries, or different types, fail unevenly.** Do not mix them in one bank.

## 3. Prerequisites and cross-references

You need ch 1 (Ohm's law, power, series and parallel, internal resistance, isolation), ch 2 (wire, fuses and joints), and ch 3 for the hydrometer, voltmeter and ammeter methods used here. A05 ch 9 covers the household care routine; this chapter keeps the design material only. D02 gives acids, alkalis and electrolytes as chemicals; A03 gives the care of acid burns; A04 gives lead handling and recovery; A01 ch 7 gives first aid.

Used by: ch 6 (charging from a generator), ch 9 (charging station), ch 11 (charge controller), ch 12 (symptom tables).

## 4. Materials and tools, with substitutions

| Item | Standard | Substitute |
|---|---|---|
| Hydrometer (battery type) | glass float with scale | a small float made and calibrated (ch 3 section 11) |
| Voltmeter | digital or analogue | ch 3 galvanometer with multiplier |
| Ammeter | clamp or series | ch 3 shunt |
| Load for capacity test | resistor bank | 12 V lamps (headlight bulbs about 55 W each) |
| Distilled water | bought | melted clean snow, rainwater boiled and cooled, condensate from a clean still |
| Baking soda | bought | wood-ash lye is NOT a substitute for neutralising acid spills: use plenty of water and chalk or lime (A04) |
| Terminal grease | petroleum jelly | any non-conducting grease |
| Eye cover and gloves | safety glasses, rubber gloves | tight goggles from glass and leather; rubber or oiled leather |
| Battery box | ventilated, acid-resistant | wooden box lined with pitch, wax or plastic sheet; vented high and low |
| Fuse | rated cartridge | home-made fuse tested as ch 2 section 12 (low voltage only) |

## 5. How a cell works

A cell is two different conductors (electrodes) in a liquid or paste that conducts by moving ions (the electrolyte). Each electrode and the electrolyte exchange charge, and the difference between them is a voltage. Connecting a load lets electrons travel round the outside as the chemistry runs; charging forces the chemistry back. A cell's voltage is set by its materials, not its size. Its capacity (ampere-hours) is set by the quantity of active material. Current is limited by internal resistance, which rises with cold, with age and as charge is used.

| Cell | Voltage per cell (approx.) | Rechargeable | Note |
|---|---|---|---|
| Lead-acid | 2.0 to 2.1 V | yes | the workhorse |
| Zinc-carbon (Leclanche) | about 1.5 V [UNVERIFIED] | no | dry cell |
| Copper-zinc (Daniell, gravity) | about 1.1 V [UNVERIFIED] | no | wet cell, long steady service |
| Nickel-iron | about 1.2 V [UNVERIFIED] | yes | very long life |
| Lithium-ion | about 3.6 to 3.7 V [UNVERIFIED] | yes | hazardous when abused |

**Energy** is volts x ampere-hours. A 12 V, 100 Ah battery holds 1200 Wh nominal and gives 600 Wh if kept above 50% charge (calc B). Series connection adds volts; parallel adds ampere-hours (section 14).

## 6. Primary cells from scrap, for signalling and instruments

A primary cell cannot be recharged. It is useful for a telegraph line, a bell, a test lamp or an instrument where no mains or charger exists. It does not store the amount of energy needed to light a house. Two designs are practical.

### 6.1 Zinc-carbon (dry type)

1. Take a zinc can or cup (the case of a dead battery, or a zinc sheet rolled and soldered).
2. Place a carbon rod in the middle. Salvage rods from dead dry cells or arc-lamp carbons.
3. Pack round it a moist paste of carbon (powdered charcoal or graphite) mixed with manganese dioxide if you have it, and an ammonium chloride solution.
4. Seal the top with wax or pitch, leaving a vent for gas.
5. Voltage about 1.5 V [UNVERIFIED]. Several in series give 6 V (4 cells, calc L).

### 6.2 Copper-zinc wet cell (Daniell or gravity type)

1. A glass or glazed jar. A copper plate or spiral at the bottom, with a copper sulphate solution round it.
2. A zinc piece hung near the top in a weaker zinc sulphate or dilute salt solution. The heavier copper solution stays at the bottom.
3. Voltage about 1.1 V [UNVERIFIED]. Six in series give 6 V (5.5 cells, calc L, so use six).
4. Keep still. Do not shake; the two liquids must stay separate. Top up with water, replace the zinc as it wastes.

**Hazards.** Copper sulphate is poisonous and harmful to water life. Keep it from children, animals and drains. Zinc and sulphate solutions stain. Use glass, glazed ceramic or plastic, not metal, for the jar. D02 gives electrolyte chemistry and disposal. Ammonium chloride can irritate the eyes and lungs.

### 6.3 Using and maintaining primary cells

Test each with the voltmeter; a cell that reads well open but drops under load is weak. Replace all cells in a series set together. Keep the cells in a wooden tray, not in a closed box; they can leak and gas. Record the date and voltage.

## 7. Lead-acid cells in depth

### 7.1 Construction

Each cell has lead dioxide positive plates and spongy lead negative plates, separated by insulating sheets, in dilute sulphuric acid. A 12 V battery has six cells in series in one case. When discharging, both plates turn into lead sulphate and the acid is used up, becoming weaker. When charging, the reaction runs back and the acid strengthens. This is why **the strength of the acid (specific gravity) shows the state of charge** and why a battery left discharged sulphates (section 10).

Plates: starting batteries have thin plates for high short bursts and are damaged by deep discharge. Deep-cycle batteries (golf cart, marine, forklift) have thicker plates and last far longer in this service. Sealed AGM and gel batteries cannot be topped up and are damaged by overcharge.

### 7.2 Types and where to find them

| Type | Use | Notes |
|---|---|---|
| Starting (car, truck) | short bursts | weak when deeply discharged; use lightly |
| Deep cycle (golf cart, RV, marine, forklift) | best for storage | plenty of abandoned units |
| Telecom and UPS sealed (AGM, gel) | good | often 12 V 7 to 100 Ah; maintenance-free but not for abuse |
| Wet flooded | can be reconditioned | needs water topping |

Avoid swollen, cracked or leaking batteries and any that has frozen (bulged case). A battery with a dull rattle or loose lead flakes in the bottom of the case is shedding plate material; it is near its end.

### 7.3 State of charge: voltage and hydrometer

Rest the battery for about 4 hours with no charging or load, then measure.

| Rest voltage (12 V flooded) | approx. charge | specific gravity |
|---|---|---|
| 12.7 V or more | 100% | 1.265 |
| 12.4 V | 75% | 1.225 |
| 12.2 V | 50% | 1.190 |
| 12.0 V | 25% | 1.155 |
| below 11.9 V | nearly flat | 1.120 |

Sealed AGM and gel read about 0.1 to 0.2 V higher. Voltage under load or charge means nothing for this table. A rule of thumb ties the two columns: open-circuit voltage per cell is about the specific gravity plus 0.84 [rule of thumb, UNVERIFIED]. Check: SG 1.265 gives 2.105 V per cell, 12.63 V for six; 1.225 gives 12.39 V; 1.190 gives 12.18 V; 1.155 gives 11.97 V (calc A). They agree with the table to about 0.05 V.

**Hydrometer correction.** Specific gravity reads lower when hot and higher when cold; a figure of about 0.004 per 11 C is commonly quoted [UNVERIFIED]. A reading of 1.240 at 35 C is about 1.244 at 25 C (calc M). Read in the cell, never from a battery just off charge.

**Spread between cells.** Read every cell. If one cell is more than about 0.05 lower than the others, it is failing [threshold UNVERIFIED, from general practice]. That cell limits the whole battery.

### 7.4 Rules

1. Do not routinely discharge below about 50% (12.2 V). Occasional deeper discharge is survivable but costs life.
2. Recharge soon. A battery left discharged sulphates and loses capacity permanently.
3. Do not mix old and new batteries, or types, in a bank.
4. Keep AGM and gel at or below about 14.4 V.

## 8. Charging in stages

### 8.1 Stages for a 12 V flooded battery

| Stage | Voltage | What happens |
|---|---|---|
| Bulk | current limited, up to about 14.4 to 14.8 V | most of the charge goes in at the maximum current |
| Absorption | held at 14.4 to 14.8 V | current falls as the battery fills; hold until current is small |
| Float | 13.5 to 13.8 V | holds a full battery at full charge |
| Equalise (flooded only) | about 15.5 V, a few hours | remixes the acid, pushes the weak cells up, reduces sulphation |

Sustained 15 V or more boils the electrolyte. At 2.4 V per cell, six cells need 14.4 V (calc K); the equalising voltage is a controlled excess.

### 8.2 Charging rate

About 10% of the ampere-hour rating: 100 Ah, about 10 A. Faster heats the battery. A 100 Ah battery 50% discharged needs about 58.8 Ah of input at 85% charge efficiency [efficiency UNVERIFIED], so about 5.9 hours at 10 A, plus the slow absorption tail: 5 to 8 hours total, as the source says (calc E). A bigger charger does not shorten the last hours much.

### 8.3 Temperature compensation

The charging voltage must rise as the battery cools and fall as it warms: about 0.02 to 0.03 V per C for a 12 V battery [source: approximate]. From 14.4 V at 25 C (calc F):

| Battery temperature | charge voltage (12 V, 0.025 V/C) | range for 0.02 to 0.03 |
|---|---|---|
| 25 C | 14.40 V | 14.40 |
| 0 C | 15.03 V | 14.90 to 15.15 |
| -20 C | 15.53 V | 15.30 to 15.75 |
| -30 C | 15.78 V | 15.50 to 16.05 |

The source gives roughly +1 V at -20 C against 20 C, which agrees. Controllers with a temperature sensor do this for you. Without one, charge a cold battery a little higher and watch for heat; stop if the case is too hot to hold. Do not use the higher values on AGM or gel without the maker's limits.

### 8.4 Equalising (flooded only)

1. Disconnect loads, inverters and electronics; they can be damaged at 15.5 V.
2. Ventilate (section 13); gassing is heavy.
3. Charge at about 15.5 V for a few hours, checking the gravity of each cell hourly.
4. Stop when gravity stops rising in every cell, or if the case is too hot to hold, or if any cell boils violently.
5. After charging, top up with distilled water to about 6 mm above the plates.
6. Never equalise AGM or gel.

### 8.5 Charging from a generator or panel

A generator-powered charger or a car alternator with a regulator works (ch 6). Panel charging needs a controller (ch 11; A05 ch 9). A 100 W panel into a 12 V battery at 14.4 V gives about 6.9 A at best (calc N).

## 9. Maintenance

1. **Electrolyte monthly.** Plates must be covered. Top up only with distilled water, melted clean snow or boiled-and-cooled rainwater. Never tap or well water. Never add acid.
2. If plates are exposed, add just enough water to cover them before charging (exposed plates sulphate and can spark). After charging, fill to the bottom of the fill neck or about 6 mm above the plates. Overfilling before charging makes electrolyte bubble out and corrode.
3. Keep the top clean and dry. Acid dust across the top slowly discharges the battery. Wipe with baking soda in water (about a tablespoon per cup) and then clean water, keeping it out of the cells.
4. Clean terminals with a wire brush, tighten, coat with grease.
5. Log voltages and dates. A falling trend means the battery is dying.

| When | Do |
|---|---|
| Weekly | log resting voltage; look for heat, smell, leaks |
| Monthly | water (flooded), clean top, tighten clamps |
| Each autumn | full charge, equalise (flooded), insulate box, check ventilation |
| After any storm | inspect wiring, fuses, controller |
| Each spring | capacity test; retire weak units |

## 10. Sulphation, capacity loss and testing

### 10.1 Sulphation

Lead sulphate formed on discharge is soft at first and reverses on charging. If a battery stays discharged, the sulphate hardens into large crystals that do not reverse, and capacity is permanently lost. Signs: battery will not accept charge, charges to a high voltage at low current, voltage collapses under load, one or more cells show low gravity. Remedy: slow charge at a low rate, equalise (flooded). Where the plate is badly sulphated, recovery is partial at best.

### 10.2 Capacity test

1. Fully charge, then rest 4 hours; note the voltage.
2. Connect a steady load of about 5% of the rated ampere-hours in amperes (100 Ah, 5 A; a 60 W 12 V lamp or equivalent). Measure the current.
3. Time how long until the battery reads 11.5 V under load.
4. Capacity is about amperes x hours. 5 A for 14 hours is 70 Ah, 70% of a 100 Ah rating (calc D). Below 50 to 60% of rating, use it for light duties only.
5. Recharge at once. Test in a warm room; cold gives falsely low results.

### 10.3 Internal resistance from sag

With a known load current, measure the open-circuit voltage then the voltage under load. r = (V_open - V_load) / I. A battery at 12.60 V open and 12.00 V at 20 A has r = 0.030 ohm and an ideal short-circuit current of 420 A (calc I). A large bank with r = 0.008 ohm would pass 1575 A. Internal resistance rises as the battery ages and as it cools, and is a good early sign of failure.

## 11. Repair, rebuilding and its limits

What a community electrician can and should do:

- **Water, cleaning, tightening, charging, equalising**: always.
- **Replace a bad battery in a bank**: yes, but never mix old and new; replace the whole parallel string or the whole series set.
- **Bypass a dead cell** in a series string by a heavy link: not recommended; the battery then runs at reduced voltage and the other cells are over-stressed at charging.
- **Replace plates or cast new plates**: involves molten lead, lead fumes and acid. It is a trained job (A04, D01). Do not melt lead indoors or without a fume exhaust; do not breathe it. This chapter does not describe lead casting.
- **Rebuilding a cell from salvaged plates**: possible in principle, rarely worth the hazard. Prefer swapping whole usable batteries.
- **Chemical additives and "desulphators"**: no proven recovery from this chapter's sources; treat claims with suspicion [UNVERIFIED].

**Scrapping.** Mark scrapped batteries, store them upright, dry and labelled, away from children and drains. Lead recovery only with proper skill (A04, D01). Spilled acid: flood with water, neutralise surfaces with baking soda, never pour acid on the ground near a well.

## 12. Cold weather

### 12.1 Freezing points of the electrolyte

| State of charge | approx. freezing point |
|---|---|
| 100% | about -57 C |
| 75% | about -37 C |
| 50% | about -27 C |
| 25% | about -17 C |
| 0% | about -9 C |

Approximate; flagged uncertain in the source [UNVERIFIED]. Central Alberta winters regularly reach -30 C and colder, so: keep batteries well charged, below 50% they are at real risk on a cold night. Use an insulated, ventilated box in a sheltered spot, off the ground and away from living areas (never in bedrooms or sealed closets). A battery on bare concrete or ground chills fastest. Do not charge a frozen battery. Thaw slowly and check for leaks and bulging.

### 12.2 Capacity in the cold

At -20 C a battery gives roughly half its rating [source; UNVERIFIED]. That affects sizing: a bank sized for 3 days of use at 12 V and 50% depth to carry 1500 Wh per day needs 750 Ah in the warm; if it must be left cold the same bank gives half, so it would need 1500 Ah (calc C). Cheaper than doubling the bank is insulation and a little warmth: a box with 100 mm of dry insulation and the battery's own heat holds it well above freezing in many cases [UNVERIFIED].

### 12.3 Re-deriving elsewhere

For a different region: take the lowest air temperature you expect, find from the table in section 12.1 the lowest state of charge at which the electrolyte still stays liquid at that temperature, and set your reserve so the bank can never fall below it. Test the capacity of a sample battery in the cold season, with the method of section 10.2, and record the loss.

## 13. Siting and ventilation

1. Keep batteries in an insulated, ventilated box, off the ground, away from living and sleeping spaces.
2. No spark sources in the box: put switches, relays and fuses outside the top of the box, or in a separate sealed compartment above the cells (hydrogen is lighter than air).
3. Vent high, with a pipe to the outside, and give an inlet low. Do not seal.
4. Keep a tray under flooded batteries to hold a leak.

### 13.1 How much air

Hydrogen from fully gassing overcharge: each ampere-hour of gassing current produces about 0.457 litre of hydrogen per cell, from Faraday's law (96485 C per mole of electrons, two electrons per hydrogen molecule, 24.5 L per mole near 25 C) [constants standard; the gassing fraction is the worst case, calc G]. A six-cell, 12 V battery therefore makes up to 2.74 L of hydrogen per ampere-hour, if every ampere gassed. Dividing by the allowed fraction of hydrogen in air gives the airflow. To hold hydrogen at 1% (a quarter of the 4% lower limit):

| Charging current into one 12 V battery | worst-case hydrogen | air needed to stay below 1% |
|---|---|---|
| 2 A | 5.5 L/h | 0.55 m3/h |
| 5 A | 13.7 L/h | 1.37 m3/h |
| 10 A | 27.4 L/h | 2.74 m3/h |
| 20 A | 54.8 L/h | 5.48 m3/h |

Scale with the number of batteries charging at the same time (current is the same in series; in parallel each battery takes its share). Example: four batteries each charging at 10 A in a sealed 1 m3 box reach 4% in 0.36 hour, about 22 minutes (calc H). **Never let a charging bank stand in a sealed space.** The 1% target is my safety margin and the 4% limit comes from the library source, neither verified [UNVERIFIED]; use the table only to see the order of magnitude, and build in extra opening area.

## 14. Designing a bank

### 14.1 Method

1. List the daily load in watt-hours (ch 1 section 8; A05 ch 9 budget).
2. Choose the days of autonomy (days with no charging): at least 2 to 3 for solar in central Alberta winter [practice, UNVERIFIED].
3. Choose the depth of discharge: 50% for lead-acid.
4. Ah = daily Wh x days / (depth x system V). Example: 1500 Wh/day, 3 days, 50%, 12 V: 750 Ah; at 24 V: 375 Ah (calc C). Higher voltage halves current and cable size.
5. Add margin for cold if the box will not be kept warm (section 12.2).
6. Check the charger can recharge the bank: a 750 Ah bank at 10% rate needs 75 A.

### 14.2 Series and parallel

- Parallel (same polarity together): same voltage, more capacity. Use equal-length cables from each battery to the common point.
- Series: voltage adds (two 12 V give 24 V). All batteries in a series string must be matched in age and capacity.
- With three or more parallel strings, fuse each string: a shorted battery is otherwise fed by all the others.
- Keep to three or four parallel strings at most; large banks of mixed old batteries fail unevenly.
- Joining unequal batteries: two batteries at 12.6 V and 12.0 V, each 0.01 ohm, joined, pass 30 A between them (calc J). Charge or rest to equal voltage before closing the link.

### 14.3 Fusing and disconnect

Put the main fuse close to the positive terminal and a disconnect switch (or an easily pulled fuse) on the main cable. The fuse must be rated for d.c. at the bank voltage and for the fault current of section 14.5 (ch 2 section 12.4). Fuse each string, each load circuit and each charge source.

### 14.4 Cables

Size by ch 2: current, drop 3% or less, and joint quality. At 12 V a 3% drop is only 0.36 V; for a battery to a distant load, move the battery or raise the voltage. Short and equal cables to each battery.

### 14.5 Fault current

I_fault = V_open / R_total (ch 2 section 6.4). A 12.6 V battery with 0.008 ohm internal resistance and 0.004 ohm of cable gives 1050 A. That is why the fuse sits at the battery, and why the bank's disconnect must be able to open that current or be used only with the loads switched off.

## 15. Standard, resource-constrained and emergency variants

- **Standard**: deep-cycle batteries in a vented insulated box, a temperature-compensated charger, rated fuses and a disconnect, a hydrometer and a meter.
- **Resource-constrained**: salvaged starting and deep-cycle batteries, tested by section 10.2; a hand-made fuse tested at 12 V; a vented wooden box; a lamp as the load for testing.
- **Emergency**: one battery, one fuse, a lamp. Charge from the best source you have, with a series lamp or resistor to limit current; check the temperature by hand and the smell. Keep it above 50% and above freezing.
- **Last resort**: primary cells (section 6) for signals only.

## 16. Nickel-iron, lithium and other found objects

### 16.1 Nickel-iron

Nickel-iron cells have a long life and tolerate abuse. They use a strong alkali (potassium hydroxide) electrolyte. Caustic burns skin and eyes: flush with water at once; do not mix with lead-acid equipment (acid and alkali make heat). Their voltage is lower per cell (about 1.2 V [UNVERIFIED]) and they need more cells for 12 V (ten), a higher charging voltage and a different charging rule. If you find a bank, keep it separate and follow its marked ratings. Do not use the lead-acid state-of-charge table.

### 16.2 Lithium packs (tool packs, laptop packs, e-bike packs)

Lithium-ion packs hold much energy in little space. They also burn if over-charged, over-discharged, crushed, shorted or heated. **Rules:**

1. Do not charge a lithium pack of unknown type or condition. Do not charge a swollen, hot, dented or leaking pack. Isolate it outdoors, on a non-flammable surface, away from buildings.
2. Charge only with the pack's own protection circuit and a charger made for it. Typical limits are about 4.2 V per cell charge maximum and about 3.0 V per cell discharge minimum [UNVERIFIED; check the pack].
3. Never short a pack. Fuse its output.
4. Keep packs away from the lead-acid bank and its charger; they need a different charging voltage.
5. A lithium fire is fought with large quantities of water to cool it, from a distance, outdoors, accepting that it may burn for a long time; sand to smother small cells [UNVERIFIED]. Keep people away, as the cells can vent and flare.
6. Do not open a pack to reuse cells unless you can test every cell and charge each cell individually.

The source text allowed salvaged lithium only if a safe procedure could be given. This chapter gives no procedure for charging unknown lithium cells. Use them for what they are marked for, with their own charger, or leave them.

## 17. Lead and acid hygiene

1. Wash hands and face after handling batteries; do not eat, drink or smoke while working; change clothes after cleaning cases.
2. Do not scrape, sand, burn or grind lead; this makes fine dust and fumes. Wet-clean lead dust with a damp cloth; do not sweep dry.
3. Keep children, pregnant people and animals away from lead work; they are the most sensitive [general knowledge; A03].
4. Dispose of used acid and lead only as D02 and A04 describe; never into a well, stream or garden.
5. Spills: contain, dilute with plenty of water, neutralise surfaces with baking soda; do not neutralise with lye in a hurry (heat). Clean up with gloves.
6. Store batteries upright in a tray, away from food and water.

## 18. Inspection and tests

| Test | Pass |
|---|---|
| Visual | no bulges, cracks or leaks; terminals clean; top dry |
| Rest voltage | 12.6 V or more when full, falling slowly |
| Cell gravity | all cells within about 0.05 |
| Capacity | at least 60% of rating; light duty only below |
| Charge at float | 13.5 to 13.8 V; case cool |
| Internal resistance | no more than about double the new value |
| Ventilation | air moves; no smell of gas |

## 19. Failure modes and troubleshooting

| Symptom | Likely cause | What to try |
|---|---|---|
| Will not hold charge | sulphation, dead cell | slow charge; equalise (flooded); replace if one cell is low |
| Voltage drops fast under load | worn plates, poor connections | clean and tighten; capacity test |
| Rotten-egg smell, hot case | overcharging | disconnect the charger, ventilate, check the controller |
| Swollen case | overcharge or freezing | do not use; replace |
| White powder on terminals | corrosion | clean (section 9) |
| Big difference in cell gravity | failing cell | equalise; if not corrected, near end of life |
| Water use high | overcharge | lower the charging voltage; check temperature compensation |
| Battery hot at float | high voltage or a shorted cell | reduce voltage; test cells |
| Parallel strings unequal | different age | rest and equalise; replace the weakest |
| Burning smell at terminals | loose joint | disconnect at the bank, remake |

## 20. Quick-reference tables

State of charge: section 7.3. Charge stages: section 8.1. Temperature compensation: section 8.3. Freezing: section 12.1. Hydrogen and ventilation: section 13.1. Bank sizing: section 14.1. Formulas: Wh = V x Ah; Ah = Wh x days / (depth x V); r = (V_open - V_load) / I; I_fault = V_open / r_total.

## 21. Figure list

1. A lead-acid cell: plates, separators, electrolyte level, with discharge and charge directions.
2. Daniell cell in a jar: copper at the bottom, zinc at the top, two liquids.
3. State-of-charge graph: rest voltage and specific gravity against percentage charge.
4. Battery box in section: insulated, vent pipe high, inlet low, tray, fuse above.
5. Bank wiring: two parallel strings, equal-length cables, string fuses, main fuse and disconnect.
6. Capacity test set-up: battery, lamp load, ammeter, voltmeter, timer.
7. Hydrometer reading: float in cell, scale, how to hold at eye level.
8. Charging stages: voltage and current against time, bulk, absorption and float.

## 22. Verification notes

**Sources folded in:** library Vol 5 ch 3 sections 5.1 to 5.9 (types, state of charge table, rules, maintenance, winter, safety, wiring a bank, capacity test, troubleshooting, schedule) and section 2.5 (power budget); `development/D04/D04-ch1-...md` section 9 (fault current); ch 1 of this volume (internal resistance and short-circuit current). Faraday's law and ideal gas volume for the hydrogen figures are standard constants (96485 C/mol; 24.5 L/mol).

**Safety-critical items for the verifier, first:**

1. Section 13.1: the 4% lower flammable limit of hydrogen and the 1% working target are carried from the source and from my margin; no standard was read. The airflow figures are worst-case estimates, not a ventilation design.
2. Sections 7.3, 8.1, 8.3: the voltage and gravity tables and the temperature compensation figure (0.02 to 0.03 V per C) are from the source and were not compared with a battery maker's data. The relation of cell voltage to specific gravity (plus 0.84) is a rule of thumb. The hydrometer temperature correction (0.004 per 11 C) is from memory.
3. Section 12.1: freezing points by state of charge are from the source and flagged approximate there; capacity of about half at -20 C is also from the source.
4. Section 2 item 3 and card line 5: 15 minutes of eye flushing, carried from the source. Must agree with A03.
5. Section 5: nominal voltages for zinc-carbon, Daniell, nickel-iron and lithium cells are from memory.
6. Section 16.2: lithium charge and discharge limits and the fire-fighting advice are from memory and not read from any source. Reviewer to confirm or remove.
7. Section 7.3: the 0.05 gravity spread threshold, and section 12.2 insulation and warmth claims, are my judgement.
8. Section 8.2: charging efficiency 85%.
9. Section 14.1: days of autonomy.
10. Section 6: primary cell designs were not built or tested here.

**Not done:** specialist review; a second person's re-run of the script; a bench test of any cell, bank or charging scheme; a reader walk-through.
