"""A09 Vol09 Ch1 Part 8 ventilation calculations. Run: python3 a09_mine_ventilation_calc.py
All inputs marked ASSUMED are planning assumptions, not measurements."""
import math
g=9.81; R_AIR=287.05  # J/(kg K), dry air (humidity ignored)
def pressure_at(h): return 101325*(1-2.25577e-5*h)**5.25588  # standard atmosphere, Pa
def rho(p,Tc): return p/(R_AIR*(Tc+273.15))
def res(k,L,per,A): return k*L*per/A**3   # kg/m^7 = N s2/m8 (k at 1.2 kg/m3)
def nvp(H,p,t_in,t_out): return g*H*(rho(p,t_out)-rho(p,t_in))

print("== 1. Oxygen/CO2 dilution vs rule-of-thumb airflow ==")
for label,o2 in (("rest",0.5),("hard work",2.0)):  # L/min O2 ASSUMED
    co2=0.85*o2  # RQ 0.85 ASSUMED
    q=co2/0.005/1000  # m3/min to hold added CO2 at 0.5% (ASSUMED target)
    print(f"{label}: O2 {o2} L/min, CO2 {co2:.2f} L/min -> {q:.2f} m3/min per person for CO2 dilution only")
print("Original rule 3-6 m3/min per person = %.3f-%.3f m3/s"%(3/60,6/60))
print("10%% of methane LFL (5%%) = %.1f%% CH4"%(0.10*5))

print("\n== 2. Natural ventilation pressure (NVP) ==")
elev=1000  # m ASSUMED site elevation
p=pressure_at(elev); print(f"p at {elev} m = {p/1000:.2f} kPa")
H=15.0; t_in=8.0  # shaft height m, rock temp deg C ASSUMED
cases={"deep winter -20C":-20,"cold -5C":-5,"shoulder +8C":8,"summer +25C":25}
A,per,L=1.5*1.8,2*(1.5+1.8),200.0
Ash,pershf,Lsh=1.0,4.0,H
for kname,k in (("rock drift k=0.0088",0.0088),("cribbed/timbered k=0.0678",0.06781)):
    Rd=res(k*(rho(p,t_in)/1.2),L,per,A); Rs=res(0.0088*(rho(p,t_in)/1.2),Lsh,pershf,Ash)
    Rt=Rd+Rs
    print(f"-- {kname}: A={A:.2f} m2 per={per:.1f} m L={L:.0f} m; R drift {Rd:.3f}, shaft {Rs:.3f}, total {Rt:.3f}")
    for n,t_out in cases.items():
        P=nvp(H,p,t_in,t_out)
        Q=math.copysign(math.sqrt(abs(P)/Rt),P)
        ppl=abs(Q)*60/4.5
        print(f"   {n:18s} NVP {P:6.2f} Pa  Q {Q:6.3f} m3/s ({abs(Q)*60:5.1f} m3/min)  people at 4.5 m3/min each: {ppl:4.1f}")

print("\n== 3. Duct (forced air) ==")
Q=0.05; D=0.30; Ld=30.0; f=0.02  # ASSUMED f
Aduct=math.pi*D**2/4; v=Q/Aduct; r=rho(p,10)
dp=f*(Ld/D)*r*v*v/2
print(f"Q {Q} m3/s D {D} m L {Ld} m: v {v:.2f} m/s, dP {dp:.3f} Pa = {dp/g:.3f} mm water")
for leak in (0.0,0.3,0.5):
    print(f"  leakage {leak:.0%}: bellows must supply {Q/(1-leak):.3f} m3/s = {Q/(1-leak)*60:.1f} m3/min")
print("U-tube manometer: 1 mm water column = %.2f Pa"%g)

print("\n== 4. Purge time of dead-end drift (well-mixed, optimistic) ==")
V=1.5*1.8*30; Qd=0.05
for c0,c in ((5.0,0.5),(1.0,0.5),(10.0,1.0)):
    t=V/Qd*math.log(c0/c)
    print(f"V {V:.0f} m3, {c0}% -> {c}%: t = {t/60:.0f} min; x3 mixing margin = {3*t/60:.0f} min")
print("\n== 5. Airflow measurement ==")
a=1.5*1.8
for t in (20,30,60):
    v=10/t; print(f"10 m in {t} s: v {v:.2f} m/s, Q = {v*a:.2f} m3/s ({v*a*60:.1f} m3/min) in {a:.2f} m2")
