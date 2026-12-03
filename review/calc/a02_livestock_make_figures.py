"""Generates A02-P07 (hay need vs effective temperature) and A02-P08 (windbreak section). Run: python3 -I review/calc/a02_livestock_make_figures.py"""
TS = "20261203T230500Z"; out = "development/illustrations/A02/"
# ---- P07 ----
W,H = 560,360; x0,x1,y0,y1 = 80,520,60,290
Tmin,Tmax = -40,0; fmin,fmax = 1.0,2.0
X = lambda T: x0 + (T-Tmin)/(Tmax-Tmin)*(x1-x0)
Y = lambda f: y1 - (f-fmin)/(fmax-fmin)*(y1-y0)
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">',
 '<rect width="100%" height="100%" fill="white"/>',
 f'<text x="{W/2}" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P07  Energy need of a cow vs effective temperature</text>',
 f'<text x="{W/2}" y="36" text-anchor="middle">f = 1 + 0.02 x (LCT - effective temperature), upper planning bound (m = 1)</text>',
 f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="black"/>']
for f in (1.0,1.25,1.5,1.75,2.0):
    s.append(f'<line x1="{x0}" y1="{Y(f):.1f}" x2="{x1}" y2="{Y(f):.1f}" stroke="black" stroke-width="0.3" stroke-dasharray="2,3"/><text x="{x0-6}" y="{Y(f)+4:.1f}" text-anchor="end">{f:.2f}</text>')
for T in range(-40,1,10):
    s.append(f'<line x1="{X(T):.1f}" y1="{y1}" x2="{X(T):.1f}" y2="{y1+4}" stroke="black"/><text x="{X(T):.1f}" y="{y1+16}" text-anchor="middle">{T}</text>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+34}" text-anchor="middle">effective temperature (air plus wind chill), deg C</text>')
s.append(f'<text transform="translate(20,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">energy need relative to mild weather (f)</text>')
def curve(lct):
    pts=[]; 
    for T in range(-40,1):
        f = 1+0.02*max(0,lct-T)
        if f>fmax: continue
        pts.append(f'{X(T):.1f},{Y(f):.1f}')
    return ' '.join(pts)
s.append(f'<polyline points="{curve(-8)}" fill="none" stroke="black" stroke-width="2"/>')
s.append(f'<polyline points="{curve(15)}" fill="none" stroke="black" stroke-width="2" stroke-dasharray="6,3"/>')
s.append(f'<line x1="{x0}" y1="{Y(1.25):.1f}" x2="{x1}" y2="{Y(1.25):.1f}" stroke="black" stroke-width="1.2" stroke-dasharray="1,3"/>')
s.append(f'<text x="{x1-4}" y="{Y(1.25)-5:.1f}" text-anchor="end">appetite ceiling +25 %</text>')
xd = X(-20.5)
s.append(f'<line x1="{xd:.1f}" y1="{y0}" x2="{xd:.1f}" y2="{y1}" stroke="black" stroke-width="0.8" stroke-dasharray="4,2"/>')
s.append(f'<text x="{xd-4:.1f}" y="{y0+16}" text-anchor="end">left of this line a dry heavy-coat</text><text x="{xd-4:.1f}" y="{y0+28}" text-anchor="end">cow cannot eat enough hay</text>')
s.append(f'<text x="{X(-33):.1f}" y="{Y(1.0)-8:.1f}" text-anchor="middle">solid: dry heavy coat, LCT -8 C</text>')
s.append(f'<text x="{X(-31):.1f}" y="{Y(1.0)-22:.1f}" text-anchor="middle">dashed: wet coat, LCT +15 C</text>')
s.append(f'<text x="{x0}" y="{H-10}">Planning curve, sources read 2026-12-03; not field-tested; not specialist-reviewed.</text>')
s.append('</svg>')
open(out+f"A02-P07-cow-energy-vs-effective-temperature-{TS}.svg","w").write('\n'.join(s))
# ---- P08 windbreak section ----
W,H = 560,300; gy=200; sc2=7.0; h=2.4; fx=100
fh = 36  # drawn height (vertical exaggerated about 2x)
t=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
 '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="black"/></marker></defs>',
 f'<text x="{W/2}" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P08  Windbreak fence: height, porosity and sheltered length</text>',
 f'<line x1="20" y1="{gy}" x2="{W-20}" y2="{gy}" stroke="black" stroke-width="1.5"/>']
for i in range(7):
    t.append(f'<rect x="{fx+i*5}" y="{gy-fh}" width="3" height="{fh}" fill="black"/>')
t.append(f'<line x1="{fx-10}" y1="{gy-fh}" x2="{fx-10}" y2="{gy}" stroke="black" stroke-width="0.8"/><text x="{fx-14}" y="{gy+16}" text-anchor="end">h = 2.4 m</text>')
for k in range(3):
    t.append(f'<line x1="30" y1="{gy-50+k*14}" x2="{fx-30}" y2="{gy-50+k*14}" stroke="black" stroke-width="1.2" marker-end="url(#a)"/>')
t.append(f'<text x="40" y="{gy-62}">wind</text>')
x0f=fx+32; x8=x0f+8*h*sc2; x10=x0f+10*h*sc2
t.append(f'<line x1="{x0f}" y1="{gy+22}" x2="{x8:.1f}" y2="{gy+22}" stroke="black" stroke-width="1.5"/><line x1="{x8:.1f}" y1="{gy+22}" x2="{x10:.1f}" y2="{gy+22}" stroke="black" stroke-width="1.5" stroke-dasharray="4,3"/>')
t.append(f'<text x="{x0f}" y="{gy+40}" text-anchor="middle">0</text><text x="{x8-8:.1f}" y="{gy+40}" text-anchor="end">8h = 19.2 m</text><text x="{x10+4:.1f}" y="{gy+40}" text-anchor="start">10h = 24 m</text>')
t.append(f'<text x="{(x0f+x10)/2+30:.1f}" y="{gy-40}" text-anchor="middle">sheltered zone downwind: 8 to 10 x fence height</text>')
t.append(f'<text x="{W/2}" y="{gy+64}" text-anchor="middle">Horizontal scale 1 m = 7 px; fence drawn about 2x too tall for legibility.</text>')
t.append(f'<text x="{W/2}" y="{gy+80}" text-anchor="middle">Slat gaps leave 25 to 33 % of the face open (a solid fence makes eddies behind it).</text>')
t.append(f'<text x="{W/2}" y="{gy+96}" text-anchor="middle">Source: BeefResearch Canada, read 2026-12-03. Draft, not field-tested, not specialist-reviewed.</text>')
t.append('</svg>')
open(out+f"A02-P08-windbreak-porosity-and-sheltered-length-{TS}.svg","w").write('\n'.join(t))
