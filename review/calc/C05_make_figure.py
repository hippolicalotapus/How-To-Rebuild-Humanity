g=9.80665
W,H=640,440; x0,y0,x1,y1=70,380,600,50
def X(h): return x0+h/400*(x1-x0)
def Y(p): return y0-p/9*(y0-y1)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="20" text-anchor="middle" font-size="14" font-weight="bold">C05-F01 Ash load on a roof vs depth, P = rho g h (plan area)</text>']
for h in range(0,401,100):
    o.append(f'<line x1="{X(h):.1f}" y1="{y0}" x2="{X(h):.1f}" y2="{y1}" stroke="#999" stroke-dasharray="3,3"/><text x="{X(h):.1f}" y="{y0+16}" text-anchor="middle">{h}</text>')
for p in range(0,10,1):
    o.append(f'<line x1="{x0}" y1="{Y(p):.1f}" x2="{x1}" y2="{Y(p):.1f}" stroke="#ddd"/><text x="{x0-6}" y="{Y(p)+4:.1f}" text-anchor="end">{p}</text>')
o.append(f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>')
for rho,dash,lab in ((700,'2,4','dry 700'),(1300,'8,3','dry 1300'),(1500,'','wet 1500'),(2000,'12,3,2,3','wet 2000')):
    pts=f"{X(0):.1f},{Y(0):.1f} {X(400):.1f},{Y(rho*g*0.4/1000):.1f}"
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2"{d}/>')
    o.append(f'<text x="{X(400)-4:.1f}" y="{Y(rho*g*0.4/1000)-5:.1f}" text-anchor="end">{lab} kg/m3</text>')
for p,l in ((2,'2 kPa: survey damage onset (Spence 2005)'),(7.5,'7.5 kPa: collapse likely (Spence 2005)')):
    o.append(f'<line x1="{x0}" y1="{Y(p):.1f}" x2="{x1}" y2="{Y(p):.1f}" stroke="black" stroke-width="3" stroke-opacity="0.45"/><text x="{x0+6}" y="{Y(p)-5:.1f}">{l}</text>')
o.append('<text x="335" y="415" text-anchor="middle">Ash depth h (mm)</text>')
o.append('<text transform="translate(18,215) rotate(-90)" text-anchor="middle">Load P (kPa)</text>')
o.append('<text x="335" y="433" text-anchor="middle" font-size="11">Lines are computed, not measured. Densities are examples; measure yours (section 8). Not a design chart.</text>')
o.append('</svg>')
open('development/illustrations/C05/C05-F01-ash-load-vs-thickness.svg','w').write("\n".join(o))
