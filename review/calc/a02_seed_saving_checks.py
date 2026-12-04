"""A02 seed-saving chapter calculations. Run: python3 -I review/calc/a02_seed_saving_checks.py > review/calc/a02_seed_saving_checks.out.txt
Stdlib only. Every assert is an independent hand-check value or an identity."""
import math, json
OUT={}
def ok(name,cond,msg=""):
    print(("PASS " if cond else "FAIL ")+name+(" "+msg if msg else "")); assert cond,name
def Phi(z): return 0.5*(1+math.erf(z/math.sqrt(2)))
def phi(z): return math.exp(-z*z/2)/math.sqrt(2*math.pi)
def Phiinv(p):
    lo,hi=-10,10
    for _ in range(200):
        mid=(lo+hi)/2
        if Phi(mid)<p: lo=mid
        else: hi=mid
    return (lo+hi)/2

print("== S1 Inbreeding from a small population (Wright): dF=1/(2Ne); F_t=1-(1-dF)^t")
def F(Ne,t): return 1-(1-1/(2*Ne))**t
tab={}
for Ne in (5,10,25,50,100,200,500):
    tab[Ne]=[F(Ne,t) for t in (1,5,10,20)]
    print(f"Ne={Ne:4d} dF={1/(2*Ne):.4f}  F1={tab[Ne][0]:.4f} F5={tab[Ne][1]:.4f} F10={tab[Ne][2]:.4f} F20={tab[Ne][3]:.4f}")
ok("S1a Ne=50 dF=1%",abs(1/(2*50)-0.01)<1e-12)
ok("S1b Ne=50 F10=0.0956",abs(F(50,10)-0.09562)<1e-4,f"{F(50,10):.5f}")
ok("S1c Ne=10 F10=0.4013",abs(F(10,10)-0.40126)<1e-4,f"{F(10,10):.5f}")
# generations to reach F=0.10 and 0.25 for dF
def gens(Ne,Ft): return math.log(1-Ft)/math.log(1-1/(2*Ne))
for Ne in (10,25,50,100,200):
    print(f"Ne={Ne}: years to F=0.10: {gens(Ne,0.10):.1f}  to F=0.25: {gens(Ne,0.25):.1f}")
ok("S1d Ne=100 years to F=.10 =21.0",abs(gens(100,0.10)-21.0)<0.1,f"{gens(100,0.10):.2f}")
# independent: simulate Wright-Fisher heterozygosity decline
import random
random.seed(20261204)
def sim(Ne,t,reps=4000):
    # one locus, 2 alleles p=0.5, 2Ne gametes sampled each generation; H=2pq; E[H_t]=H0(1-1/(2Ne))^t
    tot=0
    for _ in range(reps):
        p=0.5
        for _ in range(t):
            k=sum(1 for _ in range(2*Ne) if random.random()<p); p=k/(2*Ne)
        tot+=2*p*(1-p)
    return tot/reps
Hs=sim(10,5); print("sim mean H after 5 gens Ne=10 (start H=0.5):",round(Hs,3),"expected",round(0.5*(1-1/20)**5,3))
ok("S1e Wright-Fisher simulation within 0.03 of formula",abs(Hs-(1-1/20)**5*0.5)<0.03,f"sim={Hs:.3f} formula H0*(1-1/20)^5={(1-1/20)**5*0.5:.3f}")

print("\n== S2 Effective size from how seed is taken")
def Ne_sex(Nm,Nf): return 4*Nm*Nf/(Nm+Nf)
def Ne_var(N,Vk): return (4*N-2)/(Vk+2)
print("Ne_sex(1 male,20 female)=",Ne_sex(1,20)," Ne_sex(10,10)=",Ne_sex(10,10)," Ne_sex(5,45)=",Ne_sex(5,45))
ok("S2a 1 male 20 female Ne=3.81",abs(Ne_sex(1,20)-3.8095)<1e-3)
ok("S2b 10+10 Ne=20",Ne_sex(10,10)==20)
for N in (25,50,100):
    print(f"N={N}: equal seed per plant (Vk=0) Ne={Ne_var(N,0):.1f}; random mating Poisson-like Vk=2 Ne={Ne_var(N,2):.1f}; uneven Vk=10 Ne={Ne_var(N,10):.1f}; Vk=30 Ne={Ne_var(N,30):.1f}")
ok("S2c N=50 equal seed Ne=99 (=2N-1)",Ne_var(50,0)==99)
ok("S2d N=50 Vk=2 Ne=49.5",abs(Ne_var(50,2)-49.5)<1e-9)
ok("S2e N=50 Vk=30 Ne=6.1",abs(Ne_var(50,30)-198/32)<1e-9)
# variance of seed-per-plant: if seed per plant has mean m and sd s (CV c), family contribution is proportional; Vk approx = 2*(1+ c^2*... ) -> use direct: Vk = 2 + (m_off*c)^2 form not used; keep Vk as input

print("\n== S2b Plants needed to hold F <= 0.10 for 10 years (planning limit, assumed)")
dF_need=1-(1-0.10)**(1/10); Ne_need=1/(2*dF_need)
print(f" per-year dF allowed {dF_need:.5f}  -> Ne >= {Ne_need:.1f}")
ok("S2f Ne needed 47.7",abs(Ne_need-47.7)<0.1,f"{Ne_need:.2f}")
need={}
for Vk in (0,2,5,10):
    N=math.ceil(((Vk+2)*Ne_need+2)/4); need[Vk]=N
    print(f" seed-number variance Vk={Vk}: need N >= {N} parent plants (Ne={Ne_var(N,Vk):.1f})")
ok("S2g equal seed needs 25 plants",need[0]==25)
ok("S2h Vk=2 needs 49",need[2]==49)
ok("S2i Vk=10 needs 144 (143.6 rounded up); Vk=5 needs 84",need[10]==144 and need[5]==84)
ok("S2j N from the formula really reaches Ne_need",all(Ne_var(need[v],v)>=Ne_need and Ne_var(need[v]-1,v)<Ne_need for v in need))
print(" 20-30 plants (Vol02 s7.4 table for biennials): equal seed Ne=",Ne_var(20,0),"-",Ne_var(30,0),"; F10 =",round(F(Ne_var(20,0),10),3),"-",round(F(Ne_var(30,0),10),3),"; Vk=5 Ne=",round(Ne_var(20,5),1),"-",round(Ne_var(30,5),1),"F10=",round(F(Ne_var(20,5),10),3),"-",round(F(Ne_var(30,5),10),3))

print("\n== S3 Keeping a rare variant: P(keep) = 1-(1-q)^(2N) (diploid sampling, N plants, no selection)")
def keep(q,N): return 1-(1-q)**(2*N)
def Nneed(q,P): return math.ceil(math.log(1-P)/math.log(1-q)/2)
rows={}
for q in (0.20,0.10,0.05,0.02,0.01,0.005):
    rows[q]=(Nneed(q,0.95),Nneed(q,0.99))
    print(f"q={q:5.3f}: N for 95% = {rows[q][0]:4d}   for 99% = {rows[q][1]:4d}")
ok("S3a q=.05 95% N=30",rows[0.05][0]==30)
ok("S3b q=.01 95% N=150",rows[0.01][0]==150)
ok("S3c keep(0.05,30)>=0.95",keep(0.05,30)>=0.95 and keep(0.05,29)<0.95)
ok("S3e selfer lines need N=ln(1-P)/ln(1-q): 59 for 5% line at 95%, 299 for 1% at 95%",math.ceil(math.log(0.05)/math.log(0.95))==59 and math.ceil(math.log(0.05)/math.log(0.99))==299)
ok("S3d q=.10 95% N=15 (ceil 14.2)",rows[0.10][0]==15)

print("\n== S4 Selection intensity vs population (truncation selection, normal trait)")
def i_of(p): z=Phiinv(1-p); return phi(z)/p
sel={}
for p in (0.5,0.25,0.10,0.05,0.02,0.01):
    sel[p]=i_of(p); print(f"top {p*100:4.1f}% saved: intensity i={sel[p]:.3f} sd")
ok("S4a top 10% i=1.755",abs(sel[0.10]-1.755)<0.002,f"{sel[0.10]:.4f}")
ok("S4b top 5% i=2.063",abs(sel[0.05]-2.063)<0.002,f"{sel[0.05]:.4f}")
ok("S4c top 50% i=0.798",abs(sel[0.5]-0.7979)<0.001)
G=1000
print("grow 1000 plants, save n with equal seed each (Ne=2n-1), heritability h2=0.3 assumed:")
sel_tab=[]
for n in (500,250,100,50,20,10):
    p=n/G; i=i_of(p); Ne=2*n-1; dF=1/(2*Ne)
    resp=i*0.3  # in phenotypic sd units per generation
    sel_tab.append((n,p,i,Ne,dF,resp))
    print(f" n={n:4d} p={p:.3f} i={i:.2f} Ne={Ne:4d} dF/yr={dF*100:5.2f}% gain={resp:.2f} sd/yr  years-to-F10%={gens(Ne,0.10):6.1f}")
ok("S4d n=50 Ne=99",sel_tab[3][3]==99)
ok("S4e gain rises as n falls",all(sel_tab[k][5]<sel_tab[k+1][5] for k in range(5)))
ok("S4f dF rises as n falls",all(sel_tab[k][4]<sel_tab[k+1][4] for k in range(5)))

print("\n== S5 Off-types and mixing")
def offtype_series(r,e,yrs=10,x0=0.0):
    x=x0; s=[]
    for _ in range(yrs):
        x=(x+r*(1-x))*(1-e); s.append(x)
    return s
def steady(r,e): # x=(x+r(1-x))(1-e) -> x(1-(1-r)(1-e))=r(1-e)
    return r*(1-e)/(1-(1-r)*(1-e))
for r in (0.005,0.02):
    for e in (0.0,0.5,0.9):
        s=offtype_series(r,e,10)
        print(f"outcross r={r:.3f} rogue-eff e={e:.1f}: yr1={s[0]*100:.2f}% yr5={s[4]*100:.2f}% yr10={s[9]*100:.2f}% steady={steady(r,e)*100:.2f}%" if e<1 else "")
ok("S5a no roguing, r=2%: 10 yr off-type 18.3%",abs(offtype_series(0.02,0.0,10)[9]-(1-0.98**10))<1e-12 and abs((1-0.98**10)-0.1829)<1e-3)
ok("S5b steady state matches iteration",abs(offtype_series(0.02,0.5,400)[-1]-steady(0.02,0.5))<1e-9)
ok("S5c steady e=.9 r=.02 =0.2217% (0.002/0.902)",abs(steady(0.02,0.9)*100-0.2217)<0.001,f"{steady(0.02,0.9)*100:.4f}")
# threshing-floor carry-over
def carry(m,M): return m/(M+m)
print("Residue m kg of old variety on floor/sack/winnower into M kg of new lot:")
for m,M in ((0.2,50),(1,50),(1,200),(2,100)):
    print(f"  m={m} kg into M={M} kg -> {carry(m,M)*100:.2f}% off-type by mass")
ok("S5d 1 kg into 50 kg=1.96%",abs(carry(1,50)*100-1.9608)<1e-3)
ok("S5e 0.2 kg into 50 = 0.40%",abs(carry(0.2,50)*100-0.3984)<1e-3)

print("\n== S6 Seed viability equation  v = Ki - p/sigma ; log10 sigma = KE - CW*log10(m) - CH*t - CQ*t^2")
CONST={"wheat A (Ellis et al 2007)":(9.04,5.18,0.0351,0.000475),"wheat B (Ellis et al 1990, single-temp)":(9.42,5.86,0.0329,0.000478)}
def sigma(c,m,t): KE,CW,CH,CQ=c; return 10**(KE-CW*math.log10(m)-CH*t-CQ*t*t)
def days_to(c,m,t,Ki,vend):  # days until viability falls to vend (fraction)
    return (Ki-Phiinv(vend))*sigma(c,m,t)
Ki95=Phiinv(0.95)+0.0; Ki99=Phiinv(0.99)
print("Ki for 99% start:",round(Ki99,3)," for 95%:",round(Ki95,3))
ok("S6a probit 99%=2.326",abs(Ki99-2.3263)<1e-3)
ok("S6b probit 85%=1.036",abs(Phiinv(0.85)-1.0364)<1e-3)
view={}
for name,c in CONST.items():
    print(name)
    for m in (10,12,14,16):
        row=[]
        for t in (-18,0,10,20,30):
            d=days_to(c,m,t,Ki99,0.85); row.append(d/365.25)
            view[(name,m,t)]=d/365.25
        print(f"  m={m}%: years from 99% to 85%: "+"  ".join(f"{t}C={y:9.1f}" for t,y in zip((-18,0,10,20,30),row)))
# hand check one value
c=CONST["wheat B (Ellis et al 1990, single-temp)"]; ls=9.42-5.86*math.log10(12)-0.0329*20-0.000478*400
ok("S6c hand log10 sigma wheat B 12%,20C = 2.2475",abs(math.log10(sigma(c,12,20))-ls)<1e-12 and abs(ls-2.2477)<5e-3,f"{ls:.4f}")
print(" sigma wheat B 12% 20C =",round(sigma(c,12,20),1),"d; wheat A =",round(sigma(CONST['wheat A (Ellis et al 2007)'],12,20),1),"d")
# Harrington rule check: relative gain per 1 point moisture and per 5 C
for name,c in CONST.items():
    KE,CW,CH,CQ=c
    g_m=(12/11)**CW   # life ratio 11% vs 12%
    g_t=10**(CH*5+CQ*(10**2-5**2))  # life ratio 5C vs 10C
    # moisture drop needed to double life at 12%: 12*2^(-1/CW)
    m2=12*2**(-1/CW)
    print(f"{name}: 12%->11% life x{g_m:.2f}; 10C->5C life x{g_t:.2f}; to double life at 12% dry to {m2:.2f}% ({12-m2:.2f} points)")
ok("S6d 12->11% life factor wheat B = (12/11)^5.86 = 1.665",abs((12/11)**5.86-1.665)<0.005,f"{(12/11)**5.86:.3f}")
ok("S6d2 both sets: one moisture point gives x1.5-1.7 not x2",all(1.5<(12/11)**c[1]<1.7 for c in CONST.values()))
ok("S6e doubling life at 12% needs 1.3-1.5 moisture points, not 1",all(1.3<12-12*2**(-1/c[1])<1.55 for c in CONST.values()))
# storage scenarios: Alberta unheated shed ~ mean 5C in storage year?; kitchen 20C; cold cellar 2C; freezer -18
scen=[("heated house, 14% grain",14,20),("heated house, 12% grain",12,20),("cool dry cellar 5C, 12%",12,5),("cool dry cellar 5C, 14%",14,5),("sealed dry jar 5C, 10%",10,5),("unheated shed ~0C mean, 14%",14,0),("freezer -18C, 12% sealed",12,-18)]
print("Years from 99% germination down to 85% / to 50% (two constant sets)")
scen_out=[]
for nm,m,t in scen:
    r=[]
    for c in CONST.values():
        r.append((days_to(c,m,t,Ki99,0.85)/365.25,days_to(c,m,t,Ki99,0.50)/365.25))
    scen_out.append((nm,m,t,r))
    print(f" {nm:30s} A: {r[0][0]:7.1f} / {r[0][1]:7.1f}   B: {r[1][0]:7.1f} / {r[1][1]:7.1f}")
ok("S6f drier+cooler always lasts longer",view[("wheat A (Ellis et al 2007)",10,0)]>view[("wheat A (Ellis et al 2007)",12,0)]>view[("wheat A (Ellis et al 2007)",12,10)]>view[("wheat A (Ellis et al 2007)",12,20)])
ok("S6g two constant sets agree within factor 3 in the 10-14% / 0-30C grid",all(0.33<view[(list(CONST)[0],m,t)]/view[(list(CONST)[1],m,t)]<3 for m in (10,12,14,16) for t in (0,10,20,30)),)
ratios=[view[(list(CONST)[0],m,t)]/view[(list(CONST)[1],m,t)] for m in (10,12,14,16) for t in (0,10,20,30)]
print(" ratio A/B across grid min=%.2f max=%.2f"%(min(ratios),max(ratios)))

print("\n== S7 Germination test confidence (Wilson 95%) and detection")
def wilson(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return c-h,c+h
for k,n in ((18,20),(45,50),(90,100),(180,200),(360,400)):
    lo,hi=wilson(k,n); print(f" {k}/{n}: {100*k/n:.0f}%  95% interval {lo*100:.1f}-{hi*100:.1f}  (+/- {(hi-lo)*50:.1f})")
lo,hi=wilson(18,20)
ok("S7a 18/20 interval 69.9-97.2",abs(lo*100-69.9)<0.2 and abs(hi*100-97.2)<0.2,f"{lo*100:.2f}-{hi*100:.2f}")
lo,hi=wilson(16,20); ok("S7a2 16/20 interval 58.4-91.9",abs(lo*100-58.4)<0.1 and abs(hi*100-91.9)<0.1,f"{lo*100:.2f}-{hi*100:.2f}")
lo,hi=wilson(90,100); ok("S7b 90/100 interval 82.6-94.5",abs(lo*100-82.6)<0.2 and abs(hi*100-94.5)<0.2,f"{lo*100:.2f}-{hi*100:.2f}")
def n_for(hw,p=0.9,z=1.96): return math.ceil(z*z*p*(1-p)/hw**2)
print(" n for +/-5 points at 90%:",n_for(0.05)," at 95%:",n_for(0.05,0.95)," +/-3 points at 90%:",n_for(0.03))
ok("S7c n for +/-5 at 90% = 139",n_for(0.05)==139)
# power: probability that a test of n seeds reads below a 'retest line' L% when true germination is g
def binom_cdf(k,n,p):
    return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(0,k+1))
print(" Chance a 100-seed test reads <=88 when true germination is g:")
pw={}
for g in (0.95,0.92,0.90,0.85,0.80,0.70):
    pw[g]=binom_cdf(88,100,g); print(f"  true {g*100:.0f}%: {pw[g]*100:.1f}%")
ok("S7d true 95% -> false alarm ~1-2%",pw[0.95]<0.03,f"{pw[0.95]:.4f}")
ok("S7e true 80% -> alarm >95%",pw[0.80]>0.95,f"{pw[0.80]:.4f}")
ok("S7f true 90% -> alarm 29.7% (normal approx with continuity: Phi(-0.5)=0.309)",abs(pw[0.90]-Phi((88.5-90)/3))<0.02,f"{pw[0.90]:.4f}")

print("\n== S8 Reserve against consecutive failed seasons")
def p_run(q,j,Y):  # probability of at least one run of >=j consecutive failures in Y years (DP)
    # state: current run length 0..j-1 ; absorbing at j
    st=[1.0]+[0.0]*(j-1); hit=0.0
    for _ in range(Y):
        new=[0.0]*j
        for r,pr in enumerate(st):
            if pr==0: continue
            new[0]+=pr*(1-q)
            if r+1==j: hit+=pr*q
            else: new[r+1]+=pr*q
        st=new
    return hit
def mc_run(q,j,Y,n=200000):
    random.seed(7); c=0
    for _ in range(n):
        run=0; h=False
        for _ in range(Y):
            if random.random()<q:
                run+=1
                if run>=j: h=True;break
            else: run=0
        c+=h
    return c/n
runtab={}
for q in (0.03,0.10,0.21):
    for j in (1,2,3):
        runtab[(q,j)]=p_run(q,j,20)
    print(f" q={q:.2f}: 20 y chance of a run of >=1/2/3 failed seasons: "+"  ".join(f"{runtab[(q,j)]*100:5.1f}%" for j in (1,2,3)))
ok("S8a DP vs Monte Carlo q=.21 j=2",abs(p_run(0.21,2,20)-mc_run(0.21,2,20))<0.01,f"{p_run(0.21,2,20):.4f}")
ok("S8b q=.21 j=1 = 1-(0.79)^20",abs(runtab[(0.21,1)]-(1-0.79**20))<1e-12)
ok("S8b reserve overrun values quoted: q=.10 run>=4 0.15%, q=.21 run>=4 2.6%, q=.03 run>=3 0.05%, q=.03 run>=2 1.7%",abs(p_run(0.10,4,20)-0.00154)<1e-4 and abs(p_run(0.21,4,20)-0.02634)<1e-4 and abs(p_run(0.03,3,20)-0.00047)<1e-5 and abs(runtab[(0.03,2)]-0.017)<0.001)
ok("S8c longer run is rarer",runtab[(0.21,1)]>runtab[(0.21,2)]>runtab[(0.21,3)])
# reserve cost: seed for one sowing = 1/m of one harvest; keep j sowings
print(" Reserve cost as share of one normal harvest (m-fold yield): j sowings reserved = j/m")
for m in (6,8,10,15):
    print(f"  m={m}: 1 year {100/m:.1f}%  2 years {200/m:.1f}%  3 years {300/m:.1f}%")
ok("S8d m=8, 2 years = 25%",abs(200/8-25)<1e-9)
# years of storage needed vs viability: seed held 2 yrs must still be >=85% -> check viability scenarios
need_years=[1,2,3,5]
print(" Years in store before a reserve is >=85% (needs scenario S6 life):")
for nm,m,t,r in scen_out:
    print(f"  {nm:32s} 85% life A={r[0][0]:6.1f} B={r[1][0]:6.1f} y -> holds a {'5' if min(r[0][0],r[1][0])>=5 else ('3' if min(r[0][0],r[1][0])>=3 else ('2' if min(r[0][0],r[1][0])>=2 else '1' ))}-year reserve by both sets")

print("\n== S9 Bulking from a small founder lot (no eating, one lot, re-sown whole each year)")
def bulk2(kg0,germ,fold=8.0,rate=100.0,surv_ref=0.85,germ_ref=0.95,yrs=6,keep_frac=0.0):
    """Seed rate scales so that same plants/m2 is reached: rate_eff = rate * (germ_ref/germ) for a weak lot. Harvest = fold * kg sown (fold per kg sown at the reference rate). Keep fraction held back as reserve."""
    res=[]; kg=kg0; g=germ; reserve=0.0
    for y in range(1,yrs+1):
        rate_eff=rate*min(germ_ref/g,3.0)
        area=kg/rate_eff   # ha
        harvest=area*fold*rate   # yield per ha = fold x reference rate; a weak lot sown thicker covers less area
        keep=keep_frac*harvest
        res.append((y,kg,area,harvest))
        reserve+=keep
        kg=harvest-keep; g=germ_ref
    return res,reserve
for kg0,g in ((0.5,0.95),(0.5,0.40),(5,0.60)):
    r,rs=bulk2(kg0,g,fold=8.0)
    print(f" founder {kg0} kg at {g*100:.0f}% germ, 8-fold: "+"; ".join(f"yr{y}: sow {kg:.1f}kg on {a:.3f}ha -> {h:.1f}kg" for y,kg,a,h in r[:5]))
r,_=bulk2(0.5,0.95,fold=8.0)
ok("S9a 0.5 kg yr1 area 0.005 ha",abs(r[0][2]-0.005)<1e-9)
ok("S9b yr3 sow 32 kg",abs(r[2][1]-32.0)<1e-9)
rw,_=bulk2(0.5,0.40,fold=8.0)
ok("S9b2 weak lot (40%) yr1 harvest = 0.5*0.40/0.95*8 = 1.684 kg",abs(rw[0][3]-0.5*0.40/0.95*8)<1e-9,f"{rw[0][3]:.4f}")
def yrs_to_area(kg0,g,target_ha,fold,keep_frac):
    r,_=bulk2(kg0,g,fold=fold,yrs=15,keep_frac=keep_frac)
    for y,kg,a,h in r:
        if a>=target_ha: return y
    return None
print(" Years until sowing area >= 10 ha:")
for kg0,g in ((0.5,0.95),(0.5,0.40),(2,0.95),(10,0.95)):
    for fold in (5,8,12):
        print(f"  {kg0} kg, {g*100:.0f}% germ, {fold}-fold, keep 20%: {yrs_to_area(kg0,g,10,fold,0.20)} y ; keep 0: {yrs_to_area(kg0,g,10,fold,0.0)} y")
ok("S9c 0.5 kg 8-fold keep0 reaches 10ha in 5 y",yrs_to_area(0.5,0.95,10,8,0.0)==5)
ok("S9d lower fold takes longer",yrs_to_area(0.5,0.95,10,5,0.2)>=yrs_to_area(0.5,0.95,10,12,0.2))
json.dump({"inbreed":{str(k):v for k,v in tab.items()},"scen":[(a,b,c,d) for a,b,c,d in scen_out],"view":{f"{k[0]}|{k[1]}|{k[2]}":v for k,v in view.items()}},open("review/calc/a02_seed_saving_fig_data.json","w"))
print("\nALL CHECKS PASSED")
