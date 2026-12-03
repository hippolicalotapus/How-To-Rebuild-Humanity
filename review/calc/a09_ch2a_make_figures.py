"""A09-F10 (cementation: mean carbon vs days, 8 mm bar), A09-F11 (blast power in people-equivalents),
A09-F12 (crucible charge: cast-iron fraction vs target carbon with input-sensitivity band).
Numbers recomputed here with the same formulas as a09_ch2a_steel_routes_calc.py. Usage: script F10.svg F11.svg F12.svg"""
import sys, math
R=8.314; D0=2.3e-5; Q=148e3
def D(T): return D0*math.exp(-Q/(R*(T+273.15)))
def Cs(T): return 0.77+(2.14-0.77)*(T-727)/(1147-727)
def meanf(Fo):
    return 1-sum(8/((2*n+1)**2*math.pi**2)*math.exp(-(2*n+1)**2*math.pi**2*Fo/4) for n in range(100))
def cen(Fo):
    return 1-sum((4/math.pi)*((-1)**n)/(2*n+1)*math.exp(-(2*n+1)**2*math.pi**2*Fo/4) for n in range(100))
def esc(s): return s.replace('&','and')
# ---- F10
W,H=680,460; x0,y0,w,h=80,380,540,300
def X(d): return x0+d/12*w
def Y(c): return y0-c/1.2*h
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12" fill="none" stroke="#000" stroke-width="1.5">',
'<title>A09-F10 Cementation of an 8 mm wrought-iron bar: carbon at the centre and the mean carbon against days at temperature, diffusion only</title>',
f'<rect x="{x0}" y="{y0-h}" width="{w}" height="{h}"/>']
for d in range(0,13,2):
    o.append(f'<line x1="{X(d)}" y1="{y0}" x2="{X(d)}" y2="{y0+6}"/><text x="{X(d)-6}" y="{y0+20}" fill="#000" stroke="none">{d}</text>')
for c in (0,0.2,0.4,0.6,0.8,1.0,1.2):
    o.append(f'<line x1="{x0-6}" y1="{Y(c)}" x2="{x0}" y2="{Y(c)}"/><text x="{x0-38}" y="{Y(c)+4}" fill="#000" stroke="none">{c:.1f}</text>')
o.append(f'<line x1="{x0}" y1="{Y(0.8)}" x2="{x0+w}" y2="{Y(0.8)}" stroke-dasharray="2 4"/><text x="{x0+8}" y="{Y(0.8)-5}" fill="#000" stroke="none">0.8 % tool-steel level</text>')
styles={900:"",950:'stroke-dasharray="8 4"',1000:'stroke-dasharray="2 3"',1050:'stroke-dasharray="10 3 2 3"'}
l=4e-3
for T,st in styles.items():
    pts=[]
    for i in range(0,241):
        d=i/20.0; Fo=D(T)*d*86400/l**2
        c=0.05+(Cs(T)-0.05)*meanf(Fo); pts.append(f'{X(d):.1f},{Y(min(c,1.2)):.1f}')
    o.append(f'<polyline points="{" ".join(pts)}" {st} stroke-width="2.2"/>')
    # label at end
    d=12; Fo=D(T)*d*86400/l**2; c=min(0.05+(Cs(T)-0.05)*meanf(Fo),1.2)
for k,(T,st) in enumerate(styles.items()):
    ly=y0-120+k*18
    o.append(f'<line x1="{x0+200}" y1="{ly}" x2="{x0+246}" y2="{ly}" {st} stroke-width="2.2"/><text x="{x0+254}" y="{ly+4}" fill="#000" stroke="none">{T} C (Cs {Cs(T):.2f} %)</text>')
o.append(f'<text x="{x0+w/2-90}" y="{y0+42}" fill="#000" stroke="none">days at temperature (bar 8 mm, both faces exposed)</text>')
o.append(f'<text x="14" y="{y0-h/2}" fill="#000" stroke="none" transform="rotate(-90 14 {y0-h/2})">mean carbon, % by mass</text>')
o.append(f'<text x="{x0}" y="{y0-h-26}" fill="#000" stroke="none">Plate diffusion, D = 2.3e-5 exp(-148,000/RT) m2/s, start 0.05 % C; curves capped at 1.2 %.</text>')
o.append(f'<text x="{x0}" y="{y0-h-10}" fill="#000" stroke="none">Gas supply and the 5 h box warm-up are not included: real times are longer.</text>')
o.append('<text x="'+str(x0)+'" y="'+str(H-6)+'" fill="#000" stroke="none">Source: calc script a09_ch2a_steel_routes_calc.py s.1. Draft; constants recalled.</text></svg>')
open(sys.argv[1],'w').write('\n'.join(o))
# ---- F11 bars
items=[("blast furnace 1 t/wk, 0.6 m3/min, 10 kPa",2.7),("crucible pot furnace, 1.5 m3/min, 5 kPa",3.3),("cupola 30 cm, 5 m3/min, 3 kPa",6.7),
("cupola 45 cm, 8 m3/min, 2 kPa",7.1),("blast furnace 3 t/wk, 1.7 m3/min, 10 kPa",7.6),("blast furnace 3 t/wk, 1.7 m3/min, 20 kPa",15.1),
("cupola 45 cm, 12 m3/min, 5 kPa",26.7),("blast furnace 17 t/wk, 9 m3/min, 15 kPa",60.0)]
W,H=720,420; bx=330; bw=360; top=60; step=36
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12" fill="none" stroke="#000" stroke-width="1.5">',
'<title>A09-F11 People needed on the bellows: shaft power Q x dP / 0.5 divided by 75 W per person</title>',
f'<text x="20" y="28" fill="#000" stroke="none">People needed to drive the blast by hand (75 W useful each, bellows efficiency 0.5, both ASSUMED)</text>']
for i,(nm,p) in enumerate(items):
    y=top+i*step
    o.append(f'<text x="14" y="{y+16}" fill="#000" stroke="none">{nm}</text>')
    o.append(f'<rect x="{bx}" y="{y}" width="{p/60*bw:.1f}" height="22" fill="#bbb"/><text x="{bx+p/60*bw+6:.1f}" y="{y+16}" fill="#000" stroke="none">{p:.1f}</text>')
o.append(f'<line x1="{bx}" y1="{top-8}" x2="{bx}" y2="{top+len(items)*step}"/>')
o.append(f'<line x1="{bx+5/60*bw*0+ (8/60*bw):.1f}" y1="{top-8}" x2="{bx+ (8/60*bw):.1f}" y2="{top+len(items)*step}" stroke-dasharray="3 4"/><text x="{bx+8/60*bw-60:.1f}" y="{top-14}" fill="#000" stroke="none">8 people on bellows</text>')
o.append(f'<text x="14" y="{H-30}" fill="#000" stroke="none">Water wheel for 3 t/wk at 10 kPa: 567 W shaft = about 1 kW hydraulic = 34 L/s at 3 m head.</text>')
o.append(f'<text x="14" y="{H-12}" fill="#000" stroke="none">Source: calc script section 4. Draft; arithmetic only; assumptions mark the result, not a measurement.</text></svg>')
open(sys.argv[2],'w').write('\n'.join(o))
# ---- F12
W,H=640,420; x0,y0,w,h=80,350,500,270
def X(c): return x0+c/1.6*w
def Y(f): return y0-f/0.5*h
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12" fill="none" stroke="#000" stroke-width="1.5">',
'<title>A09-F12 Crucible charge: share of cast iron needed for a target carbon, with the band caused by uncertain carbon in the two ingredients</title>',
f'<rect x="{x0}" y="{y0-h}" width="{w}" height="{h}"/>']
for c in (0,0.4,0.8,1.2,1.6):
    o.append(f'<line x1="{X(c)}" y1="{y0}" x2="{X(c)}" y2="{y0+6}"/><text x="{X(c)-10}" y="{y0+20}" fill="#000" stroke="none">{c:.1f}</text>')
for f in (0,0.1,0.2,0.3,0.4,0.5):
    o.append(f'<line x1="{x0-6}" y1="{Y(f)}" x2="{x0}" y2="{Y(f)}"/><text x="{x0-40}" y="{Y(f)+4}" fill="#000" stroke="none">{f*100:.0f} %</text>')
lo=[];hi=[];mid=[]
for i in range(0,81):
    c=i/50
    f_mid=(c-0.05)/(3.5-0.05); f_a=(c-0.02)/(3.0-0.02); f_b=(c-0.15)/(4.0-0.15)
    mid.append(f'{X(c):.1f},{Y(max(f_mid,0)):.1f}'); hi.append(f'{X(c):.1f},{Y(max(f_a,0)):.1f}'); lo.append(f'{X(c):.1f},{Y(max(f_b,0)):.1f}')
o.append(f'<polygon points="{" ".join(hi)} {" ".join(reversed(lo))}" fill="#ddd" stroke="none"/>')
o.append(f'<polyline points="{" ".join(mid)}" stroke-width="2.5"/>')
o.append(f'<line x1="{X(1.0)}" y1="{y0}" x2="{X(1.0)}" y2="{Y(0.275)}" stroke-dasharray="3 4"/><line x1="{x0}" y1="{Y(0.275)}" x2="{X(1.0)}" y2="{Y(0.275)}" stroke-dasharray="3 4"/>')
o.append(f'<text x="{X(1.0)+8}" y="{Y(0.275)+34}" fill="#000" stroke="none">1.0 % C: 27.5 % cast iron</text>')
o.append(f'<text x="{x0+10}" y="{y0-h+20}" fill="#000" stroke="none">Line: cast iron 3.5 % C, wrought iron 0.05 % C. Grey band: cast iron 3.0 to 4.0, wrought 0.02 to 0.15.</text>')
o.append(f'<text x="{x0+10}" y="{y0-h+38}" fill="#000" stroke="none">Burn-off lowers the real carbon: start high, test, adjust.</text>')
o.append(f'<text x="{x0+90}" y="{y0+42}" fill="#000" stroke="none">target carbon in the steel, % by mass</text>')
o.append(f'<text x="14" y="{y0-h/2}" fill="#000" stroke="none" transform="rotate(-90 14 {y0-h/2})">cast iron, % of charge by mass</text>')
o.append(f'<text x="14" y="{H-8}" fill="#000" stroke="none">x = (Ct - Cw)/(Cc - Cw). Source: calc script section 2. Draft; Calculation-checked by author only.</text></svg>')
open(sys.argv[3],'w').write('\n'.join(o))
