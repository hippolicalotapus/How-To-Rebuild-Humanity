# C05 Ch1 ashfall calculations. Run: python3 review/calc/C05_ashfall_calc.py
g=9.80665
def kpa(rho,h_m): return rho*g*h_m/1000
print("T1 load kPa = rho*g*h/1000 ; kg/m2 = rho*h")
dens=[400,700,1000,1300,1600]
print("h_mm  kg/m2 at rho "+str(dens)+" | kPa")
for h in (10,25,50,100,150,200,300):
    print(h,[round(r*h/1000,1) for r in dens],[round(kpa(r,h/1000),2) for r in dens])
print("\nT2 wet densities 800..2000, kPa")
wd=[800,1200,1500,1800,2000]
for h in (10,25,50,100,150,200,300):
    print(h,[round(kpa(r,h/1000),2) for r in wd])
print("\nT3 thickness (mm) that reaches a target load P: h=P/(rho g)")
for P in (1000,2000,3000,7500):
    print(P,"Pa",{r:round(P/(r*g)*1000) for r in (400,700,1000,1300,1600,1500,1800,2000)})
print("\nW1 worked: dry 1000 kg/m3, 100 mm ->",round(kpa(1000,.1),3),"kPa; wetted to 1800 ->",round(kpa(1800,.1),3),"kPa; ratio",1800/1000)
print("W2 tray: ash 0.80 kg caught on 0.25 m2 ->",0.80/0.25,"kg/m2 =",round(0.80/0.25*g/1000,4),"kPa")
print("W3 deposition 20 mm/h, rho 1000: time to 2 kPa =",round(2000/(1000*g)*1000/20,2),"h; rho 1500 wet:",round(2000/(1500*g)*1000/20,2),"h")
print("W4 Pinatubo/Castillejos: 200 mm x ~1500 kg/m3 =",round(kpa(1500,.2),2),"kPa (paper says about 3 kPa)")
print("W5 Spence mean-resistance classes 2 and 7 kPa -> thickness at 1000:",round(2000/(1000*g)*1000),round(7000/(1000*g)*1000),"mm")
print("\nS Stokes settling v=(rp-rw) g d^2/(18 mu); rp 2600 ASSUMED, mu 1.0e-3 Pa s, rw 1000")
for d_um in (50,20,10,5,2,1):
    d=d_um*1e-6; v=(2600-1000)*g*d*d/(18*1.0e-3)
    Re=1000*v*d/1.0e-3
    print(d_um,"um v=%.3e m/s = %.4g m/h ; time to fall 0.5 m = %.3g h ; Re=%.2e"%(v,v*3600,0.5/(v*3600),Re))
print("\nL Clearing labour: roof 80 m2 plan, 100 mm, rho 1000")
A=80; h=.1; vol=A*h; m=vol*1000
print("volume m3",vol,"mass kg",m,"mass if wet 1800:",vol*1800)
for rate in (0.5,1.0,2.0):
    print("rate m3/person-h",rate,"-> person-hours",vol/rate)
print("slope-length: pitched roof 30deg, plan 80 m2 -> sloped area",round(80/ (3**.5/2),1))
print("heap: 8 m3 ash piled bulk 1.3x? (ASSUMED) ",8*1.3,"m3")
print("\nM Mask: N95 disposable 8 h label; none computed")
