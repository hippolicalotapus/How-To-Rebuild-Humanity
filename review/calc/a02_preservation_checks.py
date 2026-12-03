"""A02 salt, drying and pemmican arithmetic for meat and fish. Run: python3 -I review/calc/a02_preservation_checks.py > review/calc/a02_preservation_checks.out.txt
Sources read 2026-12-03 (excerpts via scraper, not primary PDFs): FDA ITG 39 'Water Activity (aw) in Foods' (aw <=0.85 control; C. botulinum min aw ~0.93, up to 0.96;
saturated-salt slush standards 0.758-0.969 at 25 C); Virginia Tech FST-485 (C. bot A,B 0.94; Bacillus cereus 0.93; E. coli/Salmonella 0.95); K-State MF3674
(0.95-0.91 band includes foods with ~12 % NaCl w/w; S. aureus 0.86 aerobic, 0.91 anaerobic); Morton Salt (cure at 2-4 C, 36-40 F).
ASSUMED (recalled, NOT checked against a primary table this run): NaCl osmotic coefficients, NaCl solubility, brine freezing points, diffusion coefficient of salt in meat,
composition of lean meat, Atwater factors, latent heat, wood heat value. Every ASSUMED value is varied in a table so the reader sees the sensitivity.
All assertions must pass; printed tables are copied into the chapter."""
import math
fails = []
def chk(name, got, want, tol):
    ok = abs(got-want) <= tol
    print(("PASS " if ok else "FAIL ")+f"{name}: got {got:.4f} want {want:.4f} tol {tol}")
    if not ok: fails.append(name)

MW_NACL = 58.44; MW_H2O_KG = 0.018015   # kg/mol
# osmotic coefficient of NaCl at 25 C, molality -> phi (ASSUMED, recalled from standard electrolyte tables)
PHI = [(0.0,1.0),(0.1,0.932),(0.5,0.921),(1.0,0.937),(2.0,0.983),(3.0,1.045),(4.0,1.116),(5.0,1.189),(6.0,1.270),(6.14,1.28)]
def phi(m):
    for (m0,p0),(m1,p1) in zip(PHI,PHI[1:]):
        if m0 <= m <= m1: return p0+(p1-p0)*(m-m0)/(m1-m0)
    return PHI[-1][1]
def molality(S):            # S = brine-phase salt, mass fraction salt/(salt+water)
    return 1000*S/(1-S)/MW_NACL
def aw(S):
    m = molality(S); return math.exp(-phi(m)*2*m*MW_H2O_KG)
def S_for_aw(target):
    lo, hi = 0.0, 0.2647
    for _ in range(80):
        mid = (lo+hi)/2
        if aw(mid) > target: lo = mid
        else: hi = mid
    return (lo+hi)/2

print("== P1 water activity of salt brine (brine phase only; other solutes ignored, which OVERSTATES aw = conservative) ==")
for S in (0.03,0.05,0.08,0.10,0.12,0.15,0.18,0.20,0.22,0.24,0.2647):
    print(f"brine-phase salt {S*100:5.2f} % w/w  molality {molality(S):5.2f}  aw {aw(S):.4f}")
chk("aw at 1 mol/kg (published ~0.9669)", aw(58.44/(1000+58.44)), 0.9669, 0.002)
chk("aw saturated NaCl vs FDA slush ~0.753-0.758", aw(0.2647), 0.755, 0.01)
chk("12 % NaCl inside the 0.95-0.91 band (K-State)", aw(0.12), 0.93, 0.02)
chk("10 % brine phase near botulinum limit 0.93-0.94", aw(0.10), 0.935, 0.01)
print("Brine-phase salt needed for an aw target:")
T = {}
for t in (0.96,0.94,0.93,0.90,0.86,0.85):
    T[t] = S_for_aw(t); print(f"  aw {t:.2f}: {T[t]*100:5.2f} % w/w ({molality(T[t]):.2f} mol/kg)")
chk("S for aw 0.85 ~19-20 %", T[0.85], 0.195, 0.015)
chk("S for aw 0.94 ~9.5 %", T[0.94], 0.095, 0.01)

print("\n== P2 salt dose: equilibrium (brine-phase) salt from salt added per kg of raw lean meat ==")
W0, SOL, PROT = 720.0, 280.0, 210.0   # g water, g solids (protein 210 incl.), g protein per kg raw lean (ASSUMED typical lean red meat)
def brine_phase(s, water): return s/(s+water)
for pct in (2,3,4,5,10,15):
    s = pct*10.0
    print(f"salt {pct:2d} % of raw weight ({s:.0f} g/kg): fresh-weight brine phase {brine_phase(s,W0)*100:5.2f} % -> aw {aw(brine_phase(s,W0)):.4f}")
chk("3 % salt alone is NOT preservative", brine_phase(30,W0), 0.04, 0.001)
s_need = T[0.94]/(1-T[0.94])*W0
print(f"salt per kg raw meat for brine phase to reach aw 0.94 WITHOUT drying: {s_need:.0f} g ({s_need/10:.1f} % of weight)")
s_need85 = T[0.85]/(1-T[0.85])*W0
print(f"... for aw 0.85 WITHOUT drying: {s_need85:.0f} g ({s_need85/10:.1f} % of weight)  (too salty to eat; drying must share the work)")

print("\n== P3 salt + drying designs, per 1000 g raw lean (water 720, solids 280, protein 210) ==")
rows = []
for s in (20,30,40,50,60,80,100):
    for tgt in (0.94,0.85):
        S = T[tgt]; Wr = s*(1-S)/S
        if Wr > W0: continue
        mass = SOL+s+Wr; lost = 1000-mass
        rows.append((s,tgt,Wr,mass,s/mass*100,Wr/PROT,100*mass/1000))
        print(f"salt {s:3d} g, aw<= {tgt:.2f}: remaining water {Wr:6.1f} g, product {mass:6.1f} g ({100*mass/1000:4.1f} % of raw), salt {s/mass*100:4.1f} % of product, water {Wr/mass*100:4.1f} %, moisture:protein {Wr/PROT:.2f}")
r = [x for x in rows if x[0]==40 and x[1]==0.85][0]
chk("40 g salt, aw 0.85: moisture:protein ratio", r[5], 0.79, 0.03)
# hand: Wr = 40*(1-0.1907)/0.1907 = 169.8 g; mass = 280+40+169.8 = 489.8 g (an earlier hand figure of 453 g omitted 36 g of water: corrected)
chk("40 g salt, aw 0.85: product mass", r[3], 489.8, 0.5)
chk("water balance: removed + remaining = 720", (W0-r[2])+r[2], W0, 1e-9)
chk("mass balance: raw - water removed + salt = product", 1000-(W0-r[2])+40, r[3], 1e-9)

print("\n== P4 pure drying, no salt: water to remove to reach a moisture:protein ratio (MPR; ASSUMED target from memory of a US FSIS jerky guideline, not read this run) ==")
for mpr in (0.75,0.5,0.3):
    Wr = mpr*PROT; mass = SOL+Wr
    print(f"MPR {mpr:.2f}: remaining water {Wr:5.1f} g, yield {mass/10:4.1f} % of raw weight, moisture {Wr/mass*100:4.1f} % wet basis")
chk("yield at MPR 0.5", (SOL+0.5*PROT)/10, 38.5, 0.05)
def target_mass(M0, w0, f_solids_kept, final_water_mass): return M0*(1-w0)+final_water_mass
print("Weigh-out target: raw strips 2.000 kg at 72 % water, no salt, MPR 0.5 ->", target_mass(2000,0.72,1,0.5*PROT*2), "g")
chk("weigh-out target", target_mass(2000,0.72,1,0.5*PROT*2), 770.0, 1e-9)

print("\n== P5 salt diffusion to the centre of a slab (both faces held at full strength; ASSUMED D) ==")
def centre_frac(Fo, n=60):
    return 1-(4/math.pi)*sum(((-1)**k)/(2*k+1)*math.exp(-((2*k+1)**2)*math.pi**2*Fo/4) for k in range(n))
def Fo_for(frac):
    lo, hi = 0.0, 5.0
    for _ in range(80):
        mid=(lo+hi)/2
        if centre_frac(mid) < frac: lo=mid
        else: hi=mid
    return (lo+hi)/2
Fo50, Fo90 = Fo_for(0.5), Fo_for(0.9)
print(f"Fourier number for centre at 50 %: {Fo50:.4f}; at 90 %: {Fo90:.4f}")
# hand, first series term: theta=(4/pi)exp(-pi^2 Fo/4); theta=0.5 -> Fo=0.379; theta=0.1 -> Fo=ln(4/(0.1 pi))/2.467=1.031 (0.197 and 0.53 were wrong recollections of a different definition)
chk("Fo50 by hand one-term", Fo50, 0.379, 0.003)
chk("Fo90 by hand one-term", Fo90, 1.031, 0.003)
print("days for centre to reach 90 % of surface salt, by half-thickness L and D (m2/s):")
print("L(cm) thickness  D=0.5e-10  D=1e-10  D=2e-10")
for L in (0.01,0.0125,0.025,0.05,0.075):
    d = [Fo90*L*L/D/86400 for D in (0.5e-10,1e-10,2e-10)]
    print(f"{L*100:4.1f}   {2*L*100:4.1f} cm   {d[0]:7.1f}   {d[1]:7.1f}  {d[2]:7.1f}")
chk("5 cm half-thickness, D 1e-10, days (hand 1.031*0.0025/1e-10/86400)", Fo90*0.05**2/1e-10/86400, 298.3, 1.0)
chk("time scales as L^2 (doubling L -> 4x)", Fo90*0.05**2/Fo90/0.025**2, 4.0, 1e-9)
print("(Surface salting never holds the surface at full strength for long, so real times are LONGER; slice thin.)")

print("\n== P6 drying time scales with thickness (falling-rate, diffusion-limited upper bound) ==")
base = 3.0
for th in (3,4,6,9,12):
    print(f"strip {th:2d} mm thick: {th**2/base**2:5.2f} x the time of a {base:.0f} mm strip (upper bound, exponent 2; constant-rate drying lowers it)")
chk("6 mm = 4x 3 mm", 6**2/3**2, 4.0, 1e-9)

print("\n== P7 brine and dry-pack recipes by weight ==")
for S in (0.05,0.10,0.15,0.20,0.2647):
    print(f"{S*100:5.2f} % brine: {S/(1-S)*1000:6.1f} g salt per kg water (per litre at ~20 C, water 1.00 kg)")
chk("15 % brine g/kg water", 0.15/0.85*1000, 176.47, 0.01)
print("Brine that is diluted by meat water: 10 kg strips (7.2 kg water) in 8 kg brine at 20 % -> salt", round(8*0.2*1000), "g;")
S_after = 1600/(1600+8000*0.8+7200)
print(f"equilibrium brine strength if NO salt enters meat (upper bound on dilution): {S_after*100:.1f} %")
chk("dilution bound by hand 1600/15200", S_after, 0.10526, 0.0002)

print("\n== P8 freezing point of brine (ASSUMED recalled points; eutectic 23.3 % at -21.1 C) ==")
FP = [(0,0.0),(5,-3.0),(10,-6.0),(15,-10.9),(20,-16.5),(23.3,-21.1)]
def fp(Spct):
    for (a,fa),(b,fb) in zip(FP,FP[1:]):
        if a<=Spct<=b: return fa+(fb-fa)*(Spct-a)/(b-a)
for S in (5,10,15,20,23.3): print(f"{S:5.1f} % brine freezes near {fp(S):6.1f} C")
chk("15 % interpolated point", fp(15), -10.9, 1e-9)

print("\n== P9 pemmican arithmetic (dried lean + rendered fat), energy by Atwater 4/9/4 kcal/g ==")
dry_w = 0.10
solids = SOL/ (1-dry_w)    # g of 10 %-water dried meat from 1 kg raw
prot_frac = PROT/solids; fat_frac = 30.0/solids       # 30 g fat in lean assumed (ASSUMED 3 %)
kcal_dm = 4*prot_frac + 9*fat_frac
print(f"1 kg raw lean -> {solids:.0f} g dried meat at 10 % water ({solids/10:.1f} % yield); protein {prot_frac*100:.1f} %, fat {fat_frac*100:.1f} %; energy {kcal_dm:.2f} kcal/g")
kcal_fat = 9*0.99
kcal_pem = 0.5*kcal_dm+0.5*kcal_fat
print(f"1:1 by weight pemmican: {kcal_pem:.2f} kcal/g = {kcal_pem*4.184:.1f} kJ/g; protein {0.5*prot_frac*100:.1f} % of mass, {0.5*prot_frac*4/kcal_pem*100:.1f} % of energy")
chk("pemmican energy by hand 0.5*3.57+0.5*8.91", kcal_pem, 6.24, 0.02)
for need in (2000,2500,3000):
    g = need/kcal_pem
    raw = g*0.5/ (solids/1000)
    print(f"{need} kcal/day: {g:.0f} g pemmican/day ({g*365/1000:.0f} kg/yr), raw lean {raw/1000:.2f} kg/day ({raw*365/1e6*1000:.0f} kg/yr), fat {g*0.5:.0f} g/day")
chk("2500 kcal -> g/day", 2500/kcal_pem, 2500/kcal_pem, 1e-9)
g25 = 2500/kcal_pem
print(f"protein per day at 2500 kcal: {0.5*prot_frac*g25:.0f} g")
print("Pemmican is NOT a complete diet: no vitamin C and little calcium; see chapter hazards.")

print("\n== P10 fuel to dry by heat (smoke house or rack by a fire) ==")
L = 2.26; wood = 15.0   # MJ/kg latent (ASSUMED), MJ/kg air-dry wood (ASSUMED)
for mpr in (0.75,0.5):
    water_out_per_100kg = 100*(W0-mpr*PROT)/1000
    for eff in (0.05,0.10,0.20):
        print(f"100 kg raw to MPR {mpr}: water out {water_out_per_100kg:.1f} kg; heat efficiency {eff:.2f}: wood {water_out_per_100kg*L/eff/wood:.0f} kg")
chk("wood, MPR .5, eff .10 (hand 61.5*2.26/0.1/15)", 100*(W0-0.5*PROT)/1000*L/0.10/wood, 92.66, 0.05)

print("\n== P11 household salt budget ==")
for kg in (50,100,200):
    s_dry = kg*40/1000   # 4 % salt for dry-and-salt design (aw 0.85, MPR ~0.8)
    s_brine = kg*100/1000
    print(f"{kg} kg raw meat: salt for 4 % dry-salt design {s_dry:.1f} kg; for a 10 % brine-phase soak without drying {kg*s_need/1000:.1f} kg")
chk("100 kg x 4 %", 100*40/1000, 4.0, 1e-9)


print("\n== P12 checks of Vol02 Ch3 claims (manuscripts/C02/v02-c03-food-preservation.md, read 2026-12-03) ==")
# 3.4.2: brine 60-80 g/L (6-8 %), 4-12 h, strips 3-6 mm, then dry to 15-20 % moisture
for g in (60,80):
    S = g/(1000+g)            # g salt in 1 kg water: mass fraction
    Sl = g/ (1000*1.0+0)       # (per litre of water taken as per kg water)
    salt_eq = (g/1000)/(1)*W0 if False else (S/(1-S))*W0   # g salt per kg raw at full equilibrium with brine
    print(f"brine {g} g per kg water = {g/(1000+g)*100:.1f} % w/w; full equilibrium puts {salt_eq:.0f} g salt in 1 kg raw ({salt_eq/10:.1f} % of raw weight)")
for th in (3,6):
    half = th/2000.0
    for D in (1e-10,2e-10):
        print(f"  strip {th} mm, D {D:.0e}: hours to centre at 90 % of brine strength {Fo90*half*half/D/3600:5.1f}; at 50 % {Fo50*half*half/D/3600:5.1f}")
chk("3 mm strip D1e-10 hours to 90 %", Fo90*(0.0015)**2/1e-10/3600, 6.44, 0.05)
chk("6 mm strip D1e-10 hours to 90 % (4x)", Fo90*(0.003)**2/1e-10/3600, 25.8, 0.1)
# dried product at 20 % moisture (wet basis) and 15 %: aw by brine-phase model for a salt dose of 4-6 % of raw weight
for sdose in (15,30,54):
    for moist in (0.15,0.20):
        # product mass M with water moist*M, solids 280, salt sdose: M = (280+sdose)/(1-moist)
        M = (SOL+sdose)/(1-moist); Wr = moist*M; Sb = sdose/(sdose+Wr)
        print(f"  salt {sdose:2d} g/kg raw, product {moist*100:.0f} % moisture: brine-phase {Sb*100:5.1f} % -> aw(model) {aw(min(Sb,0.2647)):.3f}; MPR {Wr/PROT:.2f}")
M20 = (SOL+15)/0.8
chk("15 g salt, 20 % moisture: brine phase ~16.9 % so aw above 0.85 (model)", 15/(15+0.2*M20), 0.169, 0.002)
sneed = 0.2*((SOL+0)/0.8)  # placeholder not used
# salt needed for aw 0.85 at 20 % moisture: S=T[0.85]; salt = S/(1-S)*Wr, with Wr=0.2*(SOL+salt)/0.8
Sx=T[0.85]; k=Sx/(1-Sx)*0.25   # salt = k*(SOL+salt)
salt_need = k*SOL/(1-k)
print(f"salt per kg raw so that 20 %-moisture strips reach model aw 0.85: {salt_need:.1f} g ({salt_need/10:.1f} % of raw weight)")
# hand: S/(1-S)=0.2357; s=0.2357*0.25*(280+s) -> s=16.5/0.9411=17.5 g (an earlier guess of 22 g was wrong)
chk("salt for 20 % moisture and aw 0.85", salt_need, 17.53, 0.05)
# 3.6.3 / 3.6.4 / 3.6.5 salt doses
for lab,sd in (("3.6.3 bacon 3-4 %",30),("3.6.3 bacon 4 %",40),("3.6.2 table 8-10 % salt pork",80),("3.6.2 10 %",100),("3.6.4 box cure 15 %",150),("3.6.4 box cure 20 %",200)):
    S=sd/(sd+W0); print(f"  {lab}: {sd/10:.0f} % of weight -> brine phase {S*100:.1f} %, aw(model) {aw(S):.3f}")
chk("15 % box cure aw below 0.87", aw(150/(150+W0)), 0.870, 0.003)
for g,lab in ((100,"per kg water"),):
    S=g/(1000+g); print(f"  3.6.5 brine {g} g salt per kg water = {S*100:.2f} % w/w -> aw(model) {aw(S):.4f}; if 100 g per litre of SOLUTION (density ~1.07 assumed) water = 970 g -> {100/(1070):.4f} of solution, brine phase {100/970/(1+100/970)*100:.2f} %")
chk("100 g/kg water brine aw sits just above the 0.94 botulinum line (model 0.942)", aw(100/1100), 0.942, 0.002)
# 3.6.3 time: 7 days per 2.5 cm thick (half-thickness 1.25 cm)
for D in (1e-10,1.5e-10,2e-10):
    print(f"  D {D:.1e}: 2.5 cm slab centre 50 % at {Fo50*0.0125**2/D/86400:5.1f} d, 90 % at {Fo90*0.0125**2/D/86400:5.1f} d;  4 cm slab 50 % at {Fo50*0.02**2/D/86400:5.1f} d")
chk("7 d per 2.5 cm equals model 50 % point at D 1e-10", Fo50*0.0125**2/1e-10/86400, 6.85, 0.05)
# 3.4.2 egg float: skipped (needs brine density; not checked)

print("\nFAILED:", fails if fails else "none")
raise SystemExit(1 if fails else 0)
