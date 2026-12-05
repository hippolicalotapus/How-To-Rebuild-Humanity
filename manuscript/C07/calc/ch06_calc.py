# C07 ch06 arithmetic. Run: python3 -I ch06_calc.py
def w2(w1,m1,m2): return w1*(100-m1)/(100-m2)
print("weight after drying (kg) and water removed, 1000 kg")
for m1 in (16,18,20,25,30):
    for m2 in (14,13.5):
        x=w2(1000,m1,m2); print(f"{m1}% -> {m2}%: {x:.1f} kg, water {1000-x:.1f} kg")
print("mix: wet lot a kg at ma%, dry lot b kg at mb% -> blend moisture")
a,ma,b,mb=100,20,300,12
dm=a*(100-ma)+b*(100-mb); tot=a+b
print("blend water %:", round(100-dm/tot,2))
print("wet-grain weight for the same dry matter: 1 t at 14% = dry matter",1000*0.86,"kg; at 20% weighs",round(860/0.80,1))
print("monthly store weigh: loss per month and projected loss over 9 months")
for w0,w1 in ((1000,995),(1000,990),(1000,980)):
    pm=(w0-w1)/w0*100; print(f"{w0}->{w1} kg in 1 month = {pm:.1f}% ; 9 months at that rate = {pm*9:.1f}%")
print("bin volume: kg / bulk density (grain ~750 kg/m3, potato ~650 kg/m3, both UNVERIFIED)")
for k,d in ((1000,750),(1000,650)): print(k,"kg needs",round(k/d,2),"m3")
print("household 4 people, potatoes 0.5 kg/person/day (invented) for 180 days:",4*0.5*180,"kg ->",round(4*0.5*180/650,2),"m3")
print("sprouted/frosted lot: food portion if 30% of 500 kg unusable:",500*0.7)
print("rack drying: sheaf 0.25 m dia stook, 10 sheaves; layer depth 5 cm drying floor for 200 kg at 20 kg/m2 ->",200/20,"m2")
