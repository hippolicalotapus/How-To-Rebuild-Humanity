"""C01 ch06 arithmetic. Inputs are planning figures, all [UNVERIFIED] except the CDC 90 % clothing figure."""
import math
# 1. Layered removal: outer clothing removes up to 90 % (CDC); assume washing removes a further fraction w (invented).
for w in (0.5, 0.8, 0.9):
    left = (1-0.90)*(1-w)
    print(f"clothes off (90%) then wash removing {w:.0%}: {left:.1%} of original left on person")
# 2. Water budget for a household of N people, with wipe-down vs basin wash vs shower (litres per person, invented)
N = 6
for name, l in (("wipe-down (cloth, 1 L)",1),("basin wash incl. hair (8 L)",8),("shower (30 L)",30)):
    print(f"{name}: {N} people -> {N*l} L")
# 3. Distance for a bag of contaminated clothing: inverse square for a small source (rough).
for r in (0.5,1,2,4,8):
    print(f"bag at {r} m: relative rate {1/(r*r):.3f} of rate at 1 m")
# 4. Burial cover for sweepings: halvings = cover / HVL; earth HVL 8.4 cm (thin set) and 13.4 cm (thick set, 18 in /3.32)
for hvl in (8.4, 13.4):
    for cover in (10, 30, 50):
        print(f"earth HVL {hvl} cm, cover {cover} cm: factor {2**(cover/hvl):.1f} reduction")
# 5. Helper dose share: working time t at relative rate q of the fixed spot, over n people rotating
rate_h = 0.02  # Gy/h illustrative; NOT a limit
for hours, people in ((4,1),(4,4)):
    print(f"{hours} h job at {rate_h} Gy/h shared by {people}: {rate_h*hours/people:.3f} Gy each")
# 6. Decay of the case for waiting: 7-10 rule, rate at 7, 49, 343 h
for t in (1,7,49,343):
    print(f"t={t} h: {0.1**(math.log(t)/math.log(7)):.3f} of the 1 h rate")
