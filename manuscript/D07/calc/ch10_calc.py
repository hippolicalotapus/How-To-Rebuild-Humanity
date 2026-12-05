"""D07 ch10 lifting, loading, securing. ALL strengths and densities assumed/textbook-from-memory => UNVERIFIED."""
import math
g=9.81
print("A. densities (kg/m3, textbook from memory) -> mass of common loads")
dens={"water":1000,"wheat/grain approx":770,"dry spruce":450,"dry birch/oak approx":650,"green wood approx":900,"stone":2600,"steel/iron":7850,"dry earth":1600,"wet clay":1900,"ice":917}
print(dens)
print("firewood stacked cord 3.62 m3 stacked, solid fraction .65, dry spruce 450:",round(3.62*.65*450),"kg ; birch 650:",round(3.62*.65*650))
print("barrel 200 L water ~",200,"kg + barrel 20 kg")
print("log 30 cm dia x 4 m, green 900:",round(math.pi*.15**2*4*900),"kg ; dry spruce:",round(math.pi*.15**2*4*450))
print("stone block 0.5x0.5x0.5 m:",round(.125*2600),"kg")
print("\nB. fibre rope: break = k D^2 (kN, D mm); k .04 new .02 hand-made/aged (A06 assumed); knots lose ~50% (UNVERIFIED); SWL = break*0.5(knot)/SF, SF=5 (i.e. SWL=10% of break)")
for D in (10,12,16,20,25,32):
    for k,l in ((0.04,'new'),(0.02,'aged')):
        b=k*D*D; swl=b*0.5/5
        print("D",D,l,"break kN",round(b,1),"SWL kN",round(swl,2),"= kg",round(swl*1000/g))
print("\nC. tackle: n supporting parts, eff per sheave 0.9 (assumed): haul T = W/(n eta_total)  simple: eta_total=0.9^(n_sheaves)")
W=500*g
for n in (1,2,3,4,5,6):
    sheaves=n  # approx
    eta=0.9**sheaves if n>1 else 1
    T_ideal=W/n; T=W/(n*eta) if n>1 else W
    print("parts",n,"ideal haul N",round(T_ideal),"with friction",round(T),"line to block load (W+T if hauling line leads from fixed block):",round(W+T))
print("\nD. gin pole: load V (incl hoist line), pole leaning forward angle gamma: C=V/cos g ; backstay horizontal H=V tan g ; guy at 45 deg below horizontal: G=H/cos45")
for V_kg in (250,500,1000):
    V=V_kg*g
    for gam in (10,15,20):
        gr=math.radians(gam); C=V/math.cos(gr); H=V*math.tan(gr); G=H/math.cos(math.radians(45))
        print(V_kg,"kg",gam,"deg: C",round(C/1000,2),"kN H",round(H/1000,2),"G",round(G/1000,2))
print("\nE. Euler buckling of a round pole, pinned both ends: Pcr=pi^2 E I/L^2 ; E 8000 MPa; SF 5; D cm, L m")
for D in (15,20,25,30):
    for L in (4,6,8):
        I=math.pi*(D/100)**4/64; Pcr=math.pi**2*8e9*I/L**2
        print("D",D,"L",L,"Pcr kN",round(Pcr/1000,1),"allow (SF5) kN",round(Pcr/5000,1),"= t",round(Pcr/5000/g,2))
print("\nF. friction lashing: need F_v = m g (a/g/mu - 1) for deceleration a; a=0.8g and 0.5g; mu .3 .5")
for a in (0.8,0.5):
    for mu in (0.3,0.5):
        print("a/g",a,"mu",mu,"F_v / (m g) =",round(a/mu-1,2))
print("blocking instead: load 1000 kg, a=0.8 g -> block force",round(1000*g*0.8),"N, minus friction mu .3:",round(1000*g*(0.8-.3)))
print("\nG. wagon braking deceleration on dry earth locked wheel mu .65: a = ",round(.65*g,2),"m/s2 =.65 g; hard snow .15 g; ice .07 g")
print("\nH. tipping of a load of width b, CG height h: tips when a/g > (b/2)/h ; b=1.2")
for h in (0.6,1.0,1.5,2.0): print("h",h,"a/g",round(0.6/h,2))
print("\nI. cribbing: 10 cm x 10 cm contact across grain, bearing 1.5 MPa (A06 assumed cross-grain): each contact",round(1.5e6*0.01/1000,1),"kN ; 15 cm x 15 cm:",round(1.5e6*0.0225/1000,1),"kN; stack with 2 contacts per layer crossing")
print("\nJ. ramp pull 500 kg barrel up 1:4 ramp w/ rollers mu .05 and sliding .3 and lever for lifting end: ")
th=math.atan(.25)
for mu in (0.05,0.3): print("mu",mu,round(500*g*(math.sin(th)+mu*math.cos(th))),"N")
print("ideal MA = L/h = 4 for 1:4? slope length",round(1/math.sin(th),2),"per rise 1")
print("\nK. rollers: moving 2000 kg on log rollers 10 cm dia, ground and sled; rolling resistance coefficient ~ small; pull assume 0.05 -> N",round(2000*g*.05))
print("\nL. windlass: drum radius 0.1, crank 0.5 m, ideal MA 5; efficiency .7; hand 200 N -> pull",round(200*5*.7),"N =kg",round(200*5*.7/g))
print("rope layers raise radius: 3 layers of 20mm rope on 0.1 radius:",0.1+3*0.02,"m ->MA",round(.5/(.1+.06),2))
print("\nM. lever for lifting: prise bar 2 m with pivot .25 m from load: MA",round(1.75/.25,1),"; hand 300 N lifts",round(300*7/g),"kg-equivalent (bar & pivot only)")
print("\nN. person lifts: unit mass limits 25 kg one person routine, 50 kg two; barrels 200 L water 220 kg needs ramp+")
print("\nO. shear legs: legs L=6 m each, base spread 2 m, apex height ~5.8; compression each leg approx V/(2 cos phi) with phi angle each leg to vertical in the plane normal... plumb case")
V=1000*g
for spread in (1.5,2.0,3.0):
    L=6.0; half=spread/2; hgt=math.sqrt(L*L-half*half); cosphi=hgt/L
    # legs in a vertical plane across: load V shared with leg inclination in the plane across: leg force C = V/(2 cos)
    print("spread",spread,"apex height",round(hgt,2),"each leg C",round(V/(2*cosphi)/1000,2),"kN; sideways thrust at base each",round(V/2*(half/hgt)/1000,2))

print("\nP. max load W on a tackle of n parts using rope of SWL s per part: W = s*n*eta_total, eta=0.9^n (assumed)")
for D in (16,20,25):
    for k,l in ((0.04,'new'),(0.02,'aged')):
        s_kg=k*D*D*0.5/5*1000/g
        print("D",D,l,"rope SWL kg",round(s_kg),[ (n,round(s_kg*n*0.9**n)) for n in (2,3,4,5,6)])
print("\nQ. two-leg sling tension T = W/(2 cos a), a from vertical")
for a in (0,30,45,60,75): print(a,round(1/(2*math.cos(math.radians(a))),3),"x W per leg")
print("\nR. worked: 500 kg log lift: gin pole 20 cm x 6 m: C at 15 deg lean",round(500*g/math.cos(math.radians(15))/1000,2),"kN vs allow 34.5 kN; backstay G 1.86 kN -> rope SWL need >=1.86 kN: D25 new 2.5 kN ok; D20 new 1.6 not")
print("tackle haul: 4 parts W 500 kg: T",round(500*g/(4*0.9**4)),"N; block load W+T",round(500*g+500*g/(4*0.9**4)))
print("\nS. worked: wagon load 1000 kg of sacks, braking on dry earth a=0.65 g; friction mu .3: restraint needed",round(1000*g*(0.65-.3)),"N; design a=0.8g:",round(1000*g*(0.8-.3)))
print("headboard/stakes force at 0.8 g minus friction:",round(1000*g*0.5),"N")
