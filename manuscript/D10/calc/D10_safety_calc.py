# D10 ch01 safety arithmetic. Constants marked U are unverified (author recall).
M_NAOH=40.00      # g/mol
M_AA=60.05        # acetic acid g/mol
M_ETOH=46.07
DH_NAOH=44.5      # kJ/mol heat of solution NaOH in water (U)
CP=4.18           # kJ/(kg K) water (U, approx for dilute solution)
print("== A. Dissolving lye: temperature rise (adiabatic upper bound)")
for g,water in ((50,1000),(100,1000),(250,1000),(100,500)):
    mol=g/M_NAOH; q=mol*DH_NAOH; mass=(g+water)/1000
    dT=q/(CP*mass); print(f"{g} g NaOH into {water} g water: {mol:.2f} mol, {q:.0f} kJ, rise <= {dT:.0f} C (start 10 C -> {10+dT:.0f} C)")
print("== B. Strength of solution by mass percent")
for pct,total in ((5,1000),(10,1000),(20,500)):
    solute=pct/100*total; print(f"{pct}% by mass, {total} g solution: {solute:.0f} g NaOH + {total-solute:.0f} g water")
print("== C. Neutralising lye waste with vinegar (5% acetic by mass)")
for g in (10,25,100):
    mol=g/M_NAOH; aa=mol*M_AA; vin=aa/0.05
    print(f"{g} g NaOH needs {aa:.0f} g acetic = {vin:.0f} g of 5% vinegar (about {vin/1000:.2f} L)")
print("   (check with indicator; add vinegar slowly, stirring, cool)")
print("== D. Flammable vapour: ethanol evaporated in a closed room vs lower flammable limit (LFL 3.3% by volume, U)")
V_mol_L=24.5   # litres per mole at 25 C
for room in (10.0,22.5,60.0):
    litres_vapour=0.033*room*1000
    mol=litres_vapour/V_mol_L; g=mol*M_ETOH; ml=g/0.789
    print(f"room {room} m3: LFL reached by {ml:.0f} mL ethanol fully evaporated; 10% of LFL by {ml/10:.0f} mL")
print("== E. Eye wash volume: 15 min at flow rates")
for flow in (0.3,0.5,1.5):
    print(f"{flow} L/min x 15 min = {flow*15:.1f} L")
print("== F. Dilution C1V1=C2V2: from 10 mol/L stock-like 40% by mass? use mass form")
print("   To make 1000 g of 5% from 40% solution: stock",round(0.05*1000/0.40,1),"g + water",round(1000-0.05*1000/0.40,1),"g")
print("== G. Container fill: leave 20% headspace; 5 L pail safe fill", 5*0.8,"L")
print("== H. Hot water scald-time check not computed (no verified data)")
