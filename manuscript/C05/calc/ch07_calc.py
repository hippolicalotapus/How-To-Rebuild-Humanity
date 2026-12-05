# C05 ch07 gas arithmetic. Run: python3 -I ch07_calc.py
Ma, Mc, Ms, Mh = 28.96, 44.01, 64.07, 34.08
print("relative density CO2/SO2/H2S:", round(Mc/Ma,2), round(Ms/Ma,2), round(Mh/Ma,2))
for c in (0.04, 0.10, 0.15):
    print("mixture density excess at", c, ":", round(c*(Mc/Ma-1)*100,1), "%")
print("fill time t=C*V/q (h)")
for V,q in ((10,0.5),(30,0.5),(30,2),(60,5)):
    print(V,q,[round(C*V/q,2) for C in (0.03,0.04,0.10)])
print("Qv=q(1/C-1) m3/h; ACH in 30 m3")
for q in (0.5,2,5):
    for C in (0.01,0.04):
        Qv=q*(1/C-1); print(q,C,round(Qv,1),round(Qv/30,2))
print("pit: 3x3 m, inflow 1 m3/h, layer depth after t h:", [round(t*1/9,2) for t in (1,3,5.4)])
# lake/basin: depth = V/area
print("ppm->mg/m3 (25C) SO2 100:",round(100*Ms/24.45), " H2S 100:", round(100*Mh/24.45))
print("H2S 0.01% =", 0.01/100*1e6, "ppm; 0.000001% =", 1e-6/100*1e6, "ppm")
# room leakage: 30 m3 room, 0.5 ach infiltration
print("30 m3 room at 0.5 ach =",30*0.5,"m3/h; steady CO2 with q=0.5:", round(0.5/(0.5+15)*100,2),"%")
# acid rain dilution: pH 4 vs 5.6 [H+] ratio
print("[H+] ratio pH4 vs pH5.6:", round(10**(5.6-4),1))
