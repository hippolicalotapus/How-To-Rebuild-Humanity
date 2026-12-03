"""Makes A07-F07 (archive redundancy graph) and A07-F08 (daybook and check-digit form). Monochrome SVG."""
import math
out="development/illustrations/A07/"
def pall(L,k,b): return 1-(1-b*L)*(1-((1-b)*L)**k)
# F07 graph: x copies 1..6, y log10 from 1 to 0.005
W,Hh=640,440; x0,x1,y0,y1=80,590,60,360
def X(k): return x0+(k-1)*(x1-x0)/5
def Y(p): return y0+(math.log10(1)-math.log10(p))/(math.log10(1)-math.log10(0.005))*(y1-y0)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" font-family="sans-serif" font-size="12">',
 '<rect width="100%" height="100%" fill="white"/>',
 '<text x="320" y="24" text-anchor="middle" font-size="15" font-weight="bold">F07  Chance that every copy of a record is lost (per-copy loss L = 0.2 over the period)</text>',
 '<text x="320" y="42" text-anchor="middle">Assumed common-cause shares; computed by review/calc/A07_ch6_make_figures.py. Not measured.</text>']
for p in (1,0.5,0.2,0.1,0.05,0.02,0.01,0.005):
    y=Y(p); s.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="#bbb"/><text x="{x0-6}" y="{y+4:.1f}" text-anchor="end">{p}</text>')
for k in range(1,7):
    s.append(f'<line x1="{X(k):.1f}" y1="{y0}" x2="{X(k):.1f}" y2="{y1}" stroke="#ddd"/><text x="{X(k):.1f}" y="{y1+16}" text-anchor="middle">{k}</text>')
s.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="black"/>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">Number of copies kept (k)</text>')
s.append(f'<text transform="translate(22,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">P(all copies lost), log scale</text>')
sty=[("Same room (b = 0.9)","","square"),("Separate buildings (b = 0.3)","6,3","circle"),("Separate settlements (b = 0.05)","2,3","tri")]
for i,((nm,dash,mk),b) in enumerate(zip(sty,(0.9,0.3,0.05))):
    pts=[(X(k),Y(pall(0.2,k,b))) for k in range(1,7)]
    s.append(f'<polyline fill="none" stroke="black" stroke-width="2" stroke-dasharray="{dash}" points="'+" ".join(f"{a:.1f},{c:.1f}" for a,c in pts)+'"/>')
    for a,c in pts:
        if mk=="square": s.append(f'<rect x="{a-4:.1f}" y="{c-4:.1f}" width="8" height="8" fill="white" stroke="black"/>')
        elif mk=="circle": s.append(f'<circle cx="{a:.1f}" cy="{c:.1f}" r="4.5" fill="black"/>')
        else: s.append(f'<polygon points="{a:.1f},{c-5:.1f} {a-5:.1f},{c+4:.1f} {a+5:.1f},{c+4:.1f}" fill="white" stroke="black"/>')
    ly=84+i*18
    s.append(f'<line x1="300" y1="{ly}" x2="335" y2="{ly}" stroke="black" stroke-width="2" stroke-dasharray="{dash}"/><text x="342" y="{ly+4}">{nm}</text>')
s.append(f'<text x="320" y="{Hh-14}" text-anchor="middle">Reading: P = b L + ((1-b) L)^k. Past 3 copies the common-cause floor b L decides the result.</text></svg>')
open(out+"A07-F07-archive-copies-common-cause.svg","w").write("\n".join(s))

# F08 form
s=['<svg xmlns="http://www.w3.org/2000/svg" width="680" height="470" viewBox="0 0 680 470" font-family="sans-serif" font-size="12">',
'<rect width="100%" height="100%" fill="white"/>',
'<text x="340" y="22" text-anchor="middle" font-size="15" font-weight="bold">F08  Daybook page with carried balance and entry numbers with a check digit</text>',
'<text x="340" y="40" text-anchor="middle">Not to scale. Fill in with ink; strike through, never erase. Units on every line.</text>']
cols=[("Entry no.",60),("Date",60),("What",150),("From / to",100),("In",65),("Out",65),("Balance",70)]
x=20; xs=[]
for n,w in cols: xs.append((x,w,n)); x+=w
s.append('<rect x="20" y="56" width="%d" height="250" fill="none" stroke="black" stroke-width="1.5"/>'%(x-20))
for xx,w,n in xs:
    s.append(f'<text x="{xx+w/2}" y="74" text-anchor="middle" font-weight="bold">{n}</text>')
    s.append(f'<line x1="{xx}" y1="56" x2="{xx}" y2="306" stroke="black"/>')
s.append(f'<line x1="20" y1="82" x2="{x}" y2="82" stroke="black"/>')
rows=[("4103-3","12","Barley seed","M. Lee","20 kg","","20 kg"),("4104-1","15","Barley sown","field 2","","15 kg","5 kg"),("4105-X","40","Flour","J. Ng","","5 kg","0 kg")]
for i,r in enumerate(rows):
    y=100+i*24
    for (xx,w,n),v in zip(xs,r): s.append(f'<text x="{xx+4}" y="{y}">{v}</text>')
    s.append(f'<line x1="20" y1="{y+8}" x2="{x}" y2="{y+8}" stroke="#999"/>')
for i in range(3,9):
    y=100+i*24; s.append(f'<line x1="20" y1="{y+8}" x2="{x}" y2="{y+8}" stroke="#999"/>')
s.append(f'<text x="24" y="{330}" >Month end: opening + in - out = closing.   Opening ____   In ____   Out ____   Closing ____   Last balance ____   Match? Y / N</text>')
s.append('<rect x="20" y="346" width="640" height="110" fill="none" stroke="black"/>')
for i,t in enumerate(["Entry-number check digit (weights 5, 4, 3, 2 from the left for a 4-digit number):",
 "Example 4103: 4x5 + 1x4 + 0x3 + 3x2 = 30.  30 mod 11 = 8.  Check = 11 - 8 = 3.  Write 4103-3.",
 "If the check works out to 10, write X.  If the sum is a multiple of 11, the check is 0.",
 "To test a written number 41033: weights 5, 4, 3, 2, 1 (check digit weight 1) must total a multiple of 11 (33).",
 "Catches every single wrong digit and every swapped pair (measured on all 4-digit numbers, script T9)."]):
    s.append(f'<text x="30" y="{368+i*18}">{t}</text>')
s.append('</svg>')
open(out+"A07-F08-daybook-and-check-digit-form.svg","w").write("\n".join(s))
