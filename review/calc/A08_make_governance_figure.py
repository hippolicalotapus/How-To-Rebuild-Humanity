"""Make A08-F03: one speaking round at 2.5 min per person vs group size, with 90-min meeting line."""
ns=[10,20,30,40,50,75,100,150]
W,H=760,520; x0,x1,y0,y1=90,730,440,70; ymax=400.0
def X(i): return x0+30+i*(x1-x0-60)/(len(ns)-1)
def Y(v): return y0-(y0-y1)*v/ymax
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif" font-size="13" fill="#000">','<rect width="760" height="520" fill="#fff"/>',
'<text x="380" y="24" text-anchor="middle" font-size="16" font-weight="bold">Figure A08-F03. Time for ONE speaking round at 2.5 minutes per person</text>',
'<text x="380" y="42" text-anchor="middle" font-size="12">Minutes = 2.5 x n. Read values from Table 1 in the chapter. Axes fixed 0-400 min.</text>']
for v in range(0,401,100):
    o.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end">{v}</text>')
o.append(f'<line x1="{x0}" y1="{y1}" x2="{x0}" y2="{y0}" stroke="#000" stroke-width="1.5"/><line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#000" stroke-width="1.5"/>')
bw=30
for i,n in enumerate(ns):
    v=2.5*n; x=X(i)
    o.append(f'<rect x="{x-bw/2:.1f}" y="{Y(v):.1f}" width="{bw}" height="{y0-Y(v):.1f}" fill="#ddd" stroke="#000" stroke-width="1"/>')
    o.append(f'<text x="{x:.1f}" y="{y0+18}" text-anchor="middle">{n}</text>')
    o.append(f'<text x="{x:.1f}" y="{Y(v)-5:.1f}" text-anchor="middle" font-size="11" stroke="#fff" stroke-width="3" paint-order="stroke">{v:g}</text>')
yl=Y(90)
o.append(f'<line x1="{x0}" y1="{yl:.1f}" x2="{x1}" y2="{yl:.1f}" stroke="#000" stroke-width="2" stroke-dasharray="8 4"/>')
o.append(f'<text x="{x0+8}" y="{yl-6:.1f}" font-size="12" font-weight="bold">90-minute weekly meeting (whole agenda)</text>')
o.append(f'<text x="{(x0+x1)/2}" y="{y0+42}" text-anchor="middle">Number of people in the meeting (n)</text>')
o.append(f'<text transform="translate(22 {(y0+y1)/2}) rotate(-90)" text-anchor="middle">Minutes for one round, 2.5 min each</text>')
o.append(f'<text x="{x1}" y="{y1+6}" text-anchor="end" font-size="12">Above the dashed line a single round uses up the meeting.</text>')
o.append('</svg>')
open('development/illustrations/A08/A08-F03-speaking-round-time.svg','w').write('\n'.join(o))
