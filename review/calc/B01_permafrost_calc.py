"""B01 Ch2 permafrost calculations. Run: python3 review/calc/B01_permafrost_calc.py"""
from math import sqrt, pi
L = 3.35e5          # J/kg latent heat of fusion (Xie & Gough 2013)
DAY = 86400.0

def stefan(k, F, w, rho_d):
    """Thaw depth m. k W/mK, F degC*days, w gravimetric (decimal), rho_d dry density kg/m3."""
    QL = L * w * rho_d
    return sqrt(2 * k * F * DAY / QL)

def insulated(k, R, dT, days, w, rho_d):
    """Quasi-steady thaw depth under insulation RSI R (m2K/W), constant dT (K) over days."""
    QL = L * w * rho_d
    t = days * DAY
    return -k * R + sqrt((k * R) ** 2 + 2 * k * dT * t / QL)

print("== 8.1 Stefan, worked example k=1.5 F=1500 w=0.25 rho_d=1400")
QL = L*0.25*1400
print("QL J/m3 =", QL, " x m =", round(stefan(1.5,1500,0.25,1400),3))
print("== Table: x (m) for k=1.5 rho_d=1400")
Fs=[500,1000,1500,2000,3000]; ws=[0.15,0.20,0.25,0.30,0.40]
print("w\\F", Fs)
for w in ws: print(w,[round(stefan(1.5,F,w,1400),2) for F in Fs])
print("== 8.2 heated floor on bare ground: dT=18 K, 365 d")
print("F =",18*365,"degC d; x =",round(stefan(1.5,18*365,0.25,1400),2))
print("== Table: insulated, dT=18K, one year, k=1.5 w=0.25 rho_d=1400")
for R in [0,1,2,3.3,5,6.7]:
    print(R, round(insulated(1.5,R,18,365,0.25,1400),2))
print("insulation RSI check: 0.150 m/0.03 W/mK =",0.150/0.03," ; 0.100/0.035=",round(0.1/0.035,2))
print("== 8.3 settlement s=e*H")
for e in [0.2,0.35,0.5]:
    print(e,[round(e*H,2) for H in [0.5,1,2,3]])
print("== 8.4 adfreeze geometry d=0.25 m, Le=3 m")
A=pi*0.25*3; print("A m2 =",round(A,3)," kN per 10 kPa =",round(A*10,1))
for d,Le in [(0.15,2),(0.20,3),(0.25,3),(0.30,4)]:
    print(d,Le,round(pi*d*Le,3), round(pi*d*Le*10,1))
print("== 8.5 ice expansion 9% : 1 m3 water ->", round(1/0.917,3), "m3 ice (rho_ice 917)")
