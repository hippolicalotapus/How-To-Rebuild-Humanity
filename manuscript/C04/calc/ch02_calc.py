# C04 ch02 arithmetic check (task T3). Run: python3 ch02_calc.py
# Water: 4 L/person/day kit (A01 ch 2 sec 5.1), 7 L "getting by", 20 L healthy.
for n in (2, 4, 6):
    print(f"{n} people: 3 days at 4 L = {n*4*3} L; 3 days at 7 L = {n*7*3} L; 14 days at 7 L = {n*7*14} L")
# Worked example: family of 4, 72 hours, 7 L each a day
print("family of 4, 72 h at 7 L:", 4*7*3, "L =", 4*7*3/20, "pails of 20 L")
# Water heater 180 L (A01 ch1 example) covers days:
print("180 L heater / (4*7 L/day) =", round(180/(4*7), 1), "days")
# Radio: candle/ battery runtime e.g. 4 AA at 2 Ah? keep out. Fuel: generator 0.5 L/h 
# Fuel budget example: 2 h of generator a day at 1.0 L/h (assumed) for 7 days
print("generator 1.0 L/h x 2 h x 7 d =", 1.0*2*7, "L (assumed rate)")
# Freezer eat-first: fridge 4 h, half-full freezer 24 h, full 48 h (CDC via A01)
# Time-line: warning 17.6 h in 1859 case; 17.3 h at 2400 km/s; 51.9 h at 800
AU=1.496e8
for v in (800,1600,2400): print(v, round(AU/v/3600,1),"h")
# Charge-before-arrival: hours of work budget at 17 h minus 4 h sleep
print("work hours in 17.3 h window with 6 h sleep:", round(17.3-6,1))
