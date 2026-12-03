"""A10 Ch1 supplement: alarm-code confusability (Levenshtein on L/S/C strings) and SVG figures P02, P03.
Run: python3 a10_ch1_alarm_code_and_figures.py <svg_outdir> <timestamp>   (stdlib only)"""
import sys, itertools
outdir, ts = sys.argv[1], sys.argv[2]
# Vol10 Part 32.4 code. S=short, L=long, C=continuous (treated as a run of 6 L). Repeat unit only.
codes={"assemble":"L","help":"SSS","evacuate/emergency":"CCCCCC","fire":"LLL","flood":"SSL","strangers":"LLS","lost beacon":"S","all clear":"LLLL"}
def lev(a,b):
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        p,d[0]=d[0],i
        for j,cb in enumerate(b,1):
            p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(ca!=cb))
    return d[-1]
print("pairwise Levenshtein distance between repeat units (<=1 flagged):")
for (a,x),(b,y) in itertools.combinations(codes.items(),2):
    dd=lev(x,y)
    if dd<=1: print(f" {a} ({x}) vs {b} ({y}): distance {dd}  <-- one beat apart")
print("distance of all-clear candidates to every other code (min):")
others=[v for k,v in codes.items() if k!="all clear"]
for cand in ("LLLL","LSLS","LSL","SLSL","LLSS","SSLL","LSSL"):
    print(f" {cand}: min distance {min(lev(cand,o) for o in others)}")
# approx durations: short 0.5 s, long 1.5 s, gap 0.5 s
def dur(s): return sum(0.5 if c=="S" else 1.5 for c in s)+0.5*(len(s)-1)
for k,v in codes.items():
    if v!="CCCCCC": print(f" {k}: {v} lasts {dur(v):.1f} s per repeat")

def head(w,h,title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="12">\n'
            f'<rect width="100%" height="100%" fill="white"/>\n<text x="{w/2}" y="22" text-anchor="middle" font-size="14" font-weight="bold">{title}</text>\n')
# P02: teams needed vs share ploughed in spring, 28 ha
x0,x1,y0,y1=70,600,380,60
def X(p): return x0+(p-0.3)/(1.0-0.3)*(x1-x0)
ymax=8.0
def Y(v): return y0-(v/ymax)*(y0-y1)
svg=head(640,490,"A10-P02 Teams needed to sow 28 ha, by share of ploughing left to spring")
for v in range(0,9):
    svg+=f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="#ccc"/><text x="{x0-6}" y="{Y(v)+4:.1f}" text-anchor="end">{v}</text>\n'
for p in (.3,.5,.7,1.0):
    svg+=f'<line x1="{X(p):.1f}" y1="{y1}" x2="{X(p):.1f}" y2="{y0}" stroke="#eee"/><text x="{X(p):.1f}" y="{y0+16}" text-anchor="middle">{int(p*100)} %</text>\n'
series=[("10.8 workable days (short window)",10.8,"none","#000"),("15.6 days (long window, Sundays off, 26 d x 0.6)",15.6,"6,3","#000"),("18.5 days (Vol10 as printed)",18.5,"2,3","#000")]
ps=[.3,.5,.7,1.0]
ly=100
for name,days,dash,col in series:
    pts=" ".join(f"{X(p):.1f},{Y(28*(0.4+2.5*p)/days):.1f}" for p in ps)
    svg+=f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="{dash if dash!="none" else ""}"/>\n'
    for p in ps:
        v=28*(0.4+2.5*p)/days
        svg+=f'<circle cx="{X(p):.1f}" cy="{Y(v):.1f}" r="3" fill="{col}"/><text x="{X(p)+5:.1f}" y="{Y(v)-5:.1f}" font-size="10">{v:.1f}</text>\n'
svg+=f'<line x1="{x0}" y1="{Y(2)}" x2="{x1}" y2="{Y(2)}" stroke="#000" stroke-width="1"/><text x="{x1-4}" y="{Y(2)-4:.1f}" text-anchor="end" font-size="11">model village holds 2 teams (4 horses)</text>\n'
svg+=f'<text x="{(x0+x1)/2}" y="{y0+34}" text-anchor="middle">Share of ploughing left to spring (p)</text><text transform="translate(18,220) rotate(-90)" text-anchor="middle">Teams (2 horses) needed</text>\n'
for i,(name,_,dash,col) in enumerate(series):
    yy=420+i*0  # legend in one row group below
svg+='<g font-size="11">'
for i,(name,_,dash,col) in enumerate(series):
    svg+=f'<line x1="70" y1="{436+i*14}" x2="110" y2="{436+i*14}" stroke="#000" stroke-width="2" stroke-dasharray="{dash if dash!="none" else ""}"/><text x="116" y="{440+i*14}">{name}</text>'
svg+='</g>\n<text x="630" y="485" text-anchor="end" font-size="9">Teams = 28 x (0.4 + 2.5 p) / workable days. Source of the formula: Vol10 Ch1 Part 34 (V8C4 p4 s32.1). Draft.</text>\n</svg>\n'
open(f"{outdir}/A10-P02-spring-teams-vs-window-{ts}.svg","w").write(svg)

# P03: wood stack required on the first of each month
share=[("Oct",8),("Nov",14),("Dec",19),("Jan",22),("Feb",17),("Mar",13),("Apr",7)]
rem=[];r=100
for m,s in share: rem.append((m,r)); r-=s
svg=head(640,440,"A10-P03 Wood still needed in the stack on the 1st of each month (% of season total)")
bx0,by0,bh,bw=70,370,280,50
for v in range(0,101,20):
    yy=by0-v/100*bh
    svg+=f'<line x1="{bx0}" y1="{yy}" x2="600" y2="{yy}" stroke="#ccc"/><text x="{bx0-6}" y="{yy+4}" text-anchor="end">{v}</text>\n'
for i,(m,v) in enumerate(rem):
    x=bx0+15+i*75; h=v/100*bh
    svg+=f'<rect x="{x}" y="{by0-h:.1f}" width="{bw}" height="{h:.1f}" fill="#bbb" stroke="#000"/><text x="{x+bw/2}" y="{by0-h-5:.1f}" text-anchor="middle">{v} %</text><text x="{x+bw/2}" y="{by0+16}" text-anchor="middle">1 {m}</text>\n'
yy=by0-0.5*bh
svg+=f'<line x1="{bx0}" y1="{yy}" x2="600" y2="{yy}" stroke="#000" stroke-width="2" stroke-dasharray="6,3"/><text x="598" y="{yy-5}" text-anchor="end" font-size="11">50 % (Vol10 trigger for rationing on 1 Jan)</text>\n'
svg+=f'<text x="{bx0+15+3*75+bw/2}" y="{by0-0.59*bh-24:.1f}" text-anchor="middle" font-size="11" font-weight="bold">needed: 59 %</text>\n'
svg+='<text x="320" y="410" text-anchor="middle">Monthly shares 8, 14, 19, 22, 17, 13, 7 % (Vol10 Ch1 Part 17.3). Remaining = 100 % less shares already burned. Draft.</text>\n</svg>\n'
open(f"{outdir}/A10-P03-wood-stack-needed-by-month-{ts}.svg","w").write(svg)
print("figures written")
