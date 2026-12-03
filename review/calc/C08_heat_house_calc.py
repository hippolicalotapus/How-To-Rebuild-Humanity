#!/usr/bin/env python3
"""C08 Ch1 calculations: indoor heat in a long hot spell. Pure stdlib. All inputs are ASSUMED planning values
(see chapter section 4). Run: python3 C08_heat_house_calc.py > C08_heat_house_calc.out.txt"""
import math
RHO, CP, G = 1.2, 1005.0, 9.80665   # kg/m3 (air ~20 C), J/kg/K, m/s2

def window_gain(A, shgc, I, shade_fraction=1.0):
    return A*shgc*I*shade_fraction            # W

def vent_power(vdot, dT):                    # W; vdot m3/s
    return RHO*CP*vdot*dT

def stack_flow(Cd, A_in, A_out, H, Ti_C, To_C):
    Aeff = 1.0/math.sqrt(1/A_in**2 + 1/A_out**2)
    Tik = Ti_C+273.15
    dT = abs(Ti_C-To_C)
    return Cd*Aeff*math.sqrt(2*G*H*dT/Tik), Aeff

print("== W1 window solar gain (SHGC 0.86 bare clear glass ASSUMED; shade factor 0.15 ASSUMED) ==")
print("area_m2  I_Wm2  bare_W  shaded_W")
for A in (1,2,4):
    for I in (400,700):
        print(f"{A:>6} {I:>6} {window_gain(A,0.86,I):>8.0f} {window_gain(A,0.86,I,0.15):>8.0f}")

print("\n== W2 ventilation power rho*cp*Vdot*dT (W) ==")
print("Vdot_m3/s \\ dT_K:   1     3     5    10")
for v in (0.05,0.1,0.3,0.5):
    print(f"{v:>9} " + " ".join(f"{vent_power(v,d):>6.0f}" for d in (1,3,5,10)))
print("check: 0.3 m3/s x 3 K =", round(vent_power(0.3,3),1), "W")

print("\n== W3 stack flow, Cd=0.6 ASSUMED; equal openings; H=height between openings ==")
print("A_each_m2 H_m dT_K  Aeff_m2  Vdot_m3/s")
for A in (0.25,0.5,1.0):
    for H in (2,4):
        for dT in (2,5):
            v,Ae = stack_flow(0.6,A,A,H,28,28-dT)
            print(f"{A:>8} {H:>3} {dT:>4} {Ae:>8.3f} {v:>9.3f}")
v,Ae=stack_flow(0.6,0.5,0.5,3,28,23)
print("worked: A=0.5,H=3,dT=5,Ti=28 ->",round(v,3),"m3/s; Aeff",round(Ae,4))
print("hand check: sqrt(2*9.80665*3*5/301.15)=",round(math.sqrt(2*G*3*5/301.15),4))

print("\n== W4 thermal mass stored heat: m*c*dT ==")
for kg,c,name in ((4600,880,'concrete 20 m2 x 0.10 m x 2300'),(4600*0.9,840,'brick-ish')):
    print(f"{name}: m={kg:.0f} c={c} 2K -> {kg*c*2/1e6:.2f} MJ = {kg*c*2/3.6e6:.2f} kWh")
print("time to remove 8.1 MJ at 1085 W:", round(8.1e6/1085/3600,2),"h (upper bound; ignores surface coupling)")

print("\n== W5 aridity index AI=P/PET (UNEP 1992 classes as read on Wikipedia 2026-12-04) ==")
def cls(ai):
    return ("hyper-arid" if ai<0.05 else "arid" if ai<0.20 else "semi-arid" if ai<0.50
            else "dry sub-humid" if ai<0.65 else "humid (>=0.65)")
for P,PET in ((50,2000),(300,1600),(350,1400),(450,1100),(550,900),(800,800)):
    print(f"P={P} PET={PET} AI={P/PET:.3f} {cls(P/PET)}")

# W6 lumped room model
def sim(strategy, days=4, dt=60.0):
    V=52.0                      # m3 room (20 m2 x 2.6 m)
    Ccap=8.0e6                  # J/K ASSUMED lumped room+mass
    UA=60.0                     # W/K ASSUMED envelope
    inf=0.5*V/3600.0            # 0.5 ACH infiltration m3/s
    Awin=4.0; shgc=0.86; Ipk=700.0
    shade = 0.15 if strategy in ("B","C") else 1.0
    Ti=30.0; out=[]
    for k in range(int(days*86400/dt)):
        t=k*dt; h=(t/3600)%24
        To=30+10*math.cos(2*math.pi*(h-16)/24)        # 20..40 C, peak 16:00
        I=Ipk*math.sin(math.pi*(h-6)/14) if 6<=h<=20 else 0.0
        Qsol=Awin*shgc*I*shade
        Qint=300.0 if (h>=18 or h<8) else 150.0       # 2 people + appliances; fewer by day (ASSUMED)
        vd=inf
        if strategy=="D": vd=0.3                      # windows open all day and night
        if strategy=="C" and To<Ti-1.0: vd=0.3        # open only when outdoors cooler by >1 K
        if strategy=="E" and To<Ti-1.0: vd=0.3        # as C but WITHOUT shade
        Q=Qsol+Qint+UA*(To-Ti)+RHO*CP*vd*(To-Ti)
        Ti+=Q*dt/Ccap
        out.append((t/3600,To,Ti))
    return out
names={"A":"closed, no shade","B":"closed, shaded","C":"shaded + open only when out < in-1 K",
       "D":"open all day and night, no shade","E":"unshaded + open only when out < in-1 K"}
print("\n== W6 lumped room, 4 days, outdoor 20-40 C (day 4 shown) ==")
res={}
for s in "ABCDE":
    r=sim(s); d4=[x for x in r if 72<=x[0]<96]
    res[s]=d4
    tmax=max(x[2] for x in d4); tmin=min(x[2] for x in d4); hmax=max(d4,key=lambda x:x[2])[0]-72
    hours26=sum(1 for x in d4 if x[2]>26)/60; hours31=sum(1 for x in d4 if x[2]>31)/60
    print(f"{s} {names[s]:<40} max {tmax:5.1f} C at {hmax:4.1f} h; min {tmin:5.1f} C; hours>26 {hours26:5.1f}; hours>31 {hours31:5.1f}")
import json
json.dump({s:[(round(x[0]-72,3),round(x[1],2),round(x[2],2)) for x in v[::30]] for s,v in res.items()},
          open("/tmp/c08_traces.json","w")) if False else None
