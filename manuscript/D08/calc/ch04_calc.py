"""D08 ch04 calculations: wire telegraph line resistance, current, range, contraction, leakage, poles, lightning distance. Plain python 3. Run: python3 ch04_calc.py > ch04_calc.out.txt
All constants are library values or assumptions and are marked [UNVERIFIED] in the chapter."""
import math
RHO_STEEL=0.15   # ohm mm2/m, library P2.5.1 (range 0.13-0.20)
RHO_CU=0.0172    # ohm mm2/m (D04 ch02)
DENS_STEEL=7850  # kg/m3 assumed
DENS_CU=8960     # kg/m3 assumed
def area(d): return math.pi*d*d/4
print("== A. Wire: area, ohm per km, mass per km")
for name,d,rho,dens in (("steel 2.5 mm",2.5,RHO_STEEL,DENS_STEEL),("steel 4.0 mm",4.0,RHO_STEEL,DENS_STEEL),("copper 2.5 mm",2.5,RHO_CU,DENS_CU),("copper 4.0 mm",4.0,RHO_CU,DENS_CU)):
    a=area(d); print(f"{name}: area {a:5.2f} mm2, {rho*1000/a:6.2f} ohm/km, {a*dens/1000:6.1f} kg/km")
print("steel resistivity sensitivity, 4.0 mm: rho 0.13 / 0.15 / 0.20 ->",[round(r*1000/area(4.0),1) for r in (0.13,0.15,0.20)],"ohm/km")

print("== B. Line current I = V/(R_line + R_coils + R_earth); one 300 ohm relay, earth 20 ohm (mA)")
def cur(v,d,km,coils=300,earth=20): return 1000*v/(RHO_STEEL*1000*km/area(d)+coils+earth)
for d in (2.5,4.0):
    for v in (12,24,48):
        print(f"{d} mm steel {v:2d} V:",[round(cur(v,d,k)) for k in (10,20,40,60)],"mA at 10,20,40,60 km")

print("== C. Maximum length for 30 mA (3 x a 10 mA pull-in): L = (V/0.030 - coils - earth)/(ohm per km)")
for d in (2.5,4.0):
    for v in (12,24,48):
        rk=RHO_STEEL*1000/area(d); L=(v/0.030-300-20)/rk; print(f"{d} mm steel {v} V: {L:5.1f} km")

print("== D. Worked example: 20 km of 4 mm steel, 24 V, two 300 ohm relays, two 10 ohm earths")
rl=RHO_STEEL*1000/area(4.0)*20; tot=rl+600+20
print(f"line {rl:.1f} ohm, total {tot:.1f} ohm, current {24/tot*1000:.1f} mA, margin over 10 mA pull-in {24/tot*1000/10:.2f}x")
print("same with the library iron value 8 ohm/km: line 160, total 780, current",round(24/780*1000,1),"mA (library figure; iron not steel)")

print("== E. Leakage: insulator leakage conductance per pole. Pole count 400, leak resistance per pole R_p in parallel, shunt = R_p/400")
for rp,label in ((1e9,"dry, 1 Gohm"),(1e7,"damp, 10 Mohm"),(1e6,"wet, 1 Mohm"),(2e5,"rime/wet snow, 0.2 Mohm")):
    print(f"{label}: all 400 poles in parallel = {rp/400:,.0f} ohm to earth")
print("Fraction of line current lost, distributed leakage on a 4 mm 24 V line, two 300 ohm relays, all leakage lumped as a shunt across the far relay (worst case, pessimistic)")
for rp in (1e9,1e7,1e6,2e5):
    shunt=rp/400; r_far=300; par=1/(1/shunt+1/r_far); tot=rl+300+par+20
    i=24/tot; v_far=i*par; i_relay=v_far/r_far
    print(f"R_p {rp:9.0f}: relay current {i_relay*1000:6.2f} mA (no-leak value {24/(rl+600+20)*1000:.1f} mA)")

print("== F. Thermal contraction of a span: dL = alpha * L * dT")
for name,al in (("steel",12e-6),("copper",17e-6)):
    print(name,"1 km, 60 C swing:",round(al*1000*60,2),"m; 50 m span, 60 C swing:",round(al*50*60*1000,1),"mm")
print("Sag s for span L and wire length slack: wire length = L + 8 s^2/(3 L). For 50 m span, sag 0.5 m (1%):", round(8*0.25/(3*50),4),"m extra; sag 1.0 m (2%):",round(8*1/(3*50),4),"m extra")
print("sag needed so that a 60 C contraction (12e-6*50*60=0.036 m) is absorbed: extra length 0.036 m = 8 s^2/150 -> s =",round(math.sqrt(0.036*150/8),3),"m; spare sag over that gives margin.")

print("== G. Pole and hardware counts for a 20 km line")
for sp in (40,50,60):
    n=20000/sp+1; print(f"span {sp} m: {n:.0f} poles straight-line; +10% corners/hills {n*1.1:.0f}")
print("wire mass for 20 km: 2.5 mm steel", round(area(2.5)*DENS_STEEL/1000*20), "kg; 4 mm steel", round(area(4.0)*DENS_STEEL/1000*20),"kg; 4 mm copper",round(area(4.0)*DENS_CU/1000*20),"kg")
print("crew labour: 400 poles at 6-10 poles/crew-day =",round(400/10),"to",round(400/6),"crew-days (assumed rates [UNVERIFIED])")

print("== H. Closed-circuit battery drain at 24 V and 30 mA")
p=24*0.030; print(f"{p:.2f} W, {p*24:.1f} Wh/day, {p*24/24:.2f} Ah/day at 24 V; for a 100 Ah 24 V bank with 50% allowed depth: {50/ (p*24/24):.0f} days with no charging")

print("== I. Relay coil: turns, wire length, resistance (mean turn 8 cm, 2000 turns)")
for d in (0.30,0.25,0.15,0.10):
    L=2000*0.08; R=RHO_CU*L/area(d); print(f"{d} mm copper wire: {L:.0f} m, {R:.0f} ohm, I at 12 V {12/R*1000:.0f} mA")
print("ampere-turns: 2000 turns x 25 mA =",2000*0.025,"At (library pull-in estimate 40-100 At)")

print("== J. Key click-suppression RC across key contacts: 0.1-1 uF with 10-50 ohm; energy in 0.5 uF at 24 V, and stored coil energy 0.5 L I^2 (L assumed 1 H for a 300 ohm relay [UNVERIFIED])")
print("cap energy 0.5*C*V^2 at 0.5 uF, 24 V:",0.5*0.5e-6*24*24*1e6,"uJ;  coil energy at 30 mA, 1 H:",0.5*1*0.03**2*1e3,"mJ")
print("time constant of release through diode only vs with 50 ohm series: L/R_coil =",1/300,"s (3.3 ms); with 50 ohm added, L/(300+50) =",round(1/350*1000,2),"ms [L=1 H assumed]")

print("== K. Morse speed on a wire line (units): 5 WPM, 12 WPM, 20 WPM, unit length = 1.2/WPM s")
for w in (5,12,20): print(f"{w} WPM: unit {1.2/w*1000:.0f} ms, dot {1.2/w*1000:.0f} ms, dash {3.6/w*1000:.0f} ms")

print("== L. Earth rod resistance (single vertical rod, Dwight/Sunde form R = rho/(2 pi L) (ln(4L/a) - 1)), rod 2.4 m, 16 mm dia")
for rho in (30,100,300,1000):
    L=2.4;a=0.008; R=rho/(2*math.pi*L)*(math.log(4*L/a)-1); print(f"rho {rho:4d} ohm m: {R:6.1f} ohm")
print("compare D04 ch08 table: 30 ohm m 12.1; 100 ohm m 40.4; 1000 ohm m 403.9 ohm (2.4 m rod)")

print("== M. Lightning distance by thunder count: d = 340 m/s * seconds; and induced voltage on a long wire, order only")
for s in (3,10,30,60): print(f"flash-to-bang {s} s: {340*s/1000:.2f} km")
print("Induced surge on a 20 km wire from a strike 500 m away: not computed; treat as lethal and instrument-destroying [no calculation offered].")

print("== N. Touch limit: line voltage and body: 48 V line, body resistance assumed 1000 ohm wet [UNVERIFIED] -> current",round(48/1000*1000),"mA; 24 V ->",round(24/1000*1000),"mA")
