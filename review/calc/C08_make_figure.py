#!/usr/bin/env python3
"""Draws C08-F01 (monochrome SVG) from the C08_heat_house_calc.py model. Run from review/calc."""
import importlib.util, os, math, io, contextlib
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("calc",os.path.join(here,"C08_heat_house_calc.py"))
m=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
X0,X1,Y0,Y1=70,640,380,40     # plot box px; x 0..24 h, y 20..50 C
def px(h): return X0+(X1-X0)*h/24
def py(T): return Y0+(Y1-Y0)*(T-20)/30
dash={"A":"","B":"8 4","C":"2 3","D":"12 3 2 3","E":"4 4"}
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 520" font-family="sans-serif" font-size="12">',
'<title>C08-F01 Indoor temperature on day 4 of a hot spell, five strategies</title>',
'<rect width="860" height="520" fill="white"/>',
'<text x="430" y="22" text-anchor="middle" font-size="15" font-weight="bold">C08-F01  Day 4 of a hot spell: indoor temperature, lumped-room model (ILLUSTRATIVE)</text>']
for T in range(20,51,5):
    o.append(f'<line x1="{X0}" y1="{py(T)}" x2="{X1}" y2="{py(T)}" stroke="#bbb"/><text x="{X0-8}" y="{py(T)+4}" text-anchor="end">{T}</text>')
for h in range(0,25,4):
    o.append(f'<line x1="{px(h)}" y1="{Y0}" x2="{px(h)}" y2="{Y1}" stroke="#ddd"/><text x="{px(h)}" y="{Y0+16}" text-anchor="middle">{h:02d}</text>')
for T,l in ((26,"26 C (Health Canada, 60+)"),(31,"31 C (critical)")):
    o.append(f'<line x1="{X0}" y1="{py(T)}" x2="{X1}" y2="{py(T)}" stroke="black" stroke-width="2" stroke-dasharray="1 5"/><text x="{X1+4}" y="{py(T)+4}" font-size="10">{l}</text>')
o.append(f'<rect x="{X0}" y="{Y1}" width="{X1-X0}" height="{Y0-Y1}" fill="none" stroke="black"/>')
o.append(f'<text x="{(X0+X1)/2}" y="{Y0+36}" text-anchor="middle">Hour of day (day 4, local solar time)</text>')
o.append(f'<text transform="translate(20,{(Y0+Y1)/2}) rotate(-90)" text-anchor="middle">Air temperature, degrees C</text>')
def line(pts,w,d):
    p=" ".join(f"{px(h):.1f},{py(T):.1f}" for h,T in pts)
    return f'<polyline points="{p}" fill="none" stroke="black" stroke-width="{w}" stroke-dasharray="{d}"/>'
out=[(h/60,20+10+0) for h in ()]
r=m.sim("A")[72*60:96*60:15]
o.append(line([((x[0]-72),x[1]) for x in r],4,"")+'<!-- outdoor, thick solid -->')
for s in "ABCDE":
    r=m.sim(s)[72*60:96*60:15]
    o.append(line([((x[0]-72),x[2]) for x in r],1.8,dash[s]))
lx,ly=70,430
items=[("Outdoor air (20 to 40 C, peak 16:00)",4,""),("A closed, no shade",1.8,dash["A"]),("B closed, shaded",1.8,dash["B"]),
("C shaded + open only when outside is cooler",1.8,dash["C"]),("D open all day and night, no shade",1.8,dash["D"]),("E unshaded + open only when cooler",1.8,dash["E"])]
for i,(t,w,d) in enumerate(items):
    x=lx+(i%2)*330; y=ly+(i//2)*20
    o.append(f'<line x1="{x}" y1="{y}" x2="{x+40}" y2="{y}" stroke="black" stroke-width="{w}" stroke-dasharray="{d}"/><text x="{x+48}" y="{y+4}">{t}</text>')
o.append('<text x="70" y="505" font-size="9">Not to scale of any real house. Inputs ASSUMED (chapter section 4); compare ranking of strategies, not absolute values. Source: review/calc/C08_heat_house_calc.py, W6.</text>')
o.append('</svg>')
dest=os.path.join(here,"..","..","development","illustrations","C08","C08-F01-indoor-temperature-five-strategies.svg")
open(dest,"w").write("\n".join(o)); print("wrote",os.path.normpath(dest))
