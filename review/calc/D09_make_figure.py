# D09-F01: M/M/1 mean time in system vs utilisation (monochrome SVG, fixed axes)
W,H=640,420; x0,y0,x1,y1=70,360,600,50
def X(r): return x0+(x1-x0)*r/1.0
def Y(w): return y0-(y0-y1)*w/10.0   # hours, 0..10 (mu=10/h)
pts=[(r/100,1/(10-10*r/100)) for r in range(0,99)]
pts=[(r,w) for r,w in pts if w<=10]
path=" ".join(("M" if i==0 else "L")+"%.1f,%.1f"%(X(r),Y(w)) for i,(r,w) in enumerate(pts))
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="sans-serif" font-size="12">'%(W,H,W,H),
'<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="24" text-anchor="middle" font-size="14">D09-F01  Mean time in system W = 1/(mu - lambda) vs utilisation (single station, mu = 10 jobs/h)</text>',
'<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="black"/>'%(x0,y1,x1-x0,y0-y1)]
for i in range(0,11):
    r=i/10; s.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="black" stroke-width="0.4" stroke-dasharray="2,3"/>'%(X(r),y1,X(r),y0))
    s.append('<text x="%.1f" y="%d" text-anchor="middle">%.1f</text>'%(X(r),y0+16,r))
for w in range(0,11,2):
    s.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="black" stroke-width="0.4" stroke-dasharray="2,3"/>'%(x0,Y(w),x1,Y(w)))
    s.append('<text x="%d" y="%.1f" text-anchor="end">%d</text>'%(x0-6,Y(w)+4,w))
s.append('<path d="%s" fill="none" stroke="black" stroke-width="2"/>'%path)
for r,lab in ((0.5,"0.50: 0.2 h"),(0.8,"0.80: 0.5 h"),(0.9,"0.90: 1.0 h"),(0.95,"0.95: 2.0 h")):
    w=1/(10-10*r); s.append('<circle cx="%.1f" cy="%.1f" r="4" fill="white" stroke="black" stroke-width="1.5"/>'%(X(r),Y(w)))
    s.append('<text x="%.1f" y="%.1f" text-anchor="end">%s</text>'%(X(r)-8,Y(w)-8,lab))
s.append('<text x="335" y="395" text-anchor="middle">Utilisation (arrival rate / service rate), dimensionless</text>')
s.append('<text transform="translate(18,205) rotate(-90)" text-anchor="middle">Mean time in system W, hours</text>')
s.append('<text x="75" y="%d" font-size="10">Model: M/M/1 queue, random arrivals and service times. Not to scale of any real shop; curve computed by review/calc/D09_make_figure.py.</text>'%(H-4))
s.append('</svg>')
open('development/illustrations/D09/D09-F01-time-in-system-vs-utilisation.svg','w').write("\n".join(s))
