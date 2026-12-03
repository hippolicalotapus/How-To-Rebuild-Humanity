"""Draws C04-F01 timeline (log time axis). Run: python3 review/calc/C04_make_figure.py"""
import math
W,H=720,330
x0,x1=70,690
tmin,tmax=1,10000   # minutes, 1 min to ~6.9 d
def X(m): return x0+(math.log10(m)-0)/(math.log10(tmax))*(x1-x0)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">',
 '<title>C04-F01 Timeline from solar flare to geomagnetic storm (log time axis, not to scale beyond axis)</title>',
 f'<rect width="{W}" height="{H}" fill="white"/>',
 '<text x="360" y="20" text-anchor="middle" font-size="14" font-weight="bold">C04-F01 Time after flare seen (log axis, minutes)</text>',
 f'<line x1="{x0}" y1="200" x2="{x1}" y2="200" stroke="black" stroke-width="2"/>']
ticks=[(1,'1 min'),(10,'10 min'),(60,'1 h'),(600,'10 h'),(1440,'1 d'),(4320,'3 d'),(10000,'6.9 d')]
for m,l in ticks:
    o.append(f'<line x1="{X(m):.1f}" y1="195" x2="{X(m):.1f}" y2="206" stroke="black"/><text x="{X(m):.1f}" y="220" text-anchor="middle">{l}</text>')
# markers
def mark(m,y,txt,dash=False,anchor='middle'):
    d=' stroke-dasharray="4,3"' if dash else ''
    o.append(f'<line x1="{X(m):.1f}" y1="200" x2="{X(m):.1f}" y2="{y+6}" stroke="black"{d}/>')
    o.append(f'<circle cx="{X(m):.1f}" cy="200" r="4" fill="black"/>')
    for i,t in enumerate(txt):
        o.append(f'<text x="{X(m):.1f}" y="{y-12*(len(txt)-1-i)}" text-anchor="{anchor}">{t}</text>')
mark(8.32,130,['(1) 8.3 min','light-speed effects:','HF radio, GPS errors'],anchor='start')
mark(17.6*60,110,['(2) 17.6 h','Carrington CME','arrival (estimate)'])
mark(48*60,70,['(3) 2 d','CME at about','866 km/s'],anchor='middle')
o.append(f'<rect x="{X(17.6*60):.1f}" y="245" width="{X(4320)-X(17.6*60):.1f}" height="18" fill="none" stroke="black"/>')
o.append(f'<text x="{(X(17.6*60)+X(4320))/2:.1f}" y="258" text-anchor="middle">(4) warning window for CME-driven effects: about 17.6 h to several days</text>')
o.append(f'<text x="{x0}" y="295" font-size="10">Sources: Wikipedia Carrington Event (17.6 h est.); light time computed (review/calc/C04_solar_calc.py T1). Proton arrival not drawn: not verified.</text>')
o.append(f'<text x="{x0}" y="310" font-size="10">Axis is logarithmic: equal distances are equal ratios of time. Not to scale as a drawing.</text>')
o.append('</svg>')
open('development/illustrations/C04/C04-F01-flare-to-storm-timeline.svg','w').write('\n'.join(o))
