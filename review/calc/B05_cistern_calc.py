"""B05 Ch1 calc: dry-summer roof catchment and cistern sizing (sequent-peak on monthly means).
Rainfall: National Observatory of Athens (IERSD) station 37.97N 23.72E 107 m, mean precipitation mm.
Row assignment 1961-1990 taken from page order (unverified colour key). Run: python3 B05_cistern_calc.py"""
import math
P = [44.6,48.3,42.6,28.2,17.2,9.7,4.2,4.6,11.9,47.7,50.6,66.6]  # Jan..Dec, mm
P_OLD = [58.5,36.5,37.5,22.0,22.5,13.6,5.7,7.0,15.3,51.0,55.7,71.1]
DAYS = [31,28,31,30,31,30,31,31,30,31,30,31]
M = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
print("annual sums:", round(sum(P),1), round(sum(P_OLD),1), "days", sum(DAYS))
# Koppen s test: Psdry (driest summer month Apr-Sep for N hemisphere) < 40 and < Pwwet/3 (wettest winter Oct-Mar)
psdry=min(P[3:9]); pwwet=max(P[9:]+P[:3])
print("Koppen s test:", psdry, "<40", psdry<40, "; Pwwet/3 =", round(pwwet/3,2), psdry<pwwet/3)
print("Apr-Sep share of annual: %.1f%%" % (100*sum(P[3:9])/sum(P)))
def sizing(area, C, persons, lpd, loss_mm=0.0):
    sup=[max(p-loss_mm*0,0)*area*C for p in P]   # litres/month (1 mm on 1 m2 = 1 L)
    dem=[persons*lpd*d for d in DAYS]
    net=[s-d for s,d in zip(sup,dem)]
    # sequent peak over two cycles (steady state): K = max cumulative deficit
    k=0;kmax=0;cum=[]
    for i in range(24):
        k=max(0,k-net[i%12]); kmax=max(kmax,k); cum.append(k)
    return sup,dem,net,kmax
for (a,C,n,l) in [(100,0.8,4,20),(100,0.8,3,15),(100,0.8,4,15),(150,0.8,4,20),(60,0.8,4,15)]:
    sup,dem,net,K=sizing(a,C,n,l)
    print(f"A={a} C={C} persons={n} {l} L/p/d: supply {sum(sup):,.0f} L/yr demand {sum(dem):,.0f} L/yr ratio {sum(sup)/sum(dem):.2f} storage K={K:,.0f} L")
a,C,n,l=100,0.8,4,15
sup,dem,net,K=sizing(a,C,n,l)
print("worked example monthly table (100 m2, 0.8, 4x15):")
for i in range(12): print(M[i], round(sup[i]), round(dem[i]), round(net[i]))
# demand-limited rule: max sustainable L/p/d on a given store
def max_lpd(area,C,persons,store):
    lo,hi=0,100
    for _ in range(40):
        mid=(lo+hi)/2
        if sizing(area,C,persons,mid)[3]<=store: lo=mid
        else: hi=mid
    return lo
ceiling=sum(sizing(100,0.8,4,1)[0])/(4*365)
print(f"annual-supply ceiling 100m2 4p: {ceiling:.2f} L/p/d")
for s in (5000,10000,15000):
    raw=max_lpd(100,0.8,4,s)
    print(f"store {s} L: bisection {raw:.1f}; sustainable = min(bisection, ceiling) = {min(raw,ceiling):.1f}")
# tank geometry
for V in (5000,10000,15000):
    for h in (1.5,2.0):
        d=math.sqrt(4*V/1000/(math.pi*h)); print(f"V={V} L cyl h={h} m -> d={d:.2f} m; cuboid base {V/1000/h:.2f} m2")
# rainfall sensitivity: 1931-60 series
global_P=P
P=P_OLD; print("1931-60 K (100,0.8,4,15):", round(sizing(100,0.8,4,15)[3])); P=global_P
# dry-year check: scale rain to 60%
P=[p*0.6 for p in global_P]; print("60% rainfall year K:", round(sizing(100,0.8,4,15)[3]), "supply/demand", round(sum(sizing(100,0.8,4,15)[0])/sum(sizing(100,0.8,4,15)[1]),2)); P=global_P
