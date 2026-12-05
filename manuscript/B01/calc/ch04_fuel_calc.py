"""B01 ch 4 fuel, lamp and snow-house arithmetic. All inputs are planning
assumptions (UNVERIFIED) unless noted. Run: python3 ch04_fuel_calc.py"""
MJ_PER_KG = {"seal/animal fat": 37.0, "air-dry driftwood": 14.3, "air-dry peat": 14.0,
             "dried dung": 13.0, "coal (salvage)": 25.0}
def lamp_watts(g_per_h, mj=37.0):
    return g_per_h/1000*mj*1e6/3600
print("Lamp output, fat 37 MJ/kg")
for g in (20, 50, 100, 150):
    print(f"  {g:4d} g/h -> {lamp_watts(g):6.0f} W; per 24 h {g*24/1000:.2f} kg")
# house heating: energy = UA * HDD * 86400
def season_gj(ua, hdd): return ua*hdd*86400/1e9
print("Season heat delivered to house (GJ), UA in W/K, HDD in K.day")
for hdd in (6000, 8000, 10000):
    print(" HDD", hdd, [f"UA{ua}:{season_gj(ua,hdd):.1f}" for ua in (15, 25, 40, 60)])
# fuel mass per household for UA 25, HDD 8000, efficiency eta, minus gains
def fuel_kg(ua, hdd, eta, mj, gains_w=0.0, days=240):
    gj = season_gj(ua, hdd) - gains_w*days*86400/1e9
    return gj*1000/(mj*eta)
print("Fuel kg per season, UA 25, HDD 8000, gains 5 people x 90 W x 50% usable over 240 d")
gains = 5*90*0.5
for name, mj in MJ_PER_KG.items():
    for eta in (0.3, 0.5, 0.7):
        print(f"  {name:18s} eta {eta}: {fuel_kg(25,8000,eta,mj,gains):7.0f} kg")
# per person-day other uses
def water_mj(l, t_snow=-20, t_out=40): return l*(2.09*-t_snow + 334 + 4.186*t_out)/1000
print("Water MJ per litre (snow -20 to 40C):", round(water_mj(1),3))
cook = 3.0  # MJ/person/day cooking heat at point of use, ASSUMED
for l in (3, 5, 8):
    tot = water_mj(l)+cook
    print(f"  {l} L/day: water {water_mj(l):.2f} MJ + cooking {cook} = {tot:.2f} MJ/person/day; at eta .35 fat {tot/0.35/37*1000:.0f} g, wood {tot/0.35/14.3:.2f} kg")
# light: 3 lamps small flame 25 g/h, 14 h/day for 150 dark days
print("Light fat per household: 3 lamps*25 g/h*14 h*150 d =", 3*25*14*150/1000, "kg")
# Body heat in snow house, 4 people, sleeping 70 W / awake 100 W assumed
print("4 people awake 100 W:", 400, "W; sleeping 70 W:", 280)
# Half sphere air volume radius r
import math
for r in (1.2, 1.5, 2.0):
    print(f"dome r={r}: floor {math.pi*r*r:.1f} m2, volume {2/3*math.pi*r**3:.1f} m3, shell area {2*math.pi*r*r:.1f} m2")
# heat loss through snow wall: k snow 0.1-0.3 W/mK, thickness 0.4 m
for k in (0.1, 0.2, 0.3):
    r2=1.5; t=0.4; area=2*math.pi*r2*r2
    ua = k/t*area
    print(f"snow k {k}: shell UA {ua:.1f} W/K ; dT inside-out 25K -> {ua*25:.0f} W")
