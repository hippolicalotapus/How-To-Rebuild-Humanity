"""D04 ch07 worked numbers: motors and motor control.
Run: python3 ch07_calc.py > ch07_calc.out.txt"""
import math
RHO = 1.724e-8
s3 = math.sqrt(3)
def awg_d(n): return 0.127*92**((36-n)/39)
def area(d): return math.pi*d*d/4

print("A. Synchronous speed n_s = 120 f / P and slip")
for f, P, nr in ((60, 2, 3450), (60, 4, 1725), (60, 6, 1140), (60, 8, 860), (50, 4, 1440)):
    ns = 120*f/P
    print(f"  {f} Hz, {P} poles: n_s {ns:.0f} rpm; nameplate {nr} rpm -> slip {100*(ns-nr)/ns:.1f} %")
print("  pole count from nameplate speed: 1725 rpm is the 4-pole speed (next synchronous speed above it)")

print("B. Nameplate: re-derive full-load current")
print("  three-phase: I = P_out / (sqrt3 V eta pf); single-phase: I = P_out / (V eta pf)")
cases = [("2.2 kW 3-phase 230 V", 2200, 230, 0.85, 0.82, 3), ("2.2 kW 3-phase 600 V", 2200, 600, 0.85, 0.82, 3),
         ("0.75 kW 1-phase 240 V", 750, 240, 0.75, 0.78, 1), ("1.5 kW 1-phase 240 V", 1500, 240, 0.78, 0.80, 1),
         ("0.37 kW 1-phase 120 V", 370, 120, 0.70, 0.65, 1)]
for lab, P, V, eta, pf, ph in cases:
    I = P/((s3 if ph == 3 else 1)*V*eta*pf)
    print(f"  {lab}: eta {eta}, pf {pf} -> I {I:.2f} A; input {P/eta:.0f} W, apparent {(s3 if ph==3 else 1)*V*I:.0f} VA")
print("  horsepower: 1 hp =", 745.7, "W. 1 hp (746 W) at 120 V single-phase, eta 0.70, pf 0.75:", round(746/(120*0.7*0.75), 1), "A")
print("  torque T = 9.549 P / n: 2.2 kW at 1725 rpm =", round(9.549*2200/1725, 1), "N m; 0.75 kW at 1725:", round(9.549*750/1725, 1), "N m")

print("C. Starting current and the supply")
print("  direct on line: I_start about 5 to 7 x I_FL [UNVERIFIED typical]; source says 3 to 6")
IFL = 2200/(s3*230*0.85*0.82)
for k in (3, 5, 6, 7):
    print(f"   {k} x {IFL:.1f} A = {k*IFL:.0f} A")
print("  reduced-voltage starters (relative to direct start): current and torque scale as V^2 for torque; line current")
for lab, v in (("star-delta (phase voltage 0.577)", 1/s3), ("autotransformer tap 65 %", 0.65), ("autotransformer tap 80 %", 0.80), ("autotransformer tap 50 %", 0.50)):
    cur_motor = v; cur_line_star = (1/3 if lab.startswith("star") else v*v)
    print(f"   {lab}: motor voltage x{v:.2f}, torque x{v*v:.2f}, line current x{cur_line_star:.2f}")
print("  resistance/reactor starter: line current x v, torque x v^2 (current falls less than torque)")
print(f"  series resistance per phase to cut a {6*IFL:.0f} A start (6 x {IFL:.1f} A) to 25 A at 230 V line: Z_total {230/s3/25:.2f} ohm, motor {230/s3/(6*IFL):.2f} ohm, added about {230/s3/25 - 230/s3/(6*IFL):.2f} ohm per phase (arithmetic sum; true value is a vector sum, so test)")

print("D. Voltage dip at the start through a line")
for lab, R in (("30 m loop of AWG 12", 2*30*RHO/(area(awg_d(12))*1e-6)), ("100 m loop of AWG 12", 2*100*RHO/(area(awg_d(12))*1e-6)), ("100 m loop of AWG 10", 2*100*RHO/(area(awg_d(10))*1e-6))):
    for Ist in (30, 44):
        print(f"  {lab}: R {R:.3f} ohm, start {Ist} A -> drop {Ist*R:.1f} V = {Ist*R/230*100:.1f} % of 230 V (resistive only)")
print("  torque falls as V^2: a 15 % dip leaves", round((0.85**2)*100), "% of the starting torque")

print("E. Single-phase supply of a motor and generator size")
for lab, P, V in (("1.5 kW motor 240 V", 1500, 240),):
    Ifl = P/(V*0.80*0.78); Ist = 6*Ifl
    print(f"  {lab}: I_FL {Ifl:.1f} A, start {Ist:.0f} A ({Ist*V/1000:.1f} kVA during start); a 3 kW generator gives {3000/V:.1f} A rated -> start is {Ist/(3000/V):.1f} x its rating")
print("  rule (not from a source): generator kVA at least 3 x motor kW for direct starting, more for a stiff load [UNVERIFIED]; for a 1.5 kW motor:", 3*1.5, "kVA")

print("F. Overload and short-circuit protection arithmetic (planning figures [UNVERIFIED])")
for lab, I in (("2.2 kW 3-phase 230 V", IFL), ("1.5 kW 1-phase 240 V", 1500/(240*0.8*0.78)), ("0.37 kW 120 V", 370/(120*0.7*0.65))):
    print(f"  {lab}: I_FL {I:.1f} A; overload trip setting 1.0 to 1.15 x = {I:.1f} to {1.15*I:.1f} A; conductor at 1.25 x = {1.25*I:.1f} A; time-delay fuse 1.75 x = {1.75*I:.1f} A; plain fuse not under 3 x = {3*I:.1f} A")
print("  rule: overload device carries the current the motor can carry for hours; the fuse only has to ride out the start and clear a fault")

print("G. How fast a stalled motor cooks (adiabatic copper, illustrative)")
mCu = 0.8; c = 385.0
for Ilr, Rw in ((30, 1.2), (30, 3.5), (45, 1.2)):
    P = Ilr**2*Rw
    dT = P/(mCu*c)
    print(f"  stator copper {mCu} kg, locked current {Ilr} A, R {Rw} ohm (all current in the stator): {P:.0f} W -> {dT:.1f} K per second, 100 K in {100/dT:.0f} s")
print("  so a stalled motor must be tripped in seconds; a thermal trip on the winding or a current trip is mandatory")

print("H. Speed control")
print("  d.c. permanent-magnet motor: n = (V - I Ra)/ke; ke from a nameplate: 12 V, 5 A, Ra 0.4 ohm, 1500 rpm")
ke = (12-5*0.4)/1500
print(f"   ke = {ke*1000:.2f} mV/rpm; no-load speed at 12 V (I 0.5 A): {(12-0.5*0.4)/ke:.0f} rpm")
for V in (12, 9, 6, 3):
    print(f"   V {V}: speed at 5 A {(V-5*0.4)/ke:.0f} rpm, at 1 A {(V-1*0.4)/ke:.0f} rpm")
print("  PWM: average V = duty x supply; at 12 V 50 % duty with the same load 5 A: ", round((0.5*12-5*0.4)/ke), "rpm")
print("  stall current of that motor at 12 V:", 12/0.4, "A (the supply and fuse must be sized for it, or the motor is limited)")
print("  induction motor v/f: keep V/f constant. 230 V at 60 Hz = 3.83 V/Hz; at 30 Hz use", round(230/60*30), "V; 50 Hz:", round(230/60*50), "V; 45 Hz:", round(230/60*45), "V")
print("  speed of a 4-pole at 45 Hz:", 120*45/4, "rpm sync; at 30 Hz", 120*30/4, "rpm; self-cooling worsens below about half speed [UNVERIFIED]")
print("  universal motor on a phase-controlled dimmer: speed about proportional to voltage at light load only; rough")

print("I. Belts and pulleys: n2 = n1 D1/D2; belt speed v = pi D n; belt pull difference F = P/v")
n1 = 1725
for D1, D2 in ((100, 300), (100, 150), (80, 400)):
    v = math.pi*D1/1000*n1/60
    print(f"  motor pulley {D1} mm, driven {D2} mm: driven speed {n1*D1/D2:.0f} rpm; belt speed {v:.1f} m/s; for 2.2 kW pull difference {2200/v:.0f} N")
print("  torque at the driven shaft rises by the ratio, less 5 % per stage [source, ch 6]: 2.2 kW motor 12.2 N m x 3 x 0.95 =", round(9.549*2200/1725*3*0.95, 1), "N m")
print("  belt wrap on small pulley matters: the 100 mm pulley with 300 mm centre distance and a 300 mm pulley wraps:",
      round(180-2*math.degrees(math.asin((300-100)/2/300)), 1), "degrees (flat belt; V-belts want over 120)")

print("J. Rewinding: coils, slots and turns")
slots, poles, phases = 24, 4, 3
spp = slots/(poles*phases)
print(f"  {slots} slots, {poles} poles, {phases} phases: slots per pole per phase {spp:.0f}; pole pitch {slots/poles:.0f} slots; typical coil span 1-{1+5} (5 slots) for a chorded winding; double layer coils {slots}; single layer {slots//2}")
print("  Change of voltage on the same core and the same power: turns scale with V, copper area with 1/V.")
for V1, V2 in ((230, 115), (115, 230), (600, 230)):
    k = V2/V1
    print(f"   {V1} V -> {V2} V: turns x{k:.2f}, wire area x{1/k:.2f}; round-wire diameter x{(1/k)**0.5:.2f}")
d = 0.8; 
print(f"  example: 120 turns of {d} mm (AWG {round(36-39*math.log(d/0.127)/math.log(92),1)}): for half the voltage use 60 turns of area {2*area(d):.2f} mm2 (d {math.sqrt(2*area(d)*4/math.pi):.2f} mm) or two 0.8 mm strands in parallel")
print("  Slot fill: round wire fills about 40 to 50 % of the slot area after insulation [UNVERIFIED]: slot 60 mm2 -> copper area", 0.4*60, "to", 0.5*60, "mm2")
for N, d in ((40, 0.8), (40, 0.9), (60, 0.8)):
    print(f"   {N} turns of {d} mm in one slot side: copper {N*area(d):.1f} mm2 = {N*area(d)/60*100:.0f} % of a 60 mm2 slot (enamel adds, so the real fill is higher)")
print("  winding mass from slot area: coil length per turn 0.4 m, 24 coil sides of 40 turns of 0.8 mm:", round(24/2*40*0.4*area(0.8)*1e-6*8960*1000), "g wire")

print("K. Insulation resistance and winding resistance checks")
for V in (120, 230, 600):
    print(f"  rated {V} V: 1 megohm per kV plus 1 megohm rule gives {V/1000+1:.2f} megohm minimum [UNVERIFIED]; use a 500 V tester only on motors rated over 100 V")
print("  balance of phase resistances within 5 %: e.g. 3.20, 3.28, 3.35 ohm -> spread", round((3.35-3.20)/3.28*100, 1), "%")
print("  hot-resistance temperature: T2 = (R2/R1)(234.5 + T1) - 234.5; R 3.20 at 20 C, 3.85 hot:", round(3.85/3.20*(234.5+20)-234.5), "C")
print("  class limit: assume 105 C hot-spot for old paper-and-varnish windings [UNVERIFIED]; measured hot resistance gives the mean, hot spot is 10 to 20 K higher [UNVERIFIED]")

print("L. Brushes and commutators")
print("  brush current density about 10 A/cm2 [UNVERIFIED rule for carbon brushes]: 20 A needs", 20/10, "cm2 contact; 6 x 10 mm brush is", 0.6, "cm2 -> two to four brushes in parallel or a bigger brush")
print("  brush wear: spring pressure about 15 to 25 kPa [UNVERIFIED]; brush replaced at 1/3 of original length remaining; 15 mm new -> 5 mm limit")
print("  commutator undercut: mica 0.5 to 1.0 mm below the bars [UNVERIFIED]")

print("M. Capacitor-run single-phase use of a three-phase motor (derate; method must be tested)")
Pk = 2.2
print("  rule of thumb 50 to 70 uF run capacitance per kW at 230 V [UNVERIFIED]: for", Pk, "kW:", round(50*Pk), "to", round(70*Pk), "uF")
print("  available output about 70 to 80 % of the three-phase rating [UNVERIFIED]:", round(0.7*Pk, 2), "to", round(0.8*Pk, 2), "kW")
C = 100e-6; Vp = 230*math.sqrt(2)
print(f"  stored energy 100 uF at 230 V rms (peak {Vp:.0f} V): {0.5*C*Vp**2:.1f} J; with 20 percent over-voltage rating margin the capacitor must be rated at least {1.2*Vp:.0f} V peak; bleeder 100 kohm: tau {100e3*C:.0f} s, 5 tau {5*100e3*C:.0f} s")

print("N. Reversing and tests")
print("  three-phase: swap any two supply leads; single-phase capacitor-start: swap the start-winding leads (not the supply); universal: swap the field leads")
print("  no-load current of an induction motor about 30 to 60 % of FL current for small motors [UNVERIFIED]: for 7.4 A FL:", round(0.3*7.4, 1), "to", round(0.6*7.4, 1), "A")
print("  lamp limiter, 100 W lamp at 120 V (hot 144 ohm) passes 0.83 A at most to a locked motor; on a 240 V supply use a lamp rated for 240 V: a 100 W lamp then passes at most", round(100/240, 2), "A")
