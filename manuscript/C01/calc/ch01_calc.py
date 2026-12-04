"""C01 ch 1 arithmetic. Run: python3 manuscript/C01/calc/ch01_calc.py
Checks only the arithmetic printed in the chapter. It does not verify any
physical constant, the decay exponent, or any health figure."""
from math import log2
N = 1.2  # planning decay exponent, carried from development/C01 draft (unverified at primary level)

print("Seven-ten ladder, rate as fraction of the one-hour rate")
for t in (1, 7, 49, 343, 2401):
    print(f"  t={t:5d} h  ({t/24:6.1f} d)  R/R1={t**-N:.5f}")

print("Units")
print("  1 Gy = 100 rad; 0.7 Gy =", 0.7*100, "rad; 2.5 Gy =", 2.5*100, "rad; 5 Gy =", 5*100, "rad")
print("  1 R in air = 2.58e-4 C/kg x 33.97 J/C =", round(2.58e-4*33.97*1000, 2), "mGy (constants from the draft, not re-checked)")
print("  0.01 Gy / 0.00876 Gy =", round(0.01/0.00876, 3))
print("  50 mR/h =", 50/1000, "R/h, about", 50/1000*0.01*1000, "mGy/h by the 1 R = 0.01 Gy shortcut")
print("  0.5 mGy/h x 24 h =", 0.5*24, "mGy/day;  2 uGy/h x 24 x 365 =", round(2e-3*24*365, 1), "mGy/year")

print("Worked example (invented values): outside rate 0.10 Gy/h at t = 7 h")
r7 = 0.10
R1 = r7 * 7**N
print(f"  R1 = {R1:.3f} Gy/h")
print(f"  1 h outside at 7 h (flat-rate estimate) = {r7*1:.3f} Gy; 10 min = {r7/6:.4f} Gy")
def dose(t1, t2): return 5*R1*(t1**-0.2 - t2**-0.2)
print(f"  exact 1 h from 7 to 8 h = {dose(7,8):.4f} Gy; 10 min from 7 h = {dose(7,7+1/6):.4f} Gy")
r49 = R1*49**-N
print(f"  rate at 49 h = {r49:.5f} Gy/h; 10 min then = {r49/6:.5f} Gy; ratio to 10 min at 7 h = {(r7/6)/(r49/6):.2f}")
d = dose(7, 49)
print(f"  outside dose 7 h to 49 h = {d:.3f} Gy")
for pf in (2, 10, 40, 100):
    print(f"    inside at protection factor {pf:3d}: {d/pf:.4f} Gy")
print(f"  whole stay at PF 10 plus one 10-min trip at 49 h = {d/10 + r49/6:.4f} Gy")
print(f"  share of the 7 h to 343 h outside dose that falls before 49 h = {dose(7,49)/dose(7,343):.3f}")

print("Halving layers: factor = 2^n")
for n in (1, 2, 3, 5, 7, 10):
    print(f"  {n:2d} layers -> 1/{2**n}")
print("  layers for factor 10 =", round(log2(10), 2), "; for 100 =", round(log2(100), 2))

print("Point source, inverse square (invented source: 2 mGy/h at 1 m)")
for dist in (0.1, 0.5, 1, 2, 5, 10, 30):
    print(f"  {dist:5.1f} m: {2/dist**2:10.4f} mGy/h")
print("  hand-held 1 h at 0.1 m =", 2/0.1**2, "mGy;  pocket 8 h at 0.05 m =", 2/0.05**2*8/1000, "Gy (law is unreliable this close)")

print("Sound and blast delay: 340 m/s")
for km in (1, 5, 10, 20, 30):
    print(f"  {km:3d} km: {km*1000/340:5.1f} s")
