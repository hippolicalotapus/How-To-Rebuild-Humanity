"""C07 ch 1: independent re-run of the 'cost of each degree' figures quoted in the chapter.
Input: Edmonton International Airport monthly daily-mean normals 1991-2020 as carried in
development/C07 draft D1 section 6.1 (secondary source, [UNVERIFIED] against the climate service).
Method: straight lines between monthly means placed at mid-month, wrapped round the year;
subtract the cooling from every day. Standard library only."""
T = [-12.3, -10.4, -5.3, 3.5, 10.1, 14.1, 16.2, 15.1, 10.3, 3.4, -5.2, -11.0]
ML = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
mid = []; s = 0
for m in ML:
    mid.append(s + m / 2.0); s += m
def daily(d):
    x = d + 0.5
    pts = [(mid[-1] - 365, T[-1])] + list(zip(mid, T)) + [(mid[0] + 365, T[0])]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
def run(dT):
    t = [daily(d) - dT for d in range(365)]
    gdd = sum(max(0, v - 5) for v in t)
    hdd = sum(max(0, 18 - v) for v in t)
    best = cur = 0
    for v in t:
        cur = cur + 1 if v >= 5 else 0
        best = max(best, cur)
    return gdd, hdd, best, max(t)
base = run(0)
print("dT  GDD5  %norm  lost%  HDD18  fuel x  warm days  lost days  warmest")
for dT in [0, 0.5, 1, 2, 3, 4, 6, 8]:
    g, h, n, w = run(dT)
    print(f"{dT:>3} {g:6.0f} {100*g/base[0]:6.1f} {100*(1-g/base[0]):6.1f} {h:6.0f} {h/base[1]:6.3f} {n:6d} {base[2]-n:8d} {w:8.1f}")
# share of the annual mean temperature (in kelvin) that 1 C represents, against share of GDD lost
print("1 C as a share of the absolute annual mean (275.6 K): %.2f %%" % (100/275.6))
print("1 C share of GDD5 lost: %.1f %%" % (100*(1-run(1)[0]/base[0])))
# worked example in section 7: five-year test
normal = [14.8, 15.9, 16.6, 15.2, 16.0]   # five earlier July means from an invented log
recent = [14.1, 13.6, 14.4]               # three recent July means, invented
mn = sum(normal)/len(normal); mr = sum(recent)/len(recent)
print("section 7 example: earlier mean %.2f, lowest earlier %.1f, recent mean %.2f, drop %.2f, recent years below lowest earlier: %d of %d"
      % (mn, min(normal), mr, mn-mr, sum(1 for v in recent if v < min(normal)), len(recent)))
# equivalent height for 1 C at an assumed lapse rate of 6.5 C per 1000 m [UNVERIFIED constant]
for dT in [1, 2, 3, 4]:
    print("dT %d C ~ %d m higher at 6.5 C/km" % (dT, round(dT/6.5*1000, -1)))
# D2 window figures quoted (from review/calc/C07_ch2_crop_gdd_calc.out.txt, not recomputed here)
print("D2 window: 137 -> 127 days = %d days; GDD0 1840 -> 1621 = %d (%.1f %%)" % (137-127, 1840-1621, 100*(1840-1621)/1840))
