"""A08 Ch1B: roles, safeguards against capture, recall, emergency-power sunsets, federation voting power.
Exact Fractions/integers where possible; seeded Monte Carlo only as cross-checks.
Run: python3 review/calc/A08_roles_safeguards_calc.py
Every rate, hour, duration and probability of dishonesty/absence is an ASSUMPTION (printed).
"""
from fractions import Fraction as Fr
from math import comb, ceil, floor, sqrt
from itertools import combinations, product
import random

def cdiv(a, b):           # exact ceiling of a/b for ints
    return -((-a) // b)
def ceil_frac(fr, n):
    return cdiv(fr.numerator * n, fr.denominator)
fails = []
def check(name, cond):
    if not cond: fails.append(name)
    print(("ok   " if cond else "FAIL ") + name)

print("== S1. Recall: signatures needed (round up) ==")
print("N, 15%, 20%, 25% of voting members")
for N in (20, 30, 60, 100, 150):
    print(N, *[ceil_frac(Fr(p, 100), N) for p in (15, 20, 25)])
check("20% of 150 = 30", ceil_frac(Fr(20,100),150) == 30)
check("20% of 30 = 6", ceil_frac(Fr(20,100),30) == 6)
check("15% of 60 = 9", ceil_frac(Fr(15,100),60) == 9)
check("25% of 20 = 5", ceil_frac(Fr(25,100),20) == 5)

print("\n-- S1b. Smallest faction share that forces a removal when it all attends and others attend at rate a --")
print("rule 2/3 of votes cast: yes >= 2*no  ->  f >= 2a/(1+2a);  simple majority: f >= a/(1+a)")
for a in (Fr(1), Fr(3,4), Fr(1,2), Fr(1,4)):
    f23 = 2*a/(1+2*a); f12 = a/(1+a)
    print(f"others' turnout {float(a):.2f}: 2/3-of-cast needs faction >= {float(f23):.3f} ({float(f23)*100:.1f}% of voters); majority needs >= {float(f12):.3f}")
check("turnout 1: 2/3 of cast needs 2/3", 2*Fr(1)/(1+2*Fr(1)) == Fr(2,3))
check("turnout 1/4: faction 1/3", 2*Fr(1,4)/(1+2*Fr(1,4)) == Fr(1,3))
# brute-force check, N=60
def min_faction(N, a_num, a_den, two_thirds=True):
    for F in range(0, N+1):
        yes = F; no = ((N-F)*a_num)//a_den      # others attending, floor
        tot = yes+no
        if tot == 0: continue
        need = ceil_frac(Fr(2,3), tot) if two_thirds else tot//2+1
        if yes >= need and no < yes: return F
    return None
for (a_n, a_d) in ((1,1),(1,2),(1,4)):
    F = min_faction(60, a_n, a_d)
    print(f"N=60 others turnout {a_n}/{a_d}: smallest faction (brute force) {F} = {F/60:.3f}")
check("brute N=60 turnout 1 -> 40", min_faction(60,1,1) == 40)
check("brute N=60 turnout 1/2 -> 30 (formula 0.5 x 60)", min_faction(60,1,2) == 30)
check("brute N=60 turnout 1/4 -> 20", min_faction(60,1,4) == 20)

print("\n-- S1c. Floor on eligible: removal needs yes >= max(2/3 of cast, 40% of ALL eligible) --")
for N in (30, 60, 150):
    fl = ceil_frac(Fr(2,5), N); print(f"N={N}: 40% floor = {fl} yes votes")
check("40% of 150 = 60", ceil_frac(Fr(2,5),150) == 60)
print("Worked: N=150, 109 voting; 2/3 of cast = 73; floor 60 -> 73 governs. With 70 voting: 2/3 = 47 but floor 60 governs.")
check("2/3 of 70 = 47", ceil_frac(Fr(2,3),70) == 47)

print("\n-- S1d. Person-hours of one recall (ASSUMED 45 min hearing + 1 min per ballot per person present) --")
for N, pres in ((30,24),(60,45),(150,109)):
    ph = pres*(45+1)/60
    print(f"N={N} present={pres}: {ph:.1f} person-hours = {ph/8:.1f} person-days of 8 h")
check("109 x 46 min = 83.6 h", abs(109*46/60 - 83.57) < 0.01)
print("Cooldown: one recall vote per office per 6 months -> at most 2 a year -> ", 2*109*46/60, "person-hours/yr at N=150")

print("\n== S2. Two keys: capture and availability ==")
print("-- S2a. Both of a random pair corrupt (ASSUMED independent). Pool P, c corrupt members: C(c,2)/C(P,2) --")
for P in (6, 10, 12, 20):
    row = []
    for c in (1, 2, 3):
        row.append(float(Fr(comb(c,2), comb(P,2))))
    print(f"pool {P}: c=1 {row[0]:.4f}  c=2 {row[1]:.4f}  c=3 {row[2]:.4f}")
check("pool 12 c=3: 3/66", Fr(comb(3,2),comb(12,2)) == Fr(3,66))
print("-- S2b. Independent dishonesty q each: one pair q^2; chance at least one corrupt pair in m openings-rotations --")
for q in (Fr(1,50), Fr(1,20), Fr(1,10), Fr(1,5)):
    row = []
    for m in (12, 36, 60):
        row.append(float(1 - (1 - q*q)**m))
    print(f"q={float(q):.2f} q^2={float(q*q):.4f}: 12 pairings {row[0]:.3f}, 36 {row[1]:.3f}, 60 {row[2]:.3f}")
check("q=0.1,m=12 -> 0.1136", abs((1-(1-Fr(1,100))**12) - Fr(1136,10000)) < Fr(1,2000))
print("-- S2c. Single keeper corrupt chance over m terms: 1-(1-q)^m (compare) --")
for q in (Fr(1,20), Fr(1,10)):
    print(f"q={float(q):.2f}: 12 terms {float(1-(1-q)**12):.3f}")
print("-- S2d. Availability: each key-holder absent with prob u at an opening --")
for u in (Fr(1,20), Fr(1,10), Fr(1,5)):
    nobk = (1-u)**2; bk = (1-u*u)**2
    print(f"u={float(u):.2f}: both present, no alternates {float(nobk):.4f}; with an alternate for each key {float(bk):.4f}; with alternates 2 openings/week for a year: failures {104*(1-float(bk)):.2f} vs {104*(1-float(nobk)):.2f}")
check("u=0.1 availability 0.81", (1-Fr(1,10))**2 == Fr(81,100))
print("-- S2e. Monte Carlo cross-check of S2b (seed 8) --")
rng = random.Random(8)
for q, m in ((0.1, 12), (0.2, 12)):
    n = 200000; hit = 0
    for _ in range(n):
        if any(rng.random() < q and rng.random() < q for _ in range(m)): hit += 1
    ex = 1-(1-q*q)**m
    print(f"q={q} m={m}: exact {ex:.4f} sim {hit/n:.4f}")
    check(f"MC S2b q={q}", abs(hit/n - ex) < 0.004)

print("\n== S3. Roles and rotation ==")
roles = [("facilitator",2),("clerk",3),("store steward",4),("counter/auditor",1),("health lead",6),("watch captain",4),("mediators (pool)",2),("envoy",1),("teacher/keeper",5)]
tot_h = sum(h for _,h in roles)
print("ASSUMED hours/week per office:", roles, "total", tot_h)
check("roles total 28 h", tot_h == 28)
print("Group n; adults = 0.6 n (ASSUMED); holders+backups = 18 slots; offices per adult; office hours per adult per week; share of 48 h week")
for n in (10, 15, 20, 30, 50, 100, 150):
    ad = int(round(0.6*n))
    slots = 18
    hrs = tot_h/ad
    print(f"n={n:4d} adults={ad:3d} slots/adult={slots/ad:4.2f} hrs/adult/wk={hrs:5.2f} share={hrs/48*100:5.2f}%")
print("Minimum adults so no one holds two of the 18 holder/backup slots: 18; at 0.6 n that is n >= 30.")
print("-- S3b. Rotation by lot: k offices drawn from n eligible each year, with replacement (everyone stays eligible) --")
for n, k in ((18,3),(18,6),(30,6),(60,6),(120,9)):
    q10 = (1 - Fr(k, n))**10
    print(f"n={n} k={k}: P(a given person never drawn in 10 yrs) {float(q10):.3f}; expected share ever drawn in 10 yrs {1-float(q10):.3f}; no-repeat cycle length {cdiv(n,k)} years")
check("n=30,k=6,10y never = (4/5)^10", (1-Fr(6,30))**10 == Fr(4,5)**10)
print("-- S3c. No two of stores, watch, record in one household: P(three random distinct adults all in different households) --")
print("Equal households of size h, N adults: (N-h)(N-2h)/((N-1)(N-2))")
def p_diff(N, h): return Fr((N-h)*(N-2*h), (N-1)*(N-2))
for N, h in ((18,3),(30,3),(30,5),(60,5),(150,5),(150,10)):
    p = p_diff(N, h); print(f"N={N} h={h}: all different {float(p):.3f}; some two share {float(1-p):.3f}; expected draws until clean {float(1/p):.2f}")
# brute-force check of formula for N=12,h=3 and 15,h=5
for N, h in ((12,3),(15,5),(20,4)):
    people = list(range(N)); hh = lambda x: x//h
    good = tot = 0
    for t in combinations(people, 3):
        tot += 1
        if len({hh(x) for x in t}) == 3: good += 1
    check(f"formula N={N} h={h}", Fr(good, tot) == p_diff(N, h))
print("-- S3d. Top-two proposers share of 20 decisions if proposers were uniform among n members (MC seed 8, 20000 runs) --")
rng = random.Random(8)
for n in (12, 30, 60):
    sh = []
    for _ in range(20000):
        cnt = {}
        for _ in range(20):
            x = rng.randrange(n); cnt[x] = cnt.get(x,0)+1
        v = sorted(cnt.values(), reverse=True)
        sh.append((v[0]+(v[1] if len(v)>1 else 0))/20)
    sh.sort()
    print(f"n={n}: mean top-2 share {sum(sh)/len(sh):.3f}; 95th percentile {sh[int(0.95*len(sh))]:.2f}; P(>=0.5) {sum(1 for s in sh if s>=0.5)/len(sh):.4f}")

print("\n== S4. Emergency powers with an automatic end ==")
print("-- S4a. Weekly renewals over an emergency of D days; renewals needed = ceil(D/7)-1 --")
for D in (7, 14, 30, 60, 90, 182):
    print(f"D={D}: renewal votes {cdiv(D,7)-1}")
check("90 days -> 12 renewals", cdiv(90,7)-1 == 12)
print("-- S4b. Chance the power survives r renewals if each vote passes with prob p (independent) = p^r --")
for p in (0.5, 0.6, 0.7, 0.8, 0.9):
    print(f"p={p}: 4 renewals {p**4:.3f}; 12 renewals {p**12:.4f}; mean days = 7/(1-p) = {7/(1-p):.1f}")
print("-- S4c. Meeting person-hours for renewals (ASSUMED 30 min per renewal meeting, N present 80% of N) --")
print("Escalating schedule (proposal): 7 d first; renewals 1 and 2 by simple majority of those present (7 d each, to day 21); then every further renewal needs the tier-3 threshold of ALL eligible and lasts at most 14 d.")
sched = [7,7,7]; day = 21
while day < 90:
    sched.append(14); day += 14
print("days of each period:", sched, "total", sum(sched), "votes in 90 d:", len(sched)-1)
check("escalating schedule needs fewer votes than weekly", len(sched)-1 < 12)
simple = 2; tier3 = len(sched)-1-simple
for N in (30, 60, 150):
    pres = round(0.8*N)
    wk = 12*pres*0.5
    esc = pres*(simple*0.5 + tier3*1.0)      # ASSUMED 30 min simple vote, 60 min tier-3 review
    print(f"N={N}: weekly simple renewals {wk:.0f} person-hours; escalating {esc:.0f} person-hours ({simple} simple + {tier3} tier-3 votes) -- about equal: the rule buys a higher bar, not saved time")
    check(f"hours N={N} equal", abs(wk-esc) < 1e-9)
for N in (30, 60, 150):
    pres = round(0.8*N)
    t3 = ceil_frac(Fr(2,3), N)
    print(f"N={N}: tier-3 (2/3 of ALL eligible) = {t3} yes votes; of {pres} present that is {t3/pres:.0%}")
print("Roman six months = 182 days = 26 weekly periods; i.e. a rule of 7 days with renewals needs 25 renewal votes to last that long.")
check("182/7 = 26", 182//7 == 26)

print("\n== S5. Federation voting power (Banzhaf, exact enumeration) ==")
def banzhaf(weights, quota):
    n = len(weights); swings = [0]*n
    for mask in range(1 << n):
        s = sum(w for i, w in enumerate(weights) if mask >> i & 1)
        if s >= quota:
            for i in range(n):
                if mask >> i & 1 and s - weights[i] < quota: swings[i] += 1
    t = sum(swings); return [Fr(x, t) for x in swings] if t else [0]*n
def show(label, w, q=None):
    tw = sum(w); quota = q if q is not None else tw//2 + 1
    b = banzhaf(w, quota)
    print(f"{label}: weights {w} quota {quota} of {tw}; Banzhaf share " + ", ".join(f"{float(x):.3f}" for x in b))
    return b
b = show("3 villages, 2 delegates each", [2,2,2])
check("equal votes -> equal power", b[0]==b[1]==b[2])
b = show("3 villages, population weights", [120,90,60])
check("pop weights 120/90/60 give all villages equal power", b[0]==b[1]==b[2])
b = show("5 villages, population weights", [400,100,50,50,50])
check("400 is a dictator (others have zero power)", b[0]==1)
b = show("5 villages, equal votes", [1,1,1,1,1]); check("equal", all(x==Fr(1,5) for x in b))
sq = [round(sqrt(x)*10) for x in (400,100,50,50,50)]
b = show("5 villages, square-root weights (x10, rounded)", sq)
print("Population shares:", [f"{x/650:.3f}" for x in (400,100,50,50,50)])
print("-- S5b. Same 5 villages with a 'big village needs a partner' rule: weights 3,1,1,1,1 quota 5 of 7 --")
b = show("3,1,1,1,1 quota 5", [3,1,1,1,1], 5)
print("-- S5c. Contributions scaled to use: reserve 5% of harvest, mill labour by grain milled (ASSUMED harvests, t) --")
harv = {"Millbrook":120.0,"Ashford":90.0,"Crane Hill":60.0}
tot = sum(harv.values())
for k, v in harv.items():
    print(f"{k}: harvest {v} t -> reserve {0.05*v:.2f} t ; mill labour share {v/tot:.1%} of {tot*0.5:.0f} labour-days (ASSUMED 0.5 labour-day per tonne milled -> {0.5*v:.0f})")
check("reserve total 13.5 t", abs(0.05*tot - 13.5) < 1e-9)
print("-- S5d. Latency of a 'return to us' item. Walking 4 km/h x 6 h = 24 km/day; time = 2*ceil(d/24)+1 assembly day (round trip back then again) --")
for d in (5, 15, 30, 50, 100):
    one = cdiv(d, 24)
    print(f"distance {d} km: one-way {one} d; mandate exceeded -> return, hold assembly (1 d), come back: {2*one+1} d (delegate also has to wait for the next federal sitting)")
check("50 km: one-way 3 d, loop 7 d", cdiv(50,24)==3 and 2*cdiv(50,24)+1==7)
print("-- S5e. Federal speaking round, 2 delegates per village at 2.5 min each --")
for k in (3, 5, 8, 12):
    print(f"{k} villages: {2*k} delegates -> {2*k*2.5:.0f} min per round; links among villages {k*(k-1)//2}")
print("\nFails:", fails)
raise SystemExit(1 if fails else 0)
