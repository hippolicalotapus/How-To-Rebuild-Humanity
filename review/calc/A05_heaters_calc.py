"""A05 Ch2B: rocket mass heater and masonry heater planning calculations.
Planning model only. Every assumption is labelled ASSUMED and is unverified.
Run: python3 review/calc/A05_heaters_calc.py > review/calc/A05_heaters_calc.out.txt
"""
import math
fails = []
def check(name, cond):
    print(("PASS  " if cond else "FAIL  ") + name)
    if not cond: fails.append(name)

SIG = 5.670e-8; R = 8.314; G = 9.81
# ---------- 1. Fuel, stoichiometry, flue gas ----------
print("== 1. Fuel and flue gas ==")
HD = 18.5            # MJ/kg oven-dry wood (as A01 Ch3)
MC = 0.20            # air-dry moisture, wet basis
LV = 2.44            # MJ/kg latent heat of water (approx, at 25 C)
HV_air = HD*(1-MC) - LV*MC     # MJ per kg air-dry wood
print(f"HV of 1 kg air-dry wood = {HD}*0.8 - {LV}*0.2 = {HV_air:.2f} MJ/kg (original: 14-15)")
check("air-dry HV within original 14-15 MJ/kg", 14.0 <= HV_air <= 15.0)
# ASSUMED ultimate analysis of dry wood (mass fractions)
C_, H_, O_ = 0.50, 0.06, 0.435
o2 = C_*1000/12 + H_*1000/4 - O_*1000/32           # mol O2 per kg dry wood
air_st = o2*32/1000/0.232                            # kg air per kg dry wood
print(f"O2 needed {o2:.1f} mol/kg dry; stoichiometric air {air_st:.2f} kg/kg dry wood (assumed C/H/O 50/6/43.5 %)")
check("stoich air between 5 and 6.5 kg/kg", 5 <= air_st <= 6.5)
Pamb = 101.325*(1-2.25577e-5*650)**5.25588*1000     # Pa at 650 m (central Alberta, ASSUMED elevation)
print(f"Ambient pressure at 650 m = {Pamb/1000:.1f} kPa")
def psat(Tc):   # Antoine, water, 1-100 C, mmHg -> Pa
    return 133.322*10**(8.07131-1730.63/(233.426+Tc))
def dewpoint(pv):
    lo, hi = 0, 100
    for _ in range(60):
        mid=(lo+hi)/2
        if psat(mid) < pv: lo=mid
        else: hi=mid
    return lo
check("Antoine psat(100 C) ~101.3 kPa", abs(psat(100)-101325)<1500)
print("lambda  H2O mol% wet flue  dew point C (at site pressure)")
dew = {}
for lam in (1.2, 1.6, 2.0, 2.5, 3.0):
    dry = 1-MC
    n_h2o = H_*1000/2*dry + MC*1000/18.015
    n_air = lam*air_st*dry/0.02897
    n_co2 = C_*1000/12*dry
    n_o2cons = o2*dry
    n_tot = n_air - n_o2cons + n_co2 + n_h2o
    x = n_h2o/n_tot
    dew[lam] = dewpoint(x*Pamb)
    print(f"{lam:5.1f}   {100*x:6.1f}          {dew[lam]:6.1f}")
check("dew point at lambda 1.6 between 40 and 55 C", 40 < dew[1.6] < 55)

# ---------- 2. House load -> wood per day ----------
print("\n== 2. Heat load and wood per day (design day) ==")
dT = 20-(-30)
eta_rmh = 0.75   # ASSUMED within original 70-85 %
print(f"design dT = {dT} K; eta {eta_rmh}; HV {HV_air:.1f} MJ/kg")
print("UA W/K  kWh/day  MJ/day  kg wood/day  burns of 10 kg")
rows={}
for UA in (60,100,150,200):
    kwh = UA*dT*24/1000; mj=kwh*3.6; kg = mj/(HV_air*eta_rmh)
    rows[UA]=kg
    print(f"{UA:5d}  {kwh:7.0f}  {mj:6.0f}  {kg:8.1f}    {kg/10:5.1f}")
check("UA 100: about 40 kg/day (3-4 burns of 10 kg)", 38<rows[100]<44)
UAmax3 = 3*15*HV_air*eta_rmh*1e6/(dT*24*3600)
print(f"Largest UA coverable at 3 burns x 15 kg/day = {UAmax3:.0f} W/K")

# ---------- 3. Gas flow, draft and pressure losses ----------
print("\n== 3. Draft budget for the 15 cm system ==")
M = 0.0295
def rho(Tc): return Pamb*M/(R*(Tc+273.15))
rho_ref = rho(20)
A = math.pi/4*0.15**2    # 0.0177 m2
print(f"Flow area {A*1e4:.0f} cm2 (original: 180 cm2)")
check("round 15 cm area ~177 cm2", abs(A*1e4-177)<3)
def run(burn_kgph, lam, bench_L, Ubench, Tpeak=None, f_barrel=0.35, f_riserloss=0.15,
        H_riser=1.1, H_barrel=0.85, H_chim=3.0, nbends=3, verbose=False):
    P = burn_kgph/3600*HV_air*1e6            # W
    mw = burn_kgph/3600                      # kg/s air-dry wood
    dry = mw*(1-MC)
    mair = lam*air_st*dry
    mdot = mw + mair                          # kg/s flue (water included in mw)
    cp = 1150.0                               # J/kgK ASSUMED flue average
    T_riser_out = 20 + (1-f_riserloss)*P/(mdot*cp)   # C
    T_riser_out = min(T_riser_out, 1300)
    T_bar_out = T_riser_out - f_barrel*P/(mdot*cp)
    # bench: exponential approach to mass temperature Tm (ASSUMED 40 C mean)
    Tm = 40.0; perim = math.pi*0.15
    NTU = Ubench*perim*bench_L/(mdot*cp)
    T_ex = Tm + (T_bar_out-Tm)*math.exp(-NTU)
    Qbench = mdot*cp*(T_bar_out-T_ex)
    # draft: riser up (mean of tunnel-end and riser-top), barrel down, chimney up
    T_riser_mean = 0.5*(T_riser_out + (T_riser_out+20)/2)   # crude: base cooler
    T_riser_mean = T_riser_out*0.85
    T_gap_mean = 0.5*(T_riser_out+T_bar_out)*0.8
    T_chim = T_ex - 15   # ASSUMED loss in chimney (warm, insulated)
    draft = G*((rho_ref-rho(T_riser_mean))*H_riser - (rho_ref-rho(T_gap_mean))*H_barrel
               + (rho_ref-rho(T_chim))*H_chim)
    # losses: sum K*rho*v^2/2 at local state
    def dyn(Tc, area): 
        v = mdot/(rho(Tc)*area); return 0.5*rho(Tc)*v*v
    Ag = 1.5*A
    loss = (1.5*dyn(20,A)               # air inlet (cold air through feed)
            + 1.0*dyn(T_riser_mean,A)   # feed to tunnel turn
            + 1.5*dyn(T_riser_out,A)    # riser top to gap, 180 deg turn
            + 1.0*dyn(T_bar_out,Ag)     # gap exit / barrel base
            + nbends*1.0*dyn((T_bar_out+T_ex)/2,A)
            + 0.035*(bench_L/0.15)*dyn((T_bar_out+T_ex)/2,A)   # friction f 0.035 ASSUMED rough cob
            + 1.0*dyn(T_ex,A) + 0.03*(H_chim/0.15)*dyn(T_chim,A) + 1.0*dyn(T_chim,A))
    if verbose:
        print(f"  P={P/1000:.1f} kW mdot={mdot*1000:.1f} g/s Triser_out={T_riser_out:.0f} C T_barrel_out={T_bar_out:.0f} C "
              f"T_exhaust={T_ex:.0f} C Qbench={Qbench/1000:.1f} kW draft={draft:.1f} Pa loss={loss:.1f} Pa")
    return dict(P=P,mdot=mdot,Tr=T_riser_out,Tb=T_bar_out,Tex=T_ex,Qb=Qbench,draft=draft,loss=loss)
print("Design point (burn 6.7 kg/h, lambda 2.0, bench 5.5 m, U 12 W/m2K, ASSUMED):")
d = run(6.7, 2.0, 5.5, 12, verbose=True)
check("exhaust temp above chimney dew point at design point", d["Tex"] > dew[2.0])
check("FINDING: design point is draft-limited (margin within +-5 Pa of zero)", abs(d["draft"]-d["loss"]) < 5)
print("\nExhaust temperature and draft margin vs bench length (burn 6.7 kg/h, lambda 2.0, U 12):")
print("L_m  T_exhaust_C  draft_Pa  loss_Pa  margin_Pa  bench_share_of_fire_%")
prevm=None; Lfail=None
for L in (2,4,5.5,8,12,16,20,30):
    r = run(6.7,2.0,L,12)
    marg=r["draft"]-r["loss"]
    print(f"{L:4.1f}  {r['Tex']:8.0f}   {r['draft']:7.1f}  {r['loss']:7.1f}  {marg:7.1f}   {100*r['Qb']/r['P']:6.1f}")
    if marg<0 and Lfail is None: Lfail=L
print(f"First bench length with negative margin in this table: {Lfail}")
print("\nU sensitivity at L=5.5 m (U is the least certain input):")
for U in (6,12,20):
    r=run(6.7,2.0,5.5,U); print(f"U={U:2d} W/m2K -> exhaust {r['Tex']:.0f} C, draft margin {r['draft']-r['loss']:.1f} Pa")
print("\nLambda sensitivity (air excess) at L=5.5 m, U 12:")
for lam in (1.5,2.0,3.0,4.0):
    r=run(6.7,lam,5.5,12); print(f"lambda={lam}: riser-out {r['Tr']:.0f} C, exhaust {r['Tex']:.0f} C, margin {r['draft']-r['loss']:.1f} Pa")
check("lower air excess gives hotter riser", run(6.7,1.5,5.5,12)["Tr"]>run(6.7,3.0,5.5,12)["Tr"])

# ---------- 4. Barrel surface and clearance ----------
print("\n== 4. Barrel surface temperature and wall clearance ==")
Ab = math.pi*0.57*0.88 + math.pi*0.285**2
print(f"Barrel area {Ab:.2f} m2 (57 cm x 88 cm incl. top)")
def surf_loss(Ts, eps=0.8, h=8.0):
    return (eps*SIG*((Ts+273.15)**4-293.15**4) + h*(Ts-20))   # W/m2
print("Share of 26.6 kW fire to barrel  -> barrel surface C (solved)")
Pfire = 6.7/3600*HV_air*1e6
for f in (0.20,0.30,0.40):
    q = f*Pfire/Ab
    lo,hi=20,900
    for _ in range(60):
        mid=(lo+hi)/2
        if surf_loss(mid)<q: lo=mid
        else: hi=mid
    print(f"  f={f:.2f}: barrel {f*Pfire/1000:.1f} kW, {q:.0f} W/m2, surface {lo:.0f} C")
print("Radiant flux on a wall facing the barrel (upper bound: infinite cylinder, F=r/d)")
r0=0.285
def wall_eq(Tb, clearance, eps=0.8, absorb=0.9, h=8.0):
    F = r0/(r0+clearance)
    q = absorb*F*eps*SIG*((Tb+273.15)**4-293.15**4)
    lo,hi=20,600
    for _ in range(60):
        mid=(lo+hi)/2
        if h*(mid-20)+0.9*SIG*((mid+273.15)**4-293.15**4) < q: lo=mid
        else: hi=mid
    return F,q,lo
print("Tbarrel C  clearance m  F      flux W/m2  bare-wall steady surface C")
for Tb in (250,350,450):
    for c in (0.3,0.6,1.0):
        F,q,Tw = wall_eq(Tb,c)
        print(f"  {Tb:4d}      {c:4.1f}     {F:5.2f}  {q:8.0f}   {Tw:6.0f}")
F,q,Tw = wall_eq(350,1.0)
check("FINDING: at 350 C barrel, 1 m unshielded wall still reaches about 100 C (not safe by distance alone)", Tw>=100)
F,q,Tw275 = wall_eq(275,1.0)
check("at the solved 275 C barrel (40 % share), 1 m wall surface under 80 C", Tw275<80)
F,q,Tw450 = wall_eq(450,0.6)
check("at 450 C barrel, 0.6 m unshielded: wall surface above 100 C (shield needed)", Tw450>100)

# ---------- 5. Thermal mass: bench and masonry heater ----------
print("\n== 5. Thermal storage ==")
rho_m, cp_m = 1700.0, 900.0   # clay-sand mass ASSUMED
Vb = 5.5*0.55*0.50 - A*5.5
mb = Vb*rho_m
print(f"Bench volume {Vb:.2f} m3, mass {mb:.0f} kg, heat capacity {mb*cp_m/1e6:.2f} MJ/K")
for burn in (5,10,15):
    Qin = burn*HV_air*eta_rmh
    print(f"Burn {burn:2d} kg -> {Qin:5.0f} MJ delivered; if 70 % goes to the bench its mean rise = {0.7*Qin*1e6/(mb*cp_m):.0f} K")
rise10 = 0.7*10*HV_air*eta_rmh*1e6/(mb*cp_m)
check("10 kg burn raises this bench by 30-60 K", 30<rise10<60)
# lumped periodic model
def periodic(Cth, UA, burns, hburn=1.5, Tr=20.0, qfrac=1.0, days=6, dt=60):
    T=Tr; out=[]
    t=0.0
    n=int(days*86400/dt)
    for i in range(n):
        tod=(i*dt)%86400/3600.0
        q=0.0
        for (start,Q) in burns:
            if start<=tod<start+hburn: q+=Q*1e6/(hburn*3600)
        T += dt*(q*qfrac-UA*(T-Tr))/Cth
        out.append((i*dt/3600,T))
    last=[T for t,T in out if t>=(days-1)*24]
    return min(last),max(last),sum(last)/len(last)
print("Masonry heater lumped model (ASSUMED: 2000 kg brick, cp 900, 6 m2 surface, h 9 W/m2K, 1 burn/day 10 kg, 80 % kept):")
Cm=2000*900; UAm=6*9.0
Qb=10*HV_air*0.80
tau=Cm/UAm/3600
print(f"time constant C/UA = {tau:.1f} h; burn {Qb:.0f} MJ; mean power {Qb/86.4:.2f} kW; mean surface rise = {Qb/86.4*1000/UAm:.0f} K")
mn,mx,av=periodic(Cm,UAm,[(7.0,Qb)])
print(f"one burn/day: surface min {mn:.0f} C, max {mx:.0f} C, mean {av:.0f} C")
mn2,mx2,av2=periodic(Cm,UAm,[(7.0,Qb/2),(19.0,Qb/2)])
print(f"two half burns/day: surface min {mn2:.0f} C, max {mx2:.0f} C, mean {av2:.0f} C")
check("one burn/day peaks above 60 C surface (contact hazard)", mx>60)
check("two half burns/day gives lower peak than one burn", mx2<mx)
alpha=0.7/(1800*900)
for L in (0.1,0.2,0.3):
    tauw=4*L*L/(math.pi**2*alpha)/3600
    print(f"  wall thickness {L*100:.0f} cm: one-sided slab time constant {tauw:.1f} h (alpha {alpha:.2e} m2/s)")
check("20 cm wall time constant 8-14 h", 8<4*0.04/(math.pi**2*alpha)/3600<14)
print("Peak surface (C) vs burn size, one burn/day:")
for kg in (5,10,15,20):
    print(f"  {kg:2d} kg -> {periodic(Cm,UAm,[(7.0,kg*HV_air*0.8)])[1]:.0f}")
print("Mass needed to keep peak surface <= 60 C for 10 kg one burn/day (bisection):")
lo,hi=500,8000
for _ in range(40):
    mid=(lo+hi)/2
    if periodic(mid*900,UAm*mid/2000,[(7.0,Qb)],days=5)[1]>60: lo=mid
    else: hi=mid
print(f"  about {hi:.0f} kg of mass if the surface area scales with mass (UA proportional to mass)")

# ---------- 6. Contact burn ----------
print("\n== 6. Contact burn time on ceramics/stone (BS EN 13202 table as quoted in IEEE PSTC slides) ==")
tab=[(1,80),(10,66),(100,56),(1000,47),(10000,44)]
for t,T in tab: print(f"  {t:6d} s : contact-surface limit {T} C")
check("a 90 C masonry surface exceeds the 1 s limit of 80 C", 90>80)
check("a 60 C masonry surface exceeds the 100 s limit of 56 C", 60>56)

# ---------- 7. Chimney wall temperature vs insulation ----------
print("\n== 7. Chimney inner-wall temperature vs insulation (outdoor, -30 C) ==")
Tg=80.0; To=-30.0; hi_=10.0; ho_=25.0   # film coefficients ASSUMED
print(f"gas {Tg} C, outdoor {To} C, dew point {dew[1.6]:.0f} C (lambda 1.6)")
print("insulation mm  R m2K/W  inner wall C  condenses?")
res={}
for mm in (0,25,50,100):
    R_ins = (mm/1000)/0.04
    Rt = 1/hi_ + R_ins + 1/ho_
    Tw = Tg - (Tg-To)*(1/hi_)/Rt
    res[mm]=Tw
    print(f"  {mm:4d}        {R_ins:5.2f}     {Tw:6.1f}      {'YES' if Tw<dew[1.6] else 'no'}")
check("uncoated outdoor pipe below dew point", res[0]<dew[1.6])
check("50 mm insulation keeps wall above dew point", res[50]>dew[1.6])

# ---------- 8. Drying the bench ----------
print("\n== 8. Water in a new bench and drying time ==")
w_frac=0.15   # ASSUMED gravimetric moisture of tamped mix relative to dry mass
dry_mass = mb
water = w_frac*dry_mass
E = water*2.26
print(f"dry mass {dry_mass:.0f} kg; water at {w_frac*100:.0f} % = {water:.0f} kg (L); latent {E:.0f} MJ")
for rate in (5,10,15):
    print(f"  at {rate} L/day lost -> {water/rate:.0f} days to dry")
check("water content of a 1.4 m3 bench is hundreds of litres", 200<water<600)
print("Early-fire ration: a 20 min fire of 1.5 kg wood gives (80 % to bench) "
      f"{1.5*HV_air*0.8:.0f} MJ, mean bench rise {1.5*HV_air*0.8*1e6/(mb*cp_m):.0f} K, would evaporate at most {1.5*HV_air*0.8/2.26:.1f} L if all went to drying")

# ---------- 9. Air supply ----------
print("\n== 9. Room air used ==")
mdot_air = 2.0*air_st*0.8*6.7/3600
vol = mdot_air/rho(20)*3600
print(f"Combustion air at lambda 2, 6.7 kg/h: {mdot_air*1000:.1f} g/s = {vol:.0f} m3/h (original stove figure 10-20 m3/h)")
print("\nFAILED CHECKS:", fails if fails else "none")
