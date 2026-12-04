#!/usr/bin/env python3
"""X18 verifier, run 1 (2026-12-04). Arithmetic behind the pre-verified
safety-critical figures logged in registers/VERIFICATION-LOG.md.
Source values are quoted from the pages named in that log; everything
else here is plain arithmetic. Standard library only."""

GAL_L = 3.785411784      # US gallon in litres
QT_L = GAL_L / 4
IN_CM = 2.54
FT_M = 0.3048

print("== 1. Chlorine dose from bleach drops (free chlorine taken as % w/v of NaOCl label strength) ==")
# Drop size is not stated by EPA; CDC equates 8 drops with 1/2 mL and 2 drops with 0.1 mL.
for drop_ml in (0.05, 0.0625):
    print(f" drop = {drop_ml} mL")
    for label, pct, drops, vol in (
        ("EPA 6%   8 drops / US gal", 6.0, 8, GAL_L),
        ("EPA 8.25% 6 drops / US gal", 8.25, 6, GAL_L),
        ("EPA 6%   2 drops / litre", 6.0, 2, 1.0),
        ("EPA 8.25% 2 drops / litre", 8.25, 2, 1.0),
        ("draft 5.25% 2 drops / litre", 5.25, 2, 1.0),
        ("draft 5.25% 4 drops / litre (cloudy/cold)", 5.25, 4, 1.0),
    ):
        mg = drops * drop_ml * pct * 10.0   # 1 mL of p% w/v = p*10 mg
        print(f"   {label:42s} {mg/vol:5.1f} mg/L")
print(" CDC by volume: 0.1 mL per litre and 0.5 mL per US gallon of 5%-9% bleach")
for pct in (5.0, 9.0):
    print(f"   {pct}%: {0.1*pct*10:4.1f} mg/L per litre rule; {0.5*pct*10/GAL_L:4.1f} mg/L per gallon rule")
print(" CDC 1% bleach: 0.5 mL per litre =", 0.5*1.0*10, "mg/L; 2.5 mL per gallon =", round(2.5*10/GAL_L, 1), "mg/L")
print(" 1 US quart =", round(QT_L, 3), "L, so 'per quart or litre' differs by", round((1/QT_L-1)*100, 1), "%")

print("\n== 2. Boiling altitude thresholds ==")
for ft in (5000, 6500):
    print(f"   {ft} ft = {ft*FT_M:.0f} m")
print("   EPA prints '5,000 feet (1,000 meters)'; 1,000 m =", round(1000/FT_M), "ft. The two halves do not agree.")

print("\n== 3. Adult pain-relief daily totals ==")
for name, mg, n in (("ibuprofen 200 mg label max 6 in 24 h", 200, 6),
                    ("ibuprofen 400 mg x 3", 400, 3),
                    ("ibuprofen 400 mg every 6 h (x 4)", 400, 4),
                    ("acetaminophen 500 mg label max 6 in 24 h", 500, 6),
                    ("acetaminophen 1,000 mg x 3", 1000, 3),
                    ("acetaminophen 1,000 mg every 6 h (x 4)", 1000, 4)):
    print(f"   {name:45s} = {mg*n:5d} mg/24 h")
print("   Label limits read: ibuprofen 1,200 mg; acetaminophen 3,000 mg (label warns of liver damage above 4,000 mg).")
assert 400*3 <= 1200 and 1000*3 <= 3000 and 400*4 > 1200 and 1000*4 > 3000

print("\n== 4. Potassium iodide (FDA) ==")
ki = (("adults 18+ and pregnant or breastfeeding", 130), ("over 3 to 18 years", 65),
      ("over 1 month to 3 years", 32), ("birth to 1 month", 16))
for who, mg in ki:
    print(f"   {who:42s} {mg:4d} mg = {mg/130:.3f} of a 130 mg tablet, {mg/65:.2f} of a 65 mg tablet")
print("   Iodine content of KI = 126.90/166.00 =", round(126.90/166.00*100, 1), "% (130 mg KI is about", round(130*126.90/166.00), "mg iodine)")

print("\n== 5. Ice thickness (Minnesota DNR, new clear ice), inches to cm ==")
ice = (("stay off below", 4, 4), ("on foot", 4, 4), ("snowmobile or small ATV", 5, 7),
       ("side-by-side ATV", 7, 8), ("small car or SUV", 9, 10), ("medium SUV or small truck", 11, 12),
       ("medium truck", 13, 13), ("heavy-duty truck", 16, 17), ("heavy truck with wheelhouse", 20, 20))
for what, lo, hi in ice:
    a, b = lo*IN_CM, hi*IN_CM
    rng = f"{a:.0f} cm" if lo == hi else f"{a:.0f}-{b:.0f} cm"
    print(f"   {what:30s} {lo}-{hi} in = {rng:10s} | white ice (double): {2*a:.0f}{'' if lo==hi else '-%.0f' % (2*b)} cm")
print("   'White ice half as strong, double the thickness' is the same statement as the draft's half-credit rule:")
print("   effective clear thickness = clear + 0.5 * white.")

print("\n== 6. Canning altitude bands (feet to metres) ==")
for ft in (1000, 2000, 3000, 4000, 6000, 8000):
    print(f"   {ft} ft = {ft*FT_M:.0f} m")
print("   Central Alberta 650-1,000 m =", round(650/FT_M), "to", round(1000/FT_M), "ft: never the sea-level column.")
print("   Boiling-water canner: +5 min up to 914 m, +10 min above it. Dial gauge 12 lb. Weighted gauge 15 lb.")
