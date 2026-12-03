"""A08 Ch4A calculations: person-days, salvage count, ration fraction, burn-down, crop-loss re-run.
Pure stdlib. Run: python3 review/calc/A08_ration_calc.py > review/calc/A08_ration_calc.out.txt
Inputs are taken from original Vol08 Ch4 (pass 3 addendum s25-s28) and are RE-RUN here, not assumed."""
from datetime import date
RATION = 2400.0           # kcal/person/day planning ration (Vol08 Ch4 s5.1)
WHEAT_KCAL = 3400.0       # kcal/kg, Vol08 Ch4 planning value (not re-verified against primary table this run)
PD_PER_KG = WHEAT_KCAL / RATION   # 1.4167

print("== 1. person-days per kg (kcal/kg / 2400)")
for name, k in [("dry staple 3500", 3500), ("wheat 3400", 3400), ("oil 8840", 8840), ("sugar 3870", 3870),
                ("canned 700", 700), ("canned 400", 400), ("canned 1000", 1000)]:
    print(f"{name:18s} {k/RATION:.3f} pd/kg")

print("\n== 2. salvage example, 100 people")
items = [("dry staples", 6000, 3500), ("canned", 4000, 700), ("oil", 400, 8840), ("sugar", 500, 3870)]
tot = 0
for n, kg, k in items:
    print(f"{n:12s} {kg} kg x {k} = {kg*k/1e6:.3f} M kcal"); tot += kg*k
print(f"total {tot/1e6:.3f} M kcal; person-days {tot/RATION:.0f}")
P = 100
S_pd = tot/RATION
for r in (1.0, 0.85, 0.75, 0.70, 0.60, 0.55):
    print(f"ration {r:.2f}: lasts {S_pd/(r*P):.1f} days")
D = (date(2027,9,1) - date(2026,10,1)).days
print("days 1 Oct -> 1 Sep:", D, "; ration fraction affordable =", round(S_pd/P/D, 4))

print("\n== 3. ration fraction lookup: days-of-food (rows) / days to harvest (cols)")
cols = [335, 300, 270, 240, 210]
print("days_food " + " ".join(f"{c:>6d}" for c in cols))
for df in (100,120,150,180,200,220,240,270,300,335):
    print(f"{df:9d} " + " ".join(f"{100*df/c:5.0f}%" for c in cols))

print("\n== 4. days from first of month to next 1 Sep (non-leap)")
for m, nm in [(10,'Oct'),(11,'Nov'),(12,'Dec'),(1,'Jan'),(2,'Feb'),(3,'Mar'),(4,'Apr'),(5,'May'),(6,'Jun'),(7,'Jul'),(8,'Aug')]:
    y = 2026 if m >= 9 else 2027
    print(nm, (date(2027,9,1)-date(y,m,1)).days)

print("\n== 5. s25.1 reserve re-run (Vol08 Ch4 pass 3)")
res_w = 0.25*(13362*3400 + 3200*3400 + 830*8840)
res_p = 960*3400
print(f"25% weighed foods {res_w/1e6:.3f} M; potato reserve {res_p/1e6:.3f} M; total {(res_w+res_p)/1e6:.3f} M; days @240000 {(res_w+res_p)/240000:.1f}")
print("quarter-year target days", 365/4, " kcal ", 365/4*240000/1e6)

print("\n== 6. s26 crop-loss model re-run")
need = 36500.0  # pd/yr, 100 people x 365
gross = 26085*1.10 + 3567            # field output of stable food incl seed, pd-eq
def stable(L): return 8000 + (gross*(1-L) - 3567)/1.10
def pot(L): return ((22600*(1-L) - 2250)*0.8)*0.3208
def other(L): return 4974*(1-0.6*L)
rows = {}
print("L    stable1Oct pot+other  bal100  bal85  bal70  bal55   breakeven_r")
for L in (0, .10, .20, .25, .30, .40, .50, .60, .70, .75):
    s = stable(L); po = pot(L)+other(L)
    b = [s+po - r*need for r in (1, .85, .70, .55)]
    rstar = (s+po)/need
    print(f"{L:.2f} {s:9.0f} {po:9.0f} " + " ".join(f"{x:7.0f}" for x in b) + f"   {rstar:.3f}")
print("check vs original: 25% -> stable 26755, bal100 -1744, bal85 +3731; 50% -> 19425, -11271, -5796, -321, +5154")
print("kg wheat-eq of 25% @100%:", round(( stable(.25)+pot(.25)+other(.25)-need)/PD_PER_KG))
print("max loss survivable at each ration (solve balance=0, bisect):")
for r in (1, .85, .70, .55):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo+hi)/2
        if stable(mid)+pot(mid)+other(mid) - r*need >= 0: lo = mid
        else: hi = mid
    print(f"ration {r:.2f}: break-even loss {100*lo:.1f}%")

print("\n== 7. scaling: balances are linear in population (model assumption)")
for Pn in (30, 100, 300):
    print(Pn, "people: 25% loss, 100% ration balance pd =", round((stable(.25)+pot(.25)+other(.25)-need)*Pn/100))

print("\n== 8. burn-down line, salvage example")
for r in (1.0, 0.85, 0.70, 0.55):
    print(f"r={r}: stock at day 0,60,120,180,240,335 (pd) =", [round(S_pd - r*P*t) for t in (0,60,120,180,240,335)])
print("r needed to reach day 335:", round(S_pd/(P*335),4))

print("\n== 9. wild food bonus (s28.3)")
deer = 60*1100
print("deer kcal", deer, "deer per village-day", 240000/deer, "50 deer days", 50*deer/240000)
