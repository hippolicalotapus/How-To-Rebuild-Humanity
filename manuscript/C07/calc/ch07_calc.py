"""C07 ch 7: arithmetic for the reserve, rationing, pooling and travel examples. Standard library only.
ASSUMED, not sourced: 2,000 kcal/person/day (community average), 3,400 kcal/kg dry grain, 10 % storage loss per year.
Every household, harvest and distance below is an invented example to show the method."""
c, e, L = 2000, 3400, 0.10
print("== 1. one person, one year")
print("kg grain-equivalent per person-year, no loss: %.1f" % (c*365/e))
print("with 10%% loss: %.1f" % (c*365/e/(1-L)))
print("== 2. reserve S = N c D / (e (1-L))")
def S(N, D, L=L): return N*c*D/(e*(1-L))
print("100 people 365 d: %.0f kg" % S(100, 365))
print("6 people 365 d: %.0f kg" % S(6, 365))
print("24 people 365 d: %.0f kg" % S(24, 365))
print("== 3. Table: reserve for 100 people by deficit-years")
yr = S(100, 365)
for y in [0.3, 0.5, 1.0, 1.6, 2.0, 3.1]:
    print("%.1f  %7.0f kg  %4.0f kg/person  household of 6: %5.0f kg" % (y, y*yr, y*yr/100, y*S(6, 365)))
print("== 4. deficit years from harvest fractions h")
for h in ([0.5, 0.4, 0.6, 0.9], [0.3, 0.2, 0.3, 0.5, 0.7, 0.9]):
    d = sum(1-x for x in h); print(h, "-> %.1f years of need, %.0f kg for 100 people" % (d, d*yr))
print("== 5. multi-year run with loss taken every year on the opening stock")
need = 100*c*365/e     # kg food per year, no loss
def run(S0, h, L, verbose=False):
    s = S0
    for k, x in enumerate(h, 1):
        short = (1-x)*need; loss = L*s
        s2 = s - short - loss
        if verbose: print("  year %d open %6.0f shortfall %6.0f loss %5.0f close %6.0f" % (k, s, short, loss, s2))
        s = s2
        if s < 0: return s
    return s
h = [0.5, 0.4, 0.6, 0.9]
run(38170, h, 0.10, True)
for Lx in (0.10, 0.02):
    lo, hi = 0, 200000
    for _ in range(60):
        mid = (lo+hi)/2
        if run(mid, h, Lx) >= 0: hi = mid
        else: lo = mid
    print("loss %.0f%%: opening store that just lasts the run: %.0f kg (single-loss table value 38170, ratio %.2f)" % (Lx*100, hi, hi/38170))
print("== 6. yearly cost of carrying a reserve R (years of need) = L x R of a year's food")
for R in (0.3, 1.0, 1.6):
    print("R %.1f: at 10%% %.1f %% of a year's food per year; at 2%% %.1f %%" % (R, 100*R*0.10, 100*R*0.02))
print("kg lost per year on a 0.3-year reserve for 100 people at 10%%: %.0f" % (0.10*0.3*yr))
print("fraction left after k years at 10% loss:", [round(0.9**k, 3) for k in (1, 2, 3)])
print("== 7. days of food, ration fraction and the gap (24 people, 2,400 kg, example)")
N, kg = 24, 2400
kcal = kg*e; print("days at full average ration, no loss: %.0f" % (kcal/(N*c)))
usable = kg*(1-L); print("after 10%% loss: %.0f kg, %.0f days" % (usable, usable*e/(N*c)))
for Dh in (150, 200, 300):
    days = usable*e/(N*c)
    print("days to trusted harvest %d: fraction affordable %.2f, short %.0f kg grain-equivalent" % (Dh, days/Dh, max(0, (Dh-days)*N*c/e)))
print("== 8. pooling three households (kg grain, no loss)")
hh = {"A": (4, 600), "B": (5, 200), "C": (3, 1000)}
for k, (n, kgx) in hh.items(): print(k, n, "people", kgx, "kg ->", round(kgx*e/(n*c)), "days")
tn = sum(n for n, _ in hh.values()); tk = sum(k for _, k in hh.values())
print("pooled:", tn, "people", tk, "kg ->", round(tk*e/(tn*c)), "days each")
print("kg moved from C to B to reach pooled days: B needs %.0f kg total, has 200 -> %.0f" % (tk*5/tn, tk*5/tn-200))
print("== 9. need-weighted shares (weights are EXAMPLES for the arithmetic only)")
groups = [("infant", 2, 0.30), ("child 1-4", 3, 0.50), ("child 5-12", 4, 0.70), ("teen", 2, 1.00),
          ("adult", 9, 1.00), ("over 65", 4, 0.85)]
extra_nursing = 2*0.15
ae = sum(n*w for _, n, w in groups) + extra_nursing
print("people", sum(n for _, n, _ in groups), "adult-equivalents %.2f" % ae)
pool = 2160.0; days = 170
per_ae = pool/(ae*days)
print("pool 2,160 kg usable, %d days: %.3f kg per adult-equivalent per day; equal split per head: %.3f kg/day" % (days, per_ae, pool/(24*days)))
for nme, n, w in groups: print("  %-10s %.3f kg/day each, equal split would give %.3f" % (nme, w*per_ae, pool/(24*days)))
print("  nursing adult %.3f" % (1.15*per_ae))
print("== 10. food for a move (example)")
pace, dist, rest = 10, 120, 3
walk = dist/pace; tot = walk+rest
print("walking days %.0f, plus rest %d = %.0f days" % (walk, rest, tot))
kcal_day = 1.25*c
carry = 24*tot*kcal_day/e
print("grain-equivalent for 24 people at 1.25x ration: %.0f kg; with half again for delay: %.0f kg" % (carry, 1.5*carry))
print("turn-back test: food left 6 d, ahead 5 d, back 4 d ->", "go on" if 6 >= 5 else "turn back")
print("turn-back test: food left 4 d, ahead 6 d, back 3 d ->", "go on" if 4 >= 6 else "turn back")
print("== 11. seed: 100 kg/ha x 1 ha x 3 sowings x 1.25 = %.0f kg held outside the count" % (100*3*1.25))
print("== 12. weight-loss check: 60 kg adult losing 6 kg is %.0f %%" % (100*6/60))
