# A03 — Wound irrigation you can measure, and steam sterilising that works at prairie altitude

Status: additive development draft for Volume A03 (Medicine, healthcare and public health). Extends original Vol 3 Ch 1 §5.2 (boiling and pressure sterilising), §6.1–6.2 (cleaning a wound, improvised irrigator) and §6.7 (decision chart). Original text is unchanged. Calculations: review/calc/A03_wound_steriliser_calc.py (output beside it as .out.txt; figures by review/calc/A03_make_figures.py).

**Verification: Draft; arithmetic Calculation-checked; physics models not physically tested; NOT specialist-reviewed.** Sources actually read this run are listed in §19. Anything marked [UNVERIFIED] has no source read. This chapter does not replace training or a clinician. It deals only with how hard to wash a wound, how to check that your washing device is strong enough, and how to make a steam steriliser reach the temperature it is supposed to reach at your elevation. When to close, which wound is dangerous and what to do for infection stay with Vol 3 Ch 1 §6–7.

## 1. Purpose
Most wound deaths in a world without hospitals start as a dirty wound that was washed too gently, or as a "sterile" instrument that was not. Both are measurement problems that a household can solve with a tape measure and a clock.

1. **Irrigation.** The original says "forceful stream" and "0.5–1 L for a small cut, 3–5 L or more for dirty wounds", but gives no way to tell whether a bottle, syringe or baster is actually forceful enough, or too forceful. §5–§9 give a target pressure, a range test that needs only a tape measure, and flow and time tables.
2. **Steam sterilising.** The original says the gauge must read higher at altitude and to run longer with a weighted canner "[UNCERTAIN]". §10–§13 replace that with a computed gauge reading and hold time for 650–1,050 m, show why a weighted 15 psi regulator and a typical electric pressure cooker fall short, and show how much longer to run.
3. **Supply and energy.** §14 sizes the boiled water, fuel and dressing stock for a small group.

## 2. Principles
1. **Mechanical cleaning beats chemistry.** Volume and jet strength remove dirt and bacteria. No antiseptic substitutes for them (original §6.2).
2. **There is a window of pressure.** A common clinical working range is about 8–15 psi (55–103 kPa) at the wound surface. Below it, removal is poorer; above 15 psi, healthy tissue can be damaged and bacteria may be driven deeper (§19 sources). Figures differ between sources (§19), so treat the range as a working target, not a law.
3. **Pressure comes from force divided by area.** A small plunger gives more pressure for the same thumb force than a large one. A soft squeezed bottle gives little. Gravity gives almost nothing.
4. **Test the device, not the label.** The jet range over a floor (§7) tells you its pressure without a gauge.
5. **Steam sterilises by temperature, and temperature is set by absolute pressure.** At altitude the air above the pot is thinner, so the same gauge reading means less absolute pressure and cooler steam.
6. **Time and temperature trade off.** Each 10 °C lost makes killing about ten times slower (an assumed standard value; §11.2). A cooler steriliser can still work if run much longer, but only if the load itself reaches temperature.
7. **"Cleaner" is not "sterile".** Boiled instruments are disinfected. Sterile is needed for anything that enters deep tissue, a birth or a surgical field (original §5.2).

## 3. Prerequisites
- Hand-washing, gloves or a bag, a clean corner, a light (original Ch 1 §3, §5.1).
- Clean drinkable water. Doubtful water: boil or filter and boil (original §6.2 step 5).
- A tape measure or a 1 m stick, and a floor you can wet.
- For §10 onward: a pressure canner with a **dial gauge you trust** (checked against a second gauge if possible), a vent, a rack and a good seal. Know your elevation (§12).

## 4. Materials and standards (four operating conditions)
| Item | Standard | Resource-constrained | Emergency | Last resort |
|---|---|---|---|---|
| Irrigator | 20 or 35 mL plastic syringe, no needle | 12–60 mL syringe from a feeding or dosing kit; turkey baster | Soft bottle with 1–2 holes (§9: weaker) | Pour from a height or a cup with a gentle trickle; compensate with volume |
| Irrigant | Drinkable tap or well water | Boiled and cooled water (§14) | Clear stream or rain water, strained through clean cloth, then boiled if time allows | Any clear water; do not delay a heavily soiled wound to boil |
| Splash shield | Cut a hole in a clean plastic cup, push syringe tip through | Shaped clean card or bag | Hold a clean cloth around the wound edge | Face away; use eye protection |
| Waste catch | Basin or tray | Bucket, pan, towel | Plastic sheet on the ground | Dig-away spot; dispose per Vol 3 Ch 2 |
| Steriliser | Pressure canner with dial gauge, vent and rack | Canner with weighted regulator (§11) | Pressure cooker with unknown gauge, only for disinfection | Boil 20 min (original §5.2) and accept "disinfected" |
| Checks | Autoclave indicator tape; thermometer reading to 125 °C | Thermometer for syrup or candy | None | Time and pressure only |

No procedure here ends at "obtain a manufactured part": a syringe tip can be replaced with a pierced bottle cap, a dosing syringe can be improvised (§8.3), and every measurement uses a ruler, a stool and a clock.

## 5. Target and why: pressure at the wound
**Working range: 8–15 psi (55–103 kPa) at the wound surface.** This is the range reported in the nursing and wound-care sources read for this chapter (§19), with a stated upper limit of 15 psi. One review of irrigation devices cites guidance of 4–15 psi (§19); one blog page gave much higher values (25–35 psi) that I did not accept because no primary source was read for them. Treat 8 psi as a minimum to aim for and 15 psi as a ceiling.

Convert units: 1 psi = 6.895 kPa. 8 psi = 55.2 kPa; 15 psi = 103.4 kPa.

**Jet model used here.** Water leaving a hole at speed v hits the wound with a stagnation pressure of about ½ρv², ρ = 1,000 kg/m³. For the target range:
| Impact pressure | kPa | Jet speed |
|---|---|---|
| 4 psi | 27.6 | 7.4 m/s |
| 8 psi | 55.2 | 10.5 m/s |
| 10 psi | 68.9 | 11.7 m/s |
| 15 psi | 103.4 | 14.4 m/s |
This model is an estimate of the same kind of quantity that wound-care studies measure at the wound surface; I have not shown that the two are identical. Treat all pressure figures from here as ±30 % until a physical check (§9.4).

## 6. How hard can I push? (force and area)
**Formula:** P = F ÷ A (inside the syringe or bottle), with A the plunger or squeezed area. The jet at the exit is then about the same pressure, less a few percent of loss.

Worked example 1 (35 mL syringe): inner diameter about 23 mm, A = π × 0.023² ÷ 4 = 4.15 cm². A 20 N push (about the weight of 2 kg) gives 20 ÷ 0.000415 = 48 kPa = 7.0 psi.

Worked example 2 (squeeze bottle): a hand squeezing a soft bottle presses on an effective area of perhaps 40 cm² (assumed). A hard 60 N squeeze gives 60 ÷ 0.0040 = 15 kPa = 2.2 psi.

**Table 1. Pressure from thumb or hand force (script output).** Plunger diameters are typical values I assumed, not measured; measure your own barrel with a ruler (§8.2).
| Device | Plunger diameter | 10 N | 20 N | 30 N |
|---|---|---|---|---|
| 12 mL syringe | 16 mm | 7.2 psi | 14.4 | 21.6 |
| 20 mL syringe | 20 mm | 4.6 | 9.2 | 13.9 |
| 35 mL syringe | 23 mm | 3.5 | 7.0 | 10.5 |
| 60 mL syringe | 26.5 mm | 2.6 | 5.3 | 7.9 |
| Soft bottle, 40 cm² squeezed | — | 30 N: 1.1 psi | 60 N: 2.2 | 100 N: 3.6 |
| Gravity, 1 m head of water | — | 1.42 psi | | |
| Gravity, 2 m head of water | — | 2.85 psi | | |

[UNVERIFIED] The thumb force range 10–30 N is an assumption for an adult, not a measurement. Weak hands, cold hands and gloves lower it.

**Reading the table.**
- A 20 mL or 35 mL syringe with a firm adult push reaches the 8–15 psi window. A 12 mL syringe can overshoot above 15 psi at 20 N, so push gently.
- A squeezed bottle probably gives **2–4 psi**, below the working range. The original's pinhole bottle (§6.2) is a real tool, but a weak one. If it is all you have, compensate with more volume and a closer, steadier jet, and say so on the wound card.
- Gravity, even from a 2 m height, is only 2.85 psi. Use it for trickling large volumes, not for dislodging debris.

## 7. The range test: measure the jet with a tape measure
**Method.** Fill the device. Hold the nozzle level, exactly h above a flat floor (1.00 m is convenient: a table edge or the top of a stool), pointed horizontally. Squeeze or push as you would on a patient and mark where the stream first lands, x, measured horizontally from directly below the nozzle.

**Derivation.** Fall time t = √(2h/g). Speed v = x/t. Pressure P = ½ρv² = ρ g x² ÷ (4h).

**Formula:** P (kPa) = 9.81 × x² ÷ (4 × h) with x and h in metres. Divide by 6.895 for psi.

**Table 2. Landing distances for h = 1.0 m (script):**
| Pressure | Landing distance x |
|---|---|
| 4 psi | 3.35 m |
| 8 psi | 4.74 m |
| 15 psi | 6.49 m |

For h = 0.5 m: 8 psi lands at 3.35 m, 15 psi at 4.59 m. For h = 1.5 m: 8 psi at 5.81 m, 15 psi at 7.95 m.

Worked example: stream lands 3.0 m from a 1.0 m nozzle: P = 9.81 × 9.0 ÷ 4 = 22.1 kPa = 3.2 psi. Below target: use a smaller plunger, a stronger push, or add volume.

See Figure 3 (development/illustrations/A03/A03-fig3-irrigator-range-test.svg).

**Limits of the test.** It uses a single speed measure and ignores air drag, so it slightly underestimates the pressure. A hand-held jet varies from push to push; take three tries and use the middle value. It shows jet speed, not the pressure transmitted through a wound's blood and tissue. It has not been physically run for this chapter.

## 8. Steps for irrigation
### 8.1 Standard (syringe)
1. Hands, gloves, light, pain relief if available (original §6.2 steps 1–3).
2. Fill a clean basin with irrigant; draw it up. Do not use a needle.
3. Wash the skin around the wound (original step 4).
4. Hold the syringe tip 2–5 cm above the wound, aimed in at an angle so the flow washes dirt out, not deeper in. Push steadily. A small cut needs the original's 0.5–1 L; a dirty, deep or large wound needs 3–5 L or more, which is 86 fills of a 35 mL syringe for 3 L (§9.2).
5. Look inside with a light; remove grit with clean tweezers; irrigate again (original steps 6–8).
6. Write the volume, time and device on the wound card.

### 8.2 Measure your syringe
Measure the plunger's outside diameter with a ruler; the inner barrel is about the same. Compute A = π d² ÷ 4. Pressure = your push ÷ A. For a rough push measure, press a kitchen or bathroom scale with your thumb to the force you use on a patient; 1 kg of reading = 9.81 N.

### 8.3 Improvised delivery when no syringe exists
1. **Squeeze bottle.** Clean soft bottle, 1–2 holes of about 1–2 mm punched with a hot nail from the inside out. Test as in §7. Expect 2–4 psi.
2. **Turkey baster or bulb syringe.** Low pressure, small volume per squeeze; test as in §7.
3. **Enema bag or hose.** Gravity only, 1.4–2.9 psi per metre or two of height; good for liters of trickling flow in large, dirty wounds.
4. **Smaller opening on a big syringe.** Fit a plastic tube end or a pierced cap to reduce the exit hole. This raises the exit velocity and flow resistance, so the push needed rises. Test again.
5. **Splash shield.** A cut-open plastic cup around the nozzle catches spray.

### 8.4 Emergency and last resort
- A heavily soiled wound far from help: start with the best clean water you have, wash early, and boil later water for the next washes. The original says not to delay washing to boil water if the stream is clear and drinkable.
- If the device cannot reach 8 psi, use **more volume, closer aim and repeated passes** and say so on the wound card. This is an unproven compensation, not an equivalent.

## 9. Flow, volume and time (and what the numbers mean)
### 9.1 Formula
Flow through a round hole at pressure P: Q = C_d × A × √(2P/ρ), with C_d about 0.6 for a sharp-edged hole (assumed typical value). Time = volume ÷ Q.

### 9.2 Table 3: flow from one hole (script)
| Hole | 4 psi | 8 psi | 15 psi |
|---|---|---|---|
| 1.0 mm | 3.5 mL/s | 4.9 | 6.8 |
| 1.5 mm | 7.9 | 11.1 | 15.2 |
| 2.0 mm | 14.0 | 19.8 | 27.1 |
| 3.0 mm | 31.5 | 44.5 | 61.0 |

Time to deliver, one hole at 8 psi:
| Hole | 0.5 L | 1 L | 3 L | 5 L |
|---|---|---|---|---|
| 1.5 mm | 0.7 min | 1.5 | 4.5 | 7.5 |
| 2.0 mm | 0.4 | 0.8 | 2.5 | 4.2 |
| 3.0 mm | 0.2 | 0.4 | 1.1 | 1.9 |

Worked example: 35 mL syringe with a 2.0 mm tip at 8 psi: 19.8 mL/s, so a barrel empties in 35 ÷ 19.8 = 1.8 s, and 3 L takes 86 fills. A bottle with two 1.5 mm holes at 4 psi: 2 × 7.9 = 15.7 mL/s; 3 L in 3.2 min, jet speed 7.4 m/s.

Takeaway: pressure and volume can both be delivered; the limit is usually how long the operator can keep a firm push. Plan **two people**: one irrigates, one refills.

### 9.3 Cross-checks
The flow table ignores the narrow tube-friction loss of a needle; this is why a needle (not recommended here) changes the numbers. The model checks cleanly only for a plain hole.

### 9.4 What has not been tested
No syringe, bottle or baster was fired in a physical test for this chapter. A cheap test the owner can do: the §7 range test with a tape measure, three tries per device, recorded on a results form (X3 task). Until that is done, all pressure values above are model estimates.

## 10. Steam sterilising: why altitude matters
Steam is hotter when it is under higher absolute pressure. A gauge reading is **above the local air pressure**, and air pressure falls with elevation. So at the same gauge reading the steam is cooler at altitude.

**Required absolute pressure for 121 °C steam:** 205 kPa (IAPWS-IF97 saturation pressure, checked by the script against the 100 °C check value 101.418 kPa).
**Standard atmosphere:** P_air = 101.325 × (1 − 2.25577×10⁻⁵ h)^5.25588 kPa, h in metres. Weather moves the real value by a few kPa.
**Gauge reading needed:** P_gauge = 205.0 − P_air.

Worked example (Red Deer, ~905 m): P_air = 90.9 kPa; gauge = 205.0 − 90.9 = 114.1 kPa = 16.55 psi. At sea level the same calculation gives 15.04 psi.

**Table 4. Dial-gauge reading for 121 °C (script):**
| Place (approximate elevation, [UNVERIFIED], check yours) | Air pressure | Gauge reading | Increase over sea level |
|---|---|---|---|
| Sea level | 101.3 kPa | 15.04 psi | — |
| Edmonton ~668 m | 93.6 | 16.17 | +1.13 psi |
| Red Deer ~905 m | 90.9 | 16.55 | +1.51 |
| Lethbridge ~920 m | 90.8 | 16.58 | +1.53 |
| Calgary ~1,045 m | 89.4 | 16.77 | +1.73 |
| 1,500 m | 84.6 | 17.47 | +2.43 |

Figure 4 (development/illustrations/A03/A03-fig4-gauge-vs-altitude.svg) plots this.

**Comparison with the original.** The original says +1.5–2 psi at 650–900 m. The computation gives +1.1 psi at 668 m and +1.5 psi at 905 m, so the original is about right at the top of its range and slightly high at the bottom. This is logged as C-A03-3 for the register. The conservative practice for a dial gauge is still to round up (e.g. 16.5–17 psi in central Alberta), because a slightly hotter steam is harmless and a cooler one is not.

## 11. Weighted regulators, electric cookers and time
### 11.1 A weighted 15 psi regulator does not compensate
A weight lifts when the **gauge** pressure reaches its rating, not the absolute pressure. At altitude the steam inside is therefore under 15 psi above thinner air, and cooler than at sea level (script, 15 psi weight):

| Place | Steam temperature | Time multiplier | 30 min reference becomes |
|---|---|---|---|
| Sea level | 120.95 °C | 1.01 | 30 min |
| Edmonton 668 m | 119.73 | 1.34 | 40 min |
| Red Deer 905 m | 119.31 | 1.48 | 44 min |
| Lethbridge 920 m | 119.28 | 1.49 | 45 min |
| Calgary 1,045 m | 119.06 | 1.56 | 47 min |
| 1,500 m | 118.26 | 1.88 | 56 min |

The original says "30–40 minutes" for a weighted canner at 650–900 m. Computed values are 40 min at 668 m and 44 min at 905 m, so the original is a little short at the upper end of its altitude range (C-A03-3).

### 11.2 How the multiplier is computed (the assumption behind it)
**Formula:** multiplier = 10^((121.0 − T) ÷ z), with z = 10 °C. The z-value (the temperature rise that speeds killing tenfold) is a conventional value used for the heat-resistant spore standard in sterilisation work; I did **not** read a source confirming 10 °C in this run [UNVERIFIED]. The reference of 30 min at 121 °C for wrapped items in a gravity-displacement steriliser is from the CDC 2008 guideline (§19).

Worked example: 119.31 °C: multiplier = 10^((121.0 − 119.31)/10) = 10^0.169 = 1.48; 30 × 1.48 = 44.3 min.

**Limits.** The multiplier assumes the load itself reaches the steam temperature. A tight bundle or a closed tin heats late and lengthens the real time: wrap loosely, use small packs, and do not stack. The multiplier is an extrapolation, not a validated cycle. If you can place a cheap indicator strip, do so. This is a planning rule that must not be claimed as proven.

### 11.3 Electric pressure cookers
Many household electric pressure cookers operate at about 70 kPa gauge. With that figure and the script (assumption, not a measurement of any model):
| Place | Steam temp | Multiplier | 30 min becomes |
|---|---|---|---|
| Sea level | 115.4 °C | 3.6 | 109 min |
| Edmonton 668 m | 114.0 | 5.1 | 152 min |
| Calgary 1,045 m | 113.2 | 6.0 | 182 min |

The extrapolation is far, and the time of 2–3 hours is not a validated cycle. **Treat such a cooker as a disinfector, not a steriliser,** as the original says. If it is all you have for items entering tissue, prefer boiling plus chemical measures and accept that the result is "disinfected" (original §5.2).

### 11.4 Boiling is lower at altitude
Water boils at about 97.8 °C at 668 m, 97.0 °C at 905 m and 96.5 °C at 1,045 m (script). The original's 20-minute boil should be started at a full rolling boil; do not shorten it.

## 12. Steps for steam sterilising at altitude
**Standard.**
1. Know your elevation. Use a map, a survey mark, or a reliable local figure [UNVERIFIED: values above are approximate]. Note the day's weather: low-pressure systems cut air pressure a few kPa.
2. Look up the gauge reading in Table 4 (round up by about 0.5 psi if unsure).
3. Check your dial gauge. If you can, compare against a second gauge or a thermometer in a vent; a gauge that is off by 2 psi invalidates the whole table.
4. Wrap instruments loosely in clean cotton; place in a loosely lidded jar or tin on the rack above the water. Never seal a jar or tin airtight (original §5.2).
5. Vent steam steadily for 10 minutes before closing the vent (air left in the pot lowers temperature).
6. Bring up to the Table 4 reading and **start timing then**: 30 min for wrapped loads, matching the CDC time (§19).
7. Hold the reading; do not let it dip. If it dips below the reading, restart the clock at the point where it is regained.
8. Let pressure fall to zero on its own; do not open early.
9. Keep wrapped; date the pack; re-sterilise after a week or if damp or torn (original §5.2).

**Weighted regulator (resource-constrained).** Use the §11.1 times, e.g. 45 min at Red Deer.

**Emergency.** Gauge unknown or cooker of unknown pressure: boil 20 min at a full boil, let air-dry on a boiled cloth, and use the result as "disinfected" only. Declare it as such on the wound card.

**Last resort.** Dry heat or flame: flame the instrument until it glows, then cool in air. This ruins temper and edges of fine tools (Vol 4 Ch 5 on heat treatment) and it is not equivalent to sterilising; use only for a single use on a crude tool.

## 13. Measurements to keep
- Date, time, load, gauge reading reached, time held, elevation used, who ran it.
- A running log of any pot that failed to reach pressure, with the cause (seal, vent, heat).

## 14. Boiled water, fuel and dressings: sizing
### 14.1 Energy to boil irrigation water
**Formula:** Q = V × 4.186 kJ/(kg·K) × (T_boil − T_start). At 668 m, T_boil = 97.8 °C (script).
| Volume | Heat (from 5 °C) | At 15 % stove efficiency (assumed) | Dry wood at 15 MJ/kg |
|---|---|---|---|
| 1 L | 0.39 MJ | 2.6 MJ | 0.17 kg |
| 3 L | 1.16 | 7.8 | 0.52 |
| 5 L | 1.94 | 12.9 | 0.86 |
| 10 L | 3.88 | 25.9 | 1.73 |

The A01 chapter on fuel (development/A01/A01-ch3-20261203T201012Z-firewood-and-fuel-budget.md) gives net heat from 14.3 MJ/kg (20 % moisture wood); the 15 MJ/kg used here is a round upper figure. Substitute the A01 figures if you want a stricter budget. The 15 % efficiency is an assumption.

### 14.2 Cooling to a comfortable temperature
Mix boiling and cold boiled water to 37 °C: for a 5 L batch, 1.68 L boiling (at 100 °C) plus 3.32 L cold boiled water at 5 °C (script, simple mixing). Never irrigate with hot water.

### 14.3 Illustrative stock formula
Inputs: wounds W, dressing days D, changes per day c, first wash L_1 litres, wash per change L_c litres.
Dressing changes = W × D × c. Irrigant = W × L_1 + W × D × c × L_c.
Worked example (inputs are illustrative, **not** evidence of real rates): W = 10, D = 5, c = 1, L_1 = 4, L_c = 0.5: 50 dressing changes; 40 L + 25 L = 65 L of irrigant. Boiling 65 L at the §14.1 rate needs 65 × 0.39 = 25 MJ of heat, 169 MJ at 15 % efficiency, about 11 kg of dry wood. Choose your own rates from your community's record.

## 15. Inspection, tests and acceptance
- **Irrigator accepted** when the §7 test lands in the 8–15 psi band over three tries, or the wound card records a lower figure and the compensation (§8.4).
- **Steam run accepted** when the log shows the Table 4 reading held for the full time with a trusted gauge. An indicator strip or a thermometer in the vent line is better evidence than a gauge alone.
- **Pack accepted** when dry, sealed from dust, dated and unexpired.
- Never accept a run where the gauge was unknown, the seal leaked, or the pot was not vented.

## 16. Failure modes and troubleshooting
| Symptom | Likely cause | Action |
|---|---|---|
| Jet lands short of 8 psi mark | Large plunger, weak push, big exit hole, soft bottle | Smaller plunger, smaller tip, two operators; log lower pressure and add volume |
| Jet beyond the 15 psi mark | Small plunger with a strong push | Ease off; use a 35 or 60 mL barrel |
| Wound looks cleaner but swells later | Debris left or bacteria driven in by too strong or too angled a jet | Re-irrigate gently, check for foreign matter, watch (original §7) |
| Syringe tip fires off or leaks | Loose fit | Push-fit with a tight collar of tape |
| Gauge reaches reading too quickly | Air left in pot | Re-vent 10 min |
| Pressure cannot be held | Seal damage, vent partly open | Stop; replace the seal or do not use for sterilising |
| Gauge reads strangely | Gauge error | Compare against a second gauge or thermometer; if unknown, drop to "disinfected" |
| Packs wet after run | Too much water, no rack or cooling too fast | Re-wrap and rerun |
| Rust on instruments | Poor drying or soap residue | Dry fully; light oil on non-contact steel |
| Steam burns | Opening under pressure | Never open until zero (original §5.2) |

## 17. Maintenance, resource use, environmental limits, risks
- **Maintenance.** Replace seals. Test the gauge against a reference each season. Clean the vent. Wash syringes in boiled soapy water; rinse; air-dry in a clean cloth. Do not reuse needles; discard sharps safely (original §5.5).
- **Resource use.** Irrigation is cheap per use: a syringe, a few litres of water and 0.2–1 kg of wood. The steriliser uses 30–60 min of hot fuel; use it for batched loads.
- **Environmental limits.** Cold hands lower thrust. Freezing water must be thawed and boiled; keep a thermos. Weather changes air pressure a few kPa: allow +0.5 psi margin.
- **Risks.** Steam burns and rupture; scalds; sharps; over-forceful irrigation that damages tissue; false assurance from a bad gauge; claiming "sterile" for something that was only disinfected. Do not irrigate the eye with the wound pressures here; do not irrigate a penetrated eye (original §6.5).

## 18. Cross-references
- Original Vol 3 Ch 1 §3 (hand-washing), §4 (disinfectants), §5.2 (sterilising), §5.5 (sharps), §6.2–6.7 (wound care, tetanus, decision chart), §7 (infection ladder), §11 (supplies), §13 checklists B and F.
- A03 rehydration chapter (development/A03/A03-ch1-20261203T200000Z-rehydration-field-chapter.md) for fluids in patients with large wounds or burns.
- A03 disinfectant arithmetic (development/A03/A03-ch1-20261203T200554Z-disinfectant-arithmetic.md) for bleach mixes and 0.025 % wound irrigation caution.
- A01 chapters on firewood and fuel budget and stove safety.
- Vol 4 Ch 5 (heat treatment) on tempering effects of flaming tools. Cross-reference not re-checked this run.
- Vol 3 Ch 2 (sanitation) for disposal of wound waste. Cross-reference not re-checked this run.

## 19. Sources and verification status
Read this run (2026-12-03): 
1. Lee H. et al., "Analysis of flow rate and pressure in syringe-based wound irrigation using Bernoulli's equation", Scientific Reports 2022, PMC9440234 (full text read via scrape). It cites AHCPR guidance of about 10–15 psi, a lower limit of effective removal and a 15 psi damage limit; it also reports 8 psi with a 19G needle on a 35 mL syringe in earlier work, while its own model found lower pressures at some flow rates; and flow ranges for 8–15 psi by needle gauge. **Secondary use only**: I used it for the 8–15 psi working range and the point that needles complicate the numbers.
2. Search excerpts (not full text) from Nursing Made Incredibly Easy (2007), "A fount of wound irrigation tips" (avoid pressures above 15 psi), a Clinician.com article (4–15 psi range) and Wound Management & Prevention (Edlich and Thacker 7–8 psi, 35 mL syringe with 19G). A PEMBlog page gave 25–35 psi; not accepted. These conflict on the lower bound and the needle and device; flagged.
3. CDC Guideline for Disinfection and Sterilization in Healthcare Facilities (2008), Steam Sterilization page: 30 minutes at 121 °C in a gravity-displacement steriliser for wrapped supplies; 4 min at 132 °C prevacuum (excerpt read).

Computed and checked: all arithmetic in the script; saturation pressure by IAPWS-IF97 region 4 with a check against 101.418 kPa at 100 °C; ISA air pressure; Q = C_d A √(2P/ρ).
Not read: the z-value source; a pressure-canner manufacturer manual; local elevations; thumb-force data; hand squeezing area; any sterility indicator standard.

**Verification label: Draft; arithmetic Calculation-checked; irrigation pressure model not physically tested; NOT specialist-reviewed.**

**Specialist review needed:** clinician or wound-care nurse (irrigation pressure window, needle-free technique, when to stop); infection-prevention practitioner or sterile-processing specialist (cycle time, load size, whether the extrapolated times are acceptable); a person with a calibrated gauge to check canners.

## 20. Corrections and notes (additive; originals unchanged)
- **C-A03-3 (altitude gauge increments and weighted-regulator time).** Original §5.2 step 4 says +1.5–2 psi at 650–900 m and 30–40 min for a weighted canner. Computed: +1.1 psi at 668 m, +1.5 psi at 905 m; weighted 15 psi regulator time 40–44 min for a 30 min sea-level reference, under an assumed z = 10 °C. Proposed note: keep the original, add Table 4 and §11.1. Status: Proposed; needs the z-value and a canner-manual check; Tier 2 style.
- **C-A03-4 (pinhole bottle strength).** Original §6.2 describes a bottle with 1–2 mm holes as an irrigator giving "a jet". Model estimate: 2–4 psi by hand squeeze, below the 8 psi working floor. Proposed note: keep the original and state that a syringe is stronger; compensate with volume. Status: Proposed; physical range test not done.

## 21. Print-first and checklist
Print Figures 3 and 4 and Tables 2 and 4 on one sheet and pin it near the wound-care corner. No QR codes or online content are needed.

**Pre-use card:** □ Device tested (§7) □ Volume target set □ Waste catch ready □ Second person □ Wound card open □ Gauge reading for my elevation written on the steriliser lid □ Pack dates checked.
