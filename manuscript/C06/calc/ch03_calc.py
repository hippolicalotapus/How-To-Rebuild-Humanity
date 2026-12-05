"""C06 ch03 arithmetic. Run: python3 -I ch03_calc.py. Planning assumptions are marked in the chapter."""
import math, statistics
H=[("2008 TC3",20.1),("2014 AA",20.8),("2018 LA",8.5),("2019 MO",13.5),("2022 EB5",2.0),("2022 WJ1",3.6),("2023 CX1",6.7),("2024 BX1",2.7),("2024 RW1",10.9),("2024 UQ",1.8),("2024 XA1",10.3),("2026 JN4",5.5),("2026 RW1",7.4)]
h=[x for _,x in H]
print("T1 warning hours n=%d min=%.1f max=%.1f median=%.1f mean=%.2f under12=%d"%(len(h),min(h),max(h),statistics.median(h),sum(h)/len(h),sum(1 for x in h if x<12)))
print("T2 pendulum L=g T^2/(4 pi^2)")
for T in (2.0,1.0): print("  T=%.0f s L=%.3f m"%(T,9.81*T*T/(4*math.pi**2)))
print("T3 hand scale angle=2 atan(w/2a)")
for a in (60,70):
    print("  a=%d cm:"%a, ", ".join("%d cm=%.1f"%(w,2*math.degrees(math.atan(w/2/a))) for w in (2,5,10,15,20,30)))
print("T4 two-station fix (example 2): A(0,0) B(40,0) P(30,60) height 25 km")
P=(30,60);B=(40,0)
aA=math.degrees(math.atan2(P[0],P[1]))%360;aB=math.degrees(math.atan2(P[0]-B[0],P[1]-B[1]))%360
print("  azA=%.2f azB=%.2f crossing=%.2f"%(aA,aB,abs(aA-aB)))
def fix(a1,a2):
    s1,c1=math.sin(math.radians(a1)),math.cos(math.radians(a1));s2,c2=math.sin(math.radians(a2)),math.cos(math.radians(a2))
    # t1*(s1,c1) = (40,0)+t2*(s2,c2)
    det=-s1*c2+c1*s2  # solve t1*s1 - t2*s2 = 40 ; t1*c1 - t2*c2 = 0
    t1=(40*(-c2))/(s1*(-c2)-(-s2)*c1) if False else None
    A=[[s1,-s2],[c1,-c2]];b=[40,0]
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    t1=(b[0]*A[1][1]-A[0][1]*b[1])/d
    return (t1*s1,t1*c1)
print("  exact fix",tuple(round(v,2) for v in fix(aA,aB)))
for dA,dB in ((2,0),(-2,0),(2,2),(-2,-2),(0,2)):
    print("  err A%+d B%+d -> P=(%.2f,%.2f)"%(dA,dB,*fix(aA+dA,aB+dB)))
dA=math.hypot(*P);print("  d_A=%.2f e_A=%.2f h=%.1f; elev +2 deg gives h=%.1f"%(dA,math.degrees(math.atan(25/dA)),dA*math.tan(math.atan(25/dA)),dA*math.tan(math.atan(25/dA)+math.radians(2))))
print("T5 position error ~ sigma*R/sin(gamma), R=12 km sigma=2 deg")
for g in (15,30,60,90): print("  gamma=%d -> %.2f km"%(g,math.radians(2)*12/math.sin(math.radians(g))))
print("T6 apparent rate w=v/d, v=18.6 km/s")
for d in (30,60,100,200): print("  d=%d km -> %.1f deg/s"%(d,math.degrees(18.6/d)))
print("T7 evacuation: zone 20 U 10 Tav 12 t0 1.5")
for s in (3,10): Tn=1.5+30/s;print("  s=%d Tneed=%.1f margin=%.0f%%"%(s,Tn,(12-Tn)/12*100))
print("T8 delay s per km =",round(1/0.34,2))
print("T9 time for sound to reach 20 km:",round(20/0.34),"s")
