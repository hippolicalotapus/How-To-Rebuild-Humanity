"""D09 ch03 calculations: power distribution in a works. Inputs invented/assumed (A#)."""
import math
from math import pi, exp, comb
g=9.81
print("== A. Source power (A1: rho 1000, eta wheel 0.60 overshot; central Alberta flows invented)")
for name,Q,H in (("summer",0.060,4.0),("winter (40 % of summer, A2)",0.024,4.0),("freeze-up trough (15 %, A2)",0.009,4.0)):
    P=1000*g*Q*H*0.60
    print(f"  {name:30s} Q {Q:.3f} m3/s H {H} m -> {P:6.0f} W = {P/745.7:4.2f} hp")
print("== B. Machine demand and diversity (A3 invented power per machine, running kW)")
machines = [("lathe, medium",0.40),("lathe, small",0.25),("drill press",0.30),("grindstone",0.40),("saw bench",0.75),("planer/jointer",0.75),("bellows/blower",0.30),("tilt hammer",0.90),("bench shaper",0.30),("pump",0.20)]
tot=sum(p for _,p in machines)
print("  sum of running power of 10 machines: %.2f kW" % tot)
# each machine cutting a fraction u of the time, independent (A4)
for u in (0.3,0.5):
    n=len(machines); avg=tot/n
    for k in range(0,n+1):
        pass
    mean=n*u*avg
    # probability that at most k machines run at once
    cum=0
    out=[]
    for k in range(n+1):
        cum+=comb(n,k)*u**k*(1-u)**(n-k)
        out.append((k,cum))
    k95=[k for k,c in out if c>=0.95][0]; k99=[k for k,c in out if c>=0.99][0]
    print(f"  u={u}: mean demand {mean:.2f} kW; 95 % of the time at most {k95} machines cut together ({k95*avg:.2f} kW avg-size); 99 %: {k99} ({k99*avg:.2f} kW)")
print("  worst case if all start together:", round(tot,2),"kW; with 2x starting factor on the largest:", round(tot+0.90,2))
print("== C. Line-shaft torque, size check and speed (A5 tau allow 20 MPa; keyway & bending margin x1.15)")
for P,n in ((1000,120),(2000,120),(3000,150)):
    w=2*pi*n/60; T=P/w
    d=(16*T/(pi*20e6))**(1/3)
    print(f"  P {P} W at {n} rpm: omega {w:.2f} rad/s, torque {T:6.1f} N m, torsion-only d {d*1000:5.1f} mm, with x1.15 {d*1150:5.1f} mm")
print("  Bending from pulleys and belt pulls usually governs between hangers; D05 ch 4 is the sizing authority.")
print("== D. Flat-belt capstan and width (A6 mu 0.30 leather on iron, working tension 2.0 MPa-equivalent stress, thickness 5 mm)")
mu=0.30
for deg in (120,150,180):
    th=math.radians(deg); r=exp(mu*th)
    print(f"  wrap {deg} deg: T1/T2 = {r:.2f}; fraction of T1 that is effective pull {(r-1)/r:.2f}")
def belt(P,v,deg=180,sigma=2.0e6,t=0.005,mu=0.30):
    th=math.radians(deg); r=exp(mu*th)
    Te=P/v; T1=Te*r/(r-1); T2=T1/r
    w=T1/(sigma*t)
    return Te,T1,T2,w
for P,Dmm,n in ((1500,300,300),(750,200,240),(300,150,240)):
    v=pi*Dmm/1000*n/60
    Te,T1,T2,w=belt(P,v)
    print(f"  {P} W, pulley {Dmm} mm at {n} rpm: belt speed {v:5.2f} m/s, effective pull {Te:6.1f} N, T1 {T1:6.1f}, T2 {T2:6.1f}, width needed {w*1000:5.1f} mm (x2 working allowance -> {2*w*1000:5.1f})")
print("  small-pulley wrap 140 deg, 1500 W, v 4.7 m/s:", [round(x,1) for x in belt(1500,4.71,140)])
print("  bearing load from tight belt pull sum T1+T2 = %.0f N" % (belt(1500,4.71)[1]+belt(1500,4.71)[2]))
print("== E. Speed ratios and countershaft (line shaft 120 rpm to machine 600 rpm)")
for ratio in (5,):
    print("  single step ratio 5: driven pulley 150 mm needs driver", 150*ratio, "mm; too large -> two steps of", round(ratio**0.5,2))
D1=500; d2=D1/ (600/120)**0.5
print("  two-step: first pair 500/224 gives", round(500/224,2),"-> countershaft rpm", round(120*500/224,1), "; second pair 400/180 gives", round(400/180,2), "-> machine rpm", round(120*500/224*400/180,1))
print("  belt slip allowance (A7 2 %) reduces machine rpm to", round(120*500/224*400/180*0.98*0.98,1))
def blen(C,D,d): return 2*C+pi*(D+d)/2+(D-d)**2/(4*C)
print("  open belt length C 3.0 m, D 0.5, d 0.224:", round(blen(3.0,0.5,0.224),3),"m; C 3.0 D 0.4 d 0.18:", round(blen(3.0,0.4,0.18),3),"m")
print("  rule: belt speed over 20 m/s needs checked pulleys (A8); line-shaft 120 rpm with 0.5 m pulley:", round(pi*0.5*2,2),"m/s")
print("== F. Efficiency chain (A9 per-element efficiencies)")
eta_w=0.60; eta_brg=0.97; eta_belt=0.96; eta_gear=0.90
bearings=6; belts=2; 
chain=eta_w*eta_brg**bearings*eta_belt**belts*eta_gear
print(f"  wheel {eta_w}, {bearings} bearings at {eta_brg}, {belts} belts at {eta_belt}, 1 wooden gear pair {eta_gear}: delivered fraction of water power = {chain:.3f}")
print(f"  of the wheel's shaft power, fraction reaching tool = {chain/eta_w:.3f}; cutting power at tool for 1.41 kW summer wheel shaft output:", round(1000*g*0.060*4*0.6*chain/eta_w))
print("  the baseline's 'add 50 % losses': source = cutting x 1.5 -> delivered fraction", round(1/1.5,3))
print("== G. Idle running of a line shaft (A10 journal friction coeff 0.05; 10 m shaft 40 mm, 120 rpm)")
m_shaft=7850*pi*0.02**2*10; m_pull=150
Wt=(m_shaft+m_pull)*g
v_j=pi*0.04*120/60
P_idle=0.05*Wt*v_j
print(f"  shaft mass {m_shaft:.0f} kg + pulleys {m_pull} kg -> dead load {Wt:.0f} N; journal speed {v_j:.3f} m/s; idle friction {P_idle:.0f} W")
Tpull=500*3  # three belts each carrying T1+T2 ~ 500 N, A11
P_live=0.05*(Wt+Tpull)*v_j
print(f"  with three belts pulling (sum of tensions 500 N each) bearing load {Wt+Tpull:.0f} N -> friction {P_live:.0f} W")
print(f"  idle belts and slack-belt drag, per belt A12 20 W: 3 belts {3*20} W; total idle draw about {P_idle+60:.0f} W of a 1413 W summer wheel = {100*(P_idle+60)/1413:.0f} %")
print("  one tool using 0.4 kW through the shaft: wheel shaft must supply", round(400+P_live+60), "W ->", round(400/(400+P_live+60)*100), "% useful")
print("== H. Flywheel for a punching or hammer load (A13)")
E=400.0; cs=0.05
for n in (120,240,360):
    w=2*pi*n/60; I=E/(cs*w*w); r=0.5; m=I/r**2; vrim=w*r
    print(f"  shaft {n} rpm: required I {I:6.2f} kg m2; ring at mean radius 0.5 m mass {m:6.1f} kg; rim speed {vrim:5.2f} m/s")
print("  energy supplied per stroke at 30 strokes/min needs average power", E*30/60, "W")
print("  cast-iron rim speed limit (A14) 25 m/s -> max rpm at r 0.5 m:", round(25/0.5*60/(2*pi)),"rpm; keep to half of that: ", round(12.5/0.5*60/(2*pi)))
print("== I. Stopping time of a line shaft (A15 I = 6 kg m2 at 120 rpm)")
I=6.0; w=2*pi*120/60
KE=0.5*I*w*w
print(f"  kinetic energy {KE:.0f} J; omega {w:.2f} rad/s")
for name,Tq in (("friction only (idle 31 W)",P_idle/w),("belt fork off + 20 N m brake",20),("band brake 50 N m",50),("band brake 100 N m",100)):
    print(f"  {name:32s} torque {Tq:6.2f} N m -> stop in {I*w/Tq:6.1f} s (constant torque)")
for mu_b,deg in ((0.3,270),):
    th=math.radians(deg); print(f"  band brake ratio exp(mu theta) = {exp(mu_b*th):.2f} (mu {mu_b}, wrap {deg} deg) -> hand pull 100 N on slack end gives tight-end tension {100*exp(mu_b*th):.0f} N")
print("  brake drum radius 0.25 m, slack-end hand pull 100 N: torque =", round((100*exp(0.3*math.radians(270))-100)*0.25,1),"N m")
print("== J. Electric option: feeder drop and start current (A16 rho Cu 1.72e-8, 240 V single phase, pf 0.8, motor efficiency 0.75)")
Pm=1500; I=Pm/(0.75*240*0.8)
for A_mm2,L in ((4,60),(6,60),(4,120)):
    R=1.72e-8*2*L/(A_mm2*1e-6)
    print(f"  {Pm} W motor, {A_mm2} mm2 Cu, {L} m run: running current {I:5.1f} A, drop {I*R:5.2f} V = {I*R/240*100:4.1f} %; at 6x start current {6*I:5.0f} A drop {6*I*R:5.1f} V = {6*I*R/240*100:4.1f} %")
print("  breaker must pass starting surge but trip on a fault; see D04 ch 2 and ch 8 for protection ladder")
print("== K. Steam engine fuel (A17 wood 15 MJ/kg, overall thermal-to-shaft 4 %)")
for kW,h in ((2,10),(5,10)):
    E=kW*h*3.6e6; fuel=E/(0.04*15e6)
    print(f"  {kW} kW shaft for {h} h: {kW*h} kWh = {E/1e6:.0f} MJ -> fuel {fuel:.0f} kg of air-dry wood per day")
print("  at 4 % thermal-to-shaft, wood per shaft kWh =", round(3.6e6/(0.04*15e6),1),"kg")
print("== L. Power when the works grows: sum with growth (A18 3 new machines per year)")
base=tot; avg=tot/10
for yr in range(0,6):
    n=10+3*yr
    mean=n*0.4*avg
    print(f"  year {yr}: {n} machines, mean demand at u=0.4 {mean:.2f} kW; against winter wheel {1000*g*0.024*4*0.6/1000:.2f} kW: {'short' if mean>1000*g*0.024*4*0.6/1000 else 'ok'}")
