# D02 ch04 lime mass balance (task T4). Run: python3 ch04_lime_calc.py
Ca,C,O,H=40.078,12.011,15.999,1.008
CaCO3=Ca+C+3*O; CaO=Ca+O; CO2=C+2*O; CaOH2=Ca+2*(O+H)
print(f"molar masses g/mol: CaCO3 {CaCO3:.2f}, CaO {CaO:.2f}, CO2 {CO2:.2f}, Ca(OH)2 {CaOH2:.2f}")
y=CaO/CaCO3
print(f"CaO per kg pure CaCO3 {y:.4f}; CO2 {CO2/CaCO3:.4f}; stone per kg CaO {1/y:.3f}")
print(f"Ca(OH)2 per kg CaO {CaOH2/CaO:.4f}; water chemically bound per kg CaO {(CaOH2-CaO)/CaO:.3f}")
for purity in (1.0,0.95,0.90,0.80):
    stone=1000.0
    cao=stone*purity*y
    print(f"purity {purity:.0%}: 1000 kg stone -> {cao:.0f} kg quicklime -> {cao*CaOH2/CaO:.0f} kg slaked lime (dry basis)")
# example job: plaster/mortar for 1000 bricks, 0.13-0.15 m3 putty (source rule), putty density assumed 1.35 t/m3 with ~50% solids (UNVERIFIED)
putty_m3=0.15
solid_kg=putty_m3*1350*0.5
cao_need=solid_kg*CaO/CaOH2
stone_need=cao_need/(0.9*y)
print(f"example: {putty_m3} m3 putty ~ {solid_kg:.0f} kg Ca(OH)2 solid -> {cao_need:.0f} kg quicklime -> {stone_need:.0f} kg 90% stone")
fuel_lo,fuel_hi=1.0,3.0
print(f"wood for {cao_need:.0f} kg quicklime at {fuel_lo}-{fuel_hi} t/t: {cao_need*fuel_lo/1000*1000:.0f} to {cao_need*fuel_hi:.0f} kg")
