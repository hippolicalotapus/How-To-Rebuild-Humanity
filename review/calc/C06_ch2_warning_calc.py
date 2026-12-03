"""C06 Ch2 calculations: warning times, travel budget, apparent angular speed, two-station fireball triangulation.
Warning-period data: Wikipedia 'Asteroid impact prediction' table read 2026-12-04 (tertiary); 2008 TC3 cross-checked to NASA CNEOS (20.5 h).
Run: python3 review/calc/C06_ch2_warning_calc.py"""
import math
print("== T1 warning period (days from Wikipedia table) -> hours; stats")
W={"2008 TC3":0.837,"2014 AA":0.867,"2018 LA":0.354,"2019 MO":0.564,"2022 EB5":0.082,"2022 WJ1":0.149,"2023 CX1":0.279,
   "2024 BX1":0.114,"2024 RW1":0.455,"2024 UQ":0.074,"2024 XA1":0.431,"2026 JN4":0.230,"2026 RW1":0.307}
for k,v in W.items(): print(f"{k:9s} {v:5.3f} d = {v*24:5.1f} h = {v*1440:6.0f} min")
h=sorted(v*24 for v in W.values()); n=len(h)
print("n",n,"min %.1f max %.1f median %.1f mean %.1f"%(h[0],h[-1],h[n//2],sum(h)/n))
print("count <12 h:",sum(x<12 for x in h)," <24 h:",sum(x<24 for x in h))
print("== T2 travel budget: distance = speed x time ; time to reach R")
speeds={"walk group w/ children (ASSUMED)":3,"walk adult (ASSUMED)":5,"bicycle/cart (ASSUMED)":10,"vehicle in jam (ASSUMED)":5}
print("km covered in T hours")
for name,s in speeds.items(): print(f"{name:36s}",[f"{T}h:{s*T:g}" for T in (0.5,1,2,4,8,24)])
print("hours to cover R km")
for name,s in speeds.items(): print(f"{name:36s}",[f"{R}km:{R/s:.2f}" for R in (2,5,10,20,50)])
print("== T3 evacuation radius R_evac = R_zone + U ; mobilisation delay t0")
def need(Rz,U,t0,s): 
    R=Rz+U; return R,t0+R/s
print("example Rz=20 km, U=10 km, t0=1.5 h, walk 3 km/h:",need(20,10,1.5,3))
print("same, bicycle 10 km/h:",need(20,10,1.5,10))
print("== T4 apparent angular speed w = v sin(alpha)/d")
for d in (30,60,100,200):
    w=18.6/d; print(f"d={d} km perpendicular: {w:.4f} rad/s = {math.degrees(w):.2f} deg/s ; over 3 s {3*math.degrees(w):.1f} deg")
print("head-on (alpha=0) apparent motion = 0")
print("== T5 two-station fireball triangulation (flat plane, short baseline)")
def tri(Ax,Ay,azA,Bx,By,azB):
    # azimuth clockwise from north; direction (sin az, cos az); solve A+sA*dA = B+sB*dB
    dax,day=math.sin(math.radians(azA)),math.cos(math.radians(azA))
    dbx,dby=math.sin(math.radians(azB)),math.cos(math.radians(azB))
    det=dax*(-dby)-(-dbx)*day
    rx,ry=Bx-Ax,By-Ay
    sA=(rx*(-dby)-(-dbx)*ry)/det
    sB=(dax*ry-day*rx)/det
    return Ax+sA*dax,Ay+sA*day,sA,sB
# A at origin, B 10 km due east. Fireball point truly at (4,12) km
tx,ty=4,12
azA=math.degrees(math.atan2(tx-0,ty-0))%360; azB=math.degrees(math.atan2(tx-10,ty-0))%360
print(f"true azimuths A {azA:.2f}, B {azB:.2f}")
print("recovered:",tri(0,0,azA,10,0,azB))
print("with +/-2 deg error in A (Az A+2):",tri(0,0,azA+2,10,0,azB)[:2])
print("with -2 deg error in A:",tri(0,0,azA-2,10,0,azB)[:2])
print("with both +2:",tri(0,0,azA+2,10,0,azB+2)[:2])
print("== T6 elevation angle -> height: h = d tan(e)")
d=math.hypot(4,12)
for e in (10,20,30,45,60):
    print(f"e={e} d={d:.2f} km h={d*math.tan(math.radians(e)):.2f} km")
print("height error for 2 deg at e=30 on d=12.65:",d*math.tan(math.radians(32))-d*math.tan(math.radians(30)))
print("== T7 baseline geometry: crossing angle gamma at fireball point vs error (flat). Position error approx sigma_az*range/sin(gamma)")
for g in (15,30,60,90):
    print(g, "deg crossing; 2 deg az error at 12 km range -> %.2f km"%(math.radians(2)*12/math.sin(math.radians(g))))
print("== T8 delay-count timer: pendulum seconds. T=2*pi*sqrt(L/g); L for T=1 s")
g=9.80665
for T in (1,2): print(f"T={T}s L={g*(T/(2*math.pi))**2:.4f} m")
print("string-pendulum 1 s half-period? 'seconds pendulum' has period 2 s: L=0.9936 m")
print("count 'one-thousand-N' ~ 1 s each: ASSUMED; unverified")
print("== T9 realistic example: A(0,0), B(40,0) km, ground point under fireball (30,60), burst height 25 km")
tx,ty=30,60
azA=math.degrees(math.atan2(tx,ty))%360; azB=math.degrees(math.atan2(tx-40,ty))%360
dA=math.hypot(tx,ty); dB=math.hypot(tx-40,ty)
eA=math.degrees(math.atan(25/dA)); eB=math.degrees(math.atan(25/dB))
print(f"azA {azA:.2f} azB {azB:.2f} crossing {abs((azA-azB+180)%360-180):.2f} deg ; dA {dA:.2f} dB {dB:.2f} ; elevA {eA:.2f} elevB {eB:.2f}")
r=tri(0,0,azA,40,0,azB); print("recovered",r[:2],"rangeA",r[2],"rangeB",r[3])
print("height from A at recovered range:", r[2]*math.tan(math.radians(eA)))
for dz in (-2,2):
    q=tri(0,0,azA+dz,40,0,azB); print(f"azA{dz:+d}deg ->",[round(x,2) for x in q[:2]],"shift",round(math.hypot(q[0]-tx,q[1]-ty),2),"km")
print("both az +2:",[round(x,2) for x in tri(0,0,azA+2,40,0,azB+2)[:2]], "shift", round(math.hypot(tri(0,0,azA+2,40,0,azB+2)[0]-tx,tri(0,0,azA+2,40,0,azB+2)[1]-ty),2))
print("height error from 2 deg elevation error:", dA*math.tan(math.radians(eA+2))-25)
print("== T10 hand-scale: angle = 2 atan(w/(2a)); arm length a=60 cm (ASSUMED, calibrate), widths w cm")
for w in (2,5,10,15,20,30):
    print(f"w={w} cm a=60: {2*math.degrees(math.atan(w/120)):.2f} deg ; a=70: {2*math.degrees(math.atan(w/140)):.2f} deg")
print("width for 10 deg at a=60:",2*60*math.tan(math.radians(5)),"cm ; for 1 deg:",2*60*math.tan(math.radians(0.5)))
print("== T11 decision-time check: flash-to-blast delay needs R km -> seconds = 2.94*R (c=0.34)")
for R in (10,30,60,100): print(R, round(R/0.34), "s")
