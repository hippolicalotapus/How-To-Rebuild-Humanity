#!/usr/bin/env python3
"""Make A03 Ch1 sick-room figures (monochrome SVG). Values from the same formulas as A03_ch1_sickroom_calc.py."""
import math, os
out = "development/illustrations/A03"; os.makedirs(out, exist_ok=True)
HDR = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 %d" font-family="Arial, sans-serif" font-size="13"><rect width="760" height="%d" fill="#fff"/>'

# Fig 9: air remaining vs minutes for ACH 0.5,1,3,6,12,18
H=495; s=HDR%(H,H)
s+='<text x="20" y="26" font-size="17" font-weight="bold">A03 Fig 9. Share of room air still carrying the old air after airing (30 m3 room)</text>'
x0,y0,w,h=70,60,450,320
s+=f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="#000"/>'
for t in range(0,121,20):
    x=x0+w*t/120; s+=f'<line x1="{x}" y1="{y0+h}" x2="{x}" y2="{y0+h+5}" stroke="#000"/><text x="{x-8}" y="{y0+h+20}">{t}</text>'
s+=f'<text x="{x0+w/2-60}" y="{y0+h+40}">minutes after window opened</text>'
# y log scale 1 to 0.001
for k,v in enumerate((1,0.1,0.01,0.001)):
    y=y0+h*k/3; s+=f'<line x1="{x0-5}" y1="{y}" x2="{x0}" y2="{y}" stroke="#000"/><line x1="{x0}" y1="{y}" x2="{x0+w}" y2="{y}" stroke="#000" stroke-dasharray="2 4"/><text x="{x0-52}" y="{y+4}">{v*100:g} %</text>'
styles={0.5:"",1:"8 3",3:"4 3",6:"2 2",12:"10 3 2 3",18:"1 3"}
yy=80
for ach,d in styles.items():
    pts=[]
    for i in range(0,121):
        f=math.exp(-ach*i/60); f=max(f,0.001)
        pts.append(f"{x0+w*i/120:.1f},{y0+h*(-math.log10(f))/3:.1f}")
    s+=f'<polyline points="{" ".join(pts)}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{d}"/>'
    s+=f'<line x1="{x0+w+30}" y1="{yy}" x2="{x0+w+70}" y2="{yy}" stroke="#000" stroke-width="2" stroke-dasharray="{d}"/><text x="{x0+w+75}" y="{yy+4}">{ach:g} air changes/h</text>'
    yy+=18
s+='<text x="20" y="460" font-size="11">Curve: fraction left = exp(-ACH x t). Source: review/calc/A03_ch1_sickroom_calc.py section 2.</text>'
s+='<text x="20" y="476" font-size="11">12 ACH = WHO airborne-precaution figure (excerpt-level). Well-mixed room only. Not specialist-reviewed; not measured in a real room.</text></svg>'
open(f"{out}/A03-fig9-airing-clearance-curves.svg","w").write(s)

# Fig 10: outbreak final size and threshold vs R0
def final(R):
    z=0.9
    for _ in range(3000): z=1-math.exp(-R*z)
    return z
H=495; s=HDR%(H,H)
s+='<text x="20" y="26" font-size="17" font-weight="bold">A03 Fig 10. Group infected vs spread to stop, by R0</text>'
x0,y0,w,h=70,60,640,320
s+=f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none" stroke="#000"/>'
for R in range(1,13,1):
    x=x0+w*(R-1)/11; s+=f'<line x1="{x}" y1="{y0+h}" x2="{x}" y2="{y0+h+5}" stroke="#000"/><text x="{x-5}" y="{y0+h+20}">{R}</text>'
s+=f'<text x="{x0+w/2-80}" y="{y0+h+40}">R0 (people each case infects, no control)</text>'
for k in range(0,11,2):
    y=y0+h*(1-k/10); s+=f'<line x1="{x0-5}" y1="{y}" x2="{x0}" y2="{y}" stroke="#000"/><line x1="{x0}" y1="{y}" x2="{x0+w}" y2="{y}" stroke="#000" stroke-dasharray="2 4"/><text x="{x0-42}" y="{y+4}">{k*10} %</text>'
p1=[];p2=[]
for i in range(0,221):
    R=1.01+ (11-0.01)*i/220
    x=x0+w*(R-1)/11
    p1.append(f"{x:.1f},{y0+h*(1-final(R)):.1f}"); p2.append(f"{x:.1f},{y0+h*(1-(1-1/R)):.1f}")
s+=f'<polyline points="{" ".join(p1)}" fill="none" stroke="#000" stroke-width="2.5"/><polyline points="{" ".join(p2)}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/>'
s+=f'<line x1="{x0+330}" y1="{y0+210}" x2="{x0+370}" y2="{y0+210}" stroke="#000" stroke-width="2.5"/><text x="{x0+376}" y="{y0+214}">Share of group infected (solid)</text>'
s+=f'<line x1="{x0+330}" y1="{y0+235}" x2="{x0+370}" y2="{y0+235}" stroke="#000" stroke-width="2" stroke-dasharray="6 4"/><text x="{x0+376}" y="{y0+239}">Spread to stop, or share immune (dashed)</text>'
s+='<text x="20" y="460" font-size="11">Solid: z = 1 - exp(-R0 z). Dashed: 1 - 1/R0. Source: review/calc/A03_ch1_sickroom_calc.py section 6. Well-mixed, no prior immunity.</text>'
s+='<text x="20" y="476" font-size="11">A model for planning, not a forecast. Not specialist-reviewed.</text></svg>'
open(f"{out}/A03-fig10-outbreak-final-size-and-threshold.svg","w").write(s)

# Fig 11: sick-room plan with door station and don/doff order
H=500; s=HDR%(H,H)
s+='<text x="20" y="26" font-size="17" font-weight="bold">A03 Fig 11. Sick-room layout (3 m x 4 m, 30 m3) and dress order</text>'
s+='<rect x="30" y="50" width="400" height="300" fill="none" stroke="#000" stroke-width="3"/>'
s+='<rect x="30" y="300" width="60" height="70" fill="url(#hh)" stroke="#000"/>'
s=s.replace('<rect width="760"','<defs><pattern id="hh" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0,6 L6,0" stroke="#000"/></pattern></defs><rect width="760"',1)
s+='<text x="36" y="392">door opens outward</text><text x="40" y="318" font-size="11">DOOR</text>'
s+='<rect x="190" y="90" width="200" height="90" fill="none" stroke="#000"/><text x="225" y="140">bed 2.0 x 0.9 m</text>'
s+='<rect x="30" y="50" width="12" height="90" fill="none" stroke="#000"/><text x="48" y="100" font-size="11">WINDOW (open 10 min, several times a day; ~0.5 m2)</text>'
s+='<rect x="340" y="260" width="80" height="60" fill="none" stroke="#000"/><text x="346" y="295" font-size="11">commode bucket</text>'
s+='<text x="40" y="415" font-size="11">Door station, hall side: jug, basin, soap, hook, 0.05% dip, masks, gloves (scale: 100 px = 1 m)</text>'
s+='<line x1="60" y1="300" x2="60" y2="225" stroke="#000" stroke-dasharray="5 4"/><text x="64" y="262" font-size="11">stay clear zone, carer path</text>'
s+='<text x="460" y="70" font-weight="bold">ON (order matters)</text><text x="460" y="92">1 Wash hands</text><text x="460" y="110">2 Apron or coat</text><text x="460" y="128">3 Mask</text><text x="460" y="146">4 Eye cover</text><text x="460" y="164">5 Gloves</text>'
s+='<text x="460" y="204" font-weight="bold">OFF (at the door)</text><text x="460" y="226">1 Gloves, peeled inside out</text><text x="460" y="244">2 Wash or rub hands</text><text x="460" y="262">3 Eye cover</text><text x="460" y="280">4 Apron by the ties</text><text x="460" y="298">5 Mask by the ties</text><text x="460" y="316">6 Wash hands again</text>'
s+='<text x="460" y="356" font-size="11">Order from original Vol 3 Ch 1 s9.1.</text>'
s+='<text x="20" y="445" font-size="11">Dimensions are a teaching size, not a standard. Volume 3 x 4 x 2.5 = 30 m3 (review/calc/A03_ch1_sickroom_calc.py section 1).</text>'
s+='<text x="20" y="461" font-size="11">Not specialist-reviewed; layout not tried in a real room.</text></svg>'
open(f"{out}/A03-fig11-sickroom-plan-and-dress-order.svg","w").write(s)
