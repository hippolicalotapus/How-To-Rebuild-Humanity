"""B01 Ch1 ice load and growth arithmetic. Run: python3 review/calc/B01_ice_load_calc.py
Gold's formula P = A*h^2 (P kg, h cm, A kg/cm^2). A values from NWT DOT 2015 and Alberta/IHSA 2014 (as reported by research helper, see chapter s20).
Stefan growth: h = sqrt(2*k*FDD/(rho*L)); textbook constants k=2.2 W/mK, rho=917 kg/m3, L=334 kJ/kg (UNVERIFIED citation)."""
from math import sqrt, ceil
print("Table 1: allowable load P (kg) = A h^2")
As=[3.5,4,5,6]
for h in (15,20,25,30,35,40,45,50,60,75,100):
    print(h, [round(a*h*h) for a in As])
# cross-check against IHSA Table 3 published values
chk={(35,3.5):4300,(35,4):4900,(35,5):6120,(35,6):7350,(50,3.5):8750,(50,4):10000,(50,5):12500,(50,6):15000,(100,3.5):35000,(100,4):40000,(100,5):50000,(100,6):60000,(20,3.5):1400,(30,3.5):3150}
for (h,a),v in chk.items():
    print("check",h,a,round(a*h*h),v,"OK" if abs(a*h*h-v)<=15 else "DIFF")
print("NWT A=4 chart rows:",[(h,4*h*h) for h in (20,30,40,50,60)])
print("\nTable 2: min thickness h=sqrt(P/A) (cm), rounded up")
for P in (500,1000,2000,3000,5000,10000):
    print(P,[ceil(sqrt(P/a)*10)/10 for a in As])
print("\nPublished light-load minima vs Gold-implied A (P/h^2):")
for n,P,h in [("person 120kg",120,10),("snowmobile 500kg",500,18),("3/4t 5000kg",5000,38),("stationary person",120,15),("stationary snowmobile",500,25),("stationary 3/4t",5000,55)]:
    print(n,P,h,"effective A=%.2f"%(P/h**2), "Gold A=4 min h=%.1f"%sqrt(P/4))
print("\nEffective thickness = blue + 0.5*white")
for b,w in [(20,0),(15,10),(10,20),(5,30),(0,40)]: print(b,w,b+0.5*w)
print("\nWarm spell/crack factors on 10000 kg (50 cm, A=4):",10000*0.5,10000*0.75)
print("\nFreeboard 10% rule: ice 50 cm -> flag if freeboard <",0.10*50,"cm")
k,rho,L=2.2,917,334e3
a=sqrt(2*k*86400/(rho*L))*100
print("\nStefan coefficient a = %.2f cm per sqrt(degC-day) (ideal, bare ice)"%a)
for frac,label in [(1,"ideal"),(0.7,"70% (assumed snow-cover derate, UNVERIFIED)")]:
    print(label)
    for h in (10,15,20,30,40,50):
        fdd=(h/(a*frac))**2
        print(" h",h,"cm needs FDD=%.0f degC-days; at mean -15C: %.1f days; at -25C: %.1f days"%(fdd,fdd/15,fdd/25))
