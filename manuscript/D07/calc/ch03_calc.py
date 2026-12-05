"""D07 ch03 wheels, axles, bearings, brakes. All strengths ASSUMED (UNVERIFIED)."""
import math
g=9.81
print("A. obstacle: horizontal pull at axle to lift wheel over a step: F/W = sqrt(2Rh-h^2)/(R-h)")
for D in (0.35,0.6,1.0,1.2,1.4):
    R=D/2; row=[]
    for h in (0.05,0.10,0.15):
        row.append(round(math.sqrt(2*R*h-h*h)/(R-h),2) if h<R else None)
    print("D",D,"h=5,10,15cm:",row)
print("\nB. journal (spindle) bending: M=P*a, sigma=32M/(pi d^3); required d=(32 M/(pi sigma))^(1/3)")
a=0.12  # m from wheel load line to shoulder, assumed
IMP=2.0 # dynamic factor assumed
for mat,sig in (("mild steel/wrought iron (sig 60 MPa working, assumed)",60),("oak/ash (sig 8 MPa working, assumed)",8)):
    print(mat)
    for Wk in (200,400,800,1200):   # wheel static load kg
        P=Wk*g*IMP; M=P*a
        d=(32*M/(math.pi*sig*1e6))**(1/3)
        print("  wheel static",Wk,"kg design P",round(P),"N M",round(M,1),"Nm -> d =",round(d*1000,1),"mm")
print("\nC. plain bearing pressure p=P/(d*l), P static wheel load")
for P_kg,d,l in ((200,0.03,0.08),(400,0.04,0.10),(800,0.05,0.12),(1200,0.06,0.15)):
    print(P_kg,"kg d",d,"l",l,"p MPa",round(P_kg*g/(d*l)/1e6,2))
print("\nD. axle friction increment mu*r/R, R=0.6, r=0.025..0.05; mu dry wood-metal .3, greased .05, oiled .03")
for r in (0.025,0.04,0.05):
    print("r",r,[round(mu*r/0.6,4) for mu in (0.3,0.1,0.05,0.03)])
print("\nE. tyre shrink: expansion 12e-6/K from 20 to 550 C")
exp=12e-6*530; print("free expansion",round(exp*100,2),"%")
for Dw in (1.0,1.2,1.4):
    C=math.pi*Dw
    print("wheel dia",Dw,"circ",round(C,3),"m; tyre shorter 0.3%:",round(C*0.003*1000,1),"mm; 0.5%:",round(C*0.005*1000,1),"mm; hot slack at 0.4% short:",round(C*(exp-0.004)*1000,1),"mm")
print("if tyre fully elastic at 0.3% strain stress =",0.003*200e3,"MPa > iron yield -> wood must compress; rule is empirical, test on scrap")
print("\nF. brake design: 2000 kg wagon, 10 % descent, Crr .05: hold-back, required (x2)")
th=math.atan(.10); Fb=g*2000*(math.sin(th)-.05*math.cos(th)); print("Fb",round(Fb),"x2",round(2*Fb))
for mu in (0.2,0.3,0.4):
    N=2*Fb/mu; print("block mu",mu,": total block force",round(N),"N; per rear wheel",round(N/2),"N")
print("screw brake: MA ideal=2 pi r/p; r=0.3 m handle, p=0.015 m:",round(2*math.pi*0.3/0.015,1),"; with eff 0.3:",round(2*math.pi*0.3/0.015*0.3,1),"; 300N hand ->",round(300*2*math.pi*0.3/0.015*0.3),"N axial")
print("lever 6:1 hand 300 N -> block force",1800)
print("\nG. drag shoe holding: shoe under one rear wheel carrying 30% of weight: F=mu*0.3*m g, 2000 kg")
for mu,l in ((.65,'dry'),(.4,'wet'),(.15,'snow'),(.07,'ice')): print(l,round(mu*0.3*2000*g),"N")
print("\nH. heat of a long descent: m g h, 2000 kg, drop 30 m:",round(2000*g*30/1000),"kJ; if braking carries 50% (rest by team):",round(0.5*2000*g*30/1000),"kJ")
print("\nI. side-slope tipping angle atan((track/2)/h_cg)")
for tr in (1.2,1.45):
    print("track",tr,[ (h,round(math.degrees(math.atan(tr/2/h)),1),round(100*tr/2/h)) for h in (1.0,1.5,2.0)])
print("\nJ. two-wheel cart balance: weight on animal = W x/l ; l=2.0 m axle to saddle; 5-10 % target")
for f in (0.05,0.075,0.10): print(f,"-> load CG ahead of axle x =",round(f*2.0,2),"m")
print("shaft load for 800 kg total at 7.5 %:",round(800*0.075),"kg")
print("\nK. beam: bed bearer or axle bed between hubs: simply supported, span 1.2 m, central load 1000 kg design x2 dyn")
P=1000*g*2; L=1.2; M=P*L/4
for mat,sig in (("oak 8MPa",8),("steel 60",60)):
    # square section b=h : S=b^3/6
    b=(6*M/(sig*1e6))**(1/3); d=(32*M/(math.pi*sig*1e6))**(1/3)
    print(mat,"M",round(M),"Nm square side",round(b*1000),"mm  round dia",round(d*1000),"mm")
print("\nL. hand cart: 200 kg load, axle 'behind' balance point: hand load 10-15 %: ",round(200*.10),round(200*.15),"kg")
print("\nM. proof load: 1.5 x rated; wagon rated 1500 kg -> proof 2250 kg; hub temp, 5 km")
print("\nN. wheel rim speed/hub warmth: skip")
print("\nO. Salvaged car axle trailer: chassis 500-700 kg payload (VERIFY) ; tyre pressure lower floats")
