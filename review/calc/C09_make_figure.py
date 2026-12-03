# Makes development/illustrations/C09/C09-F01-hazard-rating-vs-depth.svg  (python3 review/calc/C09_make_figure.py)
W,H=640,440; x0,y0,x1,y1=70,380,600,50
DMAX=2.0; HMAX=8.0
def X(d): return x0+d/DMAX*(x1-x0)
def Y(h): return y0-h/HMAX*(y0-y1)
def HR(d,v): return d*(v+0.5)+(0.5 if d<=0.25 else 1.0)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="20" text-anchor="middle" font-size="14" font-weight="bold">C09-F01 Flood hazard rating HR = d(v+0.5)+DF vs depth (FD2320 default DF)</text>']
for d in (0,0.5,1.0,1.5,2.0):
    o.append(f'<line x1="{X(d):.1f}" y1="{y0}" x2="{X(d):.1f}" y2="{y0+5}" stroke="black"/><text x="{X(d):.1f}" y="{y0+19}" text-anchor="middle">{d:.1f}</text>')
for h in range(0,9,1):
    o.append(f'<line x1="{x0-5}" y1="{Y(h):.1f}" x2="{x0}" y2="{Y(h):.1f}" stroke="black"/><text x="{x0-9}" y="{Y(h)+4:.1f}" text-anchor="end">{h}</text>')
o.append(f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>')
for lim,lab in ((0.75,'0.75 low / some'),(1.25,'1.25 some / most'),(2.0,'2.0 most / all')):
    o.append(f'<line x1="{x0}" y1="{Y(lim):.1f}" x2="{x1}" y2="{Y(lim):.1f}" stroke="black" stroke-dasharray="3 3"/><text x="{x1-4}" y="{Y(lim)-3:.1f}" text-anchor="end" font-size="10">{lab}</text>')
styles={0:'',0.5:'stroke-dasharray="8 3"',1:'stroke-dasharray="2 3"',2:'stroke-dasharray="10 3 2 3"'}
for v,st in styles.items():
    pts=[]; 
    for i in range(1,201):
        d=i/100; pts.append(f'{X(d):.1f},{Y(HR(d,v)):.1f}')
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="black" stroke-width="1.6" {st}/>')
ly=70
for v,st in styles.items():
    o.append(f'<line x1="{x0+14}" y1="{ly}" x2="{x0+54}" y2="{ly}" stroke="black" stroke-width="1.6" {st}/><text x="{x0+60}" y="{ly+4}">v = {v} m/s</text>'); ly+=16
o.append(f'<text x="{(x0+x1)/2}" y="{y0+38}" text-anchor="middle">flood depth d (m)</text>')
o.append(f'<text transform="rotate(-90 22 {(y0+y1)/2})" x="22" y="{(y0+y1)/2}" text-anchor="middle">hazard rating HR (dimensionless)</text>')
o.append('<text x="320" y="425" text-anchor="middle" font-size="10">DF = 0.5 for d &#8804; 0.25 m, 1.0 above (FD2320 default). Jumps at d = 0.25 m. Not to be used as a guarantee of safety. Data: review/calc/C09_flood_calc.py</text>')
o.append('</svg>')
open('development/illustrations/C09/C09-F01-hazard-rating-vs-depth.svg','w').write('\n'.join(o))
