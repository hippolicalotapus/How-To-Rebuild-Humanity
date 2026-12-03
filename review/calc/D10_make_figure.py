"""D10-F01: air-buoyancy error in grams per 1000 g reading vs object density (reference weights 8000 kg/m3). Run from repo root."""
import math
ra=1.1993;rr=8000.0
f=lambda ro:1000*((1-ra/rr)/(1-ra/ro)-1)
x0,x1,y0,y1=80,600,340,50
X=lambda r:x0+(x1-x0)*(math.log10(r)-2.5)/(math.log10(20000)-2.5)
Y=lambda e:y0-(y0-y1)*(e+0.5)/(3.5)
o=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="430" viewBox="0 0 640 430" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="22" text-anchor="middle" font-size="14" font-weight="bold">D10-F01  Air-buoyancy error per 1000 g on an 8000 kg/m3 weight set</text>',
f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>']
for e in (0,1,2,3): o.append(f'<line x1="{x0}" y1="{Y(e):.1f}" x2="{x1}" y2="{Y(e):.1f}" stroke="#bbb" stroke-dasharray="2,3"/><text x="{x0-8}" y="{Y(e)+4:.1f}" text-anchor="end">{e}</text>')
for r in (500,1000,2000,5000,10000,20000): o.append(f'<line x1="{X(r):.1f}" y1="{y0}" x2="{X(r):.1f}" y2="{y0+5}" stroke="black"/><text x="{X(r):.1f}" y="{y0+20}" text-anchor="middle">{r}</text>')
pts=" ".join(f"{X(10**(2.7+i*0.03)):.1f},{Y(f(10**(2.7+i*0.03))):.1f}" for i in range(0,int((math.log10(20000)-2.7)/0.03)+1))
o.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2"/>')
for n,l,r in (("a","water 998",998),("b","grain 800",800),("c","wood 600",600),("d","iron 7870",7870)):
    o.append(f'<circle cx="{X(r):.1f}" cy="{Y(f(r)):.1f}" r="4" fill="white" stroke="black" stroke-width="1.5"/><text x="{X(r)+8:.1f}" y="{Y(f(r))-6:.1f}">{l}: {f(r):+.2f} g</text>')
o.append('<text x="340" y="378" text-anchor="middle">Object density, kg/m3 (log scale; solid line = correction to add to the reading)</text>')
o.append('<text transform="translate(26,195) rotate(-90)" text-anchor="middle">Error, g per 1000 g read</text>')
o.append('<text x="340" y="400" text-anchor="middle" font-size="10">Correction = 1000 x [(1 - ra/8000) / (1 - ra/ro) - 1], ra = 1.1993 kg/m3 (1013.25 hPa, 20 C, 50 % RH). Computed, not measured.</text>')
o.append('<text x="340" y="414" text-anchor="middle" font-size="10">Source of ra: simplified CIPM formula, secondary web sources (see D10 Ch1 section 19).</text></svg>')
open("development/illustrations/D10/D10-F01-air-buoyancy-error.svg","w").write("\n".join(o))
