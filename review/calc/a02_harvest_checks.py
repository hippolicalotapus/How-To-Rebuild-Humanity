"""A02 harvest, threshing and winnowing arithmetic. Run: python3 -I review/calc/a02_harvest_checks.py > review/calc/a02_harvest_checks.out.txt
Sources read 2026-12-03:
 [K] Kahrs J., 'Aerodynamic properties of weed seeds' (Hohenheim), Table 1 terminal velocities (agro.icm.edu.pl PDF) - wheat fractions, chaff, weed seeds.
 [F1] FAO, Agricultural engineering in development: Threshing and shelling (fao.org/4/t0522e/T0522E07.htm) - hand threshing 15-40 kg product per hour (rice, sorghum, beans, groundnut).
 [F2] FAO, Grain storage techniques, 'Technical alternatives' (fao.org/4/t1838e/T1838E0p.htm) - sickle rice 100-200 man-hours/ha cutting and stooking; threshing losses 1-2 %, up to 4 % if late; total traditional harvest+threshing losses 5-15 % (SE Asia rice).
 [V2] Vol02 Ch2 s5 (labour table), s9, s10, s3.3 (seed share), staple plan.
Everything marked ASSUMED is an author planning value NOT checked against a primary source.
All assertions must pass; printed tables are copied into the chapter."""
import math
fails = []
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.4f} want {want:.4f} tol {tol}")
    if not ok: fails.append(name)

# ---------------- H1 reaping and binding labour per hectare ----------------
print("== H1 reaping + binding person-days per hectare ==")
# (label, ha per reaper-day [V2 s5], binders per reaper [V2 s5 for cradle; sickle ASSUMED 0.5])
cases = [("scythe novice", 0.15, 2.0), ("scythe practised", 0.60, 2.5), ("sickle", 0.06, 0.5)]
H1 = {}
for lab, rate, br in cases:
    reap = 1/rate; bind = br*reap
    H1[lab] = (reap, bind, reap+bind)
    print(f"{lab:18s} rate {rate:.2f} ha/day: reap {reap:6.2f} + bind/stook {bind:6.2f} = {reap+bind:6.2f} person-days/ha")
chk("novice scythe total", H1["scythe novice"][2], 20.0, 0.01)
chk("practised scythe total", H1["scythe practised"][2], 1/0.6*3.5, 0.01)
# V2 ranges converted: scythe novice 1000-2000 m2/day = 0.10-0.20 ha ; sickle 300-1000 m2 = 0.03-0.10
print("sickle only, V2 range 0.03-0.10 ha/day (reaping alone): %.1f to %.1f person-days/ha" % (1/0.10, 1/0.03))
print("FAO [F2] sickle rice 100-200 man-hours/ha cutting+stooking at a 10 h day: %.0f to %.0f person-days/ha" % (100/10, 200/10))
print("FAO [F2] at an 8 h day: %.1f to %.1f person-days/ha" % (100/8, 200/8))
chk("FAO low at 10 h", 100/10, 10.0, 1e-9)
# whetting overhead (V2: whet every 10-15 min of work); ASSUMED 1 min per whet
for tc in (10, 15):
    print(f"whetting 1 min after every {tc} min cutting: net cutting fraction {tc/(tc+1):.3f}")
chk("whet fraction 12 min", 12/13, 0.9231, 1e-3)

# ---------------- H2 threshing labour ----------------
print("== H2 threshing person-days per hectare (grain yield t/ha x 1000 / kg per person-day) ==")
rates = (30, 100, 250)   # kg grain per person-day; 30 ~ V2 novice (20-40); 100 ~ V2 practised 'much more'; 250 ASSUMED upper (see sheaf-time check)
yields = (1.0, 1.5, 2.0) # V2 s3.3: 100-200 g/m2 = 1.0-2.0 t/ha
print("yield t/ha | " + " | ".join(f"{r} kg/day" for r in rates))
H2 = {}
for y in yields:
    row = [y*1000/r for r in rates]
    H2[y] = row
    print(f"   {y:.1f}     | " + " | ".join(f"{v:7.1f}" for v in row))
chk("1.5 t at 100 kg/day", H2[1.5][1], 15.0, 1e-9)
chk("1.0 t at 30 kg/day", H2[1.0][0], 33.333, 0.001)

# sheaf-time cross-check of the rates (grain per sheaf from H5 below)
print("== H2b minutes per sheaf implied by a daily threshing rate (8 working hours) ==")
area_per_sheaf = None  # filled in H5
# ---------------- H5 sheaf, stook and rick arithmetic (done early because H2b needs it) ----------------
G = 0.150      # kg grain per m2 (V2 100-200 g/m2 mid)
R = 1.25       # straw+chaff to grain mass ratio ASSUMED (typical cereal 1.0-1.5, not checked)
ms = 2.5       # kg per bound sheaf ASSUMED
a_sheaf = ms/(G*(1+R))
grain_per_sheaf = G*a_sheaf
sheaves_ha = 10000/a_sheaf
print("== H5 sheaf, stook, rick ==")
print(f"grain {G*1000:.0f} g/m2, straw ratio {R}, sheaf {ms} kg: area per sheaf {a_sheaf:.2f} m2, grain per sheaf {grain_per_sheaf:.2f} kg, sheaves/ha {sheaves_ha:.0f}")
chk("area per sheaf", a_sheaf, 7.407, 0.001)
chk("grain per sheaf", grain_per_sheaf, 1.111, 0.001)
for kgday in rates:
    sheaves_day = kgday/grain_per_sheaf
    print(f"  {kgday:3d} kg grain/day = {sheaves_day:5.1f} sheaves/day = {8*60/sheaves_day:5.1f} min per sheaf (threshing + handling)")
chk("30 kg/day min/sheaf", 480/(30/grain_per_sheaf), 17.78, 0.01)
chk("250 kg/day min/sheaf", 480/(250/grain_per_sheaf), 2.133, 0.01)
stooks_ha = sheaves_ha/10
print(f"stooks of 10 sheaves per ha: {stooks_ha:.0f}; total mass above stubble {sheaves_ha*ms/1000:.2f} t/ha, straw+chaff {(sheaves_ha*ms - G*10000)/1000:.2f} t/ha")
chk("mass per ha", sheaves_ha*ms/1000, 3.375, 0.001)
# rick geometry: cylinder wall height hw, cone roof height hr, bulk density rho (ASSUMED 80 kg/m3 stacked sheaves)
def rick(V, hw, hr):
    # V = pi r^2 (hw + hr/3)  -> r
    r = math.sqrt(V/(math.pi*(hw+hr/3)))
    return r
rho = 80.0
for area in (1, 4, 10):
    M = area*sheaves_ha*ms
    V = M/rho
    r = rick(V, 2.5, 2.0)
    print(f"{area:2d} ha: sheaves {area*sheaves_ha:6.0f}, mass {M/1000:6.2f} t, volume {V:6.1f} m3 at {rho:.0f} kg/m3 -> one rick wall 2.5 m + roof 2.0 m: diameter {2*r:5.1f} m")
chk("rick volume check 4 ha", 4*sheaves_ha*ms/rho, 168.75, 0.01)
r4 = rick(168.75, 2.5, 2.0); chk("4 ha rick radius", r4, math.sqrt(168.75/(math.pi*(2.5+2/3))), 1e-9)
# split into ricks of max diameter 5 m
vmax = math.pi*2.5**2*(2.5+2.0/3)
print(f"a 5 m diameter rick (wall 2.5 m, roof 2.0 m) holds {vmax:.1f} m3 = {vmax*rho/1000:.2f} t = {vmax*rho/ms:.0f} sheaves; ricks per ha {sheaves_ha/(vmax*rho/ms):.2f}")

# ---------------- H3 labour return ----------------
print("== H3 harvest labour vs food energy per hectare (harvest only; tillage and sowing excluded) ==")
kcal_kg = 3300.0   # ASSUMED whole cereal grain
need = 2500.0      # ASSUMED kcal per adult per day
Y = 1.5            # t/ha
wind = {"low skill": (H1["scythe novice"][2], Y*1000/30, 4.0),
        "mid": (H1["scythe novice"][2]*0.6, Y*1000/100, 3.0),
        "high skill": (H1["scythe practised"][2], Y*1000/250, 2.0)}
for k,(rb, th, wn) in wind.items():
    tot = rb+th+wn
    food_days = Y*1000*kcal_kg/need
    print(f"{k:10s}: reap+bind {rb:5.1f} + thresh {th:5.1f} + winnow/sieve {wn:3.1f} = {tot:5.1f} person-days; grain energy = {food_days:6.0f} person-days of food; ratio {food_days/tot:5.1f}")
chk("food person-days at 1.5 t", Y*1000*kcal_kg/need, 1980.0, 0.01)
print("(mid row reap+bind uses 0.6 x novice scythe total, i.e. an in-between skill; ASSUMED blend)")

# ---------------- H4 harvest window, crew size ----------------
print("== H4 crew needed so that cutting is finished inside the ripeness window with 90 % confidence ==")
def binom_tail(n, p, k):   # P(X >= k), X ~ Bin(n,p)
    return sum(math.comb(n, i)*p**i*(1-p)**(n-i) for i in range(k, n+1))
W = 14     # days from hard dough to heavy shatter ASSUMED
p = 0.60   # fraction of days fit for cutting (dry, after dew) ASSUMED
print(f"window W = {W} d, workable-day fraction p = {p}, mean workable days {W*p:.1f}")
def reapers_needed(area, rate, conf=0.90):
    for n in range(1, 200):
        need_days = math.ceil(area/(n*rate))
        if binom_tail(W, p, need_days) >= conf: return n, need_days
    return None
print("area ha | novice scythe (0.15) | practised scythe (0.60) | sickle (0.06)  [reapers (days needed)]")
res4 = {}
for area in (1, 4, 10):
    row = []
    for rate in (0.15, 0.60, 0.06):
        n, d = reapers_needed(area, rate); row.append((n, d))
    res4[area] = row
    print(f"{area:5d}   | " + " | ".join(f"{n:3d} ({d:2d} d)" for n, d in row))
chk("binomial sums to 1", binom_tail(14, 0.6, 0), 1.0, 1e-12)
chk("P(>=8 of 14 at 0.6), independent scipy.stats.binom.sf(7,14,0.6)", binom_tail(14, 0.6, 8), 0.69245, 0.0001)
chk("P(>=7 of 14 at 0.6), scipy sf(6,14,0.6)", binom_tail(14, 0.6, 7), 0.84986, 0.0001)
# single worker at 4 ha practised needs 7 days
print(f"P(a single practised reaper gets 4 ha cut = 7 workable days of {W}): {binom_tail(W,p,7):.3f}")
print("binders to add: practised cradle 2.5 per reaper; novice 2; sickle 0.5 (ASSUMED)")
# delay loss: ASSUMED k = 0.5 % of grain per day past the ideal day; cutting spread over d days starting on ideal day
k = 0.005
for lab, rate in (("novice scythe", 0.15), ("practised scythe", 0.60), ("sickle", 0.06)):
    d = 4/rate     # days for one worker on 4 ha
    avg_delay = (d-1)/2
    print(f"{lab:17s} alone on 4 ha: {d:5.1f} cutting days, mean delay {avg_delay:4.1f} d, ASSUMED loss {100*k*avg_delay:4.1f} % of grain")

# ---------------- H6 flail passes ----------------
print("== H6 unthreshed fraction after n passes, recovery per pass r (ASSUMED values) ==")
print("n | r=0.60 | r=0.80 | r=0.90")
for n in range(1, 6):
    print(f"{n} | " + " | ".join(f"{(1-r)**n*100:6.2f}%" for r in (0.6, 0.8, 0.9)))
for r in (0.6, 0.8, 0.9):
    n1 = math.ceil(math.log(0.01)/math.log(1-r)); n2 = math.ceil(math.log(0.005)/math.log(1-r))
    print(f"r = {r}: passes to <= 1 % left: {n1}; to <= 0.5 %: {n2}")
chk("r=0.8, n=3", (1-0.8)**3, 0.008, 1e-12)
chk("passes r=0.8 to 1%", math.ceil(math.log(0.01)/math.log(0.2)), 3, 0)

# ---------------- H7 winnowing: terminal velocity ----------------
print("== H7 terminal velocity of cereal kernels and chaff [K Table 1] ==")
g = 9.81; rho_a = 1.2
# [K] rows: name, mass mg, 1%, mean, 99%
K = [("wheat >2.8 mm", 51.1, 6.1, 8.8, 9.8), ("wheat 2.2-2.5 mm", 28.2, 5.7, 7.7, 8.7), ("wheat <2 mm", 11.6, 4.5, 6.4, 7.5),
     ("chaff", None, 0.8, 1.6, 2.3), ("wild oat Avena fatua", 22.54, 3.0, 5.0, 6.2), ("Galium aparine", 8.77, 5.3, 6.9, 7.7),
     ("Convolvulus arvensis", 22.36, 3.8, 7.8, 9.0), ("Sinapis arvensis", 1.90, 4.4, 6.0, 6.9), ("Chenopodium album", 0.64, 2.0, 4.0, 4.8),
     ("Thlaspi arvense", 1.27, 2.7, 4.2, 5.2), ("Rumex crispus", 1.35, 3.6, 4.4, 4.9), ("Apera spica-venti", 0.11, 1.3, 2.0, 2.7)]
print("name | mass mg | air speed lifting 1 % | mean | 99 %")
for row in K: print(f"{row[0]:22s} {str(row[1]):>6s} {row[2]:5.1f} {row[3]:5.1f} {row[4]:5.1f}")
# drag calibration: vt = sqrt(2 m g / (rho_a Cd A)), sphere of density rho_k with same volume (ASSUMED shape, density)
rho_k = 1350.0
def vt_pred(m_mg, Cd):
    m = m_mg*1e-6; V = m/rho_k; d = (6*V/math.pi)**(1/3); A = math.pi*d*d/4
    return math.sqrt(2*m*g/(rho_a*Cd*A))
# calibrate Cd on the largest wheat fraction
Cd = (vt_pred(51.1, 1.0)/8.8)**2
print(f"Cd of equivalent sphere fitted to wheat >2.8 mm (51.1 mg, mean 8.8 m/s): {Cd:.3f} (rho_k {rho_k} ASSUMED)")
chk("calibration reproduces 8.8", vt_pred(51.1, Cd), 8.8, 1e-9)
for lab, m, meas in (("wheat 2.2-2.5", 28.2, 7.7), ("wheat <2", 11.6, 6.4), ("wild oat", 22.54, 5.0)):
    pr = vt_pred(m, Cd)
    print(f"{lab:14s}: predicted {pr:4.2f} m/s from mass alone, measured mean {meas} (diff {pr-meas:+.2f})")
chk("wheat 28 mg pred", vt_pred(28.2, Cd), 7.7, 0.4)
chk("wheat 11.6 mg pred", vt_pred(11.6, Cd), 6.4, 0.6)
print("scaling v ~ m^(1/6) at fixed shape and density; wild oat (22.5 mg) measured 5.0 is far below that prediction because the awned husk is a poor, drag-heavy shape; do not predict terminal velocity from mass alone.")
# clean window
chaff99 = 2.3; smallwheat1 = 4.5
print(f"clean air-speed window: 99 % of chaff lifted at {chaff99} m/s; first 1 % of the SMALLEST wheat fraction lifted at {smallwheat1} m/s; window {chaff99}-{smallwheat1} m/s (a fan or vertical blast, still air)")
chk("window width", smallwheat1-chaff99, 2.2, 1e-9)
print("wild oat lifts at 3.0 (1 %) to 6.2 (99 %): overlaps the wheat range; air cannot take wild oats out of wheat without taking small wheat; use sieve and hand pick")
print("Galium, Convolvulus, Sinapis overlap wheat 1-99 % ranges: air cannot remove them (source states the same); [K] prints Galium mean as 66.9 in Table 1 but 6.9 in text and 5.3-7.7 range: treated as 6.9")
# three-point CDF interpolation (1 %, mean=50 %, 99 %), approximate
def frac_lifted(v, p1, mean, p99):
    if v <= p1: return 0.01*max(0.0, v/p1) if v < p1 else 0.01
    if v <= mean: return 0.01 + 0.49*(v-p1)/(mean-p1)
    if v <= p99: return 0.50 + 0.49*(v-mean)/(p99-mean)
    return 1.0
print("fraction LIFTED (lost to the chaff pile) at air speed v, three-point interpolation (approximate):")
print("v m/s | chaff | wild oat | wheat<2mm | wheat 2.2-2.5 | wheat>2.8")
for v in (2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0):
    f = [frac_lifted(v, r[2], r[3], r[4]) for r in (K[3], K[4], K[2], K[1], K[0])]
    print(f"{v:4.1f}  | " + " | ".join(f"{100*x:6.1f}%" for x in f))
chk("chaff at 2.3 is 99 %", frac_lifted(2.3, 0.8, 1.6, 2.3), 0.99, 1e-9)
chk("wheat <2 at 4.5 is 1 %", frac_lifted(4.5, 4.5, 6.4, 7.5), 0.01, 1e-9)

# ---------------- H8 winnowing by horizontal wind: drift distance ----------------
print("== H8 drop in a horizontal breeze: landing offset, quadratic drag, release at rest from height H ==")
def drop(vt, u, H, dt=1e-4):
    x = y = vx = vy = 0.0; t = 0.0
    while y < H:
        rx = u - vx; ry = -vy        # air velocity minus particle velocity (vertical air still; vy positive downward)
        rel = math.hypot(rx, ry)
        ax = (g/vt**2)*rel*rx
        ay = g + (g/vt**2)*rel*(-vy)  # downward positive
        vx += ax*dt; vy += ay*dt; x += vx*dt; y += vy*dt; t += dt
    return t, x
def t_fall_closed(vt, H): return (vt/g)*math.acosh(math.exp(g*H/vt**2))
H = 1.5
for vt in (8.8, 6.4, 1.6):
    tn, xn = drop(vt, 0.0, H)
    chk(f"fall time vt={vt} numeric vs closed form", tn, t_fall_closed(vt, H), 0.003)
print("terminal speeds used: wheat large 8.8, wheat small 6.4, chaff mean 1.6 (also chaff 99% 2.3 and 1% 0.8)")
H8 = {}
for u in (2.0, 3.0, 5.0):
    row = []
    for lab, vt in (("wheat 8.8", 8.8), ("wheat small 6.4", 6.4), ("wild oat 5.0", 5.0), ("chaff 2.3", 2.3), ("chaff 1.6", 1.6), ("chaff 0.8", 0.8)):
        t, x = drop(vt, u, H); row.append((lab, t, x))
    H8[u] = row
    print(f"wind {u:.0f} m/s, drop {H} m: " + "; ".join(f"{lab}: {x:4.2f} m ({t:.2f} s)" for lab, t, x in row))
gap3 = H8[3.0][0][2] - H8[3.0][4][2]
print(f"wind 3 m/s: gap between wheat 8.8 and mean chaff = {-gap3:+.2f} m (chaff lands farther by {-gap3:.2f} m)")
H2d = {u: (H8[u][4][2]-H8[u][0][2], H8[u][3][2]-H8[u][1][2]) for u in H8}
print("chaff(1.6) minus wheat(8.8) offset by wind:", {u: round(v[0], 2) for u, v in H2d.items()})
chk("zero wind zero drift", drop(8.8, 0.0, 1.5)[1], 0.0, 1e-6)
assert H8[5.0][4][2] > H8[3.0][4][2] > H8[2.0][4][2]
print("drift of the light fraction rises with wind speed (asserted)")

# higher drop
for Hd in (1.0, 1.5, 2.5):
    t, x = drop(1.6, 3.0, Hd); t2, x2 = drop(8.8, 3.0, Hd)
    print(f"drop {Hd} m, wind 3 m/s: chaff {x:.2f} m, wheat {x2:.2f} m, separation {x-x2:.2f} m")

# ---------------- H9 losses and net grain ----------------
print("== H9 losses (FAO [F2]: threshing 1-2 %, up to 4 % late; total traditional harvest+threshing 5-15 %) ==")
# stage losses ASSUMED apportionment; the total brackets the FAO range
L = {"low": (0.02, 0.01, 0.01, 0.01), "mid": (0.04, 0.03, 0.02, 0.01), "high": (0.07, 0.04, 0.03, 0.01)}  # shatter/field, spillage in carting, threshing residue, winnow
seed_share = 0.20   # [V2 s3.3 rule 1]
for k, v in L.items():
    keep = 1.0
    for x in v: keep *= (1-x)
    net = 1500*keep
    food = net*(1-seed_share)
    print(f"{k:4s}: stage losses {v} total {100*(1-keep):4.1f} %; of 1500 kg gross: net {net:6.1f} kg, seed {net*seed_share:6.1f} kg, food {food:6.1f} kg = {food*kcal_kg/need/365:4.2f} person-years of energy")
keep_mid = 1.0
for x in L["mid"]: keep_mid *= (1-x)
chk("mid total loss 9.65 %", 1-keep_mid, 1-0.96*0.97*0.98*0.99, 1e-9)
chk("mid net", 1500*keep_mid, 1355.175, 0.01)
# sensitivity: each 1 % lost on 1 ha at 1.5 t = 15 kg = 15*3300/2500 person-days
print(f"each 1 % of 1.5 t = 15 kg = {15*kcal_kg/need:.1f} person-days of food")
chk("1 % = 19.8 days", 15*kcal_kg/need, 19.8, 0.01)

# ---------------- H10 community worked example ----------------
print("== H10 community example: 8 ha cereals, yield 1.5 t/ha, mid skill ==")
A = 8; tot_pd = A*(wind["mid"][0]+wind["mid"][1]+wind["mid"][2])
print(f"person-days reap+bind {A*wind['mid'][0]:.0f}, thresh {A*wind['mid'][1]:.0f}, winnow {A*wind['mid'][2]:.0f}, total {tot_pd:.0f}")
chk("total pd", tot_pd, 8*(12.0+15.0+3.0), 1e-9)
print(f"reaping/binding crew of 20 works {A*wind['mid'][0]/20:.1f} days; threshing at 100 kg/day for 12 t is {A*Y*1000/100:.0f} person-days: 6 threshers need {A*Y*1000/100/6:.0f} dry days")
print("")
print("ALL PASS" if not fails else f"FAILS: {fails}")
raise SystemExit(1 if fails else 0)
