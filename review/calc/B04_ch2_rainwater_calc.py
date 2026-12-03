"""B04 Ch2 rainwater arithmetic. Run: python3 review/calc/B04_ch2_rainwater_calc.py
All rainfall series are ILLUSTRATIVE ASSUMPTIONS, not station data."""
from math import pi, cos, radians
GAL=3.785411784; FT2=0.09290304; IN=25.4
print("1 mm on 1 m2 =",1*1*0.001*1000,"L")
print("US check: 1 ft2 x 1 in =",12*12*1,"in3 /231 =",round(144/231,4),"gal/ft2/in; per m2 per mm L:",round(144/231*GAL/(FT2*IN),4))
# yield table: L per year = A*R*eta
print("\nYield table (L) for plan area A (m2), rain R (mm), eta=0.8")
for A in (20,30,50):
    print(A,[round(A*R*0.8) for R in (500,800,1000,1500)])
print("\nSloped roof 6x4 m plan, 30deg: sloped area",round(24/cos(radians(30)),1),"m2; plan area 24")
print("Worked A: 24 m2, 1000 mm, eta 0.8 ->",24*1000*0.8,"L/yr =",round(24*1000*0.8/365,1),"L/day")
print("Per mm of rain: 24*0.8 =",24*0.8,"L per mm")
# first flush
print("\nFirst flush (Texas manual p.8 values, converted)")
for name,gal,ft2 in (("10 gal/1000ft2",10,1000),("1 gal/100ft2",1,100),("2 gal/100ft2",2,100),("13 gal/1000ft2",13,1000),("49 gal/1000ft2",49,1000)):
    print(name,"=",round(gal*GAL/(ft2*FT2),3),"L/m2")
for lm2 in (0.41,0.82,2.0):
    print("roof 24 m2 at",lm2,"L/m2 ->",round(24*lm2,1),"L")
for d in (0.075,0.1,0.15):
    v=pi*d*d/4*1000
    print("standpipe ID",d*1000,"mm: L per m =",round(v,2),"; length for 20 L =",round(20/v,2),"m")
# peak flow
print("\nPeak flow Q=A*i: 24 m2 at 50 mm/h =",24*50,"L/h =",round(24*50/3600,3),"L/s; at 100 mm/h",round(24*100/3600,3))
# demand
print("\nDemand L/day for n people at q L/p/d")
for n in (4,6,10): print(n,[n*q for q in (5,10,15,20)])
# storage by dry spell
print("\nDry-spell storage: 4 people x 10 L/d x days")
for d in (14,21,30,45): print(d,"days",4*10*d,"L")
# monthly balance simulation (assumed rainfall series mm)
R=[120,95,85,65,55,50,40,45,70,110,135,140]
print("\nAssumed monthly rain sum",sum(R),"mm")
days=[31,28,31,30,31,30,31,31,30,31,30,31]
def sim(A,eta,dem_day,cap,ff_l_per_event=0.0,events=0):
    """End-of-month accounting: store=min(cap,store+inflow-use). 3 yr wrap, report last year shortfall (L) and months short."""
    store=0.0
    for yr in range(3):
        short=0.0;ms=0
        for m in range(12):
            inflow=max(0,R[m]*A*eta-ff_l_per_event*events)
            use=dem_day*days[m]
            store=min(cap,store+inflow-use)
            if store<0: short+=-store; store=0; ms+=1
    return short,ms
A=24;eta=0.8
for dem in (40,80):
    print("demand",dem,"L/d; annual use",dem*365,"L; annual yield",round(sum(R)*A*eta),"L")
    for cap in (1000,1500,2000,3000,5000):
        print("  cap",cap,"shortfall L/yr, months short",tuple(round(x) for x in sim(A,eta,dem,cap)),"| with first flush 9.8 L x15 events/month ASSUMED:",tuple(round(x) for x in sim(A,eta,dem,cap,9.8,15)))
# monthly net table for A=24, 40 L/d
print("\nMonthly table (A=24, eta=0.8, 40 L/d):")
cum=0;mn=0;mx=0
for m in range(12):
    inf=R[m]*24*0.8; use=40*days[m]; net=inf-use; cum+=net; mn=min(mn,cum); mx=max(mx,cum)
    print(m+1,R[m],round(inf),use,round(net),round(cum))
print("sum yield",round(sum(R)*24*0.8),"use",40*365)
# tank geometry
V=2000/1000
for D in (1.0,1.2,1.5):
    h=V/(pi*D*D/4); print("2000 L tank D",D,"m -> water depth",round(h,2),"m; base pressure kPa",round(1000*9.81*h/1000,1),"; footprint load kN/m2",round(2000*9.81/1000/(pi*D*D/4),1))
# boiling fuel
cp=4.186
for L in (1,10,40):
    kJ=cp*L*(100-10); print("heat",L,"L 10->100C:",round(kJ),"kJ =",round(kJ/1000,3),"MJ; wood@14MJ/kg,25%eff:",round(kJ/1000/14/0.25,3),"kg")
# bleach drops
for L in (1,10,20): print("drops",L,"L clear",2*L,"cloudy",4*L,"+4 more",8*L)
# barrel volumes
print("\n200 L drum count for 2000 L:",2000/200)

print("\nFirst flush loss: 9.8 L x 15 events/month x 12 =",9.8*15*12,"L/yr =",round(9.8*15*12/19392*100,1),"pct of yield")
print("Peak-to-trough drop (end-Apr cum 2208 to end-Aug 936):",2208-936,"L; x1.5 margin =",(2208-936)*1.5)
print("Annual yield/demand ratio 19392/14600 =",round(19392/14600,2),"; 19392/29200 =",round(19392/29200,2))
