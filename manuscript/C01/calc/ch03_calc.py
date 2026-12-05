"""C01 ch 3 arithmetic. Run: python3 manuscript/C01/calc/ch03_calc.py
Model (planning value, UNVERIFIED at primary level): rate R(t) = R1 * t**-1.2, t in hours since the burst.
Dose outside from t1 to t2 = R1 * 5 * (t1**-0.2 - t2**-0.2). Inside dose = outside / PF.
Every table printed in chapter 3 comes from this script. No dose budget is assumed anywhere."""
from math import log, sqrt
K = 1.2
def rel(t, k=K): return t**-k
def cum(t1, t2, k=K):   # R1-hours
    if abs(k-1)<1e-9: return log(t2/t1)
    return (t1**(1-k) - t2**(1-k))/(k-1)
print("7**1.2 =", round(7**K, 3), " 49**-1.2 =", round(49**-K, 5))

print("\n== Table A: rate relative to hour 1, and the seven-ten ladder (rule says 1, .1, .01, .001)")
for t in (1,2,3,4,6,7,10,12,18,24,36,48,49,72,96,168,336,343,720):
    print(f"t={t:4d} h ({t/24:5.2f} d) exact {rel(t):.5f} = 1/{1/rel(t):7.1f}   ladder-rule {10**(-(log(t)/log(7))):.5f}")
print("ladder vs exact, ratio at 7,49,343:", [round(10**(-(log(t)/log(7)))/rel(t),3) for t in (7,49,343)])

print("\n== Table B: outside dose per unit R1 (R1-hours) entering t1, leaving t2")
pairs=[(1,48),(6,48),(12,48),(24,48),(24,72),(24,168),(48,72),(48,168),(48,336),(72,168),(168,336),(336,720),(1,336),(1,720)]
for a,b in pairs: print(f"{a:4d}-{b:4d} h: {cum(a,b):.4f}")
tot=cum(1,336)
print("share of 1-336 h outside dose before 6,12,24,48,72,168 h:",[round(cum(1,t)/tot,3) for t in (6,12,24,48,72,168)])
print("limit 1 h to infinity:",5.0)

print("\n== Cost of a 10-minute outside trip, in minutes at the 1-hour rate, and relative to same trip at 24 h")
for t in (6,12,24,36,48,72,96,168,336):
    print(f"t={t:4d}: {rel(t)*10:.3f} min-at-R1 ; x{rel(t)/rel(24):.2f} of 24-h trip")
print("waiting factor to halve a trip cost: t2/t1 =", round(2**(1/K),3))
print("waiting factor for tenfold cheaper:", round(10**(1/K),3))

print("\n== Table C: exit time t = (R1/Rlim)**(1/1.2); ratio = R1/Rlim")
for ratio in (3,10,30,100,300,1000,3000,10000):
    t=ratio**(1/K); print(f"ratio {ratio:6d}: t={t:7.1f} h = {t/24:6.2f} d")

print("\n== Worked example: meter reads 3.0 R/h outside at 5 h after the flash")
R=3.0; t0=5
R1=R*t0**K
print("R1 =",round(R1,2),"R/h =",round(R1*0.01,4),"Gy/h (1 R ~ 0.01 Gy, ch1 convention)")
for t in (6,8,12,24,48,72,168,336):
    print(f" t={t:4d}: expected outside {R1*rel(t):.4f} R/h = {R1*rel(t)*0.01*1000:.3f} mGy/h")
print("Check readings: second reading at 11 h expected", round(R1*rel(11),3),"R/h")
print("outside dose (R, then Gy) leaving shelter at 48h after being out from 5h:",round(R1*cum(5,48),2), round(R1*cum(5,48)*0.01,3))
for pf in (10,40,100,200):
    d=R1*cum(5,336)/pf
    print(f" PF {pf:4d}: shelter dose 5-336 h = {d:.3f} R = {d*0.01:.4f} Gy ; 5-48 h {R1*cum(5,48)/pf*0.01:.4f} Gy")
for Rl in (1.0,0.1,0.01):
    t=(R1/Rl)**(1/K); print(f" outside rate falls to {Rl} R/h at t={t:.1f} h = {t/24:.2f} d")
print("turn-back 10 R/h reached at t=",round((R1/10)**(1/K),1),"h ; 1 R/h at",round((R1/1)**(1/K),1),"h")
print("\nTrips (outside, no cover PF=1): 15 min water trip")
for t in (30,48,72,96,168):
    print(f"  at {t:3d} h: rate {R1*rel(t):.4f} R/h ; 15 min = {R1*rel(t)*0.25:.4f} R = {R1*rel(t)*0.25*10:.3f} mGy")
print("  cost of 15-min trip at 30 h vs 96 h:", round(rel(30)/rel(96),2),"x")
print("  total of daily 15-min trips on days 3,4,5,6,7 (t=72,96,120,144,168):",round(sum(R1*rel(t)*0.25 for t in (72,96,120,144,168)),4),"R")
print("  two people sharing 6 trips: each 3; total same:", round(R1*rel(72)*0.25*6,4),"R")
# ledger sum example
trips=[(30,0.25),(54,0.25),(78,0.17),(102,0.17),(126,0.17),(150,0.17)]
print("ledger example (hour, hours-out):",[(t,h,round(R1*rel(t)*h,4)) for t,h in trips],"sum",round(sum(R1*rel(t)*h for t,h in trips),4),"R")
# wash/travel: shelter dose plus trips
print("\n== Rate of change check: two readings and implied exponent")
def n(Ra,ta,Rb,tb): return log(Ra/Rb)/log(tb/ta)
print(" 3.0 R/h at 5 h, 1.2 at 11 h: n =",round(n(3.0,5,1.2,11),3),"; 1.6 at 11 h: n =",round(n(3.0,5,1.6,11),3))
print(" same with each reading +-15%: sigma_n =",round(sqrt(2)*0.15/log(11/5),2))
print(" readings 24 h apart (24 h, 48 h) factor-2 span: sigma_n =",round(sqrt(2)*0.15/log(2),2))
print(" span factor 10 in time: sigma_n =",round(sqrt(2)*0.15/log(10),3))

print("\n== Sensitivity to exponent (illustration only, not a sourced range): rate at 48 h and 336 h relative to hour 1")
for k in (1.0,1.2,1.4):
    print(f" k={k}: 48 h 1/{1/rel(48,k):.0f}  336 h 1/{1/rel(336,k):.0f}  dose 24-336 h {cum(24,336,k):.3f} R1-h")
print("\n== Error in the clock: believing t=48 when true t=24, and t=72 when true 48")
print(" rate ratio true/believed:", round(rel(24)/rel(48),2), round(rel(48)/rel(72),2))
print(" if the clock is off by 6 h at hour 24 (true 18): ratio", round(rel(18)/rel(24),2), "; at hour 72 (true 66):", round(rel(66)/rel(72),2))
print("\n== Dose per work period at a chosen outside rate (arithmetic only)")
for rate in (0.01,0.1,1.0):
    print(f" {rate} R/h: 1 h {rate} R, 8 h {rate*8} R = {rate*8*0.01:.4f} Gy")
print("\n== units: 10 R/h =",10*0.01,"Gy/h ; 0.01 R/h =",0.01*0.01,"Gy/h ; 25 rem =",25*0.01,"Gy; 5 rem =",5*0.01,"Gy; 100 rad =",1.0,"Gy")
print(" room: 0.01 Gy/h for 24 h =",0.01*24,"Gy")

print("\n== Look outside, 2 minutes, R1 = 17.17 R/h (ch 5 example)")
for t in (6,24,48,168): print(f" hour {t}: {17.17*rel(t)*2/60:.4f} R")
