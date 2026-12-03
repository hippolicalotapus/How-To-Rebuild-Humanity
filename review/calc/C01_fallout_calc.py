"""C01 Ch1 fallout decay, dose and shielding. Run: python3 review/calc/C01_fallout_calc.py
Model: dose rate outside R(t)=R1*t**-1.2 (t hours after burst; R1 = extrapolated 1-hour rate).
Cumulative outside dose t1..t2: D = 5*R1*(t1**-0.2 - t2**-0.2)  [integral of R1*t**-1.2 dt]
Inside dose = outside dose * TF, TF = 1/PF.  Slab model: PF = 2**(x/HVL).
Sources: HVL steel 1.8, concrete 5.6, earth 8.4, water 12.2, wood 22.4 cm (FM 8-10-7 App B Table B-1, read 2026-12-04);
OTA 'Effects of Nuclear War' factor-of-10 thickness in inches: steel 3.7 concrete 12 earth 18 water 26 wood 50 (read 2026-12-04).
"""
from math import log2, log10
K=1.2
def rate(R1,t): return R1*t**-K
def dose(R1,t1,t2): return (R1/(K-1))*(t1**-(K-1)-t2**-(K-1))
print("7^1.2 =",round(7**K,3))
print("--- Table 1 relative dose rate R(t)/R1 and 7-10 check")
for t in (1,2,4,7,12,24,48,49,72,168,336,720):
    print(f"t={t:4d} h  R/R1={t**-K:.5f}  R(t)/R(1h) as fraction {100*t**-K:.3f}%  t/24={t/24:.2f} d")
print("check 7h->49h ratio", round(rate(1,7)/rate(1,49),3), " 1h->7h", round(rate(1,1)/rate(1,7),3))
print("--- Table 2 outside dose per unit R1 (R1 in Gy/h -> Gy; multiply), enter at t1 leave at t2 (hours)")
rows=[(1,48),(1,168),(1,336),(1,720),(2,48),(6,48),(12,48),(24,48),(24,168),(48,168),(48,336),(168,336),(168,720)]
for a,b in rows: print(f"{a:4d}-{b:4d} h: {dose(1,a,b):.4f} R1-hours")
print("limit to infinity from t1=1:",5.0)
print("--- Table 3 thickness for PF (slab, HVL set A) cm")
H={'steel':1.8,'concrete':5.6,'earth':8.4,'water':12.2,'wood':22.4}
O={'steel':3.7,'concrete':12,'earth':18,'water':26,'wood':50}  # inches per factor 10
for pf in (2,10,100,1000):
    print("PF",pf,"HVLs",round(log2(pf),2),{m:round(h*log2(pf),1) for m,h in H.items()})
print("OTA scale: cm per factor 10:",{m:round(v*2.54,1) for m,v in O.items()}, " implied HVL cm:",{m:round(v*2.54/log2(10),2) for m,v in O.items()})
print("OTA/FM HVL ratio:",{m:round(v*2.54/log2(10)/H[m],2) for m,v in O.items()})
print("thickness PF10,100,1000 using OTA (cm):",{pf:{m:round(v*2.54*log10(pf),1) for m,v in O.items()} for pf in (10,100,1000)})
print("--- check FM 8-10-7 closed shelter 91 cm earth: slab PF",round(2**(91/8.4)),"TF",2**-(91/8.4),"; table residual TF 0.005 -> PF 200")
print("--- mixed layers: 28 cm concrete + 42 cm earth HVLs", 28/5.6+42/8.4, "PF", round(2**(28/5.6+42/8.4)))
print("--- OTA worked-example check: basement PF10, outside total 4000 R in 7 d -> inside",4000/10)
print("--- Worked example: R1 from reading 0.5 Gy/h at t=6 h:",0.5*6**K)
R1=0.5*6**K
print("   R at 24h",round(rate(R1,24),4),"R at 48h",round(rate(R1,48),4),"R at 168h",round(rate(R1,168),5))
for pf in (10,100,1000):
    print(f"   PF {pf}: inside dose 6..48h {dose(R1,6,48)/pf:.4f} Gy ; 6..336h {dose(R1,6,336)/pf:.4f} Gy ; outside {dose(R1,6,48):.3f}, {dose(R1,6,336):.3f}")
print("--- Exit time: leave when R(t)*PF-limited... time for outside rate to fall to Rlim: t=(R1/Rlim)**(1/1.2)")
for Rlim in (0.1,0.01,0.001):
    print(f"   Rlim {Rlim} Gy/h -> t={(R1/Rlim)**(1/K):.1f} h = {(R1/Rlim)**(1/K)/24:.2f} d")
print("--- Short trip: 20 min outside at t=48h",rate(R1,48)/3,"Gy; at 168h",rate(R1,168)/3)
print("--- Hand-calc check of 7-10: R1=1000 -> t=7:",round(rate(1000,7),1),"t=49:",round(rate(1000,49),1),"t=343:",round(rate(1000,343),2))
print("--- earth roof load: OTA 100 lb/ft3 ->",round(100*16.0185,0),"kg/m3")
for h in (0.3,0.6,0.91,1.2):
    m=h*1602; print(f"   cover {h} m: {m:.0f} kg/m2 = {m*9.81/1000:.1f} kN/m2")
print("--- sandbag count wall 1 m long x 1 m high x 0.4 m thick, bag 0.015 m3 filled (ASSUMED):",round(1*1*0.4/0.015),"bags; mass at 1602 kg/m3:",round(0.4*1602),"kg")
print("--- dig volume 1 person-day check not asserted (no source)")
print("--- worked: need PF100 with earth only OTA scale",round(2*45.7,1),"cm; FM scale",round(6.64*8.4,1),"cm")
