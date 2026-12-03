# A05-F04 energy retained vs yield; fixed axes
W,H=700,430; x0,y0,x1,y1=80,360,660,60
def X(v): return x0+(x1-x0)*v/35.0
def Y(v): return y0-(y0-y1)*v/60.0
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
'<title>A05-F04 Share of the wood energy kept in charcoal against mass yield</title>',
f'<rect width="{W}" height="{H}" fill="#fff"/>',
'<text x="20" y="24" font-size="14">A05-F04 Energy kept in the charcoal vs mass yield (oven-dry wood 18.5 MJ/kg, charcoal 29 MJ/kg)</text>']
for v in range(0,36,5):
    s.append(f'<path d="M{X(v)} {y0} V{y1}" stroke="#bbb" stroke-width="0.7"/><text x="{X(v)-8}" y="{y0+16}">{v}</text>')
for v in range(0,61,10):
    s.append(f'<path d="M{x0} {Y(v)} H{x1}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-30}" y="{Y(v)+4}">{v}</text>')
s.append(f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="#000" stroke-width="1.5"/>')
pts=" ".join(f"{X(y)},{Y(y*29/18.5)}" for y in range(0,36))
s.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2.5"/>')
# bands
s.append(f'<rect x="{X(10)}" y="{y1}" width="{X(20)-X(10)}" height="{y0-y1}" fill="#000" fill-opacity="0.08"/>')
s.append(f'<rect x="{X(20)}" y="{y1}" width="{X(30)-X(20)}" height="{y0-y1}" fill="none" stroke="#000" stroke-dasharray="5 4"/>')
s.append(f'<text x="{X(10)+4}" y="{y1+14}">mound / pit 10-20</text><text x="{X(20)+4}" y="{y1+28}">drum 20-30</text>')
for y in (10,15,20,25,30):
    e=y*29/18.5
    s.append(f'<circle cx="{X(y)}" cy="{Y(e)}" r="4" fill="#fff" stroke="#000" stroke-width="2"/><text x="{X(y)+6}" y="{Y(e)+16}">{e:.1f}</text>')
s.append(f'<text x="{(x0+x1)/2-120}" y="{y0+28}">charcoal yield, % of oven-dry wood mass</text>')
s.append(f'<text transform="translate(26,{(y0+y1)/2+90}) rotate(-90)">energy kept in charcoal, % of wood energy</text>')
s.append('<text x="90" y="410">Line: energy kept = yield x 29 / 18.5. The rest leaves as gas, tar and steam.</text><text x="90" y="424">Values shown are percent. Source: review/calc/A05_charcoal_calc.py, section 2.</text>')
s.append('</svg>')
open('/home/claude/how-to-rebuild-humanity/development/illustrations/A05/A05-F04-charcoal-energy-kept-vs-yield.svg','w').write("\n".join(s))
