"""D04 ch04 worked numbers. Run: python3 ch04_battery_calc.py > ch04_battery_calc.out.txt"""
F = 96485.0     # C/mol, Faraday constant (standard physical constant)
VM = 24.5       # L/mol gas near 25 C (standard)
print("A. Rest voltage from specific gravity, V_cell = SG + 0.84 [rule of thumb, UNVERIFIED], 6 cells")
for sg in (1.265, 1.225, 1.190, 1.155, 1.120):
    print(f"  SG {sg:.3f}: cell {sg+0.84:.3f} V, 12 V battery {6*(sg+0.84):.2f} V")
print("B. Energy: 12 V 100 Ah")
print(f"  nominal {12*100} Wh; usable to 50 % {12*100*0.5:.0f} Wh")
print("C. Bank sizing: daily 1500 Wh, 3 days autonomy, 50 % depth, 12 V, cold derate 0.5 at -20 C")
E = 1500; days = 3; dod = 0.5; V = 12
Ah_warm = E*days/(dod*V)
print(f"  warm: {Ah_warm:.0f} Ah;  cold (x1/0.5): {Ah_warm/0.5:.0f} Ah")
print(f"  at 24 V warm: {E*days/(dod*24):.0f} Ah")
print("D. Capacity test: 5 A for 14 h to 11.5 V under load, rated 100 Ah")
print(f"  {5*14} Ah = {5*14/100*100:.0f} % of rating")
print("E. Charge time: 100 Ah battery, 50 % discharged, 10 A charger, charge efficiency 0.85 [UNVERIFIED]")
print(f"  ampere-hours needed {50/0.85:.1f}; bulk time {50/0.85/10:.1f} h; absorption tail extra, source says 5-8 h total")
print("F. Charge voltage temperature compensation, 12 V battery, 0.025 V/C [source 0.02-0.03]")
for T in (25, 0, -20, -30):
    print(f"  {T:>4} C: 14.4 V at 25 C becomes {14.4 + 0.025*(25-T):.2f} V (range {14.4+0.02*(25-T):.2f} to {14.4+0.03*(25-T):.2f})")
print("G. Hydrogen from gassing: H2 per Ah per cell")
n = 3600 / (2*F)
print(f"  mol {n:.5f}; litres {n*VM:.3f} per Ah per cell; 6-cell battery {6*n*VM:.2f} L per Ah (all current gassing, worst case)")
print("H. Ventilation to hold H2 at 1 % (quarter of 4 % lower limit)")
for I in (2, 5, 10, 20):
    h2 = I*6*n*VM
    print(f"  {I:>2} A worst case: {h2:.1f} L/h hydrogen, air needed {h2/0.01/1000:.2f} m3/h")
print("   10 A, 12 V bank, 4 batteries in a 1 m3 box sealed: time to 4 %:", f"{0.04*1000/(10*6*n*VM*4):.2f} h")
print("I. Internal resistance from sag: 12.60 V open, 12.00 V at 20 A")
r = 0.6/20
print(f"  r = {r:.3f} ohm; short current {12.6/r:.0f} A (ideal, wire resistance ignored)")
print("   large bank r = 0.008 ohm: ", f"{12.6/0.008:.0f} A")
print("J. Parallel string unbalance: two batteries, 12.6 V and 12.0 V, each 0.01 ohm, joined")
print(f"  equalising current {(12.6-12.0)/0.02:.0f} A")
print("K. Series cell count: 6 cells x 2.1 V =", 6*2.1, "V; charge at 2.4 V/cell =", 6*2.4)
print("L. Daniell/Leclanche cells in series for 6 V: Daniell 1.1 V ->", 6/1.1, "cells; Leclanche 1.5 V ->", 6/1.5)
print("M. Hydrometer temperature correction, 0.004 SG per 11 C [UNVERIFIED]: reading 1.240 at 35 C ->", round(1.240+0.004*(35-25)/11,4), "at 25 C")
print("N. Dump-charge: 100 W panel into 12 V at 14.4 V: ", round(100/14.4,1), "A")
print("O. Capacity at cold: 100 Ah rated, 0.5 at -20 C =", 50, "Ah; heat from a 12 V bank at 10 A in internal resistance 0.03 ohm:", 10*10*0.03, "W")
