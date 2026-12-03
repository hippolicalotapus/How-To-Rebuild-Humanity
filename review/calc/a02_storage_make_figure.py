"""Plots A02-P06: bin cooling time constant vs radius. Run: python3 -I review/calc/a02_storage_make_figure.py <outfile.svg>"""
import sys
rho, cp = 780.0, 1600.0
W,H=520,330; x0,y0,x1,y1=70,50,490,270
def X(R): return x0+(R-0.5)/(3.0-0.5)*(x1-x0)
def Y(t): return y1-(t/200.0)*(y1-y0)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
'<text x="260" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P06  Bin cooling time constant by conduction alone</text>',
f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="black"/>']
for t in range(0,201,50):
    o.append(f'<line x1="{x0}" y1="{Y(t)}" x2="{x1}" y2="{Y(t)}" stroke="black" stroke-width="0.3" stroke-dasharray="2,3"/><text x="{x0-6}" y="{Y(t)+4}" text-anchor="end">{t}</text>')
for R in (0.5,1.0,1.5,2.0,2.5,3.0):
    o.append(f'<line x1="{X(R)}" y1="{y1}" x2="{X(R)}" y2="{y1+4}" stroke="black"/><text x="{X(R)}" y="{y1+16}" text-anchor="middle">{R:.1f}</text>')
o.append(f'<text x="{(x0+x1)/2}" y="{y1+32}" text-anchor="middle">Bin radius R (m)</text>')
o.append(f'<text transform="translate(22,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Time constant tau (days)</text>')
styles={0.12:("none","k = 0.12 W/m/K"),0.15:("6,3","k = 0.15 W/m/K"),0.20:("2,3","k = 0.20 W/m/K")}
ly=y0+18
for k,(dash,lab) in styles.items():
    a=k/(rho*cp); pts=[]
    for i in range(0,51):
        R=0.5+i*0.05; t=R*R/(5.783*a)/86400; pts.append(f"{X(R):.1f},{Y(t):.1f}")
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="black" stroke-width="1.6" stroke-dasharray="{dash if dash!="none" else ""}"/>')
    o.append(f'<line x1="{x0+12}" y1="{ly}" x2="{x0+46}" y2="{ly}" stroke="black" stroke-width="1.6" stroke-dasharray="{dash if dash!="none" else ""}"/><text x="{x0+52}" y="{ly+4}">{lab}</text>'); ly+=16
o.append(f'<text x="260" y="{H-8}" text-anchor="middle" font-size="10">Assumed: grain density 780 kg/m3, specific heat 1.6 kJ/kg/K; k not source-checked. tau = R^2 / (5.783 alpha). Draft.</text>')
o.append('</svg>')
open(sys.argv[1],'w').write("\n".join(o))
