"""D07 ch08 water transport. Archimedes, stability of box hulls, rafts, ferry forces. Densities/assumptions UNVERIFIED."""
import math
g=9.81; rho=1000
print("A. flat-bottom box hull L x B, depth of immersion d: displacement kg = rho L B d (box approx; real hull has rocker -> use 0.74 waterplane coefficient (A05 gives 4 m2 for 4.5 x 1.2))")
for L,B,H,mass in ((4.5,1.2,0.40,125),(6.0,1.8,0.6,300),(10.0,3.0,0.8,1200)):
    Cb=0.74
    print("hull",L,B,H,"empty",mass,"kg")
    for fb in (0.15,0.20,0.25,0.30):
        d=H-fb
        disp=rho*L*B*d*Cb
        print("  freeboard",fb,"draft",round(d,2),"displ kg",round(disp),"cargo kg",round(disp-mass))
print("per 10 cm draft (TPC-like): 4.5x1.2 box:",round(rho*4.5*1.2*0.1*0.74),"kg ; A05 says ~0.4 t")
print("\nB. stability of a box (rectangular barge) GM = B^2/(12 d) - (KG - d/2) ; KG centre of gravity above keel")
def GM(B,d,KG): return 0.7*B*B/(12*d)-(KG-d/2)   # 0.7 = conservative waterplane inertia factor (hull is not a box)
for B,d,KG in ((1.2,0.20,0.25),(1.2,0.20,0.40),(1.2,0.25,0.50),(1.8,0.30,0.45),(1.8,0.30,0.9),(3.0,0.5,0.8)):
    print("B",B,"draft",d,"KG",KG,"GM",round(GM(B,d,KG),3),"m",'STABLE' if GM(B,d,KG)>0.05 else 'UNSTABLE/poor')
print("\nC. heel from off-centre load: tan(phi)=w*y/(Delta*GM): load w kg at y m off centre, Delta displacement")
for w,y,Delta,B,d,KG in ((100,0.4,700,1.2,0.2,0.3),(100,0.4,700,1.2,0.2,0.45),(200,0.5,1500,1.8,0.3,0.45)):
    gm=GM(B,d,KG); phi=math.degrees(math.atan(w*y/(Delta*gm)))
    print("w",w,"y",y,"Delta",Delta,"GM",round(gm,3),"heel deg",round(phi,1))
print("\nD. person standing in a small boat raises KG; GM loss: 80 kg at 1.0 m above keel in a 4.5x1.2 skiff displacing 700 kg (draft .2): ")
Delta=700; KG0=0.25
KG1=(Delta*KG0+80*1.0)/(Delta+80); print("KG",round(KG1,3),"GM before",round(GM(1.2,0.2,KG0),3),"after",round(GM(1.2,0.2+80/(rho*4.5*1.2*.74),KG1),3))
print("\nE. raft: net buoyancy per m3 of log = (1000-rho_w)  kg: dry spruce 450 ->550; green 900 ->100; birch dry 650 -> 350")
for n,r in (("dry spruce",450),("green wood",900),("dry birch",650)):
    print(n,"net lift kg per m3",1000-r)
print("raft of 20 logs 25 cm dia x 6 m dry spruce: vol",round(20*math.pi*.125**2*6,2),"m3 ; mass",round(20*math.pi*.125**2*6*450),"; max displacement full submerge",round(20*math.pi*.125**2*6*1000),"; cargo to submerge 50 % of volume:",round(20*math.pi*.125**2*6*(500-450)))
print("cargo at 25 % of volume above water (75% submerged):",round(20*math.pi*.125**2*6*(750-450)),"kg")
print("\nF. rowing speed and power: drag ~ 0.5 rho Cd A v^2; hull speed limit 1.34*sqrt(L ft) knots -> 2.43*sqrt(L m) km/h")
for L in (4.5,6,10): print("L",L,"hull speed km/h",round(2.43*math.sqrt(L),1))
print("loaded skiff speeds: rower 4 km/h typical (assumed); against current 1 m/s (3.6 km/h) net",round(4-3.6,1),"km/h; with current 0.5 m/s:",round(4-1.8,1))
print("\nG. downstream drift: day distance at 1 m/s current, 8 h: ",round(1*3.6*8),"km ; at 0.5:",round(.5*3.6*8))
print("\nH. towing from bank: tow force = hull drag ~ approx 0.5 rho Cd A v^2 ; scow wetted frontal A=B*d=1.8*.3=.54 m2, Cd .5 (assumed) at 1 m/s relative:",round(0.5*rho*0.5*0.54*1))
print("   at 1.5 m/s:",round(0.5*rho*0.5*0.54*2.25),"N; horse Fs 490 N")
print("\nI. reaction ferry (A06): F=0.5 rho v^2 A CN, scow 4 m2, CN .6; T=F L/(4 d)")
for v in (1.0,1.5,2.0):
    F=0.5*rho*v*v*4*0.6; print("v",v,"F kN",round(F/1000,2),"T L=100,d=L/20",round(F*100/(4*5)/1000,1),"d=L/15",round(F*100/(4*100/15)/1000,1))
print("\nJ. stream speed by float 10 m: 1 m/s=10 s; 1.5 m/s 6.7 s")
print("\nK. waves and freeboard: wave height from wind: none computed")
print("\nL. capsize: 1-10-1: not computed")
print("\nM. landing ramp: slope for loading a barrel/handcart: 1:4 25 %; wagon ramp 1 in 6-8 = ",round(100/6,1),round(100/8,1),"%")
print("\nN. buoyant aid: jug of 4 L sealed gives 4 kg lift less jug mass .1 -> ~3.9 kg; flotation needed ~ 7-10 kg for adult head (UNVERIFIED); jugs:",math.ceil(10/3.9))
print("\nO. scow loading test: freeboard marks every 5 cm; load line at 20 cm freeboard for 4.5x1.2 skiff -> cargo, A05: 500-650 kg")
d=0.40-0.20; print("displ at 20 cm freeboard (Cb .74):",round(rho*4.5*1.2*d*.74),"kg; minus hull 125 =",round(rho*4.5*1.2*d*.74-125),"kg")
