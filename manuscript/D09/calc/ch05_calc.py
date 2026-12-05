"""D09 ch05 calculations: reliability, spares and maintenance planning. Inputs invented (A#). Run: python3 ch05_calc.py"""
import math
from math import exp, factorial, log, gamma

def pois_cdf(k, mu): return sum(exp(-mu)*mu**i/factorial(i) for i in range(k+1))
def spares_for(mu, target):
    k = 0
    while pois_cdf(k, mu) < target: k += 1
    return k

print("== A. Failure rate from a machine log (A1 invented log: 14 plain-bearing failures over 52 weeks, 18 bearings, 6 days x 9 h)")
fails = 14; units = 18; hours_per_year = 52*6*9
lam = fails/(units*hours_per_year)
print(f"  unit-hours {units*hours_per_year}; lambda = {lam:.3e} per h; MTBF = {1/lam:.0f} h = {1/lam/(6*9):.0f} working days")
# chi-square-free approximate 90 % interval via Poisson on count (exact via search)
def poisson_ci(k, conf=0.90):
    a = (1-conf)/2
    lo = 0.0
    if k > 0:
        lo = next(m/100 for m in range(1, 100000) if 1-pois_cdf(k-1, m/100) >= a)
    hi = next(m/100 for m in range(1, 100000) if pois_cdf(k, m/100) <= a)
    return lo, hi
lo, hi = poisson_ci(fails)
print(f"  90 % interval on count {fails}: {lo:.1f} to {hi:.1f}; MTBF range {units*hours_per_year/hi:.0f} to {units*hours_per_year/lo:.0f} h")
print("  zero failures in T unit-hours: 90 % upper bound on lambda = 2.303/T (A2 rule of three analogue)")
for T in (1000, 5000, 20000): print(f"    T {T}: lambda <= {2.303/T:.2e}, MTBF >= {T/2.303:.0f} h")

print("== B. Spares holdings (Poisson). Demand over the replenishment lead time = lambda * n_in_service * L")
print("   A3 invented: 18 bearings, lambda per bearing 1/2600 h; lead time to make a new one L; works 54 h/week")
n = 18; lam_b = 1/2600
for Lw in (1, 2, 4, 8, 12):
    mu = lam_b*n*54*Lw
    row = " ".join(f"{int(100*t)}%:{spares_for(mu,t)}" for t in (0.90, 0.95, 0.99))
    print(f"  lead time {Lw:2d} weeks: mean demand {mu:5.2f} -> spares needed for {row}")
print("   other parts (A4 invented lambda per unit-hour): leather belt 1/1800 h x 12; set of cutters 1/150 h x 6; ")
parts = [("flat belt (12 in service)", 12, 1/1800, 3), ("cutter edge (6)", 6, 1/150, 1), ("loose-pulley bush (8)", 8, 1/6000, 8),
         ("belt fastener/lacing (40)", 40, 1/700, 1), ("grindstone (2)", 2, 1/4000, 12), ("fuse/link (30)", 30, 1/3000, 2)]
print("   part, n, lambda, lead weeks -> mean demand, spares at 95 %, 99 %")
for name, n_, l, Lw in parts:
    mu = n_*l*54*Lw
    print(f"   {name:28s} {mu:6.2f}  {spares_for(mu,0.95):3d} {spares_for(mu,0.99):3d}")
print("  reorder point = spares at target level; order a batch when stock falls to that count")
print("  holding cost vs stockout: stockout cost S (lost days), unit cost c; newsvendor-style fractile = S/(S+c)")
for S, c in ((10, 1), (3, 1), (1, 1), (30, 2)):
    print(f"    S {S} c {c}: service level target {S/(S+c):.2f}")

print("== C. Availability and planned stops (A5: MTTR 6 h, MTBF 700 h)")
MTBF, MTTR = 700, 6
print("  availability A = MTBF/(MTBF+MTTR) = %.4f" % (MTBF/(MTBF+MTTR)))
for pm_h in (0.5, 1, 2):
    print(f"  weekly planned stop {pm_h} h on 54 h/week: lost {pm_h/54*100:.1f} % of hours")
print("  if planned work cuts failure rate by 30 %%: new MTBF %.0f, availability %.4f" %(MTBF/0.7, (MTBF/0.7)/(MTBF/0.7+MTTR)))
fail_per_week = 54/MTBF; fail_per_week_new = 54/(MTBF/0.7)
for pm in (0.5, 1, 2):
    loss_old = fail_per_week*MTTR; loss_new = fail_per_week_new*MTTR + pm
    print(f"    pm {pm} h: weekly downtime old {loss_old:.2f} h, new {loss_new:.2f} h ({'better' if loss_new<loss_old else 'worse'})")
print("  a series line of machines each A_i: line availability = product")
for k in (4, 8, 12): print(f"    {k} machines at 0.99: {0.99**k:.3f}; buffer stock turns this into a decoupled line")

print("== D. Weibull and wear-out (A6 invented beta, eta for a leather belt: beta 3.0 eta 1500 h; for random trip failures beta 1)")
def weib_R(t, b, eta): return exp(-(t/eta)**b)
def haz(t, b, eta): return b/eta*(t/eta)**(b-1)
b, eta = 3.0, 1500
print("  mean life = eta*Gamma(1+1/beta) = %.0f h" % (eta*gamma(1+1/b)))
for t in (300, 600, 900, 1200, 1500):
    print(f"   t {t}: R {weib_R(t,b,eta):.3f}; hazard {haz(t,b,eta):.2e} per h")
for R_target in (0.99, 0.95, 0.90):
    t = eta*(-log(R_target))**(1/b)
    print(f"  replace at age giving R {R_target}: {t:.0f} h ({t/54:.1f} weeks)")
print("  age replacement beats run-to-failure when failure costs Cf >> planned cost Cp and beta > 1:")
def cost_rate(T, b, eta, Cp, Cf):
    # expected cost per hour with age replacement at T (numeric integral of R)
    n = 2000; dt = T/n
    ER = sum(weib_R((i+0.5)*dt, b, eta)*dt for i in range(n))
    F = 1-weib_R(T, b, eta)
    return (Cp*(1-F)+Cf*F)/ER
Cp, Cf = 1.0, 8.0
best = min(((cost_rate(T, b, eta, Cp, Cf), T) for T in range(100, 3001, 50)))
print(f"  Cp {Cp} Cf {Cf}: best T {best[1]} h, cost rate {best[0]:.5f}/h; run to failure rate {Cf/(eta*gamma(1+1/b)):.5f}/h")

print("== E. Inspection interval for a condition check (A7: P-F interval; detectable wear starts P, failure F)")
for PF in (4, 8, 12):
    print(f"  P-F {PF} weeks: inspect at most every {PF/2:.1f} weeks (half the P-F) to catch it before failure")
print("  chance of catching in k inspections if each detects with prob q = 0.8, k = PF/interval:")
for k in (1, 2, 3, 4): print(f"    {k} chances: {1-(1-0.8)**k:.3f}")

print("== F. Maintenance labour budget (A8: 30 machines, per-week routine minutes)")
tasks = [("oil points", 30*6), ("belts and guards walk-round", 30*3), ("bearing temp by hand", 18*1), ("cutter/tool check", 30*2), ("log entry", 30*1)]
tot = sum(m for _, m in tasks)
print("  routine minutes per week %d = %.1f h = %.1f %% of one 54 h person-week" % (tot, tot/60, tot/60/54*100))
print("  planned replacement hours per year A9: bearings %d h, belts %d h, shaft realign %d h -> %.0f h" % (14*3, 36*1, 2*8, 14*3+36+16))
