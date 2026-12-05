g=9.80665
def kpa(rho,h_mm): return rho*g*h_mm/1000/1000
print("load kPa: dry1000 100mm",round(kpa(1000,100),2),"wet1800",round(kpa(1800,100),2))
for rho in (1000,1500):
    for P in (0.5,1,2):
        print("h(mm) for",P,"kPa at",rho,round(P*1000/(rho*g)*1000))
for rate in (5,10,20):
    print("rate",rate,"mm/h: hours to 100 mm",100/rate,"to 200 mm",200/rate)
# roof clearing: 80 m2 x 0.1 m
v=80*0.1; print("volume m3",v,"mass dry kg",v*1000,"wet",v*1800)
for r in (0.5,1,2): print("person-h at",r,v/r)
# CO2 fill cellar
print("cellar 30 m3, 0.5 m3/h to 4%:",0.04*30/0.5,"h; to 10%:",0.1*30/0.5)
print("Qv to hold 4%:",0.5*(1/0.04-1))
# water
for days in (3,14,30): print("water L for 4 people at 3 L/day,",days,"d:",4*3*days)
print("masks 4 people 14 days at 1/day:",4*14)
# walking evacuation
for d,s in ((2,4),(5,4),(10,4),(5,2)): print(d,"km at",s,"km/h =",round(d/s*60),"min")
