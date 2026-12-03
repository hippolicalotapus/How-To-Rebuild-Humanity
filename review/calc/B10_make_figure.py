import math
W,H=640,400; x0,x1,y0,y1=70,600,340,50   # plot box; x: 0-6.21 h ; y: 0-3.6 m
T=6.2103; R=3.6
X=lambda t:x0+(x1-x0)*t/T
Y=lambda h:y0-(y0-y1)*h/R
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="sans-serif" font-size="12">'%(W,H,W,H),
'<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="24" text-anchor="middle" font-size="15" font-weight="bold">B10-F01 Rising tide: rule of twelfths against cosine curve (range 3.6 m)</text>']
for h in [0,0.9,1.8,2.7,3.6]:
    o.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#999" stroke-dasharray="2 4"/>'%(x0,Y(h),x1,Y(h)))
    o.append('<text x="%d" y="%.1f" text-anchor="end">%.1f</text>'%(x0-6,Y(h)+4,h))
for k in range(7):
    t=k*T/6
    o.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="black"/>'%(X(t),y0,X(t),y0+5))
    o.append('<text x="%.1f" y="%d" text-anchor="middle">%.2f</text>'%(X(t),y0+19,t))
o.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="black"/>'%(x0,y1,x1-x0,y0-y1))
pts=" ".join("%.1f,%.1f"%(X(T*i/200),Y(R*(1-math.cos(math.pi*i/200))/2)) for i in range(201))
o.append('<polyline points="%s" fill="none" stroke="black" stroke-width="2"/>'%pts)
tw=[0,1,3,6,9,11,12]
pp=" ".join("%.1f,%.1f"%(X(k*T/6),Y(R*tw[k]/12)) for k in range(7))
o.append('<polyline points="%s" fill="none" stroke="black" stroke-width="1.5" stroke-dasharray="7 4"/>'%pp)
for k in range(7):
    cx,cy=X(k*T/6),Y(R*tw[k]/12)
    o.append('<rect x="%.1f" y="%.1f" width="8" height="8" fill="white" stroke="black"/>'%(cx-4,cy-4))
    o.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="11">%d/12</text>'%(cx+ (0 if k<6 else -2),cy-10 if k>2 else cy-10,tw[k]) if False else '')
for k in range(1,7):
    cx,cy=X(k*T/6),Y(R*tw[k]/12)
    o.append('<text x="%.1f" y="%.1f" text-anchor="end" font-size="11">%d/12</text>'%(cx-8,cy-4,tw[k]))
o.append('<text x="335" y="385" text-anchor="middle">Hours after low water (steps of 1.035 h)</text>')
o.append('<text transform="translate(18,195) rotate(-90)" text-anchor="middle">Height above low water (m)</text>')
o.append('<line x1="90" y1="62" x2="130" y2="62" stroke="black" stroke-width="2"/><text x="136" y="66">1 cosine curve (model)</text>')
o.append('<line x1="90" y1="82" x2="130" y2="82" stroke="black" stroke-width="1.5" stroke-dasharray="7 4"/><text x="136" y="86">2 rule of twelfths (squares: 0,1,3,6,9,11,12 twelfths)</text>')
o.append('<text x="90" y="106" font-size="11">Largest gap 0.06 m (steps 1 and 5).</text>')
o.append('</svg>')
open('development/illustrations/B10/B10-F01-rule-of-twelfths-20261204T010000Z.svg','w').write("\n".join(o))
