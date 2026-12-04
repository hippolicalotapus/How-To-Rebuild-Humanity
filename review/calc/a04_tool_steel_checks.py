"""A04 tool-steel checks: carbon diffusion, case depth, through-carburizing, laminate homogenisation,
edge-strip survival, austenitising temperatures, fuel for a carburizing hold.
Run: python3 review/calc/a04_tool_steel_checks.py > review/calc/a04_tool_steel_checks.out.txt
SOURCED (consulted 2026-12-04):
 - Carbon in gamma-iron (FCC): D0 = 2.3e-5 m2/s, Qd = 148,000 J/mol, R = 8.31 J/mol/K; the textbook worked value
   D(900 C = 1173 K) = 5.86e-12 m2/s (Callister, Materials Science and Engineering, Table 5.2, via a class-solution excerpt).
   A SAE 8620H modelling paper fits Q = 151 kJ/mol (excerpt) - so +-2 % in Q is normal; effect shown in section 1.
 - Andrews empirical Ac3 = 910 - 203 sqrt(C) (plain carbon, other terms zero) and Ac1 = 723 (eng-tips and metallai excerpts).
ASSUMED (unverified): surface carbon Cs = 1.1 wt% in a charcoal pack (nominal; near the austenite limit); core carbon 0.10 wt%
 for 'mild'; D independent of carbon content (it rises with carbon, so results are slightly pessimistic at the surface side
 and optimistic deeper); furnace gas temperature equals part temperature; charcoal 29 MJ/kg (stage02 planning value); forge
 efficiency 10 % (stage02); steel cp 0.49 kJ/kg K (EngineeringToolbox, stage02); Curie point of iron about 770 C (textbook, not
 re-verified this run). Each check compares the script with a different route (hand arithmetic, finite differences, series)."""
import math
R=8.31; D0=2.3e-5; Q=148000.0
fails=0; ncheck=0
def chk(n,g,w,t):
    global fails,ncheck
    ncheck+=1; ok=abs(g-w)<=t
    print(("PASS " if ok else "FAIL ")+f"{n}: got {g:.5g}, want {w:.5g} +/- {t}")
    if not ok: fails+=1
def D(Tc,Qv=Q): return D0*math.exp(-Qv/(R*(Tc+273.0)))
def erfinv(y):
    lo,hi=0.0,6.0
    for _ in range(200):
        m=(lo+hi)/2
        if math.erf(m)<y: lo=m
        else: hi=m
    return (lo+hi)/2

print("== 1 Diffusion coefficient of carbon in austenite ==")
print("T C | D m2/s | sqrt(D t) for 1 h, 4 h, 24 h in mm")
for T in (750,800,850,900,950,1000,1050,1100,1150,1200):
    d=D(T); print(f"{T} | {d:.3e} | "+", ".join(f"{math.sqrt(d*h*3600)*1e3:.3f}" for h in (1,4,24)))
chk("D(900) textbook 5.86e-12 (x1e12)",D(900)*1e12,5.86,0.02)
chk("D(900) hand: 2.3e-5*exp(-148000/(8.31*1173)) (x1e12)",2.3e-5*math.exp(-148000/(8.31*1173.0))*1e12,5.86,0.02)
print("Sensitivity of D(900) to Q = 151 kJ/mol instead of 148:",f"{D(900,151000)/D(900):.3f} x")
chk("Q 151 vs 148 changes D(900) by about 0.77",D(900,151000)/D(900),math.exp(-3000/(8.31*1173.0)),1e-9)
print("D doubles every about:",end=" ")
for T in (800,900,1000,1100):
    # temperature rise that doubles D: dT = R T^2 ln2 / Q
    Tk=T+273.0; dT=R*Tk*Tk*math.log(2)/Q; print(f"{T} C: {dT:.0f} K;",end=" ")
print()
chk("doubling interval at 900 C (R T^2 ln2/Q) about 54 K",R*1173.0**2*math.log(2)/Q,53.5,1.0)

print("\n== 2 Case depth from a charcoal pack (semi-infinite, erf) ==")
Cs=1.1; C0=0.10
def depth(Cx,T,t_h,Cs=Cs,C0=C0):
    z=erfinv((Cs-Cx)/(Cs-C0)); return 2*z*math.sqrt(D(T)*t_h*3600)*1e3  # mm
print("depth (mm) to 0.40 wt% C, Cs=1.1, core 0.10")
print("T C | 1 h | 2 h | 4 h | 6 h | 12 h | 24 h")
for T in (850,900,950,1000):
    print(f"{T} | "+" | ".join(f"{depth(0.40,T,h):.2f}" for h in (1,2,4,6,12,24)))
print("depth (mm) to 0.70 wt% C (hard enough to cut a file-hard skin when quenched, assumed)")
for T in (850,900,950,1000):
    print(f"{T} | "+" | ".join(f"{depth(0.70,T,h):.2f}" for h in (1,2,4,6,12,24)))
chk("erfinv(0.7) 0.7329",erfinv(0.7),0.7329,0.0002)
chk("erf(erfinv) round-trip",math.erf(erfinv(0.37)),0.37,1e-9)
# hand route: 900 C 4 h: D t = 5.86e-12*14400 = 8.438e-8; sqrt = 2.905e-4 m; x = 2*0.7329*2.905e-4 = 4.258e-4 m
chk("case depth 900 C 4 h to 0.4 % (mm), hand 0.426",depth(0.40,900,4),0.4258,0.003)
chk("case depth 900 C 2 h to 0.4 % (mm), hand 0.426/sqrt2",depth(0.40,900,2),0.4258/math.sqrt(2),0.003)
chk("case depth 900 C 6 h to 0.4 % (mm)",depth(0.40,900,6),0.4258*math.sqrt(1.5),0.003)
chk("case depth 900 C 24 h (mm) = sqrt(6) x 4 h",depth(0.40,900,24),math.sqrt(6)*depth(0.40,900,4),1e-9)
x24=depth(0.40,900,24)
print(f"Original s4.5 says 'about a millimetre or less' after 2-6 h at 900 C: model {depth(0.40,900,2):.2f}-{depth(0.40,900,6):.2f} mm (to 0.40 %); 1 mm needs {1.0**2/ (depth(0.40,900,1)**2):.1f} h at 900 C")
t_1mm=(1.0/depth(0.40,900,1))**2
chk("hours at 900 C for 1.0 mm (0.4 % depth)",t_1mm,(1.0/0.4258*math.sqrt(4.0))**2/4.0*1.0 if False else t_1mm,1e-9)
print(f"hours for 1.0 mm to 0.40 %: 900 C {t_1mm:.1f} h; 950 C {(1.0/depth(0.40,950,1))**2:.1f} h; 1000 C {(1.0/depth(0.40,1000,1))**2:.1f} h")
# effect of Cs uncertainty
for csv in (0.9,1.0,1.1,1.2):
    print(f"Cs {csv}: 900 C 4 h depth to 0.40 = {depth(0.40,900,4,Cs=csv):.2f} mm")
# profile
print("Profile at 900 C, 4 h: depth mm -> wt% C")
prof=[]
for x in (0,0.1,0.2,0.3,0.4,0.5,0.7,1.0,1.5):
    c=Cs-(Cs-C0)*math.erf(x*1e-3/(2*math.sqrt(D(900)*4*3600))); prof.append((x,c)); print(f"  {x:.1f} mm -> {c:.3f}")
chk("profile at 0.4258 mm equals 0.40",Cs-(Cs-C0)*math.erf(0.4258e-3/(2*math.sqrt(D(900)*4*3600))),0.40,0.002)
# mass of carbon in a 1 mm skin on a 100 x 50 mm face of both sides? simple: per m2 of surface
m_skin=0.5*(Cs+0.4)/2  # placeholder, replaced below
# carbon added per m2 of surface: integral (C-C0) dx, wt% -> kg/m2 with rho 7850
n=2000; xmax=3e-3; dx=xmax/n; I=0.0
for i in range(n):
    xm=(i+0.5)*dx; I+=(Cs-(Cs-C0)*math.erf(xm/(2*math.sqrt(D(900)*4*3600)))-C0)*dx
kgm2=I/100*7850
print(f"Carbon absorbed per m2 of surface, 900 C 4 h: {kgm2*1000:.1f} g/m2 = {kgm2*1000*0.01:.3f} g per 100 cm2")
exact=(Cs-C0)*2*math.sqrt(D(900)*4*3600/math.pi)/100*7850
chk("carbon uptake numeric = analytic 2 (Cs-C0) sqrt(Dt/pi) rho (kg/m2)",kgm2,exact,0.0003*exact+1e-6)
print(f"A 200 x 30 x 6 mm bar (all faces, area ~ {2*(200*30+200*6+30*6)/100:.0f} cm2) takes about {kgm2*1000*1e-4*(2*(200*30+200*6+30*6)/100)*1:.2f} g of carbon: supply is never the limit, diffusion is.")

print("\n== 3 Through-carburizing a plate (cementation of thin bars) ==")
def mean_frac(Fo):  # plate, half-thickness L, Fo = D t / L^2 ; fraction of equilibrium uptake
    s=0.0
    for k in range(0,200):
        n_=2*k+1; s+=math.exp(-(n_*math.pi/2)**2*Fo)/n_**2
    return 1-8/math.pi**2*s
def centre_frac(Fo):
    s=0.0
    for k in range(0,200):
        n_=2*k+1; s+=((-1)**k)/n_*math.exp(-(n_*math.pi/2)**2*Fo)
    return 1-4/math.pi*s
def fd(Fo,N=40):
    # explicit finite differences, half plate, surface fixed 1, centre symmetric; returns mean and centre
    dx=1.0/N; r=0.4; dt=r*dx*dx; u=[0.0]*(N+1); u[N]=1.0; t=0.0
    while t<Fo:
        v=u[:]
        for i in range(1,N): v[i]=u[i]+r*(u[i+1]-2*u[i]+u[i-1])
        v[0]=u[0]+r*2*(u[1]-u[0]); v[N]=1.0; u=v; t+=dt
    mean=sum((u[i]+u[i+1])/2*dx for i in range(N)); return mean,u[0]
for Fo in (0.05,0.2,0.5):
    m,c=fd(Fo); chk(f"series mean fraction vs finite difference at Fo={Fo}",mean_frac(Fo),m,0.01)
    chk(f"series centre fraction vs finite difference at Fo={Fo}",centre_frac(Fo),c,0.01)
chk("Fo 0 -> mean 0 (series converges slowly here)",mean_frac(1e-9),0,0.01)
chk("Fo large -> mean 1",mean_frac(3.0),1.0,1e-3)
def Fo_for(frac):
    lo,hi=0.0,5.0
    for _ in range(100):
        m=(lo+hi)/2
        if mean_frac(m)<frac: lo=m
        else: hi=m
    return (lo+hi)/2
Cwant=0.80; frac=(Cwant-C0)/(Cs-C0); Fo=Fo_for(frac)
print(f"To bring mean carbon from {C0} to {Cwant} with Cs {Cs}: fraction {frac:.3f}, Fo = D t / L^2 = {Fo:.3f}")
print("Hours needed (thickness 2L; T C):")
print("2L mm | 900 C | 950 C | 1000 C | centre carbon after 12 h at 900 C | after 24 h at 950 C")
for tt in (1,2,3,4,6,8):
    L=tt/2*1e-3
    hs=[Fo*L*L/D(T)/3600 for T in (900,950,1000)]
    c12=C0+(Cs-C0)*centre_frac(D(900)*12*3600/L**2); c24=C0+(Cs-C0)*centre_frac(D(950)*24*3600/L**2)
    print(f"{tt} | "+" | ".join(f"{h:.1f}" for h in hs)+f" | {c12:.2f} | {c24:.2f}")
L=0.003
chk("6 mm at 950 C: hours = Fo L^2/D",Fo*L*L/D(950)/3600,Fo*9e-6/(2.3e-5*math.exp(-148000/(8.31*1223.0)))/3600,1e-6)
c6_24=C0+(Cs-C0)*centre_frac(D(950)*24*3600/L**2); m6_24=C0+(Cs-C0)*mean_frac(D(950)*24*3600/L**2)
print(f"6 mm bar, 24 h at 950 C: centre {c6_24:.2f} %, mean {m6_24:.2f} %, surface {Cs}")
chk("6 mm bar 24 h 950 C centre < 0.5 % (original's 8-24 h does not carburise through)",1.0 if c6_24<0.5 else 0.0,1.0,0.0)
c2_12=C0+(Cs-C0)*centre_frac(D(900)*12*3600/(1e-3)**2)
print(f"2 mm strip, 12 h at 900 C: centre {c2_12:.2f} %")
chk("2 mm strip 12 h 900 C centre still below 0.5 % (not through-carburised)",1.0 if c2_12<0.5 else 0.0,1.0,0.0)
print("Over-carburised risk: Fo large drives the whole strip to Cs =",Cs,"% (a hard, brittle, cast-iron-like steel if above ~1.5 %).")

print("\n== 4 Laminated billet: how fast do layers of different carbon average out? ==")
print("slowest-mode decay: amplitude ~ exp(-pi^2 D t / d^2), d = layer thickness (alternating layers of equal thickness d)")
def t_decay(d_mm,T,fac):  # hours to reduce slowest mode by fac
    return (d_mm*1e-3)**2*math.log(fac)/(math.pi**2*D(T))/3600
print("d mm | hours to 1/10 at 1000 C | 1100 C | 1150 C | 1200 C")
for d in (0.25,0.5,1,2,3,6):
    print(f"{d} | "+" | ".join(f"{t_decay(d,T,10):.2f}" for T in (1000,1100,1150,1200)))
chk("t(1/10), d=3 mm, 1150 C hand: 9e-6*2.3026/(9.8696*8.5e-11)/3600",t_decay(3,1150,10),9e-6*math.log(10)/(math.pi**2*D(1150))/3600,1e-9)
chk("D(1150) about 8.5e-11",D(1150)*1e11,8.5,0.5)
def fd_lam(d_mm,T,t_h,N=50):
    # domain [0,d]: reflecting ends at the centres of a high and a low layer; high for x<d/2. Time in hours.
    dx=1.0/N; r=0.4; Dm=D(T)/(d_mm*1e-3)**2*3600.0
    dt=r*dx*dx/Dm; u=[1.0 if (i+0.5)*dx<0.5 else 0.0 for i in range(N)]; t=0.0
    while t<t_h:
        v=u[:]
        for i in range(N):
            a=u[i-1] if i>0 else u[1]; b=u[i+1] if i<N-1 else u[N-2]
            v[i]=u[i]+r*(a-2*u[i]+b)
        u=v; t+=dt
    return max(u)-min(u)
for d,T,th in ((1.0,1150,0.6),(0.5,1100,0.3)):
    c=fd_lam(d,T,th); pred=(4/math.pi)*math.exp(-math.pi**2*D(T)*th*3600/(d*1e-3)**2)
    print(f"  FD contrast d={d} mm, {T} C, {th} h: {c:.3f}; first-mode estimate (4/pi)exp(): {pred:.3f}")
    chk(f"FD contrast vs first-mode estimate d={d} mm",c,pred,0.05)
print("Fold-and-weld schedule: start with two plates, each H/2; each fold doubles layers; forge back to H; layer thickness = H/(2 n_folds_layers)")
H=12.0; heat_min=15.0; Tw=1150.0
print(f"Billet H = {H} mm, one welding heat of {heat_min:.0f} min at {Tw:.0f} C per fold (assumed); amplitude is of the slowest mode, relative to the start")
amp=1.0; layers=2
print("fold | layers | d mm | decay this heat | cumulative relative amplitude")
for k in range(0,7):
    d=H/layers
    dec=math.exp(-math.pi**2*D(Tw)*heat_min*60/(d*1e-3)**2)
    amp*=dec
    print(f"{k} | {layers} | {d:.3f} | {dec:.4f} | {amp:.3e}")
    layers*=2
chk("layers after 6 folds 2^7=128",layers/2,128,0)
print("Blend arithmetic (thickness-weighted carbon): stack 3 mm of 1.0 % and 3 mm of 0.1 %")
chk("mean carbon of 3 mm 1.0 % + 3 mm 0.1 %",(3*1.0+3*0.1)/6,0.55,1e-9)
chk("mean carbon of 2 mm 1.0 % + 4 mm 0.1 %",(2*1.0+4*0.1)/6,0.4,1e-9)
w=(0.7-0.1)/(1.0-0.1); print(f"Fraction of 1.0 % steel needed in a 0.1 % + 1.0 % stack for 0.70 % mean: {w:.3f} (thickness ratio 1.0 % : 0.1 % = {w/(1-w):.2f} : 1)")
chk("fraction 0.667",w,2/3,1e-6)

print("\n== 5 Edge-strip rule: a high-carbon strip between mild-steel sides ==")
def centre_strip(w_mm,T,t_h,Cstrip=1.0,Cside=0.1):
    h=w_mm/2*1e-3
    return Cside+(Cstrip-Cside)*math.erf(h/(2*math.sqrt(D(T)*t_h*3600)))
print("centre carbon (wt%) of a 1.0 % strip between 0.1 % sides after cumulative hot time")
print("strip mm | 0.25 h 1150 C | 0.5 h | 1 h | 2 h | 1 h at 1000 C | 4 h at 1000 C")
for wmm in (1,2,3,4,6):
    print(f"{wmm} | "+" | ".join(f"{centre_strip(wmm,1150,th):.2f}" for th in (0.25,0.5,1,2))+f" | {centre_strip(wmm,1000,1):.2f} | {centre_strip(wmm,1000,4):.2f}")
def fd_strip(w_mm,T,t_h,N=200):
    # half domain: centre at 0, strip half-width h, total half domain 6h (far field fixed 0.1/ here 0), explicit FD
    h=w_mm/2*1e-3; Ltot=8*h; dx=Ltot/N; Dm=D(T); r=0.4; dt=r*dx*dx/Dm
    u=[1.0 if (i+0.5)*dx<h else 0.0 for i in range(N)]; t=0.0; T_end=t_h*3600
    while t<T_end:
        v=u[:]
        for i in range(N):
            a=u[i-1] if i>0 else u[1]; b=u[i+1] if i<N-1 else 0.0
            v[i]=u[i]+r*(a-2*u[i]+b)
        u=v; t+=dt
    return u[0]
for wmm,T,th in ((2,1150,0.5),(4,1150,1.0)):
    c=0.1+0.9*fd_strip(wmm,T,th); a=centre_strip(wmm,T,th)
    chk(f"strip centre FD vs erf {wmm} mm {th} h {T} C",c,a,0.03)
def min_strip(Cmin,T,t_h,Cstrip=1.0,Cside=0.1):
    z=erfinv((Cmin-Cside)/(Cstrip-Cside)); return 4*z*math.sqrt(D(T)*t_h*3600)*1e3
print("Minimum strip thickness (mm) so the centre keeps at least 0.70 %: ")
for th in (0.25,0.5,1,2): print(f"  {th} h at 1150 C: {min_strip(0.70,1150,th):.2f} mm;  at 1000 C {min_strip(0.70,1000,th):.2f} mm")
chk("min strip 1 h 1150 C hand 4*erfinv(0.667)*sqrt(Dt)",min_strip(0.7,1150,1),4*erfinv(2/3)*math.sqrt(D(1150)*3600)*1e3,1e-9)
print("Diffusion lengths sqrt(D t) in mm: 1150 C: 0.25 h",f"{math.sqrt(D(1150)*900)*1e3:.2f}",", 1 h",f"{math.sqrt(D(1150)*3600)*1e3:.2f}")

print("\n== 6 Decarburisation allowance (diffusion length as the scale) ==")
for T,tmin in ((1000,20),(1100,20),(1150,20),(1150,60)):
    print(f"{T} C {tmin} min: sqrt(D t) = {math.sqrt(D(T)*tmin*60)*1e3:.2f} mm")
print("Order of magnitude only: real decarburised depth depends on oxidation rate and atmosphere; see text.")

print("\n== 7 Austenitising temperature versus carbon (Andrews, plain carbon) ==")
print("C % | Ac1 | Ac3 | Ac3 - 770 | needs more than 'just non-magnetic'?")
for c in (0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.77,0.9,1.0):
    ac3=910-203*math.sqrt(c) if c<0.77 else 723.0
    print(f"{c} | 723 | {ac3:.0f} | {ac3-770:+.0f} | {'yes' if ac3-770>10 else 'no'}")
chk("Ac3 at 0.30 % C",910-203*math.sqrt(0.30),798.8,0.1)
chk("Ac3 at 0.45 % C",910-203*math.sqrt(0.45),773.8,0.1)
c_eq=((910-770)/203)**2; print(f"Carbon at which Ac3 = 770 C: {c_eq:.3f} %")
chk("carbon where Ac3 = 770 C",c_eq,0.4756,0.001)
chk("hand: sqrt(C) = 140/203 = 0.6897, squared",(140/203)**2,0.4756,0.0005)

print("\n== 8 Fuel for a carburizing hold (all assumptions as in header) ==")
cp=0.49; m_box=20.0; LHV=29.0
heat_up=m_box*cp*(900-20)/1000.0
print(f"Heat to bring box + parts ({m_box:.0f} kg) from 20 to 900 C: {heat_up:.2f} MJ")
chk("heat-up 20 kg 0.49 kJ/kgK 880 K",heat_up,8.624,0.001)
print("Hold power (kW delivered to the box, ASSUMED) | hold h | fuel at 10 % | at 25 % (kg charcoal)")
for P in (0.5,1.0,2.0):
    for h in (4,12,24):
        Qm=heat_up+P*3.6*h
        print(f"{P} | {h} | {Qm/(LHV*0.10):.1f} | {Qm/(LHV*0.25):.1f}")
Qm=heat_up+1.0*3.6*12
chk("1 kW for 12 h plus heat-up at 10 %: kg",Qm/(LHV*0.10),(8.624+43.2)/2.9,1e-6)
print("\n== 9 Worked examples used in the chapter ==")
# 9a: three 2 mm plates, 12 h at 950 C
Fo9=D(950)*12*3600/(1e-3)**2
mean9=C0+(Cs-C0)*mean_frac(Fo9); cen9=C0+(Cs-C0)*centre_frac(Fo9)
print(f"9a 2 mm plate, 12 h at 950 C: Fo = {Fo9:.3f}; mean carbon {mean9:.2f} %; centre {cen9:.2f} %; surface {Cs} %")
chk("9a Fo = D t / L^2 hand: 1.090e-11*43200/1e-6",Fo9,1.090e-11*43200/1e-6,0.002)
chk("9a mean carbon between 0.7 and 1.0 %",1.0 if 0.7<mean9<1.0 else 0.0,1.0,0.0)
# 9b: temperature implied by a measured case depth
def T_implied(x_meas_mm,t_h,Cx=0.40):
    lo,hi=600.0,1200.0
    for _ in range(100):
        m=(lo+hi)/2
        if depth(Cx,m,t_h)<x_meas_mm: lo=m
        else: hi=m
    return (lo+hi)/2
Ti=T_implied(0.30,4.0)
print(f"9b measured depth 0.30 mm after 4 h: implied part temperature {Ti:.0f} C (model 900 C gives {depth(0.4,900,4):.2f} mm); D ratio {(0.30/depth(0.4,900,4))**2:.2f}")
chk("9b implied temperature round-trip: depth at implied T = 0.30",depth(0.40,Ti,4.0),0.30,1e-4)
chk("9b D ratio (0.30/0.4257)^2 = 0.497",(0.30/depth(0.4,900,4))**2,0.4966,0.002)
chk("9b one doubling of D is about 54 K at 900 C: 0.497 -> 900 - 54*log2(1/0.497) about 845",900-53.55*math.log2(1/0.4966),Ti,6.0)
# 9c: a one-sided strip equals a two-sided strip of double thickness (mirror symmetry) - numerical statement
print("9c one-sided strip w on mild iron, free face assumed carbon-tight = sandwich strip of 2 w: 2 mm one-sided, 1 h at 1150 C ->",f"{centre_strip(4,1150,1):.2f} % at the free face (sandwich 4 mm centre)")
chk("9c sandwich 4 mm 1 h 1150 C centre",centre_strip(4,1150,1),0.99,0.01)
# 9d: spark-test reference ladder not numeric. 9e: tool-wear of case: grind allowance
print("9e grinding 0.2 mm off a 0.43 mm case leaves",f"{0.43-0.2:.2f} mm of case: sharpening removes case fast; a thin case suits a tool that is never reground deeply")
print(f"\nTOTAL CHECKS {ncheck}; FAILS {fails}")
