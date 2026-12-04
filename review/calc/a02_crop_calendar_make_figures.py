"""Generates A02 plates P13, P14 from review/calc/a02_crop_calendar_fig_data.json (written by a02_crop_calendar_checks.py).
Run: python3 -I review/calc/a02_crop_calendar_make_figures.py"""
import json,datetime
TS="20261204T001006Z"; out="development/illustrations/A02/"
d=json.load(open("review/calc/a02_crop_calendar_fig_data.json"))
def lab(doy): return (datetime.date(2001,1,1)+datetime.timedelta(days=int(doy)-1)).strftime("%b %d")
SOWD={"Apr 25":115,"May 5":125,"May 15":135,"May 25":145,"Jun 5":156}
# ---- P13
W,H=820,440; x0,x1,y0,y1=70,590,60,330
X=lambda v:x0+(v-110)/(160-110)*(x1-x0); Y=lambda p:y1-p*(y1-y0)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
'<text x="410" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P13  Chance a crop is mature, with a 7-day dry-down margin, before the first 0 C fall frost</text>',
'<text x="410" y="36" text-anchor="middle" font-size="10">Illustrative central-Alberta-like simulated climate (20,000 years), not a station record. Solid: source GDD. Dashed: published-days anchor.</text>',
f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="black"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="black"/>']
for p in (0,.25,.5,.75,1):
    s.append(f'<line x1="{x0-5}" y1="{Y(p)}" x2="{x0}" y2="{Y(p)}" stroke="black"/><text x="{x0-8}" y="{Y(p)+4}" text-anchor="end">{int(p*100)}%</text><line x1="{x0}" y1="{Y(p)}" x2="{x1}" y2="{Y(p)}" stroke="#ccc" stroke-dasharray="2,3"/>')
for n,v in SOWD.items():
    s.append(f'<line x1="{X(v)}" y1="{y1}" x2="{X(v)}" y2="{y1+5}" stroke="black"/><text x="{X(v)}" y="{y1+18}" text-anchor="middle">{n}</text>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">Sowing date</text>')
sty={("S","Barley"):("black","","o"),("P","Barley"):("black","6,4","o"),("S","Spring wheat"):("#555","","s"),("P","Spring wheat"):("#555","6,4","s")}
for (case,cn),(col,dash,mk) in sty.items():
    pts=[(X(sd),Y(d["tab"][f"{case}|{cn}|{n}"][0])) for n,sd in SOWD.items()]
    s.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in pts)}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="{dash}"/>')
    for a,b in pts:
        s.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3.5" fill="{"white" if mk=="o" else col}" stroke="{col}"/>')
# direct labels at right end
ends={("P","Barley"):"Barley, anchored",("S","Barley"):"Barley, source GDD",("P","Spring wheat"):"Wheat, anchored",("S","Spring wheat"):"Wheat, source GDD"}
for k,t in ends.items():
    yv=d["tab"][f"{k[0]}|{k[1]}|Jun 5"][0]
    off={"Wheat, anchored":-6,"Barley, source GDD":9}.get(t,0)
    s.append(f'<text x="{X(156)+10}" y="{Y(yv)+4+off}" font-size="10">{t} ({yv*100:.0f}%)</text>')
for i,t in enumerate(["Source GDD = midpoint of the Saskatchewan stage-8.9 range (base 0 C, counted from seeding). Anchored = requirement tuned so the median days from a",
 "May 15 sowing equal the mean of the Vol02 Ch2 s2.1 and Manitoba Table 1 midpoints. The truth is unknown: plan between the two. Open circles barley, filled circles wheat.",
 "Script review/calc/a02_crop_calendar_checks.py (C5). Not field-tested. Not specialist-reviewed."]):
    s.append(f'<text x="20" y="{H-34+i*12}" font-size="10">{t}</text>')
s.append("</svg>")
open(out+f"A02-P13-chance-of-maturing-before-frost-vs-sowing-date-{TS}.svg","w").write("\n".join(s))
# ---- P14
W,H=820,440; x0,x1,y0,y1=70,590,60,330
dm,dM=210,300   # Jul 29 .. Oct 27
X=lambda v:x0+(v-110)/(160-110)*(x1-x0); Y=lambda v:y1-(v-dm)/(dM-dm)*(y1-y0)
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
'<text x="410" y="20" text-anchor="middle" font-size="13" font-weight="bold">A02-P14  Median maturity date of spring wheat against sowing date, and when the first frost comes</text>',
'<text x="410" y="36" text-anchor="middle" font-size="10">Same simulated climate as P13. Steeper line = each day of sowing delay costs more days at harvest.</text>',
f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="black"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="black"/>']
for v in (213,227,244,258,274,288):   # Aug1 Aug15 Sep1 Sep15 Oct1 Oct15
    s.append(f'<line x1="{x0-5}" y1="{Y(v)}" x2="{x0}" y2="{Y(v)}" stroke="black"/><text x="{x0-8}" y="{Y(v)+4}" text-anchor="end">{lab(v)}</text><line x1="{x0}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="#ddd" stroke-dasharray="2,3"/>')
for n,v in SOWD.items():
    s.append(f'<line x1="{X(v)}" y1="{y1}" x2="{X(v)}" y2="{y1+5}" stroke="black"/><text x="{X(v)}" y="{y1+18}" text-anchor="middle">{n}</text>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">Sowing date</text>')
for q,dash,t in (("50","","first 0 C frost: median"),("25","7,4","1 year in 4 earlier"),("10","2,3","1 year in 10 earlier")):
    v=d["ff0q"][q]
    s.append(f'<line x1="{x0}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="black" stroke-width="1.5" stroke-dasharray="{dash}"/><text x="{x1+4}" y="{Y(v)+4}" font-size="10">{t} ({lab(v)})</text>')
for case,col,dash,t in (("S","black","","source GDD"),("P","#555","6,4","anchored")):
    pts=[(X(a),Y(b)) for a,b,_ in d["curve"][f"{case}|Spring wheat"] if b is not None and dm<=b<=dM]
    s.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in pts)}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="{dash}"/>')
    a,b=pts[0]; s.append(f'<text x="{a+6}" y="{b+(18 if case=="S" else 16)}" font-size="10">wheat, {t}</text>')
for i,t in enumerate(["Where a maturity line is above a frost line, the median crop is still green when that frost arrives. Maturity is the stage-8.9 GDD point;",
 "add 7 d for dry-down. Script review/calc/a02_crop_calendar_checks.py (C4, C5). Not field-tested. Not specialist-reviewed."]):
    s.append(f'<text x="20" y="{H-22+i*12}" font-size="10">{t}</text>')
s.append("</svg>")
open(out+f"A02-P14-wheat-maturity-date-vs-sowing-date-and-frost-{TS}.svg","w").write("\n".join(s))
