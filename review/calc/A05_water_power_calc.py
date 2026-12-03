"""A05 water power site calcs. Run: python3 review/calc/A05_water_power_calc.py"""
import math
g=9.81
print("== Power table P=g*Q*H*eff (W), eff 0.65 overshot, 0.45 breastshot, 0.30 undershot")
for eff,name in((0.65,'overshot'),(0.45,'breastshot (mid-range)'),(0.30,'undershot')):
    print(name,eff)
    print("Q\\H  "+"  ".join(f"{h:>6}" for h in(1.5,2,3,4,5)))
    for q in(10,20,40,80):
        print(f"{q:>4} "+"  ".join(f"{g*q*h*eff:6.0f}" for h in(1.5,2,3,4,5)))
# worked example original: 40 L/s, 3 m, 0.65 ; original used 9.8
print("orig example 9.8:",9.8*40*3*0.65," with 9.81:",g*40*3*.65, " net head 5-10% loss 3*0.925:",g*40*3*.925*.65)
print("after 15% drivetrain:",g*40*3*.65*.85)
# torque
rpm=8.8; w=rpm*2*math.pi/60; print("rad/s",w,"orig 0.105 factor",rpm*0.105,"torque",760/w,"equiv kg at 1 m",760/w/g)
# weir
C_ideal=(2/3)**1.5*math.sqrt(g); print("C ideal broad-crested",C_ideal)
for C in(C_ideal,1.45,1.84):
    print("C",round(C,3),"q per m at H=0.3:",C*0.3**1.5)
for C in(C_ideal,1.45):
    print("C",round(C,3),"L for 3 m3/s at H=0.3:",3/(C*0.3**1.5))
print("H table (q per m crest, ideal / practical 1.45):")
for H in(0.1,0.2,0.3,0.4,0.5):
    print(H, round(C_ideal*H**1.5,3), round(1.45*H**1.5,3))
print("Crest width for Q at H=0.3 practical 1.45:")
for Q in(1,2,3,5): print(Q, round(Q/(1.45*0.3**1.5),1), round(Q/(C_ideal*0.3**1.5),1))
# float method
print("float: width 4, mean depth .3, v=10/20s=0.5 ->",4*.3*.5*.8*1000,"L/s")
# wind density
rho0=101325/(287.05*288.15); rhow=101325/(287.05*(273.15-25)); rhos=101325/(287.05*(273.15+25))
print("rho 15C",rho0,"-25C",rhow,"+25C",rhos,"ratio w/s",rhow/rhos, "0.5rho",0.5*rho0)
# pondage: batch milling
# 10 L/s steady winter, head 3 m; stored 8h/day run? ponded volume
print("Power at 10 L/s,3 m,.65:",g*10*3*.65)
print("Pond 200 m2 draw down 0.3 m ->",200*0.3*1000,"L; at 40 L/s lasts",200*.3*1000/40/60,"min")
# stage/flow: 1.0 m wide headrace? Manning optional skip
