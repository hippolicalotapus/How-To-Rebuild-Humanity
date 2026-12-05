"""D08 ch03 calculations: check digits, parity, Hamming(7,4), keyed tags, chained ledgers, copy drift, archive survival. Plain python 3. Run: python3 ch03_calc.py > ch03_calc.out.txt"""
import math, random, itertools
random.seed(20261205)

print("== A. Weighted mod-11 check (ch01 method), recap and extension to two checks")
def c11(ds):
    c=sum((i+1)*d for i,d in enumerate(ds))%11
    return c
def show(n):
    ds=[int(x) for x in n]; c=c11(ds); return 'X' if c==10 else str(c)
for n in ("47193","20817","5519","00417","36250"):
    print(n,"-> check",show(n))
print("chance that a random wrong digit string passes a one-check mod-11:",round(1/11,4)," two independent checks (mod 11 and mod 97 over different weights):",round(1/(11*97),5))

print("== B. Exhaustive test mod-11, 4-digit messages: substitution, adjacent swap, transposition at distance 2, jump (non-adjacent) swap")
sub=swap=dist2=0; nsub=nswap=ndist2=0
for ds in itertools.product(range(10),repeat=4):
    ds=list(ds); c=c11(ds)
    for pos in range(4):
        for v in range(10):
            if v==ds[pos]: continue
            e=ds[:]; e[pos]=v; nsub+=1
            if c11(e)==c: sub+=1
    for i in range(3):
        if ds[i]!=ds[i+1]:
            e=ds[:]; e[i],e[i+1]=e[i+1],e[i]; nswap+=1
            if c11(e)==c: swap+=1
    for i in range(2):
        if ds[i]!=ds[i+2]:
            e=ds[:]; e[i],e[i+2]=e[i+2],e[i]; ndist2+=1
            if c11(e)==c: dist2+=1
print(f"substitutions tested {nsub}, undetected {sub};  adjacent swaps tested {nswap}, undetected {swap};  distance-2 swaps tested {ndist2}, undetected {dist2}")
print("a swap at distance 2 changes the sum by 2*(digit difference); it escapes only if that is 0 mod 11, which needs a digit difference of 11 or more, impossible for digits 0-9:")
# weight difference 2 times digit difference d (1..9): 2d mod 11 !=0 -> all caught
print("2*d mod 11 for d=1..9:",[2*d%11 for d in range(1,10)])
print("so a mod-11 check with weights 1..n also catches swaps at distance up to 10 (weight difference k, digit difference d, k*d mod 11 != 0 for 1<=k,d<=10).")

print("== C. Mod-10 plain digit sum and Luhn-style doubling: which errors are caught (4-digit message, exhaustive)")
def sum10(ds): return sum(ds)%10
def luhn_check(ds):
    # Luhn check digit for payload ds (rightmost payload digit doubled)
    total=0
    for i,d in enumerate(reversed(ds)):
        if i%2==0:
            d*=2
            if d>9: d-=9
        total+=d
    return (10-total%10)%10
for name,f in (("plain sum mod 10",sum10),("Luhn doubling",luhn_check)):
    s=sw=0; ns=nsw=0; twin=0
    for ds in itertools.product(range(10),repeat=4):
        ds=list(ds); c=f(ds)
        for pos in range(4):
            for v in range(10):
                if v==ds[pos]: continue
                e=ds[:]; e[pos]=v; ns+=1
                if f(e)==c: s+=1
        for i in range(3):
            if ds[i]!=ds[i+1]:
                e=ds[:]; e[i],e[i+1]=e[i+1],e[i]; nsw+=1
                if f(e)==c: sw+=1
    print(f"{name:18s}: substitutions undetected {s}/{ns}; adjacent swaps undetected {sw}/{nsw} ({100*sw/nsw:.1f}%)")

print("== D. Mod-97 two-digit check (weights 1..n, n<=20), random 6-digit samples, 200000 trials each type")
def c97(ds): return sum((i+1)*d for i,d in enumerate(ds))%97
def mod97_trial(n=6,trials=200000):
    miss_s=miss_w=0; ts=tw=0
    for _ in range(trials):
        ds=[random.randrange(10) for _ in range(n)]; c=c97(ds)
        p=random.randrange(n); v=random.randrange(10)
        if v!=ds[p]:
            e=ds[:]; e[p]=v; ts+=1
            if c97(e)==c: miss_s+=1
        i=random.randrange(n-1)
        if ds[i]!=ds[i+1]:
            e=ds[:]; e[i],e[i+1]=e[i+1],e[i]; tw+=1
            if c97(e)==c: miss_w+=1
    return ts,miss_s,tw,miss_w
print("sub tested, missed, swap tested, missed:",mod97_trial())
print("random burst errors (two random digits changed), mod 11 and mod 97, 200000 trials, expected miss near 1/11=0.0909 and 1/97=0.0103")
def burst(cf,m,n=6,trials=200000):
    miss=0;t=0
    for _ in range(trials):
        ds=[random.randrange(10) for _ in range(n)]
        e=ds[:]
        a,b=random.sample(range(n),2)
        e[a]=random.randrange(10); e[b]=random.randrange(10)
        if e==ds: continue
        t+=1
        if cf(e)==cf(ds): miss+=1
    return miss/t
print("mod 11 miss rate",round(burst(c11,11),4)," mod 97 miss rate",round(burst(c97,97),4))
print("cost: mod-11 check = 1 symbol (0-9 or X); mod-97 check = 2 digits. Morse units for digits at 5 WPM: each digit 5 signs; check digit adds ~17% (ch01); two digits ~33%.")

print("== E. 5x5 grid parity (ch01) and Hamming(7,4)")
def hamming_encode(d):  # d = [d1,d2,d3,d4]; positions 1..7 = p1 p2 d1 p3 d2 d3 d4
    d1,d2,d3,d4=d
    p1=(d1+d2+d4)%2; p2=(d1+d3+d4)%2; p3=(d2+d3+d4)%2
    return [p1,p2,d1,p3,d2,d3,d4]
def hamming_decode(r):
    p1,p2,d1,p3,d2,d3,d4=r
    s1=(p1+d1+d2+d4)%2; s2=(p2+d1+d3+d4)%2; s3=(p3+d2+d3+d4)%2
    pos=s1+2*s2+4*s3   # 0 = no error, else 1-based position of the wrong bit
    r=r[:]
    if pos: r[pos-1]^=1
    return [r[2],r[4],r[5],r[6]], pos
ok1=bad2=0; n1=n2=0
for d in itertools.product((0,1),repeat=4):
    cw=hamming_encode(list(d))
    for i in range(7):
        r=cw[:]; r[i]^=1; n1+=1
        dd,pos=hamming_decode(r)
        if dd==list(d) and pos==i+1: ok1+=1
    for i,j in itertools.combinations(range(7),2):
        r=cw[:]; r[i]^=1; r[j]^=1; n2+=1
        dd,pos=hamming_decode(r)
        if dd!=list(d): bad2+=1   # mis-corrected
print(f"Hamming(7,4): single-bit errors corrected {ok1}/{n1}; double-bit errors mis-corrected (silently wrong) {bad2}/{n2}")
print("Hamming(7,4) overhead: 3 check bits per 4 data bits = 75% extra; grid parity 5x5: 10 on 25 = 40% extra")
cw=hamming_encode([1,0,1,1]); print("example data 1011 -> codeword",''.join(map(str,cw)))
r=cw[:]; r[4]^=1; dd,pos=hamming_decode(r); print("received",''.join(map(str,r)),"syndrome position",pos,"corrected data",''.join(map(str,dd)))
print("Add an overall parity bit (extended Hamming 8,4): then a double error is detected (syndrome nonzero, overall parity even).")
def ext_encode(d):
    cw=hamming_encode(d); return cw+[sum(cw)%2]
def ext_decode(r):
    cw=r[:7]; op=r[7]
    p1,p2,d1,p3,d2,d3,d4=cw
    s=(p1+d1+d2+d4)%2+2*((p2+d1+d3+d4)%2)+4*((p3+d2+d3+d4)%2)
    overall=(sum(r))%2
    if s==0 and overall==0: return "ok"
    if overall==1: return "single-corrected"
    return "double-detected"
res={"ok":0,"single-corrected":0,"double-detected":0}
for d in itertools.product((0,1),repeat=4):
    cw=ext_encode(list(d))
    for i,j in itertools.combinations(range(8),2):
        r=cw[:]; r[i]^=1; r[j]^=1; res[ext_decode(r)]+=1
print("extended (8,4), all 28 double errors x 16 messages:",res)

print("== F. Keyed hand tag: why a simple linear tag is not authentication")
# tag = (a * S + b) mod 97 where S = weighted sum of message character values, a,b secret
def val(ch): return ord(ch)-48 if ch.isdigit() else ord(ch)-55+10-10  # digits 0-9, letters A=10.. (A=ord 65 -> 65-55=10)
def S(msg): return sum((i+1)*val(c) for i,c in enumerate(msg))
def tag(msg,a,b): return (a*S(msg)+b)%97
a,b=31,58
m1="BRIDGE OUT 471936".replace(" ","")
m2="SEND PUMP PARTS 12".replace(" ","")
print("secret a,b =",a,b,"(demonstration values)")
print("tag(m1)=",tag(m1,a,b),"tag(m2)=",tag(m2,a,b))
# attacker sees two pairs, solves for a,b mod 97 (97 prime) if S1-S2 invertible
S1,S2=S(m1),S(m2); t1,t2=tag(m1,a,b),tag(m2,a,b)
inv=pow((S1-S2)%97,-1,97)
a2=((t1-t2)*inv)%97; b2=(t1-a2*S1)%97
print("observer with two message/tag pairs recovers a,b =",a2,b2," (matches secret:",(a2,b2)==(a,b),")")
m3="FORGED ORDER 9".replace(" ","")
print("then forges tag for m3:",tag(m3,a2,b2)," true tag with secret:",tag(m3,a,b))
print("lesson: a keyed linear tag falls after TWO observed messages. Fixed-secret hand arithmetic is a typing check, not a lock.")
print("random-guess forgery chance on a 2-digit tag:",1/100," on a 4-digit tag:",1/10000)

print("== G. Per-message one-use tag sheet (a printed sheet of random 4-digit tags, each used once)")
print("forger without the sheet succeeds with p = 1/10^k per attempt; k=3:",1/10**3,"k=4:",1/10**4)
print("expected attempts for 50 percent success at k=4:",math.ceil(math.log(0.5)/math.log(1-1e-4)))
print("sheet of 500 tags of 4 digits = 2000 digits to write; at 1 digit per 2 s writing (ASSUMED) =",2000*2/60,"min; and two copies (sender and receiver) = twice")
print("Reuse wrecks it: if one tag is used twice, an observer who sees message A with tag T can re-send T with a forged message B (replay) -> sheet entries burned after use and message numbers must be in the signed text")
# challenge-response from a word list
print("== H. Challenge words")
for W in (50,100,365,1000):
    print(f"list of {W} words, one challenge per exchange, guess chance 1/W = {1/W:.4f}; after 10 failed guesses the list should be retired")
print("A challenge list is only safe if each word is used once and the list never travels by the open channel. Probability an eavesdropper who has heard n used words guesses the next one at random from the remaining: 1/(W-n):")
for W,n in ((100,10),(100,50),(100,90)):
    print(f"  W={W}, n heard={n}: {1/(W-n):.4f}")
print("a watcher hearing every challenge learns the list over time: a 365-word list used one a day is exposed fully after 365 days of listening; retire lists in 30 to 90 days")

print("== I. Hash-chained ledger (hand version): each entry carries a check over its own text AND the previous entry's check")
def val2(ch):
    if ch.isdigit(): return int(ch)
    if ch.isalpha(): return ord(ch.upper())-55   # A=10..Z=35
    return 0
def entry_check(text,prev): 
    # weighted sum of text values plus 7*prev, mod 97 (97 prime; weights 1..len)
    s=sum((i+1)*val2(c) for i,c in enumerate(text))+7*prev
    return s%97
def build(entries):
    chain=[]; prev=0
    for t in entries:
        c=entry_check(t,prev); chain.append((t,c)); prev=c
    return chain
def verify(chain):
    prev=0; bad=[]
    for i,(t,c) in enumerate(chain):
        if entry_check(t,prev)!=c: bad.append(i)
        prev=c
    return bad
E=["GRAIN IN 120 KG FROM HOLM","GRAIN OUT 30 KG SEED","SALT IN 8 KG","WOOD OUT 2 LOAD","GRAIN OUT 15 KG MILL","SEED LOAN 20 KG TO NORTH"]
chain=build(E)
for t,c in chain: print(f"  {t:30s} {c:02d}")
print("verify untouched ledger, bad entries:",verify(chain))
tam=chain[:]; tam[1]=("GRAIN OUT 3 KG SEED",tam[1][1])
print("alter entry 1 text, keep its check: bad entries ->",verify(tam))
tam=chain[:]; tam[1]=("GRAIN OUT 3 KG SEED",entry_check("GRAIN OUT 3 KG SEED",chain[0][1]))
print("alter entry 1 AND recompute its check: bad entries ->",verify(tam)," (the following entry now fails: chain exposes the edit unless every later check is rewritten)")
tam=chain[:1]+chain[2:]
print("delete entry 1: bad entries ->",verify(tam))
# random test: change one char in a random entry, with and without fixing that entry's own check, 20000 trials
def trial(fix_own,n=20000):
    caught=0
    for _ in range(n):
        ch=build([e for e in E])
        i=random.randrange(len(ch)); t=list(ch[i][0]); j=random.randrange(len(t)); old=t[j]
        t[j]=random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
        if t[j]==old: continue
        nt="".join(t)
        prev=ch[i-1][1] if i>0 else 0
        c=entry_check(nt,prev) if fix_own else ch[i][1]
        ch[i]=(nt,c)
        if verify(ch): caught+=1
        else: pass
    return caught/n
print("random single-character edits, own check NOT fixed: caught fraction",round(trial(False),4))
print("random single-character edits, own check recomputed (forger knows the method) but later checks left: caught fraction",round(trial(True),4),"(entry last in the book cannot be caught by a later check: see below)")
print("an edit to the LAST entry with its check recomputed is invisible to the chain. Therefore: periodically copy the latest check value to a witness (read it out at the monthly meeting, write it in a second book).")

print("== J. Copy drift and proofreading")
def drift(chars,err,catch,gens):
    # expected uncorrected errors accumulated per generation; each copy adds err*chars new errors, proofreading removes fraction catch of the NEW errors only
    e=0.0; out=[]
    for g in range(gens):
        e+= err*chars*(1-catch)
        out.append(e)
    return out
chars=100_000
for err,catch in ((1/500,0.0),(1/500,0.8),(1/500,0.95),(1/2000,0.8)):
    o=drift(chars,err,catch,5)
    print(f"book {chars} characters, error rate {err:.5f}/char, proofreading catches {catch:.0%} of fresh errors: expected residual errors after generations 1..5: {[round(x) for x in o]}")
print("with a second independent proofreader catching 80 percent of what the first missed: residual fraction",round((1-0.8)*(1-0.8),3),"of fresh errors")
print("numbers-only pages: a check digit on each number (ch01) catches ~91% of random wrong numbers on one check (1-1/11) and 99%+ with mod 97:",round(1-1/11,3),round(1-1/97,4))

print("== K. Archive survival: k independent copies, each lost with probability p over the period (independence ASSUMED, not measured)")
for p in (0.30,0.10,0.05):
    print(f"p={p:.2f}: k=1 {p:.4f}  k=2 {p**2:.4f}  k=3 {p**3:.5f}  k=4 {p**4:.6f}  (probability that ALL copies are lost)")
print("copies in the same building are not independent: one fire loses all. Separate buildings, separate towns when possible.")
print("copy time: hand copying at 1 page per hour (ASSUMED) -> a 300-page book takes",300," hours =",300/6," six-hour days for one scribe")
print("== L. Index and ledger lookup cost")
for n in (50,500,5000,50000):
    print(f"{n:6d} entries: linear scan average {n/2:8.0f} entries; sorted-index binary search at most {math.ceil(math.log2(n+1))} entries examined")
print("A ledger kept in date order needs an index by name to find a person quickly: an index of 3000 entries, 40 entries per page, takes",math.ceil(3000/40),"pages.")
print("alphabetising by sorted cards: merge sort passes for 1000 cards by hand: ceil(log2(1000)) =",math.ceil(math.log2(1000)))

print("== M. Message numbering and replay: a 3-digit message number repeats after 1000 messages; at 20 messages a day that is",1000/20,"days; use date + number")
print("sequence check: a station that expects number n and gets n+2 knows one message was lost or withheld: log the gap.")

print("== N. Number-group format overhead (Morse at 5 WPM, units from ch01 rule: digit = 5 signs)")
digit_units={ '0':19,'1':17,'2':15,'3':13,'4':11,'5':9,'6':11,'7':13,'8':15,'9':17}
# each digit: dots*1 + dashes*3 + (signs-1) gaps
def digit_u(d):
    code={'0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.'}[d]
    return sum(1 if s=='.' else 3 for s in code)+len(code)-1
print("units per digit:",{d:digit_u(d) for d in "0123456789"})
def group_units(g): return sum(digit_u(c) for c in g)+3*(len(g)-1)
for g in ("47193","471936","4719360","0417 12 6".replace(" ","")):
    print(g,group_units(g),"units =",round(group_units(g)*1.2/5,1),"s at 5 WPM")
print("a 'message number + date + sender + 6-digit group + tag' format of 3+4+2+6+4 = 19 digits costs about",19*14+3*18,"units (average 14 per digit, group gaps 3) = about",round((19*14+3*18)*1.2/5),"s at 5 WPM")
