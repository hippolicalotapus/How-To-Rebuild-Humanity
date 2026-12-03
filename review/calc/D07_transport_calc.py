"""D07 Ch1 calculations: resistance, payload, braking, sled, wheelbarrow, grade gauge. Run from repo root; output review/calc/D07_transport_calc.out.txt"""
import math
g=9.81
def tilt(gr): return math.atan(gr/100.0)          # grade % -> angle
def kr(crr,gr):                                    # force per unit weight: Crr cos + sin
    t=tilt(gr); return crr*math.cos(t)+math.sin(t)
print("T1 draw force (N) for 1000 kg total mass = 9.81*1000*(Crr cos+sin)")
surf=[("iron wheel on iron rail (upper of mine-car range)",0.0065),("rolled gravel (car tyre value)",0.02),("unpaved road (car tyre value)",0.05),("medium-hard soil",0.08),("soft sand",0.30)]
grades=[0,2,5,10]
print("surface;Crr;"+";".join(f"{x}%" for x in grades))
for n,c in surf: print(f"{n};{c};"+";".join(f"{g*1000*kr(c,x):.0f}" for x in grades))
print("\nT2 payload per animal (kg) = F_s/(g*(Crr cos+sin)) - tare ; animal 500 kg, k=0.10, F_s=",round(0.10*500*g,1),"N ; tare 150 kg")
Fs=0.10*500*g; tare=150
print("surface;Crr;"+";".join(f"{x}%" for x in [0,1,2,5,10]))
for n,c in surf:
    row=[]
    for x in [0,1,2,5,10]:
        M=Fs/(g*kr(c,x)); row.append(f"{max(M-tare,0):.0f}")
    print(f"{n};{c};"+";".join(row))
print("k=0.12 check, Crr .05 level payload:",round(0.12*500*g/(g*0.05)-tare))
print("\nT3 axle friction increment mu*r/R, R=0.5 m")
for mu,lab in ((0.3,"dry metal on wood"),(0.03,"oiled steel on steel (proxy for greased)")):
    for r in (0.03,0.04,0.05): print(f"{lab};r={r};{mu*r/0.5:.4f}")
print("\nT4 self-running grade tan(theta)=Crr")
for c in (0.0065,0.02,0.05,0.08): print(f"Crr {c}: {c*100:.2f} %")
print("\nT5 braking force to hold steady speed downhill, 1000 kg total: F=m g (sin - Crr cos), Crr=0.05")
for x in (2,5,10,15): print(f"{x}%: {g*1000*(math.sin(tilt(x))-0.05*math.cos(tilt(x))):.0f} N")
print("\nT6 locked-wheel stop distance d=v^2/(2a), a=g(mu cos - sin); '-' = cannot stop")
for v in (4,8):
    vm=v/3.6
    print(f"v={v} km/h = {vm:.3f} m/s")
    for mu,lab in ((0.65,"dry earth"),(0.40,"wet earth (low end)"),(0.15,"hard snow"),(0.07,"ice")):
        row=[]
        for x in (0,5,10,15):
            t=tilt(x); a=g*(mu*math.cos(t)-math.sin(t))
            row.append("-" if a<=0 else f"{vm*vm/(2*a):.2f}")
        print(f"{lab};mu={mu};"+";".join(row)," (grades 0,5,10,15 %) metres")
print("\nT7 sled pull (N), 1000 kg, level, F=mu m g")
for mu,lab in ((0.02,"steel on ice"),(0.10,"waxed wood on wet snow"),(0.30,"wood on wood")): print(f"{lab};{mu};{mu*1000*g:.0f}")
print("wheeled ref Crr .05:",round(0.05*1000*g),"  stage coach soft snow worst 0.073:",round(0.073*1000*g))
print("\nT8 wheelbarrow: hand force = W a/b ; W=100 kg, a=0.4, b=1.2")
W=100*g; print("hand N",round(W*0.4/1.2,1),"kgf",round(100*0.4/1.2,1),"wheel N",round(W-W*0.4/1.2,1))
print("\nT9 grade gauge: lift h under 2.000 m straightedge -> grade %=100*h/L (small-angle; exact tan form)")
for h in (0.05,0.10,0.20): 
    print(f"h={h} m: simple {100*h/2:.2f}%  exact(sin form) {100*math.tan(math.asin(h/2)):.2f}%")
print("\nT10 day range & tonne-km, 24 km/day (pony test, A02 8.1), payload from T2")
for n,c,x in (("Crr .05 level",.05,0),("Crr .05 5%",.05,5),("rail .0065 level",.0065,0)):
    p=max(Fs/(g*kr(c,x))-tare,0); print(f"{n}: payload {p:.0f} kg -> {p*24/1000:.2f} t-km/day")
print("\nT11 field Crr from test: Crr=F/(m g) ; example pull 245 N, total 1000 kg:",round(245/(1000*g),4))
# hand checks
assert abs(Fs-490.5)<0.1
assert abs(0.05*9.81*1000-490.5)<0.1
