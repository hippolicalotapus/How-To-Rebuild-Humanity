"""Draw B02-F02 (monochrome bar chart) from the calc module. Run from repo root."""
import sys; sys.path.insert(0,'review/calc')
import B02_cabin_heat_calc as c
cases=[('1 no ceiling fill',c.build()),('2 + 100 mm fill',c.build(t_ins=0.1)),('3 + 200 mm fill',c.build(t_ins=0.2)),('4 = 3 + window panels',c.build(t_ins=0.2,window_panel=True))]
parts=['walls','windows','door','ceiling','floor','infiltration']
pat=['#fff','#bbb','#777','#000','#ddd','#444']
X0,Y0,W,H=70,330,520,260  # axis origin bottom-left; y range 0..100 W/K
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 450" width="640" height="450" font-family="sans-serif" font-size="11">','<title>B02-F02 Cabin heat-loss coefficient by part (W per K), 4 cases. Not to scale for the cabin; axis fixed 0-100 W/K</title>','<rect width="640" height="450" fill="#fff"/>']
for v in range(0,101,20):
    y=Y0-H*v/100; s.append(f'<line x1="{X0}" y1="{y}" x2="{X0+W}" y2="{y}" stroke="#999" stroke-width="0.5"/><text x="{X0-8}" y="{y+4}" text-anchor="end">{v}</text>')
s.append(f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y0-H}" stroke="#000" stroke-width="1.5"/><line x1="{X0}" y1="{Y0}" x2="{X0+W}" y2="{Y0}" stroke="#000" stroke-width="1.5"/>')
s.append(f'<text x="14" y="{Y0-H/2}" transform="rotate(-90 14 {Y0-H/2})" text-anchor="middle">UA, watts per kelvin (W/K)</text>')
bw=70
for i,(n,b) in enumerate(cases):
    x=X0+30+i*125; y=Y0; tot=sum(b.values())
    for p,f in zip(parts,pat):
        h=H*b[p]/100; y-=h
        s.append(f'<rect x="{x}" y="{y:.1f}" width="{bw}" height="{h:.1f}" fill="{f}" stroke="#000"/>')
    s.append(f'<text x="{x+bw/2}" y="{y-6:.1f}" text-anchor="middle" font-weight="bold">{tot:.1f}</text>')
    s.append(f'<text x="{x+bw/2}" y="{Y0+16}" text-anchor="middle">{n.split(" ",1)[0]}</text>')
    s.append(f'<text x="{x+bw/2}" y="{Y0+30}" text-anchor="middle" font-size="9">{n.split(" ",1)[1]}</text>')
lx=X0+W+8
s.append(f'<text x="14" y="30" font-weight="bold" font-size="13">B02-F02 Where the heat goes: 4 m x 5 m log cabin</text>')
for j,(p,f) in enumerate(zip(parts,pat)):
    yy=60+j*0
# legend inside plot top-right area
for j,(p,f) in enumerate(zip(parts,pat)):
    yy=Y0+55+ (j//3)*16; xx=X0+ (j%3)*170
    s.append(f'<rect x="{xx}" y="{yy-9}" width="14" height="10" fill="{f}" stroke="#000"/><text x="{xx+20}" y="{yy}">{p}</text>')
s.append(f'<text x="14" y="{Y0+100}" font-size="10">Walls 0.20 m white spruce log, k = 0.11 W/m/K (FPL Table 4-7); fill k = 0.05 ASSUMED; 0.5 air changes/h ASSUMED; floor ASSUMED. Inputs in section 6.</text>')
s.append('</svg>')
open('development/illustrations/B02/B02-F02-cabin-heat-loss-bars.svg','w').write('\n'.join(s))
