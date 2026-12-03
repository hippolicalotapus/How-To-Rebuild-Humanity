"""Generates A09-F03 (timber set elevation, dimensions from a09_timber_sets_pillars_calc.py sec.1)
and A09-F04 (max loosened height h_r a lodgepole cap can carry vs small-end diameter). Usage: script F03.svg F04.svg"""
import sys, math
RHO=2400.0; g=9.81; L=1.44; SP=1.0
def hr_max(d,mor=38.0):
    Z=math.pi*d**3/32; M=mor/4*1e6*Z; q=8*M/(L*L)/SP; return q/(RHO*g)
# ---- F03: set elevation, 1 m = 120 px
k=120; ox=320; yf=380
H=1.8; Wb=1.8; lean=0.1*H; top=Wb-2*lean
xl0=ox-Wb/2*k; xr0=ox+Wb/2*k; xl1=ox-top/2*k; xr1=ox+top/2*k; yt=yf-H*k
capL=top+0.4; cx0=ox-capL/2*k; cx1=ox+capL/2*k
s3=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 470" font-family="sans-serif" font-size="12" fill="none" stroke="#000" stroke-width="2">',
'<title>A09-F03 Square timber set, front view: legs lean in 1 in 10, cap 0.40 m longer than top width (not to scale in detail; 1.8 m opening)</title>',
f'<line x1="40" y1="{yf+14}" x2="600" y2="{yf+14}" stroke-width="3"/>',
f'<line x1="{xl0}" y1="{yf}" x2="{xl1}" y2="{yt}" stroke-width="16"/><line x1="{xr0}" y1="{yf}" x2="{xr1}" y2="{yt}" stroke-width="16"/>',
f'<line x1="{cx0}" y1="{yt-8}" x2="{cx1}" y2="{yt-8}" stroke-width="16"/>',
f'<polygon points="{xl1-10},{yt+2} {xl1+6},{yt+2} {xl1-2},{yt+26}" fill="#000"/><polygon points="{xr1-6},{yt+2} {xr1+10},{yt+2} {xr1+2},{yt+26}" fill="#000"/>',
f'<line x1="{cx0}" y1="{yt-24}" x2="{cx1}" y2="{yt-24}" stroke-width="1.5" stroke-dasharray="6 4"/>',
f'<text x="{cx0}" y="{yt-32}" fill="#000" stroke="none">lagging boards above cap, rock packed behind</text>',
f'<line x1="{xl0}" y1="{yf+30}" x2="{xr0}" y2="{yf+30}" stroke-width="1"/><text x="{ox-70}" y="{yf+46}" fill="#000" stroke="none">width at floor 1.80 m</text>',
f'<line x1="{xl1}" y1="{yt+60}" x2="{xr1}" y2="{yt+60}" stroke-width="1"/><text x="{ox-50}" y="{yt+54}" fill="#000" stroke="none">top width 1.44 m</text>',
f'<line x1="{xr0+40}" y1="{yf}" x2="{xr0+40}" y2="{yt}" stroke-width="1"/><text x="{xr0+48}" y="{(yf+yt)/2}" fill="#000" stroke="none">height 1.80 m</text>',
f'<text x="{cx1+6}" y="{yt-4}" fill="#000" stroke="none">cap 1.84 m</text>',
f'<text x="20" y="{yf-70}" fill="#000" stroke="none">leg leans in 0.18 m</text><text x="20" y="{yf-54}" fill="#000" stroke="none">over 1.80 m (1 in 10)</text>',
f'<text x="20" y="{yf-20}" fill="#000" stroke="none">hitch 0.10 m into firm floor</text>',
f'<text x="20" y="440" fill="#000" stroke="none">Leg 1.90 m long (opening + 0.10 m hitch). Wedge each cap/leg joint.</text><text x="20" y="456" fill="#000" stroke="none">Dimensions from calc script section 1; sketch, not to scale in detail.</text></svg>']
open(sys.argv[1],'w').write('\n'.join(s3))
# ---- F04
x0,y0,w,h=70,330,520,270
def px(d): return x0+(d-10)/12*w
def py(v): return y0-v/2.0*h
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400" font-family="sans-serif" font-size="11" fill="none" stroke="#000" stroke-width="1.5">',
'<title>A09-F04 Maximum loosened-rock height a green lodgepole cap can carry vs small-end diameter (span 1.44 m, set spacing 1.0 m, allowable = MOR/4)</title>']
for d in range(10,23,2):
    s.append(f'<line x1="{px(d):.1f}" y1="{y0}" x2="{px(d):.1f}" y2="{py(2):.1f}" stroke-width="0.4" stroke-dasharray="2 3"/><text x="{px(d)-6:.1f}" y="{y0+16}" fill="#000" stroke="none">{d}</text>')
for v in (0,0.5,1.0,1.5,2.0):
    s.append(f'<line x1="{x0}" y1="{py(v):.1f}" x2="{x0+w}" y2="{py(v):.1f}" stroke-width="0.4" stroke-dasharray="2 3"/><text x="{x0-30}" y="{py(v)+4:.1f}" fill="#000" stroke="none">{v:.1f}</text>')
s.append(f'<rect x="{x0}" y="{py(2)}" width="{w}" height="{h}" stroke-width="2"/>')
for mor,dash,lab,ly in ((38.0,'','Lodgepole pine, green (MOR 38 MPa)',70),(50.0,'stroke-dasharray="8 4"','Tamarack, green (MOR 50 MPa)',90)):
    pts=' '.join(f'{px(d/10):.1f},{py(min(2,hr_max(d/1000,mor))):.1f}' for d in range(100,221,5))
    s.append(f'<polyline points="{pts}" stroke-width="2.5" {dash}/>')
    s.append(f'<line x1="120" y1="{ly}" x2="160" y2="{ly}" stroke-width="2.5" {dash}/><text x="166" y="{ly+4}" fill="#000" stroke="none">{lab}</text>')
s.append(f'<text x="{x0+w/2-150}" y="{y0+36}" fill="#000" stroke="none">Cap small-end diameter, cm (10 to 22)</text>')
s.append(f'<text x="14" y="{y0-h/2+60}" fill="#000" stroke="none" transform="rotate(-90 14 {y0-h/2+60})">Loosened height h_r carried, m</text>')
s.append('<text x="70" y="388" fill="#000" stroke="none">Model: dead-weight block, rock 2400 kg/m3, SF 4 on MOR (all ASSUMED). Clear-wood values; not tested. Table 4.</text></svg>')
open(sys.argv[2],'w').write('\n'.join(s))
print("wrote",sys.argv[1],sys.argv[2]); print([ (d,round(hr_max(d/100),2)) for d in (12,15,18,20)])
