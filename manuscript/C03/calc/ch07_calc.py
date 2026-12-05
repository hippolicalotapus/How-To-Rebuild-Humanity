# C03 ch07 arithmetic. Run: python3 -I ch07_calc.py
import math
print("1. Radio horizon (radio h in m): d_km = 4.12*(sqrt(h1)+sqrt(h2)) (4/3-earth rule)")
for h1,h2 in [(1.7,1.7),(1.7,10),(10,10),(30,30),(100,1.7)]:
    print(f"  h1={h1} m h2={h2} m -> {4.12*(math.sqrt(h1)+math.sqrt(h2)):.1f} km")
print("2. Free-space path loss dB = 32.44+20log10(f_MHz)+20log10(d_km)")
for f,d in [(150,5),(150,20),(460,5),(460,20)]:
    print(f"  f={f} MHz d={d} km -> {32.44+20*math.log10(f)+20*math.log10(d):.1f} dB")
print("3. Receive-only radio energy: 3 W (12 Wh/4 h as C03 ch05) vs 0.5 W small set")
for w,h in [(3,4),(0.5,4),(0.5,24)]:
    print(f"  {w} W x {h} h = {w*h:.1f} Wh/day, week {w*h*7:.1f} Wh")
print("4. Handheld two-way: 0.2 W receive, 6 W transmit, by share of time transmitting")
def hh(rx_w,tx_w,tx_frac,hours):
    return (rx_w*(1-tx_frac)+tx_w*tx_frac)*hours
for frac in (0.05,0.1):
    print(f"  tx {frac:.0%}: {hh(0.2,6,frac,24):.1f} Wh/24 h on")
print("  scheduled net: on 2 x 30 min/day + 5% tx:", round(hh(0.2,6,0.05,1.0),2),"Wh/day")
print("5. Battery pack: 4 AA 2.4 Ah-equivalent NiMH 1.2 V = 11.5 Wh; at 0.5 W")
wh=4*1.2*2.4; print(f"  {wh:.1f} Wh -> {wh/0.5:.0f} h; at 4 h/day {wh/0.5/4:.1f} days")
print("6. Crank: 1 min at 60 W = 1 Wh at 100% ; 40% eff -> 0.4 Wh")
print(f"  to run 0.5 W radio 4 h (2 Wh) need {2/0.4*60/60:.1f} min cranking at 60 W, 40% eff -> {2/(60*0.4/60):.1f} min")
print("7. Message airtime: 25 words at 2 s/word spoken, with read-back x2")
print(f"  {25*2*2/60:.1f} min per message incl. repeat")
print("8. Net capacity: 30 min net, 1.7 min per message incl. call-up ->", int(30/1.7),"messages")
print("9. Runner: 5 km/h walking, 8 km round trip =", 8/5,"h; mirror flash range ~ 15 km clear line [UNVERIFIED]")
print("10. Signal fire/whistle: 3 blasts = distress; repeat each 1 min (convention, check local)")
