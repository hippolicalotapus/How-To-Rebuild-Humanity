# C04 ch03 arithmetic check (task T3). Run: python3 ch03_calc.py > ch03_calc.out.txt
import math, statistics as st
AU=1.496e8; C=299792.458
print("== light time =="); print(round(AU/C,1),"s =",round(AU/C/60,2),"min")
print("== transit =="); 
for v in (400,800,1200,1600,2000,2400,2800): print(v, round(AU/v/3600,1),"h", round(AU/v/86400,2),"d")
print("Carrington 17.6 h implies", round(AU/(17.6*3600)),"km/s (mean)")
print("== warning left after a 24 h-old sighting at 1600 km/s, 2400 km/s ==")
for v in (1600,2400): print(v, round(AU/v/3600-6,1),"h left if sighting 6 h after launch")
print("== last warning at L1 (1.5e6 km, assumed) ==")
for v in (400,800,1600,2400): print(v, round(1.5e6/v/60,1),"min")
print("== NOAA scale shares of days (11-yr cycle = 4017.75 days) ==")
cyc=11*365.25
for n,d in (("G5",4),("G4",60),("G3",130),("G2",360),("G1",900),("R5",0),("R4",8),("R3",140),("R2",300),("R1",950)):
    print(n,d,"days/cycle =",round(100*d/cyc,2),"% of days;",round(d/11,2),"days per year")
print("S events/cycle -> per year:",{k:round(v/11,2) for k,v in (("S1",50),("S2",25),("S3",10),("S4",3))}, "mean gap S4 yr", round(11/3,1))
print("== sunspot projection ==")
ang=1.392e6/AU; print("Sun angular size rad",round(ang,5),"deg",round(math.degrees(ang),3))
for L in (0.5,1,1.5,2,3):
    img=L*ang*1000
    print(f"tube {L} m: image {img:.1f} mm; 1 mm = {1.392e6/img:,.0f} km; Earth (12,742 km) = {12742/(1.392e6/img):.2f} mm; group 100,000 km = {100000/(1.392e6/img):.1f} mm")
print("hole 1 mm blur ~1 mm; at 2 m smallest feature ~", round(1.392e6/(2*ang*1000)),"km per mm")
print("crossing time at 13.2 deg/day (assumed) 180 deg:", round(180/13.2,1),"days")
print("== geomagnetic latitude (centred dipole, pole 80.79N 72.76W, UNVERIFIED value) ==")
pl,pn=math.radians(80.79),math.radians(-72.76)
def gm(lat,lon):
    p,l=math.radians(lat),math.radians(lon)
    return math.degrees(math.asin(math.sin(p)*math.sin(pl)+math.cos(p)*math.cos(pl)*math.cos(l-pn)))
for n,la,lo in (("Edmonton",53.55,-113.49),("Red Deer",52.27,-113.81),("Miami",25.76,-80.19),("London",51.51,-0.13),("Reykjavik",64.15,-21.94),("Sydney",-33.87,151.21),("Nairobi",-1.29,36.82),("Tokyo",35.68,139.69),("Chicago",41.88,-87.63),("Oslo",59.91,10.75)):
    print(n,round(gm(la,lo),1))
print("grid rows lat, cols lon -180..150 step 30")
lons=list(range(-180,180,30)); print("lat",lons)
for la in range(70,-70,-10): print(la,[round(gm(la,lo)) for lo in lons])
print("== compass deflection arctan(dB/BH) ==")
for BH in (10,15,20,30):
    print(BH,[round(math.degrees(math.atan(dB/BH)),1) for dB in (0.1,0.3,0.5,1.0,2.0,5.0)])
F,I=59,77; print("BH=F cos I:",round(F*math.cos(math.radians(I)),1))
print("angle needed for dB=0.2 uT at BH 15:",round(math.degrees(math.atan(.2/15)),2))
print("== baseline example ==")
base=[12.0,12.5,12.0,11.5,12.5,12.0,12.0, 12.5,19.0,12.0,11.5,12.0,12.5,12.0,12.5,11.5,12.0,12.0,12.5,12.0,12.0]  # 21 readings, one outlier 19.0
med=st.median(base); dev=[abs(x-med) for x in base]; mad=st.median(dev)
print("median",med,"MAD",mad,"mean",round(st.mean(base),2),"sd",round(st.pstdev(base),2))
thr=max(2.0,3*max(dev[i] for i in range(len(base)) if base[i]!=19.0))
print("largest quiet deviation",max(d for x,d in zip(base,dev) if x!=19.0),"threshold",thr)
print("sample reading 16.5 -> dev",16.5-med,"; 14.0 -> dev",14.0-med)
print("== aurora fist scale == ~10 deg per fist at arm length (standard, unverified)")
print("== log pages ==: hourly 24/day x 365 =",24*365,"entries/yr; 3/day =",3*365)
print("pages at 24 lines/page for 3 readings/day:", math.ceil(3*365/24),"pages/yr; hourly storm watch of 48 h = 48 lines =",48/24,"pages")
