"""B04 ch 1 arithmetic. Run: python3 ch01_calc.py
Checks every worked number in ch01-what-changes-from-the-core.md.
The rain series is ILLUSTRATIVE (made up for the worked example), not a record.
"""
import math

# 1. Day length by latitude, geometry only (no refraction, sun as a point).
#    hours = (2/15) * acos(-tan(lat) * tan(decl)), decl = +/-23.44 deg at the solstices.
print("Day length, hours (shortest day, longest day), geometry only")
for lat in (40, 45, 50, 55, 60):
    out = []
    for decl in (-23.44, 23.44):
        x = -math.tan(math.radians(lat)) * math.tan(math.radians(decl))
        out.append(2 / 15 * math.degrees(math.acos(x)))
    print(f"  lat {lat}: {out[0]:.1f} h, {out[1]:.1f} h")

# 2. Funnel gauge magnification = (funnel diameter / tube inside diameter)^2
D, d = 120.0, 40.0
mag = (D / d) ** 2
print(f"Funnel {D:.0f} mm, jar {d:.0f} mm: magnification {mag:.1f}; 27 mm in jar = {27/mag:.1f} mm rain")
D2, d2 = 150.0, 47.0
mag2 = (D2 / d2) ** 2
print(f"Funnel {D2:.0f} mm, jar {d2:.0f} mm: magnification {mag2:.2f}; 51 mm in jar = {51/mag2:.1f} mm rain")

# 3. Illustrative 30-day log: rain (mm), rag test (D dry, M damp, W wet), wind force
rain = [6, 11, 0, 2, 14, 9, 0, 0, 3, 18, 22, 4, 0, 0, 0, 0, 1, 7, 12, 0, 5, 9, 0, 0, 16, 8, 3, 0, 0, 6]
rag = "WWMWWWMDWWWWMDDDMWWMWWMDWWWMDW"
wind = [5, 6, 4, 4, 7, 6, 3, 2, 4, 7, 8, 5, 3, 2, 2, 3, 4, 5, 6, 3, 4, 6, 3, 2, 7, 6, 4, 3, 2, 5]
assert len(rain) == len(rag) == len(wind) == 30
total = sum(rain)
raindays = sum(1 for r in rain if r >= 1)
run = best = 0
for r in rain:
    run = run + 1 if r < 1 else 0
    best = max(best, run)
print(f"Total {total} mm; rain days (>=1 mm) {raindays}; dry days {30-raindays}; longest dry run {best} days")
print(f"Rag test: dry {rag.count('D')}, damp {rag.count('M')}, wet {rag.count('W')}")
print(f"Days at force 6 or more: {sum(1 for w in wind if w >= 6)}; force 8 or more: {sum(1 for w in wind if w >= 8)}")
print(f"Wettest day {max(rain)} mm; mean per rain day {total/raindays:.1f} mm")

# 4. Roof litres: 1 mm on 1 m2 = 1 L; plan area 40 m2; efficiency 0.8
A, eta = 40.0, 0.8
print(f"Roof {A:.0f} m2 x {total} mm x {eta} = {A*total*eta:.0f} L in the month; per day {A*total*eta/30:.0f} L")
people, need = 5, 15
print(f"Need {people} x {need} x 30 = {people*need*30} L; surplus {A*total*eta - people*need*30:.0f} L")
print(f"Longest dry run {best} d x {people*need} L/d = {best*people*need} L of storage to bridge it")

# 5. Drying-day fraction
print(f"Drying days {rag.count('D')}/30 = {rag.count('D')/30*100:.0f} %")
