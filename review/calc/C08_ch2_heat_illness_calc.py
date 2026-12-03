"""C08 Ch2: wet-bulb, body heat balance, immersion cooling, cooling-room crowd load.
Run: python3 review/calc/C08_ch2_heat_illness_calc.py
SRC inputs: Stull (2011) formula coefficients (from memory, see cross-check below), Vecellio et al. 2022 thresholds (read 2026-12-04).
ASSUMED inputs are planning values, not measurements."""
import math
def stull(T,RH):
    return (T*math.atan(0.151977*(RH+8.313659)**0.5)+math.atan(T+RH)-math.atan(RH-1.676331)
            +0.00391838*RH**1.5*math.atan(0.023101*RH)-4.686035)
# independent check: psychrometric equation, Magnus saturation vapour pressure, P=101.325 kPa
def es(T): return 0.61094*math.exp(17.625*T/(T+243.04))   # kPa
def psy_wb(T,RH,P=101.325):
    e=RH/100*es(T); A=0.000662*P   # psychrometer constant, ventilated, per K (assumed standard value)
    lo,hi=-20.0,T
    for _ in range(60):
        m=(lo+hi)/2
        if es(m)-A*(T-m)>e: hi=m
        else: lo=m
    return (lo+hi)/2
print("Table 1 wet-bulb (C): Stull | psychrometric | difference")
worst=0
for T in (30,35,40,45,50):
    row=[]
    for RH in (20,30,40,50,60,70,80,90):
        a,b=stull(T,RH),psy_wb(T,RH); worst=max(worst,abs(a-b)); row.append(f"{a:5.1f}/{b:5.1f}")
    print(T,"  ".join(row))
print("RH columns 20,30,40,50,60,70,80,90 ; worst |Stull-psychro| =",round(worst,2),"K")
assert worst<1.0
assert abs(stull(20,50)-13.7)<0.2   # published example in Stull 2011 abstract-level value ~13.7 C (from memory)
print("\nStull-only wet-bulb table (rows T, cols RH)")
for T in (30,32,34,36,38,40,42,44,46,48,50):
    print(T,[round(stull(T,RH),1) for RH in (10,20,30,40,50,60,70,80,90)])
# ---- body heat balance (ASSUMED) ----
met=58.2; BSA=1.8; M=met*BSA    # W; 1 met = 58.2 W/m2 (assumed, ISO/ASHRAE value from memory)
Lv=2.43e6                        # J/kg at ~30 C (assumed)
print("\nResting metabolic heat W:",round(M,1))
for work,mult in (("rest",1.0),("light walk",2.0),("moderate",3.0)):
    q=M*mult; ev=q*3600/Lv; print(f"{work}: {q:.0f} W  -> sweat that must evaporate {ev:.2f} kg/h (if all heat lost by evaporation)")
# ---- immersion cooling ----
m=70; c=3470  # J/kg/K body (assumed typical)
for dT in (1,2,3): print(f"cool 70 kg body by {dT} K needs {m*c*dT/1000:.0f} kJ")
for rate in (0.05,0.1,0.15,0.2):
    print(f"cooling rate {rate} K/min -> {m*c*rate/60:.0f} W removed")
V=150; cw=4186
bath_cap=V*cw*5/1000; print("150 L bath, 10->15 C absorbs",round(bath_cap),"kJ")
body_kJ=m*c*3/1000
print("body 41->38 C releases",round(body_kJ),"kJ; bath rises by",round(body_kJ*1000/(V*cw),2),"K")
ice=body_kJ/ (334+4.186*10) ; print("ice (0 C -> melts and warms to 10 C) to absorb same heat:",round(ice,2),"kg")
# ---- cooling room occupant load ----
q_p=105  # W per seated person (assumed)
rho,cp=1.2,1005
print("\nOccupants N, required airflow m3/h and ACH for dT=2 K and 3 K rise above supply; room 6x5x2.8 =84 m3")
Vr=6*5*2.8
for N in (5,10,20,30):
    Q=N*q_p
    for dT in (2,3):
        flow=Q/(rho*cp*dT)*3600
        print(f"N={N} Q={Q} W dT={dT}: {flow:.0f} m3/h = {flow/Vr:.1f} ACH")
# closed room warming rate of air only (no mass) for 20 people
N=20; Q=N*q_p; print("air-only warm-up for N=20:",round(Q/(rho*cp*Vr)*60,1),"K/min (upper bound, ignores walls)")
# sealed room with wall mass: effective 5000 kJ/K assumed
Cm=5.0e6  # J/K ASSUMED effective capacity
print("with effective 5000 kJ/K mass, N=20 warms",round(Q/Cm*3600,2),"K/h")
# ---- area per person ----
print("\nfloor area at 3.5 m2/person (assumed from memory of Sphere guidance):", [(a,int(a//3.5)) for a in (20,30,60)])
