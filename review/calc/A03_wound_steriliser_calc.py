#!/usr/bin/env python3
"""A03 wound-care arithmetic: (A) irrigation jet pressure, range test, flow and time;
(B) steam steriliser gauge reading and hold time at altitude; (C) boiled-water energy.
Models are textbook physics with stated assumptions. Not physically tested."""
import math
RHO=1000.0; G=9.81; PSI=6.894757  # kPa per psi
def kpa2psi(k): return k/PSI

print("=== A. IRRIGATION JET (model: impact pressure = 1/2 rho v^2) ===")
print("A1 target 8-15 psi -> jet speed v = sqrt(2P/rho)")
for psi in (4,8,10,15):
    P=psi*PSI*1000; v=math.sqrt(2*P/RHO)
    print(f"  {psi:>2} psi = {P/1000:6.1f} kPa  v = {v:5.1f} m/s")
print("A2 horizontal range test: P = rho*g*x^2/(4h); x from height h")
def range_for(psi,h): P=psi*PSI*1000; return math.sqrt(4*h*P/(RHO*G))
def psi_from_range(x,h): return kpa2psi(RHO*G*x*x/(4*h)/1000)
for h in (0.5,1.0,1.5):
    print(f"  h={h} m: x for 8 psi = {range_for(8,h):.2f} m ; 15 psi = {range_for(15,h):.2f} m ; 4 psi = {range_for(4,h):.2f} m")
assert abs(psi_from_range(range_for(8,1.0),1.0)-8)<1e-9
print("  worked: x=3.0 m at h=1.0 m ->", f"{psi_from_range(3.0,1.0):.1f} psi")
print("A3 pressure from thumb/hand force: P = F/A  (plunger inner diameter d)")
for name,d_mm in (("12 mL syringe",16.0),("20 mL syringe",20.0),("35 mL syringe",23.0),("60 mL syringe",26.5)):
    A=math.pi*(d_mm/1000)**2/4
    row=[f"{F} N->{kpa2psi(F/A/1000):4.1f} psi" for F in (10,20,30)]
    print(f"  {name:14s} d={d_mm} mm A={A*1e4:4.2f} cm2 : "+"; ".join(row))
print("  squeeze bottle, effective squeezed area 40 cm2:")
for F in (30,60,100):
    print(f"    F={F} N -> {kpa2psi(F/0.0040/1000):.1f} psi")
print("  gravity head: 1 m of water =", f"{kpa2psi(RHO*G*1/1000):.2f} psi", "; 2 m =", f"{kpa2psi(RHO*G*2/1000):.2f} psi")
print("A4 flow through a round hole: Q = Cd*A*sqrt(2P/rho), Cd=0.6 (sharp-edged orifice)")
def Q_mLs(d_mm,psi,Cd=0.6):
    A=math.pi*(d_mm/1000)**2/4; return Cd*A*math.sqrt(2*psi*PSI*1000/RHO)*1e6
for d in (1.0,1.5,2.0,3.0):
    row="; ".join(f"{p} psi {Q_mLs(d,p):5.1f} mL/s" for p in (4,8,15))
    print(f"  hole {d} mm: {row}")
print("A5 time to deliver V litres from one hole at 8 psi:")
for d in (1.5,2.0,3.0):
    q=Q_mLs(d,8)
    print(f"  hole {d} mm (Q={q:.1f} mL/s): 0.5 L {500/q/60:.1f} min ; 1 L {1000/q/60:.1f} min ; 3 L {3000/q/60:.1f} min ; 5 L {5000/q/60:.1f} min")
print("  35 mL syringe, 2 mm tip hole, 8 psi: Q=",f"{Q_mLs(2.0,8):.1f} mL/s ->", f"{35/Q_mLs(2.0,8):.1f} s per barrel; 3 L = {3000/35:.0f} fills")
print("  bottle with 2 holes of 1.5 mm at 4 psi: Q=", f"{2*Q_mLs(1.5,4):.1f} mL/s; 3 L in {3000/(2*Q_mLs(1.5,4))/60:.1f} min; jet at 4 psi = {math.sqrt(2*4*PSI*1000/RHO):.1f} m/s")

print("\n=== B. STEAM STERILISER AT ALTITUDE ===")
_N=[0.11670521452767e4,-0.72421316703206e6,-0.17073846940092e2,0.12020824702470e5,-0.32325550322333e7,
    0.14915108613530e2,-0.48232657361591e4,0.40511340542057e6,-0.23855557567849,0.65017534844798e3]
def psat_kpa(Tc):  # IAPWS-IF97 region 4 saturation pressure, 273.15-647.096 K
    n=_N; T=Tc+273.15; th=T+n[8]/(T-n[9])
    A=th*th+n[0]*th+n[1]; B=n[2]*th*th+n[3]*th+n[4]; C=n[5]*th*th+n[6]*th+n[7]
    return (2*C/(-B+math.sqrt(B*B-4*A*C)))**4*1000.0
def tsat(p_kpa):
    lo,hi=1.0,200.0
    for _ in range(80):
        mid=(lo+hi)/2
        if psat_kpa(mid)<p_kpa: lo=mid
        else: hi=mid
    return (lo+hi)/2
def patm(h): return 101.325*(1-2.25577e-5*h)**5.25588  # ISA
assert abs(psat_kpa(100.0)-101.418)<0.05, psat_kpa(100.0)   # IF97 check value 0.101418 MPa
print(f"B0 model check (IAPWS-IF97 region 4): Tsat(101.325 kPa)={tsat(101.325):.2f} C ; Psat(121.0 C)={psat_kpa(121.0):.1f} kPa abs (steam table ~204.9 at 121.0 C)")
sites=[("sea level",0),("Edmonton ~668 m",668),("Red Deer ~905 m",905),("Lethbridge ~920 m",920),("Calgary ~1045 m",1045),("1500 m",1500)]
print("B1 gauge reading needed for 121.0 C (dial gauge reads above local air pressure):")
need=psat_kpa(121.0)
for n,h in sites:
    pa=patm(h); g=need-pa
    print(f"  {n:18s} Patm={pa:6.1f} kPa  gauge={g:6.1f} kPa = {kpa2psi(g):5.2f} psi  (+{kpa2psi(g)-kpa2psi(need-101.325):.2f} psi vs sea level)")
print("B2 weighted 15 psi (103.4 kPa) regulator: absolute = Patm+103.4 -> temperature")
F0_REF=121.0; Z=10.0
def mult(T): return 10**((F0_REF-T)/Z)   # hold-time multiplier to equal 1 min at 121.0 C
print("   time multiplier = 10^((121.0-T)/z), z=10 C (assumed conventional F0 value, not verified here)")
for n,h in sites:
    T=tsat(patm(h)+15*PSI)
    print(f"  {n:18s} T={T:6.2f} C  multiplier={mult(T):4.2f}  30 min -> {30*mult(T):5.1f} min  ; 20 min -> {20*mult(T):5.1f}")
print("B3 'electric pressure cooker' ~70 kPa gauge:")
for n,h in sites[:5]:
    T=tsat(patm(h)+70)
    print(f"  {n:18s} T={T:6.2f} C  multiplier={mult(T):5.2f}  30 min -> {30*mult(T):6.1f} min")
print("B4 plain boiling water at altitude (open pot):")
for n,h in sites:
    print(f"  {n:18s} Patm={patm(h):.1f} kPa boils at {tsat(patm(h)):.1f} C")
print("B5 an 1-hour-late canner: hold-time at 118 C and 115 C (30 min reference):", f"{30*mult(118):.0f} min, {30*mult(115):.0f} min")

print("\n=== C. HEATING IRRIGATION WATER ===")
c=4.186
for V in (1,3,5,10):
    for T0 in (5,):
        Tb=tsat(patm(668)); Q=V*c*(Tb-T0)
        print(f"  {V:>2} L from {T0} C to boil ({Tb:.1f} C at 668 m): {Q/1000:.2f} MJ; at 15% stove/pot efficiency {Q/1000/0.15:.1f} MJ; dry wood at 15 MJ/kg {Q/1000/0.15/15:.2f} kg")
print("  cool 5 L from 100 C to 37 C needs removing", f"{5*c*63/1000:.2f} MJ (let stand or add cool boiled water)")
print("  mix to 37 C: x L boiling + (5-x) L at 5 C ->", f"x={5*(37-5)/(100-5):.2f} L boiling + {5-5*(37-5)/(100-5):.2f} L cold boiled")

print("\n=== D. SUPPLY PLANNING FORMULA (illustrative inputs, NOT evidence) ===")
w,days,chg,irr=10,5,1,4.0
print(f"  {w} wounds, {days} days of dressings, {chg} change/day: {w*days*chg} dressing changes; irrigation {w*irr:.0f} L first wash + {w*days*0.5:.0f} L at 0.5 L/change")
