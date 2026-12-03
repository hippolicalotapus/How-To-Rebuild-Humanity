"""Builds B06-F01 SVG: RH (x 40-100%) vs T (y 24-40 C) with Tw isopleths 27, 29, 30.55 C."""
import math
def tw(T, RH):
    return (T*math.atan(0.151977*(RH+8.313659)**0.5)+math.atan(T+RH)-math.atan(RH-1.676331)
            +0.00391838*RH**1.5*math.atan(0.023101*RH)-4.686035)
X0,X1,Y0,Y1=80,560,300,40   # px
def px(rh): return X0+(rh-40)/60*(X1-X0)
def py(t): return Y0-(t-24)/16*(Y0-Y1)
def curve(target):
    pts=[]
    for T10 in range(240,401):
        T=T10/10; lo,hi=40,100
        if tw(T,40)>target: continue
        if tw(T,99)<target: continue
        for _ in range(50):
            m=(lo+hi)/2
            if tw(T,m)<target: lo=m
            else: hi=m
        pts.append((px(lo),py(T)))
    return pts
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" font-family="sans-serif" font-size="12">',
'<title>B06-F01 Wet-bulb work bands: air temperature vs relative humidity (sea level, not a safety standard)</title>',
'<rect width="680" height="400" fill="#fff"/>',
f'<rect x="{X0}" y="{Y1}" width="{X1-X0}" height="{Y0-Y1}" fill="none" stroke="#000" stroke-width="2"/>']
for rh in range(40,101,10):
    s.append(f'<line x1="{px(rh)}" y1="{Y0}" x2="{px(rh)}" y2="{Y0+6}" stroke="#000"/><text x="{px(rh)}" y="{Y0+20}" text-anchor="middle">{rh}</text>')
    s.append(f'<line x1="{px(rh)}" y1="{Y1}" x2="{px(rh)}" y2="{Y0}" stroke="#000" stroke-width="0.4" stroke-dasharray="2 4"/>')
for t in range(24,41,2):
    s.append(f'<line x1="{X0-6}" y1="{py(t)}" x2="{X0}" y2="{py(t)}" stroke="#000"/><text x="{X0-10}" y="{py(t)+4}" text-anchor="end">{t}</text>')
    s.append(f'<line x1="{X0}" y1="{py(t)}" x2="{X1}" y2="{py(t)}" stroke="#000" stroke-width="0.4" stroke-dasharray="2 4"/>')
styles={27:('none','2','1 Tw 27'),29:('8 4','2','2 Tw 29'),30.55:('2 3','3','3 Tw 30.55')}
for tg,(dash,w,lab) in styles.items():
    p=curve(tg)
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p)
    da=f' stroke-dasharray="{dash}"' if dash!='none' else ''
    s.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w}"{da}/>')
    x,y=p[len(p)//2] if tg!=30.55 else p[len(p)//3]
    s.append(f'<text x="{x+6:.0f}" y="{y-4:.0f}">{lab}</text>')
s.append(f'<text x="{(X0+X1)/2}" y="{Y0+40}" text-anchor="middle">relative humidity RH (%)</text>')
s.append(f'<text x="20" y="{(Y0+Y1)/2}" transform="rotate(-90 20 {(Y0+Y1)/2})" text-anchor="middle">air temperature T (C)</text>')
s.append('<text x="90" y="230">A: below 1 = work</text>')
s.append('<text x="90" y="246">B: between 1 and 2 = light work + rest</text>')
s.append('<text x="90" y="262">C: above 2 = rest in shade</text>')
s.append('<text x="90" y="278">Curve 3 = study mean critical Tw 30.55 C</text>')
s.append('<text x="40" y="360">Curves from Stull (2011) formula, review/calc/B06_make_figure.py. Sea level only. Bands 27 and 29 C are this book\'s</text>')
s.append('<text x="40" y="376">ASSUMED planning values, not verified safety limits. Not to scale beyond the printed axes. Draft.</text>')
s.append('</svg>')
open('development/illustrations/B06/B06-F01-wetbulb-work-bands.svg','w').write('\n'.join(s))
