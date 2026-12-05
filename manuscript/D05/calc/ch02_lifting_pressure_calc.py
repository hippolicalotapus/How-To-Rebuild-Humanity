"""D05 ch 2 calculations: sling angle, beam bending, gin-pole buckling, jack/crib, pressure vessel stress, stored energy air vs water.
Run: python3 ch02_lifting_pressure_calc.py > ch02_lifting_pressure_calc.out.txt"""
import math
g=9.81
print("T1 Two-leg sling: leg tension = W/(2 sin(theta)), theta = angle of each leg above horizontal")
W=500*g
for th in (90,60,45,30,20,10):
    T=W/(2*math.sin(math.radians(th)))
    print(f"  load 500 kg, leg angle {th:2d} deg: tension per leg {T:7.0f} N = {T/g:6.0f} kgf  (tension per leg / load weight = {T/W:.2f})")
print("T2 Simply supported beam, central point load: M = W L/4, sigma = M/Z, defl = W L^3/(48 E I)")
def beam(b,h,L,mass,E,label):
    Wl=mass*g; I=b*h**3/12; Z=b*h*h/6; M=Wl*L/4; s=M/Z; d=Wl*L**3/(48*E*I)
    print(f"  {label}: b={b*1000:.0f} h={h*1000:.0f} mm, L={L} m, load {mass} kg: M={M:.0f} N m, sigma={s/1e6:.2f} MPa, deflection {d*1000:.1f} mm (L/{L/d:.0f})")
beam(0.100,0.200,3.0,500,10e9,"timber beam E=10 GPa [UNVERIFIED]")
beam(0.100,0.200,3.0,1000,10e9,"timber beam 1000 kg")
beam(0.050,0.100,2.0,500,200e9,"steel bar 50x100")
print("  Self-weight ignored in all lines above; add it: steel 50x100x2000 m =", round(7850*0.05*0.1*2,1),"kg")
print("T3 Euler buckling of a pinned-pinned pole, P_cr = pi^2 E I/L^2, round section I = pi d^4/64")
for d,L in ((0.15,4.0),(0.15,6.0),(0.10,4.0)):
    I=math.pi*d**4/64; P=math.pi**2*10e9*I/L**2
    print(f"  timber pole d={d*1000:.0f} mm L={L} m: P_cr = {P/1000:.1f} kN = {P/g:.0f} kgf (E=10 GPa [UNVERIFIED]); allow 1/5 -> {P/5/g:.0f} kgf")
print("T4 Safety factor: working load limit = breaking load / SF")
for br,sf in ((20000,5),(20000,8),(9000,10)): print(f"  breaking load {br} N, SF {sf}: WLL {br/sf:.0f} N = {br/sf/g:.0f} kgf")
print("T5 Screw jack / lever: effort = load * (lead / (2 pi r)) / efficiency ; lead 6 mm, handle 0.5 m, eff 0.25")
lead=0.006; r=0.5; eta=0.25; load=2000*g
print(f"  load 2000 kg: effort = {load*lead/(2*math.pi*r*eta):.0f} N")
print("T6 Thin-wall pressure vessel: hoop = P D/(2 t); axial = P D/(4 t); required t = P D/(2 S E)")
P=0.8e6; D=0.5
for t in (0.003,0.005,0.008):
    print(f"  P=0.8 MPa D=0.5 m t={t*1000:.0f} mm: hoop {P*D/(2*t)/1e6:.1f} MPa, axial {P*D/(4*t)/1e6:.1f} MPa; D/t = {D/t:.0f}")
S=100e6
print(f"  required t at S=100 MPa, E=0.7: {P*D/(2*S*0.7)*1000:.2f} mm ; with 3 mm corrosion allowance {P*D/(2*S*0.7)*1000+3:.2f} mm")
print("  Corroded: effective t = nominal - pit; a 6 mm shell with 3.5 mm pit:")
t=0.0025; print(f"  hoop at remaining 2.5 mm: {P*D/(2*t)/1e6:.1f} MPa")
print("T7 Stored energy, 100 L vessel at 800 kPa gauge (900.0 kPa abs, P0 101.3 kPa)")
V=0.1; P0=101325; Pa=P0+800e3
Eiso=Pa*V*math.log(Pa/P0)
gam=1.4; # adiabatic expansion work to atmosphere: E = (Pa V/(gam-1)) * (1 - (P0/Pa)^((gam-1)/gam))
Eadi=Pa*V/(gam-1)*(1-(P0/Pa)**((gam-1)/gam))
print(f"  air, isothermal bound: {Eiso/1000:.1f} kJ ; adiabatic: {Eadi/1000:.1f} kJ")
K=2.2e9
Ewat=0.5*(800e3)**2*V/K
print(f"  water, compressibility energy 0.5 dP^2 V / K, K=2.2 GPa [UNVERIFIED]: {Ewat:.2f} J")
print(f"  ratio air / water = {Eadi/Ewat:.0f}")
print(f"  air energy {Eadi/1000:.1f} kJ equals dropping 100 kg from {Eadi/(100*g):.1f} m")
print("T8 Hydrostatic test: 1.5 x working; gauge range 1.5-2 x test; water volume to pump for a 200 L vessel at K=2.2 GPa, dP=1.2 MPa:")
print(f"  dV = V dP / K = {0.2*1.2e6/2.2e9*1e6:.0f} mL (plus elastic swelling of the shell and trapped air)")
print("T9 Trapped air makes it worse: 1 L of air at 800 kPa gauge stored energy adiabatic:",
      round(Pa*0.001/(gam-1)*(1-(P0/Pa)**((gam-1)/gam)),0),"J")
print("T10 Hydrostatic pressure from water column: 9.81 kPa per metre; 20 m column =", round(9.81*20,1),"kPa")
print("T11 Tank wall (open tank, vertical wall) force on a gate of width b, depth h: F = rho g b h^2/2; b=1, h=2 m ->", round(1000*g*1*4/2/1000,1),"kN")
