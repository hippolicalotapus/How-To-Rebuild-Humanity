#!/usr/bin/env python3
"""Makes A05-F13 (belt capacity vs width) and A05-F14 (trip hammer geometry and timing), monochrome SVG.
Uses the model in A05_mechanisms_calc.py (imported with output suppressed)."""
import math, io, contextlib, importlib.util, os
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("m",os.path.join(here,"A05_mechanisms_calc.py"))
m=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
out=os.path.join(here,"..","..","development","illustrations","A05")
th=m.wrap(0.6,0.18,1.8)
def thick(b): return 5.0 if b<=63 else (6.5 if b<=140 else 8.0)
# ---- F13
W,H=760,540; x0,x1,y0,y1=90,720,440,100
def X(b): return x0+(b-40)/(200-40)*(x1-x0)
def Y(p): return y0-(p/7.0)*(y0-y1)
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12"><rect width="%d" height="%d" fill="#fff"/>'%(W,H,W,H)]
s.append('<text x="90" y="26" font-size="15" font-weight="bold">A05-F13  Power a leather flat belt can carry vs belt width</text>')
s.append('<text x="90" y="44">Oak-tanned leather on iron pulley, wrap 167 deg, strength 1.75 MPa, raw-hide lace joint 65 %.</text>')
s.append('<text x="90" y="60">Thickness 5 / 6.5 / 8 mm by width (steps). Friction values from one secondary table. Script A05_mechanisms_calc.py</text>')
for p in (0,1,2,3,4,5,6,7):
    s.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="#bbb" stroke-width="0.6"/><text x="84" y="%.1f" text-anchor="end">%.0f</text>'%(x0,x1,Y(p),Y(p),Y(p)+4,p))
for b in range(40,201,20):
    s.append('<text x="%.1f" y="%d" text-anchor="middle">%d</text>'%(X(b),y0+18,b))
s.append('<text x="405" y="%d" text-anchor="middle">Belt width (mm)</text>'%(y0+40))
s.append('<text transform="translate(30,270) rotate(-90)" text-anchor="middle">Power through belt (kW)</text>')
s.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="#000" stroke-width="1" stroke-dasharray="2,3"/><text x="%d" y="%.1f" font-size="11" text-anchor="end">0.5 kW needed (original example)</text>'%(x0,x1,Y(0.5),Y(0.5),x1-6,Y(0.5)-5))
curves=[(7.5,0.25,'#000','',"7.5 m/s, dry"),(7.5,0.15,'#000','6,4',"7.5 m/s, greasy"),(2.83,0.25,'#666','',"2.83 m/s, dry (original pulley example)"),(2.83,0.15,'#666','6,4',"2.83 m/s, greasy")]
for v,mu,col,dash,lab in curves:
    pts=[]
    for b in range(40,201,2):
        te,_=m.Te_max(b,thick(b),v,mu,th); pts.append((b,te*v/1000))
    s.append('<polyline fill="none" stroke="%s" stroke-width="2" %s points="%s"/>'%(col,('stroke-dasharray="%s"'%dash) if dash else ''," ".join("%.1f,%.1f"%(X(b),Y(p)) for b,p in pts)))
lg=[("7.5 m/s belt, dry (mu 0.25)","#000",""),("7.5 m/s belt, greasy (mu 0.15)","#000","6,4"),("2.83 m/s belt, dry","#666",""),("2.83 m/s belt, greasy","#666","6,4")]
s.append('<rect x="100" y="84" width="250" height="92" fill="#fff" stroke="#000"/>')
for i,(lab,col,dash) in enumerate(lg):
    yy=102+i*20
    s.append('<line x1="108" x2="148" y1="%d" y2="%d" stroke="%s" stroke-width="2" %s/><text x="156" y="%d" font-size="11">%s</text>'%(yy,yy,col,('stroke-dasharray="%s"'%dash) if dash else '',yy+4,lab))
s.append('<text x="90" y="%d" font-size="11">Steps in each line are the thickness changes. Not a tested rating. Not specialist-reviewed.</text></svg>'%(H-14))
open(os.path.join(out,"A05-F13-belt-capacity-vs-width.svg"),"w").write("\n".join(s))
# ---- F14
W,H=760,600
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12"><rect width="%d" height="%d" fill="#fff"/>'%(W,H,W,H)]
s.append('<text x="40" y="26" font-size="15" font-weight="bold">A05-F14  Trip hammer: helve geometry and the timing of one blow</text>')
s.append('<text x="40" y="44">Not to scale. Dimensions are the worked example (30 kg head, 0.35 m lift, 8 cams, 9 rpm). Script A05_mechanisms_calc.py</text>')
# helve: pivot at (300,230); head at left (b=1.5 -> 300 px), cam end right (a=0.5 -> 100 px)
px,py=430,190
s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="7"/>'%(px-300,py+6,px+110,py-4))
s.append('<rect x="%d" y="%d" width="46" height="54" fill="#999" stroke="#000" stroke-width="2"/><text x="%d" y="%d" font-size="11" text-anchor="middle">30 kg</text>'%(px-325,py-24,px-302,py+8))
s.append('<polygon points="%d,%d %d,%d %d,%d" fill="#fff" stroke="#000" stroke-width="2"/><text x="%d" y="%d" text-anchor="middle" font-size="11">pivot</text>'%(px,py+4,px-14,py+44,px+14,py+44,px,py+60))
s.append('<rect x="%d" y="%d" width="140" height="26" fill="#ccc" stroke="#000"/><text x="%d" y="%d" font-size="11" text-anchor="middle">anvil on rock fill</text>'%(px-370,py+66,px-300,py+84))
# cam wheel on right
cx,cy,R=px+90,py+150,70
s.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#000" stroke-width="2"/><circle cx="%d" cy="%d" r="6" fill="#000"/>'%(cx,cy,R,cx,cy))
for i in range(8):
    a=math.radians(i*45-90)
    s.append('<rect x="%.1f" y="%.1f" width="14" height="30" fill="#777" stroke="#000" transform="rotate(%.1f %.1f %.1f)"/>'%(cx-7+0, cy-R-24, i*45, cx, cy))
s.append('<text x="%d" y="%d" text-anchor="middle" font-size="11">shaft 9 rpm, 8 cams 45 deg apart</text>'%(cx,cy+R+46))
# dimension lines
s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="1"/><text x="%d" y="%d" text-anchor="middle" font-size="11">b = 1.50 m (pivot to head)</text>'%(px-300,py-60,px,py-60,px-150,py-66))
s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="1"/><text x="%d" y="%d" text-anchor="middle" font-size="11">a = 0.50 m (pivot to cam)</text>'%(px,py-90,px+100,py-90,px+50,py-96))
s.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-dasharray="4,3"/><text x="%d" y="%d" font-size="11">head lift 0.35 m, tail travel 117 mm</text>'%(px-330,py-30,px-330,py+20,px-325,py-34))
s.append('<text x="%d" y="%d" font-size="11">cam force to lift 883 N (helve weight ignored)</text>'%(40,py+190))
s.append('<text x="%d" y="%d" font-size="11">peak shaft torque about 353 N m at 0.40 m cam radius</text>'%(40,py+206))
# timing strip
tx0,tx1,ty=40,720,545
s.append('<text x="40" y="%d" font-size="13" font-weight="bold">Timing of one blow: period 0.833 s</text>'%(ty-30))
per=0.8333; sc=(tx1-tx0)/per
segs=[(0,0.463,'#bbb','lift 0.463 s (25 deg arc)'),(0.463,0.267,'#fff','free fall 0.267 s'),(0.730,0.103,'#555','spare 0.103 s')]
for t0,dt,fill,lab in segs:
    s.append('<rect x="%.1f" y="%d" width="%.1f" height="30" fill="%s" stroke="#000"/>'%(tx0+t0*sc,ty-12,dt*sc,fill))
s.append('<text x="%.1f" y="%d" font-size="11" text-anchor="middle">lift 0.463 s (25 deg arc)</text>'%(tx0+0.2315*sc,ty+8))
s.append('<text x="%.1f" y="%d" font-size="11" text-anchor="middle">free fall 0.267 s</text>'%(tx0+0.5965*sc,ty+8))
s.append('<text x="%.1f" y="%d" font-size="11" text-anchor="middle" fill="#000">spare</text>'%(tx0+0.7815*sc,ty+34))
s.append('<text x="40" y="%d" font-size="11">At a 30 deg arc the spare time is 0.011 s: the next cam arrives as the head lands. At 35 deg it is negative.</text>'%(ty+54))
s.append('</svg>')
open(os.path.join(out,"A05-F14-trip-hammer-geometry-and-timing.svg"),"w").write("\n".join(s))
print("figures written")
