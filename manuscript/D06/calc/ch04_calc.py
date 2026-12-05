"""D06 ch04: selection intensity, response, narrowing of base, population size to select from, landrace maintenance."""
import math
from statistics import NormalDist
nd=NormalDist()
def intensity(p):  # fraction selected p, truncation selection, normal trait
    zc=nd.inv_cdf(1-p); return nd.pdf(zc)/p
print("== Selection intensity i (truncation) by fraction kept")
for p in (0.5,0.2,0.1,0.05,0.02,0.01):
    print(f"keep {p:.0%}: i={intensity(p):.3f}")
print("== Response R = i * h2 * sigma_p  (breeder's equation, per generation)")
def R(p,h2,sd): return intensity(p)*h2*sd
print("Days to flower: mean 62, sd 3.0 d, h2 0.4, keep earliest 10% of 500 plants (50):", round(R(.10,.4,3.0),2),"days earlier; new mean", round(62-R(.10,.4,3.0),2))
print("Same but keep 20%:", round(R(.2,.4,3.0),2), "; h2 0.2 keep 10%:", round(R(.1,.2,3.0),2))
print("Seed weight: TSW 40 g, sd 3 g, h2 0.6, keep top 20%:", round(R(.2,.6,3),2), "g gain")
print("Five generations at keep 10%, h2 0.4, sd stays 3.0 (no depletion): total", round(5*R(.1,.4,3.0),1),"days")
print("== Selected plants to keep and what that does to Ne")
for N,p in [(500,.10),(500,.20),(200,.10),(1000,.05),(300,.5)]:
    k=round(N*p); print(f"grow {N}, keep {p:.0%}: {k} parents; dF/gen ~ {100/(2*k):.2f}%; i={intensity(p):.2f}")
print("== Trade-off table: keep >=50 parents (outcrossers) -> need to grow at least n for fraction kept")
for p in (.2,.1,.05): print(f"keep {p:.0%} of ? to retain 50 parents: grow {math.ceil(50/p)}")
print("== Heritability by parent-offspring regression: slope = h2 for single-parent (selfing: use midparent)")
parents=[60,62,64,58,61,66,59,63]; offspring=[61,62,63,60,61,64,60,62]
n=len(parents); mp=sum(parents)/n; mo=sum(offspring)/n
sxy=sum((a-mp)*(b-mo) for a,b in zip(parents,offspring)); sxx=sum((a-mp)**2 for a in parents)
print("example slope b =",round(sxy/sxx,3),"(pairs:",n,") -- only 8 pairs: slope is very uncertain")
se=math.sqrt((sum((b-mo)**2 for b in offspring)-sxy**2/sxx)/(n-2)/sxx); print("SE of slope ~",round(se,3))
print("== Selecting from plots vs single plants: replicate plot mean variance sd/sqrt(r)")
for r in (1,4,9): print(f"r={r}: sd of mean = {3.0/math.sqrt(r):.2f}")
print("== Mass selection vs hard cull: percent of seed from off-type (rogue) before flowering. 2% off-type, remove 90%:", round(2*0.1,2),"%")
print("== Mendelian ratios: single recessive; F2 3:1; sample needed to see 1 recessive with P=.95: n >=", math.ceil(math.log(.05)/math.log(.75)))
print("   F2 of 100 plants expected recessive 25 +/-", round(1.96*math.sqrt(100*.25*.75),1))
print("   two independent recessives, double-recessive 1/16: n >=", math.ceil(math.log(.05)/math.log(15/16)))
print("== Backcross recurrent parent share: BC_n = 1-0.5^(n+1)")
for n in range(1,6): print(f"BC{n}: {100*(1-0.5**(n+1)):.1f}%")
print("== Pure-line: selfing heterozygote, fraction heterozygous after g gens of selfing 0.5^g")
for g in range(1,8): print(f"F{g+1}: {100*0.5**g:.1f}% heterozygous")
print("== Number of F2 plants to find one with the best of 3 independent recessive traits (1/64): ", math.ceil(math.log(.05)/math.log(63/64)))
print("== Landrace bulk: mixing 3 lines equal vs inheriting")
import statistics as st
a=[59.9,60.4,59.2,60.5]; b=[62.1,61.6,62.5,61.8]
sp=math.sqrt((st.stdev(a)**2+st.stdev(b)**2)/2); se=sp*math.sqrt(2/4)
print("== Worked example 5 (invented plot means): diff",round(st.mean(b)-st.mean(a),2),"pooled sd",round(sp,2),"SE diff",round(se,2),"ratio",round((st.mean(b)-st.mean(a))/se,1))
