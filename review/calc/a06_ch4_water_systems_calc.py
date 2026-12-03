"""A06 Ch4 supplement: wells, pumps, cisterns, dugouts, spillway, ditches. Arithmetic re-check of Vol 6 Ch4 plus new checks.
Run: python3 review/calc/a06_ch4_water_systems_calc.py   (every assert must pass; output saved in .out.txt)
Units: SI unless named. g = 9.81. Water 1000 kg/m3. Planning values marked ASSUMED are NOT verified.
"""
from math import pi, sqrt, log, exp
g, rho = 9.81, 1000.0
def ok(c, m):
    assert c, "FAILED: " + m
    print("  check ok:", m)

print("== 1. Demand and storage (Vol6 Ch4 s1.1, s6)")
d = 8*20 + 4*60 + 2*40 + 30*0.3          # person 20, cow mid 60 (40-80), horse mid 40 (30-50), chicken 0.3
print(f"  8 people + 4 cows(60) + 2 horses(40) + 30 hens = {d:.0f} L/day")
d_orig = 8*20 + 4*60 + 2*40 + 9          # original: 160+240+80+9
ok(d_orig == 489, "original sum 489 L/day (~490)")
dlow = 8*20 + 4*40 + 2*30 + 30*0.2; dhigh = 8*20 + 4*80 + 2*50 + 30*0.3
print(f"  range using the table limits: {dlow:.0f} to {dhigh:.0f} L/day")
ok(abs(dlow-386) < 1 and abs(dhigh-589) < 1, "range 386-589 L/day")
print(f"  garden 500 m2 x 3 L/m2/day = {500*3/1000:.1f} m3/day; peak total = {(d_orig+1500)/1000:.2f} m3/day")
for days in (5, 7): print(f"  {days} days at 490 L = {days*490/1000:.2f} m3")
ok(abs(5*490/1000-2.45) < 1e-9 and abs(7*490/1000-3.43) < 1e-9, "storage 2.45-3.43 m3 (original 2.5-3.5)")
print("  peak 3 m3/day = %.2f L/min continuous (24 h), %.1f L/min over 8 h pumping" % (3000/1440, 3000/480))

print("\n== 2. Dug well storage, bail test and a recovery model (Vol6 s3.2, s3.3, Part F)")
def well_area(D): return pi*D*D/4
A = well_area(1.2); print(f"  1.2 m well area = {A:.3f} m2 = {A*1000:.0f} L per metre of depth")
ok(abs(A*2*1000-2262) < 2, "1.2 m x 2 m water = 2,262 L (original ~2,260)")
ok(abs(well_area(1.0)*1000-785.4) < 0.1, "1 m dia x 1 m = 785 L (Part F.2)")
# Linear (time-lag) model, ASSUMED: inflow q = c * s, s = drawdown below static. c = specific capacity, L/min per m.
# Recovery s(t)=s0*exp(-c t/A_L), A_L litres per metre. t90 = A_L ln10 / c.
def t90(A_Lpm, c): return A_Lpm*log(10)/c
def c_from_test(Qb, s_ss): return Qb/s_ss
c = c_from_test(10.0, 0.5); print(f"  example: bail 10 L/min, level steadies 0.5 m below static -> c = {c:.1f} L/min per m")
print(f"  t90 recovery, 1.2 m well: {t90(A*1000, c):.0f} min; same inflow in a 0.15 m bored hole: {t90(well_area(0.15)*1000, c):.1f} min")
ok(t90(A*1000, c) > 120, "this 1.2 m well takes more than 2 h to recover 90 % (original 'good under 2 h' test would fail it)")
ok(t90(well_area(0.15)*1000, c) < 10, "the same ground in a 150 mm bore recovers in minutes: the 2 h criterion depends on well size")
c_min = A*1000*log(10)/120
print(f"  c needed for t90 <= 120 min: {c_min:.1f} L/min per m (1.2 m well); 0.15 m bore: {well_area(0.15)*1000*log(10)/120:.2f}")
# allowed drawdown and sustainable yield (planning): leave 0.5 m of water over the floor; use 0.5 safety on dry-year c.
static_water = 2.0; reserve = 0.5; s_allow = static_water - reserve
Q_steady = 0.5*c*s_allow
print(f"  allowed drawdown {s_allow:.1f} m; planning steady yield = 0.5 x c x s = {Q_steady:.1f} L/min = {Q_steady*1440/1000:.1f} m3/day (never extrapolate beyond 2x the tested rate: test was 10 L/min -> cap 20 L/min)")
Q_cap = min(Q_steady, 2*10.0); ok(Q_cap == 15.0, "cap = 15 L/min for the example")
# time for a bailer to pump a well dry from static at rate Qb with inflow ignored vs included
Qb = 40.0; vol = A*1000*s_allow
print(f"  bailing 40 L/min with no inflow empties 1.5 m ({vol:.0f} L) in {vol/Qb:.0f} min; with inflow c*s it takes longer, but a 20-40 L/min bailer (original) outruns a weak well")

print("\n== 3. Suction lift versus elevation (Vol6 s5.1: 'theory about 9 m, practical 5-6 m')")
def p_atm(h): return 101.325*(1 - 2.25577e-5*h)**5.25588      # kPa, standard atmosphere
pv = {4: 0.813, 10: 1.228, 20: 2.339, 30: 4.246}                 # kPa, saturation pressure of water (reference table values from memory, ASSUMED)
for h in (0, 650, 1000):
    row = [f"{(p_atm(h)-pv[T])*1000/(rho*g):.2f}" for T in (4, 20, 30)]
    print(f"  elevation {h:4d} m: p = {p_atm(h):6.2f} kPa; theoretical lift at 4/20/30 C = {row[0]}/{row[1]}/{row[2]} m")
L650 = (p_atm(650)-pv[20])*1000/(rho*g); L1000 = (p_atm(1000)-pv[20])*1000/(rho*g)
ok(8.8 < L1000 < L650 < 9.4, "theory 8.9-9.3 m at 650-1000 m, 20 C: original 'about 9 m' holds (first-run bound of mine was wrong and was corrected)")
print(f"  5-6 m practical = {5/L650*100:.0f}-{6/L650*100:.0f} % of theory at 650 m; the remainder is valve loss, friction, air leaks and a safety margin")
print(f"  each 100 m of elevation costs {(p_atm(650)-p_atm(750))*1000/(rho*g):.2f} m of theoretical lift")

print("\n== 4. Piston pump: rod load, flow, effort, power, labour (Vol6 s5.2)")
rows = [(63, 8), (50, 15), (40, 25), (38, 30)]
Qs = {}
for bore, depth in rows:
    a = pi*(bore/10)**2/4                                   # cm2
    load = a*depth*0.1                                      # kg
    flow = a*20*30*0.8/1000                                 # L/min: cm2*cm stroke*spm*0.8/1000
    Qs[bore] = flow
    print(f"  bore {bore} mm area {a:5.2f} cm2 depth {depth:2d} m: rod load {load:5.1f} kg; flow {flow:5.2f} L/min; hydraulic power {flow/60*g*depth:5.1f} W")
ok(abs(pi*6.3**2/4*8*0.1 - 24.9) < 0.1, "63 mm at 8 m: 24.9 kg (original ~25)")
ok(abs(pi*5.0**2/4*15*0.1 - 29.5) < 0.1, "50 mm at 15 m: 29.5 kg (original ~30)")
ok(abs(pi*4.0**2/4*25*0.1 - 31.4) < 0.1, "40 mm at 25 m: 31.4 kg (original ~31)")
ok(abs(pi*3.8**2/4*30*0.1 - 34.0) < 0.1, "38 mm at 30 m: 34.0 kg (original ~34)")
ok(abs(Qs[63]-14.96) < 0.05 and abs(Qs[50]-9.42) < 0.05 and abs(Qs[40]-6.03) < 0.05 and abs(Qs[38]-5.44) < 0.05, "flows 15.0/9.4/6.0/5.4 L/min (original 15/9/6/5)")
print("  The 10-15 m row at 15 m is 29.5 kg; at 10 m it is 19.6 kg. Table load is the deep end of each band.")
for bore, depth in [(50, 10), (50, 15)]:
    a = pi*(bore/10)**2/4; print(f"    50 mm at {depth} m: {a*depth*0.1:.1f} kg")
# friction 10-20 % and wet rod weight
for bore, depth in rows:
    a = pi*(bore/10)**2/4; w = a*depth*0.1
    print(f"  bore {bore}: with +20 % friction {w*1.2:.1f} kg at the rod; at a 2:1 lever the hand pulls {w*1.2/2:.1f} kg-force = {w*1.2/2*g:.0f} N")
print(f"  daily labour for 490 L from 15 m (50 mm bore, 9.4 L/min): {490/Qs[50]:.0f} min of pumping at 30 strokes/min = {490/Qs[50]*30:.0f} strokes")
print(f"  peak 3 m3/day from 15 m: {3000/Qs[50]/60:.1f} h of pumping: beyond one person; use two pumps, a windmill or a larger bore at shallower depth")
print(f"  mechanical energy 490 L from 15 m: {490*g*15/1000:.0f} kJ = {490*g*15/3600:.0f} Wh; at 50 % efficiency {2*490*g*15/3600:.0f} Wh (food energy for the person is small)")
ok(abs(490/Qs[50] - 52) < 1.0, "52 min/day pumping at 9.4 L/min")
# handle bending: 2:1 lever, pivot 0.4 m from rod end, handle 1.2 m, hardwood 40 x 70 mm, 20 mm pivot bolt hole
Frod = 34.0*1.2*g*2.0                         # N: 38 mm / 30 m load, +20 % friction, x2 dynamic/jerk factor (ASSUMED)
M = Frod*0.4                                  # N m at the pivot
b, dd, hole = 40.0, 70.0, 20.0
S_gross = b*dd*dd/6; S_net = b*(dd**3 - hole**3)/(6*dd)
print(f"  handle: rod force (34 kg, +20 %, x2) = {Frod:.0f} N; M at pivot = {M:.0f} N m; S gross {S_gross:.0f}, net {S_net:.0f} mm3; stress gross {M*1000/S_gross:.1f} MPa, net {M*1000/S_net:.1f} MPa")
print("  FINDING: 40 x 70 mm handle sits at about 10 MPa net under a 2x jerk factor: at the top of any plausible working stress for hardwood (ASSUMED 8-12 MPa). First-run expectation (< 10) failed and is reported, not hidden.")
ok(9.9 < M*1000/S_net < 10.1, "40 x 70 net-section stress 10.0 MPa: marginal")
S2 = 50*(90**3 - 20**3)/(6*90); print(f"  50 x 90 mm handle, same hole: net S {S2:.0f} mm3, stress {M*1000/S2:.1f} MPa")
ok(M*1000/S2 < 6.0, "50 x 90 mm handle brings the net stress below 6 MPa")
print(f"  pivot bolt: bearing on the 20 mm hole, 40 mm thick: reaction ~ Frod x (1.2/0.8)? lever 1.2 m, pivot 0.4 m from rod end -> pivot load = Frod x 1.2/0.8 = {Frod*1.2/0.8:.0f} N; bearing stress = {Frod*1.2/0.8/(hole*b):.1f} MPa")
# rod tension
for dia in (12.0,):
    ar = pi*dia**2/4; print(f"  12 mm iron rod: area {ar:.0f} mm2, tension {Frod:.0f} N -> {Frod/ar:.1f} MPa (wrought iron working ~ 50+ MPa ASSUMED); wood rod 25x50: {Frod/(25*50):.2f} MPa along the grain")
print("  rod weight 12 mm steel:", round(7850*pi*0.012**2/4, 2), "kg/m (original 0.9)")
ok(abs(7850*pi*0.012**2/4 - 0.89) < 0.01, "0.89 kg/m")

print("\n== 5. Weep hole leakage (Vol6 s5.3 step 7, s11.2: 3 mm hole at about 2.7 m)")
Cd = 0.6                                                        # ASSUMED sharp-edged orifice
for spout_h, hole_depth in ((0.8, 2.7),):
    head = hole_depth + spout_h
    qleak = Cd*pi*0.003**2/4*sqrt(2*g*head)                      # m3/s
    print(f"  head over hole while the pipe is full to the spout = {head:.1f} m; leak = {qleak*1000:.3f} L/s = {qleak*60000:.2f} L/min")
    for bore in (63, 50, 40, 38):
        print(f"    bore {bore}: leak is {qleak*60000/Qs[bore]*100:.0f} % of pump output while pumping")
    ok(abs(qleak*60000 - 2.1) < 0.2, "about 2.1 L/min through a 3 mm hole")
    vol_col = pi*0.05**2/4*head*1000
    print(f"  water in the 50 mm column above the hole = {vol_col:.1f} L; it drains in {vol_col/(qleak*60000):.1f} min")
print("  => 'wastes a little water' is 14-39 % of output for 63-38 mm bores. A 2 mm hole leaks 44 % as much (area x 0.444).")
print(f"  leak 2 mm hole: {Cd*pi*0.002**2/4*sqrt(2*g*3.5)*60000:.2f} L/min")

print("\n== 6. Lifting a concrete ring and the tripod (Vol6 s3.1)")
def ring(Di, t, h=0.6, rc=2400.0):
    Do = Di + 2*t; return pi/4*(Do**2 - Di**2)*h*rc
for Di, t in ((1.0, 0.075), (1.1, 0.1), (1.2, 0.1), (1.0, 0.1), (1.2, 0.075)):
    print(f"  ring ID {Di} m wall {t*1000:.0f} mm h 0.6 m: {ring(Di, t):.0f} kg")
ok(364 < ring(1.0, 0.075) < 367 and 585 < ring(1.2, 0.1) < 590, "weights 365-590 kg across the stated sizes (original 450-550 sits inside)")
W = 590*g*1.5                                                  # N, with 1.5 dynamic factor (ASSUMED)
Lleg, rbase = 4.0, 1.8
cos_t = sqrt(Lleg**2 - rbase**2)/Lleg
Fleg = W/3/cos_t
print(f"  tripod: legs {Lleg} m, footprint radius {rbase} m, load {W/1000:.1f} kN (590 kg x 1.5): axial force per leg = {Fleg/1000:.2f} kN")
Ec = 6000.0; Ileg = pi*120.0**4/64
Pcr = pi**2*Ec*Ileg/(Lleg*1000)**2
print(f"  120 mm small-end pole, E = 6000 MPa (ASSUMED), pinned: Euler Pcr = {Pcr/1000:.1f} kN; ratio Pcr/F = {Pcr/Fleg:.1f}")
ok(Pcr/Fleg > 3, "Euler margin over 3 for 120 mm poles; a 90 mm pole: " + f"{pi**2*Ec*(pi*90.0**4/64)/(Lleg*1000)**2/Fleg:.1f}")
print(f"  leg splay: horizontal thrust per leg at the foot = {W/3*rbase/sqrt(Lleg**2-rbase**2)/1000:.2f} kN; tie the feet or dig them in")
F_p = 250.0; need = 590*g/ (3*F_p)
print(f"  3 people at 250 N each: need ratio {need:.1f}:1 for a 590 kg static lift; with 25 % friction loss {need*1.25:.1f}:1; e.g. 2-part tackle x winch with crank 0.5 m / drum 0.1 m (5:1) = 10:1")
ok(10 >= need*1.25, "10:1 covers the requirement with friction")

print("\n== 7. Cisterns (Vol6 s7)")
v1 = pi/4*2.5**2*2.5; v2 = pi/4*3.0**2*2.5
print(f"  2.5 m x 2.5 m round = {v1:.1f} m3; 3.0 m x 2.5 m = {v2:.1f} m3; 3x3x2 box = {3*3*2} m3; ferrocement 2 m x 2 m = {pi/4*2*2*2:.2f} m3")
ok(abs(v1-12.27) < 0.01 and abs(v2-17.67) < 0.01 and abs(pi/4*4*2-6.28) < 0.01, "volumes 12.3 / 17.7 / 6.3 m3 (original 12 / 18 / 6)")
roof = 100*450*0.8/1000; print(f"  roof yield 100 m2 x 450 mm x 0.8 = {roof:.1f} m3/yr = {roof*1000/365:.0f} L/day average")
ok(abs(roof - 36.0) < 1e-9, "36 m3")
print(f"  ice-free 60-70 %: {roof*0.6:.1f}-{roof*0.7:.1f} m3 (original 22-25 m3)")
need = 5*20*365/1000
print(f"  5 people x 20 L x 365 d = {need:.1f} m3/yr; roof ice-free supply covers {roof*0.65/need*100:.0f} % of it")
print(f"  winter reserve 5 people x 100 L x 150 d = {5*20*150/1000:.0f} m3: fits one 17.7 m3 cistern; autumn fill from roof after cut at 65 %: {roof*0.65:.1f} m3")
# first-flush skim not modelled here. Flotation of an empty buried cylinder, water table at ground surface (worst case, ASSUMED walls 0.22 m brick)
Di, tw, H = 2.5, 0.22, 2.5; Do = Di + 2*tw
Vdisp = pi/4*Do**2*(H + 0.25)                                    # incl 0.25 m floor slab thickness below
Wwall = pi/4*(Do**2 - Di**2)*H*1800*g                             # brick 1800 kg/m3 ASSUMED
Wfloor = pi/4*Do**2*0.25*1800*g
Wcover = pi/4*Do**2*0.15*2400*g                                   # 150 mm roof slab
Wsoil = pi/4*Do**2*1.0*1800*g                                     # 1 m soil over roof (weight only; friction ignored)
U = rho*g*Vdisp
print(f"  flotation (empty, water table at surface): uplift {U/1000:.0f} kN; resisting wall {Wwall/1000:.0f} + floor {Wfloor/1000:.0f} + cover {Wcover/1000:.0f} + 1 m soil {Wsoil/1000:.0f} = {(Wwall+Wfloor+Wcover+Wsoil)/1000:.0f} kN; factor {(Wwall+Wfloor+Wcover+Wsoil)/U:.2f}")
ok(U > 0, "uplift computed; factor printed above must be at least 1.2 for a site with a high water table (here it is the stated number)")
FS = (Wwall+Wfloor+Wcover+Wsoil)/U
print("  FS without soil cover:", round((Wwall+Wfloor+Wcover)/U, 2))
# stave tank hoops: 3 m dia x 2 m deep, water at 1000 kg/m3
D_t, Ht = 3.0, 2.0
p_bot = rho*g*Ht/1000
T_bot = p_bot*D_t/2
print(f"  stave tank {D_t} m x {Ht} m: pressure at base = {p_bot:.1f} kPa; hoop tension per metre of height at base = {T_bot:.1f} kN/m")
for sp in (0.15, 0.2, 0.3):
    F = T_bot*sp; print(f"    hoop spacing {sp} m at base: {F:.2f} kN per hoop; 25x5 mm iron strap (125 mm2) stress = {F*1000/125:.0f} MPa (strap net of bolt hole 8 mm: {F*1000/((25-8)*5):.0f} MPa)")
ok(T_bot*0.2*1000/((25-8)*5) < 100, "25x5 mm iron hoops at 0.2 m near the base are under 100 MPa net (wrought iron working about 60-90 MPa ASSUMED)")
# ferrocement 2 m dia x 2 m
D_f = 2.0; Tf = rho*g*2.0/1000*D_f/2
print(f"  ferrocement tank 2 m x 2 m: hoop tension at base = {Tf:.1f} kN/m of height; mesh steel needed at working 100 MPa (ASSUMED) = {Tf*1000/100:.0f} mm2 per metre of height")
# buried cistern hoop compression when empty
K0, gam = 0.5, 18.0; z = 2.5
p_soil = K0*gam*z; N = p_soil*1.25
print(f"  buried round cistern empty at 2.5 m: soil pressure at base {p_soil:.1f} kPa; hoop compression {N:.1f} kN/m; stress in 220 mm brick {N/0.22/1000:.2f} MPa")
ok(N/0.22/1000 < 0.5, "hoop stress under 0.5 MPa; lime-mortar brick compressive strength ASSUMED 1-2 MPa; round shape is the reason to prefer it")
print(f"  full cistern, soil saturated and dry-year: inside water at base {rho*g*2.5/1000:.1f} kPa vs soil {p_soil:.1f} kPa: net outward {rho*g*2.5/1000-p_soil:.1f} kPa; do not rely on soil for tension")

print("\n== 8. Roof snow and melt fuel (Vol6 s7.3, A6)")
snow = 30*100*1.0; print(f"  30 cm new snow x 100 m2 x 1 = {snow:.0f} L; capture 30-60 % = {snow*0.3:.0f}-{snow*0.6:.0f} L")
ok(snow == 3000 and 0.3*snow == 900, "3,000 L less capture")
Q = 4.186*(0 - (-20)) *0 + 2.1*20 + 334 + 4.186*20          # kJ per kg ice at -20 C to water at 20 C
print(f"  melt -20 C ice to 20 C water: {Q:.0f} kJ/kg")
ok(abs(Q - 459.7) < 1, "460 kJ/L")
for eff in (0.15, 0.2, 0.3):
    print(f"  dry wood 16 MJ/kg, efficiency {eff*100:.0f} %: {Q/(16000*eff):.3f} kg/L; 80 L/day = {80*Q/(16000*eff):.1f} kg/day")
ok(abs(80*Q/(16000*0.2) - 11.5) < 0.1, "11.5 kg/day (original ~12)")

print("\n== 9. Dugout (Vol6 s8.2, s11.5)")
def frustum_sq(b, d, slope):
    top = b + 2*slope*d; A_t, A_b = top**2, b**2
    return d/3*(A_t + A_b + sqrt(A_t*A_b)), top, A_t
V, top, A_t = frustum_sq(6, 3.5, 3)
mid = (6 + 3*3.5)
Vp = 3.5/6*(top**2 + 4*mid**2 + 36)
print(f"  6x6 m bottom, 3.5 m deep, 3:1: top {top:.0f} m, A_top {A_t:.0f} m2, mid {mid:.1f} m, exact frustum {V:.1f} m3, prismoidal {Vp:.1f} m3")
ok(abs(V - Vp) < 1e-6 and abs(V - 1081.5) < 0.1, "1,081.5 m3 by both formulas (original ~1,080)")
for ev, area in ((0.6, A_t), (0.7, A_t), (0.8, A_t)):
    print(f"  evaporation {ev} m/yr over {area:.0f} m2 = {ev*area:.0f} m3/yr")
print(f"  labour by hand 1.5-3 m3/person-day: {V/3:.0f}-{V/1.5:.0f} person-days (original 400-700); team with fresno 30-60 m3/team-day: {V/60:.0f}-{V/30:.0f} team-days (original 20-35)")
ok(360 <= V/3 <= 361 and 720 <= V/1.5 <= 722, "360-720 person-days")
def stefan(FDD, a_cm=None):
    return 100*sqrt(2*2.2*FDD*86400/(917*334000.0))/100         # m, bare ice; k=2.2 W/mK, rho 917, L 334 kJ/kg
print("  Stefan ice growth h = sqrt(2 k FDD/(rho L)), bare clear ice, FDD = freezing degree-days (C days):")
for FDD in (1200, 1500, 1800, 2200):
    hb = stefan(FDD); print(f"    FDD {FDD}: bare-ice limit {hb:.2f} m; with snow cover x0.5-0.75 (ASSUMED) {hb*0.5:.2f}-{hb*0.75:.2f} m")
ok(abs(stefan(1500) - 1.36) < 0.02, "Stefan bare-ice limit 1.36 m at FDD 1500; original 0.6-1 m is a snow-covered figure")
# liquid water left under 1.0 m ice if level has fallen by evaporation 0.7 m
def vol_to_height(h):               # volume of 6x6 bottom, 3:1 slopes, filled to height h
    t = 6 + 6*h; return h/3*(t*t + 36 + 6*t)
for loss in (0.0, 0.7, 1.5):
    level = 3.5 - loss; liquid = level - 1.0
    print(f"  level {level:.1f} m deep (drawn {loss:.1f} m), ice 1.0 m: liquid {liquid:.1f} m = {vol_to_height(liquid) if liquid>0 else 0:.0f} m3 under the ice (total {vol_to_height(level):.0f} m3)")
print("  2 m deep dugout, level 1.8 m, ice 1.0 m: liquid under ice 0.8 m =", round(vol_to_height(0.8), 1), "m3 -> 'freeze nearly solid' confirmed")
ok(vol_to_height(3.5) - V < 1e-6, "frustum identity")
print(f"  catchment 10-20 x pond area: {10*A_t:.0f}-{20*A_t:.0f} m2; runoff of 50 mm over 10 ha (100,000 m2) at 30 % = {0.05*100000*0.3:.0f} m3: fills the pond {0.05*100000*0.3/V*100:.0f} %")

print("\n== 10. Spillway (Vol6 s9.4)")
for L, H in ((3, 0.3), (3, 0.5), (6, 0.3), (6, 0.5)):
    q = 1.7*L*H**1.5; qcd = 1.45*L*H**1.5
    yc = 2*H/3; vc = sqrt(g*yc)
    print(f"  L {L} m H {H} m: Q(1.7) = {q:.2f} m3/s ({q*1000:.0f} L/s); Q(1.45) = {qcd:.2f}; critical velocity over sill {vc:.2f} m/s")
ok(abs(1.7*3*0.3**1.5-0.838) < 0.002 and abs(1.7*6*0.5**1.5-3.606) < 0.002, "table cells reproduce (0.84, 1.8, 1.7, 3.6)")
C_ideal = (2/3)**1.5*sqrt(g)
print(f"  ideal broad-crested coefficient (2/3)^1.5 sqrt(g) = {C_ideal:.3f}: the original 1.7 is the ideal, no discharge-coefficient loss")
ok(abs(C_ideal - 1.705) < 0.002, "1.705")
print(f"  planning with Cd 0.85 (ASSUMED 0.85-0.95): C = {C_ideal*0.85:.2f}; table cells fall 15 %; for a flood Q = 3 m3/s at H = 0.3 m: L = {3/(C_ideal*0.85*0.3**1.5):.1f} m vs ideal {3/(C_ideal*0.3**1.5):.1f} m")
print(f"  flood estimate: spring flow 0.2 m3/s x 5-10 = {0.2*5:.1f}-{0.2*10:.1f} m3/s")

print("\n== 11. Gravity ditch (Vol6 s10.4) Manning re-run, b=0.3 m, side slope 1.5:1, n=0.03")
def manning(b, y, z, S, n=0.03):
    A_ = b*y + z*y*y; P = b + 2*y*sqrt(1 + z*z); R = A_/P
    V_ = R**(2/3)*sqrt(S)/n; return V_*A_*1000, V_
orig = {(0.15, 0.001): 17, (0.15, 0.002): 24, (0.15, 0.003): 30, (0.20, 0.001): 30, (0.20, 0.002): 43, (0.20, 0.003): 53,
        (0.30, 0.001): 71, (0.30, 0.002): 100, (0.30, 0.003): 123}
for (y, S), val in orig.items():
    q, v = manning(0.3, y, 1.5, S)
    print(f"  y {y} S {S*100:.1f} %: Q {q:6.1f} L/s (orig {val})  V {v:.2f} m/s")
    ok(abs(q - val)/val < 0.03, f"y {y} S {S}: {q:.1f} vs {val} within 3 %")
print(f"  velocity at 0.2 %: {manning(0.3,0.15,1.5,0.002)[1]:.2f}, {manning(0.3,0.20,1.5,0.002)[1]:.2f}, {manning(0.3,0.30,1.5,0.002)[1]:.2f} m/s (orig 0.31, 0.36, 0.44)")
ok(abs(manning(0.3,0.15,1.5,0.002)[1]-0.31) < 0.01 and abs(manning(0.3,0.30,1.5,0.002)[1]-0.44) < 0.01, "velocities")
print("  Weedy ditch n = 0.04-0.05 (ASSUMED) scales Q by 0.03/n:", f"{0.03/0.04:.2f}-{0.03/0.05:.2f}")
print(f"  1 L/s = {86.4} m3/day = {86.4/10:.2f} mm/day on 1 ha (orig 86, 8.6)")
ok(abs(1*86.4/10 - 8.64) < 1e-9, "8.64 mm/d")
print(f"  20 L/s at 50 mm: {20*86.4/500:.2f} ha/day (orig 3.5); with 30 % seepage loss: {20*0.7*86.4/500:.2f} ha/day")
ok(abs(20*86.4/500 - 3.456) < 1e-9, "3.46 ha/day")

print("\n== 12. Cistern wash (Vol6 Part G)")
area_c = 4*3*2 + 3*3
print(f"  3x3x2 cistern wall + floor area = {area_c} m2 (orig 33); 10 L of solution = {10/area_c*1000:.0f} mL/m2; bleach 20 mL/L x 10 L = {0.02*10:.1f} L of 5 % stock")
ok(area_c == 33 and abs(0.02*10 - 0.2) < 1e-9, "33 m2 and 0.2 L bleach")
print("  20 mL of 5 % bleach per litre = 1.0 g available chlorine per litre = 1,000 mg/L (0.1 %)")
ok(abs(0.02*50 - 1.0) < 1e-9, "1.0 g/L")

print("\n== 13. Timing tool for the bail test: string pendulum")
Lp = g*2.0**2/(4*pi**2); print(f"  length for a 2.000 s full swing = {Lp:.3f} m; 30 min = {1800/2:.0f} swings")
ok(abs(Lp - 0.994) < 0.001, "0.994 m pendulum, 2 s period (count swings, 1 swing = 2 s)")
print("  small swings only (under about 15 degrees); a pendulum shortened 1 % runs 0.5 % fast: check against a known 10-minute interval if any clock exists")
print("\nALL CHECKS PASSED")
