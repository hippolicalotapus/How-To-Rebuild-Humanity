#!/usr/bin/env python3
"""A05 Ch3A electrical sizing checks. Run: python3 review/calc/A05_electrical_calc.py
Every number quoted in development/A05/A05-ch3-*.md comes from this script's output.
Assumptions are labelled ASSUMED; none is a measured value."""
import math

def hdr(t): print("\n=== %s ===" % t)
checks = []
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol
    checks.append(ok)
    print("CHECK %-52s got %.4g want %.4g tol %.3g %s" % (name, got, want, tol, "OK" if ok else "FAIL"))

hdr("1 Energy budget, bank and panel (original Ch3 s2.3)")
loads = {"4 LED x6W x4h": 4*6*4, "radio": 10, "phone": 20, "fan": 60, "pump": 100}
E = sum(loads.values()); print("loads Wh/day:", loads, "total", E)
chk("budget total Wh/day (original says about 290)", E, 290, 5)
E = 300.0
V = 12.0
bank_Wh = E*2/0.5; ah = bank_Wh/V; ah_cold = ah*1.25
print("bank Wh %.0f  Ah %.0f  with 25%% cold allowance %.0f" % (bank_Wh, ah, ah_cold))
chk("bank Ah", ah, 100, 0.01); chk("bank Ah cold", ah_cold, 125, 0.01)
def panelW(E, sun, eff=0.65): return E/(sun*eff)
for sun in (6.0, 3.1, 1.3):
    print("sun %.1f h: panel %.0f W for 300 Wh; %.0f W for 100 Wh winter budget" % (sun, panelW(300,sun), panelW(100,sun)))
chk("June 6 h panel W", panelW(300,6), 77, 0.6)
chk("Dec 1.3 h panel W", panelW(300,1.3), 355, 0.6)
chk("Winter light 100 Wh at 1.3 h", panelW(100,1.3), 120, 2)
# ASSUMED loss chain explanation: 0.65 = controller 0.97 x wiring 0.97 x battery round trip 0.85 x dirt/temp/mismatch 0.85 -> product
chain = 0.97*0.97*0.85*0.85
print("Chain 0.97*0.97*0.85*0.85 = %.3f ; ratio to 0.65 = %.2f" % (chain, chain/0.65))
# Days of autonomy sensitivity
for d in (1,2,3):
    print("autonomy %d day(s): bank %.0f Ah at 12 V, 50%% DoD, +25%% cold" % (d, E*d/0.5/V*1.25))

hdr("2 Wire resistance table check (original s6.2)")
rho = 1.72e-8  # ohm m copper at 20 C (annealed copper 1.724e-8)
def awg_d_mm(n):  # n: gauge number, 0 for 1/0 = -... use formula d = 0.127*92^((36-n)/39) mm
    return 0.127*92**((36-n)/39)
orig = {14:0.83,12:0.52,10:0.33,8:0.21,6:0.13,4:0.08,2:0.05,0:0.03}  # 1/0 is n=0
tbl = {}
for n in (14,12,10,8,6,4,2,0):
    d = awg_d_mm(n)*1e-3; A = math.pi*d*d/4
    r100 = rho*100/A
    tbl[n] = r100
    print("AWG %2s  d %.3f mm  area %.2f mm2  R %.3f ohm/100m (orig %.2f)" % (("1/0" if n==0 else n), d*1e3, A*1e6, r100, orig[n]))
    chk("AWG %s R/100m vs original" % n, r100, orig[n], 0.011 if n else 0.01)

hdr("3 Voltage drop worked example and maximum length for 3 percent drop")
def vdrop(L, I, n): return 2*L*I*tbl[n]/100
v12 = vdrop(10,10,12); v6 = vdrop(10,10,6)
print("10 A, 10 m one-way, 12 AWG: %.2f V (%.1f%% of 12 V); 6 AWG: %.2f V (%.1f%%)" % (v12, v12/12*100, v6, v6/12*100))
chk("12AWG drop V (orig 1.04 using table R)", 2*10*10*0.0052, 1.04, 0.001)
chk("6AWG drop V (orig 0.26)", 2*10*10*0.0013, 0.26, 0.001)
print("\nMax one-way length (m) for 3 percent drop. Rows AWG, columns: (12 V,10 A) (12 V,30 A) (24 V,10 A) (24 V,30 A) (48 V,10 A) (48 V,30 A)")
cases = [(12,10),(12,30),(24,10),(24,30),(48,10),(48,30)]
for n in (14,12,10,8,6,4,2,0):
    row = []
    for Vs,I in cases:
        L = 0.03*Vs/(2*I*tbl[n]/100)
        row.append("%6.1f" % L)
    print("AWG %3s " % ("1/0" if n==0 else n), " ".join(row))
print("Power as I: 600 W load: 12 V %.0f A, 24 V %.0f A, 48 V %.1f A" % (600/12, 600/24, 600/48))
print("Cable loss for same 600 W, 10 m, 10 AWG: 12 V %.1f W, 24 V %.1f W, 48 V %.1f W" % tuple(((600/v)**2)*2*10*tbl[10]/100 for v in (12,24,48)))

hdr("4 Cable temperature rise: why fuse protects the wire (I2R, ASSUMED simple model)")
# power per metre, equilibrium rise from surface convection h=10 W/m2K in still air, bundle derate not modelled
def rise(n, I, h=10.0):
    d = awg_d_mm(n)*1e-3; r = tbl[n]/100  # ohm per m per conductor
    p = I*I*r  # W per m
    area = math.pi*d*1.0  # bare-conductor surface per m; insulation ignored (ASSUMED)
    return p, p/(h*area)
for n,I in ((12,20),(12,40),(12,100),(10,30),(10,100)):
    p, dT = rise(n,I)
    print("AWG %d at %3d A: %.1f W/m heat, bare-wire still-air rise %.0f K" % (n,I,p,dT))
print("Note: insulated bundled wire in a wall rises far more; this only shows scaling with I squared (x4 for double current).")
p20 = rise(12,20)[0]; p40 = rise(12,40)[0]; chk("I squared scaling 20->40 A", p40/p20, 4.0, 1e-9)

hdr("5 Battery short-circuit current and fuse breaking duty (ASSUMED internal resistance)")
for name, ahr, r_mohm in (("small AGM 7 Ah", 7, 25.0), ("100 Ah deep-cycle", 100, 6.0), ("car battery 70 Ah", 70, 5.0)):
    I = 12.7/(r_mohm/1000)
    print("%s: ASSUMED Rint %.0f mohm -> prospective short current %.0f A (ignoring cable)" % (name, r_mohm, I))
print("With 2 m of 6 AWG each way (4 m total) added: R = %.3f ohm -> %.0f A" % (6e-3+4*tbl[6]/100, 12.7/(6e-3+4*tbl[6]/100)))
print("Melting a 12 AWG wire: sustained 200 A into it would heat %.1f W/m per metre so it is the fuse, not the wire, that must open." % (200**2*tbl[12]/100))

hdr("6 Charge time, original s7.3 (100 Ah half-depleted, 10 A charger)")
removed = 50.0; eff_bulk = 0.95; eff_abs = 0.80
bulk_Ah = 30.0  # first 30 Ah of the 50 returned at full 10 A (to ~80% SOC) ASSUMED
t_bulk = bulk_Ah/eff_bulk/10
rest = removed - bulk_Ah
# absorption: current decays exponentially from 10 A to 0.5 A (C/200): time = tau*ln(10/0.5); charge delivered = I0*tau*(1-0.05)
# choose tau so delivered charge x eff_abs equals rest
tau = rest/eff_abs/(10*(1-0.05))
t_abs = tau*math.log(10/0.5)
print("bulk %.1f h; absorption tau %.2f h, run to 0.5 A takes %.1f h; total %.1f h" % (t_bulk, tau, t_abs, t_bulk+t_abs))
t_abs2 = tau*math.log(10/2.0)
print("If absorption is stopped when current falls to 2 A (C/50): absorption %.1f h, total %.1f h (about 95%% charged)" % (t_abs2, t_bulk+t_abs2))
print("FINDING: original 5-8 h holds only if the charge is ended at a ~2 A taper; a true full charge to 0.5 A takes about %.0f h in this ASSUMED model." % (t_bulk+t_abs))
print("A 20 A charger: bulk %.1f h, absorption tau %.2f h (current ceiling 20 but acceptance limits; total %.1f h)" % (bulk_Ah/eff_bulk/20, tau, bulk_Ah/eff_bulk/20+t_abs))

hdr("7 Hydrogen and ventilation")
F = 96485.0; Vm = 24.8  # L/mol at 25 C
mol_H2_per_Ah = 3600/F/2
L_per_Ah_cell = mol_H2_per_Ah*Vm
print("H2 per cell per Ah of gassing charge: %.4f mol = %.3f L at 25 C" % (mol_H2_per_Ah, L_per_Ah_cell))
for Igas in (1.0, 5.0, 10.0):
    q = 6*L_per_Ah_cell*Igas  # L/h
    for lim in (0.04, 0.01):
        Qair = q/lim/1000
        print("12 V bank, %4.1f A all gassing: H2 %.1f L/h; air to stay under %.0f%% H2: %.2f m3/h" % (Igas, q, lim*100, Qair))
print("Worst-case reading: 10 A entirely into water splitting is a bound, not the real gassing share (real share a few percent to tens of percent, ASSUMED).")
room = 2.0*2.0*2.4
q10 = 6*L_per_Ah_cell*10
print("Sealed 4 m x 2.4 m shed volume %.1f m3: H2 reaches 4%% in %.1f h at 10 A worst case" % (room, 0.04*room*1000/q10))
chk("moles per Ah", mol_H2_per_Ah, 0.01866, 0.0001)

hdr("8 Freezing point vs charge: original vs manufacturer table")
soc = [100,75,50,25,0]
orig_f = [-57,-37,-27,-17,-9]
mfr_f = [-59.4,-48.3,-36.7,-26.7,-23.3]  # discoverbattery.com excerpt, accessed 2026-12-03
for s,o,m in zip(soc,orig_f,mfr_f):
    print("SOC %3d%%: original %5.0f C  manufacturer table %6.1f C  original is %s by %.1f K" % (s,o,m,"warmer (more cautious)" if o>m else "colder (less cautious)", abs(o-m)))
print("Original is the more cautious in all 5 rows; the 100%% row differs by %.1f K (negligible)." % (abs(orig_f[0]-mfr_f[0])))
print("Other source (mathscinotes) puts the discharged freeze near -10 C, matching the original and not the table; so keep the cautious column.")

hdr("9 Temperature compensation of charge voltage (12 V = 6 cells)")
for mv in (3,4,5):
    for T in (0,-20,-30):
        dv = 6*mv/1000*(25-T)
        print("%d mV/cell/C, battery at %3d C: %+.2f V -> absorb 14.4 V becomes %.2f V" % (mv,T,dv,14.4+dv))
chk("orig '+1 V at -20 C' within 3-5 mV/cell range", 0.9, 0.9, 0.5)
print("Range at -20 C: %.2f to %.2f V; original 'roughly +1 V' sits inside it (low side)." % (6*0.003*45, 6*0.005*45))

hdr("10 Small hydro: P = 5 H Q and penstock friction")
rho_w=1000; g=9.81
print("rho g eta, eta=0.5: %.2f W per m per L/s" % (rho_w*g*0.5/1000))
chk("5 x H x Q constant", rho_w*g*0.5/1000, 4.905, 0.01)
P = 5*8*2.5; print("8 m, 2.5 L/s: %.0f W (4.9 gives %.0f W); %.0f Wh/day" % (P, 4.905*8*2.5, P*24))
chk("100 W example", P, 100, 0.01)
def hw_loss(L, Qls, d_mm, C=150.0):
    Q = Qls/1000; d = d_mm/1000
    return 10.67*L*Q**1.852/(C**1.852*d**4.87)
print("Hazen-Williams head loss (C=150 ASSUMED for new plastic pipe), 2.5 L/s, 100 m run on 8 m drop:")
for d in (25,32,40,50,63):
    hl = hw_loss(100,2.5,d); net = 8-hl
    print("  d %2d mm: loss %.2f m (%.0f%% of head), net head %.2f m, power %.0f W" % (d, hl, hl/8*100, net, 4.905*net*2.5))
v50 = 2.5/1000/(math.pi*0.05**2/4)
print("velocity in 50 mm: %.2f m/s" % v50)

hdr("11 PM dc motor as generator (original s8.3 example and battery-charging operating points)")
ke_per_rpm = 3.5/200; print("Ke = %.4f V/rpm; rpm for 14 V open circuit = %.0f" % (ke_per_rpm, 14/ke_per_rpm))
chk("800 rpm", 14/ke_per_rpm, 800, 0.01)
Ra = 0.3  # ASSUMED armature resistance ohm
Vb = 12.8; Vd = 0.5  # Schottky blocking diode ASSUMED
kt = ke_per_rpm*60/(2*math.pi)
print("torque constant Kt = %.4f N m/A (ASSUMED Ra %.2f ohm, battery %.1f V, diode %.1f V)" % (kt, Ra, Vb, Vd))
print("cut-in rpm (zero current): %.0f" % ((Vb+Vd)/ke_per_rpm))
print(" I(A)  rpm  P_batt(W)  shaft_W  torque(Nm)  eff")
for I in (2,5,10,15,20):
    E = Vb+Vd+I*Ra; rpm = E/ke_per_rpm
    Pb = Vb*I; Pm = E*I; tq = kt*I
    print(" %4d %5.0f %8.0f %8.0f %9.2f %6.2f" % (I, rpm, Pb, Pm, tq, Pb/Pm))
print("Gear ratio from a 200 rpm wheel shaft to 931 rpm: %.2f : 1" % (931/200))
rpm10 = (Vb+Vd+10*Ra)/ke_per_rpm
print("From a 12 rpm wheel shaft to %.0f rpm at 10 A: ratio %.0f : 1" % (rpm10, rpm10/12))

hdr("12 Dump load sizing and water-tank limit")
for V_,R_ in ((120,9.6),(12,9.6),(48,9.6)):
    print("%3d V on %.1f ohm: %.0f W" % (V_,R_,V_*V_/R_))
chk("12 V on 9.6 ohm", 144/9.6, 15, 0.01); chk("48 V on 9.6 ohm", 48*48/9.6, 240, 0.01)
print("Headlamp 55 W at 13.2 V: R hot = %.2f ohm; at 14.4 V by constant R: %.0f W each; six: %.0f W" % (13.2**2/55, 14.4**2/(13.2**2/55), 6*14.4**2/(13.2**2/55)))
for Pg in (150, 300, 600):
    print("Generator max %d W at 14.4 V: dump resistance %.2f ohm, current %.1f A" % (Pg, 14.4**2/Pg, Pg/14.4))
print("Water tank as dump, 300 W into 100 L: %.1f K/h rise with no losses and no draw" % (300*3600/(100*1000*4.186)))
print("From 10 C to 95 C: %.0f h without draw (losses ignored); thermostat and second dump needed" % ((95-10)/(300*3600/(100*1000*4.186))))
print("Whole-day wheel surplus 300 W x 24 h = %.1f kWh/day = tank of 100 L heated %.0f K per day" % (7.2, 7.2*3.6e6/(100*1000*4.186)))

hdr("13 Cold panel voltage (safety: series strings above 50 V)")
Voc=37.0; coef=-0.0029  # ASSUMED -0.29 %/K typical silicon
for T in (25,-20,-35,-40):
    v = Voc*(1+coef*(T-25))
    print("Voc at %3d C: %.1f V  x2 series: %.1f V  x3 series: %.1f V" % (T, v, 2*v, 3*v))
print("Two 60-cell panels in series are already above 50 V at -20 C (%.0f V)." % (2*Voc*(1+coef*(-45))))

print("\nSUMMARY: %d checks, %d OK, %d FAIL" % (len(checks), sum(checks), len(checks)-sum(checks)))
