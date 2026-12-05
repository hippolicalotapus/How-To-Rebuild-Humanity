"""D05 ch 6 calculations: belts, chains, clutches, couplings.
Run: python3 ch06_calc.py > ch06_calc.out.txt
Material strengths and friction coefficients are [UNVERIFIED] planning figures."""
import math
print("T1 Speed ratio: n2 = n1 D1/D2 (no slip); with slip 1 to 3 %")
n1,D1,D2=1200,0.150,0.450
print(f"  {n1} rpm, {D1*1000:.0f} mm driver, {D2*1000:.0f} mm driven: {n1*D1/D2:.0f} rpm; with 2% slip {n1*D1/D2*0.98:.0f} rpm")
print("T2 Belt speed v = pi D n/60; limit 20 m/s flat (library v05 c04 4.2); cast pulley rim limit 25 m/s")
for D,n in ((0.150,1200),(0.450,400),(0.300,1500),(0.600,800)):
    v=math.pi*D*n/60; print(f"  D={D*1000:.0f} mm at {n} rpm: {v:.1f} m/s  {'OVER 20' if v>20 else 'ok'}; {'OVER 25 rim' if v>25 else ''}")
print("  max rpm for 600 mm cast pulley at 25 m/s:", round(25*60/(math.pi*0.6)),"rpm")
print("T3 Open belt length L = 2C + pi/2 (D+d) + (D-d)^2/(4C); crossed: L = 2C + pi/2 (D+d) + (D+d)^2/(4C)")
C=1.5;D=0.45;d=0.15
Lo=2*C+math.pi/2*(D+d)+(D-d)**2/(4*C); Lc=2*C+math.pi/2*(D+d)+(D+d)**2/(4*C)
print(f"  C=1500, D=450, d=150: open {Lo*1000:.0f} mm, crossed {Lc*1000:.0f} mm; library gave 1.57 version ~3957")
print("T4 Wrap angle on small pulley: theta = pi - 2 asin((D-d)/(2C))")
for C in (1.0,1.5,3.0):
    th=math.pi-2*math.asin((D-d)/(2*C)); print(f"  C={C*1000:.0f} mm: theta = {math.degrees(th):.1f} deg = {th:.3f} rad")
print("T5 Tension ratio T1/T2 = exp(mu theta) (ignoring centrifugal); mu leather on iron 0.3 dry [UNVERIFIED], canvas 0.25")
th=math.pi-2*math.asin((D-d)/(2*1.5))
for mu in (0.2,0.3,0.4):
    print(f"  mu={mu}: ratio {math.exp(mu*th):.2f} (theta {math.degrees(th):.0f} deg)")
print("T6 Power P = (T1 - T2) v; for P=2000 W at v=9.4 m/s:")
v=math.pi*0.15*1200/60; Te=2000/v; r=math.exp(0.3*th)
T2=Te/(r-1); T1=T2*r
print(f"  v={v:.2f} m/s, effective pull {Te:.0f} N; with mu 0.3 slack {T2:.0f} N, tight {T1:.0f} N; shaft side load T1+T2 = {T1+T2:.0f} N (feeds ch 5 bearing load)")
print("T7 Flat belt width: b = T1/(sigma_allow t); allowable working tension stress 1.5 to 2.5 MPa for leather [UNVERIFIED], thickness 4 mm")
t=0.004
for sig in (1.5e6,2.5e6):
    print(f"  allowable {sig/1e6} MPa, thickness 4 mm: width = T1/(sigma t) = {T1/(sig*t)*1000:.0f} mm")
print("T8 Centrifugal tension Tc = m' v^2; leather belt 100 mm x 4 mm, density 1000 kg/m3 [UNVERIFIED]")
mp=1000*0.1*0.004
for v in (9.4,15,20,25): print(f"  v={v} m/s: Tc = {mp*v*v:.0f} N; fraction of 500 N tight-side {mp*v*v/500:.0%}")
print("T9 V-belt: effective friction mu' = mu/sin(beta/2), beta=40 deg groove (wedge); mu=0.3")
for beta in (34,38,40): print(f"  groove {beta} deg: mu' = {0.3/math.sin(math.radians(beta/2)):.2f}; ratio on wrap {math.degrees(th):.0f} deg: {math.exp(0.3/math.sin(math.radians(beta/2))*th):.1f}")
print("T10 Static deflection test: a taut string of span L under tension T0 pressed at mid-span by force F deflects y = F L/(4 T0), so T0 = F L/(4 y)")
span=1.5; defl=span*16/1000
print(f"  span {span} m, deflection chosen 16 mm per metre = {defl*1000:.0f} mm [UNVERIFIED rule]: for T0 = 100 N the hanging weight is F = {4*100*defl/span:.1f} N = {4*100*defl/span/9.81:.2f} kg")
print("T11 Chain: pitch circle D = p/sin(180/N); chain speed v = p N n/60; tension F = P/v")
p=0.0127
for N,n in ((11,300),(17,300),(40,100)):
    D=p/math.sin(math.pi/N); v=p*N*n/60; print(f"  p=12.7 mm, N={N}, {n} rpm: D={D*1000:.1f} mm, v={v:.2f} m/s, pull for 1 kW {1000/v:.0f} N")
print("  polygonal speed variation 1 - cos(180/N):", [f"N={N}: {100*(1-math.cos(math.pi/N)):.1f}%" for N in (8,11,17,25)])
print("T12 Chain length in pitches L = 2C/p + (N1+N2)/2 + ((N2-N1)/(2 pi))^2 p/C; N1=17,N2=34,C=40 pitches")
Cp=40;N1=17;N2=34
Lp=2*Cp+(N1+N2)/2+((N2-N1)/(2*math.pi))**2/Cp
print(f"  L = {Lp:.2f} pitches -> {math.ceil(Lp/2)*2} (use even number to avoid offset link)")
print("T13 Chain ratio check: 17/34 at 300 rpm ->",300*17/34,"rpm; sag allowance 2% of centre distance: ", 0.02*40*12.7,"mm")
print("T14 Rope drive: 25 mm cotton rope in grooved sheave, effective friction 0.5 [UNVERIFIED], wrap 180 deg: ratio", round(math.exp(0.5*math.pi),2), "; working tension at an assumed 1 MPa on the rope section:", round(1e6*math.pi*0.0125**2),"N [UNVERIFIED]")
print("T15 Friction clutch: plate T = mu F r_m n_faces; cone T = mu F r_m/sin(alpha)")
for mu,F,rm,n in ((0.3,1000,0.08,2),(0.15,1000,0.08,2)):
    print(f"  mu={mu}, F={F} N, r_m={rm*1000:.0f} mm, {n} faces: T = {mu*F*rm*n:.0f} N m")
print("  cone 12.5 deg half-angle, mu 0.3, axial F 500 N, r_m 100 mm: T =", round(0.3*500*0.1/math.sin(math.radians(12.5)),1),"N m (engagement force is axial)")
print("  kinetic energy of a flywheel of inertia 0.5 kg m^2 from 0 to 300 rpm: E =", round(0.5*0.5*(300*2*math.pi/60)**2,0),"J (the clutch face must absorb at least this much heat on a full engagement)")
print("T16 Engagement time t = I w / T_clutch: I=0.5, w=31.4, T=40 N m ->",round(0.5*31.4/40,2),"s")
print("T17 Coupling misalignment: angular a over flange dia 100 mm, gap measured: a = atan((gmax-gmin)/D)")
for dg in (0.05,0.10,0.20): print(f"  gap spread {dg} mm over 100 mm: {math.degrees(math.atan(dg/100)):.3f} deg")
print("  offset e between shafts: rigid coupling forces bending; flexible coupling allowance 0.1 mm per 100 mm dia [UNVERIFIED]")
print("T18 Straightedge and feeler alignment of two shafts 0.05 mm: bearing load from a 0.05 mm offset with shaft stiffness 2e6 N/m (assumed [UNVERIFIED]):", 0.05e-3*2e6,"N")
print("T19 Lineshaft cone pulleys: step ratios geometric; 3 steps, 400 rpm to 100 rpm: ratio per step", round((100/400)**(1/2),3))
print("T20 Efficiency chain: belt 0.95 x chain 0.9 x bearings 0.98 x 2 =", round(0.95*0.9*0.98**2,3), "; 2 kW in -> ", round(2000*0.95*0.9*0.98**2),"W out")
print("T21 Torque on lineshaft pulley: T = P/w; 2 kW at 300 rpm =", round(2000/(300*2*math.pi/60),1),"N m; belt pull at 300 mm pulley r=0.15: ", round(2000/(300*2*math.pi/60)/0.15),"N")
print("T22 Belt joint: laced joint strength taken as 50 to 60 % of the belt [UNVERIFIED]: tight-side 362 N needs belt rated", round(362/0.55),"N across the joint; scarf length 10 to 15 x thickness [UNVERIFIED] = ", 10*4,"to",15*4,"mm for 4 mm leather")
