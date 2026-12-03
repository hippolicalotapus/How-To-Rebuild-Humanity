"""D01-F01: free iron per 100 kg ore vs SiO2 content (fayalite-locked model). Writes SVG. Run from repo root."""
Fe,O,Si=55.845,15.999,28.085
k=2*Fe/(Si+2*O)
W,H=640,420; x0,y0,x1,y1=70,360,600,50   # plot box; x 0-30 % SiO2, y 0-70 kg
X=lambda s:x0+(x1-x0)*s/30.0; Y=lambda v:y0-(y0-y1)*v/70.0
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
'<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="22" text-anchor="middle" font-size="14" font-weight="bold">D01-F01  Free iron per 100 kg ore vs silica content (model: all SiO2 locked as Fe2SiO4)</text>',
f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>']
for s in range(0,31,5):
    o.append(f'<line x1="{X(s)}" y1="{y0}" x2="{X(s)}" y2="{y0+5}" stroke="black"/><text x="{X(s)}" y="{y0+20}" text-anchor="middle">{s}</text>')
for v in range(0,71,10):
    o.append(f'<line x1="{x0}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="#bbb" stroke-dasharray="2,3"/><text x="{x0-8}" y="{Y(v)+4}" text-anchor="end">{v}</text>')
o.append(f'<text x="335" y="395" text-anchor="middle">SiO2 in ore, % of dry ore mass</text>')
o.append(f'<text transform="translate(20,205) rotate(-90)" text-anchor="middle">Free Fe, kg per 100 kg dry ore</text>')
styles=[(0.40,"","40 % Fe ore (solid)"),(0.50,"8,4","50 % Fe ore (dashed)"),(0.60,"2,3","60 % Fe ore (dotted)")]
for i,(f,d,lab) in enumerate(styles):
    pts=[]
    for s in [j*0.5 for j in range(61)]:
        v=max(0.0,100*f-k*s); pts.append(f"{X(s):.1f},{Y(v):.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="black" stroke-width="2" stroke-dasharray="{d}"/>')
    o.append(f'<line x1="400" y1="{70+16*i}" x2="440" y2="{70+16*i}" stroke="black" stroke-width="2" stroke-dasharray="{d}"/><text x="448" y="{74+16*i}">{lab}</text>')
o.append('<text x="335" y="410" text-anchor="middle" font-size="10">Slope = -1.859 kg Fe per kg SiO2. Upper limit only; real bloom is lower. Not to be read below 1 kg. Fixed axes 0-30 %, 0-70 kg.</text></svg>')
import os; os.makedirs("development/illustrations/D01",exist_ok=True)
open("development/illustrations/D01/D01-F01-free-iron-vs-silica.svg","w").write("\n".join(o))
