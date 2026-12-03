"""B07 Ch2 grass-fire arithmetic. Run: python3 review/calc/B07_ch2_grassfire_calc.py
Formulas: Byram I = H*c*w*r (kW/m), H heat yield kJ/kg (18600 used by CSIRO Amicus page, read 2026-12-04),
flame length L = 0.0775*I^0.46 m (Wilson 1980 erratum, USDA INT-292, read 2026-12-04).
Slope: McArthur rule of thumb, rate doubles per 10 degrees upslope (CSIRO Amicus page).
Fuel load w, consumption c, spread r, break factors, work rates are ASSUMED planning values.
"""
H=18600.0; c=0.9
def I(w,r,cc=c): return H*cc*w*r
def L(i): return 0.0775*i**0.46
assert abs(I(0.4,0.5)-3348.0)<1e-6
print("TABLE 1: I (kW/m) and L (m) for c=0.9")
print("w kg/m2 | r m/s | I | L")
rows=[]
for w in (0.2,0.4,0.8):
    for r in (0.1,0.5,1.0,2.0):
        i=I(w,r); rows.append((w,r,i,L(i))); print(f"{w} | {r} | {i:.0f} | {L(i):.1f}")
print("\nWorked example 1: w=0.4 r=0.5 ->",I(0.4,0.5),"kW/m, L=",round(L(I(0.4,0.5)),2),"m")
print("Check: 3348**0.46 =",round(3348**0.46,3))
print("\nTABLE 2: slope doubling r=0.5 flat")
for th in (0,5,10,15,20):
    print(th,"deg ->",round(0.5*2**(th/10),2),"m/s")
print("\nTABLE 3: arrival time t=D/r, D=100 m")
for r in (0.1,0.5,1.0,2.0,4.0): print(r,"m/s ->",round(100/r),"s;  walker 1.5 m/s covers",round(1.5*100/r),"m in that time")
print("\nTABLE 4: firebreak width = k*L for k=2,3,5 (ASSUMED k)")
for (w,r) in ((0.2,0.1),(0.4,0.5),(0.8,1.0),(0.8,2.0)):
    l=L(I(w,r)); print(w,r,round(l,1),[round(k*l,1) for k in (2,3,5)])
print("\nWorked example timing: stakes 20 m apart, 40 s ->",20/40,"m/s")
print("\nWork: perimeter 300x300 m square =",4*300,"m; break 4 m wide ->",4*300*4,"m2; at 15 m2/person-h ->",round(4*300*4/15),"person-h =",round(4*300*4/15/8,1),"person-days of 8 h")
print("same, 2 m wide ->",round(4*300*2/15/8,1),"person-days")
print("\nBackburn strip, 10 m wide, flat, r_back=0.02 m/s assumed ->",10/0.02,"s =",round(10/0.02/60,1),"min")
# I at which flame length 1 m, 2 m, 4 m: I=(L/0.0775)^(1/0.46)
for l in (1,2,4): print("L=",l,"m needs I=",round((l/0.0775)**(1/0.46)),"kW/m")
