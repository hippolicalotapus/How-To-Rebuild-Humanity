"""D04 ch08 worked numbers. Run: python3 ch08_network_calc.py > ch08_network_calc.out.txt"""
import math
rho = 0.0172   # ohm mm2/m copper (library source figure)
rho_al = 0.0282
print("A. Load survey: 40 households x 40 W evening, clinic 200 W, school 100 W")
H = 40*40; tot = H + 200 + 100
print(f"  houses {H} W, total peak {tot} W = {tot/240:.1f} A at 240 V")
print("B. 1 kW over 1 km, 4 mm dia copper (12.57 mm2): loop R, drop")
A = math.pi*4**2/4
Rloop = rho*2000/A
print(f"  area {A:.2f} mm2, loop {Rloop:.2f} ohm")
for V in (12, 48, 240):
    I = 1000/V
    print(f"  {V} V: I {I:.1f} A, drop {I*Rloop:.1f} V ({I*Rloop/V*100:.1f} %), loss {I*I*Rloop:.0f} W")
print("C. Drop table 3 kW at 240 V (12.5 A), drop = I 2 L rho / A")
I = 12.5
print("  L(m)   4mm2        10mm2       16mm2       25mm2")
for L in (500, 1000, 2000):
    print(f"  {L:>5} " + "  ".join(f"{I*2*L*rho/a:6.1f} V {I*2*L*rho/a/240*100:4.1f}%" for a in (4, 10, 16, 25)))
print("   300 W, 1.25 A, 1 km, 4 mm2:", round(1.25*2*1000*rho/4, 1), "V =", round(1.25*2*1000*rho/4/240*100, 1), "%")
print("   1000 V line, 3 kW, 3 A, 2 km one way, 4 mm2:", round(3*2*2000*rho/4, 1), "V; loss", round(3*3*rho*4000/4), "W")
print("   Al/Cu area ratio:", round(rho_al/rho, 2))
print("D. 40-house line, farthest house 800 m, uniform loads (effective half length), 2.2 kW peak = 9.2 A, 240 V")
I = 2200/240
for a in (10, 16, 25):
    full = I*2*800*rho/a
    print(f"  {a} mm2: end-loaded drop {full:.1f} V ({full/240*100:.1f} %), uniform-load estimate {full/2:.1f} V ({full/2/240*100:.1f} %)")
print("E. Single-phase vs three-phase, 10 kW at 240 V line-to-line, pf 1")
I1 = 10000/240; I3 = 10000/(math.sqrt(3)*240)
print(f"  single-phase 2-wire {I1:.1f} A; three-phase 3-wire {I3:.1f} A; loss ratio (3 wires I3^2)/(2 wires I1^2) = {3*I3**2/(2*I1**2):.2f}")
print("F. Sag: parabola s = w L^2 / (8 T); wire 4 mm dia copper")
A_m2 = A*1e-6; w = A_m2*8960*9.81
print(f"  weight {A_m2*8960:.4f} kg/m = {w:.3f} N/m")
for L, T in ((30, 400), (40, 500), (40, 1000), (60, 1000)):
    print(f"  span {L} m, T {T} N: sag {w*L*L/(8*T):.2f} m")
print("   sag-to-tension: T = w L^2/(8 s); s=1.0 m, L=40 m: T =", round(w*1600/8), "N")
print("G. Winter contraction, copper alpha 17e-6 /K [UNVERIFIED], span 40 m, installed at +15 C, to -30 C (dT 45)")
al = 17e-6; L = 40; dT = 45
for s0 in (0.6, 0.8, 1.0, 1.2):
    s2 = s0**2 - 3*al*dT*L*L/8
    if s2 > 0:
        s = math.sqrt(s2)
        print(f"  install sag {s0:.1f} m: sag at -30 C {s:.2f} m, tension rises x{s0/s:.2f} (inextensible estimate)")
    else:
        print(f"  install sag {s0:.1f} m: wire would be taut before -30 C (s^2 = {s2:.3f})")
print("   hot: +40 C from +15 C (dT 25), s0=1.0:", round(math.sqrt(1.0+3*al*25*L*L/8), 2), "m")
print("H. Pole depth: 1.2 m + 10 % of length [library source]")
for Lp in (7, 8, 9, 10):
    print(f"  pole {Lp} m: depth {1.2+0.1*Lp:.1f} m, above ground {Lp-(1.2+0.1*Lp):.1f} m")
print("I. Transformer: 10 kVA 2400:240; currents; short-circuit I = I_rated/Z, Z=3 % [UNVERIFIED]")
print(f"  secondary {10000/240:.1f} A; primary {10000/2400:.2f} A; short-circuit secondary {10000/240/0.03:.0f} A; primary {10000/2400/0.03:.0f} A")
print("   primary fuse about 1.5 to 2 x rated:", round(10000/2400*1.5, 1), "-", round(10000/2400*2, 1), "A [UNVERIFIED]")
print("   turns ratio 10:1; a 240 V winding on 24 V gives", 240*0.1, "V")
print("J. Earth rod, Dwight: R = rho/(2 pi L) (ln(8L/d) - 1), rho 100 ohm m")
for rho_s, L, d in ((100, 2.4, 0.016), (100, 3.0, 0.016), (30, 2.4, 0.016), (1000, 2.4, 0.016)):
    R = rho_s/(2*math.pi*L)*(math.log(8*L/d)-1)
    print(f"  soil {rho_s} ohm m, L {L} m, d 16 mm: R = {R:.1f} ohm")
R1 = 100/(2*math.pi*2.4)*(math.log(8*2.4/0.016)-1)
for s in (2, 3, 5):
    R12 = 100/(2*math.pi*s)
    print(f"  two rods {s} m apart: R = (R + R12)/2 = {(R1+R12)/2:.1f} ohm  (R12 {R12:.2f})")
print("   frozen soil x10: single rod", round(R1*10), "ohm")
print("K. Fall-of-potential: I 0.5 A rod to far probe, V 20 V at near probe: R =", 20/0.5, "ohm; 62 % of 40 m =", 0.62*40, "m")
print("L. Earth fault with rods only: 240 V, source rod 25 ohm, house rod 25 ohm")
If = 240/(25+25)
print(f"  fault current {If:.1f} A; frame voltage on house rod {If*25:.0f} V; a 15 A fuse does not open")
print("   with bonded conductor path R_loop 0.3 ohm: ", 240/0.3, "A; with 0.3 ohm and 25 ohm rod frame voltage ~ 0 by bond")
print("   GFCI 5 mA trips; body current through 1 kohm wet:", 240/1000*1000, "mA at 240 V")
print("M. Lightning [UNVERIFIED typical values]: peak 30 kA; voltage rise on 25 ohm rod:", 30e3*25/1e3, "kV")
print("   down conductor inductance 1 uH/m, 10 m, di/dt 15 kA/us -> ", 10*1e-6*15e3*1e6/1e3, "kV")
print("   separation 1 m wire loop induced; rod protection radius ~ height (source): 10 m mast ->", 10, "m")
print("   thunder: 30 s x 340 m/s =", 30*340/1000, "km")
print("N. Fuse ladder, 240 V village: house 5 A, branch (10 houses) 15 A, main 30 A; check 2x rule:", 15/5, 30/15)
print("   10 houses x 40 W = ", 400, "W =", round(400/240, 2), "A; main load 2.2 kW =", round(2200/240, 1), "A")
print("O. Ice load: 12 mm radial glaze ice (density 900) on 4 mm wire [UNVERIFIED thickness]")
ri = 0.002; ro = ri + 0.012
mi = math.pi*(ro**2-ri**2)*900
mw = 0.1126
print(f"  ice {mi:.3f} kg/m vs wire {mw:.4f} kg/m: total x{(mi+mw)/mw:.1f}")
print(f"  tension at same sag for span 40 m, sag 1.0 m: bare {mw*9.81*1600/8:.0f} N, iced {(mi+mw)*9.81*1600/8:.0f} N")
print("   hard-drawn copper strength 300 MPa [UNVERIFIED] x 12.57 mm2 =", round(300*12.57), "N; iced tension fraction", round((mi+mw)*9.81*1600/8/(300*12.57)*100, 1), "%")
print("P. Lamp bank test of a dead line: 100 W lamp on 240 V ->", round(100/240, 2), "A through a fault")
