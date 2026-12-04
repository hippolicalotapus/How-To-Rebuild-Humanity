#!/usr/bin/env python3
"""A03 Ch5 supplement: dental infection and chronic-condition continuity arithmetic.
Every figure in the chapter comes from here. Doses are the ORIGINAL Vol 3 Ch 5 figures (not independently
verified); this script only does arithmetic on them. ASSUMPTION marks invented planning inputs.
Not specialist-reviewed; no physical test."""
import math
fails = 0
def check(name, got, want, tol=1e-9):
    global fails
    ok = abs(got-want) <= tol
    if not ok: fails += 1
    print(f"CHECK {'ok  ' if ok else 'FAIL'} {name}: got {got:.4f} want {want}")

print("== 1. Lidocaine ceiling (Original 5.2): 2% = 20 mg/mL, cartridge 1.8 mL ==")
cart_mg = 20*1.8; check("cartridge mg", cart_mg, 36)
print("kg | plain 4.5 mg/kg: mg, mL(2%), cartridges | with epi 7 mg/kg: mg, mL, cartridges")
for kg in (15,20,30,50,70,90):
    p=4.5*kg; e=7*kg
    print(f"{kg:3d} | {p:6.1f} {p/20:5.1f} {p/cart_mg:5.2f} | {e:6.1f} {e/20:5.1f} {e/cart_mg:5.2f}")
print("child 15 kg at 4 mg/kg: mg", 4*15, " mL 2%", 4*15/20, " cartridges", round(4*15/cart_mg,2))
check("15 kg child 4 mg/kg in cartridges (Original says 'near 1.5')", 60/36, 1.6667, 1e-3)
print("1% vial 20 mL = mg", 10*20, " ; 70 kg plain ceiling mL of 1% =", 4.5*70/10)
check("70 kg plain ceiling mg", 4.5*70, 315)
check("70 kg epi ceiling mg", 7*70, 490)
print("Heart patient 2 cartridges epi-containing 2% = mg", 2*cart_mg, " (epinephrine 1:100,000 = 0.01 mg/mL x1.8 x2 =", 0.01*1.8*2, "mg ASSUMED strength)")

print("\n== 2. Antibiotic course counts, adult (Original 4.8) ==")
for name,mg_dose,perday in (("amoxicillin 500",500,3),("penicillin V 500",500,4),("cephalexin 500",500,4),("metronidazole 500",500,3),("clindamycin 300",300,4)):
    for d in (5,7):
        print(f"{name} x{perday}/d x{d} d: {perday*d} tablets/capsules of {mg_dose} mg = {perday*d*mg_dose/1000:.1f} g")
check("amox 7 d tablets", 3*7, 21)
print("Amoxicillin + metronidazole 7 d adult = 42 tablets"); check("combo", 21+21, 42)
print("prophylaxis amoxicillin 2 g = 4 x 500 mg tablets", 2000/500)

print("\n== 3. Child weight table (Original mg/kg/day; label governs) ==")
print("Amoxicillin 40 mg/kg/day in 3 doses, cap 500 mg/dose")
print("kg | mg/day | mg/dose | capped | 250mg/5mL susp mL/dose | 250 mg caps/dose")
for kg in (8,10,15,20,25,30,37.5,40):
    day=40*kg; dose=day/3; cap=min(dose,500)
    print(f"{kg:5.1f} | {day:6.0f} | {dose:6.1f} | {cap:6.1f} | {cap/250*5:5.1f} | {cap/250:4.2f}")
check("cap reached at kg", 500*3/40, 37.5)
print("Metronidazole 30 mg/kg/day in 3 doses (adult 1500 mg/day cap):  cap at kg", 1500/30)
for kg in (10,20,30):
    print(f"  {kg} kg: {30*kg:.0f} mg/day, {30*kg/3:.0f} mg/dose")
print("Child 20 kg, 7-day amoxicillin total mg:", 40*20*7, " = 250 mg-equivalents", 40*20*7/250)

print("\n== 4. Pain relief: daily ceilings (Original) ==")
check("ibuprofen adult 400 q8 = 1200", 400*3, 1200)
print("ibuprofen 400 q6h = ", 400*4, "mg/day exceeds 1200 cap by", 400*4-1200)
print("acetaminophen 1000 q8h = 3000; q6h 4 doses =", 1000*4, "exceeds 3000 cap by", 1000*4-3000)
print("acetaminophen 500-1000 mg every 6-8h: max doses per day at 1000 mg =", 3000//1000)
print("Child: acetaminophen 15 mg/kg q6h x4 =", 15*4, "mg/kg/day; Ch4 table 5 doses x15 =", 15*5, "(= 75 mg/kg/day)")
print("Child: ibuprofen 10 mg/kg q8h x3 =", 10*3, "mg/kg/day vs table 40 mg/kg/day ceiling")
print("Combined adult day plan: ibuprofen 400 at 06,14,22; acetaminophen 1000 at 08,16,24 -> ibu", 3*400, "acet", 3*1000)
print("Child 20 kg: ibuprofen dose", 10*20, "mg; acetaminophen dose", 15*20, "mg; acet daily", 15*20*4)
print("Liquid volume example: acetaminophen 160 mg/5 mL, 300 mg dose =", 300/160*5, "mL (ASSUMED strength; read label)")
print("Liquid volume example: ibuprofen 100 mg/5 mL, 200 mg dose =", 200/100*5, "mL (ASSUMED strength; read label)")

print("\n== 5. Salt rinse and salt intake ==")
g_per_cup = 3.0  # 1/2 tsp salt ~3 g (ASSUMED 6 g per tsp)
print("1/2 tsp salt ~3 g in 240 mL =", round(g_per_cup/240*100,2), "% w/v; physiological saline 0.9 % ->", round(g_per_cup/240*100/0.9,2), "x")
print("Rinse volume per day, 5 rinses x 120 mL =", 5*120, "mL; salt per day =", round(5*120/240*3,1), "g; 5 days =", round(5*120/240*3*5,1), "g")
print("1 tsp salt ~6 g NaCl -> sodium =", round(6*0.393,2), "g (NaCl 39.3 % Na)")
check("sodium fraction of NaCl", 22.99/(22.99+35.45), 0.3934, 1e-3)
print("Per 100 people at 1 tsp/day (Original ceiling): salt kg/yr =", round(100*6*365/1000,0))

print("\n== 6. Glucose rescue (Original 10.5: 15 g) ==")
tsp_g = 4.2; tbsp_honey_g = 21; honey_sugar = 0.82
print("sugar tsp for 15 g =", round(15/tsp_g,2), "; Original '3 tsp' gives", round(3*tsp_g,1), "g")
print("honey tbsp: sugars =", round(tbsp_honey_g*honey_sugar,1), "g (ASSUMED 21 g/tbsp, 82 % sugars)")
print("juice half cup 120 mL at ~10 g/100 mL (ASSUMED) =", 12, "g; for 15 g need", 150, "mL")
print("Three rounds of 15 g =", 45, "g; sugar tsp per 3 rounds =", round(45/tsp_g,1))
print("Community rescue stock: 10 people at risk x 2 episodes/month x 15 g x 12 mo =", 10*2*15*12/1000, "kg sugar")
check("rescue sugar kg", 10*2*15*12/1000, 3.6)

print("\n== 7. Insulin runway (U-100: 100 units/mL) ==")
vial_units = 10*100; pen_units = 3*100
print("10 mL vial =", vial_units, "units; 3 mL cartridge =", pen_units)
print("Total dose/day  | days per vial | vials per year | in-use vial 28-day label limit wastes units?")
for tdd in (10,20,30,40,50):
    days = vial_units/tdd
    waste = max(0, vial_units - tdd*28)
    print(f"{tdd:4d} u/d | {days:6.1f} d | {365/days:5.1f} | units unused at day 28: {waste:5.0f} ({waste/vial_units*100:.0f} %)")
check("28 d x 36 u = 1008 = a vial", 28*36, 1008)
print("TDD that exactly uses a 1000-unit vial in 28 days =", round(1000/28,1), "u/day")
print("Weight-based planning (ASSUMED 0.5 u/kg/day typical start; clinician sets real dose)")
for kg in (20,40,60,70):
    tdd=0.5*kg
    print(f"  {kg} kg: {tdd:.0f} u/d; vials/yr {tdd*365/1000:.1f}")
print("Community: ASSUMED type 1 prevalence 0.4 % of 500 people =", 500*0.004, "persons")
n1 = 2
print("2 persons x 30 u/d x 365 =", n1*30*365, "units =", n1*30*365/1000, "vials per year")
print("Stock of 20 vials, 2 people at 30 u/d: runway days =", 20*1000/(2*30), "= years", round(20*1000/(2*30)/365,2))
print("Reduce to survival-minimum 70 % of dose: runway", round(20*1000/(2*30*0.7)), "d (clinician must judge; risk of ketoacidosis rises)")
print("Syringe reuse: 2 persons x 4 injections/day x 365 =", 2*4*365, "injections; at 3 uses each ->", math.ceil(2*4*365/3), "syringes (Original allows 'a few'; unverified)")

print("\n== 8. Inhaler (salbutamol) counting ==")
for puffs in (200, 100):
    for per_day in (0.5, 2, 8, 20):
        print(f"{puffs}-dose canister, {per_day} puffs/day -> {puffs/per_day:.0f} days")
print("Severe attack 10 puffs = 5 percent of a 200-dose canister:", 10/200*100, "%")
print("Original step: 2-4 puffs q20 min x3 = ", 2*3, "to", 4*3, "puffs in first hour")
print("Prednisone 40 mg x 5 d = 200 mg; with 5 mg tablets", 200/5, "; with 20 mg tablets", 200/20)
print("Prednisone 50 mg x 5 d = 250 mg; 5 mg tablets", 250/5)
print("Child 20 kg 1-2 mg/kg = ", 20, "to", 40, "mg/day (max 40) x 5 d =", 100, "-", 200, "mg")

print("\n== 9. Community medicine planning (ASSUMED prevalence; recalled, not looked up) ==")
pop = 500
prev = {"type 2 diabetes":0.08,"type 1 diabetes":0.004,"hypertension (adults treated)":0.15,"asthma":0.08,"epilepsy":0.006,"hypothyroid":0.03,"heart failure":0.015,"COPD":0.03}
for k,v in prev.items(): print(f"  {k:32s} {v*100:5.1f} % -> {pop*v:5.1f} people")
print("Daily tablets for one hypertension patient 1/day; 75 persons x 365 =", 75*365, "tablets/yr")
print("Levothyroxine 15 persons x 365 =", 15*365, "tablets/yr")
print("Half-tablet strategy halves count: ", 75*365/2)
print("Alternate-day dosing average daily fraction = 0.5; 90 tablets last", 180, "days")
print("Tablet runway: stock S, users n, 1 tablet/d: S/n days; e.g. 2000/75 =", round(2000/75,1))
print("Stock-out calendar: ordering lead time unknown; reorder trigger = runway - rationing decision time; example runway 90 d, decision 30 d -> trigger at 60 d")

print("\n== 10. Storage and cold chain arithmetic ==")
print("Cellar 5-15 C; Alberta winter outdoors -30 C => insulin freezing hazard")
print("Heat loss through cupboard: no calc (assumption-heavy); rule is 'inside heated house, away from outer wall'")
# water-bath thermal buffer for a cupboard: 10 L of water thermal mass
c=4186; m=10
print("10 L water buffer: energy per K =", c*m/1000, "kJ/K; at 20 W leak to -30 C outside, time to fall 5 K =", round(c*m*5/20/3600,1), "h (ASSUMED 20 W leak)")
print("Diabetic foot check: 2 min/day x 365 =", 2*365/60, "h/yr per person")

print("\n== 11. Dental triage clock and emergency numbers ==")
print("Fever 39 C = ", round(39*9/5+32,1), "F")
print("Draining with 1 cm incision: area approx", math.pi*0.5**2, "cm2 ... no calc needed")
print("Dental kit extractions per year ASSUMED 2 per 100 people/yr ->", 500*0.02, "extractions for 500")
print("Cartridges for 10 extractions x 2 cartridges =", 10*2, "; lidocaine mg =", 10*2*36)
print("Two-visit rule: recheck 48 h for two suspect teeth =", 2*24, "h")

print(f"\nFAILS: {fails}")
