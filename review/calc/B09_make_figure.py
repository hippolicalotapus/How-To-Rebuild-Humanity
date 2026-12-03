"""Builds B09-F01 SVG: air pressure and inspired O2 pressure as % of sea level vs altitude (ISA)."""
import math,sys
sys.path.insert(0,'review/calc')
P0=101325.0;T0=288.15;L=0.0065;g=9.80665;R=287.053;E=g/(R*L)
p=lambda h:P0*(1-L*h/T0)**E
pio=lambda h:0.2095*(p(h)-6266.0)
X0,X1,Y0,Y1=80,600,330,50
px=lambda h:X0+h/5000*(X1-X0)
py=lambda v:Y0-(v-40)/60*(Y0-Y1)
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 440" font-family="sans-serif" font-size="12">',
'<title>B09-F01 Air pressure and inspired oxygen pressure versus altitude (standard atmosphere, not to scale beyond axes)</title>',
'<rect width="700" height="440" fill="#fff"/>',
f'<rect x="{X0}" y="{Y1}" width="{X1-X0}" height="{Y0-Y1}" fill="none" stroke="#000" stroke-width="2"/>']
for h in range(0,5001,500):
    s.append(f'<line x1="{px(h)}" y1="{Y0}" x2="{px(h)}" y2="{Y0+6}" stroke="#000"/><text x="{px(h)}" y="{Y0+20}" text-anchor="middle">{h}</text>')
    s.append(f'<line x1="{px(h)}" y1="{Y1}" x2="{px(h)}" y2="{Y0}" stroke="#000" stroke-width="0.4" stroke-dasharray="2 4"/>')
for v in range(40,101,10):
    s.append(f'<line x1="{X0-6}" y1="{py(v)}" x2="{X0}" y2="{py(v)}" stroke="#000"/><text x="{X0-10}" y="{py(v)+4}" text-anchor="end">{v}</text>')
    s.append(f'<line x1="{X0}" y1="{py(v)}" x2="{X1}" y2="{py(v)}" stroke="#000" stroke-width="0.4" stroke-dasharray="2 4"/>')
for f,dash,lab,lx in ((p,'','1 air pressure',3800),(pio,'8 4','2 inspired O2 pressure',1800)):
    pts=[(px(h),py(100*f(h)/f(0))) for h in range(0,5001,100)]
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
    s.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="2.5"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
s.append('<text x="405" y="290">Solid 1 = air pressure</text>')
s.append('<text x="405" y="308">Dashed 2 = inspired O2</text>')
for h,lab in ((1400,'A 1400 m'),(3000,'B 3000 m')):
    s.append(f'<line x1="{px(h)}" y1="{Y1}" x2="{px(h)}" y2="{Y0}" stroke="#000" stroke-width="1.2"/>')
    s.append(f'<text x="{px(h)+4}" y="{Y1+14}">{lab}</text>')
s.append(f'<text x="{(X0+X1)/2}" y="{Y0+42}" text-anchor="middle">altitude above sea level (m)</text>')
s.append(f'<text x="22" y="{(Y0+Y1)/2}" transform="rotate(-90 22 {(Y0+Y1)/2})" text-anchor="middle">percent of sea-level value (%)</text>')
s.append('<text x="40" y="404">Standard-atmosphere formula and 0.2095 O2 fraction less 6.27 kPa water vapour; review/calc/B09_make_figure.py.</text>')
s.append('<text x="40" y="420">Real pressure varies with weather by about +/-1 to 3 kPa. Not a safety standard. Draft.</text>')
s.append('</svg>')
open('development/illustrations/B09/B09-F01-pressure-and-oxygen-vs-altitude.svg','w').write('\n'.join(s))
