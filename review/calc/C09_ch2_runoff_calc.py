"""C09 Ch2 calculations: rain gauge, rational method, Kirpich, CN runoff, trigger rain, travel time. Run: python3 C09_ch2_runoff_calc.py"""
import math
def p(*a): print(*a)

# --- N1 NEH 630 Ch10 worked example reproduction: CN 74, P 4.3 in -> S 3.51 in, Q 1.82 in
def S_in(cn): return 1000/cn-10
def Q_in(P,cn):
    S=S_in(cn); Ia=0.2*S
    return 0 if P<=Ia else (P-Ia)**2/(P+0.8*S)
assert round(S_in(74),2)==3.51 and round(Q_in(4.3,74),2)==1.82
assert round(Q_in(4.3,55),2)==0.65 and round(Q_in(4.3,88),2)==3.01   # NEH Ex 10-2
assert round(Q_in(5.1,73),2)==2.36                                   # NEH Ex 10-4
p("N1 NEH examples 10-1, 10-2, 10-4 reproduced: S=3.51, Q=1.82; 0.65; 3.01; 2.36 in")

# --- SI form
def S_mm(cn): return 25400/cn-254
def Q_mm(P,cn):
    S=S_mm(cn); Ia=0.2*S
    return 0.0 if P<=Ia else (P-Ia)**2/(P+0.8*S)
assert abs(Q_mm(4.3*25.4,74)-1.82*25.4)<0.05
p("N2 SI form check: P=109.22 mm CN74 -> Q=%.2f mm (=%.3f in)"%(Q_mm(109.22,74),Q_mm(109.22,74)/25.4))

p("\nTable CN1: runoff depth Q (mm) for rain P (rows) and CN (cols); '-' none; Ia=0.2S")
cns=[60,70,80,90,98]
p("P mm | "+" | ".join("CN%d"%c for c in cns))
for P in [25,50,75,100,150]:
    p("%4d | "%P+" | ".join(("%.1f"%Q_mm(P,c) if Q_mm(P,c)>0 else "-") for c in cns))
p("S and Ia (mm): "+"; ".join("CN%d S=%.1f Ia=%.1f"%(c,S_mm(c),0.2*S_mm(c)) for c in cns))

# --- Trigger rain: P needed for runoff depth Q
def P_for_Q(Q,cn):
    S=S_mm(cn); return 0.2*S+0.5*Q+0.5*math.sqrt(Q*Q+4*S*Q)
for cn in cns:
    for Q in (5,10,20):
        P=P_for_Q(Q,cn); assert abs(Q_mm(P,cn)-Q)<1e-9
p("\nTable TR1: rainfall P (mm) needed to produce runoff Q (inverse check by forward formula)")
p("Q mm | "+" | ".join("CN%d"%c for c in cns))
for Q in (5,10,20,40):
    p("%4d | "%Q+" | ".join("%.1f"%P_for_Q(Q,c) for c in cns))

# --- Volume: 1 mm over 1 ha = 10 m3
A_ha=100; Q=Q_mm(75,80)
p("\nV1 100 ha, CN80, P=75 mm: Q=%.2f mm; volume=%.0f m3 (=Q*A*10)"%(Q,Q*A_ha*10))

# --- Rational method Q = C i A /360 (i mm/h, A ha -> m3/s)
def rat(C,i,A): return C*i*A/360
p("\nR1 C=0.35 i=50 mm/h A=40 ha: Q=%.3f m3/s"%rat(0.35,50,40))
p("Table RM1: Q m3/s for A=40 ha, rows C, cols i mm/h")
iv=[20,40,60,80]
p("C | "+" | ".join(str(i) for i in iv))
for C in (0.15,0.35,0.60,0.90):
    p("%.2f | "%C+" | ".join("%.2f"%rat(C,i,40) for i in iv))
# mixed catchment weighted C
parts=[(30,0.20),(8,0.35),(2,0.90)]
Ctot=sum(a*c for a,c in parts)/sum(a for a,c in parts)
p("R2 weighted C: 30 ha x0.20 + 8 ha x0.35 + 2 ha x0.90 -> %.3f over 40 ha; Q at 50 mm/h=%.3f"%(Ctot,rat(Ctot,50,40)))

# --- Kirpich Tc (min) = 0.0195 L^0.77 S^-0.385
def kirp(L,S): return 0.0195*L**0.77*S**-0.385
p("\nK1 L=2000 m S=0.02: Tc=%.1f min"%kirp(2000,0.02))
p("Table K2: Tc min; rows L m, cols S")
Sv=[0.005,0.01,0.02,0.05]
p("L | "+" | ".join(str(s) for s in Sv))
for L in (500,1000,2000,5000):
    p("%d | "%L+" | ".join("%.1f"%kirp(L,s) for s in Sv))
p("K3 slope of path: drop 40 m over 2000 m -> S=%.3f"%(40/2000))

# --- Rain gauge
def mL_per_mm(d_cm): return math.pi*(d_cm/2)**2/10  # cm2 -> 1 mm = 0.1 cm depth -> cm3=mL
p("\nG1 straight can d=10 cm: 1 mm rain = %.2f mL; 25 mm = %.1f mL"%(mL_per_mm(10),25*mL_per_mm(10)))
Dc,Dt=20.0,6.0
ratio=(Dc/Dt)**2
p("G2 funnel collector %.0f cm, tube %.0f cm: ratio=%.2f; 1 mm rain = %.2f mm in tube; tube 100 mm reads %.1f mm rain"%(Dc,Dt,ratio,ratio,100/ratio))
p("G3 intensity: 22 mm in 30 min = %.1f mm/h; 12 mm in 15 min = %.1f mm/h"%(22/0.5,12/0.25))

# --- Manning reach (Ch1 section 8.4) trapezoid b=8, z=2, n=0.035, S=0.001
def trap(y,b=8,z=2,n=0.035,S=0.001):
    A=(b+z*y)*y; P=b+2*y*math.sqrt(1+z*z); R=A/P; v=R**(2/3)*S**.5/n; return A,P,R,v,v*A,b+2*z*y
A,P,R,v,Qf,T=trap(2.0)
p("\nM1 y=2: A=%.2f P=%.2f R=%.3f v=%.3f Q=%.2f T=%.1f"%(A,P,R,v,Qf,T))
dy=0.01; Qa=trap(2+dy)[4]; Qb=trap(2-dy)[4]; dQdy=(Qa-Qb)/(2*dy)
c=dQdy/T
p("W1 kinematic wave celerity c=dQ/dA=(dQ/dy)/T=%.2f m/s vs v=%.2f -> ratio %.2f (wide rectangle limit 5/3=%.2f)"%(c,v,c/v,5/3))
for Lkm in (5,12,30):
    p("W2 reach %d km: time at v=%.2f: %.2f h; at c=%.2f: %.2f h"%(Lkm,v,Lkm*1000/v/3600,c,Lkm*1000/c/3600))

# --- Worked chain: catchment 40 ha, L=2000 m S=0.02, C 0.35, CN 80
Tc=kirp(2000,0.02)
p("\nCH1 chain: Tc=%.1f min; if rain is 25 mm in Tc -> i=%.1f mm/h; Q=%.2f m3/s"%(Tc,25/(Tc/60),rat(0.35,25/(Tc/60),40)))
