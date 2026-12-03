"""Makes plates A02-P09 and A02-P10 from the same functions as a02_preservation_checks.py (imported by exec of its model part). Run: python3 -I review/calc/a02_preservation_make_figures.py"""
import math, re, os
src = open('review/calc/a02_preservation_checks.py').read()
model = src.split('print("== P1')[0]
ns = {}
exec(model, ns)
aw = ns['aw']
TS = '20261203T221104Z'
out = 'development/illustrations/A02'
os.makedirs(out, exist_ok=True)
W,H = 720,480
def head(title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="13">\n'
            f'<title>{title}</title><desc>{desc}</desc>\n<rect width="{W}" height="{H}" fill="#fff"/>\n')
# ---- P09 aw vs brine-phase salt
x0,x1,y0,y1 = 80,680,60,400
S_max=0.27; aw_lo,aw_hi=0.74,1.0
X=lambda S: x0+(S/S_max)*(x1-x0)
Y=lambda a: y1-(a-aw_lo)/(aw_hi-aw_lo)*(y1-y0)
s = head('A02-P09 Water activity of salt brine vs brine-phase salt','Curve of water activity against percent salt in the water phase, with the 0.94 botulinum and 0.85 control lines. Model plus ASSUMED osmotic coefficients.')
s += f'<text x="{W/2}" y="28" text-anchor="middle" font-size="16" font-weight="bold">A02-P09  Water activity of salt water vs salt in the water phase</text>\n'
s += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000"/>\n'
for S in range(0,28,3):
    s += f'<line x1="{X(S/100)}" y1="{y1}" x2="{X(S/100)}" y2="{y1+5}" stroke="#000"/><text x="{X(S/100)}" y="{y1+20}" text-anchor="middle">{S}</text>\n'
for a in (0.75,0.80,0.85,0.90,0.95,1.00):
    s += f'<line x1="{x0-5}" y1="{Y(a)}" x2="{x0}" y2="{Y(a)}" stroke="#000"/><text x="{x0-8}" y="{Y(a)+4}" text-anchor="end">{a:.2f}</text>\n'
pts = ' '.join(f'{X(i/1000):.1f},{Y(aw(i/1000)):.1f}' for i in range(0,265,5))
s += f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2.5"/>\n'
for a,lab,dash in ((0.94,'0.94  Clostridium botulinum A and B stop (VT FST-485)','6,4'),(0.85,'0.85  regulatory control line (FDA ITG 39)','2,3')):
    anc,tx=(('end',x1-4) if a==0.94 else ('start',x0+8))
    s += f'<line x1="{x0}" y1="{Y(a)}" x2="{x1}" y2="{Y(a)}" stroke="#000" stroke-dasharray="{dash}"/><text x="{tx}" y="{Y(a)-5}" text-anchor="{anc}">{lab}</text>\n'
for S in (0.0936,0.1907):
    s += f'<line x1="{X(S)}" y1="{y1}" x2="{X(S)}" y2="{Y(aw(S))}" stroke="#000" stroke-dasharray="1,3"/><text x="{X(S)}" y="{y1-6}" text-anchor="middle" font-weight="bold">{S*100:.1f} %</text>\n'
s += f'<text x="{(x0+x1)/2}" y="{y1+42}" text-anchor="middle">salt in the water phase, % of (salt + water) by weight</text>\n'
s += f'<text transform="translate(22,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">water activity a_w (25 C)</text>\n'
s += f'<text x="{x0}" y="{H-26}" font-size="11">Brine phase only; meat protein and other solutes lower a_w further, so this curve is on the safe side.</text>\n<text x="{x0}" y="{H-11}" font-size="11">Not specialist-reviewed. Script a02_preservation_checks.py.</text>\n</svg>\n'
open(f'{out}/A02-P09-water-activity-vs-brine-salt-{TS}.svg','w').write(s)
# ---- P10 diffusion time vs thickness
def centre_frac(Fo, n=60):
    return 1-(4/math.pi)*sum(((-1)**k)/(2*k+1)*math.exp(-((2*k+1)**2)*math.pi**2*Fo/4) for k in range(n))
lo,hi=0.0,5.0
for _ in range(80):
    mid=(lo+hi)/2
    if centre_frac(mid)<0.9: lo=mid
    else: hi=mid
Fo90=(lo+hi)/2
x0,x1,y0,y1 = 80,680,60,400
tmin,tmax=1,2000; Lmin,Lmax=1.5,16
X=lambda L: x0+(math.log10(L)-math.log10(Lmin))/(math.log10(Lmax)-math.log10(Lmin))*(x1-x0)
Y=lambda t: y1-(math.log10(t)-math.log10(tmin))/(math.log10(tmax)-math.log10(tmin))*(y1-y0)
s = head('A02-P10 Days for salt to reach the centre of a slab of meat','Log-log plot of days for centre to reach 90 percent of surface salt versus slab thickness for three assumed diffusion coefficients.')
s += f'<text x="{W/2}" y="28" text-anchor="middle" font-size="16" font-weight="bold">A02-P10  Days for salt to reach the middle of a slab (90 % of surface strength)</text>\n'
s += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#000"/>\n'
for L in (2,3,5,8,12,16):
    s += f'<line x1="{X(L)}" y1="{y1}" x2="{X(L)}" y2="{y1+5}" stroke="#000"/><text x="{X(L)}" y="{y1+20}" text-anchor="middle">{L}</text>\n'
for t in (1,10,100,1000):
    s += f'<line x1="{x0-5}" y1="{Y(t)}" x2="{x0}" y2="{Y(t)}" stroke="#000"/><line x1="{x0}" y1="{Y(t)}" x2="{x1}" y2="{Y(t)}" stroke="#000" stroke-opacity=".15"/><text x="{x0-8}" y="{Y(t)+4}" text-anchor="end">{t}</text>\n'
dash={0.5e-10:'2,3',1e-10:'none',2e-10:'7,4'}
lab={0.5e-10:'D = 0.5e-10 m2/s (slow, cold)',1e-10:'D = 1e-10 m2/s (planning value)',2e-10:'D = 2e-10 m2/s (fast)'}
for D in (0.5e-10,1e-10,2e-10):
    pts=[]
    for i in range(0,41):
        Lc = Lmin*(Lmax/Lmin)**(i/40)          # full thickness cm
        half = Lc/200
        days = Fo90*half*half/D/86400
        if days>=tmin and days<=tmax: pts.append(f'{X(Lc):.1f},{Y(days):.1f}')
    d = '' if dash[D]=='none' else f' stroke-dasharray="{dash[D]}"'
    s += f'<polyline points="{" ".join(pts)}" fill="none" stroke="#000" stroke-width="2.2"{d}/>\n'
yy=80
for D in (2e-10,1e-10,0.5e-10):
    d = '' if dash[D]=='none' else f' stroke-dasharray="{dash[D]}"'
    s += f'<line x1="{x0+14}" y1="{yy}" x2="{x0+54}" y2="{yy}" stroke="#000" stroke-width="2.2"{d}/><text x="{x0+62}" y="{yy+4}">{lab[D]}</text>\n'; yy+=20
s += f'<text x="{(x0+x1)/2}" y="{y1+42}" text-anchor="middle">slab thickness, cm (log scale; salt enters from both faces)</text>\n'
s += f'<text transform="translate(22,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">days (log scale)</text>\n'
s += f'<text x="{x0}" y="{H-26}" font-size="11">Time grows as thickness squared: double the thickness, four times the days.</text>\n<text x="{x0}" y="{H-11}" font-size="11">D is ASSUMED, not measured here. Not specialist-reviewed.</text>\n</svg>\n'
open(f'{out}/A02-P10-salt-diffusion-days-vs-thickness-{TS}.svg','w').write(s)
print('ok')
