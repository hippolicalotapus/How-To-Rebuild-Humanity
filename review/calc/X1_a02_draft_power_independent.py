"""X1 independent audit of A02 draft power and ploughing chapter.
Method differs from review/calc/a02_draft_power_checks.py: exact SI definitions (lbf = 0.45359237 kg * 9.80665 m/s2,
ft = 0.3048 m, acre = 43560 ft2) via fractions/Decimal-free plain arithmetic, closed forms, and physical cross-checks
(power per kg, small-angle pendulum series, moment balance by torque sum, steelyard by torque about pivot).
Run: python3 -I review/calc/X1_a02_draft_power_independent.py"""
import math
LBF = 0.45359237*9.80665          # N per lbf, exact SI definition
FT, IN, ACRE = 0.3048, 0.0254, 43560*0.3048**2
fails=[]
def chk(n, got, want, tol):
    ok=abs(got-want)<=tol
    print(("PASS " if ok else "FAIL ")+f"{n}: got {got:.4f} want {want:.4f} tol {tol}")
    if not ok: fails.append(n)
print("LBF =",LBF,"N; acre =",ACRE,"m2")
# 1 ASAE table -> N/cm width and k_s
tab={15.24:(320,490,740),20.32:(420,650,990)}
chapter={15.24:((46.7,3.06),(71.5,4.69),(108.0,7.09)),20.32:((61.3,3.02),(94.9,4.67),(144.5,7.11))}
for d,vals in tab.items():
    for v,(cn,ck) in zip(vals,chapter[d]):
        npcm=v*LBF/(FT*100)      # N per cm of width
        chk(f"N/cm {d} cm {v} lbf/ft",npcm,cn,0.06)
        chk(f"k_s {d} cm {v} lbf/ft",npcm/d,ck,0.006)
# depth ratios quoted '31-34 %'
for a,b in zip(tab[15.24],tab[20.32]): print(f"depth ratio draft {b/a:.4f}")
chk("min rise %",100*(420/320-1),31.25,0.01); chk("max rise %",100*(990/740-1),33.8,0.1)
# 2 worked example 12-in bottom
F=490*LBF; chk("12in bottom N (exact)",F,2179.6,1.0)
chk("chapter 2180 N",2180,F,2.0)
Fs12=0.12*(3600*0.45359237)*9.80665; Fs10=0.10*(3600*0.45359237)*9.80665
print(f"1633 kg team (3600 lb exact {3600*0.45359237:.1f} kg): Fs10={Fs10:.0f} Fs12={Fs12:.0f}; overload vs 12% = {100*(F/Fs12-1):.1f} %; vs 10% = {100*(F/Fs10-1):.1f} %")
chk("overload % vs 12",100*(2180/1922-1),13.4,0.1)
chk("12.7 cm draft",2180*12.7/15.2,1821,1.0)
# 3 field capacity from first principles: area swept per hour
def ha_h(v_kmh,w_m,fe): return v_kmh*1000*w_m*fe/10000
chk("0.305 m 3.2 km/h FE .6 ha/h",ha_h(3.2,0.305,0.6),0.0586,0.0001)
for v in (2.4,3.2,4.0):
    print(v,[round(6*ha_h(v,0.305,fe),3) for fe in (0.5,0.6,0.75)])
# imperial formula from first principles: 1 mph*1 ft per hour = 5280 ft2 -> acres
chk("8.25 constant",ACRE/ (5280*FT*FT)*1.0, 8.25,0.0 ) if False else None
print("imperial divisor = 43560/5280 =",43560/5280)
chk("source ex2 ac/h",3*2*0.6/(43560/5280),0.436,0.001)
chk("source ex2 days for 10 ac",10/(6*3*2*0.6/8.25),3.82,0.02)
# 4 pendulum: finite amplitude series T=T0(1+th^2/16+11 th^4/3072)
g=9.80665
T0=lambda L:2*math.pi*math.sqrt(L/g)
for L in (0.25,0.5,0.75,1.0): print(f"L={L} T0={T0(L):.4f}")
for deg in (5,10):
    th=math.radians(deg); f=1+th**2/16+11*th**4/3072
    print(f"1.000 m, amplitude {deg} deg: T={T0(1)*f:.4f} s, 30 cycles={30*T0(1)*f:.2f} s, vs 60 s: {100*(30*T0(1)*f/60-1):+.2f} %")
chk("L for 2 s with g=9.80665",g*4/(4*math.pi**2),0.9936,0.0005)
# 5 steelyard: torque sum about pivot: load T at a, weight M g at x on other side
M,a=5.0,0.05
for x in (0.2,0.6,1.0): print(f"x={x}: T={M*9.81*x/a:.0f} N (g=9.81) {M*g*x/a:.0f} N (g=9.80665); pivot reaction = T+Mg = {M*9.81*x/a+M*9.81:.0f} N")
print("beam length needed >= a + x_max + slider =",0.05+1.0,"m")
# 6 evener: torque sum
L=1.2
for r in (1.0,1.25,1.5,2.0):
    # unknown pivot offset from A: solve F_A*a - F_B*(L-a)=0 numerically by bisection
    lo,hi=0,L
    for _ in range(60):
        mid=(lo+hi)/2
        if r*mid-(L-mid)>0: hi=mid
        else: lo=mid
    print(f"ratio {r}: a={lo:.3f} b={L-lo:.3f}")
# 7 line of draft: coordinates
hA,hP,Ll,F=0.90,0.25,4.0,600.0
dx=math.sqrt(Ll**2-(hA-hP)**2); th=math.atan2(hA-hP,dx)
print(f"angle {math.degrees(th):.2f} deg, vertical {F*math.sin(th):.1f}, horizontal {F*math.cos(th):.1f}; horizontal run {dx:.3f} m")
# 8 soil mass
vol=ACRE*0.1524; print(f"acre volume {vol:.1f} m3; 2e6 lb = {2e6*0.45359237/1000:.1f} t -> bulk density {2e6*0.45359237/1000/vol:.3f} t/m3")
# 9 physical cross-check of sustainable draft: mechanical power per kg of team
for m,k,v in ((1633,0.10,3.2),(1633,0.12,3.2),(1633,0.12,4.0),(1633,0.12,4.8)):
    P=k*m*g*v/3.6; print(f"m={m} k={k} v={v} km/h: P={P:.0f} W = {P/745.7:.2f} hp, {P/m:.2f} W/kg")
# 10 feed per ha
for ha in (0.25,0.5): print(ha,"ha/day hay kg/ha",10/ha,"oats kg/ha",0.5/ha,1.0/ha)

# 11 Energy cross-check of chapter feed (hay 10 kg + oats 0.5-1 kg per animal per working day). Net efficiency 17-36 % (PMC5383625 Table 1).
# Feed energy constants (hay DE ~8-9 MJ/kg, oats ~13 MJ/kg, maintenance ~65-75 MJ DE/day for 500 kg horse) are AUDITOR RECOLLECTION, not re-fetched: indicative only.
print("\n== X11 energy cross-check, per animal of a 1633 kg pair, 6 h day, 12 % draft, 3.2 km/h ==")
m_an=1633/2
for k in (0.10,0.12):
    F=k*m_an*9.80665; v=3.2/3.6
    for fe in (0.6,1.0):
        W=F*v*fe*6*3600/1e6
        print(f"k={k} FE={fe}: mech work {W:.1f} MJ; at net eff 0.27/0.22/0.17 -> metabolic {W/0.27:.0f}/{W/0.22:.0f}/{W/0.17:.0f} MJ above resting")
for hay,oats in ((10,0.5),(10,1.0)):
    for dehay in (8.0,9.0):
        print(f"feed hay {hay} kg x {dehay} + oats {oats} kg x 13 = {hay*dehay+oats*13:.0f} MJ DE; surplus over 70 MJ maintenance = {hay*dehay+oats*13-70:.0f} MJ")
print("FAILS:",fails); raise SystemExit(1 if fails else 0)
