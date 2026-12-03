"""D06-F01: plants needed to keep an allele (freq q) with 95% probability, outcrossing vs selfing. Run from repo root."""
import math,os
W,H=640,420; x0,y0,x1,y1=70,360,600,50
X=lambda q:x0+(x1-x0)*(q-0.01)/0.19; Y=lambda n:y0-(y0-y1)*n/160.0
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">','<rect width="100%" height="100%" fill="white"/>',
'<text x="320" y="22" text-anchor="middle" font-size="14" font-weight="bold">D06-F01  Plants to sample to keep an allele with 95 % probability</text>',
f'<rect x="{x0}" y="{y1}" width="{x1-x0}" height="{y0-y1}" fill="none" stroke="black"/>']
for q in (0.01,0.05,0.10,0.15,0.20):
    o.append(f'<line x1="{X(q)}" y1="{y0}" x2="{X(q)}" y2="{y0+5}" stroke="black"/><text x="{X(q)}" y="{y0+20}" text-anchor="middle">{q:.2f}</text>')
for v in range(0,161,20):
    o.append(f'<line x1="{x0}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="#bbb" stroke-dasharray="2,3"/><text x="{x0-8}" y="{Y(v)+4}" text-anchor="end">{v}</text>')
o.append('<text x="335" y="395" text-anchor="middle">Allele frequency in the source population, q</text>')
o.append('<text transform="translate(20,205) rotate(-90)" text-anchor="middle">Plants to sample, N</text>')
for i,(k,d,lab) in enumerate([(1,"","Selfing crop (1 effective gamete per plant)"),(2,"8,4","Outcrossing crop (2 gametes per plant)")]):
    pts=[f"{X(q):.1f},{Y(math.log(0.05)/math.log(1-q)/k):.1f}" for q in [0.01+j*0.005 for j in range(39)] if math.log(0.05)/math.log(1-q)/k<=160]
    o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="black" stroke-width="2" stroke-dasharray="{d}"/>')
    o.append(f'<line x1="330" y1="{70+16*i}" x2="370" y2="{70+16*i}" stroke="black" stroke-width="2" stroke-dasharray="{d}"/><text x="378" y="{74+16*i}">{lab}</text>')
o.append('<text x="335" y="410" text-anchor="middle" font-size="10">N = ln(0.05)/(k ln(1-q)), k=1 or 2. At q=0.05: 59 selfers, 30 outcrossers. Curves clipped at N=160 (selfing curve starts at q about 0.019).</text></svg>')
os.makedirs("development/illustrations/D06",exist_ok=True)
open("development/illustrations/D06/D06-F01-plants-to-sample-vs-allele-frequency.svg","w").write("\n".join(o))
