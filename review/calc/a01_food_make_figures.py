"""Generates A01-F14..F17 (monochrome SVG). Run: python3 review/calc/a01_food_make_figures.py
Numbers come from the same formulas as review/calc/a01_food_procurement_checks.py (T1, T6, T7, T15)."""
import math, os
import numpy as np
from scipy.special import j0, j1
from scipy.optimize import brentq
OUT = "development/illustrations/A01"
os.makedirs(OUT, exist_ok=True)
H = '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="Helvetica,Arial,sans-serif" font-size="13">\n<rect width="100%%" height="100%%" fill="#fff"/>\n'
def w(name, W, Hh, body, title):
    open(f"{OUT}/{name}", "w").write(H % (W, Hh, W, Hh) + f'<title>{title}</title>\n' + body + "</svg>\n")
def t(x, y, s, size=13, anchor="start", bold=False, rot=None):
    s = s.replace("&", "&amp;")
    r = f' transform="rotate({rot} {x} {y})"' if rot else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}{r}>{s}</text>\n'
def line(x1, y1, x2, y2, sw=1, dash=None, col="#000"):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>\n'
def rect(x, y, wd, h, fill="#fff", sw=1.5):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{wd:.1f}" height="{h:.1f}" fill="{fill}" stroke="#000" stroke-width="{sw}"/>\n'
def arrow(x1, y1, x2, y2):
    a = math.atan2(y2 - y1, x2 - x1); h = 8
    p = f"{x2},{y2} {x2-h*math.cos(a-0.4):.1f},{y2-h*math.sin(a-0.4):.1f} {x2-h*math.cos(a+0.4):.1f},{y2-h*math.sin(a+0.4):.1f}"
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#000" stroke-width="1.5"/><polygon points="{p}" fill="#000"/>\n'
def dim(x1, y1, x2, y2, label, off=0, size=12):
    s = line(x1, y1, x2, y2, 1) + arrow(x1 + (x2-x1)*0.5, y1 + (y2-y1)*0.5, x2, y2) if False else line(x1, y1, x2, y2, 1)
    return s + t((x1+x2)/2 + off, (y1+y2)/2 - 4, label, size, "middle")

# ------------------------------------------------------------- F14 ledger bar (T1)
need = 1_800_000
items = [("80 kg wheat", 280_000, "#cfcfcf"), ("20 kg dried meat", 60_000, "#9a9a9a"),
         ("10 kg rendered fat", 85_000, "#6a6a6a"), ("15 kg dried fish", 41_250, "#e8e8e8")]
have = sum(i[1] for i in items)
X0, X1 = 130, 840; scale = (X1 - X0) / need
b = t(450, 26, "A01-F14  Food ledger check: 6 adults x 2,500 kcal x 120 days (original Vol 1 Ch 5, s5.22 example)", 14, "middle", True)
b += t(X0, 68, "NEED  1,800,000 kcal", 13, "start", True)
b += rect(X0, 76, need * scale, 36, "#fff")
b += t(X0, 150, "HAVE  %s kcal  (%.1f %% of need)" % (f"{have:,}", 100 * have / need), 13, "start", True)
x = X0
for nm, v, f in items:
    b += rect(x, 158, v * scale, 36, f)
    x += v * scale
# legend for have
ly = 214
for k, (nm, v, f) in enumerate(items):
    b += rect(X0 + (k % 2) * 330, ly + (k // 2) * 22, 14, 14, f, 1) + t(X0 + 20 + (k % 2) * 330, ly + 12 + (k // 2) * 22, "%s = %s kcal" % (nm, f"{v:,.0f}"), 12)
gap = need - have
b += t(X0, 292, "GAP  %s kcal" % f"{gap:,}", 13, "start", True)
b += rect(X0 + have * scale, 300, gap * scale, 36, "#fff")
b += f'<rect x="{X0+have*scale:.1f}" y="300" width="{gap*scale:.1f}" height="36" fill="url(#h)" stroke="#000" stroke-width="1.5"/>\n'
b = b.replace('<rect width="100%" height="100%" fill="#fff"/>', '<rect width="100%" height="100%" fill="#fff"/>')
b += t(X0, 366, "Moose-sized kills needed to close the gap:", 13, "start", True)
b += t(X0, 386, "at 200,000 kcal each (original table)  = %.1f" % (gap / 200_000), 13)
b += t(X0, 404, "at 248,000 kcal each (CNF raw moose 124 kcal/100 g x 200 kg edible)  = %.1f" % (gap / 248_000), 13)
b += t(X0, 426, "The original says 'roughly 4': true only if every kill is a 250 kg moose (310,000 kcal -> 4.3). Correction C-A01-FP-1.", 13)
b += t(X0, 456, "Rationing trigger (original): stock under 70 % of need -> start at 75 % rations before hunger. Here stock is 25.9 % of need.", 12)
b += t(450, 490, "Draft; arithmetic by review/calc/a01_food_procurement_checks.py T1. Item kcal/kg are the original's order-of-magnitude values (unverified).", 11, "middle")
b += line(X0, 76, X0, 112, 1) 
svg_defs = '<defs><pattern id="h" patternUnits="userSpaceOnUse" width="8" height="8" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#000" stroke-width="1.2"/></pattern></defs>\n'
open(f"{OUT}/A01-F14-food-ledger-gap.svg", "w").write(H % (900, 510, 900, 510) + "<title>A01-F14 Food ledger gap</title>\n" + svg_defs + b + "</svg>\n")

# ------------------------------------------------------------- F15 core cooling (T15)
k, rho, cp = 0.48, 1060.0, 3500.0
alpha = k / (rho * cp)
def t_core(Dm, h, T0, Ta, Tc):
    R = Dm / 2; Bi = h * R / k
    z = brentq(lambda z: z * j1(z) / j0(z) - Bi, 1e-6, 2.404)
    C1 = 2 * j1(z) / (z * (j0(z) ** 2 + j1(z) ** 2))
    th = (Tc - Ta) / (T0 - Ta)
    return R ** 2 / (alpha * z ** 2) * math.log(C1 / th) / 3600
L, R_, T_, B_ = 110, 720, 70, 450
def X(D): return L + (D - 8) / (32 - 8) * (R_ - L)
def Y(hh): return B_ - hh / 55 * (B_ - T_)
b = t(450, 26, "A01-F15  Hours for the core of a thick, bone-in cut to fall from 38 C to 4 C", 14, "middle", True)
b += rect(L, T_, R_ - L, B_ - T_, "#fff", 1)
for hh in range(0, 56, 10):
    b += line(L, Y(hh), R_, Y(hh), 0.5, "2 3", "#888") + t(L - 8, Y(hh) + 4, str(hh), 12, "end")
for D in range(10, 31, 5):
    b += line(X(D), T_, X(D), B_, 0.5, "2 3", "#888") + t(X(D), B_ + 18, str(D), 12, "middle")
b += line(L, Y(24), R_, Y(24), 1.2, "7 4") + t(L + 6, Y(24) - 5, "24 hours", 12, "start")
curves = [(2, 10, "2 C still air (h 10)", "2 4", 2.2), (0, 10, "0 C still air (h 10)", None, 2.2), (0, 25, "0 C breezy (h 25)", "9 3", 2.2), (-10, 10, "-10 C still air (h 10)", "14 4 3 4", 2.2)]
for Ta, hh, lab, dash, sw in curves:
    pts = " ".join(f"{X(D):.1f},{Y(t_core(D/100, hh, 38, Ta, 4)):.1f}" for D in np.linspace(8, 32, 49))
    b += f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="{sw}"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>\n'
    yy = Y(t_core(0.32, hh, 38, Ta, 4))
    b += line(R_ - 40, yy, R_, yy, sw, dash) + t(R_ + 8, yy + 4, lab, 12)
b += t((L + R_) / 2, B_ + 40, "Diameter of the thickest part of the cut, cm (a hind quarter with the bone in is 20-30 cm)", 13, "middle")
b += t(34, (T_ + B_) / 2, "Hours to reach 4 C at the centre", 13, "middle", False, -90)
b += t(450, 505, "At air 4 C or warmer the core never reaches 4 C: cut thin strips or bone out at once. Cylinder model, ASSUMED meat k 0.48, rho 1060, c 3500; not tested.", 11, "middle")
b += t(450, 521, "Draft; review/calc/a01_food_procurement_checks.py T15 (series checked against finite differences, 0.5 % apart). Cooling time is not a safe-hold time.", 11, "middle")
w("A01-F15-carcass-core-cooling-time.svg", 900, 540, b, "A01-F15 Carcass core cooling time")

# ------------------------------------------------------------- F16 snare set geometry (dimensioned; original values)
b = t(450, 26, "A01-F16  Hare snare set: side view and plan (dimensions from original Vol 1 Ch 5 s5.4.3 and s5.18; unverified)", 14, "middle", True)
# side view (scale 5 px per cm)
gx0, gx1, gy = 60, 840, 330
b += line(gx0, gy, gx1, gy, 2)
b += "".join(line(x, gy, x - 10, gy + 12, 1) for x in range(70, 840, 24))
b += t(60, 60, "SIDE VIEW (scale 5 px = 1 cm; snow or ground at the heavy line)", 13, "start", True)
sx = 180
b += rect(sx - 6, gy - 170, 12, 170, "#bbb", 1.5) + t(sx, gy - 178, "stake or live sapling", 12, "middle")
b += t(sx, gy + 34, "anchor: cannot be chewed through", 12, "middle")
lx = 470; hpx = 55; dpx = 55
cy = gy - hpx - dpx / 2
b += f'<path d="M {sx+6} {gy-140} Q {sx+160} {gy-135} {lx-12} {cy}" fill="none" stroke="#000" stroke-width="2"/>\n'
b += f'<ellipse cx="{lx}" cy="{cy}" rx="10" ry="{dpx/2}" fill="none" stroke="#000" stroke-width="2.2"/>\n'
b += t(lx, cy - dpx / 2 - 10, "running noose (loop edge-on)", 12, "middle")
b += t(sx + 150, gy - 165, "wire 60-80 cm, soft, about 1 mm", 12, "middle")
x1 = lx - 70
b += line(x1, gy, x1, gy - hpx, 1.2) + line(x1 - 6, gy, x1 + 6, gy, 1.2) + line(x1 - 6, gy - hpx, x1 + 6, gy - hpx, 1.2)
b += t(x1 - 12, gy - hpx / 2 + 4, "10-12 cm: bottom of loop above snow", 12, "end")
x2 = lx + 50
b += line(x2, gy - hpx, x2, gy - hpx - dpx, 1.2) + line(x2 - 6, gy - hpx, x2 + 6, gy - hpx, 1.2) + line(x2 - 6, gy - hpx - dpx, x2 + 6, gy - hpx - dpx, 1.2)
b += t(x2 + 12, gy - hpx - dpx / 2 - 8, "loop 10-12 cm across (orig. s5.4.3);", 12)
b += t(x2 + 12, gy - hpx - dpx / 2 + 8, "12-15 cm in orig. s5.18: the two", 12)
b += t(x2 + 12, gy - hpx - dpx / 2 + 24, "passes differ, test against tracks", 12)
# plan view
py = 440
b += t(60, py - 20, "PLAN VIEW: guide sticks funnel the animal into the loop", 13, "start", True)
b += f'<rect x="60" y="{py}" width="780" height="90" fill="none" stroke="#000" stroke-width="1"/>\n'
b += line(60, py + 45, 840, py + 45, 14, None, "#ddd") + t(120, py + 12, "run (flattened trail, pellets, tracks)", 12)
b += line(300, py + 20, 440, py + 38, 3) + line(300, py + 70, 440, py + 52, 3)
b += t(300, py + 86, "guide sticks / brush each side", 12, "start")
b += f'<ellipse cx="470" cy="{py+45}" rx="10" ry="30" fill="none" stroke="#000" stroke-width="2.2"/>\n'
b += arrow(640, py + 45, 500, py + 45) + t(660, py + 28, "animal travel", 12)
b += t(470, py + 105, "set in the middle of a well-used run; mark the set on the trap-line map; keep 100 m or more from camp and paths", 12, "middle")
b += t(450, 580, "Draft. Dimensions are the original's starting values, not tested; check height again after every snowfall. Check at least once a day, ideally twice (s5.4 humane note).", 11, "middle")
w("A01-F16-hare-snare-set-geometry.svg", 900, 596, b, "A01-F16 Hare snare set geometry")

# ------------------------------------------------------------- F17 protein share on lean-meat days (T6)
m_p, m_f = 22.0, 3.0
atw = 4 * m_p + 9 * m_f
pshare = 4 * m_p / atw
fr = [1.0, 0.8, 0.6, 0.4, 0.3]
b = t(450, 26, "A01-F17  Share of a 2,500 kcal day that is protein, by how much comes from lean meat", 14, "middle", True)
L2, R2, T2, B2 = 120, 840, 70, 420
Yf = lambda pc: B2 - pc / 100 * (B2 - T2)
b += rect(L2, T2, R2 - L2, B2 - T2, "#fff", 1)
for pc in range(0, 101, 20):
    b += line(L2, Yf(pc), R2, Yf(pc), 0.5, "2 3", "#888") + t(L2 - 8, Yf(pc) + 4, f"{pc} %", 12, "end")
bw = 90; gapx = (R2 - L2 - bw * len(fr)) / (len(fr) + 1)
for i, f in enumerate(fr):
    x = L2 + gapx + i * (bw + gapx)
    ps = f * pshare * 100
    b += rect(x, Yf(ps), bw, B2 - Yf(ps), "#9a9a9a") + rect(x, Yf(f * 100), bw, Yf(ps) - Yf(f * 100), "#fff", 1)
    b += t(x + bw / 2, Yf(ps) + 18, f"{ps:.0f} %", 13, "middle", True) + t(x + bw / 2, B2 + 18, f"{f:.0%} lean meat", 12, "middle")
    b += t(x + bw / 2, B2 + 34, f"{f*2500/1.24/1000:.1f} kg meat", 12, "middle")
b += line(L2, Yf(35), R2, Yf(35), 2, "8 4") + t(R2 + 6, Yf(35) + 4, "35 %", 12) + t(R2 + 6, Yf(35) + 18, "cap", 12)
b += t(34, (T2 + B2) / 2, "Protein as % of the day's energy", 13, "middle", False, -90)
b += line(L2 + 380, B2 + 65, L2 + 420, B2 + 65, 2, "8 4") + t(L2 + 426, B2 + 70, "35 % cap (original: 30-35 % of calories)", 12) + rect(L2, B2 + 58, 14, 14, "#9a9a9a", 1) + t(L2 + 20, B2 + 70, "protein energy", 12) + rect(L2 + 160, B2 + 58, 14, 14, "#fff", 1) + t(L2 + 180, B2 + 70, "fat in the meat", 12)
b += t(450, 520, "Lean moose-type meat from CNF: protein 22 g, fat 3 g per 100 g (protein = 77 % of its energy). Lean rabbit/hare is 90 % protein, so its ceiling is lower (39 % of calories).", 11, "middle")
b += t(450, 536, "Rule: no more than about 40 % of calories from lean meat or lean fish; make the rest fat and starch. Draft; review/calc/a01_food_procurement_checks.py T4-T6.", 11, "middle")
w("A01-F17-lean-meat-protein-share.svg", 900, 556, b, "A01-F17 Lean meat protein share")
print("figures written")
