# D09 Ch1 calculations: takt, line balance, Little's law, queue, learning curve, SPC constants, Cp/Cpk, sampling OC
import math
from math import comb, log, sqrt, erf
import numpy as np
from scipy import integrate
from scipy.stats import norm

print("== 1 Takt time ==")
avail_min = 8*60 - 2*15 - 30   # shift 480 min less two 15-min breaks and 30 min setup/cleanup
demand = 60
print("available min", avail_min, "takt min/unit", avail_min/demand)

print("== 2 Line balance (ranked positional weight) ==")
tasks = {'A':(4,[]),'B':(3,['A']),'C':(6,['A']),'D':(2,['B']),'E':(5,['B','C']),
         'F':(3,['C']),'G':(4,['D','E']),'H':(5,['F']),'I':(3,['G','H']),'J':(2,['I'])}
succ = {t:[u for u,(_,p) in tasks.items() if t in p] for t in tasks}
def rpw(t, seen=None):
    s=set(); st=[t]
    while st:
        x=st.pop()
        for y in succ[x]:
            if y not in s: s.add(y); st.append(y)
    return tasks[t][0]+sum(tasks[y][0] for y in s)
w={t:rpw(t) for t in tasks}
print("weights",w)
total=sum(v[0] for v in tasks.values()); print("total work",total)
C=10
print("min stations",math.ceil(total/C))
order=sorted(tasks,key=lambda t:-w[t])
done=set(); stations=[]
rem=set(tasks)
while rem:
    load=0; st=[]
    while True:
        cand=[t for t in order if t in rem and all(p in done for p in tasks[t][1]) and load+tasks[t][0]<=C]
        if not cand: break
        t=cand[0]; st.append(t); load+=tasks[t][0]; rem.discard(t); done.add(t)
    stations.append((st,load))
for i,(s,l) in enumerate(stations,1): print("station",i,s,l)
n=len(stations); print("stations",n,"efficiency %.1f%%"%(100*total/(n*C)), "balance delay %.1f%%"%(100*(1-total/(n*C))))
print("max output per 450 min at C=10:",450//C)

print("== 3 Little's law and utilisation ==")
# WIP = throughput * lead time
print("WIP=throughput*LT: 12/h * 3.5 h =",12*3.5)
print("LT = WIP/TH: 40 units / 8 per h =",40/8,"h")
# M/M/1: W = 1/(mu-lam)
mu=10
for rho in (0.5,0.7,0.8,0.9,0.95,0.99):
    lam=rho*mu; W=1/(mu-lam); L=lam*W
    print("rho %.2f lam %.2f W %.2f h L %.2f jobs wait-in-queue Wq %.2f h"%(rho,lam,W,L,rho/(mu-lam)))

print("== 4 Learning curve (cumulative average, Y=aX^b) ==")
for rate in (0.80,0.85,0.90):
    b=log(rate)/log(2)
    print("rate",rate,"b %.4f"%b, [round(100*x**b,1) for x in (1,2,4,8,16,32)],
          "cum total hours first 16 %.0f"%(100*16**(1+b)))
b=log(0.8)/log(2)
print("80%% a=100: first 18 units total %.1f, first 8 %.1f, next 10 %.1f"%(100*18**(1+b),100*8**(1+b),100*18**(1+b)-100*8**(1+b)))
b=log(0.9)/log(2)
print("90%% a=40h units 1-8 total %.1f, avg %.2f"%(40*8**(1+b),40*8**b))

print("== 5 Shewhart constants from first principles ==")
def d2d3(n):
    f=lambda x: n*norm.pdf(x)  # not used
    # range of n std normals: E[R], E[R^2] via density of range
    def Fr(r):  # P(R<=r) = n * int phi(x) [Phi(x+r)-Phi(x)]^(n-1) dx
        return n*integrate.quad(lambda x: norm.pdf(x)*(norm.cdf(x+r)-norm.cdf(x))**(n-1),-10,10)[0]
    # E[R]=int_0^inf (1-F(r)) dr ; E[R^2]=int 2r(1-F(r)) dr
    m1=integrate.quad(lambda r:1-Fr(r),0,12)[0]
    m2=integrate.quad(lambda r:2*r*(1-Fr(r)),0,12)[0]
    return m1, sqrt(m2-m1*m1)
print("n d2 d3 A2 D3 D4")
for n in range(2,11):
    d2,d3=d2d3(n)
    A2=3/(d2*sqrt(n)); D3=max(0,1-3*d3/d2); D4=1+3*d3/d2
    print(n,"%.3f %.4f %.3f %.3f %.3f"%(d2,d3,A2,D3,D4))

print("== 6 Xbar-R chart worked example ==")
subs=[[10.02,10.01,9.99,10.00,10.03],[10.00,10.04,10.02,9.98,10.01],[9.97,10.00,10.01,10.02,9.99],
      [10.03,10.01,10.00,10.05,10.02],[9.99,9.98,10.01,10.00,10.00]]
xb=[sum(s)/5 for s in subs]; R=[max(s)-min(s) for s in subs]
xbb=sum(xb)/len(xb); Rb=sum(R)/len(R)
A2,D4,D3,d2=0.577,2.114,0,2.326
print("xbars",[round(x,3) for x in xb],"R",[round(r,2) for r in R])
print("xbb %.4f Rbar %.3f UCL %.4f LCL %.4f UCLR %.4f"%(xbb,Rb,xbb+A2*Rb,xbb-A2*Rb,D4*Rb))
sigma=Rb/d2; print("sigma_hat %.4f"%sigma)
USL,LSL=10.15,9.85
Cp=(USL-LSL)/(6*sigma); Cpk=min(USL-xbb,xbb-LSL)/(3*sigma)
print("Cp %.2f Cpk %.2f"%(Cp,Cpk))
print("fraction outside spec (normal) %.2e"%(norm.cdf((LSL-xbb)/sigma)+norm.sf((USL-xbb)/sigma)))
print("Cpk table: Cpk 0.67,1.0,1.33,1.67 -> ppm outside, centred approx:",
      [round(2*norm.sf(3*c)*1e6,1) for c in (0.67,1.0,1.33,1.67)])

print("== 7 Single sampling plan OC ==")
def Pa(n,c,p): return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(c+1))
for n,c in ((20,0),(50,1),(80,2)):
    print("n,c",n,c,[ (p,round(Pa(n,c,p),3)) for p in (0.01,0.02,0.05,0.10,0.15)])
