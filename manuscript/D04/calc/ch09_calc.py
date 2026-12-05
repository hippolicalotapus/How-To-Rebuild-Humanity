"""D04 ch09 worked numbers: loads, lighting, heat, charging, electrolysis, welding supply.
Run: python3 ch09_calc.py > ch09_calc.out.txt
Every constant not taken from the library is a planning figure and is marked in the chapter [UNVERIFIED]."""
import math
RHO_CU = 1.724e-8      # ohm m (ch 2)
RHO_NICHROME = 1.10    # ohm mm^2/m (v09-c03 section 12 card)
F = 96485.0            # C/mol (Faraday constant, from memory)
VM = 24.0              # L/mol gas near 20 C (from memory)

print("A. Energy budget (v05-c03 section 2.3) re-derived")
lights = 4*6*4; radio = 10; phone = 20; fan = 60; pump = 100
tot = lights+radio+phone+fan+pump
print(f"  lights {lights} + radio {radio} + phone {phone} + fan {fan} + pump {pump} = {tot} Wh/day")
print(f"  battery for 300 Wh, 2 days, 50% depth: {300*2/0.5:.0f} Wh = {300*2/0.5/12:.0f} Ah at 12 V; +25% cold: {300*2/0.5/12*1.25:.0f} Ah")
for lab, h in (("June 6 h", 6), ("December 1.3 h", 1.3)):
    print(f"  panel {lab}: {300/(h*0.65):.0f} W")
print(f"  light winter budget 100 Wh in December: {100/(1.3*0.65):.0f} W")

print("B. Light: lux, lumens, watts")
print("  E = I / d^2 (point source, surface facing it)")
for lm, d in ((800, 1.0), (800, 1.5), (800, 2.0)):
    I = lm/(4*math.pi)
    print(f"  {lm} lm lamp (isotropic): I {I:.0f} cd; at {d} m straight below E = {I/d**2:.0f} lux")
for task, lux, area in (("circulation", 50, 12), ("care space general", 150, 12), ("reading", 300, 4), ("fine work", 750, 2)):
    for util in (0.4,):
        lm = lux*area/util
        print(f"  {task}: {lux} lux over {area} m2, utilisation {util}: {lm:.0f} lm")
for lab, eff in (("filament", 12), ("LED salvaged", 80)):
    for lm in (300, 800, 1500):
        print(f"  {lab} {eff} lm/W: {lm} lm needs {lm/eff:.1f} W")
print(f"  hours check: 5 W LED x 4 h = {5*4} Wh; 40 W filament x 4 h = {40*4} Wh")

print("C. LED current limiting resistor")
for Vs, n, Vf, I in ((12.0, 3, 3.0, 0.020), (14.4, 3, 3.0, 0.020), (14.4, 3, 3.2, 0.020), (12.0, 1, 3.0, 0.020), (5.0, 1, 3.0, 0.010)):
    R = (Vs-n*Vf)/I
    print(f"  Vs {Vs} V, {n} LED x {Vf} V, {I*1000:.0f} mA: R {R:.0f} ohm, P {I*I*R*1000:.0f} mW")
print("  the same string with the 150 ohm resistor chosen for 12 V, when the supply rises to 14.4 V (charging):")
for Vf in (3.0, 2.8):
    print(f"   Vf {Vf} V each: I = {(14.4-3*Vf)/150*1000:.0f} mA (chosen for 20 mA at 12 V)")
print("  without any resistor: a 3 V LED on 12 V is a short; the current is set by the supply")

print("D. Filament lamp")
for P, V in ((60, 120), (100, 120), (55, 12), (25, 12)):
    R = V*V/P
    print(f"  {P} W {V} V: hot R {R:.2f} ohm, I {P/V:.2f} A; cold R about {R/10:.2f} ohm (ratio 10 UNVERIFIED), switch-on peak about {V/(R/10):.1f} A")
print("  voltage derating: life rises steeply when the lamp is run below rated voltage")
print("  60 W lamp at 90% voltage: power about (0.9)^2 = ", round(60*0.81, 1), "W (resistance held)")

print("E. Resistance heater element from Nichrome")
def d_area(d): return math.pi*d*d/4
for d in (0.2, 0.3, 0.5, 0.8):
    A = d_area(d)
    print(f"  d {d} mm: area {A:.4f} mm2, {RHO_NICHROME/A:.2f} ohm/m, mass per m {A*1e-6*8400*1000:.2f} g (density 8400 UNVERIFIED)")
for P, V, d in ((1000, 120, 0.5), (500, 120, 0.4), (300, 12, 1.0), (150, 12, 0.8)):
    R = V*V/P; I = P/V; A = d_area(d)
    L = R*A/RHO_NICHROME
    surf = L*1e3*math.pi*d  # mm2 of wire surface
    print(f"  {P} W at {V} V: R {R:.3f} ohm, I {I:.1f} A; wire {d} mm needs {L:.2f} m; surface {surf/100:.0f} cm2 -> loading {P/(surf/100):.1f} W/cm2")
    # coil on former of D=12 mm
    D = 12.0
    turns = L*1000/(math.pi*(D+d))
    print(f"     wound on a {D:.0f} mm former: {turns:.0f} turns; close-wound length {turns*d:.0f} mm; spread to about {turns*d*2.5:.0f} mm for 2.5x pitch")
print("  Heating water: Q = m c dT, c = 4186 J/(kg K) (from memory)")
for m, dT, P in ((10, 40, 1000), (100, 40, 1000), (100, 40, 300)):
    Q = m*4186*dT
    print(f"   {m} kg, +{dT} K: {Q/3.6e6:.2f} kWh ({Q/3.6e3:.0f} Wh); at {P} W, no losses: {Q/P/3600:.1f} h")
print("  against a solar budget of 300 Wh/day: 100 kg heated 40 K needs", round(100*4186*40/3.6e3), "Wh, i.e.", round(100*4186*40/3.6e3/300,1), "days of the whole budget")
print("  thermostat band: 70 C set, 5 K hysteresis; bimetal contact rating derates on d.c.")

print("F. Battery charging station")
for lab, Ah, dod, rate in (("12 V 100 Ah, 50% used", 100, 0.5, 0.1), ("12 V 60 Ah, 80% used", 60, 0.8, 0.1)):
    out_ah = Ah*dod
    in_ah = out_ah/0.85
    print(f"  {lab}: to return {out_ah:.0f} Ah need about {in_ah:.0f} Ah at 0.85 coulombic efficiency (UNVERIFIED); at {rate*Ah:.0f} A (C/10): {in_ah/(rate*Ah):.1f} h; absorbed at 14.4 V: {in_ah*14.4:.0f} Wh")
print("  simple charger from a transformer, bridge, series limiter:")
for Vrms in (15.0, 18.0):
    Vpk = Vrms*math.sqrt(2)
    Vdc = Vpk-1.4
    print(f"   {Vrms} V rms: peak {Vpk:.1f} V, d.c. open circuit {Vdc:.1f} V (no filter capacitor: mean about {0.9*Vrms-1.4:.1f} V)")
Vb = 12.6
for Vrms, I in ((18.0, 5.0), (18.0, 10.0)):
    Vmean = 0.9*Vrms-1.4
    R = (Vmean-Vb)/I
    print(f"   {Vrms} V rms into a {Vb} V battery at {I:.0f} A: series R about {R:.2f} ohm, dissipating {I*I*R:.1f} W (mean-voltage estimate; real current is peaky)")
print("  the transformer must be rated: VA = Vrms x I x about 1.8 for capacitor-input; for resistor-limited, no capacitor, about 1.2 (UNVERIFIED)")
print("  transformer 18 V, 5 A d.c.: ", round(18*5*1.2), "VA")
print("  gassing: 1 A for 1 h of overcharge current:")
n = 3600/(2*F)
print(f"   H2 {n*VM:.3f} L per A h, O2 {n*VM/2:.3f} L per A h at {VM} L/mol")
print("  a 10 A charge with 5% of the current going to gassing for 4 h:")
print(f"   H2 {0.05*10*4*n*VM:.2f} L")

print("G. Electrolysis and plating (Faraday): m = M I t / (z F)")
for name, M, z, rho in (("copper (Cu2+)", 63.55, 2, 8.96), ("zinc", 65.38, 2, 7.14), ("nickel", 58.69, 2, 8.90), ("silver", 107.87, 1, 10.49)):
    g_per_Ah = M*3600/(z*F)
    print(f"  {name}: {g_per_Ah:.3f} g per A h at 100% efficiency; {g_per_Ah/rho:.3f} cm3 per A h")
print("  plate 10 um of copper on 100 cm2 (0.01 mm):")
vol = 100*0.001
mass = vol*8.96
print(f"   volume {vol:.2f} cm3, mass {mass:.2f} g")
for J_mA, eff in ((10, 0.9), (20, 0.9), (20, 0.6)):
    I = J_mA*100/1000
    t = mass/(63.55*I*eff/(2*F))/3600
    print(f"   at {J_mA} mA/cm2 ({I:.1f} A), efficiency {eff}: {t:.2f} h")
print("  gas from water electrolysis:")
for I in (1, 5, 10, 20):
    h2_lph = I*3600/(2*F)*VM
    print(f"   {I} A: H2 {h2_lph:.2f} L/h, O2 {h2_lph/2:.2f} L/h, total {1.5*h2_lph:.2f} L/h")
print("  hydrogen lower flammable limit about 4 % by volume in air (UNVERIFIED); keep below 1 %")
for I, V_L in ((10, 50), (10, 500), (10, 5000), (2, 50)):
    h2 = I*3600/(2*F)*VM
    print(f"   {I} A in a closed volume of {V_L} L: after 1 h H2 is {100*h2/V_L:.2f} % of that volume")
print("   air changes needed to hold 10 A under 1 % H2 (ventilation flow):", round(10*3600/(2*F)*VM/0.01), "L/h")
print("  chlorine hazard: a chloride electrolyte at the anode can give Cl2, same volume per A h:", round(n*VM, 3), "L (mole of Cl2 per 2 F)")
print("  cell voltage: copper plating bath 0.5 to 3 V; water splitting needs at least 1.23 V (from memory)")
print("  a 12 V battery across a plating bath needs a series resistor: 2 A at 3 V bath: R =", round((12.6-3)/2, 1), "ohm,", round(4*(12.6-3)/2,0), "W")

print("H. Welding supply (electrical side only)")
print("  arc voltage V = 20 + 0.04 I (common stick formula, UNVERIFIED)")
for I in (60, 100, 150):
    V = 20+0.04*I
    P = V*I
    print(f"  {I} A: arc {V:.1f} V, {P:.0f} W at the arc; input at 70% efficiency: {P/0.7:.0f} W")
    for Vs, pf in ((240, 0.6), (120, 0.6)):
        print(f"     supply {Vs} V, pf {pf}: input current {P/0.7/(Vs*pf):.0f} A")
print("  duty cycle: I_eff = I_use x sqrt(duty); rated 150 A at 20% duty -> equivalent continuous", round(150*math.sqrt(0.2)), "A")
print("  at 60% duty, same heating allows:", round(150*math.sqrt(0.2/0.6)), "A")
print("  cable drop, copper 25 mm2 (about 4 AWG), welding loop of 2 x 10 m:")
for I in (100, 150):
    R = RHO_CU*20/25e-6
    print(f"   {I} A: R loop {R*1000:.1f} mohm, drop {I*R:.2f} V, loss {I*I*R:.0f} W")
print("  generator for a 150 A arc: input", round((20+0.04*150)*150/0.7), "W; start-up and duty margin 1.25 ->", round((20+0.04*150)*150/0.7*1.25), "W (UNVERIFIED)")
print("  glass shade: arc eye damage is from UV and infrared; shade number to be taken from the glass maker's chart")
print("  grounding: the work lead is a current-carrying return, not the safety earth")
print("  arc voltage 20 V or more (formula above) is why a 12 V battery alone does not run a stick arc; a bank of 24 V or more is another matter and is not recommended here")
