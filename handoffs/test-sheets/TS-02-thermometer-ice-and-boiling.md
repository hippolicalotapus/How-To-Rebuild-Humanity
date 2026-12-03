# TS-02 Thermometer check in ice water and boiling water

**Purpose.** Find out whether your thermometer reads true at two fixed points, so the books' temperatures (cooking 70-82 C, danger zone 4-60 C, water, tempering colours, dew point) can be believed on your instrument. A07 Ch1A (line 142, temperature standards) says to use melting ice as the 0 C mark and **not** to use boiling water as 100 C on the prairies without correcting for altitude.

**Time.** 30 minutes. **Cost.** Nothing. **Hazard.** Boiling water scalds: pot on a stable surface, handle turned in, children out of the room.

## Materials
- The thermometer(s) to be tested (kitchen, meat, dial or glass).
- Crushed ice or snow, clean water, a tall insulated cup or pot.
- A pot and heat source for boiling; a clock.
- Your local elevation (map contour or town sign) and, if you have one, the day's station pressure.

## Steps: ice point (0 C)
1. Fill the cup to the top with crushed ice or snow. Add just enough cold water to fill the gaps. Stir for 1 minute.
2. Put the thermometer in so the sensing part (the first 5-6 cm) is covered and not touching the cup wall or bottom. Stir gently. Wait until the reading stops moving (1-3 min for a glass thermometer, 15-30 s for a digital probe).
3. Read to the nearest division. Repeat after adding more ice. Write the reading.

## Steps: boiling point
1. Bring clean water in a pot to a full rolling boil. Keep the thermometer sensing part in the water or steam, bulb not touching the pot, at least 5 cm deep.
2. Read once the reading is steady for 30 seconds. Write the reading and the elevation.
3. Compare against the expected value below for your elevation. The difference between the **expected** and the **observed** value is the error at that point. If both points have the same error, the instrument is offset; if different, it has a scale error.

## Expected readings (calculation, not measurement)
| Point | Expected | Basis |
|---|---|---|
| Ice point | 0.0 C (within about 0.1 C for fresh water ice) | A07 Ch1A line 142 |
| Sea level boiling | 100.0 C at 101.3 kPa | Antoine fit, review/calc/A07_standards_calc.py |
| Edmonton, about 670 m | about 97.8 C (93.5 kPa, standard atmosphere) | Antoine constants in A07 Ch1A and ISA pressure; weather moves it by about 0.3-0.5 C |
| Calgary, about 1,045 m | about 96.5 C (89.4 kPa) | same |
| Banff, about 1,400 m | about 95.4 C (85.6 kPa) | same |

These figures come from a standard atmosphere. A weather system changes the boiling point by about 0.3 C. They are calculation only; they have not been compared with a published table in this repository. The boiling point of salty water or hard-water minerals is also slightly higher: use clean water.

## Results table (blank)
| Thermometer (make / type) | Ice reading | Ice error (reading - 0) | Boiling reading | Elevation (m) | Expected boiling | Boiling error | Pass (both errors within 1 C)? |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

Rule used by the books: a thermometer whose error exceeds 1 C at either point is not used for food-safety limits (70, 74, 82 C) until corrected; write the correction on the thermometer with tape. Correction to add: ______ C.

Tester: ____________  Date: __________  Weather (clear/stormy): __________
