"""A07 Ch2B calculations: levers, wheel and axle, ramps, wedge, screw, pulleys, capstan, gears, belts,
bearings, energy and power (original Vol07 Ch2 sections 3 and 4).
Run: python3 review/calc/A07_ch2B_machines_energy_calc.py > review/calc/A07_ch2B_machines_energy_calc_output.txt
Inputs marked ASSUMED are the author's. g = 9.81 m/s2; 1 kgf = 9.81 N."""
import math
PASS = FAIL = 0
g = 9.81
def ok(c, m):
    global PASS, FAIL
    if c: PASS += 1
    else: FAIL += 1; print("  FAIL:", m)
def H(t): print("\n=== " + t + " ===")
def near(a, b, tol): return abs(a - b) <= tol

H("T1 Lever (original Example 2) re-run")
W = 400; L = 3.0; f = 0.3
eff = W * f / (L - f); print("effort kgf =", round(eff, 2), "N =", round(eff * g, 1)); ok(near(eff, 44.44, 0.01), "44.4")
print("MA =", round((L - f) / f, 3)); ok(near((L - f) / f, 9, 1e-9), "MA 9")
f2 = 0.15; eff2 = W * f2 / (L - f2); print("fulcrum 0.15 m: effort kgf =", round(eff2, 2), "hand/stone travel =", round((L - f2) / f2, 2))
ok(near(eff2, 21.05, 0.01), "21"); ok(near((L - f2) / f2, 19, 1e-9), "19")
print("load on the fulcrum rock (load + effort) kgf =", round(W + eff, 1), "and at 0.15 m:", round(W + eff2, 1))
print("stone rise per 0.5 m hand stroke, fulcrum 0.3 m:", round(0.5 / 9 * 1000, 1), "mm; at 0.15 m:", round(0.5 / 19 * 1000, 1), "mm")
ok(near(0.5 / 9 * 1000, 55.6, 0.05), "55.6 mm")

H("T2 Lever: how thick must the pole be? bending moment M = load x load arm; d^3 = 32 M / (pi sigma)")
def dia(M, s): return (32 * M / (math.pi * s)) ** (1 / 3)
print("working stresses from original Table 5.1: softwood 6, oak 8, hand-forged iron 50 MPa")
for loadk in (200, 400, 800):
    for fa in (0.30, 0.15):
        M = loadk * g * fa
        print(f"load {loadk} kgf, load arm {fa} m: M = {M:7.1f} N m;  d softwood(6) {dia(M,6e6)*1000:5.0f} mm  oak(8) {dia(M,8e6)*1000:5.0f} mm  iron(50) {dia(M,50e6)*1000:5.0f} mm")
M = 400 * g * 0.3
ok(near(M, 1177.2, 0.1), "M 1177"); ok(near(dia(M, 8e6) * 1000, 114.3, 0.5), "oak 114 mm")
print("check by inverse: oak 100 mm round pole at 8 MPa carries load arm 0.3 m load =", round(8e6 * math.pi * 0.1 ** 3 / 32 / 0.3 / g, 0), "kgf")
print("check: 60 mm oak pole at 8 MPa carries load kgf at arm 0.3 m =", round(8e6 * math.pi * 0.06 ** 3 / 32 / 0.3 / g, 1))
ok(near(8e6 * math.pi * 0.06 ** 3 / 32 / 0.3 / g, 57.6, 0.2), "57.6")

H("T3 Wheel and axle and windlass (original Example 3)")
ma = 0.40 / 0.10; print("MA =", ma); ok(ma == 4, "4")
rope = 20; print("ideal handle force kgf =", rope / ma, " with +10 and +20 percent:", rope / ma * 1.1, rope / ma * 1.2)
ok(near(rope / ma * 1.2, 6.0, 1e-9), "6.0")
print("handle turns to raise 10 m of rope on a 0.10 m radius drum (no rope build-up):", round(10 / (2 * math.pi * 0.10), 2))
print("handle travel per metre of bucket: ", round(2 * math.pi * 0.40 / (2 * math.pi * 0.10), 2), "m")
print("each rope layer on the drum of rope dia 15 mm raises radius; MA at 3rd layer", round(0.40 / (0.10 + 2 * 0.015), 2))

H("T4 Ramp (original Example 4) and rolling a barrel")
rise, length = 1.0, 3.0; s = rise / length; c = math.sqrt(1 - s * s)
print("sin", round(s, 4), "cos", round(c, 4), "angle deg", round(math.degrees(math.asin(s)), 2))
ok(near(c, 0.9428, 1e-4), "cos .943")
print("frictionless pull kgf", round(200 * s, 1)); ok(near(200 * s, 66.67, 0.01), "66.7")
slide = 200 * (s + 0.4 * c); print("sliding mu 0.4 kgf", round(slide, 1)); ok(near(slide, 142.1, 0.1), "142")
print("sliding stays put on the ramp (no pull) if mu > tan(theta):", round(s / c, 4), "so mu 0.4 holds; a ROLLING barrel has no such hold")
print("parbuckle: half of W sin theta kgf =", round(100 * s, 1))
print("table: pull (kgf) for 200 kg on ramps of length 2,3,4,6 m for rise 1 m, mu 0 / 0.1 / 0.4")
for Lr in (2, 3, 4, 6):
    sr = 1 / Lr; cr = math.sqrt(1 - sr * sr)
    print(f"  length {Lr} m: " + "  ".join(f"mu {mu}: {200*(sr+mu*cr):6.1f}" for mu in (0, 0.1, 0.4)) + f"   parbuckle (mu 0) {100*sr:5.1f}")
print("work to lift 200 kg 1 m (ideal) J =", round(200 * g * 1.0, 0), " work by sliding on the 3 m ramp J =", round(slide * g * 3.0, 0), " i.e. efficiency", round(200 / (slide * 3), 3))
ok(near(200 / (slide * 3), 0.469, 0.002), "eff 47%")
print("rope anchor at the ramp top carries the other half too, kgf:", round(100 * s, 1))

H("T5 Wedge and screw (original Example 5)")
print("wedge 300 mm long, 40 mm thick: ideal MA", 300 / 40, "; half angle deg", round(math.degrees(math.atan(20 / 300)), 2))
phi = math.degrees(math.atan(0.3)); print("friction angle mu 0.3 (ASSUMED wood on wood):", round(phi, 2), "deg: wedge stays in if half angle <", round(phi, 2))
p = 0.005; r = 0.3; ma_s = 2 * math.pi * r / p; print("screw MA =", round(ma_s, 1)); ok(near(ma_s, 377, 0.2), "377")
print("20 kgf push ideal kgf", round(20 * ma_s, 0)); ok(near(20 * ma_s, 7540, 2), "7540")
print("losses 70-90 percent -> kgf", round(20 * ma_s * 0.1, 0), "to", round(20 * ma_s * 0.3, 0))
def torque_per_force(dm, pitch, mu, muc=0.0, rc=0.0):
    l = pitch  # single start
    return (dm / 2) * (l + math.pi * mu * dm) / (math.pi * dm - mu * l) + muc * rc
dm = 0.040; l = 0.005
print("lead angle deg (dm 40 mm, pitch 5 mm):", round(math.degrees(math.atan(l / (math.pi * dm))), 2), "; self-locking while mu > tan(lead) =", round(l / (math.pi * dm), 4))
print("efficiency = F p /(2 pi T): square thread, raising (formula recalled from standard machine-design texts; not re-derived from a source here)")
for mu, muc, rc in ((0.10, 0, 0), (0.15, 0, 0), (0.25, 0, 0), (0.10, 0.10, 0.02), (0.15, 0.15, 0.02), (0.25, 0.25, 0.02)):
    tf = torque_per_force(dm, l, mu, muc, rc); e = (l / (2 * math.pi)) / tf
    F = 20 * g * 0.30 / tf
    print(f"  mu thread {mu:.2f} collar {muc:.2f}: T/F {tf*1000:6.3f} N m per kN, efficiency {e*100:5.1f} %, axial force from 20 kgf at 0.30 m: {F/g:7.0f} kgf")
e1 = (l / (2 * math.pi)) / torque_per_force(dm, l, 0.15); e2 = (l / (2 * math.pi)) / torque_per_force(dm, l, 0.15, 0.15, 0.02)
ok(near(e1, 0.208, 0.002), "20.8"); ok(near(e2, 0.1167, 0.002), "11.7")
ok(0.10 < e2 < 0.30 and 0.10 < e1 < 0.30, "inside the original 10-30 percent band")
Fax = 20 * g * 0.30 / torque_per_force(dm, l, 0.15, 0.15, 0.02)
print("axial force with collar friction kgf", round(Fax / g, 0))
print("nut length so thread-flank bearing pressure <= ASSUMED 2 MPa (wood on wood), outer 40, root 30 mm, 5 mm pitch")
area_turn = math.pi / 4 * (0.040 ** 2 - 0.030 ** 2)
for Fk in (800, 1500):
    turns = Fk * g / (2e6 * area_turn); print(f"  load {Fk} kgf: area per turn {area_turn*1e6:.0f} mm2, turns {turns:.1f}, nut length {turns*5:.0f} mm")
print("screw core stress at 1500 kgf, 30 mm root: MPa", round(1500 * g / (math.pi / 4 * 0.03 ** 2) / 1e6, 1), "against softwood 4-6")

H("T6 Pulleys: tackle with sheave efficiency eta; W = F (eta + eta^2 + ... + eta^n) for lead over a fixed sheave")
def tackle(n, eta): return sum(eta ** k for k in range(1, n + 1))
print("Example 6: W 200 kgf, n = 4")
for eta in (1.0, 0.95, 0.92, 0.90, 0.85):
    S = tackle(4, eta); Fh = 200 / S
    print(f"  eta {eta:.2f}: effort {Fh:6.1f} kgf, efficiency {S/4*100:5.1f} %, rope pulled for 1 m lift 4 m, work in {Fh*g*4:6.0f} J vs out {200*g:6.0f} J")
ok(near(200 / tackle(4, 0.95), 56.74, 0.02), "56.7")
ok(near(200 / tackle(4, 0.90), 64.62, 0.02), "64.6")
ok(60 <= 200 / tackle(4, 0.92) <= 65, "original 60-65 corresponds to eta 0.90-0.93")
print("effort for 200 kgf by number of parts (rows) at eta 0.95 0.90 0.85, then efficiency %:")
for n in (1, 2, 3, 4, 5, 6, 8):
    print(f"  n={n}: " + "  ".join(f"{200/tackle(n,e):6.1f}" for e in (0.95, 0.90, 0.85)) + "   efficiency% " + "  ".join(f"{tackle(n,e)/n*100:5.1f}" for e in (0.95, 0.90, 0.85)))
ok(near(tackle(6, 0.9) / 6, 0.7029, 2e-4), "70 percent")
print("load on the overhead anchor = W + F: ", round(200 + 200 / tackle(4, 0.92), 1), "kgf (eta 0.92)")
print("power at 0.4 m/s rope speed (0.1 m/s lift), F 61.3 kgf ->", round(200 / tackle(4, .92) * g * 0.4, 0), "W vs 75 W sustained person")
print("Alternative rig: the hauling part comes off the MOVING block (so it also supports): W = F (1 + eta + ... + eta^(n-1))")
for eta in (0.95, 0.92, 0.90):
    S2 = sum(eta ** k for k in range(0, 4)); print(f"  n=4 eta {eta}: effort {200/S2:5.1f} kgf (lead over extra fixed sheave: {200/tackle(4,eta):5.1f})")
ok(near(200 / sum(0.92 ** k for k in range(0, 4)), 56.41, 0.02), "56.4")
print("Test of a tackle with weights: F_up = W/S, F_down = W/S' where S' = sum eta^-k")
for eta in (0.95, 0.90, 0.85):
    Su = tackle(4, eta); Sd = sum(eta ** -k for k in range(1, 5))
    Fup = 200 / Su; Fdn = 200 / Sd
    gm = math.sqrt(Fup * Fdn); print(f"  eta {eta}: F_up {Fup:5.1f}, F_down {Fdn:5.1f}, geometric mean {gm:5.2f} (ideal 50.0), error {100*(gm-50)/50:+5.2f} %, efficiency from sqrt(Fdown/Fup) {math.sqrt(Fdn/Fup)*100:5.1f} % (true {Su/4*100:5.1f} %)")
    ok(abs(gm - 50) / 50 < 0.02, "geometric mean within 2 percent")
print("F_down at eta 0.90:", round(200 / sum(0.9 ** -k for k in range(1, 5)), 1), "kgf: below that pull the load runs down; a tackle never holds a load by friction alone")

H("T7 Capstan T_load = T_hold e^(mu theta) (original Example 16 and Experiment 10)")
def hold(Tl, mu, turns): return Tl / math.exp(mu * 2 * math.pi * turns)
print("one turn mu 0.4: e^x =", round(math.exp(0.4 * 2 * math.pi), 2), "hold", round(hold(500, .4, 1), 1))
print("two turns:", round(math.exp(0.4 * 4 * math.pi), 1), "hold", round(hold(500, .4, 2), 2))
ok(near(math.exp(0.4 * 2 * math.pi), 12.35, 0.01), "12.3-12.4"); ok(near(math.exp(0.4 * 4 * math.pi), 152.4, 0.1), "152")
print("hold force (kgf) for a 500 kgf load by turns and by mu")
print("  turns:      " + "".join(f"{t:9.1f}" for t in (0.5, 1, 1.5, 2, 3)))
for mu in (0.15, 0.2, 0.3, 0.4, 0.5):
    print(f"  mu {mu:4.2f}: " + "".join(f"{hold(500, mu, t):9.2f}" for t in (0.5, 1, 1.5, 2, 3)))
print("two turns at the dry value 0.4 gives 3.3 kgf; wet/greasy mu 0.15:", round(hold(500, .15, 2), 1), "kgf - a factor", round(hold(500, .15, 2) / hold(500, .4, 2), 1), "more")
ok(near(hold(500, .15, 2) / hold(500, .4, 2), math.exp((0.4 - 0.15) * 4 * math.pi), 1e-6), "ratio")
print("turns needed to hold 500 kgf with a 10 kgf pull by mu:")
for mu in (0.15, 0.2, 0.3, 0.4, 0.5):
    t = math.log(50) / (mu * 2 * math.pi); print(f"  mu {mu:.2f}: {t:.2f} turns")
print("Experiment 10: 10 kg held by 3 kg over half turn: mu =", round(math.log(10 / 3) / math.pi, 3)); ok(near(math.log(10 / 3) / math.pi, 0.3833, 5e-4), "0.383")
for dw in (0.25, 0.5):
    print(f"  holding weight uncertain +-{dw} kg: mu from {math.log(10/(3+dw))/math.pi:.3f} to {math.log(10/(3-dw))/math.pi:.3f}")
print("heat while a rope slips: power = (T_load - T_hold) x speed; 500 kgf, 2 turns mu 0.4")
for v in (0.05, 0.1, 0.3):
    print(f"   speed {v} m/s: {(500-3.28)*g*v:6.0f} W; lowering 3 m takes {3/v:5.0f} s, total heat {(500-3.28)*g*3/1000:.1f} kJ")
print("e^x by hand: e^2.5 = 12.1825; e^2.513 = 12.1825 x (1 + 0.013 + 0.013^2/2) =", round(12.1825 * (1 + 0.013 + 0.013 ** 2 / 2), 3), "exact", round(math.exp(2.513), 3)); ok(near(12.1825 * math.exp(0.013), math.exp(2.513), 1e-3), "e^2.513")

H("T8 Gears and belts (original Example 17)")
w1 = 5 * 2 * math.pi / 60; print("omega 5 rpm =", round(w1, 4), " torque from 290 W =", round(290 / w1, 1)); ok(near(290 / w1, 553.9, 0.2), "554")
w2 = 100 * 2 * math.pi / 60; print("omega 100 rpm =", round(w2, 3), " torque =", round(290 / w2, 2)); ok(near(290 / w2, 27.69, 0.02), "27.7")
print("stages 48:12 = ", 48 / 12, " 60:12 =", 60 / 12, " total", 48 / 12 * 60 / 12, " -> rpm", 5 * 20); ok(48 / 12 * 60 / 12 == 20, "20")
print("with 0.90 per stage (two stages): power at stone =", round(290 * 0.81, 1), " torque =", round(290 * 0.81 / w2, 2), " ; by torque chain 554 x 0.81 / 20 =", round(553.9 * 0.81 / 20, 2))
ok(near(290 * 0.81 / w2, 553.9 * 0.81 / 20, 0.1), "consistent")
print("intermediate shaft: rpm", 5 * 4, " torque", round(553.9 * 0.9 / 4, 1), "N m")
print("Tooth geometry with ASSUMED circular pitch p = 40 mm: D = N p / pi")
p1 = 0.040
for N in (12, 48):
    print(f"  N {N}: pitch diameter {N*p1/math.pi*1000:6.1f} mm")
D48 = 48 * p1 / math.pi; D12 = 12 * p1 / math.pi
print("  centre distance of stage 1:", round((D48 + D12) / 2 * 1000, 1), "mm")
Ft = 553.9 / (D48 / 2); print("  tangential tooth force at the waterwheel gear:", round(Ft, 0), "N =", round(Ft / g, 0), "kgf")
b = 0.060; t = p1 / 2; h = 0.7 * p1
for sh in (1, 2):
    sig = 6 * (Ft / sh) * h / (b * t * t)
    print(f"  cog as a cantilever (width {b*1000:.0f}, root thickness {t*1000:.0f}, height {h*1000:.0f} mm), {sh} tooth(teeth) sharing: bending stress {sig/1e6:5.1f} MPa vs oak 8-12 (original Table 5.1)")
sig1 = 6 * Ft * h / (b * t * t); ok(near(sig1 / 1e6, 12.7, 0.1), "12.7")
bneed = 6 * Ft * h / (8e6 * t * t); print("  face width needed for 8 MPa with one tooth carrying all:", round(bneed * 1000, 0), "mm")
print("Belt: 600 mm at 30 rpm drives 150 mm:", 30 * 600 / 150, "rpm; belt speed", round(math.pi * 0.6 * 0.5, 3), "m/s"); ok(near(math.pi * 0.6 * 0.5, 0.942, 0.001), "0.94")
C = 1.5; Dd = 0.6; dd = 0.15
wrap = math.pi - 2 * math.asin((Dd - dd) / (2 * C)); Lb = 2 * C + math.pi * (Dd + dd) / 2 + (Dd - dd) ** 2 / (4 * C)
print("belt, centre distance 1.5 m: wrap on small pulley rad", round(wrap, 3), "deg", round(math.degrees(wrap), 1), "; belt length m", round(Lb, 3))
print("  tension ratio e^(mu wrap) at mu 0.3 (ASSUMED leather on wood):", round(math.exp(0.3 * wrap), 2), "; net pull = T1 (1 - 1/ratio) =", round(1 - 1 / math.exp(0.3 * wrap), 3), "T1")
ok(near(Lb, 4.2119, 0.001), "belt length")
print("  open belt with centre distance 0.6 m: wrap on small pulley", round(math.degrees(math.pi - 2 * math.asin((Dd - dd) / (2 * 0.6))), 1), "deg (too close)")
print("  with max T1 of 20 kgf (ASSUMED), net pull", round(20 * g * (1 - 1 / math.exp(0.3 * wrap)), 1), "N, power at 0.94 m/s", round(20 * g * (1 - 1 / math.exp(0.3 * wrap)) * 0.942, 1), "W")

H("T9 Bearings (original Example 27)")
Fj = 9810.0
for L_ in (0.10, 0.15):
    print(f"journal 80 x {L_*1000:.0f} mm: pressure {Fj/(0.08*L_)/1e6:.3f} MPa")
ok(near(Fj / (0.08 * 0.10) / 1e6, 1.226, 0.001), "1.23"); ok(near(Fj / (0.08 * 0.15) / 1e6, 0.8175, 0.001), "0.82")
tq = 0.1 * Fj * 0.04; print("friction torque per journal", round(tq, 1), "total", round(2 * tq, 1), "of 553.9: ", round(2 * tq / 553.9 * 100, 1), "%"); ok(near(2 * tq, 78.5, 0.1), "78")
print("friction power at 5 rpm:", round(2 * tq * w1, 1), "W of 290 =", round(2 * tq * w1 / 290 * 100, 1), "%; per journal heat", round(tq * w1, 1), "W")
print("loss fraction by mu and shaft radius (two journals of 1000 kg each, wheel torque 553.9):")
for mu in (0.05, 0.1, 0.2, 0.4):
    print(f"  mu {mu:4.2f}: " + "  ".join(f"r={r*1000:.0f} mm: {2*mu*Fj*r/553.9*100:5.1f} %" for r in (0.02, 0.03, 0.04, 0.05)))
print("dry hardwood mu 0.4, r 40 mm:", round(2 * 0.4 * Fj * 0.04 / 553.9 * 100, 1), "% (original: over half)"); ok(2 * 0.4 * Fj * 0.04 / 553.9 > 0.5, ">50")
print("sliding speed at journal surface at 5 rpm, r 40 mm:", round(w1 * 0.04, 4), "m/s")
print("shortest journal for pressure limit 1.0 MPa at d 80 mm:", round(Fj / (1e6 * 0.08) * 1000, 0), "mm")

H("T10 Energy, work, power (original section 4)")
print("stone", 100 * g * 2, "J"); ok(near(100 * g * 2, 1962, 0.1), "1962")
print("cart", 0.5 * 50 * 4, "J"); ok(0.5 * 50 * 4 == 100, "100")
Ew = 400 * g * 10; print("village water", Ew, "J = ", round(Ew / 1e6, 4), "MJ; at 75 W:", round(Ew / 75, 0), "s =", round(Ew / 75 / 60, 1), "min"); ok(near(Ew, 39240, 1), "39240"); ok(near(Ew / 75 / 60, 8.72, 0.01), "8.7 min")
print("20 L: ", 20 * g * 10, "J; at 75 W", round(20 * g * 10 / 75, 1), "s"); ok(near(20 * g * 10 / 75, 26.2, 0.05), "26 s")
I = 20 * 0.3 ** 2; w = 60 * 2 * math.pi / 60; E = 0.5 * I * w * w; print("flywheel I", I, "omega", round(w, 3), "E", round(E, 2), "J; rim speed", round(w * 0.3, 2), "m/s"); ok(near(E, 35.53, 0.02), "35.5")
print("hoop stress of a thin ring rho v^2 (formula recalled; no spokes, no joints): wood 700 kg/m3 at 15 m/s:", round(700 * 15 ** 2 / 1e6, 3), "MPa; cast iron 7200 at 15 m/s:", round(7200 * 15 ** 2 / 1e6, 2), "MPa")
print("rim speed 15 m/s: rpm on a 0.3 m radius ring", round(15 / 0.3 * 60 / (2 * math.pi), 0), "; on a 1 m radius wheel", round(15 / 1.0 * 60 / (2 * math.pi), 0))
print("Flywheel size: I = dE / (Cs omega^2). dE ASSUMED 12 J, Cs 0.10, 120 rpm:")
w120 = 120 * 2 * math.pi / 60; I_ = 12 / (0.10 * w120 ** 2); print("  I =", round(I_, 3), "kg m2; ring radius 0.3 m mass", round(I_ / 0.09, 1), "kg; radius 0.45 m", round(I_ / 0.2025, 1), "kg")
ok(near(I_, 0.760, 0.002), "I .76")
print("Falling ram: 100 kg dropped 2 m: v =", round(math.sqrt(2 * g * 2), 2), "m/s; average force over a 20 mm stop:", round(100 * g * 2 / 0.02 / 1000, 1), "kN =", round(100 * g * 2 / 0.02 / g, 0), "kgf; over 200 mm:", round(100 * g * 2 / 0.2 / g, 0), "kgf")
print("Speed doubles, energy x4: cart 50 kg at 4 m/s", 0.5 * 50 * 16, "J; stopping in 0.5 m takes", 0.5 * 50 * 16 / 0.5, "N =", round(0.5 * 50 * 16 / 0.5 / g, 0), "kgf")
print("A weight clock: 10 kg falling 1.5 m in 24 h: energy", round(10 * g * 1.5, 1), "J, mean power", round(10 * g * 1.5 / 86400 * 1000, 2), "mW")
print("A worker day: 75 W x 8 h =", round(75 * 8 * 3600 / 1e6, 3), "MJ; food energy at ASSUMED muscle efficiency 25 and 20 %:", round(75 * 8 * 3600 / 0.25 / 4184, 0), "to", round(75 * 8 * 3600 / 0.20 / 4184, 0), "kcal (efficiency unverified)")
print("Stone 235 W equals", round(235 / 75, 1), "people at 75 W; a horse at 650 W equals", round(650 / 75, 1), "people")
print("Chain efficiency: wheel 0.60 (ASSUMED) x gears 0.81 x bearings 0.86 x belt 0.95 =", round(.6 * .81 * .86 * .95, 3))

H("T11 Consistency with the original's own rules")
print("Screw press 1500 kgf, 30 mm root: stress", round(1500 * g / (math.pi / 4 * 0.03 ** 2) / 1e6, 1), "MPa; softwood compression working stress 4-6")
print("Tackle anchor: W + F =", round(200 + 200 / tackle(4, 0.92)), "kgf; use 2x for jerking pulls")

H("T12 Exercises (answers)")
print("E1 effort", round(300 * 0.2 / 2.2, 2), "kgf"); ok(near(300 * 0.2 / 2.2, 27.27, 0.01), "E1")
print("E2 MA", round(0.35 / 0.08, 3), "handle force", round(25 / (0.35 / 0.08) * 1.15, 2), "kgf"); ok(near(25 / (0.35 / 0.08) * 1.15, 6.571, 0.01), "E2")
s3 = 0.8 / 4; c3 = math.sqrt(1 - s3 ** 2); print("E3 sliding", round(300 * (s3 + 0.3 * c3), 1), "kgf; parbuckle", round(150 * s3, 1)); ok(near(300 * (s3 + 0.3 * c3), 148.2, 0.1), "E3")
print("E4 effort", round(150 / tackle(4, 0.9), 1), "kgf; rope", 4 * 2.5, "m"); ok(near(150 / tackle(4, .9), 48.46, 0.02), "E4")
print("E5 hold at mu 0.3:", round(hold(300, .3, 1.5), 2), "kgf; at mu 0.15:", round(hold(300, .15, 1.5), 2))
print("E6 ratio 15 = 3 x 5; torque wheel", round(150 / (4 * 2 * math.pi / 60), 1), "shaft", round(150 / (60 * 2 * math.pi / 60), 2)); ok(near(150 / (4 * 2 * math.pi / 60), 358.1, 0.2), "E6")
print("E7 ideal", round(15 * 2 * math.pi * 0.25 / 0.008, 0), "kgf; at 15 percent", round(15 * 2 * math.pi * 0.25 / 0.008 * .15, 0)); ok(near(15 * 2 * math.pi * 0.25 / 0.008, 2945, 1), "E7")
print("E8 J", round(30 * g * 12, 0), "; s at 75 W", round(30 * g * 12 / 75, 1)); ok(near(30 * g * 12 / 75, 47.1, 0.05), "E8")

print(f"\nSUMMARY: {PASS} checks passed, {FAIL} failed")
