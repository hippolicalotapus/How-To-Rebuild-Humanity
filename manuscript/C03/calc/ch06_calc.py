# C03 ch06 arithmetic. Assumed inputs are printed as such in the chapter.
L_FUS=334.0   # kJ/kg latent heat of ice (standard physical value, not re-read this run)
print("WATER")
for persons in [2,4,6]:
    for lpd in [3,7.5,15,20]:
        print(persons,"persons",lpd,"L/d: 7d",persons*lpd*7,"14d",persons*lpd*14,"30d",persons*lpd*30)
print("drops bleach 2 drops/L (cached CDC/EPA 6-8.25%):")
for L in [1,10,20,50,200]:
    print(L,"L:",2*L,"drops (",round(2*L*0.05,1),"mL at 20 drops/mL assumed )")
print("Gravity head: kPa per m =",round(9.81,2),"; 10 m head =",round(98.1,1),"kPa; 3 m =",round(29.4,1))
print("Carrying: 15 L/person/day, 4 persons=",60,"kg/day; 250 m each way")
print("ICE")
for W in [20,40,80]:
    kg=W*86400/1000/L_FUS
    print(W,"W ->",round(kg,1),"kg ice/day")
# thermal mass: full freezer
# 1 kg water at 0C freezing releases 334 kJ; warming ice from -18 to 0 absorbs 2.1*18=37.8 kJ; so jug of 2 kg
print("2 kg jug frozen at -18, melts: ",round(2*(L_FUS+2.1*18),0),"kJ, hold 40 W for",round(2*(L_FUS+2.1*18)*1000/40/3600,1),"h")
print("10 jugs of 2 kg:",round(10*2*(L_FUS+2.1*18)*1000/40/3600/24,1),"days at 40 W")
print("HEAT")
for kw in [1,2,3]:
    kwh=kw*24; mj=kwh*3.6
    for eff in [0.5,0.6]:
        for NCV in [13,16]:
            print(kw,"kW avg",kwh,"kWh/d",round(mj,0),"MJ/d eff",eff,"NCV",NCV,"-> wood",round(mj/(NCV*eff),1),"kg/d")
print("30 days at 3 kW, eff0.5, NCV 13:", round(3*24*3.6/(13*0.5)*30),"kg")
print("COOK: 4 persons 3 meals; boil 1 L water from 10C to 100C =",round(4.19*90,0),"kJ =",round(4.19*90/3600,3),"kWh")
print("boil 20 L/day:",round(20*4.19*90/1000,2),"MJ; wood at eff 0.1 open fire NCV 13:",round(20*4.19*90/1000/(13*0.1),1),"kg ; eff 0.3:",round(20*4.19*90/1000/(13*0.3),1),"kg")
print("SANITATION")
print("30 m rule, pit 1.5 m above water table (cached)")
print("bucket toilet: 4 persons x 1.5 L/day assumed =",4*1.5,"L/day; 14 days =",4*1.5*14,"L")
print("bleach solution 5 tbsp per gal = ", round(5*14.79/3785*100,2),"% by volume of bottle strength")
print("LIGHT")
print("torch 2 AA: 3 V x 2.5 Ah = ",3*2.5,"Wh assumed; LED 0.5 W -> hours",round(7.5/0.5))
print("lantern LED 3 W, 4 h/day, 14 d =",3*4*14,"Wh")
