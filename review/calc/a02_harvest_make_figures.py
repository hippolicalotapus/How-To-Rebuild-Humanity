"""Generates A02 harvest plates P11, P12. Run: python3 -I review/calc/a02_harvest_make_figures.py
Data: Kahrs, Aerodynamic properties of weed seeds, Table 1 (1 %, mean, 99 % lifting air speeds); labour numbers from a02_harvest_checks.py."""
TS="20261203T231044Z"; out="development/illustrations/A02/"
# ---- P11: air speed bands ----
rows=[("Chaff",0.8,1.6,2.3),("Apera spica-venti",1.3,2.0,2.7),("Chenopodium album",2.0,4.0,4.8),("Thlaspi arvense",2.7,4.2,5.2),
      ("Wild oat",3.0,5.0,6.2),("Sinapis arvensis",4.4,6.0,6.9),("Wheat under 2 mm",4.5,6.4,7.5),("Wheat 2.2-2.5 mm",5.7,7.7,8.7),
      ("Wheat over 2.8 mm",6.1,8.8,9.8),("Convolvulus arvensis",3.8,7.8,9.0),("Galium aparine",5.3,6.9,7.7)]
W,H=640,430; x0,x1=170,610; y0=60; dy=26
X=lambda v: x0+v/10.0*(x1-x0)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P11  Air speed that lifts grain, chaff and weed seeds (still air, vertical stream)</text>',
'<text x="320" y="36" text-anchor="middle" font-size="10">bar = air speed lifting 1 % to 99 % of a sample; tick = mean. Source: Kahrs, Hohenheim, Table 1.</text>']
yb=y0+len(rows)*dy+6
# window shading
s.append(f'<rect x="{X(2.3)}" y="{y0-8}" width="{X(4.5)-X(2.3)}" height="{yb-y0+8}" fill="#dddddd" stroke="none"/>')
s.append(f'<text x="{(X(2.3)+X(4.5))/2}" y="{yb+30}" text-anchor="middle" font-size="10">clean window 2.3 to 4.5 m/s</text>')
for v in range(0,11):
    s.append(f'<line x1="{X(v)}" y1="{yb}" x2="{X(v)}" y2="{yb+5}" stroke="black"/><text x="{X(v)}" y="{yb+16}" text-anchor="middle">{v}</text>')
s.append(f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="black"/>')
for i,(n,a,m,b) in enumerate(rows):
    y=y0+i*dy+10
    s.append(f'<text x="{x0-8}" y="{y+4}" text-anchor="end">{n}</text>')
    wheat = n.startswith("Wheat")
    fill = "black" if wheat else "white"
    s.append(f'<rect x="{X(a)}" y="{y-6}" width="{X(b)-X(a)}" height="12" fill="{fill}" stroke="black"/>')
    s.append(f'<line x1="{X(m)}" y1="{y-9}" x2="{X(m)}" y2="{y+9}" stroke="{"white" if wheat else "black"}" stroke-width="2"/>')
s.append(f'<text x="{(x0+x1)/2}" y="{yb+46}" text-anchor="middle">Air speed, m/s</text>')
s.append(f'<text x="20" y="{H-18}" font-size="10">Black bars: wheat. Weed seeds whose bars overlap the wheat bars (wild oat, Convolvulus, Galium, Sinapis)</text>')
s.append(f'<text x="20" y="{H-6}" font-size="10">cannot be removed by air alone. Source Table 1 prints the Galium mean as 66.9; its text gives 6.9.</text></svg>')
open(out+f"A02-P11-air-speed-bands-for-winnowing-{TS}.svg","w").write("\n".join(s))
# ---- P12: labour per hectare ----
cases=[("Low skill",20.0,50.0,4.0),("Mid",12.0,15.0,3.0),("High skill",5.83,6.0,2.0)]
W,H=640,360; x0,y1=70,290; ymax=80
Y=lambda v: y1-v/ymax*(y1-50)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P12  Harvest labour per hectare at 1.5 t/ha grain (person-days)</text>',
f'<line x1="{x0}" y1="{y1}" x2="{x0+440}" y2="{y1}" stroke="black"/><line x1="{x0}" y1="50" x2="{x0}" y2="{y1}" stroke="black"/>']
for v in (0,20,40,60,80):
    s.append(f'<line x1="{x0-5}" y1="{Y(v)}" x2="{x0}" y2="{Y(v)}" stroke="black"/><text x="{x0-8}" y="{Y(v)+4}" text-anchor="end">{v}</text><line x1="{x0}" y1="{Y(v)}" x2="{x0+440}" y2="{Y(v)}" stroke="#ccc" stroke-dasharray="2,3"/>')
fills=["white","#999999","black"]; labs=["reap + bind + stook","thresh (flail)","winnow + sieve"]
for i,(n,a,b,c) in enumerate(cases):
    bx=x0+40+i*140; bw=70; base=0
    for k,v in enumerate((a,b,c)):
        s.append(f'<rect x="{bx}" y="{Y(base+v)}" width="{bw}" height="{Y(base)-Y(base+v)}" fill="{fills[k]}" stroke="black"/>')
        if Y(base)-Y(base+v)>14: s.append(f'<text x="{bx+bw/2}" y="{(Y(base)+Y(base+v))/2+4}" text-anchor="middle" fill="{"white" if fills[k]=="black" else "black"}">{v:g}</text>')
        base+=v
    s.append(f'<text x="{bx+bw/2}" y="{Y(base)-6}" text-anchor="middle" font-weight="bold">{base:.1f}</text><text x="{bx+bw/2}" y="{y1+16}" text-anchor="middle">{n}</text>')
for k in range(3):
    s.append(f'<rect x="{x0+300}" y="{60+k*18}" width="12" height="12" fill="{fills[k]}" stroke="black"/><text x="{x0+318}" y="{70+k*18}">{labs[k]}</text>')
s.append(f'<text transform="translate(16,170) rotate(-90)" text-anchor="middle">person-days per hectare</text>')
s.append('<text x="70" y="330" font-size="10">Reap/bind: Vol02 Ch2 s5 rates (novice scythe 0.15 ha/day, 2 binders; practised 0.6 ha/day, 2.5; mid = blend).</text>')
s.append('<text x="70" y="344" font-size="10">Threshing 30, 100, 250 kg/day (see C-A02-15). Winnowing assumed. Computed, not measured.</text></svg>')
open(out+f"A02-P12-harvest-labour-per-hectare-{TS}.svg","w").write("\n".join(s))
