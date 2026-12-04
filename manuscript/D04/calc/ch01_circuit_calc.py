"""D04 ch01 worked numbers. Run: python3 ch01_circuit_calc.py > ch01_circuit_calc.out.txt
Plain arithmetic only. Every figure printed here is quoted in the chapter."""
import math

print("A. Body current I = V / R, in mA (skin figures: dry 100,000 ohm, wet 1,000 ohm, as read from the source)")
for v in (12, 24, 48, 50, 120, 240):
    print(f"  {v:>4} V  dry {v/100000*1000:7.2f} mA   wet {v/1000*1000:7.0f} mA")

print("B. Ohm's law and power")
P, V = 60, 12
I = P / V; R = V / I
print(f"  60 W lamp on 12 V: I = {I:.2f} A, R = {R:.2f} ohm, check I^2R = {I*I*R:.1f} W, V^2/R = {V*V/R:.1f} W")
print(f"  same 60 W on 120 V: I = {60/120:.2f} A; on 240 V: I = {60/240:.3f} A")
Ij, Rj = 30, 0.05
print(f"  bad joint 0.05 ohm at 30 A: drop {Ij*Rj:.2f} V, heat {Ij*Ij*Rj:.0f} W; at 60 A heat {60*60*Rj:.0f} W")
Il, Rl = 5, 0.4
print(f"  line 0.4 ohm loop at 5 A: drop {Il*Rl:.1f} V = {Il*Rl/12*100:.1f} % of 12 V, loss {Il*Il*Rl:.0f} W")

print("C. Series and divider: 12.0 V across 100 + 220 + 680 ohm")
rs = [100, 220, 680]; Rt = sum(rs); I = 12.0 / Rt
print(f"  R total {Rt} ohm, I = {I*1000:.1f} mA, drops " + ", ".join(f"{I*r:.2f} V" for r in rs) + f", sum {sum(I*r for r in rs):.2f} V")

print("D. Parallel: 12.0 V across 6, 12 and 4 ohm")
rp = [6, 12, 4]; G = sum(1/r for r in rp); Rpar = 1/G
print(f"  branch currents " + ", ".join(f"{12/r:.1f} A" for r in rp) + f", total {12*G:.1f} A, R = {Rpar:.2f} ohm, power {12*12*G:.0f} W")
print(f"  two equal 8 ohm in parallel: {1/(2/8):.1f} ohm; 10 and 1000 ohm in parallel: {1/(1/10+1/1000):.2f} ohm")

print("E. Internal resistance: 12.6 V open, 12.0 V at 20 A")
r = (12.6 - 12.0) / 20
print(f"  r = {r:.3f} ohm, dead-short current = {12.6/r:.0f} A, short power {12.6**2/r:.0f} W")
print(f"  example of a large healthy battery, r = 0.006 ohm: {12.6/0.006:.0f} A")

print("F. Kirchhoff: two batteries in parallel on a 1.0 ohm load")
E1, r1, E2, r2, RL = 12.6, 0.02, 12.0, 0.05, 1.0
Vn = (E1/r1 + E2/r2) / (1/r1 + 1/r2 + 1/RL)
I1 = (E1 - Vn)/r1; I2 = (E2 - Vn)/r2; IL = Vn/RL
print(f"  node V = {Vn:.3f} V, I1 = {I1:.2f} A, I2 = {I2:.2f} A, load = {IL:.2f} A, check I1+I2 = {I1+I2:.2f} A")
Ic = (E1 - E2)/(r1 + r2)
print(f"  load removed: circulating current {Ic:.2f} A from the fuller battery into the other, heat {Ic*Ic*(r1+r2):.1f} W")
print(f"  loop check 1: E1 - I1 r1 - IL RL = {E1 - I1*r1 - IL*RL:.4f}; loop 2: E2 - I2 r2 - IL RL = {E2 - I2*r2 - IL*RL:.4f}")

print("G. Energy")
print(f"  100 Ah x 12 V = {100*12} Wh = {100*12*3600/1e6:.2f} MJ; 6 W x 4 h = {6*4} Wh; 1 kWh = {3.6e6:.0f} J")
print(f"  300 Wh a day from 12 V = {300/12:.0f} Ah a day")

print("H. Alternating current")
for v in (120, 230, 240):
    print(f"  {v} V r.m.s. -> peak {v*math.sqrt(2):.1f} V, peak-to-peak {2*v*math.sqrt(2):.0f} V")
for f in (50, 60):
    print(f"  {f} Hz: period {1000/f:.2f} ms")
for poles, rpm in ((2, 3600), (4, 1800), (4, 1500), (6, 1000), (12, 500)):
    print(f"  {poles} poles at {rpm} rev/min: f = {poles*rpm/120:.1f} Hz")
print(f"  4-pole machine meant for 60 Hz turning at 1650 rev/min: {4*1650/120:.1f} Hz")

print("I. Reactance")
L = 0.1; C = 100e-6
for f in (50, 60):
    print(f"  {f} Hz: X_L of 0.1 H = {2*math.pi*f*L:.1f} ohm; X_C of 100 uF = {1/(2*math.pi*f*C):.1f} ohm")
R, XL = 30, 2*math.pi*60*0.1
Z = math.hypot(R, XL)
print(f"  coil 30 ohm + 0.1 H at 60 Hz: Z = {Z:.1f} ohm, on 120 V I = {120/Z:.2f} A, pf = {R/Z:.3f}, angle {math.degrees(math.atan2(XL,R)):.1f} deg; on 120 V d.c. I = {120/R:.1f} A")

print("J. Power factor: motor 240 V, 8.0 A, 1,340 W, 60 Hz")
V, I, P, f = 240, 8.0, 1340, 60
S = V*I; pf = P/S; phi = math.acos(pf); Q = S*math.sin(phi)
print(f"  S = {S:.0f} VA, pf = {pf:.3f}, angle {math.degrees(phi):.1f} deg, Q = {Q:.0f} var")
Qn = P*math.tan(math.acos(0.95)); Qc = Q - Qn; Cc = Qc/(2*math.pi*f*V*V)
print(f"  to reach pf 0.95: Q wanted {Qn:.0f} var, capacitor {Qc:.0f} var, C = {Cc*1e6:.0f} uF, new current {P/(V*0.95):.2f} A")
print(f"  line heat falls to {(P/(V*0.95)/I)**2*100:.0f} % of before")
print(f"  same capacitor at 50 Hz, 240 V gives {2*math.pi*50*Cc*V*V:.0f} var")

print("K. Three-phase")
for vp in (120, 230, 240, 277, 347):
    print(f"  phase {vp} V -> line {vp*math.sqrt(3):.0f} V")
print(f"  400 V line, 10 A, pf 0.8: P = {math.sqrt(3)*400*10*0.8:.0f} W; same power single-phase 230 V pf 0.8: I = {math.sqrt(3)*400*10*0.8/(230*0.8):.1f} A")

print("L. Capacitor stored charge")
C, V, Rb = 470e-6, 340, 10000
tau = Rb*C
print(f"  470 uF at 340 V: energy {0.5*C*V*V:.1f} J; 10 kohm bleed: tau = {tau:.1f} s, below 50 V after {tau*math.log(V/50):.1f} s, below 5 V after {tau*math.log(V/5):.1f} s, 5 tau = {5*tau:.1f} s")
print(f"  resistor peak power {V*V/Rb:.1f} W, peak current {V/Rb*1000:.0f} mA")
C2, V2 = 0.1, 48
print(f"  0.1 F at 48 V: {0.5*C2*V2*V2:.0f} J; through 100 ohm tau = {100*C2:.0f} s, 5 tau = {500*C2:.0f} s, peak {V2*V2/100:.0f} W")
print("M. Shock duration example read from the source: 100 mA x 3 s and 900 mA x 0.03 s (no arithmetic)")
print(f"N. CPR: 2 in = {2*2.54:.1f} cm; 30 compressions at 100-120 a minute take {30/120*60:.0f} to {30/100*60:.0f} s")
