"""A10 Ch2 s2-4 recheck: per-person quantities, food arithmetic, dew point, temperature/pressure conversions.
Run: python3 a10_ch2_quantities_nutrition_temps_recheck.py  (stdlib only)"""
import math
print("== 2.1 Water, family of 4 at 20 L/p/d ==")
d=4*20; print("per day",d,"L; pails(20 L)",d/20,"; week",d*7,"L =",d*7/20,"pails; 2 wk",d*14,"L =",d*14/20,"pails =",d*14/200,"x200L barrels")
print("== 2.2 Food table: kcal -> grams (kcal/kg midpoints given in 3.1) ==")
rows=[("grain",1200,3400),("potatoes",400,770),("dry pulses",300,3400),("fat",200,8750)]
tot=0
for n,k,dens in rows:
    g=k/dens*1000; tot+=k
    print(f"{n}: {k} kcal / {dens} kcal/kg = {g:.0f} g/day = {g*365/1000:.0f} kg/yr")
print("sum of listed kcal",tot,"+300 unweighed =",tot+300)
print("table grams vs table kg/yr: 350*365/1000=",350*365/1000,"; 520->",520*365/1000,"; 90->",90*365/1000,"; 23->",23*365/1000)
print("storage/milling x1.10 x carry-over 1.25 =",1.10*1.25)
print("grain 129 kg x1.375 =",129*1.375)
print("== 2.2 V2C4 annual plan kcal ==")
plan={"grain":(150,3400),"legumes":(30,3400),"potatoes/roots":(100,770),"fat":(15,8750),"milk L":(200,635),"sugar/honey":(10,3500)}
s=0
for n,(kg,d_) in plan.items():
    s+=kg*d_; print(f"{n}: {kg} x {d_} = {kg*d_:,.0f}")
print("total",f"{s:,.0f}","kcal/yr =",round(s/365),"kcal/day; stated ~965,000")
print("2,400 kcal x365 =",2400*365)
print("== 2.3 Village ==")
print("100 people x 2,400 x 365 =",100*2400*365/1e6,"million kcal/yr")
print("100 x 2,260 x 365 =",100*2260*365/1e6)
print("== 2.4 Cropland check: 2,400 kcal/day, 1 ha wheat 1,345 kg/ha at 3,400 kcal/kg ==")
need=2400*365; per_ha=1345*3400
print("kcal/yr per person",need,"; per ha",per_ha,"; ha/person if all wheat at 20 bu/ac",need/per_ha)
print("same at 30 bu/ac (2,018 kg/ha)",need/(2018*3400))
print("== 3.1 fat share: 20-30% of 2,400 kcal ==")
for p in (.2,.3): print(p, 2400*p,"kcal =",2400*p/9,"g fat (9 kcal/g)")
print("protein cap 1/3 of 2,400 kcal =",2400/3,"kcal =",2400/3/4,"g (4 kcal/g)")
print("protein 0.8-1.2 g/kg at 70 kg:",0.8*70,1.2*70,"g =",0.8*70*4,1.2*70*4,"kcal =",0.8*70*4/2400*100,"-",1.2*70*4/2400*100,"% of 2400")
print("== 4 Temperatures ==")
c2f=lambda c:c*9/5+32
for c in (63,71,72,74,80,85,116,121,160,170,-20,4,60,35,36.1,37.2,39.5,38.5,37,39): print(f"{c} C = {c2f(c):.1f} F")
print("psi->kPa: 15 psi",15*6.894757,"; 11",11*6.894757,"; 12",12*6.894757)
print("== 4.3 water-bath & elevation: boiling point vs altitude (standard atmosphere) ==")
def p_kpa(h): return 101.325*(1-2.25577e-5*h)**5.25588
def bp(p): # Antoine, water 99-374C range approx; use Wagner-free simple Antoine (1-100C)
    A,B,C=8.07131,1730.63,233.426
    mmHg=p*7.50062
    return B/(A-math.log10(mmHg))-C
for h in (0,300,650,900,1000,1200,2000):
    print(f"{h} m: P={p_kpa(h):.1f} kPa, boil {bp(p_kpa(h)):.1f} C")
print("== 4.4 dew point: simple rule vs Magnus (a=17.62,b=243.12) ==")
def magnus(T,RH):
    a,b=17.62,243.12; g=math.log(RH/100)+a*T/(b+T); return b*g/(a-g)
print(" T  RH  rule  Magnus  diff")
for T in (5,10,15,20,25):
    for RH in (40,60,80,95):
        r=T-(100-RH)/5; m=magnus(T,RH); print(f"{T:3d} {RH:3d} {r:6.1f} {m:6.1f} {r-m:5.1f}")
print("== 2.4 cropland with losses (x1.375) and yield scenarios; 2,400 kcal/day ==")
need=2400*365*1.375
for name,kgha,kcalkg,frac in (("wheat 20 bu/ac",1345,3400,1),("wheat 30 bu/ac",2018,3400,1),("wheat 15 bu/ac",1009,3400,1)):
    print(f"{name}: {need/(kgha*kcalkg*frac):.3f} ha per person incl. x1.375")
print("== 4.1 Health Canada comparison (2024-06-04 page) ==")
for k,v in {"whole poultry/waterfowl":(82,"Vol10 says 74"),"poultry pieces":(74,"Vol10 74 ok"),"ground meat":(71,"ok"),"whole game cuts":(74,"Vol10 >=71"),"ground game":(74,"Vol10 71/74 if wild"),"fish":(70,"Vol10 63+")}.items(): print(k,v, f"{v[0]} C = {v[0]*9/5+32:.0f} F")
