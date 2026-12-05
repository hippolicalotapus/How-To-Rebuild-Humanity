# C06 ch05 arithmetic. Published-formula scaling from the earlier draft (D1 9.3); not validated thresholds.
import math
K=0.003  # fraction of energy radiated as thermal pulse (draft value, source-level)
MJ_PER_KT=4.184e12/1e6  # J per kt = 4.184e12 -> MJ
def fluence(E_kt,r_km):
    E_J=E_kt*4.184e12
    return K*E_J/(2*math.pi*(r_km*1e3)**2)  # J/m2
def ign(E_kt): # J/m2: 0.25 MJ/m2 at 1 Mt scaled E^(1/6)
    return 0.25e6*(E_kt/1000)**(1/6)
def reach(E_kt):
    f=ign(E_kt); E_J=E_kt*4.184e12
    return math.sqrt(K*E_J/(2*math.pi*f))/1e3
print("energy_kt, ignition fluence J/m2, reach km")
for E in [10,75,440,5000,75000]:
    print(E, round(ign(E)), round(reach(E),2))
print("fluence at range, 440 kt")
for r in [2,5,10,20,40,80]:
    f=fluence(440,r); print(r,"km",round(f,1),"J/m2 ; ratio to ignition",round(ign(440)/f,1))
# Delay flash->blast at 0.34 km/s
print("blast delay s at 40 km:",round(40/0.34))
# Smoke: room air change; leakage dilution toy
print("room volume m3 for 4x5x2.5:",4*5*2.5)
# Clean-room box fan filter: CADR rule of thumb, ach = CADR*60/V
V=50.0
for cadr in [0,100,200,400]:  # m3/h assumed
    print("CADR",cadr,"m3/h extra air changes per h:",round(cadr/V,1))
# Escape time budget: crawl 1 m/s assumed; 2 exits
for d in [5,10,20]:
    print("exit distance",d,"m crawl at 0.5 m/s =",d/0.5,"s")
# Evacuation fire-spread: wind-driven spread rate assumed 1..5 km/h -> time to cover 3 km
for v in [1,3,5,10]:
    print("spread",v,"km/h; 3 km in min:",round(3/v*60))
# Water for burn cooling: 20 min at 0.1 L/min toy... skip. Firebreak clearance: 30 ft = m
print("30 ft =",round(30*0.3048,1),"m; 10 ft =",round(10*0.3048,1),"m; 3 ft =",round(3*0.3048,2),"m")
# Fahrenheit: 100F floor, 600F eye level
print("100F =",round((100-32)*5/9),"C; 600F =",round((600-32)*5/9),"C")
