"""A01 ch 2 (water supply): arithmetic behind the chapter's tables and worked examples.
Run: python3 manuscript/A01/calc/ch02_water_supply_checks.py   (exit 1 if any check fails)
This script checks arithmetic only. The inputs (animal needs, roof efficiency, rain depth, wood energy,
stove efficiency, pull on a crank, walking speed) are planning assumptions, marked [UNVERIFIED] in the chapter."""
import math, sys
fails = 0
def chk(name, got, want, tol):
    global fails
    ok = abs(got - want) <= tol
    print(("PASS " if ok else "FAIL ") + f"{name}: got {got:.5g}, chapter prints {want:.5g} (tol {tol})")
    fails += (not ok)

# section 5: quantity
chk("family of 4 at 20 L, day", 4*20, 80, 0)
chk("week", 4*20*7, 560, 0); chk("two weeks", 4*20*14, 1120, 0)
chk("pails 2 wk", 1120/20, 56, 0); chk("200 L barrels 2 wk", 1120/200, 5.6, 0.01)
for p, l in ((2, 24), (4, 48), (6, 72), (8, 96)): chk(f"kit allowance {p} people 3 d", p*4*3, l, 0)
chk("kit 7 d, 4 people", 4*4*7, 112, 0); chk("kit 14 d", 4*4*14, 224, 0)
farm = 4*20 + 2*60 + 10*0.3 + 1*40
chk("farm per day", farm, 243, 0); chk("farm per year", farm*365, 88700, 100)
rain_lo, rain_hi = 100*250*0.8, 100*375*0.8
chk("roof 100 m2, 250 mm rain", rain_lo, 20000, 0); chk("roof 375 mm", rain_hi, 30000, 0)
chk("roof 320 mm", 100*320*0.8, 25600, 0)
chk("rain share of farm low %", 100*rain_lo/(farm*365), 23, 1); chk("high %", 100*rain_hi/(farm*365), 34, 1)
chk("people only per year", 80*365, 29200, 0)
chk("pump hours 250 people x 20 L at 15 L/min", 250*20/15/60, 5.6, 0.05)
chk("pump hours 500 people x 15 L", 500*15/15/60, 8.3, 0.05)
# stock example (from development/core A01 file)
chk("uncommitted stock", 60-10-5, 45, 0); chk("days at 16 L", 45/16, 2.8, 0.02)
s = 45 + 12 - 16; chk("after day 1", s, 41, 0); chk("day 2", s-16, 25, 0); chk("day 3", s-32, 9, 0)
# section 9: snow (same constants as ch 1 section 10.6)
e_boil = 2.1*20 + 334 + 4.19*100     # kJ per kg, snow at -20 C to boiling
chk("kJ per kg snow -20 C to boil", e_boil, 795, 2)
wood = lambda eff: e_boil/(15000*eff)
chk("wood/L open fire 10 %", wood(.10), 0.53, 0.005); chk("15 %", wood(.15), 0.35, 0.005); chk("30 %", wood(.30), 0.18, 0.005)
chk("15 L/day stove", 15*0.18, 2.7, 0.05); chk("15 L/day open", 15*0.53, 8.0, 0.1)
chk("80 L/day stove", 80*0.18, 14.4, 0.1); chk("snow volume for 15 L at 10:1", 15*10, 150, 0)
# section 11: rain
chk("storm 10 mm", 100*10*.8, 800, 0); chk("storm 20 mm", 100*20*.8, 1600, 0); chk("storm 25 mm", 100*25*.8, 2000, 0)
chk("3 dry weeks, 4 people", 80*21, 1680, 0)
pipe = math.pi*0.05**2*1000
chk("100 mm pipe L per m", pipe, 7.85, 0.01)
chk("first flush 20 m2 low m of pipe", 20/pipe, 2.5, 0.06); chk("high", 40/pipe, 5.1, 0.06)
# section 12: hauling
trips = math.ceil(80/30); chk("trips for 80 L at 30 L", trips, 3, 0)
chk("km walked", trips*2*0.5, 3.0, 0); chk("hours at 3 km/h", trips*2*0.5/3, 1.0, 0.01)
chk("sled 4 x 20 L mass kg", 80, 80, 0)
# section 13: freezing
chk("ice expansion %", (1/0.917-1)*100, 9, 0.2)
# section 14: wells
chk("bailer 50 mm x 1.5 m L", math.pi*0.025**2*1.5*1000, 2.9, 0.05)
chk("bailer 100 mm x 1.5 m L", math.pi*0.05**2*1.5*1000, 11.8, 0.05)
cas = math.pi*0.075**2*1000; chk("15 cm casing L per m", cas, 17.7, 0.05)
chk("yield: 4 m rise in 30 min, L/h", 4*cas/0.5, 141, 1); chk("half of it per day (10 h drawing)", 141/2*10, 705, 5)
dug = 785*1.2*1.2; chk("1.2 m well L per m", dug, 1130, 1); chk("dug well 0.10 m/h", 0.10*dug, 113, 1)
chk("trips of a 3 L bailer for 80 L", 80/2.9, 28, 0.5)
apex = math.sqrt(4**2 - (2.5/math.sqrt(3))**2); chk("tripod apex m", apex, 3.7, 0.04)
chk("crank ratio", 40/7.5, 5.3, 0.04); chk("with 4-part tackle", 40/7.5*4, 21, 0.4)
chk("lift low kgf", 20*10, 200, 0); chk("lift high kgf", 20*12, 240, 0)
chk("suction lift theoretical at 93 kPa, m", 93000/(1000*9.81), 9.5, 0.03)
# section 17: well shock
chk("well 1.0 m x 3 m L", 785*1*1*3, 2355, 1); chk("well 1.2 m x 2 m L", 785*1.44*2, 2261, 1)
chk("dose 5 % L", 2261/1000, 2.26, 0.01); chk("plus 10 %", 2261/1000*1.1, 2.5, 0.02)
chk("dose 8.25 % plus 10 %", 2261/1000*5/8.25*1.1, 1.5, 0.01)
chk("drilled 40 m water L", 40*cas, 707, 1); chk("its dose L", 40*cas/1000, 0.71, 0.005)
chk("mg/L from 1 L of 5 % (50 g/L) in 1000 L", 50000/1000, 50, 0)
# section 20: worked example
need = 5*20 + 6*0.3 + 1*60; chk("example household L/day", need, 161.8, 0.05)
chk("example winter L/day at 7 L + animals", 5*7 + 6*0.3 + 60, 96.8, 0.05)
chk("barrels for 7 days winter", 96.8*7/200, 3.4, 0.02)
chk("bailer trips/day at 11.8 L", 96.8/11.8, 8.2, 0.05)
chk("example pulls: well yield 113 L/h x 10 h", 113*10, 1130, 0)
print("\nFAILURES:", fails); sys.exit(1 if fails else 0)
