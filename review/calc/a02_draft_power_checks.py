"""A02 draft-power chapter calculations. Run: python3 -I review/calc/a02_draft_power_checks.py
Source data: Tillers International TechGuide 2G-210 (Harrigan & Roosenberg), citing ASAE D497.1.
All assertions must pass; printed tables are copied into the chapter."""
import math
g = 9.81
LBF = 4.448222   # N per lbf
FT = 0.3048
IN = 0.0254
fails = []
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.4f} want {want:.4f} tol {tol}")
    if not ok: fails.append(name)

# 1 Sustainable draft = k*m*g
print("\n== T1 sustainable draft, N and kgf (k=0.10 and 0.12) ==")
for m in (400, 500, 600, 700, 800, 1000, 1500, 1633):
    lo, hi = 0.10*m*g, 0.12*m*g
    print(f"{m:5d} kg | {lo:7.0f}-{hi:7.0f} N | {0.10*m:6.0f}-{0.12*m:6.0f} kgf")
# source example 1: 3600 lb team, 10-12% -> 360-430 lbf
chk("source ex1 low lbf", 0.10*3600, 360, 0.5)
chk("source ex1 high lbf", 0.12*3600, 432, 0.5)

# 2 Plough draft table converted to metric
print("\n== T2 moldboard plough draft (ASAE D497.1 via Tillers), at ~2 mph = 3.2 km/h ==")
tab = {6: (320, 490, 740), 8: (420, 650, 990)}
for d_in, vals in tab.items():
    d_cm = d_in*2.54
    for soil, v in zip(("coarse", "medium", "fine"), vals):
        N_per_m = v*LBF/FT
        N_per_cm = N_per_m/100
        spec = N_per_cm/d_cm      # N/cm^2
        print(f"depth {d_in} in ({d_cm:.1f} cm) {soil:6s}: {v} lbf/ft = {N_per_m:6.0f} N/m = {N_per_cm:5.1f} N per cm width | specific draft {spec:4.2f} N/cm2 | at 3 mph x1.10: {N_per_cm*1.1:5.1f} N/cm width")
# source example 1 : 12 in plough, 6 in depth, medium = 490 lbf
chk("12in medium 6in lbf", 490*1.0, 490, 0)
f = 490*LBF
print(f"12-in (30.5 cm) bottom, 15.2 cm depth, medium soil: {f:.0f} N = {f/g:.0f} kgf")
chk("12in medium N", f, 2179.6, 1.0)
# depth scaling check 6->8 in: ratio draft vs ratio depth
for i, soil in enumerate(("coarse", "medium", "fine")):
    r = tab[8][i]/tab[6][i]
    print(f"{soil}: draft ratio 8in/6in = {r:.3f} vs depth ratio 1.333")
    chk(f"depth scaling {soil}", r, 1.333, 0.03)

# 3 Field capacity
print("\n== T3 field capacity ==")
def ach(S_mph, W_ft, FE): return S_mph*W_ft*FE/8.25
def hah(S_kmh, W_m, FE): return S_kmh*W_m*FE/10.0
chk("source 8ft harrow 3.1mph", ach(3.1, 8, 1.0), 3.0, 0.01)
chk("source 8ft harrow FE .71", ach(3.1, 8, 0.71), 2.1, 0.05)
chk("source ex2 two 12in bottoms 3mph FE .6", ach(3, 2, 0.6), 0.44, 0.01)
# metric formula equals imperial formula
S_mph, W_ft, FE = 2.5, 1.0, 0.6
chk("metric==imperial", hah(S_mph*1.609344, W_ft*FT, FE), ach(S_mph, W_ft, FE)*0.404686, 1e-4)
chk("source ex2 days", 10/(6*ach(3,2,0.6)), 3.8, 0.1)
print("ha per 6 h day, one 0.305 m (12 in) bottom:")
for S in (2.4, 3.2, 4.0):
    for FE in (0.50, 0.60, 0.75):
        print(f"  {S} km/h FE {FE:.2f}: {hah(S,0.305,FE):.3f} ha/h  {6*hah(S,0.305,FE):.2f} ha/6h")
lo = 6*hah(3.2, 0.305, 0.50); hi = 6*hah(4.0, 0.305, 0.75)
print(f"Range for ox/horse 3.2-4.0 km/h, FE .5-.75: {lo:.2f}-{hi:.2f} ha per 6 h  (Vol02 4.2 says 0.25-0.5 ha/day)")
chk("lo vs 0.25", lo, 0.25, 0.06); chk("hi vs 0.5", hi, 0.5, 0.06)

# 4 Time over 30 m course; speed table
print("\n== T4 seconds to walk 30 m ==")
for v in (2.0, 2.4, 2.8, 3.2, 3.6, 4.0, 4.5):
    print(f"{v} km/h -> {30/(v/3.6):5.1f} s")
chk("100 ft at 3.0mph s", 100/(3.0*1.466667), 22.7, 0.2)  # source table says 23

# 5 Seconds pendulum
print("\n== T5 pendulum ==")
L = lambda T: g*T*T/(4*math.pi**2)
T = lambda L_: 2*math.pi*math.sqrt(L_/g)
print(f"L for T=2.000 s: {L(2):.4f} m ; T for L=1.000 m: {T(1.0):.4f} s ; 30 cycles for 1.000 m: {30*T(1.0):.1f} s (error {100*(T(1.0)-2)/2:.2f}%)")
chk("seconds pendulum", L(2), 0.9940, 0.001)
for L_ in (0.25, 0.50, 0.75, 1.00): print(f"L={L_:.2f} m -> T={T(L_):.3f} s")

# 6 Evener
print("\n== T6 evener (whippletree) ==")
FA_over_FB = 1.5; Ltot = 1.2
a = Ltot/(1+FA_over_FB)   # distance pivot->animal A end? derive: F_A*a = F_B*b, a+b=L => a=L*F_B/(F_A+F_B)
b = Ltot - a
print(f"A pulls 1.5x B, L=1.2 m: pivot {a:.3f} m from A's hook, {b:.3f} m from B's hook")
chk("moment balance", FA_over_FB*a, b, 1e-9)
for r in (1.0, 1.25, 1.5, 2.0):
    a = Ltot/(1+r); print(f"  ratio A:B={r:.2f}: a={a:.3f} m (A side), b={Ltot-a:.3f} m")
# three abreast: pivot divides 1:2
print("3 abreast, 2-animal sub-evener on one arm: main arm L=1.5 m, pivot 0.5 m from single animal")

# 7 line of draft (illustrative assumed geometry)
print("\n== T7 line of draft (ILLUSTRATIVE ASSUMPTIONS) ==")
F = 600.0; hA, hP, Ll = 0.90, 0.25, 4.0
th = math.atan2(hA-hP, math.sqrt(Ll**2-(hA-hP)**2)) if False else math.asin((hA-hP)/Ll)
print(f"hook heights {hA}/{hP} m, line {Ll} m: angle {math.degrees(th):.2f} deg; vertical component {F*math.sin(th):.0f} N; horizontal {F*math.cos(th):.0f} N")

# 8 soil mass moved
print("\n== T8 soil moved per acre at 6 in ==")
vol = 4046.8564*0.1524
print(f"volume {vol:.1f} m3; mass at 1.3/1.5 t/m3: {vol*1.3:.0f}/{vol*1.5:.0f} t = {vol*1.3*2204.62:,.0f}/{vol*1.5*2204.62:,.0f} lb")
chk(">2 million lb needs bulk density >=1.47", 2e6/2204.62/vol, 1.47, 0.02)

# 9 pony data from PMC5383625
print("\n== T9 Ishizaki 1949 pony data ==")
for d in (42, 45, 20, 40, 58, 64): print(f"{d} kg / 190 kg BW = {100*d/190:.1f}%")
chk("20/190 ~ 1/9", 20/190, 1/9, 0.006)

# 10 steelyard
print("\n== T10 steelyard (Roman balance) ==")
M, a_ = 5.0, 0.05
for x in (0.2, 0.4, 0.6, 0.8, 1.0):
    Tn = M*g*x/a_; print(f"x={x:.1f} m -> T={Tn:6.0f} N = {Tn/g:5.1f} kgf")
chk("x=1m", M*g*1/a_, 981, 0.1)
# scale reduced depth
print("\n== T11 reduce draft: width/depth scaling (first order, draft proportional to w*d) ==")
for d in (15, 12, 10, 8): print(f"depth {d} cm: {100*d/15:.0f}% of 15 cm-depth draft")
# feed per ha
print("\n== T12 feed per hectare ploughed (Vol02 5.8.2 feed figures, unverified) ==")
for ha in (0.25, 0.35, 0.5):
    print(f"{ha} ha/day: hay 10 kg + oats 0.5-1.0 kg per animal -> oats {0.5/ha:.1f}-{1.0/ha:.1f} kg/ha/animal; hay {10/ha:.0f} kg/ha/animal")
print("\nFAILS:", fails)
raise SystemExit(1 if fails else 0)
