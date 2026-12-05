"""D05 ch 8 calculations: screw threads, lead screws and screw cutting.
Run: python3 ch08_calc.py > ch08_calc.out.txt
Friction, allowable stress and cutting-speed inputs are [UNVERIFIED] planning figures."""
import math, itertools
from fractions import Fraction
from math import pi, sin, cos, tan, atan, sqrt, radians, degrees
print("S1 ISO metric 60 deg thread: H=0.866025p; external depth 0.6134p (rounded root 0.6134p ~ 5H/8); d1 = d - 1.0825p; d2 = d - 0.6495p; tap drill ~ d - p")
for d,p in ((6,1.0),(8,1.25),(10,1.5),(12,1.75),(16,2.0),(20,2.5),(10,1.25)):
    H=0.866025*p; As=pi/4*(d-0.9382*p)**2
    pct=(d-(d-p))/(2*0.6495*p)*100
    print(f"  M{d}x{p}: H={H:.3f}, depth {0.6134*p:.3f}, d2={d-0.6495*p:.3f}, d1={d-1.0825*p:.3f}, tap drill {d-p:.2f}, thread engaged {pct:.0f}%, stress area {As:.1f} mm2 (ch 4 table: M12 84.3)")
print("S2 Pitch from threads per inch p = 25.4/TPI; Whitworth 55 deg depth 0.6403p, UN 60 deg external depth 0.6134p (UN) / 0.6495p sharp")
for tpi in (8,10,11,12,13,16,18,20,24):
    p=25.4/tpi; print(f"  {tpi} TPI: p={p:.4f} mm; Whitworth depth {0.6403*p:.3f}; 60 deg depth {0.6134*p:.3f}")
print("S3 Helix wrap for marking a thread on a bar: tan(lambda) = L/(pi d); paper triangle base = pi d, height = L")
for d,L in ((10,1.5),(20,2.5),(30,6.0),(12,1.27)):
    print(f"  d={d} L={L}: lambda={degrees(atan(L/(pi*d))):.2f} deg, base {pi*d:.2f} mm, height {L}")
print("S4 Change gears: leadscrew L; thread p; gear ratio (driver on spindle / driven on leadscrew) = p/L")
gearset=[20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95,100,127]
def search(target,maxn=6):
    sols=[]
    for a,b,c,d in itertools.product(gearset,repeat=4):
        if a==b or c==d: pass
        if Fraction(a*c,b*d)==target: sols.append((max(a,b,c,d),a,b,c,d))
    sols=sorted(set(sols)); return sols[:maxn]
def one(target):
    return [(a,b) for a in gearset for b in gearset if Fraction(a,b)==target]
for L,name in ((Fraction(3),"3 mm"),(Fraction(254,80),"8 TPI = 3.175 mm")):
    print(f" Leadscrew {name}:")
    for lab,p in (("1.0 mm",Fraction(1)),("1.25 mm",Fraction(5,4)),("1.5 mm",Fraction(3,2)),("2.0 mm",Fraction(2)),("20 TPI",Fraction(254,200)),("16 TPI",Fraction(254,160)),("13 TPI",Fraction(254,130)),("11 TPI",Fraction(254,110)),("8 TPI",Fraction(254,80))):
        r=p/L
        s1=one(r); s2=search(r,2)
        print(f"  {lab}: pitch {float(p):.4f} mm, ratio {r} = {float(r):.6f}; one stage: {s1[:1]}; compound a/b x c/d (smallest 2): {[x[1:] for x in s2]}")
print("S5 The 20 TPI to 3 mm case: p/L = 1.27/3 = 127/300")
r=Fraction(127,300); print(f"  {r} = {float(r):.6f}; 127/100 x 20/60 = {127*20/(100*60):.6f}; 127/60 x 20/100 = {127*20/(60*100):.6f}")
print("  check: leadscrew turns per spindle turn", float(r), "-> carriage travel per spindle turn", 3*127/300, "mm = 20 TPI pitch", 25.4/20)
print(f"  127 teeth = 5 x 25.4 exactly: 127/5 = {127/5}; so 127 transposes inch to metric")
print("S6 Error of approximate ratios (cumulative pitch error over 25.4 mm of thread)")
for lab,pitch_cut,target in (("20/48 for 20 TPI on 3 mm",3*20/48,1.27),("5/12 of 3 mm = 1.25 for 20 TPI",3*5/12,1.27),("exact 127/300",3*127/300,1.27),("1/2 for 1.5 mm",1.5,1.5)):
    err=(pitch_cut-target)/target*100; print(f"  {lab}: cut pitch {pitch_cut:.5f} mm, error {err:+.3f} %, over 25.4 mm {(pitch_cut-target)*25.4/target:+.3f} mm, over 100 mm {(pitch_cut-target)*100/target:+.3f} mm")
print("  A 20 TPI nut will not run on a screw cut with 1.25 mm pitch: after 20 turns mismatch =", 20*(1.27-1.25), "mm")
print("S7 Thread-dial rule: repeat interval; with ratio p/L = n/q (reduced) the half-nut may close only at every q-th mark [UNVERIFIED rule]")
for lab,p,L in (("1.5 mm on 3 mm",1.5,3),("1.0 mm",1.0,3),("1.25 mm",1.25,3),("20 TPI",1.27,3),("2.0 mm",2,3)):
    f=Fraction(p).limit_denominator(1000)/Fraction(L); print(f"  {lab}: p/L = {f}")
print("S8 Cutting passes: cumulative depth after pass n of N: D sqrt(n/N) (constant-area rule, [UNVERIFIED]); infeed along compound at 29.5 deg = depth/cos(29.5)")
for lab,p in (("M10x1.5",1.5),("M20x2.5",2.5),("M6x1.0",1.0)):
    D=0.6134*p; N=8 if p<2 else 12
    c=[D*sqrt(n/N) for n in range(1,N+1)]
    print(f"  {lab}: depth {D:.3f} mm, {N} passes; cumulative:",", ".join(f"{x:.3f}" for x in c),f"; compound infeed final {D/cos(radians(29.5)):.3f} mm")
print("S9 Spindle speed and carriage speed for screw cutting (hand-cut, safe)")
for d,p,rpm in ((10,1.5,60),(20,2.5,40),(30,6,25)):
    v=pi*d*rpm/1000; fr=p*rpm; print(f"  d={d} mm p={p} at {rpm} rpm: surface speed {v:.1f} m/min, carriage {fr:.0f} mm/min = {fr/60:.2f} mm/s; 30 mm thread takes {30/(fr/60):.0f} s")
print("S10 Three-wire measurement: M = E + W(1 + 1/sin(a/2)) - (p/2) cot(a/2); best wire W = p/(2 cos(a/2)); E = d2 (pitch diameter)")
for lab,d,p,a in (("M10x1.5",10,1.5,60),("M20x2.5",20,2.5,60),("M12x1.75",12,1.75,60),("1/2-12 BSW",12.7,25.4/12,55),("1/2-13 UNC",12.7,25.4/13,60)):
    ah=radians(a/2); W=p/(2*cos(ah)); dep=0.6495*p if a==60 else 0.6403*p
    E=d-dep; M=E+W*(1+1/sin(ah))-p/2/tan(ah)
    print(f"  {lab}: E={E:.3f}, best wire {W:.3f} mm, M={M:.3f} mm")
print(f"  60 deg identity check M = D - 1.5155p + 3W for M10x1.5: {10-1.5155*1.5+3*0.57735*1.5:.3f} mm")
print("S11 Square-thread screw / press / jack: T = F dm/2 (L + pi mu dm)/(pi dm - mu L); eta = F L/(2 pi T); self-locking if tan(lambda) < mu")
def screw(F,dm,L,mu,collar_r=0.0,muc=0.0):
    T=F*dm/2*(L+pi*mu*dm)/(pi*dm-mu*L); Tc=F*muc*collar_r; return T,Tc
for lab,dm,L,mu in (("square 30x6 (dm 27)",27,6,0.15),("square 30x6 oiled mu 0.10",27,6,0.10),("two-start 30, lead 12",27,12,0.15),("fine 20x2.5 (dm 18.75)",18.75,2.5,0.15)):
    F=10000
    T,Tc=screw(F,dm/1000,L/1000,mu,0.015,0.15)
    eta=F*(L/1000)/(2*pi*T); lam=atan(L/(pi*dm))
    print(f"  {lab}: F=10 kN: thread torque {T:.1f} N m, collar torque (r 15 mm, mu 0.15) {Tc:.1f}, eta(thread) {eta:.2f}, tan(l)={tan(lam):.3f} mu={mu} -> {'self-locking' if tan(lam)<mu else 'overhauls'}; hand force on 400 mm bar {(T+Tc)/0.4:.0f} N")
mu=0.15; print(f"  Acme/trapezoid 29/30 deg flank: effective mu = mu/cos(14.5) = {mu/cos(radians(14.5)):.3f}")
print("  Press example: 200 N on a 400 mm bar = 80 N m, 30x6 square, mu 0.15, collar 0.15 x 15 mm:")
dm=0.027;L=0.006;mu=0.15
K=(dm/2*(L+pi*mu*dm)/(pi*dm-mu*L))+0.15*0.015; F=80/K; print(f"    axial force {F/1000:.1f} kN (ideal no-friction {2*pi*80/L/1000:.1f} kN)")
print("S12 Nut thread strength: shear stripping tau = F / (0.5 pi d Le)... planning; bearing pressure on flanks pb = F/(pi dm h n), h = p/2, n = Le/p")
F=20000; d=30; dm=27; p=6
for Le in (20,30,45):
    n=Le/p; h=p/2; pb=F/(pi*dm*h*n); tau=F/(pi*d*0.5*Le)
    print(f"  F=20 kN, d=30, p=6, Le={Le} mm ({Le/d:.1f} d): flank pressure {pb:.1f} MPa (bronze-on-steel limit ~10-15 MPa? [UNVERIFIED]); shear {tau:.1f} MPa")
print("S13 Lead screw growth with temperature (ch 3): dL = alpha L dT, alpha steel 11.7e-6/K")
for L,dT in ((1.0,5),(1.0,10),(0.3,10)): print(f"  L={L} m, dT={dT} K: {11.7e-6*L*1000*dT*1000:.1f} um = {11.7e-6*L*1000*dT:.3f} mm")
print("S14 Leadscrew pitch error to effect on a 1.5 mm thread: pitch error e per 25 mm of leadscrew -> same error on the product")
for e in (0.01,0.05,0.1): print(f"  {e} mm per 25 mm of leadscrew = {e/25*100:.2f} %; error over 100 mm of thread = {e*4:.2f} mm")
print("S15 Tap geometry: 3 or 4 flutes, relief; hole for 'thread engagement' at 75 to 80 %; blank diameter = major diameter, chamfer length 3 to 5 pitches [UNVERIFIED]")
for d,p in ((8,1.25),(10,1.5),(12,1.75)): print(f"  M{d}: chamfer length {3*p:.1f} to {5*p:.1f} mm; drill {d-p:.2f} mm leaves {(p/(2*0.6495*p))*100:.0f} % thread")
print("S16 Screw micrometer / micrometer screw: least count = pitch / divisions; 0.5 mm / 50 = {:.1f} um; 1.27 mm (20 TPI) / 50 = {:.1f} um; 1.27/127 = {:.0f} um".format(0.5/50*1000,1.27/50*1000,1.27/127*1000))
print("S17 Differential screw: pitches p1 (right) and p2 (left or finer), net advance per turn = p1 - p2")
for p1,p2 in ((1.5,1.25),(1.27,1.0),(1.0,0.75)): print(f"  p1={p1} p2={p2}: advance {p1-p2:.3f} mm/turn, mechanical advantage on a 300 mm handle {2*pi*300/(p1-p2):.0f}")
print("S18 Vice screw stress: 25 mm square screw, 15 kN, minor dia 20 mm: tension stress {:.1f} MPa; with torsion shear at 60 N m, tau = 16T/(pi d^3) = {:.1f} MPa".format(15000/(pi/4*20**2), 16*60e3/(pi*20**3)))
print("S19 Worked example: 20 TPI, p=1.27 mm, 60 deg UN external thread")
p=1.27; D=0.6134*p
print(f"  depth {D:.3f} mm; 8-pass cumulative depths:", ", ".join(f"{D*sqrt(n/8):.3f}" for n in range(1,9)), f"; compound final {D/cos(radians(29.5)):.3f}")
print(f"  best wire {p/(2*cos(radians(30))):.3f} mm; d2 (12 mm) = {12-0.6495*p:.3f}; M = {12-0.6495*p+p/(2*cos(radians(30)))*3-0.866025*p:.3f} mm")
print(f"  gears: 127/100 x 20/60 = {127*20/(100*60):.6f}; carriage per spindle turn {3*127*20/(100*60):.4f} mm")
