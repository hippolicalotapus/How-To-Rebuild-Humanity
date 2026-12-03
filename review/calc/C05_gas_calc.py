# C05 Ch2 volcanic gas calculations. Run: python3 review/calc/C05_gas_calc.py
M={'air':28.96,'CO2':44.01,'SO2':64.07,'H2S':34.08}   # g/mol, standard values
R=8.314462; 
print("G1 relative density M/M_air and density kg/m3 at 15C,101.325kPa (ideal gas)")
T=288.15;P=101325
for k,m in M.items(): print(k,"rel %.3f"%(m/M['air']),"rho %.3f kg/m3"%(P*m/1000/(R*T)))
print("\nG2 ppm <-> % : 1% = 10000 ppm")
for p in (100,5000,30000,40000,70000,300000): print(p,"ppm =",p/1e4,"%")
print("\nG3 mixture density of CO2 in air at fraction f: rho=f*rhoCO2+(1-f)*rhoair")
rc=P*44.01/1000/(R*T);ra=P*28.96/1000/(R*T)
for f in (0.04,0.10,0.30,0.50,1.0): print(f,"%.3f kg/m3 (x air %.3f)"%(f*rc+(1-f)*ra,(f*rc+(1-f)*ra)/ra))
print("\nG4 sealed pit/room, CO2 inflow q m3/h into volume V, time to reach fraction C: t=C*V/q (ideal mixing, no ventilation)")
for V,q in ((30,0.5),(30,2),(10,0.5),(60,5)):
    print("V",V,"q",q,{C:round(C*V/q,2) for C in (0.04,0.10)},"h")
print("\nG5 ventilated well-mixed steady state: C=q/(q+Qv). Required Qv for C=0.5% (5000 ppm, ASSUMED comfort target) and C=4% (IDLH 40000 ppm)")
for q in (0.5,2,5):
    print("q",q,"Qv for 0.005:",round(q*(1/0.005-1),1),"m3/h ; for 0.04:",round(q*(1/0.04-1),1),"m3/h")
print("\nG6 air changes per hour = Qv/V needed, V=30:",[round(q*(1/0.005-1)/30,1) for q in (0.5,2,5)])
print("\nG7 ppm->mg/m3 at 25C: mg/m3=ppm*M/24.45")
for k,p in (('SO2',100),('H2S',100),('CO2',40000)): print(k,p,"ppm =",round(p*M[k]/24.45,1),"mg/m3")
print("\nG8 depth of pooled layer: volume of depression V_d (m3) filled by gas at rate q: depth = V/area; e.g. pit 3x3 m, 1.2 m deep =",3*3*1.2,"m3; child head height 0.6 m, standing adult 1.7 m")
print("pit 9 m2 gas inflow 1 m3/h fills to 0.6 m (5.4 m3) in",5.4/1,"h")
