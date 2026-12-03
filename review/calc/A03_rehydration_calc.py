"""A03 Ch1 rehydration calculations. Run: python3 review/calc/A03_rehydration_calc.py"""
# Molar masses g/mol
NaCl=58.44; KCl=74.55; glucose_anh=180.16; citrate_dihyd=294.10; sucrose=342.30
# WHO standard low-osmolarity ORS per litre (grams)
g={'NaCl':2.6,'KCl':1.5,'citrate':2.9,'glucose':13.5}
mm={'Na_from_NaCl':g['NaCl']/NaCl*1000,'Cl_NaCl':g['NaCl']/NaCl*1000,'K':g['KCl']/KCl*1000,
    'Cl_KCl':g['KCl']/KCl*1000,'citrate':g['citrate']/citrate_dihyd*1000,'glucose':g['glucose']/glucose_anh*1000}
Na=mm['Na_from_NaCl']+3*mm['citrate']   # trisodium citrate gives 3 Na
Cl=mm['Cl_NaCl']+mm['Cl_KCl']
osm=Na+Cl+mm['K']+mm['citrate']+mm['glucose']
print("WHO ORS per L: Na %.1f Cl %.1f K %.1f citrate %.1f glucose %.1f mmol; osmolarity %.0f mOsm/L"%(Na,Cl,mm['K'],mm['citrate'],mm['glucose'],osm))
# Home recipe: salt 1/2 tsp, sugar 6 tsp; tsp masses uncertain -> range
print("\nHome recipe osmolarity (NaCl + sucrose, ions counted as 2 particles):")
print("salt g/tsp sugar g/tsp -> Na mmol/L, sucrose mmol/L, osm")
for salt_tsp in (5.0,5.7,6.0):
  for sug_tsp in (4.0,4.2,5.0):
    s=0.5*salt_tsp; su=6*sug_tsp
    na=s/NaCl*1000; sc=su/sucrose*1000
    print("%.1f %.1f -> salt %.2f g sugar %.1f g Na %.0f suc %.0f osm %.0f"%(salt_tsp,sug_tsp,s,su,na,sc,2*na+sc))
# Plan B: 75 mL/kg over 4 h
print("\nPlan B 75 mL/kg over 4 h:")
for kg in (4,6,8,10,12,15,20,30,40,50,60,70,80):
  tot=75*kg; print(kg,"kg ->",tot,"mL total,",round(tot/4),"mL/h,",round(tot/4/4),"mL per 15 min, tsp(5 mL) per 5 min:",round(tot/4/12/5,1))
# Plan A after each loose stool; ORS volume/day estimate
print("\nPlan A daily need example: child 8 kg, 6 stools x 75 mL =",6*75,"mL")
# Maintenance fluids Holliday-Segar (mL/day)
def hs(w): return 100*w if w<=10 else 1000+50*(w-10) if w<=20 else 1500+20*(w-20)
print("\nHolliday-Segar maintenance mL/day:",{w:hs(w) for w in (5,10,15,20,30,50,70)})
# Batch sizes: bleach-free; litres of ORS for N patients Plan B
print("\nBatch: 20 L container, salt/sugar for 1,5,10,20 L:",{L:(L*0.5,L*6) for L in (1,5,10,20)}, "(tsp salt, tsp sugar)")
# Cholera/severe: adult 1 L/h
print("Plan B adult 60 kg:",75*60,"mL over 4 h =",75*60/4,"mL/h")
