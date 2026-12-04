"""A10 Ch2 supplement D: re-run of Vol10 Ch2 s14 (water, wells, pumps, irrigation) and s11 formulas. Pure stdlib."""
import math
g=9.81; rho=1000.0
print("== 1. Hand pump (s14.4): rod load = bore area x depth x 0.1 kg per cm2 per m ==")
rows=[(63,8,8,15),(50,10,15,9),(40,20,25,6),(38,25,30,5)]  # bore mm, depth lo, depth hi, Vol10 flow L/min
for b,lo,hi,fl in rows:
    A=math.pi*(b/20)**2  # cm2
    per_stroke=A*20/1000 # L, 200 mm stroke
    ideal=per_stroke*30
    print(f"bore {b} mm area {A:.2f} cm2; load {A*lo*0.1:.1f}-{A*hi*0.1:.1f} kg (+10-20% rod/friction: {A*lo*0.1*1.1:.1f}-{A*hi*0.1*1.2:.1f}); "
          f"swept {per_stroke:.3f} L/stroke, ideal {ideal:.1f} L/min, Vol10 {fl} -> implied vol. efficiency {100*fl/ideal:.0f} %")
    for d in (lo,hi):
        P=rho*g*(fl/60000)*d
        print(f"   hydraulic power at {d} m, {fl} L/min: {P:.1f} W")
print("== 2. Hydraulic ram (s14.5) ==")
Qs,fall,lift=30,2,10
print("delivered = supply*fall/lift*0.6 =",Qs*fall/lift*0.6,"L/min")
for lift in (4,6,10,15,20):
    print(f"  fall 2 m lift {lift} m (ratio {lift/2:.1f}): {Qs*2/lift*0.6:.2f} L/min = {Qs*2/lift*0.6*1440:.0f} L/day; waste flow {Qs-Qs*2/lift*0.6:.1f}")
print("  energy check: delivered power vs input power at eta 0.6: out = Qd*rho*g*lift ; in = Qs*rho*g*fall")
for lift in (4,10):
    Qd=Qs*2/lift*0.6
    print(f"  lift {lift}: out/in = {(Qd*lift)/(Qs*2):.2f} (uses whole supply as drive flow)")
print("  drive pipe 5-10 x fall: fall 1 m ->",5*1,"-",10*1,"m (min 3 m); fall 2 m ->",10,"-",20,"m")
print("== 3. Ditch (s14.7): Manning V=(1/n) R^(2/3) S^(1/2) ==")
def ditch(b,y,z,S,n):
    A=b*y+z*y*y; P=b+2*y*math.sqrt(1+z*z); R=A/P; V=R**(2/3)*S**0.5/n
    return A,V,V*A*1000
for z,lab in ((0,"rectangular"),(1,"side slope 1:1")):
    for n in (0.020,0.025,0.030):
        for S in (0.001,0.002,0.003):
            A,V,Q=ditch(0.3,0.15,z,S,n)
            print(f" {lab} b0.3 y0.15 n{n} S{S*100:.1f}%: A {A:.4f} m2 V {V:.2f} m/s Q {Q:.1f} L/s")
print("  Vol10 '25 L/s' needs V =",round(0.025/ (0.3*0.15),3),"m/s rectangular or",round(0.025/(0.3*0.15+0.15**2),3),"m/s at 1:1 slopes")
print("== 4. Irrigation arithmetic (s11, s14.7) ==")
print("1 L/s =",1*86.4,"m3/day; on 1 ha =",86.4/10000*1000,"mm/day")
need_wk=25.0; print("garden 25 L/m2/wk =",need_wk/7,"mm/day (L/m2/day)")
for eff in (1.0,0.6,0.5):
    print(f" 1 L/s, 24 h, efficiency {eff}: area {86.4*1000*eff/(need_wk/7):.0f} m2 = {86.4*1000*eff/(need_wk/7)/1e4:.2f} ha")
for q in (0.1,0.3,0.5,1.0):
    for hrs in (8,12):
        vol=q*3600*hrs  # L/day
        print(f"  {q} L/s for {hrs} h/day on 7 days: {vol*7:.0f} L/wk -> {vol*7/need_wk:.0f} m2 at 100 %, {vol*7*0.6/need_wk:.0f} m2 at 60 %")
print(" border strip 15 m wide x 150 m, 1-2 L/s per m width:", 15*1,"-",15*2,"L/s; time to give 50 mm (=50 L/m2) over 2250 m2:", 
      [round(50*2250/(15*r)/3600,2) for r in (1,2)],"h")
print("== 5. Roof water (s11, s14.3): L = A x mm x 0.8 ==")
print("100 m2 roof, 1 mm rain:",100*1*0.8,"L")
for p in (250,350,450,500):
    print(f"  annual {p} mm liquid on 100 m2 roof: {100*p*0.8:.0f} L/yr = {100*p*0.8/365:.0f} L/day average")
print("  annual precip needed for 100 L/day per 100 m2:", 100*365/(100*0.8),"mm")
print(" tank for dry spell: 80 people x 15 L/day x days; 4 people x 15 L/day x 90 days =",4*15*90,"L")
print("== 6. Suction limit (s14.3) ==")
def p_kpa(h): return 101.325*(1-2.25577e-5*h)**5.25588
def pv_kpa(Tc): return 0.61121*math.exp((18.678-Tc/234.5)*(Tc/(257.14+Tc)))
for h in (0,670,1000,1500,2000,3000):
    p=p_kpa(h); print(f" elevation {h} m: pressure {p:.1f} kPa, ideal suction lift {p*1000/(rho*g):.2f} m; with 15 C water (Pv {pv_kpa(15):.2f} kPa) {(p-pv_kpa(15))*1000/(rho*g):.2f} m; 5 C {(p-pv_kpa(5))*1000/(rho*g):.2f} m")
print("== 7. Boiling point rule 100 - h/300 vs pressure model (Magnus-type inverse) ==")
def tb(p):
    lo,hi=50,110
    for _ in range(60):
        mid=(lo+hi)/2
        if pv_kpa(mid)<p: lo=mid
        else: hi=mid
    return lo
for h in (0,670,1000,2000,3000):
    print(f" {h} m: rule {100-h/300:.1f} C, model {tb(p_kpa(h)):.1f} C")
print("== 8. Wind-pump tank, hot-water tank (s14.2-14.3) ==")
print(" 490 L/day x 5-7 d =",490*5/1000,"-",490*7/1000,"m3")
print(" mill pumping 2-6 m3/day vs household 15 L x 4 =",60,"L/day")
print("== 9. Water for N people at 15 L/day (cross-check R10-05) ==")
for n in (4,20,80): print(f" {n}: {n*15} L/day; 7 days {n*15*7/1000:.2f} m3")
print("== 3b. Worked ditch example 0.4 m bottom, 0.2 m deep, 1:1, S 0.2 %, n 0.025 ==")
A,V,Q=ditch(0.4,0.2,1,0.002,0.025); print(f"A {A:.3f} V {V:.2f} m/s Q {Q:.1f} L/s")
print("== 6b. Rod-load depth limit at 35 kg with 20 % allowance ==")
for d in (63,50,40,38):
    a=math.pi*(d/20)**2; print(f" {d} mm: {35/(a*0.12):.1f} m; vs Vol10 band top: {dict([(63,8),(50,15),(40,25),(38,30)])[d]} m")
print("== 6c. Suction lift with 60 C water at 670 m ==")
print(f" Pv(60 C) {pv_kpa(60):.1f} kPa; ideal lift {(p_kpa(670)-pv_kpa(60))*1000/(rho*g):.2f} m")
print("== 5b. Garden example: 6 L/min 2 h/day x 7 days ==")
L=6*120*7; print(f" {L} L/wk -> {L/25:.0f} m2 at 100 %, {L*0.6/25:.0f} m2 at 60 %")
print("== 6d. Pump example 40 mm at 18 m ==")
a=math.pi*2**2; print(f" load {a*18*0.1:.1f} kg, +20 % {a*18*0.12:.1f} kg; 6 L/min power {rho*g*(6/60000)*18:.1f} W")
