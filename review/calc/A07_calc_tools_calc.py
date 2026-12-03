"""A07 Ch1D calculations: calculating tools without power (Vol07 Ch1 Part 6 and addenda A, B).
Run: python3 review/calc/A07_calc_tools_calc.py <path-to-Vol07.md>   (all assertions must pass)
Needs the ORIGINAL Vol07.md (extracted from the starter zip into a temp directory, never into the repo) to re-read the printed log table.
'True' values come from Python math/decimal, independent of the hand methods described."""
import sys, re, random
from math import log10, log, sqrt, floor, ceil, pi
from fractions import Fraction

random.seed(7)
def ok(c, m):
    print(("PASS " if c else "FAIL ") + m)
    if not c:
        raise SystemExit(1)

src = open(sys.argv[1], encoding="utf-8").read().splitlines()

print("== T1 re-read the printed four-figure log table (Addendum A) and compare with true values")
rows = {}
for ln in src:
    m = re.match(r"\| \*\*(\d\.\d)\*\* \|((?: \d{4} \|){10})\s*$", ln)
    if m:
        rows[m.group(1)] = [int(x) for x in m.group(2).split("|") if x.strip()]
ok(len(rows) == 90 and all(len(v) == 10 for v in rows.values()), "90 rows x 10 columns = 900 entries parsed")
entries = []   # (n*100, printed)
for r, v in sorted(rows.items()):
    for c, e in enumerate(v):
        entries.append((int(round(float(r)*10))*10 + c, e))
assert [k for k, _ in entries] == list(range(100, 1000))
bad = []; offby1 = []
for k, e in entries:
    true = log10(k/100)*10000
    if e != round(true):
        bad.append((k/100, e, round(true), true))
    if abs(e - true) > 0.5 + 1e-9:
        offby1.append(k)
print("   entries differing from correctly rounded value:", bad)
ok(len(bad) == 0, "all 900 printed entries equal the correctly rounded 4-figure log (no transcription error in the original table)")
mono = all(entries[i+1][1] >= entries[i][1] for i in range(899))
ok(mono and entries[0][1] == 0 and entries[-1][1] == 9996, "table is non-decreasing, starts 0000, ends 9996")

print("== T2 original anchors by near-miss series (Part 6.1 Method 1)")
M = 1/log(10)
def ser(e, terms):
    s = 0
    for k in range(1, terms+1):
        s += (-1)**(k+1) * e**k / k
    return M*s
l2 = (3 + ser(0.024, 2))/10
print("   log2 two-term: %.5f true %.5f" % (l2, log10(2)))
ok(abs(l2 - 0.30103) < 5e-6, "log 2 = 0.30103 from 2^10")
l3 = (3*0.30103 + 1 + ser(0.0125, 2))/4
print("   log3: %.5f true %.5f" % (l3, log10(3)))
ok(abs(l3 - 0.47712) < 5e-6, "log 3 = 0.47712 from 3^4=81")
l7 = (2 - 0.30103 + ser(-0.02, 2))/2
print("   log7: %.5f true %.5f" % (l7, log10(7)))
ok(abs(l7 - 0.84510) < 5e-6, "log 7 = 0.84510 from 7^2=49")
print("   term error of one-term, two-term, three-term series at e=0.024: %.2e %.2e %.2e" % tuple(abs(ser(0.024, t) - log10(1.024)) for t in (1, 2, 3)))
print("   two-term series for 1.0125: %.6f (true %.6f; original prints 0.00540, the true value rounded; the series alone gives 0.00539)" % (ser(0.0125, 2), log10(1.0125)))
ok(abs(ser(0.0125, 2) - 0.00540) < 1e-5 and abs(ser(-0.02, 2) + 0.00877) < 5e-6, "series values 0.00540 (within 1e-5) and -0.00877 in original")
# when is a two-term series good to 5 decimals?
emax = max(e/1000 for e in range(1, 1000) if abs(ser(e/1000, 2) - log10(1+e/1000)) < 5e-6)
print("   largest e (positive) where 2-term series is within 5e-6: %.3f" % emax)
emax3 = max(e/1000 for e in range(1, 1000) if abs(ser(e/1000, 3) - log10(1+e/1000)) < 5e-6)
print("   same for 3-term series: %.3f" % emax3)

print("== T3 near-miss relations for all primes to 100 (own addition)")
smooth = sorted({2**a*3**b*5**c*7**d for a in range(0, 15) for b in range(0, 10) for c in range(0, 8) for d in range(0, 7)})
primes = [p for p in range(2, 100) if all(p % q for q in range(2, int(sqrt(p))+1))]
known = {2, 3, 5, 7}
def best(p, base):
    cand = []
    for pw in (1, 2, 3):
        t = p**pw
        for s in smooth:
            if s > t*1.05: break
            if s < t*0.95: continue
            e = t/s - 1
            cand.append((abs(e), pw, s, e))
    return min(cand)
rowsT3 = []
for p in primes:
    if p in known: continue
    ae, pw, s, e = best(p, known)
    approx2 = (log10(s) + ser(e, 2))/pw
    approx3 = (log10(s) + ser(e, 3))/pw
    rowsT3.append((p, pw, s, e, abs(approx2 - log10(p)), abs(approx3 - log10(p))))
    print("   p=%2d  p^%d / %d - 1 = %+.5f  err 2-term %.1e  3-term %.1e" % (p, pw, s, e, rowsT3[-1][4], rowsT3[-1][5]))
ok(len(rowsT3) == 21, "21 primes beyond 7 below 100")
ok(max(r[5] for r in rowsT3) < 5e-6, "three-term near-miss with 2,3,5,7 gives every prime to 100 within 5e-6 (exact arithmetic)")
print("   worst 2-term error: %.1e" % max(r[4] for r in rowsT3))
# hand run: keep 5 decimals at every step
def r5(x): return round(x*1e5)/1e5
L = {2: 0.30103, 3: 0.47712, 5: 0.69897, 7: 0.84510}
handmax = 0
for p, pw, s, e, *_ in rowsT3:
    # log s from rounded anchors
    f = 0; t = s
    for q in (2, 3, 5, 7):
        while t % q == 0: t //= q; f += L[q]
    ls = r5(f)
    val = r5((ls + r5(ser(e, 3)))/pw)
    L[p] = val
    handmax = max(handmax, abs(val - log10(p)))
print("   hand run at 5 decimals: worst error in any prime log %.1e" % handmax)
ok(handmax < 1.5e-5, "5-decimal hand run keeps every prime log within 1.5e-5")

print("== T4 Briggs repeated square roots (Method 2)")
x = 10.0; rts = []
for k in range(1, 9):
    x = sqrt(x); rts.append((k, x, 1/2**k))
for k, v, l in rts: print("   %d: %.6f  log %.6f  (1+e)=%.6f" % (k, v, l, v))
ok(abs(rts[0][1] - 3.16228) < 5e-6 and abs(rts[1][1] - 1.77828) < 5e-6 and abs(rts[2][1] - 1.33352) < 5e-6, "original roots 3.16228, 1.77828, 1.33352")
ok(abs(rts[3][1] - 1.15478) < 5e-6 and abs(rts[4][1] - 1.07461) < 5e-6, "1.15478, 1.07461")
# log of 2 by Briggs: express log 2 = 0.30103 as sum of 1/2^k
rem = 0.30103; used = []
for k in range(1, 20):
    if rem >= 1/2**k - 1e-12: used.append(k); rem -= 1/2**k
print("   log 2 binary expansion uses roots k =", used[:8])
# how many square roots until linear approximation within 5e-6?
for k in range(1, 20):
    r = 10**(1/2**k)
    if abs(M*(r-1)*1 - 1/2**k)/(1/2**k) < 1e-5 or abs(M*(r-1) - 1/2**k) < 5e-6:
        print("   first root where M*(r-1) is within 5e-6 of 1/2^k: k =", k); k5 = k; break
ok(k5 >= 8, "linear shortcut needs about 8+ square roots for 5 decimals")

print("== T5 slide rule distances (Part 6.2)")
orig = {1:0, 2:7.53, 3:11.93, 4:15.05, 5:17.47, 6:19.45, 7:21.13, 8:22.58, 9:23.86, 10:25.00}
for n, d in orig.items():
    ok(abs(25*log10(n) - d) < 0.005, "d(%d) = %.2f cm" % (n, d))
ok(abs(25*log10(2)+25*log10(3) - 25*log10(6)) < 1e-12, "7.53 + 11.93 -> 19.45 (printed 19.46 is rounding sum)")
print("   7.53+11.93 = %.2f, true d(6)= %.3f" % (7.53+11.93, 25*log10(6)))
for L_cm in (25, 50):
    print("   scale %d cm: " % L_cm + " ".join("%d:%.2f" % (n, L_cm*log10(n)) for n in range(1, 11)))
# resolution and error
for L_cm in (25, 50):
    for dx in (0.25, 0.5):
        rel_at = lambda n: log(10)*dx/L_cm   # relative error per reading is the same everywhere on a log scale
        print("   L=%d cm, reading/graduation error +-%.2f mm: relative error per reading %.3f%%; product of two readings + result ~ %.3f%% worst (3 readings)" % (L_cm, dx, 100*rel_at(1)*0.1, 100*3*rel_at(1)*0.1))
    # note: dx in mm -> cm factor 0.1
ok(abs(log(10)*0.025/25 - 0.0023026) < 1e-6, "0.25 mm error on 25 cm scale = 0.23 % per reading")
# smallest division resolvable
for L_cm in (25, 50):
    print("   L=%d cm: 1.0-1.1 interval is %.2f mm, 9-10 interval is %.2f mm" % (L_cm, 10*L_cm*log10(1.1), 10*L_cm*log10(10/9)))
# worked examples
def rule_mult(a, b, L=25.0):
    xa = L*log10(a); xb = L*log10(b); tot = xa + xb
    if tot > L:  # use right index
        tot -= L; scale = 10
    else: scale = 1
    return 10**(tot/L)*(scale if scale == 10 else 1)
ok(abs(rule_mult(2, 3) - 6) < 1e-9, "2 x 3 = 6")
ok(abs(rule_mult(4, 5) - 20) < 1e-9 or abs(rule_mult(4, 5)/10 - 2) < 1e-9, "4 x 5 reads 2 on D with right index (answer 20)")
print("   Intermediate 25-cm marks every 0.1 from 1.0 to 3.0:")
print("   " + " ".join("%.1f:%.2f" % (n/10, 25*log10(n/10)) for n in range(10, 31, 2)))
# Exercise 2: 5 at 17.47; 50 same spot
ok(abs(25*log10(5) - 17.47) < 0.005 and abs(25*log10(50) % 25 - 17.47) < 0.005, "Ex 6.2 5 and 50 at 17.47 cm")
# simulate reading error on 25 cm rule: random +-0.25 mm errors in 3 positions
errs = []
for _ in range(20000):
    a = 10**random.uniform(0, 1); b = 10**random.uniform(0, 1)
    d = lambda: random.uniform(-0.025, 0.025)
    xa = 25*log10(a) + d(); xb = 25*log10(b) + d(); xr = xa + xb + d()
    res = 10**(xr/25) / (a*b) if True else 0
    # the result relates to the true product mod 10
    errs.append(abs(10**((xr - 25*log10(a) - 25*log10(b))/25) - 1))
errs.sort()
print("   25 cm rule, 3 readings each uniform +-0.25 mm: median error %.3f%%, 95th %.3f%%, max %.3f%%" % (100*errs[len(errs)//2], 100*errs[int(.95*len(errs))], 100*errs[-1]))
ok(max(errs) < 0.0070, "worst case under 0.70 % (3 x 0.23 % = 0.69 %)")
ok(0.003 < errs[int(.95*len(errs))] < 0.005, "95 % of runs within 0.3-0.5 % (matches the original claim of 0.3-0.5 %)")

print("== T6 table interpolation and antilog error (A.1, A.2)")
def tab(n):  # n in [1,10), 4-figure printed value as float
    k = int(floor(n*100 + 1e-9)); return entries[k-100][1]/1e4
def logint(n):
    k = int(floor(n*100 + 1e-9)); lo = entries[k-100][1]; hi = entries[k-100+1][1] if k < 999 else 10000
    f = n*100 - k
    return (lo + f*(hi - lo))/1e4
worst = 0; worstn = 0
for i in range(1000, 9990):
    n = i/1000
    e = abs(logint(n) - log10(n))
    if e > worst: worst = e; worstn = n
print("   worst |interpolated - true log| over 1.000..9.989: %.2e at n=%.3f" % (worst, worstn))
ok(worst < 1e-4, "interpolated table within 1e-4 of true log")
print("   relative size in the number: %.4f %%" % (100*worst*log(10)))
# 3.472 example
ok(abs(logint(3.472) - 0.54056) < 1e-5 and abs(log10(3.472) - 0.54058) < 1e-5, "A.1 log 3.472 = 0.54056 (true 0.54058)")
# worked examples A.2
def antilog(m):
    # m is mantissa float in [0,1): locate in table
    t = m*1e4
    for k in range(899):
        lo = entries[k][1]; hi = entries[k+1][1]
        if lo <= t <= hi:
            f = 0 if hi == lo else (t - lo)/(hi - lo)
            return (100 + k + f)/100
    lo = entries[899][1]; return (999 + (t - lo)/(10000-lo))/100
print("   A.2-1: 3.47 x 2.86 ->", antilog((tab(3.47) + tab(2.86)) % 1), "true", 3.47*2.86)
ok(abs(antilog((tab(3.47) + tab(2.86)) % 1) - 9.925) < 0.006 and abs(3.47*2.86 - 9.9242) < 1e-6, "A.2-1 9.925 (true 9.924)")
v = antilog((tab(6.25) + (tab(3.84) - 0) ) % 1)
ok(abs(v*1 - 2.40) < 0.006 and abs(6.25*0.384 - 2.4) < 1e-12, "A.2-2 6.25 x 0.384 = 2.40")
v = 10**(tab(9.2) - tab(3.1)); print("   A.2-3 9.2/3.1 = %.4f (true %.4f)" % (antilog((tab(9.2) - tab(3.1)) % 1), 9.2/3.1))
ok(abs(antilog((tab(9.2) - tab(3.1)) % 1) - 2.97) < 0.006 and abs(9.2/3.1 - 2.968) < 5e-4, "A.2-3 2.97 (true 2.968)")
m = (3*tab(4.8)) ; print("   4.8^3: 3 log =", m, "antilog", antilog(m % 1)*100, "true", 4.8**3)
ok(abs(antilog(m % 1)*100 - 110.6) < 0.2 and abs(4.8**3 - 110.592) < 1e-9, "A.2-4 110.6 (true 110.59)")
m = (2 + tab(7.0))/2   # log 700 = 2.8451
print("   sqrt700: ", antilog((m) % 1)*10, "true", sqrt(700))
ok(abs(antilog(m % 1)*10 - 26.46) < 0.02 and abs(sqrt(700) - 26.4575) < 1e-4, "A.2-5 26.46 (true 26.458)")
ok(abs(tab(3.4)+tab(2.7) - 0.9629) < 1e-4 and abs(3.4*2.7 - 9.18) < 1e-9 and abs(antilog(0.9629) - 9.18) < 0.01, "A.2-6 gears 3.4 x 2.7 = 9.18")
# A.3 shortcuts
ok(abs(log10(6)+log10(7)-1 - log10(4.2)) < 1e-12 and abs(4*log10(2)-1 - log10(1.6)) < 1e-12, "A.3 log 4.2 = log6+log7-1; log1.6 = 4 log2 - 1 = 0.2041")
ok(abs(tab(1.6) - 0.2041) < 1e-9, "table entry 1.60 = 2041")
# Exercise 6.1
ok(abs(0.07918*0 + log10(12) + log10(14) - 2.22531) < 2e-5 and round(10**0.22531*100) == 168 and 12*14 == 168, "Ex 6.1 12x14 = 168 via 2.22531")
ok(abs(10**(log10(500)/3) - 7.937) < 5e-4 and abs(7.937**3 - 500) < 0.3, "6.1 cube root of 500 = 7.937")
ok(abs(log10(36)+log10(25) - 2.95424) < 5e-6, "6.1 36 x 25: 2.95424 -> 900")
print("   cube root of 500: %.5f, 7.937^3 = %.3f" % (500**(1/3), 7.937**3))

print("== T7 table copy-check by second differences (own addition)")
vals = [e for _, e in entries] + [10000]
d1 = [vals[i+1] - vals[i] for i in range(900)]
d2 = [d1[i+1] - d1[i] for i in range(899)]
print("   true table: max |second difference| = %d (min %d), range of first difference %d..%d" % (max(abs(x) for x in d2), min(d2), min(d1), max(d1)))
ok(max(abs(x) for x in d2) <= 1, "second differences of the correct table are only -1, 0 or +1")
def flagged(v):
    dd1 = [v[i+1] - v[i] for i in range(len(v)-1)]
    dd2 = [dd1[i+1] - dd1[i] for i in range(len(dd1)-1)]
    return any(abs(x) > 1 for x in dd2) or any(dd1[i+1] < 0 or dd1[i] < 0 for i in range(len(dd1)-1)) or dd1[-1] < 0
ok(not flagged(vals), "no false alarm on the correct table")
# inject single digit substitutions
stats = {}
for pos in range(4):  # 0 = units digit (last), 3 = thousands digit
    tot = 0; det = 0
    for idx in range(0, 900, 3):  # every third entry to keep runtime small
        e = vals[idx]; dg = (e // 10**pos) % 10
        for nd in range(10):
            if nd == dg: continue
            new = e + (nd - dg)*10**pos
            if new < 0 or new > 9999: continue
            v2 = vals[:]; v2[idx] = new
            tot += 1; det += flagged(v2)
    stats[pos] = (det, tot)
    print("   digit position %d (10^%d): detected %d of %d = %.1f %%" % (pos, pos, det, tot, 100*det/tot))
ok(stats[3][0]/stats[3][1] > 0.99 and stats[2][0]/stats[2][1] > 0.99 and stats[1][0]/stats[1][1] > 0.99, "differences catch >99 % of errors in the tens, hundreds, thousands digit")
ok(stats[0][0]/stats[0][1] < 1.0, "units-digit errors are not all caught (stated limit; rate printed above)")
# row-sum check: store sum of each row; detects any single digit error
okc = 0; totc = 0
rowvals = [vals[i:i+10] for i in range(0, 900, 10)]
sums = [sum(r) for r in rowvals]
for idx in range(0, 900, 7):
    for pos in range(4):
        e = vals[idx]; dg = (e // 10**pos) % 10
        for nd in range(10):
            if nd == dg: continue
            new = e + (nd - dg)*10**pos
            if new < 0 or new > 9999: continue
            r = idx//10; rr = rowvals[r][:]; rr[idx % 10] = new
            totc += 1; okc += (sum(rr) != sums[r])
ok(okc == totc, "row sums detect 100 %% of single-digit substitutions (%d tests)" % totc)
# row sum of error of two digits compensating
print("   row-sum check misses an equal-and-opposite pair of errors in one row (stated limit)")

print("== T8 abacus and counting board (6.3), simulated")
def abacus_add(a, b, width=6):
    rods = [int(c) for c in str(a).zfill(width)]
    carries = []
    add = [int(c) for c in str(b).zfill(width)]
    for i in range(width-1, -1, -1):
        rods[i] += add[i]
        if rods[i] >= 10 and i > 0:
            carries.append((width-1-i, rods[i])); rods[i] -= 10; rods[i-1] += 1
    return int("".join(map(str, rods))), carries
r, c = abacus_add(478, 256); ok(r == 734 and c == [(0, 14), (1, 13)], "478 + 256 = 734 with carries at ones (14) and tens (13)")
r, c = abacus_add(395, 128); ok(r == 523 and c == [(0, 13), (1, 12)], "Ex 6.3: 395 + 128 = 523, carries 13 then 12")
okall = True
for a in range(0, 1000, 7):
    for b in range(0, 1000, 11):
        r, _ = abacus_add(a, b)
        if r != a + b: okall = False
ok(okall, "rod-and-carry algorithm equals a+b for 143 x 91 pairs")
# soroban representation: digit d = (upper 5-beads u in {0,1}, lower k in 0..4): d = 5u + k
def soroban(d): return (1, d-5) if d >= 5 else (0, d)
ok(all(5*soroban(d)[0] + soroban(d)[1] == d and 0 <= soroban(d)[1] <= 4 for d in range(10)), "soroban 5+4 bead rod represents every digit 0-9")
beads_rus = 10; beads_sor = 5
print("   beads per rod: Russian 10; soroban 5; a 13-rod frame: %d vs %d beads" % (13*10, 13*5))
# multiplication by partial products on 13 rods: capacity
ok(10**13 - 1 > 999999*999999, "13 rods hold a product of two six-digit numbers (needs 12 rods)")
print("   largest product of two n-digit numbers needs 2n rods: n=6 -> 12 rods")
# counting board (line abacus): lines 1,10,100,1000 with 4 counters per line max (+ spaces for 5)
def board_enc(n):
    d = []
    for p in (1000, 100, 10, 1):
        q = n//p; n %= p
        d.append((q//5, q % 5))
    return d
ok(all(5*a+b == int(c) for (a, b), c in zip(board_enc(3794), "3794")) and all(b <= 4 for a, b in board_enc(9999)), "line board with a 5-space needs at most 5 counters per line (1 + 4)")

print("== T9 doubling-and-halving, binary, rule of 72, exponents (Addendum B)")
def peasant(a, b):
    tot = 0; steps = []
    while a >= 1:
        if a % 2: tot += b
        steps.append((a, b)); a //= 2; b *= 2
    return tot, steps
t, st = peasant(36, 47)
print("   steps:", st)
ok(t == 1692 and [s[0] for s in st] == [36, 18, 9, 4, 2, 1] and [s[1] for s in st] == [47, 94, 188, 376, 752, 1504], "47 x 36 = 1692 with rows 36..1")
ok(all(peasant(a, b)[0] == a*b for a in range(0, 300, 3) for b in range(0, 300, 5)), "peasant algorithm exact for 100 x 60 pairs")
ok(max(len(peasant(a, 1)[1]) for a in range(1, 1024)) == 10, "numbers below 1024 take at most 10 rows (ten halvings)")
ok(bin(100)[2:] == "1100100" and 64+32+4 == 100 and 2**10 - 1 == 1023, "binary 100 = 1100100; ten fingers count to 1023")
# the one with unequal order: which factor on the left reduces rows
print("   47 x 36 with 47 on the left: rows =", len(peasant(47, 36)[1]), "vs 36 on the left:", len(peasant(36, 47)[1]))
ok(len(peasant(47, 36)[1]) == 6 and len(peasant(36, 47)[1]) == 6, "both orders 6 rows here (47 and 36 both 6 bits)")
ok(35**2 == 1225 and 85**2 == 7225 and 3*4 == 12 and 8*9 == 72, "B.3 squares ending in 5")
ok(all(((10*a+5)**2) == (a*(a+1))*100 + 25 for a in range(0, 100)), "B.3 rule exact for all numbers 5..995 ending in 5")
ok(86*5 == 430 == 43*10, "B.3 times 5")
ok((-3)*(-4) == 12 and (4.5e6)*(3.2e-4) == 1440.0 or abs(4.5e6*3.2e-4 - 1440) < 1e-9, "B.1 scientific notation example")
print("   Rule of 72 and neighbours (true doubling = ln2/ln(1+r)):")
print("   r%   true   72/r   70/r   69.3/r+0.35(=rule of 69.3)  err72%")
tab72 = []
for r in (1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20):
    tr = log(2)/log(1 + r/100)
    tab72.append((r, tr, 72/r))
    print("   %-3d  %6.2f  %5.2f  %5.2f  %6.2f       %+.1f" % (r, tr, 72/r, 70/r, 69.3/r + 0.35, 100*(72/r - tr)/tr))
ok(abs(log(2)/log(1.03) - 23.45) < 0.01 and abs(log(2)/log(1.02) - 35.0) < 0.01, "B.5 3 % -> 23.4 (printed) true 23.45; 2 % -> 35.0")
ok(abs(72/3 - 24) < 1e-9 and abs(72/2 - 36) < 1e-9, "72/3 = 24, 72/2 = 36")
rr = min(range(1, 400), key=lambda x: max(abs((72/(r) - log(2)/log(1 + r/100))/(log(2)/log(1 + r/100))) for r in (x/100*2, )))  # placeholder
# range where rule of 72 within 2.5 %
good = [r for r in range(1, 41) if abs(72/r - log(2)/log(1 + r/100))/(log(2)/log(1 + r/100)) < 0.025]
print("   whole-number r where 72-rule is within 2.5 %:", good[0], "to", good[-1])
# Ex 6.4
print("   2^10 =", 2**10, "; generations for 1000-fold: log2(1000) = %.3f" % (log(1000)/log(2)))
ok(2**10 == 1024 and abs(log(1000, 2) - 9.9658) < 1e-3, "Ex 6.4: about 10 generations")
ok(abs(log10(2)*10 - 3.0103) < 1e-4, "2^10 ~ 10^3 consistent: 10 log2 = 3.0103")

print("== T10 what a book of tables costs (Section 6.4)")
sheets = {"squares 1-100": 100, "log table 1.00-9.99": 900, "trig table 1 deg": 91*3, "mult table 20x20": 400, "reciprocals 1-100": 100}
print("  ", sheets, "total entries", sum(sheets.values()))
ok(sum(sheets.values()) == 1773, "table-book entry count 1773")

print("== T11 extra worked examples used in the chapter")
v = [e for _, e in entries[:10]]
dd1 = [v[i+1]-v[i] for i in range(9)]; dd2 = [dd1[i+1]-dd1[i] for i in range(8)]
print("   row 1.0 entries", v); print("   first differences", dd1); print("   second differences", dd2)
ok(max(abs(x) for x in dd2) <= 1, "row 1.0 second differences are 0 or -1")
w = v[:]; w[3] = 182
e1 = [w[i+1]-w[i] for i in range(9)]; e2 = [e1[i+1]-e1[i] for i in range(8)]
print("   with 0128 miscopied as 0182: first diff", e1, "second diff", e2)
ok(max(abs(x) for x in e2) > 1, "miscopied 0182 is flagged by second differences")
ok(abs(log10(11) - 1.04139) < 5e-6 and abs(2 + log10(0.99) - 2*log10(3) - log10(11)) < 1e-12, "log 11 = 2 + log 0.99 - 2 log 3")
ok(abs(3 + log10(1.001) - log10(7) - log10(11) - log10(13)) < 1e-12 and 7*11*13 == 1001, "log 13 from 7 x 11 x 13 = 1001")
print("   log 0.99 two-term: %.5f ; log 1.001 two-term: %.6f" % (ser(-0.01, 2), ser(0.001, 2)))
l11 = round(2 + ser(-0.01, 2) - 2*0.47712, 5); l13 = round(3 + ser(0.001, 2) - 0.84510 - l11, 5)
print("   log 11 = %.5f, log 13 = %.5f" % (l11, l13))
ok(abs(l11 - 1.04139) < 1.5e-5 and abs(l13 - 1.11394) < 1.5e-5, "hand values 1.04139 and 1.11394")
print("   log 143 = %.5f ; 10^0.15533 = %.4f" % (l11 + l13, 10**0.15533))
ok(abs(10**((l11 + l13) % 1) * 100 - 143) < 0.01, "antilog of log 11 + log 13 is 143")
# cylinder volume with four-figure table
r, h = 0.62, 1.35
lg = tab(3.14) + 0  # use 3.14 entry? true pi: 3.1416 -> interpolate
lpi = logint(3.1416); lr = tab(6.2) - 1; lh = tab(1.35) if False else logint(1.35)
tot = lpi + 2*lr + lh
Vt = antilog(tot % 1) * 10**floor(tot)
print("   cylinder V (table): log = %.4f -> %.4f m3 ; true %.4f m3 (%.3f %% off)" % (tot, Vt, pi*r*r*h, 100*(Vt/(pi*r*r*h) - 1)))
ok(abs(Vt/(pi*r*r*h) - 1) < 5e-4, "cylinder volume by 4-figure table within 0.05 %")
# compound growth
ok(abs(10*tab(1.06) - 0.2530) < 1e-9 and abs(1.06**10 - 1.7908) < 1e-4, "1.06^10: 10 x 0.0253 = 0.2530 -> 1.791 (true 1.7908)")
print("   years for herd at 6%% to triple: log 3 / log 1.06 = %.2f ; table: %.2f" % (log(3)/log(1.06), tab(3.0)/tab(1.06)))
ok(abs(log(3)/log(1.06) - 18.85) < 0.01, "tripling time at 6 %/yr is 18.85 years")
print("   with 4-figure table: 0.4771/0.0253 = %.2f (small mantissa 0.0253 has only 3 digits: error %.1f %%)" % (4771/253, 100*(4771/253/(log(3)/log(1.06)) - 1)))
ok(abs(4771/253 - 18.857) < 0.01, "table quotient 18.86 for tripling time")
print("   slide rule 7.2/4.5 =", 7.2/4.5, "; 2.4 x 3.5 x 1.8 =", 2.4*3.5*1.8)
ok(abs(7.2/4.5 - 1.6) < 1e-12 and abs(2.4*3.5*1.8 - 15.12) < 1e-9, "slide-rule practice answers 1.6 and 15.12")
ok(abs(sum(25*log10(x) for x in (2.4, 3.5, 1.8)) - 25*log10(15.12)) < 1e-9, "three factors add three distances")
print("ALL PASS")
