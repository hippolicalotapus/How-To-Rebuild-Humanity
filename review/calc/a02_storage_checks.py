"""A02 grain and root storage arithmetic. Run: python3 -I review/calc/a02_storage_checks.py > review/calc/a02_storage_checks.out.txt
Sources read 2026-12-03 (through a page summariser, not as primary PDFs): Alberta Agriculture grain-storage FAQ (max moisture, straight grade);
Alberta Grains 'safely stored' article (spoilage zones); U of Minnesota Extension grain-bin safety (4 s knee-deep, 20 s buried).
Physical constants marked ASSUMED are typical textbook values NOT checked against a primary source this run.
All assertions must pass; printed tables are copied into the chapter."""
import math
fails = []
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.4f} want {want:.4f} tol {tol}")
    if not ok: fails.append(name)

# ---- T1 drying: water to remove (wet basis) ----
def final_mass(M0, m0, mf): return M0*(1-m0)/(1-mf)
def water_removed(M0, m0, mf): return M0 - final_mass(M0, m0, mf)
print("== T1 water to remove, wet basis ==")
for m0 in (0.16, 0.18, 0.20, 0.22):
    print(f"1000 kg from {m0*100:.0f}% to 14.0%: final {final_mass(1000,m0,0.14):.1f} kg, water {water_removed(1000,m0,0.14):.1f} kg")
chk("1000 kg 18->14", water_removed(1000,.18,.14), 46.5116, 0.001)
chk("dry matter conserved", final_mass(1000,.18,.14)*(1-.14), 820.0, 1e-9)
# fuel for heated-air drying: latent heat 2.26 MJ/kg (ASSUMED textbook, at 100C); dryer efficiency assumed; wood 15 MJ/kg air-dry (ASSUMED)
L = 2.26; wood = 15.0
print("fuel wood (kg) to dry 1000 kg 18->14 by heat alone, by dryer efficiency (ASSUMED):")
w = water_removed(1000,.18,.14)
for eff in (0.2, 0.35, 0.5):
    print(f"  eff {eff:.2f}: {w*L/eff/wood:.1f} kg wood")
chk("wood at eff .35", w*L/0.35/wood, 20.02, 0.05)

# ---- T2 blending to a target moisture (wet grain + dry grain) ----
print("== T2 blend ==")
def blend(M1,m1,M2,m2): return (M1*m1+M2*m2)/(M1+M2)   # water mass is additive, wet basis
mb = blend(200,0.18,800,0.12)
print(f"200 kg at 18% + 800 kg at 12% -> {mb*100:.2f}%")
chk("blend", mb, 0.132, 1e-9)
# dry grain needed per kg wet grain to reach target t: x = (m1 - t)/(t - m2)
def dry_per_wet(m1,m2,t): return (m1-t)/(t-m2)
x = dry_per_wet(0.18,0.11,0.14)
print(f"dry (11%) per kg of wet (18%) to reach 14.0%: {x:.3f} kg")
chk("dry per wet", x, 4/3, 1e-9)
print("WARNING printed in chapter: a blend of 18% and 11% grain is NOT safe at once; moist kernels still re-wet neighbours, so blend, then dry/aerate, and watch it.")

# ---- T3 oven moisture test: wet-basis, scale resolution ----
print("== T3 oven moisture, scale step ==")
def moist(Mw, Md): return (Mw-Md)/Mw
chk("moisture example", moist(250.0, 217.5), 0.13, 1e-9)
for step in (1.0, 0.1):
  for Mw in (100,250,500):
    err = 2*0.5*step/Mw*100   # worst case both readings +-half step -> loss +-step
    print(f"step {step} g, sample {Mw} g: worst-case error +-{err:.2f} percentage points")
chk("100 g, 1 g step", 2*0.5*1.0/100*100, 1.0, 1e-9)
need = lambda step, tgt_pts: 2*0.5*step/(tgt_pts/100)
print(f"sample for +-0.25 pt with 1 g step: {need(1.0,0.25):.0f} g; with 0.1 g step: {need(0.1,0.25):.0f} g")
chk("400 g", need(1.0,0.25), 400, 1e-9)

# ---- T4 bin capacity and ration ----
print("== T4 bin and ration ==")
rho = 780.0  # kg/m3 wheat bulk density ASSUMED illustrative; measure your own lot with a calibrated container
def cyl_vol(d,h): return math.pi*(d/2)**2*h
V = cyl_vol(2.0, 2.0)
print(f"cylindrical bin d=2.0 m, filled depth 2.0 m: {V:.2f} m3 -> {V*rho:.0f} kg at {rho:.0f} kg/m3")
chk("volume", V, 6.2832, 0.001)
chk("mass", V*rho, 4900.9, 0.5)
kcal_need = 2500; share = 0.70; kcal_kg = 3400  # ASSUMED, approx wheat; check
kg_py = kcal_need*share*365/kcal_kg
print(f"grain for 70% of 2500 kcal/day: {kg_py:.0f} kg/person-year (assumed 3400 kcal/kg)")
chk("per person-year", kg_py, 187.9, 0.1)
print(f"persons fed for a year by the 2x2 m bin: {V*rho/kg_py:.1f}")
# dimension a bin for N people with storage reserve factor
def bin_height(n_people, d, reserve=1.25):
    mass = n_people*kg_py*reserve
    return mass/rho/(math.pi*(d/2)**2)
print(f"bin d=2.0 m for 5 people x1.25 reserve: fill depth {bin_height(5,2.0):.2f} m")
chk("height (hand: 5*188*1.25/780/pi = 0.479)", bin_height(5,2.0), 0.479, 0.002)

# ---- T5 heat from respiration (stoichiometric) ----
print("== T5 respiration heat ==")
dHc = 2803e3   # J/mol glucose complete oxidation (standard textbook value, ASSUMED not source-checked here)
M_glu = 0.18016
q_per_kg_dm = dHc/M_glu          # J per kg glucose-equivalent dry matter
print(f"heat per kg dry matter respired (as glucose): {q_per_kg_dm/1e6:.2f} MJ/kg")
chk("MJ/kg", q_per_kg_dm/1e6, 15.56, 0.02)
cp = 1.6e3   # J/kg/K wheat ASSUMED 1.5-1.8
for m in (0.14, 0.18):
    dm_frac = 1-m
    for loss in (0.005, 0.01, 0.02):
        # loss is fraction of dry matter; adiabatic rise per kg of grain
        dT = loss*dm_frac*q_per_kg_dm/cp
        print(f"moisture {m*100:.0f}%, dry-matter loss {loss*100:.1f}%: adiabatic rise {dT:.0f} K")
dT1 = 0.01*0.86*q_per_kg_dm/cp
chk("1% DM loss, 14% moisture", dT1, 83.6, 0.5)
# real heating is limited by water evaporation and heat loss; this number is an upper bound, not a prediction

# ---- T6 conduction time constant of a bin ----
print("== T6 cooling time constant (infinite cylinder first mode) ==")
for k in (0.12, 0.15, 0.20):   # W/m/K ASSUMED
    alpha = k/(rho*cp)
    for R in (1.0, 1.5, 2.5):
        tau = R**2/(5.783*alpha)/86400
        print(f"k {k:.2f} R {R:.1f} m: alpha {alpha:.2e} m2/s, tau {tau:.1f} d")
alpha = 0.15/(rho*cp); tau = 1.5**2/(5.783*alpha)/86400
chk("tau R1.5 k.15", tau, 37.4, 0.5)
t99 = tau*math.log(100)
print(f"to remove 99% of an initial centre excess: {t99:.0f} d for R=1.5 m, k=0.15 (first mode only; valid late in cooling)")
chk("t99", t99, 172.5, 3)
# R^2 scaling
chk("tau scales R^2", (2.5**2/5.783/alpha/86400)/tau, (2.5/1.5)**2, 1e-9)

# ---- T7 stack ventilation of a cellar ----
print("== T7 stack ventilation ==")
g = 9.81
def stack_flow(A_each, H, Tin_C, Tout_C, Cd=0.5):
    Ti, To = Tin_C+273.15, Tout_C+273.15
    dP_head = g*H*abs(Ti-To)/max(Ti,To)   # m2/s2 equivalent (head)
    return Cd*A_each*math.sqrt(2*dP_head)   # one opening area for each of in and out: use area of one (series ~ A/sqrt2) -> see note
# two equal openings in series: effective area = A/sqrt(2)
def stack_flow_two(A, H, Tin_C, Tout_C, Cd=0.5):
    return stack_flow(A/math.sqrt(2), H, Tin_C, Tout_C, Cd)
A = math.pi*0.05**2   # 100 mm pipe
print('NOTE: when outside air is warmer than the cellar the flow direction reverses and the row below is not useful ventilation')
for dT_out in (-30, -10, 0, 10):
    q = stack_flow_two(A, 2.0, 4.0, dT_out)
    print(f"two 100 mm pipes, height difference 2.0 m, cellar 4C outside {dT_out}C: {q*3600:.1f} m3/h")
q = stack_flow_two(A, 2.0, 4.0, -10)
chk("flow at -10C (hand: 0.5*0.005554*sqrt(2*0.991)=3.91e-3 m3/s)", q*3600, 14.07, 0.05)
# Heat to carry away: respiration ASSUMED 0.015 W/kg for stored potatoes at about 4C
Q = 800*0.015
rho_a, cpa = 1.25, 1005.0
dTair = 2.0
flow_needed = Q/(rho_a*cpa*dTair)
print(f"heat {Q:.0f} W; flow to hold 2 K above intake: {flow_needed*3600:.1f} m3/h")
chk("needed flow", flow_needed*3600, 17.2, 0.3)
# heat lost by venting at -10 outside when cellar 4C, flow q
loss = q*rho_a*cpa*(4-(-10))
print(f"sensible heat carried out at {q*3600:.1f} m3/h and outside -10C: {loss:.0f} W (vs produce heat {Q:.0f} W)")
chk("vent loss W (hand: 14.07/3600*1.25*1005*14)", loss, 68.8, 0.5)

# ---- T8 freeze buffer of stored produce ----
print("== T8 freeze buffer ==")
M = 800; cpp = 3.4e3   # J/kg/K potato ASSUMED
sens = M*cpp*(4-(-1))/1e6
print(f"sensible heat from +4C to -1C for 800 kg: {sens:.1f} MJ")
chk("sensible", sens, 13.6, 0.05)
for loss_W in (25, 50, 100, 200):
    print(f"net loss {loss_W} W -> {sens*1e6/loss_W/86400:.1f} days to reach -1C from +4C (sensible only; ignores latent heat)")
chk("100 W", sens*1e6/100/86400, 1.574, 0.01)
latent = M*0.78*334e3/1e6
print(f"latent heat of freezing the water in it (78% water ASSUMED, 334 kJ/kg): {latent:.0f} MJ - but frozen potatoes are spoiled; do not count it as protection")

# ---- T9 storage-loss ladder ----
print("== T9 storage loss compounding ==")
def start_needed(F, x, n): return F/((1-x)**n)
for x in (0.01, 0.02, 0.04):
    print(f"monthly loss {x*100:.0f}%: keep {start_needed(100,x,6):.1f} kg in store per 100 kg wanted after 6 months; remaining of 100 after 6 mo {100*(1-x)**6:.1f}")
chk("2%/6 mo (hand: 100/0.98^6 = 112.89)", start_needed(100,.02,6), 112.89, 0.01)
# mice
mice, g_day, days = 50, 3.0, 180   # ASSUMED
print(f"{mice} mice x {g_day} g/day x {days} d = {mice*g_day*days/1000:.0f} kg")
chk("mouse loss", mice*g_day*days/1000, 27.0, 1e-9)
# engulfment (source: UMN)
print("engulfment (UMN): knee-deep in 4 s, buried in 20 s -> a rescuer cannot reach from outside in time; prevention only.")
print("\nFAILS:", fails if fails else "none")
raise SystemExit(1 if fails else 0)
