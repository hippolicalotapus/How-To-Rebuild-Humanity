"""B10 Ch2 island fresh water checks. Run: python3 review/calc/B10_ch2_islandwater_calc.py
All numbers quoted in development/B10/B10-ch2-*.md come from this script."""
# 1 Ghyben-Herzberg: z = rf/(rs-rf) * h
def gh(h, rf=1.000, rs=1.025): return rf/(rs-rf)*h
print("ratio rs=1.025:", 1.000/(0.025), " rs=1.020:", 1/0.020, " rs=1.030:", 1/0.030)
print("USGS check h=3 ft ->", gh(3), "ft")
print("h(m) -> depth below sea level z(m), lens total (m)")
for h in [0.1,0.2,0.3,0.5,1.0,2.0]: print(h, round(gh(h),1), round(gh(h)+h,1))
# 2 drawdown -> upconing (static equilibrium upper bound)
for s in [0.02,0.05,0.10,0.20]: print("drawdown",s,"m -> interface rise up to",round(40*s,1),"m")
# worked: lens h=0.4 m -> z=16 m; well bottom 1.0 m below table; pump 0.05 m
h=0.4; z=gh(h); print("h=0.4 z=",z,"; after 0.05 drawdown interface rise",40*0.05,"-> remaining",z-2.0)
# 3 dilution: fraction seawater f for target TDS
Csea=35000.0  # mg/L approx (35 g/kg *1.025 kg/L = 35.9 g/L ; use 35 000 round, planning)
print("35 g/kg x 1.025 kg/L =",35*1.025,"g/L")
def f(target,Cf): return (target-Cf)/(Csea-Cf)
for t in [600,1000,1200]:
    for Cf in [0,100,300]: print("target",t,"fresh",Cf,"seawater fraction %",round(100*f(t,Cf),2))
Clsea=19350.0 # mg/L chloride at 35 g/kg ~ per kg; planning
print("chloride 250 mg/L as % seawater:",round(100*250/Clsea,2), "(per-kg vs per-L diff <3%)")
print("chloride 250 -> litres of seawater in 100 L:", round(100*250/Clsea,2))
# 4 float hydrometer resolution
draft=200.0
for lab,dr in [("fresh vs seawater",0.025),("1.3% seawater",0.025*0.013),("TDS 1000 vs 100 mg/L",0.0007)]:
    print(lab,"density rel change",dr,"-> draft change mm",round(draft*dr,3))
# 5 solar still
L=2.4 # MJ/kg latent heat planning (UNVERIFIED approx)
for I in [3,5,7]:
    E=I*3.6; mx=E/L
    print("insolation kWh/m2/d",I,"MJ",E,"max kg",round(mx,2),"at eff .3/.4:",round(.3*mx,2),round(.4*mx,2))
for y in [1.5,2.0,3.0]:
    print("yield",y,"L/m2/d: area for 12 L/d =",12/y,"m2; for 4 persons x5 L=",20/y)
# 6 fuel for boil-and-condense: heat 25->100 C + latent 2.26
q=4.18*75+2257/1000*1 # MJ? careful: kJ/kg
q_kJ=4.18*75+2257
print("kJ per kg",q_kJ,"MJ/L",q_kJ/1000)
for eff in [0.3,0.5]:
    kg_wood=q_kJ/1000/eff/14.3
    print("eff",eff,"wood kg per L",round(kg_wood,3),"4 persons x3 L:",round(12*kg_wood,2),"kg/day")
# 7 rain catchment island: 1 mm on 1 m2=1 L
for mm,area,c in [(1000,50,0.8),(600,50,0.8),(1500,30,0.8)]:
    L_yr=mm*area*c; print(mm,"mm",area,"m2 c",c,"->",L_yr,"L/yr =",round(L_yr/365,1),"L/d; persons at 5 L/d:",round(L_yr/365/5,1))
# 8 tank balance dry spell: 4 persons x 5 L x 90 d
print("dry spell storage 4x5x90 =",4*5*90,"L ; cylinder d=1.5 m height for 1800 L:",round(1.8/(3.14159*0.75**2),2),"m")
