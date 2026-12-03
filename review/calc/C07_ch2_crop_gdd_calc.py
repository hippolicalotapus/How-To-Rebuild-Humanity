"""C07 Ch2 calc: seeding-to-maturity GDD (base 0 C, Saskatchewan data via Montana MontGuide) available in a cooled Edmonton-normals season.
Uses the Ch1 monthly normals (Edmonton Intl Airport 1991-2020 as reproduced on Wikipedia) and Ch1 interpolation.
Window start/end proxy thresholds are CALIBRATED so that at dT=0 the window is 9 May-22 Sep (Wikipedia 'growing season', secondary).
Run: python3 -I review/calc/C07_ch2_crop_gdd_calc.py"""
import math
M=[-12.3,-10.4,-5.3,3.5,10.1,14.1,16.2,15.1,10.3,3.4,-5.2,-11.0]
ml=[31,28,31,30,31,30,31,31,30,31,30,31]
mid=[];c=0
for n in ml: mid.append(c+n/2.0); c+=n
def daily(d,dT=0.0):
    pts=[(m-365,v) for m,v in zip(mid,M)]+list(zip(mid,M))+[(m+365,v) for m,v in zip(mid,M)]
    pts.sort()
    for (d0,v0),(d1,v1) in zip(pts,pts[1:]):
        if d0<=d<=d1: return v0+(v1-v0)*(d-d0)/(d1-d0)-dT
# day index (0=1 Jan, mid-day = idx+0.5). 9 May = Jan31+Feb28+Mar31+Apr30=120 +8 -> idx 128 ; 22 Sep: to end Aug=243, +21 -> idx 264
d_start=128; d_end=264
Ts=daily(d_start+0.5); Te=daily(d_end+0.5)
print(f"calibration: normal daily mean on 9 May = {Ts:.2f} C ; on 22 Sep = {Te:.2f} C (both from interpolated curve)")
def window(dT):
    T=[daily(d+0.5,dT) for d in range(365)]
    peak=max(range(365),key=lambda i:T[i])
    s=next((i for i in range(365) if T[i]>=Ts),None)
    e=next((i for i in range(peak,365) if T[i]<Te),None)
    if s is None or e is None or e<=s: return None
    g0=sum(max(0,T[i]) for i in range(s,e)); 
    g5=sum(max(0,T[i]-5) for i in range(s,e))
    return s,e,e-s,g0,g5
def date(i):
    names=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];c=0
    for n,nm in zip(ml,names):
        if i<c+n: return f"{i-c+1} {nm}"
        c+=n
print("\nTable A: window and GDD (base 0 C) from start-proxy to end-proxy; GDD base 5 in same window")
print("dT | start | end | days | GDD0 | GDD5")
res={}
for dT in [0,0.5,1,1.5,2,2.5,3,4]:
    r=window(dT); res[dT]=r
    if r: print(f"{dT:3} | {date(r[0]):7}| {date(r[1]):7}| {r[2]:3} | {r[3]:6.0f} | {r[4]:6.0f}")
    else: print(dT,"no window")
crops={"barley (maturity 8.9)":(1269,1522),"wheat HRS (8.9)":(1538,1665),"oat (8.9)":(1483,1738),"flax (8.9)":(1603,1801),
       "barley (dough 8.5)":(1193,1438),"wheat (dough 8.5)":(1434,1556)}
print("\nTable B: largest cooling (C, step 0.05) at which window GDD0 >= low end / high end of requirement range")
def maxdT(need):
    best=None
    for k in range(0,801):
        dT=k*0.05; r=window(dT)
        if r and r[3]>=need: best=dT
    return best
for nm,(lo,hi) in crops.items():
    print(f"{nm:24} need {lo}-{hi}: ok at low end up to dT={maxdT(lo):.2f}; at high end up to dT={maxdT(hi):.2f}")
print("\nTable C: GDD0 margin at dT=0 and 1 and 2 (window GDD0 minus requirement low/high)")
for dT in (0,1,2):
    g=res[dT][3] if dT in res and res[dT] else window(dT)[3]
    print(f"dT={dT}: window GDD0={g:.0f}", {nm:(round(g-lo),round(g-hi)) for nm,(lo,hi) in crops.items()})
print("\nUnit check: base-5 identity within window: GDD0 - GDD5 = 5*days when all days>=5:", 
      {dT:round(res[dT][3]-res[dT][4]-5*res[dT][2],1) for dT in res if res[dT]})
# Manitoba days-to-maturity vs window days (frost-free-period style comparison)
print("\nTable D: window days minus Manitoba days-to-maturity (high end of range)")
dm={"barley":(60,90),"oats":(85,88),"wheat":(90,100),"field peas":(90,100),"flax":(85,100),"potatoes":(110,140)}
for dT in (0,1,2,3):
    r=window(dT)
    print(f"dT={dT}: window {r[2]} d;", {k:(r[2]-v[0],r[2]-v[1]) for k,v in dm.items()})

print("\nHand check dT=0: mean window temperature = GDD0/days =", round(res[0][3]/res[0][2],2), "C (must lie between", round(Ts,1), "and", round(max(M),1),")")
