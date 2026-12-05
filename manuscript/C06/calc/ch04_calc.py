# C06 ch04 arithmetic. Hand arithmetic of published formulas; not validated damage thresholds.
import math
c=0.34  # km/s assumed
print("Delay table, s = km/0.34, and count")
for km in [2,5,10,20,30,40,60,80,100,160,320]:
    print(km, round(km/c), round(km/c/60,1))
def p_fit(r_m,E_kt):
    r1=r_m/E_kt**(1/3); px=75000.; rx=290.
    return px*rx/(4*r1)*(1+3*(rx/r1)**1.3)
print("pressure fit (surface-burst form, slant range), kPa; kPa->psi /6.895")
for E,name in [(10,"10 kt"),(440,"440 kt"),(5000,"5 Mt"),(75000,"75 Mt")]:
    row=[]
    for km in [5,10,20,40,80,160,320]:
        row.append((km,round(p_fit(km*1000,E)/1000,3)))
    print(name,row)
# slant range where fit = 1.03 kPa (0.15 psi) and 3.5 kPa
def solve(E,target):
    lo,hi=100.,5e6
    for _ in range(200):
        mid=(lo+hi)/2
        if p_fit(mid,E)>target: lo=mid
        else: hi=mid
    return lo/1000
for E in [10,440,5000,75000]:
    print(E,"kt: 1.03 kPa at",round(solve(E,1030),1),"km; 6.9 kPa at",round(solve(E,6895),1),"km; 20 kPa at",round(solve(E,20000),1),"km")
# 1 psi, 0.15 psi, 3.5 psi in kPa
for psi in [0.04,0.15,0.5,1,2,3.5,8]:
    print(psi,"psi =",round(psi*6.895,2),"kPa")
# error of 3 s/km count vs 2.94
print("count 3 s/km at 100 km:",300,"vs",round(100/c),"diff",round(100/c-300))
# glass flight: not computed. Wait times
print("shelter wait: 2x delay at 40 km",2*round(40/c))
print("--- bands by Table 1 energies (kt): slant range km where fit = 1.03, 6.9, 24.1 kPa")
for L,E in [(10,75),(20,600),(50,9400),(100,75000),(300,2027000)]:
    print(L,"m",E,"kt:",[round(solve(E,t),1) for t in (1030,6895,24130)], "delay s at those:",[round(solve(E,t)/c) for t in (1030,6895,24130)])
print("--- Table 3 direct: kPa by slant km for 75, 600, 9400, 75000 kt")
for km in [5,10,20,40,80,160,320]:
    print(km,[round(p_fit(km*1000,E)/1000,2) for E in (75,600,9400,75000)])
