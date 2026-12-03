"""B08 Ch2 calculations. Run: python3 review/calc/B08_ch2_wells_calc.py
Inputs are stated assumptions unless marked SOURCE. Asserts check arithmetic."""
import math
def cyl(d_m,h_m): return math.pi*(d_m/2)**2*h_m*1000  # litres
print("T1 water in casing per metre depth of water (L/m) and per ft (L)")
for din in (4,6,8,36,48):
    d=din*0.0254; print(din,"in", round(cyl(d,1),1),"L/m", round(cyl(d,0.3048),2),"L/ft")
# SOURCE check: AHS table 1 (4,6,8 in): water needed 5,10.9,19.1 L/ft; bleach 4.75,10.5,18 mL (5.25%) for 50 ppm
print("\nT2 AHS 50 mg/L dose check: mL of 5.25% bleach = V_L*50 mg/L / 52500 mg/mL")
for V,src in ((5,4.75),(10.9,10.5),(19.1,18)):
    ml=V*50/52.5/1000*1000/1  # V*50 mg /52500 mg/L = L -> *1000 mL
    ml=V*50/52500*1000
    print(V,"L ->",round(ml,2),"mL (source",src,")"); assert abs(ml-src)/src<0.06
for din,vtab in ((4,5),(6,10.9),(8,19.1)):
    print(din,"in: table volume / casing volume per ft =",round(vtab/cyl(din*0.0254,0.3048),2))
print("\nT3 dig well 1.2 m dia inside lining, 12 m deep, water 3 m: standing volume and 50 mg/L dose (5.25% bleach, 1.5x vol)")
V=cyl(1.2,3); print("standing L",round(V)); sol=1.5*V; print("solution L",round(sol),"bleach mL",round(sol*50/52500*1000)); assert round(V)==3393
print("\nT4 rock/hardpan catchment yield L = A*P(mm)*C ; A m2")
for A in (200,500,1000):
    for P,C in ((150,0.5),(150,0.7),(250,0.5)): print(A,P,C,round(A*P*C))
print("\nT5 cistern size to bridge dry period: demand L/day * people * days, + evap loss")
for ppl,l,days in ((10,10,180),(10,5,180),(20,10,240)):
    print(ppl,l,days,"m3",ppl*l*days/1000)
print("\nT6 open vs covered tank evaporation loss (assume 2.5 m/yr open pan-type surface, UNVERIFIED; lake factor 0.7)")
for Ad in (2,5,10):
    A=Ad; print("surface m2",A,"loss m3/yr open",round(A*2.5*0.7,2))
print("\nT7 tank geometry: cylinder d,h volume m3; and wall hoop tension T=rho*g*h*r (N/m) at base")
for d,h in ((2,3),(3,3),(4,2.5)):
    v=math.pi*d*d/4*h; T=1000*9.81*h*d/2
    print(d,h,"V m3",round(v,2),"hoop N/m at base",round(T)); 
print("\nT8 well recovery test: drawdown s, recovery rate r = A*ds/dt")
A=math.pi*0.6**2; ds=0.5; dt=40
print("area m2",round(A,3),"inflow L/min",round(A*ds*1000/dt,1),"L/day",round(A*ds*1000/dt*1440)); 
print("\nT9 buoyancy of empty buried tank: uplift N = rho_w*g*V displaced; compare tank weight")
V=math.pi*1*1*2.5; print("V",round(V,2),"uplift kN",round(1000*9.81*V/1000,1))
print("\nT10 rope/bucket hoist: load kN-> bucket 20 L water+bucket 4 kg ->",20+4,"kg =",round(24*9.81),"N")
print("OK")
