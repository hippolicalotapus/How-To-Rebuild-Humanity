import math
print("== A. Apprentice cost model (from v08-c03 s9.6; re-run)")
days=270; rate=1.5; board=130
rows=[(1,0.2,0.3),(2,0.5,0.2),(3,0.8,0.1),(4,1.0,0.05)]
cum=0
for y,out,teach in rows:
    net=out-teach; d=net*days*rate; yr=d-board; cum+=yr
    print(f"year {y}: net {net:+.2f} skilled-day-eq/day -> {d:+.0f} Days; after board {board}: {yr:+.0f}; cumulative {cum:+.0f}")
print("== B. Time for a trainee to reach 1.25 x master unit time (unit learning curve, invented data)")
a=100.0; master=20.0
for r in (0.80,0.85,0.90):
    b=math.log(r)/math.log(2); target=1.25*master
    X=(target/a)**(1/b); tot=a*X**(1+b)/(1+b)  # integral approx of unit curve
    print(f"rate {r}: b={b:.4f}; unit number {X:.0f} reaches {target:.0f} h; approx cumulative hours {tot:.0f}")
print("== C. Chance a critical skill is lost: k holders, annual loss prob q each (assumed), independent")
for q in (0.02,0.05):
    for k in (1,2,3):
        p1=q**k; p10=1-(1-p1)**10
        print(f"q={q} k={k}: per year {p1:.5f}; over 10 years {p10:.4f}")
print("== D. Coverage: 12 critical skills, 20 people; each person holds 2 -> holders per skill avg",20*2/12)
print("== E. Instructor ratio and lost output (invented): 1 master, n apprentices, teaching share 0.3,0.2,0.1")
for n in (1,2,3):
    print(n,"apprentices, year 1 teaching load",round(0.3*n,2),"of master's day (limit 1.0)")
print("== F. Standard-time check: job of 8 steps, per-step demo 2 min, tryout 3 repeats of 15 min -> session length", 8*2+3*15,"min")
