"""B06 Ch2 rain catchment calculations. Run: python3 B06_ch2_water_calc.py"""
import math
# 1. yield L = plan area m2 * rain mm * C
def yield_L(A,R,C): return A*R*C
print("Yield table (L) C=0.8; rows plan area m2, cols rain mm")
for A in (10,20,30,40):
    print(A,[round(yield_L(A,R,0.8)) for R in (5,10,20,50,100)])
# example: 30 m2, 2000 mm/yr, C 0.8
print("annual 30m2 2000mm C.8:",yield_L(30,2000,0.8))
print("per day:",yield_L(30,2000,0.8)/365)
# 2. first flush 0.2 L/m2 (10 L per 50 m2)
for A in (20,30,50): print("first flush",A,"m2:",A*10/50,"L")
# 3. Demand/storage: 6 people x 5 L/d drinking+cooking min; 10 L/d comfortable
for n,q in ((6,5),(6,10),(6,15)):
    d=n*q; print("demand",n,q,d,"L/d; 7-day store",d*7,"; 14-day",d*14)
# 4. tank volume of cylinder / barrel
for D,H in ((0.58,0.88),(0.6,0.9)):
    print("barrel D",D,"H",H,"L",round(math.pi*D**2/4*H*1000))
# 5. storm flow and gutter capacity (Manning, n ASSUMED)
A=30; i=100 # mm/h
Q=A*i*0.8/3600  # L/s
print("storm Q L/s",round(Q,3))
def manning_half(d,S,n):
    r=d/2; a=math.pi*r*r/2; p=math.pi*r; Rh=a/p
    V=(1/n)*Rh**(2/3)*S**0.5
    return a*V*1000, V
for d in (0.10,0.12,0.15):
    for S in (0.01,0.02):
        for n in (0.012,0.020):
            q,V=manning_half(d,S,n)
            print(f"half-pipe d={d} S={S} n={n}: Q_full={q:.2f} L/s V={V:.2f} m/s; use 50% -> {q/2:.2f}")
# roof area a gutter can serve at 100 mm/h, C .8, half capacity, d .12,S .01,n .020
q,_=manning_half(0.12,0.01,0.020); print("max roof m2:",round(q/2/(i*0.8/3600)))
# 6. boiling fuel: heat 10 L from 28 C to 100 C, c=4.186 kJ/kgK
E=10*4.186*(100-28); print("kJ",round(E),"; dry wood 15 MJ/kg, 10% eff ->",round(E/15000/0.10,2),"kg")
# 7. settling: Stokes not used. Sand filter flow: skip
