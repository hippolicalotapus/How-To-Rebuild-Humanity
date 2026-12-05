"""C01 ch 4 arithmetic. Run: python3 manuscript/C01/calc/ch04_calc.py
Checks only the sums printed in chapter 4. Inputs are named in the chapter.
Nothing here is a measurement of any real shelter. HVL = half-value layer."""
from math import log2, sqrt, pi
# --- Source set A: FM 8-10-7 Table B-1 as carried in D1 (cm per half-value layer)
FM = {"steel":1.8,"brick":5.0,"concrete":5.6,"earth":8.4,"water":12.2,"wood":22.4}
# --- Source set B: OTA, thickness (inches) for a factor of 10, as carried in D1
OTA_in = {"steel":3.7,"concrete":12,"earth":18,"water":26,"wood":50}
OTA10 = {k:v*2.54 for k,v in OTA_in.items()}
OTA = {k:v/log2(10) for k,v in OTA10.items()}   # implied cm per HVL
print("OTA factor-of-10 thickness cm:",{k:round(v,1) for k,v in OTA10.items()})
print("OTA implied HVL cm:",{k:round(v,1) for k,v in OTA.items()})
print("ratio OTA/FM HVL:",{k:round(OTA[k]/FM[k],2) for k in OTA})
print("\nThickness (cm) for PF, both sets   [PF 10,100,1000]")
for name,S in (("FM",FM),("OTA",OTA)):
    for m in S:
        print(name,m,[round(S[m]*log2(p),1) for p in (10,100,1000)])
# brick under OTA not given: scale concrete? NOT done. (brick printed from FM only)
print("\nPF from thickness (cautious OTA set), earth, cm -> PF")
for x in (10,20,30,46,60,70,90,100,120):
    print(x, round(2**(x/OTA['earth']),1), " FM set:", round(2**(x/FM['earth']),1))
print("concrete cm -> PF (OTA / FM)")
for x in (10,15,20,30,40):
    print(x, round(2**(x/OTA['concrete']),1), round(2**(x/FM['concrete']),1))
# --- FM closed shelter 91 cm earth, transmission 0.005
print("\nFM closed shelter: 91 cm earth, TF 0.005 -> PF",1/0.005)
print(" slab FM HVL: HVLs",round(91/FM['earth'],2),"PF",round(2**(91/FM['earth'])))
print(" slab OTA HVL: HVLs",round(91/OTA['earth'],2),"PF",round(2**(91/OTA['earth'])))
print(" slab(FM)/FM-closed =",round(2**(91/FM['earth'])/200,1))
print(" OTA slab vs 200:",round(2**(91/OTA['earth'])/200,2))
# mixed layers example (cautious set)
mix = 20/OTA['concrete']+30/OTA['earth']
print("\nMixed: 20 cm concrete + 30 cm earth, OTA HVLs",round(mix,2),"PF",round(2**mix,1))
mixFM = 20/FM['concrete']+30/FM['earth']
print(" same, FM HVLs",round(mixFM,2),"PF",round(2**mixFM))
# --- loads
rho=1602.0; g=9.81
def kN(h,r=rho): return r*g*h/1000
print("\nEarth load kN/m2 (1602 kg/m3, dry) and wet 1900 (assumed):")
for h in (0.1,0.3,0.45,0.6,0.9,1.2):
    print(h, round(kN(h),2), round(kN(h,1900),2), " kg/m2", round(rho*h))
print("\nLog roof: line load per log = q * spacing; q for 0.9 m earth =",round(kN(0.9),2))
for s in (0.2,0.3,0.4):
    w=kN(0.9)*s; print(" spacing",s,"line load kN/m",round(w,2),"= kg per m run",round(w*1000/g))
for span in (1.0,1.5,2.0):
    print(" span",span,"m, 0.3 m spacing: total on one log kN",round(kN(0.9)*0.3*span,2))
print("Load per prop, 1 m x 1 m grid, kN, for earth 0.3/0.6/0.9:",[round(kN(h)*1,1) for h in (0.3,0.6,0.9)], " tonnes-force",[round(kN(h)/g*1000/1000*1,2) for h in (0.3,0.6,0.9)])
# --- bags
vol=0.015
print("\nBags (0.015 m3 assumed): bags per m3",round(1/vol,1))
for t in (0.3,0.45,0.6,0.9):
    n=t/vol; print(" wall thickness",t,"m: bags per m2 of face",round(n,1),"; kg earth per m2",round(t*rho),"; with 20% extra for loose pack, bags",round(n*1.2,1))
print(" 3 m x 2 m wall face of 0.45 m: bags",round(3*2*0.45/vol),"kg",round(3*2*0.45*rho))
# --- water drum
d=0.57;h=0.88; A=pi*d*d/4; V=A*h*1000
print("\n200 L drum approx: dia 0.57 m, height 0.88 m, volume L",round(V),"; thickness 0.57 m water HVLs OTA",round(57/OTA['water'],2),"PF",round(2**(57/OTA['water']),1),"FM",round(57/FM['water'],2),round(2**(57/FM['water']),1))
print(" floor load of drums side by side, 200 kg on 0.25 m2: kN/m2",round(200*g/1000/0.25,1)," ; one layer of 0.57 m of water as slab",round(kN(0.57,1000),1))
# books/wood
print(" 30 cm of books as wood: HVLs OTA",round(30/OTA['wood'],2),"FM",round(30/FM['wood'],2))
# --- trench volumes
print("\nTrench: width 0.9 m, depth 1.2 m, length per person 0.8 m: m3 per person",round(0.9*1.2*0.8,2),"; for 6 people",round(0.9*1.2*0.8*6,1),"m3; mass tonnes",round(0.9*1.2*0.8*6*rho/1000,1))
print("Soil to cover: 0.6 m over roof 1.4 m wide x 5.2 m long:",round(0.6*1.4*5.2,2),"m3 (",round(0.6*1.4*5.2/vol),"bags)")
# --- air
Vroom=3*4*2.4; n=6
co2=0.020  # m3/h per person at rest, ASSUMED
o2=0.021   # m3/h per person at rest, ASSUMED
print("\nRoom",Vroom,"m3, people",n)
print(" hours to CO2 1% sealed:",round(0.01*Vroom/(co2*n),1)," to 3%:",round(0.03*Vroom/(co2*n),1))
print(" hours to O2 drop 3 points (20.9->17.9) sealed:",round(0.03*Vroom/(o2*n),1))
for lim in (0.005,0.01):
    q=co2/(lim-0.0004); print(" fresh air per person to hold CO2 at",lim*100,"%: m3/h",round(q,1),"= L/s",round(q*1000/3600,2))
print(" room 6 people at 0.5%:",round(6*co2/(0.005-0.0004),1),"m3/h = air changes/h",round(6*co2/(0.005-0.0004)/Vroom,2))
# water and floor
print("\nWater 4 L/person/day (ch3 planning): 6 people 14 days L",6*4*14,"; 30 days",6*4*30)
print("Floor area 1.5 m2/person x 6 =",1.5*6,"m2; room 3x4 =",12,"m2")
# --- measured PF uncertainty (D2 8.6)
a=b=0.15; rel=sqrt(a*a+b*b); print("\nPF=10/0.05=",10/0.05,"rel unc",round(rel,3),"+-",round(10/0.05*rel))
# example: inside 0.30 R/h, outside 12 R/h at same time
print("PF 12/0.30 =",12/0.30)
# --- step down rule: slab PF -> planning PF
print("\nPlanning ceiling rule: min(slab PF from cautious set, 100) unless measured")
