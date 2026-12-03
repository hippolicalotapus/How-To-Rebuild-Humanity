"""B03 Ch1 calculations. Run: python3 -I review/calc/B03_prairie_seasonal_calc.py
Wind chill: Environment Canada 2001 formula (as quoted in McGill c609 CanadaWindChill.pdf).
Ra: FAO-56 Eq 21-25 (formulas from author's knowledge; checked against FAO-56 Example 19 values dr=1.0001, decl=-0.0753 rad at J=274).
Hargreaves: ET0 = 0.0023 (Tmean+17.8) sqrt(Tmax-Tmin) Ra[mm/d], Ra mm/d = MJ/m2/d * 0.408. Formula NOT re-read in opened source (see register).
Monthly climate inputs are ILLUSTRATIVE, not station normals."""
import math
fails=[]
def chk(n,got,want,tol):
    ok=abs(got-want)<=tol; print(("PASS " if ok else "FAIL ")+f"{n}: {got:.4f} vs {want:.4f}")
    if not ok: fails.append(n)
# --- wind chill
def wc(T,V): return 13.12+0.6215*T-11.37*V**0.16+0.3965*T*V**0.16
print("== T1 wind chill (T C, V km/h) ==")
Vs=[10,20,30,40,50,60]; Ts=[-10,-20,-30,-40]
print("T\\V "+" ".join(f"{v:6d}" for v in Vs))
for T in Ts: print(f"{T:4d} "+" ".join(f"{wc(T,v):6.1f}" for v in Vs))
chk("wc(-20,30)",wc(-20,30),-32.6,0.1)   # hand-checked below
# hand check: 30**0.16 = exp(0.16*ln30)=exp(0.5442)=1.7229
chk("30^0.16",30**0.16,math.exp(0.16*math.log(30)),1e-9)
# inverse: wind speed giving WC=-28 at T=-20
import bisect
def vfind(T,target):
    lo,hi=4.8,100
    for _ in range(60):
        mid=(lo+hi)/2
        if wc(T,mid)>target: lo=mid
        else: hi=mid
    return mid
print("== T2 wind (km/h) needed to reach WC -28 (frostbite 10-30 min band) ==")
for T in (-15,-18,-20,-22,-25):
    v=vfind(T,-28); print(T, round(v,1) if wc(T,4.8)>-28 else "already below at 4.8")
# --- Ra
def decl(J): return 0.409*math.sin(2*math.pi*J/365-1.39)
def dr(J): return 1+0.033*math.cos(2*math.pi*J/365)
def Ra(lat,J):
    p=math.radians(lat); d=decl(J); x=-math.tan(p)*math.tan(d); x=max(-1,min(1,x))
    ws=math.acos(x)
    return 24*60/math.pi*0.0820*dr(J)*(ws*math.sin(p)*math.sin(d)+math.cos(p)*math.cos(d)*math.sin(ws)),ws
chk("FAO ex19 dr",dr(274),1.0001,0.0001); chk("FAO ex19 decl",decl(274),-0.0753,0.0002)
print("== T3 Ra at 52 N, mid-month (MJ/m2/d, mm/d equiv) ==")
mid=[15,46,74,105,135,166,196,227,258,288,319,349]
mn="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
RA={}
for m,J in zip(mn,mid):
    r,ws=Ra(52,J); RA[m]=r; print(f"{m} J={J:3d} Ra={r:5.1f} MJ  {r*0.408:5.2f} mm/d  daylight(extra)={24/math.pi*ws:4.1f} h")
# --- illustrative climate
Tmax=dict(zip(mn,[-4,-1,4,12,18,22,24,23,17,11,2,-3]))
Tmin=dict(zip(mn,[-15,-13,-8,-1,4,8,10,9,4,-1,-8,-14]))
dim=dict(zip(mn,[31,28,31,30,31,30,31,31,30,31,30,31]))
print("== T4 monthly Hargreaves ET0 and GDD(base 5C, monthly-mean approximation) ==")
et=0;gdd=0
for m in mn:
    Tm=(Tmax[m]+Tmin[m])/2; e=0.0023*(Tm+17.8)*math.sqrt(Tmax[m]-Tmin[m])*RA[m]*0.408
    g=max(0,Tm-5)*dim[m]; et+=e*dim[m]; gdd+=g
    print(f"{m} Tmean={Tm:5.1f} ET0={e:4.2f} mm/d month={e*dim[m]:6.1f} mm GDD={g:6.1f}")
print(f"annual ET0 {et:.0f} mm ; GDD(monthly approx) {gdd:.0f}")
# worked example July
Tm=17; e=0.0023*(Tm+17.8)*math.sqrt(14)*RA['Jul']*0.408
chk("July ET0 hand",e,0.0023*34.8*math.sqrt(14)*RA['Jul']*0.408,1e-9); print("July ET0",round(e,2))
# crop water: deficit = Kc*ET0 - effective rain; 1 mm = 1 L/m2 = 10 m3/ha
print("== T5 water: 1 mm over 1 ha =",1*10000/1000,"m3 ; 25 mm over 0.1 ha =",25*1000/1000,"m3 ==")
# shelterbelt: wind reduced ~ to distance 10H-30H downwind; example H=8 m
for H in (6,8,12): print("H",H,"m: protected 10H =",10*H,"m, 20H =",20*H,"m")
# rain water budget example: 400 mm/yr area
print("== T6 water budget illustration: ET0 May-Aug vs rain 270 mm (illustrative) ==")
s=sum(0.0023*((Tmax[m]+Tmin[m])/2+17.8)*math.sqrt(Tmax[m]-Tmin[m])*RA[m]*0.408*dim[m] for m in ("May","Jun","Jul","Aug"))
print("ET0 May-Aug",round(s),"mm; x Kc0.8 =",round(s*0.8),"mm; deficit vs 270 =",round(s*0.8-270))
print("FAILS:",fails); raise SystemExit(1 if fails else 0)
