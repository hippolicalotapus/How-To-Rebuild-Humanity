"""D08-F01: horizon distance vs eye/tower height, geometric and refracted (k=0.13 assumed). Run from repo root."""
import math,os
R=6371e3; Re=R/(1-0.13)
W,H=640,420; x0,y0,x1,y1=70,360,600,50
X=lambda h:x0+(x1-x0)*h/100.0; Y=lambda d:y0-(y0-y1)*d/40.0
d=lambda h,r:math.sqrt(2*r*h+h*h)/1000
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="22" text-anchor="middle" font-size="14" font-weight="bold">D08-F01  Distance to the horizon against height</text>',
f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>']
for h in range(0,101,20):
    o.append(f'<line x1="{X(h)}" y1="{y0}" x2="{X(h)}" y2="{y0+5}" stroke="black"/><text x="{X(h)}" y="{y0+20}" text-anchor="middle">{h}</text>')
for v in range(0,41,5):
    o.append(f'<line x1="{x0}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="#bbb" stroke-dasharray="2,3"/><text x="{x0-8}" y="{Y(v)+4}" text-anchor="end">{v}</text>')
o.append('<text x="335" y="392" text-anchor="middle">Height of eye or tower above level ground or water, h (m)</text>')
o.append('<text transform="translate(20,205) rotate(-90)" text-anchor="middle">Distance to horizon (km)</text>')
for i,(r,da,lab) in enumerate([(R,"","Geometric: d = sqrt(2Rh + h^2)"),(Re,"8,4","Optical with refraction, R_eff = R/(1-0.13)")]):
    pts=[f"{X(h):.1f},{Y(d(h,r)):.1f}" for h in range(0,101,2)]
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="black" stroke-width="2" stroke-dasharray="{da}"/>')
    o.append(f'<line x1="110" y1="{70+16*i}" x2="150" y2="{70+16*i}" stroke="black" stroke-width="2" stroke-dasharray="{da}"/><text x="158" y="{74+16*i}">{lab}</text>')
o.append('<text x="335" y="410" text-anchor="middle" font-size="10">R = 6371 km. Anchors: h = 2 m 5.05 km; 10 m 11.29 km; 50 m 25.24 km; 100 m 35.70 km (geometric). Refraction value k = 0.13 is an assumed typical figure.</text></svg>')
open("development/illustrations/D08/D08-F01-horizon-distance-vs-height.svg","w").write("\n".join(o))
