"""Generates A08-F06..F08 SVGs (monochrome, fixed axes) from the same numbers as A08_economy_calc.py."""
from fractions import Fraction as Fr
import os
OUT = "development/illustrations/A08"
os.makedirs(OUT, exist_ok=True)
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 520" width="760" height="520" font-family="Helvetica,Arial,sans-serif" font-size="13" fill="#000">\n<rect width="760" height="520" fill="#fff"/>\n'

def title(t, sub):
    return f'<text x="380" y="26" text-anchor="middle" font-size="16" font-weight="bold">{t}</text>\n<text x="380" y="46" text-anchor="middle" font-size="12">{sub}</text>\n'

# ---------- F06 bars: percent of slips MISSED by casting out 9s and 11s
data = [("Single digit\nwrong", 1.818, 0.0), ("Two neighbouring\ndigits swapped", 100.0, 0.0),
        ("Digits swapped\nwith one between", 100.0, 100.0), ("Stray zero\nadded at end", 100.0, 9.09),
        ("Any other\nrandom error", 11.11, 9.09)]
x0, y0, w, h = 90, 440, 630, 300   # axes: y 0..100
s = HEAD + title("Figure A08-F06. Slips that casting out nines and elevens fail to catch",
                 "Share of slips missed (exhaustive count of all 5-digit amounts; script S1). Lower is better; 0 means every slip is caught.")
for v in (0, 25, 50, 75, 100):
    y = y0 - h * v / 100
    s += f'<line x1="{x0}" y1="{y}" x2="720" y2="{y}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-8}" y="{y+4}" text-anchor="end">{v}%</text>\n'
s += f'<line x1="{x0}" y1="{y0-h}" x2="{x0}" y2="{y0}" stroke="#000" stroke-width="1.5"/><line x1="{x0}" y1="{y0}" x2="720" y2="{y0}" stroke="#000" stroke-width="1.5"/>\n'
gw = w / len(data)
for i, (lab, m9, m11) in enumerate(data):
    gx = x0 + i * gw + 18
    bw = 42
    for j, (v, fill) in enumerate(((m9, "#000"), (m11, "#fff"))):
        bh = h * v / 100
        s += f'<rect x="{gx + j*(bw+4)}" y="{y0-bh}" width="{bw}" height="{bh}" fill="{fill}" stroke="#000" stroke-width="1.5"/>\n'
        s += f'<text x="{gx + j*(bw+4) + bw/2}" y="{y0-bh-5}" text-anchor="middle" font-size="12">{v:g}%</text>\n'
    for k, ln in enumerate(lab.split("\n")):
        s += f'<text x="{gx + bw + 2}" y="{y0+18+14*k}" text-anchor="middle" font-size="12">{ln}</text>\n'
s += '<rect x="90" y="60" width="14" height="14" fill="#000" stroke="#000"/><text x="110" y="72">missed by casting out nines (mod 9)</text>\n'
s += '<rect x="90" y="80" width="14" height="14" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="110" y="92">missed by casting out elevens (mod 11)</text>\n'
s += '<text x="380" y="488" text-anchor="middle" font-size="12">Elevens: add the digits from the right, alternately + and -, and compare the remainders after dividing by 11.</text>\n<text x="380" y="506" text-anchor="middle" font-size="12">Use both checks; neither catches a swap of two digits with one digit between them.</text>\n</svg>\n'
open(f"{OUT}/A08-F06-casting-out-checks-missed-slips.svg", "w").write(s)

# ---------- F07 lines: borrower keeps vs yield, three repayment rules
def kept(rule, y):
    H = 100 * y
    if rule == "fixed": rep = min(120, H)
    elif rule == "orig": rep = 120 if y >= 5 else 0.15 * H
    else: rep = min(120, 0.15 * H)
    return H - rep
X0, X1, Y0, Y1 = 90, 720, 440, 80
def px(y): return X0 + (X1 - X0) * (y - 2) / 8
def py(v): return Y0 - (Y0 - Y1) * v / 1000
s = HEAD + title("Figure A08-F07. Seed loan of 100 kg: what the borrower keeps after repaying, by harvest yield",
                 "Yield = kg harvested per kg sown. Fixed 120 kg; original failure clause (15% of harvest below yield 5); proposed min-rule. Script S5.")
for v in (0, 250, 500, 750, 1000):
    s += f'<line x1="{X0}" y1="{py(v)}" x2="{X1}" y2="{py(v)}" stroke="#bbb" stroke-width="0.7"/><text x="{X0-8}" y="{py(v)+4}" text-anchor="end">{v}</text>\n'
for y in range(2, 11):
    s += f'<line x1="{px(y)}" y1="{Y0}" x2="{px(y)}" y2="{Y0+5}" stroke="#000"/><text x="{px(y)}" y="{Y0+20}" text-anchor="middle">{y}</text>\n'
s += f'<line x1="{X0}" y1="{Y1}" x2="{X0}" y2="{Y0}" stroke="#000" stroke-width="1.5"/><line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="#000" stroke-width="1.5"/>\n'
# seed to replant line
s += f'<line x1="{X0}" y1="{py(100)}" x2="{X1}" y2="{py(100)}" stroke="#000" stroke-dasharray="1,4" stroke-width="1.5"/><text x="{X0+6}" y="{py(100)-9}" font-size="12">100 kg needed to replant</text>\n'
def path(rule, dash):
    pts = []
    ys = [2 + i * 0.05 for i in range(0, 161)]
    out = []
    prev = None
    for y in ys:
        if rule == "orig" and prev is not None and prev < 5 <= y:
            out.append(("M", px(5), py(kept("orig", 5))))
        out.append(("L" if prev is not None and not (rule == "orig" and prev < 5 <= y) else "M", px(y), py(kept(rule, y))))
        prev = y
    d = " ".join(f"{c}{x:.1f},{yy:.1f}" for c, x, yy in out)
    return f'<path d="{d}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/>\n'
s += path("fixed", "0") + path("orig", "8,4") + path("min", "2,3")
s += f'<circle cx="{px(4.9)}" cy="{py(416.5)}" r="4" fill="#000"/><circle cx="{px(5)}" cy="{py(380)}" r="4" fill="#fff" stroke="#000" stroke-width="1.5"/>\n'
s += f'<text x="{px(5)+10}" y="{py(380)+18}" font-size="12">cliff: yield 4.9 keeps 416.5 kg,</text><text x="{px(5)+10}" y="{py(380)+32}" font-size="12">yield 5.0 keeps only 380 kg</text>\n'
for i, (lab, dash) in enumerate((("fixed 120 kg", "0"), ("original clause (15% below yield 5)", "8,4"), ("proposed min(120 kg, 15% of harvest)", "2,3"))):
    yy = 120 + 20 * i
    s += f'<line x1="130" y1="{yy}" x2="180" y2="{yy}" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/><text x="188" y="{yy+4}">{lab}</text>\n'
s += '<text x="405" y="484" text-anchor="middle">Yield (kg harvested per kg sown)</text><text x="26" y="260" text-anchor="middle" transform="rotate(-90 26 260)">Kept by borrower after repayment (kg)</text>\n</svg>\n'
open(f"{OUT}/A08-F07-seed-loan-borrower-kept.svg", "w").write(s)

# ---------- F08 lines: chance reserve fails at least once vs years, several reserves
def p_any_fail(p, cap, refill, years, shortfall=4):
    dist = {cap: Fr(1)}; fail = Fr(0)
    for _ in range(years):
        nd = {}
        for L, pr in dist.items():
            nl = min(cap, L + refill); nd[nl] = nd.get(nl, 0) + pr * (1 - p)
            if L >= shortfall: nd[L - shortfall] = nd.get(L - shortfall, 0) + pr * p
            else: fail += pr * p
        dist = nd
    return float(fail)
p = Fr(1, 10)
curves = [((4, 1), "40% of one year's need, refill 10%/yr (the s11.8 reserve)", "0"),
          ((8, 2), "80% reserve, refill 20%/yr", "8,4"),
          ((12, 2), "120% reserve, refill 20%/yr", "2,3")]
X0, X1, Y0, Y1 = 90, 720, 440, 80
def qx(yr): return X0 + (X1 - X0) * yr / 50
def qy(v): return Y0 - (Y0 - Y1) * v
s = HEAD + title("Figure A08-F08. Chance a public grain reserve fails at least once in a run of years",
                 "Bad year (40% harvest shortfall) with probability 0.10 each year, independent. Reserve starts full. Script S4 (exact).")
for v in (0, 0.25, 0.5, 0.75, 1.0):
    s += f'<line x1="{X0}" y1="{qy(v)}" x2="{X1}" y2="{qy(v)}" stroke="#bbb" stroke-width="0.7"/><text x="{X0-8}" y="{qy(v)+4}" text-anchor="end">{v:.2f}</text>\n'
for yr in (0, 10, 20, 30, 40, 50):
    s += f'<line x1="{qx(yr)}" y1="{Y0}" x2="{qx(yr)}" y2="{Y0+5}" stroke="#000"/><text x="{qx(yr)}" y="{Y0+20}" text-anchor="middle">{yr}</text>\n'
s += f'<line x1="{X0}" y1="{Y1}" x2="{X0}" y2="{Y0}" stroke="#000" stroke-width="1.5"/><line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="#000" stroke-width="1.5"/>\n'
for i, ((cap, ref), lab, dash) in enumerate(curves):
    pts = " ".join(f"{'M' if yr==0 else 'L'}{qx(yr):.1f},{qy(0 if yr==0 else p_any_fail(p,cap,ref,yr)):.1f}" for yr in range(0, 51))
    s += f'<path d="{pts}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/>\n'
    yy = 120 + 20 * i
    s += f'<line x1="130" y1="{yy}" x2="180" y2="{yy}" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/><text x="188" y="{yy+4}">{lab}</text>\n'
for yr in (20,):
    for (cap, ref), lab, dash in curves:
        v = p_any_fail(p, cap, ref, yr)
        s += f'<circle cx="{qx(yr)}" cy="{qy(v)}" r="3.5" fill="#000"/><text x="{qx(yr)+6}" y="{qy(v)-6-(0 if v>0.01 else -22)}" font-size="12">{v:.3f}</text>\n'
s += '<text x="405" y="484" text-anchor="middle">Years</text><text x="26" y="260" text-anchor="middle" transform="rotate(-90 26 260)">Chance of at least one uncovered shortfall</text>\n</svg>\n'
open(f"{OUT}/A08-F08-granary-reserve-failure-odds.svg", "w").write(s)
print("ok")
