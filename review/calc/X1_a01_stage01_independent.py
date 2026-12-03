"""X1 independent audit of A01 stage01 (cold refuge heat budget).
Different method from review/calc/a01_cold_refuge_checks.py: U = 5.678/R (W/m2K per 1/R) instead of
RSI = 0.17611*R, closed-form CO2 mass balance, ASHRAE/Persily CO2 generation formula, no shared code.
Run: python3 -I review/calc/X1_a01_stage01_independent.py
"""
import math
U = lambda R: 5.678 / R
def room(ceil_f=0.5, win_R=1.7, ach=0.5):
    ua = 8.4*U(12) + 1.2*U(win_R) + 12*ceil_f*U(20) + 12*0.5*U(8) + 22.48*0.5*U(4)
    return ua, ua + 0.3357*ach*28.8
def house(ceil_f):
    ua = (2*(9+10)*2.4-10)*U(12) + 10*U(1.7) + 90*ceil_f*U(20) + 90*0.5*U(8)
    return ua, ua + 0.3357*0.5*216
ua, t = room(); print(f"base UA {ua:.2f} total {t:.2f} rise {400/t:.2f} K (chapter 29.90/34.73/11.5)")
print(f"bare glass rise {400/room(win_R=0.9)[1]:.2f} (10.5); 70 W {280/t:.2f} (8.1); 1 person {100/t:.2f} (2.9)")
print(f"tight rise {400/room(win_R=2.7, ach=0.3)[1]:.2f} (12.8)")
for tout in (-10,-20,-30,-40):
    d = 10 - tout
    print(f" need at {tout}: base {d*t-400:.0f} (table 295/642/989/1336) tight {d*room(win_R=2.7,ach=0.3)[1]-400:.0f} (226/539/852/1166)")
for cf in (0.5, 1.0):
    r = (400/room(cf)[1]) / (400/house(cf)[1])
    print(f"room/house rise ratio with ceiling f={cf} in BOTH: {r:.2f} (chapter says about 4.8)")
G = 4*0.0052/1000
print(f"CO2 at 0.5 ACH: {G/(0.5*28.8/3600)*1e6:.0f} ppm rise (chapter ~5,600 total with 420 outdoor)")
print(f"Q for 1000/2500/5000 ppm: {[round(G/((c-420)*1e-6)*1000,2) for c in (1000,2500,5000)]} L/s (35.9/10.0/4.5)")
print(f"95% time {-math.log(0.05)*2:.2f} h (chapter ~6 h)")
print(f"ASHRAE/Persily G for 1 met, 1.8 m2: {0.00276*1.8/(0.23*0.83+0.77):.5f} L/s (chapter 0.0052)")
print(f"1 met body heat {58.2*1.8:.1f} W; 400 W x 12 h = {0.4*12*3.6:.2f} MJ")
