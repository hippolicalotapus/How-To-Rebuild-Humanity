# C04 ch04 arithmetic check (task T3). Run: python3 ch04_calc.py > ch04_calc.out.txt
# All E (ground electric field) values and all resistances are ASSUMED for illustration.
import math
print("== Table 1: V = E x L (volts) ==")
Es=(1,5,10,20)
for name,L in (("30 m",0.03),("100 m",0.1),("1 km",1),("10 km",10),("100 km",100),("500 km",500)):
    print(name,[round(E*L,2) for E in Es])
print("== Example 1: 200 km grounded line ==")
print("V",5*200,"I at 20 ohm",5*200/20,"I at 5 ohm",5*200/5,"I at E=10,R=20",10*200/20)
print("== Example 2: house cord/wiring ==")
print("30 m at 20 V/km",20*0.03,"V; 100 m at 20 V/km",20*0.1,"V; ratio line/cord 1000V/0.6V =",round(1000/0.6))
print("== Direction factor: V = E x L x cos(angle) ==")
for a in (0,30,60,90): print(a,"deg ->",round(math.cos(math.radians(a)),3))
print("== Example 3: earth-return telegraph line ==")
rho=1.0e-7 # ohm m, iron, assumed
for d_mm in (3,4,5):
    A=math.pi*(d_mm/2*1e-3)**2
    print(d_mm,"mm iron wire:",round(rho*1000/A,2),"ohm/km")
Rw=rho*1000/(math.pi*(2e-3)**2)  # 4 mm wire
L=100; instr=2*100; earth=2*20
R=Rw*L+instr+earth
print("100 km line, 4 mm iron, two instruments 100 ohm each, two earths 20 ohm each: R=",round(R))
for E in (1,5,10):
    V=E*L; print("E",E,"V",V,"I",round(V/R,2),"A =",round(1000*V/R),"mA")
print("typical sounder working current assumed 20-60 mA; ratio at E=5:",round(1000*500/R/40,1),"x of 40 mA")
print("== Example 4: electric fence ==")
for L in (0.5,2,5): print("fence",L,"km at 10 V/km:",10*L,"V if both ends earthed or gapped, ONE direction")
print("== Example 5: solar array wiring ==")
print("20 m of panel cable, loop area counted as length x 0.5 m; at 20 V/km along 20 m:",20*0.02,"V")
print("== Heating of line: P = I^2 R for 50 A, 20 ohm =",50**2*20,"W (whole loop, spread over 200 km)")
print("== 1989 reference: 9450 MW x 9 h =",9450*9,"MWh =",9450*9/1000,"GWh")
print("== Restore order timing: 8 loads x 5 min =",8*5,"min")
print("== Fence/ gap: spark gap breakdown in air ~3 kV/mm (standard) -> 1000 V needs ~",round(1000/3000*1000),"um")
