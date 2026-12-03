"""B04 Ch1 humidity arithmetic. Run: python3 review/calc/B04_humidity_calc.py
Magnus (Alduchov & Eskridge 1996 as quoted by OSTI 548871 excerpt): es(T)=6.1094*exp(17.625*T/(243.04+T)) hPa, T in degC (over liquid water).
Dew point inverse: Td = 243.04*g/(17.625-g), g = ln(RH/100)+17.625*T/(243.04+T).
Absolute humidity: AH(g/m3)=216.7*e/(T+273.15), e in hPa (ideal gas, Mw=18.015)."""
from math import exp, log
def es(T): return 6.1094*exp(17.625*T/(243.04+T))
def dew(T,rh):
    g=log(rh/100)+17.625*T/(243.04+T); return 243.04*g/(17.625-g)
def rh_at(T,Td): return 100*es(Td)/es(T)
def ah(T,rh): return 216.7*(rh/100*es(T))/(T+273.15)
print("es hPa:",[(T,round(es(T),2)) for T in (0,10,20,25)])
print("check es(20)~23.4, es(0)~6.1:",round(es(20),1),round(es(0),1))
print("\nTable 1 dew point (C): rows air T, cols RH")
RH=(60,70,80,90,95,100)
for T in (0,5,10,15,20,25): print(T,[round(dew(T,r),1)+0.0 for r in RH])
print("\nTable 2 RH after warming outdoor air to indoor T (no moisture added)")
for T,r in ((5,90),(10,90),(10,100)):
    Td=dew(T,r); print("outdoor",T,r,"Td=%.1f"%Td,[ (Ti,round(rh_at(Ti,Td))) for Ti in (15,18,20,22)])
print("\nTable 3 absolute humidity g/m3 at 100%/90%/80%")
for T in (0,5,10,15,20): print(T,[round(ah(T,r),1) for r in (100,90,80)])
print("\nWorked 1: outdoor 8C 95pct -> Td=%.2f; warmed to 18C RH=%.0f"%(dew(8,95),rh_at(18,dew(8,95))))
print("Worked 2: room 20C 70pct Td=%.1f; wall below this condenses"%dew(20,70))
# moisture to evaporate
print("\nDrying load: wet wool 2.0 kg dry mass at 100% MC to 15%: water=",2.0*(1.00-0.15),"kg")
print("Room 3x4x2.5=30 m3 at 20C: water capacity 80%->60% change g=",round(30*(ah(20,80)-ah(20,60))),"g")
print("Firewood: dry-basis 20 pct -> wet-basis",round(100*0.20/1.20,1),"pct")
print("Wood MC dry basis, 1.25 kg wet / 1.00 kg dry ->",(1.25-1.0)/1.0*100,"pct")
# mould-limited RH vs temp
print("\nMould RH limit (78% at 20-25C, 90% at 5C, linear between = ASSUMED interpolation):")
for T in (5,10,15,20): lim=90-(T-5)*(12/15) if T<=20 else 78; print(T,round(lim,1),"surface temp to keep RH below limit when room Td=",round(dew(20,60),1))
# surface RH: room air 20C 60%, wall surface temp Ts -> RH at surface
Td=dew(20,60)
for Ts in (8,10,12,14,16): print("wall",Ts,"surface RH",round(rh_at(Ts,Td)),"pct")
# Vent swing and fuel arithmetic
inn=ah(5,90); out60=ah(20,60); out100=ah(20,100)
print("\nVent swing: in 5C/90pct AH",round(inn,2),"; out at 20C 60pct",round(out60,2),"->",round(out60-inn,2),"g/m3; out at 20C 100pct",round(out100-inn,2))
print("Air needed for 1.7 kg at 60pct exit:",round(1700/(out60-inn)),"m3; room-change count (103 g each) :",round(1700/103,1))
print("Latent heat 1.7 kg*2260 kJ/kg=",1.7*2260/1000,"MJ; wood 14 MJ/kg 100pct:",round(1.7*2260/1000/14,2),"kg; at 25pct eff:",round(1.7*2260/1000/14/0.25,2),"kg")
