"""B01 ch 5 water arithmetic. Assumed constants are UNVERIFIED planning values."""
import math
CI, L, CW = 2.09, 334.0, 4.186   # kJ/kg/K, kJ/kg, kJ/kg/K
def e_kj(t_snow, t_out): return CI*(0-t_snow)+L+CW*t_out
print("kJ per kg water, snow to output temperature")
for ts in (-5,-20,-30,-40):
    print(f"  snow {ts}: to 5C {e_kj(ts,5):.0f}; to 40C {e_kj(ts,40):.0f}; to 100C {e_kj(ts,100):.0f}")
# shares of the energy
tot=e_kj(-20,40); print("share melting at -20->40:", round(L/tot*100), "% ; warming ice", round(CI*20/tot*100), "% ; warming water", round(CW*40/tot*100),"%")
# snow volume per litre
print("Litres of snow per litre of water by density (kg/m3)")
for d in (80,150,250,350,500):
    print(f"  {d}: {1000/d:.1f} L snow per L water")
# ice volume per litre
print("litres of ice per litre of water at 917 kg/m3:", round(1000/917,3))
print("expansion on freezing: +", round((1000/917-1)*100,1), "% ; fill limit for rigid vessel", round(917/1000*100,1), "%")
# fuel per person-day at different efficiencies, fat 37, wood 14.3
for l in (3,5,8):
    mj = l*e_kj(-20,40)/1000
    out=[]
    for name,hv in (("fat",37.0),("wood",14.3)):
        for eta in (0.15,0.35,0.6):
            out.append(f"{name}@{eta}: {mj/eta/hv*1000:.0f} g")
    print(f"{l} L/day = {mj:.2f} MJ ->", "; ".join(out))
# Season: household 6 people 5 L/day, 240 days of snow melt (not ice) 
for n,l,days in ((6,5,240),):
    mj=n*l*days*e_kj(-20,40)/1000
    print(f"{n} people x {l} L x {days} d = {n*l*days/1000:.1f} m3 water, {mj/1000:.2f} GJ, fat at .35 {mj/.35/37:.0f} kg, wood at .35 {mj/.35/14.3:.0f} kg")
# pre-warm ice: lamp 500 W for 1 L?  time to melt 1 kg ice at -10 to 0 using 300 W delivered
for w in (150,300,600):
    t=(CI*10+L)*1000/w/60
    print(f"delivered {w} W melts 1 kg ice from -10C in {t:.0f} min")
# Stefan ice growth: h = sqrt(2 k FDD*86400/(rho L))
k, rho, Lf = 2.2, 917.0, 334000.0
print("Ideal ice growth (no snow, no surface resistance), cm, from FDD (C.day)")
for fdd in (10,30,100,300,1000,2000,3000):
    h=math.sqrt(2*k*fdd*86400/(rho*Lf))*100
    print(f"  FDD {fdd}: {h:.0f} cm")
# hole skim: at -30C, ideal growth in 1 day (FDD 30) 
# hole: area 0.3x0.3 m, skim 5 cm -> litres of ice
print("0.3 m round hole, 5 cm ice skim volume L:", round(math.pi*0.15**2*0.05*1000,1))
# water stored: drum 200 L, freezing time not computed; rule 90 % fill = 180 L
# Bucket-sized sea ice: salinity. Water-from-ice per block 40x40x30 cm ice
v=0.4*0.4*0.3; print("block 40x40x30 cm ice litres water:", round(v*917,1))
# waste: human faeces+urine per person per day ~ 1.5 L assumed -> season
print("Waste per person per year at 1.5 L/d:", round(1.5*365/1000,2),"m3; 20 people:", round(1.5*365*20/1000,1),"m3")
