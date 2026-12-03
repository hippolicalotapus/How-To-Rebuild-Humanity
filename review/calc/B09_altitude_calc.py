"""B09 Ch1 calculations: ISA pressure, inspired PO2, boiling point (IF97 Region 4), hypsometer, lapse, ascent plan, fuel.
Run: python3 review/calc/B09_altitude_calc.py   (stdlib only)"""
import math
P0=101325.0; T0=288.15; L=0.0065; g=9.80665; R=287.053
EXP=g/(R*L)            # 5.2559
def p_isa(h): return P0*(1-L*h/T0)**EXP          # Pa, troposphere h<11000 m
def h_from_p(p): return T0/L*(1-(p/P0)**(1/EXP))
# Saturation pressure: IAPWS-IF97 Region 4 equation (coefficients entered from recall; verified by the
# checks below: 373.15 K must give 101.325 kPa within 0.1% and 0.01 C; 1981 m ~93.1 C vs published table).
n=[0.11670521452767e4,-0.72421316703206e6,-0.17073846940092e2,0.12020824702470e5,-0.32325550322333e7,
   0.14915108613530e2,-0.48232657361591e4,0.40511340542057e6,-0.23855557567849,0.65017534844798e3]
def pv(t):
    T=t+273.15; th=T+n[8]/(T-n[9])
    a=th*th+n[0]*th+n[1]; b=n[2]*th*th+n[3]*th+n[4]; c=n[5]*th*th+n[6]*th+n[7]
    return (2*c/(-b+math.sqrt(b*b-4*a*c)))**4*1e6   # Pa
def tb(p_pa):
    lo,hi=0.0,200.0
    for _ in range(80):
        m=(lo+hi)/2
        if pv(m)<p_pa: lo=m
        else: hi=m
    return (lo+hi)/2
PH2O=6266.0   # Pa, water vapour at 37 C (47 mmHg)
def pio2(h): return 0.2095*(p_isa(h)-PH2O)
print("EXPONENT",round(EXP,4))
print("CHECK IF97 at 100 C ->",round(pv(100)/1000,3),"kPa (ref 101.325); tb(101325)=",round(tb(101325),2))
print("CHECK ISA 2000 m",round(p_isa(2000)/1000,2),"kPa (ISA table 79.50); 5000 m",round(p_isa(5000)/1000,2),"(ISA 54.05)")
print("\nTABLE 1 h_m, P_kPa, %sea, boil_C, pIO2_kPa, %sea_pIO2, dT_vs_sea_K(lapse)")
base=pio2(0)
for h in [0,500,1000,1400,1500,2000,2500,3000,3500,4000,4500,5000]:
    p=p_isa(h)
    print(h,round(p/1000,1),round(100*p/P0),round(tb(p),1),round(pio2(h)/1000,1),round(100*pio2(h)/base),round(-L*h,1))
print("\nCompare engineeringtoolbox (not ISA-identical): 1981 m 93.1 C; 2438 m 91.6; 3048 m 89.6; 4267 m 85.6; 5486 m 81.8")
for h in [1981,2438,3048,4267,5486]: print(h, round(tb(p_isa(h)),1))
print("\nEX hypsometer: boil at 91.0 C ->P,h")
p=pv(91.0); print(round(p/1000,2),"kPa",round(h_from_p(p)))
print("sensitivity: +/-1 kPa weather at 2500 m ->dh m:",round(h_from_p(p_isa(2500)-1000)-2500),round(h_from_p(p_isa(2500)+1000)-2500)," dTb per kPa K:",round(tb(p_isa(2500)+500)-tb(p_isa(2500)-500),2))
print("thermometer 1 K error -> altitude m:",round(h_from_p(pv(tb(p_isa(2500))+1))-2500))
print("\nEX fuel: heat 1 kg water 5 C -> boil. c=4.186 kJ/kgK")
for h in [0,3000]:
    t=tb(p_isa(h)); print(h,round(t,1),round(4.186*(t-5)),"kJ")
print("\nEX pressure cooker: gauge 100 kPa on top of ambient")
for h in [0,3000]:
    pa=p_isa(h)+100000; print(h,round(pa/1000,1),"kPa abs ->",round(tb(pa),1),"C")
print("\nEX ascent: sleep 1400 -> 3600 m. Rule(CDC Yellow Book): not <1200->>2750 in a day; above 3000 m <=500 m/night; extra night per 1000 m gain")
nights=[1400,2700]; h=2700
while h<3600: h=min(h+500,3600); nights.append(h)
print(nights,"nights above start:",len(nights)-1,"; rest nights = floor(gain/1000)=",(3600-1400)//1000,"; total nights",len(nights)-1+(3600-1400)//1000)
print("\nEX lapse: valley 1400 m day 18 C -> 3000 m:",round(18-L*1600,1),"C")
print("water vapour check",round(0.2095*(P0-PH2O)/1000,1),"kPa sea level pIO2")
print("\nEX cooking time factor (ASSUMPTION Q10=2): factor=2**((100-Tb)/10)")
for h in [1000,1500,2000,2500,3000,3500,4000]:
    t=tb(p_isa(h)); print(h,round(t,1),round(2**((100-t)/10),2))
print("\nEX Tw/hypsometer table: boil C -> altitude m")
for t in [99,98,97,96,95,94,93,92,91,90,89,88,87,86,85]:
    print(t,round(h_from_p(pv(t))))
print("\nEX sea-level pressure change rate near 1400 m kPa per 100 m:",round((p_isa(1400)-p_isa(1500))/1000,2),"; at 0:",round((p_isa(0)-p_isa(100))/1000,2))
