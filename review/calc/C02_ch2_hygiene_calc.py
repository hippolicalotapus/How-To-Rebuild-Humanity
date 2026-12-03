"""C02 Ch2 calculations: barrier effect on R, station count, orifice flow/drain time,
boiling point at altitude, fuel per litre, soap and water budgets. All disease/behaviour inputs ASSUMED."""
import math
g=9.81
print("== A. Required barrier coverage x effectiveness (R_eff = R(1 - c*e)); need c*e > 1-1/R")
for R in (1.2,1.5,2,3):
    print(f" R={R}: need c*e > {1-1/R:.3f}")
for R in (1.5,2.0,3.0):
    print(f" R={R}: ", end="")
    for c,e in ((0.9,0.3),(0.9,0.5),(0.7,0.3),(0.5,0.3)):
        print(f"c={c},e={e}->R_eff {R*(1-c*e):.2f}; ", end="")
    print()
print("\n== B. Station count: N people, fraction f in window W min, occupancy s sec")
def stations(N,f,W,s,util):
    return N*f*s/(W*60*util)
for N in (100,300,1000):
    print(f" N={N}: ", end="")
    for util in (1.0,0.7):
        print(f"util {util}: {stations(N,0.8,20,45,util):.1f} -> {math.ceil(stations(N,0.8,20,45,util))}; ", end="")
    print()
print("\n== C. Orifice flow Q=Cd*A*sqrt(2 g h), Cd=0.6 (ASSUMED sharp-edged hole)")
Cd=0.6
for d in (2,3,4):
    A=math.pi*(d/2000)**2
    row=[]
    for h in (0.10,0.15,0.20):
        Q=Cd*A*math.sqrt(2*g*h)
        row.append(f"h={h*100:.0f}cm: {Q*1e6:.2f} mL/s")
    print(f" d={d} mm: "+"; ".join(row))
# drain time of vertical-walled 10 L bucket, inside diameter 0.26 m? compute from area
D=0.26; Ab=math.pi*D**2/4
h0=0.30; hole_h=0.03  # water head measured from hole centre: from 0.27 m down to 0
print(f" bucket D={D} m area {Ab*1e4:.1f} cm2; volume above hole for 0.27 m head: {Ab*0.27*1000:.2f} L")
for d in (3,4):
    a=math.pi*(d/2000)**2
    t=(Ab/(Cd*a))*math.sqrt(2/g)*(math.sqrt(0.27)-math.sqrt(0.0))
    t_to_5=(Ab/(Cd*a))*math.sqrt(2/g)*(math.sqrt(0.27)-math.sqrt(0.05))
    Q0=Cd*a*math.sqrt(2*g*0.27)
    print(f" d={d} mm: initial flow {Q0*1e6:.1f} mL/s, empty to hole level {t/60:.1f} min, to 5 cm head {t_to_5/60:.1f} min")
# wash run time example: 10 s rinse at h=0.15, d=3
Q=Cd*math.pi*(0.0015)**2*math.sqrt(2*g*0.15)
print(f" water per wash, 3 mm hole, 15 cm head, 10 s running: {Q*10*1e6:.0f} mL; 15 s: {Q*15*1e6:.0f} mL")
print("\n== D. Boiling point vs elevation (barometric std atmosphere; Antoine water 1-100 C, mmHg)")
def p_kpa(h): return 101.325*(1-2.25577e-5*h)**5.25588
def bp(pkpa):
    pm=pkpa*7.50062
    A,B,C=8.07131,1730.63,233.426
    return B/(A-math.log10(pm))-C
for h in (0,500,800,1000,1500,2000,3000):
    print(f" {h:>5} m: p={p_kpa(h):.1f} kPa, bp={bp(p_kpa(h)):.1f} C")
print(" check Antoine at 101.325 kPa:", round(bp(101.325),2))
print("\n== E. Fuel per litre boiled. E = m*c*(Tb-T0) + evap*L ; c=4.186 kJ/kg/K, L=2257 kJ/kg (at 100C)")
c=4.186; L=2257
for T0 in (5,15):
    Tb=bp(p_kpa(800))
    base=c*(Tb-T0)
    withev=base+0.05*L
    print(f" T0={T0} C, Tb={Tb:.1f} at 800 m: heating {base:.0f} kJ/L; +5% evaporation {withev:.0f} kJ/L")
    for eff in (0.05,0.10,0.25):
        for LHV in (15.0,):
            kg=withev/(LHV*1000*eff)
            print(f"   eff {eff:.2f}, wood {LHV} MJ/kg: {kg*1000:.0f} g wood/L ; per 900 L/day: {kg*900:.0f} kg/day")
print("\n== F. Soap and water budgets, N=300")
N=300
for ev,soap,wl in ((4,0.5,0.1),(6,1.0,0.15),(8,1.0,0.15)):
    print(f" {ev} washes/day, {soap} g soap, {wl} L water: soap {N*ev*soap/1000:.2f} kg/d ({N*ev*soap*30/1000:.1f} kg/30d); water {N*ev*wl:.0f} L/d")
print(f" Sphere 2004 bathing soap 250 g/person/month x 300 = {250*300/1000:.0f} kg/month; laundry 200 g -> {200*300/1000:.0f} kg/month")
print("\n== G. Sick-room water: carers N_c=6, 12 hand-cleans per shift-day each, 0.15 L")
print(f" {6*12*0.15:.1f} L/day")
