"""Makes A07-F09 (stick balance: geometry and sensitivity) and A07-F10 (fair test: detection and false alarm by readings per group). Monochrome SVG."""
import math, numpy as np
from scipy import stats
out="development/illustrations/A07/"
# ---------- F09
W,Hh=700,470
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" font-family="sans-serif" font-size="12">',
'<rect width="100%" height="100%" fill="white"/>',
'<text x="350" y="22" text-anchor="middle" font-size="15" font-weight="bold">F09  Stick balance: where the pan hangers must sit, and how sensitive it is</text>',
'<text x="350" y="40" text-anchor="middle">Left: side view, not to scale. Right: tilt against mass difference, computed (tan t = dm a /(M h)), not measured.</text>']
# left panel: beam
s.append('<rect x="20" y="56" width="330" height="360" fill="none" stroke="#999"/>')
px,py=185,170
s.append(f'<polygon points="{px},{py} {px-14},{py+40} {px+14},{py+40}" fill="white" stroke="black" stroke-width="1.5"/><text x="{px}" y="{py+58}" text-anchor="middle">pivot (hole on a pin)</text>')
s.append(f'<line x1="40" y1="{py}" x2="330" y2="{py}" stroke="black" stroke-width="5"/>')
s.append(f'<text x="{px}" y="{py-14}" text-anchor="middle">beam: pivot at exact middle</text>')
for x in (60,310):
    s.append(f'<line x1="{x}" y1="{py}" x2="{x}" y2="{py+60}" stroke="black"/><line x1="{x-40}" y1="{py+60}" x2="{x+40}" y2="{py+60}" stroke="black" stroke-width="3"/>')
    s.append(f'<path d="M{x-40},{py+60} L{x},{py} L{x+40},{py+60}" fill="none" stroke="black" stroke-dasharray="3,3"/>')
s.append(f'<text x="60" y="{py+80}" text-anchor="middle">pan</text><text x="310" y="{py+80}" text-anchor="middle">pan</text>')
s.append(f'<line x1="{px}" y1="{py+150}" x2="60" y2="{py+150}" stroke="black"/><text x="122" y="{py+166}" text-anchor="middle">a = arm</text>')
s.append(f'<line x1="{px}" y1="{py+8}" x2="{px}" y2="{py+34}" stroke="black" stroke-dasharray="2,2"/>')
s.append(f'<text x="{px+10}" y="{py+110}">h: centre of the beam</text><text x="{px+10}" y="{py+124}">hangs a few mm BELOW</text><text x="{px+10}" y="{py+138}">the pivot line</text>')
s.append('<text x="30" y="372">RULE: the points the pans hang from must lie</text><text x="30" y="388">ON or BELOW the line through the pivot.</text><text x="30" y="404">At 5 kg a pan, 0.25 mm above it tips the beam (script T3).</text>')
# right panel: graph tilt vs dm (0..10 g)
gx0,gx1,gy0,gy1=400,670,90,380
s.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1-gx0}" height="{gy1-gy0}" fill="none" stroke="black"/>')
def GX(v): return gx0+(v/10)*(gx1-gx0)
def GY(t): return gy1-(t/90)*(gy1-gy0)
for v in range(0,11,2):
    s.append(f'<line x1="{GX(v):.1f}" y1="{gy0}" x2="{GX(v):.1f}" y2="{gy1}" stroke="#ddd"/><text x="{GX(v):.1f}" y="{gy1+16}" text-anchor="middle">{v}</text>')
for t in range(0,91,15):
    s.append(f'<line x1="{gx0}" y1="{GY(t):.1f}" x2="{gx1}" y2="{GY(t):.1f}" stroke="#ddd"/><text x="{gx0-6}" y="{GY(t)+4:.1f}" text-anchor="end">{t}</text>')
for (h,dash,lab) in ((0.002,"","h = 2 mm"),(0.005,"6,3","h = 5 mm"),(0.02,"2,3","h = 20 mm")):
    pts=[]
    for i in range(0,101):
        dm=i/10
        t=math.degrees(math.atan(dm/1000*0.5/(0.5*h)))
        pts.append((GX(dm),GY(t)))
    s.append('<polyline fill="none" stroke="black" stroke-width="2" stroke-dasharray="%s" points="%s"/>'%(dash," ".join(f"{a:.1f},{b:.1f}" for a,b in pts)))
for i,(dash,lab) in enumerate((("","h = 2 mm"),("6,3","h = 5 mm"),("2,3","h = 20 mm"))):
    y=205+i*18
    s.append(f'<line x1="500" y1="{y+60}" x2="530" y2="{y+60}" stroke="black" stroke-width="2" stroke-dasharray="{dash}"/><text x="537" y="{y+64}">{lab}</text>')
s.append(f'<text x="{(gx0+gx1)/2}" y="{gy1+36}" text-anchor="middle">Mass difference between pans, dm (grams)</text>')
s.append(f'<text transform="translate(366,{(gy0+gy1)/2}) rotate(-90)" text-anchor="middle">Tilt of beam (degrees)</text>')
s.append(f'<text x="{(gx0+gx1)/2}" y="{gy0-8}" text-anchor="middle">beam 0.5 kg, arm a = 0.5 m</text>')
s.append(f'<text x="350" y="{Hh-18}" text-anchor="middle">Reading: with h = 5 mm one degree of tilt means a mass difference of 0.087 g; shorter h is more sensitive but slower to settle.</text></svg>')
open(out+"A07-F09-stick-balance-hanger-rule-and-sensitivity.svg","w").write("\n".join(s))
# ---------- F10
rng=np.random.default_rng(11)
ns=list(range(2,16))
sd=0.03; N=20000
pt=[];po=[];fa_t=[];fa_o=[]
for n in ns:
    a=rng.normal(0.40,sd,(N,n)); b=rng.normal(0.45,sd,(N,n))
    pt.append((stats.ttest_ind(a,b,equal_var=False,axis=1).pvalue<0.05).mean())
    po.append(((a.max(1)<b.min(1))|(b.max(1)<a.min(1))).mean())
    c=rng.normal(0.40,sd,(N,n))
    fa_t.append((stats.ttest_ind(a,c,equal_var=False,axis=1).pvalue<0.05).mean())
    fa_o.append(((a.max(1)<c.min(1))|(c.max(1)<a.min(1))).mean())
W,Hh=680,470
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" font-family="sans-serif" font-size="12">',
'<rect width="100%" height="100%" fill="white"/>',
'<text x="340" y="22" text-anchor="middle" font-size="15" font-weight="bold">F10  How many readings per material? Two woods with mu 0.40 and 0.45</text>',
'<text x="340" y="40" text-anchor="middle">Simulated, 20,000 runs per point; ASSUMED scatter sd of mu = 0.03 per reading. Not measured.</text>']
x0,x1,y0,y1=70,630,70,370
def X(n): return x0+(n-2)/13*(x1-x0)
def Y(p): return y1-p*(y1-y0)
for p in (0,0.2,0.4,0.6,0.8,1.0):
    s.append(f'<line x1="{x0}" y1="{Y(p):.1f}" x2="{x1}" y2="{Y(p):.1f}" stroke="#ddd"/><text x="{x0-6}" y="{Y(p)+4:.1f}" text-anchor="end">{p:.1f}</text>')
for n in ns:
    s.append(f'<text x="{X(n):.1f}" y="{y1+16}" text-anchor="middle">{n}</text>')
s.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="black"/>')
s.append(f'<line x1="{x0}" y1="{Y(0.8):.1f}" x2="{x1}" y2="{Y(0.8):.1f}" stroke="black" stroke-dasharray="1,4"/><text x="{x1-4}" y="{Y(0.8)-4:.1f}" text-anchor="end">0.8 = usual aim</text>')
def line(vals,dash,mark):
    pts=[(X(n),Y(v)) for n,v in zip(ns,vals)]
    s.append('<polyline fill="none" stroke="black" stroke-width="2" stroke-dasharray="%s" points="%s"/>'%(dash," ".join(f"{a:.1f},{b:.1f}" for a,b in pts)))
    for a,b in pts:
        if mark=="c": s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3.5" fill="black"/>')
        else: s.append(f'<rect x="{a-3.5:.1f}" y="{b-3.5:.1f}" width="7" height="7" fill="white" stroke="black"/>')
line(pt,"","c"); line(po,"6,3","s"); line(fa_t,"2,3","c"); line(fa_o,"2,3","s")
leg=[("","c","Detects the difference: t-test"),("6,3","s","Detects the difference: ranges do not overlap"),("2,3","c","False alarm (no real difference): t-test"),("2,3","s","False alarm: ranges do not overlap")]
for i,(d,m,t) in enumerate(leg):
    y=205+i*18
    s.append(f'<line x1="330" y1="{y}" x2="365" y2="{y}" stroke="black" stroke-width="2" stroke-dasharray="{d}"/>')
    if m=="c": s.append(f'<circle cx="347" cy="{y}" r="3.5" fill="black"/>')
    else: s.append(f'<rect x="343.5" y="{y-3.5}" width="7" height="7" fill="white" stroke="black"/>')
    s.append(f'<text x="372" y="{y+4}">{t}</text>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+38}" text-anchor="middle">Readings per material (n)</text>')
s.append(f'<text transform="translate(22,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Share of repeated experiments that say "different"</text>')
s.append(f'<text x="340" y="{Hh-34}" text-anchor="middle">Reading: with 5 readings each the t-test finds the 0.05 difference {pt[3]*100:.0f} % of the time, the no-overlap rule {po[3]*100:.0f} %;</text>')
s.append(f'<text x="340" y="{Hh-18}" text-anchor="middle">8 readings each reach 0.8 for the t-test. No-overlap is safe against false alarms but slow.</text></svg>')
open(out+"A07-F10-readings-per-material-detection-and-false-alarm.svg","w").write("\n".join(s))
print("F10 values n=3,5,8:",[ (round(pt[i],3),round(po[i],3)) for i in (1,3,6)])
print("first n with t power>=0.8:",[n for n,v in zip(ns,pt) if v>=0.8][0],"first n with overlap-rule power>=0.8:",([n for n,v in zip(ns,po) if v>=0.8] or ["none to 15"])[0])
