"""A09-F05 coke mound section (dims from a09_coal_coke_calc.py sec.6, 12.5 cm clay, 1,000 kg charge)
and A09-F06 net as-fired CV vs moisture (sec.2). Usage: script F05.svg F06.svg"""
import sys, math
LV=2.44
k=150; ox=300; yf=330
a=1.0; h=1.0; t=0.125
def dome(a,h,col,sw,fill='none'):
    # circular arc through (-a,0),(0,h),(a,0): radius R=(a^2+h^2)/(2h)
    R=(a*a+h*h)/(2*h)
    return f'<path d="M {ox-a*k} {yf} A {R*k} {R*k} 0 0 1 {ox+a*k} {yf} Z" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 440" font-family="sans-serif" font-size="12" stroke="#000" fill="none" stroke-width="2">',
'<title>A09-F05 Ground-pile coke mound, section: 2.0 m wide, 1.0 m high outside, 12.5 cm clay shell, central chimney pole, base air holes (sketch)</title>',
f'<line x1="40" y1="{yf}" x2="580" y2="{yf}" stroke-width="3"/>',
dome(a,h,'#000',3,'#ddd'),dome(a-t,h-t,'#000',1.5,'#fff'),
f'<line x1="{ox}" y1="{yf}" x2="{ox}" y2="{yf-h*k-24}" stroke-width="14"/>',
f'<rect x="{ox-a*k-8}" y="{yf-10}" width="16" height="10" fill="#fff"/><rect x="{ox+a*k-8}" y="{yf-10}" width="16" height="10" fill="#fff"/>',
f'<line x1="{ox-a*k}" y1="{yf+22}" x2="{ox+a*k}" y2="{yf+22}" stroke-width="1"/><text x="{ox-60}" y="{yf+40}" fill="#000" stroke="none">outside width 2.00 m</text>',
f'<line x1="{ox+a*k+30}" y1="{yf}" x2="{ox+a*k+30}" y2="{yf-h*k}" stroke-width="1"/><text x="{ox+a*k+36}" y="{yf-h*k/2}" fill="#000" stroke="none">1.00 m</text>',
f'<text x="{ox+14}" y="{yf-h*k-30}" fill="#000" stroke="none">chimney pole 15 cm, pulled after lighting</text>',
f'<text x="30" y="{yf-150}" fill="#000" stroke="none">grey: clay or turf shell 12.5 cm</text>',
f'<text x="{ox-135}" y="{yf-60}" fill="#000" stroke="none">lump coal about</text><text x="{ox-135}" y="{yf-44}" fill="#000" stroke="none">1,100 kg</text><text x="{ox-135}" y="{yf-28}" fill="#000" stroke="none">800 kg/m3 assumed</text>',
f'<text x="30" y="{yf-20}" fill="#000" stroke="none">air hole</text><text x="{ox+a*k-10}" y="{yf-20}" fill="#000" stroke="none">air hole</text>',
'<text x="20" y="410" fill="#000" stroke="none">Outdoors only, upwind. Seal cracks with wet clay daily. Dimensions from calc script section 6.</text></svg>']
open(sys.argv[1],'w').write('\n'.join(s))
x0,y0,w,hh=70,330,500,260
def px(m): return x0+m/0.35*w
def py(v): return y0-(v-14)/(34-14)*hh
t6=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" font-family="sans-serif" font-size="12" stroke="#000" fill="none" stroke-width="1.5">',
'<title>A09-F06 Net as-fired energy of coal vs moisture for dry gross values 24, 28, 32 MJ/kg: CV = CVdry(1-M) - 2.44 M</title>',
f'<rect x="{x0}" y="{y0-hh}" width="{w}" height="{hh}"/>']
for v in range(14,35,4):
    t6.append(f'<line x1="{x0}" y1="{py(v)}" x2="{x0+w}" y2="{py(v)}" stroke-width="0.5" stroke-dasharray="3 4"/><text x="{x0-30}" y="{py(v)+4}" fill="#000" stroke="none">{v}</text>')
for m in range(0,36,5):
    t6.append(f'<text x="{px(m/100)-8}" y="{y0+18}" fill="#000" stroke="none">{m}%</text>')
dash={24:'2 4',28:'8 4',32:''}
for cv in (24,28,32):
    pts=' '.join(f'{px(m/100):.1f},{py(cv*(1-m/100)-LV*m/100):.1f}' for m in range(0,36,5))
    d=f' stroke-dasharray="{dash[cv]}"' if dash[cv] else ''
    t6.append(f'<polyline points="{pts}"{d} stroke-width="2.5"/>')
    t6.append(f'<text x="{x0+8}" y="{py(cv)-7}" fill="#000" stroke="none">dry {cv} MJ/kg</text>')
t6.append(f'<text x="{x0+170}" y="{y0+40}" fill="#000" stroke="none">moisture as received, fraction of wet mass</text>')
t6.append(f'<text x="10" y="{y0-hh-10}" fill="#000" stroke="none">net MJ per kg as fired</text>')
t6.append('<text x="20" y="385" fill="#000" stroke="none">Ignores water from burning hydrogen. Values from calc script section 2. Not a measured curve.</text></svg>')
open(sys.argv[2],'w').write('\n'.join(t6))
