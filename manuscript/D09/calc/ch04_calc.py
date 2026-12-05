"""D09 ch04 calculations: jigs, fixtures, patterns, gauges. All inputs invented/assumed (marked A#) unless
they restate the baseline v09-c02 (pass 3 section P3.13, Part 3.2-3.3). Run: python3 ch04_calc.py"""
import math
from math import comb, sqrt, radians, tan

print("== A. Batch economics (A1: setup 2 h, run 10 min)")
S, r = 2.0, 10/60
for N in (1, 10, 25, 50, 100, 400):
    print(f"  N {N:4d}: hours per part {S/N + r:5.3f}")
print("  saving 1->10: %.0f %%; 10->100: %.0f %%" % (100*(1-(S/10+r)/(S+r)), 100*(1-(S/100+r)/(S/10+r))))

print("== B. Jig payback (A2: jig J hours, saves d h per part)")
for J, d in ((8, 3/60), (6, 2.5/60), (40, 3/60), (20, 0.5/60)):
    print(f"  jig {J} h, saves {d*60:.1f} min/part: break-even {J/d:6.0f} parts")
print("  with setup of the jig itself each batch (0.25 h), batch of 40, saving 3 min:")
for N in (10, 25, 40, 100):
    extra = 0.25/N; save = 3/60
    print(f"    batch {N}: net saving per part {(save-extra)*60:5.2f} min")

print("== C. Pattern shrink allowance and draft (baseline 1.0 % grey iron, 1.5 % bronze/brass, 1.3 % Al, 2 % steel)")
for m, p in (("grey iron", 1.0), ("bronze", 1.5), ("aluminium", 1.3), ("cast steel", 2.0)):
    print(f"  {m:10s} {p:.1f} %: 200 mm part -> pattern {200*(1+p/100):.2f} mm; 1 m shrink rule is {1000*(1+p/100):.1f} mm long")
print("  machining allowance 3 mm each face on a 200 mm part, grey iron, two faces machined:")
print("   pattern dimension = (200 + 2*3) * 1.01 = %.2f mm" % ((200+6)*1.01))
for deg in (1, 2, 3):
    print(f"  draft {deg} deg: {100*tan(radians(deg)):.2f} mm per 100 mm height; 150 mm deep face moves {150*tan(radians(deg)):.1f} mm")
print("  fillet 3-6 mm radius; wall 6 mm minimum")
print("  two-part pattern weight check (A3: pine 500 kg/m3, grey iron 7000 kg/m3): casting volume 4 L ->")
vol = 0.004
print("   pattern mass %.1f kg; casting mass %.1f kg; sand-to-metal ratio at 8:1 -> %.0f kg sand" % (500*vol*1.03, 7000*vol, 8*7000*vol))

print("== D. Tolerance stack-up (baseline: worst case n*t, RSS t*sqrt(n))")
for n, t in ((4, 0.05), (6, 0.05), (4, 0.03), (3, 0.10)):
    print(f"  n {n} t +/-{t}: worst case +/-{n*t:.3f}, RSS +/-{t*sqrt(n):.3f}")
print("  gap allowed +/-0.15 with n=4, t=0.05: RSS %.3f fits, worst %.3f does not" % (0.05*2, 0.20))
print("  tighten the largest contributor: parts (0.08,0.05,0.05,0.03) RSS = %.3f ; worst = %.3f" % (sqrt(0.08**2+0.05**2+0.05**2+0.03**2), 0.08+0.05+0.05+0.03))
print("  datum change adds one term: measuring from two different faces doubles stack on that dimension")

print("== E. Gauges (baseline: gauge tol ~10 % of part tol; wear allowance ~5 %)")
def gauge(nom, lo, hi):
    T = hi - lo; gt = 0.10*T; wa = 0.05*T
    go_new = hi - wa if False else None
    return T, gt, wa
for name, lo, hi in (("6 mm drill-bush bore 6.00-6.03", 6.00, 6.03), ("M10 major dia 9.80-9.97", 9.80, 9.97), ("shaft 25.000-25.025 (fit)", 25.000, 25.025)):
    T, gt, wa = gauge(0, lo, hi)
    print(f"  {name}: T {T:.3f}; gauge tol +/-{gt/2:.4f} total band {gt:.4f}; wear allowance {wa:.4f}")
print("  plug gauge: GO plug made to LOW limit (min hole) + wear allowance inside tolerance -> e.g. hole 25.000-25.025:")
T = 0.025; gt = 0.1*T; wa = 0.05*T
print(f"   GO plug new: {25.000+wa:.4f} to {25.000+wa+gt:.4f}; wear limit at 25.000; NO-GO plug {25.025-gt:.4f} to 25.0250")
print("   with this wear allowance GO plug may wear by %.4f mm before it passes parts that are too small" % wa)
print("  how often gauge check: wear per 1000 uses A4 0.001 mm -> go-gauge life to use up wear allowance %.0f uses" % (wa/0.001*1000))

print("== F. Sampling (binomial OC curves; baseline plans A, B, C) and first-article rule")
def pacc(n, c, p): return sum(comb(n, k)*p**k*(1-p)**(n-k) for k in range(c+1))
for plan, n, c in (("A 10/0", 10, 0), ("B 20/1", 20, 1), ("C 32/2", 32, 2)):
    print("  plan", plan, " ".join(f"p={p:.2f}:{100*pacc(n,c,p):5.1f}%" for p in (0.01, 0.02, 0.05, 0.10, 0.20)))
print("  two-in-a-row rule: with p=0.05 chance that two consecutive sampled parts both fail = %.4f" % (0.05**2))
print("  with p=0.01, chance in a 100-part run of at least one pair = %.3f" % (1-(1-0.0001)**99))

print("== G. Repetition tooling budget for a hinge plate family (A5 invented): 4 holes 6 mm")
jig_h = 7.0; hinge_hand_min = 9.0; hinge_jig_min = 6.0; batch = 50
saved = (hinge_hand_min - hinge_jig_min)/60
print(f"  jig {jig_h} h, saves {saved*60:.1f} min each; break-even {jig_h/saved:.0f} hinges; 3 batches of {batch} = {3*batch} hinges -> net {3*batch*saved - jig_h:.1f} h gained")
print("  wear life: bush wear A6 0.002 mm per 100 holes; bush bore tolerance 0.03 mm; bore may open 0.01 mm -> replace after %.0f holes" % (0.01/0.002*100))
print("  hole position error allowed +/-0.15 mm with bush clearance 0.03 mm and drill wander A7 0.04 mm: total %.2f" % (0.03/2+0.04+0.05))

print("== H. 3-2-1 location, clamp force check (A8 friction mu 0.2, cutting force 400 N tangential, safety 3)")
F = 400; mu = 0.2; sf = 3
print("  clamp normal force to hold by friction alone: %.0f N; with two clamps each %.0f N" % (sf*F/mu, sf*F/mu/2))
print("  screw clamp (A9 M10, torque 15 N m, k=0.2, d 10 mm): axial force = T/(k d) = %.0f N" % (15/(0.2*0.010)))
print("  so stops, not friction, must resist the cutting force; clamp only holds the part onto the locators")
