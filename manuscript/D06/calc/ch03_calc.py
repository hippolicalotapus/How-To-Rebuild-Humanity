"""D06 ch03: parent plant numbers, effective size, inbreeding, off-types, mixing, reserve runs."""
import math, random
print("== Allele capture: gametes g >= ln(1-P)/ln(1-q)")
for q,P in [(0.10,.95),(0.05,.95),(0.05,.99),(0.02,.95),(0.01,.95)]:
    g=math.ceil(math.log(1-P)/math.log(1-q))
    print(f"q={q} P={P}: gametes {g}, outcrossing plants {math.ceil(g/2)}, selfing plants {g}")
print("check: 1-(0.95)^59 =", round(1-0.95**59,4), " 1-(0.95)^58 =", round(1-0.95**58,4))
print("== Ne with unequal sexes: 4NmNf/(Nm+Nf); dF=1/(2Ne); F_t=1-(1-dF)^t")
for nm,nf in [(25,25),(10,40),(5,5),(1,49),(2,20),(1,9),(3,12)]:
    ne=4*nm*nf/(nm+nf); dF=1/(2*ne)
    print(f"Nm={nm} Nf={nf}: Ne={ne:.2f} dF={100*dF:.2f}% F10={100*(1-(1-dF)**10):.1f}% F5={100*(1-(1-dF)**5):.1f}%")
print("== Heterozygosity retained after t generations H_t/H_0=(1-1/2Ne)^t")
for ne in (10,20,50,100):
    print(f"Ne={ne}: 10 gen {(1-1/(2*ne))**10:.3f}, 20 gen {(1-1/(2*ne))**20:.3f}")
print("== Equal contribution by taking equal seed per plant vs bulk seed: Ne ~ N when equal; with family-size variance Vk: Ne=(4N-2)/(Vk+2)")
N=50
for Vk in (2,4,10,20):
    print(f"N={N} Vk={Vk}: Ne={(4*N-2)/(Vk+2):.1f}")
print("== Off-type accumulation x1=(x0+r(1-x0))(1-e)")
def run(r,e,t):
    x=0
    out=[]
    for i in range(t):
        x=(x+r*(1-x))*(1-e); out.append(x)
    return out
for r in (.005,.02):
    for e in (0,.5,.9):
        o=run(r,e,10); ss=(r*(1-e))/(1-(1-r)*(1-e)) if e>0 else 1.0
        print(f"r={r:.1%} e={e}: y1 {100*o[0]:.2f}% y5 {100*o[4]:.2f}% y10 {100*o[9]:.2f}% steady {100*ss:.2f}%")
print("== Mechanical mixing m/(M+m)")
for m,M in [(1,50),(1,200),(0.2,50),(0.05,20)]:
    print(f"{m} kg into {M} kg: {100*m/(M+m):.2f}%")
print("== Pace calibration: 100 m cord, paced 138 paces -> stride", round(100/138,3),"m; 400 m =", round(400/(100/138)),"paces")
print("== Hand-pollinated squash: female flowers needed. seeds/fruit 300, plants wanted 60 -> fruit")
print("fruit needed 60 plants / (300 seeds x 0.85 germ x 0.8 emerg) < 1; so 1 fruit gives", round(300*.85*.8), "plants")
print("== Seed from N plants: equal sample per plant. Want 5000 seeds total from 60 plants ->", round(5000/60,1), "seeds each")
print("== Biennial roots: stecklings needed. want 30 flowering plants, overwinter survival 0.7 -> store", math.ceil(30/0.7))
print("   carrot: 60 flowering plants, survival 0.6 ->", math.ceil(60/.6))
print("== Area for seed crop: 60 plants at 0.3 m x 0.6 m =", round(60*.3*.6,1), "m2")
print("== Seed yield: 60 plants x 25 g = ", 60*25,"g")
print("== Cross-check selfers via simulation (Wright-Fisher, N=10, 200 reps, 20 gen): heterozygosity")
random.seed(3)
def sim(N,gens,reps=300):
    tot=0
    for _ in range(reps):
        p=0.5
        for g in range(gens):
            k=sum(random.random()<p for _ in range(2*N)); p=k/(2*N)
        tot+=2*p*(1-p)
    return tot/reps/0.5
for N in (10,25,50):
    print(f"N={N}: sim H20/H0 = {sim(N,20):.3f}  theory {(1-1/(2*N))**20:.3f}")
