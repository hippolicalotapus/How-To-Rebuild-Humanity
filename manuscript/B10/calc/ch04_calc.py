"""B10 ch 4 arithmetic. Run: python3 ch04_calc.py > ch04_calc.out.txt
Constants from memory or D2; all unverified unless chapter says so."""
import math
rf, rs = 1.000, 1.025
print("1. Ghyben-Herzberg: z = rf/(rs-rf)*h =", rf/(rs-rf), "* h")
for h in (0.1,0.2,0.3,0.4,0.5,1.0,2.0):
    print(f"   h={h} m -> z={40*h:.1f} m below sea level; thickness incl. h {40*h+h:.1f} m")
for r in (1.020,1.025,1.030):
    print(f"   sea density {r}: factor {1/((r-1.0)):.1f}")
print("2. Upconing up to 40 s")
for s in (0.02,0.05,0.10,0.20):
    print(f"   drawdown {s} m -> interface rise up to {40*s:.1f} m")
h=0.4; z=40*h
print(f"   h=0.4: z={z} m; 1/4 z={z/4}, 1/3 z={z/3:.2f}; after 0.05 drawdown {z-40*0.05} m left; depth of freshwater if a 3 m well bottom (relative to table) etc")
print("   thin real lens: if real thickness is 1/3 of 40h: ", round(z/3,1), "m")
print("3. Blending f=(T-Cf)/(Csea-Cf), Csea=35000")
for T in (600,1000,1200):
    print("   T",T, [round((T-cf)/(35000-cf)*100,2) for cf in (0,100,300)])
print("   chloride 250/19350 =", round(250/19350*100,2), "% sea water")
print("   bucket 20 L at 2.58%:", round(20*0.0258,2), "L; 10 L at 1.29%:", round(10*0.0129*1000), "mL")
print("   salt of sea water 35 g/kg; 35 g in 965 g water ->", round(35/1000*100,1), "%;  per litre at density 1.025 ~", 35*1.025, "g")
print("   standard for taste: 1 % sea water = 0.35 g per 100 mL... 10 g sea-salt-ish per L of 'brackish 1%': ", 0.01*35, "g/L")
print("4. Float rise sea vs fresh at 200 mm draft: ", round(200*(1-1.000/1.025),2), "mm")
print("5. Still: sun upper limit L/m2/day = kWh*3.6/2.4")
for k in (3,5,7):
    up=k*3.6/2.4
    print(f"   {k} kWh: upper {up:.2f}; 30% {up*.3:.2f}; 40% {up*.4:.2f}; 20% {up*.2:.2f}")
for need in (12,20):
    print("   need",need,"L/day; area at 1.5,2.0,3.0 L/m2:", [round(need/y,1) for y in (1.5,2.0,3.0)])
heat=4.18*75; tot=heat+2257
print(f"   fuel: heat {heat:.1f} kJ + 2257 = {tot:.0f} kJ = {tot/1000:.2f} MJ/L")
for eff in (0.5,0.3,0.2):
    kg=tot/1000/(14.3*eff)
    print(f"   wood 14.3 MJ/kg eff {eff}: {kg:.2f} kg/L; 12 L: {12*kg:.1f} kg; 20 L: {20*kg:.1f} kg")
print("6. Rain: L = mm*m2*0.8")
for mm,a in ((1000,50),(600,50),(1500,30),(300,50),(2500,30)):
    L=mm*a*.8
    print(f"   {mm} mm, {a} m2: {L:.0f} L/yr, {L/365:.0f} L/day, people at 5 L: {L/365/5:.1f}, at 3 L: {L/365/3:.1f}")
print("   10 mm on 20 m2:", 10*20*.8, "L")
print("   Storage 90 days, 4 persons x 5 L:", 90*4*5, "L; cylinder d=1.5 m depth", round(1800/1000/(math.pi*0.75**2),2),"m")
for L in (1800,3600,5400):
    print(f"   {L} L = {L/1000} m3; cylinder d 1.5 m depth {L/1000/(math.pi*0.75**2):.2f} m; d 2 m depth {L/1000/(math.pi*1.0**2):.2f} m")
print("   first flush 1 mm on roof 40 m2 =", 40*1, "L (1 L per m2 per mm, no runoff factor)")
print("7. Well: how fast can you draw? ration 5 L x 20 people =", 100, "L/day;")
print("   recharge check: lens catchment area A m2, rain R mm, recharge fraction 0.3 [assumed]: islet 200 m x 100 m = 20000 m2, 1000 mm -> ", 20000*1000*0.3/1000, "m3/yr =", round(20000*1000*0.3/365), "L/day")
for frac in (0.1,0.2,0.3):
    print(f"   safe draw at {int(frac*100)}% of recharge (planning), 1000 mm, 20000 m2:", round(20000*1.0*frac*1000/365), "L/day")
print("8. Dehydration and rationing: days remaining = litres/(people*L)")
print("   tank 600 L, 10 people, 3 L:", 600/(10*3), "days; at 2 L:", 600/(10*2))
print("9. Kettle of seep: time to fill a scoop well 1 m across, 0.5 m deep under table: volume L", round(math.pi*0.5**2*500))
print("10. Recharge example with edge strip removed")
L,W,edge=200,100,30
A=(L-2*edge)*(W-2*edge)
for rf_ in (0.1,0.2,0.3):
    rech=A*1.0*rf_*1000/365
    print(f"   inner area {A} m2, recharge {int(rf_*100)}% of 1000 mm: {rech:.0f} L/day; one third of it {rech/3:.0f} L/day = {rech/3/5:.0f} people at 5 L")
