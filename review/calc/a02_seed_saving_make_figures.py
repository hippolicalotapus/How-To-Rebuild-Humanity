"""Plates A02-P15, P16. Run: python3 -I review/calc/a02_seed_saving_make_figures.py (stdlib only; recomputes from formulas in a02_seed_saving_checks.py)"""
import math
TS="20261204T011109Z"; out="development/illustrations/A02/"
def Phiinv(p):
    lo,hi=-10,10
    for _ in range(200):
        mid=(lo+hi)/2
        if 0.5*(1+math.erf(mid/math.sqrt(2)))<p: lo=mid
        else: hi=mid
    return (lo+hi)/2
# ---------- P15 inbreeding vs year
W,H=820,470; x0,x1,y0,y1=70,610,70,350
T=30
X=lambda t:x0+t/T*(x1-x0); Y=lambda f:y1-f*(y1-y0)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
'<text x="410" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P15  Inbreeding built up by saving seed from a small stand</text>',
'<text x="410" y="36" text-anchor="middle" font-size="10">F = 1 - (1 - 1/(2 Ne))^t, t in years of saving. Ne = effective number of parent plants (equal seed from each plant: Ne = 2N - 1).</text>',
f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="black"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="black"/>']
for f in (0,.1,.25,.5,.75,1):
    s.append(f'<line x1="{x0-5}" y1="{Y(f)}" x2="{x0}" y2="{Y(f)}" stroke="black"/><text x="{x0-8}" y="{Y(f)+4}" text-anchor="end">{f:.2f}</text><line x1="{x0}" y1="{Y(f)}" x2="{x1}" y2="{Y(f)}" stroke="#ccc" stroke-dasharray="2,3"/>')
for t in range(0,T+1,5):
    s.append(f'<line x1="{X(t)}" y1="{y1}" x2="{X(t)}" y2="{y1+5}" stroke="black"/><text x="{X(t)}" y="{y1+18}" text-anchor="middle">{t}</text>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">Years (generations) of saving seed</text>')
s.append(f'<text transform="translate(18,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Inbreeding coefficient F</text>')
sty={5:("black","",""),10:("black","8,4",""),25:("#444","2,3",""),50:("#444","10,3,2,3",""),100:("#777","",""),200:("#777","4,4","")}
for Ne,(col,dash,_) in sty.items():
    pts=[(X(t),Y(1-(1-1/(2*Ne))**t)) for t in range(0,T+1)]
    s.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in pts)}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="{dash}"/>')
    a,b=pts[-1]; s.append(f'<text x="{a+8:.1f}" y="{b+4:.1f}" font-size="10">Ne = {Ne} (F30 = {1-(1-1/(2*Ne))**30:.2f})</text>')
# band at F 0.10 marker
s.append(f'<line x1="{x0}" y1="{Y(.10)}" x2="{x1}" y2="{Y(.10)}" stroke="black" stroke-width="1" stroke-dasharray="1,2"/><text x="{x0+60}" y="{Y(.97)}" font-size="10">Dotted line: F = 0.10, the working planning limit used</text><text x="{x0+60}" y="{Y(.97)+12}" font-size="10">in this chapter (an assumption).</text>')
for i,t in enumerate(["The 0.10 line is a working limit chosen for planning, not a measured threshold for any crop. Cereals that normally self-pollinate lose little vigour to inbreeding;",
 "the curve matters most for rye, brassicas, beet, carrot, onion, squash and for keeping a mixed landrace diverse. Script review/calc/a02_seed_saving_checks.py (S1).",
 "Computed, not measured. Not specialist-reviewed."]):
    s.append(f'<text x="20" y="{H-34+i*12}" font-size="10">{t}</text>')
s.append("</svg>"); open(out+f"A02-P15-inbreeding-vs-years-of-saving-and-effective-size-{TS}.svg","w").write("\n".join(s))
# ---------- P16 seed life vs moisture
W,H=820,470; x0,x1,y0,y1=70,600,70,350
CONST={"A":(9.04,5.18,0.0351,0.000475),"B":(9.42,5.86,0.0329,0.000478)}
Ki=Phiinv(0.99); z=Phiinv(0.85)
def yrs(c,m,t):
    KE,CW,CH,CQ=c; return (Ki-z)*10**(KE-CW*math.log10(m)-CH*t-CQ*t*t)/365.25
lo,hi=math.log10(0.1),math.log10(100)
X=lambda m:x0+(m-9)/(17-9)*(x1-x0); Y=lambda v:y1-(math.log10(v)-lo)/(hi-lo)*(y1-y0)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
'<text x="410" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P16  Years a wheat lot stays above 85 % germination, from 99 %, by grain moisture and store temperature</text>',
'<text x="410" y="36" text-anchor="middle" font-size="10">Ellis-Roberts viability equation, wheat constants: solid = set A (Ellis et al. 2007), dashed = set B (Ellis et al. 1990). Log scale. Moisture as % of fresh weight.</text>',
f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="black"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="black"/>']
for v in (0.1,0.3,1,3,10,30,100):
    s.append(f'<line x1="{x0-5}" y1="{Y(v)}" x2="{x0}" y2="{Y(v)}" stroke="black"/><text x="{x0-8}" y="{Y(v)+4}" text-anchor="end">{v:g}</text><line x1="{x0}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="#ccc" stroke-dasharray="2,3"/>')
for m in range(9,18,1):
    if m<=17: s.append(f'<line x1="{X(m)}" y1="{y1}" x2="{X(m)}" y2="{y1+5}" stroke="black"/><text x="{X(m)}" y="{y1+18}" text-anchor="middle">{m}</text>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">Grain moisture, % of fresh weight</text>')
s.append(f'<text transform="translate(18,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Years from 99 % to 85 % germination</text>')
temps=[(-18,"black"),(0,"#333"),(10,"#666"),(20,"#999")]
for t,col in temps:
    for k,c in CONST.items():
        ms=[9+i*0.25 for i in range(0,33)]
        pts=[(X(m),Y(max(yrs(c,m,t),0.1))) for m in ms if yrs(c,m,t)<=100]
        dash="" if k=="A" else "7,4"
        s.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in pts)}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="{dash}"/>')
    ya=Y(max(yrs(CONST["A"],17,t),0.1)); 
    s.append(f'<text x="{x1+6}" y="{Y(max(yrs(CONST["A"],17,t),0.1))+4:.1f}" font-size="10">{t} C</text>')
# annotation 1-year line
s.append(f'<line x1="{x0}" y1="{Y(1)}" x2="{x1}" y2="{Y(1)}" stroke="black" stroke-width="1"/><text x="{x0+6}" y="{Y(1)-4}" font-size="10">1 year</text>')
for i,t in enumerate(["The two published constant sets differ by a factor of about 1.7 to 2.8 in life (script S6): read the pair as a range. Curves stop at 100 years. Below 0 C the equation is",
 "extrapolated; below about 9-10 % moisture the log-moisture rule stops applying. Damp grain (14 % and over) in a warm house does not last a year.",
 "Script review/calc/a02_seed_saving_checks.py (S6). Constants from a secondary compilation. Computed, not measured."]):
    s.append(f'<text x="20" y="{H-34+i*12}" font-size="10">{t}</text>')
s.append("</svg>"); open(out+f"A02-P16-wheat-seed-life-vs-moisture-and-temperature-{TS}.svg","w").write("\n".join(s))
