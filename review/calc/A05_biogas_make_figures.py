"""A05-F07 and A05-F08 for the biogas chapter. Values come from A05_biogas_calc.py (run, not copied)."""
import runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('/home/claude/how-to-rebuild-humanity/review/calc/A05_biogas_calc.py')
OUT = '/home/claude/how-to-rebuild-humanity/development/illustrations/A05/'
# ---------------- F08: monthly temperature of a fed, insulated, buried digester vs free heat gain
W, H = 760, 490
x0, y0, x1, y1 = 80, 380, 730, 70
mn = g['mnames']; sim = g['sim']
def X(i): return x0 + (x1-x0)*(i+0.5)/12
def Y(t): return y0 - (y0-y1)*(t-(-5))/(55-(-5))
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
 '<title>A05-F08 Monthly mean temperature of a fed, insulated, buried digester against free heat gain</title>',
 f'<rect width="{W}" height="{H}" fill="#fff"/>',
 '<text x="20" y="24" font-size="14">A05-F08 Digester temperature through the year, central Alberta (Red Deer A normals)</text>',
 '<text x="20" y="42">6.3 m3 buried tank, 0.30 m straw, fed 100 kg/day; lines = constant free heat gain G in watts</text>']
for t in range(-5, 56, 10):
    s.append(f'<path d="M{x0} {Y(t)} H{x1}" stroke="#ccc" stroke-width="0.7"/><text x="{x0-34}" y="{Y(t)+4}">{t}</text>')
for i, m in enumerate(mn):
    s.append(f'<text x="{X(i)-10}" y="{y0+16}">{m}</text>')
s.append(f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="#000" stroke-width="1.5"/>')
s.append(f'<path d="M{x0} {Y(35)} H{x1}" stroke="#000" stroke-width="1.5" stroke-dasharray="8 4"/><text x="{x0+6}" y="{Y(35)+15}">35 C design temperature</text>')
s.append(f'<path d="M{x0} {Y(15)} H{x1}" stroke="#000" stroke-width="1.5" stroke-dasharray="2 4"/><text x="{x0+6}" y="{Y(15)-5}">15 C: gas nearly stops below this</text>')
dash = {0: '', 100: '10 3', 200: '4 3', 300: '1 3'}
for G, ts in sim.items():
    pts = " ".join(f"{X(i):.1f},{Y(t):.1f}" for i, t in enumerate(ts))
    d = f' stroke-dasharray="{dash[G]}"' if dash[G] else ''
    s.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2.2"{d}/>')
    off = -5 if G == 300 else 16
    s.append(f'<text x="{x0+6}" y="{Y(ts[0])+off}">G = {G} W</text>')
s.append(f'<text x="{(x0+x1)/2-60}" y="{y0+36}">month (monthly means of a daily simulation)</text>')
s.append(f'<text transform="translate(24,{(y0+y1)/2+60}) rotate(-90)">digester temperature, deg C</text>')
s.append('<text x="80" y="440">The 300 W line is above 35 C all year: it shows over-heating, not a design.</text>')
s.append('<text x="80" y="456">Source: review/calc/A05_biogas_calc.py section 5. Assumed: straw k 0.06, ground damping,</text>')
s.append('<text x="80" y="470">2 K snow offset, no heat from the microbes, feed no colder than 0 C. Not measured. Draft.</text>')
s.append('</svg>')
open(OUT+'A05-F08-digester-temperature-vs-free-heat.svg', 'w').write("\n".join(s))
# ---------------- F07: floating drum digester section
W, H = 760, 730
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
 '<title>A05-F07 Floating-drum digester, section, with dimensions and numbered parts</title>',
 f'<rect width="{W}" height="{H}" fill="#fff"/>',
 '<text x="20" y="24" font-size="14">A05-F07 Floating-drum digester and gas line (section, not to scale)</text>']
# ground line
s.append('<path d="M20 150 H740" stroke="#000" stroke-width="1.5" stroke-dasharray="10 4"/><text x="24" y="144">ground</text>')
# tank: x 200-500, y 150 to 400 (tank D 2.0 m, H 2.0 m -> scale 150 px / m horizontally? use 150px per m)
sc = 150
tx0, tx1, ty0, ty1 = 200, 500, 140, 440
s.append(f'<rect x="{tx0}" y="{ty0}" width="{tx1-tx0}" height="{ty1-ty0}" fill="none" stroke="#000" stroke-width="3"/>')
# insulation bank
s.append(f'<rect x="{tx0-40}" y="{ty0+10}" width="40" height="{ty1-ty0-0}" fill="#000" fill-opacity="0.10" stroke="#000" stroke-dasharray="5 3"/>')
s.append(f'<rect x="{tx1}" y="{ty0+10}" width="40" height="{ty1-ty0}" fill="#000" fill-opacity="0.10" stroke="#000" stroke-dasharray="5 3"/>')
s.append(f'<rect x="{tx0}" y="{ty1}" width="{tx1-tx0}" height="26" fill="#000" fill-opacity="0.10" stroke="#000" stroke-dasharray="5 3"/>')
# slurry level
ls = 215
s.append(f'<path d="M{tx0} {ls} H{tx1}" stroke="#000" stroke-width="1.5"/><path d="M{tx0+4} {ls+8} H{tx1-4}" stroke="#000" stroke-width="0.8" stroke-dasharray="3 3"/>')
# drum: x 270-430, y 80 to ~ 215+? drum skirt dips below slurry level by 30
dx0, dx1 = 260, 440
s.append(f'<rect x="{dx0}" y="80" width="{dx1-dx0}" height="{ls+40-80}" fill="#fff" fill-opacity="0.9" stroke="#000" stroke-width="3"/>')
s.append(f'<path d="M{dx0+20} 80 V70 H{dx1-20} V80" fill="none" stroke="#000" stroke-width="2"/>')
# guide pole
s.append(f'<path d="M350 66 V330" stroke="#000" stroke-width="5"/>')
# central wall (dividing wall) for circulation
s.append(f'<path d="M350 330 V{ty1}" stroke="#000" stroke-width="3"/>')
# inlet pipe and outlet
s.append(f'<path d="M120 100 L{tx0+40} 160 L{tx0+40} 330" fill="none" stroke="#000" stroke-width="10"/>')
s.append(f'<path d="M{tx1-40} 330 V190 H640 V230" fill="none" stroke="#000" stroke-width="10"/>')
s.append(f'<path d="M600 230 H680 V270 H600 Z" fill="none" stroke="#000" stroke-width="2"/><text x="598" y="288">outlet tank (overflow)</text>')
# gas pipe from drum top
s.append(f'<path d="M{dx1-30} 70 V50 H640 V440" fill="none" stroke="#000" stroke-width="4"/>')
s.append('<circle cx="600" cy="50" r="7" fill="#fff" stroke="#000" stroke-width="2"/>')
s.append('<rect x="620" y="380" width="40" height="60" fill="none" stroke="#000" stroke-width="2"/><text x="624" y="462">water trap</text>')
s.append('<text x="500" y="44">valve</text>')
# labels with numbers
def lab(n, x, y): return f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="#000" stroke-width="1.5"/><text x="{x-4}" y="{y+4}">{n}</text>'
for n, x, y in [(1, 330, 120), (2, 380, 100), (3, 100, 120), (4, 230, 300), (5, 560, 190), (6, 640, 40), (7, 650, 340), (8, 275, 365), (9, 150, 280), (10, 275, 205)]:
    s.append(lab(n, x, y))
# dimension marks
s.append(f'<path d="M{tx0} {ty1+36} H{tx1}" stroke="#000"/><path d="M{tx0} {ty1+30} V{ty1+42} M{tx1} {ty1+30} V{ty1+42}" stroke="#000"/><text x="{(tx0+tx1)/2-70}" y="{ty1+54}">tank D 2.0 m (example)</text>')
s.append(f'<path d="M{tx0-70} {ty0} V{ty1}" stroke="#000"/><path d="M{tx0-76} {ty0} H{tx0-64} M{tx0-76} {ty1} H{tx0-64}" stroke="#000"/><text transform="translate({tx0-80},{(ty0+ty1)/2+60}) rotate(-90)">tank H 2.0 m</text>')
s.append(f'<path d="M{dx0} 62 H{dx1}" stroke="#000"/><text x="{dx0+20}" y="58">drum D 1.0-1.2 m</text>')
lines = [
 "1 gas drum (holder), inverted steel, 1.0-2.0 mm sheet",
 "2 guide pole through the drum",
 "3 inlet pipe, 150 mm: dips below the slurry level so gas cannot escape",
 "4 dividing wall: slurry circulates under it",
 "5 outlet pipe, level a little lower than the inlet, to the overflow tank",
 "6 gas valve at the digester",
 "7 water trap at the lowest point of the gas line, below frost depth",
 "8 slurry     9 insulation bank, 0.3 m dry straw or sawdust",
 "10 slurry level; the drum skirt dips below it (the water seal)",
 "Holder pressure p = drum mass x 9.81 / drum area (chapter Section 9.6). 100 Pa = 1.02 cm of water.",
 "The 200 L drum holds 0.22 m3 (3 h of 1.75 m3/day); the store needs about 0.95 m3.",
 "Source: review/calc/A05_biogas_calc.py section 6. Draft, not to scale. No digester was built or tested."]
for k, t in enumerate(lines):
    s.append(f'<text x="20" y="{525+k*16}" font-size="11">{t}</text>')
s.append('</svg>')
open(OUT+'A05-F07-floating-drum-digester-section.svg', 'w').write("\n".join(s))
print("figures written")
