"""A10 tables/worked examples for development/A10 Ch2 verification chapter. Run with python3 -I."""
ft=0.3048; lb=0.45359237; acre=43560*ft*ft
cord=128*ft**3
print("cord m3",round(cord,3),"| 1 stacked m3 in cords",round(1/cord,4),"| in ft3",round(1/ft**3,2))
for m3 in (1,2,3,4,5,6,8,10): print("stacked m3",m3,"cords",round(m3/cord,2))
for c in (0.25,1/3,0.5,1,1.5,2,3,6): print("cord",round(c,3),"m3",round(c*cord,2))
print("-- bushels kg/ha")
for y in (10,15,20,25,30,40,50): print(y,"bu/ac wheat",round(y*60*lb/(acre/1e4)),"barley",round(y*48*lb/(acre/1e4)),"oats",round(y*34*lb/(acre/1e4)))
print("-- psi/kPa")
for p in (5,10,15,20,30,50,100): print(p,"psi",round(p*6.894757,1),"kPa")
print("-- C/F every 10")
for c in range(-40,111,10): print(c,round(c*9/5+32,1))
print("-- heat budget worked example")
A=100; RSI=3.0; dT=25; days=210; h=days*24
W=A*dT/RSI; kWh=W*h/1000; GJ=kWh*3.6/1000
print("W",W,"h",h,"kWh",round(kWh),"GJ",round(GJ,2))
for name,gross in (("birch 17 GJ/cord",17.0),("aspen/spruce 12.5",12.5)):
    for eff in (0.60,0.65,0.75):
        deliv=gross*eff; print(name,"eff",eff,"GJ/cord delivered",round(deliv,2),"cords",round(GJ/deliv,2))
print("+/-40%:",round(1.37*0.6,2),round(1.37*1.4,2))
print("-- weigh-your-own cord: stacked 2.4 x 1.2 x 1.2 m = 3.456 m3 =",round(3.456/cord,3),"cord")
print("-- flat vs edge")
for r in (1,1.5,2,2.5,3,4,5,6,8): print(r,"strength x",r,"stiffness x",r*r)
