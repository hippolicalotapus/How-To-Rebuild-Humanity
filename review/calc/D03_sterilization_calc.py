# D03 Ch1 steam and dry-heat sterilization calculations.
# Run: python3 review/calc/D03_sterilization_calc.py
import math
g=9.80665
# --- saturated steam: IAPWS-IF97 region 4 (basic saturation equation), p in MPa, T in K
n=[0,0.11670521452767e4,-0.72421316703206e6,-0.17073846940092e2,0.12020824702470e5,-0.32325550322333e7,
   0.14915108613530e2,-0.48232657361591e4,0.40511340542057e6,-0.23855557567849,0.65017534844798e3]
def p_sat_kpa(tc):
    T=tc+273.15; th=T+n[9]/(T-n[10])
    a=th*th+n[1]*th+n[2]; b=n[3]*th*th+n[4]*th+n[5]; c=n[6]*th*th+n[7]*th+n[8]
    return 1000*(2*c/(-b+math.sqrt(b*b-4*a*c)))**4
def t_sat_c(pkpa):
    be=(pkpa/1000)**0.25
    E=be*be+n[3]*be+n[6]; F=n[1]*be*be+n[4]*be+n[7]; G=n[2]*be*be+n[5]*be+n[8]
    D=2*G/(-F-math.sqrt(F*F-4*E*G))
    return (n[10]+D-math.sqrt((n[10]+D)**2-4*(n[9]+n[10]*D)))/2-273.15
# validate: IF97 verification values (T=300 K -> 0.353658941e-2 MPa; 500 K -> 0.263889776e1 MPa; 600 K -> 0.123443146e2 MPa)
for tk,pm in ((300,0.353658941e-2),(500,0.263889776e1),(600,0.123443146e2)):
    v=p_sat_kpa(tk-273.15)/1000; print("IF97 check p_sat(%d K)=%.9g MPa vs %.9g"%(tk,v,pm)); assert abs(v/pm-1)<1e-6
    t=t_sat_c(pm*1000)+273.15; assert abs(t-tk)<1e-4,t
# cross-check with steam-table points recalled by author (to be re-checked against a printed table)
for p,t in ((101.325,99.97),(200.0,120.21),(300.0,133.52)):
    d=t_sat_c(p)-t
    print("check T_sat(%.3f kPa)=%.2f C vs table %.2f -> diff %+.2f"%(p,t_sat_c(p),t,d)); assert abs(d)<0.05
# --- atmosphere (ISA troposphere) P = 101.325*(1-2.25577e-5 h)^5.25588
def p_atm(h): return 101.325*(1-2.25577e-5*h)**5.25588
print("\nT1 altitude -> ambient pressure, open-pot boiling point, gauge needed for 121.1 C")
Tref=121.1; Pref=p_sat_kpa(Tref)
print("Psat(121.1 C)=%.1f kPa abs"%Pref)
for h in (0,300,650,1000,1050,1500,2000,3000):
    pa=p_atm(h); print("h=%4d m Patm=%6.1f kPa boil=%5.1f C  gauge needed=%5.1f kPa = %4.1f psi"%(h,pa,t_sat_c(pa),Pref-pa,(Pref-pa)/6.894757))
print("\nT2 fixed-weight cooker: regulator set for 15 psi gauge = %.1f kPa"%(15*6.894757))
pg=15*6.894757
for h in (0,650,1050,1500,2000,3000):
    pa=p_atm(h); T=t_sat_c(pa+pg); L=10**((T-Tref)/10)
    print("h=%4d m abs=%6.1f kPa T=%5.1f C L=%.3f  hold for F0=15: %5.1f min; F0=30: %5.1f min"%(h,pa+pg,T,L,15/L,30/L))
print("\nT3 lethal rate L=10^((T-121.1)/10)")
for T in (100,105,110,115,118,120,121.1,123,125,130,132,134):
    L=10**((T-Tref)/10); print("T=%6.1f L=%10.5f  minutes needed for F0=15: %9.2f"%(T,L,15/L))
print("\nW1 boiling water 100 C: F0=15 needs %.0f min = %.1f h; 30 needs %.1f h"%(15/10**((100-Tref)/10),15/10**((100-Tref)/10)/60,30/10**((100-Tref)/10)/60))
print("W1b open pot at 650 m: boil %.1f C"%t_sat_c(p_atm(650)))
print("\nT4 log reductions N=F0/D121 ; D121 1.5, 2.5, 3.0 (sources: 1.5-3.0)")
for D in (1.5,2.5,3.0):
    print("D=%.1f: F0=15 -> %.1f logs; F0=30 -> %.1f logs; minutes for 12 logs = %.1f"%(D,15/D,30/D,12*D))
print("\nT5 CDC dry heat pairs: implied z between neighbours (empirical, not one z)")
pairs=[(170,60),(160,120),(150,150)]
for (t1,m1),(t2,m2) in zip(pairs,pairs[1:]):
    print("%d C %d min -> %d C %d min: time ratio %.3f, z=%.1f C"%(t1,m1,t2,m2,m2/m1,(t1-t2)/math.log10(m2/m1)))
print("\nW2 heat-up lag, Newtonian: T=Ts-(Ts-T0)exp(-t/tau) ; Ts=121.1, T0=20, tau=8 min ASSUMED")
Ts,T0,tau=121.1,20.0,8.0
dt=0.5; t=0; F=0; reach=None; hist=[]
while t<=60+1e-9:
    T=Ts-(Ts-T0)*math.exp(-t/tau)
    if reach is None and T>=Ts-0.5: reach=t
    hist.append((t,T)); t+=dt
for k in (0,5,10,15,20,25,30,40):
    print("t=%2d min T=%.1f"%(k,Ts-(Ts-T0)*math.exp(-k/tau)))
print("time to within 0.5 C of steam temperature: %.1f min (analytic %.1f)"%(reach,tau*math.log((Ts-T0)/0.5)))
# F0 by trapezoid over first 30 min, and by exact steps of 0.5
def Lr(T): return 10**((T-Tref)/10)
F=sum(0.5*(Lr(a[1])+Lr(b[1]))/2 for a,b in zip(hist,hist[1:]) if b[0]<=30)
print("F0 accumulated in first 30 min of ramp (trapezoid, 0.5 min step): %.2f"%F)
print("Hold needed after 30 min at 121.1 for total F0=15 would be %.1f min"%max(0,15-F))
print("\nT6 worked F0 table from logged readings (every 2 min, C): example log")
log=[85,100,108,113,117,119.5,120.5,121.0,121.2,121.1,121.1,121.0,121.1,121.2,121.1,120.8,119,115,110]
F=0
for a,b in zip(log,log[1:]):
    F+=2*(Lr(a)+Lr(b))/2
print("F0 (trapezoid, 2 min) for example log = %.2f min (readings %d)"%(F,len(log)))
print("\nT7 dead-weight regulator: m = P_gauge*A/g ; P=15 psi")
for d in (2,3,4,5):
    Aa=math.pi*(d/1000/2)**2; m=pg*1000*Aa/g
    print("orifice d=%d mm A=%.3f mm2 force=%.3f N mass=%.1f g"%(d,Aa*1e6,pg*1000*Aa,m*1000))
print("same, 10 psi (68.9 kPa) d=3 mm: %.1f g"%(10*6.894757*1000*math.pi*(0.0015)**2/g*1000))
print("\nW3 energy to bring 5 L water + 1.5 kg steel pot from 20 to 121 C (latent to make steam ignored except 0.15 kg)")
Q=5*4.186*(100-20)+5*4.186*(121-100)*1.0+1.5*0.50*(121-20)  # kJ, water cp ~4.19 (approx for 100-121), steel cp 0.50 kJ/kgK
Q+=0.15*2200
print("Q = %.0f kJ"%Q)
for eff in (0.10,0.20,0.30):
    print("wood 15 MJ/kg ASSUMED, stove eff %.0f%% -> %.2f kg wood heat-up (plus holding losses not included)"%(eff*100,Q/1000/15/eff))
