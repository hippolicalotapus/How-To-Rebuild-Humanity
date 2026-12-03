"""C03 Ch1 grid-loss autonomy calculations. All inputs ASSUMED unless noted in chapter.
Prints markdown tables; assertions re-derive key numbers by hand-computable routes."""
import math
# ---- 1. Load inventory (name, watts, hours/day, tier) ; Wh/day = W*h
loads = [
 ("Medical oxygen concentrator (example only; use device label)", 300, 24, 0),
 ("LED lamps, 3 x 5 W, 5 h", 15, 5, 1),
 ("Radio, 3 W, 4 h", 3, 4, 1),
 ("Phone/radio charging (30 Wh/day total)", 30, 1, 1),
 ("Well pump 750 W run, 1 h/day (surge not counted)", 750, 1, 2),
 ("Refrigerator, label ~1.0 kWh/day", 1000, 1, 3),
 ("Chest freezer, label ~0.8 kWh/day", 800, 1, 3),
 ("Furnace/stove blower 250 W, 10 h", 250, 10, 4),
]
print("TABLE_LOADS")
print("| Tier | Load (assumed) | Watts | h/day | Wh/day |\n|---|---|---|---|---|")
cum = {}; run = 0
for n,w,h,t in loads:
    wh = w*h; run += wh
    print(f"| {t} | {n} | {w} | {h} | {wh:,} |")
for t in range(5):
    cum[t] = sum(w*h for n,w,h,tt in loads if tt<=t)
print("\nTABLE_CUM")
print("| Served through tier | Cumulative Wh/day | kWh/day |\n|---|---|---|")
for t in range(5): print(f"| {t} | {cum[t]:,} | {cum[t]/1000:.2f} |")
assert cum[4]==7200+75+12+30+750+1000+800+2500==12367
assert cum[1]==7200+15*5+12+30 and cum[4]==sum(w*h for _,w,h,_ in loads)

# ---- 2. Battery bank
V,Ah=12,100; nominal=V*Ah  # 1200 Wh
print("\nTABLE_BANK")
print("| Batteries (12 V 100 Ah) | Nominal Wh | Usable DC Wh @50% DoD | Deliverable AC Wh (x0.85) |\n|---|---|---|---|")
for n in (1,2,4,8):
    nom=n*nominal; use=nom*0.5; ac=use*0.85
    print(f"| {n} | {nom:,} | {use:,.0f} | {ac:,.0f} |")
assert 4*1200*0.5*0.85==2040
print("\nTABLE_AUTONOMY (hours, AC loads, bank of 4 = 2040 Wh; daily need excluding tier 0 oxygen)")
need_no0 = {t:cum[t]-7200 for t in range(1,5)}
print("| Tiers served | Wh/day (excl. tier 0) | Days on 4 batteries | Days on 8 batteries |\n|---|---|---|---|")
for t in range(1,5):
    d4=2040/need_no0[t]; d8=4080/need_no0[t]
    print(f"| 1..{t} | {need_no0[t]:,} | {d4:.2f} | {d8:.2f} |")
print("\nTABLE_DOD (days of tier 1 only, 4 batteries, effect of DoD)")
print("| DoD | Usable AC Wh | Days (tier 1 = %d Wh/day) |\n|---|---|---|"%need_no0[1])
for dod in (0.3,0.5,0.8):
    ac=4*1200*dod*0.85; print(f"| {int(dod*100)}% | {ac:,.0f} | {ac/need_no0[1]:.1f} |")
# oxygen note: 24h oxygen load 7200 Wh vs bank
print("\nOXY: 4 batteries run a 300 W load for %.1f h" % (2040/300))
assert abs(2040/300-6.8)<1e-9

# ---- 3. Generator fuel
kwh_per_L_gas = 33.7/3.78541   # 33.7 kWh/US gal (DOE gge convention; second-hand)
print(f"\nGAS kWh/L = {kwh_per_L_gas:.2f}")
assert abs(kwh_per_L_gas-8.903)<0.01
print("TABLE_ETA")
print("| Load fraction | Assumed electrical efficiency | L fuel per kWh delivered |\n|---|---|---|")
etas=[("<25%",0.08),("25-50%",0.15),(">=50%",0.20)]
for lf,e in etas: print(f"| {lf} | {e*100:.0f}% | {1/(kwh_per_L_gas*e):.2f} |")
print("\nTABLE_FUEL (daily need = tier 1-4 excluding oxygen; 5,000 Wh? computed)")
E=need_no0[4]/1000
print(f"Daily energy E={E:.3f} kWh")
# Strategy A continuous, avg load = E/24 kW on 1.5 kW set
avg=E/24; lfA=avg/1.5
etaA=0.08 if lfA<0.25 else (0.15 if lfA<0.5 else 0.20)
fuelA=24*0+E/(kwh_per_L_gas*etaA)
# Strategy B batch: run set at >=50% load, charging battery with 0.75 round trip for the share via battery
# simplest: all energy via battery: gen output = E/0.75 at eta 0.20
fuelB=(E/0.75)/(kwh_per_L_gas*0.20)
hoursB=(E/0.75)/1.0   # run at 1.0 kW (67% of 1.5 kW)
print(f"A continuous: avg load {avg*1000:.0f} W = {lfA*100:.0f}% of 1.5 kW -> eta {etaA} -> {fuelA:.1f} L/day")
print(f"B batch via battery: gen output {E/0.75:.2f} kWh at 1.0 kW -> {hoursB:.1f} h run, eta 0.20 -> {fuelB:.1f} L/day")
for days in (3,7,30): print(f"  {days} d: A {fuelA*days:.0f} L, B {fuelB*days:.0f} L")
print("TABLE_FUELDAYS")
print("| Days | Continuous (A) L | Batch (B) L |\n|---|---|---|")
for days in (3,7,30): print(f"| {days} | {fuelA*days:.0f} | {fuelB*days:.0f} |")

# ---- 4. Ice for holding a fridge cold
Lf=334  # kJ/kg latent heat of fusion of ice (standard value)
leak_W=40 # ASSUMED heat gain through closed fridge walls at 21C ambient
day_kJ=leak_W*86400/1000
ice=day_kJ/Lf
print(f"\nICE: heat gain {leak_W} W = {day_kJ:.0f} kJ/day -> {ice:.1f} kg ice melted/day (latent only)")
assert abs(ice-10.35)<0.01
for leak in (20,40,80): print(f"  leak {leak} W -> {leak*86.4/334:.1f} kg/day")
print("1 kg ice = %.4f kWh thermal"%(334/3600))

# ---- 5. Human power
for W,h,eff in ((75,1,0.6),(100,1,0.6),(75,1,0.4)):
    print(f"HUMAN {W} W x {h} h x chain eff {eff} = {W*h*eff:.0f} Wh electrical; phones(15 Wh each)={W*h*eff/15:.1f}")
# ---- 6. Wiring: voltage drop 12 V DC, copper rho 1.72e-8
rho=1.72e-8
print("\nTABLE_DROP (copper, 12 V, round trip length 2L, load current I)")
print("| Wire mm2 | L (one way m) | I (A) | Drop V | % of 12 V |\n|---|---|---|---|---|")
for A,L,I in ((2.5,5,10),(2.5,10,10),(4,10,10),(6,10,20)):
    R=rho*2*L/(A*1e-6); dv=R*I
    print(f"| {A} | {L} | {I} | {dv:.2f} | {dv/12*100:.1f} |")
# hand check: R=1.72e-8*10/2.5e-6=0.0688 ohm; x10 A = 0.688 V (first draft assertion 0.4128 was wrong)
assert abs(0.0688*10-0.688)<1e-9 and abs(1.72e-8*2*5/(2.5e-6)*10-0.688)<1e-3
