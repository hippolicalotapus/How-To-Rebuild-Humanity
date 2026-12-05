# C03 ch 2 arithmetic. Run: python3 ch02_calc.py
GAL=3.785411784
print("1 US gal = %.3f L" % GAL)
for n in (2,4,6):
    for d in (3,7,14):
        print("water CDC 1 gal/person/day: %d people %2d days = %6.1f L" % (n,d,n*d*GAL))
for n in (4,):
    for d in (3,7,14):
        print("water Sphere 15 L/person/day: %d people %2d days = %6.1f L" % (n,d,n*d*15))
print("20 ft = %.2f m" % (20*0.3048))
print("10 m downed line distance = %.0f ft" % (10/0.3048))
# ice
Lf=334000.0
for W in (20,40,80):
    print("ice melted %2d W: %.2f kg/day" % (W, W*86400/Lf))
# bank (D1)
wh=4*12*100*0.5*0.85
print("4 x 12V100Ah bank AC Wh = %.0f" % wh)
for W in (50,100,300):
    print("device %3d W on bank: %.1f h" % (W, wh/W))
print("bank less 10 pct reserve, 300 W: %.1f h" % (0.9*wh/300))
# phones
print("phone charges per 510 Wh battery at 15 Wh: %.0f" % (510/15))
# vehicle idling
for L_h in (1.0,2.0):
    for mins in (10,):
        per_day = L_h*(mins/60)*24
        print("idle %.1f L/h, %d min/h: %.1f L/day" % (L_h,mins,per_day))
tank=40; usable=tank*0.75
for per_day in (4.0,8.0):
    print("usable %.0f L at %.0f L/day: %.1f days" % (usable,per_day,usable/per_day))
# Argonne 0.3 gal/h
print("Argonne 0.3 gal/h = %.2f L/h" % (0.3*GAL))
# generator batch (D1 strategy B): 5.167 kWh/day
need=5.167; out=need/0.75; run_h=out/1.0; fuel=out/(8.90*0.20)
print("batch: gen output %.2f kWh, run %.1f h at 1 kW, fuel %.2f L/day; 7 d %.0f L; 3 d %.0f L" % (out,run_h,fuel,7*fuel,3*fuel))
# 2 h rule timeline example: power off 18:00 fridge discard 22:00; freezer full 18:00+48h
print("fridge 4 h from 18:00 -> 22:00; full freezer 48 h -> 18:00 day 3; half 24 h -> 18:00 day 2")
# fridge+freezer contents loss value skip
# stored water in a water heater: typical 150-200 L [UNVERIFIED]; toilet tank 6-10 L [UNVERIFIED]
print("freezer full of ice jugs: 10 jugs x 2 L x 0.9 fill = %.0f L water" % (10*2*0.9))
# household stock: 3 days / 7 / 30 candidate for 4 people at 3.785
