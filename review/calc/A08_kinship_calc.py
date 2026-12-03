"""A08 Ch5A kinship and small-population arithmetic. Run: python3 review/calc/A08_kinship_calc.py
Independent re-run of Vol08 Ch5 tables plus path-counting kinship tables."""
from fractions import Fraction as Fr
from math import comb

print("== 1. Sex-ratio lopsidedness, n births, P(<=lo or >=hi girls) ==")
def lop(n,frac):
    k=int(frac*n+1e-9)   # at least frac one sex: X>=ceil(frac n) or X<=n-ceil
    import math
    hi=math.ceil(frac*n-1e-9); lo=n-hi
    return sum(comb(n,x) for x in range(0,lo+1))+sum(comb(n,x) for x in range(hi,n+1)),2**n,hi,lo
for n in (10,20,30):
    a,b,hi,lo=lop(n,0.8); print(n,"births: >=80%% one sex => X<=%d or X>=%d: %d/%d = %.4f%%"%(lo,hi,a,b,100*a/b))

print("\n== 2. Ne unequal sexes: 4NmNf/(Nm+Nf) ==")
for nm,nf in ((20,20),(10,40),(5,35)): print(nm,nf,4*nm*nf/(nm+nf))
print("\n== 3. Ne from family-size variance (4N-2)/(Vk+2) ==")
for N in (100,):
    for vk in (2,4,6): print(N,vk,round((4*N-2)/(vk+2),2))

print("\n== 4. Closed-group F=1-(1-1/(2Ne))^t ==")
print("Ne  gen: 1 5 10 25 50")
for ne in (10,25,50,100,150,500,1000):
    print(ne,[round(100*(1-(1-1/(2*ne))**t),2) for t in (1,5,10,25,50)])

print("\n== 5. F_ST=1/(4Nm+1) ==")
for nm in (1,2,5,10): print(nm,round(1/(4*nm+1),4))
print("effective-migrant example: Ne 30, m=5/90 ->Nem=%.2f FST=%.3f"%(30*5/90,1/(4*30*5/90+1)))
print("m needed for Nem=5, Ne=30: m=%.3f ; spouses of 90 breeders=%.1f"%(5/30,90*5/30))

print("\n== 6. Kinship by path counting ==")
# F(child) = sum over common ancestors A of (1/2)^(n1+n2+1) (1+F_A), n = generations from each parent up to A.
def F_child(paths):  # paths: list of (n1,n2), ancestors non-inbred
    return sum(Fr(1,2**(n1+n2+1)) for n1,n2 in paths)
rel={
 "full siblings (2 shared parents)":[(1,1),(1,1)],
 "half siblings (1 shared parent)":[(1,1)],
 "half uncle-niece (1 shared grandparent)":[(1,2)],
 "first cousins (2 shared grandparents)":[(2,2),(2,2)],
 "double first cousins (4 shared grandparents)":[(2,2)]*4,
 "first cousins once removed":[(2,3),(2,3)],
 "second cousins (2 shared great-grandparents)":[(3,3),(3,3)],
 "third cousins":[(4,4),(4,4)],
 "half first cousins (1 shared grandparent)":[(2,2)],
 "uncle-niece (2 shared grandparents)":[(1,2),(1,2)],
}
for k,v in rel.items():
    f=F_child(v); print("%-46s F=%-8s = %.4f%%"%(k,f,100*float(f)))
# NB: half-sib: common ancestor is the one shared parent, n1=n2=1 gives 1/8 ok. uncle-niece: common ancestors are the two grandparents of the niece = parents of the uncle: n1 (uncle->parent)=1... see tabular check below.

print("\n== 7. Tabular (recursive) kinship verification on explicit pedigrees ==")
from functools import lru_cache
def make(ped):
    @lru_cache(None)
    def kin(a,b):
        if a is None or b is None: return Fr(0)
        if a==b:
            s,d=ped[a]; return Fr(1,2)*(1+kin(s,d))
        # recurse on the younger (later-defined) individual
        ia,ib=order[a],order[b]
        if ia<ib: a,b=b,a
        s,d=ped[a]; return Fr(1,2)*(kin(s,b)+kin(d,b))
    return kin
def run(name,ped,x,y):
    global order
    order={k:i for i,k in enumerate(ped)}
    kin=make(ped); print("%-34s F(child)=%s = %.4f%%"%(name,kin(x,y),100*float(kin(x,y))))
base={"G1":(None,None),"G2":(None,None),"U1":(None,None),"U2":(None,None)}
def P(**kw): d=dict(base); d.update(kw); return d
run("full sibs",P(A=("G1","G2"),B=("G1","G2")),"A","B")
run("half sibs",P(A=("G1","G2"),B=("G1","U1")),"A","B")
run("first cousins",P(A=("G1","G2"),B=("G1","G2"),C=("A","U1"),D=("B","U2")),"C","D")
run("double first cousins",{**base,"A":("G1","G2"),"B":("G1","G2"),"M1":("A","U1"),"M2":("B","U2"),"X":("A","U1"),"Y":("B","U2")} if False else
    {**{"G1":(None,None),"G2":(None,None),"H1":(None,None),"H2":(None,None)},"A":("G1","G2"),"B":("G1","G2"),"S":("H1","H2"),"T":("H1","H2"),"C":("A","S"),"D":("B","T")},"C","D")
run("uncle-niece",P(A=("G1","G2"),B=("G1","G2"),C=("A","U1")),"B","C")
run("second cousins",P(A=("G1","G2"),B=("G1","G2"),C=("A","U1"),D=("B","U2"),E=("C","U1"),Fx=("D","U2")),"E","Fx")
run("first cousin once removed",P(A=("G1","G2"),B=("G1","G2"),C=("A","U1"),D=("B","U2"),E=("C","U1")),"E","D")
run("third cousins",P(A=("G1","G2"),B=("G1","G2"),C=("A","U1"),D=("B","U2"),E=("C","U1"),Fx=("D","U2"),G=("E","U1"),H=("Fx","U2")),"G","H")

print("\n== 8. Recessive risk: P(affected)=q^2+F q(1-q) ==")
print("q    unrelated   1stcousin  2ndcousin  sibs    ratio(1st/unrel)")
for q in (0.1,0.03,0.01,0.003,0.001):
    r=lambda F:q*q+F*q*(1-q)
    print(q,"%.6f %.6f %.6f %.6f  %.1f"%(r(0),r(1/16),r(1/64),r(1/4),r(1/16)/r(0)))
print("\n== 9. Ancestor already inbred: F=sum (1/2)^(n1+n2+1)(1+F_A) ==")
FA=Fr(1,16)
f=2*Fr(1,32)*(1+FA); print("first cousins whose shared grandparents are themselves first cousins: F=%s = %.5f"%(f,float(f)))
FA=Fr(1,8); f=2*Fr(1,32)*(1+FA); print("grandparents half-sibs (F_A=1/8): F=%s = %.5f"%(f,float(f)))
print("\n== 10. Cousin-relative counts (planning, assumption: every couple has c surviving children, all marry out) ==")
for c in (2,3,4):
    aunts=2*(c-1); cous=aunts*c
    print("c=%d: aunts/uncles by blood %d, first cousins %d (of whom ~half opposite sex = %.1f)"%(c,aunts,cous,cous/2))
