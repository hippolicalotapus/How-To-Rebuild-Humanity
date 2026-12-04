"""A09 Vol09 Ch2 Parts 4-5 and R7-R9 calculations (Ch2C):
 1 tilt hammer (fall time, strokes/min, blow energy, draft per blow, anvil efficiency, lift power, water flow)
 2 rolling mill (angle of bite, max draft, % per pass, roll force/torque/power, passes, plate cooling and passes per heat)
 3 wire drawing (die sequence, draw stress with work hardening, draw force, crank limit, anneal count)
 4 three-plate scraping model (toy 2-D simulation; two-plate vs three-plate)
 5 thermal equalisation of gauges and plates (lumped model) and expansion
 6 lathe tolerance consistency (taper, tail offset, tool height, squareness) and R8 numbers
 7 leadscrew sheet (R9 example fit, reading resolution, change-gear search)
Run: python3 a09_ch2c_forming_precision_calc.py > a09_ch2c_forming_precision_calc.out.txt
STATUS: no outside source fetched this run. Constants (steel density, specific heat, expansion 11.7e-6/K,
Stefan-Boltzmann, G, hot flow stress ranges, work-hardening K and n) are RECALLED textbook values or ASSUMED
and are marked. Nothing here was tested on a real hammer, mill, die, plate or lathe."""
import math, itertools, random
P = print
g = 9.81
rho_s = 7850.0

P("== 1. TILT HAMMER")
m = 100.0
P("lift h(m) | free-fall t(s) | max strokes/min (period = 2*t_fall: lift time = fall time, ASSUMED) | tip speed v=sqrt(2gh) (m/s) | E=m g h (J)")
for h in (0.05, 0.10, 0.15, 0.20, 0.30, 0.40):
    tf = math.sqrt(2*h/g); spm = 60/(2*tf); v = math.sqrt(2*g*h); E = m*g*h
    P(f" {h:.2f} | {tf:.3f} | {spm:5.0f} | {v:.2f} | {E:6.1f}")
# h for 200 strokes/min and 100 spm
for spm in (100, 150, 200):
    T = 60/spm; tf = T/2; h = 0.5*g*tf*tf
    P(f" spm {spm}: period {T:.2f} s, max free-fall lift {h:.3f} m, E for 100 kg {m*g*h:.0f} J")
# draft per blow
P("\nDraft per blow: dh = eta * E / (sigma_f * A_c * f_fric); bar 25 mm square, die width 60 mm so A_c = 25x60 mm2, f_fric 1.3 ASSUMED")
Ac = 0.025*0.060
for sig in (60e6, 100e6):
    for E in (49.05, 98.1, 147.15, 196.2):
        for ma_ratio in (3, 10):
            eta = ma_ratio/(1+ma_ratio)
            dh = eta*E/(sig*Ac*1.3)
            P(f" sigma_f {sig/1e6:.0f} MPa, E {E:6.1f} J, anvil/head {ma_ratio:2d} (eta {eta:.2f}): draft {dh*1000:.2f} mm per blow")
P("anvil mass fraction: eta = Ma/(Ma+Mh): Ma/Mh = 1:0.50, 3:0.75, 5:0.833, 10:0.909, 20:0.952")
# lift power
P("\nLift power P = m g h f /eta_cam ; eta_cam 0.6 ASSUMED, helve self-weight ignored")
for (mh, h, spm) in ((50, .15, 150), (100, .15, 150), (150, .15, 150), (100, .10, 200), (100, .20, 120)):
    Pw = mh*g*h*spm/60/0.6
    P(f" head {mh} kg, h {h} m, {spm}/min: {Pw/1000:.2f} kW at the shaft")
P("Water wheel: P = eta_w rho g Q H; eta_w 0.6 ASSUMED; Q for the 100 kg, 0.15 m, 150 per min case (0.61 kW at the shaft)")
Pw = 100*g*.15*150/60/0.6
for H in (1.5, 2, 3, 5):
    Q = Pw/(0.6*1000*g*H)
    P(f" H {H} m: Q = {Q*1000:.0f} L/s")
P("cam: head lift = cam lift * R_head/r_cam: cam lift 0.08 m, r_cam 0.4, R_head 1.2 -> %.2f m" % (0.08*1.2/0.4))

P("\n== 2. ROLLING MILL")
def dh_max(R, mu): return R*(1-math.cos(math.atan(mu)))
P("max draft dh = R(1-cos(atan mu)) ~ mu^2 R /2... R(mm) mu: dh(mm)")
for D in (150, 200, 250):
    R = D/2
    P(" roll dia %d mm: " % D + "  ".join(f"mu {mu}: {dh_max(R,mu):.2f}" for mu in (0.2, 0.3, 0.4)))
P("allowed %% of thickness per pass, R=100 mm: mu 0.3 -> dh %.2f mm; mu 0.4 -> %.2f mm" % (dh_max(100, .3), dh_max(100, .4)))
for t0 in (5, 10, 20, 40):
    P(f" t0 {t0} mm: mu.3 max {dh_max(100,.3)/t0*100:5.1f} %, mu.4 max {dh_max(100,.4)/t0*100:5.1f} %  (Original 10-20 % feasible? 10%: {'yes' if 0.1*t0<=dh_max(100,.3) else 'NO'}, 20%: {'yes' if 0.2*t0<=dh_max(100,.3) else 'NO'})")
P("\nRoll force and power example: width 60 mm, 20 -> 17 mm, R 100 mm, plane-strain hot flow stress 100 MPa ASSUMED (range 50-150), f 1.2 ASSUMED")
R = 0.100; w = 0.060; t0 = 0.020; t1 = 0.017; dh = t0-t1
L = math.sqrt(R*dh); sig = 100e6
F = 1.2*sig*w*L; torque_total = F*L        # two rolls, arm 0.5 L each
for rpm in (20, 30, 40):
    om = 2*math.pi*rpm/60
    P(f" contact length {L*1000:.1f} mm, force {F/1000:.0f} kN, total torque both rolls {torque_total:.0f} N m, {rpm} rpm: {torque_total*om/1000:.2f} kW, surface speed {om*R:.2f} m/s")
P(" Original 'reduction 10-20 %%' with this width: force scales with sqrt(dh): dh 2 mm F %.0f kN; dh 4 mm F %.0f kN" % (1.2*sig*w*math.sqrt(R*0.002)/1e3, 1.2*sig*w*math.sqrt(R*0.004)/1e3))
P("water flow for the 30 rpm case: P_shaft/ (0.6*rho*g*H): ")
om = 2*math.pi*30/60; Psh = torque_total*om/0.8   # 0.8 gear/bearing efficiency ASSUMED
for H in (2, 3, 5):
    P(f" H {H} m: shaft power with 0.8 drive efficiency {Psh/1000:.2f} kW, Q {Psh/(0.6*1000*g*H)*1000:.0f} L/s")
P("people-equivalents at 75 W: %.0f" % (Psh/75))
P("\nRoll neck bending and bearing pressure (formula recalled; arm 60 mm from roll body edge to bearing centre ASSUMED; total force 125 kN shared by two necks)")
Fn = 125e3/2; arm = 0.060
for dn in (50, 60, 80, 100):
    dm = dn/1000; M = Fn*arm; sg = 32*M/(math.pi*dm**3)
    P(f" neck {dn} mm: M {M/1000:.2f} kN m, bending stress {sg/1e6:.0f} MPa, bearing pressure on dia x length(=dia) {Fn/(dm*dm)/1e6:.1f} MPa")
P("Treadle hammer: 50 kg, 0.15 m, 100/min, eta_c 0.6: %.0f W at the shaft = %.1f people at 75 W" % (50*g*.15*100/60/0.6, 50*g*.15*100/60/0.6/75))
P("Hand sledge energy 3 kg and 5 kg at 2 m/s: %.0f J and %.0f J" % (0.5*3*4, 0.5*5*4))

P("\nNumber of passes n = ln(t_f/t_0)/ln(1-r)")
for (a, b) in ((20, 5), (20, 10), (10, 3)):
    P(f" {a}->{b} mm: " + ", ".join(f"r {r}: {math.log(b/a)/math.log(1-r):.2f} -> {math.ceil(math.log(b/a)/math.log(1-r)-1e-9)}" for r in (0.10, 0.15, 0.20)))
P("\nPlate cooling in air, both faces, T0 1150 C: dT/dt = -(2/(rho c t)) [eps sigma (T^4-Ta^4) + h (T-Ta)], c 650 J/kg/K, eps 0.8, h 15 W/m2/K ASSUMED; time to fall from 1150 to 900 C")
sb = 5.670e-8; Ta = 293.15
def cool_time(t, T0=1150.0, T1=900.0, c=650.0, eps=0.8, h=15.0):
    T = T0+273.15; tt = 0.0; dt = 0.01
    while T > T1+273.15:
        q = eps*sb*(T**4-Ta**4)+h*(T-Ta)
        T -= 2/(rho_s*c*t)*q*dt; tt += dt
    return tt
for t in (2, 3, 5, 10, 20, 40):
    P(f" t {t:2d} mm: {cool_time(t/1000):6.1f} s ; passes per heat if each pass+return takes 10 s: {int(cool_time(t/1000)//10)}")
P("\nHeats for 20 -> 3 mm at 15 % per pass, 10 s per pass, reheat when the pass would end after the 1150->900 C window of the plate at the pass start")
t = 20.0; heats = 1; elapsed = 0.0; npass = 0; seq = []
while t > 3.0:
    win = cool_time(t/1000)
    if elapsed + 10 > win:
        heats += 1; elapsed = 0.0
    elapsed += 10; t *= 0.85; npass += 1; seq.append(round(t, 2))
P(f" passes {npass}, heats {heats}; thickness after each pass: {seq}")
P(" 20 mm to 5 mm at 15 %: heats needed ~ passes / passes per heat (thin stage dominates)")

P("\n== 3. WIRE DRAWING")
K = 530e6; n_h = 0.26; eps0 = 0.05      # sigma_f = K (eps+eps0)^n ; low-carbon steel, recalled/ASSUMED
def sf(e): return K*(e+eps0)**n_h
P("annealed yield sf(0) = %.0f MPa; UTS proxy after eps 0.5: %.0f, 1.0: %.0f, 2.0: %.0f MPa" % (sf(0)/1e6, sf(.5)/1e6, sf(1)/1e6, sf(2)/1e6))
def mean_sf(e0, e1, N=200):
    return sum(sf(e0+(e1-e0)*(i+.5)/N) for i in range(N))/N
alpha = math.radians(6); mu = 0.10
fric = 1+mu/math.tan(alpha)
P("die semi-angle 6 deg, mu 0.10 (tallow/soap, ASSUMED): friction factor 1+mu cot(a) = %.2f; redundant-work factor not added" % fric)
r_area = 0.22
d = 6.0; e = 0.0; k = 0
P("draw | d_in -> d_out (mm) | area red % | eps_cum | sigma_d (MPa) | exit strength proxy (MPa) | ratio | force (N)")
rows = []
cum_since = 0.0
while d > 1.0:
    d1 = d*math.sqrt(1-r_area)
    A1 = math.pi/4*d1**2*1e-6
    es = math.log((d/d1)**2)
    sm = mean_sf(e, e+es)
    sd = sm*fric*es
    F = sd*A1
    e += es; k += 1
    rows.append((k, d, d1, e, sd, sf(e), F))
    P(f" {k:2d} | {d:.2f} -> {d1:.2f} | {r_area*100:.0f} | {e:.2f} | {sd/1e6:5.0f} | {sf(e)/1e6:5.0f} | {sd/sf(e):.2f} | {F:6.0f}")
    d = d1
P("draws to 1.0 mm from 6.0 mm: %d (ideal count ln(36)/ln(1/0.78)= %.2f)" % (k, math.log(36)/math.log(1/0.78)))
cum = 0.0; anneals = 0
for (kk, d0, d1, e_, sd, s_, F) in rows:
    pass
for iv in (2, 3, 4, 5):
    P(f" anneal every {iv} draws: anneals needed (not counting the last) = {(k-1)//iv}; cumulative area reduction between anneals = {(1-(1-r_area)**iv)*100:.0f} %")
P(" ratio sigma_d/exit strength is about constant ~0.45 (0.7 is the usual practical ceiling, ASSUMED), so draw force alone does not demand annealing; ductility does (not modelled)")
# hand crank limit
P("\nHand-cranked limit: 150 N at the handle (75 W / 0.5 m/s), crank 0.40 m, drum radius 0.10 m: wire pull = 150*0.40/0.10 = %.0f N; with a 2:1 gear in addition %.0f N" % (150*0.4/0.1, 150*.4/.1*2))
for lim in (600, 1200):
    ok = next(r for r in rows if r[6] <= lim)
    P(f" wire pull limit {lim} N: first draw within the limit is draw {ok[0]} ({ok[1]:.2f} -> {ok[2]:.2f} mm, {ok[6]:.0f} N); every earlier (thicker) draw needs more than {lim} N")
P(" wire speed at 0.5 m/s handle with 0.4/0.1: %.3f m/s -> 1 m takes %.0f s; 100 m of wire per draw takes %.1f min" % (0.5*0.1/0.4, 1/(0.5*.1/.4), 100/(0.5*.1/.4)/60))
P(" break-load check: exit wire breaking load (proxy strength x area) against draw force:")
for (kk, d0, d1, e_, sd, s_, F) in rows:
    if kk in (1, 4, 8, 12, 15):
        P(f"   draw {kk}: exit {d1:.2f} mm breaks at {s_*math.pi/4*d1**2*1e-6:.0f} N vs draw force {F:.0f} N")
P(" anneal energy 1 kg wire to 700 C: %.2f MJ" % (0.6e3*(700-20)/1e6))

P("\n== 4. THREE-PLATE SCRAPING MODEL (toy; mirror/flip effects ignored; random seed fixed)")
import numpy as np
def make_plate(rng, N=24, amp=20.0):
    x = np.linspace(-1, 1, N); X, Y = np.meshgrid(x, x)
    f = np.zeros((N, N))
    for (a, b) in ((2, 0), (0, 2), (1, 1), (3, 0), (0, 3), (2, 1), (1, 2)):
        f += rng.normal(0, amp/ (1+a+b))*np.cos(np.pi*a*X/2+rng.uniform(0, 6.28))*np.cos(np.pi*b*Y/2+rng.uniform(0, 6.28))
    f += rng.normal(0, 1.0, (N, N))
    return f
def plane_fit(f, mask=None):
    N = f.shape[0]; x = np.linspace(-1, 1, N); X, Y = np.meshgrid(x, x)
    Amat = np.c_[X.ravel(), Y.ravel(), np.ones(N*N)]
    if mask is None: mask = np.ones(N*N, bool)
    coef, *_ = np.linalg.lstsq(Amat[mask], f.ravel()[mask], rcond=None)
    return (Amat@coef).reshape(N, N)
def rms_flat(f):
    r = f-plane_fit(f); return float(np.sqrt((r**2).mean()))
def pv_flat(f):
    r = f-plane_fit(f); return float(r.max()-r.min())
DELTA = 3.0   # um: marking-compound film; points within DELTA of the rest plane show as spots
BITE = 1.5    # um removed by one scraper bite on each marked spot
def scrape(fa, fb, which, bite=None, delta=None):
    bite = BITE if bite is None else bite; delta = DELTA if delta is None else delta
    s = fa+fb
    mask = np.ones(s.size, bool)
    for _ in range(12):
        pl = plane_fit(s, mask).ravel(); r = s.ravel()-pl
        mask = r >= np.quantile(r, 0.85)
    pl = plane_fit(s, mask); r = s-pl
    hi = r > r.max()-delta
    for w in which:
        if w == 'a': fa = fa-bite*hi
        else: fb = fb-bite*hi
    return fa, fb
def run(three, cycles, seed=3):
    rng = np.random.default_rng(seed)
    A, B, C = make_plate(rng), make_plate(rng), make_plate(rng)
    hist = []
    for c in range(cycles):
        hist.append((rms_flat(A), rms_flat(B), rms_flat(C), float(np.sqrt(((A+B-plane_fit(A+B))**2).mean()))))
        if three:
            A, B = scrape(A, B, 'ab')
            C, A = scrape(C, A, 'a')   # scrape C only (first argument)
            C, B = scrape(C, B, 'b')
            A, B = scrape(A, B, 'a')
        else:
            A, B = scrape(A, B, 'ab')
    hist.append((rms_flat(A), rms_flat(B), rms_flat(C), float(np.sqrt(((A+B-plane_fit(A+B))**2).mean()))))
    return hist
cycles = 120
h3 = run(True, cycles); h2 = run(False, cycles)
P("cycle | THREE-plate: rms A, B, C (um) and A+B mismatch | TWO-plate only: rms A, B (um) and A+B mismatch")
for c in (0, 5, 10, 20, 40, 60, 90, 120):
    a = h3[c]; b = h2[c]
    P(f" {c:3d} | {a[0]:5.2f} {a[1]:5.2f} {a[2]:5.2f} | mismatch {a[3]:5.2f} || {b[0]:5.2f} {b[1]:5.2f} | mismatch {b[3]:5.2f}")
P(" (rms of plate surface about its own best plane, micrometres; random initial plates, ~12 um rms; surface fields 24x24; points within 3 um of the rest plane count as spots; each spot loses 1.5 um per bite)")
def first_below(h, lim):
    for i, row in enumerate(h):
        if max(row[0], row[1], row[2]) < lim: return i
    return None
P("cycles until all three plates are below 2 um / 1 um rms (3 seeds), and two-plate floor (rms of A, B at cycle 120):")
for sd in (3, 4, 5):
    hh = run(True, 120, seed=sd); h2b = run(False, 120, seed=sd)
    P(f"  seed {sd}: three-plate first <2 um at cycle {first_below(hh,2.0)}, <1 um at cycle {first_below(hh,1.0)}, final rms {max(hh[-1][:3]):.2f} um; two-plate final rms A {h2b[-1][0]:.2f}, B {h2b[-1][1]:.2f}, mismatch {h2b[-1][3]:.2f} um; start rms {max(hh[0][:3]):.1f} um")
P("each cycle = four scraping steps (A+B, C, B, A) = 5 plate-scrapings; one bite 1.5 um: a plate 12 um out needs at least 12/1.5 = 8 bites at every spot even in the ideal case")
import csv
with open('a09_ch2c_sim_history.csv', 'w', newline='') as fh:
    wr = csv.writer(fh); wr.writerow(['cycle', 'three_A', 'three_B', 'three_C', 'three_mismatch', 'two_A', 'two_B', 'two_mismatch'])
    for c in range(len(h3)):
        wr.writerow([c]+[round(v, 4) for v in h3[c]]+[round(h2[c][0], 4), round(h2[c][1], 4), round(h2[c][3], 4)])
P(" spot spacing from spot density N per 25 mm square: pitch = 25/sqrt(N)")
for Nn in (10, 12, 15, 20, 25):
    P(f"  N {Nn}: pitch {25/math.sqrt(Nn):.1f} mm, spots on a 300x300 mm plate: {Nn*(300/25)**2:.0f}")
np.save('/tmp/a09_ch2c_hist.npy', np.array([h3, h2], dtype=object), allow_pickle=True) if False else None

P("\n== 5. THERMAL EQUALISATION and EXPANSION")
alpha_s = 11.7e-6; alpha_ci = 10.5e-6
P("steel growth, 100 mm per 10 C: %.4f mm (Original says 0.012: right); per 1 C per 100 mm: %.5f mm; cast iron 10.5e-6: %.4f mm per 100 mm per 10 C" % (alpha_s*0.1*10*1000, alpha_s*0.1*1000, alpha_ci*0.1*10*1000))
P("100 mm part 5 C vs 25 C: %.4f mm (Original ~0.024)" % (alpha_s*0.1*20*1000))
P("300 mm straight edge 1 C gradient top to bottom: bow ~ alpha dT L^2/(8 h) with h=30 mm: %.4f mm" % (alpha_s*1*0.3**2/(8*0.03)*1000))
P("Lumped cube soak: tau = rho c V/(h A); h 8 W/m2K (still air, ASSUMED), steel c 470; cast iron c 500. time to bring a 5 C offset to 0.5 C = tau*ln 10, to 0.1 C = tau*ln 50")
for L in (10, 25, 50, 100, 200):
    Lm = L/1000; V = Lm**3; A = 6*Lm**2
    tau = rho_s*470*V/(8*A)
    Bi = 8*(Lm/6)/50
    P(f" cube {L:3d} mm: tau {tau/60:6.1f} min, 5->0.5 C {tau*math.log(10)/60:6.1f} min, 5->0.1 C {tau*math.log(50)/60:6.1f} min, Bi {Bi:.4f}")
P(" plate 300x300x30 mm cast iron (rho 7200, c 500, both big faces + edges): tau = rho c t/(2h)(approx, faces only)= %.0f min; 5->0.5 C %.0f min" % (7200*500*0.03/(2*8)/60, 7200*500*0.03/(2*8)*math.log(10)/60))
tau_c = rho_s*470*0.025**3/(100*0.025**2)
for tmin in (1, 5, 10):
    rise = 13*(1-math.exp(-tmin*60/tau_c))
    P(f" hand hold, 25 mm steel cube, contact h 100 W/m2K on one face ASSUMED, hand 33 C vs part 20 C: contact time constant {tau_c:.0f} s; after {tmin} min bulk rise {rise:.1f} C -> growth on 100 mm {rise*alpha_s*0.1*1e3*1000:.1f} um; decay back to 0.5 C takes tau*ln(rise/0.5) = {32.0*math.log(max(rise/0.5,1)):.0f} min (tau 32 min, still air)")
P("\n== 6. LATHE ACCEPTANCE LIMITS: consistency of R8")
P("Tail offset d between centres of bar length Lb gives diameter taper over length l: dd = 2 d l / Lb")
for (Lb, l, dd) in ((300, 200, 0.02), (500, 200, 0.02), (700, 300, 0.02)):
    d_off = dd*Lb/(2*l)
    P(f" Lb {Lb}, l {l}, taper limit {dd} mm: allowed offset {d_off*1000:.1f} um ({d_off:.4f} mm)")
P("R8 test 6: bar in chuck, indicator on carriage, radial change 0.02 mm per 300 mm (horizontal plane).")
P("  turning in the chuck over 200 mm: radius change %.4f mm -> diametral taper %.4f mm (R8 test 7 limit 0.02 over 200): %s" % (0.02/300*200, 2*0.02/300*200, 'exceeds' if 2*0.02/300*200 > 0.02 else 'ok'))
P("  radial reading limit that gives <= 0.02 mm diametral taper over 200 mm: %.4f mm per 300 mm" % (0.01/200*300))
P("Vertical axis error: radial error ~ theta^2 L^2 /(2 r)... For tool height error e (mm) above/below centre on bar radius r: radial error = e^2/(2r):")
for (e_, r_) in ((0.2, 12.5), (0.5, 12.5), (1.0, 12.5), (0.5, 5.0), (0.5, 2.0)):
    P(f"   e {e_} mm, r {r_} mm: {e_*e_/(2*r_):.5f} mm on radius, {e_*e_/r_:.5f} mm on diameter")
P("Facing concavity limit 0.02 mm over 100-150 mm, and cross-slide squareness 0.03 per 100 mm = %.0f arc-seconds (%.1f mrad)" % (0.03/100/math.pi*180*3600, 0.3))
P("Cross-slide squareness error 0.03/100 on a 100 mm face: face dish (cone) = %.3f mm per 100 mm of diameter radius" % (0.03/100*50))
P("R8 test 1 twist 0.05 per 300 mm = %.0f arc-s; 0.02 mm/300 = %.0f arc-s (%.0f urad)" % (0.05/300/math.pi*180*3600, 0.02/300/math.pi*180*3600, 0.02/300*1e6))
th = 0.05/300
P("Vial radius needed to show the R8 test-1 twist limit (%.0f urad) as a 0.25 mm bubble shift: Rv = 0.25 mm / theta = %.2f m; water-level tube read to +-0.25 mm over a 1 m baseline resolves %.0f urad (limit is %.0f urad)" % (th*1e6, 0.25e-3/th, 0.25e-3/1.0*1e6, th*1e6))
P("Spirit-level reversal: a level with error e reads +e one way and -e reversed; true slope = half the difference (formula only)")
P("\n== 7. LEADSCREW SHEET (R9)")
turns = np.array([0, 10, 20, 30]); cum_err = np.array([0, .03, .08, .07])
nom = turns*3.0
meas = nom+cum_err
sl, ic = np.polyfit(turns, cum_err, 1)
P("R9 example: cumulative error slope %.5f mm/turn (%.0f ppm of 3 mm pitch), intercept %.4f; residual after line: %s" % (sl, sl/3*1e6, ic, np.round(cum_err-(sl*turns+ic), 4)))
P("  extrapolated to 300 mm (100 turns): %.2f mm if the trend were linear (acceptance 0.10 general, 0.03 precision)" % (sl*100))
P("  actual example: 0.08 mm over 60 mm = %.3f mm per 300 mm; 0.07 over 90 mm = %.3f mm per 300 mm" % (0.08/60*300, 0.07/90*300))
P("Reading resolution: reading position against a rule with lens at +-0.1 mm per reading gives error on a difference of two readings sqrt(2)*0.1 = %.2f mm: cannot see 0.03 mm; a dial/lever indicator at 0.01 mm resolution needed (R8/P2.9 instruments)" % (math.sqrt(2)*0.1))
P("Acceptance 0.10 mm per 300 mm = %.0f ppm; 0.03/300 = %.0f ppm" % (0.10/300*1e6, 0.03/300*1e6))
P("Thread pitch error effect: 1.5 mm pitch over 25 mm engagement with screw-pitch error 333 ppm: %.4f mm" % (25*333e-6))
P("Change-gear search: ratio target 1.000333 (to cancel +333 ppm); best a*c/(b*d) with 20<=teeth<=127, step 1")
tgt = 1.0003333
teeth = range(20, 128)
rats = sorted((a/b, a, b) for a in teeth for b in teeth)
rv = np.array([r[0] for r in rats])
best = []
for (r1, a, b) in rats:
    need = tgt/r1
    i = int(np.searchsorted(rv, need))
    for j in (i-1, i, i+1):
        if 0 <= j < len(rats):
            r2, c, d_ = rats[j]
            best.append((abs(r1*r2/tgt-1), a, b, c, d_, r1*r2))
best.sort()
seen = set()
cnt = 0
for e_, a, b, c, d_, rr in best:
    key = tuple(sorted([(a, b), (c, d_)]))
    if key in seen or (a == b and c == d_): continue
    seen.add(key)
    P(f"  {a}/{b} x {c}/{d_} = {rr:.7f}  error {e_*1e6:.2f} ppm")
    cnt += 1
    if cnt >= 5: break
P("single pair a/b nearest 1.0003333 with a,b<=127 (not equal): ")
sp = sorted(((abs(a/b/tgt-1), a, b) for a in teeth for b in teeth if a != b))[:3]
for e_, a, b in sp: P(f"  {a}/{b} = {a/b:.6f}, error {e_*1e6:.0f} ppm")
P("one tooth in 60 changes ratio by %.2f %% = 16,667 ppm: so an error of a few hundred ppm cannot be corrected by swapping one gear" % (100/60))
P("DONE")
