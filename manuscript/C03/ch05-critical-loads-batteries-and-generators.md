# C03 Chapter 5: Critical loads, batteries and generators: counting energy and spending it well

Volume C03 Chapter 5: Critical loads, batteries and generators: counting energy and spending it well. Chapter status: complete draft, written 2026-12-05 by task T3. Not reviewed by a specialist. No procedure in this chapter has been tried by the writer. All arithmetic was re-run in code (`manuscript/C03/calc/ch05_calc.py`, output `ch05_calc.out.txt`). One web fetch (the US CDC power-outage page) was attempted this run and was refused, so every generator and carbon monoxide figure below rests on pages recorded earlier in `registers/SOURCE-CACHE.md` or on the earlier draft, and is marked `[UNVERIFIED]` where it matters. Every household load, efficiency and battery figure is an assumed planning value.

## Purpose and when to use this chapter

Use this chapter when the grid is down and you hold a limited store of energy: a few batteries, a tank or two of fuel, a generator, some ice. The commonest mistake in an outage is to run everything for one day and have nothing left on day two. This chapter shows how to:

- tell **power** (how fast energy is used) from **energy** (how much there is);
- list what you run, rank it, and serve the most important loads last to fail;
- size a battery bank and say how many days it will last;
- run a generator so that fuel lasts, and so that it does not poison or electrocute anyone;
- charge and wire small things by hand power and low-voltage cable;
- test, maintain and troubleshoot all of it.

It does not teach wiring a generator into a house, and it does not teach mains installation. Those need a licensed electrician (section 1, rule 3). It is used with chapter 2 (the first hour and day), chapter 6 (water, heat, food, light), chapter 8 (people on medical equipment) and chapter 9 (pooling a generator across a community).

## 1. Safety warnings first

> **These kill more people in outages than the outage does. Read them before anything else.**
>
> 1. **Carbon monoxide (CO).** Engine exhaust, and the smoke of any stove, lamp, heater or charcoal fire, contains carbon monoxide: a gas with no smell, colour or taste. It builds up in minutes. Never run a generator, vehicle, charcoal or camp stove, lantern or gas oven inside a house, garage, shed, porch, tent, basement, crawl space or any enclosed or partly enclosed space, **even with doors and windows open**. Symptoms: headache, dizziness, weakness, nausea, vomiting, chest pain, confusion, drowsiness; sleeping people may die without waking. **If anyone has these symptoms while anything is burning: everyone out into fresh air at once, switch the engine or fire off, count heads, do not go back in until the room has been aired for a long time, and call emergency services if you can.** A person who has been poisoned needs a clinician even after they feel better (A01 ch 6, A05 ch 5).
> 2. **Siting a generator.** Outdoors only, on level ground, in the open air, with the exhaust pointing away from the house and from neighbours, at least **6 m (20 ft) from any window, door or vent**, further and downwind if you can `[UNVERIFIED: the distance comes from a US health-agency page read as a summary; the wording of the rule was not confirmed against the page text]`. A spot under a roof overhang, in an open garage door, in a car port or against a wall is indoors for this purpose. Put a barrier or rain cover on a frame beside it, never over the exhaust. Fit a **battery-powered CO alarm** in every sleeping area and test it (section 11); it is a back-up and never a licence to run an engine near the house.
> 3. **Never back-feed.** Never plug a generator into a wall socket, and never make a cord with a male plug on both ends. The current runs backwards along the street lines, can kill a line worker or a neighbour who thinks the line is dead, and wrecks the generator when the grid returns. Plug each appliance into the generator with an outdoor-rated extension cord in good condition. A proper **transfer switch** (a switch that makes it impossible to connect the house to the generator and the grid at the same time) must be fitted by a licensed electrician (A05 ch 9). Do not wire one yourself from this chapter.
> 4. **Fire and fuel.** Stop the generator and let it cool before refuelling. Petrol (gasoline) vapour runs along the ground to a pilot light or a spark. Store fuel only outdoors in approved, sealed, labelled containers, in a shed away from the house and from ignition, never in the living space (A05 ch 10). Keep a bucket of sand or water and a fire extinguisher within reach of both fuel and generator.
> 5. **Batteries.** Lead-acid batteries give off hydrogen while charging, which explodes on a spark: ventilate, no flame, no smoking, no loose metal on the terminals. The acid burns skin and eyes: eye protection and water close by. **A short circuit across a battery** can melt a spanner, weld a ring and start a fire in a second. Every battery bank needs a fuse in the line close to the battery (section 8). Remove rings and watches before working near terminals.
> 6. **Electric shock.** Mains voltage (120 V or 230 V, from a generator or an inverter) can kill. Never touch a generator or cord with wet hands or while standing in water; keep sets dry under a cover that does not trap exhaust; keep children and animals away. Do not open a generator or an inverter case, and do not open a meter box (A05 ch 9). Every fallen or sagging line is live (ch 2).
> 7. **People who depend on a machine or cold medicine** come first, before any ranking in this chapter. Chapter 8 and chapter 2 section 6 give the plan; the numbers here are arithmetic examples, never a statement about a real device. The person's label and clinician rule.
> 8. **Oxygen and flame.** A person using oxygen must not be near a candle, a stove or a smoker; keep cylinders and tubing at least 1.5 m (5 ft) from any flame or heater (NFPA tip sheet, recorded in the cache).

## 2. Prerequisites and cross-references

- **Needs:** pencil, paper, a calculator or the habit of long multiplication (A07 ch 2), and your appliance labels. Units and time: A07 ch 4. How electricity works in plain terms: A07 ch 7.
- **A volumes:** A05 ch 1 (power planning), ch 5 (stoves and carbon monoxide), ch 9 (small electricity, batteries, wiring, generators, lightning), ch 10 (engines and stored fuel); A01 ch 5 and ch 6 (light, heating safely); A10 (Vol 10) ch 2 (conversion tables).
- **This volume:** ch 2 (the first hour and day), ch 6 (ice and food, water, heat and light), ch 7 (power for radios), ch 8 (medical loads), ch 9 (pooled generators), ch 11 (materials), ch 12 (cards and forms).
- **If the cause is a pulse,** spare batteries, chargers and small inverters you want to survive are protected by chapter 4; chapter 3 explains why a household cannot count on any one item. A bank that is connected to long cables and a generator is not protected by anything in this chapter.

## 3. Triggers: when to use this chapter

- The grid is out and the utility cannot give a return time, or gives one that keeps moving.
- You hold or can get a generator, batteries, an inverter or a solar panel, and you must decide what to run.
- Someone in the house depends on powered equipment (go to chapter 8 at once, then return here for the arithmetic).
- A warning (a storm forecast, a news item, chapter 1's warning signs) arrives before the lights go out: do sections 5 and 6 now, while it is easy.

## 4. Principles

1. **Energy runs out, power does not.** Power is measured in watts (W): the rate. Energy is measured in watt-hours (Wh), or kilowatt-hours (kWh, 1 kWh = 1,000 Wh): the amount. Energy = power x time. A 100 W bulb on for 10 hours uses 100 x 10 = 1,000 Wh = 1 kWh. Batteries and fuel tanks hold energy.
2. **Heat is the expensive load.** Making heat from electricity takes hundreds to thousands of watts. Lights, a radio and a phone charger take a few watts to tens of watts. Make heat by fire (with a chimney, A05 ch 5), sun, or a vented stove, and keep electricity for what only electricity does: light, communication, pumps, controls and medical machines.
3. **Rank loads by what happens if they stop,** not by habit. The ranking is the tier list in section 6.
4. **A small generator is wasteful when lightly loaded.** It burns far more fuel per unit of energy at low load. Run it hard for a few hours to fill a battery, then stop it (section 9).
5. **Batteries wear,** and a lead-acid battery discharged deeply and often lasts far fewer cycles. Plan to use no more than about half the nominal energy `[UNVERIFIED planning rule]`.
6. **Cold stored as ice is a free battery** (ch 6). So is a full water tank on a hill (A06 Vol 6 ch 4).
7. **Hazards add.** A cold house, a generator, candles and a tired household together kill; the rules in section 1 matter more than any figure in the tables.

## 5. Tools: the load inventory and how to measure

**5.1 The load inventory sheet (blank form in section 19; also ch 12).** For each appliance write: name, label watts (or volts x amps = watts), hours used per day, watt-hours per day (W x h), whether it has a start-up surge, and its tier. Do this **now**, before the outage; it takes an hour with a pencil and every later decision depends on it. Motors (pumps, compressors, freezers) draw several times their running watts for a moment at start. The surge multiple is on the label, or must be measured; an assumed factor of 3 is used below as an example only `[UNVERIFIED]`.

**5.2 Plug-in energy meter.** A cheap meter between wall and appliance reads watts and watt-hours directly. Use it on the refrigerator for a full day: the label is a test-lab figure, not your kitchen.

**5.3 If you have no meter: the timed battery test.** Run the load from a known fully charged battery and inverter for a measured time; charge the same battery back with a known current for a known time (amp-hours, Ah, = amps x hours); energy used = volts x amp-hours charged back. Accuracy is plus or minus 20 percent at best `[UNVERIFIED]`. Keep a margin.

**5.4 Voltmeter.** A battery's resting voltage (no load or charge for several hours) gives a rough fullness. The exact voltage-to-charge table differs by make and is not printed here `[UNVERIFIED]`; use the maker's sheet, or build your own table with the bank test in section 11.

**5.5 Hydrometer** (for flooded lead-acid cells): a glass tube that draws up a little acid and floats a scale, giving charge state by acid density. Acid is corrosive: eye protection, run-off into a bowl, never over the floor.

**5.6 Thermometers.** An appliance thermometer in the refrigerator and in the freezer (ch 6).

## 6. The load inventory and the tiers

**Table 1: example load list (every load ASSUMED; replace by your labels).**

| Tier | Load | Watts | Hours/day | Wh/day |
|---|---|---|---|---|
| 0 | Oxygen concentrator (example only) | 300 | 24 | 7,200 |
| 1 | LED lamps, 3 x 5 W | 15 | 5 | 75 |
| 1 | Radio | 3 | 4 | 12 |
| 1 | Phone and radio charging | 30 | 1 | 30 |
| 2 | Well pump, running watts | 750 | 1 | 750 |
| 3 | Refrigerator (about 1.0 kWh/day on its label) | 1,000 | 1 | 1,000 |
| 3 | Chest freezer (about 0.8 kWh/day) | 800 | 1 | 800 |
| 4 | Furnace or stove blower | 250 | 10 | 2,500 |

**What the tiers mean.**

- **Tier 0: life support.** Powered medical equipment. Planned with the clinician (ch 8); never traded away for a lower tier.
- **Tier 1: light, news and a call for help.** Lamps, radio, phone charging (ch 7). Tiny loads that make everything else safer.
- **Tier 2: water.** Pump running in one batch a day into a tank (ch 6, A06 Vol 6 ch 4).
- **Tier 3: cold food.** Refrigerator and freezer. Often better replaced by ice (ch 6).
- **Tier 4: comfort and heat controls.** A blower on a furnace or stove. Large, long and optional if a fire can be lit safely.

**Table 2: daily energy if you serve everything up to a tier (script).**

| Served through tier | Cumulative Wh/day | kWh/day |
|---|---|---|
| 0 | 7,200 | 7.20 |
| 1 | 7,317 | 7.32 |
| 2 | 8,067 | 8.07 |
| 3 | 9,867 | 9.87 |
| 4 | 12,367 | 12.37 |

**Reading Table 2.** The oxygen concentrator alone, 7.2 kWh a day, is more than every other load up to tier 3 together. A household with such a person must plan for it first, with the clinician, or move the person (ch 8). The sizing tables below therefore leave tier 0 out and treat it separately. Tiers 1 to 4 together use 5,167 Wh a day in this example.

**How to build your own list in ten minutes.** Walk the house with the sheet. Write every plug, every hard-wired thing (furnace, pump) and every battery charger. Cross out what you could do without or by hand (a kettle, a toaster, a dryer: heat loads that fire does better). Mark the tier of what is left. Add the Wh/day. Then count the days you want to cover and multiply: that is the energy store you need.

## 7. Battery banks: sizing and autonomy

**7.1 Formulas (run in the script).**

- Battery nominal energy (Wh) = volts x amp-hours. A 12 V, 100 Ah battery holds 12 x 100 = 1,200 Wh.
- Usable alternating-current (AC) energy (Wh) = nominal x depth of discharge (the fraction you allow to be used, DoD) x inverter efficiency. Assumed DoD 0.5 and inverter efficiency 0.85 `[UNVERIFIED]`. One battery: 1,200 x 0.5 x 0.85 = 510 Wh.
- Autonomy (days) = usable Wh divided by Wh used per day.

**Table 3: bank size (12 V, 100 Ah each, lead-acid, DoD 50 percent, inverter 0.85; ASSUMED).**

| Batteries | Nominal Wh | Usable DC Wh | Deliverable AC Wh |
|---|---|---|---|
| 1 | 1,200 | 600 | 510 |
| 2 | 2,400 | 1,200 | 1,020 |
| 4 | 4,800 | 2,400 | 2,040 |
| 8 | 9,600 | 4,800 | 4,080 |

**Worked example.** Four batteries: 4 x 1,200 = 4,800 Wh; half of that 2,400 Wh; through the inverter at 0.85, 2,040 Wh at the socket. A 300 W concentrator would run for 2,040 / 300 = 6.8 hours: batteries alone cannot carry a medical load for a night, still less for days. A load that runs on 12 V direct (LED lamps, a 12 V radio) skips the inverter and gains about 15 percent.

**Table 4: autonomy, four batteries and eight (tier 0 not included).**

| Tiers served | Wh/day | Days on 4 batteries | Days on 8 batteries |
|---|---|---|---|
| 1 only | 117 | 17.4 | 34.9 |
| 1 and 2 | 867 | 2.4 | 4.7 |
| 1 to 3 | 2,667 | 0.8 | 1.5 |
| 1 to 4 | 5,167 | 0.4 | 0.8 |

**What to take from it.** A bank that serves lights, radio and phones lasts over two weeks. Add the pump and it is two days. Add the refrigerator and freezer and it is under a day. Add the blower and it is under half a day. **Refrigeration and heat empty a bank. That is why heat comes from fire and cold from ice, and the battery keeps the small loads** (figure C03-F01).

**Table 5: effect of depth of discharge (four batteries, tier 1 only).**

| DoD | Usable AC Wh | Days |
|---|---|---|
| 30 percent | 1,224 | 10.5 |
| 50 percent | 2,040 | 17.4 |
| 80 percent | 3,264 | 27.9 |

Going deeper gives more days now and shortens battery life; the cycle-life figures were not sourced and are not given `[UNVERIFIED]`. In a real emergency you may go to 80 percent for a week, and expect to replace the bank.

**7.2 Series and parallel in plain words.** Two 12 V batteries joined **in parallel** (positive to positive, negative to negative) make 12 V with twice the amp-hours. Two joined **in series** (positive of one to negative of the other) make 24 V with the same amp-hours. For a household bank use parallel, with identical batteries of the same age and make, and equal-length cables to each, so they share the work. The bank's wiring, fusing and inverter connection are checked by an electrician or an experienced person before use (figure C03-F03). Do not mix old and new batteries.

**7.3 Weight and space.** A 12 V 100 Ah lead-acid battery weighs tens of kilograms (about 30 kg is assumed here; four is 120 kg `[UNVERIFIED]`). Put them low, level, on a shelf that holds the weight, in a ventilated place away from the living space, and in the cold their capacity is lower `[UNVERIFIED]`.

## 8. Connecting a bank safely: fuses, cables and the inverter

A fuse is a deliberate weak link that burns out before the wire does. **No battery without a fuse in the positive cable within a short distance of the battery** (A05 ch 9). Fuse rating: no larger than the cable can carry, and above the largest normal current.

**Current drawn by an inverter at 12 V (script).** Current = watts / (efficiency x volts). A 100 W load takes about 10 A; 300 W takes 29 A; a 1,000 W load takes 98 A. At 98 A cables are thick (tens of square millimetres) and a loose clamp gets hot enough to start a fire. A bank on 12 V is a small-load bank: for heavier work use 24 V or 48 V banks, which halve or quarter the current (design by an electrician, A05 ch 9).

**Table 8: voltage lost in copper cable (script; corrects an error in the earlier draft, register item C-C03-1).**

| Cable area mm2 | One-way length m | Current A | Drop V | Percent of 12 V |
|---|---|---|---|---|
| 2.5 | 5 | 10 | 0.69 | 5.7 |
| 2.5 | 10 | 10 | 1.38 | 11.5 |
| 4 | 10 | 10 | 0.86 | 7.2 |
| 6 | 10 | 20 | 1.15 | 9.6 |

Drop = current x 1.72 x 10^-8 ohm-metre x (2 x length) / area `[UNVERIFIED constant]`. The round trip doubles the length. Thin or long cable means a hot cable, dim lights and poor charging. Keep runs short; at more than about 3 percent drop use thicker cable `[UNVERIFIED rule of thumb]`. Cables must be rated for the current, not for the fuse you wish you had.

**What not to do.** Do not connect two batteries of different voltage. Do not use a car jump lead as a permanent cable. Do not connect a charger to a frozen battery. Do not charge in the living space.

## 9. Generators: run it hard, then stop it

**9.1 Why.** A small engine turns fuel into electricity at an efficiency that is low and gets worse the lighter the load. The earlier draft assumed 8 percent below a quarter load, 15 percent at quarter to half, 20 percent at half or more `[UNVERIFIED: not measured on any set]`. Petrol energy is taken as 8.90 kWh a litre (33.7 kWh a US gallon) `[UNVERIFIED: from memory, not read from a source]`.

**Table 6: litres of petrol per kWh delivered (script).**

| Load as a fraction of rating | Assumed efficiency | Litres per kWh |
|---|---|---|
| under 25 percent | 8 percent | 1.40 |
| 25 to 50 percent | 15 percent | 0.75 |
| 50 percent or more | 20 percent | 0.56 |

**9.2 Two ways to supply 5,167 Wh a day (tiers 1 to 4) from a 1.5 kW set.**

- **Strategy A, run it all day.** An average of 215 W is 14 percent of the rating: 5.167 / (8.90 x 0.08) = **7.3 litres a day**.
- **Strategy B, batch through the bank.** The generator charges the bank, which carries the loads. Battery round trip 0.75 `[UNVERIFIED]`: generator output needed 5.167 / 0.75 = 6.89 kWh. Run at 1.0 kW (67 percent load, 20 percent efficiency) for 6.9 hours: 6.89 / (8.90 x 0.20) = **3.9 litres a day**, 53 percent of A.

**Table 7: fuel for 3, 7 and 30 days (script).**

| Days | Continuous (A) litres | Batch (B) litres |
|---|---|---|
| 3 | 22 | 12 |
| 7 | 51 | 27 |
| 30 | 218 | 116 |

For one week at B, 27 litres: about 1.4 twenty-litre cans. Real figures must be measured (section 11); a set run well below rating also wets its spark plug and wears faster.

**9.3 Size the generator to the surge, not only the running load.** In Table 1 the pump runs at 750 W but may surge to about three times that, 2,250 W, which a 1.5 kW set cannot start `[UNVERIFIED surge factor]`. Add the largest surge to the other running loads (2,250 + 130 W = 2,380 W) and compare with the set's **starting** rating on its label. If it falls short, either pick a bigger set, start the pump with nothing else running, or use a pump built for the set (read the label; do not guess).

**9.4 A day with a generator (Strategy B).**

1. Morning: check oil, fuel level (engine stopped and cold), area clear, CO alarm working.
2. Set the generator outside as in section 1 rule 2. Run a heavy-duty outdoor cord from it to the charger and the pump together, so the set carries about half or more of its rating.
3. Run it for the hours the arithmetic says (about 7 for the example). Note the hours and the litres in the log.
4. Stop it, let it cool, refuel, store the fuel, restore the cover.
5. Evening: read the battery voltage; log it. If the bank is below the chosen floor, run again tomorrow for longer, not tonight.
6. **Run it by day,** when people are awake and can notice trouble, not through the night beside a sleeping house.

**9.5 Noise, theft and neighbours.** A generator is loud and a sign of fuel; in a long outage it can invite theft or resentment. Run it for fewer hours, share it (ch 9), keep fuel out of sight and the generator within sight of a person.

## 10. Hand power

A fit adult can sustain about 75 to 100 W for an hour `[UNVERIFIED]`. After losses in a chain, alternator and charger of 40 to 60 percent, one hour at 75 W gives about 30 to 45 Wh, two to three phone charges at 15 Wh each `[UNVERIFIED phone size]`. Hand cranking is **for radios, lamps and phones, not for pumps or refrigerators.** Pedal chargers, crank radios and small solar panels (A05 ch 9) fill this role. Several such sources cost nothing in fuel and make no carbon monoxide.

## 11. Tests and inspection (do these before an outage)

1. **Bank capacity test.** Charge fully; let the bank rest; discharge through a known load (a lamp or resistor) to the maker's floor voltage; time it; compare with Table 3 `[UNVERIFIED floor voltage]`. If capacity is below about 80 percent of the table, treat the bank as smaller.
2. **Generator fuel test.** Fill the tank; run at a steady, metered load for 2 hours outdoors; refill, measuring litres; litres per kWh = litres / kWh delivered; compare with Table 6.
3. **Generator start test.** Once a month, start it outdoors on a load for 20 minutes. If it will not start, learn that now.
4. **CO alarm test.** Press the test button monthly; replace batteries yearly or when the alarm chirps; replace the alarm when its label says (the maker's instructions govern).
5. **Cable and fuse check.** Look for cracked insulation, green or white powder on terminals, and loose clamps. Feel cables for heat after 10 minutes under load, with the load disconnected first if the cable is too hot to touch.
6. **Refrigerator heat-gain test** (for ice, ch 6): measured ice mass melted in a day gives the heat gain in watts: kg melted x 334,000 J/kg / 86,400 s (about 3.87 W per kg a day). At 40 W, 10.3 kg a day. Untested here `[UNVERIFIED]`.

## 12. Failure modes and troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Bank dead on day 2 | Tier 3 or 4 loads served from it | Table 4; move heat to fire and cold to ice; reduce loads |
| Inverter shuts down when the pump starts | Motor surge above inverter rating | Start the pump from the generator directly; read labels |
| Battery voltage falls fast under load | Over-discharged or worn cells | Charge fully; test capacity; replace |
| Generator hunts or stalls | Load under 25 percent, stale fuel, dirty air filter | Raise load to half or more; fresh fuel; clean the filter |
| Generator will not start | Old fuel, no oil, flat start battery, fuel valve off | Fresh fuel; check oil, valve and choke; use the pull cord |
| Cable warm, lights dim | Thin or long cable, loose joint | Table 8; thicker cable; tighten and clean joints |
| Fuse keeps blowing | A short, or an overloaded circuit | Do not fit a bigger fuse; find the fault |
| Food warm at 4 hours | Door opened, no ice | 2-hour rule (ch 6); discard if above 4 deg C for 2 hours |
| Headache, nausea, dizziness near a generator or stove | **Carbon monoxide** | Fresh air at once, engine off, help, section 1 |
| Sparks or burning smell from a plug | Overloaded cord | Switch off at the source; use a heavier cord |

## 13. Maintenance

Charge idle batteries every one to three months `[UNVERIFIED interval]`; keep terminals clean, tight and greased; flooded cells: top up to the plate cover with clean water only. Run the generator monthly under load; change oil on the maker's schedule; clean or replace the air filter; keep spare plugs. Rotate fuel: use the oldest first and replace it (A05 ch 10). Keep the inventory sheet current. Write the date of each test on the unit.

## 14. Standard, resource-constrained and emergency variants

- **Standard.** Bank sized by Table 4, generator on a cart, fuel for a week, fused wiring, transfer switch fitted by an electrician, CO alarms, the log kept.
- **Resource-constrained.** No bank: tier 1 and 2 only, hand power, ice, fire and a stove; a generator only for a few hours a day, running it hard, one or two loads at a time.
- **Emergency.** You have only what is in the house. Serve tier 0 (ch 8), a lamp and a radio from whatever battery there is, light a safe fire in a stove with a chimney, and **do not improvise mains wiring or burn fuel indoors.**
- **Last resort.** No stored energy: pool people in one warm, safe, shared room (A01 ch 4), eat perishables first (ch 6) and accept the loss of cold food.

## 15. What NOT to do

- Do not run a generator in or near the house, garage or an opening. Do not back-feed a socket.
- Do not run all the loads for the first day.
- Do not idle a generator all day at light load.
- Do not store fuel in the house, or refuel a hot or running set.
- Do not skip the battery fuse, and do not use a bigger fuse than the cable can carry.
- Do not charge a battery in the living space, or mix old and new batteries.
- Do not leave candles, oil lamps or a stove unattended (A01 ch 5).
- Do not trust a label figure without a measurement when a life depends on it.
- Do not accept advice to add more electrical heat to the bank. Heat is the biggest load.
- Do not open or work on inverters, transformers, meter boxes or street lines.

## 16. Worked example: a household of four, a week of grid loss

**Assumed.** Table 1 loads without tier 0; four batteries (Table 3); a 1.5 kW generator; 40 litres of petrol; winter; a wood stove with a chimney for heat and cooking; no one on medical equipment.

1. **Tiers.** Serve tiers 1 and 2 from the bank (867 Wh a day): 2.4 days on the bank alone. Replace tier 3 by ice and cold weather outside (ch 6); drop tier 4 by using the stove.
2. **Energy.** Tiers 1 and 2: 0.867 kWh a day, 6.1 kWh a week. Generator output with round trip 0.75: 0.867 / 0.75 = 1.16 kWh a day.
3. **Fuel.** At 20 percent efficiency, 1.16 / (8.90 x 0.20) = 0.65 litres a day, 4.5 litres a week. The 40 litres is plenty; the spare can fuel the car (ch 2 section 10).
4. **Run time.** About 1.2 hours a day at 1 kW. In practice run the set for two hours every second day.
5. **Check.** 5,167 Wh a day would have needed 3.9 litres a day, 27 a week; that remains an option if the stove and ice both fail.

## 17. Figure list

- **C03-F01 (exists):** `development/illustrations/C03/C03-F01-daily-energy-by-tier-vs-bank.svg`. Monochrome bar chart of daily energy by tier against the 2,040 Wh bank line, axis 0 to 6,000 Wh.
- **C03-F02 (this chapter):** a plan view of a house, a generator on level ground with a 6 m radius marked clear of windows, doors and vents, a wind arrow carrying exhaust away, a cord to the house, a CO alarm indoors.
- **C03-F03:** battery bank wiring for electrician review: four batteries in parallel, a fuse near the battery, a switch, cables of equal length, the inverter; labelled "not a design".
- **C03-F04:** an ice-jug layout in a refrigerator and a freezer (ch 6).
- **C03-F05:** a blank load inventory and outage log, one page each.
- **C03-F06:** a two-curve drawing of litres per kWh against load fraction for the three assumed efficiencies.

## 18. Quick-reference card

> **POWER IN AN OUTAGE: ONE PAGE**
>
> 1. Generator: **outside, 6 m (20 ft) from any window, door or vent, exhaust away.** Never in a garage. CO alarms in the bedrooms.
> 2. **Never plug a generator into a wall socket.** Plug appliances into the generator.
> 3. Engine off and cool before refuelling. Fuel outdoors only.
> 4. Battery: fuse the positive cable. No flame, no sparks, eye protection.
> 5. Headache, dizziness, nausea near anything burning: **everyone outside, engine off, call for help.**
> 6. Energy = watts x hours. Heat uses most of it: make heat by fire, cold by ice.
> 7. Tiers: 0 medical, 1 light and radio, 2 water, 3 cold food, 4 comfort.
> 8. 4 batteries (12 V 100 Ah) = about 2,040 Wh at the socket. Tier 1 lasts 17 days; plus pump 2.4 days; plus fridge and freezer under 1 day.
> 9. Generator: run at half load or more for a few hours into the bank, then stop. Costs about half the fuel of running all day.
> 10. Fuel for a week: about 27 litres at the example load. Measure yours.
> 11. Hand power: about 30 to 45 Wh an hour of cranking. Radios and phones only.

## 19. Blank forms

**Load inventory:** Appliance | Label watts | Surge? | Hours/day | Wh/day | Tier.
**Outage log:** Date, time | Fridge deg C | Freezer deg C | Battery V | Generator hours | Fuel added litres | Notes.
**Bank test:** Date | Battery count | Start V | Load W | Hours to floor | Wh delivered | Percent of Table 3.
**Generator test:** Date | Load W | Hours | Litres used | Litres per kWh | Notes.

## 20. Cross-references

A01 ch 4, ch 5, ch 6; A05 ch 1, ch 5, ch 9, ch 10, ch 12; A06 (Vol 6) ch 4; A07 ch 2, ch 4, ch 7; A10 (Vol 10) ch 2; C03 ch 2, ch 3, ch 4, ch 6, ch 7, ch 8, ch 9, ch 11, ch 12; B01 to B11 for climate; C04 ch 1 if a solar storm is the cause.

## 21. Sources

- Earlier draft D1: `development/C03/C03-ch1-20261204T020000Z-grid-loss-autonomy-and-critical-loads.md` (sections 1 to 7, 8.1, 9 to 16, 18); its figure C03-F01.
- US CDC, "Prevent carbon monoxide poisoning" toolkit page, reviewed 2026-08-25: portable generator at least 20 ft (6 m) from the house and from doors, windows and vents; battery-operated CO detector (cache, read as a fetch summary by an earlier task).
- NFPA oxygen safety tip sheet (hosted by the Maine State Fire Marshal, downloaded 2026-04-28): cylinders at least 5 ft (1.5 m) from heat and flame; no candles, matches or wood stoves in a home with oxygen (cache).
- The CDC power-outage page cited by the earlier draft was not read this run: the fetch was refused. Its generator wording and CO symptoms are carried as `[UNVERIFIED]`.

## 22. Verification notes

**Safety-critical figures, first.**

1. Generator at least 6 m (20 ft) from windows, doors and vents: a CDC page is recorded in the cache as read via a fetch summary; the wording was not confirmed against the page. `[UNVERIFIED]`
2. "Even with doors and windows open" and the garage rule: from A01 ch 6, the earlier draft and common safety guidance; not confirmed this run. `[UNVERIFIED]`
3. CO symptoms list: from the earlier draft's summary of a CDC page. `[UNVERIFIED]`
4. Never back-feed; fuse the battery; hydrogen from charging: general electrical-safety practice from the writer's knowledge, not read from a source this run. `[UNVERIFIED]`
5. Oxygen at least 1.5 m (5 ft) from flame: NFPA tip sheet in the cache.
6. Fuel per week and per day, battery days: arithmetic, below.

**Arithmetic.** Tables 1 to 8, the extra inverter-current and surge figures, the worked example and the weekly fuel were re-run in `manuscript/C03/calc/ch05_calc.py` (output `ch05_calc.out.txt`). Table 8 uses the corrected 0.688 V (register C-C03-1). The script's tier 1 to 4 total is 5,167 Wh, matching the earlier draft. The worked example in section 16 is also in the script.

**Assumed, not checked.** All household loads; depth of discharge 0.5; inverter efficiency 0.85; round trip 0.75; generator efficiencies 8, 15, 20 percent; petrol energy 8.90 kWh a litre; copper resistivity; motor surge factor of 3; battery mass; phone battery 15 Wh; human power 75 to 100 W; heat gain 40 W; battery charging intervals; the 3 percent cable-drop rule; voltage tables.

**Not done.** No field test; no electrician, public-health or clinician review; no print proof; no illustrator check. Counted `[UNVERIFIED]` markers: see the end of the run report.
