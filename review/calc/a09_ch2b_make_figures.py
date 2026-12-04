"""A09-F13 (pulley half-section: allowances, draft, prints), A09-F14 (cope uplift vs head), A09-F15 (ladle cooling vs rim freeze time).
Same formulas as a09_ch2b_foundry_calc.py. Usage: python3 a09_ch2b_make_figures.py F13.svg F14.svg F15.svg"""
import sys, math
g=9.81; sig=5.67e-8
HD='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif" font-size="12" fill="none" stroke="#000" stroke-width="1.5">'
def T(x,y,s,anchor="start",size=12): return f'<text x="{x:.1f}" y="{y:.1f}" fill="#000" stroke="none" text-anchor="{anchor}" font-size="{size}">{s}</text>'
def L(x1,y1,x2,y2,extra=""): return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {extra}/>'
def poly(pts,extra=""): return '<polygon points="'+" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)+f'" {extra}/>'
# ---------- F13
W,H=640,560; k=3.0; ox,oy=80,285   # x = ox + r*k (r mm), y = oy - z*k (z axial mm, up = cope)
tan2=math.tan(math.radians(2))
def X(r): return ox+r*k
def Y(z): return oy-z*k
o=[HD%(W,H),'<title>A09-F13 Half-section of the 200 mm flat-belt pulley pattern: parting line, 2 degree draft, shrink and machining allowance, core prints</title>']
half=32.3
# rim ring (pattern) both halves
r_out=104.03; r_in=92.9
for s in (1,-1):
    o.append(poly([(X(r_out),Y(0)),(X(r_out-half*tan2),Y(s*half)),(X(r_in+half*tan2),Y(s*half)),(X(r_in),Y(0))],'stroke-width="2.2"'))
    # hub with print
    r_hub=25.25
    o.append(poly([(X(0),Y(0)),(X(r_hub),Y(0)),(X(r_hub-half*tan2),Y(s*half)),(X(9.6),Y(s*half)),(X(9.6-25*tan2),Y(s*(half+25))),(X(0),Y(s*(half+25)))],'stroke-width="2.2"'))
    # spoke (shown dashed as section behind)
    o.append(poly([(X(r_hub),Y(s*5)),(X(r_hub),Y(s*-5)),(X(r_in),Y(s*-3.5)),(X(r_in),Y(s*3.5))],'stroke-width="1" stroke-dasharray="4 3"'))
# finished outline (thin dashed)
fin=[(X(100),Y(-32)),(X(100),Y(32)),(X(92),Y(32)),(X(92),Y(-32))]
o.append(poly(fin,'stroke-width="1" stroke-dasharray="1 3"'))
o.append(L(X(12.5),Y(-32),X(12.5),Y(32),'stroke-width="1" stroke-dasharray="1 3"'))
# parting line and axis
o.append(L(ox-30,oy,X(130),oy,'stroke-dasharray="14 4 2 4"'))
o.append(L(ox,Y(-70),ox,Y(70),'stroke-dasharray="14 4 2 4"'))
o.append(T(ox-70,oy-6,'parting line',size=11))
o.append(T(ox+6,Y(75)+4,'axis of pulley',size=11))
o.append(T(X(132),Y(18),'cope half',size=11)); o.append(T(X(132),Y(-22),'drag half',size=11))
# dimensions
def hdim(x1,x2,y,txt):
    return L(x1,y,x2,y)+L(x1,y-5,x1,y+5)+L(x2,y-5,x2,y+5)+T((x1+x2)/2,y-6,txt,"middle",11)
def vdim(x,y1,y2,txt,dx=8):
    return L(x,y1,x,y2)+L(x-5,y1,x+5,y1)+L(x-5,y2,x+5,y2)+f'<text x="{x+dx}" y="{min(y1,y2)+14:.1f}" fill="#000" stroke="none" font-size="11">{txt}</text>'
o.append(hdim(X(0),X(104.03),Y(84),'rim radius 104.03 at parting (OD 208.06)'))
o.append(vdim(X(118),Y(-32.3),Y(32.3),'width 64.64',dx=8))
o.append(hdim(X(92.9),X(104.03),Y(-45),'wall 11'))
o.append(hdim(X(0),X(9.6),Y(-66),'core 19.19 dia'))
o.append(vdim(X(38),Y(32.3),Y(57.3),'print 25 mm',dx=8))
o.append(T(X(48),Y(32)-6,'2 deg draft: 1.1 mm over 32 mm',size=11))
for i,t in enumerate(['Heavy line = pattern with 1 % shrink and 3 mm machining on the rim OD already added.','Dotted = finished pulley (OD 200, rim 8). Dashed = spoke section behind the cut.','Dimensions in mm. The 2 degree draft is drawn to scale; all other features are to scale at 3 px per mm.']):
    o.append(T(30,H-52+i*16,t,size=11))
o.append('</svg>')
open(sys.argv[1],'w').write("\n".join(o))
# ---------- F14 cope uplift
W,H=620,430; x0,y0,w,h=80,350,500,270
o=[HD%(W,H),'<title>A09-F14 Force lifting the cope against sprue head height, three metals, 208 mm pulley mould</title>',f'<rect x="{x0}" y="{y0-h}" width="{w}" height="{h}"/>']
def Xh(c): return x0+(c-5)/(35-5)*w
def Yf(f): return y0-f/100*h
for c in range(5,36,5):
    o.append(L(Xh(c),y0,Xh(c),y0+6)+T(Xh(c),y0+20,str(c),"middle"))
for f in range(0,101,20):
    o.append(L(x0-6,Yf(f),x0,Yf(f))+T(x0-10,Yf(f)+4,str(f),"end"))
o.append(T(x0+w/2,y0+42,'height of sprue top above the cavity top (cm)',"middle"))
o.append(f'<text x="22" y="{y0-h/2}" fill="#000" stroke="none" transform="rotate(-90 22 {y0-h/2})" text-anchor="middle">uplift (kgf)</text>')
A=math.pi/4*0.208**2
rho={"bronze (8.0 g/cm3)":8.0e3,"grey iron (6.9)":6.9e3,"aluminium (2.4)":2.38e3}
st={"bronze (8.0 g/cm3)":"","grey iron (6.9)":'stroke-dasharray="8 4"',"aluminium (2.4)":'stroke-dasharray="2 3"'}
ly=y0-h+16
for n,r in rho.items():
    pts=" ".join(f"{Xh(c):.1f},{Yf(r*g*c/100*A/g):.1f}" for c in range(5,36))
    o.append(f'<polyline points="{pts}" {st[n]} stroke-width="2"/>')
    o.append(L(x0+12,ly,x0+52,ly,st[n]+' stroke-width="2"')+T(x0+58,ly+4,n)); ly+=18
cope=12.7+3
o.append(L(x0,Yf(cope),x0+w,Yf(cope),'stroke-width="1" stroke-dasharray="1 4"')+T(x0+w-6,Yf(cope)+14,'cope sand + flask about 15.7 kgf',"end",11))
o.append(T(x0,y0-h-26,'Pulley mould, cope 300 x 300 x 100 mm, projected area 340 cm2.',size=11)); o.append(T(x0,y0-h-11,'Force = density x g x head x area (no safety factor).',size=11))
o.append('</svg>'); open(sys.argv[2],'w').write("\n".join(o))
# ---------- F15 ladle cooling
W,H=640,440; x0,y0,w,h=80,360,520,280
o=[HD%(W,H),'<title>A09-F15 Temperature lost by a 5 kg iron ladle against time, three emissivities, with the 8 mm thin-section freezing-time band</title>',f'<rect x="{x0}" y="{y0-h}" width="{w}" height="{h}"/>']
def Xt(t): return x0+t/120*w
def Yd(d): return y0-d/100*h
for t in range(0,121,20): o.append(L(Xt(t),y0,Xt(t),y0+6)+T(Xt(t),y0+20,str(t),"middle"))
for d in range(0,101,20): o.append(L(x0-6,Yd(d),x0,Yd(d))+T(x0-10,Yd(d)+4,str(d),"end"))
o.append(T(x0+w/2,y0+42,'time in the open ladle (s)',"middle"))
o.append(f'<text x="22" y="{y0-h/2}" fill="#000" stroke="none" transform="rotate(-90 22 {y0-h/2})" text-anchor="middle">temperature lost (K)</text>')
stl={0.3:"",0.5:'stroke-dasharray="8 4"',0.7:'stroke-dasharray="2 3"'}
ly=y0-18
for eps,sty in stl.items():
    Tk=1370+273.15; pts=[]
    for t in range(0,121,2):
        pts.append(f"{Xt(t):.1f},{Yd(min(100,0+0)):.1f}" if False else None)
    # integrate
    T_=Tk; d=0; ser=[(0,0)]
    for t in range(1,121):
        q=eps*sig*(T_**4-300**4)*0.010; T_-=q/(5*0.85e3); ser.append((t,Tk-T_))
    pts=" ".join(f"{Xt(t):.1f},{Yd(dd):.1f}" for t,dd in ser)
    o.append(f'<polyline points="{pts}" {sty} stroke-width="2"/>')
    o.append(L(x0+w-190,ly,x0+w-150,ly,sty+' stroke-width="2"')+T(x0+w-144,ly+4,f'emissivity {eps}')); ly-=18
o.append(L(x0,Yd(60),x0+w,Yd(60),'stroke-width="1" stroke-dasharray="1 4"')+T(Xt(45),Yd(60)-5,'60 K = a third of the 180 K superheat',"start",11))
o.append(f'<rect x="{Xt(19)}" y="{y0-h}" width="{Xt(38)-Xt(19)}" height="{h}" stroke-dasharray="4 3" stroke-width="1"/>')
o.append(T(Xt(38)+4,y0-h+14,'8 mm thin section freezes in 19 to 38 s',size=10))
o.append(T(x0,y0-h-26,'Surface radiation only: open area 100 cm2, 5 kg iron at 1,370 C, cp 0.85 kJ/kg K,',size=11)); o.append(T(x0,y0-h-11,'no slag cover; pull-down by the ladle wall is not included.',size=11))
o.append('</svg>'); open(sys.argv[3],'w').write("\n".join(o))
