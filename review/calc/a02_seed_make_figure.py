"""Generates A02 seed plates. Run: python3 -I review/calc/a02_seed_make_figure.py"""
TS="20261203T200452Z"; out="development/illustrations/A02/"
def rate(p,t,s): return p*t/s/100
# Plate 1: seed rate vs survival
W,H=520,360; x0,y0,x1,y1=70,40,490,300
def X(s): return x0+(s-0.60)/(1.0-0.60)*(x1-x0)
def Y(r): return y1-(r-60)/(200-60)*(y1-y0)
svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">',
'<rect width="100%" height="100%" fill="white"/>',
'<text x="260" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P03  Seed rate vs expected seedling survival (target 250 plants/m2)</text>',
f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="black"/>']
for s in (0.6,0.7,0.8,0.9,1.0):
    svg.append(f'<line x1="{X(s)}" y1="{y1}" x2="{X(s)}" y2="{y1+5}" stroke="black"/><text x="{X(s)}" y="{y1+18}" text-anchor="middle">{s:.1f}</text>')
for r in (60,100,140,180):
    svg.append(f'<line x1="{x0-5}" y1="{Y(r)}" x2="{x0}" y2="{Y(r)}" stroke="black"/><text x="{x0-8}" y="{Y(r)+4}" text-anchor="end">{r}</text><line x1="{x0}" y1="{Y(r)}" x2="{x1}" y2="{Y(r)}" stroke="#bbb" stroke-dasharray="2,3"/>')
dash={31:"",35:"6,3",38:"2,2"}
for t,d in dash.items():
    pts=" ".join(f"{X(s/100)},{Y(rate(250,t,s/100))}" for s in range(60,101,2))
    svg.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="1.6" stroke-dasharray="{d}"/>')
    k=list(dash).index(t); svg.append(f'<line x1="{x1-130}" y1="{y0+14+k*16}" x2="{x1-95}" y2="{y0+14+k*16}" stroke="black" stroke-width="1.6" stroke-dasharray="{d}"/><text x="{x1-90}" y="{y0+18+k*16}">TKW {t} g</text>')
svg.append(f'<text x="{(x0+x1)/2}" y="{H-30}" text-anchor="middle">Expected seedling survival (germination minus field loss), decimal</text>')
svg.append(f'<text transform="translate(18,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Seed rate, kg per hectare</text>')
svg.append(f'<text x="{x0}" y="{H-14}" font-size="10">rate = plants/m2 x TKW(g) / survival / 100 (Alberta Agdex 100/22-1).</text><text x="{x0}" y="{H-3}" font-size="10">Computed, not measured. Lines: TKW 31, 35, 38 g.</text></svg>')
open(out+f"A02-P03-seed-rate-vs-survival-{TS}.svg","w").write("\n".join(svg))
# Plate 2: tarp calibration layout
W,H=520,300
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 300" width="520" height="300" font-family="sans-serif" font-size="11">',
'<rect width="100%" height="100%" fill="white"/>',
'<text x="260" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P04  Tray test across a broadcast swath (plan view)</text>',
'<rect x="60" y="50" width="400" height="150" fill="none" stroke="black"/>']
for i in range(10):
    x=70+i*39
    s.append(f'<rect x="{x}" y="105" width="30" height="40" fill="none" stroke="black" stroke-width="1.4"/><text x="{x+15}" y="129" text-anchor="middle">{i+1}</text>')
s+=['<line x1="60" y1="225" x2="460" y2="225" stroke="black"/><line x1="60" y1="219" x2="60" y2="231" stroke="black"/><line x1="460" y1="219" x2="460" y2="231" stroke="black"/>',
'<text x="260" y="243" text-anchor="middle">Swath width w = 3.0 m (10 trays, centre line of walker between 5 and 6)</text>',
'<text x="260" y="70" text-anchor="middle">walk direction (run length 10 m, trays at mid-length)</text>',
'<line x1="190" y1="80" x2="330" y2="80" stroke="black"/><polygon points="330,76 338,80 330,84" fill="black"/>',
'<text x="260" y="170" text-anchor="middle">Tray 0.1 m2 each. Weigh seed per tray; CV = 100 x SD / mean</text>',
'<text x="60" y="275">Schematic, not to scale. Dimensions are the worked example of chapter section 8.6.</text></svg>']
open(out+f"A02-P04-tray-test-layout-{TS}.svg","w").write("\n".join(s))
