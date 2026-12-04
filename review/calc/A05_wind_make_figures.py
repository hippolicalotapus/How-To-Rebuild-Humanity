#!/usr/bin/env python3
"""Makes A05-F11 and A05-F12 (monochrome SVG). Imports the model from A05_wind_calc.py output by re-running its functions."""
import math, io, contextlib, importlib.util, os
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("w",os.path.join(here,"A05_wind_calc.py"))
m=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
out=os.path.join(here,"..","..","development","illustrations","A05")
# F11 volume vs mean wind
W,H=760,520; x0,x1,y0,y1=90,720,430,80
means=[3.0+0.25*i for i in range(0,13)]
def X(v): return x0+(v-3.0)/3.0*(x1-x0)
def Y(q): return y0-(q/40.0)*(y0-y1)
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12"><rect width="%d" height="%d" fill="#fff"/>'%(W,H,W,H)]
s.append('<text x="90" y="26" font-size="15" font-weight="bold">A05-F11  Water pumped per day vs mean wind speed (25 m lift)</text>')
s.append('<text x="90" y="44">Model: Cp 0.17, 20 W friction, output held above 8 m/s, Rayleigh winds, pump 60 %, air 0 C.</text><text x="90" y="60">Assumed, not measured. Script A05_wind_calc.py</text>')
for q in range(0,41,10):
    s.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="#bbb" stroke-width="0.6"/><text x="84" y="%.1f" text-anchor="end">%d</text>'%(x0,x1,Y(q),Y(q),Y(q)+4,q))
for v in (3,3.5,4,4.5,5,5.5,6):
    s.append('<text x="%.1f" y="%d" text-anchor="middle">%.1f</text>'%(X(v),y0+18,v))
s.append('<text x="405" y="%d" text-anchor="middle">Long-term mean wind speed at hub height (m/s)</text>'%(y0+38))
s.append('<text transform="translate(30,260) rotate(-90)" text-anchor="middle">Water pumped, m3 per day</text>')
# original band 2-6 m3/day
s.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="none" stroke="#000" stroke-dasharray="3,3"/><text x="%d" y="%.1f" font-size="11">original estimate 2-6 m3/day</text>'%(x0,Y(6),x1-x0,Y(6)-Y(2),x0+330,Y(2)+16))
styles=[(1.8,'#000','','1.8 m rotor'),(2.4,'#000','6,4','2.4 m rotor'),(3.0,'#555','','3.0 m rotor')]
for D,col,dash,lab in styles:
    pts=" ".join("%.1f,%.1f"%(X(v),Y(m.daily_volume(D,25,v)[0])) for v in means)
    s.append('<polyline fill="none" stroke="%s" stroke-width="2" %s points="%s"/>'%(col,('stroke-dasharray="%s"'%dash) if dash else '',pts))
    vv=m.daily_volume(D,25,6.0)[0]
    s.append('<text x="%.1f" y="%.1f" font-size="11" text-anchor="end">%s</text>'%(X(6.0)-4,Y(vv)-6,lab))
s.append('</svg>')
open(os.path.join(out,"A05-F11-water-pumped-vs-mean-wind.svg"),"w").write("\n".join(s))
# F12 tower and deadman: moment vs wind speed, furled and unfurled
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 520" font-family="sans-serif" font-size="12"><rect width="760" height="520" fill="#fff"/>']
s.append('<text x="90" y="26" font-size="15" font-weight="bold">A05-F12  Overturning moment at the base of a 10 m tower, 2.4 m rotor</text>')
s.append('<text x="90" y="44">Rotor facing wind (solid) vs properly furled (dashed), air -30 C. Ct 0.9 assumed;</text><text x="90" y="60">furled projected area 10 % assumed. Script A05_wind_calc.py</text>')
rho=m.rho(-30); A=m.A
def Mu(v): return 0.5*rho*A*v*v*0.9*10
def Mf(v): return (0.5*rho*A*0.10*v*v*0.9+0.5*rho*(A/6)*v*v*1.2*0.3)*10
def X2(v): return 90+v/45*630
def Y2(q): return 430-q/50000*350
for q in range(0,50001,10000):
    s.append('<line x1="90" x2="720" y1="%.1f" y2="%.1f" stroke="#bbb" stroke-width="0.6"/><text x="84" y="%.1f" text-anchor="end">%d</text>'%(Y2(q),Y2(q),Y2(q)+4,q//1000))
for v in range(0,46,5):
    s.append('<text x="%.1f" y="448" text-anchor="middle">%d</text>'%(X2(v),v))
s.append('<text x="405" y="470" text-anchor="middle">Wind speed (m/s)</text><text transform="translate(30,260) rotate(-90)" text-anchor="middle">Moment, kN m</text>')
vs=range(0,46)
s.append('<polyline fill="none" stroke="#000" stroke-width="2" points="%s"/>'%" ".join("%.1f,%.1f"%(X2(v),Y2(Mu(v))) for v in vs))
s.append('<polyline fill="none" stroke="#000" stroke-width="2" stroke-dasharray="6,4" points="%s"/>'%" ".join("%.1f,%.1f"%(X2(v),Y2(Mf(v))) for v in vs))
s.append('<text x="%.1f" y="%.1f" font-size="11" text-anchor="end">rotor facing wind</text><text x="%.1f" y="%.1f" font-size="11" text-anchor="end">furled</text></svg>'%(X2(30)-6,Y2(Mu(30))-6,X2(40)-6,Y2(Mf(40))-8))
open(os.path.join(out,"A05-F12-tower-moment-furled-vs-facing.svg"),"w").write("\n".join(s))
print("figures written")
