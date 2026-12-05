"""D04 ch03 worked numbers. Run: python3 ch03_instrument_calc.py > ch03_instrument_calc.out.txt"""
import math
rho = 1.724e-8
def awg_d(n): return 0.127*92**((36-n)/39)
def r_per_m(n): return rho/(math.pi*awg_d(n)**2/4*1e-6)
print("A. Movement: 1 mA full scale, coil 100 ohm")
Ifs, Rm = 1e-3, 100.0
print(f"  full-scale voltage {Ifs*Rm*1000:.0f} mV; sensitivity {1/Ifs:.0f} ohm/V")
print("B. Shunt Rs = Rm Ifs/(I - Ifs)")
for I in (0.01, 0.1, 1.0, 10.0):
    Rs = Rm*Ifs/(I-Ifs)
    print(f"  range {I:>5} A: Rs {Rs:.5f} ohm; shunt power at full scale {I*I*Rs:.3f} W; total R {Rm*Rs/(Rm+Rs):.5f} ohm; drop {I*Rm*Rs/(Rm+Rs)*1000:.1f} mV")
print("   shunt wire for 0.1001 ohm (1 A range) using AWG 22 and AWG 18:")
Rs1 = Rm*Ifs/(1-Ifs)
for n in (22, 18):
    print(f"     AWG {n}: {r_per_m(n):.4f} ohm/m -> {Rs1/r_per_m(n):.2f} m")
print("C. Multiplier Rm_total = V/Ifs, series R = V/Ifs - Rm")
for V in (1, 10, 50, 100):
    print(f"  {V:>3} V range: series {V/Ifs-Rm:.0f} ohm, total {V/Ifs:.0f} ohm")
print("D. Loading error: 10 V range (10 kohm total) across 10 kohm in a 20 kohm divider from 12 V")
Rtop = 10e3; Rbot = 10e3; Rv = 10e3
true = 12*Rbot/(Rtop+Rbot)
Rpar = Rbot*Rv/(Rbot+Rv); read = 12*Rpar/(Rtop+Rpar)
print(f"  true {true:.2f} V, read {read:.2f} V, error {(read-true)/true*100:.1f} %")
Rv = 1e6; Rpar = Rbot*Rv/(Rbot+Rv); read = 12*Rpar/(Rtop+Rpar)
print(f"  with 1 Mohm meter: read {read:.3f} V, error {(read-true)/true*100:.2f} %")
print("E. Ohmmeter: 1.5 V cell, 1 mA movement; series total 1500 ohm")
for Rx in (0, 150, 750, 1500, 3000, 15000, 1e9):
    I = 1.5/(1500+Rx)
    print(f"  Rx {Rx:>10.0f}: I {I*1000:.3f} mA = {I/Ifs*100:.0f} % of full scale")
print("   cell falls to 1.3 V: zero-set resistor change to keep 1 mA ->", 1.3/1e-3, "ohm total")
print("F. Divider method: 6.0 V cell, 10 ohm ref, 0.15 V")
print(f"  Rx {10*0.15/5.85:.3f} ohm; with 1 mV reading error: {10*0.151/5.849:.3f} / {10*0.149/5.851:.3f}")
print("   spread from +-1 mV:", f"{(10*0.151/5.849-10*0.149/5.851)/2/0.256*100:.1f} %")
print("G. Slide-wire bridge: reference 10 ohm, 100 cm wire, balance at 40 cm")
print(f"  Rx = 10 x 40/60 = {10*40/60:.2f} ohm; +-1 mm gives {10*40.1/59.9:.3f} to {10*39.9/60.1:.3f}")
print("   balance at centre (50 cm) is most accurate; use reference near Rx")
print("H. Insulation test: 48 V, galvanometer 1 uA full scale. reading 2.4 uA -> ", f"{48/2.4e-6/1e6:.0f} Mohm")
print("   0.5 uA ->", f"{48/0.5e-6/1e6:.0f} Mohm;  100 uA -> {48/100e-6/1e3:.0f} kohm")
print("   Capacitance charging current of 100 m cable pair 100 pF/m x 100 m = 10 nF at 48 V: charge", 48*10e-9*1e6, "uC; tau with 10 Mohm:", 10e6*10e-9, "s")
print("I. Hydrometer float: mass 14 g, bulb 10 cm3, stem area 0.5 cm2; submerged stem h = (m/SG - Vb)/A")
m, Vb, A = 14.0, 10.0, 0.5
prev = None
for sg in (1.100, 1.120, 1.155, 1.190, 1.225, 1.265, 1.300):
    h = (m/sg - Vb)/A
    print(f"  SG {sg:.3f}: stem submerged {h:.2f} cm")
print(f"  scale length 1.100 to 1.300: {((m/1.1-Vb)-(m/1.3-Vb))/A:.2f} cm; per 0.01 SG about {((m/1.1-Vb)-(m/1.3-Vb))/A/20*10:.2f} mm")
print("J. Strobe disc: 24 marks, light flickers at 2f")
for f in (60, 50):
    print(f"  {f} Hz: flicker {2*f} /s; disc stands still at {2*f/24:.3f} rev/s = {2*f/24*60:.1f} rpm")
print("   speed error: 1 % high -> pattern drifts", f"{2*60*0.01:.1f} flashes/s ->", "marks creep 1.2 per second")
print("K. Seconds pendulum: T=2 pi sqrt(L/g)")
g = 9.81
print(f"  L for T=2 s: {g*(2/(2*math.pi))**2:.4f} m; L for T=1 s: {g*(1/(2*math.pi))**2:.4f} m; 1 mm length error = {0.5*1e-3/0.994*100:.3f} % in T")
print("   count 100 swings in 200 s +- 0.5 s: error", 0.5/200*100, "%")
print("L. Capacitor by RC: 100 uF, 10 kohm: t(63 %) =", 100e-6*10e3, "s; time to 5.7 V of 9 V")
print("M. Error budget: voltage 12.00 V read 3 % full scale on 15 V range; 1.0 % calibration; reading +-0.2 V")
fs = 15; print(f"  worst error {0.01*fs+0.2:.2f} V = {(0.01*fs+0.2)/12*100:.1f} % of 12 V; on 50 V range: {0.01*50+0.5:.2f} V")
print("N. Lamp bank limiter: 120 V, 100 W lamp: ", round(100/120,2), "A;  two 100 W lamps in series:", round(120/(2*(120**2/100)),2), "A")
print("O. Calibration lamp: 12 V, 55 W headlamp cold vs hot R: hot R", round(12**2/55,2), "ohm")
