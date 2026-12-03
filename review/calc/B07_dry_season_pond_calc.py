"""B07 Ch1 dry-season pond sizing. Run: python3 review/calc/B07_dry_season_pond_calc.py
Inputs are ASSUMED planning values (see chapter s4 table) except Sphere 15 L/p/d (read 2026-12-04 from sphere prototype page).
Pit pond: square flat bottom side b, depth d, side slope z (horizontal per 1 vertical). Frustum volume V=d/3*(A1+A2+sqrt(A1*A2)).
"""
from math import sqrt
def area(b,z,h): return (b+2*z*h)**2
def vol(b,z,d): a1=b*b; a2=area(b,z,d); return d/3*(a1+a2+sqrt(a1*a2))
def h_from_vol(b,z,V):
    lo,hi=0.0,50.0
    for _ in range(80):
        m=(lo+hi)/2
        if vol(b,z,m)<V: lo=m
        else: hi=m
    return lo
def simulate(b,z,d,days,demand_m3d,epan,kp,seep_mm,dead=0.3):
    V=vol(b,z,d); tot_e=tot_s=0.0
    for _ in range(days):
        h=h_from_vol(b,z,V); A=area(b,z,h)
        e=A*kp*epan/1000; s=A*seep_mm/1000   # seepage across wetted surface approximated by water-surface area (simplification)
        V-=demand_m3d+e+s; tot_e+=e; tot_s+=s
        if V<=vol(b,z,dead): return False,_,V,tot_e,tot_s
    return True,days,V,tot_e,tot_s
people=150; lpd=15; cattle=40; cattle_lpd=30  # cattle ASSUMED
dem=(people*lpd+cattle*cattle_lpd)/1000
days=210; epan=7.5; kp=0.7; seep=5.0; z=2.5
print("demand m3/day",dem,"people-only",people*lpd/1000,"season m3",round(dem*days,1))
print("evap rate mm/day",kp*epan)
for d in (2.0,3.0,4.0,5.0):
    # find smallest b (m, 0.5 steps) that survives the season
    b=2.0; ok=False
    while b<=80:
        ok,_,Vend,te,ts=simulate(b,z,d,days,dem,epan,kp,seep)
        if ok: break
        b+=0.5
    if not ok:
        print(f"d={d}: NO SOLUTION up to b=80 m (losses exceed storage)"); continue
    Vf=vol(b,z,d); A0=area(b,z,d)
    print(f"d={d} b={b} full V={Vf:.0f} m3 top side={b+2*z*d:.1f} m area={A0:.0f} m2 evap={te:.0f} seep={ts:.0f} left={Vend:.0f} exc={Vf/ (dem*days):.2f}x demand; loss share={(te+ts)/(dem*days+te+ts):.2f}")
# worked example single-day loss for chosen design d=3
b=None
d=4.0; b=2.0
while b<=80 and not simulate(b,z,d,days,dem,epan,kp,seep)[0]: b+=0.5
A=area(b,z,d)
print("chosen b",b,"day-1 evap m3",round(A*kp*epan/1000,2),"seep m3",round(A*seep/1000,2))
# excavation = volume of pit (same as V full); person-days at ASSUMED 2 m3/person-day hand digging
Vf=vol(b,z,d); print("excavation m3",round(Vf),"person-days at 2 m3/pd",round(Vf/2))
# catchment: rain 700 mm, runoff coeff 0.10 (assumed)
for C in (0.05,0.10,0.20):
    print("C",C,"catchment ha to fill Vf from 700 mm:",round(Vf/(0.7*C)/10000,2))
# check tables: evaporation depth loss vs season
print("Evap depth over season m",round(kp*epan*days/1000,2),"; seepage depth m",round(seep*days/1000,2))
# lookup table: volume of frustum for b and d
print("Table V (m3) z=2.5")
for dd in (2,3,4,5):
    print(dd,[round(vol(bb,z,dd)) for bb in (5,10,15,20)])
# sphere distance walking 500 m at 4 km/h
print("500 m walk min",500/4000*60)
# simple check: tank conversions
print("1 l/s m3/day",86.4)
print("\nSensitivity: smallest b surviving 210 d, z=2.5; cols seep mm/d")
for sp in (1.0,5.0,10.0):
    row=[]
    for d in (3.0,4.0,5.0):
        b=2.0; ok=False
        while b<=80:
            ok=simulate(b,z,d,days,dem,epan,kp,sp)[0]
            if ok: break
            b+=0.5
        row.append((d,b if ok else None, round(vol(b,z,d)) if ok else None))
    print("seep",sp,row)
print("\nSensitivity to Epan (mm/d) at seep 5, d=4:")
for ep in (5.0,7.5,10.0):
    b=2.0; ok=False
    while b<=80:
        ok=simulate(b,z,4.0,days,dem,ep,kp,5.0)[0]
        if ok: break
        b+=0.5
    print(ep,b if ok else None)
# covered cistern: no evaporation, 0 seepage, tank volume = demand*days*1.1
print("\nCistern V (m3) people-only 210 d, +10% reserve:",round(150*15/1000*210*1.1,1))
import math
print("Cylinder cistern depth 3 m diameter for that V:",round(2*math.sqrt(150*15/1000*210*1.1/(math.pi*3)),2),"m")
