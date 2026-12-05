"""B10 ch 2 arithmetic. Run: python3 ch02_calc.py > ch02_calc.out.txt
Every number printed here is used in ch02-immediate-response.md.
Constants are textbook values entered from memory. Tide model is the cosine model of B10 ch 3."""
import math
g = 9.81
HALF = 12.4206 / 2   # h, low water to high water (derived in B10 ch 3, calc ch03_calc.py)

print("1. How fast does the water's edge advance across a flat? (cosine tide, range R)")
print("   maximum rise rate = pi*R/(2*HALF) m/h; edge speed = rise rate / slope")
for R in (1.0, 2.0, 3.6, 6.0, 10.0, 12.0):
    rate = math.pi*R/(2*HALF)
    line = f"   range {R:>4} m: max rise {rate:.2f} m/h;"
    for inv in (100, 300, 1000, 2000):
        v = rate*inv/1000
        line += f" slope 1:{inv} -> edge {v:.1f} km/h;"
    print(line)
print("   walking on soft wet sand 2.5 km/h (assumed), hard sand 4 km/h (assumed)")
print("   distance covered by the edge in the 2 middle hours (half the range) on a 1:500 flat:")
for R in (1.0, 2.0, 3.6, 6.0):
    d = (R/2)*500
    print(f"   range {R} m: half the range = {R/2:.2f} m of rise = {d:.0f} m of flat in about 2 h")
print("   time to walk back 1.5 km at 2.5 km/h =", round(1.5/2.5*60), "min")

print("2. Time for the first dry hour: when is high water if you land at a known state?")
print("   half-tide cycle LW->HW = %.2f h = %d h %d min" % (HALF, int(HALF), round((HALF%1)*60)))
print("   full cycle HW->HW = %.2f h = %d h %d min" % (2*HALF, int(2*HALF), round((2*HALF%1)*60)))
print("   so two full tides (the 'day' of watching) = %.1f h; one lunar day = %.2f h" % (4*HALF, 24*29.530588/(29.530588-1)))

print("3. First camp height: eye-height method (eye 1.55 m, as ch 1 section 7.1)")
eye = 1.55
for name, n, part in (("debris line to camp site up the slope", 4, 0.20),):
    print(f"   {name}: {n} eye-heights + {part} m = {n*eye+part:.2f} m")
print("   rule of the chapter: camp at least 3 m above the highest ordinary debris (storm debris if seen), and for tsunami ground see below")
print("   3 m is how many eye-heights:", round(3/eye, 2))

print("4. Tsunami speed and times (c = sqrt(g d)), as ch 1")
for d in (4000, 1000, 100, 10):
    c = math.sqrt(g*d)
    print(f"   depth {d:>5} m: {c:6.1f} m/s = {c*3.6:6.0f} km/h")
for dist, d in ((20, 4000), (100, 4000), (500, 4000)):
    t = dist*1000/math.sqrt(g*d)/60
    print(f"   source {dist} km away in {d} m of water: {t:.0f} min (deep water only; the wave slows in shallows)")
print("   walking time to height: 30 m of height up a 1:5 slope = 150 m of path; 1:10 -> 300 m")
for run, speed in ((150, 3.0), (300, 3.0), (1000, 3.0), (1600, 3.0), (1600, 2.0)):
    print(f"   {run} m of path at {speed} km/h = {run/speed/1000*60:.0f} min")
print("   100 ft =", round(100*0.3048, 1), "m ; 1 mile =", round(1609.344/1000, 2), "km ; 3 km =", round(3/1.609344, 2), "miles")
print("   30 m of height with children carried at 1.5 km/h over 1 km:", round(1/1.5*60), "min")

print("5. Water: need and first-week plan (A01 ch 2 table: 2 to 3 L bare minimum, 4 to 6 L hard work or heat)")
for n in (1, 4, 8):
    print(f"   {n} people x 3 L/day = {3*n} L/day; x 5 L/day = {5*n} L/day; first 7 days at 3 L = {3*n*7} L")
print("   rain from a tarp: litres = mm x m2 x runoff (0.8 assumed)")
for mm, a in ((5, 6), (10, 6), (10, 12), (25, 12)):
    print(f"   {mm} mm on {a} m2 tarp: {mm*a*0.8:.0f} L")
print("   tarp area needed for 4 people x 3 L = 12 L in a 10 mm shower:", round(12/(10*0.8), 2), "m2")
print("   dew (guess, marked unverified in chapter): none computed")
print("   blending: seawater fraction f = (T - Cf)/(Csea - Cf), Csea 35000 mg/L, Cf 100")
for T in (600, 1000, 1200):
    print(f"   target {T} mg/L: {(T-100)/(35000-100)*100:.2f} % sea water; in a 10 L bucket {10*(T-100)/(35000-100)*1000:.0f} mL")
print("   taste: chloride 250 mg/L / 19350 mg/L =", round(250/19350*100, 2), "% sea water")

print("6. Solar still (D2 7.5): 2 L/m2/day planning; fuel still 0.36 to 0.60 kg wood per L")
for n, L in ((4, 3), (4, 5)):
    need = n*L
    print(f"   {n} people x {L} L = {need} L/day: sun still area at 2 L/m2/day = {need/2:.0f} m2; fuel still wood {need*0.36:.1f} to {need*0.60:.1f} kg/day")
print("   one 1 m2 tray still gives ~2 L/day: that is the water of", round(2/3, 2), "person at 3 L")
heat = 4.18*75 + 2257
print(f"   heat to boil off 1 L from 25 C: {heat:.0f} kJ = {heat/1000:.2f} MJ")

print("7. Carrying and the boat: hauling a boat up a beach")
for m, mu, slope_deg in ((200, 0.4, 0), (200, 0.4, 5), (400, 0.4, 5)):
    F = m*g*(mu*math.cos(math.radians(slope_deg)) + math.sin(math.radians(slope_deg)))
    print(f"   boat {m} kg on sand (mu {mu} assumed), slope {slope_deg} deg: pull {F:.0f} N = {F/g:.0f} kgf")
print("   with 3:1 tackle: ideal pull on the fall = F/3 (friction ignored)")
