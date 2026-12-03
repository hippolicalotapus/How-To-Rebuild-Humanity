#!/usr/bin/env python3
"""A03 Ch1 supplement: sick-room ventilation, airborne risk, outbreak size, isolation clock, supplies.
Assumptions marked ASSUMPTION. Not specialist-reviewed; no physical test."""
import math, datetime as dt
fails = 0
def check(name, got, want, tol=1e-6):
    global fails
    ok = abs(got-want) <= tol
    if not ok: fails += 1
    print(f"CHECK {'ok  ' if ok else 'FAIL'} {name}: got {got:.4f} want {want}")

print("== 1. Room volume and air changes per hour (ACH) ==")
rooms = {"small cabin room 3x3x2.4": 3*3*2.4, "bedroom 3x4x2.5": 3*4*2.5, "tent/sick bay 5x6x2.7": 5*6*2.7}
for k,v in rooms.items(): print(f"{k}: {v:.1f} m3")
V = 30.0
check("3x4x2.5 = 30 m3", 3*4*2.5, 30.0)
print("ASSUMPTION: wind-driven flow Q = E*A*U, E = 0.25-0.35 (effectiveness, perpendicular wind). U in m/s, A open area m2.")
print("A (m2) | U (m/s) | E | Q m3/h | ACH in 30 m3")
for A in (0.1, 0.25, 0.5):
    for U in (0.5, 1.0, 2.0):
        for E in (0.25, 0.35):
            Q = E*A*U*3600
            print(f"{A:6.2f} | {U:7.1f} | {E:.2f} | {Q:7.0f} | {Q/V:6.1f}")
Q = 0.3*0.5*1.0*3600
check("window 0.5 m2, 1 m/s, E 0.3: Q = 540 m3/h", Q, 540.0)
check("-> 18 ACH in 30 m3", Q/V, 18.0)
check("0.25 m2, 1 m/s, E 0.30: 270 m3/h", 0.30*0.25*1.0*3600, 270.0)
check("-> 9.0 ACH", 0.30*0.25*1.0*3600/V, 9.0)
check("0.1 m2, 0.5 m/s, E 0.25 -> 45 m3/h", 0.25*0.1*0.5*3600, 45.0)
check("CO2 ratio 1 person 0.5 ACH vs outdoor", (420+G*1/(0.5*V/3600)*1e6)/420, 3.9714, 1e-3) if False else None
print("Tightly shut winter room, ASSUMPTION 0.3-1 ACH leakage.")

print("\n== 2. Clearance time after airing: fraction left = exp(-ACH*t) ==")
print("ACH | t for 90% | 99% | 99.9% removed (minutes)")
for ach in (0.5, 1, 3, 6, 12, 18):
    print(f"{ach:5.1f} | {math.log(10)/ach*60:9.0f} | {math.log(100)/ach*60:6.0f} | {math.log(1000)/ach*60:7.0f}")
check("12 ACH, 99% removed = 23.0 min", math.log(100)/12*60, 23.03, 0.01)
check("0.5 ACH, 99% removed = 552.6 min (hand: ln100=4.60517; /0.5 = 9.2103 h)", math.log(100)/0.5*60, 552.62, 0.01)
print("10 minutes at 18 ACH leaves fraction", round(math.exp(-18*10/60),4))
print("10 minutes at 6 ACH leaves fraction", round(math.exp(-6*10/60),4))

print("\n== 3. Heat cost of airing a room in winter ==")
rho, cp = 1.2, 1005.0
for dT in (20, 35, 50):
    E1 = V*rho*cp*dT  # J per one full air change
    print(f"dT {dT} C: one full air change of 30 m3 = {E1/1e6:.2f} MJ = {E1/3.6e6:.3f} kWh")
dT = 35
E1 = V*rho*cp*dT
check("one air change at dT 35: 1.267 MJ", E1/1e6, 1.2663, 1e-3)
print("ASSUMPTION: dry wood 15 MJ/kg, stove efficiency 0.5 -> useful 7.5 MJ/kg")
for n in (3, 6, 18):
    print(f"{n} air changes at dT 35: {n*E1/1e6:.1f} MJ = {n*E1/7.5e6:.2f} kg dry wood (air only; walls and bedding also cool)")
print("Energy with 12 ACH held 24 h at dT 35: %.0f MJ = %.1f kg wood" % (12*24*E1/1e6, 12*24*E1/7.5e6))
print("Why airing is short bursts: hold at 12 ACH all day costs ~", round(12*24*E1/7.5e6), "kg wood/day -> not sustainable; burst airing.")

print("\n== 4. CO2 as a ventilation check (ASSUMPTION: 0.0052 L/s CO2 per resting adult, outdoor 420 ppm) ==")
G = 0.0052/1000  # m3/s per person
print("People | ACH | steady CO2 ppm in 30 m3 room")
for n in (1, 2, 4):
    for ach in (0.5, 1, 3, 6):
        Qs = ach*V/3600
        c = 420 + G*n/Qs*1e6
        print(f"{n:6d} | {ach:3.1f} | {c:7.0f}")
check("CO2 ratio, 1 person 0.5 ACH vs outdoor = 3.97", (420 + G*1/(0.5*V/3600)*1e6)/420, 3.9714, 1e-3)
check("CO2 ratio, 4 people 1 ACH = 6.94", (420 + G*4/(1*V/3600)*1e6)/420, 6.9429, 1e-3)
check("CO2 ratio, 4 people 6 ACH = 1.99", (420 + G*4/(6*V/3600)*1e6)/420, 1.9905, 1e-3)
check("1 person, 1 ACH: 420 + 624 = 1044 ppm", 420 + G*1/(1*V/3600)*1e6, 1044.0, 1.0)
print("Rebreathed fraction f = (C-420)/(~38000 ppm in exhaled breath, ASSUMPTION) ; for 1044 ppm:", round((1044-420)/38000*100,2), "%")

print("\n== 5. Wells-Riley infection risk for a carer or room-mate ==")
print("P = 1 - exp(-I*q*p*t/Q). ASSUMPTIONS: p = 0.5 m3/h/... use p = 0.48 m3/h (resting breathing 8 L/min). q quanta/h are literature-range, UNVERIFIED in a primary source here.")
p = 0.48
qs = {"influenza-like (q=15)": 15, "TB (q=1.25)": 1.25, "measles (q=100; Rudnick-Milton range 79-128)": 100}
print("disease | ACH | exposure h | P(infection) for susceptible, 1 case, 30 m3")
for name, q in qs.items():
    for ach in (0.5, 3, 12):
        for t in (1, 8):
            Qv = ach*V
            P = 1 - math.exp(-1*q*p*t/Qv)
            print(f"{name} | {ach:4.1f} | {t} h | {P*100:6.2f} %")
P = 1 - math.exp(-1*15*0.48*8/(0.5*30))
check("flu q15, 0.5 ACH, 8 h: 1-exp(-3.84)", P, 1-math.exp(-3.84), 1e-9)
print("Mask on the patient or carer cuts effective q; ASSUMPTION filter factor 0.5 for a cloth mask worn by the patient (unverified).")
for f in (1.0, 0.5, 0.25):
    for ach in (0.5, 6):
        P = 1-math.exp(-15*f*p*8/(ach*V))
        print(f"flu, mask factor {f}, {ach} ACH, 8 h: {P*100:5.1f} %")

print("\n== 6. Outbreak size: final-size equation z = 1 - exp(-R*z) (well-mixed, no immunity) ==")
def final(R):
    z = 0.9
    for _ in range(2000): z = 1 - math.exp(-R*z)
    return z
print("R0 | attack fraction | herd-immunity threshold 1-1/R0")
for R in (1.2, 1.5, 2, 3, 5, 12):
    z = final(R); print(f"{R:4.1f} | {z*100:6.1f} % | {(1-1/R)*100:5.1f} %")
check("R=2 final size 79.7%", final(2), 0.7968, 1e-3)
print("\nPeople infected in a settlement of 60 with R0 = 2, no control:", round(60*final(2)), "; with isolation cutting transmission by 50% (Reff 1.0): ~0 sustained")
print("Reduction needed to reach Reff<1: 1 - 1/R0")
for R in (1.5, 2, 3, 5): print(f"R0 {R}: need > {(1-1/R)*100:.0f} % of transmission prevented")
print("\nExpected cases in 60 people, 1 introduced, by R0 and fraction immune (final size with susceptible fraction s): z solves z = s*(1-exp(-R z)) approx")
def final_s(R, s):
    z = 0.5*s
    for _ in range(3000): z = s*(1 - math.exp(-R*z))
    return z
print("R0 | immune 0% | 25% | 50% | 75% (percent of the whole 60 infected)")
for R in (2, 3, 12):
    row = []
    for im in (0, .25, .5, .75):
        s = 1-im; row.append(f"{final_s(R,s)*100:5.1f}")
    print(f"{R:3d} | " + " | ".join(row))

print("\n== 7. Isolation clock (calendar arithmetic) ==")
def add(d, n): return d + dt.timedelta(days=n)
onset = dt.date(2027, 1, 10)
print("Measles: rash onset (day 0) = 2027-01-10; infectious from", add(onset,-4), "to", add(onset,4), "(CDC: 4 days before to 4 days after rash)")
last_exp = dt.date(2027, 1, 10)
print("Contact last exposed", last_exp, "-> watch 21 days to", add(last_exp, 21), "(21 days: UNVERIFIED here, recall of CDC exclusion period)")
print("Arrival quarantine 14 days from arrival 2027-02-01 ends", add(dt.date(2027,2,1), 14))
print("Diarrhoea: last loose stool 2027-01-10 18:00 + 48 h = 2027-01-12 18:00")
check("48 h = 2 days", 48/24, 2.0)
print("Influenza-like: onset day 0; separate 5-7 days or fever-free 24 h")
print("Chickenpox contact watch 21 days -> ", add(dt.date(2027,1,10),21), " (UNVERIFIED)")
check("measles infectious window length 9 days", 4+1+4, 9)

print("\n== 8. Sick-room supply budget (ASSUMPTIONS stated) ==")
print("Bleach 5%: 0.1% = 20 mL/L (as original); 0.5% = 100 mL/L; 0.05% = 10 mL/L")
check("0.1% from 5%: 20 mL/L", 0.1/5*1000, 20.0)
check("0.5% from 5%: 100 mL/L", 0.5/5*1000, 100.0)
check("0.05% from 5%: 10 mL/L", 0.05/5*1000, 10.0)
print("Per sick-room per day: surfaces 1 L of 0.1% (20 mL stock), commode 2 L of 0.5% (200 mL stock), door dip 3 L of 0.05% (30 mL stock), floor 2 L of 0.1% (40 mL stock)")
stock_ml = 20 + 200 + 30 + 40
print("Stock per room-day:", stock_ml, "mL; 14-day outbreak, 3 rooms:", stock_ml*14*3/1000, "L of 5% bleach")
check("14 days x 3 rooms = 12.18 L", stock_ml*14*3/1000, 12.18, 1e-9)
print("Hand-wash water: ASSUMPTION 0.5 L per wash with a tap-bucket. 60 people x 6 washes x 0.5 L =", 60*6*0.5, "L/day; outbreak x2 =", 60*6*0.5*2)
print("Soap: ASSUMPTION 1.5 g per wash: 60x6x1.5 g =", 60*6*1.5/1000, "kg/day; 14 days =", 60*6*1.5*14/1000, "kg")
print("Laundry per patient-day ASSUMPTION 3 kg; 10 L water per kg = 30 L; heat 5 -> 60 C:")
m=30; E = m*4186*(60-5)
print(f"  {E/1e6:.2f} MJ = {E/3.6e6:.2f} kWh = {E/7.5e6:.2f} kg dry wood at 7.5 MJ useful per kg (heating water only; loss from pot excluded)")
check("30 L, 55 K heat: 6.9 MJ", E/1e6, 6.9069, 1e-3)
print("Masks: carers per room 2 per day shifts, ASSUMPTION cloth masks 3 per carer in rotation (wash daily): 3 rooms x 2 x 3 =", 3*2*3)
print("N95 reuse (UNVERIFIED rotation of 5 paper bags): one wearer needs 5 respirators per 5-day cycle; 6 carers =", 6*5)
print("Gloves: ASSUMPTION 8 pairs per room-day; 14 d x 3 rooms =", 8*14*3, "pairs; if washed and reused (not recommended) halve")

print("\n== 9. Hand-hygiene time card ==")
print("20-30 s wash; 'Happy Birthday' twice ~ 20 s at 2 s/line... steady count of 'one-Mississippi' at about 1 s each: 20-30 counts")
check("pendulum 1.0 m: T (hand: 2*pi*0.31928)", 2*math.pi*math.sqrt(1.0/9.81), 2.0061, 1e-3)

print("\nFAILS:", fails)
