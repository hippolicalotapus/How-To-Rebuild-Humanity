"""D05 ch 5 calculations: bearings and lubrication.
Run: python3 ch05_calc.py > ch05_calc.out.txt
Material limits used here are planning figures, [UNVERIFIED] unless the chapter says otherwise."""
import math
print("B1 Projected bearing pressure p = W/(d L)")
for W,d,L in ((400,0.030,0.090),(2000,0.040,0.120),(5000,0.050,0.150)):
    print(f"  W={W} N, d={d*1000:.0f} mm, L={L*1000:.0f} mm (L/d={L/d:.1f}): p = {W/(d*L)/1e6:.3f} MPa")
print("B2 Length needed for a chosen pressure: L = W/(p d); lineshaft 30 mm, load 400 N, allowable 0.7 MPa (plain iron/babbitt, slow, hand-oiled) [UNVERIFIED]")
print(f"  L = {400/(0.7e6*0.030)*1000:.1f} mm (L/d = {400/(0.7e6*0.030)/0.030:.2f})")
print("B3 Journal speed v = pi d n/60 and p*v (MPa*m/s)")
for d,n,W,L in ((0.030,300,400,0.090),(0.050,120,5000,0.150),(0.040,600,2000,0.120)):
    v=math.pi*d*n/60; p=W/(d*L)/1e6
    print(f"  d={d*1000:.0f} mm n={n} rpm: v={v:.3f} m/s, p={p:.3f} MPa, p*v={p*v:.4f} MPa m/s")
print("B4 Petroff friction (full oil film, light load): mu = 2 pi^2 (eta N / p)(r/c); N in rev/s, p in Pa")
for name,eta in (("light oil eta=0.03 Pa s [UNVERIFIED]",0.03),("heavy oil/tallow-thinned eta=0.10",0.10),("cold, oil eta 1.0 at -20C [UNVERIFIED]",1.0)):
    d=0.030; n=300; W=400; L=0.090; r=d/2; c=0.0004/2*0+0.00003  # radial clearance 0.03 mm
    N=n/60; p=W/(d*L)
    mu=2*math.pi**2*(eta*N/p)*(r/c)
    T=mu*W*r; P=T*2*math.pi*N
    print(f"  {name}: mu={mu:.4f}, friction torque {T*1000:.1f} N mm, loss {P:.3f} W")
print("B5 Clearance rule: diametral clearance ~ 0.001 d for an oiled journal; with d=30 mm:", 0.001*30,"mm; ISO H7/f6 on 25 mm gave 0.020 to 0.054 mm (ch 3)")
print("B6 Oil viscosity versus temperature (rule: viscosity roughly halves for each 10 to 12 C rise) [UNVERIFIED]; starting 0.10 Pa s at 40 C")
for T in (40,28,16,4,-8,-20,-32):
    k=(40-T)/11.0
    print(f"  {T:4d} C: about {0.10*2**k:.2f} Pa s ({2**k:.1f} times the 40 C value)")
print("B7 Heat in a bearing: P_loss = mu W v; temperature rise = P/(h A), h 10 W/m2K still air [UNVERIFIED]; A = 4 x d L housing area proxy")
W=400; d=0.030; L=0.090; n=300; v=math.pi*d*n/60
for mu in (0.01,0.05,0.15):
    P=mu*W*v; A=4*d*L; print(f"  mu={mu}: loss {P:.2f} W, rise {P/(10*A):.1f} K above surroundings")
print("B8 Rolling bearing life L10 = (C/P)^3 million revs (ball), exponent 10/3 for roller")
for C,P,n in ((14000,1500,300),(14000,3000,300),(6000,1500,1200)):
    L10=(C/P)**3; h=L10*1e6/(n*60)
    print(f"  C={C} N, P={P} N, {n} rpm: L10 = {L10:.1f} million rev = {h:.0f} h (~{h/2000:.1f} years at 2000 h/yr)")
print("  salvaged bearing of unknown C: treat C as unknown; design by dimension match and test run; see text")
print("B9 Regreasing amount G = 0.005 D B (grams), D outer diameter mm, B width mm [UNVERIFIED rule]")
for D,B in ((62,16),(80,21),(100,25)): print(f"  D={D} B={B}: {0.005*D*B:.1f} g")
print("B10 Thrust collar: friction torque = mu F r_mean; F=1500 N, r_mean=25 mm, mu 0.1 oiled, 0.3 dry [UNVERIFIED]; at 300 rpm")
for mu in (0.1,0.3):
    T=mu*1500*0.025; print(f"  mu={mu}: torque {T:.2f} N m, power {T*300*2*math.pi/60:.1f} W")
print("B11 Alignment: line of bearings, tilt allowance; shaft sag between bearings (self weight) delta = 5 w L^4/(384 E I), 30 mm steel, 2 m span")
d=0.030; I=math.pi*d**4/64; w=7850*math.pi*d*d/4*9.81
print(f"  w={w:.1f} N/m, sag {5*w*2**4/(384*200e9*I)*1000:.3f} mm; span 3 m {5*w*3**4/(384*200e9*I)*1000:.3f} mm")
print("B12 Edge loading from misalignment: tilt of 0.1 mm over a 90 mm bearing =",round(math.degrees(math.atan(0.1/90)),3),"deg; clearance 0.03 mm radial, so 0.1 mm tilt closes the film at one end")
print("B13 Drip feed: 5 drops/min of 0.05 mL =", 5*0.05*60, "mL/h")
print("B14 Babbitt pour: volume of liner 30 mm bore, 3 mm wall, 90 mm long: ", round(math.pi*(0.036**2-0.030**2)/4*0.09*1e6,1),"cm3; mass at 7.3 g/cm3 [UNVERIFIED] ",round(math.pi*(0.036**2-0.030**2)/4*0.09*1e6*7.3,0),"g")
print("B15 Wear: if diametral clearance grows by 0.05 mm in a year, 0.03 mm becomes", 0.03+0.05,"mm (2.7 times); the 0.05 mm per year is an assumed example, not data")
