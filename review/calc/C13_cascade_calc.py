"""C13 Ch1 calculations: coincidence, chains, common cause, shared reserves, dependency order.
Run: python3 C13_cascade_calc.py   (all inputs marked ASSUMED are illustrative, not data)"""
import math
from datetime import datetime
def ok(a,b,tol=1e-9): assert abs(a-b)<=tol*max(1,abs(b)),(a,b)

print("== T1 coincidence of independent events: rate = l1*l2*(d1+d2)")
l1,d1=1.0,3/365   # ASSUMED outage: 1/yr, 3 days
l2,d2=0.3,5/365   # ASSUMED severe cold spell: 0.3/yr, 5 days
r=l1*l2*(d1+d2); print(f" independent overlap rate {r:.6f}/yr = once in {1/r:.0f} yr"); ok(r,0.0065753,1e-3)
p=0.2             # ASSUMED P(outage during cold spell)
rc=l2*p; print(f" correlated rate {rc:.4f}/yr = once in {1/rc:.1f} yr; ratio {rc/r:.1f}x"); ok(rc,0.06)
print(f" P(at least one in 10 yr) indep {1-math.exp(-10*r):.3f}, correlated {1-math.exp(-10*rc):.3f}")

print("== T2 series/parallel availability")
a=[0.9995,0.999,0.998,0.9995]  # ASSUMED grid, pump, treatment, pipes
s=math.prod(a); print(f" series chain A={s:.5f}, unavailable {(1-s)*365:.2f} d/yr"); ok(s,0.99600,1e-3)
Q=0.05; ind=Q*Q; print(f" two backups Q=0.05 each, independent: {ind:.5f}")
for beta in (0.05,0.10,0.20):
    q=beta*Q+((1-beta)*Q)**2; print(f" beta={beta:.2f}: Q_sys~{q:.5f} ({q/ind:.1f}x worse)")
ok(0.10*Q+(0.9*Q)**2,0.007025)

print("== T3 heat load and wood reserve (UA ASSUMED 250 W/K, Tin 18 C, 9 MJ/kg delivered, 1500 kg)")
UA=250.0; Tin=18; eff_MJ=9.0; R=1500
for To in (0,-10,-20,-30,-40):
    P=UA*(Tin-To); MJd=P*86400/1e6; kg=MJd/eff_MJ; days=R/kg
    print(f" Tout {To:>4}: {P/1000:5.2f} kW, {MJd:6.1f} MJ/d, {kg:5.1f} kg/d, {days:5.1f} d")
ok(250*28*86400/1e6/9,67.2); 
print(" ratio -30 vs -10 load:",round(48/28,3))

print("== T3b gasoline shared by generator and evacuation vehicle (ASSUMED)")
G=100; gen=1.0*8; veh=60*2*12/100   # 8 h/d at 1 L/h; 120 km at 12 L/100 km
d=(G-veh)/gen; print(f" vehicle reserve {veh:.1f} L; generator {gen} L/d; days {d:.1f}"); ok(d,10.7,1e-2)

print("== T4 binding constraint (days of cover ASSUMED)")
cover={"water":7,"food":20,"fuel":10.7,"medication":14,"radio batteries":3}
m=min(cover,key=cover.get); print(" binding:",m,cover[m],"d")

print("== T5 historical arithmetic")
ok(43.3+21.5,64.8); ok(44.2+31.4,75.6)
print(f" 2003: load loss {1-5716/28700:.4f}; MW lost {28700-5716}")
dt=datetime(2003,8,14,16,10,34)-datetime(2003,8,14,14,2,0); print(" first trip to cascade:",dt,dt.seconds); assert dt.seconds==7714

print("== T6 dependency graph: SCC (cycles) and restart levels (graph ILLUSTRATIVE)")
dep={ # X: depends on
 "Grid":["Gas","Fuel","Crews","Spares"],"Gas":["Grid"],"Fuel":["Grid","Road"],
 "Water":["Grid"],"Telecom":["Grid","Fuel"],"Road":["Fuel"],"Crews":["Road","Telecom"],
 "Spares":["Road"],"Food":["Grid","Road"],"Hospital":["Grid","Water","Fuel","Telecom"]}
idx={};low={};st=[];on=set();sccs=[];c=[0]
def sc(v):
    idx[v]=low[v]=c[0];c[0]+=1;st.append(v);on.add(v)
    for w in dep[v]:
        if w not in idx: sc(w);low[v]=min(low[v],low[w])
        elif w in on: low[v]=min(low[v],idx[w])
    if low[v]==idx[v]:
        comp=[]
        while True:
            w=st.pop();on.discard(w);comp.append(w)
            if w==v:break
        sccs.append(sorted(comp))
for v in dep:
    if v not in idx: sc(v)
comp_of={v:i for i,cp in enumerate(sccs) for v in cp}
print(" cycles (components >1):",[cp for cp in sccs if len(cp)>1])
lvl={}
def L(i):
    if i in lvl:return lvl[i]
    deps={comp_of[w] for v in sccs[i] for w in dep[v] if comp_of[w]!=i}
    lvl[i]=0 if not deps else 1+max(L(j) for j in deps);return lvl[i]
for i in range(len(sccs)): L(i)
for i,cp in sorted(enumerate(sccs),key=lambda t:lvl[t[0]]): print(f" level {lvl[i]}: {cp}")
