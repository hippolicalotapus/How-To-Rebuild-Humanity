import math
def p(r_km,E):
    r1=r_km*1000/E**(1/3); return 75000*290/(4*r1)*(1+3*(290/r1)**1.3)/1000
W,H=640,440; L,R,T,B=80,610,50,360
x0,x1=math.log10(2),math.log10(1000); y0,y1=math.log10(0.03),math.log10(100)
X=lambda r:L+(math.log10(r)-x0)/(x1-x0)*(R-L); Y=lambda q:B-(math.log10(q)-y0)/(y1-y0)*(B-T)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11" fill="none" stroke="#000">',
f'<text x="{W/2}" y="22" text-anchor="middle" stroke="none" fill="#000" font-size="13">C06-F01 Blast overpressure vs slant range, Collins 2005 Eq 54 fit (planning aid, unverified)</text>',
f'<rect x="{L}" y="{T}" width="{R-L}" height="{B-T}"/>']
for r in [2,5,10,20,50,100,200,500,1000]:
    s.append(f'<line x1="{X(r)}" y1="{B}" x2="{X(r)}" y2="{B+5}"/><text x="{X(r)}" y="{B+18}" text-anchor="middle" stroke="none" fill="#000">{r}</text>')
for q in [0.03,0.1,1,10,100]:
    s.append(f'<line x1="{L-5}" y1="{Y(q)}" x2="{L}" y2="{Y(q)}"/><text x="{L-8}" y="{Y(q)+4}" text-anchor="end" stroke="none" fill="#000">{q}</text>')
s.append(f'<text x="{(L+R)/2}" y="{B+38}" text-anchor="middle" stroke="none" fill="#000">Slant range from burst point (km), log scale</text>')
s.append(f'<text transform="translate(22,{(T+B)/2}) rotate(-90)" text-anchor="middle" stroke="none" fill="#000">Peak overpressure (kPa), log scale</text>')
for E,dash,lab in [(10,"2 4","10 kt"),(440,"","440 kt (Chelyabinsk-class)"),(5000,"8 3","5 Mt")]:
    pts=[]; r=2.0
    while r<=1000:
        q=p(r,E)
        if 0.03<=q<=100: pts.append(f"{X(r):.1f},{Y(q):.1f}")
        r*=1.1
    s.append(f'<polyline points="{" ".join(pts)}" stroke-width="2" stroke-dasharray="{dash}"/>')
for i,(E,dash,lab) in enumerate([(10,"2 4","10 kt"),(440,"","440 kt (Chelyabinsk-class)"),(5000,"8 3","5 Mt")]):
    y=T+16+i*16
    s.append(f'<line x1="{R-190}" y1="{y}" x2="{R-160}" y2="{y}" stroke-width="2" stroke-dasharray="{dash}"/><text x="{R-154}" y="{y+4}" stroke="none" fill="#000">{lab}</text>')
for q,l in [(1,"1 kPa"),(7,"7 kPa")]:
    s.append(f'<line x1="{L}" y1="{Y(q)}" x2="{R}" y2="{Y(q)}" stroke-width="0.7" stroke-dasharray="1 3"/><text x="{R-4}" y="{Y(q)-3}" text-anchor="end" stroke="none" fill="#000">reference line {l} (not a damage threshold)</text>')
s.append(f'<text x="{L}" y="{H-22}" stroke="none" fill="#000" font-size="10">Script: review/calc/C06_make_figure.py. Surface-burst fit used with slant range; real airbursts differ.</text><text x="{L}" y="{H-8}" stroke="none" fill="#000" font-size="10">Monochrome; not checked by a second person.</text></svg>')
open("development/illustrations/C06/C06-F01-overpressure-vs-slant-range.svg","w").write("\n".join(s))
