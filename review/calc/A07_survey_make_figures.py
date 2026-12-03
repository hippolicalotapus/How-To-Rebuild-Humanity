"""Draws A07-F05 (levelling run and reciprocal levelling) and A07-F06 (traverse and river width).
Run: python3 review/calc/A07_survey_make_figures.py   (numbers come from the worked examples checked in A07_survey_calc.py)"""
from math import cos, sin, radians, hypot, atan2, degrees
OUT = "development/illustrations/A07/"
def svg(name, W, H, title, body):
    open(OUT+name, "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="serif" font-size="13">\n<title>%s</title>\n<rect width="%d" height="%d" fill="#fff" stroke="#000"/>\n%s\n</svg>\n' % (W, H, W, H, title, W, H, "\n".join(body)))
def T(x, y, t, a="start", bold=False, size=None):
    return '<text x="%.1f" y="%.1f" text-anchor="%s"%s%s>%s</text>' % (x, y, a, ' font-weight="bold"' if bold else "", ' font-size="%d"' % size if size else "", t)
def L(x1, y1, x2, y2, w=1, dash=None):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="%s"%s/>' % (x1, y1, x2, y2, w, ' stroke-dasharray="%s"' % dash if dash else "")
# ---------------- F05
b = []
b.append(T(450, 24, "Figure A07-F05. Differential levelling run and reciprocal levelling (NOT TO SCALE)", "middle", True, 16))
b.append(T(16, 48, "Panel 1. The worked run of Ch1E section 7B: BM 100.00 m to B 99.47 m, two set-ups (heights in metres)", bold=True))
# vertical scale: 1 m = 70 px, datum at y=330 for elevation 98.0
def yv(z): return 330 - (z-98.0)*70
xs = {"BM": 100, "TP": 380, "B": 740}
# ground profile
pts = [(60, yv(100.0)), (100, yv(100.0)), (250, yv(99.8)), (380, yv(99.22)), (560, yv(99.35)), (740, yv(99.47)), (820, yv(99.47))]
b.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="2"/>' % " ".join("%.1f,%.1f" % p for p in pts))
def ground(x):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if x1 <= x <= x2: return y1 + (y2-y1)*(x-x1)/(x2-x1)
    return pts[-1][1]
# set-up 1 at x=240, HI 101.52 ; set-up 2 at x=560, HI 100.32
for (xi, hi, lab) in ((240, 101.52, "Set-up 1"), (560, 100.32, "Set-up 2")):
    b.append(L(xi-170 if xi == 240 else xi-190, yv(hi), xi+200 if xi == 240 else xi+210, yv(hi), 1, "6,3"))
    b.append(T(xi, yv(hi)-10, "%s: HI = %.2f" % (lab, hi), "middle"))
    b.append('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.5"/>' % (xi, yv(hi)+2, xi-10, yv(hi)+26, xi+10, yv(hi)+26))
    gy = ground(xi)
    b.append(L(xi, yv(hi)+26, xi-14, gy, 1.5)); b.append(L(xi, yv(hi)+26, xi+14, gy, 1.5))
# rods
def rod(x, ztop, zfoot, label, reading):
    xs_ = '<rect x="%.1f" y="%.1f" width="10" height="%.1f" fill="none" stroke="#000" stroke-width="1.5"/>' % (x-5, yv(ztop), yv(zfoot)-yv(ztop))
    return [xs_, T(x, yv(zfoot)+16, label, "middle"), T(x+10, (yv(ztop)+yv(zfoot))/2, reading)]
b += rod(100, 101.52, 100.0, "BM 100.00", "BS 1.52")
b += rod(380, 101.52, 99.22, "TP 99.22", "FS 2.30")
b.append(T(380, yv(99.22)+32, "(rod stays on this peg: turning point)", "middle", size=11))
# second set-up readings
b += rod(404, 100.32, 99.22, "", "BS 1.10")
b += rod(740, 100.32, 99.47, "B 99.47", "FS 0.85")
b.append(T(16, 372, "Check: sum BS - sum FS = (1.52 + 1.10) - (2.30 + 0.85) = -0.53; 100.00 - 0.53 = 99.47 = last elevation.", size=13))
b.append(T(16, 390, "Set the instrument about midway between rods: equal back and fore distances cancel curvature, refraction and a tilted line of sight.", size=13))
# Panel 2 reciprocal
b.append(T(16, 424, "Panel 2. Reciprocal levelling across a river (worked example of the original D.2; D1 = near A - far B, D2 = far A - near B)", bold=True))
b.append(L(60, 540, 840, 540, 2))
b.append(T(70, 562, "Bank A"));   b.append(T(790, 562, "Bank B"))
for xx in (66, 834):
    b.append('<rect x="%d" y="470" width="10" height="70" fill="none" stroke="#000" stroke-width="1.5"/>' % (xx-5))
b.append(T(66, 458, "staff A", "middle", size=12)); b.append(T(834, 458, "staff B", "middle", size=12))
for xx, lab in ((130, "set 1 (near A)"), (770, "set 2 (near B)")):
    b.append('<polygon points="%d,486 %d,506 %d,506" fill="none" stroke="#000" stroke-width="1.5"/>' % (xx, xx-9, xx+9))
    b.append(L(xx, 506, xx-12, 540, 1.5)); b.append(L(xx, 506, xx+12, 540, 1.5)); b.append(T(xx, 580, lab, "middle", size=12))
b.append(L(130, 488, 829, 488, 1, "6,3")); b.append(T(450, 482, "set 1 sight: A 1.25 (near), B 2.05 (far); D1 = 1.25 - 2.05 = -0.80", "middle", size=12))
b.append(L(71, 496, 770, 496, 1, "2,3")); b.append(T(450, 516, "set 2 sight: B 1.30 (near), A 0.60 (far); D2 = 0.60 - 1.30 = -0.70", "middle", size=12))
b.append(T(450, 536, "river about 300 m", "middle", size=12))
b.append(T(60, 600, "True B - A = (D1 + D2)/2 = -0.75 m (B lower).  Error in each far reading = (D2 - D1)/2 = 0.05 m.  Curvature and refraction at 300 m are only about 6 mm,", size=13))
b.append(T(60, 618, "so a 50 mm error means the level itself is out of adjustment (test it, section 13). Take both sets within an hour, in calm weather.", size=13))
svg("A07-F05-levelling-run-and-reciprocal.svg", 900, 635, "A07-F05 Differential levelling run with backsight, foresight and turning point, and reciprocal levelling across a river", b)
# ---------------- F06 traverse + river
b = []
b.append(T(450, 24, "Figure A07-F06. Compass-and-chain traverse closure, and river width by congruent triangles (NOT TO SCALE for panel 2)", "middle", True, 16))
b.append(T(16, 48, "Panel 1. Traverse ABCD of the original 7.6 (1.5 px per m); dashed = as measured, solid = after Bowditch adjustment", bold=True))
legs = [(120.0, 80), (90.0, 170), (130.0, 262), (86.5, 357)]
sc = 1.0  # px per m (see title)
ox, oy = 150, 105
def pt(e, n): return (ox + e*sc*1.5, oy - n*sc*1.5)
raw = [(0.0, 0.0)]
for Ld, br in legs:
    raw.append((raw[-1][0] + Ld*sin(radians(br)), raw[-1][1] + Ld*cos(radians(br))))
adj = [(0.0, 0.0), (118.02, 20.70), (133.54, -68.04), (4.64, -86.28), (0.0, 0.0)]
# shift for display
def P(p): return pt(p[0], p[1] - 0)
b.append('<polyline points="%s" fill="none" stroke="#000" stroke-width="1.2" stroke-dasharray="5,3"/>' % " ".join("%.1f,%.1f" % P(p) for p in raw))
b.append('<polygon points="%s" fill="none" stroke="#000" stroke-width="2"/>' % " ".join("%.1f,%.1f" % P(p) for p in adj[:-1]))
for lab, p in zip("ABCD", adj[:-1]):
    x, y = P(p); b.append('<circle cx="%.1f" cy="%.1f" r="3.5" fill="#000"/>' % (x, y)); b.append(T(x+8, y-8, lab, bold=True))
ex, ey = P(raw[-1]); b.append('<circle cx="%.1f" cy="%.1f" r="3.5" fill="none" stroke="#000"/>' % (ex, ey)); b.append(T(ex-70, ey-12, "A' (end of walk)", size=11))
b.append(T(560, 80, "Sum of northings +0.49 m, eastings +0.54 m", size=13))
b.append(T(560, 100, "Closing error 0.73 m in 426.5 m = 1 in 581", size=13))
b.append(T(560, 120, "Correction to a leg = -(total error) x leg / perimeter", size=13))
b.append(T(560, 150, "Area (shoelace, adjusted) = 11,000 m2 = 1.10 ha", size=13))
b.append(T(560, 190, "How good is a compass traverse? (this field, simulated)", bold=True))
b.append(T(560, 210, "bearing error sd 0.25 deg: median closure 1 in 540", size=13))
b.append(T(560, 228, "bearing error sd 0.50 deg: median closure 1 in 276", size=13))
b.append(T(560, 246, "bearing error sd 1.00 deg: median closure 1 in 139", size=13))
b.append(T(560, 264, "1 in 500 needs the bearing error under about 0.27 deg", size=13))
b.append(T(16, 300, "Bearings are clockwise from north; north is at the top. Keep iron (knife, belt buckle, chain) away from the compass.", size=12))
# panel 2
b.append(T(16, 372, "Panel 2. River width without crossing (original 7.4C): triangles ABT and CBD are congruent when AB = BC", bold=True))
ax, ay = 120, 470   # A
bx, by = 360, 470   # B
cx, cy = 600, 470   # C
tx, ty = 120, 410   # T across the river (upstream of figure; draw river on top)
dx, dy = 600, 530
b.append(L(40, 440, 820, 440, 1, "2,4")); b.append(T(780, 434, "far bank", "end", size=11))
b.append(L(40, 470, 820, 470, 1, "2,4")); b.append(T(780, 488, "near bank (base line)", "end", size=11))
b.append(L(tx, ty+16, ax, ay, 1.5)); b.append(L(ax, ay, cx, cy, 1.5)); b.append(L(cx, cy, dx, dy, 1.5)); b.append(L(tx, ty+16, dx, dy, 1, "6,3"))
for lab, x, y in (("T (tree)", tx, ty+10), ("A", ax, ay+16), ("B", bx, by+16), ("C", cx, cy+16), ("D", dx, dy+16)):
    b.append('<circle cx="%d" cy="%d" r="3.5" fill="#000"/>' % (x, y - (16 if lab[0] != "T" else 10) + (16 if False else 0)))
    b.append(T(x+8, y-4, lab, bold=True))
b.append(T(240, 464, "AB = 30 m", "middle", size=12)); b.append(T(480, 464, "BC = 30 m", "middle", size=12))
b.append(T(612, 505, "CD = 47 m = AT", size=12))
b.append(T(16, 575, "If AB and BC differ, the width is CD x AB / BC. The walked line must be 90 deg to AT: 1 deg off gives +2.8 %, 2 deg +5.7 %, 5 deg +15 % (script T10).", size=13))
svg("A07-F06-traverse-closure-and-river-width.svg", 900, 595, "A07-F06 Traverse closure and Bowditch adjustment, and river width by congruent triangles", b)
print("ok")
