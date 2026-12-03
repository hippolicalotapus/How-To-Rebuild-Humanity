"""B11 Ch1 building water inventory, chlorine dose, roof catchment, gravity head, boiling fuel.
Run: python3 review/calc/B11_building_water_calc.py
Source-read values: CDC (8 drops or <1/8 tsp of 5-9% bleach per US gal; double if cloudy; 30 min), Health Canada
(about 2 drops = 0.2 mL of 5.25% per litre), HealthLinkBC (2 drops = 0.1 mL of 5.25% per litre). All else ASSUMED/physical.
"""
from math import pi
GAL=3.785411784; TSP=4.92892159375  # US gallon L; US teaspoon mL
print("== T1 pipe volume per metre, L/m = pi/4*ID^2 (ID in m) *1000")
for id_mm in (12,15,20,25,32,40,50,75,100):
    print(id_mm, round(pi/4*(id_mm/1000)**2*1000,3))
print("== T2 cylinder and box volumes")
def cyl(d,h): return pi/4*d*d*h*1000
print("barrel 0.57 m x 0.88 m ->",round(cyl(0.57,0.88),1),"L")
print("tank 2.0x2.0x1.5 m ->",2*2*1.5*1000,"L")
print("50 US gal =",round(50*GAL,1),"L; 40 US gal =",round(40*GAL,1))
print("== T3 chlorine dose mg/L = mL bleach * strength% *10 / water L")
def dose(ml,pct,L): return ml*pct*10/L  # pct w/v ~ g per 100 mL -> pct*10 mg per mL (label % treated as w/v; label may be w/w, error ~ density 1.1)
print("HealthLinkBC 0.1 mL/L at 5.25%:",dose(0.1,5.25,1))
print("Health Canada 0.2 mL/L at 5.25%:",dose(0.2,5.25,1))
for drop_ml in (0.05,0.1):
  print("drop size",drop_ml,"mL: 2 drops/L at 5.25% ->",dose(2*drop_ml,5.25,1))
print("CDC 8 drops (0.05 mL/drop)=0.4 mL per gal: at 5% ->",round(dose(0.4,5,GAL),2),"; at 9% ->",round(dose(0.4,9,GAL),2))
print("CDC 1/8 tsp =",round(TSP/8,3),"mL per gal: at 5% ->",round(dose(TSP/8,5,GAL),2),"; at 9% ->",round(dose(TSP/8,9,GAL),2))
print("CDC cloudy 16 drops 0.8 mL at 5%:",round(dose(.8,5,GAL),2),"at 9%:",round(dose(.8,9,GAL),2))
print("== T4 bleach mL for volumes at 0.1 and 0.2 mL/L (5.25% strength)")
for V in (1,4,10,20,25,100,189,200,1000):
    print(V, round(0.1*V,1), round(0.2*V,1), "tsp@0.2:",round(0.2*V/5,2))
print("strength correction factor 5.25/x:", {x:round(5.25/x,2) for x in (3,4,6,8.25,12)})
print("== T5 worked: 189 L tank at 0.2 mL/L =",round(.2*189.27,1),"mL at 5.25%; with 6% bleach", round(.2*189.27*5.25/6,1))
print("== T6 gravity head p = rho g h; kPa")
for h in (3,6,9,12,15,30):
    print(h, round(1000*9.81*h/1000,1),"kPa", round(9.81*h/6.894757,1),"psi")
print("== T7 roof catchment L = A m2 * P mm * C")
for C in (0.9,0.8,0.7): print(C, 400*10*C, "L from 400 m2 per 10 mm")
A=400;P=40;C=0.8;ff=1.0
mon=A*(P-ff)*C
print("monthly",A,P,C,"first flush", ff,"mm ->",mon,"L; per day",round(mon/30,1))
print("people at 4 L/p/d",round(mon/30/4,1),"; at 15 L/p/d",round(mon/30/15,1))
print("== T8 building inventory worked example")
suites=24; wh=suites*50*GAL*0.9   # 90% drainable assumed
print("water heaters",suites,"x50 gal x0.9 =",round(wh))
tank=2*2*1.5*1000*0.8
print("roof tank usable 80% of 6000 L =",tank)
riser=pi/4*0.05**2*40*1000
print("50 mm riser 40 m =",round(riser,1)," L (only drainable part below lowest open tap)")
toilets=suites*6*0.8
print("toilet tanks 24 x6 L x0.8=",toilets)
tot=wh+tank+toilets
print("total",round(tot))
for pop,lpd in ((60,4),(60,15),(60,2)): print(pop,lpd,"days",round(tot/(pop*lpd),1))
print("drink-grade only (heaters+roof tank):",round(wh+tank), "days at 60x4:",round((wh+tank)/240,1))
print("== T9 boiling fuel per litre: 1 L from 10 C to 100 C, c=4.186 kJ/kg K")
q=4.186*90; print("kJ/L",round(q,1))
for HV,eff in ((15,0.10),(15,0.20),(12,0.10),(18,0.20)):
    print("HV",HV,"MJ/kg eff",eff,"kg wood/L",round(q/(HV*1000*eff),3))
print("100 L at HV15 eff0.10:",round(100*q/(15000*.10),1),"kg")
print("== T10 toilet flush demand: 60 people, 4 uses/p/d x 6 L:",60*4*6,"L/day; bucket 2 L:",60*4*2)
