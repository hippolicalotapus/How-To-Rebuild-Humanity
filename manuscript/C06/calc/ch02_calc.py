"""C06 ch02 arithmetic. Run: python3 ch02_calc.py. All speeds are planning assumptions."""
import math
C = 0.34  # km/s sound speed, assumed (from development/C06 ch1)
print("T1 delay = km / 0.34 km/s")
for km in (2, 5, 10, 20, 40, 80, 160, 320, 500):
    s = km / C
    print(f"  {km:4d} km -> {s:7.0f} s = {s/60:5.1f} min   (s per km = {1/C:.2f})")
print("T2 count to distance: seconds / 2.94")
for s in (10, 30, 60, 120, 300, 600):
    print(f"  {s:4d} s -> {s*C:6.1f} km")
print("T3 evacuation: T_need = t0 + R/s ; R = zone + U ; margin = (Tav-Tneed)/Tav")
def ev(zone, U, Tav, t0, s):
    R = zone + U
    Tn = t0 + R / s
    return R, Tn, (Tav - Tn) / Tav * 100
for name, s in (("walk group 3", 3), ("walk adult 5", 5), ("cart 10", 10)):
    R, Tn, m = ev(20, 10, 12, 1.5, s)
    print(f"  zone20 U10 Tav12 t0 1.5 {name}: R={R} Tneed={Tn:.2f} h margin={m:.0f}%")
print("T4 hour budget: group of 6 incl. 2 children, t0 target 20 min -> distance in first hour")
for s in (3, 5):
    print(f"  speed {s} km/h: after 20 min prep, 40 min moving = {s*40/60:.1f} km")
print("T5 tsunami: deep-water speed sqrt(g d)")
g = 9.81
for d in (4000, 1000, 100, 10):
    v = math.sqrt(g * d)
    print(f"  depth {d:5d} m -> {v:6.1f} m/s = {v*3.6:6.0f} km/h")
print("T5b ready.gov coastal speed 20-30 mph in km/h:", [round(x*1.609,0) for x in (20,30)])
print("T6 unit conversions: 100 ft =", round(100*0.3048,1), "m ; 1 mile =", round(1.609,2), "km")
print("T7 time for tsunami to cover 100 km of open sea at 700 km/h:", round(100/700*60,1), "min; at 40 km/h near shore 5 km:", round(5/40*60,1), "min")
print("T8 walking to 1.6 km inland at 3 km/h (min):", round(1.6/3*60,0), "; climbing 30 m at 1:10 slope = horizontal", 300, "m =", round(0.3/3*60,0), "min at 3 km/h")
print("T9 water: 4 L pp/day x 6 people x 14 days =", 4*6*14, "L")
