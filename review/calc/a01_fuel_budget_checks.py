"""A01 fuel and firewood budget checks. Run: python3 review/calc/a01_fuel_budget_checks.py (exit 1 on failure)
Sourced inputs: FAO j4504e08 (Hu dry ~18.5 MJ/kg; constant 2.44; Hu=0 near 88% total moisture; air-dry 13-16 MJ/kg);
UW-Extension FEM 044 (cord 128 ft3; 79 ft3 solid wood = ~62%); basic specific gravity (PSU Extension citing Wood Handbook):
aspen 0.35, paper birch 0.48, black spruce 0.41. 1 ft = 0.3048 m exactly.
Textbook constants (NOT re-checked this run): cp water 4.186, cp ice 2.1 kJ/kgK, fusion 334 kJ/kg.
ASSUMPTIONS: stove efficiency 0.6; open-fire pot efficiency 0.25."""
import sys
fails=0
def chk(n,g,w,t):
    global fails
    ok=abs(g-w)<=t; print(("PASS " if ok else "FAIL ")+f"{n}: got {g:.5g} want {w:.5g} +/-{t}")
    fails+= (not ok)
HD=18.5
def Hu(w): return HD*(1-w)-2.44*w          # MJ per kg of wet wood, w wet-basis fraction
print("w_wb  Hu(MJ/kg)  MJ per kg dry wood")
for w in (0,0.1,0.15,0.2,0.25,0.3,0.4,0.5): print(f"{w:.2f} {Hu(w):7.2f} {Hu(w)/(1-w):7.2f}")
chk("Hu(0.20)",Hu(0.2),14.312,0.001)
chk("Hu(0.50)",Hu(0.5),8.03,0.001)
chk("zero-point w",HD/(HD+2.44),0.8835,0.0001)
chk("dry-basis u=0.25 -> wb",0.25/1.25,0.20,1e-12)
chk("wb 0.20 -> u",0.2/0.8,0.25,1e-12)
ft3=0.3048**3
cord=128*ft3; chk("cord m3",cord,3.6246,0.0001)
chk("1.2x1.2x2.4",1.2*1.2*2.4,3.456,1e-9)
chk("metric cord shortfall %",(cord-3.456)/cord*100,4.65,0.01)
solid=79*ft3; chk("solid m3",solid,2.2370,0.0005); chk("solid fraction",79/128,0.6172,0.0001)
res={}
for sp,sg in (("aspen",.35),("birch",.48),("bspruce",.41)):
    md=sg*1000*solid; E=md*(HD-2.44*0.2/0.8)   # net MJ at w=0.2
    wet=md/0.8; res[sp]=(md,wet,E); print(sp,round(md),round(wet),round(E),round(E/1000,2),"GJ",round(E/1055.056,2),"MMBtu")
chk("aspen dry kg",res["aspen"][0],783.0,0.5); chk("birch dry kg",res["birch"][0],1073.8,0.5)
chk("birch E MJ",res["birch"][2],19211,5); chk("aspen E MJ",res["aspen"][2],14009,5)
chk("aspen/birch",res["aspen"][2]/res["birch"][2],0.7292,0.0005)
# daily wood
Q=2000; day=Q*86400/1e6; chk("2 kW MJ/day",day,172.8,1e-9)
chk("wood kg/day Q=2kW eta0.6 w0.2",day/(0.6*Hu(.2)),20.12,0.02)
print("kg/day table (w=0.2, eta 0.6):")
for q in (500,1000,1500,2000,3000): print(q, round(q*86400/1e6/(0.6*Hu(.2)),1))
# season
S=180;q=1500; MJ=q*S*86400/1e6; chk("season MJ",MJ,23328,0.1)
kg=MJ/(0.6*Hu(.2)); chk("season kg",kg,2716.6,0.5)
for sp in ("birch","aspen"):
    c=kg/res[sp][1]; print(sp,"cords",round(c,2))
chk("birch cords",kg/res["birch"][1],2.02,0.01); chk("aspen cords",kg/res["aspen"][1],2.77,0.01)
# water
q1=4.186*95; chk("kJ heat 1 L 5->100",q1,397.67,0.01)
w1=q1/1000/0.25/Hu(.2); chk("kg wood per L open fire",w1,0.1111,0.0005)
snow=2.1*20+334+4.186*100; chk("kJ per kg snow -20->100",snow,794.6,0.1)
w2=snow/1000/0.25/Hu(.2); chk("kg wood per L from -20 snow",w2,0.2221,0.0005)
chk("20 L/day snow wood kg",20*w2,4.44,0.01)
# moisture by weighing
m0,m1=412.0,331.0   # g wet, g dry
chk("wb moisture sample",(m0-m1)/m0,0.1966,0.0001); chk("db moisture",(m0-m1)/m1,0.2447,0.0001)
sys.exit(1 if fails else 0)
