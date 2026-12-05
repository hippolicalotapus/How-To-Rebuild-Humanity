# C03 ch 5 arithmetic. Run: python3 ch05_calc.py   (all inputs ASSUMED planning values)
RHO=1.72e-8
loads=[(0,"oxygen concentrator (example)",300,24),(1,"LED lamps 3x5 W",15,5),(1,"radio",3,4),(1,"charging",30,1),
       (2,"well pump",750,1),(3,"refrigerator",1000,1),(3,"chest freezer",800,1),(4,"blower",250,10)]
cum=0
print("Table 1/2")
for t in range(5):
    cum+=sum(w*h for tt,n,w,h in loads if tt==t)
    print(" through tier",t,"%d Wh/day"%cum)
base=sum(w*h for tt,n,w,h in loads if 1<=tt<=4)
print(" tiers1-4 Wh/day",base)
print("Table 3 bank AC Wh (x0.5 DoD x0.85 inv)")
for n in (1,2,4,8):
    print(" ",n,"batt nominal",n*1200,"usable DC",n*600,"AC",n*510)
print("300 W on 4 batt: %.1f h"%(2040/300))
print("Table 4 autonomy days")
for a,b in ((1,1),(1,2),(1,3),(1,4)):
    d=sum(w*h for tt,n,w,h in loads if a<=tt<=b)
    print(" tiers %d..%d %d Wh/day: 4b %.2f d, 8b %.2f d"%(a,b,d,2040/d,4080/d))
print("Table 5 DoD")
for dod in (.3,.5,.8):
    ac=4*1200*dod*.85
    print(" ",dod,"%.0f Wh %.1f d"%(ac,ac/117))
print("Tables 6/7 generator")
HC=8.90
for eff in (.08,.15,.20):
    print(" eff",eff,"%.2f L/kWh"%(1/(HC*eff)))
need=base/1000
A=need/(HC*.08); out=need/.75; B=out/(HC*.20)
print(" need kWh %.3f; A %.1f L/day; B out %.2f kWh, run %.1f h at 1 kW, %.1f L/day; ratio %.2f"%(need,A,out,out,B,B/A))
print(" avg W continuous %.0f = %.0f%% of 1500"%(need*1000/24,need*1000/24/1500*100))
for d in (3,7,30): print(" days",d,"A %.0f B %.0f"%(d*A,d*B))
print("ice 40 W: %.1f kg/day; per kg %.4f kWh"%(40*86400/334000,334/3600))
print("hand power: 75 W 1 h x 0.4-0.6 = %.0f-%.0f Wh; phones at 15 Wh: %.1f-%.1f"%(75*.4,75*.6,75*.4/15,75*.6/15))
print("Table 8 voltage drop")
def drop(a,L,I): return I*RHO*2*L/(a*1e-6)
for a,L,I in ((2.5,5,10),(2.5,10,10),(4,10,10),(6,10,20)):
    v=drop(a,L,I); print(" %.1f mm2 %d m %d A: %.3f V %.1f%%"%(a,L,I,v,v/12*100))
print("Extra: fuse and generator sizing")
print(" 1000 W inverter DC current at 12 V, eff .85: %.0f A"%(1000/.85/12))
print(" 300 W inverter: %.0f A; 100 W: %.0f A"%(300/.85/12,100/.85/12))
run=750+100+30; print(" generator example run W (pump+fridge 150+lights/radio)",run)
for s in (3,): print(" pump surge x%d: %d W; sum with other running %d W"%(s,750*s,750*s+130))
print(" 4 batt AC Wh 2040; charge from 50%% back: need %.0f Wh DC /0.75 = %.0f Wh gen out"%(2400,2400/.75))
print(" gen 1 kW charger 70%% eff: %.1f h to put back 2400 Wh DC"%(2400/(1000*.7)))
print(" 4 batteries x 30 kg(assumed) = %d kg"%(4*30))
print(" fuel store 20 L can: 7 d B = %.0f L -> %.1f cans"%(7*B,7*B/20))
print("Worked example sec 16")
t12=867/1000; g=t12/.75; L=g/(HC*.20)
print(" tiers1-2 %.3f kWh/day, %.2f kWh/wk; gen out %.2f kWh/day; fuel %.2f L/day %.1f L/wk; run %.1f h/day at 1 kW"%(t12,t12*7,g,L,L*7,g/1.0))
