"""Draws A08-F11 (water by priority tier) and A08-F12 (free hearers in a very small group). Monochrome SVG.
Run: python3 review/calc/A08_make_mediation_figures.py   Numbers repeat A08_mediation_resources_calc.py S3 and S7."""
from fractions import Fraction as Fr
from math import comb
OUT = "development/illustrations/A08/"
def binom_ge(n, p, m): return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(m, n+1))

# ---- F11 ----
flows = [6000, 4000, 2500, 1620, 1200, 800, 400, 250]
t1, t2, t3 = 300, 720, 600
W, H = 780, 580
x0, x1, y0, y1 = 90, 740, 80, 440
maxf = 6000
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif" font-size="13" fill="#000">',
 '<defs><pattern id="h1" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#fff"/><path d="M0,6 L6,0" stroke="#000" stroke-width="1"/></pattern>'
 '<pattern id="h2" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#fff"/><path d="M0,0 L6,6" stroke="#000" stroke-width="1"/></pattern>'
 '<pattern id="h3" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="4" fill="#fff"/><circle cx="2" cy="2" r="0.9" fill="#000"/></pattern></defs>',
 f'<rect width="{W}" height="{H}" fill="#fff"/>',
 f'<text x="{W/2}" y="26" text-anchor="middle" font-size="16" font-weight="bold">Figure A08-F11. Who gets the water as the spring falls (village of 60, 12 cattle, 20 goats)</text>',
 f'<text x="{W/2}" y="46" text-anchor="middle" font-size="12">Litres per day by priority tier. Needs: drinking 300, hygiene and fire 720, stock 600 (Vol08 Ch2 R15). Script S3.</text>']
for v in range(0, 6001, 1000):
    y = y1 - (y1-y0)*v/maxf
    s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-8}" y="{y+4:.1f}" text-anchor="end">{v}</text>')
bw = (x1-x0)/len(flows)
for i, fl in enumerate(flows):
    a1 = min(fl, t1); r = fl-a1; a2 = min(r, t2); r -= a2; a3 = min(r, t3); r -= a3
    xb = x0 + i*bw + bw*0.15; w = bw*0.7
    base = y1
    for amt, fill in ((a1, "#000"), (a2, "url(#h1)"), (a3, "url(#h2)"), (r, "url(#h3)")):
        if amt <= 0: continue
        h = (y1-y0)*amt/maxf
        s.append(f'<rect x="{xb:.1f}" y="{base-h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="#000" stroke-width="1"/>')
        base -= h
    s.append(f'<text x="{xb+w/2:.1f}" y="{y1+18}" text-anchor="middle">{fl}</text>')
s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#000" stroke-width="1.5"/><line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="#000" stroke-width="1.5"/>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+40}" text-anchor="middle">Spring flow, litres per day (measure it with a bucket and a clock)</text>')
s.append(f'<text x="24" y="{(y0+y1)/2}" text-anchor="middle" transform="rotate(-90 24 {(y0+y1)/2})">Litres per day delivered</text>')
lx, ly = 470, 80
for k, (fill, lab) in enumerate((("#000", "1 Drinking and cooking (300)"), ("url(#h1)", "2 Hygiene, sanitation, fire (720)"), ("url(#h2)", "3 Livestock (600)"), ("url(#h3)", "4 Crops and industry (what is left)"))):
    s.append(f'<rect x="{lx}" y="{ly+k*20}" width="22" height="14" fill="{fill}" stroke="#000"/><text x="{lx+30}" y="{ly+12+k*20}">{lab}</text>')
s.append('<text x="90" y="515" font-size="12">At 1,620 L/day and below: no crop or industry water; below that, stock water falls short.</text>')
s.append('<text x="90" y="533" font-size="12">The gathering (not the warden) decides which animals go. Below 1,020: hygiene and fire water cut.</text>')
s.append('<text x="90" y="551" font-size="12">Below 300: people themselves short; emergency.</text>')
s.append('</svg>')
open(OUT+"A08-F11-water-by-priority-tier.svg", "w").write("\n".join(s))

# ---- F12 ----
W, H = 760, 570
x0, x1, y0, y1 = 90, 720, 80, 440
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif" font-size="13" fill="#000">',
 f'<rect width="{W}" height="{H}" fill="#fff"/>',
 f'<text x="{W/2}" y="26" text-anchor="middle" font-size="16" font-weight="bold">Figure A08-F12. Can a very small group find three impartial hearers?</text>',
 f'<text x="{W/2}" y="46" text-anchor="middle" font-size="12">Chance of at least 3 adults free of conflict, two parties excluded; each other adult conflicted with chance q. Script S7.</text>']
for v in range(0, 101, 25):
    y = y1-(y1-y0)*v/100
    s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-8}" y="{y+4:.1f}" text-anchor="end">{v}%</text>')
Ns = list(range(5, 31))
def X(N): return x0 + (x1-x0)*(N-5)/25
for N in (5, 10, 15, 20, 25, 30):
    s.append(f'<line x1="{X(N):.1f}" y1="{y1}" x2="{X(N):.1f}" y2="{y1+5}" stroke="#000"/><text x="{X(N):.1f}" y="{y1+20}" text-anchor="middle">{N}</text>')
styles = {20: "0", 30: "8,4", 40: "2,3", 50: "10,3,2,3"}
for qn, dash in styles.items():
    q = Fr(qn, 100)
    pts = " ".join(f"{X(N):.1f},{y1-(y1-y0)*float(binom_ge(N-2, 1-q, 3)):.1f}" for N in Ns)
    s.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/>')
yy = y1-(y1-y0)*0.9
s.append(f'<line x1="{x0}" y1="{yy:.1f}" x2="{x1}" y2="{yy:.1f}" stroke="#000" stroke-width="1" stroke-dasharray="1,4"/><text x="{x1-4}" y="{yy-5:.1f}" text-anchor="end" font-size="12">90% line</text>')
s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#000" stroke-width="1.5"/><line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="#000" stroke-width="1.5"/>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+44}" text-anchor="middle">Adults in the group (N)</text>')
s.append(f'<text x="26" y="{(y0+y1)/2}" text-anchor="middle" transform="rotate(-90 26 {(y0+y1)/2})">Chance of 3 or more free hearers</text>')
for k, (qn, dash) in enumerate(styles.items()):
    ly = 330+k*20
    s.append(f'<line x1="480" y1="{ly}" x2="530" y2="{ly}" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/><text x="538" y="{ly+4}">q = {qn/100:.1f}</text>')
s.append('<text x="480" y="318" font-size="12" font-weight="bold">q = chance a given adult is conflicted</text>')
s.append('<text x="90" y="520" font-size="12">90% is reached at N = 7, 8, 9 and 11 adults for q = 0.2, 0.3, 0.4 and 0.5.</text>')
s.append('<text x="90" y="538" font-size="12">Conflicts cluster in real groups (kin share ties), so treat these as best cases.</text>')
s.append('</svg>')
open(OUT+"A08-F12-free-hearers-in-a-very-small-group.svg", "w").write("\n".join(s))
