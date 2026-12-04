"""Plates A02-P17, P18. Run: python3 -I review/calc/a02_fertility_make_figures.py (stdlib only; takes numbers from a02_fertility_checks.py by running it)"""
import runpy, io, contextlib
TS="20261204T210000Z"; out="development/illustrations/A02/"
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path("review/calc/a02_fertility_checks.py")
res=g["res"]; budget=g["budget"]; scen=g["scen"]
def head(t,sub,W):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 480" width="{W}" height="480" font-family="sans-serif" font-size="11">','<rect width="100%" height="100%" fill="white"/>',
    f'<text x="{W/2}" y="20" text-anchor="middle" font-size="13" font-weight="bold">{t}</text>',f'<text x="{W/2}" y="36" text-anchor="middle" font-size="10">{sub}</text>']
# ---- P17 N balance by variant: bars (with assumed loss) and hollow bars (product removal only), whiskers low-high
W=820; x0,x1,y0,y1=80,760,70,350; lo,hi=-45,20
Y=lambda v:y1-(v-lo)/(hi-lo)*(y1-y0)
s=head("A02-P17  Nitrogen balance of the five-field rotation (kg N per ha of rotation per year)","Base case; whiskers = low and high scenario. Dark bar includes an ASSUMED 20 kg/ha/yr loss; hollow bar counts only what leaves in the crop.",W)
s.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="black"/>')
for v in range(-40,21,10):
    s.append(f'<line x1="{x0-5}" y1="{Y(v)}" x2="{x1}" y2="{Y(v)}" stroke="{"black" if v==0 else "#ccc"}" stroke-dasharray="{"" if v==0 else "2,3"}"/><text x="{x0-8}" y="{Y(v)+4}" text-anchor="end">{v}</text>')
labels={"A":["A  Vol02 as written","25 t/ha manure; ley ploughed in;","forage for 5 cows not grown here"],
        "B":["B  closed farm","ley cut for hay, 0.9 cow,","4 t/ha manure on potatoes"],
        "C":["C  no animals","ley ploughed in; no manure",""]}
for i,v in enumerate("ABC"):
    cx=x0+110+i*230
    lowv,highv=[res[(v,k)][0]-res[(v,k)][1] for k in("low","high")]
    base=res[(v,"base")][0]-res[(v,"base")][1]
    r0=budget(v,dict(scen["base"],loss=0)); b0=r0[1]-r0[2]
    for dx,val,fill in((-40,base,"#333"),(10,b0,"white")):
        top=min(Y(val),Y(0)); h=abs(Y(val)-Y(0))
        s.append(f'<rect x="{cx+dx}" y="{top:.1f}" width="40" height="{h:.1f}" fill="{fill}" stroke="black"/>')
        ly=(top-4) if val>=0 else (max(top+h,Y(min(lowv,highv)) if dx<0 else 0)+14)
        s.append(f'<text x="{cx+dx+20}" y="{ly:.1f}" text-anchor="middle">{val:+.1f}</text>')
    s.append(f'<line x1="{cx-20}" y1="{Y(min(lowv,highv)):.1f}" x2="{cx-20}" y2="{Y(max(lowv,highv)):.1f}" stroke="black"/><line x1="{cx-26}" y1="{Y(lowv):.1f}" x2="{cx-14}" y2="{Y(lowv):.1f}" stroke="black"/><line x1="{cx-26}" y1="{Y(highv):.1f}" x2="{cx-14}" y2="{Y(highv):.1f}" stroke="black"/>')
    for j,t in enumerate(labels[v]):
        s.append(f'<text x="{cx}" y="{y1+30+j*12}" text-anchor="middle" font-size="{11 if j==0 else 10}" font-weight="{"bold" if j==0 else "normal"}">{t}</text>')
s.append(f'<text transform="translate(20,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Net nitrogen to the soil, kg N/ha/yr</text>')
for i,t in enumerate(["Inputs: legume N (ley 80, pea 54 kg/ha base), manure N at 75 % retention, 5 kg/ha deposition. Outputs: grain, potatoes, hay at the Vol02 per-tonne figures. Most inputs ASSUMED;",
 "only the Swift Current pea figure and the Manitoba manure analysis are from read sources. A deficit is drawn from the soil N reserve (script R7), not a prediction of crop failure.",
 "Computed, not measured. Not specialist-reviewed. Script review/calc/a02_fertility_checks.py R6."]):
    s.append(f'<text x="20" y="{428+i*12}" font-size="10">{t}</text>')
s.append("</svg>"); open(out+f"A02-P17-nitrogen-balance-of-five-field-rotation-by-variant-{TS}.svg","w").write("\n".join(s))
# ---- P18 cows carried vs ley area, with the 1 cow per ha claim
W=820; x0,x1,y0,y1=80,640,70,350
cow_hay=g["cow_hay_stored"]; hay=g["hay_ley"]
X=lambda a:x0+a/6.5*(x1-x0); Yc=lambda c:y1-c/7*(y1-y0)
s=head("A02-P18  How many cows the hay from the ley can winter on a 5 ha rotation","Cows = ley area x hay yield / hay per cow (3.34 t stored, A02 livestock chapter 8.5). Hay yields 2, 3 and 4 t/ha are ASSUMED.",W)
s.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="black"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="black"/>')
for c in range(0,8):
    s.append(f'<line x1="{x0-5}" y1="{Yc(c)}" x2="{x1}" y2="{Yc(c)}" stroke="#ccc" stroke-dasharray="2,3"/><text x="{x0-8}" y="{Yc(c)+4}" text-anchor="end">{c}</text>')
for a in range(0,7):
    s.append(f'<line x1="{X(a)}" y1="{y1}" x2="{X(a)}" y2="{y1+5}" stroke="black"/><text x="{X(a)}" y="{y1+18}" text-anchor="middle">{a}</text>')
s.append(f'<text x="{(x0+x1)/2}" y="{y1+36}" text-anchor="middle">Area of ley cut for hay, ha (the 5 ha rotation has 1 ha)</text>')
s.append(f'<text transform="translate(20,{(y0+y1)/2}) rotate(-90)" text-anchor="middle">Cows wintered on that hay</text>')
for hy,dash,sw in((2,"4,4",1.5),(3,"",2.2),(4,"1,3",1.5)):
    pts=" ".join(f"{X(a):.1f},{Yc(a*hy/cow_hay):.1f}" for a in (0,6))
    s.append(f'<polyline points="{pts}" fill="none" stroke="black" stroke-width="{sw}" stroke-dasharray="{dash}"/>')
    s.append(f'<text x="{X(6)+6:.1f}" y="{Yc(6*hy/cow_hay)+4:.1f}" font-size="10">{hy} t/ha</text>')
# claim: 5 cows
s.append(f'<line x1="{x0}" y1="{Yc(5)}" x2="{x1}" y2="{Yc(5)}" stroke="black" stroke-width="1.5" stroke-dasharray="8,3"/><text x="{x0+6}" y="{Yc(5)-5}" font-size="10">Vol02 s4.2: 1 cow per ha of rotation = 5 cows</text>')
a5=5*cow_hay/hay
s.append(f'<circle cx="{X(a5):.1f}" cy="{Yc(5):.1f}" r="4" fill="black"/><text x="{X(a5)+8:.1f}" y="{Yc(5)+26:.1f}" text-anchor="middle" font-size="10">needs {a5:.1f} ha of ley at 3 t/ha</text>')
s.append(f'<circle cx="{X(1):.1f}" cy="{Yc(hay/cow_hay):.1f}" r="4" fill="white" stroke="black"/><text x="{X(1)+8:.1f}" y="{Yc(hay/cow_hay)+16:.1f}" font-size="10">1 ha of ley: {hay/cow_hay:.2f} cow</text>')
for i,t in enumerate(["The line labelled 3 t/ha is the planning case. Straw, pasture and bought feed would add to it; none is counted here.","Hay per cow includes feeder waste, a 10 % reserve and 5 % storage loss.",
 "Computed, not measured. Not specialist-reviewed. Script review/calc/a02_fertility_checks.py R6."]):
    s.append(f'<text x="20" y="{440+i*12}" font-size="10">{t}</text>')
s.append("</svg>"); open(out+f"A02-P18-cows-carried-by-ley-area-vs-one-cow-per-hectare-{TS}.svg","w").write("\n".join(s))
print("written")
