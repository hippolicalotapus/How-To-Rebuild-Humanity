"""Generates A01-F18..F26 (monochrome SVG) for Ch6.  Run from the repo root:
python3 review/calc/a01_ch6_make_figures.py
All numbers come from review/calc/a01_ch6_nav_90day_checks.py (imported with its printing suppressed)."""
import contextlib, io, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import a01_ch6_nav_90day_checks as C
import numpy as np

OUT = "development/illustrations/A01"
os.makedirs(OUT, exist_ok=True)
HDR = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Helvetica,Arial,sans-serif" font-size="13">\n<rect width="100%%" height="100%%" fill="#fff"/>\n'
DEFS = '<defs><pattern id="h" patternUnits="userSpaceOnUse" width="8" height="8" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#000" stroke-width="1.2"/></pattern></defs>\n'

def save(name, W, H, body, title):
    open(f"{OUT}/{name}", "w").write(HDR % (W, H, W, H) + f"<title>{title}</title>\n" + DEFS + body + "</svg>\n")

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;")
def T(x, y, s, size=13, anchor="start", bold=False, rot=None):
    r = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}{r}>{esc(s)}</text>\n'
def L(x1, y1, x2, y2, sw=1, dash=None):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{sw}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>\n'
def R(x, y, w, h, fill="#fff", sw=1.2):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="#000" stroke-width="{sw}"/>\n'
def PL(pts, sw=2, dash=None):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="#000" stroke-width="{sw}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>\n'
def DOT(x, y, r=3.5, fill="#000"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="#000" stroke-width="1"/>\n'

class Ax:
    """Linear (or log-y) axes box with ticks."""
    def __init__(s, x0, y0, w, h, xr, yr, xt, yt, xl, yl, logy=False, fmtx="%g", fmty="%g"):
        s.x0, s.y0, s.w, s.h, s.xr, s.yr, s.logy = x0, y0, w, h, xr, yr, logy
        s.xt, s.yt, s.xl, s.yl, s.fmtx, s.fmty = xt, yt, xl, yl, fmtx, fmty
    def X(s, v): return s.x0 + (v - s.xr[0])/(s.xr[1] - s.xr[0])*s.w
    def Y(s, v):
        if s.logy:
            a, b = math.log10(s.yr[0]), math.log10(s.yr[1]); return s.y0 + s.h - (math.log10(v) - a)/(b - a)*s.h
        return s.y0 + s.h - (v - s.yr[0])/(s.yr[1] - s.yr[0])*s.h
    def frame(s):
        o = R(s.x0, s.y0, s.w, s.h, "#fff", 1.5)
        for v in s.xt:
            o += L(s.X(v), s.y0 + s.h, s.X(v), s.y0 + s.h + 5) + L(s.X(v), s.y0, s.X(v), s.y0 + s.h, 0.3, "2 4") + T(s.X(v), s.y0 + s.h + 19, s.fmtx % v, 12, "middle")
        for v in s.yt:
            o += L(s.x0 - 5, s.Y(v), s.x0, s.Y(v)) + L(s.x0, s.Y(v), s.x0 + s.w, s.Y(v), 0.3, "2 4") + T(s.x0 - 8, s.Y(v) + 4, s.fmty % v, 12, "end")
        o += T(s.x0 + s.w/2, s.y0 + s.h + 38, s.xl, 13, "middle") + T(s.x0 - 46, s.y0 + s.h/2, s.yl, 13, "middle", rot=-90)
        return o

import textwrap
def NOTE(x, y, text, width=118, size=12, lh=17, anchor="start"):
    o = ""
    for i, ln in enumerate(textwrap.wrap(text, width)):
        o += T(x, y + i*lh, ln, size, anchor)
    return o
def title(W, s): return T(W/2, 24, s, 14, "middle", True)
def foot(W, H, s): return T(W/2, H - 8, s, 11, "middle")

# ------------------------------------------------------------------ F18 declination
W, H = 900, 560
a = Ax(90, 60, 470, 360, (0, 10), (0, 5), range(0, 11, 2), range(0, 6), "Distance walked (km)", "Sideways error (km)")
b = title(W, "A01-F18  Sideways error from the compass: ignoring declination, applying it the wrong way, and ordinary reading error") + a.frame()
xs = np.linspace(0, 10, 21)
def curve(ang): return [(a.X(x), a.Y(C.lateral(x, ang))) for x in xs]
b += PL(curve(2*C.DECL_EDM), 2.5) + PL(curve(14), 2.5, "8 4") + PL(curve(3), 1.5) + PL(curve(1), 1.5, "2 3")
# legend inside plot (upper left, free area)
ly = a.Y(4.75)
for i, (dash, sw, lab) in enumerate(((None, 2.5, "thick: declination applied the wrong way (heading off by 2D = 27 deg)"), ("8 4", 2.5, "dashed: declination ignored (14 deg)"), (None, 1.5, "thin: ordinary reading error, 3 deg"), ("2 3", 1.5, "dotted: reading error, 1 deg"))):
    y = ly + i*19
    b += L(a.x0 + 10, y, a.x0 + 46, y, sw, dash) + T(a.x0 + 52, y + 4, lab, 11)
b += DOT(a.X(5), a.Y(C.lateral(5, 14))) + T(a.X(5) + 8, a.Y(C.lateral(5, 14)) + 18, "5 km: 1.21 km", 12)
b += DOT(a.X(5), a.Y(C.lateral(5, 2*C.DECL_EDM))) + T(a.X(5) - 8, a.Y(C.lateral(5, 2*C.DECL_EDM)) - 10, "5 km: 2.27 km", 12, "end")
b += R(600, 60, 270, 360, "#fff", 1.2) + T(612, 84, "Conversion card (Edmonton)", 13, "start", True)
rows = [("Direction", "True", "Set on compass")] + [(n, f"{t}", f"{C.to_mag(t, C.DECL_EDM):.1f}") for n, t in (("N", 0), ("E", 90), ("S", 180), ("W", 270), ("NW", 315))]
for i, (r_, t_, m_) in enumerate(rows):
    y = 108 + i*26
    b += T(612, y, r_, 13, "start", i == 0) + T(710, y, t_, 13, "middle", i == 0) + T(800, y, m_, 13, "middle", i == 0) + L(608, y + 7, 862, y + 7, 0.5)
b += NOTE(612, 282, "D = +13 deg 31' (13.52 deg) east at Edmonton (WMM2025 value, read 2026-12-04).", 36)
b += T(612, 338, "MAP to COMPASS: SUBTRACT east D.", 13, "start", True) + T(612, 358, "COMPASS to MAP: ADD east D.", 13, "start", True)
b += NOTE(612, 382, "Your D: ____ deg E. Read D from a current source; the map margin gives GRID declination (section 9.2).", 36, 12)
b += NOTE(60, 490, "Reading: at 5 km, forgetting declination puts you 1.2 km to one side; applying it the wrong way puts you 2.3 km to the other. A 3-degree reading error costs 0.26 km at 5 km.", 130)
b += foot(W, H, "Draft; error = distance x sin(angle); script review/calc/a01_ch6_nav_90day_checks.py T1; declination from magnetic-declination.com (WMM2025) read 2026-12-04; not print-proofed.")
save("A01-F18-declination-sideways-error-and-conversion-card.svg", W, H, b, "A01-F18 declination sideways error")

# ------------------------------------------------------------------ F19 radius of action
W, H = 900, 580
a = Ax(90, 60, 740, 360, (1, 5), (0, 25), range(1, 6), range(0, 26, 5), "Speed over the ground (km/h)", "Largest out-and-back radius (km)")
b = title(W, "A01-F19  Radius of action: v x (daylight - 1 h margin - 1.5 h work) / 2, central Alberta (53.5 N)") + a.frame()
vs = np.linspace(1, 5, 9)
styles = [("21 Dec", None, 2.5), ("15 Feb", "10 4", 2), ("1 Oct", "4 4", 2), ]
for nm, dash, sw in styles:
    b += PL([(a.X(v), a.Y(C.radius_km(v, C.dls[nm]))) for v in vs], sw, dash)
    b += T(a.X(5) - 4, a.Y(C.radius_km(5, C.dls[nm])) - 6, f"{nm} ({C.dls[nm]:.1f} h)", 12, "end")
for v, lab in ((1.5, "deep snow / children"), (3.0, "loaded, mixed"), (4.5, "packed road")):
    b += L(a.X(v), a.y0, a.X(v), a.y0 + a.h, 1, "1 3") + T(a.X(v) + 4, a.y0 + a.h - 8, lab, 11)
b += DOT(a.X(3), a.Y(C.radius_km(3, C.dls["21 Dec"]))) + T(a.X(3) + 8, a.Y(C.radius_km(3, C.dls["21 Dec"])) + 16, "7.5 km", 12)
b += NOTE(70, 482, "Reading: on 21 December a party moving at 3 km/h can go 7.5 km out and be back one hour before dark if it works 1.5 h at the site; at 1.5 km/h (knee-deep snow or children) only 3.7 km. The original's 'radius about 3 km in a short day' belongs to 1.2-1.6 km/h. On 21 June (17.0 h, not drawn) 3 km/h gives 21.8 km: the same trip that fails in winter is easy in summer.", 125)
b += foot(W, H, "Draft; daylight from the series solar position in a01_ch6_nav_90day_checks.py T0/T10; speeds are the original's table values; not print-proofed.")
save("A01-F19-radius-of-action-vs-speed-and-daylight.svg", W, H, b, "A01-F19 radius of action")

# ------------------------------------------------------------------ F20 shadow stick and watch (two panels)
W, H = 940, 560
a1 = Ax(70, 70, 360, 330, (-3, 2), (-45, 45), [-3, -2, -1, 0, 1, 2], range(-40, 41, 20), "Start of the 20-min pair (h from solar noon)", "West-east line error (deg)")
b = title(W, "A01-F20  Shadow-stick west-east line (left) and analogue-watch south (right): errors at 53.5 N") + a1.frame()
b += T(a1.x0 + a1.w/2, 58, "Shadow stick, tip 1 to tip 2", 13, "middle", True)
offs = np.linspace(-3, 2, 41)
for nm, dec, dash in (("21 Dec", -23.44, None), ("21 Jun", 23.44, "10 4"), ("equinox", 0.0, "2 3")):
    pts = []
    for o in offs:
        e = C.ew_error(dec, 12 + o)
        if e is not None and abs(e) <= 45: pts.append((a1.X(o), a1.Y(e)))
    b += PL(pts, 2.2, dash)
b += L(a1.X(0), a1.y0, a1.X(0), a1.y0 + a1.h, 1, "6 3")
for i_, (dash, sw, lab) in enumerate(((None, 2.2, "21 Dec"), ("10 4", 2.2, "21 Jun"), ("2 3", 2.2, "equinox (0 all day)"))):
    yy = a1.Y(41) + i_*17
    b += L(a1.X(0.15), yy, a1.X(0.55), yy, sw, dash) + T(a1.X(0.62), yy + 4, lab, 11)
b += R(a1.X(-0.5), a1.Y(5), a1.X(0.17) - a1.X(-0.5), a1.Y(-5) - a1.Y(5), "none", 1) if False else ""
b += NOTE(a1.x0, a1.y0 + a1.h + 56, "Start the pair within 10 minutes of solar noon: then the line is within about 4 degrees of true west-east.", 56)
a2 = Ax(520, 70, 380, 330, (9, 17), (-35, 20), [10, 12, 14, 16], range(-30, 21, 10), "Clock time (standard time, MST)", "Error of south estimate (deg)")
b += a2.frame() + T(a2.x0 + a2.w/2, 58, "Watch method, hour hand at the sun", 13, "middle", True)
for nm, N, dash in (("21 Dec", C.doy(12, 21), None), ("20 Mar", C.doy(3, 20), "10 4"), ("21 Jun", C.doy(6, 21), "2 3"), ("23 Sep", C.doy(9, 23), "5 3 1 3")):
    pts = []
    for h in np.linspace(9.5, 16.5, 29):
        e = C.watch_error(N, None, h)
        if e is not None and -35 <= e <= 20: pts.append((a2.X(h), a2.Y(e)))
    b += PL(pts, 2.2, dash)
b += L(a2.x0, a2.Y(0), a2.x0 + a2.w, a2.Y(0), 1.2) + T(a2.X(9.2), a2.Y(0) - 5, "0 = true south", 11)
b += T(a2.X(9.6), a2.Y(-28), "21 Jun", 12) + T(a2.X(12.8), a2.Y(-14.5), "20 Mar", 12) + T(a2.X(15.0), a2.Y(-14.5), "21 Dec", 12) + T(a2.X(12.6), a2.Y(-4.5), "23 Sep", 12)
b += T(450, 508, "Use the watch only to find which way is roughly south; the error can reach 30 degrees. Cross-check with a shadow pair at noon or the equal-length circle (A07).", 12, "middle")
b += T(450, 526, "Summer-time clocks: subtract one hour first (MDT 11:00 is MST 10:00). The original's rule 'use 1 o'clock instead of 12' does the same thing.", 12, "middle")
b += foot(W, H, "Draft; solar geometry in a01_ch6_nav_90day_checks.py T5, T6 (NOAA/Spencer series, recalled); not tested with a real stick or watch; not print-proofed.")
save("A01-F20-shadow-stick-and-watch-method-errors.svg", W, H, b, "A01-F20 shadow stick and watch errors")

# ------------------------------------------------------------------ F21 fix from two bearings
W, H = 900, 500
a = Ax(90, 60, 560, 340, (20, 160), (0, 800), [30, 60, 90, 120, 150], range(0, 801, 200), "Angle between the two bearings at your position (deg)", "Position error, 1 sigma (m)")
b = title(W, "A01-F21  Fix from two bearings to landmarks: error = sigma x sqrt(d1^2 + d2^2) / sin(angle); sigma = 3 deg") + a.frame()
gs = np.linspace(25, 155, 53)
for d, dash in ((1000, "2 3"), (2000, None), (5000, "10 4")):
    pts = [(a.X(g), a.Y(C.fix_err(d, d, g, 3))) for g in gs if C.fix_err(d, d, g, 3) <= 800]
    b += PL(pts, 2.2, dash)
for g in (30, 60, 90, 120, 150):
    b += DOT(a.X(g), a.Y(C.mc_err(2000, 2000, g, 3)), 3, "#fff")
for i_, (dash, lab) in enumerate((("10 4", "dashed: both landmarks 5 km"), (None, "solid: both 2 km"), ("2 3", "dotted: both 1 km"))):
    yy = 560 - 0
b += ""
b += R(680, 60, 190, 340, "#fff", 1.2) + T(690, 82, "Rules", 13, "start", True)
for i_, (dash, lab) in enumerate((("10 4", "dashed: both 5 km"), (None, "solid: both 2 km"), ("2 3", "dotted: both 1 km"))):
    yy = a.Y(770) + i_*18
    b += L(a.X(48), yy, a.X(64), yy, 2.2, dash) + T(a.X(66), yy + 4, lab, 11)
b += T(a.X(48), a.Y(770) + 58, "open circles: simulation, 2 km", 11)
for i, s_ in enumerate(["1. Pick landmarks about", "   90 deg apart (60-120).", "2. Never below 30 deg:", "   error doubles vs 90.", "3. Nearer landmarks give", "   smaller error: error", "   scales with distance.", "4. Take a third bearing:", "   the triangle size is", "   your honest error.", "5. Convert each bearing", "   with D before plotting."]):
    b += T(690, 106 + i*19, s_, 12)
b += foot(W, H, "Draft; formula and 200,000-trial simulation agree within 6 % for 60-120 deg (nonlinear tails beyond that); script T8; not field-tested.")
save("A01-F21-two-bearing-fix-error-vs-crossing-angle.svg", W, H, b, "A01-F21 two-bearing fix error")

# ------------------------------------------------------------------ F22 search area vs sweep
W, H = 900, 500
a = Ax(300, 60, 540, 330, (0.1, 1000), (0, 1), [], [], "Area (km2), log scale", "", logy=False)
def LX(v): return 300 + (math.log10(v) - math.log10(0.1))/(math.log10(1000) - math.log10(0.1))*540
b = title(W, "A01-F22  Why search the planned route first: area that could hold a missing walker vs area one team can sweep") + R(300, 60, 540, 330, "#fff", 1.5)
for v in (0.1, 1, 10, 100, 1000):
    b += L(LX(v), 60, LX(v), 390, 0.3, "2 4") + L(LX(v), 390, LX(v), 396) + T(LX(v), 412, f"{v:g}", 12, "middle")
bars = [
    ("Possible area: walker at 2 km/h, 1 h", C.area_disc(2, 1), "#fff"),
    ("Possible area: 2 km/h, 2 h", C.area_disc(2, 2), "#fff"),
    ("Possible area: 3 km/h, 3 h", C.area_disc(3, 3), "#fff"),
    ("Swept in 6 h: 3 searchers, 25 m, forest", C.sweep_rate(3, 25, 1.0)*6, "url(#h)"),
    ("Swept in 6 h: 6 searchers, 50 m, open", C.sweep_rate(6, 50, 2.0)*6, "url(#h)"),
    ("Route corridor 10 km x 100 m (5 h)", 10*0.1, "#bbb"),
]
for i, (lab, val, fill) in enumerate(bars):
    y = 78 + i*52
    b += T(292, y + 20, lab, 12, "end") + R(300, y, LX(val) - 300, 34, fill, 1.2) + T(LX(val) + 6, y + 22, f"{val:.2g} km2" if val < 10 else f"{val:.0f} km2", 12)
b += T(450, 440, "A disc of 13 to 254 km2 cannot be swept by a few people in a day (0.45 to 3.6 km2). A planned route and its handrails (fence, road, power line)", 12, "middle")
b += T(450, 458, "are a line of about 1 km2: one team can clear them in an afternoon. Hence: route and handrails first, area search only with many searchers.", 12, "middle")
b += foot(W, H, "Draft; script T11; search speeds 1.0 and 2.0 km/h and spacings 25/50 m are the original's spacings with assumed speeds; not search-and-rescue reviewed.")
save("A01-F22-search-area-vs-sweep-rate.svg", W, H, b, "A01-F22 search area vs sweep")

# ------------------------------------------------------------------ F23 days of food left
W, H = 900, 560
a = Ax(90, 60, 740, 340, (0, 90), (0, 40), range(0, 91, 15), range(0, 41, 10), "Day", "Days of food in hand")
b = title(W, "A01-F23  Days of food left when 14 days are in hand and a fraction f of each day's food comes in (constant f)") + a.frame()
for f, dash, nm in ((0.0, None, "f = 0"), (0.5, "10 4", "f = 0.5"), (0.8, "4 4", "f = 0.8"), (1.0, "2 3", "f = 1.0 (break-even)")):
    p = C.burn(14, f)
    b += PL([(a.X(i), a.Y(v)) for i, v in enumerate(p)], 2.2, dash)
for i_, (f, dash, lab) in enumerate(((0.0, None, "f = 0: empty on day 14"), (0.5, "10 4", "f = 0.5: empty on day 28"), (0.8, "4 4", "f = 0.8: empty on day 70"), (1.0, "2 3", "f = 1.0: holds 14 days (break-even)"))):
    yy = a.Y(26) + i_*18
    b += L(a.X(52), yy, a.X(60), yy, 2.2, dash) + T(a.X(62), yy + 4, lab, 12)
b += L(a.X(0), a.Y(30), a.X(90), a.Y(30), 1.2, "8 3") + T(a.X(91) - 4, a.Y(30) - 6, "30-day trigger", 12, "end")
b += NOTE(70, 472, "Days until empty = D0 / (1 - f). A group that starts with under 30 days is below the original's 30-day trigger from day 0, so apply the rule as a ranking: whichever essential (water, food, fuel, medicine) has the fewest days left is the week's priority. To still hold 14 days on day 90 the group must bring in 100 % of what it eats.", 125)
b += foot(W, H, "Draft; model, not measurement (f is assumed); script T16.")
save("A01-F23-days-of-food-left-vs-income-fraction.svg", W, H, b, "A01-F23 days of food left")

# ------------------------------------------------------------------ F24 sled loads
W, H = 900, 560
a = Ax(90, 60, 740, 340, (0.05, 0.6), (10, 300), [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [10, 20, 50, 100, 200], "Resistance coefficient: friction mu + grade (rise over run)", "Largest sled load (kg)", logy=True)
b = title(W, "A01-F24  Sled load for one 75 kg puller, assuming a sustained pull of 15 % of body weight (110 N)") + a.frame()
ks = np.linspace(0.05, 0.6, 45)
b += PL([(a.X(k), a.Y(C.cap/(C.G*k))) for k in ks], 2.5)
b += R(a.x0, a.Y(37.5), a.w, a.Y(25) - a.Y(37.5), "url(#h)", 0.8)
b += T(a.X(0.52), a.Y(37.5) - 5, "original: 25 to 37.5 kg", 12, "end") + T(a.X(0.52), a.Y(37.5) - 21, "(a third to a half of body weight)", 12, "end")
for k, lab in ((0.05, "packed snow, flat?"), (0.1, "mu 0.1"), (0.3, "deep/wet snow or 10 % hill"), ):
    pass
for k in (0.05, 0.1, 0.2, 0.3, 0.45):
    b += DOT(a.X(k), a.Y(C.cap/(C.G*k))) + T(a.X(k) + 6, a.Y(C.cap/(C.G*k)) - 8, f"{C.cap/(C.G*k):.0f} kg", 12)
b += NOTE(70, 472, "A 10 % grade adds 0.10 to the coefficient. The original's figure is the right size when mu + grade is 0.30 to 0.45 (deep or wet snow, or a steep haul), and conservative on packed flat snow. The friction coefficients (0.05 to 0.15 for a plastic sled on packed snow) and the 15 % pull cap are assumed values, not measurements: weigh a pull with a spring scale and record it.", 125)
b += foot(W, H, "Draft; F = m g (mu + grade); script T12; not field-tested; not print-proofed.")
save("A01-F24-sled-load-vs-resistance.svg", W, H, b, "A01-F24 sled load vs resistance")

# ------------------------------------------------------------------ F25 horizon and light
W, H = 900, 560
b = title(W, "A01-F25  How far a light or a smoke column can be seen at night: light discipline in numbers") + R(300, 60, 540, 330, "#fff", 1.5)
def LX2(v): return 300 + v/25*540
for v in range(0, 26, 5):
    b += L(LX2(v), 60, LX2(v), 390, 0.3, "2 4") + L(LX2(v), 390, LX2(v), 396) + T(LX2(v), 412, f"{v}", 12, "middle")
b += T(570, 432, "Distance at which the source is just visible (km)", 13, "middle")
src = [("candle, 1 cd, bare", 1.0), ("candle behind blanketed window (1 %)", 0.01), ("lantern 10 cd behind a curtain (5 %)", 0.5), ("oil lamp, 10 cd, bare", 10), ("pressure lantern, 100 cd, bare", 100)]
for i, (lab, I) in enumerate(src):
    y = 76 + i*52
    d9 = C.vis_range(I, 0.9)/1000; d7 = C.vis_range(I, 0.7)/1000
    b += T(292, y + 22, lab, 12, "end") + R(300, y, LX2(d9) - 300, 28, "#ccc", 1) + R(300, y + 28, LX2(d7) - 300, 14, "url(#h)", 1) + T(LX2(d9) + 6, y + 20, f"{d9:.1f} km", 12)
b += L(LX2(4.65), 60, LX2(4.65), 390, 1.5, "8 3") + T(LX2(4.65) + 4, 74, "", 11)
b += T(LX2(4.65) + 5, 372, "horizon, eye 1.7 m: 4.7 km", 11) + L(LX2(8.7), 60, LX2(8.7), 390, 1.5, "8 3") + T(LX2(8.7) + 5, 356, "horizon, 6 m: 8.7 km", 11)
b += NOTE(70, 472, "Grey bar: clear air (90 % of the light passes each km); hatched bar: hazy air (70 % per km). Smoke from a 5 m chimney can be seen to about 12.6 km on flat ground by day. The threshold (2e-7 lux) and the source intensities are assumed. The ratios matter: a 1 % window cover cuts the range 10 times, and a 100 cd lantern shows about 6 times farther than a candle in clear air.", 125)
b += foot(W, H, "Draft; Allard's law and horizon geometry, script T14; assumed threshold, not measured; not print-proofed.")
save("A01-F25-visibility-of-light-and-smoke.svg", W, H, b, "A01-F25 visibility of light and smoke")

# ------------------------------------------------------------------ F26 first 90 days
W, H = 960, 580
a = Ax(70, 70, 840, 220, (0, 90), (0, 1), [0, 14, 30, 60, 90], [], "Day after the event", "")
b = title(W, "A01-F26  The first 90 days on one page (original s6): phases, gates and what each gate checks") + R(70, 70, 840, 220, "#fff", 1.5)
phases = [("A  STABILISE", 4, 14, "#eee"), ("B  SECURE", 15, 30, "#ddd"), ("C  STOCK", 31, 60, "#ccc"), ("D  SUSTAIN", 61, 90, "#bbb")]
for nm, d0, d1, fill in phases:
    b += R(a.X(d0), 100, a.X(d1) - a.X(d0), 56, fill, 1.2) + T((a.X(d0) + a.X(d1))/2, 124, nm, 12, "middle", True) + T((a.X(d0) + a.X(d1))/2, 142, f"days {d0}-{d1}", 11, "middle")
b += R(a.X(0), 100, a.X(4) - a.X(0), 56, "#fff", 1.2) + T(a.X(2), 124, "72 h", 11, "middle", True) + T(a.X(2), 142, "Ch1", 11, "middle")
for d in (0, 14, 30, 60, 90):
    b += L(a.X(d), 70, a.X(d), 290, 0.5, "2 4") + L(a.X(d), 290, a.X(d), 296) + T(a.X(d), 312, f"{d}", 12, "middle")
gates = {14: ["two water sources;", "all warm at night;", "latrine and handwash;", "rules and roles written;", "nobody travelled alone"],
         30: ["food, fuel, medicine", "counted in days;", "cache in place;", "2 copies of map;", "overdue plan drilled"],
         60: ["fuel for whole cold", "season (or a plan);", "food plan beyond", "scavenging;", "2 trained per task"],
         90: ["written audit;", "stay/go recorded;", "governance and", "succession agreed;", "next-90-day plan"]}
for d, lines in gates.items():
    xr_ = a.X(d) - 4
    for i, s in enumerate(lines):
        b += T(xr_, 194 + i*17, s, 11, "end")
    b += T(xr_, 176, f"GATE day {d}", 11, "end", True)
# share of food from outside
b += T(70, 346, "Share of the 90 days' food that must still be obtained after day 0, by days of food in hand at the start (script T16):", 13, "start", True)
D0s = [3, 7, 14, 30, 60]
for i, d0 in enumerate(D0s):
    x = 90 + i*170
    b += R(x, 360, 150, 54, "#fff", 1.2) + T(x + 75, 380, f"{d0} days in hand", 12, "middle") + T(x + 75, 402, f"{(1 - d0/90)*100:.0f} % from outside", 13, "middle", True)
b += NOTE(70, 446, "If a gate is missed, extend that phase by a week and fix the weakest item first (original s6.11). Recount water, food, fuel and medicine weekly in days; the smallest is the priority. Six people at 2,500 kcal each need 15,000 kcal a day; a 25 kg sack of rice (about 90,000 kcal) lasts 6 days; 90 days needs 15 sacks, 375 kg, 20 backpack loads of 18.75 kg. Water: 15 L per person per day is 90 kg a day for six; at 1 km one way the haul costs about 2.7 person-hours a day (sled, 30 L per trip, assumed speeds).", 135)
b += foot(W, H, "Draft; phases and gates are the original's s6.1 and s6.11 unchanged; arithmetic from script T13, T16; not print-proofed.")
save("A01-F26-first-90-days-phases-gates-and-supply-share.svg", W, H, b, "A01-F26 first 90 days")
print("figures written")
