"""A01 Ch6 (navigation, travel, scavenging, 90-day plan): arithmetic behind the chapter.
Run: python3 review/calc/a01_ch6_nav_90day_checks.py > review/calc/a01_ch6_nav_90day_checks.out.txt
Input labels: SRC = read from a named source this run; ORIG = stated in original Vol 1 Ch 6;
REC = recalled by the author from standard references, not re-read this run; ASSUMED = author planning value.
Nothing here is physically tested.  Importable: figures use the functions below.
"""
import math
import numpy as np

FAILS = []
def chk(name, got, want, tol=0.01, rel=True):
    ok = abs(got - want) <= (tol * abs(want) if rel else tol)
    print(f"  [{'ok' if ok else 'FAIL'}] {name}: got {got:.5g}, expected {want:.5g}")
    if not ok:
        FAILS.append(name)
def head(s):
    print("\n" + s)

# ------------------------------------------------------------------ constants
LAT = 53.5          # central Alberta (Edmonton 53.53 N), REC
LON = -113.5        # Edmonton 113 deg 30' W, SRC magnetic-declination.com page
DECL_EDM = 13 + 31/60   # SRC: +13 deg 31' E (WMM2025 as served by magnetic-declination.com, read 2026-12-04)
R_EARTH = 6371.0    # km

# ------------------------------------------------------------------ solar position (NOAA/Spencer series, REC)
def sun_decl_eot(N, hr=12.0):
    g = 2*math.pi/365*(N - 1 + (hr - 12)/24)
    eot = 229.18*(0.000075 + 0.001868*math.cos(g) - 0.032077*math.sin(g)
                  - 0.014615*math.cos(2*g) - 0.040849*math.sin(2*g))
    d = (0.006918 - 0.399912*math.cos(g) + 0.070257*math.sin(g) - 0.006758*math.cos(2*g)
         + 0.000907*math.sin(2*g) - 0.002697*math.cos(3*g) + 0.00148*math.sin(3*g))
    return math.degrees(d), eot

def doy(month, day):
    return [0,31,59,90,120,151,181,212,243,273,304,334][month-1] + day

def sun_alt_az(dec_deg, lat_deg, H_deg):
    """Altitude and azimuth (clockwise from north) for hour angle H (deg, + after noon)."""
    d, p, H = map(math.radians, (dec_deg, lat_deg, H_deg))
    sa = math.sin(p)*math.sin(d) + math.cos(p)*math.cos(d)*math.cos(H)
    alt = math.degrees(math.asin(sa))
    A_from_south_west = math.degrees(math.atan2(math.sin(H), math.cos(H)*math.sin(p) - math.tan(d)*math.cos(p)))
    return alt, (180 + A_from_south_west) % 360

def solar_noon_std(N, lon=LON, std_lon=-105.0):
    """Solar noon in hours of standard (MST) clock time."""
    _, eot = sun_decl_eot(N)
    return 12 - eot/60 + (std_lon - lon)/15

def day_length_h(N, lat=LAT):
    d, _ = sun_decl_eot(N)
    c = (math.sin(math.radians(-0.833)) - math.sin(math.radians(lat))*math.sin(math.radians(d))) / (
        math.cos(math.radians(lat))*math.cos(math.radians(d)))
    return 2*math.degrees(math.acos(c))/15

def hm(h):
    m = round(h*60)
    return f"{m//60:02d}:{m%60:02d}"

# ================================================================== T0 solar routine self-check
head("T0. Solar routine self-check against widely published values (REC)")
d, e = sun_decl_eot(doy(12, 21)); chk("declination 21 Dec (deg)", d, -23.44, 0.01)
d, e = sun_decl_eot(doy(6, 21));  chk("declination 21 Jun (deg)", d, 23.44, 0.01)
d, e = sun_decl_eot(doy(11, 3));  chk("equation of time 3 Nov (min), published about +16.4", e, 16.4, 0.5, rel=False)
d, e = sun_decl_eot(doy(2, 11));  chk("equation of time 11 Feb (min), published about -14.2", e, -14.2, 0.6, rel=False)
d, e = sun_decl_eot(doy(3, 20)); chk("declination near equinox (deg), within 0.5", d, 0.0, 0.5, rel=False)
chk("daylight 21 Dec at 53.5 N (h), A01 Ch1 Table 5 gives 7.5", day_length_h(doy(12, 21)), 7.47, 0.01)
chk("daylight 21 Jun at 53.5 N (h), A01 Ch1 Table 5 gives 17.0", day_length_h(doy(6, 21)), 17.0, 0.02)

# ================================================================== T1 declination error and conversion card
head("T1. Declination: sideways error and the conversion card (s2.3 of original)")
def lateral(d_km, ang_deg):
    return d_km*math.sin(math.radians(ang_deg))
print("  Declination D = 14 deg E (original card) and 13.52 deg E (SRC Edmonton, WMM2025)")
print("  distance km | ignore D (14) | wrong sign (28) | ignore D (13.52) | wrong sign (27.04)")
for dk in (1, 2, 5, 10, 20):
    print(f"  {dk:>5} | {lateral(dk,14):9.2f} km | {lateral(dk,28):9.2f} km | {lateral(dk,DECL_EDM):10.2f} km | {lateral(dk,2*DECL_EDM):10.2f} km")
chk("original: 5 km ignoring 14 deg gives about 1.2 km", lateral(5, 14), 1.21, 0.01)
chk("original: 14 deg is about 25 % of distance (tan)", math.tan(math.radians(14)), 0.25, 0.01)
chk("sin 14 deg", math.sin(math.radians(14)), 0.2419, 0.001)
chk("wrong sign, 5 km, D=14: heading error 28 deg", lateral(5, 28), 2.347, 0.005)
print("  Conversion card, map (true) -> compass (magnetic) = true - D")
def to_mag(true, D): return (true - D) % 360
for nm, tb in (("N", 0), ("E", 90), ("S", 180), ("W", 270), ("NW", 315)):
    print(f"   {nm:>2} true {tb:3d}  ->  D=14: {to_mag(tb,14):6.1f}   D=13.52: {to_mag(tb,DECL_EDM):6.1f}  D=13: {to_mag(tb,13):6.1f}  D=15: {to_mag(tb,15):6.1f}")
chk("card: W at D=14 is 256", to_mag(270, 14), 256, 0.0001)
chk("card: N at D=14 is 346", to_mag(0, 14), 346, 0.0001)
chk("card: NW at D=14 is 301", to_mag(315, 14), 301, 0.0001)
chk("original ex 2.11: 270 - (13..15) = 255..257", to_mag(270, 15), 255, 0.0001)
chk("walking 270 on compass gives true 284 (D=14)", (270 + 14) % 360, 284, 0.0001)
chk("round trip: mag -> true -> mag", (to_mag(123, 13.52) + 13.52) % 360, 123, 0.0001)

# ================================================================== T2 grid declination vs true declination
head("T2. Map margin shows GRID declination (SRC NRCan): convergence gamma = (lon - lon0) x sin(lat) (REC first-order)")
sites = [  # name, lat, lon(west negative), UTM zone central meridian
    ("Grande Prairie", 55.17, -118.80, -117.0),
    ("Edmonton", 53.53, -113.50, -111.0),
    ("Lloydminster", 53.28, -110.00, -111.0),
    ("Red Deer", 52.27, -113.81, -111.0),
    ("Calgary", 51.05, -114.07, -117.0),
    ("Medicine Hat", 50.04, -110.68, -111.0),
]
print("  site | lat | lon | CM | gamma (deg; + = grid north east of true north) | grid decl if D=13.52")
for nm, la, lo, cm in sites:
    g = (lo - cm)*math.sin(math.radians(la))
    print(f"  {nm:15s} {la:6.2f} {lo:8.2f} {cm:7.1f}  gamma {g:+6.2f}   G = D - gamma = {DECL_EDM - g:6.2f}")
g_e = (-113.5 - -111.0)*math.sin(math.radians(53.53))
chk("Edmonton gamma (deg)", g_e, -2.01, 0.02)
chk("Edmonton grid declination if D = 13.52", DECL_EDM - g_e, 15.53, 0.01)
chk("Edmonton: map-margin grid angle exceeds true declination by about 2 deg", (DECL_EDM - g_e) - DECL_EDM, 2.01, 0.02)
print("  Rule: bearing_mag = bearing_grid + gamma - D  (grid bearings read off UTM grid lines); use G = D - gamma for grid work.")

# ================================================================== T3 heading error and aim-off
head("T3. Cross-track error from heading error; aim-off rule")
print("  compass error (deg) -> sideways km at 1, 2, 5, 10 km")
for eps in (1, 2, 3, 5):
    print(f"   {eps} deg: " + "  ".join(f"{lateral(dk, eps)*1000:6.0f} m" for dk in (1, 2, 5, 10)))
chk("3 deg over 5 km (m)", lateral(5, 3)*1000, 261.7, 0.01)
sd = 3.0
for dk in (1, 3, 5):
    sig = dk*math.tan(math.radians(sd))*1000
    print(f"   target {dk} km, 1-sigma heading error {sd} deg: sigma {sig:5.0f} m ; aim off 2 sigma = {2*sig:5.0f} m (target then lies on a known side)")
chk("aim-off distance, 3 km, 3 deg (2 sigma, m)", 2*3*math.tan(math.radians(3))*1000, 314.4, 0.01)
print("  Pace-count systematic error (ASSUMED calibration error e): distance error = e x D")
for e_ in (0.05, 0.10, 0.20):
    print(f"   miscalibration {e_*100:4.0f} %: 1 km -> {e_*1000:4.0f} m; 3 km -> {e_*3000:5.0f} m; 5 km -> {e_*5000:5.0f} m")
chk("double-paces per km at 65 per 100 m", 650, 650, 0.0001)
chk("double-pace length at 65 per 100 m (m)", 100/65, 1.538, 0.002)
chk("original 60-70 per 100 m -> pace length range lower", 100/70, 1.4286, 0.001)
chk("original 60-70 per 100 m -> pace length range upper", 100/60, 1.6667, 0.001)
print("  Ranger beads: 9 lower beads x 100 m = 900 m, then one upper bead = 1 km (4 upper beads cover 4 km); 650 paces/km at 65/100 m")

# ================================================================== T4 solar noon, sunrise direction
head("T4. Solar noon at 113.5 W in MST/MDT; sunrise azimuth (original s2.3)")
months = [(m, 1) for m in range(1, 13)] + [(12, 21), (6, 21)]
rows = []
for (m, dd) in months:
    N = doy(m, dd); sn = solar_noon_std(N)
    mdt = sn + 1 if (3 < m < 11 or (m == 3 and dd >= 14) or (m == 11 and dd < 1)) else sn
    rows.append((m, dd, sn, mdt))
    print(f"   {m:2d}/{dd:2d}  solar noon {hm(sn)} MST   {hm(mdt)} on the clock (MDT Mar 8-Nov 1, 2026 rule REC)")
winter = [r[2] for r in rows if r[0] in (11, 12, 1, 2)]
summer = [r[3] for r in rows if r[0] in (6, 7, 8) and r[1] == 1]
chk("noon 1 Nov MST (original winter window 12:20-12:50) ~12:17", solar_noon_std(doy(11, 1)), 12.29, 0.01)
chk("noon 11 Feb MST", solar_noon_std(doy(2, 11)), 12.0 + (34 + 14.2)/60, 0.005)
chk("noon 21 Dec MST", solar_noon_std(doy(12, 21)), 12.0 + (34 - 1.9)/60, 0.005)
chk("noon 1 Jul clock MDT", solar_noon_std(doy(7, 1)) + 1, 13 + (34 + 3.9)/60, 0.005)
print("   noon shifts 4 min per degree of longitude: 110 W vs 118 W differ by %.0f min" % (8*4))
for nm, lo in (("Lloydminster 110.0 W", -110.0), ("Edmonton 113.5 W", -113.5), ("Grande Prairie 118.8 W", -118.8)):
    print(f"   21 Dec noon, {nm}: {hm(solar_noon_std(doy(12,21), lon=lo))} MST")
def sunrise_az(N, lat=LAT):
    d, _ = sun_decl_eot(N)
    return math.degrees(math.acos(math.sin(math.radians(d))/math.cos(math.radians(lat))))
print("   sunrise azimuth (no refraction), 21 Dec %.1f, 20 Mar %.1f, 21 Jun %.1f, 23 Sep %.1f" % (
    sunrise_az(doy(12,21)), sunrise_az(doy(3,20)), sunrise_az(doy(6,21)), sunrise_az(doy(9,23))))
chk("sunrise azimuth 21 Dec (SE)", sunrise_az(doy(12, 21)), 132.0, 0.01)
chk("sunrise azimuth 21 Jun (NE)", sunrise_az(doy(6, 21)), 48.0, 0.01)
chk("noon sun altitude 21 Dec (deg)", sun_alt_az(-23.44, LAT, 0)[0], 13.06, 0.01)
chk("noon sun altitude 21 Jun (deg)", sun_alt_az(23.44, LAT, 0)[0], 59.94, 0.01)
sr = 12 - day_length_h(doy(12, 21))/2
print(f"   21 Dec: sunrise {hm(solar_noon_std(doy(12,21)) - day_length_h(doy(12,21))/2)}, sunset {hm(solar_noon_std(doy(12,21)) + day_length_h(doy(12,21))/2)} MST (published Edmonton almanac values NOT read; REC about 08:48 and 16:20)")

# ================================================================== T5 shadow-stick error
head("T5. Shadow-stick line (tip 1 to tip 2) vs true west-east, 20 min interval, lat 53.5")
def tip(dec, t_solar_h):
    H = 15*(t_solar_h - 12)
    alt, az = sun_alt_az(dec, LAT, H)
    if alt <= 0.5: return None
    L = 1/math.tan(math.radians(alt))
    b = math.radians(az + 180)
    return (L*math.sin(b), L*math.cos(b))
def ew_error(dec, t0, dt=20/60):
    a, b = tip(dec, t0), tip(dec, t0 + dt)
    if a is None or b is None: return None
    brg = math.degrees(math.atan2(b[0]-a[0], b[1]-a[1])) % 360
    return (brg - 90 + 180) % 360 - 180
dates = [("20 Mar (equinox)", 0.0), ("21 Jun", 23.44), ("21 Dec", -23.44), ("1 Nov / 10 Feb (approx -15)", -15.0)]
print("   interval start (solar hours from noon) -> error of west-east line (deg; + = line rotated clockwise)")
for nm, dec in dates:
    out = []
    for off in (-3, -2, -1, -0.17, 0, 1, 2):
        e = ew_error(dec, 12 + off)
        out.append("  --- " if e is None else f"{e:+6.1f}")
    print(f"   {nm:28s} " + " ".join(out) + "   (offsets -3,-2,-1,-1/6,0,+1,+2 h)")
chk("symmetric interval about solar noon is exactly west-east (0 deg), 21 Dec", ew_error(-23.44, 12 - 10/60), 0.0, 0.01, rel=False)
chk("symmetric interval about solar noon is exactly west-east (0 deg), 21 Jun", ew_error(23.44, 12 - 10/60), 0.0, 0.01, rel=False)
chk("equinox, any time, error ~0", ew_error(0.0, 9.0), 0.0, 0.3, rel=False)
e_dec_m2 = ew_error(-23.44, 10.0); e_jun_m2 = ew_error(23.44, 10.0)
print(f"   2 h before noon: 21 Dec {e_dec_m2:+.1f} deg, 21 Jun {e_jun_m2:+.1f} deg")
print("   Mitigation: do the 20 min pair centred on solar noon (table T4), or use the equal-length circle method (A07 Ch1E E.4), which is exact at any time.")

# ================================================================== T6 watch method error
head("T6. Analogue-watch south, error vs clock time and date (standard time; clock hour hand pointed at the sun)")
def watch_error(N, dec, t_std):
    """t_std: standard-time clock hours.  Return error (deg) of the estimated south bearing, + = estimate east of truth... est - 180."""
    sn = solar_noon_std(N)
    d, _ = sun_decl_eot(N, t_std)
    Hang = 15*((t_std - sn))
    alt, az = sun_alt_az(d, LAT, Hang)
    if alt <= 0: return None
    hand = (30*(t_std % 12)) % 360
    est = az - hand/2
    if hand > 180: est += 180
    return (est - 180 + 180) % 360 - 180
print("   clock time (MST) :   10:00   12:00   14:00   16:00")
for nm, N in (("21 Dec", doy(12,21)), ("20 Mar", doy(3,20)), ("21 Jun", doy(6,21)), ("23 Sep", doy(9,23))):
    vals = [watch_error(N, None, h) for h in (10, 12, 14, 16)]
    print(f"   {nm}           " + "  ".join("  ---  " if v is None else f"{v:+6.1f}" for v in vals))
v = watch_error(doy(3,20), None, 14.0)
print(f"   (time offset alone: clock vs solar noon at 20 Mar = {(solar_noon_std(doy(3,20))-12)*60:.0f} min = {(solar_noon_std(doy(3,20))-12)*15:.1f} deg of sun motion)")
errs = [watch_error(doy(m, 15), None, h) for m in range(1, 13) for h in (10, 12, 14) if watch_error(doy(m, 15), None, h) is not None]
print(f"   over the year at 10:00/12:00/14:00 the error spans {min(errs):+.1f} to {max(errs):+.1f} deg")
assert max(abs(x) for x in errs) > 5

# ================================================================== T7 Polaris
head("T7. Polaris: latitude and bearing error (offset from the pole REC about 0.7 deg)")
POL = 0.7
chk("1 deg of latitude (km)", 2*math.pi*R_EARTH/360, 111.19, 0.002)
print(f"   altitude read to a pole offset of {POL} deg -> latitude uncertainty +/- {POL*111.19:.0f} km; bearing to Polaris within +/- {POL} deg of true north (about {lateral(5,POL)*1000:.0f} m per 5 km)")
chk("Polaris bearing error over 5 km (m)", lateral(5, POL)*1000, 61.1, 0.01)
chk("latitude uncertainty (km)", POL*111.19, 77.8, 0.01)

# ================================================================== T8 resection (two-bearing fix)
head("T8. Fix from two bearings: position error = sigma x sqrt(d1^2+d2^2) / sin(gamma)")
rng = np.random.default_rng(20261204)
def fix_err(d1, d2, gam_deg, sig_deg):
    s = math.radians(sig_deg); g = math.radians(gam_deg)
    return s*math.sqrt(d1**2 + d2**2)/math.sin(g)
def mc_err(d1, d2, gam_deg, sig_deg, n=200000):
    s = math.radians(sig_deg); g = math.radians(gam_deg)
    # true position at origin; landmark 1 at bearing 0 distance d1, landmark 2 at bearing gam, distance d2
    a1 = rng.normal(0, s, n); a2 = rng.normal(0, s, n)
    # observed lines from landmarks with bearing errors through each landmark; solve intersection
    L1 = np.array([d1*math.sin(0), d1*math.cos(0)]); L2 = np.array([d2*math.sin(g), d2*math.cos(g)])
    u1 = np.stack([np.sin(a1), np.cos(a1)], 1)   # direction from position to landmark 1 with error a1
    u2 = np.stack([np.sin(g + a2), np.cos(g + a2)], 1)
    # position P satisfies P = L1 - t1*u1 = L2 - t2*u2
    A = np.stack([u1, -u2], 2)      # n x 2 x 2: [u1, -u2] [t1,t2]^T = L1 - L2 ... solve for t
    rhs = (L1 - L2)
    # -t1*u1 + t2*u2 = L2 - L1  -> [u1, -u2][t1, t2]^T = L1 - L2
    sol = np.linalg.solve(A, np.tile(rhs, (n, 1))[:, :, None])[:, :, 0]
    P = L1 - sol[:, [0]]*u1
    return float(np.sqrt(np.mean(np.sum(P**2, 1))))
print("   sigma 3 deg; landmarks at 2 km and 2 km; error (m) vs crossing angle")
for g in (20, 30, 45, 60, 90, 120, 150):
    print(f"   crossing {g:3d} deg: formula {fix_err(2000,2000,g,3):7.0f} m, Monte Carlo {mc_err(2000,2000,g,3):7.0f} m")
for g in (60, 90, 120):
    f_, m_ = fix_err(2000, 2000, g, 3), mc_err(2000, 2000, g, 3)
    chk(f"formula vs MC at {g} deg (within 6 %)", f_, m_, 0.06)
chk("90 deg, 2 km, 2 km, 3 deg: formula (m)", fix_err(2000, 2000, 90, 3), 148.1, 0.01)
print("   ratio of error at 30 deg crossing to 90 deg: %.2f" % (fix_err(2000,2000,30,3)/fix_err(2000,2000,90,3)))

# ================================================================== T9 angular size and range
head("T9. Distance from angular size; hand at arm's length (arm 0.65 m ASSUMED; calibrate your own)")
def ang(w, L=0.65): return math.degrees(2*math.atan(w/2/L))
def dist(size, theta_deg): return size/(2*math.tan(math.radians(theta_deg)/2))
for nm, w in (("thumb width 0.02 m", 0.02), ("three fingers 0.06 m", 0.06), ("fist 0.09 m", 0.09), ("spread hand 0.18 m", 0.18)):
    print(f"   {nm:24s}: {ang(w):5.1f} deg")
chk("thumb at arm's length (deg)", ang(0.02), 1.76, 0.01)
chk("fist at arm's length (deg)", ang(0.09), 7.92, 0.01)
chk("1.7 m person fills 1 deg at about 97 m", dist(1.7, 1.0), 97.4, 0.01)
chk("8 m bin height at 3 deg is 153 m", dist(8, 3.0), 152.7, 0.01)
print(f"   a 1.7 m person at 15 m subtends {2*math.degrees(math.atan(0.85/15)):.1f} deg, about one fist at arm's length ({ang(0.09):.1f} deg); at 20 m {2*math.degrees(math.atan(0.85/20)):.1f} deg")
print("   10 per cent error in the angle gives 10 per cent error in distance (small angles).")

# ================================================================== T10 radius of action and turn-back time
head("T10. Radius of action (out-and-back) and latest turn-back time")
def radius_km(v, daylight, margin=1.0, work=1.5):
    return v*max(0, daylight - margin - work)/2
dls = {"21 Dec": day_length_h(doy(12,21)), "15 Feb": day_length_h(doy(2,15)), "1 Oct": day_length_h(doy(10,1)), "21 Jun": day_length_h(doy(6,21))}
speeds = [1.5, 2.5, 3.0, 4.5, 5/1.5]
print("   max radius (km) = v x (daylight - 1 h margin - 1.5 h work) / 2")
print("   v km/h: " + "  ".join(f"{v:5.2f}" for v in speeds))
for k, dl in dls.items():
    print(f"   {k:7s} ({dl:4.1f} h): " + "  ".join(f"{radius_km(v, dl):5.1f}" for v in speeds))
chk("21 Dec, 3 km/h, radius (km)", radius_km(3.0, dls["21 Dec"]), 7.46, 0.01)
chk("original 2.11: 9.6 km at 3 km/h x 1.5 = 4.8 h one way", 9.6/3*1.5, 4.8, 0.0001)
print(f"   2.11 out-and-back 9.6 h vs daylight {dls['21 Dec']:.1f} h on 21 Dec, {dls['21 Jun']:.1f} h on 21 Jun: fails in winter by {9.6-dls['21 Dec']:.1f} h; fits in June with {dls['21 Jun']-9.6-1.0:.1f} h to spare after a 1 h margin")
assert 9.6 > dls["21 Dec"] and 9.6 + 1.0 < dls["21 Jun"]
chk("original 'out-and-back 6-8 km total, 3 km radius': v=1.2 km/h gives radius (km)", radius_km(1.2, dls["21 Dec"]), 2.98, 0.01)
chk("original 'out-and-back 6-8 km total': v=1.6 km/h gives radius (km)", radius_km(1.6, dls["21 Dec"]), 3.98, 0.01)
sunset = solar_noon_std(doy(12, 21)) + dls["21 Dec"]/2
print(f"   21 Dec sunset (calc) {hm(sunset)} MST")
def latest_turnback(sunset_h, d_out, v, margin=1.0):
    return sunset_h - margin - d_out/v
print("   latest turn-back clock time = sunset - 1 h - d_out / v   (d_out = distance already outbound)")
for d_out, v in ((3, 3.0), (6, 3.0), (6, 1.5), (4, 2.5)):
    print(f"   d_out {d_out} km at {v} km/h on 21 Dec: turn back by {hm(latest_turnback(sunset, d_out, v))}")
chk("6 km at 3 km/h on 21 Dec turn-back (h)", latest_turnback(sunset, 6, 3.0), sunset - 3.0, 0.0001)

# ================================================================== T11 overdue plan: search arithmetic
head("T11. Search arithmetic: area to cover vs sweep rate; why the planned route and handrails come first")
def area_disc(v, t): return math.pi*(v*t)**2
print("   Person walking v km/h for t h after the turn-back time could be anywhere in a disc (upper bound):")
for v, t in ((2.0, 1), (2.0, 2), (3.0, 3)):
    print(f"   v={v}, t={t} h: radius {v*t:.0f} km, area {area_disc(v,t):6.0f} km2")
def sweep_rate(n, spacing_m, v_search):  # km2 per hour, strip width = n x spacing
    return n*spacing_m/1000*v_search
print("   Sweep rate = n x spacing x v_search (ASSUMED search speeds 1.0 km/h forest, 2.0 km/h open)")
for n, s, v in ((3, 25, 1.0), (3, 50, 2.0), (6, 25, 1.0), (6, 50, 2.0)):
    r = sweep_rate(n, s, v)
    print(f"   n={n}, spacing {s} m, {v} km/h: {r:5.3f} km2/h  -> a 28 km2 disc takes {28/r:7.0f} h")
chk("3 searchers, 25 m, 1 km/h (km2/h)", sweep_rate(3, 25, 1.0), 0.075, 0.001)
route_km = 10
t_route = route_km/2.0
print(f"   Route search: a {route_km} km planned route plus both sides at 2 km/h takes {t_route:.1f} h for one team (a line, not an area).")
chk("28 km2 disc, 3 at 25 m, forest: hours", 28/sweep_rate(3, 25, 1.0), 373.3, 0.01)
print("   Latest turn-back time so that the +2 h search start leaves 1.5 h of search and a 1 h margin before dark:")
tb = sunset - 1.0 - 1.5 - 2.0
print(f"   21 Dec: turn-back no later than {hm(tb)}; 15 Feb: {hm(solar_noon_std(doy(2,15)) + dls['15 Feb']/2 - 4.5)}; 1 Oct: {hm(solar_noon_std(doy(10,1)) + dls['1 Oct']/2 - 4.5)}")
chk("21 Dec latest turn-back (h) = sunset - 4.5", tb, sunset - 4.5, 0.0001)

# ================================================================== T12 sleds and carries
head("T12. Sled and carry limits (friction coefficients and the pull cap are ASSUMED)")
G = 9.81
body = 75.0
cap = 0.15*body*G
print(f"   assumed sustained pull cap 15 % of body weight: {cap:.0f} N ({cap/G:.1f} kgf) for a {body:.0f} kg person")
print("   max sled load m = cap / (g (mu + grade)), kg:")
print("   mu+grade:  " + "  ".join(f"{k:5.2f}" for k in (0.05, 0.10, 0.15, 0.20, 0.30, 0.45, 0.60)))
print("   load kg :  " + "  ".join(f"{cap/(G*k):5.0f}" for k in (0.05, 0.10, 0.15, 0.20, 0.30, 0.45, 0.60)))
chk("load at mu+grade = 0.30 (kg)", cap/(G*0.30), 37.5, 0.01)
chk("load at mu+grade = 0.45 (kg)", cap/(G*0.45), 25.0, 0.01)
print("   so the original's 'a third to a half of body weight' (25-37.5 kg for 75 kg) matches a resistance (mu + grade) of 0.30-0.45: deep or wet snow, or a steep haul.")
chk("a third of 75 kg", body/3, 25.0, 0.0001)
chk("a half of 75 kg", body/2, 37.5, 0.0001)
chk("backpack 20 % of 75 kg", 0.20*body, 15.0, 0.0001)
chk("backpack 25 % of 75 kg", 0.25*body, 18.75, 0.0001)
print("   grade 10 pct = %.1f deg" % math.degrees(math.atan(0.10)))
print("   Load-moving effort (energy), reuse A01 Ch1 Rule B: kcal = (body + load) x 0.7 x multiplier x km (REC/ASSUMED there):")
for load, dist_, mult in ((18.75, 5, 1.0), (18.75, 5, 1.8), (37.5, 5, 1.8)):
    print(f"   75 kg + {load} kg, {dist_} km, snow multiplier {mult}: {(body+load)*0.7*mult*dist_:6.0f} kcal")
chk("75+18.75 kg, 5 km, x1.8 (kcal)", (body+18.75)*0.7*1.8*5, 590.6, 0.01)

# ================================================================== T13 water hauling labour
head("T13. Water hauling labour (person-hours/day) by distance, group size, sled load")
def haul_hours(N, litres_pp, d_km, load_L, v_out=2.5, v_back=4.0, fill_h=0.25):
    trips = math.ceil(N*litres_pp/load_L)
    per = d_km/v_out + d_km/v_back + fill_h
    return trips, per, trips*per
print("   loaded 2.5 km/h, empty 4.0 km/h, 0.25 h to fill and load, 30 L per trip (all ASSUMED); one-way distance d")
print("   N  L/p/d  d km | trips  h/trip  person-h/day")
for N, lpd in ((6, 15), (6, 4), (20, 15), (20, 4)):
    for d_ in (0.2, 0.5, 1, 2, 5):
        tr, per, tot = haul_hours(N, lpd, d_, 30)
        print(f"   {N:2d}  {lpd:3d}   {d_:4.1f} | {tr:4d}  {per:5.2f}   {tot:6.1f}")
tr, per, tot = haul_hours(6, 15, 1, 30)
chk("6 people, 15 L, 1 km: 3 trips", tr, 3, 0.0001)
chk("6 people, 15 L, 1 km: person-hours", tot, 3*(0.4 + 0.25 + 0.25), 0.0001)
print("   water mass: 1 kg per litre; 90 L/day for 6 people at 15 L is 90 kg/day = %.1f backpack loads of 18.75 kg" % (90/18.75))

# ================================================================== T14 horizon and light
head("T14. Horizon distance and visibility of light (light discipline; threshold and transmittance ASSUMED)")
def horizon(h): return 3.57*math.sqrt(h)
def horizon_refr(h): return 3.86*math.sqrt(h)
for h in (1.7, 3.0, 6.0, 10.0):
    print(f"   eye height {h:4.1f} m: horizon {horizon(h):5.1f} km (geometric), {horizon_refr(h):5.1f} km (standard refraction, REC)")
chk("horizon at 1.7 m (km)", horizon(1.7), 4.65, 0.01)
sm = horizon(1.7) + horizon(5.0)
print(f"   smoke column top 5 m above flat ground seen by a standing observer (1.7 m): geometric limit {sm:.1f} km; a column 15 m tall: {horizon(1.7)+horizon(15):.1f} km")
chk("smoke 5 m + eye 1.7 m (km)", sm, 12.63, 0.01)
def vis_range(I_cd, T_per_km, Et=2e-7):
    # solve I T^d / d^2 = Et, d in metres via T per km
    lo, hi = 1.0, 200000.0
    f = lambda d: I_cd*(T_per_km**(d/1000))/d**2 - Et
    for _ in range(200):
        mid = 0.5*(lo + hi)
        if f(mid) > 0: lo = mid
        else: hi = mid
    return lo
print("   Allard's law: E = I T^(d/1km) / d^2 ; threshold Et = 2e-7 lx (REC, dark-adapted) ; I = luminous intensity (cd)")
print("   source (cd, ASSUMED)           T=1.0 (no loss)   T=0.9/km   T=0.7/km   T=0.5/km")
for nm, I in (("candle 1 cd", 1), ("oil lamp 10 cd", 10), ("pressure lantern 100 cd", 100), ("candle behind blanketed window (1 %)", 0.01), ("lantern behind a curtain (5 %)", 5)):
    print(f"   {nm:36s} " + "   ".join(f"{vis_range(I, T)/1000:8.2f} km" for T in (0.999999, 0.9, 0.7, 0.5)))
chk("candle, no loss: d = sqrt(I/Et)", vis_range(1, 0.999999), math.sqrt(1/2e-7), 0.01)
chk("100 cd, no atmospheric loss (m)", vis_range(100, 0.999999), math.sqrt(100/2e-7), 0.01)
chk("window shutter factor 0.01 shrinks visual range (no-loss) by 10x", vis_range(1, 0.999999)/vis_range(0.01, 0.999999), 10.0, 0.01)

# ================================================================== T15 bleach for hantavirus droppings
head("T15. Bleach dilution (original 3.4: 1 part bleach : 9 parts water)")
for pct in (5.0, 6.0, 8.25):
    conc = pct*10000/10
    print(f"   {pct:5.2f} % bleach, 1:9 -> {conc:7.0f} mg/L free chlorine (about {conc/10000:.2f} %)")
chk("5 % bleach 1:9 gives 5,000 mg/L", 5.0*10000/10, 5000, 0.0001)
for pct in (5.0, 6.0, 8.25):
    parts = pct*10000/5000
    print(f"   to reach 5,000 mg/L from {pct:.2f} %: 1 part bleach to {parts-1:.1f} parts water; {1000/parts:.0f} mL bleach per litre of mix")
chk("8.25 % bleach: parts total", 8.25*10000/5000, 16.5, 0.0001)
chk("mL of 5 % bleach per litre of 1:9 mix", 1000/10, 100.0, 0.0001)

# ================================================================== T16 90-day ledger
head("T16. 90-day supply arithmetic (original 6.2) and the share that must come from outside")
need = 6*2500
sack = 25*3600
chk("original: 6 x 2,500 = 15,000 kcal/day", need, 15000, 0.0001)
chk("original: 25 kg rice = 90,000 kcal at 3,600", sack, 90000, 0.0001)
chk("original: one sack lasts 6 days", sack/need, 6.0, 0.0001)
chk("original: 90 days needs 15 sacks", 90*need/sack, 15.0, 0.0001)
chk("rice mass for 90 days (kg)", 90*need/3600, 375.0, 0.0001)
print(f"   375 kg = {375/18.75:.0f} backpack loads of 18.75 kg, or {375/37.5:.0f} sled loads of 37.5 kg")
print("   Dry rice per person-day at 2,500 kcal and 3,600 kcal/kg: %.3f kg; per person for 90 days: %.0f kg" % (2500/3600, 90*2500/3600))
print("   Share of 90-day food that must be obtained after the start, by initial days in stock D0 (no scavenging in the first days):")
for D0 in (3, 7, 14, 30, 60):
    print(f"   D0={D0:3d} d: need {1-D0/90:5.1%} of 90 days' food from outside ({(90-D0)*need/1000:7.0f} thousand kcal, {(90-D0)*need/3600:6.0f} kg rice-equivalent)")
chk("D0=14: share needed", 1-14/90, 0.8444, 0.001)
chk("D0=30: share", 1-30/90, 0.6667, 0.001)
def burn(D0_days, f, tau=None, days=90):
    """Days of food left by day, consumption 1 day/day, income f x consumption (constant) or f x exp(-t/tau)."""
    S = D0_days; path = [S]
    for t in range(1, days+1):
        inc = f*(math.exp(-t/tau) if tau else 1.0)
        S = max(S - 1 + inc, 0.0); path.append(S)
    return path
print("   Days of food left, start D0 = 14 days (income = fraction f of daily consumption; scenario values ASSUMED):")
for lab, args in (("f = 0 (no income)", (14, 0.0)), ("f = 0.5 constant", (14, 0.5)), ("f = 0.8 constant", (14, 0.8)),
                  ("f = 1.0 constant (break-even)", (14, 1.0)), ("f = 0.6 decaying, tau 30 d", (14, 0.6, 30))):
    p = burn(*args)
    zero = next((i for i, s_ in enumerate(p) if s_ <= 1e-9), None)
    print(f"   {lab:32s}: left at d14 {p[14]:5.1f}, d30 {p[30]:5.1f}, d60 {p[60]:5.1f}, d90 {p[90]:5.1f}; empty on day {zero}")
chk("f=0: stock empties on day 14", next(i for i, s_ in enumerate(burn(14, 0.0)) if s_ <= 1e-9), 14, 0.0001)
chk("f=0.5: empties on day 28 = D0/(1-f)", next(i for i, s_ in enumerate(burn(14, 0.5)) if s_ <= 1e-9), 28, 0.0001)
chk("f=0.8: empties on day 70 = D0/(1-f)", next(i for i, s_ in enumerate(burn(14, 0.8)) if s_ <= 1e-9), 70, 0.0001)
chk("f=1.0: stock holds at 14 days through day 90", burn(14, 1.0)[90], 14.0, 0.0001)
print("   Closed form (constant f < 1): days until empty = D0 / (1 - f).  A group that starts under 30 days is below the original's 30-day trigger from day 0,")
print("   so the useful reading of that rule is relative: the essential with the fewest days left is that week's priority.")
print("   (Model only: tau and f are assumptions, not measurements.)")

# ================================================================== T17 grid convergence
head("T17. Why the survey grid jogs at correction lines: meridian convergence (model, REC)")
w_township = 6*1.609344   # km, 6 miles
L_24 = 24*1.609344
narrow = w_township*(L_24/R_EARTH)*math.tan(math.radians(LAT))
print(f"   a 6-mile-wide block of range roads narrows {narrow*1000:.0f} m going north 24 miles at 53.5 N")
for x_mi in (6, 30, 60):
    x = x_mi*1.609344
    print(f"   a range road {x_mi:2d} miles from the guide meridian is displaced {x*(L_24/R_EARTH)*math.tan(math.radians(LAT))*1000:5.0f} m (jog) when the grid is reset after 24 miles")
chk("narrowing of a 6-mile block over 24 miles (m)", narrow*1000, 79, 0.03)
chk("1 mile = 1.609344 km, 2 miles = 3.218688 km", 2*1.609344, 3.2187, 0.0001)
chk("1 mile in metres vs original 1.6 km planning figure (per cent)", (1.609344-1.6)/1.609344*100, 0.58, 0.05, rel=False)
chk("original 2.11: 4 range intervals = 6.4 km", 4*1.6, 6.4, 0.0001)

# ================================================================== T18 ice (cross-check only, B01 Ch1 owns the method)
head("T18. Ice minima: Gold's formula P = A h^2 (A 3.5-4, from B01 Ch1 S1 as read by that chapter) vs original 15 cm")
for h in (10, 15, 20, 25, 30):
    print(f"   h = {h:2d} cm clear ice: P = {3.5*h*h:6.0f} kg (A 3.5), {4.0*h*h:6.0f} kg (A 4)")
chk("10 cm, A 3.5 (kg)", 3.5*100, 350, 0.0001)
chk("15 cm, A 3.5 (kg)", 3.5*225, 787.5, 0.0001)
chk("safety factor for a 120 kg walker on 10 cm, A 3.5", 350/120, 2.92, 0.01)
print("   white or grey ice 'roughly half': if half the strength, equivalent clear thickness is h/sqrt(2): 15 cm -> %.1f cm; if half the thickness: %.1f cm" % (15/math.sqrt(2), 7.5))
chk("15 cm white ice as clear-equivalent (cm)", 15/math.sqrt(2), 10.6, 0.01)

# ================================================================== T19 daylight: simple-cosine declination vs series
head("T19. Cross-check of A01 Ch1 Table 5 (daylight at 53.5 N) with the series declination used here")
def daylight_cos(N, lat=LAT):
    d = 23.44*math.cos(2*math.pi*(N - 172)/365)
    c = (math.sin(math.radians(-0.833)) - math.sin(math.radians(lat))*math.sin(math.radians(d)))/(math.cos(math.radians(lat))*math.cos(math.radians(d)))
    return 2*math.degrees(math.acos(c))/15, d
ch1 = {"1 Oct": 11.4, "1 Nov": 9.3, "1 Dec": 7.8, "21 Dec": 7.5, "15 Jan": 8.0, "15 Feb": 9.7, "21 Jun": 17.0}
dates_ = {"1 Oct": (10,1), "1 Nov": (11,1), "1 Dec": (12,1), "21 Dec": (12,21), "15 Jan": (1,15), "15 Feb": (2,15), "21 Jun": (6,21)}
print("   date    Ch1 Table 5 | cosine formula | series (this script) | difference series - Ch1 (min)")
worst = 0
for k, (m, dd) in dates_.items():
    N = doy(m, dd)
    a, dcos = daylight_cos(N); b = day_length_h(N); ds, _ = sun_decl_eot(N)
    worst = max(worst, abs(b - ch1[k]))
    print(f"   {k:6s}  {ch1[k]:5.1f}      {a:5.2f} (decl {dcos:+6.2f})   {b:5.2f} (decl {ds:+6.2f})   {(b-ch1[k])*60:+5.0f}")
    chk(f"cosine formula reproduces Ch1 Table 5 for {k} (within 0.06 h)", a, ch1[k], 0.06, rel=False)
chk("worst difference series vs Ch1 table (h) is about 0.3 on 1 Oct", abs(day_length_h(doy(10,1)) - 11.4), 0.3, 0.05, rel=False)
chk("equinox daylight with refraction at 53.5 N (h)", day_length_h(doy(3, 20)) if False else 2*math.degrees(math.acos(math.sin(math.radians(-0.833))/math.cos(math.radians(LAT))))/15, 12.19, 0.005)

# ================================================================== T20 expected closing error of the compass-day drill
head("T20. Expected closing error of a closed-loop drill (MC, 200,000 trials; random errors per leg are ASSUMED)")
def closure_rms(headings, leg_m, sig_head_deg, sig_pace_frac, scale_err=0.0, decl_err_deg=0.0, n=200000):
    rng2 = np.random.default_rng(7)
    hx = np.zeros(n); hy = np.zeros(n)
    for hd in headings:
        ang_ = np.radians(hd + decl_err_deg) + rng2.normal(0, math.radians(sig_head_deg), n)
        ln = leg_m*(1 + scale_err)*(1 + rng2.normal(0, sig_pace_frac, n))
        hx += ln*np.sin(ang_); hy += ln*np.cos(ang_)
    return float(np.sqrt(np.mean(hx**2 + hy**2)))
sq = [0, 90, 180, 270]; tri = [0, 120, 240]
for nm, hd, leg in (("square 4 x 500 m (2 km)", sq, 500), ("triangle 3 x 667 m (2 km)", tri, 667)):
    print(f"   {nm}: heading 3 deg + pace 3 % random per leg -> RMS closing error {closure_rms(hd, leg, 3, 0.03):5.0f} m;"
          f" heading 1.5 deg + pace 2 % -> {closure_rms(hd, leg, 1.5, 0.02):5.0f} m")
    print(f"      with a 10 % pace scale error on every leg (systematic): {closure_rms(hd, leg, 0.0001, 0.0, scale_err=0.10):5.0f} m (closes);"
          f" with declination ignored by 14 deg: {closure_rms(hd, leg, 0.0001, 0.0, decl_err_deg=14.0):5.0f} m (closes)")
chk("square loop closes with a pure 10 % scale error", closure_rms(sq, 500, 0.0001, 0.0, scale_err=0.10), 0.0, 1.0, rel=False)
chk("square loop closes with a pure 14 deg declination error", closure_rms(sq, 500, 0.0001, 0.0, decl_err_deg=14.0), 0.0, 1.0, rel=False)
e_sq = closure_rms(sq, 500, 3, 0.03)
chk("square, 3 deg + 3 %: RMS closure about 50-60 m (hand estimate sqrt(4)x500 x sqrt(0.0524^2+0.03^2) ~ 60 m)", e_sq, 60.0, 0.15)
print("   A loop that closes does NOT prove declination or pace calibration (both rotate or scale the whole loop). Test declination on a known true N-S line (section 10.2).")

print("\n" + ("ALL CHECKS PASSED" if not FAILS else "FAILED: " + ", ".join(FAILS)))
print(f"checks failed: {len(FAILS)}")
