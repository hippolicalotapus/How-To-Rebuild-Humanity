"""A08 Ch2A justice and dispute arithmetic. Exact Fraction / integer maths; no random numbers.
Run: python3 review/calc/A08_justice_calc.py
Every table in development/A08/A08-ch2A-*.md is printed here.
"""
from fractions import Fraction as Fr
from math import comb
from itertools import combinations, product

def f(x, nd=4):
    return f"{float(x):.{nd}f}"

# ---- S1 lot-drawn panel capture (hypergeometric) ----
def p_at_least(N, F, k, m):
    """P(at least m of the k drawn belong to a faction of F among N), no replacement."""
    tot = comb(N, k)
    return Fr(sum(comb(F, j)*comb(N-F, k-j) for j in range(m, min(F, k)+1)), tot)

print("== S1. Panel drawn by lot: chance a faction holds a majority of the panel ==")
for N in (30, 60, 150):
    print(f"-- community of {N} eligible adults; rows faction share; columns panel size k (majority = k//2+1)")
    print("share  F   k=3     k=5     k=7     k=9")
    for pct in (10, 20, 30, 40, 50):
        F = N*pct//100
        row = [f(p_at_least(N, F, k, k//2+1)) for k in (3, 5, 7, 9)]
        print(f"{pct:3d}%  {F:3d}  " + "  ".join(row))
# brute-force cross-check on a small case
N0, F0, k0 = 12, 5, 3
cnt = sum(1 for c in combinations(range(N0), k0) if sum(1 for i in c if i < F0) >= 2)
assert Fr(cnt, comb(N0, k0)) == p_at_least(N0, F0, k0, 2)
print("brute-force check N=12,F=5,k=3 majority:", Fr(cnt, comb(N0, k0)), "OK")
print("-- chance a panel contains NO member of a faction (zero representation), N=60")
for pct in (10, 20, 30):
    F = 60*pct//100
    print(pct, "%", [f(p_at_least(60, 60-F, k, k)) for k in (3, 5, 7)])
# Two-stage: standing panel 7 elected, 3 drawn from it; faction share on standing panel
print("-- standing panel of 7 containing j faction members; drawing 3: chance faction majority (>=2 of 3)")
for j in range(0, 8):
    print(j, f(p_at_least(7, j, 3, 2)))

# ---- S2 verdict accuracy ----
def maj_correct(p, k, m=None):
    """P(at least m of k independent jurors right), juror accuracy p (Fraction)."""
    m = m if m is not None else k//2+1
    return sum(comb(k, j)*p**j*(1-p)**(k-j) for j in range(m, k+1))
print("\n== S2. Panel accuracy from independent members (majority right) ==")
print("juror p   k=1    k=3    k=5    k=7    k=9    k=11")
for pn in (60, 70, 80, 90):
    p = Fr(pn, 100)
    print(f" {pn}%   " + "  ".join(f(maj_correct(p, k)) for k in (1, 3, 5, 7, 9, 11)))
# enumeration cross-check k=5, p=0.7
p = Fr(7, 10)
tot = Fr(0)
for outs in product((0, 1), repeat=5):
    if sum(outs) >= 3:
        pr = Fr(1)
        for o in outs:
            pr *= p if o else 1-p
        tot += pr
assert tot == maj_correct(p, 5)
print("enumeration check k=5,p=0.7:", f(tot), "OK")
print("\n-- Shared influence: with probability c all members follow one shared impression (one opinion, right with prob p); otherwise independent")
print("c      p=0.7 k=7   p=0.8 k=7   (c=0 independent, c=1 one big voter)")
for c in (Fr(0), Fr(1, 4), Fr(1, 2), Fr(3, 4), Fr(1)):
    row = []
    for pn in (70, 80):
        p = Fr(pn, 100)
        row.append(f(c*p + (1-c)*maj_correct(p, 7)))
    print(f"{f(c,2)}   " + "     ".join(row))
print("\n-- Required count to convict, k=7, symmetric juror accuracy p (guilty defendant: each votes 'guilty' w.p. p; innocent: w.p. 1-p)")
print("need  p=0.7: wrongful-conviction  wrongful-acquittal | p=0.8: conv  acq")
for m in (4, 5, 6, 7):
    out = []
    for pn in (70, 80):
        p = Fr(pn, 100)
        wc = sum(comb(7, j)*(1-p)**j*p**(7-j) for j in range(m, 8))     # innocent, >=m guilty votes
        wa = sum(comb(7, j)*p**j*(1-p)**(7-j) for j in range(0, m))     # guilty, <m guilty votes
        out += [f(wc), f(wa)]
    print(f" {m}    {out[0]}            {out[1]}        | {out[2]}  {out[3]}")

# ---- S3 Bayes ----
print("\n== S3. Evidence arithmetic: posterior probability the accused is the one ==")
def posterior(N, LR):
    """Pool of N equally likely suspects, evidence LR times more likely for the culprit than for an innocent."""
    prior_odds = Fr(1, N-1)
    po = prior_odds*LR
    return po/(1+po)
print("pool N  match chance r (1 in r innocents also match)   posterior")
for N in (30, 60, 150, 300):
    print(N, [f"1/{r}:{f(posterior(N, r))}" for r in (10, 100, 1000)])
print("-- worked: N=60, boot-print matches 1 in 20 innocents -> posterior", f(posterior(60, 20)), "(=", posterior(60, 20), ")")
print("   expected innocent matches in pool of N-1=59:", f(Fr(59, 20), 2))
print("-- likelihood ratio needed to reach a target posterior (LR = target odds x (N-1))")
print("N     >0.5(more likely than not)  >=0.9  >=0.95  >=0.99")
for N in (30, 60, 150, 300):
    row = []
    for t in (Fr(1, 2), Fr(9, 10), Fr(95, 100), Fr(99, 100)):
        row.append(f"{float(t/(1-t)*(N-1)):.0f}")
    print(f"{N:4d}  " + "      ".join(row))
print("-- two independent clues, each LR 20, pool 60:", f(posterior(60, 400)), "; if the clues are one clue seen twice (not independent):", f(posterior(60, 20)))
print("-- false-accusation under a single confession: LR needed given false-confession LR; N=60, LR=5 ->", f(posterior(60, 5)))

# ---- S4 restitution ----
print("\n== S4. Restitution and compensation in work-days (wd) ==")
def compensation(replace, lost_days, care_days, weeks_delay, rate_per_week, multiplier):
    interest = replace*rate_per_week*weeks_delay
    base = replace + lost_days + care_days + interest
    return base, base*multiplier
# worked example parameters (planning values, flagged)
replace = Fr(10)         # wd to replace the item (e.g. regrow/repair)
lost, care = Fr(6), Fr(4)
base, total = compensation(replace, lost, care, 3, Fr(1, 100), Fr(3, 2))
print("example: replace 10 wd, victim idle 6 wd, carer 4 wd, 3 weeks delay at 1%/wk, recognition multiplier 1.5")
print("  interest =", f(replace*Fr(1, 100)*3, 2), "wd; base =", f(base, 2), "wd; with multiplier =", f(total, 2), "wd")
assert base == Fr(2030, 100) and total == Fr(3045, 100)
print("-- repayment time: debt D wd, contribution c wd per week (offender's surplus), weeks = ceil(D/c)")
def ceil_div(a, b): return -(-a//b)
print("D(wd)   c=0.5   c=1   c=1.5   c=2  (weeks)  [c as wd/week beyond own and household needs]")
for D in (5, 10, 20, 30, 60, 100):
    print(f"{D:4d}   " + "   ".join(f"{ceil_div(Fr(D)*2, int(c*2)) if True else 0:5d}" for c in (Fr(1, 2), 1, Fr(3, 2), 2)))
print("-- cap: contribution <= 1/6 of a 6-day working week (1 wd/wk) -> 52 wd per year; debt over 104 wd needs panel review")
print("-- contribution as a share of a 6-day week:", [f(Fr(c)/6, 3) for c in (Fr(1, 2), 1, Fr(3, 2), 2)])

# ---- S5 case-load and queue ----
print("\n== S5. Case-load: how much adult time does the justice system use? ==")
def load(N, cases_per_100, k=3, hours_per_case=Fr(14)):
    cases = Fr(N*cases_per_100, 100)
    panel_hours = cases*k*hours_per_case
    return cases, panel_hours
print("community N, adults = 0.7N, cases/100 people/yr, k=3 panel, 14 h per member per case (screen 1, hearing 5, deliberate 3, write-up 2, follow-up 3)")
print("  N   rate   cases/yr  panel-h/yr  share of adult working hours (adult 6 d/wk x 8 h x 50 wk = 2400 h)")
for N in (30, 60, 150):
    for r in (5, 15, 40):
        cases, hrs = load(N, r)
        share = hrs/(Fr(7*N, 10)*2400)
        print(f"{N:4d} {r:4d}  {f(cases,1):>7}  {f(hrs,0):>9}    {f(share,4)}")
print("-- hearing-day queue: one hearing day per week, c = cases per hearing day; arrivals lam per week")
print("   utilisation rho = lam/c; mean wait for M/M/1 (weeks) Wq = rho/(c(1-rho)) in units where service = 1/c week; use planning bound only")
for lam, cap in ((0.3, 1), (0.6, 1), (0.8, 1), (0.9, 1), (0.9, 2), (1.5, 2)):
    rho = lam/cap
    wq = rho/(cap*(1-rho)) if rho < 1 else float('inf')
    print(f"  lam={lam}/wk cap={cap}/wk rho={rho:.2f}  mean wait (M/M/1) = {wq:.2f} wk")
print("   check: lam=0.8, cap=1 -> rho 0.8, Wq=4.0 weeks")
assert abs(0.8/(1*(1-0.8)) - 4.0) < 1e-9

# ---- S6 case clock ----
print("\n== S6. Case clock: day numbers from day 0 (a Monday); rest day = day 6 of each week (Sunday) ==")
names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
def wd(d): return names[d % 7]
def deadline(start, days):
    d = start+days
    while d % 7 == 6:       # a deadline falling on the rest day moves to the next day
        d += 1
    return d
print("event day (day-of-week)  screen<=3d  hearing<=14d  appeal(7d after verdict)  remedy review(+30d)")
for ev in (0, 2, 4, 5):
    s = deadline(ev, 3); h = deadline(ev, 14); a = deadline(h, 7); r = deadline(h, 30)
    print(f"{ev} ({wd(ev)})   {s} ({wd(s)})  {h} ({wd(h)})  {a} ({wd(a)})  {r} ({wd(r)})")

# ---- S7 finder's share ----
print("\n== S7. Finder's share needed so honest reporting beats concealing ==")
print("conceal EV = (1-d)V - d F ; report EV = s V ; honest when s >= (1-d) - d F/V")
print("detect d  F/V=0   F/V=0.5  F/V=1")
for d in (Fr(1, 10), Fr(3, 10), Fr(1, 2), Fr(7, 10), Fr(9, 10)):
    row = [f(max(Fr(0), (1-d) - d*x), 3) for x in (Fr(0), Fr(1, 2), Fr(1))]
    print(f" {f(d,1)}      " + "     ".join(row))
print("-- detection chance d needed to make a 25% share enough: d >= 0.75/(1+F/V):")
for x in (Fr(0), Fr(1, 2), Fr(1), Fr(2)):
    print(f"   F/V={f(x,1)}: d >= {f(Fr(3,4)/(1+x),3)} ;  10% share: d >= {f(Fr(9,10)/(1+x),3)}")

# ---- S8 custody cost ----
print("\n== S8. Cost of confining one person ==")
week_h = 168
for label, cover in (("continuous watch", Fr(1)), ("night lock + day supervision (0.5 of hours)", Fr(1, 2)), ("curfew check twice a day (assume 2 h/day)", Fr(14, 168))):
    hours = week_h*cover
    people = hours/48            # one worker covers 48 h per week
    print(f"{label}: {f(hours,0)} h/wk = {f(people,2)} full-time workers")
print("share of the adult workforce for continuous watch of one person (adults = 0.7 N):")
for N in (30, 60, 150, 300):
    print(f"  N={N}: adults {f(Fr(7*N,10),0)}; {f(Fr(7,2)/(Fr(7*N,10)),3)}")
print("   (3.5 workers = 168 h / 48 h)")
# Restitution labour value vs custody: offender working 1 wd/wk surplus pays 52 wd/yr; custody consumes 3.5 x 300 wd = 1050 wd/yr
print("custody costs 3.5 workers x 300 wd/yr =", 7*300//2, "wd/yr; restitution at 1 wd/wk yields 52 wd/yr: ratio", f(Fr(1050, 52), 1), "to 1")
print("\nALL ASSERTIONS PASSED")
