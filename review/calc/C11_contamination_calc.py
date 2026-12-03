"""C11 Ch1 calculations: boil-down concentration, blending, intake, still fuel. Run: python3 C11_contamination_calc.py"""
# --- 1 boil-down concentration factor: CF = V0/V1 (non-volatile solute, no loss)
print("T1 boil-down: fraction boiled away -> concentration factor")
for f in (0.05,0.10,0.20,0.30,0.50):
    print(f"  {f:.2f} -> x{1/(1-f):.3f}")
c0=40.0; f=0.20
print(f"Ex1: nitrate {c0} mg/L as NO3, 20% boiled away -> {c0/(1-f):.1f} mg/L (limit 45)")
# max fraction boiled before limit: f = 1 - c0/limit
for c in (30,35,40,44):
    print(f"  start {c}: reaches 45 after {100*(1-c/45):.1f}% boiled away")
# --- 2 blending: clean fraction x so that mix = target
def clean_fraction(c_bad,c_clean,target): return (c_bad-target)/(c_bad-c_clean)
print("T2 blending: clean-water fraction needed")
for cb in (60,90,135):
    x=clean_fraction(cb,5,45); print(f"  bad {cb}, clean 5, target 45: clean fraction {x:.3f}; litres clean per 10 L bad {10*x/(1-x):.2f}")
cb=90;x=clean_fraction(cb,5,45); chk=(1-x)*cb+x*5; print(f"  check mix {chk:.1f}")
# --- 3 intake
print("T3 intake mg/kg/day = C*V/BW")
for name,V,bw in (("adult",2.0,70),("child",1.0,10),("infant",0.75,5)):
    print(f"  {name}: V={V} L/d, BW={bw} kg, at 45 mg/L -> {45*V/bw:.2f} mg/kg/d ; at 5 ug/L Pb -> {5*V/bw:.3f} ug/kg/d")
# --- 4 still fuel
L=2257e3; cp=4186.0
def energy_MJ(litres,T0): m=litres; return m*(cp*(100-T0)+L)/1e6
print("T4 still energy per litre of distillate (heat to 100C + vaporise), MJ")
for T0 in (0,10,20): print(f"  start {T0}C: {energy_MJ(1,T0):.3f} MJ/L")
E=energy_MJ(10,10); print(f"Ex4: 10 L from 10C: {E:.2f} MJ ({E/3.6:.2f} kWh)")
for eff in (0.10,0.20,0.30):
    for hv in (15.0,):
        print(f"  eff {eff:.0%}, wood {hv} MJ/kg: {E/(eff*hv):.2f} kg wood per 10 L")
# first fraction discard & yield
print("Ex5: 20 L charged, stop at 80% distillate collected -> 16 L, residue 4 L, residue conc factor x5 (solutes)")
print("  discard first 5% of 16 L =", 0.05*16, "L")
