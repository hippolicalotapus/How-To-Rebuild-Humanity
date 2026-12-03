"""Draws A04 cordage figures F12 (twist geometry and laid-rope section), F13 (capstan holding ratio), F14 (rope-walk plan).
Numbers use the same formulas as a04_cordage_checks.py; asserts guard them. Run: python3 review/calc/a04_cordage_make_figures.py"""
import math
out="development/illustrations/A04"; TS="20261203T232800Z"
hd='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="none" stroke="#000" stroke-width="1.5">'
def T(x,y,t,sz=13,b=False,anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{sz}" fill="#000" stroke="none" text-anchor="{anchor}"{" font-weight=\"bold\"" if b else ""}>{t}</text>'
def arrow(x1,y1,x2,y2):
    a=math.atan2(y2-y1,x2-x1);L=8
    p1=(x2-L*math.cos(a-.4),y2-L*math.sin(a-.4));p2=(x2-L*math.cos(a+.4),y2-L*math.sin(a+.4))
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/><path d="M{p1[0]:.1f} {p1[1]:.1f} L{x2} {y2} L{p2[0]:.1f} {p2[1]:.1f}" fill="#000"/>'
def dim(x1,y1,x2,y2): return arrow(x1,y1,x2,y2)+arrow(x2,y2,x1,y1)
# ---------------- F12
d=3.0; al=25.0
base=math.pi*d; pitch=base/math.tan(math.radians(al))
assert abs(base-9.4248)<1e-3 and abs(pitch-20.211)<2e-3
k3=1+2/math.sqrt(3); assert abs(k3-2.1547)<1e-4
W,H=900,560; sc=13.0
s=hd%(W,H)+'<title>A04-F12 Twist geometry and laid-rope section</title><desc>Monochrome drawing: unrolled surface of a twisted cord showing helix angle, circumference and pitch for a 3 mm cord at 25 degrees; and the section of a three-strand laid rope with circumscribed diameter 2.155 strand diameters. Draft.</desc>'
s+=f'<rect x="1" y="1" width="{W-2}" height="{H-2}" stroke-width="2"/>'+T(20,28,"A04-F12  Twist geometry and laid-rope section (draft, calculated, not to scale except where stated)",16,True)
x0,y0=140,470
bw=base*sc; ph=pitch*sc
s+=f'<line x1="{x0}" y1="{y0}" x2="{x0+bw:.1f}" y2="{y0}" stroke-width="2.5"/><line x1="{x0+bw:.1f}" y1="{y0}" x2="{x0+bw:.1f}" y2="{y0-ph:.1f}"/><line x1="{x0}" y1="{y0}" x2="{x0+bw:.1f}" y2="{y0-ph:.1f}" stroke-width="3"/>'
s+=f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-ph:.1f}" stroke-dasharray="4 4"/><line x1="{x0}" y1="{y0-ph:.1f}" x2="{x0+bw:.1f}" y2="{y0-ph:.1f}" stroke-dasharray="4 4"/>'
s+=T(x0+bw/2,y0+20,f"circumference = pi x d = {base:.2f} mm (d = 3 mm)",13,False,"middle")
s+=T(x0+bw+12,y0-ph/2,f"pitch (one full turn) = {pitch:.1f} mm",13)
s+=T(x0+bw+12,y0-ph/2+18,"= 49.5 turns per metre",13)
s+=T(x0+bw+12,y0-ph/2+40,"slanted line = a fibre on the surface",13)
s+=f'<path d="M{x0+bw-55:.1f} {y0-ph+ (55*math.tan(math.radians(90-al))*0+0):.1f}" />'
s+=T(x0-8,y0-70,"alpha = 25 deg",13,True,"end")+T(x0-8,y0-54,"(from the cord axis)",12,False,"end")
s+=T(20,60,"1  Unrolled cord surface (one turn of the helix)",14,True)
s+=T(20,80,"tan(alpha) = pi d / pitch = pi d x turns per length",13)
s+=T(20,98,"fibre length per cord length = 1 / cos(alpha) = 1.103 at 25 deg",13)
s+=T(20,116,"ideal strength factor cos^2(alpha) = 0.821 at 25 deg (friction adds to this)",13)
# rope section
cx,cy,ds=700,230,90.0
R=ds/math.sqrt(3)
s+=T(560,60,"2  Section of a three-strand laid rope",14,True)
for i in range(3):
    th=math.radians(90+120*i)
    s+=f'<circle cx="{cx+R*math.cos(th):.1f}" cy="{cy-R*math.sin(th):.1f}" r="{ds/2}" stroke-width="2"/>'
s+=f'<circle cx="{cx}" cy="{cy}" r="{k3*ds/2:.1f}" stroke-dasharray="6 4" stroke-width="1.2"/>'
s+=dim(cx-k3*ds/2,cy+150,cx+k3*ds/2,cy+150)+T(cx,cy+170,"D = 2.155 x strand diameter ds",13,False,"middle")
s+=T(cx,cy+190,"strand-axis circle radius ds / sqrt(3) = 0.577 ds",13,False,"middle")
s+=T(cx,cy+210,"strands fill 64.6 % of the circle D",13,False,"middle")
s+=T(520,490,"Lay pitch P = 4 D gives strand length / rope length = 1.085",13)
s+=T(520,508,"(P = 3 D: 1.147;  P = 5 D: 1.055;  P = 6 D: 1.039)",13)
s+=T(20,545,"Draft. Pitch values and fill are geometric, not measured. Numbers: review/calc/a04_cordage_checks.py",12)
s+='</svg>'
open(f"{out}/A04-F12-twist-geometry-and-laid-rope-section-{TS}.svg","w").write(s)
# ---------------- F13
W,H=860,560; x0,y0,xw,yh=90,70,680,380
def X(n): return x0+n/3.0*xw
def Y(r): return y0+yh-math.log10(r)/3.0*yh
s=hd%(W,H)+'<title>A04-F13 Rope round a post: holding ratio versus turns</title><desc>Monochrome log chart of load-to-hold ratio exp(mu 2 pi n) against turns for friction coefficients 0.15, 0.25 and 0.35. Draft.</desc>'
s+=f'<rect x="1" y="1" width="{W-2}" height="{H-2}" stroke-width="2"/>'+T(20,28,"A04-F13  Rope round a post: load held per unit of hand pull (draft, calculated)",16,True)
s+=f'<rect x="{x0}" y="{y0}" width="{xw}" height="{yh}"/>'
for r in (1,10,100,1000):
    s+=f'<line x1="{x0-5}" y1="{Y(r):.1f}" x2="{x0+xw}" y2="{Y(r):.1f}" stroke-width="0.6" stroke-dasharray="2 4"/>'+T(x0-45,Y(r)+4,str(r))
for n in (0,0.5,1,1.5,2,2.5,3):
    s+=f'<line x1="{X(n):.1f}" y1="{y0+yh}" x2="{X(n):.1f}" y2="{y0+yh+5}"/>'+T(X(n),y0+yh+20,f"{n:g}",13,False,"middle")
s+=T(x0+xw/2,y0+yh+42,"turns of rope round the post (1 turn = 360 degrees)",13,False,"middle")
s+=T(18,y0+yh/2,"load / hand pull",13)
styles=[(0.15,"",None),(0.25,"",None),(0.35,"",None)]
dash={0.15:"8 5",0.25:"",0.35:"2 4"}
for mu in (0.15,0.25,0.35):
    pts=" ".join(f"{X(i/20*3):.1f},{Y(min(1000,math.exp(mu*2*math.pi*i/20*3))):.1f}" for i in range(0,21) if math.exp(mu*2*math.pi*i/20*3)<=1000)
    s+=f'<polyline points="{pts}" stroke-width="2.5" stroke-dasharray="{dash[mu]}"/>'
# legend
ly=y0+25
for j,mu in enumerate((0.15,0.25,0.35)):
    s+=f'<line x1="{x0+20}" y1="{ly+j*20}" x2="{x0+70}" y2="{ly+j*20}" stroke-width="2.5" stroke-dasharray="{dash[mu]}"/>'+T(x0+80,ly+j*20+4,f"mu = {mu}  (1 turn holds x{math.exp(mu*2*math.pi):.1f}, 2 turns x{math.exp(mu*4*math.pi):.1f})")
s+=T(x0+300,y0+yh-12,"Worked: hold 100 kg with 15 kg pull, mu 0.25: 1.2 turns",13)
s+=T(20,520,"Draft. mu is assumed (0.15-0.35, rope on wood), not measured; wet, greasy or frozen posts differ. Check a trial turn count with a known weight.",12)
s+=T(20,538,"Heat: (load - hold) x speed is dissipated at the post; 100 kg at 0.5 m/s gives about 416 W. Numbers: review/calc/a04_cordage_checks.py",12)
s+='</svg>'
open(f"{out}/A04-F13-rope-round-a-post-holding-ratio-{TS}.svg","w").write(s)
# ---------------- F14
W,H=900,520
s=hd%(W,H)+'<title>A04-F14 Rope-walk plan for laying a 20 m three-strand rope</title><desc>Monochrome plan: crank post with three hooks, three strands, top (cone) between strands, far-end sled, helper positions, with planning lengths. Draft.</desc>'
s+=f'<rect x="1" y="1" width="{W-2}" height="{H-2}" stroke-width="2"/>'+T(20,28,"A04-F14  Rope-walk plan, 20 m of three-strand rope (draft, not to scale)",16,True)
yc=190
s+=f'<rect x="40" y="{yc-70}" width="26" height="140"/>'+T(53,yc+95,"1 post",13,False,"middle")
for i,dy in enumerate((-40,0,40)):
    s+=f'<circle cx="80" cy="{yc+dy}" r="6" fill="#000"/><line x1="66" y1="{yc+dy}" x2="74" y2="{yc+dy}"/>'
    s+=f'<line x1="86" y1="{yc+dy}" x2="430" y2="{yc}" stroke-width="1.8"/>'
s+=T(70,yc-85,"2 crank hooks (turn clockwise)",13)
# laid rope part
s+=f'<line x1="430" y1="{yc}" x2="760" y2="{yc}" stroke-width="5"/>'
s+=f'<polygon points="410,{yc-16} 450,{yc} 410,{yc+16}" stroke-width="2"/>'+T(430,yc-30,"3 top (cone, 3 grooves)",13,False,"middle")
s+=f'<rect x="760" y="{yc-18}" width="60" height="36" stroke-width="2"/>'+T(790,yc+4,"4 sled",13,False,"middle")
s+=T(790,yc+38,"weighted, can slide",12,False,"middle")
s+=arrow(430,yc+55,300,yc+55)+T(440,yc+60,"top moves toward the crank as the rope lays",13)
s+=dim(86,yc+105,820,yc+105)+T(450,yc+125,"strands before laying: about 25 m for 20 m of finished rope (geometry 23.9 m + 5 %)",13,False,"middle")
s+=T(20,330,"Sequence",14,True)
steps=["a  Spin three strands of equal length and thickness, each under tension, clockwise.",
"b  Hang one strand on each hook; join the three far ends on the sled hook. Strands equally taut.",
"c  Seat the top between the strands near the sled. Helper holds it, never lets it jam.",
"d  Turn the crank clockwise. Strands try to lay together anticlockwise behind the top.",
"e  Walk the top toward the crank as the lay forms; sled drags toward the crank as rope shortens.",
"f  Whip both ends before removing from hooks. Measure the finished length and diameter; log it."]
for i,t in enumerate(steps): s+=T(30,352+i*20,t,13)
s+=T(20,490,"Draft. Strand length rule from review/calc/a04_cordage_checks.py section 3. Pitch 4 D and 5 % margin are planning values; correct from the first rope.",12)
s+=T(20,508,"Stand clear of the line of the strands under load. A snapped strand whips.",12)
s+='</svg>'
open(f"{out}/A04-F14-rope-walk-plan-{TS}.svg","w").write(s)
print("F12 base %.3f pitch %.3f; figures written"%(base,pitch))
