"""C07 Ch1 calc: cooling shift of Edmonton Intl Airport monthly means (ECCC 1991-2020 as reproduced on Wikipedia 2026-12-04).
Run: python3 -I review/calc/C07_cooling_calc.py   (standard library only)"""
import math
M=[-12.3,-10.4,-5.3,3.5,10.1,14.1,16.2,15.1,10.3,3.4,-5.2,-11.0]
ml=[31,28,31,30,31,30,31,31,30,31,30,31]
mid=[]; c=0
for n in ml: mid.append(c+n/2.0); c+=n   # day-of-year (0-based, continuous) of month midpoint
def daily(d,dT=0.0):
    # periodic linear interpolation between mid-month points, d in [0,365)
    pts=[(m-365,v) for m,v in zip(mid,M)]+list(zip(mid,M))+[(m+365,v) for m,v in zip(mid,M)]
    pts.sort()
    for (d0,v0),(d1,v1) in zip(pts,pts[1:]):
        if d0<=d<=d1: return v0+(v1-v0)*(d-d0)/(d1-d0)+(-dT)
print("T1 annual mean of monthly means (weighted):",round(sum(m*n for m,n in zip(M,ml))/365,2))
def stats(dT,base=5.0,hb=18.0):
    days=[d+0.5 for d in range(365)]
    T=[daily(d,dT) for d in days]
    gdd=sum(max(0,t-base) for t in T)
    hdd=sum(max(0,hb-t) for t in T)
    # season = first and last crossing of base, longest run
    ab=[t>=base for t in T]; best=0;cur=0
    for a in ab+ab: 
        cur=cur+1 if a else 0; best=max(best,min(cur,365))
    return gdd,hdd,best,max(T)
print("\nT2 cooling dT -> GDD5, HDD18, season length (days with daily mean>=5C, longest run), warmest daily mean")
base=stats(0)
rows=[]
for dT in [0,0.5,1,2,3,4,6,8]:
    g,h,s,mx=stats(dT)
    rows.append((dT,g,h,s,mx))
    print(f"dT={dT:4}  GDD5={g:7.0f} ({100*g/base[0]:5.1f}% of base)  HDD18={h:6.0f} (+{100*(h/base[1]-1):4.1f}%)  season={s:3d} d  warmest={mx:5.1f}")
print("\nT3 per-degree sensitivity (0->1 C): dGDD5 =",round(base[0]-stats(1)[0]),"; dSeason =",base[2]-stats(1)[2],"d; dHDD18 =",round(stats(1)[1]-base[1]))
# hand check: if all days below 18C, dHDD per degree = 365
print("hand bound: dHDD18 per C if every day below 18C = 365 (year length x 1 C); days above 18C in base:",sum(1 for d in range(365) if daily(d+0.5)>18))
# crop margin: required GDD (ASSUMED) 
for need in [1000,1200,1400]:
    ok=[dT for dT in [x/10 for x in range(0,121)] if stats(dT)[0]>=need]
    print(f"T4 assumed crop need {need} GDD5: met up to dT = {max(ok) if ok else None} C of cooling")
# food store
def store(N,kcal,days,e_kcal_kg,loss):
    return N*kcal*days/e_kcal_kg/(1-loss)
print("\nT5 store S=N*c*D/(e*(1-L)): N=100,c=2000,D=365,e=3400,L=0.10 ->",round(store(100,2000,365,3400,0.10)),"kg;  D=730 ->",round(store(100,2000,730,3400,0.10)),"kg;  per person per year:",round(store(1,2000,365,3400,0.10)),"kg")
# deficit-year model: harvest fraction h_k, reserve R = sum (1-h_k) * annual need (before reserve losses)
for name,h in [("A mild",[0.8,0.9]),("B 3-yr",[0.5,0.4,0.6,0.9]),("C severe 5-yr",[0.3,0.2,0.3,0.5,0.7,0.9])]:
    d=sum(1-x for x in h); a=store(1,2000,365,3400,0)
    print(f"T6 {name}: h={h} deficit-years={d:.2f}; reserve for 100 people (loss 10%): {round(100*d*a/0.9)} kg")
# fuel: wood per HDD scaling example
print("\nT7 fuel scale: wood use ratio = HDD(dT)/HDD(0):",[round(stats(d)[1]/base[1],3) for d in (1,2,4)])
# one-harmonic hand formula check of season length: T(t)=Tm - A cos(2pi (t-t0)/365); season=365/pi*acos((base-Tm)/(-A)) form
Tm=sum(m*n for m,n in zip(M,ml))/365; A=(max(M)-min(M))/2; Tm2=(max(M)+min(M))/2
for dT in (0,1,2,4):
    x=(5-(Tm2-dT))/A
    L=365/math.pi*math.acos(-x) if abs(x)<=1 else 0
    # season is where T>=5: cos term > ... T = Tm2 - A cos(phi); T>=5 -> cos(phi)<= (Tm2-dT-5)/A
    y=(Tm2-dT-5)/A
    L=365/math.pi*(math.pi-math.acos(y)) if abs(y)<=1 else 0
    print(f"T8 one-harmonic season dT={dT}: Tm2={Tm2:.2f} A={A:.2f} -> {L:.0f} d")
