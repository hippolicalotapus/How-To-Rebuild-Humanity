#!/usr/bin/env python3
"""Figures A03-fig14..16 for the Ch4 supplement B. Monochrome SVG, text kept as text."""
import os
out="development/illustrations/A03"; os.makedirs(out,exist_ok=True)
W,H=860,540
def head(t): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif" font-size="13"><rect width="{W}" height="{H}" fill="#fff"/><text x="20" y="26" font-size="16" font-weight="bold">{t}</text>'
def box(x,y,w,h,lines,bold_first=True,dash=""):
    s=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#000" stroke-width="1.5" {"stroke-dasharray=%s"%chr(34)+dash+chr(34) if dash else ""}/>'
    for i,l in enumerate(lines):
        s+=f'<text x="{x+8}" y="{y+18+i*16}" {"font-weight=%sbold%s"%(chr(34),chr(34)) if (i==0 and bold_first) else ""}>{l}</text>'
    return s
# ---- Fig 14 magnesium card
s=head("A03 Fig 14. Magnesium sulfate 50% (500 mg/mL): dose card and check-before-each-dose")
s+=box(20,44,400,132,["LOAD (once) - read the label first","IV: 4 g = 8 mL of 50% + 12 mL sterile water","  = 20 mL of 20% (200 mg/mL); give over 5-10 min","  (rate 2-4 mL/min; slower is safer)","IM: 10 g = 20 mL of 50%: 10 mL (5 g) in EACH buttock","  each with 1 mL of 2% lidocaine in the same syringe","IV and IM loads are given together"])
s+=box(440,44,400,132,["MAINTAIN every 4 h","5 g = 10 mL of 50% IM, alternate buttocks","Continue 24 h after birth or last fit","(Clock card below: tick each dose)","If fit again after 15 min: 2 g IV = 10 mL of 20%","  over 5 min (one rescue at a time)"])
s+=box(20,188,820,92,["CHECK BEFORE EVERY MAINTENANCE DOSE - all three, written down","1. Breathing: at least 16 per minute (8 or more in 30 s)","2. Knee-jerk (patellar reflex) present on both sides","3. Urine: 120 mL or more in the last 4 h (WHO-type floor is 100 mL); catheter bag or measuring jug","ANY fails: WITHHOLD the dose, recheck in 30 min, call the most skilled person"])
s+=box(20,292,400,102,["TOXICITY: FIRST STOP, THEN ANTIDOTE","Signs: reflex lost, slow or shallow breathing, drowsy","Stop magnesium. Support breathing (rescue breaths)","Antidote: calcium gluconate 10%, 10 mL (1 g) IV slowly","  over 10 min (1 mL/min). Keep it OUT of the Mg box."])
s+=box(440,292,400,102,["WHAT THIS CARD IS NOT","It is not specialist-reviewed or tested.","Strengths vary: 20% and 50% vials exist; read mg/mL.","50% = 500 mg/mL = 5 g per 10 mL; 20% = 200 mg/mL.","Other strength: mL = g x 1000 / (mg/mL)."])
s+=f'<text x="20" y="422" font-weight="bold">Dose clock (24 h after birth; 0 = load given)</text>'
for i in range(0,13):
    x=40+i*64
    s+=f'<circle cx="{x}" cy="452" r="14" fill="none" stroke="#000" stroke-width="1.5"/><text x="{x}" y="457" text-anchor="middle" font-size="11">{"L" if i==0 else "+%dh"%(i*4)}</text>'
s+=f'<text x="20" y="492" font-size="12">Planning stock per woman (12 h load-to-birth): 59 g = 12 ampoules of 5 g/10 mL; plan 14.</text><text x="20" y="510" font-size="12">Calc: review/calc/A03_ch4b_eclampsia_labour_calc.py. Not specialist-reviewed.</text></svg>'
open(f"{out}/A03-fig14-magnesium-dose-card.svg","w").write(s)
# ---- Fig 15 labour chart
x0,y0,x1,y1=70,60,820,400
hmax=12
sx=lambda h:x0+h/hmax*(x1-x0)
sy=lambda c:y1-(c-3)/(10-3)*(y1-y0)
s=head("A03 Fig 15. Labour chart: dilation against hours since first plotted at 4 cm (alert and action lines)")
s+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000"/>'
for c in range(4,11):
    s+=f'<line x1="{x0}" y1="{sy(c)}" x2="{x1}" y2="{sy(c)}" stroke="#999" stroke-width="0.5"/><text x="{x0-8}" y="{sy(c)+4}" text-anchor="end">{c}</text>'
for h in range(0,13):
    s+=f'<line x1="{sx(h)}" y1="{y0}" x2="{sx(h)}" y2="{y1}" stroke="#999" stroke-width="0.5"/><text x="{sx(h)}" y="{y1+16}" text-anchor="middle">{h}</text>'
s+=f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">hours since first plotted at 4 cm</text><text x="18" y="{(y0+y1)/2}" transform="rotate(-90 18 {(y0+y1)/2})" text-anchor="middle">cervix open (cm)</text>'
alert=[(h,min(10,4+h)) for h in range(0,13)]
act=[(h,min(10,4+max(0,h-4))) for h in range(0,13)]
pts=lambda L:" ".join(f"{sx(h):.1f},{sy(c):.1f}" for h,c in L)
s+=f'<polyline points="{pts(alert)}" fill="none" stroke="#000" stroke-width="2.5"/><polyline points="{pts(act)}" fill="none" stroke="#000" stroke-width="2.5" stroke-dasharray="8 5"/>'
s+=f'<text x="{sx(0.3)}" y="{sy(8.8)}">solid: ALERT line (1 cm per hour)</text><text x="{sx(0.3)}" y="{sy(5.3)}">dashed: ACTION line (4 h later)</text>'
s+=f'<text x="{sx(7.0)}" y="{sy(4.5)}" font-size="12">A point on or right of the dashed line = act now.</text>'
s+=f'<text x="20" y="{y1+62}" font-size="12">Behind the alert line: tell the group, ready transport, fluids, empty bladder. On the action line: leave, or commit to staying.</text>'
s+=f'<text x="20" y="{y1+80}" font-size="12">Pushing over 3 h (first baby) or 2 h (later) with no descent: obstructed (Original s6.2). 4 cm / 1 cm per h: older convention.</text>'
s+='</svg>'
open(f"{out}/A03-fig15-labour-alert-action-chart.svg","w").write(s)
# ---- Fig 16 transfer
x0,y0,x1,y1=70,60,820,400
dmax=50; tmax=18
sx=lambda d:x0+d/dmax*(x1-x0); sy=lambda t:y1-t/tmax*(y1-y0)
s=head("A03 Fig 16. Travel time against distance: when must a mother leave?")
s+=f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000"/>'
for t in range(0,19,2):
    s+=f'<line x1="{x0}" y1="{sy(t)}" x2="{x1}" y2="{sy(t)}" stroke="#999" stroke-width="0.5"/><text x="{x0-8}" y="{sy(t)+4}" text-anchor="end">{t}</text>'
for d in range(0,51,10):
    s+=f'<line x1="{sx(d)}" y1="{y0}" x2="{sx(d)}" y2="{y1}" stroke="#999" stroke-width="0.5"/><text x="{sx(d)}" y="{y1+16}" text-anchor="middle">{d}</text>'
s+=f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">distance to skilled help (km)</text><text x="18" y="{(y0+y1)/2}" transform="rotate(-90 18 {(y0+y1)/2})" text-anchor="middle">travel time (h)</text>'
for v,dash,lab in ((3,"","litter 3 km/h"),(5,"10 4","cart 5 km/h"),(10,"3 3","bike or horse 10 km/h"),(30,"1 4","road vehicle 30 km/h")):
    p=f"{sx(0):.1f},{sy(0):.1f} {sx(dmax):.1f},{sy(min(tmax,dmax/v)):.1f}"
    s+=f'<polyline points="{p}" fill="none" stroke="#000" stroke-width="2" stroke-dasharray="{dash}"/>'
s+=f'<text x="{sx(36)}" y="{sy(16.0)}" font-size="12">solid = 3 km/h</text><text x="{sx(36)}" y="{sy(8.6)}" font-size="12">dashed = 5 km/h</text><text x="{sx(40)}" y="{sy(5.9)}" font-size="12">short dash = 10 km/h</text><text x="{sx(40)}" y="{sy(2.5)}" font-size="12">dotted = 30 km/h</text>'
s+=f'<line x1="{x0}" y1="{sy(4)}" x2="{x1}" y2="{sy(4)}" stroke="#000" stroke-width="2"/><text x="{x0+8}" y="{sy(17.2)}" font-weight="bold">Horizontal line = 4 h (alert-to-action gap).</text><text x="{x0+8}" y="{sy(16.2)}" font-size="12">Travel time above it: set off at the alert line.</text>'
s+=f'<text x="20" y="{y1+62}" font-size="12">Speeds are ASSUMED planning figures. 20 km: litter 6.7 h, cart 4.0 h, bike or horse 2.0 h.</text>'
s+='</svg>'
open(f"{out}/A03-fig16-transfer-time-vs-distance.svg","w").write(s)
print("ok")
