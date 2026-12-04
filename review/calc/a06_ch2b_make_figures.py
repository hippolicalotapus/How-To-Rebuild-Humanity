#!/usr/bin/env python3
"""Figures A06-P15..P17 for A06 Ch2B. Same constants as a06_ch2b_chimney_masonry_calc.py. Monochrome SVG."""
import math, os
OUT = "development/illustrations/A06"
TS = "20261204T190000Z"
P = 101325.0 * (1 - 2.25577e-5 * 650.0) ** 5.25588
R, G = 287.05, 9.81
def K(c): return c + 273.15
CP, HW, STO = 1100.0, 15.0e6, 5.7
def mflow(kw, ex=1.0): return kw * 1000 / HW * (1 + STO * (1 + ex))
UP = {"bare steel, outdoors -33 C": (0.478 * 14.0, -33.0, "7 3"),
      "1-wythe brick, outdoors -33 C": (1.16 / (0.1 + 0.015 + 0.11 / 0.7 + 0.04), -33.0, "2 3"),
      "1-wythe brick, inside house": (1.16 / (0.1 + 0.015 + 0.11 / 0.7 + 0.13), 15.0, ""),
      "insulated metal, outdoors -33 C": (0.60 / (0.1 + 0.025 / 0.04 + 0.04), -33.0, "12 4 2 4")}
def head(w, h, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="12" fill="none" stroke="#000" stroke-width="1.5">\n'
            f'<title>{title}</title>\n<rect width="{w}" height="{h}" fill="#fff" stroke="none"/>\n')
def txt(x, y, s, size=12, anchor="start", bold=False):
    b = ' font-weight="bold"' if bold else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="#000" stroke="none" text-anchor="{anchor}"{b}>{s}</text>\n'

# ---- P15 temperature vs height, 10 kW
w, h = 800, 520
x0, y0, x1, y1 = 80, 440, 740, 70
def X(hm): return x0 + (x1 - x0) * hm / 6.0
def Y(t): return y0 - (y0 - y1) * (t + 40) / (300 + 40)
s = head(w, h, "A06-P15 Flue gas temperature up the chimney")
s += txt(20, 24, "A06-P15  Flue gas temperature up a chimney: 10 kW fire, stove exit 250 C (model, not tested)", 14, bold=True)
s += f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}"/>\n'
for hm in range(0, 7):
    s += f'<line x1="{X(hm)}" y1="{y0}" x2="{X(hm)}" y2="{y0+5}"/>' + txt(X(hm), y0 + 20, str(hm), 11, "middle")
for t in range(-40, 301, 40):
    s += f'<line x1="{x0-5}" y1="{Y(t)}" x2="{x0}" y2="{Y(t)}"/>' + txt(x0 - 8, Y(t) + 4, str(t), 11, "end")
s += txt((x0 + x1) / 2, y0 + 42, "height above stove collar (m)", 12, "middle") + txt(10, 60, "gas C", 12)
s += f'<line x1="{x0}" y1="{Y(120)}" x2="{x1}" y2="{Y(120)}" stroke-dasharray="1 3"/>' + txt(x1 - 4, Y(120) - 6, "120 C: below this creosote and condensation risk rises (source excerpt)", 11, "end")
m = mflow(10)
ly = 90
for name, (up, tamb, dash) in UP.items():
    L = m * CP / up
    pts = " ".join(f"{X(hm/20):.1f},{Y(tamb + (250 - tamb) * math.exp(-(hm/20) / L)):.1f}" for hm in range(0, 121))
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s += f'<polyline points="{pts}" stroke-width="2"{d}/>\n'
    s += f'<line x1="{x0+330}" y1="{ly}" x2="{x0+370}" y2="{ly}" stroke-width="2"{d}/>' + txt(x0 + 378, ly + 4, name, 11)
    ly += 20
s += txt(20, 500, "m cp = 9.1 W/K (10 kW, twice stoichiometric air); L = m cp / (U P). Script: review/calc/a06_ch2b_chimney_masonry_calc.py s3. Inputs ASSUMED.", 10)
s += "</svg>\n"
open(f"{OUT}/A06-P15-flue-gas-temperature-up-the-chimney-{TS}.svg", "w").write(s)

# ---- P16 draft vs height
x0, y0, x1, y1 = 80, 440, 740, 70
def X2(hm): return x0 + (x1 - x0) * hm / 8.0
def Y2(pa): return y0 - (y0 - y1) * pa / 60.0
s = head(w, h, "A06-P16 Stack draft versus height")
s += txt(20, 24, "A06-P16  Stack draft at 650 m elevation: mean flue gas temperature 120 C and 200 C", 14, bold=True)
s += f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}"/>\n'
for hm in range(0, 9):
    s += f'<line x1="{X2(hm)}" y1="{y0}" x2="{X2(hm)}" y2="{y0+5}"/>' + txt(X2(hm), y0 + 20, str(hm), 11, "middle")
for pa in range(0, 61, 10):
    s += f'<line x1="{x0-5}" y1="{Y2(pa)}" x2="{x0}" y2="{Y2(pa)}"/>' + txt(x0 - 8, Y2(pa) + 4, str(pa), 11, "end")
s += txt((x0 + x1) / 2, y0 + 42, "chimney height H (m)", 12, "middle") + txt(10, 60, "Pa", 12)
s += f'<rect x="{x0}" y="{Y2(25)}" width="{x1-x0}" height="{Y2(12.5)-Y2(25)}" stroke-dasharray="3 3" fill="none"/>' + txt(x0 + 6, Y2(25) + 14, "stove needs 12.5-25 Pa at the collar (0.05-0.10 in w.c., source excerpt)", 11)
def draft(H, to, tg): return G * H * P / R * (1 / K(to) - 1 / K(tg))
cases = [("-33 C out, gas 200 C", -33, 200, "", 2), ("-33 C out, gas 120 C", -33, 120, "7 3", 2), ("+15 C out, gas 200 C", 15, 200, "2 3", 2), ("+15 C out, gas 120 C", 15, 120, "12 4 2 4", 2)]
ly = 100
for name, to, tg, dash, sw in cases:
    pts = " ".join(f"{X2(i/10):.1f},{Y2(draft(i/10, to, tg)):.1f}" for i in range(0, 81))
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s += f'<polyline points="{pts}" stroke-width="{sw}"{d}/>\n'
    s += f'<line x1="{x0+30}" y1="{ly+60}" x2="{x0+70}" y2="{ly+60}" stroke-width="2"{d}/>' + txt(x0 + 78, ly + 64, name, 11)
    ly += 20
s += txt(20, 500, "dP = g H p/R (1/To - 1/Tg), p = 93.8 kPa. Draft is lost where the gas cools: use the mean gas temperature (P15), not the stove-exit value.", 10)
s += "</svg>\n"
open(f"{OUT}/A06-P16-stack-draft-versus-height-{TS}.svg", "w").write(s)

# ---- P17 chimney section
w, h = 800, 620
s = head(w, h, "A06-P17 Masonry chimney section")
s += txt(20, 24, "A06-P17  Masonry chimney through a wood-frame house: section (not to scale; dimensions in mm)", 14, bold=True)
cx = 330
# ground, footing
s += f'<line x1="40" y1="500" x2="560" y2="500" stroke-width="2"/>' + txt(44, 494, "ground", 11)
s += f'<rect x="{cx-170}" y="530" width="340" height="60"/>' + txt(cx, 565, "own footing: 600 mm wider each side than stack", 11, "middle")
s += f'<line x1="{cx-170}" y1="590" x2="{cx+170}" y2="590"/>'
s += f'<line x1="40" y1="590" x2="{cx-170}" y2="590" stroke-dasharray="4 3"/>' + txt(44, 584, "below frost depth", 11)
# stack: outer 2 wythes from y=500 to y=90
s += f'<rect x="{cx-70}" y="100" width="140" height="430"/>'
s += f'<rect x="{cx-35}" y="100" width="70" height="430" stroke-dasharray="3 3"/>' + txt(cx, 330, "liner", 11, "middle")
# floor line, ceiling, roof
s += f'<line x1="60" y1="470" x2="{cx-100}" y2="470"/><line x1="{cx+100}" y1="470" x2="560" y2="470"/>' + txt(64, 464, "floor (on plinth)", 11)
s += f'<line x1="60" y1="330" x2="{cx-100}" y2="330"/><line x1="{cx+100}" y1="330" x2="560" y2="330"/>' + txt(64, 324, "ceiling / loft floor", 11)
s += f'<line x1="{cx-100}" y1="470" x2="{cx-100}" y2="330" stroke-dasharray="1 4"/>'
# roof slope lines
s += f'<line x1="60" y1="250" x2="{cx-100}" y2="180"/><line x1="{cx+100}" y1="180" x2="560" y2="250"/>'
s += txt(64, 244, "roof", 11)
# air gap marking and firestops
s += f'<line x1="{cx-100}" y1="330" x2="{cx-100}" y2="180"/><line x1="{cx+100}" y1="330" x2="{cx+100}" y2="180"/>'
s += txt(cx - 105, 255, "50 mm open", 10, "end") + txt(cx - 105, 267, "air gap", 10, "end")
s += f'<line x1="{cx-100}" y1="320" x2="{cx-70}" y2="320" stroke-width="4"/><line x1="{cx+70}" y1="320" x2="{cx+100}" y2="320" stroke-width="4"/>' + txt(cx + 108, 324, "metal fire-stop, non-combustible", 10)
# cap
s += f'<rect x="{cx-85}" y="82" width="170" height="18"/>' + txt(cx + 95, 96, "cap with drip edge", 11)
# hearth and firebox
s += f'<rect x="{cx-170}" y="470" width="130" height="30"/>' + txt(cx - 105, 490, "hearth", 11, "middle")
s += f'<path d="M {cx-70} 470 L {cx-70} 400 L {cx-110} 400 L {cx-110} 470" />' + txt(60, 436, "stove pipe thimble", 10)
s += f'<rect x="{cx+70}" y="440" width="36" height="30"/>' + txt(cx + 112, 460, "cleanout door", 10)
# dimension: 3-2-10
s += f'<line x1="{cx+210}" y1="180" x2="{cx+210}" y2="100"/>' + txt(cx + 218, 144, "0.91 m min above roof", 10)
s += f'<line x1="{cx+205}" y1="100" x2="{cx+215}" y2="100"/><line x1="{cx+205}" y1="180" x2="{cx+215}" y2="180"/>'
s += txt(600, 80, "Height rule (IRC R1003.9 excerpt):", 11, bold=True) + txt(600, 96, "0.91 m above roof exit and", 11) + txt(600, 112, "0.61 m above anything within", 11) + txt(600, 128, "3.05 m horizontally", 11)
s += txt(600, 200, "Flue and wall:", 11, bold=True) + txt(600, 216, "liner continuous, plumb, smooth", 11) + txt(600, 232, "wall 110 mm brick min (220 exposed)", 11) + txt(600, 248, "1 cm sand or ash gap liner to brick", 11)
s += txt(600, 280, "Draft test:", 11, bold=True) + txt(600, 296, "small dry fires 3-5 days first", 11) + txt(600, 312, "then damp-straw smoke test", 11)
s += txt(20, 610, "Clearance 50 mm air space is the code value (IRC R1003.18 excerpt); the original gives 50 mm, use 100 mm if unsure. Not to scale. Not specialist-reviewed.", 10)
s += "</svg>\n"
open(f"{OUT}/A06-P17-masonry-chimney-section-and-height-rule-{TS}.svg", "w").write(s)
print("ok")
