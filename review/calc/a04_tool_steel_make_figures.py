"""Draws A04 tool-steel figures F15 (case depth vs time), F16 (carbon profiles at 900 C), F17 (layer homogenisation and edge-strip rule).
Same formulas as a04_tool_steel_checks.py. Run: python3 review/calc/a04_tool_steel_make_figures.py"""
import math
out="development/illustrations/A04"; TS="20261204T003000Z"
R=8.31; D0=2.3e-5; Q=148000.0; Cs=1.1; C0=0.10
def D(T): return D0*math.exp(-Q/(R*(T+273.0)))
def erfinv(y):
    lo,hi=0.0,6.0
    for _ in range(200):
        m=(lo+hi)/2
        if math.erf(m)<y: lo=m
        else: hi=m
    return (lo+hi)/2
def depth(Cx,T,h): return 2*erfinv((Cs-Cx)/(Cs-C0))*math.sqrt(D(T)*h*3600)*1e3
assert abs(depth(0.4,900,4)-0.4257)<0.002 and abs(D(900)*1e12-5.858)<0.01
hd='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="none" stroke="#000" stroke-width="1.5">'
def T_(x,y,t,sz=13,b=False,anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{sz}" fill="#000" stroke="none" text-anchor="{anchor}"{" font-weight=\"bold\"" if b else ""}>{t}</text>'
DASH=["","8 4","2 3","10 3 2 3"]
def frame(W,H,title,desc,name):
    return hd%(W,H)+f'<title>{name} {title}</title><desc>{desc}</desc><rect x="1" y="1" width="{W-2}" height="{H-2}" stroke-width="2"/>'+T_(20,28,f"{name}  {title}",16,True)
def axes(s,x0,y0,w,h,xmax,ymax,xt,yt,xl,yl,fx=lambda v:str(v),fy=lambda v:str(v)):
    s+=f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}"/>'
    for v in xt:
        X=x0+v/xmax*w; s+=f'<line x1="{X:.1f}" y1="{y0+h}" x2="{X:.1f}" y2="{y0+h+5}"/><line x1="{X:.1f}" y1="{y0}" x2="{X:.1f}" y2="{y0+h}" stroke-width="0.5" stroke-dasharray="2 5"/>'+T_(X,y0+h+20,fx(v),12,anchor="middle")
    for v in yt:
        Y=y0+h-v/ymax*h; s+=f'<line x1="{x0-5}" y1="{Y:.1f}" x2="{x0}" y2="{Y:.1f}"/><line x1="{x0}" y1="{Y:.1f}" x2="{x0+w}" y2="{Y:.1f}" stroke-width="0.5" stroke-dasharray="2 5"/>'+T_(x0-9,Y+4,fy(v),12,anchor="end")
    s+=T_(x0+w/2,y0+h+42,xl,13,anchor="middle")
    s+=f'<text x="{x0-52}" y="{y0+h/2}" font-size="13" fill="#000" stroke="none" text-anchor="middle" transform="rotate(-90 {x0-52} {y0+h/2})">{yl}</text>'
    return s
# ---------- F15
W,H=860,600; x0,y0,w,h=95,70,700,380; xm,ym=24,2.0
s=frame(W,H,"Case depth to 0.40 % carbon against time in a charcoal pack (draft, calculated)","Monochrome line chart of depth in millimetres reaching 0.40 percent carbon against hours for 850, 900, 950 and 1000 degrees C, with the original 1 mm statement and the 2 to 6 hour band marked. Draft.","A04-F15")
s=axes(s,x0,y0,w,h,xm,ym,[0,4,8,12,16,20,24],[0,0.5,1.0,1.5,2.0],"Hours at temperature (part temperature, not fire temperature)","Depth to 0.40 % C, mm")
s+=f'<rect x="{x0+2/xm*w:.1f}" y="{y0}" width="{4/xm*w:.1f}" height="{h}" stroke-width="0.8" stroke-dasharray="3 3"/>'+T_(x0+4/xm*w,y0+14,"original: 2-6 h",12,anchor="middle")
Y1=y0+h-1.0/ym*h; s+=f'<line x1="{x0}" y1="{Y1:.1f}" x2="{x0+w}" y2="{Y1:.1f}" stroke-width="1.2"/>'+T_(x0+w-6,Y1-6,'original "about a millimetre or less"',12,anchor="end")
for i,Tc in enumerate((850,900,950,1000)):
    pts=[(t,depth(0.4,Tc,t)) for t in [0.25*k for k in range(1,97)]]
    pth=" ".join(("M" if j==0 else "L")+f"{x0+t/xm*w:.1f} {y0+h-d/ym*h:.1f}" for j,(t,d) in enumerate(pts))
    s+=f'<path d="{pth}" stroke-width="2.2" stroke-dasharray="{DASH[i]}"/>'
    te,de=pts[-1]; s+=T_(x0+w+4,y0+h-de/ym*h+4,f"{Tc} C",12)
    s+=f'<line x1="{x0+560+0}" y1="{y0+h+80-0}" x2="{x0+560}" y2="{y0+h+80}" stroke="none"/>'
# legend/notes
for i,Tc in enumerate((850,900,950,1000)):
    lx=60+i*190; s+=f'<line x1="{lx}" y1="520" x2="{lx+50}" y2="520" stroke-width="2.2" stroke-dasharray="{DASH[i]}"/>'+T_(lx+58,524,f"{Tc} C: {depth(0.4,Tc,4):.2f} mm at 4 h",12)
s+=T_(20,548,"Model: Fick erf profile, D = 2.3e-5 exp(-148000 / R T) m2/s, surface 1.1 %, core 0.10 %.",12)+T_(20,564,"Depth grows as the square root of time: 4 times the time gives 2 times the depth.",12)
s+=T_(20,582,"Assumed: surface 1.1 %, part at gas temperature. Draft; not measured. See review/calc/a04_tool_steel_checks.py section 2.",12)
s+='</svg>'; open(f"{out}/A04-F15-case-depth-vs-time-{TS}.svg","w").write(s)
# ---------- F16
W,H=860,600; x0,y0,w,h=95,70,700,380; xm,ym=1.6,1.2
s=frame(W,H,"Carbon profile below the surface of a carburized part at 900 C (draft, calculated)","Monochrome line chart of carbon percent against depth for 2, 6 and 24 hours at 900 degrees C, with the 0.40 percent line and core carbon. Draft.","A04-F16")
s=axes(s,x0,y0,w,h,xm,ym,[0,0.2,0.4,0.6,0.8,1.0,1.2,1.4,1.6],[0,0.2,0.4,0.6,0.8,1.0,1.2],"Depth below the surface, mm","Carbon, weight %",fx=lambda v:f"{v:.1f}",fy=lambda v:f"{v:.1f}")
Yc=lambda c:y0+h-c/ym*h
s+=f'<line x1="{x0}" y1="{Yc(0.4):.1f}" x2="{x0+w}" y2="{Yc(0.4):.1f}" stroke-width="1.2"/>'+T_(x0+w-6,Yc(0.4)-5,"0.40 % : case boundary used in this chapter",12,anchor="end")
s+=f'<line x1="{x0}" y1="{Yc(0.1):.1f}" x2="{x0+w}" y2="{Yc(0.1):.1f}" stroke-width="1.2"/>'+T_(x0+w-6,Yc(0.1)+16,"0.10 % : starting (core) carbon",12,anchor="end")
for i,hh in enumerate((2,6,24)):
    pts=[(x*0.01,Cs-(Cs-C0)*math.erf(x*0.01*1e-3/(2*math.sqrt(D(900)*hh*3600)))) for x in range(0,161)]
    pth=" ".join(("M" if j==0 else "L")+f"{x0+x/xm*w:.1f} {Yc(c):.1f}" for j,(x,c) in enumerate(pts))
    s+=f'<path d="{pth}" stroke-width="2.2" stroke-dasharray="{DASH[i]}"/>'
    s+=f'<line x1="{60+i*260}" y1="520" x2="{110+i*260}" y2="520" stroke-width="2.2" stroke-dasharray="{DASH[i]}"/>'+T_(118+i*260,524,f"{hh} h: reaches 0.40 % at {depth(0.4,900,hh):.2f} mm",12)
s+=T_(20,548,"Surface held at 1.1 % (assumed). After quenching, hardness follows carbon: only the skin above about 0.5-0.6 %",12)+T_(20,564,"is hard enough to resist a file (threshold unverified).",12)
s+=T_(20,582,"Draft; calculated, not measured; sectioning a sacrificial piece is the test. See review/calc/a04_tool_steel_checks.py section 2.",12)
s+='</svg>'; open(f"{out}/A04-F16-carbon-profile-at-900C-{TS}.svg","w").write(s)
# ---------- F17 two panels, log-x/linear
W,H=900,620
s=frame(W,H,"Layered billet and edge strip: how long carbon takes to move (draft, calculated)","Two monochrome panels. Left: hours at welding heat to cut the carbon difference between alternating layers to one tenth, against layer thickness, for 1000, 1100 and 1200 degrees C. Right: minimum thickness of a 1 percent carbon strip between 0.1 percent sides that keeps 0.70 percent at its centre, against hours at 1000 and 1150 degrees C. Draft.","A04-F17")
# left: log-log d (0.1..10 mm) vs hours (0.01..1000)
lx0,ly0,lw,lh=85,80,340,380
def lx(d): return lx0+(math.log10(d)+1)/2*lw   # 0.1..10
def ly(t): return ly0+lh-(math.log10(t)+2)/5*lh  # 0.01..1000
s+=f'<rect x="{lx0}" y="{ly0}" width="{lw}" height="{lh}"/>'+T_(lx0,ly0-10,"Hours to cut the difference to 1/10",13,True)
for d in (0.1,0.3,1,3,10):
    s+=f'<line x1="{lx(d):.1f}" y1="{ly0+lh}" x2="{lx(d):.1f}" y2="{ly0}" stroke-width="0.5" stroke-dasharray="2 5"/>'+T_(lx(d),ly0+lh+18,str(d),12,anchor="middle")
for t in (0.01,0.1,1,10,100,1000):
    s+=f'<line x1="{lx0}" y1="{ly(t):.1f}" x2="{lx0+lw}" y2="{ly(t):.1f}" stroke-width="0.5" stroke-dasharray="2 5"/>'+T_(lx0-8,ly(t)+4,str(t),12,anchor="end")
s+=T_(lx0+lw/2,ly0+lh+40,"Layer thickness d, mm (log scale)",13,anchor="middle")
s+=f'<text x="{lx0-55}" y="{ly0+lh/2}" font-size="13" fill="#000" stroke="none" text-anchor="middle" transform="rotate(-90 {lx0-55} {ly0+lh/2})">Hours (log scale)</text>'
for i,Tc in enumerate((1000,1100,1200)):
    pts=[(d,(d*1e-3)**2*math.log(10)/(math.pi**2*D(Tc))/3600) for d in [10**(-1+k*0.05) for k in range(0,41)]]
    pts=[(d,t) for d,t in pts if 0.01<=t<=1000]
    pth=" ".join(("M" if j==0 else "L")+f"{lx(d):.1f} {ly(t):.1f}" for j,(d,t) in enumerate(pts))
    s+=f'<path d="{pth}" stroke-width="2.2" stroke-dasharray="{DASH[i]}"/>'
    s+=f'<line x1="{lx0+10}" y1="{ly0+lh+62+i*0}" x2="{lx0+10}" y2="{ly0+lh+62}" stroke="none"/>'
# right
rx0,ry0,rw,rh=520,80,340,380; xm,ym=4.0,3.0
s+=f'<rect x="{rx0}" y="{ry0}" width="{rw}" height="{rh}"/>'+T_(rx0,ry0-10,"Thinnest strip that keeps 0.70 % at its centre",13,True)
for v in (0,1,2,3,4):
    X=rx0+v/xm*rw; s+=f'<line x1="{X:.1f}" y1="{ry0+rh}" x2="{X:.1f}" y2="{ry0}" stroke-width="0.5" stroke-dasharray="2 5"/>'+T_(X,ry0+rh+18,str(v),12,anchor="middle")
for v in (0,0.5,1,1.5,2,2.5,3):
    Y=ry0+rh-v/ym*rh; s+=f'<line x1="{rx0}" y1="{Y:.1f}" x2="{rx0+rw}" y2="{Y:.1f}" stroke-width="0.5" stroke-dasharray="2 5"/>'+T_(rx0-8,Y+4,str(v),12,anchor="end")
s+=T_(rx0+rw/2,ry0+rh+40,"Cumulative hours at that temperature",13,anchor="middle")
s+=f'<text x="{rx0-45}" y="{ry0+rh/2}" font-size="13" fill="#000" stroke="none" text-anchor="middle" transform="rotate(-90 {rx0-45} {ry0+rh/2})">Strip thickness, mm</text>'
def ms(Tc,th): return 4*erfinv((0.70-0.10)/(1.0-0.10))*math.sqrt(D(Tc)*th*3600)*1e3
for i,Tc in enumerate((1000,1150)):
    pts=[(t,ms(Tc,t)) for t in [0.02*k for k in range(1,201)]]
    pth=" ".join(("M" if j==0 else "L")+f"{rx0+t/xm*rw:.1f} {ry0+rh-m/ym*rh:.1f}" for j,(t,m) in enumerate(pts))
    s+=f'<path d="{pth}" stroke-width="2.2" stroke-dasharray="{DASH[i*1+0 if i==0 else 1]}"/>'
# legends
s+=T_(40,520,"Left: solid 1000 C, dashed 1100 C, dotted 1200 C. Right: solid 1000 C, dashed 1150 C.",12)+T_(40,538,"At 1150 C and 1 h cumulative, a strip must be 1.5 mm or thicker.",12)
s+=T_(40,556,f"Left examples: d = 1 mm needs {(1e-3)**2*math.log(10)/(math.pi**2*D(1100))/3600:.1f} h at 1100 C; d = 3 mm needs {(3e-3)**2*math.log(10)/(math.pi**2*D(1100))/3600:.1f} h at 1100 C.",12)
s+=T_(40,574,"Assumes the same D in every layer and equal alternating layers; D really rises with carbon.",12)+T_(40,592,"Draft, calculated, unmeasured. See review/calc/a04_tool_steel_checks.py sections 4-5.",12)
s+='</svg>'; open(f"{out}/A04-F17-layer-homogenisation-and-edge-strip-{TS}.svg","w").write(s)
print("figures written")
