import math
# stock-limit / Little examples, takt with a safety-first breaks rule, bottleneck, efficiency, sampling OC
shift=480; breaks=2*15; setup=30
avail=shift-breaks-setup; print("available",avail,"takt for 60:",avail/60, "for 50:",round(avail/50,2))
times={'S1':10,'S2':10,'S3':8,'S4':9}
print("bottleneck station", max(times,key=times.get), "throughput per h", 60/max(times.values()), "units per 450 min", 450//10)
# slack: plan at 90% of C
C=10; print("plan load limit at 90% of C:",0.9*C)
# Little: trays between stations
dem=6 # per h
delay=0.75 # h
print("N trays approx",dem*delay)
# bottleneck move: improve S2 from 10 to 8
t2={'S1':10,'S2':8,'S3':8,'S4':9}; print("after improving S2 bottleneck",max(t2,key=t2.get),max(t2.values()))
# station time pace: line with times 10,10,8,9 -> idle fractions
tot=sum(times.values());print("efficiency at C=10:",tot/(4*10))
# learning curve exact
b=math.log(0.8)/math.log(2)
tot=lambda X:100*X**(1+b)
print("b",round(b,4),"total 8",round(tot(8),1),"total 18",round(tot(18),1),"next 10",round(tot(18)-tot(8),1))
# fit b from two lots
Y1,X1,Y2,X2=80,2,51.2,8
bb=(math.log(Y2)-math.log(Y1))/(math.log(X2)-math.log(X1));print("fit b",round(bb,4),"rate",round(2**bb,3))
# M/M/1 at rho .9 with arrival 9 service 10; add second server effect -> mu 20
for mu in (10,20):
    lam=9;print("mu",mu,"W",1/(mu-lam))
# sampling plan Pa
def Pa(n,c,p): return sum(math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(c+1))
for n,c in((20,0),(50,1),(80,2)):print(n,c,[round(Pa(n,c,p),3) for p in(.01,.02,.05,.10,.15)])
# spread of 5 subgroup
X=[10.010,10.010,9.998,10.022,9.996];R=[.04,.06,.05,.05,.03]
xx=sum(X)/5;rb=sum(R)/5;print("grand",round(xx,4),"Rbar",rb,"UCL",round(xx+0.577*rb,4),"LCL",round(xx-0.577*rb,4),"RUCL",round(2.114*rb,4),"sigma",round(rb/2.326,4))
sg=rb/2.326
print("Cp",round(.30/(6*sg),2),"Cpk",round(min(10.15-xx,xx-9.85)/(3*sg),2))
# control chart reaction example: points relative to centre
pts=[10.01,10.00,10.02,10.01,10.03,10.01,10.02,10.04]
print("8 above centre 10.00?",all(p>10.00 for p in pts))
# hours per unit from labour at 85% for 12 units
b85=math.log(.85)/math.log(2);print("85% total 12 units at a=60h:",round(60*12**(1+b85),1))
