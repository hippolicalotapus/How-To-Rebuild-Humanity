"""D07 ch06: route and bridge rating arithmetic. All strengths ASSUMED (A06 ch1: Fb planning 4.5 MPa design target, E 8000 MPa, spruce 7 kN/m3 green)."""
import math
g=9.81
SIG=4.5   # MPa design target (A06 pass-2 B3)
GAM=7.0   # kN/m3 green spruce (assumed)
def S(D): return math.pi*D**3/32      # D in mm -> mm3
def stress(D,L,P,deck,spacing=0.7,dead=True):
    # D cm, L m, P kN wheel at midspan on one stringer, deck thickness m, stringer spacing m
    Dm=D/100
    wd=GAM*math.pi*Dm**2/4 + GAM*deck*spacing if dead else 0
    M=(P*L/4 + wd*L*L/8)*1e6  # N.mm  (kN.m *1e6)
    return M/S(D*10)
def Pallow(D,L,deck,spacing=0.7,dead=True,sig=SIG):
    Dm=D/100
    wd=GAM*math.pi*Dm**2/4 + GAM*deck*spacing if dead else 0
    Mcap=sig*S(D*10)/1e6   # kN.m
    P=4*(Mcap-wd*L*L/8)/L
    return max(P,0)
print("A. recheck: stress MPa, P=10 kN")
for L,D in ((2,23),(3,26),(4,29),(4,30),(5,31),(6,33)):
    print(L,D,"wheel only",round(stress(D,L,10,0,dead=False),2),"+dead 10cm",round(stress(D,L,10,.10),2),"+dead 20cm",round(stress(D,L,10,.20),2))
print("\nB. allowable design wheel load (kN, incl impact), strict, deck 0.20 m (two layers), spacing 0.7")
Ds=(24,28,30,32,34,36,40)
print("L\\D",Ds)
for L in (2,3,4,5,6):
    print(L,[round(Pallow(D,L,.20),1) for D in Ds])
print("\nC. same, deck 0.10 m")
for L in (2,3,4,5,6):
    print(L,[round(Pallow(D,L,.10),1) for D in Ds])
IMP=1.5
def gross_t(Pd):   # design wheel (incl 1.5 impact) -> static gross wagon tonnes, rear axle takes 2/3 of gross
    wheel_static=Pd/IMP; axle=2*wheel_static; gross=axle/(2/3)
    return gross/g*1000/1000   # kN->t (kN/9.81 = t)
print("\nD. posted GROSS wagon limit (t) = design wheel/1.5*2/(2/3)/9.81, deck 0.20 strict")
for L in (2,3,4,5,6):
    print(L,[round(gross_t(Pallow(D,L,.20)),2) for D in Ds])
print("\nE. shared case (worst stringer takes 0.6 of wheel; ASSUMED) -> allowable wheel = Pallow/0.6 ; gross t, deck 0.20")
for L in (2,3,4,5,6):
    print(L,[round(gross_t(Pallow(D,L,.20)/0.6),2) for D in Ds])
print("\nF. worked: 4 m span, 32 cm, deck 20cm strict")
P=Pallow(32,4,.20); print("allow wheel kN",round(P,2),"gross t",round(gross_t(P),2),"stress at 10kN",round(stress(32,4,10,.20),2))
print("   wagon 3 t gross: rear axle 2 kN... wheel design",round(3*g*(2/3)/2*IMP,2),"kN -> stress",round(stress(32,4,3*g*(2/3)/2*IMP,.20),2),"MPa")
print("\nG. spring posting: halve limit. 4 m 32 cm: ",round(gross_t(P)/2,2),"t")
print("\nH. deck plank allowable wheel (kN, patch 25 cm wide plank, one plank takes whole wheel), sigma 4.5 MPa: P=4*sig*S/L, S=b t^2/6")
print("t cm\\span m: 0.6 .7 .8 .9 1.0")
for t in (8,10,12,14):
    b=250; Sx=b*(t*10)**2/6
    print(t,[round(4*SIG*Sx/(s*1000)/1000,1) for s in (.6,.7,.8,.9,1.0)])
print("rule t>=spacing/7 -> spacing max for t:",[ (t,round(7*t/100,2)) for t in (8,10,12,14)])
print("\nI. equivalent level distance of a climb: h/Crr (extra work m g h = m g Crr x d)")
for c in (0.02,0.05,0.08):
    print("Crr",c,"10 m rise ~",round(10/c),"m ; 30 m rise ~",round(30/c),"m")
print("\nJ. offtracking of rear wheel on curve: ~ Lw^2/(2R) ; Lw=3 m wheelbase (fifth wheel wagon) ")
for R in (8,10,15,20,30): print("R",R,"off",round(9/(2*R),2),"m")
print("\nK. stream speed by float over 10 m: v=10/t")
for t in (5,6.7,8,10,15,20): print(t,"s ->",round(10/t,2),"m/s")
print("\nL. grade rod lift & road crown: 4 m road half-width 2 m crown 4% =",2*0.04*100,"cm")
print("\nM. travel time at 4 km/h and 5 km/h for 24 km:",round(24/4,1),round(24/5,1))
print("\nN. min stopping sight distance 8 km/h dry earth 2.6 m, ice 5% 14.8 m: use x2 =",2*2.6,2*14.8)
print("\nO. rise per 3 m board: 5,8,10,12,15 %",[round(3*x,1) for x in (5,8,10,12,15)],"cm")
print("\nP. stringer count: 3.5 m deck at 0.7 m spacing:",round(3.5/0.7)+1)
print("\nQ. culvert cover slab 12 cm on 0.60 gap, A06 gave 0.44 MPa; recheck t=12cm,L=.6, 23.2 kPa")
w=23.2; Lc=.6; M=w*Lc**2/8; Sm=0.12**2/6; print("stress MPa",round(M/Sm/1000,2))
print("\nR. effect of rot on 4 m, 32 cm stringer, deck 0.20, strict gross t")
for rot in (0,1,2,3,4,6): 
    De=32-2*rot; print("rot rim cm",rot,"Deff",De,"gross t",round(gross_t(Pallow(De,4,.20)),2))
print("\nS. 2.0 t gross wagon needs strict diameter at spans (deck .20): ")
for L in (2,3,4,5,6):
    for D in range(20,60):
        if gross_t(Pallow(D,L,.20))>=2.0: print(L,"m ->",D,"cm");break
print("\nT. 3.0 t gross:")
for L in (2,3,4,5,6):
    for D in range(20,70):
        if gross_t(Pallow(D,L,.20))>=3.0: print(L,"m ->",D,"cm");break
print("\nU. 1.0 t gross (light cart):")
for L in (2,3,4,5,6):
    for D in range(18,70):
        if gross_t(Pallow(D,L,.20))>=1.0: print(L,"m ->",D,"cm");break
