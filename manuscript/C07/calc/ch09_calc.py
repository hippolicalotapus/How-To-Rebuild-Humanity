"""C07 ch 9: fuel arithmetic. Standard library only.
ASSUMED, not sourced: base 18 C; Edmonton-like normal HDD 5,680 (from C07 ch 3 / development draft, secondary source);
air-dry wood 15 MJ/kg; stove-and-chimney efficiency 0.5; 100 W per sleeping adult; house loss rates are invented examples.
Every household below is invented to show the method."""
import math
HDD0 = 5680
print("== 1. fuel multiplier m = 1 + 365 dT / HDD0 (every day below base)")
for dT in (0.5, 1, 2, 3, 4, 6):
    print("dT %.1f C: +%d HDD, multiplier %.3f" % (dT, 365*dT, 1+365*dT/HDD0))
print("== 2. worked example: household that used 6.0 t air-dry wood in a normal year")
for dT in (1, 2, 3, 4):
    m = 1+365*dT/HDD0
    print("dT %d: need %.2f t; extra %.2f t; if 2 t/yr cutting capacity, extra felling days at 0.5 t/day: %.1f" % (dT, 6*m, 6*(m-1), 6*(m-1)/0.5))
print("== 3. mild-place multiplier (first degree adds 333 HDD, base 2877 from C07 ch 3 example)")
for dT, h in ((1, 3210), (2, 3575), (3, 3940)):
    print("dT %d: HDD %d, multiplier %.3f" % (dT, h, h/2877))
print("== 4. energy from heat-loss rate: E = UA * HDD * 86400 s")
for UA in (100, 150, 250):
    E = UA*HDD0*86400
    kg = E/(15e6*0.5)
    print("UA %d W/K: %.1f GJ/yr, %.1f t wood/yr (15 MJ/kg, eff 0.5)" % (UA, E/1e9, kg/1000))
print("== 5. what shrinking the heated space does (UA proportional to heated envelope; invented)")
UA = 250
for label, f in (("whole house", 1.0), ("2 of 5 rooms", 0.45), ("1 room", 0.25)):
    print("%s: UA %.0f W/K, %.1f t/yr" % (label, UA*f, UA*f*HDD0*86400/(15e6*0.5)/1000))
print("== 6. draught-stopping and insulation: halve UA by loss share fixed (invented shares)")
for lab, cut in (("draughts 25% of loss, stop 60% of it", .25*.6), ("add insulation: walls+roof 50% of loss, cut by 40%", .5*.4), ("both", .25*.6+.5*.4)):
    print("%s: loss falls %.0f%%" % (lab, cut*100))
print("== 7. people as heaters: 100 W each; 6 people in one room 24 h = %.1f MJ = %.2f kg wood-equivalent" % (6*100*86400/1e6, 6*100*86400/(15e6*0.5)))
print("== 8. cutting calendar: wood must dry; cut this year for burn next winter. Stock needed at autumn for a 7-month winter (210 d) at even rate:")
for t in (6.0, 6.77, 7.5):
    print("annual %.2f t -> per week %.0f kg" % (t, t*1000/52))
print("== 9. stack volume: 1 t air-dry ~ ? m3 solid ; assume 0.55 t/m3 solid, 0.35 stacked-to-solid factor -> stacked m3 per t = %.1f" % (1/(0.55*0.65)))
