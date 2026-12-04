"""A01 Ch4B supplement: first-aid panels -- cold injury, heat illness, splints, CPR metronome.
Run: python3 review/calc/a01_ch4b_cold_splint_panels_checks.py > review/calc/a01_ch4b_cold_splint_panels_checks.out.txt
Input labels: SRC = read (as a web excerpt) from a named source on 2026-12-04; ORIG = stated in original Vol 1;
REC = recalled by the author, not re-read; ASSUMED = author's planning value, unverified.
Nothing here is physically or clinically tested.  Each 'chk' compares the code to a value worked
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


CW = 4.186      # kJ/(kg K) water, textbook
C_HI = 3.47     # kJ/(kg K) body; widely used value (SRC: PMC10274559 excerpt says it was assumed, not measured)
C_LO = 2.98     # kJ/(kg K) body; SRC: PMC10274559 excerpt (range 2.44-3.39)
M = 70.0        # kg adult planning mass (ASSUMED)

# ============================================================ T1 whole-body heat content and rewarming rate
head("T1 Body heat storage and rewarming rate: dT/dt = (P_net)/(m c)  [c range SRC; m ASSUMED 70 kg]")
for c in (C_LO, C_HI):
    print(f"  c = {c} kJ/kg/K -> body heat capacity {M*c:.1f} kJ/K = {M*c/3.6:.1f} Wh/K")
chk("capacity at 3.47", M * C_HI, 242.9, 0.001)
chk("capacity at 2.98", M * C_LO, 208.6, 0.001)
print("  net heat gain W | rate degC/h (c=3.47) | rate degC/h (c=2.98) | hours to raise 3 K (3.47) | (2.98)")
for P in (10, 20, 40, 60, 80, 100):
    r_hi = P * 3.6 / (M * C_HI)
    r_lo = P * 3.6 / (M * C_LO)
    print(f"  {P:>6} | {r_hi:6.2f} | {r_lo:6.2f} | {3/r_hi:5.1f} | {3/r_lo:5.1f}")
chk("40 W -> degC/h at 3.47", 40 * 3.6 / (M * C_HI), 0.5929, 0.001)
chk("energy to raise 70 kg by 3 K at 3.47 (kJ)", M * C_HI * 3, 728.7, 0.001)
chk("same, in Wh", M * C_HI * 3 / 3.6, 202.4, 0.001)
# sensitivity of c: difference between the two constants
chk("percent difference of c values", (C_HI - C_LO) / C_HI * 100, 14.12, 0.01)
print("  Rate spread from the two constants is the same 16 percent (3.47/2.98 = %.3f)." % (C_HI / C_LO))
chk("ratio of the two constants", C_HI / C_LO, 1.1644, 0.001)

# ============================================================ T2 hot bottles
head("T2 Warm bottles: usable heat per litre and body temperature gained")
print("  fill degC | usable kJ per L down to skin 35 | bottles (1 L) per 1 degC of body (c=3.47)")
for Tf in (40, 45, 50, 55):
    q = CW * (Tf - 35)
    n = (M * C_HI) / q
    print(f"  {Tf:>7} | {q:8.1f} | {n:6.1f}")
chk("1 L at 45 degC down to 35 (kJ)", CW * 10, 41.86, 0.001)
chk("4 L at 45 degC -> body degC (c=3.47)", 4 * CW * 10 / (M * C_HI), 0.6893, 0.001)
chk("4 L at 45 degC -> body degC (c=2.98)", 4 * CW * 10 / (M * C_LO), 0.8026, 0.001)
# fuel to heat 4 L from 5 to 45
Qh = 4 * CW * (45 - 5)
print(f"  heat to bring 4 L from 5 to 45 degC: {Qh:.1f} kJ")
chk("heat 4 L 5->45 (kJ)", Qh, 669.8, 0.001)
HV = 15.0  # MJ/kg dry wood net, REC (see A01 fuel chapter)
for eff in (0.10, 0.15, 0.25):
    kg = Qh / 1000 / (HV * eff)
    print(f"  wood eff {eff:.2f}: {kg*1000:.0f} g dry wood")
chk("wood g at 15 percent", Qh / 1000 / (HV * 0.15) * 1000, 297.7, 0.001)
# power a 1 L bottle supplies while cooling from 45 toward 35 over 2 h if linear-ish
print("  bottle at 45 degC fully giving its usable heat over 2 h: %.1f W" % (CW * 10 * 1000 / 7200))
chk("bottle W over 2 h", CW * 10 * 1000 / 7200, 5.814, 0.001)

# ============================================================ T3 insulation needed to break even
head("T3 Insulation needed to hold a resting casualty in balance: R = A (Tskin - Ta)/P ; 1 clo = 0.155 m2K/W")
A = 1.8       # m2 body surface, adult (REC, DuBois ~1.8)
Ts = 33.0     # mean skin degC ASSUMED
CLO = 0.155
print("  Ta degC | P=60 W (hypothermic, ASSUMED) | P=80 W (resting) | P=120 W | R in clo")
for Ta in (10, 5, 0, -10, -20, -30):
    row = []
    for P in (60, 80, 120):
        R = A * (Ts - Ta) / P
        row.append(f"{R:5.2f} m2K/W = {R/CLO:5.1f} clo")
    print(f"  {Ta:>6} | " + " | ".join(row))
chk("R at -20 C, 80 W", A * 53 / 80, 1.1925, 0.001)
chk("clo at -20 C, 80 W", A * 53 / 80 / CLO, 7.69, 0.002)
chk("R at +5 C, 60 W", A * 28 / 60, 0.84, 0.001)
chk("clo at +5, 60 W", A * 28 / 60 / CLO, 5.419, 0.002)
# heat loss for a given clo
for clo in (3, 5, 8, 10):
    for Ta in (5, -20):
        L = A * (Ts - Ta) / (clo * CLO)
        print(f"  {clo:>2} clo, Ta {Ta:>3}: loss {L:6.1f} W")
chk("loss 5 clo, -20 C", A * 53 / (5 * CLO), 123.1, 0.002)
chk("loss 8 clo, +5 C", A * 28 / (8 * CLO), 40.6, 0.002)

# ============================================================ T4 immersion / cooling time
head("T4 Time to lose 3 K of mean body temperature vs net loss; 1-10-1 is SRC (csbc.ca excerpt) with caveat (coldwatersafety.org)")
print("  net loss W | min to lose 3 K (c=3.47) | (c=2.98)")
for L in (50, 100, 200, 400, 800):
    t_hi = M * C_HI * 3 * 1000 / L / 60
    t_lo = M * C_LO * 3 * 1000 / L / 60
    print(f"  {L:>8} | {t_hi:6.1f} | {t_lo:6.1f}")
chk("200 W -> minutes for 3 K, c=3.47", M * C_HI * 3 * 1000 / 200 / 60, 60.7, 0.002)
chk("800 W -> minutes for 3 K, c=2.98", M * C_LO * 3 * 1000 / 800 / 60, 13.04, 0.002)

# ============================================================ T5 frostbite bath
head("T5 Frostbite rapid-rewarm bath: heat absorbed by a thawing foot and bath temperature drop. SRC: WMS 37-39 degC, about 30 min")
m_part = 1.0                     # kg foot incl. ankle, ASSUMED (REC: foot about 1.5 percent of body mass)
c_t = 3.3                        # kJ/kg/K tissue ASSUMED
water_frac = 0.65                # ASSUMED
frozen_frac = 0.5                # fraction of tissue water frozen, ASSUMED
Lf = 334.0                       # kJ/kg latent heat of fusion of ice, textbook
T0, T1 = -5.0, 35.0
sens = m_part * c_t * (T1 - T0)
lat = m_part * water_frac * frozen_frac * Lf
Qf = sens + lat
print(f"  one foot: sensible {sens:.1f} kJ + latent {lat:.1f} kJ = {Qf:.1f} kJ")
chk("sensible kJ", sens, 132.0, 0.001)
chk("latent kJ", lat, 108.55, 0.001)
chk("foot total kJ", Qf, 240.55, 0.001)
print("  bath litres | drop for 1 foot (K) | drop for 2 feet (K) | drop for hand (0.45 kg) (K)")
Qh_ = 0.45 * c_t * (T1 - T0) + 0.45 * water_frac * frozen_frac * Lf
chk("hand total kJ", Qh_, 108.2, 0.002)
for V in (5, 10, 15, 20, 30):
    print(f"  {V:>8} | {Qf/(V*CW):5.1f} | {2*Qf/(V*CW):5.1f} | {Qh_/(V*CW):5.1f}")
chk("10 L, one foot, K drop", Qf / (10 * CW), 5.747, 0.002)
chk("20 L, two feet, K drop", 2 * Qf / (20 * CW), 5.747, 0.002)
# bucket losses: uninsulated pail, ASSUMED h = 10 W/m2K (still room air plus pail wall), area 0.25 m2 (side + open top), air 5 degC
h, Ab, Ta_ = 10.0, 0.25, 5.0
for Tb in (38.0, 34.0):
    print(f"  surface loss at bath {Tb} degC, room {Ta_} degC: {h*Ab*(Tb-Ta_):.1f} W")
Lb = h * Ab * (38 - Ta_)
chk("bucket loss at 38 degC", Lb, 82.5, 0.001)
tmin = 30
drop_surface = Lb * tmin * 60 / 1000 / (10 * CW)
print(f"  30 min of surface loss from 10 L: {Lb*tmin*60/1000:.0f} kJ -> {drop_surface:.1f} K")
chk("surface drop 10 L over 30 min", drop_surface, 3.543, 0.003)
tot = Qf / (10 * CW) + drop_surface
print(f"  10 L, one foot, 30 min: total drop without top-up {tot:.1f} K (38.5 -> {38.5-tot:.1f})")
# top-up water: add V_add at T_add to V bath at T_low to return to 38.5, overflow removed
def topup(V, T_low, T_add, T_goal=38.5):
    # mix (V - v_removed) at T_low with v_add at T_add; remove v first so total stays V
    # (V - x) T_low + x T_add = V T_goal
    return V * (T_goal - T_low) / (T_add - T_low)
x = topup(10, 33.0, 60.0)
print(f"  10 L bath at 33 degC topped to 38.5 with 60 degC water: remove then add {x:.2f} L")
chk("topup litres", x, 2.037, 0.003)
# check energy balance
chk("mix balance", ((10 - x) * 33.0 + x * 60.0) / 10, 38.5, 0.0001)
# fuel and time to heat 20 L from 5 to 40
Q20 = 20 * CW * 35
print(f"  heat 20 L 5->40 degC: {Q20:.0f} kJ; at 2 kW to the water: {Q20/2/60:.1f} min; wood at 15 percent: {Q20/1000/(HV*0.15)*1000:.0f} g")
chk("heat 20 L kJ", Q20, 2930.2, 0.001)
chk("minutes at 2 kW", Q20 / 2 / 60, 24.42, 0.002)
# scald safety: boiling water 100 degC needs cold to reach 38.5
frac_hot = (38.5 - 5) / (100 - 5)
print(f"  mixing 100 degC and 5 degC water to 38.5: hot fraction {frac_hot:.3f} -> {frac_hot*20:.1f} L hot in 20 L")
chk("hot fraction", frac_hot, 0.3526, 0.002)

# ============================================================ T6 frostbite check interval vs clock
head("T6 Check interval vs the original's frostbite clock (ORIG Vol01 Ch2 s1.3; interval rule tau <= t_low/2 ASSUMED)")
clock = [("-10 to -27", None, None), ("-28 to -39", 10, 30), ("-40 to -47", 5, 10), ("-48 to -54", 2, 5), ("-55 and colder", 0, 2)]
for name, lo, hi in clock:
    if lo is None:
        print(f"  WC {name}: low risk; glance every 30 min")
    elif lo == 0:
        print(f"  WC {name}: earliest under 2 min -> no safe check interval exists; cover every patch of skin or stay in")
    else:
        tau = lo / 2
        print(f"  WC {name}: earliest {lo} min -> check at least every {tau:g} min (or work in pairs facing each other); original says 15-30 min: {'NOT ENOUGH' if tau < 15 else 'ok'}")
chk("interval at WC -28..-39", 10 / 2, 5, 0.0001)
chk("interval at WC -40..-47", 5 / 2, 2.5, 0.0001)

# ============================================================ T7 heat stroke cooling
head("T7 Heat stroke cooling: energy and time from 41 to 38.5 degC. Rates SRC (naemsp.org excerpt): min 0.15, practical 0.22, ideal 0.35 degC/min")
dT = 41.0 - 38.5
for c in (C_LO, C_HI):
    Q = M * c * dT
    print(f"  c={c}: Q = {Q:.0f} kJ = {Q/3.6:.0f} Wh")
chk("Q at 3.47", M * C_HI * dT, 607.25, 0.001)
chk("Q at 2.98", M * C_LO * dT, 521.5, 0.001)
for r, lab in ((0.35, "ideal immersion"), (0.22, "practical immersion"), (0.15, "minimum acceptable")):
    print(f"  rate {r} degC/min ({lab}): {dT/r:5.1f} min; equivalent power {M*C_HI*r*1000/60:.0f} W (c=3.47)")
chk("minutes at 0.15", dT / 0.15, 16.67, 0.002)
chk("minutes at 0.22", dT / 0.22, 11.36, 0.002)
chk("minutes at 0.35", dT / 0.35, 7.143, 0.002)
chk("power at 0.22 degC/min", M * C_HI * 0.22 * 1000 / 60, 890.6, 0.002)
# soak-and-fan by evaporation: water needed
Lv = 2.43     # MJ/kg latent heat of evaporation of water at skin temp, REC
Met = 150.0   # W metabolic heat while cooling, ASSUMED (hot, agitated casualty)
for t in (30, 60):
    Qtot = M * C_HI * dT + Met * t * 60 / 1000
    mw = Qtot / 1000 / Lv
    print(f"  evaporative cooling over {t} min: heat to remove {Qtot:.0f} kJ -> {mw:.2f} kg water must EVAPORATE (not drip), mean removal {Qtot*1000/(t*60):.0f} W")
chk("water to evaporate, 30 min", (M * C_HI * dT + Met * 1800 / 1000) / 1000 / Lv, 0.3610, 0.003)
# immersion tub: temperature rise
V_tub = 150.0  # L ASSUMED to submerge torso
print(f"  tub of {V_tub:.0f} L absorbs 607 kJ: rise {M*C_HI*dT/(V_tub*CW):.2f} K (stays cold)")
chk("tub rise", M * C_HI * dT / (V_tub * CW), 0.9672, 0.003)
# ice melt equivalent
print(f"  ice to absorb 607 kJ (334 kJ/kg): {M*C_HI*dT/334:.2f} kg")
chk("ice kg", M * C_HI * dT / 334, 1.818, 0.003)

# ============================================================ T8 splint lengths by height
head("T8 Splint lengths by body height (Drillis-Contini style segment fractions of height H; REC, not re-read)")
frac = dict(shoulder=0.818, hip=0.530, knee=0.285, ankle=0.039, elbow=0.630, wrist_h=0.0, forearm=0.146, upper_arm=0.186, thigh=0.245, shank=0.246, foot=0.152)
print("  H (m) | forearm | upper arm | knee-to-ankle | thigh | outer leg splint (armpit ~0.72H to ankle) | inner leg (groin 0.47H to ankle)")
Hs = (1.0, 1.2, 1.5, 1.7, 1.85)
for H in Hs:
    fa = frac['forearm'] * H
    ua = frac['upper_arm'] * H
    sh = frac['shank'] * H
    th = frac['thigh'] * H
    outer = (0.72 - frac['ankle']) * H
    inner = (0.47 - frac['ankle']) * H
    print(f"  {H:5.2f} | {fa*100:5.1f} | {ua*100:5.1f} | {(frac['knee']-frac['ankle'])*H*100:5.1f} | {th*100:5.1f} | {outer*100:5.1f} | {inner*100:5.1f} cm")
chk("thigh 1.70 m (cm)", 0.245 * 1.7 * 100, 41.65, 0.001)
chk("outer splint 1.70 (cm)", (0.72 - 0.039) * 1.7 * 100, 115.8, 0.002)
chk("inner splint 1.70 (cm)", (0.47 - 0.039) * 1.7 * 100, 73.3, 0.002)
chk("knee-ankle 1.70 (cm)", (0.285 - 0.039) * 1.7 * 100, 41.8, 0.002)
chk("hip-to-knee fractions consistent (hip-knee vs thigh frac)", (0.530 - 0.285), 0.245, 0.001)

# ============================================================ T9 splint stiffness: flat vs trough, board
head("T9 Splint stiffness. Board load check and folded-trough second moment of area. E and strengths REC/ASSUMED")
# board: nominal 1x4: 19 x 89 mm, spruce E 9 GPa REC, bending strength 40 MPa REC (green/knots lower)
b, t = 0.089, 0.019
E = 9.0e9
sig_u = 40e6
L = 1.0
mass_leg = 15.0  # kg thigh+shank+foot supported ASSUMED
w = mass_leg * 9.81 / L   # N per m
Mmax = w * L ** 2 / 8
Z = b * t ** 2 / 6
I = b * t ** 3 / 12
sigma = Mmax / Z
defl = 5 * w * L ** 4 / (384 * E * I)
print(f"  board {b*1000:.0f}x{t*1000:.0f} mm, span {L} m, load {mass_leg} kg: M {Mmax:.2f} N m, Z {Z:.3e} m3, stress {sigma/1e6:.2f} MPa, margin to 40 MPa {sig_u/sigma:.1f}, deflection {defl*1000:.2f} mm")
chk("M", Mmax, 18.39, 0.002)
chk("Z", Z, 5.355e-6, 0.002)
chk("stress MPa", sigma / 1e6, 3.434, 0.003)
chk("I", I, 5.087e-8, 0.003)
chk("deflection mm", defl * 1000, 4.18, 0.01)

# flat card vs trough made from the same width: corrugated card t=3 mm, E=0.5 GPa ASSUMED
tc, Wc, Ec = 0.003, 0.14, 0.5e9
I_flat = Wc * tc ** 3 / 12
# trough: bottom 60 mm wide, two side walls 40 mm high each (total 60+40+40=140 mm)
bw, hw = 0.060, 0.040
# elements: bottom plate (bw x tc) centred at y=tc/2 ; walls (tc x hw) centred at y=tc+hw/2 (approx, walls start on bottom plate)
elems = [(bw * tc, tc / 2, bw * tc ** 3 / 12)] + [(tc * hw, tc + hw / 2, tc * hw ** 3 / 12)] * 2
Atot = sum(e[0] for e in elems)
yc = sum(e[0] * e[1] for e in elems) / Atot
I_tr = sum(e[2] + e[0] * (e[1] - yc) ** 2 for e in elems)
print(f"  flat card {Wc*1000:.0f} mm wide: I {I_flat:.3e} m4 ; trough (60 mm floor, 2 x 40 mm walls): I {I_tr:.3e} m4 ; ratio {I_tr/I_flat:.0f}")
chk("flat I", I_flat, 3.15e-10, 0.003)
chk("trough centroid y (m)", yc, 0.013786, 0.003)
print(f"  trough EI {Ec*I_tr:.2f} N m2 vs flat EI {Ec*I_flat:.3f} N m2")
# deflection of a 0.45 m forearm-length splint carrying 2 kg hand+arm load at the end as a cantilever? use midspan point load P=20 N simple support
P = 20.0
Ls = 0.45
d_flat = P * Ls ** 3 / (48 * Ec * I_flat) * 1000
d_tr = P * Ls ** 3 / (48 * Ec * I_tr) * 1000
print(f"  midspan 20 N on 0.45 m: flat deflects {d_flat:.0f} mm, trough {d_tr:.1f} mm")
chk("flat deflection mm", d_flat, 241.1, 0.01)
# stiffness ratio is I ratio (same E)
chk("deflection ratio equals I ratio", d_flat / d_tr, I_tr / I_flat, 0.001)

# ============================================================ T10 re-check schedule load
head("T10 Reassessment schedule for a splinted or tourniquetted casualty: checks per 24 h and watcher minutes")
sched = [(60, 15), (180, 30), (1200, 60)]   # (minutes in phase, interval)
checks = sum(int(d / i) for d, i in sched)
print(f"  q15 for 1 h, q30 for next 3 h, hourly to 24 h: {checks} checks; at 3 min each = {checks*3} min = {checks*3/60:.1f} h of watcher time per casualty")
chk("checks", checks, 4 + 6 + 20, 0.0001)
chk("watcher hours at 3 min each", checks * 3 / 60, 1.5, 0.0001)
for n in (1, 4, 10):
    print(f"  {n} casualties: {n*checks*3/60:.1f} watcher-hours per 24 h")

# ============================================================ T11 CPR metronome pendulum
head("T11 Pendulum metronome. Beat on both extremes: beat interval = T/2. L = g T^2/(4 pi^2). g=9.81 (Alberta about 9.81, REC)")
g = 9.81
print("  rate /min | beat s | period T s | length L cm")
for rate in (100, 110, 120):
    beat = 60.0 / rate
    T = 2 * beat
    Lp = g * T ** 2 / (4 * math.pi ** 2)
    print(f"  {rate:>8} | {beat:5.3f} | {T:5.3f} | {Lp*100:6.1f}")
chk("L at 110/min (cm)", g * (2 * 60 / 110) ** 2 / (4 * math.pi ** 2) * 100, 29.57, 0.003)
chk("L at 100/min (cm)", g * (2 * 60 / 100) ** 2 / (4 * math.pi ** 2) * 100, 35.78, 0.003)
chk("L at 120/min (cm)", g * (2 * 60 / 120) ** 2 / (4 * math.pi ** 2) * 100, 24.85, 0.003)
# sensitivity: 1 cm length error -> rate error
Lp = 0.2957
Tn = 2 * math.pi * math.sqrt(Lp / g)
T1 = 2 * math.pi * math.sqrt((Lp + 0.01) / g)
print(f"  +1 cm of string: rate {120/Tn:.1f} -> {120/T1:.1f} per min")
chk("rate shift for +1 cm (per min)", 120 / Tn - 120 / T1, 1.819, 0.01)
# pushes per 2-min shift and ventilation clock
print("  compressions per 2-min shift at 110/min, no pauses: %d" % (110 * 2))
chk("pushes per 2 min", 110 * 2, 220, 0.0001)
print("  rescue breaths, 1 breath per 5-6 s: %.0f-%.0f per min" % (60 / 6, 60 / 5))
chk("breaths per min at 6 s", 60 / 6, 10, 0.0001)

# ============================================================ T12 hypothermia + exposure: casualty time budget at the scene
head("T12 Afterdrop-safe handling budget: time to cut off wet clothes and wrap while exposed (ASSUMED loss rates)")
# cutting off wet clothes in a 0 degC sheltered area, bare torso exposed 3 min at 250 W extra loss: how much does this cost?
for extra, mins in ((250, 3), (250, 6), (500, 3)):
    kJ = extra * mins * 60 / 1000
    print(f"  extra loss {extra} W for {mins} min: {kJ:.0f} kJ = {kJ/(M*C_HI):.2f} K of body temperature")
chk("250 W for 3 min -> K", 250 * 180 / 1000 / (M * C_HI), 0.1853, 0.003)

print(f"\n{N[0]} checks, {len(FAILS)} fail" + (": " + ", ".join(FAILS) if FAILS else ""))
