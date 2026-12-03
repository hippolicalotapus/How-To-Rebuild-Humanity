"""A04 bloomery mass-balance and blast checks. Run: python3 review/calc/a04_bloomery_checks.py
Sourced inputs (consulted 2026-12-03): Wareham Forge 2012 smelt overview (warehamforge.ca/ironsmelting/smelt/smelt12.html): exp 50, 51, 52 data;
Kiel Materials Science hyperscript page on Sauder and Williams (tf.uni-kiel.de .../aa_2_5.html): blast 0.6 and 1.2-1.5 L/min per cm2 (second-hand).
Standard atomic weights (IUPAC, rounded): Fe 55.845, O 15.999, H 1.008, C 12.011, Si 28.086. Molar volume ideal gas 22.414 L/mol at 0 C, 24.06 at 20 C.
ASSUMPTIONS (unverified): charcoal 85 % fixed carbon by mass; air 20.95 % O2 by volume; bellows efficiency 60 %."""
import math
fails=0
def chk(n,g,w,t):
    global fails
    ok=abs(g-w)<=t
    print(("PASS " if ok else "FAIL ")+f"{n}: got {g:.5g}, want {w:.5g} +/- {t}")
    if not ok: fails+=1
Fe,O,H,C,Si=55.845,15.999,1.008,12.011,28.086
Fe2O3=2*Fe+3*O; Fe3O4=3*Fe+4*O; FeOOH=Fe+2*O+H; FeCO3=Fe+C+3*O; SiO2=Si+2*O
chk("Fe in Fe2O3 %",100*2*Fe/Fe2O3,69.94,0.01)
chk("Fe in Fe3O4 %",100*3*Fe/Fe3O4,72.36,0.01)
chk("Fe in FeOOH %",100*Fe/FeOOH,62.85,0.01)
chk("Fe in FeCO3 %",100*Fe/FeCO3,48.20,0.01)
# roasting siderite -> Fe2O3 : 2 FeCO3 -> Fe2O3 + CO2 + CO ; mass retained
chk("siderite roast mass retained (Fe2O3 per 2 FeCO3) %",100*Fe2O3/(2*FeCO3),68.9,0.1)
chk("goethite roast mass retained (Fe2O3 per 2 FeOOH) %",100*Fe2O3/(2*FeOOH),89.9,0.1)
# direct reduction carbon minimum Fe2O3+3C->2Fe+3CO
cmin=3*C/(2*Fe); chk("minimum C per kg Fe (direct)",cmin,0.3226,0.0005)
# silica locking iron as fayalite 2FeO.SiO2
fe_per_sio2=2*Fe/SiO2; chk("Fe locked per kg SiO2 as fayalite",fe_per_sio2,1.859,0.001)
ore=100; feo=48; sio2=10
fe_free=feo-fe_per_sio2*sio2; chk("example max Fe from 100 kg ore 48% Fe 10% SiO2, kg",fe_free,29.4,0.1)
sio2b=5; chk("same ore with 5% SiO2, kg Fe",feo-fe_per_sio2*sio2b,38.7,0.1)
# Wareham data
data={50:dict(char=48,ore=43.9,bloom=12.3,comp=8.8,fe=None,stated=28),
      51:dict(char=49,ore=31.8,bloom=11.1,comp=None,fe=0.48,stated=35),
      52:dict(char=50,ore=24.0,bloom=7.1,comp=None,fe=0.55,stated=22)}
for k,d in data.items():
    y=100*d['bloom']/d['ore']; print(f" exp {k}: yield computed {y:.1f} % (source states {d['stated']} %); charcoal/ore {d['char']/d['ore']:.2f}; ore/bloom {d['ore']/d['bloom']:.2f}; charcoal/bloom {d['char']/d['bloom']:.2f}")
chk("exp50 yield",100*12.3/43.9,28.0,0.1)
chk("exp51 yield",100*11.1/31.8,34.9,0.1)
chk("exp52 yield (source says 22) computed",100*7.1/24.0,29.6,0.1)
chk("exp50 charcoal per kg raw bloom",48/12.3,3.90,0.01)
chk("exp51 charcoal per kg bloom",49/11.1,4.41,0.01)
chk("exp52 charcoal per kg bloom",50/7.1,7.04,0.01)
chk("exp50 charcoal per kg compressed bloom",48/8.8,5.45,0.01)
chk("exp51 Fe in ore kg",31.8*0.48,15.26,0.01)
chk("exp51 bloom/Fe ceiling %",100*11.1/(31.8*0.48),72.7,0.1)
chk("exp52 Fe in ore kg",24*0.55,13.2,0.01)
chk("exp52 bloom/Fe ceiling %",100*7.1/(24*0.55),53.8,0.1)
# blast: furnace area
def area(d): return math.pi/4*d*d
chk("area 28.5 cm ID cm2",area(28.5),637.9,0.1)
chk("blast 1.2 L/min/cm2 on 28.5",1.2*area(28.5),765.5,0.5)
chk("blast 1.5 L/min/cm2 on 28.5",1.5*area(28.5),956.8,0.5)
for d in (25,30,35): print(f"  ID {d}: area {area(d):.1f} cm2; blast 0.6 {0.6*area(d):.0f}; 1.2 {1.2*area(d):.0f}; 1.5 {1.5*area(d):.0f} L/min")
chk("area 25",area(25),490.9,0.1); chk("area 30",area(30),706.9,0.1); chk("area 35",area(35),962.1,0.1)
# tuyere velocity 800 L/min through 2.5 cm ID
a_t=area(2.5)*1e-4; v=(800e-3/60)/a_t; chk("tuyere area cm2",area(2.5),4.909,0.001); chk("tuyere velocity m/s at 800 L/min",v,27.2,0.1)
chk("tuyere velocity 400 L/min via two 2.5 cm",(400e-3/60)/a_t,13.6,0.1)
# air for charcoal burn: exp 52 1.8 kg charcoal / 12 min
rate=1.8/12*60 # kg/h
carbon=rate*0.85; mol=carbon*1000/C
chk("charcoal rate kg/h",rate,9.0,0.001)
mol_O2_CO=mol/2; air_CO=mol_O2_CO*24.06/0.2095/1000/60*1000
mol_O2_CO2=mol; air_CO2=mol_O2_CO2*24.06/0.2095/1000/60*1000
chk("air L/min if all C burns to CO",air_CO,612,3)
chk("air L/min if all C burns to CO2",air_CO2,1224,6)
chk("air per g carbon to CO2 at 20 C, L",24.06/C/0.2095,9.56,0.01)
# bellows: wedge bellows volume = 1/2 W L h
V=0.5*0.40*0.60*0.25*1000; chk("wedge bellows displaced L (40x60 board, 25 cm gap)",V,30.0,0.001)
need=800/0.60; chk("nominal displacement L/min at 60% efficiency",need,1333.3,0.1)
chk("strokes/min of 30 L at 800 L/min delivered",need/V,44.4,0.1)
for h in (20,25,30):
    Vh=0.5*0.4*0.6*h/100*1000; print(f"  gap {h} cm: {Vh:.0f} L/stroke; strokes/min for 1333: {need/Vh:.1f}")
print("FAILS",fails); raise SystemExit(1 if fails else 0)
