"""Make A08-F04 (panel capture) and A08-F05 (finder's share) monochrome SVGs. Run from repo root."""
from fractions import Fraction as Fr
from math import comb
OUT = "development/illustrations/A08/"
def p_at_least(N, F, k, m):
    return float(Fr(sum(comb(F, j)*comb(N-F, k-j) for j in range(m, min(F, k)+1)), comb(N, k)))
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 520" width="760" height="520" font-family="Helvetica,Arial,sans-serif" font-size="13" fill="#000">\n<rect width="760" height="520" fill="#fff"/>\n'
X0, X1, Y0, Y1 = 90, 720, 440, 80
def axes(xmax, xlab, ylab, xticks, ytop=1.0, ystep=0.25):
    s = ""
    v = 0.0
    while v <= ytop+1e-9:
        y = Y0-(Y0-Y1)*v/ytop
        s += f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="#bbb" stroke-width="0.7"/><text x="{X0-8}" y="{y+4:.1f}" text-anchor="end">{v:.2f}</text>\n'
        v += ystep
    for t in xticks:
        x = X0+(X1-X0)*t/xmax
        s += f'<line x1="{x:.1f}" y1="{Y0}" x2="{x:.1f}" y2="{Y0+5}" stroke="#000"/><text x="{x:.1f}" y="{Y0+20}" text-anchor="middle">{t}</text>\n'
    s += f'<line x1="{X0}" y1="{Y1}" x2="{X0}" y2="{Y0}" stroke="#000" stroke-width="1.5"/><line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="#000" stroke-width="1.5"/>\n'
    s += f'<text x="{(X0+X1)//2}" y="{Y0+44}" text-anchor="middle">{xlab}</text>\n'
    s += f'<text x="26" y="{(Y0+Y1)//2}" text-anchor="middle" transform="rotate(-90 26 {(Y0+Y1)//2})">{ylab}</text>\n'
    return s
def path(pts, xmax, ytop, dash):
    d = " ".join(("M" if i == 0 else "L")+f"{X0+(X1-X0)*x/xmax:.1f},{Y0-(Y0-Y1)*y/ytop:.1f}" for i, (x, y) in enumerate(pts))
    return f'<path d="{d}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/>\n'
# F04
N = 60
s = HEAD + '<text x="380" y="26" text-anchor="middle" font-size="16" font-weight="bold">Figure A08-F04. Chance a faction holds a panel majority (panel drawn by lot, community of 60)</text>\n'
s += '<text x="380" y="46" text-anchor="middle" font-size="12">Exact hypergeometric values, review/calc/A08_justice_calc.py section S1. Axes fixed 0-60 % and 0-1.</text>\n'
s += axes(60, "Faction share of the 60 eligible adults (%)", "Probability faction has a majority of the panel", range(0, 61, 10))
styles = {3: "none", 5: "8,4", 9: "2,3"}
for k, dash in styles.items():
    pts = [(pct, p_at_least(N, round(N*pct/100), k, k//2+1)) for pct in range(0, 61, 2)]
    s += path(pts, 60, 1.0, dash if dash != "none" else "0")
yy = 118
for k, dash in styles.items():
    s += f'<line x1="130" y1="{yy}" x2="180" y2="{yy}" stroke="#000" stroke-width="2" stroke-dasharray="{dash if dash!="none" else "0"}"/><text x="188" y="{yy+4}">panel of {k} (majority {k//2+1})</text>\n'
    yy += 20
s += '<text x="130" y="205" font-size="12">At 50 % every odd panel is a coin toss:</text><text x="130" y="221" font-size="12">a larger panel only helps a minority.</text>\n'
s += '<text x="130" y="237" font-size="12">Example: 30 % faction, panel 5 -> 0.154</text>\n</svg>\n'
open(OUT+"A08-F04-panel-capture-by-lot.svg", "w").write(s)
# F05
s = HEAD + '<text x="380" y="26" text-anchor="middle" font-size="16" font-weight="bold">Figure A08-F05. Finder\'s share needed to make honest reporting pay</text>\n'
s += '<text x="380" y="46" text-anchor="middle" font-size="12">s = (1 - d) - d F/V (not below 0). d = chance a concealed find is detected; F = fine; V = value. Script section S7.</text>\n'
s += axes(1.0, "Chance that concealing a find is detected (d)", "Finder's share of value needed (s)", [0, 0.2, 0.4, 0.6, 0.8, 1.0])
for x, dash, lab in ((0.0, "0", "F = 0 (no fine)"), (0.5, "8,4", "F = 0.5 V"), (1.0, "2,3", "F = V (restitution doubled)")):
    pts = [(d/50, max(0.0, (1-d/50)-(d/50)*x)) for d in range(0, 51)]
    s += path(pts, 1.0, 1.0, dash)
yy = 118
for x, dash, lab in ((0.0, "0", "F = 0 (no fine)"), (0.5, "8,4", "F = 0.5 V"), (1.0, "2,3", "F = V")):
    s += f'<line x1="560" y1="{yy}" x2="610" y2="{yy}" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/><text x="618" y="{yy+4}">{lab}</text>\n'
    yy += 20
yband = lambda v: Y0-(Y0-Y1)*v
s += f'<rect x="{X0}" y="{yband(0.25):.1f}" width="{X1-X0}" height="{yband(0.10)-yband(0.25):.1f}" fill="#000" fill-opacity="0.10" stroke="#000" stroke-dasharray="4,3"/>\n'
s += f'<text x="{X0+10}" y="{yband(0.175):.1f}" font-size="12">Shaded: the 10-25 % finder\'s share of Vol08 Ch2 s7.4</text>\n</svg>\n'
open(OUT+"A08-F05-finders-share-vs-detection.svg", "w").write(s)
