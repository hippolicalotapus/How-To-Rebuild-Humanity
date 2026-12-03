"""Makes A08-F09 (copy-chain errors) and A08-F10 (noticing a withdrawing person). Monochrome SVG. Run from repo root."""
import os
out = "development/illustrations/A08"
os.makedirs(out, exist_ok=True)

def frame(title, w=640, h=470):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="sans-serif" font-size="12">',
            f'<title>{title}</title>',
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fff" stroke="#000"/>']

def plot(path, title, xlabel, ylabel, xs, series, ymax, xmax, yticks, xticks, note, fmt="{:g}", leg=(90,92)):
    L = frame(title)
    x0, y0, x1, y1 = 70, 390, 600, 70   # axes box
    L.append(f'<text x="320" y="24" text-anchor="middle" font-size="15" font-weight="bold">{title}</text>')
    L.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#000" stroke-width="2"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#000" stroke-width="2"/>')
    X = lambda v: x0 + (x1-x0)*v/xmax
    Y = lambda v: y0 - (y0-y1)*v/ymax
    for t in yticks:
        L.append(f'<line x1="{x0-4}" y1="{Y(t):.1f}" x2="{x1}" y2="{Y(t):.1f}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-8}" y="{Y(t)+4:.1f}" text-anchor="end">{fmt.format(t)}</text>')
    for t in xticks:
        L.append(f'<line x1="{X(t):.1f}" y1="{y0}" x2="{X(t):.1f}" y2="{y0+4}" stroke="#000"/><text x="{X(t):.1f}" y="{y0+18}" text-anchor="middle">{t}</text>')
    L.append(f'<text x="335" y="{y0+36}" text-anchor="middle">{xlabel}</text>')
    L.append(f'<text x="18" y="230" text-anchor="middle" transform="rotate(-90 18 230)">{ylabel}</text>')
    dashes = ["", "8 4", "2 3", "10 3 2 3"]
    for i, (name, ys) in enumerate(series):
        pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in zip(xs, ys))
        L.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2.2" stroke-dasharray="{dashes[i]}"/>')
        lx, ly = leg[0], leg[1] + 18*i
        L.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+34}" y2="{ly}" stroke="#000" stroke-width="2.2" stroke-dasharray="{dashes[i]}"/><text x="{lx+42}" y="{ly+4}">{name}</text>')
    for j, part in enumerate(note.split("|")):
        L.append(f'<text x="320" y="{438+14*j}" text-anchor="middle" font-size="10.5">{part}</text>')
    L.append('</svg>')
    open(path, "w").write("\n".join(L))

# F09: wrong characters per 1000 vs generations, e = 1/1000, c = 0, .5, .8, .95
e = 1/1000
ks = list(range(0, 41, 2))
series = []
for c, name in ((0, "no proof-reading (c = 0)"), (0.5, "half of new errors caught (c = 0.5)"), (0.8, "c = 0.8 read-aloud check"), (0.95, "c = 0.95 two-person check")):
    series.append((name, [1000*(1-(1-e*(1-c))**k) for k in ks]))
plot(f"{out}/A08-F09-copy-chain-wrong-characters.svg",
     "A08-F09 Errors in a chain of copies (model)",
     "generations of copying (copy of a copy of a copy ...)", "wrong characters per 1,000",
     ks, series, 40, 40, [0, 10, 20, 30, 40], [0, 10, 20, 30, 40],
     "Model: 1 new error per 1,000 characters per copy (ASSUMED); wrong = 1-(1-e(1-c))^k.|Script review/calc/A08_memory_care_calc.py section 2. Not measured.")

# F10: noticing
ws = list(range(0, 13))
pn = lambda k, q, w: 1-(1-q)**(k*w)
series = [("ad hoc: 3 neighbours, 10% a week each", [pn(3,.10,w) for w in ws]),
          ("buddy pair, weekly check (2 x 40%)", [pn(2,.40,w) for w in ws]),
          ("one named visitor, weekly (60%)", [pn(1,.60,w) for w in ws])]
plot(f"{out}/A08-F10-noticing-a-withdrawing-person.svg",
     "A08-F10 Chance a person who is withdrawing is noticed",
     "weeks since withdrawal began", "chance noticed by at least one contact",
     ws, series, 1.0, 12, [0, 0.25, 0.5, 0.75, 1.0], [0, 2, 4, 6, 8, 10, 12],
     "Model: chance = 1-(1-q)^(k x weeks); k contacts, q chance each acts per week (ASSUMED).|Script review/calc/A08_memory_care_calc.py section 10. Not measured.", fmt="{:.2f}", leg=(300,250))
print("done")
