"""C02 ch06 arithmetic. Inputs assumed [UNVERIFIED] where stated in the chapter."""
import math
print("Room volumes")
for w,l,h in [(3,4,2.4),(4,5,2.5),(5,8,3),(8,12,4)]:
    print(w,l,h,"=",round(w*l*h,1),"m3; 5 ACH =",round(5*w*l*h),"m3/h =",round(5*w*l*h/3.6),"L/s")
print("Fraction of airborne particles left after t minutes, ideal mixing exp(-ACH*t)")
for ach in (0.5,1,2,5,6,12):
    print(ach,[ (t,round(math.exp(-ach*t/60),3)) for t in (10,30,60,120)], "t99 min=",round(math.log(100)/ach*60))
print("CO2 steady state excess ppm = G/Q; G=18 L/h per seated adult (assumed)")
G=0.018 # m3/h
for q in (10,20,30,45,60,90):
    print("Q per person m3/h",q,"-> excess ppm",round(G/q*1e6),"-> total about",round(420+G/q*1e6))
print("people per room at 5 ACH for 45 m3/h each, room 50 m3:",round(5*50/45,1))
print("Cloth mask: washing, 2 masks per person per day; 30 people -> masks",60, "plus spares 20%:",72)
print("Cloth: 3 layers 20x25 cm each + 2 ties 40 cm; 1 m x 1 m cloth yields", (100//20)*(100//25)//1 ,"layer pieces ->", ((100//20)*(100//25))//3,"masks")
print("Drying cycle: wash 1 day, dry 1 day -> sets per person 3 (one worn, one drying, one spare)")
print("Heat: opening a window; heat loss ~ 0.33*Q(m3/h)*dT W: Q=250,dT=20 ->",round(0.33*250*20),"W")
print("Same at 45 m3/h each x10 people, dT 15:",round(0.33*450*15),"W; body heat 80 W each x10=",800)
