"""Draws A04 glass figures F18 (viscosity and working ranges), F19 (cooling-rate limit and cycle time against thickness),
F20 (pot furnace section), F21 (bubble rise time). Same formulas as a04_glass_checks.py. Run: python3 review/calc/a04_glass_make_figures.py"""
import math
out="development/illustrations/A04"; TS="20261204T170000Z"
pts=[(900.0,4.0),(700.0,8.0),(500.0,14.0)]
X=[1/(t+273.15) for t,_ in pts]; Y=[y for _,y in pts]; n=3
B=(n*sum(x*y for x,y in zip(X,Y))-sum(X)*sum(Y))/(n*sum(x*x for x in X)-sum(X)**2); A=(sum(Y)-B*sum(X))/n
eta=lambda T:10**(A+B/(T+273.15))/10.0        # Pa s
assert abs(B-22667)<5 and abs(A+15.311)<0.01
rho=2520.0; g=9.81; kappa=1.0/(2520*1100.0); Ea=72e9*9e-6/0.78
def rate(sig,a): return 3600*2*kappa*(sig/((2/3)*Ea))/a**2
def v_st(d,e): return 2*(d/2)**2*rho*g/(9*e)
assert abs(rate(1e6,0.012)-32.57)<0.05 and abs(0.1/v_st(1e-4,100)/3600-202.26)<0.01
hd='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Arial, Helvetica, sans-serif" font-size="13" fill="none" stroke="#000" stroke-width="1.5">'
def T_(x,y,t,sz=13,b=False,anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{sz}" fill="#000" stroke="none" text-anchor="{anchor}"{" font-weight=\"bold\"" if b else ""}>{t}</text>'
DASH=["","8 4","2 3","10 3 2 3"]
def frame(W,H,title,desc,name):
    return hd%(W,H)+f'<title>{name} {title}</title><desc>{desc}</desc><rect x="1" y="1" width="{W-2}" height="{H-2}" stroke-width="2"/>'+T_(20,28,f"{name}  {title}",16,True)
def put(name,slug,s): 
    p=f"{out}/{name}-{slug}-{TS}.svg"; open(p,"w").write(s+"</svg>\n"); print("wrote",p)
def logaxes(s,x0,y0,w,h,xmin,xmax,ymin,ymax,xt,yt,xl,yl,xlog=False,fx=str,fy=str):
    fxm=(lambda v:(math.log10(v)-math.log10(xmin))/(math.log10(xmax)-math.log10(xmin))) if xlog else (lambda v:(v-xmin)/(xmax-xmin))
    fym=lambda v:(math.log10(v)-math.log10(ymin))/(math.log10(ymax)-math.log10(ymin))
    s+=f'<clipPath id="plot"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/>'
    for v in xt:
        X=x0+fxm(v)*w; s+=f'<line x1="{X:.1f}" y1="{y0+h}" x2="{X:.1f}" y2="{y0+h+5}"/><line x1="{X:.1f}" y1="{y0}" x2="{X:.1f}" y2="{y0+h}" stroke-width="0.5" stroke-dasharray="2 5"/>'+T_(X,y0+h+20,fx(v),12,anchor="middle")
    for v in yt:
        Y=y0+h-fym(v)*h; s+=f'<line x1="{x0-5}" y1="{Y:.1f}" x2="{x0}" y2="{Y:.1f}"/><line x1="{x0}" y1="{Y:.1f}" x2="{x0+w}" y2="{Y:.1f}" stroke-width="0.5" stroke-dasharray="2 5"/>'+T_(x0-9,Y+4,fy(v),12,anchor="end")
    s+=T_(x0+w/2,y0+h+42,xl,13,anchor="middle")
    s+=f'<text x="{x0-62}" y="{y0+h/2}" font-size="13" fill="#000" stroke="none" text-anchor="middle" transform="rotate(-90 {x0-62} {y0+h/2})">{yl}</text>'
    return s,fxm,fym
def path(f,xs,fxm,fym,x0,y0,w,h,dash="",sw=2.2):
    pts=[(x0+fxm(x)*w,y0+h-fym(f(x))*h) for x in xs]
    return f'<path d="M'+" L".join(f"{a:.1f} {b:.1f}" for a,b in pts)+f'" stroke-width="{sw}" stroke-dasharray="{dash}" clip-path="url(#plot)"/>'
fe=lambda v:f"1e{int(round(math.log10(v)))}"
# ---------------- F18
W,H=900,640; x0,y0,w,h=105,70,740,420
s=frame(W,H,"Viscosity of soda-lime glass against temperature, with working ranges (draft, fitted)","Monochrome log chart of viscosity in pascal seconds against temperature 450 to 950 degrees C, with horizontal bands for annealing, slumping, fusing and working and marks for the fixed viscosity points. Draft.","A04-F18")
s,fx,fy=logaxes(s,x0,y0,w,h,450,950,1e2,1e14,[450,500,550,600,650,700,750,800,850,900,950],[1e2,1e4,1e6,1e8,1e10,1e12,1e14],"Temperature, degrees C (fit through three published points; valid about 500 to 900 C)","Viscosity, Pa s (log scale)",fy=fe)
def band(lo,hi,txt,dy=0,left=False):
    global s
    y1=y0+h-fy(hi)*h; y2=y0+h-fy(lo)*h
    s+=f'<rect x="{x0+2}" y="{y1:.1f}" width="{w-4}" height="{y2-y1:.1f}" stroke-width="0.8" stroke-dasharray="3 3"/>'+(T_(x0+10,y1+13+dy,txt,12) if left else T_(x0+w-8,y1+13+dy,txt,12,anchor="end"))
band(1e11,10**13.5,"anneal soak and slow cooling (1e11 to 1e13.5)")
band(1e8,1e10,"slump over a mould (1e8 to 1e10)",0)
band(1e5,10**6.5,"fuse chips, round edges (1e5 to 1e6.5)",0,True)
band(1e2,10**3.2,"working and fining (below 1e3)",0,True)
s+=path(eta,[450+5*i for i in range(101)],fx,fy,x0,y0,w,h)
for nm,lg,dy in (("strain 1e13.5",13.5,-6),("anneal 1e12.4",12.4,-6),("softening 1e6.65",6.65,-6),("working 1e3",3.0,-6)):
    T=B/(lg+1 -A)-273.15 if False else B/((lg+1)-A)-273.15
    X=x0+fx(T)*w; Y=y0+h-fy(10**lg)*h
    s+=f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="4.5" fill="#fff"/>'+T_(X+9,Y+4,f"{nm} ({T:.0f} C)",11)
s+=T_(x0,y0+h+62,"Points: Wikipedia soda-lime page (1e4 poise 900 C, 1e8 poise 700 C, 1e14 poise 500 C); fixed-point definitions from Lehigh IMI lecture 9.",11)+T_(x0,y0+h+78,"Other glasses differ by tens of degrees. Calculated, not measured. 1 Pa s = 10 poise.",11)
put("A04-F18","viscosity-vs-temperature-and-working-ranges",s)
# ---------------- F19
W,H=900,620; x0,y0,w,h=105,70,740,400
s=frame(W,H,"Controlled cooling rate through the strain range against thickness (draft, calculated)","Monochrome log-log chart of allowed cooling rate in kelvin per hour against glass thickness 2 to 60 millimetres, for a piece resting on a shelf (one face cooling) at 1 and 2 megapascal permanent stress and for two faces cooling at 1 megapascal. Draft.","A04-F19")
s,fx,fy=logaxes(s,x0,y0,w,h,2,60,1,3000,[2,3,5,10,20,30,50],[1,3,10,30,100,300,1000,3000],"Glass thickness, mm","Allowed cooling rate, K per hour",xlog=True)
ts=[2*1.04**i for i in range(0,90) if 2*1.04**i<=60]
lab=[("one face on a shelf, 1 MPa left in glass",lambda t:rate(1e6,t/1000),""),("one face on a shelf, 2 MPa",lambda t:rate(2e6,t/1000),"8 4"),("both faces free, 1 MPa",lambda t:rate(1e6,t/2000),"2 3")]
for i,(nm,f,d) in enumerate(lab):
    s+=path(f,ts,fx,fy,x0,y0,w,h,d)
    s+=f'<line x1="{x0+30}" y1="{y0+h-30-i*20}" x2="{x0+80}" y2="{y0+h-30-i*20}" stroke-width="2.2" stroke-dasharray="{d}"/>'+T_(x0+88,y0+h-26-i*20,nm,12)
for t in (6,12,25,50):
    X=x0+fx(t)*w; Y=y0+h-fy(rate(1e6,t/1000))*h
    s+=f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="4" fill="#000"/>'+T_(X-8,Y+18,f"{t} mm: {rate(1e6,t/1000):.1f} K/h",11,anchor="end")
s+=T_(x0,y0+h+62,"Rate = 2 kappa dT / a^2, dT = sigma / ((2/3) E alpha/(1-nu)); kappa 3.6e-7 m2/s, E 72 GPa, alpha 9e-6 /K, nu 0.22.",11)+T_(x0,y0+h+78,"Rate falls as thickness squared. Property values assumed or from a Wikipedia table. Calculated, not measured.",11)
put("A04-F19","cooling-rate-limit-vs-thickness",s)
# ---------------- F21
W,H=900,620; x0,y0,w,h=105,70,740,400
s=frame(W,H,"Hours for a bubble to rise 100 mm in the melt (draft, calculated)","Monochrome log-log chart of rise time in hours against bubble diameter 0.1 to 2 millimetres for melt viscosities 10, 30, 100 and 300 pascal seconds, with a 12 hour line. Draft.","A04-F21")
s,fx,fy=logaxes(s,x0,y0,w,h,0.1,2,0.1,1000,[0.1,0.2,0.5,1,2],[0.1,1,10,100,1000],"Bubble diameter, mm","Hours to rise 100 mm",xlog=True)
Y12=y0+h-fy(12)*h; s+=f'<line x1="{x0}" y1="{Y12:.1f}" x2="{x0+w}" y2="{Y12:.1f}" stroke-width="1.2"/>'+T_(x0+w-6,Y12-6,"12 h (the original's hold)",12,anchor="end")
ds=[0.1*1.05**i for i in range(0,62) if 0.1*1.05**i<=2]
for i,e in enumerate((10,30,100,300)):
    s+=path(lambda d,e=e:0.1/v_st(d/1000,e)/3600,ds,fx,fy,x0,y0,w,h,DASH[i])
    s+=f'<line x1="{x0+30}" y1="{y0+h-90+i*20}" x2="{x0+80}" y2="{y0+h-90+i*20}" stroke-width="2.2" stroke-dasharray="{DASH[i]}"/>'+T_(x0+88,y0+h-86+i*20,f"melt viscosity {e} Pa s",12)
s+=T_(x0,y0+h+62,"v = 2 r^2 rho g / (9 eta), rho 2520 kg/m3 (rigid bubble; a free-surface bubble rises 1.5 times faster).",11)
s+=T_(x0,y0+h+78,"Melt viscosity at 1100-1200 C is not measured here: 10 to 300 Pa s is a bracket, not a value. Calculated, not measured.",11)
put("A04-F21","bubble-rise-time",s)
# ---------------- F20 furnace section (schematic, dimensions in mm)
W,H=900,640
s=frame(W,H,"Small pot furnace, section (draft schematic, not tested)","Monochrome vertical section of a clay pot furnace for one 10 kg glass pot: base, ash pit with blast pipe, grate, pot on a stand, crown with working hole and flue, wall thickness 150 millimetres. Draft schematic.","A04-F20")
cx=330; 
# outer wall
s+=f'<path d="M{cx-190} 560 L{cx-190} 170 Q{cx} 80 {cx+190} 170 L{cx+190} 560 Z" stroke-width="3"/>'
s+=f'<path d="M{cx-113} 560 L{cx-113} 185 Q{cx} 125 {cx+113} 185 L{cx+113} 560" stroke-width="2"/>'
# floor line, grate
s+=f'<line x1="{cx-113}" y1="470" x2="{cx+113}" y2="470" stroke-width="3" stroke-dasharray="14 6"/>'
s+=T_(cx-108,486,"grate (iron bars or fired-clay slabs)",11)
# pot
s+=f'<path d="M{cx-45} 330 L{cx-45} 250 L{cx+45} 250 L{cx+45} 330 Z" stroke-width="2.5"/><rect x="{cx-50}" y="330" width="100" height="14" stroke-width="2"/>'
s+=f'<rect x="{cx-43}" y="285" width="86" height="43" fill="#ddd" stroke="none"/>'+T_(cx,312,"melt",12,anchor="middle")
s+=f'<rect x="{cx-45}" y="344" width="90" height="76" stroke-width="2" stroke-dasharray="6 3"/>'+T_(cx,386,"pot stand",11,anchor="middle")
# charcoal
for i in range(12): s+=f'<circle cx="{cx-100+i*18}" cy="{455-((i*7)%3)*8}" r="7" stroke-width="1"/>'
s+=T_(cx-124,445,"",10)
# blast pipe
s+=f'<line x1="{cx-190}" y1="520" x2="{cx-110}" y2="520" stroke-width="3"/><line x1="{cx-190}" y1="540" x2="{cx-110}" y2="540" stroke-width="3"/>'
s+=f'<path d="M{cx-300} 530 L{cx-190} 530" stroke-width="1.5" marker-end="url(#a)"/><defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0 0 L7 3 L0 6 Z" fill="#000"/></marker></defs>'
s+=T_(cx-300,520,"air from bellows",12)
# working hole
s+=f'<rect x="{cx+190}" y="240" width="30" height="80" stroke-width="2" stroke-dasharray="4 3"/>'+T_(cx+226,276,"working hole 150 x 150",11)
s+=T_(cx+226,291,"(plug with clay when idle)",11)
# flue
s+=f'<line x1="{cx-22}" y1="70" x2="{cx-22}" y2="132" stroke-width="3"/><line x1="{cx+22}" y1="70" x2="{cx+22}" y2="132" stroke-width="3"/><line x1="{cx-30}" y1="70" x2="{cx+30}" y2="70" stroke-width="3"/>'+T_(cx+36,80,"flue about 90 x 90 (smoke and hot gas out)",11)
# dimensions
def dim(x1,y1,x2,y2,txt,tx,ty,anch="middle"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="1"/>'+T_(tx,ty,txt,11,anchor=anch)
s+=dim(cx-190,590,cx+190,590,"outside 760 mm; inside 450; wall 150 clay (k about 1 W/m/K assumed); 0.5 px per mm",cx,608)
s+=dim(cx-45,230,cx+45,230,"pot 185 mm inside",cx,224)
s+=dim(cx-60,250,cx-60,330,"",cx-62,296,"end")
s+=T_(cx-64,296,"185 mm high",11,anchor="end")
s+=T_(cx+240,430,"Heat budget, 10 kg melt (heavy clay, 3 m2 wall, 12 h hold):",12,False)
s+=T_(cx+240,448,"melt 19-28 MJ   walls 612 MJ   body 520 MJ",12)
s+=T_(cx+240,466,"= about 102 kg charcoal for one pot (about 1 % to the glass)",12)
s+=T_(cx+240,490,"Light insulated body (assumed, 2 m2 wall): 25 kg",12)
s+=T_(cx+240,520,"Sketch is for scale and layout only.",11)
s+=T_(cx+240,535,"Figures from a04_glass_checks.py sections 4-5.",11)
s+=T_(20,630,"Dimensions in mm. Draft schematic, not tested, not print-proofed.",11)
put("A04-F20","pot-furnace-section",s)
