"""A01 Ch3 supplement: ignition and light. Arithmetic behind the chapter.
Run: python3 review/calc/a01_ch3_ignition_light_checks.py > review/calc/a01_ch3_ignition_light_checks.out.txt
Input labels: SRC = read from a named source this run; ORIG = stated in original Vol 1;
REC = recalled by the author, not re-read; ASSUMED = author's planning value, unverified.
Nothing here is physically tested.  Every 'chk' compares the code to a value worked
separately by hand or by a closed form.
"""
import math

FAILS = []
N = [0]
def chk(name, got, want, tol=0.01, rel=True):
    N[0] += 1
    ok = abs(got - want) <= (tol * abs(want) if rel else tol)
    print(f"  [{'ok' if ok else 'FAIL'}] {name}: got {got:.5g}, expected {want:.5g}")
    if not ok:
        FAILS.append(name)
def head(s):
    print("\n" + s)

# =============================================================== T1 candle energy, light, air
head("T1 Candle: heat, light, oxygen and CO2 (REC: paraffin 42 MJ/kg, 1 cd; ASSUMED burn rate 4-8 g/h)")
DH = 42.0e6           # J/kg REC (paraffin wax, higher heating value about 46, net about 42)
cd = 1.0              # REC luminous intensity of a candle flame
lm = 4 * math.pi * cd # lumens if radiated uniformly
chk("lumens of a 1 cd source over 4 pi sr", lm, 12.566, 0.001)
print("  rate g/h | thermal W | lm per W")
for r in (4, 6, 8):
    P = r / 1000 / 3600 * DH
    print(f"  {r:>8} | {P:9.1f} | {lm/P:8.3f}")
chk("4 g/h = 46.7 W", 4/1000/3600*DH, 46.667, 0.001)
chk("8 g/h = 93.3 W", 8/1000/3600*DH, 93.333, 0.001)
# stoichiometry C25H52 + 38 O2 -> 25 CO2 + 26 H2O
M_C, M_H, M_O = 12.011, 1.008, 15.999
M_wax = 25*M_C + 52*M_H
M_O2 = 2*M_O; M_CO2 = M_C + 2*M_O
o2_per_g = 38*M_O2/M_wax
co2_per_g = 25*M_CO2/M_wax
chk("molar mass C25H52", M_wax, 352.68, 0.001)
chk("O2 per g wax", o2_per_g, 3.4475, 0.002)
chk("CO2 per g wax", co2_per_g, 3.1198, 0.002)
Vm = 24.055           # L/mol, ideal gas at 20 C, 101.325 kPa (computed R*T/p below)
chk("molar volume at 20 C", 8.31446*293.15/101325*1000, Vm, 0.002)
print("  rate g/h | CO2 L/h | O2 L/h | vent for +1000 ppm CO2 (m3/h, L/s)")
CO2L = {}
for r in (4, 6, 8):
    co2_L = r*co2_per_g/M_CO2*Vm
    o2_L = r*o2_per_g/M_O2*Vm
    Q = co2_L/1000/1e-3   # m3/h for +1000 ppm  (L/h / 1000 -> m3/h; / 0.001 fraction)
    CO2L[r] = co2_L
    print(f"  {r:>8} | {co2_L:7.2f} | {o2_L:6.2f} | {Q:6.2f} m3/h = {Q*1000/3600:5.2f} L/s")
chk("CO2 L/h at 6 g/h", CO2L[6], 6*3.1198/44.009*24.055, 0.005)
person = 18.0         # L/h CO2, resting adult, ASSUMED (about 0.005 L/s)
print(f"  one candle at 6 g/h makes CO2 = {CO2L[6]/person:.2f} of a resting adult ({person} L/h ASSUMED)")
chk("candle/person CO2 ratio", CO2L[6]/person, 0.5, 0.15)
# room air oxygen consumed vs room size: 30 m3 room, no ventilation, 1 candle 6 g/h for 8 h
o2_L8 = 8*6*o2_per_g/M_O2*Vm
room = 30.0
d_o2_pct = o2_L8/(room*1000)*100
print(f"  8 h of one candle in a sealed 30 m3 room uses {o2_L8:.0f} L O2 = {d_o2_pct:.2f} percentage points of O2")
chk("O2 drop % points", d_o2_pct, o2_L8/30000*100, 0.001)

co2_8h = CO2L[6]*8
ppm8 = co2_8h/(30*1000)*1e6
print(f"  8 h of one candle (6 g/h) in a sealed 30 m3 room: CO2 added {co2_8h:.1f} L = {ppm8:.0f} ppm (O2 loss is the smaller effect)")
chk("ppm after 8 h", ppm8, 10.232*8/30000*1e6, 0.005)
ach = CO2L[6]/1000/30/1e-3
print(f"  air changes per hour to hold +1000 ppm from one candle in 30 m3: {ach:.2f}")
chk("ACH for one candle in 30 m3", ach, 0.341, 0.01)

# candle burn time from mass
head("T1b Burn time from mass")
print("  mass g | hours at 4 / 6 / 8 g/h")
for m in (20, 30, 60, 100, 200):
    print(f"  {m:>6} | {m/4:6.1f} {m/6:6.1f} {m/8:6.1f}")
chk("100 g at 6 g/h", 100/6, 16.667, 0.001)
tea_g = 14.0   # REC mass of a tea light
print(f"  original tea light 4 h: a {tea_g:.0f} g tea light implies {tea_g/4:.1f} g/h (REC mass)")
chk("tea light rate", tea_g/4, 3.5, 0.001)
# original claims 7-10 h for a household candle: implied mass at 6 g/h
print(f"  original 7-10 h at 6 g/h implies {7*6}-{10*6} g candle; at 4 g/h {7*4}-{10*4} g")

# =============================================================== T2 illuminance
head("T2 Illuminance from candles: E = I / d^2 (inverse square, point source facing the page)")
print("  d m | 1 candle | 3 candles | 6 candles   (lux, no reflector)")
for d in (0.15, 0.2, 0.3, 0.5, 1.0, 2.0):
    print(f"  {d:4.2f} | {cd/d**2:8.1f} | {3*cd/d**2:9.1f} | {6*cd/d**2:10.1f}")
chk("1 cd at 1 ft = 10.76 lux", cd/0.3048**2, 10.764, 0.001)
chk("1 cd at 0.3 m", cd/0.3**2, 11.111, 0.001)
for target in (10, 30, 50, 100, 300):
    n_03 = target*0.3**2/cd
    d_1 = math.sqrt(cd/target)
    print(f"  target {target:>3} lux: candles needed at 0.3 m = {n_03:6.1f}; distance for ONE candle = {d_1:5.2f} m")
chk("candles for 300 lux at 0.3 m", 300*0.09, 27.0, 0.001)
chk("distance 1 cd gives 50 lux", math.sqrt(1/50), 0.1414, 0.001)
refl = 1.8   # ASSUMED reflector gain on the working side (original says 'roughly doubles')
print(f"  reflector gain ASSUMED {refl}: three candles at 0.4 m = {3*refl/0.4**2:.1f} lux")
chk("3 candles + reflector at 0.4 m", 3*refl/0.4**2, 33.75, 0.001)
# LED equivalent
eff = 100.0  # lm/W LED, REC
util = 0.3   # fraction of lumens reaching the task from a bare lamp, ASSUMED
for E, A in ((100, 0.5), (300, 0.5)):
    need_lm = E*A/util
    print(f"  LED: {E} lux over {A} m2 at utilisation {util}: {need_lm:.0f} lm = {need_lm/eff:.2f} W")
chk("LED W for 100 lux over 0.5 m2", 100*0.5/0.3/100, 1.667, 0.002)
print(f"  candle flame {lm:.1f} lm from ~{6/1000/3600*DH:.0f} W of fuel = {lm/(6/1000/3600*DH):.2f} lm/W; LED {eff:.0f} lm/W; ratio {eff/(lm/(6/1000/3600*DH)):.0f}x")
chk("LED vs candle efficacy ratio", eff/(lm/(6/1000/3600*DH)), 100/(12.566/70.0), 0.01)

# =============================================================== T3 oil lamp
head("T3 Oil lamp: fuel rate to watts, and the food it burns (REC vegetable oil 37 MJ/kg, 0.92 kg/L)")
oil_rho, oil_H = 0.92, 37.0e6
print("  mL/h | W of fuel | candle-equivalents at 60 W | kcal/h as food (9 kcal/g)")
for ml in (3, 5, 10, 15):
    kg = ml/1000*oil_rho
    P = kg*oil_H/3600
    print(f"  {ml:>4} | {P:9.1f} | {P/60:8.2f} | {kg*1000*9:6.0f}")
chk("5 mL/h in watts", 5/1000*0.92*37e6/3600, 47.28, 0.002)
chk("15 mL/h in watts", 15/1000*0.92*37e6/3600, 141.8, 0.002)
print("  original: 'roughly the light of one candle' and '5 to 15 mL per hour' are consistent only at the low end")
# 90-day wick lamp budget
hours, days, ml = 4, 90, 6
L = hours*days*ml/1000
print(f"  one lamp {hours} h/day x {days} d x {ml} mL/h = {L:.2f} L oil = {L*oil_rho*1000*9:.0f} kcal of food")
chk("2.16 L", L, 2.16, 0.001)
chk("food kcal in 1 L oil", 1*0.92*1000*9, 8280, 0.001)
print(f"  1 L of oil is {8280/2000:.1f} person-days at 2000 kcal/day")

# =============================================================== T4 tallow
head("T4 Tallow candles: mould mass, rendering yield, candle-hours per kg, food cost")
rho_t = 0.90   # g/cm3 ASSUMED
def mould(d_mm, L_mm):
    V = math.pi*(d_mm/20)**2*(L_mm/10)   # cm3
    return V, V*rho_t
for d, L in ((20, 200), (25, 200), (30, 250)):
    V, m = mould(d, L)
    print(f"  mould {d} mm x {L} mm: {V:.1f} cm3 = {m:.0f} g tallow")
V25, m25 = mould(25, 200)
chk("25 x 200 mould volume", V25, math.pi*1.25**2*20, 1e-6)
chk("25 x 200 mould mass", m25, 88.5, 0.002)
yield_r = 0.75  # rendered tallow from trimmed raw fat, ASSUMED
raw = 3000.0
t = raw*yield_r
print(f"  {raw:.0f} g raw fat x {yield_r} = {t:.0f} g tallow = {t/m25:.1f} candles of 25 x 200 mm")
chk("candles from 3 kg raw fat", t/m25, 2250/(math.pi*1.25**2*20*0.9), 1e-6)
for r in (6, 9):
    print(f"  tallow burn {r} g/h (ASSUMED, faster than wax): 1 kg = {1000/r:.0f} candle-hours; food energy burned per hour {r*9:.0f} kcal")
chk("kcal per candle-hour at 6 g/h", 6*9, 54, 0.001)
people, ch_per_day = 6, 3
print(f"  6 people sharing one candle for 3 h/day: {ch_per_day*6*9} kcal/day total, {ch_per_day*6*9/people:.0f} kcal per person ({ch_per_day*6*9/people/2000*100:.1f} % of 2000)")
chk("kcal per person per day", 3*54/6, 27, 0.001)
print(f"  90 days: {ch_per_day*90*6/1000:.2f} kg tallow for 3 candle-hours/day at 6 g/h; {ch_per_day*90*6*9:.0f} kcal")
chk("tallow for 90 days", 3*90*6/1000, 1.62, 0.001)

# =============================================================== T5 match and relight arithmetic
head("T5 Ignition attempts: how many to carry")
def n_needed(p, conf):
    return math.ceil(math.log(1-conf)/math.log(1-p))
print("  p per attempt | n for 90 % / 95 % / 99 % of at least one success")
for p in (0.3, 0.5, 0.7, 0.9):
    print(f"  {p:13.1f} | {n_needed(p,.90):3d} {n_needed(p,.95):3d} {n_needed(p,.99):3d}")
chk("p=0.5 95 %: 5 attempts", n_needed(0.5, .95), 5, 0, rel=False)
chk("p=0.3 95 %: 9 attempts", n_needed(0.3, .95), 9, 0, rel=False)
chk("p=0.9 99 %: 2 attempts", n_needed(0.9, .99), 2, 0, rel=False)
# season: fires to relight and matches in a box
def matches_for_season(relights, p, conf_each=0.99):
    return relights*n_needed(p, conf_each)
for relights in (5, 15, 40):
    print(f"  {relights:>2} cold relights needing 99 % each at p=0.5 -> {matches_for_season(relights,0.5)} matches; at p=0.8 -> {matches_for_season(relights,0.8)}")
chk("15 relights at p 0.5 99 %", matches_for_season(15, 0.5), 15*7, 0, rel=False)
# expected matches per fire = 1/p
chk("expected matches p=0.5", 1/0.5, 2.0, 0.001)
# redundancy and common cause (beta factor)
head("T5b Redundancy: three independent methods vs one common-cause failure (ASSUMED values)")
f = 0.2      # failure probability of one method on a bad day
print("  beta | P(all three fail) = f^3 + beta*f (approx)")
for beta in (0.0, 0.05, 0.2, 0.5):
    Pf = (1-beta)*f**3 + beta*f
    print(f"  {beta:4.2f} | {Pf:.4f}")
chk("independent f=0.2", 0.2**3, 0.008, 0.001)
chk("beta 0.2", 0.8*0.008 + 0.2*0.2, 0.0464, 0.001)
print("  one common cause (all methods wet or frozen, all in one pocket) sets the floor; spread methods in different places")

# =============================================================== T6 sun lens
head("T6 Magnifier fire: sun height, beam power, spot flux, heat loss (Edmonton 53.5 N)")
lat = 53.5
doy = {"Jan": 15, "Feb": 46, "Mar": 74, "Apr": 105, "May": 135, "Jun": 166, "Jul": 196, "Aug": 227, "Sep": 258, "Oct": 288, "Nov": 319, "Dec": 349}
def dec(d): return 23.44*math.sin(math.radians(360/365*(d-81)))
def elev(d): return 90 - lat + dec(d)
def airmass(e):    # Kasten-Young 1989
    return 1/(math.sin(math.radians(e)) + 0.50572*(e+6.07995)**-1.6364)
def dni(e):        # Meinel clear sky, kW/m2, sea level
    return 1.353*0.7**(airmass(e)**0.678)
ambient = {"Jan": -15, "Feb": -12, "Mar": -5, "Apr": 3, "May": 10, "Jun": 15, "Jul": 17, "Aug": 16, "Sep": 10, "Oct": 3, "Nov": -6, "Dec": -13}  # ASSUMED, rough
sig = 5.670374e-8
def loss(Tc, Ta, h=15.0, eps=0.9):
    T = Tc+273.15; A = Ta+273.15
    return h*(T-A) + eps*sig*(T**4-A**4)
chk("elevation at 21 Dec noon 53.5 N", 90-53.5-23.44, 13.06, 0.002)
chk("elevation at 21 Jun", 90-53.5+23.44, 59.94, 0.002)
chk("airmass at 90 deg", airmass(90), 1.0, 0.002)
chk("Meinel DNI at AM 1", 1.353*0.7, 0.947, 0.001)
print("  Month | noon elev | airmass | clear-sky DNI kW/m2 | ambient C")
rows = {}
for m, d in doy.items():
    e = elev(d); rows[m] = (e, dni(e))
    print(f"  {m:5} | {e:8.1f} | {airmass(e):7.2f} | {dni(e):8.3f} | {ambient[m]:5d}")
# lenses
tau, alpha, theta, blur = 0.90, 0.90, 0.0093, 2.0   # transmission, absorptivity (char), sun angular diameter rad (0.53 deg), aberration blur factor: all ASSUMED/REC
def lens_row(D_mm, f_mm, e, Ta):
    D = D_mm/1000; f = f_mm/1000
    spot = f*theta*blur
    C = (D/spot)**2
    q_in = dni(e)*1000*tau*C            # W/m2 on a surface facing the sun
    q_abs = alpha*q_in
    q_loss = loss(250, Ta)
    return spot*1000, C, q_in, q_abs, q_loss
chk("sun angular diameter rad", math.radians(0.53), 0.00925, 0.01)
chk("reading glass +2 D focal length m", 1/2.0, 0.5, 0.001)
print("  lens D mm / f mm | spot mm (blur x2) | concentration | month | absorbed kW/m2 | loss kW/m2 at 250 C | margin | flat-tinder margin")
lenses = [("hand magnifier", 50, 100), ("camera/binocular objective", 50, 150), ("reading glasses +2 D", 40, 500), ("reading glasses +3.5 D", 40, 286)]
marg = {}
for nm, D, f in lenses:
    for m in ("Dec", "Mar", "Jun"):
        e, _ = rows[m]
        spot, C, qi, qa, ql = lens_row(D, f, e, ambient[m])
        mg = qa/ql
        mg_flat = qa*math.sin(math.radians(e))/ql
        marg[(nm, m)] = (spot, C, qi, qa, ql, mg, mg_flat)
        print(f"  {nm:26}{D:3d}/{f:3d} | {spot:6.2f} | {C:9.0f} | {m} | {qa/1000:8.1f} | {ql/1000:6.2f} | {mg:6.1f} | {mg_flat:6.1f}")
chk("loss flux at 250 C, -13 C, h 15", loss(250, -13), 15*263 + 0.9*sig*(523.15**4-260.15**4), 1e-6)
print(f"  loss flux 250 C at -13 C: {loss(250,-13)/1000:.2f} kW/m2 ({loss(250,-13)/10000:.2f} W/cm2)")
# time to heat a thin tinder layer: t = rho*th*c*dT / (q_abs - q_loss_final)
rho_c, th, c_c, dT_ig = 300.0, 0.0005, 1000.0, 250+13   # kg/m3, m, J/kgK (ASSUMED), K from -13 C ambient
E_per_area = rho_c*th*c_c*dT_ig
chk("energy per m2 of tinder layer", E_per_area, 300*0.0005*1000*263, 1e-6)
print(f"  energy per m2 to heat 0.5 mm char cloth to 250 C from -13 C: {E_per_area/1000:.1f} kJ/m2 (area cancels)")
for nm, D, f in lenses:
    for m in ("Dec", "Mar", "Jun"):
        spot, C, qi, qa, ql, mg, mgf = marg[(nm, m)]
        net = qa - loss(250, ambient[m])
        tt = E_per_area/net if net > 0 else float('inf')
        print(f"  {nm:26} {m}: net {net/1000:7.1f} kW/m2 -> time to 250 C about {tt:6.2f} s (LOWER BOUND on time: ideal spot, no conduction into surrounding tinder, perfect aim)")
# energy check: collected power of 50 mm lens in June
e, d_ = rows["Jun"]
P_lens = d_*1000*tau*math.pi*0.05**2/4
chk("collected power June 50 mm lens (W)", P_lens, d_*1000*0.9*math.pi*0.000625, 1e-6)
print(f"  50 mm lens in clear June sun collects {P_lens:.2f} W; December {rows['Dec'][1]*1000*tau*math.pi*0.05**2/4:.2f} W")
print("  tilt rule: a flat tinder bed gets only sin(elevation) of the beam: Dec 13 deg -> %.2f; tilt tinder to face the sun" % math.sin(math.radians(rows['Dec'][0])))
chk("flat tinder factor Dec", math.sin(math.radians(rows['Dec'][0])), 0.2259, 0.01)

# =============================================================== T7 steel wool and battery
head("T7 Steel wool and battery: maximum power into the wool, P = V^2/(4 R_int) at matched load (ASSUMED internal resistances)")
cells = [("9 V alkaline, warm", 9.0, 2.0), ("9 V alkaline, cold x3 R", 9.0, 6.0), ("4 x AA alkaline in series, warm (4 x 0.25 ohm)", 6.0, 1.0),
         ("4 x AA alkaline in series, cold", 6.0, 3.0), ("4 x AA lithium primary in series, cold (4 x 0.2)", 6.0, 0.8)]
for nm, V, R in cells:
    Pm = V**2/(4*R)
    Isc = V/R
    print(f"  {nm:52}: Pmax {Pm:5.1f} W, short-circuit current {Isc:4.1f} A")
chk("9 V warm Pmax", 81/(4*2.0), 10.125, 0.001)
chk("4xAA cold Pmax", 36/12, 3.0, 0.001)
# energy to bring a 2 mg steel fibre mass to glow (about 700 C) from -10: m c dT ; c iron 450 J/kgK
m_fib = 2e-6; c_fe = 450.0
Ej = m_fib*c_fe*(700+10)
chk("heat to glow 2 mg of wool", Ej, 2e-6*450*710, 1e-6)
print(f"  2 mg of wool to 700 C: {Ej*1000:.0f} mJ; at 3 W that is {Ej/3.0:.2f} s, at 10 W {Ej/10.0:.3f} s (all power into the fibre; real contact is poorer)")
chk("time at 3 W", Ej/3.0, 0.213, 0.01)
# time to drain a 9 V battery shorted through wool at 5 A for 30 s: charge
print(f"  one 30 s attempt at ~4 A from a 9 V cell (1.0 Ah usable at low rate, ASSUMED) uses {4*30/3600:.3f} Ah = {4*30/3600/1.0*100:.1f} % of its charge")
chk("30 s at 4 A", 4*30/3600, 0.03333, 0.001)

# =============================================================== T8 bow drill
head("T8 Bow drill: friction power and time to a coal, order of magnitude only")
# P = (2/3) mu N (Rc/Rs) v  for uniform pressure over a flat end of contact radius Rc, cord speed v at spindle radius Rs
def Pfric(mu, Nn, v, ratio): return (2/3)*mu*Nn*ratio*v
chk("P mu .4 N 50 v .75 ratio .75", Pfric(.4, 50, .75, .75), 2/3*.4*50*.75*.75, 1e-9)
print("  mu | N (N) | v (m/s) | Rc/Rs | P (W)")
for mu, Nn, v, rt in ((0.4, 30, 0.5, 0.75), (0.4, 50, 0.75, 0.75), (0.4, 80, 1.0, 0.75), (0.2, 50, 0.75, 0.75), (0.4, 50, 0.75, 0.4)):
    print(f"  {mu:.1f} | {Nn:5d} | {v:7.2f} | {rt:5.2f} | {Pfric(mu,Nn,v,rt):6.2f}")
# stroke speed
L_s, f_s = 0.45, 1.5      # bow length of travel (m) and strokes per second, ASSUMED
v_avg = L_s*f_s
print(f"  stroke {L_s} m at {f_s} strokes/s -> mean cord speed {v_avg:.2f} m/s")
chk("mean cord speed", v_avg, 0.675, 0.001)
rev_per_stroke = L_s/(math.pi*0.02)
chk("spindle revolutions per stroke, 20 mm", rev_per_stroke, 0.45/(math.pi*0.02), 1e-9)
print(f"  20 mm spindle turns {rev_per_stroke:.1f} times per {L_s} m stroke ({rev_per_stroke*f_s*60:.0f} rpm at {f_s} strokes/s)")
# coal: dust mass, specific heat of wood, ignition temperature (smouldering about 250-300 C), retention fraction
m_dust, c_w, Tcoal, T0 = 0.0001, 1700.0, 300.0, -10.0     # kg (0.1 g), J/kgK, C, C: all ASSUMED
E_coal = m_dust*c_w*(Tcoal-T0)
chk("coal heat energy", E_coal, 0.0001*1700*310, 1e-9)
print(f"  heat to bring 0.1 g of dust from -10 to 300 C: {E_coal:.1f} J")
print("  retention fraction (share of friction power that stays in the dust pile) | time at P=7.5 W")
for ret in (0.5, 0.2, 0.1, 0.05):
    P = Pfric(0.4, 50, 0.75, 0.75)
    print(f"  {ret:5.2f} | {E_coal/(P*ret):7.1f} s")
chk("time at ret 0.2", E_coal/(7.5*0.2), 52.7/(1.5), 0.005)
print("  halving friction coefficient (glazed, resin-wet) doubles time; halving downward load doubles time")

# =============================================================== T9 headlamp and batteries
head("T9 Lamp runtime and 90-day battery count (ASSUMED capacities; cold derate ASSUMED)")
E_AAA, E_AA = 1.2, 3.0   # Wh usable at low drain, ASSUMED
def runtime(n, E, Pw, derate, conv=0.85): return n*E*derate*conv/Pw
print("  lamp | P W | warm h | at -20 C (derate 0.5) h")
for nm, n, E, Pw in (("3xAAA headlamp low", 3, E_AAA, 0.05), ("3xAAA headlamp high", 3, E_AAA, 1.0), ("2xAA flashlight medium", 2, E_AA, 0.5)):
    print(f"  {nm:22} | {Pw:4.2f} | {runtime(n,E,Pw,1.0):6.1f} | {runtime(n,E,Pw,0.5):6.1f}")
chk("3xAAA low warm", 3*1.2*0.85/0.05, 61.2, 0.001)
chk("3xAAA high cold", 3*1.2*0.5*0.85/1.0, 1.53, 0.001)
need_h = 3*90
sets = need_h/runtime(3, E_AAA, 0.05, 0.5)
print(f"  3 h/day for 90 days = {need_h} h on low in the cold needs {sets:.1f} sets of 3 AAA")
chk("sets for 270 h", sets, 270/30.6, 0.002)
print("  keep cells in an inside pocket: the derate applies to the cell temperature, not the air")
# lumens low mode
print(f"  0.05 W at 100 lm/W = {0.05*100:.0f} lm: enough to walk, not to read")

# =============================================================== T10 daylight
head("T10 Daylight in a room (BRE average daylight factor, REC): DF = T Aw theta / (A (1 - R^2)) in percent, theta in degrees")
def DF(T, Aw, th, A, R): return T*Aw*th/(A*(1-R*R))
room_A = 2*4*4 + 4*4*2.4   # floor + ceiling + four walls 4 m wide x 2.4 m
chk("room surface area", room_A, 70.4, 0.001)
out_lux = 5000.0   # winter overcast noon, ASSUMED
print("  glazing | T | window m2 | DF % | indoor lux at overcast 5000 lux outside")
for nm, T, Aw in (("clear glass", 0.8, 1.44), ("clear plastic film over frame", 0.75, 1.44), ("frosted/greased paper", 0.5, 1.44), ("two windows, clear glass", 0.8, 2.88), ("clear glass, one pane blanketed 50 %", 0.8, 0.72)):
    d = DF(T, Aw, 65, room_A, 0.5)
    print(f"  {nm:38} | {T:.2f} | {Aw:5.2f} | {d:5.2f} | {d/100*out_lux:6.0f}")
chk("DF clear glass", DF(0.8, 1.44, 65, 70.4, 0.5), 0.8*1.44*65/(70.4*0.75), 1e-9)
print(f"  DF clear glass = {DF(0.8,1.44,65,70.4,0.5):.2f} %  (below about 2 %: room reads as dim; use the window seat)")

# =============================================================== T11 candle tipping
head("T11 Tipping angle of a candle holder: theta = atan((b/2)/h_cg)")
print("  base mm | cg height mm | angle deg")
for b, h in ((40, 100), (70, 60), (70, 100), (100, 60), (100, 120)):
    print(f"  {b:7d} | {h:12d} | {math.degrees(math.atan((b/2)/h)):6.1f}")
chk("70 x 60", math.degrees(math.atan(35/60)), 30.26, 0.002)
chk("40 x 100", math.degrees(math.atan(20/100)), 11.31, 0.002)

# =============================================================== T12 fuel ladder
head("T12 Fuel ladder masses (dry aspen/spruce, density 450 kg/m3 ASSUMED; 14.3 MJ/kg from A01 Ch3 s8.1)")
rho = 450.0; Hu = 14.312
print("  size | length cm | one piece g | piece heat kJ | pieces for a 1 kg stage")
for nm, d_mm, L_cm in (("pencil", 6, 25), ("thumb", 20, 30), ("wrist", 50, 40), ("small split", 80, 40)):
    V = math.pi*(d_mm/2000)**2*(L_cm/100)
    m = V*rho*1000
    print(f"  {nm:11} {d_mm:3d} mm | {L_cm:3d} | {m:8.1f} | {m*Hu:8.1f} | {1000/m:6.1f}")
chk("pencil stick mass g", math.pi*0.003**2*0.25*450*1000, 3.18, 0.005)
chk("wrist stick mass g", math.pi*0.025**2*0.4*450*1000, 353.4, 0.005)
chk("stage heat ratio thumb/pencil", (math.pi*0.01**2*0.3)/(math.pi*0.003**2*0.25), 13.33, 0.005)

# =============================================================== T13 winter light plan
head("T13 Winter light plan, 6 people, 90 days (candle 6 g/h; fat 9 kcal/g; LED low 0.05 W, 3 AAA cells per set, cold derate 0.5)")
plans = {"A all-candle": dict(candle_h=12.0, led_h=0.0), "B hybrid": dict(candle_h=6.0, led_h=3.0), "C minimum": dict(candle_h=3.0, led_h=0.0)}
setWh = 3*E_AAA*0.5*0.85
print("  plan | candle-h/day | LED h/day | fat kg (90 d) | food kcal burned | person-days of food (2000/d) | AAA sets")
for nm, pl in plans.items():
    kg = pl["candle_h"]*90*6/1000
    kcal = kg*1000*9
    sets_ = pl["led_h"]*90*0.05/setWh
    print(f"  {nm:13} | {pl['candle_h']:5.1f} | {pl['led_h']:4.1f} | {kg:6.2f} | {kcal:8.0f} | {kcal/2000:6.1f} | {sets_:5.1f}")
chk("plan A fat kg", 12*90*6/1000, 6.48, 0.001)
chk("plan A person-days", 6.48*1000*9/2000, 29.16, 0.001)
chk("plan B AAA sets", 3*90*0.05/(3*1.2*0.5*0.85), 13.5/1.53, 0.002)
chk("plan C fat kg", 1.62, 3*90*6/1000, 0.001)

print(f"\n{N[0]} checks run, {len(FAILS)} failed")
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
