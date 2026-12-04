"""B10 ch 1 arithmetic. Run: python3 ch01_calc.py > ch01_calc.out.txt
Every number printed here is used in ch01-what-changes-from-the-core.md.
Constants are textbook values entered from memory (not looked up in this run)."""
import math
R = 6371000.0   # mean Earth radius, m (from memory)
g = 9.81        # m/s2 (from memory)

print("1. Distance to the sea horizon, geometric: d = sqrt(2 R h)")
k = math.sqrt(2*R)/1000
print(f"   factor = {k:.3f} km per sqrt(metre)")
for h in (0.5, 1.6, 3, 5, 10, 20, 30, 50, 100, 200):
    print(f"   eye {h:>5} m -> {k*math.sqrt(h):6.1f} km")
print("   object of height H just visible from eye height h: d = factor*(sqrt(h)+sqrt(H))")
for h, H in ((1.6, 10), (1.6, 50), (1.6, 200), (10, 50), (10, 200), (30, 200)):
    print(f"   eye {h} m, top {H} m -> {k*(math.sqrt(h)+math.sqrt(H)):6.1f} km")

print("2. Eye-height levelling against the sea horizon: dip of the horizon")
for h in (1.4, 1.5, 1.6, 1.7):
    dip = math.sqrt(2*h/R)
    print(f"   eye {h} m: dip {dip*1000:.3f} mrad = {math.degrees(dip)*60:.2f} arcmin; "
          + "; ".join(f"low by {dip*D*1000:.0f} mm at {D} m" for D in (10, 20, 50)))

print("3. Worked levelling example: eye height 1.55 m")
eye = 1.55
steps = [("low-water edge to fresh weed line", 2, 0.60),
         ("fresh weed line to old dry wrack", 0, 0.90),
         ("old wrack to storm debris and log line", 1, 0.35)]
total = 0
for name, whole, part in steps:
    v = whole*eye + part
    total += v
    print(f"   {name}: {whole} eye-heights + {part:.2f} m = {v:.2f} m; running total {total:.2f} m")
camp = total + 3.0
print(f"   first-night line at least 3 m above storm debris: {camp:.2f} m above the low-water edge seen")

print("4. Daily lag of high water from two log entries")
t0 = 14*60+10; t3 = 16*60+38; days = 3
print(f"   14:10 day 0 and 16:38 day 3: {(t3-t0)} min in {days} days = {(t3-t0)/days:.1f} min per day")
S = 29.5306
L = 24*S/(S-1)
print(f"   expected from the Moon: lunar day {L:.3f} h, lag {(L-24)*60:.1f} min per day, high waters {L/2*60:.1f} min apart = {int(L/2)} h {((L/2)%1)*60:.1f} min")

print("5. Worked log example: range and mid level")
hw = [3.9, 4.1, 4.3, 4.4]; lw = [0.9, 0.7, 0.5, 0.5]
for a, b in zip(hw, lw):
    print(f"   HW {a} LW {b} range {a-b:.1f} mid {(a+b)/2:.2f}")

print("6. Swell: deep-water wave length, speed and travel per day")
for T in (4, 6, 8, 10, 12, 14, 16, 20):
    Lw = g*T*T/(2*math.pi); c = g*T/(2*math.pi); cg = c/2
    print(f"   period {T:>2} s: length {Lw:5.0f} m, crest speed {c:5.1f} m/s ({c*3.6:4.0f} km/h), "
          f"energy speed {cg*3.6:4.0f} km/h = {cg*86.4:5.0f} km per day")
print("   counting example: 11 crests in 2 min 10 s -> period", 130/10, "s")

print("7. Tsunami and shallow-water wave speed c = sqrt(g d)")
for d in (4000, 1000, 100, 10):
    c = math.sqrt(g*d)
    print(f"   depth {d:>4} m: {c:5.1f} m/s = {c*3.6:4.0f} km/h")
for D in (20, 100, 500, 2000):
    print(f"   source {D} km away in 4000 m water: {D/(math.sqrt(g*4000)*3.6)*60:5.0f} min")

print("8. Fresh-water lens (D2, USGS 1:40): z = 40 h")
for h in (0.1, 0.2, 0.4, 1.0):
    print(f"   water table {h} m above mean sea level -> up to {40*h:.0f} m of fresh water below sea level")

print("9. Pressure and sea level (D1): 1 hPa =", f"{100/(1025*g)*100:.2f} cm")
for p in (1000, 980, 960):
    print(f"   {p} hPa: +{(1013.25-p)*100/(1025*g):.2f} m")

print("10. Beach walking window, simple rule: pass a headland only in the 2 h before low water")
print("    (planning rule stated in the text, no arithmetic)")
print("11. Sea water needed to make water taste salty (D2): 250 mg/L chloride / 19350 =", f"{250/19350*100:.2f} %")
print(f"    in a 10 L bucket: {10*250/19350*1000:.0f} mL")
