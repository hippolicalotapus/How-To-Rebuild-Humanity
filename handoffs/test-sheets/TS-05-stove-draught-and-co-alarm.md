# TS-05 Stove draught and CO alarm check

**Purpose.** (a) Measure the draught of an existing chimney with a water-column gauge and compare with the A01 Ch3 stove chapter's table. (b) Verify that a working CO alarm is present, in date and sounding when tested. This is a **check of an existing installed appliance**, not a way to create carbon monoxide.

**Hazards.** Never run a fuel appliance, generator, grill or engine indoors to test an alarm. The only permitted alarm test is the alarm's own test button. If the alarm sounds on its own, or anyone has headache, nausea, dizziness or drowsiness near a burning appliance, follow A01 Ch3 s.11: get everyone out into fresh air, wake sleepers, call for help. This sheet is not a safety certificate (A01 Ch3 s.8.6).

**Time.** 1 hour for the draught test (stove must burn 15 minutes). **Cost.** Nothing.

## Materials
- A clear flexible tube about 1 m long (aquarium or garden hose-grade clear tube), water, a ruler, tape, a 6 mm hole already in the flue pipe about 0.5 m above the stove (or a draught-test fitting), a stove screw to close it afterwards.
- A U-tube made by bending the tube against a board; inclined slope 1:10 for easier reading (A01 Ch3 s.8.6, Table 11).
- A CO alarm that meets a recognised standard, with its date of manufacture and replacement date visible.
- A fire extinguisher or bucket of sand nearby; the stove log (A01 Ch3 s.16).

## Steps: alarm
1. Locate the alarm: near sleeping areas and at least the distance from the stove the maker's instructions give. Write the make, model, date code and replacement date from the label.
2. Press the test button for the time the maker states. It should sound. Record yes or no and date.
3. Check batteries or mains indicator; record. An alarm past its end date is replaced (A01 Ch3 s.9).

## Steps: draught
1. Light the stove normally and let it burn for 15 minutes (A01 Ch3 s.8.6).
2. Connect one tube end to the pipe hole; leave the other end open in the room. Set the water so both sides read zero before connection. Read the difference in height after the fire has burned 15 minutes. Convert: 1 mm of water = 9.81 Pa.
3. Close the hole with the screw afterwards. Check for smoke leaks with a smouldering stick near joints.
4. Write the weather, outdoor temperature and wind.

## Expected readings (from the chapter, Table 11; typical drafts listed, not targets)
| Draught (Pa) | 4 | 8 | 12 | 20 | 30 |
|---|---|---|---|---|---|
| Water-column height (mm) | 0.41 | 0.82 | 1.22 | 2.04 | 3.06 |
| Reading along a 1:10 inclined tube (mm) | 4.1 | 8.2 | 12.3 | 20.5 | 30.7 |

The chapter states that the draught at a given installation varies by a factor of two to three with weather and that this is a "test aid", not a safety certificate. The worked example is 12 Pa. Reproduce the arithmetic: `python3 review/calc/a01_stove_chimney_co_checks.py`. Smoke-pencil or smouldering-stick check: smoke should be drawn into the stove at the door; if it leaks out at any joint, stop using the stove.

## Results table (blank)
| Item | Result | Date |
|---|---|---|
| CO alarm make, model, replacement date | | |
| Alarm test button sounds? (yes/no) | | |
| Alarm position (room, height) | | |
| Outdoor temperature (C), wind | | |
| Water column (mm), vertical U-tube | | |
| Reading along inclined tube (mm), slope 1:10 | | |
| Draught (Pa) = mm × 9.81 | | |
| Smoke leak at joints? | | |
| Chimney inspected / swept date | | |

Draught well outside the 4-30 Pa range in the chapter's table? Yes / No. If yes, do not use the stove until a competent person (gas fitter or WETT-type chimney inspector, if reachable) has looked at it.

Tester: ____________  Date: __________


## Update 2026-12-04 (X3): correction to the pass line
The "Draught well outside the 4-30 Pa range" question above treats 4-30 Pa as a pass range. It is not: the 4 to 30 Pa row in Table 11 of A01 Ch3 is only a unit-conversion table (water-column height for typical drafts). Other chapters give a **minimum**: A01 Ch3 s.8.6 step 4 "about 12 Pa is often quoted for wood stoves" (UNVERIFIED), and A06 Ch2B s.9.8 "target 12.5 to 25 Pa at the collar with a hot fire; below 10 Pa expect smoke; over 40 Pa a stove may burn too hot" (excerpt-level sources: RDOS British Columbia 0.05-0.10 in. w.c., another vendor 0.04-0.08 in. w.c.). Use these rules on this sheet until a gas fitter or chimney inspector says otherwise:
- **Below 10 Pa (about 1 mm of water on the vertical tube, 10 mm on the 1:10 tube) with a hot fire: do not leave the stove burning unattended; check for the causes listed in A06 Ch2B s.9.8 (starved room, cold flue, blockage, low cap, house exhausting air) and have a competent person look at it before regular use.** The readings 4 and 8 Pa in the table above are therefore **not** acceptable results for regular use.
- 10 to 12.5 Pa: borderline; record weather and wind and repeat on a colder day.
- 12.5 to 25 Pa: in the target range of A06 Ch2B.
- Above 40 Pa: check for overfiring.
These thresholds are Source-supported at excerpt level only, **Not specialist-reviewed**; they come from review packet RP-3 claim C16. The sheet is not a safety certificate. Add one row to the results table by hand: "Result against the thresholds above: below 10 / 10-12.5 / 12.5-25 / above 40 Pa".
