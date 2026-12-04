#!/usr/bin/env python3
"""X18 run 3, 2026-12-04. Arithmetic behind the corrections to
manuscript/A01/ch02-water-supply.md. Standard library only.
Run: python3 review/calc/X18_A01_ch02_verify_20261204.py
"""
import math

fails = 0
def check(name, got, want, tol):
    global fails
    ok = abs(got - want) <= tol
    if not ok:
        fails += 1
    print(f"{'ok  ' if ok else 'FAIL'} {name}: got {got:.4g}, chapter/source {want:g} (tol {tol:g})")

def well_litres(d_m, depth_m):
    return math.pi / 4 * d_m ** 2 * depth_m * 1000

print("== 1. Well shock dose: what the CDC tables work out to ==")
# CDC "How to Disinfect Wells After an Emergency" (page dated 2025-05-29):
# tables calculated for a chlorine concentration of >100 mg/L, bleach 5 to 9 %.
cdc_dug = {(0.6, 3): 1.66, (0.9, 3): 3.78, (1.2, 3): 6.62, (1.5, 3): 10.41,
           (0.9, 6): 7.56, (1.2, 6): 13.24}
cdc_drilled = {(0.15, 3): 0.118, (0.10, 3): 0.048, (0.20, 3): 0.177, (0.15, 30): 1.18}
for label, tab in (("dug", cdc_dug), ("drilled", cdc_drilled)):
    for (d, h), bleach_l in tab.items():
        v = well_litres(d, h)
        per_1000 = bleach_l / v * 1000
        for pct in (5.0, 5.25, 8.25):
            mg_l = bleach_l * pct * 10000 / v   # 1 % w/v = 10,000 mg/L
            print(f"  CDC {label} {d} m x {h} m: {v:7.0f} L, {bleach_l} L bleach = "
                  f"{per_1000:.2f} L per 1,000 L; at {pct} %: {mg_l:.0f} mg/L")
print("  -> CDC tables use about 2 L of bleach per 1,000 L (1.9 to 2.2 in the cells checked).")
print("  The chapter's old rule, 1 L of 5 % per 1,000 L, gives:")
check("old rule mg/L", 1 * 5 * 10000 / 1000, 50, 0.01)
print("  New rule printed, 2 L of 5 % per 1,000 L:")
check("new rule mg/L", 2 * 5 * 10000 / 1000, 100, 0.01)

print("== 2. Section 17 formula and worked examples at the new dose ==")
def dose(v_l, strength):       # litres of bleach
    return v_l / 1000 * 2 * (5 / strength)
check("785 x d x d x depth, 1.2 m x 2.0 m", 785 * 1.2 * 1.2 * 2.0, 2260, 1)
check("pi/4 form of the same", well_litres(1.2, 2.0), 2260, 3)
v = 2260
check("5 % bleach, L", dose(v, 5), 4.52, 0.01)
check("plus one-tenth -> 5.0 L", dose(v, 5) * 1.1, 5.0, 0.05)
check("8.25 % bleach, L", dose(v, 8.25), 2.74, 0.01)
check("plus one-tenth -> 3.0 L", dose(v, 8.25) * 1.1, 3.0, 0.02)
check("15 cm casing, L per m", well_litres(0.15, 1), 17.7, 0.05)
v2 = well_litres(0.15, 40)
check("40 m in 15 cm casing, L", v2, 710, 5)
check("its dose of 5 %, L", dose(v2, 5), 1.4, 0.03)
check("1.0 m x 3 m well, L", 785 * 1.0 * 1.0 * 3, 2360, 5)
check("its dose with one-tenth, L", dose(2355, 5) * 1.1, 5.2, 0.05)
check("section 20: per 2 m of water in a 1.2 m well, L", dose(2260, 5) * 1.1, 5.0, 0.05)
# cross-check against CDC table cell 1.2 m x 3 m = 6.62 L
check("new rule vs CDC cell 1.2 m x 3 m (L)", dose(well_litres(1.2, 3), 5), 6.62, 0.25)

print("== 3. Ice for horses, by the formula on the Minnesota DNR weight page ==")
# P = A h^2, A = 50 lb per square inch, h in inches (Gold 1971), clear solid ice.
def gold_kg(h_cm, A=50):
    return A * (h_cm / 2.54) ** 2 * 0.45359237
for h in (15, 20, 25, 30, 40):
    print(f"  {h} cm clear ice: {gold_kg(h):6.0f} kg allowable")
check("SI form: kg = 3.5 x cm^2, coefficient", 50 * 0.45359237 / 2.54 ** 2, 3.5, 0.02)
horse_sled = 700 + 150 + 100 + 100     # heavy horse, sled, driver, load (assumed)
team = 2 * 800 + 400 + 100 + 2000      # two heavy horses, sleigh, driver, 2 t load (assumed)
print(f"  assumed horse and light sled {horse_sled} kg -> needs "
      f"{math.sqrt(horse_sled / 3.515):.0f} cm; chapter prints 25 to 30 cm")
print(f"  assumed loaded team and sleigh {team} kg -> needs "
      f"{math.sqrt(team / 3.515):.0f} cm; chapter prints 40 cm or more")
check("25 cm carries (kg)", gold_kg(25), 2197, 5)
check("40 cm carries (kg)", gold_kg(40), 5624, 10)
if gold_kg(25) < horse_sled or gold_kg(40) < team:
    fails += 1; print("FAIL chapter ice figures below the formula")

print("== 4. Pipe string weight (section 14.5) ==")
lb_ft = 2.27                      # 1-1/4 in schedule 40 steel, table value read
kg_m = lb_ft * 0.45359237 / 0.3048
check("1-1/4 in sch 40, kg per m", kg_m, 3.38, 0.01)
check("60 m of it, kg", kg_m * 60, 203, 1)
# independent check from dimensions: OD 1.660 in, wall 0.140 in, steel 7,850 kg/m3
od, wall = 1.660 * 0.0254, 0.140 * 0.0254
area = math.pi / 4 * (od ** 2 - (od - 2 * wall) ** 2)
check("same from dimensions, kg per m", area * 7850, 3.38, 0.03)

print("== 5. Suction lift (section 14.5) ==")
def pressure_pa(alt_m):           # ISA troposphere
    return 101325 * (1 - 2.25577e-5 * alt_m) ** 5.25588
for alt in (0, 650, 700, 1000):
    p = pressure_pa(alt)
    print(f"  {alt:5d} m: {p/1000:.1f} kPa, perfect column {p / (1000 * 9.80665):.2f} m of water")
check("perfect column at 700 m", pressure_pa(700) / 9806.65, 9.5, 0.06)

print("== 6. Hand-pump hours (section 5.6) and Sphere numbers ==")
check("250 people x 20 L at 15 L/min, hours", 250 * 20 / 15 / 60, 5.6, 0.05)
check("500 people x 15 L at 15 L/min, hours", 500 * 15 / 15 / 60, 8.3, 0.05)
check("Sphere (older edition): 500 x 15 L at 16.6 L/min, hours", 500 * 15 / 16.6 / 60, 7.5, 0.05)

print("== 7. Roof catch (section 11.3) ==")
check("100 m2 x 10 mm x 0.8", 100 * 10 * 0.8, 800, 0.1)
check("100 m2 x 250 mm x 0.8", 100 * 250 * 0.8, 20000, 1)
check("100 m2 x 375 mm x 0.8", 100 * 375 * 0.8, 30000, 1)
# Texas Water Development Board: about 1,000 US gal per inch on 2,000 sq ft at about 80 %
gal = 2000 * 0.09290304 * 25.4 * 0.8 / 3.785411784
check("TWDB example, US gal", gal, 1000, 5)

print("== 8. Snow (section 9.1, 9.2) ==")
check("15 L water at 1 in 10, L snow", 15 * 10, 150, 0.1)
check("15 L water at 1 in 15, L snow", 15 * 15, 225, 0.1)

print("== 9. Stored water container rinse (CDC), strength ==")
tsp, quart = 4.92892, 946.353
for pct in (5, 9):
    print(f"  1 tsp of {pct} % bleach in 1 quart: {tsp * pct * 10000 / (quart + tsp):.0f} mg/L")

print(f"\n{'ALL CHECKS PASS' if fails == 0 else str(fails) + ' FAILURES'}")
