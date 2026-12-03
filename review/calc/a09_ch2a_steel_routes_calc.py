"""A09 Vol09 Ch2 Parts 2.1-2.3 and R2-R5 calculations: cementation diffusion and fuel,
crucible charge carbon balance and pot sizing, blast-furnace round/air/slag/wood balance,
blast power (people, water wheel), cupola charge energy and blast.
Run: python3 a09_ch2a_steel_routes_calc.py  (output saved beside it as a09_ch2a_steel_routes_calc.out.txt)
SOURCES / STATUS (no outside page was fetched this run; physical constants and data below are
RECALLED standard textbook values and are labelled so; nothing here was tested):
 - C diffusion in austenite D = D0 exp(-Q/RT), D0 = 2.3e-5 m2/s, Q = 148 kJ/mol (Callister-type textbook values, recalled).
 - Fe-C diagram: A1 727 C, eutectic 4.3 %C at 1147 C, gamma solubility 2.14 % at 1147 C (recalled);
   linear interpolations of gamma solubility and of the liquidus 1538-55*C are MY approximations.
 - Heat capacities, latent heats, combustion values: recalled round numbers. ASSUMED items are marked.
"""
import math
P=print
R=8.314

P("== 1. CEMENTATION: carbon diffusion into a plate (bar) with constant surface carbon, both faces")
D0=2.3e-5; Q=148e3
def D(Tc): return D0*math.exp(-Q/(R*(Tc+273.15)))
def Cs_gamma(Tc):  # linear between (727,0.77) and (1147,2.14): approximation
    return 0.77+(2.14-0.77)*(Tc-727)/(1147-727)
def mean_frac(Fo):  # Fo = D t / l^2, l = half thickness; fraction of (Cs-C0) reached by the MEAN concentration
    s=0.0
    for n in range(0,200):
        k=2*n+1
        s+=8/(k*k*math.pi**2)*math.exp(-k*k*math.pi**2*Fo/4)
    return 1-s
def centre_frac(Fo):
    s=0.0
    for n in range(0,200):
        k=2*n+1
        s+=(4/math.pi)*((-1)**n)/k*math.exp(-k*k*math.pi**2*Fo/4)
    return 1-s
def solve(f,target):
    lo,hi=1e-6,50.0
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)<target: lo=mid
        else: hi=mid
    return (lo+hi)/2
C0=0.05
P("T(C)  D(m2/s)    Cs%(approx)")
for T in (900,950,1000,1050):
    P(f"{T}  {D(T):.3e}  {Cs_gamma(T):.2f}")
P("ratio D(1050)/D(1000) = %.2f  (time shortens by factor 1/%.2f = %.2f per +50 C); D(950)/D(900)=%.2f"%(D(1050)/D(1000),D(1050)/D(1000),D(1000)/D(1050),D(950)/D(900)))
P("\nDays at temperature for the CENTRE to reach 0.6 %C, and the MEAN to reach 0.8 %C and 1.0 %C (C0 0.05; Cs from interpolation)")
P("bar thick(mm) T(C) | centre0.6 d | mean0.8 d | mean1.0 d")
tab={}
for th in (6,8,12):
    l=th/2*1e-3
    for T in (900,950,1000,1050):
        cs=Cs_gamma(T)
        res=[]
        for kind,tgt in (("c",0.6),("m",0.8),("m",1.0)):
            frac=(tgt-C0)/(cs-C0)
            f=centre_frac if kind=="c" else mean_frac
            Fo=solve(f,frac)
            t=Fo*l*l/D(T)/86400
            res.append(t)
        tab[(th,T)]=res
        P(f"{th:5d} {T:5d} | {res[0]:8.2f} | {res[1]:8.2f} | {res[2]:8.2f}")
P("\nworked check, 8 mm bar, 1000 C, centre to 0.6 %: ", end="")
l=4e-3; cs=Cs_gamma(1000); frac=(0.6-C0)/(cs-C0); Fo=solve(centre_frac,frac)
P(f"frac {frac:.3f}  Fo {Fo:.3f}  t = Fo*l^2/D = {Fo*l*l/D(1000)/86400:.2f} days")
P("thickness scaling 6 mm vs 8 mm: time ratio (6/8)^2 = %.3f ; days saved from 4.5 d = %.2f"%((6/8)**2,4.5*(1-(6/8)**2)))
# surface-skin depth after 24 h at 1000 C (error-function depth, 0.4 %C contour) for 'skin only' statement
from math import erf
def erfinv(y):
    lo,hi=0,5
    for _ in range(200):
        m=(lo+hi)/2
        if erf(m)<y: lo=m
        else: hi=m
    return (lo+hi)/2
cs=Cs_gamma(1000)
for hours in (24,48):
    x=2*erfinv(1-(0.4-C0)/(cs-C0))*math.sqrt(D(1000)*hours*3600)
    P(f"depth where C=0.4 % after {hours} h at 1000 C: {x*1000:.2f} mm (semi-infinite solid)")
P("\nWarm-up of the packed box (charcoal powder, k 0.1 W/mK, bulk density 250 kg/m3, cp 1.0 kJ/kgK: ALL ASSUMED)")
k=0.1; rho=250; cp=1000; alpha=k/(rho*cp)
Lh=0.075   # half width of 15 cm box
Fo95=solve(lambda F:1-(4/math.pi)*math.exp(-math.pi**2*F/4),0.95)
P(f"alpha {alpha:.2e} m2/s ; Fo for centre to reach 95 % of step = {Fo95:.2f} ; t = {Fo95*Lh*Lh/alpha/3600:.1f} h (box centre lags the furnace by this)")

P("\n-- Cementation fuel (ALL INPUTS ASSUMED; sensitivity, not a measurement)")
cH=29.0 # MJ/kg charcoal, dry, recalled
def flue_eff(lam,Tf=1000.0,carbon=0.85):
    air=carbon*(32/12)/0.232*lam   # kg air per kg charcoal: C+O2, air 23.2 % O2 by mass
    gas=air+1-0.15*0 # approx mass of products ~ air + fuel
    sens=gas*1.25*(Tf-20)/1000.0   # MJ per kg charcoal lost with flue gas at furnace temperature
    return max(0.0,1-sens/cH),air,sens
for lam in (1.2,1.5,2.0):
    e,a,s=flue_eff(lam)
    P(f"excess air x{lam}: air {a:.1f} kg/kg, flue loss {s:.1f} MJ/kg, usable fraction {e*100:.0f} % (flue gas leaves at furnace temp)")
rows=[]
for label,area,kw,L in (("low",2.5,0.5,0.35),("mid",3.1,0.8,0.30),("high",4.0,1.0,0.25)):
    q=kw*(1000-20)/L/1000   # kW/m2  conduction through wall
    loss_kW=q*area
    hold_h=6*24
    GJ=loss_kW*hold_h*3600/1e6
    rows.append((label,q,loss_kW,GJ))
    P(f"{label}: wall k {kw} W/mK, thick {L} m, area {area} m2 -> {q:.2f} kW/m2, {loss_kW:.1f} kW, {GJ:.2f} GJ over 6 d hold")
load_kg=19.0
for label,q,lk,GJ in rows:
    for lam in (1.2,2.0):
        e,_,_=flue_eff(lam)
        ch=GJ*1000/ (cH*e)
        P(f"  {label}, excess {lam}: charcoal for hold {ch:.0f} kg = {ch/load_kg:.1f} kg per kg of 19 kg steel (+ about 10 % for warm-up)")
bars_heat=load_kg*0.65*(1000-20)/1000
P(f"sensible heat of the 19 kg of bars alone: {bars_heat:.1f} MJ = {bars_heat/cH:.2f} kg charcoal at 100 % (negligible vs losses)")
carbon_absorbed=load_kg*(0.9-0.05)/100
P(f"carbon actually absorbed by the bars: {carbon_absorbed*1000:.0f} g, i.e. {carbon_absorbed/0.85*1000:.0f} g charcoal at 85 % C")

P("\n== 2. CRUCIBLE CHARGE: carbon balance, sizing, energy")
Cc=3.5; Cw=0.05
P("fraction of cast iron x for target C (Cc 3.5, Cw 0.05):  x=(Ct-Cw)/(Cc-Cw)")
for Ct in (0.4,0.6,0.8,1.0,1.2,1.5):
    x=(Ct-Cw)/(Cc-Cw)
    P(f"target {Ct:.1f} %C -> cast iron {x*100:.1f} % of charge")
P(f"check original 27/73: {0.27*Cc+0.73*Cw:.2f} %C ; R3.3 batch 0.7 kg CI + 1.8 kg wrought: {(0.7*Cc+1.8*Cw)/2.5:.2f} %C ; 1:5 spring mix {(1*Cc+5*Cw)/6:.2f} %C")
P("sensitivity of the R3.3 batch to the assumed carbon of each ingredient:")
for cc in (3.0,3.5,4.0):
    for cw in (0.02,0.05,0.15):
        P(f"  cast iron {cc} %, wrought {cw} % -> {(0.7*cc+1.8*cw)/2.5:.2f} %C")
P("with burn-off b (fraction of carbon lost) 0, 10, 20 %: ",", ".join(f"{(0.7*3.5+1.8*0.05)/2.5*(1-b):.2f}" for b in (0,0.1,0.2)))
P("\nLiquidus approx 1538-55*C (C <= 1.5; approximation to recalled diagram)")
for Ct in (0.1,0.6,1.0,1.5):
    P(f"  {Ct:.1f} %C liquidus about {1538-55*Ct:.0f} C ; pour needs about +50 to +100 C = {1538-55*Ct+50:.0f}-{1538-55*Ct+100:.0f} C")
P("grey iron (3.5 %C, 2 %Si) melts roughly 1150-1250 C: cast-iron-only pots need far less heat (recalled)")
def frustum(h,Rt,Rb): return math.pi*h/3*(Rt*Rt+Rt*Rb+Rb*Rb)
P("\nPot sizing. Loose charge volume = mass /(7.8 g/cm3 x packing); packing 0.30-0.45 for pieces <= 3 cm (ASSUMED)")
for m in (2.55,):
    for pk in (0.30,0.37,0.45):
        P(f"  charge {m} kg packing {pk:.2f}: loose volume {m/7.8/pk*1000:.0f} cm3")
for name,h,Rt,Rb,wall in (("pot A 15 cm tall",13.0,5.0,4.0,2.0),("pot B 20 cm tall",17.0,6.0,4.5,2.0)):
    Vi=frustum(h,Rt,Rb)
    Vo=frustum(h+wall,Rt+wall,Rb+wall)
    mass=(Vo-Vi)*1.9/1000
    P(f"  {name}: inside depth {h} cm, radii {Rt}/{Rb} cm: inside volume {Vi:.0f} cm3 ; 2/3 full = {Vi*2/3:.0f} cm3 ; fired clay mass approx {mass:.2f} kg (1.9 g/cm3 ASSUMED)")
    for pk in (0.30,0.37,0.45):
        P(f"      loose charge mass that fits in 2/3 of the volume at packing {pk:.2f}: {Vi*2/3*7.8*pk/1000:.2f} kg")
    P(f"      molten volume of 2.4 kg at 6.9 g/cm3: {2400/6.9:.0f} cm3")
Vi=frustum(17,6,4.5); mass=(frustum(19,8,6.5)-Vi)*1.9/1000
P("\nMelt energy for 2.4 kg steel, 20 -> 1550 C: cp avg 0.75 kJ/kgK (ASSUMED), latent 0.27 MJ/kg")
E_steel=2.4*(0.75*(1550-20)/1000+0.27)
E_pot=mass*1.1*(1550-20)/1000
P(f"steel {E_steel:.1f} MJ ; pot {mass:.2f} kg x 1.1 kJ/kgK to 1550 = {E_pot:.1f} MJ ; total {E_steel+E_pot:.1f} MJ")
for eff in (0.03,0.05,0.08):
    fuel=(E_steel+E_pot)/eff/cH
    P(f"  furnace efficiency {eff*100:.0f} %: charcoal {fuel:.1f} kg per melt = {fuel/2.4:.1f} kg per kg steel (about {fuel/2.4*5:.0f} kg dry wood per kg at 20 % char yield)")
P("each melt also needs the pot pre-heated and the furnace brought up: these are inside the efficiency band.")

P("\n== 3. BLAST FURNACE: round balance, air, slag, wood, hearth")
O2_air=0.209
def air_per_kgC_CO(T=0.0): return (0.5*(1/0.012)*0.0224)/O2_air   # m3 STP per kg carbon to CO
aCO=air_per_kgC_CO(); aCO2=2*aCO
P(f"air per kg carbon (STP): to CO {aCO:.2f} m3 ; to CO2 {aCO2:.2f} m3")
rate_t_wk=3.0
rate=rate_t_wk*1000/168
P(f"3 t/week = {rate:.1f} kg/h ; 1 t/wk = {1000/168:.1f} ; 17 t/wk = {17000/168:.0f} kg/h")
for name,t in (("1 t/wk",1.0),("3 t/wk",3.0),("17 t/wk",17.0)):
    r=t*1000/168
    for cpk in (1.3,):
        air=r*cpk*aCO
        P(f"  {name}: {r:.1f} kg/h x {cpk} kg C/kg x {aCO:.2f} = {air:.0f} m3/h = {air/60:.2f} m3/min (STP)")
P("\nRound R4.5: 30 kg charcoal (85 % C), 40 kg roasted ore, 6-10 kg lime; recovery of ore Fe to iron 0.90 (ASSUMED), pig iron 94 % Fe (ASSUMED)")
fe_in_ore=(0.30,0.35,0.40,0.50,0.60)
P("roasted-ore Fe %  | iron/round kg | charcoal kg per kg iron | interval for 17.9 kg/h (min) | iron per h if round every 20 / 30 min (kg/h) | t/week at 20 / 30 min")
for fe in fe_in_ore:
    ir=40*fe*0.90/0.94
    P(f"  {fe*100:4.0f} | {ir:5.1f} | {30/ir:4.2f} | {ir/rate*60:5.0f} | {ir*3:5.0f} / {ir*2:5.0f} | {ir*3*168/1000:4.1f} / {ir*2*168/1000:4.1f}")
C_round=30*0.85
P("t/week if a round (40 kg ore) is charged every 25 min (2.4 rounds/h): "+", ".join(f"Fe {fe*100:.0f}%: {40*fe*0.90/0.94*2.4*168/1000:.1f}" for fe in fe_in_ore))
P("case-hardening skin depth scaling (sqrt t) from 2.26 mm at 24 h, 1000 C: 2 h %.2f mm, 4 h %.2f mm"%(2.26*math.sqrt(2/24),2.26*math.sqrt(4/24)))
P(f"carbon in the round {C_round:.1f} kg -> at 1.3 kg C per kg iron = {C_round/1.3:.1f} kg iron per round; at 17.9 kg/h the round lasts {C_round/1.3/rate*60:.0f} min")
P(f"air for one round to CO: {C_round*aCO:.0f} m3 -> at a 25 min round {C_round*aCO/25:.1f} m3/min ; at a 66 min round {C_round*aCO/66:.1f} m3/min (table says 1.7)")
P("\nOre per 30 kg charcoal needed for 1.5 kg charcoal per kg iron (20 kg iron per round) at ore Fe %: ore = 20*0.94/(Fe*0.90)")
for fe in fe_in_ore:
    P(f"  ore {fe*100:.0f} % Fe: {20*0.94/(fe*0.90):.0f} kg ore per 30 kg charcoal")
P("\nSlag per kg iron: oxides = 1 - Fe/0.699 of ore (all Fe as Fe2O3), plus 2 % Fe lost, lime flux CaO, charcoal ash 3 % (ASSUMED)")
for fe in (0.35,0.50,0.60):
    ore=40.0; iron=ore*fe*0.90/0.94
    gangue=ore*(1-fe/0.699); cao=8*0.56; ash=30*0.03
    slag=gangue+cao+ash+ore*fe*0.10/0.699*1.0
    P(f"  ore Fe {fe*100:.0f} %: gangue {gangue:.1f} kg + CaO {cao:.1f} kg(if 8 kg CaCO3) + ash {ash:.1f} + lost-Fe oxide {ore*fe*0.10/0.699:.1f} -> slag about {slag:.0f} kg per round = {slag/iron:.1f} kg slag per kg iron")
P("heat to melt slag ~2 MJ/kg (ASSUMED); at 1.5 kg slag per kg iron and 17.9 kg/h: %.0f MJ/h = %.1f kg charcoal/h at 100 %%"%(1.5*rate*2,1.5*rate*2/cH))
P("calcining 8 kg CaCO3 -> CaO + CO2: 178 kJ/mol -> %.1f MJ per round (%.1f kg charcoal at 100 %%); round heat content %.0f MJ"%(8/0.1*0.178,8/0.1*0.178/cH,30*cH))
P("\nHearth capacity: 0.6 m round, 0.25 m of iron below the slag notch, iron 6.9 g/cm3")
hv=math.pi*0.3**2*0.25
P(f"  volume {hv*1000:.0f} L -> {hv*6900:.0f} kg iron ; tapping every 4 / 8 h at 17.9 kg/h = {rate*4:.0f} / {rate*8:.0f} kg")
P("\nFuel and wood per tonne of iron: charcoal 1-3 t; wood = charcoal / yield, yield 15-25 % by mass")
for ch in (1.0,1.5,3.0):
    P(f"  {ch} t charcoal/t iron -> dry wood {ch/0.25:.0f} to {ch/0.15:.0f} t per t iron")
P("Woodlot (yield ASSUMED): clearing a 20-yr coppice stand yielding 60 t dry wood/ha (3 t/ha/yr ASSUMED)")
for weeks,t_wk in ((12,3.0),(52,3.0),(52,1.0)):
    iron=weeks*t_wk
    ch=iron*1.5; wood=ch/0.20
    P(f"  {weeks} weeks at {t_wk} t/wk = {iron:.0f} t iron -> charcoal {ch:.0f} t -> wood {wood:.0f} t -> {wood/60:.1f} ha cut ; standing wood on 20-yr rotation {wood/60*20:.0f} ha")

P("\n== 4. BLAST POWER: P_air = Q*dP, shaft power = P_air/eta ; people at 75 W useful each (ASSUMED sustained), eta 0.5 (ASSUMED bellows incl. leaks)")
eta=0.5; person=75.0
items=[("blast furnace 1 t/wk",0.6,10e3),("blast furnace 3 t/wk",1.7,10e3),("blast furnace 3 t/wk @20 kPa",1.7,20e3),("blast furnace 17 t/wk",9.0,15e3),
       ("cupola 45 cm (8 m3/min, 2 kPa)",8.0,2e3),("cupola 45 cm (12 m3/min, 5 kPa)",12.0,5e3),("cupola 30 cm (5 m3/min, 3 kPa)",5.0,3e3),("crucible pot furnace 1.5 m3/min, 5 kPa",1.5,5e3)]
res4=[]
for name,Qm,dp in items:
    Pair=Qm/60*dp
    Psh=Pair/eta
    res4.append((name,Qm,dp,Pair,Psh,Psh/person))
    P(f"  {name}: Q {Qm} m3/min, dP {dp/1e3:.0f} kPa -> air power {Pair:.0f} W, shaft {Psh:.0f} W, {Psh/person:.1f} people")
P("water wheel/turbine to supply 500 W shaft at overall 0.5: hydraulic power 1000 W ; flow = P/(rho g H)")
for H in (2.0,3.0,5.0):
    P(f"  head {H} m: {1000/(1000*9.81*H)*1000:.1f} L/s")
P("\nForce on a bellows board of area 0.5 m2 (1.0 x 0.5 m) at blast pressure dP: F = dP*A ; equivalent weight m = F/g")
for dp in (2e3,3e3,5e3,10e3,20e3):
    F=dp*0.5
    P(f"  {dp/1e3:.0f} kPa: {F:.0f} N = {F/9.81:.0f} kg-force (a regulating weight on a 0.5 m2 board would be {F/9.81:.0f} kg)")
P("  same pressure on a 0.1 m2 regulator board (0.32 x 0.32 m): 10 kPa -> %.0f kg"%(10e3*0.1/9.81))
P("\nBellows displacement: 1.0 x 0.5 x 0.4 m = 0.2 m3 per stroke (original R3.2); volumetric efficiency 0.5 (original says about half)")
for name,Qm in (("crucible 1.5",1.5),("blast furnace 3 t/wk",1.7),("cupola 45 cm 10",10.0)):
    P(f"  {name} m3/min -> {Qm/(0.2*0.5):.0f} strokes/min = {Qm/(0.2*0.5)/60:.2f} per second")

P("\n== 5. CUPOLA energy and charge check (45 cm, charcoal 8 kg per 25 kg iron)")
Eiron=0.75*(1450-20)/1000+0.25
P(f"heat to bring cast iron 20->1450 C: cp avg 0.75 kJ/kgK + latent 0.25 MJ/kg (ASSUMED) = {Eiron:.2f} MJ/kg")
P(f"25 kg: {25*Eiron:.1f} MJ ; 8 kg charcoal at 29 MJ/kg = {8*29:.0f} MJ ; thermal efficiency {25*Eiron/(8*29)*100:.0f} %")
for ratio in (4,6,8,10):
    P(f"  coke {28} MJ/kg, iron:coke {ratio}:1 -> efficiency {ratio*Eiron/28*100:.0f} %")
P("charge masses and air: carbon in 8 kg charcoal = 6.8 kg; air to CO / to CO2 (STP):")
c=6.8
P(f"  {c*aCO:.0f} / {c*aCO2:.0f} m3 per charge ; at 8-12 m3/min (STP ~ 0.93 of that) one charge lasts {c*aCO/(12*0.93):.1f}-{c*aCO2/(8*0.93):.1f} min")
P("  250 kg melt (10 charges) at 10 m3/min blast needs %.0f-%.0f min"%(10*c*aCO/(10*0.93),10*c*aCO2/(10*0.93)))
Acup=math.pi*0.225**2
P(f"cupola area {Acup:.3f} m2 ; tuyere area 3 x 6x8 cm = {3*48e-4:.4f} m2 ; air velocity at 10 m3/min = {10/60/(3*48e-4):.1f} m/s")
P("bed charcoal: area*height 0.5-0.6 m above tuyeres x bulk 180-250 kg/m3 (ASSUMED): %.0f-%.0f kg"%(Acup*0.5*180,Acup*0.6*250))
P("hand-blast limit: 2 treadlers (150 W useful each ASSUMED) at eta 0.5, dP 3 kPa -> Q = %.1f m3/min"%(2*150*0.5/3e3*60))
P("   -> 250 kg melt time at that blast: %.0f-%.0f min"%(10*c*aCO/(2*150*0.5/3e3*60*0.93),10*c*aCO2/(2*150*0.5/3e3*60*0.93)))

P("\n== 6. Melting-point ladder (recalled handbook values, C): NaCl 801 ; brass 900-940 ; silver 962 ; copper 1085 ; grey iron 1150-1250 ; steel 1400-1500")
