"""C04 Ch1 calculations. Run: python3 review/calc/C04_solar_calc.py
All inputs marked ASSUMED are not sourced; see chapter section 21."""
import math
AU_KM = 1.496e8          # 1 astronomical unit, km (standard value)
C_KMS = 299792.458       # speed of light, km/s (exact definition)

print("T1 light travel time Sun-Earth")
t = AU_KM / C_KMS
print(f"  {t:.1f} s = {t/60:.2f} min")

print("T2 CME transit time t = D/v (constant speed ASSUMED; real CMEs decelerate or accelerate)")
for v in (400, 800, 1200, 1600, 2000, 2400):
    h = AU_KM / v / 3600
    print(f"  v={v:5d} km/s -> {h:6.1f} h = {h/24:5.2f} d")
D_wiki = 150e6  # km, figure quoted with 17.6 h on the Wikipedia Carrington page
v_c = D_wiki / (17.6 * 3600)
print(f"  Carrington implied mean speed: 150e6 km / 17.6 h = {v_c:.0f} km/s")
v_c2 = AU_KM / (17.6 * 3600)
print(f"  with 1 AU = 1.496e8 km: {v_c2:.0f} km/s")

print("T3 induced voltage and current V = E*L ; I = V/R  (E values ASSUMED, R values ASSUMED)")
print("   E V/km | L km | V volts")
for E in (1, 5, 10, 20):
    for L in (0.03, 0.1, 1, 10, 100, 500):
        print(f"   {E:5} {L:8} {E*L:10.3f}")
for (E, L, R) in ((5, 200, 20), (10, 200, 20), (5, 500, 20), (5, 100, 20), (5, 200, 5)):
    print(f"  worked: E={E} V/km L={L} km R={R} ohm -> V={E*L} V I={E*L/R:.1f} A")

print("T4 compass deflection d = atan(dB/BH); BH ASSUMED")
for BH in (10, 15, 20, 30):
    row = []
    for dB in (0.1, 0.3, 0.5, 1.0, 1.75):   # microtesla
        row.append(f"{math.degrees(math.atan(dB/BH)):5.1f}")
    print(f"  BH={BH:2} uT: dB 0.1,0.3,0.5,1.0,1.75 uT -> " + " ".join(row) + " deg")
# Edmonton-style check: BH from total F and inclination I (values ASSUMED, unverified)
F, I = 59.0, 77.0
print(f"  BH = F cos I = {F*math.cos(math.radians(I)):.1f} uT for F={F}, I={I} (assumed)")

print("T5 unit check: Dst -800 to -1750 nT = -0.80 to -1.75 uT")

print("T6 Quebec 1989: 9450 MW x 9 h")
print(f"  {9450*9:.0f} MWh = {9450*9/1000:.2f} GWh (upper bound if load were constant)")

print("T7 X-ray flare classes W/m2: X1=1e-4, X10=1e-3, X20=2e-3; ratio X20/M1 =", 2e-3/1e-5)

print("T8 NOAA frequencies converted: G5 4 days per cycle of 11 y")
cyc = 11*365.25
for name, d in (("G5",4),("G4",60),("G3",130),("G2",360),("G1",900)):
    print(f"  {name}: {d} d/{cyc:.0f} d = {100*d/cyc:.2f}% of days")
print("T9 auroral distance: 1 deg latitude =", round(2*math.pi*6371/360,1), "km (R=6371 km)")
for deg in (5, 10, 15, 20):
    print(f"  {deg} deg = {deg*2*math.pi*6371/360:.0f} km")
