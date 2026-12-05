"""C02 ch02 arithmetic. Run: python3 ch02_calc.py"""
import math
# 1 bleach dilution: parts water per part stock = stock/wanted - 1
for stock in (5.0, 3.5):
    for want in (0.05, 0.1, 0.5):
        print(f"stock {stock}% -> {want}%: {stock/want-1:.1f} parts water per 1 part bleach; mL stock per litre mix = {1000/(stock/want):.1f}")
# 2 household hand-wash water: 6 people, 8 washes, 0.15 L; sick-room carers 3 x 12 x 0.15
print("household handwash L/day:", 6*8*0.15, " carers L/day:", 3*12*0.15)
# 3 soap
print("soap g/day household 6 x 8 x 1 g:", 6*8*1, " per 30 d kg:", 6*8*30/1000)
# 4 care load N=300 R=2.5
z=0.0
for _ in range(200): z=1-math.exp(-2.5*z) if z else 1-math.exp(-2.5)
N=300; ill=N*z; f=0.2; beds=ill*f; bd=beds*7; nh=bd*3
print(f"z={z:.3f} ill={ill:.0f} bedcare={beds:.1f} bed-days={bd:.0f} nurse-h={nh:.0f} 8h shifts={nh/8:.0f}")
# 5 SEIR check N=300 R=2 and 3, Tlat 3 Tinf 4
def seir(N,R,tl=3,ti=4,dt=0.01):
    S=N-1;E=1;I=0;Rr=0;t=0;peak=0;tp=0
    b=R/ti;s=1/tl;g=1/ti
    while t<400:
        nE=b*S*I/N*dt; nI=s*E*dt; nR=g*I*dt
        S-=nE;E+=nE-nI;I+=nI-nR;Rr+=nR;t+=dt
        if I>peak: peak=I;tp=t
    return peak,tp,(N-S)/N
for R in (1.5,2,3):
    p,tp,a=seir(300,R); print(f"N300 R{R}: peak infectious {p:.1f} day {tp:.0f} ever infected {a:.1%}")
# 6 boil fuel per litre at 5 C start, 100 C, 5% evaporation
E=4.186*(100-5)+0.05*2257
print(f"kJ per litre {E:.0f}; wood g/L at 15 MJ/kg 10%: {E/(15000*0.10)*1000:.0f}")
# 7 ORS: adult with watery stool 1 L loss; 6 people 3 days
print("ORS litres for 3 ill adults x 3 L/day x 3 d:", 3*3*3)
# 8 carers rota: one patient needs 3 h/day bed care -> 12 patients = 36 h = 4.5 eight-hour shifts
print("12 bed patients x 3 h:", 12*3, "h/day =", 12*3/8, "shifts")
