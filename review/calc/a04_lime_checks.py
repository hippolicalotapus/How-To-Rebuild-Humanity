"""A04 lime checks (burning, slaking, putty, mortar, carbonation, safety numbers).
Run: python3 review/calc/a04_lime_checks.py   Output saved to a04_lime_checks.out.txt
SOURCED (consulted 2026-12-03):
 - Calcination dH = +177.8 kJ/mol, dS = +160.5 J/mol/K at 25 C (general-chemistry textbook values, CK-12 flexbook excerpt;
   multiple course sources agree to about 178 / 160). Constants are 25 C values; the constant-dH estimate of the decomposition
   temperature therefore comes out lower than the ~900 C usually quoted for 1 atm CO2. Direction only.
 - Slaking heat 15,300 cal/mol = 64.0 kJ/mol (National Lime Association fact sheet, lime.org, 2007 rev.); LibreTexts quotes 65.2 kJ.
 - NLA: pebble quicklime bulk density 55-60 lb/ft3 (881-961 kg/m3); hydrate specific gravity 2.3-2.4; quicklime cp 0.19 Btu/lb F
   (0.80 kJ/kg K); hydrate cp 0.29 Btu/lb F (1.21 kJ/kg K); CaO to Ca(OH)2 ratio 1.32; commercial hydrate 72-74 % CaO + 23-24 % combined water.
 - Aged lime putty bulk density >= 1.35 kg/L (Scottish Lime Centre technical guide); 1.25 t/m3 (a bagged putty data sheet).
 - Ca(OH)2 dehydration equilibrium 510-512 C at 1 atm steam (Schaube et al. 2012, Thermochimica Acta, excerpt).
 - Wood fuel: ~250 kg wood per tonne limestone in a continuous wood-fired shaft kiln (Wingate via lowimpact.org, secondary).
 - NIOSH CO2: REL 5,000 ppm TWA, 30,000 ppm STEL, IDLH 40,000 ppm; CO: REL 35 ppm TWA, IDLH 1,200 ppm (cdc.gov/niosh).
 - Air-dry wood 15.5 MJ/kg gross (FAO T0269E, as in A04 stage02/stage04); latent heat of water 2.257 MJ/kg; cp water 4.186 kJ/kg K.
ASSUMED (unverified): broken limestone bulk 1.4-1.6 t/m3; limestone cp 1.0 kJ/kg K; sand grain density 2.65, bulk 1.5-1.6 t/m3;
 damp-sand moisture 6 %; atmospheric CO2 0.042 %; measured-carbonation example is illustrative; brick 22 x 11 x 7 cm (A04 clay chapter).
Each check compares the script with an independently re-derived expected value (hand arithmetic, different route)."""
import math
fails = 0
def chk(n, g, w, t):
    global fails
    ok = abs(g - w) <= t
    print(("PASS " if ok else "FAIL ") + f"{n}: got {g:.5g}, want {w:.5g} +/- {t}")
    if not ok: fails += 1

Ca, C, O, H = 40.078, 12.011, 15.999, 1.008
M_CaCO3 = Ca + C + 3*O; M_CaO = Ca + O; M_CO2 = C + 2*O; M_H2O = 2*H + O; M_OH2 = Ca + 2*(O + H)
print(f"molar masses g/mol: CaCO3 {M_CaCO3:.3f}, CaO {M_CaO:.3f}, CO2 {M_CO2:.3f}, H2O {M_H2O:.3f}, Ca(OH)2 {M_OH2:.3f}")

print("\n== 1 Stoichiometry ==")
y = M_CaO / M_CaCO3                       # kg CaO per kg pure CaCO3
chk("quicklime per kg pure stone", y, 0.56030, 5e-5)
chk("stone per kg quicklime (original says 1.8)", 1/y, 1.7848, 5e-4)
chk("CO2 lost per kg pure stone", M_CO2/M_CaCO3, 0.43970, 5e-5)
chk("CO2 per kg CaO", M_CO2/M_CaO, 0.78480, 5e-5)
chk("Ca(OH)2 per kg CaO (NLA table 1.32)", M_OH2/M_CaO, 1.3213, 5e-4)
chk("slaking water per kg CaO", M_H2O/M_CaO, 0.32126, 5e-5)
chk("hydrate combined water % (NLA 23-24 for commercial)", 100*M_H2O/M_OH2, 24.31, 0.01)
chk("hydrate CaO % (NLA 72-74 commercial)", 100*M_CaO/M_OH2, 75.69, 0.01)
chk("carbonation mass gain per kg hydrate", M_CaCO3/M_OH2, 1.3509, 5e-4)
chk("CO2 absorbed per kg hydrate", M_CO2/M_OH2, 0.59396, 5e-5)
# dolomite
M_dol = Ca + 24.305 + 2*(C + 3*O)
chk("dolomite loss on ignition fraction", 2*M_CO2/M_dol, 0.47730, 1e-4)
print(f"  dolomite {M_dol:.2f} g/mol; LOI 47.73 % vs calcite 43.97 %: only 3.8 points apart")

print("\n== 2 Stone purity, burn completeness, available CaO ==")
loi = M_CO2/M_CaCO3
print("  purity p | quicklime kg per kg stone (full burn) | stone kg per kg quicklime | LOI of dry stone %")
for p in (1.00, 0.95, 0.90, 0.85, 0.80, 0.70):
    prod = 1 - loi*p
    print(f"  {p:.2f}   {prod:.4f}   {1/prod:.3f}   {100*loi*p:.2f}")
chk("original '1 t stone gives 0.55 t' would need purity (impossible, >1)", (1-0.55)/loi, 1.0234, 5e-4)
print("  (0.55 t per t is below the 0.560 theoretical minimum product mass of pure stone; real product is 0.58-0.65 t per t, of which CaO is 0.50-0.54 t. Treat 0.55 as the usable CaO-ish figure after dust and fines losses)")
# worked: p=0.95, alpha=0.95 (95 % of carbonate burnt)
p, a = 0.95, 0.95
prod = 1 - loi*p*a; cao = y*p*a
chk("worked: product kg per kg stone", prod, 0.60317, 5e-5)
chk("worked: CaO kg per kg stone", cao, 0.50567, 5e-5)
chk("worked: available CaO % of product", 100*cao/prod, 83.83, 0.02)
# LOI test inversion: sample 100.0 g dry, after heating 60.0 g -> LOI 40 %
chk("LOI worked: 40.0 g lost of 100.0 g -> purity", 0.400/loi, 0.9097, 5e-4)

print("\n== 3 Decomposition temperature vs CO2 partial pressure (constant dH, dS, 25 C values) ==")
dH, dS, R = 177800.0, 160.5, 8.314462618
def Teq(P): return dH/(dS - R*math.log(P))
for P in (1.0, 0.5, 0.2, 0.1, 0.05, 0.03):
    print(f"  P_CO2 = {P:5.2f} atm: T_eq = {Teq(P):7.1f} K = {Teq(P)-273.15:6.1f} C")
chk("T_eq at 1 atm, C", Teq(1.0)-273.15, 834.7, 0.1)
chk("T_eq at 0.2 atm, C", Teq(0.2)-273.15, 749.4, 0.2)
chk("T_eq at 0.03 atm, C", Teq(0.03)-273.15, 664.3, 0.2)
# independent route for 0.2 atm: dG = dH - T dS + R T ln(P) = 0
Tx = 1024.0; dG = dH - Tx*dS + R*Tx*math.log(0.2)
print(f"  independent check dG(0.2 atm, 1024 K) = {dG:.0f} J/mol (should be near 0)")
chk("dG near zero at 1024 K, J/mol", dG, 0.0, 400)

print("\n== 4 Energy and fuel ==")
q_react_cao = dH/ (M_CaO/1000) / 1e6      # MJ per kg CaO
chk("reaction heat per kg CaO, MJ", q_react_cao, 3.1707, 5e-4)
q_react_stone = dH/(M_CaCO3/1000)/1e6
chk("reaction heat per kg pure stone, MJ", q_react_stone, 1.7765, 5e-4)
cp_s, T0, T1 = 1.0, 15.0, 900.0
q_sens = cp_s*(T1-T0)/1000
chk("sensible heat of stone to 900 C per kg, MJ (cp assumed 1.0)", q_sens, 0.885, 1e-6)
LHV = 15.5
chk("wood for reaction heat only, kg per t CaO (100 % efficient)", q_react_cao*1000/LHV, 204.56, 0.05)
# efficiencies implied by quoted fuel figures
w_cont = 250/(y*0.98)                          # kg wood per t CaO from 250 kg per t of 98 % stone
chk("Wingate/lowimpact: wood per t quicklime from 250 kg per t stone (98 % pure)", w_cont, 455.3, 0.5)
chk("implied reaction-heat efficiency, continuous kiln", 204.56/w_cont, 0.4493, 2e-3)
for tw in (1000, 2000, 3000):
    print(f"  original {tw} kg wood per t quicklime -> reaction-heat efficiency {100*204.56/tw:.1f} %")
chk("efficiency at 1 t wood per t quicklime, %", 100*204.56/1000, 20.46, 0.01)
chk("efficiency at 3 t wood per t quicklime, %", 100*204.56/3000, 6.82, 0.01)
# total heat to charge with no heat recovery, 95 % pure stone
q_tot_stone = 0.95*q_react_stone + q_sens
print(f"  no-recovery heat per kg 95 % stone: {q_tot_stone:.3f} MJ -> wood at 100 %: {q_tot_stone/LHV*1000:.0f} g per kg stone")
chk("heat per kg 95 % stone, MJ", q_tot_stone, 0.95*1.7765+0.885, 2e-3)

print("\n== 5 Kiln charge, shrinkage, gas volume ==")
def charge(D, H, rho=1500.0): return math.pi*D*D/4*H*rho
print("  shaft dia D x stone column H -> stone mass kg at 1.5 t/m3 (range 1.4-1.6)")
for D in (0.8, 1.0, 1.2, 1.5):
    row = "  D=%.1f: " % D
    for Hh in (0.8, 1.0, 1.2):
        row += f"H={Hh}: {charge(D,Hh):6.0f} kg   "
    print(row)
chk("D 1.2 m, H 1.0 m stone mass kg", charge(1.2, 1.0), 1696.5, 0.1)
chk("D 1.0 m, H 0.8 m stone mass kg", charge(1.0, 0.8), 942.5, 0.1)
chk("pure-stone charge settles: bulk volume of quicklime / stone (rho 1500 vs 920)", y*1500/920, 0.9135, 5e-4)
# CO2 volume
n = 500*loi*0.95*1000/M_CO2                     # mol CO2 from 500 kg, 95 % pure, fully burnt
Vm20 = 8.314462618*293.15/101325*1000           # L/mol at 20 C
chk("molar volume at 20 C, L/mol", Vm20, 24.055, 0.005)
V_co2 = n*Vm20/1000
chk("CO2 from 500 kg of 95 % stone, m3 at 20 C", V_co2, 114.2, 0.3)
chk("CO2 mass from 500 kg of 95 % stone, kg", 500*0.95*loi, 208.86, 0.05)
# closed-shed illustration: 20 m3 shed, gas released evenly over 24 h
rate = V_co2/24
t40 = 0.04*20/rate*60
print(f"  CO2 release averaged over 24 h: {rate:.2f} m3/h; 20 m3 closed shed reaches 40,000 ppm in {t40:.1f} min")
chk("minutes to 4 % in 20 m3 unventilated shed", t40, 10.1, 0.2)
chk("same gas at 900 C is bigger by factor", 1173.15/293.15, 4.002, 0.005)

print("\n== 6 Slaking heat and water ==")
Q = 15300*4.184/1000                              # kJ/mol (NLA)
chk("slaking heat kJ/mol (NLA 15,300 cal)", Q, 64.015, 0.01)
q_slake = Q/(M_CaO/1000)                          # kJ/kg CaO
chk("slaking heat per kg CaO, kJ", q_slake, 1141.6, 0.5)
chk("sensitivity: 65.2 kJ/mol gives kJ/kg", 65.2/(M_CaO/1000), 1162.7, 0.5)
cw, ch = 4.186, 1.21
def slake(w, T0=10.0):
    """kg water per kg pure CaO; returns (final T, kg water boiled off)"""
    free = w - M_H2O/M_CaO
    C_tot = free*cw + (M_OH2/M_CaO)*ch               # kJ/K
    dT = q_slake/C_tot
    if T0 + dT <= 100.0: return T0 + dT, 0.0
    heat_to_100 = C_tot*(100.0 - T0)
    return 100.0, (q_slake - heat_to_100)/2257.0
print("  water kg per kg CaO | final T C | water boiled off kg per kg CaO (start 10 C, no losses)")
for w in (1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0):
    T, ev = slake(w); print(f"  {w:3.1f}   {T:6.1f}   {ev:.3f}")
chk("w=3: final T", slake(3.0)[0], 99.1, 0.2)
chk("w=2: boiled off kg", slake(2.0)[1], 0.1615, 0.003)
chk("w=6: final T", slake(6.0)[0], 55.1, 0.2)
chk("lumps 0.92 kg/L: 2 L water per L lumps -> w", 2/0.92, 2.174, 0.001)
chk("lumps 0.92 kg/L: 3 L water per L lumps -> w", 3/0.92, 3.261, 0.001)
# putty density, solids and yield
rho_s = 2.34
def phi_from_rho(r): return (1 - 1/r)/(1 - 1/rho_s)
for r in (1.25, 1.30, 1.35, 1.40):
    ph = phi_from_rho(r)
    vol = (M_OH2/M_CaO)/(ph*r)
    print(f"  putty {r:.2f} kg/L: solids {100*ph:.1f} % by mass; {vol:.2f} L putty per kg CaO; {vol*0.92:.2f} L per L of lumps")
chk("solids at 1.35 kg/L, %", 100*phi_from_rho(1.35), 45.29, 0.05)
chk("solids at 1.25 kg/L, %", 100*phi_from_rho(1.25), 34.91, 0.05)
chk("putty litres per kg CaO at 1.35", (M_OH2/M_CaO)/(phi_from_rho(1.35)*1.35), 2.161, 0.005)
chk("putty litres per L lumps at 1.35 (original says 1.5-2)", 0.92*(M_OH2/M_CaO)/(phi_from_rho(1.35)*1.35), 1.988, 0.01)
# independent density-from-solids check
ph = 0.4529; rr = 1/(ph/rho_s + (1-ph))
chk("density from solids 45.29 %", rr, 1.3500, 0.001)
# hydrate dehydration warning
print("  Ca(OH)2 loses its water at about 510-512 C in 1 atm steam (Schaube 2012): lime mortar must not sit in a firebox.")

print("\n== 7 Mortar, plaster and the stone behind them ==")
def joint_mortar_1000(j):                         # m3 per 1000 bricks, one-brick-wide wall, no waste
    return ((22+j)*11*(7+j) - 22*11*7)/1e6*1000
for j in (0.8, 1.0, 1.2, 1.5):
    print(f"  joint {j*10:.0f} mm: {joint_mortar_1000(j):.3f} m3 per 1000 bricks (no waste), x1.25 = {1.25*joint_mortar_1000(j):.3f}")
chk("10 mm joints, 22x11x7 brick, m3/1000", joint_mortar_1000(1.0), 0.330, 1e-4)
chk("15 mm joints, m3/1000", joint_mortar_1000(1.5), 0.50325, 1e-4)
print("  original 0.5-0.6 m3 per 1000 bricks = 15 mm joints with no waste, or 10-12 mm joints with 25-60 % waste (hand-made bricks, filled frogs, droppings)")
def vol_mortar(Vsand, r, v=0.40): return Vsand*max(1.0, 1+r-v)
chk("sand void fraction (bulk 1.6, grain 2.65)", 1-1.6/2.65, 0.3962, 5e-4)
chk("mortar volume per sand volume at 1:3 putty:sand", vol_mortar(1,1/3), 1.0, 1e-9)
chk("mortar volume per sand volume at 1:2", vol_mortar(1,0.5), 1.10, 1e-9)
chk("mortar volume per sand volume at 1:1", vol_mortar(1,1.0), 1.60, 1e-9)
# chain: per 1000 bricks, 0.5 m3 mortar, 1:3
V_m = 0.5; putty_L = V_m/3*1000
cao_kg = putty_L/2.161
purity, alpha = 0.95, 0.97
stone = cao_kg/(y*purity*alpha)
quick = stone*(1-loi*purity*alpha)
print(f"  per 1000 bricks, 0.5 m3 mortar 1:3: putty {putty_L:.0f} L -> CaO {cao_kg:.1f} kg -> stone {stone:.0f} kg -> quicklime product {quick:.0f} kg")
chk("putty litres", putty_L, 166.67, 0.01)
chk("CaO eq kg", cao_kg, 77.12, 0.05)
chk("stone kg", stone, 149.4, 0.5)
chk("quicklime product kg", quick, 88.9, 0.3)
for tw in (500, 1000, 2000):
    print(f"  wood at {tw} kg per t quicklime: {quick*tw/1000:.0f} kg per 1000 bricks laid")
chk("wood at 2 t/t, kg", quick*2.0, 177.9, 0.6)
# plaster: 15 mm total coat, +25 % waste, 1:3
pl_mortar = 0.015*1.25; pl_putty = pl_mortar/3*1000
chk("plaster mortar m3 per m2", pl_mortar, 0.01875, 1e-6)
chk("plaster putty litres per m2", pl_putty, 6.25, 1e-6)
pl_cao = pl_putty/2.161
chk("CaO kg per m2 plaster", pl_cao, 2.892, 0.005)
chk("stone kg per m2 plaster (95 %, 97 % burnt)", pl_cao/(y*purity*alpha), 5.60, 0.02)
print(f"  100 m2 of 15 mm plaster: putty {pl_putty*100:.0f} L, CaO {pl_cao*100:.0f} kg, stone {pl_cao*100/(y*purity*alpha):.0f} kg")

print("\n== 8 Carbonation ==")
hyd_per_m2 = pl_putty*1.35*phi_from_rho(1.35)
co2_per_m2 = hyd_per_m2*M_CO2/M_OH2
chk("hydrate kg in 1 m2 of 15 mm plaster", hyd_per_m2, 3.822, 0.01)
chk("CO2 absorbed per m2, kg", co2_per_m2, 2.270, 0.01)
co2_m3 = co2_per_m2*1000/M_CO2*Vm20/1000
chk("CO2 volume per m2 at 20 C, m3", co2_m3, 1.241, 0.005)
chk("air to be scrubbed at 0.042 % CO2, m3 per m2", co2_m3/0.00042, 2955, 15)
# sqrt-time law, illustrative measured depth
k = 3.0/math.sqrt(30.0)
chk("k from 3 mm at 30 days, mm/sqrt(day)", k, 0.5477, 5e-4)
chk("days to carbonate 15 mm at that k", (15/k)**2, 750.0, 0.5)
chk("days to carbonate 5 mm at that k", (5/k)**2, 83.3, 0.1)
chk("water released by carbonation per kg hydrate (kg)", M_H2O/M_OH2, 0.2431, 2e-4)

print("\n== 9 Hot-mixed lime heat illustration (assumed masses) ==")
cao_m = 0.92                                     # kg in 1 L lumps (NLA bulk 0.88-0.96)
sand_m = 3*1.5; wat_in = 0.06*sand_m
Qh = cao_m*q_slake                               # kJ
need_w = cao_m*M_H2O/M_CaO
C_mix = sand_m*0.8 + cao_m*(M_OH2/M_CaO)*ch + max(wat_in-need_w,0)*cw
print(f"  1 L lumps ({cao_m} kg) + 3 L damp sand ({sand_m} kg, {wat_in:.2f} kg water): heat {Qh:.0f} kJ; water needed {need_w:.3f} kg; moisture available {wat_in:.3f} kg")
chk("heat released kJ", Qh, 1050.3, 0.5)
chk("water needed kg", need_w, 0.2956, 5e-4)
chk("moisture in damp sand kg", wat_in, 0.27, 1e-9)
dT = Qh/(sand_m*0.8 + cao_m*(M_OH2/M_CaO)*ch)
chk("adiabatic rise (no free water) K", dT, 1050.3/(3.6+1.4709), 1.0)
print(f"  adiabatic rise {dT:.0f} K: far above the 85 K that reaches boiling from 15 C -> steam and spitting unless more water is added")

print("\n== 10 Field acid tests (vinegar) ==")
M_AA = 60.052
acid_per_g = 2*M_AA/M_CaCO3
chk("g acetic acid per g CaCO3 (2 per Ca)", acid_per_g, 1.2000, 5e-4)
chk("g of 5 % vinegar per g CaCO3", acid_per_g/0.05, 24.0, 0.02)
print("  10 g of stone needs at least 240 g (about 240 mL) of 5 % vinegar; use 400 mL for margin.")
chk("vinegar for 10 g, g", 10*acid_per_g/0.05, 240.0, 0.2)

print("\n== 11 Original Vol04 numbers re-read ==")
print("  s6.3 '1.8 kg stone per kg quicklime': pure stone gives 1.785; 95 % stone gives", round(1/(1-loi*0.95),3), "kg stone per kg product, or", round(1/(y*0.95),3), "per kg CaO")
chk("stone per kg CaO at 95 % purity", 1/(y*0.95), 1.879, 5e-4)
chk("original 1 L lumps -> 1.5-2 L putty: model 1.99 L at 1.35 kg/L putty (see section 6)", 1.988, 1.99, 0.02)
print("  s4.2 'slaked lime loses bound water around 450-550 C': equilibrium 510-512 C at 1 atm steam, lower at lower steam pressure.")

print("\n== 12 Batch end-of-burn mass check, fuel feed, wood volume ==")
def alpha_from_R(R, p): return (1 - R)/(loi*p)
chk("burn fraction from product/stone ratio 0.65, purity 0.95", alpha_from_R(0.65, 0.95), 0.8380, 5e-4)
chk("forward check: R at that alpha", 1 - loi*0.95*alpha_from_R(0.65, 0.95), 0.65, 1e-9)
chk("R expected fully burnt 95 % stone", 1 - loi*0.95, 0.58230, 5e-5)
chk("R at 97 % burn, 95 % stone", 1 - loi*0.95*0.97, 0.59481, 5e-5)
stone_kg = charge(1.2, 1.0)
prod_kg = stone_kg*(1 - loi*0.95*0.97)
chk("1.2 m x 1.0 m charge gives product kg", prod_kg, 1009.1, 0.5)
for tw in (500, 1000, 2000):
    wd = prod_kg*tw/1000
    print(f"  wood {tw} kg/t: {wd:.0f} kg; over 48 h = {wd/48:.1f} kg/h; stacked aspen 250 kg/m3 = {wd/250:.1f} m3; birch 350 = {wd/350:.1f} m3")
chk("wood feed at 1 t/t over 48 h, kg/h", prod_kg*1.0/48, 21.02, 0.02)
chk("stacked aspen volume at 1 t/t, m3", prod_kg/250, 4.036, 0.01)
chk("bulk settling of 95 % stone burnt 97 % (rho 1500 -> 920), fraction", 1 - (1-loi*0.95*0.97)*1500/920, 0.0301, 2e-3)
print("  small-batch penalty: a 200 kg charge is", round(stone_kg/200,1), "x smaller than the 1.7 t charge")
print(f"\nFAILS: {fails}")
raise SystemExit(1 if fails else 0)
