# C04 ch07 arithmetic. Example inputs are invented for illustration; run: python3 -I ch07_calc.py
print("1. Watch drift: seconds per day -> days until a given error")
for spd in (0.5, 1, 2, 5):
    print(f"  {spd} s/day: {spd/86400*1e6:.1f} ppm; 60 s error after {60/spd:.0f} d; 5 min after {300/spd:.0f} d")
print("2. Dose = rate x hours (invented rates, uSv/h)")
for rate in (3, 5, 10, 20):
    for h in (8, 20):
        print(f"  {rate} uSv/h x {h} h = {rate*h/1000:.3f} mSv")
print("3. Hours to reach the FAA-recommended 1 mSv pregnancy limit at invented rates")
for rate in (3, 5, 10, 20, 100):
    print(f"  {rate} uSv/h -> {1000/rate:.0f} h")
print("4. 0.5 mSv in one month = hours at invented rate")
for rate in (5, 10, 20):
    print(f"  {rate} uSv/h -> {500/rate:.0f} h")
print("5. Noon sun-shadow clock: sun moves 15 deg/h = 1 deg per 4 min")
for deg in (1, 2, 5):
    print(f"  {deg} deg of bearing error = {deg*4} min")
print("6. Sun moves 0.25 deg per minute; a 1 m pole's shadow tip (at low sun, ~1 m shadow) moves about this per minute (mm):")
import math
print(f"  {1000*math.radians(0.25):.1f} mm per minute (small-angle, shadow length 1 m, sun low and shadow crossing at right angles)")
