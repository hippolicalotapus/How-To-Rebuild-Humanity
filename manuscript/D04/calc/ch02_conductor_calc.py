"""D04 ch02 worked numbers. Run: python3 ch02_conductor_calc.py > ch02_conductor_calc.out.txt
Plain arithmetic. Every figure printed here is quoted in chapter 2."""
import math
RHO = 1.68e-8      # ohm m, copper 20 C (weak source, see chapter)
RHO_S = 1.724e-8   # annealed copper standard, safe high figure
ALPHA = 0.0039
def d_awg(n): return 0.127 * 92 ** ((36 - n) / 39)
def area(d): return math.pi * d * d / 4
print("A. AWG table (d mm, area mm2, ohm/km at 1.68e-8 and 1.724e-8)")
for n in (6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30):
    d = d_awg(n); a = area(d)
    print(f"  AWG {n:>2}  d {d:6.3f}  A {a:7.3f}  {RHO*1e9/a:7.2f}  {RHO_S*1e9/a:7.2f}")
print("B. Diameter by coil span: 20 turns span 14.2 mm")
d = 14.2 / 20
n = 36 - 39 * math.log(d / 0.127) / math.log(92)
print(f"  d = {d:.3f} mm, AWG = {n:.1f}")
print("   enamel allowance: span 14.2 mm with +-0.3 mm error -> d error +-", 0.3 / 20)
print("C. Length from mass: 250 g of 0.40 mm copper, density 8960")
L = 0.250 / (8960 * area(0.40e-3)); R = RHO * L / area(0.40e-3)
print(f"  L = {L:.1f} m, R = {R:.1f} ohm (rho 1.68e-8); at 1.724e-8: {RHO_S*L/area(0.40e-3):.1f}")
print("D. Voltage drop: 120 W at 12 V, 15 m one way (30 m loop)")
for n in (14, 12, 10, 8):
    a = area(d_awg(n)) * 1e-6; Rw = RHO * 30 / a; I = 10
    print(f"  AWG {n}: R {Rw:.4f} ohm, drop {I*Rw:.2f} V = {I*Rw/12*100:.1f} %, loss {I*I*Rw:.1f} W")
a3 = RHO * 30 * 10 / 0.36
print(f"  area for 3 % (0.36 V): {a3*1e6:.1f} mm2")
print("E. Same 120 W through 30 m loop of AWG 12 at 12, 24, 48 V")
a = area(d_awg(12)) * 1e-6; Rw = RHO * 30 / a
for V in (12, 24, 48):
    I = 120 / V
    print(f"  {V} V: I {I:.1f} A, drop {I*Rw:.2f} V ({I*Rw/V*100:.1f} %), loss {I*I*Rw:.2f} W")
print("F. Temperature: 100 m loop of AWG 18")
a = area(d_awg(18)) * 1e-6; R20 = RHO * 100 / a
for T in (-30, 0, 20, 40, 60, 90):
    print(f"  {T:>4} C: {R20*(1+ALPHA*(T-20)):.3f} ohm")
print("G. Heat per metre I^2 r (W/m), r at 1.724e-8")
for n in (18, 16, 14, 12, 10):
    r = RHO_S / (area(d_awg(n)) * 1e-6)
    print(f"  AWG {n}: " + "  ".join(f"{I} A {I*I*r:5.2f}" for I in (5, 10, 15, 20, 30)))
print("H. Fault current: 12 V, 0.02 ohm total")
print(f"  {12/0.02:.0f} A, {12*12/0.02:.0f} W")
print("   battery 12.6 V open, 0.008 ohm internal + 0.004 cable:", 12.6 / 0.012, "A")
print("I. Fusing current, I = 80 d^1.5 (d in mm), free-air long wire [UNVERIFIED constant]")
for dm in (0.2, 0.25, 0.3, 0.4, 0.5, 0.64, 0.8, 1.0):
    print(f"  d {dm} mm: {80*dm**1.5:.1f} A")
print("J. Divider method: 6.0 V cell, 10 ohm reference, 0.15 V across wire")
print(f"  Rx = {10*0.15/(6.0-0.15):.3f} ohm")
print("   with cell internal resistance 0.5 ohm ignored:", f"{(10+0.5)*0.15/(6.0-0.15):.3f}")
print("K. Aluminium vs copper area for equal resistance")
print(f"  ratio {2.82e-8/1.72e-8:.2f}; weight ratio {2.82/1.72*2700/8960:.2f}")
print("L. Joint heating: 0.01 ohm joint at 20 A, and at 40 A")
print(f"  {20**2*0.01:.1f} W, {40**2*0.01:.1f} W")
print("N. Breaking capacity check: 12 V, 0.015 ohm ->", 12/0.015, "A; 48 V, 0.03 ohm ->", 48/0.03, "A")
print("O. Insulation resistance of a 100 m cable pair at 500 V reading 20 Mohm: leakage", 500/20e6*1e6, "uA")
