# Plate A10-P06: seed rate ranges, Vol10 table (hand-broadcast) vs Alberta formula (drilled), g/m2
rows=[("Wheat",15,20,9.1,11.2),("Barley",15,25,9.9,12.4),("Oats",12,20,8.8,13.2),("Fall rye",12,18,8.8,10.3),("Field peas",25,35,11.0,26.5),("Flax",4,6,2.1,2.7)]
W,H=720,430; x0,x1=130,690; sc=(x1-x0)/40
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
'<defs><pattern id="h" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6L6 0" stroke="#000" stroke-width="1"/></pattern></defs>',
f'<rect width="{W}" height="{H}" fill="#fff"/>',
'<text x="20" y="22" font-size="14" font-weight="bold">A10-P06  Seed rate, g per m2: Vol10 table vs Alberta formula</text>',
'<text x="20" y="40">1 g/m2 = 10 kg/ha. Alberta: plants/m2 x TKW / survival(0.85) / 100 (kg/ha). Draft, calculation-checked.</text>']
for g in range(0,41,5):
    x=x0+g*sc; s.append(f'<line x1="{x}" y1="60" x2="{x}" y2="340" stroke="#999" stroke-dasharray="2,3"/><text x="{x-6}" y="358">{g}</text>')
s.append(f'<text x="{x0+220}" y="378">grams of seed per square metre</text>')
for i,(n,a,b,c,d) in enumerate(rows):
    y=70+i*44
    s.append(f'<text x="20" y="{y+22}">{n}</text>')
    s.append(f'<rect x="{x0+a*sc}" y="{y}" width="{(b-a)*sc}" height="14" fill="#000"/>')
    s.append(f'<rect x="{x0+c*sc}" y="{y+18}" width="{(d-c)*sc}" height="14" fill="url(#h)" stroke="#000"/>')
s.append('<rect x="130" y="395" width="24" height="12" fill="#000"/><text x="160" y="406">Vol10 s9.1 (hand-broadcast)</text>')
s.append('<rect x="360" y="395" width="24" height="12" fill="url(#h)" stroke="#000"/><text x="390" y="406">Alberta formula (drilled, 85 % survival)</text>')
s.append('</svg>')
open('development/illustrations/A10/A10-P06-seed-rate-vol10-vs-alberta-20261205T140000Z.svg','w').write('\n'.join(s))
