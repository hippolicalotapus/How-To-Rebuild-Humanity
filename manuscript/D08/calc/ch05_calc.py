"""D08 ch05 calculations: antennas, tuned circuits, radio horizon, path loss, mast geometry, power budget. Plain python 3. Run: python3 ch05_calc.py > ch05_calc.out.txt
Constants are textbook values from memory or library values; the chapter marks them [UNVERIFIED]."""
import math
C=299.79  # speed of light, Mm/s -> lambda(m)=299.79/f(MHz)
print("== A. Wavelength and dipole length: lambda = 299.8/f ; half-wave dipole ~ 0.95*lambda/2 = 142.2/f (library rule 143/f)")
for f in (1.8,3.5,7.0,14.0,28.0,50.0,146.0):
    lam=C/f; print(f"{f:6.1f} MHz: lambda {lam:7.2f} m, half-wave dipole {143/f:6.2f} m (arms {143/f/2:5.2f} m), quarter-wave vertical {71.5/f:5.2f} m")

print("== B. Tuned circuit f = 159.15/sqrt(L_uH*C_pF) MHz (library handy form)")
for L,Cp in ((240,365),(240,20),(160,365),(160,120),(8,100),(2.0,50)):
    print(f"L {L} uH, C {Cp} pF: {159.15/math.sqrt(L*Cp):.3f} MHz")
print("capacitance needed for 7.0 MHz with L = 4 uH:",round((159.15/7.0)**2/4,1),"pF")

print("== C. Radio horizon (4/3 earth): d_km = 4.12*(sqrt(h1)+sqrt(h2)), h in m; optical d=3.57*(...)")
for h1,h2 in ((2,2),(10,2),(10,10),(15,15),(30,30),(30,10),(60,60)):
    print(f"heights {h1:3d} m and {h2:3d} m: radio {4.12*(math.sqrt(h1)+math.sqrt(h2)):5.1f} km, optical {3.57*(math.sqrt(h1)+math.sqrt(h2)):5.1f} km")

print("== D. Free-space path loss FSPL(dB)=32.44+20log10(f_MHz)+20log10(d_km)")
for f,d in ((7,100),(7,500),(146,10),(146,30),(146,60),(27,10),(27,30)):
    print(f"{f} MHz, {d} km: {32.44+20*math.log10(f)+20*math.log10(d):6.1f} dB")
print("note: FSPL is a floor, not a prediction: ground, trees, hills and ionosphere change it by tens of dB.")

print("== E. Link margin example: 5 W (37 dBm) into a dipole, -120 dBm receiver floor ASSUMED, not measured")
def dbm(w): return 10*math.log10(w*1000)
for w in (0.5,5,50):
    for f,d in ((146,30),(7,100)):
        fs=32.44+20*math.log10(f)+20*math.log10(d); rx=dbm(w)-fs
        print(f"{w:5.1f} W ({dbm(w):4.1f} dBm), {f} MHz, {d} km: free-space received {rx:6.1f} dBm; margin over -120 dBm assumed floor {rx+120:6.1f} dB")
print("a 10x power change is 10 dB; a 2x change is 3 dB: from 5 W to 50 W buys only 10 dB.")

print("== F. Mast and fall zone: guy radius, guy tension geometry, fall-zone clearance 1.5 x height (library)")
for h in (6,10,15,20):
    print(f"mast {h:2d} m: fall zone radius (1x) {h} m; library clearance to power lines 1.5x = {1.5*h:.0f} m; guy anchors at 0.7h = {0.7*h:.1f} m from base; guy length at 2/3 height {math.hypot(0.7*h,2*h/3):.1f} m")
print("Guy tension: horizontal wind load F on a mast, guy at angle theta from horizontal: T = F/cos(theta) per guy taking the load; vertical thrust adds T sin(theta).")
for F in (200,500,1000):
    th=math.atan((2*10/3)/(0.7*10)); print(f"10 m mast, wind load {F} N, one guy taking all: T = {F/math.cos(th):.0f} N ({F/math.cos(th)/9.81:.0f} kgf), vertical pull {F*math.tan(th):.0f} N")
print("wind load F = 0.5*rho*v^2*Cd*A: rho 1.2; v 25 m/s; Cd 1.2 (cylinder-ish, assumed); A = 0.05 m2 of mast+wire per metre x 10 m = 0.5 m2:",round(0.5*1.2*25**2*1.2*0.5),"N [UNVERIFIED]")

print("== G. Power budget for a field station: RX 1 W, TX key-down 15 W at 12 V; duty cycle on a schedule")
def day(rx_w,rx_h,tx_w,tx_h): return rx_w*rx_h+tx_w*tx_h
for label,rxh,txh in (("two 15 min schedules a day, 1 h RX each, 10 min TX total",2,10/60),("four schedules, 4 h RX, 30 min TX",4,0.5),("continuous watch 24 h RX, 1 h TX",24,1.0)):
    wh=day(1.0,rxh,15.0,txh); print(f"{label}: {wh:5.1f} Wh/day = {wh/12:5.2f} Ah/day at 12 V")
print("Receiver idle load 1 W for 24 h =",1*24,"Wh = 2 Ah at 12 V")

print("== H. Battery sizing: autonomy days, depth of discharge, cold derating")
daily=day(1,4,15,0.5)
for days in (3,5,7):
    for dod in (0.5,):
        for cold,lab in ((1.0,"20 C"),(0.7,"-20 C (0.7 assumed)")):
            ah=daily*days/12/dod/cold; print(f"{daily:.1f} Wh/day, {days} days autonomy, DoD {dod}, capacity factor {cold} ({lab}): {ah:5.1f} Ah at 12 V")

print("== I. Solar panel sizing: panel W = daily Wh /(peak-sun-hours * 0.7 system factor); central Alberta winter insolation assumed 1.0 h, summer 5.5 h [UNVERIFIED]")
for psh,lab in ((1.0,"Dec"),(2.5,"Mar/Oct"),(5.5,"Jun")):
    print(f"{lab}: {psh} peak sun hours: panel for {daily:.1f} Wh/day = {daily/(psh*0.7):5.1f} W")
print("Hand cranking at 20-50 W (library), for the daily budget of",round(daily,1),"Wh, minutes of cranking:",[round(daily/p*60) for p in (20,35,50)],"min at 20,35,50 W")

print("== J. Duty and TX heat: CW key-down duty about 40-50%: average TX power for a 15 W key-down rig keyed 45% over 10 minutes =",round(15*0.45,1),"W; amplifier efficiency 50% assumed -> input",round(15/0.5,1),"W")
print("input DC power for 5 W RF out at 50% efficiency:",10,"W; at 12 V that is",round(10/12,2),"A; at 13.8 V",round(10/13.8,2),"A")

print("== K. Coax and feedline loss: example assumed 0.1 dB per 10 m at HF, 1 dB per 10 m at 146 MHz for thin coax [UNVERIFIED]; 30 m of thin coax at 146 MHz =",3.0,"dB, i.e. half the power lost")

print("== L. SWR and reflected power: SWR 1.5 -> reflection coefficient (SWR-1)/(SWR+1)")
for s in (1.0,1.5,2.0,3.0,5.0):
    g=(s-1)/(s+1); print(f"SWR {s}: reflected power {g*g*100:5.1f}%, mismatch loss {-10*math.log10(1-g*g):.2f} dB")

print("== M. Frequency use: Morse CW occupied bandwidth about 1.5-3 x keying rate? bandwidth ~ 2.4 x WPM Hz (rule of thumb [UNVERIFIED]):")
for w in (5,12,20,30): print(f"{w} WPM: about {2.4*w:.0f} Hz; a 500 Hz filter fits ~{500/(2.4*w*2):.1f} stations at 2x spacing")

print("== N. Schedule table: station hours for 3 nets; time-of-day propagation not computed (no model). Local-night, local-noon assumptions flagged in the chapter.")

print("== O. Power line clearance: antenna wire swing and fall radius")
for h in (10,15,20):
    print(f"mast {h} m: a mast that falls reaches {h} m; stay at least {1.5*h:.0f} m from any power line (library 1.5 x); a long wire antenna that falls adds its own length")

print("== P. Lightning distance: flash-to-bang seconds x 0.34 km:",[ (s,round(0.34*s,1)) for s in (5,10,30,60)])
