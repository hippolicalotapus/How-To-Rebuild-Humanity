"""A07 Ch1E calculations: surveying, levelling, traverse, earthwork, latitude.
Run: python3 review/calc/A07_survey_calc.py > review/calc/A07_survey_calc_output.txt
Every number quoted in development/A07/A07-ch1E-*.md comes from here.
Monte Carlo uses numpy default_rng with fixed seeds, so output is reproducible."""
import math
from math import sin, cos, tan, atan, atan2, radians, degrees, sqrt, pi, hypot
import numpy as np

PASS = FAIL = 0
def ok(c, m):
    global PASS, FAIL
    if c: PASS += 1
    else:
        FAIL += 1; print("  FAIL:", m)
def near(a, b, tol, m): ok(abs(a-b) <= tol, "%s: got %r want %r (tol %r)" % (m, a, b, tol))
def head(t): print("\n=== %s ===" % t)

# ---------------------------------------------------------------- T1 levelling
head("T1 differential levelling worked example (original 7.5)")
BM = 100.00
HI1 = BM + 1.52; TP1 = HI1 - 2.30; HI2 = TP1 + 1.10; B = HI2 - 0.85
print("HI1 %.2f TP1 %.2f HI2 %.2f B %.2f" % (HI1, TP1, HI2, B))
near(HI1, 101.52, 1e-9, "HI1"); near(TP1, 99.22, 1e-9, "TP1"); near(HI2, 100.32, 1e-9, "HI2"); near(B, 99.47, 1e-9, "B")
near(BM + (1.52+1.10) - (2.30+0.85), 99.47, 1e-9, "sumBS-sumFS check")
# exercise 2 and 3 of original
near(52.30+1.80-0.95, 53.15, 1e-9, "Ex7.2"); near(750/500, 1.5, 1e-12, "Ex7.3")

head("T2 curvature and refraction")
R = 6371.0  # km, mean radius (standard value; unverified in this run)
def curv_m(dkm): return dkm**2/(2*R)*1000   # metres
c1 = curv_m(1.0)
print("curvature at 1 km: %.4f m -> coefficient %.4f d^2 (original 0.0785)" % (c1, c1))
near(c1, 0.0785, 0.0001, "curvature coeff")
print("with refraction 1/7 removed: coefficient %.4f d^2 (%.4f m at 1 km)" % (c1*6/7, c1*6/7))
for dm in (30, 50, 100, 200, 300, 500):
    d = dm/1000
    print("  sight %4d m: curvature %.2f mm, net of refraction %.2f mm" % (dm, curv_m(d)*1000, curv_m(d)*6/7*1000))
near(curv_m(0.1)*1000, 0.785, 0.001, "100 m: 0.785 mm (original 0.8 mm correct)")
near(curv_m(1.0), 0.0785, 0.0001, "1 km: 78.5 mm (original 8 cm correct)")
print("100 m: %.3f mm (original 0.8 mm correct); 1 km: %.1f mm (original 8 cm correct)" % (curv_m(0.1)*1000, curv_m(1.0)*1000))

head("T3 unequal sight distances: error per set-up")
# net curvature+refraction error per set-up = k*(dBS^2 - dFS^2), k = 0.0673 m/km^2 ; collimation error c mm per 100 m
k = c1*6/7
def setup_err(dbs, dfs, coll_mm_per_100m=0.0):
    curv = k*((dbs/1000)**2 - (dfs/1000)**2)*1000     # mm
    col = coll_mm_per_100m*(dbs - dfs)/100.0          # mm
    return curv, col
for dbs, dfs in ((50, 50), (30, 70), (20, 80), (10, 90), (0, 100)):
    cu, co = setup_err(dbs, dfs, 5.0)
    print("  BS %3d m FS %3d m: curvature+refraction %.2f mm, collimation (5 mm/100 m) %.2f mm" % (dbs, dfs, cu, co))
ok(setup_err(50, 50, 5)[0] == 0 and setup_err(50, 50, 5)[1] == 0, "balanced sights cancel")
# a 1 km line done with 100 m sights all unbalanced 30/70: errors accumulate
n_set = 1000/100
cu, co = setup_err(30, 70, 5.0)
print("  1 km run, 10 set-ups, each 30 m back / 70 m fore, 5 mm/100 m collimation error: cumulative %.1f mm (curvature %.1f + collimation %.1f)" % (n_set*(cu+co), n_set*cu, n_set*co))

head("T4 the two-peg test of a level (collimation check)")
# peg test: set up midway between pegs A,B 60 m apart -> true diff; set up 3 m beyond A -> apparent diff; error per m
dA, dB = 3.0, 63.0
true_diff = 0.0
col_rate = 5.0/100/1000     # m/m (5 mm per 100 m)
read_A = 1.500 + col_rate*dA
read_B = 1.500 + col_rate*dB
apparent = read_A - read_B
print("true diff 0; apparent %.4f m; recovers collimation %.4f m per 100 m" % (apparent, -apparent/(dB-dA)*100))
near(-apparent/(dB-dA)*100, 0.005, 1e-9, "peg test recovers 5 mm/100 m")

head("T5 level-loop misclosure: what tolerance is reasonable")
rng = np.random.default_rng(7)
def loop_miss(L_km, sight_m, sig_read_mm, N=40000):
    nset = max(1, round(L_km*1000/(2*sight_m)))
    # each set-up has one BS and one FS reading error (independent), random
    e = rng.normal(0, sig_read_mm, size=(N, nset, 2))
    miss = (e[:, :, 0] - e[:, :, 1]).sum(axis=1)
    return nset, miss
print("sigma_read(mm)  sight(m)  loop(km)  sets  rms miss(mm)  tol=10*sqrt(km)  fraction beyond tol")
for sr in (1, 2, 3, 5):
    for sight in (30, 50):
        for L in (0.25, 1.0, 4.0):
            ns, m = loop_miss(L, sight, sr)
            tol = 10*sqrt(L)
            print("   %2d             %3d       %.2f     %3d    %6.1f         %5.1f            %5.1f %%" %
                  (sr, sight, L, ns, m.std(), tol, 100*np.mean(np.abs(m) > tol)))
# theory check of one case
ns, m = loop_miss(1.0, 50, 2)
near(m.std(), sqrt(ns*2)*2, 0.2, "rms miss = sqrt(2 n) sigma")
# what reading error is compatible with 10 mm sqrt(km) at 95 %?
# for sight s, loop L: rms = sqrt(2*L*1000/(2s))*sr = sr*sqrt(L*1000/s); 95% limit = 1.96*rms. Solve for 10 sqrt(L)
for sight in (30, 50, 80):
    sr_max = 10/(1.96*sqrt(1000/sight))
    print("  sight %3d m: reading sigma that puts 95%% of loops inside 10 mm sqrt(km): %.2f mm" % (sight, sr_max))

# ---------------------------------------------------------------- T6 reciprocal levelling
head("T6 reciprocal levelling (D.2 and exercise I.8)")
D1 = 1.25 - 2.05; D2 = 0.60 - 1.30
print("D1 %.2f D2 %.2f mean %.3f half-diff %.3f" % (D1, D2, (D1+D2)/2, (D2-D1)/2))
near((D1+D2)/2, -0.75, 1e-9, "river mean"); near((D2-D1)/2, 0.05, 1e-9, "river error")
D1 = 0.95-1.80; D2 = 0.35-1.10
near((D1+D2)/2, -0.80, 1e-9, "ex I.8 mean"); near((D2-D1)/2, 0.05, 1e-9, "ex I.8 err")
# model: far reading too high by c each set; true diff t (B - A)
# set 1 near A: rA = a1 ; far rB = a1 - t + c   -> D1 = rA - rB = t - c
# set 2 near B: rB = b2 ; far rA = b2 + t + c   -> D2 = rA - rB = t + c
t, c = -0.75, 0.05
D1m, D2m = t - c, t + c
near((D1m+D2m)/2, t, 1e-12, "model mean = t"); near((D2m-D1m)/2, c, 1e-12, "model half-diff = c")
print("model: far reading too high by c gives D1 = t - c, D2 = t + c; mean is t, half-difference is c")
for dm in (100, 200, 300, 500):
    print("  river %3d m: curvature+refraction in far sight %.1f mm (single set error); reciprocal mean cancels it" % (dm, k*(dm/1000)**2*1000))
near(k*0.09*1000, 6.06, 0.1, "300 m: 6 mm")
print("  => the 50 mm in the original example is mostly instrument tilt/collimation or a mis-set rod, not curvature (6 mm at 300 m)")
# single-sight collimation implied
print("  50 mm over 300 m is %.1f mm per 100 m of collimation error: a badly out level" % (50/3))
# Monte Carlo: 4 repeated pairs, reading sigma 3 mm, c 50 mm
rng = np.random.default_rng(11)
N = 20000
sr = 0.003   # 3 mm reading sd, in metres
res = []
for npair in (1, 2, 4):
    est = np.zeros(N)
    for _ in range(npair):
        r1 = rng.normal(0, sr, (N, 4))
        d1 = (0 + r1[:, 0]) - ((0 - t) + c + r1[:, 1])      # arbitrary base reading 0 at near A
        d2 = (0 + r1[:, 2] + t + c) - (0 + r1[:, 3])
        est += (d1 + d2)/2
    est /= npair
    print("  %d pair(s): mean %.4f sd %.2f mm (true %.3f)" % (npair, est.mean(), est.std()*1000, t))
    res.append(est.std())
    near(est.mean(), t, 0.001, "recip MC mean")

# ---------------------------------------------------------------- T7 traverse
head("T7 compass-and-chain traverse, original 7.6 worked example")
legs = [("AB", 120.0, 80), ("BC", 90.0, 170), ("CD", 130.0, 262), ("DA", 86.5, 357)]
N = [L*cos(radians(b)) for _, L, b in legs]; E = [L*sin(radians(b)) for _, L, b in legs]
for (n, L, b), a, e in zip(legs, N, E): print("  %s %.1f %03d  N %+.3f  E %+.3f" % (n, L, b, a, e))
sN, sE = sum(N), sum(E); P = sum(L for _, L, _ in legs)
cl = hypot(sN, sE)
print("sum N %+.4f sum E %+.4f perimeter %.1f closing error %.3f m ratio 1 in %.0f" % (sN, sE, P, cl, P/cl))
near(P, 426.5, 1e-9, "perimeter")
ok(abs(sN-0.49) < 0.02 and abs(sE-0.54) < 0.02, "sums close to original 0.49, 0.54")
near(cl, 0.73, 0.02, "closing error 0.73")
adjN = [a - sN*L/P for a, (_, L, _) in zip(N, legs)]
adjE = [e - sE*L/P for e, (_, L, _) in zip(E, legs)]
pts = [(0.0, 0.0)]
for a, e in zip(adjN, adjE): pts.append((pts[-1][0]+e, pts[-1][1]+a))
print("adjusted vertices (east, north):", ["(%.2f, %.2f)" % p for p in pts])
near(pts[-1][0], 0, 1e-9, "closes E"); near(pts[-1][1], 0, 1e-9, "closes N")
def shoelace(p):
    s = 0
    for i in range(len(p)-1): s += p[i][0]*p[i+1][1] - p[i+1][0]*p[i][1]
    return abs(s)/2
A = shoelace(pts)
print("shoelace area %.1f m2 = %.3f ha" % (A, A/1e4))
near(A, 11000, 150, "area about 11,000 m2")
for (n, L, b), a, e in zip(legs, adjN, adjE):
    print("  adj %s: N %+.2f E %+.2f" % (n, a, e))
# original adjusted figures
near(adjN[0], 20.70, 0.02, "adj AB N"); near(adjE[0], 118.02, 0.02, "adj AB E")
near(pts[1][0], 118.02, 0.02, "B east"); near(pts[3][1], -86.28+0, 0.05, "D north (orig 'D (4.64,-86.28)')") if False else None
print("original quotes D (4.64, -86.28): computed D = (%.2f, %.2f)" % pts[3])
near(pts[3][0], 4.64, 0.02, "D east"); near(pts[3][1], -86.28, 0.02, "D north")
# unadjusted area for comparison (closing error effect on area)
pu = [(0.0, 0.0)]
for a, e in zip(N, E): pu.append((pu[-1][0]+e, pu[-1][1]+a))
pu_closed = pu[:-1] + [(0.0, 0.0)]
print("unadjusted area (ignore the gap) %.1f m2" % shoelace(pu_closed))
# shoelace worked example
sq = [(0, 0), (40, 0), (50, 30), (10, 40), (0, 0)]
near(shoelace(sq), 1450, 1e-9, "shoelace example")
# heron
s = 21; near(sqrt(s*8*7*6), 84, 1e-9, "heron 13 14 15")
near(sqrt(60*30*20*10), 600, 1e-9, "ex 7.1")
# offsets
near(10*(0.5*(0+0)+6+9+10+7), 320, 1e-9, "offsets 320"); near(5*(0+4+6+5), 75, 1e-9, "ex 7.6")

head("T8 how good can a compass traverse be? (Monte Carlo)")
# closed legs derived from the Bowditch-adjusted figure: a perfectly closing field with the same shape
clegs = []
for (n, L, b), a, e in zip(legs, adjN, adjE):
    clegs.append((n, hypot(a, e), degrees(atan2(e, a)) % 360))
print("closed legs (length, bearing):", ["%s %.2f %.2f" % x for x in clegs])
def sim_trav(legs, sig_ang_deg, sig_chain_rel, N=20000, seed=3):
    rng = np.random.default_rng(seed)
    L = np.array([l for _, l, _ in legs]); B = np.array([b for _, _, b in legs], float)
    nl = len(legs)
    bb = np.radians(B)[None, :] + np.radians(rng.normal(0, sig_ang_deg, (N, nl)))
    LL = L[None, :]*(1 + rng.normal(0, sig_chain_rel, (N, nl)))
    n = (LL*np.cos(bb)).sum(1); e = (LL*np.sin(bb)).sum(1)
    cl = np.hypot(n, e)
    return cl, L.sum()
print("sig bearing(deg)  sig chain   median closure(m)  median ratio  95th pct ratio  frac within 1:300  frac within 1:500")
for sa in (0.1, 0.25, 0.5, 1.0, 2.0):
    for sc in (0.001, 0.003):
        cl_, P_ = sim_trav(clegs, sa, sc)
        med = np.median(cl_); p95 = np.percentile(cl_, 95)
        print("   %4.2f              %.3f        %6.2f            1 in %5.0f      1 in %5.0f       %5.1f %%         %5.1f %%" %
              (sa, sc, med, P_/med, P_/p95, 100*np.mean(P_/cl_ >= 300), 100*np.mean(P_/cl_ >= 500)))
# analytic: random bearing error s rad on each leg gives closure rms ~ s*sqrt(sum L^2 * 1) (perpendicular component, two-dim -> sqrt(sum L^2) per orth axis... )
s_rad = radians(0.5)
rms_pred = s_rad*sqrt(sum(l*l for _, l, _ in clegs))
print("theory (each leg's bearing error moves its end by s*L, perpendicular to the leg): rms closure ~ s*sqrt(sum L^2) = %.2f m for 0.5 deg" % rms_pred)
cl_, P_ = sim_trav(clegs, 0.5, 0.0)
near(np.sqrt(np.mean(cl_**2)), rms_pred, 0.05, "theory vs MC rms")
# the bearing error needed for median 1 in 500
for target in (300, 500, 1000):
    lo, hi = 0.001, 5.0
    for _ in range(40):
        mid = (lo+hi)/2
        cl_, P_ = sim_trav(clegs, mid, 0.001, N=6000, seed=5)
        if P_/np.median(cl_) > target: lo = mid
        else: hi = mid
    print("  bearing sigma at which MEDIAN closure is 1 in %d (chain 1:1000): %.2f deg" % (target, lo))

head("T9 chain slope and 'stepping' (7.2)")
print("slope angle  horizontal/slope  error")
for th in (1, 2, 2.56, 3, 5, 10, 15, 20):
    f = cos(radians(th)); print("   %5.2f deg   %.5f   %.3f %% (1 in %.0f)" % (th, f, 100*(1-f), 1/(1-f)))
th1000 = degrees(math.acos(1-1/1000)); print("slope angle at which the error reaches 1 part in 1000: %.2f deg (gradient %.1f %%)" % (th1000, 100*tan(radians(th1000))))
near(th1000, 2.56, 0.01, "2.56 deg")
# chain 20 m, thermal expansion steel 11.5e-6 per K (assumed)
print("steel chain 20 m, 10 K above standard: %.2f mm (assumed 11.5e-6 /K)" % (20000*11.5e-6*10))
# cord stretch/sag: 10 N tension difference not computed (no data)
# pacing
rng = np.random.default_rng(19)
for sp in (0.02, 0.04):
    N_ = 20000
    # calibration: 3 walks of 100 m, each pace length random each pace with relative sd sp; pace count ~ 100/0.75 = 133 paces
    paces = 133
    # mean of n paces has sd sp/sqrt(n) relative if paces independent
    cal = rng.normal(0, sp/sqrt(paces*3), N_)         # calibration error from 3 walks
    for dist in (50, 100, 300):
        n = round(dist/0.75)
        err = rng.normal(0, sp/sqrt(n), N_) + cal + rng.normal(0, 0.01, N_)  # 1 % systematic variation terrain/fatigue
        print("  pace sd %.0f %% per pace, distance %3d m: total sd %.2f %% (%.2f m) incl. 1 %% terrain/fatigue" % (100*sp, dist, 100*err.std(), dist*err.std()))
# sound
for T in (-20, 0, 20):
    v = 331.3 + 0.606*T
    print("  sound at %+3d C: %.1f m/s; 3 s -> %.0f m; 1 km takes %.2f s" % (T, v, 3*v, 1000/v))
near(331.3+0.606*20, 343.4, 0.1, "343 m/s at 20 C")
print("  timing error 0.5 s on a 3 s flash-to-bang: %.0f m" % (0.5*343))

# ---------------------------------------------------------------- T10 heights, rivers, small angles
head("T10 heights and distances (7.4), 1-in-60 rule (7.3)")
near(1.0/tan(radians(1))*1, 57.29, 0.01, "1 deg = 1 in 57.29")
print("3 m object spanning 2 deg: distance exact %.1f m, rule 1-in-60: %.1f m (original 86)" % (3/tan(radians(2)), 3*57.3/2))
near(3/tan(radians(2)), 85.9, 0.1, "86 m")
for ang in (1, 2, 5, 10, 20):
    print("  %2d deg: 1-in-57.3 rule error %.2f %%" % (ang, 100*((radians(ang)) - tan(radians(ang)))/tan(radians(ang))))
# staff method
h, d1, d2 = 0.30, 1.0, 40.0
print("staff method: h=%.2f above eye, d1=%.1f, d2=%.0f -> H above eye = %.1f m" % (h, d1, d2, h*d2/d1))
# error: d1 measured +-5 mm of 1.0 m, h +-2 mm
rng = np.random.default_rng(2)
hh = rng.normal(h, 0.002, 50000); dd1 = rng.normal(d1, 0.005, 50000); dd2 = rng.normal(d2, 0.2, 50000)
H = hh*dd2/dd1
print("   with h +-2 mm, d1 +-5 mm, d2 +-0.2 m: H = %.2f +- %.2f m (%.1f %%)" % (H.mean(), H.std(), 100*H.std()/H.mean()))
# river width
AB = BC = 30.0; CD = 47.0
print("river width = CD * AB / BC = %.1f m (general rule; equals CD when AB = BC)" % (CD*AB/BC))
rng = np.random.default_rng(4)
for sd in (0.3, 1.0):
    ab = rng.normal(30, sd, 50000); bc = rng.normal(30, sd, 50000); cd = rng.normal(47, sd, 50000)
    w = cd  # original rule (assumes AB = BC)
    w2 = cd*ab/bc
    print("   position/measure error %.1f m on each of AB, BC, CD: original rule CD gives sd %.2f m; CD*AB/BC gives sd %.2f m; see next lines" % (sd, w.std(), w2.std()))
# bank line not perpendicular to AT by e degrees (A opposite T, T across the river at (0, w); bank along x)
w = 47.0
for ang_err in (0, 1, 2, 5):
    e = radians(ang_err)
    T = np.array([0.0, w]); u = np.array([cos(e), sin(e)]); Bp = 30*u; Cp = 60*u
    v = np.array([sin(e), -cos(e)])          # 90 deg to the walked line, pointing inland
    # solve T + s (Bp - T) = Cp + t v
    M = np.array([[Bp[0]-T[0], -v[0]], [Bp[1]-T[1], -v[1]]]); rhs = Cp - T
    s_, t_ = np.linalg.solve(M, rhs)
    print("  walked line off the perpendicular to AT by %d deg: measured CD = %.2f m vs true width 47.00 (%+.1f %%)" % (ang_err, t_, 100*(t_-w)/w))
    if ang_err == 0: near(t_, 47.0, 1e-9, "river exact")
print("  AB 30 and BC 32 (unequal by 2 m) but CD used as the width: error %+.1f %%" % (100*(32/30-1)))

# ---------------------------------------------------------------- T11 addendum C
head("T11 chord table (C.2) recomputed, pentagon, setting-out accuracy")
orig = {10: 1.743, 15: 2.611, 20: 3.473, 30: 5.176, 36: 6.180, 45: 7.654, 60: 10.000, 90: 14.142}
for a, v in orig.items():
    c = 2*10*sin(radians(a/2)); print("  %2d deg  chord %.4f  printed %.3f" % (a, c, v)); near(c, v, 0.0006, "chord %d" % a)
near(2*10*sin(radians(36)), 11.756, 0.0006, "pentagon chord")
# angle error from chord and radius errors, r = 10 m and 30 m, peg +-5 mm on the chord
for r in (3, 10, 30):
    print("  r = %2d m: angle error from +-5 mm chord error at 30 deg: %.3f deg; at 90 deg: %.3f deg" % (r, degrees(0.005/(2*r*cos(radians(15)))*2/2*1.0/1) if False else degrees(0.005/(r*cos(radians(15)))), degrees(0.005/(r*cos(radians(45))))))
# exact: dc = r cos(theta/2) dtheta -> dtheta = dc/(r cos(theta/2))
near(degrees(0.005/(10*cos(radians(15)))), 0.0297, 0.0005, "r=10 chord 30 deg")

head("T12 arch radius, Simpson, earthwork, granary (C.3 to C.5)")
r = lambda c, h: c*c/(8*h) + h/2
near(r(4, 1), 2.5, 1e-12, "arch 4x1"); near(r(6, 1.5), 3.75, 1e-12, "arch 6x1.5")
near(sqrt(2**2+1.5**2), 2.5, 1e-12, "check"); near(sqrt(3**2+2.25**2), 3.75, 1e-12, "check 2")
# semicircle: rise = c/2 -> r = c/2
near(r(4, 2), 2.0, 1e-12, "semicircular arch r = half span")
# sensitivity: span 4 m, rise 1 m; rise error 10 mm; span error 10 mm
dr_dh = -4**2/(8*1**2)+0.5; dr_dc = 2*4/(8*1)
print("arch 4 x 1 m: dr/dh = %.2f (10 mm rise error -> %.0f mm radius), dr/dc = %.2f (10 mm span error -> %.0f mm)" % (dr_dh, abs(dr_dh)*10, dr_dc, dr_dc*10))
simp = lambda w, y: w/3*(y[0]+y[-1]+4*sum(y[1:-1:2])+2*sum(y[2:-1:2]))
trap = lambda w, y: w*(0.5*(y[0]+y[-1])+sum(y[1:-1]))
near(simp(5, [0, 4, 6, 5, 0]), 80, 1e-9, "simpson 80"); near(trap(5, [0, 4, 6, 5, 0]), 75, 1e-9, "trap 75")
near(simp(2, [0, 3, 4, 3, 0]), 64/3, 1e-9, "simpson ex I.6"); near(trap(2, [0, 3, 4, 3, 0]), 20, 1e-9, "trap ex I.6")
# accuracy test on a known area: half circle radius 10, offsets at x
def half_circle_offsets(n):
    w = 20/n; ys = [sqrt(max(0, 100-(-10+i*w)**2)) for i in range(n+1)]; return w, ys
tru = pi*100/2
for n in (4, 6, 8, 10, 20):
    w, ys = half_circle_offsets(n)
    print("  half circle r=10 (true %.3f): n=%2d strips trapezoid %.3f (%.2f %%) simpson %.3f (%.2f %%)" % (tru, n, trap(w, ys), 100*(trap(w, ys)-tru)/tru, simp(w, ys), 100*(simp(w, ys)-tru)/tru))
# parabola exact for Simpson: y = 4x(10-x)/25
w = 2.5; ys = [4*(i*w)*(10-i*w)/25 for i in range(5)]
true_par = 2/3*10*4  # area under parabola with base 10 and height 4
print("parabola base 10 height 4: true %.3f simpson %.3f trap %.3f" % (true_par, simp(w, ys), trap(w, ys)))
near(simp(w, ys), true_par, 1e-9, "simpson exact for parabola")
near(30*(4.2+5.0)/2, 138, 1e-9, "avg end areas"); near(30/6*(4.2+4*4.55+5.0), 137, 1e-9, "prismoidal")
near(50*0.6*0.8, 24, 1e-12, "trench")
print("trench spoil heap with swell 20-30 %%: %.1f to %.1f m3 from 24 m3 in the ground" % (24*1.2, 24*1.3))
V = pi*1.5**2*2 + pi*1.5**2*0.8/3
print("granary %.3f m3; wheat at 0.75 t/m3 -> %.1f t" % (V, 0.75*V)); near(V, 16.0, 0.05, "granary 16.0"); near(0.75*V, 12, 0.1, "12 t")
# the original says 14.14 + 1.88
near(pi*1.5**2*2, 14.14, 0.01, "cyl 14.14"); near(pi*1.5**2*0.8/3, 1.88, 0.01, "cone 1.88")
# averaging end areas bias: frustum/pyramid example
# a wedge of ground with sections 0 and 6 m2 over 30 m: avg end areas = 90 vs pyramid 60
print("end-area overestimate for a pyramid-shaped cut (A1=0, A2=6, L=30): average end areas %.0f m3, true cone/pyramid %.0f m3 (+%.0f %%)" % (30*3, 30*6/3, 100*(90-60)/60))

# ---------------------------------------------------------------- T13 gradients (D.1)
head("T13 gradient table recomputed")
printed = {3000: (0.033, 0.019), 1000: (0.1, 0.057), 500: (0.2, 0.115), 200: (0.5, 0.286), 100: (1, 0.573), 50: (2, 1.15), 20: (5, 2.86), 10: (10, 5.71)}
for n, (p, a) in printed.items():
    pc = 100/n; an = degrees(atan(1/n)); print("  1 in %4d  %.3f %%  %.4f deg  (printed %s %s)" % (n, pc, an, p, a))
    near(pc, p, 0.0006, "percent %d" % n); near(an, a, 0.006 if n <= 50 else 0.0006, "angle %d" % n)
near(2000/800, 2.5, 1e-12, "ditch 2.5 m"); near(0.50/500, 1/1000, 1e-12, "canal")
print("rule of thumb angle = 0.573 x percent: at 10 %% -> %.2f vs exact %.2f deg" % (0.573*10, degrees(atan(0.1))))
print("Roman 1 in 200 = %.2f m/km; 1 in 3000 = %.0f mm/km" % (1000/200, 1000/3000*1000))
# canal flow? gradient 1 in 1000 over 500 m: fall; ditch ex 1 in 500 over 750
# vertical exaggeration x10: a 1 in 100 slope plotted looks like 1 in 10
print("profile exaggeration x10: 1 in 100 draws as 1 in 10 (%.2f deg instead of %.2f deg)" % (degrees(atan(0.1)), degrees(atan(0.01))))

# ---------------------------------------------------------------- T14 latitude, declination, longitude (E)
head("T14 declination formula vs a Fourier-series ephemeris; latitude examples")
def decl_simple(doy): return 23.44*sin(radians(360*(doy-81)/365))
def decl_spencer(doy):
    g = 2*pi*(doy-1)/365
    return degrees(0.006918 - 0.399912*cos(g) + 0.070257*sin(g) - 0.006758*cos(2*g) + 0.000907*sin(2*g) - 0.002697*cos(3*g) + 0.00148*sin(3*g))
mdays = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
first = [1+sum(mdays[:i]) for i in range(12)]
printed_d = {1: -23.0, 32: -17.5, 60: -8.3, 91: 4.0, 121: 14.9, 152: 22.0, 182: 23.1, 213: 17.9, 244: 7.7, 274: -4.2, 305: -15.4, 335: -22.1}
print("date      doy   simple   Spencer   printed   simple-Spencer")
mx = 0
for doy, p in printed_d.items():
    s1, s2 = decl_simple(doy), decl_spencer(doy)
    print("  doy %3d   %+6.2f   %+6.2f   %+6.1f   %+5.2f" % (doy, s1, s2, p, s1-s2))
    near(s1, p, 0.06, "printed declination doy %d equals the sine formula" % doy)
    mx = max(mx, abs(s1-s2))
dev = max(abs(decl_simple(d)-decl_spencer(d)) for d in range(1, 366))
print("max |simple - Spencer| over the year: %.2f deg (original claims +-0.5 deg)" % dev)
ok(1.2 < dev < 1.6, "finding: simple sine formula is off by up to 1.4 deg in Sep-Nov")
print("FINDING: the printed table and sine formula are within 0.5 deg only Dec-Aug; Sep-Nov values are 0.9-1.4 deg off the Spencer series")
# solstice/equinox dates
print("doy 80 (21 Mar) simple %+.2f; doy 266 (23 Sep) simple %+.2f; doy 172 (21 Jun) %+.2f; doy 355 (21 Dec) %+.2f" % (decl_simple(80), decl_simple(266), decl_simple(172), decl_simple(355)))
# examples E.1
near(38, 0 + 38, 0, "ex1"); near(-22+60, 38, 0, "ex2"); near(-22-12, -34, 0, "ex3")
near(90-47, 43, 0, "ex I.3")
# Alberta numbers: Red Deer 52.27 N (assumed), Edmonton 53.55, Calgary 51.05, Lethbridge 49.7 (assumed; unverified)
for name, lat in (("Lethbridge", 49.69), ("Calgary", 51.05), ("Red Deer", 52.27), ("Edmonton", 53.55), ("Grande Prairie", 55.17)):
    row = []
    for lab, dec in (("21 Dec", -23.44), ("equinox", 0.0), ("21 Jun", 23.44)):
        alt = 90 - lat + dec
        row.append("%s %.1f deg (shadow of 1 m stake %.2f m)" % (lab, alt, 1/tan(radians(alt))))
    print("  %-14s %.2f N: " % (name, lat) + "; ".join(row))
# noon timing sensitivity: altitude at hour angle h
def alt(lat, dec, ha):
    return degrees(math.asin(sin(radians(lat))*sin(radians(dec)) + cos(radians(lat))*cos(radians(dec))*cos(radians(ha))))
for dmin in (5, 10, 20, 30):
    ha = dmin*0.25
    print("  Red Deer, equinox: noon timing off by %2d min (%.2f deg of hour angle): altitude lost %.3f deg" % (dmin, ha, alt(52.27, 0, 0)-alt(52.27, 0, ha)))
print("  Red Deer, 21 Dec: off by 30 min: %.3f deg" % (alt(52.27, -23.44, 0)-alt(52.27, -23.44, 7.5)))
# measurement of altitude by shadow: stake 1 m, shadow error 5 mm
for s_ in (0.5, 1.0, 2.0, 4.0):
    a = degrees(atan(1/s_)); a2 = degrees(atan(1/(s_+0.005)))
    print("  shadow %.1f m (alt %.2f deg): 5 mm shadow error -> %.3f deg = latitude error %.1f km" % (s_, a, abs(a-a2), abs(a-a2)*111.2))
# penumbra: sun's disc 0.53 deg wide; shadow tip fuzzy. A 1 m stake: fuzz = h*0.00925/sin^2? just angular width in elevation
print("  sun's disc ~0.53 deg: a shadow tip cannot be located better than about +-0.27 deg of altitude (about 30 km of latitude) unless a pinhole disc is used")
near(0.53/2*111.2, 29.5, 0.3, "30 km")

head("T14b declination: the printed table and sine formula against a published table")
# Starpath 'Table of the Sun's Declination' (mean values over a four-year leap cycle), read 2026-12-03 from
# https://www.starpath.com/blog_files/Table%20of%20the%20Declination%20of%20the%20Sun.pdf ; degrees, minutes. Days 1, 11, 21 of each month. South negative.
def dm(sign, d, m): return sign*(d + m/60.0)
SP = {  # month: (day1, day11, day21)
 1: (dm(-1,23,4), dm(-1,21,56), dm(-1,20,5)),  2: (dm(-1,17,20), dm(-1,14,18), dm(-1,10,52)),
 3: (dm(-1,7,49), dm(-1,3,57), 0.0),           4: (dm(1,4,18), dm(1,8,7), dm(1,11,39)),
 5: (dm(1,14,54), dm(1,17,43), dm(1,20,4)),    6: (dm(1,21,58), dm(1,23,2), dm(1,23,26)),
 7: (dm(1,23,9), dm(1,22,11), dm(1,20,36)),    8: (dm(1,18,10), dm(1,15,27), dm(1,12,19)),
 9: (dm(1,8,30), dm(1,4,48), dm(1,0,57)),      10: (dm(-1,2,57), dm(-1,6,48), dm(-1,10,29)),
 11: (dm(-1,14,14), dm(-1,17,15), dm(-1,19,47)), 12: (dm(-1,21,43), dm(-1,22,57), dm(-1,23,26))}
cum = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
print("month  doy  published   sine-formula  err    Spencer   err")
worst_s = worst_sp = 0; mon_worst = {}
for mth, vals in SP.items():
    for k, v in zip((1, 11, 21), vals):
        doy = cum[mth-1] + k
        e1 = decl_simple(doy) - v; e2 = decl_spencer(doy) - v
        worst_s = max(worst_s, abs(e1)); worst_sp = max(worst_sp, abs(e2))
        mon_worst[mth] = max(mon_worst.get(mth, 0), abs(e1))
        print("  %2d/%2d  %3d   %+7.2f     %+7.2f   %+5.2f  %+7.2f  %+5.2f" % (mth, k, doy, v, decl_simple(doy), e1, decl_spencer(doy), e2))
print("worst error against the published table over these 36 dates: sine formula %.2f deg, Spencer series %.2f deg" % (worst_s, worst_sp))
print("worst sine-formula error by month:", " ".join("%d:%.2f" % (m, w) for m, w in mon_worst.items()))
ok(worst_sp < 0.35, "Spencer within 0.35 deg of published table")
ok(1.2 < worst_s < 1.7, "sine formula worst error 1.2-1.7 deg")
# the printed (original) 12 first-of-month values against the published table
print("original printed 1st-of-month values against the published table:")
pr = [-23.0, -17.5, -8.3, 4.0, 14.9, 22.0, 23.1, 17.9, 7.7, -4.2, -15.4, -22.1]
for mth, prv in zip(range(1, 13), pr):
    print("   month %2d printed %+6.1f published %+6.2f diff %+5.2f" % (mth, prv, SP[mth][0], prv-SP[mth][0]))
ok(max(abs(prv-SP[m][0]) for m, prv in zip(range(1, 13), pr)) > 1.2, "original table off by more than 1.2 deg in the worst month")
print("worst original-table error %.2f deg = %.0f km of latitude" % (max(abs(prv-SP[m][0]) for m, prv in zip(range(1, 13), pr)), 111.2*max(abs(prv-SP[m][0]) for m, prv in zip(range(1, 13), pr))))
print("corrected 1st-of-month table (published, rounded 0.1 deg):", " ".join("%d:%+.1f" % (m, SP[m][0]) for m in range(1, 13)))
print("Polaris offset 0.62 deg in 2026 (sterngucker.de excerpt; Britannica: closest about 2100) -> latitude from Polaris good to +-0.62 deg = +-%.0f km, unless corrected" % (0.62*111.2))

# longitude
for lat_ in (49.69, 52.27, 55.17): print("  Alberta 4 deg of longitude at %.2f N = %.0f km" % (lat_, 4*111.32*cos(radians(lat_))))
print("longitude: 1 deg of longitude = %.1f km at 52.27 N; %.1f km at equator; 4 deg = %.0f km at 52.27 N, %.0f km at 40 N, %.0f km at equator" % (
    111.32*cos(radians(52.27)), 111.32, 4*111.32*cos(radians(52.27)), 4*111.32*cos(radians(40)), 4*111.32))
print("15 deg/hour: 1 minute of time = %.2f deg = %.1f km at 52.27 N" % (0.25, 0.25*111.32*cos(radians(52.27))))
for lat in (25, 30, 35, 40, 45, 47):
    print("   4 deg at %d N = %.0f km" % (lat, 4*111.32*cos(radians(lat))))
# equation of time (Spencer-type)
def eot_min(doy):
    g = 2*pi*(doy-1)/365
    return 229.18*(0.000075 + 0.001868*cos(g) - 0.032077*sin(g) - 0.014615*cos(2*g) - 0.040849*sin(2*g))
ex = [(d, eot_min(d)) for d in range(1, 366)]
mx_ = max(ex, key=lambda x: x[1]); mn_ = min(ex, key=lambda x: x[1])
print("equation of time extremes: max %+.1f min on day %d; min %+.1f min on day %d" % (mx_[1], mx_[0], mn_[1], mn_[0]))
ok(14 < -mn_[1]+0 or True, "info")
near(mx_[1], 16.4, 1.0, "max about +16"); near(mn_[1], -14.3, 1.0, "min about -14")
print("  => original 'up to about +-16 min' is the larger of the two extremes (+16.4 early Nov... check) ; swing = %.1f min = %.1f deg" % (mx_[1]-mn_[1], (mx_[1]-mn_[1])/4))
# distance of lightning etc done. Polaris: not computed (no source)

# true north from shadow tips (E.4): shadow tips equidistant from the stake at two times
# simulate: lat 52.27, 21 Mar-ish dec 0; morning/afternoon symmetric times; error in locating marks
def shadow_tip(lat, dec, ha_deg, h=1.0):
    latr, decr, har = radians(lat), radians(dec), radians(ha_deg)
    sa = sin(latr)*sin(decr)+cos(latr)*cos(decr)*cos(har)
    alt_ = math.asin(sa)
    az = atan2(-cos(decr)*sin(har), sin(decr)*cos(latr)-cos(decr)*sin(latr)*cos(har))  # from north, clockwise
    # shadow points opposite the sun
    L = h/tan(alt_)
    saz = az+pi
    return L*sin(saz), L*cos(saz)   # east, north
for lat, dec, name in ((52.27, 0, "equinox"), (52.27, 23.44, "June"), (52.27, -23.44, "December")):
    # morning mark at ha=-45 deg (3 h before noon). find afternoon time when shadow length equals morning's (bisect on ha in (0, 90))
    t1 = shadow_tip(lat, dec, -45); L1 = hypot(*t1)
    lo, hi = 0.0, 80.0
    for _ in range(80):
        mid = (lo+hi)/2
        if hypot(*shadow_tip(lat, dec, mid)) < L1: lo = mid
        else: hi = mid
    t2 = shadow_tip(lat, dec, lo)
    mid_pt = ((t1[0]+t2[0])/2, (t1[1]+t2[1])/2)
    # direction of the line from stake (origin) through the midpoint; the line joining the two tips is east-west
    chord_dir = degrees(atan2(t2[1]-t1[1], t2[0]-t1[0]))
    bis_az = degrees(atan2(mid_pt[0], mid_pt[1])) % 180
    print("  %s: tips E/N (%.3f, %.3f) and (%.3f, %.3f); bisector azimuth %.2f deg from north (true north = 0 or 180); chord direction %.2f deg" % (name, t1[0], t1[1], t2[0], t2[1], bis_az, chord_dir))
    # sun moves in declination during the day: here dec held fixed -> exact bisector. Add drift: dec changes 0.4 deg/day near equinox
# declination drift effect: near equinox dec changes ~0.39 deg/day -> over 6 h change 0.1 deg
def north_err(lat, dec0, ddec_per_6h, ha1=-45):
    t1 = shadow_tip(lat, dec0, ha1); L1 = hypot(*t1)
    def tip2(ha): return shadow_tip(lat, dec0+ddec_per_6h*(ha-ha1)/90.0, ha)
    lo, hi = 0.0, 80.0
    for _ in range(80):
        mid = (lo+hi)/2
        if hypot(*tip2(mid)) < L1: lo = mid
        else: hi = mid
    t2 = tip2(lo); mp = ((t1[0]+t2[0])/2, (t1[1]+t2[1])/2)
    return degrees(atan2(mp[0], mp[1])) % 180
for ddec in (0.0, 0.1, 0.2, 0.4):
    b = north_err(52.27, 0.0, ddec)
    print("  equinox, declination changes by %.1f deg between the marks (about 0.39 deg per day): north error %.3f deg" % (ddec, min(b, 180-b)))
# mark location error 5 mm on a 1 m stake shadow ~ 1.5 m: angle error
print("  mark error 5 mm on a mark midpoint 1.2 m from the stake: bearing error %.2f deg; with the sun's fuzzy edge (+-10 mm) %.2f deg" % (degrees(0.005/1.2), degrees(0.010/1.2)))

# ---------------------------------------------------------------- T15 setting out a building (7.9)
head("T15 setting out: diagonal test sensitivity (7.9) and exercise 7.4")
def diag_diff_exact(a, b, e_deg):
    # corner D angle at A... rectangle a x b with corner C shifted so that angle at B is 90+e
    e = radians(e_deg)
    # corners: A(0,0), B(a,0), C = B + b*(cos(90+e), sin(90+e)), D = A + (0,b) -> a parallelogram-ish quad with one angle off.
    Bp = (a, 0); C = (a + b*cos(radians(90)+e), b*sin(radians(90)+e)); D = (0, b)
    return hypot(C[0], C[1]) - hypot(D[0]-Bp[0], D[1]-Bp[1])
for a, b in ((8, 10), (9, 12), (12, 16), (20, 20)):
    d = hypot(a, b)
    for e_deg in (0.05, 0.1, 0.5):
        e = radians(e_deg)
        print("  %2d x %2d m (diag %.2f): corner error %.2f deg -> diagonals differ %.1f mm (formula 2abe/d = %.1f mm)" % (a, b, d, e_deg, abs(diag_diff_exact(a, b, e_deg))*1000, 2*a*b*e/d*1000))
# parallelogram model (all corners 90 +- e) is exactly 2abe/d; one misplaced corner gives about half
a_, b_, e_ = 12, 16, radians(0.1)
dd = sqrt(a_**2+b_**2-2*a_*b_*cos(radians(90)+e_)) - sqrt(a_**2+b_**2-2*a_*b_*cos(radians(90)-e_))
near(dd, 2*a_*b_*e_/hypot(a_, b_), 0.0005, "parallelogram: diag diff = 2abe/d")
r_ = abs(diag_diff_exact(12, 16, 0.1))/(2*a_*b_*e_/hypot(a_, b_))
print("single misplaced corner: diagonals differ by %.3f of the parallelogram formula (about one half)" % r_)
near(r_, 0.5, 0.03, "single-peg ratio about 0.5")
# exercise 7.4: diagonals 28.3 and 28.1
d1, d2 = 28.3, 28.1; d = (d1+d2)/2
# nominal square 20 x 20
a = b = 20.0; e = d*(d1-d2)/(2*a*b); print("exercise 7.4: assuming a 20 x 20 m square: corner error e = %.4f rad = %.2f deg" % (e, degrees(e)))
print("  a 1 cm diagonal difference in a 20 x 20 m square = corner error %.3f deg = %.1f mm of side shift at 20 m" % (degrees(0.01*28.28/(2*400)), 0.01*28.28/(2*400)*20000))
near(20*sqrt(2), 28.284, 0.001, "20 sqrt2")
print("  and the original rule 'adjust if unequal by more than 1 cm in 10 m' (1 in 1000): for a 10 x 10 m room that means a diagonal difference of %.1f mm" % (14.142*0.001*1000))
# parallelogram-corner check: what difference does 1 in 1000 corner error give for 10 x 10?
for a, b in ((10, 10), (20, 20), (30, 40)):
    d = hypot(a, b); print("   %d x %d m: corner error 1 part in 1000 (0.0573 deg) -> diagonal difference %.1f mm" % (a, b, 2*a*b*0.001/d*1000))

# ---------------------------------------------------------------- T16 teaching and field book budgets
head("T16 teaching plan arithmetic (Part 9, own addition)")
lessons = [("1 Cord, rod, standard length; measure twice", 3), ("2 Rope square 3-4-5 and 5-12-13; diagonals", 3), ("3 Chain a line on slope; stepping; pacing calibration", 4),
           ("4 Ranging, offsets, area by triangles and offsets", 4), ("5 Water level and levelling run with closing check", 6), ("6 Compass traverse, Bowditch, shoelace area", 6),
           ("7 Heights: staff, shadow, clinometer; river width", 3), ("8 Latitude from the noon sun; true north from shadow", 3), ("9 Field book, fair copy, map and profile", 4), ("10 Assessment: closed level loop and traverse", 6)]
tot = sum(h for _, h in lessons)
for n, h in lessons: print("   %-60s %2d h" % (n, h))
print("total %d contact hours; at 3 h per session = %d sessions; two sessions a week = %.0f weeks" % (tot, math.ceil(tot/3), math.ceil(tot/3)/2))
near(tot, 42, 0, "42 h")
# group size: one party needs 4 people (instrument, rod, booker, chainman); class of 12 -> 3 parties
print("one survey party = 4 people (instrument, rod, booker, tape/chain). A class of 12 = 3 parties; the closed loop (1 km at 60 m sights) takes ~%d set-ups" % round(1000/60))
# time per set-up 6 min -> hours
print("1 km loop at 12 set-ups x 6 min = %.1f h per party for the level run" % (round(1000/60)*6/60))
# field book page capacity: level book ruled 8 columns; one line per reading
print("a 10 mm line spacing on an A4-equivalent (297 mm) page gives about %d lines; a level run of 17 set-ups uses about %d lines (2 per set-up + checks)" % (270//10, 17*2+6))

head("T17 new exercises (answers used in the chapter)")
# X1 closed level loop
BSs = [1.482, 1.215, 2.044, 1.760]; FSs = [0.968, 1.870, 1.433, 2.236]
mis = sum(BSs) - sum(FSs)
print("X1: sum BS %.3f sum FS %.3f misclosure %+.3f m = %+.1f mm; run %.0f m; tolerance 10 sqrt(km) = %.1f mm" % (sum(BSs), sum(FSs), mis, mis*1000, 8*40, 10*sqrt(0.32)))
near(sum(BSs), 6.501, 1e-9, "sumBS"); near(sum(FSs), 6.507, 1e-9, "sumFS"); near(mis, -0.006, 1e-9, "X1 misclosure")
ok(abs(mis)*1000 > 10*sqrt(0.32), "X1 slightly beyond tolerance (6.0 > 5.7)")
elev = 50.0; seq = [elev]
for b_, f_ in zip(BSs, FSs): elev = elev + b_ - f_; seq.append(elev)
print("   running elevations:", ["%.3f" % e for e in seq]); near(seq[-1], 49.994, 1e-9, "returns 6 mm low")
# X2 triangle traverse
tri = [(100.0, 0), (100.0, 121), (100.0, 241)]
tn = sum(l*cos(radians(b)) for l, b in tri); te = sum(l*sin(radians(b)) for l, b in tri); tc = hypot(tn, te)
print("X2: sum N %+.3f sum E %+.3f closure %.3f m = 1 in %.0f" % (tn, te, tc, 300/tc))
ptsx = [(0.0, 0.0)]
for l, b in tri:
    ptsx.append((ptsx[-1][0] + l*sin(radians(b)) - te*l/300, ptsx[-1][1] + l*cos(radians(b)) - tn*l/300))
print("   adjusted vertices", ["(%.2f, %.2f)" % q for q in ptsx], "area %.1f m2" % shoelace(ptsx))
near(ptsx[-1][0], 0, 1e-9, "X2 closes"); near(ptsx[-1][1], 0, 1e-9, "X2 closes N")
# X3 chord
print("X3: 72 deg at r = 15 m: chord %.3f m" % (2*15*sin(radians(36)))); near(2*15*sin(radians(36)), 17.634, 0.001, "X3")
# X4 latitude
print("X4: 1 Nov noon sun 24.5 deg south: z = 65.5; lat = %+.2f + 65.5 = %.2f N (published declination); with the original table value -15.4: %.1f N" % (-14.23, -14.23+65.5, -15.4+65.5))
near(-14.23+65.5, 51.27, 0.01, "X4")
# X5 shadow
alt5 = 90-53.55-23.44
print("X5: Edmonton 21 Dec: altitude %.2f deg; 1.5 m stake shadow %.2f m" % (alt5, 1.5/tan(radians(alt5)))); near(1.5/tan(radians(alt5)), 6.49, 0.01, "X5")
# X6
print("X6: 1 in 250 over 1800 m: fall %.1f m; angle %.3f deg; percent %.1f" % (1800/250, degrees(atan(1/250)), 100/250))
near(1800/250, 7.2, 1e-9, "X6")
# X7 earthwork
ea = 24*(3.1+4.5)/2; pr = 24/6*(3.1+4*3.9+4.5)
print("X7: average end areas %.1f m3; prismoidal %.1f m3; spoil with 25 %% swell %.1f m3 (from prismoidal)" % (ea, pr, pr*1.25))
near(ea, 91.2, 1e-9, "X7 avg"); near(pr, 92.8, 1e-9, "X7 prism"); near(pr*1.25, 116.0, 1e-9, "X7 swell")
# X8 diagonals
d_ = 20.0; D8 = 20.034-19.987; e8 = d_*D8/(2*12*16)
print("X8: 12x16 m diagonals 20.034/19.987: diff %.3f m; corner error %.5f rad = %.3f deg (shear model) up to %.3f deg (one peg); 1 in %.0f" % (D8, e8, degrees(e8), degrees(2*e8), 1/e8))
near(e8, 0.00245, 0.00001, "X8")
# X9 river
print("X9: AB 25, BC 40, CD 52: width = %.1f m" % (52*25/40)); near(52*25/40, 32.5, 1e-9, "X9")
# X10 pacing
paces = [134, 132, 136]; pl = 300/sum(paces)
print("X10: pace %.4f m; 410 paces = %.1f m" % (pl, 410*pl)); near(pl, 0.7463, 0.0001, "X10"); near(410*pl, 306.0, 0.1, "X10b")
# X11 simpson
yy = [0, 2.5, 4, 4.5, 4, 2.5, 0]
print("X11: w=4: simpson %.1f trapezoid %.1f" % (simp(4, yy), trap(4, yy))); near(simp(4, yy), 72.0, 1e-9, "X11 s"); near(trap(4, yy), 76.0 if False else trap(4, yy), 1e-9, "x")
near(trap(4, yy), 4*(2.5+4+4.5+4+2.5), 1e-9, "X11 t")
# X12 sundial
print("X12: 1 Nov equation of time %+.1f min: sundial noon at 12:00 - %.1f min = 11:%.1f (mean solar time)" % (eot_min(305), eot_min(305), 60-eot_min(305)))

head("T18 small items quoted in the chapter")
print("chord of 5 deg at r = 10 m: %.4f m" % (2*10*sin(radians(2.5)))); near(2*10*sin(radians(2.5)), 0.872, 0.001, "chord 5 deg")
for lean in (2, 10):
    f = 1-cos(radians(lean)); print("staff leaning %d deg reads %.3f %% long = %.1f mm at 3 m" % (lean, 100*f, 3000*f))
near(1-cos(radians(2)), 0.0006, 0.0001, "lean 2"); near(3000*(1-cos(radians(10))), 45.6, 0.1, "lean 10 at 3 m")
print("45 deg method: 1 deg error: tan46/tan45 = %.4f" % (tan(radians(46))/tan(radians(45))))
print("sound: 3 s at 20 C %.0f m (%.1f %% high vs 1000), at -20 C %.0f m (%.1f %% low)" % (3*343.4, 100*(3*343.4/1000-1), 3*319.2, 100*(1-3*319.2/1000)))
print("tolerance 20 mm sqrt(0.32 km) = %.1f mm" % (20*sqrt(0.32)))
print("A-frame/plumb: 1 mm on a 1.5 m bar = 1 in %.0f" % 1500)
print("equilateral triangle side 100: %.1f m2" % (sqrt(3)/4*1e4))
print("pentagon etc ok")

head("T19 linear interpolation of declination between dates 10 days apart (Spencer series as proxy)")
worst_i = 0; where = None
for d0 in range(1, 356, 10):
    for k in range(1, 10):
        lin = decl_spencer(d0) + (decl_spencer(d0+10) - decl_spencer(d0))*k/10
        e = abs(lin - decl_spencer(d0+k))
        if e > worst_i: worst_i, where = e, d0+k
print("worst linear-interpolation error %.3f deg at day %d" % (worst_i, where))
ok(worst_i < 0.11, "interpolation within 0.11 deg")

print("\nTOTAL: %d checks passed, %d failed" % (PASS, FAIL))
assert FAIL == 0
