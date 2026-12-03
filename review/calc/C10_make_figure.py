# Draws C10-F01 from the decade means printed by C10_land_seed_nitrogen_calc.py (values copied; re-run calc to check)
data={"A continuous wheat":[1877,1581,1332],"B wheat-pea 1:1":[2389,2231,1998],"C wheat-wheat-pea":[2151,1854,1666],"D wheat-pea + 30 kg N/ha manure":[2980,2887,2708]}
ref=3484
W,H=640,460; x0,y0,x1,y1=80,50,600,330
def X(yr): return x0+(yr/30)*(x1-x0)
def Y(v): return y1-(v/3600)*(y1-y0)
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
'<rect width="100%" height="100%" fill="#fff"/>',
'<text x="320" y="22" text-anchor="middle" font-size="13" font-weight="bold">C10-F01 Modelled wheat yield by decade, no purchased fertiliser (Ch1 sect. 9)</text>',
f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="#000"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#000"/>']
for v in range(0,3601,600):
    o.append(f'<line x1="{x0-4}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="#bbb" stroke-dasharray="2 3"/><text x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end">{v}</text>')
for yr in (0,10,20,30):
    o.append(f'<line x1="{X(yr):.1f}" y1="{y1}" x2="{X(yr):.1f}" y2="{y1+4}" stroke="#000"/><text x="{X(yr):.1f}" y="{y1+18}" text-anchor="middle">{yr}</text>')
o.append(f'<text x="{(x0+x1)/2}" y="{y1+34}" text-anchor="middle">Year since inputs stopped (decade means plotted at years 5, 15, 25)</text>')
o.append(f'<text x="22" y="{(y0+y1)/2}" transform="rotate(-90 22 {(y0+y1)/2})" text-anchor="middle">Wheat grain yield, kg per hectare</text>')
o.append(f'<line x1="{x0}" y1="{Y(ref):.1f}" x2="{x1}" y2="{Y(ref):.1f}" stroke="#000" stroke-width="1.5"/><text x="{x1-4}" y="{Y(ref)-5:.1f}" text-anchor="end">N-sufficient reference 3,484 (Alberta 2014 avg, 51.8 bu/ac)</text>')
dash=["","6 3","2 3","10 3 2 3"]; mark=["circle","square","triangle","diamond"]
for i,(k,v) in enumerate(data.items()):
    pts=[(X(5+10*j),Y(val)) for j,val in enumerate(v)]
    o.append('<polyline fill="none" stroke="#000" stroke-width="1.6" stroke-dasharray="%s" points="%s"/>'%(dash[i]," ".join(f"{a:.1f},{b:.1f}" for a,b in pts)))
    for a,b in pts:
        if mark[i]=="circle": o.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="#fff" stroke="#000"/>')
        elif mark[i]=="square": o.append(f'<rect x="{a-4:.1f}" y="{b-4:.1f}" width="8" height="8" fill="#000"/>')
        elif mark[i]=="triangle": o.append(f'<polygon points="{a:.1f},{b-5:.1f} {a-5:.1f},{b+4:.1f} {a+5:.1f},{b+4:.1f}" fill="#fff" stroke="#000"/>')
        else: o.append(f'<polygon points="{a:.1f},{b-5:.1f} {a+5:.1f},{b:.1f} {a:.1f},{b+5:.1f} {a-5:.1f},{b:.1f}" fill="#000"/>')
    ly=388+ (i//2)*18; lx=80+(i%2)*270
    o.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+34}" y2="{ly}" stroke="#000" stroke-width="1.6" stroke-dasharray="{dash[i]}"/><text x="{lx+40}" y="{ly+4}">{k}</text>')
o.append('<text x="80" y="438" font-size="10">Model values, not measurements. Redraw on 1 cm squared paper: 1 cm = 5 years across, 1 cm = 500 kg/ha up.</text></svg>')
open('development/illustrations/C10/C10-F01-wheat-yield-decline-by-rotation.svg','w').write("\n".join(o))
