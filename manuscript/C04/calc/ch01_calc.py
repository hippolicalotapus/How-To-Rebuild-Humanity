# C04 ch01 arithmetic check (task W11). Run: python3 ch01_calc.py
AU_KM = 1.496e8
C_KMS = 299792.458
t = AU_KM / C_KMS
print(f"light time: {t:.0f} s = {t/60:.2f} min")
for v in (400, 800, 1200, 1600, 2000, 2400):
    h = AU_KM / v / 3600
    print(f"CME {v} km/s: {h:.1f} h = {h/24:.2f} d")
print(f"speed for 17.6 h: {AU_KM/(17.6*3600):.0f} km/s")
for name, L in (("30 m cord", 0.03), ("100 m yard line", 0.1), ("2 km fence", 2), ("200 km line", 200)):
    for E in (1, 5, 20):
        print(f"{name}: E={E} V/km -> {E*L:g} V")
print("200 km, 5 V/km, 20 ohm:", 5*200/20, "A")
print("ratio 200 km / 30 m:", 200/0.03)
days = 365.25*11
for g, d in (("G5", 4), ("G4", 60), ("G3", 130), ("G2", 360), ("G1", 900)):
    print(g, f"{d} days per cycle = {100*d/days:.2f} % of days; about 1 day in {days/d:.0f}")
