"""C07 ch03 calc. Run: python3 -I manuscript/C07/calc/ch03_calc.py   (standard library only)
Inputs: Edmonton Intl Airport 1991-2020 monthly means as printed in draft D1 (secondary copy, unverified)."""
import math, random
EDM=[-12.3,-10.4,-5.3,3.5,10.1,14.1,16.2,15.1,10.3,3.4,-5.2,-11.0]
MILD=[2.0,3.0,6.0,10.0,14.0,17.0,19.0,18.5,15.0,10.0,5.0,2.5]   # INVENTED place, to show the method only
ML=[31,28,31,30,31,30,31,31,30,31,30,31]
def mids():
    m=[];c=0
    for n in ML: m.append(c+n/2.0); c+=n
    return m
MID=mids()
def curve(M):
    pts=[(m-365,v) for m,v in zip(MID,M)]+list(zip(MID,M))+[(m+365,v) for m,v in zip(MID,M)]
    pts.sort()
    def f(d,dT=0.0):
        for (d0,v0),(d1,v1) in zip(pts,pts[1:]):
            if d0<=d<=d1: return v0+(v1-v0)*(d-d0)/(d1-d0)-dT
    return f
def stats(M,dT,base=5.0,hb=18.0,step=1):
    f=curve(M)
    days=[d+0.5 for d in range(0,365,step)]
    w=step
    T=[f(d,dT) for d in days]
    gdd=w*sum(max(0,t-base) for t in T); hdd=w*sum(max(0,hb-t) for t in T)
    return gdd,hdd
def season(M,dT,base=5.0):
    f=curve(M); ab=[f(d+0.5,dT)>=base for d in range(365)]
    best=cur=0
    for a in ab+ab:
        cur=cur+1 if a else 0; best=max(best,min(cur,365))
    return best
print("A. Worked day examples")
print(" A1 three days 9,4,12 C base 5:",sum(max(0,t-5) for t in (9,4,12)),"; one degree colder:",sum(max(0,t-1-5) for t in (9,4,12)))
print(" A2 Tmax 14 Tmin 2 -> mean",(14+2)/2,"GDD5",max(0,(14+2)/2-5)," ; Tmax 9 Tmin -1 -> mean",(9-1)/2,"GDD5",max(0,(9-1)/2-5))
print(" A3 ten days all at mean 12: GDD5",10*(12-5),"GDD0",10*12,"difference",10*12-10*(12-5),"= N*(5-0) =",10*5)
print(" A4 HDD18 for days 12,5,-8,19:",sum(max(0,18-t) for t in (12,5,-8,19)))
print("\nB. Daily curve worked example, Edmonton, mid-June (day 166) to mid-July (day 196.5)")
print(" month mid-days:",[round(x,1) for x in MID])
f=curve(EDM)
slope=(16.2-14.1)/(196.5-166)
print(f" slope Jun->Jul {slope:.4f} C/day; day 181 value {f(181):.2f} (hand: 14.1+{slope:.4f}*15 = {14.1+slope*15:.2f})")
print(f" Apr->May: mid Apr day {MID[3]}, May {MID[4]}: day crossing 5 C = {MID[3]+(5-3.5)/(10.1-3.5)*(MID[4]-MID[3]):.1f} (day number from 1 Jan = 0)")
print(" Sep->Oct crossing 5 C:", round(MID[8]+(10.3-5)/(10.3-3.4)*(MID[9]-MID[8]),1))
print("\nC. Table: cost of each degree, Edmonton (daily step)")
base=stats(EDM,0); bs=season(EDM,0)
prev=None
for dT in [0,0.5,1,2,3,4,5,6,7,8]:
    g,h=stats(EDM,dT); s=season(EDM,dT)
    print(f" dT={dT:>3} GDD5={g:6.0f} {100*g/base[0]:5.1f}% HDD18={h:6.0f} +{100*(h/base[1]-1):4.1f}% season={s:3d} d")
print(" loss per whole degree step (GDD5, season days, HDD):")
for a,b in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8)]:
    ga,ha=stats(EDM,a); gb,hb=stats(EDM,b)
    print(f"  {a}->{b}: GDD {ga-gb:5.0f}  season days {season(EDM,a)-season(EDM,b):3d}  HDD +{hb-ha:4.0f}")
print("\nD. Coarse step error (Edmonton, dT=0,1,2): GDD5 with 1-day, 5-day, 10-day, 15-day steps")
for dT in (0,1,2):
    print(" dT",dT,[round(stats(EDM,dT,step=s)[0]) for s in (1,5,10,15)])
print("\nE. One-harmonic check")
Tm=(max(EDM)+min(EDM))/2; A=(max(EDM)-min(EDM))/2
print(f" Tm={Tm:.3f} A={A:.2f}")
for dT in (0,1,2,4):
    y=(Tm-dT-5)/A; L=365/math.pi*(math.pi-math.acos(y))
    print(f"  dT={dT} y={y:.3f} acos={math.acos(y):.3f} L={L:.0f} d")
print("\nF. Invented mild place (monthly means",MILD,")")
b=stats(MILD,0)
for dT in (0,1,2,3):
    g,h=stats(MILD,dT); print(f" dT={dT} GDD5={g:.0f} ({100*g/b[0]:.1f}%) HDD18={h:.0f} season={season(MILD,dT)} d")
print(" days with daily mean above 18 C at dT=0:",sum(1 for d in range(365) if curve(MILD)(d+0.5)>18))
print("\nG. Ice-point correction example: reads +1.5 in melting ice -> subtract 1.5; reading 11.0 -> true",11.0-1.5)
print("\nH. Trend arithmetic: uncertainty of an n-year mean = s/sqrt(n), s = 1.0 C ASSUMED year-to-year spread of one monthly mean")
for n in (1,2,3,5,10):
    print(f" n={n}: {1.0/math.sqrt(n):.2f} C ; difference of a 3-year recent mean from an n-year earlier mean: {math.sqrt(1/3+1/n):.2f} C")
print("\nI. Worked log example (invented): July means 15.1,15.8,14.9,16.2,15.5 (earlier), recent 14.4,14.1,14.6")
e=[15.1,15.8,14.9,16.2,15.5]; r=[14.4,14.1,14.6]
print(" earlier mean",round(sum(e)/5,2),"lowest",min(e),"recent mean",round(sum(r)/3,2),"cooling",round(sum(e)/5-sum(r)/3,2))
print("\nJ. Days-lost rule: Edmonton days lost per C from section C, season days 0->1:",season(EDM,0)-season(EDM,1),"; 0->2:",season(EDM,0)-season(EDM,2))
print("\nK. Frost-date example: normal last frost 12 May (day 132), this year 22 May; normal first autumn frost 15 Sep, this year 4 Sep: days lost",10+11,"-> about",round(21/9.5,1),"C at 9.5 d/C")
print("\nL. Hand-mean check: eight 3-hourly readings 2,1,4,9,12,11,7,4 mean",sum([2,1,4,9,12,11,7,4])/8,"; (morning 1 + afternoon 12)/2 =",(1+12)/2)
