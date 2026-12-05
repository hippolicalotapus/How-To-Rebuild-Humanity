# C01 ch07 arithmetic. Run: python3 -I ch07_calc.py
import math
# 1. Radioactive decay: fraction left after t days for half-life h days
def left(t,h): return 0.5**(t/h)
print("I-131 (half-life 8.0 d [UNVERIFIED]) fraction left:")
for t in (8,16,32,56,80): print(f"  {t:3d} d: {left(t,8.0):.4f}")
print("Cs-137 (30 y [UNVERIFIED]) after 1,5,10,30 y:",[round(left(y,30),3) for y in (1,5,10,30)])
# 2. FDA DIL as sum-of-ratios across groups is NOT summed; each group alone. Example milk sample
dil={"Sr90":160,"I131":170,"Cs":1200}
sample={"Sr90":40,"I131":120,"Cs":900}
print("DIL ratios:",{k:round(sample[k]/dil[k],2) for k in dil})
# 3. Water ledger: litres/person/day, stored supply days
people=6; per=3.0; store=180
print("Days of stored water:",store/(people*per))
# 4. Dilution of well after roof-wash into cistern: first-flush litres
roof_m2=60; rain_mm=2; litres=roof_m2*rain_mm
print("Litres per 2 mm rain on 60 m2 roof:",litres)
# 5. Peel loss: potato of radius r, peel thickness t volume fraction
r=3.0;t=0.2
print("Peel volume fraction:",round(1-((r-t)/r)**3,3))
# 6. Food ledger days
kcal_need=2000*people; stock_kcal=1_800_000
print("Days of food at 2000 kcal each:",stock_kcal/kcal_need)
# 7. Dose rate of 1 mm dust layer irrelevant; stored-grain depth
print("Kcal/day deficit if cut 25%:",kcal_need*0.25)
