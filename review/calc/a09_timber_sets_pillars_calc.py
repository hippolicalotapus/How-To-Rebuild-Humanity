"""A09 Vol09 Ch1 Part 4 calculations: timber sets, lagging, pillars, haulage.
Run: python3 a09_timber_sets_pillars_calc.py
Wood data: USDA Forest Products Laboratory Wood Handbook, Table 5-3a (metric), green clear wood,
 read 2026-12-03 from the CED Engineering copy of the Wood Handbook mechanical-properties chapter.
 Small clear specimens: poles with knots, slope of grain, rot and long load duration are WEAKER.
ASSUMED items are marked ASSUMED and must be measured or reviewed locally. No mine was built or tested."""
import math
g=9.81
# green clear wood (MPa): MOR, MOE, comp parallel, comp perpendicular (proportional limit), shear parallel, SG
W={'lodgepole':dict(MOR=38.0,MOE=7400.0,Cp=18.0,Cx=1.7,Sh=4.7,SG=0.38),
   'tamarack':dict(MOR=50.0,MOE=8500.0,Cp=24.0,Cx=2.7,Sh=5.9,SG=0.49),
   'black spruce':dict(MOR=42.0,MOE=9500.0,Cp=19.6,Cx=1.7,Sh=5.1,SG=0.38),
   'white spruce':dict(MOR=34.0,MOE=7900.0,Cp=16.2,Cx=1.4,Sh=4.4,SG=0.33)}
SF_BEND=4.0   # ASSUMED: knots, grain slope, load duration, rot, round-pole taper (no code basis read)
SF_BEAR=2.0   # ASSUMED for bearing across the grain
RHO_R=2400.0  # kg/m3 ASSUMED loosened roof rock/coal density
rho_p=25.0*0+24.5  # kN/m3 overburden unit weight ASSUMED 2500 kg/m3 *9.81
out=[]
def P(*a): print(*a)
lp=W['lodgepole']
P("== 1. Set geometry: legs lean inward 1 in 10 (Original 4.3 step 3)")
for H in (1.5,1.8,2.0):
    for Wb in (1.6,1.8,2.0):
        top=Wb-2*H/10; cap=top+0.40
        P(f"opening height {H} m, width at floor {Wb} m: top width {top:.2f} m, cap length {cap:.2f} m, leg length {H+0.10:.2f} m (sloped length {math.hypot(H+0.10,0.1*(H+0.10)):.2f} m)")
assert abs((1.8-2*1.8/10)-1.44)<1e-9

P("\n== 2. Roof pressure model (dead weight of a loosened block): q = rho*g*h_r, h_r = ASSUMED loosened height")
for hr in (0.3,0.6,0.9,1.2):
    P(f"h_r {hr} m -> q {RHO_R*g*hr/1000:.1f} kPa")

def cap_check(d,L,s,hr,mat=lp):
    q=RHO_R*g*hr             # Pa
    w=q*s                    # N/m line load on cap
    M=w*L*L/8                # N m
    Z=math.pi*d**3/32
    sig=M/Z/1e6              # MPa
    I=math.pi*d**4/64
    defl=5*w*L**4/(384*mat['MOE']*1e6*I)
    R=w*L/2
    return w,M,sig,defl,R
P("\n== 3. Cap in bending (simply supported, round pole, small-end diameter d, span L=opening top width)")
d,L,s,hr=0.15,1.44,1.0,0.9
w,M,sig,defl,R=cap_check(d,L,s,hr)
P(f"WORKED: d={d} m L={L} m s={s} m h_r={hr} m: w={w/1000:.2f} kN/m, M={M/1000:.2f} kN m, sigma={sig:.1f} MPa, MOR/SF={lp['MOR']/SF_BEND:.1f} MPa, deflection {defl*1000:.1f} mm (L/{L/defl:.0f}), end reaction {R/1000:.1f} kN")
chk_sig=(RHO_R*g*hr*s*L*L/8)/(math.pi*d**3/32)/1e6
assert abs(chk_sig-sig)<1e-9
allow=lp['MOR']/SF_BEND
P("\nRequired cap small-end diameter (cm) for lodgepole, allowable=MOR/4; rows h_r, columns spacing s")
Ls=1.44
for hr in (0.3,0.6,0.9,1.2):
    row=[]
    for s in (0.75,1.0,1.5,2.0):
        q=RHO_R*g*hr*s; M=q*Ls*Ls/8
        dreq=(32*M/(math.pi*allow*1e6))**(1/3)
        row.append(f"{dreq*100:5.1f}")
    P(f"h_r {hr} m: s=0.75 {row[0]}  s=1.0 {row[1]}  s=1.5 {row[2]}  s=2.0 {row[3]}")
P("\nMax loosened height h_r (m) a cap can carry at allowable=MOR/4, span 1.44 m, s=1.0 m, by species and diameter")
for sp,m in W.items():
    row=[]
    for d in (0.12,0.15,0.18,0.20):
        Z=math.pi*d**3/32; Mmax=m['MOR']/SF_BEND*1e6*Z
        q=8*Mmax/(Ls*Ls)/1.0; row.append(f"{q/(RHO_R*g):.2f}")
    P(f"{sp:13s} d=12 {row[0]}  d=15 {row[1]}  d=18 {row[2]}  d=20 {row[3]}")

P("\n== 4. Deflection check at the same loads (limit L/100 ASSUMED so wedging stays tight)")
for hr in (0.3,0.6,0.9):
    for d in (0.15,0.20):
        w,M,sig,defl,R=cap_check(d,Ls,1.0,hr)
        P(f"h_r {hr} d {d*100:.0f} cm: stress {sig:.1f} MPa deflection {defl*1000:.1f} mm = L/{Ls/defl:.0f}")

P("\n== 5. Legs: crushing, Euler buckling, and bearing of the cap on the leg top (across the grain of the cap)")
dl=0.15; Hl=1.9; E=lp['MOE']*1e6; I=math.pi*dl**4/64; A=math.pi*dl**2/4
for K,name in ((1.0,'pinned-pinned, no braces'),(0.7,'collar braces help (ASSUMED K)')):
    Pcr=math.pi**2*E*I/(K*Hl)**2
    P(f"Euler Pcr leg d=15 cm, L={Hl} m, K={K} ({name}): {Pcr/1000:.0f} kN; slenderness L/r = {K*Hl/(dl/4):.0f}")
for hr in (0.3,0.6,0.9,1.2):
    w,M,sig,defl,R=cap_check(0.18,Ls,1.0,hr)
    crush=R/A/1e6; bearing=R/A/1e6
    P(f"h_r {hr} m: leg load R={R/1000:.1f} kN; leg crush stress {crush:.2f} MPa vs parallel allowable {lp['Cp']/SF_BEND:.1f}; bearing on cap across grain {bearing:.2f} MPa vs allowable {lp['Cx']/SF_BEAR:.2f} MPa (Cx/{SF_BEAR:g}) -> {'OK' if bearing<=lp['Cx']/SF_BEAR else 'CAP SEAT CRUSHES: widen seat'}")
P("Seat area needed (s=1.0 m, cap 18 cm) = R / (Cx/2); leg end area = %.0f cm2"%(A*1e4))
for hr in (0.6,0.9,1.2):
    w,M,sig,defl,R=cap_check(0.18,Ls,1.0,hr)
    need=R/(lp['Cx']/SF_BEAR*1e6)
    P(f"h_r {hr} m: R={R/1000:.1f} kN -> seat area >= {need*1e4:.0f} cm2 = {need*1e4/A/1e4:.2f} x the 15 cm leg end")

P("\n== 6. Lagging boards spanning between sets (simply supported, thickness t, load q per m2)")
for hr in (0.3,0.6,0.9):
    q=RHO_R*g*hr
    row=[]
    for s in (0.75,1.0,1.25,1.5,2.0):
        t=math.sqrt(3*q*s*s/(4*allow*1e6))
        row.append(f"{t*1000:5.1f}")
    P(f"h_r {hr} m (q={q/1000:.1f} kPa): t(mm) s=0.75 {row[0]}  s=1.0 {row[1]}  s=1.25 {row[2]}  s=1.5 {row[3]}  s=2.0 {row[4]}")
assert abs(math.sqrt(3*RHO_R*g*0.9*1.0/(4*allow*1e6))-math.sqrt(3*21189.6/(4*allow*1e6)))<1e-6
P("(allowable = 9.5 MPa; board edge-loading uses width b cancels out)")

P("\n== 7. Pillars: rule max(4 m, H/10, 8h) from original 4.2; room width r = min(4.5, w)")
def pillar(H,h):
    w=max(4.0,H/10,8*h); r=min(4.5,w)
    e=1-(w/(w+r))**2
    sp=rho_p*H*((w+r)/w)**2/1000   # MPa
    return w,r,e,sp
P(" H(m)  h(m) |  w(m)  r(m) extraction  avg pillar stress(MPa)  governing clause")
for H,h in ((8,0.5),(8,1.0),(15,1.0),(20,1.5),(30,3.0),(30,1.5),(50,2.0),(80,2.0),(100,1.0)):
    w,r,e,sp=pillar(H,h)
    cl=max((4.0,'4 m minimum'),(H/10,'H/10'),(8*h,'8 x seam height'))[1]
    P(f"{H:5.0f} {h:5.1f} | {w:5.1f} {r:5.1f}  {e*100:6.1f} %   {sp:6.2f}   {cl}")
P("Original 4.2 examples check: 3 m seam, 30 m cover ->",pillar(30,3.0)[0],"m; 1.5 m seam, 20 m cover ->",pillar(20,1.5)[0],"m")
assert pillar(30,3.0)[0]==24.0 and pillar(20,1.5)[0]==12.0
P("\n'Roughly half or more of the coal stays' holds only if extraction <= 50 pct: (w/(w+r))^2 >= 0.5 -> w >= r/(sqrt2-1) = %.3f r"%(1/(math.sqrt(2)-1)))
for r in (4.0,4.5):
    P(f"r={r} m -> w >= {r/(math.sqrt(2)-1):.1f} m. At w=4,r=4 extraction = {100*(1-(4/8)**2):.0f} % (only 25 % stays)")
assert abs(1/(math.sqrt(2)-1)-2.41421356)<1e-6
P("\nRequired in-situ pillar strength at SF=2 (ASSUMED) = 2 x avg stress; no Alberta coal strength read: UNVERIFIED")
for H,h in ((8,0.5),(30,3.0),(100,1.0)):
    w,r,e,sp=pillar(H,h); P(f"H={H} h={h}: avg stress {sp:.2f} MPa -> coal pillar must be >= {2*sp:.2f} MPa in situ at SF 2")

P("\n== 8. Haulage: grade 1:100 and rolling resistance coefficient Crr (wood wheel on wood rail ASSUMED 0.01-0.04; iron on iron lower)")
mL=100+400; mE=100   # kg cart empty 100 + 400 kg coal ASSUMED
grade=0.01
for crr in (0.005,0.01,0.02,0.04):
    F_loaded_out=mL*g*(crr-grade)       # + = push needed outward, - = rolls and must be braked
    F_empty_in=mE*g*(crr+grade)         # push empty cart inward up the grade
    P(f"Crr {crr:.3f}: loaded cart outward {'push '+format(F_loaded_out,'.0f')+' N' if F_loaded_out>0 else 'rolls; brake '+format(-F_loaded_out,'.0f')+' N'}; empty cart inward push {F_empty_in:.0f} N")
P("Break-even Crr for a loaded cart to coast at grade 1:100 = 0.010. Slope that makes a cart run away if Crr=0.01: more than 1 in 100.")
P("Field measure: Crr = F/(m g), F steady pull on level rail (spring scale or weighed stones over a pulley). Example: 500 kg cart, steady pull 98 N -> Crr = %.3f"%(98/(500*g)))
assert abs(98/(500*g)-0.01998)<1e-4
P("\n== 9. Handling mass of poles (green density 800 kg/m3 ASSUMED)")
for nm,d,Lp in (("leg 15 cm x 1.9 m",0.15,1.9),("cap 18 cm x 1.84 m",0.18,1.84),("cap 20 cm x 1.84 m",0.20,1.84)):
    V=math.pi*d*d/4*Lp; P(f"{nm}: volume {V:.4f} m3, mass about {V*800:.0f} kg")
P("\n== 10. Timber for 100 m of fully supported drift (legs 15 cm x 1.9 m, caps 18 cm x 1.84 m, roof lagging 50 mm over cap width only; side lagging not counted)")
Vl=math.pi*0.15**2/4*1.9; Vc=math.pi*0.18**2/4*1.84
for s in (1.0,1.5,2.0):
    n=int(100/s)+1
    Vpoles=n*(2*Vl+Vc); roof=100*1.84; Vlag=roof*0.05
    P(f"spacing {s} m: {n} sets = {n*2} legs + {n} caps; pole volume {Vpoles:.1f} m3 (about {Vpoles*800/1000:.1f} t green at 800 kg/m3 ASSUMED); roof lagging {roof:.0f} m2 = {Vlag:.1f} m3 at 50 mm")
