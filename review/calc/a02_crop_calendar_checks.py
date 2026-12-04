"""A02 crop calendar, frost odds and variety choice. Run: python3 -I review/calc/a02_crop_calendar_checks.py
Every constant marked ASSUMED is the author's, not measured. Sources read 2026-12-04:
 [M] Manitoba Agriculture, Agricultural Climate of Manitoba (days to maturity, base temps, frost percentile dates).
 [S] Miller, Lanier, Brandt, MSU Extension MT200103AG (GDD base 0 C from seeding, Saskatchewan data, Table 1).
The simulated climate is an ILLUSTRATIVE central-Alberta-like climate tuned (by the author) to the Vol02 Ch2 s1.1 ranges; it is not fitted to a station."""
import numpy as np, math, sys, warnings, json
warnings.filterwarnings('ignore')
from scipy import stats
rng=np.random.default_rng(20261204)
NY=20000
PASS=0
def chk(name,cond,detail=""):
    global PASS
    print(("PASS " if cond else "FAIL ")+name+(" | "+detail if detail else ""))
    if not cond: sys.exit(1)
    PASS+=1
import datetime
def date(doy): return (datetime.date(2001,1,1)+datetime.timedelta(days=int(round(doy))-1)).strftime("%b %d")

# ---------- C1 hand GDD example from [S] (33 F low, 67 F high, base 32 F = 18 DD F) and unit conversion
ddF=(67+33)/2-32; chk("C1 source example 18 DD F",ddF==18)
chk("C1 18 DD F = 10 DD C",abs(ddF*5/9-10)<1e-9)
# base conversion: 5 C degree-days from a day of mean T: 0-base minus 5-base = min(T,5) if T>0
for T in (3,5,12):
    d0=max(0,T-0); d5=max(0,T-5); print(f"  mean {T} C: GDD0 {d0} GDD5 {d5}")
chk("C1 GDD0-GDD5 equals 5 on any day with mean >=5",(12-0)-(12-5)==5)

# ---------- climate model (ASSUMED parameters, tuned in section C2)
Tm,A,PEAK=2.8,13.0,200           # annual mean, amplitude, day of warmest mean (Jul 19)
PHI=0.75                         # daily AR(1) persistence
SW=3.4+1.9*np.cos(2*np.pi*(np.arange(1,366)-15)/365)   # sd of daily-mean anomaly: ~5.3 C in mid-Jan, ~1.5 C in mid-Jul (ASSUMED shape)
SY=1.0                           # year-to-year anomaly sd, C
DTR,SETA=13.0,2.0                # mean daily range and sd of Tmin noise (ASSUMED)
D=np.arange(1,366)
clim=Tm+A*np.cos(2*np.pi*(D-PEAK)/365)
a=np.zeros((NY,365)); e=rng.standard_normal((NY,365))*SW[None,:]*math.sqrt(1-PHI**2)
a[:,0]=rng.standard_normal(NY)*SW[0]
for i in range(1,365): a[:,i]=PHI*a[:,i-1]+e[:,i]
yr=rng.standard_normal((NY,1))*SY
Tmean=clim[None,:]+a+yr
Tmin=Tmean-DTR/2+rng.standard_normal((NY,365))*SETA
Tmax=Tmean+DTR/2+rng.standard_normal((NY,365))*SETA*0.5
Tmax=np.maximum(Tmax,Tmin+1.0)
Tavg=(Tmax+Tmin)/2

def last_spring(th):
    m=(Tmin[:,59:213]<=th)   # day 60 (Mar 1) to day 213
    idx=np.where(m.any(1),151-np.argmax(m[:,::-1],1)-0,0)
    # position of last True in 0..152 -> doy = 60+pos
    pos=m.shape[1]-1-np.argmax(m[:,::-1],1)
    return np.where(m.any(1),60+pos,60)
def first_fall(th):
    m=(Tmin[:,213:330]<=th)
    pos=np.argmax(m,1)
    return np.where(m.any(1),214+pos,330)
LS0,FF0=last_spring(0.0),first_fall(0.0)
LS2,FF2=last_spring(-2.0),first_fall(-2.0)
print("\nC2 calibration of the illustrative climate (frost = screen Tmin <= 0 C)")
def pct(x,q): return float(np.percentile(x,q))
print(f"  last spring frost 0C: median {date(pct(LS0,50))}  75th pct {date(pct(LS0,75))}  90th pct {date(pct(LS0,90))}  sd {LS0.std():.1f} d")
print(f"  first fall frost 0C: median {date(pct(FF0,50))}  25th pct {date(pct(FF0,25))}  10th pct {date(pct(FF0,10))}  sd {FF0.std():.1f} d")
FFP=FF0-LS0
print(f"  frost-free period: mean {FFP.mean():.0f} d, 10th pct {pct(FFP,10):.0f}, 25th pct {pct(FFP,25):.0f}, 90th {pct(FFP,90):.0f}")
G5=np.maximum(0,Tavg-5)[:,120:273].sum(1)   # May 1 to Sep 30
G0=np.maximum(0,Tavg)[:,120:273].sum(1)
print(f"  GDD base 5 C, May 1-Sep 30: mean {G5.mean():.0f}, 10th pct {pct(G5,10):.0f}, sd {G5.std():.0f}")
print(f"  GDD base 0 C, May 1-Sep 30: mean {G0.mean():.0f}, 10th pct {pct(G0,10):.0f}")
print(f"  July mean {Tmean[:,181:212].mean():.1f} C, January mean {Tmean[:,0:31].mean():.1f} C, annual mean {Tmean.mean():.1f} C")
# Targets: Vol02: last frost mid-late May, first fall early-mid Sept, frost-free 90-115; [M] 25% risk ~ +8 d, 10% >= +13 d after median
chk("C2 median last frost between May 10 and May 31",pct(LS0,50)>=130 and pct(LS0,50)<=151,date(pct(LS0,50)))
chk("C2 median first frost between Aug 28 and Sep 25",pct(FF0,50)>=240 and pct(FF0,50)<=268,date(pct(FF0,50)))
chk("C2 mean frost-free period 90-125 d",90<=FFP.mean()<=125,f"{FFP.mean():.0f}")
d25=pct(LS0,75)-pct(LS0,50); d10=pct(LS0,90)-pct(LS0,50)
print(f"  late-frost tail: 25% risk is median+{d25:.1f} d, 10% risk is median+{d10:.1f} d  (Manitoba: about +8 d and >= +13 d)")
chk("C2 tail shape within a factor 1.6 of Manitoba (+8, +13)",8/1.6<=d25<=8*1.6 and 13/1.6<=d10<=13*1.6)

# ---------- C3 [M] percentile arithmetic: normal approximation check of published dates
sd_M=8/stats.norm.ppf(0.75); d10_M=stats.norm.ppf(0.90)*sd_M
print(f"\nC3 [M]: 25% risk +8 d implies sd {sd_M:.1f} d; the 10% risk then falls {d10_M:.1f} d after the median (published: later than May 28 vs median about May 15 = +13 d or more)")
chk("C3 normal model reproduces +13 d or more at 10%",d10_M>=13-1,f"{d10_M:.1f}")

# ---------- C4 GDD to maturity from sowing. Two requirement cases (see chapter s8.5):
#  S = [S] Saskatchewan stage 8.9 range midpoint, base 0 C (source GDD).  P = requirement tuned so the model's median days from a May 15
#  sowing equals the mean of the Vol02 Ch2 s2.1 and [M] Table 1 midpoints (published-days anchor).
CROPS={"Barley":(1269,1522),"Spring wheat":(1538,1665),"Oats":(1483,1738),"Flax":(1603,1801)}
ANCH={"Barley":((80+95)/2+(60+90)/2)/2,"Spring wheat":((95+115)/2+(90+100)/2)/2,"Oats":((90+105)/2+(85+88)/2)/2,"Flax":((90+100)/2+(85+100)/2)/2}
CEN=304   # accumulate to Oct 31 (day 304); later = not mature
def mature_day(sow,req,base=0.0):
    g=np.maximum(0,Tavg-base)[:,sow-1:CEN]
    cs=np.cumsum(g,1); hit=cs>=req; ok=hit.any(1); pos=np.argmax(hit,1)
    return np.where(ok,sow+pos,999)
def med_days(sow,req):
    m=mature_day(sow,req); return float(np.median(np.where(m==999,CEN+30,m)-sow))
def anchor(days,sow=135):
    lo,hi=500.0,2500.0
    for _ in range(40):
        mid=(lo+hi)/2
        if med_days(sow,mid)<days: lo=mid
        else: hi=mid
    return (lo+hi)/2
REQ={}
for cn,(lo,hi) in CROPS.items():
    REQ[cn]={"S":((lo+hi)/2),"P":anchor(ANCH[cn])}
print("C4 requirements (GDD base 0 C from seeding) in the two cases:")
for cn in CROPS:
    print(f"  {cn:13s} source midpoint {REQ[cn]['S']:.0f}   published-days anchor ({ANCH[cn]:.1f} d from May 15) {REQ[cn]['P']:.0f}  ratio {REQ[cn]['P']/REQ[cn]['S']:.2f}")
chk("C4 anchored requirement is below the source requirement for every crop",all(REQ[c]['P']<REQ[c]['S'] for c in CROPS))
SOW=[("Apr 25",115),("May 5",125),("May 15",135),("May 25",145),("Jun 5",156)]
def fmt(m):
    mm=np.where(m==999,np.inf,m)
    med=np.percentile(mm,50); p90=np.percentile(mm,90)
    f=lambda v: date(v) if np.isfinite(v) else ">Oct 31"
    return f(med),f(p90),float(np.mean(m==999))
mat_med={}; tab={}; FF1=first_fall(-1.0)
for case in ("S","P"):
    print(f"\nC4/C5 case {case}: median and 90th-percentile maturity date; P(mature + 7 d margin before first 0 C frost) / P(before first -2 C frost, no margin)")
    for cn in CROPS:
        req=REQ[cn][case]
        for sn,sd in SOW:
            m=mature_day(sd,req); a,b,nm=fmt(m)
            p0=float(np.mean(m+7<FF0)); p2=float(np.mean(m<FF2))
            tab[(case,cn,sn)]=(p0,p2); mat_med[(case,cn,sn)]=float(np.median(np.where(m==999,CEN+30,m)))
            print(f"  {cn:13s} sow {sn:6s}: median {a:8s} 90th {b:8s} not-by-Oct31 {nm*100:4.1f}%  safe {p0*100:4.0f}% / {p2*100:3.0f}%")
for case in ("S","P"):
    chk(f"C4 case {case}: earlier sowing matures earlier for every crop",all(mat_med[(case,c,'Apr 25')]<mat_med[(case,c,'May 15')]<mat_med[(case,c,'Jun 5')] for c in CROPS))
    chk(f"C5 case {case}: safe probability falls with later sowing (all crops)",all(tab[(case,c,'Apr 25')][0]>=tab[(case,c,'May 15')][0]>=tab[(case,c,'Jun 5')][0] for c in CROPS))
    chk(f"C5 case {case}: barley safer than wheat at May 15",tab[(case,'Barley','May 15')][0]>tab[(case,'Spring wheat','May 15')][0])
chk("C5 anchored case is safer than source case for wheat May 15",tab[("P","Spring wheat","May 15")][0]>tab[("S","Spring wheat","May 15")][0])
chk("C4 model reproduces its anchor",abs(med_days(135,REQ['Spring wheat']['P'])-ANCH['Spring wheat'])<=1.0)

# ---------- C6 delay penalty
print("\nC6 delay penalty: median maturity date moves how many days per day of sowing delay")
pen={}
for case in ("S","P"):
    for cn in CROPS:
        req=REQ[cn][case]
        mm=lambda sd: float(np.median(np.where(mature_day(sd,req)==999,CEN+30,mature_day(sd,req))))
        a1,a2,a3=mm(115),mm(135),mm(156)
        pen[(case,cn)]=((a2-a1)/20,(a3-a2)/21)
        print(f"  case {case} {cn:13s} Apr25->May15: {pen[(case,cn)][0]:.2f} d/d   May15->Jun5: {pen[(case,cn)][1]:.2f} d/d")
for case in ("S","P"):
    chk(f"C6 case {case}: late-sowing penalty exceeds early-sowing penalty (wheat)",pen[(case,"Spring wheat")][1]>pen[(case,"Spring wheat")][0])
    chk(f"C6 case {case}: early-sowing penalty below 1.0 (wheat)",pen[(case,"Spring wheat")][0]<1.0)

# ---------- C7 base conversion
print("\nC7 base conversion in the simulation (wheat, sown May 15)")
for case in ("S","P"):
    req=REQ["Spring wheat"][case]
    cs0=np.cumsum(np.maximum(0,Tavg)[:,134:CEN],1); cs5=np.cumsum(np.maximum(0,Tavg-5)[:,134:CEN],1)
    hit=cs0>=req; pos=np.argmax(hit,1); ok=hit.any(1)
    g5=cs5[np.arange(NY),pos][ok]
    print(f"  case {case}: {req:.0f} GDD0 corresponds to {g5.mean():.0f} GDD5 (sd {g5.std():.0f}) after {pos[ok].mean()+1:.0f} days")
    if case=="P": chk("C7 anchored wheat requirement in GDD5 is of the same order as the [M] 'about 1,200'",800<=g5.mean()<=1300,f"{g5.mean():.0f}")
print(f"  season GDD5 May 1-Sep 30 in the model: mean {G5.mean():.0f}; [M] gives 1,347-1,860 for agro-Manitoba, so the model climate is cooler than Manitoba's cropland")

# ---------- C8 spreading: staggered sowings, mixed crops
print("\nC8 insurance by spreading: fraction of seed area that matures before the first 0 C frost with 7 d margin")
res={}
for case in ("S","P"):
    rq=REQ["Spring wheat"][case]; rb=REQ["Barley"][case]
    w15=(mature_day(135,rq)+7<FF0).astype(float)
    t3=((mature_day(125,rq)+7<FF0).astype(float)+(mature_day(135,rq)+7<FF0)+(mature_day(145,rq)+7<FF0))/3
    mix=((mature_day(135,rq)+7<FF0).astype(float)+(mature_day(135,rb)+7<FF0))/2
    mix3=((mature_day(135,rq)+7<FF0).astype(float)+(mature_day(135,rb)+7<FF0)+(mature_day(135,REQ['Oats'][case])+7<FF0))/3
    res[case]=(w15,t3,mix,mix3)
    for nm,v in (("wheat all May 15",w15),("wheat 3 sowings May 5/15/25",t3),("half wheat + half barley, May 15",mix),("third each wheat, barley, oats, May 15",mix3)):
        print(f"  case {case}: {nm:42s} mean fraction {v.mean():.2f}  nothing mature {np.mean(v==0)*100:5.1f}%  under half {np.mean(v<0.5)*100:5.1f}%")
    chk(f"C8 case {case}: mixing wheat with barley cuts total-failure years",np.mean(mix==0)<np.mean(w15==0))
    chk(f"C8 case {case}: three sowings of wheat do not raise total-failure years",np.mean(t3==0)<=np.mean(w15==0)+1e-9)

# ---------- C9 sowing capacity -> spread of sowing dates
print("\nC9 days to sow an area, then the late-plot penalty")
for ha,cap in ((0.5,0.35),(2.0,0.35),(5.0,0.35),(5.0,0.8)):
    days=ha/cap; print(f"  {ha} ha at {cap} ha/day (ASSUMED sow and harrow rate): {days:.1f} working days; last plot is {days-1:.1f} d later than first")
chk("C9 5 ha at 0.35 ha/day takes about 14 working days",abs(5/0.35-14.29)<0.01)
for case in ("S","P"):
    rq=REQ["Spring wheat"][case]
    pA=float(np.mean(mature_day(125,rq)+7<FF0)); pB=float(np.mean(mature_day(139,rq)+7<FF0))
    print(f"  case {case}: wheat first plot May 5 safe {pA*100:.0f}% ; last plot May 19 safe {pB*100:.0f}% (loss {100*(pA-pB):.0f} points)")
    chk(f"C9 case {case}: last plot no safer than first",pB<=pA)

# ---------- C10 potatoes. (a) emergence exposure; (b) haulm age at first fall frost
print("\nC10a potato tops frost exposure after emergence (damaging threshold Vol02: -1 C; GDD base 7 C to emergence ASSUMED); window ends Jul 1")
rowsP={}
doyv=np.arange(1,366)[None,:]
for need in (100,150,200):
    for sn,sd in (("May 5",125),("May 15",135),("May 25",145)):
        cs=np.cumsum(np.maximum(0,Tavg-7)[:,sd-1:],1)
        pos=np.argmax(cs>=need,1)+sd
        mask=(doyv>=pos[:,None])&(doyv<=182)&(Tmin<=-1.0)
        p=float(mask.any(1).mean()); rowsP[(need,sn)]=(float(pos.mean()),p)
        print(f"  needs {need} GDD7: plant {sn}: mean emergence {date(pos.mean())}, P(tops hit by a -1 C frost, emergence to Jul 1) {p*100:.1f}%")
chk("C10a later planting does not raise exposure (need 100)",rowsP[(100,'May 25')][1]<=rowsP[(100,'May 5')][1]+1e-9)
print("\nC10b age of potato haulm (days from planting) at the first -1 C frost")
for sn,sd in (("May 5",125),("May 15",135),("May 25",145),("Jun 5",156)):
    age=FF1-sd
    print(f"  plant {sn}: median {np.median(age):.0f} d, 10th pct {np.percentile(age,10):.0f} d, P(haulm younger than 90 d) {np.mean(age<90)*100:.0f}%, younger than 110 d {np.mean(age<110)*100:.0f}%, younger than 130 d {np.mean(age<130)*100:.0f}%")
age15=FF1-135; chk("C10b median haulm age at frost is less than the [M] upper range 140",np.median(age15)<140)

# ---------- C15 early-sowing risk: frost on emerged cereal seedlings (Vol02 s1.2: damaging about -3 to -5 C, UNVERIFIED)
print("\nC15 chance a screen frost of -3 C or colder hits emerged cereal seedlings (emergence at 140 GDD base 0 C from sowing, ASSUMED from [S] 125-160 for wheat; window to Jun 15)")
R15={}
for sn,sd in SOW:
    cs=np.cumsum(np.maximum(0,Tavg)[:,sd-1:],1); pos=np.argmax(cs>=140,1)+sd
    for th in (-3.0,-5.0):
        mask=(doyv>=pos[:,None])&(doyv<=166)&(Tmin<=th)
        R15[(sn,th)]=float(mask.any(1).mean())
    print(f"  sow {sn:6s}: mean emergence {date(pos.mean())}  P(Tmin<=-3 after emergence) {R15[(sn,-3.0)]*100:4.1f}%   P(Tmin<=-5) {R15[(sn,-5.0)]*100:4.1f}%")
chk("C15 seedling frost risk falls as sowing is delayed",R15[("Apr 25",-3.0)]>=R15[("May 25",-3.0)])
chk("C15 -5 C is rarer than -3 C",all(R15[(sn,-5.0)]<=R15[(sn,-3.0)] for sn,_ in SOW))

# ---------- C11 own-log precision
sdLS=LS0.std()
print(f"\nC11 standard error of the mean last-frost date from n years of your own log (sd {sdLS:.1f} d):")
for n in (1,3,5,10):
    se=sdLS/math.sqrt(n); print(f"  n={n:2d}: SE {se:.1f} d, 95% half-width {1.96*se:.1f} d")
SDdiff=3.5
for n in (1,3):
    print(f"  paired against a reference thermometer, n={n}: 95% half-width of the site offset {1.96*SDdiff/math.sqrt(n):.1f} d (sd of difference {SDdiff} d ASSUMED)")
chk("C11 three-year mean still uncertain by more than 5 d (95%)",1.96*sdLS/math.sqrt(3)>5)

# ---------- C12 strip trial replicate number
def n_per_arm(delta,sd,alpha=0.05,power=0.8):
    return 2*((stats.norm.ppf(1-alpha/2)+stats.norm.ppf(power))**2)*sd**2/delta**2
print("\nC12 strips needed per variety to see a maturity-date difference:")
for dl,sdv in ((5,2.0),(3,2.0),(5,3.0)):
    n=n_per_arm(dl,sdv); print(f"  difference {dl} d, strip-to-strip sd {sdv} d (ASSUMED): {n:.2f} -> {math.ceil(n)} strips per variety (normal approximation; add one for small samples)")
chk("C12 5 d / 2 d needs 3 strips",math.ceil(n_per_arm(5,2.0))==3)

# ---------- C13 day length
lat=math.radians(52.3)
def daylen(doy):
    decl=math.radians(23.44)*math.sin(2*math.pi*(doy-81)/365)
    c=-math.tan(lat)*math.tan(decl)
    return 24/math.pi*math.acos(max(-1,min(1,c)))
print(f"\nC13 day length at 52.3 N (geometric, no refraction): Jun 21 {daylen(172):.1f} h, May 15 {daylen(135):.1f} h, Sep 15 {daylen(258):.1f} h")
chk("C13 June day length 16.0-17.5 h (Vol02 says about 17)",16.0<=daylen(172)<=17.5)

# ---------- C14 Vol02 vs [M]
VOL={"Barley":(80,95),"Oats":(90,105),"Spring wheat":(95,115),"Field peas":(85,100),"Potatoes":(90,120),"Faba":(100,120),"Flax":(90,100)}
MB={"Barley":(60,90),"Oats":(85,88),"Spring wheat":(90,100),"Field peas":(90,100),"Potatoes":(110,140),"Faba":(105,115),"Flax":(85,100)}
print("\nC14 days to maturity, Vol02 Ch2 s2.1 vs [M] Table 1")
for k in VOL:
    v,m=VOL[k],MB[k]; ov=min(v[1],m[1])-max(v[0],m[0])
    print(f"  {k:13s} Vol02 {v[0]}-{v[1]}  [M] {m[0]}-{m[1]}  overlap {max(ov,0)} d {'NO OVERLAP' if ov<0 else ''}")
chk("C14 potatoes overlap only 10 d",min(120,140)-max(90,110)==10)
chk("C14 oats ranges do not overlap",min(105,88)-max(90,85)<0)
print("  model median days from May 15 sowing, case S: "+", ".join(f"{c} {mat_med[('S',c,'May 15')]-135:.0f}" for c in CROPS)+" | case P: "+", ".join(f"{c} {mat_med[('P',c,'May 15')]-135:.0f}" for c in CROPS))
print(f"\nALL {PASS} CHECKS PASS")
# ---------- figure data (read by a02_crop_calendar_make_figures.py)
fig={"tab":{f"{k[0]}|{k[1]}|{k[2]}":v for k,v in tab.items()},"sow":[s_ for s_,_ in SOW],
 "ff0q":{str(q):float(np.percentile(FF0,q)) for q in (10,25,50)},"ls0q":{str(q):float(np.percentile(LS0,q)) for q in (50,75,90)}}
curve={}
for case in ("S","P"):
    for cn in ("Spring wheat","Barley"):
        pts=[]
        for sd in range(115,161,5):
            m=mature_day(sd,REQ[cn][case]); mm=np.where(m==999,np.inf,m)
            pts.append([sd,float(np.percentile(mm,50)) if np.isfinite(np.percentile(mm,50)) else None,float(np.mean(m+7<FF0))])
        curve[f"{case}|{cn}"]=pts
fig["curve"]=curve
json.dump(fig,open("review/calc/a02_crop_calendar_fig_data.json","w"))
