"""WATER-003 / WATER-004 independent arithmetic checks. Run: python3 -I water003_checks.py
Pure arithmetic; no source text is parsed. Assumptions are stated inline."""
import math
DROP_ML = 0.05            # assumed standard medical dropper (20 drops/mL); NOT measured
def mgL_from_drops(drops, pct, litres=1.0):
    return drops*DROP_ML*(pct*10.0)/litres   # pct% = pct*10 mg/mL
checks = []
def chk(name, got, want, tol):
    ok = abs(got-want) <= tol
    checks.append(ok); print(("PASS" if ok else "FAIL"), name, round(got,3), "expected", want, "+/-", tol)
# Vol01 1.6.5 bleach table
chk("2 drops/L of 5% bleach (mg/L)", mgL_from_drops(2,5), 5.0, 0.01)
chk("4 drops/L of 5% bleach (mg/L)", mgL_from_drops(4,5), 10.0, 0.01)
# EPA 2 drops/L of 6% for comparison
chk("EPA 2 drops/L of 6% (mg/L)", mgL_from_drops(2,6), 6.0, 0.01)
chk("EPA 8 drops/gal of 6% (mg/L)", mgL_from_drops(8,6,3.78541), 6.34, 0.01)
chk("EPA 6 drops/gal of 8.25% (mg/L)", mgL_from_drops(6,8.25,3.78541), 6.54, 0.01)
# jug capacity: 3.8 L of 5% -> grams chlorine, litres treated
g = 3.8*1000*50/1000
chk("3.8 L 5% bleach chlorine (g)", g, 190.0, 0.01)
chk("jug litres at 2 drops/L", 3800/(2*DROP_ML), 38000, 1)
chk("jug litres at 4 drops/L", 3800/(4*DROP_ML), 19000, 1)
# pool shock stock: 7 g at 65-70% in 1 L
chk("stock mg/L at 65%", 7000*0.65, 4550, 1); chk("stock mg/L at 70%", 7000*0.70, 4900, 1)
chk("dose 10 mL stock/10 L at 65% (mg/L)", 7000*0.65*(10/10000), 4.55, 0.01)
chk("dose 10 mL stock/10 L at 70% (mg/L)", 7000*0.70*(10/10000), 4.90, 0.01)
chk("1 kg 65% pool shock litres at 5 mg/L", 1000*0.65*1000/5, 130000, 1)
# EPA HTH recipe for comparison: ~7 g in 2 gal (7.571 L); 1:100 dilution
chk("EPA HTH stock mg/L at 65% (7 g/7.571 L)", 7000*0.65/7.571, 601, 1)
# Well shock (manuscript 1 L of 5% per 1000 L) vs CDC >100 mg/L
chk("manuscript well shock 1 L/1000 L (mg/L)", 1*50000/1000, 50.0, 0.01)
chk("2 L of 5% per 1000 L (mg/L)", 2*50000/1000, 100.0, 0.01)
chk("2.5 L example in 50 mg/L text implies volume (L)", 2.5*50000/50, 2500, 1)
# CDC Table 1a spot check: 3 m depth, 10 cm casing -> 48 mL
V = math.pi*(0.05**2)*3*1000   # litres
chk("CDC cell 3 m x 10 cm casing water (L)", V, 23.56, 0.01)
chk("CDC 48 mL of 5% in that volume (mg/L)", 48*50/V, 101.9, 0.1)
# Container wash and surface strengths
chk("0.1% from 20 mL of 5% in 1 L (mg/L)", 20*50/1.02, 980, 5)
chk("0.05% from 10 mL/L (mg/L)", 10*50/1.01, 495, 5)
chk("0.5% from 100 mL in 1 L water (mg/L, total vol 1.1 L)", 100*50/1.1, 4545, 1)
chk("0.025% Dakin 5 mL/L (mg/L)", 5*50/1.005, 249, 1)
chk("1:9 of 5% bleach (mg/L)", 50000/10, 5000, 0.01)
# 8% bleach scaling
chk("5/8 scale factor", 5/8, 0.625, 1e-9); chk("2/3 factor (Vol01 text)", 2/3, 0.6667, 1e-3)
print("ALL PASS" if all(checks) else "FAILURES PRESENT", sum(checks), "/", len(checks))
