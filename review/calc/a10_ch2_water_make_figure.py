"""Plate A10-P13: hand-pump rod load vs depth for the four Vol10 s14.4 bores, with +20 % allowance and the 35 kg one-adult limit. Pure stdlib."""
import math,sys
out=sys.argv[1]
W,H=720,480; x0,x1,y0,y1=70,690,70,380
dmax,lmax=32,45
sx=lambda d:x0+(x1-x0)*d/dmax; sy=lambda l:y1-(y1-y0)*l/lmax
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
 f'<rect width="{W}" height="{H}" fill="#fff"/>',
 '<text x="20" y="22" font-size="14" font-weight="bold">A10-P13  Hand-pump rod load vs depth to piston (Vol10 s14.4)</text>',
 '<text x="20" y="40">Load = bore area (cm2) x depth (m) x 0.1 kg; dashed = +20 % rod weight and friction. Draft, calculation-checked.</text>']
for d in range(0,33,5):
    s.append(f'<line x1="{sx(d)}" y1="{y0}" x2="{sx(d)}" y2="{y1}" stroke="#bbb" stroke-dasharray="2,3"/><text x="{sx(d)-6}" y="{y1+16}">{d}</text>')
for l in range(0,46,5):
    s.append(f'<line x1="{x0}" y1="{sy(l)}" x2="{x1}" y2="{sy(l)}" stroke="#bbb" stroke-dasharray="2,3"/><text x="{x0-26}" y="{sy(l)+4}">{l}</text>')
s.append(f'<text x="{(x0+x1)//2-60}" y="{y1+36}">depth to piston, m</text><text x="12" y="{y0-8}">rod load, kg</text>')
s.append(f'<line x1="{x0}" y1="{sy(35)}" x2="{x1}" y2="{sy(35)}" stroke="#000" stroke-width="2"/><text x="{x0+6}" y="{sy(35)-6}">35 kg: top of Vol10 one-adult range</text>')
s.append(f'<line x1="{x0}" y1="{sy(25)}" x2="{x1}" y2="{sy(25)}" stroke="#000" stroke-width="1"/><text x="{x0+6}" y="{sy(25)+14}">25 kg</text>')
leg=[]
dash=["","6,3","2,2","8,3,2,3"]
for (b,lo,hi),da in zip([(63,0,8),(50,8,15),(40,15,25),(38,25,30)],dash):
    A=math.pi*(b/20)**2
    for f,w,dd in ((1.0,2,""),(1.2,1,"4,3")):
        s.append(f'<line x1="{sx(0)}" y1="{sy(0)}" x2="{sx(hi)}" y2="{sy(A*hi*0.1*f)}" stroke="#000" stroke-width="{w}" stroke-dasharray="{dd}"/>')
    s.append(f'<circle cx="{sx(hi)}" cy="{sy(A*hi*0.1)}" r="4" fill="#000"/><circle cx="{sx(hi)}" cy="{sy(A*hi*0.12)}" r="4" fill="#fff" stroke="#000"/>')
    s.append(f'<text x="{sx(hi)-8}" y="{sy(A*hi*0.12)-9}">{b}</text>')
    leg.append(f'{b} mm bore: {A*hi*0.1:.1f} kg (load) / {A*hi*0.12:.1f} kg (+20 %) at {hi} m')
for i,l in enumerate(leg): s.append(f'<text x="{x0+(i%2)*300}" y="{y1+58+16*(i//2)}">{l}</text>')
s.append(f'<text x="{x0}" y="{H-12}">Solid = load; dashed = +20 %. Rows 3 and 4 exceed 35 kg with the allowance (37.7 and 40.8 kg).</text>')
s.append('</svg>')
open(out,'w').write("\n".join(s))
