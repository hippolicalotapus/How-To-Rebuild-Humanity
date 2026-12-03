"""D05-F01: ISO 286 IT6/IT7/IT8 tolerance (um) vs nominal diameter (log axes). Run from repo root."""
import math,os
RANGES=[(1,3),(3,6),(6,10),(10,18),(18,30),(30,50),(50,80),(80,120),(120,180),(180,250),(250,315),(315,400),(400,500)]
i=lambda D:0.45*D**(1/3)+0.001*D
x0,x1,y0,y1=70,600,360,50
X=lambda D:x0+(x1-x0)*(math.log10(D)-0)/(math.log10(500)-0)
Y=lambda t:y0-(y0-y1)*(math.log10(t)-math.log10(3))/(math.log10(150)-math.log10(3))
o=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="440" viewBox="0 0 640 440" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="22" text-anchor="middle" font-size="14" font-weight="bold">D05-F01  Total tolerance band vs nominal size (ISO 286 formula)</text>',
f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>']
for D in (1,2,5,10,20,50,100,200,500):
    o.append(f'<line x1="{X(D):.1f}" y1="{y0}" x2="{X(D):.1f}" y2="{y0+5}" stroke="black"/><text x="{X(D):.1f}" y="{y0+20}" text-anchor="middle">{D}</text>')
for t in (3,5,10,20,50,100):
    o.append(f'<line x1="{x0}" y1="{Y(t):.1f}" x2="{x1}" y2="{Y(t):.1f}" stroke="#bbb" stroke-dasharray="2,3"/><text x="{x0-8}" y="{Y(t)+4:.1f}" text-anchor="end">{t}</text>')
o.append('<text x="335" y="398" text-anchor="middle">Nominal diameter D, mm (log scale)</text>')
o.append('<text transform="translate(20,205) rotate(-90)" text-anchor="middle">Tolerance width, micrometres (log scale)</text>')
for n,(k,dash) in enumerate(((10,""),(16,"8,4"),(25,"2,3"))):
    pts=" ".join(f"{X(math.sqrt(a*b)):.1f},{Y(k*i(math.sqrt(a*b))):.1f}" for a,b in RANGES)
    o.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2" stroke-dasharray="{dash}"/>')
    o.append(f'<line x1="90" y1="{70+16*n}" x2="130" y2="{70+16*n}" stroke="black" stroke-width="2" stroke-dasharray="{dash}"/><text x="138" y="{74+16*n}">IT{ {10:6,16:7,25:8}[k] } = {k} i</text>')
o.append('<text x="335" y="418" text-anchor="middle" font-size="10">i = 0.45 D^(1/3) + 0.001 D (um), D = geometric mean of each size range. Example: 25 mm IT7 = 21 um (hole H7: +21/0).</text>')
o.append('<text x="335" y="432" text-anchor="middle" font-size="10">Computed from formula, not rounded to the standard table; read to 1 um at best.</text></svg>')
os.makedirs("development/illustrations/D05",exist_ok=True)
open("development/illustrations/D05/D05-F01-tolerance-band-vs-size.svg","w").write("\n".join(o))
