import math
tau=100e-6
W,H=640,420; x0,y0,x1,y1=80,360,600,50
xmax=20000.0; ymax=5000.0
def X(n): return x0+(x1-x0)*n/xmax
def Y(m): return y0-(y0-y1)*m/ymax
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="12">',
'<title>GM tube dead-time response, tau = 100 microseconds</title>','<rect width="100%" height="100%" fill="white"/>',
f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>']
for v in range(0,20001,5000):
    o.append(f'<line x1="{X(v)}" y1="{y0}" x2="{X(v)}" y2="{y0+5}" stroke="black"/><text x="{X(v)}" y="{y0+20}" text-anchor="middle">{v}</text>')
for v in range(0,5001,1000):
    o.append(f'<line x1="{x0-5}" y1="{Y(v)}" x2="{x0}" y2="{Y(v)}" stroke="black"/><text x="{x0-8}" y="{Y(v)+4}" text-anchor="end">{v}</text>')
def poly(f,dash):
    pts=" ".join(f"{X(n):.1f},{Y(f(n)):.1f}" for n in range(0,20001,100) if f(n)<=ymax)
    return f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2" {dash}/>'
o.append(f'<line x1="{X(0)}" y1="{Y(0)}" x2="{X(5000)}" y2="{Y(5000)}" stroke="black" stroke-dasharray="2 4"/>')
o.append(poly(lambda n:n/(1+n*tau),'stroke-dasharray="8 4"'))
o.append(poly(lambda n:n*math.exp(-n*tau),''))
o.append(f'<circle cx="{X(10000)}" cy="{Y(10000*math.exp(-1))}" r="4" fill="black"/><text x="{X(10000)+8}" y="{Y(10000*math.exp(-1))-8}">paralyzable peak 3679 cps at 10000 cps</text>')
o.append(f'<text x="{X(3000)}" y="{Y(3900)}">ideal (m = n)</text>')
o.append(f'<text x="{X(11500)}" y="{Y(2650)}">non-paralyzable, (plateau 10000 cps, off scale)</text>')
o.append(f'<text x="{X(11500)}" y="{Y(900)}">solid = paralyzable: reading FALLS</text>')
o.append(f'<text x="{X(11500)}" y="{Y(500)}">toward zero at very high rates</text>')
o.append(f'<text x="{(x0+x1)/2}" y="{H-12}" text-anchor="middle">true count rate n (counts per second)</text>')
o.append(f'<text transform="translate(18,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">indicated count rate m (counts per second)</text>')
o.append(f'<text x="{x0}" y="30" font-size="14">Fig C01-F02. GM tube dead time, tau = 100 microseconds (assumed)</text></svg>')
open("development/illustrations/C01/C01-F02-gm-dead-time-response.svg","w").write("\n".join(o))
