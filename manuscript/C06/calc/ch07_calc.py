# C06 ch07 calc: shallow-water wave speed, arrival time, vertical refuge walking time.
# All inputs are planning values; run with python3 -I.
import math
g=9.81
print("Wave speed c = sqrt(g*d), long-wave approximation")
for d in (4000,2000,1000,200,50,10,5):
    c=math.sqrt(g*d)
    print(f"depth {d:5d} m  speed {c:6.1f} m/s  {c*3.6:6.0f} km/h")
print("\nTravel time over a path, mean depth d, distance D km")
for D,d in ((100,2000),(500,3000),(1000,4000),(3000,4000)):
    c=math.sqrt(g*d); t=D*1000/c/60
    print(f"D {D:5d} km  mean depth {d} m  time {t:7.0f} min = {t/60:5.1f} h")
print("\nGreen's law amplitude growth, A2/A1=(d1/d2)^0.25 (shoaling only)")
for d1,d2 in ((4000,10),(1000,10),(200,5)):
    print(f"{d1}->{d2} m: factor {(d1/d2)**0.25:4.2f}")
print("\nWalking-time budget to reach 30 m height (Ready.gov 100 ft) or 1.6 km inland (1 mile)")
for speed,label in ((1.2,'slow, injured/child group'),(0.8,'very slow, carrying someone'),(1.5,'normal')):
    print(f"{label}: 1.6 km in {1600/speed/60:5.1f} min; 800 m in {800/speed/60:5.1f} min")
print("Stair climb to 30 m: about 10 floors at 3 m; at 12 s per floor = ",10*12/60,"min")
print("\nRun-up / flood-depth force: drag-free hydrostatic pressure 1 m water = ",round(1000*g*1/1000,1),"kPa; 1 m/s... momentum force per m width F=0.5*rho*Cd*h*v^2, Cd=2")
for h,v in ((0.5,2),(1,3),(2,5)):
    print(f"depth {h} m, speed {v} m/s: force {0.5*1000*2*h*v*v/1000:5.1f} kN per m width")
print("\nHazard: knee-deep (0.5 m) at 2 m/s knocks adults down in practice [UNVERIFIED]; use as rule: never walk in moving water above knee.")
