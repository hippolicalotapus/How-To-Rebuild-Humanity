"""D04 ch05 worked numbers: magnetism, windings and transformers.
Run: python3 ch05_calc.py > ch05_calc.out.txt
Constants: mu0 = 4 pi e-7; copper rho 1.724e-8 ohm m at 20 C (ch 2 safety value); copper density 8960 kg/m3 [UNVERIFIED, ch 2]."""
import math
mu0 = 4e-7*math.pi
RHO = 1.724e-8
def awg_d(n): return 0.127*92**((36-n)/39)          # mm, ch 2 formula
def area(d): return math.pi*d*d/4                   # mm2
def ohm_per_m(d): return RHO/(area(d)*1e-6)

print("A. Magnet wire data (bare diameter by the ch 2 AWG formula; enamel adds about 0.02 to 0.06 mm [UNVERIFIED])")
print("  AWG  d_bare mm  area mm2  ohm/m   A at 2.5 A/mm2")
for n in (14, 16, 18, 20, 22, 24, 26, 28, 30, 34, 38):
    d = awg_d(n)
    print(f"  {n:3d}  {d:7.3f}   {area(d):7.4f}  {ohm_per_m(d):7.4f}  {2.5*area(d):6.2f}")

print("B. Winding a coil: 2000 turns, mean turn 80 mm, wire 0.30 mm (relay/sounder table of the source)")
for d, lab in ((0.30, "0.30"), (0.25, "0.25"), (0.15, "0.15"), (0.10, "0.10")):
    L = 2000*0.080; R = ohm_per_m(d)*L
    print(f"  d {lab} mm: length {L:.0f} m, R {R:.0f} ohm, I at 12 V {12/R*1000:.0f} mA, ampere-turns {2000*12/R:.0f}, power {12*12/R:.2f} W")
print("  rule: pull-in about 40 to 100 ampere-turns [source working estimate]. 2000 turns x 25 mA =", 2000*0.025, "At")

print("C. Turns per layer and layers (bobbin 40 mm wide, 12 mm deep, wire 0.30 bare + 0.04 enamel = 0.34 mm)")
dw = 0.34; tpl = int(40/dw); layers = 2000/tpl
print(f"  turns per layer {tpl}, layers needed {layers:.1f}, build-up {math.ceil(layers)*dw:.1f} mm (+ paper between layers 0.05 mm each: {math.ceil(layers)*(dw+0.05):.1f} mm) of 12 mm depth")
print("  wire mass for 2000 turns of 0.30 mm:", round(2000*0.080*area(0.30)*1e-6*8960*1000, 1), "g")

print("D. Electromagnet: B = mu0 N I / g_total (air gap dominates), force on armature F = B^2 A / (2 mu0)")
for N, I, g_mm, A_cm2 in ((2000, 0.025, 3.0, 1.0), (2000, 0.025, 1.0, 1.0), (600, 2.0, 2.0, 10.0), (600, 2.0, 1.0, 10.0)):
    g = g_mm*1e-3; B = mu0*N*I/g
    Bs = min(B, 1.5)
    F = Bs**2*A_cm2*1e-4/(2*mu0)
    print(f"  N {N} I {I} A, total gap {g_mm} mm, area {A_cm2} cm2: B(air) {B:.3f} T{' -> iron saturates; use 1.5 T cap' if B>1.5 else ''}, force {F:.2f} N = {F/9.81:.2f} kgf")
print("  note: total gap = both gaps of a U magnet; a nail with a flat armature has one.")

print("E. Transformer EMF: V_rms = 4.44 f N A_net B_max")
f = 60.0
print("  design: 120 V : 24 V, 100 VA, 60 Hz. B_max 1.2 T, stacking factor 0.9 [both UNVERIFIED]")
Bmax = 1.2
VA = 100.0
for w_cm, stack_cm in ((3.0, 3.0), (3.0, 4.0), (3.2, 4.0), (3.5, 4.5)):
    Ag = w_cm*stack_cm*1e-4; An = Ag*0.9
    tpv = 1/(4.44*f*An*Bmax)
    Np = 120*tpv; Ns = 24*1.05*tpv           # 5 % extra on secondary for load drop
    Ip = VA/120/0.9; Is = VA/24
    J = 2.5
    ap, as_ = Ip/J, Is/J
    cu = Np*ap + Ns*as_                     # mm2
    fill = 0.35
    win_need = cu/fill/100                  # cm2
    win_have = (w_cm/2)*(1.5*w_cm)  # EI window: width w/2, height 3w/2
    print(f"  centre leg {w_cm} x {stack_cm} cm: gross {Ag*1e4:.1f} cm2 net {An*1e4:.2f} cm2; {tpv:.2f} turns/V; Np {Np:.0f}, Ns {Ns:.0f}; Ip {Ip:.2f} A, Is {Is:.2f} A; Cu {cu:.0f} mm2; window need {win_need:.1f} cm2 vs EI window {win_have:.2f} cm2 -> {'fits' if win_need<=win_have else 'DOES NOT FIT'}")
print("  rule of thumb check: gross core area cm2 = about 1.0 to 1.2 x sqrt(VA) [UNVERIFIED]: ", round(math.sqrt(VA),1), "to", round(1.2*math.sqrt(VA),1))
# detailed selected design
w, st = 3.2, 4.0
An = w*st*1e-4*0.9; tpv = 1/(4.44*f*An*Bmax); Np = round(120*tpv); Ns = round(24*1.05*tpv)
Ip = VA/120/0.9; Is = VA/24
print(f"  selected core {w} x {st} cm: Np {Np}, Ns {Ns}")
def gauge_at_least(I, J=2.5):
    a = I/J
    best = None
    for n in range(8, 40):
        if area(awg_d(n)) >= a: best = n
    return best
gp, gs = gauge_at_least(Ip), gauge_at_least(Is)
print(f"  wire: primary needs {Ip/2.5:.2f} mm2 -> AWG {gp} (d {awg_d(gp):.3f} mm, {area(awg_d(gp)):.3f} mm2); secondary needs {Is/2.5:.2f} mm2 -> AWG {gs} (d {awg_d(gs):.3f} mm, {area(awg_d(gs)):.3f} mm2)")
MTp, MTs = 0.130, 0.150        # mean turn lengths m, primary inside, secondary outside [estimate]
Rp = Np*MTp*ohm_per_m(awg_d(gp)); Rs = Ns*MTs*ohm_per_m(awg_d(gs))
print(f"  resistances (20 C): Rp {Rp:.2f} ohm, Rs {Rs:.3f} ohm; copper loss at rated: {Ip**2*Rp:.1f} W + {Is**2*Rs:.1f} W = {Ip**2*Rp+Is**2*Rs:.1f} W")
print(f"  copper mass: {(Np*MTp*area(awg_d(gp))+Ns*MTs*area(awg_d(gs)))*1e-6*8960*1000:.0f} g")
Rs_ref = Rs + Rp*(24/120)**2
print(f"  secondary-side resistance incl. primary: {Rs_ref:.3f} ohm; regulation drop at {Is:.2f} A: {Is*Rs_ref:.2f} V = {Is*Rs_ref/24*100:.1f} % of 24 V")
EIarea = (4*w)*(3*w) - 2*(w/2)*(1.5*w)          # cm2 of lamination, EI shape
m_core = EIarea*st*0.9*7.65/1000                  # kg, stacking 0.9, 7.65 g/cm3 [UNVERIFIED]
print(f"  EI lamination area {EIarea:.0f} cm2 x stack {st} cm x 0.9 x 7.65 g/cm3 -> core mass {m_core:.2f} kg")
for pw in (2.0, 4.0):
    print(f"  core loss at {pw} W/kg [assumed for salvaged steel at 1.2 T, UNVERIFIED]: {pw*m_core:.1f} W")
tot_loss = Ip**2*Rp+Is**2*Rs + 3.0*m_core
print(f"  efficiency with 3 W/kg: {VA/(VA+tot_loss)*100:.1f} %; total loss {tot_loss:.1f} W")
surf = 2*(4*w*3*w) + 2*(4*w+3*w)*st                # cm2
surf_m2 = surf*1e-4
print(f"  outside surface about {surf_m2:.3f} m2; at 10 W/(m2 K) [crude, UNVERIFIED] rise = {tot_loss/(10*surf_m2):.0f} K above the room")
print("F. Measuring an unknown core with a test winding (turns per volt)")
for ntest, vtest in ((10, 3.31), (10, 1.24), (5, 4.10)):
    tpv_ = ntest/vtest
    print(f"  {ntest} test turns read {vtest} V -> {tpv_:.2f} turns/V; a 120 V winding has {120*tpv_:.0f} turns; a 12 V winding {12*tpv_:.0f}")
print("  flux density in that core: B = V/(4.44 f N A_net). Test winding 10 turns read 3.31 V on 120 V, net area 11.5 cm2, 60 Hz:")
print(f"  B = {3.31/(4.44*60*10*11.5e-4):.2f} T (check against the 1.2 T design value; above 1.5 T the core is saturating)")

print("G. Volts per hertz (a 60 Hz transformer on a slower source)")
for fv, vv in ((60, 120), (50, 120), (54, 120), (54, 108), (45, 120), (30, 120), (30, 60)):
    print(f"  {vv} V at {fv} Hz: B = {Bmax*(vv/120)/(fv/60):.2f} T relative to {Bmax} T")
print("  50 Hz transformer used at 60 Hz: B falls to", round(1.2*50/60, 2), "T (safe, a little more iron than needed, 20 % more reactance)")

print("H. Short circuit current and fusing, 1 kVA 240:24 V, impedance 5 % [UNVERIFIED typical small dry]")
S = 1000; Z = 0.05
Is_ = S/24; Ip_ = S/240
print(f"  rated: secondary {Is_:.1f} A, primary {Ip_:.2f} A; fault current secondary {Is_/Z:.0f} A, primary {Ip_/Z:.0f} A (supply impedance ignored)")
print(f"  primary fuse 1.5 to 2 x rated: {1.5*Ip_:.1f} to {2*Ip_:.1f} A (time delay type, inrush); secondary fuse: wire limit")

print("I. Inrush, magnetising current: no closed formula used; measure with a clamp meter and a lamp limiter (section 13)")
print("  lamp limiter 100 W at 120 V: lamp hot R", round(120**2/100), "ohm; 1 A limit with the transformer shorted:", round(120/(120**2/100), 2), "A")

print("J. Inductor with a gapped iron core: L = mu0 N^2 A / (g + l_iron/mu_r)")
N = 500; A = 4e-4; l_i = 0.20
for g_mm, mur in ((0.0, 2000), (0.2, 2000), (1.0, 2000), (1.0, 500)):
    g = g_mm*1e-3
    L = mu0*N*N*A/(g + l_i/mur)
    print(f"  N {N}, A 4 cm2, iron path 20 cm, mur {mur}, gap {g_mm} mm: L = {L*1000:.0f} mH")
L = mu0*N*N*A/(1e-3+l_i/2000)
for I in (0.5, 1.0, 2.0):
    B = L*I/(N*A)
    print(f"   at {I} A: energy {0.5*L*I*I:.3f} J, B {B:.2f} T {'(saturated, formula invalid)' if B>1.3 else ''}")
print("  air-core (Wheeler, inches, microhenry): L = r^2 N^2 / (9 r + 10 l)  [remembered, not checked in a source]")
r, l, Nw = 0.5, 1.0, 50
print(f"   r {r} in, l {l} in, N {Nw}: L = {r*r*Nw*Nw/(9*r+10*l):.1f} uH")
print("  long solenoid check: L = mu0 N^2 A / l with r 12.7 mm, l 25.4 mm, N 50:", round(mu0*50*50*math.pi*0.0127**2/0.0254*1e6, 1), "uH (formula overestimates for a short coil)")

print("K. Hot-resistance method: T2 = (R2/R1)(234.5 + T1) - 234.5 [234.5 for copper, UNVERIFIED]")
for R1, R2, T1 in ((10.0, 11.6, 20), (3.20, 3.85, 15), (10.0, 12.2, 20)):
    T2 = (R2/R1)*(234.5+T1)-234.5
    print(f"  R cold {R1} at {T1} C, R hot {R2}: winding at {T2:.0f} C, rise {T2-T1:.0f} K")

print("L. Eddy loss scales with lamination thickness squared")
for t1, t2 in ((1.0, 0.5), (0.5, 0.35), (2.0, 0.5)):
    print(f"  {t1} mm -> {t2} mm: eddy loss x {(t2/t1)**2:.2f}")

print("M. Microwave-oven transformer (MOT) rewind: secondary removal; new low-voltage winding")
print("  measure turns per volt with a 5-turn test winding while the primary is fed through a lamp limiter (section 12)")
tpv_m = 5/4.2   # test winding turns / volts, example reading with primary at 120 V
print(f"  example: 5 turns read 4.2 V on 120 V primary excitation -> {tpv_m:.2f} turns/V; 12 V needs {12*tpv_m:.0f} turns; 24 V {24*tpv_m:.0f} turns")
print("  that is a short winding of thick wire: 14 turns at 40 A needs", round(40/2.5, 0), "mm2 (about AWG 5) at 2.5 A/mm2; check window")
print("  stored energy in the oven capacitor: 1 uF at 2000 V:", 0.5*1e-6*2000**2, "J (high-voltage section is not used or opened here)")

print("N. Autotransformer versus isolation transformer: 240 V to 120 V autotransformer shares a winding; a fault gives no isolation")
print("  isolation rating for a 120 V bench supply: separate windings, 1:1; current limit by fuse 1.5 x I rated")
