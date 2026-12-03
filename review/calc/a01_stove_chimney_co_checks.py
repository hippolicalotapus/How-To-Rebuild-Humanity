"""A01 Ch4 stove, chimney and carbon-monoxide safety: calculations.
Run: python3 review/calc/a01_stove_chimney_co_checks.py   (exit 1 if any check fails)
SOURCED (web, read 2026-12-04): Health Canada residential CO guideline 25 ppm (1 h), 10 ppm (24 h);
UL 2034 alarm response 70 ppm 60-240 min, 150 ppm 10-50 min, 400 ppm 4-15 min; NFPA 211 '3-2-10' chimney termination.
TEXTBOOK (not re-checked): g 9.80665, R 8.314 J/molK, M air 0.02896 kg/mol, O2 in air 20.95 % by volume.
ASSUMED (flagged unverified in chapter): dry wood C 50 %, H 6 %, O 43 %, ash 1 % by mass; excess air factors; loss
coefficients; spill and CO fractions in the CO scenario; Haldane constant M = 220; discharge coefficient 0.6."""
import math, sys
fails = 0
def chk(n, g, w, t):
    global fails
    ok = abs(g - w) <= t
    print(("PASS " if ok else "FAIL ") + f"{n}: got {g:.5g} want {w:.5g} +/-{t}")
    fails += (not ok)
G, R, MA = 9.80665, 8.314, 0.02896
def K(c): return c + 273.15
def rho(p, T): return p * MA / (R * T)                      # kg/m3, air-like gas
def draft(H, To_c, Ti_c, p=101325.0):                       # Pa
    return p * MA * G / R * H * (1 / K(To_c) - 1 / K(Ti_c))

print("== T1 draft constant and table (p = 101325 Pa) ==")
c0 = 101325 * MA * G / R
print(f"constant p*M*g/R = {c0:.1f} Pa*K/m")
chk("constant", c0, 3462, 2)
d = draft(4, -20, 150); chk("worked: H=4 m, To=-20, Ti=150 -> Pa", d, 4*c0*(1/253.15-1/423.15), 1e-9)
print(f"worked example draft H=4 m, -20 C out, 150 C flue mean: {d:.2f} Pa")
print("Draft Pa, Ti=150 C, columns To = -30 -20 -10 0 +15 C")
for H in (3, 4, 5, 6, 8):
    print(f"H={H} m: " + "  ".join(f"{draft(H,To,150):6.1f}" for To in (-30,-20,-10,0,15)))
print("Draft Pa at H=4 m, To=-20 C, by mean flue temp 60 90 120 150 200 250:")
print("  ".join(f"{draft(4,-20,Ti):6.1f}" for Ti in (60,90,120,150,200,250)))
p_edm = 101325 * math.exp(-668 / 8434)                       # isothermal barometric, scale height ~8.4 km (assumed)
print(f"Edmonton-elevation (668 m) p approx {p_edm:.0f} Pa; draft there H=4,-20,150: {draft(4,-20,150,p_edm):.2f} Pa ({draft(4,-20,150,p_edm)/d*100:.1f} % of sea level)")
print(f"cold-start reverse: flue at 0 C, outside -20 C, H=4: {draft(4,-20,0):.2f} Pa; flue at -20 gives {draft(4,-20,-20):.2f}")
se = draft(1, -30, 20)
print(f"house stack effect per metre of height difference, -30 C out / 20 C in: {se:.2f} Pa/m")
chk("house stack effect Pa/m", se, 2.43, 0.02)

print("\n== T2 combustion air and flue gas ==")
C, Hh, O, ash = 0.50, 0.06, 0.43, 0.01
o2 = C/12.011 + Hh/4/1.008 - O/31.998                        # kmol O2 per kg dry wood
air_kmol = o2 / 0.2095; air_kg = air_kmol * 28.96
print(f"stoich O2 {o2:.5f} kmol/kg dry; stoich air {air_kmol:.4f} kmol = {air_kg:.2f} kg per kg dry wood")
chk("stoich air kg/kg dry", air_kg, 5.96, 0.05)
def flue_mass(w, lam):                                       # kg flue gas per kg wet wood (air + dry fuel + water - ash)
    dry = 1 - w
    return lam * air_kg * dry + dry * (1 - ash) + w
def burn(b_kg_h, w, lam, Tf_c, p=101325.0):
    air = lam * air_kg * (1 - w) * b_kg_h                    # kg/h room air consumed
    fg = flue_mass(w, lam) * b_kg_h                          # kg/h flue gas
    q_air = air / rho(p, 293.15)                             # m3/h of room air at 20 C
    q_fg = fg / 3600 / rho(p, K(Tf_c))                       # m3/s at flue temp
    return air, fg, q_air, q_fg
print("w=0.20; lambda=2.0 (assumed); mean flue 150 C. burn kg/h -> air kg/h, air m3/h at 20 C, flue m3/s")
for b in (1, 2, 3, 5):
    a, f, qa, qf = burn(b, 0.2, 2.0, 150)
    print(f"{b} kg/h: {a:6.1f} kg/h  {qa:6.1f} m3/h  {qf:.4f} m3/s")
a3, f3, qa3, qf3 = burn(3, 0.2, 2.0, 150)
chk("3 kg/h room air m3/h", qa3, 3*2.0*air_kg*0.8/rho(101325,293.15), 1e-9)
V_room = 40.0
print(f"3 kg/h consumes {qa3:.1f} m3/h = {qa3/V_room:.2f} room volumes per hour in a {V_room:.0f} m3 room")
print("lambda sensitivity at 3 kg/h (1.5, 2, 3, 4): air m3/h " + ", ".join(f"{burn(3,0.2,l,150)[2]:.1f}" for l in (1.5,2,3,4)))
print("\nFlue velocity m/s for 3 kg/h, flue 150 C, by diameter (mm) 100 125 150 200:")
for Dmm in (100, 125, 150, 200):
    A = math.pi*(Dmm/1000)**2/4
    print(f"  D={Dmm} mm A={A*1e4:.1f} cm2 v={qf3/A:.2f} m/s")
# draft balance: net = draft - losses. losses = (K + f*L/D) * rho*v^2/2
def balance(H, To, Ti, D_mm, b, w=0.2, lam=2.0, Ktot=3.0, f=0.03, Lfac=1.0):
    A = math.pi*(D_mm/1000)**2/4
    _, _, _, q = burn(b, w, lam, Ti)
    v = q / A
    dp_loss = (Ktot + f * (H*Lfac) / (D_mm/1000)) * rho(101325, K(Ti)) * v*v/2
    return draft(H, To, Ti), dp_loss, v
print("\nDraft balance, H=4 m, To=-20 C, Ti=150 C, Ktot=3, f=0.03 (ASSUMED), draft - loss = margin Pa")
for D in (100, 125, 150, 200):
    for b in (1.5, 3, 5):
        dr, ls, v = balance(4, -20, 150, D, b)
        print(f"  D={D} b={b} kg/h: draft {dr:5.2f}  loss {ls:5.2f}  margin {dr-ls:5.2f}  v {v:.2f} m/s")
dr, ls, v = balance(4, -20, 150, 150, 3); chk("balance D150 b3 margin positive", dr-ls > 0, True, 0)
print("\nWarm-flue test: margin at D=150, b=3, H=4 vs flue temp (To=-20):")
for Ti in (60, 90, 120, 150, 200):
    dr, ls, v = balance(4, -20, Ti, 150, 3)
    print(f"  Ti={Ti}: draft {dr:5.2f} loss {ls:5.2f} margin {dr-ls:5.2f}")

print("\n== T3 makeup air opening area ==")
def open_area_cm2(q_m3_h, dP, Cd=0.6, T=293.15):
    v = math.sqrt(2*dP/rho(101325, T))
    return q_m3_h/3600/(Cd*v)*1e4
for dP in (1, 2, 4):
    print(f"dP={dP} Pa, 3 kg/h burn ({qa3:.1f} m3/h): open area {open_area_cm2(qa3, dP):.0f} cm2")
A2 = open_area_cm2(qa3, 2); print(f"2 Pa: equivalent round diameter {math.sqrt(4*A2/math.pi/1e4)*100:.1f} cm")
print(f"window cracked 2 cm x 90 cm wide = {2*90} cm2")
chk("open area 2 Pa", A2, 3.0*2*air_kg*0.8/rho(101325,293.15)/3600/(0.6*math.sqrt(4/rho(101325,293.15)))*1e4, 1e-6)

print("\n== T4 chimney termination geometry (3-2-10, metric 0.9 / 0.6 / 3 m) ==")
rise_run = 0.5                                              # 6:12 pitch
print("Pipe passes roof at horizontal distance d (m) from the ridge, pitch 6:12; ridge height above penetration = d*0.5")
for dd in (0.5, 1.0, 2.0, 3.0, 4.0, 6.0):
    ridge = dd*rise_run
    need = max(0.9, ridge + 0.6) if dd <= 3.0 else 0.9
    print(f"  d={dd:3.1f} m: ridge {ridge:.2f} m above penetration; pipe length above penetration >= {need:.2f} m")
chk("d=2 need", max(0.9, 2*0.5+0.6), 1.6, 1e-12)
print("Imperial: 3 ft = 0.914 m, 2 ft = 0.610 m, 10 ft = 3.048 m (conversions exact via 0.3048)")
chk("3 ft m", 3*0.3048, 0.9144, 1e-4)

print("\n== T5 CO in a room (single well-mixed zone) ==")
def co_ppm(t_h, gen_m3_h, V, ach):
    c = gen_m3_h/(V*ach) * (1 - math.exp(-ach*t_h))
    return c*1e6
# scenario: damped-down stove, burn 1 kg/h, flue gas CO fraction 2 % (illustrative), spill fraction 5 % (illustrative)
b, w, lam = 1.0, 0.2, 1.2
fg_kg = flue_mass(w, lam) * b
fg_m3_h_20 = fg_kg / rho(101325, 293.15)
co_frac, spill = 0.02, 0.05
gen = fg_m3_h_20 * co_frac * spill                          # m3 CO per hour entering the room
print(f"ILLUSTRATIVE scenario: 1 kg/h smouldering (lambda 1.2), flue gas {fg_m3_h_20:.2f} m3/h at 20 C-equivalent, CO 2 %, spill 5 % -> CO {gen*1000:.1f} L/h")
V = 40.0
print(f"room {V:.0f} m3. ppm CO after 0.5 1 2 4 8 h")
for ach in (0.1, 0.2, 0.5, 1.0, 2.0):
    print(f"  ACH {ach}: " + "  ".join(f"{co_ppm(t,gen,V,ach):7.1f}" for t in (0.5,1,2,4,8)) + f"   steady {gen/(V*ach)*1e6:7.1f}")
chk("steady state ach 0.5", gen/(V*0.5)*1e6, gen*1e6/20, 1e-9)
def t_to(ppm, gen, V, ach):
    ss = gen/(V*ach)*1e6
    return None if ss <= ppm else -math.log(1 - ppm/ss)/ach
print("hours to reach 25 / 70 / 150 / 400 ppm:")
for ach in (0.1, 0.2, 0.5, 1.0):
    print(f"  ACH {ach}: " + "  ".join(("never" if (t:=t_to(p,gen,V,ach)) is None else f"{t:5.2f}") for p in (25,70,150,400)))
print("Haldane equilibrium COHb (M=220 ASSUMED, O2 20.9 %), upper bound reached only after many hours of constant exposure:")
for ppm in (10, 25, 35, 70, 150, 400, 800):
    r = 220 * (ppm*1e-6)/0.209; print(f"  {ppm:4d} ppm -> {r/(1+r)*100:5.1f} %")
r = 220*100e-6/0.209; chk("COHb eq 100 ppm", r/(1+r)*100, 9.5, 0.1)
print("\nppm <-> mg/m3 at 25 C (CO 28.01 g/mol): 25 ppm =", round(25*28.01/24.45, 1), "mg/m3 (agrees with the Health Canada 28.6 mg/m3 at 25 C)")

print("\n== T6 improvised manometer (water U-tube) ==")
RHO_W = 1000.0
def pa_from_mm(h_mm): return RHO_W*G*h_mm/1000
def mm_from_pa(pa): return pa/(RHO_W*G)*1000
print("1 mm water column =", round(pa_from_mm(1),2), "Pa")
chk("1 mm water", pa_from_mm(1), 9.81, 0.01)
for pa in (4, 8, 12, 20, 30):
    h = mm_from_pa(pa)
    print(f"  {pa:2d} Pa = {h:5.2f} mm water; inclined tube 1:10 (sin=0.0995) reads {h/0.0995:6.1f} mm along the tube")
chk("12 Pa in mm", mm_from_pa(12), 1.22, 0.01)
print("\n== T7 pipe cross-section ==")
for D in (100, 125, 150, 175, 200): print(f"  D={D} mm: A={math.pi*D*D/4/100:.1f} cm2")
print("\nFAILS:", fails)
sys.exit(1 if fails else 0)
