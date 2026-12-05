"""D05 ch 4 calculations: stress and strain, bolt preload and torque, shear, keys, rivets, springs, shaft torsion, fatigue margin.
Run: python3 ch04_strength_fasteners_calc.py > ch04_strength_fasteners_calc.out.txt"""
import math
g=9.81
print("T1 Direct stress sigma = F/A; strain = sigma/E; extension = F L/(A E)")
d=0.012; A=math.pi*d*d/4; F=10000
print(f"  12 mm round steel rod, F=10 kN: A={A*1e6:.1f} mm2, sigma={F/A/1e6:.1f} MPa, extension on 1 m = {F*1/(A*200e9)*1000:.3f} mm")
print("T2 Safety factor on yield: allowable = yield/SF ; mild steel yield 250 MPa [UNVERIFIED], salvaged steel unknown; the table uses 250 as a stand-in, see text")
for SF in (2,3,4): print(f"   SF {SF}: allowable {250/SF:.0f} MPa; max load on 12 mm rod {250e6/SF*A/1000:.1f} kN = {250e6/SF*A/g:.0f} kgf")
print("T3 Bolt: stress area of coarse thread, A_s = pi/4 (d - 0.9382 p)^2 (metric)")
for dd,p in ((6,1.0),(8,1.25),(10,1.5),(12,1.75),(16,2.0),(20,2.5)):
    As=math.pi/4*(dd-0.9382*p)**2
    print(f"  M{dd}x{p}: A_s = {As:.1f} mm2 ; proof-ish load at 60% of 250 MPa yield-like 'plain steel' bolt: {0.6*250*As/1000:.1f} kN [UNVERIFIED grade]")
print("T4 Tightening torque T = K F d, K = 0.2 dry, 0.15 oiled [UNVERIFIED typical]; target preload = 60% of 250*A_s")
for dd,p in ((8,1.25),(12,1.75),(16,2.0)):
    As=math.pi/4*(dd-0.9382*p)**2; F=0.6*250*As
    for K in (0.2,0.15): print(f"  M{dd}: preload {F/1000:.1f} kN, K={K}: T = {K*F*dd/1000:.1f} N m")
print("T5 Joint friction grip: slip load = mu * preload * n; mu 0.15 oiled steel [UNVERIFIED]; M12 above gives", round(0.15*0.6*250*(math.pi/4*(12-0.9382*1.75)**2)/1000,1),"kN per bolt")
print("T6 Bolt in single shear: tau = F/A; allowable 0.5 x allowable tensile")
d=0.012; A=math.pi*d*d/4; allow=250e6/3*0.5
print(f"  12 mm pin, SF 3 on yield, shear allowable {allow/1e6:.0f} MPa: capacity single shear {allow*A/1000:.1f} kN, double shear {2*allow*A/1000:.1f} kN")
print("T7 Bearing (crushing) stress on a pin hole: sigma_b = F/(d t)")
print(f"  12 mm pin through 6 mm plate, F 8 kN: {8000/(0.012*0.006)/1e6:.0f} MPa")
print("T8 Shaft torsion: tau = 16 T/(pi d^3); T = P/omega")
P=2000; n=300; w=n*2*math.pi/60; T=P/w
for d in (0.025,0.030,0.040): print(f"  P=2 kW at 300 rpm: T={T:.1f} N m; d={d*1000:.0f} mm tau={16*T/(math.pi*d**3)/1e6:.1f} MPa")
print("  twist angle theta = T L/(G J), G=80 GPa [UNVERIFIED], J=pi d^4/32, L=1 m, d=30 mm:", round(math.degrees(T*1/(80e9*math.pi*0.03**4/32)),3),"deg")
print("  rule of thumb: keep tau under 20 MPa for a lineshaft with shock [UNVERIFIED planning figure]; min diameter for 20 MPa:",
      round((16*T/(math.pi*20e6))**(1/3)*1000,1),"mm")
print("T9 Key: shear on key  tau = 2T/(d b L); crushing sigma = 4T/(d h L)")
d=0.030;b=0.008;h=0.007;L=0.040
print(f"  shaft 30 mm, key 8x7x40, T={T:.0f} N m: key shear {2*T/(d*b*L)/1e6:.1f} MPa, crushing {4*T/(d*h*L)/1e6:.1f} MPa")
T2=T*5
print(f"  same key at 5x torque (shock/start): shear {2*T2/(d*b*L)/1e6:.1f} MPa, crush {4*T2/(d*h*L)/1e6:.1f} MPa")
print("T10 Rivet joint: shear capacity per rivet = tau A; 6 mm rivets, allowable shear 60 MPa [UNVERIFIED]:")
A=math.pi*0.006**2/4; print(f"  per rivet {60e6*A:.0f} N; rivets for 5 kN: {math.ceil(5000/(60e6*A))}")
print("T11 Helical spring: rate k = G d^4/(8 D^3 n); shear stress tau = 8 F D/(pi d^3) (Wahl factor ignored)")
G=80e9
for d,D,n in ((0.003,0.020,10),(0.004,0.030,8),(0.002,0.015,12)):
    k=G*d**4/(8*D**3*n); 
    print(f"  wire {d*1000:.0f} mm, coil D {D*1000:.0f} mm, {n} turns: k = {k/1000:.2f} N/mm; force at 10 mm {k*0.01:.1f} N; tau at that force {8*k*0.01*D/(math.pi*d**3)/1e6:.0f} MPa")
print("T12 Spring working stress limit ~400 MPa [UNVERIFIED]; max static deflection y = tau pi n D^2/(G d) (Wahl ignored)")
for d,D,n in ((0.003,0.020,10),):
    print(f"  wire {d*1000:.0f} mm D {D*1000:.0f} mm n {n}: y_max = {400e6*math.pi*n*D*D/(G*d)*1000:.1f} mm")
print("T13 Leaf spring/cantilever: tip deflection d = F L^3/(3 E I); F=20 N, strip 25x3 mm, L=0.3 m:")
I=0.025*0.003**3/12; print(f"  I={I*1e12:.1f} mm^4, d = {20*0.3**3/(3*200e9*I)*1000:.1f} mm; root bending stress {20*0.3*0.0015/I/1e6:.0f} MPa")
print("T14 Fatigue: reversed-bending endurance limit approx 0.4-0.5 x tensile strength for polished steel; with notch/rough surface cut by 2-3x [UNVERIFIED]")
print("   tensile 400 MPa: polished 160-200; with 2x notch factor 80-100 MPa")
print("T16 Press-fit/axial: thermal washer: 100 mm steel rod heated 100 K grows", round(11.7e-6*0.1*100*1000,3),"mm; constrained stress = E alpha dT =", round(200e9*11.7e-6*100/1e6),"MPa")
