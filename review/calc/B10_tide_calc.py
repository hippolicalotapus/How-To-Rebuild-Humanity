"""B10 Ch1 tide timing and height checks. Run: python3 review/calc/B10_tide_calc.py
All results quoted in development/B10/B10-ch1-*.md come from this script."""
import math, datetime as dt

# --- 1. Lunar day and tide period (derived; compare NOAA: 24 h 50 min, 12 h 25 min)
SYN = 29.530588861          # mean synodic month, days (standard astronomical value, UNVERIFIED here, see ch s20)
SID = 27.321661547          # mean sidereal month, days (same)
# Moon returns to the same meridian after one synodic-style catch-up: day * SYN/(SYN-1)
lunar_day_h = 24 * SYN / (SYN - 1)
SID_DAY = 23.934469592              # sidereal day h (standard value, UNVERIFIED here); cross-check below
lunar_day_alt = SID_DAY / (1 - 1 / SID)
lunar_day_min = (lunar_day_h - 24) * 60
tide_period_h = lunar_day_h / 2
print("lunar day h", round(lunar_day_h, 4), "= 24 h +", round(lunar_day_min, 2), "min")
print("tide period h", round(tide_period_h, 4), "=", int(tide_period_h), "h", round((tide_period_h % 1) * 60, 1), "min")
print("half period (LW->HW) min", round(tide_period_h * 30, 1))
# alt check: synodic month vs lunar day: lunar day = 24h*SYN/(SYN-1) is for Moon-vs-SUN => 
print("cross-check via sidereal day and sidereal month:", round(lunar_day_alt, 4), "h")

# --- 2. Moon age from reference new moon
REF_NEW = dt.datetime(2026, 12, 9, 0, 51)    # nightskytoday.com, 2026-12-03 (single secondary source)
def moon_age(d):
    x = ((d - REF_NEW).total_seconds() / 86400) % SYN
    return x
for d in [dt.datetime(2026, 12, 3, 12), dt.datetime(2026, 12, 9, 12), dt.datetime(2026, 12, 17, 0), dt.datetime(2026, 12, 24, 12)]:
    print("age", d, round(moon_age(d), 2))
# consistency check using a RECALLED (unverified) earlier new moon 2024-12-01 06:21 UTC
prev = dt.datetime(2024, 12, 1, 6, 21)
n = (REF_NEW - prev).total_seconds() / 86400 / SYN
print("lunations between recalled 2024-12-01 and 2026-12-09:", round(n, 3), "residual days", round((n - round(n)) * SYN, 2))

# --- 3. Moon transit and high-water time
def transit_clock(age_days):          # local mean solar time of Moon's meridian crossing, hours (0-24 wrap)
    return (12 + age_days * lunar_day_min / 60) % 24
def hm(h):
    h = h % 24
    return "%02d:%02d" % (int(h), round((h % 1) * 60) % 60 if round((h % 1) * 60) < 60 else 0)
print("Moon transit by age (days):")
for a in [0, 1, 3.7, 7.4, 11.1, 14.8, 18.5, 22.1, 25.8]:
    print(" age", a, "transit", hm(transit_clock(a)), "(upper); lower", hm(transit_clock(a) + 12.0 + 0.2103))
# HW = transit + interval (lunitidal / 'high water interval'). Example: interval 4.5 h
interval = 4.5
for a in [0, 7.4, 14.8]:
    t1 = transit_clock(a) + interval
    print("age", a, "HW1", hm(t1), "HW2", hm(t1 + tide_period_h))

# --- 4. Daily advance table
t0 = 14 + 10 / 60       # HW at 14:10 on day 0
print("HW times from 14:10 day 0 (two per day):")
t = t0
for k in range(8):
    day = int(t // 24)
    print(" k", k, "day", day, hm(t))
    t += tide_period_h
# next day, same tide: +50.47 min
print("same-tide advance per day (min):", round(lunar_day_min, 2))
# seven-day drift
print("7-day drift min", round(7 * lunar_day_min, 1), "h", round(7 * lunar_day_min / 60, 2))

# --- 5. Rule of twelfths vs cosine
R = 3.6   # m range
hrs = 6.2103  # half period h
print("Rule of twelfths vs cosine (fraction of range risen):")
maxerr = 0
for k in range(7):
    r12 = [0, 1, 3, 6, 9, 11, 12][k] / 12
    cs = (1 - math.cos(math.pi * k / 6)) / 2
    maxerr = max(maxerr, abs(r12 - cs))
    print(" step", k, "t=%.2f h" % (k * hrs / 6), "twelfths %.4f" % r12, "cosine %.4f" % cs, "diff %.4f" % (r12 - cs),
          "r12 %.2f m cos %.2f m" % (r12 * R, cs * R))
print("max abs diff fraction", round(maxerr, 4), "x 3.6 m =", round(maxerr * R, 3), "m")

# --- 6. Causeway window (cosine model). LW 0.5 m at 06:00 -> HW 4.1 m, half period 6.2103 h
LW, HWh, tLW = 0.5, 4.1, 6.0
rng = HWh - LW
half = tide_period_h / 2
def height(t):     # t hours, clock; falling/rising cos model around LW at tLW
    return LW + rng * (1 - math.cos(math.pi * (t - tLW) / half)) / 2
sill = 1.8; margin = 0.3; limit = sill - margin   # water depth on sill must be 0 => stay below sill - margin
# find times when height = limit on rising and falling flank
frac = (limit - LW) / rng
ang = math.acos(1 - 2 * frac)
# window centred on LW: from previous falling crossing to rising crossing: tLW +- ang*half/pi
w_start = tLW - ang * half / math.pi
w_end = tLW + ang * half / math.pi
print("limit height m", limit, "frac", round(frac, 4), "half-window h", round(ang * half / math.pi, 3),
      "window", hm(w_start), "-", hm(w_end), "length h", round(2 * ang * half / math.pi, 2))
# with 60 min safety time each end
print("usable with 60 min margin each end:", hm(w_start + 1), "-", hm(w_end - 1), "length h", round(2 * ang * half / math.pi - 2, 2))
# rule of twelfths estimate of same
print("heights hourly by cosine from LW 06:00:")
for h in range(0, 8):
    print(" ", hm(tLW + h), round(height(tLW + h), 2))
# crossing speed example: 1.5 km at 4 km/h
print("1.5 km at 4 km/h = %.0f min" % (1.5 / 4 * 60), "; at 2.5 km/h = %.0f min" % (1.5 / 2.5 * 60))

# --- 7. Inverse barometer
rho, g = 1025, 9.81
per_hPa = 100 / (rho * g)
print("inverse barometer m per hPa", round(per_hPa, 5), "; 1013.25 -> 980 hPa:", round((1013.25 - 980) * per_hPa, 3), "m;  -> 960:", round((1013.25 - 960) * per_hPa, 3), "m")

# --- 8. Tide pole calibration: from two observed HW times estimate daily lag
obs = [(0, 14 + 10 / 60), (3, 16 + 38 / 60)]   # HW observed: day0 14:10, day3 16:38
lag = (obs[1][1] - obs[0][1]) * 60 / 3
print("observed daily lag min/day", round(lag, 1), "(expected ~%.1f)" % lunar_day_min)
# spring/neap spacing: half a synodic month
print("spring to spring days", round(SYN / 2, 2))
