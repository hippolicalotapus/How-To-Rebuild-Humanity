# D02 Ch1 calculations. Molar masses (g/mol, standard atomic weights rounded): K 39.098, Na 22.990, O 15.999, H 1.008, C 12.011, Ca 40.078
K,Na,O,H,C,Ca=39.098,22.990,15.999,1.008,12.011,40.078
KOH=K+O+H; NaOH=Na+O+H; K2CO3=2*K+C+3*O; K2O=2*K+O
CaO=Ca+O; CaOH2=Ca+2*(O+H); CaCO3=Ca+C+3*O; CO2=C+2*O
print(f"M: KOH {KOH:.3f} NaOH {NaOH:.3f} K2CO3 {K2CO3:.3f} K2O {K2O:.3f} CaO {CaO:.3f} Ca(OH)2 {CaOH2:.3f} CaCO3 {CaCO3:.3f}")
# triolein check, MW from C57H104O6
tri=57*C+104*H+6*O
print(f"triolein MW {tri:.2f}  SV {3*1000*KOH/tri:.1f} mg KOH/g")
print(f"NaOH/KOH ratio {NaOH/KOH:.4f}")
# limestone
print(f"CaO per kg CaCO3 {CaO/CaCO3:.4f}; CO2 {CO2/CaCO3:.4f}; Ca(OH)2 per kg CaO {CaOH2/CaO:.4f}")
# ash chain
print(f"K2CO3 per K2O {K2CO3/K2O:.4f}; KOH per K2CO3 {2*KOH/K2CO3:.4f}; Ca(OH)2 per K2CO3 {CaOH2/K2CO3:.4f}; CaO per K2CO3 {CaO/K2CO3:.4f}")
print("Table A: ash K2O % -> K2CO3 % of ash")
for p in (1,2,5,8,10): print(p, round(p*K2CO3/K2O,2))
ash=10.0; k2o=0.05; leach=0.80
k2co3=ash*k2o*K2CO3/K2O*leach
koh=k2co3*2*KOH/K2CO3; lime=k2co3*CaOH2/K2CO3; cao=k2co3*CaO/K2CO3
print(f"Example: ash {ash} kg, K2O {k2o*100}%, leach {leach}: K2CO3 {k2co3:.3f} kg, KOH {koh:.3f} kg, Ca(OH)2 {lime:.3f} kg, CaO {cao:.3f} kg")
sv=198.0; sf=0.05
per_kg=sv*(1-sf)/1000
print(f"Lard SV {sv}: KOH per kg fat at {sf*100:.0f}% superfat {per_kg*1000:.1f} g; NaOH {per_kg*NaOH/KOH*1000:.1f} g")
print(f"fat soaped by {koh:.3f} kg KOH: {koh/per_kg:.2f} kg")
print("Table B: SV range, KOH g/kg fat at 5% superfat, NaOH")
for n,lo,hi in (("lard",192,203),("olive",184,196),("coconut",248,265),("palm",190,209)):
    f=lambda s:(round(s*.95,1),round(s*.95*NaOH/KOH,1))
    print(n,lo,hi,f(lo),f(hi))
# density table (interpolated by source page; ESTIMATES)
dens={5:1.044,10:1.090,15:1.138,20:1.186,25:1.236,30:1.288}
print("Table C: %KOH, density, g KOH per L, litres lye per kg lard (SV198, 5% superfat)")
for p,d in dens.items():
    g=d*1000*p/100; print(p,d,round(g,1),round(per_kg*1000/g,3))
def pct(d):
    ks=sorted(dens.items())
    for (p1,d1),(p2,d2) in zip(ks,ks[1:]):
        if d1<=d<=d2: return p1+(d-d1)/(d2-d1)*(p2-p1)
print("Example jar: 1.000 L lye weighs 1.186 kg ->",pct(1.186),"% ; at 1.160 ->",round(pct(1.160),1),"%")
d=1.160; p=pct(d); g=d*1000*p/100
print(f"1.160: g KOH/L {g:.1f}; litres for 1 kg lard {per_kg*1000/g:.3f}")
