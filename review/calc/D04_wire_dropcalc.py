# D04 Ch1 calculations: AWG geometry, copper wire resistance, voltage drop, heating
import math
RHO20 = 1.68e-8   # ohm*m copper at 20 C (source S2: 16.8 nOhm.m; IACS 1.724e-8 is the annealed standard)
ALPHA = 0.0039    # per C, approximate (sources differ 0.00386-0.00393)
def d_mm(n): return 0.127*92**((36-n)/39)
def area_mm2(n): return math.pi/4*d_mm(n)**2
def r_per_km(n, rho=RHO20): return rho*1000/(area_mm2(n)*1e-6)
print("AWG  d_mm  area_mm2  ohm/km  ohm/1000ft")
for n in (8,10,12,14,16,18,20,22,24,26,28,30):
    print(f"{n:3d} {d_mm(n):6.3f} {area_mm2(n):8.3f} {r_per_km(n):8.2f} {r_per_km(n)*0.3048:8.3f}")
print("\nCross-check vs HyperPhysics (S3): AWG18 6.385 ohm/1000ft, AWG8 0.6282")
print("calc AWG18", round(r_per_km(18)*0.3048,3), "AWG8", round(r_per_km(8)*0.3048,4))
print("ratio 39th root of 92 =", round(92**(1/39),4), "; 6 gauges ->", round(92**(6/39),3), "; 3 gauges ->", round(92**(3/39),3), "; 10 gauges ->", round(92**(10/39),3))
def R(n, L_m, T=20): return r_per_km(n)*L_m/1000*(1+ALPHA*(T-20))
# Example 1: 12 V, 10 A load, 15 m one way, AWG12 vs 10 vs 8
print("\nEx1: 12 V, 10 A, 15 m one way (30 m loop)")
for n in (14,12,10,8):
    r=R(n,30); v=10*r
    print(f" AWG{n}: R={r:.4f} ohm drop={v:.3f} V ({v/12*100:.1f}%) loss={10*10*r:.2f} W")
# Required area for 3% drop
I=10;L=30;vmax=0.03*12
A=RHO20*L*I/vmax*1e6
print(f" area for 3% drop: {A:.2f} mm2 ; equivalent d={math.sqrt(4*A/math.pi):.3f} mm -> AWG {-39*math.log(math.sqrt(4*A/math.pi)/0.127,92)+36:.2f}")
# Example 2: same power at 48 V
P=120
for V in (12,24,48):
    I=P/V; r=R(12,30)
    print(f" {P} W at {V} V: I={I:.2f} A drop={I*r:.3f} V ({I*r/V*100:.2f}%) loss={I*I*r:.3f} W")
# Example 3: temperature
print("\nEx3: AWG18 100 m loop resistance at 20C, 0C, 40C:", [round(R(18,100,T),3) for T in (20,0,40)])
# Example 4: diameter from wound coil: 20 turns span 14.2 mm -> d
print("\nEx4: 20 turns span 14.2 mm -> d =", 14.2/20, "mm -> AWG", round(-39*math.log(0.71/0.127,92)+36,2))
# Example 5: salvage winding: mass and diameter -> length. copper density 8960 kg/m3
rho_cu=8960
m=0.250; d=0.40e-3
L=m/(rho_cu*math.pi/4*d*d)
print("Ex5: 250 g of 0.40 mm wire length =", round(L,1), "m; resistance =", round(RHO20*L/(math.pi/4*d*d),1), "ohm")
# Example 6: fuse/ampacity check: temperature rise estimate not computed; I2R per metre
for n in (18,14,12):
    for I in (5,10,20):
        print(f" AWG{n} {I} A: I2R per metre = {I*I*r_per_km(n)/1000:.3f} W/m")
# Example 7: short-circuit current of 12 V bank with 0.02 ohm internal+wire
print("Ex7: short circuit 12 V / 0.02 ohm =", 12/0.02, "A")
# Ex8: two-point resistance via known resistor and voltage divider
Vs=6.0; Rk=10.0; Vx=0.15
Rx=Rk*Vx/(Vs-Vx)
print("Ex8: 6 V cell, 10 ohm ref, wire reads 0.15 V ->", round(Rx,4), "ohm")
# Ex9: wire length for a 2.0 ohm heater coil, 0.5mm (approx AWG24) wire
d=0.5e-3
print("Ex9: 0.5 mm copper length for 1 ohm:", round(1/(RHO20/(math.pi/4*d*d)),1), "m")
