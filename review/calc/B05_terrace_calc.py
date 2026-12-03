"""B05 Ch2 calc: terrace geometry, dry-stone retaining wall statics (Rankine), rational-method runoff, Manning ditch, A-frame slope.
Formulas: VI = S*Wb/(100 - S*U) (Purdue ISCO12 'Bench Terrace Design Made Simple', citing FAO); cut C = Wb*VI/8 per m run (same source).
Soil/stone properties and C, i, n are ASSUMED for worked examples, not measured. Run: python3 B05_terrace_calc.py"""
import math
def VI(S,Wb,U): return S*Wb/(100-S*U)
# source example check: 4 m bench, machine U=1, 15 deg slope
S15=100*math.tan(math.radians(15)); print("tan15 slope %%=%.1f ; VI=%.2f m (source says 1.46)"%(S15,VI(26.8,4,1)))
# independent derivation check: riser height RH satisfies RH = s*(Wb+U*RH)
for S,Wb,U in [(10,2,.5),(25,3,.75),(40,4,.5)]:
    s=S/100; RH=VI(S,Wb,U); print("derivation check S=%d Wb=%g U=%g RH=%.4f residual=%.2e"%(S,Wb,U,RH,RH-s*(Wb+U*RH)))
print("\nTable VI (m) / riser height, horizontal period D=Wb+U*RH, usable fraction Wb/D")
for U in (0.5,0.75):
    for Wb in (2,3,4):
        row=[]
        for S in (10,15,20,25,30,40):
            v=VI(S,Wb,U); D=Wb+U*v; row.append("%.2f/%.0f%%"%(v,100*Wb/D))
        print("U=%.2f Wb=%d: "%(U,Wb)+"  ".join(row))
print("\nCut cross-section per m run C=Wb*VI/8 (m2) and per 10 m of terrace, U=0.5")
for S in (15,25,35):
    for Wb in (2,3):
        v=VI(S,Wb,.5); c=Wb*v/8; print("S=%d Wb=%d VI=%.3f C=%.3f m2/m  10m: %.2f m3"%(S,Wb,v,c,c*10))
# U=0 exact check: cut triangle = s*Wb^2/8
S,Wb=25,3; print("U=0 check:",Wb*VI(S,Wb,0)/8, (S/100)*Wb**2/8)
# Walls
phi=30; Ka=math.tan(math.radians(45-phi/2))**2; gs=17.0; gw=20.0; mu=0.5
print("\nKa(30deg)=%.4f"%Ka)
print("Rectangular wall thickness t, soil gamma=17 kN/m3, wall gamma=20, mu=0.5, dry level backfill, no surcharge")
print("FSot=3*gw*t^2/(Ka*gs*H^2) ; FSsl=mu*gw*t*H/(0.5*Ka*gs*H^2)")
def need(H,FS,wet=False):
    if wet:
        gp=20.0-9.81; P=0.5*H*H*(Ka*gp+9.81)
    else: P=0.5*Ka*gs*H*H
    W1=gw  # per m2 section
    t_sl=FS*P/(mu*gw*H)
    t_ot=math.sqrt(FS*P*(H/3)/(gw*H/2))
    return P,t_sl,t_ot
for H in (0.5,1.0,1.5,2.0):
    P,tsl,tot=need(H,1.5); Pw,tslw,totw=need(H,1.5,True)
    print("H=%.1f dry: P=%.2f kN/m t_slide=%.2f t_overturn=%.2f (t/H sl %.3f ot %.3f) | wet(full saturated, water to top): P=%.2f kN/m (x%.2f) t_slide=%.2f t_ot=%.2f"%(H,P,tsl,tot,tsl/H,tot/H,Pw,Pw/P,tslw,totw))
print("FS check 1.0 m wall t=0.43: FSsl=%.2f FSot=%.2f"%(mu*gw*.43*1/(0.5*Ka*gs*1), 3*gw*.43**2/(Ka*gs*1)))
# Rational method
A=0.5;C=0.5;i=50.0; Q=C*i*A/360
print("\nRational Q=C*i*A/360 =%.5f m3/s = %.1f L/s (C=0.5,i=50 mm/h,A=0.5 ha)"%(Q,Q*1000))
print("unit check: 1 mm/h on 1 ha = %.6f m3/s = 1/360 = %.6f"%(10/3600,1/360))
def manning(y,b=0.3,z=1.0,n=0.03,S=0.01):
    Ar=(b+z*y)*y; Pm=b+2*y*math.sqrt(1+z*z); R=Ar/Pm; return Ar,(1/n)*Ar*R**(2/3)*math.sqrt(S)
for y in (0.1,0.15,0.2,0.25,0.3):
    Ar,q=manning(y); print("ditch b=0.3 z=1 n=0.03 S=1%% y=%.2f A=%.3f Q=%.1f L/s"%(y,Ar,q*1000))
lo,hi=0.01,1.0
for _ in range(60):
    m=(lo+hi)/2
    if manning(m)[1]<Q: lo=m
    else: hi=m
print("depth for Q=%.1f L/s : %.3f m (add freeboard)"%(Q*1000,hi))
for S in (0.005,0.01,0.02):
    print("S=%.3f depth %.3f"%(S,[None]) if False else "", end="")
for S in (0.005,0.01,0.02):
    lo,hi=0.01,1.0
    for _ in range(60):
        m=(lo+hi)/2
        if manning(m,S=S)[1]<Q: lo=m
        else: hi=m
    print("S=%.3f -> y=%.3f m"%(S,hi))
# A-frame
print("\nA-frame foot span 2.0 m: raise h cm -> slope %")
for h in (5,10,20,30,40): print(h,"cm ->",100*h/200,"%")
