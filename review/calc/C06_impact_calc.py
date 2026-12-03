"""C06 Ch1 calculations. Formulas: Collins, Melosh & Marcus 2005 (MAPS 40:817) eqs 1, 21, 22, 27, 34, 39, 47, 54, 57 as read from
the Imperial College PDF extraction 2026-12-04 (extraction partly garbled; airburst eqs 55-56 NOT used).
Run: python3 review/calc/C06_impact_calc.py"""
import math
KT=4.184e12; MT=4.184e15
def energy(L,v,rho): return math.pi/12*rho*L**3*v**2
def mass(L,rho): return math.pi/6*rho*L**3
print("== T1 calibration: Chelyabinsk L=18 m, v=18.6 km/s, rho=3300 (ASSUMED)")
E=energy(18,18600,3300); print(f"E={E:.3e} J = {E/KT:.0f} kt ; mass={mass(18,3300)/1e3:.0f} t  (NASA: ~440 kt, ~11,000 t)")
print("== T2 energy by size, v=20 km/s, rho=3000 (ASSUMED)")
for L in [10,20,50,100,140,300,1000,10000]:
    E=energy(L,20000,3000); print(f"L={L:6d} m  mass={mass(L,3000)/1e3:.3e} t  E={E:.3e} J = {E/MT:.4g} Mt  = {E/KT:.4g} kt")
print("== T3 probability of >=1 event in N yr, mean interval T")
for T in [100,1000,100000]:
    print(T,[f"{N}y:{100*(1-math.exp(-N/T)):.2f}%" for N in (1,10,50,100)])
print("== T4 crater (only meaningful if object reaches ground: L>=~300 m ASSUMED), 45 deg, rho_i 3000, rho_t 2500, g 9.81, v 20 km/s")
def crater(L,v=20000,ri=3000,rt=2500,g=9.81,th=45):
    Dtc=1.161*(ri/rt)**0.5*L**0.78*v**0.44*g**-0.22*math.sin(math.radians(th))**(1/3)
    km=Dtc/1000
    Dfr=1.25*Dtc if km<2.56 else 1000*1.17*km**1.13/3.2**0.13
    return Dtc,Dfr
for L in [300,1000,10000]:
    Dtc,Dfr=crater(L); print(f"L={L:6d} m Dtc={Dtc/1000:.2f} km  Dfinal={Dfr/1000:.2f} km  {'complex' if Dtc/1000>=2.56 else 'simple'}")
print("== T5 ejecta thickness t=Dtc^4/(112 r^3)")
for L in [300,1000,10000]:
    Dtc,_=crater(L)
    print(L,[f"r={r}km:{Dtc**4/(112*(r*1000)**3):.3g} m" for r in (10,50,100,500,1000)])
print("== T6 overpressure p(r) surface-burst fit (Eq 54, 57), p_x=75 kPa, r_x=290 m per kt; used with SLANT range as crude airburst proxy")
def p_pa(r_m,Ekt):
    r1=r_m/Ekt**(1/3); return 75000*290/(4*r1)*(1+3*(290/r1)**1.3)
assert abs(p_pa(290,1)-75000)<1e-6
for Ekt in [10,440,5000]:
    print(f"E={Ekt} kt", [f"{r}km:{p_pa(r*1000,Ekt)/1000:.2f}kPa" for r in (5,10,20,40,80,160,320)])
print("== T7 blast delay = slant range / 0.34 km/s (ASSUMED c); Chelyabinsk burst height 23.3 km")
for x in [0,20,40,80,160]:
    s=math.hypot(23.3,x); print(f"ground offset {x} km slant {s:.1f} km delay {s/0.34:.0f} s p={p_pa(s*1000,440)/1000:.2f} kPa")
print("== T8 thermal fluence F=K E/(2 pi r^2), K=0.003 ; ignition 0.25 MJ/m2*E_Mt^(1/6) (deciduous, Table 1 of paper)")
for Ekt in [440,5000]:
    E=Ekt*KT; Fi=0.25e6*(Ekt/1000)**(1/6); r=math.sqrt(0.003*E/(2*math.pi*Fi))
    print(f"E={Ekt} kt ignition fluence {Fi/1e6:.3f} MJ/m2 -> radius {r/1000:.1f} km (slant)")
print("fluence at 40 km slant, 440 kt:",0.003*440*KT/(2*math.pi*(40e3)**2),"J/m2")
