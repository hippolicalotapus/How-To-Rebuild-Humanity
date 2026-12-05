"""C02 ch08 arithmetic. Run: python3 ch08_calc.py
All care inputs are ASSUMED (see chapter). Re-run 2026-12-05."""
import math

# 1 Care load, N=300, R=2.5 (final size by fixed-point iteration)
z = 0.0
for _ in range(500):
    z = 1 - math.exp(-2.5 * (z if z else 1.0))
N, f, dur, hpd = 300, 0.20, 7, 3
ill = N * z; beds = ill * f; bd = beds * dur; nh = bd * hpd
print(f"z={z:.3f} ill={ill:.0f} bed-care patients={beds:.1f} bed-days={bd:.0f} nurse-h={nh:.0f} 8h-shifts={nh/8:.0f}")

# 2 Peak beds from peak infectious (D1 Table 4, N=300): R=2 -> 26.4, R=3 -> 50.6
for R, pk in ((2, 26.4), (3, 50.6)):
    b = pk * f
    print(f"R={R}: peak infectious {pk} -> peak beds {b:.1f}; nurse-h/day {b*hpd:.1f}")

# 3 Rota for a peak of 10 beds: 3 h per bed-patient per day
peak_beds = 10
need_h = peak_beds * hpd
work_h_per_carer_day = 6      # assumed hands-on hours per carer per working day
work_days_per_week = 5        # assumed (2 rest days)
carers_working = math.ceil(need_h / work_h_per_carer_day * 7 / work_days_per_week)
print(f"peak {peak_beds} beds -> {need_h} nurse-h/day -> carers on roster {carers_working} (before illness reserve)")
for lost in (0.25, 0.5):
    print(f"  if {lost:.0%} of the roster is itself ill: need {math.ceil(carers_working/(1-lost))} trained")

# 4 Fluids: ORS per patient and per ward. Adult planning 3 L/day (ASSUMED)
for n in (3, 5, 10):
    L = n * 3
    sugar_g = L * 6 * 4.5      # 6 level tsp/L, 4-5 g a tsp (A03 draft, unverified)
    salt_g = L * 0.5 * 5.5     # half tsp/L, 5-6 g a tsp
    print(f"{n} adults x 3 L = {L} L/day; sugar about {sugar_g:.0f} g, salt about {salt_g:.0f} g")
# Batch table
for L in (1, 5, 10, 20):
    print(f"batch {L} L: sugar {6*L} level tsp, salt {0.5*L:g} level tsp")

# 5 Plan-B style quantity by weight (75 mL/kg over 4 h) (UNVERIFIED teaching figure)
for w in (4, 6, 8, 10, 12, 15, 20, 30, 40, 50, 60, 70):
    t = 75 * w
    print(f"{w} kg: {t} mL in 4 h, {t/4:.0f} mL/h, {t/16:.0f} mL per 15 min")

# 6 Maintenance fluid by weight (Holliday-Segar): 100/kg first 10, 50/kg next 10, 20/kg after
def hs(w):
    return 100*min(w,10) + 50*max(0,min(w,20)-10) + 20*max(0,w-20)
for w in (5, 10, 15, 20, 30, 60):
    print(f"maintenance {w} kg: {hs(w)} mL/day")
# Weight from age 1-10: 2*(age+4)
for a in (1, 3, 5, 8, 10):
    print(f"age {a}: est weight {2*(a+4)} kg")

# 7 Spoon-by-spoon small-volume giving for a child: 8 kg, 150 mL/h -> mL per 5 min, teaspoons (5 mL)
print("150 mL/h =", 150/12, "mL per 5 min =", 150/12/5, "teaspoons per 5 min")

# 8 Bleach 0.5% from 5% : mL per litre; and 0.05%
for stock in (5.0, 3.5):
    for want in (0.05, 0.1, 0.5):
        print(f"stock {stock}% -> {want}%: {1000/(stock/want):.1f} mL per litre")

# 9 Linen: sheets/day for 10 bed patients, 2 changes per day (ASSUMED) and wash water at 10 L/kg? (assumed 5 kg per load)
sheets = 10 * 2
print("soiled items per day (10 beds, 2 changes):", sheets, "-> loads at 8 items:", math.ceil(sheets/8))

# 10 Temperature conversion check
for c in (37.0, 38.0, 39.0, 40.0):
    print(f"{c} C = {c*9/5+32:.1f} F")

# 11 Observation frequency: obs per 24 h at every 4 h by day (6 am to 10 pm) + 2 nights = ?
times = list(range(6, 23, 4))
print("day checks at 4-hourly:", times)

# 12 Carer rest: 12 h on / 12 h off vs 6 h shifts; 4 shifts of 6 h per day
print("shifts per day at 6 h:", 24/6, "; carers per shift for 10 beds:", math.ceil(peak_beds*hpd/24*1.0))
