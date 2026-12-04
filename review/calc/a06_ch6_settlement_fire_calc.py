#!/usr/bin/env python3
"""A06 Ch6 supplement: settlement layout, sanitation, fire water, radiant separation, wildfire timing.
Stdlib only. Every assertion must pass. Coefficients marked ASSUMED are planning values, not tested."""
import math
SIG = 5.670e-8
def sec(t): print("\n=== %s ===" % t)
def ok(c, m):
    assert c, "FAIL: " + m
    print("  ok:", m)

# ---------------------------------------------------------------- 1 groundwater travel time (Darcy)
sec("1 Well to latrine: groundwater travel time by Darcy, v = K i / n  (K, i, n ASSUMED)")
# typical K (m/s) ASSUMED textbook orders of magnitude; porosity 0.30 sand/gravel, 0.40 silt, 0.45 clay (effective ~0.05 for fractured)
cases = [("clean gravel", 1e-2, 0.30), ("clean sand", 1e-4, 0.30), ("silty sand", 1e-5, 0.35), ("silt", 1e-7, 0.40), ("intact clay till", 1e-9, 0.35)]
def travel_days(L, K, i, n): return L / (K * i / n) / 86400.0
print("  gradient i = 0.02 (natural) and 0.10 (drawn down beside a pumped well, ASSUMED)")
res = {}
for name, K, n in cases:
    for i in (0.02, 0.10):
        v = K * i / n * 86400
        row = [travel_days(L, K, i, n) for L in (30, 50, 100)]
        res[(name, i)] = row
        print("  %-16s i=%.2f v=%9.4f m/d  30 m: %10.1f d  50 m: %10.1f d  100 m: %10.1f d" % (name, i, v, *row))
ok(res[("clean gravel", 0.02)][1] < 2.0, "clean gravel: 50 m is under 2 days at natural gradient (the 50 m rule gives no real attenuation)")
ok(50 < res[("clean sand", 0.02)][0] < 60, "clean sand: 30 m takes about 52 days at i=0.02")
ok(res[("clean sand", 0.10)][0] < 12, "clean sand beside a pumped well (i=0.10): 30 m in about 10 days")
# first-order die-off: log10 reduction = t / T90 ; virus T90 assumed 10-30 d in cold groundwater (ASSUMED); need 4 log
print("  log10 reduction = t/T90.  Needed travel time for 4-log at T90 = 10, 30 d:", 4*10, 4*30, "days")
need4 = {T: 4 * T for T in (10, 30)}
for name, K, n in cases[:3]:
    for i in (0.02, 0.10):
        v = K * i / n * 86400
        print("  %-12s i=%.2f distance for 4-log (T90 10 d / 30 d): %8.1f m / %8.1f m" % (name, i, v*need4[10], v*need4[30]))
d_sand_30 = (1e-4*0.02/0.30*86400)*40
ok(abs(d_sand_30 - 23.04) < 0.1, "sand i=0.02 4-log at T90 10 d needs 23 m (30 m rule holds only for sand at natural gradient)")
d_sand_p = (1e-4*0.10/0.30*86400)*120
ok(d_sand_p > 100, "sand, pumped gradient, T90 30 d: 4-log needs more than 100 m")

# ---------------------------------------------------------------- 2 latrine sizing
sec("2 Latrine trench sizing  (sludge rate 0.04-0.09 m3/person/yr; source excerpt: wet pit 0.04, range 0.02-0.09)")
def trench(people, rate, usable_depth=1.0, width=0.8, cover_factor=1.2):
    vol = people * rate * cover_factor          # m3 per year incl. ash and soil cover (ASSUMED 20 %)
    length = vol / (width * usable_depth)
    return vol, length
for N in (12, 50, 150, 300):
    for r in (0.04, 0.06, 0.09):
        v, L = trench(N, r)
        print("  N=%3d rate %.2f: %5.2f m3/yr -> trench 0.8 m wide x 1.0 m usable depth: %5.1f m long per year" % (N, r, v, L))
v50, L50 = trench(50, 0.06)
ok(abs(v50 - 3.6) < 1e-9 and abs(L50 - 4.5) < 1e-9, "50 people at 0.06 m3/p/yr incl. 20 % cover: 3.6 m3/yr, 4.5 m of trench per year")
# trench dug 1.5 m deep: 1.0 m fill, 0.5 m cap (original cap 30 cm minimum)
# field area for a 5-year rotation, trenches 0.8 m wide, 1.5 m clear earth between
def field_area(length_per_year, years, width=0.8, gap=1.5, strip_len=10.0):
    total = length_per_year * years
    strips = math.ceil(total / strip_len)
    return total, strips, strips * (width + gap) * strip_len
tot, strips, area = field_area(L50, 5)
print("  50 people, 5 years: %.1f m trench, %d strips of 10 m, field %.0f m2" % (tot, strips, area))
ok(abs(tot - 22.5) < 1e-9 and strips == 3, "5-year trench total 22.5 m in 3 strips of 10 m")
dig = 0.8 * 1.5 * L50
print("  digging volume per yearly trench: %.1f m3 ; at 1.5-3 m3 per person-day: %.1f-%.1f person-days" % (dig, dig/3, dig/1.5))
ok(abs(dig - 5.4) < 1e-9, "yearly trench digging volume 5.4 m3")
# well to latrine: separation of trench bottom above seasonal water table (ASSUMED 1.5 m) so water table depth needed >= 1.5 + 1.5
print("  trench base 1.5 m deep + 1.5 m clearance => seasonal high water table must be deeper than 3.0 m")

# ---------------------------------------------------------------- 3 fire water
sec("3 Fire water: brigade flow, per-fire volumes, reserve, barrels, freezing")
bucket = 10.0
for s in (3, 4):
    print("  bucket every %d s: %.0f L/min" % (s, bucket*60/s))
ok(bucket*60/3 == 200 and bucket*60/4 == 150, "150-200 L/min for a good brigade (original confirmed)")
house = 100*45
ok(house == 4500, "house fire 100 L/min x 45 min = 4,500 L (original confirmed)")
# exposure protection check: evaporative cooling needed to absorb 12.5 kW/m2 on a wetted face
Lv = 2257.0   # kJ/kg latent heat
q = 12.5
rate_ideal = q / Lv * 60     # kg/s per m2 -> L/min per m2
for eta in (1.0, 0.5, 0.3):
    print("  evaporation efficiency %.1f: %.2f L/min per m2 wetted" % (eta, rate_ideal/eta))
area_exposed = 8*2.5 + 6*4.0     # 8 m x 2.5 m wall + roof slope 6 m x 4 m facing fire, per neighbour (ASSUMED shape)
print("  wetted area per neighbour (wall 20 m2 + roof face 24 m2) = %.0f m2" % area_exposed)
for eta in (0.5, 0.3):
    perN = rate_ideal/eta*area_exposed
    print("    eta %.1f: %.0f L/min per neighbour, %.0f L over 45 min, two neighbours %.0f L" % (eta, perN, perN*45, 2*perN*45))
ok(abs(rate_ideal - 0.3323) < 0.001, "ideal evaporative demand 0.33 L/min per m2 at 12.5 kW/m2")
two_nb = 2*rate_ideal/0.5*area_exposed*45
ok(two_nb > 2*500, "two exposed neighbours kept wet for 45 min need more than the original 2 x 500 L (%.0f L)" % two_nb)
print("  note: 100 L/min brigade total vs two neighbours at eta 0.5 (%.0f L/min): brigade only just covers exposure protection and no direct attack" % (2*rate_ideal/0.5*area_exposed))
barn_lo, barn_hi = 2*house, 3*house
ok((barn_lo, barn_hi) == (9000, 13500), "barn or hay fire 2-3x house: 9,000-13,500 L")
res_lo = house + barn_lo + house
res_hi = house + barn_hi + house
print("  reserve = house + barn + second house fire: %d - %d L" % (res_lo, res_hi))
ok((res_lo, res_hi) == (18000, 22500), "reserve with a barn: 18,000-22,500 L before any safety margin")
for N in (50, 100, 150, 300):
    print("  population %3d: original per-capita 20,000-30,000 per 100 -> %d-%d L ; floor with a barn 18,000-22,500" % (N, 200*N, 300*N))
ok(200*50 < 18000, "per-capita rule gives 10,000 L for 50 people, below the 18,000 L floor if a barn is in the village")
tank = 3*3*1.2*1000
ok(abs(tank - 10800) < 1e-6, "3 x 3 x 1.2 m tank = 10,800 L (original confirmed)")
print("  tanks for 22,500 L: %.2f" % (22500/tank))
# barrel duration
print("  one 200 L barrel at 100 L/min lasts %.1f min; 7 barrels (Plan A) %.0f min" % (200/100, 7*200/100))
ok(200/100 == 2, "a barrel is about 2 minutes of brigade flow, so barrels are first response only")
# barrel freezing time (lumped, ASSUMED h, steel/plastic wall negligible resistance)
r = 0.28; hgt = 0.88
Asurf = 2*math.pi*r*hgt + 2*math.pi*r*r
m = 200.0
Efreeze = m*334e3 + m*4186*4.0   # latent + cool from 4 C to 0
print("  barrel surface %.2f m2, energy to freeze %.1f MJ" % (Asurf, Efreeze/1e6))
for label, U in (("bare barrel, wind, h=25 W/m2K", 25.0), ("bare barrel, calm, h=8", 8.0), ("10 cm straw wrap (k 0.06), R=1.67+0.04", 1/(1.67+0.04)), ("20 cm straw wrap, R=3.33+0.04", 1/(3.33+0.04))):
    for dT in (20, 30):
        P = U*Asurf*dT
        print("    %-42s dT %d K: loss %7.0f W -> freezes solid in %7.1f h (%.1f d)" % (label, dT, P, Efreeze/P/3600, Efreeze/P/86400))
bare = Efreeze/(25*Asurf*30)/3600
ok(10 < bare < 14, "bare windy barrel at -30 C freezes solid in about 12 h (%.1f h)" % bare)
# Stefan ice
def stefan(FDD, k=2.2): return math.sqrt(2*k*FDD*86400/(917*334000.0))
for FDD in (1500, 2000):
    h = stefan(FDD)
    print("  FDD %d: bare ice %.2f m, snow-covered 0.5-0.75x: %.2f-%.2f m" % (FDD, h, h*0.5, h*0.75))
ok(stefan(1500) > 1.2, "Stefan limit 1.36 m at FDD 1500 exceeds the 1.2 m depth of the 3 x 3 x 1.2 m tank: it can freeze solid")
ok(abs(stefan(1500)-1.36) < 0.02, "same Stefan figure as A06 Ch4 (1.36 m)")
# buried cistern lid: ice skin growth under lid, heat flow = FDD/R
print("  buried cistern: ice skin under lid, E_per_m2 = 917*334e3*h ; seasonal heat out per m2 = FDD*86400/R (ground heat ignored: upper bound)")
for lab, R in (("0.9 m earth only (k 1.0 frozen, ASSUMED) R=0.9", 0.9), ("0.6 m earth + 0.3 m straw: R=0.6+5.0", 5.6), ("0.9 m earth + 0.3 m straw: R=0.9+5.0", 5.9)):
    for FDD in (1500, 2000):
        Q = FDD*86400/R
        h = Q/(917*334e3)
        print("    %-42s FDD %d: %.0f MJ/m2 -> ice skin <= %.2f m" % (lab, FDD, Q/1e6, h))
Q = 1500*86400/5.6; hskin = Q/(917*334e3)
ok(hskin < 0.1, "lid of 0.6 m earth + 0.3 m dry straw: upper-bound ice skin under 0.1 m (%.3f m)" % hskin)
Q0 = 1500*86400/0.9; ok(Q0/(917*334e3) > 0.4, "0.9 m earth alone, upper bound ice skin 0.47 m: lid must be insulated")
cis = 3*3*2.5
ok(cis == 22.5, "3 x 3 x 2.5 m water depth = 22.5 m3 = 22,500 L")
print("  pit depth = water 2.5 + top of water 1.0 below grade = 3.5 m; excavation %.0f m3 plus 0.3 m wall allowance each side" % (3.6*3.6*3.5))

# ---------------------------------------------------------------- 4 radiant separation
sec("4 House-to-house radiant separation (view factor, wall fully involved) ")
def F_corner(a, b, c):
    """view factor from a point to a rectangle a x b whose corner lies on the normal at distance c"""
    X, Y = a/c, b/c
    r = math.sqrt(1+X*X); s = math.sqrt(1+Y*Y)
    return (1/(2*math.pi))*(X/r*math.atan(Y/r) + Y/s*math.atan(X/s))
def F_point_centre(W, H, c):
    return 4*F_corner(W/2, H/2, c)
def F_rect_equal(a, b, c):
    X, Y = a/c, b/c
    t = (math.log(math.sqrt((1+X*X)*(1+Y*Y)/(1+X*X+Y*Y))) + X*math.sqrt(1+Y*Y)*math.atan(X/math.sqrt(1+Y*Y))
         + Y*math.sqrt(1+X*X)*math.atan(Y/math.sqrt(1+X*X)) - X*math.atan(X) - Y*math.atan(Y))
    return 2/(math.pi*X*Y)*t
ok(abs(F_rect_equal(1, 1, 1) - 0.1998) < 0.0005, "equal parallel unit squares at distance 1: 0.1998 (standard value)")
# numeric check of the point formula against integration
def F_num(W, H, c, N=400):
    s = 0.0; dA = (W/N)*(H/N)
    for i in range(N):
        x = -W/2 + (i+0.5)*W/N
        for j in range(N):
            y = -H/2 + (j+0.5)*H/N
            r2 = x*x + y*y + c*c
            s += c*c/(math.pi*r2*r2)*dA
    return s
ok(abs(F_num(8, 2.5, 6, 200) - F_point_centre(8, 2.5, 6)) < 2e-4, "point-to-rectangle formula agrees with numerical integration (8 x 2.5 m at 6 m)")
def E_emit(T, eps=0.9): return eps*SIG*T**4/1000.0   # kW/m2
for T in (1000, 1100, 1200):
    print("  flame/wall emitter T=%d K eps 0.9: E = %.0f kW/m2" % (T, E_emit(T)))
W, H = 8.0, 2.5
for T in (1000, 1100, 1200):
    E = E_emit(T)
    for frac, lab in ((1.0, "whole wall burning"), (0.15, "window openings only (15 % of wall, ASSUMED)")):
        row = []
        for c in (4, 6, 8, 10, 12, 15, 20):
            row.append("%d m: %.1f" % (c, E*frac*F_point_centre(W, H, c)))
        print("  T %d K, %-44s -> flux kW/m2: %s" % (T, lab, "; ".join(row)))
def dist_for_flux(E, target, W=8.0, H=2.5):
    lo, hi = 0.05, 200.0
    for _ in range(80):
        mid = (lo+hi)/2
        if E*F_point_centre(W, H, mid) > target: lo = mid
        else: hi = mid
    return (lo+hi)/2
for T in (1000, 1100, 1200):
    E = E_emit(T)
    print("  T %d K: distance where facing wall receives 12.5 kW/m2: %.1f m (whole wall), %.1f m (window openings 15 %%); 28 kW/m2: %.1f m" % (T, dist_for_flux(E, 12.5), dist_for_flux(E*0.15, 12.5), dist_for_flux(E, 28)))
d10 = dist_for_flux(E_emit(1000), 12.5); d11 = dist_for_flux(E_emit(1100), 12.5); d12 = dist_for_flux(E_emit(1200), 12.5)
ok(3.8 < d10 < 4.3 and 5.0 < d11 < 5.4 and 6.3 < d12 < 6.7, "whole-wall 12.5 kW/m2 distance %.1f / %.1f / %.1f m at 1000 / 1100 / 1200 K" % (d10, d11, d12))
q6 = E_emit(1100)*F_point_centre(W, H, 6)
q8 = E_emit(1100)*F_point_centre(W, H, 8)
q10 = E_emit(1100)*F_point_centre(W, H, 10)
ok(q6 < 12.5 and E_emit(1200)*F_point_centre(W, H, 6) > 12.5, "6 m: %.1f kW/m2 at 1100 K (below 12.5) but %.1f at 1200 K (above): the original 6 m is marginal, not generous" % (q6, E_emit(1200)*F_point_centre(W, H, 6)))
ok(E_emit(1200)*F_point_centre(W, H, 8) < 12.5, "8 m: below 12.5 kW/m2 even at 1200 K (%.1f)" % (E_emit(1200)*F_point_centre(W, H, 8)))
dwin = dist_for_flux(E_emit(1100)*0.15, 12.5)
ok(dwin < 1.5, "window flames only (15 %% of wall): 12.5 kW/m2 only inside %.1f m, so most early ignition at 6 m is by embers and flame leaning through, not radiation" % dwin)
# longer wall: 12 m x 2.5
print("  12 m long wall 1100 K: 12.5 kW/m2 at %.1f m" % dist_for_flux(E_emit(1100), 12.5, 12.0, 2.5))
# wall plus gable height 4 m
print("  8 m x 4 m (high gable) 1100 K: 12.5 kW/m2 at %.1f m" % dist_for_flux(E_emit(1100), 12.5, 8.0, 4.0))
print("  radiant rule alone does not cover embers or wind-tilted flame; thatch and shakes throw embers")

# ---------------------------------------------------------------- 5 wildfire timing and flame length
sec("5 Wildfire: stay-or-go distance, flame length, ring width")
for t_min in (5, 10):
    print("  original: 1 km in %d min = %.0f km/h" % (t_min, 60.0/t_min))
ok(60/5 == 12 and 60/10 == 6, "original 1 km in 5-10 min = 6-12 km/h")
print("  time to arrival from distance d at 6 and 12 km/h")
for d in (1, 2, 3, 5, 6, 8, 12):
    print("   d=%2d km: %5.1f min at 6 km/h, %5.1f min at 12 km/h" % (d, d/6*60, d/12*60))
ok(2/12*60 == 10 and 2/6*60 == 20, "fire 2 km upwind: 10-20 min to arrive")
ok(3/12*60 == 15, "fire 3 km upwind at 12 km/h: 15 min, less than the original 30-min deadline")
# required decision distance = R*(t_gather + t_prep + t_move + margin)
def need_km(R, t_gather, t_move, t_prep=0, margin=5): return R*(t_gather + t_prep + t_move + margin)/60.0
for R in (6, 12):
    for label, tg, tp, tm in (("go now: gather 10 + move 15", 10, 0, 15), ("prepare: gather 10 + prep 20 + move 15", 10, 20, 15)):
        print("  R=%2d km/h %-42s need fire >= %.1f km away (incl. 5 min margin)" % (R, label, need_km(R, tg, tm, tp)))
ok(abs(need_km(12, 10, 15) - 6.0) < 1e-9, "go-now needs the fire 6 km away at 12 km/h (30 min incl. margin)")
ok(abs(need_km(12, 10, 15, 20) - 10.0) < 1e-9, "prepare-then-go needs the fire 10 km away at 12 km/h")
# walking refuge distance
for dist_ref in (300, 500, 1000):
    print("  refuge %d m: walking with children/carts at 3 km/h = %.0f min; at 2 km/h = %.0f min" % (dist_ref, dist_ref/3000*60, dist_ref/2000*60))
# Byram flame length for grass
H_c = 18000.0
for w in (0.2, 0.3, 0.5):
    for R in (6, 12):
        Rs = R/3.6
        I = H_c*w*Rs
        L = 0.0775*I**0.46
        res_t = 1.0/Rs
        print("  grass load %.1f kg/m2, ROS %2d km/h: I=%7.0f kW/m, flame length %.1f m, flame residence (1 m deep) %.1f s" % (w, R, I, L, res_t))
I12 = H_c*0.3*(12/3.6); L12 = 0.0775*I12**0.46
ok(4 < L12 < 8, "grass front 0.3 kg/m2 at 12 km/h: flame length %.1f m" % L12)
# radiant flux from a wide flame panel: emitter 30 kW/m2 (grass flames, ASSUMED), panel width 100 m, height L
def F_panel(Wd, Hh, c): return 2*F_corner(Wd/2, Hh, c)
for E in (30.0, 60.0):
    row = []
    for c in (5, 10, 15, 20, 30, 40):
        row.append("%d m: %.1f" % (c, E*F_panel(100.0, L12, c)))
    print("  wide grass front, flame %.1f m high, E=%.0f kW/m2 (ASSUMED) at ground level -> flux: %s" % (L12, E, "; ".join(row)))
def dist_panel(E, target, Wd, Hh):
    lo, hi = 0.5, 400.0
    for _ in range(80):
        mid = (lo+hi)/2
        if E*F_panel(Wd, Hh, mid) > target: lo = mid
        else: hi = mid
    return (lo+hi)/2
print("  distance for 12.5 kW/m2 (wall ignition level) from the front: E=30: %.1f m ; E=60: %.1f m" % (dist_panel(30, 12.5, 100, L12), dist_panel(60, 12.5, 100, L12)))
print("  distance for 4 kW/m2 (limit for bare skin, short exposure; SOURCE NOT FETCHED): E=30: %.1f m ; E=60: %.1f m" % (dist_panel(30, 4, 100, L12), dist_panel(60, 4, 100, L12)))
ok(4 < dist_panel(30, 12.5, 100, L12) < 6 and 14 < dist_panel(60, 12.5, 100, L12) < 16, "grass front reaches 12.5 kW/m2 at 5-15 m depending on assumed flame emissive power (30-60 kW/m2): the 30 m building setback covers radiation, the 5-10 m bare strip alone does not")
ok(dist_panel(60, 4, 100, L12) > 20, "a person needs well over 20 m from the front: refuge must be burned or bare ground, not 'nearby grass'")

# ---------------------------------------------------------------- 6 plan geometry and labour
sec("6 Fire-break ring and village plans")
plans = {"A (11 houses, 50 people)": 11, "B (32 houses, 150 people)": 32, "C (65 houses, 300 people, one-ring bound)": 65}
plot = 800.0     # m2 gross per house incl. lane share and garden (ASSUMED)
for name, nh in plans.items():
    core = nh*plot
    r0 = math.sqrt(core/math.pi)
    r_in = r0 + 30
    r_bare = r_in + 8
    r_mown = r_bare + 25
    bare = math.pi*(r_bare**2 - r_in**2)
    mown = math.pi*(r_mown**2 - r_bare**2)
    perim = 2*math.pi*(r_in+4)
    print("  %-38s core %6.0f m2 r0=%5.1f m; ring inner r=%5.1f m; bare strip 8 m: %5.2f ha, perimeter %5.0f m; mown 25 m: %5.2f ha" % (name, core, r0, r_in, bare/1e4, perim, mown/1e4))
    print("      labour: plough one team 0.4 ha/day -> %.1f team-days; scythe 0.2 ha/person-day -> %.1f person-days (ASSUMED rates)" % (bare/1e4/0.4, mown/1e4/0.2))
core = 11*plot; r0 = math.sqrt(core/math.pi)
bareA = math.pi*((r0+38)**2 - (r0+30)**2)
ok(abs(bareA/1e4 - 0.44) < 0.02, "Plan A bare strip about 0.44 ha")
# lane widths and fire-lane water-wagon
print("  4 m fire lane: cart 1.5 m wide + 3 m access gap rule leaves %.1f m" % (4-1.5))
# village loop 12 m turning: wagon with team turning circle ~ 10-12 m (ASSUMED)
print("  barrel count Plan A: groups of 5 houses -> 2 barrels per group + hall + smithy + barn = %d barrels = %d L = %.0f min of brigade flow" % (2*2+3, 7*200, 7*200/100))
ok(2*2+3 == 7, "Plan A barrels 7 (original: 1 per 3-5 houses plus hall, smithy, barn)")
print("\nALL CHECKS PASSED")
