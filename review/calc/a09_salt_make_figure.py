"""Generates A09-F02 SVG (wood per kg salt vs brine strength). Uses same model as a09_salt_brine_calc.py."""
import sys
S100=0.2805/(1-0.2805); L=2.257; cp=4.186; Hu=14.312
def wood(X,eta,rec=0.75):
    S=X; W=100-X; Wr=(1-rec)*S/S100; ev=W-Wr
    return (ev*L+100*cp*100/1000)/(eta*Hu)/(rec*S)
out=sys.argv[1]
x0,y0,w,h=70,330,520,270   # plot origin bottom-left
def px(X): return x0+X/30*w
def py(v): return y0-v/60*h
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" font-family="sans-serif" font-size="11" fill="none" stroke="#000" stroke-width="1.5">',
'<title>A09-F02 Wood needed per kg of salt vs brine strength (open pan 15 %, furnace pan 35 %)</title>']
for X in range(0,31,5):
    s.append(f'<line x1="{px(X):.1f}" y1="{y0}" x2="{px(X):.1f}" y2="{py(60):.1f}" stroke-width="0.4" stroke-dasharray="2 3"/><text x="{px(X)-6:.1f}" y="{y0+16}" fill="#000" stroke="none">{X}</text>')
for v in range(0,61,10):
    s.append(f'<line x1="{x0}" y1="{py(v):.1f}" x2="{x0+w}" y2="{py(v):.1f}" stroke-width="0.4" stroke-dasharray="2 3"/><text x="{x0-26}" y="{py(v)+4:.1f}" fill="#000" stroke="none">{v}</text>')
s.append(f'<rect x="{x0}" y="{py(60)}" width="{w}" height="{h}" stroke-width="2"/>')
def curve(eta,dash):
    pts=[(X/2,wood(X/2,eta)) for X in range(6,53)]
    pts=[(X,v) for X,v in pts if v<=60]
    d=' '.join(f'{px(X):.1f},{py(v):.1f}' for X,v in pts)
    return f'<polyline points="{d}" stroke-width="2.5" {dash}/>'
s.append(curve(0.15,''))
s.append(curve(0.35,'stroke-dasharray="8 4"'))
for X in (5,10,15,20,26):
    for eta,mk in ((0.15,'c'),(0.35,'s')):
        v=wood(X,eta)
        if v<=60:
            if mk=='c': s.append(f'<circle cx="{px(X):.1f}" cy="{py(v):.1f}" r="3.5" fill="#000"/>')
            else: s.append(f'<rect x="{px(X)-3.5:.1f}" y="{py(v)-3.5:.1f}" width="7" height="7" fill="#fff"/>')
s.append(f'<text x="{x0+w/2-110}" y="{y0+36}" fill="#000" stroke="none">Brine strength, % NaCl by weight (0 to 30)</text>')
s.append(f'<text x="16" y="{y0-h/2}" fill="#000" stroke="none" transform="rotate(-90 16 {y0-h/2})">Air-dry wood, kg per kg salt (0 to 60)</text>')
s.append('<line x1="300" y1="70" x2="340" y2="70" stroke-width="2.5"/><text x="346" y="74" fill="#000" stroke="none">Open pan, 15 % (ASSUMED)</text>')
s.append('<line x1="300" y1="90" x2="340" y2="90" stroke-width="2.5" stroke-dasharray="8 4"/><text x="346" y="94" fill="#000" stroke="none">Furnace pan, 35 % (ASSUMED)</text>')
s.append('<text x="70" y="388" fill="#000" stroke="none">Model: 75 % of salt recovered; 2.257 MJ/kg; wood 14.312 MJ/kg (20 % moisture). Not measured. Table 4.</text>')
s.append('</svg>')
open(out,'w').write('\n'.join(s))
print("wrote",out)
for X in (5,10,15,20,26): print(X,round(wood(X,0.15),2),round(wood(X,0.35),2))
