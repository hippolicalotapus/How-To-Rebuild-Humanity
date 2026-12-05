"""B07 ch 4 and ch 5 arithmetic. Run: python3 ch04_ch05_calc.py
All inputs are assumed planning values (see chapters). Pit-pond model is that of draft D1."""
from math import sqrt, pi
Z=2.5
def area(b,h): return (b+2*Z*h)**2
def vol(b,d): a1=b*b; a2=area(b,d); return d/3*(a1+a2+sqrt(a1*a2))
def h_from_vol(b,V):
    lo,hi=0.0,50.0
    for _ in range(80):
        m=(lo+hi)/2
        if vol(b,m)<V: lo=m
        else: hi=m
    return lo
def run(b,d,days,dem,epan=7.5,kp=0.7,seep=5.0):
    V=vol(b,d); out=[(0,d,V)]
    for t in range(1,days+1):
        h=h_from_vol(b,V); A=area(b,h)
        V-=dem+A*kp*epan/1000+A*seep/1000
        if V<=0: V=0
        out.append((t,h_from_vol(b,V),V))
    return out
print("== Plan line, design b=12 d=4 z=2.5, 210 days, demand 3.45 m3/d (people 150 x15 + 40 cattle x30)")
for dem,label in ((3.45,"people+cattle"),(2.25,"people only (cattle moved)")):
    r=run(12,4,210,dem)
    print(label)
    for t,h,V in r:
        if t%28==0 or t==210: print(f"  day {t:3d} week {t//7:2d} depth {h:4.2f} m volume {V:6.0f} m3")
print("depth when 0.3 m dead storage reached (people+cattle):")
r=run(12,4,400,3.45)
for t,h,V in r:
    if h<=0.3: print("  day",t); break
print("== people-only, cattle moved at day 0, first day zero")
r=run(12,4,400,2.25)
for t,h,V in r:
    if h<=0.3: print("  day",t); break
print("== weekly plan line (depth cm) design b=12 d=4 full demand:")
r=run(12,4,210,3.45)
print([round(r[7*w][1]*100) for w in range(0,31)])
print("== Pan-test arithmetic: pan drop 7.5 mm/day, rain 0, Kp 0.7 ->",0.7*7.5)
print("== Seep test: drop 12 mm in 24 h covered -> seepage 12 mm/day; uncovered drop 17.25 mm minus 5.25 evap ->",17.25-5.25)
print("== Pit area/clay: b=12,d=4,z=2.5")
slant=sqrt(4**2+10**2); sl=4*(12+32)/2*slant; fl=144
print(f"  slant {slant:.2f} m, slopes {sl:.0f} m2, floor {fl} m2, total {sl+fl:.0f} m2, clay 15-20 cm {0.15*(sl+fl):.0f}-{0.20*(sl+fl):.0f} m3")
print("== Bund height example: 4 m pit spoil. excavated 2069 m3, bulking 1.25 -> ",round(2069*1.25),"m3 loose spoil")
print("== Sand storage: reach L=100 m, width 30 m, sand depth 3 m, drainable porosity 0.2/0.3")
for n in (0.2,0.3):
    print(f"  n={n}: sand {30*3*100} m3 -> water {30*3*100*n:.0f} m3 when full")
print("  usable fraction 0.5 ->",30*3*100*0.2*0.5,"to",30*3*100*0.3*0.5,"m3 ; 150 people x 15 L x 210 d =",150*15*210/1000,"m3 people only")
print("  reaches of 100 m needed (people only, usable 0.5, n=0.2):",150*15*210/1000/(30*3*100*0.2*0.5))
print("== Round well: 1.2 m dia, 2 m water standing -> L:",round(pi*0.6**2*2*1000))
print("   1 m dia x 1 m = L",round(pi*0.5**2*1000))
print("== Roof catch: 60 m2 x 700 mm x 0.8 =",60*700*0.8/1000,"m3; people-only season store 519.8 m3 ->",round(519.8/(60*700*0.8/1000)),"such roofs/seasons")
print("== Covered cistern for 6-person household, 7 L drink+4 L other=11 L x 6 x 219 d x 1.1 =",round(11*6*219*1.1/1000,1),"m3")
import math
V=11*6*219*1.1/1000
print("   round tank 2.5 m deep dia",round(2*math.sqrt(V/(math.pi*2.5)),2),"m ; per m depth wall area etc")
print("== Evaporation cover: covered 1.0 m2 surface x 5.25 mm = 5.25 L/day per m2 of open surface")
print("   household cistern open vs covered: top area (d 2.5):",round(V/2.5,1),"m2 x 5.25 mm =",round(V/2.5*5.25),"L/day lost if open")
print("== Pond share: 36 m2 at b=? skip")
# Rations: litres/day
print("== Ration step down, 150 people, 40 cattle:")
for label,p,c in (("full",15,30),("cattle moved",15,0),("domestic 7.5",7.5,0),("survival 3",3,0)):
    print(f"  {label:14s} {(150*p+40*c)/1000:.2f} m3/day")
# ---------------- fire
H=18600; c=0.9
def I(w,r): return H*c*w*r
def L(i): return 0.0775*i**0.46
print("== Fire Table 1/4")
for w in (0.2,0.4,0.8):
    for r in (0.1,0.5,1.0,2.0):
        i=I(w,r); l=L(i); print(f"  w {w} r {r} I {i:7.0f} L {l:4.1f} W2 {2*l:5.1f} W3 {3*l:5.1f} W5 {5*l:5.1f}")
print("== slope",[(a,round(0.5*2**(a/10),2)) for a in (0,5,10,15,20)])
print("== arrival (100 m), walker 1.5 m/s")
for r in (0.1,0.5,1.0,2.0,4.0): print(f"  r {r} t {100/r:.0f} s walker {100/r*1.5:.0f} m")
print("== arrival time from distances at r=0.5 and 1.0")
for D in (20,50,100,200): print(" ",D,"m:",D/0.5,"s",D/1.0,"s")
print("== labour: perimeter of 300x300 =",1200, "m")
for wdt in (2,4,10): print(f"  width {wdt} m: area {1200*wdt} m2 -> person-hours {1200*wdt/15:.0f}, person-days(8h) {1200*wdt/15/8:.0f}")
print("== small plot: 40 m x 40 m store yard, perimeter 160 m, strip 6 m -> m2",160*6,"ph",160*6/15)
print("   house 8x6 m ring 10 m: outer dims 28x26 ->",28*26-8*6,"m2 clearing; ph",(28*26-48)/15)
print("== back-fire t = width/0.02: 5 m",5/0.02,"s; 10 m",10/0.02,"s")
print("== test plot 20x20: perimeter 80 m, 3 m line =",80*3,"m2, ph",80*3/15)
print("== burn block 50 m x 100 m = ",50*100,"m2 =",0.5,"ha; fuel at w=0.2 =",0.2*5000,"kg dry grass; energy ignored")
print("== fuel mass: 1 ha at 0.4 kg/m2 =",0.4*10000,"kg")
print("== heat release check I=H c w r w=0.4 r=0.5:",I(0.4,0.5))
print("== flame length doubling: 2**0.46 =",round(2**0.46,3))
print("== Rule with wind: burn-back speed 0.02 m/s -> 72 m/h; 50 m block depth burn time h:",50/0.02/3600)
