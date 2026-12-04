"""A08-F13..F15 monochrome SVGs for Ch1B. Run from repo root."""
from math import sqrt
D='development/illustrations/A08/'
def head(W,H,title,sub):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif" font-size="13" fill="#000">',f'<rect width="{W}" height="{H}" fill="#fff"/>',
    f'<text x="{W/2}" y="24" text-anchor="middle" font-size="16" font-weight="bold">{title}</text>',f'<text x="{W/2}" y="43" text-anchor="middle" font-size="12">{sub}</text>']
def halo(x,y,t,anchor="start",size=12,bold=False):
    w=' font-weight="bold"' if bold else ''
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}"{w} stroke="#fff" stroke-width="3" paint-order="stroke">{t}</text>'
# F13: smallest faction vs others turnout
W,H=760,520; x0,x1,y0,y1=90,720,440,80
o=head(W,H,'Figure A08-F13. Smallest faction that can force a recall','Faction attends in full; everyone else attends at rate a. Removal needs yes votes of the stated share of votes cast.')
X=lambda a:x0+(x1-x0)*a; Y=lambda f:y0-(y0-y1)*f
for f in (0,0.2,0.4,0.6,0.8,1.0):
    o.append(f'<line x1="{x0}" y1="{Y(f):.1f}" x2="{x1}" y2="{Y(f):.1f}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-8}" y="{Y(f)+4:.1f}" text-anchor="end">{int(f*100)}%</text>')
for a in (0,0.25,0.5,0.75,1.0):
    o.append(f'<text x="{X(a):.1f}" y="{y0+18}" text-anchor="middle">{a:g}</text>')
o.append(f'<line x1="{x0}" y1="{y1}" x2="{x0}" y2="{y0}" stroke="#000" stroke-width="1.5"/><line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#000" stroke-width="1.5"/>')
pts=lambda fn:' '.join(f'{X(a/100):.1f},{Y(fn(a/100)):.1f}' for a in range(0,101,2))
o.append(f'<polyline points="{pts(lambda a:2*a/(1+2*a))}" fill="none" stroke="#000" stroke-width="2.5"/>')
o.append(f'<polyline points="{pts(lambda a:a/(1+a))}" fill="none" stroke="#000" stroke-width="2.5" stroke-dasharray="9 5"/>')
o.append(f'<line x1="{x0}" y1="{Y(0.4):.1f}" x2="{x1}" y2="{Y(0.4):.1f}" stroke="#000" stroke-width="1.5" stroke-dasharray="2 4"/>')
o.append(halo(X(0.03),Y(0.93),'dotted line at 40%: proposed floor on yes votes, as a share of ALL eligible voters',size=11))
o.append(halo(X(0.03),Y(0.80),'solid: 2/3 of votes cast,  f = 2a/(1+2a)',size=12,bold=True))
o.append(halo(X(0.45),Y(0.28)+16,'dashed: simple majority of votes cast  f = a/(1+a)',size=12,bold=True))
o.append(halo(X(0.03),Y(0.86),'at a = 0.25, one voter in three suffices under 2/3-of-cast',size=11))
o.append(f'<text x="{(x0+x1)/2}" y="{y0+42}" text-anchor="middle">a = attendance rate of everyone outside the faction (0 to 1)</text>')
o.append(f'<text transform="translate(22 {(y0+y1)/2}) rotate(-90)" text-anchor="middle">Faction as a share of all voters</text>')
o.append('</svg>'); open(D+'A08-F13-recall-smallest-faction-vs-turnout.svg','w').write('\n'.join(o))
# F14: Banzhaf vs population share for 5 villages
def banzhaf(w,q):
    n=len(w);sw=[0]*n
    for m in range(1<<n):
        s=sum(x for i,x in enumerate(w) if m>>i&1)
        if s>=q:
            for i in range(n):
                if m>>i&1 and s-w[i]<q: sw[i]+=1
    t=sum(sw);return [x/t for x in sw]
pop=[400,100,50,50,50]
conf=[('Equal votes',[1]*5,3),('Population weights',pop,326),('Square-root weights',[round(sqrt(p)*10) for p in pop],257),('3,1,1,1,1 quota 5 of 7',[3,1,1,1,1],5)]
W,H=760,540; o=head(W,H,'Figure A08-F14. Voting power of the large village (400 of 650 people)','Banzhaf share of the 400-person village under four vote rules (exact count). Dotted line = its population share, 61.5%.')
x0,y0,y1=90,450,90; bw=90
Y=lambda v:y0-(y0-y1)*v
for v in (0,0.25,0.5,0.75,1.0):
    o.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="730" y2="{Y(v):.1f}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end">{int(v*100)}%</text>')
o.append(f'<line x1="{x0}" y1="{y1}" x2="{x0}" y2="{y0}" stroke="#000" stroke-width="1.5"/><line x1="{x0}" y1="{y0}" x2="730" y2="{y0}" stroke="#000" stroke-width="1.5"/>')
for i,(lab,w,q) in enumerate(conf):
    b=banzhaf(w,q); cx=x0+75+i*155
    o.append(f'<rect x="{cx-bw/2}" y="{Y(b[0]):.1f}" width="{bw}" height="{y0-Y(b[0]):.1f}" fill="#ddd" stroke="#000" stroke-width="1.2"/>')
    o.append(halo(cx,Y(b[0])-6,f'{b[0]*100:.1f}%',"middle",13,True))
    o.append(f'<text x="{cx}" y="{y0+18}" text-anchor="middle" font-size="12">{lab}</text>')
    o.append(f'<text x="{cx}" y="{y0+34}" text-anchor="middle" font-size="11">each small village {b[1]*100:.1f}%</text>')
yl=Y(400/650)
o.append(f'<line x1="{x0}" y1="{yl:.1f}" x2="730" y2="{yl:.1f}" stroke="#000" stroke-width="2" stroke-dasharray="2 4"/>')
o.append(halo(x0+6,yl-6,'population share 61.5%',size=12,bold=True))
o.append(f'<text transform="translate(22 {(y0+y1)/2}) rotate(-90)" text-anchor="middle">Share of voting power (Banzhaf)</text>')
o.append(halo(730,y1-14,'Weights alone can hand one village every decision.',"end",12))
o.append('</svg>'); open(D+'A08-F14-federation-voting-power-big-village.svg','w').write('\n'.join(o))
# F15: survival of emergency powers
W,H=760,520; x0,x1,y0,y1=90,720,440,80
o=head(W,H,'Figure A08-F15. How long emergency power lasts if each renewal vote must pass','Chance power is still in force after r weekly renewals = p^r (independent votes assumed). Day = 7 x (r + 1).')
X=lambda r:x0+(x1-x0)*r/26; Y=lambda v:y0-(y0-y1)*v
for v in (0,0.2,0.4,0.6,0.8,1.0):
    o.append(f'<line x1="{x0}" y1="{Y(v):.1f}" x2="{x1}" y2="{Y(v):.1f}" stroke="#bbb" stroke-width="0.7"/><text x="{x0-8}" y="{Y(v)+4:.1f}" text-anchor="end">{int(v*100)}%</text>')
for r in (0,4,8,12,16,20,24):
    o.append(f'<text x="{X(r):.1f}" y="{y0+18}" text-anchor="middle">{r}</text>')
o.append(f'<line x1="{x0}" y1="{y1}" x2="{x0}" y2="{y0}" stroke="#000" stroke-width="1.5"/><line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#000" stroke-width="1.5"/>')
dashes={0.6:'',0.8:'9 5',0.9:'2 4'}
for p,d in dashes.items():
    pts=' '.join(f'{X(r):.1f},{Y(p**r):.1f}' for r in range(0,27))
    da=f' stroke-dasharray="{d}"' if d else ''
    o.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="2.5"{da}/>')
for i,(p_,d) in enumerate(((0.6,''),(0.8,'9 5'),(0.9,'2 4'))):
    yy=Y(0.90)+i*20; da=f' stroke-dasharray="{d}"' if d else ''
    o.append(f'<line x1="{X(13)}" y1="{yy}" x2="{X(15.5)}" y2="{yy}" stroke="#000" stroke-width="2.5"{da}/>')
    o.append(f'<text x="{X(16)}" y="{yy+4}" font-size="12" font-weight="bold">p = {p_} that each renewal vote passes</text>')
for r,lab in ((12,'90 days'),(25,'six months (Rome)')):
    o.append(f'<line x1="{X(r):.1f}" y1="{y1}" x2="{X(r):.1f}" y2="{y0}" stroke="#000" stroke-width="1" stroke-dasharray="6 4"/>')
    o.append(halo(X(r)-4,y1+12,lab,"end",11))
o.append(f'<text x="{(x0+x1)/2}" y="{y0+42}" text-anchor="middle">Renewal votes passed so far (r)</text>')
o.append(f'<text transform="translate(22 {(y0+y1)/2}) rotate(-90)" text-anchor="middle">Chance power is still in force</text>')
o.append(halo(x1,Y(0.55),'p^25 at p = 0.9 is still 7%:',"end",11)); o.append(halo(x1,Y(0.55)+15,'a keen majority can extend power for ever.',"end",11))
o.append('</svg>'); open(D+'A08-F15-emergency-power-survival-by-renewal-votes.svg','w').write('\n'.join(o))
print('ok', 0.9**25)
