import math
out="development/illustrations/B07/B07-F02-grass-fire-break-section-and-intensity.svg"
X0,Y0,W,H=480,300,290,220   # chart origin (bottom-left), I 100..30000 log axis, L 0..10 m
def px(i): return X0+W*(math.log10(i)-2)/(math.log10(30000)-2)
def py(l): return Y0-H*l/10
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 400" font-family="sans-serif" font-size="11"><rect width="800" height="400" fill="#fff"/>',
'<text x="400" y="18" text-anchor="middle" font-size="14" font-weight="bold">B07-F02  Grass fire: break plan (left, NOT to scale) and flame length vs intensity (right)</text>']
# plan view
s+=['<rect x="30" y="40" width="330" height="300" fill="none" stroke="#000" stroke-dasharray="6 3"/>',
'<rect x="90" y="100" width="210" height="180" fill="#ddd" stroke="#000"/><text x="195" y="195" text-anchor="middle">(1) settlement</text><text x="195" y="210" text-anchor="middle">houses, stores, thatch</text>',
'<rect x="70" y="80" width="250" height="220" fill="none" stroke="#000" stroke-width="6"/><text x="195" y="75" text-anchor="middle">(2) scraped bare line</text>',
'<rect x="30" y="40" width="330" height="300" fill="none" stroke="#000" stroke-width="1"/><text x="195" y="54" text-anchor="middle">(3) burnt buffer (early burn)</text>',
'<text x="195" y="360" text-anchor="middle">(4) unburnt grass beyond; fire comes from the right</text>',
'<line x1="390" y1="180" x2="345" y2="180" stroke="#000" stroke-width="3"/><polygon points="342,180 355,174 355,186"/><text x="372" y="202" text-anchor="middle">(5) wind</text>',
'<text x="195" y="380" text-anchor="middle" font-size="10">Break width W = k x L, k = 3 assumed (Table 4); W = 9.7 m for L = 3.2 m</text>']
# chart
s+=[f'<line x1="{X0}" y1="{Y0}" x2="{X0+W}" y2="{Y0}" stroke="#000"/><line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y0-H}" stroke="#000"/>']
for l in range(0,11,2): s.append(f'<line x1="{X0-4}" y1="{py(l)}" x2="{X0}" y2="{py(l)}" stroke="#000"/><text x="{X0-8}" y="{py(l)+4}" text-anchor="end">{l}</text>')
for i in (100,300,1000,3000,10000,30000): s.append(f'<line x1="{px(i)}" y1="{Y0}" x2="{px(i)}" y2="{Y0+4}" stroke="#000"/><text x="{px(i)}" y="{Y0+16}" text-anchor="middle">{i}</text>')
pts=[(i,0.0775*i**0.46) for i in [100*10**(k/20*math.log10(300)) for k in range(21)]]
s.append('<polyline fill="none" stroke="#000" stroke-width="2" points="'+' '.join(f'{px(i):.1f},{py(l):.1f}' for i,l in pts)+'"/>')
iex=3348; lex=0.0775*iex**0.46
s.append(f'<circle cx="{px(iex):.1f}" cy="{py(lex):.1f}" r="5" fill="#000"/><text x="{X0+25}" y="{py(lex)-45:.1f}" text-anchor="start">(6) worked example I=3348, L={lex:.2f}</text>')
s.append(f'<text x="{X0+W/2}" y="{Y0+34}" text-anchor="middle">Fireline intensity I (kW/m), log scale</text><text x="{X0-45}" y="{Y0-H/2}" transform="rotate(-90 {X0-45} {Y0-H/2})" text-anchor="middle">Flame length L (m)</text>')
s.append(f'<text x="{X0+W/2}" y="52" text-anchor="middle">L = 0.0775 x I^0.46 (Wilson 1980 erratum)</text></svg>')
open(out,'w').write('\n'.join(s)); print(lex)
