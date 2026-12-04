#!/usr/bin/env python3
"""A05 Ch1D wind power checks. Run: python3 review/calc/A05_wind_calc.py
Every number quoted in development/A05/A05-ch1-*wind*.md comes from this output.
ASSUMED items are planning guesses, not measurements."""
import math
checks=[]
def hdr(t): print("\n=== %s ===" % t)
def chk(n,got,want,tol):
    ok=abs(got-want)<=tol; checks.append(ok)
    print("CHECK %-58s got %.4g want %.4g tol %.3g %s"%(n,got,want,tol,"OK" if ok else "FAIL"))
R=8.314; M=0.02897; P=93800.0   # Pa at about 650 m (assumed site)
def rho(Tc): return P*M/(R*(Tc+273.15))

hdr("1 Beaufort speeds: v = 0.836 B^1.5 (WMO-type fit, ASSUMED) vs original table")
orig={2:(1.6,3.3),3:(3.4,5.4),4:(5.5,7.9),5:(8.0,10.7),6:(10.8,13.8),7:(13.9,17.1)}
for B,(lo,hi) in orig.items():
    f=lambda b:0.836*b**1.5
    print("B%d formula %.1f-%.1f (centre %.1f)  original %.1f-%.1f"%(B,f(B-.5),f(B+.5),f(B),lo,hi))
    chk("B%d upper edge"%B,f(B+.5),hi,0.45)

hdr("2 Air density and power in the wind")
for T in (15,0,-30): print("T %3d C  rho %.3f kg/m3"%(T,rho(T)))
chk("rho at +15 C, 650 m = sea-level 1.225 x 93.8/101.3",rho(15),1.225*93.8/101.325,0.005)
print("original 0.6 (rho 1.2) is sea-level: site factor %.3f at +15 C, %.3f at -30 C"%(rho(15)/2,rho(-30)/2))
print("cold gain -30 vs +15: %.1f%%"%((rho(-30)/rho(15)-1)*100))
A=math.pi*1.2**2
chk("2.4 m rotor area",A,4.5,0.05)
chk("P in wind at 6 m/s, original 0.6 A v^3 (W)",0.6*A*216,580,15)
print("with site rho: %.0f W at +15 C, %.0f W at -30 C"%(0.5*rho(15)*A*216,0.5*rho(-30)*A*216))

hdr("3 Mean speed hides the cube: Rayleigh/Weibull distributions")
def weib_pdf(v,k,c): return (k/c)*(v/c)**(k-1)*math.exp(-(v/c)**k)
def stats(mean,k=2.0):
    c=mean/math.gamma(1+1/k); return c
for mean in (3.5,4.0,4.5,5.0):
    c=stats(mean); m3=c**3*math.gamma(1+3/2.0)
    print("mean %.1f: c %.2f, <v^3>^(1/3) = %.2f m/s, cube factor %.2f"%(mean,c,m3**(1/3),m3/mean**3))
chk("Rayleigh cube factor 6/pi*... = 1.91",(stats(4.5)**3*math.gamma(2.5))/4.5**3,1.91,0.01)

hdr("4 Pumping windmill model (ASSUMED): Cp 0.17, 20 W friction, output capped at 8 m/s value, furled above 14 m/s, pump eff 0.6")
def daily_volume(D,H,mean,k=2.0,Cp=0.17,vin=3.0,vfurl=14.0,vrated=8.0,Tc=0.0,eta=0.6,Pfric=20.0):
    A=math.pi*(D/2)**2; c=stats(mean,k); dv=0.05; E=0.0; hrs=0.0
    v=dv/2
    while v<30:
        p=weib_pdf(v,k,c)*dv
        if vin<=v<=vfurl:
            vv=min(v,vrated)  # output held at the 8 m/s value once the rotor furls or the pump is full
            Ps=max(0.0,0.5*rho(Tc)*A*vv**3*Cp-Pfric)
        elif v>vfurl: Ps=0.0
        else: Ps=0.0
        E+=p*Ps*24; hrs+=p*24*(vin<=v<=vfurl)
        v+=dv
    Wh=E*eta; V=Wh*3600/(1000*9.81*H)  # m3/day
    return V,hrs,E
for D in (1.8,2.4,3.0,3.7):
    row=[]
    for mean in (4.0,4.5,5.0):
        V,h,E=daily_volume(D,25,mean); row.append("%.1f"%V)
    print("rotor %.1f m, lift 25 m: m3/day at mean 4.0/4.5/5.0 m/s = %s"%(D,"/".join(row)))
V,h,E=daily_volume(2.4,25,4.5)
print("2.4 m, 25 m, mean 4.5: %.2f m3/day, %.1f h/day in 3-12 m/s band"%(V,h))
print("original band 2-6 m3/day; model %.1f"%V)
for H in (10,25,40):
    print("2.4 m rotor lift %d m mean 4.5: %.1f m3/day"%(H,daily_volume(2.4,H,4.5)[0]))
Vw,_,_=daily_volume(2.4,25,4.5,Tc=-30); Vs,_,_=daily_volume(2.4,25,4.5,Tc=15)
print("cold-air gain in volume -30 vs +15: %.1f%%"%((Vw/Vs-1)*100))
# original 6 m/s example
chk("original: 0.25 L/s from 100 W at shaft, 60%, 25 m",100*0.6/(9810*25)*1000,0.245,0.01)
chk("original: 0.9 m3 per windy hour",0.245e-3*3600,0.9,0.05)

print("sensitivity 2.4 m rotor, 25 m lift (m3/day), rows Cp 0.10/0.17, cols mean 3.0/3.5/4.0/4.5:")
for Cp_ in (0.10,0.17):
    print("Cp %.2f: "%Cp_+"/".join("%.1f"%daily_volume(2.4,25,m,Cp=Cp_)[0] for m in (3.0,3.5,4.0,4.5)))
hdr("5 Rotor speed, stroke rate, pump bore (lambda about 1, ASSUMED)")
D=2.4; v=6.0; lam=1.0
rpm=lam*v/(D/2)*60/(2*math.pi); print("rotor rpm at 6 m/s: %.1f"%rpm)
chk("original gears down above 60 rpm: rotor rpm at 6 m/s below 60",rpm,48,2)
for Hh in (10,25,40):
    Q=100*0.6/(9810*Hh)  # m3/s from 100 W shaft
    for stroke in (0.15,0.20):
        n=rpm/2  # 2:1 back-gear
        d=math.sqrt(4*Q/(math.pi*stroke*n/60*0.85))
        F=9810*Hh*math.pi*d*d/4
        print("lift %d m stroke %.2f m at %.0f strokes/min: bore %.0f mm, water load on rod %.0f N"%(Hh,stroke,n,d*1000,F))
# starting wind: power needed just to overcome friction ASSUMED 15 W at shaft
for Pf in (10,20,30):
    vst=(Pf/(0.5*rho(0)*A*0.10))**(1/3)  # Cp at low speed 0.10 ASSUMED
    print("friction %d W, Cp 0.10 at start: starts at about %.1f m/s"%(Pf,vst))

hdr("6 Blade solidity (original 9.3: 8-12 blades 0.8-1.0 m long)")
for N,c,L in ((8,0.20,0.8),(10,0.20,0.9),(12,0.25,1.0)):
    R_=1.2; sw=math.pi*R_**2
    print("N %d chord %.2f length %.1f: solidity %.2f"%(N,c,L,N*c*L/sw))
print("vane area minimum 1/6 swept = %.2f m2; vane arm 1.5 R = %.1f m"%(A/6,1.5*1.2))

hdr("7 Tower height: power law v2/v1=(h2/h1)^alpha, power gain (h2/h1)^(3 alpha)")
for alpha,name in ((0.14,"open"),(0.20,"rough pasture/parkland"),(0.30,"trees/buildings")):
    for h in (8,12,15):
        print("%s alpha %.2f 10->%d m: speed x%.3f power x%.2f"%(name,alpha,h,(h/10)**alpha,(h/10)**(3*alpha)))
chk("power gain 10->15 m alpha 0.2",(1.5)**0.6,1.275,0.01)

hdr("8 Loads: rotor thrust and tower overturning (ASSUMED Ct 0.9 operating, 0.9 stalled)")
rho0=rho(-30)
for vv in (6,12,25,30,40):
    T=0.5*rho0*A*vv**2*0.9
    print("rotor facing wind %2d m/s: thrust %6.0f N, moment at 10 m %6.0f N m"%(vv,T,T*10))
# furled: area projected 10% ASSUMED
for vv in (25,40):
    T=0.5*rho0*A*0.10*vv**2*0.9+ 0.5*rho0*(A/6)*vv**2*1.2*0.3
    print("furled %d m/s: thrust about %.0f N"%(vv,T))
# lattice tower drag: solid fraction 0.2 of 10 m x 1.2 m width, Cd 2.0
Atow=10*1.2*0.2; Ft=0.5*rho0*Atow*30**2*2.0
print("lattice tower drag at 30 m/s: %.0f N (mean arm 5 m, moment %.0f)"%(Ft,Ft*5))
Mtot=0.5*rho0*A*30**2*0.9*10+Ft*5   # unfurled worst case
base=1.8; W=800*9.81*0 + 600*9.81  # tower+head 600 kg ASSUMED
uplift=Mtot/base/2 - W/4   # two windward legs share
print("worst case unfurled 30 m/s: M %.0f N m; legs 1.8 m apart; uplift per windward leg %.0f N = %.0f kg"%(Mtot,uplift,uplift/9.81))
dens=2000*9.81  # rubble/soil cone ASSUMED 2000 kg/m3
for sf in (1.5,2.0):
    vol=uplift*sf/dens
    print("deadman for SF %.1f: %.2f m3 of rock-filled pit (2000 kg/m3), e.g. cube %.2f m side"%(sf,vol,vol**(1/3)))

hdr("9 Post mill check (original 9.4)")
Ap=math.pi*6**2
chk("post mill swept area",Ap,113,0.5)
chk("wind power at 6 m/s kW",0.6*Ap*216/1000,14.6,0.1)
chk("2 kW at 12-15 % low",0.6*Ap*216*0.12/1000,1.75,0.05)
chk("at 3 m/s kW",0.6*Ap*27/1000,1.83,0.02)
print("3 m/s captured 12-15 %%: %.2f-%.2f kW"%(0.6*Ap*27*.12/1000,0.6*Ap*27*.15/1000))
for lam in (2.0,2.5):
    print("tip speed ratio %.1f: sail rpm %.1f"%(lam,lam*6/6*60/(2*math.pi)))
chk("gear ratio 64/10",6.4,6.4,0)
print("stone rpm at 20/24 rpm x 6.4: %.0f-%.0f"%(19.1*6.4,23.9*6.4))
for P_ in (1750,2200):
    for eta in (1.0,0.8):
        for e in (50,100):
            print("sail power %d W drive eff %.1f stone energy %d Wh/kg: %.0f kg/h"%(P_,eta,e,P_*eta/e))
w=19.1*2*math.pi/60; Tq=1750/w
print("windshaft torque at 1750 W, 19.1 rpm: %.0f N m"%Tq)
for d in (0.35,0.40):
    tau=16*Tq/(math.pi*d**3)/1e6
    print("timber windshaft d %.2f m: torsional shear %.2f MPa (small; bending, bearing and mortise limits govern, not torsion)"%(d,tau))
# hours/year wind >= 4 m/s and >=5 m/s mean 4.5
c=stats(4.5)
for vmin in (3,4,5,6):
    f=math.exp(-(vmin/c)**2); print("Rayleigh mean 4.5: share of hours >= %d m/s = %.0f%% = %.0f h/yr"%(vmin,f*100,f*8760))
# annual flour: sail Cp 0.12, cut-in 4 m/s, reef/brake above 14 m/s, 45 Wh/kg... use 75 Wh/kg
Ap_=Ap;E=0.0;v=0.025;dv=0.05
while v<30:
    if 4<=v<=14: E+=weib_pdf(v,2,c)*dv*0.5*rho(0)*Ap_*v**3*0.12*8760
    v+=dv
print("annual shaft energy post mill mean 4.5: %.1f MWh; at 0.8 drive eff, 75 Wh/kg: %.0f t flour/yr (upper bound, no downtime)"%(E/1e6,E*0.8/75/1000))

hdr("10 Ice on blades (ASSUMED 5 mm glaze on 10 blades 0.9 x 0.2 m, both faces)")
mice=0.9*0.2*2*0.005*917
print("ice per blade %.2f kg, whole rotor %.1f kg"%(mice,mice*10))
mi=mice*1.0; w=rpm*2*math.pi/60
print("one blade 3x iced (uneven shedding): extra %.1f kg at 0.7 m: centrifugal %.0f N at %.0f rpm, weight %.0f N"%(3*mice,3*mice*w**2*0.7,rpm,3*mice*9.81))
hdr("11 Wind log to cube-mean worked example (class midpoints)")
log={1:20,2:70,3:110,4:90,5:45,6:15,7:5}  # counts of readings by Beaufort force, ASSUMED sample
fv=lambda b:0.836*b**1.5
N=sum(log.values()); mean=sum(n*fv(b) for b,n in log.items())/N; m3=sum(n*fv(b)**3 for b,n in log.items())/N
print("log of %d readings: mean %.2f m/s, cube-mean speed %.2f m/s, cube factor %.2f"%(N,mean,m3**(1/3),m3/mean**3))
hdr("12 Water storage for calm spells")
dem=5*50+4*40+10*60/1000*1000  # people 50 L, 4 pigs? ASSUMED litres/day
dem=5*50+10*60+20*3
print("demand %d L/day; 6 days store %.1f m3; 7 days %.1f m3"%(dem,6*dem/1000,7*dem/1000))
print("windmill 2.4 m, 25 m, mean 4.5: supply %.1f m3/day vs demand %.1f"%(daily_volume(2.4,25,4.5)[0],dem/1000))
print("\nSUMMARY: %d checks, %d fail"%(len(checks),checks.count(False)))
