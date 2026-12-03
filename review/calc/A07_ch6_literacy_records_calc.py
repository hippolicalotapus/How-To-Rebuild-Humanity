"""A07 Ch6A calculations: primer audit, test rules, placement statistics, school time,
teacher continuity, copy errors, check digits, archive redundancy, paper, shelves.
Run: python3 review/calc/A07_ch6_literacy_records_calc.py > review/calc/A07_ch6_literacy_records_calc_output.txt
Fixed seeds. Assumptions are marked ASSUMED in the output."""
import math, itertools
from math import comb
import numpy as np
PASS=FAIL=0
def ok(c,m):
    global PASS,FAIL
    if c: PASS+=1
    else: FAIL+=1; print("  FAIL:",m)
def H(t): print("\n=== "+t+" ===")

# ---------------- T1 primer audit (original Vol07 pass-4 corrected primer)
H("T1 primer decodability audit")
DIG=["sh","ch","th","ck","ng","ee","oo","ai","oa","ar","or"]
# page: (new graphemes, new irregular words, word row, sentence)
P=[
 (list("sat"),[],"sat at tat","A cat sat"),
 (list("pin"),[],"pit tip pin nip tin sit","A pin sat in a tin"),
 (list("md"),["the"],"mad dad did man tap","Dad did tap the tin"),
 (list("gock"),["I","to"],"got cot dog cap kid","I got a cap to tap"),
 (list("eur"),["is"],"red run cup net rug","The dog is on the rug"),
 (list("hbfl"),["he","she","be"],"hen bed fan log fit hot","The hen is in the bed"),
 (list("jvwxyz"),["we","you","was"],"jam van win box yes zip","We win a box"),
 (["sh","ch","th"],["said","of"],"ship shop chop thin then chin","She said the ship is thin"),
 (["ck","ng"],["do","have"],"duck sock king song long","You have a duck"),
 (["ee","oo"],["are","one","two"],"see tree feet moon food","We see two feet"),
 (["ai","oa"],["they","my"],"rain tail boat coat road","My boat is on the road"),
 (["ar","or"],[],"farm car fork corn barn","The corn is in the barn"),
 ([],[],"","You said one is two"),
 ([],[],"","One hen has two eggs"),
]
def segment(w,gr):
    w=w.lower(); out=[]; i=0
    while i<len(w):
        if w[i:i+2] in gr and w[i:i+2] in DIG: out.append(w[i:i+2]); i+=2
        elif w[i] in gr: out.append(w[i]); i+=1
        else: return None
    return out
taught=set(); irr={"a"}  # 'a' taught as a word on page 1
viol=[]; per_page=[]
for n,(g,ir,row,sent) in enumerate(P,1):
    taught|=set(g); irr|={x.lower() for x in ir}
    bad=[]
    for w in (row+" "+sent).split():
        wl=w.lower()
        if wl in irr: continue
        if segment(wl,taught) is None: bad.append(w)
    per_page.append((n,len(taught),len(irr)-1,bad))
    print(f"  page {n:2d}: graphemes taught {len(taught):2d}, irregular words {len(irr)-1:2d}, not yet decodable: {bad}")
    viol+=[(n,b) for b in bad]
print("  violations:",viol)
ok(viol==[(1,"cat")],"only violation is cat on page 1")
ok((1,"cat") in viol,"page 1 uses c before it is taught")
ok(len(taught)==36 and "q" not in taught,"36 graphemes: 25 letters (q is never taught) + 11 digraphs")
irregular_total=len(irr)-1
print("  total irregular words taught on pages (excluding 'a'):",irregular_total)
orig21={"the","a","i","to","you","was","said","are","of","one","two","have","they","do","we","he","she","me","be","is","his"}
print("  in original 21-word list but not in primer:",sorted(orig21-irr),"; in primer but not in list:",sorted(irr-orig21))
ok(sorted(orig21-irr)==["his","me"],"missing me, his")
print("  'has' is spelled with taught letters but says /haz/ (z-sound); treat as irregular word")

# ---------------- T2 author word bank (ASSUMED list; short-vowel regular words only)
H("T2 decodable word bank by page (author's list, ASSUMED regular pronunciation)")
WL="""sat sit sip sap sin tap tip tin tan pat pit pin pan pen nap nip nit an at in it ant pant past spin span spit snap snip stop
mad dad did man map mat met men mud mug mop mix dim din dot dog got cot cod cop cap kid kit kin can cat cut cup cub nod not net nun
run rug rut red rip rod rat ran rap rib rim rot ram ten tub tug tun nut sun sum sub sad set sob sock sack sick suck pick pack peck deck dock duck tick tuck kick
hen hot hog hat hit him hum hut hid had hug bed bad bag big bit bin bug bun bus bob fan fat fit fin fun fig fog fed fix fox lap lip lit log lot lid led leg
jam jug jet jog job van vet vat win wet wig web wag yes yet yam zip zap box ax six wax fix
ship shop shed shin shot shut shell chip chop chin chat check much such then them this that than thin thick thud math moth bath path
king ring sing song long lung sang rang hang bang
see bee feed feet seed need tree deep keep weed moon food pool soon spoon tooth roof
rain tail pain mail nail sail wait boat coat road soap goat toad foam
farm car far card park dark barn yard fork corn cord form short storm""".split()
WL=sorted(set(WL)); print("  author list size:",len(WL))
tt=set(); cum=[]
for n,(g,ir,row,sent) in enumerate(P[:12],1):
    tt|=set(g)
    avail=[w for w in WL if segment(w,tt) is not None]
    cum.append(len(avail)); print(f"  after page {n:2d}: {len(avail):3d} words buildable from author list")
ok(cum==sorted(cum),"monotone growth")
# every word in primer word rows must be in buildable set at its page
tt=set()
for n,(g,ir,row,sent) in enumerate(P[:12],1):
    tt|=set(g)
    for w in row.split():
        if w not in WL: continue
        ok(segment(w,tt) is not None,f"row word {w} p{n}")
print("  (word list is the author's own, not a corpus; counts show growth, not coverage of English)")

# ---------------- T3 test pass rules
H("T3 error allowance versus accuracy")
passages={1:"Sam has a hen. The hen is on the mat.",
 2:"We dig a pit by the barn. Dad puts the waste in it. We wash our hands in clean water.",
 3:"In spring we plant seed in rows. We keep the best seed from the best plants. Seed must be kept dry or it will rot.",
 4:"Boil water for one minute before you drink it if you cannot be sure it is clean. Let it cool in a covered pot. Never drink water from a stream below the latrine."}
for k,t in passages.items():
    n=len(t.split()); acc=(n-2)/n*100; maxerr95=math.floor(0.05*n)
    print(f"  level {k}: {n} words; 2 errors = {acc:.1f}% accurate; 95% rule allows {maxerr95} error(s); 90% rule allows {math.floor(0.1*n)}")
ok(len(passages[1].split())==10,"L1 10 words")
for n in (6,7,8): print(f"  dictation {n} words: 2 errors = {(n-2)/n*100:.0f}% correct")
print("  rule proposed: pass if errors <= 5% of words; short texts (<20 words) need a text of at least 20 words")

# ---------------- T4 placement sample
H("T4 placement test: 10 letters shown from 26 (hypergeometric)")
def hyper_ge(K,N,n,m):  # P(score>=m), learner knows K of N, n shown
    return sum(comb(K,s)*comb(N-K,n-s) for s in range(m,n+1))/comb(N,n)
for K in (8,13,17,20,23,26):
    print(f"  knows {K:2d}/26: P(>=8/10) = {hyper_ge(K,26,10,8):.3f}  P(>=9/10)= {hyper_ge(K,26,10,9):.3f}")
print("  with 13 shown:")
for K in (8,13,17,20,23,26):
    print(f"  knows {K:2d}/26: P(>=11/13) = {hyper_ge(K,26,13,11):.3f}")
ok(abs(hyper_ge(26,26,10,10)-1)<1e-12,"all known gives 1")
# score distribution sd for K=20
def dist(K,N,n): return [comb(K,s)*comb(N-K,n-s)/comb(N,n) for s in range(n+1)]
d=dist(20,26,10); mean=sum(s*p for s,p in enumerate(d)); sd=math.sqrt(sum((s-mean)**2*p for s,p in enumerate(d)))
print(f"  K=20: mean score {mean:.2f}, sd {sd:.2f}")

# ---------------- T5 school time
H("T5 contact hours and monitors")
days={"Nov-Mar":30+31+31+28+31,"Apr-May":30+31,"Jun-Aug":30+31+31,"Sep-Oct":30+31}
plan={"Nov-Mar":3.5,"Apr-May":1.0,"Jun-Aug":0.5,"Sep-Oct":1.0}
tot=0
for k in days:
    sd_=days[k]*5/7; h=sd_*plan[k]; tot+=h
    print(f"  {k}: {days[k]} days, {sd_:.1f} school days at 5/7, {plan[k]} h/day = {h:.0f} h")
print(f"  total {tot:.0f} h per year (ASSUMED 5 school days a week, no holidays)")
ok(sum(days.values())==365,"365")
read=(12*5*20/60,12*5*40/60); num=8*5*20/60
print(f"  reading plan 12 wk: {read[0]:.0f}-{read[1]:.0f} h; numeracy 8 wk at 20 min: {num:.1f} h; together {read[0]+num:.0f}-{read[1]+num:.0f} h")
print("  Monitor model, 15 learners, 3 groups of 5, 45 min reading block:")
print("   teacher alone: each group has teacher 15 min; 30 min seat-work")
print("   2 monitors + teacher: each group has a led lesson 45 min; teacher spends 45 min circulating (15 min a group)")
print("   monitor cost: 2 learners x 45 min = 90 min of their own lessons a day = 25% of a 3 h school day each")
ok(abs(45/3-15)<1e-9,"15 min")
print("  monitor time lost per monitor per day:",45/180*100,"% of 3 h")

# ---------------- T6 teacher continuity
H("T6 teacher continuity (independent loss + common shock, ASSUMED)")
for p in (0.03,0.05,0.10,0.15):
    row=[]
    for k in (1,2,3):
        T=10; row.append((1-(1-p)**T)**k)
    print(f"  annual loss {p:.2f}: P(all {{1,2,3}} teachers gone within 10 y, no replacement) = {row[0]:.3f} {row[1]:.3f} {row[2]:.3f}")
ok(abs((1-0.95**10)-0.4013)<1e-3,"0.401")
def sim(k0,p,train,shock,N=40000,Y=20,seed=1):
    rng=np.random.default_rng(seed); dead=0
    for _ in range(N):
        t=k0; gone=False
        for y in range(Y):
            if rng.random()<shock: t=sum(rng.random(t)>0.5)
            else: t=t-rng.binomial(t,p)
            if t==0: gone=True;break
            if t<3 and rng.random()<train: t+=1
        dead+=gone
    return dead/N
for p in (0.05,0.10):
    for sh in (0.0,0.03):
        r=[sim(k,p,0.5,sh) for k in (1,2,3)]
        print(f"  p={p:.2f} shock/yr={sh:.2f}, train 1 new teacher/yr w.p. 0.5 up to 3: P(school loses all teachers in 20 y) k0=1,2,3: {r[0]:.3f} {r[1]:.3f} {r[2]:.3f}")

# ---------------- T7 copy errors
H("T7 copy-error model (ASSUMED rates)")
CHP=1800; PAGES=300
for e in (1e-3,3e-4,1e-4):
    for q,r in ((0.0,0),(0.7,1),(0.7,2)):
        res=e*(1-q)**r
        perpage=CHP*res; book=perpage*PAGES
        pclean=math.exp(-CHP*res)
        print(f"  e={e:.0e} read-backs {r} catch {q}: residual {res:.1e}/char, {perpage:.3f}/page, {book:.0f}/300-page book, P(page clean) {pclean:.3f}")
# MC check one cell
rng=np.random.default_rng(7); e=3e-4;q=0.7;r=2; res=e*(1-q)**r
mc=rng.binomial(CHP,res,size=200000); print("  MC check P(page clean) at e=3e-4,r=2:",(mc==0).mean(),"formula",(1-res)**CHP)
ok(abs((mc==0).mean()-(1-res)**CHP)<0.002,"MC matches")
print("  generations: expected errors in 300-page book after g copies, e=3e-4, 2 read-backs q=0.7:")
res=3e-4*0.3**2
for interval in (50,75,100):
    g=1000//interval; print(f"   recopy every {interval} y over 1000 y: g={g}, errors ~{g*res*CHP*PAGES:.0f}")
for ed in (1e-3,1e-2):
    print(f"  one dose number, per-copy error {ed}: survives g=10 copies unchanged {(1-ed)**10:.3f}; g=20 {(1-ed)**20:.3f}")

# ---------------- T8 copy throughput
H("T8 copy throughput")
for rate in (2,3,4):
    for s in (1,2,3):
        print(f"  {rate} pages/day/scribe, {s} scribe(s): 300 pages in {300/(rate*s):.0f} working days (+ proofreading, ASSUMED +33% -> {300/(rate*s)*4/3:.0f})")

# ---------------- T9 check digit
H("T9 mod-11 check digit, exhaustive")
def chk(ds):  # ds list of digits; weights from right of data digits start at 2
    n=len(ds); s=sum(d*(n+1-i) for i,d in enumerate(ds))  # weights n+1 ... 2 left to right
    c=(-s)%11; return c
def valid(full):  # full includes check digit as last (value 0..10)
    n=len(full); return sum(d*(n-i) for i,d in enumerate(full))%11==0
for n in (3,4,5):
    sub_miss=tr_miss=tot_s=tot_t=0; X=0
    for ds in itertools.product(range(10),repeat=n):
        c=chk(list(ds)); full=list(ds)+[c]; X+= c==10
        assert valid(full)
        for i in range(n):  # data-digit substitutions
            for v in range(10):
                if v!=ds[i]:
                    f=full.copy(); f[i]=v; tot_s+=1; sub_miss+=valid(f)
        for i in range(n):
            for j in range(i+1,n+1):
                if full[i]!=full[j]:
                    f=full.copy(); f[i],f[j]=f[j],f[i]; tot_t+=1; tr_miss+=valid(f)
    print(f"  {n} data digits: {10**n} numbers, check=X for {X} ({X/10**n:.4f}); substitutions {tot_s} missed {sub_miss}; transpositions (any two positions) {tot_t} missed {tr_miss}")
    ok(sub_miss==0 and tr_miss==0,"mod 11 perfect")
# nines and mod-10 weights for comparison (n=4)
def miss_rate(modf):
    m=t=0
    for ds in itertools.product(range(10),repeat=4):
        full=list(ds)+[modf(list(ds))]
        for i in range(4):
            for j in range(i+1,5):
                if full[i]!=full[j] and not (modf is None):
                    f=full.copy(); f[i],f[j]=f[j],f[i]; t+=1
                    m+= modf(f[:4])==f[4]
    return m,t
nines=lambda ds:(-sum(ds))%9
w13=lambda ds:(-sum(d*(1 if i%2==0 else 3) for i,d in enumerate(ds)))%10
for nm,fn in (("sum mod 9 (nines)",nines),("weights 1,3 mod 10",w13)):
    m,t=miss_rate(fn); print(f"  {nm}: transpositions missed {m}/{t} = {m/t*100:.1f}%")
print("  worked example: 4103 -> weights 5,4,3,2: 20+4+0+6=30; 30 mod 11 = 8; check = 11-8 = 3; full 41033")
s=4*5+1*4+0*3+3*2; ok(s==30 and chk([4,1,0,3])==3,"worked example")
t=sum(d*(5-i) for i,d in enumerate([4,1,0,3,3])); print("  41033 weights 5,4,3,2,1 total",t,"mod 11 =",t%11); ok(t==33 and t%11==0,"41033 valid")
print("  check digits 4103->",chk([4,1,0,3]),"4104->",chk([4,1,0,4]),"4105->",chk([4,1,0,5]),"(10 = X)"); ok([chk([4,1,0,d]) for d in (3,4,5)]==[3,1,10],"figure F08 entries")

# ---------------- T10 archive redundancy
H("T10 archive: copies, places, common cause (ASSUMED L, beta)")
def pall(L,k,b): return 1-(1-b*L)*(1-((1-b)*L)**k)
for L in (0.2,0.4):
    for place,b in (("same room",0.9),("separate buildings, one settlement",0.3),("separate settlements",0.05)):
        print(f"  per-copy loss over period L={L}: {place:36s} (beta {b}): P(all lost) k=1..5: "+" ".join(f"{pall(L,k,b):.3f}" for k in range(1,6)))
ok(abs(pall(0.2,1,0.0)-0.2)<1e-12,"k=1 beta 0 gives L")
ok(abs(pall(0.2,3,0.0)-0.008)<1e-12,"0.2^3")

# ---------------- T11 paper and book
H("T11 paper for a 300-page book (ASSUMED gsm, yield)")
sheet=0.20*0.30
for gsm in (100,150):
    for y in (0.5,0.8):
        sheets=300/4; mass=sheets*sheet*gsm/1000; rags=mass/y
        print(f"  {gsm} g/m2, yield {y}: {sheets:.0f} sheets 20x30 cm folded once, dry paper {mass*1000:.0f} g, rag {rags*1000:.0f} g")
print("  vat days at 10-20 sheets/day:",75/20,"to",75/10)
ok(75==300/4,"75 sheets")
print("  parchment: area of leaf 15x20 cm = 0.03 m2; 150 leaves = 4.5 m2 before trimming loss")

# ---------------- T12 shelf
H("T12 shelf load and sag (ASSUMED E, book mass)")
leaf=0.25e-3; thick=150*leaf+0.01; mass=0.6+0.3
print(f"  book thickness {thick*100:.1f} cm; mass {mass:.1f} kg; books per metre {1/thick:.0f}; load {mass/thick:.0f} kg/m")
w=mass/thick*9.81; L=0.9; b=0.25; d=0.025
I=b*d**3/12
for E in (7e9,9e9,12e9):
    dl=5*w*L**4/(384*E*I); print(f"  pine board 250x25 mm, span {L} m, E {E/1e9:.0f} GPa: sag {dl*1000:.1f} mm; L/{L/dl:.0f}")
print("  rule used: sag below span/300 for a shelf (ASSUMED rule of thumb)")
H("T13 exercise answers of Ch6A section 12")
import math as m
ok(m.floor(.05*25)==1 and m.floor(.10*25)==2,"ex1")
ok(abs(hyper_ge(17,26,10,8)-0.210)<5e-4 and abs(hyper_ge(23,26,10,8)-0.954)<5e-4,"ex2")
ok(abs((1-(1-.10)**10)**3-0.276)<5e-4,"ex3")
sl=(1/3000)*0.3*100*1800; print("  ex4 slips",sl); ok(round(sl)==18,"ex4")
ok(chk([2,7,1,8])==9,"ex5 2718-9")
t=sum(d*w for d,w in zip([3,1,4,1,5,9],[6,5,4,3,2,1])); print("  ex6 sum",t,t%11); ok(t==61 and t%11==6 and chk([3,1,4,1,5])==3,"ex6")
ok(abs(pall(0.2,2,0.9)-0.180)<5e-4 and abs(pall(0.2,2,0.05)-0.046)<5e-4,"ex7")
ok(120/4==30,"ex8")
ok(chk([5,2,8,0])==9 and sum(d*w for d,w in zip([5,2,8,0,9],[5,4,3,2,1]))==66,"worked example 4")
print("  recopy slips per 10 pages per copy:",0.3**2*3e-4*1800*10)
print(f"\nPASS {PASS} FAIL {FAIL}")
