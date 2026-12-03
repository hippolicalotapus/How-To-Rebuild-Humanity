#!/usr/bin/env python3
"""A05 Chapter 2A - charcoal arithmetic. Every number quoted in the chapter comes from this script.
Run: python3 review/calc/A05_charcoal_calc.py > review/calc/A05_charcoal_calc.out.txt
All asserts must pass. Inputs marked ASSUMED are not measured values.
"""
import math

HD = 18.5          # MJ/kg net heat of oven-dry wood (FAO; same value as A01 Ch3 section 8.1)
HC = 29.0          # MJ/kg charcoal, original Vol05 Ch2 s5 says 29-30 (unverified here)
LV = 2.44          # MJ/kg to evaporate water (as in A01 Ch3)
CORD = 128 * 0.3048**3   # m3, true stacked cord (A01 Ch3 section 8.3)
ASPEN_CORD_KG = 0.35 * 1000 * 79 * 0.3048**3   # oven-dry kg per cord (A01 Ch3 8.3)
BIRCH_CORD_KG = 0.48 * 1000 * 79 * 0.3048**3

def hdr(t): print("\n=== " + t + " ===")

hdr("1. Original check: 1.5 cords, 1300 kg dry wood, 25 % yield")
print(f"true cord = {CORD:.4f} m3; 1.5 cords = {1.5*CORD:.3f} m3 (original: about 5.4)")
print(f"kg per cord implied by 1300 kg / 1.5 = {1300/1.5:.0f}; A01 aspen {ASPEN_CORD_KG:.0f}, birch {BIRCH_CORD_KG:.0f}")
ch = 1300 * 0.25
print(f"charcoal = {ch:.0f} kg (original: about 330)")
v_lo, v_hi = ch/250, ch/200
print(f"volume at 250 and 200 kg/m3 = {v_lo:.2f} to {v_hi:.2f} m3 (original: about 1.5)")
assert abs(CORD*1.5 - 5.44) < 0.05 and 1.2 < v_lo < v_hi < 1.7

hdr("2. Energy retained in the charcoal")
print("yield % | energy retained % | energy lost to gas, tar, steam %")
for y in (0.10, 0.15, 0.20, 0.25, 0.30):
    r = y*HC/HD
    print(f"{y*100:5.0f}   | {r*100:6.1f}            | {100-r*100:6.1f}")
assert abs(0.25*HC/HD - 0.3919) < 1e-3
print("Break-even yield for equal energy per kg of wood used: y = HD/HC = %.1f %%" % (HD/HC*100))
print("Charcoal per MJ of heat in wood: 1 kg charcoal replaces %.2f kg oven-dry wood by heat content" % (HC/HD))
print("Weight ratio wood:charcoal at 25 %% yield = %.1f : 1, at 10 %% = %.1f : 1" % (1/0.25, 1/0.10))

hdr("3. Drum retort batch (200 L drum)")
drum_L = 200.0
head = 0.05; h_int = 0.876   # ASSUMED standard 55-gallon drum inside height ~0.876 m
fill = (h_int-head)/h_int
pack = 0.9       # ASSUMED: round container packs 90 % as densely as a stacked cord
V = drum_L/1000*fill
print(f"fill fraction of height = {fill:.3f}; wood volume = {V:.3f} m3")
batch = {}
for name, cordkg in (("aspen", ASPEN_CORD_KG), ("birch", BIRCH_CORD_KG)):
    rho = cordkg/CORD
    m = V*rho*pack
    batch[name] = m
    print(f"{name}: stacked dry density {rho:.0f} kg/m3 -> load {m:.1f} kg; charcoal at 20/25/30 %: {m*.2:.1f} / {m*.25:.1f} / {m*.30:.1f} kg")
assert 30 < batch["aspen"] < 45 and 45 < batch["birch"] < 60

hdr("4. Energy flows in one aspen drum batch")
m = batch["aspen"]; y = 0.25
E_wood = m*HD
E_char = m*y*HC
E_vol = E_wood - E_char
print(f"wood energy {E_wood:.0f} MJ; charcoal {m*y:.1f} kg = {E_char:.0f} MJ ({E_char/E_wood*100:.0f} %); gas+tar+steam energy {E_vol:.0f} MJ")
for hrs in (2, 3, 4):
    print(f"  if released over {hrs} h: mean {E_vol*1e6/(hrs*3600)/1000:.0f} kW")
assert 400 < E_vol < 430
# heat to carry out the process
cp_w, cp_s, T = 1.7, 0.49, 450-20     # kJ/kg/K ASSUMED wood, steel; temperature rise
m_drum = 18.0                         # kg ASSUMED drum mass
mc = 0.12                             # ASSUMED moisture, wet basis
water = m*mc/(1-mc)
Q_wood = m*cp_w*T/1000
Q_steel = m_drum*cp_s*T/1000
Q_water = water*(LV + 4.186*80/1000)
Q_tot = Q_wood+Q_steel+Q_water
print(f"heat to wood {Q_wood:.1f} MJ, drum {Q_steel:.1f} MJ, water ({water:.1f} kg) {Q_water:.1f} MJ; total {Q_tot:.1f} MJ (pyrolysis heat ignored)")
Hu_fire = HD*0.8 - LV*0.2        # firebox fuel at 20 % moisture
print(f"firebox fuel net heat at 20 % moisture = {Hu_fire:.2f} MJ/kg")
for eta in (0.10, 0.15, 0.20):
    kg = Q_tot/eta/Hu_fire
    print(f"  fire-to-drum transfer {eta*100:.0f} %: firebox wood {kg:.1f} kg = {kg/(m*y):.1f} kg per kg charcoal; heat input {Q_tot/eta:.0f} MJ")
    assert kg > 0
print(f"Gas energy available / heat input at 15 %: {E_vol/(Q_tot/0.15):.2f}  (above 1: the gas alone could drive the burn once running)")
assert E_vol > Q_tot/0.15

hdr("5. Earth mound geometry")
for D in (2.0, 3.0):
    r = D/2
    Vh = 2/3*math.pi*r**3
    A = 2*math.pi*r**2
    cords = Vh/CORD
    for t in (0.05, 0.10):
        pass
    print(f"D {D} m: hemisphere {Vh:.2f} m3 = {cords:.2f} cord (upper bound); x0.85 (ASSUMED chimney and gaps) = {cords*.85:.2f} cord")
    print(f"   cover area {A:.1f} m2; earth at 5 cm {A*.05:.2f} m3, at 10 cm {A*.10:.2f} m3 = {A*.05*1500/1000:.1f} to {A*.10*1500/1000:.1f} t at 1500 kg/m3 (ASSUMED)")
    wood = cords*.85*ASPEN_CORD_KG
    print(f"   dry aspen {wood:.0f} kg -> charcoal at 10/15/20 %: {wood*.10:.0f} / {wood*.15:.0f} / {wood*.20:.0f} kg")
assert abs(2/3*math.pi*1.0**3/CORD*.85 - 0.49) < 0.02
assert 1.5 < 2/3*math.pi*1.5**3/CORD*.85 < 2.0

hdr("6. Reserve planning table (charcoal need -> dry wood, batches)")
drum_char = batch["aspen"]*0.25
print(f"drum batch (aspen, 25 %): {drum_char:.1f} kg charcoal")
print("need kg/yr | dry wood kg at 25 % | aspen cords (oven-dry) | drum batches | wood kg at 15 % mound | cords at 15 %")
for need in (25, 50, 100, 200, 500):
    w25 = need/0.25; w15 = need/0.15
    print(f"{need:6d}     | {w25:7.0f}            | {w25/ASPEN_CORD_KG:6.2f}               | {math.ceil(need/drum_char):4d}         | {w15:7.0f}                | {w15/ASPEN_CORD_KG:5.2f}")
print("storage volume of 100 kg at 200 and 250 kg/m3 = %.2f to %.2f m3" % (100/250, 100/200))
assert math.ceil(100/drum_char) == 11

hdr("7. Carbon monoxide from charcoal burned in a room (bounding, illustrative)")
Vm = 24.05  # L/mol at 20 C
fc = 0.80   # carbon mass fraction ASSUMED (retort charcoal 78-90 % per PubChem excerpt)
def co_L(mkg, phi): return mkg*fc*1000/12.011*phi*Vm
room = 30.0   # m3 ASSUMED 3 x 4 x 2.5
for mkg, phi in ((0.25, 0.05), (0.25, 0.10), (0.25, 0.30), (1.0, 0.10)):
    L = co_L(mkg, phi)
    print(f"burn {mkg} kg, {phi*100:.0f} % of carbon to CO: {L:.0f} L CO; sealed {room:.0f} m3 room -> {L/(room*1000)*1e6:.0f} ppm")
assert abs(co_L(0.25,0.10)/(room*1000)*1e6 - 1334) < 5
print("Ventilated: C(t) = G/Q * (1 - exp(-ACH t)); G = CO volume rate, Q = ventilation flow = ACH*room")
L = co_L(0.25, 0.10); burn_h = 3.0
G = L/(burn_h*3600)   # L/s
print(f"G = {G*1000:.2f} mL/s over {burn_h} h")
print("ACH /h | Q L/s | steady ppm | ppm at end of burn")
for ach in (0.1, 0.5, 1.0, 2.0, 5.0):
    Q = ach*room*1000/3600
    ss = G/Q*1e6
    end = ss*(1-math.exp(-ach*burn_h))
    print(f"{ach:5.1f}  | {Q:5.1f} | {ss:8.0f}   | {end:8.0f}")
print("Even at 5 air changes per hour (a gale through the room) the steady value is above the 25 ppm guideline in the original table.")
assert G/(5*room*1000/3600)*1e6 > 25

hdr("8. Water quench of a hot charcoal bed")
mc_kg = 100.0; cpc = 1.0   # kJ/kg/K ASSUMED
Tc = 400.0; Tf = 100.0
Q = mc_kg*cpc*(Tc-Tf)/1000
per_kg_w = 4.186*90/1000 + 2.26       # water from 10 C, fully evaporated, MJ/kg
w = Q/per_kg_w
vs = 1.672   # m3/kg specific volume saturated steam, 1 atm (standard steam table value)
print(f"cooling {mc_kg:.0f} kg charcoal {Tc:.0f}->{Tf:.0f} C removes {Q:.0f} MJ; if all by evaporation: {w:.1f} kg water -> {w*vs:.0f} m3 steam at 100 C")
assert 10 < w < 13 and 17 < w*vs < 21

hdr("9. Energy per kg of boiled water: charcoal vs wood (A01 efficiency 0.25 assumed for both)")
q = 4.186*95/1000
print(f"1 L from 5 to 100 C needs {q:.3f} MJ; charcoal at 0.25 = {q/(0.25*HC)*1000:.0f} g; air-dry wood = {q/(0.25*(HD*.8-LV*.2))*1000:.0f} g")

print("\nALL CHECKS PASSED")
