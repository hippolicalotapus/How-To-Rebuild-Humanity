"""A04 heat-treatment budget checks (leaf-spring chisel blank). Run: python3 review/calc/a04_heat_treat_checks.py
Sourced inputs: cp carbon steel 0.49 kJ/kg K (EngineeringToolbox, consulted 2026-12-03);
1:1 oil rule 1 gal oil per 1 lb parts, ~38 C rise, oil cp 0.45 cal/g C, steel 0.17 cal/g C (Thermal Processing, 'Revisiting the 1:1 Rule', consulted 2026-12-03);
air-dry wood 15.5 MJ/kg gross (FAO T0269E Table 2, consulted 2026-12-03).
ASSUMPTIONS (unverified): steel density 7.85 g/cm3; oil density 0.90 kg/L; charcoal LHV 25/29/32 MJ/kg; forge efficiency 5/10 %."""
import sys
fails=0
def chk(n,g,w,t):
    global fails
    ok=abs(g-w)<=t
    print(("PASS " if ok else "FAIL ")+f"{n}: got {g:.5g}, want {w:.5g} +/- {t}")
    if not ok: fails+=1
CP=0.49; RHO=7.85
# blank 25 x 7 mm x 200 mm
vol=2.5*0.7*20; chk("blank volume cm3",vol,35.0,1e-9)
m=vol*RHO/1000; chk("blank mass kg",m,0.27475,1e-5)
Q_full=m*CP*(800-20); chk("heat full blank to 800C kJ",Q_full,105.0,0.1)
m_front=2.5*0.7*4*RHO/1000; chk("front 4 cm mass kg",m_front,0.05495,1e-5)
Q_front=m_front*CP*(800-20); chk("heat front 4 cm to 800C kJ",Q_front,21.0,0.1)
# fuel
for lhv in (25,29,32):
    for eff in (0.05,0.10):
        kg=Q_full*1e-3/(eff*lhv)
        print(f"  fuel full blank LHV {lhv} eff {eff:.0%}: {kg*1000:.0f} g charcoal")
chk("fuel full blank, 29 MJ/kg, 5%, g",Q_full/1000/(0.05*29)*1000,72.4,0.1)
chk("fuel full blank, 29 MJ/kg, 10%, g",Q_full/1000/(0.10*29)*1000,36.2,0.1)
# oil rule
GAL=3.78541; LB=0.45359237
perkg=GAL/LB; chk("1 gal/lb in L/kg",perkg,8.345,0.01)
chk("oil volume for full blank at 1:1, L",m*perkg,2.293,0.005)
# source consistency: 1 lb steel (cp 0.17 cal/g C), 8.3 lb/gal oil (0.45): rise for steel drop dS
dS=38/(0.17/(8.3*0.45)); chk("steel temperature drop implied by 38 C rise, C",dS,835,1)
# my own sensible-heat estimate, cp 0.49, 800->70 C, oil 0.90 kg/L, cp_oil 0.45 cal/g C =1.884 kJ/kgK
CPO=0.45*4.184
def rise(ms,Loil,dS=800-70): return ms*CP*dS/(Loil*0.90*CPO)
chk("rise 1 lb steel in 1 gal, sensible only, C",rise(LB,GAL),25.3,0.1)
print("  front-4cm quench (55 g) bath rise per quench, C, by oil litres:")
for L in (1,2,3,5): print(f"   {L} L: {rise(m_front,L):.1f} C; quenches to rise 20 C: {20/rise(m_front,L):.1f}")
chk("rise front 55 g in 2 L",rise(m_front,2),5.8,0.05)
chk("quenches to +20 C, 2 L",20/rise(m_front,2),3.45,0.02)
chk("rise full blank 2.293 L at 1:1",rise(m,m*perkg),25.3,0.1)
# temper: Q to bring 55 g edge region from 20 to 260
chk("heat 55 g to 260 C kJ",m_front*CP*240,6.46,0.02)
print("ALL PASS" if not fails else f"{fails} FAIL"); sys.exit(1 if fails else 0)
