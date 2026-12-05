# C05 ch06 arithmetic. Run: python3 -I ch06_calc.py
# ASSUMED: resting adult CO2 output 0.018 m3/h (about 0.3 L/min); outdoor CO2 0.04 %.
co2 = 0.018
def rise(room, people, ach, hours):
    # well-mixed: C' = (G - Q*C)/V, C as fraction above outdoor
    import math
    G = co2*people; Q = ach*room
    if Q == 0: return G*hours/room
    ss = G/Q
    return ss*(1-math.exp(-Q*hours/room))
for room, ppl in ((30,4),(50,4),(20,4),(12,2)):
    print("room",room,"people",ppl)
    for ach in (0,0.1,0.3,0.5,1.0):
        r = rise(room,ppl,ach,12)*100
        ss = (co2*ppl/(ach*room)*100) if ach else float('inf')
        print("  ach",ach,"rise after 12 h %.2f %% (above outdoor); steady %.2f %%"%(r,ss))
# hours for sealed 30 m3, 4 people to reach 0.5 % above outdoor
print("hours to +0.5%% sealed 30 m3 4 people: %.1f"%(0.005*30/(co2*4)))
print("hours to +0.5%% sealed 50 m3 4 people: %.1f"%(0.005*50/(co2*4)))
# air change needed to hold +0.5 % : Q = G/0.005
for room,ppl in ((30,4),(50,4)):
    Q=co2*ppl/0.005; print("Q m3/h",Q,"ach",Q/room)
# masks
print("masks 4 people 14 days 1/day:",4*14, " 30 days:",4*30)
# heat: 100 W per resting person
print("heat from 4 people W:",4*100)
# CO from fuel: nothing computed; no burning.
