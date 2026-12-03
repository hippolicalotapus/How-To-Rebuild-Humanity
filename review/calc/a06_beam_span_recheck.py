"""A06 Ch1 s7 independent re-run of span tables. Assumptions from Vol06 s7.1:
w_total 3.0 kPa, Fb 5 MPa, E 6000 MPa, deflection L/240, simple span, uniform load.
Also adds shear (Fv assumed 0.5 MPa, UNVERIFIED) and self-weight ignored (inside 3.0 kPa).
Run: python3 review/calc/a06_beam_span_recheck.py"""
from math import sqrt, pi
Fb=5.0; E=6000.0; Fv=0.5; q=3.0  # MPa, MPa, MPa(assumed), kPa
def spans(b,d,trib):
    w=q*trib  # kN/m = N/mm
    S=b*d*d/6; I=b*d**3/12
    Lm=sqrt(8*Fb*S/w)           # mm (N/mm -> w N/mm)
    Ld=(384*E*I/(5*240*w))**0.5 if False else (384*E*I/(5*240*w))**(1/3)
    # shear: V=wL/2 ; tau=1.5V/(bd) <=Fv -> L=4*Fv*b*d/(3w)
    Ls=4*Fv*b*d/(3*w)
    return Lm/1000,Ld/1000,Ls/1000
print("Joists (trib = spacing)")
for b,d in [(38,184),(38,235),(38,286),(89,235),(140,184),(140,235)]:
    row=[]
    for s in (0.4,0.6,1.0):
        m,dd,sh=spans(b,d,s); row.append(f"{min(m,dd,sh):.2f}(M{m:.2f}/D{dd:.2f}/V{sh:.2f})")
    print(b,d,row)
print("Beams trib 1.8, 2.4")
for b,d in [(140,184),(140,235),(184,235),(184,286),(235,286),(235,337)]:
    row=[]
    for t in (1.8,2.4):
        m,dd,sh=spans(b,d,t); row.append(f"{min(m,dd,sh):.2f}(M{m:.2f}/D{dd:.2f}/V{sh:.2f})")
    print(b,d,row)
print("sqrt scaling 184x286 W=2.0:",4.3*sqrt(1.8/2.0), "direct:",spans(184,286,2.0)[0])
print("Round, small-end diameter, trib 1,2,3 (section as circle, no taper)")
for D in (200,250,300,350):
    S=pi*D**3/32; I=pi*D**4/64; row=[]
    for t in (1,2,3):
        w=q*t; Lm=sqrt(8*Fb*S/w)/1000; Ld=(384*E*I/(5*240*w))**(1/3)/1000
        Ls=(4*Fv*(pi*D*D/4)/(3*w))/1000
        row.append(f"{min(Lm,Ld,Ls):.2f}(M{Lm:.2f}/D{Ld:.2f}/V{Ls:.2f})")
    print(D,row)
print("7.7 test: W=5.4*3.0=",5.4*3.0,"0.6W=",0.6*16.2,"limit L/120 mm=",3000/120)
# midspan point load P gives same deflection as UDL W: PL^3/(48EI) = 5WL^3/(384EI) -> P=5W/8=0.625W
print("equiv point load factor 5/8 =",5/8)
print("footing 18kN/100kPa =",18/100,"m2; side",sqrt(0.18))
print("post load 4x4 at 3kPa =",4*4*3.0,"kN")
print("sod rafters: sqrt(3/6)=",sqrt(3/6),"span reduction",1-sqrt(3/6))
# 7.8 checks
for name,tab,f in [("joist 4.0m",5.3,1),("rafter",3.0*0.9,1)]:
    print(name,tab*0.8)
print("crossgrain 1.5MPa: 14,18,23cm ->",[round(1.5*s*s*100/1000,1) for s in (14,18,23)],"kN (area cm2*100mm2/cm2*MPa/1000)")

print("\n--- extras for chapter ---")
psi=0.006894757
print("Sitka spruce clear 12%% (OSU ext. quoting Wood Handbook 1999): MOR %.1f MPa, MOE %.2f GPa, shear// %.2f MPa"%(10200*psi,1570000*psi/1000,1150*psi))
print("Fb ratio 5/MOR=%.3f ; E ratio 6000/MOE=%.2f ; Fv ratio 0.5/shear=%.3f"%(5/(10200*psi),6000/(1570000*psi),0.5/(1150*psi)))
# K = L*sqrt(W): bending-limited span (m) at 1 m trib, q=3.0
print("K constants (m*sqrt(m)) bending-limited, L=K/sqrt(W):")
for b,d in [(38,184),(38,235),(38,286),(89,235),(140,184),(140,235),(184,235),(184,286),(235,286),(235,337),(75,150),(75,200),(100,200),(150,200)]:
    S=b*d*d/6; K=sqrt(8*Fb*S/q)/1000; print(b,d,"S=%.0f cm3"%(S/1000),"K=%.2f"%K,"80%%: %.2f"%(0.8*K))
# rafters
for b,d,s,qq in [(75,150,.6,3.0),(75,200,.6,3.0),(100,200,.4,6.0)]:
    S=b*d*d/6; w=qq*s; print("rafter",b,d,s,qq,"bending span %.2f m"%(sqrt(8*Fb*S/w)/1000))
# required depth: d = sqrt(6M/(Fb b)), M=wL^2/8, L m, w kN/m
print("required depth (mm) b=140, Fb=5, q=3.0 kPa, trib W; then 80% rule applied by using L/0.8:")
for L in (2.0,3.0,4.0,5.0):
    row=[]
    for W in (1.0,1.8,2.4):
        Le=L/0.8; M=q*W*Le**2/8*1e6  # N*mm (kN*m->N*mm 1e6)
        d=sqrt(6*M/(Fb*140)); row.append(round(d))
    print("L",L,row)
# test load and 5/8
P=5/8*16.2; print("exact equivalent point load 5W/8 = %.2f kN (vs 0.6W=%.2f)"%(P,0.6*16.2))
# deflection at design load for 140x235 at 4.24m? check 7.8 joist deflection
b,d=140,235; L=4000; w=q*0.6; I=b*d**3/12
print("7.8 joist 140x235 L=4.0 @0.6: M-stress %.2f MPa, defl %.1f mm, L/240=%.1f"%((w*L*L/8)/(b*d*d/6),5*w*L**4/(384*E*I),L/240))
