#!/usr/bin/env python3
"""Figures for A03 Ch5 supplement. Monochrome SVG."""
import os
out="development/illustrations/A03"
W,H=760,500
def head(t):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif" font-size="13"><rect width="{W}" height="{H}" fill="#fff"/><text x="20" y="26" font-size="16" font-weight="bold">{t}</text>'
# Fig 12: lidocaine 2% cartridges vs body weight
x0,y0,x1,y1=80,60,720,400
kmax,cmax=100,20
sx=lambda k:x0+(k-10)/(kmax-10)*(x1-x0)
sy=lambda c:y1-c/cmax*(y1-y0)
s=head("A03 Fig 12. Lidocaine ceiling: 2% cartridges (1.8 mL = 36 mg) by body weight")
s+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000"/>'
for c in range(0,21,2):
    s+=f'<line x1="{x0}" y1="{sy(c)}" x2="{x1}" y2="{sy(c)}" stroke="#999" stroke-width="0.5"/><text x="{x0-8}" y="{sy(c)+4}" text-anchor="end">{c}</text>'
for k in range(10,101,10):
    s+=f'<line x1="{sx(k)}" y1="{y0}" x2="{sx(k)}" y2="{y1}" stroke="#999" stroke-width="0.5"/><text x="{sx(k)}" y="{y1+16}" text-anchor="middle">{k}</text>'
def line(mgkg,dash,label,ly):
    pts=" ".join(f"{sx(k):.1f},{sy(mgkg*k/36):.1f}" for k in (10,100))
    return f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/><text x="{x0+12}" y="{ly}">{label}</text>'
s+=line(4.5,"",  "solid: with no epinephrine, 4.5 mg/kg (adult ceiling)",y0+20)
s+=line(7.0,"8 4","dashed: with epinephrine, 7 mg/kg (adult ceiling)",y0+38)
s+=line(4.0,"2 3","dotted: child limit 4 mg/kg",y0+56)
for k,lab in ((15,"15 kg child: 1.7"),(70,"70 kg: 8.8 plain / 13.6 epi")):
    s+=f'<circle cx="{sx(k)}" cy="{sy(4*k/36 if k==15 else 4.5*k/36)}" r="4" fill="#000"/>'
s+=f'<text x="{sx(15)+8}" y="{sy(4*15/36)+24}">15 kg child: 1.7 cartridges</text><text x="{sx(70)-190}" y="{sy(4.5*70/36)-24}">70 kg plain: 8.8 cartridges</text>'
s+=f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">Body weight (kg)</text><text transform="rotate(-90 28 230)" x="28" y="230" text-anchor="middle">Cartridges of 2% lidocaine, ALL sites added together</text>'
s+='<text x="20" y="450" font-size="11">Formula: cartridges = mg/kg x kg / 36. Add every injection to one slip; stop at the line. Figures are the Original Vol 3 Ch 5 s5.2 ceilings, arithmetic only.</text><text x="20" y="466" font-size="11">Not specialist-reviewed. Check the product label. Source: review/calc/A03_ch5_dental_chronic_calc.py section 1.</text></svg>'
open(f"{out}/A03-fig12-lidocaine-cartridge-ceiling.svg","w").write(s)
# Fig 13: insulin days per vial vs daily dose
x0,y0,x1,y1=80,60,720,400
dmax,tmax=60,100
sx=lambda d:x0+(d-5)/(dmax-5)*(x1-x0)
sy=lambda t:y1-t/tmax*(y1-y0)
s=head("A03 Fig 13. Days a 10 mL vial (1,000 units) lasts, by total daily dose")
s+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000"/>'
for t in range(0,101,20):
    s+=f'<line x1="{x0}" y1="{sy(t)}" x2="{x1}" y2="{sy(t)}" stroke="#999" stroke-width="0.5"/><text x="{x0-8}" y="{sy(t)+4}" text-anchor="end">{t}</text>'
for d in range(10,61,10):
    s+=f'<line x1="{sx(d)}" y1="{y0}" x2="{sx(d)}" y2="{y1}" stroke="#999" stroke-width="0.5"/><text x="{sx(d)}" y="{y1+16}" text-anchor="middle">{d}</text>'
pts=" ".join(f"{sx(d):.1f},{sy(min(1000/d,tmax)):.1f}" for d in [10+i*0.5 for i in range(0,101)])
s+=f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2"/>'
s+=f'<line x1="{x0}" y1="{sy(28)}" x2="{x1}" y2="{sy(28)}" stroke="#000" stroke-width="1.5" stroke-dasharray="8 4"/><text x="{x0+10}" y="{sy(28)-6}">28 days: maker\'s in-use discard time</text>'
s+=f'<line x1="{sx(35.7)}" y1="{y0}" x2="{sx(35.7)}" y2="{y1}" stroke="#000" stroke-dasharray="2 3"/><text x="{sx(35.7)+6}" y="{y0+16}">35.7 units/day uses a vial in 28 days</text>'
for d in (20,30,40):
    s+=f'<circle cx="{sx(d)}" cy="{sy(1000/d)}" r="4" fill="#000"/><text x="{sx(d)+8}" y="{sy(1000/d)+(20 if d==40 else -8)}">{d}: {1000/d:.0f} d</text>'
s+=f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">Total units per day (all injections)</text><text transform="rotate(-90 28 230)" x="28" y="230" text-anchor="middle">Days per vial</text>'
s+='<text x="20" y="450" font-size="11">Formula: days = 1,000 units / units per day (U-100 = 100 units per mL). Below 35.7 units/day a vial outlasts the 28-day label limit;</text><text x="20" y="466" font-size="11">the Original says potency often lasts longer in a cool place (UNCERTAIN, unverified). Not specialist-reviewed. Calc: section 7.</text></svg>'
open(f"{out}/A03-fig13-insulin-vial-days-per-dose.svg","w").write(s)
