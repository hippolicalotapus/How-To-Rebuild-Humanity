"""A08 Ch3A economy, trade and record-keeping arithmetic.
Exact Fraction / integer maths; no random numbers. Run: python3 review/calc/A08_economy_calc.py
Every table in development/A08/A08-ch3A-*.md is printed here (section labels S0-S10).
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb, log, ceil, sqrt


def f(x, nd=4):
    return f"{float(x):.{nd}f}"


# ---------------------------------------------------------------- S0 re-run of original Ch3 numbers
print("== S0. Re-run of original Vol 8 Ch 3 arithmetic (checks only) ==")
chk = []
# 11.8 granary
chk.append(("11.8 reserve 0.4 x 50 t (t)", Fr(4, 10) * 50, 20))
chk.append(("11.8 reserve per person (kg)", Fr(20000, 200), 100))
chk.append(("11.8 volume 20000/770 (m3)", Fr(20000, 770), None))
chk.append(("11.8 shrink 3% of 20 t (t)", Fr(3, 100) * 20, None))
chk.append(("11.8 shrink value 0.6 t x 0.22 (Days)", Fr(600) * Fr(22, 100), None))
# 11.9 levy
lev = Fr(275) * Fr(3, 2) + Fr(140) * Fr(3, 2) + 30 + 30 + 60
chk.append(("11.9 levy total, unrounded (Days)", lev, None))
chk.append(("11.9 per household (Days)", lev / 60, None))
chk.append(("11.9 share of 550 labour days", lev / 60 / 550, None))
# P4.6
chk.append(("P4.6 value lent 100 x 0.236", Fr(100) * Fr(236, 1000), None))
chk.append(("P4.6 value received 120 x 0.20", Fr(120) * Fr(2, 10), None))
chk.append(("P4.6 real return", (Fr(24) - Fr(236, 10)) / Fr(236, 10), None))
# P4.8
chk.append(("P4.8 imbalance share 150/1350", Fr(150, 1350), None))
for name, val, exp in chk:
    print(f"  {name:45s} {f(val, 5)}")
print("  Note: s11.9 sums to 742.5 (412.5 + 210 + 30 + 30 + 60); the original rounds teacher to 412 and total to 742. No effect on the 12.4 Days per household.")

# ---------------------------------------------------------------- S1 check-sum detection
print("\n== S1. Which slips do casting-out checks catch? (exhaustive, 5-digit amounts 10000-99999) ==")


def digits(n):
    return [int(c) for c in str(n)]


def alt11(n):
    # alternating sum of digits from the right, mod 11
    return sum(d * (1 if i % 2 == 0 else -1) for i, d in enumerate(reversed(digits(n)))) % 11


def mod9(n):
    return n % 9


def mod11(n):
    return alt11(n)


# sanity: alt11 equals n mod 11
assert all(alt11(n) == n % 11 for n in range(0, 200000))

lo, hi = 10000, 99999
counts = {"single-digit substitution": [0, 0, 0],
          "adjacent transposition (digits differ)": [0, 0, 0],
          "jump transposition abc->cba (a!=c)": [0, 0, 0],
          "digit inserted/deleted trailing zero (x10 or /10)": [0, 0, 0]}
for n in range(lo, hi + 1):
    ds = digits(n)
    L = len(ds)
    # single digit substitution
    for i in range(L):
        for v in range(10):
            if v == ds[i]:
                continue
            if i == 0 and v == 0:
                continue
            m = ds[:]
            m[i] = v
            mval = int("".join(map(str, m)))
            c = counts["single-digit substitution"]
            c[0] += 1
            c[1] += (mod9(mval) == mod9(n))      # missed by mod 9
            c[2] += (mod11(mval) == mod11(n))    # missed by mod 11
    for i in range(L - 1):
        if ds[i] != ds[i + 1]:
            m = ds[:]
            m[i], m[i + 1] = m[i + 1], m[i]
            if m[0] == 0:
                continue
            mval = int("".join(map(str, m)))
            c = counts["adjacent transposition (digits differ)"]
            c[0] += 1
            c[1] += (mod9(mval) == mod9(n))
            c[2] += (mod11(mval) == mod11(n))
    for i in range(L - 2):
        if ds[i] != ds[i + 2]:
            m = ds[:]
            m[i], m[i + 2] = m[i + 2], m[i]
            if m[0] == 0:
                continue
            mval = int("".join(map(str, m)))
            c = counts["jump transposition abc->cba (a!=c)"]
            c[0] += 1
            c[1] += (mod9(mval) == mod9(n))
            c[2] += (mod11(mval) == mod11(n))
# x10 slip (a zero added): n -> 10 n ; deleted: skip
c = counts["digit inserted/deleted trailing zero (x10 or /10)"]
for n in range(lo, hi + 1):
    m = n * 10
    c[0] += 1
    c[1] += (mod9(m) == mod9(n))
    c[2] += (mod11(m) == mod11(n))
print(f"{'slip':52s} {'cases':>9s} {'missed by 9':>12s} {'missed by 11':>13s} {'miss 9 %':>9s} {'miss 11 %':>10s}")
for k, (t, m9, m11) in counts.items():
    print(f"{k:52s} {t:9d} {m9:12d} {m11:13d} {100*m9/t:9.3f} {100*m11/t:10.3f}")
# random error in a column total: e uniform on nonzero -9999..9999
tot = 0
m9 = m11 = m99 = 0
for e in range(-9999, 10000):
    if e == 0:
        continue
    tot += 1
    m9 += (e % 9 == 0)
    m11 += (e % 11 == 0)
    m99 += (e % 99 == 0)
print(f"arbitrary total error |e|<=9999, e!=0: n={tot}; divisible by 9: {m9} ({100*m9/tot:.2f}%), by 11: {m11} ({100*m11/tot:.2f}%), by 99: {m99} ({100*m99/tot:.2f}%)")
# 0<->9 single-digit substitution under mod 9 is the only single digit miss
miss9 = []
for pos in range(5):
    for a in range(10):
        for b in range(10):
            if a != b and (a - b) % 9 == 0:
                miss9.append((a, b))
print("single-digit pairs (a,b) with a-b divisible by 9:", sorted(set(miss9)))

# ---------------------------------------------------------------- S2 audit sampling
print("\n== S2. How many ledger lines must be audited to catch bad lines? (hypergeometric, exact) ==")


def p_detect(N, k, n):
    """P(sample of n from N lines contains at least one of k bad lines)."""
    if n > N - k:
        return Fr(1)
    return 1 - Fr(comb(N - k, n), comb(N, n))


def n_needed(N, k, conf):
    for n in range(1, N + 1):
        if p_detect(N, k, n) >= conf:
            return n
    return N


# brute-force check on small case
from itertools import combinations
N0, k0, n0 = 10, 2, 3
hit = sum(1 for s in combinations(range(N0), n0) if any(i < k0 for i in s))
assert Fr(hit, comb(N0, n0)) == p_detect(N0, k0, n0)
print("brute-force check N=10,k=2,n=3:", Fr(hit, comb(N0, n0)), "OK")
for N in (300, 600, 1200):
    print(f"-- month of N={N} lines")
    print("bad lines k (rate)    n for 90%   n for 95%   n for 99%   P(detect) with n=30   n=60")
    for pct in (1, 2, 5, 10):
        k = max(1, N * pct // 100)
        print(f"{k:5d} ({pct:2d}%)          {n_needed(N,k,Fr(90,100)):6d}      {n_needed(N,k,Fr(95,100)):6d}      {n_needed(N,k,Fr(99,100)):6d}"
              f"        {f(p_detect(N,k,30),3):>8s}         {f(p_detect(N,k,60),3):>6s}")
print("one bad line in 600: n for 95% =", n_needed(600, 1, Fr(95, 100)), "(i.e. nearly the whole ledger: audit totals, not samples, for single errors)")

# ---------------------------------------------------------------- S3 ledger volume and copies
print("\n== S3. How much paper is a year of records, and how many copies survive? ==")
LINES_PAGE = 25
print("Ledger lines per year = households x trades per household per week x 52 (ASSUMPTION: trades/household/week)")
print("households  trades/wk   lines/yr   pages   sheets (2-sided)   per 10 yr (sheets)")
for h in (30, 60, 150):
    for t in (1, 3, 5):
        lines = h * t * 52
        pages = ceil(lines / LINES_PAGE)
        sheets = ceil(pages / 2)
        print(f"{h:8d}  {t:9d}  {lines:9d}  {pages:6d}  {sheets:9d}  {10*sheets:14d}")
print("\nSurvival of at least one copy: 1 - q^n (independent), q = chance one copy is lost in a decade")
print("q      n=1     n=2     n=3     n=4     copies for 99%   copies for 99.9%")
for q in (Fr(1, 10), Fr(1, 5), Fr(1, 3), Fr(1, 2)):
    row = [1 - q**n for n in (1, 2, 3, 4)]
    n99 = next(n for n in range(1, 60) if 1 - q**n >= Fr(99, 100))
    n999 = next(n for n in range(1, 60) if 1 - q**n >= Fr(999, 1000))
    print(f"{f(q,2)}  " + "  ".join(f(x, 4) for x in row) + f"   {n99:8d}          {n999:8d}")
print("\nShared-site model: s sites, copies split evenly; each site is lost with prob u per decade (fire, flood, seizure),")
print("and each copy independently with prob q for other causes (damp, mice, misfiling). P(all lost) = prod over sites.")
print("q=0.10 per copy; copies per site c; sites s")
print("u      s=1,c=3     s=2,c=2     s=3,c=1    s=2,c=3")
q = Fr(1, 10)
for u in (Fr(1, 20), Fr(1, 10), Fr(1, 5)):
    out = []
    for s, c in ((1, 3), (2, 2), (3, 1), (2, 3)):
        site_alive_fail = u + (1 - u) * q**c      # site contributes no surviving copy
        out.append(1 - site_alive_fail**s)
    print(f"{f(u,2)}  " + "   ".join(f(x, 5) for x in out))
# brute-force cross-check of shared-site formula for s=2,c=2
u = Fr(1, 10)
tot = Fr(0)
for sites in product([0, 1], repeat=2):          # 1 = site lost
    ps = Fr(1)
    for x in sites:
        ps *= u if x else 1 - u
    for copies in product([0, 1], repeat=4):     # 1 = copy lost independently
        pc = Fr(1)
        for x in copies:
            pc *= q if x else 1 - q
        alive = False
        for i, site_lost in enumerate(sites):
            for j in range(2):
                if not site_lost and not copies[2 * i + j]:
                    alive = True
        if alive:
            tot += ps * pc
site_alive_fail = u + (1 - u) * q**2
assert tot == 1 - site_alive_fail**2
print("brute-force check s=2,c=2,u=0.1,q=0.1:", f(tot, 6), "OK")

# ---------------------------------------------------------------- S4 granary reserve over many years
print("\n== S4. Does a public reserve hold up over a run of years? (exact dynamic programme) ==")
print("Units of 0.1 x annual need. Bad year (prob p): shortfall 4 units (40%). Reserve pays shortfall as far as it goes.")
print("Good year: add r units of refill (extra buying), up to the cap. Start full. Shrinkage ignored (see s11.8: 3 %/yr).")


def p_any_fail(p, cap, refill, years, shortfall=4):
    dist = {cap: Fr(1)}
    fail = Fr(0)
    for _ in range(years):
        nd = {}
        for L, pr in dist.items():
            nl = min(cap, L + refill)
            nd[nl] = nd.get(nl, 0) + pr * (1 - p)
            if L >= shortfall:
                nd[L - shortfall] = nd.get(L - shortfall, 0) + pr * p
            else:
                fail += pr * p
        dist = nd
    return fail


# brute force over 12 years enumerating all 2^12 sequences
def brute(p, cap, refill, years, shortfall=4):
    fail = Fr(0)
    for seq in product([0, 1], repeat=years):   # 1 = bad year
        pr = Fr(1)
        for b in seq:
            pr *= p if b else 1 - p
        L = cap
        ok = True
        for b in seq:
            if b:
                if L < shortfall:
                    ok = False
                    break
                L -= shortfall
            else:
                L = min(cap, L + refill)
        if not ok:
            fail += pr
    return fail


pp = Fr(1, 10)
assert brute(pp, 4, 1, 12) == p_any_fail(pp, 4, 1, 12)
assert brute(pp, 8, 2, 12) == p_any_fail(pp, 8, 2, 12)
print("brute-force check over all 4096 twelve-year sequences: OK (two settings)")
print("P(at least one year the reserve cannot cover a 40% shortfall), p(bad year) = 0.10")
print("reserve cap (units; % of annual need)   refill/yr   10 years   20 years   30 years   50 years")
for cap, refill in ((4, 1), (4, 2), (6, 1), (6, 2), (8, 1), (8, 2), (8, 4), (12, 2)):
    row = [f(p_any_fail(pp, cap, refill, y), 3) for y in (10, 20, 30, 50)]
    print(f"{cap:3d} ({10*cap:3d}% of need)                    {refill:3d}      " + "      ".join(row))
print("same, p(bad year) = 0.05 and 0.20, reserve 8 units, refill 2/yr")
for pv in (Fr(1, 20), Fr(1, 10), Fr(1, 5)):
    print(f"p={f(pv,2)}: " + "  ".join(f"{y}y {f(p_any_fail(pv,8,2,y),3)}" for y in (10, 20, 30)))
# closed form for two bad years in a row within 2 consecutive years
def two_in_row(p, years):
    # DP: states last year bad / not
    a, b = Fr(1), Fr(0)    # a = prob no run and last good ; b = last bad (no run yet)
    for _ in range(years):
        a, b = (a + b) * (1 - p), a * p
    return 1 - (a + b)


print("chance of two bad years in a row somewhere in 20 years at p=0.10:", f(two_in_row(pp, 20), 4))
print("same in 10 years:", f(two_in_row(pp, 10), 4), " in 30 years:", f(two_in_row(pp, 30), 4))

# ---------------------------------------------------------------- S5 seed loan rules
print("\n== S5. Seed loan: fixed repayment versus failure clauses (100 kg seed, 120 kg fixed repayment) ==")
SEED = 100
print("yield (kg per kg sown)  harvest   fixed 120    original clause(<5: 15% of harvest)   min-rule: min(120, 15% of harvest)")
print("                                   kept (after)  repay  kept                         repay  kept")
rows = []
for y in (2, 3, 4, Fr(49, 10), 5, 6, 7, 8, 10):
    H = SEED * y
    fixed = min(Fr(120), H)
    orig = Fr(120) if y >= 5 else H * Fr(15, 100)
    mn = min(Fr(120), H * Fr(15, 100))
    rows.append((y, H, fixed, orig, mn))
    print(f"{f(y,1):>8s}              {f(H,0):>6s}   {f(fixed,0):>6s} -> {f(H-fixed,0):>5s}   {f(orig,1):>6s} -> {f(H-orig,1):>6s}                 {f(mn,1):>6s} -> {f(H-mn,1):>6s}")
print("cliff in the original clause at yield 5: repayment jumps", f(Fr(490) * Fr(15, 100), 1), "-> 120 kg (yield 4.9 vs 5.0). Size of cliff:", f(Fr(120) - Fr(490) * Fr(15, 100), 1), "kg")
print("borrower keeps", f(Fr(490) - Fr(490) * Fr(15, 100), 1), "kg at yield 4.9 but only", f(Fr(500) - 120, 1), "kg at yield 5.0: a bigger harvest leaves the borrower worse off by", f((Fr(490) - Fr(490) * Fr(15, 100)) - (Fr(500) - 120), 1), "kg")
# harvest at which the borrower is back above the 4.9 position under the original clause
print("under the original clause the borrower only recovers the yield-4.9 position at harvest >", f(Fr(120) + Fr(4165, 10), 1), "kg, i.e. yield", f((Fr(120) + Fr(4165, 10)) / SEED, 3))
print("min-rule is continuous: 15% of harvest equals 120 kg at harvest =", f(Fr(120) / Fr(15, 100), 0), "kg = yield", f(Fr(120) / Fr(15, 100) / SEED, 1))
print("Borrower must keep >= 100 kg seed to replant. Fixed repayment leaves less than 100 kg when harvest - 120 < 100, i.e. harvest <", 220, "kg = yield < 2.2")
print("Fixed repayment as share of harvest at yield 3:", f(Fr(120, 300), 3), " at yield 8.3:", f(Fr(120, 830), 4), "(= 14.46%)")
# lender real return: spring value per P4.6
print("Lender real return of a fixed 120 kg at harvest price 0.20 for 100 kg lent at 0.236: ", f((Fr(120) * Fr(2, 10) - Fr(100) * Fr(236, 1000)) / (Fr(100) * Fr(236, 1000)), 4))
print("Break-even surcharge (lender neither gains nor loses): 0.236/0.200 - 1 =", f(Fr(236, 200) - 1, 3))
for rise in (Fr(8, 100), Fr(18, 100), Fr(27, 100)):
    print(f"if spring price is {f(rise,2)} above harvest price, break-even in-kind surcharge = {f(rise,2)}; a 20% surcharge earns real {f((Fr(120)-Fr(100)*(1+rise))/(Fr(100)*(1+rise)),4)}")

# ---------------------------------------------------------------- S6 write-down schedule
print("\n== S6. Capped write-down: years to clear when the cap is a share of CURRENT positive balances ==")


def years_to_clear(P0, D, cap):
    # positives P_t shrink as write-offs are levied: cleared_t = P0 (1-(1-c)^t); need cleared >= D
    t = 0
    P = Fr(P0)
    cleared = Fr(0)
    while cleared < D and t < 200:
        w = P * cap
        cleared += w
        P -= w
        t += 1
    return t, cleared, P


print("P0 = +420 Days positives (= -420 negatives), hopeless remainder D = 100 Days")
print("cap c    year-1 write-off   years if cap fixed at c*P0 (original)   years if cap recomputed each year   cleared at that year")
for c in (Fr(2, 100), Fr(5, 100), Fr(10, 100)):
    fixed_years = Fr(100) / (c * 420)
    t, cl, P = years_to_clear(420, 100, c)
    print(f"{f(c,2)}   {f(c*420,1):>10s}          {f(fixed_years,2):>8s} ({ceil(fixed_years)} whole years)                 {t:3d}                          {f(cl,2)}")
print("exact continuous time for c=0.05:", f(log(1 - 100 / 420) / log(0.95), 3), "years")
print("positives left after clearing at c=0.05:", f(Fr(420) - years_to_clear(420, 100, Fr(5, 100))[1], 2), "Days")
print("levy on holder of +55 Days in year 1 (c=0.05):", f(Fr(55) * Fr(5, 100), 2), "; in year 5:", f(Fr(55) * Fr(95, 100)**4 * Fr(5, 100), 3), "(holder's balance also shrinks)")
print("balance of the +55 holder after 6 write-down rounds:", f(55 * Fr(95, 100)**6, 2))

# ---------------------------------------------------------------- S7 trade balance
print("\n== S7. Trade balance between settlements: when does the trigger fire? ==")
L = 200
trig = Fr(3, 4) * L
print(f"limit {L} kg wheat-equivalent, trigger at 75% = {f(trig,0)} kg; balance starts at 0, drifts d kg per caravan season against A")
print("drift d/season   seasons to trigger   seasons to limit   unspent headroom at trigger")
for d in (10, 25, 40, 50, 75):
    st = ceil(Fr(150, d))
    sl = ceil(Fr(200, d))
    print(f"{d:8d}         {st:8d}             {sl:8d}          {200 - min(st*d, 200):6d} kg (balance then {st*d})")
print("P4.8 example: A sells 600, buys 750; A balance =", 600 - 750, "; B balance =", 750 - 600, "; sum =", (600 - 750) + (750 - 600), "(zero-sum check)")
print("trade turnover 1350; imbalance share =", f(Fr(150, 1350), 4))
print("settle 100 kg extra hides: new A balance =", -150 + 100)

# ---------------------------------------------------------------- S8 inflation test refinement
print("\n== S8. Inflation versus one-good shock: how many goods must move? ==")


def median(xs):
    s = sorted(xs)
    n = len(s)
    return Fr(s[n // 2]) if n % 2 else (Fr(s[n // 2 - 1]) + Fr(s[n // 2])) / 2


print("Original rule: flag inflation if median price change > 5 %. Basket of n goods, k goods rise by 60 %, rest 0 %.")
print("n   k=1   k=2   k=3   k=4   k=5   k=6   (F = flagged as inflation by the median rule)")
for n in (4, 5, 6, 8):
    cells = []
    for k in range(1, 7):
        if k > n:
            cells.append("  - ")
            continue
        ch = [60] * k + [0] * (n - k)
        cells.append(" F  " if median(ch) > 5 else " .  ")
    print(f"{n}  " + " ".join(cells))
print("With n=4 the median averages the two middle values: two goods up 60 % and two flat gives median 30 % and flags 'inflation' although half the basket did not move.")
print("Refinement: flag inflation only if at least 3/4 of goods rose by more than 5 % AND the spread (max change - min change) is under 20 points.")
print("Scenario 1 (bad harvest): changes 60,0,0,0 -> share up >5% =", f(Fr(1, 4), 2), "-> relative shock")
print("Scenario 2 (credit): changes 12, 10, 15, 12.5 -> share up >5% = 1.00, spread =", 15 - 10, "points -> inflation")
print("Scenario 3 (two-good shock, wheat +60 and firewood +40, others 0): median =", f(median([60, 40, 0, 0]), 1), "(original rule flags); share up =", f(Fr(2, 4), 2), "(refined rule: not inflation)")
# basket sums re-run
base = Fr(5) + 2 + 12 + 4
s1 = Fr(8) + 2 + 12 + 4
s2 = Fr(56, 10) + Fr(22, 10) + Fr(138, 10) + Fr(45, 10)
print("basket base", f(base, 1), "S1", f(s1, 1), "S2", f(s2, 1), "index S1", f(100 * s1 / base, 1), "S2", f(100 * s2 / base, 1))
print("Credit-to-trade ratio (P3.4.3): -84 Days outstanding over monthly trade of V Days: ratio r = 84/V. Half a month ->", f(Fr(1, 2), 1), "; a full month ->", f(Fr(1), 1))

# ---------------------------------------------------------------- S9 scales
print("\n== S9. Unequal-arm balance: what swap-and-average absorbs ==")
print("arm ratio r = a/b. First weighing reads W*r, swapped weighing reads W/r.")
print("   r     single error %   arithmetic mean error %   geometric mean error %")
for r in (Fr(1002, 1000), Fr(1005, 1000), Fr(101, 100), Fr(102, 100), Fr(105, 100), Fr(11, 10)):
    single = r - 1
    am = (r + 1 / r) / 2 - 1
    print(f"{f(r,3):>6s}   {100*float(single):10.4f}        {100*float(am):12.5f}              0.00000 (exact)")
# largest r such that arithmetic mean error <= 0.5 %
r = Fr(1)
while (r + 1 / r) / 2 - 1 <= Fr(5, 1000):
    r += Fr(1, 10000)
print("largest r (step 0.0001) with arithmetic-mean error <= 0.5 %:", f(r - Fr(1, 10000), 4))
print("single weighing passes the 0.5 % staple tolerance only if r <= 1.005")
print("worked: true 5.000 kg, r = 1.01: readings", f(5 * Fr(101, 100), 3), "and", f(5 / Fr(101, 100), 4), "; mean", f((5 * Fr(101, 100) + 5 / Fr(101, 100)) / 2, 5), "; geometric", f(sqrt(float(5 * Fr(101, 100) * 5 / Fr(101, 100))), 3))

# ---------------------------------------------------------------- S10 market clerk time
print("\n== S10. Can one market-keeper keep the book on a market day? ==")
print("Assume each recorded sale takes t minutes (weigh/count, agree, write, witness-initial). Market of h households, each making m recorded sales that day.")
print("households h   m   sales    t=2 min    t=3 min    t=5 min    (hours for one keeper)")
for h, m in ((30, 1), (60, 1), (60, 2), (150, 2)):
    sales = h * m
    print(f"{h:8d}      {m:2d}  {sales:5d}   {f(Fr(sales*2,60),2):>7s}    {f(Fr(sales*3,60),2):>7s}    {f(Fr(sales*5,60),2):>7s}")
print("Keepers needed to finish a 4-hour market day (ceil of hours/4), t=3 min:")
for h, m in ((60, 1), (60, 2), (150, 2), (150, 3)):
    hrs = Fr(h * m * 3, 60)
    print(f"  h={h}, m={m}: {f(hrs,2)} h of recording -> {ceil(hrs/4)} keeper(s)")
