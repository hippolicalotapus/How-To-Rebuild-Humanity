# C03 ch 8 arithmetic. Run: python3 ch08_calc.py
# Every device figure is an ASSUMED example. A real device's label rules.
# 1. Battery bank (same as ch 2/ch 5): 4 x 12 V 100 Ah, 50% depth, 85% inverter
wh = 4*12*100*0.5*0.85
print("bank deliverable AC Wh = %.0f" % wh)
for name, w in (("CPAP-type 40 W",40),("CPAP with heated humidifier 80 W",80),("concentrator 300 W",300),("nebuliser/suction 100 W",100)):
    h = wh/w
    print("%-34s %6.1f h  (%.1f h with 10%% reserve)  = %.1f days" % (name, h, 0.9*h, h/24))
assert abs(wh-2040) < 1e-9
# 2. Batteries needed to carry a 300 W concentrator for 24 h
need = 300*24
print("300 W x 24 h = %d Wh/day; batteries (0.5 x 0.85 x 1200 Wh = %.0f Wh each) needed per day: %.1f" % (need, 0.5*0.85*1200, need/(0.5*0.85*1200)))
for d in (3,7):
    print("  for %d days without recharging: %.0f batteries" % (d, d*need/(0.5*0.85*1200)))
# 3. Oxygen cylinder duration = usable litres / flow (L/min). usable litres ASSUMED
for usable in (200, 400, 680):
    for flow in (1,2,3,5):
        print("cylinder usable %3d L at %d L/min: %5.1f h" % (usable, flow, usable/flow/60))
# half-use deadline for a 2 L/min person with 400 L
print("deadline to start moving (half used): %.1f h" % (400/2/60/2))
# 4. Cold box for insulin: ice melt for heat gain W
Lf = 334000.0
for W in (3,5,10):
    print("cool box gain %2d W melts %.2f kg ice/day" % (W, W*86400/Lf))
# 5. Boiling water for formula: 1 L from 10 C to 100 C
c = 4.186
E_kJ = c*1.0*(100-10)
print("1 L 10->100 C: %.0f kJ = %.3f kWh" % (E_kJ, E_kJ/3600))
for L in (1,2,4):
    print("  %d L/day: %.2f kWh/day; dry wood at ~ 4 kWh/kg useful at 10%% efficiency -> %.2f kg/day" % (L, L*E_kJ/3600, L*E_kJ/3600/(4.0*0.10)))
# 6. Turning a bed-bound person every 2 h
print("turns per 24 h at 2 h: %d; per 8 h night: %d" % (24//2, 8//2))
# 7. Register round arithmetic
def round_hours(n, visit_min, travel_min):
    return n*(visit_min+travel_min)/60.0
for n in (6,12,24):
    h = round_hours(n, 15, 10)
    print("register %2d people, 15 min visit + 10 min travel: %.1f h per round for one runner" % (n,h))
# runners needed so a round of the daily-check list takes <= 3 h
import math
for n in (6,12,24,48):
    print("  %d people, 3 h round: %d runners" % (n, math.ceil(round_hours(n,15,10)/3.0)))
# 8. Daily watching of a ventilator-type person: 2 carers per 12 h shift -> carers needed
print("carer shifts: 24 h / 8 h = %d people per day for one person watched continuously, 2 shifts of 12 h = %d" % (24//8, 24//12))
# 9. Generator-run alternative for a 300 W load: if a 1 kW set runs continuously ~1.0 L/h ASSUMED
for L_h in (0.5,1.0):
    print("generator %.1f L/h continuous: %.0f L/day, %.0f L/week" % (L_h, L_h*24, L_h*24*7))
# 10. Pacemaker/ICD battery life not computed. 28 day insulin: days to use a vial
for units_vial, dose in ((1000,40),(1000,20),(300,30)):
    print("vial/pen %d units at %d units/day: %.1f days" % (units_vial, dose, units_vial/dose))
print("20 ft = %.2f m; 5 ft = %.2f m" % (20*0.3048, 5*0.3048))
print("86 F = %.1f C, 59 F = %.1f C, 36 F = %.1f C, 46 F = %.1f C" % tuple((x-32)*5/9 for x in (86,59,36,46)))
