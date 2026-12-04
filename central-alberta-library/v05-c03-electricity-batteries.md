# Volume 5, Chapter 3 — Rebuilding Electricity: Salvaged Solar, Generators, Batteries, Wiring & Safety

*Part of "How To Rebuild Humanity" — private working copy. Pass 1 + Revision passes 2, 3 and 4.*

**What this chapter gives you:** a way to get small, safe, useful amounts of electricity (lights, radio, charging, a water pump, a few tools) from things you can salvage, and a way to avoid the three things that kill people around electricity: shock, fire and lightning.

**What it does not give you:** a replacement for the grid. Think in watts and a few hundred watt-hours a day, not kilowatts. One decent salvaged panel and one good battery will change your life. A whole-house system is a luxury.

**Scope:** this chapter covers the *electrical* side. For turbine, waterwheel and windmill mechanics see Vol 5 Ch 1; for fuels and stoves Vol 5 Ch 2; for engines Vol 5 Ch 4; for radios and electronics Vol 9 Ch 3; for finding parts Vol 9 Ch 6.

**Read Section 1 (safety) before touching anything.** All figures are approximate; see the open items at the end.

---

## 0. The 10-Minute Version

1. Stay at **12 V or 24 V DC** wherever you can. It is hard to be shocked by, though it can still burn you and start fires.
2. Treat everything over **50 V**, and all mains (120/240 V AC) wiring, as able to kill. Panels in series, inverters and generators all make higher voltages.
3. A panel in daylight is **always live**. You cannot switch it off. Cover it with an opaque tarp to quiet it.
4. **Fuse every wire at the battery end**, sized to protect the wire. Most electrical fires start with an unfused battery.
5. Lead-acid batteries make explosive hydrogen and contain acid. Ventilate them, keep sparks away, and keep them charged in winter or they freeze and crack.
6. A wind or water generator **must always have a load** (battery or dump load).
7. Never run a gas generator indoors, in a garage or near a window: carbon monoxide.
8. Downed power lines are live until proven otherwise. Stay 10 m (30 ft) away.
9. In a thunderstorm, disconnect and stay away from your equipment. Ground everything.
10. When unsure, stop and take the part out of circuit. Electricity rewards patience.

---

## 1. Safety First

### 1.1 How electricity hurts you

| Hazard | What happens | Typical source here |
|---|---|---|
| **Shock** | Current through the body stops the heart or locks muscles so you cannot let go. Current matters more than voltage; wet skin conducts far better than dry. | Generator/inverter AC, panel strings above ~50 V, capacitors, transformers |
| **Burns/arc flash** | A short circuit releases huge heat instantly. A wrench dropped across a battery can melt and spatter metal. | Batteries, thick cables |
| **Fire** | Thin wire, loose connections or no fuse heat until insulation ignites. | Every system |
| **Explosion** | Charging batteries release hydrogen; a spark ignites it. | Battery boxes and rooms |
| **Chemical** | Sulphuric acid burns skin and eyes; lead is toxic. | Lead-acid batteries |
| **Carbon monoxide** | Odourless engine exhaust; kills in minutes in a closed space. | Generators |
| **Lightning** | Strikes the tallest object and travels along wiring. | Panels, towers, long wires |
| **Falls, mechanical** | Roofs, towers, spinning blades. | Wind/hydro work |

### 1.2 Voltage guide

| Level | Risk | Notes |
|---|---|---|
| Under ~30 V DC (12 V, 24 V) | Shock risk low when dry | Burn and fire risk high: batteries can supply hundreds of amps |
| 30–50 V DC | Care | A 48 V bank sits here; wet hands unsafe |
| Over 50 V DC | Can kill | Series panels exceed this; **cold weather raises panel voltage** |
| 120/240 V AC | Can kill | Inverters, generators, surviving house wiring |
| Thousands of volts | Lethal at a distance | Utility lines, microwave-oven transformers, old TV tubes (CRTs) |

### 1.3 Standing rules

1. **One-hand rule:** near anything possibly live, keep one hand in a pocket. A hand-to-hand shock crosses the heart.
2. **Dry hands, dry boots, dry floor.** Stand on dry wood or rubber. Not in snowmelt or wet ground.
3. **Remove rings, watches and necklaces** near batteries. A ring bridging a terminal can weld to it and burn to the bone.
4. **Insulated tools** (or taped handles) near battery terminals.
5. **Work with a partner** who knows where the disconnect is and knows first aid (Vol 1 Ch 4).
6. **Never assume it is dead.** Test with a meter. Check the meter on a known live source before and after.
7. **Lock it out:** pull the fuse, pocket it, tape a note on the panel.
8. **Never bypass a fuse** with a nail, foil or heavier wire.
9. **Keep children and animals** away from the power shed. Lock it.
10. **If you do not understand why something works, do not connect it to house wiring.**

### 1.4 If someone is being shocked

1. Do **not** touch them while they are still in contact with the source.
2. Cut power (pull the fuse, unplug, stop the generator). If you cannot, push them clear with a **dry wooden pole, dry rope or dry clothing**. This is for household and generator voltage only: **never approach a person touching a downed high-voltage line**; stay 10 m away and wait for the line to be dead.
3. Check breathing and pulse. Start CPR if absent (Vol 1 Ch 4).
4. Treat burns. Watch any shock casualty for 24 hours: irregular heartbeat and deep internal burns can follow even when the skin looks fine.

### 1.5 Things you must not salvage or open

- **Live or downed power lines.** If a line is down across a vehicle or the ground, step away with small shuffling steps, feet together, at least 10 m. Do not cut or move lines.
- **Oil-filled utility transformers** (pole or pad mounted): high voltage, and **old units may contain PCB oil**, a lasting toxic pollutant. Leave them.
- **Microwave-oven high-voltage sections, CRT televisions and monitors, inverter/UPS and welder capacitors.** They can hold a dangerous charge for minutes to days. If you must open one, discharge capacitors through a resistor (about 10 kΩ, rated 5 W or more) held with an insulated tool, then confirm with a meter. If you do not know how, take only the outside parts and leave the box.
- **Oilfield and gas sites.** Central Alberta has many wellsites with solar panels and batteries. Some may have **sour gas (H₂S)** and pressurised equipment. Take only exterior solar/battery equipment; **do not enter pits, tanks or enclosed buildings**; stay upwind; no flame or sparks near wellheads. Leave at once if you smell rotten eggs, feel dizzy or hear a hiss. (Smell fades quickly at higher levels, so no smell is not safety.)
- **Salvaged lithium cells** (laptop, power-tool, e-bike, EV packs): valuable, but they can burst into flame if damaged, shorted or charged wrongly, and must not be charged below about 0 °C. This chapter does not teach lithium handling. If you use them, keep them outdoors in a metal container away from buildings and never charge unattended. **Flag: advanced and risky.**

### 1.6 If an electrical fire starts

1. **Cut the power first:** open the battery disconnect or pull the fuse; stop the generator.
2. Small fire, source off: smother with a blanket, dry sand or soil, or use an ABC or CO₂ extinguisher at the base.
3. **No water on anything that might still be live.** Once power is off and the fire is ordinary (wood, insulation), water is fine.
4. **Battery fire:** do not put your face over it (acid, hydrogen). Smother with sand; get everyone out if the case is bulging or hissing. Lead-acid fires give off toxic fumes; stay upwind.
5. If it is not out in about a minute, leave and close the door. More on fire response: Vol 1 Ch 3 §9 and Vol 6 Ch 6.

---

## 2. Understanding Your Needs (Basic Electricity in Plain Words)

### 2.1 Four numbers

- **Volts (V):** the push. 12 V is common.
- **Amps (A):** the flow. Wire size and fuses are chosen by amps.
- **Watts (W):** the work. **Watts = Volts × Amps.** A 60 W load at 12 V draws 5 A.
- **Watt-hours (Wh):** energy used. 10 W for 5 hours = 50 Wh.

**Ohm's law:** Volts = Amps × Ohms. It tells you how much voltage is lost along a wire.

### 2.2 Make an energy budget before collecting anything

| Load | Typical watts | Hours/day | Wh/day |
|---|---|---|---|
| LED bulb (12 V) | 3–8 | 4 | 12–32 |
| Small radio | 2–5 | 2 | 4–10 |
| Phone/USB charging | 5–10 | 1–2 | 5–20 |
| Laptop | 40–60 | 2 | 80–120 |
| DC water pump (small) | 30–100 | 1–2 | 30–200 |
| Small DC fan | 5–15 | 8 | 40–120 |
| Electric fence energizer (low-power) | 2–5 | 24 | 50–120 |
| Chest freezer (efficient, via inverter) | 60–100 (cycling) | ~8 run | 400–800 |
| Hand tools (drill, charger) | 200–500 | 0.25 | 50–125 |

*Typical values only. Read the label or measure.*

**Rule of thumb:** LED lights, a radio, charging, a fan and a small pump fit in **200–500 Wh/day**. A freezer pushes you past that. Electric heating is **not** realistic from salvaged solar; use wood (Vol 1 Ch 3, Vol 5 Ch 2).

### 2.3 Worked example: from budget to panel and battery

Budget: 4 LED lights (6 W × 4 h = 96 Wh), radio 10 Wh, phone charging 20 Wh, fan 60 Wh, pump 100 Wh = **about 290 Wh/day**. Call it 300.

- **Battery:** 300 Wh × 2 days' reserve ÷ 0.5 allowed depth of discharge = 1,200 Wh = **100 Ah at 12 V**. Add 25 % for cold: about **125 Ah**.
- **Panel:** daily need ÷ full-sun hours (see 3.2) ÷ about 0.65 for real-world losses.
  - June (6 h): 300 ÷ (6 × 0.65) ≈ **77 W**
  - December (1.3 h): 300 ÷ (1.3 × 0.65) ≈ **355 W**
- **Light winter budget** (lights, radio, charging only, ~100 Wh): 100 ÷ (1.3 × 0.65) ≈ **120 W**, so a single 150 W panel covers it.

The December figure is why most Alberta households run a **light winter budget** and do pumping, tools and generator charging in summer or on the sunny days that do occur.

### 2.4 Using a multimeter (the tool that makes everything else safe)

1. **DC volts:** black lead in COM, red in the V jack, dial on DC volts (a straight line, sometimes dashed). Touch the probes across the two points. A minus sign just means the leads are reversed.
2. **Continuity/resistance:** only on a **dead** circuit with power off and capacitors discharged. A beep means a complete path (also how you find shorts).
3. **DC amps:** the meter goes **in series**: break the circuit and let the current flow through the meter. Red lead to the **A (10 A) jack**.
4. **The classic mistake:** leaving the red lead in the amps jack and then touching a battery or panel to measure volts. That is a dead short through the meter: it blows the meter fuse, or burns the meter or you. Return the lead to the V jack straight after every current reading.
5. **Never measure current directly across a battery or a panel's high-voltage string.** Use a fuse-protected meter and a range that fits.
6. Test the meter on a battery before and after any "is it dead?" check. Keep a **spare meter fuse**.

### 2.5 Power-budget worksheet and choosing system voltage *(new in pass 4)*

Copy this table into your notebook and fill it in **before** you collect parts. Measure each load with the meter or read its label.

| Load | Volts | Watts (W) | Hours/day | Wh/day | Winter? (Y/N) |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| **Total** | | | | **Σ** | **Σ winter** |

Add 20 % for wiring and controller losses. Mark which loads can be dropped in December.

**Choosing the system voltage** (higher voltage means thinner wire and cooler cables for the same power):

| Largest continuous load | Suggested bank voltage | Why |
|---|---|---|
| Under about 300 W | 12 V | Simplest; car parts, LED lights, USB |
| About 300–1,000 W | 24 V | Half the current: wire and fuses stay manageable |
| Over about 1,000 W | 24 V or 48 V | At 12 V, 1,000 W is about 85–100 A; cables become the problem |

Pick **one** voltage for the whole bank and every load. Do not mix 12 V and 24 V parts. **Flag:** 48 V is above the 30 V comfort line (1.2): use insulated terminals and covers.

---

## 3. Salvaging and Using Solar Panels

### 3.1 Where to find panels in central Alberta

- Rural homes, shops and farmyards with grid-tied or off-grid arrays.
- Farm equipment: solar electric-fence units, yard lights, stock-water pumping stations.
- Oilfield lease sites (**warning in 1.5**), pipeline and telecom/radio sites.
- RVs, trailers, boats, highway signs, road-work message boards (often with battery and controller).

**Salvage priority (take first):** fuses, breakers and heavy cable; a multimeter; deep-cycle and sealed batteries; charge controllers; panels; off-grid inverter-chargers; a hydrometer; small permanent-magnet motors and a car alternator. Photograph or sketch wiring before disconnecting (Vol 9 Ch 6).

### 3.2 What a panel gives you

A typical salvaged silicon panel is 100–400 W. A 60-cell residential panel has open-circuit voltage (Voc) about 36–40 V and working voltage (Vmp) about 30–32 V; small "12 V" panels have Voc about 21–22 V.

**Full-sun hours per day** (hours of 1,000 W/m² equivalent, for a well-angled panel near 52° N; **approximate, log your own readings**):

| Month | Full-sun hours | Notes |
|---|---|---|
| December | ~1.0–1.5 | Short days, low sun, snow, cloud |
| March | ~3.5–4 | Snow reflection helps |
| June | ~6–7 | Long days |
| September | ~4 | |

- Cold panels make **more voltage**: at −30 °C, Voc is typically 15–20 % above label; design with a **25 % margin** (3.6).
- Panels lose roughly 0.5 % of output per year; old panels are still worth using.

### 3.3 Inspecting a salvaged panel

1. **Look:** cracked glass, burnt or brown cells, milky delaminated areas, corroded junction box, melted wires.
2. **Cover cracked panels with an opaque tarp before handling.** A broken or wet panel is still live in daylight. Broken glass is the commonest injury.
3. **Voltage:** meter on DC volts across the leads, panel facing the sun. A healthy panel reads close to label Voc.
4. **Current:** meter on a 10 A DC range across the leads (see 2.4). Briefly shorting a **single** panel through the meter is safe for the panel, but **never break a connection carrying current** (arc), and do not do this on a series string above 50 V. Isc should be near, often a little above, the label.
5. **Hot-spots:** a dark, discoloured cell is failing; in a series string one bad cell limits everything.
6. A panel 10–30 % under label is still useful.

### 3.4 Layout: series, parallel, angle

- **Series** (plus of one to minus of next): voltage adds, current stays the same.
- **Parallel** (plus to plus): current adds, voltage stays. **Only parallel panels of the same voltage**, and fuse each panel separately when more than two are paralleled.
- Mixed-current panels in series: the weakest sets the limit.
- **Tilt for central Alberta (~52–53° N):** about 52–55° year-round compromise, **steeper (~65–70°) in winter**, shallower (~35–40°) in summer. Steep angles shed snow.
- Face **true south**. A compass is off by 13–16° (magnetic declination is east here; verify locally). Better: stake a stick and mark the shortest shadow, which is solar noon. Near Red Deer or Edmonton, solar noon is about **12:35 standard time (about 1:35 pm daylight time)**, give or take 15 minutes through the year.
- Shade matters hugely: a branch across one cell can cut a whole panel.
- Mount **off the ground** and **fasten strongly** (chinook winds, hail). Keep snow from piling at the lower edge.

### 3.5 Charge controllers

A controller sits between panels and battery. It stops overcharge and night-time reverse flow.

- **PWM:** simple and cheap; panel nominal voltage must match the battery (12 V panel for a 12 V battery).
- **MPPT:** 10–30 % more energy (most in the cold), accepts higher-voltage panels, more complex.
- Salvaged controllers often work (3.9). **Never connect a panel straight to a battery without a controller** unless the panel is tiny (roughly 5 W per 100 Ah or less) and you watch it.
- Many controllers have a **low-voltage disconnect (LVD)** on the load terminals, cutting loads at about 11.5–11.8 V. Use it: it protects the battery from deep discharge.
- **Connect the battery first, then the panel; disconnect panel first, then battery.**
- No controller: use a **blocking diode** and watch the battery; disconnect at about 14.4 V. Not for long-term use.

### 3.6 Voltage limits and cold weather

Check the controller's maximum input voltage and use **cold-weather Voc, about 1.25 × label Voc**. Two 60-cell panels in series have label Voc about 75 V and could reach about 94 V at −30 °C: dangerous to handle and above many controllers' limit (often 75–100 V). Prefer **one panel per 12 V controller**, or lower-voltage panels in parallel.

**Worked example.** Controller max input 100 V; panel label Voc 37 V. Cold Voc = 37 × 1.25 = 46 V. Two in series = 92 V: allowed, but over 50 V, so wiring needs care. Three in series = 139 V: **not allowed**.

### 3.7 Direct-use shortcuts (no battery)

- Panel → DC water pump: pumps only in sun, but stores water in a tank (a "battery" that never wears out). Keep tank and lines from freezing. Often the best first project (Vol 6 Ch 4 for pumps and wells).
- Panel → electric fence energizer or small fan.
- Panel + diode → slow trickle-charge for a battery.

### 3.8 Panel troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| No voltage | Open wire, corroded junction box, bypass diode failed open | Inspect; re-wire; test across cell strings |
| Low voltage | Shade, dirt, snow, failed diodes, cell damage | Clean, shift, test |
| Right voltage, low current | Dirt, haze, aged cells, bad connection | Clean; check connections |
| Hot junction box | Poor connection | Tighten/replace; cover from weather |
| Controller shows 0 charging in sun | Reversed polarity, blown fuse, bad controller | Check polarity, fuse, then controller |

### 3.9 Testing a salvaged controller

1. Inspect for burns, swollen capacitors, water marks.
2. Power it from a battery alone; check the display or LED and the load output voltage.
3. Connect a panel; check battery voltage rises.
4. Put it on a **discharged** battery for a day: it should hold at about 14.4 V (12 V system). If voltage climbs above 15 V, **reject it**.
5. At night, check the panel-side reading falls to near zero (no reverse flow).

### 3.10 Snow, roofs and ladders *(new in pass 4)*

- Snow sliding off a steep array is heavy and fast. Do not stand or park below the lower edge, and put the array where a slide cannot hit a door, walkway or animal pen.
- **Never climb a snowy or iced roof** to clear panels. Clear from the ground with a long soft broom or a rope-pulled squeegee, or wait for the sun. Do not chip ice off glass; you will crack it.
- Work on roofs only in dry, calm weather, with a partner at the foot of the ladder and the panel tarped.
- A ground-mounted array on a frame you can reach from the ground is safer than a roof mount for a first system.

---

## 4. Salvaging Inverters and Grid-Tie Equipment

### 4.1 Types

| Type | Works without grid? | Use |
|---|---|---|
| **Grid-tied string inverter or microinverter** | **No**: shuts down without a grid signal | Usually not useful. Strip for parts (transformers, heat sinks, wire, fans) |
| **Off-grid / hybrid inverter-charger** | Yes | Very useful; runs 120 V AC from battery |
| **Vehicle/RV "power inverter"** (12 V to 120 V) | Yes | Small AC loads |
| **UPS** | Yes | Sealed lead-acid battery plus inverter |

### 4.2 Using one

1. **Match the DC input rating** (12, 24 or 48 V) to your bank.
2. **Fuse the battery feed.** A 1,000 W inverter at 12 V draws about 85–100 A; use a **125 A fuse and 1/0 AWG cable**, as short as possible (under 1.5 m). Do **not** use 2 AWG with a 125–150 A fuse: the wire's safe current is below the fuse.
3. **Modified sine wave** units can harm some motors, fridges and electronics; **pure sine** is better. Test on non-critical gear first.
4. **Idle draw** is 10–50 W; switch off when not needed.
5. **Output is lethal AC.** Treat it like mains.
6. **Never backfeed** house wiring that is also connected to a utility line: it can electrocute line workers. Open the main breaker or use a proper transfer switch.
7. **Wet or outdoor AC outlets** (barn, workshop, milk-house): if you can salvage a GFCI outlet or breaker, use it. Never run extension cords through snow, puddles or doorways that close on them.

### 4.3 Whether to use AC at all

Build a **12 V DC system** where possible (LED lights, DC pump, USB). It avoids inverter losses and AC danger. Use an inverter only for tools or the odd appliance.

### 4.4 Inverter troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Alarm/shut-off at start of a load | Surge too big (motors need 3–7× running watts) | Smaller load or bigger inverter |
| Shuts off after a while | Low battery voltage (cable drop), overheating | Check cables and fuse; ventilate |
| Dead the moment it is switched on | Reversed polarity or blown internal fuse | Check polarity; replace fuse **with the same rating** |
| Warm but no output | Output relay failed, bad ground | Leave to someone experienced |

---

## 5. Lead-Acid Battery Care

Lead-acid batteries are the realistic choice: common, repairable, and tolerant of poor treatment if you know the rules.

### 5.1 Types and where to find them

| Type | Use | Notes |
|---|---|---|
| **Starting (car/truck)** | Short bursts | Weak when deeply discharged; best used lightly |
| **Deep-cycle (golf cart, RV, marine, forklift)** | Best for storage | Plenty of abandoned units |
| **Telecom/UPS sealed (AGM/gel)** | Good | Often 12 V 7–100 Ah; maintenance-free but not for abuse |
| **Wet flooded** | Can be reconditioned | Needs water topping up |

**Avoid** swollen, cracked or leaking batteries and any that have frozen (bulged case).

### 5.2 State of charge (rest the battery ~4 hours, then measure)

| Rest voltage (12 V flooded) | Approx. charge | Specific gravity |
|---|---|---|
| 12.7 V or more | 100 % | 1.265 |
| 12.4 V | 75 % | 1.225 |
| 12.2 V | 50 % | 1.190 |
| 12.0 V | 25 % | 1.155 |
| Below 11.9 V | Nearly flat | 1.120 |

*Sealed AGM/gel read about 0.1–0.2 V higher. A hydrometer is a worthwhile find. Voltage under load or charge is meaningless for this table.*

**Rules:**
1. **Do not routinely discharge below about 50 %** (12.2 V). Occasionally lower is survivable.
2. **Recharge soon.** A battery left discharged sulphates and loses capacity permanently.
3. **Charging voltage** (12 V): about 14.4–14.8 V to bring it up, then **13.5–13.8 V** to hold ("float"). Sustained 15 V or more boils the electrolyte. **Temperature matters:** change the setting by about 0.02–0.03 V per °C per 12 V battery (higher when cold, lower when hot). At −20 °C that is roughly +1 V. Controllers with a temperature sensor do this for you; without one, charge cold batteries a little higher and watch for heat. **Flag: approximate.**
4. **Charging rate:** about 10 % of the amp-hour rating (100 Ah: ~10 A). Faster heats the battery.
5. **Equalising** (flooded only): an occasional controlled charge at ~15.5 V for a few hours can reduce sulphation. **Disconnect loads, inverters and electronics first** (they can be damaged at that voltage), do it ventilated, and stop if the case is too hot to hold. Never for AGM/gel.
6. **Sealed AGM/gel** cannot be topped up and are damaged by overcharge: keep them at or below about 14.4 V.

### 5.3 Maintenance steps (flooded batteries)

1. **Check electrolyte monthly.** Plates must be covered. Top up only with **distilled water, melted clean snow or boiled-and-cooled rainwater**. Never tap or well water; **never add acid**.
2. If plates are exposed, add just enough water to **cover them before charging** (exposed plates sulphate and can spark). Then charge, and **after** charging fill to the bottom of the fill neck, or about 6 mm above the plates. Overfilling before charging makes electrolyte bubble out and corrode everything.
3. Keep the top **clean and dry** (acid dust across the top slowly discharges the battery). Wipe with baking soda in water (about a tablespoon per cup), then clean water; keep it out of the cells.
4. Clean **terminals** with a wire brush; coat with grease or petroleum jelly. **Tighten** clamps.
5. Log voltages and dates. A falling trend means the battery is dying.

### 5.4 Winter protection (Alberta)

| State of charge | Approx. freezing point |
|---|---|
| 100 % | about −57 °C |
| 75 % | about −37 °C |
| 50 % | about −27 °C |
| 25 % | about −17 °C |
| 0 % | about −9 °C |

*Approximate; flag as uncertain.* Central Alberta winters regularly reach −30 °C and colder, so:
- **Keep batteries well charged** in winter. Below ~50 % they are at real risk on a cold night.
- Use an **insulated, ventilated box** in a sheltered spot, off the ground and away from living areas, never in bedrooms or sealed closets. A battery on bare concrete or ground chills fastest.
- **Do not charge a frozen battery** (it can burst). Thaw slowly, then check for leaks and bulging.
- Cold cuts capacity: at −20 °C a battery gives roughly half its rating. **Flag: approximate.**

### 5.5 Safety around batteries

1. **Ventilation:** charging makes hydrogen (explosive from about 4 % in air). Never charge in a closed cupboard; use a vented box with a pipe outside, or a shed vented high and low.
2. **No sparks, flame or smoking.** Make the final connection **away** from the battery (frame or negative cable end).
3. **Eye protection and gloves.** Acid in the eye: flush with clean water 15 minutes or more. Acid on skin: flush with water; baking soda neutralises spills on surfaces.
4. **Short-circuit:** keep metal tools off the top.
5. **Lead is poisonous.** Do not burn old batteries, scrape lead dust or let children handle plates. Wash hands; no eating or drinking while working. Store dead batteries upright, dry and labelled; recover lead only with proper skill (Vol 4 Ch 2).
6. **Do not mix** old and new batteries, or types, in one bank.
7. **Lift correctly:** a car battery weighs 15–25 kg.

### 5.6 Wiring a bank

- **Parallel** (same polarity together): same voltage, more capacity. Use equal-length cables.
- **Series:** voltage adds (two 12 V = 24 V).
- Put the **main fuse close to the positive terminal** and a **disconnect switch** (or easily pulled fuse) on the main cable.
- With three or more parallel strings, **fuse each string**: one shorted battery otherwise gets fed by all the others.
- Keep to **3–4 parallel strings maximum**; large banks of mixed old batteries fail unevenly.

### 5.7 Testing a battery's capacity

1. Fully charge, then rest for 4 hours; note the voltage.
2. Connect a known steady load of about **5 % of the Ah rating** in amps (100 Ah: ~5 A, a 60 W 12 V lamp or equivalent). Measure current with the meter.
3. Time how long until the battery reads **11.5 V under load**.
4. **Amp-hours ≈ amps × hours.** 5 A for 14 hours is about 70 Ah, 70 % of a 100 Ah rating. Below ~50–60 % of rating, use it for light duties only.
5. Recharge straight away. Test in a warm room: cold gives falsely low results.

### 5.8 Battery troubleshooting

| Symptom | Likely cause | What to try |
|---|---|---|
| Won't hold charge | Sulphation, dead cell | Slow charge; equalise (flooded); replace if one cell is low |
| Voltage drops fast under load | Worn plates, poor connections | Clean/tighten; capacity test (5.7) |
| Rotten-egg smell, hot case | Overcharging | **Disconnect charger**, ventilate, check controller |
| Swollen case | Overcharge or freezing | Do not use; replace |
| White powder on terminals | Corrosion | Clean (5.3) |
| Big difference in cell gravity | Failing cell | Equalise; if not corrected, near end of life |

### 5.9 Maintenance schedule

| When | Do |
|---|---|
| Weekly | Log resting voltage; look for heat, smell, leaks |
| Monthly | Check water (flooded), clean top, tighten clamps |
| Each autumn | Full charge, equalise (flooded), insulate box, check ventilation |
| After any storm | Inspect wiring, fuses, controller |
| Each spring | Capacity test; retire weak units |

---

## 6. Safe Low-Voltage Wiring

### 6.1 Principles

1. **Right wire size** for current and length.
2. **Fuse at the source** (battery or panel), sized to protect the wire, not the load.
3. **Good connections:** crimped or soldered and covered; screw terminals tight; no twist-only joints.
4. **Polarity colours:** red positive, black negative; label.
5. **Protect from damage:** conduit, clips, no chafing; away from heat and flues.
6. **Keep it neat** so faults can be traced.

### 6.2 Wire size and voltage drop

Copper wire (approximate):

| AWG | Ω per 100 m | Safe continuous amps (house wire) |
|---|---|---|
| 14 | 0.83 | 15 |
| 12 | 0.52 | 20 |
| 10 | 0.33 | 30 |
| 8 | 0.21 | 40 |
| 6 | 0.13 | 55 |
| 4 | 0.08 | 70 |
| 2 | 0.05 | 95 |
| 1/0 | 0.03 | 125–150 |

*Ratings are for ordinary insulated wire bundled in a wall or conduit, at about 60 °C insulation rating; 1/0 is 125 A at 60 °C and 150 A at 75 °C. Short single battery cables in open air carry more, but do not count on it. Unknown or damaged insulation: assume the lower figure.*

**Voltage drop (V) = 2 × L (m, one-way) × I (A) × R (Ω per metre)**, with R = table value ÷ 100.
Example: 10 A at 12 V over 10 m of 12 AWG: 2 × 10 × 10 × 0.0052 = 1.04 V (8.7 %: too much). Aim for **3 % or less** (0.36 V at 12 V). With 6 AWG: 2 × 10 × 10 × 0.0013 = 0.26 V (2.2 %): good.

**Because 12 V is low, wires must be thick.** For long runs raise the voltage (24 V, 48 V) or move the load closer.

### 6.3 Fuses and breakers

- **Rule:** fuse rating ≥ 125 % of the normal continuous load and **never above the wire's safe amps.** Example: an 8 A lamp circuit on 12 AWG: fuse at 10–15 A (not 30).
- Salvaged automotive fuses and breakers suit DC at 12–24 V. **Do not use AC-only breakers on DC** at higher voltage (they may not break the arc). **Flag: uncertain above 48 V.**
- No fuse available: a thin copper strand can be improvised, but test it under load so it blows well before the wire gets hot. Prefer a real fuse.
- **Spare fuses** are a priority salvage item.

### 6.4 Connections

1. Strip about 10 mm of insulation without nicking the wire.
2. **Crimp** ring/butt connectors, or **solder** (rosin-core) and cover with tape or heat-shrink.
3. Use **ring terminals** on battery posts; grease the joint.
4. Tug-test every joint.
5. Outdoors, seal against moisture with tape, wax or silicone.

### 6.5 Switches and outlets

- Use switches rated for the DC current (DC arcs are harder to extinguish than AC). Automotive switches and relays are ideal.
- Use **a different plug shape** for 12 V than for 120 V (e.g. cigarette-lighter sockets).

### 6.6 Wiring checklist

- [ ] Wire sized for current and drop
- [ ] Fuse next to every battery positive
- [ ] Main disconnect easy to reach
- [ ] No exposed conductors
- [ ] Polarity labelled
- [ ] Battery in a vented, protected spot
- [ ] Ground for any AC system; frames bonded
- [ ] Cable supported and not chafing
- [ ] Panel wires protected from snow slide and animals
- [ ] System diagram drawn and kept

### 6.7 Wiring troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Lights dim | Voltage drop, weak battery | Measure at load and battery; thicker wire |
| Wire or connector warm/hot | Undersized wire, loose joint | **Turn off**; tighten/replace |
| Fuse keeps blowing | Short or overload | Disconnect loads; find the short with the meter |
| Smell of burning | Overheating | **Disconnect the battery at once** |
| Nothing works | Blown fuse, loose connection, dead battery | Follow the steps below |

**"Nothing works" in order:**
1. Battery voltage at the terminals (below ~11.5 V at rest: flat; charge it).
2. Voltage on the far side of the main fuse. None: replace the fuse **only after** finding why it blew.
3. Voltage at the controller's battery terminals, then load terminals (LVD may have tripped).
4. Voltage at the load's terminals (voltage lost in between: a loose joint or thin wire).
5. Load itself: try it on another circuit.

More fault-finding trees: Vol 10 Ch 4.

### 6.8 Commissioning test: before you first power a new system *(new in pass 4)*

Do these in order with **everything disconnected and fuses pulled**. Tick each one.

1. [ ] **Continuity check:** with the meter on continuity or ohms, battery positive cable to battery negative cable (through the open fuse holder): **no beep, very high resistance.** A beep here is a short. Find it before going on.
2. [ ] **Polarity check:** with the meter on DC volts, confirm which panel lead is positive and which battery post is positive. Mark both with red tape.
3. [ ] **Each load, one at a time:** confirm no short across its terminals (no beep) before it joins the circuit.
4. [ ] **Insert the main fuse** (or close the disconnect) and watch for sparks, smell and heat. Fuse holds? Good.
5. [ ] **Measure** voltage at the battery, controller and furthest load. Record the numbers; the drop between battery and load should be under 3 %.
6. [ ] **Switch on loads one at a time**, feeling cables and connectors after 10 minutes. Warm is acceptable; hot is not.
7. [ ] **Connect the panel last**, tarp off last (3.5). Confirm the controller charges.
8. [ ] **Write the date, voltages and fuse sizes on a label** inside the box.

**Re-check after one week and after the first storm:** every joint by hand (with the system off), looking for green corrosion, discoloured insulation and loose clamps.

---

## 7. Engine Generators

Engine mechanics and fuels are in Vol 5 Ch 4 and Ch 2; this section covers the electrical use.

### 7.1 Realistic role

Gasoline and diesel gensets are **short-lived**: fuel degrades (gasoline in 3–12 months untreated), supplies run out, engines wear. Use them for **intense jobs** (charging a bank, a power tool, pumping water), not continuous use.

### 7.2 Safe operation

1. **Outdoors only**, at least 6 m from doors, windows and vents, exhaust pointing away. **Carbon monoxide kills in minutes.** A garage is not outdoors. A canopy open on all sides is acceptable; a closed or three-sided shed is not. (CO rules: Vol 1 Ch 3 §9.)
2. **Dry:** under cover from rain and snow but with free airflow; never in standing water.
3. **Cool before refuelling.** Fuel spilled on a hot exhaust ignites. Store fuel away from the genset in approved cans.
4. **Ground** per the manual (usually frame to a ground rod).
5. **No backfeeding** into house wiring; use a proper transfer switch or run cords directly to appliances.
6. Use heavy-gauge **extension cords**; never daisy-chain.
7. **Check oil** every use.
8. **Cold starts:** at −20 °C a block heater or warmed battery and winter-grade oil help; no starting fluid on engines with glow plugs or heaters.

### 7.3 Using a generator to charge a battery bank

- A **battery charger/inverter** converts AC to DC. A 100 Ah bank, half depleted, takes about 5–8 hours with a 10 A charger, including the slow top-off. Bigger chargers do not shorten the final hours much.
- Run the generator at a **steady load** (about 50–75 %); light loads waste fuel and foul the engine.
- A salvaged **car alternator** (12 V) belt-driven by a small engine can charge a battery directly: fit a regulator and a fuse, and guard the belt. **Never disconnect the battery while an alternator is running:** it makes a damaging voltage spike.

Fuel storage and ethanol/biodiesel: Vol 5 Ch 2 (**not duplicated here**).

---

## 8. Small Hydro and Wind: the Electrical Side

Turbine, waterwheel and windmill construction is in Vol 5 Ch 1. This section keeps only what an electrician needs. Water and wind run day and night, including winter when solar is weak, but need a suitable site and more maintenance.

### 8.1 Small hydro: estimating output

**P (W) ≈ 5 × head (m) × flow (L/s)** for a typical small system (about 50 % efficient).

| Head | Flow | Approx. power |
|---|---|---|
| 3 m | 20 L/s | 300 W |
| 10 m | 5 L/s | 250 W |
| 30 m | 2 L/s | 300 W |

**Head:** vertical drop between intake and turbine (a long clear hose filled with water, or a level and measuring stick). **Flow:** time a bucket of known volume (10 L in 2 s = 5 L/s), or measure channel cross-section and float speed.

**Worked example.** 8 m drop; a 10 L bucket fills in 4 s: 2.5 L/s. P ≈ 5 × 8 × 2.5 = **100 W**, about **2,400 Wh/day**: more than most small households need. Measure again in **mid-winter**; prairie creeks can drop sharply or freeze.

**Frost and ice** are the main problems: intakes freeze, pipes burst, wheels stop. Bury pipe below frost depth (often 1.5–2.4 m in central Alberta) or design it to drain down. **Flag: site dependent.** Be a good neighbour: do not dam a stream completely; think of downstream users and fish.

### 8.2 Small wind: electrical and safety points

- Central Alberta average wind at 10 m is roughly 3–5 m/s in many places (**verify locally**). Small turbines start at about 3–4 m/s and give meaningful output above 6 m/s. Measure before you build.
- Site on open ground with the **tower at least 9 m above anything within 150 m**.
- **Tower safety:** falls kill. Use a hinged (tilt-up) tower so you work at ground level, guyed in at least three directions. Not near power lines; never in wind.
- **Furling:** the turbine must turn itself out of the wind in storms (hinged tail or offset rotor) or it will destroy itself.
- **Stay clear of the blade circle** during trials. Ice thrown from blades can injure: keep people and animals away.

### 8.3 Generators for hydro and wind: salvaged machines

You need a machine that makes 12–48 V when turned slowly.

| Source | Type | Notes |
|---|---|---|
| **Permanent-magnet DC motors** (treadmill, scooter, wheelchair) | DC | Spin as a generator: voltage rises with speed. Add a diode to stop battery drain |
| **Car alternator** | AC → DC | Needs ~1,500+ rpm and a field supply, so gearing up; inefficient at low speed |
| **Brushed universal motors** (drills, vacuums) | Various | Poor generators |
| **Hard-disk and speaker magnets** | Magnet source | Neodymium is strong: keep fingers clear; keep away from electronics and pacemakers |
| **Induction motor** (squirrel-cage) | AC | Can generate if spun above synchronous speed with capacitors. **Advanced; mains voltage; flag.** |

**To test any machine:**
1. Spin it by hand or with a drill at a **known rpm** (count turns for 10 s).
2. Meter on DC volts (rectify first if AC); note volts and rpm.
3. Volts per rpm → rpm needed for 14 V. Example: 3.5 V at 200 rpm = 0.0175 V/rpm → 800 rpm for 14 V. If your turbine gives 200 rpm, you need gearing or a different machine.
4. Check heating and noise.

**Rectify** AC with four (single-phase) or six (three-phase) diodes rated for at least twice the expected current, on a metal heat-sink. Fuse the output.

### 8.4 Always protect the generator: dump loads

- A wind or hydro generator must **never run without a load.** If the battery disconnects (blown fuse, controller opens), the generator races, its voltage soars, and it can destroy electronics or injure someone.
- A **diversion (dump) controller** sends extra power to a **dump load** (resistor, heating element, bank of bulbs) when the battery is full. **Size the dump load at or above the generator's maximum power**, and mount it where heat is safe (an element in a tank of water is ideal).
- **Match the element to the system voltage (correction in pass 4).** Power in a resistor = V² ÷ R, so a **household 120 V water-heater element (1,500 W, about 9.6 Ω) on a 12 V system dumps only about 15 W** (12² ÷ 9.6): almost nothing. Options:
  - Use **12 V loads**: automotive headlight bulbs (about 55 W each; six bulbs ≈ 330 W), or a 12 V heater/defroster element.
  - Run the dump at **48 V** with 120 V elements (48² ÷ 9.6 = 240 W each), or wire several elements in parallel.
  - Check any dump load by measuring its resistance and working out V² ÷ R **before** you rely on it. A dump load that is too weak is the same as having none.
- **Do not rely on a single part.** A dump controller can fail. For wind, add a manual way to stop the rotor (tail-furl rope or a brake) and keep a spare controller.
- A **short-circuit brake** (shorting the leads of a three-phase generator through a heavy switch) slows a turbine in an emergency. Apply it when practical, not at full power in a gale, and have someone experienced review your design. **Flag.**

### 8.5 Winding your own coils and rewinding motors

**Materials:** enamelled copper magnet wire (from motors, transformers, solenoids, ballasts), a winding jig (wood block with end plates), epoxy or varnish (shellac works), tape, a hand counter.

#### 8.5.1 Rewinding or repairing a motor

1. **Before removing the old winding,** record the **turns**, wire size, coil pitch (slots spanned) and connection pattern. Photograph or draw them.
2. **Strip** the old winding; save the wire.
3. **Insulate slots** with paper, fibreglass or thin plastic sheet.
4. **Wind** coils with the same turns and gauge, tight and tidy, without scraping the enamel.
5. **Connect** as noted; insulate joints.
6. **Test** continuity and insulation (no short to the frame) with a meter. Dip in varnish or shellac and dry warm (60–80 °C), preferably twice.
7. Test run at reduced voltage; check for heat.

**Common mistakes:** miscounted turns (count twice); a reversed coil (adjacent coils must alternate polarity as in the original); scraped enamel causing shorted turns (the motor hums and overheats); wire too thick for the slot.

#### 8.5.2 Winding a permanent-magnet alternator (axial-flux)

Two steel discs hold magnets facing each other, with flat coils fixed between them.

```
  side view                          top view (12 magnets, 9 coils)
  ┌────────────┐ steel disc          N S N S N S N S N S N S  ← magnets alternate
  │ N  S  N  S │ magnets             [coil][coil][coil]...    ← 9 flat coils, evenly spaced
  │  ░ coil ░  │ ← fixed stator      3 phases: coils 1-4-7, 2-5-8, 3-6-9
  │ S  N  S  N │ magnets
  └────────────┘ steel disc          rotor turns on a shaft; stator stays still
```

1. **Target:** battery voltage plus a little (14–15 V for a 12 V system) at a reachable rpm (e.g. 150–300).
2. **Voltage is proportional to turns × speed × magnet strength.** Do not rely on calculation alone: **wind one coil, mount it, spin the rotor at a known speed, measure, then scale the turns.**
   - *Scaling example (pass 4):* a trial set of 50 turns per coil gives 8 V (rectified, no load) at 200 rpm. For 14 V at 200 rpm: 50 × 14 ÷ 8 ≈ **88 turns per coil**. Check the wire still fits the coil space. If not, use thinner wire or aim for a higher rpm. Under load the voltage sags, so leave a margin: aim for the cut-in rpm to be a little below the speed your turbine actually reaches in light wind.
3. Use an **even number of magnets with alternating poles** (check with a compass; the needle's north end is attracted to a magnet's south face). For three-phase a common arrangement is 12 magnets with 9 coils.
4. Wind coils on a jig (equal turns each); join in series to raise voltage.
5. **Cast** coils in epoxy or resin to hold them and shed heat.
6. Rectify and fuse the output (8.3).
7. **Keep air gaps small but safe:** the rotor must never touch the coils.

Use thicker wire for low-voltage, high-current machines and thinner for higher voltage; fill the coil space well so resistance stays low. **Flag: iterate by testing.** Draw the design in the notebook before building.

**Magnet and machine safety:** neodymium magnets **snap together and break fingers** and shatter if slammed (eye protection); guard all rotating parts; ground the frame.

### 8.6 Hydro/wind troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| No output | Disconnected wire, bad diode, rpm too low | Test; check cut-in speed |
| Output but battery not charging | Voltage too low, reversed diode | Measure at generator and battery |
| Overheating generator | Overload, shorted coil | Check currents; test coils |
| Strange noise | Imbalance, bearing | **Stop and fix** |
| Overspeeding | Load disconnected | Reconnect load; fit dump load |
| Winter freeze | Ice in intake/pipe | Insulate, drain-down, heat trace |

---

## 9. Grounding and Lightning Protection

### 9.1 Risk in central Alberta

Central Alberta has some of the highest lightning activity in Canada, mostly **June through August**, with hail and strong winds. **Flag: verify local frequency.** Roof arrays, wind towers and long wire runs attract and conduct strikes.

### 9.2 Personal rules

- **30/30 rule:** if thunder follows lightning within 30 seconds, go indoors; wait **30 minutes** after the last thunder.
- Do **not** work on panels, towers or wiring in a storm. Do not shelter under a lone tree.
- Stay away from metal fences, wire and water.
- **Disconnect equipment** before a storm (9.5).
- Caught in the open with no building or closed vehicle: get off ridges and away from lone trees, poles and water; **spread a group out** several metres apart; stay low without lying flat. The "lightning crouch" gives little real protection, so do not wait for a storm in the open if you can move toward shelter. Safety comes from a building or closed vehicle.
- A person struck by lightning is **safe to touch**; start CPR if the heart has stopped (Vol 1 Ch 4).

### 9.3 Grounding (earthing)

Grounding gives fault and surge current a safe path into the earth and keeps metal parts from becoming live.

**Materials:** copper-clad or galvanised steel rod (2.4–3 m / 8–10 ft; the Canadian Electrical Code is understood to call for 3 m rods on a service ground, **verify**), copper wire (6 AWG or thicker), corrosion-resistant clamps, a hammer or post driver.

**Steps:**
1. Choose a spot near the system, moist if possible.
2. **Drive the rod fully in.** Frozen ground is very difficult: install in summer. In dry or rocky soil use two or three rods 2–3 m apart linked with heavy wire, or bury a long bare copper wire in a trench.
3. Clamp the wire securely.
4. **Bond** panel frames, rack, metal tower, inverter and generator frames and any metal you want protected to the same ground. In vehicle-style DC systems the battery negative is bonded to the chassis; in AC systems follow the inverter manual. **Separate unconnected grounds can create dangerous voltage differences.**
5. **Winter:** frozen ground has much higher resistance. Frost in central Alberta often exceeds 1.5 m, so shallow rods give poor protection in winter. Flag local variation.
6. Keep wires short and straight; avoid sharp bends.

### 9.4 Lightning rods and air terminals

- A **lightning rod** on a tall pole or the ridge, joined by thick copper wire straight down to its own ground rod, gives lightning a better path than your roof or equipment. Use **at least 6 AWG copper, ideally 2 AWG**. **Flag: verify against a lightning-protection standard.**
- A rod roughly protects a cone below it with base radius about equal to its height. A rough rule only: **partial protection**.
- Keep rod conductors **a metre or more** from other wiring.
- Bond the lightning ground to the electrical ground.

### 9.5 Protecting equipment

1. **Disconnect before a storm:** open the panel disconnect, pull panel leads at the controller, unplug antennas and long cables. A surge arrester helps with small spikes, not a direct strike.
2. **Keep wire runs short.** Twist positive and negative together to reduce induced voltage.
3. **Bury wires** where possible; use grounded metal conduit.
4. **Install surge arresters** (varistors, gas tubes) close to the equipment with short, thick wire to ground.
5. **Wind tower:** ground rod at the base and each guy anchor; bond the tower.
6. After a nearby strike, **inspect** everything: burn marks, melted insulation, smell of smoke. Check the roof space for smouldering for several hours.

### 9.6 Grounding and lightning checklist

- [ ] Ground rod driven to full depth (below frost where possible)
- [ ] All metal parts bonded to one ground
- [ ] Heavy copper to ground, short and straight
- [ ] Lightning rod or mast with its own path to ground (where used)
- [ ] Panel disconnect easy to operate
- [ ] Antennas and long cable ends can be unplugged
- [ ] Household knows the storm drill

### 9.7 Storm-drill checklist

- [ ] In May: walk the system (ground clamps, rod, panel mounts, tower guys)
- [ ] Storm approaching: unplug radios and antennas, open panel disconnect, switch off inverter
- [ ] Everyone indoors or in a vehicle; none at the power shed
- [ ] After the storm: look and sniff first, then reconnect step by step (battery, controller, panel)

---

## 10. Starting Out: Step-by-Step Project

**A minimum workable system: one panel, one controller, one battery, lights and radio charging.** Allow a day.

**Materials:**
- 1 salvaged panel (50–150 W), voltage and current tested
- 1 charge controller (matching battery voltage)
- 1 deep-cycle battery (or two car batteries in parallel), at least 70 Ah
- Fuses sized to wire and controller ratings (e.g. 20 A panel, 30 A battery/load)
- 10–12 AWG wire (about 20 m), ring terminals, crimp tool or solder, tape
- 12 V LED lamps, a switch, a 12 V socket
- A vented battery box; a ground rod
- Multimeter

**Steps:**
1. Cover the panel with an opaque tarp. Build the mount with a clear south view and fasten it securely.
2. Place the battery box in a **cold-protected, ventilated** spot away from bedrooms.
3. Run the panel wires through conduit to the controller. **Do not connect the panel yet.**
4. Run the **commissioning test (6.8)** with the fuse out.
5. Fit a **fuse** on the battery positive; connect the battery to the controller's battery terminals (first).
6. Connect the **panel** to the controller (tarp off last).
7. Check the controller shows charging; battery voltage should rise toward 14 V.
8. Connect loads to the controller's load terminals or a fused distribution block.
9. Ground the frame and mount.
10. Label everything and **write down** the readings.
11. Re-inspect after the first week and after the first storm.

**Common mistakes:** no fuse at the battery; wire too thin; battery in a living space; panel connected before battery; batteries left flat in winter; no ground rod. (Full list: Sections 0 and 12.)

---

## 11. Cross-References and Scope Notes

- Fire, heat, light, CO and fire safety: Vol 1 Ch 3 (§9); settlement fire planning: Vol 6 Ch 6.
- First aid, CPR, burns: Vol 1 Ch 4.
- Hand tools and metalworking (mounts, towers, lead): Vol 4 Ch 1 and Ch 2.
- Waterwheels, turbines, windmills (mechanics): Vol 5 Ch 1.
- Fuels: Vol 5 Ch 2. Engines and machines: Vol 5 Ch 4.
- Wells, pumps and tanks: Vol 6 Ch 4.
- Electronics, radio, communications: Vol 9 Ch 3.
- Where to find parts: Vol 9 Ch 6.
- Fault-finding trees: Vol 10 Ch 4. Quick tables: Vol 10 Ch 2.
- Physics background (work, power, energy): Vol 7 Ch 2.

### 11.1 Symptom → where to look *(new in pass 4)*

| You notice | Go to |
|---|---|
| Lights dim or flicker | 6.7, 5.7 |
| Nothing works | 6.7 ("nothing works" steps) |
| Fuse keeps blowing | 6.7, 6.3 |
| Battery won't hold charge | 5.8, 5.7 |
| Battery hot, smelly or swollen | 5.8, 1.6 |
| Controller shows no charging | 3.8, 3.9 |
| Inverter shuts off | 4.4 |
| Wind/hydro generator races or overheats | 8.4, 8.6 |
| Storm approaching | 9.7 |
| Someone shocked | 1.4 |

---

## 12. Key Warnings, Compact Card

> **DEAD means dead: test it.**
> **Fuse every battery wire, and size the fuse to the wire.**
> **Over 50 V DC and all AC can kill.**
> **Ventilate batteries; no sparks; no flame.**
> **Panels are always live in daylight.**
> **Wind and water generators need a load, and the dump load must match the system voltage.**
> **Generators outdoors only: carbon monoxide.**
> **Storm coming: disconnect and keep away.**
> **Wire thickness matters more than you think.**
> **Keep batteries charged in winter.**

---

## Revision pass 4 — log and open items

**Changed in pass 4:**
- Corrected: dump-load text (a 120 V heating element on a 12 V system dumps almost nothing; now explained with V² ÷ R and options); battery top-up order (cover exposed plates before charging, fill to level after); panel short-circuit current test limited to single panels, not high-voltage strings.
- Added: power-budget worksheet and system-voltage guide (2.5); snow, roof and ladder safety (3.10); GFCI and wet-location AC note (4.2); commissioning test before first power-up (6.8); alternator layout sketch and turn-scaling worked example (8.5.2); symptom-to-section index (11.1); step 4 of the starter project now calls the commissioning test.
- Condensed the earlier revision logs into this one. The chapter is now above the ~7,000-word guideline because it is a reference chapter; if space is needed, trim sections 5.9, 9.6 and 9.7 (their content is repeated elsewhere) first.

**Earlier passes (summary):** pass 3 added electrical-fire response, multimeter use, winter panel size, salvage priority, solar-noon times, LVD, temperature-compensated charging, AGM/gel limits, fuse rules, battery capacity test, "nothing works" steps, alternator spike warning, dump-load redundancy and cross-references; it corrected the lightning-crouch, capacitor-charge, high-voltage-rescue and 1/0 AWG wording.

**Still open (for future passes):**
- Verify ampacity, wire-resistance, freezing-point and temperature-compensation figures against the Canadian Electrical Code (CSA C22.1) and battery maker data. All figures are approximate.
- Verify Alberta full-sun hours, wind and lightning data against local records; add local tables.
- Have someone with practical experience review the dump-load, short-brake and induction-generator text.
- Add a proper drawn diagram for the axial-flux alternator (pass 4 gives a text sketch only) and coordinate the power-budget sheet with Vol 9 Ch 3; add notes on salvaged lithium only if a safe procedure can be given.
- Check all cross-references once chapter numbers are final.
