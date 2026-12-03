import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from C02_outbreak_calc import seir
W,H=640,420; L,R_,T,B=70,20,50,70
xmax,ymax=140,70
def X(t): return L+(W-L-R_)*t/xmax
def Y(v): return H-B-(H-T-B)*v/ymax
out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="12">',
'<rect width="100%" height="100%" fill="white"/>',
f'<text x="{W/2}" y="22" text-anchor="middle" font-size="15" font-weight="bold">Fig C02-F01 Infectious people over time, community of 300, one case on day 0</text>',
f'<text x="{W/2}" y="40" text-anchor="middle" font-size="11">Model: latent 3 d, infectious 4 d (assumed). Not to a forecast. Calc: review/calc/C02_outbreak_calc.py</text>']
for t in range(0,xmax+1,20):
    out.append(f'<line x1="{X(t)}" y1="{T}" x2="{X(t)}" y2="{H-B}" stroke="#bbb"/><text x="{X(t)}" y="{H-B+16}" text-anchor="middle">{t}</text>')
for v in range(0,ymax+1,10):
    out.append(f'<line x1="{L}" y1="{Y(v)}" x2="{W-R_}" y2="{Y(v)}" stroke="#bbb"/><text x="{L-6}" y="{Y(v)+4}" text-anchor="end">{v}</text>')
out.append(f'<rect x="{L}" y="{T}" width="{W-L-R_}" height="{H-T-B}" fill="none" stroke="black"/>')
out.append(f'<text x="{W/2}" y="{H-36}" text-anchor="middle">Days since first case</text>')
out.append(f'<text transform="translate(18 {H/2}) rotate(-90)" text-anchor="middle">Infectious people (count)</text>')
styles=[(1.5,'','R = 1.5'),(2,'8 4','R = 2'),(3,'2 3','R = 3')]
for k,(R,dash,lab) in enumerate(styles):
    o=seir(R,3,4,300,dt=0.01,days=xmax)
    pts=' '.join(f'{X(t):.1f},{Y(i):.1f}' for t,i in o['traj'] if t<=xmax)
    out.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="2" stroke-dasharray="{dash}"/>')
    ly=T+18+k*18
    out.append(f'<line x1="{W-290}" y1="{ly}" x2="{W-250}" y2="{ly}" stroke="black" stroke-width="2" stroke-dasharray="{dash}"/><text x="{W-244}" y="{ly+4}">{lab}  (peak {o["peak_i"]:.0f} on day {o["t_peak"]:.0f})</text>')
out.append('</svg>')
open('development/illustrations/C02/C02-F01-epidemic-curves-community-300.svg','w').write('\n'.join(out))
