"""A08 Ch1A governance arithmetic. Exact integer / Fraction maths; no random numbers.
Run: python3 review/calc/A08_governance_calc.py
"""
from fractions import Fraction as Fr
from math import comb, ceil, floor

def ceil_frac(frac, n):  # exact ceiling of frac*n
    return -((-frac.numerator * n) // frac.denominator)

print("== 1. Pairwise relationships L = n(n-1)/2, round-robin speaking time at 2.5 min ==")
for n in (5, 10, 20, 30, 50, 100, 150, 300):
    L = n*(n-1)//2
    rr = n*2.5
    print(f"n={n:4d} links={L:6d} one_round_min={rr:7.1f} two_rounds_h={2*rr/60:5.2f}")
assert 30*29//2 == 435 and 150*149//2 == 11175

print("\n== 2. Thresholds (round UP), simple majority = floor(N/2)+1 ==")
print("N, majority, 60%, 2/3, 3/4, 75% of N")
Ns = (9,12,15,20,25,30,40,50,60,80,100,109,120,150)
for N in Ns:
    maj = N//2 + 1
    print(N, maj, ceil_frac(Fr(3,5),N), ceil_frac(Fr(2,3),N), ceil_frac(Fr(3,4),N))
assert ceil_frac(Fr(2,3),109) == 73          # original s3.5 example
assert ceil_frac(Fr(2,3),30) == 20 and ceil_frac(Fr(3,4),30) == 23
assert round(2*109/3) == 73                   # 72.67 -> 73, not 71

print("\n== 3. Quorum: half and two-thirds of eligible, rounded up ==")
for N in Ns:
    print(N, "half:", ceil_frac(Fr(1,2),N), "2/3:", ceil_frac(Fr(2,3),N))

print("\n== 4. Passing votes needed given quorum only present (2/3 of present) ==")
for N in (30, 60, 150):
    q = ceil_frac(Fr(2,3), N)
    need = ceil_frac(Fr(2,3), q)
    print(f"N={N} quorum 2/3={q}; a 2/3 vote of exactly the quorum = {need} yes = {need/N:.1%} of all eligible")
# 150: quorum 100, need 67 yes = 44.7% of eligible. Shows why tier-3 threshold must be defined on ELIGIBLE.

print("\n== 5. Proxy cap: max proxies p per carrier; seats of influence ==")
for N, present, cap in ((60, 30, 2), (60, 30, 1)):
    absent = N-present
    carriers_needed = ceil(absent/cap)
    print(f"N={N} present={present} cap={cap}: to cover {absent} absent need >= {carriers_needed} carriers; max votes by one person = {1+cap}")

print("\n== 6. Sortition panels (hypergeometric) ==")
def p_at_least(N, K, k, m):
    tot = comb(N, k)
    return Fr(sum(comb(K, j)*comb(N-K, k-j) for j in range(m, min(K,k)+1)), tot)
# Chance a random panel of k from N willing adults has a majority from a faction of K
print("N,K,panel k -> P(faction holds majority of panel)")
for N, K, k in ((40,10,7),(40,16,7),(40,20,7),(100,30,7),(100,40,7),(100,45,7),(100,30,9),(100,40,9)):
    m = k//2 + 1
    p = p_at_least(N,K,k,m)
    print(f"N={N} K={K} ({K/N:.0%}) k={k} need {m}: {float(p):.4f}")
# Chance a panel of 7 from 30 contains >=1 of 5 conflicted people
p = 1 - Fr(comb(25,7), comb(30,7))
print("P(panel 7 of 30 includes >=1 of 5 conflicted) =", float(p))
# Expected panels to be redrawn: geometric
print("expected draws until conflict-free =", float(1/(1-p)))
# chance a 12-person jury drawn from 60 has all members from one 30-person half
p_all = Fr(comb(30,12), comb(60,12))
print("P(12-of-60 jury all from one named half of 30) =", float(p_all), " either half:", float(2*p_all))
# Disease analogy not used.

print("\n== 7. Council terms: staggered seats and continuity ==")
for seats in (5,7,9):
    # half change each 6 months with 12-month term: carry-over seats
    new = seats//2   # seats replaced at each election (round down)
    carry = seats - new
    print(f"seats={seats} replace {new} each election, carry over {carry} ({carry/seats:.0%}); all-change election carries 0%")
# Two-term cap, 12-month terms: maximum continuous service 24 months. Number of distinct people over 10 years, N=60 adults, 7 seats, 1 yr terms, cap 2 terms
# worst case lowest turnover: each person serves 2 yrs, half of seats change yearly -> new people per year = ceil(7/2)=4 or 3, alternating
print("People who serve in 10 years, stagger (4,3,4,3...) =", sum((4,3)[i%2] for i in range(10)))
# Share of adults (N=60) who have served after 10 years at that turnover
print("Share of 60 adults, at most:", 35/60)

print("\n== 8. Governance time cost per week (person-hours) ==")
def week(n, daily_min, weekly_min, council=0, council_h=0.0, committees=0, cm_people=0, cm_h=0.0):
    daily = n*daily_min*6/60.0              # six days a week
    weekly = n*weekly_min/60.0
    cl = council*council_h
    cm = committees*cm_people*cm_h
    return daily, weekly, cl, cm, daily+weekly+cl+cm
for n in (20,30,50):
    d,w,c,m,t = week(n,10,90)
    hrs = n*50   # 50 h working week each
    print(f"n={n}: daily {d:.1f} weekly {w:.1f} total {t:.1f} person-h = {t/hrs:.1%} of {hrs} h")
d,w,c,m,t = week(100,0,60,council=7,council_h=3,committees=6,cm_people=4,cm_h=2)
print(f"n=100 (daily check-in by group leads only; weekly 60 min all): weekly {w:.1f} council {c:.1f} committees {m:.1f} total {t:.1f} = {t/(100*50):.1%}")
# 100 people weekly 60 min =100 h; council 21; committees 48; total 169 => 3.4%

print("\n== 9. Consent vs 75% fallback: chance an objector holds the group, simple model ==")
# A trial: group of N, a fraction q of members object. 75% fallback passes iff supporters >= ceil(.75N).
for N in (20, 30, 50):
    need = ceil_frac(Fr(3,4), N)
    print(f"N={N}: 75% needs {need} yes; blocked by {N-need+1} no votes ({(N-need+1)/N:.0%})")
for N in (20, 30, 50):
    need = ceil_frac(Fr(2,3), N)
    print(f"N={N}: 2/3 needs {need} yes; blocked by {N-need+1} no votes")

print("\n== 10. Secret ballot with open count: check count of tokens ==")
for voters in (30, 59, 108):
    print(f"voters={voters}: tokens issued={voters}; allowed spoiled+unused={0}; a majority of cast tokens={voters//2+1}")
print("ALL ASSERTIONS PASSED")
