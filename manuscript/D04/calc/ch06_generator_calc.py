"""D04 ch06 worked numbers. Run: python3 ch06_generator_calc.py > ch06_generator_calc.out.txt"""
import math
print("A. Frequency f = p n / 60, p = pole pairs")
for poles, rpm in ((12, 200), (12, 300), (4, 1800), (4, 1500), (2, 3600), (8, 450)):
    p = poles/2
    print(f"  {poles} poles at {rpm} rpm: {p*rpm/60:.1f} Hz")
print("   rpm for 60 Hz: 4 pole", 60*60/2, " 6 pole", 60*60/3, "; for 50 Hz 4 pole", 50*60/2)
print("B. Sine EMF E = 4.44 f N phi: coil 88 turns, flux 0.4 mWb per pole, 20 Hz")
print(f"  E rms per coil {4.44*20*88*0.4e-3:.2f} V")
print("C. Volts per rpm test: 3.5 V at 200 rpm")
k = 3.5/200
print(f"  {k:.4f} V/rpm -> rpm for 14 V: {14/k:.0f}; for 15.5 V: {15.5/k:.0f}")
print("D. Turn scaling: 50 turns -> 8 V at 200 rpm; for 14 V at 200 rpm:")
print(f"  {50*14/8:.1f} turns; for 14 V at 150 rpm: {50*14/8*200/150:.1f} turns")
print("E. Three-phase bridge: Vdc = 2.34 Vphase (star, sine), diode drop 2 x 0.7 V")
for Vb in (13.0, 14.4, 28.8, 57.6):
    Vdc = Vb + 1.4 + 0.3
    print(f"  battery {Vb:5.1f} V (+1.4 diodes +0.3 cable): Vdc {Vdc:.1f}, Vphase rms {Vdc/2.34:.2f}, Vline {Vdc/2.34*math.sqrt(3):.2f}")
print("   single-phase bridge Vdc = 1.414 Vrms - 1.4")
print("   diode loss at 20 A: ", 20*0.7*2, "W (bridge, two in path)")
print("F. Charging current from PM alternator, 0.0175 V/rpm (dc open circuit), battery 13 V, R total 0.25 ohm")
for rpm in (600, 800, 1000, 1200, 1500):
    E = 0.0175*rpm; I = max(0, (E-13)/0.25)
    print(f"  {rpm} rpm: E {E:.1f} V, I {I:.1f} A, power {13*I:.0f} W")
print("G. Load lost: overspeed voltage, open circuit 14 V at 800 rpm")
for rpm in (800, 1600, 2400, 3200):
    print(f"  {rpm} rpm: {14*rpm/800:.0f} V open circuit")
print("H. Hydro P = rho g Q H eta")
for H, Q in ((3, 20), (10, 5), (30, 2), (8, 2.5), (17, 60)):
    for eta in (0.5, 0.6):
        print(f"  H {H} m Q {Q} L/s eta {eta}: {9.81*H*Q*eta:.0f} W  (rule 5 H Q = {5*H*Q})")
print("   8 m, 2.5 L/s at 0.5 -> Wh/day", round(9.81*8*2.5*0.5*24))
print("   10 L bucket in 4 s ->", 10/4, "L/s")
print("   static pressure 9.81 kPa per m: 8 m ->", 9.81*8, "kPa; 30 m ->", 9.81*30)
print("   ram bound: 20 L/min x 2 m / 10 m =", 20*2/10, "L/min")
print("I. Wind P = 0.5 rho A v^3 Cp, rho 1.225 [sea level], Cp 0.3")
for D, v in ((2, 4), (2, 6), (2, 8), (3, 6), (3, 10)):
    A = math.pi*D*D/4
    print(f"  D {D} m, v {v} m/s: {0.5*1.225*A*v**3*0.3:.0f} W")
print("J. Shaft power P = T 2 pi n / 60")
print(f"  5 N m at 60 rpm {5*2*math.pi*60/60:.1f} W; 100 W at 150 rpm torque {100/(2*math.pi*150/60):.2f} N m; at 800 rpm {100/(2*math.pi*800/60):.2f} N m")
print("K. Belt drive ratio: wheel 40 rpm to 800 rpm needs 20:1")
print("   two stages sqrt:", math.sqrt(20), "; efficiency 0.95 each ->", 0.95**2, "; mechanical power needed for 100 W electrical at eta_gen 0.7:", 100/0.7/0.95**2)
print("   belt speed pi d n/60: 0.15 m pulley at 800 rpm", math.pi*0.15*800/60, "m/s; 0.05 m at 800 rpm", math.pi*0.05*800/60)
print("   60 rpm x 50/150 =", 60*50/150, "rpm")
print("L. Dump load R = V^2 / P")
print(f"  300 W at 14.4 V: {14.4**2/300:.3f} ohm, current {300/14.4:.1f} A")
print(f"  120 V 1500 W element: R {120**2/1500:.2f} ohm; on 12 V {12**2/9.6:.1f} W; on 24 V {24**2/9.6:.0f} W; on 48 V {48**2/9.6:.0f} W")
print(f"  six 55 W 12 V lamps {6*55} W; need for 330 W at 14 V: lamp R {12**2/55:.2f} ohm cold higher")
print("   number of 9.6 ohm elements in parallel on 48 V for 500 W:", 500/(48**2/9.6))
print("M. Self-excited induction generator: C = I0 / (2 pi f V)")
for I0, V, f in ((3, 230, 50), (4, 120, 60)):
    print(f"  I0 {I0} A, V {V}, f {f}: C = {I0/(2*math.pi*f*V)*1e6:.1f} uF; capacitor rating at least {1.5*V:.0f} V")
print("   slip: 4-pole 60 Hz sync 1800 rpm; generating 3 % above:", 1800*1.03)
print("N. Car alternator: 14 V x 60 A =", 14*60, "W; at 1500 rpm alternator, ratio from 150 rpm turbine", 1500/150)
print("O. Frequency droop band: 60 Hz +-5 % =", 60*0.95, "to", 60*1.05, "; volts per hertz at 120 V:", 120/60)
print("P. Genset charging: 100 Ah half-flat, 10 A charger, 12.5 A into genset? 14.4 V x 10 A / 0.8 =", round(14.4*10/0.8), "W of genset load")
print("Q. Winding temperature rise from resistance: R_hot/R_cold = 1.18 ->", round((1.18-1)/0.0039), "C rise")
