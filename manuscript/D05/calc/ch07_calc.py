"""D05 ch 7 calculations: gears and gear cutting.
Run: python3 ch07_calc.py > ch07_calc.out.txt
All strength allowables, form-factor and efficiency inputs are [UNVERIFIED] planning figures."""
import math
from fractions import Fraction
from math import pi, sin, cos, tan, atan, sqrt, radians, degrees, gcd
print("G1 Ratio models (MECHANICS-001 item 059; MECHANICS-002 item 060)")
print(f"  12-tooth driver, 36-tooth driven: ratio {36/12:.0f}:1; output turns per input turn {12/36:.4f}; 60 rpm in -> {60*12/36:.0f} rpm out, opposite hand")
print(f"  12 and 24 pegs: ratio {24/12:.0f}:1; 60 rpm in -> {60*12/24:.0f} rpm out")
print("G2 Module system: m = p/pi; D = mN; da = m(N+2); df = m(N-2.5); h = 2.25 m; a = m(N1+N2)/2; db = D cos(20 deg)")
for m,N1,N2 in ((2,20,40),(3,20,60),(1.5,17,34)):
    D1,D2=m*N1,m*N2
    print(f"  m={m} N={N1}/{N2}: p={pi*m:.3f} mm, D={D1:.1f}/{D2:.1f}, da={m*(N1+2):.1f}/{m*(N2+2):.1f}, df={m*(N1-2.5):.1f}/{m*(N2-2.5):.1f}, h={2.25*m:.2f}, centre {m*(N1+N2)/2:.1f} mm, db1={D1*cos(radians(20)):.2f}")
print("G3 Conversions: module m = 25.4/DP; circular pitch p = pi m")
for DP in (6,8,10,12,16,20): print(f"  {DP} DP = module {25.4/DP:.3f}, circ pitch {pi*25.4/DP:.3f} mm")
print("G4 Minimum teeth without undercut z = 2/sin^2(alpha) (full-depth, no profile shift)")
for a in (14.5,20,25): print(f"  alpha={a}: z_min = {2/sin(radians(a))**2:.1f}")
print("G5 Chordal tooth thickness at pitch circle tc = m N sin(90/N); chordal addendum ac = m[1 + (N/2)(1-cos(90/N))]; blank da = m(N+2)")
for m,N in ((2,20),(2,40),(3,17),(3,60)):
    th=m*N*sin(radians(90/N)); ac=m*(1+N/2*(1-cos(radians(90/N))))
    print(f"  m={m} N={N}: tc={th:.3f} mm, ac={ac:.3f} mm, blank {m*(N+2):.1f} mm, cut depth {2.25*m:.2f} mm")
print("G6 Dividing head, 40:1 worm: handle turns for N divisions = 40/N")
for N,circ in ((20,None),(17,17),(36,18),(48,18),(65,None),(30,None),(24,None),(60,None),(100,None)):
    f=Fraction(40,N); whole=f.numerator//f.denominator; rem=f-whole
    print(f"  N={N}: {float(f):.4f} turns = {whole} turns + {rem}"+(f" = {rem*circ} holes on the {circ}-hole circle" if circ else ""))
print("  Angular indexing: handle turns = angle/9; 5.538 deg (360/65) = {:.4f} turns".format(360/65/9))
print("  Chord step with dividers for N divisions on diameter D: c = D sin(180/N)")
for D,N in ((40,20),(200,12),(458.4,16),(203.7,8),(1862,65)): print(f"    D={D} N={N}: c={D*sin(pi/N):.2f} mm (arc pitch {pi*D/N:.2f})")
print("G7 Gear cutter number for involute set (ranges recalled, [UNVERIFIED]): 1:135-rack 2:55-134 3:35-54 4:26-34 5:21-25 6:17-20 7:14-16 8:12-13")
print("G8 Lewis tooth strength: sigma = Ft/(Kv b m Y), Y = 0.154 - 0.912/N (20 deg full depth), Kv = 3.05/(3.05+v) (Barth, v m/s)  [UNVERIFIED forms]")
def Y(N): return 0.154-0.912/N
def Kv(v): return 3.05/(3.05+v)
print("  Form factor Y:", ", ".join(f"N={N}:{Y(N):.3f}" for N in (12,17,20,30,40,60,100)))
m,N,b,T=3,20,30e-3,50.0
D=m*N/1000; Ft=2*T/D; n=100; v=pi*D*n/60
print(f"  Example m=3, N=20, b=30 mm (10 m), T=50 N m, 100 rpm: D={D*1000:.0f} mm, Ft={Ft:.0f} N, v={v:.3f} m/s, Kv={Kv(v):.3f}")
s=Ft/(Kv(v)*b*(m/1000)*Y(N)); print(f"  sigma = {s/1e6:.1f} MPa")
print("  Allowable bending stress, planning, [UNVERIFIED]: oak 10, cast iron 35, mild steel 80 MPa (includes a margin)")
for mat,al in (("oak",10e6),("cast iron",35e6),("mild steel",80e6)):
    Fmax=al*Kv(v)*b*(m/1000)*Y(N); print(f"  {mat}: max tangential load {Fmax:.0f} N, torque {Fmax*D/2:.1f} N m, power at 100 rpm {Fmax*v:.0f} W")
print("  Face width rule b = 8 to 12 m: m=3 gives {:.0f} to {:.0f} mm".format(8*3,12*3))
print("G9 Wooden train from A05 ch 2 (re-run): pit wheel 65 x 90 mm, wallower 16 x 90, spur 33 x 80, nut 8 x 80, wheel 8.8 rpm")
tr=[(65,90),(16,90),(33,80),(8,80)]
PD=[N*p/pi for N,p in tr]
r1=65/16; r2=33/8; print("  PD (mm):",[round(x,1) for x in PD]); print(f"  ratios {r1:.4f}, {r2:.4f}, total {r1*r2:.2f}; stone rpm {8.8*r1*r2:.1f}")
print(f"  hunting: gcd(65,16)={gcd(65,16)}, gcd(33,8)={gcd(33,8)}")
print(f"  equivalent module of 90 mm pitch: {90/pi:.2f}; of 80 mm: {80/pi:.2f}")
P=765; w=8.8*2*pi/60; T=P/w; R=PD[0]/2000; F=T/R
print(f"  P=765 W, torque {T:.0f} N m, pit wheel tangential force {F:.0f} N, pitch speed {w*R:.3f} m/s")
t,bw,h=0.040,0.12,0.063; Z=bw*t*t/6
for k in (1,3): print(f"  cog cantilever, load {k}x: sigma={k*F*h/Z/1e6:.2f} MPa (modulus of rupture oak ~105 MPa from A05; margin {105/(k*F*h/Z/1e6):.0f})")
print("G10 Involute template coordinates, m=2, N=20, alpha=20: polar angle theta(r) = inv(arccos(rb/r)) measured from the start of the involute at the base circle")
m=2;N=20;rp=m*N/2;rb=rp*cos(radians(20));ra=rp+m;rf=rp-1.25*m
print(f"  rp={rp}, rb={rb:.3f}, ra={ra}, rf={rf}")
def inv(a): return tan(a)-a
half_t=pi/2/N  # half tooth thickness angle at pitch circle (rad)
a_p=radians(20)
rows=[]
for r in (rb,11,12,13,14,15,16,17,18,19,20,21,22):
    if r<rb-1e-9: continue
    al=math.acos(min(1,rb/r)); rows.append((r,degrees(inv(al)),r*sin(half_t+inv(a_p)-inv(al)),r*cos(half_t+inv(a_p)-inv(al))))
print("  r (mm) | involute angle (deg) | tooth half-thickness at r (mm)")
for r,th,x,y in rows:
    al=math.acos(min(1,rb/r)); ht=r*sin(half_t+inv(a_p)-inv(al)); print(f"  {r:6.2f} | {th:7.3f} | {ht:6.3f}")
print(f"  (below base circle the root is a radial line; root radius {rf} is under base circle {rb:.2f})")
print("G11 Pitch circle contact ratio for 20/40, m=2, alpha=20 (>1.2 wanted)")
m=2;z1,z2=20,40;r1p,r2p=m*z1/2,m*z2/2;rb1,rb2=r1p*cos(radians(20)),r2p*cos(radians(20));a=r1p+r2p
eps=(sqrt((r1p+m)**2-rb1**2)+sqrt((r2p+m)**2-rb2**2)-a*sin(radians(20)))/(pi*m*cos(radians(20)))
print(f"  contact ratio {eps:.3f}")
print("G12 Backlash from centre-distance error: dj = 2 da tan(alpha)")
for da in (0.05,0.1,0.2,0.5): print(f"  centre distance error {da} mm: backlash change {2*da*tan(radians(20)):.3f} mm")
for m in (2,3,5): print(f"  rule of thumb 0.04-0.06 m [UNVERIFIED]: m={m}: {0.04*m:.2f} to {0.06*m:.2f} mm")
print("G13 Bevel gears, shafts at 90 deg: pitch cone angle d1 = atan(N1/N2)")
for N1,N2 in ((20,40),(24,24),(16,48)):
    d1=degrees(atan(N1/N2)); d2=90-d1; m=3; D1=m*N1
    print(f"  {N1}:{N2}: d1={d1:.2f}, d2={d2:.2f}, m=3: D1={D1} mm, D2={m*N2} mm, cone distance {D1/(2*sin(radians(d1))):.1f} mm, back-cone angle for the template = d1")
print("G14 Worm gears: ratio = N_wheel/starts; tan(lead angle) = L/(pi d_w); eta = (cos a - mu tan l)/(cos a + mu cot l); self-locking if mu > tan(l)")
m=4; dw=40; 
for starts,mu in ((1,0.10),(1,0.05),(2,0.10),(4,0.10)):
    L=starts*pi*m; lam=atan(L/(pi*dw)); a=radians(20)
    eta=(cos(a)-mu*tan(lam))/(cos(a)+mu/tan(lam))
    print(f"  m=4, d_w=40, {starts} start(s), mu={mu}: lead {L:.2f} mm, lead angle {degrees(lam):.2f} deg, eta {eta:.2f}, tan(l)={tan(lam):.3f} -> {'would hold' if mu>tan(lam) else 'overhauls'}; wheel 30 teeth ratio {30/starts:.1f}:1, wheel D={m*30} mm, centre {(dw+m*30)/2:.0f} mm")
print("G15 Efficiency of train: spur mesh 0.97 each (UNVERIFIED)")
print(f"  two spur stages {0.97**2:.3f}; four stages {0.97**4:.3f}; worm 0.48 x spur 0.97 = {0.48*0.97:.3f}")
print("G16 Torque and speed through a train: power constant less losses")
T1=20.0; n1=300
for r in (3,6,10): print(f"  {T1} N m at {n1} rpm, step-down {r}:1, eta 0.94: output {T1*r*0.94:.1f} N m at {n1/r:.0f} rpm")
print("G17 Rim speed and guard: v = pi D n/60 for sample gears")
for D,n in ((0.2,300),(0.6,100),(0.06,1500)): print(f"  D={D*1000:.0f} mm at {n} rpm: {pi*D*n/60:.2f} m/s")
print("G18 Wooden gear peg/cog sizes: rule thickness at pitch circle = 0.45 p, face = 1.3 p to 2 p, projection = 0.7 p (A05 sizes, [UNVERIFIED])")
for p in (60,80,90): print(f"  p={p}: thickness {0.45*p:.0f} mm, projection {0.7*p:.0f} mm, face {1.3*p:.0f} to {2*p:.0f} mm, module {p/pi:.1f}")
print("G19 Time to cut a gear on a dividing head with a milling cutter: N=40, m=2 (depth 4.5 mm), 3 passes, feed 30 mm/min [UNVERIFIED], face 20 mm")
tcut=40*3*(20+10)/30; print(f"  {tcut:.0f} min = {tcut/60:.1f} h of cutting")
