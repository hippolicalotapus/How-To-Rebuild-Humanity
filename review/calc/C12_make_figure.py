"""C12-F01: value of 1 unit of cash held t days at daily inflation d. Run: python3 -I review/calc/C12_make_figure.py"""
W,H=760,470; L,R,T,B=80,40,60,80
def X(t): return L+(W-L-R)*t/14
def Y(v): return H-B-(H-T-B)*v
rates=[(0.01,"1%/day","0",""),(0.05,"5%/day","8 3",""),(0.19,"19%/day","3 3",""),(0.41,"41%/day","12 3 2 3","")]
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
f'<text x="{W/2}" y="24" text-anchor="middle" font-size="15" font-weight="bold">C12-F01 Purchasing power of 1 unit of cash held t days</text>',
f'<text x="{W/2}" y="42" text-anchor="middle">Value = 1/(1+d)^t, d = daily price rise. Not to scale for any real episode.</text>']
for t in range(0,15,2): s.append(f'<line x1="{X(t)}" y1="{T}" x2="{X(t)}" y2="{H-B}" stroke="#ccc"/><text x="{X(t)}" y="{H-B+18}" text-anchor="middle">{t}</text>')
for i in range(0,11,2):
    v=i/10; s.append(f'<line x1="{L}" y1="{Y(v)}" x2="{W-R}" y2="{Y(v)}" stroke="#ccc"/><text x="{L-8}" y="{Y(v)+4}" text-anchor="end">{v:.1f}</text>')
s.append(f'<rect x="{L}" y="{T}" width="{W-L-R}" height="{H-T-B}" fill="none" stroke="black"/>')
for k,(d,lab,dash,_) in enumerate(rates):
    pts=' '.join(f'{X(t/4):.1f},{Y(1/(1+d)**(t/4)):.1f}' for t in range(0,57))
    da='' if dash=="0" else f' stroke-dasharray="{dash}"'
    s.append(f'<polyline fill="none" stroke="black" stroke-width="2.2"{da} points="{pts}"/>')
    ly=T+18+k*18
    s.append(f'<line x1="{W-R-150}" y1="{ly-4}" x2="{W-R-110}" y2="{ly-4}" stroke="black" stroke-width="2.2"{da}/><text x="{W-R-104}" y="{ly}">{lab}</text>')
s.append(f'<text x="{W/2}" y="{H-36}" text-anchor="middle">Days the cash is held before it is spent, t</text>')
s.append(f'<text transform="translate(24 {H/2}) rotate(-90)" text-anchor="middle">Goods it still buys (fraction of day 0)</text>')
s.append(f'<text x="{L+8}" y="{H-12}">Check points (Table 2): 5%/day, t=7 gives 0.711; 41%/day, t=3 gives 0.357.</text></svg>')
open('development/illustrations/C12/C12-F01-cash-value-vs-holding-time.svg','w').write('\n'.join(s))
