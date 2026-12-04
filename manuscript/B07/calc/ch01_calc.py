"""B07 ch01 arithmetic. Run: python3 ch01_calc.py > ch01_calc.out.txt"""
import math
from datetime import date

# 1. Geometric day length (no refraction), longest and shortest day
decl = 23.44
for lat in (0, 10, 15, 20, 53):
    x = math.tan(math.radians(lat)) * math.tan(math.radians(decl))
    half = math.degrees(math.acos(-x))
    longest = 2 * half / 15
    print(f"lat {lat:2d}: longest {longest:5.2f} h, shortest {24-longest:5.2f} h, swing {2*longest-24:5.2f} h")

# 2. Rain gauge with a funnel wider than the jar
d_funnel_cm = 20.0
area_cm2 = math.pi * (d_funnel_cm / 2) ** 2
vol_ml = 630.0
print(f"funnel area {area_cm2:.1f} cm2; {vol_ml} mL -> {vol_ml/area_cm2*10:.1f} mm rain")
# 1 mm on 1 m2 = 1 L
print("1 mm on 1 m2 =", 0.001 * 1 * 1000, "L")
roof = 6 * 4
print(f"18 mm on {roof} m2 roof = {18*roof} L before losses")

# 3. Dry-season length example
last_rain = date(2027, 4, 28); first_rain = date(2027, 11, 3)
n = (first_rain - last_rain).days
print("dry days between last and first counted rain:", n, "; plus 30 =", n + 30)

# 4. Onset example: rain log (day number, mm)
log = {1: 14, 2: 9, 16: 6, 17: 22, 18: 11, 22: 8, 27: 15, 33: 30, 38: 4, 41: 19}
def two_day(d): return log.get(d, 0) + log.get(d + 1, 0)
print("days 1-2 total", two_day(1), "; gap after day 2 =", 16 - 2 - 1, "dry days")
print("days 17-18 total", two_day(17), "; days 16-18 total", log[16]+log[17]+log[18])
days = sorted(d for d in log if d >= 17 and log[d] >= 1)
gaps = [b - a - 1 for a, b in zip(days, days[1:])]
print("dry gaps after day 17 up to day 47:", gaps, "max", max(gaps))
print("total days 16..41:", sum(v for d, v in log.items() if d >= 16))

# 5. Grass curing transect
dead, green = 68, 32
print("curing %:", 100 * dead / (dead + green))

# 6. Evaporation over dry season at 5 mm/day planning figure
print("5 mm/day x 189 d =", 5 * 189 / 1000, "m ; x 219 d =", 5 * 219 / 1000, "m")
