#!/usr/bin/env python3
"""X18 run 2, 2026-12-04. Arithmetic re-check for manuscript/A03/ch01-hygiene-handwashing-disinfectants.md.
Standard library only. Run: python3 review/calc/X18_A03_ch01_verify_20261204.py
"""
import math

ok = True
def check(label, got, printed, tol):
    global ok
    good = abs(got - printed) <= tol
    ok = ok and good
    print(f"  {'OK ' if good else 'BAD'} {label}: computed {got:.2f}, chapter prints {printed}")

print("1. Table 1, parts of water per 1 part bleach = stock/target - 1")
stocks = [3.5, 5, 5.25, 6, 8, 10, 12]
t1 = {0.025: [139, 199, 209, 239, 319, 399, 479], 0.05: [69, 99, 104, 119, 159, 199, 239],
      0.1: [34, 49, 51.5, 59, 79, 99, 119], 0.5: [6, 9, 9.5, 11, 15, 19, 23]}
for tgt, row in t1.items():
    for s, p in zip(stocks, row):
        check(f"{s}% -> {tgt}%", s / tgt - 1, p, 0.01)

print("2. Table 2, mL bleach per litre of finished mix = 1000*target/stock")
t2 = {0.025: [7.1, 5.0, 4.8, 4.2, 3.1, 2.5, 2.1], 0.05: [14.3, 10.0, 9.5, 8.3, 6.2, 5.0, 4.2],
      0.1: [28.6, 20.0, 19.0, 16.7, 12.5, 10.0, 8.3], 0.5: [142.9, 100.0, 95.2, 83.3, 62.5, 50.0, 41.7]}
for tgt, row in t2.items():
    for s, p in zip(stocks, row):
        check(f"{s}% -> {tgt}%", 1000 * tgt / s, p, 0.06)  # 6.25 is printed 6.2, 3.125 as 3.1

print("3. Powder table, g per litre = target/powder*1000")
tp = {0.05: [1.4, 0.8, 0.7], 0.1: [2.9, 1.5, 1.4], 0.5: [14.3, 7.7, 7.1]}
for tgt, row in tp.items():
    for s, p in zip([35, 65, 70], row):
        check(f"{s}% powder -> {tgt}%", tgt / s * 1000, p, 0.06)

print("4. Table 3, mL stock per litre of hand-rub = 1000*target/stock")
t3 = {99.8: [601, 701, 752, 802], 96: [625, 729, 781, 833], 95: [632, 737, 790, 842]}
for s, row in t3.items():
    for tgt, p in zip([60, 70, 75, 80], row):
        check(f"{s}% -> {tgt}%", 1000 * tgt / s, p, 0.6)
check("70% stock -> 60%", 1000 * 60 / 70, 857, 0.6)
print(f"  quick mix 2:1 by volume, ignoring shrinkage: 95% -> {95*2/3:.1f}%, 99% -> {99*2/3:.1f}% (chapter: about 63 to 66%)")

print("5. Section 8.4 and 8.10 figures")
check("100 mL of 5% into a full litre, %", 5 * 100 / 1100, 0.45, 0.005)
check("sick-room day, mL of 5%", 10 * 20 + 2 * 100 + 5 * 10, 450, 0)
check("week, L", 0.45 * 7, 3.2, 0.06)
check("four weeks, L", 0.45 * 28, 12.6, 0.01)
check("20 people x 6 months x 0.1 L", 20 * 6 * 0.1, 12, 0)
check("20 people x 6 months x 0.2 L", 20 * 6 * 0.2, 24, 0)

print("6. What the CDC household mix works out to (5 tablespoons = 1/3 US cup per US gallon; 4 teaspoons per US quart)")
gal, qt, tbsp, tsp = 3785.41, 946.35, 14.787, 4.929
for pct in (5, 5.25, 6, 8.25, 9):
    a = pct * 5 * tbsp / (gal + 5 * tbsp)
    b = pct * 4 * tsp / (qt + 4 * tsp)
    print(f"  {pct}% bleach: gallon recipe {a:.3f}% ({a*1e4:.0f} ppm), quart recipe {b:.3f}%")
print("  -> 0.10 to 0.18 %. The chapter's 0.05 % for routine surface disinfection is half the CDC household strength.")
print("  CDC rodent clean-up: 1.5 cups per gallon, or 1 part to 9:")
for pct in (5, 6, 8.25):
    print(f"  {pct}% bleach, 1 to 9: {pct/10:.2f}%")
print("  MSF cholera: surfaces 0.2% =", 0.2 * 1e4, "ppm; 5% bleach, mL per litre of mix:", 1000 * 0.2 / 5)

print("7. Boiling point of water with height (ICAO standard atmosphere + Antoine equation)")
def pressure_kpa(h):  # troposphere
    return 101.325 * (1 - 2.25577e-5 * h) ** 5.25588
def boil_c(p_kpa):  # Antoine, water, 1 to 100 C, mmHg
    A, B, C = 8.07131, 1730.63, 233.426
    return B / (A - math.log10(p_kpa * 7.50062)) - C
for h in (0, 650, 900, 1000, 1500, 2000):
    print(f"  {h:5d} m: {pressure_kpa(h):6.1f} kPa, boils at {boil_c(pressure_kpa(h)):5.1f} C")
print("  -> 650 to 900 m: about 97.8 to 97.0 C. Chapter's 'about 97 C' holds (weather moves it a few tenths).")

print("8. Old bleach: multiplier = 1/fraction left. If loss were 20 % of label strength a year after the first 6 months")
print("   (one manufacturer's letter of 2003, quoted by Weill Cornell EHS; not a measured law):")
for yrs in (0.5, 1, 1.5, 2, 3):
    left = max(0.0, 1 - 0.2 * max(0, yrs - 0.5))
    print(f"  {yrs} y: {left*100:.0f}% left, multiplier {1/left:.2f}")
print("  -> on that rate 'double' covers a bottle to about 3 years. The rate in a hot shed is unknown, so the rule stays a margin, not a measurement.")

print("9. Temperatures: 130 F =", round((130 - 32) / 1.8, 1), "C; 90 F =", round((90 - 32) / 1.8, 1), "C; 40 F =",
      round((40 - 32) / 1.8, 1), "C; 140 F =", round((140 - 32) / 1.8, 1), "C; 5 F =", round((5 - 32) / 1.8, 1), "C; 6 in =", 6 * 2.54, "cm")
print("10. 14.5 mL of 98% glycerol in 1 L:", round(14.5 * 0.98 / 10, 2), "% (WHO states 1.45 %)")
print("\nALL TABLE CHECKS PASSED" if ok else "\nSOME CHECKS FAILED")
