"""D06 ch02 arithmetic: germination test error, retest rule, sowing rate, tetrazolium-free decisions."""
import math
from statistics import NormalDist
from math import comb
z = 1.96

def wilson(k, n):
    p = k/n
    c = (p + z*z/(2*n))/(1+z*z/n)
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/(1+z*z/n)
    return c-h, c+h

print("== Wald vs Wilson, 90% observed")
for n in (20,50,100,200,400):
    k = round(0.9*n); lo,hi = wilson(k,n)
    se = math.sqrt(0.9*0.1/n)
    print(f"n={n} k={k}: Wilson {100*lo:.1f}-{100*hi:.1f}  Wald +/-{100*z*se:.1f}")
print("worked: 88/100 Wilson", [round(100*x,1) for x in wilson(88,100)])
print("worked: 4 replicates of 100: 91,88,93,90 -> pooled 362/400", [round(100*x,1) for x in wilson(362,400)])
print("== Sample size for +/-5 pts")
for p in (0.95,0.90,0.80,0.50):
    print(p, math.ceil(z*z*p*(1-p)/0.05**2), "for +/-5; ", math.ceil(z*z*p*(1-p)/0.03**2), "for +/-3")

def binom_cdf(k, n, p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k+1))
print("== Chance a 100-seed test reads <=88 (retest rule) by true germination")
for p in (0.95,0.92,0.90,0.85,0.80,0.70):
    print(f"true {p:.0%}: P(read<=88) = {binom_cdf(88,100,p):.3f}")
print("== Replicate spread: 4x100 seeds, true 90%: range of replicate counts (2.5-97.5%)")
n=100;p=.9
lo=next(k for k in range(101) if binom_cdf(k,n,p)>=.025); hi=next(k for k in range(101) if binom_cdf(k,n,p)>=.975)
print("single replicate 95% range:", lo, "to", hi)

print("== Sowing rate: seeds to sow = plants wanted / (germination x field emergence)")
for want,g,e in [(60,.85,.80),(60,.60,.80),(60,.30,.70),(100,.95,.85),(200,.75,.75)]:
    print(f"want {want}, g={g}, e={e}: {want/(g*e):.1f} -> {math.ceil(want/(g*e))}")
print("== Thousand-seed weight")
for tsw,n in [(40,50000),(3,20000),(1.2,100000),(250,400)]:
    print(f"TSW {tsw} g x {n} seeds = {tsw*n/1000:.1f} g")
print("== Weighted count: mass for 400-seed test sample at TSW 40 g:", 40*400/1000,"g")
print("== Seeds per kg at TSW 40:", round(1000/40*1000))
print("== Rate by weight: 250 seeds/m2 at TSW 40, g=0.9, e=0.85 -> kg/ha")
seeds=250/(0.9*0.85); print(round(seeds,1),"seeds/m2 ->",round(seeds*40/1000*10,1),"kg/ha (g/m2 x10)")
print("== Rolling average of two tests, difference significance: 92 vs 85 each n=100")
p1,p2=.92,.85; se=math.sqrt(p1*(1-p1)/100+p2*(1-p2)/100)
print("diff",p1-p2,"SE",round(se,4),"z",round((p1-p2)/se,2),"two-sided p",round(2*(1-NormalDist().cdf((p1-p2)/se)),3))
p1,p2=.92,.85; n=400; se=math.sqrt(p1*(1-p1)/n+p2*(1-p2)/n); print("same at n=400 each: z",round((p1-p2)/se,2))
print("== Sequential: how many of first 50 seeds must germinate for lot to pass at 80%? (Wilson lower bound >=70%)")
for k in range(30,51):
    if wilson(k,50)[0]>=0.70: print(k,"of 50 -> lower bound",round(100*wilson(k,50)[0],1)); break
print("== Section 15 end-to-end example")
k,n=350,400; print("pooled",k/n,"Wilson",[round(100*x,1) for x in wilson(k,n)])
sd=250/(0.875*0.85); print("seeds/m2",round(sd,1),"g/m2",round(sd*38/1000,2),"kg/ha",round(sd*38/100,1))
print("area m2 for 2385 g:", round(2385/(sd*38/1000),1))
print("400 seeds mass TSW 38:", 400*38/1000)
