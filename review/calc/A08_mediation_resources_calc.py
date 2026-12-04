"""A08 Ch2B mediation, water rota, boundaries, term-labour debt and newcomer-capacity arithmetic.
Exact Fraction / integer maths where possible; seeded random only in the cross-checks.
Run: python3 review/calc/A08_mediation_resources_calc.py
Every table in development/A08/A08-ch2B-*.md is printed here.
"""
from fractions import Fraction as Fr
from math import comb, sqrt, atan, degrees, floor, ceil, factorial
import random

def f(x, nd=3):
    return f"{float(x):.{nd}f}"

def binom_ge(n, p, m):
    """P(X >= m), X ~ Binomial(n, p), p a Fraction."""
    return sum(comb(n, j) * p**j * (1-p)**(n-j) for j in range(m, n+1))

# ---------- S1 mediator pool: chance of at least one / two unconflicted mediators ----------
print("== S1. Mediator pool k; each mediator independently conflicted (kin, ally, debtor of a party) with chance q ==")
print("P(at least 1 free) = 1 - q^k ; P(at least 2 free) = binomial")
print(" q     k=3    k=4    k=5    k=7  | at least 2 free: k=3   k=4   k=5   k=7")
for qn in (10, 20, 30, 40, 50, 60):
    q = Fr(qn, 100)
    one = [1 - q**k for k in (3, 4, 5, 7)]
    two = [binom_ge(k, 1-q, 2) for k in (3, 4, 5, 7)]
    print(f"{qn:3d}%  " + "  ".join(f(x) for x in one) + "   |   " + "  ".join(f(x) for x in two))
# cross-check by enumeration k=4, q=0.4, >=2 free
q = Fr(2, 5); tot = Fr(0)
for mask in range(16):
    free = bin(mask).count("1")
    if free >= 2:
        tot += (1-q)**free * q**(4-free)
assert tot == binom_ge(4, 1-q, 2)
print("enumeration check k=4,q=0.4 (>=2 free):", f(tot), "OK")
# chance a given adult is conflicted when each party has c close adults among N-2 others (disjoint circles)
print("\n-- share of the other adults who are conflicted when party A has cA and party B has cB close adults (disjoint)")
print(" N   c=2,2   c=3,3   c=4,4   c=6,6   (conflicted share of the N-2 others)")
for N in (8, 12, 15, 20, 30, 60):
    print(f"{N:3d}  " + "  ".join(f(Fr(2*c, N-2), 2) if 2*c <= N-2 else "all" for c in (2, 3, 4, 6)))

# ---------- S2 mediation time budget ----------
print("\n== S2. Mediator hours per case (planning minutes; every duration is an assumption) ==")
prep_each = 25      # minutes, midpoint of the 15-30 min separate meeting in Vol08 Ch2 s6.1 (two parties)
opening = 5
story_each = 10
summary_each = 3
issues = 10
options = 25
reality = 15
closing = 10
travel_setup = 20
writeup = 20
followups = [30, 20, 20]     # 1 week, 1 month, 3 months
session = opening + 2*(story_each+summary_each) + issues + options + reality + closing
print("session minutes:", session, "=", f(Fr(session, 60), 2), "h")
mediators = 2   # co-mediation
prep_tot = 2*prep_each
case_min_one = prep_tot + travel_setup + session + writeup + sum(followups)
print("one mediator: prep", prep_tot, "+ setup", travel_setup, "+ session", session, "+ write-up", writeup, "+ follow-ups", sum(followups), "=", case_min_one, "min =", f(Fr(case_min_one, 60), 2), "h")
case_min_two = prep_tot + travel_setup + mediators*session + writeup + sum(followups)
print("co-mediated (2 in the room): ", case_min_two, "min =", f(Fr(case_min_two, 60), 2), "mediator-hours")
print("-- circle of n people, three questions, t minutes each (Vol08 Ch2 s6.11)")
print(" n   t=2    t=3    t=5   (minutes for 3 rounds)  | 2 breaks of 10 min needed if > 90 min")
for n in (4, 6, 8, 10, 12):
    print(f"{n:3d}  " + "  ".join(f"{3*n*t:4d}" for t in (2, 3, 5)))
print("-- break rule: a break of 10 min after every 60 min; total elapsed for a 150-min circle:", 150 + 10*((150-1)//60))

# Erlang C for cases handled one at a time per mediator team
def erlang_c(c, a):
    """P(wait) for M/M/c, offered load a = lambda/mu < c."""
    s = sum(a**k / factorial(k) for k in range(c))
    last = a**c / factorial(c) * c / (c - a)
    return last / (s + last)
def mean_wait(c, lam, mu):
    a = lam/mu
    return erlang_c(c, a) / (c*mu - lam)
print("\n-- case queue: teams c, cases arrive lam per week, each case needs h elapsed team-hours of which a team gives H hours a week")
H = 4.0   # hours a week a mediator team can give
h = case_min_two/60.0
mu = H/h  # cases per week per team
print(f"case = {h:.2f} team-hours, team gives {H} h/week -> service rate mu = {mu:.3f} cases/week per team")
print(" teams  lam(cases/wk)   rho   P(wait)   mean wait (weeks)")
for c in (1, 2, 3):
    for lam in (0.2, 0.4, 0.6, 0.8):
        if lam < c*mu:
            rho = lam/(c*mu)
            print(f" {c}      {lam:4.1f}        {rho:5.2f}  {erlang_c(c, lam/mu):6.3f}   {mean_wait(c, lam, mu):6.2f}")
        else:
            print(f" {c}      {lam:4.1f}        >=1    queue grows without limit")
# cross-check c=1 against M/M/1: Wq = rho/(mu-lam)
lam = 0.4
assert abs(mean_wait(1, lam, mu) - (lam/mu)/(mu-lam)) < 1e-12
print("M/M/1 identity check OK")
# Monte Carlo check c=2, lam=0.6 (seeded)
random.seed(8)
def sim(c, lam, mu, n=200000):
    free = [0.0]*c; t = 0.0; tot = 0.0
    for _ in range(n):
        t += random.expovariate(lam)
        i = min(range(c), key=lambda j: free[j])
        start = max(t, free[i]); tot += start - t
        free[i] = start + random.expovariate(mu)
    return tot/n
print(f"seeded simulation c=2 lam=0.6: {sim(2,0.6,mu):.2f} weeks vs formula {mean_wait(2,0.6,mu):.2f}")

# ---------- S3 water ----------
print("\n== S3. Water rota (Vol08 Ch2 s7.7 and R15) ==")
def water(people, cattle, goats, flow, drink=5, hyg=12, cow=40, goat=6):
    t1 = people*drink
    t2 = people*hyg
    t3 = cattle*cow + goats*goat
    return t1, t2, t3
t1, t2, t3 = water(60, 12, 20, 6000)
ess = t1+t2+t3
print("R15 check: drinking", t1, "hygiene", t2, "livestock", t3, "total", ess, "share", f(Fr(ess, 6000)), "left", 6000-ess)
assert (t1, t2, t3, ess) == (300, 720, 600, 1620)
print("-- allocation by priority tier at different flows (L/day), village of 60, 12 cattle, 20 goats")
print(" flow   P1 drink  P2 hyg+fire  P3 stock  left for crops/industry  note")
for flow in (6000, 4000, 2500, 1620, 1200, 800, 400, 250):
    a1 = min(flow, t1); r = flow-a1
    a2 = min(r, t2); r -= a2
    a3 = min(r, t3); r -= a3
    note = ""
    if a1 < t1: note = "drinking short: emergency"
    elif a2 < t2: note = "hygiene cut; stock water short; gathering decision"
    elif a3 < t3: note = "stock short; reduce/move herd"
    print(f"{flow:5d}  {a1:6d}  {a2:8d}  {a3:8d}  {r:8d}   {note}")
print("-- stock the flow can carry once people are served in full (P1+P2), L per day:")
for flow in (1200, 1000, 800):
    r = max(0, flow - t1 - t2)
    print(f"flow {flow}: {r} L for stock = {r/ (12*40+20*6)*100:.0f}% of the 600 L stock need; equals {floor(r/6)} goats or {floor(r/40)} cattle at full need" + ("  (people alone are short by %d L)" % (t1+t2-flow) if flow < t1+t2 else ""))
print("-- people one source can serve (17 L each) with and without stock (600 L)")
for flow in (1000, 1620, 2500, 6000):
    print(f"flow {flow}: people-only {flow//17}; with 600 L stock reserved {(flow-600)//17 if flow>600 else 0}")
print("-- storage to bridge a deficit D L/day for T days needs D*T litres (1 m3 = 1000 L)")
for D in (200, 420, 800):
    for T in (14, 30, 60):
        print(f"deficit {D} L/d for {T} d: {D*T:6d} L = {f(Fr(D*T,1000),1)} m3")
print("-- stage trigger from a bucket test: flow = V / t (L/min*1440)")
V = 20.0
print(" fill time(s) for 20 L   flow L/min   L/day    if timing 1 s slow    if bucket really 18 L")
for t_s in (5, 10, 20, 40, 80):
    fl = V/t_s*60; fd = fl*1440
    slow = V/(t_s+1)*60*1440
    small = 18/t_s*60*1440
    print(f"{t_s:6d}               {fl:7.1f}   {fd:8.0f}   {slow:8.0f} ({(slow-fd)/fd*100:+.1f}%)   {small:8.0f} ({(small-fd)/fd*100:+.1f}%)")
print("-- hysteresis rule: drop a stage after 3 consecutive daily readings below the line; rise after 5 consecutive above 10% over the line")
# chance that noisy readings falsely trigger: readings independent, each below line with prob p when true flow is at line*(1.1)
for p in (0.05, 0.10, 0.20, 0.30):
    pp = Fr(int(p*100), 100)
    # false trigger on any given day-run: 3 consecutive in a window of 30 days (exact via recursion)
    def run_prob(p, n, k):
        # P(at least one run of k successes in n trials), DP
        state = [Fr(0)]*k; state[0] = Fr(1); hit = Fr(0)
        for _ in range(n):
            new = [Fr(0)]*k
            for s, pr in enumerate(state):
                new[0] += pr*(1-p)
                if s+1 == k: hit += pr*p
                else: new[s+1] += pr*p
            state = new
        return hit
    print(f"daily false-low chance {p:.2f}: single-reading rule (30 days) {f(1-(1-pp)**30)}  3-in-a-row rule (30 days) {f(run_prob(pp,30,3))}")
# cross-check run probability by simulation
random.seed(3)
def sim_run(p, n, k, trials=100000):
    c = 0
    for _ in range(trials):
        r = 0; hit = False
        for _ in range(n):
            if random.random() < p:
                r += 1
                if r >= k: hit = True; break
            else: r = 0
        c += hit
    return c/trials
print("seeded simulation p=0.20,n=30,k=3:", f"{sim_run(0.2,30,3):.3f}")

# ---------- S4 boundaries ----------
print("\n== S4. Boundaries ==")
def shoelace(pts):
    s = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]; x2, y2 = pts[(i+1) % len(pts)]
        s += x1*y2 - x2*y1
    return abs(s)/2
plot = [(0, 0), (120, 0), (130, 80), (5, 90)]
print("plot pegs (m):", plot, "area (shoelace):", shoelace(plot), "m2 =", shoelace(plot)/10000, "ha")
# split of a disputed strip: width w, length L; equal split is each w/2
for w, L in ((2, 120), (3, 120), (5, 200)):
    print(f"disputed strip {w} m x {L} m = {w*L} m2; equal split {w/2} m each side = {w*L/2:.0f} m2 each")
print("-- 3-4-5 knotted rope right angle: side error 1 cm in the long leg; scale k m per unit; lateral error at 100 m along the line")
for k in (1, 3, 10):
    a, b, c = 3*k, 4*k, 5*k
    # hypotenuse measured 1 cm long -> angle between legs a and b by cosine rule
    cc = c + 0.01
    cosg = (a*a + b*b - cc*cc) / (2*a*b)
    import math
    g = math.degrees(math.acos(cosg))
    err = g-90
    print(f"legs {a}-{b}-{c} m: angle {g:.4f} deg (error {err:+.4f}); lateral error at 100 m = {100*math.tan(math.radians(abs(err))):.3f} m")
print("-- marker survival: need at least 2 surviving markers (or witnesses) to re-fix a line; each survives with s")
print(" m markers   s=0.9   s=0.8   s=0.7   s=0.5")
for m in (2, 3, 4, 5, 6, 8):
    print(f"{m:5d}      " + "   ".join(f(binom_ge(m, Fr(sn, 100), 2)) for sn in (90, 80, 70, 50)))
print("-- walking the bounds: perimeter P km at 3 km/h plus n stops of 3 min")
for P, n in ((1.0, 6), (2.5, 12), (5.0, 20)):
    print(f"P={P} km, {n} stops: {P/3*60 + 3*n:.0f} min = {(P/3*60+3*n)/60:.1f} h")

# ---------- S5 debt ----------
print("\n== S5. Debt in work-Days: simple vs compound, repayment capacity, fixed-term labour (Vol08 Ch2 s8.6) ==")
print("-- principal 60 Days, interest r per season (13 weeks), repay w Days/week. Weeks to clear (compound on balance each week)")
def weeks_to_clear(P, r_season, w, cap=520):
    bal = float(P); n = 0
    wk = (1+r_season)**(1/13) - 1
    while bal > 1e-9 and n < cap:
        bal = bal*(1+wk) - w; n += 1
    return n if bal <= 1e-9 else None, bal
print(" r/season   w=1    w=2    w=3    w=5   (weeks; 'never' = balance never falls within 10 y)")
for r in (0.0, 0.10, 0.25, 0.50, 1.00):
    cells = []
    for w in (1, 2, 3, 5):
        n, b = weeks_to_clear(60, r, w)
        cells.append(f"{n:5d}" if n else "never")
    print(f"{int(r*100):5d}%     " + "  ".join(cells))
print("-- minimum weekly payment that stops the balance growing: P x weekly rate")
for r in (0.10, 0.25, 0.50, 1.00):
    wk = (1+r)**(1/13)-1
    print(f"r={int(r*100)}%/season: weekly rate {wk*100:.2f}%; 60-Day debt grows unless w > {60*wk:.2f} Days/week")
print("-- cap total repayment at c x principal; fixed term T weeks at w Days/week clears at most T*w Days")
for P, c, w in ((60, 1.5, 3), (60, 1.25, 3), (120, 1.5, 4)):
    cap = P*c
    print(f"principal {P}, cap {c}x = {cap:.0f} Days; at {w} Days/wk the longest possible term is {cap/w:.1f} weeks ({cap/w/52:.2f} y)")
print("-- failed harvest relief: interest paused for a season: debt after one season, r=50%/season, P=60")
print("  with interest running:", f"{60*1.5:.1f}", " paused:", 60.0)
print("-- inheritance by children barred: debt D with pay w, balance remaining after n weeks at 0% (the cap case)")
for D, w, n in ((60, 3, 10), (60, 3, 20), (60, 3, 26)):
    print(f"D={D}, w={w}, n={n}: remaining {max(D-w*n,0)} Days")

# ---------- S6 newcomer capacity ----------
print("\n== S6. How many newcomers can the settlement take? (Vol08 Ch2 s9.6; links to Ch4A ration arithmetic) ==")
def capacity(pop, food_pd, days_to_harvest, ration, free_beds, flow, existing_need, per_person_water, latrine_seats, per_seat, ):
    food = floor(food_pd / (days_to_harvest*ration)) - pop
    bed = free_beds
    water = floor((flow - existing_need)/per_person_water)
    san = latrine_seats*per_seat - pop
    return food, bed, water, san
pop = 60
for ration in (Fr(1), Fr(8, 10), Fr(7, 10)):
    food_pd = 60*130   # person-days of food (a reserve for 60 people for 130 days)
    d = 100
    c = capacity(pop, food_pd, d, ration, 8, 6000, 1620, 17, 6, 12)
    print(f"ration {f(ration,2)}: food {c[0]}, beds {c[1]}, water {c[2]}, latrine seats {c[3]} -> take at most {min(c)} (binding: {['food','beds','water','latrines'][c.index(min(c))]})")
print("-- same village with 30 free beds (beds no longer binding)")
for ration in (Fr(1), Fr(8, 10), Fr(7, 10)):
    c = capacity(pop, 60*130, 100, ration, 30, 6000, 1620, 17, 6, 12)
    print(f"ration {f(ration,2)}: food {c[0]}, beds {c[1]}, water {c[2]}, latrine seats {c[3]} -> take at most {min(c)} (binding: {['food','beds','water','latrines'][c.index(min(c))]})")
print("-- safe admission after allowing a margin m of the computed capacity")
for cap_ in (12, 20, 30, 48):
    print(f"capacity {cap_}: at 75% margin admit {floor(cap_*0.75)}; at 50% margin {floor(cap_*0.5)}")
print("-- a party of size g arrives; capacity K. Number turned away to settle nearby =", "max(0, g-K)")
for g, K in ((30, 12), (30, 48), (12, 12)):
    print(f"g={g}, K={K}: admit {min(g,K)}, help settle nearby {max(0,g-K)}")
print("-- newcomer work share: newcomers n adding food use but only part of the labour in year 1 (assume 60% of an adult)")
for n in (6, 12, 24):
    print(f"{n} adult newcomers: extra food need {n} person-shares, extra labour {0.6*n:.1f} adult-shares; net deficit {0.4*n:.1f} adult-shares ({0.4*n/60*100:.1f}% of 60)")

# ---------- S7 very small groups: enough impartial hearers? ----------
print("\n== S7. Very small groups (Vol08 Ch2 R9): P(at least m unconflicted adults) when each other adult is conflicted with chance q ==")
print("n adults N; the two parties excluded; each of the other N-2 independently conflicted with chance q; need m hearers.")
print("  N    q=0.2          q=0.3          q=0.4          q=0.5     (m=3 | m=5)")
for N in (6, 8, 10, 12, 15, 20, 25, 30):
    cells = []
    for qn in (20, 30, 40, 50):
        q = Fr(qn, 100)
        cells.append(f"{f(binom_ge(N-2,1-q,3),2)}|{f(binom_ge(N-2,1-q,5),2)}")
    print(f"{N:3d}   " + "    ".join(cells))
# cross-check by simulation N=12,q=0.4,m=3
random.seed(11)
tr = 100000; ok = 0
for _ in range(tr):
    ok += sum(1 for _ in range(10) if random.random() > 0.4) >= 3
print("seeded simulation N=12,q=0.4,m=3:", f"{ok/tr:.3f}", "exact:", f(binom_ge(10, Fr(3, 5), 3)))
print("-- smallest N giving 90% chance of at least 3 free hearers")
for qn in (20, 30, 40, 50):
    q = Fr(qn, 100)
    for N in range(5, 200):
        if binom_ge(N-2, 1-q, 3) >= Fr(9, 10):
            print(f"q={qn}%: N={N}"); break
print("-- when it fails: facilitator by lot from the free adults; whole-group hearing minus parties and close kin; visiting arbitrator if free < 3")
