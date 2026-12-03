"""C07-F01: GDD5 and HDD18 vs cooling, from C07_cooling_calc.py. Run: python3 -I review/calc/C07_make_figure.py"""
import importlib.util,io,contextlib,sys
spec=importlib.util.spec_from_file_location("c","review/calc/C07_cooling_calc.py"); c=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(c)
dts=[x/2 for x in range(0,17)]  # 0..8
g=[c.stats(d)[0] for d in dts]; h=[c.stats(d)[1] for d in dts]
W,H=760,470; L,R,T,B=90,80,60,80
def X(d): return L+(W-L-R)*d/8
def YG(v): return H-B-(H-T-B)*v/1400
def YH(v): return H-B-(H-T-B)*(v-5000)/(9000-5000)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
 '<rect width="100%" height="100%" fill="white"/>',
 f'<text x="{W/2}" y="24" text-anchor="middle" font-size="15" font-weight="bold">C07-F01 Edmonton Intl Airport: growing degree-days and heating need vs cooling</text>',
 f'<text x="{W/2}" y="42" text-anchor="middle">Monthly 1991-2020 means shifted down by dT; GDD base 5 C (solid), HDD base 18 C (dashed). Not to scale for any other site.</text>']
for d in range(0,9):
    s.append(f'<line x1="{X(d)}" y1="{T}" x2="{X(d)}" y2="{H-B}" stroke="#ccc"/><text x="{X(d)}" y="{H-B+18}" text-anchor="middle">{d}</text>')
for v in range(0,1401,200):
    s.append(f'<line x1="{L}" y1="{YG(v)}" x2="{W-R}" y2="{YG(v)}" stroke="#ccc"/><text x="{L-8}" y="{YG(v)+4}" text-anchor="end">{v}</text>')
for v in range(5000,9001,1000):
    s.append(f'<text x="{W-R+8}" y="{YH(v)+4}">{v}</text>')
s.append(f'<rect x="{L}" y="{T}" width="{W-L-R}" height="{H-T-B}" fill="none" stroke="black"/>')
s.append('<polyline fill="none" stroke="black" stroke-width="2.5" points="'+' '.join(f'{X(d):.1f},{YG(v):.1f}' for d,v in zip(dts,g))+'"/>')
s.append('<polyline fill="none" stroke="black" stroke-width="2" stroke-dasharray="7 4" points="'+' '.join(f'{X(d):.1f},{YH(v):.1f}' for d,v in zip(dts,h))+'"/>')
for d,v in zip(dts,g):
    if d==int(d): s.append(f'<circle cx="{X(d):.1f}" cy="{YG(v):.1f}" r="4" fill="white" stroke="black"/>')
for d,v in zip(dts,h):
    if d==int(d): s.append(f'<rect x="{X(d)-4:.1f}" y="{YH(v)-4:.1f}" width="8" height="8" fill="black"/>')
s.append(f'<text x="{W/2}" y="{H-36}" text-anchor="middle">Cooling below the 1991-2020 normal, dT (degrees C)</text>')
s.append(f'<text transform="translate(24 {H/2}) rotate(-90)" text-anchor="middle">Growing degree-days, base 5 C (C-days per year)</text>')
s.append(f'<text transform="translate({W-14} {H/2}) rotate(90)" text-anchor="middle">Heating degree-days, base 18 C (C-days per year)</text>')
s.append(f'<text x="{L+8}" y="{H-12}">Solid line, circles: GDD5.  Dashed line, squares: HDD18.  Values: Table 2 of the chapter.</text>')
s.append('</svg>')
open('development/illustrations/C07/C07-F01-gdd-hdd-vs-cooling.svg','w').write('\n'.join(s))
