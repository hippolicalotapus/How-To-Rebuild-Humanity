# C02 ch07 arithmetic. Run: python3 ch07_calc.py   (2026-12-05, task T3)
# All inputs are planning assumptions (marked [UNVERIFIED] in the chapter).
import math
print("1. Threshold share of contacts to remove, 1 - 1/R")
for R in (1.5,2,2.5,3):
    print(f"  R={R}: {1-1/R:.1%}")
print("2. Two barriers together: R_eff = R*(1-a)*(1-b); a = share removed by isolating the sick, b = by quarantining contacts")
for R in (2.0,2.5,3.0):
    for a,b in ((0.3,0.0),(0.5,0.0),(0.5,0.3),(0.6,0.5),(0.7,0.5)):
        Re=R*(1-a)*(1-b)
        print(f"  R={R} a={a} b={b}: R_eff={Re:.2f} {'below 1' if Re<1 else 'NOT below 1'}")
print("3. Isolation on day d of a 4-day infectious period (equal infectiousness per day): share of onward spread prevented")
for d in (0,1,2,3,4):
    print(f"  isolated at start of day {d}: {(4-d)/4:.0%}")
print("4. Household quarantine, 6 people, 14 days")
p,d,w=6,14,5
print(f"  water at {w} L/person/day: {p*d*w} L = {p*d*w/20:.0f} buckets of 20 L")
print(f"  dry food at 0.5 kg/person/day: {p*d*0.5:.0f} kg")
print("5. Holding place for arrivals")
for per_week in (1,3,5):
    print(f"  {per_week} arrivals/week x 14 d: {per_week*2} people at once; floor at 4 m2 each: {per_week*2*4} m2")
print("6. Sick ward of 12 beds")
bed_w,bed_l,gap_side,gap_end=0.9,2.0,1.0,1.0
per=(bed_w+gap_side)*(bed_l+gap_end)
print(f"  floor per bed {per:.1f} m2; 12 beds {12*per:.0f} m2; plus 20 m2 entry/exit/stores: {12*per+20:.0f} m2")
print("7. Carers exposed: 12 patients in 12 houses vs one ward (ch 8: 30 nurse-hours a day, 6 hands-on h per carer-day, 5 days in 7)")
need=30/6; roster=math.ceil(need*7/5)
print(f"  carers on duty {need:.0f}; roster {roster}; houses: at least 12 carers exposed, one per house")
print("8. Carers lost: 10 carers, community attack rate 89.3%, protection effect e (assumed)")
for e in (0,0.5,0.8):
    ar=0.893*(1-e); print(f"  e={e}: expected ill {10*ar:.1f} of 10; chance none ill {(1-ar)**10:.4f}")
print("9. Gowns and laundry")
carer_shifts=4*2+1  # 4 shifts, 2 carers each + 1 night on call
sets=carer_shifts*2
print(f"  gown uses/day {carer_shifts}; sets in rotation (2 per use) {sets}")
print(f"  soak tub 20 L at 0.05% from 5% bleach: {0.05/5*1000:.0f} mL per litre = {0.05/5*1000*20:.0f} mL for 20 L")
print(f"  from 3.5% bleach: {0.05/3.5*1000:.1f} mL per litre = {0.05/3.5*1000*20:.0f} mL for 20 L")
print("10. Chance a quarantined group of k contacts has at least one case, attack 0.2 each (assumed)")
for k in (1,3,6):
    print(f"  k={k}: {1-0.8**k:.1%}")
