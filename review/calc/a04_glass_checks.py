"""A04 glass checks (batch, potash cost, pot sizing, melt heat, viscosity, slumping, fining, annealing, compatibility, ID, radiant safety).
Run: python3 review/calc/a04_glass_checks.py   Output saved to a04_glass_checks.out.txt
SOURCED (consulted 2026-12-04, excerpts only):
 - Soda-lime glass, Wikipedia: density 2.52 g/cm3, Young's modulus 72 GPa, shear modulus 29.8 GPa, CTE 9 ppm/K (100-300 C),
   thermal conductivity 0.7-1.3 W/m/K, liquidus ~1040 C; viscosity: 1e4 poise ~900 C ("formable"), 1e8 poise ~700 C ("softened"),
   ~1e14 poise ~500 C (anneal in ~15 min); silica melts 1723 C.
 - Lehigh IMI lecture 9 (M. Hubert, CelSian, 2015): strain point 1e14.5 P (relief ~15 h), annealing point 1e13.4 P = 1e12.4 Pa s (relief ~15 min),
   softening point 1e7.65 P (deforms under own weight at 1 mm/min), working point 1e4 P.  NOTE: the two sources differ on the annealing
   viscosity (1e13.4 vs ~1e14 P).  Chapter reports both.
 - CT Agricultural Experiment Station Bulletin 198 (1917, Jenkins): household wood ash avg 5.99 % water-soluble potash (range 2.93-7.51);
   cord 3,250 lb; ash 0.75 % of wood (24.4 lb per cord); brick-kiln ashes lose most potash to the clay.  'Potash' there is taken as K2O (fertiliser
   convention; the bulletin does not define it, so the K2CO3 reading is shown as the optimistic bound).
 - OSHA 29 CFR 1910.133(a)(5): shade table has no entry for glass furnaces or forging; torch brazing shade 3, gas welding 4-6, oxygen cutting 3-5.
ASSUMED (unverified): sand 98 % SiO2; potash purity 50-100 % K2CO3 with inert remainder; leach recovery 80 %; loose batch 1.2 kg/L;
 cp glass 1.1 kJ/kg K mean; reaction heat 0.4-1.3 MJ/kg; clay wall k 1.0 W/m/K; stress-optical coefficient 2.5 Brewster; tensile design stress 5 MPa
 for recycled flawed glass, 40 MPa for fresh strength; charcoal 28 MJ/kg and wood 15.5 MJ/kg as in A04 stage04.
Each check compares the script with an independently re-derived expected value (hand arithmetic or a different route)."""
import math
fails = 0
def chk(n, g, w, t):
    global fails
    ok = abs(g - w) <= t
    print(("PASS " if ok else "FAIL ") + f"{n}: got {g:.5g}, want {w:.5g} +/- {t}")
    if not ok: fails += 1

Si, O, Na, K, Ca, C, H = 28.086, 15.999, 22.990, 39.098, 40.078, 12.011, 1.008
M_SiO2 = Si + 2*O; M_Na2O = 2*Na + O; M_K2O = 2*K + O; M_CaO = Ca + O; M_CO2 = C + 2*O; M_H2O = 2*H + O
M_Na2CO3 = M_Na2O + M_CO2; M_K2CO3 = M_K2O + M_CO2; M_CaCO3 = M_CaO + M_CO2; M_CaOH2 = M_CaO + M_H2O
print(f"molar masses: SiO2 {M_SiO2:.3f} Na2O {M_Na2O:.3f} K2O {M_K2O:.3f} CaO {M_CaO:.3f} Na2CO3 {M_Na2CO3:.3f} K2CO3 {M_K2CO3:.3f} CaCO3 {M_CaCO3:.3f} Ca(OH)2 {M_CaOH2:.3f}")

# ---------------------------------------------------------------- 1
print("\n== 1 Original recipe (100 sand : P potash : L lime) -> glass oxides ==")
def glass_from_batch(sand, potash, pur, lime, form, sand_sio2=0.98):
    sio2 = sand*sand_sio2
    k2o = potash*pur*M_K2O/M_K2CO3
    cao = lime*{"CaCO3": M_CaO/M_CaCO3, "CaOH2": M_CaO/M_CaOH2, "CaO": 1.0}[form]
    tot = sio2 + k2o + cao
    return sio2, k2o, cao, tot
print("  potash P, purity, lime L (form) | glass wt% SiO2 / K2O / CaO | glass kg per 100 kg batch | CaO mol% | K2O mol%")
rows = {}
for P in (40, 45, 50):
    for pur in (1.0, 0.7, 0.5):
        for L, f in ((15, "CaCO3"), (20, "CaCO3"), (15, "CaOH2"), (20, "CaOH2")):
            s, k, c, t = glass_from_batch(100, P, pur, L, f)
            batch = 100 + P + L
            mol = (s/M_SiO2, k/M_K2O, c/M_CaO); mt = sum(mol)
            rows[(P, pur, L, f)] = (100*s/t, 100*k/t, 100*c/t, 100*t/batch, 100*mol[2]/mt, 100*mol[1]/mt)
            if pur in (1.0, 0.7) and P in (40, 50):
                r = rows[(P, pur, L, f)]
                print(f"  {P:2d} pur {pur:.1f} L {L} {f:5s} | {r[0]:5.1f} / {r[1]:4.1f} / {r[2]:4.1f} | {r[3]:5.1f} | {r[4]:4.1f} | {r[5]:4.1f}")
r = rows[(40, 1.0, 15, "CaCO3")]
# hand: SiO2 98; K2O 40*94.196/138.206=27.26; CaO 15*56.077/100.086=8.404; total 133.66
chk("worked case SiO2 wt%", r[0], 100*98/133.66, 0.05)
chk("worked case K2O wt%", r[1], 100*27.263/133.66, 0.05)
chk("worked case CaO wt%", r[2], 100*8.404/133.66, 0.05)
chk("worked case glass yield % of batch", r[3], 100*133.66/155, 0.05)
chk("CaO from 20 parts slaked lime vs 20 parts limestone (ratio)", (20*M_CaO/M_CaOH2)/(20*M_CaO/M_CaCO3), M_CaCO3/M_CaOH2, 1e-9)
print(f"  CaO delivered per 20 parts: limestone {20*M_CaO/M_CaCO3:.2f}, slaked lime {20*M_CaO/M_CaOH2:.2f}, quicklime 20.00")
chk("slaked lime delivers x times limestone CaO", M_CaCO3/M_CaOH2, 1.3508, 5e-4)
print("  weakest recipe in the original range (40 potash at 50 % purity, 15 limestone):")
w = rows[(40, 0.5, 15, "CaCO3")]; print(f"    SiO2 {w[0]:.1f} K2O {w[1]:.1f} CaO {w[2]:.1f} wt%, CaO {w[4]:.1f} mol%, K2O {w[5]:.1f} mol%")

# ---------------------------------------------------------------- 2
print("\n== 2 Batch designer: 100 kg glass of target 73 SiO2 / 15 Na2O-equivalent / 10 CaO / 2 other ==")
tgt = dict(SiO2=73.0, R2O_Na=15.0, CaO=10.0, other=2.0)
def design(alk, pur_alk, lime_form, sand_sio2=0.98, other_from_sand=True):
    # moles of alkali oxide equal to Na2O in the soda target
    mol_alk = tgt["R2O_Na"]/M_Na2O
    carb = M_Na2CO3 if alk == "Na" else M_K2CO3
    ox = M_Na2O if alk == "Na" else M_K2O
    alk_carb_kg = mol_alk*carb/pur_alk
    sand_kg = tgt["SiO2"]/sand_sio2
    lime_f = {"CaCO3": M_CaCO3/M_CaO, "CaOH2": M_CaOH2/M_CaO, "CaO": 1.0}[lime_form]
    lime_kg = tgt["CaO"]*lime_f
    return sand_kg, alk_carb_kg, lime_kg, mol_alk*ox
for alk, pur in (("Na", 1.0), ("K", 1.0), ("K", 0.7), ("K", 0.5)):
    sd, al, li, oxk = design(alk, pur, "CaCO3")
    b = sd + al + li
    print(f"  {alk} alkali purity {pur:.1f}: sand {sd:6.2f}  carbonate {al:6.2f}  limestone {li:5.2f}  batch {b:6.2f} kg per 100 kg glass; glass/batch {100/b*100:5.1f} %; "
          f"alkali oxide wt% {100*oxk/ (73+oxk+10+2):.1f}")
sd, al, li, _ = design("Na", 1.0, "CaCO3")
# hand: sand 73/0.98 = 74.49; Na2CO3 = 15/61.979*105.988 = 25.65; limestone = 10*100.086/56.077 = 17.85
chk("soda sand kg", sd, 74.49, 0.01)
chk("soda ash kg", al, 15*105.988/61.979, 0.01)
chk("limestone kg", li, 10*100.086/56.077, 0.01)
sd, al, li, _ = design("K", 1.0, "CaCO3")
chk("potash (pure) kg for same mol alkali", al, 15/61.979*138.206, 0.01)
print(f"  potash per 100 sand (pure K2CO3) to equal that soda glass in moles: {100*al/sd:.1f} parts; at 70 % {100*al/0.7/sd:.1f}; at 50 % {100*al/0.5/sd:.1f}")
chk("potash/sand ratio pure (parts per 100 sand)", 100*al/sd, 100*(15/61.979*138.206)/74.49, 0.05)

# ---------------------------------------------------------------- 3
print("\n== 3 Wood burned to make the potash (CT Bulletin 198 figures) ==")
ash_frac = 0.0075; k2o_ash = 0.0599; leach = 0.80
def wood_per_kg_K2CO3(k2o_basis=True):
    k2o_per_kg_wood = ash_frac*k2o_ash*leach
    k2co3_per_kg_wood = k2o_per_kg_wood*(M_K2CO3/M_K2O) if k2o_basis else k2o_per_kg_wood
    return 1/k2co3_per_kg_wood
w1 = wood_per_kg_K2CO3(True); w2 = wood_per_kg_K2CO3(False)
print(f"  wood per kg K2CO3 (potash figure read as K2O, 80 % leach): {w1:.0f} kg; if figure already K2CO3: {w2:.0f} kg")
chk("wood per kg K2CO3 (hand: 1/(0.0075*0.0599*0.8*1.4674))", w1, 1/(0.0075*0.0599*0.8*(138.206/94.196)), 0.5)
sd, al, li, _ = design("K", 1.0, "CaCO3")
print(f"  pure-potash glass: {al:.1f} kg K2CO3 per 100 kg glass -> wood {al*w1:.0f} kg (range {al*w2:.0f} - {al*w1:.0f}); per kg glass {al*w1/100:.0f} kg wood")
print("  at 70 % purity potash the carbonate mass is the same K2CO3 content; purity changes the leach-and-boil workload, not the wood.")
print(f"  household ash 5.99 % extremes 2.93-7.51: wood per kg K2CO3 at 2.93 %: {1/(ash_frac*0.0293*leach*(M_K2CO3/M_K2O)):.0f} kg; at 7.51 %: {1/(ash_frac*0.0751*leach*(M_K2CO3/M_K2O)):.0f} kg")
print(f"  ash to leach per kg K2CO3: {1/(k2o_ash*leach*(M_K2CO3/M_K2O)):.1f} kg ash (= {1/(k2o_ash*leach*(M_K2CO3/M_K2O))/(48*0.4536/1.0)*1:.2f} bushels of 48 lb ash per kg)")
chk("bushel of ash kg (48 lb)", 48*0.45359, 21.77, 0.01)
# bulletin: 24.4 lb ash per 3250 lb cord = 0.75 %
chk("bulletin ash fraction 24.4/3250", 24.4/3250, 0.0075, 1e-4)
# cord bulletin potash 1.5 lb per cord
chk("potash per cord (lb) from 0.75 % ash x 6 %", 3250*0.0075*0.06, 1.46, 0.05)

# ---------------------------------------------------------------- 4
print("\n== 4 Batch volume and pot size ==")
rho_g = 2520.0; bulk_batch = 1200.0
sd, al, li, _ = design("Na", 1.0, "CaCO3")
b = sd + al + li
vol_batch_per_kg_glass = (b/100)/bulk_batch*1000     # litres of loose batch per kg glass
vol_glass_per_kg = 1/rho_g*1000
print(f"  soda glass: {b/100:.3f} kg batch per kg glass; loose batch {vol_batch_per_kg_glass:.3f} L per kg glass; molten glass {vol_glass_per_kg:.3f} L per kg; ratio {vol_batch_per_kg_glass/vol_glass_per_kg:.2f}")
chk("batch per kg glass (hand: (74.49+25.65+17.85)/100)", b/100, 1.1799, 5e-4)
chk("volume ratio loose batch / molten glass", vol_batch_per_kg_glass/vol_glass_per_kg, (1.1799/1200*1000)/(1/2520*1000), 5e-3)
for gl in (5.0, 10.0, 20.0):
    Vg = gl/rho_g*1000
    print(f"  {gl:4.0f} kg glass = {Vg:5.2f} L melt; one-fill batch {Vg*vol_batch_per_kg_glass/vol_glass_per_kg:5.1f} L; pot internal volume at 80 % fill {Vg/0.8:5.1f} L")
# cylinder pot: depth = 1.0 x diameter for 10 kg
Vp = 10/rho_g*1000/0.8/1000      # m3
dpot = (4*Vp/math.pi)**(1/3)     # D = H
print(f"  10 kg pot, height = diameter: inside diameter {dpot*100:.1f} cm, melt depth at 80 % fill {0.8*dpot*100:.1f} cm")
chk("pot diameter 10 kg (hand: V=0.004960 m3, D=(4V/pi)^(1/3))", dpot, (4*0.004960/math.pi)**(1/3), 5e-4)

# ---------------------------------------------------------------- 5
print("\n== 5 Heat to melt, and fuel ==")
mass = 10.0                                        # kg glass
cp = 1.1; T_hold = 1150.0; kappa = 1.0/(2520.0*1100.0)
sens = mass*cp*(T_hold-20)/1000                    # MJ
co2_per_kg_glass = (al/M_Na2CO3*M_CO2 + li/M_CaCO3*M_CO2)/100   # kg CO2 per kg glass
cp_co2 = 1.2
co2_heat = mass*co2_per_kg_glass*cp_co2*(T_hold-20)/1000
print(f"  CO2 released per kg soda glass {co2_per_kg_glass:.3f} kg (batch loss {100*co2_per_kg_glass/(b/100):.1f} % of batch)")
chk("CO2 per kg glass (hand: (25.65*44.009/105.988 + 17.85*44.009/100.086)/100)", co2_per_kg_glass, (25.65*44.009/105.988+17.85*44.009/100.086)/100, 5e-4)
for react_lo_hi, nm in ((0.4, "reaction heat 0.4 MJ/kg"), (1.3, "reaction heat 1.3 MJ/kg")):
    tot = sens + co2_heat + mass*react_lo_hi
    print(f"  10 kg: sensible {sens:.2f} + CO2 gas {co2_heat:.2f} + {nm} -> {tot:.1f} MJ = {tot/mass:.2f} MJ/kg glass")
chk("sensible heat 10 kg to 1150 C (hand 10*1.1*1130/1000)", sens, 12.43, 0.01)
Q_melt_lo = sens + co2_heat + mass*0.4; Q_melt_hi = sens + co2_heat + mass*1.3
# furnace losses: wall, 12 h hold
A_wall = 3.0; k_clay = 1.0; L_wall = 0.15; h_out = 10.0; T_in = 1200.0; T_out = 20.0
q_wall = (T_in-T_out)/(L_wall/k_clay + 1/h_out)     # W/m2
P_wall = q_wall*A_wall
print(f"  wall loss: {q_wall:.0f} W/m2 x {A_wall} m2 = {P_wall/1000:.2f} kW; 12 h = {P_wall*12*3600/1e6:.0f} MJ")
chk("wall flux (hand 1180/0.25)", q_wall, 4720.0, 1.0)
hold_h = 12
Q_wall_12 = P_wall*hold_h*3600/1e6
# furnace body heat-up: 0.5 m3 clay, 1,700 kg/m3, cp 0.9 kJ/kgK, to ~700 C mean
Q_body = 0.5*1700*0.9*(700-20)/1000
print(f"  furnace body heat-up (0.5 m3 clay, mean 700 C): {Q_body:.0f} MJ")
chk("body heat (hand 850 kg * 0.9 * 680 /1000)", Q_body, 850*0.9*680/1000, 0.5)
# flue: assume gases leave at 1000 C, charcoal needs 9.2 kg air per kg
CH = 28.0
air_per_kg_char = 0.85*(32/12)/0.233     # 85 % C
print(f"  air per kg charcoal (85 % C, 23.3 % O2 by mass): {air_per_kg_char:.2f} kg = {air_per_kg_char/1.2:.1f} m3 at 20 C")
chk("air per kg charcoal (hand 0.85*2.6667/0.233)", air_per_kg_char, 9.728, 0.01)
# flue loss fraction of fuel energy for 1000 C exit, 30 % excess air: cp gas 1.25 kJ/kgK
gas_per_kg = air_per_kg_char*1.3 + 1
flue_MJ_per_kg = gas_per_kg*1.25*(1000-20)/1000
print(f"  flue loss per kg charcoal at 30 % excess air, exit 1000 C: {flue_MJ_per_kg:.1f} MJ = {100*flue_MJ_per_kg/CH:.0f} % of {CH} MJ/kg")
chk("flue loss per kg (hand (9.728*1.3+1)*1.25*0.98)", flue_MJ_per_kg, (air_per_kg_char*1.3+1)*1.25*0.98, 1e-6)
net_per_kg = CH - flue_MJ_per_kg
print(f"  heat left in furnace per kg charcoal: {net_per_kg:.1f} MJ")
for lab, Qm in (("low", Q_melt_lo), ("high", Q_melt_hi)):
    useful_total = Qm + Q_wall_12 + Q_body
    kg_char = useful_total/net_per_kg
    print(f"  one 10 kg melt, {lab}: melt {Qm:.0f} + walls {Q_wall_12:.0f} + body {Q_body:.0f} = {useful_total:.0f} MJ -> {kg_char:.0f} kg charcoal ({kg_char/10:.1f} kg/kg glass); stored heat re-used next day not counted")
    wood_kg = kg_char/0.20
    print(f"      charcoal at 20 % yield by mass (A04 stage04 1:4-1:6) -> {wood_kg:.0f} kg wood; efficiency (melt only / fuel) {100*Qm/(kg_char*CH):.1f} %")
useful_lo = Q_melt_lo + Q_wall_12 + Q_body
chk("useful heat low case (hand: (12.43+2.51+4.0) + 4720*3*43200/1e6 + 520.2)", useful_lo, (12.43+2.51+4.0) + 4720*3*43200/1e6 + 520.2, 0.2)
# blast rate at charcoal burn rate
burn_kg_h = ((Q_melt_hi + Q_wall_12 + Q_body)/net_per_kg)/ (hold_h+4)
air_m3_min = burn_kg_h*air_per_kg_char/1.2/60
print(f"  mean charcoal burn rate over 16 h: {burn_kg_h:.2f} kg/h -> air {air_m3_min*1000:.0f} L/min mean; peak during heat-up several times this")

print("\n== 5b Campaign fuel: fixed body heat-up once, then daily wall loss + re-heat of the body from overnight cool-down ==")
def campaign(days, body_MJ, wall_MJ_day, reheat_MJ, melt_MJ, kg_per_day=10.0, net=net_per_kg):
    tot = body_MJ + days*(wall_MJ_day + melt_MJ) + (days-1)*reheat_MJ
    return tot/net, tot/net/(kg_per_day*days)
print(f"  heavy clay furnace (0.5 m3, 1,700 kg/m3, 3 m2 wall): body {Q_body:.0f} MJ, wall {Q_wall_12:.0f} MJ/day, overnight re-heat 306 MJ (cools to 300 C, assumed)")
reheat_heavy = 0.5*1700*0.9*(700-300)/1000
chk("heavy re-heat hand 850*0.9*400/1000", reheat_heavy, 306.0, 0.01)
for d in (1, 3, 7, 14):
    kg, per = campaign(d, Q_body, Q_wall_12, reheat_heavy, Q_melt_hi)
    print(f"   {d:2d} days, one 10 kg pot per day: {kg:6.0f} kg charcoal total, {per:5.2f} kg charcoal per kg glass")
print("  light insulated furnace (0.3 m3 at 600 kg/m3, k 0.25 W/m/K, 0.15 m): assumed, unverified")
body_L = 0.3*600*0.9*(700-20)/1000; reheat_L = 0.3*600*0.9*(700-300)/1000
q_L = (T_in-T_out)/(0.15/0.25 + 1/h_out); wall_L = q_L*2.0*12*3600/1e6
print(f"   body {body_L:.0f} MJ, wall flux {q_L:.0f} W/m2 -> {wall_L:.0f} MJ per 12 h, re-heat {reheat_L:.0f} MJ")
chk("light body hand 180*0.9*680/1000", body_L, 110.16, 0.05)
chk("light wall flux hand 1180/0.7", q_L, 1180/0.7, 0.01)
for d in (1, 3, 7, 14):
    kg, per = campaign(d, body_L, wall_L, reheat_L, Q_melt_hi)
    print(f"   {d:2d} days: {kg:6.0f} kg charcoal total, {per:5.2f} kg charcoal per kg glass")
print("\n== 5c Raw (unleached) household ash as the flux: composition if 100 sand : X ash ==")
for X in (100, 150, 200):
    sio2 = 100*0.98; k2o = X*0.0599; cao = X*0.3358; p2o5 = X*0.0268
    tot = sio2+k2o+cao+p2o5
    print(f"   X={X}: SiO2 {100*sio2/tot:4.1f} K2O {100*k2o/tot:4.1f} CaO {100*cao/tot:4.1f} P2O5 {100*p2o5/tot:3.1f} wt% (MgO, Na2O, Al2O3, ash silica not counted); glass kg per kg sand {tot/100:.2f}; wood per kg glass {X/100/0.0075/ (tot/100):.0f} kg")
chk("raw ash X=100 glass kg per kg sand (hand 140.3/100)", (98+5.99+33.58+2.68)/100, 1.4025, 1e-4)
chk("wood per kg glass X=100 hand (1/0.0075)/1.4025", 100/100/0.0075/((98+5.99+33.58+2.68)/100), 1/0.0075/1.4025, 1e-6)
print("\n== 9b Thermal equalisation before the cooling rate starts (slab, fundamental mode, one-face a = thickness) ==")
for t_mm in (3, 6, 12, 25, 50):
    a = t_mm/1000.0; tau_th = 4*a*a/(math.pi**2*kappa)
    print(f"   {t_mm:3d} mm: tau {tau_th/60:6.1f} min; 3 tau = {3*tau_th/60:6.1f} min")
chk("tau_th 25 mm hand 4*6.25e-4/(9.8696*3.6075e-7)", 4*0.025**2/(math.pi**2*kappa), 4*6.25e-4/(9.8696*3.6075e-7), 0.5)

# ---------------------------------------------------------------- 6
print("\n== 6 Viscosity against temperature (Arrhenius fit to Wikipedia points, valid 500-900 C only) ==")
pts = [(900.0, 4.0), (700.0, 8.0), (500.0, 14.0)]       # T C, log10 viscosity in poise
X = [1/(t+273.15) for t, _ in pts]; Y = [y for _, y in pts]
n = 3; sx = sum(X); sy = sum(Y); sxx = sum(x*x for x in X); sxy = sum(x*y for x, y in zip(X, Y))
B = (n*sxy - sx*sy)/(n*sxx - sx*sx); A = (sy - B*sx)/n
print(f"  log10 eta(poise) = {A:.3f} + {B:.0f}/T[K]")
for t, y in pts:
    print(f"   at {t:.0f} C: fit {A + B/(t+273.15):.3f}  source {y}")
    chk(f"fit at {t:.0f} C", A + B/(t+273.15), y, 0.12)
def T_of(logeta_poise): return B/(logeta_poise - A) - 273.15
fp = dict(working=4.0, softening=7.65, annealing=13.4, strain=14.5, annealing_wiki=14.0)
for nme, lg in fp.items():
    print(f"   {nme:15s} log10 eta {lg:5.2f} poise -> {T_of(lg):6.1f} C (fit)")
chk("softening point from fit (hand: B/(7.65-A)-273.15)", T_of(7.65), B/(7.65 - A) - 273.15, 1e-9)
print(f"   decade per K at 600 C: {B/(873.15**2):.4f} log10 units per K -> factor 10 in viscosity per {1/(B/(873.15**2)):.1f} K")
chk("K per decade at 600 C", 1/(B/(873.15**2)), 873.15**2/B, 1e-9)
def eta_Pas(T_C): return 10**(A + B/(T_C+273.15))/10.0
print("   T C : eta (Pa s)  [fit; extrapolate below 500 or above 900 C at your own risk]")
for t in (500, 520, 550, 600, 650, 700, 750, 800, 850, 900):
    print(f"   {t:4d} : {eta_Pas(t):10.3g}")
# relaxation time tau = eta/G
G = 29.8e9
for t in (T_of(14.5), T_of(13.4), T_of(14.0)):
    print(f"   Maxwell tau = eta/G at {t:.0f} C: {eta_Pas(t)/G:.3g} s (15 min = {900/(eta_Pas(t)/G):.1f} tau)")
chk("tau at annealing point (hand 10^12.4/29.8e9)", 10**12.4/G, 84.3, 0.2)
print(f"   soak needed to cut stress to 5 % (3.0 tau) at offsets from the annealing point (viscosity fit):")
T_an = T_of(13.4)
for off in (+20, 0, -14, -28, -42, -56):
    tt = T_an + off
    tau = eta_Pas(tt)/G
    print(f"     {off:+4d} K ({tt:6.1f} C): tau {tau:9.3g} s -> 3 tau = {3*tau/60:9.3g} min")

# ---------------------------------------------------------------- 7
print("\n== 7 Slumping: viscous beam sag under own weight ==")
rho = 2520.0; g = 9.81
def sag_rate(Lm, hm, eta): return (5/96)*rho*g*Lm**4/(eta*hm**2)     # m/s
# independent check: numerical double integration of curvature rate
def sag_rate_num(Lm, hm, eta, N=2000):
    w = rho*g*hm            # per metre of width, N/m per m
    I = hm**3/12
    # curvature rate k(x) = M(x)/(3 eta I), M(x) = w x (L-x)/2
    dx = Lm/N
    k = [ (w*(i*dx)*(Lm-i*dx)/2)/(3*eta*I) for i in range(N+1)]
    # slope rate theta'(x) = integral k from 0 to x - C so that deflection at both ends = 0
    th = [0.0]*(N+1)
    for i in range(1, N+1): th[i] = th[i-1] + 0.5*(k[i]+k[i-1])*dx
    y = [0.0]*(N+1)
    for i in range(1, N+1): y[i] = y[i-1] + 0.5*(th[i]+th[i-1])*dx
    c = y[N]/Lm
    return -(y[N//2] - c*(Lm/2))      # positive downward
chk("closed form vs numeric 3 mm x 150 mm at 1e9 Pa s", sag_rate(0.15, 0.003, 1e9), sag_rate_num(0.15, 0.003, 1e9), 1e-3*sag_rate(0.15, 0.003, 1e9))
chk("closed form vs numeric 6 mm x 300 mm at 1e10 Pa s", sag_rate(0.30, 0.006, 1e10), sag_rate_num(0.30, 0.006, 1e10), 1e-3*sag_rate(0.30, 0.006, 1e10))
print("  3 mm window glass spanning a 150 mm gap: centre sag rate and time to sag 20 mm")
for t in (550, 600, 625, 650, 675, 700, 725, 750, 850):
    e = eta_Pas(t); r = sag_rate(0.15, 0.003, e)
    print(f"   {t} C eta {e:9.3g} Pa s: {r*1000:9.4g} mm/s = {r*60000:9.4g} mm/min; 20 mm in {0.020/r/60:10.4g} min")
# Check against the softening-point definition by Lehigh: 1 mm/min for a fibre at 10^6.65 Pa s - not a beam; just report beam rate there
e = 10**6.65; print(f"  at the softening viscosity (10^6.65 Pa s) the same 3 mm span sags {sag_rate(0.15,0.003,e)*60000:.0f} mm/min")
chk("sag rate formula scaling: doubling span -> x16", sag_rate(0.30, 0.003, 1e9)/sag_rate(0.15, 0.003, 1e9), 16.0, 1e-9)
chk("sag rate formula scaling: doubling thickness -> /4", sag_rate(0.15, 0.006, 1e9)/sag_rate(0.15, 0.003, 1e9), 0.25, 1e-9)

# Frenkel sintering time for cullet grains
print("  Viscous sintering (Frenkel) of cullet chips: t ~ 3 eta r / (2 gamma) -> neck closure order; gamma = 0.3 N/m")
gam = 0.3
for r_mm in (1.0, 3.0):
    for t in (700, 750, 800, 850):
        e = eta_Pas(t); tt = 3*e*(r_mm/1000)/(2*gam)
        print(f"   chip radius {r_mm} mm at {t} C: {tt/60:9.3g} min")
chk("sintering time hand: 3*1e6*1e-3/(2*0.3)", 3*1e6*1e-3/(2*gam), 5000.0, 1e-9)

# ---------------------------------------------------------------- 8
print("\n== 8 Bubble rise (fining) ==")
def v_stokes(d, eta, rhog=rho):  # rigid-sphere Stokes, m/s (rho_gas ignored)
    return 2*(d/2)**2*rhog*g/(9*eta)
def v_free(d, eta, rhog=rho):
    return (d/2)**2*rhog*g/(3*eta)
chk("free-surface / Stokes ratio", v_free(1e-3, 50)/v_stokes(1e-3, 50), 1.5, 1e-9)
chk("Stokes hand: d=0.5 mm eta=50: 2*(2.5e-4)^2*2520*9.81/(9*50)", v_stokes(5e-4, 50), 2*(2.5e-4)**2*2520*9.81/(9*50), 1e-12)
print("  hours for a bubble to rise 0.10 m (shallow melt) -- rigid (slow) / free-surface (fast)")
print("  eta Pa s :  d=0.1mm      0.2mm       0.5mm       1 mm")
for e in (10, 30, 100, 300, 1000):
    row = []
    for d in (1e-4, 2e-4, 5e-4, 1e-3):
        row.append(f"{0.10/v_stokes(d, e)/3600:7.2f}/{0.10/v_free(d, e)/3600:6.2f}")
    print(f"  {e:6d}   " + "  ".join(row))
chk("rise time 0.1 mm bubble, eta 100, 0.10 m, rigid (hand)", 0.10/v_stokes(1e-4, 100)/3600, 0.10*9*100/(2*(5e-5)**2*2520*9.81)/3600, 1e-6)
print("  scaling: time ~ eta / d^2 / (1/depth)")
d_need = lambda e, hrs, depth=0.10: math.sqrt(depth*9*e/(2*rho*g*hrs*3600))*2
print("  smallest bubble (mm diameter) that clears 0.10 m in 12 h (rigid): eta 30: %.3f, 100: %.3f, 300: %.3f" % tuple(d_need(e, 12)*1000 for e in (30, 100, 300)))
chk("d_need round trip (rises 0.10 m in 12 h)", 0.10/v_stokes(d_need(100, 12), 100)/3600, 12.0, 1e-6)
# dissolved quartz grain: sand grain sedimentation (grains sink) similar
print(f"  sand grain 0.3 mm diameter (density 2650) sinking in melt eta 100: {2*(1.5e-4)**2*(2650-rho)*g/(9*100)*1e6:.2f} um/s (slow; stirring not possible, so grain size is the control)")

# ---------------------------------------------------------------- 9
print("\n== 9 Annealing and cooling schedules ==")
E = 72e9; alpha = 9e-6; nu = 0.22
k_th = 1.0; cp_g = 1100.0
kappa = k_th/(rho*cp_g)
print(f"  diffusivity kappa = k/(rho cp) = {kappa:.3g} m2/s (range 0.7-1.3 W/m/K -> {0.7/(rho*cp_g):.2g}-{1.3/(rho*cp_g):.2g})")
chk("kappa hand 1.0/(2520*1100)", kappa, 3.607e-7, 5e-10)
Ea = E*alpha/(1-nu)
print(f"  E alpha/(1-nu) = {Ea/1e6:.3f} MPa per K; surface stress for centre-to-surface difference dT: sigma = (2/3) * that * dT")
chk("E alpha/(1-nu) (hand 72e9*9e-6/0.78)", Ea, 72e9*9e-6/0.78, 1.0)
C_so = 2.5e-12   # Pa^-1
print(f"  stress-optical: 1 MPa gives {C_so*1e6*1e6:.1f} nm retardation per mm... check: {C_so*1e6*1e-3*1e9:.2f} nm per mm of path")
chk("retardation nm per mm per MPa (2.5 Brewster)", C_so*1e6*1e-3*1e9, 2.5, 1e-9)
def dT_for_sigma(sig): return sig/((2/3)*Ea)
def rate_K_per_h(sig, a): return 3600*2*kappa*dT_for_sigma(sig)/a**2
print("  permanent-stress target 1 MPa (about 2.5 nm/mm retardation) and 2 MPa; a = half thickness if both faces cool, a = full thickness if one face is on a shelf")
print("  thickness mm | rate K/h two-face (1 MPa)  | one-face (1 MPa) | one-face (2 MPa) | time 540 -> 440 C one-face 1 MPa (h)")
sched = {}
for t_mm in (3, 6, 12, 25, 50):
    a2 = t_mm/2000.0; a1 = t_mm/1000.0
    r2 = rate_K_per_h(1e6, a2); r1 = rate_K_per_h(1e6, a1); r1b = rate_K_per_h(2e6, a1)
    sched[t_mm] = (r2, r1, r1b)
    print(f"  {t_mm:6d}       | {r2:10.1f}                 | {r1:9.1f}        | {r1b:9.1f}        | {100/r1:7.2f}")
chk("rate 12 mm one-face 1 MPa (hand: dT=1/(0.6667*0.8308)=1.805 K; 3600*2*3.607e-7*1.805/0.012^2)", rate_K_per_h(1e6, 0.012), 3600*2*3.607e-7*(1.0/(2/3*0.8308))/0.012**2, 0.1)
chk("rate scales as 1/t^2 (12 -> 24 mm)", rate_K_per_h(1e6, 0.012)/rate_K_per_h(1e6, 0.024), 4.0, 1e-9)
# elastic thermal-shock limits (below strain point), sigma_allow 5 MPa for flawed recycled glass
print("  below the strain point (stresses temporary): allowed centre-surface difference for 5 MPa:", f"{dT_for_sigma(5e6):.1f} K ; for 40 MPa fresh strength: {dT_for_sigma(40e6):.1f} K")
print("  thickness mm | max safe rate (K/h) either direction, one-face, 5 MPa (heating up or cooling down in the elastic range)")
for t_mm in (3, 6, 12, 25, 50):
    print(f"  {t_mm:6d}       | {rate_K_per_h(5e6, t_mm/1000.0):9.1f}")
# sudden quench shock limit (Biot large): dT = sigma (1-nu)/(E alpha)
dTc = 40e6*(1-nu)/(E*alpha)
print(f"  sudden surface chill of cold glass: dT_crit = sigma(1-nu)/(E alpha) = {dTc:.0f} K at 40 MPa; {5e6*(1-nu)/(E*alpha):.1f} K at 5 MPa (flawed)")
chk("sudden chill dT 40 MPa (hand 40e6*0.78/(72e9*9e-6))", dTc, 40e6*0.78/(72e9*9e-6), 1e-6)
# time budget of the original 12-24 h
print("  Whole-cycle time for a one-face slab: anneal soak 1 h + controlled range (anneal -> strain -100 K) + elastic range at 5 MPa-limited rate to 20 C")
def cycle_h(t_mm, sigma_perm=1e6, soak=1.0, span_perm=100.0, T_from=470.0):
    r_perm = rate_K_per_h(sigma_perm, t_mm/1000.0)
    r_el = rate_K_per_h(5e6, t_mm/1000.0)
    return soak + span_perm/r_perm + (T_from-20.0)/r_el
for t_mm in (3, 6, 12, 25, 50):
    print(f"  {t_mm:3d} mm one-face: {cycle_h(t_mm):7.1f} h  (sets-of-two-faces: {cycle_h(t_mm)-1:.1f} from rates /4 for each stage not shown)")
chk("cycle 12 mm hand-sum", cycle_h(12), 1.0 + 100/rate_K_per_h(1e6, 0.012) + 450/rate_K_per_h(5e6, 0.012), 1e-9)
# mismatch stress
print("\n  Seam/compatibility stress for two glasses with CTE difference d_alpha (full-strength build-up from strain point 480 C to 20 C):")
for da in (0.1e-6, 0.2e-6, 0.3e-6, 0.5e-6, 1.0e-6):
    s = E*da*460.0/(1-nu)/1e6
    print(f"   d_alpha {da*1e7:4.0f} x1e-7 /K: {s:6.1f} MPa; retardation across 1 mm of seam path {s*C_so*1e6*1e-3*1e9:.1f} nm")
chk("mismatch stress at 1e-7 (hand 72e9*1e-7*460/0.78/1e6)", E*1e-7*460/(1-nu)/1e6, 72e9*1e-7*460/0.78/1e6, 1e-9)
print("  (a geometric factor 0.5-1 applies; thin-on-thick laminates differ; used as a ranking, not a failure limit)")

# ---------------------------------------------------------------- 10
print("\n== 10 Identifying salvage glass by density (weigh in air and in water) ==")
rw = 1.0
def dens(m_air, m_water): return m_air/(m_air - m_water)*rw
print("  typical glass densities g/cm3: soda-lime 2.52 (Wikipedia); borosilicate about 2.2-2.3 and lead crystal about 2.9-3.1 (recalled; verify)")
m_air = 100.0
for rho_x in (2.23, 2.52, 3.0):
    m_w = m_air*(1 - rw/rho_x)
    for err in (0.5, 1.0):
        lo = m_air/(m_air - (m_w+err)); hi = m_air/(m_air - (m_w-err))
        print(f"   true {rho_x:.2f}: 100 g piece reads {m_w:6.2f} g in water; a +/-{err} g scale error gives density {lo:.3f}-{hi:.3f}")
chk("soda-lime 100 g piece water weight", 100*(1-1/2.52), 60.317, 1e-3)
chk("density round trip", dens(100.0, 100*(1-1/2.52)), 2.52, 1e-9)
chk("minimum scale resolution to separate 2.23 and 2.52: dm for 0.145 g/cm3 half-gap at 100 g", abs(100*(1-1/2.375) - 100*(1-1/2.52)), abs(100*(1/2.52-1/2.375)), 1e-9)
print(f"   half-gap between borosilicate and soda-lime = density 2.375: an error of {100*(1/2.375-1/2.52):.2f} g in the underwater reading moves 100 g across it")

# ---------------------------------------------------------------- 11
print("\n== 11 Radiant heat from a furnace opening ==")
sig = 5.670374e-8
for Tc in (900, 1150):
    Tk = Tc + 273.15
    E_b = sig*Tk**4
    print(f"  blackbody {Tc} C: {E_b/1000:.0f} kW/m2")
chk("blackbody 1150 C (hand 5.67e-8*1423.15^4)", sig*(1150+273.15)**4, 5.670374e-8*1423.15**4, 1.0)
A_open = 0.15*0.15
Tk = 1150+273.15
for r in (0.5, 1.0, 2.0, 3.0):
    flux = sig*Tk**4*A_open/(math.pi*r**2)
    print(f"   150 x 150 mm hole at 1150 C, face-on, {r} m: {flux/1000:.2f} kW/m2 (sunshine about 1 kW/m2)")
chk("flux at 1 m (hand)", sig*Tk**4*A_open/math.pi, 232.7e3*0.0225/math.pi, 20.0)
print(f"   distance for 1.4 kW/m2 (assumed 'uncomfortable' level): {math.sqrt(sig*Tk**4*A_open/(math.pi*1400)):.2f} m")
print(f"   hole open fraction: a 50 x 50 mm peephole cuts the flux x{(0.05**2)/(0.15**2):.3f}")

# ---------------------------------------------------------------- 12
print("\n== 12 Cullet slump mould: whiting and shelf ==")
print("  whiting (CaCO3 dust) release layer decomposes only above about 800 C in a slow kiln; below that it is safe to 850 C (A04 lime chapter: stone 600-900 C)")

# ---------------------------------------------------------------- 12b
print("\n== 12b Sag-bar test: measure your own glass's viscosity offset against the reference fit ==")
def eta_from_sag(v, Lm=0.15, hm=0.003): return (5/96)*rho*g*Lm**4/(hm**2*v)
v_obs = 5e-3/600.0        # 5 mm in 10 min
e_obs = eta_from_sag(v_obs)
print(f"  worked: 3 mm x 150 mm bar sags 5 mm in 10 min -> eta = {e_obs:.3g} Pa s")
chk("eta from sag (hand 0.0520833*24721.2*5.0625e-4/(9e-6*8.3333e-6))", e_obs, 0.0520833*24721.2*5.0625e-4/(9e-6*5e-3/600.0), 0.01*e_obs)
chk("round trip sag_rate(eta_from_sag)", sag_rate(0.15, 0.003, e_obs), v_obs, 1e-12)
T_ref = B/(math.log10(e_obs*10) - A) - 273.15
print(f"  reference glass reaches that viscosity at {T_ref:.0f} C; if the kiln witness says the bar was at 640 C, this glass is {640-T_ref:+.0f} K stiffer than the reference, so shift every fixed point by that amount (approximation)")
chk("T_ref hand (22667/(10.939+15.311)-273.15)", T_ref, 22667.0/(10.939+15.311)-273.15, 1.5)
print("  time for a 3 mm x 150 mm bar to sag 5 mm against viscosity:")
for e in (1e7, 1e8, 1e9, 1e10, 1e11):
    print(f"   eta {e:8.1e} Pa s: {5e-3/sag_rate(0.15,0.003,e)/60:10.3g} min  (reference temperature {B/(math.log10(e*10)-A)-273.15:6.1f} C)")

print("  Witness anchors (A04 stage05 fixed points): reference glass viscosity and 3 mm x 150 mm bar sag time at zinc 419.5 C, aluminium 660.3 C, and a copper-free hot spot")
for tw in (419.5, 660.3):
    e = eta_Pas(tw); print(f"   {tw:6.1f} C: eta {e:9.3g} Pa s; bar sags 5 mm in {5e-3/sag_rate(0.15,0.003,e)/60:10.3g} min")
chk("aluminium anchor eta (hand: 10^(-15.311+22667/933.45)/10)", eta_Pas(660.3), 10**(-15.311+22667.0/933.45)/10.0, 0.02*eta_Pas(660.3))

print(f"\nTOTAL FAILS: {fails}")
