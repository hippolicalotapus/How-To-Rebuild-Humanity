import math
W,H=640,440; x0,y0,x1,y1=70,380,600,50
# log-log: x hours 1..1000, y relative rate 1e-4..1 (R/R1)
def X(t): return x0+(math.log10(t)-0)/3*(x1-x0)
def Y(r): return y0-(math.log10(r)+4)/4*(y0-y1)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="12">',
 '<rect width="100%" height="100%" fill="white"/>',
 '<text x="320" y="20" text-anchor="middle" font-size="14" font-weight="bold">C01-F01 Fallout dose rate fall-off, R(t)/R1 = t^-1.2 (log-log, not to scale of any real event)</text>']
for t in (1,10,100,1000):
    o.append(f'<line x1="{X(t):.1f}" y1="{y0}" x2="{X(t):.1f}" y2="{y1}" stroke="#999" stroke-dasharray="3,3"/><text x="{X(t):.1f}" y="{y0+16}" text-anchor="middle">{t}</text>')
for e in range(-4,1):
    o.append(f'<line x1="{x0}" y1="{Y(10**e):.1f}" x2="{x1}" y2="{Y(10**e):.1f}" stroke="#999" stroke-dasharray="3,3"/><text x="{x0-6}" y="{Y(10**e)+4:.1f}" text-anchor="end">1e{e}</text>')
o.append(f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>')
pts=" ".join(f"{X(t):.1f},{Y(t**-1.2):.1f}" for t in [10**(i/20) for i in range(0,61)])
o.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2.5"/>')
for t,l in ((1,'1 h'),(7,'7 h'),(49,'49 h (2 d)'),(343,'343 h (14 d)')):
    o.append(f'<circle cx="{X(t):.1f}" cy="{Y(t**-1.2):.1f}" r="4" fill="white" stroke="black" stroke-width="2"/><text x="{X(t)+8:.1f}" y="{Y(t**-1.2)-8:.1f}">{l}: {t**-1.2:.4f}</text>')
o.append('<text x="335" y="415" text-anchor="middle">Hours after burst, t (log scale)</text>')
o.append('<text transform="translate(18,215) rotate(-90)" text-anchor="middle">Dose rate relative to 1-hour value R1 (log scale)</text>')
o.append('<text x="335" y="433" text-anchor="middle" font-size="11">Each x7 in time gives about /10.3 in rate (7^1.2). Valid roughly 1 h to a few months; single burst; not a measurement.</text>')
o.append('</svg>')
open('development/illustrations/C01/C01-F01-fallout-decay-curve.svg','w').write("\n".join(o))
