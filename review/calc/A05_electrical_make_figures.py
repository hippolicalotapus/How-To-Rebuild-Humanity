#!/usr/bin/env python3
"""Makes A05-F10 (max cable length for 3 percent drop) from the same resistance model as A05_electrical_calc.py."""
import math
rho=1.72e-8
def R100(n):
    d=0.127*92**((36-n)/39)*1e-3; return rho*100/(math.pi*d*d/4)
gauges=[14,12,10,8,6,4,2,0]; lab=["14","12","10","8","6","4","2","1/0"]
W,H=760,520; x0,y0,x1,y1=90,60,720,440
import math as m
lo,hi=0.5,300
def Y(v): return y1-(m.log10(v)-m.log10(lo))/(m.log10(hi)-m.log10(lo))*(y1-y0)
def X(i): return x0+30+i*(x1-x0-60)/(len(gauges)-1)
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12">'%(W,H),
'<rect width="%d" height="%d" fill="#fff"/>'%(W,H),
'<text x="%d" y="26" font-size="15" font-weight="bold">A05-F10  Longest cable run (one way) for 3 percent voltage drop</text>'%x0,
'<text x="%d" y="44">Copper, resistance from AWG diameters; 12, 24, 48 V; 10 A solid, 30 A dashed; log scale; script A05_electrical_calc.py</text>'%x0]
for v in (1,2,5,10,20,50,100,200):
    out.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="#bbb" stroke-width="0.6"/><text x="%d" y="%.1f" text-anchor="end">%d m</text>'%(x0,x1,Y(v),Y(v),x0-6,Y(v)+4,v))
for i,l in enumerate(lab):
    out.append('<text x="%.1f" y="%d" text-anchor="middle">%s</text>'%(X(i),y1+18,l))
out.append('<text x="%d" y="%d" text-anchor="middle">Wire gauge (AWG)</text>'%((x0+x1)//2,y1+38))
styles={12:"#000",24:"#555",48:"#999"}
for Vs,col in styles.items():
    for I,dash in ((10,""),(30,' stroke-dasharray="6,4"')):
        pts=[(X(i),Y(0.03*Vs/(2*I*R100(n)/100))) for i,n in enumerate(gauges)]
        out.append('<polyline fill="none" stroke="%s" stroke-width="2"%s points="%s"/>'%(col,dash," ".join("%.1f,%.1f"%p for p in pts)))
        out.append('<text x="%.1f" y="%.1f" font-size="11">%d V %d A</text>'%(pts[0][0]+6,pts[0][1]-6,Vs,I))
out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000"/><line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000"/>'%(x0,y0,x0,y1,x0,y1,x1,y1))
out.append('</svg>')
open('development/illustrations/A05/A05-F10-cable-run-length-for-3-percent-drop.svg','w').write("\n".join(out))
