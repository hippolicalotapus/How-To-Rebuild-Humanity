"""B09 Ch2 calculations: cloud base, foehn warming, wind chill (NWS), thunder distance, wind load, turnaround time.
Run: python3 review/calc/B09_weather_calc.py   (stdlib only)"""
import math
G=9.80665; CP=1004.0
print("DRY LAPSE g/cp K/km:",round(G/CP*1000,2),"(ref 9.8, Wikipedia/AAE lab 9.76)")
DEW=1.8   # K/km dew point fall in rising air (ref: about 2 K/km, Wikipedia lapse rate page)
print("cloud-base m per K =",round(1000/(9.8-DEW),1),"with dew fall 1.8; with 2.0:",round(1000/(9.8-2.0),1),"(rule 125)")
def lcl(T,Td): return 125*(T-Td)
print("\nEX1 cloud base T=14 Td=6:",lcl(14,6),"m above observer")
# Foehn example
T0,Td0,h0=20.0,10.0,1000; crest=3000; SAT=5.0   # SAT: assumed moist lapse K/km (varies ~4-9), UNVERIFIED
cb=lcl(T0,Td0); Tcb=T0-9.8*cb/1000; hcb=h0+cb
Tcrest=Tcb-SAT*(crest-hcb)/1000
Tlee=Tcrest+9.8*(crest-h0)/1000
print("\nFOEHN windward 1000 m T20 Td10: cloud base at",hcb,"m, T",round(Tcb,2),"; crest",crest,"m T",round(Tcrest,2),"; lee 1000 m T",round(Tlee,2),"gain",round(Tlee-T0,2),"K")
for sat in (4,6,9):
    print("  sensitivity sat lapse",sat,"->lee T",round(Tcb-sat*(crest-hcb)/1000+9.8*(crest-h0)/1000,1))
# Wind chill NWS (F, mph) and metric conversion
def wc_f(T,V): return 35.74+0.6215*T-35.75*V**0.16+0.4275*T*V**0.16
print("\nCHECK NWS: 0F 15mph ->",round(wc_f(0,15),1),"(NWS page: -19F)")
def wc_c(Tc,Vkmh):
    F=Tc*9/5+32; mph=Vkmh/1.609344; return (wc_f(F,mph)-32)*5/9
def wc_c_metric(T,V): return 13.12+0.6215*T-11.37*V**0.16+0.3965*T*V**0.16   # recalled Canadian/metric form
print("metric-form cross-check -10C 30km/h:",round(wc_c(-10,30),1),round(wc_c_metric(-10,30),1))
print("TABLE wind chill degC (rows air T; cols wind km/h 10 20 30 40 60)")
for T in (5,0,-5,-10,-15,-20,-30):
    print(T,[round(wc_c(T,v)) for v in (10,20,30,40,60)])
# Thunder distance
def c_sound(T): return 331.3*math.sqrt(1+T/273.15)
print("\nSOUND m/s at -10,0,10,20 C:",[round(c_sound(t),1) for t in (-10,0,10,20)],"linear 331.3+0.606T at 20:",round(331.3+0.606*20,1))
for t in (20,10,0,-10): print("  km per second at",t,"C:",round(c_sound(t)/1000,4)," seconds per km:",round(1000/c_sound(t),2))
print("NWS 5 s per mile -> s/km",round(5/1.609344,2),"; 15 s ->",round(15/5*1.609344,2),"km")
print("EX flash-to-bang 12 s at 0 C:",round(12*c_sound(0)/1000,2),"km; at 20C",round(12*c_sound(20)/1000,2))
print("30-minute rule; if storm moves 40 km/h, 5 km distance reached in min:",round(5/40*60,1))
for d in (2,5,10): print("  storm at",d,"km, speed 30 km/h arrives in",round(d/30*60),"min")
# Wind load
R=287.053; P0=101325.; T0=288.15; L=0.0065; EXP=G/(R*L)
def isa(h): 
    p=P0*(1-L*h/T0)**EXP; T=T0-L*h; return p,T,p/(R*T)
print("\nAIR DENSITY kg/m3 (ISA):",[(h,round(isa(h)[2],3)) for h in (0,1500,3000,4500)])
print("TABLE dynamic pressure q=0.5 rho V^2 (Pa) at V 10,15,20,25,30 m/s")
for h in (0,3000,4500):
    rho=isa(h)[2]; print(h,[round(0.5*rho*v*v) for v in (10,15,20,25,30)])
rho=isa(3000)[2]; q=0.5*rho*25**2; print("EX 2 m2 wall Cd1.2 (assumed) V25 at 3000 m:",round(q*2*1.2),"N =",round(q*2*1.2/9.80665,1),"kgf")
print("density ratio 3000/0:",round(isa(3000)[2]/isa(0)[2],3))
print("V needed at 3000 m for same q as 20 m/s at sea level:",round(20*math.sqrt(isa(0)[2]/isa(3000)[2]),1))
# Turnaround
print("\nTURNAROUND EX: vertical 800 m to safe low point, descent rate 300 m/h (assumed example), margin 30 min; storm expected 14:00")
t=800/300*60; print("descent",round(t),"min; leave summit by", 14*60-t-30,"min after midnight =",divmod(int(14*60-t-30),60))
# Distance by speed
print("\nTIME-DISTANCE EX: trail 6 km at 3 km/h =",6/3,"h")
