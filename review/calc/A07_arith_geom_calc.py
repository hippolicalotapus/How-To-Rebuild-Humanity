"""A07 Ch1C calculations: arithmetic, algebra, geometry (Vol07 Ch1 Parts 1-3).
Run: python3 review/calc/A07_arith_geom_calc.py   (all assertions must pass; prints the numbers used in the chapter)
'True' values come from Python integer/float/decimal arithmetic, independent of the hand methods described."""
from math import sqrt, pi, sin, cos, acos, radians, degrees, atan2, gcd, floor, isqrt
from fractions import Fraction
from decimal import Decimal, getcontext
import itertools, random

def ok(c, m):
    print(("PASS " if c else "FAIL ") + m)
    if not c:
        raise SystemExit(1)

print("== T1 original worked examples and exercise answers (Parts 1-3)")
ok(47*36 == 1692 and 1692//36 == 47 and 1692 % 36 == 0, "1.2 long multiplication 47x36=1692 and division back")
ok(23*11 == 253 and 99*11 == 1089, "1.2 times-11 rule examples (23x11=253)")
ok(all(sum(map(int, str(9*n))) == 9 for n in range(1, 11)), "1.2 digits of 9x n (n=1..10) sum to 9 (9x10=90)")
ok(Fraction(1, 4)+Fraction(1, 6) == Fraction(5, 12), "1.4 1/4+1/6=5/12")
ok(gcd(18, 48) == 6 and Fraction(18, 48) == Fraction(3, 8), "1.4 gcd(18,48)=6, 18/48=3/8")
ok(Fraction(2, 3)*Fraction(3, 5) == Fraction(2, 5) and Fraction(1, 2)/Fraction(1, 4) == 2, "1.4 2/3x3/5=2/5; 1/2 / 1/4 = 2")
ok([round(x, 3) for x in (1/8, 1/3, 2/3, 3/8)] == [0.125, 0.333, 0.667, 0.375], "1.4 memorised decimals")
ok(20*1//4 == 5 and 20-5 == 15 and 0.15*80 == 12.0, "1.4 mortar 1:3 in 20 buckets = 5+15; 15% of 80 = 12")
ok(abs(3/5*8-4.8) < 1e-12, "1.4 rule of three 3 kg/5 loaves x 8 = 4.8 kg")
# table of squares n,n^2,sqrt,1/n for n=1..20 against original
orig_sq = {1:(1,1.000,1.000),2:(4,1.414,0.500),3:(9,1.732,0.333),4:(16,2.000,0.250),5:(25,2.236,0.200),6:(36,2.449,0.167),
 7:(49,2.646,0.143),8:(64,2.828,0.125),9:(81,3.000,0.111),10:(100,3.162,0.100),11:(121,3.317,0.0909),12:(144,3.464,0.0833),
 13:(169,3.606,0.0769),14:(196,3.742,0.0714),15:(225,3.873,0.0667),16:(256,4.000,0.0625),17:(289,4.123,0.0588),
 18:(324,4.243,0.0556),19:(361,4.359,0.0526),20:(400,4.472,0.0500)}
bad = []
for n, (sq, rt, inv) in orig_sq.items():
    if n*n != sq: bad.append(("sq", n))
    if round(sqrt(n), 3) != rt: bad.append(("sqrt", n, rt, round(sqrt(n), 3)))
    dec = 4 if n >= 11 else 3
    if round(1/n, dec) != inv: bad.append(("inv", n, inv, round(1/n, dec)))
print("   mismatches in original 20-row table:", bad)
ok(not bad, "1.6 all 60 entries of the original table of squares, roots, reciprocals reproduce")
sq = 0; seq = []
for k in range(1, 21):
    sq += 2*k-1; seq.append(sq)
ok(seq == [n*n for n in range(1, 21)], "1.6 squares by adding odd numbers")
ok((30**2-4**2)//4 == 221 == 17*13, "1.6 quarter-square 17x13=221")
ok(63*28 == 1764 and 3000/240 == 12.5 and 1.8*250 == 450 and 450/50 == 9 and 348+579-266 == 661 and (40**2-6**2)//4 == 391 == 23*17,
   "Exercises 1 answers")
ok(5*5-7 == 18 and 40+80+85 == 205, "Exercises 2.1, 2.2")
ok(2*4+3 == 11, "2.1 beam 2x+3=11, x=4")
w = 2; b = 11-4*w
ok(2*w+3*b == 13 and 4*w+b == 11 and b == 3, "2.2 wheat 2, barley 3")
D = 4**2-4*1*(-60)
ok(D == 256 and (-4+16)/2 == 6 and 6*10 == 60, "2.3 garden 6 x 10 = 60 m2")
ok(16+16/4 == 20, "2.4 false position 16+4=20")
ok(2+3 == 5 and 3*3-3*2+0 == 3 and (3**2-5*3+6) == 0 and (2**2-5*2+6) == 0, "Exercises 2.3 roots 2 and 3")
ok(18+18/3 == 24, "Exercises 2.4 answer 18")
ok(0.5*(30+50)*20 == 800, "Exercises 3.1 trapezoid 800 m2")
v = 3.14*0.3**2*0.9
print("   barrel with pi=3.14: %.4f m3 = %.1f L; with true pi: %.1f L" % (v, v*1000, pi*0.09*0.9*1000))
ok(round(v*1000) == 254, "Exercises 3.2 barrel 254 L")
ok(abs(sqrt(25-1.96)-4.8) < 1e-12, "Exercises 3.3 ladder 4.8 m")
ok(abs(9.6*1.5/2.4-6.0) < 1e-12, "Exercises 3.4 pole 6.0 m")
ok(abs(sqrt(180)-13.4164) < 1e-4 and abs(sqrt(5.76+3.24)-3.0) < 1e-12, "3.3 rafter sqrt180=13.4164; brace 3.0 m")
ft = sqrt(180); inch = (ft-13)*12
print("   rafter 13 ft + %.2f in" % inch)
ok(round(degrees(atan2(6, 12)), 1) == 26.6, "3.3 slope 6 in 12 = 26.6 deg")
ok(36*2.0/1.5 == 48.0, "3.4 tower 48 m")
ok(abs(22/7-pi)/pi*100 < 0.041 and abs(355/113-pi)/pi*100 < 1e-5, "3.2 pi approximations: 22/7 error %.4f%%, 355/113 error %.7f%%" % (abs(22/7-pi)/pi*100, abs(355/113-pi)/pi*100))

print("\n== T2 casting out nines: how much does it catch? (exhaustive)")
def dr(n):  # digital root with 9 -> 0 as in the original
    return n % 9
# any error e added to a correct result is invisible iff e % 9 == 0
miss = sum(1 for e in range(1, 90000) if e % 9 == 0)/89999
print("   fraction of random additive errors that pass the nines check: %.4f (1/9 = %.4f)" % (miss, 1/9))
ok(abs(miss-1/9) < 1e-3, "nines misses 1 in 9 random errors")
# adjacent transposition of unequal digits always passes nines; mod 11 always catches it
tot = 0; nines_pass = 0; elev_pass = 0
for n in range(1000, 100000):
    s = str(n)
    for i in range(len(s)-1):
        if s[i] != s[i+1]:
            t = int(s[:i]+s[i+1]+s[i]+s[i+2:])
            tot += 1
            nines_pass += (t % 9 == n % 9)
            elev_pass += (t % 11 == n % 11)
print("   adjacent-digit swaps tested: %d; pass nines: %d; pass elevens: %d" % (tot, nines_pass, elev_pass))
ok(nines_pass == tot and elev_pass == 0, "every adjacent swap passes nines; none passes elevens")
def alt11(n):  # alternating digit sum from the right, +,-,+,...
    s = 0; sign = 1
    for ch in reversed(str(n)):
        s += sign*int(ch); sign = -sign
    return s % 11
ok(all(alt11(n) == n % 11 for n in range(1, 20000)), "alternating digit sum equals n mod 11")
# worked example for the chapter: 47x36 mod 11 and 1962
print("   47x36 check mod 11: 47->%d 36->%d product %d ; 1692->%d ; 1962->%d" % (alt11(47), alt11(36), alt11(47)*alt11(36) % 11, alt11(1692), alt11(1962)))
ok(alt11(47)*alt11(36) % 11 == alt11(1692) and alt11(1962) != alt11(1692), "elevens passes 1692 and rejects 1962")
# combined nines+elevens: miss rate on random errors
random.seed(7)
trials = 200000; m9 = m11 = mboth = 0
for _ in range(trials):
    a = random.randint(100, 999); b = random.randint(100, 999); p = a*b
    e = random.randint(1, 5000)*random.choice((-1, 1))
    q = p+e
    n9 = (q % 9 == p % 9); n11 = (q % 11 == p % 11)
    m9 += n9; m11 += n11; mboth += (n9 and n11)
print("   random-error miss rates over %d trials: nines %.4f, elevens %.4f, both %.4f (theory 1/9=0.1111, 1/11=0.0909, 1/99=0.0101)" % (trials, m9/trials, m11/trials, mboth/trials))
ok(abs(m9/trials-1/9) < 0.01 and abs(mboth/trials-1/99) < 0.005, "combined check misses about 1 in 99")

# decimal-place slip: answer 10x or 0.1x too big. Does elevens see it?
caught=0; tot=0
for n in range(1,5000):
    for wrong in (n*10,):
        tot+=1; caught += (wrong%11 != n%11)
print("   answer 10x too large: nines sees %d of %d, elevens sees %d of %d" % (sum(1 for n in range(1,5000) if (n*10)%9!=n%9), tot, caught, tot))
ok(all((n*10)%9==n%9 for n in range(1,5000)) and caught/tot > 0.9, "decimal shift: invisible to nines, caught by elevens unless n is a multiple of 11")

print("\n== T3 quarter-square table (integer form) and its builder")
q = [n*n//4 for n in range(0, 401)]
ok(all(q[n+1]-q[n] == (n+1)//2 for n in range(0, 400)), "q(n+1)=q(n)+floor((n+1)/2): table built by adding 0,1,1,2,2,3,3...")
ok(all(q[a+b]-q[abs(a-b)] == a*b for a in range(0, 201) for b in range(0, 201) if a+b <= 400), "a x b = q(a+b) - q(a-b) exact for all a,b <= 200")
print("   q(30)-q(4) = %d - %d = %d ; 47x36: q(83)-q(11) = %d - %d = %d" % (q[30], q[4], q[30]-q[4], q[83], q[11], q[83]-q[11]))
ok(q[83]-q[11] == 1692, "47x36 by quarter-squares")
print("   q(n) for n=0..24:", q[:25])
# entries needed
print("   building q to n=400 needs 400 additions; table lets any a,b<=200 multiply with 1 add-up, 2 lookups, 1 subtraction")
# bigger numbers: 347x286 by splitting? plain
ok(q[200] == 10000 and q[400] == 40000, "q(200)=10000, q(400)=40000")

print("\n== T4 Euclid's algorithm and fractions")
def euclid(a, b):
    steps = []
    while b:
        steps.append((a, b, a//b, a % b)); a, b = b, a % b
    return a, steps
g, st = euclid(48, 18)
print("   euclid(48,18):", st, "gcd", g)
ok(g == 6, "gcd 48,18")
g2, st2 = euclid(1692, 36)
ok(g2 == 36, "gcd(1692,36)=36")
g3, st3 = euclid(1071, 462)
print("   euclid(1071,462):", st3, "gcd", g3)
ok(g3 == 21 == gcd(1071, 462), "gcd(1071,462)=21")
# decimal expansions to memorise
for d in (3, 6, 7, 9, 11, 12):
    print("   1/%d = %s" % (d, Decimal(1)/Decimal(d)) if False else "   1/%d = %.7f" % (d, 1/d))
ok(round(1/7, 6) == 0.142857 and round(2/7, 6) == 0.285714, "1/7 = 0.142857 repeating")
cf = []; x = Fraction(pi).limit_denominator(10**12); a, b = x.numerator, x.denominator
for _ in range(6):
    cf.append(a//b); a, b = b, a-(a//b)*b
    if b == 0: break
print("   continued fraction of pi (first 6):", cf)
conv = []; h0, h1, k0, k1 = 1, cf[0], 0, 1
conv.append((h1, k1))
for t in cf[1:]:
    h0, h1 = h1, t*h1+h0; k0, k1 = k1, t*k1+k0; conv.append((h1, k1))
print("   convergents:", conv)
ok(conv[:4] == [(3, 1), (22, 7), (333, 106), (355, 113)], "pi convergents 3, 22/7, 333/106, 355/113")

print("\n== T5 estimation and units/precision")
# error propagation: relative errors add for products
L, W, dL, dW = 30.0, 50.0, 0.1, 0.1
A = L*W; dA = L*dW+W*dL
print("   field %.1f x %.1f m +-%.1f m: area %.0f +- %.0f m2 (%.2f%%)" % (L, W, dL, A, dA, dA/A*100))
ok(abs(dA-8.0) < 1e-9 and abs(dA/A*100-0.5333) < 1e-3, "relative errors add: 0.33%+0.20%=0.53%")
# one decimal place carried too few in a product: 0.15 x 80 with 0.1 vs 0.15
ok(0.15*80 == 12.0 and round(0.1*80) == 8, "percentage rounding trap 15% -> 10% gives 8 not 12")

print("\n== T6 square root by Babylonian averaging")
def bab(N, g, n):
    out = [g]
    for _ in range(n):
        g = (g+N/g)/2; out.append(g)
    return out
for N, g in ((2, 1.5), (180, 13), (50, 7)):
    s = bab(N, g, 4)
    print("   sqrt(%d) from %.1f: %s ; true %.6f" % (N, g, " -> ".join("%.5f" % v for v in s), sqrt(N)))
ok(abs(bab(2, 1.5, 2)[2]-1.41422) < 1e-5 and abs(bab(180, 13, 2)[2]-13.4165) < 1e-4 and abs(bab(50, 7, 1)[1]-7.0714) < 1e-4,
   "original sqrt examples (1.41422, 13.4165, 7.0714)")
# worst-case iterations to 5 correct significant digits (rel err < 5e-6) from nearest-integer guess, N=1..10000
worst = {}
for N in range(1, 10001):
    g = float(max(1, round(sqrt(N))))
    it = 0
    while abs(g-sqrt(N))/sqrt(N) > 5e-6:
        g = (g+N/g)/2; it += 1
    worst[it] = worst.get(it, 0)+1
print("   iterations to 5 sig. digits, guess = nearest integer root (table of squares), N=1..10000:", dict(sorted(worst.items())))
def iters(N):
    g=float(max(1,round(sqrt(N)))); it=0
    while abs(g-sqrt(N))/sqrt(N) > 5e-6:
        g=(g+N/g)/2; it+=1
    return it
three=[N for N in range(1,10001) if iters(N)==3]
print("   N needing 3 iterations:", three)
ok(max(worst) <= 3 and all(N <= 30 for N in three), "at most 3 iterations; 3 only for N<=30 (12 values), 2 or fewer for every N from 31 to 10000")
# bad start: guess 1 for N=10000
n_it = 0; g = 1.0
while abs(g-100)/100 > 5e-6:
    g = (g+10000/g)/2; n_it += 1
print("   bad guess g=1 for sqrt(10000): %d iterations" % n_it)
# error trace showing digits doubling: sqrt(2) from 1.5
g = 1.5; errs = []
for _ in range(4):
    g = (g+2/g)/2; errs.append(abs(g-sqrt(2)))
print("   sqrt(2) abs errors after 1..4 steps:", ["%.2e" % e for e in errs])
ok(errs[1] < errs[0]**2 and errs[2] < errs[1]**2, "error squares each step (digits roughly double)")
# scaling rule for large/small N
print("   scaling: sqrt(0.0018) = sqrt(18)/sqrt(10000)*... use sqrt(18)/100 = %.6f ; true %.6f" % (sqrt(18)/100, sqrt(0.0018)))
ok(abs(sqrt(18)/100-sqrt(0.0018)) < 1e-12, "move decimal point in pairs of places")
# digit-by-digit not required; check Newton cube-root extension for chapter
def cbrt_step(N, g): return (2*g+N/g**2)/3
g = 4.0
for _ in range(3): g = cbrt_step(100, g)
print("   cube root of 100 from 4: %.6f ; true %.6f" % (g, 100**(1/3)))
ok(abs(g-100**(1/3)) < 1e-4, "cube-root average (2g + N/g^2)/3 converges")

print("\n== T7 3-4-5 rope square: sensitivity to measuring error, and the diagonal test")
def apex_angle(a, b, c):  # angle between sides a and b, opposite c
    return degrees(acos((a*a+b*b-c*c)/(2*a*b)))
print("   scale k (m)  sides      worst angle error with +-5 mm on every length")
rows = []
for k in (0.5, 1, 2, 5, 10):
    a, b, c = 3*k, 4*k, 5*k
    e = 0.005
    worst_err = 0
    for sa, sb, sc in itertools.product((-e, e), repeat=3):
        worst_err = max(worst_err, abs(apex_angle(a+sa, b+sb, c+sc)-90))
    rows.append((k, worst_err))
    print("   %5.1f      %g-%g-%g   %.3f deg" % (k, a, b, c, worst_err))
ok(rows[0][1] > rows[-1][1]*10, "20x bigger triangle gives about 20x smaller angle error")
# deviation at distance: angle error x length
for k, w in rows:
    print("   k=%.1f: sideways error at the far end of a 4k line: %.1f mm" % (k, 4*k*1000*radians(w)))
# exact diagonal sensitivity
def diag_diff(a, b, eps_deg):
    th = radians(90+eps_deg)
    d1 = sqrt(a*a+b*b-2*a*b*cos(th)); d2 = sqrt(a*a+b*b+2*a*b*cos(th))
    return abs(d1-d2)
for a, b in ((6, 8), (3, 4), (12, 16), (10, 20)):
    for eps in (0.25, 0.5, 1.0):
        approx = 2*a*b*radians(eps)/sqrt(a*a+b*b)
        print("   rectangle %g x %g m, corner off by %.2f deg: diagonals differ %.1f mm (approx formula %.1f mm)" % (a, b, eps, diag_diff(a, b, eps)*1000, approx*1000))
        ok(abs(diag_diff(a, b, eps)-approx)/approx < 0.01, "  approx 2ab*eps/d within 1%")
# tolerance: diagonal difference allowed for 1:1000 squareness at 12x16
d = diag_diff(12, 16, degrees(0.001))
print("   12x16 m, 1 mm per metre (0.001 rad) squareness error: diagonals differ %.1f mm" % (d*1000))
# primitive triples for rope squares
trip = sorted({tuple(sorted((m*m-n*n, 2*m*n, m*m+n*n))) for m in range(2, 8) for n in range(1, m) if gcd(m, n) == 1 and (m-n) % 2 == 1}, key=lambda t: t[2])
print("   primitive Pythagorean triples (perimeter = rope length):", [(t, sum(t)) for t in trip])
ok(all(t[0]**2+t[1]**2 == t[2]**2 for t in trip), "all triples satisfy a^2+b^2=c^2")
ok((3, 4, 5) in trip and (5, 12, 13) in trip and (8, 15, 17) in trip, "3-4-5, 5-12-13, 8-15-17 found")
# proof by area: (a+b)^2 = c^2 + 4*(ab/2)
ok(all((a+b)**2 == (a*a+b*b)+2*a*b for a in range(1, 30) for b in range(1, 30)), "algebraic identity behind the area proof")
for a, b in ((3, 4), (5, 12), (8, 15)):
    ok((a+b)**2 == (a*a+b*b)+4*(a*b//2), "  (a+b)^2 = c^2 + 4(ab/2) for %d,%d" % (a, b))
# long-rope tape check: 5-12-13 rope length
print("   5-12-13 rope length = 30 spaces; 8-15-17 = 40 spaces; 3-4-5 = 12 spaces; 20-21-29 = 70 spaces")

print("\n== T8 geometry formulas, worked examples")
# Heron
def heron(a, b, c):
    s = (a+b+c)/2; return sqrt(s*(s-a)*(s-b)*(s-c))
ok(abs(heron(13, 14, 15)-84) < 1e-9 and abs(heron(3, 4, 5)-6) < 1e-9, "Heron 13-14-15 = 84; 3-4-5 = 6")
print("   field with sides 52,60,56 paces: area %.1f; sides 130,140,150 m: area %.0f m2 (%.2f ha)" % (heron(52, 56, 60), heron(130, 140, 150), heron(130, 140, 150)/1e4))
ok(abs(heron(130, 140, 150)-8400) < 1e-6, "Heron scale: 8400 m2")
# a heron field: 3 measurements vs height route
print("   triangle b=140 h=? from area 8400 -> h = 2A/b = %.1f m" % (2*8400/140))
# circle: pi by cord, uncertainty
d, C = 0.60, 0.60*pi
for e in (0.001, 0.003, 0.005):
    lo = (C-e)/(d+e); hi = (C+e)/(d-e)
    print("   barrel d=0.600 m, errors +-%.0f mm on C and d: pi between %.4f and %.4f (spread %.2f%%)" % (e*1000, lo, hi, (hi-lo)/pi*100))
# Archimedes polygons: circumscribed/inscribed perimeters per diameter
def archimedes(n_steps):
    a, b = 2*sqrt(3), 3.0  # circumscribed hex and inscribed hex perimeters for radius 1 -> /2 gives pi bounds
    a_c = 4*sqrt(3)/1.0;
    # use side-length half angle: inscribed polygon with side s; n=6: s=1 (R=1)
    out = []; n = 6; s = 1.0
    for _ in range(n_steps):
        ins = n*s/2; circ = n*s/sqrt(4-s*s)  # circumscribed perimeter /2 for R=1: n*tan(pi/n)
        out.append((n, ins, circ))
        s = sqrt(2-sqrt(4-s*s)); n *= 2
    return out
arch = archimedes(5)
for n, i, c_ in arch:
    print("   n=%3d  inscribed %.5f < pi < circumscribed %.5f" % (n, i, c_))
ok(abs(arch[4][1]-3.14103) < 1e-5 and abs(arch[4][2]-3.14271) < 1e-5 and arch[4][1] < pi < arch[4][2], "96-gon bounds 3.1410 < pi < 3.1427")
print("   22/7 = %.5f is above the 96-gon upper bound %.5f by %.5f" % (22/7, arch[4][2], 22/7-arch[4][2]))
# Archimedes' own bound was 3 10/71 < pi < 3 1/7
ok(3+10/71 < pi < 3+1/7, "3 10/71 = %.5f < pi < 22/7 = %.5f" % (3+10/71, 22/7))
# volumes
r, h = 0.3, 0.9
print("   cylinder r=0.3 h=0.9: %.5f m3 = %.1f L" % (pi*r*r*h, pi*r*r*h*1000))
print("   cone r=0.5 h=1.2: %.4f m3; sphere r=0.25: %.4f m3 = %.1f L" % (pi*0.25*1.2/3, 4/3*pi*0.25**3, 4/3*pi*0.25**3*1000))
# grain heap (cone): angle of repose 30 deg? use r=2, h=1.15
print("   conical grain heap base radius 2.0 m, height 1.2 m: %.2f m3" % (pi*4*1.2/3))
# trapezoid and irregular field by offsets (trapezoidal rule): offsets every 10 m
off = [0, 6, 9, 11, 8, 7, 4, 0]
Atrap = sum((off[i]+off[i+1])/2*10 for i in range(len(off)-1))
print("   offsets %s every 10 m: trapezoid area %.0f m2" % (off, Atrap))
# Simpson requires even intervals: use 6 intervals
off6 = off[:7]
Asim = 10/3*(off6[0]+4*(off6[1]+off6[3]+off6[5])+2*(off6[2]+off6[4])+off6[6])
print("   Simpson on first 6 intervals: %.0f m2 ; trapezoid on same: %.0f m2" % (Asim, sum((off6[i]+off6[i+1])/2*10 for i in range(6))))
# check against a circle-segment known: semicircle radius 30, offsets at 5 m steps -> compare
ro = 30; xs = [i*5 for i in range(0, 13)]
offs = [sqrt(max(ro*ro-(x-30)**2, 0)) for x in xs]
Tz = sum((offs[i]+offs[i+1])/2*5 for i in range(12))
Sp = 5/3*(offs[0]+offs[12]+4*sum(offs[1:12:2])+2*sum(offs[2:11:2]))
true = pi*ro*ro/2
print("   half-disc r=30, 12 strips: trapezoid %.1f (err %.2f%%), Simpson %.1f (err %.2f%%), true %.1f" % (Tz, (Tz-true)/true*100, Sp, (Sp-true)/true*100, true))
ok(Tz < Sp <= true and abs(Sp-true)/true < 0.011 and abs(Tz-true)/true < 0.026, "half-disc (worst case: vertical edges): trapezoid -2.5%, Simpson -1.0%, both under true area")

print("\n== T9 quadratics and algebra beyond the original")
def quad(a, b, c):
    D = b*b-4*a*c
    return D, ((-b+sqrt(D))/(2*a), (-b-sqrt(D))/(2*a)) if D >= 0 else None
print("   x^2-5x+6:", quad(1, -5, 6), "  x^2+4x-60:", quad(1, 4, -60))
ok(quad(1, -5, 6)[1] == (3.0, 2.0) and quad(1, 4, -60)[1] == (6.0, -10.0), "original quadratic examples")
ok(quad(1, 2, 5)[1] is None, "negative discriminant: no real root (x^2+2x+5)")
# cancellation trap with 6 significant digits: x^2 - 1000.00x + 1 = 0
getcontext().prec = 5
a, b, c = Decimal(1), Decimal(-1000), Decimal(1)
Dd = b*b-4*a*c; sq = Dd.sqrt()
x_small_naive = (-b-sq)/(2*a); x_large = (-b+sq)/(2*a)
qq = -(b-sq)/2 if b < 0 else -(b+sq)/2
getcontext().prec = 5
x_small_stable = c/x_large
getcontext().prec = 50
true_small = (Decimal(1000)-(Decimal(10**6)-4).sqrt())/2
print("   5-significant-digit arithmetic, x^2-1000x+1=0: small root naive %s, stable (c/large root) %s, true %.8f" % (x_small_naive, x_small_stable, true_small))
ok(abs(Decimal(str(x_small_stable))-true_small)/true_small < Decimal("1e-4") and abs(Decimal(str(x_small_naive))-true_small)/true_small > Decimal("0.1"),
   "naive small root loses all digits; c/x1 keeps them")
# complete the square: x^2+4x-60 -> (x+2)^2=64
ok((6+2)**2 == 64, "completing the square for the garden")
# simultaneous equations: Cramer's rule
def solve2(a1, b1, c1, a2, b2, c2):
    det = a1*b2-a2*b1
    if det == 0: return None
    return ((c1*b2-c2*b1)/det, (a1*c2-a2*c1)/det)
print("   solve 2w+3b=13, 4w+b=11:", solve2(2, 3, 13, 4, 1, 11))
ok(solve2(2, 3, 13, 4, 1, 11) == (2, 3), "Cramer agrees with substitution")
ok(solve2(2, 3, 13, 4, 6, 26) is None, "2w+3b=13 and 4w+6b=26 are the same line: no unique answer")
# nearly parallel: sensitivity of solution to a 1% error in one constant
x0 = solve2(1, 1, 10, 1, 1.01, 10.05)
x1 = solve2(1, 1, 10, 1, 1.01, 10.05*1.01)
print("   nearly-parallel pair: solution %s; with 1%% error in one constant %s" % (x0, x1))
# 3 simultaneous by elimination: tokens example
import numpy as np
M = np.array([[2, 1, 1], [1, 3, 2], [1, 0, 0]], float); y = np.array([4, 5, 1], float)
sol = np.linalg.solve(M, y)
print("   3x3 example solution:", np.round(sol, 6))
# double false position (regula falsi) for f(x)= x^3 + 2x - 100 = 0
f = lambda x: x**3+2*x-100
lo, hi = 4.0, 5.0
hist = []
for i in range(6):
    x = lo-f(lo)*(hi-lo)/(f(hi)-f(lo))
    hist.append(x)
    if f(x) < 0: lo = x
    else: hi = x
print("   double false position for x^3+2x=100:", ["%.5f" % v for v in hist])
root = 4.0
for _ in range(60):
    root = root-f(root)/(3*root*root+2)
ok(abs(hist[-1]-root) < 1e-4, "regula falsi converges to %.6f" % root)
# single false position invalid for non-proportional
print("   single false position on x+3=11 guess 4 -> 7 ; scaled 4x11/7 = %.3f (WRONG, true 8) -> only valid for proportional problems" % (4*11/7))
ok(abs(4*11/7-8) > 0.2, "single false position fails when there is a constant term")

print("\n== T10 similar triangles uncertainty")
def tower(s_stake, h_stake, s_tower): return s_tower*h_stake/s_stake
base = tower(1.5, 2.0, 36)
print("   tower base %.2f ; stake shadow +1 cm: %.2f ; tower shadow +10 cm: %.2f ; stake height +1 cm: %.2f" % (base, tower(1.51, 2.0, 36), tower(1.5, 2.0, 36.1), tower(1.5, 2.01, 36)))
print("   relative sensitivity: 1 cm in 1.5 m shadow = %.2f%% of height" % ((base-tower(1.51, 2.0, 36))/base*100))
ok(abs(base-48) < 1e-9, "tower 48 m")
# shadow ratio error with sun moving: 5 min change in solar altitude of ~0.25 deg/min? ignore -> report ratio drift at 45 deg
for alt in (20, 45, 60):
    for dmin in (1, 5, 10):
        # sun altitude changes ~0.25 deg per minute near noon at equator-ish; rough illustration only
        dA = 0.25*dmin
        r0 = 1/np.tan(np.radians(alt)); r1 = 1/np.tan(np.radians(alt+dA))
        print("   altitude %2d deg, %2d min between the two shadow readings (0.25 deg/min assumed): ratio error %.1f%%" % (alt, dmin, (r0-r1)/r0*100))

print("\n== T12 new exercises for Ch1C (answers used in the chapter)")
ok(135*87 == 11745 and q[222]-q[48] == 11745 and (q[222], q[48]) == (12321, 576), "X2: 135x87 by quarter-squares: q(222)-q(48)=12321-576=11745")
ok(abs(heron(9, 10, 17)-36) < 1e-9, "X4: Heron 9,10,17 -> s=18, area 36")
ok(abs(sqrt(7)-bab(7, 3, 2)[2]) < 1e-3, "X6: sqrt7 from 3: %s true %.6f" % (["%.5f" % v for v in bab(7, 3, 2)], sqrt(7)))
D = 17*17-4*60
ok(D == 49 and (17+7)/2 == 12 and (17-7)/2 == 5 and 2*(12+5) == 34 and 12*5 == 60, "X7: perimeter 34, area 60 -> 12 x 5")
ok(4+2+1 == 7 and 28/7*4 == 16 and 16+8+4 == 28, "X8: false position 16 + 8 + 4 = 28")
print("   X9 rafter run 10 ft rise 7 ft: %.3f ft" % sqrt(149))
ok(abs(sqrt(149)-12.2066) < 1e-3, "X9 rafter 12.207 ft")
# X10: diagonals 15.040 and 14.960 on 9 x 12
a_, b_ = 9, 12; dd = sqrt(a_*a_+b_*b_)
e_rad = dd*(15.040-14.960)/(2*a_*b_)
print("   X10 9x12 m, diagonals 15.040 and 14.960: corner error ~ %.4f rad = %.3f deg (exact solve below)" % (e_rad, degrees(e_rad)))
# exact: find eps so diag difference = 0.080
lo_, hi_ = 0.0, 2.0
for _ in range(60):
    mid = (lo_+hi_)/2
    if diag_diff(a_, b_, mid) < 0.080: lo_ = mid
    else: hi_ = mid
print("   exact solve: %.4f deg" % lo_)
ok(abs(lo_-degrees(e_rad)) < 0.01, "X10 approximation agrees with exact solve")
ok(2.5 == 5*0.5 and 6.0 == 12*0.5 and 6.5 == 13*0.5, "X3: 5-12-13 with 0.5 m spaces -> 2.5, 6, 6.5 m legs, rope 15 m")

print("\n== T11 rafter and slope (cross-check original)")
for rise in (3, 4, 6, 8, 12):
    L = sqrt(144+rise**2)
    print("   rise %2d in 12: rafter factor %.4f, angle %.2f deg, 12 ft run -> %.3f ft" % (rise, L/12, degrees(atan2(rise, 12)), L))
print("\nALL CHECKS PASSED")
