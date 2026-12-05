"""D04 ch10 worked numbers: components and circuit construction.
Run: python3 ch10_calc.py > ch10_calc.out.txt"""
import math
E0 = 8.854e-12
RHO_CU = 1.724e-8
RHO_NI = 1.10  # ohm mm2/m

print("A. Resistor colour code and E12")
CODE = "black brown red orange yellow green blue violet grey white".split()
def decode(b1, b2, b3):
    return (CODE.index(b1)*10+CODE.index(b2))*10**CODE.index(b3)
for b in (("brown","black","red"), ("yellow","violet","orange"), ("red","red","brown"), ("green","blue","yellow")):
    print("  ", b, "=", decode(*b), "ohm")
E12 = [10,12,15,18,22,27,33,39,47,56,68,82]
print("  E12 steps ratio: ", [round(E12[i+1]/E12[i],3) for i in range(len(E12)-1)], "(ideal 10^(1/12) = %.3f)" % (10**(1/12)))
def nearest(r):
    dec = 10**math.floor(math.log10(r)); best=None
    for d in (dec, dec*10):
        for e in E12:
            v = e*d/10
            if best is None or abs(v-r)<abs(best-r): best=v
    return best
for target in (330, 1800, 4000, 6200, 100000):
    print(f"  target {target}: nearest E12 {nearest(target):g}")
print("  series/parallel to make 5.0 kohm from E12: 4.7k + 330 ohm series =", 4700+330, "ohm; 10k // 10k =", 10000*10000/20000)
print("  parallel of 6.8k and 22k:", round(1/(1/6800+1/22000)))
print("  tolerance bands: gold 5 %, silver 10 %, none 20 %")

print("B. Resistor power")
for V, R in ((12, 150), (12, 1000), (14.4, 4.8), (120, 14400)):
    print(f"  {V} V across {R} ohm: {V*V/R:.3f} W, {V/R*1000:.1f} mA")
print("  rule: choose a rating of at least 2 x the computed dissipation (UNVERIFIED planning rule)")

print("C. Three-digit capacitor codes")
def cap_code(c):
    v = int(c[:2])*10**int(c[2]); return v
for c in ("104","103","473","221","102","224"):
    pf = cap_code(c)
    print(f"  {c} = {pf} pF = {pf/1000:g} nF = {pf/1e6:g} uF")

print("D. Capacitors from raw materials: C = e0 er A / d")
def area_for(C, er, d): return C*d/(E0*er)
for lab, C, er, d in (("air 100 pF, 1 mm", 100e-12, 1, 1e-3), ("air 365 pF, 1 mm", 365e-12, 1, 1e-3), ("waxed paper 1 nF, 0.05 mm, er 2.5", 1e-9, 2.5, 5e-5), ("waxed paper 10 nF, 0.05 mm", 10e-9, 2.5, 5e-5), ("glass 1 nF, 2 mm, er 6", 1e-9, 6, 2e-3)):
    A = area_for(C, er, d)
    print(f"  {lab}: overlap area {A*1e4:.1f} cm2")
A100 = area_for(100e-12,1,1e-3)
print(f"  100 pF air with 6 plates (5 gaps): {A100*1e4/5:.1f} cm2 overlap per gap")
print("  breakdown: air about 3 kV/mm (from memory); a 1 mm gap flashes over near 3 kV - far above radio use")
print("  a 1 nF waxed-paper capacitor, foil strips 5 cm wide: length of overlap", round(area_for(1e-9,2.5,5e-5)*1e4/5,1), "cm")

print("E. Nichrome resistor wire")
for d in (0.2, 0.3):
    A = math.pi*d*d/4
    print(f"  d {d} mm: {RHO_NI/A:.1f} ohm per m; for 100 ohm need {100*A/RHO_NI:.2f} m; for 1 kohm {1000*A/RHO_NI:.1f} m")
print("  copper 0.2 mm wire, ohm per m:", round(RHO_CU*1e6/(math.pi*0.04/4),3))

print("F. Resistor-capacitor time constants and the capacitor tester")
for R, C in ((10e3, 100e-6), (10e3, 1000e-6), (100e3, 100e-6), (1e3, 4700e-6)):
    print(f"  R {R:g} ohm, C {C*1e6:g} uF: tau {R*C:g} s; five tau {5*R*C:g} s")
print("  capacitor tester: C = t / R; time to reach 63 % of a 9 V source = 5.7 V")
print("   t = 1.0 s with R = 10 kohm gives C =", 1.0/10e3*1e6, "uF")
print("  energy stored E = C V^2 / 2:")
for C, V in ((1000e-6, 35), (4700e-6, 25), (100e-6, 400), (100e-6, 230), (1e-6, 2000)):
    print(f"   {C*1e6:g} uF at {V} V: {0.5*C*V*V:.2f} J")

print("G. Reforming an electrolytic capacitor")
for Vr in (16, 25, 63, 350):
    print(f"  rated {Vr} V: start at 25 % = {0.25*Vr:g} V through 10 kohm; steps {[round(Vr*f,1) for f in (0.25,0.5,0.75,1.0)]} V")
print("  leakage = V across resistor / 10 kohm; 0.1 mA means 1.0 V across the resistor")
print("  a 100 uF cap leaking 1 mA at 25 V is dissipating", 0.001*25*1000, "mW")

print("H. Inductor by the Wheeler formula (inches, uH): L = r^2 n^2 / (9 r + 10 l)")
for r, l, n in ((1.0, 2.0, 50), (0.5, 1.0, 40), (1.0, 1.5, 100)):
    L = r*r*n*n/(9*r+10*l)
    print(f"  r {r} in, l {l} in, n {n}: L {L:.1f} uH")
print("  resonance f(MHz) = 159.15 / sqrt(L(uH) C(pF))")
for L, C in ((86.2, 100), (86.2, 365), (250, 100)):
    print(f"   L {L} uH, C {C} pF: f = {159.15/math.sqrt(L*C):.3f} MHz")
print("  exact: f = 1/(2 pi sqrt(LC)) for 86.2 uH, 100 pF:", round(1/(2*math.pi*math.sqrt(86.2e-6*100e-12))/1e6, 3), "MHz")

print("I. Relay coil, contact and kick-back")
for V, R in ((12, 50), (12, 200), (12, 400), (24, 400)):
    print(f"  coil {V} V {R} ohm: {V/R*1000:.0f} mA, {V*V/R:.2f} W")
print("  a coil of L = 0.5 H carrying 60 mA stores", round(0.5*0.5*0.06**2*1000, 2), "mJ")
print("  opening the coil with no diode: voltage is set by the arc; the diode clamps to about 0.7 V above the supply")
print("  diode in parallel with a relay coil, reverse-biased in normal use: the flyback current equals the coil current at opening:", round(12/200*1000), "mA for the 12 V 200 ohm coil")
print("  contacts derating on d.c. inductive loads to half the a.c. resistive rating (UNVERIFIED rule)")

print("J. Rectifier and smoothing")
f = 60
for Vrms in (12.0, 15.0, 18.0, 24.0):
    Vpk = Vrms*math.sqrt(2)
    print(f"  {Vrms} V rms: peak {Vpk:.1f} V, bridge d.c. peak {Vpk-1.4:.1f} V, capacitor voltage rating at 1.5 x: {1.5*(Vpk-1.4):.0f} V (next standard value up)")
print("  full-wave ripple, peak to peak: dV = I / (2 f C)")
for I, C in ((1.0, 4700e-6), (1.0, 10000e-6), (2.0, 4700e-6), (0.5, 2200e-6)):
    print(f"   I {I} A, C {C*1e6:g} uF, {f} Hz: ripple {I/(2*f*C):.2f} V p-p")
print("  capacitor needed for 1 V ripple at 1 A, 60 Hz:", round(1/(2*f*1.0)*1e6), "uF; at 50 Hz:", round(1/(2*50*1.0)*1e6), "uF")
print("  half-wave: dV = I / (f C); with 1 A, 4700 uF:", round(1/(f*4700e-6),2), "V p-p")
print("  bridge loss: two diodes in the path, 1.4 V x I:")
for I in (1, 3, 10):
    print(f"   {I} A: {1.4*I:.1f} W; diode rating at least 2 x I = {2*I} A, reverse rating at least 2 x peak (UNVERIFIED rules)")
print("  secondary rms current for capacitor-input smoothing about 1.8 x I_dc (UNVERIFIED): for 1 A d.c.", 1.8, "A; VA for 15 V secondary:", 15*1.8)
print("  bleeder across the output cap: R = 10 kohm on 4700 uF gives tau =", 10e3*4700e-6, "s; five tau =", 5*10e3*4700e-6, "s; at 20 V it dissipates", round(20*20/10e3*1000), "mW")
print("  bench supply regulation by a series rheostat (heat in the rheostat = (Vin - Vout) I):")
for Vin, Vout, I in ((19.8, 12.0, 1.0), (19.8, 5.0, 1.0), (19.8, 5.0, 0.2)):
    print(f"   {Vin} V in, {Vout} V out, {I} A: {(Vin-Vout)*I:.1f} W in the rheostat; the output also sags when the load changes")
print("  copper-oxide rectifier: about 6 V a.c. per element (library figure, flagged [?])")
for V in (6, 12, 18):
    print(f"   {V} V a.c.: {math.ceil(V/6)} elements in series; at 100 mA per cm2 (library flag), 1 A needs {1000/100:.0f} cm2 per element")

print("K. Soldering and desoldering")
print("  tin-lead 60/40 melts about 183-190 C (UNVERIFIED); iron tip 350-400 C (library); lead-free melts about 217-227 C (UNVERIFIED)")
print("  heat soak: more than 3 to 5 s on a diode or ceramic capacitor risks damage (library)")
print("  joint resistance check: 0.01 ohm at 20 A = ", 20*20*0.01, "W (ch 2 calc L)")
print("  iron power: a 25-40 W iron on a 6 mm brass terminal can stall; a larger work needs 60 W+ (UNVERIFIED)")

print("L. Board and point-to-point wiring")
for w_mm, t_um in ((1.0, 35), (2.5, 35), (0.5, 35)):
    R_per_m = RHO_CU/(w_mm*1e-3*t_um*1e-6)
    print(f"  track {w_mm} mm wide, {t_um} um copper: {R_per_m*1000:.0f} mohm per m = {R_per_m*10:.1f} mohm per cm; at 1 A, 5 cm: drop {R_per_m*0.05*1000:.1f} mV, loss {R_per_m*0.05*1e3:.1f} mW")
print("  hook-up wire 0.5 mm2 (AWG 20) at 1 A, 0.3 m run (go and return 0.6 m):", round(RHO_CU*0.6/0.5e-6*1000,1), "mohm, drop", round(RHO_CU*0.6/0.5e-6*1000,1), "mV")
print("  layout spacing for mains-voltage points on a board: not designed here; ch 2")

print("M. Storage: desiccant and condensation")
print("  moving a cold unit at -30 C into a 20 C room at 50 % humidity: dew point of that room air about 9 C (from memory, UNVERIFIED); any surface below that wets")
print("  a spare-parts can holding 2 kg of boards: put one desiccant bag per litre of can volume (UNVERIFIED planning rule)")
