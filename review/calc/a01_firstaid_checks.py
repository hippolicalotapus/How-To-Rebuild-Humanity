"""A01 Vol01 Ch4 first aid and trauma basics: calculations.
Run: python3 review/calc/a01_firstaid_checks.py   (exit 1 if any check fails)
ASSUMED / REMEMBERED (not re-read from a primary source this run; flagged unverified in the chapter):
 - estimated blood volume 70 mL/kg adult male, 65 mL/kg adult female, 80 mL/kg child, 85 mL/kg infant;
 - hemorrhage class bands I <15 %, II 15-30 %, III 30-40 %, IV >40 % of blood volume (ATLS-style teaching bands);
 - Parkland burn formula 4 mL/kg/%TBSA over 24 h, half in the first 8 h (the original chapter says 3-4);
 - rule of nines (adult); household teaspoon masses: level sugar 4.2 g, level table salt 6 g (measure your own spoon);
 - tissue / material conductivities, wood bending strength, human resting heat output (see tables).
Web reads of Parkland/tourniquet pages were refused (permission) on this run, so NOTHING here is Source-supported."""
import math, sys
fails = 0
def chk(n, g, w, t):
    global fails
    ok = abs(g - w) <= t
    print(("PASS " if ok else "FAIL ") + f"{n}: got {g:.5g} want {w:.5g} +/-{t}")
    fails += (not ok)

print("== T1 estimated blood volume (EBV) and hemorrhage-class volumes ==")
EBV = {"adult male": 70, "adult female": 65, "child": 80, "infant": 85}  # mL/kg
def ebv_L(kg, grp): return kg * EBV[grp] / 1000
chk("EBV 70 kg male L", ebv_L(70, "adult male"), 4.9, 1e-9)
print("weight kg / group | EBV L | 15 % | 30 % | 40 % (L)")
for kg, g in ((70, "adult male"), (55, "adult female"), (90, "adult male"), (30, "child"), (15, "child"), (8, "infant")):
    v = ebv_L(kg, g)
    print(f"{kg:3d} {g:12s} | {v:5.2f} | {0.15*v:5.2f} | {0.30*v:5.2f} | {0.40*v:5.2f}")

print("\n== T2 time to lose 30 % and 40 % of blood volume, 70 kg adult, by constant loss rate ==")
v = ebv_L(70, "adult male")
print("rate mL/min | min to 30 % | min to 40 %")
for r in (50, 100, 250, 500, 1000):
    print(f"{r:6d}      | {0.30*v*1000/r:8.1f}   | {0.40*v*1000/r:8.1f}")
chk("worked: 500 mL/min to 40 % (min)", 0.40 * v * 1000 / 500, 3.92, 0.005)
chk("worked: 100 mL/min to 30 % (min)", 0.30 * v * 1000 / 100, 14.7, 0.005)

print("\n== T3 fracture blood loss as % of EBV (70 kg male, 4.9 L) ==")
for name, L in (("closed femur shaft, ~1 L (original Ch4 s10.3)", 1.0), ("pelvis, 1.5 L (assumed upper planning)", 1.5)):
    print(f"{name}: {100*L/v:.1f} % of EBV")
chk("1 L = % EBV", 100 * 1.0 / v, 20.4, 0.05)

print("\n== T4 tourniquet strap: surface pressure p = F/(w*r) ==")
# thin inextensible strap, tension F (N) around a cylinder of radius r, width w: contact pressure p = F/(w r)
def p_kpa(F, w, circ): return F / (w * (circ / (2 * math.pi))) / 1000
def p_mmHg(F, w, circ): return p_kpa(F, w, circ) * 7.50062
circ = 0.55   # thigh 55 cm, assumed
r = circ / (2 * math.pi)
print(f"thigh circumference {circ} m -> radius {r*100:.2f} cm")
chk("radius cm", r * 100, 8.754, 0.005)
print("strap tension F (N) needed for 40 kPa (300 mmHg) surface pressure, by strap width:")
for w in (0.01, 0.019, 0.038, 0.05):
    F = 40000 * w * r
    print(f"w={w*100:4.1f} cm : F = {F:6.1f} N ({F/9.80665:5.1f} kgf)")
chk("worked F for w=3.8 cm, 40 kPa", 40000 * 0.038 * r, 133.1, 0.1)
print("surface pressure (mmHg) from 100 N strap tension:")
for w in (0.01, 0.019, 0.038, 0.05):
    print(f"w={w*100:4.1f} cm : {p_mmHg(100, w, circ):6.0f} mmHg")
chk("100 N, 3.8 cm width, mmHg", p_mmHg(100, 0.038, circ), 225.1, 0.5)
# windlass take-up: each full turn of a rod of diameter d with strap wrapped on it shortens the loop by about pi*d
print("\nwindlass take-up per turn = pi*(d_rod + t_strap); turns needed to shorten loop by dC:")
for d in (0.010, 0.015, 0.020):
    tk = math.pi * (d + 0.002)
    print(f"rod d={d*100:.1f} cm: take-up {tk*100:.1f} cm/turn; 8 cm slack removed in {0.08/tk:.1f} turns, 15 cm in {0.15/tk:.1f}")
chk("take-up d=1.5 cm, 2 mm strap, cm", math.pi * 0.017 * 100, 5.34, 0.01)
print("torque to hold windlass: tau = F * r_rod_eff (F = strap tension 133 N, r_eff = 0.0085 m):")
tau = 133.1 * 0.0085
print(f"  {tau:.2f} N m  -> a 10 cm free rod end needs a hold-down force of {tau/0.10:.1f} N")
chk("windlass torque N m", tau, 1.13, 0.01)

print("\n== T5 burns: rule of nines sum, Parkland planning numbers ==")
nines = {"head": 9, "each arm x2": 18, "front trunk": 18, "back trunk": 18, "each leg x2": 36, "groin": 1}
tot = sum(nines.values()); print("adult rule of nines total %:", tot)
chk("rule of nines sum", tot, 100, 0)
def parkland(kg, pct, k=4.0): return k * kg * pct          # mL / 24 h
print("Parkland k=4 mL/kg/%: 24-h total L | first 8 h (mL/h) | next 16 h (mL/h)")
for kg, pct in ((70, 20), (70, 30), (70, 40), (50, 20), (90, 30)):
    T = parkland(kg, pct)
    print(f"{kg} kg, {pct} %: {T/1000:5.2f} L | {T/2/8:6.0f} | {T/2/16:6.0f}")
chk("70 kg 20 % total mL (k=4)", parkland(70, 20), 5600, 0)
chk("70 kg 20 % total mL (k=3)", parkland(70, 20, 3), 4200, 0)
chk("70 kg 30 % first-8h mL/h", parkland(70, 30) / 2 / 8, 525, 0)
print("child palm rule: palm incl. fingers approx 1 % TBSA (original); 4 palms burned -> ~4 %")
print("oral feasibility (assumed ceiling 500 mL/h sipping in an alert adult): 70 kg 30 % needs 525 mL/h first 8 h -> at/over ceiling")

print("\n== T6 home oral rehydration mix (1 L water, 6 level tsp sugar, 1/2 level tsp salt) ==")
sugar_g = 6 * 4.2; salt_g = 0.5 * 6.0
M_suc, M_nacl = 342.3, 58.44
suc_mmol = sugar_g / M_suc * 1000; na_mmol = salt_g / M_nacl * 1000
osm = suc_mmol + 2 * na_mmol
print(f"sugar {sugar_g:.1f} g = {suc_mmol:.0f} mmol sucrose; salt {salt_g:.1f} g = {na_mmol:.0f} mmol NaCl (Na {na_mmol:.0f} mmol/L)")
print(f"approx osmolarity {osm:.0f} mOsm/L (WHO reduced-osmolarity ORS: 245 mOsm/L, Na 75 mmol/L, glucose 75 mmol/L -- remembered, unverified)")
chk("sugar g", sugar_g, 25.2, 0.01); chk("salt g", salt_g, 3.0, 0.01)
chk("Na mmol/L", na_mmol, 51.3, 0.1); chk("osmolarity mOsm/L", osm, 176.5, 1.0)
print("a 1.5 g error per level 1/2 tsp of salt (spoon 7.5 g vs 6 g)-> Na mmol/L would be", round(0.5*7.5/58.44*1000, 1))

print("\n== T7 CPR cycle arithmetic ==")
for rate in (100, 110, 120):
    t30 = 30 / rate * 60
    cyc = t30 + 2 * 1.0 + 3.0       # 2 breaths of 1 s plus ~3 s of pauses (assumed)
    frac = t30 / cyc
    print(f"rate {rate}/min: 30 compressions {t30:.1f} s; cycle {cyc:.1f} s; compression fraction {frac:.2f}; per 2 min: {120/cyc:.1f} cycles, {120/cyc*30:.0f} compressions")
chk("30 at 110/min seconds", 30 / 110 * 60, 16.36, 0.01)
print("30 min at 110/min continuous compressions-only:", 30 * 110)
chk("30 min x 110", 30 * 110, 3300, 0)

print("\n== T8 insulating a casualty from frozen ground ==")
# steady conduction: Q = A dT / R,  R = d/k  (m2 K/W per unit area)
A, Tskin, Tg = 0.30, 33.0, -15.0     # contact area m2, skin C, ground C (assumed)
dT = Tskin - Tg
print(f"contact area {A} m2, dT {dT} K. Allowed ground loss Q (W) -> required R (m2K/W) = A*dT/Q, thickness = R*k")
mats = {"wool blanket (loose, k 0.05)": 0.05, "packed spruce boughs (k 0.10)": 0.10, "closed-cell foam pad (k 0.035)": 0.035, "dry straw/hay (k 0.06)": 0.06}
for Q in (15, 20, 30):
    R = A * dT / Q
    print(f"Q={Q} W: R = {R:.2f}; " + "; ".join(f"{m.split(' (')[0]} {100*R*k:.1f} cm" for m, k in mats.items()))
chk("R at 20 W", A * dT / 20, 0.72, 0.001)
chk("boughs thickness cm at 20 W", 100 * 0.72 * 0.10, 7.2, 0.01)
print("resting human heat output ~80-100 W (assumed); shivering can raise it several fold until energy runs out.")

print("\n== T9 two-pole stretcher: pole bending (simple beam, centre load) ==")
def stress(P_total, n_poles, L, d, dyn):
    P = P_total / n_poles; M = P * L / 4; S = math.pi * d**3 / 32
    return dyn * M / S / 1e6
casualty_kg = 100  # patient + blanket, assumed
Ptot = casualty_kg * 9.80665
print("stress (MPa) at 100 kg, 2 poles, span 2.0 m between bearers' hands, dynamic factor 2:")
for d in (0.04, 0.05, 0.06, 0.07):
    print(f"d={d*100:.0f} cm: {stress(Ptot, 2, 2.0, d, 2.0):6.1f} MPa")
chk("5 cm pole, static MPa", stress(Ptot, 2, 2.0, 0.05, 1.0), 20.0, 0.1)
chk("6 cm pole, dyn 2 MPa", stress(Ptot, 2, 2.0, 0.06, 2.0), 23.1, 0.1)
print("Compare with GREEN spruce bending strength of about 35 MPa (remembered; knots, rot and splits lower it a lot);")
print("rule used in the chapter: keep dynamic stress under 1/2 of that, i.e. under ~17 MPa -> pole >= 6.5 cm over 2 m span.")
need = (2.0 * (Ptot / 2) * 2.0 / 4 / (17e6) * 32 / math.pi) ** (1 / 3)
print(f"minimum diameter for 17 MPa limit: {need*100:.1f} cm")
chk("min d cm", need * 100, 6.6, 0.1)

print("\nFAILS:", fails)
sys.exit(1 if fails else 0)
