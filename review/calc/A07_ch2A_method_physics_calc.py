"""A07 Ch2A calculations: fair tests, replicates, the stick balance, friction by tilted board,
risk arithmetic (chains, backups, rule of three), calibrating a 'handful'.
Run: python3 review/calc/A07_ch2A_method_physics_calc.py > review/calc/A07_ch2A_method_physics_calc_output.txt
Fixed seeds. Inputs marked ASSUMED are the author's."""
import math, itertools
import numpy as np
from scipy import stats
from math import comb
PASS=FAIL=0
def ok(c,m):
    global PASS,FAIL
    if c: PASS+=1
    else: FAIL+=1; print("  FAIL:",m)
def H(t): print("\n=== "+t+" ===")
rng=np.random.default_rng(7)

H("T1 Recheck of original Vol07 Ch2 numbers (sections 2, 2.1, 13)")
w=70*9.81; print("weight of 70 kg =",round(w,1),"N"); ok(abs(w-686.7)<0.1,"687 N")
print("100 kg pushed with 200 N: a =",200/100); ok(200/100==2,"a=2")
sl=0.4*300; sln=sl*9.81; print("sledge pull 0.4x300 kgf =",sl,"kgf =",round(sln,1),"N"); ok(abs(sln-1177.2)<0.1,"1177 N")
print("on rollers 0.05x300 =",0.05*300,"kgf"); ok(0.05*300==15,"15 kgf")
print("chain 0.95^5 =",round(0.95**5,4)); ok(abs(0.95**5-0.7738)<1e-4,"77%")
print("two 90% backups independent:",1-0.1*0.1); ok(abs(1-0.01-0.99)<1e-12,"99")
print("rule of three 3/20 =",3/20)
ex=1-0.05**(1/20); print("exact one-sided 95% upper bound after 20 clean trials =",round(ex,4)); ok(abs(ex-0.1391)<1e-3,"13.9")

H("T2 Unequal-arm balance: double weighing")
# mass m on left (arm L1), balanced by w1 on right (arm L2): m L1 = w1 L2. Swap: w2 L1 = m L2.
for r in (1.001,1.01,1.05,1.10):   # r = L2/L1
    m=1.000
    w1=m/r        # m*L1 = w1*L2 -> w1 = m*L1/L2 = m/r
    w2=m*r        # w2*L1 = m*L2 -> w2 = m*r
    geo=math.sqrt(w1*w2); ar=(w1+w2)/2
    print(f"arm ratio {r}: w1={w1:.5f} w2={w2:.5f} geometric={geo:.6f} arithmetic={ar:.6f} arithmetic error={100*(ar-m)/m:.4f} %  single weighing error={100*(w1-m)/m:.2f} %")
    ok(abs(geo-m)<1e-12,"geometric exact")
# arithmetic mean error ~ (r-1)^2/2
r=1.05; ar=(1/r+r)/2; print("exact identity (r-1)^2/(2r) =",(r-1)**2/(2*r),"vs",ar-1); ok(abs((ar-1)-(r-1)**2/(2*r))<1e-12,"identity")
print("arm ratio giving 0.1 % single-weighing error:",1/(1-0.001),"; arithmetic-mean error 0.1 % needs r-1 =",math.sqrt(0.002))

H("T3 Sensitivity of a stick balance: tan(theta) = dm*a/(Mb*h)")
a=0.5; Mb=0.5; h=0.005
for dm_g in (0.1,0.5,1,5,10):
    th=math.degrees(math.atan(dm_g/1000*a/(Mb*h)))
    print(f"dm={dm_g} g -> tilt {th:.2f} deg")
print("a=0.5 m, Mb=0.5 kg, h=5 mm")
dm_1deg=math.tan(math.radians(1))*Mb*h/a*1000; print("mass difference giving 1 deg =",round(dm_1deg,3),"g")
ok(abs(math.degrees(math.atan(0.001*a/(Mb*h)))-11.31)<0.01,"1 g -> 11.3 deg")
for hh in (0.002,0.005,0.01,0.02):
    print(f"  pivot-to-centre-of-mass gap h={hh*1000:.0f} mm: 1 deg per {math.tan(math.radians(1))*Mb*hh/a*1000:.3f} g")
# Load-independence only if pan hangers are level with the pivot; if above/below, load alters h.
# effective h with pan hangers a height d below pivot line, loads P each side: tan th = dm a/(Mb h - 2 P d)
P=5.0; d=0.001
den=Mb*h-2*P*d; print("hangers 1 mm ABOVE the pivot line (d=-1mm) 5 kg each side: effective Mb*h =",Mb*h+2*P*d)
for d in (0.0,0.0005,0.001):
    den=Mb*h-2*P*d  # hangers BELOW pivot line by d? treat sign: hangers above the pivot reduce stability
    print(f"  hangers {d*1000:.1f} mm above pivot line with 5 kg each side: restoring term {den:.5f} (stable if >0)")
Dcrit=Mb*h/(2*P); print("  critical height above pivot line at 5 kg per pan =",round(Dcrit*1000,2),"mm (beyond this the beam tips over)"); ok(abs(Dcrit-0.00025)<1e-9,"0.25 mm")

H("T4 Standard error and the 95% multiplier against n")
sd=1.0
print(" n  t(0.975,n-1)  95% half-width in sd units")
for n in (2,3,4,5,6,8,10,15,20,30,50):
    t=stats.t.ppf(0.975,n-1); print(f"{n:3d} {t:8.3f} {t/math.sqrt(n):8.3f}")
ok(abs(stats.t.ppf(0.975,2)-4.303)<1e-3,"t2")
print("to halve the uncertainty need ~4x readings (large n): n=5 hw", round(stats.t.ppf(.975,4)/math.sqrt(5),3),"n=20 hw",round(stats.t.ppf(.975,19)/math.sqrt(20),3))

H("T5 Friction by tilted board: what is measured")
for mu in (0.2,0.4,0.6,0.8):
    th=math.atan(mu); sin=math.sin(th)
    print(f"mu={mu}: angle {math.degrees(th):.2f} deg; rise/run={mu}; rise/board length (sin)={sin:.4f} -> underestimate {100*(mu-sin)/mu:.1f} %")
ok(abs(math.sin(math.atan(0.4))-0.3714)<1e-3,"sin")
print("mu from rise 0.4 m over run 1.0 m:",0.4/1.0)
# board length for 1.0 m run when reading rise on hypotenuse; error in rise reading +-2 mm on 400 mm
print("rise reading error 2 mm on 0.400 m rise (run 1.000 m): mu error",0.002/1.0)
print("run measured instead along sloped board (1.000 m board): run =",round(math.cos(math.atan(0.4)),4)," mu if misused:",0.4/1.0, "true mu for rise 0.4 over board 1.0:",round(0.4/math.sqrt(1-0.16),4))
ok(abs(0.4/math.sqrt(1-0.16)-0.4364)<1e-3,"0.4364")
# propagation of angle scatter
for mu in (0.3,0.4,0.6):
    for sd_deg in (0.5,1.0,2.0):
        s=(1+mu*mu)*math.radians(sd_deg); print(f"mu={mu} sd angle {sd_deg} deg -> sd mu {s:.4f}")
mu=0.4; s1=(1+mu*mu)*math.radians(1.0)
n_need=(stats.t.ppf(.975,9)*s1/0.02)**2; print("readings for +-0.02 at 95% with sd 1.0 deg (t for 10):",round(n_need,1))
# iterate n
sd_mu=s1
for n in range(2,100):
    if stats.t.ppf(.975,n-1)*sd_mu/math.sqrt(n)<=0.02: print("smallest n for +-0.02:",n); nreq=n; break
ok(nreq==7,"n=7 for sd 1 deg at mu 0.4 (first-run expected value 4 was the author's mistake)")

H("T6 Pull angle: best rope angle and the saving")
for mu in (0.1,0.2,0.4,0.6):
    phi=math.degrees(math.atan(mu)); fmin=mu/math.sqrt(1+mu*mu); print(f"mu={mu}: best angle {phi:.1f} deg above horizontal; pull = {fmin:.4f} W instead of {mu} W (saves {100*(1-fmin/mu):.1f} %)")
ok(abs(0.4/math.sqrt(1.16)-0.3714)<1e-3,"0.3714")
print("300 kg sledge mu 0.4 at 21.8 deg:",round(300*0.4/math.sqrt(1.16),1),"kgf vs 120")
# pull at 45 deg is worse
mu=0.4; f45=mu/(math.cos(math.radians(45))+mu*math.sin(math.radians(45))); print("pull at 45 deg:",round(f45,4),"W");ok(f45>mu/math.sqrt(1+mu*mu),"45 worse")

H("T7 Fair-test sample size (two materials, difference of means)")
def sim(n,mu1,mu2,sd,N=20000):
    a=rng.normal(mu1,sd,(N,n)); b=rng.normal(mu2,sd,(N,n))
    p=stats.ttest_ind(a,b,equal_var=False,axis=1).pvalue
    return (p<0.05).mean()
sd_mu=0.03   # ASSUMED scatter of mu between repeat slides on same pair, about 1.7 deg at mu 0.4
print("ASSUMED trial scatter sd of mu =",sd_mu)
print("difference 0.05: detection rate by n per group")
for n in (3,5,8,10,15,20,30):
    print(f"  n={n:2d}: {sim(n,0.40,0.45,sd_mu):.3f}   (no true difference, false alarm {sim(n,0.40,0.40,sd_mu):.3f})")
# closed form approx n = 2 (z_a + z_b)^2 sd^2/d^2
d=0.05; nf=2*(1.96+0.8416)**2*sd_mu**2/d**2; print("normal-approx n for 80% power d=0.05:",round(nf,2))
for d in (0.10,0.05,0.025):
    print(f"  d={d}: normal n = {2*(1.96+0.8416)**2*sd_mu**2/d**2:.1f}")
r5=sim(10,0.40,0.45,sd_mu,40000); ok(0.75<r5<0.95,"power at n=10 is about 0.85")

H("T8 'Ranges do not overlap' as a decision rule (no true difference)")
for n in (2,3,4,5,6,8):
    exact=2/comb(2*n,n)
    a=rng.normal(0,1,(200000,n)); b=rng.normal(0,1,(200000,n))
    sepr=((a.max(1)<b.min(1))|(b.max(1)<a.min(1))).mean()
    print(f"n={n}: exact false-alarm 2/C(2n,n) = {exact:.4f}   simulated {sepr:.4f}")
    ok(abs(exact-sepr)<0.004,f"overlap n={n}")
print("detection of 0.05 difference at n=5 per group using the no-overlap rule (sd 0.03):")
for n in (3,5,8):
    a=rng.normal(0.40,sd_mu,(100000,n)); b=rng.normal(0.45,sd_mu,(100000,n))
    print(f"  n={n}: {((a.max(1)<b.min(1))|(b.max(1)<a.min(1))).mean():.3f}")

H("T9 Risk arithmetic of section 13")
# chains
for p,k in ((0.95,5),(0.99,5),(0.99,20),(0.95,20),(0.9,5)):
    print(f"{k} steps each {p}: {p**k:.4f}")
print("per-step reliability for 90% over 5 steps:",round(0.9**(1/5),4),"; over 10 steps",round(0.9**(1/10),4))
ok(abs(0.9**(1/5)-0.9791)<1e-3,"0.979")
# backups with common cause
for q,beta in ((0.1,0.0),(0.1,0.05),(0.1,0.10),(0.1,0.20),(0.1,0.50)):
    f=beta*q+((1-beta)*q)**2
    print(f"two safeguards each fail {q}: common-cause share beta {beta}: both fail {f:.4f} -> reliability {1-f:.4f}")
ok(abs((0.1*0.1+0.81*0.01)-0.0181)<1e-9,"0.0181")
# rule of three
print(" n clean  exact 95% upper  3/n")
for n in (5,10,20,29,30,59,100,299):
    print(f"{n:5d}  {1-0.05**(1/n):.4f}  {3/n:.4f}")
nn=math.ceil(math.log(0.05)/math.log(0.9)); print("clean trials to claim <10% failure at 95%:",nn); ok(nn==29,"29")
nn=math.ceil(math.log(0.05)/math.log(0.99)); print("clean trials to claim <1% failure at 95%:",nn); ok(nn==299,"299")
nn=math.ceil(math.log(0.05)/math.log(0.95)); print("clean trials to claim <5%:",nn); ok(nn==59,"59")
print("probability 20 clean trials if the true failure rate were 10%:",round(0.9**20,4)," 5%:",round(0.95**20,4)," 15%:",round(0.85**20,4))
# a design with one failure in 20
print("with 1 failure in 20, exact 95% upper bound (Clopper-Pearson):",round(stats.beta.ppf(0.95,2,19),4))

H("T10 Calibrating a 'handful' and a 'spoon'")
cv=0.12  # ASSUMED coefficient of variation of one handful
for target in (0.10,0.05,0.03):
    for n in range(2,500):
        if stats.t.ppf(.975,n-1)*cv/math.sqrt(n)<=target: print(f"cv {cv}: handfuls needed to know the mean to +-{target*100:.0f} %: {n}"); break
# how large is a single handful's range if cv 12%
print("a single handful is within +-24 % of its mean 95% of the time (cv 12 %): scatter of a recipe that uses 3 handfuls:",round(100*cv/math.sqrt(3),1),"% sd")
ok(True,"info")

H("T11 Reading a graduated scale and the 'twice, from opposite ends' rule")
# reading from opposite ends of a stick whose scale starts with a worn end: mean cancels end offset
off=3.0 # mm worn end ASSUMED
true=612.0
r1=true+off; r2=true-off
print(f"worn end {off} mm: readings {r1} and {r2}; mean {(r1+r2)/2} (true {true})"); ok((r1+r2)/2==true,"cancels")

H("T12 Exercise answers")
w1,w2=2.376,2.424
g=math.sqrt(w1*w2); r=math.sqrt(w2/w1); print(f"E1 true mass {g:.4f} kg; arm ratio {r:.4f}; arithmetic mean {(w1+w2)/2:.4f}")
ok(abs(g-2.3998)<1e-3,"E1")
v=[0.38,0.41,0.40,0.37,0.43,0.39,0.42]; m=np.mean(v); sdv=np.std(v,ddof=1); hw=stats.t.ppf(.975,6)*sdv/math.sqrt(7)
print(f"E2 mean {m:.4f} sd {sdv:.4f} half-width {hw:.4f}; rise 0.35/run 0.90 = {0.35/0.90:.4f}")
ok(abs(m-0.4)<1e-9,"E2 mean")
print("E3 0.97^8 =",round(0.97**8,4)," per-step for 90% =",round(0.9**(1/8),5))
print("E4 12 clean:",round(1-0.05**(1/12),4))
f=0.35*450; fb=0.35/math.sqrt(1+0.35**2)*450; print(f"E5 straight {f:.1f} kgf; best angle {math.degrees(math.atan(0.35)):.2f} deg pull {fb:.1f} kgf; saving {100*(1-fb/f):.1f} %")
Mb2,a2,h2=0.8,0.4,0.004
print("E6 tilt for 0.5 g:",round(math.degrees(math.atan(0.0005*a2/(Mb2*h2))),2),"deg; 1 deg =",round(math.tan(math.radians(1))*Mb2*h2/a2*1000,4),"g")
for target in (0.10,):
    for n in range(2,500):
        if stats.t.ppf(.975,n-1)*0.15/math.sqrt(n)<=target: print("E7 cv 0.15 to +-10 %:",n); break
print("E8 pairs of ranges n=4 per group false alarm:",round(2/comb(8,4),4))

print(f"\nPASS {PASS}  FAIL {FAIL}")
