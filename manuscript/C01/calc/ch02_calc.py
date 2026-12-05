"""C01 ch 2 arithmetic. Run: python3 manuscript/C01/calc/ch02_calc.py
Checks only the sums printed in the chapter. Exponent 1.2 is the planning
value carried from the draft (secondary sources only, UNVERIFIED)."""
N = 1.2
def rel(t): return t**-N
def cum(t1, t2): return (1/(N-1))*(t1**-(N-1) - t2**-(N-1))   # R1-hours, outside
print("Relative dose rate vs one-hour rate")
for t in (0.25,1,2,6,12,24,48,72,168,336,720):
    print(f"  t={t:7.2f} h  {rel(t):.5f}  = 1/{1/rel(t):.0f}")
print("Cost of a 10-minute trip outside, as fraction of one-hour rate (R1-hours) and as 'minutes at 1-hour rate'")
for t in (6,12,24,48,72,168,336):
    c = rel(t)/6
    print(f"  at {t:4d} h: {c:.5f} R1-h  = {c*60:.3f} min at the 1-h rate; ratio to same trip at 24 h {rel(t)/rel(24):.3f}")
print("Share of outside dose from 1 h to 336 h received before given time")
tot = cum(1,336)
for t in (6,12,24,48,72,168):
    print(f"  before {t:4d} h: {cum(1,t)/tot:.3f}   remaining after: {cum(t,336)/tot:.3f}")
print("  total 1-336 h R1-hours", round(tot,3))
print("Dose if a person stays outside from t to 336 h as R1-hours:")
for t in (1,6,12,24,48):
    print(f"  from {t:3d} h: {cum(t,336):.3f}")
print("Inside factor needed so inside dose from 1 to 336 h is below 1/10 of outside from 48-336:")
print("  outside 48-336:", round(cum(48,336),3), " outside 1-336:", round(tot,3), " ratio", round(tot/cum(48,336),2))
print("Sound delay at 340 m/s: s per km", round(1000/340,2), "; 10 km", round(10000/340), "s; 30 km", round(30000/340),"s")
print("Water: 14 days x 4 L x persons")
for p in (1,4,6): print(f"  {p} people: drink {14*4*p} L; with 2 L/day extra for washing and cooking {14*6*p} L")
print("1 US gal =", round(3.785,3), "L; 1 gal/person/day x14 d =", round(14*3.785,1), "L")
print("Latrine: 1 person ~ 1.5 L urine+0.15 kg stool/day (assumed) x 14 d x 6 people L:", round(1.5*14*6), "L urine; stool kg", round(0.15*14*6,1))
print("Floor area at 1 m2 per person lying; 6 people sitting 1.0 m2 each")
print("Earth for 10 cm wall? n/a")
