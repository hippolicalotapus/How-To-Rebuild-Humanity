#!/usr/bin/env python3
"""A03 Ch4 figures F6 (shock-index grid), F7 (wet newborn cooling bound), F8 (birth-room clock card). Monochrome SVG."""
import os
out="development/illustrations/A03"; os.makedirs(out,exist_ok=True)
HDR='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" font-family="Arial, sans-serif" font-size="13"><defs><pattern id="h1" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0,6 L6,0" stroke="#000" stroke-width="1"/></pattern><pattern id="h2" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0,0 L5,5 M0,5 L5,0" stroke="#000" stroke-width="1"/></pattern></defs><rect width="760" height="{h}" fill="#fff"/>'
# F6 shock index grid
hrs=[70,80,90,100,110,120,130,140]; sbp=[70,80,90,100,110,120,130]
s=[HDR.format(h=520),'<text x="20" y="26" font-size="17" font-weight="bold">A03 Fig 6. Shock index = pulse / systolic pressure (look up, do not calculate in a crisis)</text>']
X0,Y0,cw,ch=110,90,80,44
s.append(f'<text x="{X0}" y="62">Systolic blood pressure, mmHg (columns)</text><text x="14" y="{Y0-10}">Pulse /min</text>')
for j,b in enumerate(sbp): s.append(f'<text x="{X0+j*cw+cw/2-10}" y="{Y0-8}" font-weight="bold">{b}</text>')
for i,h in enumerate(hrs):
    y=Y0+i*ch; s.append(f'<text x="{X0-40}" y="{y+ch/2+5}" font-weight="bold">{h}</text>')
    for j,b in enumerate(sbp):
        v=h/b; x=X0+j*cw
        fill='url(#h2)' if v>=1.0 else ('url(#h1)' if v>=0.9 else 'none')
        s.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{fill}" stroke="#000"/>')
        s.append(f'<rect x="{x+16}" y="{y+12}" width="48" height="20" fill="#fff"/><text x="{x+22}" y="{y+27}">{v:.2f}</text>')
ly=Y0+len(hrs)*ch+26
s+= [f'<rect x="{X0}" y="{ly}" width="26" height="16" fill="none" stroke="#000"/><text x="{X0+34}" y="{ly+13}">below 0.90: usual range after birth</text>',
f'<rect x="{X0+280}" y="{ly}" width="26" height="16" fill="url(#h1)" stroke="#000"/><text x="{X0+314}" y="{ly+13}">0.90 to 0.99: watch every 5 minutes</text>',
f'<rect x="{X0+280}" y="{ly+24}" width="26" height="16" fill="url(#h2)" stroke="#000"/><text x="{X0+314}" y="{ly+37}">1.00 or more: act now, as for shock</text>',
f'<text x="20" y="{ly+66}" font-size="11">Thresholds from the literature are about 0.9 to 1.0 (PMC5173287 gives 0.52 to 0.89 as the normal range in the first hour). Arithmetic: review/calc/A03_ch4_birth_calc.py section 4.</text>',
f'<text x="20" y="{ly+82}" font-size="11">Not specialist-reviewed. A cuff reading can be wrong; trust the woman\'s colour, thirst and alertness as much as the number.</text></svg>']
open(f"{out}/A03-fig6-shock-index-lookup-grid.svg","w").write("\n".join(s))
# F7 cooling bound chart
L,cp=2430.0,3.5
X0,Y0,W,H=80,70,600,320
s=[HDR.format(h=510),'<text x="20" y="26" font-size="17" font-weight="bold">A03 Fig 7. Upper-bound cooling of a wet newborn (evaporation only)</text>']
def px(g): return X0+g/60*W
def py(t): return Y0+H-t/16*H
s.append(f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" fill="none" stroke="#000"/>')
for t in (0,2,4,6,8,10,12,14,16): s.append(f'<line x1="{X0}" y1="{py(t):.1f}" x2="{X0+W}" y2="{py(t):.1f}" stroke="#999" stroke-dasharray="3 3"/><text x="{X0-26}" y="{py(t)+4:.1f}">{t}</text>')
for g in range(0,61,10): s.append(f'<line x1="{px(g):.1f}" y1="{Y0+H}" x2="{px(g):.1f}" y2="{Y0+H+6}" stroke="#000"/><text x="{px(g)-8:.1f}" y="{Y0+H+22}">{g}</text>')
for mass,dash,name in ((2.5,'2 4','2.5 kg'),(3.5,'','3.5 kg'),(4.5,'8 4','4.5 kg')):
    pts=" ".join(f"{px(g):.1f},{py(g/1000*L/(mass*cp)):.1f}" for g in range(0,61,2))
    s.append(f'<polyline fill="none" stroke="#000" stroke-width="2.5" stroke-dasharray="{dash}" points="{pts}"/>')
s+= [f'<text x="{X0+W/2-110}" y="{Y0+H+46}">Water left to evaporate on skin and hair, grams</text>',
'<text x="14" y="62">Fall in body temperature, deg C</text>',
f'<line x1="{X0+20}" y1="{Y0+16}" x2="{X0+70}" y2="{Y0+16}" stroke="#000" stroke-width="2.5" stroke-dasharray="2 4"/><text x="{X0+78}" y="{Y0+20}">2.5 kg baby</text>',
f'<line x1="{X0+20}" y1="{Y0+36}" x2="{X0+70}" y2="{Y0+36}" stroke="#000" stroke-width="2.5"/><text x="{X0+78}" y="{Y0+40}">3.5 kg baby</text>',
f'<line x1="{X0+20}" y1="{Y0+56}" x2="{X0+70}" y2="{Y0+56}" stroke="#000" stroke-width="2.5" stroke-dasharray="8 4"/><text x="{X0+78}" y="{Y0+60}">4.5 kg baby</text>',
'<text x="20" y="466" font-size="11">Formula: fall = water g /1000 x 2430 kJ/kg / (mass kg x 3.5 kJ/kg/K). Assumed: latent heat 2430 kJ/kg; body heat capacity 3.5 kJ/kg/K;</text>',
'<text x="20" y="480" font-size="11">a film of 10 to 50 g is an illustrative assumption, not measured. All heat taken from the baby: an upper bound; real cooling is slower.</text>',
'<text x="20" y="494" font-size="11">Lesson: dry fast, hat, skin to skin. Not specialist-reviewed.</text></svg>']
open(f"{out}/A03-fig7-wet-newborn-cooling-bound.svg","w").write("\n".join(s))
# F8 birth-room clock card
rows=[("Waters broke at","__:__","18 h later = ____ : act on infection plan"),
("Active labour began (every 5 min, 45-60 s)","__:__","24 h later = ____ : escalate"),
("Pushing began","__:__","2 h = ____ later baby; 3 h = ____ first baby"),
("Baby born","__:__","Dry, hat, skin to skin; cord at 1-3 min = ____"),
("Placenta expected by","__:__","30 min = ____ ; 60 min = ____ : treat as in text"),
("Womb check, every 15 min to 2 h","","____ ____ ____ ____ ____ ____ ____ ____"),
("Hourly checks 2 to 6 h","","____ ____ ____ ____"),
("Baby: temperature, breathing, feed","","at 1 h ____  2 h ____  6 h ____")]
s=[HDR.format(h=480),'<text x="20" y="26" font-size="17" font-weight="bold">A03 Fig 8. Birth-room clock card (copy by hand; fill in with a pencil)</text>',
'<text x="20" y="48">Date ______  Mother ____________  Attendant ____________  Recorder ____________</text>']
y=70
for a,b,c in rows:
    s.append(f'<rect x="20" y="{y}" width="720" height="40" fill="none" stroke="#000"/><text x="28" y="{y+25}" font-weight="bold">{a}</text><text x="300" y="{y+25}">{b}</text><text x="370" y="{y+25}">{c}</text>')
    y+=44
s.append(f'<text x="20" y="{y+16}" font-size="11">Thresholds come from Vol 3 Ch 4 s3 and s6. Clock arithmetic: review/calc/A03_ch4_birth_calc.py section 11.</text><text x="20" y="{y+30}" font-size="11">Not specialist-reviewed; not a replacement for training.</text></svg>')
open(f"{out}/A03-fig8-birth-room-clock-card.svg","w").write("\n".join(s))
