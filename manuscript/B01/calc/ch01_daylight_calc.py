#!/usr/bin/env python3
"""B01 ch01: daylight by latitude. Task W06, 2026-12-04.
Simple spherical model: sunrise/sunset when the sun's centre is 0.833 deg below
the horizon (refraction + half disc); civil twilight limit 6 deg below.
Declination: delta = 23.44 deg * sin(2*pi*(N-81)/365), N = day of year
(a common approximation, good to about 1 deg of declination).
Not checked against a printed almanac in this run.
"""
import math
EPS = 23.44
def decl(n):
    return EPS * math.sin(2 * math.pi * (n - 81) / 365.0)
def hours(lat, d, alt):
    p, dl = math.radians(lat), math.radians(d)
    c = (math.sin(math.radians(alt)) - math.sin(p) * math.sin(dl)) / (math.cos(p) * math.cos(dl))
    if c >= 1: return 0.0
    if c <= -1: return 24.0
    return 2 * math.degrees(math.acos(c)) / 15.0
def fmt(h):
    if h == 0: return "0"
    if h == 24: return "24"
    m = round(h * 60); return "%d h %02d" % (m // 60, m % 60)
lats = [50, 53, 55, 58, 60, 62, 64, 66, 68, 70, 72, 75, 78, 80]
print("lat | shortest day | usable light shortest day (sun above -6) | longest day | days sun never rises | days sun never sets | days no civil twilight")
for lat in lats:
    dark = sum(1 for n in range(1, 366) if hours(lat, decl(n), -0.833) == 0)
    lit = sum(1 for n in range(1, 366) if hours(lat, decl(n), -0.833) == 24)
    black = sum(1 for n in range(1, 366) if hours(lat, decl(n), -6) == 0)
    print(lat, "|", fmt(hours(lat, -EPS, -0.833)), "|", fmt(hours(lat, -EPS, -6)), "|",
          fmt(hours(lat, EPS, -0.833)), "|", dark, "|", lit, "|", black)
print()
print("Noon sun height above horizon (deg) = 90 - lat + declination")
for lat in lats:
    print(lat, "midwinter %.1f" % (90 - lat - EPS), "equinox %.1f" % (90 - lat), "midsummer %.1f" % (90 - lat + EPS))
print()
print("Worked example lat 68, midwinter: cosH =",
      round((math.sin(math.radians(-0.833)) - math.sin(math.radians(68)) * math.sin(math.radians(-EPS))) /
            (math.cos(math.radians(68)) * math.cos(math.radians(-EPS))), 3))
print("Worked example lat 62, midwinter: cosH =",
      round((math.sin(math.radians(-0.833)) - math.sin(math.radians(62)) * math.sin(math.radians(-EPS))) /
            (math.cos(math.radians(62)) * math.cos(math.radians(-EPS))), 4), fmt(hours(62, -EPS, -0.833)))
# latitude from noon shadow example: stick 100 cm, shadow 173 cm at equinox
a = math.degrees(math.atan(100 / 173.0)); print("stick 100 shadow 173: sun height %.1f, lat at equinox %.1f" % (a, 90 - a))
a = math.degrees(math.atan(100 / 290.0)); print("stick 100 shadow 290: sun height %.1f, lat at equinox %.1f" % (a, 90 - a))
# freezing degree days example and thawing index example
fdd = [(-4,10),(-12,30),(-22,31),(-27,31),(-26,28),(-20,31),(-10,30),(-2,15)]
print("FDD example:", sum(-t*d for t,d in fdd), "days", sum(d for t,d in fdd))
tdd = [(2,15),(7,30),(11,31),(9,31),(3,25)]
print("TDD example:", sum(t*d for t,d in tdd), "days", sum(d for t,d in tdd))
