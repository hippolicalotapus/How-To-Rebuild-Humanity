"""B06 Ch1 calculations: Stull (2011) wet-bulb, dew point (Magnus), humidex-free heat budget.
Run: python3 review/calc/B06_wetbulb_calc.py"""
import math
def tw(T, RH):
    return (T*math.atan(0.151977*(RH+8.313659)**0.5) + math.atan(T+RH)
            - math.atan(RH-1.676331) + 0.00391838*RH**1.5*math.atan(0.023101*RH) - 4.686035)
def es(T): return 6.1094*math.exp(17.625*T/(243.04+T))
def td(T,RH):
    g=math.log(RH/100)+17.625*T/(243.04+T); return 243.04*g/(17.625-g)
# check: paper's own example T=20, RH=50 -> 13.7 C
print("Stull check T20 RH50:", round(tw(20,50),2), "(paper: 13.7)")
print("\nTable 1 Tw (C) rows T, cols RH 50,60,70,80,90,95")
RHs=[50,60,70,80,90,95]
for T in [24,26,28,30,32,34,36,38,40]:
    print(T, [round(tw(T,r),1) for r in RHs])
print("\nTable 2 Dew point (C)")
for T in [24,26,28,30,32,34,36]:
    print(T, [round(td(T,r),1) for r in [70,80,90,95]])
# Worked ex: typical lowland rainforest day 31C 80% -> Tw
print("\nEx A 31C/80%: Tw", round(tw(31,80),1), "Td", round(td(31,80),1))
print("Ex B 33C/70%: Tw", round(tw(33,70),1))
print("Ex C night 23C/97%: Tw", round(tw(23,97),1))
# Largest RH at which Tw reaches 30.55 for T
print("\nRH needed for Tw=30.55 (PSU mean critical, young healthy, modest activity):")
for T in [32,34,36,38,40]:
    lo,hi=5,99
    for _ in range(60):
        m=(lo+hi)/2
        if tw(T,m)<30.55: lo=m
        else: hi=m
    print(T, round(lo,0))
# Sweat water budget: evaporating 1 L sweat removes ~2.43 MJ at 30C (L=2.43e6 J/kg planning value)
L=2.43e6
for W in [100,200,300,400]:
    print("heat to shed",W,"W -> evaporation needed g/h", round(W*3600/L*1000))
# drinking: 0.8 L/h sweat * 8 h
print("sweat 0.8 L/h x 8 h =", 0.8*8,"L")
# salt: sweat Na ~ 1 g/L (planning, range 0.5-2?) UNVERIFIED
print("salt 6.4 L x 1 g/L Na ->", 6.4*1.0,"g Na =", round(6.4*1.0*2.54,1),"g NaCl")
# ORS-style home mix: 1 L water + 6 level tsp sugar + 0.5 tsp salt; tsp 5 mL; sugar ~4.2 g/tsp, salt 6 g/tsp
print("6 tsp sugar", 6*4.2,"g; 0.5 tsp salt", 0.5*6,"g")
# humidity: AH at 30C 80% g/m3
e=0.8*es(30); print("AH 30C 80%:", round(216.7*e/(30+273.15),1),"g/m3")
