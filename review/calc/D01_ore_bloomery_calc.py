"""D01 Ch1 calculations: ore Fe content, loss on ignition, slag-locked iron, charcoal stoichiometry, batch planning.
Run: python3 D01_ore_bloomery_calc.py   (atomic masses: standard values, Fe 55.845, O 15.999, H 1.008, C 12.011, Si 28.085, Ca 40.078)"""
Fe,O,H,C,Si,Ca=55.845,15.999,1.008,12.011,28.085,40.078
M={"Fe2O3 hematite":2*Fe+3*O,"Fe3O4 magnetite":3*Fe+4*O,"FeOOH goethite":Fe+2*O+H,"FeCO3 siderite":Fe+C+3*O,"FeO wustite":Fe+O,"Fe2SiO4 fayalite":2*Fe+Si+4*O}
nFe={"Fe2O3 hematite":2,"Fe3O4 magnetite":3,"FeOOH goethite":1,"FeCO3 siderite":1,"FeO wustite":1,"Fe2SiO4 fayalite":2}
print("T1 molar mass g/mol and Fe mass fraction")
for k,m in M.items(): print(f"  {k:18s} M={m:8.3f}  Fe={100*nFe[k]*Fe/m:6.2f} %")
assert abs(100*2*Fe/M["Fe2O3 hematite"]-69.94)<0.01 and abs(100*3*Fe/M["Fe3O4 magnetite"]-72.36)<0.01
# T2 loss on ignition (dry, ore heated to dull red, fully converted)
H2O=2*H+O; CO2=C+2*O
print("T2 ideal mass loss on heating")
print(f"  2FeOOH->Fe2O3+H2O: {100*H2O/(2*M['FeOOH goethite']):.2f} %")
print(f"  FeCO3->FeO+CO2:    {100*CO2/M['FeCO3 siderite']:.2f} %")
print(f"  limonite FeOOH.H2O (n=1) total water loss: {100*(2*H2O)/(M['FeOOH goethite']+H2O):.2f} % ; Fe in it {100*Fe/(M['FeOOH goethite']+H2O):.2f} %")
# T3 specific gravity by weighing in water
ma,mw=120.0,92.0
print(f"T3 SG = ma/(ma-mw): ma={ma} g, mw={mw} g -> {ma/(ma-mw):.3f}")
# T4 slag-locked iron: kg Fe tied per kg SiO2 as fayalite
SiO2=Si+2*O; k=2*Fe/SiO2
print(f"T4 Fe locked per kg SiO2 as fayalite = {k:.4f} kg/kg")
def free_fe(ore,fe_frac,sio2_frac): tot=ore*fe_frac; return max(0.0,tot-k*ore*sio2_frac),tot
for fe_frac in (0.40,0.50,0.60):
    row=[f"{free_fe(100,fe_frac,s)[0]:5.1f}" for s in (0.0,0.05,0.10,0.15,0.20,0.25)]
    print(f"  ore Fe {fe_frac:.0%}: free Fe per 100 kg ore at SiO2 0,5,10,15,20,25 %:",row)
f,t=free_fe(24,0.50,0.20); print(f"Ex: 24 kg ore, Fe 50 %, SiO2 20 %: total Fe {t:.2f} kg, locked {t-f:.2f} kg, max free {f:.2f} kg = {100*f/t:.1f} % of Fe, {100*f/24:.1f} % of ore mass")
# T5 carbon stoichiometry
cCO=3*C/(2*Fe); cCO2=1.5*C/(2*Fe)
print(f"T5 carbon per kg Fe: to CO {cCO:.4f}, to CO2 {cCO2:.4f} kg C/kg Fe")
# T6 Wareham Forge runs (ore kg, charcoal kg, bloom kg, stated yield %)
runs={"47":(29,38,2.2,8),"D24":(24,48,2.7,11),"D25":(24,47,5.0,19),"49":(24,48,6.4,33)}
print("T6 run ratios: charcoal/ore, bloom/ore (computed) vs stated yield, wood per kg bloom at 4:1 and 6:1")
for n,(o,c,b,y) in runs.items(): print(f"  {n:4s} ch/ore {c/o:.2f}  bloom/ore {100*b/o:5.1f} % (stated {y})  wood/bloom {4*c/b:5.1f}-{6*c/b:5.1f} kg/kg")
# T7 fuel carbon vs need, run 49: ore 24 kg 65 % Fe, bloom 6.4 kg (assume bloom 100 % Fe for upper bound)
ore,fe_,ch=24,0.65,48
feore=ore*fe_; Cfix=0.80*ch
print(f"T7 run 49: Fe in ore {feore:.1f} kg; bloom 6.4 kg = {100*6.4/feore:.0f} % of Fe (bloom taken as pure Fe); C needed to reduce all Fe to CO {cCO*feore:.1f} kg; fixed C in charcoal (assumed 80 %) {Cfix:.1f} kg -> need is {100*cCO*feore/Cfix:.0f} % of fuel carbon")
# T8 batch planning
def plan(target,y,ratio_ch,wood): ore=target/y; return ore,ore*ratio_ch,ore*ratio_ch*wood
print("T8 batch plan: target 5 kg bloom")
for y in (0.10,0.20,0.30):
    o,c,w=plan(5,y,2.0,5.0); print(f"  yield {y:.0%}: ore {o:.1f} kg, charcoal {c:.1f} kg, wood at 5:1 {w:.0f} kg")
